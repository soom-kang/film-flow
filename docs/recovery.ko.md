# 기다릴까요, 이어 갈까요, 새로 만들까요?

[English](recovery.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.5.6

먼저 작품을 시작할 때 남긴 Run 기록을 확인합니다. 최초 owner 세션, 작업공간, workflow, Skill, Workshop 계약, engine과 선택한 감독을 유지합니다. 버전 숫자나 동결 표시를 바꾸거나 다른 작품의 승인을 가져오지 않습니다.

## 기존 작업을 이어 갈 때와 새로 만들 때

| 상황 | Coordinator의 조치 |
|---|---|
| 진행 중인 v8 작품 | 시작할 때의 1.5.0, 1.5.1, 1.5.2, 1.5.3, 1.5.4, 1.5.5 또는 1.5.6 환경, 계약 1.5, engine 7에서 `task --run ID`와 Orca 상태부터 확인합니다. 기존 Brief와 효과음 선택을 유지합니다. |
| v7의 1.4.0 또는 1.4.1 | 각각 처음 쓴 설치본, 계약 1.4, engine 6에서 재개합니다. 기존 30 fps와 시안 규칙을 유지합니다. |
| 이전 계약 | 당시의 환경과 자료 해제, 권한을 유지합니다. 1.3은 기록된 personal 또는 protected를 따르고 1.0~1.2에는 mode를 추가하지 않습니다. |
| owner, 버전, 동결 표시가 없거나 충돌 | 작품을 건드리기 전에 멈추고 원래 설치본과 기록을 찾습니다. |
| 종료·취소 후 사용자가 새 제작을 요청 | 새 Run ID와 허용된 촬영분을 씁니다. 연출 메모만 이어받고 승인, 가림 예외, 권한은 이관하지 않습니다. |

호환되는 환경에서 v8 재제작을 요청받은 경우에만 Coordinator가 Film Me 루트에서 `.venv/bin/python -m workshop start --workflow v8 --run NEW_ID --restart OLD_ID PATH...`를 씁니다. 이전 요청이 진행 중이거나 상태를 모르면 다시 만들지 않습니다.

## 요청 상태에 따라 복구하기

`send: true`일 때만 한 번 보냅니다. 같은 작업이 열려 있으면 다시 연결합니다. 전송 결과가 불명확하거나 `unknown`이면 Orca 복구 절차로 기존 요청을 확인합니다. 재전송, 반복 조회, 임의 교체를 하지 않습니다. 새 세션은 기존 세션을 이어받았다는 근거가 될 수 없습니다. 만료한 응답은 쓰지 않습니다.

시안 한쪽의 제작이 실패로 끝났거나 채택한 시안에서 편집 결함을 발견했다면 [시안 교체 조건](../skills/film-flow/references/handoff.md#pilot-repair)을 확인합니다. 익명 쌍을 만들기 전 동일 근거로 한 번만 다시 맡길 수 있습니다. 도구의 일시적 실패를 고쳐 같은 출력을 다시 만드는 경우에는 기존 배정을 유지합니다.

v8의 새 명령에서 0 `ready`는 해당 명령의 성공입니다. 구문 오류 1은 사용법을 수정합니다. 2 `review`는 빠진 판단을 보완합니다. 권한, 미지원 규격, 잘못된 결정은 3 `blocked`로 보류합니다. 확인된 실행 오류는 영구 오류도 4 `failed`입니다. 일시적인 로컬 오류를 고치고 배정이 유효할 때만 한 번 재시도합니다. 5 `unknown`에서는 중복 실행을 막습니다. 앞선 파일을 보존하고 민감한 내용을 뺀 오류만 알립니다.

## 촬영분 조사 이어 가기

창 발급이나 페이지 확인 중 원본이 교체되면 원본 목록이 갱신되기 전에도 Workshop이 `source_changed`를 알립니다. `replan_required:true`이면 완료 건수(`completed_count`)를 남기고 기존 경로를 숨깁니다. 이전 `cursor`를 버리고 원본 판과 배정, 권한을 확인합니다.

일시적인 읽기 오류에는 `completed`와 첫 페이지의 `skipped`를 보관합니다. 복구 후 권한과 입력이 같으면 같은 `cursor`로 이어 갑니다. 발급 중 멈췄다면 실패한 `offset`, `phase:page_check`에서 멈췄다면 `page_offset`부터 봅니다. 원본 끝소리가 계속 읽히지 않으면 편집 전에 [끝소리 처리 절차](../skills/film-flow/references/handoff.md#sound-tails)를 따릅니다.

## 가림과 출력 복구하기

- 같은 감독의 새 balanced 판에서는 가장 최근에 채택한 편집을 기준으로 `reuse_faces`를 요청할 수 있습니다. 두 배정에 명시한 원본 판과 화면 범위, 구도와 가림 조건이 같은 컷만 이전 확인을 참조합니다. `base`에서 가져온 범위만으로는 부족합니다. 일치하는 원본이 없으면 `reuse_faces`를 빼고 현재 근거를 씁니다. 달라진 컷은 다시 확인하고 새 판 전체의 가림과 실제 출력도 대조합니다. 별도 장면 합성은 겹치는 컷의 재사용만 제한합니다. 조건이 같은 자동 선택자는 현재 분석에 다시 연결됩니다. `analysis_refresh_required`이면 해당 선택자를 갱신하고 다시 확인합니다. 목록이 길면 `task --run ID --analysis BASIS --pending --compact`로 사유별 미결 컷만 봅니다. 세부를 보려면 `--compact` 자리에 `--cuts CUT ...`을 씁니다.
- FFmpeg 오류 244가 난 긴 일반 화면 구간은 Workshop이 내부에서 한 번 더 짧게 나누어 처리합니다. 원래 편집은 유지합니다. 성공하면 `recovered_segments`의 연결점을 실제 출력에서 확인하고, 실패하면 해당 구간과 오류를 남깁니다. Master 연결점도 출력 시도 기록에서 확인합니다.

- 540p에서 수동 확인한 가림은 360p에서 다시 확인해야 합니다. `mask_check_required`가 나오면 기존 해상도를 유지하거나 새 balanced 판을 만들어 360p·25 fps에서 확인합니다.
- 승인용 전환 중 `temporary_mask`나 `track_rebind_required`가 나오면 같은 감독이 새 conform 판에서 가림만 고칩니다. 720p·25 fps로 확인한 뒤 세부 구간을 다시 확정합니다. 동결한 가림은 1080p 확인 구간과 Master의 실제 출력에서 대조합니다. 구도, 소리, 컷이 달라지면 새 balanced 판을 만듭니다.
- 원본 교체나 권한 철회는 영향받은 작업을 보류하고 근거와 승인을 다시 확인합니다. 인코딩만 실패하면 유효한 승인 2를 유지한 채 새 시도로 출력합니다. 최신 성공 파일도 [Master 검수](../skills/film-flow/references/stages.md#9-master)를 마칠 때까지 경로를 전달하지 않습니다.
- v8에 문제가 생기면 신규 시작을 보류합니다. 구작은 원래 환경에 두고 이미 시작한 v8 작품은 맞는 v8 설치본으로 복구합니다.

## 함께 읽기

[세션과 작업 인계 · English](../skills/film-flow/references/handoff.md) · [작업공간과 기록](https://github.com/soom-kang/film-me/blob/v1.5.6/docs/workspace.ko.md) · [중단된 로컬 작업 복구](https://github.com/soom-kang/film-me/blob/v1.5.6/docs/recovery.ko.md) · [이전 계약으로 재개하기](https://github.com/soom-kang/film-me/blob/v1.5.6/docs/legacy.ko.md)
