# Which changes need another approval?

**English** · [한국어](production.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

A change in Film Flow reopens only the approvals tied to it. Cut, sound, caption, or effect edits create a new revision and repeat Approval 2. Direction changes return to Pilot and Approval 1. Failed Master renders keep Approval 2 on a new attempt.

![State diagram mapping direction changes, edits, and Master failures to Approval 1, Approval 2, or a new attempt.](figures/production.svg)

[Full size](figures/production.svg) · [HTML source](figures/production.html)

<a id="1--choose-from-the-pilot"></a>
<a id="2--watch-the-full-preview"></a>
<a id="3--accept-the-final-file"></a>

## Adoption and user approvals

After a successful `worker_done` on `edit.json`, the Coordinator checks the result against the request, confirms all requirements are settled and records the task result. Render only after Workshop returns `adopted: true`. Workshop verifies the request, edit, and sources before rendering and placing files, dropping late or expired results.

1. **Approval 1** picks the Pilot direction in chat and locks that Director session for this film. Unselected candidates receive no further work.
2. **Approval 2** confirms a full preview, normally `r01`, after Edit and Polish. The Coordinator notes resolution, gaps, and sound to judge, while an optional separate Audience reviews in parallel without delaying you.
3. **Approval 3** accepts the local Master file rendered from Approval 2 with no model task or added edits. The Coordinator shares the exact path and notes if unwatched, without requiring viewing proof.

## Which approval each change reopens

| Change | Next step | Approvals to repeat |
| --- | --- | --- |
| Direction changes | Pilot | Approval 1, 2, 3 |
| Pilot source changes | Pilot | Approval 1, 2, 3 |
| Cut, sound, caption, or effect edit | New revision | Approval 2, 3 |
| Full-film-only source changes | New revision | Approval 2, 3 |
| Master fails, or final file missing or changed | New attempt, same revision | Approval 3 |
| Unused source changes | None | None |

Rendered folders stay fixed. For chat edit requests, the Coordinator forwards your words to the same Director as the next revision, such as `r02` from `r01`. That retires Approval 2, drops stale Audience notes, and skips later Audience reviews. Overall color or mix edits affect the whole film. Direction changes make only the new edit eligible, and you revise `brief.md` if neither Pilot fits. Master attempts like `a01` and `a02` run once each after a fix.

## Example with a delayed laugh

In `S001`, `[10000, 14000)` shows one person asking "Shall we go now?" and the other laughing later, placed at `[2000, 6000)` in `r01`. After approving `r01`, you ask in chat to hold the laugh longer. The Coordinator assigns `r02`, adopts `edit.json`, and renders its preview. You repeat Approval 2 before Master renders `a01`. If `a01` fails, `a02` retries from `r02` under that Approval 2. Cutting immediately after this question changes a single shot. It still needs Approval 2 on the new revision. If you replace the Pilot’s guiding choice for the whole film, for example by switching from lingering reactions to a fast travel montage, return to Pilot and Approval 1. Ask which scope the user means if it is unclear.

<a id="resume-only-v130-and-earlier"></a>

## When to stop and next step

Hold submission and adoption where required scenes stay uninspected while independent parts continue. Confirm in chat before paid Pilots, model changes, or changed Master output conditions, and avoid overlapping runs on the same film. Approval 3 finishes production. Publishing and outside delivery need separate permission.

Next, state your approval or requested change in chat. The Coordinator runs operator steps and reopens only affected approvals.

## Keep reading

[Choosing a Pilot](directing.md) · [Delivery and acceptance](https://github.com/soom-kang/film-me/blob/main/docs/delivery.md) · [Recovering a local job](https://github.com/soom-kang/film-me/blob/main/docs/recovery.md)
