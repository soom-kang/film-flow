---
name: film-flow
description: >-
  Direct travel and everyday vlogs from raw footage to an approved master through Orca, with one
  Director, optional footage scouting, a separate Audience and three user approvals. Use only
  when the user explicitly invokes /film-flow or $film-flow.
license: MIT
disable-model-invocation: true
metadata:
  version: "1.3.0"
---

# Film Flow v7

One film has one Director, who carries story, edit and finish in a single session. Film Flow supplies the direction and the handoff rules. The video project supplies the editing tools through its Workshop. This Skill does not install software or render video by itself.

## Enter

1. A session that already holds a live Film Flow Task follows only its own scoped request and packet, and skips this section. It never creates a Run, assigns work or schedules the next step.
2. Questions, design talk and Brief scoping create no Run. Settle the Brief in conversation before binding anything. See [Brief](references/stages.md#1-brief).
3. To continue an existing v7 Run, its original owner follows [Resume](references/handoff.md#resume) and creates no new Run. Keep the founding Orca Coordinator session, workspace, Skill, Workshop and mode. Leave 1.0.0, 1.1.0 and 1.2.0 Runs on their original versions without adding a mode.
4. Start a new Run only when every condition below holds.
   - The [actual session](references/capabilities.md#verify-sessions) matches the Coordinator in the table below, and the active global instructions name the same owner. Global instructions that still name `gpt-6.2-astra` block new v7 Runs.
   - The selected project has a `workshop/README.md` that covers the [required actions](references/capabilities.md#before-a-new-run).
   - The user has settled media permission, read and write scope, allowed models, deliverables and limits.
   - For a [protected project](references/capabilities.md#protected-projects), match the declared versions and settle the mode. Film Me v1.3.0 uses workflow v7, contract `1.3`, engine `5`. **Protected is the default.** In Protected, confirm [enforced isolation](references/capabilities.md#evidence-for-the-boundary) by hand for every role including this session. If it is unavailable, stay at the Brief.
   - Only for a new Film Me Run, the user may explicitly choose [Personal](references/capabilities.md#personal) and accept the shared environment risks and scope in place of enforced isolation. Never switch automatically. A project without a contract keeps its usual rules.
5. If a condition is missing, refused or cannot be confirmed, name it and stop. Leave global instructions, installed copies and older tools untouched.
6. Continue a v3 to v6 Run only in its original environment with its original version.

## Roles and models

This table is the only source for model and effort. Record the requested values and the verified values separately, including the source of each verification.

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

Coordinator and Director are separate sessions even when they use the same model. A small film with a named Director uses three sessions. Large footage adds a Scout. An open Director choice adds one more candidate. No other model joins by default.

An open choice always compares exactly one Astra Director with one Opus Director, never two of the same. If a listed model or effort is unavailable, or Orca reports a different one, stop that role and ask the user. Do not substitute silently.

## Stages

| Stage | Owner | Ends with |
|---|---|---|
| 1 Brief | Coordinator | Complete `brief.md` |
| 2 Ingest | Workshop, no model judgement | Proxies and `sources.json` |
| 3 Discover | First viewer chosen by footage size | `moments.md`, complete or marked `pilot_only` |
| 4 Story | Director | `story.md`, or neutral facts while the Director is open |
| 5 Pilot | Director or two candidates | **Approval 1** |
| 6 Edit | Same Director | `edit.json` and a full rough cut |
| 7 Polish | Same Director | `preview.mp4`, watched in full by the Director |
| 8 Review | Audience and user, same preview | **Approval 2** |
| 9 Master | Coordinator through the local Workshop, no model Task | **Approval 3** |

In this Skill, “protected project” covers both Film Me modes. Protected requires enforced role isolation. Personal uses scoped packets on a shared account. Read [stages](references/stages.md) before assigning work and [handoff](references/handoff.md) before writing any file. Give the Director [directing](references/directing.md). Read [capabilities](references/capabilities.md) before sharing media or when something fails. When `run.json` records a `workshop_contract`, also apply the [protected stage conditions](references/stages.md#protected-projects).

Some protected projects let the Director choose or draw graphics and scene effects. Offer these [project graphics](references/capabilities.md#project-graphics) only when the Workshop guide supports them, and only to a named Director or to the chosen Director after approval 1. Never mention them to a blind role. They add no role, session or approval. The Director may leave out or replace an optional effect. When an effect the Brief requires cannot be made, including when tracking fails, hold that range for the user's decision.

## Orca

Read the installed `orca-cli` and `orchestration` Skills first. They are discovery stubs that lead to the local executable and its current guide, including `orca skills get orchestration`. When that guide shows a different syntax, use the guide.

```bash
orca orchestration run-current --environment local --full --json
orca orchestration run-create --environment local --objective "ONE_FILM_OBJECTIVE" --json
orca orchestration worker-start --environment local --run RUN_ID --worktree current \
  --task-title "TITLE" --agent AGENT --model MODEL --effort EFFORT --spec-file SPEC_FILE --json
orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file NEUTRAL_REQUEST_FILE --json
```

- Look at the current binding first. Resolve a conflicting Run before creating one. One film uses one Run.
- `--worktree current` shares files. Apply the [access boundary](references/capabilities.md#access-boundary) for the chosen route. Record the actual Orca Run ID, owner session ID and contract fields in [run.json](references/handoff.md#run-record). In Personal, follow [Personal handoff](references/handoff.md#personal-handoff) from user start through withdrawal. Start each worker with a neutral wait request only.
- Only the Coordinator assigns work. Send each request once and wait for Orca's native signal. Do not poll, nudge, resend or silently reassign. A Director's [Workshop request](references/handoff.md#workshop-requests) stays inside its current Task and is not a new assignment.
- Open dependent work after a successful `worker_done` and after reading its output. Failure, partial work and silence are never success.
- Keep the chosen Director's session. Send one follow-up per user decision or revision, and let it cover every stage up to the next user decision. The send is only a neutral request to wait. Release files, media, writes and the user's words after the session is confirmed, as described in [Continue the same Director](references/handoff.md#continue-the-same-director).

## Approvals

1. **Pilot** fixes the Director and the direction for this film.
2. **Full preview** allows the Master of that exact revision, made from the source versions bound to it.
3. **Final file** accepts one Run, revision, attempt and path as delivered. In a protected project, the user must first [watch and hear that exact file in full](references/stages.md#9-master).

Media permissions never count as film approvals. An unclear answer is not approval. Ask again and wait. Until a full preview is made, edits stay in the same revision. After that, an edit change or a changed [source version](references/handoff.md#source-versions) needs a new revision and approval 2 again. A change of direction returns to approval 1. Saving a graphic for another film is a [separate decision](references/capabilities.md#reuse-and-withdrawal-of-graphics) that none of these approvals includes.

## Boundaries

- Sources are read-only. Work and output stay inside the project. Earlier edits and renders are never overwritten.
- Paid calls, uploads, publishing and sharing outside the project each need their own explicit permission. In a protected project, the only outbound connection is a model session's own link to its approved model destination. Session tools, the renderer and the Workshop must never use the network. Personal cannot enforce these limits. Only the user and the local Workshop may open originals. Film Me adds no music or sound effects.
- This repository holds no tests, evals, probes, preflight or QA scripts. Feature code contains no function that judges its own results. Such code must not return under another name, in film-me, in one-off commands or in CI, even when another Skill asks for TDD. People judge a film by watching and listening.
- When a tool fails, stop the affected work and report the exact step and error with secrets and personal details removed. Never write a secret to a report, record or log. State every range that nobody watched or heard.
