# Choosing a cut and approving a film

**English** · [한국어](production.ko.md) · [Guide](README.md) · [Home](../README.md)

Watch the Pilot for a direction, the full preview for the edit and the final file for what you will keep. You answer all three in chat, in your own words. An unclear reply leaves the decision open, and you are asked again.

## 1 · Choose from the Pilot

Name a Director for one Pilot. If you leave the choice open, Astra and Opus cut the same event separately, with the same footage, sound and directing guide. You see `pilot-a.mp4` and `pilot-b.mp4` without names. The Coordinator offers no recommendation.

**Which would you watch again?** Choose, and the names are revealed. Only the selected Director continues. If neither fits, say what should change. A change in direction later returns to this decision.

![The same question can lead to a reaction shot or an empty pier. Choose A or B before learning which Director made it.](figures/director-selection.svg)

[View full size](figures/director-selection.svg) · [HTML source](figures/director-selection.html)

## 2 · Watch the full preview

> Keep the laugh around 2:10. Shorten the harbor view after it.

Say roughly when, what to keep and what to change. The same Director changes those cuts and shows you a revised preview. Unrelated scenes stay as they were. If an Audience session was available, its first impressions are an optional note. You decide what matters.

Your approval settles this version of the edit. A later change to a cut, title or blur leads to another preview.

## 3 · Accept the final file

Workshop renders the approved edit to a new file under `output/film-flow/RUN_ID/`. It keeps the preview’s source versions, frame times, effects, audio, captions and graphics. Watch the file and accept it in chat.

If a render fails, finished files and the edit stay intact and the failed work resumes. You are asked first if a retry costs extra. If a source changed, you see the affected Pilot or preview again. Agree to changed output conditions before rendering.

Accepting the file ends production. Publishing, uploading and sharing it need a separate request.

[Stage rules](../skills/film-flow/references/stages.md) · [Film Me delivery](https://github.com/soom-kang/film-me/blob/main/docs/delivery.md)

## Resume only: v1.3.0 and earlier

These rules continue a Run started before v1.4.0. Keep its original Skill, contract and mode.

![A changed cut becomes r02. A confirmed failed output of an unchanged r01 may be retried as r01/a02 after its cause is fixed and the previous writer stops.](figures/revision.svg)

[View full size](figures/revision.svg) · [HTML source](figures/revision.html)

- **Approval 1.** Both candidates work from a neutral Brief at 720p for 60–90 seconds, or the same shorter limit. Neither learns about project graphics, personal references or the other edit. Another Pilot needs permission for the additional work and cost.
- **Approval 2.** Watch the full preview yourself before reading the Audience’s words in `audience.md`. The Audience watches only the first safe preview, once. Another viewing needs permission. If a preview contains a new drawing, watch the whole file locally before releasing it to another session. That safety decision is separate from approval 2.
- **What approval 2 binds.** The revision, source versions and output conditions, with the preview and binding hashes in Film Me. After preview creation, moving a title or changing a source version requires a new revision, even before approval 2.
- **Approval 3.** Watch and listen to that exact file from beginning to end, including after a retry. Confirm the Run, revision, attempt and path, for example `output/film-flow/RUN_ID/r02/a01/master.mp4`.
- **Retries.** For a confirmed failure with unchanged settings, fix the cause and release the previous writer. One retry of that operation is allowed in a new attempt folder. A new folder or Task never resets the limit. Further retries need permission.
- Sharing, publishing and saving a reusable template require separate permission.
