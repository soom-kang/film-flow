# Film Flow와 Film Me가 함께 영상을 만드는 법

[English](film-me.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.5.7

Film Flow가 Orca에서 연출과 인계를 맡고, Film Me의 로컬 Workshop이 원본과 권한을 확인한 뒤 배정을 기록하고 영상을 출력합니다. 이 문서는 workflow v8 기준입니다. 진행 중인 작품은 원래 Workshop을 유지합니다.

<a id="story-scope"></a>

## 팔레트 3을 쓰는 새 작품

Film Flow와 Film Me 1.5.7로 시작한 작품에 팔레트 3을 적용합니다. 1.5.6은 같은 계약 1.5와 엔진 7을 쓰지만 팔레트 2를 유지합니다. 이 절과 연결된 [청취](observation.ko.md#story-scope), [연출](directing.ko.md#story-scope), [확인](production.ko.md#story-scope), [비용](workflow.ko.md#story-scope), [복구](recovery.ko.md#story-scope)를 함께 확인하세요.

짝이 맞는 로컬 Film Me의 `workshop/README.ko.md`를 기준으로 삼습니다. `COVERAGE`에서 청취자의 권한·소리 반환 근거를, `EFFECTS`에서 고정 핀과 `accents[]`를 확인합니다. `BALANCED`에서 파일 인계와 `story_checks`를, `FACES`에서 현재 가림과 표시 결과를 확인합니다. 한쪽만 일치하면 신규 제작을 보류합니다. 이 기능으로 기존 작품의 권한·승인·감독이 바뀌지 않습니다.

<a id="계약-14로-만드는-새-작품"></a>
<a id="얼굴-가림"></a>
<a id="감독은-어디에서-재료를-고르나요"></a>
<a id="그래픽과-장면-효과"></a>
<a id="시사본부터-납품본까지"></a>
<a id="workshop이-갖춰야-할-기능"></a>
<a id="재개-전용--계약-1013"></a>

## 누가 어느 단계를 실행하나요?

사용자는 채팅에서 촬영분과 제한 사항을 알려 주고 연출을 결정합니다. 운영자는 짝이 맞는 Film Me 1.5.7 루트에서 `.venv/bin/python -m workshop` 뒤에 아래 명령을 붙입니다. 실제 명령과 편집표 형식은 [Film Me 명세](https://github.com/soom-kang/film-me/blob/v1.5.7/workshop/README.ko.md)에서 확인합니다.

| 담당 | 명령 또는 기록 | 의미 |
|---|---|---|
| Coordinator | `start --workflow v8 --run ID PATH...`, 이후 `task --run ID --file FILE` | 허용 원본만 열고 Brief, 제한, 요구와 배정을 기록합니다. |
| 배정된 작업자 | `survey --run ID --task TASK --assigned --compact` 또는 `observe` | 명시적으로 배정된 원본을 모아서 살핍니다. 최초 owner 관찰, Audience, 세부 구간과 허용한 WAV에는 `observe`를 씁니다. |
| 선택된 본편 감독 | `survey --run ID --task TASK --assigned --sound --transcribe --compact --compare` | 배정과 전사가 허용된 원본을 다시 볼 때 같은 전사와 바뀐 내용을 구분합니다. 새 근거 ID를 기록합니다. |
| Coordinator | `coverage --run ID --compact` | 채택 기록의 진행 상황을 봅니다. 미결이 0건이어도 `review`로 남습니다. |
| Coordinator | `coverage --run ID` | 전편 인계 전에 원본 구간과 사진, 미결 항목, 감독의 판단을 대조합니다. |
| 감독 | 얼굴 처리가 없으면 `snapshot --run ID --task TASK --edit`, 있으면 `face-track --run ID --task TASK --edit` | 배정받은 편집표만 연결합니다. 역할과 수동 가림 확인을 마친 뒤 인계합니다. |
| Coordinator | `worker_done` 성공 뒤 `action=result` 기록 | `handoff.json`을 썼다면 스냅샷과 위치를 대조합니다. `adopted: true`일 때만 렌더합니다. |
| Coordinator | 각각 `pilot --run ID --candidate NAME --profile pilot`, 이후 `neutral --run ID --packet PAIR_ID NAME1 NAME2` | 두 출력을 확인한 뒤 익명 비교본을 만듭니다. 별도로 채택한 조합은 `--profile micro`를 씁니다. |
| Coordinator | `preview --run ID --rev r01 --profile balanced`, 이후 `--profile conform` | 러프컷을 먼저 보고 세부 구간을 확정한 뒤 승인용 묶음을 만듭니다. |
| Coordinator | `master --run ID --rev r01 --attempt a01` | 현재 승인이 유효한 시사본 묶음으로 출력합니다. |
| Coordinator | `task --run ID --budget`, `task --run ID --metrics --compact` | 다음 전달까지 남은 시간과 배정별 사용량 합계를 봅니다. 세부 내역은 `--compact`를 빼고 봅니다. 미상은 `unknown`으로 둡니다. |

## 어떤 경우에 전달을 보류하나요?

요청한 가림은 삽입 화면과 전환을 포함해 대상이 보이는 모든 구간에 적용합니다. 얼굴을 검출하지 못했어도 실제 등장 여부는 따로 확인합니다. 수동 가림은 Coordinator가 비공개 25 fps 구간을 직접 본 뒤에만 확정합니다. 자동 추적에는 별도로 승인된 로컬 의존성과 실사용 근거가 필요합니다. 결과물의 가림만으로 제작 모델이 보는 원본을 가릴 수는 없습니다.

<a id="kinetic-type"></a>

[제목·부제·소제목](directing.ko.md#kinetic-type)는 핀 없는 `titles[]`에 하나씩 넣고 `style_ref`로 `type` 서식의 움직임을 연결합니다. 글자 두 줄이 함께 움직이므로 차례로 보여 주려면 항목과 시각을 나눕니다. 도착 소제목이 끝난 뒤 지명 항목에만 `pin:true`를 둡니다. 모든 `titles[]`는 편집 전체에서 서로 겹치지 않습니다.

주 영상 컷의 `diary[]`에는 괄호를 제외한 독백 본문을, `reactions[]`에는 `shake`, `impact`, `arrow`, `ring` 중 하나씩을 적습니다. 두 목록 모두 고유 ID와 전체 편집 시각을 씁니다. `kick`과 `bounce`는 실제 발화의 `captions[].motion`에만 직접 적습니다. [상황별 연출](directing.ko.md#reactions)은 시안부터 쓰고 별도 그림 합성은 본편에서 확장합니다.

[실제 출력](production.ko.md#story-checks)에서 `kinetic`은 실제 발화인 `captions[]`의 움직임으로, `location`은 고정 핀과 지명으로 확인합니다. 핀 없는 `titles[]` 항목만 제목 후보입니다. `diary`와 `reaction`은 해당 컷에서 독백과 지정 종류의 실제 움직임을 따로 봅니다. `title`은 `story.md`에서 메인 타이틀의 ID와 시각을 찾아 화면의 문구와 대조합니다. 같은 컷에 있는 부제도 따로 봅니다. 필드와 시간은 짝이 맞는 Film Me의 `workshop/EFFECTS.ko.md`를 따릅니다.

필수 지명에는 확인 근거가 필요합니다. 현장음 외에는 Brief에서 사용 권리를 확인한 짧은 효과음 ID만 씁니다. 필수 소재가 빠지면 관련 작업을 보류합니다. 허락 없이 다른 원본, 다운로드, 모델, 그래픽 코드나 전송 경로로 대체하지 않습니다.

출력 확인은 `confirm`으로 실제 검사와 반환 근거를 연결합니다. 전달한 뒤에만 `shown`을 기록합니다. 전편은 확인을 마쳐 `full_ready=true`가 되어야 합니다. 승인에는 사용자의 명확한 결정이 필요합니다. [운영 인계 절차](../skills/film-flow/references/handoff.md)를 참고하세요.

## 함께 읽기

[첫 요청부터 최종본까지](workflow.ko.md) · [제작 단계별 파일](https://github.com/soom-kang/film-me/blob/v1.5.7/docs/workflow.ko.md) · [Workshop CLI와 edit.json](https://github.com/soom-kang/film-me/blob/v1.5.7/workshop/README.ko.md)
