# Capabilities and limits

## Review first

Do not run an exhaustive survey, scene detector or transcription pass. Use time clues and existing sound or scene information first. For assigned sources in the current group use survey --sources with --representative --compact, or a narrow observe for a known moment. For initial owner observations use narrow observe. Use one contiguous look for needed dialogue and response. Reuse the indexed evidence and existing --seen or --changes where eligible.

Discretionary revisits default to zero. Coordinator assigns one stable neutral event ID across both Pilots and revisions. Only for a consequential cut or actual quote use observe --source with --revisit EVENT --reason cut or --reason quote. Limit each to ten seconds, one attempt per event, two total before selection and five after across revisions. Consolidate requests through the shared authorized observer before binding Pilots. Never bypass with another ID or unmarked request. Stop earlier at time or token limits. Never retry for mood, humor or a failed guess. Omit unsupported quotations. Keep mandatory safety, coverage and explicit source requests separate. Report task --metrics revisits, actual tokens and render times when available for request to pair, selection to first preview and each feedback to revised file. Separate human waiting and unknown usage.

## Discovery budget in 1.10

For local selective sources, use a single shared survey. Use only the revisit budget above. Use Neon inside its existing Scout referral and permission limits. Do not repeat a failed interpretation on the same evidence. Restrictions, mandatory listening, source integrity and delivery safety remain binding. Keep 1.6 reporting and distinguish survey time from creative work where recorded. Compare similar shoots through pair, first full preview and Master, accounting for waits, revisions, missed exchanges and user feedback. Leave missing usage unknown. Do not spend an unused allowance by default.

Film Flow describes a production method. Actual access depends on the current Orca environment, the selected models and the project's Workshop. A model name alone does not prove that a session can see video or hear sound.

The instructions through [Timing and cost](#timing-and-cost) cover new v8 films. Use the original guide for [earlier contracts](handoff.md#resume).

## Before a new Run

- Check the selected project, selected project Skill, Orca entry instructions and actual Coordinator against [SKILL.md](../SKILL.md#roles-and-models). Film Me and Skill must both be `1.10.0`, workflow `v8`, contract `1.10`, engine `7`, palette `4`. Keep previous workspaces, caches and outputs separate. On any mismatch stop new entry, preserve ledgers and files, and never fall back to a global copy or downgrade a Run.
- Confirm the project's Workshop guide covers intake, restrictions, observation, evidence, profiles, blind comparison and frozen delivery. No temporary substitutes or mode switch. Verify the named paths, no conflicting open request, both Director routes and support for required effects and deliverables. If anything is missing, keep the Brief, explain the specific limit and hold the dependent work.
- Check the installed Orca guide and current binding before Run creation. For 1.10 the Coordinator runs `.venv/bin/python -m workshop session --inherit` on the same host at the Film Me root. Require evidence matching the active session, turn and project. Contradiction or unknown owner blocks creation.

## Verify sessions

1. Before creating or resuming a v8 Run, identify the current session from Orca's own record and compare its model and named effort with [the table](../SKILL.md#roles-and-models). Keep the Orca session ID as owner, distinct from Codex thread and turn IDs.
2. For a new film, if the Coordinator's values cannot be read automatically or do not match, keep the Brief and explain which session is needed. Do not ask the user for a session number, a screenshot of settings or a terminal command.
3. For a worker, read the actual values Orca reports for its Dispatch, such as `worker-show --dispatch DID --full --json` under the installed guide. If they differ from the request, stop that role, because a change of model is the user's decision. If Orca leaves them blank, record `unknown` and hold access until a live match.

Requested flags, defaults and a model's own claim are not reported values. Never record them as such.

**Resume only, contracts 1.0 to 1.3.** Every role needs confirmed actual settings before it receives a copy. Under 1.3, only if Orca omits the Coordinator's model or effort, use Film Me's read-only `.venv/bin/python -m workshop session` from its project root, with no arguments. Its `orca_session`, `thread`, `turn`, `source` (`codex_rollout`), `model` and `effort` must match the current session, this project and its active turn. Reject missing, ambiguous or conflicting evidence and stop. Never browse logs by date or title, and never grant home access to a Protected session. For a worker whose values Orca leaves blank, the user may confirm the model and effort on that chat's screen together with its session ID. Stop the role while any value stays unresolved.

## Permission

A request to make a film covers the default crew and the scenes and sound their work needs. Tell the user once that this material may reach the model providers, then go on without waiting. Running Orca locally does not keep model inputs on the device.

- Apply limits before observing or assigning. Preserve separate picture and sound ranges. A sound exclusion covers levels, transcripts and audio copies too. If a limit makes a step impossible, explain only that limit.
- Use only the material the assignment needs through the authorized model connection. No separate uploads, paid API calls, installations or alternate sessions.
- Extra charges, publishing, delivery outside the production and a change of model need the user's explicit request.
- If a permission prompt is denied, stop that work. Do not reach the same result through another tool, model or folder. Tell the user what remains blocked and what choice is available.

## Media access

**Contract 1.5.** Use the tools available in the assigned session during the actual work. Orca's request carries instructions. A path in it, a local player, a generated file or a tool description gives no evidence of what reached a model. Never run a trial call to find out. In Film Me use [these requests](handoff.md#observation-requests).

| Session | What to use |
|---|---|
| Antigravity · Helium or Neon | Use the timed samples and sound actually returned. Never assume fine seeking, a particular frame rate or an audio track. |
| Codex · Astra | Open images in time order with an image tool such as `view_image`. Read timing and transcript text. Audio support in a model catalog or API says nothing about this Orca session's tools. |
| Claude Code · Opus | Use `Read` for Workshop sheets and individual images, plus text for timing, levels and transcripts. Use full samples and short intervals for small expressions that resizing can hide. No direct listening. |

**Sound.** Request only the permitted interval. `--sound` provides level information. Add `--transcribe` for local speech timing. Keep “not requested”, “no audio”, extraction failure and transcription failure distinct. An empty transcript cannot establish silence. For a WAV, the Coordinator must first confirm a permitted tool that returns audio to this exact session and record it in the assignment. Only that tool returning the sound itself counts as hearing it. No WAV for initial owner observation, Pilot or micro work, or Opus. Never substitute a whole-source transcript or another copy.

**Judgment.** Use samples, words and levels to study timing. For 1.5.7 confirm the required listening scope before selecting cuts. A single frame cannot establish movement. Without direct sound, leave tone, voice quality, noise, overlapping speech and the actual mix open. Report what the tools returned, time gaps and any sound for the user to judge in the Pilot or full preview. If a required scene, effect or requested sound judgment lacks evidence, seek another permitted range that satisfies it. If none works, report the interval and reason, hold that decision and keep working elsewhere. No dependent edit goes forward as complete or adopted until the requirement is resolved. A necessary listening judgment remains in review if another authorized role or the user can supply it. Block when the needed sound or authorized route is absent. Before delivery follow the [owner's file-based cue checks](handoff.md#required-sound-in-the-actual-output). Defer mix preference alone after a confirmed match.

## Listening and limits in 1.5.7

For 1.6 use the [audio modes](handoff.md#local-and-verified-audio) instead of mandatory 1.5.7 audio transport. Retain all restrictions.

Check the actual user grant by recipient, purpose, original revision, stream and interval before assignment. Scout and Close look require their own provider permission. The owner must verify actual audio returns from permitted response metadata, without copying the sound. A returned file and a worker's statement alone cannot establish that binding. When this evidence or the necessary permission is unavailable, hold new editing and continue permitted preparation.

During handoffs or delays compare elapsed time, total tokens and tokens excluding cache reads. Include the listener, Coordinator, retries, failed work and changes between showing the pair and choosing a direction. Keep missing usage unknown. Aim first to avoid growth, then for a 10% reduction in each measure at equivalent quality and scope. Stop optional rerenders and repeated summaries first. With an explicit hard limit, hold further use of that resource if the remaining allowance or the next request cannot be bounded.

For source listening in 1.5.7, verify actual session, reported model and effort, user grant for recipient, purpose, source versions and sound intervals, and independent access to original response metadata. Bind `update.audio_tool` with `audio_scope={decision_ref,purpose:source_listening,sources:[{source,stream,sound}]}`. Time hints need separate `capture_scope={decision_ref,sources}` with revision labels. Unknown status suspends access. After reconfirming the same session and model, rebind each unchanged grant explicitly, including the same tool for audio. A running status alone cannot restore access. Revoke via null on the open assignment and update limits for prior material. Never expand or revive a revoked grant on the same task.

Use original audio only on the permitted Scout, Close look or selected balanced Director route. Keep Pilot, micro, initial owner and Opus free of WAV and Audience limited to the screening. The owner compares actual audio blocks to issuance and source PTS without receiving the recordings. With only a worker report, path or playback, hold as `audio_return_unavailable`. Never register unverified blocks or query private provider logs. Host support is unconfirmed.

## Role unavailable

| Role | Response |
|---|---|
| Scout, Close look or Audience | Skip an unavailable role. In local mode use scoped Director evidence where permitted. Hold unresolved dependencies. Verified requests require a permitted listener. |
| One or both Directors | Continue safe local preparation, hold the pair and report the limitation. Changing the comparison requires explicit user direction. Never convert a lone Pilot into approval 1 |
| Technical recovery | Report the error with what is already known |

## Blind roles

Compared candidates and the Audience give useful answers when they start fresh. Use a new session for each, and never give the Audience a session that worked on a Pilot.

- Both candidates receive the same neutral Brief, one shared event, the same unchanged [directing guide](directing.md), the same editing actions and separate output folders. Match the source versions, permitted picture and sound windows, sample times, transcripts and level information. If one lacks an input, use the common evidence for both. Preserve recorded sound in the rendered cuts.
- The Audience receives only samples from the assigned full preview, their preview times, permitted sound evidence and a short description of the intended viewer. Exclude source names, original footage, internal paths, production notes, edits and directing instructions.
- Leave out other candidates' work, model names, the Director's identity, user comments, earlier impressions and personal taste notes. The Audience also gets no Story or edit decisions.
- Use neutral file and Task names, and avoid links that lead back to a folder with excluded material.
- Match the [built-in palette](#project-graphics) and permitted local sound IDs. Never disclose a peer request, folder, private observation, track or cache hit. Give the Audience only the pinned first full balanced cut.

Blind work in a shared workspace is a handling rule. It cannot enforce session isolation.

## Project graphics

Film Me 1.6.0 supports [animated titles, subtitles and headings](directing.md#kinetic-type) through unpinned `titles[]` and referenced `type` styles. Keep pins still. Use `diary[]` on main picture cuts for bottom-center reflections. Only moving speech counts for `kinetic`. Use `kick` and `bounce` directly on speech only. Both Pilots and micro can use [native reactions](directing.md#reactions) without artwork or a VM. The Workshop does not provide dedicated exit presets, unbounded video freezes or free speed ramps, motion blur or music tracks. Hold unsupported mandatory effects. Follow the paired Workshop’s `EFFECTS.md`.

Both candidates use the same built-in caption emphasis, kinetic type, diary lines, native reactions, location pin, Zoom, Cutaways, transitions and approved short sound effects. Use the [new-film defaults and exclusions](handoff.md#run-record). Film Me can prepare its local vlog selection during the first Brief. Provide only the allowed IDs, purpose, duration and parameter ranges. Workshop checks the common palette, source, license, scope, expiry and hashes. Omit optional unavailable materials. Hold missing mandatory effects for a user decision. Never source arbitrary code, media paths, downloads or filters for comparison.

Only after approval 1, use custom graphics if supported by the project and its compatible offline 25 fps render VM. Run no graphic code on the host or in a model session. Never install, download or open a URL from the VM. Keep speech in `captions[]`, diary lines in `diary[]` and episode headings and place names in `titles[]`. A silent graphic cannot add sound or weaken a mask.

### Directing with graphics

Copy the list below only into a full-film packet when project graphics are permitted. Give the shared [directing guide](directing.md) unchanged to both candidates. Only the selected Director may receive instructions for custom graphics.

- Use a custom drawing only when it adds something to the scene. The assigned built-in treatments still apply. Look for missed timing and reaction opportunities before deciding to leave a passage quiet.
- Use only the actions and materials the project offers.
- Choosing a technique, changing one, drawing something new and leaving out an optional one are equal choices.
- Start from a line, a gesture, a reaction or a cut, so the movement answers something in the scene.
- Inspect the edited samples and speech timing before and after. If it hides a face, an action or a word, move or change it and inspect the join again. An optional one can also come out.
- Keep speech, reflections, titles, subtitles, scene headings and place names in their own native fields. Never draw them, a private name or a quote into a picture.
- Use the usual bottom-center speech baseline for diary text. Enclose each thought in a single pair of spaced parentheses through `diary[]`. Color the turning phrase in real speech and animate the whole caption in sync.
- When two angles share the frame, follow one conversation. Suggest that they are simultaneous only when a shared sound or action shows it.
- A custom graphic must remain silent, respect all required face masks and preserve what happened. Place permitted cues in the edit’s top-level `sfx` array.
- Use a template, font or image only when its license allows this use. If that is unclear, do not use it, and ask.
- Never drop or replace an effect the user requires. If it cannot be made, loses track of its subject or harms the scene, report the range and the reason, and wait for the user's decision on it.

### Reuse and withdrawal of graphics

What a Director makes stays in that film by default. Saving it for another film is a separate user decision that names the source and the allowed use. Approval 3 does not include it. A saved template holds adjustable source with its rights and dependencies, and no footage, transcript, dialogue, real place name or preview.

## Limits

| Item | Starting limit |
|---|---|
| Close look | Only ranges the Scout held back, up to 10% of the footage covered by Discover |
| Pilot | One per candidate. One [corrective replacement](handoff.md#pilot-repair) per side on identical evidence before the anonymous pair exists, including after adoption. A requested mixed excerpt is separate |
| Audience review | One |
| Retry of a confirmed transient local failure | Once after repair, only for a still valid assignment. Never resend a Dispatch to retry a tool |
| Total tokens and paid amount | Set by the user. Paid amount starts at 0 |

When a limit is reached, stop only that additional work. If the user set a total token or paid limit, hold a new call when it may cross the limit or when required usage cannot be measured.

## Partial work and failure

Read the returned JSON and exit code for v8 evidence, profile and delivery actions. Follow the Workshop guide for original task responses and earlier contracts. An absent status never implies success.

| Signal | Response |
|---|---|
| 0 `ready` | Use only the named result. Check `send`, `adopted`, `full_ready` and the decision record independently where applicable |
| 1 usage or malformed command | Correct syntax. Never infer a review result from absent JSON |
| 2 `review` | Complete the indicated judgment or missing proof within existing access. Only a private mask inspection can return unresolved mask footage |
| 3 `blocked` | Resolve authorization, missing media, unsupported formats or invalid references first. A rejected decision grants no approval |
| 4 `failed` | Preserve valid files. Both transient and permanent execution errors can fail. Only a confirmed transient local error qualifies for the single retry |
| 5 `unknown` or uncertain send | Reconcile the original request through the installed guide. No duplicate dispatch, assignment or output |

For partial work, name the missing range and hold dependent work. Technical recovery may advise on a sanitized codec or renderer error only. Give it no media, editing task or code changes.

Describe a failure precisely with its step, tool, source ID, range and error code or message. Remove secrets, account details and personal information before that text enters a report, packet, record or log. If an error exposes a secret, state only its kind and where it appeared.

Keep personal taste, source media, conversations, faces and locations inside the video project. Do not copy them into this Skill or its repository.

## Delivery

The v8 deliverable is a horizontal 1920×1080 movie at 25 fps with 48 kHz stereo. See [profiles](handoff.md#coordinates). For unsupported output return the supported choices. If the user still requires another format, keep the delivery blocked and record the change request separately. Never convert silently or change contracts. Report missing checks and reasons first. Release the file or path only after [Master review](stages.md#9-master). Keep publication separate from acceptance.

## Timing and cost

Use the original chat request as T0. After showing both Pilots, read `pilot_metrics` from the owner's `shown` response for that pair. Report time to both public copies (`pilot_elapsed_s`) and first recorded delivery (`pilot_shown_elapsed_s`) separately. Keep the comparison anonymous. Use only reported usage, including retries. Never wait for a billing screen, poll for tokens or delay adoption, rendering or delivery to collect counts.

Read owner `task --run ID --metrics --compact` once for totals. Omit `--compact` only for event, attempt or task detail. Read `shown_clock` to distinguish an actual `delivery`, the `receipt` time and a `legacy_record`. Its Pilot timing covers the first pair and its Pilot usage spans all Pilot attempts. For the first complete balanced file take the latest valid timestamp of complete coverage, story and effects checks, masks when requested and playable full file. Log delivery, selection, conform and Master times. Include all waits and initial and repeated source hashing. Never add overlapping durations to wall time.

Budget wall minutes from T0 through the first actual Master delivery. Include user and provider waits, source checks and retries. Record acceptance separately. These are planning limits by finished duration, never a duration requirement or measured throughput.

| Finished film | Both Pilots | Remaining survey | Edit and mix | Masks and balanced delivery | Conform and Master | Waits and repairs | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10 min ceiling | 15 | 20 | 25 | 20 | 20 | 20 | 120 |
| 60 min goal | 20 | 40 | 50 | 45 | 55 | 30 | 240 |
| 60 min ceiling | 25 | 50 | 60 | 55 | 70 | 40 | 300 |

Read `next_checkpoint` and the selected target's `checkpoint_remaining_s` at handoff. The cumulative working targets for first Pilot, balanced and Master deliveries are 15, 80 and 100 minutes for a ten-minute film and 20, 155 and 210 minutes for an hour. A negative value signals a delay against the plan. Check the cause, `goal_remaining_s` and the hard limit's `remaining_s` immediately. Do not poll.

Use the user's expected length or the current edit for planning. If neither exists, show both scenarios. At initial binding, each delivery or a material setback, read owner `task --run ID --budget` once. Use elapsed wall time and actual outstanding footage, decisions and output frames to update the forecast. Estimate remaining work from completed comparable pages or outputs, counting overlap once. With no comparable evidence say unknown. Flag a projected miss immediately with the limiting stage, remaining work and earliest supported delivery. A stopped clock or a different account cannot erase a wait.

Use the same selected session and approved model. Spend the first pass on ordered Workshop sheets, timed dialogue and event choices. Keep evidence IDs and short decisions in the assigned files. Exchange changed IDs, intervals and unresolved questions once. Never replay a whole log or every frame into a conversation. Request individual images for uncertain reactions, cuts, privacy and required detail. If late, reuse authorized work, omit optional passes and choose a supported cheaper display profile before assignment. Keep the edit timeline, all required evidence, actual output checks and approvals. Do not resend stalled work, silently replace a model or buy more capacity.

Read the per-task rows in `--metrics` for repeated work and missing usage. `all` counts worker tasks. `owner_source` covers the Coordinator's initial Workshop observations separately. Account for Coordinator tokens only with a separate attributable record. `referenced_frames` counts exact source matches kept off sheets. `edit_survey` counts receipted edit windows, pictures, sheets, pre-selection segment frames and mix windows. These measure local work including cache reuse. Report actual model delivery and usage only from attributable provider or worker records. Keep missing values unknown. Never infer a weekly allowance percentage from token totals or add cache reads twice.

In both metrics views, report nonzero `unverified_receipts` separately for source observations and `edit_survey`. Missing or inconsistent results stay out of local totals. Unsafe output paths make even pending receipts unverified. Keep `unknown` if the private receipts cannot be listed. Keep reported model usage unchanged. Skip preparations confirmed unpublished and legacy receipts missing both the publication marker and the folder.

Report both Pilots together and the whole film separately. Distinguish model input, output, cache reads and cache writes, images prepared and delivered, retries, waits, bytes hashed, extraction, observation, inference, tracking, rendering, rework and peak memory. Compare only like-for-like event, source, models, quality and timing. Separate cold and reused work. Leave unavailable figures `unknown`. Do not pay for reruns to fill gaps. Never send per-frame coordinates or call a model frame by frame for tracking.

Use `task --metrics --compact` for totals and the detailed report only to investigate a bottleneck. In a face event, `reused_face_cuts` counts resolved decisions within one assignment. `reused_cuts` counts matches with the adopted base. Keep these separate from delivered images, elapsed time and provider token usage. A matching count cannot quantify savings.

## Protected projects

**Resume only.** This part applies to a Run that already records contract 1.0, 1.1, 1.2 or 1.3. Never create a new film with it. Where it differs from the sections above, it wins for that Run.

The Run keeps its original Skill version, workflow, contract, engine, isolation rules, permissions and records. Contract 1.3 pairs with engine 5 and records `mode` as `protected` or `personal`. Contracts 1.0 to 1.2 have no `mode`, and all their protected Runs follow the rules for Protected mode. Reject missing, unknown or mixed modes under 1.3. Never switch modes or add one.

Use the original viewing rules and released copies throughout. Never use the 1.4 or 1.5 observation requests or count samples, text or levels toward required playback. Hold work and approvals that need picture or sound the role cannot play.

### Personal

Only for a 1.3 Run in which the user chose Personal for their own footage on a trusted device and accepted its risks. The shared account can expose originals, private records and other roles' work. Neither file boundaries nor network destinations are enforced, and recall of material already sent is uncertain. Never create `private/boundary.json` for Personal.

Only the local Workshop processes originals. The Coordinator may invoke approved local CLI actions by ID and receive IDs, states and sanitized errors. Use [Personal handoff](handoff.md#personal-handoff) for permission and delivery. Nobody may answer a user's confirmation for them. Never claim enforced blindness or independent viewing.

### Access boundary

A worker started with `--worktree current` may be able to open more than its packet. Neither that option nor written instructions isolate it. Protected mode needs an enforced boundary for every role. An earlier Run without a contract needs one for every blind role and every request confined to named folders. If the environment cannot hold a required boundary, stop before media access and explain the exposure.

### Protected boundary

Every model session in **Protected mode** works behind an enforced technical boundary, whether or not its role is blind.

| Who | Can open |
|---|---|
| Model session | Its own request and packet, the copies, notes and edits released to it, its output folder and the Run records it writes |
| Local Workshop and the user only | Originals, `input/`, `cache/`, all of `private/`, original names and paths, and any file not released to that session |
| Isolated renderer, when the project offers graphics | The source of one request, the approved local runtime, fonts and kit, and one empty temporary output |

- Permitted inputs are read-only. A session writes only to its assigned output and records. No session loads personal instructions, Skills or tools that the user has not allowed for that role.
- The approved model connection is the only outbound exception, and it reaches only its approved destination. A session's tools, the renderer and the Workshop have no outbound access at all.
- A model session asks for a Workshop action by ID. The action runs outside that session's access and returns IDs, versions, states and sanitized errors, never an original name, path or private record.
- Only the user and the local Workshop inspect originals. When a copy leaves a question open, the user looks in the Workshop's local review and returns the decision without the private detail.
- The boundary holds through Pilot, Review, every follow-up and handoff, Resume and Master. If the environment cannot enforce it for a role, block that role before any media access. The user's permission does not replace the boundary.

### Evidence for the boundary

In Protected mode, work continues only when every condition below is confirmed for the whole route. A refusal, an open question and a condition nobody can confirm all block it.

| Condition | What people confirm |
|---|---|
| Permission | The user has allowed the source range, each role and model on the route, and the purpose and limits for picture, sound and copies |
| Files | The user and the operator have read the actual isolation settings of every role. No path leads to another role's work, the host home folder, originals, analysis or personal Skills |
| Network | The actual VM or host policy lets only the approved model connection out, and only to its approved destination |
| Continuity | Orca can start the requested model and effort inside that boundary and return to the same Director session there |
| Tools | Every required engine is already on the device and its license allows this use |

- People gather this by reading the real settings. Do not simulate it, start a trial Task, attempt a forbidden access or write a script to produce it. An instruction, a worker option, consent or an empty transfer log is not evidence.
- Only the user writes `private/boundary.json`, and no model session reads it. The Coordinator learns only whether the route is cleared.
- Confirm again when a role or session changes and just before each follow-up. If a condition stops holding, stop that role and withdraw the copies it received.

### Releases

A release lets one recipient use one exact protected copy. The Workshop makes the copy on the device, records the release and places the copy in that recipient's packet folder. It fixes the source version, hash and ranges, the recipient's role, model, session and purpose, the faces and voices allowed, and the delivered file.

- Any change to a part needs another release. Approval 1 does not extend a candidate's release to the rest of the footage.
- If Orca reports a different model or a fresh session, the release does not carry over. Revoke it and stop that role.
- Releases cover proxies, range views, stills, sound, transcripts, notes, Pilots, neutral copies, previews, Masters and packet copies. A derived file never exceeds the permission of its inputs.
- A render with a newly drawn graphic goes to another model session only after the user has looked at it locally.
- Each delivery or reuse of a Master needs current permission for that exact file, recipient and purpose. Approvals 2 and 3 do not supply it. The user may watch the file locally without one.
- Permission to show a face does not cover a voice, a document or another person in the same shot.
- Read the current state just before delivery and before reusing a copy or cached file. Hold a range while its protection is uncertain. Pause delivery when a protected face, voice, location, document or name remains without permission.

### Revocation and exposure

A revocation takes effect at once and overrides earlier releases, approvals and cache entries. If protected material reached a recipient, follow this order.

1. Stop delivery, approval and publication of the affected files. Revoke the release and quarantine the copies and derived files.
2. Have the Workshop record the file hash, range, role, model, delivery time and what has been confirmed so far.
3. Tell the user at once without repeating the sensitive detail. Say that recall of material already sent cannot be guaranteed. Delete files or contact an outside service only on the user's instruction.
4. Return to the earliest affected stage. Any extra model call stays within the current permission and budget.

| What was affected | Continue from |
|---|---|
| Discover | New protected copies and release scope, then updated notes |
| Pilot | A new Pilot under the same protected conditions, then approval 1 |
| A graphic or the material it uses | A new Pilot or revision with the graphic made again, then the approval for that stage. An optional graphic may be left out instead |
| Edit or any later stage | A new revision, then approval 2 |
| Direction of the film | Approval 1 |

### Graphics in earlier Runs

Contracts 1.2 and 1.3 offer graphics only through [Workshop requests](handoff.md#workshop-requests), and the packet names the permitted actions and catalog scope. Keep graphics closed to compared candidates and the Audience, and do not mention them there. Never reveal catalog entries a session cannot use. The user carries the request bundle into a separate render VM and the result out. Every layer needs edit permission, including a shot hidden behind another. A retired item cannot be chosen for new work. A revoked item also blocks every revision that used it, any reuse and the Master.

## Contract 1.6

Before a paired start, verify model, effort, workspace, main session, provider thread, root turn and dispatch signals. Inspect local_analysis, verified_source and verified_output separately. Require independent audio return access only for verified operations. Both conversation origins require host binding. Retain the first turn as history. Recheck each owner turn and each worker grant at issue and transfer. A model change stops access. Use restrict to stop workers and wait for confirmed termination. Never migrate the Run or restore revoked grants. In verified source mode, if Gemini returns a URI or an offloaded file, stop. No fallback listener exists before direction approval. Preserve permitted local analysis only. After selection a separately authorized Astra Director may receive pending audio once the previous assignment is closed. Never send source WAV to the initial owner, a Pilot Director or Opus.

### Contract 1.6 cost controls

Use listen_status with page 0 for up to twelve pending rows, continuing next_page only for actionable gaps on the same basis. Never poll. Share event IDs, source references, uncertainties and authorized scopes once. Reopen changed or questionable evidence only. Keep required actual viewing and listening. Keep Director effort and identity. Skip repeat summaries, broad context dumps and duplicate imagery before reducing review.

On a real transition record observed phase_intervals through usage_delta or result as described in Workshop README. Read preview.phases and since_choice_phases. Report unknown causes separately. Never sum overlapping intervals or infer quota from cache counts. Use preview for the current selection through its first reviewed balanced delivery (240/300 minutes). The earlier Master targets_by_finished_minutes table is empty in 1.6. Separately aim for a first pair in 90 minutes, then 30–60, and compare equivalent runs for 30% fewer total and 20% fewer non-cache-read tokens, eventually 50% and 30%. These are goals, never stop conditions or measured gains. Report progress on actual milestones, not periodic status requests.
