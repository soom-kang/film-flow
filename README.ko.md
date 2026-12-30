# Film Flow

[English](README.md) · **한국어** · [문서 찾아보기](docs/README.ko.md) · v1.5.7 · [변경 기록 · English](CHANGELOG.md) · [v1.5.7 업데이트 노트](docs/updates-v1.5.7.ko.md)

<a id="한-편을-한-감독이-끝까지-맡습니다"></a>

**Film Flow는 Orca에서 여행과 일상 브이로그를 연출하는 Skill입니다.** 같은 사건을 두 감독이 각각 편집합니다. 두 시안을 익명으로 보고, 한쪽의 흐름에 다른 쪽의 자막이나 효과음을 더할 수 있습니다. 선택한 감독이 본편을 끝까지 맡습니다.

**Film Flow 1.5.7**은 새 작품에 workflow v8을 사용합니다. Film Me 1.5.7, Workshop 계약 1.5, 엔진 7과 맞춰 사용하세요. 진행 중인 작품은 [원래 버전에서 재개](docs/recovery.ko.md)하세요.

두 시안에서 [의성어와 줌, 강조 그래픽](docs/directing.ko.md#story-scope)이 표정과 어떻게 맞물리는지 비교하세요. 마음에 드는 흐름과 연출을 따로 고를 수 있습니다. [Film Flow v1.5.7 다운로드](https://github.com/soom-kang/film-flow/releases/tag/v1.5.7)

Film Flow가 연출과 인계 규칙을 정합니다. [Film Me](https://github.com/soom-kang/film-me/blob/v1.5.7/README.ko.md)의 로컬 Workshop이 원본을 열고 영상을 만듭니다. 호환 Workshop을 갖춘 다른 영상 프로젝트에도 연결할 수 있습니다.

**[팔레트 3의 편집 조건](docs/film-me.ko.md#story-scope)**

시안만 요청하면 공통 사건을, 처음부터 전편을 요청하면 허용한 원음을 모두 듣고 편집합니다. 전편으로 확대하면 나머지 구간을 먼저 듣습니다. 원음 전송을 허용하지 않았거나 진행자가 실제 오디오 응답을 확인할 수 없으면 편집을 보류합니다. 감독은 사건의 흐름에 맞춰 장면을 잇고, 주요 장소마다 확인한 이름과 공개 주소를 좌상단에 표시합니다.

<a id="install"></a>
<a id="첫-요청은-이렇게-해보세요"></a>
<a id="촬영분은-이렇게-다룹니다"></a>
<a id="버전"></a>
<a id="사람이-직접-보고-듣는-원칙"></a>

## 첫 작품 요청하기

[설치와 시작 조건](docs/setup.ko.md#다운로드-또는-빌드)과 Film Me 1.5.7의 `workshop/README.ko.md`를 확인하세요.

촬영분을 지정했다면 아래 한 줄로 시작합니다. 아직 지정하지 않았다면 `$film-flow input/example/`처럼 폴더를 덧붙이세요. 이번에 달라지는 조건이나 제한만 함께 적으면 됩니다.

```text
$film-flow
```

두 감독은 같은 사건을 편집하며 강조 자막, 키네틱 타이포그래피, [로컬 효과음](docs/directing.ko.md), 줌과 연결 컷을 활용합니다. 도착을 알리는 소제목이 움직이고 사라지면 핀과 지명이 고정됩니다. 대화와 현장음을 살리고 배경음악은 추가하지 않습니다. “이번엔 현장음만”이라고 하면 효과음도 뺍니다.

전편은 [20~30초 안팎의 예고](docs/directing.ko.md#opening)로 시작합니다. 별도 컷에서 [메인 타이틀이 올라오고 필요한 부제가 뒤따릅니다](docs/directing.ko.md#kinetic-type). 웃음의 이유는 본편에서 풀어냅니다. 대사 뒤의 표정과 침묵을 살리고, 이동과 풍경 위에는 [일기처럼 쓴 독백](docs/directing.ko.md#diary)으로 다음 이야기를 잇습니다. 길이는 이야기가 정합니다. [전달 전 검수](docs/production.ko.md#story-checks)는 실제 파일에서 놓친 반응과 풍경을 볼 여유까지 확인합니다.

사용법만 물어보면 제작을 시작하지 않습니다. 새 작품을 요청하면 Coordinator가 지정한 촬영분만 열고 필요한 장면과 소리가 모델 제공사에 전달될 수 있음을 한 번 안내합니다. 전송을 제한할 장면이나 소리가 있다면 첫 요청에 적어 주세요.

## 채팅에서 결정할 세 가지

1. **연출 방향**을 정합니다. 같은 순간의 시각표로 A와 B를 비교하고, 필요하면 조합한 8~12초를 먼저 봅니다.
2. **최종 출력할 편집판**을 승인합니다. 첫 전편 `balanced`에서 필요한 수정을 요청할 수 있습니다. 승인할 때는 `conform`의 720p 전편과 1080p 확인 구간을 함께 봅니다.
3. **최종 파일**을 수락합니다. 승인한 편집으로 만든 최신 1080p Master를 전달받고 수락하면 작업이 끝납니다.

두 감독이나 필수 자료를 확인할 수 없으면 Coordinator가 막힌 조건을 알려 드립니다. 외부 게시, 모델 변경과 추가 비용에는 각각 사전 동의가 필요합니다.

<a id="더-읽기"></a>

최초 요청부터 Master 전달까지 완성본 10분은 최대 2시간, 60분은 4시간 목표·5시간 상한으로 [제작 시간을 배분합니다](docs/workflow.ko.md). 승인 대기와 복구를 포함한 계획입니다. 실제 절감률은 아직 측정하지 않았습니다.

[재검토](docs/observation.ko.md) 때는 같은 감독이 바뀐 대사와 장면을 찾아보고 관련 가림 제안을 묶어 확인합니다. 원본 끝소리가 읽히지 않으면 편집 전에 사용자에게 제외 여부를 묻습니다. [조사 재개](docs/recovery.ko.md) 때는 원본 교체와 일시적인 읽기 오류를 구분합니다. 대화와 반응을 살리고 수동 가림의 모든 프레임과 실제 출력도 확인합니다.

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

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/getting-started.ko.md) · [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/architecture.ko.md) · [프로젝트 Skill 27개](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/skills.ko.md) · [엔진과 실행 환경](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/engines.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/v1.5.7/workshop/README.ko.md) · [이전 계약으로 재개하기](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/legacy.ko.md)
