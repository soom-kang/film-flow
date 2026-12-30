# Film Flow

**English** · [한국어](README.ko.md) · [Explore the guides](docs/README.md) · v1.5.7 · [Changelog](CHANGELOG.md) · [v1.5.7 release notes](docs/updates-v1.5.7.md)

<a id="one-film-one-director"></a>

**Film Flow directs travel and everyday vlogs in Orca.** Compare two anonymous edits of the same event. Choose one for its pacing and borrow the other's captions or sound effects. The Director behind your chosen cut finishes the whole film.

**Film Flow 1.5.7** uses workflow v8 with Film Me 1.5.7, Workshop contract 1.5 and engine 7. [Resume existing films](docs/recovery.md) with their original versions.

Compare how both Pilots time [expressive words, zooms and graphics](docs/directing.md#story-scope) to reactions. Select the flow and individual treatments separately. [Download Film Flow v1.5.7](https://github.com/soom-kang/film-flow/releases/tag/v1.5.7)

Film Flow supplies the directing rules. [Film Me](https://github.com/soom-kang/film-me/blob/v1.5.7/README.md) supplies the local Workshop that opens your footage and renders the film. Another project can provide a compatible Workshop.

**[Editing with palette 3](docs/film-me.md#story-scope)**

For Pilots alone, listen to the shared event first. For a full request, hear all permitted source sound before editing. When expanding the scope, cover the remaining intervals first. Hold editing without permission or if the Coordinator cannot verify actual audio returns. The Director reconstructs the event order and pins verified public names and addresses at major stops.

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

Both Directors edit one event using caption emphasis, kinetic type, [local sound effects](docs/directing.md), zoom and connected cuts. An animated arrival heading clears before the location pin and name hold still. Preserve dialogue and ambience with no added music. “Location sound only” also disables SFX.

The full film opens with a [teaser of about 20–30 seconds](docs/directing.md#opening), then a separate shot where the [main title rises and a subtitle follows when it adds context](docs/directing.md#kinetic-type). Save the reason for the laugh for the main story. Keep the expression and pause after a line. Use [first-person diary lines](docs/directing.md#diary) over travel and scenery to carry the story forward. Let the story set its length. [Check the actual file](docs/production.md#story-checks) for missed reactions and time to take in the view.

A question about the workflow does not start a Run. For a new film, the Coordinator opens only the named footage and tells you once that selected scenes and sound may reach model providers. Include any restrictions in your first message.

## Three decisions in chat

1. **Choose a direction.** Compare A and B using matched timestamps. If needed, see an 8–12 second mix first.
2. **Approve the screening bundle.** Request changes on the first full `balanced` cut. Approve the `conform` 720p film together with the required 1080p excerpts.
3. **Accept the final file.** The latest delivered 1080p Master completes the film when you accept it.

If either Director or required material is unavailable, the Coordinator explains the gap. Publication, model changes and extra charges each require prior permission.

<a id="inside-the-guide"></a>

The [production budget](docs/workflow.md) runs from the original request to Master delivery, including approvals and recovery. Plan for at most two hours for a ten-minute film and aim for four hours with a five-hour ceiling for a one-hour film. Savings for this release remain unmeasured.

On [revisits](docs/observation.md), the same Director focuses on changed dialogue and shots. Group related mask proposals for inspection. Ask the user before excluding any unreadable sound tails. [Survey recovery](docs/recovery.md) distinguishes source replacements from temporary read failures. Preserve dialogue and reactions, inspect every proposed manual mask frame and check the actual output.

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

[Prepare your first film](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/getting-started.md) · [Inside Workshop](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/architecture.md) · [The 27 project skills](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/skills.md) · [Engines and dependencies](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/engines.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.5.7/workshop/README.md) · [Earlier contracts](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/legacy.md)
