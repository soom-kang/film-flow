# How Film Flow and Film Me work together

**English** · [한국어](film-me.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Film Flow decides who works on a scene and what they may use. Film Me provides the local Workshop that reads the sources, returns observations and makes the output. The handoff is a versioned assignment, a Director’s edit and a recorded result.

![Film Flow sends scoped assignments and edits to Film Me, which returns bounded samples, adoption results, and renders.](figures/film-me.svg)

[Full size](figures/film-me.svg) · [HTML source](figures/film-me.html)

<a id="a-new-film-with-contract-14"></a>

## User chat and operator commands

Users stay in chat to name footage, guide direction, and approve the Pilot, full preview, and final file. Never send commands, IDs, or JSON files.

Operators run `python -m workshop` from the project root. Only the starting Coordinator runs `start`, `task`, `note`, and `master`. Workers run `observe` and `cue`, then submit `edit.json`.

<a id="faces"></a>
<a id="what-the-director-can-draw-on"></a>
<a id="graphics-and-scene-effects"></a>

## Core exchanges

| Exchange | Film Flow sends | Film Me returns |
|---|---|---|
| Intake | `start` with Orca Run ID and `input/` or Run `assets/` paths | Read-only `inputs.sources` (`S001`, `v1`), `inputs.changed`, `inputs.available`, `run.json`, contract seal |
| Scope | `task` JSON with IDs, versions, `[start, end)` ms ranges, sampling | `observe` (`--source`, `--edit`, `--preview`, max 30 seconds, `1–24 fps`, 48 images, `100 ms` `--sound`) |
| Edit | Director `edit.json` after `cue` and `observe --edit`, plus gaps | Validation preserving prior edits and renders |
| Adoption | `task` logging `worker_done` result, then `pilot`, `preview`, or `master` | `adopted: true` before full `pilot` or `preview`, then render |

Video and audio ranges are checked separately, and `--transcribe` or `--audio` requires `--sound`. Original-owner initial observation, all Pilots, and Opus receive no WAV.

<a id="from-preview-to-final-file"></a>

## Example exchange

In a fictional clip, someone asks "Shall we go now?" and another smiles after a pause. After neutral preparation, the Coordinator assigns `S001` (`v1`), `[10000, 14000)` at `12 fps`, and indirect sound to two Pilot candidates. Workshop links both before observation starts, and neither receives the other's result. On `worker_done`, the Coordinator reads and logs each output via `task`, confirms `adopted: true`, and renders blinded pilots (approval 1).

The chosen Director places those 4 seconds at `[2000, 6000)` (normal speed from 2 seconds) in `edit.json`, checking nearby cuts via `observe --edit`. Adoption enables preview `r01`. Asking to extend the smile creates `r02`, repeating adoption and preview for approval 2 before a local `master` (no model Task) and approval 3.

<a id="actions-a-workshop-must-explain"></a>
<a id="resume-only-contracts-1013"></a>

## When to stop and next step

Stop affected work and keep the last good files on mismatch.

- **Contract or session.** Keep `brief.md`, name the gap, and stop if Orca or `python -m workshop session` cannot verify the Coordinator, or `workshop/README.md` lacks contract `1.4`. Never edit `run.json` or the contract seal, or start an older contract.
- **Footage.** Ask for other footage when `inputs.available` is `0`. If a source becomes `v2`, `v1` stops opening, so reopen only dependent work.
- **Handoff or adoption.** Send once on `send: true`. On `unknown`, verify state without resending (holding linked Pilot observation), and exclude late or expired results. Hold submission and adoption on uninspected required scenes, and skip full `pilot` or `preview` without `adopted: true`.
- **Tool or render error.** Report the step and error without secrets or personal details, never dropping required cut effects or running offline render VM work on the host.

Once mismatches clear and `adopted: true` returns, render the pilot or preview for the user in chat.

## Keep reading

[From brief to Master](workflow.md) · [Files across the nine stages](https://github.com/soom-kang/film-me/blob/main/docs/workflow.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.md)
