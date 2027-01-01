# How Film Flow and Film Me work together

**English** · [한국어](film-me.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.6.0

Film Flow directs the work in Orca. Film Me's local Workshop checks permitted sources, records assignments and creates files. This page covers workflow v8. Existing films keep their recorded Workshop.

<a id="story-scope"></a>

## New films with palette 4

Use contract 1.6 and palette 4 for 1.6.0. Keep palette 3 for 1.5.7 and palette 2 for 1.5.6. Read the [changes for new films](updates-v1.6.0.md) first.

Follow the matching local Film Me `workshop/README.md`. Consult `COVERAGE` for listener permissions and returned audio, `EFFECTS` for fixed pins and `accents[]`, `BALANCED` for file handoff and `story_checks`, and `FACES` for masks in the current display. Hold new production on a one-sided match. Existing permissions, approvals and Director assignments stay with their original films.

<a id="a-new-film-with-contract-14"></a>
<a id="faces"></a>
<a id="what-the-director-can-draw-on"></a>
<a id="graphics-and-scene-effects"></a>
<a id="from-preview-to-final-file"></a>
<a id="actions-a-workshop-must-explain"></a>
<a id="resume-only-contracts-1013"></a>

## Who runs each step?

Users name footage, limits and creative decisions in chat. The operator works at the paired Film Me 1.6.0 root with `.venv/bin/python -m workshop`. The [Film Me specification](https://github.com/soom-kang/film-me/blob/v1.6.0/workshop/README.md) defines the CLI and edit format.

| Owner | Command or record | Meaning |
|---|---|---|
| Coordinator | `start --workflow v8 --run ID PATH...`, then `task --run ID --file FILE` | Open authorized sources, record the Brief, limits, requirements and assignments |
| Assigned viewers | `survey --run ID --task TASK --assigned --compact` or `observe` | Batch explicitly assigned sources. Use `observe` for initial owner viewing, Audience, narrow ranges and permitted WAV requests. |
| Selected balanced Director | `survey --run ID --task TASK --assigned --sound --transcribe --compact --compare` | On revisits with permission to transcribe the assigned sources, distinguish matching text from changes. Cite current evidence IDs. |
| Coordinator | `coverage --run ID --compact` | Read progress from adopted records. Zero pending still returns `review`. |
| Coordinator | `coverage --run ID` | Reconcile source intervals, photos, unresolved items and Director decisions before full-film handoff. |
| Director | `snapshot --run ID --task TASK --edit` without face work, otherwise `face-track --run ID --task TASK --edit` | Bind only the assigned edit. Complete required face and manual checks before handoff |
| Coordinator | Record `action=result` after successful `worker_done` | Match the snapshot and placements when using `handoff.json`. Render only after `adopted: true`. |
| Coordinator | `pilot --run ID --candidate NAME --profile pilot` for each, then `neutral --run ID --packet PAIR_ID NAME1 NAME2` | Confirm both outputs before creating and showing the anonymous pair. A separately adopted mix uses `--profile micro` |
| Coordinator | `preview --run ID --rev r01 --profile balanced`, later `--profile conform` | Check the rough cut first. Confirm details before rendering the screening bundle |
| Coordinator | `master --run ID --rev r01 --attempt a01` | Render only from a current approved screening bundle |
| Coordinator | `task --run ID --budget`, `task --run ID --metrics --compact` | Read time to the next checkpoint and aggregate worker usage. Omit `--compact` for details. Keep missing values `unknown`. |

## What holds delivery?

Requested masking covers every selected appearance, including inserts and transitions. An empty detection result cannot prove an empty scene. The owner can confirm a manual proposal only after inspecting a private 25 fps excerpt. Automatic tracking needs separately approved local dependencies and evidence. Film masking cannot hide unmasked sources from production models.

<a id="kinetic-type"></a>

Give the [main title, subtitle and scene headings](directing.md#kinetic-type) separate unpinned `titles[]` entries. Link each to a `type` motion through `style_ref`. Even two lines move together, so use separate entries and times for successive reveals. Set `pin:true` only on the place name once the arrival heading clears. All `titles[]` intervals must be disjoint across the edit.

On the main picture cut use `diary[]` for reflections without outer parentheses and `reactions[]` for `shake`, `impact`, `arrow` or `ring`. Give each item a unique ID and absolute edit times. Place `kick` and `bounce` directly in `captions[].motion` for speech only. Use [native reactions](directing.md#reactions) from the Pilots onward. Reserve separate artwork composites for the full film.

In the [actual output](production.md#story-checks), verify `kinetic` through movement of real speech in `captions[]` and `location` through the fixed pin and name. Only unpinned `titles[]` entries are title candidates. Check `diary` and `reaction` separately at the actual reflection and requested motion on the assigned cut. For `title` locate the main title ID and time in `story.md` and compare the words on screen. Inspect a subtitle separately even on that same cut. Follow `workshop/EFFECTS.md` in the matching Film Me checkout for fields and timing.

A required place name needs evidence. Only licensed short sound IDs from the Brief may accompany location sound. Missing material holds the affected work. Never substitute an unapproved source, download, model, graphic program or transfer.

Each `confirm` for output ties actual checks to the returned basis. Confirm `shown` after delivery. A checked full cut needs `full_ready=true`. Only an explicit user decision can advance an approval. See the [operator handoff](../skills/film-flow/references/handoff.md).

## Keep reading

[From brief to Master](workflow.md) · [Files across the nine stages](https://github.com/soom-kang/film-me/blob/v1.6.0/docs/workflow.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.6.0/workshop/README.md)

## Contract 1.6

Disclose any unheard files after local technical review. Verified mode requires complete listening. Recheck sources and screen evidence before sharing and separate delivery from receipt time. [Integration](../skills/film-flow/SKILL.md)
