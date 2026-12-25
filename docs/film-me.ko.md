# Film Flow와 Film Me가 함께 영상을 만드는 법

[English](film-me.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

Film Flow가 장면을 맡을 사람과 사용할 자료의 범위를 정합니다. Film Me의 Workshop은 원본에서 해당 구간의 자료를 추출하고, 감독의 편집안을 채택한 뒤 영상으로 만듭니다. 두 제품은 작업 배정과 편집안, 처리 결과를 주고받습니다.

![Film Flow가 배정 범위와 편집안을 보내면 Film Me가 제한된 표본, 채택 결과, 렌더 출력을 돌려줍니다.](figures/film-me.ko.svg)

[크게 보기](figures/film-me.ko.svg) · [HTML 원본](figures/film-me.ko.html)

<a id="계약-14로-만드는-새-작품"></a>

## 사용자 대화와 운영 명령

사용자는 대화 창에서만 촬영분을 지정하고 연출 방향을 정하며 Pilot, 전체 시사본, 최종 파일을 승인합니다. 사용자에게 명령이나 ID, JSON 파일은 보내지 않습니다.

Film Me의 내부 명령은 프로젝트 루트에서 `.venv/bin/python -m workshop`으로 실행합니다. 작업을 시작한 Coordinator만 `start`, `task`, `note`, `master`를 실행합니다. 작업자는 `observe`와 `cue`를 실행한 뒤 `edit.json`을 제출합니다.

<a id="얼굴-가림"></a>
<a id="감독은-어디에서-재료를-고르나요"></a>
<a id="그래픽과-장면-효과"></a>

## 누가 무엇을 주고받나요?

| 교환 단계 | Film Flow가 보내는 내용 | Film Me가 돌려주는 내용 |
|---|---|---|
| 원본 열기 | Orca Run ID와 `input/` 또는 해당 Run의 `assets/` 경로를 담은 `start` | 읽기 전용 `inputs.sources`(`S001`, `v1`), `inputs.changed`, `inputs.available`, `run.json`, 계약 봉인 |
| 배정 범위 | ID, 버전, 밀리초 단위 `[start, end)` 구간, 표본 조건을 담은 `task` JSON | `observe`(`--source`, `--edit`, `--preview`, 최대 30초, `1–24 fps`, 이미지 48장, `100 ms` `--sound`) |
| 편집안 | `cue`와 `observe --edit` 확인을 마친 Director의 `edit.json`과 미확인 공백 | 이전 편집과 렌더를 보존하는 검증 |
| 채택 | `worker_done` 결과를 기록하는 `task`, 이어서 `pilot`, `preview`, `master` 실행 | 전체 `pilot`이나 `preview` 전 `adopted: true`, 이어서 렌더 출력 |

화면과 소리의 허용 구간은 따로 확인하며 `--transcribe`나 `--audio`에는 `--sound`가 필요합니다. 초기 관찰을 맡은 원래 owner, 모든 Pilot, Opus에는 WAV를 제공하지 않습니다.

<a id="시사본부터-납품본까지"></a>

## 장면 하나가 영상이 되기까지

한 사람이 "이제 갈까?"라고 묻고 상대가 잠시 뒤 웃는 가상 장면입니다. 중립 자료를 준비한 뒤 Coordinator가 두 Pilot 후보에게 `S001`(`v1`)의 `[10000, 14000)` 구간, `12 fps`, 간접 음향을 배정합니다. 관찰을 시작하기 전에 Workshop이 두 요청을 연결하며 상대 후보의 결과는 전달하지 않습니다. `worker_done` 이후 Coordinator가 각 결과를 읽고 `task`로 기록한 뒤 `adopted: true`를 확인해 이름을 가린 시안을 렌더합니다(승인 1).

선택된 Director는 이 4초를 정상 속도로 2초 지점부터 배치한 `[2000, 6000)`을 `edit.json`에 넣고 `observe --edit`로 앞뒤 컷을 확인합니다. 채택을 마치면 시사본 `r01`을 렌더할 수 있습니다. 웃음을 더 길게 보여 달라고 요청하면 새 편집 `r02`로 채택과 시사본을 다시 거쳐 승인 2를 받은 뒤 추가 모델 Task 없이 로컬 `master`와 승인 3으로 마칩니다.

<a id="workshop이-갖춰야-할-기능"></a>
<a id="재개-전용--계약-1013"></a>

## 중단 시점과 다음 단계

불일치가 생기면 영향을 받는 작업만 멈추고 직전의 정상 파일을 보존합니다.

- **계약 또는 세션.** Orca나 `python -m workshop session`으로 Coordinator를 확인하지 못하거나 `workshop/README.md`에 contract `1.4`가 없으면 `brief.md`를 보존하고 부족한 조건을 알린 뒤 멈춥니다. `run.json`이나 계약 봉인을 직접 고치지 않으며 이전 계약으로 새 작업을 시작하지 않습니다.
- **촬영분.** `inputs.available`이 `0`이면 다른 촬영분을 요청합니다. 원본이 `v2`로 바뀌면 `v1`은 열리지 않으므로 바뀐 입력에 의존한 작업만 다시 확인합니다.
- **인계 또는 채택.** `send: true`일 때만 한 번 보냅니다. `unknown`이면 재전송하지 않고 상태를 확인하며 연결된 Pilot 관찰을 보류하고, 늦게 온 만료 결과는 제외합니다. 필수 장면을 확인하지 못하면 제출과 채택을 보류하며 `adopted: true` 없이는 전체 `pilot`이나 `preview`를 렌더하지 않습니다.
- **도구 또는 렌더 오류.** 민감 정보와 개인 정보를 빼고 실패한 단계와 오류를 알립니다. 필수 컷 효과를 임의로 빼지 않으며 오프라인 렌더 VM 작업을 호스트에서 대신하지 않습니다.

불일치가 해소되고 `adopted: true`가 돌아오면 시안이나 시사본을 렌더해 대화 창에서 사용자에게 보여 줍니다.

## 함께 읽기

[첫 요청부터 최종본까지](workflow.ko.md) · [제작 단계별 파일](https://github.com/soom-kang/film-me/blob/main/docs/workflow.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md)
