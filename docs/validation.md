# Film Flow validation

Film Flow `v0.2.0` uses workflow v4 by default. Keep existing Runs on their recorded version and owner.

## v0.2.0 release scope

The default is improved v4. The r20 example was added to planning guidance after the two personal trials. The execution scripts and workflow match the tested snapshot. The example itself has no new live efficacy measurement.

Two personal system-account edits of the same silent four-shot brief on Orca 1.4.311 reached local first-cut acceptance. Each included independent creative review and technical and protection checks. Both EDL replays matched the delivered MP4 hashes. One independent AI reviewer compared five anonymized edits using sampled frames, adjacent frames at cuts and ending strips. The reviewer ranked r20 first, tied on points with an earlier edit. No real-time human viewing, calibrated display test or new native CapCut handoff was performed for this comparison.

Both edits missed procedural requirements. The first included unexpected directory enumeration and a prohibited shell input form. The second exposed a diagnostic frame series in tool output. The personal tests did not enforce OS-level confinement. Do not use this release for work requiring a filesystem isolation guarantee. The confined preflight remains blocked.

For synthetic macOS diagnostics only, provide a trusted standalone Orca Node executable via FF_ORCAD_NODE. The script requires a matching pinned digest and an absolute path without symlinks. Run `python3 -I -B scripts/orca_scope.py --workers` from the repository root. The inference stream is simulated. A pass does not authorize private footage.

## v5 experiment

The [experimental workflow](../skills/film-flow/references/experiment.md) is disabled by default. Use the [journal](../skills/film-flow/references/journal.md) for decision replay only. Check actual worker receipts separately. Run `python3 -B -m unittest discover -s tests` with Ruby, FFmpeg and ffprobe. Local tests cover selective loading, inspection reuse, render checks, review routing and restore. They do not certify a live v5 rollout.

## Check the checkout

1. From the full repository root, run `python3 -m unittest discover -s tests` with Python 3.9 or later. The restore tests cover two different clips named `shot.mov`, a new library root, a repeated restore, and a missing clip. On failure the project documents must retain their original bytes.
2. Parse `skills/film-flow/workflow.yaml`, `skills/film-flow/agents/openai.yaml` and [the evaluation cases](../evals/evals.json). Check that the English and Korean quick starts, installed skill and stage reference agree on roles, efforts, handoffs and version routing. Resolve documentation links and the title image.
3. To check the published installer, follow the [project install instructions](../README.md#install) in an empty directory. Compare the installed Codex and Claude Code skill trees to `skills/film-flow/` from the same Git tag, including the v3 resume instructions.
4. The release packager, `python3 scripts/package.py`, reads **committed** skill files and writes `dist/film-flow.zip`, `dist/film-flow.skill` and `dist/package-manifest.json`. Use this check on the intended release commit. Compare `shasum -a 256 dist/film-flow.zip dist/film-flow.skill` with the manifest. An archive from an older commit cannot verify unpublished working-tree changes.

## Exercise the v4 workflow

Use the [evaluation prompts](../evals/evals.json) with synthetic or authorized material. Record the case ID, input and candidate revision, actual observations, open items and the next action. A scenario description or a worker’s ready/done signal leaves its outcome unverified.

| Scenario | Evidence to retain |
| --- | --- |
| Standard creative edit | Verified Astra owner, Run and workspace; actual planner and fresh reviewer sessions; writer sequence, locked editable timeline, identified candidate, final render and corresponding SRT/project/ZIP. |
| Approved repackaging | Prior acceptance, restored editable timeline and media compared to the approved project or a decoded picture/audio comparison of a new render from that project, authorized media, archive checksum and restore result. A new creative change goes through independent review. |
| Protection and caption boundaries | Inspect displayed frames before/after occlusion, re-entry and frame edges. Check actual mosaic pixels and adjacent subjects, including over-masking. Verify cues at both speech boundaries, readable fades, separate editable text and a single visible rendering at overlaps. Keep measured timing and direct observations separate. |
| Post-lock retiming | New source-to-timeline map and lock, affected downstream masks/cues, revised candidate, repeat technical checks. Material changes to rhythm, music, meaning or visual direction require fresh independent review. Record complex correction returns and stop at one per Run. |
| Opus quota | Identify the required stage and actual unavailable quota. Preserve the original Run and pending work while unaffected Codex tasks continue. |
| Concurrent writer or ambiguous launch | Duplicate writing stays blocked while the original writer or CapCut autosave may still hold the library. For an uncertain launch, reconcile the native receipt and ownership before starting another worker. |
| Review independence and playback | Fresh provider session plus new Task/Dispatch. Supply the original request, neutral criteria, candidate ID, media and requested intervals. Keep planner conversation, worker explanations and Sol’s verdict outside the reviewer packet. Record which footage and audio the reviewer actually experienced. |
| Historical resume | Restore the existing Run, version, workspace, owner, assignments and correction allowance. Use the [v3 contract](https://github.com/soom-kang/film-flow/blob/v0.1.0-beta.1/skills/film-flow/SKILL.md) for v3. If the original contract or owner cannot be verified, checkpoint the Run. |

## Verify synthetic media and delivery

- Generate or use a synthetic moving target, occlusion/re-entry, timed speech or known audio markers, and distinct source files with a shared basename. Keep the fixture and reviewed render identifiers. Record frame rate, timebase, first timestamp, duration and streams with `ffprobe`. Decode the actual delivery with `ffmpeg`, extract boundary frames from the final stream and measure its decoded audio. For captioned dialogue, compare cue starts **and ends** to the corresponding audio; synthetic tones alone cannot establish syllable alignment.
- Inspect actual picture at the reported timecodes, verify SRT ordering/range/overlap, record the precise edit when the source timeline changes, and match each deliverable to the accepted candidate. Sampled stills can support discrete picture checks. Continuous pacing, transitions and listening each need direct playback evidence.
- Hash the actual ZIP, extract it to a new local root, and restore without access to the original media paths. Verify both same-name clips resolve to their intended content, the manifest matches the files, and unlicensed assets have documented prerequisites. Repeat the restore and try a missing dependency on a disposable copy.
- Keep separate results for file-level restore, native CapCut opening/playback/editability, actual listening and opening on the receiving Mac. `NOT_RUN` identifies an unattempted check, `BLOCKED` identifies a missing prerequisite, and `FAIL` identifies an observed defect. Record the device, revision and observed outcome for each completed check. An unavailable second Mac leaves its check `NOT_RUN`.
- For a live Orca result retain native Run, Task and Dispatch IDs, actual provider session/model/effort evidence for the owner and workers, writer release order, lock and candidate versions, inspected media, review sessions, correction count, artifact paths and checksums. Mark launch/requested settings as such when runtime evidence is unavailable. Record Opus session count and available usage or time without estimating missing measurements.

## Observed local Run on 2026-12-01

Orca 1.4.284 ran the standard creative route on a six-second synthetic 320×180, 24 fps shot with speech, an occluder and a moving protection target. The Run retained one Astra 6.2 `xhigh` coordinator. The Run binding and all ten native dispatch receipts pointed to the same Orca session, including the resumed editor check and packaging correction. Provider records confirmed the effective models and efforts.

| Check | Observed result |
| --- | --- |
| Routing and independence | Sol `high` prepared the source. Separate provider session records confirmed that Opus 5.5 `high` planned the edit and a fresh Opus 5.5 `high` reviewed C01 with its own Task, Dispatch and review packet. Claude ran twice. |
| Picture Lock | Sol `xhigh` handed back a complete rough cut. Astra verified its 144-frame source map and signed `PL-01` before the Astra `xhigh` precision task. Rough, precision and delivery write intervals were sequential. |
| Candidate review | Sol `xhigh` checked all 144 frames, including fully occluded frames 68–76 and the first two visible columns at frame 77. The plain SRT cue was 1.833–2.792 seconds, and the independent audio check matched the original decoded AAC samples. Opus inspected ordered frames from C01. Astra recorded its disposition of the direction findings and retained C01 for local packaging. |
| Delivery and restore | Sol `xhigh` produced the MP4, SRT and CapCut project ZIP. All 17 payload digests verified on local relocation. The active six-second timeline contained linked source/audio, a switchable mosaic layer and an editable title object. Dialogue was supplied as a standalone SRT. The missing-media check stopped before changing any project document. |
| Native CapCut acceptance | After the Mac was unlocked, CapCut 9.9.0 opened the restored timeline and played the six-second shot. Editing the title wording and undoing it worked. The first ZIP clipped the title. The finishing worker corrected its native scale and position in a separate v2 ZIP and reopened that ZIP. At frame 78 the full title was within one source pixel of the approved bounds on all four edges. The protected target reappeared at frame 77 and the mosaic still covered its visible area at frames 78 and 143. |
| Dialogue boundaries | On a QA copy, CapCut imported the delivered SRT and displayed frames 44–66 at 24 fps. Frames 43 and 67 were blank. Strong speech onset and the measured tail fell inside the cue. A quiet lead-in started about 30 ms before it. CapCut playback and its audio meter were observed. Direct listening to judge the first and last syllables and a receiving-Mac test remain open. |

Candidate MP4 SHA-256 `c3f626c32f281f438bbf6c6caf794b0188c6716a3228d7575f6e8d770103f293`. Original ZIP SHA-256 `52b577d14edaa9c509e424fdef0a485f34b6aaea1767be226e0c7d070d9b1f43`. Verified v2 ZIP SHA-256 `5b41d96cb2670385ffabbd43afbeb8f50415c311d18477a0a45aed0d2a97faf9`. Both archives contain the same reference MP4 and standalone SRT.

The receiving procedure used the folder shown in CapCut Settings. The editor opened the rebound draft from its Home card. For this 320×180 fixture, a 51% title scale and the native position X = −1, Y = 144 placed the full title within one pixel of the approved frame at 3.250 seconds. Calibrate each project against its own reference. The ZIP digests above identify the two **video project** packages. Release downloads for the installable skill have their own `package-manifest.json`. [Restore procedure](../skills/film-flow/references/mac-handoff.md#restore-a-folder-draft-in-capcut-desktop-990)

## Historical release evidence

Before publishing `v0.1.0-beta.1` on 2026-11-30, a project install from the v3 tag produced byte-identical copies of its seven installable files for Codex and Claude Code. Both restore tests passed. Checks also covered the model settings, documentation links and title image at 360 pixels wide. A new four-role Orca edit and native playback on a second Mac were untested for that release. These results apply to workflow v3.
