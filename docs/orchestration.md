# Assign work and reconnect a session

**English** · [한국어](orchestration.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.5.3

Use one Orca Run per film. The Coordinator records and sends assignments. Each worker writes only in its assigned folder.

<a id="start"></a>
<a id="assign-and-wait"></a>

## Run, Task, and Dispatch

1. Look for existing bindings with `run-current`. [Resume](recovery.md) outstanding work. For a new request, meet the [entry conditions](setup.md), create the Run and use `start --workflow v8` in Film Me.
2. Apply user limits before observing. Before assignment, record the initial request time and required moments and effects by profile with `action=brief`.
3. Use `action=assign` with a fresh Task ID, role, source revisions, ranges, instructions and output folder. Send once only on `send:true`. Bind the actual session, Dispatch and model settings with `action=update`.
4. Wait for Orca’s `worker_done`, then record actual outputs and evidence with `action=result`. The Coordinator renders only edits with `adopted:true`.

The Director writes `snapshot`, `placements` and `details` in `handoff.json` inside the assignment folder. Report the path and ID, changes, open issues and available usage in the completion message. The Coordinator lists the file in `outputs` and puts that ID in `result.handoff`. Hold adoption if the file disagrees with the current draft. Keep this separate from the inline alternative in the [task reference](https://github.com/soom-kang/film-me/blob/v1.5.3/workshop/BALANCED.md).

<a id="keep-the-same-director"></a>
<a id="continue-the-directors-session"></a>

## Keeping one Director session

Use the same `pair_id` and `common` for both Directors and separate `pilot/NAME` folders. Bind both sessions, provide identical moments and samples, then start both together. Adopt and check each output as soon as it is ready. Once both pass, show the anonymous copies and moment chart from `neutral` together.

For an optional 8–12 second `micro`, use the Director behind the base cut. Keep the chosen Director’s session after approval 1. Keep the other edit and private notes separate.

<a id="when-something-goes-wrong"></a>
<a id="resume-or-start-again"></a>
<a id="protect-the-footage"></a>
<a id="resume-only-film-me-contracts-1013"></a>

## Preventing duplicate sends

If a reply goes missing, look up the request with `task --run RUN_ID`. Never resend on `unknown`. Once one Pilot task has failed, retry that side once with the same evidence, a fresh ID and folder, and `retry_of` pointing to the failed request.

## Example handoff for `r02`

If the user wants a longer laugh in `r01`, give the original request and time range to the same Director. Revise the reaction and both joins under `revisions/r02/`. After adoption, show the full `balanced` cut and seek approval on the `conform` film and details together. Never transfer an earlier approval.

See the [handoff reference](../skills/film-flow/references/handoff.md) for command ownership and record formats.

## Keep reading

[Resume or restart](recovery.md) · [Workspace and records](https://github.com/soom-kang/film-me/blob/v1.5.3/docs/workspace.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.5.3/workshop/README.md)
