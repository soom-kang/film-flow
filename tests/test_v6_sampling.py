import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from sampling import select_frames


def fixture(n):
    return dict(
        source_digest="a" * 64,
        stream=0,
        timebase="1/30",
        end_pts=n,
        hashes=["b" * 64] * n,
        threshold_version="test",
        sheet_size=4,
    )


class Sampling(unittest.TestCase):
    def test_short_scene_and_protection(self):
        for length in (1, 3, 5, 8, 12):
            cuts = [dict(index=i) for i in (0, 31, 31 + length, 60)]
            rows = select_frames(range(60), cuts, {}, [(2, 10, "protected")], fixture(60))
            ids = [r["frame_index"] for r in rows]
            self.assertEqual(ids, sorted(set(ids)))
            self.assertTrue({0, 30, 31, 30 + length, 31 + length, 59, *range(2, 10)} <= set(ids))
            self.assertEqual(len(set((r["sheet_id"], r["cell"]) for r in rows)), len(rows))

    def test_vfr_grid_and_escalation(self):
        p = dict(fixture(6), end_pts=55)
        for fps in (1, 2, 5, 10):
            rows = select_frames([9, 21, 24, 37, 40, 54], [], {}, [], dict(p, fixed_fps=fps))
            self.assertIn(3, [r["frame_index"] for r in rows])
            if fps == 2:
                self.assertIn(2, [r["frame_index"] for r in rows])
        for bad in ([0, None], [1, 1], [0, 9, 8], [0, 55]):
            with self.assertRaises(ValueError):
                select_frames(bad, [], {}, [], p)
        rows = select_frames(range(30), [], {"uncertain": [[5, 14]]}, [(15, 20, "missed")], fixture(30))
        self.assertTrue(set(range(5, 14)) | set(range(15, 20)) <= {r["frame_index"] for r in rows})
