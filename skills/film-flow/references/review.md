# Frozen candidate review

Read only the assigned section and neutral evidence. Pipe identity checks in memory. Use only assigned scratch and report write scope on return. Report candidate, lock and render digest, observed ranges, method, criterion, result, timecoded findings and smallest necessary recheck. Measured, directly_seen, directly_heard, inferred and unavailable are distinct. Never infer hearing from transcripts or meters.

## Technical

Local decode and time mapping come first. Check actual color tags against explicit targets and inspect graded joins for changes in horizon, brightness and color. Check actual stream, duration, frames, channels, silence and clipping, UTF-8 cue order and range, and the first and last audible syllables versus visible fades. Check designated protection spans at full resolution on every frame, including edges, motion, occlusion, reappearance and neighbors to keep clear. Check actual obscuring effect independently of tracking coordinates. Inspect risky unflagged scenes. Missing evidence blocks the relevant criterion.

## Direction

Only after technical acceptance, use a new Opus Task, Dispatch and provider session. Require verified new origin, no parent, distinct from the planner. No prior verdicts, rationale or planner conversation. Compare the entire ordered sequence to neutral required beats and permitted source excerpts. Assess story, meaning, visual hierarchy, pacing, continuity and music. Still samples cannot establish temporal quality.

The owner freezes neutral criteria and priorities from the brief before planning. The independent reviewer sees only the Direction inputs and those criteria. For each criterion give the observed span and evidence, using these categories.

- **required** — a demonstrable failure of the brief. State the material impact and a testable outcome. A hidden action peak can violate a required payoff. A different preferred shot order alone cannot. Return REVISE or FAIL.
- **recommended** — an improvement whose absence still meets the brief. Record as a note.
- **preference** — equally valid style or taste. No repair.
- **met** — criterion satisfied. **missing** — evidence unavailable. Leave the affected gate open.

For an expressive sequence assess the whole arc in the same viewing. Locate where attention settles, energy changes and the final action resolves. Check whether several small discontinuities together defeat a stated priority. Attach that combined impact to the affected criterion once, with timecodes and a testable outcome when required. A tally of notes cannot establish failure. Preserve deliberate pauses, contrasting cuts and open endings supported by the brief. Use missing for unsupported motion judgments.

For an ending priority, observe through the last frame. Separate the action peak from the final focus. Give the last clear output boundary (exclusive), what holds attention, what is still moving and how the fade or cut affects the intended feeling. A camera can move while the subject remains clear. A completed action alone does not prove that the ending lands. Report an unsupported temporal judgment as missing. Preserve a justified abrupt handoff to the next scene.

Technical integrity, protection, rights and required sensory checks remain mandatory. Preserve the native verdict. A conflict between categories and verdict requires clarification from the same reviewer or a checkpoint. No additional reviewer to seek agreement.

## Sensory and final gates

Assign a sensory criterion only after a blinded content probe and timecoded detection of a relevant seeded defect without transcript cues. A human may cover only the explicitly preauthorized criterion. Record human listening separately, never as Opus evidence. Keep unsupported dimensions BLOCKED.

A changed candidate needs new evidence. Carry forward individual unaffected facts only when the source, mapping, settings, dependencies and unchanged ranges are proven identical. Repeat actual output integrity and every protected interval. Material story, meaning, music, rhythm or major visual changes need another fresh direction review. Unknown impact requires full checks or a checkpoint.

For repack compare a supported normalized project or rerender the restored project. Require matching timing, decoded picture and audio, cues and linked assets. Default tolerance is zero. Check tracks, editable text, effects, keyframes and linked media both locally and in CapCut. A copied reference movie is insufficient. Separate actual app playback, listening, ZIP restore, receiving Mac and transfer receipt. Never equate local acceptance with delivery.

## Revision decisions

**Owner only.** Keep every frozen version. At first decision as well as revision, record the strongest beat and the largest remaining creative compromise against the frozen priorities using existing timecoded findings. Keep acceptance separate from comparative quality. Without an authorized blind comparison, mark relative quality unmeasured. Never expose ranks to the reviewer or trigger a comparison task by default. Before dispatching a required repair verify source feasibility, remaining return budget and the expected observable change. Record what must remain intact. After applicable independent review compare both versions against the same criteria at the affected moments and across the sequence. Use existing evidence. Never send the comparison or earlier findings to the new reviewer. Identify new losses, including regressions within a criterion. Compare actual outcomes rather than warning counts or numerical scores.

Run `python3 -B scripts/review_cut.py review.json CURRENT.mp4` from the Skill root on a trusted summary of verified same-Run receipts. Check Run, locks, render hashes, evidence scope, reviewer identity and coverage against primary records first. All gate statuses below require real evidence. Use zero-based half-open frames.

```json
{"run_id":"R1","criteria":{"ending":"show the completed action"},
 "current":{"candidate":"C1","lock":"L1","digest":"REPLACE_WITH_MOVIE_SHA256","frames":90,
 "technical":"PASS","protection":"PASS","direction":"REVISE","evidence":"C1 receipts",
 "results":{"ending":{"kind":"required","span":[75,90],"evidence":"observed fade",
 "impact":"peak obscured","outcome":"peak visible before fade"}}}}
```

For new Runs prioritizing the closing impression, include the frozen top-level "ending_criterion":"ending" (use the actual criterion ID). In that result include the reviewer's closing observations, for example `"closing":{"clear_until":82,"attention":"crest at left","motion":"pan still reveals the cove","effect":"fade masks the reveal"}`. The finding span covers the last beat through the end. clear_until is the exclusive output boundary before fade or the full frame count for a hard cut. Match it to the actual render and EDL. Do not infer a missing observation from planning notes. Use the same contract for previous and current. Missing or conflicting evidence goes to CHECKPOINT. Historical receipts without this priority keep their original schema.

Include all criteria. For verified infeasibility add source_limits mapping criterion to the source evidence record. On a revision use `--previous PREVIOUS.mp4`, previous in the same shape as current, and comparison with before and after (respective digests), evidence (paired inspection reference) and regressions (criterion IDs, [] only after checking). Exit 0 returns an advisory action. Invalid inputs exit 2. No output authorizes release.

- REPAIR_REQUIRED — bundle only verified defects within the remaining authorized scope. No automatic rerun.
- KEEP_PREVIOUS — keep the previous version as the reference when no required issue was resolved or the change introduced a loss. Carry its open findings forward. Never reinstate an unsafe, stale or rejected cut as approved.
- CHECKPOINT — preserve both and resolve missing, conflicting or infeasible requirements. A failed technical or protection gate follows the existing mandatory repair procedure.
- OWNER_REVIEW — verify every independent gate and deliverable before acceptance. A technical-only fix still follows the bounded route in stages.md. This tool covers creative review only.
