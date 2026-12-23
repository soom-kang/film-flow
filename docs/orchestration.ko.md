# 진행 관리

[English](orchestration.md) | 한국어 | [문서 안내](README.ko.md)

영상 한 편은 Orca Run 하나를 사용합니다. 작업은 Coordinator만 배정합니다. 다음 작업은 `worker_done`이 성공으로 돌아오고 결과를 읽은 뒤에 엽니다.

![Orca 세션과 작업 전달](figures/orchestration.ko.svg)

[도식 원본](figures/orchestration.ko.html)

## 같은 Director와 이어 가기

사용자가 결정하면 Coordinator는 Director에게 기다리라는 중립적인 요청을 보냅니다. 작업자는 Orca를 통해 packet을 요청합니다. Coordinator는 Orca의 세션 기록을 처음 receipt와 비교하고, 같은 세션일 때만 파일과 사용자의 말을 그대로 전달합니다.

Orca가 `started_fresh`를 보고하거나 같은 세션인지 불확실하면 아무것도 전달하지 않습니다. 새 세션으로 이어 갈지는 사용자가 정합니다.

## 촬영분 보호하기

Orca를 local에서 실행해도 미디어가 모델 제공자에게 전송될 수 있습니다. 권한은 자료와 모델마다 따로 확인합니다. 업로드와 게시, 유료 호출에는 별도 허락이 필요합니다.

Pilot 후보와 Audience는 각자 받은 자료만 열 수 있어야 합니다. 사용자가 폴더를 제한하면 그 제한을 받는 모든 역할에도 똑같이 강제되는 접근 경계를 적용합니다. 공유 worktree는 이들을 격리하지 못합니다. 환경에서 접근 경계를 강제할 수 없으면 미디어를 열기 전에 멈춥니다.

## 문제가 생겼을 때

| 상태 | 대응 |
|---|---|
| 권한 거부 | 작업을 보류하고 사용자에게 묻기 |
| 화면이나 소리에 접근 불가 | 해당 Task와 이에 의존하는 작업 중단 |
| 일부만 완료 | 결과를 보관하고 빠진 구간 알리기 |
| 확인된 도구 오류 | 원인을 고치고 이전 writer가 해제됐는지 확인한 뒤 같은 출력 작업을 한 번만 재시도 |
| 신호가 불분명함 | 알 수 없는 상태로 두고 중복 작업 피하기 |

가상의 하와이 영상에서 항구 화면은 보이지만 소리에 접근하지 못할 수 있습니다. 전사문은 대화와 웃음을 듣는 일을 대신하지 못하므로 작업을 멈추고 빠진 부분을 알립니다.

오류 보고에서는 비밀값과 개인정보를 뺍니다. 재시도는 같은 출력 작업마다 한 번만 할 수 있으며, 새 attempt 폴더를 만들어도 횟수는 초기화되지 않습니다. 재시도를 더 하려면 사용자의 명시적인 승인이 필요합니다.

자세한 내용은 [capabilities.md](../skills/film-flow/references/capabilities.md)와 [handoff.md](../skills/film-flow/references/handoff.md#continue-the-same-director)에 있습니다.
