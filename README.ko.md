# Film Flow

[English](README.md) · **한국어** · [문서 찾아보기](docs/README.ko.md) · [변경 기록](CHANGELOG.md) · [v1.10.0 업데이트 노트](docs/updates-v1.10.0.ko.md) · [v1.10.0 릴리즈](https://github.com/soom-kang/film-flow/releases/tag/v1.10.0)

<a id="한-편을-한-감독이-끝까지-맡습니다"></a>

**Film Flow는 Orca에서 여행과 일상 브이로그를 연출하는 Skill입니다.** 같은 사건을 두 감독이 각각 편집합니다. 두 시안을 익명으로 보고, 한쪽의 흐름에 다른 쪽의 자막이나 효과음을 더할 수 있습니다. 선택한 감독이 본편을 끝까지 맡습니다.

**새 작품의 [연출 프리셋](skills/film-flow/references/directing.md#direction-presets)은 Entertainment가 기본입니다.** 장면과 사건에 따라 다섯 프리셋을 자동 조합합니다. “해변은 Cinematic”은 방문 전체를 고정하고 “해변은 Cinematic 위주”는 실수나 장난에서 전환을 허용합니다. 끝나면 현재 유효한 장면으로 돌아갑니다. 두 감독 모두 첫 시안부터 연출을 과감하게 적용합니다. 장면별로 다르게 요청하거나 A/B 시각을 짚어 줄일 요소를 알려 주세요. 연출 Balanced와 전편 출력 규격 `balanced`는 별개입니다.

## 1.10.0으로 새 작품 시작하기

[준비 안내](docs/setup.ko.md)에 따라 같은 상위 폴더에 `film-flow`와 `film-me` 1.10.0을 둡니다. Film Me의 `.agents/skills/film-flow` 링크가 옆 저장소의 Skill을 가리킵니다. 새 작품은 workflow v8, Workshop 계약 1.10, 엔진 7, 팔레트 4를 사용합니다. [기존 작품](docs/recovery.ko.md)은 원래 버전과 담당 세션에서 이어 갑니다.

**시안은 감독 이름만 숨깁니다.** 남편 얼굴은 기본적으로 처음부터 가립니다. 이 작품에서 “전편부터 가려 주세요”라고 요청하면 720p25 시안 두 편과 승인 1 전 조합본에 남편 얼굴이 그대로 보입니다. A/B만 예외로 지정하면 조합본부터 가립니다. 다른 인물의 보호는 유지합니다. 첫 전편과 본편 발췌부터 Master까지 가림을 확인한 뒤 전달합니다.

첫 전편은 기본 540p25이며 지연이 예상되고 표정과 글자가 잘 보이면 합성 전에 360p25를 선택합니다. 필수 검수 후 바로 링크 하나로 드립니다. [수정 요청](docs/production.ko.md)은 장면별로 모아 한 판에 반영합니다. 자막이 턱을 잠깐 스치는 정도로는 다시 출력하지 않습니다.

- **연출**은 대화의 핵심 어절에 움직이는 자막을 넣고 표정 변화에 맞춰 과감하게 확대합니다. 풍경에는 여백을 둡니다. BGM과 마지막 컷 정리는 사용자가 단일 1080p25 `master.mp4`에서 진행합니다. 자막과 효과는 합성되어 있습니다.
- **조사**는 원본 `local + selective`에서 같은 사건의 표본을 두 감독이 공유합니다. 전편 전사를 기다리지 않고 시안을 만들고, 선택 후 나머지 파일을 살핍니다. 확인한 대사만 발언 자막으로 씁니다. 예능 자막과 상상 속마음은 따로 표시하고 비속어 없는 한국 밈을 활용합니다. 수정 때마다 전체 프리뷰와 변경 시각을 받습니다. `full`과 `verified` 요청은 그대로 유지합니다.
- **검수**는 파일별로 진행합니다. 기술 검수만 마친 파일은 미청취 상태를 알립니다. 최신 Master를 처음부터 끝까지 보고 들은 뒤 수락합니다.

<a id="install"></a>
<a id="첫-요청은-이렇게-해보세요"></a>
<a id="촬영분은-이렇게-다룹니다"></a>
<a id="버전"></a>
<a id="사람이-직접-보고-듣는-원칙"></a>

## 첫 작품 요청하기

[설치와 시작 조건](docs/setup.ko.md#다운로드-또는-빌드)과 Film Me 1.10.0의 `workshop/README.ko.md`를 확인하세요.

촬영분을 지정했다면 아래 한 줄로 시작합니다. 아직 지정하지 않았다면 `$film-flow input/example/`처럼 폴더를 덧붙이세요. 이번에 달라지는 조건이나 제한만 함께 적으면 됩니다.

```text
$film-flow
```

두 감독은 같은 사건을 편집하며 강조 자막, 키네틱 타이포그래피, [로컬 효과음](docs/directing.ko.md), 줌과 연결 컷을 활용합니다. 도착을 알리는 소제목이 움직이고 사라지면 핀과 지명이 고정됩니다. 대화와 현장음을 살리고 배경음악은 추가하지 않습니다. “이번엔 현장음만”이라고 하면 효과음도 뺍니다.

전편은 [20~30초 안팎의 예고](docs/directing.ko.md#opening)로 시작합니다. 별도 컷에서 [메인 타이틀이 올라오고 필요한 부제가 뒤따릅니다](docs/directing.ko.md#kinetic-type). 웃음의 이유는 본편에서 풀어냅니다. 대사 뒤의 표정과 침묵을 살리고, 이동과 풍경 위에는 [일기처럼 쓴 독백](docs/directing.ko.md#diary)으로 다음 이야기를 잇습니다. 길이는 이야기가 정합니다. [전달 전 검수](docs/production.ko.md#story-checks)는 실제 파일에서 놓친 반응과 풍경을 볼 여유까지 확인합니다.

실제 Orca 주 채팅과 프로젝트가 일치해야 합니다. 허용한 화면과 전사문이 모델 제공사에 전달될 수 있으므로 첫 요청에 제한을 적어 주세요. 로컬 모드에서는 원음 WAV나 PCM을 전송하지 않습니다.

## 채팅에서 결정할 세 가지

1. **연출 방향**을 정합니다. 같은 순간의 시각표로 A와 B를 비교하고, 필요하면 조합한 8~12초를 먼저 봅니다.
2. **최종 출력할 편집판**을 승인합니다. 첫 전편 `balanced`에서 필요한 수정을 요청할 수 있습니다. 승인할 때는 `conform`의 720p 전편과 1080p 확인 구간을 함께 봅니다.
3. **최종 파일**을 수락합니다. 전달받은 최신 1080p Master의 전체 시청과 청취를 확인합니다.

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

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/getting-started.ko.md) · [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/architecture.ko.md) · [프로젝트 Skill 27개](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/skills.ko.md) · [엔진과 실행 환경](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/engines.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/v1.10.0/workshop/README.ko.md) · [이전 계약으로 재개하기](https://github.com/soom-kang/film-me/blob/v1.10.0/docs/legacy.ko.md)
