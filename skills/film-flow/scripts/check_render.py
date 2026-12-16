"""Measure a local CFR candidate. Never issue creative or delivery approval."""
import argparse
import hashlib
from fractions import Fraction
import json
from pathlib import Path

from media import check, check_srt, run, sha
from edit_plan import interval


def protection_gaps(spans, observations, frames):
    """Compare independent pixel inspection outcomes with required frame coverage."""
    required = set()
    for pair in spans:
        start, end = interval(pair)
        if not 0 <= start < end <= frames:
            raise ValueError("invalid protection range")
        required.update(range(max(0, start-1), min(frames, end+1)))
    issues = {"unchecked": [], "exposed": [], "overmasked": []}
    for frame in sorted(required):
        item = observations.get(str(frame), {})
        if any(type(item.get(k)) is not bool for k in ("exposed", "overmasked")):
            issues["unchecked"].append(frame)
        for key in ("exposed", "overmasked"):
            if item.get(key) is True:
                issues[key].append(frame)
    return issues


def changed_ranges(previous, current):
    """Return merged differences with one neighboring frame on each side."""
    if len(previous) != len(current):
        return [[0, len(current)]]
    spans = []
    for i, (old, new) in enumerate(zip(previous, current)):
        if old == new:
            continue
        lo, hi = max(0, i-1), min(len(current), i+2)
        if spans and lo <= spans[-1][1]:
            spans[-1][1] = hi
        else:
            spans.append([lo, hi])
    return spans


def recheck_scope(old, hashes, spec, plan):
    """Detail windows only. Full decode, protection and review gates still apply."""
    n = len(hashes)
    if (spec.get("impact") != "bounded" or not isinstance(spec.get("unchanged_ref"), str)
            or not spec["unchanged_ref"].strip() or not isinstance(spec.get("dependencies"), list)
            or old["fps"] != spec["fps"] or len(old["hashes"]) != n):
        return [[0, n]]
    spans = changed_ranges(old["hashes"], hashes)
    for pair in spec["dependencies"] + spec["ranges"] + (plan["ranges"] if plan else []):
        a, b = interval(pair)
        if b > n:
            raise ValueError("recheck span exceeds timeline")
        spans.append([max(0, a-1), min(n, b+1)])
    merged = []
    for a, b in sorted(spans):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


def color_signaling(streams, required):
    videos = [s for s in streams if s["codec_type"] == "video"]
    if len(videos) != 1:
        raise ValueError("expected one picture stream")
    fields = ("color_space", "color_primaries", "color_transfer", "color_range")
    tags = {k: videos[0].get(k, "unknown") for k in fields}
    unknown = [k for k, v in tags.items() if not v or v in ("unknown", "unspecified", "reserved")]
    if not isinstance(required, dict) or not required.keys() <= tags.keys() or any(
            not isinstance(v, str) or not v.strip() or v in ("unknown", "unspecified", "reserved")
            for v in required.values()):
        raise ValueError("invalid required color tags")
    failures = [k for k, v in required.items() if k in unknown or tags[k] != v]
    return dict(tags=tags, unspecified=unknown, failed=failures)


def measure(movie, spec, plan=None, frame_hashes=None):
    before = sha(movie)
    if before != spec["digest"]:
        raise ValueError("wrong candidate")
    frames, fps = spec["frames"], spec["fps"]
    spans = list(spec["ranges"])
    if plan is not None and (plan.get("status") == "BLOCKED" or plan.get("blockers")):
        raise ValueError("blocked plan")
    if plan is None and "plan_digest" in spec:
        raise ValueError("frozen plan required")
    if plan is not None:
        if (plan["plan_digest"] != spec["plan_digest"] or
                (plan["frames"], plan["fps"]) != (frames, fps)):
            raise ValueError("stale plan or timeline")
        spans.extend(plan["ranges"])
    unbound = bool(spans and (spec.get("inspection_digest") != before or not spec.get("inspection_ref")))
    if plan is not None and unbound:
        raise ValueError("missing candidate-bound protection evidence")
    decoded = check(movie, frames, fps, frame_hashes)
    streams = json.loads(run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                             "-show_streams", "-of", "json", movie.resolve()))["streams"]
    color = color_signaling(streams, spec.get("required_color", {}))
    audio = [s for s in streams if s["codec_type"] == "audio"]
    if len(audio) != int(spec["audio"] == "required") or spec["audio"] not in ("silent", "required"):
        raise ValueError("unexpected audio layout")
    sound = None
    if audio:
        stream = audio[0]
        run("ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file",
            "-i", movie.resolve(), "-map", "0:a:0", "-f", "null", "-")
        start = Fraction(stream["start_time"])
        end = start + Fraction(stream["duration"])
        if max(abs(start), abs(end-Fraction(frames, fps))) > Fraction(1, fps):
            raise ValueError("audio outside one-frame preview tolerance")
        sound = dict(start=str(start), end=str(end), channels=stream["channels"])
    check_srt(spec["cues"], frames/fps)
    if spec["audio"] == "silent" and spec["cues"].strip():
        raise ValueError("dialogue on silent edit")
    gaps = protection_gaps(spans, spec.get("observations", {}), frames)
    if sha(movie) != before:
        raise ValueError("candidate changed")
    report = dict(digest=before, decoded=decoded, audio=sound, protection=gaps, color=color,
                  status="BLOCKED" if unbound or any(gaps.values()) or color["failed"] else "PROVISIONAL")
    if unbound:
        report["missing"] = ["candidate_bound_protection"]
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("movie", type=Path)
    cli.add_argument("spec", type=Path)
    cli.add_argument("--plan", type=Path, help="frozen edit_plan.py report")
    cli.add_argument("--index", type=Path, help="new private frame index")
    cli.add_argument("--previous", type=Path, help="previous verified index for local triage")
    args = cli.parse_args()
    spec = json.loads(args.spec.read_text())
    plan = None
    if args.plan:
        raw = args.plan.read_bytes()
        if hashlib.sha256(raw).hexdigest() != spec.get("plan_sha256"):
            cli.error("wrong frozen plan report")
        plan = json.loads(raw)
    hashes = []
    report = measure(args.movie, spec, plan, hashes)
    if args.previous:
        raw = args.previous.read_bytes()
        old = json.loads(raw)
        if (hashlib.sha256(raw).hexdigest() != spec["previous_index_sha256"]
                or old["digest"] != spec["previous_digest"]):
            cli.error("wrong comparison baseline")
        report["visual_recheck"] = recheck_scope(old, hashes, spec, plan)
    if args.index:
        with args.index.open("x") as stream:
            json.dump(dict(digest=report["digest"], fps=spec["fps"], hashes=hashes), stream)
        report["index_sha256"] = sha(args.index)
    print(json.dumps(report))
    raise SystemExit(2 if report["status"] == "BLOCKED" else 0)
