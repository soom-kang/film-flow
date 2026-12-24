# Setup

English | [한국어](setup.ko.md) | [Documentation](README.md)

You can discuss a Brief now. A new v7 Run must wait until every item below is ready.

## Before a Run

- **Orca.** Use the local environment with the `orca-cli` and `orchestration` Skills installed.
- **Owner.** Use a Coordinator session on `gpt-6.3-astra` at `xhigh`. Active global instructions must name the same owner. Instructions that still name `gpt-6.2-astra` block the Run, and Film Flow does not edit them.
- **Models.** Have access to the [models](models.md) needed on your selected route. Scout, Close look and Technical recovery are conditional, so their models are required only when the route uses them.
- **Workshop.** Provide `workshop/README.md` and working tools for the [required actions](film-me.md#actions-a-workshop-must-explain). None is supplied here. If its guide declares a protected contract, as [film-me](film-me.md#what-the-protected-contract-adds) does, the Skill and Workshop versions it names must both be installed.
- **Permission.** Settle media, models, folders, deliverables and limits. If you restrict folders, the environment must enforce that access boundary before any media opens, as it must for blind roles.
- **Protected project.** The environment must enforce a boundary for every role, including the Coordinator session you start. No model session may be able to open `input/`, `cache/`, `private/`, original paths or a file you have not allowed for it, even though those folders sit inside the video project. Workshop actions must run outside the model session, take IDs and return no original paths or private records. You look at originals only in the Workshop's local review. This separation must also hold during review and handoffs. If it cannot be enforced, do not start the Run.
- **Confirmation by hand.** For a protected project, you and the operator read the actual file access and network settings of every role. Only the approved model connection may leave the device. Also confirm that Orca can return to the same Director session inside that boundary. Written instructions, your own consent and `--worktree current` do not count. Do not use a script or a trial Run to find out. No packet-only option has been confirmed in the installed Orca guide, so this item may keep a protected Run from starting.
- **Graphics, only when the project offers them.** Code written by a Director needs a separate local renderer without access to footage, private records or the network. Any engine, font or template must already be on your machine with a license that covers your use. Film Flow installs and downloads none of them. If an optional tool is missing, the film can go on without it.

## Download or build

| Version | Works with film-me | How to get it |
|---|---|---|
| v1.2.0 | v1.2.0, contract 1.2, engine 5 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) from the [v1.2.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) |
| v1.1.0 | v1.1.0, contract 1.1, engine 4 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) or the identical [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) from the [v1.1.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) |

With a downloaded archive, skip to [Extract](#extract).

### Build from source

You need Git and Python 3. The script packages committed `HEAD` and excludes uncommitted edits. Run it from the repository root at the commit you want. The archive carries the version written in `skills/film-flow/SKILL.md` at that commit, so v1.2.0 needs a commit that contains it. Tag `v1.1.0` builds v1.1.0.

```bash
python3 scripts/package.py
```

It prints the paths of a ZIP and an identical `.skill` file in a new folder under `dist/`.

## Extract

Choose a video project with no existing `film-flow` Skill folder. Replace both example paths.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

This location is for Codex. For Claude Code, use `.claude/skills` in both commands.

Invoke `$film-flow` in Codex or `/film-flow` in Claude Code. Only the Codex Coordinator specified above may start a new Run, even if you invoke the Skill through Claude Code. Look at the version in the loaded `SKILL.md`. It should be the one you installed. film-me v1.2.0 needs `1.2.0`, and film-me v1.1.0 needs `1.1.0`. A personal or global copy may take priority. If a different version loads, hold the Run.

For the hypothetical Hawaii film, footage would go in `input/hawaii` inside that video project, never in this repository.

## Older Runs

v7 cannot run or convert v3 to v6 Runs. Continue them in their original environment with their original version. Keep existing installations that those Runs may use.

A v7 Run that began on 1.0.0 or 1.1.0 also stays on that version with its original Workshop, owner and approvals. Keep that copy until the film is finished. Installing 1.2.0 does not add a protected contract or graphics to an earlier Run, and editing the version in its record does not move it.
