# Installing Film Flow and starting a film

**English** · [한국어](setup.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Before opening footage, verify Skill `1.4.1`, the Coordinator session and Workshop support for workflow `v7`, contract `1.4` and engine `6`. An open request for this film also blocks a new Run. If a check fails, the Coordinator keeps the brief and stops.

[Download or build](#download-or-build) · [Install scope and layout](#install-scope-and-layout) · [Start checks and stop rules](#start-checks-and-stop-rules) · [First request and next step](#first-request-and-next-step)

![This branch shows the checks that start a new v7 Run and the mismatches where the Coordinator keeps brief.md and stops.](figures/setup.svg)

[Full size](figures/setup.svg) · [HTML source](figures/setup.html)

<a id="older-runs"></a>

## Download or build

Film Flow supplies directing rules, and the video project supplies Workshop tools. New films take no `mode`.

| Version | Scope | Film Me | Contract | Engine | Downloads |
|---|---|---|---|---|---|
| [`v1.4.1`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) | New films (`v7`) | `v1.4.1` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.skill) |
| [`v1.4.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.0) | Resume only | `v1.4.0` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.skill) |
| [`v1.3.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) | Resume only | `v1.3.0` | `1.3` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) |
| [`v1.2.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) | Resume only | `v1.2.0` | `1.2` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| [`v1.1.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) | Resume only | `v1.1.0` | `1.1` | `4` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

Earlier `v3`–`v6` Runs are resume only in their original environment and version.

### Build from source

With Git and Python 3, `python3 scripts/package.py` at the repository root packages committed `HEAD` only, skips uncommitted changes, reads the version from `skills/film-flow/SKILL.md`, and prints `dist/` paths for identical `.zip` and `.skill` archives. Check out matching tags for resume-only builds.

<a id="extract"></a>

## Install scope and layout

Choose a target without an existing `film-flow` folder so earlier Runs keep their copies. Adjust sample paths for a Codex project.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

Unpacking creates this layout.

```text
film-flow/
  LICENSE
  SKILL.md
  agents/openai.yaml
  references/
    capabilities.md
    directing.md
    handoff.md
    stages.md
```

For global Codex scope, unpack into `~/.agents/skills/` (`~/.agents/skills/film-flow/SKILL.md`). For Claude Code projects, use `.claude/skills` in both commands. Global or personal copies can override project copies, so confirm Orca loads `1.4.1`.

<a id="before-the-first-film"></a>
<a id="isolation-for-film-me"></a>
<a id="personal-on-a-trusted-device"></a>

## Start checks and stop rules

- Orca and active global instructions name `codex`, `gpt-6.3-astra`, and `xhigh` (`gpt-6.2-astra` blocks `v7`). If model or effort is blank under contract `1.4`, the Coordinator runs `python -m workshop session` at the project root on the `start` host without sending users to a terminal.
- Project `workshop/README.md` covers required actions for workflow `v7`, contract `1.4`, and engine `6`.
- Stop for a waiting, running or `unknown` request for that film. A previous Run can remain on disk. Once its requests have completed or been cancelled, a remake uses `--restart` with a new ID. To continue the original film, keep its Run. Different films may share one folder.
- Session isolation is not required, because new Runs cannot enforce it.

On failure, the Coordinator keeps `brief.md`, names the missing requirement or version, leaves global instructions and installed copies intact, and stops without starting an older contract or `mode`.

<a id="start-a-film"></a>

## First request and next step

Operator setup stays outside chat. Questions and design talk start no Run. In chat, the user sends `/film-flow` or `$film-flow` with named footage and film goals. The Coordinator asks only about blockers like unclear footage, and never requests a `mode`, consent form, file list, session number, or face clearance.

For example, a user invokes `/film-flow` with a footage folder for a vlog keeping location sound and a delayed laugh after a question. If `workshop/README.md` covers only contract `1.3`, the Coordinator keeps `brief.md`, names Film Me `v1.4.1`, and stops for operator repair. When every check passes, the Coordinator creates the Run, opens the footage, tells the user once that edit scenes and sound may reach production model providers, applies user limits before observation or assignment, and proceeds unless the user asked to approve first.

## Keep reading

[Prepare your first film](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) · [Working with Film Me](film-me.md) · [Resume or restart](recovery.md)

[Film Flow v1.4.1](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1)
