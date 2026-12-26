# Film Flow

[English](README.md) · **한국어** · [문서 찾아보기](docs/README.ko.md) · v1.5.0 · [변경 기록 · English](CHANGELOG.md)

<a id="한-편을-한-감독이-끝까지-맡습니다"></a>

**Film Flow는 Orca에서 여행과 일상 브이로그를 연출하는 Skill입니다.** 같은 사건을 두 감독이 각각 편집합니다. 두 시안을 익명으로 보고, 한쪽의 흐름에 다른 쪽의 자막이나 효과음을 더할 수 있습니다. 선택한 감독이 본편을 끝까지 맡습니다.

**Film Flow 1.5.0**은 새 작품에 workflow v8을 사용합니다. Film Me 1.5.0, Workshop 계약 1.5, 엔진 7과 맞춰 사용하세요. 진행 중인 작품은 [원래 버전에서 재개](docs/recovery.ko.md)하세요.

Film Flow가 연출과 인계 규칙을 정합니다. [Film Me](https://github.com/soom-kang/film-me/blob/main/README.ko.md)의 로컬 Workshop이 원본을 열고 영상을 만듭니다. 호환 Workshop을 갖춘 다른 영상 프로젝트에도 연결할 수 있습니다.

<a id="install"></a>
<a id="첫-요청은-이렇게-해보세요"></a>
<a id="촬영분은-이렇게-다룹니다"></a>
<a id="버전"></a>
<a id="사람이-직접-보고-듣는-원칙"></a>

## 첫 작품 요청하기

[설치와 시작 조건](docs/setup.ko.md#다운로드-또는-빌드)과 Film Me 1.5.0의 `workshop/README.ko.md`를 확인하세요.

채팅에는 폴더 경로와 제한 사항을 적습니다. 터미널 명령, Orca 설정, Workshop 확인은 운영자와 Coordinator가 맡습니다.

```text
$film-flow input/example/에서 둘이 나눈 대화와 현장음을 살려 주세요. 도착 장면을 두 가지로 먼저 보고 싶어요. 본편은 이야기 흐름에 맞춰 주세요.
```

사용법만 물어보면 제작을 시작하지 않습니다. 새 작품을 요청하면 Coordinator가 지정한 촬영분만 열고 필요한 장면과 소리가 모델 제공사에 전달될 수 있음을 한 번 안내합니다. 전송을 제한할 장면이나 소리가 있다면 첫 요청에 적어 주세요.

## 채팅에서 결정할 세 가지

1. **연출 방향**을 정합니다. 같은 순간의 시각표로 A와 B를 비교하고, 필요하면 조합한 8~12초를 먼저 봅니다.
2. **최종 출력할 편집판**을 승인합니다. 첫 전편 `balanced`에서 필요한 수정을 요청할 수 있습니다. 승인할 때는 `conform`의 720p 전편과 1080p 확인 구간을 함께 봅니다.
3. **최종 파일**을 수락합니다. 승인한 편집으로 만든 최신 1080p Master를 전달받고 수락하면 작업이 끝납니다.

두 감독이나 필수 자료를 확인할 수 없으면 Coordinator가 막힌 조건을 알려 드립니다. 외부 게시, 모델 변경과 추가 비용에는 각각 사전 동의가 필요합니다.

<a id="더-읽기"></a>

시안 두 편은 약 15분, 첫 전편은 약 60분을 목표로 합니다. 대기 시간도 포함하며, 아직 실측한 수치는 아닙니다. 시간이 부족하면 프리뷰의 해상도와 표시 프레임률을 낮춥니다. 대화나 반응을 줄여 시간을 맞추지 않습니다.

## 작업 규칙

검증·테스트용 코드는 만들거나 복원하지 않습니다. 임시 명령, 자동 채점, CI와 위임한 작업에도 [같은 규칙](AGENTS.md)을 적용합니다. 편집의 흐름과 음질은 실제로 보고 들은 범위에서 판단합니다. 원본 보호와 권한 제한을 지키고, 제작 중 오류가 나면 해당 구간을 알립니다.

## 주제별 안내

### 사용 안내

[시안과 감독 선택](docs/directing.ko.md) · [승인과 수정](docs/production.ko.md)

### 개념

[Film Me와의 연계](docs/film-me.ko.md) · [첫 요청부터 최종본까지](docs/workflow.ko.md)

### 기술 참조

[역할별 모델과 effort · English](skills/film-flow/SKILL.md#roles-and-models) · [영상과 소리의 관찰 범위](docs/observation.ko.md) · [세션과 작업 인계 · English](skills/film-flow/references/handoff.md)

[구조](docs/architecture.ko.md) · [모델](docs/models.ko.md) · [작업 인계](docs/orchestration.ko.md) · [Skill](docs/skills.ko.md)

### 운영

[Film Flow 설치와 시작](docs/setup.ko.md) · [작업 재개와 재제작](docs/recovery.ko.md)

## Film Me

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md) · [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/main/docs/architecture.ko.md) · [프로젝트 Skill 27개](https://github.com/soom-kang/film-me/blob/main/docs/skills.ko.md) · [엔진과 실행 환경](https://github.com/soom-kang/film-me/blob/main/docs/engines.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md) · [이전 계약으로 재개하기](https://github.com/soom-kang/film-me/blob/main/docs/legacy.ko.md)
