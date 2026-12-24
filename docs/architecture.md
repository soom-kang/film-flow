# Who directs, who renders, who decides?

**English** · [한국어](architecture.ko.md) · [Guide](README.md) · [Home](../README.md)

A Director can ask to keep a laugh over a view of the pier. Who can open the original, and who can change that cut? The answer depends on the role and the project.

![Orca hosts separate roles. Film Flow assigns the work, Film Me renders the edit locally and you release copies and approve the result.](figures/architecture.svg)

[View full size](figures/architecture.svg) · [HTML source](figures/architecture.html)

## Responsibilities

| Part | What it owns |
|---|---|
| You | The Brief, permissions and budget. Choose the direction, approve the whole edit and accept one output file. |
| Orca | The Run, its sessions, work assignments (Tasks), delivery records (Dispatches) and completion signals. |
| Film Flow | The Skill that defines who works at each stage, what they receive and where work stops for a decision. |
| Coordinator | Owns the Run, records agreements, assigns work and arranges Master output. The Director chooses where to cut. |
| Director | One session carries Story, Pilot, Edit, Polish and revisions. Even an Astra Director has a separate session from the Astra Coordinator. |
| Scout and Audience | A Scout describes large collections when needed. A fresh Audience watches the first full preview that reaches Review. |
| Workshop | The video project’s local tools. In Film Me these protect footage, render ranges, assemble previews and export the approved edit. |
| Isolated renderer | An optional, offline machine environment that draws graphics from the Director’s source without seeing the film. |

## Follow one cut

1. You allow a protected copy of the conversation for the Director. In that session the Director hears the laugh and decides to let it run over the pier.
2. The Director writes the picture and sound ranges to `edit.json`. A local relay or the Coordinator passes on the permitted revision and time range. Film Me’s local Workshop renders that range.
3. You release the result to the Director, who watches it in context. The same Director can change the timing until the full preview is made. A later edit needs a new revision.

## Inside the Skill

[SKILL.md](../skills/film-flow/SKILL.md) sets the entry conditions and model assignments. Four reference files answer different questions during a Run.

| Question | Rule |
|---|---|
| When can work move on? | [Stages](../skills/film-flow/references/stages.md) defines each stage’s owner, output and stopping point. |
| How should the edit feel? | [Directing](../skills/film-flow/references/directing.md) guides story, rhythm and sound. Both candidates receive the same guide. |
| Which files can change hands? | [Handoff](../skills/film-flow/references/handoff.md) covers writers, revisions, receipts and resuming. |
| May a model see this clip? | [Capabilities](../skills/film-flow/references/capabilities.md) defines access, holds and recovery. |

## Where work lives

The following paths belong to the **video project**, even when the Skill is installed globally. `RUN_ID` is the Orca identifier. The layout below is for protected Film Me.

| Path | Contents and access |
|---|---|
| `input/` and `cache/` | Read-only originals and local working copies respectively. Both are inaccessible to model sessions. |
| `work/film-flow/RUN_ID/` | Run records such as `brief.md` and `run.json`. No session gets the whole tree. |
| `packets/LABEL/` inside the Run | Instructions and copies released to one session. |
| `pilot/CANDIDATE/` and `revisions/r01/` | The assigned writer’s inputs, including `story.md` and `edit.json`. Each file has one writer at a time. |
| `private/renders/revisions/r01/` | The Workshop’s frozen edit, `preview.mp4`, `timeline.json` and `binding.json`. Only you and the local Workshop can open private records. |
| `output/film-flow/RUN_ID/r01/a01/master.mp4` | First delivery attempt for that revision. Earlier outputs stay intact. |

In a project without a protected contract the preview and timeline normally sit in the revision folder. Read the [handoff rules](../skills/film-flow/references/handoff.md) for both layouts and [Film Me’s workspace guide](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md) for the local side.

[Follow all nine stages](workflow.md) · [See the Workshop exchange](film-me.md)
