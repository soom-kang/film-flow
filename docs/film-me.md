# How Film Flow works with Film Me

**English** · [한국어](film-me.ko.md) · [Guide](README.md) · [Home](../README.md)

**Film Flow sets the rules for directing. Film Me supplies the local production tools.** The Director might want a laugh to continue over a shot of the empty pier. Film Me can align the two sources and return timed samples of the join.

## Actions a Workshop must explain

Any video project can provide a `workshop/README.md` covering how it reads sources, plays picture with sound, renders a range, assembles a full preview and exports an approved edit. Comparing Directors also requires Pilots without the maker’s name. Missing required tools block the Run. Never improvise a substitute during production.

[Film Me](https://github.com/soom-kang/film-me) is a separate macOS project. Its standard output is a Korean-language 1920×1080, 30 fps H.264/AAC MP4 with dialogue and location sound. Music, a CapCut project and a separate vertical export are outside this delivery. Other Workshops define their own formats.

## A new film with contract 1.4

Film Flow and Film Me v1.4.1 use workflow `v7`, Workshop contract `1.4` and engine `6`. There is one way to work and no mode to choose. If the two projects support different contracts, the Coordinator names the version you need. It never opens an older kind of Run instead.

You ask in chat. The Coordinator then uses Film Me’s internal commands.

```bash
.venv/bin/python -m workshop start --run ID [--restart OLD] PATH...
.venv/bin/python -m workshop task --run ID --file FILE
```

| Command | What it does |
|---|---|
| `start` | Opens the film and reads only the paths you named. `--restart OLD` makes the same film again after the earlier work has finished or been cancelled. |
| `task` | Assigns work with the request, worker, role, cuts it needs and instructions. |

Workers use [`observe`](https://github.com/soom-kang/film-me/blob/main/workshop/README.md#observe) on assigned sources, their own edit or one Audience preview. Their session tools determine [what they actually see and hear](models.md#what-the-crew-can-see-and-hear). The folder is never sent in bulk. Scenes and sound needed for the edit may reach the production model providers. The Coordinator says so once at the start and does not wait for an answer. Limits you set on folders, scenes, models or external transfer apply before observation and assignment.

You do not register files, clear faces, approve transfers or prove a session. These steps are not replaced by automatic approvals either.

## Faces

The default is the picture as filmed. A visible face does not stop production. A blur you ask for is stored in the `effects` list of each cut that shows the person.

```json
{"type":"face_blur","target":"left_person","start_ms":0,"end_ms":1800}
```

Time starts at the first displayed frame of the cut after any speed change, and the end is not included. If the person is ambiguous, you are asked once about position or clothing. If tracking is unreliable, the Director uses another shot or framing. **The blur appears in the finished film. It does not anonymize what a model sees while working.**

## What the Director can draw on

The [catalog](https://github.com/soom-kang/film-me/blob/main/docs/materials.md) includes seven editing approaches, a template kit and [27 project guides](https://github.com/soom-kang/film-me/blob/main/docs/skills.md). The Director can adapt one, create something new or use none. During a comparison neither candidate nor the Audience hears about the catalog, so both start from the same brief.

The [study of ten reference works](https://github.com/soom-kang/film-me/blob/main/docs/references.md) and its 61 private cards are optional. A new film does not wait for them.

## Graphics and scene effects

“Oh, the light’s on.” The Director wants a lighthouse to blink twice. This example assumes the offline renderer is ready.

1. After the rough cut, the Director adapts the lamp template in `gfx/lamp/index.tsx` and requests a render.
2. The code runs only in a [disposable offline VM](https://github.com/soom-kang/film-me/blob/main/workshop/renderer/README.md). TSX uses Remotion. HTML uses separately prepared HyperFrames. No footage, shared folders, host sockets or network enter the VM.
3. A silent, transparent image layer comes back, and the Director places it over a cut. The lamp covers a smile, so it moves into the sky.

If a required effect fails, you are told where and why. An optional graphic can be left out. Workshop can style captions and compose existing elements locally, including split frames and lettering behind a person.

## From preview to final file

The Pilot, excerpts, preview and final file share the same edit data. Workshop freezes the source versions, ranges and frame times, effects, audio, captions and graphics with the preview. After your approval it renders the final file from that edit. If a render fails, finished files stay and work resumes from the part that failed.

**Still unconfirmed in real production** are playback in Orca sessions, the full VM rendering route, transparent edges, Korean typography, tracking in crowds, render time and memory use. Treat the example as a procedure.

[Workshop commands](https://github.com/soom-kang/film-me/blob/main/workshop/README.md) · [Film Me architecture](https://github.com/soom-kang/film-me/blob/main/docs/architecture.md)

## Resume only: contracts 1.0–1.3

These rules continue a Run started before v1.4.0. Keep its original Skill, owner, workspace, contract and mode. Never use them for a new film.

![You set permissions locally. A released copy reaches the Director, an edit returns to Workshop and the approved result becomes the Master.](figures/film-me.svg)

[View full size](figures/film-me.svg) · [HTML source](figures/film-me.html)

A 1.3 Run records `workflow: "v7"`, `skill_version: "1.3.0"`, `workshop_contract: "1.3"`, `engine: "5"` and `mode` in `run.json`. Contracts 1.0–1.2 have no `mode`. See [Setup](setup.md#older-runs).

- **Protected** · You maintain `private/boundary.json` yourself. Only you and the local Workshop can open originals and private records. Every model session, including the Coordinator, receives only its own authorized material.
- **Personal** · The Coordinator verifies live sessions and uses `personal bind` and `personal share` within the list you approved. Shared access risks remain.

The [four steps of delivery](https://github.com/soom-kang/film-me/blob/main/workshop/README.md#grant-release-and-deliver) apply to each Protected recipient.

| Step | What crosses the boundary |
|---|---|
| `guard packet` | You bind a packet to one role, actual model, session, purpose and at most one output directory. |
| `guard grant` | You specify media types, source versions, intervals, faces and sound. A visible face gives no permission for a voice. |
| `guard release` | Link one file and hash to one recipient under those grants. |
| `guard deliver` | Workshop places one copy in the packet. A new file needs its own release. |

A local relay or the Coordinator forwards a graphic request ID or the permitted arguments for other actions. Workshop returns IDs, states and sanitized errors. A new revision needs fresh authorization. Withdrawing permission holds affected copies, edits and outputs, including an approved Master.

You browse the catalog locally with `browse` and select items with `give`. Include `--detail` for editable source. A Director can request `find` within the delivered selection. Edit waits until an authorized person confirms the [reference study records](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.md#reference-records-before-edit).

![The Director submits request q07. The offline renderer makes a transparent graphic for job j01. After local acceptance the Director can place it in a cut.](figures/graphics.svg)

[View full size](figures/graphics.svg) · [HTML source](figures/graphics.html)

1. The Director defines the graphic in `edit.json` and submits `requests/q07.json`. The Coordinator relays `q07`.
2. You run `gfx export`. Workshop freezes the source and assigns a job ID, here `j01`. You take only its bundle to the VM.
3. Bring back only `output.mov` and `receipt.json`. Inspect the art over black and white, then accept it with `gfx accept` if suitable.
4. The Director inserts the `job_id` and places the overlay. A changed drawing needs a new request, and a new revision after preview creation. Before another session sees custom art, you watch the entire result locally and personally authorize its release.

At Master, Workshop rechecks permissions and uses the frozen decisions. After approval 2, only the Coordinator may request a save. You can separately choose `catalog draft` and `catalog keep` for a template stripped of film-specific content. `retire` blocks new use. `revoke` also blocks existing dependent revisions and Masters.
