# 모델이 실제로 보고 들은 범위

[English](observation.md) · **한국어** · [Film Flow](../README.ko.md) · [문서 찾아보기](README.ko.md) · v1.4.1

세션이 실제로 연 이미지, 읽은 텍스트, 허용된 도구를 통해 들은 소리만 기록합니다. 파일이 저장돼 있거나 모델 사양에 오디오 지원이 표시돼 있어도 그 세션이 소리를 들었는지는 알 수 없습니다.

![화면은 특정 순간을 보여 줍니다. 전사와 음량은 간접 근거이며, 소리 자체를 받아야 직접 청취로 기록합니다.](figures/observation.ko.svg)

[크게 보기](figures/observation.ko.svg) · [HTML 원본](figures/observation.ko.html)

## 자료별로 알 수 있는 것

각 `observe` 호출은 하나의 기준 시각(`--source`는 원본 시각, `--edit`는 작업 중인 편집 시각, `--preview`는 전체 시사본 시각)으로 시작은 포함하고 끝은 제외하는 밀리초 구간 `[start, end)`을 최대 30초까지 읽습니다. 화면 기본값은 1 fps(정수 1–24 fps, 호출당 최대 48장)입니다. 12 fps로 5초를 볼 때는 4초와 1초로 나눕니다. 화면과 소리의 허용 범위는 따로 유지합니다. 사용자 대화에서 소리를 제외하면 레벨, 전사, WAV 복사본이 함께 차단됩니다.

| 입력 | 확인할 수 있는 내용 | 확인할 수 없는 내용과 제한 |
|---|---|---|
| 화면 (`picture.frames`) | 반환된 `at_ms`(실제 표본 시각, 사진은 `null`) 시점의 장면 상태와 표본 타이밍(사건 1–2 fps, 짧은 반응 5–12 fps, 빠른 컷은 잠깐 24 fps). | 연속 재생, 프레임 사이 빈 구간, 단일 프레임의 움직임. |
| 소리 레벨 (`--sound`) | 100 ms 단위 `rms_dbfs` 구간별 음량 변화(모든 표본이 0이면 `null`). | 말의 내용, 말투, 음색, 잡음, 겹치는 발화, 믹스. |
| 전사 (`--sound --transcribe`) | 해당 구간의 로컬 한국어 `text`와 `words`(전체 원본 전사 불가). | 무음 여부(빈 `ok` 전사는 무음을 증명하지 않음)와 말투. |
| 직접 청취 (`--sound --audio`) | 기록된 `audio_tool`이 실제 소리를 반환할 때 Scout, Close look, Astra 본편 편집, Astra Audience가 스테레오 WAV로 확인하는 말투, 음색, 잡음, 겹치는 발화, 믹스. | 초기 관찰의 원래 owner, 모든 Pilot, Opus에는 WAV 미제공. |

Astra는 `view_image` 같은 도구로 시간순 이미지와 텍스트를 봅니다. Opus는 직접 청취 없이 `Read`로 개별 이미지를 짧은 구간씩 엽니다. Gemini는 세밀한 탐색, fps, 오디오 트랙을 가정하지 않고 반환된 표본과 소리만 씁니다.

## 빈 구간, 상태 구분과 중단 기준

`picture.status`, `sound.status`와 전사 상태는 `ok`, `not_requested`, `no_stream`, `no_frames`, `no_samples`, `unavailable`, `failed`로 구분합니다. 미요청 옵션, 트랙 없음, 추출 실패, 전사 실패는 무음과 다릅니다. 운영 지시는 배정 범위를 정하고 사용자 대화는 제외 조건과 승인을 정합니다.

- **도구 실패.** 추출에 실패하면 새 관찰 묶음이 생기지 않습니다. 원인을 고친 뒤 같은 배정이 유효할 때 한 번만 다시 시도합니다.
- **필수 근거 부족.** 허용된 다른 구간을 확인합니다. 필수 장면, 효과, 소리 판단의 근거가 없으면 해당 구간과 원인을 알리고 의존 편집의 제출과 채택을 보류한 채 독립된 작업만 이어 갑니다.
- **변경이나 거부.** 입력이나 배정이 바뀌거나 권한 요청이 거부되거나(우회 금지) 연결된 Pilot 상대가 `unknown`이면 즉시 멈추고, Coordinator가 배정을 정리할 때까지 이전 묶음을 보존합니다.
- **다음 단계.** 확인한 표본, 소리를 직접 들었는지, 남은 빈 구간을 사용자 대화에서 시안이나 전체 시사본과 함께 알려 승인을 받습니다.

## 질문 뒤에 늦게 나온 웃음 예시

촬영분이 적고 Director가 아직 없는 작업에서 한 사람이 "이제 갈까?"라고 묻고 상대가 잠시 뒤 웃는 장면을 가정합니다. Coordinator는 WAV 없이 `--sound --transcribe`로 `S001`의 `[10000, 14000)` 구간을 12 fps(최대 48장)로 확인합니다.

`moments.md`의 `pilot_only` 메모는 전사로 읽은 질문, 100 ms `rms_dbfs` 변화, `at_ms` 프레임의 늦은 표정을 구분해 남깁니다. 표본 사이의 움직임과 웃음소리, 말투는 미확인으로 남깁니다. Coordinator가 두 후보에게 같은 자료를 배정하고 사용자가 시안을 보고 판단합니다.

## 함께 읽기

[역할별 모델과 effort](models.ko.md) · [세션별로 열 수 있는 자료](https://github.com/soom-kang/film-me/blob/main/docs/models.ko.md) · [관찰 결과 읽기](https://github.com/soom-kang/film-me/blob/main/docs/observation.ko.md) · [장면 메모 양식](https://github.com/soom-kang/film-me/blob/main/style/MOMENT.ko.md)
