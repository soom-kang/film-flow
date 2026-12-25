# Stages

Models and effort come from [SKILL.md](../SKILL.md#roles-and-models). File shapes and records are in [handoff](handoff.md). Limits, graphics and failures are in [capabilities](capabilities.md).

These stages describe a new film under contract 1.4. For a Run that already records contract 1.0 to 1.3, also apply [Protected projects](#protected-projects) at the end.

## Group requests around user decisions

Stages are decisions inside a continuous job. Do not start a worker for each stage.

| Moment | Send one request to | The request covers |
|---|---|---|
| Large footage opened | Scout, when available | All required ranges, grouped by day or event |
| Director named | Director, new session | Discover when footage is small, then Story and one Pilot edit |
| Director open | Each of two candidates, new sessions | A short Story and Pilot edit from the same event |
| Approval 1 received | Chosen Director, follow-up | Remaining discovery, full Story, then Edit and Polish to the finished `r01` edit |
| First full preview ready | Audience, new session, when available | One sequential pass over that preview's samples |
| User has chosen changes | Same Director, follow-up | The finished edit of the next revision |
| Approval 2 received | No model session | The Coordinator runs the Workshop output action |

Every follow-up goes through [Continue the same Director](handoff.md#continue-the-same-director). A Director's request ends with `edit.json`. The Coordinator then adopts it and renders the full Pilot or preview, as in [From edit to full render](handoff.md#from-edit-to-full-render).

## 1 Brief

Take the Brief from the user's request. Write down what they said and fill the rest with the defaults below. Ask only when the answer changes which footage is opened or whether a required scene can be made.

| Item | When the user says nothing |
|---|---|
| Footage | Ask which footage is meant |
| Audience, taste and length | Infer them from the request, and let the Pilot show the choice |
| Director | Open choice between two Pilots |
| Faces, voices and places | As filmed |
| Sound | Location sound |
| Required scenes and effects | None beyond the request |
| Deliverable | One video. The first full preview states its resolution |
| Models | The [default crew](../SKILL.md#roles-and-models) |
| Paid amount | 0 |

Keep any forbidden scene, folder, model or transfer in the Brief and carry it into every assignment. If the Workshop guide does not support a required deliverable or effect, say so before starting. Do not drop or replace it for the user.

After Orca returns the Run ID and `start` succeeds, write the agreed text to `brief.md`.

## 2 Ingest

`start` opens only the paths the user named and leaves the originals untouched. The Workshop works out file locations, lengths, tracks, rotation and frame times when the edit needs them. The user registers nothing, and no model watches or judges footage here.

- When a path is ambiguous or unreadable, ask about that path only.
- Leave out unsupported or damaged files and tell the user how many were skipped.
- Ask for replacement footage only when a required scene is missing or nothing usable remains.

## 3 Discover

Footage is small when one Director Task can cover it. Use the large route when it needs division by day or event, or when it is uncertain that it fits the Director's working budget. If the Scout is unavailable, follow the small route one event at a time, within the [assignment limits](handoff.md#bind-the-observation).

| Situation | First viewer | Coverage before Pilot | Next owner of `moments.md` |
|---|---|---|---|
| Small, Director named | Director | Enough to choose the event and know the film | Director |
| Small, Director open | **Coordinator** | One event, marked `pilot_only` | Chosen Director after approval 1 |
| Large | Scout | All required ranges | The chosen Director, who returns to sources as needed |

Start with `observe --source` at 1–2 fps and add permitted levels and speech timing where useful. Note the samples actually opened, direct sound if any, indirect evidence and gaps. Skip a problem file and note it. No file needs an orientation verdict or a clearance before the Pilot or the edit.

### Small footage with an open Director

The original Coordinator observes before assigning Directors. Start with the event the user named. Without one, sample in shooting order and stop after the first complete event. Record only supported facts, source times and words, labeling transcripts and uncertainties. Write `pilot_only`, the sampled ranges and remaining gaps at the top of `moments.md`.

If the evidence is insufficient, try more detail or another permitted range of the event. When the event is optional, try the next complete event. Ask only when none is usable or a requirement remains unresolved. Do not send candidates to search for their own event.

After approval 1, the Coordinator stops writing `moments.md`, records the transfer and names the file in the chosen Director's packet. That Director explores the remaining footage, completes the record and then writes the full Story.

### Scout notes

Group notes by date and place. Include source ID, range, conversation, reaction, useful sound, related shots and limits of observation. The Scout does not rank or discard scenes.

Send a range for a close look only when an unclear cause or brief reaction could change the meaning of the edit. Include the permitted moments before and after it within the [limit](capabilities.md#limits). Close look compares several frames at 5–12 fps and returns a separate opinion, leaving the Scout's notes intact. When the Director is open, the Coordinator picks the Pilot event from these notes in the same order as for small footage.

## 4 Story

A named Director writes the order of Sequences, what changes in each one and how feeling moves through the film. Use [directing](directing.md#find-the-event). Studying reference films is optional and never holds up the edit. This Story stays in the Pilot folder until approval 1. The same Director then carries it into `r01`.

While the Director is open, the Coordinator prepares neutral facts, coordinates and actual lines for one event. Leave out suggested order, first shot, ending and preferred style. The chosen Director writes the full Story after approval 1.

## 5 Pilot

### Named Director

The Coordinator adopts that Director's edit, then renders and shows one Pilot. The user approves its direction, asks for a different direction or stops.

For example, a friend at a harbor says, "어, 불 켜졌다." The user asked for no effect there. The Director draws a small lighthouse for that moment, examines the edited frames and decides whether the friend's face is stronger alone. The user sees one Pilot with the result of that choice.

### Open choice

1. Choose one of each Director row in the [model table](../SKILL.md#roles-and-models). If only one can start, follow [Role unavailable](capabilities.md#role-unavailable).
2. Assign both before either observes. Give both the same event and context, versions, picture and sound windows, sample schedule, permitted transcripts and levels, neutral Brief text, [directing guide](directing.md) and editing actions. No direct audio for either Pilot. If one cannot read some input, settle a usable common set before comparing.
3. Give each candidate its own packet and output folder under the [blind role rules](capabilities.md#blind-roles). Do not share the other result.
4. Ask both for a Pilot edit of 60 to 90 seconds from that same event. When the footage is short, set one shorter range for both. Use the same 720p resolution, sound and render settings.
5. Once both edits meet the [handoff conditions](handoff.md#from-edit-to-full-render), the Coordinator adopts them, renders both Pilots and runs `neutral` to make copies without maker names, slates or identifying file information. Shuffle the order and show only `pilot-a.mp4` and `pilot-b.mp4` with any observation gaps labeled by neutral copy and time.
6. The Coordinator keeps the name map to itself and makes no recommendation. If the user asks which one to choose, suggest the one they want to watch again.
7. Reveal the models after the user chooses. Send no further work to the other candidate.

If neither Pilot fits, revise the Brief with the user before making another. If another Pilot would add a paid charge, ask first. Approval 1 applies to this film only unless the user sets a wider preference.

After approval 1, save the exact Director session and the chosen direction.

## 6 Edit

The Director works from the approved Pilot, Story and sources. Build a continuous rough cut first, then adjust cuts, conversation and pauses. Check the images on both sides of each join against speech times and levels where permitted. Use 5–12 fps for reactions and up to 24 fps briefly for fast cuts. Keep the selected point of view across the film. Write `edit.json` with coordinates that lead back to the originals.

The Workshop applies each file's rotation. If a chosen shot still stands the wrong way, set the rotation on that cut. Put a requested blur on the cuts that need it, as described in [Cut effects](handoff.md#cut-effects).

### Graphics while editing

Use this when the Workshop offers [project graphics](capabilities.md#project-graphics). Connect the full rough cut before adding any. Then take one scene at a time.

1. Name what the scene needs. If the cut, the pause or the sound already gives it and the Brief requires no effect here, stop here.
2. Adopt a technique from the project's list, change it or draw something new. An optional effect can also be left out.
3. Make the graphic, place it in `edit.json`, then sample the edit with the talk before and after.
4. Keep it, move it or change it, then inspect the joins again. Remove or replace it only when it is optional.

Add scene effects such as split shots or text behind a person only when the guide supports them and simple placement is not enough. If an effect the Brief requires cannot be made or harms the scene, report the range and the reason and let the user decide. Work on the rest of the film can continue.

## 7 Polish

The same Director refines conversation, location sound, color, captions, graphics and any requested blur. Before handing in `edit.json`, use `observe --edit` on consecutive ranges from the beginning, then revisit changed joins. Use `cue` for caption timing. Report any gaps under [Media access](capabilities.md#media-access). Continue ordinary editing from adequate samples and indirect sound evidence. Hold the dependent edit if a requirement is unresolved. Give no certificate, score or technical checklist.

The Coordinator then adopts the edit and renders the full preview with sound and its matching timeline.

## 8 Review

The first full preview to reach Review is normally `r01`. If Polish ended on a later revision, use that one.

1. Show the user the full preview as soon as it is ready. State its resolution, gaps and any sound to judge at playback.
2. In parallel, when available, assign one fresh Audience session [only that preview](handoff.md#bind-the-observation) and a short viewer description. It uses `observe --preview` once in order, noting attention, confusion and feeling by preview time. Report gaps, limit impressions to the portion actually sampled and give no score. Never make the user wait for it.
3. Let the user react first, then offer the impressions as optional directing notes. The user decides which opinions matter.
4. If the user wants changes, send one follow-up to the Director with their original words. The Director reworks the affected cuts and joins. The Coordinator adopts the new edit, then renders and shows its full preview.
5. With no change left, ask for approval 2 on that revision.

An impression belongs only to the assigned revision. If it changes, stop and leave the stale response out. Later revisions need no other Audience review.

### Revision example

The user says, "r03의 2분 10초쯤 웃음은 남겨줘." The Director uses the `r03` timeline to find the picture and sound at that time, then restores the laugh in `r04`. The Director rebuilds the Sequence, both joins and any affected captions, then hands in the edit for a new full preview. When the overall color or mix changes, the affected range is the whole film.

## 9 Master

The Coordinator runs the local Workshop output action for the revision named in approval 2. No model Task is started and no creative choice is added. The Master uses the same edit, effects, sound, captions and graphics as that preview.

Each output goes to a new attempt folder. Show the user the finished file with its exact path and ask whether to accept it. Say so if nobody has watched that file yet. Do not require proof of viewing. Acceptance in chat is approval 3 and completes the film. Publishing and outside delivery do not follow from it.

If the user asks for an edit instead, return to Edit with a new revision. If only the output failed, keep the revision and follow the [attempt rules](handoff.md#revisions-and-attempts). If the output conditions stated with the preview need to change, ask before rendering.

## What a change reopens

| Change | Continue from |
|---|---|
| A file used in the Pilot was replaced or edited | Pilot, then approval 1 |
| A file used only in the full film was replaced or edited | A new revision, then approval 2 |
| A file the film does not use | Nothing |
| The user changes a cut, sound, caption or effect | A new revision, then approval 2 |
| The user changes the direction | Pilot, then approval 1 |
| Only the final output failed | Master, same revision |

## Protected projects

**Resume only.** These conditions apply when `run.json` already records contract 1.0, 1.1, 1.2 or 1.3. They take precedence over the stages above and never apply to a new film. Releases, isolation and revocation are defined in [capabilities](capabilities.md#protected-projects).

In Protected mode, and in every 1.0 to 1.2 protected Run, enforce the [protected boundary](capabilities.md#protected-boundary) for every role through each stage, Review and follow-up. In a 1.3 Personal Run use [Personal handoff](handoff.md#personal-handoff), including for the Coordinator as first viewer. Start workers with a neutral wait, and confirm the actual session and settings before releasing anything. A model session uses only the copies released to it. Pilots and previews still come through [Workshop requests](handoff.md#workshop-requests), with no `task` result.

| Stage | Condition kept from the original contract |
|---|---|
| Brief | Keep the settled versions, mode, protection and permission by role and model |
| Ingest | The Workshop registers source versions and prepares protected copies on the device. The Coordinator receives only IDs, versions and states. Personal requires the user's start before local registration and list approval before sharing. The user settles exceptions and holds in the Workshop's local review |
| Discover | Use released copies only. Record the observation state of every permitted source. Settle [orientation](#orientation-before-edit) for the Pilot event first |
| Pilot | A named Director may use permitted graphics. In an open choice they stay closed to both candidates. Before rendering, the Coordinator compares every reference in each candidate's edit with the shared event and its releases |
| Edit | Hold Edit until all required footage, sound and photos have been observed and every permitted photo and video has an [orientation result](#orientation-before-edit). The chosen Director needs a new packet and permission |
| Polish | Each preview is [frozen](handoff.md#frozen-set) in `private/` when it is made. The Director watches and hears every new revision in full from the released copy |
| Review | The user looks locally at a preview with newly drawn graphics before the Audience receives a copy. The Audience opens only that preview and the viewer description. Hold its impressions until the user has watched |
| Master | Use the frozen decisions with the permission current at output time. Before approval 3 the user watches and hears that exact file from start to finish. A preview, another attempt or a different copy does not count. A new attempt needs a new full viewing |

If required picture or sound cannot play, report the missing range and hold that work and its approvals. If protected material appears, stop sharing and approval at once and follow [Revocation and exposure](capabilities.md#revocation-and-exposure). Approval 3 closes Personal production and sharing.

### Orientation before Edit

Every permitted photo and video in the resumed Run needs an orientation result before Edit, including files the film will not use. The files of the Pilot event come first.

- Give the reason from what the released copy shows, such as a horizon, an upright person or falling water. Rotation metadata, a file name or a neighboring file is not a reason on its own.
- Record the source ID, version, orientation and reason in the [observer's output](handoff.md#protected-packets). If orientation changes within a video, record each range.
- Record a file left out as `omitted` and an unresolved one as `held`, each with its cause. Neither may enter Pilot or Edit. If required footage is affected, stop and ask the user.
