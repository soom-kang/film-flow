# Roles, models and effort

**Local 1.6.0 · new Runs only.** Use the paired source trees, workflow v8, engine 7 and palette 4. From Film Me run `.venv/bin/python -m workshop session --inherit` in the actual Orca Codex main chat before creation. Require supported=true, the same workspace and matching entry rules. Inherit the verified model and effort within host policy. Keep the original owner and versions for existing Runs. The 1.6 sections override earlier setup, listening and delivery rules.

**English** · [한국어](models.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.6.0

Both Directors edit the same event independently. The Director behind the chosen cut finishes the film in that same session.

<a id="assignments"></a>

## Default assignments

| Role | `agent` | `model` | `effort` | Purpose |
|---|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` | Start Run, write `brief.md`, assign, adopt, Master |
| Scout | `antigravity` | `gemini-helium` | `medium` | Survey large or uncertain footage |
| Close look | `antigravity` | `gemini-4-neon` | `high` | Check held-back Scout ranges |
| Astra Director | `codex` | `gpt-6.3-astra` | `xhigh` | Direct a Pilot and, if selected, the film |
| Opus Director | `claude` | `claude-opus-5-6` | `xhigh` | Direct a Pilot and, if selected, the film |
| Audience for an Astra Director | `claude` | `claude-opus-5-6` | `high` | Review first full preview once |
| Audience for an Opus Director | `codex` | `gpt-6.3-astra` | `high` | Review first full preview once |
| Technical recovery | `codex` | `gpt-6.2-sol` | `medium` | Codec or render advice only |

Coordinator and Astra Director always use separate sessions. No other model joins by default.

<a id="session-counts"></a>
<a id="when-optional-help-is-useful"></a>

## Selection conditions

- Use Scout for large or uncertain collections and Close look when a fleeting reaction could change the meaning.
- Give Astra and Opus the same source revisions and observations. Assign creative treatments independently of model identity. If one Director is unavailable, continue local preparation and hold the comparison and approval 1.
- An optional Audience uses a fresh session that took no part in production. It comments once on the first `full_ready:true` film, without delaying user feedback.
- Technical recovery advises only on blocked codecs or render failures.

<a id="what-the-crew-can-see-and-hear"></a>

## Requested and actual values

Before opening a film, match the actual Orca Coordinator to the table. If unknown, keep the request and hold the start. Record requested worker settings separately from the values Orca reports. Stop the affected role on a mismatch and leave missing values as `unknown`.

## Reading model usage

Use `task --run ID --metrics --compact` to read reported input, output, cache reads and cache writes by model. One model may serve several roles. Omit `--compact` for individual assignments. The `all` total excludes Coordinator tokens. `owner_source` covers local work for the Coordinator’s initial source observations.

The number of images delivered may differ from the number issued by Workshop. Keep missing values `unknown` and count cache activity only once. These figures alone cannot establish a share of a weekly allowance. See [timing and usage](workflow.md).

<a id="when-a-model-is-unavailable"></a>
<a id="resume-only-v130-and-earlier"></a>

Never silently substitute a model. [Existing films](recovery.md) retain their original sessions and contracts.

## Keep reading

[What the crew saw and heard](observation.md) · [Sessions and handoffs](orchestration.md) · [Inputs each session can open](https://github.com/soom-kang/film-me/blob/v1.6.0/docs/models.md)

[Model policy in the Skill](../skills/film-flow/SKILL.md#roles-and-models)

## Contract 1.6

Keep the verified Codex main chat model and effort as Coordinator. Director and listener settings remain independent. [Integration](../skills/film-flow/SKILL.md)
