# 연출과 제작, 결정은 누가 맡나요?

[English](architecture.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

감독이 부두를 보여주는 동안에도 웃음소리를 남기고 싶어 합니다. 이 일은 누가 배정하고, 화면은 누가 만들고, 컷은 누가 바꿀까요? 역할에 따라 답이 다릅니다.

## 역할과 책임

| 구분 | 맡는 일 |
|---|---|
| 사용자 | 채팅에서 요청합니다. 연출 방향을 고르고 전체 시사본을 승인하고 납품본을 수락합니다. 추가 비용, 공개 게시, 외부 전달, 모델 변경을 결정합니다. |
| Orca | 영화 한 편의 작업 단위인 Run, 세션, 작업(Task), 전달 기록(Dispatch), 완료 신호를 관리합니다. |
| Film Flow | 시점별 담당자와 사용자 결정을 기다릴 지점을 정하는 스킬입니다. |
| 진행 담당자(Coordinator) | Run을 맡아 작업을 배정하고 세션과 모델을 관리하며 최종 출력을 요청합니다. 어디서 컷을 끊을지는 감독이 정합니다. |
| 감독(Director) | 한 세션에서 이야기 구성부터 시안, 편집, 마무리와 수정까지 맡습니다. 감독과 진행 담당자가 모두 Astra여도 세션은 따로 씁니다. |
| Scout, Close look, 관객(Audience) | 많은 분량, 불명확한 구간, 첫인상을 도와주는 선택 역할입니다. 쓸 수 없으면 생략합니다. |
| Workshop | 영상 프로젝트의 로컬 도구입니다. Film Me에서는 촬영분을 읽고 구간 영상과 시사본을 만들며, 효과를 적용하고 승인된 편집을 출력합니다. |
| 격리 렌더러 | 필요할 때만 쓰는 오프라인 환경입니다. 촬영본에 접근하지 않고 감독이 작성한 소스로 그래픽을 그립니다. |

## 컷 하나가 오가는 과정

1. 사용자가 빈 부두가 보이는 동안 웃음을 남겨 달라고 합니다. 진행 담당자가 대화 장면을 배정하고 감독은 [전달된 표본](models.ko.md#제작진이-보고-들을-수-있는-범위)에서 쉼의 위치를 찾습니다.
2. 감독이 `edit.json`에 화면과 소리 구간을 따로 적습니다. Film Me의 `observe --edit`가 연결 구간을 렌더링하고 표본을 만듭니다.
3. 감독이 앞뒤를 대조해 타이밍을 조절합니다. 사용자는 시안이나 전체 시사본에서 결과를 듣습니다.

사용자는 내내 채팅만 씁니다. 프로젝트의 내부 명령과 세션 연결, 요청은 진행 담당자가 처리합니다.

## 스킬 안에는 어떤 규칙이 있나요?

[SKILL.md](../skills/film-flow/SKILL.md)에서 시작 조건과 모델 배정을 정합니다. 작업하다가 판단이 필요할 때는 다음 네 문서를 참고합니다.

| 궁금한 점 | 찾아볼 규칙 |
|---|---|
| 언제 다음 단계로 넘어가나요? | [제작 단계](../skills/film-flow/references/stages.md) |
| 어떤 리듬으로 편집할까요? | [연출](../skills/film-flow/references/directing.md). 두 후보 모두 같은 지침을 받습니다. |
| 작업을 배정할 때 무엇을 전달하고, 어떻게 재개하나요? | [인수인계](../skills/film-flow/references/handoff.md) |
| 모델이나 도구를 쓸 수 없으면 어떻게 하나요? | [기능과 제한](../skills/film-flow/references/capabilities.md) |

## 작업 파일이 놓이는 곳

스킬을 전역에 설치해도 작업 파일은 **영상 프로젝트**에 생깁니다. `RUN_ID`는 Orca가 부여한 식별자입니다.

| 경로 | 내용 |
|---|---|
| `input/` | 읽기 전용 원본. Workshop은 사용자가 지정한 것만 읽습니다. |
| `cache/` | 다시 만들 수 있는 로컬 작업 파일입니다. |
| `work/film-flow/RUN_ID/` | 영화 한 편의 기록과 요청, 이야기, 편집. 한 파일은 한 번에 한 명만 씁니다. |
| `output/film-flow/RUN_ID/` | 납품 파일. 이전 출력은 그대로 둡니다. |

자세한 내용은 [인수인계 규칙](../skills/film-flow/references/handoff.md)과 [Film Me 작업공간](https://github.com/soom-kang/film-me/blob/main/docs/workspace.ko.md)에 있습니다.

[영화 한 편 따라가기](workflow.ko.md) · [Workshop과 주고받는 자료](film-me.ko.md)

## 재개 전용 · Film Me 계약 1.0~1.3

v1.4.0 이전에 시작한 Run은 처음의 스킬, 진행 담당자, 작업 공간, 계약, 기록된 모드를 유지합니다. 전체 규칙은 [v1.3.0 스킬](https://github.com/soom-kang/film-flow/tree/v1.3.0/skills/film-flow)에 있습니다. 새 작품에는 아래 구조를 쓰지 않습니다.

![Orca가 역할별 세션을 운영하고 Film Flow가 일을 나눕니다. Film Me가 로컬에서 영상을 만들면 사용자가 사본 전달과 승인을 결정합니다.](figures/architecture.ko.svg)

[도식 크게 보기](figures/architecture.ko.svg) · [HTML 원본](figures/architecture.ko.html)

| 경로 | 내용과 접근 범위 |
|---|---|
| `input/`과 `cache/` | 모델 세션은 두 폴더 모두 열 수 없습니다. |
| `work/film-flow/RUN_ID/` | `brief.md`와 `run.json` 등 제작 기록. 세션에 폴더 전체를 열어 주지 않습니다. |
| Run 안의 `packets/LABEL/` | 한 세션에 전달할 지시와 사용자가 허락한 사본입니다. |
| `pilot/CANDIDATE/`와 `revisions/r01/` | 담당자가 작성하는 `story.md`와 `edit.json` 등이 놓입니다. |
| `private/renders/revisions/r01/` | 고정한 편집안과 `preview.mp4`, `timeline.json`, `binding.json`. 사용자와 로컬 Workshop만 열 수 있습니다. |
| `output/film-flow/RUN_ID/r01/a01/master.mp4` | 해당 편집본을 처음 출력한 파일입니다. |

로컬 중계 도구나 진행 담당자가 허락된 편집본 번호와 시간 구간을 전달합니다. 결과 사본은 사용자가 감독에게 전달을 허락합니다. 이후 수정하려면 새 편집본을 만듭니다. 보호 계약이 없는 프로젝트는 보통 편집본 폴더에 시사본과 타임라인을 함께 둡니다.
