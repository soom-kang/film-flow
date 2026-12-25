# Assign work and reconnect a session

**English** · [한국어](orchestration.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Only the Coordinator creates an Orca Run, dispatches work, and reconnects interrupted handoffs. Under Film Flow v7 and Workshop contract `1.4`, workers follow only their assigned packet and never start a Run, assign work, or run full renders.

[Run, Task, and Dispatch](#run-task-and-dispatch) · [Keeping one Director session](#keeping-one-director-session) · [Preventing duplicate sends](#preventing-duplicate-sends) · [Example handoff for r02](#example-handoff-for-r02)

![The Coordinator sends once on send: true, waits for worker_done, and runs full renders only after adopted: true.](figures/orchestration.svg)

[Full size](figures/orchestration.svg) · [HTML source](figures/orchestration.html)

<a id="start"></a>
<a id="assign-and-wait"></a>

## Run, Task, and Dispatch

User chat settles footage, limits, three approvals, and cost-adding reassignments. Operator work runs separately through three Coordinator units.

- **Run** binds one film in Orca. The Coordinator checks `run-current`, resolves conflicting Runs, calls `run-create`, and runs `workshop start`.
- **Task** records an assignment via `workshop task`, binding request ID, session, role, cuts, instruction, and source and edit revisions.
- **Dispatch** (`DISPATCH_ID`) targets one worker session. Coordinator and Director stay separate even on one model, and Master uses no model Task.

```bash
orca orchestration run-current --environment local --full --json
python -m workshop task --run RUN_ID --file TASK_FILE
orca orchestration worker-start --environment local --run RUN_ID --worktree current \
  --task-title "TITLE" --agent AGENT --model MODEL --effort EFFORT --spec-file SPEC_FILE --json
orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file REQUEST_FILE --json
```

<a id="keep-the-same-director"></a>
<a id="continue-the-directors-session"></a>

## Keeping one Director session

Film Flow opens no session per stage. Once chosen, the Director keeps its `DISPATCH_ID` through Story, Edit, Polish, and revisions. After each chat decision, the Coordinator logs a Task and sends one follow-up to `dispatch:DISPATCH_ID` naming the approved Pilot or revision, exact user words, and `edit.json` as the stop. Before `moments.md` changes hands, the prior writer stops and the Coordinator logs the transfer. In comparisons, both Pilot candidates are assigned before either observes.

<a id="when-something-goes-wrong"></a>
<a id="resume-or-start-again"></a>
<a id="protect-the-footage"></a>

## Preventing duplicate sends

The Coordinator checks open requests first and dispatches once only when Workshop returns `send: true`.

| Open request | Coordinator action |
|---|---|
| Same ID, worker, and revisions | Reconnect without resending |
| Bound value changed | Mark expired, exclude late output, and assign a new ID after it finishes or cancels |
| State `unknown` | Stop, check status via Orca recovery guidance, and hold paired Pilot observation |
| Finished or cancelled | Assign under a new ID |

When Orca reports the worker, the Coordinator logs `update` in `TASK_FILE` with the actual session and Dispatch, separating requested and reported model values. It waits for `worker_done` without polling, nudging, resending, or silent reassignment. Failure, partial work, and silence never count as success. After `worker_done`, it verifies output and matching requirements, logs the result without setting `adopted`, and renders full `pilot` or `preview` output only on `adopted: true`.

## Example handoff for `r02`

1. In `revisions/r01/edit.json`, the Director placed the 4-second delayed-laugh clip `S001` `[10000, 14000)` at `[2000, 6000)`. After approving `r01`, the user asks in chat to hold the laugh longer.
2. Confirming `r01` finished, the Coordinator logs `assign` for `r02` via `workshop task` and stops unless Workshop returns `send: true`.
3. Using `DISPATCH_ID`, it sends one follow-up citing `r01`, exact user words, and `revisions/r02/edit.json`, logs `update`, and waits for `worker_done`. On `unknown`, it stops to verify status.
4. After `worker_done`, it checks `revisions/r02/edit.json`, logs the result, confirms `adopted: true`, and renders the `r02` full preview for fresh chat approval before local Master.

<a id="resume-only-film-me-contracts-1013"></a>

## Keep reading

[Resume or restart](recovery.md) · [Workspace and records](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.md)
