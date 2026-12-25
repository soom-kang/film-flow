# 기다릴까요, 이어 갈까요, 새로 만들까요?

[English](recovery.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

먼저 현재 연결된 Orca Run과 미결 요청을 확인합니다. 진행 중이거나 `unknown` 상태인 요청은 기다리고, 원래 세션과 Run 기록이 일치하면 이어 가며, 채팅에서 재제작 요청을 받고 이전 요청이 모두 닫힌 뒤에만 `--restart`를 실행합니다.

![진행 중이면 재전송 없이 연결하고, 상태가 불분명하면 확인될 때까지 기다립니다. 완료되면 결과와 채택 여부를 확인합니다.](figures/recovery.ko.svg)

[크게 보기](figures/recovery.ko.svg) · [HTML 원본](figures/recovery.ko.html)

## 상태별 판단 기준

| 상태 | 다음 행동 | 멈출 기준 |
|---|---|---|
| `waiting` 또는 `running` | 기존 요청에 다시 연결하고 Orca 신호를 기다립니다. | 폴링, 재촉, 재전송, 임의 재배정을 하지 마세요. |
| `unknown` 인계 | 실제 상태를 확인하고 연결된 Pilot 후보의 관찰을 보류합니다. | 상태를 확인하기 전에는 재전송하거나 다음 단계로 넘기지 마세요. |
| `1.4` 작품 이어 가기 | 원래 owner, workspace, 버전, 요청 상태를 확인한 뒤 선택한 감독의 세션을 이어 갑니다. | 처음 쓴 Skill 버전을 유지합니다. `1.4.0`은 `1.4.0`으로, `1.4.1`은 `1.4.1`로 이어 갑니다. `run.json`을 수정하거나 새 Run을 시작하지 마세요. |
| 같은 촬영분으로 재제작 | 미결 요청과 출력을 먼저 확인한 뒤 `--restart`를 실행합니다. | 이전 요청이 진행 중이거나 `unknown`이면 채팅으로 알리고 기다립니다. |
| 원본 변경 또는 오류 | 영향 구간, 개인 정보를 제거한 오류, 미확인 공백을 알립니다. 바뀐 입력에 의존한 작업만 다시 확인합니다. | 원본은 읽기 전용으로 둡니다. 이전 파일을 덮어쓰거나 필수 효과를 빼거나 호스트에서 VM 작업을 대신하지 마세요. |
| `1.0`–`1.3` 또는 `v3`–`v6` (재개 전용) | 기록된 계약, 버전, 원래 환경을 그대로 이어 갑니다. | `1.0`–`1.2`에는 `mode`를 추가하지 않고 `1.3`에 기록된 `protected` 또는 `personal` 규칙을 지키며 새 작품은 `1.4`로 시작합니다. |

## 원래 세션과 인계 상태 확인

작품 하나에는 Run 하나만 쓰므로 먼저 `orca orchestration run-current --environment local --full --json`을 확인합니다. Orca가 이 세션을 전역 지침과 일치하는 Coordinator(`codex`, `gpt-6.3-astra`, `xhigh`)로 식별하는지 확인하고, 요청한 값과 Orca가 보고한 값을 따로 기록합니다. 전역 지침에 `gpt-6.2-astra`가 남아 있으면 새 `v7` Run을 시작할 수 없습니다. 계약 `1.4`에서 모델이나 effort가 비어 있으면 `start`와 같은 호스트의 프로젝트 루트에서 `python -m workshop session`을 직접 실행하며, 사용자에게 터미널 실행을 시키지 마세요. 확인이 맞지 않으면 Brief를 보존하고 전역 지침이나 설치본을 건드리지 않은 채 멈춥니다. Coordinator와 Director는 같은 `gpt-6.3-astra`를 쓰더라도 서로 다른 세션을 유지합니다.

요청은 `send: true`가 확인될 때만 한 번 보냅니다. 감독이 미정인 Pilot 비교에서는 Coordinator가 후보를 배정하지 않고 소량 촬영분이나 Scout 메모에서 사건 하나를 고른 뒤 중립 자료를 준비하고, Astra와 Opus 후보를 모두 배정해 Workshop이 두 요청을 연결한 뒤에야 각 후보가 시안용 관찰을 시작합니다. 실패, 무응답, 부분 결과는 성공으로 보지 않으며 `worker_done` 성공 후 결과를 읽고 나서만 후속 작업을 엽니다. 전체 Pilot과 시사본 렌더에는 `adopted: true`가 필요합니다. 만료된 뒤 늦게 도착한 결과는 제외하고, `moments.md`를 넘기기 전에는 이전 작성자를 멈춘 뒤 이관을 기록합니다.

## 기존 작업을 이어 갈 때와 새로 만들 때

계속 진행, 취소, 재제작, 승인은 사용자가 채팅에서 결정합니다. Orca와 Workshop 명령은 운영자가 실행합니다.

사용자 결정마다 선택된 Director의 원래 세션에 후속 요청을 한 번 보냅니다. 전체 시사본 이후 수정은 `r02` 같은 새 revision을 만들어 승인 2를 다시 받습니다. 방향이 바뀌면 승인 1로 돌아갑니다.

```bash
orca orchestration send --to dispatch:DISPATCH_ID --subject "Continue" --body-file REQUEST_FILE --json
```

새로 제작할 때는 릴리스 `1.4.1`(`v7`, 계약 `1.4`, 엔진 `6`)으로 시작합니다. 지정한 원본 경로와 연출 메모만 이어지고, 이전 편집, 승인, 전달 허락은 가져오지 않습니다.

```bash
python -m workshop start --run NEW_RUN_ID --restart OLD_RUN_ID PATH...
```

코덱이나 렌더 오류가 작업을 막으면 영향받은 작업만 멈추고 Technical recovery(`codex`, `gpt-6.2-sol`, `medium`)에 기술 자문만 요청합니다.

## S001 적용 예시

늦게 나온 웃음 장면인 `S001` `[10000, 14000)`에서 Pilot 배정 직후 Astra 후보가 `unknown` 상태가 되었습니다. 운영자는 재전송하지 않고 Opus 후보의 관찰을 보류하며, `worker_done` 성공과 `adopted: true`가 확인된 뒤에만 시안을 렌더합니다. 이후 시사본 `r01` 단계에서 수정 요청이 `running`인 상태로 사용자가 채팅에서 재제작을 요청하면 운영자는 즉시 멈추고 미결 요청을 알립니다. 사용자가 해당 작업을 마치거나 취소한 뒤에야 `--restart`를 실행합니다.

## 함께 읽기

[세션과 작업 인계](orchestration.ko.md) · [작업공간과 기록](https://github.com/soom-kang/film-me/blob/main/docs/workspace.ko.md) · [중단된 로컬 작업 복구](https://github.com/soom-kang/film-me/blob/main/docs/recovery.ko.md) · [이전 계약으로 재개하기](https://github.com/soom-kang/film-me/blob/main/docs/legacy.ko.md)
