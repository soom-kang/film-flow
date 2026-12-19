"""Synthetic, coordinator-verified receipts. Never starts workers."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"
sys.path.insert(0, str(SCRIPTS))
from run_state import advance_v6, append_v6, digest, verify

C = json.loads((SCRIPTS / "contract_v6.json").read_text())
H = "a" * 64
J = "b" * 64


def event(s, action, **data):
    seq = s.get("seq", 0)
    return dict(
        version=6,
        seq=seq,
        event_id=str(seq),
        actor="owner",
        run_id="r",
        action=action,
        data=data,
        basis_refs=["proof"],
    )


def initial(qf=False, **extra):
    return dict(
        dict(
            workspace="w",
            target="fixture",
            owner_session="owner",
            version=6,
            run_id="r",
            mode="quality-first" if qf else "balanced",
            policy_sha256=H,
            snapshot_sha256=J,
            terra_enabled=qf,
            brief_sha256=H,
            scope_ref="scope",
            budget_ref="budget",
            grant_reservation_ref="grant",
            permissions="PASS",
            preflight="PASS",
            b_retry=0,
            deliverables=["movie", "srt"],
        ),
        **extra,
    )


def pinned(folder):
    from snapshot_v6 import create
    from v6_policy import load_policy

    root = Path(folder).resolve() / "snapshot"
    return dict(
        snapshot_root=str(root),
        snapshot_sha256=create(SCRIPTS.parent, root, "balanced", False),
        policy_sha256=load_policy()[1],
    )


class State(unittest.TestCase):
    def setUp(self):
        self.s = {}

    def send(self, action, **data):
        e = event(self.s, action, **data)
        self.s = advance_v6(self.s, e, C)
        return e

    def reject(self, action, **data):
        with self.assertRaises(ValueError):
            self.send(action, **data)

    def plan(self, qf=False, **extra):
        self.send("PREPARED", **initial(qf, **extra))
        self.send(
            "PLANNED",
            planner_session="planner",
            plan_digest=H,
            source_sha256=J,
            protection_digest=H,
            cues_digest=J,
            motion_digest=H,
            boundary_digest=J,
            analysis="PASS",
            scan="PASS",
            samples="PASS",
            criteria_digest=H,
            visual_session="terra" if qf else None,
            secondary="PASS" if qf else "NOT_RUN",
            visual_required=qf,
        )

    def test_identity(self):
        self.reject("PREPARED", **initial(preflight="BLOCKED"))
        self.reject("PREPARED", **initial(True, terra_enabled=False))
        self.reject("PREPARED", **initial(b_retry=True))
        self.reject("PREPARED", **initial(deliverables=["video", "srt"]))
        self.plan()
        e = event({}, "PREPARED", **initial())
        self.assertEqual(advance_v6(self.s, e, C), self.s)
        for bad in (
            dict(e, run_id="other"),
            dict(e, actor="other"),
            dict(e, event_id="late"),
            dict(e, data=initial(mode="quality-first")),
        ):
            with self.assertRaises(ValueError):
                advance_v6(self.s, bad, C)
        self.reject("PAIR_RENDERING")
        self.reject("ACCEPTED")

    def reserve(self, request, role, **extra):
        return self.send(
            "reserve",
            role=role,
            request_id=request,
            writer_session=request,
            task_id="t" + request,
            dispatch_id="d" + request,
            budget="PASS",
            **extra,
        )

    def finish(self, request, status="verified", **extra):
        return self.send(
            "status",
            request_id=request,
            status=status,
            released=True,
            settled=True,
            receipt_ref="receipt" + request,
            **extra,
        )

    def pair(self, n=0):
        self.plan(True, b_retry=n, retry_approval_ref="approved")
        self.send(
            "PAIR_RENDERING",
            scene_id="scene",
            constraints_sha256=H,
            context_range=[0, 10],
            core_range=[1, 9],
            timebase=[30, 1],
            edls={"A": H, "B": J},
        )
        self.reserve("a", "scene_renderer", arm="A")
        self.finish("a", render_sha256=H, qc="PASS", duration_frames=10, edl_sha256=H)
        self.reserve("b", "scene_renderer", arm="B", a_sha256=H)

    def test_cancel(self):
        self.pair()
        self.send("status", request_id="b", status="unknown", checked_at="t1")
        self.send("CANCEL_PENDING", approval_ref="user")
        self.send("status", request_id="b", status="live", checked_at="t2")
        self.reject("CANCELLED", stopped=True)
        self.reject("status", request_id="b", status="failed", settled=True, released=False)
        self.finish("b", "failed", cause="cancel", quarantined=True)
        self.send("CANCELLED", stopped=True)
        self.reject("BLOCKED", reason="x")

    def test_retry(self):
        for n in [0, 1]:
            self.s = {}
            self.pair(n)
            self.send("status", request_id="b", status="unknown", checked_at="t1")
            with self.assertRaises(ValueError):
                self.reserve("b2", "scene_renderer", arm="B", a_sha256=H)
            self.finish("b", "failed", cause="technical", quarantined=True)
            if n:
                with self.assertRaises(ValueError):
                    self.reserve("b2", "scene_renderer", arm="B", a_sha256=J)
                self.reserve("b2", "scene_renderer", arm="B", a_sha256=H)
                self.finish("b2", "failed", cause="technical", quarantined=True)
            with self.assertRaises(ValueError):
                self.reserve("b3", "scene_renderer", arm="B", a_sha256=H)

    def lock(self):
        self.plan()
        self.send("EDITING")
        self.reserve("rough", "rough_editor")
        self.finish("rough", timeline_digest=J)
        self.send(
            "LOCKED",
            lock_id="l",
            plan_digest=H,
            timeline_digest=J,
            motion_digest=H,
            boundary_digest=J,
            render_plan_digest=H,
            protection_digest=H,
            cues_digest=J,
            check=dict(lock_id="l", status="PASS", digest=H, verifier="rough"),
        )

    def freeze(self, n=1):
        files = {"movie": H, "srt": digest(n)}
        d = dict(
            lock_id="l",
            candidate_id="c" + str(n),
            revision=n,
            render_sha256=H,
            duration_ms=5000,
            outputs=files,
            file_set_digest=digest(files),
            review_refs=[],
            timeline_digest=J,
            mapping="PASS",
            source_frame_map=J,
            open_checks=[],
        )
        self.reject("FROZEN", **dict(d, review_refs=["old"]))
        self.send("FROZEN", **d)

    def subject(self):
        return {k: self.s["candidate"][k] for k in ("candidate_id", "file_set_digest", "render_sha256")}

    def tech(self, audio=True):
        subject = self.subject()
        check = dict(subject, lock_id="l", status="PASS", digest=J, verifier="sol" + str(self.s["seq"]))
        d = dict(
            subject,
            check=check,
            subtitle_sha256=self.s["candidate"]["outputs"]["srt"],
            render_plan_digest=H,
            technical="PASS",
            protection="PASS",
            audio_required=audio,
            audio_digest=J,
            visual="NOT_RUN",
            review_ref="tech" + str(self.s["seq"]),
        )
        self.reject("TECH_OK", **dict(d, check=dict(check, render_sha256=J)))
        self.reject("TECH_OK", **dict(d, check=dict(check, verifier="rough")))
        self.reject("TECH_OK", **dict(d, check=dict(check, file_set_digest=J)))
        self.reject("TECH_OK", **dict(d, subtitle_sha256=H))
        self.send("TECH_OK", **d)

    def opus(self, playback="NOT_RUN", audio="NOT_RUN"):
        from test_v6_capabilities import ENV, KEY, OBS, PLAY, evaluate

        reviewer = "opus" + str(self.s["seq"])
        return dict(
            self.subject(),
            reviewer_session=reviewer,
            parent=None,
            capability=evaluate(OBS, KEY),
            environment=ENV,
            display=dict(PLAY, run_id="r", observer_ref=reviewer),
            sample="PASS",
            playback=playback,
            audio=audio,
            neutral=True,
            review_ref="dir" + str(self.s["seq"]),
            capability_ref="cap",
        )

    def human(self):
        return dict(
            self.subject(),
            consent=True,
            observer_ref="human",
            local_ref="local",
            review_ref="user" + str(self.s["seq"]),
            speed=1,
            full=True,
            playback="PASS",
            audio="PASS",
            sync="PASS",
            observations=["at 1s"],
            result="PASS",
        )

    def test_observation(self):
        for audio, screen in [(False, False), (True, False), (True, True)]:
            self.s = {}
            self.lock()
            self.freeze()
            self.tech(audio)
            self.reject("DIRECTION_OK", **self.opus())
            self.reject("WAIT_PLAYBACK", **dict(self.opus(), sample="FAIL"))
            self.reject("WAIT_PLAYBACK", **dict(self.opus(), reviewer_session="planner"))
            if screen:
                self.send("WAIT_AUDIO", **dict(self.opus("PASS"), display_ref="proof"))
            else:
                self.send("WAIT_PLAYBACK", **self.opus())
            h = self.human()
            self.reject("DIRECTION_OK", **dict(h, consent=False))
            self.reject("DIRECTION_OK", **dict(h, candidate_id="other"))
            if audio:
                self.reject("DIRECTION_OK", **dict(h, audio="NOT_RUN"))
            else:
                h.update(audio="NOT_RUN", sync="NOT_RUN")
            self.send("DIRECTION_OK", **h)
            self.send("ACCEPTED", **self.subject(), signature="owner")
            self.reject("DELIVERED", **self.subject(), manifest="PASS")

    def change(self, target, defect, request):
        self.send(
            target,
            **self.subject(),
            defect=defect,
            result="FAIL",
            impact="unchanged",
            approval_ref="owner",
            budget="PASS",
        )
        role = "finishing_editor" if target == "REPAIRING" else "precision_editor"
        self.reserve(request, role)
        self.assertEqual(self.s["remaining"]["repair" if target == "REPAIRING" else "return"], 1)
        self.send("status", request_id=request, status="live", checked_at="now")
        e = self.finish(request, unchanged_mapping=True)
        self.assertEqual(self.s, advance_v6(self.s, e, C))

    def test_repair(self):
        self.lock()
        self.send("PRECISION")
        self.reserve("p", "precision_editor")
        self.finish("p", unchanged_mapping=True)
        self.assertEqual(self.s["remaining"]["return"], 1)
        self.freeze()
        self.change("PRECISION", "precision", "return")
        self.freeze(2)
        self.reject(
            "PRECISION",
            **self.subject(),
            defect="precision",
            result="FAIL",
            impact="unchanged",
            approval_ref="owner",
            budget="PASS",
        )
        self.change("REPAIRING", "srt_overlap", "repair")
        self.freeze(3)
        self.assertEqual(self.s["remaining_returns"], 0)
        self.assertEqual(self.s["remaining_repairs"], 0)
        self.tech()
        self.reject("ACCEPTED", **self.subject(), signature="owner")
        self.reject(
            "REPAIRING",
            **self.subject(),
            defect="srt_overlap",
            result="FAIL",
            impact="unchanged",
            approval_ref="owner",
            budget="PASS",
        )

    def test_exception(self):
        self.lock()
        self.freeze()
        self.tech()
        self.send("WAIT_PLAYBACK", **self.opus())
        self.send("DIRECTION_OK", **self.human())
        prior = self.subject()
        self.change("REPAIRING", "srt_overlap", "repair")
        self.freeze(2)
        self.tech()
        d = dict(
            self.subject(),
            signature="owner",
            prior=prior,
            picture="PASS",
            sound="PASS",
            meaning="PASS",
            change_scope="PASS",
            evidence_ref="proof",
        )
        self.reject("ACCEPTED", **dict(d, meaning="unknown"))
        self.send("ACCEPTED", **d)

    def test_pair_identity_and_recompare(self):
        self.pair()
        self.send("status", request_id="b", status="unknown", checked_at="t1")
        self.reject(
            "status",
            request_id="b",
            status="verified",
            released=True,
            settled=True,
            receipt_ref="receipta",
            render_sha256=J,
            qc="PASS",
            duration_frames=10,
            edl_sha256=J,
        )
        self.finish("b", render_sha256=J, qc="PASS", duration_frames=10, edl_sha256=J)
        self.send(
            "PAIR_VERIFIED",
            status="PASS",
            digest=H,
            pair_digest=J,
            x_sha256=H,
            y_sha256=J,
            private_mapping_ref="private",
            audio_applicable=True,
            inputs_digest=digest(self.s["pair"]),
        )
        self.send("WAIT_HUMAN", selector="NOT_RUN")
        obs = dict(
            pair_digest=J,
            x_sha256=H,
            y_sha256=J,
            observer_ref="human",
            consent=True,
            X=dict(playback="PASS", audio="PASS", observations_ref="x"),
            Y=dict(playback="PASS", audio="PASS", observations_ref="y"),
        )
        self.reject("OBSERVED", **dict(obs, consent=False))
        self.send("OBSERVED", **obs)
        decision = dict(
            run_id="r",
            pair_digest=J,
            criteria_digest=H,
            status="PASS",
            digest=H,
            reason="rhythm",
            selected_edl_sha256=H,
            candidate="A",
            observations_digest=digest(obs),
        )
        self.reject("SELECTED", **dict(decision, run_id="foreign"))
        self.reject("SELECTED", **dict(decision, selected_edl_sha256=J))
        self.send("SELECTED", **decision)
        self.send("EDITING")
        change = dict(
            approval_ref="approval",
            budget="PASS",
            change="structure",
            precision_required=False,
            plan_digest=J,
            motion_digest=H,
            boundary_digest=J,
            selection_preserved="PASS",
            selection_digest=digest(decision),
        )
        self.send("EDITING", **change)
        self.assertEqual(self.s["pair_revision"], 1)
        change.update(
            change="selection",
            constraints_sha256=J,
            scene_id="scene",
            timebase=[30, 1],
            context_range=[0, 10],
            core_range=[1, 9],
            edls={"A": J, "B": H},
            render_budget="PASS",
        )
        self.reject("EDITING", **change)
        self.reject("PAIR_RENDERING", **change)
        self.send("PAIR_RENDERING", **change, recompare_ref="new")
        self.assertIsNone(self.s["decision"])
        self.assertEqual(self.s["pair_revision"], 2)

    def test_scope(self):
        self.plan(True)
        self.send("WAIT_SCOPE", reason="no alternative")
        self.reject("EDITING", consent=True)
        self.send("CANCELLED", consent=False)

    def test_resume(self):
        self.plan()
        self.send("BLOCKED", reason="timeout")
        d = dict(
            permissions="PASS",
            snapshot="PASS",
            receipts="PASS",
            resolved="PASS",
            workspace="w",
            snapshot_sha256=J,
            policy_sha256=H,
        )
        self.reject("resume", **dict(d, permissions="FAIL"))
        self.reject("resume", **dict(d, policy_sha256=J))
        self.send("resume", **d)
        self.assertEqual(self.s["stage"], "PLANNED")

    def test_journal(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "journal"
            cmd = [sys.executable, str(SCRIPTS / "run_state.py"), str(path)]
            first = event(
                {}, "PREPARED", **initial(grant_reservation_ref=None, release_ref="test", **pinned(tmp))
            )
            with self.assertRaises(ValueError):
                append_v6(path, first)
            with patch("run_state.release_enabled", return_value=True):
                with patch("preflight_v6.check", return_value={"status": "BLOCKED"}):
                    with self.assertRaises(ValueError):
                        append_v6(path, first)
                self.assertFalse(path.exists())
                s = append_v6(path, first)
            second = event(s, "BLOCKED", reason="timeout")
            s = append_v6(path, second)
            before = path.read_bytes()
            self.assertEqual(append_v6(path, first), s)
            self.assertEqual(before, path.read_bytes())
            self.assertEqual(json.loads(subprocess.check_output(cmd))["seq"], 2)
            doc = json.loads(before)
            self.assertEqual(verify(doc), s)
            doc["events"][0]["data"]["terra_enabled"] = True
            with self.assertRaises(ValueError):
                verify(doc)
            with self.assertRaises(ValueError):
                append_v6(path, dict(second, event_id="race"))
            self.assertEqual(before, path.read_bytes())

    def test_direct_delivery(self):
        self.lock()
        self.freeze()
        self.tech()
        d = dict(
            self.opus("PASS", "PASS"),
            speed=1,
            full=True,
            observations=["at 1s"],
            sync="PASS",
            display_ref="player",
        )
        self.reject("DIRECTION_OK", **dict(d, display=dict(d["display"], run_id="other")))
        self.reject("DIRECTION_OK", **dict(d, display=dict(d["display"], duration_ms=4000)))
        self.send("DIRECTION_OK", **d)
        self.send("ACCEPTED", **self.subject(), signature="signed")
        self.send(
            "DELIVERED",
            **self.subject(),
            rendered_check_digest=J,
            outputs=self.s["candidate"]["outputs"],
            lock_id="l",
            manifest_digest=H,
            manifest="PASS",
            identity="PASS",
            results=dict(movie="PASS", srt="PASS"),
        )
        self.reject("CANCEL_PENDING", approval_ref="stop")

    def test_precision_relock(self):
        self.lock()
        self.freeze()
        change = dict(
            approval_ref="owner",
            budget="PASS",
            change="structure",
            precision_required=True,
            plan_digest=H,
            motion_digest=H,
            boundary_digest=J,
        )
        self.send("EDITING", **change)
        self.reserve("rough2", "rough_editor")
        self.finish("rough2", timeline_digest=J)
        self.assertEqual(self.s["remaining_returns"], 1)
        self.send(
            "LOCKED",
            lock_id="l2",
            plan_digest=H,
            timeline_digest=J,
            motion_digest=H,
            boundary_digest=J,
            render_plan_digest=H,
            protection_digest=H,
            cues_digest=J,
            check=dict(lock_id="l2", status="PASS", digest=H, verifier="rough2"),
        )
        files = {"movie": H, "srt": digest(2)}
        self.reject(
            "FROZEN",
            lock_id="l2",
            candidate_id="c2",
            revision=2,
            render_sha256=H,
            duration_ms=5000,
            outputs=files,
            file_set_digest=digest(files),
            review_refs=[],
            timeline_digest=J,
            mapping="PASS",
            source_frame_map=J,
            open_checks=[],
        )
        self.send("PRECISION")
        self.reserve("precision", "precision_editor")
        self.finish("precision", unchanged_mapping=True)
        self.assertEqual(self.s["remaining_returns"], 0)

    def test_preapproval_once(self):
        self.pair(1)
        self.finish("b", "failed", cause="technical", quarantined=True)
        self.reserve("b2", "scene_renderer", arm="B", a_sha256=H)
        self.finish("b2", "failed", cause="technical", quarantined=True)
        with self.assertRaises(ValueError):
            self.reserve(
                "b3",
                "scene_renderer",
                arm="B",
                a_sha256=H,
                retry_approval_ref="approved",
                approved_attempt=3,
            )

    def test_trial_ledger(self):
        import grant_ledger as ledger

        with tempfile.TemporaryDirectory() as tmp:
            path, db = Path(tmp) / "journal", Path(tmp) / "ledger"
            pins = pinned(tmp)
            g = dict(
                ref="grant",
                mode="balanced",
                target="fixture",
                budget_ref="budget",
                version=6,
                policy_sha256=pins["policy_sha256"],
                issued_by="owner",
                max_uses=1,
                issued_at="2020-01-01T00:00:00Z",
                expires_at="2099-01-01T00:00:00Z",
            )
            ledger.register(db, g)
            ref = ledger.reserve(db, g, "q", {"run_id": "r"})
            first = event({}, "PREPARED", **initial(grant_reservation_ref=ref, **pins))
            with self.assertRaises(ValueError):
                append_v6(path, first, db)
            ledger.settle(db, ref, "r")
            with self.assertRaises(ValueError):
                append_v6(path, dict(first, data=dict(first["data"], target="other")), db)
            self.assertFalse(path.exists())
            s = append_v6(path, first, db)
            self.assertEqual(append_v6(path, first, db), s)
            ledger.revoke(db, "grant")
            with self.assertRaises(ValueError):
                append_v6(path, first, db)
            # Revocation must not obstruct stopping live work.
            blocked = append_v6(path, event(s, "BLOCKED", reason="revoked"), db)
            self.assertEqual(blocked["stage"], "BLOCKED")

    def test_precision_after_human_wait(self):
        for wait in ("WAIT_PLAYBACK", "WAIT_AUDIO"):
            self.s = {}
            self.lock()
            self.freeze()
            self.tech()
            if wait == "WAIT_AUDIO":
                self.send(wait, **dict(self.opus("PASS"), display_ref="proof"))
            else:
                self.send(wait, **self.opus())
            self.change("PRECISION", "precision", "fix")
            self.assertEqual(self.s["remaining_returns"], 0)
            self.freeze(2)
            self.reject("DIRECTION_OK", **self.human())

    def test_simultaneous_writers(self):
        from concurrent.futures import ThreadPoolExecutor
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "journal"
            first = event(
                {}, "PREPARED", **initial(grant_reservation_ref=None, release_ref="test", **pinned(tmp))
            )
            with patch("run_state.release_enabled", return_value=True):
                state = append_v6(path, first)

            def attempt(i):
                try:
                    ev = event(state, "BLOCKED", reason="stop" + str(i))
                    return append_v6(path, dict(ev, event_id=str(i)))["seq"]
                except ValueError:
                    return 0

            with ThreadPoolExecutor(2) as pool:
                self.assertEqual(sorted(pool.map(attempt, [1, 2])), [0, 2])
            self.assertEqual(verify(json.loads(path.read_text()))["seq"], 2)
