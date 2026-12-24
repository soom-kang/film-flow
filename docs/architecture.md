# Architecture

English | [한국어](architecture.ko.md) | [Documentation](README.md)

Film Flow supplies direction and handoff rules. Orca runs the sessions, and your video project supplies the editing tools through its Workshop.

![Responsibilities in Film Flow](figures/architecture.svg)

[Diagram source](figures/architecture.html)

## Responsibilities

| Part | Responsible for |
|---|---|
| You | Permission, limits, three approvals and the final viewing |
| Coordinator | Brief, records, assignments and Master |
| Director | Story, Pilot, edit, polish and revisions in one session |
| Scout | Neutral notes on large footage |
| Audience | One independent viewing of the first full preview |
| Orca | Sessions, Task delivery and completion signals |
| Workshop | Proxies, range views, renders, previews and output, plus protected copies and permission records when its contract requires them |
| Isolated renderer | Draws a Director's graphics on your machine, only in a protected project that offers them |

The Coordinator and Director are always separate sessions, even when they use the same model. The Coordinator owns the Run. The Director owns the creative work.

## Where work lives

Sources in `input/` are read-only. Proxies go to `cache/`. Notes, Pilots and revisions go to `work/film-flow/RUN_ID/`, and finished files go to `output/film-flow/RUN_ID/`. Earlier edits and renders are never overwritten.

Each file has one writer at a time. When a file changes hands, the first writer stops and the Coordinator records the transfer.

A [protected project](film-me.md#what-the-protected-contract-adds) also keeps your protection decisions and every Pilot, preview and partial render in a `private/` folder inside the Run. Only the Workshop writes there. The Pilot and revision folders hold just the Director's or candidate's own edit files. The environment blocks every model session, including the Coordinator, from `private/`, `input/` and `cache/`, so a session watches a render only as a copy released to it. Clearing the cache does not remove your decisions.

When such a project offers graphics, the Director keeps editable sources in its own `gfx/` folder and asks for renders through `requests/`. The finished graphics stay in `private/`, linked to the revision and the permission they came from. Film Flow knows which actions are offered. The list of engines, materials and effects stays with the project.

## Hypothetical example

You ask for a film about a Hawaii harbor and want the laugh kept. The Coordinator records that in the Brief. The Director decides how the talk leads to the laugh. The Workshop renders the cut, and you judge whether it works.

If a tool is missing, that belongs to the Workshop. If the laugh arrives too soon, tell the Director through the Coordinator.

The full rules are in [SKILL.md](../skills/film-flow/SKILL.md) and [handoff.md](../skills/film-flow/references/handoff.md).
