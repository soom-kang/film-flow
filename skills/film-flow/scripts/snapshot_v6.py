"""Owner-only contract copy. The trusted digest is kept outside this tree."""

import argparse
import hashlib
import json
from pathlib import Path
from stat import S_IMODE
from tempfile import TemporaryDirectory


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root, copying=False):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Invalid root")
    rows = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if p.is_symlink():
            raise ValueError("Link in contract")
        if p.is_dir() or rel.as_posix() == "manifest.json":
            continue
        if copying and ("__pycache__" in rel.parts or p.name == ".DS_Store"):
            continue
        if not p.is_file() or any(part.startswith(".") for part in rel.parts):
            raise ValueError("Unexpected contract entry")
        mode = S_IMODE(p.stat().st_mode)
        if copying:
            mode = 0o755 if mode & 0o111 else 0o644
        rows[rel.as_posix()] = dict(sha256=sha(p.read_bytes()), mode=mode)
    if not rows:
        raise ValueError("Empty contract")
    return rows


def verify(root, digest):
    root = Path(root)
    manifest = root / "manifest.json"
    if root.is_symlink() or manifest.is_symlink() or not manifest.is_file():
        raise ValueError("Invalid snapshot manifest")
    raw = manifest.read_bytes()
    if sha(raw) != digest:
        raise ValueError("Snapshot digest mismatch")
    data = json.loads(raw)
    if inventory(root) != data["files"]:
        raise ValueError("Snapshot files mismatch")
    return data


def create(source, destination, mode, terra_enabled):
    src, dest = Path(source), Path(destination)
    if dest.exists() or dest.is_symlink() or dest.resolve().is_relative_to(src.resolve()):
        raise ValueError("Destination must be new and outside source")
    if mode not in ("legacy", "balanced", "quality-first") or type(terra_enabled) is not bool:
        raise ValueError("Invalid policy")
    if mode == "quality-first" and not terra_enabled:
        raise ValueError("Terra required")
    files = inventory(src, True)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "contract"
        stage.mkdir(mode=0o700)
        for name, meta in files.items():
            p = stage / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes((src / name).read_bytes())
            p.chmod(meta["mode"])
        raw = json.dumps(
            dict(mode=mode, terra_enabled=terra_enabled, files=files), sort_keys=True, separators=(",", ":")
        ).encode()
        (stage / "manifest.json").write_bytes(raw)
        verify(stage, sha(raw))
        stage.rename(dest)
    return sha(raw)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("destination")
    parser.add_argument("mode", choices=["balanced", "quality-first"])
    parser.add_argument("--terra", action="store_true")
    args = parser.parse_args()
    print(create(Path(__file__).resolve().parents[1], args.destination, args.mode, args.terra))
