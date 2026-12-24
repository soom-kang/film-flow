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
  private/
    renders/pilot/CANDIDATE/   preview.mp4, timeline.json, frozen/, binding.json
    renders/revisions/r01/     the same files for that revision
    neutral/LABEL/             neutral Pilot copies
```

`private/` also holds local protection decisions, holds, releases, revocations and exposures. [Frozen previews](#frozen-previews) describes the files under `renders/`, and the Workshop guide names any other file. A session sees its own Pilot, range or preview only as a copy released to it in `packets/`.

Pilot work, including its Story and `edit.json`, stays in `pilot/CANDIDATE/`. A named Director writes the full Story there before making the Pilot. A compared candidate writes only a short Story for the shared event. After approval 1, the chosen Director writes the full Story in `revisions/r01/story.md`, carries over what was approved and leaves the Pilot files unchanged.

## Writers

| File | One writer |
|---|---|
| `brief.md`, `sources.json`, `run.json`, `receipts/`, `packets/` | Coordinator |
| `moments.md` | The first viewer named in Discover, then the chosen Director after a recorded transfer |
| `pilot/CANDIDATE/` | The Director or candidate assigned to that folder |
| `story.md`, `edit.json` in `revisions/` | Chosen Director |
| `audience.md` | The Audience is the author. The Coordinator only files the unchanged text |
| Preview, `timeline.json` and other renders | One Workshop job assigned to that revision. In a protected project it writes them under `private/`, never in the edit folder |
| `private/renders/` with `frozen/` and `binding.json` in a protected project | The same Workshop job that makes the preview |
| Released copies in `packets/` and media filed between folders in a protected project | Workshop, when the Coordinator requests it by ID |
| `private/` in a protected project | Workshop only. New records are added and earlier ones are kept. Nothing here is stored in `cache/`, so clearing the cache never removes a decision |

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

What a packet holds also limits what its recipient can edit. The Workshop uses only the source ranges delivered there as proxies, range views or stills, with the faces hidden and the sound removed as in those copies. A transcript, note, `timeline.json` or finished render opens no further source material. Leaving the packet out of a command does not lift this limit when the edit folder has an assigned recipient.

An observer writes judgements the Workshop asks for, such as orientation or clock notes, in its own output folder. The request lists every photo and video that still needs an [orientation result](stages.md#orientation-before-edit), including unused ones. When the Coordinator is the first viewer, it uses a packet folder of its own. The Workshop publishes adopted judgements as a new local analysis version. If a judgement changes how a source is shown, hold the related releases, notes and derived files until they are updated.

## Continue the same Director

A follow-up may reach a Director whose last Task has finished. Orca may then report `follow_up`, `reopened` or `started_fresh`. The same Dispatch target or model does not prove that the original session is still there. Use the worker question and answer method in the installed guide, and do not invent syntax. If the guide has no such method, stop before sending and ask the user.

1. Confirm that the previous writer has settled and that its output has been read. Confirm that current permission covers every file, media item and write in the next packet. In a protected project, also confirm that the [protected boundary](capabilities.md#protected-boundary) still holds for that session. If it does not, stop before sending.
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

- A revision such as `r02` is one version of the edit. Any edit change creates the next revision and a full preview.
- An attempt such as `a02` is another output of the same approved revision under the same output conditions. Keep a failed attempt and use the next empty folder.
- Approval 2 names one revision with its bound source versions. Approval 3 names one Run, revision, attempt and path. Approval of `r02/a02` does not cover `r02/a01`. In a protected project, approval 3 also requires the user's [full viewing](stages.md#9-master) of that exact file.
- Put other requested deliverables in the same attempt folder.
- Record every attempt in `run.json` before output starts. Update its status and any failure reason when it ends.
- Attempts of the same revision under the same output conditions are one output operation, which allows one retry. Retry only after the failure is confirmed, its cause is fixed and the earlier writer is released.
- A new attempt folder, session or Task does not reset the retry count. Each further retry needs the user's explicit approval.

Record the user's exact approval text and time in `run.json`. Include the Pilot, revision or final path it refers to. In a protected project, approval 3 also records the user's confirmation that they watched and heard the whole file at that path. If the answer could refer to more than one item, ask before proceeding.

## Frozen previews

In a protected project, a Pilot or revision is frozen when its preview is made, not when it is approved. One Workshop job stores a copy of the edit, `timeline.json`, `preview.mp4`, the analysis behind them and `binding.json`. It places them together under `private/renders/pilot/CANDIDATE/` or `private/renders/revisions/REV/`, outside the edit folder. The binding ties their hashes to the source versions, protection and finishing decisions, the releases and packet the edit relied on, output conditions and tool versions. A name or number that already has a render is never reused.

- The copies for the Director, the Audience and the user's approval come from this preview. The Director and the Audience open them only after release.
- A render depends on the releases and the packet it was made from. Revoking any of them also blocks the preview, its neutral copy and its Master. Keep the Director's packet and grants until Master is finished, or plan a new revision and approval 2.
- Record the binding's identifier with approval 2 in `run.json`. Do not run the analysis again or change the frozen files after that.
- Approvals, attempts, releases and revocations keep changing. Read them from `run.json` and the Workshop's current report, never from the frozen copy.
- The Workshop renders Master from the original sources with the frozen decisions. It reads the conditions below just before output starts and again before the finished file is published to its attempt path, and stops on any mismatch. The Coordinator receives IDs and states, never original paths.
  - Source files and hashes, edit and binding
  - Contract, engine, tools and output conditions
  - Approval 2, current permission and revocations
  - The single `running` attempt and its path

## Run record

Keep `run.json` current enough for another session to understand the next safe action.

```json
{
  "run": "RUN_ID",
  "skill_version": "1.1.0",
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

A protected project adds the contract and engine that its Workshop guide declares. These are the values for Film Me.

```json
{
  "run": "RUN_ID",
  "skill_version": "1.1.0",
  "workflow": "v7",
  "workshop_contract": "1.1",
  "engine": "4"
}
```

Write them before the first Workshop action, and do not change them during the Run. If a required value is missing, conflicts with another file or names an older contract, stop. A project without a protected contract leaves out `workshop_contract` and `engine`.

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

In a protected project, the actual role, model and session in the receipt must match the release. Refer to files by release ID and hash. Leave out original names and paths, the reason for a hold and any description of protected content.

Record tokens, work time and user waiting time separately. Write `unknown` when Orca does not provide a value. Do not add parallel Task times together as elapsed time. When the film ends, also note revisions before each approval, moments the user restored or removed and ranges rendered again.

## Resume

1. The session recorded as `owner` resumes the Run with the original Skill and Workshop versions, workspace and current permission. Do not add a contract to a Run that began without one. In a protected project, confirm the [protected boundary](capabilities.md#protected-boundary) for the owner and every role before any media access. A Director does not resume or schedule a Run. If the owner cannot be confirmed, stop and ask the user.
2. Compare `run.json` with the actual Orca Task state. Query the original request and Dispatch through the installed guide.
3. If a writer may still be active, do not start another. Follow the guide's recovery steps or ask the user.
4. Resuming the Run does not prove that the Director's session is still there. Follow [Continue the same Director](#continue-the-same-director). If that session cannot continue, stop. After the user approves a new session, its scope and its handoff, continue from the last approved Pilot or revision.
5. Leave v3 to v6 Runs in their original environment. Do not copy their code into v7 or convert their records.
