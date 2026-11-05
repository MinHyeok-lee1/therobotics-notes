---
type: note
status: 진행
doc_role: ssot
ssot_registry: "[[문서관리_SSOT]]"
last_checked: 2026-11-05T17:24:00+09:00
team:
  - 공통
created: 2026-11-04
updated: 2026-11-05T17:24:00+09:00
tags:
  - 시스템/AI관제
---

# AI Development Control Center — 시스템 현재 상태 보고서

> [!IMPORTANT] 기준선 및 동결 관리 (항목 분리 표기)
> - **기준 Git 저장소**: `C:\Users\ryan\dev\ai-control-center` (읽기 전용 조회)
> - **Git 동결 태그**: `v2.6.0-phase2f` (로컬 Annotated, push 보류) · 이전 보존: `v2.2.1-phase2a-frozen`, `v2.3.0-phase2b`, `v2.4.0-phase2d`, `v2.5.0-phase2e`
> - **동결 태그 대상 Commit**: `c65227d` (`git rev-parse v2.6.0-phase2f^{commit}`, 2026-11-04 18:06 KST)
> - **마지막 확인 HEAD**: `fbf3919` (`master`, `git describe` = `v2.6.0-phase2f-8-gfbf3919`) — `docs: complete 8-hour continuous soak test with 100% availability` (2026-11-05 17:06 KST). **확인 시점 값이며 이후 변할 수 있음.** Working Tree는 동결 이후 UI/docs 커밋 위에 **미커밋 Phase 2G 변경 Dirty** 관측(완료 작업과 구분).
> - **마지막 확인 시각**: `2026-11-05T17:24:00+09:00` (KST, MD봇 Git·Soak JSON 재조회)
> - **(a) UX 개선 완료** (별개 사실): commit `8a25981` (2026-11-05 14:41 KST). CC 문서 기록 기준 회귀 69 passed(단위/통합; 본 문서화 재실행 안 함).
> - **(b) 검증 완료 결과 — Soak**: 최종 JSON `docs/soak_test_results/soak_test_report_20261105_090530.json` 확인 → **`VERIFIED`**. `started_at` 09:05:30.960643+09:00 ~ `ended_at` 17:05:39.707028+09:00, `total_probes`=959, `successful_probes`=959, `availability_rate_pct`=100.0, 실패 0. Exit Code JSON 필드 없음 → **[미확인]**. 보고 commit `fbf3919`.
> - **실행 중인 검증**: Soak 실측은 종료. **1단계 통합 지시·보고(Phase 2G 추정 작업트리)는 진행 중 / 미검증** — IMPLEMENTED·VERIFIED로 기록하지 않음.
> - **현재 개발 Phase**: Phase 2F 로컬 동결 유지. 동결 이후 완료: UX(`8a25981`)·Soak 보고(`fbf3919`). 신규 개발(통합 지시·보고)은 별도 진행 중.

---

## 1. 시스템 개요 및 목적

AI Development Control Center는 복수의 AI(Codex, Grokbot/Ibo, Antigravity)가 분담하여 진행하는 10대 로봇·임베디드 프로젝트의 실제 작업 상황, 산출물 관측 메타데이터, Git 커밋 이력, 의사결정(승인/차단/검증)을 단일 대시보드와 Obsidian 볼트에 투명하게 통합 관제하는 시스템입니다.

### 핵심 관제 원칙
1. **사실 기반 관제**: AI 프로세스 실행 여부, 세션 메타데이터, Git 변경, 산출물 수정, 작업 완료 보고, 독립 검증을 엄격히 분리하여 관제합니다.
2. **추정 단정 금지**: AI가 직접 수행했다는 명백한 증거가 없는 활동(Git 커밋, STATUS.md 불릿, 산출물 생성)은 `actor_type=UNKNOWN`으로 유지하며 임의로 AI 직접 활동으로 왜곡하지 않습니다.
3. **독립적인 3축 속성 관리**: 우선순위(`priority`), 사용자 조치 필요성(`requires_user_action`), 보고 최신성(`staleness`)을 완전히 분리하여 단순 시간 경과만으로 차단 심각도를 높이지 않습니다.
4. **기존 프로젝트 및 제품 기준선 무변경 보호**: UWB 제품 기준선(`PRJ-UWB-BASE`) 및 Shipping Gate는 영구 동결(`FROZEN`) 보호하며, 외부 리포지토리나 STATUS.md를 관제 목적으로 임의 수정하지 않습니다.

---

## 2. 3대 AI 그룹 및 프로젝트 현황

### A. 3대 AI 그룹 현황
| AI 그룹 ID | 명칭 | 주 담당 분야 | 런타임 유형 | 관제 데이터 출처 |
| :--- | :--- | :--- | :---: | :--- |
| **`AG-CODEX`** | Codex (Claude 기반) | 임베디드 펌웨어, STM32, UWB 드라이버 트랙 | `DESKTOP_APP` | `session_index.jsonl` 비식별 세션 메타데이터, Git 읽기 전용 수집 |
| **`AG-GROKBOT`** | Grokbot / Ibo·UWB 등 (Claude 기반) | 필드 로봇, KAIST, 봇박스, **UWB_STM32 실행(UWB 봇)** | `CLOUD_GATEWAY_APP` | `KAIST/STATUS.md`, `봇박스/STATUS.md`, UWB 저장소 Git·산출물 메타 |
| **`AG-ANTIGRAVITY`** | Antigravity (Gemini 기반) | 전체 아키텍처 관제, 기술 문서, Obsidian 볼트 정합성 | `IDE_AGENT` | Obsidian `TheRobotics` Vault Git 변경 감지, 관제 동기화 |

### B. 10대 프로젝트 분류
| 분류 | 프로젝트 코드 | 프로젝트 명칭 | 주 담당 AI | 운영 상태 | STALE 기준 |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **핵심 (CORE)** | `PRJ-KAIST-LOC` | KAIST 현장측위 실증 | `AG-GROKBOT` | `ACTIVE` | 24시간 |
| **핵심 (CORE)** | `PRJ-BOTBOX-PROD`| 봇박스 상용화 제품 | `AG-GROKBOT` | `ACTIVE` | 72시간 |
| **핵심 (CORE)** | `PRJ-BOTBOX-M` | 봇박스 M 시리즈 | `AG-GROKBOT` | `ACTIVE` | 72시간 |
| **핵심 (CORE)** | `PRJ-BOTBOX-MCU` | 봇박스 MCU 펌웨어 | `AG-CODEX` | `ACTIVE` | 24시간 |
| **필드 (FIELD)** | `PRJ-ESS-CART` | ESS 운반 카트 | `AG-GROKBOT` | `ACTIVE` | 72시간 |
| **필드 (FIELD)** | `PRJ-JEJU-EXPO` | 제주 감귤박람회 실증 | `AG-GROKBOT` | `ACTIVE` | 72시간 |
| **필드 (FIELD)** | `PRJ-JP-EXPORT` | 일본 수출형 방폭 로봇 | `AG-GROKBOT` | `ACTIVE` | 72시간 |
| **하드웨어 (HW)** | `PRJ-UWB-MOD` | UWB 통신 모듈화 | `AG-GROKBOT`/`UWB` | `ACTIVE` | 72시간 |
| **유지동결 (FROZEN)**| `PRJ-UWB-BASE` | UWB 제품 기준선 (STM32) | `AG-GROKBOT`/`UWB` | **`MAINTENANCE`** | **동결 보호 (`FROZEN`)** |
| **문서 (DOCS)** | `PRJ-VAULT-DOC` | Obsidian 통합 기술 문서 | `AG-ANTIGRAVITY` | `ACTIVE` | 72시간 |

---

## 3. 시스템 운영 인프라 현황

- **백엔드 서비스**: `http://127.0.0.1:8765` (FastAPI 단일 워커 `--workers 1`, `PYTHONUTF8=1`)
- **웹 대시보드**: `http://127.0.0.1:5173` (React/Vite, 30초 주기 백그라운드 자동 갱신, 수평 스크롤 방지 1366px/1920px 대응)
- **운영 데이터베이스**: `C:\Users\ryan\dev\ai-control-center\database\projects.db`
  - 트랜잭션 동시성: `WAL` 모드, `isolation_level="IMMEDIATE"`, `busy_timeout=15000ms`, `RLock` 이중 보호
  - 외래키 정합성: `PRAGMA foreign_key_check` 결과 **0건 오류**
  - 활동 이벤트: 총 **76건** 원본 데이터 무결 보존
- **자동화 테스트 현황**(문서 기록 기준, 본 확인에서 재실행 안 함): Phase 2F 동결 시점 **70** passed(단위/통합 69 + E2E 1). UX 검증 시점 CC 문서 기록 **69** 단위/통합 통과(+ E2E 별도).

---

## 4. 미검증 및 주의 사항

1. **8시간 장시간 운영 시험 (Soak Test)**: **`VERIFIED`** (2026-11-05 17:24 KST JSON 재확인)
   - 기간: `2026-11-05T09:05:30.960643+09:00` ~ `2026-11-05T17:05:39.707028+09:00`
   - 결과: probes 959/959 성공, 가용률 100.0%, 실패 0. 보고서 `docs/soak_test_results/soak_test_report_20261105_090530.json`, commit `fbf3919`.
   - Exit Code: JSON 필드 없음 → **[미확인]**.
2. **UX 개선 (`8a25981`)**: 완료(별개 사실). 회귀 69 passed는 CC 문서 기록 기준(본 문서화 재실행 안 함).
3. **1단계 통합 지시·보고**: **진행 중 / 미검증** — IMPLEMENTED·VERIFIED 금지. CC working tree에 `test_phase2g_instructions_reports.py` 등 미커밋 관측.
4. **Phase 3(변경 영향도 분석)**: **`미착수 (UNSTARTED)`**
   - 개발본부장의 명시적 사전 승인 없이 Phase 3 관련 기능 개발은 일체 착수하지 않습니다.

## 5. 다음 작업 및 권고

1. **Phase 2F 최종 기준선 동결 완료**: `v2.6.0-phase2f` Annotated Tag 생성 완료 (대상 커밋: `c65227d`, Git Push 보류). 동결 이후 확인 HEAD `fbf3919`(Soak 보고 docs). UX `8a25981`·Soak `fbf3919`는 동결 이후 완료 작업.
2. **운영 검증 단계 착수**: 신규 기능 개발 없이 실사용 환경 관제 점검 및 수집기 동작 상태 유지.
3. **Ibo(Grokbot 총괄) 인계 완료**: 사용자 확인 기반 `COMPLETED` 상태 확정 ([[Ibo_인계문서]]).
4. 관련 문서: [[AI_Control_Center_개발이력]], [[AI_Control_Center_운영가이드]], [[AI_Control_Center_다음작업]].
