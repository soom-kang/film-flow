# 구조

[English](architecture.md) | 한국어 | [문서 안내](README.ko.md)

Film Flow는 연출 지침과 작업을 넘기는 규칙을 제공합니다. 세션은 Orca가 실행하고, 편집 도구는 영상 프로젝트의 Workshop이 제공합니다.

![Film Flow의 역할과 책임](figures/architecture.ko.svg)

[도식 원본](figures/architecture.ko.html)

## 역할과 책임

| 구성 | 맡는 일 |
|---|---|
| 사용자 | 권한과 한도 결정, 세 번의 승인, 마지막 시청 |
| Coordinator | Brief와 기록, 작업 배정, Master |
| Director | 한 세션에서 이야기, Pilot, 편집, 마무리, 수정 |
| Scout | 많은 촬영분을 보고 중립적으로 기록 |
| Audience | 첫 전체 시사본을 독립적으로 한 번 시청 |
| Orca | 세션 실행, Task 전달, 완료 신호 |
| Workshop | proxy, 구간 보기, 렌더, 시사본, 출력. 보호 계약이 있으면 보호본과 허락 기록도 관리 |
| 격리된 렌더러 | 사용자의 기기에서 Director의 그래픽을 렌더. 그래픽을 지원하는 보호 프로젝트에만 있음 |

Coordinator와 Director는 같은 모델을 쓰더라도 항상 다른 세션입니다. Run은 Coordinator가 소유하고, 창작은 Director가 맡습니다.

## 파일이 놓이는 곳

`input/`의 원본은 읽기만 합니다. proxy는 `cache/`에, 기록과 Pilot, 수정본은 `work/film-flow/RUN_ID/`에, 완성 파일은 `output/film-flow/RUN_ID/`에 둡니다. 이전 편집과 렌더는 덮어쓰지 않습니다.

한 파일은 한 번에 한 곳에서만 씁니다. 담당이 바뀌면 먼저 쓰던 쪽이 멈추고 Coordinator가 변경을 기록합니다.

[보호 계약이 있는 프로젝트](film-me.ko.md#보호-계약에서-더해지는-것)는 보호에 관한 결정과 모든 Pilot, 시사본, 부분 렌더를 Run 안의 `private/` 폴더에 따로 둡니다. 이 폴더에는 Workshop만 씁니다. Pilot과 수정본 폴더에는 Director나 후보가 직접 쓴 편집 파일만 있습니다. Coordinator를 포함한 모든 모델 세션은 `private/`와 `input/`, `cache/`를 열 수 없도록 환경에서 막으므로, 렌더한 영상도 그 세션에 허락한 사본으로만 봅니다. 캐시를 지워도 결정은 남습니다.

이런 프로젝트가 그래픽을 지원하면 Director는 고칠 수 있는 소스를 자기 `gfx/` 폴더에 두고 `requests/`로 렌더를 요청합니다. 완성된 그래픽은 `private/`에 두며, 어느 판에서 어떤 허락으로 만들었는지 함께 남깁니다. Film Flow는 어떤 작업을 할 수 있는지만 압니다. 엔진과 재료, 효과의 목록은 프로젝트에서 관리합니다.

## 가상의 예

하와이 항구 영상을 요청하면서 웃음을 꼭 살려 달라고 합니다. Coordinator는 이를 Brief에 적습니다. Director는 대화가 웃음으로 이어지는 방식을 정합니다. Workshop이 편집본을 렌더하면 사용자가 보고 판단합니다.

도구가 없다면 Workshop에서 해결할 일입니다. 웃음이 너무 일찍 나온다면 Coordinator를 통해 Director에게 전하면 됩니다.

전체 규칙은 [SKILL.md](../skills/film-flow/SKILL.md)와 [handoff.md](../skills/film-flow/references/handoff.md)에 있습니다.
