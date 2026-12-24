# Stages

Models and effort come from [SKILL.md](../SKILL.md#roles-and-models). File shapes and approval records are in [handoff](handoff.md). Permission, access and limits are in [capabilities](capabilities.md).

## Group requests around user decisions

Stages are decisions inside a continuous job. Do not start a worker for each stage.

| Moment | Send one request to | The request covers |
|---|---|---|
| Large footage, after Ingest | Scout | All required ranges, grouped by day or event |
| Director named | Director, new session | Discover when footage is small, then Story and one Pilot |
| Director open | Each of two candidates, new sessions | A short Story and Pilot from the same event |
| Approval 1 received | Chosen Director, follow-up | Remaining discovery, full Story, Edit and Polish through `r01` |
| `r01` ready | Audience, new session | One complete viewing |
| User has chosen changes | Same Director, follow-up | The next revision through a full preview |
| Approval 2 received | No model session | The Coordinator runs the Workshop output action |

Every follow-up goes through [Continue the same Director](handoff.md#continue-the-same-director). The Director receives files, media and the user's words only after its session is confirmed. Its [Workshop requests](handoff.md#workshop-requests) during a stage belong to the same job and start no other Task.

## Protected projects

Add these conditions only when `run.json` records a `workshop_contract`. The stages, owners and approvals below stay the same. Releases and revocation are defined in [capabilities](capabilities.md#protected-projects).

In Protected mode enforce the [protected boundary](capabilities.md#protected-boundary) for every role through each stage, Review and follow-up. In Personal use [Personal handoff](handoff.md#personal-handoff), including for the Coordinator as first viewer. Start workers with a neutral wait. Confirm the actual session and settings before releasing anything. Where a stage below mentions sources or proxies, a model session uses only the copies released to it.

| Stage | Added condition |
|---|---|
| Brief | Settle versions, mode, protection and permission by role and model. Require [boundary evidence](capabilities.md#evidence-for-the-boundary) in Protected, or explicit [Personal consent](capabilities.md#personal) before Run creation. List effects the film must have apart from optional ones, and compare the required ones with the Workshop guide. The user gives the source folder to the local Workshop, and `brief.md` uses a neutral label instead of its path. |
| Ingest | The Workshop registers sources and prepares protected copies and any needed transcript on the device. The Coordinator receives only IDs, versions and states. Personal requires user start before local registration and list approval before sharing. The user settles exceptions and holds in the Workshop's local review. Seeing an original there does not permit sending it to a model. |
| Discover | This is the first time a model views content, and it uses released copies only. Record the observation state of every permitted source, including unused ones. Settle [orientation](#orientation-before-edit) for the Pilot event first. An unresolved range, such as one with uncertain orientation, may be observed in a released copy but stays out of Pilot and Edit until it is settled. |
| Pilot | A named Director may use permitted [project graphics](capabilities.md#project-graphics) from the start. In an open choice they stay closed to both candidates. Both candidates use the same event files, each released to both. Before rendering locally, the Coordinator reads every reference in each candidate's edit, including sound, handles, words, tracks, places and overlays, against the shared event and its releases. |
| Edit | Hold Edit until all required footage, sound and photos have been observed, every permitted photo and video has an [orientation result](#orientation-before-edit) and any first study of a reference version required by the Brief is complete. The chosen Director needs a new packet and permission before using graphics. |
| Polish | The Director adjusts ranges first, as in [Graphics while editing](#graphics-while-editing). Each preview is [frozen](handoff.md#frozen-previews) in `private/` when it is made. The Director watches and hears every new revision in full from the copy released to it, and uses the released `timeline.json`. |
| Review | If the preview contains a newly drawn graphic, the user looks at it locally before the Audience receives a copy. This is neither the full viewing nor approval 2. The Audience can open only the preview released to it and the short description of the intended viewer. Its copy and the user's file have the same hash. If a question needs an original, only the user looks, in the Workshop's local review. Approval 2 names that frozen preview and its output conditions. |
| Master | Use the frozen decisions with the permission that is current at output time. No graphic code, mask or tracking runs again. Approval 3 requires the user's [full viewing](#9-master) of that exact file. |

In Film Me use only location sound, without added music or sound effects. At Discover and every viewing, report text, stills, motion and sound separately for each range. Distinguish silent originals and muted copies. If required picture or sound cannot play, report the missing range and cause. Hold that work, all dependent steps and approvals. Stills and transcripts cannot substitute for playback.

### Graphics while editing

Use this only when the Director's packet offers [project graphics](capabilities.md#project-graphics). During Edit, connect the full rough cut before adding any. Then take one scene at a time.

1. Name what the scene needs. If the cut, the pause or the sound already gives it and the Brief requires no effect here, stop here.
2. Look through the permitted list and open details only for a likely choice. Adopt it, change it or draw something new. An optional effect can also be left out.
3. [Request](handoff.md#workshop-requests) the graphic and wait for its job ID. Add that ID to `edit.json`, then request the range and watch it with the talk before and after.
4. Keep it, move it or change it, then watch the joins again. Remove or replace it only when it is optional. Until the preview is made, a changed graphic stays in the same revision and takes a new request ID. After that, it goes into the next revision, which needs approval 2.

Add optional scene effects such as split shots or text behind a person only when the guide supports them and simple placement is not enough.

The Director never drops or replaces an effect the Brief requires. If it cannot be made, tracking fails or it harms the scene, the Director reports the range and the reason. Hold that range until the user decides.

### Orientation before Edit

Before Edit, every permitted photo and video needs an orientation result, including files the film will not use. The first viewer starts with the files of the Pilot event and records their results before Pilot. The remaining files follow before Edit. When the footage is small and the Director is open, the chosen Director covers them after approval 1.

- Give the reason from what the released copy shows, such as a horizon, an upright person or falling water. Rotation metadata, a file name or a neighboring file is not a reason on its own. Name the cue without describing protected content.
- Record the source ID, version, orientation and reason in the [observer's output](handoff.md#protected-packets). If orientation changes within a video, record each range.
- Record a file left out as `omitted` and an unresolved one as `held`, each with its cause. Neither may enter Pilot or Edit.
- If required footage is omitted or held, stop before Pilot when it belongs to the event and before Edit in every other case. Ask the user, who can settle it in the Workshop's local review.

## 1 Brief

Scope the Brief in conversation before a Run exists. Ask only for what is missing, and do not open media during this step. Settle these items.

- Audience, purpose, taste and approximate length
- Source location, required scenes and forbidden scenes
- People, voices, places and information to protect
- Deliverables, resolution and any extra format
- Effects the film must have, if any, apart from those it could do without
- Named Director, or an open choice between two Pilots
- Allowed media, folders and models, including whether unmasked proxies and sound may be sent and whether any work must stay inside named folders
- Usage limits and paid amount, with 0 as the paid default

Check the entry conditions and the requested deliverables against the Workshop guide. After Orca returns the new Run ID, write the agreed text to `brief.md`. The stage ends when no required item is empty.

## 2 Ingest

The Coordinator arranges local registration and proxy creation through the Workshop. In Film Me the user supplies approved paths directly and the Workshop writes the list. Record source IDs, [versions](handoff.md#source-versions), display time, audio start, orientation and proxy links in `sources.json`. No model watches or judges footage here. The stage ends when every listed source has been handled. A source that fails remains listed with its exact failure, without secrets or personal details, and required work that depends on it stops.

## 3 Discover

Footage is small when one Director Task can cover it. Propose the large route when it needs division by day or event, or when it is uncertain that it fits the Director's working budget. Obtain permission before adding the Scout.

| Situation | First viewer | Coverage before Pilot | Next owner of `moments.md` |
|---|---|---|---|
| Small, Director named | Director | All required ranges | Director |
| Small, Director open | **Coordinator** | One event, marked `pilot_only` | Chosen Director after approval 1 |
| Large | Scout | All required ranges | Scout's record is complete, and the Director returns to sources as needed |

In a protected project, coverage before Pilot also includes an [orientation result](#orientation-before-edit) for every photo and video in the Pilot event. Every other permitted photo and video needs one before Edit.

### Small footage with an open Director

The Coordinator is the first viewer and watches permitted proxies with sound. Start with the event the user named. Without one, watch in shooting order and stop after the first complete event. Record only what happened, the actual words and the coordinates. Write `pilot_only`, the ranges watched and the ranges still unseen at the top of `moments.md`.

If the Coordinator cannot see or hear the range, or no event is complete, stop and ask the user to name a usable range or decide how to continue. Do not send candidates to search for their own event.

After approval 1, the Coordinator stops writing `moments.md`, records the transfer in `run.json` and names the file in the packet released to the chosen Director. That Director explores the remaining footage, completes the record and then writes the full Story.

### Scout notes

Group notes by date and place. Include source ID, range, conversation, reaction, useful sound, related shots and limits of observation. The Scout does not rank or discard scenes.

Send a range for a close look only when an unclear cause or reaction could change the meaning of the edit. Include the moments before and after it. The close look returns a separate opinion and leaves the Scout's notes intact. When the Director is open, the Coordinator picks the Pilot event from these notes with the same order used for small footage.

## 4 Story

A named Director writes the order of Sequences, what changes in each one and how feeling moves through the film. Use [directing](directing.md#find-the-event). This Story stays in the Pilot folder until approval 1. The same Director then carries it into `r01`.

While the Director is open, the Coordinator prepares neutral facts, coordinates and actual lines for one event. Leave out suggested order, first shot, ending and preferred style. The chosen Director writes the full Story after approval 1.

## 5 Pilot

### Named Director

Show one Pilot from that Director. The user approves its direction, asks for a different direction or stops.

For example, in a protected project that offers graphics, a friend at a harbor says, "어, 불 켜졌다." The Brief requires no effect there. The Director draws a small lighthouse for that moment, watches the range and decides whether the friend's face is stronger alone. The user sees one Pilot with the result of that choice.

### Open choice

1. Start exactly one of each Director row in the [model table](../SKILL.md#roles-and-models). Never start two of the same. If either one cannot start, stop and ask the user.
2. Give both candidates identical authorized event media, permitted location sound, neutral Brief text and [directing guide](directing.md). Include the talk or reaction before and after the event when it exists.
3. Give each candidate its own packet and output folder under the [blind role rules](capabilities.md#blind-roles). Do not share the other result.
4. Ask both for a Pilot of 60 to 90 seconds from that same event. When the footage is short, set one shorter range for both. Use the same 720p resolution, sound and render settings.
5. Use the Workshop's supported action to make neutral copies without maker names, slates or identifying file information. Shuffle the order and show only `pilot-a.mp4` and `pilot-b.mp4`.
6. The Coordinator keeps the name map private and makes no recommendation. If the user asks which one to choose, describe how to compare them by wanting to watch again.
7. Reveal the models after the user chooses. Send no further work to the other candidate. In Personal explain that shared access prevents guaranteed blindness, even with separate sessions, folders and anonymous cuts.

For example, two candidates cut the same harbor line with the same basic editing actions, and neither packet mentions graphics. After approval 1, the chosen Director receives a new packet and may add the lighthouse in `r01`.

If neither Pilot fits, stop and revise the Brief with the user. Another Pilot from a named or compared Director needs the user's approval for the added cost. Approval 1 applies to this film only unless the user sets a wider preference.

### After either choice

After approval 1 record the exact Director session. In Personal use a separate authorized `director` slot for the revision. Only the named Director or winning candidate continuing in the same verified session receives it. Keep Pilot permissions unchanged. If the session is lost, follow [Resume](handoff.md#resume).

## 6 Edit

The Director works from the approved Pilot, Story and sources. Build a continuous rough cut first, then adjust cuts, conversation and pauses. Keep the selected point of view across the film. Write `edit.json` with the source versions used and coordinates that lead back to the originals.

## 7 Polish

The same Director balances conversation, location sound, permitted music, color, captions and protection. Fix known defects on range views first, then render a full `preview.mp4` with sound and its matching `timeline.json`. A fix after that goes into the next revision with its own full preview. The stage ends after the Director watches the latest preview in full and reports anything left unseen or unheard.

## 8 Review

The first full preview to reach Review is normally `r01`. If Polish ended on a later revision, use that one. The user and the Audience watch the same file.

1. Pause editing when the preview is ready. Use the Audience row for the chosen Director in the [model table](../SKILL.md#roles-and-models). Start one new session under the [blind role rules](capabilities.md#blind-roles), with only that preview and a short description of the intended viewer.
2. The Audience watches once from start to finish and writes time-based impressions in its own output folder. It notes moments worth keeping, boredom, confusion, feeling, reasons and unseen or unheard ranges. It gives no score. The Coordinator files the text unchanged as `audience.md`.
3. Give the user the same preview. Say that the impressions are ready and hold them until the user has watched.
4. After the user has watched, show the impressions. The user decides which opinions matter.
5. State the final resolution, files and render scope. With no change and no required problem, ask for approval 2 on that revision.
6. If changes are chosen, make one follow-up to the Director. Put the user's original words and any required correction in the packet released after the session is confirmed, not in the first send. The user watches the complete new preview before approval 2.

An impression belongs only to the revision the Audience watched. Later revisions have no such review. In Personal send only the first safe full preview to one new Audience session and identify the viewing as non-isolated. Any repeat requires fresh permission for the exact preview and approval of the added call.

If protected material appears, stop sharing and approval of that preview at once. Fix it in a new revision and do not attach the earlier impressions. If the Audience has not started, give it the first safe full preview.

### Revision example

The user says, "r03의 2분 10초쯤 웃음은 남겨줘." The Director uses `r03/timeline.json` to find the picture and sound at that time, then restores the laugh in `r04`. The Director rebuilds the Sequence, both joins and any affected music or captions, and assembles a full preview. When the overall color or mix changes, the affected range is the whole film.

In a protected project, suppose a place title crosses someone's hair in `r01`. The Director finds the time in the released timeline, carries the edit inputs into `r02`, moves the title and requests any graphics again for that revision. The Director watches all of `r02`. The Audience does not return, and `r01` stays as it was.

## 9 Master

The Coordinator runs the local Workshop output action for the revision named in approval 2. No model Task is started and no creative choice is added. Use only the [source versions](handoff.md#source-versions) bound to that revision. If one is missing or changed, hold the output.

Each output goes to a new attempt folder and is recorded in `run.json`. Present one successful file with its exact path and state what has and has not been watched on that file.

In a protected project, the user watches and hears that exact file from start to finish before approval 3, at the path recorded for its Run, revision and attempt. Reporting the parts nobody watched or heard is not enough. Neither is a viewing of the preview, another attempt or a different copy. Ask for approval 3 only after the user confirms the full viewing. If the user approves earlier, do not record approval 3. Ask them to finish watching first. A new attempt needs a new full viewing.

Approval 3 accepts that file and closes Personal production and sharing. Publication remains separate. Before acceptance, if the user asks for an edit, return to Edit with a new revision. If only the output failed, keep the revision and follow the [retry rules](handoff.md#revisions-and-attempts) before using the next attempt. If the output conditions announced at approval 2 need to change, ask before rendering.
