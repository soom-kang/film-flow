# Roles, models and effort

**English** · [한국어](models.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

The Coordinator assigns each role using the table below. A film keeps one Director. The optional Audience reviews the first full preview in a fresh session using the other Director model.

![A fresh Audience uses the other Director model at high effort.](figures/models.svg)

[Full size](figures/models.svg) · [HTML source](figures/models.html)

<a id="assignments"></a>

## Default assignments

| Role | `agent` | `model` | `effort` | Purpose |
|---|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` | Start Run, write `brief.md`, assign, adopt, Master |
| Scout | `antigravity` | `gemini-helium` | `medium` | Survey large or uncertain footage |
| Close look | `antigravity` | `gemini-4-neon` | `high` | Check held-back Scout ranges |
| Astra Director | `codex` | `gpt-6.3-astra` | `xhigh` | Direct Story through Polish |
| Opus Director | `claude` | `claude-opus-5-6` | `xhigh` | Direct Story through Polish |
| Audience for an Astra Director | `claude` | `claude-opus-5-6` | `high` | Review first full preview once |
| Audience for an Opus Director | `codex` | `gpt-6.3-astra` | `high` | Review first full preview once |
| Technical recovery | `codex` | `gpt-6.2-sol` | `medium` | Codec or render advice only |

Coordinator and Astra Director always use separate sessions. No other model joins by default.

<a id="session-counts"></a>
<a id="when-optional-help-is-useful"></a>

## Selection conditions

- Small footage skips Scout. Large or uncertain footage runs Scout first, adding Close look when held-back reactions or causes change edit meaning.
- A named Director in user chat builds one Pilot and keeps that session through Polish. Open choice prepares neutral facts first, then assigns both Astra Director and Opus Director to one event in fresh sessions, never two of one model.
- The optional Audience uses a fresh opposite-model session, never a Pilot session. Technical recovery joins only when codecs or renders block work.

<a id="what-the-crew-can-see-and-hear"></a>

## Requested and actual values

Record requested `--agent`, `--model`, and `--effort` separately from Orca's reported values. Flags, defaults, and model claims never count as reported values.

Before a `v7` Run, verify Orca and active global instructions match the Coordinator row (global instructions naming `gpt-6.2-astra` block new Runs). If Orca omits model or effort under contract `1.4`, run `python -m workshop session` from the project root on the same host as `start`, never sending the user to a terminal.

Stop a worker Dispatch on any reported mismatch. If blank under contract `1.4`, record `unknown` and keep requested settings.

<a id="when-a-model-is-unavailable"></a>

## Substitution limits and stops

- Skip unavailable Scout, Close look, or Audience roles, using the small-footage path per event without Scout.
- With one open-choice candidate left, finish local preparation and ask in chat whether to continue alone. Continue without asking when the user named that Director.
- Stop after local preparation when the named Director or both candidates are unavailable. If Coordinator checks fail, keep `brief.md`, name the needed session, and stop.
- Never swap models without an explicit user decision in chat. Without Technical recovery, report known error facts.

<a id="resume-only-v130-and-earlier"></a>

## Example and next step

In a small open-choice film with `S001`, one person asks "Shall we go now?" and the other pauses before smiling at `[10000, 14000)`. Scout and Close look stay off. The Coordinator prepares neutral facts, then starts fresh Astra Director and Opus Director sessions. When the user picks Opus Director in chat, that session finishes Edit and Polish, and the opposite Audience (`gpt-6.3-astra`) reviews the first full preview once.

Next, confirm your Coordinator session and global instructions match `codex`, `gpt-6.3-astra`, and `xhigh` before starting.

## Keep reading

[What the crew saw and heard](observation.md) · [Sessions and handoffs](orchestration.md) · [Inputs each session can open](https://github.com/soom-kang/film-me/blob/main/docs/models.md)

[Model policy in the Skill](../skills/film-flow/SKILL.md#roles-and-models)
