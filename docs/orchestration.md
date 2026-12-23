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

## When something goes wrong

| State | Response |
|---|---|
| Permission denied | Hold the work and ask you |
| Picture or sound unavailable | Stop that Task and anything that depends on it |
| Partial result | Keep it and name the missing range |
| Confirmed tool error | Fix the cause, confirm the previous writer is released, then retry the same output operation once |
| No clear signal | Treat as unknown and avoid duplicate work |

In the hypothetical Hawaii film, a viewer may see the harbor but have no access to its sound. A transcript cannot replace hearing the talk and laugh, so the work stops and the gap is reported.

Error reports omit secrets and personal details. Each output operation gets only one retry, and a new attempt folder never resets that allowance. Further retries need your explicit approval.

See [capabilities.md](../skills/film-flow/references/capabilities.md) and [handoff.md](../skills/film-flow/references/handoff.md#continue-the-same-director).
