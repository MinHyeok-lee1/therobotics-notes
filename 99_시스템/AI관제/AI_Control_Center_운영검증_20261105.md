---
type: note
status: 진행
team:
  - 공통
created: 2026-11-05
updated: 2026-11-05T17:24:00+09:00
tags:
  - 시스템/AI관제
  - 운영검증
---

# AI Development Control Center — 실제 운영 검증 결과 보고서 (2026-11-05)

> [!IMPORTANT] 운영 검증 기준선
> - **검증 일시**: `2026-11-05T09:05:00+09:00`
> - **대상 저장소**: `C:\Users\ryan\dev\ai-control-center`
> - **동결 기준선 태그**: `v2.6.0-phase2f` (커밋 `c65227d`)
> - **현재 작업 브랜치**: `master` (마지막 확인 HEAD `fbf3919`; 동결 태그 대상은 계속 `c65227d`). Working Tree에 Phase 2G 미커밋 Dirty 관측(본 Soak 판정과 별개).
> - **P0 재조회**: 2026-11-05 17:24 KST. Soak 최종 JSON 확인 → 판정 **`VERIFIED`**. Exit Code JSON 필드 없음 → **[미확인]**.
> - **전제 조건**: 신규 기능 개발 일체 금지, Phase 3 미착수, 외부 프로젝트/Git 임의 수정 금지

---

## 1. 운영 검증 상태 요약 (Status Matrix)

| 검증 항목 | 대상 컴포넌트 | 검증 상태 | 실측 근거 및 상세 내용 |
| :---: | :--- | :---: | :--- |
| **서비스 기동** | FastAPI Backend (`8765`), React Dashboard (`5173`) | **`VERIFIED`** | PID 34024 (uvicorn), PID 6284 (node) Listen 확인, API 200 OK |
| **운영 DB 무결성** | `database/projects.db` | **`VERIFIED`** | FK 위반 0건, WAL 모드, 단일 워커(1), 이벤트 89건 무결 보존 |
| **수집기 폴링** | 4종 Collector (`git`, `status_md`, `obsidian`, `ai_session`) | **`VERIFIED`** | 3회 이상 주기 관측, `HEALTHY` 4/4 유지, 오류 0건, 스킵 정상 |
| **Git 실제 변경 감지** | 8개 감시 대상 외부 저장소 | **`NOT_OBSERVED`** | 밤 사이 실제 외부 커밋 발생 없음, 모의 커밋 미투입 원칙 준수 |
| **STATUS.md 감지** | `KAIST/STATUS.md`, `봇박스/STATUS.md` | **`NOT_OBSERVED`** | 밤 사이 실제 파일 수정 없음, 모의 수정 미투입 원칙 준수 |
| **Ibo 인계 상태** | Grokbot/Ibo 총괄 관제 연계 | **`VERIFIED`** | 개발본부장 사용자 확인 기반 `COMPLETED` 정합성 확립 |
| **8시간 연속 시험** | `scripts/run_soak_test.py` | **`VERIFIED`** | 최종 JSON `soak_test_report_20261105_090530.json`: 09:05:30.96~17:05:39.70 KST, probes 959/959, 가용률 100.0%, 실패 0. commit `fbf3919`. Exit Code **[미확인]** |

---

## 2. 세부 검증 결과

### 1) 서비스 런타임 및 포트 상태 (`VERIFIED`)
- **FastAPI Backend**: `http://127.0.0.1:8765` 정상 응답 (`PID 34024`, `--workers 1`, `PYTHONUTF8=1`).
  - `/api/v1/health` $\rightarrow$ `status: ok`, `version: 2.6.0-phase2f`, `is_production_db: true`.
  - `/api/v1/overview` $\rightarrow$ `counts.projects_total: 10`, `tasks_total: 13`.
- **React Dashboard**: `http://127.0.0.1:5173` 정상 구동 (`PID 6284`, 30초 주기 백그라운드 자동 갱신).
- **SQLite 동시성 안전 가드레일**:
  - `journal_mode: wal`, `busy_timeout_ms: 15000`, `isolation_level: IMMEDIATE`, `RLock` 보호 확인.
  - `is_production_db: true` 환경에서 테이블 리셋 시도 시 `PermissionError` 차단 보장.

### 2) Collector 4종 실제 동작 및 다주기 관측 (`VERIFIED`)
서버 부팅 시점 및 API 수동 트리거(3회), 그리고 **자동 스케줄러에 의한 5분(300초) 주기 자동 실행(6회)**을 실측 관측했습니다.

| 수집기 명칭 | 프로세스/스레드 구조 | 1회차 (부팅 09:03) | 3회차 (수동 09:04) | 9회차 (자동 09:34) | 최종 Health |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`git_periodic_collector`** | `AutoCollectionPeriodicThread` (300s) | run=18, skip=176 | run=20, skip=198 | **run=26, skip=264** | **`HEALTHY`** |
| **`status_md_watcher`** | `Observer` + Debounce Timer (0.3s) | run=20, skip=29 | run=22, skip=33 | **run=28, skip=45** | **`HEALTHY`** |
| **`obsidian_auto_exporter`** | 수집 파이프라인 연동 동기화 | run=26, skip=38 | run=28, skip=44 | **run=34, skip=61** | **`HEALTHY`** |
| **`ai_session_collector`** | 주기 루프 연동 메타데이터 수집 | run=15, err=0 | run=17, err=0 | **run=23, err=0** | **`HEALTHY`** |

- **자동 스케줄러 정상 작동 입증**: API 수동 호출이 전혀 없는 상태에서도 백엔드 스레드가 300초마다 자동 실행되어 `run_count`가 20 $\rightarrow$ 26으로 6회 연속 정상 누적됨을 확인했습니다.
- **무변경 시 정상 폴링 입증**: 외부 변경이 없는 평상시 상태에서 불필요한 이벤트 생성을 억제하고 `skipped_unchanged_count`를 안정적으로 증가시킴 (오류 0건).

### 3) 실제 Git 및 STATUS.md 변경 감지 (`NOT_OBSERVED`)
- **Git 변경**: 8대 감시 저장소(`REPO-VAULT-MAIN`, `REPO-BOTBOX-STM32`, `REPO-UWB-*` 6개)의 실제 최신 커밋이 기존 기준선과 일치하며 신규 발생 없음. 테스트 목적의 인위적 외부 커밋은 생성하지 않음.
- **STATUS.md 변경**: `C:\Users\ryan\projects\KAIST\STATUS.md` (최종수정 11/04 17:35), `C:\Users\ryan\projects\봇박스\STATUS.md` (최종수정 11/04 08:55) 모두 신규 수정 없음. 테스트 목적의 임의 문장 추가는 수행하지 않음.

### 4) Ibo (Grokbot 총괄) 인계 상태 정정 (`VERIFIED`)
- **정정 내용**: 직전 보고서의 `PENDING_DELIVERY` 표기를 개발본부장의 사전 승인 사실에 의거하여 **`COMPLETED` (완료)**로 일치 정정.
- **근거**: Antigravity와 Grokbot 간 직접 소켓 통신 API는 부재하나, 개발본부장의 확인 및 세션 공유를 통해 인계서([[Ibo_인계문서]]) 내용이 정상 수신되었음을 공식 인정함.

### 5) 8시간 연속 무중단 안정성 시험 (`VERIFIED`)
- **실행 상태**: 종료 완료 (최종 보고서 생성됨).
- **최종 보고서**: `C:\Users\ryan\dev\ai-control-center\docs\soak_test_results\soak_test_report_20261105_090530.json`
- **보고 commit**: `fbf3919` (`docs: complete 8-hour continuous soak test with 100% availability`)
- **JSON 핵심 필드**(2026-11-05 17:24 KST 재확인):
  - `test_name`=`8h_collector_soak_test`
  - `started_at`=`2026-11-05T09:05:30.960643+09:00`
  - `ended_at`=`2026-11-05T17:05:39.707028+09:00`
  - `planned_duration_hours`=8.0 · `actual_duration_seconds`=28808.75
  - `total_probes`=959 · `successful_probes`=959 · `availability_rate_pct`=100.0 · 실패 0
  - Exit Code: JSON 상위 필드 없음 → **[미확인]**
- **UX 개선(별개 사실)**: commit `8a25981` 완료. 본 Soak 판정과 분리 기록.
- **1단계 통합 지시·보고**: 진행 중/미검증 — 본 표에서 IMPLEMENTED/VERIFIED로 올리지 않음.

### 6) KPI 수치 차이 원인 정밀 분석 (`정상 확인 / 보고서 기재 오기 정정`)
이전 대시보드 표시값(활성 8, 진행 4, 승인대기 5, 차단 5)과 직전 보고서 텍스트(활성 10, 진행 0, 승인대기 5, 차단 5) 간의 차이를 정밀 추적한 결과는 다음과 같습니다:

1. **실제 DB 데이터**: **변경 없음 (100% 일치)**
   - 프로젝트 총 10개: `ACTIVE` 8개, `MAINTENANCE` 1개(`PRJ-UWB-BASE`), `WAITING` 1개(`PRJ-BOTBOX-M`).
   - 작업 총 13건: `COMPLETED` 4건, `TODO` 5건, `IN_PROGRESS` 1건, `TESTING` 1건, `IMPLEMENTED` 2건, `is_blocked=1` 5건, `approval_state='PENDING_APPROVAL'` 5건.
2. **API 집계 로직**: **정상 (오류 없음)**
   - `GET /api/v1/overview` 반환값: `counts.projects_total: 10`, `counts.projects_active: 8`, `counts.tasks_blocked: 5`, `counts.tasks_pending_approval: 5`.
3. **대시보드 UI 표시**: **정상 (오류 없음)**
   - `App.tsx`는 `counts.projects_active`인 **8**을 카드 메인 숫자로 표시하고 뱃지로 `총 10개 중`을 렌더링함.
   - `App.tsx`는 `inProgressTasksCount`로 `['IN_PROGRESS', 'IMPLEMENTED', 'TESTING']`에 해당하는 4건(`TSK-0008`, `TSK-0005`, `TSK-0007`, `TSK-0003`)을 정확히 집계하여 **4**로 표시함.
4. **원인 결론**: **직전 보고서 텍스트 작성 시의 단순 오기**
   - 보고서 작성자가 총 프로젝트 수(`10`)를 '활성 프로젝트 10개'로 혼동 표기하였고, API `counts` 요약에 별도 키가 없는 `inProgressTasksCount` 대신 `tasks_pending_verification: 0`을 '진행 중 작업 0개'로 오독하여 텍스트를 잘못 옮겨 적은 것으로 확인되었습니다.
   - 소스 코드 수정이나 DB 변경은 전혀 불필요합니다.

### 7) 남은 위험 및 제한사항
1. **8시간 시험**: 최종 JSON 확인으로 **`VERIFIED`**. Exit Code는 JSON 미기재로 **[미확인]** 유지.
2. **실제 변경 감지 미관측**: 개발 작업이 없는 동안의 무변경 안정성은 입증되었으나, 실제 외부 Git 커밋 및 STATUS.md 수정 시의 End-to-End 수집 경로는 개발 작업 발생 시 추가 관측이 필요합니다.
3. **Phase 3 사전 착수 금지**: 개발본부장의 명시적 지시가 있을 때까지 변경 영향도 분석 기능 개발은 일체 착수하지 않습니다.

---

## 3. 관련 문서 링크
- [[AI_Control_Center_현재상태]]
- [[AI_Control_Center_개발이력]]
- [[AI_Control_Center_운영가이드]]
- [[AI_Control_Center_다음작업]]
- [[Ibo_인계문서]]
