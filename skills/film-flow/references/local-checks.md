# Local checks for new edits

Use existing roles and separate private evidence directories. Run commands from the selected Skill. Use verified local files and owner-authored JSON. None of these tools grants permission, starts a worker or issues acceptance.

## Dispatch

Use `ruby scripts/dispatch_check.rb request.json` with the existing Ruby YAML reader. Compare directly with workflow.yaml when unavailable. Record the selected snapshot digest on the Run. Existing Runs keep their pinned revision.

```json
{"version":4,"role":"source_preparation","requested":{"provider":"codex","model":"gpt-6.2-sol","effort":"high"}}
```

Use the workflow role name. Add complex=true only for a role with complex_effort. For experiment arms 0', 1a, 1b and 2 set version to "v5-experiment" and include arm, target and approval (ref, arm, target) from the verified grant. These arms inherit v4. Model-change arms require separate review. Record expected settings and attach the exact scope and approval to the native request. Recheck with actual (same shape as requested) from the receipt. MATCH only verifies configuration consistency. A denial, mismatch, unknown runtime identity or missing authority keeps the gate open. Never circumvent approval or substitute a model.

## Write scope

For new confined work, use synthetic input only before any media access. The current Orca 1.4.311 native worker launch has no verified pre-start isolation binding here. **Do not start the Run or dispatch.** A worker prompt or shell export arrives too late for startup hooks and command capture.

1. In a disposable local Orca terminal run `/usr/bin/ruby --disable-gems scripts/isolation_probe.rb` from this Skill on macOS. The fixed diagnostic creates a private fixture under /private/tmp, sets a clean environment including TMPPREFIX and a separate Codex home before starting a sandboxed child, and removes its own fixture on exit. It accepts no inputs. Expect PASS for the probe only. Errors, missing tools or unsupported host controls mean BLOCKED. Never retry without isolation.
2. Check the target Orca version and launch mechanism. Record the probe result with the host and CLI versions. The child exercises simulated hook/capture, zsh temp creation, nested writes, sibling metadata, reads, enumeration, writes, symlink escapes and both CLI version commands. It cannot certify the parent terminal, a native provider session, or actual hooks. No model calls or credentials are needed.
3. Validate a synthetic assignment as below. With --confined, valid paths still return exit 2, paths MATCH and media BLOCKED before launch. No packet assertion can grant access. Without the flag the path diagnostic alone cannot authorize a launch. Never add actual to a preflight request.
4. To lift this hold a reviewed integration must enforce the boundary before the owner and every worker starts, bind it to the actual host, launch mode, role, task and scratch pin, and pass a media-free native session test for both providers. Verify real startup hooks, capture, child processes, allowed outputs and denied sibling access through teardown. Require independent enforcement evidence and reject missing, changed or stale bindings. Keep current Runs on their pinned revision.

For the repository-only supervised diagnostic run `python3 -I -B scripts/orca_scope.py --workers` at the Film Flow checkout root on the supported Mac. Omit --workers for direct chat only. See docs/validation.md in that checkout. Use one disposable orcad profile per synthetic worker with simulated inference. Require the bound worker_done and confirmed release and exit for each Dispatch. Stop on a missing receipt, unsupported mode or leftover process. A diagnostic PASS still returns media BLOCKED. Set CLAUDE_CODE_TMPDIR before the provider starts. Shell-only overrides do not cover provider capture.

For the path check, the owner precreates one disjoint task directory inside the authorized Run root and a fresh private scratch child (mode 0700). Keep receipts and scratch separate from immutable inputs and delivery. Use canonical absolute paths from the authorized project. Add this field to the existing settings packet and run `ruby scripts/dispatch_check.rb request.json --confined` before launch.

```json
{"write_scope":{"root":"/approved/run","task":"/approved/run/review1","scratch":"/approved/run/review1/scratch"}}
```

Keep scope_pin in the owner's dispatch record. Include this instruction with concrete paths in every assignment, including read-only review:

> Write only declared outputs under TASK. Pipe dispatch and identity queries directly to a field filter. Never save raw dispatch records. For necessary temporary files use only SCRATCH. Set TMPPREFIX to SCRATCH/zsh and TMPDIR, TMP and TEMP to SCRATCH for each child command, including probes. Direct tool caches there too. No shared temp paths, home caches, symlink escapes or fallback. If unavailable, stop that operation. Report confined, unknown or violated, including any transient violation.

On return recheck the original packet with actual settings and the same flag. Add the original pin as write_scope.pin and verified write_scope.status. Compare returned files, scratch identity, worker report and available write evidence. Only confined passes the path recheck. This does not clear a media hold. Missing evidence or an out-of-scope write holds Run acceptance even after deletion. Keep picture verdicts separate. Do not relax the original scope or repeat a launch to erase an incident. The check validates paths and submitted evidence, not OS containment. If the brief requires enforced isolation, verify host controls first. Existing unconfined packets retain their schema.

## Picture

For short 1x SDR constant-rate material, run `python3 -B scripts/edit_plan.py ROOT plan.json PRIVATE_CACHE > plan-report.json` before rendering. Normalize just the cut list from the editable project. Keep the full timeline. Reuse one private source cache within a permission scope. Use the project's mapping for variable frame rate, rotation, speed changes, complex transitions or sources above 18,000 frames.

```json
{"permission":"approved-local-scope","fps":30,
 "sources":{"shore.mp4":{"sha256":"REPLACE_WITH_FILE_SHA256","inspection_ref":"native-check","protected":[[15,32]]}},
 "segments":[{"source":"shore.mp4","source_frames":[5,80]}]}
```

Use zero-based half-open ranges. Empty protected lists require actual inspection. Optional crop is [x,y,width,height] in source pixels. dissolve_frames overlaps the preceding cut. Optional fade_out_frames counts the final segment’s trailing fade frames, including any black hold, without changing duration. It cannot overlap the incoming dissolve. Include it in the selected plan and Picture digest. Record the plan digest and SHA-256 of the frozen report with Picture Lock. Keep cache and report outside worker inputs unless needed.

Triage defaults are an opening under one second, shots under half a second, crop magnification over 1.5×, or a hard cut with mean luma shift above 24 or smoothed saturation ratio above 1.5. These are advisory. Source statistics use 160×90 frames before grading and crop. Verify intent, horizon, texture, color and protection on actual rendered frames. Do not infer quality or person absence from statistics.

## Rough handoff

Set `"format":"travel_opening"` on planning tasks for that format only. For supported focused cuts the owner adds rough_inputs to the existing `select_refs.py` task. Supply three [path, SHA-256] pairs from the same verified Run. Keep the pins owner-controlled and run this step on the owner side.

```json
{"role":"rough","rough_inputs":{"plan":["selected.json","PLAN_SHA"],"picture":["picture.json","PICTURE_SHA"],"comparison":["comparison.json","COMPARISON_SHA"]}}
```

Send the editor the selected editable plan, resulting cut summary, decisive tradeoff and required evidence. Do not send every alternative, image sheet or raw receipt. Read full evidence where needed. A mismatch stops the handoff. Keep the full reports for lock and independent checks. Never give planning packets to reviewers. Batch metadata reads and avoid repeating full tool output. Never reduce actual media, protection or independent review coverage.

## Recheck

For supported integer-rate previews run `python3 -B scripts/check_render.py MOVIE checks.json --plan plan-report.json --index NEW.json`. Use digest (movie SHA-256), frames, fps, audio ("silent" or "required"), cues (dialogue SRT text), ranges (extra protected intervals), plan_digest and plan_sha256. For protection include inspection_ref, inspection_digest equal to the inspected movie hash, and observations keyed by output frame number, e.g. {"12":{"exposed":false,"overmasked":false}}. Inspect the union of mapped and additional ranges including neighbors. Derive observations independently from actual pixels. Missing observations or defects block the gate.

The same probe reports color_space (matrix), color_primaries, color_transfer and color_range. Unknown tags are reported, never inferred from the matrix. Only for an explicit target add required_color to checks.json, e.g. `"required_color":{"color_space":"bt709","color_primaries":"bt709","color_transfer":"bt709"}`. Missing or differing required tags block. Compare actual decoded joins and honor the source transform. Tags alone cannot prove visual matching. Do not relabel unverified footage or silently convert HDR.

For a bounded revision add `--previous OLD.json` with previous_digest and previous_index_sha256 from the trusted prior report. Only for a proven bounded change supply `"impact":"bounded","unchanged_ref":"verified mapping and settings receipt","dependencies":[[30,45]]`. Include all affected downstream spans, using [] only when none. visual_recheck merges changed decoded picture, dependencies and all protected spans with one neighbor on each side. Use these windows for detail evidence. Missing proof, unknown or material impact defaults to full coverage. An empty list never waives integrity, audio, protection or independent review. Different lengths or rates require full coverage. Index comparison uses 8-bit yuv420p only. Always run required protection, full decode and audio checks. Reopen independent review for material visual, timing, meaning or sound changes.

For a bounded visual packet, optionally provide images (sha256 and frame per still) and image_budget to `python3 -B scripts/select_refs.py task.json`. Load each digest once per packet and keep all occurrences and timing. SPLIT_REQUIRED means divide the material within the current role, without dropping coverage or starting another worker. Send native detail only for relevant evidence. Keep independent review neutral and provide full motion evidence.

## Neutral handoff

For repeated work on short verified 1x CFR SDR excerpts use a private coordinator directory per Run. Skip this preparation for one-off checks, unsupported media or when the Run forbids reuse. Verify access and exact permitted excerpts before each handoff. Use only trusted local paths and owner-issued requests, never worker-supplied cache paths or pins. A digest cannot grant access. Use a new permission ID on scope changes. Retire packets with the Run.

From the Skill root prepare a source once with the actual Run ID, permission ID matching the plan, source revision, verified movie SHA-256 and zero-based display frames. Each input movie must be authorized in full.

```json
{"run_id":"R1","permission":"scope1","kind":"source","revision":"S1","role":"analyze","sha256":"REPLACE_WITH_FILE_SHA256","frames":[0,15,32]}
```

```sh
python3 -B scripts/evidence.py ROOT/shore.mp4 source.json SOURCE
python3 -B scripts/evidence.py ROOT/shore.mp4 plan-frames.json PLAN --reuse SOURCE "$SOURCE_PIN"
python3 -B scripts/edit_plan.py ROOT plan.json PRIVATE_CACHE --run-id R1 --source-packet PLAN "$PLAN_PIN" S1
```

Pin each returned manifest_sha256 separately in the coordinator record (SOURCE_PIN and PLAN_PIN). Use a fresh output path with an existing private parent. For plan-frames.json change role to plan and list only needed frames. A hit copies matching PNGs and the measured signal index into private output. Missing frames use one extraction pass. Reuse SOURCE directly when the authorized selection matches. Repeat --source-packet per source. Unlisted assets use normal local analysis. Never read signals.json into model context. Keep inspection records and mandatory ranges with the plan. For stale, damaged or mismatched evidence stop, reverify authorization and rebuild from verified media. Split over 256 distinct frames without losing coverage.

For review use kind candidate, exact lock/candidate revision and movie hash, role technical or creative. Coordinator prepares the common neutral selection before reviews. Build separate subsets from that set only. No source signals or other reviewer's feedback. Keep the actual movie, independent motion and audio review, native edge inspection, full protection checks and required fresh sessions.

For selective loading add `"packet":["PLAN","REPLACE_WITH_PLAN_PIN"],"session":"worker-session-id","image_budget":6` to the planning request and run `python3 -B scripts/select_refs.py task.json`. Read references marked load and use load_images to select one f00000015.png style file per pending digest via images. Retain every mapped occurrence. After actual viewing only, pass viewed with the returned binding, digests actually seen and loaded path-to-version map. Clear viewed after handoff or context loss. SPLIT_REQUIRED divides work inside the role. Reuse counts measure extraction, never proof of viewing or acceptance.

## First cut

Start with one cut list. Inspect only real uncertainties in the existing planning task. Use the same media indexes and observations for all choices. Skip for a prescribed edit, verified reusable plan or simple correction. Use the timeline directly for unsupported formats or effects. Do not render a second movie or start a new reviewer.

Use the Picture schema for A. Omit patch to inspect A alone. For a concrete risk, patch replaces one shot or an adjacent pair starting at zero-based segment index at. Keep every other segment unchanged. Example for the shore.mp4 example above, assuming at least 80 frames, a 1080-line source and verified observations. Replace the key with the exact source SHA-256.

```json
{"patch":{"at":0,"replace":[{"source":"shore.mp4","source_frames":[5,75]}]},
 "bounds":[60,90],"required":["shore.mp4"],
 "observations":{"REPLACE_WITH_FILE_SHA256":{
   "marks":{"5":["left",424],"79":["still",450]},
   "subject":[5,65],"settle":[60,74],"unresolved_tail":[76,80],
   "tilt":{"79":2.1},"keep":[{"span":[65,80],"box":[0,35,50,80]}]}}}
```

Run `python3 -B scripts/edit_plan.py ROOT plan.json PRIVATE_CACHE --run-id R1 --focus choices.json > comparison.json` with the same pinned source packets as Picture when available. Keep this file local. Use --compare with a full alternative array instead of patch only for a structural choice affecting more than two cuts. Pass only changed risks and relevant frames to planning. Use the same authorized sources and scope. Duration bounds are inclusive output frame counts. List all mandatory source names. Record observations once from inspected footage, in zero-based source coordinates. Marks at each incoming first and outgoing last included frame give camera pan (left, right, still or null) and horizon y in pixels or null. For dissolves also mark the last and first unmixed frames. Tilt is signed degrees at the last included frame and, for a terminal fade, the last clear frame before fade onset. Subject, required ending beat (settle), unresolved action and keep spans are half-open. Keep boxes are [x,y,width,height] covering every required edge subject throughout the span. Supply keep only after full edge inspection, with [] for confirmed absence. Static rectangles cannot verify rotation, animation or stabilization. Check those transforms against the original at every affected edge before export.

Read clear_frames in shot order against the intended changes in energy. It excludes both dissolves and the final fade. For a pivotal shot mark the source interval needed to read its subject. partial_read reports the portion shown cleanly. hold_after_subject locates a half-second or longer hold after a marked intermediate subject. Check what changes during that hold. If the opening resolves early and the next beat stalls, try moving time between those two shots within the existing patch budget. Judge the result in context. For a repeated source with different beats use the timeline. Compare clean source color across a dissolve and verify actual graded crops and gaze through the mix. clear_after_settle counts unmixed frames after the marked payoff before fade or cut. A fade over that beat or during new action needs playback, including the fade itself. Zero spare frames can be intentional.

For a marked ending, lead_in_clear lists the preceding one or two clean shot lengths. timeline_room is unused duration, even when the final source has no more frames. Verify source handles, timing and protection before allocating it. When the brief prioritizes the ending, use ending_window to compare the outgoing action with where attention lands. A zero clear_after_settle prompts inspection. Optional release is an independently observed half-open source interval for the intended final image. For example, with release [70,76), end 75 and fade_out_frames 4, only frame 70 is clear. Keeping that fade would need end 80. shown counts clear frames within release. fit describes timing only. starts_before_clear needs a different entry, shift_end gives the earliest end with the current fade, shorten_fade reports the maximum fade at latest_end, outside_duration exceeds the remaining duration. latest_end is bounded by file length and duration only. Verify authorized ranges, unused footage, PTS, story and protection before extending. For the same trim, a fade-only patch is valid. Use one existing patch when needed. Recheck the selected plan, including any fade, with Picture. Never auto-extend or choose by warning count.

BLOCKED excludes a choice for duration, missing required sources, lost keep boxes or missing crop inspection. If both are blocked, resolve constraints before rendering. REVIEW requires editorial judgment. Missing evidence needs targeted inspection when relevant. Triage includes opposing pans, horizon differences above 10% of crop height, less than one second clear of overlaps, at least half a second past the opening subject, tilt above one degree at the end and unfinished action. These are prompts, not aesthetic thresholds. For horizon_jump with color_shift true, inspect clear_pair (zero-based output frames before and after the transition) together in one view. If unavailable inspect the transition on the timeline. Check both changes together against the graded timeline. Review actual overlap movement, visible beat before the fade and masked transitions. Preserve deliberate contrast when justified.

For two lists, shared pairs risks at the same source junction or opening/ending beat with frame locations for both. Inspect the listed spans. For a shared material risk, try one different local remedy in the same task (e.g. cut at a pause instead of lengthening a dissolve), then settle or checkpoint. Do not cycle through variants. With no_postroll the last permitted source frame is used during unresolved action. Check the last readable frame before any fade, an earlier completed beat, alternate order or another authorized source. This signal alone cannot prove impossibility. If a required outcome remains impossible, document source hash, endpoints, alternatives ruled out and the missing input. Stop that repair and preserve the candidate. Never invent footage or relax protection.

Choose one feasible list by the brief. Record label, plan_digest, decisive timecoded tradeoff and protection evidence. For B apply the indexed replacement or substitute the full alternative in the original plan. Verify the ordinary Picture report matches that digest before render. Recheck changed decisions if the list changes. Never pass the comparison as a render report or share verdicts with independent reviewers. Count first-pass success only when the first exported candidate passes both technical and direction review without revision. Count later renders and review sessions separately.

## v6

v6 분석은 macOS arm64용 CPython 3.14 전용 환경에서만 실행한다. 저장소 루트에서 다음 명령으로 격리 환경을 준비한다. 설치는 사전 준비 단계에 한정한다. 실행 중 설치하거나 전역 환경을 변경하지 않는다.

```sh
S=skills/film-flow
uv venv --python 3.14 dist/v6-env
P=dist/v6-env/bin/python
uv pip install --python "$P" --only-binary :all: --require-hashes -r "$S/runtime/macos-arm64-cp314.lock"
"$P" -B "$S/scripts/preflight_v6.py"
"$P" -B -m unittest discover -s tests -p 'test_v6_*.py' -v
"$P" -B scripts/evaluate_v6.py
```

1. owner는 현재 Orca 바인딩, 자격, 권한, 예산과 [역할 증거](capabilities.md)를 확인한다. 실제 작업 경로와 합성 probe 승인을 분리한다. preflight가 BLOCKED이면 PREPARED에 진입하지 않는다. 기존 v4와 v5에는 적용하지 않는다.
2. [모드](modes.md)를 결정하고 승인된 정책과 Terra 설정을 고정한다. 배포 전 소스 저장소에서 `scripts/archive_contract.py REV NEW_DIRECTORY`로 이전 계약을 보관하고 manifest SHA-256을 별도 기록한다. 현재 파일과 다르면 일치하는 보관본을 찾아야 한다. 각 Run의 digest를 증명할 수 없으면 재개하지 않는다.
3. 시험 승인 원장은 단일 호스트의 고정된 owner 전용 0700 디렉터리에 둔다. 최초 한 번만 신뢰한 사용자 승인으로 `grant_ledger.register(db, grant)`를 호출한다. 기본 유효기간은 발급 후 24시간이며 max_uses는 1이다. `reserve(db, grant, request_id, payload)`에 확인한 전체 실행 범위와 정책, 예산을 담는다. 동일 ID와 동일 입력만 재사용한다. 생성 직후 Orca에서 Run ID를 다시 확인하고 `settle(db, ref, run_id)`한다. 응답 유실은 조회부터 한다. 미생성이 증명된 경우에만 `release(db, ref, "NOT_CREATED")`한다. 철회는 `revoke(db, grant_id)`로 기록한다. 원장 오류나 호스트 변경 시 새 DB를 만들지 않는다.
4. 생성 전에 `"$P" -B "$S/scripts/snapshot_v6.py" "$NEW_ROOT" balanced` 또는 승인된 quality-first와 --terra로 새 디렉터리를 준비한다. 출력 해시와 정책 원문 SHA-256은 외부 Run 기록에도 보존한다. 전역 설치나 출시 설정 변경 후에도 이전 snapshot을 쓴다. `snapshot_v6.verify(root, digest)`를 신뢰된 검사기에서 먼저 실행하고, 기록된 파일만 -B 옵션으로 사용한다. [dispatch 검사](model-routing.md)는 요청과 실효값을 각각 대조한다.
5. owner가 검증한 사건 하나를 `"$P" -B "$NEW_ROOT/scripts/run_state.py" "$JOURNAL" --event "$EVENT" --ledger "$DB"`로 기록한다. --event를 생략하면 재생한다. version 6, seq, event_id, actor, run_id, action, data, basis_refs가 필요하다. 첫 사건은 PREPARED이며 data에 snapshot_root의 정규 절대 경로와 두 해시, mode, terra_enabled, grant_reservation_ref, target, owner_session, workspace, scope_ref, budget_ref, brief_sha256, deliverables, permissions, preflight, run_id, version을 제공한다. owner가 참조 원본을 대조한 후에만 PASS를 기록한다. journal은 Orca 조회나 서명 검증을 수행하지 않는다.
6. 승인된 로컬 진단은 `"$P" -B "$NEW_ROOT/scripts/sampling.py" "$VIDEO" "$POLICY"`로 실행한다. policy에는 width, seed, calibration, min_points, min_coverage, min_inlier, max_roundtrip, max_residual, neutral, min_duration, max_gap, threshold_version, thresholds, window를 기록한다. 보정 기준은 검증 원본과 분리한다. 예시 수치를 운영에 복사하지 않는다. DIAGNOSTIC_ONLY는 자동 승인에 사용할 수 없다. 원본, 관찰자 매핑 및 사용량 원문은 패키지에 넣지 않는다.

저장소의 tests/test_v6_integration.py는 합성 자료를 쓰는 Python 호출 예제다. 모든 역할의 진입과 사용자 관찰은 실제 증거가 필요하다. 대기 중 worker는 기존 request_id로 조회하고, 종료와 writer 해제 전까지 재시작하지 않는다. 원장과 snapshot은 신뢰된 로컬 저장소를 전제로 한다. 외부에 고정한 해시 없이 저장소 전체 교체를 감지할 수 없다.

### 저텍스처 구간의 경계 알림

v6 진단에서 `texture_guard`는 기본으로 켜진다. 이전 동작을 확인할 때만 JSON boolean false로 끈다. `sampling.py` 출력의 `cut_alert_indices`는 컷으로 의심할 신호가 있는 프레임이다. `candidates`에는 저텍스처에서 변화가 작아 검수만 필요한 `review_only` 항목도 남는다. 원본 대조, 재표본 추출과 궤적 분할에는 반드시 전체 candidates를 사용한다. review_only가 non_cut 판정을 의미하지 않는다. 편집 목록, 보호 경계, 속도 변경, 리버스, 모델 신고와 시간 불연속은 항상 알림에 포함한다. 해결되지 않은 필수 구간은 계속 BLOCKED다.

`scripts/evaluate_v6.py`의 detector는 컷 알림, review_detector는 전체 검수 후보에 대한 지표다. 비교 시 같은 분모를 사용하고, 오탐 감소와 검수량·표본량 변화를 따로 보고한다.

### 시간적 연속성 및 모델 표본

v6 진단의 `temporal_guard` 기본값은 true다. 기존 저텍스처 검출기만 재현하려면 false로 설정한다. 양쪽 최대 세 쌍의 잔차와 비교하고, 평행 이동 및 밝기·대비 보정 후 구조가 지속되는지 확인한다. `continuity_reason`은 dark_noise, exposure, pan, continuous 중 한 가지 가설을 기록한다. 검출기가 실제 카메라 설정이나 촬영 동작을 확인한 것으로 해석하지 않는다. 양측 근거가 부족하면 기존 알림을 유지한다. EDL과 보호 구간 등 명시된 경계가 우선한다.

- `local_frames_scanned`는 순서대로 디코딩한 프레임 수다. `candidates` 전체와 `sampling_manifest`를 로컬 검수 및 모션 분할에 사용한다. review_only도 검수에서 빠지지 않는다.
- `model_sample_plan`은 로컬 표본 중 컷 알림 양옆, 장면 대표점, 기본 탐색 및 우선순위별 시간 격자 표본을 중복 없이 뽑아 시트 셀 번호를 다시 매긴다. 보호 구간과 양옆 한 프레임을 제외한다. 로컬 전용 자료는 입력 권한이 있는 담당자가 직접 대조한다. 표본만으로 필수 판단을 내릴 수 없으면 보류한다.
- 이 계획은 전송 권한이 없다. `transfer_authorized`는 항상 false다. 모델별 미디어 승인 범위와 실제 인물·민감정보 검사를 별도로 확인하고, 허용된 표본만 전달한다. 전달량은 실제 영수증으로 집계한다. 고정 fps 대조군은 모델용 계획을 생성하지 않는다.

### 추적 신뢰도 판별

시간적 연속성 판별을 켜면 v6 진단에서 `tracking_guard`는 기본값 true로 작동한다. false로 설정하면 시간적 연속성까지만 적용한 기준선을 재현한다. 평균과 국소 잔차의 급증이 모두 없고 양쪽 세 쌍씩 근거가 있을 때만 3차 판별을 시도한다. 1단계는 유효한 추적 결과에 `filter_version=tracking-1`과 `review_only`를 기록한다. 전체 후보는 로컬 검수에 남는다.

기본값 `tracking_stage2=true`는 양쪽 문맥이 충분하고 잔차 급증이 없으며 추적점·범위·인라이어·상관 기준을 통과한 저신뢰 후보를 검수 전용으로 돌린다. `tracking_stage2_indices`와 `filter_version=tracking-2`에 기록한다. 추적 상태는 그대로 두며 로컬 검수 후보를 삭제하지 않는다. EDL 및 보호 경계는 우선 보존한다. false는 기존 관찰 방식으로 돌아가 `shadow_review_indices`에만 기록한다.

### Motion Discontinuity Detector

v6 진단에서 `motion_discontinuity`는 기본값 true이며 `temporal_guard`가 켜져 있어야 작동한다. false로 설정하면 추적 신뢰도 판별까지만 재현한다. 전후 세 프레임 쌍씩 이동 벡터를 PTS 간격에 맞춰 비교한다. 양쪽 속도가 비슷하고 가운데 이동만 급변하면 기존 후보 밖에서도 `motion_discontinuity` 알림을 추가할 수 있다. `motion_impulse_px`는 대표 프레임 간격으로 환산한 이동량과 양측 중앙 벡터 간 거리 중 작은 값이다.

일반 영상에서는 화면 변화 급증과 신뢰 가능한 추적을 함께 요구한다. 평행 이동 보정 후 영상이 거의 일치하면 위상 상관 이동량도 사용한다. 알림 양옆을 표본에 포함하되 보호 구간 제외는 유지한다. 순간적인 카메라 충격과 실제 점프컷은 영상만으로 구분하기 어려우며, 정지 장면과 양끝 문맥이 부족한 구간은 놓칠 수 있다. 자동 승인에 사용하지 않는다.

### Multi-scale Optical Flow 및 미세 구조 변화

v6 로컬 진단의 `fine_motion` 기본값은 true다. `temporal_guard`와 `motion_discontinuity`가 모두 켜져 있을 때만 작동한다. false로 설정하면 기존 Motion Discontinuity Detector까지만 실행한다.

분석 영상과 절반 해상도에서 같은 지점의 양방향 Lucas–Kanade 이동을 대조한다. 축소 영상 왕복 오차 0.5픽셀 이하, 분석 해상도 환산 이동 차이 0.75픽셀 이하인 점이 8개 이상이면서 기존 추적점의 절반 이상이어야 한다. 마스크가 있거나 짧은 변이 48픽셀 미만이면 이 추가 분석을 건너뛴다.

전후 세 쌍씩 PTS 간격을 보정한다. 이동 중앙 벡터와 추적점 분산 정도를 결합한 크기가 양측 중앙값 중 큰 값의 3배 이상이면서 0.65픽셀 이상이고, 고주파 밝기 차이도 1.5배 이상이면서 0.002 이상일 때만 `fine_motion` 알림을 추가한다. 이 알림은 원본 대조 대상이다. 추적이 불가능한 영역이나 실제 흔들림과 비슷한 장면은 EDL과 원본을 확인한다.

### 궤적 예측 및 Dense Optical Flow 관찰

`trajectory_prediction`의 기본값은 true다. 전후 세 프레임 쌍씩 PTS 간격을 반영해 양쪽에서 속도를 선형 외삽한다. 예측 오차와 화면·윤곽 변화를 함께 확인해 안정적인 문맥에서 벗어난 지점을 `trajectory` 알림과 `trajectory_indices`에 기록한다. 알림은 모션 분할과 모델 표본 계획에 반영한다. 자동 승인에는 사용하지 않는다. 기존 동시 평가와 동일하게 2단계 하향 전의 알림 집합을 기준으로 새 경계를 찾는다.

`jump_shadow`는 Dense Optical Flow 관찰만 제어한다. 기본값 true이며 false로 바꿔도 궤적 알림은 유지된다. 미세 추적값이 부족할 때 양방향 Farnebäck 흐름의 왕복 오차가 작은 픽셀에서 95백분위 이동량과 화면 변화를 비교한다. 마스크가 있는 쌍은 제외한다. 결과는 `jump_shadow_proposals`의 `method=dense`로만 기록하며 실제 알림, 모션 분할 및 표본 선택에 반영하지 않는다.

두 분석 모두 `temporal_guard`, `motion_discontinuity`, `fine_motion`이 필요하다. 추적 2단계와 궤적 예측을 끄려면 `tracking_stage2`와 `trajectory_prediction`을 모두 false로 설정한다.

### 양방향 국소 연속성과 움직이는 영역

기본값은 `local_continuity_basic=true`, `moving_local=true`다. 두 옵션 모두 `temporal_guard`, `motion_discontinuity`, `fine_motion`이 필요하다. 이번 변경 직전의 알림과 표본을 재현하려면 처음 두 옵션을 false로 설정한다.

기본안은 추적에 성공한 후보의 앞뒤 세 쌍을 비교한다. 직전과 직후 모두 국소 잔차가 현재의 절반 이상이어야 하고 구조 상관계수가 현재보다 0.05 넘게 높아지면 제외한다. 명시 경계와 궤적 신호는 유지한다. 하향한 후보는 `bilateral_indices`와 검수 목록에 남긴다.

`local_continuity_shadow=true`이면 남은 알림에서 확장안을 관찰한다. 기본안 적용 후에는 보통 `basic`이 비고 `expanded`에 저신뢰 추적 후보가 남는다. 기본안을 끄면 `expanded`는 `basic`을 포함한다. 합산하지 않는다. 관찰을 꺼도 활성 기본안은 유지된다. Dense Optical Flow는 별도 관찰 전용이다.

`moving_local_indices`는 변동이 큰 블록의 이동 보정 후 유사도가 급락하거나 1~6프레임 간격으로 국소 잔차와 화면 변화가 함께 급증한 경계를 기록한다. 마스크, 불연속, 비정상 PTS 간격이 걸린 문맥은 제외한다. 이 신호는 검수 전용 전환보다 우선하며 경계 양쪽을 모델 표본 계획에 반영한다. 알림 자체로 컷을 승인하지 않는다.
