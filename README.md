![Film Flow wordmark and a strip of film showing successive shots of the sea](docs/assets/film-flow-title.jpg)

[English](README.md) · [한국어](README.ko.md)

# Film Flow

## Film Flow v0.3.0-beta.1

Download the [beta release](https://github.com/soom-kang/film-flow/releases/tag/v0.3.0-beta.1) and use the attached `.skill` or `.zip`. They contain identical files. In the beta, new creative edits default to Balanced. Use `/film-flow --mode quality-first` to compare two renders of one core scene. Existing Runs retain their original version and owner.

The source checkout (including GitHub's source archives) keeps v4 as the default. Run `python3 scripts/package.py --beta` to build the beta assets locally. Follow the [runtime checks](skills/film-flow/references/local-checks.md#v6) on macOS arm64 with an isolated Python 3.14 environment. Media sharing, paid calls and publishing require separate authorization.

Edit a video in one Orca Run and hand another editor a playable film and an editable CapCut project. In workflow v4, a Codex Astra 6.2 `xhigh` coordinator owns the Run. Opus sets the creative direction and a fresh Opus session reviews the final candidate. Codex edits the timeline, checks the render and prepares the delivery.

## Local checks for v4

This checkout adds [dispatch, cut and protection checks](skills/film-flow/references/local-checks.md) to existing roles. Use only the sections relevant to the current edit. The r15 and r20 examples are for travel planning. Keep them out of independent review. Folder-confined jobs remain blocked because worker isolation is unverified. A system login does not enforce filesystem boundaries.

## Local v5 experiment

The default workflow and tagged installer below remain v4. This checkout includes an [opt-in experiment](skills/film-flow/references/experiment.md) for explicitly approved new requests on a matching project or fixture. The [journal](skills/film-flow/references/journal.md) replays coordinator decisions. Verify actual Orca and editor evidence separately. See [validation scope](docs/validation.md#v5-experiment).

## Install

Use Node.js 22.20.0 or later and Git. To install workflow v4 for both Codex and Claude Code across projects, run the tagged installer command below. Back up local changes to an existing skill before updating.

```sh
npx skills@1.7.2 add https://github.com/soom-kang/film-flow/tree/v0.2.0 \
  --global --skill film-flow --agent codex claude-code --copy
```

To install only in the current media project, run this from its root.

```sh
npx skills@1.7.2 add https://github.com/soom-kang/film-flow/tree/v0.2.0 \
  --skill film-flow --agent codex claude-code --copy
```

For a manual install, verify `film-flow.zip` against the SHA-256 in `package-manifest.json`, extract it, and copy the inner `film-flow/` directory into your agent’s skills directory. The `.skill` download contains the same bytes. [Release downloads](https://github.com/soom-kang/film-flow/releases/tag/v0.2.0)

Resume an existing Run with its recorded version, owner, workspace and remaining correction allowance. The v4 installation includes the previous workflow contract. [v3 resume instructions](skills/film-flow/references/legacy/v3/contract.md)

## Start an edit

1. Open the media project in Orca with orchestration enabled. Confirm the required models and efforts, media permissions, a writable delivery folder and local editing tools. CapCut Desktop is needed for native editor checks.
2. In the selected project’s **Codex Astra 6.2 `xhigh`** session, give the source paths, intended audience, format and any subjects to protect:

   ```text
   /film-flow Cut footage/interview.mov into a 30-second vertical interview.
   Use animated text for the opening line. Mosaic the passerby when they
   return to frame. Deliver the final video, plain dialogue SRT and an
   editable CapCut ZIP for a second Mac in delivery/.
   ```

3. The coordinator records the Run ID. Use it to resume in the owning session. A worker with an active Task/Dispatch follows its packet. A question about the command or an example leaves the Run list unchanged.

| Work | Model and effort | Accepted handoff |
| --- | --- | --- |
| Prepare sources | Sol 6.2 · high | Editable sources, frame rate and timebase, protected segments and media permissions |
| Plan | Opus 5.5 · high, xhigh for complex direction | Scene intent, rhythm, music, B-roll and caption treatment |
| Rough cut | Sol 6.2 · xhigh | Playable full cut and editable timeline. Astra can assign complex retiming or sequences to a separate Astra worker before lock. |
| Picture Lock and precision | Astra 6.2 · xhigh | Coordinator locks a revision. A separate worker aligns masks, animated text and plain dialogue cues to that revision. |
| Technical review | Sol 6.2 · xhigh | Candidate ID, render measurements and direct checks at mask, speech and audio boundaries. A different Sol session checks a high-risk candidate Sol helped refine. |
| Independent creative review | Fresh Opus 5.5 · high, xhigh for complex direction or conflicting judgments | Read-only, timecoded findings from the identified candidate’s picture and sound |
| Finish and deliver | Sol 6.2 · xhigh, Astra coordinator accepts | Approved render, plain SRT, editable CapCut project, transfer ZIP, checksums and open items |

A new creative edit normally uses Opus twice. If an approved brief fully covers the edit, reuse it and retain the independent review. Repackaging can use Codex alone when unchanged approved picture and sound are demonstrated. If a required Opus session is unavailable, checkpoint that stage in the same Run.

Only one writer may edit the timeline, shared media or CapCut library, including autosaves. After Picture Lock, retiming, reframing and speech edits require a new lock and fresh checks of affected material. The coordinator can return complex precision changes once per Run. A material change to story, rhythm, music or visual intent requires independent review of the revised candidate. Open issues appear with timecodes, remaining work and the next prompt.

## Hand off to another Mac

The delivery ZIP contains the editable project, authorized media, reference render, plain dialogue SRT, checksums and recipient instructions. For a readable folder draft, verify the ZIP, copy the draft into the local projects folder shown in CapCut Settings, then rebind its media there. Open the project from CapCut Home. This procedure was tested on one Mac with CapCut Desktop 9.9.0. [Step-by-step restore](skills/film-flow/references/mac-handoff.md#restore-a-folder-draft-in-capcut-desktop-990) · [Native editor verification](docs/validation.md#observed-local-run-on-2026-12-01)

## Documentation

- [Workflow and model settings](skills/film-flow/workflow.yaml)
- [Editorial responsibilities and acceptance checks](skills/film-flow/references/stages.md)
- [Validation and evidence requirements](docs/validation.md)
- [Changelog](CHANGELOG.md) · [MIT license](skills/film-flow/LICENSE)
