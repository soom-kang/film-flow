"""Exercise the shipped restore command on an isolated, readable draft."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/film-flow/scripts/restore_paths.py"


class RestoreTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        self.helper = Path(shutil.copy(SCRIPT, root))
        self.project = root / "New Library" / "편집 프로젝트"
        for folder in ("A", "B"):
            clip = self.project / folder / "shot.mov"
            clip.parent.mkdir(parents=True)
            clip.write_bytes(folder.encode())
        self.docs = {}
        slots = {}
        for name, target in (("timeline.json", "A/shot.mov"), ("alternate.json", "B/shot.mov"),
                             ("metadata.json", "@library")):
            path = self.project / name
            path.write_text(json.dumps({"link": "film-flow:" + target}))
            self.docs[name] = path
            slots[name] = [[["link"], target]]
        (root / "path-map.json").write_text(json.dumps(slots))

    def restore(self):
        return subprocess.run([sys.executable, str(self.helper), str(self.project)],
                              capture_output=True, text=True)

    def test_new_location_and_repeat(self):
        result = self.restore()
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, folder in (("timeline.json", "A"), ("alternate.json", "B")):
            linked = Path(json.loads(self.docs[name].read_text())["link"])
            self.assertEqual(linked, self.project / folder / "shot.mov")
            self.assertEqual(linked.read_bytes(), folder.encode())
        self.assertEqual(json.loads(self.docs["metadata.json"].read_text())["link"], str(self.project.parent))
        self.assertIn("updated 0", self.restore().stdout)

    def test_missing_clip_preserves_documents(self):
        (self.project / "B/shot.mov").unlink()
        before = {p: hashlib.sha256(p.read_bytes()).digest() for p in self.docs.values()}
        result = self.restore()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing or non-portable", result.stderr)
        for path, digest in before.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).digest(), digest)
