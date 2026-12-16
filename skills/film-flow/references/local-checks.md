# Local checks for new edits

Use existing roles and separate private evidence directories. Run commands from the selected Skill. Use verified local files and owner-authored JSON. None of these tools grants permission, starts a worker or issues acceptance.

## Dispatch

Use `ruby scripts/dispatch_check.rb request.json` with the existing Ruby YAML reader. Compare directly with workflow.yaml when unavailable. Record the selected snapshot digest on the Run. Existing Runs keep their pinned revision.

```json
{"version":4,"role":"source_preparation","requested":{"provider":"codex","model":"gpt-6.2-sol","effort":"high"}}
```

Use the workflow role name. Add complex=true only for a role with complex_effort. For experiment arms 0', 1a, 1b and 2 set version to "v5-experiment" and include arm, target and approval (ref, arm, target) from the verified grant. These arms inherit v4. Model-change arms require separate review. Record expected settings and attach the exact scope and approval to the native request. Recheck with actual (same shape as requested) from the receipt. MATCH only verifies configuration consistency. A denial, mismatch, unknown runtime identity or missing authority keeps the gate open. Never circumvent approval or substitute a model.

## Write scope

For new confined work, use synthetic input only before any media access. The current Orca 1.4.311 native worker launch has no verified pre-start isolation binding here. **Do not start the Run or dispatch.** A worker prompt or shell export arrives too late for startup hooks and command capture.

1. In a disposable local Orca terminal run `/usr/bin/ruby --disable-gems scripts/isolation_probe.rb` from this Skill on macOS. The fixed diagnostic creates a private fixture under /private/tmp, sets a clean environment including TMPPREFIX and a separate Codex home before starting a sandboxed child, and removes its own fixture on exit. It accepts no inputs. Expect PASS for the probe only. Errors, missing tools or unsupported host controls mean BLOCKED. Never retry without isolation.
2. Check the target Orca version and launch mechanism. Record the probe result with the host and CLI versions. The child exercises simulated hook/capture, zsh temp creation, nested writes, sibling metadata, reads, enumeration, writes, symlink escapes and both CLI version commands. It cannot certify the parent terminal, a native provider session, or actual hooks. No model calls or credentials are needed.
3. Validate a synthetic assignment as below. With --confined, valid paths still return exit 2, paths MATCH and media BLOCKED before launch. No packet assertion can grant access. Without the flag the path diagnostic alone cannot authorize a launch. Never add actual to a preflight request.
4. To lift this hold a reviewed integration must enforce the boundary before the owner and every worker starts, bind it to the actual host, launch mode, role, task and scratch pin, and pass a media-free native session test for both providers. Verify real startup hooks, capture, child processes, allowed outputs and denied sibling access through teardown. Require independent enforcement evidence and reject missing, changed or stale bindings. Keep current Runs on their pinned revision.

For the repository-only supervised diagnostic run `python3 -I -B scripts/orca_scope.py --workers` at the Film Flow checkout root on the supported Mac. Omit --workers for direct chat only. See docs/validation.md in that checkout. Use one disposable orcad profile per synthetic worker with simulated inference. Require the bound worker_done and confirmed release and exit for each Dispatch. Stop on a missing receipt, unsupported mode or leftover process. A diagnostic PASS still returns media BLOCKED. Set CLAUDE_CODE_TMPDIR before the provider starts. Shell-only overrides do not cover provider capture.

For the path check, the owner precreates one disjoint task directory inside the authorized Run root and a fresh private scratch child (mode 0700). Keep receipts and scratch separate from immutable inputs and delivery. Use canonical absolute paths from the authorized project. Add this field to the existing settings packet and run `ruby scripts/dispatch_check.rb request.json --confined` before launch.

```json
{"write_scope":{"root":"/approved/run","task":"/approved/run/review1","scratch":"/approved/run/review1/scratch"}}
```

Keep scope_pin in the owner's dispatch record. Include this instruction with concrete paths in every assignment, including read-only review:

> Write only declared outputs under TASK. Pipe dispatch and identity queries directly to a field filter. Never save raw dispatch records. For necessary temporary files use only SCRATCH. Set TMPPREFIX to SCRATCH/zsh and TMPDIR, TMP and TEMP to SCRATCH for each child command, including probes. Direct tool caches there too. No shared temp paths, home caches, symlink escapes or fallback. If unavailable, stop that operation. Report confined, unknown or violated, including any transient violation.

On return recheck the original packet with actual settings and the same flag. Add the original pin as write_scope.pin and verified write_scope.status. Compare returned files, scratch identity, worker report and available write evidence. Only confined passes the path recheck. This does not clear a media hold. Missing evidence or an out-of-scope write holds Run acceptance even after deletion. Keep picture verdicts separate. Do not relax the original scope or repeat a launch to erase an incident. The check validates paths and submitted evidence, not OS containment. If the brief requires enforced isolation, verify host controls first. Existing unconfined packets retain their schema.

## Picture

For short 1x SDR constant-rate material, run `python3 -B scripts/edit_plan.py ROOT plan.json PRIVATE_CACHE > plan-report.json` before rendering. Normalize just the cut list from the editable project. Keep the full timeline. Reuse one private source cache within a permission scope. Use the project's mapping for variable frame rate, rotation, speed changes, complex transitions or sources above 18,000 frames.

```json
{"permission":"approved-local-scope","fps":30,
 "sources":{"shore.mp4":{"sha256":"REPLACE_WITH_FILE_SHA256","inspection_ref":"native-check","protected":[[15,32]]}},
 "segments":[{"source":"shore.mp4","source_frames":[5,80]}]}
```

Use zero-based half-open ranges. Empty protected lists require actual inspection. Optional crop is [x,y,width,height] in source pixels. dissolve_frames overlaps the preceding cut. Optional fade_out_frames counts the final segment’s trailing fade frames, including any black hold, without changing duration. It cannot overlap the incoming dissolve. Include it in the selected plan and Picture digest. Record the plan digest and SHA-256 of the frozen report with Picture Lock. Keep cache and report outside worker inputs unless needed.

Triage defaults are an opening under one second, shots under half a second, crop magnification over 1.5×, or a hard cut with mean luma shift above 24 or smoothed saturation ratio above 1.5. These are advisory. Source statistics use 160×90 frames before grading and crop. Verify intent, horizon, texture, color and protection on actual rendered frames. Do not infer quality or person absence from statistics.

## Rough handoff

Set `"format":"travel_opening"` on planning tasks for that format only. For supported focused cuts the owner adds rough_inputs to the existing `select_refs.py` task. Supply three [path, SHA-256] pairs from the same verified Run. Keep the pins owner-controlled and run this step on the owner side.

```json
{"role":"rough","rough_inputs":{"plan":["selected.json","PLAN_SHA"],"picture":["picture.json","PICTURE_SHA"],"comparison":["comparison.json","COMPARISON_SHA"]}}
```

Send the editor the selected editable plan, resulting cut summary, decisive tradeoff and required evidence. Do not send every alternative, image sheet or raw receipt. Read full evidence where needed. A mismatch stops the handoff. Keep the full reports for lock and independent checks. Never give planning packets to reviewers. Batch metadata reads and avoid repeating full tool output. Never reduce actual media, protection or independent review coverage.

## Recheck

For supported integer-rate previews run `python3 -B scripts/check_render.py MOVIE checks.json --plan plan-report.json --index NEW.json`. Use digest (movie SHA-256), frames, fps, audio ("silent" or "required"), cues (dialogue SRT text), ranges (extra protected intervals), plan_digest and plan_sha256. For protection include inspection_ref, inspection_digest equal to the inspected movie hash, and observations keyed by output frame number, e.g. {"12":{"exposed":false,"overmasked":false}}. Inspect the union of mapped and additional ranges including neighbors. Derive observations independently from actual pixels. Missing observations or defects block the gate.

The same probe reports color_space (matrix), color_primaries, color_transfer and color_range. Unknown tags are reported, never inferred from the matrix. Only for an explicit target add required_color to checks.json, e.g. `"required_color":{"color_space":"bt709","color_primaries":"bt709","color_transfer":"bt709"}`. Missing or differing required tags block. Compare actual decoded joins and honor the source transform. Tags alone cannot prove visual matching. Do not relabel unverified footage or silently convert HDR.

For a bounded revision add `--previous OLD.json` with previous_digest and previous_index_sha256 from the trusted prior report. Only for a proven bounded change supply `"impact":"bounded","unchanged_ref":"verified mapping and settings receipt","dependencies":[[30,45]]`. Include all affected downstream spans, using [] only when none. visual_recheck merges changed decoded picture, dependencies and all protected spans with one neighbor on each side. Use these windows for detail evidence. Missing proof, unknown or material impact defaults to full coverage. An empty list never waives integrity, audio, protection or independent review. Different lengths or rates require full coverage. Index comparison uses 8-bit yuv420p only. Always run required protection, full decode and audio checks. Reopen independent review for material visual, timing, meaning or sound changes.

For a bounded visual packet, optionally provide images (sha256 and frame per still) and image_budget to `python3 -B scripts/select_refs.py task.json`. Load each digest once per packet and keep all occurrences and timing. SPLIT_REQUIRED means divide the material within the current role, without dropping coverage or starting another worker. Send native detail only for relevant evidence. Keep independent review neutral and provide full motion evidence.

## Neutral handoff

For repeated work on short verified 1x CFR SDR excerpts use a private coordinator directory per Run. Skip this preparation for one-off checks, unsupported media or when the Run forbids reuse. Verify access and exact permitted excerpts before each handoff. Use only trusted local paths and owner-issued requests, never worker-supplied cache paths or pins. A digest cannot grant access. Use a new permission ID on scope changes. Retire packets with the Run.

From the Skill root prepare a source once with the actual Run ID, permission ID matching the plan, source revision, verified movie SHA-256 and zero-based display frames. Each input movie must be authorized in full.

```json
{"run_id":"R1","permission":"scope1","kind":"source","revision":"S1","role":"analyze","sha256":"REPLACE_WITH_FILE_SHA256","frames":[0,15,32]}
```

```sh
python3 -B scripts/evidence.py ROOT/shore.mp4 source.json SOURCE
python3 -B scripts/evidence.py ROOT/shore.mp4 plan-frames.json PLAN --reuse SOURCE "$SOURCE_PIN"
python3 -B scripts/edit_plan.py ROOT plan.json PRIVATE_CACHE --run-id R1 --source-packet PLAN "$PLAN_PIN" S1
```

Pin each returned manifest_sha256 separately in the coordinator record (SOURCE_PIN and PLAN_PIN). Use a fresh output path with an existing private parent. For plan-frames.json change role to plan and list only needed frames. A hit copies matching PNGs and the measured signal index into private output. Missing frames use one extraction pass. Reuse SOURCE directly when the authorized selection matches. Repeat --source-packet per source. Unlisted assets use normal local analysis. Never read signals.json into model context. Keep inspection records and mandatory ranges with the plan. For stale, damaged or mismatched evidence stop, reverify authorization and rebuild from verified media. Split over 256 distinct frames without losing coverage.

For review use kind candidate, exact lock/candidate revision and movie hash, role technical or creative. Coordinator prepares the common neutral selection before reviews. Build separate subsets from that set only. No source signals or other reviewer's feedback. Keep the actual movie, independent motion and audio review, native edge inspection, full protection checks and required fresh sessions.

For selective loading add `"packet":["PLAN","REPLACE_WITH_PLAN_PIN"],"session":"worker-session-id","image_budget":6` to the planning request and run `python3 -B scripts/select_refs.py task.json`. Read references marked load and use load_images to select one f00000015.png style file per pending digest via images. Retain every mapped occurrence. After actual viewing only, pass viewed with the returned binding, digests actually seen and loaded path-to-version map. Clear viewed after handoff or context loss. SPLIT_REQUIRED divides work inside the role. Reuse counts measure extraction, never proof of viewing or acceptance.

## First cut

Start with one cut list. Inspect only real uncertainties in the existing planning task. Use the same media indexes and observations for all choices. Skip for a prescribed edit, verified reusable plan or simple correction. Use the timeline directly for unsupported formats or effects. Do not render a second movie or start a new reviewer.

Use the Picture schema for A. Omit patch to inspect A alone. For a concrete risk, patch replaces one shot or an adjacent pair starting at zero-based segment index at. Keep every other segment unchanged. Example for the shore.mp4 example above, assuming at least 80 frames, a 1080-line source and verified observations. Replace the key with the exact source SHA-256.

```json
{"patch":{"at":0,"replace":[{"source":"shore.mp4","source_frames":[5,75]}]},
 "bounds":[60,90],"required":["shore.mp4"],
 "observations":{"REPLACE_WITH_FILE_SHA256":{
   "marks":{"5":["left",424],"79":["still",450]},
   "subject":[5,65],"settle":[60,74],"unresolved_tail":[76,80],
   "tilt":{"79":2.1},"keep":[{"span":[65,80],"box":[0,35,50,80]}]}}}
```

Run `python3 -B scripts/edit_plan.py ROOT plan.json PRIVATE_CACHE --run-id R1 --focus choices.json > comparison.json` with the same pinned source packets as Picture when available. Keep this file local. Use --compare with a full alternative array instead of patch only for a structural choice affecting more than two cuts. Pass only changed risks and relevant frames to planning. Use the same authorized sources and scope. Duration bounds are inclusive output frame counts. List all mandatory source names. Record observations once from inspected footage, in zero-based source coordinates. Marks at each incoming first and outgoing last included frame give camera pan (left, right, still or null) and horizon y in pixels or null. For dissolves also mark the last and first unmixed frames. Tilt is signed degrees at the last included frame and, for a terminal fade, the last clear frame before fade onset. Subject, required ending beat (settle), unresolved action and keep spans are half-open. Keep boxes are [x,y,width,height] covering every required edge subject throughout the span. Supply keep only after full edge inspection, with [] for confirmed absence. Static rectangles cannot verify rotation, animation or stabilization. Check those transforms against the original at every affected edge before export.

Read clear_frames in shot order against the intended changes in energy. It excludes both dissolves and the final fade. For a pivotal shot mark the source interval needed to read its subject. partial_read reports the portion shown cleanly. hold_after_subject locates a half-second or longer hold after a marked intermediate subject. Check what changes during that hold. If the opening resolves early and the next beat stalls, try moving time between those two shots within the existing patch budget. Judge the result in context. For a repeated source with different beats use the timeline. Compare clean source color across a dissolve and verify actual graded crops and gaze through the mix. clear_after_settle counts unmixed frames after the marked payoff before fade or cut. A fade over that beat or during new action needs playback, including the fade itself. Zero spare frames can be intentional.

For a marked ending, lead_in_clear lists the preceding one or two clean shot lengths. timeline_room is unused duration, even when the final source has no more frames. Verify source handles, timing and protection before allocating it. When the brief prioritizes the ending, use ending_window to compare the outgoing action with where attention lands. A zero clear_after_settle prompts inspection. Optional release is an independently observed half-open source interval for the intended final image. For example, with release [70,76), end 75 and fade_out_frames 4, only frame 70 is clear. Keeping that fade would need end 80. shown counts clear frames within release. fit describes timing only. starts_before_clear needs a different entry, shift_end gives the earliest end with the current fade, shorten_fade reports the maximum fade at latest_end, outside_duration exceeds the remaining duration. latest_end is bounded by file length and duration only. Verify authorized ranges, unused footage, PTS, story and protection before extending. For the same trim, a fade-only patch is valid. Use one existing patch when needed. Recheck the selected plan, including any fade, with Picture. Never auto-extend or choose by warning count.

BLOCKED excludes a choice for duration, missing required sources, lost keep boxes or missing crop inspection. If both are blocked, resolve constraints before rendering. REVIEW requires editorial judgment. Missing evidence needs targeted inspection when relevant. Triage includes opposing pans, horizon differences above 10% of crop height, less than one second clear of overlaps, at least half a second past the opening subject, tilt above one degree at the end and unfinished action. These are prompts, not aesthetic thresholds. For horizon_jump with color_shift true, inspect clear_pair (zero-based output frames before and after the transition) together in one view. If unavailable inspect the transition on the timeline. Check both changes together against the graded timeline. Review actual overlap movement, visible beat before the fade and masked transitions. Preserve deliberate contrast when justified.

For two lists, shared pairs risks at the same source junction or opening/ending beat with frame locations for both. Inspect the listed spans. For a shared material risk, try one different local remedy in the same task (e.g. cut at a pause instead of lengthening a dissolve), then settle or checkpoint. Do not cycle through variants. With no_postroll the last permitted source frame is used during unresolved action. Check the last readable frame before any fade, an earlier completed beat, alternate order or another authorized source. This signal alone cannot prove impossibility. If a required outcome remains impossible, document source hash, endpoints, alternatives ruled out and the missing input. Stop that repair and preserve the candidate. Never invent footage or relax protection.

Choose one feasible list by the brief. Record label, plan_digest, decisive timecoded tradeoff and protection evidence. For B apply the indexed replacement or substitute the full alternative in the original plan. Verify the ordinary Picture report matches that digest before render. Recheck changed decisions if the list changes. Never pass the comparison as a render report or share verdicts with independent reviewers. Count first-pass success only when the first exported candidate passes both technical and direction review without revision. Count later renders and review sessions separately.
