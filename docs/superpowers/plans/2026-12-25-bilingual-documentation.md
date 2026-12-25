# Film Flow & Film Me Documentation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 두 저장소의 현행 안내서를 영문 기본, 한국어 병기로 다시 쓰고 독자가 각 주제의 그림에서 결정을 따라갈 수 있게 한다.

**Architecture:** Film Flow가 역할과 연출을, Film Me가 로컬 실행과 파일을 설명한다. README와 색인은 사용 안내, 개념, 기술 참조, 운영의 네 경로로 연결한다.

**Tech Stack:** Markdown, HTML, SVG, diagram-design, Gemini Neon xhigh, Astra 6.3 xhigh, sharpen-cold-review, write-me

**Spec:** [승인된 상세 설계](../specs/2026-12-25-bilingual-documentation-design.md)

## Global Constraints

- Film Flow 1d5f071, Film Me ef65c21. Skill 1.4.1, workflow v7, contract 1.4, engine 6. 새 작품에 mode가 없다.
- 설계 4절의 37쌍을 단위로 한다. 영문 `.md` 옆에 `.ko.md`를 둔다. 25쌍은 다시 쓰고 12쌍은 추가한다. 코드와 계약에서 요구하는 식별자 및 기존 앵커를 보존한다.
- 각 행의 두 언어별로 해당 저장소 `docs/figures/`에 같은 이름의 HTML과 SVG를 둔다. 960 × 600 또는 1280 × 720, 4 px 격자, 노드 9개, 선 12개, 강조·주석 각 2개 이내다. 배경 #faf6ed, 글자 #163f35, 강조 #a23f2b를 쓴다.
- 외부 집필에는 공개 버전 자료와 집필 요건만 전달한다. 실제 촬영물과 개인 자료, 기존 작업 기록, 키, 로컬 설정은 제외한다. 저장소의 제품 코드, 설치·배포 Skill, 역사 기록과 전역 설정을 변경하지 않는다.
- 기존 사용자 작업과 설계서를 보존한다. 제품 실행·설치·추가 결제·게시·커밋·푸시 없이 문서와 그림을 검토한다.

## File map

| ID | 저장소 | 작업 | 영문 경로 | 그림 파일명 기본형 |
|---|---|---|---|---|
| FN01 | film-flow | 재작성 | `README.md` | `overview` |
| FN02 | film-flow | 재작성 | `docs/README.md` | `guide` |
| F01 | film-flow | 재작성 | `docs/architecture.md` | `architecture` |
| F02 | film-flow | 재작성 | `docs/film-me.md` | `film-me` |
| F03 | film-flow | 재작성 | `docs/workflow.md` | `workflow` |
| F04 | film-flow | 재작성 | `docs/models.md` | `models` |
| F05 | film-flow | 추가 | `docs/observation.md` | `observation` |
| F06 | film-flow | 재작성 | `docs/directing.md` | `directing` |
| F07 | film-flow | 재작성 | `docs/orchestration.md` | `orchestration` |
| F08 | film-flow | 재작성 | `docs/production.md` | `production` |
| F09 | film-flow | 추가 | `docs/skills.md` | `skills` |
| F10 | film-flow | 재작성 | `docs/setup.md` | `setup` |
| F11 | film-flow | 추가 | `docs/recovery.md` | `recovery` |
| MN01 | film-me | 재작성 | `README.md` | `overview` |
| MN02 | film-me | 재작성 | `docs/README.md` | `guide` |
| M01 | film-me | 재작성 | `docs/workflow.md` | `workflow` |
| M02 | film-me | 재작성 | `docs/getting-started.md` | `getting-started` |
| M03 | film-me | 재작성 | `docs/architecture.md` | `architecture` |
| M04 | film-me | 추가 | `docs/ingest.md` | `ingest` |
| M05 | film-me | 추가 | `docs/observation.md` | `observation` |
| M06 | film-me | 추가 | `docs/editing.md` | `editing` |
| M07 | film-me | 추가 | `docs/face-blur.md` | `face-blur` |
| M08 | film-me | 추가 | `docs/graphics.md` | `graphics` |
| M09 | film-me | 재작성 | `workshop/renderer/README.md` | `render` |
| M10 | film-me | 재작성 | `docs/skills.md` | `skills` |
| M11 | film-me | 추가 | `docs/engines.md` | `engines` |
| M12 | film-me | 재작성 | `docs/creative-direction.md` | `creative-direction` |
| M13 | film-me | 재작성 | `docs/delivery.md` | `delivery` |
| M14 | film-me | 재작성 | `docs/workspace.md` | `workspace` |
| M15 | film-me | 추가 | `docs/privacy.md` | `privacy` |
| M16 | film-me | 재작성 | `workshop/README.md` | `engine` |
| M17 | film-me | 추가 | `docs/recovery.md` | `recovery` |
| S01 | film-me | 재작성 | `docs/models.md` | `models` |
| S02 | film-me | 재작성 | `docs/materials.md` | `materials` |
| S03 | film-me | 재작성 | `docs/references.md` | `references` |
| S04 | film-me | 재작성 | `style/MOMENT.md` | `moment` |
| S05 | film-me | 추가 | `docs/legacy.md` | `legacy` |

## 페이지별 작업 절차

각 작업 묶음에서 아래 절차를 문서 한 쌍씩 적용한다. 입력은 위 경로, 해당 역할과 공개 근거다. 출력은 언어별 본문·HTML·SVG와 검토 결과다.

1. 해당 태그에서 동작과 제약을 확인한다. 지정한 질문, 근거, 사례를 Gemini Neon xhigh 세션에 전달해 두 언어의 원고와 그림 문구를 받는다. 명세는 계약 단위로 나눈 다음 한 페이지에 합친다.
2. 그림에 필요한 관계를 설계 4절에 맞게 선택한다. HTML에 편집 가능한 SVG, 제목, 설명을 넣고 본문과 언어를 맞춘다. 그림이 없는 표지나 색인은 완료로 세지 않는다.
3. 설치된 diagram-design에서 각 HTML에 대해 아래 명령을 실행한다. 예시는 Film Flow의 영문 첫 화면이다. 지정한 파일과 언어에 맞게 경로를 바꾼다.

```sh
page="$PWD/docs/figures/overview"
preview_dir="$(mktemp -d)"
cd "$HOME/.agents/skills/diagram-design"
python3 scripts/self_check.py "$page.html"
python3 scripts/verify_geometry.py "$page.html"
python3 scripts/export_png.py "$page.html" "$preview_dir/overview.png" 1
python3 scripts/export_svg.py "$page.html" "$page.svg"
```

4. 두 검사에서 남은 지적이 없어야 한다. 실제 크기에서 잘린 글자, 라벨과 연결선, 대비를 보고 고친다. 렌더링 도구가 없으면 확인하지 못한 범위를 기록한다.
5. 언어별로 별도 Astra 6.3 xhigh 세션에 해당 페이지와 해당 그림만 제공한다. sharpen-cold-review 이해도 검토 결과와 누락된 조건을 기록한다. 검토자가 근거 코드를 읽지 않도록 한다.
6. 근거와 검토 결과를 대조해 두 언어를 함께 수정한다. write-me로 한국어를 다듬고 수치, 조건, 링크를 영문과 맞춘다. 행동이나 판단이 달라진 페이지는 변경한 지점을 독립 재검토한다.

---

### Task 1. 원본 계약과 모델 배정

대상 문서는 F03 · F04 · F05 · F06 · F07 · F08 · F11이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] skills/film-flow/SKILL.md 및 references/{stages,capabilities,handoff,directing}.md에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. 한 사건을 찾은 뒤 양쪽 후보를 연결한다. 12 fps로 5초면 4초와 1초로 나눈다. unknown에서는 다시 보내지 않는다.

### Task 2. 제품 경계와 설치

대상 문서는 F01 · F02 · F09 · F10이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] Skill 패키지의 파일 7개, 설치 안내, 운영 Skill과 Workshop 1.4 지원 범위에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. 호환 Workshop으로 연결하고, 필수 격리를 보장하지 못하면 시작을 중단한다.

### Task 3. Workshop 명세와 렌더러

대상 문서는 M16 · M09이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] workshop/README.md, __main__.py, production.py, observe.py, edit.py, gfx.py, renderer/worker.mjs에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. 기존 명령 예제와 필드, 오류, 계약별 권한, 참조 앵커를 대조한다. VM이 없을 때 호스트에서 실행하지 않는다.

### Task 4. 원본부터 결과물까지

대상 문서는 M01 · M02 · M03 · M04 · M05 · M06 · M07 · M08 · M12 · M13이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] AGENTS.md, Workshop 명세, samples.py, blur.py, compose.py, render.py에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. S001의 10–14초를 편집본 2–6초에 대응한다. 수정과 출력 재시도의 차이를 확인한다.

### Task 5. 도구와 연출 자료

대상 문서는 M10 · M11 · S01 · S02 · S03 · S04이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] workshop/skill-index.json, catalog.py, skills-lock.json, pyproject.toml, renderer/package.json에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. 5 + 7 + 3 + 12개 항목을 원문과 대조한다. ffmpeg 지침과 실행 파일을 구별하고 전사만으로 청취를 주장하지 않는다.

### Task 6. 운영과 재개

대상 문서는 M14 · M15 · M17 · S05이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] AGENTS.md, Workshop 명세, session.py, adopt.py, protected.py에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. 1.4.0 작업의 기존 버전을 유지한다. 1.0–1.3의 재개 규칙이 신규 작품에 섞이지 않도록 한다.

### Task 7. 두 저장소의 홈과 색인

대상 문서는 FN01 · FN02 · MN01 · MN02이다. 위 파일 표와 설계 4절을 함께 사용한다.

- [x] 위에서 확정한 주제 경로 33개와 언어별 그림, 승인 설계 3–4절에서 필요한 규칙과 예외를 확인한다.
- [x] 페이지별 작업 절차에 따라 본문, 그림과 링크를 완성한다.
- [x] 독자 관점에서 확인한다. 루트와 색인에서 모두 로컬 주제 전체에 직접 도달한다. 네 가지 독자 경로에서 상대 저장소로 이동해도 언어가 유지된다.

### Task 8. 최종 인수 확인

- [x] 두 저장소의 언어별 파일 74개와 그림 74개 이상에서 본문, 짝 문서, 로컬 링크, 호환 앵커를 확인한다. 원격 main을 가리키는 상대 저장소 링크는 작업 트리와 대조한다.
- [x] 설계 10절의 독자 사례 6개에서 정상 경로와 중단 조건을 확인하고 문서별 작성·검토·윤문 상태와 미확인 범위를 남긴다.
- [x] 두 프로젝트에서 `git diff --check`, `git diff --stat`, `git status --short`로 새 파일과 기존 변경을 확인한다. 지정 밖 변경이 없어야 한다.

## 구현 및 검토 기록

2026-12-25 기준으로 `film-flow`의 13쌍과 `film-me`의 24쌍을 완료했다. 25쌍은 기존 경로에서 본문을 다시 썼고 12쌍은 새로 만들었다. 공개 문서 74개와 전용 SVG 74개, 편집 가능한 HTML 원본 74개가 대상이다. 승인 설계서는 변경하지 않았다.

### 집필과 독립 검토

- 전체 행의 영문과 한국어 초안, 그림 문구를 Gemini Neon(`gemini-4-neon-xhigh`, effort `xhigh`)으로 작성했다. 긴 Workshop 명세는 계약과 기능별로 집필한 뒤 같은 언어의 전체 명세로 합쳤다.
- Astra 6.3(`gpt-6.3-astra`, effort `xhigh`)이 `sharpen-cold-review`의 `comprehension` 방식으로 언어별 페이지를 독립 검토했다. 각 세션은 해당 언어의 문서 전체와 그림, 독자와 확인 질문을 받았다. 다른 페이지, 반대 언어판, 구현 코드, 집필 과정은 제공하지 않았다.
- 1차 검토 74건 중 59건이 `self_contained`, 15건이 `gaps_present`였다. 지적된 문서와 추가로 조건을 명확히 한 문서 14쌍을 두 언어 모두 새 세션에서 재검토했다. 수정이 더 필요했던 중간 판정을 포함해 후속 검토는 38건이다. 마지막 28건은 각각 지정한 수정 범위에서 `self_contained`였다.
- 수정할 때 구현과 배포 Skill을 대조했다. 한국어 문장은 `write-me` 기준으로 다듬고 영문과 사례, 조건, 수치, 명령을 맞췄다. 문서 이해도 판정은 실제 Run이나 배포 환경의 검증 결과를 뜻하지 않는다.

아래 표의 영문과 한국어 열은 각각 1차부터 마지막까지의 판정을 순서대로 기록한다. **통과**는 `self_contained`, **보완**은 `gaps_present`다. 화살표 뒤는 해당 수정과 직접 관련된 범위에 한정한다. 모든 행에서 두 언어의 집필과 윤문, 링크와 그림 확인을 마쳤다.

| ID | English | 한국어 | 대조하거나 바로잡은 내용 |
|---|---|---|---|
| FN01 | 통과 | 통과 | 첫 요청과 세 번의 결정을 구분하고 기존 설치 앵커에서 준비 안내로 연결했다. |
| FN02 | 보완 → 통과 | 보완 → 통과 | 네 가지 경로의 첫 문서를 그림과 맞추고 수정과 재개, Workshop의 직접 링크를 보강했다. |
| F01 | 통과 | 통과 | 패키지 파일 7개와 Orca의 세션 분리, 파일시스템 제한을 구분했다. |
| F02 | 통과 | 통과 | 모델의 배정 범위와 Workshop의 채택 결과를 한 장면으로 연결했다. |
| F03 | 통과 | 통과 | 9단계와 결정 3회를 대응시키고 후보 배정 전후의 관찰 주체를 구별했다. |
| F04 | 통과 | 통과 | 모델 8행을 원문과 맞추고 두 감독과 Audience의 조합을 그림에 남겼다. |
| F05 | 통과 | 통과 | 전사, 음량, 프레임과 실제 청취가 뒷받침하는 범위를 나눴다. |
| F06 | 통과 | 통과 | 두 시안의 작성자를 고정된 익명 사본 이름으로 오해하지 않게 했다. |
| F07 | 통과 | 통과 | 중복 전송을 막는 신호와 결과 채택 순서를 표시하고 글자 아래 점선을 정리했다. |
| F08 | 보완 → 통과 → 통과 | 보완 → 통과 → 통과 | 방향 변경과 단일 컷 수정, 출력 재시도를 구분했다. Workshop이 채택 여부를 반환한다. |
| F09 | 통과 → 통과 → 통과 | 보완 → 통과 → 통과 | 두 Coordinator 기록의 일치 조건과 Run 생성 후 Brief 저장 순서를 확인했다. |
| F10 | 통과 → 보완 → 통과 | 보완 → 보완 → 통과 | 이전 Run이 남은 상태와 미결 요청을 구별하고 그림에 중단 분기를 추가했다. |
| F11 | 통과 → 통과 | 보완 → 통과 | Skill 1.4.0과 1.4.1을 각각 원래 버전으로 재개하는 조건을 명시했다. |
| MN01 | 통과 → 통과 | 통과 → 통과 | 준비 환경과 채팅 요청, 단일 감독의 출력 경로와 비교용 사본을 분리했다. |
| MN02 | 통과 → 보완 → 통과 | 보완 → 보완 → 통과 | 빠른 찾기와 운영 경로에서 계약 1.4와 1.0~1.3을 서로 다른 문서로 연결했다. |
| M01 | 통과 → 통과 | 보완 → 통과 | 그림의 파일 네 개를 제작 단계 3·4·6·9에 맞췄다. 원본 목록과 관찰 자료 경로를 구별했다. |
| M02 | 통과 → 보완 → 통과 | 통과 → 보완 → 통과 | 캐시 준비 기기와 제작용 Mac, 환경을 준비하는 관리자와 채팅 사용자를 구분했다. |
| M03 | 통과 | 통과 | 원본 조회, 기록, 출력 모듈에 저장 위치를 표시했다. |
| M04 | 통과 | 통과 | 원본 버전 변경과 읽기 실패, 제외 수, 입력 경로 확인 절차를 구분했다. |
| M05 | 통과 | 통과 | 48장 제한을 반영한 분할 요청과 반환된 경로를 설명했다. |
| M06 | 보완 → 통과 | 통과 → 통과 | 두 원본의 컷 경계와 자막의 발화 종료 시점, 편집 시간축을 바로잡았다. |
| M07 | 보완 → 통과 | 통과 → 통과 | 직접 좌표를 넣는 경우와 자동 추적 경로를 분리하고 첫 프레임의 가림 범위를 확인했다. |
| M08 | 통과 | 통과 | 그래픽과 글자, 최종 마스크가 겹치는 순서를 정리했다. |
| M09 | 보완 → 통과 | 보완 → 통과 | 요청 번호와 발급된 작업 번호를 구분하고 묶음과 반환 위치를 명시했다. |
| M10 | 통과 | 통과 | Skill 27개의 역할과 사용 조건을 확인하고 개별 원문 링크와 엔진별 목차를 달았다. |
| M11 | 통과 → 통과 | 통과 → 통과 | 로컬 재생 구현과 기존 추적 보호의 적용 계약, VM 도구의 역할을 구분했다. |
| M12 | 통과 | 통과 | 같은 질문 뒤에 바로 자르는 선택과 표정을 기다리는 선택을 비교했다. |
| M13 | 통과 | 통과 | 새 편집본과 새 출력 시도의 차이, 최종 파일 경로를 설명했다. |
| M14 | 통과 | 통과 | 작업 폴더와 원본 목록, owner 및 작업자의 관찰 자료가 있는 곳을 구분했다. |
| M15 | 통과 | 통과 | 원본 보관, 허용된 표본 전송, 제외할 음향을 그림과 본문에 맞췄다. |
| M16 | 보완 → 통과 | 보완 → 통과 | 명령·옵션·필드·오류를 대조했다. 보호 JSON과 그래픽 재사용, 지명 입력, 원본 복구 및 clock의 계약 범위를 수정했다. |
| M17 | 통과 | 통과 | 원본 변경, 미확인 요청과 렌더 실패별로 보존할 결과를 구분했다. |
| S01 | 통과 | 통과 | 세션 도구가 실제 반환한 자료와 모델별 청취 한계를 명시했다. |
| S02 | 통과 | 통과 | 일곱 가지 편집 기법을 선택하거나 생략하는 예를 넣었다. |
| S03 | 통과 | 통과 | 참고 카드에서 관찰과 해석을 분리하고 판본이 바뀔 때의 조건을 적었다. |
| S04 | 통과 | 통과 | 빈 양식과 사건 예시에 원본 시각, 근거, 공백과 다음 작성자를 표시했다. |
| S05 | 통과 | 통과 | 기존 계약별 모드, 재개 가능 조건과 중단 기준을 구분했다. |

### 독자 경로 확인

각 사례는 두 언어의 README와 해당 안내서, 명세를 따라가며 확인했다.

| 질문 | 문서 | 확인한 답 |
|---|---|---|
| Skill만 설치한 경우 무엇을 더 준비할까? | FN01 · F01 · F02 · F10 · M02 | Film Flow는 연출과 인계를 정한다. 실제 제작에는 호환 Workshop과 준비된 환경이 필요하다. |
| 적은 촬영분으로 두 시안을 어떻게 비교할까? | F03 · F04 · F06 · M01 · S04 | Coordinator가 한 사건을 `pilot_only`로 기록한다. 중립 자료로 두 후보를 배정하고 두 배정이 연결된 뒤 후보가 관찰한다. 선택한 세션을 유지하고 시안, 전체 시사본, 최종 파일을 결정한다. |
| 1 fps 화면과 전사만 있으면 무엇을 보고할까? | F05 · S01 · M05 · S04 | 확인한 화면과 전사, 표본 사이의 공백을 나눈다. 직접 청취로 기록하지 않는다. 필수 판단에 근거가 부족하면 그 부분의 제출과 채택을 보류한다. |
| 직접 청취 도구나 렌더 VM이 없으면 어떻게 할까? | F05 · M08 · M09 · M11 | Opus에는 WAV를 주지 않는다. 새 그래픽 코드가 필수이면 오프라인 VM을 준비할 때까지 멈춘다. 호스트에서 실행하지 않는다. |
| 이전 계약이나 `unknown` 요청을 만나면 어디로 갈까? | F07 · F11 · M14 · M17 · S05 | 확인하기 전에는 재전송하지 않는다. 계약 1.4에 속한 Skill 1.4.0과 1.4.1은 각각 원래 버전을 유지한다. 계약 1.0~1.3은 재개 전용 경로를 따른다. |
| 한국어로 자막 설정을 찾을 수 있을까? | MN01 · M10 · M11 · M06 · M16 | `remotion-captions`는 Workshop 자막 지침이다. `cue`에서 발화와 편집 시각을 확인하고 음소거 여부를 확인한 뒤 자막 필드를 작성한다. |

### 정적 확인과 한계

- 9단계, 세 결정, 모델 8행과 운영 Skill 세 개를 배포 Skill에 대조했다. 프로젝트 Skill 27개의 원문 경로, Claude 상대 링크와 외부 출처 잠금 20개를 확인했다. `engine` 값별 개수는 `workshop` 5, `remotion` 7, `hyperframes` 3, `none` 12다.
- Workshop의 이전 명세에 있던 고유 옵션 62개와 주석을 제외한 서로 다른 `workshop` 명령 예시 78개가 두 언어 모두에 남아 있다. 인라인 식별자와 기존 절 앵커도 비교했다. 표본 제한은 12 fps에서 4초가 48장이고 5초는 4초와 1초로 나눠야 한다. 1배속에서 원본 10~14초는 편집본 2~6초에 대응한다.
- 공개 문서에서 로컬 경로, 절 링크, 그림과 상대 저장소 문서 참조를 합쳐 1,179건 확인했다. 이 중 `blob/main` 경로 142건은 두 작업 트리의 대응 파일을 기준으로 확인했다. 언어 전환과 루트·색인의 직접 링크도 확인했다. 원격 사이트의 공개 상태나 다운로드 응답은 확인하지 않았다.
- `diagram-design`의 `self_check.py`, `verify_geometry.py`, `export_svg.py`와 `export_png.py`를 사용했다. 960 × 600 그림 58개와 1280 × 720 그림 16개의 최종 검사에서 남은 지적은 0건이다. 초기 인계 그림에서 점선을 가리려던 상자가 너무 좁아 검사에 실패했다. 글자 위치에서 선을 끊고 다시 검사했다. 로컬 Chrome에서 원본 크기와 본문 폭 832 px의 표시를 확인했다. SVG의 제목과 설명, 접근성 속성, HTML의 외부 자원 의존 여부도 확인했다.
- 두 저장소에서 `git diff --check`, `git diff --stat`, `git status --short -uall`로 기존 변경과 문서 범위를 대조했다. 시작 당시 Film Flow에는 미추적 승인 설계서 한 개만 있었고 Film Me 작업 트리는 깨끗했다. 변경은 위 222개 문서·그림 파일과 이 계획서로 한정했다.
- 실제 제작 Run, 미디어 처리, 새 Mac의 설치, 실계정 세션의 영상·소리 접근, 오프라인 VM 렌더는 실행하지 않았다. 제품 코드나 배포 설정 변경이 없어 제품 빌드와 실행 테스트는 수행하지 않았다. 커밋, 푸시, 릴리스, 전역 설치는 하지 않았다.
