# Film Flow 설치와 프로젝트 준비

[English](setup.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

Film Flow는 Orca에서 연출을 맡습니다. Workshop은 영상 프로젝트에 따로 준비합니다. 설치하는 동안에도 제작 조건을 논의할 수 있습니다. 시작 조건을 모두 갖출 때까지 영상은 열지 않습니다.

아래 도식은 Protected 기준입니다.

![Film Me와 버전을 맞추고 진행 담당자와 세션 복귀 조건, 역할별 격리를 확인한 뒤 제작 조건을 합의합니다.](figures/setup.ko.svg)

[도식 크게 보기](figures/setup.ko.svg) · [HTML 원본](figures/setup.ko.html)

## 다운로드 또는 직접 패키징

| 버전 | 함께 쓰는 Film Me | 받는 방법 |
|---|---|---|
| v1.3.0 | v1.3.0, 계약 1.3, 엔진 5 | [v1.3.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.3.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.3.0/film-flow.skill) |
| v1.2.0 | v1.2.0, 계약 1.2, 엔진 5 | [v1.2.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| v1.1.0 | v1.1.0, 계약 1.1, 엔진 4 | [v1.1.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) 또는 내용이 같은 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

이전 전역 설치본에서는 Personal을 쓸 수 없습니다. 압축 파일을 받았다면 [압축 풀기](#압축-풀기)로 넘어가세요.

### 소스에서 직접 만들기

Git과 Python 3가 필요합니다. 저장소 루트에서 `python3 scripts/package.py`를 실행합니다. 커밋한 `HEAD`를 기준으로 묶으므로 아직 커밋하지 않은 변경은 빠집니다. 버전은 해당 커밋의 `skills/film-flow/SKILL.md`를 따릅니다. 이전 버전이 필요하면 해당 릴리스 태그를 선택합니다.

명령을 실행하면 `dist/` 아래에 만든 ZIP과 내용이 같은 `.skill` 파일의 경로가 나옵니다. 각 압축 파일에는 `LICENSE`, `SKILL.md`, `agents/openai.yaml`과 `references/` 아래의 기능, 연출, 인수인계, 제작 단계 문서 네 개가 들어 있습니다.

## 압축 풀기

기존 `film-flow` 폴더가 없는 위치를 고릅니다. 이전 Run에서 쓰는 설치본은 그대로 둡니다. 아래는 Codex 프로젝트에 설치하는 예입니다. 두 경로를 실제 경로로 바꿔 주세요.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

Codex 전역에 설치하려면 같은 폴더를 `~/.agents/skills/` 아래에 풉니다. 최종 경로는 `~/.agents/skills/film-flow/SKILL.md`입니다. Claude Code 프로젝트라면 두 명령 모두 `.claude/skills`로 바꿉니다. 전역 또는 개인 설치본이 먼저 선택될 수 있으므로 Orca가 실제로 불러온 스킬의 버전을 확인합니다. 다르면 시작을 보류합니다.

## Run을 시작하기 전에

1. **영상 프로젝트를 준비합니다.** [Workshop 안내](film-me.ko.md#workshop이-갖춰야-할-기능)에 필요한 작업과 필수 효과, 납품 형식이 있는지 살펴봅니다. 촬영본은 영상 프로젝트에만 둡니다. Film Me의 Apple silicon 환경, Python 3.12, 오프라인 uv 의존성, FFmpeg, Swift, 선택 사항인 로컬 음성 인식은 [Mac 설치 안내](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md)에서 설명합니다.
2. **진행 담당자를 확인합니다.** 로컬 Orca에 `orca-cli`와 `orchestration` 스킬을 준비합니다. 새 v7 Run은 Codex `gpt-6.3-astra`의 `xhigh` 세션임이 확인된 진행 담당자만 시작할 수 있습니다. 현재 적용되는 전역 지침도 일치해야 합니다. 담당자가 여전히 `gpt-6.2-astra`로 적혀 있으면 멈춥니다. [이번 제작에 쓰는 모델](models.ko.md)도 사용할 수 있는지 확인합니다. 현재 Orca 세션과 프로젝트부터 확인합니다. 모델이나 추론 강도가 비어 있을 때만 해당 Film Me 세션에서 인자 없이 `.venv/bin/python -m workshop session`을 실행합니다. 현재 스레드와 진행 중인 턴이 그 채팅과 일치해야 합니다. 근거가 없거나 충돌하면 멈춥니다. Protected 세션에 홈 폴더를 열어 주지 않습니다. [작업자는 따로 확인합니다](../skills/film-flow/references/capabilities.md#verify-sessions).
3. **작업 범위를 합의합니다.** 모델과 자료, 폴더별 권한, 납품물과 필수 효과, 비용 한도를 정합니다. Film Me에서는 Run을 만들기 전에 모드를 정합니다. 강제 격리가 필요하면 Protected만 사용합니다. 다른 프로젝트의 폴더 제한과 익명 역할 격리 조건은 유지합니다.
4. **스킬을 직접 호출합니다.** Codex에서는 `$film-flow`, Claude Code에서는 `/film-flow`를 씁니다. 어느 쪽에서 불러도 새 Run은 지정된 Codex 진행 담당자가 시작합니다. [첫 요청 예시](../README.ko.md#첫-요청은-이렇게-해보세요)를 참고하세요.

## Film Me의 격리 조건

**기본값은 Protected입니다.** 아래 격리 조건은 Protected 제작 내내 유지합니다.

**Run을 만들기 전에** 사용자와 운영자가 [실제 적용된 설정](../skills/film-flow/references/capabilities.md#evidence-for-the-boundary)을 함께 확인합니다. 진행 담당자와 Scout를 포함해 이번 영화에 참여할 역할을 모두 살핍니다.

| 살펴볼 근거 | 충족해야 할 조건 |
|---|---|
| 사용자의 허락 범위와 프로젝트의 도구 목록 | 역할과 모델, 목적, 원본 구간, 화면과 소리별로 허락을 받았습니다. 필요한 엔진이 설치돼 있고 사용 권한이 있습니다. |
| 역할별로 연결된 폴더와 파일 접근 권한 | 원본, `input/`, `cache/`, `private/`, 다른 역할의 파일, 호스트의 홈 폴더나 개인 스킬에 접근할 경로가 없습니다. |
| 호스트나 가상 머신의 네트워크 정책 | 승인한 모델 연결만 지정한 목적지에 닿습니다. 세션이 쓰는 도구와 Workshop, 렌더러는 그 목적지를 포함해 외부와 통신할 수 없습니다. |
| 설치된 Orca 안내와 현재 세션 설정 | 격리를 유지한 채 지정한 모델과 추론 강도로 세션을 시작하고 같은 감독 세션으로 돌아올 수 있습니다. |

설치된 Orca 안내에서는 작업자가 자기 패킷만 열게 하는 방법이 아직 확인되지 않았습니다. **한 조건이라도 불분명하면 Brief에서 멈춥니다.** 동의나 지시문, `--worktree current`만으로는 격리를 보장할 수 없습니다. 점검 스크립트나 시험 Run으로 알아보지 않으며 별도로 세션을 띄워 대신하지도 않습니다.

**Orca가 Run ID를 발급하면** 첫 Workshop 작업 전에 사용자가 직접 [`private/boundary.json`](https://github.com/soom-kang/film-me/blob/main/docs/workspace.ko.md)에 설정별 ID와 확인 시각을 적습니다. 경로와 개인 정보는 제외합니다. 진행 담당자에게는 진행 가능 여부만 알려 줍니다. 역할이나 세션이 바뀔 때와 후속 요청 직전에 설정을 다시 확인합니다.

## 신뢰하는 기기의 Personal

본인 촬영분에만 사용하세요. 공유 계정으로 원본, 비공개 기록, 다른 역할의 작업물에 접근할 수 있습니다. Workshop은 파일과 통신 격리, 후보 간 비공개, 관객의 독립 시청을 보장할 수 없습니다. 모델에 전달된 사본도 회수하기 어렵습니다. 모델은 허용된 사본과 승인한 모델 연결만 사용하며 원본은 열지 않습니다. 비용, 외부 공유, 게시에는 별도 허락이 필요합니다.

1. 새 Run을 만들기 전에 Personal을 직접 선택하고 위험과 로컬 처리 범위, 모델, 목적에 동의합니다. 실제 Orca 진행 담당자 세션과 `mode: personal`을 기록합니다. 이 모드에서는 격리 확인 파일을 만들지 않습니다.
2. 아래 `workshop`은 `film-me`에서 실행하는 `.venv/bin/python -m workshop`입니다. ID는 실제 Run ID로 바꿉니다. 사용자 터미널에서 직접 `workshop personal start --run ID`를 실행한 뒤 `workshop ingest --run ID --version v1 input/day1`처럼 허용한 경로를 지정합니다. 진행 담당자는 로컬에서 `workshop guard scan --run ID --no-speech`를 요청할 수 있습니다. 아직 아무것도 전송하지 않습니다.
3. 진행 담당자가 Run 폴더에 `personal.json`을 준비합니다. 사용자가 직접 `workshop personal approve --run ID`를 실행해 원본 버전, 화면과 소리의 구간, 역할, 모델, 목적, 사본 종류, 출력 범위를 확인합니다. 소리는 생략하면 무음입니다. 가림 처리에서 얼굴이나 문서를 놓칠 수 있습니다. 직접 지정한 보류와 음소거, 추적이 불확실한 화면의 보류는 유지합니다. 목록 승인을 전체 시청으로 기록하지 않습니다.
4. 진행 담당자가 [실제 세션을 연결하고 번호로 전달](../skills/film-flow/references/handoff.md#personal-handoff)합니다. 범위를 넓히려면 새로 승인합니다. 재개 전에는 `workshop guard status --run ID`를 확인합니다. 철회할 때는 여기에 표시된 실제 승인 번호로 `workshop guard revoke --run ID --id A0001 --reason withdrawn`처럼 실행합니다. 해당 허락에 의존한 결과물도 차단됩니다. 작품 취소는 `workshop personal stop --run ID`로 합니다. 취소하거나 승인 3을 마치면 제작과 전달이 끝납니다. 상태 조회와 철회는 계속 가능합니다.

## 두 모드 공통

**Discover에서** 담당자가 실제 작업에 허락받은 첫 사본을 보고 듣습니다. Orca를 통한 재생 가능 여부는 아직 확인되지 않았습니다. 움직임을 봤는지, 소리를 들었는지 구분해 적고 원래 무음인 자료도 표시합니다. 필요한 화면이나 소리에 접근할 수 없으면 `시청하지 못함`으로 기록하고 관련 작업을 멈춥니다.

새 TSX나 HTML을 실행하려면 별도의 오프라인 렌더링 가상 머신과 사용 권한이 있는 엔진, 글꼴, 템플릿이 필요합니다. 선택 사항인 그림은 생략할 수 있습니다. 필수 효과를 만들 수 없다면 시작하기 전에 해결합니다.

## 이전 Run

처음의 진행 담당자와 작업 공간, 모드, 버전, 승인 기록과 도구를 유지합니다. 실제 세션, 배정, 원본 버전, 허락과 철회 상태를 다시 확인합니다. 모드는 바꿀 수 없습니다. v7에서 1.0.0, 1.1.0, 1.2.0으로 시작한 Run은 기존 보호 규칙을 유지하고 `mode`를 추가하지 않습니다. 보호 계약이 없는 프로젝트에는 `mode`, `workshop_contract`, `engine`을 적지 않습니다. 기록의 버전을 고쳐도 영화를 옮길 수는 없습니다. v3~v6은 처음 쓰던 환경에서만 이어갑니다.

[시작 규칙](../skills/film-flow/SKILL.md#enter) · [중단한 작업 이어가기](../skills/film-flow/references/handoff.md#resume)
