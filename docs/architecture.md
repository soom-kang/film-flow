# What Film Flow does on its own

**English** · [한국어](architecture.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Film Flow defines the order of work, the roles and the three decisions for a film. Orca hosts the sessions. A compatible Workshop, such as the one in Film Me, reads the footage and produces the video.

![Orca runs the sessions, the Director builds the edit and a compatible Workshop renders it.](figures/architecture.svg)

[Full size](figures/architecture.svg) · [HTML source](figures/architecture.html)

The seven files are `SKILL.md`, `agents/openai.yaml`, `LICENSE` and four guides under `references/` — `stages.md`, `handoff.md`, `directing.md` and `capabilities.md`.

Orca gives the roles separate conversations. They can still share a filesystem. If you require enforced separation, stop before creating a new Run.

<a id="inside-the-skill"></a>

## Inside the Skill Package

Film Flow activates only on `/film-flow` or `$film-flow`, with automatic model invocation disabled. It holds core operator rules and four reference guides for stages, handoffs, directing, and capabilities.

It ships no installers, renderers, tests, preflight checks, or automated quality-scoring scripts. Human viewers evaluate the cut through picture and sound.

<a id="responsibilities"></a>
<a id="follow-one-cut"></a>
<a id="where-work-lives"></a>

## Boundary Between Directing and Execution

Film Flow supplies operator rules for AI sessions. The user stays in plain chat without terminal checks, and external tools run local actions.

| Layer | Responsibility |
|---|---|
| User in chat | Footage, limits, and three plain-word approvals (Pilot, full preview, final file) |
| Film Flow | Directing, roles, stages, observation limits, and handoffs |
| Orca | One Run per film, session checks, worker startup, messaging, and `worker_done` |
| Workshop | Read-only ingest, bounded `observe` slices, `edit.json` adoption (`adopted: true`), and local renders |

Suppose a user requests a film from `S001`, where someone asks "Shall we go now?" and another laughs after a pause. With small footage and an open Director, Film Flow guides the Coordinator to write `brief.md`, note once that scenes and sound may go to model providers, and mark one `pilot_only` event. Orca runs separate sessions and signals `worker_done`. Film Me's Workshop opens `S001`, serves `[10000, 14000)` at `12 fps` via `observe`, returns `adopted: true` on `edit.json`, and renders the Pilot for chat approval.

<a id="resume-only-film-me-contracts-1013"></a>

## Compatibility and When to Stop

New `1.4.1` Runs require four conditions.

- **Workshop contract.** `workshop/README.md` declares contract `1.4`, engine `6`, and required actions (like Film Me `v1.4.1`), taking no `mode`.
- **Coordinator.** Orca and global instructions match Coordinator (`codex`, `gpt-6.3-astra`, `xhigh`), and global instructions with `gpt-6.2-astra` block `v7` Runs. If Orca leaves model or effort blank, the Coordinator runs `python -m workshop session` from the project root on the `start` host.
- **Orca and Run state.** Local `orca-cli` and `orchestration` Skills are installed, and no request for that film is open. Remaking footage uses `--restart` with a new Run ID once prior requests close, keeping only paths and direction notes.
- **Older films (resume only).** Existing `1.4` Runs keep their version without altering `run.json`. Contracts `1.0`–`1.3` and `v3`–`v6` are resume only in their original contract and environment.

Stop before starting a Run if Coordinator checks fail, the Workshop lacks contract `1.4`, or session isolation is required. State the gap, preserve `brief.md`, and keep global instructions and installed files unchanged. Stop after local setup without substituting models if a required Director is unavailable. On tool failure, halt that step, retain valid files, and report the failing step and error without secrets or personal details.

## Next Step

Once these conditions hold, invoke `/film-flow` or `$film-flow` in chat with your footage paths and goal.

## Keep reading

[Working with Film Me](film-me.md) · [Operating skills](skills.md) · [Inside Workshop](https://github.com/soom-kang/film-me/blob/main/docs/architecture.md)
