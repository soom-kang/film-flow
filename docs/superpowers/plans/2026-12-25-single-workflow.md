# Film Flow 단일 제작 흐름 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal** — 사용자가 지정한 촬영분과 연출 요청으로 바로 시안을 만들고 채팅에서 시안, 전체 시사본, 납품본을 결정한다.

**Architecture** — Film Me가 작품의 계약에 따라 입력과 편집 자료를 구성한다. Film Flow는 작업 배정과 대화를 담당한다. 기존 렌더러를 공유하고 과거 계약의 권한 처리는 재개 경로에 둔다.

**Tech Stack** — Orca, Python Workshop, FFmpeg, FilmVision, 기존 그래픽 VM, Markdown

**Spec** — [승인된 설계](../specs/2026-12-25-single-workflow-design.md)

## Global Constraints

- 두 저장소가 나란히 있는 상위 디렉터리를 기준으로 한다. 아래 Python 파일은 모두 `film-me/workshop/` 아래다. 버전은 제안값 v1.4.0, workflow v7, contract 1.4, engine 6이다.
- 이 문서는 구현 순서만 정한다. 테스트, QA, 사용자 검증, 커밋, 설치, 배포 절차는 포함하지 않는다. 원본은 읽기 전용이며 새 의존성은 없다.
- 정상 경로에서 시작 동의, 목록 확인, 인물 확인, 전달 승인, 세션 증명은 0회다. 추가 비용, 공개 게시, 제작 외 전달, 지정 모델 변경은 명시적인 별도 요청이 있을 때만 수행한다.
- 아래 코드는 도입할 분기와 데이터 구조 예시다. 기존 함수의 주변 코드를 그대로 대체하는 패치가 아니다.

### 1. 생성과 재개 분리

대상은 `core.py`, `__main__.py`, `session.py`다. 이 단계의 출력은 이후 모든 단계가 읽는 계약과 작업 상태다.

- [ ] ENGINES와 CONTRACTS를 확장한다. 새 Run 생성 시 기존 잠금 안에서 계약과 owner, workspace, 작품 키를 한 번 기록한다. 작품 키는 기존 작품을 다시 만들 때 원래 작품의 키 또는 최초 Run ID를 쓴다. 독립된 새 의뢰는 새 ID를 쓴다.

```python
ENGINES["1.4"] = "6"
CONTRACTS["1.4"] = dict(skill_version="1.4.0", workflow="v7",
                        workshop_contract="1.4", engine="6")

def single(fields: dict) -> bool:
    return fields.get("workshop_contract") == "1.4"
```

- [ ] main/current/perform에서 생성은 1.4만 허용한다. declared, verified_fields, contract_fields, keep_contract, creative, modern, making, require_role에서 명시된 1.4를 먼저 분기한다. mode 부재 또는 is_personal의 거짓 값을 분기 기준으로 쓰지 않는다. 1.4에 boundary, personal, role 증명이나 가상 승인 기록을 만들지 않는다.
- [ ] 새 작품은 Orca가 제공한 실제 Coordinator 정보가 gpt-6.3-astra xhigh일 때만 시작한다. 자동으로 알 수 없으면 브리프를 보존하고 필요한 세션을 설명한다. 수동 증명이나 터미널 입력 경로를 열지 않는다.
- [ ] 재개는 원래 owner, workspace, 버전, 계약을 따른다. 1.0~1.2에 mode를 추가하지 않고 1.3은 Protected 또는 Personal을 그대로 쓴다. 그 이전 작품은 기존 환경으로 안내한다. 손상되거나 알 수 없는 계약은 추정하지 않는다.
- [ ] 작품별로 현재 단계, 담당 세션, 요청 ID, 상태, 편집 revision, 사용 컷과 출력 경로를 남긴다. 같은 작품의 대기·진행 중 요청은 다시 연결하고 재발송하지 않는다. 상태 불명은 보류한다. 기존 요청이 완료 또는 취소됐고 사용자가 새 제작을 요청했으면 새 ID에 지정 원본 경로와 연출 메모만 가져온다. 별도 작품의 폴더 중복은 허용한다.

- [ ] 요청을 보낼 때 요청 ID에 사용한 파일별 source_revision, 작업에 필요한 컷별 편집 revision과 담당자를 연결한다. 재연결과 결과 반영 시 같은 잠금 안에서 현재 요청 ID와 이 값들이 모두 같을 때만 이어받는다. 달라지면 기존 요청을 만료로 표시하고 늦게 온 결과를 편집·캐시·승인에 반영하지 않는다. 기존 실행이 완료되거나 취소된 뒤 변경된 작업만 새 요청 ID로 배정한다. 상태 불명이면 중복 배정하지 않는다. 추가 비용이 드는 재배정은 별도 결정에 따른다.

### 2. 지정한 촬영분을 자동으로 열기

대상은 `__main__.py`, `library.py`다. Coordinator가 첫 제작 요청에서 받은 경로를 전달한다.

- [ ] 1.4의 내부 입력 동작을 `open_inputs(run, paths: list[str]) -> dict`로 묶는다. expand로 지정 범위의 파일만 찾고 describe에서 트랙, 길이, 방향 정보를 필요한 시점에 얻는다. 기존 경로 제한을 지키고 외부 링크를 따라가지 않는다. 사용자에게 personal start, ingest, 식별자나 버전 입력을 요구하지 않는다.
- [ ] register와 ingest의 경로 해석을 재사용하되 전체 해시 계산, 보류 및 승인 절차와 분리한다. load_book과 source_path가 읽는 편집용 항목에 안정적인 내부 ID와 파일 변경 단서를 둔다.

```python
def source_revision(path):
    info = path.stat()
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns)
```

- [ ] 재개 및 실제 읽기 시 변경 단서가 달라지면 해당 파일에 의존하는 프레임 시각, 효과, 캐시, 출력과 그 이후 결정만 만료시킨다. 새 내용에 옛 가림 좌표를 사용하지 않는다. 같은 메타데이터로 교체된 파일까지 탐지한다고 보장하지 않는다.
- [ ] 경로가 모호하거나 읽을 수 없으면 해당 경로만 묻는다. 미지원·손상 파일은 제외하고 수량을 안내한다. 필수 장면 누락 또는 가용 자료 0건이면 대체 자료를 요청한다.

### 3. 제작진에게 작업을 바로 배정하기

대상은 `__main__.py`, `adopt.py`, `guard.py`, `personal.py`와 `film-flow/skills/film-flow/references/handoff.md`다.

- [ ] 새 계약에서 adopt.note와 작업 배정의 입력은 요청 ID, 담당 세션, 역할, 필요한 컷 참조와 작업 지시로 한정한다. 기존 guard 및 personal의 허가 발급, packet_views, 전달 장부와 철회 절차는 과거 계약에서만 호출한다. 사용자 승인 값을 자동 생성하지 않는다.
- [ ] 시작 시 “편집에 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있습니다.”라고 한 번 안내하고 바로 진행한다. 금지한 장면·모델·외부 전송은 배정 전에 제외한다. 필요한 구간의 영상, 프록시, 소리와 대사만 제공한다. 폴더 전체를 일괄 전송하지 않는다.

```text
허용된 담당자 → 기존 요청이 있으면 연결, 없으면 작업 배정
사용 불가한 Scout / Close look / Audience → 생략 후 진행
필수 감독 사용 불가 → 가능한 로컬 준비까지 진행 후 제약 설명
```

- [ ] 기본 감독 후보는 Astra 6.3 xhigh와 Claude Opus 5.6 xhigh다. 미지정이면 동일 사건으로 익명 시안 두 편을 만들고 지정했으면 한 편을 만든다. 미지정 비교에서 한 후보만 가능하면 로컬 준비 후 멈추고 가능한 감독 한 명으로 진행할지 묻는다. 사용자가 이미 그 감독을 지정했다면 묻지 않는다. 두 후보 모두 불가능하면 자동 대체하지 않는다. 선택 후에는 같은 감독 세션을 유지한다.

v7 역할 표를 적용한다. 아래는 구현 시점의 기준값이다.

| 역할 | 모델 | effort |
|---|---|---|
| Coordinator, Astra 감독 | gpt-6.3-astra | xhigh |
| Opus 감독 | claude-opus-5-6 | xhigh |
| 대량 촬영분 Scout | gemini-helium | medium |
| Scout의 미결 구간 Close look | gemini-4-neon | high |
| Astra 감독의 Audience | claude-opus-5-6 | high |
| Opus 감독의 Audience | gpt-6.3-astra | high |
| 코덱·렌더 오류 조언 | gpt-6.2-sol | medium |

### 4. 컷의 시각과 얼굴 가림 분리

대상은 `sight.py`, `bridge.py`, `edit.py`, `orientation.py`, `protected.py`다.

- [ ] sight.look의 시각 추출을 bridge.stamps 기반의 독립 경로로 분리한다. 얼굴 분석을 호출하지 않고 원본 시간축의 PTS와 time base를 유지한다. 가변 프레임률은 평균 FPS로 환산하지 않는다. 정지 화면은 편집에 지정한 표시 시간을 따른다.
- [ ] edit.settle과 timeline, protected.write_frames에서 같은 시각 자료를 읽는다. 본 컷, 오버레이, 정지 화면에 모두 적용한다. 1.4는 guard.tracks.pts, guard.require 및 전체 orientation.decided에 의존하지 않는다. 선택 컷은 회전 메타데이터와 명시한 회전을 반영한다.
- [ ] 가림은 편집 revision별 컷 효과로 저장한다. 시간은 속도 조정 후 컷의 첫 표시 프레임을 0ms로 삼는다. 원본 10초에서 시작하는 정속 컷의 [0, 1800) 구간은 원본 10초 이상 11.8초 미만에 해당한다. 속도가 바뀌면 timeline의 출력 시각과 원본 PTS 대응을 따른다. 좌표는 회전 후 크롭 전 화면의 정규화 좌표다.

```json
{"cut":"c7","effects":[{"type":"face_blur","target":"left_person","start_ms":0,"end_ms":1800}]}
```

- [ ] 기본 effects는 빈 배열이다. 요청한 구간에서만 추적하고 합성 시 크롭과 확대를 함께 반영한다. 대상이 모호하면 위치나 옷차림을 한 번 묻는다. 추적이 불안하면 대체 컷이나 구도를 쓴다. 필수 컷을 살릴 방법이 없을 때만 선택을 요청한다. 일반 영상의 얼굴 노출은 제작 중단 사유가 아니다.

### 5. 동일한 편집으로 시사본과 최종본 출력

대상은 `protected.py`, `edit.py`, `gfx.py`, `catalog.py`, `kept.py`, `compose.py`, `render.py`다.

- [ ] protected.bind, confine, authorize, prepare에서 계약별로 편집 자료를 준비한다. 1.4에서는 지정한 원본 참조와 컷 효과를 직접 연결한다. 사본 해제, grant, 전수 방향 판정과 sharpen 절차를 거치지 않는다. 구버전 render 경로로 우회하지 않는다.
- [ ] 자막, 타이틀, 그래픽, 합성에 사용하는 자산과 작업 참조도 1.4에서 직접 해석한다. 등록 승인이나 가상 허가 없이 기존 오프라인 VM과 파일 경계를 유지한다.
- [ ] preview, render_range, neutral과 master가 같은 편집 자료를 사용하게 한다. freeze에서 원본 revision, 선택 구간과 PTS, 효과, 오디오, 자막과 그래픽을 고정하고 thaw/revive에서 복원한다. 캐시 구분값에는 출력 조건도 포함한다.

```text
시안 선택 → 담당 감독과 방향 저장 → 전체 시사본
수정 요청 → 영향받은 컷과 합성 갱신 → 수정 시사본
시사본 승인 → 승인한 revision으로 새 파일 출력 → 납품본 수락 → 완료
```

- [ ] 렌더 실패 시 기존 성공 파일과 편집을 보존하고 실패한 작업부터 재개한다. 변경된 자료가 시안에 쓰였으면 해당 시안부터, 본편에만 쓰였으면 시사본부터 다시 보여 준다. 공개 게시와 외부 전달은 자동으로 이어지지 않는다.

### 6. 새 흐름을 기본 안내로 전환

- [ ] `film-flow/skills/film-flow/SKILL.md`와 같은 폴더의 `references/{capabilities,handoff,stages,directing}.md`에서 생성과 재개를 분리한다. v7 역할 표를 유지한다. 새 제작에서 모드 질문, 수동 세션 증거, 전달 허락, 필수 참고작 조사, 시청 증명과 기술 검사표를 제거한다. Audience 의견은 선택적인 연출 참고로만 사용한다.
- [ ] `film-me/AGENTS.md`, `film-me/workshop/README.md`, `film-me/workshop/README.ko.md`와 양쪽 저장소의 `README.md`, `README.ko.md`에 동일한 생성·재개 예시를 사용한다. 기존 버전 안내에는 재개 전용임을 표시한다. 두 구성요소가 서로 다른 계약만 지원하면 기존 모드로 자동 생성하지 않고 필요한 버전을 알린다.
- [ ] 감독 미지정이고 두 후보가 모두 가능한 신규 작품의 첫 응답 예시는 다음과 같다.

> 지정한 폴더에서 두 감독이 같은 장면으로 시안을 만듭니다. 요청하신 얼굴 가림과 현장음을 반영하겠습니다. 편집에 필요한 장면과 소리가 제작 모델 제공사에 전달될 수 있습니다. 시안 두 편이 준비되면 보여 드리겠습니다.

기존 작품의 “이어서 해 줘”는 기존 계약으로 연결한다. “같은 촬영분으로 새로 만들어 줘”는 1단계의 중복 실행 규칙에 따라 새 작품으로 시작한다. 이 계획을 저장하는 것만으로는 현재 작품이나 전역 스킬이 바뀌지 않는다.
