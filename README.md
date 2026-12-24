![Film Flow — A ferry leaves a curving wake near a lighthouse at dawn](docs/assets/film-flow.png)

# Film Flow

**English** · [한국어](README.ko.md) · [Guide](docs/README.md)

**Film Flow is an Orca Skill for directing travel and everyday vlogs.** [Film Me](https://github.com/soom-kang/film-me) is the macOS harness that protects the footage and renders the Director’s edit. You choose a direction, watch the full edit and accept the finished file.

[Film Flow v1.2.0](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) · Workflow v7 · [Setup](docs/setup.md) · [Download ZIP](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) · [Download .skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) · [Changelog](CHANGELOG.md)

## One film, one Director

Imagine a friend asking “Why did we come here?” on a quiet pier. They walk out of frame. A second later, someone laughs. Do you cut to the listener or let the laugh come from an empty frame?

The **Director** makes that choice and carries it through the edit in one session. A separate **Coordinator** manages the Run, the Orca workspace for one film. The Coordinator keeps the records and brings the decisions back to you. Film Me’s local **Workshop** turns the Director’s instructions into pictures and sound.

![Film Flow sends edit decisions to Film Me. You control which copies return to each Orca session and approve the film at three points.](docs/figures/architecture.svg)

[View full size](docs/figures/architecture.svg) · [HTML source](docs/figures/architecture.html)

[Follow the harbor film](docs/workflow.md) · [How the two projects connect](docs/film-me.md) · [Who uses which model](docs/models.md)

## A first request

A fictional example for Codex in Orca, with Film Me as the video project.

```text
$film-flow Make a ten-minute Korean vlog about our Hawaii trip for my family.
Keep the question on the pier and the laugh that follows. Let me compare two Pilots.
Keep bystanders unrecognizable. Ask before sending any picture or sound to a model.
No paid calls. The project label is Harbor.
```

In Claude Code the explicit invocation is `/film-flow`. Only the designated Codex Coordinator can start a new Run. You can discuss the Brief without starting one or opening footage.

| When you watch | What you decide |
|---|---|
| **1 · Pilot** | Pick a direction from two anonymous cuts of one event, or name a Director up front and review one cut. |
| **2 · Full preview** | Watch the entire film before reading the independent Audience’s notes. Request a change or approve that revision. |
| **3 · Master** | Watch and listen to the exact output file in full. Acceptance leaves publication a separate decision. |

## Before opening footage

The two downloads contain the same seven Skill files. Install a Workshop separately. Film Flow v1.2.0 works with Film Me v1.2.0 under Workshop contract `1.2` and engine `5`. Another project can supply its own [Workshop](docs/film-me.md#actions-a-workshop-must-explain).

> **Stay at the Brief unless you can confirm isolation.** Film Me requires enforced file and network limits for every model session, including the Coordinator. Whether the installed Orca environment can provide those limits and return to the same Director remains unconfirmed. See [Setup](docs/setup.md).

## Inside the guide

- [Architecture](docs/architecture.md) and [Orchestration](docs/orchestration.md) explain roles, access and resuming a Run.
- [Directing](docs/directing.md) shows how to cut the conversation. [Production](docs/production.md) explains how to ask for a revision.
- [Graphics in v1.2.0](docs/film-me.md#graphics-and-scene-effects) follows a small lighthouse from a drawing to a single shot. A named or selected Director can use project tools. Blind candidates work without them.

## Manual review policy

The project prohibits tests, evals, probes, preflight and QA scripts, including one-off commands, CI and code that judges its own output. This applies to Film Me too, even when another Skill requests TDD. People assess the picture and sound by watching and listening. Brief faults can escape notice. Report tool errors and pause affected work.

[Skill and operating rules](skills/film-flow/SKILL.md) · [MIT license](LICENSE)
