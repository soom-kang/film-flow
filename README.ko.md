# Film Flow

[English](README.md) · **한국어** · [문서 찾아보기](docs/README.ko.md) · [v1.4.1](https://github.com/soom-kang/film-flow/releases/tag/v1.4.1) · [변경 기록 · English](CHANGELOG.md)

<a id="한-편을-한-감독이-끝까지-맡습니다"></a>

**Film Flow는 Orca에서 여행과 일상 브이로그의 연출을 맡는 Skill입니다.** 촬영 폴더와 원하는 분위기를 채팅에 알려 주세요. 한 감독이 이야기 구성부터 편집까지 맡고, 사용자는 시안과 전체 시사본을 확인한 뒤 최종 파일을 수락합니다.

Film Flow가 연출과 인계 규칙을 정합니다. [Film Me](https://github.com/soom-kang/film-me/blob/main/README.ko.md)의 로컬 Workshop이 원본을 열고 영상을 만듭니다. 호환 Workshop을 갖춘 다른 영상 프로젝트에도 연결할 수 있습니다.

<a id="install"></a>
<a id="첫-요청은-이렇게-해보세요"></a>
<a id="촬영분은-이렇게-다룹니다"></a>
<a id="버전"></a>
<a id="사람이-직접-보고-듣는-원칙"></a>

## 첫 작품 요청하기

처음 설치한다면 [Film Flow 설치와 시작](docs/setup.ko.md#다운로드-또는-빌드)과 [Film Me 준비](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md)를 먼저 확인하세요.

채팅에는 폴더 경로와 제한 사항을 적습니다. 터미널 명령, Orca 설정, Workshop 확인은 운영자와 Coordinator가 맡습니다.

```text
$film-flow input/example/ 촬영분으로 현장음을 살린 차분하고 짧은 여행 브이로그를 부탁합니다.
```

![사용자가 범위를 정하고 Film Flow가 연출을 맡습니다. Orca는 세션을 연결하고 Workshop은 영상을 출력합니다.](docs/figures/overview.ko.svg)

[크게 보기](docs/figures/overview.ko.svg) · [HTML 원본](docs/figures/overview.ko.html)

사용법만 물어보면 제작을 시작하지 않습니다. 새 작품을 요청하면 Coordinator가 지정한 촬영분만 열고 필요한 장면과 소리가 모델 제공사에 전달될 수 있음을 한 번 안내합니다. 전송을 제한할 장면이나 소리가 있다면 첫 요청에 적어 주세요.

## 채팅에서 결정할 세 가지

1. **시안**에서 감독과 연출 방향을 확정합니다.
2. **전체 시사본**에서 최종 파일로 만들 편집본을 승인합니다.
3. **최종 파일**에서 결과물을 수락하고 작업을 마칩니다.

Coordinator가 필요한 세션이나 Workshop 버전, 지정한 감독을 확인할 수 없으면 요청을 보존하고 부족한 조건을 알려 드립니다. 공개 게시는 별도로 요청해야 합니다.

<a id="더-읽기"></a>

## 주제별 안내

### 사용 안내

[시안과 감독 선택](docs/directing.ko.md) · [승인과 수정](docs/production.ko.md)

### 개념

[Film Flow의 역할](docs/architecture.ko.md) · [Film Me와의 연계](docs/film-me.ko.md) · [첫 요청부터 최종본까지](docs/workflow.ko.md)

### 기술 참조

[역할별 모델과 effort](docs/models.ko.md) · [영상과 소리의 관찰 범위](docs/observation.ko.md) · [세션과 작업 인계](docs/orchestration.ko.md) · [제작을 운영하는 Skill](docs/skills.ko.md)

### 운영

[Film Flow 설치와 시작](docs/setup.ko.md) · [작업 재개와 재제작](docs/recovery.ko.md)

## Film Me

[첫 작품 준비](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md) · [Workshop의 내부 구조](https://github.com/soom-kang/film-me/blob/main/docs/architecture.ko.md) · [프로젝트 Skill 27개](https://github.com/soom-kang/film-me/blob/main/docs/skills.ko.md) · [엔진과 실행 환경](https://github.com/soom-kang/film-me/blob/main/docs/engines.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md) · [이전 계약으로 재개하기](https://github.com/soom-kang/film-me/blob/main/docs/legacy.ko.md)
