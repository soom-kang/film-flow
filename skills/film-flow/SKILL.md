---
name: film-flow
description: Run a supervised video edit or a portable CapCut handoff when the user explicitly invokes /film-flow or $film-flow in Orca.
license: MIT
metadata:
  version: "0.2.0"
argument-hint: "[영상 작업 요청 또는 기존 Run ID]"
disable-model-invocation: true
---

# Film Flow

## Resolve the invocation

Apply [mode precedence](references/modes.md) before binding a new creative Run. Read the installed [release flags](release.json) for new Runs. A missing or invalid v6 authorization stops an explicit v6 request. Never reinterpret it as a v4 request. Preserve live packets and existing Runs first. For v6 resume, require its original owner, workspace, verified contract snapshot, active permissions and journal. Use the matching archived checkout and original checker for historical v4/v5 Runs. A bundled legacy name alone cannot establish a match.

For an authorized v6 Run, keep the owner, confinement and native orchestration rules below. Apply [v6 entry checks](references/local-checks.md#v6) before Run creation, [role settings](references/model-routing.md), [capability evidence](references/capabilities.md) and [v6 stages](references/stages.md#v6) in place of v4 planning, render and return limits. Only Quality First permits two approved versions of one scene. Never render two full films for selection.

For new creative edits use Balanced when enabled, otherwise v4. Quality First requires an explicit request and both flags. Select [v5-experiment](references/experiment.md) only if the current request explicitly opts in, has a verifiable approval reference and matches its authorized project or fixture exactly. Otherwise record the missing condition and stop that experiment. The same verified Astra 6.2 xhigh owner and native binding rules apply. A version choice never authorizes media sharing or paid calls.

1. **Live Orca Task/Dispatch.** Follow your native worker packet, its Run, workspace, model, write scope and reporting instructions. Workers do not schedule.
2. **Resume.** Read the recorded Run ID, workflow version, owner session, workspace, active Dispatches, accepted revision and remaining correction allowance before any mutation. Use the pinned revision. For the original v4 use the [archived contract](references/legacy/v4/contract.md). For v3 use the bundled [v3 contract](references/legacy/v3/contract.md) in its original Opus-owned Run. For an earlier version use its recorded contract or matching local archive. Historical Claude Flow installations may have `~/.agents/skills/claude-flow/legacy-entry.md`. Checkpoint if the matching contract or owner cannot be recovered. Never reinterpret a prior Run as v4.
3. **New explicit invocation in the selected Orca project.** Use the version selected above. Verify project/workspace and current **Codex GPT-6.2 Astra xhigh** session through trusted Orca/provider session evidence. Requested identity, environment hints and a fresh worker receipt alone do not establish the current owner's identity. A question, quoted example or ordinary shell invocation does not start a Run. If the required owner cannot be established, report the missing evidence and preserve state.

For a new folder-confined request, apply the [pre-media gate](references/local-checks.md#write-scope) before binding a Run, inspecting footage or starting workers. Stop on BLOCKED. Never downgrade to unconfined work.

## Bind one Run

Resolve the Orca executable using the installed discovery stub and read its version-matched `orca skills get orchestration` guide. In the verified owner session inspect the current binding before creating anything, create once for the new request, then verify the same returned ID from the **same session**. Reconcile an unexpected existing binding before creating or assigning work. The same verified Astra coordinator accepts artifacts and owns orchestration throughout.

```sh
orca orchestration run-current --environment local --full --json
orca orchestration run-create --environment local --objective "<user objective>" --json
orca orchestration run-current --environment local --full --json
```

Keep the Run brief, receipts, approvals and results outside the candidate inputs, using the project's evidence location or `docs/agent-runs/<unique-key>/`. Record the original request, permitted media and destinations, requested deliverables, style/protection criteria, baseline, version and Run/owner identity. Preserve existing cuts and source media. Use versioned paths for new work. Read project-specific rules and editing conventions.

## Choose work and assign it

Record this checkout revision and workflow digest for new Runs. Keep v4 roles for v4 and comparison arms through 2. Before dispatch, compare requested settings with the [local checks](references/local-checks.md#dispatch) and verify actual settings on receipt. A refusal stops that dispatch. For folder-confined work require the [write scope check](references/local-checks.md#write-scope) before launch and on return. Put the canonical task and scratch paths and the no-global-temp rule in every worker packet. For repeated source, planning or review inputs use the [neutral handoff](references/local-checks.md#neutral-handoff) within the same Run. Freeze observable brief criteria before planning. [Check one cut list and only disputed alternatives](references/local-checks.md#first-cut) inside planning. Render only the selected list except for the authorized Quality First core pair. Before requesting changes or replacing a candidate use [revision decisions](references/review.md#revision-decisions). For new cuts use [plan checks](references/local-checks.md#picture) before rendering and [scoped checks](references/local-checks.md#recheck) for revisions. Read only the applicable section. These checks run inside existing roles.

Read [workflow-v6.json](workflow-v6.json) for v6 or [workflow.yaml](workflow.yaml) for v4 role and effort defaults and the [stage contracts](references/stages.md) for acceptance evidence. Choose Tasks from the request and current artifacts. A new creative cut normally needs a creative plan, rough cut, Picture Lock, applicable precision work, technical checks, independent direction review and finishing. Reuse an applicable approved plan when its scope and identity are verified. New or changed creative direction still requires independent Opus review. A technical-only repack of an approved project can use Codex alone once the approved picture and audio are proven identical. Honor explicitly required stages.

The coordinator verifies each predecessor's actual handoff before dispatch. Scope each packet to its Run, lock/candidate ID, inputs, permissions, output directory, expected files, acceptance checks, requested model/effort and next signal. Create native Tasks with dependencies and start **fresh** workers on ready, accepted inputs. Examples for local placement:

```sh
orca orchestration task-create --environment local --run <run> --spec-file <packet> --json
orca orchestration task-create --environment local --run <run> --spec-file <dependent-packet> --deps '["<task-id>"]' --json
orca orchestration task-list --environment local --run <run> --ready --brief --json
orca orchestration worker-start --environment local --run <run> --task <task> --worktree current --agent codex --model gpt-6.2-sol --effort high --json
```

Select the provider, model and effort for the actual role, e.g. `--agent claude --model claude-opus-5-5 --effort high` for a fresh Opus reviewer. A reused terminal does not establish the requested configuration. Record Run/Task/Dispatch, worker origin and provider session, effective model/effort and source where exposed. Keep requested launch configuration and unknown effective values separate. Record selection reasons, Opus invocation counts, artifacts actually examined and time/token usage when available. A mismatch or missing required identity evidence leaves that role open.

## Coordinate writes and recovery

- Give one editor at a time write access to the timeline, CapCut library (including autosave), shared media and mutable caches. Parallelize read-only work on immutable inputs and independently written assets with disjoint outputs/caches. Check actual settlement and writer release before reassigning. Freeze the rendering timeline and fingerprint the actual handoff files.
- Issue each mutation once and retain its receipt. For an uncertain start, inspect the request on its owning runtime (locally `orca orchestration request-show --environment local --request <request-id> --json`), reconcile the corresponding Task and Dispatch, and follow the installed guide's receipt/recovery instruction. Reuse the same ID and payload only when replay is prescribed. Unknown liveness holds that write scope. Do not launch a substitute Run or worker.
- A required provider's quota, missing media or inaccessible review evidence opens the affected gate. Continue independent, authorized local work, including generating and preserving requested candidate files that can be produced safely. Record their candidate IDs and provisional status. Hold dependent approvals, publication and final acceptance in the same Run. Timeout alone does not establish a quota failure.
- Wait for native worker signals and process their handoffs. Neither a ready Task nor `worker_done` certifies a successful edit. Keep owner, active scopes, receipts, lock/revision IDs, candidate hashes, accepted files, review and return counts, open timecodes and next actions in the Run evidence. Publish, upload real footage or send a package only within the user's explicit authorization.

## Deliver or checkpoint

Sol produces the editable project, dialogue SRT, requested render and [portable Mac package](references/mac-handoff.md) from the accepted revision. Preserve authorized local outputs even if a sensory or device check remains open. Astra reports each artifact's path and digest, its candidate, each check's result (PASS, FAIL, BLOCKED or NOT_RUN), evidence and any next action. Record relocated ZIP restore, native CapCut editing/playback, actual listening and receiving-Mac results separately. Close only when the requested outputs and required acceptance checks are satisfied.

Example: `/film-flow Edit this interview, mosaic the marked passerby, and deliver the editable CapCut project, dialogue SRT and film.`
