"""Published synthetic controls are local regression inputs only."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from capabilities_v6 import evaluate, playback_eligible, route, selection_route

H, J, K = ("a" * 64, "b" * 64, "c" * 64)
ENV = dict(model="probe", effective_effort="high", cli_version="1", tool_version="2", input_format="video")
KEY = dict(
    media_sha256=H,
    silent_sha256=J,
    still_sha256=K,
    duration_ms=5000,
    still="magenta-right",
    motion=[["yellow-left", 300], ["magenta-right", 1900], ["cyan-center", 3100]],
    sounds=[["high", 700], ["low", 2700]],
    speech="violet comet",
    sync=["after", "before"],
)
PLAY = dict(
    run_id="probe",
    media_sha256=H,
    observer_ref="observer",
    receipt_ref="display",
    capability_ref="cap",
    speed=1,
    duration_ms=5000,
    segments=[[0, 2000, 2000], [2000, 5000, 3000]],
    audio_output=True,
    observations=[dict(at_ms=700, note="high")],
)
OBS = dict(
    KEY,
    silent=True,
    receipt_ref="direct",
    silent_ref="control",
    still_ref="png",
    observer_ref="observer",
    capability_ref="cap",
    requested=ENV,
    environment=ENV,
    playback=PLAY,
    dispatch_ref="orca",
    direct=True,
)


def sheet():
    env = dict(ENV, input_format="sheet")
    return evaluate(dict(OBS, requested=env, environment=env), KEY)


class Probe(unittest.TestCase):
    def test_samples(self):
        c = sheet()
        self.assertEqual(c["results"]["realtime_playback_review"], "NOT_RUN")
        for role in (
            "source_analysis",
            "secondary_analysis",
            "narrative_analysis",
            "visual_analysis",
            "visual_review",
            "creative_planner",
        ):
            self.assertEqual(route(role, c), "PASS")
            self.assertEqual(route(role, None), "BLOCKED")
        self.assertEqual(route("scene_selector", c), "WAIT_HUMAN")
        self.assertEqual(route("direction_reviewer", c), "WAIT_PLAYBACK")
        self.assertEqual(route("technical_reviewer", c), "BLOCKED")
        self.assertEqual(route("technical_reviewer", c, measured="PASS"), "PASS")
        for consent, expected in [(None, "WAIT_HUMAN"), (False, "DECLINED"), (True, "USER")]:
            self.assertEqual(selection_route(c, consent), expected)

    def test_controls(self):
        c = evaluate(OBS, KEY)
        self.assertEqual(set(c["results"].values()), {"PASS"})
        self.assertEqual(route("scene_selector", c, audio_required=True), "PASS")
        self.assertEqual(route("direction_reviewer", sheet(), c, True), "PASS")
        for k, v, sense, expected in [
            ("sounds", [["high", 0], ["low", 3000]], "audio_understanding", "FAIL"),
            ("silent", False, "audio_understanding", "FAIL"),
            ("motion", KEY["motion"][1:], "temporal_understanding", "FAIL"),
            ("speech", "other", "speech_understanding", "FAIL"),
            ("sync", ["before", "after"], "audio_visual_sync", "FAIL"),
            ("direct", False, "temporal_understanding", "BLOCKED"),
            ("receipt_ref", "", "realtime_playback_review", "BLOCKED"),
            ("environment", dict(ENV, effective_effort="unknown"), "image_understanding", "BLOCKED"),
            ("rejected", True, "realtime_playback_review", "FAIL"),
        ]:
            with self.subTest(k=k):
                result = evaluate(dict(OBS, **{k: v}), KEY)
                self.assertEqual(result["results"][sense], expected)
                # Speech is independent of generic listening and sync.
                if k != "speech":
                    self.assertNotEqual(route("scene_selector", result, audio_required=True), "PASS")

    def test_playback(self):
        c = evaluate(OBS, KEY)
        self.assertTrue(playback_eligible(c, ENV, PLAY, H, True))
        self.assertFalse(playback_eligible(c, ENV, PLAY, J, False))
        self.assertFalse(playback_eligible(c, dict(ENV, cli_version="new"), PLAY, H, True))
        for key, value in [
            ("segments", [[0, 4999, 4999]]),
            ("segments", [[0, 5000, 10]]),
            ("segments", [[0, 2000, 2000], [2001, 5000, 2999]]),
            ("receipt_ref", ""),
            ("speed", True),
            ("speed", 2),
            ("audio_output", False),
            ("observations", []),
        ]:
            self.assertFalse(playback_eligible(c, ENV, dict(PLAY, **{key: value}), H, True))
        visual = evaluate(dict(OBS, playback=dict(PLAY, audio_output=False)), KEY)
        self.assertEqual(route("direction_reviewer", sheet(), visual, True), "WAIT_AUDIO")
        self.assertEqual(route("direction_reviewer", sheet(), visual, False), "PASS")


class ProbeMedia(unittest.TestCase):
    def test_private_controls(self):
        from tempfile import TemporaryDirectory

        from capabilities_v6 import synthetic_controls
        from check_render_v6 import inspect_media

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                synthetic_controls(root / "public", root / "public" / "truth.json")
            key = synthetic_controls(root / "public", root / "answer.json")
            signal = inspect_media(root / "public" / "one.mp4", 24)
            control = inspect_media(root / "public" / "two.mp4", 24)
            self.assertEqual(signal["rgb_sha256"], control["rgb_sha256"])
            self.assertEqual(len(signal["audio"]["signals"]), 2)
            self.assertEqual(control["audio"]["signals"], [])
            for (i, _), start in zip(signal["audio"]["signals"], key["samples_at"]):
                self.assertEqual(i, start + 1)
            self.assertTrue((root / "public" / "image.png").is_file())
            self.assertEqual(len(key["motion"]), 3)
