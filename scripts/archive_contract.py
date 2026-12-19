"""Archive a trusted Git revision, never a dirty working tree."""

import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/film-flow/scripts"))
from snapshot_v6 import create


def archive(revision, destination):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)

    commit = git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()
    entries = git("ls-tree", "-rz", commit + ":skills/film-flow")
    with TemporaryDirectory() as tmp:
        for entry in entries.split(b"\0"):
            if not entry:
                continue
            meta, name = entry.split(b"\t", 1)
            mode, kind, oid = meta.split()
            p = Path(tmp) / name.decode()
            if (
                kind != b"blob"
                or mode not in (b"100644", b"100755")
                or not p.resolve().is_relative_to(Path(tmp).resolve())
            ):
                raise ValueError("Unsupported tree entry")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(git("cat-file", "blob", oid.decode()))
            p.chmod(int(mode, 8) & 0o777)
        return create(tmp, destination, "legacy", False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("revision")
    parser.add_argument("destination")
    args = parser.parse_args()
    print(archive(args.revision, args.destination))
