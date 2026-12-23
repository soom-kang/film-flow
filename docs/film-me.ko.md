# film-me

[English](film-me.md) | 한국어 | [문서 안내](README.ko.md)

film-me는 Film Flow에 Workshop을 제공하기 위해 제안한 별도 프로젝트입니다. 이 저장소에는 들어 있지 않으며, 여기서 받을 수 있는 작동 버전도 없습니다.

![Film Flow와 film-me의 제안된 경계](figures/film-me.ko.svg)

[도식 원본](figures/film-me.ko.html)

## 제안하는 역할 구분

Film Flow는 이야기와 작업 배정, 승인을 계속 맡습니다. film-me는 사용자의 기기에서 미디어 작업을 처리하는 역할로 제안합니다. 촬영분과 기록, `workshop/README.md`는 영상 프로젝트에 둡니다.

## Workshop이 설명해야 할 작업

- 원본 목록과 proxy 만들기
- 선택한 구간 보기
- 구간 렌더하기
- 전체 시사본 조립하기
- 승인된 판 출력하기
- 감독이 미정일 때 중립적인 Pilot 사본 만들기

도구와 명령은 Workshop 담당자가 정합니다. 아직 정해진 명령이 없으므로 이 문서에도 명령 이름을 적지 않습니다.

## 주고받는 파일

| 받는 것 | 돌려주는 것 |
|---|---|
| 허락된 원본 | 원본 목록과 버전, proxy |
| `edit.json`과 연결된 원본 버전 | `preview.mp4`와 짝이 되는 `timeline.json` |
| 승인된 판과 출력 조건 | 새 attempt 폴더의 `master.mp4` |
| 실패한 작업 | 비밀값을 뺀 정확한 단계와 오류 |

가상의 하와이 영상이라면 `edit.json`에서 항구 소리를 화면보다 먼저 시작하고 웃음 뒤에 파도 소리를 남길 수 있습니다. Workshop은 이 선택을 렌더하며 창작 판단을 더하지 않습니다.

## 지금 정할 수 있는 것

film-me를 기다리거나, 같은 작업을 지원하는 다른 Workshop을 준비할 수 있습니다. CapCut 프로젝트와 SRT, 이동형 패키지도 Workshop이 따로 지원해야 합니다.

직접 보고 판단하는 원칙은 film-me에도 적용합니다. test와 eval, probe, 결과를 스스로 판정하는 함수를 두지 않습니다.

파일의 의미는 [handoff.md](../skills/film-flow/references/handoff.md)에 있습니다.
