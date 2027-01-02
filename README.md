# Film Flow

**English** · [한국어](README.ko.md) · [Explore the guides](docs/README.md) · [Changelog](CHANGELOG.md) · [v1.10.0 release notes](docs/updates-v1.10.0.md) · [v1.10.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.10.0)

<a id="one-film-one-director"></a>

**Film Flow directs travel and everyday vlogs in Orca.** Compare two anonymous edits of the same event. Choose one for its pacing and borrow the other's captions or sound effects. The Director behind your chosen cut finishes the whole film.

**New films default to the Entertainment [direction preset](skills/film-flow/references/directing.md#direction-presets).** Directors combine five presets by scene and event. Lock a beach visit to Cinematic or prefer Cinematic while allowing event switches. On exit they resume the still-active context. Both Directors start bold. Override individual scenes or point to times in A/B to trim treatments. Balanced direction is independent of the `balanced` full preview.

## Starting a film with 1.10.0

Follow [setup](docs/setup.md) with sibling `film-flow` and `film-me` 1.10.0 directories. Film Me’s `.agents/skills/film-flow` links to the adjacent Skill. New films use workflow v8, Workshop contract 1.10, engine 7 and palette 4. [Resume older films](docs/recovery.md) with their original versions and sessions.

**Only Director identities are hidden by the comparison.** The husband’s face is masked from the start by default. If you ask to begin masking with the full film, his face remains visible in the two private 720p25 Pilots and the pre-choice mix. An A/B-only exception restores protection for the mix. Other roles keep their protection. We check masking on the full film, its excerpts and every later delivery through Master.

The first full film defaults to 540p25. We may choose 360p25 before composition if delay is likely and expressions and words remain clear. Receive one link as soon as required checks finish. We group [requested changes](docs/production.md) by scene in one revision. Brief caption contact with a chin alone triggers no rerender.

- **Direction** uses bold camera moves and kinetic words on reactions with breathing room for scenery. Trim scenes and add BGM to one 1080p25 `master.mp4`. Captions and effects are baked in.
- **Discovery** defaults to local selective sources. Share samples of one event and make both Pilots before surveying remaining files. Separate confirmed speech from comic commentary and labeled imagined thoughts. Use clean Korean memes. Receive a full revised preview with change times after feedback. Honor explicit `full` and `verified` requests.
- **Review** each file separately. Disclose files that have passed technical review but remain unheard. Watch and listen to the latest Master in full before accepting it.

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

The active Orca main chat must match the project. Include restrictions in your first request because permitted frames and transcripts may reach model providers. Local mode sends no source WAV or PCM.

## Three decisions in chat

1. **Choose a direction.** Compare A and B using matched timestamps. If needed, see an 8–12 second mix first.
2. **Approve the screening bundle.** Request changes on the first full `balanced` cut. Approve the `conform` 720p film together with the required 1080p excerpts.
3. **Accept the final file.** Confirm full viewing and listening for the latest delivered 1080p Master.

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

[Prepare your first film](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/getting-started.md) · [Inside Workshop](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/architecture.md) · [The 27 project skills](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/skills.md) · [Engines and dependencies](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/engines.md) · [Workshop CLI and edit.json](https://github.com/soom-kang/film-me/blob/v1.10.0/workshop/README.md) · [Earlier contracts](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/legacy.md)
