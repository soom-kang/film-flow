# Install Film Flow and prepare a project

**English** · [한국어](setup.ko.md) · [Guide](README.md) · [Home](../README.md)

Film Flow gives Orca a directing Skill. A video project supplies the Workshop. You can discuss a Brief while preparing either one. Leave the media closed until all entry conditions hold.

The diagram shows the Protected route.

![To start with Film Me, match versions, confirm the Coordinator and session continuity, enforce isolation for every role and agree on the Brief.](figures/setup.svg)

[View full size](figures/setup.svg) · [HTML source](figures/setup.html)

## Download or build

| Version | Works with Film Me | How to get it |
|---|---|---|
| v1.3.0 | v1.3.0, contract 1.3, engine 5 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) from the [v1.3.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) |
| v1.2.0 | v1.2.0, contract 1.2, engine 5 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) or [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) from the [v1.2.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) |
| v1.1.0 | v1.1.0, contract 1.1, engine 4 | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) or the identical [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) from the [v1.1.0 release](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) |

An older global copy cannot provide Personal. With a downloaded archive, skip to [Extract](#extract).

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
2. **Confirm the owner.** Use local Orca with `orca-cli` and `orchestration`. Only a verified Codex `gpt-6.3-astra` Coordinator at `xhigh` may start a new v7 Run. Active global instructions must agree. A reference to `gpt-6.2-astra` as owner blocks entry. Confirm access to the [models on your route](models.md). Check the active Orca session and project. Only when model or effort is missing, use `.venv/bin/python -m workshop session` without arguments in that Film Me session. Match the current thread and open turn with the actual chat. Stop on missing or conflicting evidence. Never grant a Protected session home access. [Verify workers separately](../skills/film-flow/references/capabilities.md#verify-sessions).
3. **Agree on scope.** Set permissions for each model, material and folder, required output and effects, and spending limits. For Film Me choose a mode before creating the Run. Use Protected whenever enforced isolation is required. Other projects retain their existing folder and blind role restrictions.
4. **Invoke explicitly.** Use `$film-flow` in Codex or `/film-flow` in Claude Code. The same Codex owner requirement applies to either. See the [first request](../README.md#a-first-request).

## Isolation for Film Me

**Protected is the default.** These isolation requirements apply throughout Protected production.

**Before creating a Run**, you and the operator must confirm the [actual settings for the whole route](../skills/film-flow/references/capabilities.md#evidence-for-the-boundary). Include the Coordinator and any Scout.

| Evidence to read | What must be true |
|---|---|
| Your permission decisions and the project’s tool inventory | Each role, model, purpose, source range, picture and sound is covered. Required engines are present and licensed. |
| Per-role mounts and filesystem permissions | No route to originals, `input/`, `cache/`, `private/`, another role’s files, the host home folder or personal Skills. |
| Host or VM network policy | Only the approved model connection can reach its destination. Session tools, Workshop and renderer have no outbound access, even to that destination. |
| Installed Orca guide and active session settings | Orca can start the requested models and effort inside those limits and return to the same Director session there. |

The installed guide has yet to establish a way to confine a worker to its packet. **Stay at the Brief if any condition is uncertain.** Consent, written instructions and `--worktree current` cannot establish isolation. Do not try a probe, trial Run or manually started substitute session.

**After Orca issues the Run ID**, personally write setting IDs and confirmation times to [`private/boundary.json`](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md#boundary-record) before any Workshop action. Omit paths and personal details. The Coordinator learns only whether work can proceed. Reconfirm settings when a role or session changes and before each follow-up.

## Personal on a trusted device

Only for your own footage. A shared account can reach originals, private records and other roles’ outputs. Workshop cannot enforce file or network isolation, guarantee blind comparison or independent viewing, or recall copies sent to a model. Models may use only authorized copies and their approved model connection. No model opens originals. Costs, external sharing and publication need separate permission.

1. Explicitly choose Personal and accept these risks, local processing scope, models and purposes before a new Run. Record the actual Orca owner session and `mode: personal`. Never write a boundary declaration for this mode.
2. From `film-me`, use `.venv/bin/python -m workshop` for `workshop` below. Replace ID with the real Run ID. In your terminal run `workshop personal start --run ID`, then supply approved paths, e.g. `workshop ingest --run ID --version v1 input/day1`. The Coordinator may request `workshop guard scan --run ID --no-speech` locally. Nothing is shared yet.
3. The Coordinator prepares `personal.json` in the Run folder. Run `workshop personal approve --run ID` yourself. Check each source version, picture and sound range, role, model, purpose, kind of copy and output. Unspecified sound stays silent. Masking can miss faces or documents. Explicit holds, mutes and uncertain tracking remain. This approval never counts as a full viewing.
4. The Coordinator [binds verified sessions and shares by ID](../skills/film-flow/references/handoff.md#personal-handoff). Changes beyond the list need fresh approval. Check `workshop guard status --run ID` before resuming. To withdraw, use the actual approval ID from status, e.g. `workshop guard revoke --run ID --id A0001 --reason withdrawn`. Dependent results are blocked. Cancel with `workshop personal stop --run ID`. Cancellation or approval 3 ends production and sharing. Status and withdrawal remain available.

## Both Film Me modes

**At Discover**, the assigned viewer uses the first permitted copy during real work. Playback in Orca remains unconfirmed. Record motion and sound separately, including any source that was silent. If required picture or sound is unavailable, record `시청하지 못함` and halt dependent work.

For original TSX or HTML, prepare a separate offline render VM and licensed engines, fonts and templates. An optional drawing can be omitted. If a required effect is unavailable, resolve it before starting.

## Older Runs

Resume with the original owner, workspace, mode, versions, approvals and tools. Recheck actual sessions, assignments, versions, permission and withdrawals. Do not switch modes. v7 Runs on 1.0.0, 1.1.0 or 1.2.0 keep their original protection rules and have no `mode`. Projects without a protected contract omit `mode`, `workshop_contract` and `engine`. Editing a record cannot upgrade a film. Continue v3–v6 only in their original environments.

[Entry rules](../skills/film-flow/SKILL.md#enter) · [Resume](../skills/film-flow/references/handoff.md#resume)
