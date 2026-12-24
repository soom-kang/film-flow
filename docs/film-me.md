# How Film Flow works with Film Me

**English** · [한국어](film-me.ko.md) · [Guide](README.md) · [Home](../README.md)

**Film Flow sets the rules for directing. Film Me supplies the local production tools.** The Director might want to hear a laugh over a shot of the empty pier. Film Me knows how to align the two sources, protect faces and return a short render for the Director to watch.

![You set permissions locally. A released copy reaches the Director, an edit returns to Workshop and the approved result becomes the Master.](figures/film-me.svg)

[View full size](figures/film-me.svg) · [HTML source](figures/film-me.html)

## Actions a Workshop must explain

Any video project can provide a `workshop/README.md` covering source registration and proxies, playback with sound, range rendering, full preview assembly and output from an approved revision. Comparing Directors also requires neutral copies of Pilots. Missing required tools block the Run. Never improvise a substitute during production.

[Film Me](https://github.com/soom-kang/film-me) is a separate macOS project. Its standard output is a Korean-language 1920×1080, 30 fps H.264/AAC MP4 with dialogue and location sound. Previews are 720p. Music, a CapCut project and a separate vertical export are outside this delivery. Other Workshops define their own formats.

## What the protected contract adds

Film Flow and Film Me v1.3.0 record `workflow: "v7"`, `skill_version: "1.3.0"`, `workshop_contract: "1.3"`, `engine: "5"` and `mode` in `run.json` before the first Workshop action. The Run and owner stay fixed. See [Setup](setup.md) for isolation and earlier versions.

For personal footage, explicitly select `personal`, accept shared access risks, register local inputs and approve the list by recipient and model. The Coordinator verifies live sessions and uses `personal bind` and `personal share` within that scope.

In the default `protected` mode, after Orca assigns a Run ID, **you write `private/boundary.json` yourself** before Ingest. Only you and the local Workshop can open originals and private records. Every model session, including the Coordinator, receives only its own authorized material. The [four steps of delivery](https://github.com/soom-kang/film-me/blob/main/workshop/README.md#grant-release-and-deliver) apply to each recipient.

| Step | What crosses the boundary |
|---|---|
| `guard packet` | You bind a packet to one role, actual model, session, purpose and at most one output directory. |
| `guard grant` | You specify media types, source versions, intervals, faces and sound. A visible face gives no permission for a voice. |
| `guard release` | Link one file and hash to one recipient under those grants. |
| `guard deliver` | Workshop places one copy in the packet. A new file needs its own release. |

A local relay or the Coordinator forwards a graphic request ID or the permitted arguments for other actions. Workshop returns IDs, states and sanitized errors. The Director edits within the picture and sound actually received. A new revision needs fresh authorization. Withdrawing permission holds affected copies, edits and outputs, including an approved Master.

## What the Director can draw on

The [catalog](https://github.com/soom-kang/film-me/blob/main/workshop/README.md#catalog) includes seven editing approaches, a template kit, saved designs, project skill guides and any available private reference cards. The user browses locally with `browse` and selects items with `give`. Include `--detail` for editable source. A Director can request `find` within the delivered selection, adapt a template or create a new graphic. Catalog access never expands footage permissions.

Film Me v1.3.0 includes [27 project guides](https://github.com/soom-kang/film-me/blob/v1.3.0/docs/skills.md) and 27 corresponding skill directories. The catalog sends only the guides you select.

A named Director can use authorized tools in the Pilot. In a comparison, neither candidate nor the Audience learns about the catalog. After approval 1, even a named Director needs a fresh packet and permissions for the full edit, whether or not graphics are planned.

### Before Edit on a new Mac

Film Me requires study of ten designated works. An authorized person checks the work list, editions and coverage in the project’s private `research/references/README.md` or equivalent records. Use the [research guide](https://github.com/soom-kang/film-me/blob/main/docs/references.md) to interpret those records. The original study sampled pictures and analyzed sound across each work’s timeline.

You may reuse complete research for an unchanged edition. If the records are unavailable, incomplete or out of date, hold Edit until the gap is resolved. The 61 private cards are optional aids. You can proceed without a card once research coverage is confirmed.

## Graphics and scene effects

![The Director submits request q07. The offline renderer makes a transparent graphic for job j01. After local acceptance the Director can place it in a cut.](figures/graphics.svg)

[View full size](figures/graphics.svg) · [HTML source](figures/graphics.html)

“Oh, the light’s on.” The Director wants a lighthouse to blink twice. This example assumes the offline renderer is ready.

1. After the rough cut, the Director adapts the lamp template in `gfx/lamp/index.tsx`, defines the graphic in `edit.json` and submits `requests/q07.json`. The Coordinator relays `q07`.
2. You run `gfx export`. Workshop freezes the source and assigns a distinct job ID, here `j01`. Take only its bundle to a [disposable offline VM](https://github.com/soom-kang/film-me/blob/main/workshop/renderer/README.md). Render TSX with Remotion or HTML with separately prepared HyperFrames. No footage, shared folders, host sockets or network enter the VM.
3. Bring back only the silent, transparent `output.mov` and `receipt.json`. Inspect the art over black and white, then accept it with `gfx accept` if suitable.
4. With `j01` ready, the Director inserts the `job_id` and places the overlay in a cut in `edit.json`. A released range shows the lamp covering a smile. Move it into the sky or omit this optional graphic. If a required effect fails, hold the range for your decision.

Workshop can style captions and compose existing elements locally, including split frames and lettering behind a person. New TSX or HTML runs only in the VM. A changed drawing needs a new request. After preview creation it also needs a new revision. Before another session sees a render with visible custom art, you must watch the entire result locally and personally authorize its release.

## From preview to reuse

Workshop freezes the preview, timeline, edit, masks, tracking and graphics in `private/`. At Master it rechecks permissions and uses the same decisions without running the drawing or tracking again. After approval 2, only the Coordinator may request a save. You can separately choose `catalog draft` and `catalog keep` to save a template stripped of film-specific content. `retire` blocks new use. `revoke` also blocks existing dependent revisions and Masters.

**Still unconfirmed in real production** are Orca isolation and playback, the full VM rendering route, transparent edges, Korean typography, tracking in crowds, render time and memory use. Treat the example as a procedure.

[Workshop commands](https://github.com/soom-kang/film-me/blob/main/workshop/README.md) · [Film Me architecture](https://github.com/soom-kang/film-me/blob/main/docs/architecture.md) · [Film Flow permissions](../skills/film-flow/references/capabilities.md)
