---
type: note
status: 완료
team:
  - 공통
created: 2026-11-04
updated: 2026-11-05T17:24:00+09:00
tags:
  - 시스템/AI관제
  - 개발이력
---

# AI Development Control Center — 전체 개발 이력 (Phase 1 ~ Phase 2F)

> [!NOTE] 커밋 해시 검증 기준
> 본 문서의 모든 Commit Hash는 저장소 `C:\Users\ryan\dev\ai-control-center`의 실제 `git log --oneline --decorate --all` 실행 결과를 기반으로 실측 대조되었습니다.

---

## 1. 개발 단계별 요약표

| Phase | 명칭 및 핵심 목표 | 완료 상태 | 기준 Commit | 동결 태그 | 주요 산출물 및 특징 |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **Phase 1** | MVP 구축 및 3대 AI 분담 기반 | 완료 | - | - | SQLite WAL 스키마, 봇박스 상호배타 접두사 파서, UWB 동결 분리 |
| **Phase 2A**| 자동 수집·자동 갱신 및 DB 보호 | **동결** | `c17a093` | `v2.2.1-phase2a-frozen` | Git 5분 주기, STATUS.md Watchdog, Obsidian 동기화, SQLite 잠금 |
| **Phase 2B**| 타임라인·AI 메타데이터·STALE 분리 | **동결** | `69e5432` | `v2.3.0-phase2b` | 통합 Timeline, Codex 비식별 세션, 차등 STALE, Commit 규칙화 |
| **Phase 2C**| 전문 관제 대시보드 UI/UX 전면 개선 | 완료 | `3f8f0ea` | - | 4대 탭 분리, 5대 KPI 카드, 프로젝트 4단계 아코디언, 1366/1920 반응형 |
| **Phase 2D**| AI 활동 귀속 및 신뢰성 고도화 | **동결** | `3f84632` | `v2.4.0-phase2d` | AI 직접 활동 vs 프로젝트 변경 vs 사용자/시스템 분리, 다대다 역할 명시 |
| **Phase 2E**| AI 실제 작업 관측 정확도 향상 | **동결** | `f6f6ee0` | `v2.5.0-phase2e` | 5속성 관측 모델, 산출물 메타 연계, 시간 상관관계(±30분) 단정 금지 |
| **Phase 2F**| 관제 신뢰성·의사결정 중심 대시보드 | **검증완료** | `c65227d` | `v2.6.0-phase2f` 로컬 태그 생성 완료(push 보류) | Collector Health, 타임라인 부모-자식 그룹화, 긴급도 6대 반례 검증 |

---

## 2. Phase별 상세 개발 내역

### Phase 1: MVP 구축 및 다중 AI 분담 기반 (v2.0 ~ v2.1)
- **개발 목적**: 3대 AI(Codex, Grokbot, Antigravity)가 분담하는 10개 프로젝트의 통합 관제 아키텍처 수립 및 기존 프로젝트 파일 침해 방지.
- **구현 기능**:
  - SQLite WAL 기반 5축 작업 상태 모델(`tasks`) 분리.
  - 10개 프로젝트 운영 상태(`ACTIVE` 8, `MAINTENANCE` 1, `WAITING` 1) 분리.
  - Grokbot 공유 `봇박스/STATUS.md` 상호 배타 접두사 분할 파서(`SHARED_PREFIX_PARSED` / `SHARED_UNCLASSIFIED`) 구현.
  - `PRJ-UWB-BASE`를 운영 상태 `MAINTENANCE`, 기준선 상태 `FROZEN`으로 분리하여 제품 기준선 자동 변조 원천 차단.
- **주요 기술 결정**:
  - 원본 코드베이스 및 Obsidian 기존 볼트 문서를 보호하기 위해 관제 전용 격리 폴더(`99_시스템/AI관제/`)를 통해서만 출력하도록 가드레일 설정.
- **테스트 및 검증**: MVP API 단위 테스트 통과 및 Chrome 브라우저 실구동 검증 완료.

---

### Phase 2A: 자동 수집·자동 갱신 및 기준선 동결 (`v2.2.1-phase2a-frozen`)
- **개발 목적**: 수동 조작 없는 무인 자동 수집 파이프라인 구축 및 다중 프로세스 동시 접근 시 SQLite DB 안정성 확보.
- **구현 기능**:
  - **Git Repository 자동 수집**: 5분(300초) 주기 폴링, 모니터링 활성 대상 8개 저장소 주기 수집 (`active_only=True`).
  - **STATUS.md 실시간 감지**: Watchdog 감지 + 1.5초 디바운스 + SHA-256 해시 중복 억제 + 실패 시 3회 백오프 재시도.
  - **웹 대시보드 자동 갱신**: 30초 주기 자동 폴링, 사용자 작업 입력(`newTask`) 및 수정 중 자동 덮어쓰기 방지.
  - **Obsidian 자동 동기화**: Idempotent Diff Guard 적용을 통해 변경 내용이 없을 경우 파일 재기록을 건너뛰어 Notion 동기화 충돌 방지.
  - **SQLite 운영 안정성**: FastAPI 단일 워커(`--workers 1`), `WAL` 모드, `isolation_level="IMMEDIATE"`, `busy_timeout=15000ms`, `RLock` 스레드 락 적용.
- **동결 태그 및 커밋**: **`v2.2.1-phase2a-frozen`** (`c17a093`).

---

### Phase 2B: 통합 작업 Timeline · AI 활동 현황 · 프로젝트 상세 뷰 (`v2.3.0-phase2b`)
- **개발 목적**: 단순 상태 수치를 넘어선 시간순 활동 이력 및 사용자 조치가 필요한 병목 영역 분리 제공.
- **구현 기능**:
  - `activity_events` 테이블 및 `event_dedup_key` 기반 통합 타임라인 구축.
  - Git 커밋 이력(`OBSERVED_GIT_COMMIT`) 수집 시 `verification_level='OBSERVED_GIT_ONLY_NOT_COMPLETION'` 부여로 태스크 완료와의 왜곡 분리.
  - Codex `session_index.jsonl` 비식별 메타데이터 연동 (세션 제목 마스킹, 파일 mtime vs 세션 시각 분리).
  - 프로젝트별 차등 STALE 정책(24시간 / 72시간) 설정 및 `REPORT_STALE`을 수집 오류(`ERROR`)와 분리.
  - Action Required 5대 영역 분리.
- **주요 핫픽스**: `start_mvp.cmd` 내 따옴표 없는 `set PYTHONUTF8=1` 구문 수정 (`660aa1d`).
- **정책 표준화**: 단위 작업별 8단계 Git Commit 정책 수립 및 자동 검증 스위트 구축 (`5a6f8be`).
- **동결 태그 및 커밋**: **`v2.3.0-phase2b`** (`69e5432`).

---

### Phase 2C: 전문 관제 대시보드 UI/UX 전면 개선 (Step 2C-1 ~ Step 2C-6)
- **개발 목적**: 화면 정보 과부하를 해소하고 개발본부장이 5초 이내에 핵심 상황을 판단할 수 있도록 정보량 축소 및 반응형 디자인 완성.
- **구현 기능**:
  - **4대 탭 네비게이션**: `OVERVIEW`(메인 관제), `TASKS`(작업·승인), `TIMELINE`(전체 이력), `SYSTEM`(Git·수집기·상세) 분리 (`7cf3a8a`).
  - **상단 5대 KPI 카드**: 숫자·배지 중심 구성 및 클릭 필터링 연동 (`809372c`).
  - **AI 3열 요약 카드**: 프로세스 상태와 실제 작업 상태 분리, 최근 활동 최대 2건으로 요약.
  - **프로젝트 6열 간결 테이블 및 4단계 우선순위**: 10개 프로젝트 현황 테이블을 간결화하고, ⚠️주의 필요 / 🟢활성 / ⏸️대기 / ❄️유지동결 4그룹 아코디언 제공 (`00c8614`, `3f8f0ea`).
  - **정보량 축소 성과**: 첫 화면 테이블 행 수를 기존 78행에서 15행으로 **80.8% 대폭 축소**.
  - **데스크톱 반응형**: `1920x1080` 및 `1366x768` 해상도 100%/80% 줌 환경에서 수평 스크롤 오버플로우 부재 검증 (`77138ee`).

---

### Phase 2D: AI 활동 귀속 및 신뢰성 고도화 (`v2.4.0-phase2d`)
- **개발 목적**: AI가 직접 수행한 작업과 프로젝트 관련 변경, 사용자·시스템 활동의 엄격한 분리를 통한 관제 신뢰성 확보.
- **구현 기능**:
  - `actor_type` (`AI`, `USER`, `SYSTEM`, `UNKNOWN`), `evidence_type`, `attribution_confidence` 비파괴 스키마 확장 (`a9ad728`).
  - Git Commit과 STATUS.md 갱신은 AI 직접 활동으로 단정하지 않고 `actor_type=UNKNOWN` 및 '프로젝트 관련 변경'으로 명시적 귀속 (`1ad9acb`).
  - 다대다 프로젝트 배정 관계(`project_assignments`)에 따른 AI별 역할(`주 담당`, `보조 담당`, `문서 담당`, `검토 담당`) 배지 표출 (`3f84632`).
  - 과거 이벤트의 `actor_type=UNKNOWN`에 대해 `❓ 행위자 미확인`으로 독립 분리하여 사용자 승인/검증 결과의 프로젝트 변경 오표시 문제 해결.
- **동결 태그 및 커밋**: **`v2.4.0-phase2d`** (`3f84632`).

---

### Phase 2E: AI 실제 작업 관측 정확도 향상 (`v2.5.0-phase2e`)
- **개발 목적**: 단순 파일 수정이나 세션 존재를 작업 완료 사실로 단정하지 않는 5속성 관측 모델 정립.
- **구현 기능**:
  - `observation_type`, `evidence_level`, `artifact_path`, `artifact_size_bytes`, `artifact_mtime`, `time_diff_seconds` 스키마 확장 (`4759a7e`).
  - Grokbot/KAIST 산출물 메타데이터 연계 모듈(`artifact_linker.py`) 구축: 프로젝트 루트 탈출 차단 및 심볼릭 링크 방어 가드레일 (`d20abfb`).
  - 시간 연관 분석: STATUS.md 보고 시각과 산출물 mtime 차이가 ±30분 이내 시 `TEMPORAL_CORRELATION` 기록.
  - 시간 상관관계만으로 AI 직접 작성 단정 금지 원칙 준수 (`actor_type=UNKNOWN` 강제, `b053224`).
- **동결 태그 및 커밋**: **`v2.5.0-phase2e`** (`f6f6ee0`).

---

### Phase 2F: 관제 신뢰성·의사결정 중심 대시보드 전면 개선
- **개발 목적**: 수집기 런타임 헬스 투명화, AI 카드 대표 활동 우선순위 정비, 타임라인 산출물 부모-자식 그룹화, Action Required 긴급도 판정 정합성 확립.
- **구현 기능**:
  - **Collector Health 모델**: 4대 수집기별 `HEALTHY`, `DELAYED`, `ERROR`, `OFFLINE` 런타임 상태 평가 및 대시보드 헬스바 제공 (`02cba4b`).
  - **AI 활동 카드 4단계 계층화**: 1순위 확인된 작업 $\rightarrow$ 2순위 대표 활동(명시적 배정 우선, 역할 무관) $\rightarrow$ 3순위 완료/검증 $\rightarrow$ 4순위 프로젝트 변경 (`7d3d3cc`, `b74472f`).
  - **Timeline 부모-자식 그룹화**: `parent_event_id` 외래키 바인딩을 통해 동일 부모 보고의 산출물만 롤업 요약(`GRP-ART-...`)하고 연속 보고 간 오병합 원천 차단 (`e171dcc`, `88b8bcb`). 레거시 이벤트 및 승인/검증 이벤트의 단독 보존 확립.
  - **Action Required 6대 긴급도 정합성 모델**:
    1. 일반 승인 대기: CRITICAL 자동 승격 금지 (`HIGH` 유지)
    2. 명시적 긴급 승인 요청: `CRITICAL` 정상 분류 (`requires_immediate_action=True`)
    3. 일반 차단 작업: `CRITICAL` 금지 (`HIGH` 유지)
    4. 내부 수집 오류: 사용자 결정 큐(`quick_actions`)에서 분리 (`requires_user_action=False`)
    5. 오래된 승인 요청: 긴급도 자동 상향 없이 유효성 재확인 안내문 표출
    6. 일반 IN_PROGRESS: Action Required 전면 배제
  - **장애 복구 시나리오 검증**: 8대 수집 장애 주입/복구 자동화 테스트 100% 통과 (`e786a93`).
- **최종 기준 커밋**: `c65227d` (검증 커밋: `88b8bcb`, `test_phase2f_e2e_verification.py` 포함 전체 70개 테스트 통과).
- **동결 상태**: `v2.6.0-phase2f` 로컬 Annotated Tag 생성 완료(대상 `c65227d`, push 보류).
- **동결 이후 완료(별개 사실)**:
  - UX 개선 `8a25981` (검토 모달·명시 보고 분리). CC 문서 기준 회귀 69 passed(재실행 안 함).
  - Soak Test **`VERIFIED`**: JSON `soak_test_report_20261105_090530.json` — 09:05:30~17:05:39 KST, 959/959, 가용률 100.0%, 실패 0. 보고 commit `fbf3919`. Exit Code **[미확인]**.
- **진행 중(미검증)**: 1단계 통합 지시·보고(Phase 2G 작업트리 관측) — IMPLEMENTED/VERIFIED 금지. 확인 HEAD `fbf3919`.
