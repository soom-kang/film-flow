![Film Flow wordmark and a strip of film showing successive shots of the sea](docs/assets/film-flow-title.jpg)

[English](README.md) · [한국어](README.ko.md)

# Film Flow

Edit a video in one Orca Run, from the first cut to a CapCut project another editor can reopen. Bring the footage and an editing brief. Film Flow assigns the creative cut, precision work and final delivery to named Claude and Codex sessions, with one editor writing at a time.

## Install

Use Node.js 22.20.0 or later and Git. This installs the tagged skill for all projects. Back up any locally modified copy before updating.

```sh
npx skills@1.7.2 add https://github.com/soom-kang/film-flow/tree/v0.1.0-beta.1 \
  --global --skill film-flow --agent codex claude-code --copy
```

For a project install, run the command in the project directory and omit `--global`. For a manual install, extract `film-flow.zip` and copy its inner `film-flow/` directory into the desired skills directory, such as `~/.claude/skills/`. The [release](https://github.com/soom-kang/film-flow/releases/tag/v0.1.0-beta.1) includes the same archive as `.skill` and a SHA-256 manifest.

## Start an edit

1. Open the media project in Orca. Use an installation with orchestration, access to the listed Claude and Codex models and efforts, local editing and rendering tools, and CapCut Desktop for final review. Confirm that all sessions can read the footage and write to the delivery folder.
2. Start a Claude Opus 5.5 coordinator chat at `xhigh`. Give it the source paths, audience, delivery format and any subjects to protect. For example:

   ```text
   /film-flow Cut footage/interview.mov into a 30-second vertical interview.
   Use animated text for the opening line. Mosaic the passerby when they
   return to frame. Deliver the final video, plain dialogue SRT and an
   editable CapCut ZIP for a second Mac in delivery/.
   ```

3. Read Sol's delivery review for output paths, checked timecodes, remaining work and a next prompt. If interrupted, resume with the original Run ID.

| Stage | Model and effort | Handoff |
| --- | --- | --- |
| Plan | Claude Opus 5.5 · `xhigh` | Scene brief, pacing, protected subjects and acceptance criteria |
| Rough cut | Claude Opus 5.5 · `medium` | Full playable cut with B-roll, music, transitions and styled captions |
| Precision edit | Codex Astra 6.2 · `xhigh` | Refined effects, tracked blur or mosaic, plain dialogue cues checked against both speech boundaries |
| Review and delivery | Codex Sol 6.2 · `xhigh` | Final video, SRT, editable CapCut project, Mac transfer ZIP and review notes |

Sol can send one set of complex changes back to Astra with timecodes. After the fixes, Sol checks the revised timeline and rebuilds the deliverables from it. Publishing footage or uploading a delivery requires the user's approval.

## Hand off to another Mac

The delivery ZIP contains the editable project, authorized media, reference render, SRT, checksums and instructions for reopening the project. The review records whether the archive restored under a new path and whether a second Mac actually opened it in CapCut. Check the project's media links, audio, editable text and masks before treating a handoff as complete. [Mac handoff instructions](skills/film-flow/references/mac-handoff.md)

## Documentation

- [Workflow and model settings](skills/film-flow/workflow.yaml)
- [Editorial responsibilities and acceptance checks](skills/film-flow/references/stages.md)
- [Release checks and their scope](docs/validation.md)
- [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
