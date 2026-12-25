# Role-based observation implementation plan

> **For agentic workers:** Use superpowers:subagent-driven-development with the approved model assignments. Each item is a separately owned part of the same change.

**Goal:** 감독과 관객이 실제로 받은 영상 표본과 소리 자료로 판단하고 남은 한계를 표시한다.

**Architecture:** Workshop은 요청 범위를 확정한 뒤 해당 구간만 로컬에서 추출한다. Film Flow는 자료를 어떻게 읽고 어떤 판단까지 내릴지 정한다.

**Tech Stack:** Python 3.12, FFmpeg, MLX Whisper, Markdown.

**Spec:** [역할별 영상·소리 관찰](../specs/2026-12-25-role-based-observation-design.md)

## Global Constraints

- workflow v7, 계약 1.4, engine 6에만 적용한다. 1.0~1.3의 재개 조건과 기존 파일, 사용자 결정을 유지한다.
- 실촬영분 접근, 모의 매체, 시험 호출, 채점, 테스트·사전 점검 스크립트, 설치, 업로드, 커밋은 하지 않는다. 프로젝트 지침에 따라 구문과 변경 내역을 검토한다.
- 구현은 Astra 6.3 xhigh, 독립 리뷰는 Gemini Neon xhigh 한 번이다. 산출물과 허용 자료만 리뷰 대상으로 전달한다.

---

### Task 1. 구간 자료 만들기

파일은 Film Me의 `workshop/samples.py`와 필요한 경우 `workshop/library.py`다.

- [x] 기존 `source_input`, `audio_chain`, FFmpeg 실행기와 회전·색 처리 방식을 사용해 다음 호출을 구현한다.

```python
samples.extract(room, path, entry, start_ms, end_ms, *, offset_ms, fps,
                picture, sound, transcribe, audio)
```

- [x] `room`은 이미 있는 빈 임시 폴더, `path`는 확인한 Path다. 원본은 등록 항목 `entry`와 offset 0, 렌더는 None과 파일 시작의 편집 ms를 받는다. 요청은 원본 또는 편집 좌표다. 반환값은 상대 파일명만 포함한 JSON 호환 dict다.
- [x] 실제 PTS를 기준으로 반열린 구간 안의 프레임을 시간순으로 고른다. 밀도와 개수 제한을 지키고 소스보다 많은 프레임을 복제하지 않는다.
- [x] 요청된 소리만 잘라 음량과 선택한 전사, WAV를 만든다. 소리가 없을 때와 전사가 실패했을 때를 구분하고 임시 PCM을 공개하지 않는다.
- [x] 프레임 간격이 다른 원본, 소리가 늦게 시작하는 구간과 소리 미요청의 반환값을 코드로 대조한다.

### Task 2. Workshop 명령과 배정 범위

파일은 Film Me의 `workshop/__main__.py`, `workshop/observe.py`, 필요한 렌더 연결부, `workshop/README.md`와 `workshop/README.ko.md`다.

- [x] 계약 1.4에서만 다음 명령을 연결한다. 기본은 이미지 1 fps, 최대 24 fps다. 길이는 최대 30초, 표본은 최대 48장이다.

```bash
workshop observe --run jeju --task dir-a --source S001 --from-ms 1000 --to-ms 5000 --fps 6 --sound --transcribe
workshop observe --run jeju --task edit-r01 --edit --from-ms 0 --to-ms 2000 --fps 12
workshop observe --run jeju --task viewer --preview --from-ms 0 --to-ms 20000 --sound
```

- [x] 실제 세션과 활성 배정, 원본 판과 화면·소리 구간, 사용자 제한을 대조한다. `--task` 생략은 최초 관찰을 맡은 owner의 원본에 한정한다. `--no-picture`는 소리만, `--audio`는 허용한 소리 사본만 추가한다. 전사와 WAV는 `--sound`를 요구한다.
- [x] `--edit`는 배정 폴더에서 편집한 `range`만, `--preview`는 Audience의 `base`와 같은 최신 채택본만 다룬다. 새 작업인 것처럼 승인하거나 결과를 렌더 완료로 표시하지 않는다.
- [x] Task 1 결과를 쓰기 전에 같은 배정과 입력인지 다시 확인하고 고유한 폴더에 함께 공개한다. 명령 출력과 오류, 재시도 조건을 두 언어로 남긴다.
- [x] 만료, 판 불일치, 금지 구간, 다른 역할과 이전 계약에서 자료가 나오지 않는지 변경 경로를 읽고 대조한다.

### Task 3. 제작진 안내

파일은 Film Flow의 `skills/film-flow/SKILL.md`, `references/{capabilities,stages,directing,handoff}.md`, Film Me의 `AGENTS.md`와 양쪽의 관련 모델·제작 안내다.

- [x] Scout의 표본 탐색, 감독의 컷 전후 확인, Audience의 동일 판 순차 관찰 기준을 적용한다. 모델과 실제 도구가 돌려준 입력을 구분한다.
- [x] 두 후보의 공통 자료, 직접 음성 전달 조건, 불충분한 근거와 필수 조건의 처리, 관객에게 전달하지 않을 정보와 기존 계약의 예외를 설명한다.
- [x] 최초 관찰부터 결과 채택까지 명령·메모·실패 예시가 이어지는지 읽고 CLI의 옵션과 대조한다.

### Task 4. 통합 검토

- [x] 두 저장소에서 변경 파일과 `git diff --check`를 확인한다. 새 파일도 별도로 확인하고 Python 구문을 컴파일한다.
- [x] 공개 가능한 변경과 필요한 기존 계약만 모아 독립된 Gemini Neon xhigh 세션에서 `sharpen-cold-review`를 수행한다. 지적 사항은 근거와 대조하고 수정 후 변경 범위를 다시 읽는다. [독립 리뷰와 수정 기록](../specs/2026-12-25-role-based-observation-review.md)
