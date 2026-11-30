"""Resolve the path slots declared by Sol in a copied, readable CapCut draft."""

import argparse
import json
import os
import stat
import tempfile
from pathlib import Path


def package_file(root, relative):
    path = root / relative
    if (Path(relative).is_absolute() or path.resolve() != path
            or not path.is_relative_to(root) or not path.is_file()):
        raise ValueError(f"Missing or non-portable package file: {relative}")
    return path


def restore(project, mapping):
    if not project.is_dir() or not isinstance(mapping, dict):
        raise ValueError("Expected a project directory and a JSON object for its path map")
    changes = {}
    for relative, slots in mapping.items():
        doc = package_file(project, relative)
        data = json.loads(doc.read_text(encoding="utf-8"))
        for keys, target in slots:
            if not keys:
                raise ValueError(f"Empty field path in {relative}")
            node = data
            for key in keys[:-1]:
                node = node[key]
            if target == "@project":
                resolved = project
            elif target == "@library":
                resolved = project.parent
            else:
                resolved = package_file(project, target)
            expected = "film-flow:" + target
            current = node[keys[-1]]
            if current == str(resolved):
                continue
            if current != expected:
                raise ValueError(f"Unexpected value at {relative} {keys}; use a fresh package copy")
            node[keys[-1]] = str(resolved)
            changes[doc] = data

    # Check every target before writing. An interrupted restore can run again.
    for doc, data in changes.items():
        content = json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf-8")
        with tempfile.NamedTemporaryFile(dir=doc.parent, delete=False) as f:
            tmp = Path(f.name)
            try:
                f.write(content)
                f.flush()
                os.fchmod(f.fileno(), stat.S_IMODE(doc.stat().st_mode))
                os.replace(tmp, doc)
            finally:
                tmp.unlink(missing_ok=True)
    return len(changes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="newly copied project in its final location")
    args = parser.parse_args()
    try:
        mapping = json.loads(Path(__file__).with_name("path-map.json").read_text(encoding="utf-8"))
        changed = restore(args.project.resolve(strict=True), mapping)
    except (OSError, KeyError, IndexError, TypeError, ValueError) as exc:
        parser.exit(1, f"Restore failed: {exc}\n")
    print(f"Checked paths and updated {changed} project documents.")
