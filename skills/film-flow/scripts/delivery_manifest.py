"""Verify a dedicated inert staging tree against the accepted v6 journal. Never extract or send."""

import hashlib
import re
import stat
import unicodedata
import zipfile
from pathlib import Path

from media import sha
from v6_state import digest, require, validate_outputs


def _safe(name):
    require(
        isinstance(name, str)
        and not any(c in name for c in ("\\", ":", "\0"))
        and all(part not in ("", ".", "..") and part == part.rstrip(" .") for part in name.split("/")),
        "unsafe delivery path",
    )
    return unicodedata.normalize("NFD", name).casefold()


def _index(names):
    seen = {}
    for name in names:
        parts = name.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            require(seen.setdefault(_safe(prefix), prefix) == prefix, "ambiguous delivery path")


def _tree(root):
    files = set()
    for item in root.iterdir():
        require(not item.is_symlink(), "linked delivery path")
        if item.is_dir():
            sub = _tree(item)
            require(sub, "unexpected empty directory")
            files.update(item.name + "/" + path for path in sub)
        else:
            require(item.is_file(), "non-regular delivery file")
            files.add(item.name)
    _index(files)
    return files


def _members(path, expected, excluded):
    require(expected, "missing archive inventory")
    _index(expected)
    found = {}
    directories = set()
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            name = info.filename
            require(name == info.orig_filename and not info.flag_bits & 1, "invalid archive member")
            mode = stat.S_IFMT(info.external_attr >> 16)
            if info.is_dir():
                _safe(name[:-1])
                require(
                    mode in (0, stat.S_IFDIR)
                    and not info.file_size
                    and name not in directories
                    and any(member.startswith(name) for member in expected),
                    "unexpected directory",
                )
                directories.add(name)
                continue
            require(
                mode in (0, stat.S_IFREG) and name in expected and name not in found,
                "unexpected or duplicate archive member",
            )
            with archive.open(info) as stream:
                header = stream.read(4)
                require(
                    not header.startswith(b"PK\x03\x04") and not name.lower().endswith(".zip"),
                    "nested archive unsupported",
                )
                h = hashlib.sha256(header)
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    h.update(chunk)
            found[name] = h.hexdigest()
            require(found[name] not in excluded, "excluded archive content")
    require(found == expected, "archive inventory mismatch")


def verify_delivery(root, state, paths, inventories, excluded_hashes, results):
    """Return DELIVERED payload or raise ValueError. Caller supplies historical exclusions,
    approved relative paths and per-deliverable checks. Directory output hash is digest(inventory).
    """
    root = Path(root)
    require(state["stage"] == "ACCEPTED" and root.is_dir() and not root.is_symlink())
    c, lock = state["candidate"], state["lock"]
    require(c["lock_id"] == lock["lock_id"] and c["timeline_digest"] == lock["timeline_digest"])
    outputs = c["outputs"]
    require(
        outputs
        and set(paths) == set(state["run"]["deliverables"]) == set(outputs) == set(results)
        and all(v == "PASS" for v in results.values())
        and set(inventories) <= set(paths)
        and digest(outputs) == c["file_set_digest"]
        and len(set(paths.values())) == len(paths)
    )
    validate_outputs(outputs)
    require(outputs["movie"] == c["render_sha256"] and outputs.get("srt") == c.get("subtitle_sha256"))
    require(
        paths["movie"].lower().endswith(".mp4")
        and ("srt" not in paths or paths["srt"].lower().endswith(".srt"))
    )
    excluded = set(excluded_hashes)
    for arm in (state.get("pair") or {}).get("arms", {}).values():
        if arm.get("render_sha256"):
            excluded.add(arm["render_sha256"])
    if state.get("verified"):
        excluded.update(state["verified"][key] for key in ("x_sha256", "y_sha256"))
    require(
        all(
            re.fullmatch("[a-f0-9]{64}", v)
            for v in [*excluded, c["render_sha256"], c["rendered_check_digest"], c["timeline_digest"]]
        )
    )
    require(c["render_sha256"] not in excluded)
    _index(paths.values())
    files = _tree(root)
    seen = set()
    for key, name in paths.items():
        path = root / name
        if key in ("movie", "srt"):
            require(name in files and not zipfile.is_zipfile(path))
        if name in files:
            group = {name}
            actual = sha(path)
            require(actual == outputs[key] and actual not in excluded, "stale or excluded file")
            if name.lower().endswith(".zip") or zipfile.is_zipfile(path):
                try:
                    _members(path, inventories.get(key), excluded)
                except (zipfile.BadZipFile, RuntimeError) as exc:
                    raise ValueError("unreadable archive") from exc
            else:
                require(key not in inventories)
        else:
            group = {f for f in files if f.startswith(name + "/")}
            require(group and key in inventories and digest(inventories[key]) == outputs[key])
            actual = {}
            for member in group:
                require(not zipfile.is_zipfile(root / member), "nested archive unsupported")
                value = sha(root / member)
                require(value not in excluded, "excluded project content")
                actual[member[len(name) + 1 :]] = value
            require(actual == inventories[key], "stale project inventory")
        require(not seen.intersection(group))
        seen.update(group)
    require(seen == files, "unexpected files in delivery tree")
    fields = (
        "lock_id",
        "candidate_id",
        "file_set_digest",
        "render_sha256",
        "rendered_check_digest",
        "outputs",
    )
    return dict(
        {key: c[key] for key in fields},
        manifest="PASS",
        identity="PASS",
        results=results,
        manifest_digest=digest([paths, inventories, outputs, sorted(excluded)]),
    )
