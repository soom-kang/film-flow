# Nine stages, three decisions

**English** · [한국어](workflow.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.5.7

In v8, both Directors start from the same event. The one you select carries the whole story through the edit. Give the footage path, priorities and any restrictions in chat. There is no fixed length for the full film.

```mermaid
flowchart TD
    event["Shared event and key moments"] --> listen["Confirm required listening"]
    listen --> a["Independent cut 1"]
    listen --> b["Independent cut 2"]
    a --> pair["Anonymous pair and moment chart"]
    b --> pair
    pair --> choice{"Choose pacing and treatments"}
    choice -->|Optional| micro["8–12 second mix"]
    micro --> choice
    choice -->|Approval 1| rest["Cover remaining sound and complete discovery"]
    rest --> full["Full balanced cut and feedback"]
    full -->|Revise| full
    full --> bundle["720p conform and 1080p details"]
    bundle -->|Approval 2| master["1080p Master"]
    master -->|Approval 3| done["Final file accepted"]
```

<a id="story-scope"></a>

## Time and tokens in 1.5.7

Split work at first anonymous pair delivery and the user's actual selection message to distinguish the Pilot, pre-selection wait and analysis, and work through first full delivery. Count concurrent time once. Separate listening, failures, revisions, cache and missing reports. For long films also report figures per permitted source hour. Issued media cannot establish token usage.

Aim to reduce elapsed time, total tokens and tokens excluding cache reads together against a comparable fully measured run while preserving story and review quality. Report 10% simultaneous improvement only when all three are at most 90% of baseline. Cut repeated research, explanations and optional renders first. Timing below does not measure full direct listening.

<a id="ask"></a>
<a id="who-works-when"></a>
<a id="1--which-cut-would-you-watch-again"></a>
<a id="2--does-the-pause-work-in-the-whole-film"></a>
<a id="3--which-file-goes-home"></a>
<a id="resume-only-nine-stages-under-v130-and-earlier"></a>

## Nine stages and outputs

| Stage | What happens |
|---|---|
| 1 Brief | The Coordinator records your first request, listening scope, story, teaser, title, required scene effects and sharing limits. You hear once that editing scenes and sound may reach production model providers |
| 2 Ingest | Workshop opens only the permitted paths read-only. Unreadable permitted files remain unresolved |
| 3 Discover | Identify the shared event, late reactions, travel and wordless scenes. Listen to the shared event for Pilots alone or all permitted sound for a full request. Other picture research can proceed in parallel. |
| 4 Story | Both candidates get the same facts and ordered key moments. Start independent edits after the Coordinator confirms `listen_status` is ready for both tasks. |
| 5 Pilot | Compare anonymous 720p cuts with matched timestamps. **Approval 1** sets the base Director and any borrowed treatments |
| 6 Edit | On expansion, hear any remaining source intervals first. The chosen session records keep and drop reasons, links conversations and reactions with [scenery and diary](directing.md#diary), then draws the [teaser](directing.md#opening) from the full story. |
| 7 Polish | The Director and Coordinator check joins, effects, sound and masks in [the edit and the actual file](production.md#story-checks). Watch the full `balanced` cut and request changes |
| 8 Review | **Approval 2** applies to the exact `conform` 720p film and required 1080p details together |
| 9 Master | Workshop renders locally from frozen inputs. **Approval 3** accepts the latest delivered 1080p file |

## What counts as a complete preview?

The first full cut needs all permitted footage accounted for, the required story and effects verified in the output, requested masks checked and a playable file. A render alone cannot establish completion. A fresh optional Audience may comment once on that first cut without delaying your feedback. Earlier excerpts have no approval role.

If you want to hold a laugh longer, name the file and time if known. The Director checks the question, pause and answer together, creates a new revision and checks both joins. Approval 2 then applies to that revised screening bundle.

## Timing

Plan up to 120 minutes for a finished ten-minute film. For a one-hour film aim for 240 minutes with a 300-minute ceiling. Measure from the original request to first Master delivery, including source checks, approval waits, model limits and retries. Track final acceptance separately. Actual performance depends on the footage and environment.

| Finished duration | Both Pilots | Remaining survey | Edit and mix | Masks and balanced preview | Conform and Master | Waits and repairs |
|---|---:|---:|---:|---:|---:|---:|
| 10 min ceiling | 15 min | 20 min | 25 min | 20 min | 20 min | 20 min |
| 60 min goal | 20 min | 40 min | 50 min | 45 min | 55 min | 30 min |
| 60 min ceiling | 25 min | 50 min | 60 min | 55 min | 70 min | 40 min |

The Coordinator reads `task --budget` at deliveries and material delays. `checkpoint_remaining_s` gives the time left in seconds to the planned first delivery of `next_checkpoint`. If negative, check the bottleneck, `goal_remaining_s` and the ceiling's `remaining_s` immediately. If a miss is likely, report the bottleneck, work left and any supported estimate. Let the story set the duration. Use `task --metrics` for per-assignment processing and reported model usage. Separate pictures issued from pictures seen. Leave unreported tokens unknown.

Use `task --metrics --compact` for totals. Separate `cache_read` and `cache_write` using the provider's definitions. Local frame and sheet counts are independent of provider billing. Supply `shown.value.delivered_at` only for known delivery times. The fallback is the receipt time before rechecking the files. At follow-up, read the last reviewed interval and open issues in the existing note. The Director can put `snapshot`, `placements` and `details` in `handoff.json`. Submit its snapshot ID in `result.handoff` after actual worker completion.

Existing v7 and earlier films [resume in their original environment](recovery.md).

## Keep reading

[Roles, models and effort](../skills/film-flow/SKILL.md#roles-and-models) · [Choosing a Pilot](directing.md) · [Approvals and revisions](production.md) · [Files across the nine stages](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/workflow.md)
