# Film Flow

**English** · [한국어](README.ko.md) · [Explore the guides](docs/README.md) · [v1.4.1](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) · [Changelog](CHANGELOG.md)

<a id="one-film-one-director"></a>

**Film Flow directs travel and everyday vlogs in Orca.** Tell it which folder to use and what you want the film to feel like. One Director carries the story through the edit. You choose a Pilot, approve a full preview and accept the finished file in chat.

Film Flow supplies the directing rules. [Film Me](https://github.com/soom-kang/film-me/blob/main/README.md) supplies the local Workshop that opens your footage and renders the film. Another project can provide a compatible Workshop.

<a id="install"></a>
<a id="a-first-request"></a>
<a id="what-happens-to-your-footage"></a>
<a id="versions"></a>
<a id="manual-review-policy"></a>

## First request in chat

For a new installation, follow [Set up Film Flow](docs/setup.md#download-or-build) and [Prepare Film Me](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md).

Name the folder path and limits in chat. Terminal commands, Orca setup, and Workshop checks belong to the operator and Coordinator.

```text
$film-flow Make a calm, short travel vlog from input/example/ with location sound.
```

![Film Flow directs, Orca connects sessions and Workshop renders the film.](docs/figures/overview.svg)

[Full size](docs/figures/overview.svg) · [HTML source](docs/figures/overview.html)

A question about the workflow does not start a Run. For a new film, the Coordinator opens only the named footage and tells you once that selected scenes and sound may reach model providers. Include any restrictions in your first message.

## Three decisions in chat

1. **Pilot** sets the Director and creative direction.
2. **Full preview** approves that exact revision for export.
3. **Final file** accepts delivery and ends the run.

If the Coordinator cannot confirm the required session, Workshop version or Director, it keeps the brief and tells you what is missing. Publishing requires a separate request.

<a id="inside-the-guide"></a>

## Find your guide

### User Guide

[Choosing a Pilot](docs/directing.md) · [Approvals and revisions](docs/production.md)

### Concepts

[What Film Flow directs](docs/architecture.md) · [Working with Film Me](docs/film-me.md) · [From brief to Master](docs/workflow.md)

### Technical Reference

[Roles, models and effort](docs/models.md) · [What the crew saw and heard](docs/observation.md) · [Sessions and handoffs](docs/orchestration.md) · [Operating skills](docs/skills.md)

### Operations

[Set up Film Flow](docs/setup.md) · [Resume or restart](docs/recovery.md)

## Film Me

[Prepare your first film](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) · [Inside Workshop](https://github.com/soom-kang/film-me/blob/main/docs/architecture.md) · [The 27 project skills](https://github.com/soom-kang/film-me/blob/main/docs/skills.md) · [Engines and dependencies](https://github.com/soom-kang/film-me/blob/main/docs/engines.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.md) · [Earlier contracts](https://github.com/soom-kang/film-me/blob/main/docs/legacy.md)
