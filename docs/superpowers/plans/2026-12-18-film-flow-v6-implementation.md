# Film Flow v6 구현 계획

> **For agentic workers:** 구현을 별도로 승인받은 후 superpowers:executing-plans 또는 superpowers:subagent-driven-development로 작업 단위별 진행한다. 리뷰 단계에서는 실행하지 않는다.

**Goal** — 기본 Balanced와 선택형 핵심 장면 A/B 비교를 기존 Run과 격리해 도입한다.

**Architecture** — 단일 역할 정책과 버전별 상태 계약을 사용한다. Quality First만 두 비교 영상의 관찰 근거를 본편 진입 조건으로 추가한다.

**Tech Stack** — Orca, Python unittest, Ruby YAML, JSON, FFmpeg, CapCut. v6 전용 opencv-python-headless와 numpy는 T0에서 격리·고정한다.

## Global Constraints

Astra 6.2 xhigh 소유, timeline writer 1명, 정밀 반환 최대 1회, 자동 강등 금지. 미디어·비용·커밋·릴리스 권한은 별도다.

2026-12-18 · Revision 6 · 구현 기준 · 미착수 · 기준 cc329a1

[설계서](../specs/2026-12-18-film-flow-v6-design.md)의 R1–R9을 구현 단위로 나눈다. S는 skills/film-flow/이다. 경로 앞에 S/가 없으면 저장소 루트 기준이다. 신규 파일명은 제안이다. D1–D3을 기본 정책으로 적용한다. 이 계획은 실행 지시나 배포 승인이 아니다.

## 0. 기준선과 의존 관계

아래 작업별 상세 조건은 마지막 절과 함께 적용한다. T0의 변경 전 보존을 마치기 전에는 기존 Skill 파일을 편집하지 않는다.

순서는 T0 → T0.5 → T1 → T2 → T3 → T4 → T4.0a → T4.0b → T4.1 → T4.2 → T4.5 → T5 → T5.1 → T6 → T6.5 → T7이다. 승인 없는 외부 시험은 BLOCKED로 남기고 독립적인 로컬 개발만 계속한다. 릴리스는 T7까지 보류한다. 각 작업에서 실패 테스트 → 최소 구현 → 대상 테스트 → 전체 회귀 → 변경 검토 순서를 지킨다. 테스트 실패와 환경 누락을 구분한다.

```sh
git status --short
git rev-parse HEAD
python3 -m unittest discover -s tests -p 'test_*.py'
ruby -c skills/film-flow/scripts/dispatch_check.rb
```

- [ ] **T0 · 기준선 보존**. README.md, README.ko.md, S/SKILL.md, S/workflow.yaml, S/references/{stages,review,local-checks,experiment}.md를 대조한다. 기존 미커밋 docs/validation.md, docs/superpowers/, evals/v4-r11-r12.sha256를 덮어쓰지 않는다. tests/test_edit_checks.py, tests/test_workflow_contract.py와 tests/test_v5.py에 기존 호출·재개와 실험 승인 경계 회귀 사례를 확보한다. v4 현행 계약과 legacy/v4가 같은지 가정하지 않는다. 원래 digest로 재개할 수 없으면 보류한다.

- [ ] **T0.5 · R2/D1**. 신규 tests/test_v6_capabilities.py와 S/references/capabilities.md에 역할별 검증표를 둔다. 승인된 합성 소스에 숨긴 움직임·음향 신호의 순서와 프레임 구간을 독립 정답으로 보존한다. 실제 Orca worker 경로의 요청·실효 설정과 매체 입력, 감각별 관찰과 별도 1배속 검증, 해당 청취를 대조한다. 시트 분석은 §9에 따라 직접 인정한다. 재생·청취 판정에서는 시트, 전사, 실행 로그만 제출한 응답을 거절한다. 실효값 미상·환경 변경은 재검증한다. 모델 선정 불가 시 사용자 동의·거절·미응답을 분리한다. Hydrogen 미검증 시 두 모드를 보류한다. Neon 또는 Terra 미검증 시 QF 출시를 차단한다. Balanced는 Terra 활성화 전 v4 대조군과 Hydrogen을 포함한 v6 시험군을 분리한다. 도구 검증용 제한된 probe 권한은 본편 권한과 분리한다.

## 1. 신규 진입과 역할 선택

- [ ] **T1 · R1**. 신규 tests/test_v6_modes.py에서 새 호출, 예시, live packet, 재개, v5 명시 요청을 분리한다. 먼저 미지의 값·중복·모드 충돌·미출시 요청이 Run 생성 전에 거부되는 테스트를 작성한다. S/SKILL.md 및 신규 S/references/modes.md에 우선순위를 적고 S/workflow.yaml의 v4 루트와 experiment 키를 그대로 둔다. 신규 S/workflow-v6.json에 공통 역할과 모드별 차이를 두고 신규 S/release.json의 출시 플래그는 둘 다 false로 시작한다. v4 workflow.yaml을 수정하지 않는다. 신규 S/scripts/v6_policy.py에 부작용 없는 모드 결정 함수를 둔다. 입력은 호출 종류·명시 모드 목록·기존 바인딩·출시 상태·검증된 trial_grant, 출력은 route, mode, reason이다. 외부 호출은 coordinator만 한다. 기본 전환은 T7까지 꺼 둔다.
- [ ] **T2 · R2**. S/scripts/dispatch_check.rb에 version 6의 분기만 추가한다. 별도 owner 전용 S/scripts/snapshot_v6.py가 새 Run의 버전별 파일 묶음을 원자적으로 복제하고 해시를 고정한다. 재개는 해당 묶음에서만 검사한다. 읽기 전용 검사기는 snapshot 루트와 해시를 검증한다. v6 JSON에서 공통 역할과 모드별 override를 병합하고 미등록 역할·알 수 없는 mode·잘못된 effort·정책 해시 변경을 거절한다. 모드 결정과 역할 결정의 정책 원본은 JSON 하나로 제한한다. 기존 --confined 검사와 v5 승인을 우회하지 않는다. 신규 S/references/model-routing.md에 provider ID, 실제 설정 확인, 예산·권한과 필수 모델 부재 처리를 기록한다. tests/test_edit_checks.py에서 실제 Ruby CLI에 임시 JSON을 전달해 MATCH와 runtime_checked를 따로 검사한다. Python과 Ruby가 같은 모드 fixture로 일치하는지 확인한다.

```sh
python3 -m unittest discover -s tests -p 'test_v6_modes.py'
python3 -m unittest discover -s tests -p 'test_edit_checks.py'
ruby -c skills/film-flow/scripts/dispatch_check.rb
```

## 2. 복구와 편집 분기

- [ ] **T3 · R6**. S/scripts/run_state.py의 잠금·원자적 저장·digest 처리를 검토한다. 기존 contract.json은 v5용으로 유지하고 신규 S/scripts/contract_v6.json을 명시적 버전으로만 선택한다. v5 전역 FLOW가 v6에 섞이지 않도록 계약을 호출 단위로 전달한다. 실제 worker 상태는 Orca 조회가 우선이다. 신규 tests/test_v6_state.py에서 중복 receipt, 동시 writer, 불명확한 start, 다른 Run의 decision, stale hash, 재개 시 반환 이중 차감을 거절한다. 장애 직전·직후 상태를 다시 읽어 같은 결정이 한 번만 적용되는지 확인한다.
- [ ] **T4 · R3**. 신규 S/scripts/timebase_v6.py로 두 모드의 Fraction 계획 검증을 분리하고, S/scripts/edit_plan.py의 정수 FPS 진입점을 거치지 않는다. S/references/stages.md의 기본안 및 논쟁 구간 검사를 재사용한다. 위험 신호 → Terra 배정 범위와 불필요 시 NOT_RUN 근거를 기록한다. 테스트에서 complex=true에서 Opus xhigh를 유지한다. 기본 입력은 비교 렌더 0회, 위험 입력은 Sol 필수 및 정책에서 활성화된 Terra 필수, 두 입력 모두 보호 프레임 검수 필수여야 한다. 기존 plan 검사 규칙은 변경하지 않는다.
- [ ] **T4.0a · R8**. 시간축 검증 후 로컬 움직임 측정과 저신뢰 구간 표시. 세부 인터페이스는 마지막 절을 따른다.
- [ ] **T4.0b · R9**. 모든 프레임의 경계 후보 수집, 전환 유형 검증과 강제 표본 생성. 두 작업 모두 T3 상태 기계의 PREPARED → PLANNED 전에 수행한다.
- [ ] **T4.1 · R3–R4**. 신규 S/scripts/sampling.py의 select_frames(pts, candidates, motion, priorities, policy)는 정렬된 sampling_manifest를 반환한다. 기존 media.py의 디코딩을 재사용하되 유리수 시간축을 보존한다. tests/test_v6_sampling.py에서 2fps 사이의 짧은 컷, 정지·팬·점멸·디졸브, 경계 중복, 마지막 프레임, VFR 누락, 보호 구간 전수 검사를 검증한다. 고정 1/2/5/10fps와 비교하고 누락 시 승격한다.
- [ ] **T4.2 · R2–R4**. S/workflow-v6.json에 두 모드의 Hydrogen high, 선택 또는 필수 Neon high, 조건부 Carbon high를 정의한다. tests/test_v6_modes.py에서 정책별 필수 역할, 실효 모델, 승인 범위 초과, 외부 제공 거절을 확인한다. 신규 tests/test_v6_audio.py에서 PCM 신호 개수와 발화 해석을 분리하고 모델이 로컬 시간 측정을 덮어쓸 수 없도록 검사한다. 동일 표본을 받은 두 분석자는 각자 관찰과 추론을 분리한다.

- [ ] **T4.5 · R4**. 신규 S/scripts/scene_render.py와 tests/test_v6_render.py로 격리된 v6 렌더 경로를 만든다. 기존 media.py의 무음·정수 FPS 계약은 보존한다. v6 전용 plan 검증에 Fraction을 사용하고 FFmpeg 또는 승인된 편집기의 유음 렌더를 ffprobe와 전체 디코딩으로 대조한다. 24/1, 30000/1001, 60000/1001에서 연결부·자막·오디오 경계, 의도된 무음 대조, 한쪽 음향 소실, VFR 매핑 누락을 시험한다. 스트림 유무와 신호 검사 결과를 입력 해시에 연결한다. 임의 audio_applicable=false는 거절한다.

- [ ] **T5 · R4**. 신규 tests/test_v6_pair.py에 먼저 아래 판정표를 작성한다. S/scripts/media.py, check_render.py, evidence.py의 기존 기능을 확인하고 신규 S/scripts/scene_pair.py에는 쌍의 동일 조건·증거·선정 검증만 둔다. 렌더 작업은 Sol이 수행하고 검증기가 worker를 시작하지 않는다. 두 EDL과 렌더를 분리하고, 실제 내용의 차이 및 동일 연결부를 확인한다. 중립 검수 패킷에 원래 A/B 이름·파일명·추천이 노출되지 않는지 검사한다. 해시와 프레임 매핑을 확인해 선택 EDL의 본문 범위만 합친다.

상태 경로는 공통 PREPARED → PLANNED 뒤 Balanced는 EDITING으로, Quality First는 PAIR_RENDERING → PAIR_VERIFIED → OBSERVED → SELECTED → EDITING으로 진행한다. 실패하면 마지막 유효 상태와 보류 사유를 함께 기록하고 필수 근거가 추가된 뒤에만 재개한다.

| 테스트 입력 | 기대 결과 |
|---|---|
| 무음 합성 장면, 서로 다른 순서, 유효한 관찰 fixture | 청취 비적용 사유 기록, 선택 EDL 한 개만 반영 |
| 대사 장면에서 한 영상의 청취 기록 누락 | BLOCKED, 승자 없음 |
| B 누락, 깨진 영상, 보호 누락, 다른 FPS, 동일 내용 재인코딩 | 각각 선정 불가, 본편 편집 미시작 |
| 두 안 모두 적합하고 동점, X/Y 순서 반전 | 매번 원래 A 선택 |
| 두 안 모두 창작 필수 조건 탈락 | 보류, 자동 세 번째 렌더 없음 |
| B가 우세, 연결부 포함 비교 영상 | B EDL 적용, 연결부 중복 0프레임 |
| 선정 뒤 연결부 변경, 재비교 예산 소진 | 기존 선택 무효, 추가 작업 보류 |

```sh
python3 -m unittest discover -s tests -p 'test_v6_*.py'
python3 -m unittest discover -s tests -p 'test_media_pipeline.py'
```

실제 로컬 렌더 검증은 임시 디렉터리의 합성 영상과 생성음만 사용한다. 테스트 더블은 상태 검증에만 사용하고 실제 재생·청취 PASS로 기록하지 않는다.

## 3. 통합, 평가, 복구

- [ ] **T5.1 · R8–R9**. 양 모드에서 Lock 전 타임라인 대조와 렌더 후 독립 검사를 구현한다. QF의 verify_applied를 공통 검사 앞에 연결한다.
- [ ] **T6 · R5–R6**. S/references/review.md, stages.md, mac-handoff.md와 S/scripts/review_cut.py에서 기존 판정 의미를 보존한다. 후보 고정 → 기술 및 지정 화면 검수 → 새 Opus → owner 승인 → 패키징 순서를 강제한다. tests/test_v6_state.py와 신규 tests/test_v6_delivery.py에서 동일 planner 세션, 기술 미승인, 해시 불일치, 수정 후 판정 재사용, 신규 S/scripts/delivery_manifest.py에서 비교본 ZIP 유입, D2 재개를 검사한다. 실제 Mac 복원 및 재생은 별도 증거로 둔다.
- [ ] **T6.5 · R2/R7**. scripts/run_usage.py와 tests/test_run_usage.py에 antigravity 항목을 추가한다. 검증된 사용량 자료가 없으면 해당 provider만 unavailable로 반환한다. Codex·Claude 합계를 보존하고 부분 집계임을 표시한다. 중복 dispatch, 다른 Run, 미등록 provider는 거절한다. 실제 Neon worker 경로를 승인된 자료로 검증한 뒤에만 QF에 사용한다.

- [ ] **T7 · R7**. 전체 회귀와 git diff --check를 실행한다. README 양 언어와 CHANGELOG.md에 실제 허용된 호출만 문서화한다. 별도 승인된 고정 fixture에서 T0.5의 역할별 입력·실효 설정·관찰 경로를 재확인한다. 실패한 역할은 대체하지 않는다. 이후 모델 한 개씩 변경한 시험과 통합 모드 비교를 구분한다. 승인된 예산·반복 수·판정 기준이 없으면 실험을 시작하지 않는다. 정상 속도 시청과 청취 가능한 평가자만 사용하고 X/Y 제시 순서를 교차 배정한다. 동률률, 기본안 채택률, 사람·모델 판정 경로, 완료된 짝별 결과와 누락 사유를 공개하고 D3 순서로만 출시를 제안한다.

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
git diff --check
git status --short
```

**출시 경계**. scripts/package.py는 HEAD를 읽어 dist를 갱신한다. 미커밋 구현의 검증에 사용하지 않는다. 별도 커밋·릴리스 승인 후 깨끗한 해당 revision에서만 `python3 scripts/package.py`를 실행해 manifest를 확인한다. 기존 설치, 전역 설정, 배포는 자동 변경하지 않는다. 결함 시 신규 진입만 이전 승인 버전으로 돌리고, 진행 중 Run은 기존 계약으로 재개하거나 보류한다. 후보·영수증·승인 기록은 보존한다.

**완료 조건**. R1–R9별 테스트 결과와 미검증 경계, 독립 검토 결과, D1–D3 적용 결과, 실제 사용량과 실패 내역을 인계한다. 테스트 통과와 실제 편집 품질 및 출시 승인을 분리한다.

## 부록 · 구현 인터페이스와 작은 테스트 단위

아래 함수는 신규 제안이다. 모든 dict는 설계서 5절 필드를 따르며 누락된 필수값은 성공으로 해석하지 않는다.

- [ ] T1 — v6_policy.py의 `resolve_mode(request: dict, release: dict) -> dict`가 route, mode, reason을 반환하도록 한다. 아래 예제를 tests/test_v6_modes.py에 넣고 실패 원인이 신규 함수 부재인지 확인한 다음 모드 해석만 구현해 재실행한다.
- [ ] T2 — dispatch_check.rb의 version 6 패킷에 mode, role, requested, policy_sha256, 반환 시 actual을 포함한다. 승인 fixture에 한해 정상 요청은 MATCH, 실제 모델만 바꾼 요청은 BLOCKED인지 비교한다.
- [ ] T3 — run_state.py의 신규 `advance_v6(state: dict, event: dict, contract: dict) -> dict`는 전체 이벤트 원장에서 같은 Run·event_id와 payload 해시를 찾으면 중복 기록을 만들지 않는다. 같은 ID와 다른 payload는 거부한다. 저장 잠금 안에서 최신 revision을 다시 확인한다.
- [ ] T4 — v6_policy.py의 `visual_ranges(mode: str, risks: list, frames: int, terra_enabled: bool) -> list`에서 100프레임 무위험 입력의 결과가 Balanced는 빈 목록, Quality First는 [[0,100]]인지 검증한다.
- [ ] T5a — scene_pair.py의 `verify_pair(pair: dict) -> dict`로 두 파일의 실제 해시와 출력 조건을 대조한다. 누락·변조·보호 실패 시 PAIR_VERIFIED로 진행할 수 없어야 한다.
- [ ] T5b — 같은 파일의 `select_scene(pair: dict, observations: dict, criteria: list) -> dict`는 검증된 쌍과 관찰 기록으로 decision을 만든다. X/Y 교환 전후 selected_edl_sha256가 같은지 확인한다.
- [ ] T6 — advance_v6에 이전 후보의 review_refs를 새 render_sha256와 함께 입력해 승인이 거부되는지 확인한다. 같은 후보의 모든 필수 PASS 대조군만 패키징으로 진입한다.
- [ ] T7 — 각 모드별 release 플래그 조합을 T1 테스트에 추가한다. Balanced 미출시 상태에서 Quality First만 활성화한 설정은 거부한다.

```python
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from v6_policy import resolve_mode

class ModeTests(unittest.TestCase):
    def test_default_and_unreleased(self):
        release = {"balanced": True, "quality-first": False}
        request = {"kind": "new_creative", "modes": []}
        self.assertEqual(resolve_mode(request, release)["mode"], "balanced")
        request["modes"] = ["quality-first"]
        self.assertEqual(resolve_mode(request, release)["route"], "BLOCKED")
```

## 부록 · T3 상태 전이와 회귀 기준

contract_v6.json에 아래 허용 전이만 선언한다. 작업별 승인·증거는 설계서 4–15절을 따른다. 시작과 복구 시 요청 영수증 및 현재 권한을 재확인한다.

| 현재 | 다음 | 조건 |
|---|---|---|
| PREPARED | PLANNED | 권한·분석·기준 고정 |
| PLANNED | EDITING / PAIR_RENDERING / WAIT_SCOPE | Balanced / QF 두 안 / 의미 있는 대안 없음 |
| WAIT_SCOPE | EDITING / CANCELLED | 단일안 명시 승인과 exception_ref / 거절 |
| PAIR_RENDERING | PAIR_VERIFIED | 두 arm의 완료 영수증과 QC, 해시 일치 |
| PAIR_VERIFIED | OBSERVED / WAIT_HUMAN | 검증된 직접 관찰 / 선정 모델 부재 |
| WAIT_HUMAN | OBSERVED | 사용자 동의와 양쪽 관찰 증거 확보, 거절·미응답 시 대기 |
| OBSERVED | SELECTED | 기준별 비교와 mapping 검증 후 결정, 둘 다 탈락하면 보류 |
| SELECTED | EDITING | pair와 선택 EDL 고정 |
| EDITING | LOCKED | QF는 본문 EDL·프레임 대응 또는 승인된 단일안 검증, Balanced는 기본 계획 검증. 공통 T5.1 PASS 필수 |
| LOCKED | PRECISION / FROZEN | 정밀 작업 필요 여부 |
| PRECISION | FROZEN | writer 해제와 후보 고정 |
| FROZEN | TECH_OK | 렌더 경계 재검증 및 기술·지정 화면 검사 통과 |
| TECH_OK | DIRECTION_OK | 동일 후보와 해시, 새 Opus 분석 및 직접 재생·필요 청취 PASS |
| DIRECTION_OK | ACCEPTED | owner 승인 |
| ACCEPTED | DELIVERED | 최종 동일성과 manifest, 요청된 모든 납품 검사 통과 |
| EDITING부터 ACCEPTED까지(구조 변경 또는 선택 영향 시) | EDITING / PAIR_RENDERING | 선택 유지 가능한 수정 / 선택 영향 변경. 기존 승인 폐기와 D2 예산 확인 필수 |
| 모든 비종료 상태 | BLOCKED / CANCEL_PENDING | 실패 또는 권한 부족 / 명시 취소. writer 상태를 확인하고 기록 |
| CANCEL_PENDING | CANCELLED | 실제 종료와 writer 해제 확인 |
| TECH_OK | WAIT_PLAYBACK | 새 Opus 표본 연출 분석 PASS, 직접 화면 재생 불가 |
| WAIT_PLAYBACK | DIRECTION_OK | 동일 후보 사용자 1배속 전체 시청 및 해당 청취 PASS |
| FROZEN / TECH_OK / WAIT_PLAYBACK / WAIT_AUDIO / DIRECTION_OK | REPAIRING | §15 경미 결함, Sol 단독, 별도 예산 잔여 |
| REPAIRING | FROZEN | writer 해제, 동일 Lock, 새 후보와 빈 review_refs |
| TECH_OK | WAIT_AUDIO | Opus 화면 PASS, 유음 청취 미검증 |
| WAIT_AUDIO | DIRECTION_OK | 명시 동의 및 같은 후보 사용자 청취 PASS |
| FROZEN / TECH_OK / DIRECTION_OK | PRECISION | 구조·선택 근거 불변, 검수 결함으로 승인된 정밀 반환 1회 |
| TECH_OK | ACCEPTED | §15의 기존 DIRECTION_OK와 기술 수정 예외 증명, Sol 재검증 및 owner 승인 |
| BLOCKED | 마지막 유효 상태 / PLANNED | 원인 해소 후 유효 증거만 복원 / 두 안 탈락 후 재기획 승인 |

DELIVERED와 CANCELLED는 종료 상태다. 모드 변경 요청은 상태를 바꾸지 않고 기존 Run 유지 또는 별도 새 요청을 안내한다. 새 요청도 writer 해제 전에는 동일 범위에 착수하지 않는다.

### 보완 테스트 체크리스트

- [ ] T1–2 — release=false 상태의 정확히 일치한 trial_grant만 예외 허용한다. request에는 trusted grant 조회 결과와 기대 target·버전·예산·정책 digest를 별도로 전달한다. 단순 문자열, 만료, 재사용 범위 초과, 타 fixture를 거절한다. 플래그 변경 및 신규 정책 배포 뒤에도 기존 v4와 v6 snapshot은 재개되고 변조본은 거절돼야 한다.
- [ ] T3 — A 성공 후 B의 응답이 유실된 경우 동일 request 조회 전 재실행 0회, 완료 확인 시 추가 과금 0회, 실패 확인 시 부분본 폐기 표시와 승인된 B만 재시도한다. 기록 저장 후 응답 유실, 중간에 다른 이벤트가 끼어든 중복, writer 미해제도 시험한다.
- [ ] T5 — 중립 사본의 mtime·태그·경로 단서, parent 또는 planner 세션 재사용, 다른 pair의 관찰, 기준 누락, 원래 A/B 역매핑을 거절한다. 승인된 단일안 예외는 비교 성공 집계에서 제외한다. 실패 시 결정은 selected_edl_sha256=null이다.
- [ ] T6 — 본편에서 추출한 본문 EDL과 결정의 불일치 및 비교본의 ZIP 내 이름 변경 유입을 거절한다. 범위 밖 수정은 재비교 0회, 비교 축 변경은 새 승인 필요, 정밀 반환을 썼어도 별도 승인된 비정밀 재비교는 가능해야 한다.
- [ ] T7 — Ruby 부재 등 skip 건수와 이유를 기록하고 필수 검사 skip은 출시 통과로 처리하지 않는다. 전체 시험은 저장소 루트에서 실행한다. 신규 테스트 파일별로 아래 명령의 패턴을 해당 파일명으로 바꿔 실패와 통과를 모두 확인한다.

```sh
python3 -m unittest discover -s tests -p 'test_v6_capabilities.py' -v
python3 -m unittest discover -s tests -p 'test_run_usage.py' -v
python3 -m unittest discover -s tests -p 'test_v6_*.py' -v
```

## Revision 3 구현 및 회귀 추가 조건

- [ ] T0.5 — 설계 §9의 여섯 능력을 경로별로 기록한다. 합성 원본·무음 대조·정지화면을 분리하고 블라인드 입력의 정답과 시각을 대조한다. 직접 입력 영수증 없는 자기 보고와 추출 도구 결과는 원본 관찰 PASS가 아니다. Opus 직접 시청만 통과하면 무음 허용, 유음 청취 불가 시 WAIT_AUDIO, 시트만 통과하면 WAIT_PLAYBACK, 사용자 거절·다른 후보·표본 미검증 시 승인 불가를 시험한다.
- [ ] T1–2 — 신규 evals/v6.json에 자연어, 인용, 중복, 기술 재포장과 QF 충돌을 넣고 기존 eval 수를 유지한다. modes.md에 v6 장면 비교 예외를 명시한다. 신규 tests/test_v6_snapshot.py에서 만료·중복 grant, 재개 시 동일 매핑, 검사 전후 파일 불변, snapshot_sha256 및 terra_enabled 변조를 검사한다.
- [ ] T3 — CLI도 저장된 버전으로 원장을 재생한다. 전체 ID 집합 대조, live 지속 및 취소 중 재실행 0회, B 사전 예산 0/1과 재시도 상한, 초기 정밀 작업 0회·반환 1회·두 번째 반환 거부를 검증한다.
- [ ] T4–4.5 — timebase_v6.py를 양 모드의 계획과 렌더 검증에 공유한다. 신규 tests/test_v6_timebase.py에서 30000/1001 본편과 60000/1001, 1프레임 누락·중복, 경계 샘플 드리프트를 검사한다.
- [ ] T5 — owner 전용 scene_pair.prepare_blind가 X/Y를 배정하고 사본을 만든다. select_scene은 검증된 capability 기록과 실제 환경, x_sha256/y_sha256을 대조한다. CLI 변경과 재추첨을 거절한다. verify_pair에 공통 연결부와 handle 검사를 추가하고 WAIT_SCOPE 거절 시 취소를 시험한다.
- [ ] T6 — T5.1에서 QF의 scene_pair.verify_applied(decision, timeline, timebase)가 Lock 직전에 호출됐는지 검증한다. 디졸브·L컷·J컷·음악 꼬리 및 전환을 적용한 결과를 트랙별 대조한다. 본문만 복사하거나 context를 중복 적용한 경우 실패해야 한다. 제한된 기술 수정과 연출 변경의 승인 경로를 분리한다.
- [ ] T7 — Balanced 기준 실험에서 Terra 비활성을 고정한다. 증거 없는 능력·사용량을 PASS나 0으로 표시하지 않는다. 실제 Probe의 경로별 결과와 미검증 경계를 출시 판단에 첨부한다.

## Revision 4 평가 추가 조건

- [ ] T0.5 — 모델별 원본 입력과 표본 분석 능력을 분리한다. 이전 합성 자료의 2개 신호와 무음 대조를 로컬 회귀에 재사용한다. 공개된 정답을 새 블라인드 평가에 쓰지 않는다.
- [ ] T6.5 — provider별·모델별 시간 초과와 재시도 비용을 별도로 기록한다. 동일 원본의 중복 분석에 대한 비용을 포함한다.
- [ ] T7 — 허용된 실사 구간의 컷을 모델 응답 전에 고정한다. 동일한 시간표와 표본에서 세 모델의 독립 연출안을 수집한다. 기본 루브릭은 화면 근거·흐름 설명·구체적 편집 지시·관찰 한계 각 0–2점이다. 0은 누락 또는 반증, 1은 부분 충족, 2는 구체적인 근거와 일치다. 독립적 사람 선호 평가와 구분한다. 전송본에는 원본 경로·음성·사적 정보가 없어야 한다.
- [ ] 회귀 명령은 python3 -m unittest discover -s tests -p 'test_v6_*.py' -v 이다. 실제 검증 보고서와 별도로 구현 후 실행한다. 단일 실사 예비 시험으로 release 상태를 변경하지 않는다.

## Revision 5 · 실행 단위와 테스트 계약

[실사 보고서](../specs/2026-12-18-film-flow-v6-hawaii-probe.md)는 탐색적 근거다. 영상·프레임·개인 경로는 저장소 fixture에 넣지 않는다. T 번호는 개발 순서다. Run에서는 정책·권한 확인 → 전수 스캔 → 표본 생성 → 각 역할 분석 → 기획 → 모드별 편집 → Lock 검증 → 렌더 및 독립 검수 순이다.

### T4.0a — motion_report

- [ ] 신규 tests/test_v6_motion.py에 고정 seed의 특징점 패턴, 좌우 이동, 확대·축소, 정지, 미세 흔들림, 전경 가림, 텍스처 없는 화면을 만든다. 각 축의 부호와 PTS 기반 지속 시간을 먼저 단언한다. 테스트 설정은 production 기본값과 분리한다.
- [ ] 신규 S/scripts/motion_v6.py의 estimate_pairs(frames, pts, masks, policy)와 summarize_motion(pairs, ranges, axis, sign, policy)를 설계 §12에 맞춰 구현한다. frames는 표시 순서의 축소 프레임 스트림이다. 유한한 윈도우만 유지하고 절대 프레임 번호를 보존한다. T0의 격리된 OpenCV와 NumPy를 사용한다. 사용 불가 시 모델 추론으로 대체하지 않는다.
- [ ] 합성 수평 변위 [+2,+2,−3,−3]에서 반대 방향 누적량은 s=−1일 때 4px를 폭으로 나눈 값이어야 한다. 정지 허용치 0, 최소 지속 2프레임에 해당하는 CFR 시간으로 시험하고 반전은 세 번째 쌍 (2,3)의 도착 프레임 3으로 정한다. 중간 UNKNOWN, 시간 불연속, 컷이 있으면 연결하지 않는다. VFR은 서로 다른 시간 간격에서 같은 속도를 복원해야 한다.
- [ ] 원본 1배속 확인 없이 사용자 체감이나 선호를 확정하지 않는다. motion_digest가 달라지면 관련 표본과 편집 근거 재검증을 요구한다.

### T4.0b — 경계 발견과 표본

- [ ] 신규 tests/test_v6_boundaries.py에 1·3·5·8·12프레임 삽입, 유사 구도, flash, 급팬, 페이드, 디졸브를 생성한다. 샘플 위상을 바꿔도 확정된 b−1과 b는 반드시 포함한다. [31,34)는 (30,31),(33,34)를 요구한다. 연속한 두 경계에서 같은 프레임은 한 번만 저장한다.
- [ ] 신규 S/scripts/boundary_v6.py의 detect_candidates(scan, motion_report, policy) → 후보 목록과 resolve_boundaries(candidates, source_map, evidence) → boundary_report를 구현한다. 첫 스캔 후 EDL·모델·보호 구간이 추가될 때마다 영향 구간을 재해석하고 궤적을 분할한다. 후보를 원본으로 확인하기 전에 확정으로 올리지 않는다.
- [ ] 전역 점수 미달이지만 국소 잔차 초과인 입력, 특성점 소실, 원본 누락을 구분한다. 정답을 알 수 없는 양쪽 동일 화면은 자동 PASS 대신 provenance 요구로 이어져야 한다. 모호한 구간의 전수 확인이 불가능하면 BLOCKED다.
- [ ] T4.1의 표본 격자는 원본 시작 PTS에 고정한다. 각 목표 시각에 해당하는 표시 프레임을 선택하고 동률은 시작 PTS가 같은 새 프레임을 택한다. 후보 경계와 대표 프레임을 합친 뒤 source_digest·stream·index 단위로 중복을 제거한다. 로컬 전수 검증과 외부 제공 범위를 독립 확인한다.

### T5.1 — 실제 편집 결과 대조

- [ ] 신규 tests/test_v6_lock.py와 S/scripts/boundary_v6.py에 verify_timeline(plan, timeline, evidence) 및 verify_render(lock, candidate, evidence)를 추가한다. 두 함수는 status, reason, affected_ranges, digest를 반환한다. S/scripts/contract_v6.json과 run_state.py의 전이 가드에서 입력 해시와 검증 역할을 확인한다.
- [ ] Balanced, QF 선정본, QF 단일안 승인 경로 모두에서 [in,out) 첫·끝, 원본 PTS, 오디오 절대 샘플과 효과 소유 범위를 확인한다. 검증된 보간·리버스·정지 프레임은 통과시키고 계획에 없는 1프레임 이동, 잘못된 EDL, 변경된 transition handle은 거부한다.
- [ ] Lock 뒤 PRECISION에서 타이밍 불변 오버레이만 허용할 때는 변경 내역과 동결본을 대조한다. 구조·타이밍 또는 선정 근거 변경 시 D2로 돌아가 새 Lock을 발급한다. 이전 후보의 검증을 재사용할 수 없어야 한다.
- [ ] T6에서 새 Sol이 실제 출력 파일을 다시 읽고 render_sha256을 묶는다. 디코딩 누락·미해결 필수 경계·다른 후보 검증은 TECH_OK와 납품을 차단한다. 같은 근거로 재개할 때 프레임 재전송과 정밀 반환 차감이 중복되지 않아야 한다.

### T7 — 평가와 완료 조건

- [ ] 신규 tests/test_v6_metrics.py로 일대일 경계 매칭, 중복 검출 오탐, 분모 0, 미검출과 시간 오차의 분리, 보정·검증 원본 중복 거절을 검사한다. S/references/local-checks.md와 stages.md에 v6 한정 조건을 기록한다.
- [ ] 별도 권한이 있는 검증 세트에서 고정 1/2/5/10fps와 적응형을 같은 기준으로 비교한다. 보정 자료에 맞춘 15와 24를 운영 설정에 복사하지 않는다. 시험별 사전 기준과 실제 수치를 함께 보고한다. 표본이 적어도 경계·보호 검사에 실패하면 기각한다.
- [ ] 아래 명령을 각 테스트 추가 직후와 구현 후 실행한다. 신규 모듈을 만들기 전에는 통과를 주장하지 않는다. discover 결과가 0건이거나 필수 항목이 skip이면 해당 검증은 미완료다.

```sh
python3 -m unittest discover -s tests -p 'test_v6_motion.py' -v
python3 -m unittest discover -s tests -p 'test_v6_boundaries.py' -v
python3 -m unittest discover -s tests -p 'test_v6_lock.py' -v
python3 -m unittest discover -s tests -p 'test_v6_metrics.py' -v
python3 -m unittest discover -s tests -p 'test_v6_*.py' -v
```

## Revision 6 · 필수 작업에 통합할 인수 조건

아래 테스트는 지정한 단계에서 실패를 먼저 확인하고 최소 구현 후 같은 명령으로 재실행한다. 테스트 누락·skip은 완료로 집계하지 않는다.

### T0 — 기존 실행본 보존과 분석 환경 [M3, H3]

- [ ] 먼저 신규 루트 scripts/archive_contract.py로 cc329a1:skills/film-flow 트리를 원문 바이트 그대로 보존한다. Run별 실제 digest와 대조하고 변경 전 로컬 계약도 신뢰된 파일만 별도 보존한다. 외부 private archive에 버전과 digest로 구분해 원자적으로 저장하고 경로 이탈·symlink·변조를 거부한다. 검증 완료 전 신규 파일로 대체하지 않는다.
- [ ] tests/test_v6_legacy.py에서 신규 진입기와 보관본에 동일한 v4 요청과 v5 승인·거절 fixture를 넣고 원래 검사기에서 exit code, 설정, 해시, 거절 이유가 같은지 확인한다. 새 배포 후에도 이전 Run이 해당 경로를 사용하는지, 잘못된 보관본은 보류되는지 확인한다.
- [ ] 신규 S/scripts/preflight_v6.py와 S/runtime/ 아래 플랫폼별 requirements lock을 준비한다. 프로젝트 전용 venv에서 해시 검증 후 cv2, numpy, FFmpeg·ffprobe 버전과 합성 패턴 LK/RANSAC을 검사한다. tests/test_v6_preflight.py는 import 실패, ABI 불일치, 추적 실패를 skip 없이 BLOCKED로 단언한다. 미지원 플랫폼에서는 출시하지 않는다. 기존 v4 경로는 이 검사를 실행하지 않는다.

### T0.5·T6 — 관찰 경로 [H1]

- [ ] tests/test_v6_capabilities.py에 설계 §9의 역할 행별 PASS·거절 사례를 둔다. 시트에 정답을 낸 Hydrogen은 표본 PASS, 실제 재생 NOT_RUN이다. Sol은 측정 PASS와 사람의 재생 근거를 독립 기록한다. Astra가 시트만 받으면 WAIT_HUMAN이다.
- [ ] tests/test_v6_state.py에서 Opus 표본 PASS만으로 DIRECTION_OK가 되지 않는지 검증한다. WAIT_PLAYBACK 이후 동일 후보 사용자 전체 확인, 무음 확인, 청취 누락, 확인 거절, 다른 후보 확인, 모델 표본 FAIL을 각각 검증한다. 사람의 판정은 후보 검사에만 반영한다.

### T1–T3 — 정책 일치와 예약 [M1, L2, L3]

- [ ] Python json과 Ruby JSON의 중복 키 거절을 명시적으로 구현한다. 동일한 role map, raw digest, 타입과 거절 fixture를 tests/test_edit_checks.py에서 대조한다. YAML alias, 중복 키, NaN, true를 정수로 준 경우를 포함한다. v4 YAML 파서는 보존한다.
- [ ] visual_ranges는 Terra 배정 전용이다. Balanced 비활성은 빈 목록, 활성은 위험 범위, QF 활성은 전체 범위다. QF 비활성 설정은 진입 전에 거절한다. Sol의 보호 검사는 이 결과로 생략하지 않는다.
- [ ] 신규 S/scripts/grant_ledger.py가 owner 전용 단일 호스트의 공유 SQLite 트랜잭션으로 reserve, settle, release를 구현한다. 신규 tests/test_v6_grant.py에서 별도 프로세스 두 개의 단일 사용 경쟁, 생성 응답 유실, 동일 ID 재개, 다른 payload, 만료, DB 오류를 확인한다. T1은 부작용 없는 해석만 수행하며 T3 예약 후에만 Run을 생성한다. 같은 Run의 재개는 기존 정산을 조회한다.

### T4·T4.5·T5.1·T6 — 최종 시간축 [M2, L1]

- [ ] S/scripts/timebase_v6.py에 source_at, audio_boundary, protection_span, srt_ms를 구현한다. 신규 S/scripts/check_render_v6.py가 이 함수를 호출해 실제 출력의 PTS, 보호 전 프레임, 큐, 오디오를 대조한다. 기존 정수 FPS 검사기에 v6 값을 반올림해 넣지 않는다. verify_render 및 납품 검사까지 결과 해시와 실패를 전파한다.
- [ ] tests/test_v6_timebase.py와 tests/test_v6_lock.py에서 60000/1001→30000/1001 정속 출력 0,1,2가 입력 0,2,4와 대응하는지 단언한다. offset +0.125초와 −0.125초에서 t=1초, 48kHz의 원본 샘플은 각각 42000과 54000이다. 첫 프레임 보호, 마지막 부분 겹침, SRT 반올림 뒤 0길이, 오디오 원점 누락, 임의 1프레임 변위를 검사한다.
- [ ] 반전은 쌍 (i−1,i)의 도착 프레임 i로 기록한다. 수면·하늘·전경 가림과 저신뢰 구간을 보정·검증 세트에 각각 배치한다. 효과가 있어 픽셀 대조가 어려우면 원본 매핑과 효과 provenance를 요구한다.

### T3·T6 — 제한된 수리 [H2]

- [ ] 계약과 advance_v6에 REPAIRING을 추가한다. 검수 결과를 기록한 직후 실패 항목을 분류하고 상태표에 따라 수정 또는 BLOCKED로 전이한다. DIRECTION_OK를 받기 전 기술 수정은 새 Opus를 건너뛸 수 없다. 기존 DIRECTION_OK가 있어도 내용 영향이 불명확하면 반드시 재검수한다.
- [ ] tests/test_v6_state.py에서 정밀 반환 소진 후 SRT 겹침 1회 수리, 같은 요청 재개, 두 번째 수리 차단, 이전 review_refs 거절을 검증한다. lock_id 동일, candidate_id 변경, remaining_returns 불변, remaining_repairs 1→0을 단언한다. 동일 MP4에 SRT만 교체해도 이전 사용자 승인을 새 후보로 복사할 수 없다.

```sh
python3 -m unittest discover -s tests -p 'test_v6_*.py' -v
python3 -m unittest discover -s tests -p 'test_edit_checks.py' -v
python3 -m unittest discover -s tests -p 'test_*.py' -v
```
