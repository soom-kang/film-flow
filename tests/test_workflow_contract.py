import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
S = ROOT/"skills/film-flow"
sys.path.insert(0, str(S/"scripts"))
import select_refs


class Workflow(unittest.TestCase):
    def test_legacy_and_links(self):
        self.assertIn("version: 4", (S/"workflow.yaml").read_text())
        self.assertIn("allow_implicit_invocation: false", (S/"agents/openai.yaml").read_text())
        self.assertEqual(len(json.loads((ROOT/"evals/evals.json").read_text())["evals"]), 11)
        for v, owner in [(3, "claude-opus-5-5"), (4, "gpt-6.2-astra")]:
            data = (S/f"references/legacy/v{v}/workflow.yaml").read_text()
            self.assertIn(owner, data.split("stages:")[0])
        for file in S.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if not target.startswith("https:"):
                    self.assertTrue((file.parent/target.split("#")[0]).exists(), target)

    def test_references(self):
        tasks = [dict(role="repack", verified_identity=True), dict(role="fine", tracks=["captions"]),
                 dict(role="fine", tracks=["motion"]), dict(role="plan"), dict(role="question")]
        cases = json.loads((ROOT/"evals/v5.json").read_text())["evals"]
        self.assertEqual(len(tasks), len(cases))
        for case, task in zip(cases, tasks):
            refs = select_refs.packet(task)["references"]
            expected = [case["reference"]] if case["reference"] else []
            self.assertEqual([Path(r["path"]).stem for r in refs], expected)
            task["loaded"] = {r["path"]: r["version"] for r in refs}
            self.assertFalse(any(r["load"] for r in select_refs.packet(task)["references"]))
        self.assertRaises(ValueError, select_refs.select, {"role":"repack"})
        self.assertIn("editing/protection.md", select_refs.select(dict(role="fine", protection_risk=True)))
