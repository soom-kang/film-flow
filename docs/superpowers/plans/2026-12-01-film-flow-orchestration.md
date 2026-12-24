# Film Flow v4 implementation plan

Implement the approved [Film Flow design](../specs/2026-12-01-film-flow-orchestration-design.md) using Orca native Tasks and Dispatches, the existing CapCut packager contract, and one timeline writer. No release or commit is part of this change.

- [x] Replace the v3 coordinator in `skills/film-flow/workflow.yaml`, `SKILL.md`, `agents/openai.yaml` and `references/stages.md`. Keep the v3 entry and its routing artifacts available for old Runs. Confirm effective roles and efforts, conditional paths, Picture Lock and fresh-session rules agree.
- [x] Update both READMEs, the release/validation notes and evaluation cases. Align only the Film Flow lines of the global Codex/Claude entry and project GUI guide. Run the existing Python tests, YAML/JSON and relative-link checks. Recheck prior version resume paths independently.
- [x] Install the reviewed files and start a local Orca Astra xhigh owner in a new, isolated synthetic media workspace. Verify same-Run ownership, distinct Opus sessions and actual artifacts from the locked timeline. Hash the delivered ZIP, relocate and inspect it. Record native editor, listening and receiving-Mac checks separately.

The [local Run record](../../validation.md#observed-local-run-on-2026-12-01) documents the verified ZIP and the open playback, native editor and receiving-Mac checks.
