# 역할별 모델과 세션 수

[English](models.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

감독을 지명하면 시안 한 편을 봅니다. 지명하지 않으면 **Astra 한 명과 Opus 한 명**이 같은 사건으로 만든 시안을 이름을 가린 채 비교합니다. 항구 이야기에서는 Opus가 선택됐고 같은 세션으로 끝까지 맡습니다. 세션은 진행 담당자가 관리합니다. 사용자가 세션 번호를 찾거나 설정을 확인하지 않습니다.

## 모델 배정

| 역할 | 참여하는 때 | Orca `--agent` | `--model` | `--effort` |
|---|---|---|---|---|
| Coordinator | 언제나 | `codex` | `gpt-6.3-astra` | `xhigh` |
| Astra Director | 지명했거나 비교할 때 | `codex` | `gpt-6.3-astra` | `xhigh` |
| Opus Director | 지명했거나 비교할 때 | `claude` | `claude-opus-5-6` | `xhigh` |
| Scout | 선택. 많은 촬영분 | `antigravity` | `gemini-helium` | `medium` |
| Close look | 선택. Scout가 판단하지 못한 구간 | `antigravity` | `gemini-4-neon` | `high` |
| Astra가 감독일 때 관객 | 선택 | `claude` | `claude-opus-5-6` | `high` |
| Opus가 감독일 때 관객 | 선택 | `codex` | `gpt-6.3-astra` | `high` |
| Technical recovery | 선택. 코덱이나 렌더링 오류 자문 | `codex` | `gpt-6.2-sol` | `medium` |

배정 기준은 [스킬의 모델 표](../skills/film-flow/SKILL.md#roles-and-models)입니다. 이 표만으로 모델의 가용성이나 요금, 결과물의 품질을 알 수는 없습니다.

## 모델을 쓸 수 없을 때

| 상황 | 대응 |
|---|---|
| Scout, Close look, 관객을 쓸 수 없음 | 생략하고 계속합니다. |
| 감독을 지명하지 않았고 한 후보만 가능함 | 로컬 준비를 마친 뒤 그 감독으로 진행할지 묻습니다. |
| 쓸 수 있는 감독을 이미 지명함 | 묻지 않고 계속합니다. |
| 꼭 필요한 감독을 쓸 수 없음 | 로컬에서 할 수 있는 준비까지 하고 제약을 설명합니다. |
| 두 후보 모두 쓸 수 없음 | 그 단계에서 멈춥니다. 다른 모델로 자동 대체하지 않습니다. |

새 Run에는 Orca가 `gpt-6.3-astra`의 `xhigh`로 보고한 진행 담당자도 필요합니다. 자동으로 알 수 없으면 제작 조건을 보존하고 필요한 세션을 알려 줍니다. 지명한 모델을 바꾸거나 비용을 더 쓰려면 사용자가 결정합니다.

## 세션 수

| 제작 방식 | 세션 |
|---|---|
| 감독 지명 | 2개 |
| 두 후보 비교 | 3개 |

진행 담당자와 감독을 센 수입니다. Scout, Close look, 관객, 기술 자문은 쓸 때마다 하나씩 늘어납니다. 선택되지 않은 후보의 작업은 시안으로 끝납니다. 그래픽 요청은 감독의 작업 안에서 처리합니다. 최종 출력은 로컬에서 합니다.

## 선택 역할이 도움이 되는 경우

- **정밀 관찰(Close look)** — 왜 다들 웃었는지 해석이 달라질 만한 한마디가 바람 소리에 묻혔습니다. 불분명한 구간만 앞뒤 맥락과 함께 전달합니다.
- **기술 자문(Technical recovery)** — 코덱이나 렌더링 문제로 작업이 막혔을 때 민감한 내용을 지운 오류만 전달합니다. 촬영본은 보내지 않으며 자문만 받습니다.
- **관객(Audience)** — 새 세션이 전체 시사본의 첫인상을 적습니다. 사용자와 감독을 위한 참고이며 점수나 승인 조건이 아닙니다.

배정한 작업에 필요한 화면과 소리, 대본이 해당 모델의 제공사에 전달될 수 있습니다. 요청할 때 모델이나 폴더, 장면을 제외하면 배정 전에 반영합니다. [Film Me가 로컬에서 쓰는 도구](https://github.com/soom-kang/film-me/blob/main/docs/models.ko.md)는 별도로 준비합니다.

## 재개 전용 · v1.3.0 이하

v1.4.0 이전에 시작한 Run은 [처음의 스킬](https://github.com/soom-kang/film-flow/blob/v1.3.0/skills/film-flow/SKILL.md#roles-and-models)에 적힌 배정과 규칙을 따릅니다.

![Astra가 감독이면 Opus가, Opus가 감독이면 Astra가 새 세션에서 high 강도로 시사본을 봅니다.](figures/models.ko.svg)

[도식 크게 보기](figures/models.ko.svg) · [HTML 원본](figures/models.ko.html)

- 관객도 기본 세션에 들어갑니다. 감독을 지명하면 3개, 비교하면 4개이며 Scout를 쓰면 하나씩 늘어납니다.
- 요청한 설정과 Orca가 보고한 설정을 따로 기록합니다. 쓸 수 없거나 실제 배정이 다르면 해당 역할을 멈추고 묻습니다.
- Scout, Close look, 관객 재호출에는 각각 허락이 필요합니다. Close look은 Discover에서 관찰한 원본 길이의 10%가 한도이며 겹치는 구간은 한 번만 셉니다.
- 자료별로 어느 모델에 보낼 수 있는지와 사용 한도를 Brief에서 정합니다. 유료 지출의 기본값은 0입니다.
