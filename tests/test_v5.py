"""Mock coordinator evidence only. No real Orca or CapCut operations."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/film-flow"
sys.path.insert(0, str(SKILL / "scripts"))
import run_state as rs


def start(route="edit", **kw):
    data = dict(run_id="r", owner_ref="owner", workspace="w", workflow_version="v5-experiment",
                parent_run_id=None, experiment_arm="2", profile="Premium", scope=route,
                required_checks=["local", "technical", "creative"], sensory_plan={},
                deliverables={"movie": ["decode"]},
                permissions_ref={"approval": "a", "target": "w", "explicit": True},
                budgets={"technical_retry": 1, "render": 3})
    return dict(data, **kw)


class Replay(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "record.json"
        self.seq = 0

    def send(self, action, **data):
        result = rs.append(self.path, self.seq, "owner", action, data, ["proof"])
        self.seq = result["seq"]
        return result

    def candidate(self, **kw):
        self.send("start", **start(**kw))
        for stage in "ANALYZING PLANNING ROUGH_CUT LOCK_PENDING".split():
            self.send("advance", stage=stage)
        self.send("lock", lock_id="l", mapping_ref="map", rough_render_hash="f"*64,
                  locked_fields=["crop"], proposed_by="editor", reason="initial", impact_ranges=[])
        self.send("advance", stage="FINE_EDIT")
        self.send("freeze", candidate_id="c", lock_id="l", render_hash="a"*64,
                  timeline_hash="b"*64, media_manifest_hash="c"*64, preset_version="p",
                  changed_ranges=[], changed_tracks=[])
        self.send("advance", stage="REVIEWING")

    def test_replay(self):
        self.candidate()
        self.send("repair", bundle_ref="fix", precision=True, result="FAIL")
        self.send("interrupt", reason="timeout", request_id="q")
        with self.assertRaises(ValueError):
            self.send("retry", request_id="wrong")
        self.send("retry", request_id="q")
        s = self.send("retry_succeeded", request_id="q")
        self.assertEqual((s["stage"], s["remaining"]), ("REPAIRING", {
            "precision_return": 0, "auto_repair": 1, "technical_retry": 0, "render": 3}))
        with self.assertRaises(ValueError):
            self.send("extend", counter="precision_return", amount=1)
        record = json.loads(self.path.read_text())
        del record["events"][2:4]
        with self.assertRaises(ValueError):
            rs.verify(record)

    def test_lease(self):
        self.send("start", **start())
        lease = dict(lease_id="1", holder_task_id="t", holder_dispatch_id="d", scope=["library"])
        self.send("grant", **lease)
        with self.assertRaises(ValueError):
            self.send("grant", **lease)
        with self.assertRaises(ValueError):
            self.send("release", lease_id="1", release_evidence={"process": "done"})
        with self.assertRaises(ValueError):
            self.send("release", lease_id="1", release_evidence=dict.fromkeys(
                ("process", "autosave", "dispatch"), "running"))
        self.send("release", lease_id="1", release_evidence={
            k: {"settled": True, "evidence_ref": "proof"} for k in ("process","autosave","dispatch")})
        self.send("grant", **dict(lease, lease_id="2"))
        with self.assertRaises(ValueError):
            rs.append(self.path, 1, "owner", "block", {}, ["x"])

    def test_review_only(self):
        self.send("start", **start("review"))
        self.send("advance", stage="REVIEWING")
        with self.assertRaises(ValueError):
            self.send("repair", bundle_ref="x", precision=False, result="FAIL")
        self.assertEqual(self.send("report", result="FAIL")["stage"], "REPORTED")

    def test_bad_identity(self):
        with self.assertRaises(ValueError):
            self.send("start", **start(permissions_ref={}))
        self.assertFalse(self.path.exists())
        self.send("start", **start())
        with self.assertRaises(ValueError):
            self.send("advance", stage="ACCEPTED")
        doc = json.loads(self.path.read_text())
        doc["summary"]["stage"] = "ACCEPTED"
        with self.assertRaises(ValueError):
            rs.verify(doc)

    def check(self, name, **kw):
        data = dict(candidate_id="c", lock_id="l", render_hash="a"*64,
                    criterion=name, reviewer_session_ref="reviewer", coverage="full",
                    evidence_type="measured", result="PASS", evidence_ref="x", findings=[])
        return self.send("check", **dict(data, **kw))

    def test_sensory_and_resume(self):
        checks = ["local", "technical", "creative", "listening"]
        with self.assertRaises(ValueError):
            self.send("start", **start(required_checks=checks))
        self.candidate(required_checks=checks, sensory_plan={"listening":dict(
            assignee="reviewer", type="directly_heard", content_proof="clip", defect_proof="time")})
        self.check("local")
        self.check("technical")
        with self.assertRaises(ValueError):
            self.check("listening")
        self.check("listening", result="BLOCKED")
        with self.assertRaises(ValueError):
            self.send("technical_approval")
        self.send("block", reason="audio")
        self.send("resume_requested", resolved=True, files_verified=True, workspace="w")
        self.check("listening", evidence_type="directly_heard")
        self.send("technical_approval")
        for origin in ["fork", "unavailable", "resume", "follow_up", "new"]:
            with self.assertRaises(ValueError):
                self.check("creative", session_origin=origin, parent_session_ref="planner")
        self.check("creative", session_origin="new", parent_session_ref=None,
                   planner_session="planner", neutral_packet=True, provider_evidence="p",
                   evidence_type="directly_seen")
        self.send("pass")
        self.send("advance", stage="PACKAGE_READY")
        self.send("advance", stage="DELIVERY_QA")
        item = dict(artifact_id="movie", candidate_id="c", relative_path="file", digest="d"*64,
                    rights_status="PASS", required_checks=["decode"], results={"decode":"PASS"},
                    acceptance="PASS", transfer_receipt_ref=None)
        for invalid in [dict(item, acceptance="FAIL"), dict(item, relative_path="../file"),
                        dict(item, transfer_receipt_ref="prior")]:
            with self.assertRaises(ValueError):
                self.send("accept", candidate_id="c", artifacts=[invalid], output_match="PASS")
        self.assertEqual(self.send("accept", candidate_id="c", artifacts=[item],
                                  output_match="PASS")["stage"], "ACCEPTED")
        with self.assertRaises(ValueError):
            self.send("delivered", receipt="x", approval_ref="missing")

    def test_repack_fallback(self):
        self.send("start", **start("repack", parent_run_id="p"))
        old = dict(candidate_id="old", lock_id="l", render_hash="d"*64, parent_candidate_id=None,
                   timeline_hash="b"*64, media_manifest_hash="c"*64, preset_version="p",
                   changed_ranges=[], changed_tracks=[])
        cmp = dict(comparison_id="cmp", reference_candidate_id="old", reference_hash="d"*64,
                   subject_ref="new", method="decoded", tolerance=0, scope="all", result="PASS",
                   evidence_ref="x")
        result = self.send("repack", comparison=cmp, baseline=old, local_layers="FAIL",
                           capcut_layers="PASS", restored=dict(old, candidate_id="new",
                           parent_candidate_id="old", render_hash="a"*64))
        self.assertEqual(result["stage"], "CANDIDATE_READY")
        self.send("advance", stage="REVIEWING")
        with self.assertRaises(ValueError):
            self.check("local", candidate_id="old", render_hash="d"*64)
        self.check("local", candidate_id="new")

    def test_missing_deliverable(self):
        with self.assertRaises(ValueError):
            self.send("start", **start(deliverables={}))

    def test_patch_and_budget(self):
        self.candidate()
        self.send("user_request", approval_ref="user", bundle_ref="b", structure=False)
        state = self.send("grant", lease_id="writer", holder_task_id="t",
                          holder_dispatch_id="d", scope=["timeline"])
        self.assertEqual(state["remaining"]["auto_repair"], 2)
        patch = dict(lease_id="writer", lock_id="l", revision="b"*64, tracks=["video"],
                     range=[10, 20], patch_id="p")
        self.send("patch", **patch)
        for change in [{}, dict(revision="old", patch_id="q"), dict(range=[19, 25], patch_id="q")]:
            with self.assertRaises(ValueError):
                self.send("patch", **dict(patch, **change))
        self.send("patch", **dict(patch, range=[20, 30], patch_id="q"))
        for n in range(3):
            self.send("render", render_id=str(n))
        with self.assertRaises(ValueError):
            self.send("render", render_id="3")
        self.send("extend", counter="render", amount=1, approval_ref="extra")
        with self.assertRaises(ValueError):
            self.send("extend", counter="render", amount=1, approval_ref="extra")
        self.assertEqual(self.send("render", render_id="3")["remaining"]["render"], 0)

    def test_fixture_binding(self):
        auth = dict(approval="a", explicit=True, target="clips", workspace="w")
        for change in [dict(target="other"), dict(workspace="other")]:
            with self.assertRaises(ValueError):
                self.send("start", **start(fixture_ref="clips", permissions_ref=dict(auth, **change)))
        self.send("start", **start(fixture_ref="clips", permissions_ref=auth))

    def test_probe_exclusion(self):
        self.candidate()
        with self.assertRaises(ValueError):
            self.check("local", subject="probe")
        with self.assertRaises(ValueError):
            self.check("local", findings=[dict(subject="probe", severity="P2")])
        self.check("local", subject="candidate")
