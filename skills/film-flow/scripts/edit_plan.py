"""Pre-render triage for short 1x CFR SDR cuts. No agent calls, pixels or verdicts."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re

import media


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check_orientation(path):
    info = json.loads(media.run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                                "-select_streams", "v:0", "-show_entries",
                                "stream=color_transfer:stream_side_data=rotation:stream_tags=rotate",
                                "-of", "json", path.resolve()))["streams"][0]
    require(info.get("color_transfer") not in ("smpte2084", "arib-std-b67"),
            "use a verified HDR adapter")
    require(not float(info.get("tags", {}).get("rotate", 0)) and
            not any(float(item.get("rotation", 0)) for item in info.get("side_data_list", [])),
            "use project orientation mapping")


def analyze(path):
    check_orientation(path)
    stream = media.probe(path)
    pts = stream["pts"]
    require(1 < len(pts) <= 18001, "use short source excerpts")
    # Keep only luma and saturation, never OCR, thumbnails or audio.
    raw = media.run("ffmpeg", "-v", "error", "-nostdin", "-xerror", "-noautorotate",
                    "-protocol_whitelist", "file", "-i", path, "-map", "0:v:0",
                    "-vf", "scale=160:90,format=yuv420p,signalstats,metadata=print:file=-",
                    "-f", "null", "-")
    for name in ("YAVG", "SATAVG"):
        vals = re.findall(r"^lavfi\.signalstats\." + name + r"=([0-9.]+)$", raw, re.M)
        require(len(vals) == len(pts)-1, "incomplete signal analysis")
        stream[name] = list(map(float, vals))
    return stream


def interval(pair):
    a, b = pair
    require(type(a) is type(b) is int and 0 <= a < b, "invalid frame interval")
    return a, b


def inspect_plan(root, plan, cache, *, run_id=None, packets=(), _dimensions=None):
    import evidence
    indexes = {}
    for folder, pin, revision in packets:
        directory = Path(folder)
        record = evidence.read_packet(directory, pin)
        digest = record["sha256"]
        require(record["scope"] == evidence.scope(run_id, plan["permission"], "source",
                                                   revision, digest), "source scope mismatch")
        require(digest not in indexes, "duplicate source index")
        indexes[digest] = json.loads(evidence.checked(directory, "signals.json",
                                                      record["signals"]).read_text())
    fps = plan["fps"]
    require(type(fps) is int and 0 < fps <= 120 and plan["segments"], "invalid plan")
    require(isinstance(plan["permission"], str) and plan["permission"].strip(), "missing scope")
    cache.mkdir(mode=0o700, parents=True, exist_ok=True)
    context = [plan["permission"], media.sha(Path(__file__)), media.sha(Path(media.__file__)),
               *[media.run(t, "-version").splitlines()[0] for t in ("ffmpeg", "ffprobe")]]
    if run_id is not None:
        require(isinstance(run_id, str) and run_id.strip(), "invalid run")
        context.append(run_id)
    signals, ranges, shots, flags = {}, [], [], []
    end = 0
    last = None
    for index, cut in enumerate(plan["segments"]):
        require(set(cut) <= {"source", "source_frames", "crop", "dissolve_frames", "fade_out_frames"},
                "normalize 1x cuts before analysis")
        name = cut["source"]
        asset = plan["sources"][name]
        if name not in signals:
            path = (root/name).resolve(strict=True)
            require(path.is_relative_to(root.resolve()) and path.suffix.lower() in (".mp4", ".mov"),
                    "outside approved root or unsupported input")
            fingerprint = media.sha(path)
            require(fingerprint == asset["sha256"], "source mismatch")
            require(isinstance(asset.get("inspection_ref"), str) and asset["inspection_ref"].strip()
                    and isinstance(asset["protected"], list), "missing source inspection")
            if fingerprint in indexes:
                signals[name] = indexes[fingerprint]
            else:
                signals[name] = media.source_index(path, fingerprint, cache, context, analyze)
        stream = signals[name]
        a, b = interval(cut["source_frames"])
        pts = stream["pts"]
        require(b < len(pts), "cut exceeds source")
        require(all((pts[i+1]-pts[i])*Fraction(stream["time_base"])*fps == 1
                    for i in range(a, b)), "use the project PTS map for rate conversion")
        overlap = cut.get("dissolve_frames", 0)
        require(type(overlap) is int and 0 <= overlap < b-a and
                (not overlap or shots and end-overlap > shots[-1]["output_frames"][0]),
                "invalid dissolve")
        start = end-overlap
        end = start+b-a
        w, h = stream["width"], stream["height"]
        if _dimensions is not None:
            _dimensions[asset["sha256"]] = (w, h, len(pts)-1)
        crop = cut.get("crop") or [0, 0, w, h]
        x, y, cw, ch = crop
        require(all(type(v) is int for v in crop) and 0 <= x < x+cw <= w and
                0 <= y < y+ch <= h, "invalid crop")
        zoom = max(w/cw, h/ch)
        def flag(kind, **values):
            flags.append(dict(kind=kind, frame=start, **values))
        if not shots and b-a < fps:
            flag("short_opening", frames=b-a)
        if 2*(b-a) < fps:
            flag("short_shot", frames=b-a)
        if zoom > 1.5:
            flag("check_detail", zoom=round(zoom, 2))
        # Sample the clean sides of a dissolve, never the two mixed endpoints.
        final = index == len(plan["segments"])-1
        outgoing = 0 if final else plan["segments"][index+1].get("dissolve_frames", 0)
        require(type(outgoing) is int and outgoing >= 0, "invalid dissolve")
        fade = cut.get("fade_out_frames", 0)
        require(type(fade) is int and 0 <= fade <= b-a-overlap and (not fade or final),
                "invalid final fade")
        clean = a+overlap < b-outgoing-fade
        if last and clean:
            y0, s0 = last
            delta = abs(stream["YAVG"][a+overlap]-y0)
            sat = stream["SATAVG"][a+overlap]
            ratio = (max(s0, sat)+1)/(min(s0, sat)+1)
            if delta > 24 or ratio > 1.5:
                flag("check_color", luma_delta=round(delta, 1), saturation_ratio=round(ratio, 2))
        last = None
        if clean and not final:
            last = stream["YAVG"][b-outgoing-1], stream["SATAVG"][b-outgoing-1]
        for pair in asset["protected"]:
            lo, hi = interval(pair)
            require(hi < len(pts), "protection exceeds source")
            if max(lo, a) < min(hi, b):
                ranges.append([start+max(lo, a)-a, start+min(hi, b)-a])
                if lo > a or hi < b or zoom > 1 or overlap:
                    flag("check_protection_boundary", span=ranges[-1])
        shots.append(dict(source_hash=asset["sha256"], source_frames=[a, b],
                          output_frames=[start, end], crop=crop))
    key = hashlib.sha256(json.dumps(plan, sort_keys=True, allow_nan=False).encode()).hexdigest()
    return dict(plan_digest=key, frames=end, fps=fps, shots=shots, ranges=ranges,
                flags=flags, status="REVIEW" if flags else "PROVISIONAL")


def _ending_window(report, shot, note, span, count, high, overlap, fade):
    """Compare a marked visual release with the visible trim, without changing the edit."""
    a, b = shot["source_frames"]
    start, end = shot["output_frames"]
    clear = b-fade
    latest = min(count, b+max(0, high-end))
    window = dict(clear_source=[a+overlap, clear], cut=b, latest_end=latest,
                  fade_frames=fade, extra_frames=latest-b)
    # Look at the approach to the payoff even when the last source is exhausted.
    if len(report["shots"]) > 1 and ("release" in note or "settle" in note):
        window["lead_in_clear"] = report["clear_frames"][-3:-1]
        window["timeline_room"] = max(0, high-end)
    report["ending_window"] = window
    if "release" in note:
        lo, hi = span(note["release"])
        window["release"] = [lo, hi]
        window["shown"] = max(0, min(hi, clear)-max(lo, a+overlap))
        if lo < a+overlap:
            window["fit"] = "starts_before_clear"
        elif hi <= clear:
            window["fit"] = "visible"
        elif hi+fade <= latest:
            window.update(fit="shift_end", earliest_end=hi+fade)
        elif hi <= latest:
            window.update(fit="shorten_fade", max_fade=latest-hi)
        else:
            window["fit"] = "outside_duration"
        if window["fit"] != "visible":
            report["flags"].append(dict(kind="inspect_release", frame=start+max(0, clear-a-1)))
    elif report.get("clear_after_settle") == 0:
        report["flags"].append(dict(kind="inspect_release", frame=start+clear-a-1))


def _first_cut(plan, report, dimensions, options):
    """Compare observed source landmarks in displayed crop coordinates."""
    flags, blockers = report["flags"], []
    cuts = plan["segments"]
    low, high = options["bounds"]
    require(type(low) is type(high) is int and 0 < low <= high, "invalid duration bounds")
    if not low <= report["frames"] <= high:
        blockers.append(dict(kind="duration", bounds=[low, high]))
    required = options["required"]
    require(isinstance(required, list) and set(required) <= plan["sources"].keys(),
            "invalid required sources")
    for name in sorted(set(required) - {cut["source"] for cut in cuts}):
        blockers.append(dict(kind="missing_source", source=name))

    color_cuts = {f["frame"] for f in flags if f["kind"] == "check_color"}
    report["clear_frames"] = []
    previous = None
    previous_end = None
    for i, shot in enumerate(report["shots"]):
        start, end = shot["output_frames"]
        a, b = shot["source_frames"]
        x, y, cw, ch = shot["crop"]
        digest = shot["source_hash"]
        w, h, count = dimensions[digest]
        note = options["observations"].get(digest, {})
        require(isinstance(note, dict) and set(note) <= {"marks", "keep", "subject", "settle", "release", "unresolved_tail", "tilt"},
                "invalid source observations")

        require(isinstance(note.get("marks", {}), dict) and
                isinstance(note.get("tilt", {}), dict) and isinstance(note.get("keep", []), list),
                "invalid observation structure")

        def span(value):
            lo, hi = interval(value)
            require(hi <= count, "observation exceeds source")
            return lo, hi

        def mark(n):
            motion, row = note.get("marks", {}).get(str(n), [None, None])
            require(motion in (None, "left", "right", "still"), "invalid pan")
            require(row is None or type(row) is int and 0 <= row < h, "invalid horizon")
            if row is not None and not y <= row < y+ch:
                flags.append(dict(kind="horizon_cropped", frame=start+n-a))
                return motion, None
            return motion, Fraction(row-y, ch) if row is not None else None

        if (cw, ch) != (w, h):
            if "keep" not in note:
                blockers.append(dict(kind="inspect_edges", frame=start))
            for item in note.get("keep", []):
                lo, hi = span(item["span"])
                u, v, width, height = item["box"]
                require(all(type(n) is int for n in item["box"]) and
                        0 <= u < u+width <= w and 0 <= v < v+height <= h, "invalid keep box")
                if max(a, lo) < min(b, hi) and not (
                        x <= u and u+width <= x+cw and y <= v and v+height <= y+ch):
                    blockers.append(dict(kind="edge_loss", frame=start+max(a, lo)-a))

        overlap = cuts[i].get("dissolve_frames", 0)
        outgoing = cuts[i+1].get("dissolve_frames", 0) if i+1 < len(cuts) else 0
        fade = cuts[i].get("fade_out_frames", 0)
        clear_end = b-outgoing-fade
        visible = clear_end-a-overlap
        require(visible >= 0, "use the project timeline for overlapping dissolves")
        report["clear_frames"].append(visible)
        if visible < plan["fps"]:
            flags.append(dict(kind="brief_read", frame=start, clear_frames=visible))
        if previous:
            p, r = previous
            q, s = mark(a+overlap) if visible else (None, None)
            if None in (p, q, r, s):
                flags.append(dict(kind="inspect_join", frame=start))
            incoming = mark(a) if overlap else (q, s)
            mixed = overlap and {previous_end[0], incoming[0]} == {"left", "right"}
            if mixed or {p, q} == {"left", "right"}:
                flags.append(dict(kind="opposing_dissolve" if overlap else "pan_reversal",
                                  frame=start, overlap=overlap))
            for left, right in ((r, s), (previous_end[1], incoming[1])):
                if left is not None and right is not None and abs(left-right) > Fraction(1, 10):
                    flags.append(dict(kind="horizon_jump", frame=start, delta=round(float(right-left), 3),
                                      color_shift=start in color_cuts,
                                      clear_pair=[start-1, start+overlap] if None not in (r, s) else None))
                    break
        previous = mark(clear_end-1) if visible and i+1 < len(cuts) else (None, None)
        previous_end = mark(b-1) if outgoing else previous

        if "subject" in note:
            lo, hi = span(note["subject"])
            # A reused source may have a different subject in a later excerpt.
            if i == 0 or max(a, lo) < min(b, hi):
                readable = max(0, min(clear_end, hi) - max(a+overlap, lo))
                if not readable:
                    flags.append(dict(kind="subject_missing", frame=start))
                elif readable < hi-lo:
                    flags.append(dict(kind="partial_read", frame=start, shown=readable, marked=hi-lo))
                if readable and 2*(clear_end-hi) >= plan["fps"] and (not i or i < len(cuts)-1):
                    flags.append(dict(kind="hold_after_subject" if i else "opening_tail",
                                      frame=start+hi-a, frames=clear_end-hi))
        elif i == 0:
            flags.append(dict(kind="inspect_opening", frame=start))
        if i == len(cuts)-1:
            if fade:
                flags.append(dict(kind="inspect_fade", frame=end-fade, frames=fade))
                if not visible:
                    flags.append(dict(kind="no_clear_ending", frame=end-fade))
            terminal = clear_end-1 if visible else b-1
            tilts = note.get("tilt", {})
            for n in sorted({terminal, b-1}):
                tilt = tilts.get(str(n))
                if tilt is None:
                    if n == terminal:
                        flags.append(dict(kind="inspect_terminal_tilt", frame=start+n-a))
                    continue
                require(type(tilt) in (float, int) and -90 <= tilt <= 90, "invalid tilt")
                if abs(tilt) > 1:
                    flags.append(dict(kind="terminal_tilt", frame=start+n-a, degrees=tilt))
            tail = span(note["unresolved_tail"]) if "unresolved_tail" in note else None
            if tail and tail[0] <= b-1 < tail[1]:
                flags.append(dict(kind="cut_on_action", frame=end-1))
            if fade and tail and max(tail[0], clear_end) < min(tail[1], b):
                flags.append(dict(kind="fade_on_action", frame=start+max(tail[0], clear_end)-a))
            if "settle" not in note:
                flags.append(dict(kind="inspect_ending", frame=end-1))
            else:
                lo, hi = span(note["settle"])
                if a+overlap > lo or b < hi:
                    flags.append(dict(kind="ending_unresolved", frame=end-1))
                elif clear_end < hi:
                    flags.append(dict(kind="fade_over_ending", frame=start+max(lo, clear_end)-a,
                                      obscured_risk_frames=hi-max(lo, clear_end)))
                else:
                    report["clear_after_settle"] = clear_end-hi
            _ending_window(report, shot, note, span, count, high, overlap, fade)
    report.update(blockers=blockers, status="BLOCKED" if blockers else "REVIEW")


def shared_risks(first, second):
    """Pair like observations at the same source junction or editorial beat."""
    def keys(report):
        shots = report["shots"]
        grouped = {}
        for flag in report["flags"]:
            kind, frame = flag["kind"], flag["frame"]
            if kind in ("terminal_tilt", "cut_on_action", "ending_unresolved",
                        "fade_on_action", "fade_over_ending", "no_clear_ending", "inspect_release"):
                anchor = "end"
            elif kind == "opening_tail":
                anchor = "start"
            elif kind in ("pan_reversal", "opposing_dissolve", "check_color", "horizon_jump"):
                index = next(i for i, shot in enumerate(shots) if shot["output_frames"][0] == frame)
                anchor = tuple(s["source_hash"] for s in shots[index-1:index+1])
                if kind in ("pan_reversal", "opposing_dissolve"):
                    kind, anchor = "opposing_motion", tuple(sorted(anchor))
            elif kind in ("subject_missing", "partial_read", "brief_read", "short_shot", "check_detail", "check_protection_boundary"):
                anchor = next(s["source_hash"] for s in shots if s["output_frames"][0] == frame)
            else:
                continue
            grouped.setdefault((kind, anchor), []).append(frame)
        return grouped
    a, b = keys(first), keys(second)
    return [dict(kind=k[0], A=a[k], B=b[k]) for k in a if k in b]


def focus_plan(root, plan, cache, options, **kwargs):
    """Check one plan or substitute a single disputed shot or adjacent pair."""
    base = dict(options)
    patch = base.pop("patch", None)
    require(set(base) == {"bounds", "required", "observations"}, "invalid focus inputs")
    if "patch" not in options:
        return {"A": _evaluate(root, plan, cache, base, **kwargs)}
    require(isinstance(patch, dict) and set(patch) == {"at", "replace"}, "invalid patch")
    at, replacement = patch["at"], patch["replace"]
    cuts = plan["segments"]
    require(type(at) is int and at >= 0 and isinstance(replacement, list) and
            1 <= len(replacement) <= 2 and at+len(replacement) <= len(cuts), "invalid patch range")
    base["alternative"] = cuts[:at] + replacement + cuts[at+len(replacement):]
    return compare_plans(root, plan, cache, base, **kwargs)


def _evaluate(root, plan, cache, options, **kwargs):
    require(isinstance(options["observations"], dict) and
            set(options["observations"]) <= {v["sha256"] for v in plan["sources"].values()},
            "unknown observation source")
    for segment in plan["segments"]:
        require(isinstance(segment, dict) and ("crop" not in segment or
                isinstance(segment["crop"], list) and len(segment["crop"]) == 4),
                "expected a static crop rectangle")
    dimensions = {}
    report = inspect_plan(root, plan, cache, _dimensions=dimensions, **kwargs)
    _first_cut(plan, report, dimensions, options)
    report["limits"] = []
    last = report["shots"][-1]
    if (last["source_frames"][1] == dimensions[last["source_hash"]][2] and
            any(f["kind"] == "cut_on_action" for f in report["flags"])):
        report["limits"].append(dict(kind="no_postroll", frame=report["frames"]-1))
    return report


def compare_plans(root, plan, cache, options, **kwargs):
    require(set(options) == {"alternative", "bounds", "required", "observations"},
            "expected alternative, bounds, required and observations")
    require(isinstance(options["alternative"], list) and options["alternative"] != plan["segments"],
            "supply a different cut list")
    result = {"A": _evaluate(root, plan, cache, options, **kwargs),
              "B": _evaluate(root, dict(plan, segments=options["alternative"]), cache, options, **kwargs)}
    require(result["A"]["shots"] != result["B"]["shots"] or
            result["A"]["ending_window"]["fade_frames"] != result["B"]["ending_window"]["fade_frames"],
            "identical normalized cuts")
    result["shared"] = shared_risks(result["A"], result["B"])
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for arg in ("root", "plan", "cache"):
        cli.add_argument(arg, type=Path)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--focus", type=Path, help="source observations and optional local patch")
    mode.add_argument("--compare", type=Path, help="alternative and source observations JSON")
    cli.add_argument("--run-id")
    cli.add_argument("--source-packet", action="append", nargs=3, default=[],
                     metavar=("DIRECTORY", "MANIFEST_SHA256", "SOURCE_REVISION"))
    args = cli.parse_args()
    try:
        plan = json.loads(args.plan.read_text())
        kwargs = dict(run_id=args.run_id, packets=args.source_packet)
        if args.focus:
            output = focus_plan(args.root, plan, args.cache, json.loads(args.focus.read_text()), **kwargs)
        elif args.compare:
            output = compare_plans(args.root, plan, args.cache, json.loads(args.compare.read_text()),
                                   **kwargs)
        else:
            output = inspect_plan(args.root, plan, args.cache, **kwargs)
        print(json.dumps(output))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        cli.error(str(exc))
