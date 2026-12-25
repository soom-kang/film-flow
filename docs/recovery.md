# When to wait, resume or remake a film

**English** · [한국어](recovery.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

Check the active Orca Run and open requests first. Wait on active or `unknown` requests, resume matching sessions, and run `--restart` only after a chat remake request and closed requests.

![Reconnect to an active request, verify an unknown one and check a finished result before adoption.](figures/recovery.svg)

[Full size](figures/recovery.svg) · [HTML source](figures/recovery.html)

## Decide by state

| State | Next step | Stop rule |
|---|---|---|
| `waiting` or `running` | Reconnect and wait for Orca. | Never poll, nudge, resend, or silently reassign. |
| `unknown` handoff | Check status and hold linked Pilot observation. | Never resend or advance unconfirmed. |
| Continue `1.4` film | Verify owner, workspace, version, and requests, then resume the Director. | Keep the recorded Skill version. Resume `1.4.0` with `1.4.0` and `1.4.1` with `1.4.1`. Never edit `run.json` or start a Run. |
| Remake footage | Check open requests and outputs, then run `--restart`. | Report in chat and wait if old requests stay active or `unknown`. |
| Source change or error | Report ranges, redacted errors, and unviewed gaps. Recheck dependent work only. | Sources stay read-only. Never overwrite files, drop required effects, or run VM work on the host. |
| `1.0`–`1.3` or `v3`–`v6` (resume only) | Use recorded contract, version, and environment. | No `mode` on `1.0`–`1.2`, keep recorded `1.3` `protected` or `personal` rules, start new films on `1.4`. |

## Verify session and handoffs

Check `orca orchestration run-current --environment local --full --json` first, since one film uses one Run. Confirm Orca identifies the Coordinator (`codex`, `gpt-6.3-astra`, `xhigh`) matching global instructions (`gpt-6.2-astra` blocks new `v7` Runs), logging requested and reported values separately. If model or effort is blank under `1.4`, run `python -m workshop session` from the project root on the same host as `start`, never sending users to a terminal. On mismatch, keep the Brief and stop without editing global instructions or installed copies. Coordinator and Director stay separate even on `gpt-6.3-astra`.

Send once only on `send: true`. In open-choice Pilots, the Coordinator picks an event from small footage or Scout notes without assigning candidates, prepares neutral facts, and assigns Astra and Opus so Workshop links them before Pilot observation. Advance only after reading successful `worker_done` output, never on failure, silence, or partial work. Full Pilot and preview renders need `adopted: true`. Drop expired late results, stop prior writers, and record transfers for `moments.md`.

## Resume or rebuild

Users decide in chat to continue, cancel, remake, or approve. Operators run Orca and Workshop commands.

Send the chosen Director one follow-up per decision. Post-preview edits make a revision like `r02` for approval 2. Direction changes return to approval 1.

```bash
orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file REQUEST_FILE --json
```

Rebuild under `1.4.1` (`v7`, contract `1.4`, engine `6`). Only named footage paths and direction notes carry over. Prior edits, approvals, and transfer permissions do not.

```bash
python -m workshop start --run NEW_RUN_ID --restart OLD_RUN_ID PATH...
```

For blocked codec or render errors, stop affected work and ask Technical recovery (`codex`, `gpt-6.2-sol`, `medium`) for advice only.

## Example on S001

On `S001` `[10000, 14000)`, Astra enters `unknown` after Pilot assignment for the delayed laugh. The operator holds Opus observation without resending and renders only after `worker_done` and `adopted: true`. After preview `r01`, the user requests a remake in chat while a revision is `running`. The operator stops, reports the open request, and runs `--restart` once the user finishes or cancels it.

## Keep reading

[Sessions and handoffs](orchestration.md) · [Workspace and records](https://github.com/soom-kang/film-me/blob/main/docs/workspace.md) · [Recovering a local job](https://github.com/soom-kang/film-me/blob/main/docs/recovery.md) · [Earlier contracts](https://github.com/soom-kang/film-me/blob/main/docs/legacy.md)
