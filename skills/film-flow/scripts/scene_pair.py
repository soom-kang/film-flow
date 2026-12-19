"""Owner-only comparison of two already rendered cuts. Never starts a worker."""

import json
import os
import secrets
import subprocess
from pathlib import Path

from capabilities_v6 import playback_eligible
from check_render_v6 import inspect_media, verify
from scene_render import FF, RATE, file_sha
from timebase_v6 import audio_boundary, q, require, srt_ms
from v6_policy import load_policy, roles
from v6_state import digest

ERRORS = (OSError, ValueError, IndexError, TypeError, KeyError, subprocess.SubprocessError)


def sealed(**data):
    return dict(data, digest=digest(data))


def content(report):
    return {k: report[k] for k in ("frames", "size", "color", "rgb_sha256", "audio")}


def normalized(rows, fps, start):
    """Compare cut-relative source anchors while validating the absolute output grid."""
    rate = q(fps)
    require(rate > 0 and start >= 0, "invalid comparison grid")

    def sample(i):
        return audio_boundary(i / rate, RATE, 0)

    result = []
    for i, row in enumerate(rows, start):
        offset = row["cut_offset"]
        require(type(offset) is int and 0 <= offset <= i, "invalid cut offset")
        lo = sample(i)
        require(row["audio_samples"] == [lo, sample(i + 1)], "audio grid")
        origin = row["source_sample"]
        if origin is not None:
            require(type(origin) is int, "invalid sample")
            origin -= lo - sample(i - offset)
        result.append(dict(row, audio_samples=None, source_sample=origin))
    return result


def repeated_context(rows, edge):
    def identity(items):
        return [(r["source_digest"], r["stream"], r["index"], r["pts"]) for r in items]

    return bool(edge) and identity(rows) == identity(edge)


def verify_pair(pair):
    try:
        require(
            "audio_applicable" not in pair and pair["run_id"] and pair["revision"] > 0,
            "missing pair binding or audio override",
        )
        before, after = pair["context"]
        low, high = pair["length"]
        require(
            all(type(x) is int and x >= 0 for x in (before, after, low, high))
            and low <= high
            and type(pair["allow_silence"]) is bool
            and type(pair["audio_criterion"]) is bool,
            "constraints",
        )
        criteria = pair["criteria"]
        require(
            criteria
            and len(set(criteria)) == len(criteria)
            and all(isinstance(x, str) and x.strip() for x in criteria),
            "criteria",
        )
        reports = {}
        shared = []
        sound = []
        require(set(pair["arms"]) == set("AB"), "exactly two arms")
        for key in "AB":
            arm = pair["arms"][key]
            plan, receipt = arm["plan"], arm["receipt"]
            require(
                arm["edl_sha256"] == digest(plan) and arm["render_sha256"] == receipt["render_sha256"],
                "changed arm",
            )
            qc = verify(arm["path"], plan, receipt, arm.get("observations"))
            require(qc["status"] == "PASS", qc.get("reason", "arm QC"))
            rows = receipt["source_frame_map"]
            n = len(rows)
            require(low <= n <= high and before + after < n, "context or length")
            shared.append(
                [
                    plan["source_sha256"],
                    plan["fps"],
                    plan["protection"],
                    plan["cues"],
                    qc["size"],
                    qc["color"],
                    qc["audio"]["channels"],
                    rows[:before],
                    normalized(rows[-after:], plan["fps"], n - after) if after else [],
                ]
            )
            sound.append(bool(qc["audio"]["signals"]))
            if any(c[-1] for c in plan["cuts"]) and not sound[-1]:
                require(arm.get("silent_source_ref") and pair["allow_silence"], "lost audio")
            reports[key] = content(qc)
        require(shared[0] == shared[1], "different constraints or context")
        require(
            pair["arms"]["A"]["plan"]["cuts"] != pair["arms"]["B"]["plan"]["cuts"]
            or pair["arms"]["A"]["plan"].get("editor_effects")
            != pair["arms"]["B"]["plan"].get("editor_effects"),
            "identical EDL",
        )
        require(reports["A"] != reports["B"], "identical decoded content")
        require(all(sound) or pair["allow_silence"], "silence not authorized")
        body = {
            k: pair[k]
            for k in (
                "run_id",
                "revision",
                "criteria",
                "context",
                "length",
                "allow_silence",
                "audio_criterion",
                "sessions",
            )
        }
        body["arms"] = {
            k: [v["edl_sha256"], v["render_sha256"], v["receipt"]["digest"]]
            for k, v in pair["arms"].items()
        }
        return sealed(
            status="PASS",
            pair_digest=digest(body),
            reports=reports,
            audio_applicable=any(sound) or pair["audio_criterion"],
        )
    except ERRORS as exc:
        return sealed(status="BLOCKED", reason=str(exc), pair_digest=None)


def check_blind(blind, report):
    root = Path(blind["folder"])
    pin = root.parent / "mapping.json"
    require(
        not pin.is_symlink()
        and not root.is_symlink()
        and json.loads(pin.read_text()) == blind
        and blind["pair_digest"] == report["pair_digest"]
        and set(blind["map"].values()) == set("AB")
        and set(root.iterdir()) == {root / "X.mp4", root / "Y.mp4"},
        "mapping changed",
    )
    for label in "XY":
        path = root / (label + ".mp4")
        require(
            not path.is_symlink()
            and path.stat().st_mtime_ns == 0
            and file_sha(path) == blind[label.lower() + "_sha256"],
            "neutral copy changed",
        )


def prepare_blind(pair, private_root):
    report = verify_pair(pair)
    require(report["status"] == "PASS", report.get("reason", "pair"))
    root = Path(private_root).absolute()
    pin = root / "mapping.json"
    if root.exists():
        require(not root.is_symlink() and not pin.is_symlink() and pin.is_file(), "unresolved assignment")
        saved = json.loads(pin.read_text())
        check_blind(saved, report)
        return saved
    root.mkdir(mode=0o700)
    folder = root / "review"
    folder.mkdir(mode=0o700)
    mapping = dict(zip("XY", "BA" if secrets.randbelow(2) else "AB"))
    blind = dict(map=mapping, folder=str(folder), pair_digest=report["pair_digest"])
    for label, key in mapping.items():
        arm = pair["arms"][key]
        path = folder / (label + ".mp4")
        subprocess.run(
            FF
            + [
                "-i",
                str(Path(arm["path"]).absolute()),
                "-map",
                "0:v:0",
                "-map",
                "0:a:0",
                "-map_metadata",
                "-1",
                "-map_metadata:s",
                "-1",
                "-map_chapters",
                "-1",
                "-c",
                "copy",
                "-fflags",
                "+bitexact",
                str(path),
            ],
            check=True,
            timeout=300,
        )
        require(inspect_media(path, arm["plan"]["fps"]) == report["reports"][key], "remux mismatch")
        path.chmod(0o400)
        os.utime(path, ns=(0, 0))
        blind[label.lower() + "_sha256"] = file_sha(path)
    with pin.open("x") as out:
        json.dump(blind, out)
    check_blind(blind, report)
    return blind


def observation(pair, o, label, report):
    item = o[label]
    blind = pair["blind"]
    key = blind["map"][label]
    video = blind[label.lower() + "_sha256"]
    duration = srt_ms(report["reports"][key]["frames"] / q(pair["arms"][key]["plan"]["fps"]))
    required = report["audio_applicable"]
    require(
        o[label.lower() + "_sha256"] == video == item["media_sha256"]
        and item["run_id"] == pair["run_id"]
        and item["observer_ref"] == o["observer_ref"]
        and item["duration_ms"] == duration
        and item["playback"] == "PASS"
        and item["observations_ref"]
        and (not required or item["audio"] == "PASS"),
        "wrong observation subject",
    )
    if o["route"] == "user":
        require(
            o["consent"] is True
            and item["speed"] == 1
            and item["segments"] == [[0, duration, duration]]
            and (not required or item["audio_output"] is True)
            and item["observations"]
            and all(0 <= n["at_ms"] < duration and n["note"].strip() for n in item["observations"]),
            "incomplete human review",
        )
    else:
        env = o["environment"]
        expected = roles(load_policy()[0], "quality-first", True)["scene_selector"]
        require(
            o["route"] == "model"
            and o["parent"] is None
            and o["neutral"] is True
            and o["task_id"]
            and o["dispatch_id"]
            and env["model"] == expected["model"]
            and env["effective_effort"] == expected["effort"]
            and o["capability_ref"] == pair["capability"]["capability_ref"]
            and playback_eligible(pair["capability"], env, item, video, required),
            "selector unavailable",
        )
    require(
        type(item["mandatory"]) is bool
        and len(item["scores"]) == len(item["notes"]) == len(pair["criteria"])
        and all(type(v) is int for v in item["scores"])
        and all(isinstance(n, str) and n.strip() for n in item["notes"]),
        "incomplete criteria",
    )


def select_scene(pair, observations, criteria):
    try:
        report = verify_pair(pair)
        require(report["status"] == "PASS", "pair failed")
        b = pair["blind"]
        check_blind(b, report)
        o = observations
        require(
            criteria == pair["criteria"]
            and o["pair_digest"] == report["pair_digest"]
            and o["observer_ref"]
            and o["observer_ref"] not in pair["sessions"],
            "observer or criteria",
        )
        for label in "XY":
            observation(pair, o, label, report)
        eligible = [label for label in "XY" if o[label]["mandatory"]]
        require(eligible, "neither arm meets requirements")
        label = max(eligible, key=lambda label: (o[label]["scores"], b["map"][label] == "A"))
        reason = "mandatory"
        if len(eligible) == 2:
            reason = next(
                (k for k, x, y in zip(criteria, o["X"]["scores"], o["Y"]["scores"]) if x != y),
                "tie: original default",
            )
        key = b["map"][label]
        arm = pair["arms"][key]
        start, tail = pair["context"]
        rows = arm["receipt"]["source_frame_map"]
        effects = [
            dict(e, span=[v - start for v in e["span"]]) for e in arm["plan"].get("editor_effects", [])
        ]
        return sealed(
            status="PASS",
            run_id=pair["run_id"],
            candidate=key,
            reason=reason,
            pair_digest=report["pair_digest"],
            criteria_digest=digest(criteria),
            observations_digest=digest(o),
            selected_edl_sha256=arm["edl_sha256"],
            before=rows[:start],
            after=rows[len(rows) - tail :],
            core=rows[start : len(rows) - tail],
            effects=effects,
            fps=arm["plan"]["fps"],
        )
    except ERRORS as exc:
        return sealed(status="BLOCKED", reason=str(exc), selected_edl_sha256=None, candidate=None)


def verify_applied(decision, timeline, timebase):
    """Compare an independently extracted core and its complete track effects."""
    try:
        require(
            timeline["decision_digest"]
            == decision["digest"]
            == digest({k: v for k, v in decision.items() if k != "digest"})
            and decision["selected_edl_sha256"]
            and q(timebase) == q(decision["fps"]),
            "decision",
        )
        a, b = timeline["core_range"]
        rows = timeline["source_frame_map"]
        before, after = decision["before"], decision["after"]
        left, right = a - len(before), b + len(after)
        require(0 <= left <= a < b <= right <= len(rows), "missing context")
        chosen = before + decision["core"] + after
        require(
            normalized(rows[left:right], timebase, left) == normalized(chosen, timebase, 0),
            "selection or context changed",
        )
        require(
            not repeated_context(rows[max(0, left - len(before)) : left], before)
            and not repeated_context(rows[right : right + len(after)], after),
            "duplicate context",
        )
        effects = []
        for effect in timeline["effects"]:
            x, y = effect["span"]
            require(
                0 <= x < y <= len(rows)
                and effect["track"]
                and effect["keyframes"]
                and 0 <= effect["handle"][0] < effect["handle"][1],
                "invalid effect or handle",
            )
            effects.append(dict(effect, span=[x - a, y - a]))
        require(effects == decision["effects"], "effect ownership")
        return sealed(
            status="PASS",
            applied_edl_digest=decision["selected_edl_sha256"],
            decision_digest=decision["digest"],
            timeline_digest=digest(timeline),
        )
    except ERRORS as exc:
        return sealed(status="FAIL", reason=str(exc))
