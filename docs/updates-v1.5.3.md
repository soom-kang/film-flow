# Film Flow v1.5.3 release notes

December 28, 2026 · [한국어](https://github.com/soom-kang/film-flow/blob/v1.5.3/docs/updates-v1.5.3.ko.md) · [Film Me v1.5.3](https://github.com/soom-kang/film-me/releases/tag/v1.5.3)

**The selected Director can spend less time rereading familiar dialogue and shots.** Resolve unreadable sound tails before editing. When masks change within an assignment, focus recalculation on the affected cuts.

## What changes during production

| Stage | Procedure | Evidence to keep |
|---|---|---|
| Initial survey | Start with ordered sheets. For a missing sound tail, compare adjacent windows and retry once with a different start and sound only. | Exact gaps, rounded intervals and impact on the edit |
| Revisit | The selected Director compares pictures and sound separately with `survey --compact --compare`. A fully covered transcript matching the adopted base exactly can appear as `same_as`. | Current evidence IDs and the actual scope inspected. Reopen the text in the current observation when uncertain. |
| Manual masks | Group related proposals from one snapshot into separate ranges. The Coordinator inspects every frame of each range at 25 fps. | Individual decisions, the full tracking result and the masks visible in the actual output |
| Progress | Use `coverage --compact` to read adopted records. | Keep full `coverage` and actual output checks for full-film handoff. |

## When the same Director can continue

The user decides whether to exclude unreadable sound tails. Keep the same session only if the [initial survey conditions](https://github.com/soom-kang/film-flow/blob/v1.5.3/skills/film-flow/references/handoff.md#sound-tails) hold and Workshop confirms the same assignment. Preserve evidence within the revised grant. Replace mixed requests containing excluded audio and any pictures that reference them.

After a temporary read failure, resume at the failed window if inputs and permissions still match. Reopen the whole page if the page check failed. Source replacement during issuance or page checks sets `replan_required:true`. Workshop withholds paths. Discard the cursor and recheck the revision and assignment.

## Time and tokens

The budget runs from the first request through first Master delivery, including approval waits and retries. Plan for up to two hours for a ten-minute film and aim for four hours with a five-hour ceiling for a one-hour film. Actual times and savings remain unmeasured.

`task --metrics --compact` separates reported worker usage from local issuance counts. Missing reports stay `unknown`. Reused mask counts alone cannot establish token savings or the share of a weekly allowance consumed.

## Installation

Pair Film Flow and Film Me 1.5.3 with workflow v8, contract 1.5 and engine 7 for new films. Install either `film-flow.zip` or `film-flow.skill`. They have identical contents. Resume existing films with their original installations and sessions.

[Setup and prior versions](https://github.com/soom-kang/film-flow/blob/v1.5.3/docs/setup.md) · [Recovery](https://github.com/soom-kang/film-flow/blob/v1.5.3/docs/recovery.md) · [Workshop changes](https://github.com/soom-kang/film-me/blob/v1.5.3/docs/updates-v1.5.3.md)
