# Film Flow 문서 찾아보기

[English](README.md) · **한국어** · [Film Flow](../README.ko.md) · v1.5.5 · [v1.5.5 업데이트 노트](updates-v1.5.5.ko.md)

새 작품의 [예고와 본편 연출](directing.ko.md#opening), [전달 전 검수](production.ko.md#story-checks)는 이 작업판 기준입니다. 버전이 고정된 외부 링크에는 배포 당시 안내가 남아 있습니다. 저장소의 지침을 수정해도 이미 설치한 Skill은 자동으로 바뀌지 않습니다.

먼저 지금 결정할 일을 고르세요. Film Flow에서 채팅 승인, 역할 배정과 작업 재개 방법을 찾을 수 있습니다. 명령어와 파일 형식은 Film Me 안내로 연결됩니다.

[시작 조건](setup.ko.md)을 확인한 뒤 [제작 단계](workflow.ko.md)와 [시안 비교](directing.ko.md)를 읽으세요. 현재 작업판은 Film Flow와 Film Me 1.5.5, workflow v8, Workshop 계약 1.5, 엔진 7을 함께 씁니다. 명령은 같은 버전의 Film Me `workshop/README.ko.md`에서 확인하세요.

<a id="두-프로젝트의-문서를-함께-읽는-법"></a>

## 어디까지 읽으면 되나요?

처음 요청한다면 [Film Flow](../README.ko.md)에서 촬영 폴더와 제한 사항을 어떻게 적는지 확인하세요. [첫 작품 준비](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/getting-started.ko.md)를 마친 뒤 채팅에서 `/film-flow`로 작품을 요청합니다. 세 가지 결정은 [승인과 수정](production.ko.md)에서, 역할과 작업 배정은 [세션과 작업 인계](orchestration.ko.md)에서 확인할 수 있습니다.

<a id="궁금한-것부터-찾아보세요"></a>

## 빠른 찾기

| 질문 | 다음 행동 |
|---|---|
| 시안 두 편에서 서로 다른 요소를 고를 때 | [시안과 조합본](directing.ko.md) |
| [전편 예고](directing.ko.md#opening)에서 본편으로 넘어가거나 장소가 바뀔 때 | [제목·부제·장소 소개의 움직임](directing.ko.md#kinetic-type), [풍경, 독백과 반응](directing.ko.md#diary) |
| 전달 전 편집본과 실제 출력에서 확인할 때 | [이야기와 소리 검수](production.ko.md#story-checks) |
| 첫 전편과 승인용 묶음의 차이가 궁금할 때 | [세 번의 결정](production.ko.md) |
| 두 프로젝트의 역할과 작업 규칙을 찾을 때 | [프로젝트 구조](architecture.ko.md) · [저장소 작업 규칙](../AGENTS.md) |
| 전체 시사본 `r01`을 `r02`로 수정할 때 | [승인과 수정](production.ko.md) |
| `1.5` 또는 이전 계약으로 시작한 작업을 이어 갈 때 | [작업 재개와 재제작](recovery.ko.md) |
| `S001` `[10000, 14000)`을 `12 fps`로 요청할 `observe --source` 인자를 확인할 때 | [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/v1.5.5/workshop/README.ko.md) |

## 주제별 안내

### 사용 안내

**한 편 만들기**

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/getting-started.ko.md) → [첫 요청부터 최종본까지](workflow.ko.md) → [시안과 감독 선택](directing.ko.md) → [승인과 수정](production.ko.md) → [납품과 수락](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/delivery.ko.md)

- **[시안과 감독 선택](directing.ko.md)** — 같은 사건의 익명 시안 두 편에서 원하는 요소를 어떻게 고르나요?
- **[승인과 수정](production.ko.md)** — 컷을 바꾸거나 출력만 다시 할 때 어떤 승인이 필요한가요?

### 개념

**연출에서 파일까지**

[Film Flow의 역할](architecture.ko.md) → [Film Me와의 연계](film-me.ko.md) → [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/architecture.ko.md) → [제작 단계별 파일](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/workflow.ko.md)

- **[Film Flow의 역할](architecture.ko.md)** — Skill을 설치하면 어디까지 할 수 있고 어떤 도구를 더 준비해야 하나요?
- **[Film Me와의 연계](film-me.ko.md)** — 감독이 받은 작업과 편집안이 어떻게 시사본으로 이어지나요?
- **[첫 요청부터 최종본까지](workflow.ko.md)** — 아홉 단계는 누가 맡고, 사용자는 언제 세 번의 결정을 내리나요?

### 기술 참조

**관찰 근거 찾기**

[역할별 모델과 effort](models.ko.md) → [영상과 소리의 관찰 범위](observation.ko.md) → [세션별로 열 수 있는 자료](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/models.ko.md) → [관찰 결과 읽기](https://github.com/soom-kang/film-me/blob/v1.5.5/docs/observation.ko.md) → [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/v1.5.5/workshop/README.ko.md)

- **[역할별 모델과 effort](models.ko.md)** — 여덟 역할에 배정되는 agent, 모델과 effort를 확인합니다.
- **[영상과 소리의 관찰 범위](observation.ko.md)** — 화면과 전사, 음량만으로 어디까지 알 수 있나요?
- **[세션과 작업 인계](orchestration.ko.md)** — 같은 작업을 두 번 보내지 않고 담당 세션에 다시 연결하는 법을 살펴봅니다.
- **[제작을 운영하는 Skill](skills.ko.md)** — Coordinator가 운영 Skill 세 개를 언제, 왜 읽는지 확인합니다.

### 운영

**작업 이어 가기**

[작업 재개와 재제작](recovery.ko.md) → [설치본과 계약별 버전](setup.ko.md) → [담당 세션에 다시 연결하기](orchestration.ko.md)

- **[Film Flow 설치와 시작](setup.ko.md)** — 설치한 Skill과 Coordinator, Workshop이 새 작품을 시작할 조건에 맞는지 확인합니다.
- **[작업 재개와 재제작](recovery.ko.md)** — 요청을 기다릴 때, 작업을 이어 갈 때, 새 ID로 다시 만들 때를 구분합니다.
