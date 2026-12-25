# Film Flow와 Film Me가 함께 일하는 법

[English](film-me.md) · **한국어** · [문서 목록](README.ko.md) · [첫 화면](../README.ko.md)

**Film Flow는 연출과 작업 절차를 정하고 Film Me는 로컬 제작 도구를 제공합니다.** 감독이 빈 부두를 비추면서 웃음소리를 남기고 싶다고 합니다. Film Me는 두 원본의 시간을 맞추고 연결 구간의 표본과 시각을 돌려줍니다.

## Workshop이 갖춰야 할 기능

영상 프로젝트마다 `workshop/README.md`에 원본을 읽는 방법, 소리를 포함한 재생, 구간 렌더링, 전체 시사본 조립, 승인된 편집의 출력 방법을 적습니다. 감독을 비교하려면 제작자 이름을 가린 시안도 만들 수 있어야 합니다. 필수 도구가 빠졌다면 Run을 시작하지 않습니다. 제작 도중에 임시 도구를 만들어 대신 쓰지 않습니다.

[Film Me](https://github.com/soom-kang/film-me/blob/main/README.ko.md)는 별도의 macOS 프로젝트입니다. 기본 납품물은 대화와 현장음을 담은 한국어 영상입니다. 1920×1080, 30fps, H.264/AAC 형식의 MP4로 출력합니다. 음악과 CapCut 프로젝트, 별도의 세로 영상은 기본 납품 범위에서 제외됩니다. 다른 Workshop은 각자 출력 형식을 정합니다.

## 계약 1.4로 만드는 새 작품

Film Flow와 Film Me v1.4.1은 제작 절차 `v7`, Workshop 계약 `1.4`, 엔진 `6`을 씁니다. 제작 방식은 하나이고 고를 모드는 없습니다. 두 프로젝트가 서로 다른 계약만 지원하면 진행 담당자가 필요한 버전을 알려 줍니다. 이전 방식의 Run을 대신 만들지 않습니다.

사용자는 채팅에서 요청합니다. 진행 담당자는 Film Me의 내부 명령을 사용합니다.

```bash
.venv/bin/python -m workshop start --run ID [--restart OLD] PATH...
.venv/bin/python -m workshop task --run ID --file FILE
```

| 명령 | 하는 일 |
|---|---|
| `start` | 작품을 열고 사용자가 지정한 경로만 읽습니다. `--restart OLD`는 이전 작업이 완료되거나 취소된 작품을 다시 만들 때 씁니다. |
| `task` | 요청과 담당 세션, 역할, 필요한 컷, 지시를 담아 작업을 배정합니다. |

작업자는 [`observe`](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md#observe)로 맡은 원본이나 자기 편집, 관객에게 배정한 시사본 한 판을 살핍니다. [실제로 보고 들을 수 있는 범위](models.ko.md#제작진이-보고-들을-수-있는-범위)는 세션의 도구에 따라 달라집니다. 폴더 전체를 한꺼번에 보내지 않습니다. 편집에 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있습니다. 진행 담당자는 시작할 때 이를 한 번 알리고 답을 기다리지 않습니다. 사용자가 제한한 폴더, 장면, 모델, 외부 전송은 관찰과 배정 전에 반영합니다.

파일 등록, 인물 확인, 전달 승인, 세션 증명은 없습니다. 이 절차를 자동 승인으로 대신하지도 않습니다.

## 얼굴 가림

기본은 촬영한 화면 그대로입니다. 얼굴이 보인다는 이유로 제작을 멈추지 않습니다. 요청한 가림은 그 사람이 나오는 컷마다 `effects` 목록에 저장합니다.

```json
{"type":"face_blur","target":"left_person","start_ms":0,"end_ms":1800}
```

시간은 속도를 조정한 뒤 컷에서 처음 보이는 프레임부터 세며 끝 시각은 포함하지 않습니다. 누구인지 모호하면 위치나 옷차림을 한 번 묻습니다. 추적이 불안하면 감독이 다른 컷이나 구도를 씁니다. **가림은 완성된 영상에 적용됩니다. 작업 중 모델이 보는 자료를 익명으로 만들지는 않습니다.**

## 감독은 어디에서 재료를 고르나요?

[재료 목록](https://github.com/soom-kang/film-me/blob/main/docs/materials.ko.md)에는 편집 방법 일곱 가지와 템플릿 키트가 있고, [프로젝트 가이드 27개](https://github.com/soom-kang/film-me/blob/main/docs/skills.ko.md)도 참고할 수 있습니다. 감독은 고쳐 쓰거나 새로 만들거나 쓰지 않습니다. 두 시안이 같은 조건에서 출발하도록 비교 중인 두 후보와 관객에게는 목록을 알리지 않습니다.

[레퍼런스 10편의 연구](https://github.com/soom-kang/film-me/blob/main/docs/references.ko.md)와 비공개 카드 61장은 선택 자료입니다. 새 작품은 이를 기다리지 않습니다.

## 그래픽과 장면 효과

“어, 불 켜졌다.” 대사에 맞춰 작은 등대를 두 번 깜박이게 해 봅니다. 오프라인 렌더러가 준비됐다고 가정한 예입니다.

1. 영화 전체를 거칠게 이은 뒤 감독이 `gfx/lamp/index.tsx`에서 등대 템플릿을 고치고 렌더를 요청합니다.
2. 코드는 [일회용 오프라인 가상 머신](https://github.com/soom-kang/film-me/blob/main/workshop/renderer/README.ko.md)에서만 실행합니다. TSX는 Remotion으로, HTML은 별도 준비한 HyperFrames로 그립니다. 가상 머신에는 촬영본과 공유 폴더, 호스트 소켓, 네트워크를 연결하지 않습니다.
3. 소리 없는 투명 영상이 돌아오면 감독이 컷 위에 배치합니다. 등대가 미소를 가려서 하늘 쪽으로 옮깁니다.

필수 효과를 만들 수 없으면 해당 구간과 이유를 사용자에게 알립니다. 선택 그래픽은 뺄 수 있습니다. 자막 꾸미기와 화면 분할, 인물 뒤에 글자 넣기처럼 기존 요소를 합성하는 작업은 Workshop에서 처리할 수 있습니다.

## 시사본부터 납품본까지

시안, 구간 영상, 시사본, 납품본은 같은 편집 자료를 씁니다. Workshop은 시사본을 만들 때 원본 버전, 구간과 프레임 시각, 효과, 소리, 자막, 그래픽을 고정합니다. 사용자가 승인하면 그 편집으로 납품본을 출력합니다. 렌더링에 실패하면 완성된 파일을 보존하고 실패한 부분부터 재개합니다.

**실제 제작에서 아직 확인하지 못한 부분**은 Orca 세션의 재생, 가상 머신을 거치는 전체 과정, 투명 그래픽의 가장자리와 한글 글꼴, 군중 속 인물 추적, 렌더링 시간과 메모리 사용량입니다. 위 사례는 절차를 설명하기 위한 예입니다.

[Workshop 명령 안내](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md) · [Film Me 구조](https://github.com/soom-kang/film-me/blob/main/docs/architecture.ko.md)

## 재개 전용 · 계약 1.0~1.3

아래 규칙은 v1.4.0 이전에 시작한 Run을 이어 갈 때만 씁니다. 처음의 스킬, 진행 담당자, 작업 공간, 계약, 모드를 유지합니다. 새 작품에는 적용하지 않습니다.

![사용자가 로컬에서 접근 범위를 정합니다. 감독은 허락받은 사본을 보고 편집안을 넘깁니다. 사용자가 승인한 편집안으로 Workshop이 납품 파일을 만듭니다.](figures/film-me.ko.svg)

[도식 크게 보기](figures/film-me.ko.svg) · [HTML 원본](figures/film-me.ko.html)

계약 1.3 Run의 `run.json`에는 `workflow: "v7"`, `skill_version: "1.3.0"`, `workshop_contract: "1.3"`, `engine: "5"`와 `mode`가 있습니다. 계약 1.0~1.2에는 `mode`가 없습니다. [이전 Run](setup.ko.md#이전-run)을 참고하세요.

- **Protected** · 사용자가 직접 `private/boundary.json`을 관리합니다. 원본과 비공개 기록은 사용자와 로컬 Workshop만 열 수 있습니다. 진행 담당자를 비롯한 모든 모델 세션은 각자 허락받은 자료만 봅니다.
- **Personal** · 진행 담당자가 실제 세션을 확인하고 사용자가 승인한 목록 안에서 `personal bind`와 `personal share`를 씁니다. 공유 환경의 위험은 그대로 남습니다.

Protected에서는 받을 사람마다 [네 단계](https://github.com/soom-kang/film-me/blob/main/workshop/README.ko.md#허락-해제-전달)를 거칩니다.

| 단계 | 정하는 것 |
|---|---|
| `guard packet` | 사용자가 역할과 실제 모델, 세션, 목적을 패킷 하나에 묶습니다. 출력 폴더는 최대 한 곳입니다. |
| `guard grant` | 자료 종류와 원본 버전, 구간, 얼굴과 소리를 정합니다. 얼굴을 보여줘도 목소리는 따로 허락해야 합니다. |
| `guard release` | 허락한 범위 안에서 파일 하나와 해시를 수신자 한 명에게 연결합니다. |
| `guard deliver` | Workshop이 패킷에 사본 하나를 놓습니다. 새 파일을 보내려면 따로 허락해야 합니다. |

로컬 중계 도구나 진행 담당자가 그래픽 요청은 ID로, 그 밖의 작업은 허용된 인자로 전달합니다. Workshop은 ID와 상태, 민감한 정보를 지운 오류만 돌려줍니다. 새 편집본에는 새 권한이 필요합니다. 허락을 철회하면 해당 자료를 쓴 사본과 편집본, 이미 승인한 납품본까지 사용을 보류합니다.

사용자는 `browse`로 재료 목록을 둘러보고 `give`로 골라 보냅니다. 편집 가능한 소스까지 보내려면 `--detail`을 붙입니다. 감독은 받은 자료 안에서 `find`로 검색을 요청합니다. 열람 권한이 있는 사람이 [레퍼런스 연구 기록](https://github.com/soom-kang/film-me/blob/main/docs/getting-started.ko.md#본편-편집-전에-확인할-연구-기록)을 확인할 때까지 본편 편집을 보류합니다.

![감독이 q07로 요청하면 오프라인 렌더러가 j01 작업의 투명 그래픽을 만듭니다. 사용자가 결과를 수락한 뒤 감독이 장면에 넣습니다.](figures/graphics.ko.svg)

[도식 크게 보기](figures/graphics.ko.svg) · [HTML 원본](figures/graphics.ko.html)

1. 감독이 `edit.json`에 그래픽을 정의하고 `requests/q07.json`을 작성합니다. 진행 담당자가 `q07`을 전달합니다.
2. 사용자가 `gfx export`를 실행하면 Workshop이 소스를 고정하고 작업 ID를 부여합니다. 여기서는 `j01`입니다. 사용자가 묶음 파일만 가상 머신으로 옮깁니다.
3. `output.mov`와 `receipt.json`만 가져옵니다. 검정과 흰색 바탕에서 그림을 살펴보고 괜찮으면 `gfx accept`로 수락합니다.
4. 감독이 `job_id`를 넣고 그림을 배치합니다. 그림을 바꾸면 새 요청이 필요하고, 시사본까지 만들었다면 새 편집본도 필요합니다. 새 그림이 보이는 결과물을 다른 세션에 보내려면 사용자가 로컬에서 전체를 본 뒤 직접 허락합니다.

최종 출력할 때 Workshop은 현재 권한을 다시 확인하고 고정한 결과를 씁니다. 2차 승인 뒤 템플릿 저장을 요청할 수 있는 사람은 진행 담당자뿐입니다. 사용자는 별도로 `catalog draft`와 `catalog keep`을 이용해 작품 고유의 정보를 뺀 템플릿을 저장할 수 있습니다. `retire`는 앞으로의 사용을 막습니다. `revoke`는 기존에 해당 자료를 쓴 편집본과 납품본까지 막습니다.
