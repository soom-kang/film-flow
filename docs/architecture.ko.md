# 연출과 제작, 결정은 누가 맡나요?

[English](architecture.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

부두를 보여주는 동안에도 웃음소리를 남겨 달라고 감독이 요청했습니다. 원본은 누가 열 수 있고, 웃음이 끝나는 시점은 누가 바꿀까요? 프로젝트와 역할에 따라 할 수 있는 일이 다릅니다.

![Orca가 역할별 세션을 운영하고 Film Flow가 일을 나눕니다. Film Me가 로컬에서 영상을 만들면 사용자가 사본 전달과 승인을 결정합니다.](figures/architecture.ko.svg)

[도식 크게 보기](figures/architecture.ko.svg) · [HTML 원본](figures/architecture.ko.html)

## 역할과 책임

| 구분 | 맡는 일 |
|---|---|
| 사용자 | 제작 조건과 권한, 예산을 정합니다. 연출 방향과 전체 편집본을 승인하고 납품 파일을 수락합니다. |
| Orca | 영화 한 편의 작업 단위인 Run, 세션, 작업(Task), 전달 기록(Dispatch), 완료 신호를 관리합니다. |
| Film Flow | 단계별 담당자와 전달 자료, 사용자 결정을 기다릴 시점을 정하는 스킬입니다. |
| 진행 담당자(Coordinator) | Run을 맡아 합의 내용을 기록하고 작업을 배정하며 로컬 Workshop에 최종 출력을 요청합니다. 어디서 컷을 끊을지는 감독이 정합니다. |
| 감독(Director) | 한 세션에서 이야기 구성부터 시안, 편집, 마무리와 수정까지 맡습니다. 감독과 진행 담당자가 모두 Astra여도 세션은 따로 씁니다. |
| 조사 담당자(Scout)와 관객(Audience) | 분량이 많으면 Scout가 장면을 관찰해 기록합니다. 관객은 새 세션에서 검토 단계에 처음 올라온 전체 시사본을 봅니다. |
| Workshop | 영상 프로젝트의 로컬 도구입니다. Film Me에서는 원본을 보호하고 구간 영상과 시사본을 만들며 승인된 편집본을 출력합니다. |
| 격리 렌더러 | 필요할 때만 쓰는 오프라인 환경입니다. 촬영본에 접근하지 않고 감독이 작성한 소스로 그래픽을 그립니다. |

## 컷 하나가 오가는 과정

1. 사용자가 대화 장면에서 행인을 가린 사본을 감독 세션에 허락합니다. 감독은 웃음을 듣고 부두가 보이는 동안에도 그 소리를 남기기로 합니다.
2. 감독이 `edit.json`에 화면과 소리 구간을 따로 적습니다. 로컬 중계 도구나 진행 담당자가 허락된 편집본 번호와 시간 구간을 전달하면 로컬 Workshop이 해당 구간을 만듭니다.
3. 사용자가 감독에게 결과 사본을 전달합니다. 감독은 앞뒤 맥락까지 보고 타이밍을 조절합니다. 전체 시사본을 만든 뒤에 수정하려면 새 편집본을 만듭니다.

## 스킬 안에는 어떤 규칙이 있나요?

[SKILL.md](../skills/film-flow/SKILL.md)에서 시작 조건과 모델 배정을 정합니다. 작업하다가 판단이 필요할 때는 다음 네 문서를 참고합니다.

| 궁금한 점 | 찾아볼 규칙 |
|---|---|
| 언제 다음 단계로 넘어가나요? | [제작 단계](../skills/film-flow/references/stages.md)에서 담당자와 결과물, 멈출 시점을 정합니다. |
| 어떤 리듬으로 편집할까요? | [연출](../skills/film-flow/references/directing.md)에서 이야기와 리듬, 소리를 다룹니다. 두 후보 모두 같은 지침을 받습니다. |
| 어떤 파일을 주고받을 수 있나요? | [인수인계](../skills/film-flow/references/handoff.md)에서 작성 권한과 편집본, 전달 기록, 재개 방법을 설명합니다. |
| 이 영상을 모델에 보내도 되나요? | [기능과 제한](../skills/film-flow/references/capabilities.md)에서 접근 범위와 보류, 복구 조건을 정합니다. |

## 작업 파일이 놓이는 곳

스킬을 전역에 설치해도 작업 파일은 **영상 프로젝트**에 생깁니다. `RUN_ID`는 Orca가 부여한 식별자입니다. 아래는 보호 계약을 쓰는 Film Me의 구조입니다.

| 경로 | 내용과 접근 범위 |
|---|---|
| `input/`과 `cache/` | 각각 읽기 전용 원본과 로컬 작업 사본을 둡니다. 모델 세션은 두 폴더 모두 열 수 없습니다. |
| `work/film-flow/RUN_ID/` | `brief.md`와 `run.json` 등 제작 기록을 둡니다. 세션에 폴더 전체를 열어 주지 않습니다. |
| Run 안의 `packets/LABEL/` | 한 세션에 전달할 지시와 허락한 사본입니다. |
| `pilot/CANDIDATE/`와 `revisions/r01/` | 담당자가 작성하는 `story.md`와 `edit.json` 등이 놓입니다. 한 파일은 한 번에 한 명만 씁니다. |
| `private/renders/revisions/r01/` | Workshop이 고정한 편집안과 `preview.mp4`, `timeline.json`, `binding.json`을 둡니다. 비공개 기록은 사용자와 로컬 Workshop만 열 수 있습니다. |
| `output/film-flow/RUN_ID/r01/a01/master.mp4` | 해당 편집본을 처음 출력한 파일입니다. 이전 출력은 그대로 둡니다. |

보호 계약이 없는 프로젝트는 보통 편집본 폴더에 시사본과 타임라인을 함께 둡니다. [인수인계 규칙](../skills/film-flow/references/handoff.md)에서 두 구조를 비교하고 [Film Me 작업 공간](https://github.com/soom-kang/film-me/blob/main/docs/workspace.ko.md)에서 로컬 파일의 쓰임을 살펴보세요.

[아홉 제작 단계 따라가기](workflow.ko.md) · [Workshop과 주고받는 자료](film-me.ko.md)
