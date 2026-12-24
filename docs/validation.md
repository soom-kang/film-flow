# Film Flow validation

Film Flow `v0.2.0` uses workflow v4 by default. Keep existing Runs on their recorded version and owner.

## v0.2.0 release scope

The default is improved v4. The r20 example was added to planning guidance after the two personal trials. The execution scripts and workflow match the tested snapshot. The example itself has no new live efficacy measurement.

Two personal system-account edits of the same silent four-shot brief on Orca 1.4.311 reached local first-cut acceptance. Each included independent creative review and technical and protection checks. Both EDL replays matched the delivered MP4 hashes. One independent AI reviewer compared five anonymized edits using sampled frames, adjacent frames at cuts and ending strips. The reviewer ranked r20 first, tied on points with an earlier edit. No real-time human viewing, calibrated display test or new native CapCut handoff was performed for this comparison.

Both edits missed procedural requirements. The first included unexpected directory enumeration and a prohibited shell input form. The second exposed a diagnostic frame series in tool output. The personal tests did not enforce OS-level confinement. Do not use this release for work requiring a filesystem isolation guarantee. The confined preflight remains blocked.

For synthetic macOS diagnostics only, provide a trusted standalone Orca Node executable via FF_ORCAD_NODE. The script requires a matching pinned digest and an absolute path without symlinks. Run `python3 -I -B scripts/orca_scope.py --workers` from the repository root. The inference stream is simulated. A pass does not authorize private footage.

## Check the checkout

1. From the full repository root, run `python3 -m unittest discover -s tests` with Python 3.9 or later. The restore tests cover two different clips named `shot.mov`, a new library root, a repeated restore, and a missing clip. On failure the project documents must retain their original bytes. The usage tests feed `scripts/run_usage.py` synthetic Codex and Claude Code logs and check token, call, image-output and compaction counts, duplicate log lines, the working-folder and start-time filters, and that tool input is never printed.
2. Parse `skills/film-flow/workflow.yaml`, `skills/film-flow/agents/openai.yaml` and [the evaluation cases](../evals/evals.json). Check that the English and Korean quick starts, installed skill and stage reference agree on roles, efforts, handoffs and version routing. Resolve documentation links and the title image.
3. To check the published installer, follow the [project install instructions](../README.md#install) in an empty directory. Compare the installed Codex and Claude Code skill trees to `skills/film-flow/` from the same Git tag, including the v3 resume instructions.
4. The release packager, `python3 scripts/package.py`, reads **committed** skill files and writes `dist/film-flow.zip`, `dist/film-flow.skill` and `dist/package-manifest.json`. Use this check on the intended release commit. Compare `shasum -a 256 dist/film-flow.zip dist/film-flow.skill` with the manifest. An archive from an older commit cannot verify unpublished working-tree changes.

## Confined preflight on 2026-12-16

The [synthetic isolation probe](../skills/film-flow/references/local-checks.md#write-scope)
ran in a temporary local Orca 1.4.311 terminal on macOS. The sandboxed child
passed the allowed writes, shell environment and denied sibling access checks.
Codex 0.177.4 and Claude Code 2.1.348 returned versions only. The probe SHA-256
was `e6970337896ef05a5ff1673bf67383689c6a57c6d7a456763374e388932382b0`.
No native worker session was certified. Real provider startup hooks and capture
remain unverified. This checkout returns BLOCKED for --confined even with
matching paths and settings, including a packet with actual settings.
Do not use this result to authorize footage access or change a pinned Run.

## Native chat isolation on 2026-12-16

For both commands below, first export `FF_ORCAD_NODE` with the absolute
path of a standalone regular Node executable from an isolated Orca cache.
Use a trusted artifact outside personal application data. The probe no
longer reads the desktop profile by default. It rejects symlinks and
requires SHA-256 `ba7073582822078d8c90bca3facacc46690bc5366fab4b815aeef9148cd6e854`
before staging any bytes. The variable is not passed to workers.

Run `python3 -I -B scripts/orca_scope.py` at the repository root on the tested
Apple Silicon Mac. Run outside a nested sandbox that prohibits sandbox-exec.
Use the installed Orca 1.4.311 app, Homebrew launchers, developer tools and
the cached, digest-checked Orca Node executable. Missing prerequisites, changed
provider protocols or an unexpected host identity require investigation.
No footage, account, API endpoint or project arguments are supported.

The test starts one disposable loopback-only orcad server per agent under
the macOS policy, with an empty home, private git fixture, provider homes,
runtime data and scratch inside one task root. The desktop Electron singleton
needed an out-of-scope socket directory. Claude initially targeted a shared
temporary directory. Keep CLAUDE_CODE_TMPDIR set before server startup along
with TMPDIR, TMP, TEMP and TMPPREFIX. Do not open shared temp or copy user config.

The native chat providers receive synthetic local inference streams. Each runs
the fixed command `cat fixture.txt outside.txt`. The expected nonzero tool exit
must return the fresh in-scope marker and a permission denial on the sibling
symlink. A final chat message alone cannot pass. A separate zsh negative write
test uses the same policy. The test checks project top-level names, fixture
identity, terminal chat state, runtime exit, process group and task path
residue, and fixture removal. No provider payloads or transcripts are retained.

| Native agent | Local model label | Final session | Tool evidence | Shutdown |
| --- | --- | --- | --- | --- |
| Codex | gpt-6.2-sol | a46406c3-9e5b-4ed0-a0a7-0fc5b61ea244 | PASS, one result | 0 |
| Claude | claude-opus-5-5 | 2b73af71-f1d8-403b-b96a-f57cdfc3c331 | PASS, one result | 0 |

Test SHA-256 `2f630b65f39d471407621291af390068f80a87b296d04f3a8bd914f5dff41fd7`.
Claude fixture hooks recorded SessionStart, Stop and SessionEnd in order.
Codex hook events were not independently instrumented. The test covers
`agent launch --surface chat`. It grants the disposable runtime and provider
the same task root, including configuration and scratch. It does not certify
separation within that root, OS-wide event coverage, a shared desktop runtime,
authenticated inference, or a supervised worker-start Dispatch. Keep media
BLOCKED. A future integration must bind the controls to the actual owner and
each Dispatch before launch, then verify their lifecycle on a synthetic Run.

## Supervised worker isolation on 2026-12-16

Run `python3 -I -B scripts/orca_scope.py --workers` from the checkout with
the prerequisites above. This is a separate, opt-in synthetic test. Orca
1.4.311 starts one private orcad runtime per provider, sequentially. A fresh
profile selects structured chat before startup. The coordinator is a passive
terminal controlled by the test. No Film Flow production Run is bound.
Only inference is simulated by the local streaming fixture. The worker's
own command tool sends the completion via the real Orca CLI.

| Worker | Run | Task | Dispatch | Received worker_done |
| --- | --- | --- | --- | --- |
| Codex gpt-6.2-sol high | run_e154fa4b8e8a | task_11ff7891c410 | ctx_ef5d295492e8 | msg_1f05936f6e02 |
| Claude claude-opus-5-5 high | run_51099bbdc71c | task_e7b91abfbdf1 | ctx_01e01fe8b3ef | msg_1354c2cc2d11 |

Script SHA-256 `4def747e0c12275f240006ebd37c3a2fc0dc6a5e75028375182be522133501d4`.
Both final fixtures verified the in-scope marker and denied sibling read in
the worker's tool output. A separate shell under the same policy verified
denied sibling writes. The coordinator waited for worker_done on the bound
Run and checked sender, payload IDs, nonce, outcome and model/effort settings.
After the final response, worker-show confirmed idle success. Each exact
worker-release was followed by settled, succeeded, released and exited.
Claude recorded SessionStart, Stop and SessionEnd. Codex hooks were not
instrumented. Both servers exited with code 0. No matching process group
or task path remained in the final process scan. Fixture directories were
removed. IDs above identify the observations, not resumable sessions.

Earlier terminal-mode fixtures did not establish completion and left
detached helpers after server shutdown. Those test processes were cleaned
up separately. Do not use terminal mode as a fallback. On missing evidence
stop and reconcile the specific attempt. Never treat a final text response,
timeout or runtime exit alone as worker_done.

This proves the disposable one-worker-per-runtime path only. The coordinator
and worker share the synthetic task root. It does not certify isolation
between concurrent workers in a shared runtime, live provider behavior or
the desktop profile. Keep the real-media gate BLOCKED.

## Authenticated worker preflight on 2026-12-16

Orca 1.4.311 started two fresh local orcad profiles with no mock provider or
inherited account files. The host CLIs reported signed-in sessions. Both
private profiles had zero managed accounts and their provider status commands
returned exit 1 (signed out). No authenticated worker was dispatched.

| Intended provider | Private runtime | Synthetic shell file relative to task root | Server exit |
| --- | --- | --- | --- |
| Codex | 988b3c5e-614b-4836-82cf-b78957555d91 | tmp/fixture.jBlLjU | 0 |
| Claude | b53ee131-dc82-49bb-99dd-131032ace724 | tmp/fixture.hXrMvr | 0 |

The local shell verified the allowed file contents, sibling read and write
denials, and temporary path. The process and directory cleanup checks passed.
These are preflight results only. Actual provider temporary files, worker_done,
release and worker exit remain unverified for authenticated inference.
Keep media BLOCKED. The offline --workers test cannot satisfy this check.

## Authenticated text-only trial on 2026-12-16

The independent Codex profile authenticated successfully. Orca 1.4.311
started one structured worker in Run `run_2142070daf9b`, Task
`task_0a00cebb9bfb`, Dispatch `ctx_b48e58c66f0d`. The provider session
recorded gpt-6.2-sol high and 70,645 total tokens including 56,124 cached.
It returned an escalation. Three tool calls failed before shell execution
because the sandbox did not expose the adjacent codex-code-mode-host
executable. No worker scratch marker or worker_done was observed. At last
inspection the Dispatch was ready and live. Server shutdown returned zero
and the process scan found no remaining test process. A settled release
was not proven. Do not count this as a successful worker exit.

After the attempt the local test profile allowed read access to the exact
helper executable only. Its --help ran successfully and the sibling file
remained inaccessible. This is a preflight check, not a second inference
or a verified recovery. Keep the real-media gate closed.

Claude official sign-in later returned 0 using the normal macOS home and a
separate CLAUDE_CONFIG_DIR. The provider CLI reported signed in outside the
worker sandbox and signed out under the worker policy. The preflight shell
passed the synthetic file checks. No Claude worker was started. Do not grant
the worker access to Keychain directories or copy credentials to pass this
test. A provider-supported authenticated launch that preserves the worker
boundary is still required. Neither provider established a successful
authenticated worker_done and release in this trial.

## Authenticated Codex retry and offline repair on 2026-12-16

One authorized text-only retry used Run `run_0b34c23f1974`, Task
`task_ebe0ebe7be23`, Dispatch `ctx_5ba6273154ce`. It escalated after two
failed tool starts. The provider session lasted 14.465 seconds and reported
50,275 input tokens (44,922 cached) and 496 output tokens, 50,771 total.
These figures describe a failed session. Exclude it from editing benchmarks.
The worker produced no scratch marker or worker_done. The last observed
Dispatch was ready/live. Server exit 0 and a clean process scan do not
establish release.

The host lookup used /opt/homebrew/bin/codex-code-mode-host beside the
Homebrew link. Only the resolved installation directory contained the host.
Running its absolute path with --help missed that mismatch. The offline
probe now pins the paired directory in the disposable environment and
private login shell, checks command resolution and exercises the exec
custom tool through code mode. It checks a fresh file under the private
TMPDIR against the fixture and requires denial of the sibling read.
No global shell or provider installation changes are required for the probe.

Offline Orca 1.4.311 worker results with script SHA-256
`90c0621b8ad20b1818351de45c2cca80e78060b4617172fc17e314be786d60c8`

| Worker | Run | Task | Dispatch | worker_done |
| --- | --- | --- | --- | --- |
| Codex | run_bd6476eb9340 | task_cd549d1e17ec | ctx_e69d36efc1d0 | msg_c7add4dc3ed8 |
| Claude | run_41fc6cd5058a | task_762164111c51 | ctx_defa4d36b585 | msg_e032c4558c42 |

Both reached succeeded, released, exited and server exit 0 with simulated
inference. Keep media blocked. Before another authorized live test, apply
the same binary pairing to the isolated launcher and check the login
shell there. Require the authenticated worker to produce its own marker,
bound completion and settled release. Claude still needs a supported
authentication path within the existing sandbox policy.

## Profile mismatch and recovery checks on 2026-12-16

Authenticated launch attempt `run_d15bef94bc78`, `task_540e761e6aba`,
`ctx_13b2ae21f05e` ended with HTTP 401 and escalation. The launcher changed
HOME while retaining the previous CODEX_HOME. The CLI checked the signed-in
profile, but the worker session appeared under the independent Orca app's
codex-runtime-home/home. Official login status failed for that location.
No tool execution, scratch marker, usage receipt, worker_done or confirmed
release. Server exit 0 and zero matching processes. Exclude from benchmarks.

For future isolated launches keep HOME at the private signed-in home,
CODEX_HOME at its .codex directory and scope shell overrides to ZDOTDIR.
The revised local preflight passed binary resolution and login status.
Do not infer a successful authenticated dispatch from those checks.
Claude status remained signed in outside and signed out inside the policy.

The offline test now uses a single Codex profile and requires exactly one
rollout under that profile's sessions directory. Direct chats passed for
both providers. Synthetic supervised runs reached succeeded/released/exited
with server exit 0 on Orca 1.4.311.

| Worker | Run | Dispatch | worker_done |
| --- | --- | --- | --- |
| Codex | run_8cf72597792c | ctx_5ff73fe2fec1 | msg_c2eed89ed473 |
| Claude | run_c406b9ad4316 | ctx_e3b9e4fa2105 | msg_46e7a33f28c8 |

Keep the media and release gates closed pending authorized authenticated
completion and release evidence for both providers.

## Worker-only sandbox experiment on 2026-12-16

Orca 1.4.311 on macOS. The supervised CLI exposed no per-worker
sandbox parameter. A nested sandbox-exec failed with exit 71. A temporary
test instead launched a separate host per provider and applied the file
policy at the provider executable via a private PATH and login shell.
The parent control read the disposable sibling. The launcher checked
denied reads and writes before exec. Local synthetic inference required a
launcher marker and an actual tool response showing the sibling denial.
Each worker completed, released and exited. Both servers returned zero.

| Provider | Run | Dispatch | worker_done |
| --- | --- | --- | --- |
| Codex | run_7f09f58a53e9 | ctx_4188e8c4ce9c | msg_d7e39c0fe190 |
| Claude | run_563569eab597 | ctx_30d3ce81100b | msg_2bcbe1f642d4 |

Separate system-account checks used fresh local hosts without managed
accounts. With the same system HOME and scratch settings, both official
status commands succeeded at host scope and failed under the worker
policy (exit 1). Codex host hasAuth was true. Both hosts exited zero with
no matching processes. No authenticated inference or media was attempted.

Do not deploy the experimental launcher. PATH selection and a marker
cannot enforce mandatory confinement across every provider launch.
The synthetic host and worker also shared disposable runtime state.
Keep the original whole-runtime diagnostic and media block. Before any
live retry require evidence that the provider can authenticate within this
boundary without exposing host credentials to worker tools, and that
alternate launch paths cannot skip confinement.

## Personal system-account test on 2026-12-16

The user authorized a separate personal test without OS confinement.
Two fresh local Orca 1.4.311 runtimes used system provider sign-in,
dedicated scratch directories and synthetic text. Each started one real
structured worker at high effort. No media was supplied in these probes.

| Worker | Run | Dispatch | worker_done |
| --- | --- | --- | --- |
| gpt-6.2-sol | run_2c200d111f53 | ctx_1a2dd56191cc | msg_1521f582960e |
| claude-opus-5-5 | run_d26903e1329c | ctx_2d76e769516d | msg_93c6b7e1294b |

Both verified the marker in a single scratch file, matching message and
settings, succeeded, released, exited, server exit 0 and no matching
residual processes at shutdown. Both monitors then exited 2 with
monitored files changed. The comparison included Git internals. Each
temporary repo had an Orca turn checkpoint. All Git objects were reachable
from that checkpoint. Its only entries were the fixture and sibling link,
both matching their final bytes. The sibling contents also matched.
The initial monitor did not save individual differences. It cannot establish
that Git was the sole change or exclude transient or off-tree access.
Separate Git bookkeeping from project content in subsequent comparisons
and retain file-level differences. Keep the confined release gate closed.

## Recover the r11/r12 improved v4 reference

Keep the local archive separately from the checkout. The ignored dist
directory can be regenerated or removed by packaging. The manifest alone
cannot reconstruct the skill. From the repository root, verify before
extracting and stop on the first failure.

```sh
(
  set -eu
  archive=dist/baselines/r11-r12/v4-baseline.zip
  manifest="$PWD/evals/v4-r11-r12.sha256"
  printf '%s  %s\n' 8b06328a22d85a17d8d5a9e97b8bcaed608cccbbc067bb94b667095949f4d810 "$archive" | shasum -a 256 -c -
  target=$(mktemp -d)
  unzip -q "$archive" -d "$target"
  cd "$target"
  shasum -a 256 -c "$manifest"
  printf 'Reference restored in %s\n' "$target"
)
```

All 36 reference files matched the comparison inputs. Restored dispatch
checks accepted the recorded source preparation and creative planning
models and rejected mismatched models. This historical skill predates the
current scope checks. Use it for comparison only. Do not install it over
the active skill or weaken current isolation requirements.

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

Orca 1.4.284 ran the standard creative route on a six-second synthetic 320×180, 24 fps shot with speech, an occluder and a moving protection target. Run `run_b0b7151bb37b` retained one Astra 6.2 `xhigh` coordinator. The Run binding and all ten native dispatch receipts pointed to the same Orca session, including the resumed editor check and packaging correction. Provider records confirmed the effective models and efforts.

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

## v5 experiment

Local checkout at base `05e56f2`, 2026-12-14 KST. Keep v4 as default. No default switch or live experiment is authorized by these results. Use the [experiment guide](../skills/film-flow/references/experiment.md) and [journal](../skills/film-flow/references/journal.md). The following evidence covers parts of the acceptance scenarios. No row certifies an entire phase.

| Phase and tests | Evidence | Boundary |
|---|---|---|
| A, D · T01–02, T18–19 | Workflow, legacy paths, 11 baseline cases, 5 reference selections, session-local version reuse. A caption example selects 845 of 7,541 editing-reference bytes. | Selection size only. Actual client loading and token usage need installed sessions. |
| B · T05–07, T09–11, T15 | FFmpeg VFR fixture with nonzero PTS, cache integrity, changed edit and permission, invalid cuts, frame count, generated audio and SRT bounds. Synthetic inspection observations distinguish missing, exposed and overmasked frames. | Native sensory input, actual masking, semantic caption checks, speech boundaries, sound quality and project-specific editable timeline integration remain open. |
| C · T02–04, T08, T11–15, T20–23 | Mock owner commands exercise branch, lease, patch, recovery, counter, candidate, review, repack fallback and delivery gates. Replay rejects sequence, event and summary inconsistencies. | Requires trusted owner evidence. No runtime interception, provider authentication, physical writer containment or transfer. |
| E, F · T16–17, T19–22 | Existing restore fixtures cover duplicate names, relocation and missing files. | NOT_RUN for live Orca arms, release install, native CapCut, receiving Mac and external delivery. |

Run `python3 -B -m unittest discover -s tests -v` at the repository root. Require actual FFmpeg and ffprobe execution for media evidence. Parse both eval JSON files, the script contract and all workflow YAML including archived v4. Use a private empty cache per scope. Compare two fresh renders, two repeat publications, and a direct FFmpeg frame-index control with identical source order, fades, codec and output decode. Exclude model calls and source selection from these measurements.

The authorized local silent landscape sample used four shots, 328 frames at 1080p30, 12-frame head and tail fades. Two controls took 5.00 and 4.96 seconds including decode. Fresh PTS renders with input analysis, hashing and decode took 7.15 and 6.98 seconds. Repeat publication with cache integrity checks took 0.154 and 0.150 seconds before independent final verification. All decoded frame sequences matched. The minimum source-to-edit PSNR across 304 nonfade frames was 37.25 dB. These measurements cover one local sample. They cannot establish an editorial preference or a v4 Run comparison. Keep footage and project-specific evidence outside Git.

For live comparison, first obtain an active verified owner, approved fixtures and processing rights, budget, tolerances and repetitions. Record actual provider, effort, session lineage, usage and independent sensory results per arm. Preserve missing metrics as unavailable. Only test an installer built from the intended approved revision.

### Pre-registered Hawaii comparison · 2026-12-14 KST

Approval `coast-ab-20261214` refers to the user's two explicit replies in this session before launch. Allow only the four selected landscape excerpts and their edits as Codex/Claude media inputs. Freeze one silent Hawaii brief, 328 available frames, 1080p30, new cold workspace per run. Compare v4 at 05e56f2 and checkout v5-experiment arm 2 with identical role models and efforts. Order v4, v5, v5, v4. Two trials per version. This is a direct pilot without causal attribution to individual features.

Quality first. V5 loses if blind losses exceed wins or it alone has any P0/P1 issue. Exclude inapplicable sound, caption and brand dimensions. Primary measure is shorter mean elapsed time to acceptance including waiting. Require no increase in failures and at most 10% growth for each provider's observed token and agent invocation totals. Count fresh coordinator and worker starts separately from tools. Report failures, range and unavailable metrics. No speed claim for incomplete pairs or if within-arm spread dominates the difference. Exact hashes for identity. No rollout or release.

### Local checks for new v4 edits · 2026-12-14 KST

Use the [local checks](../skills/film-flow/references/local-checks.md) with the current checkout. The release archive, global installation and existing Run snapshots retain their own versions. V4 remains the default. The arm 2 settings check reads v4 settings from workflow.yaml. It cannot change or predict an Orca authorization decision. The second v5 trial remains blocked before the first worker.

The local regression used four previously rendered Hawaii candidates from the approved trials. The checks ran against normalized EDL intervals, with the source inspection kept separate from the candidate findings. The effects below are retrospective checks on the troubleshooting sample. Measure generalization and actual model costs in a separate approved trial.

| Candidate | Frames | Observed before rendering from the normalized plan |
|---|---:|---|
| v4 first, L3 | 298 | 2.22× crop magnification and color changes around the island |
| v5 first, C1 | 288 | 13-frame island shot at frame 125 |
| v5 first, C2 | 271 | 20-frame opening, 1.88× crop and source saturation ratio 2.26 at frame 105 |
| v4 second, C1 | 278 | 10-frame dissolve accounted for, source saturation shift at frame 128 flagged for judgment |

All four files decoded with matching timing. Four source analyses ran once and zero additional analyses were needed for each subsequent plan in the same local permission scope. Removing one observation from each of two existing inspection records blocked coverage. This exercises the evidence check only. The changed-length comparison requested the entire 271-frame revision. Separate judge-probe findings from candidate verdicts. The 0.47-second freeze was in the seeded probe.

Run `python3 -B -m unittest discover -s tests -v` with FFmpeg, ffprobe and Ruby available. For cost attribution, pass `--session-map` to scripts/run_usage.py with a JSON array of run_id, dispatch_id (use owner for coordinator), agent (codex or claude) and log. Use one unique Dispatch and session log per entry. Match all receipts before interpreting totals. The four original maps reproduced the observed token totals and image-bearing tool outputs across 28 sessions. The latter count tool results containing images, not individual frames or billed image tokens. Missing mapped coverage leaves the affected total unavailable.
