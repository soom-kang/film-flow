![Film Flow 타이틀과 바다 장면이 이어지는 필름 스트립](docs/assets/film-flow-title.jpg)

[한국어](README.ko.md) · [English](README.md)

# Film Flow

## Film Flow v0.3.0-beta.1

[베타 릴리스](https://github.com/soom-kang/film-flow/releases/tag/v0.3.0-beta.1)의 첨부 파일 중 `.skill` 또는 `.zip` 하나를 사용하세요. 두 파일의 내용은 같습니다. 베타에서 새 창작 편집은 Balanced로 시작합니다. `/film-flow --mode quality-first`를 지정하면 핵심 장면 한 곳을 두 가지로 렌더링해 비교합니다. 기존 Run은 원래 버전과 소유자를 유지합니다.

GitHub 자동 생성 소스 압축 파일과 저장소의 기본값은 v4입니다. 베타 설치 파일을 직접 만들려면 `python3 scripts/package.py --beta`를 실행하세요. [실행 환경 확인](skills/film-flow/references/local-checks.md#v6)에는 macOS arm64와 별도 Python 3.14 환경이 필요합니다. 미디어 제공, 유료 호출, 게시 권한은 각각 확인합니다.

Film Flow는 Orca의 한 Run에서 영상을 편집하고, 다음 편집자가 열어 볼 최종 영상과 CapCut 프로젝트를 만듭니다. Workflow v4의 Run 소유자는 Codex Astra 6.2 `xhigh`입니다. Opus가 연출을 기획하고, 편집이 끝나면 새 Opus 세션이 최종 후보의 화면과 소리를 검수합니다. Codex는 타임라인 편집, 기술 검수와 납품을 맡습니다.

## v4 로컬 검사

이 저장소의 새 v4 작업에서는 기존 역할 안에서 [모델 설정, 컷 구성, 보호 구간을 확인](skills/film-flow/references/local-checks.md)합니다. 현재 편집에 필요한 항목만 읽습니다. 여행 오프닝 기획에는 r15와 r20을 참고할 수 있습니다. 독립 검수에는 두 사례를 전달하지 않습니다. 작업자 격리가 검증되지 않아 폴더 밖 접근을 차단해야 하는 작업은 중단됩니다. 시스템 로그인만으로는 파일 접근이 제한되지 않습니다.

## 로컬 v5 실험

기본 경로와 아래 릴리스는 v4입니다. 이 checkout의 [실험 지침](skills/film-flow/references/experiment.md)은 명시적으로 승인한 새 프로젝트 또는 합성 fixture에만 적용합니다. [상태 기록](skills/film-flow/references/journal.md)은 Coordinator가 확인한 근거를 재생합니다. 실제 Orca 연결과 앱 검증은 별도로 필요합니다. [검증 범위](docs/validation.md#v5-experiment)를 확인하세요.

## 설치

Node.js 22.20.0 이상과 Git이 필요합니다. 모든 프로젝트에서 Codex와 Claude Code가 workflow v4를 사용하도록 설치하려면 아래 명령을 실행하세요. 기존 스킬을 직접 수정했다면 먼저 백업하세요.

```sh
npx skills@1.7.2 add https://github.com/soom-kang/film-flow/tree/v0.2.0 \
  --global --skill film-flow --agent codex claude-code --copy
```

한 프로젝트에만 설치하려면 해당 영상 프로젝트의 루트에서 실행하세요.

```sh
npx skills@1.7.2 add https://github.com/soom-kang/film-flow/tree/v0.2.0 \
  --skill film-flow --agent codex claude-code --copy
```

수동 설치는 `package-manifest.json`에 기록된 SHA-256과 `film-flow.zip`의 해시를 대조한 뒤, 압축 안의 `film-flow/` 폴더를 에이전트의 스킬 디렉터리에 복사하세요. `.skill` 파일도 내용이 같습니다. [정식 릴리스 다운로드](https://github.com/soom-kang/film-flow/releases/tag/v0.2.0)

기존 Run은 기록된 버전, 소유 세션, 작업 공간과 남은 수정 횟수로 재개하세요. v4 설치본에 이전 버전의 실행 지침도 포함되어 있습니다. [v3 재개 지침](skills/film-flow/references/legacy/v3/contract.md)

## 첫 영상 편집하기

1. Orca에서 오케스트레이션이 활성화된 영상 프로젝트를 엽니다. 필요한 모델과 추론 강도, 원본 접근 권한, 납품 폴더의 쓰기 권한, 로컬 편집 도구를 확인하세요. 실제 편집기 검수에는 CapCut Desktop이 필요합니다.
2. 선택한 프로젝트의 **Codex Astra 6.2 `xhigh`** 세션에 원본 경로, 시청 대상, 납품 형식과 가려야 할 대상을 알려주세요.

   ```text
   /film-flow footage/interview.mov를 30초 세로 인터뷰로 편집해 주세요.
   첫 문장은 강조 자막으로 보여 주세요. 지나가던 사람이 화면에 다시
   들어올 때도 얼굴에 모자이크를 적용해 주세요. 최종 영상, 일반 대사 SRT,
   다른 Mac에서 이어서 편집할 CapCut ZIP을 delivery/에 저장해 주세요.
   ```

3. Coordinator가 기록한 Run ID로 원래 소유 세션에서 이어갈 수 있습니다. 실행 중인 Task/Dispatch를 받은 Worker는 해당 작업 지시를 따릅니다. 명령에 대한 질문이나 예제 설명만으로 Run을 시작하지 않습니다.

| 작업 | 모델과 추론 강도 | 인계할 결과 |
| --- | --- | --- |
| 자료 준비 | Sol 6.2 · high | 편집 가능한 소스, 프레임률과 시간 기준, 보호 구간, 전달 권한 |
| 기획 | Opus 5.5 · high, 복합 연출은 xhigh | 장면별 의도, 리듬, 음악, B-roll과 자막 연출 기준 |
| 러프컷 | Sol 6.2 · xhigh | 전체 재생 가능한 영상과 편집 타임라인. 복잡한 시퀀스와 리타이밍은 잠금 전에 별도 Astra Worker가 맡을 수 있습니다. |
| Picture Lock과 정밀 편집 | Astra 6.2 · xhigh | Coordinator가 기준본을 승인하고, 별도 Worker가 마스크·연출 자막·일반 대사 cue를 맞춥니다. |
| 기술 검수 | Sol 6.2 · xhigh | 후보 ID, 렌더 수치, 보호 구간·발화·오디오 경계의 직접 검수 결과. Sol이 정밀 수정한 고위험 후보는 별도 Sol 세션에서 확인합니다. |
| 독립 연출 검수 | 새 Opus 5.5 세션 · high, 복합 연출이나 판단 충돌 위험이 크면 xhigh | 해당 후보의 화면과 소리를 확인한 뒤 타임코드별 의견을 읽기 전용으로 전달합니다. |
| 마감·납품 | Sol 6.2 · xhigh, Astra Coordinator 인수 | 승인한 최종 영상, 일반 SRT, CapCut 프로젝트, 전달 ZIP, 체크섬과 남은 작업 |

새 창작 편집에는 기본적으로 Opus를 두 번 사용합니다. 승인된 브리프가 편집을 모두 포괄하면 기획을 재사용하고 독립 검수는 유지합니다. 승인한 화면과 소리가 그대로임을 확인한 재포장은 Codex만으로 진행할 수 있습니다. 필수 Opus 세션을 열 수 없으면 해당 단계를 같은 Run에 보류합니다.

한 번에 한 편집자만 타임라인, 공유 미디어와 자동 저장이 걸린 CapCut 라이브러리를 수정합니다. Picture Lock 뒤에 컷 길이·속도·구도·발화가 바뀌면 새 기준본을 승인하고 영향 구간을 다시 검수합니다. 복잡한 정밀 수정은 Run당 한 차례 돌려보낼 수 있습니다. 이야기·리듬·음악·주요 시각 연출이 달라진 후보는 새 독립 검수를 받습니다. 해결되지 않은 항목에는 타임코드, 남은 작업과 다음 요청을 남깁니다.

## 다른 Mac에서 열기

납품 ZIP에는 편집 프로젝트, 전달이 허가된 미디어, 비교용 최종 영상, 일반 대사 SRT, 체크섬과 복원 안내가 들어갑니다. 폴더형 드래프트는 ZIP 무결성을 확인하고 CapCut 설정에 표시된 로컬 프로젝트 폴더로 복사한 뒤, 그 위치에서 미디어 경로를 연결하세요. CapCut을 다시 실행해 홈에서 프로젝트를 엽니다. 이 절차는 CapCut Desktop 9.9.0을 설치한 Mac 한 대에서 검증했습니다. [단계별 복원 절차](skills/film-flow/references/mac-handoff.md#restore-a-folder-draft-in-capcut-desktop-990) · [실제 편집기 검증 결과](docs/validation.md#observed-local-run-on-2026-12-01)

## 문서

- [단계별 모델과 실행 설정](skills/film-flow/workflow.yaml)
- [편집자별 작업 범위와 검수 기준](skills/film-flow/references/stages.md)
- [검증 방법과 필요한 근거](docs/validation.md)
- [변경 기록](CHANGELOG.md) · [MIT 라이선스](skills/film-flow/LICENSE)
