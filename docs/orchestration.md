# Keeping one film in one Run

**English** · [한국어](orchestration.ko.md) · [Guide](README.md) · [Home](../README.md)

A **Run** belongs to the Coordinator session that opened it. A **Task** is an assignment inside that Run and can span several stages. A **Dispatch** records how Orca sent it. You talk to the Coordinator in chat. This page explains what it does behind the conversation.

## Start

The Coordinator reads the installed `orca-cli` and `orchestration` Skills and the current `orca skills get orchestration` guide. It checks `run-current` and settles conflicting work before `run-create`. A worker with a live Task follows only its assignment. It cannot create a Run or assign the next Task.

A new Run starts only when Orca reports the Coordinator as `gpt-6.3-astra` at `xhigh`. If that cannot be read automatically, the Coordinator keeps your brief and explains which session is needed. It does not ask you for proof.

It then opens the film in the project’s Workshop, says once that scenes and sound needed for the edit may be sent to the production model providers, and begins. See [the Film Me commands](film-me.md#a-new-film-with-contract-14).

## Assign and wait

Only the Coordinator dispatches work. Each assignment holds a request ID, the worker’s session, its role, permitted intervals and [instructions for opening samples](../skills/film-flow/references/handoff.md#observation-requests). Workers use their own session tools after the Coordinator records the session. Restrictions you stated on folders, scenes, models or external transfer apply first.

Send once, wait for Orca’s native signal and read the result after a successful `worker_done` before starting dependent work. Avoid polling, nudging and duplicate assignments.

Each request also remembers the source and edit versions it used.

| When a result arrives | Response |
|---|---|
| Request ID, versions and worker still match | Check that required decisions are settled. Render the full cut only after Workshop adopts the finished edit. |
| A source or edit changed meanwhile | Mark the request expired. Do not apply the late result to the edit, cache or a decision |
| The changed work still needs doing | Assign it under a new ID after the old one has finished or been cancelled |
| Status is unknown | Hold it. Do not send a duplicate |

## Keep the same Director

Suppose you ask to keep the laugh and shorten the harbor view after it. The Coordinator sends your words to the same Director session that made the chosen Pilot. That Director changes the affected cuts, and unrelated scenes stay. If the session is gone, the Coordinator explains the situation. A change of the model you named needs your decision.

## When something goes wrong

| Signal | Response |
|---|---|
| An optional role is unavailable | Skip it and continue. |
| The required Director is unavailable | Prepare what can be done locally, then explain the limitation. |
| A path is ambiguous or unreadable | Ask about that path only. |
| Some files are unsupported or damaged | Leave them out and report how many. |
| A required scene is missing or nothing is usable | Ask for replacement footage. |
| A worker could not see or hear a range | Report the gap. If a required decision still lacks evidence after trying permitted alternatives, hold only the work that depends on it. |
| A source file changed | Recalculate the cuts that used it and show the affected Pilot or preview again. |
| A render fails | Keep finished files and resume from the failed work. Ask first if a retry costs extra. |
| A permission request is refused | Stop that work. Never reroute around a refusal. |

## Resume or start again

| You say | Response |
|---|---|
| “Carry on” | The original owner reconnects the film’s unfinished requests under its original version, contract and workspace. |
| “Make it again from the same footage” | Once the earlier request is finished or cancelled, a new Run opens under a new ID. Only source paths and direction notes carry over. |

A film with a waiting or running request does not start a second production. Another film may use the same folder. If ownership or a request’s status is uncertain, the Coordinator pauses before starting work.

[Handoff rules](../skills/film-flow/references/handoff.md) · [Limits and failures](../skills/film-flow/references/capabilities.md)

## Resume only: Film Me contracts 1.0–1.3

These steps continue a Run started before v1.4.0 with its [original Skill](https://github.com/soom-kang/film-flow/tree/v1.3.0/skills/film-flow). A **packet** there holds the instructions and permitted inputs for one recipient.

![Send a neutral request once, match the original session using Orca’s receipt, then release the user’s words with the new packet.](figures/orchestration.svg)

[View full size](figures/orchestration.svg) · [HTML source](figures/orchestration.html)

### Continue the Director’s session

1. Confirm the previous writer stopped, read the result and confirm isolation and permissions for the next revision. If Orca lacks a worker question and answer mechanism, stop before sending.
2. Send one neutral request to wait and ask for the packet. Include no feedback, footage, paths or film details.
3. When the worker asks, compare the session in Orca’s receipt with the original. A matching model or Dispatch alone proves nothing.
4. On a match, record current IDs. Answer within that Task with the authorized packet and the user’s exact words.

If the result is `started_fresh` or uncertain, release nothing. Ask whether to authorize a replacement, its scope and handoff. If approved in a protected project, revoke the old packet, issue fresh permissions and rebuild affected renders and graphics from the last approved Pilot or revision in a new folder.

### Protect the footage

Confirm each kind of material for each model. Film Me [Protected](setup.md#older-runs) requires isolation for every role, and a shared worktree cannot enforce it. Personal stays within verified sessions and the permissions recorded for this film. Workshop returns IDs, states or sanitized errors. Keep original names, paths, hold details and private content out of receipts. Record release IDs and hashes. Never expose the candidate map to either candidate or to the Audience.

| Signal | Response |
|---|---|
| Missing picture or sound | Record the missed range and stop dependent work. Keep partial results. |
| Permission denied or withdrawn | Stop. Hold the affected material and all derivatives. |
| Protected material reached a model | Stop sharing and approval, revoke access, record the exposure privately and notify the user immediately. Material already sent may be unrecoverable. |
| `ready` / `held` | A ready result still needs a human or creative decision. For a hold, resolve permission, isolation or missing support first. |
| `failed` / `unknown` | After a confirmed failure, fix the cause. Retry only the affected request with a new ID within the [retry limit](production.md#resume-only-v130-and-earlier). If status is unknown, keep the original ID and do not resend. |

Before resuming, the original owner compares `run.json` with live Task and Dispatch records, Workshop assignments, revocations, open requests and the next approval. Reconfirm the original mode, its permissions and Director continuity. Record requested and actual models, effort, session identity and any ranges nobody watched or heard.
