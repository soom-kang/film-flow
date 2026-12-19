"""Pure replay of coordinator-vetted evidence. No worker execution or media access.

Action is a target stage, reserve, status or resume. References are verified by
the owner before recording. Replay never reads mutable external evidence.
"""

import hashlib
import json
import re
from copy import deepcopy
from math import gcd

from capabilities_v6 import playback_eligible


def digest(value):
    raw = json.dumps(value, allow_nan=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def require(ok, reason="invalid v6 evidence"):
    if not ok:
        raise ValueError(reason)


def ref(value):
    return isinstance(value, str) and value.strip().lower() not in ("", "unknown", "unavailable")


def refs(d, names):
    require(all(ref(d.get(k)) for k in names.split()), "missing reference: " + names)


def hashes(d, names):
    for k in names.split():
        require(isinstance(d.get(k), str) and re.fullmatch("[0-9a-f]{64}", d[k]), "invalid " + k)


def matches(d, expected, names):
    for k in names.split():
        require(k in d and type(d[k]) is type(expected[k]) and d[k] == expected[k], "stale " + k)


def passed(d, names):
    require(all(d.get(k) == "PASS" for k in names.split()), "required PASS: " + names)


def unique(s, key, value):
    require(ref(value) and value not in s[key], "duplicate or invalid " + key)
    s[key].append(value)


def validate_outputs(keys):
    require("movie" in keys and set(keys) <= {"movie", "srt", "mac", "project"}, "invalid deliverables")


def initialize(e, d):
    require(
        e["action"] == "PREPARED"
        and d["run_id"] == e["run_id"]
        and d["owner_session"] == e["actor"]
        and type(d["version"]) is int
        and d["version"] == 6
    )
    refs(d, "workspace scope_ref budget_ref")
    hashes(d, "policy_sha256 snapshot_sha256 brief_sha256")
    passed(d, "permissions preflight")
    refs(d, "grant_reservation_ref target" if d["grant_reservation_ref"] is not None else "release_ref")
    require(d["mode"] in ("balanced", "quality-first") and type(d["terra_enabled"]) is bool)
    require(d["mode"] == "balanced" or d["terra_enabled"])
    retry = d.get("b_retry", 0)
    require(type(retry) is int and retry in (0, 1))
    if retry:
        require(d["mode"] == "quality-first")
        refs(d, "retry_approval_ref")
    items = d["deliverables"]
    require(
        isinstance(items, list) and items and all(ref(x) for x in items) and len(set(items)) == len(items)
    )
    validate_outputs(items)
    return dict(
        run=d,
        stage="PREPARED",
        events={},
        remaining={"return": 1, "repair": 1, "b_retry": retry},
        writer=None,
        completed=None,
        requests={},
        receipts=[],
        tasks=[],
        dispatches=[],
        sessions=[e["actor"]],
        reviews=[],
        candidates=[],
        locks=[],
        approvals=[d["retry_approval_ref"]] if retry else [],
        pending_precision=False,
        revision=0,
        pair_revision=0,
        pair=None,
        candidate=None,
        lock=None,
        decision=None,
        exception_ref=None,
        prior=None,
        counter=None,
    )


def reserve(s, d, c):
    stage = s["stage"]
    require(not s["writer"] and not s["completed"], "writer busy or work already complete")
    refs(d, "request_id writer_session task_id dispatch_id role")
    require(d["role"] == c["writers"].get(stage) and d["request_id"] not in s["requests"])
    passed(d, "budget")
    unique(s, "tasks", d["task_id"])
    unique(s, "dispatches", d["dispatch_id"])
    require(d["writer_session"] not in (s["run"]["owner_session"], s["plan"]["planner_session"]))
    if d["writer_session"] not in s["sessions"]:
        s["sessions"].append(d["writer_session"])
    counter = s["counter"]
    if stage == "PAIR_RENDERING":
        pair = s["pair"]
        arm = d["arm"]
        item = pair["arms"][arm]
        if arm == "B":
            a = pair["arms"]["A"]
            require(a["status"] == "verified" and a["render_sha256"] == d["a_sha256"])
        if item["status"] == "failed":
            if arm == "B" and item["cause"] == "technical" and s["remaining"]["b_retry"]:
                counter = "b_retry"
            else:
                unique(s, "approvals", d["retry_approval_ref"])
                require(d["approved_attempt"] == item["attempt"] + 1)
        else:
            require(item["status"] == "pending")
        item.update(attempt=item["attempt"] + 1, status="running", request_id=d["request_id"])
    if counter:
        require(s["remaining"][counter] > 0, "budget exhausted")
    s["writer"] = d["request_id"]
    s["requests"][s["writer"]] = dict(d, status="reserved", counter=counter, debited=False, stage=stage)


def status(s, d):
    require(s["writer"] and s["writer"] == d["request_id"])
    w = s["requests"][s["writer"]]
    outcome = d["status"]
    require(outcome in ("live", "unknown", "verified", "failed"))
    if outcome != "unknown" and not w["debited"] and w["counter"]:
        s["remaining"][w["counter"]] -= 1
        w["debited"] = True
    w["status"] = outcome
    if outcome in ("live", "unknown"):
        refs(d, "checked_at")
        w["checked_at"] = d["checked_at"]
        return
    require(d["released"] is True and d["settled"] is True)
    unique(s, "receipts", d["receipt_ref"])
    w["receipt_ref"] = d["receipt_ref"]
    s["writer"] = None
    if outcome == "failed":
        refs(d, "cause")
        require(d["quarantined"] is True)
    if w["stage"] == "PAIR_RENDERING":
        arm = w["arm"]
        item = s["pair"]["arms"][arm]
        if outcome == "verified":
            passed(d, "qc")
            hashes(d, "render_sha256")
            require(d["edl_sha256"] == s["pair"]["edls"][arm])
            require(type(d["duration_frames"]) is int and d["duration_frames"] > 0)
            for k in ("edl_sha256", "render_sha256", "duration_frames", "qc"):
                item[k] = d[k]
        else:
            item["cause"] = d["cause"]
        item.update(status=outcome, receipt_ref=d["receipt_ref"])
    elif outcome == "verified":
        if w["stage"] == "EDITING":
            hashes(d, "timeline_digest")
            w["timeline_digest"] = d["timeline_digest"]
        else:
            require(d["unchanged_mapping"] is True)
        s["completed"] = w
    elif s["stage"] not in ("BLOCKED", "CANCEL_PENDING"):
        s.update(resume=w["stage"], stage="BLOCKED", reason=d["cause"])


def plan(s, d):
    hashes(
        d,
        "plan_digest source_sha256 motion_digest boundary_digest criteria_digest protection_digest cues_digest",
    )
    passed(d, "analysis scan samples")
    unique(s, "sessions", d["planner_session"])
    require(type(d["visual_required"]) is bool)
    if s["run"]["mode"] == "quality-first":
        passed(d, "secondary")
        require(d["visual_required"])
    if d["visual_required"]:
        require(s["run"]["terra_enabled"])
        unique(s, "sessions", d["visual_session"])
    s["plan"] = d


def start_pair(s, d):
    refs(d, "scene_id")
    hashes(d, "constraints_sha256")
    hashes(d["edls"], "A B")
    require(d["edls"]["A"] != d["edls"]["B"])
    a, b = d["context_range"]
    x, y = d["core_range"]
    n, m = d["timebase"]
    require(
        all(type(i) is int for i in (a, b, x, y, n, m))
        and 0 <= a <= x < y <= b
        and n > 0
        and m > 0
        and gcd(n, m) == 1
    )
    s["pair_revision"] += 1
    s["pair"] = dict(
        d,
        revision=s["pair_revision"],
        run_id=s["run"]["run_id"],
        source_sha256=s["plan"]["source_sha256"],
        criteria_digest=s["plan"]["criteria_digest"],
        arms={k: dict(attempt=0, status="pending") for k in "AB"},
    )
    s.update(decision=None, exception_ref=None)


def compare(s, stage, target, d):
    pair = s["pair"]
    if target == "PAIR_VERIFIED":
        passed(d, "status")
        hashes(d, "digest pair_digest x_sha256 y_sha256")
        refs(d, "private_mapping_ref")
        require(d["x_sha256"] != d["y_sha256"] and type(d["audio_applicable"]) is bool)
        require(d["inputs_digest"] == digest(pair))
        for arm in "AB":
            require(pair["arms"][arm]["status"] == "verified")
        s["verified"] = d
    elif target == "WAIT_HUMAN":
        require(d["selector"] in ("NOT_RUN", "BLOCKED", "FAIL"))
    elif target == "OBSERVED":
        matches(d, s["verified"], "pair_digest x_sha256 y_sha256")
        refs(d, "observer_ref")
        if stage == "WAIT_HUMAN":
            require(d["consent"] is True)
        else:
            refs(d, "capability_ref")
            require(d["parent"] is None and d["neutral"] is True)
            unique(s, "sessions", d["observer_ref"])
            unique(s, "tasks", d["task_id"])
            unique(s, "dispatches", d["dispatch_id"])
        for label in "XY":
            passed(d[label], "playback")
            refs(d[label], "observations_ref")
            if s["verified"]["audio_applicable"]:
                passed(d[label], "audio")
        s["observed"] = d
    else:
        matches(d, s["verified"], "pair_digest")
        matches(d, pair, "run_id criteria_digest")
        passed(d, "status")
        hashes(d, "digest")
        refs(d, "reason")
        require(d["observations_digest"] == digest(s["observed"]))
        require(d["selected_edl_sha256"] == pair["edls"][d["candidate"]])
        s["decision"] = d


SUBJECT = "candidate_id render_sha256 file_set_digest"


def picture_lock(s, d):
    matches(d, s["plan"], "plan_digest motion_digest boundary_digest")
    matches(d, s["completed"], "timeline_digest")
    matches(d, s["plan"], "protection_digest cues_digest")
    hashes(d, "render_plan_digest")
    check = d["check"]
    passed(check, "status")
    hashes(check, "digest")
    matches(check, d, "lock_id")
    require(check["verifier"] == s["completed"]["writer_session"])
    unique(s, "locks", d["lock_id"])
    if s["decision"]:
        passed(d, "applied")
        require(d["applied_edl_digest"] == s["decision"]["selected_edl_sha256"])
        require(d["decision_digest"] == s["decision"]["digest"])
    elif s["exception_ref"]:
        passed(d, "applied")
        matches(d, s, "exception_ref")
        require(d["applied_edl_digest"] == s["single_edl_sha256"])
    s.update(lock=d, completed=None)


def freeze(s, stage, d):
    require(stage == "LOCKED" or s["completed"])
    require(not s["pending_precision"] or stage == "PRECISION")
    s["pending_precision"] = False
    matches(d, s["lock"], "lock_id timeline_digest")
    hashes(d, "render_sha256 source_frame_map")
    passed(d, "mapping")
    require(type(d["duration_ms"]) is int and d["duration_ms"] > 0)
    require(d["review_refs"] == [] and d["open_checks"] == [])
    unique(s, "candidates", d["candidate_id"])
    require(type(d["revision"]) is int and d["revision"] == s["revision"] + 1)
    files = d["outputs"]
    require(set(files) == set(s["run"]["deliverables"]) and d["file_set_digest"] == digest(files))
    for value in files.values():
        hashes({"file": value}, "file")
    validate_outputs(files)
    require(files["movie"] == d["render_sha256"])
    if s["candidate"]:
        matches(d, s["candidate"], "source_frame_map duration_ms")
        require(d["file_set_digest"] != s["candidate"]["file_set_digest"])
    s.update(
        candidate=deepcopy(d),
        revision=d["revision"],
        completed=None,
        counter=None,
        technical=None,
        direction=None,
    )


def review(s, stage, target, d):
    candidate = s["candidate"]
    matches(d, candidate, SUBJECT)
    unique(s, "reviews", d["review_ref"])
    candidate["review_refs"].append(d["review_ref"])
    if target == "TECH_OK":
        check = d["check"]
        matches(check, candidate, SUBJECT + " lock_id")
        unique(s, "sessions", check["verifier"])
        passed(check, "status")
        hashes(check, "digest")
        hashes(d, "audio_digest")
        require(type(d["audio_required"]) is bool)
        passed(d, "technical protection")
        matches(d, s["lock"], "render_plan_digest")
        require(
            "subtitle_sha256" in d and d["subtitle_sha256"] == candidate["outputs"].get("srt"),
            "subtitle identity",
        )
        candidate["subtitle_sha256"] = d["subtitle_sha256"]
        if s["plan"]["visual_required"]:
            passed(d, "visual")
            unique(s, "sessions", d["visual_session"])
        s["technical"] = d
        candidate["rendered_check_digest"] = check["digest"]
        return
    audio = s["technical"]["audio_required"]
    if stage == "TECH_OK":
        unique(s, "sessions", d["reviewer_session"])
        require(d["parent"] is None and d["neutral"] is True)
        passed(d, "sample")
        refs(d, "capability_ref")
        s["opus"] = d
        if target == "WAIT_PLAYBACK":
            require(d["playback"] in ("NOT_RUN", "BLOCKED"))
            return
        refs(d, "display_ref")
        display = d["display"]
        matches(display, candidate, "duration_ms")
        matches(display, s["run"], "run_id")
        matches(display, d, "capability_ref")
        require(display["observer_ref"] == d["reviewer_session"])
        require(
            playback_eligible(
                d["capability"],
                d["environment"],
                display,
                candidate["render_sha256"],
                audio and target != "WAIT_AUDIO",
            )
        )
        if target == "WAIT_AUDIO":
            passed(d, "playback")
            require(audio and d["audio"] in ("NOT_RUN", "BLOCKED"))
            return
    else:
        require(d["consent"] is True)
        refs(d, "observer_ref local_ref")
        passed(d, "result")
    require(
        type(d["speed"]) is int
        and d["speed"] == 1
        and d["full"] is True
        and isinstance(d["observations"], list)
        and d["observations"]
    )
    passed(d, "playback")
    if audio:
        passed(d, "audio sync")
    s["direction"] = d


def correction(s, stage, target, d):
    if stage == "LOCKED":
        s["counter"] = "return" if s["pending_precision"] else None
        return
    matches(d, s["candidate"], SUBJECT)
    refs(d, "approval_ref")
    passed(d, "budget")
    require(d["impact"] == "unchanged" and d["result"] == "FAIL")
    repair = target == "REPAIRING"
    require(d["defect"] == ("srt_overlap" if repair else "precision"))
    counter = "repair" if repair else "return"
    require(s["remaining"][counter] > 0, "budget exhausted")
    s["counter"] = counter
    s["prior"] = s["candidate"] if repair and stage == "DIRECTION_OK" else None


def rework(s, target, d):
    refs(d, "approval_ref")
    passed(d, "budget")
    require(d["change"] in ("structure", "selection", "unknown"))
    require(type(d["precision_required"]) is bool)
    s["pending_precision"] = s["pending_precision"] or d["precision_required"]
    if s["pending_precision"]:
        require(s["remaining"]["return"] > 0)
    s["counter"] = None
    if target == "PAIR_RENDERING":
        require(s["run"]["mode"] == "quality-first")
        unique(s, "approvals", d["recompare_ref"])
        passed(d, "render_budget")
        start_pair(s, d)
    else:
        require(d["change"] == "structure")
        if s["decision"] or s["exception_ref"]:
            passed(d, "selection_preserved")
            require(d["selection_digest"] == digest(s["decision"] or s["exception_ref"]))
    hashes(d, "plan_digest motion_digest boundary_digest")
    for k in ("plan_digest", "motion_digest", "boundary_digest"):
        s["plan"][k] = d[k]
    s.update(candidate=None, lock=None, completed=None, prior=None, technical=None, direction=None)


def transition(s, target, d, c):
    stage = s["stage"]
    require(stage not in c["terminal"], "terminal run")
    if target == "status":
        return status(s, d)
    if target == "reserve":
        return reserve(s, d, c)
    if target == "CANCEL_PENDING":
        require(stage != target)
        refs(d, "approval_ref")
    elif target == "BLOCKED":
        require(stage not in ("BLOCKED", "CANCEL_PENDING"))
        refs(d, "reason")
        s.update(reason=d["reason"], resume=stage)
    else:
        require(not s["writer"], "unsettled writer")
        if stage in c["relock"] and target in ("EDITING", "PAIR_RENDERING"):
            rework(s, target, d)
        else:
            require(target in c["transitions"][stage], "illegal transition")
            if stage == "BLOCKED":
                passed(d, "permissions snapshot receipts resolved")
                matches(d, s["run"], "workspace snapshot_sha256 policy_sha256")
                if target == "resume":
                    require(s["reason"] != "both_failed")
                    s["stage"] = s["resume"]
                    return
                require(s["reason"] == "both_failed" and s["resume"] == "OBSERVED")
                unique(s, "approvals", d["replan_ref"])
                passed(d, "render_budget")
                s.update(pair=None, decision=None)
            if target == "PLANNED":
                plan(s, d)
            elif target == "CANCELLED":
                if stage == "WAIT_SCOPE":
                    require(d["consent"] is False)
                else:
                    require(d["stopped"] is True)
            elif stage == "PLANNED":
                require((target == "EDITING") == (s["run"]["mode"] == "balanced"))
                if target == "PAIR_RENDERING":
                    start_pair(s, d)
                elif target == "WAIT_SCOPE":
                    refs(d, "reason")
            elif stage == "WAIT_SCOPE":
                refs(d, "exception_ref")
                hashes(d, "single_edl_sha256")
                require(d["consent"] is True)
                s.update(
                    exception_ref=d["exception_ref"],
                    single_edl_sha256=d["single_edl_sha256"],
                    comparison="NOT_RUN",
                )
            elif target in ("PAIR_VERIFIED", "WAIT_HUMAN", "OBSERVED", "SELECTED"):
                compare(s, stage, target, d)
            elif target == "LOCKED":
                picture_lock(s, d)
            elif target in ("PRECISION", "REPAIRING"):
                correction(s, stage, target, d)
            elif target == "FROZEN":
                freeze(s, stage, d)
            elif target in ("TECH_OK", "WAIT_PLAYBACK", "WAIT_AUDIO", "DIRECTION_OK"):
                review(s, stage, target, d)
            elif target == "ACCEPTED":
                matches(d, s["candidate"], SUBJECT)
                refs(d, "signature")
                if stage == "TECH_OK":
                    require(s["prior"])
                    matches(d["prior"], s["prior"], SUBJECT)
                    refs(d, "evidence_ref")
                    passed(d, "picture sound meaning change_scope")
            elif target == "DELIVERED":
                matches(d, s["candidate"], SUBJECT)
                matches(d, s["candidate"], "lock_id rendered_check_digest outputs")
                hashes(d, "manifest_digest")
                passed(d, "manifest identity")
                require(set(d["results"]) == set(s["run"]["deliverables"]))
                require(all(v == "PASS" for v in d["results"].values()))
    s["stage"] = target


def advance_v6(state: dict, event: dict, contract: dict) -> dict:
    """Apply one validated command to a copy, or return the same state on retry."""
    try:
        e = deepcopy(event)
        require(contract["version"] == e["version"] == 6 and type(e["version"]) is int)
        refs(e, "event_id run_id actor action")
        require(
            isinstance(e["data"], dict)
            and isinstance(e["basis_refs"], list)
            and e["basis_refs"]
            and all(ref(v) for v in e["basis_refs"])
        )
        h = digest(e)
        if state:
            require(state["run"]["run_id"] == e["run_id"] and state["run"]["owner_session"] == e["actor"])
            if e["event_id"] in state["events"]:
                require(state["events"][e["event_id"]] == h, "event conflict")
                return state
        require(type(e["seq"]) is int and e["seq"] == state.get("seq", 0), "stale sequence")
        if state:
            s = deepcopy(state)
            transition(s, e["action"], e["data"], contract)
        else:
            s = initialize(e, e["data"])
        s["events"][e["event_id"]] = h
        s.update(
            seq=e["seq"] + 1,
            digest=digest([state.get("digest"), h]),
            remaining_returns=s["remaining"]["return"],
            remaining_repairs=s["remaining"]["repair"],
        )
        return s
    except (KeyError, TypeError, AttributeError, IndexError) as exc:
        raise ValueError("invalid v6 record") from exc
