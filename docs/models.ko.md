# 역할별 모델과 effort

[English](models.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

Coordinator는 아래 표에 따라 역할별 모델과 effort를 지정합니다. 작품마다 감독 한 명이 편집을 끝까지 맡습니다. 필요하면 감독과 다른 모델이 새 세션에서 Audience로 첫 전체 시사본을 검토합니다.

![Audience는 감독과 다른 모델로 새 세션을 열고 high로 검토합니다.](figures/models.ko.svg)

[크게 보기](figures/models.ko.svg) · [HTML 원본](figures/models.ko.html)

<a id="모델-배정"></a>

## 역할별 기본 설정

| 역할 | `agent` | `model` | `effort` | 목적 |
|---|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` | Run 시작, `brief.md` 작성, 배정, 채택, Master 출력 |
| Scout | `antigravity` | `gemini-helium` | `medium` | 대량이거나 분량이 불확실한 촬영분 탐색 |
| Close look | `antigravity` | `gemini-4-neon` | `high` | Scout가 보류한 구간 확인 |
| Astra Director | `codex` | `gpt-6.3-astra` | `xhigh` | Story부터 Polish까지 연출 |
| Opus Director | `claude` | `claude-opus-5-6` | `xhigh` | Story부터 Polish까지 연출 |
| Astra 감독의 Audience | `claude` | `claude-opus-5-6` | `high` | 첫 전체 시사본 한 번 검토 |
| Opus 감독의 Audience | `codex` | `gpt-6.3-astra` | `high` | 첫 전체 시사본 한 번 검토 |
| Technical recovery | `codex` | `gpt-6.2-sol` | `medium` | 코덱·렌더 오류 기술 자문만 제공 |

Coordinator와 Astra Director는 항상 서로 다른 세션에서 실행합니다. 이 표에 없는 모델은 기본으로 참여하지 않습니다.

<a id="세션-수"></a>
<a id="선택-역할이-도움이-되는-경우"></a>

## 선택 조건

- 촬영분이 적으면 Scout를 쓰지 않습니다. 촬영분이 많거나 분량을 가늠하기 어려우면 Scout가 먼저 탐색하며, 보류된 반응이나 원인이 편집의 뜻을 바꿀 때 Close look을 추가합니다.
- 사용자가 대화에서 감독을 지정하면 해당 Director가 Pilot 한 편을 만들고 Polish까지 같은 세션을 유지합니다. 감독이 미정이면 먼저 중립 사실을 정리한 뒤 Astra Director와 Opus Director를 모두 새 세션으로 같은 사건에 배정하며, 같은 모델 둘을 세우지 않습니다.
- Audience를 배정한다면 감독과 다른 모델의 새 세션을 사용하며, Pilot에 참여했던 세션은 쓰지 않습니다. Technical recovery는 코덱이나 렌더가 막혔을 때만 참여합니다.

<a id="제작진이-보고-들을-수-있는-범위"></a>

## 요청 값과 실제 확인 값

요청한 `--agent`, `--model`, `--effort` 값은 Orca가 보고한 실제 값과 따로 기록합니다. 요청 플래그, 기본값, 모델 스스로의 응답은 보고된 실제 값으로 치지 않습니다.

새 `v7` Run을 시작하기 전에 Orca 기록과 활성 전역 지침이 Coordinator 행과 일치하는지 확인합니다(전역 지침에 `gpt-6.2-astra`가 남아 있으면 새 Run이 차단됩니다). 계약 `1.4`에서 Orca가 모델이나 effort를 비워 두면 `start`와 같은 호스트의 프로젝트 루트에서 `python -m workshop session`을 직접 실행하며, 사용자에게 터미널 실행을 요구하지 않습니다.

작업자 Dispatch의 보고값이 요청과 다르면 해당 역할을 중단합니다. 계약 `1.4`에서 값이 비어 있으면 `unknown`으로 기록하고 요청 설정을 유지합니다.

<a id="모델을-쓸-수-없을-때"></a>

## 대체 제한과 중단 기준

- Scout, Close look, Audience를 쓸 수 없으면 생략하고 진행하며, Scout가 없을 때는 사건별로 소량 경로를 따릅니다.
- 감독을 지정하지 않았는데 후보가 한 명만 남으면 로컬 준비를 마친 뒤 혼자 진행해도 되는지 대화에서 묻습니다. 사용자가 이미 지정한 감독이면 묻지 않고 이어 갑니다.
- 지정한 감독이나 두 후보 모두를 쓸 수 없으면 로컬 준비까지만 마치고 멈춥니다. Coordinator 확인이 실패하면 `brief.md`를 보존하고 필요한 세션을 알린 뒤 멈춥니다.
- 사용자 대화의 명시적 결정 없이 모델을 바꾸지 않습니다. Technical recovery를 쓸 수 없으면 이미 파악한 오류 사실을 보고합니다.

<a id="재개-전용--v130-이하"></a>

## 적용 예시

촬영분이 적고 감독을 아직 정하지 않았다고 가정합니다. `S001`에서 한 사람이 "이제 갈까?"라고 묻고 상대가 `[10000, 14000)` 구간에서 잠시 뒤 웃는 장면을 가정합니다. 촬영분이 적어 Scout와 Close look은 쓰지 않습니다. Coordinator가 중립 사실을 정리한 뒤 Astra Director와 Opus Director를 각각 새 세션으로 시작합니다. 사용자가 대화에서 Opus Director를 고르면 그 세션이 Edit와 Polish를 마치고, 다른 모델을 쓰는 Audience(`gpt-6.3-astra`)가 첫 전체 시사본을 한 번 검토합니다.

새 작품을 시작하기 전에 Coordinator 세션과 전역 지침이 `codex`, `gpt-6.3-astra`, `xhigh`와 일치하는지 확인합니다.

## 함께 읽기

[영상과 소리의 관찰 범위](observation.ko.md) · [세션과 작업 인계](orchestration.ko.md) · [세션별로 열 수 있는 자료](https://github.com/soom-kang/film-me/blob/main/docs/models.ko.md)

[Skill의 모델 정책 · English](../skills/film-flow/SKILL.md#roles-and-models)
