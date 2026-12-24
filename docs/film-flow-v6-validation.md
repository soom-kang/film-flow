# Film Flow v6 · Revision 6 구현 검증

2026-12-18 KST · 기준 cc329a1 · 로컬 회귀 PASS · 출시 BLOCKED

기존 42개 테스트가 구현 전에 통과했다. 구현 후 전체 117개가 통과했고, 이 중 test_v6_*.py 73개를 따로 재실행해 모두 통과했다. 두 실행 모두 실패와 skip은 0건이다. 출시 조건을 만족하지 않을 때 중단하는 테스트도 포함한다. 기본 경로는 v4이며 [두 출시 플래그](../skills/film-flow/release.json)는 false다.

## 구현 및 검증 범위

| 단계 | 확인한 내용 | 근거 |
|---|---|---|
| T0 | cc329a1 원문과 실행 속성, v4 및 v5 승인·거절 비교, 격리 런타임, import·ABI·환경·해시 실패 시 중단 | test_v6_legacy, test_v6_preflight |
| T0.5 | 무작위 동작·두 음의 합성 MP4, 동일 화면 무음 대조와 정지 프레임, 비공개 정답, 여섯 감각별 판정과 사용자 확인 경로 | test_v6_capabilities |
| T1 | 새 요청, 인용, 재개, 역할별 예산·권한, 기본 및 명시 모드, 단일 출시 순서 | test_v6_modes, evals/v6.json |
| T2 | 원문 해시, 모드·Terra 일치, 중복 키와 미지 필드 거절, Ruby 요청과 실효 모델 대조 | test_v6_snapshot, test_edit_checks |
| T3 | 별도 프로세스의 단일 승인 경쟁, 철회·변조·호스트 불일치, 동시 기록, 응답 유실·취소·정산과 복구 | test_v6_grant, test_v6_state |
| T4 | Fraction, 반열린 원본 PTS, 보호 경계, 오디오 offset ±0.125초, SRT 재검증, Terra 배정 | test_v6_timebase, test_v6_modes |
| T4.0a | LK 및 RANSAC 이동 추적, 가림·저신뢰, VFR, 도착 프레임 기준 반전 | test_v6_motion |
| T4.0b | 1·3·5·8·12프레임 삽입, 전환, 원본 확인 및 미확인 차단 | test_v6_boundaries |
| T4.1 | 고정 1/2/5/10fps와 적응형 표본 비교, 중복 제거, 보호 프레임 포함 | test_v6_sampling, test_v6_evaluation |
| T4.2 | PCM 신호 측정과 발화 해석 분리, 독립 분석 역할 및 권한 | test_v6_audio, test_v6_modes |
| T4.5 | 실제 FFmpeg 24/1·30000/1001·60000/1001 렌더 및 전체 RGB·PCM 대조, 자막·보호·편집기 handle | test_v6_render |
| T5 | 서로 다른 두 실영상 합성 렌더, X/Y 재포장과 해시 고정, 동률·필수 조건·의도된 무음·관찰 거절 | test_v6_pair |
| T5.1 | 본문 및 트랙 효과, source_frame_map, 후보 변경, 새 검수자, 1프레임 오차와 stale 결과 거절 | test_v6_lock, test_v6_integration |
| T6 | 독립 검수, 사용자 관찰 대기, 수리 및 정밀 반환 각 1회, ZIP 경로·해시와 비교본 제외 | test_v6_state, test_v6_delivery |
| T6.5 | Antigravity 영수증, 누락 시 unavailable 및 부분 합계, 재시도·timeout 비용 | test_run_usage |
| T7 | 지표 분모, 보정·검증 분리, 순서 교차·동률·누락 집계, 전체 회귀 및 출시 보류 | test_v6_metrics, test_v6_evaluation |

[통합 예제](../tests/test_v6_integration.py)는 실제 합성 MP4 A/B 두 개와 더 긴 최종 MP4를 만든다. 블라인드 복사본, 선정된 EDL, 본편 재적용, Lock, 별도 디코딩과 납품 manifest를 연결한다. 모델 응답, 사용자 관찰과 서명은 테스트용 입력이다. 실제 사용자 승인이나 영상 품질 판정에 사용하지 않는다.

## Revision 6 리뷰 반영

- 기존 설치본과 cc329a1 보관본의 내용 차이가 없음을 확인했다. 보관본 manifest SHA-256은 4166180240e0ad145df239b3ffe47aba2f915ce7817124b9be7880bab1b82bc7이다. 실행 속성과 파일 바이트를 대조하고 별도 읽기 전용 tar를 남겼다. 과거 개별 Run은 각자 저장한 digest가 일치할 때만 재개한다.
- 실제 preflight 실패 시 PREPARED를 기록하지 않는다. 해시가 고정된 플랫폼용 wheel만 사용한다. Python과 Ruby의 역할 해석을 비교한다.
- 철회·변조·다른 호스트에서 승인을 거절한다. WAIT_PLAYBACK 및 WAIT_AUDIO에서 구조에 영향 없는 정밀 결함이 발견된 경우에만 기존 승인·예산 조건으로 PRECISION 직접 반환을 허용했다. 이는 기준 전이표에 추가한 비차단 권고 사항이다.
- 마지막 PTS 끝이 불분명한 입력은 보류한다. 60000/1001 원본에서 30000/1001로 변환할 때 오디오 접합부의 1샘플 불연속을 재현했다. 각 컷의 시작을 한 번 양자화한 뒤 연속 샘플을 사용한다.
- candidate_id와 file_set_digest에 검수를 고정한다. 수리자와 검수자 분리, 기존 DIRECTION_OK에 근거한 기술 수정 예외, 예산 우회 거절을 시험했다. 별도 코드 검토에서 확인한 조기 정밀 차감, B 재시도 승인 중복, 내부 검수의 파일 집합 불일치를 수정했다.

## T7 합성 평가

보정 seed 1021, 별도 검증 seed 40717, 30fps 영상 4개, 총 360프레임이다. 동일한 생성기에서 나온 합성 자료이므로 실제 촬영 조건의 분포를 대표하지 않는다. 판정 전에 설정한 진단 조건은 경계 오탐·누락 0건, 보호 누락 0건, 짧은 장면 양끝 전부 검출, 반전 오차 0프레임, 저텍스처 UNKNOWN 유지다. 승인된 운영 기준은 아직 없다.

| 표본 방식 | 로컬 프레임 | 삽입 장면 포착 / 10 | 양쪽 경계 인접 프레임 완비 / 10 | 보호 누락 / 20 |
|---|---:|---:|---:|---:|
| 1fps | 12 | 0 | 0 | 16 |
| 2fps | 24 | 2 | 0 | 16 |
| 5fps | 60 | 6 | 0 | 16 |
| 10fps | 120 | 9 | 0 | 12 |
| Adaptive | 211 | 10 | 10 | 0 |

고정 격자 비교군에는 의무 표본을 추가하지 않았다. Adaptive에는 경계 양옆, 불확실 구간과 보호 전수 검사를 포함했다. 외부 제공량은 0프레임이다. 현재 결과로 비용 절감을 주장할 수 없다.

- 초기 seed 9059에서 반전을 놓쳤다. LK 윈도우가 전경 마스크와 겹치는 지점을 제외한 뒤 9059와 40717 모두 46번째 프레임에서 반전을 검출했다. 유효 반전 1개, 누락 0개, MAE 0이다. 검증 세트에 전환 구간 정답이 없어 IoU는 NOT_RUN이다. 별도 합성 디졸브 단위 테스트의 누적 임계값 0.18은 테스트 전용이다.
- 경계 20개를 모두 찾았다. 후보 110개 중 나머지 90개는 저텍스처 89쌍과 전경 가림 1쌍이다. 측정 불가 구간을 의무 확인 대상으로 남긴 결과다. 후보 기준 precision 18.18%, recall 100%, 분당 오탐 450개, UNKNOWN 90/356이다. 원본 판독을 거친 확정 컷의 정밀도는 측정하지 않았다. 자동 경계 승인과 출시를 보류한다.

## 재현

[설치 및 운영 절차](../skills/film-flow/references/local-checks.md#v6)를 먼저 따른다. 검증 환경은 macOS arm64, CPython 3.14.7, NumPy 2.5.4, OpenCV headless 5.0.0.93, FFmpeg와 ffprobe 9.1이다. 저장소에 별도 정적 타입 검사나 빌드 설정은 없다. Ruby 문법, Python AST, JSON, 문서 링크, 변경 파일 공백, Ruff 기본 오류 검사와 git diff --check를 확인했다. Ruff는 dist 아래 검사용으로만 설치했다. 저장소의 import 경로 설정에 맞춰 E402는 제외했다.

```sh
P=dist/v6-env/bin/python
"$P" -B skills/film-flow/scripts/preflight_v6.py
"$P" -B -m unittest discover -s tests -p 'test_v6_*.py' -v
"$P" -B -m unittest discover -s tests -p 'test_*.py' -v
PYTHONPATH=scripts "$P" -B -c 'from evaluate_v6 import run; import json; print(json.dumps(run(validation_seed=40717), indent=2))'
ruby -c skills/film-flow/scripts/dispatch_check.rb
ruby -c skills/film-flow/scripts/dispatch_v6.rb
git diff --check
```

## 미검증 및 운영 한계

- 이번 구현에는 검증된 Orca owner 세션, 실제 시험 승인과 예산이 없다. 실제 역할별 capability, 모델별 선호도, 단일 모델 교체 실험, 실사 보정과 독립 실사 평가, 실제 Antigravity 사용량 및 청구는 NOT_RUN이다. 기존 하와이 표본을 다시 보내지 않았다.
- 기본 렌더러는 단일 소스의 직접 컷과 48 kHz mono/stereo를 처리한다. RGB 중간 파일을 디스크에 기록하고 PCM을 메모리에 읽는다. 장편 성능과 상용 편집기 효과의 실제 출력은 미검증이다. 외부 효과는 owner가 독립적으로 확인한 편집기 기록과 handle 및 기준 해시를 요구한다.
- 검증기는 실제 worker를 실행하거나 운영체제 격리를 보장하지 않는다. CapCut 및 다른 Mac의 복원, 사용자 시청·청취도 NOT_RUN이다. 커밋·패키징·전역 설치·출시 전환은 수행하지 않았다. scripts/package.py는 커밋된 HEAD만 패키징하므로 이번 작업 트리의 검증에 사용하지 않았다.
