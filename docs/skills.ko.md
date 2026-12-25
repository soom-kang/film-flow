# Film Flow를 운영하는 Skill 세 가지

[English](skills.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

`film-flow`가 연출과 인계 규칙을 정하고 `orca-cli`가 설치된 Orca에서 쓸 명령을 찾습니다. `orchestration`이 그 명령으로 세션을 연결하고 작업을 전달합니다. 실제 편집과 출력에는 Film Me의 Workshop과 프로젝트 Skill 27개를 필요에 따라 씁니다.

![film-flow가 연출 규칙을 정하고 orca-cli와 orchestration이 Orca Run을 구동하며, 로컬 Skill과는 분리됩니다.](figures/skills.ko.svg)

[크게 보기](figures/skills.ko.svg) · [HTML 원본](figures/skills.ko.html)

## 운영 Skill 세 가지

사용자는 대화창에서 소통하고, Coordinator(`codex`, `gpt-6.3-astra`, `xhigh`)가 운영 지침을 실행합니다.

### `film-flow`

사용자가 대화창에 `/film-flow`나 `$film-flow`를 직접 입력해야 시작되며, `disable-model-invocation` 설정으로 모델 자동 호출을 막습니다. Coordinator는 Run 생성, 작업 배정, 파일 작성 전에 연출과 인계 규칙을 읽고 Director에게 연출 지침을 전달합니다. 촬영분 경로, 사용자 제한, `workshop/README.md`의 계약 `1.4`와 engine `6` 선언, 채팅에서 내리는 세 가지 결정를 바탕으로 `brief.md`, 전송 안내, 관찰 명세, 승인 절차를 관리합니다. 일반 질문에서는 건너뛰며, 활성 worker Task는 진입 절차를 생략합니다.

### `orca-cli`

Coordinator는 모든 `orca` 명령을 실행하기 전에 `orca-cli`를 먼저 읽어 로컬 실행 파일과 최신 CLI 안내를 찾으며, 문법이 다를 때 쓰는 `orca skills get orchestration` 확인도 여기서 이어집니다. 호스트 상태를 바탕으로 실제 실행 명령과 최신 사용법을 얻으며, 사용자를 터미널로 보내지 않습니다. 질문, 활성 worker Task, Ingest, Master 단계에서는 건너뜁니다.

### `orchestration`

Coordinator는 `orca-cli` 바로 다음에 `orchestration`을 읽어 `orca orchestration run-current`, `run-create`, `worker-start`, `send` 절차를 따르고, 폴링이나 재전송 없이 `worker_done` 신호를 기다립니다. 작품 목표, 역할 명세, 식별자 입력으로 연결 상태 확인, `python -m workshop start`에 넘길 Run ID, 작업자 Dispatch, 결정당 한 번의 후속 전달을 처리합니다. 활성 worker Task, 질문, 모델 Task가 없는 Master, 필수 Director를 쓸 수 없는 상황에서는 건너뜁니다.

## `film-flow`와 로컬 Skill 비교

Film Me의 `workshop/skill-index.json`에 등록된 로컬 Skill 27개는 운영 Skill 세 개와 따로 세며, `workshop` 5개, `remotion` 7개, `hyperframes` 3개, `none` 12개로 나뉩니다. 설치만으로 자동 실행되지 않으며, `none`은 연결된 엔진이 없다는 뜻입니다.

| 구분 | `film-flow` | 로컬 Skill |
|---|---|---|
| 목적 | 연출, 아홉 단계, 역할, 승인, 인계 규칙 | 컷 편집, FFmpeg, 자막, Remotion, HyperFrames, 참고 |
| 호출 주체 | 사용자가 대화창에서 시작하고 Coordinator가 적용 | 맞는 작업에서만 선택적으로 참조 |
| 실행 범위 | 소프트웨어 설치와 영상 렌더 없음 | `workshop`, `remotion`, `hyperframes`, `none` |
| 경계 규칙 | 원본 읽기 전용, 오프라인 렌더 VM, 테스트 스크립트 금지 | TDD를 요구하는 Skill이라도 `film-flow` 제한 준수 |

## 한 장면으로 보는 Skill 흐름

한 사람이 "이제 갈까?"라고 묻고 상대가 잠시 뒤 웃는 가상의 원본 `S001`을 예로 듭니다. 사용자는 대화창에서 `/film-flow`를 입력하고 폴더를 지정하되 감독은 고르지 않습니다. Coordinator가 `film-flow`를 읽고 요청을 정리합니다. `orca-cli`와 `orchestration`으로 Run을 만들고 촬영분을 엽니다. `start`가 성공하면 `brief.md`를 쓰고 어떤 자료가 전송될 수 있는지 알립니다. 이어 `[10000, 14000)`을 12 fps로 살펴 전사와 표정을 구분해 `moments.md`에 `pilot_only`로 기록하고, 중립 자료를 준비한 뒤 Astra와 Opus 후보를 배정합니다. 승인 1 뒤에는 `orchestration`으로 한 번만 후속 요청을 보내 선택한 감독이 `edit.json`을 만들며, 필요할 때만 `video-editing` 같은 로컬 Skill을 참조합니다.

## 멈출 시점과 다음 단계

Orca의 현재 세션과 전역 지침이 같은 Coordinator(`codex` · `gpt-6.3-astra` · `xhigh`)를 가리켜야 Run을 만들 수 있습니다. 계약 `1.4`에서 Orca의 모델이나 effort가 비었을 때만 Coordinator가 `start`와 같은 호스트의 프로젝트 루트에서 `python -m workshop session`으로 확인합니다. 어느 한쪽이라도 확인할 수 없거나 기록이 서로 다르면 요청을 보존하고 멈춥니다. `workshop/README.md`가 계약 `1.4`와 engine `6`을 지원하지 않거나 같은 작품의 미결 요청이 남아 있으면 `brief.md`를 남기고 멈춥니다. 필수 Director를 쓸 수 없으면 로컬 준비까지만 마치고 멈춥니다. 새 Run에 `mode`를 넘기거나 상태가 `unknown`인 Dispatch를 확인 없이 다시 보내지 않습니다.

다음 단계로 `orca orchestration run-current`를 실행해 연결을 확인한 뒤 Run을 만들고, 촬영분을 열어 Discover 단계로 넘어갑니다.

## 함께 읽기

[역할별 모델과 effort](models.ko.md) · [프로젝트 Skill 27개](https://github.com/soom-kang/film-me/blob/main/docs/skills.ko.md) · [엔진과 실행 환경](https://github.com/soom-kang/film-me/blob/main/docs/engines.ko.md)
