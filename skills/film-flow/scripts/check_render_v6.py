"""Independent full decode of the pinned lossless v6 reference output."""

import hashlib
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from check_render import protection_gaps
from scene_render import RATE, decode, file_sha, mapping, probe, signals, subtitles
from timebase_v6 import audio_boundary, protection_span, q, require
from v6_state import digest


def inspect_media(path, fps):
    meta = probe(path)
    pts = meta["source_pts"]
    require(
        all((t - pts[0]) * q(meta["base"]) == i / q(fps) for i, t in enumerate(pts + [meta["end"]])),
        "CFR drift",
    )
    require(meta["offset"] == "0", "expected aligned audio")
    with TemporaryDirectory() as folder:
        video, pcm = decode(path, meta, folder)
        facts = signals(pcm, meta["channels"], RATE // 100)
        require(facts["samples"] == audio_boundary(len(pts) / q(fps), RATE, 0), "sample drift")
        return dict(
            frames=len(pts), size=meta["size"], color=meta["color"], rgb_sha256=file_sha(video), audio=facts
        )


def verify(path, plan, receipt, observations=None):
    path = Path(path)
    try:
        require(
            receipt["digest"] == digest({k: v for k, v in receipt.items() if k != "digest"})
            and receipt["plan_digest"] == digest(plan),
            "receipt mismatch",
        )
        require(file_sha(path) == receipt["render_sha256"], "changed file")
        if "editor_effects" in plan:
            require(receipt.get("editor_digest"), "editor evidence required")
        expected = mapping(plan, receipt)
        require(receipt["source_frame_map"] == expected, "source mapping")
        decoded = inspect_media(path, plan["fps"])
        count = len(expected)
        require(
            decoded["frames"] == count
            and all(decoded[k] == receipt[k] for k in ("size", "audio", "rgb_sha256")),
            "decoded content mismatch",
        )
        cues = subtitles(plan, count)
        subtitle_sha256 = None
        if cues:
            subtitle = path.with_suffix(".srt")
            require(
                not subtitle.is_symlink() and subtitle.read_bytes() == cues.encode("utf-8"),
                "subtitle mismatch",
            )
            subtitle_sha256 = hashlib.sha256(cues.encode("utf-8")).hexdigest()
        spans = [list(protection_span(a, b, plan["fps"], count)) for a, b in plan["protection"]]
        require(not any(protection_gaps(spans, observations or {}, count).values()), "protection")
        require(file_sha(path) == receipt["render_sha256"], "file changed during verification")
        report = dict(
            decoded,
            status="PASS",
            render_sha256=receipt["render_sha256"],
            receipt_digest=receipt["digest"],
            subtitle_sha256=subtitle_sha256,
            protection_digest=digest(observations or {}),
        )
    except (OSError, ValueError, TypeError, KeyError, IndexError, subprocess.SubprocessError) as exc:
        report = dict(status="BLOCKED", reason=str(exc))
    return dict(report, digest=digest(report))


def editor_receipt(source, plan, evidence):
    """Bind an owner-verified editor export to its independent reference measurements.
    The export attests effect provenance. This function cannot infer effects from pixels.
    """
    require(
        file_sha(Path(source)) == plan["source_sha256"]
        and evidence["provenance"]
        and evidence["edl_sha256"] == digest(plan),
        "editor provenance",
    )
    meta = probe(source)
    rows = mapping(plan, meta)
    require(
        rows == evidence["source_frame_map"] and plan["editor_effects"] == evidence["effects"],
        "editor mapping",
    )
    for fx in plan["editor_effects"]:
        lo, hi = fx["handle"]
        a, b = fx["span"]
        x, y = fx["audio_samples"]
        require(
            all(type(i) is int for i in (lo, hi, a, b, x, y))
            and 0 <= lo < hi <= len(meta["source_pts"])
            and 0 <= a < b <= len(rows)
            and 0 <= x < y <= rows[-1]["audio_samples"][1]
            and fx["source_digest"] == plan["source_sha256"]
            and fx["track"]
            and fx["keyframes"],
            "invalid editor effect",
        )
    receipt = dict(
        meta,
        plan_digest=digest(plan),
        render_sha256=evidence["render_sha256"],
        source_frame_map=rows,
        rgb_sha256=evidence["rgb_sha256"],
        audio=evidence["audio"],
        editor_digest=digest(evidence),
    )
    return dict(receipt, digest=digest(receipt))
