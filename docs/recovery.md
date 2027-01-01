# When to wait, resume or remake a film

**English** · [한국어](recovery.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.7.0

Read the original Run record before deciding. Keep the same owner session, workspace, workflow, Skill, Workshop contract, engine and selected Director. Never change a version number, rewrite a freeze marker or import an earlier approval.

<a id="story-scope"></a>

## Recovery in 1.5.7

On source or permission changes revisit affected observation, listening, editing and output checks. Keep the same writer for an open assignment. Follow the replacement rules below for a closed Pilot. After approval 1 route type, pin, story and audio changes to a new full revision by the same Director. Keep mask-only recovery within its permitted scope. Preserve successful work and resume at a failed output when the edit remains valid. Inspect and hear each reassembled join in that file.

## Resume or restart

| Situation | Coordinator action |
|---|---|
| v8 · 1.7.0 | Resume contract 1.7 with the original owner, session, workspace, permissions and listening policy. Preserve the selected Director and reopen only pending work. |
| v8 · 1.6.0 | Resume contract 1.6 with the original owner, session, workspace, permissions and listening policy. Preserve the selected Director and reopen only pending work. |
| v8 · 1.5.x | Use its original 1.5.0, 1.5.1, 1.5.2, 1.5.3, 1.5.4, 1.5.5, 1.5.6 or 1.5.7 installation, contract 1.5 and engine 7. Read `task --run ID` and current Orca state first. Preserve the recorded Brief and sound selection |
| v7 on 1.4.0 or 1.4.1 | Resume using its exact original installation, contract 1.4 and engine 6. Retain its original 30 fps and Pilot rules |
| Earlier contracts | Preserve the original environment, releases and permissions. Keep the recorded 1.3 personal or protected mode. Never add a mode to 1.0–1.2 |
| Missing or conflicting owner, version or seal | Stop before touching the film. Recover the matching installation and original record |
| Explicit remake after completion or cancellation | Use a new Run ID and authorized footage. Only direction notes may carry over. No approvals, mask exceptions or permissions transfer |

For an authorized v8 remake in a supported environment only, the Coordinator uses `.venv/bin/python -m workshop start --workflow v8 --run NEW_ID --restart OLD_ID PATH...` at the Film Me root. No remake while a previous request is open or unresolved.

For a benchmark-only baseline keep the earlier Run’s records and outputs intact. Obtain new permissions, listening evidence and decisions for the new film. Report mismatches and missing data when the [phases or accounting rules](workflow.md#story-scope) differ.

## Recover a request

Send once on `send: true` only. Reconnect matching work. On an unclear receipt or `unknown`, check the original request through Orca recovery. Never resend, poll, or silently replace a worker. A fresh session cannot prove continuity. Ignore expired responses.

For a closed Pilot failure or an editorial defect found after adoption, check [single-side replacement](../skills/film-flow/references/handoff.md#pilot-repair). Allow one replacement on unchanged evidence before the anonymous pair exists. Keep the assignment when repairing a transient tool error to render the same edit.

For new v8 actions, 0 `ready` covers only that operation. Correct syntax on usage error 1. Resolve missing evidence on 2 `review`. Keep permission, unsupported format and invalid decision errors at 3 `blocked`. A confirmed execution error returns 4 `failed`, including permanent errors. Only a repaired transient local failure on a valid request allows one retry. Status 5 `unknown` holds duplicate work. Preserve earlier files and report sanitized errors.

## Resume a survey

If a source changes during issuance or a page check, Workshop reports `source_changed` even before the register updates. With `replan_required:true`, keep `completed_count`, discard the cursor and check the revision, assignment and permissions. Workshop withholds the old paths.

After a temporary read error, retain `completed` and first-page `skipped`. If permissions and inputs still match, use the same cursor with the failed `offset` for issuance or `page_offset` for `phase:page_check`. For a persistent gap at the end of a sound track, follow the [sound-tail procedure](../skills/film-flow/references/handoff.md#sound-tails) before editing.

## Recover a mask or output

- In a new balanced revision the same Director may request `reuse_faces` from the latest adopted edit. Each reused source revision needs identical explicit picture grants in both assignments, matching frames and mask conditions. A `base` grant alone does not qualify. If none match, omit `reuse_faces` and provide current evidence. Recheck changed cuts, mask coverage across the new edit and the actual output. Only custom compositions touching a cut restrict that cut's reuse. Matching automatic selectors can rebind locally. On `analysis_refresh_required` update the affected selector and inspect it again. For long lists, use `task --run ID --analysis BASIS --pending --compact` for cuts by reason. Replace `--compact` with `--cuts CUT ...` to inspect details.
- On FFmpeg error 244 in a long ordinary picture segment, Workshop tries shorter pieces once internally. Keep the edit intact. On success inspect the joins in `recovered_segments` in the actual output. On failure record the interval and error. Check Master joins in the attempt record too.

- A 540p manual check cannot cover 360p. On `mask_check_required` keep the checked size or use a new balanced revision and check that height at 25 fps.
- For `temporary_mask` or `track_rebind_required` during conform, ask the same Director for a new conform revision changing masks only. Inspect the 720p results at 25 fps, reconfirm detail ranges and inspect the frozen masks in actual 1080p details and Master. A changed crop, sound or cut requires a new balanced revision.
- A changed source or withdrawn permission holds dependent work. Recheck the affected evidence and approvals. Encoding alone may use a new attempt on the same valid approval 2. Withhold the latest successful file's path until [Master review](../skills/film-flow/references/stages.md#9-master) is complete.
- If v8 fails, pause new v8 starts. Keep earlier films in their own environment. Recover already started v8 films with the matching v8 installation.

## Keep reading

[Sessions and handoffs](../skills/film-flow/references/handoff.md) · [Workspace and records](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/workspace.md) · [Recovering a local job](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/recovery.md) · [Earlier contracts](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/legacy.md)

## Contract 1.6

On quota record open intervals and last adoption. After the original session signals, recheck grants and revisions and resume pending work only. [Integration](../skills/film-flow/SKILL.md)
