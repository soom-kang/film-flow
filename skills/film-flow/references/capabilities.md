# v6 · 역할별 관찰 검증

승인된 합성 probe의 owner만 `scripts/capabilities_v6.py`를 사용한다. 도구는 모델을 호출하거나 원본을 보내지 않는다. 공개 회귀 fixture는 새 블라인드 평가에 사용하지 않는다. Probe 승인과 유료 본편 처리 권한을 각각 확인한다.

| Role | 필수 근거 | 미충족 시 |
| --- | --- | --- |
| source_analysis (Hydrogen) | 시간표 시트 또는 순서 있는 프레임에서 색·위치·순서·표본 시각 | 두 모드 BLOCKED |
| secondary_analysis (Neon), narrative_analysis (Carbon) | 동일 표본의 독립 분석 | 배정 시 BLOCKED. QF는 Neon 필수 |
| visual_analysis, visual_review (Terra) | 화면 표본과 별도 위험 원본 확인 | QF 및 활성 위험 검수 BLOCKED |
| creative_planner (Opus) | 표본, brief와 측정 결과 | BLOCKED |
| source_preparation, technical_reviewer (Sol) | 별도 전수 측정 PASS | BLOCKED. 재생 증거는 독립 검증 |
| scene_selector (Astra) | X와 Y 각각 직접 전체 1배속과 해당 음향 | WAIT_HUMAN. 동의 후에만 별도 사용자 경로 |
| direction_reviewer (새 Opus) | 표본 필수. 전체 1배속과 해당 음향은 직접 또는 사용자 결합 확인 | 표본 실패 BLOCKED. 직접 화면 불가 WAIT_PLAYBACK, 청취만 부족 WAIT_AUDIO |

1. owner가 무작위 움직임·소리와 무음 대조, 정지화면을 생성하고 정답을 worker 접근 범위 밖에 둔다. 실제 Orca Dispatch와 provider의 입력 영수증 및 실효 설정을 확인한다. 환경은 model, effective_effort, cli_version, tool_version, input_format 조합이다. 모델 배정은 별도 정책과 대조한다.
2. `evaluate(observation, key)`를 형식별로 호출한다. video, sheet, frames, still은 서로 다른 입력 해시와 정답을 사용한다. motion과 sounds는 순서대로 [label, onset_ms] 배열이며 허용 오차는 ±250 ms다. still, speech, sync는 정확히 대조한다. 무음 대조가 없으면 청취 판정을 보류한다. 여섯 결과는 독립적이다. 대사 판정에는 speech_understanding PASS도 요구한다. 미시험 NOT_RUN, 거부 또는 오답 FAIL, 증거 부족 BLOCKED로 기록한다.
3. `route(role, sample, direct, audio_required, measured)`로 경로 자격만 판단한다. 실제 후보마다 `playback_eligible(capability, environment, playback, media_sha256, audio_required)`를 새로 검사한다. owner가 run_id, observer_ref, duration_ms, receipt_ref를 신뢰된 재생 기록과 대조한다. segments는 표시 PTS를 기준으로 [start_ms,end_ms,elapsed_ms]이며 0부터 끝까지 공백 없이 1배속이어야 한다. observations는 at_ms와 note를 포함한다. 추출 프레임·전사·재생 명령은 직접 재생의 증거가 될 수 없다.
4. 입력 또는 환경 변경 시 새 경로를 재검증한다. `selection_route`에서 사용자 거절 또는 미응답이면 진행하지 않는다. 사람이 본편을 확인해도 모델 능력 판정은 바뀌지 않는다. 검증 불가 시 후보 승인을 중단하고 원인과 대상 hash를 기록한다.

입력 예시와 실패 사례는 `tests/test_v6_capabilities.py`에서 확인한다. 저장소 루트에서 `dist/v6-env/bin/python -B -m unittest discover -s tests -p 'test_v6_capabilities.py' -v`로 로컬 회귀를 실행한다. 실제 역할 인증과 출시 승인은 별도다.

`synthetic_controls(folder, answer)`는 새 폴더에 5초 영상, 무음 대조본과 정지 프레임을 만들고 폴더 밖 owner 경로에 정답을 저장한다. 색과 위치, 시작 프레임, 두 음의 순서와 시차를 임의로 정한다. 음성은 포함하지 않으므로 발화 이해는 별도 시험해야 한다. 파일별 중립 ID를 발급한 뒤 허용된 입력만 사용한다. 정답이나 과거 시험 결과를 전달하지 않는다.

배정 전 `coordinator_v6.assignments(mode, terra_enabled, frames, risks, grants)`에 역할별 settings, scope, budget, receipt_ref와 검증한 sample 또는 direct 기록을 전달한다. unresolved_story, uncertain, precision은 해당 사유가 있을 때만 켠다. 이 결과는 필요한 역할과 검토 범위를 정한다. 실제 worker 시작 권한과 현재 입력 권한은 매번 다시 확인한다.
