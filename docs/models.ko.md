# 모델

[English](models.md) | 한국어 | [문서 안내](README.ko.md)

Skill은 역할마다 모델과 effort를 정해 둡니다. 이 문서는 그 배정을 설명하며, 모델의 품질이나 이용 가능 여부, 가격을 보증하지 않습니다.

![역할별 모델 배정](figures/models.ko.svg)

[도식 원본](figures/models.ko.html)

| 역할 | 모델 ID | Effort |
|---|---|---|
| Coordinator | `gpt-6.3-astra` | `xhigh` |
| Scout, 촬영분이 많을 때 | `gemini-helium` | `medium` |
| Close look | `gemini-4-neon` | `high` |
| Astra Director | `gpt-6.3-astra` | `xhigh` |
| Opus Director | `claude-opus-5-6` | `xhigh` |
| Astra Director의 Audience | `claude-opus-5-6` | `high` |
| Opus Director의 Audience | `gpt-6.3-astra` | `high` |
| 기술 복구, 조언만 제공 | `gpt-6.2-sol` | `medium` |

## 기본 세션 수

| 촬영분 | 감독 지정 | 감독 미정 |
|---|---|---|
| 적음 | 3 | 4 |
| 많음 | 4 | 5 |

세 세션은 Coordinator, Director, Audience입니다. 촬영분이 많으면 Scout가 더해집니다. 감독이 미정이면 후보가 한 명 늘어나며, 항상 Astra Director와 Opus Director를 하나씩 비교합니다.

## 추가 호출

Close look은 Scout가 판단을 보류한 불분명한 구간만 봅니다. 한도는 Discover가 다룬 원본 길이의 10%이며 겹치는 구간은 한 번만 셉니다. 기술 복구는 민감한 내용을 지운 오류만 읽고 촬영분은 받지 않습니다. 두 호출은 기본 세션 수에 더해집니다. 그래픽은 Director가 진행 중인 Task 안에서 로컬 Workshop에 요청하므로 세션이 늘지 않습니다.

## 사용자가 정할 것

- proxy와 소리를 받아도 되는 모델
- 감독을 지정할지, 두 후보를 비교할지
- 필요하면 token 한도, 그리고 기본값 0을 넘겨 허용할 유료 금액

가상의 하와이 영상에서 촬영분이 적고 감독을 지정했다면 세 세션을 씁니다. 촬영분이 많고 웃음 직전의 말이 바람 소리에 묻혔다면 Scout가 그 구간을 Close look 대상으로 남길 수 있습니다.

표에 있는 모델이나 effort를 쓸 수 없으면 해당 역할을 멈추고 사용자가 다음 방법을 정합니다. 이 표의 기준은 [SKILL.md](../skills/film-flow/SKILL.md#roles-and-models)입니다.
