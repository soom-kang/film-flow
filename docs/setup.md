# Install Film Flow and prepare a project

**English** · [한국어](setup.ko.md) · [Guide](README.md) · [Home](../README.md)

Film Flow gives Orca a directing Skill. A video project supplies the Workshop. Install matching versions of both, open the video project in Orca and ask for a film. There is no mode to choose and no form to fill in.

## Download or build

| Version | Works with Film Me | How to get it |
|---|---|---|
| v1.4.1 | v1.4.1, contract 1.4, engine 6 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.skill) from the [v1.4.1 release](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) |
| v1.4.0, existing Runs only | v1.4.0, contract 1.4, engine 6 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.skill) from the [v1.4.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.4.0) |
| v1.3.0, existing Runs only | v1.3.0, contract 1.3, engine 5 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) from the [v1.3.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) |
| v1.2.0, existing Runs only | v1.2.0, contract 1.2, engine 5 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) from the [v1.2.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) |
| v1.1.0, existing Runs only | v1.1.0, contract 1.1, engine 4 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) or the identical [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) from the [v1.1.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) |

With a downloaded archive, skip to [Extract](#extract).

### Build from source

With Git and Python 3, run `python3 scripts/package.py` at the repository root. It packages committed `HEAD`. Uncommitted changes stay out. The version comes from `skills/film-flow/SKILL.md` at that commit. Choose the corresponding tag for an earlier release.

The command prints paths under `dist/` to a ZIP and an identical `.skill` archive. Each includes `LICENSE`, `SKILL.md`, `agents/openai.yaml` and four files under `references/` covering capabilities, directing, handoff and stages.

## Extract

Pick a destination without an existing `film-flow` folder. Preserve copies that earlier Runs need. Replace the example paths for a Codex project installation.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

For global Codex use, extract the same folder under `~/.agents/skills/` so the file is `~/.agents/skills/film-flow/SKILL.md`. For a Claude Code project use `.claude/skills` in both commands. A global or personal copy may take precedence, so check the version in the Skill Orca actually loads.

## Before the first film

1. **Prepare the video project.** For Film Me follow the [Mac installation guide](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) for Apple silicon, Python 3.12, offline uv dependencies, FFmpeg, Swift and optional local transcription. Keep footage in that project, never in this Skill repository. Another project needs its own [Workshop guide](film-me.md#actions-a-workshop-must-explain).
2. **Open the right session.** Use local Orca with `orca-cli` and `orchestration`. A Codex `gpt-6.3-astra` session at `xhigh` starts new films as the Coordinator, and your active global instructions must name the same owner. If they still name `gpt-6.2-astra`, update them yourself first. When Orca cannot identify the session, the Coordinator keeps your Brief and tells you which session to open.
3. **Check model access.** See [who uses which model](models.md). A film needs at least one Director. Scout, Close look and Audience are skipped when unavailable.
4. **Prepare graphics only if you want them.** New TSX or HTML artwork needs a separate offline render VM with licensed engines, fonts and templates. Without it, the film uses the Workshop's own captions and titles.

## Start a film

Name the footage and the film you want.

```text
$film-flow Make the first episode from my travel folder.
Blur only my face and keep the location sound.
```

Put any limit in the same message, such as a folder to skip, a model to avoid or a scene that must not leave the device. The Coordinator tells you once that scenes and sound may reach the model providers and starts work without waiting. You next hear from it when the Pilots are ready, or when it needs footage or a decision only you can give.

Behind the chat, the Coordinator runs these commands from the video project. You do not need to type them.

```bash
python -m workshop start --run RUN_ID PATH...
python -m workshop start --run NEW_RUN_ID --restart OLD_RUN_ID PATH...
python -m workshop task --run RUN_ID --file TASK_FILE
```

The first opens a new film. The second makes a finished or cancelled film again from the same footage. The third records who is working on what. The Workshop README covers the file format and the editing commands.

| If this happens | The Coordinator |
|---|---|
| A path is unclear or unreadable | Asks about that path only |
| Some files are damaged or unsupported | Skips them and tells you how many |
| Only one Director is available for a comparison | Finishes the local preparation, then asks whether to go on with that one |
| Your named Director is unavailable | Finishes the local preparation and explains the limit |
| A file changes after it was used | Shows you the affected Pilot or preview again |

New films do not enforce isolation between sessions. A blur hides a face in the finished film, not from the models working on the footage.

## Older Runs

This section is only for films that already record contract 1.0 to 1.3. Say “continue this film” in its original Coordinator session. It keeps its owner, workspace, contract, mode, versions, approvals and tools. Modes cannot be switched, and Runs on 1.0.0, 1.1.0 or 1.2.0 have no `mode`. Editing a record cannot upgrade a film. To use the new workflow, finish or cancel the old film and ask for a new one from the same footage. Continue v3–v6 only in their original environments.

### Isolation for Film Me

A Protected film, including every protected Run on 1.0 to 1.2, continues only while its enforced isolation can be confirmed for every role.

![The original Protected route: match versions, confirm the Coordinator and session continuity, enforce isolation for every role and agree on the Brief.](figures/setup.svg)

[View full size](figures/setup.svg) · [HTML source](figures/setup.html)

| Evidence to read | What must be true |
|---|---|
| Your permission decisions and the project’s tool inventory | Each role, model, purpose, source range, picture and sound is covered. Required engines are present and licensed. |
| Per-role mounts and filesystem permissions | No route to originals, `input/`, `cache/`, `private/`, another role’s files, the host home folder or personal Skills. |
| Host or VM network policy | Only the approved model connection can reach its destination. Session tools, Workshop and renderer have no outbound access. |
| Installed Orca guide and active session settings | Orca can start the requested models and effort inside those limits and return to the same Director session there. |

Stop if any condition is uncertain. Reconfirm when a role or session changes and before each follow-up, and update [`private/boundary.json`](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md#boundary-record) yourself. Consent, written instructions and `--worktree current` cannot establish isolation. See the [full conditions](../skills/film-flow/references/capabilities.md#evidence-for-the-boundary).

### Personal on a trusted device

A 1.3 Personal film still shares only the copies you approved. Use `.venv/bin/python -m workshop` from `film-me` for `workshop` below, with the real Run ID.

| What you want | Command you run |
|---|---|
| See what is approved and delivered | `workshop guard status --run ID` |
| Review and approve a changed list | `workshop personal approve --run ID` |
| Withdraw an approval | `workshop guard revoke --run ID --id A0001 --reason withdrawn` |
| Cancel the film | `workshop personal stop --run ID` |

Take the approval ID from the status output. Withdrawal blocks every result that depended on it, but copies already sent to a model may not be recallable. Cancellation or approval 3 ends production and sharing, while status and withdrawal stay available. The Coordinator follows the [original handoff steps](../skills/film-flow/references/handoff.md#personal-handoff). These commands do not apply to new films.

[Entry rules](../skills/film-flow/SKILL.md#enter) · [Resume](../skills/film-flow/references/handoff.md#resume)
