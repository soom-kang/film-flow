# Assign work and reconnect a session

**Local 1.6.0 · new Runs only.** Use the paired source trees, workflow v8, engine 7 and palette 4. From Film Me run `.venv/bin/python -m workshop session --inherit` in the actual Orca Codex main chat before creation. Require supported=true, the same workspace and matching entry rules. Inherit the verified model and effort within host policy. Keep the original owner and versions for existing Runs. The 1.6 sections override earlier setup, listening and delivery rules.

**English** · [한국어](orchestration.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.6.0

Use one Orca Run per film. The Coordinator records and sends assignments. Each worker writes only in its assigned folder.

<a id="start"></a>
<a id="assign-and-wait"></a>

## Run, Task, and Dispatch

1. Look for existing bindings with `run-current`. [Resume](recovery.md) outstanding work. For a new request, meet the [entry conditions](setup.md), create the Run and use `start --workflow v8` in Film Me.
2. Apply user limits before observing. Before assignment, record the initial request time and required moments and effects by profile with `action=brief`.
3. Use `action=assign` with a fresh Task ID, role, source revisions, ranges, instructions and output folder. Send once only on `send:true`. Bind the actual session, Dispatch and model settings with `action=update`.
4. Wait for Orca’s `worker_done`, then record actual outputs and evidence with `action=result`. The Coordinator renders only edits with `adopted:true`.

The Director writes `snapshot`, `placements`, `details`, `visits` and `beats` in `handoff.json` inside the assignment folder. Report the path and ID, changes, open issues and available usage in the completion message. The Coordinator lists `story.md` and `handoff.json` in `outputs` and puts that ID in `result.handoff`. Hold adoption if the file disagrees with the current draft. Earlier versions retain their inline option in the [task reference](https://github.com/soom-kang/film-me/blob/v1.6.0/workshop/BALANCED.md).

<a id="keep-the-same-director"></a>
<a id="continue-the-directors-session"></a>

## What to include in the assignment

Give each role the allowed evidence and a concrete question in the [role request](../skills/film-flow/references/handoff.md#packets). The Scout locates delayed reactions and actions that establish arrival. Close look narrows down brief moments that could change the meaning. Ask both Directors to show spoken emphasis and motion, a reaction and return from zoom, and a [moving arrival heading followed by a fixed pin](directing.md#kinetic-type) in the same event. Leave words and timing to each candidate. Keep the full episode title out of the Pilots. After initial observation and before assigning both Pilots, require `diary` for both given a grounded speaker and speech gap, `reaction` for both given an expression change, gesture or object. Put the shared moment ID and cue in `target` and what to check in `evidence`. Use `reaction_kind` only on `reaction` for a mandatory kind. Explain unsupported defaults and hold unmet explicit obligations.

The Director notes the role, item ID, edit interval and action that cues each key line in `story.md`. Record the diary speaker, reaction target and return. Map requirements and shared moments to their cuts in `placements`. After Approval 1 the same Director links teaser and payoff times and the purpose and source of each diary line. The Coordinator checks the main title and any subtitle separately on the title shot. After [output checks](production.md#story-checks), ask the optional Audience for times and reasons they lost the thread in the first full preview. Withhold internal notes and sources.

## Keeping one Director session

Use the same `pair_id` and `common` for both Directors and separate `pilot/NAME` folders. Bind both sessions, provide identical moments and samples, then start both edits when `listen_status` is ready for each task. Adopt and check each output as soon as it is ready. Once both pass, compare both anonymous copies from `neutral` against the moment chart, then show them together.

For an optional 8–12 second `micro`, use the Director behind the base cut. Keep the chosen Director’s session after approval 1. Keep the other edit and private notes separate.

<a id="when-something-goes-wrong"></a>
<a id="resume-or-start-again"></a>
<a id="protect-the-footage"></a>
<a id="resume-only-film-me-contracts-1013"></a>

## Preventing duplicate sends

If a reply goes missing, look up the request with `task --run RUN_ID`. Never resend on `unknown`. For a failed first Pilot or an editorial defect discovered after adoption, allow one same-evidence correction by that Director before the anonymous pair exists. Use [Pilot repair](../skills/film-flow/references/handoff.md#pilot-repair) with a fresh `pilot/NAME` and task ID, setting `retry_of` to the original Workshop task ID. Hold comparison if the pair exists or that retry is spent.

## Example handoff for `r02`

If the user wants a longer laugh in `r01`, give the original request and time range to the same Director. Revise the reaction and both joins under `revisions/r02/`. After adoption, show the full `balanced` cut and seek approval on the `conform` film and details together. Never transfer an earlier approval.

See the [handoff reference](../skills/film-flow/references/handoff.md) for command ownership and record formats.

## Keep reading

[Resume or restart](recovery.md) · [Workspace and records](https://github.com/soom-kang/film-me/blob/v1.6.0/docs/workspace.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.6.0/workshop/README.md)

## Contract 1.6

Involve the Coordinator for permissions, return matching, quota, adoption, handoff, output and decisions. Avoid polling. [Integration](../skills/film-flow/SKILL.md)
