---
type: note
status: 진행
team:
  - 공통
created: 2026-11-16
updated: 2026-11-16T11:50:41+09:00
tags:
  - 시스템/AI관제
---

# AI Development Control Center — 통합 관제 대시보드 (Obsidian View v2.3 Phase 2B)

- **최종 동기화 시각**: `2026-11-16T11:50:41+09:00`
- **데이터 원본(SSOT)**: `C:\Users\ryan\dev\ai-control-center\database\projects.db`
- **자동 수집 주기**: Git 저장소 `5분(300초)` · `STATUS.md` 파일 변경 실시간 감지(Watchdog) · Codex 세션 메타데이터(비식별화) · 웹 대시보드 `30초` 자동 갱신
- **보호 규칙**: `PRJ-UWB-BASE` 운영 상태 `MAINTENANCE` / 기준선 상태 `FROZEN` 분리 · Shipping Gate 자동 변경 영구 차단 (`PROTECTED`)

---

## 0. 사용자 조치 필요 (Action Required — 5대 영역 분리)
> [!NOTE] 보고 미갱신(`REPORT_STALE`) 해석 주의
> 보고 데이터 미갱신(`REPORT_STALE`)은 마지막 보고 시각이 프로젝트별 기준 시간(24h/72h)을 경과했음을 의미하며, 실제 개발 지연이나 수집 오류(`ERROR`)로 단정하지 않습니다.

- **승인 대기 (`PENDING_APPROVAL`)**: `5건` — `TSK-20261103-0001`(PRJ-KAIST-LOC), `TSK-20261103-0003`(PRJ-KAIST-LOC), `TSK-20261103-0005`(PRJ-UWB-MOD), `TSK-20261103-0007`(PRJ-ESS-CART), `TSK-20261103-0006`(PRJ-BOTBOX-MCU)
- **독립 검증 대기 (`UNVERIFIED` / `SELF_REPORTED_ONLY`)**: `0건` — 없음
- **차단 이슈 (`Blocked`)**: `5건` — `TSK-20261103-0003`(PRJ-KAIST-LOC), `TSK-20261103-0005`(PRJ-UWB-MOD), `TSK-20261103-0007`(PRJ-ESS-CART), `TSK-20261103-0009`(PRJ-JEJU-EXPO), `TSK-20261103-0006`(PRJ-BOTBOX-MCU)
- **차등 STALE 기준 대비 보고 미갱신 (`REPORT_STALE`)**: `6개 프로젝트` — `PRJ-BOTBOX-MCU`(24h 기준), `PRJ-BOTBOX-PROD`(72h 기준), `PRJ-ESS-CART`(24h 기준), `PRJ-JEJU-EXPO`(72h 기준), `PRJ-JP-EXPORT`(72h 기준), `PRJ-UWB-MOD`(24h 기준)

---

## 1. 3대 AI 그룹 상태 및 관측된 활동 메타데이터 (프로세스 생존 vs 작업 상태 분리)

| AI 그룹 ID | 명칭 | 실행 형태 | 프로세스 상태 | 실시간 작업 상태 | 마지막 관측 활동 시각 | 수집 상태 / 최신성 | 수집 시각 | 데이터 출처 | 신뢰 수준 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `AG-ANTIGRAVITY` | Antigravity + Gemini (기술문서/볼트) | `IDE_AGENT` | **`RUNNING`** | `UNKNOWN` | `2026-11-16T11:45` | `OK` / `FRESH` | `2026-11-16T11:50` | Windows tasklist (antigravity.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-CODEX` | Codex + Claude (임베디드/UWB) | `DESKTOP_APP` | **`RUNNING`** | `UNKNOWN` | `2026-11-16T00:31` | `OK` / `FRESH` | `2026-11-16T11:50` | Windows tasklist (codex.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-GROKBOT` | Grokbot + Claude (필드/로봇/운영) | `CLOUD_GATEWAY_APP` | **`RUNNING`** | `UNKNOWN` | `2026-11-16T11:30` | `OK` / `FRESH` | `2026-11-16T11:50` | Windows tasklist (grok bot.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |

### AI 세션/파일 관측 메타데이터 (Codex `session_index.jsonl` 비식별 제목 및 파일 시각 분리)
| AI 그룹 | 세션/소스 ID | 비식별 제목(`masked_thread_name`) | 세션 기록 시각(`session_updated_at`) | 파일 수정 시각(`index_file_mtime`) | 최신성 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| `AG-ANTIGRAVITY` | `ANTIGRAVITY-VAULT-` | Obsidian 99_시스템/AI관제 문서 동기화 및 통합 아키텍처 관제 *** [비식별화됨] | `2026-11-16T11:45` | `2026-11-16T11:45` | `FRESH` |
| `AG-CODEX` | `01a1e1c3-d6ea-7f53` | 수집 AL4 출하 경로 원문 *** [비식별화됨] | `2026-11-16T00:31` | `2026-11-16T09:31` | `FRESH` |
| `AG-CODEX` | `01a1cd0b-877d-7db0` | 출력 간격 입력 검증 추가 *** [비식별화됨] | `2026-11-11T23:57` | `2026-11-16T09:31` | `STALE` |
| `AG-CODEX` | `01a1bdc4-0a9b-79c3` | Phase 2G 독립 배포 검증 *** [비식별화됨] | `2026-11-09T00:45` | `2026-11-16T09:31` | `STALE` |
| `AG-CODEX` | `01a162a2-e7cb-7b00` | N앵커 관측 기능 지원 *** [비식별화됨] | `2026-10-22T08:03` | `2026-11-16T09:31` | `STALE` |
| `AG-CODEX` | `01a15bfc-4ba7-7392` | UWB NLOS 실험 근거 조사 *** [비식별화됨] | `2026-10-21T01:03` | `2026-11-16T09:31` | `STALE` |
| `AG-CODEX` | `01a152da-1d7d-7e41` | 문서 감사 오류 정정 *** [비식별화됨] | `2026-10-19T06:29` | `2026-11-16T09:31` | `STALE` |
| `AG-CODEX` | `01a10ea5-1f40-7fd3` | WP19/WP25 복구 테스트 승인 *** [비식별화됨] | `2026-10-06T00:38` | `2026-11-16T09:31` | `STALE` |

---

## 2. 10개 등록 프로젝트 현황 (차등 STALE 정책 · 비중복 집계 적용)

| 코드 | 프로젝트명 | 운영 상태 | 기준선 상태 | Shipping 잠금 | 차등 STALE 정책 / 보고 상태 | 집계 방식 | STATUS.md 파싱 (지금/다음/막힘) | 수집 상태 / 파이프라인 최신성 | 마지막 보고 / 수집 시각 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `PRJ-BOTBOX-MCU` | **봇박스 메인보드 제어 펌웨어 (STM32F767)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STALE` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-BOTBOX-PROD` | **봇박스 제품군 (v1/v2/JR 수치기준본·안전성)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `6 / 1 / 1` | `OK` / `FRESH` | 보고 `2026-11-10T14:16`<br>수집 `2026-11-16T11:50` |
| `PRJ-ESS-CART` | **ESS 운반차 (배터리 이슈·플렉싱크 GPS)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `1 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-11-10T14:16`<br>수집 `2026-11-16T11:50` |
| `PRJ-JEJU-EXPO` | **제주 감귤박람회 (재고 6대 정비)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `STANDARD_72H(72h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `0 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-11-10T14:16`<br>수집 `2026-11-16T11:50` |
| `PRJ-JP-EXPORT` | **일본 수출 (JR 나고야 실증·유니전자·기테키)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `1 / 0 / 0` | `OK` / `FRESH` | 보고 `2026-11-10T14:16`<br>수집 `2026-11-16T11:50` |
| `PRJ-KAIST-LOC` | **KAIST 필드측위 및 VLM 데이터 수집 (Orin/ROS2)** | `ACTIVE` | `DRAFT` | OPEN | `CUSTOM(36h)` / **`FRESH`** | `DEDICATED_SOURCE` | `180 / 10 / 6` | `OK` / `FRESH` | 보고 `2026-11-16T11:30`<br>수집 `2026-11-16T11:50` |
| `PRJ-UWB-MOD` | **UWB 추종 모듈화 (L1~L4 / CAN 인터페이스)** | `ACTIVE` | `CANDIDATE` | OPEN | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `1 / 2 / 1` | `OK` / `FRESH` | 보고 `2026-11-10T14:16`<br>수집 `2026-11-16T11:50` |
| `PRJ-VAULT-DOC` | **전사 기술문서 통합 및 Obsidian/Notion 운영** | `ACTIVE` | `CANDIDATE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STALE` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-UWB-BASE` | **UWB 제품 기준선 (STM32G474 CH9)** | `MAINTENANCE` | `FROZEN` | 🔒 LOCKED | `FROZEN_EXEMPT(0h)` / **`STATIC_FROZEN`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STATIC_FROZEN` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-BOTBOX-M` | **봇박스-M 조달 (혁신시제품·국방 261-10)** | `WAITING` | `DRAFT` | OPEN | `WAITING_STATE(0h)` / **`WAITING_STATE`** | `SHARED_UNCLASSIFIED` | `SHARED_UNCLASSIFIED` | `OK` / `FRESH` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-16T11:50` |

---

## 3. STATUS.md 원본 파일별 비중복 집계 검증 (File-Level Partition)

| 스냅샷 ID | 원본 파일 경로 | 파일 유형 | 수집 상태 / 최신성 | 원본 총계 (지금/다음/막힘) | 미분류 공유(`SHARED_UNCLASSIFIED`) | 프로젝트별 비중복 분할 내역 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `SNP-20261103-0001` | `C:\Users\ryan\projects\KAIST\STATUS.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`180 / 10 / 6`** | `0건` | `PRJ-KAIST-LOC`(180/10/6) |
| `SNP-20261103-0002` | `C:\Users\ryan\projects\봇박스\STATUS.md` | `SHARED_MULTI_PROJECT` | `OK` / `FRESH` | **`10 / 5 / 4`** | `3건` | `PRJ-ESS-CART`(1/1/0), `PRJ-JP-EXPORT`(1/0/0), `PRJ-JEJU-EXPO`(0/1/0), `PRJ-BOTBOX-PROD`(6/1/1), `PRJ-UWB-MOD`(1/2/1), `SHARED_UNCLASSIFIED`(1/0/2) |

---

## 4. 관제 대상 Git Repository 읽기 전용 스냅샷 (총 15개 — 활성 6 · 동결 2 · 보관 7)
> 무관 저장소 4개(`artwa-docs`, `money-game`, `multi-agent-prompt-ops`, `project_template`)는 관제 집계에서 분리 제외됨.

| Repo ID | 저장소명 | 계층 역할 | 관제 범위 | 브랜치 | HEAD | 최근 커밋 시각 | 워킹트리 | 수집 상태 / 최신성 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| `REPO-BOTBOX-STM32` | botbox-stm32 (F767 Mainboard) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `d0677a6` | `2026-10-12T14:09` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-01-EVB` | 01_stm32-dw3000-g474re-evb | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `main` | `fca6267` | `2026-09-03T11:54` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-HOST-CORE` | uwb-host-core (Wire Harness) | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `master` | `779cd07` | `2026-10-06T14:39` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-ROOT` | UWB_STM32 (Root Governance & Contracts) | `ROOT_GOVERNANCE` | `MONITORED_ACTIVE` | `main` | `4a7cacd` | `2026-10-20T09:25` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-VIS` | uwb-visualization (Telemetry & HIL Logger) | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `main` | `50fdaa7` | `2026-10-23T17:20` | `DIRTY (4)` | `OK` / `FRESH` |
| `REPO-VAULT-MAIN` | TheRobotics (Obsidian Vault) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `6777254` | `2026-11-16T11:32` | `DIRTY (3)` | `OK` / `FRESH` |
| `REPO-UWB-02-PROD` | 02_stm32-dw3000-g474re (Product FW SSOT) | `NESTED_INDEPENDENT` | `MONITORED_FROZEN` | `main` | `a5400ef` | `2026-11-12T18:01` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-UWB-03-CUST` | 03_stm32-dw3000-G474RE-customer (Export Only) | `NESTED_INDEPENDENT` | `MONITORED_FROZEN` | `main` | `6695d03` | `2026-10-06T16:16` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-LEG-BOTBOX3000` | botbox-uwb-3000 (Legacy) | `STANDALONE` | `ARCHIVED_LEGACY` | `main` | `9e2a581` | `2025-06-18T15:21` | `DIRTY (4)` | `OK` / `STATIC_FROZEN` |
| `REPO-LEG-ESP` | esp_uwb (Legacy) | `STANDALONE` | `ARCHIVED_LEGACY` | `main` | `3b1a872` | `2025-09-01T15:56` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-LEG-PICO` | pico-dw3000 (Legacy v1) | `STANDALONE` | `ARCHIVED_LEGACY` | `main` | `109f195` | `2026-04-20T15:49` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-F746` | stm32-dw3000-F746ZG | `STANDALONE` | `ARCHIVED_LEGACY` | `dev` | `a82f959` | `2026-02-02T17:57` | `DIRTY (1)` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-MULTI` | UWB_Multi-Ranging_DW3000 | `STANDALONE` | `ARCHIVED_LEGACY` | `multiranging` | `f207e25` | `2021-12-13T17:15` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-POS` | positioning-system-stm32-dwm3000 | `STANDALONE` | `ARCHIVED_LEGACY` | `master` | `9bbd5f8` | `2023-09-25T19:47` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-SNIFFER` | uwb-sniffer | `STANDALONE` | `ARCHIVED_LEGACY` | `main` | `f102de4` | `2022-03-02T15:40` | `CLEAN` | `OK` / `STATIC_FROZEN` |

---

## 5. 최근 통합 Timeline (최근 15건 — 발생 시각 vs 수집 시각 분리)
> `OBSERVED_GIT_COMMIT` 이벤트는 Git 커밋 관측 사실만 기록하며 작업 완료(`COMPLETED`)나 테스트 통과로 단정하지 않습니다.

| 이벤트 유형 | 프로젝트 | AI 그룹 | 제목 | 발생 시각(`occurred_at`) | 검증 수준(`verification_level`) |
| :---: | :---: | :---: | :--- | :---: | :---: |
| `OBSERVED_GIT_COMMIT` | `PRJ-KAIST-LOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 6777254): docs(md-auto): WORK-20261116-1130-KAIST-KAIST 반영 | `2026-11-16T11:32` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `STATUS_MD_CHANGED` | `PRJ-KAIST-LOC` | `AG-GROKBOT` | [STATUS.md 갱신 감지] KAIST (지금 180 / 다음 10 / 막힘 6) | `2026-11-16T11:30` | `AGENT_SELF_REPORT` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] 수집 AL4 출하 경로 원문 *** [비식별화됨] (세션 ID: 01a1e1c3...) | `2026-11-16T00:31` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 5d1881f): chore(vault): Obsidian Git 자동 커밋 방식 변경(편집 후 60분)·레이아웃 파일 ignore | `2026-11-12T18:01` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ a5400ef): fix(uwb): validate stored CRC before role recovery | `2026-11-12T18:01` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 68c97b8): docs(md-auto): WORK-20261112-1753-IBO-UWB 반영 | `2026-11-12T17:57` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ 9f68d3c): docs(uwb): freeze CH9 25 Hz RR N=1 hardware baseline | `2026-11-12T13:30` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 30be650): vault: 2026-11-12 11:57:35 | `2026-11-12T11:57` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ 5159db2): fix(uwb): preserve valid distance at tick zero | `2026-11-12T11:53` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ 1731f44): fix(uwb): defer CAN start until RR config is accepted | `2026-11-12T11:14` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ b9ded1e): fix(uwb): require valid persisted configuration for RR boot | `2026-11-12T10:53` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ 1766fc5): docs(uwb): guide CAN distance receiver integration | `2026-11-12T10:32` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ b29f653): feat(uwb): add CAN distance receiver reference parser | `2026-11-12T10:26` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ 80d8c15): fix(uwb): enforce 25 Hz distance CAN contract | `2026-11-12T09:51` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (main @ 851c87f): fix(uwb): preserve distance freshness across hold and recovery | `2026-11-12T09:35` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
