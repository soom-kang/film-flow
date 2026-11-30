![Film Flow 타이틀과 바다 장면이 이어지는 필름 스트립](docs/assets/film-flow-title.jpg)

[한국어](README.ko.md) · [English](README.md)

# Film Flow

Film Flow는 원본 영상과 편집 요청을 받아 Orca의 한 Run에서 러프컷부터 CapCut 납품까지 진행하는 스킬입니다. Opus가 전체 흐름을 잡고, Astra가 모자이크와 자막 타이밍을 다듬습니다. Sol은 최종 영상을 검수하고 다른 Mac에서 편집을 이어갈 수 있도록 프로젝트와 미디어를 함께 묶습니다.

## 설치

Node.js 22.20.0 이상과 Git을 준비한 뒤 아래 명령을 실행하세요. 모든 프로젝트에서 같은 스킬을 쓸 수 있습니다. 기존 설치본을 직접 수정했다면 먼저 백업하세요.

```sh
npx skills@1.7.2 add https://github.com/soom-kang/film-flow/tree/v0.1.0-beta.1 \
  --global --skill film-flow --agent codex claude-code --copy
```

한 프로젝트에서만 쓰려면 해당 디렉터리에서 `--global`을 빼고 실행하세요. 직접 설치할 때는 `film-flow.zip`을 풀고 그 안의 `film-flow/` 폴더를 `~/.claude/skills/` 등 사용할 스킬 경로에 복사하세요. 릴리즈에는 같은 내용의 `.skill` 파일과 SHA-256 검증 목록도 있습니다. [GitHub 릴리즈](https://github.com/soom-kang/film-flow/releases/tag/v0.1.0-beta.1)

## 첫 영상 편집하기

1. Orca에서 영상 프로젝트를 엽니다. Orca의 오케스트레이션 기능, 아래 표의 모델과 추론 강도, 로컬 편집·렌더 도구가 필요합니다. 최종 검수에는 CapCut Desktop을 사용합니다. 각 세션에서 원본 영상과 납품 폴더에 접근할 수 있는지 확인하세요.
2. Claude Opus 5.5 `xhigh` 채팅을 열고 원본 경로, 원하는 결과물, 가려야 할 대상을 알려주세요.

   ```text
   /film-flow footage/interview.mov를 30초 세로 인터뷰로 편집해 주세요.
   첫 문장은 강조 자막으로 보여 주세요. 지나가던 사람이 화면에 다시
   들어올 때도 얼굴에 모자이크를 적용해 주세요. 최종 영상, 일반 대사 SRT,
   다른 Mac에서 이어서 편집할 CapCut ZIP을 delivery/에 저장해 주세요.
   ```

3. Sol의 검수 결과에서 납품 경로와 확인한 타임코드를 확인하세요. 남은 작업이 있으면 다음 요청에 쓸 프롬프트도 함께 받습니다. 중단된 작업은 기존 Run ID로 재개할 수 있습니다.

| 단계 | 모델·추론 강도 | 인계 결과 |
| --- | --- | --- |
| 기획 | Claude Opus 5.5 · `xhigh` | 장면별 의도, 편집 리듬, 보호 대상, 검수 기준 |
| 1차 편집 | Claude Opus 5.5 · `medium` | B-roll, 음악, 전환, 연출 자막을 적용한 전체 러프컷 |
| 세부 편집 | Codex Astra 6.2 · `xhigh` | 세밀하게 조정한 효과, 대상을 추적하는 블러·모자이크, 발화 시작과 끝에 맞춘 일반 대사 자막 |
| 최종 검수·납품 | Codex Sol 6.2 · `xhigh` | 최종 영상, SRT, 편집 가능한 CapCut 프로젝트, Mac 전달용 ZIP, 검수 결과 |

한 번에 한 편집자만 타임라인을 수정합니다. 복잡한 수정이 필요하면 Sol이 타임코드를 모아 Astra에 한 차례 돌려보냅니다. Sol은 수정된 구간을 확인한 뒤 같은 버전에서 납품 파일을 다시 생성합니다. 영상 게시와 납품 파일 업로드에는 사용자 승인이 필요합니다.

## 다른 Mac에서 열기

납품 ZIP에는 편집 가능한 프로젝트, 함께 전달할 수 있는 미디어, 비교용 최종 영상, SRT, 체크섬, 복원 안내가 들어갑니다. Sol은 ZIP을 새 경로에 풀어 원본 경로 없이 연결되는지 확인하고, 수신 Mac에서 실제로 열어 본 결과를 별도로 기록합니다. 수신자는 안내된 타임코드에서 화면과 소리를 재생하고 자막 편집과 모자이크 상태를 확인할 수 있습니다. [Mac 납품·복원 지침](skills/film-flow/references/mac-handoff.md)

## 문서

- [단계별 모델과 실행 설정](skills/film-flow/workflow.yaml)
- [편집자별 작업 범위와 검수 기준](skills/film-flow/references/stages.md)
- [릴리즈 검증 범위](docs/validation.md)
- [변경 기록](CHANGELOG.md) · [MIT 라이선스](LICENSE)
