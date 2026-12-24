![Film Flow](docs/assets/film-flow-title-v7.png)

# Film Flow

English | [한국어](README.ko.md) | [Documentation](docs/README.md)

Film Flow is an Orca Skill for directing travel and everyday vlogs. One Director carries the story, edit and finish. You choose the direction, watch the full film and accept the final file.

> **[Film Flow v1.1.0](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) · Workflow v7** · [Download the Skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) · [Setup](docs/setup.md)
>
> A new Run requires a separate Workshop. Protected projects also require the environment to isolate every model session. Media access through Orca and the balance of quality, time and token use remain unconfirmed.

## How it fits together

![Film Flow architecture](docs/figures/architecture.svg)

## A hypothetical request

```text
$film-flow Make a 10-minute travel vlog from input/hawaii for my family.
Keep the harbor conversation and the laugh after it.
I have not chosen a Director. Models may use proxies with sound.
Do not make paid calls.
```

The Coordinator settles missing details before a Run starts. Here it would ask whether anyone in the footage needs protection.

## Your three approvals

1. **Pilot.** Choose the Director and direction. An open choice gives you two unnamed Pilots of the same event. A named Director makes one.
2. **Full preview.** Watch the whole film, then read the independent Audience's impressions. Approve that revision or ask for changes.
3. **Final file.** Watch and listen to the Master, then accept that exact file.

## What v1.1.0 adds

A project such as Film Me can ask for stricter media protection. Models then receive only the protected copies you allowed, and withdrawing that permission stops further use. The Master follows the preview you approved. Roles, models, the nine stages and the three approvals are unchanged, and other projects work as before.

## Read more

- [Architecture](docs/architecture.md), who is responsible for what
- [Workflow](docs/workflow.md), nine stages and their branches
- [Models](docs/models.md), roles, effort and session counts
- [Directing](docs/directing.md), story, sound and captions
- [Production](docs/production.md), Pilots, review and revisions
- [Orchestration](docs/orchestration.md), continuity, privacy and failure
- [film-me](docs/film-me.md), a separate Workshop project with protected media
- [Setup](docs/setup.md), requirements, packaging and migration

## Manual review policy

> This repository holds no tests, evals, probes, preflight or QA scripts. Feature code contains no function that judges its own results. Such code must not return under another name, in film-me, in one-off commands or in CI. This rule applies even when another Skill asks for TDD. People judge the quality of a film by watching and listening.

Without automatic checks, a brief visual fault or delivery error can be missed. Tool errors are reported and stop the affected work.

## License

[MIT](LICENSE)
