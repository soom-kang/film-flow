"""Coordinator-only triage of verified review receipts. Never issue acceptance."""
import argparse
import json
from pathlib import Path
import re

from edit_plan import interval, require
from media import sha


def present(value):
    return isinstance(value, str) and bool(value.strip())


def assess(cut, criteria, ending_criterion=None):
    require(all(present(cut[key]) for key in ("candidate", "lock", "evidence")),
            "missing candidate, lock or evidence")
    require(re.fullmatch("[0-9a-f]{64}", cut["digest"]), "invalid render digest")
    require(type(cut["frames"]) is int and cut["frames"] > 0, "invalid duration")
    verdict = cut["direction"]
    require(verdict in ("PASS", "PASS_WITH_NOTES", "REVISE", "FAIL", "BLOCKED", "NOT_RUN"),
            "unknown direction verdict")
    require(isinstance(cut["results"], dict) and cut["results"].keys() <= criteria.keys(),
            "unknown criterion")
    issues = {kind: [] for kind in ("required", "recommended", "preference", "missing")}
    for gate in ("technical", "protection"):
        if cut[gate] != "PASS":
            issues["missing"].append(gate)
    for key in criteria:
        item = cut["results"].get(key)
        if not item:
            issues["missing"].append(key)
            continue
        kind = item["kind"]
        require(kind in (*issues, "met"), "unknown finding")
        if kind == "missing":
            issues[kind].append(key)
            continue
        require(interval(item["span"])[1] <= cut["frames"] and present(item["evidence"]),
                "missing or out-of-range observation")
        if key == ending_criterion:
            closing = item.get("closing")
            if not isinstance(closing, dict) or not all(
                    present(closing.get(k)) for k in ("attention", "motion", "effect")):
                issues["missing"].append(key)
            else:
                first, last = item["span"]
                clear = closing.get("clear_until")
                if last != cut["frames"] or type(clear) is not int or not first < clear <= last:
                    issues["missing"].append(key)
        if kind == "required":
            require(present(item.get("impact")) and present(item.get("outcome")),
                    "material finding needs impact and testable outcome")
        if kind != "met":
            issues[kind].append(key)
    if verdict in ("BLOCKED", "NOT_RUN"):
        issues["missing"].append("direction")
    elif bool(issues["required"]) != (verdict in ("REVISE", "FAIL")):
        issues["missing"].append("verdict_conflict")
    return issues


def route(packet):
    criteria = packet["criteria"]
    require(present(packet["run_id"]) and isinstance(criteria, dict) and criteria and
            all(present(k) and present(v) for k, v in criteria.items()), "freeze the brief first")
    current = packet["current"]
    ending = packet.get("ending_criterion")
    if "ending_criterion" in packet:
        require(present(ending) and ending in criteria, "unknown ending criterion")
    issues = assess(current, criteria, ending)
    result = dict(run_id=packet["run_id"], candidate=current["candidate"],
                  digest=current["digest"], lock=current["lock"], **issues)
    action = "CHECKPOINT" if issues["missing"] else (
        "REPAIR_REQUIRED" if issues["required"] else "OWNER_REVIEW")
    if "previous" in packet:
        previous = packet["previous"]
        require(previous["candidate"] != current["candidate"] and
                previous["digest"] != current["digest"], "expected a distinct revision")
        prior = assess(previous, criteria, ending)
        targets = set(prior["required"])
        remaining = set(issues["required"])
        delta = packet["comparison"]
        require(delta["before"] == previous["digest"] and delta["after"] == current["digest"]
                and present(delta["evidence"]), "unbound comparison")
        require(isinstance(delta["regressions"], list) and
                set(delta["regressions"]) <= criteria.keys(), "invalid regression criteria")
        result.update(previous=previous["digest"], regressions=delta["regressions"],
                      resolved=[] if issues["missing"] or prior["missing"] else sorted(targets - remaining),
                      new_required=sorted(remaining - targets))
        # Never treat unknown evidence or a trade of one defect for another as a win.
        if issues["missing"] or prior["missing"]:
            action = "CHECKPOINT"
        elif delta["regressions"] or remaining - targets or targets <= remaining:
            action = "KEEP_PREVIOUS"
        result["previous_open"] = prior["missing"] + prior["required"]
    limits = packet.get("source_limits", {})
    require(isinstance(limits, dict) and limits.keys() <= criteria.keys() and
            all(present(ref) for ref in limits.values()), "unverified source limit")
    if limits.keys() & set(issues["required"]):
        result["infeasible"] = sorted(limits.keys() & set(issues["required"]))
        action = "CHECKPOINT"
    result["action"] = action
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("packet", type=Path)
    cli.add_argument("movie", type=Path)
    cli.add_argument("--previous", type=Path)
    args = cli.parse_args()
    try:
        packet = json.loads(args.packet.read_text())
        require(sha(args.movie) == packet["current"]["digest"], "wrong candidate")
        require(("previous" in packet) == bool(args.previous), "missing comparison input")
        if args.previous:
            require(sha(args.previous) == packet["previous"]["digest"], "wrong previous candidate")
        print(json.dumps(route(packet)))
    except (KeyError, ValueError, TypeError, OSError) as exc:
        cli.error(str(exc))
