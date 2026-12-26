# Film Flow

**English** · [한국어](README.ko.md) · [Explore the guides](docs/README.md) · v1.5.1 · [Changelog](CHANGELOG.md)

<a id="one-film-one-director"></a>

**Film Flow directs travel and everyday vlogs in Orca.** Compare two anonymous edits of the same event. Choose one for its pacing and borrow the other's captions or sound effects. The Director behind your chosen cut finishes the whole film.

**Film Flow 1.5.1** uses workflow v8 with Film Me 1.5.1, Workshop contract 1.5 and engine 7. [Resume existing films](docs/recovery.md) with their original versions.

Film Flow supplies the directing rules. [Film Me](https://github.com/soom-kang/film-me/blob/main/README.md) supplies the local Workshop that opens your footage and renders the film. Another project can provide a compatible Workshop.

<a id="install"></a>
<a id="a-first-request"></a>
<a id="what-happens-to-your-footage"></a>
<a id="versions"></a>
<a id="manual-review-policy"></a>

## First request in chat

Follow [setup](docs/setup.md#download-or-build) and the matching Film Me `workshop/README.md`.

Once the footage is designated, start with the single line below. Otherwise add the folder, as in `$film-flow input/example/`. Include any changes or restrictions for this film.

```text
$film-flow
```

Both Directors edit one event using caption emphasis, kinetic type, [local sound effects](docs/directing.md), zoom, connected cuts and location pins. Preserve dialogue and ambience with no added music. “Location sound only” also disables SFX. The full film opens with highlights from across the story and an episode title. Let the story set its length.

A question about the workflow does not start a Run. For a new film, the Coordinator opens only the named footage and tells you once that selected scenes and sound may reach model providers. Include any restrictions in your first message.

## Three decisions in chat

1. **Choose a direction.** Compare A and B using matched timestamps. If needed, see an 8–12 second mix first.
2. **Approve the screening bundle.** Request changes on the first full `balanced` cut. Approve the `conform` 720p film together with the required 1080p excerpts.
3. **Accept the final file.** The latest delivered 1080p Master completes the film when you accept it.

If either Director or required material is unavailable, the Coordinator explains the gap. Publication, model changes and extra charges each require prior permission.

<a id="inside-the-guide"></a>

The targets are about 15 minutes for both Pilots and 60 minutes for the first full cut, including waits. Actual times are still unknown. If needed, reduce preview resolution and display rate while preserving dialogue and reactions.

## Working policy

Never create or restore validation or test code. The [same rules](AGENTS.md) apply to one-off commands, automated scoring, CI and delegated work. Judge pacing and sound only from what was actually seen and heard. Preserve source and permission safeguards and report production errors with their time ranges.

## Find your guide

### User Guide

[Choosing a Pilot](docs/directing.md) · [Approvals and revisions](docs/production.md)

### Concepts

[Working with Film Me](docs/film-me.md) · [From brief to Master](docs/workflow.md)

### Technical Reference

[Roles, models and effort](skills/film-flow/SKILL.md#roles-and-models) · [What the crew saw and heard](docs/observation.md) · [Sessions and handoffs](skills/film-flow/references/handoff.md)

[Architecture](docs/architecture.md) · [Models](docs/models.md) · [Orchestration](docs/orchestration.md) · [Skills](docs/skills.md)

### Operations

[Set up Film Flow](docs/setup.md) · [Resume or restart](docs/recovery.md)

## Film Me

[Prepare your first film](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) · [Inside Workshop](https://github.com/soom-kang/film-me/blob/main/docs/architecture.md) · [The 27 project skills](https://github.com/soom-kang/film-me/blob/main/docs/skills.md) · [Engines and dependencies](https://github.com/soom-kang/film-me/blob/main/docs/engines.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.md) · [Earlier contracts](https://github.com/soom-kang/film-me/blob/main/docs/legacy.md)
