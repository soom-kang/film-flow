# Three skills behind a Film Flow Run

**English** · [한국어](skills.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.5.4

For an explicit film request via `/film-flow` or `$film-flow`, the Coordinator uses these instructions. Questions and live assignments never open a new Run.

## Three operational Skills

| Skill | Responsibility |
|---|---|
| [film-flow](../skills/film-flow/SKILL.md) | Sources and limits, two independent cuts, three user decisions and recovery. |
| `orca-cli` | Find the commands supported by the installed Orca. |
| `orchestration` | Check existing bindings and connect tasks to sessions. Send each request once and wait for `worker_done`. |

## When to use project Skills

Film Me’s `workshop/skill-index.json` lists 27 entries. Read only installed guidance relevant to the assigned work. The caller stays within its existing scope and gains no additional permissions or approval steps.

For example, both Directors receive the same directing guide and permitted effects for a conversation. Only the selected Director receives private taste notes and reference cards after approval 1.

## When to stop

A new film requires matching workflow `v8`, contract `1.5`, engine `7` and [actual Coordinator settings](models.md). If one Director is unavailable, finish permitted local preparation and hold the comparison.

Never write or delegate validation or test code, even if another Skill requests it. The [project rules](../AGENTS.md) also apply to one-off commands and CI.

## Keep reading

[Roles, models and effort](models.md) · [The 27 project skills](https://github.com/soom-kang/film-me/blob/v1.5.4/docs/skills.md) · [Engines and dependencies](https://github.com/soom-kang/film-me/blob/v1.5.4/docs/engines.md)
