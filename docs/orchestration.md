# Keeping one film in one Run

**English** · [한국어](orchestration.ko.md) · [Guide](README.md) · [Home](../README.md)

A **Run** belongs to the Coordinator session that opened it. A **Task** is an assignment inside that Run and can span several stages. A **Dispatch** records how Orca sent it. A **packet** holds the instructions and permitted inputs for one recipient.

![Send a neutral request once, match the original session using Orca’s receipt, then release the user’s words with the new packet.](figures/orchestration.svg)

[View full size](figures/orchestration.svg) · [HTML source](figures/orchestration.html)

## Start and wait

Read the installed `orca-cli` and `orchestration` Skills and the current `orca skills get orchestration` guide. The Coordinator checks `run-current` and resolves conflicting work before `run-create`. A worker with a live Task follows only its packet. It cannot create a Run or assign the next Task.

Only the Coordinator dispatches work. Send once, wait for Orca’s native signal and read the result after a successful `worker_done` before starting dependent work. Avoid polling, nudging and duplicate assignments. Record requested and actual models, effort, session identity, ranges watched and heard and any gaps. Keep tokens, work time and waiting time separate. Use `unknown` for missing values.

## Keep the same Director

Suppose you ask to keep the laugh in `r02`.

1. Confirm the previous writer stopped, read the result and confirm isolation and permissions for the next revision. If Orca lacks a worker question and answer mechanism, stop before sending.
2. Send one neutral request to wait and ask for the packet. Include no feedback, footage, paths or film details.
3. When the worker asks, compare the session in Orca’s receipt with the original. A matching model or Dispatch alone proves nothing.
4. On a match, record current IDs. Answer within that Task with the authorized packet and your exact words. This one follow-up covers work through the next decision.

If the result is `started_fresh` or uncertain, release nothing. Stop and ask whether to authorize a replacement, its scope and handoff. If you approve the replacement in a protected project, revoke the old packet, issue fresh permissions and rebuild affected renders and graphics from the last approved Pilot or revision in a new folder.

## Protect the footage

A local Orca session can still send input to a provider. Confirm each kind of material for each model. Restrict blind roles to their own inputs and enforce any folder limits in the Brief. Film Me [Protected](setup.md) requires isolation for every role. A shared worktree cannot enforce it. Personal requires risk acceptance, verified sessions and scoped permissions for this film.

A [Workshop request](../skills/film-flow/references/handoff.md#workshop-requests) stays inside the Director’s Task. For a graphic, a local relay or the Coordinator passes on the request ID. For a range, it passes on permitted values such as the revision and time interval. If neither relay works, hold the request. The Coordinator cannot open an excerpt released only to the Director.

Workshop returns IDs, states or sanitized errors. Keep original names, paths, hold details and private content out of receipts. Record release IDs and hashes. Never expose the candidate map to either candidate or to the Audience.

## When something goes wrong

| Signal | Response |
|---|---|
| Missing picture or sound | Record the missed range and stop dependent work. Keep partial results. Text alone cannot establish the sound of the laugh. |
| Permission denied or withdrawn | Stop. Hold the affected material and all derivatives. Never reroute around a refusal. |
| Protected material reached a model | Stop sharing and approval, revoke access, record the exposure privately and notify the user immediately. Material already sent may be unrecoverable. |
| `ready` / `held` | A ready result still needs a human or creative decision. For a hold, resolve permission, isolation or missing support first. |
| `failed` / `unknown` | After a confirmed failure, fix the cause. Retry only the affected request with a new ID within the [retry limit](production.md). If status is unknown, keep the original ID and do not resend. |

## Resume

The original owner compares `run.json` with live Task and Dispatch records, current Workshop assignments, revocations, open requests and the next approval. Keep the original versions and workspace. Reconfirm the original mode, its permissions and Director continuity. If ownership, a request or a writer’s status is uncertain, pause before starting work.

[Handoff and recovery](../skills/film-flow/references/handoff.md) · [Permissions and failures](../skills/film-flow/references/capabilities.md)
