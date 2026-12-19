import sys
import unittest
from array import array
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from scene_render import annotate, signals


class Audio(unittest.TestCase):
    def test_measurement_is_authoritative(self):
        pcm = array("h", [0, 1, 2, 0, 0, 0, 3, 0])
        facts = signals(pcm.tobytes(), 1, 2)
        self.assertEqual(facts["signals"], [[1, 3], [6, 7]])
        self.assertEqual(signals(bytes(16), 1, 2)["signals"], [])
        self.assertEqual(annotate(facts, {"speech": "uncertain"})["measured"], facts)
        with self.assertRaises(ValueError):
            annotate(facts, {"signals": [[3, 5]]})
