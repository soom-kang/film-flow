import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
import preflight_v6 as pf


class Preflight(unittest.TestCase):
    def test_unavailable(self):
        for error in (ImportError(), OSError(), RuntimeError()):
            with patch.object(pf, "smoke", side_effect=error):
                self.assertEqual(pf.check()["status"], "BLOCKED")
        self.assertEqual(pf.check("0" * 64)["status"], "BLOCKED")

    def test_supported(self):
        if Path(sys.prefix).name == "v6-env":
            self.assertEqual(pf.check()["status"], "PASS")
        else:
            self.assertIn(pf.check()["status"], ("PASS", "BLOCKED"))
