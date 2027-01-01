# Film Flow만으로 할 수 있는 일

[English](architecture.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.6.0

Film Flow는 한 편을 만드는 순서와 역할을 정합니다. Orca는 세션을 연결하고, Film Me의 Workshop은 Mac에서 원본을 읽어 영상을 만듭니다. 새 작품은 [시작 조건](setup.ko.md)이 맞는 작업공간에서만 엽니다.

## 어느 쪽에서 무엇을 처리하나요?

| 담당 | 맡은 일 | 다음 단계에 넘기는 것 |
|---|---|---|
| Film Flow와 Orca | Coordinator가 작업 범위와 실제 세션을 연결하고 중단한 배정부터 찾습니다. | 작업 지시와 허용 범위, 남은 시간 |
| Film Me의 Workshop | 로컬에서 원본을 읽고 구간별 화면과 소리를 준비합니다. | 시간순 모음과 개별 표본, 허용된 전사와 음량, 빠진 구간 |
| 두 감독과 선택된 감독 | 같은 사건으로 각각 시안을 만들고, 사용자가 고른 감독이 같은 세션에서 본편을 편집합니다. | 편집표와 장면별 판단, 확인할 시각 |
| Coordinator와 Workshop | 실제 화면에서 가림을 확인하고 채택한 편집을 출력합니다. | 비교할 두 시안, 피드백용 전편, 승인 묶음, 최종본 |

작업 중 필요한 자료는 허용한 모델 세션에 전달될 수 있습니다. 출력용 가림이 원본 표본까지 가려 주지는 않습니다. [조사 범위](observation.ko.md)와 [새 판에서 다시 볼 부분](recovery.ko.md)을 구분해 기록합니다.

<a id="스킬-안에는-어떤-규칙이-있나요"></a>

## 패키지 구성

[SKILL.md](../skills/film-flow/SKILL.md)에 호출 조건과 모델 배정표가 있습니다. `agents/openai.yaml`, `LICENSE`와 아래 네 참조 문서를 포함해 총 일곱 파일입니다.

| 작업 | 읽을 문서 |
|---|---|
| 요청부터 최종 수락까지 | [stages.md](../skills/film-flow/references/stages.md) |
| 배정, 원본 범위, 편집안과 결정 인계 | [handoff.md](../skills/film-flow/references/handoff.md) |
| 장면 선택, 호흡과 효과 | [directing.md](../skills/film-flow/references/directing.md) |
| 세션별 접근 범위와 오류 대응 | [capabilities.md](../skills/film-flow/references/capabilities.md) |

<a id="역할과-책임"></a>
<a id="컷-하나가-오가는-과정"></a>
<a id="작업-파일이-놓이는-곳"></a>

## 연출과 실행의 경계

1. Coordinator가 허용한 촬영분과 제한을 기록하고, 같은 사건과 핵심 순간을 두 감독에게 전달합니다.
2. 각 감독이 독립적으로 편집합니다. Workshop은 원본 판과 배정 구간이 같은지 확인하고 익명 사본 두 편과 시각표를 만듭니다.
3. 사용자가 원하는 흐름과 세부 효과를 고릅니다. 선택한 감독이 같은 세션에서 본편을 이어 갑니다.
4. `balanced` 전편으로 피드백을 받고, `conform` 전편과 세부 구간을 함께 승인합니다. 승인 당시의 편집과 가림을 고정하고 최종 파일을 만들어 사용자에게 전달합니다.

Orca의 여러 세션이 같은 파일시스템을 쓸 수 있습니다. 강제 격리가 필요한 작업은 시작하지 않습니다. 기존 작품은 [처음 사용한 계약으로 재개](recovery.ko.md)합니다.

<a id="재개-전용--film-me-계약-1013"></a>

## 작업 원칙

두 프로젝트에 검증·테스트 전용 코드나 임시 점검 스크립트를 만들지 않습니다. 실제 작업 오류는 해당 구간과 함께 알립니다. 편집의 호흡과 소리는 사람이 직접 보고 들은 범위에서 판단합니다.

## 함께 읽기

[Film Me와의 연계](film-me.ko.md) · [제작을 운영하는 Skill](skills.ko.md) · [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/v1.6.0/docs/architecture.ko.md)

## 계약 1.6

시작 계약과 장부 양쪽에 소유자·스레드·모델을 연결한다. 원본 계획 판과 출력별 재생 기록은 따로 보존한다. [연동 조건](../skills/film-flow/SKILL.md)
