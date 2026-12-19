import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from boundary_v6 import verify_render, verify_timeline


class Lock(unittest.TestCase):
    def setUp(self):
        self.rows = [
            dict(
                source_digest="a" * 64,
                stream=0,
                pts=i,
                speed=s,
                effects=[dict(handle=[1, 3])],
                audio_samples=[j * 2, j * 2 + 2],
            )
            for j, (i, s) in enumerate([(2, "-1"), (1, "0"), (1, "1/2")])
        ]
        self.lock = dict(source_frame_map=self.rows, lock_id="lock", verifier="editor")
        self.report = dict(status="PASS", digest="a" * 64)

    def test_lock(self):
        evidence = dict(motion_digest="b" * 64, boundary_digest="c" * 64, verifier="editor", unresolved=[])
        for mode in ("balanced", "quality-first"):
            plan = dict(mode=mode, source_frame_map=self.rows)
            if mode == "quality-first":
                self.assertEqual(verify_timeline(plan, self.lock, evidence)["status"], "BLOCKED")
                evidence["applied"] = self.report
            self.assertEqual(verify_timeline(plan, self.lock, evidence)["status"], "PASS")
            for rows in (
                self.rows[1:],
                self.rows[::-1],
                self.rows + [self.rows[-1]],
                [dict(self.rows[0], effects=[])] + self.rows[1:],
                self.rows[:-1] + [dict(self.rows[-1], audio_samples=[4, 7])],
            ):
                result = verify_timeline(plan, dict(self.lock, source_frame_map=rows), evidence)
                self.assertEqual(result["status"], "FAIL")
                self.assertTrue(result["affected_ranges"])

    def test_render(self):
        candidate = dict(lock_id="lock", candidate_id="c", render_sha256="d" * 64)
        ev = dict(
            candidate, verifier="fresh", decoded=self.report, unresolved=[], source_frame_map=self.rows
        )
        self.assertEqual(verify_render(self.lock, candidate, ev)["status"], "PASS")
        for change in (
            dict(verifier="editor"),
            dict(candidate_id="old"),
            dict(decoded={}),
            dict(unresolved=[[0, 2]]),
            dict(render_sha256="f" * 64),
            dict(decoded=dict(self.report, render_sha256="e" * 64)),
        ):
            self.assertEqual(verify_render(self.lock, candidate, dict(ev, **change))["status"], "BLOCKED")
