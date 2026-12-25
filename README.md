![Film Flow — A ferry leaves a curving wake near a lighthouse at dawn](docs/assets/film-flow.png)

# Film Flow

**English** · [한국어](README.ko.md) · [Guide](docs/README.md)

**Film Flow is an Orca Skill for directing travel and everyday vlogs.** [Film Me](https://github.com/soom-kang/film-me) is the macOS harness that opens the footage and renders the Director’s edit. Name a folder and the film you want. You choose a direction, watch the full edit and accept the finished file, all in chat.

[v1.4.1](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) · Workflow v7 · [Setup](docs/setup.md) · [Downloads](docs/setup.md#download-or-build) · [Changelog](CHANGELOG.md)

## One film, one Director

Imagine a friend asking “Why did we come here?” on a quiet pier. They walk out of frame. A second later, someone laughs. Do you cut to the listener or let the laugh come from an empty frame?

The **Director** makes that choice and carries it through the edit in one session. A separate **Coordinator** manages the Run, the Orca workspace for one film. The Coordinator assigns the work, keeps the records and brings the decisions back to you. Film Me’s local **Workshop** turns the Director’s instructions into pictures and sound.

[Follow the harbor film](docs/workflow.md) · [How the two projects connect](docs/film-me.md) · [Who uses which model](docs/models.md)

## A first request

Install Film Flow v1.4.1 globally or in the project, and open Film Me v1.4.1 in Orca. Then ask for the film, with your real folder path in place of “my travel folder”.

```text
$film-flow Make the first episode from my travel folder.
Blur only my face and keep the location sound.
```

In Claude Code the explicit invocation is `/film-flow`. Only the designated Codex Coordinator can start a new Run. You can discuss ideas without starting one or opening footage.

| When you watch | What you decide |
|---|---|
| **1 · Pilot** | Pick a direction from two anonymous cuts of one event, or name a Director up front and review one cut. |
| **2 · Full preview** | Watch the entire film. Ask for changes or approve that revision. Audience notes are there if you want them. |
| **3 · Master** | Accept the finished file. Publishing it stays a separate decision. |

To come back later, say which of these you want.

| Say | What happens |
|---|---|
| “Continue this film” | It resumes where it stopped, under the version it started with. |
| “Make it again from the same footage” | A new film starts from the footage and your direction notes. Earlier approvals and work stay with the old one. |

## What happens to your footage

- **Originals are read-only.** Film Me opens only the paths you name and writes every result to a new file.
- **Scenes and sound may reach the model providers.** The crew sends the parts the edit needs, never a whole folder at once. You are told once at the start. Rule out a folder, scene, model or any outside transfer in your request and the crew leaves it out.
- **People appear as they were filmed.** A blur is added only where you ask. It hides the face in the finished film, not from the models working on the footage.
- **Some things always wait for you.** Extra cost, publishing, delivery outside the production and a change of model need your explicit request.

New films do not enforce isolation between sessions. If you need that guarantee, do not start one here.

## Versions

Use Film Flow and Film Me v1.4.1 together, with Workshop contract `1.4` and engine `6`. Films started on contracts `1.0` to `1.3` [resume under their original rules](docs/setup.md#older-runs). Another project can supply its own [Workshop](docs/film-me.md#actions-a-workshop-must-explain). Playback and returning to the same Director in Orca remain unconfirmed.

## Inside the guide

- [Architecture](docs/architecture.md) and [Orchestration](docs/orchestration.md) explain roles and resuming a Run.
- [Directing](docs/directing.md) shows how to cut the conversation. [Production](docs/production.md) explains how to ask for a revision.
- [Graphics](docs/film-me.md#graphics-and-scene-effects) follows a small lighthouse from a drawing to a single shot. A named or selected Director can use project tools. Candidates in a comparison work without them.

## Manual review policy

The project prohibits tests, evals, probes, preflight and QA scripts, including one-off commands, CI and code that judges its own output. This applies to Film Me too, even when another Skill requests TDD. People assess the picture and sound by watching and listening, so brief faults can escape notice. Tool errors are reported and pause the affected work.

[Skill and operating rules](skills/film-flow/SKILL.md) · [MIT license](LICENSE)
