import os
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

from scene_pair import digest, prepare_blind, select_scene, verify_applied, verify_pair
from test_v6_render import fixture, render


def pair_fixture(root):
    src, p = fixture(root)
    p.update(cuts=[[0, 2, True], [2, 4, True], [10, 2, True]], cues=[])
    pair = dict(
        run_id="run",
        revision=1,
        criteria=["rhythm", "flow"],
        sessions=["planner", "owner", "editor"],
        context=[2, 2],
        length=[8, 8],
        allow_silence=False,
        audio_criterion=False,
        arms={},
    )
    for label, i in zip("AB", [2, 6]):
        plan = deepcopy(p)
        plan["cuts"][1][0] = i
        path = root / (label + ".mp4")
        receipt = render(src, plan, path)
        pair["arms"][label] = dict(
            path=str(path),
            plan=plan,
            receipt=receipt,
            edl_sha256=digest(plan),
            render_sha256=receipt["render_sha256"],
        )
    return pair


def observations(pair):
    b = pair["blind"]
    o = dict(
        pair_digest=b["pair_digest"],
        observer_ref="person",
        consent=True,
        route="user",
        x_sha256=b["x_sha256"],
        y_sha256=b["y_sha256"],
    )
    for label in "XY":
        o[label] = dict(
            mandatory=True,
            playback="PASS",
            audio="PASS",
            observations_ref="log",
            scores=[1, 1],
            notes=["good", "flow"],
            run_id=pair["run_id"],
            observer_ref="person",
            media_sha256=o[label.lower() + "_sha256"],
            speed=1,
            duration_ms=333,
            observations=[dict(at_ms=10, note="onset")],
            segments=[[0, 333, 333]],
            audio_output=True,
        )
    return o


class Pair(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.p = pair_fixture(self.root)

    def test_blind(self):
        p = self.p
        with patch("scene_pair.secrets.randbelow", return_value=1):
            b = prepare_blind(p, self.root / "owner")
        self.assertEqual(b, prepare_blind(p, self.root / "owner"))
        p["blind"] = b
        self.assertEqual(set(os.listdir(b["folder"])), {"X.mp4", "Y.mp4"})
        obs = observations(p)

        def choose():
            return select_scene(p, obs, p["criteria"])

        decision = choose()
        self.assertEqual(decision["candidate"], "A", decision)
        obs["X"]["scores"][0] = 2
        self.assertEqual(choose()["candidate"], b["map"]["X"])
        obs["X"]["mandatory"] = False
        self.assertEqual(choose()["candidate"], b["map"]["Y"])
        obs["Y"]["mandatory"] = False
        self.assertIsNone(choose()["selected_edl_sha256"])
        obs = observations(p)
        obs["X"]["audio_output"] = False
        self.assertIsNone(choose()["selected_edl_sha256"])
        obs = observations(p)
        obs["observer_ref"] = "planner"
        self.assertIsNone(choose()["selected_edl_sha256"])
        obs = observations(p)
        os.utime(Path(b["folder"]) / "X.mp4", (5, 5))
        self.assertIsNone(choose()["selected_edl_sha256"])

    def test_changed_and_identical(self):
        p = self.p
        self.assertEqual(verify_pair(p)["status"], "PASS")
        orig = p["arms"]["B"]
        p["arms"]["B"] = p["arms"]["A"]
        self.assertNotEqual(verify_pair(p)["status"], "PASS")
        p["arms"]["B"] = orig
        p["arms"]["B"]["plan"]["cuts"][1][-1] = False
        self.assertNotEqual(verify_pair(p)["status"], "PASS")

    def test_applied(self):
        rows = self.p["arms"]["A"]["receipt"]["source_frame_map"]
        d = dict(
            selected_edl_sha256="a" * 64,
            before=rows[:2],
            after=rows[-2:],
            core=rows[2:-2],
            fps="24/1",
            effects=[
                dict(track=t, span=[-1, 5], handle=[0, 6], keyframes=[0, 1])
                for t in ("J", "L", "mix", "dissolve")
            ],
        )
        d["digest"] = digest(d)
        timeline = dict(
            decision_digest=d["digest"],
            core_range=[2, 6],
            source_frame_map=rows,
            effects=[dict(e, span=[1, 7]) for e in d["effects"]],
        )
        self.assertEqual(verify_applied(d, timeline, "24/1")["status"], "PASS")
        bad = deepcopy(timeline)
        bad["source_frame_map"][0]["index"] += 1
        self.assertEqual(verify_applied(d, bad, "24/1")["status"], "FAIL")
        timeline["effects"].pop()
        self.assertNotEqual(verify_applied(d, timeline, "24/1")["status"], "PASS")

    def test_model_and_redistribution(self):
        from test_v6_capabilities import ENV, KEY, OBS, evaluate

        p = self.p
        env = dict(ENV, model="gpt-6.3-astra")
        p["capability"] = evaluate(dict(OBS, requested=env, environment=env), KEY)
        with patch("scene_pair.secrets.randbelow", return_value=0):
            p["blind"] = prepare_blind(p, self.root / "fixed")
        o = observations(p)
        o.update(
            route="model",
            environment=env,
            task_id="selector",
            dispatch_id="fresh",
            capability_ref="cap",
            neutral=True,
            parent=None,
        )
        for label in "XY":
            o[label].update(capability_ref="cap", receipt_ref="display" + label)

        def choose():
            return select_scene(p, o, p["criteria"])

        result = choose()
        self.assertEqual(result["candidate"], "A", result)
        o["environment"] = dict(env, cli_version="changed")
        self.assertIsNone(choose()["selected_edl_sha256"])
        o.update(environment=env, parent="owner")
        self.assertIsNone(choose()["selected_edl_sha256"])
        o.update(parent=None, x_sha256="a" * 64)
        self.assertIsNone(choose()["selected_edl_sha256"])

    def test_deliberate_mute(self):
        p = self.p
        arm = p["arms"]["B"]
        plan = arm["plan"]
        plan["cuts"] = [[i, n, False] for i, n, _ in plan["cuts"]]
        p["context"] = [0, 0]
        path = self.root / "silent.mp4"
        r = render(self.root / "src.mp4", plan, path)
        arm.update(receipt=r, path=str(path), edl_sha256=digest(plan), render_sha256=r["render_sha256"])
        self.assertEqual(verify_pair(p)["status"], "BLOCKED")
        p["allow_silence"] = True
        self.assertTrue(verify_pair(p)["audio_applicable"])
        p["audio_applicable"] = False
        self.assertEqual(verify_pair(p)["status"], "BLOCKED")


class BetaContext(unittest.TestCase):
    def test_phase_and_context(self):
        for fps in ("30000/1001", "60000/1001"):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                src, p = fixture(root, fps)

                def rows(name, head):
                    plan = dict(p, cuts=head + [[4, 4, True], [12, 2, True]], cues=[])
                    return render(src, plan, root / (name + ".mp4"))["source_frame_map"]

                pair = dict(
                    run_id="test",
                    revision=1,
                    criteria=["flow"],
                    sessions=["owner"],
                    context=[2, 2],
                    length=[8, 9],
                    allow_silence=False,
                    audio_criterion=False,
                    arms={},
                )
                for k, n in (("A", 4), ("B", 5)):
                    path = root / (k + ".mp4")
                    plan = dict(p, cuts=[[2, 2, True], [4, n, True], [12, 2, True]], cues=[])
                    receipt = render(src, plan, path)
                    pair["arms"][k] = dict(
                        path=str(path),
                        plan=plan,
                        receipt=receipt,
                        edl_sha256=digest(plan),
                        render_sha256=receipt["render_sha256"],
                    )
                report = verify_pair(pair)
                self.assertEqual(report["status"], "PASS", report)
                base = pair["arms"]["A"]["receipt"]["source_frame_map"]
                decision = dict(
                    selected_edl_sha256="a" * 64,
                    core=base[2:6],
                    before=base[:2],
                    after=base[-2:],
                    fps=fps,
                    effects=[],
                )
                decision["digest"] = digest(decision)

                def applied(data):
                    t = dict(
                        decision_digest=decision["digest"],
                        core_range=[len(data) - 6, len(data) - 2],
                        source_frame_map=data,
                        effects=[],
                    )
                    return verify_applied(decision, t, fps)["status"]

                shifted = rows("shift", [[0, 1, True], [2, 2, True]])
                self.assertEqual(applied(shifted), "PASS")
                shifted[4]["source_sample"] += 1
                self.assertEqual(applied(shifted), "FAIL")
                self.assertEqual(applied(rows("dup", [[2, 2, True], [2, 2, True]])), "FAIL")
                self.assertEqual(applied(rows("changed", [[1, 2, True]])), "FAIL")
