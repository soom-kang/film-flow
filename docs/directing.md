# One Pilot or two?

**English** · [한국어](directing.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Film Flow renders one 720p Pilot when you name a Director in chat and two anonymized Pilots when the choice stays open, letting Astra and Opus cut one scene independently.

![Two Directors cut the same event independently. The Coordinator removes their names before the user chooses.](figures/directing.svg)

[Full size](figures/directing.svg) · [HTML source](figures/directing.html)

## One Pilot or two by choice

Choose Astra (`gpt-6.3-astra`), Opus (`claude-opus-5-6`), or an open comparison in chat. Astra's Coordinator and Director run in separate sessions.

| Choice | Pilot editor | Prep before Pilot | Output |
|---|---|---|---|
| Named Director | Chosen Director | Checks small footage or Scout notes, writes `story.md` | One 720p Pilot |
| Open Director | Astra and Opus | Coordinator picks one event and neutral facts | `pilot-a.mp4`, `pilot-b.mp4` |

<a id="give-a-scene-a-reason-to-stay"></a>
<a id="would-a-drawing-help"></a>

## Same event and neutral prep

Candidates never search footage for an event. On small footage, the Coordinator checks your named event or the first complete one in shooting order and logs `pilot_only` ranges and gaps in `moments.md`. On large footage, it picks one event from Scout notes in the same order.

Next, it prepares neutral facts, coordinates, and actual lines, omitting order, opening, ending, and style, then assigns both candidates. Workshop links both requests at assignment before either observes. Each works in an isolated folder with identical source versions, picture and sound windows, sampling schedule, neutral `brief.md`, directing guide, permitted transcripts, 100 ms levels, and editing actions (settling a common set if one cannot read an input). Neither gets WAV audio or the other's work. Both cut 60–90 seconds, or a shorter shared range, at matching 720p settings.

<a id="try-the-cut-in-context"></a>

## Blind review and example

After adopting both edits, the Coordinator renders them, strips names, slates, and metadata with `neutral`, and shuffles them into `pilot-a.mp4` and `pilot-b.mp4`, noting gaps by file and range. It hides the name map and makes no recommendation. If asked, it suggests the cut you want to watch again.

For example, in small open-choice footage, `S001` shows someone asking "Shall we go now?" before a delayed laugh. The Coordinator samples `[10000, 14000)` at 12 fps, logging transcribed speech and visible expression separately under `pilot_only` without guessing tone or laugh sound. Once both link on that shared range and indirect sound data, one candidate may cut after the question while the other holds for the laugh.

## When to stop and next step

- **Unavailable roles.** If your named Director or both candidates cannot start, Film Flow stops after local prep, keeping `brief.md`. With one left, the Coordinator asks whether to run alone.
- **Unknown handoff.** When a linked candidate's status is `unknown`, observation waits for confirmation and late expired results are excluded.
- **No fit.** Stop or revise `brief.md` before another Pilot, and explicitly approve model changes or added paid charges.

Reply in chat with Approval 1 to confirm the direction or pick `pilot-a.mp4` or `pilot-b.mp4`. The Coordinator reveals the models and sends no more work to the other candidate. Approval 1 covers this film unless you set a wider preference. In the same session, the chosen Director takes over `moments.md` if `pilot_only` applies, finishes any remaining exploration and `story.md`, and builds `edit.json`.

## Keep reading

[From brief to Master](workflow.md) · [Approvals and revisions](production.md) · [Putting direction into a cut](https://github.com/soom-kang/film-me/blob/main/docs/creative-direction.md)
