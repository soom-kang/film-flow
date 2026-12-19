import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from evaluate_v6 import experiment_summary, run


class Evaluation(unittest.TestCase):
    def test_matched_synthetic(self):
        with self.assertRaises(ValueError):
            run(42, 42)
        result = run()
        self.assertEqual(result["status"], "DIAGNOSTIC_ONLY")
        self.assertEqual(set(result["samples"]), {"1", "2", "5", "10", "adaptive"})
        self.assertEqual(result["samples"]["1"]["frames"] * 10, result["samples"]["10"]["frames"])
        self.assertLess(result["samples"]["1"]["scenes"], result["scene_count"])
        self.assertEqual(result["samples"]["adaptive"]["protected_missing"], 0)
        self.assertGreater(result["strata"]["water_sky"]["unknown"], 0)
        self.assertIn("missed_reversals", result["detector"])
        self.assertEqual(result["release"], "BLOCKED")

    def test_accounting(self):
        controls = dict(
            budget_ref="b", criteria_digest="a" * 64, repetitions=3, approval_ref="a", terra_enabled=False
        )
        row = dict(order="XY", observer="human", playback="PASS", listening="PASS", winner="tie")
        rows = [
            row,
            dict(row, order="YX", observer="model", winner="B"),
            dict(row, missing_reason="audio", listening="BLOCKED"),
        ]
        self.assertEqual(experiment_summary({}, [])["status"], "BLOCKED")
        self.assertEqual(experiment_summary(controls, [row] * 3)["status"], "BLOCKED")
        summary = experiment_summary(controls, rows)
        self.assertEqual(summary["completed"], 2)
        self.assertEqual(summary["tie_rate"], 0.5)
        self.assertEqual(summary["default_rate"], 0.5)
        self.assertEqual(summary["missing"], {"audio": 1})

    def test_quiet_texture_does_not_remove_review_evidence(self):
        before = run(validation_seed=40717, temporal_guard=False, texture_guard=False)
        after = run(validation_seed=40717, temporal_guard=False)
        self.assertEqual(before["detector"], before["review_detector"])
        self.assertEqual(before["samples"], after["samples"])
        self.assertEqual(after["detector"]["recall"], 1)
        self.assertGreater(after["detector"]["precision"], before["detector"]["precision"])
        self.assertEqual(after["review_detector"]["precision"], before["detector"]["precision"])
        self.assertEqual(after["strata"]["water_sky"]["alerts"], 0)
        self.assertEqual(after["strata"]["water_sky"]["candidates"], 89)
