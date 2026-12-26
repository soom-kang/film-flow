# Nine stages, three decisions

**English** · [한국어](workflow.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.5.1

In v8, both Directors start from the same event. The one you select carries the whole story through the edit. Give the footage path, priorities and any restrictions in chat. There is no fixed length for the full film.

```mermaid
flowchart TD
    event["Shared event and key moments"] --> a["Independent cut 1"]
    event --> b["Independent cut 2"]
    a --> pair["Anonymous pair and moment chart"]
    b --> pair
    pair --> choice{"Choose pacing and treatments"}
    choice -->|Optional| micro["8–12 second mix"]
    micro --> choice
    choice -->|Approval 1| full["Full balanced cut and feedback"]
    full -->|Revise| full
    full --> bundle["720p conform and 1080p details"]
    bundle -->|Approval 2| master["1080p Master"]
    master -->|Approval 3| done["Final file accepted"]
```

<a id="ask"></a>
<a id="who-works-when"></a>
<a id="1--which-cut-would-you-watch-again"></a>
<a id="2--does-the-pause-work-in-the-whole-film"></a>
<a id="3--which-file-goes-home"></a>
<a id="resume-only-nine-stages-under-v130-and-earlier"></a>

## Nine stages and outputs

| Stage | What happens |
|---|---|
| 1 Brief | The Coordinator records your first request, what must appear and what may be shared. You hear once that editing scenes and sound may reach production model providers |
| 2 Ingest | Workshop opens only the permitted paths read-only. Unreadable permitted files remain unresolved |
| 3 Discover | The Coordinator or Scout finds the comparison event while discovery continues. Close look may revisit a fleeting reaction |
| 4 Story | Both candidates get the same facts and ordered key moments. Each writes an independent treatment |
| 5 Pilot | Compare anonymous 720p cuts with matched timestamps. **Approval 1** sets the base Director and any borrowed treatments |
| 6 Edit | The chosen session records what to keep or drop, links conversations and reactions and builds the complete story |
| 7 Polish | The crew checks joins, effects, sound and requested masks. Watch the full `balanced` cut and request changes |
| 8 Review | **Approval 2** applies to the exact `conform` 720p film and required 1080p details together |
| 9 Master | Workshop renders locally from frozen inputs. **Approval 3** accepts the latest delivered 1080p file |

## What counts as a complete preview?

The first full cut needs all permitted footage accounted for, the required story and effects verified in the output, requested masks checked and a playable file. A render alone cannot establish completion. A fresh optional Audience may comment once on that first cut without delaying your feedback. Earlier excerpts have no approval role.

If you want to hold a laugh longer, name the file and time if known. The Director checks the question, pause and answer together, creates a new revision and checks both joins. Approval 2 then applies to that revised screening bundle.

## Timing

About 15 minutes to both Pilots and 60 minutes to a first complete cut are experimental goals assuming selection by minute 20. Measure from your original request including waits and source checks. If work takes longer, expect an updated estimate with the outstanding task. The target never limits film length.

Existing v7 and earlier films [resume in their original environment](recovery.md).

## Keep reading

[Roles, models and effort](../skills/film-flow/SKILL.md#roles-and-models) · [Choosing a Pilot](directing.md) · [Approvals and revisions](production.md) · [Files across the nine stages](https://github.com/soom-kang/film-me/blob/main/docs/workflow.md)
