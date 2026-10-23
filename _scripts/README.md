# Obsidian → Notion 마일스톤 단방향 동기화 (`notion_sync.py`)

더로보틱스(TheRobotics) 보관함 내에서 프론트매터에 `type: milestone`이 지정된 마일스톤 노트를 Notion 데이터베이스로 자동 동기화하는 스크립트입니다.

> [!WARNING] 단방향 동기화 주의사항 (Obsidian → Notion)
> 동기화 방향은 **Obsidian → Notion 단방향**입니다.
> **Notion에서 직접 수정한 속성이나 본문 내용은 다음 동기화 실행 시 Obsidian 노트의 내용으로 덮어써집니다.** 모든 마일스톤 일정·진행률·본문 수정은 반드시 Obsidian에서 진행해 주세요.

---

## 1. 주요 동작 방식

- 보관함 내 모든 마크다운 노트 중 프론트매터에 `type: milestone`이 있는 노트(기본 위치: `02_프로젝트/00_마일스톤/`)만 동기화합니다 (`99_시스템/Templates/` 하위 템플릿은 제외).
- 노트의 YAML 프론트매터(`title`, `project`, `status`, `priority`, `start_date`~`end_date`, `progress`, 파일 경로)는 Notion 데이터베이스 속성(컬럼)으로, 마크다운 본문은 Notion 블록으로 변환하여 생성·업데이트(Upsert)합니다.
- 최초 동기화로 Notion 페이지가 생성되면 해당 페이지의 ID를 노트의 `notion_page_id` 속성에 자동으로 기록합니다.

---

## 2. 사전 설정

1. **필수 Python 패키지 설치**
   ```powershell
   pip install requests pyyaml
   ```
2. **환경 변수 파일(`_scripts/.env`) 작성**
   `_scripts/.env` 파일에 Notion 통합 토큰과 대상 데이터베이스 ID(또는 링크)를 입력합니다.
   ```ini
   NOTION_TOKEN=ntn_xxx
   NOTION_DATABASE_ID=<DB 링크 또는 32자리 ID>
   ```

---

## 3. 명령어 사용법 (보관함 루트 경로 기준)

| 실행 명령어 | 설명 |
| :--- | :--- |
| `python _scripts/notion_sync.py init` | Notion DB에 필요한 속성(컬럼: 제목, 프로젝트, 상태, 우선순위, 일정, 진행률, Obsidian 경로) 자동 생성 및 점검 |
| `python _scripts/notion_sync.py sync --all` | 보관함 내 전체 마일스톤 노트 동기화 (변경된 노트만 반영) |
| `python _scripts/notion_sync.py sync --changed` | 직전 Git 커밋(`HEAD`)에서 변경된 마일스톤 노트만 동기화 (Git `post-commit` 훅용) |
| `python _scripts/notion_sync.py sync 경로.md ...` | 지정한 특정 마일스톤 노트 파일만 동기화 |
| `python _scripts/notion_sync.py sync --all --dry-run` | Notion API 호출 없이 로컬에서 속성·블록 변환 결과만 모의 확인 (`--dump` 추가 시 첫 파일의 JSON 출력) |
| `python _scripts/notion_sync.py sync --all --force` | 로컬 변경 감지 캐시(`.sync_state.json`)를 무시하고 모든 마일스톤 노트를 강제로 다시 업로드 |
| `python _scripts/notion_sync.py install-hook` | Git 커밋 시 백그라운드로 `sync --changed`를 자동 실행하는 `.git/hooks/post-commit` 훅 설치 |
| `python _scripts/notion_sync.py prune [--yes]` | Obsidian에서 삭제된 마일스톤 노트에 대응하는 Notion 페이지를 조회(`--yes` 지정 시 Notion 휴지통으로 이동) |

- **수동 전체 동기화 간편 실행**: 탐색기에서 `_scripts/노션_전체동기화.cmd` 파일을 더블클릭하면 `sync --all`이 즉시 실행됩니다.
