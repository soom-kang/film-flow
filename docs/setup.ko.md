# Film Flow 설치와 첫 작품 준비

[English](setup.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

새 Film Flow `1.4.1` Run은 Skill `1.4.1`, 검증된 Coordinator 세션, workflow `v7`·계약 `1.4`·engine `6`을 지원하는 Workshop이 준비되고 같은 작품에 미결 요청이 없을 때 시작합니다. 하나라도 맞지 않으면 Coordinator가 `brief.md`를 보존하고 멈춥니다.

[다운로드 또는 빌드](#다운로드-또는-빌드) · [설치 범위와 디렉터리 구조](#설치-범위와-디렉터리-구조) · [시작하기 전에 확인할 조건](#시작하기-전에-확인할-조건) · [첫 요청과 다음 단계](#첫-요청과-다음-단계)

![새 v7 Run을 시작하는 확인 조건과 불일치 시 Coordinator가 brief.md를 보존하고 멈추는 분기를 보여 줍니다.](figures/setup.ko.svg)

[크게 보기](figures/setup.ko.svg) · [HTML 원본](figures/setup.ko.html)

<a id="다운로드-또는-직접-패키징"></a>
<a id="소스에서-직접-만들기"></a>

## 다운로드 또는 빌드

Film Flow는 연출 규칙을 제공하고 영상 프로젝트는 Workshop 도구를 제공합니다. 새 작품에는 `mode` 선택이 없습니다.

| 버전 | 범위 | Film Me | 계약 | engine | 다운로드 |
|---|---|---|---|---|---|
| [`v1.4.1`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) | 새 작품 (`v7`) | `v1.4.1` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.skill) |
| [`v1.4.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.4.0) | 재개 전용 | `v1.4.0` | `1.4` | `6` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.skill) |
| [`v1.3.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0) | 재개 전용 | `v1.3.0` | `1.3` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) |
| [`v1.2.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) | 재개 전용 | `v1.2.0` | `1.2` | `5` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| [`v1.1.0`](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0) | 재개 전용 | `v1.1.0` | `1.1` | `4` | [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip), [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

이전 `v3`–`v6` Run은 원래 환경과 버전에서만 이어 가는 재개 전용입니다.

### 소스에서 빌드

Git과 Python 3이 있으면 저장소 루트에서 `python3 scripts/package.py`를 실행해 커밋된 `HEAD`만 패키징할 수 있습니다. 커밋하지 않은 변경은 제외되며 `skills/film-flow/SKILL.md`에서 버전을 읽어 동일한 `.zip`과 `.skill` 아카이브의 `dist/` 경로를 출력합니다. 재개 전용 이전 버전을 빌드할 때는 해당 태그를 체크아웃하세요.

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

Codex 전역 범위는 `~/.agents/skills/` 아래에 압축을 풀어 `~/.agents/skills/film-flow/SKILL.md`에 둡니다. Claude Code 프로젝트는 두 명령 모두 `.claude/skills`를 사용합니다. 전역 사본이나 개인 사본이 프로젝트 사본보다 우선할 수 있으므로 Orca가 불러오는 버전이 `1.4.1`인지 확인하세요.

<a id="작품-시작하기"></a>
<a id="film-me의-격리-조건"></a>
<a id="신뢰하는-기기의-personal"></a>

## 시작하기 전에 확인할 조건

- Orca와 활성 전역 지침이 모두 `codex`, `gpt-6.3-astra`, `xhigh`를 가리켜야 하며 `gpt-6.2-astra`를 적은 전역 지침은 `v7` Run을 막습니다. 계약 `1.4`에서 모델이나 effort가 비어 있으면 Coordinator가 `start`와 같은 호스트의 프로젝트 루트에서 `python -m workshop session`을 직접 실행하며 사용자를 터미널로 보내지 않습니다.
- 프로젝트의 `workshop/README.md`가 workflow `v7`, 계약 `1.4`, engine `6`에 필요한 동작을 지원해야 합니다.
- 같은 작품에 대기 중이거나 실행 중이거나 상태가 `unknown`인 요청이 있으면 멈춥니다. 이전 Run이 남아 있어도 모든 요청이 끝났거나 취소됐다면 같은 촬영분으로 새 작품을 요청할 수 있습니다. 이때 새 ID로 `--restart`를 사용합니다. 기존 작품을 이어 갈 때는 원래 Run을 유지합니다. 별개 작품은 폴더를 함께 쓸 수 있습니다.
- 새 Run은 세션 간 격리를 강제할 수 없으므로 세션 격리를 요구하지 않아야 합니다.

확인이 하나라도 실패하면 Coordinator는 `brief.md`를 보존하고 부족한 조건이나 필요한 버전을 알립니다. 전역 지침과 설치된 사본은 그대로 두고 이전 계약이나 `mode`로 시작하지 않은 채 멈춥니다.

<a id="이전-run"></a>

## 첫 요청과 다음 단계

운영 준비는 채팅 밖에서 마치며, 질문이나 설계 논의만으로는 Run을 만들지 않습니다. 채팅에서 사용자가 `/film-flow` 또는 `$film-flow`로 촬영분과 작품 방향을 밝히면 새 작품이 시작합니다. Coordinator는 어느 촬영분인지 불분명한 경우처럼 진행을 막는 사항만 묻고 `mode`, 동의서, 파일 목록, 세션 번호, 얼굴 노출 허가는 요구하지 않습니다.

예를 들어 사용자가 촬영분 폴더를 지정하며 현장음과 질문 뒤 늦게 나오는 웃음을 살린 브이로그를 `/film-flow`로 요청했다고 가정합니다. 이때 `workshop/README.md`가 계약 `1.3`만 지원하면 Coordinator는 `brief.md`를 보존한 채 Film Me `v1.4.1`이 필요하다고 알리고 운영자가 준비를 마칠 때까지 기다립니다. 모든 확인을 통과하면 Coordinator가 Run을 만들고 촬영분을 연 뒤 편집용 장면과 소리가 제작 모델 제공사에 전달될 수 있음을 한 번 알립니다. 이어서 사용자 제한을 최초 관찰과 배정 전에 적용하고, 사용자가 사전 승인을 요청한 경우가 아니면 바로 진행합니다.

## 함께 읽기

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md) · [Film Me와의 연계](film-me.ko.md) · [작업 재개와 재제작](recovery.ko.md)

[Film Flow v1.4.1](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1)
