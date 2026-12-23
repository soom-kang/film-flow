# film-me

English | [한국어](film-me.ko.md) | [Documentation](README.md)

film-me is a proposed separate project that could supply a Workshop for Film Flow. It is not included here, and no working version is available through this repository.

![Proposed boundary between Film Flow and film-me](figures/film-me.svg)

[Diagram source](figures/film-me.html)

## Proposed boundary

Film Flow would keep the story, assignments and approvals. film-me would handle media operations on your machine. Your video project would still hold the footage, records and `workshop/README.md`.

## Actions a Workshop must explain

- List sources and make proxies
- View a selected range
- Render a range
- Assemble a full preview
- Output an approved revision
- Make neutral Pilot copies when the Director is open

The Workshop owner chooses the tools and commands. This page defines no command names because none exist yet.

## Handoff and artifacts

| Received | Returned |
|---|---|
| Permitted sources | Source listing, versions and proxies |
| `edit.json` and bound source versions | `preview.mp4` and matching `timeline.json` |
| Approved revision and output conditions | `master.mp4` in a new attempt folder |
| Failed operation | Exact step and error without secrets |

In the hypothetical Hawaii film, `edit.json` could let the harbor sound begin before its picture and hold the waves after the laugh. The Workshop would render those choices without making creative ones.

## What you can decide now

You can wait for film-me or prepare another Workshop that covers the same actions. CapCut projects, SRT files and portable packages also need explicit support.

The manual review policy applies to film-me. It must not hold tests, evals, probes or functions that judge their own results.

File meanings are in [handoff.md](../skills/film-flow/references/handoff.md).
