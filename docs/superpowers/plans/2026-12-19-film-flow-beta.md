# Film Flow beta Implementation Plan

**Goal** 6개 결함을 고치고 0.3.0-beta.1 설치 파일을 만든다.

**Architecture** 기존 Python 상태 전이와 FFmpeg 직접 렌더 경로를 확장한다. 베타 설정은 산출물 내부에만 적용한다.

**Tech Stack** Python 3.14, FFmpeg, unittest, 기존 macOS arm64 lock.

**Spec** [승인된 B안](../specs/2026-12-19-film-flow-beta-design.md)

## Global Constraints

컷 검출기 유지, 신규 의존성·커밋·설치·외부 전송 없음. 아래 모듈은 skills/film-flow/scripts 아래에 있다.

- [x] F2/F3. tests/test_v6_state.py, test_v6_delivery.py, test_v6_integration.py에서 잘못된 키와 보호 삭제, SRT 교체를 거절한다. v6_state.py, coordinator_v6.py, check_render_v6.py, delivery_manifest.py에서 계획 digest와 실제 검수 해시를 비교한다.
- [x] F4. tests/test_v6_render.py에서 두 원본과 회전 입력을 렌더한다. scene_render.py와 sampling.py에서 표시 방향과 원본별 시간축을 맞춘다.
- [x] F1/F5/C1. tests/test_v6_pair.py와 test_v6_modes.py에서 분수 FPS 이동과 연결부 복제, 다른 모델을 확인한다. scene_pair.py의 verify_applied와 coordinator_v6.py의 assignments에서 검사한다.
- [x] scripts/package.py 베타 경로와 references/stages.md를 갱신한다. ZIP을 별도 위치에서 풀고 두 모드, legacy, manifest 및 preflight를 검사한다.

각 변경 전후에 해당 모듈을 아래 명령으로 확인한다.

```sh
PYTHONPATH=tests:skills/film-flow/scripts dist/v6-env/bin/python -B -m unittest test_v6_state test_v6_delivery test_v6_integration test_v6_render test_v6_pair test_v6_modes test_v6_legacy
```
