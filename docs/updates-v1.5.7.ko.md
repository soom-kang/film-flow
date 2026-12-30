# Film Flow v1.5.7 업데이트 노트

2026년 12월 30일 · [English](https://github.com/soom-kang/film-flow/blob/v1.5.7/docs/updates-v1.5.7.md) · [Film Me v1.5.7](https://github.com/soom-kang/film-me/releases/tag/v1.5.7)

**촬영 순서가 뒤섞여도 대화와 이동 경로를 따라 이야기를 엮습니다. 러닝타임은 감독이 사건의 맥락과 반응에 맞춰 정합니다.**

## 첫 시안부터 달라지는 점

- 시안만 요청하면 공통 사건 전체를, 처음부터 전편을 요청하면 허용된 원음 전체를 먼저 듣습니다. 시안에서 본편으로 넓히면 남은 부분을 듣고 편집합니다. 제외하려던 소재에서도 대답이나 뒤늦은 웃음이 이어지는지 다시 살핍니다.
- 두 감독은 같은 범위의 자료를 받아 각각 연출합니다. 주요 장소가 바뀌면 소제목이 사라진 뒤 확인한 장소명과 해당 지점의 공개 주소를 좌상단에 표시합니다. 주소를 확인하지 못하면 생략합니다.
- 핵심 발언에는 펀치인을, 놀라는 표정에는 의성어와 빠른 줌, 강조선을 함께 쓸 수 있습니다. 대화가 이어지면 다시 두 사람이 보이는 구도로 돌아옵니다. [연출 지침](https://github.com/soom-kang/film-flow/blob/v1.5.7/docs/directing.ko.md#story-scope)

## 한 번 확인한 자료를 다시 쓸 때

같은 작품에서 원본과 허용 범위가 그대로라면 유효한 근거를 다시 쓰고 빠진 구간부터 확인합니다. 감독은 주요 방문과 반응을 편집판에 연결합니다. 진행자는 실제 출력에서 말끝과 웃음, 글자와 가림, 구도 복귀를 확인합니다.

[작업 시간과 토큰](https://github.com/soom-kang/film-flow/blob/v1.5.7/docs/workflow.ko.md#story-scope)은 시안 제작, 방향을 고르기 전까지의 대기·분석, 첫 전편 전달까지로 나눕니다. 확인하지 못한 사용량은 `unknown`으로 남깁니다. 절감 목표는 다음 제작에서 같은 조건으로 비교해야 합니다.

## 설치와 청취 조건

[Film Flow 설치 안내](https://github.com/soom-kang/film-flow/blob/v1.5.7/docs/setup.ko.md)에 따라 릴리스의 `film-flow.zip`과 `film-flow.skill` 중 하나를 고르고 Film Me 1.5.7과 함께 사용하세요. 새 작품에는 팔레트 3을 적용하며 workflow v8, 계약 1.5, 엔진 7을 유지합니다. 이전 작품의 설치본과 기록은 보존하세요.

**설치만으로 원음이 전송되지는 않습니다.** 청취 권한이 없거나 진행자가 호스트에서 실제 오디오 응답을 확인할 수 없으면 편집을 보류합니다. [청취 범위와 권한](https://github.com/soom-kang/film-flow/blob/v1.5.7/docs/observation.ko.md#story-scope)
