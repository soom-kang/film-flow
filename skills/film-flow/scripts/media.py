"""Local silent landscape EDL adapter. Source cuts are [display frame, display frame).
The manifest records integer source PTS and output ranges. Never executes EDL text.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run(*args):
    return subprocess.check_output(args, stderr=subprocess.PIPE, timeout=300).decode()


def probe(path):
    raw = json.loads(run("ffprobe", "-v", "error", "-threads", "3", "-protocol_whitelist", "file",
                         "-select_streams", "v:0", "-show_entries",
                         "stream=time_base,width,height,duration_ts,start_pts,color_transfer:"
                         "frame=best_effort_timestamp", "-of", "json", path.resolve()))
    stream = raw["streams"][0]
    pts = [int(f["best_effort_timestamp"]) for f in raw["frames"]]
    pts.append(int(stream["start_pts"]) + int(stream["duration_ts"]))
    if not pts or any(a >= b for a, b in zip(pts, pts[1:])):
        raise ValueError("invalid source mapping")
    if stream.get("color_transfer") in ("smpte2084", "arib-std-b67"):
        raise ValueError("HDR requires a verified color-managed adapter")
    return dict(stream, pts=pts)


def check_srt(text, duration):
    previous = 0
    for i, block in enumerate(re.split(r"\n\s*\n", text.strip()) if text.strip() else [], 1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0] != str(i) or not re.fullmatch(
                r"\d{2}:[0-5]\d:[0-5]\d,\d{3} --> \d{2}:[0-5]\d:[0-5]\d,\d{3}", lines[1]):
            raise ValueError("invalid dialogue cue")
        def seconds(value):
            h, m, s, ms = map(int, re.split("[:,]", value))
            return h * 3600 + m * 60 + s + ms / 1000
        a, b = map(seconds, lines[1].split(" --> "))
        if not previous <= a < b <= duration:
            raise ValueError("overlapping or out-of-range cue")
        previous = b


def check(path, expected, fps, frame_hashes=None):
    raw = run("ffmpeg", "-nostdin", "-v", "error", "-xerror", "-copyts", "-protocol_whitelist", "file",
              "-i", path.resolve(), "-map", "0:v:0", "-pix_fmt", "yuv420p", "-fps_mode",
              "passthrough", "-enc_time_base", "demux", "-f", "framehash", "-hash", "sha256", "-")
    hashes = []
    timebase = None
    for line in raw.splitlines():
        if line.startswith("#tb 0:"):
            timebase = Fraction(line.split(":")[1].strip())
        if not line or line.startswith("#"):
            continue
        _, _, pts, duration, _, frame_hash = line.split(",")
        if (not timebase or int(pts)*timebase != Fraction(len(hashes), fps)
                or int(duration)*timebase != Fraction(1, fps)):
            raise ValueError("frame or timing mismatch")
        hashes.append(frame_hash.strip())
    if len(hashes) != expected:
        raise ValueError("incomplete decode")
    if frame_hashes is not None:
        frame_hashes.extend(hashes)
    return hashlib.sha256("".join(hashes).encode()).hexdigest()


def publish(source, target):
    # Stage a separate inode, so editing the published copy cannot mutate the cache.
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp)/"new"
        shutil.copyfile(source, staged)
        os.link(staged, target)


def source_index(path, source_hash, directory, context, analyze=None):
    key = hashlib.sha256(json.dumps([source_hash, context], sort_keys=True).encode()).hexdigest()
    target = directory / ("probe-" + key + ".json")
    if target.exists():
        record = json.loads(target.read_text())
        payload = json.dumps(record["stream"], sort_keys=True).encode()
        if record["key"] != key or hashlib.sha256(payload).hexdigest() != record["digest"]:
            raise ValueError("damaged source index")
        return record["stream"]
    stream = (analyze or probe)(path)
    if sha(path) != source_hash:
        raise ValueError("source changed during probe")
    payload = json.dumps(stream, sort_keys=True).encode()
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        staged = Path(tmp)/"index"
        staged.write_text(json.dumps(dict(key=key, stream=stream,
                                         digest=hashlib.sha256(payload).hexdigest())))
        os.replace(staged, target)
    return stream


def render(root, spec, cache, output):
    started = time.monotonic()
    if output.exists():
        raise FileExistsError(output)
    w, h, fps = (spec[k] for k in ("width", "height", "fps"))
    if not (spec["permission"] and spec["audio"] == "silent" and spec["cuts"]
            and all(type(n) is int and n > 0 for n in (w, h, fps))
            and not w % 2 and not h % 2 and w <= 3840 and h <= 2160 and fps <= 60):
        raise ValueError("unsupported output")
    cache.mkdir(mode=0o700, parents=True, exist_ok=True)
    sources = {}
    for cut in spec["cuts"]:
        p = (root/cut["source"]).resolve(strict=True)
        if not p.is_relative_to(root.resolve()) or p.suffix.lower() not in (".mp4", ".mov"):
            raise ValueError("use approved local clips")
        sources[cut["source"]] = p
    hashes = {name: sha(p) for name, p in sources.items()}
    versions = [run(tool, "-version").splitlines()[0] for tool in ("ffmpeg", "ffprobe")]
    font = Path("/System/Library/Fonts/Supplemental/Georgia.ttf")
    font_key = sha(font) if spec.get("title") else None
    key = hashlib.sha256(json.dumps([spec, hashes, versions, font_key, sha(Path(__file__))],
                                    sort_keys=True).encode()).hexdigest()
    entry = cache/key
    movie, meta = entry/"edit.mp4", entry/"qc.json"
    if movie.is_file() and meta.is_file():
        report = json.loads(meta.read_text())
        if report["key"] != key or sha(movie) != report["digest"]:
            raise ValueError("cache mismatch, isolate cache before retry")
        publish(movie, output)
        return dict(report, reuse=True, elapsed=time.monotonic()-started)

    context = [spec["permission"], versions[1], sha(Path(__file__))]
    def inspect(name):
        return source_index(sources[name], hashes[name], cache, context)

    with ThreadPoolExecutor(max_workers=3) as pool:
        info = dict(zip(sources, pool.map(inspect, sources)))
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-copyts"]
    graph, mapping = [], []
    total = 0
    for i, cut in enumerate(spec["cuts"]):
        name = cut["source"]
        stream = info[name]
        a, b = cut["start"], cut["end"]
        if not (type(a) is type(b) is int and 0 <= a < b < len(stream["pts"])):
            raise ValueError("cut outside display frames")
        lo, hi = stream["pts"][a], stream["pts"][b]
        count = round((hi-lo)*Fraction(stream["time_base"])*fps)
        if count < 1:
            raise ValueError("empty cut")
        mapping.append(dict(source_hash=hashes[name], source_pts=[lo, hi],
                            timebase=stream["time_base"], timeline_frames=[total,total+count]))
        total += count
        cmd.extend(["-protocol_whitelist", "file", "-i", sources[name]])
        graph.append(f"[{i}:v:0]trim=start_pts={lo}:end_pts={hi},setpts=PTS-STARTPTS,"
                     f"fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
                     f"crop={w}:{h},setsar=1,tpad=stop_mode=clone:stop=1,trim=end_frame={count}[v{i}]")
    combine = "".join(f"[v{i}]" for i in range(len(mapping))) + f"concat=n={len(mapping)}:v=1:a=0"
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        work = Path(tmp)
        if spec.get("fade"):
            fade = spec["fade"]
            if type(fade) is not int or not 0 < fade < total//2:
                raise ValueError("invalid fade length")
            combine += f",fade=in:0:{fade},fade=out:{total-fade}:{fade}"
        if spec.get("title"):
            title = spec["title"]
            if not isinstance(title, str) or len(title) > 32 or total < fps*3:
                raise ValueError("title needs a longer shot or shorter text")
            (work/"title.txt").write_text(title)
            combine += (f",drawtext=textfile=title.txt:expansion=none:fontfile={font}:"
                        "fontsize=h/16:fontcolor=white:shadowcolor=black@0.45:shadowy=2:"
                        "x=(w-text_w)/2:y=h*0.70:"
                        "alpha='max(0,min(1,min((t-0.25)*2,(2.9-t)*2)))'")
        graph.append(combine+"[out]")
        cmd.extend(["-filter_complex", ";".join(graph), "-map", "[out]", "-an", "-map_metadata",
                    "-1", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt",
                    "yuv420p", "-movflags", "+faststart", "edit.mp4"])
        subprocess.run(cmd, cwd=work, check=True, stderr=subprocess.PIPE, timeout=600)
        result = work/"edit.mp4"
        decoded = check(result, total, fps)
        if any(sha(p) != hashes[k] for k, p in sources.items()):
            raise ValueError("source changed")
        report = dict(key=key, digest=sha(result), frames=total, fps=fps, decoded=decoded,
                      map=mapping, tools=versions, status="PROVISIONAL", reuse=False)
        (work/"qc.json").write_text(json.dumps(report))
        # Publish the movie and its matching QC record together.
        staged = work/"entry"
        staged.mkdir()
        result.rename(staged/movie.name)
        (work/"qc.json").rename(staged/meta.name)
        staged.rename(entry)
        publish(movie, output)
    return dict(report, elapsed=time.monotonic()-started)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for arg in ("root", "edl", "cache", "output"):
        cli.add_argument(arg, type=Path)
    args = cli.parse_args()
    print(json.dumps(render(args.root, json.loads(args.edl.read_text()), args.cache, args.output)))
