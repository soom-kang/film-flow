# Orchestration

English | [한국어](orchestration.ko.md) | [Documentation](README.md)

One film uses one Orca Run. Only the Coordinator assigns work, and dependent work opens after a successful `worker_done` and a reading of the output.

![Orca sessions and handoffs](figures/orchestration.svg)

[Diagram source](figures/orchestration.html)

## Keep the same Director

After your decision, the Coordinator sends the Director a neutral request to wait. The worker asks for its packet through Orca. The Coordinator compares Orca's session record with the original receipt, then releases files and your exact words only if the session matches.

If Orca reports `started_fresh` or the match is uncertain, nothing is released. You decide whether a new session may continue.

## Protect the footage

Running Orca locally can still send media to a model provider. Permission is specific to the material and the model. Uploads, publishing and paid calls need separate permission.

Pilot candidates and the Audience may open only their own inputs. If you restrict folders, the same enforced access boundary applies to every role covered by that restriction. A shared worktree does not isolate them. If the environment cannot enforce the boundary, work stops before media opens.

In a [protected project](film-me.md#what-the-protected-contract-adds), every role works behind an enforced boundary, including the Coordinator, Scout and named Director. No model session can open originals, the cache, private records or a file you have not allowed for it. The Coordinator requests Workshop actions by ID and receives IDs and states, never original paths. Only you and the local Workshop can look at originals. The same separation holds during review, follow-ups and handoffs. If the environment cannot enforce it, work stops before any media opens, and your permission does not replace it.

Each permission covers one role, model, session, purpose and exact file. It does not pass to a new session or a wider range. Copies, transcripts, stills and renders made from that file, including the Master, need their own permission record too. Receipts name the role, model and session that actually did the work and leave out original names and paths. Pilot candidates and the Audience never see those records.

## Ask the Workshop for graphics

When a protected project offers graphics, the Director leaves a request in its own folder and only the request ID travels to the Workshop. A local relay carries it, or the Coordinator passes on the same ID. This adds no Task or session, and the Coordinator does not judge the design.

The answer is an ID and a state. `ready` means the result is stored, not that it looks right. `held` means permission, isolation or support is missing. `failed` means a confirmed error. `unknown` means nobody can tell whether it finished, so the request is not sent again.

## When something goes wrong

| State | Response |
|---|---|
| Permission denied | Hold the work and ask you |
| Permission withdrawn in a protected project | Hold the file, its copies and everything made from it, including graphics |
| Optional effect unavailable | Tell the Director, who picks something else or leaves it out |
| Required effect unavailable | Hold that range and ask you |
| Protected material reached a model | Stop sharing, withdraw the permission, record what was exposed and tell you at once. Material already sent may not be recoverable |
| Picture or sound unavailable | Stop that Task and anything that depends on it |
| Partial result | Keep it and name the missing range |
| Confirmed tool error | Fix the cause, confirm the previous writer is released, then retry the same output operation once |
| No clear signal | Treat as unknown and avoid duplicate work |

In the hypothetical Hawaii film, a viewer may see the harbor but have no access to its sound. A transcript cannot replace hearing the talk and laugh, so the work stops and the gap is reported.

Error reports omit secrets and personal details. Each output operation gets only one retry, and a new attempt folder never resets that allowance. Further retries need your explicit approval.

See [capabilities.md](../skills/film-flow/references/capabilities.md) and [handoff.md](../skills/film-flow/references/handoff.md#continue-the-same-director).
