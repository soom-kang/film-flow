# film-me

English | [한국어](film-me.ko.md) | [Documentation](README.md)

film-me is a separate project that supplies a Workshop for Film Flow. Pair film-me v1.1.0 (Workshop contract 1.1, engine 4) with [Film Flow v1.1.0](setup.md).

![Proposed boundary between Film Flow and film-me](figures/film-me.svg)

[Diagram source](figures/film-me.html)

The diagram shows the general split and was drawn before contract 1.1.

## Who does what

Film Flow keeps the story, assignments and approvals. film-me handles media operations on your machine. Your video project holds the footage, records and `workshop/README.md`.

## Actions a Workshop must explain

- List sources and make proxies
- View a selected range
- Render a range
- Assemble a full preview
- Output an approved revision
- Make neutral Pilot copies when the Director is open

The Workshop owner chooses the tools and commands. For film-me, follow its `workshop/README.md`. This page does not repeat its commands.

## What the protected contract adds

film-me asks for stricter protection than an ordinary Workshop. A new Run records these values before any media work begins, and they stay fixed until the film is finished.

```json
{
  "run": "RUN_ID",
  "skill_version": "1.1.0",
  "workflow": "v7",
  "workshop_contract": "1.1",
  "engine": "4"
}
```

- **You decide on your machine.** You choose who may appear unmasked, which voices may be used and what stays hidden. Seeing an original there does not send it to a model.
- **Models receive protected copies.** Each permission names the role, model, session, purpose, source version, range and file.
- **Originals stay out of reach.** The environment keeps every model session, including the Coordinator, away from originals, the cache and private records. Workshop actions take IDs and return no original paths. Without this boundary, the Run does not start.
- **Orientation is settled before Edit.** Every permitted photo and video is covered, even an unused one, with a reason from what it shows.
- **An edit uses only what its Director received.** Ranges, faces and sound that were missing or hidden in the released copies stay out of the render.
- **You can withdraw permission.** The file, its copies and everything made from it are then held.
- **Each preview is fixed when it is made.** The Master uses the same editing decisions and reads the current permission again.
- **You watch the whole Master.** Approval 3 waits until you have watched and heard that exact file in full. Delivering or reusing it needs current permission for that file.

If the versions do not match, the Run does not start. An earlier Run continues with its original versions. Projects without a protected contract do not record `workshop_contract` or `engine`, and their workflow does not change.

Film-specific choices such as resolution, blur, captions and place titles belong to film-me and are not applied to other projects.

## Handoff and artifacts

| Received | Returned |
|---|---|
| Permitted sources | Source listing, versions and proxies. Under the contract, the listing has IDs without original paths and the proxies are protected copies |
| `edit.json` and bound source versions | `preview.mp4` and matching `timeline.json`. Under the contract, these stay in `private/` with `binding.json`, and the Workshop returns IDs for release |
| Approved revision and output conditions | `master.mp4` in a new attempt folder |
| Failed operation | Exact step and error without secrets |

In the hypothetical Hawaii film, `edit.json` could let the harbor sound begin before its picture and hold the waves after the laugh. The Workshop would render those choices without making creative ones.

## What you can decide now

Use film-me v1.1.0 or another Workshop that supports the required actions. The standard film-me deliverable is a rendered `master.mp4`. It does not include a CapCut project.

The manual review policy applies to film-me. It must not hold tests, evals, probes or functions that judge their own results.

The full rules are in [capabilities.md](../skills/film-flow/references/capabilities.md#protected-projects), and file meanings are in [handoff.md](../skills/film-flow/references/handoff.md).
