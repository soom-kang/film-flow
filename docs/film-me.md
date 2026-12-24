# film-me

English | [한국어](film-me.ko.md) | [Documentation](README.md)

film-me is a separate project that supplies a Workshop for Film Flow. Pair film-me v1.2.0 (Workshop contract 1.2, engine 5) with [Film Flow v1.2.0](setup.md).

![Proposed boundary between Film Flow and film-me](figures/film-me.svg)

[Diagram source](figures/film-me.html)

The diagram shows the general split and was drawn before contract 1.1. It does not cover graphics.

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
  "skill_version": "1.2.0",
  "workflow": "v7",
  "workshop_contract": "1.2",
  "engine": "5"
}
```

- **You decide on your machine.** You choose who may appear unmasked, which voices may be used and what stays hidden. Seeing an original there does not send it to a model.
- **Models receive protected copies.** Each permission names the role, model, session, purpose, source version, range and file.
- **Originals stay out of reach.** The environment keeps every model session, including the Coordinator, away from originals, the cache and private records. Workshop actions take IDs and return no original paths.
- **Only the model connection may leave your machine.** Each model session may reach its approved model destination and nothing else. The tools it runs, the renderer and the Workshop must have no outbound access, not even to that destination.
- **You confirm the separation by hand.** Before a Run, you and the operator read the actual file access and network settings for every role. A refusal, an open question or a setting nobody can confirm stops the Run. No script or trial run stands in for this.
- **Orientation is settled before Edit.** Every permitted photo and video is covered, even an unused one, with a reason from what it shows.
- **An edit uses only what its Director received.** Ranges, faces and sound that were missing or hidden in the released copies stay out of the render.
- **You can withdraw permission.** The file, its copies and everything made from it are then held.
- **Each preview is fixed when it is made.** The Master uses the same editing decisions and reads the current permission again.
- **You watch the whole Master.** Approval 3 waits until you have watched and heard that exact file in full. Delivering or reusing it needs current permission for that file.

If the versions do not match, the Run does not start. A Run that began with film-me v1.1.0, contract 1.1 and engine 4 continues with Film Flow v1.1.0 and keeps its owner and approvals. Projects without a protected contract do not record `workshop_contract` or `engine`, and their workflow does not change.

Film-specific choices such as resolution, blur, captions, graphics and place titles belong to film-me and are not applied to other projects.

## Graphics and scene effects

Film Flow v1.2.0 defines how a Director can choose, change or draw graphics for a scene. The parts come in this order. A part described here may not be ready in film-me yet, so look in its `workshop/README.md` for what you can use now.

1. **Graphics and caption styles.** The Director draws a silent transparent graphic for one cut or gives one caption its own style.
2. **Scene effects.** The Workshop combines permitted shots, people and graphics in one frame, such as two angles side by side or a place name behind a person.
3. **Reuse in another film.** You approve each saved template separately. Approving a film does not save anything.

### How a request moves

1. The Director looks through the items permitted for its session and adopts one, changes one or draws a new one. It may also leave out an optional effect.
2. It writes the source in its own edit folder and leaves a request there. Only the request ID goes to the Workshop.
3. A separate renderer on your machine draws the graphic. It has no access to footage, private records or the network.
4. The Workshop registers the silent result in `private/` and returns a job ID. The graphic is not in the film yet.
5. The Director refers to the graphic by that ID in its own `edit.json`, then requests the range around it.
6. Only then does the Workshop compose the graphic into that range. The Director watches the released copy and decides whether to keep, move or change the graphic. It may take out an optional one.
7. You look at any newly drawn graphic on your machine before the Audience or another model session sees the render.

Until the full preview is made, a changed graphic stays in the same revision and takes a new request ID. After that, the change goes into a new revision that needs approval 2.

The preview you approve and the Master use the same stored graphics. If you withdraw a graphic or anything it depends on, every revision that used it is held. A retired item only stops being offered for new work.

When you compare two unnamed Pilots, neither candidate receives these tools or hears about them. The Director you choose can receive them after approval 1. If an optional effect is unavailable, the Director picks something else or leaves it out. If you marked it as required, that range waits for your decision.

## Handoff and artifacts

| Received | Returned |
|---|---|
| Permitted sources | Source listing, versions and proxies. Under the contract, the listing has IDs without original paths and the proxies are protected copies |
| Graphic source and its request ID, when graphics are offered | A job ID and a state. The rendered graphic stays in `private/` |
| `edit.json` and bound source versions | `preview.mp4` and matching `timeline.json`. Under the contract, these stay in `private/` with `binding.json`, and the Workshop returns IDs for release |
| Approved revision and output conditions | `master.mp4` in a new attempt folder |
| Failed operation | Exact step and error without secrets |

In the hypothetical Hawaii film, `edit.json` could let the harbor sound begin before its picture and hold the waves after the laugh. The Workshop would render those choices without making creative ones.

## What is still unconfirmed

These points have no confirmed result from a real film.

- Whether the current Orca setup can confine every role as the contract requires
- Whether each model session can watch and hear the released copies
- Color and edges of transparent graphics, and Korean fonts in them
- Tracking of hair, crowds and fast movement in scene effects
- Memory use and render time

## What you can decide now

Use film-me v1.2.0 or another Workshop that supports the required actions. The standard film-me deliverable is a rendered `master.mp4`. It does not include a CapCut project.

The manual review policy applies to film-me. It must not hold tests, evals, probes or functions that judge their own results.

The full rules are in [capabilities.md](../skills/film-flow/references/capabilities.md#protected-projects), and file meanings are in [handoff.md](../skills/film-flow/references/handoff.md).
