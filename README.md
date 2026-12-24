![Film Flow — A ferry leaves a curving wake near a lighthouse at dawn](docs/assets/film-flow.png)

# Film Flow

**English** · [한국어](README.ko.md) · [Guide](docs/README.md)

**Film Flow is an Orca Skill for directing travel and everyday vlogs.** [Film Me](https://github.com/soom-kang/film-me) is the macOS harness that protects the footage and renders the Director’s edit. You choose a direction, watch the full edit and accept the finished file.

[v1.3.0](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) · Workflow v7 · [Setup](docs/setup.md) · [Downloads](docs/setup.md#download-or-build) · [Changelog](CHANGELOG.md)

## One film, one Director

Imagine a friend asking “Why did we come here?” on a quiet pier. They walk out of frame. A second later, someone laughs. Do you cut to the listener or let the laugh come from an empty frame?

The **Director** makes that choice and carries it through the edit in one session. A separate **Coordinator** manages the Run, the Orca workspace for one film. The Coordinator keeps the records and brings the decisions back to you. Film Me’s local **Workshop** turns the Director’s instructions into pictures and sound.

![Film Flow sends edit decisions to Film Me. You control which copies return to each Orca session and approve the film at three points.](docs/figures/architecture.svg)

[View full size](docs/figures/architecture.svg) · [HTML source](docs/figures/architecture.html)

[Follow the harbor film](docs/workflow.md) · [How the two projects connect](docs/film-me.md) · [Who uses which model](docs/models.md)

## A first request

Install Film Flow v1.3.0 globally or in the project. Open Film Me v1.3.0 in Orca and confirm the loaded Skill version before starting a new Run.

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
| **2 · Full preview** | Watch the entire film before reading the Audience’s notes. Request a change or approve that revision. |
| **3 · Master** | Watch and listen to the exact output file in full. Acceptance leaves publication a separate decision. |

## Before opening footage

Use Film Flow and Film Me v1.3.0 together with Workshop contract `1.3` and engine `5`. Older Runs keep their original versions. Another project can supply its own [Workshop](docs/film-me.md#actions-a-workshop-must-explain).

- **Protected is the default.** Confirm enforced file and network isolation for every role, including the Coordinator. If uncertain, stay at the Brief.
- **Personal is optional for your own footage on a trusted device.** Shared sessions could reach originals and other roles’ work. Network destinations, blind comparison and independent viewing cannot be guaranteed. If you accept that risk, explicitly choose Personal before creating a new Run. You review the list of masked picture and sound ranges for each role and model in your terminal. Only approved copies may go to those sessions.

For example, “$film-flow Personal. Let two candidates cut the same masked event with location sound. Show me the scope before sharing.” This request alone authorizes no transfer. See [Setup](docs/setup.md) for consent, withdrawal and resuming. Playback and returning to the same Director in Orca remain unconfirmed.

## Inside the guide

- [Architecture](docs/architecture.md) and [Orchestration](docs/orchestration.md) explain roles, access and resuming a Run.
- [Directing](docs/directing.md) shows how to cut the conversation. [Production](docs/production.md) explains how to ask for a revision.
- [Graphics in v1.2.0](docs/film-me.md#graphics-and-scene-effects) follows a small lighthouse from a drawing to a single shot. A named or selected Director can use project tools. Blind candidates work without them.

## Manual review policy

The project prohibits tests, evals, probes, preflight and QA scripts, including one-off commands, CI and code that judges its own output. This applies to Film Me too, even when another Skill requests TDD. People assess the picture and sound by watching and listening. Brief faults can escape notice. Report tool errors and pause affected work.

[Skill and operating rules](skills/film-flow/SKILL.md) · [MIT license](LICENSE)
