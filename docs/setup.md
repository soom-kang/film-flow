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

## Download or build

Download [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) for v1.1.0 and skip to [Extract](#extract). The [v1.1.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) includes the identical archive as [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill).

### Build from source

You need Git and Python 3. The script packages committed `HEAD` and excludes uncommitted edits. To build this release, run it from the repository root at tag `v1.1.0`.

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

Invoke `$film-flow` in Codex or `/film-flow` in Claude Code. Only the Codex Coordinator specified above may start a new Run, even if you invoke the Skill through Claude Code. Look at the version in the loaded `SKILL.md`. It should be the one you installed, and film-me needs `1.1.0`. A personal or global copy may take priority. If a different version loads, hold the Run.

For the hypothetical Hawaii film, footage would go in `input/hawaii` inside that video project, never in this repository.

## Older Runs

v7 cannot run or convert v3 to v6 Runs. Continue them in their original environment with their original version. Keep existing installations that those Runs may use.

A v7 Run that began on 1.0.0 also stays on 1.0.0 with its original Workshop. Keep that copy until the film is finished. Installing 1.1.0 does not add a protected contract to an earlier Run.
