# Film Flow 설치와 첫 작품 준비

[English](setup.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.5.7

새 작품에는 Film Flow와 Film Me `1.5.7`, workflow `v8`, 계약 `1.5`, 엔진 `7`을 함께 씁니다. 기존 작품의 설치본과 작업공간, 캐시, 출력은 보존하세요.

[다운로드 또는 빌드](#다운로드-또는-빌드) · [설치 범위와 디렉터리 구조](#설치-범위와-디렉터리-구조) · [시작하기 전에 확인할 조건](#시작하기-전에-확인할-조건) · [첫 요청과 다음 단계](#첫-요청과-다음-단계)

<a id="다운로드-또는-직접-패키징"></a>
<a id="소스에서-직접-만들기"></a>

## 다운로드 또는 빌드

Film Flow는 연출 규칙을 제공하고 영상 프로젝트는 Workshop 도구를 제공합니다. 새 작품에는 `mode` 선택이 없습니다.

| 버전 | 범위 | Film Me | 계약 | engine | 다운로드 |
|---|---|---|---|---|---|
| [`v1.5.7`](https://github.com/soom-kang/film-flow/releases/tag/v1.5.7) | 새 작품 (`v8`) | `v1.5.7` | `1.5` | `7` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.5.7/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.5.7/film-flow.skill) |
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

- 현재 Orca 세션과 진입 지침, 프로젝트 지침이 모두 `codex` · `gpt-6.3-astra` · `xhigh` Coordinator를 가리켜야 합니다. 모델이나 effort가 비어 있으면 Coordinator가 같은 호스트의 Film Me 루트에서 `.venv/bin/python -m workshop session`으로 확인합니다.
- Workshop 안내와 실제 계약이 v8을 지원해야 합니다. 두 감독, 지정한 촬영분, 필수 효과와 권한을 확인합니다. 같은 작품에 대기·실행 중 또는 `unknown` 요청이 있으면 새 Run을 만들지 않습니다.
- 편집 전에 [허용된 원음 청취](observation.ko.md#story-scope)와 실제 오디오 응답 확인이 가능해야 합니다. 권한이 없거나 호스트에서 응답을 확인할 수 없으면 편집을 보류합니다.
- 세션 사이의 강제 격리는 보장되지 않습니다. 격리가 필요하거나 위 조건이 맞지 않으면 요청을 보존하고 중단합니다. 구버전으로 전환하지 않습니다.

## 호환성과 복구

기존 작품은 원래 설치본과 작업공간에서만 재개하세요. 두 저장소의 커밋을 기록하고 계약을 읽은 결과와 실제 재개 결과를 구분합니다. Skill, 프로젝트와 Orca 진입 지침이 다르면 새 작품을 시작하기 전에 버전을 맞추세요. 실촬영분의 추적 품질과 제작 성능은 별도로 확인해야 합니다.

<a id="이전-run"></a>

## 첫 요청과 다음 단계

사용할 촬영분이 지정됐다면 `/film-flow` 또는 `$film-flow`만으로 [새 작품의 기본 연출](directing.ko.md#opening)을 적용합니다. 불명확한 경우에는 대상 폴더만 묻습니다. 새 Film Me 작품은 설치한 로컬 추천 효과음을 기본으로 씁니다. “현장음만”처럼 이번 작품에서 달라질 점만 덧붙이세요. 질문이나 예시로는 시작하지 않습니다. Coordinator는 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있음을 한 번 알리고, 첫 관찰·배정 전에 제한을 적용합니다. 새 요청에만 `start --workflow v8 --run ID PATH...`를 사용합니다.

## 함께 읽기

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/getting-started.ko.md) · [Film Me와의 연계](film-me.ko.md) · [작업 재개와 재제작](recovery.ko.md)

기존 작품용 · [Film Flow v1.5.6 다운로드](https://github.com/soom-kang/film-flow/releases/tag/v1.5.6) · [Film Me v1.5.6 소스](https://github.com/soom-kang/film-me/releases/tag/v1.5.6)
