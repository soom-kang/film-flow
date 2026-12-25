---
name: film-flow
description: >-
  Direct travel and everyday vlogs from raw footage to an accepted master through Orca, with one
  Director, optional footage scouting and Audience notes, and three user decisions in chat. Use only
  when the user explicitly invokes /film-flow or $film-flow.
license: MIT
disable-model-invocation: true
metadata:
  version: "1.4.1"
---

# Film Flow v7

One film has one Director, who carries story, edit and finish in a single session. Film Flow supplies the direction and the handoff rules. The video project supplies the editing tools through its Workshop. This Skill does not install software or render video by itself.

The user names the footage and the film they want, then decides three things in chat: the Pilot, the full preview and the final file. Everything between those decisions is the crew's work.

## Enter

1. A session that already holds a live Film Flow Task follows only its own request and packet, and skips this section. It never creates a Run, assigns work or schedules the next step.
2. Questions and design talk create no Run. A request that names footage and asks for a film is enough to start one. Ask only about what blocks the work, such as which footage is meant. See [Brief](references/stages.md#1-brief).
3. Choose the route from what the user asked for.

   | Request | Route |
   |---|---|
   | A new film | Start a Run under contract `1.4`, as described below |
   | "Continue" an existing film | [Resume](references/handoff.md#resume) with its original owner, workspace, versions and contract. Create no Run |
   | The same footage made again | Start a new Run with `--restart`. Only the named footage and the direction notes carry over. If the old film still has a waiting, running or unknown request, say so and let the user finish or cancel it first |
   | A v3 to v6 film | Continue only in its original environment with its original version |

4. Start a new Run when these conditions hold. If one does not, keep the Brief, name what is missing and stop. Leave global instructions and installed copies untouched.
   - Orca identifies this session as the [Coordinator](references/capabilities.md#verify-sessions) in the table below, and the active global instructions name the same owner. If Orca leaves the model or effort blank under contract `1.4`, run `python -m workshop session` yourself from the project root, on the same host as `start`, which makes the same check. Never send the user to a terminal for it. Global instructions that still name `gpt-6.2-astra` block new v7 Runs.
   - The project's `workshop/README.md` covers the [required actions](references/capabilities.md#before-a-new-run). Film Me v1.4.1 declares workflow v7, contract `1.4` and engine `6`. If it supports only another contract, name the version needed. Never create a new film under an older contract or mode.
   - No other request for the same film is open. Two different films may use the same folder.
5. Create the Run, open the footage and tell the user once that scenes and sound may reach the model providers. Then assign the work without waiting for a reply. Ask for no mode, consent form, file list, session number or face clearance.

> 편집에 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있습니다.
>
> Scenes and sound needed for the edit may be sent to the providers of the production models.

Apply every restriction on folders, scenes, models and transfers before the first observation or assignment. If the user asked to be consulted before footage goes to a model, ask. New Runs cannot enforce isolation between sessions. If the user requires it, say so and stop.

When the Director is open and both candidates are available, the first reply can read like this. Mention only what the user actually asked for.

> 지정한 폴더에서 두 감독이 같은 장면으로 시안을 만듭니다. 요청하신 얼굴 가림과 현장음을 반영하겠습니다. 편집에 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있습니다. 시안 두 편이 준비되면 보여 드리겠습니다.

## Roles and models

This table is the only source for model and effort. Record the requested values and the values Orca reports separately.

| Role | Use | `--agent` | `--model` | `--effort` |
|---|---|---|---|---|
| Coordinator | Brief, records, assignments, Master | `codex` | `gpt-6.3-astra` | `xhigh` |
| Scout | Large footage only | `antigravity` | `gemini-helium` | `medium` |
| Close look | Unclear ranges the Scout held back | `antigravity` | `gemini-4-neon` | `high` |
| Astra Director | Story through Polish | `codex` | `gpt-6.3-astra` | `xhigh` |
| Opus Director | Story through Polish | `claude` | `claude-opus-5-6` | `xhigh` |
| Audience for an Astra Director | First full preview, once | `claude` | `claude-opus-5-6` | `high` |
| Audience for an Opus Director | First full preview, once | `codex` | `gpt-6.3-astra` | `high` |
| Technical recovery | Blocked codec or render error, advice only | `codex` | `gpt-6.2-sol` | `medium` |

Coordinator and Director are separate sessions even when they use the same model. No other model joins by default.

- **Named Director.** Make one Pilot.
- **Open choice.** Compare one Astra Director with one Opus Director on the same event, never two of the same.
- **Optional role unavailable.** Skip the Scout, Close look or Audience and continue.
- **Only one candidate available.** Finish the local preparation, then ask whether to go on with that Director alone. Do not ask when the user already named that Director.
- **Required Director unavailable.** Finish the local preparation, explain the limit and stop there. Never substitute a model without the user's decision.

## Stages

| Stage | Owner | Ends with |
|---|---|---|
| 1 Brief | Coordinator | The request and its limits in `brief.md` |
| 2 Ingest | Workshop, no model judgement | The named footage opened for editing |
| 3 Discover | First viewer chosen by footage size | `moments.md`, complete or marked `pilot_only` |
| 4 Story | Director | `story.md`, or neutral facts while the Director is open |
| 5 Pilot | Director or two candidates, then Coordinator to render | **Approval 1** |
| 6 Edit | Same Director | `edit.json` with a full rough cut |
| 7 Polish | Same Director, then Coordinator to render | The finished `edit.json`, then a full preview |
| 8 Review | User, with optional Audience notes | **Approval 2** |
| 9 Master | Coordinator through the local Workshop, no model Task | **Approval 3** |

Read [stages](references/stages.md) before assigning work and [handoff](references/handoff.md) before writing any file. Give the Director [directing](references/directing.md). Read [capabilities](references/capabilities.md) for limits, graphics and failures.

For contract `1.4`, include the [observation instructions](references/handoff.md#observation-requests) in each media request. In Film Me, use `observe` for assigned sources, the Director's own edit or the Audience's one preview. Count only the images, text and sound a tool actually returns to that session. [Report gaps](references/capabilities.md#media-access) with the Pilot or preview. Keep working on independent cuts, but never submit or adopt an edit with an unresolved requirement.

The sections marked **resume only** apply to Runs that already record contract `1.0` to `1.3`. Never use their modes, permission commands or release records for a new film.

## Orca and the Workshop

Read the installed `orca-cli` and `orchestration` Skills first. They lead to the local executable and its current guide, including `orca skills get orchestration`. When that guide shows a different syntax, use the guide. Run Workshop commands from the video project's root with the Python its guide names.

```bash
orca orchestration run-current --environment local --full --json
orca orchestration run-create --environment local --objective "ONE_FILM_OBJECTIVE" --json

python -m workshop start --run RUN_ID PATH...
python -m workshop start --run NEW_RUN_ID --restart OLD_RUN_ID PATH...
python -m workshop task --run RUN_ID --file TASK_FILE

orca orchestration worker-start --environment local --run RUN_ID --worktree current \
  --task-title "TITLE" --agent AGENT --model MODEL --effort EFFORT --spec-file SPEC_FILE --json
orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file REQUEST_FILE --json
```

- Look at the current binding first and resolve a conflicting Run before creating one. One film uses one Run.
- `start` creates the film's record and opens the footage at the given paths. Use the Run ID that Orca returned. It takes no mode.
- `task` records an [assignment, its updates and its result](references/handoff.md#assignments). `workshop/README.md` defines the JSON file. Follow that guide for viewing, editing, previews and output as well.
- The Director uses `observe --edit` for range renders and `cue` for timing in Film Me, then hands in `edit.json`. The Coordinator records the result, waits for the Workshop to return `adopted: true` and only then runs the full `pilot` or `preview`. See [From edit to full render](references/handoff.md#from-edit-to-full-render).
- Only the Coordinator assigns work. Reconnect to an open request before making a new one. Send each request once and wait for Orca's native signal. Do not poll, nudge, resend or silently reassign.
- Open dependent work after a successful `worker_done` and after reading its output. Failure, partial work and silence are never success.
- Keep the chosen Director's session. [Send one follow-up](references/handoff.md#continue-the-same-director) per user decision, and let it run through to the finished `edit.json` for the next one.

## Approvals

1. **Pilot** fixes the Director and the direction for this film.
2. **Full preview** allows the Master of that exact revision.
3. **Final file** accepts that output as delivered and completes the film.

All three happen in chat, in the user's own words. If an answer could mean something else, ask once more and wait. Never record an approval the user did not give. An edit after a full preview makes a new revision and needs approval 2 again. A change of direction returns to approval 1. [Changed footage](references/handoff.md#source-versions) reopens only what depends on it.

## Boundaries

- Sources are read-only. Work and output stay inside the project. Earlier edits and renders are never overwritten.
- Send a model only the ranges, sound and words its work needs, never a whole folder at once.
- Extra cost, publishing, delivery outside the production and a change of model each need the user's explicit request.
- The film shows people as they were filmed. Hide a face, voice or place only where the user asks, as a [cut effect](references/handoff.md#cut-effects). A face that appears or slips out of tracking is no reason to stop an ordinary scene.
- Film Me uses location sound only. New graphic code runs only in the project's offline render VM.
- This repository holds no tests, evals, probes, preflight or QA scripts. Feature code contains no function that judges its own results. Such code must not return under another name, in film-me, in one-off commands or in CI, even when another Skill asks for TDD. People judge a film by watching and listening.
- When a tool fails, stop the affected work and report the exact step and error with secrets and personal details removed. Keep the last good files. Say plainly what nobody watched or heard.
