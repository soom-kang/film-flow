import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
import timebase_v6 as tb


class Timebase(unittest.TestCase):
    def test_mapping(self):
        pts = [i * F(1001, 60000) for i in range(6)]
        self.assertEqual(
            [tb.source_at(pts, 6 * F(1001, 60000), i * F(1001, 30000)) for i in range(3)], [0, 2, 4]
        )
        for stamps, end in ((pts, None), (pts + [pts[-1]], 1), ([0, 1], 1)):
            with self.assertRaises(ValueError):
                tb.source_at(stamps, end, 0)
        self.assertEqual(tb.source_at([0, "1/3", "1/2"], 1, "2/5"), 1)

    def test_absolute(self):
        self.assertEqual([tb.audio_boundary(1, 48000, x) for x in ["1/8", "-1/8"]], [42000, 54000])
        self.assertEqual(tb.audio_boundary("-1/2", 1, 0), 0)
        with self.assertRaises(ValueError):
            tb.audio_boundary(0, 48000, None)
        self.assertEqual(tb.protection_span(0, "1/24", 24, 24), (0, 1))
        self.assertEqual(tb.protection_span(".99", "1.1", 24, 24), (23, 24))
        self.assertEqual(tb.srt_ms(".0005"), 1)
        for cues in ([[0, ".0004", "a"]], [[0, ".5", "a"], [".4", "1", "b"]]):
            with self.assertRaises(ValueError):
                tb.quantize(cues, 1)

    def test_absolute_audio_joins(self):
        from scene_render import mapping

        meta = dict(source_pts=list(range(60)), end=60, base="1001/60000", stream=0, offset="1/8")
        plan = dict(fps="30000/1001", source_sha256="a" * 64, cuts=[[0, 3, True], [12, 8, True]])
        rows = mapping(plan, meta)
        self.assertEqual([r["index"] for r in rows[:3]], [0, 2, 4])
        self.assertEqual(rows[0]["source_sample"], -6000)
        for x, y in zip(rows[3:], rows[4:]):
            self.assertEqual(
                x["source_sample"] + x["audio_samples"][1] - x["audio_samples"][0], y["source_sample"]
            )
