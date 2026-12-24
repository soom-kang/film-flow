# Claude Code 독립 리뷰 요청

Film Flow v6의 설계와 구현 계획을 독립적으로 검토해 주세요. 이번 작업은 읽기 전용 리뷰입니다. 구현, 파일 변경, Run 생성, 모델 호출을 위한 별도 worker 실행, 미디어 접근, 외부 전송은 하지 마세요.

저장소에서는 docs/superpowers/ 아래, ZIP에서는 압축을 푼 루트 아래의 다음 파일을 모두 읽어 주세요.

- specs/2026-12-18-film-flow-v6-design.md
- plans/2026-12-18-film-flow-v6-implementation.md
- film-modes.html은 첨부된 경우에만 참고합니다. 충돌 시 해당 위치를 보고하세요.

사용자가 확정한 범위는 Balanced 기본, Quality First 명시 선택, Quality First에서 핵심 장면을 실제 영상 두 편으로 렌더링해 비교한 뒤 한 안을 본편에 반영하는 것입니다. 나머지 제안은 독립적으로 평가하세요.

1. 문서만으로 실행 가능한지 먼저 검토하세요. R1–R7이 T0–T7과 실제로 연결되는지, 실패·복구·검증 단계가 빠지지 않았는지 확인하세요.
2. 저장소가 있으면 현재 revision을 밝히고 skills/film-flow/의 SKILL.md, workflow.yaml, references/{stages,review,local-checks,experiment}.md, scripts/{dispatch_check.rb,run_state.py,contract.json}, 관련 tests/ 및 scripts/package.py와 대조하세요. 문서 기준 cc329a1과 차이를 구분하세요. 저장소가 없으면 구현 관련 주장을 Unverified로 남기세요.
3. 역할별 실제 영상 재생·청취 가능성, 사용자 권한, 비교 편향, 프레임·EDL 매핑, 후보 해시와 세션 독립성, 실패 시 중복 실행, 기존 Run 호환성과 출시 순서를 점검하세요. 모델 목록 노출을 실제 능력의 증거로 사용하지 마세요.
4. 대표 성공 경로와 실패 경로를 각각 추적하세요. 특히 B 렌더 중 중단 후 재개, X/Y 순서 반전, 유음 장면 청취 누락, 선정 후 연결부 수정, 미출시 모드 요청을 다루세요. 실제 실행 결과와 문서상 추론을 분리하세요.

한국어로 다음 순서에 맞춰 답하세요.
- 판정 APPROVE / REVISE / BLOCKED, 검토 범위와 근거
- 심각도순 발견 사항. 각 항목에 ID, 파일과 줄 또는 절, 재현 조건, 영향, 최소 수정안, 회귀 테스트를 포함하세요.
- R1–R7별 대응 작업과 테스트 누락 표
- D1–D3별 수용 여부와 미확인 전제, 사용자 결정이 필요한 질문
- 구현 전 필수 수정과 추후 개선을 구분한 최종 권고

근거 없는 결함은 만들지 마세요. 결함이 없으면 그렇게 밝히고 검증하지 못한 범위를 남겨 주세요.
