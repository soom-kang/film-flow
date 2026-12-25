# Film Flow만으로 할 수 있는 일

[English](architecture.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

Film Flow는 한 편을 만드는 순서와 역할, 사용자가 결정할 세 가지를 정합니다. Orca가 작업 세션을 운영하고 Film Me 같은 프로젝트의 Workshop이 원본을 읽어 영상 파일을 만듭니다.

![Orca가 세션을 운영하고 Director가 편집안을 만들면 호환 Workshop이 영상을 출력합니다.](figures/architecture.ko.svg)

[크게 보기](figures/architecture.ko.svg) · [HTML 원본](figures/architecture.ko.html)

패키지의 일곱 파일은 `SKILL.md`, `agents/openai.yaml`, `LICENSE`와 `references/` 아래의 `stages.md`, `handoff.md`, `directing.md`, `capabilities.md`입니다.

Orca는 역할별로 대화를 나누지만 여러 세션이 같은 파일시스템을 쓸 수 있습니다. 파일 접근까지 격리해야 하는 작품은 새 Run으로 시작할 수 없습니다.

<a id="스킬-안에는-어떤-규칙이-있나요"></a>

## 패키지 구성

Film Flow는 사용자가 `/film-flow` 또는 `$film-flow`를 직접 입력할 때만 시작합니다. 패키지에는 핵심 운영 규칙과 함께 단계, 인계, 연출, 기능 제한을 다루는 참조 문서 네 편이 들어 있습니다.

설치 도구, 렌더러, 테스트, 사전 점검 스크립트, 결과 품질을 스스로 판정하는 자동 스크립트는 포함하지 않습니다. 편집본은 사람이 화면과 소리를 보고 들으며 평가합니다.

<a id="역할과-책임"></a>
<a id="컷-하나가-오가는-과정"></a>
<a id="작업-파일이-놓이는-곳"></a>

## 연출과 실행의 경계

Film Flow는 AI 세션이 따르는 운영 지침을 제공합니다. 사용자는 터미널 점검 없이 채팅으로 요청하고 도구 실행은 제작팀이 맡습니다.

| 영역 | 담당 역할 |
|---|---|
| 사용자 | 촬영분, 제한 사항, 채팅에서 내리는 세 가지 결정 (Pilot, 전체 시사본, 최종 파일) |
| Film Flow | 연출, 역할, 단계, 관찰 한도, 인계 규칙 |
| Orca | 작품당 Run 한 개, 세션 확인, 워커 실행, 메시지 전달, `worker_done` 신호 |
| Workshop | 읽기 전용 원본 열기, `observe`로 지정한 구간만 추출, `edit.json` 채택(`adopted: true`), 로컬 렌더 |

예를 들어 한 사람이 "이제 갈까?"라고 묻고 상대가 잠시 뒤 웃는 `S001` 촬영분으로 사용자가 채팅에서 작품을 요청했다고 가정합니다. 촬영분이 적고 Director가 미정이면 Film Flow는 Coordinator가 `brief.md`를 쓰고 장면과 소리가 모델 제공사에 전달될 수 있음을 한 번 알리며 한 사건을 `pilot_only`로 기록하도록 안내합니다. Orca는 분리된 세션을 실행하고 `worker_done` 신호를 돌려줍니다. Film Me의 Workshop은 `S001`을 열고 `observe`로 `[10000, 14000)` 구간을 `12 fps`로 제공하며 편집 결과를 채택해 `adopted: true`를 반환한 뒤 채팅 승인을 위한 Pilot을 렌더합니다.

<a id="재개-전용--film-me-계약-1013"></a>

## 호환 조건과 중단 기준

신규 `1.4.1` Run은 네 가지 조건을 충족해야 합니다.

- **Workshop 계약.** `workshop/README.md`가 Film Me `v1.4.1`처럼 계약 `1.4`, engine `6`, 필수 동작을 선언해야 하며 `mode` 설정은 받지 않습니다.
- **Coordinator.** Orca와 전역 지침이 Coordinator(`codex`, `gpt-6.3-astra`, `xhigh`)와 일치해야 하며 전역 지침에 `gpt-6.2-astra`가 남아 있으면 `v7` Run을 시작할 수 없습니다. Orca가 model이나 effort를 비워 두면 Coordinator가 `start`를 실행하는 호스트의 프로젝트 루트에서 `python -m workshop session`을 실행합니다.
- **Orca와 Run 상태.** 로컬에 `orca-cli`와 `orchestration` Skill이 설치되어 있고 해당 작품에 열린 요청이 없어야 합니다. 같은 촬영분으로 새 작품을 만들 때는 이전 요청을 마친 뒤 새 Run ID와 `--restart`를 쓰며 경로와 연출 메모만 이어 갑니다.
- **기존 작품(재개 전용).** 기존 `1.4` Run은 `run.json`을 바꾸지 않고 원래 버전을 유지합니다. 계약 `1.0`–`1.3`과 `v3`–`v6`은 원래 계약과 환경에서만 이어 가는 재개 전용입니다.

Coordinator 확인이 맞지 않거나 Workshop이 계약 `1.4`를 지원하지 않거나 세션 간 격리가 필요하면 Run을 만들기 전에 중단합니다. 부족한 조건을 알리고 `brief.md`를 보존하며 전역 지침과 설치된 파일은 수정하지 않습니다. 필수 Director를 쓸 수 없으면 로컬 준비까지만 마치고 모델을 임의로 바꾸지 않은 채 멈춥니다. 도구가 실패하면 해당 단계를 중단하고 이전 정상 파일을 보존한 뒤 비밀 정보와 개인 정보를 뺀 실패 단계와 오류를 보고합니다.

## 다음 단계

위 조건을 확인했다면 채팅에서 `/film-flow` 또는 `$film-flow`를 호출해 촬영분 경로와 작품 목표를 입력하면 됩니다.

## 함께 읽기

[Film Me와의 연계](film-me.ko.md) · [제작을 운영하는 Skill](skills.ko.md) · [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/main/docs/architecture.ko.md)
