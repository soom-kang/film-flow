# Three skills behind a Film Flow Run

**English** · [한국어](skills.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

`film-flow` sets the directing and handoff rules. `orca-cli` locates the local Orca commands. `orchestration` uses them to connect sessions and deliver work. Film Me provides a separate Workshop and 27 project skills for production.

![film-flow sets directing rules while orca-cli and orchestration drive Orca Runs, apart from local Skills.](figures/skills.svg)

[Full size](figures/skills.svg) · [HTML source](figures/skills.html)

## Three operational Skills

Users interact in chat, while the Coordinator (`codex`, `gpt-6.3-astra`, `xhigh`) runs operator instructions.

### `film-flow`

Users invoke `film-flow` in chat with `/film-flow` or `$film-flow` (`disable-model-invocation` blocks auto-runs). The Coordinator reads its directing and handoff rules before Runs, assignments, and file writes, passing directing guidance to the Director. From footage paths, limits, `workshop/README.md` (`1.4`, engine `6`), and three chat approvals, it governs `brief.md`, the transfer notice, observation specs, and approval gates. Chat questions skip it, and worker Tasks skip entry.

### `orca-cli`

The Coordinator reads `orca-cli` before any `orca` command to find the local binary and live guide, including `orca skills get orchestration` when syntax differs. From host state, it supplies the executable and usage without sending users to a terminal. Skip it for questions, worker Tasks, Ingest, and Master.

### `orchestration`

The Coordinator reads `orchestration` after `orca-cli` for `orca orchestration run-current`, `run-create`, `worker-start`, and `send`, waiting on `worker_done` without polling or resending. From objectives, specs, and IDs, it yields bindings, a Run ID for `python -m workshop start`, Dispatches, and single follow-ups. Skip it for worker Tasks, questions, Master (no model Task), or an unavailable required Director.

## `film-flow` versus local Skills

Film Me's 27 local Skills in `workshop/skill-index.json` are counted apart across `workshop` (5), `remotion` (7), `hyperframes` (3), and `none` (12). Installation never auto-runs them, and `none` means no engine.

| Aspect | `film-flow` | Local Skills |
|---|---|---|
| Purpose | Directing, nine stages, roles, approvals, handoffs | Cuts, FFmpeg, captions, Remotion, HyperFrames, references |
| Caller | User in chat, Coordinator enforces | Read selectively per task |
| Execution | No installs or video rendering | `workshop`, `remotion`, `hyperframes`, or `none` |
| Limits | Read-only sources, offline render VM, no test scripts | Obey `film-flow` even if requesting TDD |

## One scene across Skills

In hypothetical clip `S001` ("Shall we go now?" and a delayed laugh), the user sends `/film-flow` in chat with a folder and no chosen Director. As operator steps, the Coordinator reads `film-flow` and collects the brief. With `orca-cli` and `orchestration` the Coordinator creates the Run, opens the footage, saves `brief.md` after `start` succeeds and posts the transfer notice. It samples `[10000, 14000)` at 12 fps, separates transcript and expression as `pilot_only` in `moments.md`, prepares neutral facts, and dispatches Astra and Opus candidates. After Approval 1, one `orchestration` follow-up resumes the chosen Director for `edit.json`, using local Skills like `video-editing` only when needed.

## When to stop and next step

Create a Run only if the current Orca session and the active global instructions agree on the Coordinator (`codex` · `gpt-6.3-astra` · `xhigh`). Only when Orca leaves the model or effort blank under `1.4` may the Coordinator check it with `python -m workshop session` from the project root on the `start` host. If either source remains unverified or the records conflict, keep the brief and stop. Keep `brief.md` and stop if `workshop/README.md` lacks `1.4` and engine `6` or that film has an open request. Stop after local setup if a required Director is unavailable. Never pass `mode` or resend an `unknown` Dispatch without checking state.

Next, run `orca orchestration run-current`, create a Run, open footage, and enter Discover.

## Keep reading

[Roles, models and effort](models.md) · [The 27 project skills](https://github.com/soom-kang/film-me/blob/main/docs/skills.md) · [Engines and dependencies](https://github.com/soom-kang/film-me/blob/main/docs/engines.md)
