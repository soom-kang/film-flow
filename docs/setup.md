# Installing Film Flow and starting a film

**v1.10.0 · new Runs only.** Use the paired source trees, workflow v8, engine 7 and palette 4. From Film Me run `.venv/bin/python -m workshop session --inherit` in the actual Orca Codex main chat before creation. Require supported=true, the same workspace and matching entry rules. Inherit the verified model and effort within host policy. Keep the original owner and versions for existing Runs. Use the 1.10 source rules and stage-specific masking.

**English** · [한국어](setup.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.10.0

Film Me’s `.agents/skills/film-flow` links to the adjacent `../film-flow/skills/film-flow` source. Keep both repositories in the same parent directory. Require project Skill 1.10.0. Do not substitute the global 1.5.7 copy.

[Download or build](#download-or-build) · [Install scope and layout](#install-scope-and-layout) · [Start checks and stop rules](#start-checks-and-stop-rules) · [First request and next step](#first-request-and-next-step)

<a id="older-runs"></a>

## Download or build

Film Flow supplies directing rules, and the video project supplies Workshop tools. New films take no `mode`.

| Version | Scope | Film Me | Contract | Engine | Downloads |
|---|---|---|---|---|---|
| `1.10.0` | New films (`v8`) | `1.10.0` | `1.10` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.10.0/film-flow.zip) · [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.10.0/film-flow.skill) |
| [`v1.9.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.9.0) | Resume only (`v8`) | `v1.9.0` | `1.9` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.9.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.9.0/film-flow.skill) |
| [`v1.8.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.8.0) | Resume only (`v8`) | `v1.8.0` | `1.8` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.8.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.8.0/film-flow.skill) |
| [`v1.7.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.7.0) | Resume only (`v8`) | `v1.7.0` | `1.7` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.7.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.7.0/film-flow.skill) |
| [`v1.6.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.6.0) | Resume only (`v8`) | `v1.6.0` | `1.6` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.6.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.6.0/film-flow.skill) |
| [`v1.5.7`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.7) | Resume only (`v8`) | `v1.5.7` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.7/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.7/film-flow.skill) |
| [`v1.5.6`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.6) | Resume only (`v8`) | `v1.5.6` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.6/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.6/film-flow.skill) |
| [`v1.5.5`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.5) | Resume only (`v8`) | `v1.5.5` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.5/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.5/film-flow.skill) |
| [`v1.5.4`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.4) | Resume only (`v8`) | `v1.5.4` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.4/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.4/film-flow.skill) |
| [`v1.5.3`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.3) | Resume only (`v8`) | `v1.5.3` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.3/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.3/film-flow.skill) |
| [`v1.5.2`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.2) | Resume only (`v8`) | `v1.5.2` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.2/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.2/film-flow.skill) |
| [`v1.5.1`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.1) | Resume only (`v8`) | `v1.5.1` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.1/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.1/film-flow.skill) |
| [`v1.5.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.0) | Resume only (`v8`) | `v1.5.0` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.0/film-flow.skill) |
| [`v1.4.1`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) | Resume only (`v7`) | `v1.4.1` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.skill) |
| [`v1.4.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.0) | Resume only | `v1.4.0` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.skill) |
| [`v1.3.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) | Resume only | `v1.3.0` | `1.3` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) |
| [`v1.2.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) | Resume only | `v1.2.0` | `1.2` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| [`v1.1.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) | Resume only | `v1.1.0` | `1.1` | `4` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

Earlier `v3`–`v6` Runs are resume only in their original environment and version.

### Build from source

After committing, run `python3 scripts/package.py` at repository root. It packages the seven files from committed `HEAD` into identical `.zip` and `.skill` archives, excluding working edits. Compare all seven files below across the source, archive and actual installation.

<a id="extract"></a>

## Install scope and layout

Keep Film Me’s project link intact. Use the archive instructions below only for a separate installation.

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

For a global installation, back up the existing `~/.agents/skills/film-flow/` outside the skills directory and unpack the same archive into `~/.agents/skills/`. Check which copy Orca loads. Align the Film Flow entry in Codex and Claude with v8 for new films. Leave unrelated Skills unchanged.

<a id="before-the-first-film"></a>
<a id="isolation-for-film-me"></a>
<a id="personal-on-a-trusted-device"></a>

## Start checks and stop rules

- Inherit the actual main chat model and effort. Keep the `gpt-6.3-astra xhigh` restriction wherever entry policy requires it.
- Require matching v8 Workshop instructions and implementation, both Directors, permitted footage and required effects. A waiting, running or `unknown` request for this film blocks a new Run.
- Require actual audio receipts for verified requests. For local selective sources, use shared samples and keep uncertain exchanges intact without interpretation or request playback. Preserve full listening requests.
- Sessions cannot guarantee enforced isolation. If required or if any check fails, preserve the Brief and stop. Never fall back to an earlier contract.

## Compatibility and recovery

Keep each existing film on its original installation and workspace. Record both revisions and distinguish reading a contract from actually resuming the film. If the Skill, project or Orca entry instructions disagree, pause new starts and restore matching versions. Installing the Skill does not establish tracking quality or production performance on real footage.

<a id="start-a-film"></a>

## First request and next step

Once footage is designated, `/film-flow` or `$film-flow` alone applies the [new-film direction](directing.md#opening). Ask only for the folder if unclear. New Film Me films use the installed local sound shortlist by default. Add only changes such as “location sound only”. Questions and examples start nothing. The Coordinator warns once that editing scenes and sound may reach model providers, applies restrictions before observation or assignment and uses `start --workflow v8 --run ID PATH...` only for new work.

## Keep reading

[Prepare your first film](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/getting-started.md) · [Working with Film Me](film-me.md) · [Resume or restart](recovery.md)

For existing films · [Download Film Flow v1.5.6](https://github.com/soom-kang/film-flow/releases/tag/v1.5.6) · [Film Me v1.5.6 source](https://github.com/soom-kang/film-me/releases/tag/v1.5.6)

## Contract 1.10

Orca identity checks are separate from audio. Local review requires no verified audio route. Verified audio is unavailable. Use matching 1.10.0 source trees for new films. [Integration](../skills/film-flow/SKILL.md)
