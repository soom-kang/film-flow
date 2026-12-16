"""Select short editing references from trusted task metadata. Never dispatch work."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "references"
ROLES = {"analyze": "analysis", "plan": "direction", "rough": "pacing",
         "technical": "review", "creative": "review", "finish": "mac-handoff",
         "repack": "mac-handoff"}
TRACKS = {"captions", "motion", "audio", "protection", "broll"}


def select(task):
    role = task["role"]
    if role == "question":
        return []
    if role not in ROLES and role != "fine":
        raise ValueError("unknown role")
    if role == "repack" and task.get("verified_identity") is not True:
        raise ValueError("require ordinary review first")
    names = [ROLES[role]] if role in ROLES else []
    if role == "plan" and (task.get("profile_needed") or task.get("format") == "travel_opening"):
        names.append("profiles")
    if role in ("rough", "fine"):
        tracks = set(task.get("tracks", []))
        if not tracks.issubset(TRACKS):
            raise ValueError("unknown track")
        if task.get("protection_risk"):
            tracks.add("protection")
        names.extend(sorted(tracks))
    return [name + ".md" if name in ("review", "mac-handoff") else "editing/"+name+".md"
            for name in names]


def rough_handoff(pins):
    """Project one selected plan from owner-pinned reports, without another media pass."""
    def read(name):
        path, digest = pins[name]
        data = Path(path).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("stale " + name)
        return json.loads(data)

    plan, picture, choices = (read(k) for k in ("plan", "picture", "comparison"))
    key = hashlib.sha256(json.dumps(plan, sort_keys=True, allow_nan=False).encode()).hexdigest()
    matches = [choices[k] for k in ("A", "B") if k in choices and choices[k]["plan_digest"] == key]
    if len(matches) != 1 or picture["plan_digest"] != key:
        raise ValueError("unbound selected plan")
    selected = matches[0]
    if (selected["status"] != "REVIEW" or selected["blockers"] or
            picture["status"] not in ("REVIEW", "PROVISIONAL") or picture.get("blockers") or
            any(selected[k] != picture[k] for k in ("frames", "fps", "shots", "ranges"))):
        raise ValueError("blocked or inconsistent picture")
    summary = {k: selected[k] for k in ("plan_digest", "frames", "fps", "ranges", "flags",
                                       "clear_frames", "ending_window", "limits", "status")}
    if "clear_after_settle" in selected:
        summary["clear_after_settle"] = selected["clear_after_settle"]
    return summary


def packet(task):
    if "rough_inputs" in task and task["role"] != "rough":
        raise ValueError("editor inputs are restricted to rough editing")
    cut = rough_handoff(task["rough_inputs"]) if "rough_inputs" in task else None
    if cut and cut["ranges"]:
        task = dict(task, protection_risk=True)
    selected = []
    for path in select(task):
        content = (ROOT / path).read_bytes()
        key = hashlib.sha256(content).hexdigest()
        selected.append(dict(path=path, version=key, bytes=len(content),
                             load=task.get("loaded", {}).get(path) != key))
    result = dict(role=task["role"], revision=task.get("revision"), references=selected)
    if cut:
        result["cut"] = cut
    images = task.get("images", [])
    seen = set()
    if "packet" in task:
        import evidence
        folder, pin = task["packet"]
        directory = Path(folder)
        record = evidence.read_packet(directory, pin)
        kind = task["kind"]
        if images or task["role"] not in evidence.ROLES.get(kind, set()):
            raise ValueError("invalid packet role or mixed inputs")
        scope = evidence.scope(task["run_id"], task["permission"], kind,
                               task["revision"], task["sha256"])
        if scope != record["scope"]:
            raise ValueError("packet scope mismatch")
        frames = task.get("frames", record["frames"])
        if not isinstance(frames, list) or not frames:
            raise ValueError("missing frame selection")
        images = []
        for frame in frames:
            if type(frame) is not int or frame not in record["frames"]:
                raise ValueError("frame not in packet")
            digest = record["images"][str(frame)]
            evidence.checked(directory, f"f{frame:08d}.png", digest)
            images.append(dict(frame=frame, sha256=digest))
        for ref in selected:
            ref["load"] = True
        if "session" in task:
            session = task["session"]
            if not isinstance(session, str) or not session.strip():
                raise ValueError("missing session")
            binding = hashlib.sha256(json.dumps([scope, task["role"], session]).encode()).hexdigest()
            result["binding"] = binding
            prior = task.get("viewed", {})
            if prior.get("binding") == binding:
                seen = set(prior["digests"])
                for ref in selected:
                    ref["load"] = prior.get("loaded", {}).get(ref["path"]) != ref["version"]
    if images:
        if task["role"] == "question":
            raise ValueError("questions have no media packet")
        # Keep every occurrence and timecode, including deliberate holds.
        groups = {}
        for image in images:
            key = image["sha256"]
            if len(key) != 64 or any(c not in "0123456789abcdef" for c in key):
                raise ValueError("invalid image digest")
            if type(image["frame"]) is not int or image["frame"] < 0:
                raise ValueError("invalid image frame")
            groups.setdefault(key, []).append(image["frame"])
        pending = [key for key in groups if key not in seen]
        count = len(pending)
        limit = task.get("image_budget", count)
        if type(limit) is not int or limit < 0:
            raise ValueError("invalid image budget")
        result.update(images=groups, unique_images=len(groups), load_images=pending,
                      image_status="SPLIT_REQUIRED" if count > limit else "READY")
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("task", type=Path)
    args = cli.parse_args()
    print(json.dumps(packet(json.loads(args.task.read_text()))))
