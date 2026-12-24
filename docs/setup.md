# Install Film Flow and prepare a project

**English** · [한국어](setup.ko.md) · [Guide](README.md) · [Home](../README.md)

The download gives Orca a directing Skill. A video project supplies the Workshop. You can discuss a Brief while preparing either one. Leave the media closed until all entry conditions hold.

![To start with Film Me, match versions, confirm the Coordinator and session continuity, enforce isolation for every role and agree on the Brief.](figures/setup.svg)

[View full size](figures/setup.svg) · [HTML source](figures/setup.html)

## Download or build

| Version | Works with Film Me | How to get it |
|---|---|---|
| v1.2.0 | v1.2.0, contract 1.2, engine 5 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) from the [v1.2.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) |
| v1.1.0 | v1.1.0, contract 1.1, engine 4 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) or the identical [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) from the [v1.1.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) |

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

For global Codex use, extract the same folder under `~/.agents/skills/` so the file is `~/.agents/skills/film-flow/SKILL.md`. For a Claude Code project use `.claude/skills` in both commands. Check the version in the Skill Orca actually loads. A global or personal copy may take precedence. Stop on a mismatch.

## Before a Run

1. **Prepare the video project.** Its [Workshop guide](film-me.md#actions-a-workshop-must-explain) must cover the actions, required effects and deliverables you need. Keep footage in that project, never in this Skill repository. For Film Me see the [Mac installation guide](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md) for Apple silicon, Python 3.12, offline uv dependencies, FFmpeg, Swift and optional local transcription.
2. **Confirm the owner.** Use local Orca with `orca-cli` and `orchestration`. Only a verified Codex `gpt-6.3-astra` Coordinator at `xhigh` may start a new v7 Run. Active global instructions must agree. A reference to `gpt-6.2-astra` as owner blocks entry. Confirm access to the [models on your route](models.md).
3. **Agree on scope.** Set permissions for each model, material and folder, required output and effects, and spending limits. Enforce folder restrictions and isolation for blind roles. If the Workshop declares a protected contract, meet all the conditions below.
4. **Invoke explicitly.** Use `$film-flow` in Codex or `/film-flow` in Claude Code. The same Codex owner requirement applies to either. See the [first request](../README.md#a-first-request).

## Isolation for Film Me

**Before creating a Run**, you and the operator must confirm the [actual settings for the whole route](../skills/film-flow/references/capabilities.md#evidence-for-the-boundary). Include the Coordinator and any Scout.

| Evidence to read | What must be true |
|---|---|
| Your permission decisions and the project’s tool inventory | Each role, model, purpose, source range, picture and sound is covered. Required engines are present and licensed. |
| Per-role mounts and filesystem permissions | No route to originals, `input/`, `cache/`, `private/`, another role’s files, the host home folder or personal Skills. |
| Host or VM network policy | Only the approved model connection can reach its destination. Session tools, Workshop and renderer have no outbound access, even to that destination. |
| Installed Orca guide and active session settings | Orca can start the requested models and effort inside those limits and return to the same Director session there. |

The installed guide has yet to establish a way to confine a worker to its packet. **Stay at the Brief if any condition is uncertain.** Consent, written instructions and `--worktree current` cannot establish isolation. Do not try a probe, trial Run or manually started substitute session.

**After Orca issues the Run ID**, personally write setting IDs and confirmation times to [`private/boundary.json`](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md#boundary-record) before any Workshop action. Omit paths and personal details. The Coordinator learns only whether work can proceed. Reconfirm settings when a role or session changes and before each follow-up.

**At Discover**, the assigned viewer uses the first permitted copy during real work. Playback in Orca remains unconfirmed. Record motion and sound separately, including any source that was silent. If required picture or sound is unavailable, record `시청하지 못함` and halt dependent work.

For original TSX or HTML, prepare a separate offline render VM and licensed engines, fonts and templates. An optional drawing can be omitted. If a required effect is unavailable, resolve it before starting.

## Older Runs

Keep the original owner, workspace, versions, approvals and tools. A v7 Run on 1.0.0 or 1.1.0 stays there. Projects without a protected contract omit `workshop_contract` and `engine`. Editing a record cannot upgrade a film. Continue v3–v6 only in their original environments.

[Entry rules](../skills/film-flow/SKILL.md#enter) · [Resume](orchestration.md#resume)
