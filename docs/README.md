# Film Flow guides

**English** · [한국어](README.ko.md) · [Film Flow](../README.md) · v1.4.1

Start with the decision you need to make. Film Flow covers chat approvals, role assignments and recovery. For a command or a file format, follow the links to Film Me.

![Start with preparation, responsibilities, model assignments or recovery.](figures/guide.svg)

[Full size](figures/guide.svg) · [HTML source](figures/guide.html)

<a id="which-guide-answers-which-question"></a>

## Where to start

For a first request, open [Film Flow](../README.md) to see how to name your footage and restrictions. Follow [Prepare your first film](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) before sending `/film-flow` in chat. See [Approvals and revisions](production.md) for the three decisions and [Sessions and handoffs](orchestration.md) for Orca assignments.

<a id="find-your-next-decision"></a>

## Quick lookup

| Question | Next step |
|---|---|
| Revise full preview `r01` into `r02` | [Approvals and revisions](production.md) |
| Resume `1.4` or resume-only `1.0`–`1.3` Runs | [Resume or restart](recovery.md) |
| Check `observe --source` arguments for `S001` `[10000, 14000)` at `12 fps` | [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.md) |

## Find your topic

### User Guide

**Make a film**

[Prepare your first film](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) → [From brief to Master](workflow.md) → [Choosing a Pilot](directing.md) → [Approvals and revisions](production.md) → [Delivery and acceptance](https://github.com/soom-kang/film-me/blob/main/docs/delivery.md)

- **[Choosing a Pilot](directing.md)** — See why you get one Pilot or two and how an anonymous comparison works.
- **[Approvals and revisions](production.md)** — Check which approval changes when you revise a cut or retry an export.

### Concepts

**Follow the handoff**

[What Film Flow directs](architecture.md) → [Working with Film Me](film-me.md) → [Inside Workshop](https://github.com/soom-kang/film-me/blob/main/docs/architecture.md) → [Files across the nine stages](https://github.com/soom-kang/film-me/blob/main/docs/workflow.md)

- **[What Film Flow directs](architecture.md)** — What comes in the Skill package and which tools must the film project supply?
- **[Working with Film Me](film-me.md)** — Follow an assignment from the Director’s edit to a rendered preview.
- **[From brief to Master](workflow.md)** — Find who owns each of the nine stages and where you make three decisions.

### Technical Reference

**Trace an observation**

[Roles, models and effort](models.md) → [What the crew saw and heard](observation.md) → [Inputs each session can open](https://github.com/soom-kang/film-me/blob/main/docs/models.md) → [Reading observations](https://github.com/soom-kang/film-me/blob/main/docs/observation.md) → [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.md)

- **[Roles, models and effort](models.md)** — Look up the agent, model and effort for each of eight roles.
- **[What the crew saw and heard](observation.md)** — Tell what a frame, transcript or audio level can establish about a scene.
- **[Sessions and handoffs](orchestration.md)** — Send one request, wait for the result and reconnect without duplicating work.
- **[Operating skills](skills.md)** — See when the Coordinator reads each of the three operating skills.

### Operations

**Recover a project**

[Resume or restart](recovery.md) → [Workspace and records](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md) → Contract `1.4` (Skills `1.4.0` and `1.4.1`) → [Recovering a local job](https://github.com/soom-kang/film-me/blob/main/docs/recovery.md) · Contracts `1.0–1.3` → [Earlier contracts](https://github.com/soom-kang/film-me/blob/main/docs/legacy.md)

- **[Set up Film Flow](setup.md)** — Match the installed Skill, Coordinator and Workshop before opening footage.
- **[Resume or restart](recovery.md)** — Distinguish a pending request, a resumed film and a remake with a new ID.
