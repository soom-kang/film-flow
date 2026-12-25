# Film Flow 설치와 프로젝트 준비

[English](setup.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

Film Flow는 Orca에서 연출을 맡습니다. Workshop은 영상 프로젝트에 따로 준비합니다. 두 버전을 맞춰 설치하고 Orca에서 영상 프로젝트를 연 다음 영화를 요청하면 됩니다. 모드를 고르거나 따로 작성할 양식은 없습니다.

## 다운로드 또는 직접 패키징

| 버전 | 함께 쓰는 Film Me | 받는 방법 |
|---|---|---|
| v1.4.1 | v1.4.1, 계약 1.4, 엔진 6 | [v1.4.1 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.1/film-flow.skill) |
| v1.4.0, 기존 Run 재개 전용 | v1.4.0, 계약 1.4, 엔진 6 | [v1.4.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.4.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.4.0/film-flow.skill) |
| v1.3.0, 기존 Run 재개 전용 | v1.3.0, 계약 1.3, 엔진 5 | [v1.3.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) |
| v1.2.0, 기존 Run 재개 전용 | v1.2.0, 계약 1.2, 엔진 5 | [v1.2.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| v1.1.0, 기존 Run 재개 전용 | v1.1.0, 계약 1.1, 엔진 4 | [v1.1.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) 또는 내용이 같은 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

압축 파일을 받았다면 [압축 풀기](#압축-풀기)로 넘어가세요.

### 소스에서 직접 만들기

Git과 Python 3가 필요합니다. 저장소 루트에서 `python3 scripts/package.py`를 실행합니다. 커밋한 `HEAD`를 기준으로 묶으므로 아직 커밋하지 않은 변경은 빠집니다. 버전은 해당 커밋의 `skills/film-flow/SKILL.md`를 따릅니다. 이전 버전이 필요하면 해당 릴리스 태그를 선택합니다.

명령을 실행하면 `dist/` 아래에 만든 ZIP과 내용이 같은 `.skill` 파일의 경로가 나옵니다. 각 압축 파일에는 `LICENSE`, `SKILL.md`, `agents/openai.yaml`과 `references/` 아래의 기능, 연출, 인수인계, 제작 단계 문서 네 개가 들어 있습니다.

## 압축 풀기

기존 `film-flow` 폴더가 없는 위치를 고릅니다. 이전 Run에서 쓰는 설치본은 그대로 둡니다. 아래는 Codex 프로젝트에 설치하는 예입니다. 두 경로를 실제 경로로 바꿔 주세요.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

Codex 전역에 설치하려면 같은 폴더를 `~/.agents/skills/` 아래에 풉니다. 최종 경로는 `~/.agents/skills/film-flow/SKILL.md`입니다. Claude Code 프로젝트라면 두 명령 모두 `.claude/skills`로 바꿉니다. 전역 또는 개인 설치본이 먼저 선택될 수 있으므로 Orca가 실제로 불러온 스킬의 버전을 확인합니다.

## 첫 작품을 만들기 전에

1. **영상 프로젝트를 준비합니다.** Film Me는 [Mac 설치 안내](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md)를 따릅니다. Apple silicon 환경, Python 3.12, 오프라인 uv 의존성, FFmpeg, Swift, 선택 사항인 로컬 음성 인식을 설명합니다. 촬영본은 이 스킬 저장소가 아니라 영상 프로젝트에 둡니다. 다른 프로젝트에는 자체 [Workshop 안내](film-me.ko.md#workshop이-갖춰야-할-기능)가 필요합니다.
2. **알맞은 세션을 엽니다.** 로컬 Orca에 `orca-cli`와 `orchestration` 스킬을 준비합니다. 새 작품은 Codex `gpt-6.3-astra`의 `xhigh` 세션이 진행 담당자로 시작합니다. 현재 적용되는 전역 지침에도 같은 담당자가 적혀 있어야 합니다. 아직 `gpt-6.2-astra`로 적혀 있다면 먼저 직접 고쳐 주세요. Orca에서 세션을 식별할 수 없으면 진행 담당자가 제작 조건(Brief)을 보존하고 어떤 세션을 열어야 하는지 알려 줍니다.
3. **모델을 쓸 수 있는지 살펴봅니다.** [역할별 모델](models.ko.md)을 참고하세요. 감독은 최소 한 명이 필요합니다. Scout, Close look, Audience는 사용할 수 없으면 생략합니다.
4. **그래픽은 필요할 때만 준비합니다.** 새 TSX나 HTML 그림을 만들려면 별도의 오프라인 렌더링 가상 머신과 사용 권한이 있는 엔진, 글꼴, 템플릿이 필요합니다. 없으면 Workshop의 기본 자막과 타이틀로 만듭니다.

## 작품 시작하기

촬영분과 만들고 싶은 영화를 말합니다.

```text
$film-flow 지정한 여행 폴더로 첫 편을 만들어 줘.
내 얼굴만 가리고 현장음을 살려 줘.
```

제외할 폴더, 쓰지 않을 모델, 기기 밖으로 보내면 안 되는 장면이 있으면 같은 메시지에 적습니다. 진행 담당자는 장면과 소리가 모델 제공사에 전달될 수 있음을 한 번 알리고 답변을 기다리지 않고 작업을 시작합니다. 다음 연락은 시안이 준비됐을 때, 또는 촬영분이나 사용자의 결정이 꼭 필요할 때 옵니다.

진행 담당자는 영상 프로젝트에서 아래 명령을 실행합니다. 사용자가 직접 입력할 필요는 없습니다.

```bash
python -m workshop start --run RUN_ID PATH...
python -m workshop start --run NEW_RUN_ID --restart OLD_RUN_ID PATH...
python -m workshop task --run RUN_ID --file TASK_FILE
```

첫 번째는 새 작품을 엽니다. 두 번째는 완료하거나 취소한 작품을 같은 촬영분으로 다시 만듭니다. 세 번째는 누가 어떤 작업을 맡았는지 기록합니다. 파일 형식과 편집 명령은 Workshop README에서 설명합니다.

| 이런 경우 | 진행 담당자가 하는 일 |
|---|---|
| 경로가 모호하거나 읽을 수 없음 | 그 경로만 묻습니다 |
| 손상됐거나 지원하지 않는 파일이 있음 | 제외하고 몇 개인지 알려 줍니다 |
| 비교할 감독 중 한 명만 가능함 | 로컬 준비를 마친 뒤 그 감독만으로 진행할지 묻습니다 |
| 지명한 감독을 쓸 수 없음 | 로컬 준비까지 마치고 제약을 설명합니다 |
| 이미 사용한 파일이 바뀜 | 영향을 받은 시안이나 시사본부터 다시 보여 줍니다 |

새 작품에서는 세션 사이의 격리를 강제하지 않습니다. 얼굴 가림은 완성된 영상에 적용되며, 작업 중인 모델에게까지 가려지는 것은 아닙니다.

## 이전 Run

이 절은 계약 1.0~1.3으로 이미 시작한 작품에만 적용됩니다. 처음의 진행 담당자 세션에서 “이어서 해 줘”라고 요청하세요. 진행 담당자와 작업 공간, 계약, 모드, 버전, 승인 기록과 도구를 그대로 유지합니다. 모드는 바꿀 수 없으며 1.0.0, 1.1.0, 1.2.0으로 시작한 Run에는 `mode`가 없습니다. 기록의 버전을 고쳐도 작품을 옮길 수는 없습니다. 새 흐름을 쓰려면 기존 작품을 마치거나 취소한 뒤 같은 촬영분으로 새로 만들어 달라고 요청합니다. v3~v6은 처음 쓰던 환경에서만 이어갑니다.

### Film Me의 격리 조건

Protected 작품과 1.0~1.2의 보호 계약 Run은 모든 역할의 강제 격리를 확인할 수 있을 때만 이어갑니다.

![기존 Protected 절차. 버전을 맞추고 진행 담당자와 세션 복귀 조건, 역할별 격리를 확인한 뒤 제작 조건을 합의합니다.](figures/setup.ko.svg)

[도식 크게 보기](figures/setup.ko.svg) · [HTML 원본](figures/setup.ko.html)

| 살펴볼 근거 | 충족해야 할 조건 |
|---|---|
| 사용자의 허락 범위와 프로젝트의 도구 목록 | 역할과 모델, 목적, 원본 구간, 화면과 소리별로 허락을 받았습니다. 필요한 엔진이 설치돼 있고 사용 권한이 있습니다. |
| 역할별로 연결된 폴더와 파일 접근 권한 | 원본, `input/`, `cache/`, `private/`, 다른 역할의 파일, 호스트의 홈 폴더나 개인 스킬에 접근할 경로가 없습니다. |
| 호스트나 가상 머신의 네트워크 정책 | 승인한 모델 연결만 지정한 목적지에 닿습니다. 세션이 쓰는 도구와 Workshop, 렌더러는 외부와 통신할 수 없습니다. |
| 설치된 Orca 안내와 현재 세션 설정 | 격리를 유지한 채 지정한 모델과 추론 강도로 세션을 시작하고 같은 감독 세션으로 돌아올 수 있습니다. |

한 조건이라도 불분명하면 멈춥니다. 역할이나 세션이 바뀔 때와 후속 요청 직전에 설정을 다시 확인하고, 사용자가 직접 [`private/boundary.json`](https://github.com/soom-kang/film-me/blob/main/docs/workspace.ko.md)을 갱신합니다. 동의나 지시문, `--worktree current`만으로는 격리를 보장할 수 없습니다. [전체 조건](../skills/film-flow/references/capabilities.md#evidence-for-the-boundary)을 참고하세요.

### 신뢰하는 기기의 Personal

1.3 Personal 작품은 지금도 승인한 사본만 전달합니다. 아래 `workshop`은 `film-me`에서 실행하는 `.venv/bin/python -m workshop`입니다. ID는 실제 Run ID로 바꿉니다.

| 하려는 일 | 직접 실행할 명령 |
|---|---|
| 승인과 전달 상태 보기 | `workshop guard status --run ID` |
| 바뀐 목록을 확인하고 승인하기 | `workshop personal approve --run ID` |
| 승인 철회하기 | `workshop guard revoke --run ID --id A0001 --reason withdrawn` |
| 작품 취소하기 | `workshop personal stop --run ID` |

승인 번호는 상태 화면에 표시된 실제 번호를 씁니다. 철회하면 그 승인에 의존한 결과물도 모두 차단되지만, 이미 모델에 전달된 사본은 회수하지 못할 수 있습니다. 취소하거나 승인 3을 마치면 제작과 전달이 끝나며 상태 조회와 철회는 계속 가능합니다. 진행 담당자는 [기존 전달 절차](../skills/film-flow/references/handoff.md#personal-handoff)를 따릅니다. 이 명령들은 새 작품에 쓰지 않습니다.

[시작 규칙](../skills/film-flow/SKILL.md#enter) · [중단한 작업 이어가기](../skills/film-flow/references/handoff.md#resume)
