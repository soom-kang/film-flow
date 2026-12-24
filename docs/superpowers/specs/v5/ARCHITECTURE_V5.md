# Film-Flow v5 설계 제안 | Hybrid Quality-First

2026-12-13 · 검토용 초안 · 기준 revision `05e56f2` · 현재 실행 계약은 v4

[개발 에이전트 인계문](IMPLEMENTATION_PROMPT_V5.md) · [편집 역량](SKILLS_V5.md) · [검증 및 전환](VALIDATION_V5.md)

## 1. 결정과 근거

사용자가 선택한 C안은 편집자가 이야기와 화면을 결정하고, 로컬 도구가 같은 결정을 재현하며, 독립 검수자가 실제 결과를 확인하는 구조다. 먼저 검수 누락과 재작업을 줄인다. 같은 품질을 유지한 실행끼리 사용량과 시간을 비교한다. 이 문서는 차기 계약에 대한 제안이며 설치된 정책을 변경하지 않는다.

| 검토한 방식 | 얻는 것 | 비용과 선택 이유 |
|---|---|---|
| A · 업로드 V2 중심 | 한 편집 세션이 전체 맥락을 유지하고 세 검수를 동시에 시작 | 긴 작업의 맥락 누적과 불량 후보의 중복 검수 위험 |
| B · [기존 v5 초안](../2026-12-12-film-flow-v5-proposal.md) 중심 | EDL, 자동 QC, 위험 구간 패치로 반복 작업 감소 | 검출기가 놓친 장면과 전체 호흡을 판단할 별도 경로 필요 |
| **C · 채택** | 연출 책임을 유지하고 로컬 실행, 짧은 세션, 전체 흐름 검수를 결합 | 초기 도구 정비와 순차 검수 시간이 필요하다. [검증 문서](VALIDATION_V5.md)에 정한 변경 묶음 단위로 효과를 분리 측정한다. |

[현행 Skill](../../../../skills/film-flow/SKILL.md), [역할표](../../../../skills/film-flow/workflow.yaml), [단계 계약](../../../../skills/film-flow/references/stages.md)이 호환성 기준이다. 업로드한 ARCHITECTURE_V2.md의 §4–9와 SKILLS_V2.md의 §3–9에서 편집 원칙과 검수 기준을 가져왔다. V2는 제안서 이름이다. workflow v3·v4, 패키지 버전, 후보 revision과 구분한다.

**v4를 대체하는 항목** — `v5-experiment` Run에서만 다음 항목이 v4 계약 대신 적용된다: 필수 감각 근거의 수행 주체(§4), 기록과 이벤트 재생(§6), 단계 이름·진입 경로·전이(§7), 프로필별 수정 예산과 정밀 반환 차감 규칙(§8), 역할별 모델 후보(§8, 단 Run 기록의 `experiment_arm`이 켠 역할에만). 여기에 없는 항목은 v5 Run에서도 v4 계약을 따른다. v4 Run에는 어떤 항목도 적용하지 않는다. 모델 후보를 뺀 나머지 대체 항목은 모든 v5 Run에 공통으로 적용되는 배경이며, 그 영향은 [검증 문서](VALIDATION_V5.md)의 비교군 0'로 따로 잰다.

## 2. 호출과 소유권

1. 살아 있는 Task/Dispatch가 있으면 해당 packet의 권한과 보고 방식만 따른다. Worker가 하위 Run을 만들지 않는다.
2. 재개 요청은 기록된 Run, workspace, owner, workflow version, 활성 Dispatch, 마지막 승인본, 잔여 수정 횟수를 복원한다. v3는 [보관 계약](../../../../skills/film-flow/references/legacy/v3/contract.md), v4는 당시 계약을 쓴다. 전환 전 v4의 파일과 상대 참조를 함께 보관한다. 소유자나 계약이 불명확하면 checkpoint에서 멈춘다.
3. 새 실행은 선택한 Orca 프로젝트에서 명시적으로 호출한 경우만 허용한다. 질문·문서·예시는 실행하지 않는다. 현행 전역 규칙과 일치하는 Codex Astra 6.2 xhigh 세션을 신뢰 가능한 증거로 확인한다. 현재 binding을 조회하고 새 요청에 한 번만 생성한 뒤 동일 세션에서 반환 ID를 대조한다. 예상 외 binding은 먼저 조정한다.
4. v5 시험은 별도 승인된 신규 범위에서만 선택한다. 세 조건을 모두 충족해야 한다. 사용자가 해당 신규 요청에서 v5 실험을 명시하고, 승인 메시지나 승인 ID를 참조할 수 있고, 대상이 사용자가 승인한 v5 범위(§9의 지정 프로젝트 또는 합성 fixture)에 속한다. 승인된 범위는 `permissions_ref`에 프로젝트 경로나 fixture ID로 기록하고 Coordinator가 요청 대상과 대조한다. Coordinator는 Run 기록의 `workflow_version`에 `v5-experiment`를, `permissions_ref`에 승인 참조를 남긴다. 하나라도 없으면 v4로 시작하고 v5를 선택하지 않은 사유를 기록한다. 재개는 기록된 버전만 따른다. Coordinator 교체는 전역 호출 규칙과 설치본, 실제 세션 검증을 함께 변경하는 별도 결정이다. 실행 중 소유자를 교체하지 않는다.

### 실행 상태의 기준

Orca는 Run·Task·Dispatch·메시지·생존 상태의 기준이다. Film-Flow는 승인한 파일, lock, 검수 근거, 잔여 예산의 기준이다. 기존 프로젝트 증거 위치를 우선하고 없으면 승인된 로컬 작업 경로에 Run별 기록을 둔다. Coordinator만 승인 기록을 원자적으로 갱신한다. Worker는 지정한 산출물과 보고서만 쓴다. 민감한 기록은 Git과 검수자 입력에서 제외한다.

설치된 CLI의 버전별 가이드를 따른다. 로컬 작업은 해당 명령에서 지원하는 `--environment local`을 명시한다. Task 성공이나 `worker_done`은 보고가 도착했다는 신호다. 보고서에 실패가 있으면 다음 승인 단계가 자동으로 시작되지 않게 한다. 네이티브 알림으로 진행하고 별도 inbox polling이나 스케줄러를 만들지 않는다.

## 3. 진입 경로와 필수 결과

| 요청 | 시작 조건 | 필요한 작업 |
|---|---|---|
| 신규 편집 | 원본 사용 범위와 목적 확인 | 전체 경로. 승인한 동일 연출안은 재사용 가능 |
| 제한된 수정 | 기준 후보, lock, 변경 요청과 검수 이력 확인 | 변경 분류 후 영향 범위부터 재개. 근거가 없으면 필요한 검수를 다시 수행 |
| 기술 재포장 | 승인본과 복원 프로젝트의 영상·음향 동일성 및 편집층 보존 입증 | Codex와 로컬 도구로 허용. 명시한 추가 검수는 유지 |
| 검수만 | 읽을 수 있는 특정 후보와 기준 | 요청한 판정과 미확인 범위 보고 후 종료. 수정·출력 권한 없음 |

재포장은 기준 렌더 해시와 복원한 타임라인·연결 미디어를 대조해 허용된 경로 및 라이브러리 ID 변경만 있는지 확인한다. 대안으로 복원본을 재렌더해 디코딩한 화면과 소리를 비교한다. 두 경우 모두 편집층을 확인한다. 복사된 MP4 하나로 재포장 예외를 적용하지 않는다. 판정 방법과 허용 오차는 [동일성 판정 규칙](VALIDATION_V5.md)을 따르고 결과를 동일성 기록으로 남긴다.

시작 시 요청 결과물과 필수 검사를 명시한다. 전체 납품 기본 묶음은 최종 영상, UTF-8 대사 SRT, 편집 가능한 CapCut 프로젝트와 허용된 리소스, Mac ZIP 및 검증 기록이다. 일부만 요청하면 그 범위를 지킨다. 무대사 영상은 빈 대사 cue와 별도 제목을 유지한다. ASS, VTT, 무자막본은 요청 시 같은 revision에서 만든다.

## 4. 표준 편집 경로

```text
Preflight → Shared analysis → Creative brief → Rough cut → Picture Lock
  → Fine edit / isolated patches → Single writer merge → Frozen candidate
  → Local QA → Technical acceptance → Fresh creative review → Review passed
  → Final render → Delivery QA → Local acceptance → Optional authorized transfer
```

1. **Preflight** — 원본과 기존 편집본을 보존한다. 해시, 스트림, timebase, 시작 PTS, VFR, 작업 공간, 보호 대상·제외 대상, 권리와 목적지, 예산, 사용 가능한 도구 및 실제 시청·청취 수단을 기록한다. 로컬 처리, 외부 모델 전송, 원본 포함 ZIP 제공, 공개 권한을 각각 확인한다.
2. **Shared analysis** — 승인된 전사·장면·대표 화면·음향 지표를 재사용한다. 원본 ID와 PTS로 프록시를 연결한다. Native는 비식별 클립의 실제 내용과 시간 확인 후 사용한다. 미지원이면 허용된 로컬 프레임·전사·오디오 경로를 쓴다. 직접 듣거나 본 범위를 과장하지 않는다.
3. **Creative brief / Rough cut** — Opus가 장면 목적과 근거를 담은 연출안 하나를 낸다. Editor가 원본 구간과 편집 순서를 EDL(편집 결정 목록) 또는 기존 타임라인에 기록한다. 전체 재생 가능한 저비용 러프 렌더와 편집 가능한 타임라인을 함께 제출한다. 복잡한 재타이밍과 화면 구도는 잠금 전에 결정한다.
4. **Picture Lock** — Editor가 제안하고 모든 프로필에서 Coordinator가 직접 승인한다. 원본 매핑, 순서, 길이, 속도, FPS, 시작점, crop·aspect, 음성 편집점, 소스 목록과 러프 렌더 식별자를 고정한다. 구조 변경은 사유와 영향 범위를 기록하고 새 lock을 승인한 후 정밀 작업을 다시 맞춘다.
5. **Fine edit** — [편집 지침](SKILLS_V5.md)에 따라 필요한 트랙만 만든다. 자막 경계가 준비되면 청취 가능한 증거를 일찍 준비한다. 잠금 후 음성·타이밍이 바뀌면 이전 청취 근거를 무효화한다.
6. **Freeze / QA** — 매 렌더 직후 로컬 검사를 수행한다. 후보 파일을 동결한 뒤 무결성, 보호, 자막, 오디오 검사를 독립 출력 경로에서 병렬화한다. 기술 검수자는 실제 전체 렌더와 위험 경계를 확인한다. Coordinator가 기술 결과를 승인한 후 독립 연출 검수를 시작한다.
7. **Creative review** — 새 창작 편집과 중대한 연출 변경에는 동일 Run의 새 Task·Dispatch와 새 Opus provider session이 필요하다. 기획 세션 재개·fork·follow-up을 배제한다. 원 요청, 중립적인 검수 기준, 후보 ID, 접근 가능한 미디어와 시간만 전달한다. 다른 판정·저자 설명·전체 이력은 제외한다. 검수자는 후보에 쓰지 않는다.
8. **Finishing** — 승인한 편집본으로 최종 출력하고 실제 파일을 다시 검증한다. 아래 전이표에 따라 차이를 처리한다. [Mac 복원 절차](../../../../skills/film-flow/references/mac-handoff.md)를 적용한다.

### 검수 책임과 자료의 경계

- 기술 검수자는 전체 파일의 디코딩·시간·스트림 검사와 위험 경계 직접 확인을 책임진다. 지정 보호 구간은 원본과 최종본의 모든 해당 프레임에서 범위와 효과를 확인한다. 독립적인 프레임별 검사와 위험 장면 직접 검토를 결합할 수 있다. 누락·불확실 프레임은 각각 직접 확인한다. 탐지 경고가 없다는 사실만으로 승인하지 않는다.
- 연출 검수자는 전체 흐름을 평가할 수 있게 처음부터 끝까지 순서가 이어지는 영상을 확인한다. 리듬과 음악은 해당 구간의 연속 화면과 실제 소리를 함께 확인한다. 기술 검수자가 같은 연출 판단을 반복할 필요는 없다. 원문 의미 대조에는 승인 조건에서 추출한 중립적인 필수 장면·발언 목록과 허가된 원본 대조 구간을 제공한다. 기획자의 설명과 선호, 내부 평가, 기존 verdict는 제외한다.
- 음절 경계와 믹스의 필수 청취는 후보·시간·청취자와 관찰 내용을 기록한 직접 증거가 필요하다. 사용자가 허용한 사람의 청취 기록은 해당 기술 검사에 사용할 수 있다. 독립 Opus 판단을 대신하거나 Opus가 직접 들었다고 기록할 수 없다. 필수 역할이 직접 확인할 수 없는 항목은 BLOCKED로 남긴다.

### 필수 감각 근거의 수행 주체

Preflight에서 역할별 실제 감각 경로를 확인하고, 필수 시청·청취 항목마다 수행 주체를 결과물 계약에 기록한다. 감각 입력 능력은 CLI 옵션 수락이 아니라 파일명을 가린 장면·발화에 대한 내용 응답으로 입증한다. 내용 응답은 입력이 전달된다는 것만 보여 주므로, 항목을 배정하려면 그 항목의 결함(첫·끝 음절 잘림, 늦은 페이드, 음악 전환 레벨 등)을 전사·텍스트 입력 없이 시간과 함께 찾아내는지도 입증해야 한다. 입증 절차는 [구현 계획 E1](../../plans/2026-12-13-film-flow-v5-implementation.md)을, 입증되지 않은 검수자에게 필수 항목을 배정했을 때의 처리는 [T22](VALIDATION_V5.md)를 따른다.

| 항목 | 기본 주체 | 허용된 대체 경로 | 대체 경로가 없을 때 |
|---|---|---|---|
| 음절 경계·대사 명료도 | 오디오 입력이 입증된 기술 검수 역할 | 사용자가 허용한 사람의 청취 기록 | 해당 검사 BLOCKED |
| 믹스·음악 전환 | 오디오 입력이 입증된 기술 검수 역할 | 사용자가 허용한 사람의 청취 기록 | 해당 검사 BLOCKED |
| 리듬·음악의 연출 적합성 | 연속 화면과 소리 입력이 입증된 Fresh Opus | 사용자가 Run 시작 시 허용한 경우에만 사람의 연출 청취 판정을 별도 criterion으로 기록 | 해당 연출 차원 BLOCKED |

사람의 판정은 그 사람의 기록으로 남기고 Opus가 들었다고 기록하지 않는다. 사람 청취 허용 여부는 Run의 `permissions_ref`에 남기며 Run 도중 넓히지 않는다. 계약에 수행 주체가 없는 필수 항목은 BLOCKED다.

## 5. 쓰기 권한과 복구

- **동시 Writer 1명** — 타임라인, CapCut 라이브러리와 autosave, 공유 미디어와 변경 가능한 캐시를 함께 보호한다. 로컬 적용 도구도 Writer 권한 안에서만 실행한다. worktree 분리만으로 충돌이 방지되지는 않는다.
- 패치마다 기준 lock과 revision, 트랙, 반개방 시간 구간, 관련 리소스, 예상 결과를 기록한다. Worker별 출력 경로를 격리한다. 전환 양쪽과 겹치는 패치는 묶어서 판단한다. Writer가 기준 일치와 충돌을 확인하고 새 경로에 병합한다. 오래된 패치와 중복 적용은 거부한다.
- 이전 프로세스, autosave, Dispatch 종료와 권한 반환을 확인한 뒤에만 Writer를 바꾼다. 소유권이 불명확하면 해당 범위를 동결한다. 파일 잠금의 시간 만료만으로 재할당하지 않는다. 부여와 반환은 §6의 Writer 기록으로 남기며, release_evidence가 없는 lease는 반환되지 않은 것으로 본다.
- 시작 응답이 불명확하면 원래 runtime의 receipt, request, Task, Dispatch를 대조한다. 설치된 복구 가이드가 지시한 경우에만 같은 ID와 payload로 재시도한다. 대체 Run을 만들지 않는다. quota와 timeout을 구분한다.
- 독립적으로 안전한 로컬 작업은 계속할 수 있다. 필수 승인과 전송은 보류한다. 재개 시 실제 파일 해시, 진행 중 작업, 승인 이력과 잔여 예산을 먼저 대조한다. 이미 완료된 전송은 반복하지 않는다.

## 6. 최소 데이터 계약

기존 파일이나 기록에서 동등한 필드를 참조해도 된다. 별도 DB, 새 JSON 파일 세트, 별도 실행 엔진은 요구하지 않는다. 다만 Lock·전이·예산·Writer 기록은 덧붙이기만 하는(append-only) 이벤트로 남긴다. 현재 상태 요약은 이벤트를 처음부터 재생해 다시 만들 수 있어야 한다. 직렬화 형식은 구현자가 정하되, 모든 이벤트에 Run별로 1씩 증가하는 `seq`와 직전 이벤트의 digest인 `prev_digest`를 둔다. Run 요약에는 마지막 `seq`와 digest를 남긴다. `seq`가 비거나 겹치거나 digest 연결이 끊기면 유실·중복으로 본다. 재생 결과와 요약이 다르거나 이벤트가 유실·중복되면 해당 Run은 BLOCKED다.

| 기록 | 필수 정보 |
|---|---|
| Run | run_id, parent_run_id, workflow_version, experiment_arm(켠 변경 묶음, 역할별 요청 모델·effort), workspace, owner_ref, profile, scope, required_checks, sensory_plan, permissions_ref, budgets, stage, blockers |
| Lock | lock_id, parent_lock_id, rough_render_hash, mapping_ref, locked_fields, proposed_by, approved_by, approved_at, reason, impact_ranges |
| 전이 | transition_id, run_id, from_stage, to_stage, event, basis_refs(검수·결함·lock·동일성 ID), decided_by, decided_at, budget_entry_ref |
| 예산 원장 | entry_id, run_id, bundle_ref, counter(auto_repair·precision_return·technical_retry·render), kind(initial·debit·user_request·user_extension), delta, remaining_after(해당 counter), candidate_id, reason, approved_by |
| Writer | lease_id, scope(트랙·파일·라이브러리·캐시), holder_task_id, holder_dispatch_id, granted_at, release_evidence(프로세스·autosave·Dispatch 종료), released_at, status |
| 동일성 | comparison_id, reference_candidate_id, reference_hash, subject_ref, method, tolerance, scope, result, evidence_ref |
| 작업 | task_id, dispatch_id, attempt, requested/effective model 및 effort, provider_session_ref, session_origin(new·resume·fork·follow_up·unavailable), parent_session_ref, evidence_ref, started_at, ended_at, outcome, writer_release |
| 분석 | source_id, digest, timebase, source_range, timeline_range, method, coverage, uncertainty, tool_version |
| 후보 | candidate_id, parent_candidate_id, lock_id, timeline_hash, media_manifest_hash, render_hash, preset_version, changed_ranges, changed_tracks |
| 검수 | candidate_id, lock_id, render_hash, reviewer_session_ref, criterion, coverage, evidence_type, result, evidence_ref, findings |
| 결함 | finding_id, severity, criterion, time_range, track, impact, minimum_fix, recheck_scope |
| 납품 | artifact_id, candidate_id, relative_path, digest, rights_status, required_checks, results, acceptance, transfer_receipt_ref |

`session_origin`과 `parent_session_ref`는 Worker의 자기 보고가 아니라 Orca나 provider의 세션 생성 증거로 채운다. 확인할 수 없으면 `unavailable`로 두고, 독립 검수에서는 독립성을 입증하지 못한 것으로 보아 해당 검수를 거부한다. 시간은 명시한 timebase의 정수 PTS와 `[start, end)`를 사용한다. 해시는 SHA-256을 기본으로 한다. 미관측 값은 `unavailable`로 남긴다. 재사용 키에는 관련 입력 해시, 설정, 도구·프리셋 버전과 권한 범위를 포함한다. 재사용 직전 실제 파일과 현재 권한을 다시 확인한다. 원문 전사·얼굴 이미지·계정 정보는 일반 로그에 넣지 않는다.

## 7. 수정과 상태 전이

검사 결과는 `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`으로 통일한다. V2의 UNVERIFIED는 전제 부족이면 BLOCKED, 미시도면 NOT_RUN으로 변환한다. 불확실한 관찰은 근거에 명시한다. 검증된 결함과 확인 수단 부족을 구분한다.

Run 단계(`stage`)는 다음 순서를 따른다.

```text
PREFLIGHT → ANALYZING → PLANNING → ROUGH_CUT → LOCK_PENDING → LOCKED → FINE_EDIT
  → CANDIDATE_READY → REVIEWING → REVIEW_PASSED → PACKAGE_READY → DELIVERY_QA
  → ACCEPTED → DELIVERED
```

REPAIRING, BLOCKED, INTERRUPTED는 어느 단계에서나 들어갈 수 있는 비종단 상태이고 진입 직전의 마지막 유효 단계를 함께 기록한다. FAILED, CANCELLED와 검수 전용 Run의 REPORTED는 종단 상태다. 모든 전이는 전이 기록과 근거 ID를 남긴다. REVIEWING 안에서는 Local QA → 기술 검수 → Coordinator의 기술 승인 → 연출 검수 순서를 지키고, 기술 승인 전에는 연출 검수를 시작하지 않는다.

| 요청 유형(§3) | 진입 | 이후 경로 |
|---|---|---|
| 신규 편집 | 새 Run, PREFLIGHT | 위 순서 전체 |
| 제한된 수정, 기준 Run이 ACCEPTED 전 | 같은 Run 재개 | 변경이 lock 항목을 바꾸면 LOCK_PENDING, 아니면 FINE_EDIT |
| 제한된 수정, 기준 Run이 ACCEPTED 이후 | 새 Run(`parent_run_id`), PREFLIGHT에서 기준 후보·lock·검수 이력 확인 | 같은 분류로 LOCK_PENDING 또는 FINE_EDIT |
| 기술 재포장 | 새 Run(`parent_run_id`), PREFLIGHT | 동일성 PASS면 PACKAGE_READY. 실패하거나 판정 수단이 없으면 CANDIDATE_READY로 일반 검수 |
| 검수만 | 새 Run, PREFLIGHT에서 후보·기준 확인 | REVIEWING → 판정(PASS·FAIL·BLOCKED 모두) 보고 후 REPORTED. 수정·출력·예산 차감 없음 |

사용자의 새 요청으로 만든 Run은 counter마다 `initial` 항목으로 시작한다. 요청에 한도가 없으면 해당 프로필 기본값(§8)을 쓰고, 첫 항목에 parent Run과 그 잔여 한도를 참조로 남긴다. 같은 결함을 자동으로 다시 고치려고 새 Run을 만들지 않는다.

| 현재 단계와 사건 | 다음 동작 |
|---|---|
| CANDIDATE_READY | 동일 후보로 REVIEWING 시작. 필요 없는 검수는 사전 정의한 경로에만 근거를 남겨 제외 |
| REVIEWING에서 모든 필수 검사 PASS | REVIEW_PASSED. 검수 전용 Run은 결과 보고 후 REPORTED |
| REVIEWING(검수 전용 Run)에서 FAIL 또는 BLOCKED | 판정과 미확인 범위를 보고하고 REPORTED. REPAIRING으로 가지 않음 |
| P0/P1 발견 또는 필수 검사 FAIL(등급 무관) | 납품 차단. 허용된 수정과 예산이 있으면 REPAIRING. 수정이 lock 항목을 바꾸면 LOCK_PENDING → 새 lock 승인 → FINE_EDIT, 아니면 FINE_EDIT. 새 후보는 CANDIDATE_READY에서 Local QA와 기술 승인을 다시 거친다 |
| 필수 근거 부족, 수정 한도 소진 | BLOCKED. 마지막 유효 단계와 다음에 필요한 증거 기록 |
| REVIEW_PASSED | 최종 출력·패키징 후 PACKAGE_READY → DELIVERY_QA |
| DELIVERY_QA에서 예상한 인코딩 차이 | 승인한 변환 규격, 시간 매핑, 실제 디코딩, 자막·오디오·보호 및 편집층 일치 확인 후 진행 |
| DELIVERY_QA에서 예상 밖 차이 | 승인 보류. 패키지 오류만 있으면 새 패키지로 재검증. 내용 변경은 REPAIRING을 거쳐 위 P0/P1 행과 같은 경로(LOCK_PENDING 또는 FINE_EDIT)로 새 후보를 만들고 CANDIDATE_READY에 복귀하며, 일반 수정과 같이 auto_repair(정밀 항목이 있으면 precision_return도)를 차감한다. 범위 불명은 전체 검수 또는 BLOCKED |
| 모든 요청 결과물과 필수 검사 통과 | ACCEPTED로 로컬 완료. 명시된 외부 전달 권한과 실제 전달 증거가 있을 때만 DELIVERED |
| quota 부족, timeout, 렌더 중단, 시작 응답 불명 | INTERRUPTED. 진행 중 Writer lease와 마지막 유효 단계 기록. quota는 사용자 조치 전 재시도 없음. timeout과 응답 불명은 §5의 receipt 대조 후 복구 가이드가 허용한 같은 ID 재시도만 하고 기술 재시도 예산에서 차감 |
| INTERRUPTED에서 같은 ID 재시도 성공과 receipt 확인(event `retry_succeeded`) | 마지막 유효 단계로 복귀. technical_retry 차감은 유지 |
| INTERRUPTED 또는 BLOCKED에서 재개 요청(event `resume_requested`) | 이벤트 재생으로 단계·lease·잔여 예산을 다시 계산하고 실제 파일 해시와 대조. 일치하고 차단 사유가 해소되면 마지막 유효 단계로 복귀. 불일치·소유자 불명·사유 미해소면 BLOCKED 유지 |
| 예산 소진 후 사용자의 추가 승인 | 승인에 적힌 counter에 user_extension 항목을 추가한 뒤에만 REPAIRING. counter가 적혀 있지 않으면 auto_repair만 늘린다. precision_return은 user_extension으로 늘리지 않는다. 기존 차감 내역은 지우지 않음 |
| 복구 불가 오류 또는 사용자 취소 | FAILED 또는 CANCELLED. 진행 중 Writer 상태 확인과 checkpoint 보존. 자동 재시작 금지. 후속 작업은 사용자의 새 명시적 호출로 새 Run을 만들고 `parent_run_id`로 연결 |

`PROVISIONAL`은 열린 검사가 있는 로컬 산출물의 표시다. Run 단계와 별도로 기록한다. 필수 검사가 하나라도 PASS가 아니면 ACCEPTED가 될 수 없다. 수신 Mac이 선택 검사라면 NOT_RUN을 명시하고 검증 범위 안에서만 승인한다.

**검수 승계** — 이전 verdict는 원래 후보에 남긴다. 새 후보에서는 같은 기준, 같은 입력과 의존 트랙, 같은 매핑·렌더 조건 및 해당 범위의 동일성을 입증한 근거만 원본 참조와 함께 승계한다. 전체 파일 해시가 바뀌면 부분 동일성 증거가 필요하다. 새 검수 보고서는 새 후보를 가리킨다. 실제 출력 무결성과 지정 보호 구간 전 범위 검사는 생략하지 않는다. [변경별 판정표](VALIDATION_V5.md)를 적용한다.

## 8. 모델, 세션과 예산

다음은 승인 후 비교할 후보 조합이다. 현행 v4 역할표가 대조군이다. 실제 ID와 effort 지원은 환경별로 검증한다.

| 역할 | Quality 실험 후보 | 제한 |
|---|---|---|
| Coordinator | 현행 Astra 6.2 xhigh 유지 | 6.3 전환과 effort 변경은 별도 실험 |
| 소스 준비·분석 | Local + Astra 6.3 medium | 불명확한 핵심 장면만 high |
| 기획 | Opus 5.5 high | 승인한 동일 계획 재사용 |
| 편집 | Astra 6.3 high | 고난도 구간만 xhigh. 기존 Sol 경로와 비교 |
| 제작 보조 | 필요 시 Sonnet 5.5 low/medium | 텍스트·에셋 제안만 |
| 기술 검수 | Local + 별도 Astra medium | 고위험 high. 편집 세션과 분리 |
| 연출 검수 | Fresh Opus 5.5 high | medium은 품질 비교 후 판단 |
| 마감 | Local + 필요 시 검증된 Codex Worker | 실제 프로젝트 복원과 감각 검수 유지 |

짧은 편집은 동일 세션을 재사용할 수 있다. 긴 편집은 EDL, lock, 미결 구간, 사용한 자료, 남은 예산을 인계한다. 맥락 압축 위험이나 누적 이미지 증가 시 checkpoint를 남기고 Writer 반환 후 새 세션으로 이어간다. 상세 출력은 승인한 로컬 증거 경로에 두고 요약과 필요한 시트부터 읽는다. 필수 감각 검증을 예산 때문에 표본으로 축소하지 않는다.

- Quality가 제안 기본값이다. Fast는 검증된 저위험 반복 포맷만, Premium은 명시적으로 선택한 고난도 작업만 허용한다. 어떤 프로필도 필수 게이트를 낮추지 않는다.
- v5 제안은 Fast·Quality 자동 수정 최대 1회, Premium 최대 2회다. 후보 동결 후 결함을 모아 시작한 수정 묶음마다 Run 전체에서 1회 차감한다. **복잡한 정밀 반환은 모든 프로필에서 Run당 최대 1회**이며 자동 수정에도 포함한다. Premium 두 번째는 비정밀 수정에 한한다. 재개·새 후보·Worker 교체로 초기화하지 않는다.
- **정밀 반환**은 현행 v4 계약과 같이 복잡한 재작업, 실질적 마스킹, 음성 싱크 결함을 묶어 정밀 편집 Worker에게 되돌리는 수정 묶음이다. lock과 마스크를 바꾸지 않는 자막 문구·위치, 단일 cue 타이밍 같은 bounded 수정은 비정밀 수정이다. 한 묶음에 정밀 항목이 하나라도 있으면 정밀 반환으로 보고, 같은 bundle_ref로 auto_repair와 precision_return counter를 각각 1 차감한다. 사용자가 새로 요청한 제한된 수정은 자동 수정 한도를 차감하지 않고 원장에 kind=user_request, counter=auto_repair, delta=0으로 기록한다. 그 수정 후보에서 나온 결함의 자동 수정은 같은 Run 한도에서 차감한다.
- 최초 전체 검수 1회 후 변경 범위를 재검증한다. 중대한 변경에는 새 독립 검수가 필요하다. 예산이 부족하면 차단한다. P2는 기존 수정에만 포함하고 P3는 요청이 없는 한 종료한다.
- 실행 전 시간·관측 가능한 사용량·렌더·기술 재시도 한도와 필수 QA 예비분을 정한다. 한도가 미정이면 자동 추가 시도를 허용하지 않는다. 기술 재시도와 내용 수정은 별도 계산한다. 비용 한도에 닿으면 선택 작업부터 중지한다. 무단 유료 API, persistent mode, 무제한 재시도는 허용하지 않는다.

## 9. 전환과 유지보수

첫 적용 범위는 기존 편집·렌더·CapCut 도구가 확인된 지정 프로젝트 한 곳으로 제안한다. 해당 프로젝트에서 EDL 적용부터 실제 복원까지 검증한다. 빈 설치 환경에서는 Skill 탐색과 상대 참조, 기능 점검, 미지원 시 안전한 중단을 검증한다. 범용 편집 엔진과 독자적인 CapCut 생성기 개발은 별도 범위다. CapCut 타임라인 정규화 비교기도 기존 도구가 없으면 별도 승인 범위다. 그동안 재포장 동일성은 재렌더 디코딩 비교로만 판정하고, 두 방법 모두 불가하면 재포장 예외를 적용하지 않는다. 지정 프로젝트나 필요한 도구가 없으면 해당 통합 시험을 BLOCKED로 기록한다.

[검증 문서](VALIDATION_V5.md)의 비교와 회귀 조건을 통과하고 사용자가 전환을 승인할 때까지 v4 기본값을 유지한다. 회귀 시 신규 요청의 v5 선택을 중지하고 검증된 v4 설치본으로 복귀한다. 진행 중인 v5는 기록된 버전으로 보존한다. 재개가 안전하지 않으면 소유자와 마지막 유효 후보를 남기고 멈춘다.
