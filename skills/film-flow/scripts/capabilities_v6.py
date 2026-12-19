"""Owner-side scoring of independent synthetic probes and continuous playback."""

import re
from copy import deepcopy

SENSES = (
    "image_understanding",
    "temporal_understanding",
    "audio_understanding",
    "speech_understanding",
    "audio_visual_sync",
    "realtime_playback_review",
)
SAMPLES = {
    "source_analysis",
    "secondary_analysis",
    "narrative_analysis",
    "visual_analysis",
    "visual_review",
    "creative_planner",
    "direction_reviewer",
}


def _ref(value):
    return isinstance(value, str) and value.strip().lower() not in ("", "unavailable", "unknown")


def _refs(d, names):
    return isinstance(d, dict) and all(_ref(d.get(k)) for k in names.split())


def _environment(env):
    return _refs(env, "model effective_effort cli_version tool_version input_format") and (
        env["effective_effort"] in ("medium", "high", "xhigh")
        and env["input_format"] in ("video", "frames", "sheet", "still")
    )


def _display(p, sha, cap_ref):
    if not (
        _refs(p, "run_id observer_ref receipt_ref capability_ref")
        and _ref(sha)
        and re.fullmatch("[a-f0-9]{64}", sha)
        and p.get("media_sha256") == sha
        and p["capability_ref"] == cap_ref
        and type(p.get("speed")) is int
        and p["speed"] == 1
        and type(p.get("duration_ms")) is int
        and p["duration_ms"] > 0
        and type(p.get("audio_output")) is bool
        and isinstance(p.get("segments"), list)
        and isinstance(p.get("observations"), list)
        and p["observations"]
    ):
        return False
    end = 0
    for segment in p["segments"]:
        if not (isinstance(segment, list) and len(segment) == 3 and all(type(t) is int for t in segment)):
            return False
        a, b, elapsed = segment
        if a != end or b <= a or elapsed != b - a:
            return False
        end = b
    return end == p["duration_ms"] and all(
        _refs(obs, "note") and type(obs.get("at_ms")) is int and 0 <= obs["at_ms"] < end
        for obs in p["observations"]
    )


def _timed(actual, key):
    if not (isinstance(actual, list) and actual and len(actual) == len(key)):
        return False
    return all(
        isinstance(item, list)
        and len(item) == 2
        and item[0] == label
        and type(item[1]) is int
        and item[1] >= 0
        and abs(item[1] - at) <= 250
        for item, (label, at) in zip(actual, key)
    )


def evaluate(observation, key):
    """Score one owner-verified input route. Never include the private key in results."""
    o = observation
    env = o.get("environment")
    result = dict.fromkeys(SENSES, "BLOCKED")
    record = dict(environment=deepcopy(env), requested=deepcopy(o.get("requested")), results=result)
    for k in (
        "capability_ref",
        "dispatch_ref",
        "receipt_ref",
        "media_sha256",
        "observer_ref",
        "still_ref",
        "silent_ref",
        "still_sha256",
        "silent_sha256",
    ):
        record[k] = o.get(k)
    if not (
        _environment(env)
        and env == o.get("requested")
        and _refs(o, "dispatch_ref observer_ref capability_ref")
    ):
        return record
    if o.get("rejected") is True:
        record["results"] = dict.fromkeys(SENSES, "FAIL")
        return record
    if not (
        o.get("direct") is True
        and _refs(o, "receipt_ref media_sha256")
        and re.fullmatch("[a-f0-9]{64}", o["media_sha256"])
        and o["media_sha256"] == key.get("media_sha256")
    ):
        return record
    fmt = env["input_format"]
    result.update(dict.fromkeys(SENSES, "NOT_RUN"))

    def score(sense, name, correct, evidence=True):
        if name not in o or not evidence:
            result[sense] = "BLOCKED"
        else:
            result[sense] = "PASS" if correct else "FAIL"

    still = _refs(o, "still_ref still_sha256") and o["still_sha256"] == key["still_sha256"]
    score("image_understanding", "still", _ref(key["still"]) and o.get("still") == key["still"], still)
    if fmt == "still":
        return record
    score("temporal_understanding", "motion", _timed(o.get("motion"), key["motion"]))
    if fmt != "video":
        return record
    control = (
        _refs(o, "silent_ref silent_sha256")
        and o["silent_sha256"] == key["silent_sha256"]
        and o["silent_sha256"] != o["media_sha256"]
        and "silent" in o
    )
    score(
        "audio_understanding",
        "sounds",
        _timed(o.get("sounds"), key["sounds"]) and o.get("silent") is True,
        control,
    )
    score("speech_understanding", "speech", _ref(key["speech"]) and o.get("speech") == key["speech"])
    score("audio_visual_sync", "sync", bool(key["sync"]) and o.get("sync") == key["sync"])
    p = o.get("playback")
    if p is not None:
        display = (
            _display(p, key["media_sha256"], o["capability_ref"])
            and p["duration_ms"] == key["duration_ms"]
            and p["observer_ref"] == o["observer_ref"]
        )
        score("realtime_playback_review", "playback", display)
        if display:
            record["display_ref"] = p["receipt_ref"]
            if not p["audio_output"]:
                result["audio_understanding"] = "BLOCKED"
    return record


def _passed(cap, *names):
    return (
        isinstance(cap, dict)
        and _environment(cap.get("environment"))
        and _refs(cap, "capability_ref")
        and isinstance(cap.get("results"), dict)
        and all(cap["results"].get(name) == "PASS" for name in names)
    )


def _ready(cap, audio):
    return (
        _passed(cap, "image_understanding", "temporal_understanding", "realtime_playback_review")
        and cap["environment"]["input_format"] == "video"
        and type(audio) is bool
        and (not audio or _passed(cap, "audio_understanding", "audio_visual_sync"))
    )


def playback_eligible(capability, environment, playback, media_sha256, audio_required):
    """Caller pins run, expected duration and observer to the media/dispatch."""
    return (
        _ready(capability, audio_required)
        and environment == capability["environment"]
        and _display(playback, media_sha256, capability["capability_ref"])
        and (not audio_required or playback["audio_output"])
    )


def route(role, sample=None, direct=None, audio_required=False, measured=None):
    """Decide eligibility only. A candidate still needs its own observations."""
    if role == "scene_selector":
        return "PASS" if _ready(direct or sample, audio_required) else "WAIT_HUMAN"
    if role in ("technical_reviewer", "source_preparation"):
        return "PASS" if measured == "PASS" else "BLOCKED"
    if (
        role not in SAMPLES
        or not _passed(sample, "image_understanding", "temporal_understanding")
        or sample["environment"]["input_format"] not in ("sheet", "frames")
    ):
        return "BLOCKED"
    if role != "direction_reviewer":
        return "PASS"
    if not _ready(direct, False):
        return "WAIT_PLAYBACK"
    if any(
        direct["environment"][k] != sample["environment"][k]
        for k in ("model", "effective_effort", "cli_version", "tool_version")
    ):
        return "WAIT_PLAYBACK"
    return "PASS" if _ready(direct, audio_required) else "WAIT_AUDIO"


def selection_route(capability, consent=None, audio_required=True):
    if _ready(capability, audio_required):
        return "MODEL"
    if consent is True:
        return "USER"
    return "DECLINED" if consent is False else "WAIT_HUMAN"


def synthetic_controls(folder, answer):
    """Generate a local motion/tone probe and private key. No speech or worker calls."""
    import json
    import os
    import secrets
    import subprocess
    import tempfile
    from pathlib import Path

    import numpy as np
    from scene_render import FF, file_sha
    from timebase_v6 import require

    folder, answer = Path(folder), Path(answer)
    require(
        not answer.resolve().is_relative_to(folder.resolve())
        and not answer.exists()
        and not answer.is_symlink(),
        "separate new owner key required",
    )
    folder.mkdir(mode=0o700)
    rng = secrets.SystemRandom()
    sequence = rng.sample(
        [("cyan", (0, 255, 255)), ("yellow", (255, 255, 0)), ("magenta", (255, 0, 255))], 3
    )
    positions = rng.sample([("left", 8), ("center", 68), ("right", 128)], 3)
    starts = [i + rng.randrange(7) for i in (12, 48, 84)]
    motion = [[c + "-" + p, round(1000 * t / 24)] for (c, _), (p, _), t in zip(sequence, positions, starts)]
    pcm = np.zeros(48000 * 5, dtype="<i2")
    sounds, sync, samples_at = [], [], []
    for frame, (label, hz) in zip(starts, rng.sample([("high", 880), ("low", 220)], 2)):
        shift = rng.choice([-8, 8])
        sample = (frame + shift) * 2000
        samples_at.append(sample)
        pcm[sample : sample + 9600] = np.sin(2 * np.pi * hz * np.arange(9600) / 48000) * 12000
        sounds.append([label, round(sample / 48)])
        sync.append("before" if shift < 0 else "after")
    with tempfile.TemporaryDirectory(dir=answer.parent) as tmp:
        raw, audio = Path(tmp) / "raw", Path(tmp) / "audio"
        with raw.open("wb") as out:
            for frame in range(120):
                rgb = np.zeros((90, 160, 3), dtype="uint8")
                for i, t in enumerate(starts):
                    if t <= frame < t + 18:
                        x = positions[i][1]
                        y = 10 + 2 * (frame - t)
                        rgb[y : y + 24, x : x + 24] = sequence[i][1]
                out.write(rgb.tobytes())
        for name, samples in (("one", pcm), ("two", np.zeros_like(pcm))):
            audio.write_bytes(samples.tobytes())
            subprocess.run(
                FF
                + [
                    "-f",
                    "rawvideo",
                    "-pixel_format",
                    "rgb24",
                    "-video_size",
                    "160x90",
                    "-framerate",
                    "24",
                    "-i",
                    str(raw),
                    "-f",
                    "s16le",
                    "-ar",
                    "48000",
                    "-ac",
                    "1",
                    "-i",
                    str(audio),
                    "-c:v",
                    "libx264rgb",
                    "-crf",
                    "0",
                    "-c:a",
                    "alac",
                    str(folder / (name + ".mp4")),
                ],
                check=True,
                timeout=60,
            )
    subprocess.run(
        FF
        + [
            "-i",
            str(folder / "one.mp4"),
            "-vf",
            f"select=eq(n\\,{starts[1]})",
            "-frames:v",
            "1",
            str(folder / "image.png"),
        ],
        check=True,
        timeout=60,
    )
    key = dict(
        motion=motion,
        sounds=sounds,
        samples_at=samples_at,
        still=motion[1][0],
        duration_ms=5000,
        sync=sync,
        speech=None,
        media_sha256=file_sha(folder / "one.mp4"),
        silent_sha256=file_sha(folder / "two.mp4"),
        still_sha256=file_sha(folder / "image.png"),
    )
    with os.fdopen(os.open(answer, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as out:
        json.dump(key, out)
    return key
