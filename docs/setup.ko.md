# 설치

[English](setup.md) | 한국어 | [문서 안내](README.ko.md)

Brief는 지금도 상의할 수 있습니다. 새 v7 Run은 아래 항목을 모두 갖춘 뒤에 시작합니다.

## Run을 시작하기 전에

- **Orca.** `orca-cli`와 `orchestration` Skill이 설치된 local 환경을 사용합니다.
- **Owner.** `gpt-6.3-astra`, `xhigh`로 실행한 Coordinator 세션을 사용합니다. 현재 적용되는 전역 지침도 같은 owner를 가리켜야 합니다. 지침에 아직 `gpt-6.2-astra`가 적혀 있으면 Run을 시작할 수 없으며, Film Flow가 대신 고치지 않습니다.
- **모델.** 선택한 진행 경로에 필요한 [모델](models.ko.md)만 사용할 수 있으면 됩니다. Scout와 Close look, Technical recovery는 조건부이므로 해당 경로에서 쓸 때만 그 모델이 필요합니다.
- **Workshop.** `workshop/README.md`와 [필요한 작업](film-me.ko.md#workshop이-설명해야-할-작업)을 처리할 도구를 준비합니다. 이 저장소는 Workshop을 제공하지 않습니다.
- **권한.** 미디어와 모델, 폴더, 결과물, 한도를 정합니다. 사용자가 폴더를 제한하면 블라인드 역할과 마찬가지로 미디어를 열기 전에 환경에서 접근 경계를 강제해야 합니다.

## 다운로드 또는 직접 패키징

[film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.0.0/film-flow.zip)을 받았다면 [압축 풀기](#압축-풀기)로 넘어가세요. [릴리즈 페이지](https://github.com/soom-kang/film-flow/releases/tag/v1.0.0)에서 내용이 같은 `.skill` 파일도 받을 수 있습니다.

### 소스에서 직접 만들기

Git과 Python 3가 필요합니다. script는 커밋된 `HEAD`를 묶으며 커밋하지 않은 변경은 넣지 않습니다. v7 커밋이 `HEAD`가 된 뒤에만 사용하세요. 저장소 루트에서 실행합니다.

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

Codex에서는 `$film-flow`, Claude Code에서는 `/film-flow`로 호출합니다. Claude Code에서 호출하더라도 새 Run은 위에서 지정한 Codex Coordinator만 시작할 수 있습니다. 불러온 `SKILL.md`에 `1.0.0`이 적혀 있는지 확인합니다. 개인 또는 전역 설치본이 먼저 선택될 수 있습니다. 이전 버전이 열리면 Run을 보류합니다.

가상의 하와이 영상이라면 촬영분을 해당 영상 프로젝트의 `input/hawaii`에 둡니다. 이 저장소에는 넣지 않습니다.

## 이전 Run

v7은 v3~v6 Run을 실행하거나 변환할 수 없습니다. 원래 환경에서 원래 버전으로 이어 가세요. 이전 Run이 사용할 수 있는 설치본은 그대로 둡니다.
