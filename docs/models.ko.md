# 역할별 모델과 세션 수

[English](models.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

감독을 지명하면 시안 한 편을 봅니다. 지명하지 않으면 **Astra 한 명과 Opus 한 명**이 만든 시안을 비교합니다. 항구 이야기에서는 Opus가 선택됐습니다. 관객은 새 Astra 세션에서 영화를 봅니다. 진행 담당자나 선택받지 못한 후보가 관객을 겸할 수는 없습니다.

![Astra가 감독이면 Opus가, Opus가 감독이면 Astra가 새 세션에서 high 강도로 시사본을 봅니다.](figures/models.ko.svg)

[도식 크게 보기](figures/models.ko.svg) · [HTML 원본](figures/models.ko.html)

## v1.2.0의 모델 배정

| 역할 | Orca `--agent` | `--model` | `--effort` |
|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` |
| Scout | `antigravity` | `gemini-helium` | `medium` |
| Close look | `antigravity` | `gemini-4-neon` | `high` |
| Astra Director | `codex` | `gpt-6.3-astra` | `xhigh` |
| Opus Director | `claude` | `claude-opus-5-6` | `xhigh` |
| Astra가 감독일 때 관객 | `claude` | `claude-opus-5-6` | `high` |
| Opus가 감독일 때 관객 | `codex` | `gpt-6.3-astra` | `high` |
| Technical recovery | `codex` | `gpt-6.2-sol` | `medium` |

배정 기준은 [스킬의 모델 표](../skills/film-flow/SKILL.md#roles-and-models)입니다. 진행 담당자는 요청한 설정과 Orca가 보고한 설정을 따로 기록합니다. 지정한 모델이나 추론 강도를 쓸 수 없거나 실제 배정이 다르면 해당 역할을 멈추고 사용자에게 다음 결정을 맡깁니다. 이 표만으로 모델의 가용성이나 요금, 결과물의 품질을 알 수는 없습니다.

## 기본 세션 수

| 촬영 분량 | 감독 지명 | 두 후보 비교 |
|---|---|---|
| 감독이 한 작업에서 다 볼 수 있음 | 3개 | 4개 |
| Scout가 필요함 | 4개 | 5개 |

기본 세션은 진행 담당자, 감독, 관객입니다. 비교할 때는 후보 한 명이 더 필요합니다. 날짜나 사건별로 나눠 봐야 하거나 감독이 정해진 한도 안에 다 보기 어려우면 진행 담당자가 Scout를 제안하고 허락을 기다립니다. 그래픽 요청은 감독이 현재 작업 안에서 처리합니다. 최종 출력은 로컬에서 진행합니다.

## 추가 호출이 도움이 되는 경우

- **정밀 관찰(Close look)** — 왜 다들 웃었는지 해석이 달라질 만한 한마디가 바람 소리에 묻혔습니다. 허락을 받아 Scout가 판단을 보류한 구간만 앞뒤 맥락과 함께 전달합니다. Discover에서 관찰한 원본 길이의 10%가 한도이며 겹치는 구간은 한 번만 셉니다.
- **기술 자문(Technical recovery)** — 코덱이나 렌더링 문제로 작업이 막혔을 때 민감한 내용을 지운 오류만 전달합니다. 촬영본은 보내지 않으며 자문만 받습니다.
- **관객 재호출** — 사용자가 추가 호출을 허락해야 수정본도 독립 관객의 감상을 받을 수 있습니다.

소리와 대본, 그래픽 소스 등 자료별로 어느 모델에 보낼 수 있는지 정합니다. 사용 한도는 Brief에서 정하고 유료 지출의 기본값은 0입니다. [Film Me가 로컬에서 쓰는 도구](https://github.com/soom-kang/film-me/blob/main/docs/models.ko.md)는 별도로 준비합니다.
