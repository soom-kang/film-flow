import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
import boundary_v6 as b
from test_v6_motion import Motion as _Fixture
from test_v6_motion import m, np, policy
from test_v6_sampling import fixture, select_frames

base = _Fixture.base
del _Fixture


class Boundaries(unittest.TestCase):
    def test_full_scan(self):
        p = dict(
            policy(),
            thresholds=dict(global_change=0.2, local=0.1, loss=0.8, cumulative=0.18),
            window=3,
            threshold_version="synthetic",
        )
        for length in (1, 3, 5, 8, 12):
            patch = base.copy()
            patch[:40, :60] = 255 - patch[:40, :60]
            frames = [base] * 3 + [patch] * length + [base] * 3
            pts = range(len(frames))
            pairs = m.estimate_pairs(iter(frames), pts, None, p)
            candidates = b.detect_candidates(pairs, {}, p)
            self.assertEqual([c["index"] for c in candidates], [3, 3 + length])
            self.assertIn("local", candidates[0]["reasons"])
            rows = select_frames(pts, candidates, {}, [], fixture(len(frames)))
            self.assertTrue({2, 3, 2 + length, 3 + length} <= {r["frame_index"] for r in rows})
        for other in (np.full_like(base, 255), np.roll(base, 95, axis=1), 255 - base):
            blend = [((1 - t) * base + t * other).astype("uint8") for t in np.linspace(0, 1, 6)]
            for frames in ([base, other, base], blend):
                self.assertTrue(
                    b.detect_candidates(m.estimate_pairs(frames, range(len(frames)), None, p), {}, p)
                )

    def test_video_diagnostic(self):
        import subprocess
        import tempfile

        from sampling import analyze

        p = dict(
            policy(),
            width=144,
            axis="dx",
            threshold_version="synthetic",
            window=3,
            thresholds=dict(global_change=0.2, local=0.1, loss=0.8, cumulative=0.18),
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.mp4"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    "testsrc2=s=160x120:r=24",
                    "-frames:v",
                    "12",
                    "-c:v",
                    "mpeg4",
                    path,
                ],
                check=True,
            )
            result = analyze(path, p)
            self.assertEqual(result["status"], "DIAGNOSTIC_ONLY")
            self.assertEqual(len(result["motion"]["pairs"]), 11)
            self.assertIn("jump_shadow_proposals", result)
            self.assertEqual(set(result["local_continuity_shadow"]), {"basic", "expanded"})
            off = analyze(path, dict(p, jump_shadow=False, local_continuity_shadow=False))
            self.assertEqual(off["local_continuity_shadow"], dict(basic=[], expanded=[]))
            self.assertEqual(off["jump_shadow_proposals"], [])
            for key in (
                "candidates",
                "cut_alert_indices",
                "sampling_manifest",
                "model_sample_plan",
                "shadow_review_indices",
            ):
                self.assertEqual(result[key], off[key])
            self.assertEqual(result["sampling_manifest"][-1]["frame_index"], 11)

    def test_resolve(self):
        source = dict(frames=9, source_digest="a" * 64)
        c = [dict(index=3)]
        evidence = dict(verifier="sol", observations={3: dict(kind="non_cut", originals=[2, 3])})
        self.assertEqual(b.resolve_boundaries(c, source, {})["status"], "BLOCKED")
        self.assertEqual(b.resolve_boundaries(c, source, evidence)["status"], "PASS")
        obs = evidence["observations"][3]
        obs.update(ambiguous=True)
        self.assertEqual(b.resolve_boundaries(c, source, evidence)["status"], "BLOCKED")
        obs.update(provenance="render-log", kind="dissolve")
        self.assertEqual(b.resolve_boundaries(c, source, evidence)["status"], "BLOCKED")
        obs.update(span=[3, 6], handles=[[1, 3], [6, 7]], audio={"a": [0, 42]}, originals=list(range(1, 7)))
        self.assertEqual(b.resolve_boundaries(c, source, evidence)["status"], "PASS")

    def test_low_texture_is_reviewed_without_cut_spam(self):
        p = dict(
            policy(),
            window=3,
            threshold_version="test",
            thresholds=dict(global_change=0.24, loss=0.7, local=0.075, cumulative=0.54),
        )
        sky = np.full_like(base, 140)
        frames = [sky, sky + 1, sky + 2, sky + 40, sky + 1, sky, sky + 1]
        pairs = m.estimate_pairs(frames, range(len(frames)), None, p)
        raw = b.detect_candidates(pairs, {}, dict(p, texture_guard=False))
        hits = b.detect_candidates(pairs, {}, p)
        self.assertEqual([c["index"] for c in raw], list(range(1, 7)))
        self.assertEqual([c["index"] for c in b.cut_alerts(hits)], [3, 4])
        self.assertEqual(len(hits), len(raw))
        self.assertTrue(all(row["status"] == "UNKNOWN" for row in pairs))
        self.assertEqual(
            b.resolve_boundaries(hits, dict(frames=7, source_digest="a" * 64), {})["status"], "BLOCKED"
        )
        for key in ("model", "edl", "protected", "speed", "reverse", "discontinuities"):
            mandatory = b.detect_candidates(pairs, {}, dict(p, **{key: [1]}))
            self.assertIn(1, [c["index"] for c in b.cut_alerts(mandatory)])
        with self.assertRaises(ValueError):
            b.detect_candidates(pairs, {}, dict(p, texture_guard="false"))
        pairs[0].pop("raw_peak")
        self.assertEqual(b.cut_alerts(b.detect_candidates(pairs, {}, p))[0]["index"], 1)

    def test_low_texture_local_insert_and_identical_provenance(self):
        p = dict(
            policy(),
            window=3,
            threshold_version="test",
            thresholds=dict(global_change=0.24, loss=0.7, local=0.075, cumulative=0.54),
        )
        sky = np.full_like(base, 120)
        patch = sky.copy()
        patch[:20, :30] = 155
        pairs = m.estimate_pairs([sky, sky, patch, sky, sky], range(5), None, p)
        hits = b.detect_candidates(pairs, {}, p)
        self.assertEqual([r["index"] for r in b.cut_alerts(hits)], [2, 3])
        self.assertEqual(len(hits), 4)
