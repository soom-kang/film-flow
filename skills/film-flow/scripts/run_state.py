"""Coordinator-only, local experiment journal. Never dispatch or transfer files."""
import argparse
import fcntl
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

from v6_state import advance_v6


def _unique_keys(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate key")
    return result


def load_json(path):
    value = json.loads(path.read_text(), object_pairs_hook=_unique_keys)
    digest(value)  # Reject non-finite numbers, including overflowing exponents.
    return value


CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text())
FLOW = CONTRACT["stages"]
TERMINAL = {"FAILED", "CANCELLED", "REPORTED", "DELIVERED"}


def require(condition, message="unauthorized transition"):
    if not condition:
        raise ValueError(message)


def digest(value):
    raw = json.dumps(value, allow_nan=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def fields(kind, data):
    missing = set(CONTRACT["records"][kind]) - data.keys()
    require(not missing, f"missing {kind} fields: {sorted(missing)}")


def initialize(d, actor):
    fields("run", dict(d, stage=None, blockers=[]))
    auth = d["permissions_ref"]
    require(d["workflow_version"] == "v5-experiment" and d["owner_ref"] == actor)
    require(d["run_id"] and d["workspace"] and d["experiment_arm"])
    target = d.get("fixture_ref", d["workspace"])
    require(isinstance(target, str) and target.strip(), "missing target")
    if "fixture_ref" in d:
        require(auth.get("workspace") == d["workspace"], "fixture workspace mismatch")
    require(auth.get("explicit") is True and auth.get("approval")
            and auth.get("target") == target, "v5 not authorized")
    require(d["profile"] in ("Fast", "Quality", "Premium"))
    require(d["scope"] in ("review", "edit", "revision", "repack"))
    if d["scope"] in ("revision", "repack"):
        require(d["parent_run_id"] and d["parent_run_id"] != d["run_id"])
    require(d["required_checks"] and all(d["required_checks"]))
    if d["scope"] != "review":
        require(d.get("deliverables") and all(d["deliverables"].values()), "missing delivery checks")
        require({"local", "technical"}.issubset(d["required_checks"]))
        if d["scope"] == "edit":
            require("creative" in d["required_checks"])
    require(set(d["sensory_plan"]).issubset(d["required_checks"]))
    for name in d["required_checks"]:
        if name not in ("local", "technical", "creative"):
            require(name in d["sensory_plan"], "assign each additional sensory check")
    limits = {"auto_repair": 2 if d["profile"] == "Premium" else 1,
              "precision_return": 1, "technical_retry": 0, "render": 0}
    for name, number in d["budgets"].items():
        require(name in limits and type(number) is int and number >= 0)
        if name in ("auto_repair", "precision_return"):
            require(number <= limits[name])
        limits[name] = number
    return dict(run=d, stage="PREFLIGHT", remaining=limits, lease=None, lock=None,
                candidate=None, checks={}, patches=[], bundles=[], receipts=[],
                seen_ids=[], blockers=[], retry=None, resume=None)


def unique(s, value):
    require(value and value not in s["seen_ids"], "duplicate ID")
    s["seen_ids"].append(value)


def apply_event(s, e):
    action, d, actor = e["action"], e["data"], e["actor"]
    require(actor and e["basis_refs"] and all(e["basis_refs"]), "missing evidence")
    if not s:
        require(action == "start")
        return initialize(d, actor)
    run, stage = s["run"], s["stage"]
    require(actor == run["owner_ref"] and stage not in TERMINAL)
    if run["scope"] == "review":
        require(action in ("advance", "report", "block", "interrupt", "resume_requested",
                           "cancel", "fail"))
    if stage == "ACCEPTED":
        require(action == "delivered")
    scope = run["scope"]
    budget = s["remaining"]

    def move(target):
        require(not s["lease"], "unreleased writer")
        s["stage"] = target

    def debit(counter):
        require(budget[counter] > 0, "exhausted " + counter)
        budget[counter] -= 1

    if action == "release":
        require(s["lease"] and s["lease"]["lease_id"] == d["lease_id"])
        evidence = d["release_evidence"]
        require(all(isinstance(evidence.get(k), dict) and evidence[k].get("settled") is True
                    and evidence[k].get("evidence_ref") not in (None, "", "unknown", "unavailable")
                    for k in ("process", "autosave", "dispatch")))
        s["lease"] = None
    elif action in ("cancel", "fail"):
        s["stage"] = "CANCELLED" if action == "cancel" else "FAILED"
    elif action == "extend":
        counter = d.get("counter", "auto_repair")
        require(scope != "review" and d.get("approval_ref") and counter != "precision_return")
        require(type(d["amount"]) is int and d["amount"] > 0)
        unique(s, "approval:" + d["approval_ref"])
        budget[counter] += d["amount"]
    elif action in ("block", "interrupt"):
        require(stage not in ("INTERRUPTED", "BLOCKED", "ACCEPTED"))
        s["resume"] = stage
        s["blockers"] = [d["reason"]]
        s["request"] = d.get("request_id")
        s["stage"] = "BLOCKED" if action == "block" else "INTERRUPTED"
    elif stage in ("BLOCKED", "INTERRUPTED"):
        if action == "retry":
            require(stage == "INTERRUPTED" and s["blockers"][0] in ("timeout", "uncertain"))
            require(scope != "review" and not s["retry"] and d["request_id"]
                    and d["request_id"] == s["request"])
            debit("technical_retry")
            s["retry"] = d["request_id"]
        else:
            if action == "retry_succeeded":
                require(s["retry"] and s["retry"] == d["request_id"])
            else:
                require(action == "resume_requested" and d["resolved"] is True
                        and d["files_verified"] is True and d["workspace"] == run["workspace"])
            s["stage"], s["resume"], s["retry"], s["blockers"] = s["resume"], None, None, []
            s["checks"] = {k: v for k, v in s["checks"].items() if v not in ("NOT_RUN", "BLOCKED")}
    elif action == "advance":
        target = d["stage"]
        allowed = {"PREFLIGHT": {"edit": "ANALYZING", "review": "REVIEWING"}.get(scope),
                   "ANALYZING": "PLANNING", "PLANNING": "ROUGH_CUT", "ROUGH_CUT": "LOCK_PENDING",
                   "LOCKED": "FINE_EDIT", "CANDIDATE_READY": "REVIEWING",
                   "REVIEW_PASSED": "PACKAGE_READY", "PACKAGE_READY": "DELIVERY_QA"}
        require(target and allowed.get(stage) == target and target in FLOW)
        move(target)
    elif action == "report":
        require(scope == "review" and stage == "REVIEWING"
                and d["result"] in ("PASS", "FAIL", "BLOCKED"))
        move("REPORTED")
    elif action == "grant":
        require(scope != "review" and stage in ("PREFLIGHT", "ROUGH_CUT", "FINE_EDIT",
                                               "REVIEW_PASSED", "PACKAGE_READY"))
        require(not s["lease"] and d["holder_task_id"] and d["holder_dispatch_id"] and d["scope"])
        unique(s, d["lease_id"])
        s["lease"] = d
    elif action == "render":
        require(scope != "review" and stage in ("ROUGH_CUT", "FINE_EDIT", "REVIEW_PASSED",
                                               "PACKAGE_READY", "DELIVERY_QA", "PREFLIGHT"))
        unique(s, d["render_id"])
        debit("render")
    elif action == "lock":
        require(stage == "LOCK_PENDING" and d["proposed_by"] != actor)
        require(d["mapping_ref"] and d["locked_fields"] and d["rough_render_hash"])
        unique(s, d["lock_id"])
        s["lock"] = d["lock_id"]
        s["patches"] = []
        move("LOCKED")
    elif action == "patch":
        require(stage == "FINE_EDIT" and s["lease"] and d["lease_id"] == s["lease"]["lease_id"])
        require(d["lock_id"] == s["lock"] and d["revision"] == s["revision"])
        unique(s, d["patch_id"])
        a, b = d["range"]
        require(type(a) is int and type(b) is int and 0 <= a < b and d["tracks"])
        for prev in s["patches"]:
            x, y = prev["range"]
            require(b <= x or y <= a or set(prev["tracks"]).isdisjoint(d["tracks"]),
                    "overlap: consolidate patches before merge")
        s["patches"].append(d)
    elif action == "freeze":
        require(stage == "FINE_EDIT" and d["lock_id"] == s["lock"])
        unique(s, d["candidate_id"])
        s["candidate"] = dict(d, parent_candidate_id=(s["candidate"] or {}).get("candidate_id"))
        fields("candidate", s["candidate"])
        for name in ("timeline_hash", "render_hash", "media_manifest_hash"):
            require(len(d[name]) == 64 and all(c in "0123456789abcdef" for c in d[name]))
        s["checks"], s["patches"] = {}, []
        move("CANDIDATE_READY")
    elif action == "user_request":
        require((scope == "revision" and stage == "PREFLIGHT") or
                (scope in ("edit", "revision") and stage in ("REVIEWING", "REVIEW_PASSED")))
        require(d["approval_ref"] and type(d["structure"]) is bool)
        if stage == "PREFLIGHT":
            fields("candidate", d["baseline"])
            unique(s, d["baseline"]["candidate_id"])
            s["candidate"] = d["baseline"]
            s["lock"] = s["candidate"]["lock_id"]
        unique(s, d["bundle_ref"])
        move("LOCK_PENDING" if d["structure"] else "FINE_EDIT")
    elif action == "repair":
        require(scope != "review" and stage in ("REVIEWING", "DELIVERY_QA"))
        require(d["result"] == "FAIL" and type(d["precision"]) is bool)
        unique(s, d["bundle_ref"])
        debit("auto_repair")
        if d["precision"]:
            debit("precision_return")
        s["bundles"].append(d["bundle_ref"])
        move("REPAIRING")
    elif action == "revise":
        require(stage == "REPAIRING" and type(d["structure"]) is bool)
        move("LOCK_PENDING" if d["structure"] else "FINE_EDIT")
    elif action == "repack":
        require(stage == "PREFLIGHT" and scope == "repack")
        fields("candidate", d["baseline"])
        s["candidate"] = d["baseline"]
        s["lock"] = s["candidate"]["lock_id"]
        unique(s, s["candidate"]["candidate_id"])
        cmp = d["comparison"]
        fields("comparison", cmp)
        require(cmp["subject_ref"] and cmp["scope"])
        same = (cmp["method"] in ("normalized", "decoded") and cmp["result"] == "PASS"
                and cmp["reference_hash"] == s["candidate"]["render_hash"]
                and cmp["reference_candidate_id"] == s["candidate"]["candidate_id"]
                and cmp["evidence_ref"] and (cmp["tolerance"] == 0 or cmp.get("approval_ref"))
                and d["local_layers"] == d["capcut_layers"] == "PASS")
        if not same:
            restored = d["restored"]
            fields("candidate", restored)
            require(restored["candidate_id"] == cmp["subject_ref"] != s["candidate"]["candidate_id"])
            require(restored["parent_candidate_id"] == s["candidate"]["candidate_id"])
            unique(s, restored["candidate_id"])
            s["candidate"], s["lock"] = restored, restored["lock_id"]
            require("creative" in run["required_checks"], "ordinary review required")
        move("PACKAGE_READY" if same else "CANDIDATE_READY")
    elif action == "check":
        require(stage == "REVIEWING" and scope != "review")
        candidate = s["candidate"]
        fields("review", d)
        require(all(d[k] == candidate[k] for k in ("candidate_id", "lock_id", "render_hash")))
        name = d["criterion"]
        require(d.get("subject", "candidate") == "candidate", "probe is not candidate evidence")
        require(all(f.get("subject", "candidate") == "candidate" and
                    f.get("candidate_id", candidate["candidate_id"]) == candidate["candidate_id"]
                    for f in d["findings"]), "mixed review subjects")
        require(name in run["required_checks"] and d["coverage"] and d["evidence_ref"])
        require(d["reviewer_session_ref"] and d["reviewer_session_ref"] not in ("unknown", "unavailable"))
        require(d["result"] in ("PASS", "BLOCKED", "FAIL", "NOT_RUN"))
        if name != "local":
            require(s["checks"].get("local") == "PASS")
        if name == "creative":
            require(s.get("technical_approval") == candidate["candidate_id"])
            require(d["session_origin"] == "new" and d["parent_session_ref"] is None
                    and d["reviewer_session_ref"] not in ("", "unavailable", d["planner_session"])
                    and d["planner_session"] and d["planner_session"] != "unavailable"
                    and d["neutral_packet"] is True and d["provider_evidence"])
        if name in run["sensory_plan"] and d["result"] == "PASS":
            plan = run["sensory_plan"][name]
            require(plan["assignee"] == d["reviewer_session_ref"]
                    and plan["type"] == d["evidence_type"] in ("directly_seen", "directly_heard"))
            if plan.get("human"):
                require(run["permissions_ref"].get("human_listening") is True and name != "creative")
            else:
                require(plan["content_proof"] and plan["defect_proof"])
        if d["result"] == "PASS":
            require(d["evidence_type"] in ("directly_heard", "directly_seen", "measured"))
            if name == "creative":
                require(d["evidence_type"] == "directly_seen")
            require(all(f["severity"] in ("P2", "P3") for f in d["findings"]))
        require(name not in s["checks"], "record a new candidate for changed findings")
        s["checks"][name] = d["result"]
    elif action == "technical_approval":
        require(stage == "REVIEWING" and s["checks"].get("technical") == "PASS")
        require(all(s["checks"].get(k) == "PASS" for k in run["required_checks"] if k != "creative"))
        s["technical_approval"] = s["candidate"]["candidate_id"]
    elif action == "pass":
        require(scope != "review" and stage == "REVIEWING" and
                s.get("technical_approval") == s["candidate"]["candidate_id"])
        require(all(s["checks"].get(k) == "PASS" for k in run["required_checks"]))
        move("REVIEW_PASSED")
    elif action == "accept":
        require(stage == "DELIVERY_QA" and d["candidate_id"] == s["candidate"]["candidate_id"])
        require(d["artifacts"] and d["output_match"] == "PASS")
        require(len(d["artifacts"]) == len(run["deliverables"]))
        require(run.get("deliverables") and set(run["deliverables"]) ==
                {item["artifact_id"] for item in d["artifacts"]})
        for item in d["artifacts"]:
            fields("delivery", item)
            require(item["acceptance"] == "PASS" and not item["transfer_receipt_ref"])
            require(len(item["digest"]) == 64 and all(c in "0123456789abcdef" for c in item["digest"]))
            location = Path(item["relative_path"])
            require(location.parts and not location.is_absolute() and ".." not in location.parts)
            require(item["candidate_id"] == d["candidate_id"] and item["rights_status"] == "PASS")
            require(set(item["required_checks"]) == set(run["deliverables"][item["artifact_id"]]))
            require(item["required_checks"] and all(item["results"].get(k) == "PASS"
                                                     for k in item["required_checks"]))
        move("ACCEPTED")
    elif action == "delivered":
        require(stage == "ACCEPTED" and d["receipt"] and d["approval_ref"]
                and run["permissions_ref"].get("transfer") == d["approval_ref"])
        s["receipts"].append(d["receipt"])
        move("DELIVERED")
    else:
        raise ValueError("unsupported action")
    if action == "lock":
        s["revision"] = d["rough_render_hash"]
    if action in ("freeze", "repack", "user_request"):
        s["revision"] = s["candidate"]["timeline_hash"]
    return s


def records(before, s, e):
    """Expand compact commands into auditable, deterministic records."""
    d, action = e["data"], e["action"]
    run = s["run"]
    prefix = f'{run["run_id"]}/{e["seq"]}'
    result = {}
    def add(kind, data):
        fields(kind, data)
        result.setdefault(kind, []).append(data)

    if action == "lock":
        add("lock", dict(d, parent_lock_id=before.get("lock"), approved_by=e["actor"],
                         approved_at=e["time"]))
    if action in ("grant", "release"):
        released = action == "release"
        lease = before["lease"] if released else dict(d, granted_at=e["time"])
        add("writer", dict(lease, release_evidence=d.get("release_evidence") if released else None,
                           released_at=e["time"] if released else None,
                           status="released" if released else "active"))
    for counter, remaining in s["remaining"].items():
        diff = remaining - before.get("remaining", {}).get(counter, 0)
        if diff or action == "start" or (action == "user_request" and counter == "auto_repair"):
            kind = {"start": "initial", "extend": "user_extension",
                    "user_request": "user_request"}.get(action, "debit")
            add("budget", dict(entry_id=prefix+"/"+counter, run_id=run["run_id"],
                               bundle_ref=d.get("bundle_ref", prefix), counter=counter, kind=kind,
                               delta=diff, remaining_after=remaining,
                               candidate_id=(s["candidate"] or {}).get("candidate_id"),
                               reason=d.get("reason", action), approved_by=d.get("approval_ref", e["actor"])))
    if before.get("stage") != s["stage"]:
        add("transition", dict(transition_id=prefix, run_id=run["run_id"],
                               from_stage=before.get("stage"), to_stage=s["stage"], event=action,
                               basis_refs=e["basis_refs"], decided_by=e["actor"], decided_at=e["time"],
                               budget_entry_ref=[b["entry_id"] for b in result.get("budget", [])]))
    return result


def apply_recorded(s, e, create=False):
    before = dict(s, remaining=s.get("remaining", {}).copy())
    s = apply_event(s, e)
    if e["action"] == "grant":
        s["lease"] = dict(s["lease"], granted_at=e["time"])
    derived = records(before, s, e)
    if create:
        e["records"] = derived
    require(e["records"] == derived, "record mismatch")
    s.update(seq=e["seq"], digest=digest(e))
    return s


def replay(events):
    s = {}
    for seq, e in enumerate(events, 1):
        require(e["seq"] == seq and e["prev_digest"] == s.get("digest"), "broken event chain")
        s = apply_recorded(s, e)
    return s


def verify(doc):
    if doc.get("version") == 6:
        contract = load_json(Path(__file__).with_name("contract_v6.json"))
        actual = {}
        for index, event in enumerate(doc["events"], 1):
            actual = advance_v6(actual, event, contract)
            require(actual["seq"] == index, "duplicate event")
        require(actual and digest(actual) == digest(doc["summary"]), "summary mismatch")
        return actual
    actual = replay(doc["events"])
    require(actual and actual == doc["summary"], "summary mismatch")
    return actual


def append(path, seq, actor, action, data, basis):
    # One local POSIX ledger per Run. Shared storage must support flock + atomic rename.
    path = Path(path)
    with path.with_name(path.name + ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        doc = json.loads(path.read_text()) if path.exists() else {"events": []}
        old = verify(doc) if path.exists() else {}
        require(doc.get("version") != 6)
        require(seq == old.get("seq", 0), "stale sequence")
        event = dict(seq=seq+1, prev_digest=old.get("digest"), actor=actor, action=action,
                     data=data, basis_refs=basis, time=datetime.now(timezone.utc).isoformat())
        doc["events"].append(event)
        state = apply_recorded(old, event, create=True)
        doc["summary"] = state
        with NamedTemporaryFile(dir=path.parent, mode="w", delete=False) as f:
            json.dump(doc, f, ensure_ascii=False, allow_nan=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(f.name, path)
        return state


def release_enabled(mode):
    release = load_json(Path(__file__).resolve().parents[1] / "release.json")
    return release["balanced"] is True and release[mode] is True


def runtime_v6(run, fresh):
    import preflight_v6
    import snapshot_v6
    from v6_policy import load_policy
    root = Path(run["snapshot_root"])
    require(root.is_absolute() and root.resolve() == root, "canonical snapshot required")
    meta = snapshot_v6.verify(root, run["snapshot_sha256"])
    require(meta["mode"] == run["mode"] and meta["terra_enabled"] is run["terra_enabled"])
    require(load_policy(root / "workflow-v6.json")[1] == run["policy_sha256"])
    here = Path(__file__).resolve().parents[1]
    require(here == root or snapshot_v6.inventory(here, True) == meta["files"],
            "use the original contract")
    if fresh:
        require(preflight_v6.check()["status"] == "PASS", "environment unavailable")


def append_v6(path, event, ledger_path=None):
    """Record an already vetted decision under one process-shared local lock."""
    path = Path(path)
    lock_path = path.with_name(path.name + ".lock")
    require(not path.is_symlink() and not lock_path.is_symlink())
    with lock_path.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        doc = load_json(path) if path.exists() else {"version": 6, "events": []}
        require(doc.get("version") == 6)
        old = verify(doc) if path.exists() else {}
        state = advance_v6(old, event, load_json(Path(__file__).with_name("contract_v6.json")))
        grant = state["run"]["grant_reservation_ref"]
        if not old and grant is None:
            require(release_enabled(state["run"]["mode"]), "unreleased mode")
        if grant is not None and event["action"] not in ("BLOCKED", "CANCEL_PENDING", "CANCELLED", "status"):
            require(ledger_path, "trial ledger missing")
            import grant_ledger
            require(grant_ledger.check(ledger_path, grant, event["run_id"], state["run"]),
                    "trial reservation unavailable")
        if event["action"] not in ("BLOCKED", "CANCEL_PENDING", "CANCELLED", "status"):
            runtime_v6(state["run"], not old or event["action"] == "resume")
        if state is old:
            return state
        doc["events"].append(event)
        doc["summary"] = state
        with NamedTemporaryFile(dir=path.parent, mode="w", delete=False) as f:
            json.dump(doc, f, ensure_ascii=False, allow_nan=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(f.name, path)
        return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", type=Path)
    parser.add_argument("--event", type=Path, help="Coordinator-vetted command JSON; omit to verify")
    parser.add_argument("--ledger", type=Path, help="Shared trial reservation ledger")
    args = parser.parse_args()
    try:
        if args.event:
            command = load_json(args.event)
            state = (append_v6(args.journal, command, args.ledger) if command.get("version") == 6
                     else append(args.journal, **command))
        else:
            state = verify(load_json(args.journal))
        print(json.dumps({k: state[k] for k in ("stage", "seq", "digest", "remaining")}))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(json.dumps({"stage": "BLOCKED", "reason": type(exc).__name__}))
        raise SystemExit(2)
