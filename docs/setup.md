# Setup

English | [한국어](setup.ko.md) | [Documentation](README.md)

You can discuss a Brief now. A new v7 Run must wait until every item below is ready.

## Before a Run

- **Orca.** Use the local environment with the `orca-cli` and `orchestration` Skills installed.
- **Owner.** Use a Coordinator session on `gpt-6.3-astra` at `xhigh`. Active global instructions must name the same owner. Instructions that still name `gpt-6.2-astra` block the Run, and Film Flow does not edit them.
- **Models.** Have access to the [models](models.md) needed on your selected route. Scout, Close look and Technical recovery are conditional, so their models are required only when the route uses them.
- **Workshop.** Provide `workshop/README.md` and working tools for the [required actions](film-me.md#actions-a-workshop-must-explain). None is supplied here.
- **Permission.** Settle media, models, folders, deliverables and limits. If you restrict folders, the environment must enforce that access boundary before any media opens, as it must for blind roles.

## Download or build

Download [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.0.0/film-flow.zip) and skip to [Extract](#extract). The [release](https://github.com/soom-kang/film-flow/releases/tag/v1.0.0) also provides the same archive as a `.skill` file.

### Build from source

You need Git and Python 3. The script packages committed `HEAD` and excludes uncommitted edits. Use it only after the v7 commit is `HEAD`. Run it from the repository root.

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

Invoke `$film-flow` in Codex or `/film-flow` in Claude Code. Only the Codex Coordinator specified above may start a new Run, even if you invoke the Skill through Claude Code. Look for `1.0.0` in the loaded `SKILL.md`. A personal or global copy may take priority. If an older version loads, hold the Run.

For the hypothetical Hawaii film, footage would go in `input/hawaii` inside that video project, never in this repository.

## Older Runs

v7 cannot run or convert v3 to v6 Runs. Continue them in their original environment with their original version. Keep existing installations that those Runs may use.
