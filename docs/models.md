# Models and sessions

**English** · [한국어](models.ko.md) · [Guide](README.md) · [Home](../README.md)

Name a Director to review one Pilot. Leave the choice open to compare **one Astra and one Opus**. In the harbor example, Opus wins the comparison. A new Astra session watches the film as Audience. The Coordinator and the unsuccessful candidate cannot double as that viewer.

![The Audience uses Opus when Astra directs and Astra when Opus directs. It starts in a fresh session at high effort.](figures/models.svg)

[View full size](figures/models.svg) · [HTML source](figures/models.html)

## Assignments in v1.2.0

| Role | Orca `--agent` | `--model` | `--effort` |
|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` |
| Scout | `antigravity` | `gemini-helium` | `medium` |
| Close look | `antigravity` | `gemini-4-neon` | `high` |
| Astra Director | `codex` | `gpt-6.3-astra` | `xhigh` |
| Opus Director | `claude` | `claude-opus-5-6` | `xhigh` |
| Audience when Astra directs | `claude` | `claude-opus-5-6` | `high` |
| Audience when Opus directs | `codex` | `gpt-6.3-astra` | `high` |
| Technical recovery | `codex` | `gpt-6.2-sol` | `medium` |

The [Skill’s model table](../skills/film-flow/SKILL.md#roles-and-models) sets these assignments. The Coordinator records the requested and reported settings separately. If a model or effort is unavailable or differs, pause that role and ask you how to proceed. Availability, price and output quality cannot be inferred from this list.

## Base session counts

| Footage | Named Director | Open choice |
|---|---|---|
| Fits one Director Task | 3 | 4 |
| Needs a Scout | 4 | 5 |

The base three are Coordinator, Director and Audience. A comparison adds one candidate. If the footage needs dividing by day or event, or may exceed the Director’s working budget, the Coordinator proposes a Scout and waits for permission. Graphics requests stay within the Director’s current Task. Master output is local.

## When another call might help

- **Close look.** Wind obscures a line that could change why everyone laughed. With permission, send only the uncertain ranges deferred by the Scout, with context. The limit is 10% of the source duration covered during Discover, counting overlap once.
- **Technical recovery.** For a blocked codec or render, the advisor receives a sanitized error and gives advice only. It receives no footage.
- **Another Audience.** A revised film has no independent viewing unless you approve a new call.

Choose which models may receive each kind of material, including sound, transcripts and graphic sources. Set usage limits in the Brief. Paid spending starts at zero. Local processing in [Film Me](https://github.com/soom-kang/film-me/blob/main/docs/models.md) has its own tools and requirements.
