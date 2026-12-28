# Film Flow v1.5.3 업데이트 노트

2026년 12월 28일 · [English](https://github.com/soom-kang/film-flow/blob/v1.5.3/docs/updates-v1.5.3.md) · [Film Me v1.5.3](https://github.com/soom-kang/film-me/releases/tag/v1.5.3)

**본편 감독이 이미 확인한 대사와 장면을 다시 읽는 일을 줄입니다.** 편집을 시작하기 전에 읽히지 않는 끝소리를 모아 확인합니다. 같은 배정에서 가림을 고칠 때는 바뀐 구간을 중심으로 다시 계산합니다.

## 제작 단계별 변경

| 단계 | 진행 방법 | 남겨야 할 근거 |
|---|---|---|
| 최초 조사 | 시간순 모음으로 살핍니다. 원본 끝소리가 빠지면 이웃 구간과 대조하고 시작을 바꿔 소리만 한 번 더 요청합니다. | 실제 누락 구간과 밀리초 단위로 표시한 범위, 편집에 미치는 영향 |
| 본편 재검토 | 선택된 감독이 `survey --compact --compare`로 화면과 소리를 따로 비교합니다. 이전 채택본과 정확히 일치하고 조사 범위가 완전한 전사는 `same_as`로 표시할 수 있습니다. | 현재 근거 ID와 실제로 확인한 범위. 모호하면 현재 관찰 파일에서 전문을 엽니다. |
| 수동 가림 | 한 편집판의 관련 제안을 구간별로 나눠 한 번에 요청합니다. Coordinator가 각 구간의 모든 프레임을 25 fps로 확인합니다. | 구간별 판단과 전체 추적 결과, 실제 출력의 가림 상태 |
| 진행 보고 | `coverage --compact`로 채택한 기록만 조회합니다. | 전편 인계에는 전체 `coverage`와 실제 출력 확인이 필요합니다. |

## 같은 감독이 이어 갈 수 있는 경우

원본 끝소리를 계속 읽을 수 없으면 사용자가 제외할 범위를 결정합니다. [최초 본편 조사 조건](https://github.com/soom-kang/film-flow/blob/v1.5.3/skills/film-flow/references/handoff.md#sound-tails)이 맞고 Workshop이 같은 배정을 확인해야 감독이 그 세션에서 이어 갈 수 있습니다. 새 범위에 맞는 근거는 보존하고, 제외한 소리를 포함하거나 그 자료를 참조한 화면은 다시 요청합니다.

일시적인 읽기 오류는 복구 후 권한과 입력이 같으면 멈춘 창부터 이어 갑니다. 페이지 확인 중 멈췄다면 그 페이지부터 다시 엽니다. 원본 교체 등으로 `replan_required:true`가 나오면 이전 경로가 숨겨집니다. 기존 `cursor`를 버리고 원본 판과 배정부터 확인합니다.

## 시간과 토큰

최초 요청부터 첫 Master 전달까지 승인 대기와 재시도를 포함합니다. 완성본 10분은 최대 2시간, 60분은 목표 4시간·상한 5시간으로 계획합니다. 실제 제작 시간과 절감률은 아직 측정하지 않았습니다.

`task --metrics --compact`는 작업자가 보고한 사용량과 로컬 발급 수를 구분합니다. 미보고 값은 `unknown`입니다. 가림을 재사용한 컷 수만으로 절약한 토큰이나 주간 한도 소진율을 계산할 수 없습니다.

## 설치

새 작품은 Film Flow와 Film Me 1.5.3, workflow v8, 계약 1.5, 엔진 7을 함께 씁니다. `film-flow.zip`과 `film-flow.skill`은 내용이 같습니다. 하나만 설치하세요. 기존 작품은 시작 당시 설치본과 세션으로 재개합니다.

[설치와 이전 버전](https://github.com/soom-kang/film-flow/blob/v1.5.3/docs/setup.ko.md) · [재개 절차](https://github.com/soom-kang/film-flow/blob/v1.5.3/docs/recovery.ko.md) · [Workshop 변경 사항](https://github.com/soom-kang/film-me/blob/v1.5.3/docs/updates-v1.5.3.ko.md)
