# Handoff

## Review first

Use the paired Workshop COVERAGE and EFFECTS rules for 1.10. Reuse authorized common IDs, share no private reports. If only emotional meaning is ambiguous, choose creative_ref on every linked candidate with the same neutral plan in both Pilots. Use distinct creative treatments independently. Keep source order, sync and sound. No speech captions, overlapping audio clips or SFX over that exchange. Switching a creative exchange to speech requires real playback. Keep original_ref for untouched preservation only. Actual audio risks require the existing listening route. Do not count creative_events as heard. Read creative_windows from the current balanced snapshot or its scoped report and map selected IDs to the shown file before offering timecodes.

On the first shown receipt for each revised full balanced render, add value.feedback with delivery_id of the reviewed full file and message_at of the first actual feedback in the batch, including timezone. Use a new place in the same direction. For 1.10 carry the actual feedback reference from assignment through any intervening repair. Omit it for work without a user batch. No feedback text goes into metrics. Report task --metrics preview.revisions separately from human wait and unknown usage.

## Shared observations

For 1.10 use contract `1.10` in edit.json. Keep 1.6 digest, snapshot, adoption, Beat and output checks. For local selective sources, follow Film Me workshop/COVERAGE.md section Direction first in place of exhaustive coverage. Include identical common.samples and moments plus common.range_ids for adopted Scout observations or common.owner_refs for issued owner observations. Share only authorized neutral facts. Do not repeat the survey in private Pilot reports. Use the same linked event order and references for both plans. Use only evidence inside the assignment. Keep any extra Pilot observations matched.

Register just the relevant sound parts. Rebind after edits. For untouched preservation, preserve the complete synchronous exchange using original_ref under the Workshop rules or drop the interpretation. Never infer a quotation. Hold required unsafe or unresolved material and combine necessary questions. Keep original_events separate from actual listening. Do not request routine source confirmations for intact, uninterpreted exchanges. Keep explicit full and verified requirements unchanged.

Film Flow defines what these files mean. The Workshop guide defines commands, exact fields, supported effects and accepted values. Use only expressions the Workshop supports.

After the 1.10 and inherited 1.9 rules apply the [1.6 overrides](#palette-4-handoff), including local technical review. For an existing Run see [Resume](#resume) first.

<a id="story-scope"></a>

## Shared handoff for palettes 3 and 4

Use the paired Film Me v8 chapters for exact fields. Resume earlier Runs with their original versions and fields. The Coordinator owns grants and actual return confirmations. The listener keeps private timing notes in `moments.md` and direct spans in `coverage.json`. The selected Director decides how much of a span to keep. Never copy private notes to another role.

Keep event order, conflicting clues, visits and source references together. Record editorial moves, reaction cues and reasons for pauses in `story.md`. The Director hands off `snapshot`, `placements`, `details`, `visits` and `beats` as one file. Reference checked public names and addresses separately. Record omitted or sensitive locations with a reason. Include speech tails, laughter and joins even without visual effects. Check each selected moment and visit in each real output. Send only revision, changes, unresolved evidence and the next decision.

For palettes 3 and 4 include both `story.md` and `handoff.json` in the Director's outputs for all four profiles. Use Film Me's BALANCED visit and beat fields. Tie the arrival and first pin display to one event. Use `### fact ID` followed by one exact cleared line only when a public fact needs its own reference. If there are no visits, explain on the next line after `### visits`. Supply anchor picture evidence for every Pilot and micro beat. Only a `focus=title` beat containing just the first unpinned title in the full film's mapped episode title shot may omit picture evidence. Link teaser beats to their later main-story event. Mark a pause as `hold` with a reason. Reference actual items, timing and a return for `emphasize`. Record meaningful source PTS as `audio_cues` or give an `audio_reason` when empty.

The owner reads the current file's `binding.json` and records `story_checks` alongside `checks` on `kind=output`. Use `rendition.story_windows` for renders or `story_windows` for extracts. Keep every target, method and file index separate even if windows overlap. Inspect speech, replies, laughter and joins in that output using the applicable audio mode. Only a verified technical SFX placement may leave taste pending. Hold when hearing is required but unavailable. Retain the separate anonymous pair and Master procedures.

## Folders

Use the actual Orca Run ID. At the Film Me root the operator prefix is `.venv/bin/python -m workshop`. Use the paired `workshop/README.md` and its v8 chapters `BALANCED.md`, `COVERAGE.md`, `EFFECTS.md` and `FACES.md` for CLI and JSON syntax. Earlier examples apply only to their recorded versions. Replace every placeholder with a real value.

```text
work/film-flow/RUN_ID/
  brief.md
  run.json
  tasks/REQUEST.json
  packets/TASK/
  pilot/CANDIDATE/
  revisions/r01/
  private/sfx/
  private/renders/PLACE/PROFILE/RENDER_ID/
  private/extracts/PLACE/PURPOSE/ID/
  private/neutral/PAIR_ID/
  receipts/neutral-map-PAIR_ID.json
output/film-flow/RUN_ID/r01/a01/master.mp4
```

## Writers

Workshop alone writes `run.json`, source records, caches, bindings, renders, comparison maps and output. The owner writes `brief.md`, requests under `tasks/` and dispatch instructions. One writer per assigned folder. Scout and Close look put notes and coverage in their own `packets/TASK/`. Each candidate owns only its Pilot folder. The chosen Director writes `moments.md`, `story.md`, `coverage.json` and `edit.json` in its new revision folder. A Director can include `handoff.json` in its own Pilot or revision folder when supported. Audience returns only timed impressions. End the previous writer before transferring work and record the handoff.

## Run record

Use `start --workflow v8 --run RUN_ID PATH...` for new work only. Confirm the Run, owner (the starting Orca session), workspace, film key, Skill 1.10.0, workflow v8, Workshop contract 1.10 and engine 7. There is no mode. Never hand-edit, replace or infer missing fields.

Use `task --run RUN_ID` for status and `task --run RUN_ID --file work/film-flow/RUN_ID/tasks/REQUEST.json` for one owner action at a time. Apply `action=limits` to the complete exclusion list (`sources` with `source`, `reason`, optional `ranges` and optional `track` for picture or sound, barred `models` and `external` permission). Omitting the track bars both. Exclude a failed item only as a whole and only on user instruction. Respect narrower picture, sound and transfer limits in assignments. Stop affected tasks indicated by Workshop. Never widen access to clear a hold.

Before assigning, submit `action=brief` with the unchanged [listening scope](stages.md#story-scope) in `listening_scope`, unique `brief_revision`, `requested_at` (timezone-aware first user request or `unknown`, never substitute start time), its `source` and nonempty `requirements`. Each has a unique `id` distinct from moment IDs, applicable `profiles`, `target` and `evidence`. Expand the [default obligations](stages.md#1-brief) even on a bare invocation. Give each applicable comparison treatment its own `effect` and ID in `pilot`, `balanced` and `conform`. Describe the cue for moving speech and the passage from arrival heading to fixed pin in the relevant targets and evidence. For both full profiles separate the teaser from `effect:"title"` for the main title. Use a continuity requirement without `effect` in both full profiles for setup, reactions, sense of place and the bridges made by subtitles, scene headings and diary lines. Keep `diary` and `reaction` separate from this story judgment. Subtitles and headings have no separate effect names. Keep `micro` specific to the mix. Add reusable `direction_notes` separately. Revise the Brief under a new ID when it changes.

After permitted initial observation and before assigning either Pilot, require `effect` set to `diary` for both when a grounded narrator and speech gap coincide. Require `reaction` for both at a visible change of expression, gesture or object. Put the shared moment ID and trigger in `target` and what to inspect in `evidence`. Keep applicable requirements on both full profiles. Preserve the original request time if revising the Brief. Record why a default lacks evidence. Search other permitted moments for explicit requests and hold the affected handoff if still unmet.

Only a `reaction` requirement accepts optional `reaction_kind`. Use one of `shake`, `impact`, `arrow` or `ring`. Give each mandatory kind a separate requirement. Otherwise the Director chooses. Record any required full-film composite as a separate story obligation. Never replace a required native cue with a composite.

**Film Me sound selection.** Follow the project's `workshop/EFFECTS.md`. In a new film with the local vlog library, omit `sfx_ids` on the first Brief. Workshop resolves `media/sfx/vlog/pilot.json` and saves the approved selection privately with the Brief. For a specific selection send only the allowed IDs. For location sound only, silence or no SFX send `sfx_ids: []` and omit the `sfx` obligation. No added music is a separate rule. On revision keep the recorded choice unless the user changes it. Never replace an existing catalog or download audio during production.

**Actual use.** A palette alone creates no cue. With SFX enabled, include `effect:"sfx"` in the Brief and require timed `edit.json` cues and placements from both Directors and the selected full-film Director. If required material is missing, report the blocker before dispatch. Pass only the returned presets, IDs, purposes, durations and permitted settings to both candidates. Keep files, provenance and other edits private. Verify cue timing in [each output](#owner-confirmations).

### Assignment protection

**People.** Translate established roles into `face_roles` before assignment. In a couple's vlog use the known male partner's role for standard face-only masking, preserving the lead and shared scenes. Never identify a partner by gender or appearance alone. Resolve a material ambiguity once when the role is required. Reserve strong `privacy` for explicit intervals by role and source revision with time base and PTS bounds.

When the husband is a protected role in contract `1.10`, keep `husband` in Brief `face_roles`. Only the owner can record an explicit instruction for this film in `action=brief` as `husband_blur_from`. Supply the user instruction as nonempty `source` when setting or changing this field. Omission on creation or `pilot` protects from the start. Use `micro` to exempt A/B only, `balanced` to exempt A/B and the private pre-choice mix. Preserve the setting on updates until the user changes it. Never remove separate `privacy` ranges to permit an exception. Resolve any conflict before proceeding. Older contracts never receive the field.

Match Workshop's current assignment, profile and output purpose first. Hold on mismatch, stale policy or unknown stage. Apply the same exception to both private Pilots, their replacements and neutral copies. Omit only the exempt role. Preserve every other role and interval. Do no observation, identification question, presence entry, tracking, proposal or output check solely for an exempt role. Its visible face is expected. This changes no source access, model transfer or sharing rights.

On `send:true` use the Director assignment response’s `effective_face_roles` and `snapshot_command`. Give the Director only those roles and **one** command, replacing RUN and TASK with the current IDs. When none remain, omit `presence` and `face_blur`, skip all mask steps and use

```bash
.venv/bin/python -m workshop snapshot --run RUN --task TASK --edit
```

When any remain, follow [cut effects](#cut-effects) for those roles only and use

```bash
.venv/bin/python -m workshop face-track --run RUN --task TASK --edit
```

Both paths require the latest ready snapshot for handoff. On `use_snapshot` or `face_track_required` stop and reconcile the assignment. Never edit roles to bypass the error or record an exemption as absence or a passed check.

After approval 1 use only the chosen direction and adjustments. Rebuild even repeated shots, callbacks and teasers from authorized sources. For the first balanced edit establish presence on each used cut and layer, resolve roles and track in current framing. Protect the husband's face at standard strength unless an explicit stronger range applies. All full-film excerpts, revisions, conform files, details and Master inherit full protection. Hold delivery and Audience on any missing, uncertain or misplaced required mask.


### Sound tails

Use this route only when the paired Workshop documents `narrow_task`. Reconcile `sound.shortfall_pts` before the Director writes an edit or coverage file. Check adjacent receipts and retry once within the grant with a different start and `--no-picture --sound`. A persistent `tail_ms` suggests a source interval rounded outwards. Consolidate exact missing ticks, rounded ranges and impact into one user decision. Do not infer silence or omit a dropped range.

Pause issuance before changing limits. Only after explicit user exclusion, append one sound-only suffix per alias to the existing ordered exclusions, keeping models and external access unchanged. Use the complete `action=limits` with `narrow_task` set to the live selected Director's task ID. This requires a bound session and Dispatch, no base or draft and no affected adoption. Honor `stop_and_cancel` first. Only a matching `narrowed.task` allows the same assignment to continue on `narrowed.sound`. Send those revised bounds once. Drop the old cursor, keep receipts within the new grants and replace overlapping requests, including pictures in mixed requests. Resume remaining sources in order. Reconcile a repeated response against the current assignment. If unsupported or ineligible, apply the restrictions normally and follow Workshop's stop and reassignment instructions.

For `excluded_sound_receipt`, replace the invalid mixed observation and any sheet referencing it with current evidence. A narrowed grant preserves earlier valid windows, including those starting before the sound stream. If the narrowing response was lost, repeat the same complete limits request only while the conditions still match.

## Packets

Write a self-contained request with only these parts.

- Goal and the user decision that will follow
- The cuts, ranges, sound and words this work needs
- One output folder, plus `moments.md` when this worker is its current writer
- Required result and stop point. For a Pilot or revision, stop after the reviewed edit and [applicable handoff files](#from-edit-to-full-render), before rendering.
- Limits the user set, such as a forbidden scene or a face to hide
- What to report, including samples actually read, direct and indirect sound evidence, gaps, decisions still open, outputs and sanitized failures

The Director's packet includes [directing](directing.md). Copy it unchanged into both packets for a comparison. Give both the same active requirements, exclusions, palette and shared moments. A follow-up names the relevant pair, Pilot or revision, carries the chosen elements, adjustments and remaining obligations, and lists the next stop. It does not repeat the whole history.

For palette 3 put the actual event or full listening scope, allowed tools and intervals, and this rule directly into each Director's assignment. “Research only until the Coordinator confirms `listen_status` ready for this task. No cut selection or edit file before that signal. Report missing spans and stop dependent work on changes. Resume only after the Coordinator rechecks the current material and scope.” This also applies to the selected Director doing research before a full edit.

Include the relevant request in the existing packet. Adapt it to the permitted material and keep the two Pilot briefs identical.

| Assignment | What to ask for |
| --- | --- |
| Scout or Close look | Note where a situation becomes clear, the response ends, an action signals arrival or sound can bridge a move. Identify time and evidence. Leave the cut and the narrator's words to the Director. |
| Both Pilot Directors | Be emphatic throughout the exchange. Punch in with moving speech, catch the first and second reactions with native effects and return to both people. Use `diary[]` for grounded thoughts at bottom center and `reactions[]` at the assigned cues. After the arrival heading clears, hold the verified name and public address at upper left. Use only the verified name when the address is unavailable. Choose your timing and wording. Omit the full episode title. |
| Selected Director | Build full episodes, then link each teaser to its payoff. Follow the teaser with the rising main title and, when helpful, a smaller subtitle after it clears. Find where a scene heading or thought can bridge a view. Apply the chosen diary and reaction direction and revisit missed comic beats. Add permitted complex art only on separate full-film intervals. Leave space to read and take in the reaction. On repair, identify changed intervals, affected joins and open issues without repeating the full report. |
| Optional Audience | From the first eligible file only, mark playback times where you lost context, missed the ending of a reaction or wanted longer with a place. Supply only Audience instructions and the allowed preview. Withhold creative intent, Director packets, original footage and production notes. |

Give a worker the footage its request needs and nothing more. No permission record, release ID or list for the user to approve goes with it.

### Observation requests

For Film Me contract 1.5, include the instructions directly in the request. A worker may have no access to this Skill. Give it the Run and Workshop task IDs, its allowed source versions and separate picture and sound intervals, and a command for each target it needs. For Audience omit all source details. Give neutral IDs, the preview duration and command and a short description of the intended viewer. Include the interval limits below, the image tool to use and whether a specific audio tool is allowed, following [Media access](capabilities.md#media-access).

> If the Coordinator has yet to bind your session, ask through this Task and wait for the answer. Run the supplied observation commands from the project root. Use the returned `path` or compact observation ID relative to your assigned output folder (Run root for initial owner observation). Inspect the Workshop `picture.sheet` in order when supplied. For explicitly referenced pictures follow the reuse rule below. For all other samples without a sheet, open the `picture.frames` from `observation.json` in `at_ms` order. Open individual PNGs for joins, faces, reactions, legibility and uncertainty. Use the short transcript and levels for orientation and the same observation's full words and 100 ms levels for precise timing. Only count `sound.file` as heard if the permitted tool returns the audio itself. Report which sheets, frames and text you actually used, direct sound if any, gaps and unresolved decisions. Stop affected work on errors or stale access and report the interval and sanitized reason. Never open other files to get around a limit.

On the paired Workshop with `survey`, use the following first-pass route. Give only the modes and tracks allowed for this assignment.

- For all explicitly assigned source tracks use `survey --run ID --task TASK --assigned --compact --fps 1`. Use `--sources ALIAS ...` in place of `--assigned` for a subset or different event order. For permitted 1.6 sound analysis include both `--sound --transcribe` on the first pass. Keep picture-only grants separate. An assigned survey covers the whole granted extent of the requested tracks. Keep first-page `skipped` even on error. It lists all aliases if no track qualifies. Use `observe --overview` for a single narrower window. Keep Pilot sampling identical. No WAV, initial owner discovery or Audience in `survey`.
- Directors inspect `survey --run ID --task TASK --edit --from-ms START --to-ms END --fps 2 --compact` from zero in adjacent windows. Check `face_preview` on every page. Simple spans compose at the selected edit frames. Overlapping layers and timed effects may require full spans. Request `--sound` for pre-encode mix levels and `--sound --no-picture` to revisit just the mix. Use ordinary `observe --edit` for a full-rate window. Neither route verifies delivery files.
- Each page holds up to 12 windows, each at most 30 seconds and 48 pictures. In `--compact`, read rows against `columns`. Open `observations/ID/sheet.jpg` when the picture count exceeds `referenced`. Open `observation.json` there for exact times, matches, words or levels. Only a source ID is evidence. Continue with the returned `cursor` and `next_offset` as `--cursor` and `--offset` until null. On interruption use `completed` and resume at the failed `offset` after repair. Reopen at `page_offset` for missing results under unchanged conditions. Workshop restores interrupted issuance only under the same permissions. Leave confirmed files and private receipts untouched. Resolve `unknown` first. Replan on `survey_changed`.
- The selected balanced Director can use `--seen ID ...` for up to 48 already inspected picture receipts in this task. With a matching latest adopted `base`, use `--changes` for previously inspected source pictures. Both work on source surveys and `observe --source … --overview` only. A time index narrows candidates. Still require matching source version, actual PTS and PNG bytes. Record current evidence IDs and prior inspection references. Check `picture.references` and reopen current PNGs for uncertain details or missing inspection notes. Never assume issuance proves viewing. Compare `content_id` separately by track when needed. Revisit changed samples and both joins. No match proves sound, intervening frames or output. Never reuse expired or other-session work.
- If `replan_required:true`, discard the cursor and confirm the revision, assignment and limits before replanning. This includes `source_changed` during issuance or page checks even before the register updates. Workshop withholds paths and reports `completed_count`. For a temporary read failure under unchanged conditions, resume issuance at the failed `offset` or reopen `phase:page_check` at `page_offset` after repair.
- Report [sound tails](#sound-tails) early. Keep unresolved gaps unverified until recovered or explicitly excluded.
- With Workshop support the selected balanced Director can add `--compare` to `survey --compact` on revisits. Compare `picture_content_id` and source `sound.content_id` independently. A transcript `same_as` references an exact, fully covered match from the latest qualifying adopted base. Check the current `observation.json` when uncertain. Cite current evidence. A repeated sample cannot establish hearing or the content of unseen frames. Keep ordinary compact rows for discovery.

Add only the matching role instruction.

| Role | Text to include |
|---|---|
| Scout | Sample by event at 1–2 fps. Mark dialogue and reactions with source times in the assigned notes and `coverage.json`. Flag uncertain causes or fleeting expressions for closer attention and stop. |
| Close look | Revisit only the flagged source ranges with the supplied context. Compare several frames around the reaction at 5–12 fps. Return a separate timed opinion and its limits. |
| Director | Inspect both sides of each cut and line with the permitted frames and speech timing. Sample your own edit in adjacent ranges in order, then revisit changed joins. Mark sound you cannot judge for the user. Seek an allowed alternative for any unresolved requirement, otherwise report it and withhold the dependent edit. For 1.5.7 submit `edit.json`, `story.md` and `handoff.json` with `snapshot`, `placements`, `details`, `visits` and `beats`. Include the assigned coverage files. Stop before rendering. |
| Audience | Follow this preview once in order. Return only your first impressions with preview times, what kept your attention or confused you and what you missed. Limit comments to the portion you received. No score or edit advice. |

For example, the owner chooses an event, a Director cuts it and an Audience member follows a later full preview. Give each **only their own** commands. The Director's second line uses edit time. Audience starts at zero and advances by adjacent intervals through the assigned duration, shortening the last interval to fit.

```bash
.venv/bin/python -m workshop observe --run jeju --source S001 --from-ms 0 --to-ms 20000 --sound --overview

.venv/bin/python -m workshop observe --run jeju --task dir-a --source S001 --from-ms 12000 --to-ms 15000 --fps 6 --sound --transcribe
.venv/bin/python -m workshop observe --run jeju --task dir-a --edit --from-ms 0 --to-ms 2000 --fps 12 --sound

.venv/bin/python -m workshop observe --run jeju --task viewer --preview --from-ms 0 --to-ms 20000 --sound --overview
```

Use adjacent half-open intervals in milliseconds, up to 30 seconds each. Picture defaults to 1 fps. Use integer rates through 24 fps with at most 48 requested frames per interval (4 seconds at 12 fps, 2 at 24). Split longer ranges. Omit all sound flags for picture alone. For sound alone use `--no-picture --sound`. Add `--transcribe` or, only where authorized, `--audio` to `--sound`. Keep generated material in the project and use only the current response. Do not treat requested density as observed frame times.

> S001 12–15초 표본에서 고개를 돌린 모습이 보입니다. 전사상 말끝은 13.2초입니다. 말투와 현장음은 직접 듣지 못했습니다.

If the user specifically requires a judgment about overlapping speech here and there is no usable alternative, report “S001 12–15초에 두 목소리가 겹치는지 전사와 음량만으로 판단할 수 없어 이 컷을 보류합니다.” Keep working on other cuts. Only an unresolved mix preference after the owner confirms the effect in the output can go to the user with the Pilot or preview.

## Coverage

When available, `coverage --run ID --compact` gives the owner counts from adopted records for progress questions only. It cannot verify media. Even zero pending returns `review`. Use full `coverage` for reconciliation and handoff. Avoid polling either command.

Scout, Close look and the full Director use their own `coverage.json` with `ranges`. Record each new unique `range_id`, versioned `source`, `track` (picture or sound), `time_base`, `start_pts`, `end_pts` or still `photo_id`, actual `evidence` IDs, `method` and `unverified` PTS pairs. Use `samples` for pictures. Separate `heard`, `indirect` and `mix` from `listen_required` or `unavailable` with a reason. Count only what was inspected. A copy or a transcript cannot establish hearing. In 1.5.7 each `heard` row requires `return_refs` and a `note_ref` to that listener’s `moments.md`.

The full Director adds `decisions` with `range_id`, `decision` (`keep` or `drop`) and `reason`. Refer to authorized adopted ranges by ID instead of claiming someone else's observations. Include `moments.md` and `coverage.json` in the result. The owner uses `coverage --run RUN_ID` to reconcile allowed sources and failed items. Missing input or permission blocks, unresolved evidence or decisions require review. Do not infer completion from prose.

For a continuous group you actually reviewed in this assignment, use a compact `reviewed` row with `range_id`, `track` and ordered `evidence` IDs. Workshop derives the source, clock and covered range from the receipts. The full Director may include both `decision` and `reason` there. Keep `ranges` present even if empty. Use full rows for partial choices, gaps or hearing. Never merge across missing evidence or different decisions.

## Assignments

Use `action=assign`, unique `id`, `role`, requested `model` plus effort in one string, `instructions` and a fresh `output`. A Director also needs one `profile`. Set `height` on a balanced assignment when targeting 360p instead of 540p. Specify permitted `sources` individually with `source`, `version` and separate `picture` and `sound` windows. Give a revision's `base` and affected `cuts` where needed. Even `observe --edit` checks every reference in the whole edit. Supply explicit authorized source ranges beyond a limited base.

Reconnect matching requests first. Hold `unknown` for Orca recovery. Wait until a stale writer has finished or been cancelled before replacing it with a fresh ID and folder. Never use an expired response, even if successful. Record the actual Dispatch and worker session and compare Brief, instructions, source and base cut revisions again at handoff.

For a balanced repair of the latest adopted revision with unchanged nonempty face requirements, assign the same selected Director using `reuse_faces=true`, the complete `base`, no `cuts` filter and identical explicit `sources` picture grants per reused source revision. A `base` grant alone cannot qualify. If none match, `invalid_face_base` requires normal revision without `reuse_faces`. Preserve unchanged presence evidence and geometry. Require the same model, direction, profile, height and permissions. On the first `face-track` inspect `reused_cuts` and `rebound_selectors`. Keep selectors Workshop already rebound in place. For `analysis_refresh_required` use current aliases on those cuts only and refresh the snapshot. Use the current analysis for all new decisions. For any changed or incompatible cut use current observations and fresh decisions. Temporary masks, outside-frame claims and layers touched by composites require fresh checks. Never reuse a whole snapshot or output approval. Without an eligible base use normal revision rules.

### Bind the observation

1. For observation the owner may omit `--task` only for initial `--source` observation in preparation before assignment or after only Scout and Close look have finished. Never omit it to bypass refusal.
2. For both Directors set `role=director`, `profile=pilot`, distinct `pilot/CANDIDATE` outputs and the same `pair_id`, sources, Brief and `common`. Include `event`, ordered `moments` (each with `id`, `source_revision`, `pts`, `time_base`) and nonempty `samples`. Match the neutral constraints, palette, picture, sound, actual sample requests, transcripts and levels. Each shared moment needs an issued source observation on its own track clock. Keep creative instructions separate. For a closed candidate see [Pilot repair](#pilot-repair).
3. Send only on `send: true`, using the installed Orca worker-start guide for new sessions and the [continuation procedure](#continue-the-same-director) for a returning Director. Ask workers to wait for binding before reading material. Record `action=update`, `id`, actual `session`, `dispatch`, `reported_model` and `reported_effort` (missing settings are `unknown`). Stop mismatches. Confirm both sessions before either candidate observes. Reply through the same Task. For authorized source listening bind `audio_tool` with `audio_scope` as specified in [capabilities](capabilities.md#media-access). Clear an unavailable tool with null.
4. Bind Audience only to the pinned first full balanced `base` such as `revisions/r01`, without source or cut access. Use `--preview` only. Stop if the binding changes.

### From edit to full render

Set `edit.json` to `"contract":"1.5"`, `rev` matching the output folder name, `"output":{"width":1920,"height":1080,"fps":"25/1"}` and `"music":[]`. Include actual source revisions and sequences. During the active assignment, use `cue`, `survey --edit` or individual `observe --edit` windows and the [snapshot procedure](#cut-effects). Obtain required owner confirmations before worker closure. Check every applicable requirement and every shared Pilot moment. Withhold the dependent edit while any necessary judgment remains open.

Review `unplaced_sound_ms` on the snapshot response. These intervals lack source clips. Check intended pauses, effects and mute decisions before changing a mix. For FFmpeg 244 on an eligible segment longer than 60 frames, Workshop retries once in smaller pieces. Preserve the edit. Compare `recovered_segments[].joins` on actual output. For `segment_failed`, retain successful work and report the affected frames and reason.

For a Director with a final ready snapshot, use `handoff.json` in the assigned folder. Palettes 3 and 4 require exactly `snapshot`, `placements`, `details`, `visits` and `beats`. Earlier v8 file handoffs use exactly the first three fields. Map each applicable requirement and Pilot moment ID to nonempty actual cut IDs, including conform obligations on the balanced edit. Propose details as global frame pairs. Keep evidence, decisions and uncertainties in the assigned notes. Send only the final snapshot, output references, changes, unresolved issues and available usage in `worker_done`. No full table, transcript or packet in chat.

In `story.md` record the role, item ID, edit interval and action behind each key line. Record the diary speaker, source and purpose, and the target and return of each reaction. Map `diary` and `reaction` requirements to the actual main picture cut carrying each entry. Also map the shared moment IDs. A diary entry earns no speech, pin or title credit. In `placements` map the title requirement only to the main title shot by cut ID. Keep picture evidence for other unpinned entries, including a subtitle on that shot. Check the main words and their exact interval. Map the cuts where subtitles, headings or reflections connect scenes to the relevant continuity requirement as well. Keep story notes out of `handoff.json`.

For 1080p review of a text transition, propose one `details` range from main title entry through subtitle clearance and one from arrival heading entry through the fixed pin’s reading hold. Adjacent ranges that only touch stay separate. Include critical motion and clearance on other shots.

After successful native `worker_done`, check the files and binding. Submit `action=result`, `id`, `state=completed`, `worker_done=true` and assignment-relative `outputs`. For 1.5.7 and later v8 Directors include `edit.json`, `story.md` and `handoff.json`. For file handoff include `handoff.json` in `outputs` and set `handoff` to its snapshot ID. Only earlier v8 Runs may instead send `placements` and `details` inline. Never combine the routes. Record optional `usage` with attributable `input`, `output`, `cache_read`, `cache_write`, `images_delivered`, `inference_ms` and `model_wait_ms`. Leave unreported values `unknown`. Failed, silent, partial and expired work never qualifies.

Only on returned `adopted: true` may the owner use the adoption `basis` and render. Never set that flag yourself. Use actual IDs in this sequence, with checks and decisions in between.

```bash
.venv/bin/python -m workshop pilot --run ID --candidate cut-a --profile pilot
.venv/bin/python -m workshop pilot --run ID --candidate cut-b --profile pilot
# Confirm each Pilot output before creating the anonymous pair.
.venv/bin/python -m workshop neutral --run ID --packet PAIR_ID cut-a cut-b
# Optional, only for a separately adopted mix of the shown pair before approval 1.
.venv/bin/python -m workshop pilot --run ID --candidate mix01 --profile micro
# After approval 1, adoption of the full edit and completed coverage.
.venv/bin/python -m workshop preview --run ID --rev r01 --profile balanced
# After full confirmation, feedback and details confirmation for the current revision.
.venv/bin/python -m workshop preview --run ID --rev r01 --profile conform
# Only after approval 2.
.venv/bin/python -m workshop master --run ID --rev r01 --attempt a01
```

### Correction decisions

For 1.10 apply these rules before any repair, including before the first render. The owner judges from the current file and actual evidence.

1. Hold an incorrect or unplayable file, missing evidence, unauthorized sound, privacy doubt or reversed meaning. Investigate only the necessary scope. Supply missing evidence without changing the edit if sufficient. Never delegate safety clearance to the viewer.
2. Hold a serious viewing failure such as repeated black frames, a severed exchange, sustained obstruction of a key reaction or a missing required effect. Combine confirmed defects for the original Director in one request giving revision, time, impact and required outcome. The Director selects the method.
3. Leave brief lip or chin contact, margins, zoom taste and slight line-end differences to the viewer. Do no extra inspection, assignment, retracking or render for taste alone. Mention only useful observations already made.

Before the first successful output recover essential requirements only. Afterwards charge one autonomous correction when Workshop accepts the edit-changing assignment. Group by Run, stage, original candidate or film lineage, and actual feedback round. Bind the first successful render and original assignment to the batch and reason. One batch permits one corrected output. Reconnection, evidence alone and recovery of a failed render with unchanged edit cost no extra turn. A defect found during evidence recovery uses the remaining allowance. New IDs, failed corrections and session reconnects never reset it. Preserve tighter retry, approval and session limits. Stop repeated technical errors until the cause changes. On exhaustion hold the affected delivery, explain impact and options, continue independent work. Keep the valid peer. Tie user changes to the actual words and reviewed target. Never count unsolicited polish as user feedback.

For a new Director `action=assign` following a successful output at this stage, apply the paired Workshop rules.

- For an autonomous edit, supply `repair` with the latest successful `render_id` for this lineage and stage, `reason` of `blocking` or `major`, `impact` and `outcome`. Include times in `instructions`. Never send peer evidence.
- For requested changes supply the exact `user_request` and `feedback` with the reviewed delivery’s `delivery_id` and first actual `message_at` with timezone after delivery and before assignment. Bind the same session and latest shown target. Use one batch per target and lineage. Use the same reference on both sides of a requested pair replacement. Keep the feedback reference for the revised full `shown` receipt even if a subsequent repair intervenes.
- Do not combine the two fields. Omit both on a normal stage start or required recovery before first success. Document compulsory fixes in `instructions`. On source or policy expiry follow invalidation first. Never invent a user request or grant a new attempt.

### Revision scope

Compare actual edits and `cut_revisions` against the latest adoption. Link only unchanged evidence within the same Run, contract, Director session, source revision, grants and dependency inputs. Apply expiry first on permission, model or source changes. Follow actual dependencies including shared graphics and neighboring masks that move text.

- Text changes require entry through exit and affected layers. For zoom or crop follow the transformation through return, adjoining transitions and face positions in output coordinates.
- For cues and levels follow overlapping dialogue, decay, joins and final mix. Changed global normalization reopens the whole soundtrack.
- For cut length, speed or order include both joins, overlapping layers, shifted downstream times, captions, sound and masks.

If scope is uncertain redo the entire dependent operation. Restrict `reuse_faces` to the eligible latest adopted balanced revision under the existing rules. For a new Pilot assignment reissue common evidence. Never copy handoff, adoption, protection clearance, output checks or approvals. If partial composition is unsafe, render the collected changes as one full file. Never splice fragments manually. Repeat mandatory checks on every new file.

### Pilot repair

Apply [correction decisions](#correction-decisions) first. Correct required failures in an active draft with its Director. A transient output-only failure on valid inputs calls for recovery at the failed render step. For one **closed** `pilot` side before Approval 1 use the following procedure.

1. Read `task --run ID` and the original assignments. Verify `tasks[].task`, `state`, `adopted`, `expired`, `edits` and `pairs`. Reconnect active tasks, recover `unknown` without resending. Only before `neutral` creates this pair, replace the first assignment for that pair and model **once**. This covers both a closed failure and `completed` with `adopted:true` when the actual file fails review. Preserve the original result. Check session continuity, a valid peer and all limits including costs first.
2. Submit `action=assign` with a fresh `id`, `role=director`, `profile=pilot`, new `output=pilot/NEW` and `retry_of` set to the **original Workshop task ID**. Retain `pair_id`, `model` including effort, Brief, `sources` versions and picture and sound grants, `common` event, ordered moments, samples and palette. In `instructions` give the affected time and defect without peer material. Omit `base`, `cuts` and `reuse_faces`. Successful assignment expires the prior task and its edit as `pilot_retry`. Preserve the old files.
3. Only on `send:true` [continue that same Director](#continue-the-same-director), then [bind](#bind-the-observation) the new task to the real session and Dispatch. Hold access until both distinct sessions are confirmed. Reissue all matching source samples, permitted transcript and levels including additions to the replacement alone, covering each shared PTS. Use its own receipts. Never copy expired evidence or send WAV.
4. Review its edit, face decisions and latest snapshot anew. Repeat [handoff and adoption](#from-edit-to-full-render) through `worker_done` and `action=result`. Only on `adopted:true` render `pilot --run ID --candidate NEW --profile pilot` and check and confirm that file with `kind=output`. Keep the peer's valid confirmation. With one checked output per side, run `neutral --run ID --packet PAIR_ID NEW PEER` using folder names. Recheck the actual shuffled copies and `moments.json`, present them together and only then record `shown`.

On `2 review` with `common_evidence_required` or `output_required` reconcile actual issued samples and render confirmations. Never backfill closed tasks. A pair already in `pairs` is fixed even when unshown. Hold and explain any lost continuity, exhausted retry, changed basis or `3 blocked` with `common_required`, `common_changed` or `retry_limit`.

Consider a fresh pair after closure of previous work only when the user requests replacement or the comparison basis genuinely expires, for example after a source change. The `pilot_retry` history alone never resets the limit. Supply the user's words in `user_request` to replace a valid adopted pair. Re-establish both sides under a fresh `pair_id`. Never choose one automatically or substitute a `micro` or full revision. After Approval 1 use the [change rules](stages.md#what-a-change-reopens).

### Continue the same Director

After reading the previous result, send a single follow-up on the same Dispatch for each user decision or permitted single-side Pilot repair, up to the next stop. Use the installed guide, for example `orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file REQUEST_FILE --json`. Verify the returned session. If `started_fresh` or different, stop that work without disclosure, report loss of continuity and hold dependent work. A matching model does not prove continuity. Never resend on an uncertain receipt.

## Coordinates

Use half-open intervals throughout. Observe sources in milliseconds, identify actual source frames by PTS and time base, and edit on a 1920×1080 horizontal timeline at 25 fps. Global edit frame n corresponds to 40n ms and sample 1920n in 48 kHz stereo. Speed applies from the cut's source in-point. Preserve real-time conversation. Use speed 5/12 only on an intentional frame-aligned insert recorded at exactly 60 fps, without simultaneous audio on that cut.

| Output | Format | Selection |
|---|---|---|
| pilot or micro | 1280×720 at 25 fps | `pilot --profile pilot` or `--profile micro` |
| balanced | 960×540 at 25 fps by default | Only here consider `--height 360` (640×360) then `--fps 25/2` for delay. Supported heights are 540 and 360, rates 25 and 25/2 |
| conform | 1280×720 at 25 fps | `preview --profile conform` plus automatic 1920×1080 detail files |
| master | 1920×1080 at 25 fps | Approved frozen set, no profile flag |

At 25/2 fps display globally even edit frames without retiming sound, titles or masks. An odd full frame count keeps 25 fps. Report actual settings. Before delivery, if a text movement or reaction goes missing, render, check and deliver the same entire edit at 25 fps. After delivery use a checked [supplement](#extracts). No direct detail or master profile selection.

## Cut effects

Use `snapshot --run ID --task TASK --edit` for an active Director's draft without effective roles. With effective roles use `face-track --run ID --task TASK --edit`. The flag takes no path. If supplied, `--profile` must match the assignment. If the response names a `report`, read it only inside your assigned edit folder. Read the returned `snapshot` for extracts and `basis` for role evidence. Refresh the snapshot after any edit or mask change. Only the assigned Director edits that draft.

Include these instructions in the Director's packet when masking is requested.

- In the report, `analyses[].roles` lists confirmed associations and `masks` lists manual proposals. For unresolved items send one note per draft with `basis`, `snapshot` and only changed cues or missing observations. Supply the cut, edit frames, analysis or mask ID, source PTS, time base and observation IDs for details the owner cannot retrieve. Never guess a track alias. Keep that draft stable during owner review.
- The owner can request one private `mask_check` with ranges covering several complete proposals on the same snapshot. Inspect every affected frame and record a separate decision for each mask. Continue independent work while waiting.
- For a long list the owner starts with `task --run ID --analysis BASIS --pending --compact` for `cuts_by_reason`. Use `--pending --cuts CUT ...` without `--compact` for the affected spans, tracks, mask IDs and current evidence. When the list is short, `--pending` alone returns these details for all pending cuts. Inspect the actual evidence. Only request missing cues or observations. Use the full analysis without `--pending` for other tracks. After individual inspection, the owner can submit `action=confirm_faces` with `task`, `place`, `profile`, `snapshot`, `kind`, `basis` and 1–256 `items`. For `role` use the analysis basis and each item's `id`, source `evidence` IDs, `cut`, `track`, `role`, `start_pts`, `end_pts`. For `manual` use one mask-check basis and each item's `id`, `evidence` including that basis, and ordinary manual `value`. One bad item rejects the batch. Correct it and resubmit against the same unchanged snapshot. Use individual confirmations for temporary exceptions. Recompute once after each decision set.
- Once tracking is ready, inspect the masks during the adjacent `survey --edit` or `observe --edit` picture pass. Check `face_preview.state=snapshot` and the matching snapshot ID. Look closely at edges, contact and turns before handoff. A `draft` preview shows composition and may omit automatic masks. Resolve its reason and refresh tracking. If the field is unavailable on an earlier installation, flag the affected ranges for output review. Always check the actual rendered file separately.

- For each picture cut and permitted source overlay, document `presence` for each required role with source revision, PTS bounds, time base and observation IDs. Split entrances and exits. Keep a cropped-out subject visible in source evidence and use `outside` only with the current confirmed framing ID. Distinguish visible, absent and uncertain. Voice, missing detections and empty effects cannot establish absence. Recheck conflicting or incomplete evidence in context.
- The owner uses the retrieved analysis, matches clothing, position and authorized observations and [confirms the role](#owner-confirmations). Ask for a distinguishing cue only if necessary. Use task-local `analysis` and selection `all`, `include` or `exclude`. For all, omit tracks. Include and exclude require tracks of that analysis and confirmed roles, including the subject left clear. Losing an excluded subject holds the range. Never identify people biometrically.
- For manual placement use `target` with exactly one of `box` or `keys`, never mixed with analysis selection. Positions follow rotation before crop and Zoom. Effect `start_ms` and `end_ms` are relative to the first displayed cut frame after speed changes. Use `auto` with `standard` for a required subject. Only a distracting authorized bystander can use `auto` with `light`. Workshop resolves auto to fast in drafts and natural in conform. Only specifically authorized ranges permit `privacy` with `strong`. Never write resolved fast or natural presets as inputs. Changing zoom or shake changes framing. Recheck off-screen decisions, automatic and manual coverage and both joins on the revised view. A graphic cannot mask a face.
- Recheck manual proposals via `face-track`, internal `mask_check` and direct owner inspection of every frame at the target size. Only then confirm `manual`, or `temporary` for a documented draft exception with method and reason. A temporary mask must still cover the subject without obscuring a protected companion. It expires with the draft or changed framing. Have the Director rerun until `pending_ranges=0` and ready.
- A 25 fps manual check covers only the same composition, range, mask, profile and height, including the 12.5 fps subset. A change from 540p to 360p can require `2 review / mask_check_required`. Keep the checked size or open a new balanced revision assigned at 360p and confirm there.
- Only the owner may request conform from a complete unchanged balanced cut. Reconcile every 25 fps appearance against masks in final framing. Reuse automatic tracks only with unique reciprocal correspondence in the same scene at two or more shared PTS with IoU at least 0.5 at each common sample, never by track number. Crossings, reappearance and ambiguity need review. No compatible 720p proof or failed correspondence means `track_rebind_required`. A temporary exception yields `temporary_mask`.
- For mask-only recovery assign the same Director a fresh task and revision with `profile=conform`, current `base`, affected `cuts` and remaining authorized sources. For `analysis_refresh_required`, recheck the match and use the new assignment alias. Replace only disputed masks or presence, recheck at 720p/25, adopt and reconfirm details. Keep approval 1 and first-full history. Other creative changes need a new balanced revision. Inspect the frozen mask geometry, strength and boundaries in 1080p details and Master. These use actual output checks, no new 1080p manual assignment. Hold any gap and renew approval 2 after repair.

Use only an approved local detector and compatible runtime. Without them use the confirmed manual route. Keep tracking data local. No per-frame LLM calls, biometric databases or alternate APIs.

## Extracts

Group complete pending manual proposals from one snapshot into one `mask_check` with separate ranges when practical. Keep unrelated gaps out. Workshop can limit analysis and hashing to affected layers and sound, with full fallback for composition dependencies. The owner still opens every proposed frame. Record related decisions together, then rerun `face-track` on the same assignment. The full pass reuses only unchanged resolved cuts when supported. Never pass an internal check as an approved snapshot.

Do not use legacy `range` for v8. Owner `action=extract` takes unique `id`, `purpose`, `task`, `place`, `profile`, `basis` and nonempty `ranges` in global edit frames. Use the current active draft's `snapshot` as basis except for supplements. In 1.5.6 and 1.5.7 use 25 fps for all four extract purposes. For balanced excerpts supply `height` with `fps:"25"` or omit both. Only the full balanced feedback file may use 25/2. Never change the fixed settings below.

| Purpose | Conditions and use |
|---|---|
| mask_check | Include the entire proposed mask at the assignment's height and 25 fps. A private `review` result may contain the inspection ID. Never share |
| work_segment | After approval 1, internal settled balanced ranges only. Retain global frame phase and reuse only matching dependencies |
| interim | First record `action=request` with unique `id`, `purpose=interim` and exact user `text` for this active balanced draft. Pass the returned `request_id`. Check rights, coverage, masks and sound of included ranges and label unreviewed gaps |
| supplement | Only after showing the 12.5 fps balanced film. Supply its render `basis` and `parent_render_id`. Use parent height at 25 fps and inspect added frames |

Only interim and supplement may reach the requesting user after output confirmation. Keep all four out of Audience, full-film timing, approvals and Master. Check every piece. Citing an effect requirement requires the actual cut and effect interval in that piece, from the draft snapshot for interim or the adopted placements for a supplement. Apply the original extract rules on earlier Runs. Keep earlier deliveries intact.

## Owner confirmations

Send one `action=confirm` per unique `id`. Include `kind`, Director `task`, `place` (assigned output), actual `profile`, Workshop-returned `basis`, `evidence:[basis]` and `value`. For role only, supply actual source observation IDs in evidence instead. Bind to the current Run. Never claim inspection from an ID alone. An identical confirmation may be reused. Changed evidence needs a fresh ID.

| Kind | Basis and value |
|---|---|
| role | Analysis basis while active. Record source_revision, scene, time_base, start_pts, end_pts, analysis, track and role |
| manual or temporary | Internal mask_check extract basis while active. Record role, cut, from_frame, to_frame and mask_id from the inspected proposal |
| details | Current adoption basis, profile conform. Record ranges and reason. Merge only overlaps in Director proposals, user requests and required pin, text, face edge, motion, transition and missed reaction checks. Use an explained empty list only when none applies |
| output | Render basis with render_id and checks, or a user excerpt's basis with extract_id and checks. Confirm the actual output before showing |
| shown | After actual delivery only. Use the delivered basis and a unique delivery_id plus render_id, extract_id, pair_id or rev and attempt. For a pair use profile pilot and the first public label's task and place from owner status. For Master use profile master and final edit task and place |

In 1.10 supply `value.delivered_at` with the actual timezone-qualified delivery timestamp between readiness and receipt. If missing, keep the receipt pending on `delivery_time_required`. Never infer it from readiness, receipt or the end of recheck. Label receipt-time fallback only on older contracts that allow it.

Apply the [five editorial checks](directing.md#story-checks) in order on each applicable actual file. Use `story.md` to locate the main title (`title`), moving spoken caption (`kinetic`) and fixed pin with name (`location`). Inspect each subtitle, heading and reflection separately, even on a shared cut. Follow multiple frames at display size from entry through the settled reading interval to clearance and the next gesture or look. Report sampled ranges and cadence. Never infer real-time readability from stills alone. Apply [correction decisions](#correction-decisions) before returning a grouped mandatory issue to the same Director under [Pilot repair](#pilot-repair) or [full revision](#revisions-and-attempts) rules. Inspect both joins and linked payoffs on the new result. Preserve full mask and detail checks.

For `diary` and `reaction` use `visual` on the assigned cut overlapping the actual diary or requested kind. Include shake movement between its unchanged endpoints. For `kinetic` include the changing pose of a real speech caption. Checking the settled hold alone misses its motion. On a 25/2 full preview the intersection must include a globally even frame. Inspect the spaced parentheses, reading hold, return to the previous framing, rays, arrow tip, ring target and mask edges over the whole gesture. A structural match cannot establish that the moment or target is right. Exclude fully masked frames. Keep masks in place and move the treatment if the target or words are covered.

Use `kind=output` only for each `pilot`, `micro`, `balanced` or `conform` render and for user extracts. For the actual anonymous pair and [latest Master](stages.md#9-master), keep the required checks in existing notes. Withhold even the path until they pass. After actual Master delivery use its returned `basis`, `profile=master`, final task and place and `kind=shown` with `value.rev`, `value.attempt` and a fresh `value.delivery_id`. Apply [decisions](#decisions) only after the matching receipt.

Each output check names `requirement_id`, `cut_id`, `from_frame`, `to_frame`, `method` (visual, technical or listening) and `result` (verified, listen_pending or missing). Use global 25 fps frames within the cut, the actual effect window and the displayed interval. Include a globally even frame in each main proxy check. Render at 25 fps if the required moment was skipped. Check each applicable requirement and every Pilot moment by ID. For conform, check the 720p main without an index and add checks for every 1080p range using zero-based `detail_index`. For excerpts include a check inside every piece. Missing required evidence holds delivery. Use `visual` for visible treatments. For `sfx` follow [actual output sound checks](#required-sound-in-the-actual-output).

In 1.5.7, 1.6, 1.7, 1.8, 1.9 and 1.10 add `value.story_checks` for the current file’s `story_windows` in `binding.json`. Match each `target_id` to its cut, displayed frames, method, result and file index. Keep the requirement checks above. If required listening is unavailable, hold delivery and report `audio_unavailable`.

For a detail showing only a subtitle, heading or reflection without a dedicated requirement, use the continuity `requirement_id` already mapped to that cut, `visual` and the global frames inspected inside both cut and detail. Never credit `title` or `location` outside the actual main title or pin. If nothing applies, hold and reconfirm the permitted detail range to include the connecting scene. Check the new bundle if the list changes.

### Required sound in the actual output

The owner applies the selected Film Me project's `workshop/EFFECTS.md#sound-evidence` locally. `--edit` levels precede encoding. `--preview` belongs to Audience. Neither supplies an owner check of the delivered AAC. No new access, WAV request, screen transfer or upload is authorized.

1. Keep `basis`, `render_id` and `path` together. Match `binding.json` (`task` and `rendition.render_id`) beside the movie to `timeline.json`, then read `sfx[]` by `cut`, `asset_id`, `sha256`, `gain_db` and global `ms=[a,b)`. Match the `frozen/graphics.json` cue and palette with the Run's `private/sfx/catalog.json`. Reference the first `b−a` ms of the cleared `<asset_id>.wav` there. These records establish intended placement only.
2. Inspect the exact file. For global frames `[A,B)` in a detail or extract, intersect the cue with `[40A,40B)` and subtract `40A` for local ms, `a` for reference ms. Use the parent timeline for a supplement. For interim use the edit matching the extract's `binding.json` and `a = 40 × spans[cut][0] + start_ms`, `b = a + duration_ms`. Note a tail beyond the anchor cut separately. Check that piece with another applicable item actually inspected in it or hold if none qualifies. For each anonymous copy use its Pilot via the private `receipts/neutral-map-PAIR_ID.json` members. Recheck Master using its returned `file` and the approved conform timeline.
3. Direct authorized hearing of the actual cue at its expected time can support `listening / verified`. For `technical` compare a timed local display of decoded output and reference across onset, distinctive pulse spacing or frequency changes and release against surrounding sound. With authorized local `ffplay` use `-protocol_whitelist file`, `-volume 0`, `-showmode waves` or `-showmode rdft` and the `-stats` clock in seconds (ms divided by 1,000). Approximate seeking, playback alone, a level spike or a clock too coarse to place the cue cannot establish a match. Hold if access, identity or timing is uncertain.
4. Record actual times, distinguishing evidence and limits in existing notes. Technical presence and timing with no listening task outstanding allow `technical / verified`. Use `technical / listen_pending` only when mix taste alone remains and give listening times and reasons. Never claim audibility from technical evidence. A confirmed missing cue gives `missing` and `2 review / missing_effect`. For unresolved evidence use `review` if an authorized route remains or `blocked` otherwise. Return defects for repair and recheck the new file. Withhold delivery, `shown` and decisions while required evidence is outstanding.

## Decisions

Use `action=decide` with the user's own unambiguous `text` only after a matching shown receipt. Never use a confirmation as an approval.

1. `decision=direction` takes `pair_id` and `base_label` (pilot-a.mp4 or pilot-b.mp4). Workshop resolves the internal output. Optional `elements` maps caption, kinetic, sfx, zoom, transition (including Cutaway), location, diary and reaction to those public labels. Optional `adjustments` maps caption_size, kinetic_intensity, sfx_density, sfx_level, zoom_intensity or transition_density to lower, same or higher. Omitted elements follow the base and adjustments default to same. Both maps default to empty. Pass reaction strength choices in the user’s own words without inventing adjustment keys or sharing peer files. For a micro assignment give the same pair, choices, base session, model and source scope. After showing one, reference the latest `micro_render_id`. If the choice differs, include the user's `difference_text`. Omit the ID only if no micro was shown.
2. `decision=preview` takes `output=revisions/r01` (actual active revision) and exact shown conform `render_id`. Check current direction, 720p film, required details, hashes and binding. A balanced file cannot qualify.
3. `decision=final` takes `output=r01/a01` for the latest successful delivered attempt. Recheck its exact file and approval. Never accept an older attempt or changed file.

## Source versions

Use local SHA-256 content checks on each authorized source revision. Require local read access to the whole file. If only part is permitted, keep the item pending and request a separately authorized file. On repair reopen the path with `start --run ID PATH`. Metadata alone cannot establish content. Never send source paths or hashes in model packets. A changed file invalidates dependent observations, caches, assignments, renders and approvals. A read failure holds use without proving replacement. Reconcile coverage for all allowed inputs, even dropped ones. Recheck current content before adoption, delivery, freeze, Master and publication within the project. These checks cannot monitor changes between reads.

## Revisions and attempts

Never alter an adopted edit. Use [Pilot repair](#pilot-repair) for a candidate. A full-film correction gets a fresh task and `rNN`. Match the exact shown file, timeline, source PTS, overlapping video layers, transitions and audio tails. Reuse only valid analysis and segments with identical dependencies, including framing, output cadence and phase. Check both sides of J/L cuts and sound tails and recheck final limiting and sync. A failed output-only attempt keeps its folder. After repairing a transient failure, use a fresh `aNN` once on unchanged approval 2.

## Frozen previews

Only the selected conform bundle freezes approval 2. Keep its edit, timing, source versions, masks, roles, strength, fonts, graphics, sound, conditions and tool versions. The owner checks these before rendering and again before placing Master. No new tracking or creative work at export. A changed detail list requires a newly checked bundle. Resolve changed inputs according to [stage recovery](stages.md#what-a-change-reopens).

## Resume

1. Inspect the recorded contract, version, workflow, engine, owner, project and original sessions. Stop on unknown, mixed, missing or damaged binding fields. Never edit the ledger to recover.
2. Resume 1.10, 1.9, 1.8, 1.7 or 1.6 with the sealed owner thread, model and effort. Resume contract 1.5 with the recorded v8 version, 1.5.0, 1.5.1, 1.5.2, 1.5.3, 1.5.4, 1.5.5, 1.5.6 or 1.5.7. Never apply new-film defaults to an existing Brief. Existing v7 1.4.0 and 1.4.1 each use the original Skill, Workshop, engine 6 and 30 fps rules. Earlier projects require their original versions, modes and permissions. See [earlier contracts](#earlier-contracts). Never move existing films to a newer version to check compatibility.
3. For v8 the owner reads `task --run ID`, compares Orca state, current sources, open requests, outputs and approvals, then continues the first unfinished action. An existing Run needs no new workflow flag. Do not create another Run for a continuation.
4. Only on a new remake request after prior work is complete or cancelled, use `start --workflow v8 --run NEW_ID --restart OLD_ID PATH...` in a supported matching environment. Carry only explicitly authorized footage and direction notes. Never inherit approval, cancellation, mask exceptions, permissions or frozen selections.

## Earlier contracts

**Resume only.** Use this part for a Run that already records contract 1.0, 1.1, 1.2 or 1.3, together with [Protected projects](capabilities.md#protected-projects) and its [stage conditions](stages.md#protected-projects). Require the original Skill and environment. These notes preserve the earlier boundaries. Never use these commands for 1.4 or 1.5.

The recorded owner, versions, mode, approvals, permissions and tools stay as they were. Before media access, recheck the [actual settings](capabilities.md#verify-sessions), read the current assignments, revocations and unsettled request IDs from the Workshop's report, and have the Workshop check source versions and hashes.

Everything the Workshop makes for these Runs stays in `private/`, reserved for the user and the local Workshop. Edit folders hold only what their writer puts in.

```text
work/film-flow/RUN_ID/
  receipts/TASK-DISPATCH.md    private Coordinator receipts
  packets/LABEL/               request text and released copies
  pilot/CANDIDATE/             edit inputs only
  revisions/r01/               edit inputs only, and audience.md when filed
    gfx/GRAPHIC/               editable source, when the project offers graphics
    requests/REQUEST.json      one gfx request each, never reused
  private/
    graphics/JOB/              fixed source, silent result and its history
    renders/pilot/CANDIDATE/   preview.mp4, timeline.json, frozen/, binding.json
    renders/revisions/r01/     the same files for that revision
    neutral/LABEL/             neutral Pilot copies
```

### Protected packets

A packet holds only released copies and names each source by its ID, version and range. Leave out original file names and paths, coordinates of people or places, tracking data, frame records, held ranges and the release history. The Coordinator's private receipt links each copy to its release ID and file hash. The Workshop places the copies, so the Coordinator never handles a file released only to another role.

The packet also limits what its recipient can edit. The Workshop uses only the source ranges delivered there, with the faces hidden and the sound removed as in those copies. A transcript, note, `timeline.json`, graphic, catalog entry or finished render opens no further source material.

An observer writes orientation or clock notes in its own output folder, and the Workshop publishes adopted judgements as a new local analysis version. If a judgement changes how a source is shown, hold the related releases, notes and derived files until they are updated.

### Personal handoff

Only for contract 1.3 with `mode: personal`. Here `workshop` means `.venv/bin/python -m workshop` at the Film Me root. Replace all example IDs with actual ones. The user runs interactive confirmations in their own terminal. No model writes consent or reads private records.

1. If the Run has not passed these steps yet, the user checks the Run, owner, shared risks and local scope with `workshop personal start --run ID`, then supplies approved paths, for example `workshop ingest --run ID --version v1 input/day1`. Request `workshop guard scan --run ID --no-speech` for local tracking without transcription. None of this allows sending media.
2. Draft `work/film-flow/ID/personal.json` from registered IDs and versions. Include only new permissions. Each `roles` entry has a never-used `slot`, a role (`coordinator`, `candidate`, `director`, `audience`, `scout` or `close_look`), the literal model ID plus a space and named effort, a `purpose`, permitted product `kinds` and `sources`. Only candidates and Directors require and may set `output`. Assign one Pilot folder, or one revision folder for the chosen Director after approval 1. For example, this covers just one candidate.

   ```json
   {"roles":[{"slot":"one","role":"candidate","model":"gpt-6.3-astra xhigh","purpose":"pilot","output":"pilot/A","kinds":["view","pilot"],"sources":[{"source":"S001","version":"v1","picture":[[0,12000]],"sound":[[3000,5000]]}]}]}
   ```

   Specify each stream separately in milliseconds, start inclusive and end exclusive. `"all"` covers that stream of that version only. Omission or `[]` allows none. The role's `faces` defaults to `hidden`. Choosing `protagonist` cannot create an exception. Never include original paths, future files, invented sessions or blanket exceptions.
3. The user runs `workshop personal approve --run ID` and inspects the exact list. Workshop binds approval to registered versions and hashes. If the list changes, request fresh review. Only tracked, masked picture and explicitly authorized sound may pass. Keep all holds, missing or uncertain tracking, manual masks and mutes. Warn that faces, documents or sensitive sounds can be missed. List approval never certifies human viewing. Use the guide's direct `guard review` and `guard clear` procedure for individual decisions. Exceptions, notes, materials, new artwork and template retention still need their own user checks.
4. Before giving any worker details, start with a [neutral wait](#neutral-wait). [Verify](capabilities.md#verify-sessions) the Dispatch, session and actual settings. Bind one real session per approved slot. For a named Director, record this verified session in `run.json` as `director` before binding the Pilot slot. For example, `workshop personal bind --run ID --slot SLOT --session SID --model 'gpt-6.3-astra xhigh' --dispatch DID`. A Coordinator receiving copies uses its owner session and omits `--dispatch`. Do not use manual packet or grant commands to widen Personal permissions.
5. Request an allowed product, e.g. `workshop view --run ID --slot SLOT --source S001 --version v1 --from-ms 0 --to-ms 12000 --silent`. Use `--slot` for Personal `proxy`, `view` and `transcribe` to restrict copies to the recipient. Dropping `--silent` here includes sound only within 3000–5000 ms. Use the returned ID in `workshop personal share --run ID --slot SLOT --product P0001`. When new artwork requires confirmation, the user watches the exact product locally and runs the share personally. Deliver the scoped request through the waiting Task only after Workshop confirms delivery. Never share a Master automatically.
6. Before reuse or recovery, read `workshop guard status --run ID`. Use `slots` to resolve approvals. Reuse a completed delivery (`placed`, `L`) only with `active` and `reusable` true and the same verified Orca assignment. Resume the identical share only for a confirmed release (`R`) pending delivery. An interrupted copy (`V` alone) requires Workshop quarantine. Never retry on uncertainty, exposure, hash change or withdrawal. A changed recipient, model, purpose, output, source, range, sound or protection level requires new permission.
7. For withdrawal the user finds the actual approval ID in status and runs e.g. `workshop guard revoke --run ID --id A0001 --reason withdrawn`. Stop using dependent copies and results. Recall of prior disclosures cannot be guaranteed. The user cancels with `workshop personal stop --run ID`. Cancellation or approval 3 closes production and sharing. Keep status and withdrawal available. Never reopen closed permissions, erase deliverables or carry approvals into another Run.

For Personal approval 1, resolve the neutral map to the original Pilot product ID. Follow the Workshop guide for `approvals` (`approval` 1, `pilot`, `text`, `at`) and any Director replacement in `transfers` (`role`, `pilot`, `from`, `to`, `direction`, `text`, `at`). A `keep` transfer requires a new revision and approval 2. A `restart` transfer requires a new Pilot and approval 1. After approval 1, use a separate authorized `director` slot for the revision and keep Pilot permissions unchanged. Bind the Audience only at Review, after the Director has received and watched the exact latest full preview. Another viewing requires permission for a new session and call and a new slot naming the exact `preview` ID.

### Workshop requests

In these Runs, the session that edits asks for Workshop work and never runs it. Use only the actions, fields and values the packet permits and the original contract's guide defines.

| Request | What the session sends | How it reaches the Workshop |
|---|---|---|
| New graphic | The request ID of one file in `requests/` | By ID alone. The user runs `gfx export`, the only command that reads `requests/` |
| `catalog find`, `range`, `pilot` or `preview` | The action and its permitted values. No file is written | The same values become the command's arguments, unchanged |

The Coordinator relays the request in the current Task, using the worker question method in the installed Orca guide, and changes nothing in it. No request holds a path, shell command or filter. The Workshop checks the assignment, packet and permission every time and returns an ID, a state or a cleaned error. The Director adds a returned graphic job ID to its own `edit.json`, then requests the range around it. A range or preview reaches the Director only after release and delivery.

| State | Meaning | Next step |
|---|---|---|
| `ready` | The result is registered. This grants no source footage and releases no copy | Use the ID |
| `held` | Permission, isolation or support is missing | Settle the cause without widening access |
| `failed` | The work stopped with a confirmed error | Fix the cause, then send only the affected request once under a new ID. Another retry needs the user's approval |
| `unknown` | Nobody can tell whether it finished | Do not send it again. Follow the recovery steps in the Workshop guide |

A graphic job belongs to one Run and one Pilot or revision. Once that is frozen, request the graphic again in the next revision. Never register a rendered graphic as a source or place it in `assets/`.

### Neutral wait

Send a worker or continued Director one neutral request first, with no film details, paths or user feedback. For example, "A follow-up is ready. Do not open files or media, and do not write anything. Ask the Coordinator for the packet through Orca's worker question and wait for the answer."

When the question arrives, compare the session identity in Orca's own record with the original receipt and [verify actual settings](capabilities.md#verify-sessions). In Protected mode confirm that the [protected boundary](capabilities.md#protected-boundary) still holds. In Personal bind the approved slot and complete delivery. Then release the packet as the native answer in that same Task. If Orca reports `started_fresh`, or continuity is uncertain, release nothing and stop. If the guide has no question method, stop before sending.

A replacement Director requires explicit user approval of the new session, scope and handoff. Record their words, time, old and new sessions and whether direction changes. Revoke the former packet and permissions first, then obtain fresh permission, assignment and releases. Never transfer frozen edits or graphics. With unchanged direction after selection, make a new revision and obtain approval 2. In every other case make a new Pilot and obtain approval 1.

### Frozen set

A Pilot or revision is frozen when its preview is made, not when it is approved. One Workshop job stores a copy of the edit, `timeline.json`, `preview.mp4`, the analysis, graphics, masks and materials behind them and `binding.json` under `private/renders/`. The binding ties their hashes to the source versions, protection and finishing decisions, releases, packet, output conditions and tool versions.

- Every edit binds each source ID to one version. If a bound version is missing or changed, hold the output. Unless that exact version is restored, register a new version, make a new revision and obtain approval 2.
- Record the revision, `preview_sha256`, `binding_sha256` and the output conditions with approval 2. From the freeze onward, do not run the analysis, graphic code, masks or tracking again for that revision.
- Revoking any release, packet, graphic job or material in a render also blocks the preview, its neutral copy and its Master. Keep the Director's packet and grants until Master is finished.
- Approvals, attempts, releases and revocations keep changing. Read them from `run.json` and the Workshop's current report, never from the frozen copy.
- The Workshop checks source files, edit, binding, Run, owner, mode, contract, engine, tools, approval 2, current permission and the single `running` attempt just before output and again before the file reaches its attempt path. It stops on any mismatch.
- Approval 3 also records the user's confirmation that they watched and heard the whole file at that path.

## Contract 1.6

Use the paired Workshop COVERAGE and BALANCED fields. For the worker-to-owner message only, send task, basis, cursor, change_set, pending, evidence_refs and usage_delta. Keep the Workshop action payload separate. For verified source listening group up to twelve 30-second windows per event. Keep each actual call and response. The owner compares them individually and registers listen_returns atomically. Adopt an event packet before handing the next one to that session. Act on worker_done immediately. Wake for evidence, decisions, adoption, defects, quota or conflict. Avoid repeated status reads and duplicate requests. On quota record waiting, last adopted work and issued-only windows. Wait for a native signal. Resume with the same grant. No account rotation, automatic purchase or new provider. Report uncertain waits immediately. Budget from direction message to actual first checked balanced delivery, including delays. Update at 240 minutes forecast and explain any 300-minute risk. Keep overall usage and missing roles visible. Preserve every required listening and output check.

### Palette 4 handoff

For 1.6 only, keep `listening_scope` and `listening_policy` fixed. After scoped analysis the owner registers `listening_plan` per Director, starting at revision 0 with matching Pilot events and links. For verified source mode include both Pilot task IDs and current bases in `listening_batch`. An adopted peer supplies its frozen basis and edit digest only. Request gaps for live Directors only. Recover only the current batch with its original ID and payload. Never reuse a superseded ID. Resolve issued audio before revising plans. Registration alone does not establish adopted coverage. Confirm readiness of the entire linked exchange before cut selection. Freeze the shared plan once either Pilot is adopted.

For two audio tracks with first stream index 1, only after explicit exclusion of track two for the named versions, submit a separate limits request with unchanged sources, models, external and first_audio_only={run,sources,text}. Do this before the first affected plan, even before Pilot selection. Other unresolved tracks block. Preserve linked exchanges across revisions and changes to limits for all surviving parts on the same source version and stream. On linked_context_required restore the original links or connect their replacement parts on the same source clock.

Before that first local plan, each Pilot without adopted survey evidence must record matching authorized observations in its own `coverage.json`. For Pilot and micro use only samples, indirect or mix without decisions. Include the file in outputs when used. Keep private reports separate and use issued observation IDs for story references. The balanced Director may add their own analysis to the revision report with the required decisions and notes. Use `listen_status` for current readiness while ledger progress shows `draft_analysis`. For verified mode or gaps beyond the assignment, adopt permitted Scout or Close look evidence first. Owner notes alone cannot resolve `analysis_required`. Hold the affected plan without widening access.

Use `"contract":"1.6"` on the matching sealed Run, retaining 25 fps and `music:[]`. After every draft change send the owner the current edit.json SHA-256. The owner revises the plan with `edit` and rechecks readiness **before** edit observations and snapshots. Complete all final required listening before worker_done and adoption. Submit edit.json, story.md and handoff.json with the snapshot ID as `handoff`, plus assigned coverage. Keep the five handoff fields and add trigger, intent (each 1–120 printable characters) and intensity (L1–L4) to each Beat. Give phrases a caption ID and reference it as kinetic, also as caption for emphasis. Camera presets resolve to zoom items. Retime uses kind retime, cut_id and global frames ending one tick after the original-speed return. Follow Workshop BALANCED and EFFECTS.

Record the actual zoned user selection time in `message_at` on the direction decision. It cannot precede the known delivery of the latest micro or, without a micro, the pair. Workshop binds style_basis to the chosen Pilot or matching micro. Send the chosen timing, focal words, camera recovery and authorized mix changes without exposing the other edit. The Director records like-scene comparisons in story.md before handoff. For large snapshots read change_counts and join_count, then the assigned report's change_set and joins. Check removed neighbours and shared style changes. Hints never clear required checks.

After applicable audio and screen checks, submit delivery_ready with target and screen_refs for each delivery. For pair and balanced only add direction_reviews in the same file order. Each has pace_ref, reaction_ref, type_camera_ref and decision=retain after repairs. Use timecoded owner note IDs, anonymous for the pair. Keep the Director's closed files unchanged.

For balanced add pilot_match_ref and exactly one of audience_task or owner_reason. Use the adopted Audience task only for that first matching render and hash. Otherwise record the actual state: later_revision for another render, unavailable when unassigned, pending while active, failed after failure, cancellation or expiry. Use restricted for access limits before adoption on that first file. Never carry reviews across files. Record shown only after delivery.

### Local and verified audio

Keep source_mode and output_mode fixed independently in the 1.6 Brief. Use local unless verified was explicitly selected with a supported route. Neither mode grants transmission. Never relax full, bypass a missing route for verified, or treat analysis as hearing.

- Local sources follow Workshop COVERAGE. Analyze all authorized sound and pictures before planning. Mark uncertain speech, emotion, comic timing, overlapping dialogue and consequential sound as risk. Use visible action and confirmed words to time phrase accents, reaction cuts and camera recovery. Never invent a punchline from a transcript. Review expanded and linked events together. Batch actual user listening reports with source_review (task, current basis, items of event, user_ref, note_ref, heard_all=true). Full requires every event. Hold unresolved exchanges and keep independent ready work moving. No source WAV or listening_batch in local mode.

For local selective planning, inspect the picture, word timing and 100 ms levels once more around ambiguous intervals. Compact source timing_cues suggest peak_ms, peak_word_ms, word_overlap_ms, rise_ms, up to two pauses_ms and words_per_s when available. These are timing hints only. For an empty transcript with confirmed incidental sound and no dependency on speech meaning, put context_ref on the event before registering it. Cite a shared neutral timecoded observation with evidence and reason. Never use this for failed transcription, declared risk, expansion or full listening. If meaning, tone or a critical sound remains uncertain, mark risk and request actual playback of the linked exchange together. Keep independent visible reactions expressive.

In local mode call output_status for each target. For every audio file inspect the actual encoded track, speech boundaries, sync, silence, peaks, joins and timed SFX against the reference. Hold any defect or missing technical evidence. Submit output_review with target, index, sha256, timecoded note_ref and heard_all=false for technical review only. Workshop checks continuity and decodes the track. Only after real complete listening use heard_all=true and playback_ref. Never transfer a review to another file. An approved absent track still requires output_listening with silent_decision. Never claim listening for that file. On output_track_missing restore the required audio and review the new file before delivery.

With technical=true, reviewed=false and listening_pending=true, ready permits continued checks. In story_checks keep every listening window and file index but submit method=technical and result=listen_pending for those windows. Preserve visual and other technical checks. In checks only confirmed SFX timing with unresolved mix taste can use technical / listen_pending. Do not claim listening. Finish output where required, then delivery_ready with screen_refs and required direction_reviews. Disclose pending indices at delivery, collect listening feedback with the blind choice, balanced feedback and conform approval. Keep private Pilots private. Record shown after actual delivery. Require the user's complete watch and listen confirmation on the latest Master for final acceptance. Verified output retains full receipt requirements.

In 1.6 read local_analysis, verified_source and verified_output separately. Stop on audio_route_unavailable without changing the request. Verified output_audio needs decision_ref for the separate transfer permission, file sha256 and recipient (model and effort). Always include the actual zoned value.delivered_at in shown. For final acceptance record user_ref and the user's watched_all=true and heard_all=true on the latest Master. Use heard_all="not_applicable" only for an approved missing track.
