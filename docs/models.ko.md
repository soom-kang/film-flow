# 역할별 모델과 effort

**로컬 1.7.0 · 신규 작품 전용** 두 저장소의 대응 소스와 workflow v8, 엔진 7, 팔레트 4를 쓴다. 생성 전 Film Me 루트의 실제 Orca Codex 주 채팅에서 `.venv/bin/python -m workshop session --inherit`로 supported=true, 같은 작업공간과 진입 지침 일치를 확인한다. 호스트 정책 안에서 실제 모델과 추론 강도를 상속한다. 기존 Run은 최초 owner와 버전을 유지한다. 1.7 조사 절차와 1.7 전달 보호 규칙을 적용한다.

[English](models.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.7.0

두 감독이 같은 사건을 따로 편집합니다. 사용자가 기준으로 고른 시안의 감독이 같은 세션에서 본편을 마칩니다.

<a id="모델-배정"></a>

## 역할별 기본 설정

| 역할 | `agent` | `model` | `effort` | 목적 |
|---|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` | Run 시작, `brief.md` 작성, 배정, 채택, Master 출력 |
| Scout | `antigravity` | `gemini-helium` | `medium` | 대량이거나 분량이 불확실한 촬영분 탐색 |
| Close look | `antigravity` | `gemini-4-neon` | `high` | Scout가 보류한 구간 확인 |
| Astra Director | `codex` | `gpt-6.3-astra` | `xhigh` | 시안 연출, 선택되면 본편 담당 |
| Opus Director | `claude` | `claude-opus-5-6` | `xhigh` | 시안 연출, 선택되면 본편 담당 |
| Astra 감독의 Audience | `claude` | `claude-opus-5-6` | `high` | 첫 전체 시사본 한 번 검토 |
| Opus 감독의 Audience | `codex` | `gpt-6.3-astra` | `high` | 첫 전체 시사본 한 번 검토 |
| Technical recovery | `codex` | `gpt-6.2-sol` | `medium` | 코덱·렌더 오류 기술 자문만 제공 |

Coordinator와 Astra Director는 항상 서로 다른 세션에서 실행합니다. 이 표에 없는 모델은 기본으로 참여하지 않습니다.

<a id="세션-수"></a>
<a id="선택-역할이-도움이-되는-경우"></a>

## 선택 조건

- Scout는 촬영분이 많거나 범위가 불분명할 때, Close look은 놓칠 수 있는 반응이 이야기의 뜻을 바꿀 때 배정합니다.
- Astra와 Opus에 같은 원본 판과 관찰 자료를 제공합니다. 연출 방향을 특정 모델에 고정하지 않습니다. 한 명만 가능하면 로컬 준비를 계속하고 시안 비교와 승인 1을 보류합니다.
- 선택 사항인 Audience는 제작에 참여하지 않은 새 세션으로 첫 `full_ready:true` 전편에 한 번만 의견을 냅니다. 사용자에게 피드백을 받는 동안 진행할 수 있습니다.
- Technical recovery는 코덱이나 렌더 오류가 생긴 경우에만 기술 조언을 제공합니다.

<a id="제작진이-보고-들을-수-있는-범위"></a>

## 요청 값과 실제 확인 값

새 작품을 열기 전에 Orca의 실제 Coordinator가 표와 일치하는지 확인합니다. 담당자 설정을 알 수 없으면 요청을 보존하고 시작을 보류합니다. 작업자에게 요청한 값과 Orca가 보고한 값을 따로 기록합니다. 보고값이 다르면 해당 역할을 멈추고, 확인하지 못한 값은 `unknown`으로 남깁니다.

## 모델별 사용량 읽기

`task --run ID --metrics --compact`에서 작업자별로 보고된 입력·출력 토큰과 캐시 읽기·쓰기를 확인합니다. 같은 모델이 여러 역할을 맡을 수 있으므로 배정별 내역이 필요하면 `--compact`를 뺍니다. `all`에는 Coordinator의 토큰이 포함되지 않습니다. `owner_source`는 Coordinator가 처음 조사한 원본의 로컬 처리량입니다.

전달한 화면 수와 Workshop이 발급한 화면 수는 다를 수 있습니다. `unknown`을 0으로 채우거나 캐시를 중복 합산하지 않습니다. 이 수치만으로 주간 한도 소진율을 계산할 수 없습니다. [제작 시간과 사용량](workflow.ko.md)을 함께 보세요.

<a id="모델을-쓸-수-없을-때"></a>
<a id="재개-전용--v130-이하"></a>

다른 모델로 임의 교체하지 않습니다. [이전 작품](recovery.ko.md)은 처음 배정한 세션과 계약을 유지합니다.

## 함께 읽기

[영상과 소리의 관찰 범위](observation.ko.md) · [세션과 작업 인계](orchestration.ko.md) · [세션별로 열 수 있는 자료](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/models.ko.md)

[Skill의 모델 정책 · English](../skills/film-flow/SKILL.md#roles-and-models)

## 계약 1.6

주 채팅에서 확인된 Codex 모델과 추론 강도를 Coordinator에 유지한다. 두 감독과 청취자의 설정은 독립적이다. [연동 조건](../skills/film-flow/SKILL.md)
