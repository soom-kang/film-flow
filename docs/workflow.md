# One film from request to delivery

**English** · [한국어](workflow.ko.md) · [Guide](README.md) · [Home](../README.md)

“Keep the bit where my friend asks a question and walks out of frame.” You have a small set of Hawaii clips and a photo. This fictional example follows a new Film Me project from one chat message to the final file.

## Ask

> $film-flow Make the first episode from the travel folder I named. Blur only my face and keep the location sound.

You have not named a Director, and both candidates are available. The Coordinator answers once and starts.

> Two Directors will cut the same scene from the folder you named. I’ll apply the face blur and keep the location sound. Scenes and sound needed for the edit may be sent to the production model providers. I’ll show you both Pilots when they are ready.

Mention anything that must stay out, such as a folder, scene, model or all external transfer. Those limits apply before work is assigned. The Coordinator opens one Run and reads only the files you named. You are asked a question only if a path is unclear, a required scene is missing or nothing can be used.

## 1 · Which cut would you watch again?

Before assigning either candidate, the Coordinator finds the event in timed samples. Astra and Opus use the same frames, speech timing and level changes around the question. Neither sees the other’s cut. You hear the original sound in both Pilots. A shows the listener. B stays on the empty pier. You laugh at the pause.

> B. Keep that pause.

**Your first decision** fixes the Director and direction. Only now do you learn that Opus made B. The same Opus session makes the whole film. With a named Director you would have seen one Pilot.

## 2 · Does the pause work in the whole film?

The Director builds a rough cut. The pier disappears too early, so the picture runs longer and the waves cross into the next shot. Opus looks at frames on both sides of the cut, then follows the edited samples in order. It marks the join for you to hear because [Opus works from images and text](models.md#what-the-crew-can-see-and-hear). There is room to try [a lighthouse graphic](film-me.md#graphics-and-scene-effects).

Then you see the full preview in chat. Keep the pause, ask for a change or approve the edit. A change reaches only the cuts involved. Optional Audience notes cover only the samples read from this preview, with times and gaps. **Your second decision** settles the edit.

## 3 · Which file goes home?

The local Workshop renders the approved edit to a new file under `output/film-flow/RUN_ID/`. No new model work is needed. **Your third decision** accepts that file. Uploading it is a separate request.

## Who works when

| Step | Who | You are asked |
|---|---|---|
| Prepare | Coordinator, Workshop | Only about unclear, missing or unusable footage |
| Pilot | Named Director or two candidates | Direction and Director |
| Edit and finish | Selected Director | If a required shot, effect or sound judgment remains unresolved after trying permitted alternatives |
| Full preview | Director, Coordinator | This version of the edit |
| Final file | Coordinator through the local Workshop | Acceptance |

A Scout may observe a large collection first, and a Close look may settle ranges the Scout could not read. Both are optional. Extra cost, publishing, outside sharing and a change of named model are always separate questions. There is no step for start consent, file registration, transfer approval, viewing proof or technical checklists.

[How to ask for a revision](production.md) · [The same story from Film Me’s side](https://github.com/soom-kang/film-me/blob/main/docs/workflow.md) · [Stage rules](../skills/film-flow/references/stages.md)

## Resume only: nine stages under v1.3.0 and earlier

This section continues a protected Film Me Run started before v1.4.0. Keep its [original Skill](https://github.com/soom-kang/film-flow/blob/v1.3.0/skills/film-flow/references/stages.md), owner, workspace, contract and mode.

![The first three stages prepare the material. Story and Pilot lead to approval 1, Edit through Review to approval 2, and Master to approval 3.](figures/workflow.svg)

[View full size](figures/workflow.svg) · [HTML source](figures/workflow.html)

| Stage | What happens |
|---|---|
| 1 · Brief | Without opening footage, agree on moments, faces, voices, outputs, folder limits, models, cost and required effects. Record them in `brief.md` and `run.json`. |
| 2 · Ingest | You write `private/boundary.json` yourself in Protected. Workshop registers source versions and prepares protected copies. You decide locally who and which voices may appear. No model watches yet. |
| 3 · Discover | A model watches and listens to released copies and writes `moments.md`. A transcript cannot stand in for listening. |
| 4 · Story | A named Director outlines the whole film. Each candidate writes a short treatment from neutral facts. |
| 5 · Pilot | Workshop removes identifying details and shuffles two cuts. **Approval 1** fixes the Director and direction. |
| 6 · Edit | The Director builds a continuous rough cut in `edit.json`. |
| 7 · Polish | Workshop freezes the edit with the full preview. The Director watches a released copy from beginning to end. Further changes go into `r02`. |
| 8 · Review | A fresh Audience watches the first safe preview. You watch the identical file in full before reading `audience.md`. **Approval 2** fixes that revision and its output conditions. |
| 9 · Master | Only the Coordinator requests output. You watch and listen to that file in full. **Approval 3** accepts it. |

| Route | Before the Pilot | After approval 1 |
|---|---|---|
| Small, named Director | Director covers all required material | Same Director continues |
| Small, open choice | Coordinator observes one complete event as `pilot_only` | Chosen Director covers the rest |
| Large collection | With permission, Scout covers all required material | Director revisits the sources as needed |

Between approval 1 and Edit, confirm the same Director session, transfer `moments.md` and authorize a fresh packet. Account for all required picture and sound and the orientation of every permitted photo and video, even unused ones. An authorized person must confirm Film Me’s [study records for ten reference works](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md#reference-records-before-edit). If the records are incomplete, pause there. Before the Audience receives a preview with a custom drawing, watch the entire file locally and personally confirm `guard release`.
