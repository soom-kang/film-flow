# Film Flow 사용 안내

[English](README.md) · **한국어** · [첫 화면](../README.ko.md)

다들 왜 이렇게 일찍 일어나 항구에 왔냐는 친구의 말에 웃음이 터집니다. 그 순간을 담은 가족 브이로그가 첫 요청에서 납품까지 어떻게 달라지는지 따라가 봅니다. 영상과 대사, 시각, 선택은 모두 설명을 위해 만든 예입니다.

![한 편의 제작 과정을 따라가거나 연출과 승인처럼 지금 필요한 주제부터 살펴보세요.](figures/guide.ko.svg)

[도식 크게 보기](figures/guide.ko.svg) · [HTML 원본](figures/guide.ko.html)

## 궁금한 것부터 찾아보세요

| 궁금한 점 | 읽을 문서 |
|---|---|
| 한 편은 어떤 과정으로 만들어지나요? | [제작 과정](workflow.ko.md) · 한 번의 요청과 세 가지 결정 |
| 스킬과 로컬 도구는 어떻게 연결되나요? | [아키텍처](architecture.ko.md) · Orca, Film Flow, Film Me |
| 감독 두 명을 비교하면 세션이 얼마나 늘어나나요? | [모델](models.ko.md) · 역할 배정과 세션 수, 모델을 쓸 수 없을 때 |
| 남기고 싶은 장면을 어떻게 설명하나요? | [연출](directing.ko.md) · 대화와 반응, 여백과 자막 |
| 시안을 어떻게 고르고 2분 10초쯤을 어떻게 고치나요? | [시청과 결정](production.ko.md) · 수정과 출력 |
| 모델은 어디까지 보나요? 중단한 편집은 어떻게 이어가나요? | [Orca 운영](orchestration.ko.md) · 작업 배정과 세션 복귀 |
| 얼굴을 가리거나 그래픽을 새로 만들 수 있나요? | [Film Me 연계](film-me.ko.md) · 로컬 작업실과 격리 렌더링 |
| 두 프로젝트의 버전은 어떻게 맞추나요? | [설치와 준비](setup.ko.md) · 버전과 이전 Run |

## 두 프로젝트의 문서를 함께 읽는 법

Film Flow는 **다음에 누가 무엇을 맡을지** 정합니다. [Film Me 안내서](https://github.com/soom-kang/film-me/blob/main/docs/README.ko.md)는 로컬 도구로 무엇을 만들 수 있는지 설명합니다. 여기서 [감독을 고르는 법](production.ko.md)을 읽은 뒤, Film Me에서 [감독이 쓸 수 있는 재료](https://github.com/soom-kang/film-me/blob/main/docs/materials.ko.md)를 살펴보세요.

이 문서는 Film Flow v1.4.0과 제작 절차 v7을 다룹니다. 제목에 ‘재개 전용’이 붙은 절은 이전 버전으로 시작한 작품에만 해당합니다. 새 작품에는 적용하지 않습니다. 실제 Run에서는 설치한 버전의 [SKILL.md](../skills/film-flow/SKILL.md)와 그 안에서 연결하는 네 가지 규칙, 영상 프로젝트의 `workshop/README.md`를 따릅니다.
