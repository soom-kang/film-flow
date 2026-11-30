---
name: film-flow
description: Use only when explicitly invoking /film-flow in Orca to plan, rough cut, refine and deliver a video with final captions, a render and an editable CapCut package for another Mac.
license: MIT
metadata:
  version: "0.1.0-beta.1"
argument-hint: "[영상 작업 요청 또는 기존 Run ID]"
disable-model-invocation: true
---

# Film Flow

Use [workflow.yaml](workflow.yaml) for provider, model, effort, ownership and limits. This is a user skill. Start from the selected Orca project's Opus coordinator chat. An assigned worker follows its live task packet. Questions and quoted commands do not launch a Run.

## Bind and plan

Use the installed Orca orchestration skill to resolve the session's executable and load its version-matched guide with `<orca-executable> skills get orchestration`. Use the execution host specified by that guide. Confirm the same selected workspace, accessible media and output directory in each session. Read applicable project instructions and use its existing editing tools, timeline format and style when available. Capture the Git baseline when applicable, and the existing source/output inventory. Keep source media and earlier cuts intact. Use new versioned outputs. Store Run records in the project's chosen location, defaulting to `docs/agent-runs/<unique-key>/`. Do not move real media or distribute it without authorization.

Before starting work confirm the coordinator is Claude Opus 5.5 xhigh. Use actual session/launch evidence. Do not run at another model or effort. A hidden value is unknown until verified. In one Orca Run the coordinator plans inline: record Run ID, brief, model/effort and evidence, input media, target audience, story, cut rhythm, effect direction, protected subjects vs. bystanders, caption language, delivery formats and acceptance criteria. Reuse the user's approved scope. Ask about a missing decision only if it materially changes the cut or whom to protect.

## Sequential edit and handoff

Start each role on the correct worktree when its inputs are ready. Read the relevant [editor instructions](references/stages.md). Send a self-contained task packet with the actual Run, role, absolute input/output paths and version, authorized scope, acceptance checks, expected next signal and location for the handoff. Substitute the provider/model/effort from the relevant YAML block:

```text
ORCA orchestration worker-start --spec-file <packet> --worktree current --agent <provider> --model <model> --effort <effort> --json
```

Use the host selector required by the installed guide. Record each actual Task/Dispatch, requested and effective model/effort, and available session/turn evidence. A mismatch stops that stage. Identify claims based only on launch settings. Never create a duplicate launch when its receipt is uncertain.

1. Opus medium builds the full creative rough cut. Apply the planned cuts, music, transitions, visual effects and varied styled captions. Leave all blur and mosaic work to Astra. Hand off the playable rough render, editable timeline with caption effects intact, and timecodes for subjects or shots needing protection.
2. Astra xhigh refines the whole cut, including the timing and legibility of Opus's effects and styled captions. Apply blur and mosaic, and generate a separate set of plain dialogue cues from the edited audio. Deliver the editable fine timeline, plain timed cues, review render and evidence for mask coverage and both visible caption boundaries.
3. Sol xhigh independently reviews the render, handles small local finishing edits and owns final delivery. Return complex revisions, material masking defects and speech-sync defects to the original Astra worker in one timecoded handoff. Suspend Sol's edits until Astra returns the revised timeline and review render. Sol then rechecks the affected sections and generates the CapCut project, final SRT from the plain cues, and final video from that revision. Verify the same Run and model/effort on each follow-up.

Sol also delivers a versioned transfer ZIP for another Mac. Follow the [Mac packaging and restore checks](references/mac-handoff.md) after the last accepted revision, including any return from Astra. Record the ZIP path, SHA-256 and separate results for an isolated restore and an actual receiving Mac in the delivery review.

Only one editor may write at a time. Follow native worker settlement and release semantics. A handoff identifies timeline version, media dependencies, editable source, playable render, changes and open timecodes. Use the approved timeline and frame rate as the common timebase. Verify artifacts before accepting a stage. The coordinator does not make edits on behalf of a worker.

Record the workflow version in each new Run's brief. Resume an existing Run from its recorded brief, role assignments and remaining return count.

## Close or resume

Sol reports per-deliverable PASS/FAIL/BLOCKED, evidence, remaining work and an actionable next prompt where needed. Only accept a complete Run after actual outputs and required rechecks are confirmed. Missing sources, quota, unavailable tools and failed renders checkpoint the original Run at the last verified version. A timeout is not a quota or permission to switch roles. On resume verify current ownership, active workers, original flow contract and approved scope. For a historical Claude Flow Run, use its recorded role policy and locally archived instructions. If the original contract is unavailable, checkpoint the Run and report the missing input. Obtain explicit approval for publishing, uploading real footage, pushing or deploying.

Example: `/film-flow 인터뷰 영상을 편집하고 행인의 얼굴 가림과 대사 자막 양쪽 경계를 검수한 뒤 CapCut 프로젝트, SRT와 MP4를 전달해 주세요.`
