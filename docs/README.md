# Film Flow guides

**English** · [한국어](README.ko.md) · [Film Flow](../README.md) · v1.5.5 · [v1.5.5 release notes](updates-v1.5.5.md)

For new projects, use this checkout’s [teaser and story guidance](directing.md#opening) and [checks before sharing](production.md#story-checks). Links to tagged releases describe the guidance at release time. Changing this checkout does not automatically update a previously installed Skill.

Start with the decision you need to make. Film Flow covers chat approvals, role assignments and recovery. For a command or a file format, follow the links to Film Me.

Start with [setup](setup.md), [the workflow](workflow.md) and [Pilot comparison](directing.md). This version pairs Film Flow and Film Me 1.5.5 with workflow v8, Workshop contract 1.5 and engine 7. Use the paired Film Me checkout’s `workshop/README.md` for commands.

<a id="which-guide-answers-which-question"></a>

## Where to start

For a first request, open [Film Flow](../README.md) to see how to name your footage and restrictions. Follow [Prepare your first film](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/getting-started.md) before sending `/film-flow` in chat. See [Approvals and revisions](production.md) for the three decisions and [Sessions and handoffs](orchestration.md) for Orca assignments.

<a id="find-your-next-decision"></a>

## Quick lookup

| Question | Next step |
|---|---|
| Borrow elements from either Pilot | [Compare and combine](directing.md) |
| Connect the [teaser](directing.md#opening) to the story or show a change of place | [Moving titles, subtitles and arrivals](directing.md#kinetic-type), [scenery, diary lines and reactions](directing.md#diary) |
| Check the edit and rendered file before delivery | [Story and sound checks](production.md#story-checks) |
| Distinguish feedback from approval | [Three decisions](production.md) |
| Find responsibilities and development rules | [Architecture](architecture.md) · [Repository rules](../AGENTS.md) |
| Revise full preview `r01` into `r02` | [Approvals and revisions](production.md) |
| Resume a `1.5` or earlier Run | [Resume or restart](recovery.md) |
| Check `observe --source` arguments for `S001` `[10000, 14000)` at `12 fps` | [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.5.5/workshop/README.md) |

## Find your topic

### User Guide

**Make a film**

[Prepare your first film](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/getting-started.md) → [From brief to Master](workflow.md) → [Choosing a Pilot](directing.md) → [Approvals and revisions](production.md) → [Delivery and acceptance](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/delivery.md)

- **[Choosing a Pilot](directing.md)** — Compare the anonymous pair and combine selected elements.
- **[Approvals and revisions](production.md)** — Check which approval changes when you revise a cut or retry an export.

### Concepts

**Follow the handoff**

[What Film Flow directs](architecture.md) → [Working with Film Me](film-me.md) → [Inside Workshop](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/architecture.md) → [Files across the nine stages](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/workflow.md)

- **[What Film Flow directs](architecture.md)** — What comes in the Skill package and which tools must the film project supply?
- **[Working with Film Me](film-me.md)** — Follow an assignment from the Director’s edit to a rendered preview.
- **[From brief to Master](workflow.md)** — Find who owns each of the nine stages and where you make three decisions.

### Technical Reference

**Trace an observation**

[Roles, models and effort](models.md) → [What the crew saw and heard](observation.md) → [Inputs each session can open](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/models.md) → [Reading observations](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/observation.md) → [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.5.5/workshop/README.md)

- **[Roles, models and effort](models.md)** — Look up the agent, model and effort for each of eight roles.
- **[What the crew saw and heard](observation.md)** — Tell what a frame, transcript or audio level can establish about a scene.
- **[Sessions and handoffs](orchestration.md)** — Send one request, wait for the result and reconnect without duplicating work.
- **[Operating skills](skills.md)** — See when the Coordinator reads each of the three operating skills.

### Operations

**Recover a project**

[Resume or restart](recovery.md) → [Versions and installations](setup.md) → [Reconnect a session](orchestration.md)

- **[Set up Film Flow](setup.md)** — Match the installed Skill, Coordinator and Workshop before opening footage.
- **[Resume or restart](recovery.md)** — Distinguish a pending request, a resumed film and a remake with a new ID.
