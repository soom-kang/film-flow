import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
import cv2
import motion_v6 as m
import numpy as np


def policy():
    return dict(
        source_digest="a" * 64,
        stream=0,
        timebase="1/30",
        seed=13,
        calibration="synthetic",
        min_points=8,
        min_inlier=0.6,
        min_coverage=0.25,
        max_roundtrip=0.008,
        max_residual=0.008,
        min_duration="1/15",
        max_gap="1/30",
        neutral=dict(dx=0.01, dy=0.01, rotation=0.01, log_scale=0.01),
    )


class Motion(unittest.TestCase):
    base = np.random.default_rng(42).integers(0, 256, (160, 240), np.uint8)

    def warp(self, dx=0, dy=0, angle=0, scale=1):
        mat = cv2.getRotationMatrix2D((120, 80), angle, scale)
        mat[:, 2] += dx, dy
        return cv2.warpAffine(self.base, mat, (240, 160))

    def test_reversal(self):
        p = policy()
        frames = (self.warp(x) for x in [0, 2, 4, 1, -2])
        pairs = m.estimate_pairs(frames, range(5), None, p)
        summary = m.summarize_motion(pairs, [[0, 5]], "dx", -1, p)
        self.assertEqual(summary["reversals"], [3])
        self.assertAlmostEqual(summary["comparisons"][0]["opposite"], 4 / 240, places=4)
        self.assertEqual(summary["comparisons"][0]["seconds"], "2/15")
        for key in ("cuts", "discontinuities"):
            report = m.summarize_motion(pairs, [[0, 5]], "dx", -1, dict(p, **{key: [3]}))
            self.assertEqual(report["reversals"], [])
            self.assertEqual(report["comparisons"], "NOT_RUN")
        pairs[1]["status"] = "UNKNOWN"
        self.assertFalse(m.summarize_motion(pairs, [], "dx", -1, p)["reversals"])

    def test_uncalibrated_axis_and_neutral_gap(self):
        p = policy()
        frames = [self.warp(x) for x in (0, 2, 4, 4, 2, 0)]
        pairs = m.estimate_pairs(frames, range(6), None, p)
        self.assertEqual(m.summarize_motion(pairs, [], "dx", -1, p)["reversals"], [4])
        self.assertEqual(m.summarize_motion(pairs, [], "dx", -1, dict(p, max_gap=0))["reversals"], [])
        report = m.summarize_motion(pairs, [[0, 6]], None, -1, p)
        self.assertEqual(report["comparisons"], "NOT_RUN")
        self.assertFalse(report["uncertain"])

    def test_masked_foreground_does_not_break_reversal(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
        from evaluate_v6 import _clips, _policy

        _, frames, masks, _ = next(c for c in _clips(9059) if c[0] == "occluded_pan")
        p = dict(_policy(1021), source_digest="a" * 64)
        pairs = m.estimate_pairs(frames, range(len(frames)), masks, p)
        self.assertEqual(m.summarize_motion(pairs, [], "dx", None, p)["reversals"], [46])
        # The boundary is the only feature. A partial window cannot count as background.
        flat = np.zeros_like(frames[0])
        flat[masks[0]] = 240
        (pair,) = m.estimate_pairs([flat, flat], [0, 1], [masks[0]] * 2, p)
        self.assertEqual(pair["status"], "UNKNOWN")

    def test_axes_and_vfr(self):
        frames = [self.base, self.warp(2, 1), self.warp(6, 3)]
        a, b = m.estimate_pairs(frames, [1, 2, 4], None, policy())
        self.assertAlmostEqual(a["velocity"]["dx"], b["velocity"]["dx"], places=2)
        self.assertGreater(a["dy"], 0)
        for s in (1.02, 0.98):
            (pair,) = m.estimate_pairs([self.base, self.warp(angle=-2, scale=s)], [0, 1], None, policy())
            self.assertGreater(pair["rotation"], 0)
            self.assertGreater(pair["log_scale"] * (s - 1), 0)

    def test_stationary_jitter_occlusion_and_missing(self):
        p = policy()
        frames = [self.base, self.base, self.warp(0.03), self.base, np.zeros_like(self.base)]
        pairs = m.estimate_pairs(frames, range(5), None, p)
        self.assertFalse(m.summarize_motion(pairs, [], "dx", None, p)["reversals"])
        self.assertEqual(pairs[-1]["status"], "UNKNOWN")
        for masks in ([self.base > -1] * 2, None):
            q = p.copy()
            if masks is None:
                del q["calibration"]
            (pair,) = m.estimate_pairs(frames[:2], [1, 2], masks, q)
            self.assertEqual(pair["status"], "UNKNOWN")
        with self.assertRaises(ValueError):
            m.estimate_pairs(frames, [1, 2, 2, 3, 4], None, p)
