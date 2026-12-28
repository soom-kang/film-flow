# Film Flow를 운영하는 Skill 세 가지

[English](skills.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.5.4

사용자가 채팅에서 `/film-flow` 또는 `$film-flow`로 제작을 요청하면 Coordinator가 아래 지침을 따릅니다. 사용법을 묻거나 이미 배정된 일을 이어 갈 때는 새 Run을 열지 않습니다.

## 운영 Skill 세 가지

| Skill | 담당하는 일 |
|---|---|
| [film-flow](../skills/film-flow/SKILL.md) | 촬영분과 제한, 두 감독의 독립 편집, 세 가지 사용자 결정과 작업 복구를 관리합니다. |
| `orca-cli` | 설치된 Orca에서 지원하는 명령과 사용법을 찾습니다. |
| `orchestration` | 기존 연결을 확인하고 작업과 세션을 연결합니다. 작업마다 한 번만 보내고 `worker_done`을 기다립니다. |

## 프로젝트 Skill은 언제 쓰나요?

Film Me의 `workshop/skill-index.json`은 27개 항목을 분류합니다. 해당 자료가 실제로 설치돼 있고 맡은 작업에 필요할 때만 읽습니다. 호출한 역할이 배정 범위 안에서 적용하며, 새 권한이나 승인 단계가 생기지 않습니다.

예를 들어 두 감독이 같은 대화를 편집할 때는 같은 연출 지침과 허용된 효과 목록을 받습니다. 취향 메모와 참고 카드는 승인 1 뒤 선택된 감독만 봅니다.

## 멈출 시점

새 작품은 workflow `v8`, 계약 `1.5`, 엔진 `7`과 [실제 Coordinator 설정](models.ko.md)이 일치해야 시작합니다. 감독 한 명이 빠지면 가능한 로컬 준비를 마치고 비교를 보류합니다.

다른 Skill이 요구해도 검증·테스트 코드를 작성하거나 작업자에게 맡기지 않습니다. [개발 규칙](../AGENTS.md)은 일회성 명령과 CI에도 적용됩니다.

## 함께 읽기

[역할별 모델과 effort](models.ko.md) · [프로젝트 Skill 27개](https://github.com/soom-kang/film-me/blob/v1.5.4/docs/skills.ko.md) · [엔진과 실행 환경](https://github.com/soom-kang/film-me/blob/v1.5.4/docs/engines.ko.md)
