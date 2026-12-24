# Models

English | [한국어](models.ko.md) | [Documentation](README.md)

The Skill assigns a model and effort to each role. This page describes that routing and makes no claim about model quality, availability or price.

![Model routing by role](figures/models.svg)

[Diagram source](figures/models.html)

| Role | Model ID | Effort |
|---|---|---|
| Coordinator | `gpt-6.3-astra` | `xhigh` |
| Scout, large footage | `gemini-helium` | `medium` |
| Close look | `gemini-4-neon` | `high` |
| Astra Director | `gpt-6.3-astra` | `xhigh` |
| Opus Director | `claude-opus-5-6` | `xhigh` |
| Audience for an Astra Director | `claude-opus-5-6` | `high` |
| Audience for an Opus Director | `gpt-6.3-astra` | `high` |
| Technical recovery, advice only | `gpt-6.2-sol` | `medium` |

## Base session counts

| Footage | Named Director | Open choice |
|---|---|---|
| Small | 3 | 4 |
| Large | 4 | 5 |

Three sessions means Coordinator, Director and Audience. Large footage adds a Scout. An open choice adds one candidate and always compares one Astra Director with one Opus Director.

## Special calls

A close look covers only unclear ranges that the Scout held back. Its limit is 10% of the source duration covered by Discover, with overlap counted once. Technical recovery reads a sanitized error and receives no footage. Either call adds to the base count. Graphics add no session, because the Director asks the local Workshop for them within its current Task.

## What you decide

- Which models may receive proxies and sound
- Whether to name a Director or compare two
- A token limit, if you want one, and any paid amount above the default of 0

In the hypothetical Hawaii film, a small set of clips with a named Director uses three sessions. If wind hides the line before the laugh in a larger set, the Scout may hold back that range for a close look.

If a listed model or effort is unavailable, that role stops and you decide what happens next. [SKILL.md](../skills/film-flow/SKILL.md#roles-and-models) is the source for this table.
