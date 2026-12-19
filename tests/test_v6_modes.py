import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "skills/film-flow"
sys.path.insert(0, str(S / "scripts"))
from v6_policy import load_policy, resolve_mode, roles


class ModeTests(unittest.TestCase):
    def test_default_and_unreleased(self):
        release = {"balanced": True, "quality-first": False}
        request = {"kind": "new_creative", "modes": []}
        self.assertEqual(resolve_mode(request, release)["mode"], "balanced")
        request["modes"] = ["quality-first"]
        self.assertEqual(resolve_mode(request, release)["route"], "BLOCKED")
        self.assertEqual(resolve_mode(request, dict.fromkeys(release, True))["route"], "V6")
        for modes in [["unknown"], ["balanced", "balanced"], ["quality-first", "balanced"], None]:
            self.assertEqual(resolve_mode(dict(request, modes=modes), release)["route"], "BLOCKED")

    def test_eval(self):
        release = json.loads((S / "release.json").read_text())
        self.assertEqual(release, {"balanced": False, "quality-first": False})
        for case in json.loads((ROOT / "evals/v6.json").read_text())["evals"]:
            with self.subTest(case["prompt"]):
                result = resolve_mode(case["request"], release)
                self.assertEqual(result["route"], case["route"])

    def test_roles(self):
        policy, _ = load_policy()
        default = roles(policy, "balanced", False)
        self.assertNotIn("scene_selector", default)
        self.assertNotIn("visual_review", default)
        self.assertEqual(default["source_analysis"]["model"], "gemini-4-hydrogen")
        self.assertEqual(default["direction_reviewer"]["effort"], "high")
        self.assertEqual(roles(policy, "balanced", True, True)["creative_planner"]["effort"], "xhigh")
        self.assertEqual(roles(policy, "balanced", True)["visual_analysis"]["effort"], "medium")
        qf = roles(policy, "quality-first", True)
        self.assertEqual(qf["scene_selector"]["model"], "gpt-6.3-astra")
        self.assertEqual(qf["visual_review"]["effort"], "high")
        self.assertEqual(qf["creative_planner"]["effort"], "xhigh")
        with self.assertRaises(ValueError):
            roles(policy, "quality-first", False)

    def test_grant(self):
        _, digest = load_policy()
        release = {"balanced": False, "quality-first": False}
        scope = dict(version=6, target="fixture", budget_ref="budget", policy_sha256=digest)
        grant = dict(
            scope,
            ref="trial",
            mode="balanced",
            issued_by="approval",
            max_uses=1,
            issued_at="2026-12-17T00:00:00Z",
            expires_at="2026-12-18T00:00:00Z",
        )
        request = dict(
            scope, kind="new_creative", modes=["balanced"], trial_grant=grant, now="2026-12-17T03:00:00Z"
        )
        self.assertEqual(resolve_mode(request, release)["route"], "V6")
        for change in (
            dict(target="other"),
            dict(trial_grant="trial"),
            dict(now=grant["expires_at"]),
            dict(trial_grant=dict(grant, max_uses=True)),
            dict(trial_grant=dict(grant, revoked=True)),
            dict(policy_sha256="0" * 64),
            dict(modes=["quality-first"]),
        ):
            self.assertEqual(resolve_mode(dict(request, **change), release)["route"], "BLOCKED")

    def test_resume(self):
        request = dict(kind="resume", binding=dict(version=6, mode="quality-first"))
        self.assertEqual(resolve_mode(request, {})["mode"], "quality-first")
        self.assertEqual(resolve_mode(dict(request, modes=["balanced"]), {})["route"], "BLOCKED")

    def test_existing_experiment_binding_and_resume_conflict(self):
        request = dict(kind="resume", binding=dict(version="v5-experiment"))
        self.assertEqual(resolve_mode(request, {})["route"], "RESUME")
        self.assertEqual(resolve_mode(dict(request, version=6), {})["route"], "BLOCKED")
        request["binding"] = dict(version=6, mode="balanced", workspace="original")
        self.assertEqual(resolve_mode(dict(request, workspace="changed"), {})["route"], "BLOCKED")


class Ranges(unittest.TestCase):
    def test_assignment(self):
        from v6_policy import visual_ranges

        self.assertEqual(visual_ranges("balanced", [], 100, True), [])
        self.assertEqual(visual_ranges("balanced", [[0, 2]], 100, False), [])
        self.assertEqual(visual_ranges("balanced", [[4, 7], [2, 5]], 100, True), [[2, 7]])
        self.assertEqual(visual_ranges("quality-first", [], 100, True), [[0, 100]])
        with self.assertRaises(ValueError):
            visual_ranges("quality-first", [], 100, False)
        with self.assertRaises(ValueError):
            visual_ranges("balanced", [[-1, 4]], 100, False)

    def test_invalid_release(self):
        request = dict(kind="new_creative", modes=[])
        self.assertEqual(
            resolve_mode(request, {"balanced": False, "quality-first": True})["route"], "BLOCKED"
        )

    def test_required_and_conditional_roles(self):
        from coordinator_v6 import assignments
        from test_v6_capabilities import sheet

        policy, _ = load_policy()
        for mode, terra in [("balanced", False), ("quality-first", True)]:
            cfg = roles(policy, mode, terra)
            grants = {
                k: dict(settings=v, scope="PASS", budget="PASS", receipt_ref="record")
                for k, v in cfg.items()
            }
            for k, v in grants.items():
                v["sample"] = sheet()
                v["sample"]["environment"].update(model=cfg[k]["model"], effective_effort=cfg[k]["effort"])
                v["sample"]["requested"] = v["sample"]["environment"]
            result = assignments(mode, terra, 100, [], grants)
            self.assertIn("source_analysis", result["roles"])
            self.assertNotIn("narrative_analysis", result["roles"])
            self.assertEqual(result["comparison_renders"], 2 if terra else 0)
            if terra:
                self.assertEqual(result["selector"], "WAIT_HUMAN")
                from test_v6_capabilities import OBS, KEY, evaluate

                for model, effort, expected in (
                    ("probe", "high", "WAIT_HUMAN"),
                    ("gpt-6.3-astra", "medium", "WAIT_HUMAN"),
                    ("gpt-6.3-astra", "high", "PASS"),
                ):
                    env = dict(OBS["environment"], model=model, effective_effort=effort)
                    grants["scene_selector"]["direct"] = evaluate(
                        dict(OBS, requested=env, environment=env), KEY
                    )
                    self.assertEqual(assignments(mode, terra, 100, [], grants)["selector"], expected)
                del grants["secondary_analysis"]
                with self.assertRaises(ValueError):
                    assignments(mode, terra, 100, [], grants)
            else:
                self.assertEqual(result["visual"], [])
                self.assertNotIn("secondary_analysis", result["roles"])
                self.assertIn(
                    "narrative_analysis",
                    assignments(mode, terra, 100, [], grants, unresolved_story=True)["roles"],
                )
            grants["source_analysis"]["scope"] = "DENIED"
            with self.assertRaises(ValueError):
                assignments(mode, terra, 100, [], grants)
