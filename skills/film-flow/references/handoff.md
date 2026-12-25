# Handoff

Film Flow defines what these files mean. The Workshop guide defines commands, exact fields, supported effects and accepted values. Use only expressions the Workshop supports.

The sections up to [Resume](#resume) describe a new film under contract 1.4. [Earlier contracts](#earlier-contracts) is for resuming a Run that already records contract 1.0 to 1.3.

## Folders

Use the Orca Run ID as `RUN_ID`. Where the Workshop guide names another path, use that path.

```text
VIDEO_PROJECT/
  workshop/README.md
  input/                       read-only sources
  cache/                       proxies and render cache
  work/film-flow/RUN_ID/
    brief.md
    sources.json               input list made by the Workshop
    moments.md
    run.json
    packets/LABEL/             request text and the material it needs
    pilot/CANDIDATE/           one candidate's work
    revisions/r01/
      story.md
      edit.json
      audience.md              only on the revision the Audience sampled
  output/film-flow/RUN_ID/r01/a01/master.mp4
```

Pilot work, including its Story and `edit.json`, stays in `pilot/CANDIDATE/`. A named Director writes the full Story there before making the Pilot. A compared candidate writes only a short Story for the shared event. After approval 1, the chosen Director writes the full Story in `revisions/r01/story.md`, carries over what was approved and leaves the Pilot files unchanged.

## Writers

| File | One writer |
|---|---|
| `brief.md`, `packets/` | Coordinator |
| `run.json` | The Workshop creates it with `start` and records assignments and results with `task`. The Coordinator updates only what the guide leaves to it |
| `sources.json`, previews, timelines and other renders | Workshop |
| `moments.md` | The first viewer named in Discover, then the chosen Director after a recorded transfer |
| `pilot/CANDIDATE/` | The Director or candidate assigned to that folder |
| `story.md`, `edit.json` and graphic sources in `revisions/` | Chosen Director |
| `audience.md` | The Audience is the author. The Coordinator only files the unchanged text |

A shared timeline, cache or editor autosave location also has one writer at a time. For any transfer, the earlier writer stops first, and the Coordinator records the change before the next writer starts.

## Packets

Write a self-contained request with only these parts.

- Goal and the user decision that will follow
- The cuts, ranges, sound and words this work needs
- One output folder, plus `moments.md` when this worker is its current writer
- Required result and the point at which to stop. For a Pilot or revision, that is the finished `edit.json`
- Limits the user set, such as a forbidden scene or a face to hide
- What to report, including samples actually read, direct and indirect sound evidence, gaps, decisions still open, outputs and sanitized failures

The Director's packet includes [directing](directing.md). Copy it unchanged into both packets for a comparison. A follow-up names the approved Pilot or revision, includes the user's exact words and lists the next stop. It does not repeat the whole history.

Give a worker the footage its request needs and nothing more. No permission record, release ID or list for the user to approve goes with it.

### Observation requests

For Film Me contract 1.4, include the instructions directly in the request. A worker may have no access to this Skill. Give it the Run and Workshop task IDs, its allowed source versions and separate picture and sound intervals, and a command for each target it needs. For Audience omit all source details. Give neutral IDs, the preview duration and command and a short description of the intended viewer. Include the interval limits below, the image tool to use and whether a specific audio tool is allowed, following [Media access](capabilities.md#media-access).

> If the Coordinator has yet to bind your session, ask through this Task and wait for the answer. Run the supplied observation commands from the project root. Read `observation.json` under the returned `path`, relative to your assigned output folder (Run root for initial owner observation). Open each `picture.frames` file in `at_ms` order with your image tool. Where available, read `sound.levels` and `sound.transcript.segments`. Only count `sound.file` as heard if the permitted tool returns the audio itself. Report the intervals you read, direct sound if any, indirect evidence, gaps and unresolved decisions in your notes or reply. Stop affected work on errors or stale access and report the interval and sanitized reason. Never open other files to get around a limit.

Add only the matching role instruction.

| Role | Text to include |
|---|---|
| Scout | Sample by event at 1–2 fps. Mark dialogue and reactions with source times in `moments.md`. Flag uncertain causes or fleeting expressions for closer attention and stop. |
| Close look | Revisit only the flagged source ranges with the supplied context. Compare several frames around the reaction at 5–12 fps. Return a separate timed opinion and its limits. |
| Director | Inspect both sides of each cut and line with the permitted frames and speech timing. Sample your own edit in adjacent ranges in order, then revisit changed joins. Mark sound you cannot judge for the user. Seek an allowed alternative for any unresolved requirement, otherwise report it and withhold the dependent edit. Stop at the finished `edit.json`. |
| Audience | Follow this preview once in order. Return only your first impressions with preview times, what kept your attention or confused you and what you missed. Limit comments to the portion you received. No score or edit advice. |

For example, the owner chooses an event, a Director cuts it and an Audience member follows a later full preview. Give each **only their own** commands. The Director's second line uses edit time. Audience starts at zero and advances by adjacent intervals through the assigned duration, shortening the last interval to fit.

```bash
.venv/bin/python -m workshop observe --run jeju --source S001 --from-ms 0 --to-ms 20000 --sound

.venv/bin/python -m workshop observe --run jeju --task dir-a --source S001 --from-ms 12000 --to-ms 15000 --fps 6 --sound --transcribe
.venv/bin/python -m workshop observe --run jeju --task dir-a --edit --from-ms 0 --to-ms 2000 --fps 12 --sound

.venv/bin/python -m workshop observe --run jeju --task viewer --preview --from-ms 0 --to-ms 20000 --sound
```

Use adjacent half-open intervals in milliseconds, up to 30 seconds each. Picture defaults to 1 fps. Use integer rates through 24 fps with at most 48 requested frames per interval (4 seconds at 12 fps, 2 at 24). Split longer ranges. Omit all sound flags for picture alone. For sound alone use `--no-picture --sound`. Add `--transcribe` or, only where authorized, `--audio` to `--sound`. Keep generated material in the project and use only the current response. Do not treat requested density as observed frame times.

> S001 12–15초 표본에서 고개를 돌린 모습이 보입니다. 전사상 말끝은 13.2초입니다. 말투와 현장음은 직접 듣지 못했습니다.

If the user specifically requires a judgment about overlapping speech here and there is no usable alternative, report “S001 12–15초에 두 목소리가 겹치는지 전사와 음량만으로 판단할 수 없어 이 컷을 보류합니다.” Keep working on other cuts. An ordinary listening gap alone goes to the user with the Pilot or preview.

## Assignments

The Coordinator records each assignment, update and result with `python -m workshop task --run RUN_ID --file TASK_FILE`. The Workshop enforces that order, and `workshop/README.md` defines the JSON fields and states. An assignment ties one request ID to these facts.

- The worker's session and role
- The cut references and the instruction
- The file revision of every source it uses
- The edit revision of every cut it works on

Before sending work, look for an open request for the same film.

| What you find | Do this |
|---|---|
| An open request whose ID, worker, source revisions and cut revisions all still match | Reconnect to it. Do not send it again |
| An open request with any value changed | Mark it expired. Keep a late result out of the edit, cache and approvals. Assign the changed work under a new ID once the old run has finished or been cancelled |
| A request whose state is unknown | Hold it and follow the installed Orca recovery guide. Do not assign the same work twice |
| A finished or cancelled request | Assign new work under a new ID |

A reassignment that adds cost needs the user's decision.

### Bind the observation

1. Apply the user's limits first. Only the recorded owner may omit `--task`, for initial `--source` observation during `prepare` before any assignment, or after all Scout and Close look tasks have closed and no other role has been assigned. Never omit it to recover a refused request.
2. Use `task` action `assign` as described in the Workshop guide. Give source readers explicit `sources` and permitted media ranges. For a comparison, assign both Directors before either observes and keep the same evidence for both even after one finishes. Never use `neutral` to pair Pilots based on different evidence. If the user requests a new event or direction, finish or cancel the old assignments through the normal process, preserve the Pilots and use fresh request IDs and folders under the existing Pilot and cost limits. Assign Audience only the current adopted full preview's `base`, such as `revisions/r01`, without `sources` or `cuts`. It uses `--preview` exclusively. Stop on a changed revision.
3. Dispatch only on `send: true`. When Orca identifies the worker, record its actual session and Dispatch with `task` action `update`. Only a matching `assigned` or `running` session may observe. For a permitted direct sound route, include both the confirmed tool ID in `audio_tool` and the actual `session` in that update. Otherwise omit the tool and WAV request. If the tool becomes unavailable, clear it with `"audio_tool": null`. Answer the worker's binding question in the same Task. Never send a duplicate assignment.

**Revision example.** Even a short `--edit` render checks the media references of the **whole** edit in the Director's assigned folder. To revise only cut C03 and inspect the finished film, name C03 in the instructions. If the entire prior revision is needed and permitted, assign its `base` without filtering `cuts`. Add only the explicit `sources` ranges needed beyond it or for direct source observation. If `cuts` is restricted, the remaining references must fit explicitly assigned picture and sound ranges too. Hold the affected edit if permission is insufficient.

### From edit to full render

1. The Coordinator assigns the task and updates it as Orca reports the worker and its state.
2. The Director uses `observe --edit` for range renders and `cue` for caption timing before adoption, then hands in `edit.json` and stops. Observation never completes a render request or grants approval.
3. After a successful `worker_done`, the Coordinator reads the output, checks the request still matches and all requirements are settled, then records the task result. Proceed only if the Workshop returns `adopted: true`. Do not set this field in the request. Never mark a failed, partial, expired or blocked edit complete or adopt it.
4. Only then does the Coordinator run the full `pilot` or `preview`. In a comparison, it adopts and renders both edits, then runs `neutral`.
5. The Coordinator shows the user the result and asks for the decision.

Adoption takes the edit in. It is not a user approval or a verdict on the film. A later edit goes through the same steps before its full render.

## Continue the same Director

One follow-up carries one user decision and covers every stage up to the next one.

1. Confirm that the Director's previous work has finished and that its output has been read.
2. Send the request to the Director's Dispatch with the approved Pilot or revision, the user's exact words and the next stop.
3. Read Orca's send receipt. If it shows the same session, record the new Task and Dispatch IDs and wait for the native signal.
4. If Orca reports `started_fresh` or another session, end that work in the way the guide provides. Tell the user that the Director's session was lost and ask whether the same model may carry on from the Story, the edit and the approved direction.

If the send result is unclear, treat it as unknown. Do not poll, resend or reassign the work. The same Dispatch target or model does not prove that the original session is still there.

## Coordinates

Moment notes use milliseconds from the first displayed frame of the source. Cuts use the source presentation timestamp, called PTS, and its time base. A range includes its start and excludes its end. Picture and sound have separate ranges. A still image stays on screen for the time set in the edit.

Do not convert variable frame rate cuts through an average fps. If a proxy time cannot lead back to its source, rebuild the proxy before using it.

This `edit.json` example lets the sound begin one second before the picture and continue one second after it. It shows the idea. The Workshop guide has the exact fields.

```json
{
  "rev": "r01",
  "sequences": [
    {
      "id": "Q02",
      "change": "A sleepy arrival becomes a shared joke",
      "cuts": [
        {
          "id": "Q02-C03",
          "source": "S014",
          "video": { "in_pts": 73800, "out_pts": 78600, "time_base": "1/600", "place_ms": 41200 },
          "audio": { "in_pts": 5856000, "out_pts": 6336000, "time_base": "1/48000", "place_ms": 40200 },
          "transition": "cut",
          "captions": [{ "text": "우리 여기 왜 왔지", "in_ms": 41500, "out_ms": 43300 }],
          "color": "dawn-match",
          "effects": []
        }
      ]
    }
  ]
}
```

The matching timeline places that cut at 41200–49200 ms for picture and 40200–50200 ms for sound. Use it to turn a time the user mentions back into a cut.

## Cut effects

`effects` is empty by default, and the film shows people as they were filmed. Add an effect only for the person and range the user asked to hide, on the cut with that `id` in `edit.json`.

```json
{"id":"c7","effects":[{"type":"face_blur","target":"left_person","start_ms":0,"end_ms":1800}]}
```

- Time starts at 0 on the cut's first displayed frame, after any speed change. For a cut at normal speed that begins at 10 seconds in the source, `[0, 1800)` covers the source from 10 seconds up to, but not including, 11.8 seconds. When the speed changes, follow the timeline.
- Positions are normalized to the frame after rotation and before the crop. The Workshop carries them through crop and zoom.
- If it is unclear who should be hidden, ask once about clothing or position. Never ask for a name or an identity check.
- If tracking slips, choose another shot or framing. Ask the user only when a required scene cannot be saved any other way.
- When the cut's source, range or speed changes, make its effects again. Old positions do not carry over.

The effect hides a face in the finished film. It does not hide that face from the models that work on the footage. Say so when the user asks to hide someone, and leave those scenes out of model work if the user objects.

## Source versions

The Workshop gives each file a stable internal ID and notices a change by its location on disk, size and modification time. A file swapped without changing any of these can go unnoticed, so do not promise otherwise.

When a used file has changed, hold only the work that depends on it. Its frame times, effects, cached files, renders and later approvals expire. Recalculate them and continue from the point shown in [What a change reopens](stages.md#what-a-change-reopens). Leave unrelated scenes alone.

## Revisions and attempts

- A revision such as `r02` is one version of the edit. Until its full preview is made, the Director keeps editing that same revision. After that, any edit change creates the next revision with its own full preview and approval 2.
- An attempt such as `a02` is another output of the same approved revision under the same output conditions. Keep a failed attempt and use the next empty folder.
- Approval 2 names one revision. Approval 3 names one Run, revision, attempt and path. Approval of `r02/a02` does not cover `r02/a01`.
- Put other requested deliverables in the same attempt folder.
- When a render fails, keep the edit and every successful file, fix the cause and resume from the failed job. If the same failure returns, tell the user before trying again.

## Frozen previews

A full preview and its Master come from the same edit. When the preview is made, the Workshop fixes the file revisions, chosen ranges and frame times, effects, sound, captions, graphics and output conditions it used. The Master restores that set and changes nothing creative. If a file in the set has changed, make a new revision instead of the Master.

## Run record

`start` writes the fixed fields once: the Run ID, owner session, workspace, film key, `skill_version` 1.4.1, `workflow` v7, `workshop_contract` 1.4 and `engine` 6. There is no `mode`. Do not write or change these by hand. If one is missing, damaged or unknown, stop and report it instead of guessing.

Keep the rest of the record current enough for the next safe action to be clear, using the fields in the Workshop guide.

- Current stage, latest revision and next action
- Director's session, and the direction the user chose
- Open requests, and output attempts with their results
- The user's exact approval text, its time and the Pilot, revision or file it refers to

`owner` is the Coordinator session that created the Run. `director` is the worker session the user chose. During a comparison, list candidates by neutral labels, and never place the name map in a candidate's packet or a file shown to the user.

Record tokens, work time and user waiting time only when Orca reports them. Write `unknown` otherwise, and do not add parallel Task times together as elapsed time.

## Resume

1. Read `workshop_contract` in `run.json` and follow that contract. Never infer it from another field, add a missing one or edit an old record to match a newer version.

   | Recorded contract | Continue with |
   |---|---|
   | `1.4` | Use the sections above for `skill_version` 1.4.1. For 1.4.0, keep the original Skill and Workshop instructions. |
   | `1.3` | [Earlier contracts](#earlier-contracts), in the recorded `protected` or `personal` mode |
   | `1.0`, `1.1`, `1.2` | [Earlier contracts](#earlier-contracts), without adding a `mode` |
   | None, in a v7 Run | Its original Skill and Workshop guide, including any limit the Brief set on folders and blind roles |
   | Damaged or unknown | Stop and report it |
   | v3 to v6 workflow | Its original environment only. Do not copy its code or convert its records |

2. The session recorded as `owner` resumes the Run in its original workspace. The Coordinator cannot be replaced, and a Director does not resume or schedule a Run. If this is another session, tell the user which film session to open.
3. Compare the record with the actual Orca Task state and apply the [assignment table](#assignments). If a writer may still be active, do not start another.
4. Pick up at the next unfinished step and tell the user which decision comes next.

To make a finished or cancelled film again, start a new Run with `--restart OLD_RUN_ID`. Take only the footage the user names and the direction notes. Approvals, permissions, frozen previews and work state stay with the old film, whose files remain unchanged.

## Earlier contracts

**Resume only.** Use this part for a Run that already records contract 1.0, 1.1, 1.2 or 1.3, together with [Protected projects](capabilities.md#protected-projects) and its [stage conditions](stages.md#protected-projects). Prefer the Skill copy the Run started with. When only this copy is loaded, these rules carry the old contract forward. Where they differ from the sections above, these win. Do not use the commands here for contract 1.4.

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
