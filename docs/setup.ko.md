# 설치

[English](setup.md) | 한국어 | [문서 안내](README.ko.md)

Brief는 지금도 상의할 수 있습니다. 새 v7 Run은 아래 항목을 모두 갖춘 뒤에 시작합니다.

## Run을 시작하기 전에

- **Orca.** `orca-cli`와 `orchestration` Skill이 설치된 local 환경을 사용합니다.
- **Owner.** `gpt-6.3-astra`, `xhigh`로 실행한 Coordinator 세션을 사용합니다. 현재 적용되는 전역 지침도 같은 owner를 가리켜야 합니다. 지침에 아직 `gpt-6.2-astra`가 적혀 있으면 Run을 시작할 수 없으며, Film Flow가 대신 고치지 않습니다.
- **모델.** 선택한 진행 경로에 필요한 [모델](models.ko.md)만 사용할 수 있으면 됩니다. Scout와 Close look, Technical recovery는 조건부이므로 해당 경로에서 쓸 때만 그 모델이 필요합니다.
- **Workshop.** `workshop/README.md`와 [필요한 작업](film-me.ko.md#workshop이-설명해야-할-작업)을 처리할 도구를 준비합니다. 이 저장소는 Workshop을 제공하지 않습니다. [film-me](film-me.ko.md#보호-계약에서-더해지는-것)처럼 안내서에 보호 계약이 적혀 있으면 그 문서가 정한 Skill과 Workshop 버전을 모두 설치해야 합니다.
- **권한.** 미디어와 모델, 폴더, 결과물, 한도를 정합니다. 사용자가 폴더를 제한하면 블라인드 역할과 마찬가지로 미디어를 열기 전에 환경에서 접근 경계를 강제해야 합니다.
- **보호 계약이 있는 프로젝트.** 사용자가 시작하는 Coordinator 세션을 포함해 모든 역할에 접근 경계를 강제해야 합니다. `input/`과 `cache/`, `private/`가 영상 프로젝트 안에 있더라도 모델 세션은 이 폴더와 원본 경로, 그 세션에 허락하지 않은 파일을 열 수 없어야 합니다. Workshop 작업은 모델 세션 밖에서 실행하고 ID로 요청받으며, 원본 경로나 비공개 기록을 돌려주지 않아야 합니다. 원본은 사용자가 Workshop의 로컬 검토 화면에서만 봅니다. 시사할 때와 작업을 넘길 때도 똑같이 분리해야 합니다. 경계를 강제할 수 없으면 Run을 시작하지 않습니다.
- **직접 확인.** 보호 계약이 있는 프로젝트에서는 사용자와 운영자가 모든 역할의 실제 파일 접근과 통신 설정을 읽습니다. 기기 밖으로는 승인한 모델 연결만 나갈 수 있어야 합니다. 그 경계 안에서 Orca가 같은 Director 세션으로 돌아갈 수 있는지도 확인합니다. 지시문이나 사용자의 동의, `--worktree current`는 근거가 되지 않습니다. 스크립트나 시험 Run으로 알아보지도 않습니다. 설치된 Orca 안내에서 packet만 열게 하는 옵션은 확인하지 못했으므로, 이 항목 때문에 보호 계약이 있는 Run을 시작하지 못할 수 있습니다.
- **그래픽. 프로젝트가 지원할 때만.** Director가 짠 코드는 촬영분과 비공개 기록, 네트워크에 접근하지 못하는 별도의 로컬 렌더러에서 실행해야 합니다. 엔진과 글꼴, 템플릿은 사용 조건에 맞는 것이 기기에 이미 있어야 합니다. Film Flow는 이를 설치하거나 내려받지 않습니다. 선택 도구가 없으면 그 도구 없이 영상을 이어 갈 수 있습니다.

## 다운로드 또는 직접 패키징

| 버전 | 함께 쓰는 film-me | 받는 방법 |
|---|---|---|
| v1.2.0 | v1.2.0, 계약 1.2, 엔진 5 | [v1.2.0 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill) |
| v1.1.0 | v1.1.0, 계약 1.1, 엔진 4 | [릴리즈 페이지](https://github.com/soom-kang/film-flow/releases/tag/v1.1.0)의 [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.zip) 또는 내용이 같은 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.1.0/film-flow.skill) |

압축 파일을 받았다면 [압축 풀기](#압축-풀기)로 넘어가세요.

### 소스에서 직접 만들기

Git과 Python 3가 필요합니다. 스크립트는 커밋된 `HEAD`를 묶으며 커밋하지 않은 변경은 넣지 않습니다. 원하는 커밋의 저장소 루트에서 실행하세요. 패키지 버전은 그 커밋의 `skills/film-flow/SKILL.md`에 적힌 값이므로, v1.2.0을 만들려면 v1.2.0이 담긴 커밋이 필요합니다. `v1.1.0` 태그에서는 v1.1.0이 만들어집니다.

```bash
python3 scripts/package.py
```

`dist/` 아래 새 폴더에 ZIP과 내용이 같은 `.skill` 파일을 만들고 경로를 출력합니다.

## 압축 풀기

`film-flow` Skill 폴더가 없는 영상 프로젝트를 고릅니다. 예시 경로는 모두 실제 경로로 바꾸세요.

```bash
mkdir -p "/path/to/video-project/.agents/skills"
unzip "/path/to/film-flow.zip" -d "/path/to/video-project/.agents/skills"
```

이 위치는 Codex용입니다. Claude Code에서는 두 명령의 경로를 `.claude/skills`로 바꿉니다.

Codex에서는 `$film-flow`, Claude Code에서는 `/film-flow`로 호출합니다. Claude Code에서 호출하더라도 새 Run은 위에서 지정한 Codex Coordinator만 시작할 수 있습니다. 불러온 `SKILL.md`의 버전이 설치한 버전과 같은지 확인합니다. film-me v1.2.0에는 `1.2.0`이, film-me v1.1.0에는 `1.1.0`이 필요합니다. 개인 또는 전역 설치본이 먼저 선택될 수 있습니다. 다른 버전이 열리면 Run을 보류합니다.

가상의 하와이 영상이라면 촬영분을 해당 영상 프로젝트의 `input/hawaii`에 둡니다. 이 저장소에는 넣지 않습니다.

## 이전 Run

v7은 v3~v6 Run을 실행하거나 변환할 수 없습니다. 원래 환경에서 원래 버전으로 이어 가세요. 이전 Run이 사용할 수 있는 설치본은 그대로 둡니다.

1.0.0이나 1.1.0에서 시작한 v7 Run도 그 버전과 원래 Workshop, owner, 승인을 끝까지 유지합니다. 영상이 끝날 때까지 그 설치본을 남겨 두세요. 1.2.0을 설치해도 이전 Run에 보호 계약이나 그래픽 기능이 추가되지 않으며, 기록의 버전만 고쳐 옮길 수도 없습니다.
