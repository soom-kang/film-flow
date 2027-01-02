# Film Flow 설치와 첫 작품 준비

**v1.10.0 · 신규 작품 전용** 두 저장소의 대응 소스와 workflow v8, 엔진 7, 팔레트 4를 쓴다. 생성 전 Film Me 루트의 실제 Orca Codex 주 채팅에서 `.venv/bin/python -m workshop session --inherit`로 supported=true, 같은 작업공간과 진입 지침 일치를 확인한다. 호스트 정책 안에서 실제 모델과 추론 강도를 상속한다. 기존 Run은 최초 owner와 버전을 유지한다. 1.10 원본 정책과 단계별 가림 규칙을 적용한다.

[English](setup.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.10.0

Film Me의 `.agents/skills/film-flow`는 인접한 `../film-flow/skills/film-flow` 소스를 가리킨다. 두 저장소를 같은 상위 폴더에 두고 프로젝트 Skill의 버전이 1.10.0인지 확인한다. 전역 1.5.7을 대신 사용하지 않는다.

[다운로드 또는 빌드](#다운로드-또는-빌드) · [설치 범위와 디렉터리 구조](#설치-범위와-디렉터리-구조) · [시작하기 전에 확인할 조건](#시작하기-전에-확인할-조건) · [첫 요청과 다음 단계](#첫-요청과-다음-단계)

<a id="다운로드-또는-직접-패키징"></a>
<a id="소스에서-직접-만들기"></a>

## 다운로드 또는 빌드

Film Flow는 연출 규칙을 제공하고 영상 프로젝트는 Workshop 도구를 제공합니다. 새 작품에는 `mode` 선택이 없습니다.

| 버전 | 범위 | Film Me | 계약 | engine | 다운로드 |
|---|---|---|---|---|---|
| `1.10.0` | 새 작품 (`v8`) | `1.10.0` | `1.10` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.10.0/film-flow.zip) · [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.10.0/film-flow.skill) |
| [`v1.9.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.9.0) | 재개 전용 (`v8`) | `v1.9.0` | `1.9` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.9.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.9.0/film-flow.skill) |
| [`v1.8.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.8.0) | 재개 전용 (`v8`) | `v1.8.0` | `1.8` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.8.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.8.0/film-flow.skill) |
| [`v1.7.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.7.0) | 재개 전용 (`v8`) | `v1.7.0` | `1.7` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.7.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.7.0/film-flow.skill) |
| [`v1.6.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.6.0) | 재개 전용 (`v8`) | `v1.6.0` | `1.6` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.6.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.6.0/film-flow.skill) |
| [`v1.5.7`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.7) | 재개 전용 (`v8`) | `v1.5.7` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.7/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.7/film-flow.skill) |
| [`v1.5.6`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.6) | 재개 전용 (`v8`) | `v1.5.6` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.6/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.6/film-flow.skill) |
| [`v1.5.5`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.5) | 재개 전용 (`v8`) | `v1.5.5` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.5/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.5/film-flow.skill) |
| [`v1.5.4`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.4) | 재개 전용 (`v8`) | `v1.5.4` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.4/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.4/film-flow.skill) |
| [`v1.5.3`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.3) | 재개 전용 (`v8`) | `v1.5.3` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.3/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.3/film-flow.skill) |
| [`v1.5.2`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.2) | 재개 전용 (`v8`) | `v1.5.2` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.2/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.2/film-flow.skill) |
| [`v1.5.1`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.1) | 재개 전용 (`v8`) | `v1.5.1` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.1/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.1/film-flow.skill) |
| [`v1.5.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.0) | 재개 전용 (`v8`) | `v1.5.0` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.0/film-flow.skill) |
| [`v1.4.1`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) | 재개 전용 (`v7`) | `v1.4.1` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.skill) |
| [`v1.4.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.0) | 재개 전용 | `v1.4.0` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.skill) |
| [`v1.3.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) | 재개 전용 | `v1.3.0` | `1.3` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) |
| [`v1.2.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) | 재개 전용 | `v1.2.0` | `1.2` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| [`v1.1.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) | 재개 전용 | `v1.1.0` | `1.1` | `4` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

이전 `v3`–`v6` Run은 원래 환경과 버전에서만 이어 가는 재개 전용입니다.

### 소스에서 빌드

커밋 후 저장소 루트에서 `python3 scripts/package.py`를 실행합니다. 커밋한 `HEAD`의 일곱 파일만 같은 내용의 `.zip`과 `.skill`로 묶습니다. 작업 중인 변경은 포함되지 않습니다. 소스, 패키지, 실제 로드한 설치본에서 아래 일곱 파일을 모두 대조합니다.

<a id="압축-풀기"></a>
<a id="첫-작품을-만들기-전에"></a>

## 설치 범위와 디렉터리 구조

Film Me의 기존 프로젝트 링크 위에 압축을 풀지 마세요. 아래 절차는 별도 설치 경로용입니다.

이전 Run이 쓰는 사본을 보존하려면 기존 `film-flow` 폴더가 없는 대상 경로를 선택하세요. Codex 프로젝트 설치에서는 예시 경로를 바꾸어 실행합니다.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

압축을 풀면 다음 구조가 만들어집니다.

```text
film-flow/
  LICENSE
  SKILL.md
  agents/openai.yaml
  references/
    capabilities.md
    directing.md
    handoff.md
    stages.md
```

전역 설치 시 기존 `~/.agents/skills/film-flow/`를 스킬 경로 밖에 보관한 뒤 같은 압축 파일을 `~/.agents/skills/`에 풉니다. Orca가 실제로 불러온 버전을 확인하고 Codex와 Claude의 Film Flow 진입 지침에서 새 작품을 v8로 맞추세요. 다른 Skill은 그대로 둡니다.

<a id="작품-시작하기"></a>
<a id="film-me의-격리-조건"></a>
<a id="신뢰하는-기기의-personal"></a>

## 시작하기 전에 확인할 조건

- 실제 주 채팅의 모델과 추론 강도를 상속합니다. 진입 정책이 `gpt-6.3-astra xhigh`를 요구하면 이 조건을 유지합니다.
- Workshop 안내와 실제 계약이 v8을 지원해야 합니다. 두 감독, 지정한 촬영분, 필수 효과와 권한을 확인합니다. 같은 작품에 대기·실행 중 또는 `unknown` 요청이 있으면 새 Run을 만들지 않습니다.
- verified에는 실제 오디오 수신 증명이 필요하다. local 선택 청취에서는 공용 표본을 살핀다. 모호한 대화는 해석 없이 동기 원본을 유지하거나 실제 청취를 요청한다. full 요청은 전량 청취를 유지한다.
- 세션 사이의 강제 격리는 보장되지 않습니다. 격리가 필요하거나 위 조건이 맞지 않으면 요청을 보존하고 중단합니다. 구버전으로 전환하지 않습니다.

## 호환성과 복구

기존 작품은 원래 설치본과 작업공간에서만 재개하세요. 두 저장소의 커밋을 기록하고 계약을 읽은 결과와 실제 재개 결과를 구분합니다. Skill, 프로젝트와 Orca 진입 지침이 다르면 새 작품을 시작하기 전에 버전을 맞추세요. 실촬영분의 추적 품질과 제작 성능은 별도로 확인해야 합니다.

<a id="이전-run"></a>

## 첫 요청과 다음 단계

사용할 촬영분이 지정됐다면 `/film-flow` 또는 `$film-flow`만으로 [새 작품의 기본 연출](directing.ko.md#opening)을 적용합니다. 불명확한 경우에는 대상 폴더만 묻습니다. 새 Film Me 작품은 설치한 로컬 추천 효과음을 기본으로 씁니다. “현장음만”처럼 이번 작품에서 달라질 점만 덧붙이세요. 질문이나 예시로는 시작하지 않습니다. Coordinator는 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있음을 한 번 알리고, 첫 관찰·배정 전에 제한을 적용합니다. 새 요청에만 `start --workflow v8 --run ID PATH...`를 사용합니다.

## 함께 읽기

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/getting-started.ko.md) · [Film Me와의 연계](film-me.ko.md) · [작업 재개와 재제작](recovery.ko.md)

기존 작품용 · [Film Flow v1.5.6 다운로드](https://github.com/soom-kang/film-flow/releases/tag/v1.5.6) · [Film Me v1.5.6 소스](https://github.com/soom-kang/film-me/releases/tag/v1.5.6)

## 계약 1.10

Orca 신원과 청취 경로를 따로 확인한다. 로컬 검토에는 오디오 수신 증명이 필요 없으며 verified 전송은 현재 미지원이다. 새 작품에는 대응하는 1.10.0 소스를 쓴다. [연동 조건](../skills/film-flow/SKILL.md)
