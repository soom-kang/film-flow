# Nine stages, three decisions

**English** · [한국어](workflow.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Under Film Flow `1.4.1` (workflow `v7`, contract `1.4`, engine `6`), a film finishes only after nine ordered stages and three chat approvals. Stages share one run, with one Director carrying Story through Polish.

![A film moves through nine ordered stages, pausing at Pilot, Review, and Master for three user approvals in chat.](figures/workflow.svg)

[Full size](figures/workflow.svg) · [HTML source](figures/workflow.html)

<a id="ask"></a>
<a id="who-works-when"></a>

## Nine stages and outputs

| Stage | Owner | Output |
|---|---|---|
| 1 Brief | Coordinator | Footage, direction, limits in `brief.md` |
| 2 Ingest | Workshop | Read-only sources, no model judgement |
| 3 Discover | Director, Coordinator, Scout | Ranges, gaps in `moments.md` |
| 4 Story | Director or Coordinator | `story.md` or neutral facts |
| 5 Pilot | Director or two candidates, Coordinator | `720p` Pilots (**Approval 1**) |
| 6 Edit | Chosen Director | Remaining discovery, `story.md`, `edit.json` |
| 7 Polish | Same Director, Coordinator | Final `edit.json`, full preview |
| 8 Review | User, optional Audience | Preview revision (**Approval 2**) |
| 9 Master | Coordinator, local Workshop | Final file, no model task (**Approval 3**) |

In chat, you name footage, limits, and approvals plainly. As operator, the Coordinator tells you once that scenes and sound may reach model providers, confirms `worker_done` and `adopted: true` before renders, and keeps sources read-only.

## Who looks at the footage first?

Contract `1.4` has no `mode`. For a small folder, a named Director explores the footage. If no Director is named, the Coordinator first records one event as `pilot_only`. For large or uncertain volumes, Scout surveys the footage. Close look can examine a short reaction if needed. Named Directors make one Pilot. When open, the Coordinator picks an event from small footage or Scout notes, writes neutral facts, and assigns Astra and Opus. Workshop links both assignments before either candidate observes. The Coordinator adopts each edit, renders it and makes anonymous copies named `pilot-a.mp4` and `pilot-b.mp4`. Optional Audience reviews the first preview in parallel.

Skip unavailable Scout, Close look, or Audience (small route per event without Scout). With one candidate available, finish local preparation and ask in chat whether to proceed alone. Stop there if a named Director or both candidates are unavailable, startup checks fail, isolation is requested, or a requirement lacks support. Never substitute models without consent. On faults, stop affected work, keep prior files, and report without personal details.

<a id="1--which-cut-would-you-watch-again"></a>
<a id="2--does-the-pause-work-in-the-whole-film"></a>
<a id="3--which-file-goes-home"></a>

## Three approvals and rework

**Approval 1** locks Director and direction, **Approval 2** clears one revision for Master, and **Approval 3** accepts delivery and ends the film. Unclear replies never count. Publishing, outside delivery, and paid charges need separate requests. Direction or Pilot-source changes return to Approval 1. Cut or full-film source changes need a new revision for Approval 2. Output-only faults retry Stage 9 on that revision in a new attempt folder.

## Holding the reaction a little longer

With a small folder and no Director selected, someone asks "Shall we go now?" and another laughs after a pause. The Coordinator samples `S001` over `[10000, 14000)` at `12 fps` into `moments.md` (`pilot_only`), separating transcript and expression without guessing laugh sound. When both candidates are assigned together, one cuts after the question while the other holds for the laugh, giving blind Pilots for Approval 1. The chosen Director puts those four seconds at `[2000, 6000)` in `edit.json` for `r01`. Requesting a longer laugh after `r01` approval creates `r02` for Approval 2, then Stage 9 renders `r02` locally for Approval 3.

To start in chat, name footage paths, direction, and any scene, folder, model, or transfer limits. Each approval advances the run until Approval 3.

<a id="resume-only-nine-stages-under-v130-and-earlier"></a>

## Keep reading

[Roles, models and effort](models.md) · [Choosing a Pilot](directing.md) · [Approvals and revisions](production.md) · [Files across the nine stages](https://github.com/soom-kang/film-me/blob/main/docs/workflow.md)
