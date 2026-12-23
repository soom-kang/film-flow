#!/usr/bin/env python3
"""Package the Film Flow Skill from committed HEAD as .zip and .skill files."""

import argparse
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_TREE = "HEAD:skills/film-flow"
SKILL_FILES = (
    "LICENSE",
    "SKILL.md",
    "agents/openai.yaml",
    "references/capabilities.md",
    "references/directing.md",
    "references/handoff.md",
    "references/stages.md",
)


def main() -> None:
    argparse.ArgumentParser(
        description=(
            "Package the Film Flow Skill from committed HEAD. "
            "Uncommitted changes are not included."
        )
    ).parse_args()

    archive = subprocess.run(
        [
            "git",
            "archive",
            "--format=zip",
            "--prefix=film-flow/",
            SKILL_TREE,
            *SKILL_FILES,
        ],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout

    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    output = Path(tempfile.mkdtemp(prefix=f"film-flow-{stamp}-", dir=dist))

    for name in ("film-flow.zip", "film-flow.skill"):
        path = output / name
        path.write_bytes(archive)
        print(path)


if __name__ == "__main__":
    main()
