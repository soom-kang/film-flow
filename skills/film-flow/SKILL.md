---
name: film-flow
description: >-
  Direct a travel or everyday vlog in Orca. Compare two anonymous Pilots of one event, carry the
  chosen direction through the full film and collect three decisions in chat. Use only when the
  user explicitly invokes /film-flow or $film-flow.
license: MIT
disable-model-invocation: true
metadata:
  version: "1.5.0"
---

# Film Flow v8

For new films use Film Flow 1.5.0 with Film Me 1.5.0, Workshop contract `1.5`, engine `7`. Film Flow directs the work. The project's Workshop reads footage, records requests and renders files.

## Enter

1. A live Orca Task or Dispatch follows its own packet first. Workers never start a Run, assign work or schedule the next step. Questions, examples and design discussions start nothing.
2. To [resume](references/handoff.md#resume), use the recorded owner, workspace, sessions, versions and rules. Even a v7 Run on 1.4.1 needs its original Skill. Never migrate a record, infer a contract or transfer an approval.
3. For an explicit new film, get the intended footage and [Brief](references/stages.md#1-brief) from chat. Ask only about a blocker. Check [capabilities](references/capabilities.md#before-a-new-run) and the selected project's `workshop/README.md`. Verify the actual Coordinator below, matching Skill, Workshop, project and Orca entry instructions, and no open request for this film. On mismatch keep the Brief, report the missing condition and stop before creation.
4. Apply restrictions on paths, scenes, picture, sound, models and transfers before opening restricted material, observing or assigning. Tell the user once that scenes and sound needed to edit may reach production model providers. Respect any request to ask first. Sessions share a workspace. Stop if enforced isolation is required.
5. Read [stages](references/stages.md) before assigning and [handoff](references/handoff.md) before writing. Give both Directors the same [directing guide](references/directing.md) and each worker its own [observation instructions](references/handoff.md#observation-requests).

> 지정한 촬영분에서 같은 사건을 다르게 편집한 시안 두 편을 보여 드리겠습니다. 편집에 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있습니다.

## Roles and models

Use this table for requested settings. Record Orca's actual values separately. Coordinator and Director always use different sessions.

| Role | Use | `--agent` | `--model` | `--effort` |
|---|---|---|---|---|
| Coordinator | Brief, assignments, confirmations, output | `codex` | `gpt-6.3-astra` | `xhigh` |
| Scout | Large or uncertain volumes | `antigravity` | `gemini-helium` | `medium` |
| Close look | Ambiguous ranges flagged by Scout | `antigravity` | `gemini-4-neon` | `high` |
| Astra Director | Pilot, then full film if selected | `codex` | `gpt-6.3-astra` | `xhigh` |
| Opus Director | Pilot, then full film if selected | `claude` | `claude-opus-5-6` | `xhigh` |
| Audience for an Astra Director | First complete balanced preview, once | `claude` | `claude-opus-5-6` | `high` |
| Audience for an Opus Director | First complete balanced preview, once | `codex` | `gpt-6.3-astra` | `high` |
| Technical recovery | Blocked codec or render error, advice only | `codex` | `gpt-6.2-sol` | `medium` |

Skip an unavailable optional Scout, Close look or Audience. If a Director cannot join, continue permitted local preparation and hold comparison. A single candidate cannot secure approval 1. Never substitute a model or change the comparison without an explicit decision and a supported route.

## Orca and the Workshop

Read the installed `orca-cli` and `orchestration` Skills, including `orca skills get orchestration`. Follow the installed guide for current syntax. Check the binding first, then create one Run per film. Use the actual Orca Run ID at the Film Me root.

```bash
orca orchestration run-current --environment local --full --json
orca orchestration run-create --environment local --objective "ONE_FILM_OBJECTIVE" --json
.venv/bin/python -m workshop start --workflow v8 --run RUN_ID PATH...
.venv/bin/python -m workshop task --run RUN_ID --file work/film-flow/RUN_ID/tasks/REQUEST.json
```

- Only the owner assigns. Reconnect before dispatch. Send once on `send: true` only. Bind the actual session and Dispatch. Wait for the native signal. Never poll, nudge or resend on uncertainty.
- Stop a Director at the finished edit. Read the successful `worker_done`, record the result, then require `adopted: true` before a full render. `ready` covers only the command that returned it.
- Preserve earlier files. On failure stop affected work, report the sanitized step, interval, error and unseen or unheard material, and continue independent work. Follow [recovery rules](references/capabilities.md#partial-work-and-failure).

## Stages and approvals

| Stages | Required outcome |
|---|---|
| Brief, Ingest, Discover, Story | Record the request and restrictions, open read-only sources and establish one shared event while discovery continues. |
| Pilot | Compare the anonymous pair and matching moments. Show a short mix if needed. **Approval 1** chooses one Director and the direction, including borrowed elements. |
| Edit, Polish | Continue that session. Finish discovery and the story without a duration quota. Show the checked `balanced` full cut for feedback. |
| Review | Show the current `conform` 720p film and its 1080p details together. **Approval 2** freezes that exact bundle for Master. |
| Master | The owner renders locally. **Approval 3** accepts the actual latest delivered Master and ends the Run. |

Record only the user's clear words in chat. Clarify ambiguity before acting. A delivery receipt, a successful render and feedback on the rough cut grant no approval. [Reopen affected decisions](references/stages.md#what-a-change-reopens) after changes.

## Boundaries

- Keep footage read-only and work inside the project. Send only permitted ranges to each role. A finished-film blur cannot conceal a source from a model. Never bypass limits through cached files.
- Apply the current Brief's people, place, sound and effect rules. Hold any delivery with unresolved required masking or missing evidence. Use only authorized local materials. Extra cost, model changes, publishing and external delivery each require prior explicit permission.
- Do not install software or change global instructions during production.
- Never create or restore validation or test code in Film Flow or Film Me. This includes one-off commands, inline test paths, fixtures, probes, preflight tools, automated scoring, CI and delegated work. Preserve source protection, permissions and error handling during real edits. Report only what people actually saw or heard.
