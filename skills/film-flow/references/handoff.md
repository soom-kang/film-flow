# Handoff

Film Flow defines what these files mean. The Workshop guide defines commands, supported effects and accepted values. Use only expressions the Workshop supports.

## Folders

Use the Orca Run ID as `RUN_ID`. Create folders when they are needed.

```text
VIDEO_PROJECT/
  workshop/README.md
  input/                       read-only sources
  cache/                       proxies and render cache
  work/film-flow/RUN_ID/
    brief.md
    sources.json
    moments.md
    run.json
    receipts/TASK-DISPATCH.md
    packets/LABEL/             request text and scoped input copies
    pilot/CANDIDATE/           private candidate work
    revisions/r01/
      story.md
      edit.json
      timeline.json
      preview.mp4
      audience.md              only on the revision the Audience watched
  output/film-flow/RUN_ID/r01/a01/master.mp4
```

A [protected project](capabilities.md#protected-projects) moves every Workshop result out of the folders a model session can open. `pilot/CANDIDATE/` and `revisions/r01/` hold only what their writer puts in, such as `story.md` and `edit.json`, plus `audience.md` when filed. The Workshop reads the edit there and writes nothing back. Everything it makes stays in `private/`, which only the user and the local Workshop can open.

```text
work/film-flow/RUN_ID/
  packets/LABEL/               request text and released copies
  pilot/CANDIDATE/             edit inputs only
  revisions/r01/               edit inputs only, and audience.md when filed
    gfx/GRAPHIC/               editable source, when the project offers graphics
    requests/REQUEST.json      in Film Me, one gfx request each, never reused
  private/
    graphics/JOB/              fixed source, silent result and its history
    renders/pilot/CANDIDATE/   preview.mp4, timeline.json, frozen/, binding.json
    renders/revisions/r01/     the same files for that revision
    neutral/LABEL/             neutral Pilot copies
```

`private/` also holds local protection decisions, holds, releases, revocations and exposures. [Frozen previews](#frozen-previews) describes the files under `renders/`, and the Workshop guide names any other file. A session sees its own Pilot, range or preview only as a copy released to it in `packets/`.

`gfx/` and `requests/` follow the same pattern in a named Director's `pilot/CANDIDATE/`. In Film Me, `requests/` holds only `gfx` JSON files. Every other action is relayed as command arguments and leaves no file there. A compared candidate has no `gfx/`, and it can ask only for the actions in its packet. The [Workshop requests](#workshop-requests) section explains both folders.

Pilot work, including its Story and `edit.json`, stays in `pilot/CANDIDATE/`. A named Director writes the full Story there before making the Pilot. A compared candidate writes only a short Story for the shared event. After approval 1, the chosen Director writes the full Story in `revisions/r01/story.md`, carries over what was approved and leaves the Pilot files unchanged.

## Writers

| File | One writer |
|---|---|
| `brief.md`, `sources.json`, `run.json`, `receipts/`, `packets/` | Coordinator. In a protected Film Me Run, the Workshop alone writes `sources.json` |
| `moments.md` | The first viewer named in Discover, then the chosen Director after a recorded transfer |
| `pilot/CANDIDATE/` | The Director or candidate assigned to that folder |
| `story.md`, `edit.json` in `revisions/` | Chosen Director |
| `gfx/` and `requests/` in an edit folder | The Director assigned to that folder. A request is written once and never edited |
| `audience.md` | The Audience is the author. The Coordinator only files the unchanged text |
| Preview, `timeline.json` and other renders | One Workshop job assigned to that revision. In a protected project it writes them under `private/`, never in the edit folder |
| `private/renders/` with `frozen/` and `binding.json` in a protected project | The same Workshop job that makes the preview |
| `private/graphics/` and saved templates | Workshop. The renderer hands back one silent result and cannot write there |
| Released copies in `packets/` and media filed between folders in a protected project | Workshop, when the Coordinator requests it by ID |
| `private/` in a protected project | Workshop, except the files its guide reserves for the user. In Film Me, only the user writes `private/boundary.json`, and no model session reads it. New records are added and earlier ones are kept. Nothing here is stored in `cache/`, so clearing the cache never removes a decision |

A shared timeline, cache or editor autosave location also has one writer at a time. For any transfer, the earlier writer stops first, and the Coordinator records the change in `run.json` before the next writer starts.

A blind role writes only inside its isolated output folder. The Coordinator files a candidate's work unchanged in `pilot/CANDIDATE/` and the Audience's text unchanged as `revisions/REV/audience.md`.

## Packets

Write a self-contained request with only these parts.

- Goal and the user decision that will follow
- Permitted inputs with exact paths, source versions and any access boundary
- One output folder, plus `moments.md` by exact path only when the table below allows it
- Required result and the point at which to stop
- Protection rules, usage limits and forbidden actions
- What to report, including ranges watched, ranges heard, output paths, limits and exact failures without secrets or personal details

`moments.md` is the only file a worker may write outside its output folder. Workshop jobs still use the cache under the writer rules above.

| Worker | Output folder | May also write |
|---|---|---|
| Scout | Its own packet folder | `moments.md` |
| Named Director, through Pilot | `pilot/CANDIDATE/` | `moments.md` when footage is small |
| Compared candidate, before the choice | Its isolated output folder | Nothing |
| Chosen Director, after approval 1 | `revisions/REV/` | `moments.md` when recorded as its current writer |

The Director's packet includes [directing](directing.md). Copy it into both packets for a blind comparison. The packet released in a follow-up names the approved revision or Pilot, includes the user's exact words and lists the next stop. It does not repeat the whole history.

### Protected packets

In a protected project, a packet holds only released copies and names each source by its ID, version and range. Leave out original file names and paths, coordinates of people or places, tracking data, frame records, held ranges and the release history. State only the limits the worker needs. The Coordinator's private receipt links each copy to its release ID and file hash.

The Coordinator writes the request text and names each copy by release ID. The Workshop places the copies in the packet and files rendered media, so the Coordinator never handles a file released only to another role. This applies to every packet, including those for Review and a continued Director. Release a packet only while the [protected boundary](capabilities.md#protected-boundary) holds for its recipient.

What a packet holds also limits what its recipient can edit. The Workshop uses only the source ranges delivered there as proxies, range views or stills, with the faces hidden and the sound removed as in those copies. A transcript, note, `timeline.json`, graphic, catalog entry or finished render opens no further source material. Leaving the packet out of a command does not lift this limit when the edit folder has an assigned recipient.

An observer writes judgements the Workshop asks for, such as orientation or clock notes, in its own output folder. The request lists every photo and video that still needs an [orientation result](stages.md#orientation-before-edit), including unused ones. When the Coordinator is the first viewer, it uses a packet folder of its own. The Workshop publishes adopted judgements as a new local analysis version. If a judgement changes how a source is shown, hold the related releases, notes and derived files until they are updated.

When a Director may use [project graphics](capabilities.md#project-graphics), its packet names the permitted actions, the catalog scope and which effects the Brief requires. Include this text.

> Choose a technique from the list you were given, or draw a new graphic, only when a scene needs it. Watch the permitted range to see whether faces and sound stay alive. When the scene is better without an optional effect, take it out. Never leave out or replace a required effect. If it cannot be made, loses its subject or harms the scene, stop work on that range, report the range and the reason, and wait for the user's decision.

Leave all of this out of a blind packet and do not say that anything was left out.

### Workshop requests

In a protected project, the session that edits asks for Workshop work and never runs it. The packet names the permitted actions. The Workshop guide defines their names, fields and accepted values. Use only those. Film Me v1.2.0 takes two kinds of request.

| Request | What the session sends | How it reaches the Workshop |
|---|---|---|
| New graphic | The request ID of one file in `requests/` | By ID alone. The user runs `gfx export`, the only command that reads `requests/` |
| `catalog find`, `range`, `pilot` or `preview` | The action and its permitted values, such as the packet, the candidate or revision, a range in ms or search words. No file is written | The same values become the command's arguments, unchanged |

1. For a graphic, the Director writes the source in `gfx/` and one request in `requests/`, inside its own edit folder. Changed content needs a new ID. No request of either kind holds a path, shell command or filter.
2. A local relay passes on the ID or the permitted values. Without one, the Coordinator relays them in the current Task, using the worker question method in the installed Orca guide. If neither works, the request stays held. An action or value outside the packet is not passed on.
3. The Workshop checks the assignment, packet and current permission every time, then returns an ID, a state or a cleaned error. Several requests can go together, and each gets its own answer.
4. For a graphic, the Workshop registers the silent result and returns its job ID. Nothing is in the film yet. The Director adds that ID to its own `edit.json`, then requests the range around it, including the talk before and after. Only then does the Workshop compose the graphic into that range. A range or preview reaches the Director only after release and delivery.

Relaying creates no Task, permission or design approval. The Coordinator does not change a request or open a result released only to the Director. Only the Coordinator may ask for a Master or for a template to be saved.

| State | Meaning | Next step |
|---|---|---|
| `ready` | The result is registered. This grants no source footage, releases no copy and says nothing about quality | Use the ID |
| `held` | Permission, isolation or support is missing | Settle the cause without widening access |
| `failed` | The work stopped with a confirmed error | Fix the cause, then send only the affected request under a new ID, within the [retry limit](capabilities.md#limits) |
| `unknown` | Nobody can tell whether it finished | Do not send it again. Follow the recovery steps in the Workshop guide |

A graphic job belongs to one Run and one Pilot or revision. Until that Pilot or revision is [frozen](#frozen-previews), change the graphic in the same edit folder, request it under a new request ID and put the new job ID in `edit.json`. Once a revision is frozen, carry the source into the next revision, request it again there and take the new full preview to approval 2. A frozen Pilot is never edited. Its graphics are requested again in `r01` after approval 1, or in another Pilot the user has approved. Never register a rendered graphic as a source or place it in `assets/`, because that cuts it off from its history and from withdrawal.

## Continue the same Director

A follow-up may reach a Director whose last Task has finished. Orca may then report `follow_up`, `reopened` or `started_fresh`. The same Dispatch target or model does not prove that the original session is still there. Use the worker question and answer method in the installed guide, and do not invent syntax. If the guide has no such method, stop before sending and ask the user.

1. Confirm that the previous writer has settled and that its output has been read. Confirm that current permission covers every file, media item and write in the next packet. In a protected project, also confirm that the [protected boundary](capabilities.md#protected-boundary) still holds for that session. If it does not, stop before sending. Permission from the Pilot does not grow by itself. The chosen Director gets a new packet and new permission for the full work, including any [project graphics](capabilities.md#project-graphics).
2. Send one neutral request to the Director. Its subject and body contain no film details, paths or user feedback. For example, "A follow-up is ready. Do not open files or media, and do not write anything. Ask the Coordinator for the packet through Orca's worker question and wait for the answer."
3. When the question arrives, read the send receipt and the session identity in Orca's own record. Compare that identity with the Director's original receipt. The worker's own claim is not enough.
4. If Orca confirms the same session, record the current IDs and release the scoped packet, including the user's words, as the native answer in that same Task.
5. If Orca reports `started_fresh`, or continuity is uncertain, release nothing. End the waiting work in the way the guide provides and stop. Continue only after the user explicitly approves a new session and its scope.

Make one send per user decision. The answer in step 4 belongs to that Task and is not a second send. If the send result is unclear, treat it as unknown. Do not poll, resend or reassign the work.

If a follow-up returns a new Task or Dispatch, record the new IDs for that work and keep the earlier IDs. If Orca does not report one, write `unknown`.

## Coordinates

Moment notes use milliseconds from the first displayed frame of the source. Cuts use the source presentation timestamp, called PTS, and its time base. A range includes its start and excludes its end. Picture and sound have separate ranges.

Do not convert variable frame rate cuts through an average fps. If a proxy time cannot lead back to its source, hold that cut. When a proxy setting changes, rebuild the related proxy and moment notes. When a source changes, follow [source versions](#source-versions).

An entry in `sources.json` can look like this.

```json
{
  "id": "S014",
  "path": "input/day2/harbor_014.mov",
  "version": "card copy 1",
  "rotation": 0,
  "video": { "time_base": "1/600", "first_pts": 0 },
  "audio": { "time_base": "1/48000", "first_pts": 0 },
  "proxy": { "path": "cache/S014-p1.mp4", "settings": "p1", "offset_ms": 0 }
}
```

In a protected project, leave out the source `path` and name the proxy by ID instead of its `cache/` path. The Workshop keeps the link to the original in `private/` and finds it by source ID and version.

This `edit.json` example lets the sound begin one second before the picture and continue one second after it.

```json
{
  "rev": "r01",
  "sources": { "S014": "card copy 1" },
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
          "protection": []
        }
      ]
    }
  ],
  "music": []
}
```

This is the general shape. A protected project's guide may require more fields, such as its contract, graphics and scene effects, and rejects fields it does not know.

The matching `timeline.json` connects preview time to the cut.

```json
{
  "rev": "r01",
  "items": [
    { "cut": "Q02-C03", "video_ms": [41200, 49200], "audio_ms": [40200, 50200] }
  ]
}
```

## Source versions

A source ID and version together name one exact file. Never reuse a version name. When a file is replaced or exported again, the Coordinator lists it through the Workshop as a new version and keeps the old entry.

Every `edit.json`, including the one behind a Pilot, binds each source ID it uses to one version. The binding does not change after its preview is made, and approval of that preview covers only those versions. Before Master, the Coordinator reads the approved bindings beside `sources.json` and the Workshop's current source listing. Master uses only the approved versions.

If a bound version is missing or changed, hold the output. Unless that exact version is restored, approvals of previews that depend on it no longer apply. Continue in this order.

1. The Coordinator records the new version and has the Workshop make its proxy.
2. The Director becomes the recorded writer of `moments.md` if needed, updates the affected notes and edits again from the new source references.
3. The Director rebuilds the affected cuts and their joins, then makes a full preview in a new revision.
4. The user gives approval 2 on that revision. If the direction changes, return to approval 1 first.

## Revisions and attempts

- A revision such as `r02` is one version of the edit. Until its full preview is made, the Director keeps editing that same revision, and any changed Workshop request takes a new request ID. After the preview is made, any edit change creates the next revision with its own full preview, and that revision needs approval 2.
- An attempt such as `a02` is another output of the same approved revision under the same output conditions. Keep a failed attempt and use the next empty folder.
- Approval 2 names one revision with its bound source versions. Approval 3 names one Run, revision, attempt and path. Approval of `r02/a02` does not cover `r02/a01`. In a protected project, approval 3 also requires the user's [full viewing](stages.md#9-master) of that exact file.
- Put other requested deliverables in the same attempt folder.
- Record every attempt in `run.json` before output starts. Update its status and any failure reason when it ends.
- Attempts of the same revision under the same output conditions are one output operation, which allows one retry. Retry only after the failure is confirmed, its cause is fixed and the earlier writer is released.
- A new attempt folder, session or Task does not reset the retry count. Each further retry needs the user's explicit approval.

Record the user's exact approval text and time in `run.json`. Include the Pilot, revision or final path it refers to. In a protected project, approval 3 also records the user's confirmation that they watched and heard the whole file at that path. If the answer could refer to more than one item, ask before proceeding.

## Frozen previews

In a protected project, a Pilot or revision is frozen when its preview is made, not when it is approved. Range views and graphic jobs freeze nothing. Before the freeze, the edit stays open in the same Pilot or revision, and each changed request takes a new request ID. After it, changing a frozen revision needs a new revision, a new full preview and approval 2, even if the frozen one was never approved. Changes to a frozen Pilot go into `r01` after approval 1, or into another Pilot the user has approved.

One Workshop job stores a copy of the edit, `timeline.json`, `preview.mp4`, the analysis behind them and `binding.json`. It places them together under `private/renders/pilot/CANDIDATE/` or `private/renders/revisions/REV/`, outside the edit folder. The binding ties their hashes to the source versions, protection and finishing decisions, the releases and packet the edit relied on, output conditions and tool versions. A name or number that already has a render is never reused.

When an edit uses graphics or scene effects, the frozen set also holds what they actually used. That covers graphic sources and silent results, fonts, runtime and material versions, caption motion, layer order, placement, masks and tracking, each with its hash. Clearing a cache removes nothing that Master needs.

- The copies for the Director, the Audience and the user's approval come from this preview. The Director and the Audience open them only after release.
- A render depends on the releases and the packet it was made from, and on every graphic job and material version in it. Revoking any of them also blocks the preview, its neutral copy and its Master. Keep the Director's packet and grants until Master is finished, or plan a new revision and approval 2.
- Record the revision, the hash of `preview.mp4` and the hash of `binding.json` with approval 2 in `run.json`. From the freeze onward, do not run the analysis, the graphic code, the masks or the tracking again for that revision, and do not change its frozen files.
- Approvals, attempts, releases and revocations keep changing. Read them from `run.json` and the Workshop's current report, never from the frozen copy.
- The Workshop renders Master from the original sources with the frozen decisions. It reads the conditions below just before output starts and again before the finished file is published to its attempt path, and stops on any mismatch. The Coordinator receives IDs and states, never original paths.
  - Source files and hashes, edit and binding
  - Frozen graphics, scene effects and the material versions they use
  - Contract, engine, tools and output conditions
  - Approval 2, current permission and revocations
  - The single `running` attempt and its path

## Run record

Keep `run.json` current enough for another session to understand the next safe action.

```json
{
  "run": "RUN_ID",
  "skill_version": "1.2.0",
  "workflow": "v7",
  "owner": "COORDINATOR_SESSION",
  "project": "/path/to/video-project",
  "stage": "review",
  "discovery": { "first_viewer": "scout", "scope": "complete" },
  "director": "CHOSEN_DIRECTOR_SESSION",
  "latest_rev": "r01",
  "tasks": [],
  "transfers": [],
  "attempts": [],
  "approvals": [],
  "open_issues": [],
  "next_action": "Wait for the user to watch r01"
}
```

`owner` is the Coordinator session that created the Run. `director` is the worker session the user chose. Neither stands in for the other.

A protected project adds the contract and engine that its Workshop guide declares. This fragment shows only the values that stay fixed in a new Film Me v1.2.0 Run. It is not a complete `run.json`, so keep the other fields from the example above.

```json
{
  "owner": "COORDINATOR_SESSION",
  "run": "RUN_ID",
  "skill_version": "1.2.0",
  "workflow": "v7",
  "workshop_contract": "1.2",
  "engine": "5"
}
```

Write them before the first Workshop action, and do not change them during the Run. If a required value is missing, conflicts with another file or names an older contract, stop. A Run that began with other values keeps them, along with its owner, approvals, Skill and Workshop. A project without a protected contract leaves out `workshop_contract` and `engine`.

Keep a request that is still `held` or `unknown` in `open_issues` by its ID until it is settled.

Each Task entry holds its Task and Dispatch IDs, state, output paths and unresolved reason. During a Pilot comparison, list candidates by neutral labels. Keep the map in the Coordinator's private receipts until the user chooses, and never place it in a candidate packet or a file shown to the user.

Master has no Task entry. Each output adds one entry to `attempts`, with `running`, `succeeded`, `failed` or `unknown` as its status.

```json
{
  "rev": "r01",
  "attempt": "a01",
  "path": "output/film-flow/RUN_ID/r01/a01",
  "status": "failed",
  "reason": "The encoder stopped at 03:12 because the disk was full",
  "retry_of": null
}
```

## Receipts and usage

A receipt records the request, the actual role, requested model and effort, reported model and effort, session identity reported by Orca, returned result, ranges watched and heard, ranges missed, output paths and limits. Leave out secrets and personal details found in error text. It is a record of a call and says nothing about the quality of the film.

In a protected project, the actual role, model and session in the receipt must match the release. Refer to files by release ID and hash, and to Workshop work by request ID, job ID and state. Leave out original names and paths, the reason for a hold and any description of protected content.

Record tokens, work time and user waiting time separately. Write `unknown` when Orca does not provide a value. Do not add parallel Task times together as elapsed time. When the film ends, also note revisions before each approval, moments the user restored or removed and ranges rendered again.

## Resume

1. The session recorded as `owner` resumes the Run with the original Skill and Workshop versions, workspace and current permission. Do not add a contract to a Run that began without one, and do not edit an old record to match a newer version. In a protected project, confirm the [protected boundary](capabilities.md#protected-boundary) for the owner and every role before any media access. A Director does not resume or schedule a Run. If the owner cannot be confirmed, stop and ask the user.
2. Compare `run.json` with the actual Orca Task state. Query the original request and Dispatch through the installed guide. In a protected project, also read the current assignments, revocations and unsettled request IDs from the Workshop's report, and find the next approval. Do not send an `unknown` request again.
3. If a writer may still be active, do not start another. Follow the guide's recovery steps or ask the user.
4. Resuming the Run does not prove that the Director's session is still there. Follow [Continue the same Director](#continue-the-same-director). If that session cannot continue, stop. After the user approves a new session, its scope and its handoff, continue from the last approved Pilot or revision. In a protected project, first revoke the old packet and issue a new assignment, permission and releases. Renders and graphics made from the old packet cannot be reused, so the new session makes them again in a new Pilot or revision.
5. Leave v3 to v6 Runs in their original environment. Do not copy their code into v7 or convert their records.
