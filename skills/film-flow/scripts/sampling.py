"""Local-only analysis. Usage: sampling.py VIDEO POLICY.json > report.json. No export authorization."""

import argparse
import json
import math
import subprocess
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

import media
from boundary_v6 import cut_alerts, detect_candidates, shadow_jumps, shadow_local_continuity
from motion_v6 import clock, estimate_pairs, summarize_motion


def select_frames(pts, candidates, motion, priorities, policy):
    """Half-open local frame ranges. fixed_fps is a diagnostic baseline only."""
    n = len(pts)
    end = policy["end_pts"]
    tick = clock([*pts, end], policy)
    if not n or len(policy["hashes"]) != n:
        raise ValueError("incomplete frame index")
    chosen = {}

    def add(i, tier, reason):
        if 0 <= i < n:
            row = chosen.setdefault(
                i,
                dict(
                    source_digest=policy["source_digest"],
                    stream=policy["stream"],
                    frame_index=i,
                    pts=pts[i],
                    timebase=policy["timebase"],
                    threshold_version=policy["threshold_version"],
                    hash=policy["hashes"][i],
                    tier=0,
                    reason=[],
                ),
            )
            row["tier"] = max(row["tier"], tier)
            if reason not in row["reason"]:
                row["reason"].append(reason)

    def grid(a, b, fps, reason):
        for i in range(a, b):
            start = (pts[i] - pts[0]) * tick
            stop = ((pts[i + 1] if i + 1 < n else end) - pts[0]) * tick
            if math.ceil(start * fps) < stop * fps:
                add(i, fps, reason)

    if "fixed_fps" in policy:
        fps = policy["fixed_fps"]
        if fps not in (1, 2, 5, 10):
            raise ValueError("invalid comparison rate")
        grid(0, n, fps, "baseline")
    else:
        rates = dict(
            static=1,
            scene=5,
            key=10,
            rapid=10,
            uncertain=10,
            protected=10,
            missed=10,
            transition=10,
            conflict=10,
        )
        spans = list(priorities)
        for a, b in motion.get("uncertain", []):
            spans.append((max(0, a - 1), min(n, b + 1), "uncertain"))
        static = set()
        for a, b, reason in spans:
            if not 0 <= a < b <= n or reason not in rates:
                raise ValueError("invalid priority span")
            if reason == "static":
                static.update(range(a, b))
            grid(a, b, rates[reason], reason)
            if reason in ("protected", "uncertain", "missed", "transition", "conflict"):
                for i in range(a, b):
                    add(i, 10, "full:" + reason)
        for i in range(n):
            if i not in static:
                grid(i, i + 1, 2, "explore")
        bounds = {0, n}
        for c in candidates:
            i = c["index"]
            if not 0 <= i <= n:
                raise ValueError("invalid boundary")
            bounds.add(i)
            for reason in c.get("reasons") or ["boundary"]:
                add(i - 1, 10, reason)
                add(i, 10, reason)
        edges = sorted(bounds)
        for a, b in zip(edges, edges[1:]):
            add((a + b - 1) // 2, 5, "representative")
        add(0, 2, "first")
        add(n - 1, 2, "last")
    size = policy.get("sheet_size", 24)
    if type(size) is not int or size < 1:
        raise ValueError("invalid sheet size")
    return [dict(chosen[i], sheet_id=j // size, cell=j % size) for j, i in enumerate(sorted(chosen))]


def model_samples(pts, candidates, local, priorities, policy):
    """Local shortlist only. Authorization and visual privacy review are separate."""
    from bisect import bisect_left
    from boundary_v6 import cut_alerts

    n = len(pts)
    rows = {r["frame_index"]: r for r in local}
    if len(rows) != len(local) or any(
        not 0 <= i < n
        or r["source_digest"] != policy["source_digest"]
        or r["stream"] != policy["stream"]
        or r["pts"] != pts[i]
        or r["hash"] != policy["hashes"][i]
        for i, r in rows.items()
    ):
        raise ValueError("stale local coverage")
    blocked = set()
    for a, b, kind in priorities:
        if kind == "protected":
            blocked.update(range(max(0, a - 1), min(n, b + 1)))
    alerts = cut_alerts(candidates)
    bounds = sorted({0, n, *(c["index"] for c in alerts)})
    required = {i for b in bounds for i in (b - 1, b) if 0 <= i < n}
    if not required <= rows.keys():
        raise ValueError("missing boundary evidence")
    wanted = required | {
        i
        for i, r in rows.items()
        if set(r["reason"])
        & {"static", "explore", "scene", "key", "rapid", "transition", "conflict", "missed", "uncertain"}
    }
    # Local mandatory samples are often denser than the presentation grid.
    ordered = sorted(rows.keys() - blocked)
    for a, b in zip(bounds, bounds[1:]):
        left, right = bisect_left(ordered, a), bisect_left(ordered, b)
        if right > left:
            wanted.add(min(ordered[left:right], key=lambda i: abs(2 * i - (a + b - 1))))
    size = policy.get("sheet_size", 24)
    return [
        dict(rows[i], sheet_id=j // size, cell=j % size) for j, i in enumerate(sorted(wanted - blocked))
    ]


def analyze(path, policy):
    """Scan a local square-pixel unrotated SDR stream. Reject uncertain display geometry."""
    import numpy as np

    source_hash = media.sha(path)
    video = media.probe(path)
    details = json.loads(
        media.run(
            "ffprobe",
            "-v",
            "error",
            "-protocol_whitelist",
            "file",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=index,sample_aspect_ratio:stream_side_data=rotation",
            "-of",
            "json",
            path.resolve(),
        )
    )["streams"][0]
    from scene_render import display_rotation

    rotation = display_rotation(details)
    if policy.get("first_index", 0):
        raise ValueError("full scan required")
    if rotation % 180:
        video["width"], video["height"] = video["height"], video["width"]
    pts = video["pts"][:-1]
    if type(policy["width"]) is not int or policy["width"] < 1:
        raise ValueError("invalid analysis width")
    width = min(policy["width"], video["width"])
    height = round(Fraction(width * video["height"], video["width"]))
    p = dict(
        policy,
        stream=details["index"],
        source_digest=source_hash,
        timebase=video["time_base"],
        resolution=[width, height],
        end_pts=video["pts"][-1],
        rotation=rotation,
        pixel_aspect="1:1",
    )
    hashes = []

    def frames(pipe):
        for _ in pts:
            data = pipe.read(width * height * 3)
            if len(data) != width * height * 3:
                raise ValueError("short decode")
            hashes.append(sha256(data).hexdigest())
            yield np.frombuffer(data, np.uint8).reshape(height, width, 3)
        if pipe.read(1):
            raise ValueError("unexpected extra frame")

    with subprocess.Popen(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-protocol_whitelist",
            "file",
            "-i",
            path.resolve(),
            "-map",
            "0:v:0",
            "-vf",
            f"scale={width}:{height}",
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "bgr24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    ) as proc:
        with proc.stdout:
            pairs = estimate_pairs(frames(proc.stdout), pts, None, p)
    if proc.returncode or media.sha(path) != source_hash:
        raise ValueError("decode failure or changed input")
    candidates = detect_candidates(pairs, {}, p)
    # Do not integrate unverified camera motion across candidate boundaries.
    segmented = dict(p, cuts=[c["index"] for c in candidates])
    motion = summarize_motion(pairs, p.get("ranges", []), p.get("axis"), p.get("sign"), segmented)
    manifest = select_frames(pts, candidates, motion, p.get("priorities", []), dict(p, hashes=hashes))
    return dict(
        policy=segmented,
        motion=motion,
        candidates=candidates,
        cut_alert_indices=[hit["index"] for hit in cut_alerts(candidates)],
        jump_shadow_proposals=shadow_jumps(pairs, candidates, p),
        local_continuity_shadow=shadow_local_continuity(pairs, candidates, p),
        tracking_stage2_indices=[h["index"] for h in candidates if h.get("filter_version") == "tracking-2"],
        bilateral_indices=[h["index"] for h in candidates if h.get("filter_version") == "bilateral-1"],
        moving_local_indices=[h["index"] for h in candidates if "moving_local" in h["reasons"]],
        trajectory_indices=[h["index"] for h in candidates if "trajectory" in h["reasons"]],
        shadow_review_indices=[hit["index"] for hit in candidates if hit.get("shadow_review_only")],
        sampling_manifest=manifest,
        local_frames_scanned=len(pts),
        model_sample_plan=model_samples(
            pts, candidates, manifest, p.get("priorities", []), dict(p, hashes=hashes)
        )
        if "fixed_fps" not in p
        else [],
        transfer_authorized=False,
        status="DIAGNOSTIC_ONLY",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("policy", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(args.video, json.loads(args.policy.read_text())), allow_nan=False))
