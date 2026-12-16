"""Prepare a private, neutral still packet from a verified local SDR excerpt."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

import media

ROLES = {"source": {"analyze", "plan", "rough", "fine"},
         "candidate": {"technical", "creative"}}


def scope(run_id, permission, kind, revision, digest):
    fields = [run_id, permission, kind, revision, digest]
    if not all(isinstance(v, str) and v.strip() for v in fields):
        raise ValueError("missing evidence identity")
    recipe = [media.sha(Path(__file__)), media.sha(Path(media.__file__)),
              media.sha(Path(__file__).with_name("edit_plan.py")),
              *[media.run(t, "-version") for t in ("ffmpeg", "ffprobe")]]
    return hashlib.sha256(json.dumps(fields + recipe).encode()).hexdigest()


def read_packet(directory, pin):
    manifest = directory / "manifest.json"
    if directory.is_symlink() or manifest.is_symlink():
        raise ValueError("unexpected packet link")
    raw = manifest.read_bytes()
    if hashlib.sha256(raw).hexdigest() != pin:
        raise ValueError("packet digest mismatch")
    return json.loads(raw)


def checked(directory, name, digest):
    path = directory / name
    if path.is_symlink() or not path.is_file() or media.sha(path) != digest:
        raise ValueError("damaged packet asset")
    return path


def extract(movie, frames, tmp):
    selector = "+".join(f"eq(n\\,{n})" for n in frames)
    media.run("ffmpeg", "-nostdin", "-v", "error", "-xerror", "-noautorotate",
              "-protocol_whitelist", "file", "-i", movie, "-map", "0:v:0",
              "-an", "-sn", "-map_metadata", "-1", "-vf", "select=" + selector,
              "-fps_mode", "passthrough", "-compression_level", "1",
              "-start_number", "0", tmp / "%08d.png")
    if len(list(tmp.glob("*.png"))) != len(frames):
        raise ValueError("incomplete display frame selection")


def prepare(movie, request, output, reuse=None):
    import edit_plan
    kind = request["kind"]
    if request["role"] not in ROLES.get(kind, set()):
        raise ValueError("invalid evidence role")
    frames = request["frames"]
    if not isinstance(frames, list) or not frames or any(
            type(n) is not int or n < 0 for n in frames):
        raise ValueError("invalid frame request")
    if len(set(frames)) > 256:
        raise ValueError("SPLIT_REQUIRED")
    if output.exists() or output.is_symlink():
        raise ValueError("use a fresh output directory")
    digest = request["sha256"]
    if movie.is_symlink() or movie.suffix.lower() not in (".mov", ".mp4") or media.sha(movie) != digest:
        raise ValueError("movie mismatch")
    movie = movie.resolve()
    identity = scope(request["run_id"], request["permission"], kind, request["revision"], digest)
    old = {}
    if reuse:
        directory, pin = reuse
        old = read_packet(directory, pin)
        if old["scope"] != identity:
            raise ValueError("evidence scope mismatch")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        work = Path(tmp)
        stage = work / "packet"
        stage.mkdir(mode=0o700)
        result = dict(scope=identity, sha256=digest, frames=frames, images={})
        if kind == "source":
            index = stage / "signals.json"
            if reuse:
                shutil.copyfile(checked(directory, index.name, old["signals"]), index)
                if media.sha(index) != old["signals"]:
                    raise ValueError("signals changed")
            else:
                index.write_text(json.dumps(edit_plan.analyze(movie)))
            result["signals"] = media.sha(index)
            if max(frames) >= len(json.loads(index.read_text())["pts"]) - 1:
                raise ValueError("frame outside source")
        elif not reuse:
            edit_plan.check_orientation(movie)
        missing = []
        for n in sorted(set(frames)):
            name = f"f{n:08d}.png"
            if str(n) in old.get("images", {}):
                expected = old["images"][str(n)]
                shutil.copyfile(checked(directory, name, expected), stage / name)
                result["images"][n] = media.sha(stage / name)
                if result["images"][n] != expected:
                    raise ValueError("frame changed")
            else:
                missing.append(n)
        if missing:
            extract(movie, missing, work)
            for i, n in enumerate(missing):
                target = stage / f"f{n:08d}.png"
                (work / f"{i:08d}.png").rename(target)
                result["images"][n] = media.sha(target)
        if media.sha(movie) != digest:
            raise ValueError("movie changed")
        manifest = stage / "manifest.json"
        manifest.write_text(json.dumps(result, sort_keys=True))
        receipt = dict(manifest_sha256=media.sha(manifest), generated=len(missing),
                       reused=len(result["images"]) - len(missing), requested=len(frames))
        for file in stage.iterdir():
            file.chmod(0o400)
        stage.rename(output)
        return receipt


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for arg in ("movie", "request", "output"):
        cli.add_argument(arg, type=Path)
    cli.add_argument("--reuse", nargs=2, metavar=("DIRECTORY", "MANIFEST_SHA256"))
    args = cli.parse_args()
    previous = (Path(args.reuse[0]), args.reuse[1]) if args.reuse else None
    print(json.dumps(prepare(args.movie, json.loads(args.request.read_text()), args.output, previous)))
