"""Package HEAD by default, or an explicitly selected local beta file set."""

import argparse
import hashlib
import io
import json
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "skills/film-flow/"


def committed_files():
    # git archive excludes local files such as private footage and generated caches.
    source = subprocess.check_output(["git", "archive", "--format=zip", "HEAD", PREFIX], cwd=ROOT)
    with zipfile.ZipFile(io.BytesIO(source)) as tracked:
        files = {
            name[len(PREFIX) :]: tracked.read(name)
            for name in sorted(tracked.namelist())
            if name.startswith(PREFIX) and not name.endswith("/")
        }
    if "SKILL.md" not in files:
        raise ValueError("No committed skill to package")

    return files


BETA = "0.3.0-beta.1"


def beta_files():
    root = ROOT / PREFIX
    files = {}
    for name in Path(__file__).with_name("beta-files.txt").read_text().splitlines():
        path = root / name
        if path.resolve() != path or not path.is_relative_to(root) or not path.is_file() or name in files:
            raise ValueError(f"Invalid beta input {name}")
        files[name] = path.read_bytes()
    if json.loads(files["release.json"]) != {"balanced": False, "quality-first": False}:
        raise ValueError("Recheck beta policy against current release")
    files["release.json"] = b'{"balanced":true,"quality-first":true}\n'
    old = b'  version: "0.2.0"'
    if files["SKILL.md"].count(old) != 1:
        raise ValueError("Recheck beta version")
    files["SKILL.md"] = files["SKILL.md"].replace(old, f'  version: "{BETA}"'.encode())
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--beta", action="store_true", help="Build the approved local beta without installing"
    )
    beta = parser.parse_args().beta
    files = beta_files() if beta else committed_files()
    out = ROOT / "dist"
    stem = "film-flow"
    if beta:
        out = out / f"v{BETA}"
        stem += f"-v{BETA}"
    out.mkdir(parents=True, exist_ok=True)
    archive = out / (stem + ".zip")
    with zipfile.ZipFile(archive, "w") as package:
        for name, data in files.items():
            entry = zipfile.ZipInfo("film-flow/" + name, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive) as package:
        for name, expected in files.items():
            if package.read("film-flow/" + name) != expected:
                raise ValueError(f"Archive mismatch for {name}")
    payload = archive.read_bytes()
    (out / (stem + ".skill")).write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    manifest = {
        "skill": "film-flow",
        "archives": {name: digest for name in (stem + ".zip", stem + ".skill")},
        "files": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()},
    }
    if beta:
        manifest["version"] = BETA
    (out / "package-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Packaged {len(files)} files. SHA-256 {digest}")


if __name__ == "__main__":
    main()
