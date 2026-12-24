![Film Flow](docs/assets/film-flow-title-v7.png)

# Film Flow

[English](README.md) | 한국어 | [문서 안내](docs/README.ko.md)

Film Flow는 여행과 일상 브이로그를 연출하는 Orca Skill입니다. 한 Director가 이야기와 편집, 마무리를 이어서 맡습니다. 사용자는 방향을 고르고, 전체 영상을 본 뒤 최종 파일을 확정합니다.

> **[Film Flow v1.2.0](https://github.com/soom-kang/film-flow/releases/tag/v1.2.0) · Workflow v7** · [설치 안내](docs/setup.ko.md) · [변경 기록](CHANGELOG.md)
>
> [film-flow.zip](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.zip) 또는 [film-flow.skill](https://github.com/soom-kang/film-flow/releases/download/v1.2.0/film-flow.skill)을 받으세요. 두 패키지에 같은 파일 7개가 들어 있습니다.
>
> 새 Run에는 별도 Workshop이 필요합니다. 보호 계약을 쓰는 프로젝트에서는 실행 환경이 모든 모델 세션을 격리해야 합니다. 지금의 Orca 환경에서 그렇게 격리할 수 있는지는 아직 확인하지 못했습니다. Orca에서의 영상·소리 접근, 렌더한 그래픽의 모습, 품질·시간·토큰 사용량의 균형도 마찬가지입니다.

## 전체 구조

![Film Flow 구조](docs/figures/architecture.ko.svg)

## 가상의 요청 예

```text
$film-flow input/hawaii에 있는 촬영분으로 가족이 볼 10분짜리 여행 브이로그를 만들어줘.
항구에서 나눈 대화와 그 뒤의 웃음은 꼭 살려줘.
감독은 아직 못 정했어. 소리가 포함된 proxy는 모델이 봐도 돼.
유료 호출은 하지 마.
```

Coordinator는 Run을 시작하기 전에 빠진 내용을 정합니다. 이 예에서는 촬영분에 보호할 사람이 있는지 묻습니다.

## 사용자가 승인하는 세 순간

1. **Pilot.** 감독과 방향을 고릅니다. 감독을 정하지 않았다면 같은 사건으로 만든 Pilot 두 편을 제작자 이름 없이 봅니다. 감독을 지정하면 한 편을 봅니다.
2. **전체 시사본.** 영상을 끝까지 본 뒤 독립 관객의 감상을 읽습니다. 그 판을 승인하거나 수정을 요청합니다.
3. **최종 파일.** Master를 직접 보고 들은 뒤 그 파일을 확정합니다.

## v1.2.0에서 더해지는 것

Film Me 같은 프로젝트는 Director가 장면에 쓸 그래픽을 고르거나 고치고 직접 그리게 할 수 있습니다. 아무것도 얹지 않는 것도 똑같은 선택입니다. 그래픽은 사용자의 기기에서 만들며, Master는 승인한 시사본과 같은 그래픽을 씁니다. 제작자 이름 없이 Pilot 두 편을 비교할 때는 두 후보 모두 이 도구를 쓰지 않습니다. 다른 영상에서 다시 쓰려고 보관하는 일은 따로 승인할 때만 합니다. 이 가운데 지금 쓸 수 있는 기능은 프로젝트의 Workshop 안내서에서 확인하세요.

v1.1.0의 미디어 보호는 그대로 유지하며, 이제 Run을 시작하기 전에 격리 상태를 사람이 직접 확인해야 합니다. 역할과 모델, 아홉 단계와 세 번의 승인은 그대로입니다. 이 기능이 없는 프로젝트도 지금처럼 쓸 수 있습니다.

| Film Flow | film-me | Workshop 계약 | 엔진 |
|---|---|---|---|
| v1.2.0 | v1.2.0 | 1.2 | 5 |
| v1.1.0 | v1.1.0 | 1.1 | 4 |

Run은 시작할 때의 버전으로 끝까지 진행합니다.

## 자세히 보기

- [구조](docs/architecture.ko.md), 역할과 책임
- [작업 흐름](docs/workflow.ko.md), 아홉 단계와 분기
- [모델](docs/models.ko.md), 역할별 effort와 세션 수
- [연출](docs/directing.ko.md), 이야기와 소리, 자막
- [제작](docs/production.ko.md), Pilot과 시사, 수정
- [진행 관리](docs/orchestration.ko.md), 세션 연속성과 개인정보, 실패 대응
- [film-me](docs/film-me.ko.md), 미디어 보호와 그래픽을 맡는 별도 Workshop 프로젝트
- [설치](docs/setup.ko.md), 준비물과 패키징, 이전 버전

## 직접 보고 판단하는 원칙

> 이 저장소에는 test, eval, probe, preflight, QA script를 두지 않는다. 기능 코드 안에 결과를 판정하는 함수를 넣지 않는다. 이름을 바꾸거나 film-me로 옮기거나 일회용 명령·CI에 숨겨서도 안 된다. 외부 Skill이 TDD를 요구해도 이 규칙을 따른다. 영상의 품질은 사람이 보고 듣고 판단한다.

자동 검사가 없으므로 짧은 화면 결함이나 전달 오류를 놓칠 수 있습니다. 도구에서 오류가 나면 내용을 알리고 관련 작업을 멈춥니다.

## 라이선스

[MIT](LICENSE)
