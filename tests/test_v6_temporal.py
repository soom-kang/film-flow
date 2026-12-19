"""Continuity decisions are alerts, never automatic cut approvals."""

import sys
import unittest
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from boundary_v6 import cut_alerts, detect_candidates, shadow_jumps, shadow_local_continuity
from motion_v6 import estimate_pairs
from sampling import select_frames, model_samples
from test_v6_motion import policy
from test_v6_sampling import fixture


class Temporal(unittest.TestCase):
    def setUp(self):
        self.p = dict(
            policy(),
            window=3,
            threshold_version="temporal-test",
            thresholds=dict(global_change=0.24, loss=0.7, local=0.075, cumulative=0.54),
        )
        self.rng = np.random.default_rng(404)
        self.a = cv2.GaussianBlur(self.rng.integers(20, 180, (90, 160), np.uint8), (5, 5), 1)

    def scan(self, frames):
        rows = estimate_pairs(frames, range(len(frames)), None, self.p)
        old = detect_candidates(rows, {}, dict(self.p, temporal_guard=False))
        new = detect_candidates(rows, {}, self.p)
        self.assertTrue({r["index"] for r in old} <= {r["index"] for r in new})
        return rows, old, new

    def test_motion_light_noise(self):
        dark = [
            np.clip(self.a * 0.22 + self.rng.normal(0, 14, self.a.shape), 0, 255).astype("uint8")
            for _ in range(19)
        ]
        for frames in (
            dark,
            [self.a + i for i in [0] * 8 + [70] * 11],
            [np.roll(self.a, i * 24, axis=1) for i in range(19)],
        ):
            rows, old, new = self.scan(frames)
            self.assertGreater(len(cut_alerts(old)), len(cut_alerts(new)))
            self.assertEqual(
                [x["index"] for x in new if x.get("review_only") and x["index"] == 8],
                [8] if any(x["index"] == 8 for x in old) else [],
            )
            forced = detect_candidates(rows, {}, dict(self.p, protected=[8]))
            self.assertIn(8, [x["index"] for x in cut_alerts(forced)])

    def test_short_changes(self):
        patch = self.a.copy()
        patch[:25, :40] = 255 - patch[:25, :40]
        for alt in (patch, 255 - self.a):
            for length in (1, 3, 5):
                _, _, new = self.scan([self.a] * 8 + [alt] * length + [self.a] * 8)
                self.assertTrue({8, 8 + length} <= {r["index"] for r in cut_alerts(new)})

    def test_moving_patch_and_declared_jump(self):
        for length in (1, 3, 5):
            truth = {8, 8 + length}
            moving = [np.roll(self.a, i * 4, axis=1) for i in range(16 + length)]
            jump = [frame.copy() for frame in moving]
            for i in range(8, 8 + length):
                jump[i] = np.roll(jump[i], 8, axis=1)
                moving[i][:25, :40] = 255 - moving[i][:25, :40]
            rows, _, hits = self.scan(moving)
            self.assertTrue(
                truth <= {h["index"] for h in cut_alerts(hits) if not h.get("shadow_review_only")}
            )
            rows, _, detected = self.scan(jump)
            impulses = {h["index"] for h in cut_alerts(detected) if "motion_discontinuity" in h["reasons"]}
            self.assertEqual(impulses, truth)
            baseline = detect_candidates(rows, {}, dict(self.p, motion_discontinuity=False))
            self.assertFalse(truth & {h["index"] for h in cut_alerts(baseline)})
            self.assertTrue(all(h["motion_impulse_px"] > 0 for h in detected if h["index"] in truth))
            forced = detect_candidates(rows, {}, dict(self.p, edl=sorted(truth)))
            self.assertTrue(
                truth <= {h["index"] for h in cut_alerts(forced) if not h.get("shadow_review_only")}
            )

    def test_velocity_context(self):
        # Doubling the timestamp interval should not look like an edit.
        stamps = list(range(8)) + list(range(9, 18))
        for positions in (stamps, [min(i, 18 - i) for i in stamps]):
            frames = [np.roll(self.a, 8 * i, axis=1) for i in positions]
            rows = estimate_pairs(frames, stamps, None, self.p)
            self.assertFalse(
                any("motion_discontinuity" in h["reasons"] for h in detect_candidates(rows, {}, self.p))
            )
        with self.assertRaises(ValueError):
            detect_candidates(rows, {}, dict(self.p, motion_discontinuity="false"))

    def test_tracked_impulse(self):
        frames = [np.roll(self.a, 3 * (i >= 8), axis=0) for i in range(17)]
        rows, _, hits = self.scan(frames)
        self.assertEqual(
            [8], [h["index"] for h in cut_alerts(hits) if "motion_discontinuity" in h["reasons"]]
        )
        rows[5]["reason"] = "discontinuity"
        self.assertFalse(
            any("motion_discontinuity" in h["reasons"] for h in detect_candidates(rows, {}, self.p))
        )

    def test_fine_motion(self):
        frames = [self.a] * 8 + [np.roll(self.a, 1, axis=1)] * 9
        rows, _, hits = self.scan(frames)
        self.assertEqual([8], [h["index"] for h in cut_alerts(hits) if "fine_motion" in h["reasons"]])
        self.assertNotIn(
            8,
            [h["index"] for h in cut_alerts(detect_candidates(rows, {}, dict(self.p, fine_motion=False)))],
        )
        self.assertGreater(rows[7]["fine_motion"]["support"], 8)
        rows[7]["fine_motion"]["edge"] = 0
        self.assertFalse(any("fine_motion" in h["reasons"] for h in detect_candidates(rows, {}, self.p)))
        with self.assertRaises(ValueError):
            detect_candidates(rows, {}, dict(self.p, fine_motion="true"))

    def test_fine_motion_exclusions(self):
        for frames in ([self.a] * 8 + [self.a + 25] * 9, [np.roll(self.a, i, axis=0) for i in range(17)]):
            _, _, hits = self.scan(frames)
            self.assertFalse(any("fine_motion" in h["reasons"] for h in hits))
        masks = [np.zeros_like(self.a, dtype=bool) for _ in frames]
        masks[7][10, 10] = True
        rows = estimate_pairs(frames, range(17), masks, self.p)
        self.assertFalse(rows[7].get("fine_motion"))
        rows = estimate_pairs(frames, range(17), None, dict(self.p, fine_motion=False))
        self.assertFalse(any("fine_motion" in r for r in rows))

    def test_jump_shadow_is_separate(self):
        sparse = np.full_like(self.a, 90)
        for center in [(30, 22), (68, 65), (112, 35), (140, 69)]:
            cv2.circle(sparse, center, 2, 210, -1)
        for source, shift, method in ((sparse, 2, "dense"), (self.a, 0.45, "trajectory")):
            moved = cv2.warpAffine(
                source, np.float32([[1, 0, shift], [0, 1, 0]]), (160, 90), borderMode=cv2.BORDER_REFLECT
            )
            frames = [source] * 10 + [moved] * 11
            rows, _, hits = self.scan(frames)
            off = dict(self.p, jump_shadow=False)
            baseline = estimate_pairs(frames, range(21), None, off)
            self.assertFalse(any("dense_shadow" in r for r in baseline))
            self.assertEqual(shadow_jumps(rows, hits, off), [])
            proposals = shadow_jumps(rows, hits, self.p)
            self.assertEqual(
                [(h["index"], h["method"]) for h in proposals], [(10, method)] if method == "dense" else []
            )
            self.assertEqual(hits, detect_candidates(baseline, {}, off))
            self.assertEqual(10 in [h["index"] for h in cut_alerts(hits)], method == "trajectory")
            rollback = detect_candidates(rows, {}, dict(self.p, trajectory_prediction=False))
            self.assertNotIn(10, [h["index"] for h in cut_alerts(rollback)])
            if method == "trajectory":
                self.assertIn("trajectory", next(h for h in hits if h["index"] == 10)["reasons"])
                self.assertEqual(shadow_jumps(rows, rollback, self.p), [])
            forced = detect_candidates(rows, {}, dict(self.p, edl=[10]))
            self.assertEqual(shadow_jumps(rows, forced, self.p), [])
            rows[8]["reason"] = "discontinuity"
            self.assertEqual(shadow_jumps(rows, hits, self.p), [])
            self.assertFalse(any("trajectory" in h["reasons"] for h in detect_candidates(rows, {}, self.p)))
        with self.assertRaises(ValueError):
            estimate_pairs(frames, range(21), None, dict(self.p, jump_shadow="active"))

    def test_dense_mask_exclusion(self):
        frames = [np.full_like(self.a, 90)] * 8
        masks = [np.ones_like(self.a, dtype=bool)] * 8
        rows = estimate_pairs(frames, range(8), masks, self.p)
        self.assertFalse(any("dense_shadow" in r for r in rows))
        self.assertEqual(shadow_jumps(rows, [], self.p), [])

    def test_bilateral_preserves_short_inserts(self):
        # A one-sided check lost 16 edges on these four seeds.
        p = dict(self.p, seed=1021, min_coverage=0.22, max_roundtrip=0.01, max_residual=0.01)
        for seed in range(4):
            rng = np.random.default_rng(seed)
            texture = cv2.GaussianBlur(rng.integers(0, 255, (90, 160), np.uint8), (5, 5), 1)
            for speed in (1, 4, 8, 16, 24):
                for length in (1, 3, 5):
                    with self.subTest(seed=seed, speed=speed, length=length):
                        frames = [np.roll(texture, i * speed, axis=1) for i in range(16 + length)]
                        for i in range(8, 8 + length):
                            frames[i][:25, :40] = 255 - frames[i][:25, :40]
                        rows = estimate_pairs(frames, range(len(frames)), None, p)
                        hits = detect_candidates(rows, {}, p)
                        alerts = {h["index"] for h in cut_alerts(hits)}
                        proposals = shadow_local_continuity(rows, hits, p)
                        for indices in proposals.values():
                            self.assertTrue({8, 8 + length} <= alerts - set(indices))

    def test_moving_insert_and_control(self):
        for seed in range(600, 604):
            rng = np.random.default_rng(seed)
            bg = cv2.GaussianBlur(rng.integers(0, 255, (90, 160), np.uint8), (5, 5), 1)
            tile = rng.integers(0, 255, (42, 84), np.uint8)
            for speed in (3, 7):
                for length in (0, 1, 3, 5):
                    frames = []
                    for i in range(16 + length):
                        z = bg.copy()
                        t = np.roll(tile, i * speed, axis=1)[:, :52]
                        z[22:64, 50:102] = 255 - t if 8 <= i < 8 + length else t
                        frames.append(z)
                    rows = estimate_pairs(frames, range(len(frames)), None, self.p)
                    active = detect_candidates(rows, {}, self.p)
                    self.assertEqual(
                        {h["index"] for h in cut_alerts(active) if "moving_local" in h["reasons"]},
                        {8, 8 + length} if length else set(),
                    )
                    off = detect_candidates(rows, {}, dict(self.p, moving_local=False))
                    self.assertFalse(any("moving_local" in h["reasons"] for h in off))
        mask = np.zeros_like(bg, bool)
        mask[22:64, 50:102] = True
        masked = estimate_pairs(frames, range(len(frames)), [mask] * len(frames), self.p)
        self.assertFalse(any("local_match" in r for r in masked))
        with self.assertRaises(ValueError):
            estimate_pairs(frames, range(len(frames)), None, dict(self.p, moving_local=1))

    def test_paired_peaks_and_discontinuities(self):
        rows = [
            dict(
                index=i,
                pts=i,
                previous_pts=i - 1,
                local_match=None,
                global_change=0.01,
                continuity=dict(peak=0.03),
                reason="tracked",
                status="VALID",
                loss=0,
                local=0,
            )
            for i in range(1, 18)
        ]
        for i in (6, 8):
            rows[i].update(global_change=0.04, continuity=dict(peak=0.12))

        def alerts():
            return {
                h["index"]
                for h in cut_alerts(detect_candidates(rows, {}, self.p))
                if "moving_local" in h["reasons"]
            }

        self.assertEqual(alerts(), {7, 9})
        rows[7]["pts"] += 4
        self.assertFalse(alerts())
        rows[7]["pts"] -= 4
        rows[7]["reason"] = "discontinuity"
        self.assertFalse(alerts())

    def test_model_plan(self):
        p = fixture(90)
        cuts = [dict(index=17), dict(index=18), dict(index=50, review_only=True)]
        local = select_frames(range(90), cuts, dict(uncertain=[[0, 90]]), [], p)
        result = model_samples(range(90), cuts, local, [], p)
        ids = [r["frame_index"] for r in result]
        self.assertTrue({0, 16, 17, 18, 89} <= set(ids))
        self.assertLess(len(ids), len(local))
        self.assertEqual(ids, sorted(set(ids)))
        self.assertFalse(model_samples(range(90), cuts, local, [(0, 90, "protected")], p))
        with self.assertRaises(ValueError):
            model_samples(range(90), cuts, local[:-1], [], p)


class TrackingGuard(unittest.TestCase):
    def setUp(self):
        self.policy = dict(
            window=3,
            threshold_version="test",
            thresholds=dict(local=0.075, loss=0.7, global_change=0.24, cumulative=0.54),
        )
        self.rows = [
            dict(
                index=i,
                status="VALID",
                reason="tracked",
                global_change=0.05,
                loss=0.2,
                local=0.1 if i == 4 else 0.01,
                coverage=0.4,
                points=50,
                inlier=0.5,
                continuity=dict(
                    error=0.03,
                    peak=0.1,
                    correlation=0.9,
                    brightness=0.01,
                    level=0.5,
                    shift=[0, 0],
                    contrast=12,
                ),
            )
            for i in range(1, 8)
        ]
        self.center = self.rows[3]
        self.center["continuity"].update(error=0.06, peak=0.2)

    def check_hit(self, **kwargs):
        hits = detect_candidates(self.rows, {}, dict(self.policy, **kwargs))
        return next(h for h in hits if h["index"] == 4)

    def test_live_and_rollback(self):
        self.assertEqual(self.check_hit()["filter_version"], "tracking-1")
        self.assertFalse(cut_alerts([self.check_hit()]))
        self.assertTrue(cut_alerts([self.check_hit(tracking_guard=False)]))
        self.assertTrue(cut_alerts([self.check_hit(edl=[4])]))
        with self.assertRaises(ValueError):
            self.check_hit(tracking_guard="false")

    def test_stage2_live_and_rollback(self):
        self.center.update(reason="low confidence", status="UNKNOWN")
        active = self.check_hit()
        self.assertFalse(cut_alerts([active]))
        self.assertEqual(active["filter_version"], "tracking-2")
        self.assertNotIn("shadow_review_only", active)
        for key in ("edl", "protected", "model", "reverse", "cuts", "speed", "discontinuities"):
            self.assertTrue(cut_alerts([self.check_hit(**{key: [4]})]))
        for key in ("tracking_stage2", "trajectory_prediction"):
            with self.assertRaises(ValueError):
                self.check_hit(**{key: 1})
        h = self.check_hit(tracking_stage2=False)
        self.assertEqual(cut_alerts([h]), [h])
        self.assertEqual(h.pop("shadow_review_only"), "tracking-2")
        self.assertEqual(h, self.check_hit(tracking_guard=False))
        self.assertNotIn("shadow_review_only", self.check_hit(protected=[4]))
        self.center.update(points=29)
        self.assertTrue(cut_alerts([self.check_hit()]))

    def test_spikes_and_missing_context(self):
        self.center["continuity"]["peak"] = 0.25
        self.assertTrue(cut_alerts([self.check_hit()]))
        self.center["continuity"]["peak"] = 0.2
        self.rows.pop()
        self.assertTrue(cut_alerts([self.check_hit()]))

    def test_bilateral_shadow_is_nested_and_observational(self):
        from copy import deepcopy

        rows = deepcopy(self.rows)
        for i, row in enumerate(rows):
            row.update(
                pts=i + 1, previous_pts=i, fine_motion=dict(support=40, edge=0.02, vector=[0, 0], spread=0)
            )
            row["continuity"].update(error=0.03, peak=0.12)
        rows[3]["continuity"]["error"] = 0.06
        hit = dict(index=4, reasons=["local"])
        before = deepcopy(rows)
        active = detect_candidates(
            rows, {}, dict(self.policy, tracking_guard=False, local_continuity_shadow=False)
        )
        self.assertEqual(active[0]["filter_version"], "bilateral-1")
        self.assertFalse(cut_alerts(active))
        for opts in (dict(local_continuity_basic=False), dict(protected=[4])):
            self.assertTrue(
                cut_alerts(detect_candidates(rows, {}, dict(self.policy, tracking_guard=False, **opts)))
            )
        for key in ("moving_local", "local_continuity_basic"):
            with self.assertRaises(ValueError):
                self.check_hit(**{key: 1})

        def proposals():
            return shadow_local_continuity(rows, [hit], self.policy)

        self.assertEqual(proposals(), dict(basic=[4], expanded=[4]))
        self.assertEqual(rows, before)
        self.assertEqual(hit, dict(index=4, reasons=["local"]))
        rows[3].update(status="UNKNOWN", reason="low confidence")
        self.assertEqual(proposals(), dict(basic=[], expanded=[4]))
        for field in ("edl", "protected", "trajectory", "motion_discontinuity", "fine_motion"):
            hit["reasons"].append(field)
            self.assertFalse(any(proposals().values()))
            hit["reasons"].pop()
        for j in (2, 4):
            rows[j]["continuity"]["peak"] = 0.01
            self.assertFalse(any(proposals().values()))
            rows[j]["continuity"]["peak"] = 0.12
        rows[1]["reason"] = "discontinuity"
        self.assertFalse(any(proposals().values()))
        with self.assertRaises(ValueError):
            shadow_local_continuity(rows, [hit], dict(self.policy, local_continuity_shadow="active"))
