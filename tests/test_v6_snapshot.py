"""Read-only restore and tamper tests on private fixtures."""

import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

SKILL = Path(__file__).resolve().parents[1] / "skills/film-flow"
sys.path.insert(0, str(SKILL / "scripts"))
import snapshot_v6
import v6_policy


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name) / "source"
        self.source.mkdir()
        self.root = Path(temp.name) / "snapshot"
        for name in ("release.json", "workflow-v6.json", "workflow.yaml"):
            (self.source / name).write_bytes((SKILL / name).read_bytes())

    def test_resume_ignores_current_policy_and_release(self):
        pin = snapshot_v6.create(self.source, self.root, "quality-first", True)
        initial = snapshot_v6.inventory(self.root)
        before = v6_policy.load_policy(self.source / "workflow-v6.json")
        (self.source / "workflow-v6.json").write_text("{}")
        (self.source / "release.json").write_text('{"balanced":true,"quality-first":true}')
        for _ in range(2):
            manifest = snapshot_v6.verify(self.root, pin)
            restored = v6_policy.load_policy(self.root / "workflow-v6.json")
            self.assertEqual(before, restored)
            self.assertEqual(
                v6_policy.roles(restored[0], manifest["mode"], manifest["terra_enabled"]),
                v6_policy.roles(before[0], "quality-first", True),
            )
            self.assertEqual(initial, snapshot_v6.inventory(self.root))
        with self.assertRaises(ValueError):
            snapshot_v6.create(self.source, self.root, "balanced", False)
        with self.assertRaises(ValueError):
            snapshot_v6.verify(self.root, "0" * 64)
        (self.root / "workflow-v6.json").write_text("{}")
        with self.assertRaises(ValueError):
            snapshot_v6.verify(self.root, pin)

    def test_legacy_and_manifest_tamper(self):
        pin = snapshot_v6.create(self.source, self.root, "legacy", False)
        original = (self.source / "workflow.yaml").read_bytes()
        (self.source / "workflow.yaml").write_text("version: 99")
        snapshot_v6.verify(self.root, pin)
        self.assertEqual((self.root / "workflow.yaml").read_bytes(), original)
        path = self.root / "manifest.json"
        path.write_text(json.dumps(dict(json.loads(path.read_bytes()), terra_enabled=True)))
        with self.assertRaises(ValueError):
            snapshot_v6.verify(self.root, pin)

    def test_invalid_mode_and_symlink(self):
        with self.assertRaises(ValueError):
            snapshot_v6.create(self.source, self.root, "quality-first", False)
        (self.source / "link").symlink_to(self.source / "workflow.yaml")
        with self.assertRaises(ValueError):
            snapshot_v6.create(self.source, self.root, "balanced", False)
        self.assertFalse(self.root.exists())

    def test_chmod_without_execute_change_and_linked_manifest(self):
        pin = snapshot_v6.create(self.source, self.root, "balanced", False)
        file = self.root / "release.json"
        file.chmod(0o666)
        with self.assertRaises(ValueError):
            snapshot_v6.verify(self.root, pin)
        file.chmod(0o644)
        manifest = self.root / "manifest.json"
        moved = manifest.rename(self.source / "external.json")
        manifest.symlink_to(moved)
        with self.assertRaises(ValueError):
            snapshot_v6.verify(self.root, pin)
