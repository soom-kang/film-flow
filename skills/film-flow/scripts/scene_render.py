"""Offline lossless cut renderer. Local sources on one timeline, exact output grid."""

import hashlib
import json
import os
import subprocess
from array import array
from pathlib import Path
from tempfile import TemporaryDirectory

from media import sha as file_sha
from timebase_v6 import Grid, audio_boundary, q, quantize, require
from v6_state import digest

RATE = 48000
FF = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-n"]


def signals(pcm, channels, gap):
    """Nonzero PCM clusters separated by at least gap zero sample frames."""
    require(channels in (1, 2) and len(pcm) % (2 * channels) == 0 and gap > 0, "invalid PCM")
    samples = array("h", pcm)
    ranges = []
    for i in range(len(samples) // channels):
        if samples[i * channels] or (channels == 2 and samples[i * 2 + 1]):
            if not ranges or i - ranges[-1][1] >= gap:
                ranges.append([i, i + 1])
            else:
                ranges[-1][1] = i + 1
    return dict(
        signals=ranges,
        pcm_sha256=hashlib.sha256(pcm).hexdigest(),
        samples=len(samples) // channels,
        channels=channels,
        gap=gap,
    )


def annotate(facts, notes):
    require(set(notes) <= {"speech", "music", "uncertainty"}, "measurement override")
    return dict(measured=facts, interpretation=notes)


def display_rotation(stream):
    angle = next((item["rotation"] for item in stream.get("side_data_list", []) if "rotation" in item), 0)
    require(
        angle % 90 == 0 and stream.get("sample_aspect_ratio", "1:1") == "1:1",
        "unsupported display transform",
    )
    return angle % 360


def probe(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "local file required")
    data = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-protocol_whitelist",
                "file",
                "-show_streams",
                "-show_frames",
                "-show_entries",
                "frame=media_type,pts,duration,nb_samples:stream=index,codec_type,width,height,time_base,sample_rate,channels,color_space,color_range,color_transfer,color_primaries,pix_fmt,sample_aspect_ratio:stream_side_data=rotation",
                "-of",
                "json",
                str(path.absolute()),
            ],
            timeout=300,
        )
    )
    videos = [s for s in data["streams"] if s["codec_type"] == "video"]
    tracks = [s for s in data["streams"] if s["codec_type"] == "audio"]
    require(
        len(videos) == 1
        and len(tracks) <= 1
        and all(s["codec_type"] in ("video", "audio", "data") for s in data["streams"]),
        "streams",
    )
    v = videos[0]
    rotation = display_rotation(v)
    require(v.get("color_transfer") not in ("smpte2084", "arib-std-b67"), "HDR needs color management")
    frames = [f for f in data["frames"] if f["media_type"] == "video"]
    pts = [f["pts"] for f in frames]
    require(pts and frames[-1].get("duration", 0) > 0, "missing final duration")
    base = q(v["time_base"])
    offset = None
    channels = 1
    if tracks:
        a = tracks[0]
        channels = a["channels"]
        require(
            int(a["sample_rate"]) in (44100, RATE) and channels in (1, 2), "need 44.1 or 48 kHz mono/stereo"
        )
        audio = [f for f in data["frames"] if f["media_type"] == "audio"]
        require(
            audio
            and all(
                (y["pts"] - x["pts"]) * q(a["time_base"]) * int(a["sample_rate"]) == x["nb_samples"]
                for x, y in zip(audio, audio[1:])
            ),
            "missing or discontinuous audio",
        )
        offset = str(audio[0]["pts"] * q(a["time_base"]) - pts[0] * base)
    return dict(
        source_pts=pts,
        end=pts[-1] + frames[-1]["duration"],
        base=str(base),
        size=[v["height"], v["width"]] if rotation % 180 else [v["width"], v["height"]],
        rotation=rotation,
        stream=v["index"],
        channels=channels,
        offset=offset,
        color=[
            v.get(k) for k in ("color_range", "color_space", "color_transfer", "color_primaries", "pix_fmt")
        ],
    )


def mapping(plan, meta):
    fps = q(plan["fps"])
    require(fps > 0 and plan["cuts"], "invalid scene")
    multi = "sources" in plan
    if multi:
        require(
            digest(plan["sources"]) == plan["source_sha256"]
            and set(plan["sources"]) == set(meta["sources"]),
            "source inventory",
        )
    grids = {}
    rows = []
    for cut in plan["cuts"]:
        if multi:
            key, first, length, sound = cut
            item = meta["sources"][key]
            source_hash = plan["sources"][key]
        else:
            first, length, sound = cut
            key = None
            item = meta
            source_hash = plan["source_sha256"]
        pts = item["source_pts"]
        base = q(item["base"])
        if key not in grids:
            grids[key] = Grid([i * base for i in pts], item["end"] * base)
        grid = grids[key]
        require(
            type(first) is int
            and 0 <= first < len(pts)
            and type(length) is int
            and length > 0
            and type(sound) is bool
            and (not sound or item["offset"] is not None),
            "bad cut",
        )
        start = pts[first] * base
        require(start + length / fps <= grid.end, "insufficient handle")
        # Quantize the splice once. Within a cut consume contiguous samples even
        # when source and output clocks have different fractional phases.
        output_start = audio_boundary(len(rows) / fps, RATE, 0)
        if sound:
            source_start = audio_boundary(start - pts[0] * base, RATE, item["offset"])
        for i in range(length):
            idx = grid.at(start + i / fps)
            j = len(rows)
            lo, hi = [audio_boundary(k / fps, RATE, 0) for k in (j, j + 1)]
            sample = source_start + lo - output_start if sound else None
            rows.append(
                dict(
                    source_digest=source_hash,
                    cut_offset=i,
                    stream=item["stream"],
                    pts=pts[idx],
                    speed="1",
                    effects=[],
                    audio_samples=[lo, hi],
                    source_sample=sample,
                    index=idx,
                )
            )
    return rows


def decode(path, meta, folder, size=None, channels=None):
    w, h = size or meta["size"]
    rgb, pcm = Path(folder) / "video", Path(folder) / "audio"
    cmd = FF + [
        "-protocol_whitelist",
        "file",
        "-i",
        str(Path(path).absolute()),
        "-map",
        "0:v:0",
        "-vf",
        f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1",
        "-fps_mode",
        "passthrough",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        str(rgb),
    ]
    if meta["offset"] is not None:
        cmd += [
            "-map",
            "0:a:0",
            "-ar",
            str(RATE),
            "-ac",
            str(channels or meta["channels"]),
            "-f",
            "s16le",
            str(pcm),
        ]
    subprocess.run(cmd, check=True, timeout=600)
    require(rgb.stat().st_size == w * h * 3 * len(meta["source_pts"]), "decode count")
    return rgb, pcm.read_bytes() if pcm.exists() else b""


def subtitles(plan, count):
    def clock(ms):
        h, r = divmod(ms, 3600000)
        m, r = divmod(r, 60000)
        return f"{h:02}:{m:02}:{r // 1000:02},{r % 1000:03}"

    cues = quantize(plan["cues"], count / q(plan["fps"]))
    return "".join(f"{i}\n{clock(a)} --> {clock(b)}\n{text}\n\n" for i, (a, b, text) in enumerate(cues, 1))


def render(source, plan, destination):
    require(
        set(plan) - {"sources"} == {"fps", "source_sha256", "cuts", "cues", "protection"},
        "unsupported local EDL, use verified editor",
    )
    dst = Path(destination)
    require(dst.suffix == ".mp4" and not dst.exists() and not dst.is_symlink(), "new MP4 required")
    require(
        not dst.with_suffix(".srt").exists() and not dst.with_suffix(".srt").is_symlink(),
        "existing subtitle",
    )
    multi = "sources" in plan
    paths = source if multi else {"single": source}
    hashes = plan["sources"] if multi else {"single": plan["source_sha256"]}
    require(
        isinstance(paths, dict)
        and paths
        and set(paths) == set(hashes)
        and all(isinstance(k, str) and k for k in paths),
        "source keys",
    )
    require(len(set(hashes.values())) == len(paths), "use one key per distinct source")
    inputs = {}
    for key, path in paths.items():
        require(file_sha(Path(path)) == hashes[key], "source changed")
        inputs[key] = probe(path)
    if multi:
        # A stable canvas across both comparison arms, regardless of first cut.
        meta = dict(
            sources=inputs,
            size=inputs[sorted(inputs)[0]]["size"],
            channels=max(i["channels"] for i in inputs.values()),
        )
    else:
        meta = inputs["single"]
    rows = mapping(plan, meta)
    cues = subtitles(plan, len(rows))
    w, h = meta["size"]
    stride = 2 * meta["channels"]
    with TemporaryDirectory(dir=dst.parent) as tmp:
        raw = Path(tmp) / "frames"
        audio = Path(tmp) / "samples"
        with raw.open("wb") as frames, audio.open("wb") as samples:
            for key, path in paths.items():
                selected = [(j, row) for j, row in enumerate(rows) if row["source_digest"] == hashes[key]]
                if not selected:
                    continue
                with TemporaryDirectory(dir=tmp) as part:
                    rgb, pcm = decode(path, inputs[key], part, meta["size"], meta["channels"])
                    require(file_sha(Path(path)) == hashes[key], "source changed during decode")
                    with rgb.open("rb") as video:
                        for j, row in selected:
                            video.seek(row["index"] * w * h * 3)
                            frames.seek(j * w * h * 3)
                            frames.write(video.read(w * h * 3))
                            lo, hi = row["audio_samples"]
                            samples.seek(lo * stride)
                            length = hi - lo
                            sample = row["source_sample"]
                            if sample is None:
                                samples.write(bytes(length * stride))
                            else:
                                require((sample + length) * stride <= len(pcm), "unexpected audio loss")
                                samples.write(bytes(min(length, max(0, -sample)) * stride))
                                samples.write(
                                    pcm[max(0, sample) * stride : max(0, sample + length) * stride]
                                )
                    del pcm
        out = Path(tmp) / "scene.mp4"
        subprocess.run(
            FF
            + [
                "-f",
                "rawvideo",
                "-pixel_format",
                "rgb24",
                "-video_size",
                f"{w}x{h}",
                "-framerate",
                str(q(plan["fps"])),
                "-i",
                str(raw),
                "-f",
                "s16le",
                "-ar",
                str(RATE),
                "-ac",
                str(meta["channels"]),
                "-i",
                str(audio),
                "-map_metadata",
                "-1",
                "-c:v",
                "libx264rgb",
                "-crf",
                "0",
                "-preset",
                "ultrafast",
                "-c:a",
                "alac",
                "-video_track_timescale",
                str(q(plan["fps"]).numerator),
                str(out),
            ],
            check=True,
            timeout=600,
        )
        receipt = dict(
            meta,
            plan_digest=digest(plan),
            render_sha256=file_sha(out),
            source_frame_map=rows,
            rgb_sha256=file_sha(raw),
            audio=signals(audio.read_bytes(), meta["channels"], RATE // 100),
        )
        if cues:
            with dst.with_suffix(".srt").open("x") as f:
                f.write(cues)
        os.link(out, dst)
        return dict(receipt, digest=digest(receipt))
