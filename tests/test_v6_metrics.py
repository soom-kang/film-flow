import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from metrics_v6 import evaluate


class Metrics(unittest.TestCase):
    def test_counts(self):
        result = evaluate(
            ["a"],
            ["b"],
            [3, 4, 7],
            [3, 3, 4],
            seconds=60,
            scenes=[[3, 4], [4, 7]],
            reversals=[(1, 1.25), (3, None)],
            transitions=[([1, 4], [2, 5])],
            unknown=2,
            pairs=5,
        )
        self.assertEqual(result["precision"], 2 / 3)
        self.assertEqual(result["recall"], 2 / 3)
        self.assertEqual(result["fp_per_minute"], 1)
        self.assertEqual(result["both"], 0.5)
        self.assertEqual(result["iou"], 0.5)
        self.assertEqual(result["mae"], 0.25)
        self.assertEqual(result["missed_reversals"], 1)
        self.assertEqual(result["unknown_rate"], 0.4)

    def test_empty_or_shared(self):
        with self.assertRaises(ValueError):
            evaluate(["a"], ["a"], [], [], seconds=0)
        result = evaluate(["a"], ["b"], [], [], seconds=0)
        for field in ("precision", "recall", "mae", "both", "fp_per_minute", "iou", "unknown_rate"):
            self.assertEqual(result[field], "NOT_RUN")
