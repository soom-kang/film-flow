# 작업을 배정하고 같은 세션에서 이어 가기

[English](orchestration.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

Orca Run 생성, 작업 전송, 끊긴 인계의 재연결은 모두 Coordinator만 수행합니다. Film Flow v7과 Workshop 계약 `1.4`에서는 각 워커가 배정받은 패킷만 처리하며, Run을 시작하거나 작업을 배정하거나 전체 렌더를 실행하지 않습니다.

[Run, Task, Dispatch](#run-task-dispatch) · [같은 Director 세션 유지](#같은-director-세션-유지) · [중복 전송 방지](#중복-전송-방지) · [r02 수정 요청 인계 예시](#r02-수정-요청-인계-예시)

![Coordinator가 send: true 확인 후 한 번 전송하고, worker_done과 adopted: true 뒤에 전체 렌더를 실행합니다.](figures/orchestration.ko.svg)

[크게 보기](figures/orchestration.ko.svg) · [HTML 원본](figures/orchestration.ko.html)

<a id="시작"></a>
<a id="배정과-대기"></a>

## Run, Task, Dispatch

사용자 채팅에서는 촬영분, 제한 조건, 세 차례 승인, 추가 비용이 드는 재배정 여부를 정합니다. 운영 작업은 이와 분리되어 Coordinator가 관리하는 세 단위로 실행됩니다.

- **Run**은 작품 하나를 Orca에 묶는 단위입니다. Coordinator는 `run-current`를 확인해 충돌하는 Run을 정리하고 `run-create`와 `workshop start`를 실행합니다.
- **Task**는 `workshop task`로 남기는 배정 기록입니다. 요청 ID에 워커 세션, 역할, 컷 범위, 지시, 원본과 편집 버전을 함께 묶습니다.
- **Dispatch**(`DISPATCH_ID`)는 워커 세션 하나를 가리킵니다. Coordinator와 Director는 같은 모델을 써도 별도 세션을 유지하며, Master 단계에서는 모델 Task를 열지 않습니다.

```bash
orca orchestration run-current --environment local --full --json
python -m workshop task --run RUN_ID --file TASK_FILE
orca orchestration worker-start --environment local --run RUN_ID --worktree current \
  --task-title "TITLE" --agent AGENT --model MODEL --effort EFFORT --spec-file SPEC_FILE --json
orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file REQUEST_FILE --json
```

<a id="같은-감독에게-수정-요청-보내기"></a>
<a id="감독-세션-이어-가기"></a>

## 같은 Director 세션 유지

Film Flow는 단계마다 새 세션을 열지 않습니다. 한번 정해진 Director는 Story, Edit, Polish와 이후 수정까지 같은 `DISPATCH_ID`를 유지합니다. 채팅에서 사용자 결정이 나올 때마다 Coordinator는 새 Task를 기록하고, 승인된 Pilot이나 수정본, 사용자의 원문, 종료 지점인 `edit.json`을 담아 `dispatch:DISPATCH_ID`로 후속 요청을 한 번 보냅니다. `moments.md` 작성자가 바뀔 때는 이전 작성자가 먼저 멈추고 Coordinator가 인계를 기록합니다. 시안 비교에서는 두 Pilot 후보를 모두 배정한 뒤에야 각 후보가 관찰을 시작합니다.

<a id="문제가-생겼을-때"></a>
<a id="이어-가거나-새로-만들기"></a>
<a id="촬영본-보호"></a>

## 중복 전송 방지

Coordinator는 미결 요청을 먼저 확인하고 Workshop이 `send: true`를 돌려줄 때만 한 번 전송합니다.

| 미결 요청 상태 | Coordinator 처리 |
|---|---|
| ID, 워커, 버전이 모두 같음 | 재전송 없이 기존 요청에 다시 연결합니다 |
| 연결된 값이 바뀜 | 만료 처리하고 늦게 온 결과를 제외한 뒤, 기존 실행이 끝나거나 취소되면 새 ID로 배정합니다 |
| 상태가 `unknown`임 | 멈추고 Orca 복구 안내에 따라 실제 상태를 확인하며, 비교 시 연결된 후보의 Pilot 관찰을 보류합니다 |
| 완료되거나 취소됨 | 새 ID로 작업을 배정합니다 |

Orca가 워커를 보고하면 Coordinator는 실제 세션과 Dispatch를 `TASK_FILE`의 `update`로 기록하며, 요청한 모델 값과 Orca가 보고한 값을 분리해 남깁니다. 이후 폴링, 재촉, 재전송, 임의 재배정 없이 `worker_done`을 기다립니다. 실패, 부분 결과, 무응답은 성공으로 보지 않습니다. `worker_done` 이후에는 결과물과 일치 조건을 검증하고 `adopted`를 직접 넣지 않은 채 결과를 기록하며, `adopted: true`를 확인한 뒤에야 전체 `pilot`이나 `preview`를 렌더합니다.

## `r02` 수정 요청 인계 예시

1. Director가 `revisions/r01/edit.json`에서 4초 길이의 웃음 반응 장면 `S001` `[10000, 14000)`을 `[2000, 6000)`에 배치했습니다. 사용자가 `r01`을 승인한 뒤 채팅에서 웃음을 더 길게 보여 달라고 요청합니다.
2. Coordinator는 `r01` 완료를 확인하고 `workshop task`로 `r02`의 `assign`을 기록하며, Workshop이 `send: true`를 돌려주지 않으면 멈춥니다.
3. 기존 `DISPATCH_ID`로 `r01` 기준, 사용자 원문, `revisions/r02/edit.json`을 담은 후속 요청을 한 번 보내고 `update`를 기록한 뒤 `worker_done`을 기다립니다. 상태가 `unknown`이면 멈추고 실제 상태를 확인합니다.
4. `worker_done` 이후에는 `revisions/r02/edit.json`을 확인해 결과를 기록하고 `adopted: true`를 검증한 뒤 `r02` 전체 시사본을 렌더하며, 로컬 Master 전에 채팅에서 시사본 승인을 다시 받습니다.

<a id="재개-전용--film-me-계약-1013"></a>

## 함께 읽기

[작업 재개와 재제작](recovery.ko.md) · [작업공간과 기록](https://github.com/soom-kang/film-me/blob/main/docs/workspace.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md)
