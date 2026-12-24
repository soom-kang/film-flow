![Film Flow — 동틀 무렵 등대 근처를 지나온 배의 물결](docs/assets/film-flow.png)

# Film Flow

[English](README.md) · **한국어** · [문서 목록](docs/README.ko.md)

**Film Flow는 Orca에서 여행과 일상 브이로그의 연출을 맡는 스킬입니다.** [Film Me](https://github.com/soom-kang/film-me/blob/main/README.ko.md)는 원본을 보호하고 편집안을 영상으로 만드는 macOS용 하네스입니다. 사용자는 연출 방향을 고르고, 전체 편집본을 검토하고, 마지막으로 납품 파일을 수락합니다.

[Film Flow v1.2.0](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) · 제작 절차 v7 · [설치와 준비](docs/setup.ko.md) · [ZIP 다운로드](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) · [.skill 다운로드](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) · [변경 이력](CHANGELOG.md)

## 한 편을 한 감독이 끝까지 맡습니다

조용한 부두에서 친구가 “우리 여기 왜 왔지?” 하고 묻고는 화면 밖으로 걸어 나갑니다. 한 박자 늦게 웃음이 터집니다. 듣던 친구의 표정을 보여줄까요? 아니면 빈 부두를 그대로 비추고 웃음소리만 들려줄까요?

**감독(Director)**은 이런 선택을 내리고 같은 세션에서 마지막 편집까지 책임집니다. **진행 담당자(Coordinator)**는 별도 세션에서 영화 한 편의 제작 과정(Orca Run)을 관리합니다. 진행 상황을 기록하고 중요한 결정은 사용자에게 맡깁니다. 감독의 편집안을 화면과 소리로 옮기는 곳이 Film Me의 로컬 작업실인 **Workshop**입니다.

![Film Flow에서 편집안을 넘기면 Film Me가 영상을 만듭니다. 사용자가 각 세션에 전달할 사본을 정하고 세 차례 승인합니다.](docs/figures/architecture.ko.svg)

[도식 크게 보기](docs/figures/architecture.ko.svg) · [HTML 원본](docs/figures/architecture.ko.html)

[항구에서 시작한 한 편 따라가기](docs/workflow.ko.md) · [두 프로젝트의 연결 구조](docs/film-me.ko.md) · [역할별 모델](docs/models.ko.md)

## 첫 요청은 이렇게 해보세요

Orca에서 Film Me 프로젝트를 열고 Codex에 부탁하는 가상의 예입니다.

```text
$film-flow 하와이 여행을 가족과 볼 10분짜리 한국어 브이로그로 만들어주세요.
부두에서 친구가 던진 질문과 뒤이어 터진 웃음은 살려주세요. 시안 두 편을 비교하고 싶어요.
행인은 알아볼 수 없게 가려주세요. 모델에 영상이나 소리를 보내기 전에 먼저 물어봐 주세요.
유료 호출은 허용하지 않습니다. 프로젝트 이름은 ‘항구’로 해주세요.
```

Claude Code에서는 `/film-flow`로 호출합니다. 새 Run은 지정된 Codex 진행 담당자만 시작할 수 있습니다. 제작 조건(Brief)을 논의하는 동안에는 Run을 만들거나 원본을 열지 않습니다.

| 시청 시점 | 사용자가 결정할 일 |
|---|---|
| **1차 · 시안(Pilot)** | 같은 장면을 편집한 익명의 시안 두 편에서 방향을 고릅니다. 감독을 미리 지명하면 한 편을 봅니다. |
| **2차 · 전체 시사본** | 영화를 끝까지 본 뒤 독립 관객의 감상을 읽습니다. 수정을 요청하거나 그 편집본을 승인합니다. |
| **3차 · 납품본(Master)** | 실제로 받을 파일을 처음부터 끝까지 보고 듣습니다. 영상을 공개할지는 따로 결정합니다. |

## 영상을 열기 전에

ZIP과 `.skill` 중 어느 쪽을 받아도 같은 파일 일곱 개가 들어 있습니다. Workshop은 따로 준비합니다. Film Flow v1.2.0과 Film Me v1.2.0은 Workshop 계약 `1.2`와 엔진 `5`를 사용합니다. 다른 프로젝트도 자체 [Workshop](docs/film-me.ko.md#workshop이-갖춰야-할-기능)을 연결할 수 있습니다.

> **격리를 확인할 수 없다면 Brief에서 멈춥니다.** Film Me에서는 진행 담당자를 포함한 모든 모델 세션의 파일과 네트워크 접근을 실제로 제한해야 합니다. 현재 Orca 환경이 이 제한을 지키면서 같은 감독 세션으로 돌아올 수 있는지는 아직 확인되지 않았습니다. [설치와 준비](docs/setup.ko.md)에서 시작 조건을 살펴보세요.

## 더 읽기

- [아키텍처](docs/architecture.ko.md)와 [Orca 운영](docs/orchestration.ko.md)에서 역할과 접근 권한, 작업을 이어가는 방법을 설명합니다.
- [연출](docs/directing.ko.md)에서는 대화 장면을 어떻게 자를지, [시청과 승인](docs/production.ko.md)에서는 수정을 어떻게 요청할지 살펴봅니다.
- [v1.2.0의 그래픽 제작](docs/film-me.ko.md#그래픽과-장면-효과)에서는 작은 등대 그림이 장면에 들어가기까지의 과정을 따라갑니다. 지명하거나 선택한 감독이 프로젝트 도구를 쓸 수 있습니다. 익명 비교 중인 두 후보에게는 이 도구를 제공하지 않습니다.

## 사람이 직접 보고 듣는 원칙

이 프로젝트에서는 테스트나 자동 평가, 동작 확인, 사전 점검, QA용 스크립트를 만들지 않습니다. 기능 코드가 스스로 결과를 판정하는 것도 금지합니다. 일회성 명령과 CI, Film Me에도 같은 원칙이 적용되며 다른 스킬이 TDD를 요구해도 마찬가지입니다. 사람이 직접 보고 들어 판단하므로 짧은 결함을 놓칠 수 있습니다. 도구에 오류가 생기면 알리고 해당 작업을 멈춥니다.

[스킬과 운영 규칙](skills/film-flow/SKILL.md) · [MIT 라이선스](LICENSE)
