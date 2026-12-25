# Who directs, who renders, who decides?

**English** · [한국어](architecture.ko.md) · [Guide](README.md) · [Home](../README.md)

A Director wants to keep a laugh over a view of the pier. Who assigns that work, who makes the picture and who can change the cut? The answer depends on the role.

## Responsibilities

| Part | What it owns |
|---|---|
| You | Ask in chat. Choose the direction, approve the full preview and accept the final file. Decide on extra cost, publishing, outside sharing and model changes. |
| Orca | The Run, its sessions, work assignments (Tasks), delivery records (Dispatches) and completion signals. |
| Film Flow | The Skill that defines who works at each point and where work stops for your decision. |
| Coordinator | Owns the Run, assigns work, manages sessions and models and requests the final output. The Director chooses where to cut. |
| Director | One session carries the story, Pilot, edit, finish and revisions. Even an Astra Director has a separate session from the Astra Coordinator. |
| Scout, Close look and Audience | Optional help with large collections, unclear ranges and a first impression. Skipped when unavailable. |
| Workshop | The video project’s local tools. In Film Me these read footage, render ranges, assemble previews, apply effects and export the approved edit. |
| Isolated renderer | An optional, offline machine environment that draws graphics from the Director’s source without seeing the film. |

## Follow one cut

1. You ask to keep the laugh over the empty pier. The Coordinator assigns the conversation and the Director locates the pause in the [available samples](models.md#what-the-crew-can-see-and-hear).
2. The Director writes the picture and sound ranges to `edit.json`. Film Me’s `observe --edit` renders and samples the join.
3. The Director compares both sides and adjusts the timing. You hear the result in the Pilot or the full preview.

You stay in chat throughout. The Coordinator handles the project’s internal commands, session links and requests.

## Inside the Skill

[SKILL.md](../skills/film-flow/SKILL.md) sets the entry conditions and model assignments. Four reference files answer different questions during a Run.

| Question | Rule |
|---|---|
| When can work move on? | [Stages](../skills/film-flow/references/stages.md) |
| How should the edit feel? | [Directing](../skills/film-flow/references/directing.md). Both candidates receive the same guide. |
| What does an assignment contain, and how does work resume? | [Handoff](../skills/film-flow/references/handoff.md) |
| What happens when a model or tool is unavailable? | [Capabilities](../skills/film-flow/references/capabilities.md) |

## Where work lives

These paths belong to the **video project**, even when the Skill is installed globally. `RUN_ID` is the Orca identifier.

| Path | Contents |
|---|---|
| `input/` | Read-only originals. Workshop reads only what you named. |
| `cache/` | Local working files that can be made again. |
| `work/film-flow/RUN_ID/` | Records, requests, story and edits for one film. Each file has one writer at a time. |
| `output/film-flow/RUN_ID/` | Delivered files. Earlier outputs stay intact. |

Read the [handoff rules](../skills/film-flow/references/handoff.md) and [Film Me’s workspace guide](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md) for the details.

[Follow the whole film](workflow.md) · [See the Workshop exchange](film-me.md)

## Resume only: Film Me contracts 1.0–1.3

A Run started before v1.4.0 keeps its original Skill, owner, workspace, contract and recorded mode. The [v1.3.0 Skill](https://github.com/soom-kang/film-flow/tree/v1.3.0/skills/film-flow) holds the full rules. Never apply this layout to a new film.

![Orca hosts separate roles. Film Flow assigns the work, Film Me renders the edit locally and you release copies and approve the result.](figures/architecture.svg)

[View full size](figures/architecture.svg) · [HTML source](figures/architecture.html)

| Path | Contents and access |
|---|---|
| `input/` and `cache/` | Inaccessible to model sessions. |
| `work/film-flow/RUN_ID/` | Run records such as `brief.md` and `run.json`. No session gets the whole tree. |
| `packets/LABEL/` inside the Run | Instructions and copies you released to one session. |
| `pilot/CANDIDATE/` and `revisions/r01/` | The assigned writer’s inputs, including `story.md` and `edit.json`. |
| `private/renders/revisions/r01/` | The frozen edit, `preview.mp4`, `timeline.json` and `binding.json`. Only you and the local Workshop can open private records. |
| `output/film-flow/RUN_ID/r01/a01/master.mp4` | First delivery attempt for that revision. |

A local relay or the Coordinator passes on the permitted revision and time range. You release each result to the Director. A later edit needs a new revision. In a project without a protected contract the preview and timeline normally sit in the revision folder.
