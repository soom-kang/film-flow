import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root / "scripts"), str(root / "skills/film-flow/scripts")]
from archive_contract import archive
from snapshot_v6 import create, verify


class Archive(unittest.TestCase):
    def test_legacy(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "old"
            digest = archive("cc329a1", dest)
            verify(dest, digest)
            packet = Path(folder) / "packet"
            for version in (4, "v5-experiment"):
                obj = dict(
                    version=version,
                    role="source_preparation",
                    requested=dict(provider="codex", model="gpt-6.2-sol", effort="high"),
                )
                if version != 4:
                    obj.update(arm="2", target="x", approval=dict(ref="ok", arm="2", target="x"))
                for valid in (True, False):
                    if not valid:
                        obj["requested"]["effort"] = "low"
                    packet.write_text(json.dumps(obj))

                    def run(base):
                        r = subprocess.run(
                            ["ruby", str(base / "scripts/dispatch_check.rb"), str(packet)],
                            capture_output=True,
                        )
                        return r.returncode, json.loads(r.stdout)

                    old = run(dest)
                    self.assertEqual(old[0], 0 if valid else 2)
                    self.assertEqual(old, run(root / "skills/film-flow"))
            (dest / "SKILL.md").chmod(0o755)
            with self.assertRaises(ValueError):
                verify(dest, digest)

    def test_snapshot(self):
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder) / "src"
            src.mkdir()
            f = src / "main"
            f.write_bytes(b"test")
            f.chmod(0o755)
            d = src.parent / "copy"
            key = create(src, d, "balanced", False)
            self.assertTrue((d / "main").stat().st_mode & 0o111)
            (d / "main").write_bytes(b"changed")
            with self.assertRaises(ValueError):
                verify(d, key)
            (src / "link").symlink_to(f)
            with self.assertRaises(ValueError):
                create(src, src.parent / "other", "balanced", False)
