# Models and sessions

**English** · [한국어](models.ko.md) · [Guide](README.md) · [Home](../README.md)

Name a Director to review one Pilot. Leave the choice open to compare **one Astra and one Opus** cut of the same event without names. In the harbor example, Opus wins the comparison and keeps the same session to the end. The Coordinator manages the sessions. You never look up an ID or confirm a setting.

## Assignments

| Role | Use | Orca `--agent` | `--model` | `--effort` |
|---|---|---|---|---|
| Coordinator | Always | `codex` | `gpt-6.3-astra` | `xhigh` |
| Astra Director | Named or competing | `codex` | `gpt-6.3-astra` | `xhigh` |
| Opus Director | Named or competing | `claude` | `claude-opus-5-6` | `xhigh` |
| Scout | Optional, large shoots | `antigravity` | `gemini-helium` | `medium` |
| Close look | Optional, ranges the Scout left open | `antigravity` | `gemini-4-neon` | `high` |
| Audience when Astra directs | Optional | `claude` | `claude-opus-5-6` | `high` |
| Audience when Opus directs | Optional | `codex` | `gpt-6.3-astra` | `high` |
| Technical recovery | Optional, advice on a codec or render error | `codex` | `gpt-6.2-sol` | `medium` |

The [Skill’s model table](../skills/film-flow/SKILL.md#roles-and-models) sets these assignments. Availability, price and output quality cannot be inferred from this list.

## What the crew can see and hear

For contract 1.4, a worker opens [timed samples](../skills/film-flow/references/capabilities.md#media-access) with tools in its own session. An Orca message naming a file does not deliver its picture or sound.

| Session | Evidence available for the edit |
|---|---|
| Antigravity · Helium or Neon | The samples and sound the tool actually returns. Fine seeking, frame density and audio can vary. |
| Codex · Astra | Images in sequence, transcript and level changes. Direct listening requires a permitted tool that returns sound to this session. |
| Claude Code · Opus | Images and text. Speech timing helps locate a pause. The Director leaves tone and mix quality for you to judge. |

The two candidates use matching frames and permitted transcripts and levels. Pilots keep recorded sound in the edit even though the candidates receive no audio file. The crew marks gaps and anything to listen for when you play the film.

## When a model is unavailable

| Situation | Response |
|---|---|
| Scout, Close look or Audience is unavailable | Skip the role and continue |
| No Director named, one candidate available | Finish local preparation, then ask whether to go ahead with that Director |
| You named the available Director | Continue without asking |
| The required Director is unavailable | Prepare what can be done locally and explain the limitation |
| Neither candidate is available | Stop there. Never substitute another model automatically |

A new Run also needs a Coordinator that Orca reports as `gpt-6.3-astra` at `xhigh`. If that cannot be read automatically, your brief is kept and you are told which session is needed. Changing a named model or adding cost needs your decision.

## Session counts

| Production | Sessions |
|---|---|
| Named Director | 2 |
| Open choice | 3 |

These count the Coordinator and each Director. Scout, Close look, Audience and technical recovery add one session each when used. The unsuccessful candidate stops after the Pilot. Graphics requests stay within the Director’s work. The final output is local.

## When optional help is useful

- **Close look.** Wind obscures a line that could change why everyone laughed. Send only the uncertain ranges, with context.
- **Technical recovery.** For a blocked codec or render, the adviser receives a sanitized error and gives advice only. It receives no footage.
- **Audience.** A fresh session follows samples of one full preview once in order. It gives optional impressions with times, limited to the portion it received. Your decision can proceed without it.

Sound, transcripts and picture an assignment needs may reach that model’s provider. Exclude a model, folder or scene in your request and the limit applies before assignment. Local processing in [Film Me](https://github.com/soom-kang/film-me/blob/main/docs/models.md) has its own tools and requirements.

## Resume only: v1.3.0 and earlier

A Run started before v1.4.0 keeps the assignments and rules of its [original Skill](https://github.com/soom-kang/film-flow/blob/v1.3.0/skills/film-flow/SKILL.md#roles-and-models).

![The Audience uses Opus when Astra directs and Astra when Opus directs. It starts in a fresh session at high effort.](figures/models.svg)

[View full size](figures/models.svg) · [HTML source](figures/models.html)

- The Audience is part of the base count. A named Director uses 3 sessions, a comparison 4, and a Scout adds one to either.
- Record requested and reported settings separately. If a model or effort is unavailable or differs, pause that role and ask.
- Scout, Close look and a repeat Audience each need permission. Close look stays within 10% of the source duration covered during Discover, counting overlap once.
- The user chooses which models may receive each kind of material and sets usage limits in the Brief. Paid spending starts at zero.
