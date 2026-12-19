# Film Flow v0.3.0-beta.1

베타 패키지 안에서만 새 창작 편집의 기본 모드는 Balanced다. `/film-flow --mode quality-first`는 핵심 한 장면의 실제 영상 두 개를 비교한다. 기존 Run은 해당 Run의 원본 snapshot과 owner를 사용한다. 이 패키지로 기존 Run의 계약을 덮어쓰지 않는다.

## 사용 환경

검증한 환경은 macOS arm64, CPython 3.14 전용 가상환경, FFmpeg·ffprobe 9.1이다. 의존성은 runtime/macos-arm64-cp314.lock에 고정했다. 설치와 계정 설정은 포함하지 않는다. 승인한 가상환경의 Python으로 풀어 놓은 film-flow 폴더에서 `python -B scripts/preflight_v6.py`를 실행한다. Orca의 owner 바인딩과 모델·미디어 권한 확인은 별도다.

직접 컷은 SDR 정사각 픽셀, 원본당 영상 트랙 하나와 음성 최대 한 트랙, 44.1/48 kHz mono/stereo를 지원한다. 다중 원본은 첫 번째 정렬 키의 표시 해상도에 맞춘다. HDR, 복수 음성 트랙, 장편 임시 디스크 성능, CapCut 복원은 이번 합격 범위에 포함하지 않았다.

## 변경과 검증

- F2·F3. 영상 및 자막 파일과 승인한 보호 목록, 자막, 렌더 계획의 동일성을 확인한다.
- F4. 원본별 해시와 PTS를 유지하고 회전·화면 크기·음향을 맞춘다.
- F1·F5. 분수 FPS의 오디오 위치를 재계산하고 선택된 장면과 연결부 변경 및 중복을 검사한다.
- C1. 선택자의 실제 모델과 effort가 정책과 다르면 자동 배정하지 않는다.

관련 unittest 53개 통과. 압축 해제한 61개 파일의 해시와 preflight, 양 모드 snapshot 및 journal, v4/v5 재개 분기, 회전된 다중 원본의 Balanced 렌더·납품 검사, Quality First 합성 A/B 비교부터 납품까지 확인했다. 모델 응답과 승인에는 시험 데이터를 사용했다. 실제 유료 worker·사용자 시청·외부 미디어 전송·정식 배포는 수행하지 않았다.

피드백은 기존 Run 기록에서 버전, 모드, 실패 단계, 타임코드, 기대한 결과와 실제 결과를 남긴다. 개인 미디어와 계정 정보는 제외한다. 자동 전송은 없다.

저장소에서 `python3 scripts/package.py --beta`로 재생성할 수 있다. .skill과 .zip은 동일한 바이트이며 하나만 사용한다.
