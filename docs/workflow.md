# One film in nine stages

**English** · [한국어](workflow.ko.md) · [Guide](README.md) · [Home](../README.md)

“Keep the bit where my friend asks a question and walks out of frame.” You have a small set of Hawaii clips and a photo. You want two short cuts to compare. This fictional example follows a protected Film Me project.

![The first three stages prepare the material. Story and Pilot lead to approval 1, Edit through Review to approval 2, and Master to approval 3.](figures/workflow.svg)

[View full size](figures/workflow.svg) · [HTML source](figures/workflow.html)

## 1–3 · What actually happened?

**1 · Brief.** Without opening the footage, agree on the intended viewer, length, must-keep and forbidden moments, faces, voices, outputs, folder limits, models and cost. Separate required effects from optional ones. Once the [entry conditions](setup.md) hold, the Coordinator opens one Run and records the agreement in `brief.md` and `run.json`. Give the source path to the local Workshop. Use a neutral label in the Brief.

**2 · Ingest.** You first write Film Me’s `private/boundary.json` yourself. Workshop registers source versions and prepares protected copies. You review the originals locally, allow the friends you recognize, leave passersby masked and decide which voices to include. The Coordinator records IDs and status in `sources.json`. No model watches the footage yet.

**3 · Discover.** Now a model watches and listens to released copies. The first viewer depends on the route.

| Route | Before the Pilot | After approval 1 |
|---|---|---|
| Small, named Director | Director covers all required material | Same Director continues |
| Small, open choice | Coordinator observes one complete event | Chosen Director covers the rest |
| Large collection | With permission, Scout covers all required material | Director revisits the sources as needed |

Here you named the pier conversation. Without a named event, the Coordinator stops at the first complete event in shooting order. The horizon shows which way is up. The Coordinator marks `moments.md` as `pilot_only` and records the words, timing and unseen ranges. If the question is inaudible, stop and resolve the gap. A transcript cannot stand in for listening.

## 4–5 · Which cut would you watch again?

**4 · Story.** A named Director would outline the whole film in the Pilot folder. With two candidates, the Coordinator gives neutral facts about the event. Each candidate writes a short treatment without seeing the other’s.

**5 · Pilot.** Both work from the same protected event, sound and surrounding conversation. The Coordinator checks the edit references against what both received. Workshop removes identifying details and shuffles the two cuts.

A shows the listener. B stays on the empty pier. You laugh at the pause and choose B. **Approval 1** fixes the Director and direction. Only now do you learn that Opus made B.

### Between approval 1 and Edit

The Coordinator confirms the same Opus session and transfers `moments.md` to it. You authorize a fresh packet. The Director completes observation and writes `revisions/r01/story.md`. Before Edit, account for all required picture and sound and the orientation of every permitted photo and video, even unused ones. An authorized person must confirm the edition and coverage of Film Me’s [study records for ten reference works](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md#reference-records-before-edit).

If the records are incomplete, pause here.

## 6–8 · Does the pause work in the whole film?

**6 · Edit.** The Director builds a continuous rough cut. The pier disappears too early, so the Director extends the picture and lets the waves cross the cut in `edit.json`. Now there is room to try [a lighthouse graphic](film-me.md#graphics-and-scene-effects).

**7 · Polish.** The Director adjusts speech, color, captions and protection on short excerpts. Workshop freezes the edit when it creates the full preview. You release a copy and the matching timeline to the Director’s existing session. The Director watches and listens from beginning to end. Further changes go into `r02`.

**8 · Review.** If the preview shows a custom drawing, first watch the entire file locally for private content. Before the Audience receives its own copy, personally confirm `guard release` in your terminal. This safety decision is separate from approval 2. A fresh Astra Audience watches the first safe preview that reaches Review. Watch the identical file in full before reading `audience.md`. Keep the pause, ask for a change or give **approval 2** for that exact revision and its stated output conditions.

## 9 · Which file goes home?

**9 · Master.** Only the Coordinator requests Master output. The local Workshop runs it without a new model Task. Workshop checks current permissions and source versions and uses the frozen edit. If you approved `r01` and the first attempt succeeds, watch and listen to `output/film-flow/RUN_ID/r01/a01/master.mp4` in full. **Approval 3** accepts that file. Uploading it requires separate permission.

[How to ask for a revision](production.md) · [The same story from Film Me’s side](https://github.com/soom-kang/film-me/blob/main/docs/workflow.md) · [Stage rules](../skills/film-flow/references/stages.md)
