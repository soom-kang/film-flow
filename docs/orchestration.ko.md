# 작업을 배정하고 같은 세션에서 이어 가기

**로컬 1.7.0 · 신규 작품 전용** 두 저장소의 대응 소스와 workflow v8, 엔진 7, 팔레트 4를 쓴다. 생성 전 Film Me 루트의 실제 Orca Codex 주 채팅에서 `.venv/bin/python -m workshop session --inherit`로 supported=true, 같은 작업공간과 진입 지침 일치를 확인한다. 호스트 정책 안에서 실제 모델과 추론 강도를 상속한다. 기존 Run은 최초 owner와 버전을 유지한다. 1.7 조사 절차와 1.7 전달 보호 규칙을 적용한다.

[English](orchestration.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.7.0

한 작품에 Orca Run 하나를 사용합니다. Coordinator가 배정을 기록하고 전송합니다. 각 작업자는 자기 배정 폴더에서만 작업합니다.

<a id="시작"></a>
<a id="배정과-대기"></a>

## Run, Task, Dispatch

1. `run-current`로 기존 연결부터 찾습니다. 작업이 남아 있으면 [재개 절차](recovery.ko.md)를 따릅니다. 새 요청이면 [시작 조건](setup.ko.md)을 확인한 뒤 Run을 만들고 Film Me에서 `start --workflow v8`을 사용합니다.
2. 최초 관찰 전에 사용자가 허용한 범위를 적용합니다. 첫 배정 전에 `action=brief`로 최초 요청 시각, 단계별 필수 장면과 효과를 기록합니다.
3. `action=assign`에 새 Task ID와 역할, 원본 판, 구간, 지시와 출력 폴더를 적습니다. `send:true`일 때만 한 번 전송합니다. `action=update`로 실제 세션, Dispatch와 모델 설정을 연결합니다.
4. 작업자가 끝내면 Orca의 `worker_done`을 받고 `action=result`에 실제 산출물과 근거를 기록합니다. `adopted:true`인 편집안만 Coordinator가 렌더합니다.

감독은 배정 폴더의 `handoff.json`에 편집판 ID(`snapshot`), 연출 위치(`placements`), 세부 확인 구간(`details`), 방문(`visits`), 이야기의 주요 순간(`beats`)을 적습니다. 완료 메시지에는 파일 경로와 ID, 변경점과 미결 사항, 확인할 수 있는 사용량을 남깁니다. Coordinator는 `outputs`에 `story.md`와 인계 파일을 포함하고 `result.handoff`에 그 ID를 넣습니다. 파일이 현재 판과 다르면 채택을 보류합니다. [작업 명세](https://github.com/soom-kang/film-me/blob/v1.7.0/workshop/BALANCED.ko.md)에 나온 이전 판의 본문 인계 방식은 쓰지 않습니다.

<a id="같은-감독에게-수정-요청-보내기"></a>
<a id="감독-세션-이어-가기"></a>

## 작업 지시에서 빠지기 쉬운 내용

[역할별 요청](../skills/film-flow/references/handoff.md#packets)에 각자 볼 자료와 판단할 질문을 넣습니다. Scout는 늦은 반응과 장소가 드러나는 동작을 찾고 Close look은 의미가 달라질 짧은 구간만 좁혀 봅니다. 두 감독에게 같은 사건에서 발화의 색 강조와 움직임, 표정과 줌 복귀, [도착 소제목 뒤 고정 핀](directing.ko.md#kinetic-type)을 보여 달라고 합니다. 문구와 시점은 각자 고릅니다. 전편 제목은 시안에서 뺍니다. 최초 조사 뒤 양쪽 배정 전에 화자와 말이 비는 시간이 확인되면 `diary`를, 표정 변화·손짓·물건이 보이면 `reaction`을 공통 필수로 넣습니다. `target`에는 공통 순간 ID와 계기, `evidence`에는 확인 대상을 씁니다. 종류가 필수인 `reaction`에만 `reaction_kind`를 붙입니다. 적용하지 못한 기본 항목은 이유를 남기고 명시한 필수 항목은 해결 전까지 보류합니다.

감독은 `story.md`에 주요 문구의 역할·항목 ID·편집 시각·동작의 계기를 남깁니다. 독백 화자와 리액션 대상·복귀 시각을 적고 `placements`로 요구와 공통 순간을 해당 컷에 연결합니다. 승인 1 뒤 같은 감독이 예고와 본편의 대응 시각, 독백의 목적과 근거를 연결합니다. Coordinator는 제목 컷에서 실제 메인 타이틀과 뒤따르는 부제를 따로 봅니다. [출력 검수](production.ko.md#story-checks)를 마친 뒤 선택적인 Audience에는 첫 전편에서 흐름이 끊기는 시각과 이유를 묻습니다. 내부 메모와 원본은 제공하지 않습니다.

## 같은 Director 세션 유지

두 감독은 같은 `pair_id`와 `common`을 쓰고 각자 다른 `pilot/NAME`에서 편집합니다. 두 세션을 모두 연결한 뒤 같은 사건의 핵심 순간과 표본을 줍니다. 두 배정의 `listen_status`가 모두 `ready`이면 동시에 편집을 시작합니다. 먼저 끝난 시안부터 채택과 출력 확인을 진행합니다. 두 편 모두 확인하면 `neutral`로 만든 익명 사본 두 편과 시각표를 다시 대조한 뒤 함께 보여 줍니다.

조합을 먼저 보고 싶다면 기준 시안을 만든 감독에게 8~12초 `micro`를 맡깁니다. 승인 1 뒤에도 이 감독의 세션을 유지합니다. 상대의 편집표와 비공개 메모는 넘기지 않습니다.

<a id="문제가-생겼을-때"></a>
<a id="이어-가거나-새로-만들기"></a>
<a id="촬영본-보호"></a>
<a id="재개-전용--film-me-계약-1013"></a>

## 중복 전송 방지

응답이 사라지면 `task --run RUN_ID`로 기존 요청부터 찾습니다. 상태가 `unknown`이면 다시 보내지 않습니다. 첫 시안이 실패로 끝났거나 채택 뒤 실제 파일에서 편집 문제가 드러나면 익명 쌍을 만들기 전까지 해당 감독에게 같은 근거로 한 번만 다시 맡깁니다. [한쪽 시안 복구](../skills/film-flow/references/handoff.md#pilot-repair)에 따라 새 `pilot/NAME`과 배정 ID를 쓰고 `retry_of`에 원래 Workshop 배정 ID를 넣습니다. 이미 쌍이 만들어졌거나 기회를 썼다면 비교를 보류합니다.

## `r02` 수정 요청 인계 예시

사용자가 `r01`에서 웃음을 더 길게 보여 달라고 하면 같은 감독에게 사용자 원문과 해당 구간을 전달합니다. `revisions/r02/`에서 반응과 앞뒤 컷을 수정합니다. 채택 후 `balanced` 전편을 보여 주고, `conform` 전편과 세부 구간을 함께 승인받습니다. 이전 판의 승인은 옮기지 않습니다.

[인계 명세](../skills/film-flow/references/handoff.md)에 명령별 담당자와 기록 형식이 있습니다.

## 함께 읽기

[작업 재개와 재제작](recovery.ko.md) · [작업공간과 기록](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/workspace.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/v1.7.0/workshop/README.ko.md)

## 계약 1.6

권한·반환 대조·한도·채택·인계·출력·사용자 결정에서 진행자가 개입한다. 상태 반복 조회는 생략한다. [연동 조건](../skills/film-flow/SKILL.md)
