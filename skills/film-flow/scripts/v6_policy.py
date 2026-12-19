"""Read-only policy checks. Owner supplies trusted clock, binding and ledger lookup."""

import hashlib
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = {"balanced", "quality-first"}
COMMON = set(
    """coordinator source_preparation source_analysis secondary_analysis narrative_analysis
visual_analysis visual_review creative_planner rough_editor precision_editor technical_reviewer
direction_reviewer finishing_editor""".split()
)
OVERRIDES = {
    "visual_analysis",
    "visual_review",
    "creative_planner",
    "direction_reviewer",
    "scene_renderer",
    "scene_selector",
}


def require(valid):
    if not valid:
        raise ValueError("Invalid v6 policy or binding")


def exact(obj, keys):
    require(isinstance(obj, dict) and obj.keys() == set(keys))


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def strict_json(raw):
    return json.loads(
        raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=lambda _: require(False)
    )


def load_policy(path=ROOT / "workflow-v6.json"):
    raw = Path(path).read_bytes()
    p = strict_json(raw)
    exact(p, ("version", "default", "roles", "modes"))
    require(type(p["version"]) is int and p["version"] == 6 and p["default"] == "balanced")
    exact(p["roles"], COMMON)
    exact(p["modes"], MODES)
    for name, mode in p["modes"].items():
        exact(mode, ("terra_enabled", "overrides"))
        require(type(mode["terra_enabled"]) is bool and (name == "balanced" or mode["terra_enabled"]))
        exact(mode["overrides"], OVERRIDES if name == "quality-first" else ())
    for table in (p["roles"], p["modes"]["quality-first"]["overrides"]):
        for role, row in table.items():
            keys = ["provider", "model", "effort"]
            if table is p["roles"] and role in ("creative_planner", "direction_reviewer"):
                keys.append("complex_effort")
            exact(row, keys)
            require(
                row["provider"] in ("codex", "claude", "antigravity")
                and isinstance(row["model"], str)
                and re.fullmatch(r"[a-z0-9.-]+", row["model"])
                and row["effort"] in ("medium", "high", "xhigh")
                and row.get("complex_effort", "xhigh") == "xhigh"
            )
    return p, hashlib.sha256(raw).hexdigest()


def roles(policy, mode, terra_enabled, complex=False):
    require(mode in policy["modes"] and type(terra_enabled) is bool and type(complex) is bool)
    require(mode == "balanced" or terra_enabled)
    result = {}
    for role, row in {**policy["roles"], **policy["modes"][mode]["overrides"]}.items():
        if not terra_enabled and role.startswith("visual_"):
            continue
        settings = row.copy()
        effort = settings.pop("complex_effort", settings["effort"])
        if complex:
            settings["effort"] = effort
        result[role] = settings
    return result


def utc(value):
    require(isinstance(value, str) and "T" in value)
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(instant.utcoffset() == timedelta(0))
    return instant


def validate_grant(grant, now):
    strings = "ref mode target budget_ref policy_sha256 issued_by issued_at expires_at".split()
    exact(grant, strings + ["version", "max_uses"])
    require(all(isinstance(grant[k], str) and grant[k].strip() for k in strings))
    require(type(grant["version"]) is int and grant["version"] == 6 and grant["mode"] in MODES)
    require(type(grant["max_uses"]) is int and grant["max_uses"] == 1)
    require(re.fullmatch("[0-9a-f]{64}", grant["policy_sha256"]))
    require(utc(grant["issued_at"]) <= utc(now) < utc(grant["expires_at"]))
    return True


def resolve_mode(request, release):
    def decision(route, reason, mode=None):
        return dict(route=route, mode=mode, reason=reason)

    try:
        kind = request["kind"]
        if kind in ("question", "example"):
            return decision("IGNORE", "No invocation")
        if kind == "live":
            return decision("LIVE", "Follow live packet")
        modes = request.get("modes", [])
        require(isinstance(modes, list) and len(modes) <= 1 and all(m in MODES for m in modes))
        if kind == "resume":
            binding = request["binding"]
            version = binding["version"]
            require(version == "v5-experiment" or type(version) is int and version in (4, 6))
            for key in (
                "version",
                "mode",
                "workspace",
                "run_id",
                "owner_session",
                "policy_sha256",
                "snapshot_sha256",
                "writer",
                "remaining_returns",
                "remaining_repairs",
                "terra_enabled",
            ):
                if key in request:
                    require(type(request[key]) is type(binding[key]) and request[key] == binding[key])
            mode = binding.get("mode")
            require(mode in MODES if version == 6 else mode is None)
            require(not modes or modes == [mode])
            return decision("RESUME", "Verify original snapshot and current permissions", mode)
        if kind in ("v5_experiment", "repackage"):
            require("trial_grant" not in request)
            if kind == "v5_experiment":
                require(not modes)
                return decision("V5", "Apply separate v5 approval check")
            require(modes != ["quality-first"])
            return decision("V4", "Verify unchanged picture and sound")
        require(kind == "new_creative" and "binding" not in request)
        exact(release, MODES)
        require(all(type(flag) is bool for flag in release.values()))
        require(release["balanced"] or not release["quality-first"])
        policy, digest = load_policy()
        mode = modes[0] if modes else policy["default"]
        if "trial_grant" in request:
            grant = request["trial_grant"]
            validate_grant(grant, request["now"])
            require(type(request["version"]) is int and grant["mode"] == mode)
            require(
                all(grant[k] == request[k] for k in ("version", "target", "budget_ref", "policy_sha256"))
            )
            require(grant["policy_sha256"] == digest)
            return decision("V6", "Requires atomic ledger reservation", mode)
        if not release[policy["default"]] and not modes:
            return decision("V4", "Existing default")
        if release[policy["default"]] and release[mode]:
            return decision("V6", "Released", mode)
        return decision("BLOCKED", "Mode unavailable")
    except (ValueError, TypeError, KeyError, OSError):
        return decision("BLOCKED", "Check invocation, policy and authorization")


def visual_ranges(mode: str, risks: list, frames: int, terra_enabled: bool) -> list:
    """Terra scope only. Sol must still check every protected frame."""
    require(mode in MODES and type(frames) is int and frames > 0 and type(terra_enabled) is bool)
    require(
        isinstance(risks, list)
        and all(
            isinstance(r, list)
            and len(r) == 2
            and all(type(x) is int for x in r)
            and 0 <= r[0] < r[1] <= frames
            for r in risks
        )
    )
    if mode == "quality-first":
        require(terra_enabled)
        return [[0, frames]]
    merged = []
    if terra_enabled:
        for a, b in sorted(risks):
            if merged and a <= merged[-1][1]:
                merged[-1][1] = max(b, merged[-1][1])
            else:
                merged.append([a, b])
    return merged
