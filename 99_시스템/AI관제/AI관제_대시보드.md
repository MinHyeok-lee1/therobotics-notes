---
type: note
status: 진행
team:
  - 공통
created: 2026-12-11
updated: 2026-12-11T09:06:38+09:00
tags:
  - 시스템/AI관제
---

# AI Development Control Center — 통합 관제 대시보드 (Obsidian View v2.3 Phase 2B)

- **최종 동기화 시각**: `2026-12-11T09:06:38+09:00`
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
- **차등 STALE 기준 대비 보고 미갱신 (`REPORT_STALE`)**: `7개 프로젝트` — `PRJ-BOTBOX-MCU`(24h 기준), `PRJ-BOTBOX-PROD`(72h 기준), `PRJ-ESS-CART`(24h 기준), `PRJ-JEJU-EXPO`(72h 기준), `PRJ-JP-EXPORT`(72h 기준), `PRJ-KAIST-LOC`(36h 기준), `PRJ-UWB-MOD`(24h 기준)

---

## 1. 3대 AI 그룹 상태 및 관측된 활동 메타데이터 (프로세스 생존 vs 작업 상태 분리)

| AI 그룹 ID | 명칭 | 실행 형태 | 프로세스 상태 | 실시간 작업 상태 | 마지막 관측 활동 시각 | 수집 상태 / 최신성 | 수집 시각 | 데이터 출처 | 신뢰 수준 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `AG-ANTIGRAVITY` | Antigravity + Gemini (기술문서/볼트) | `IDE_AGENT` | **`RUNNING`** | `UNKNOWN` | `2026-12-11T09:01` | `OK` / `FRESH` | `2026-12-11T09:06` | Windows tasklist (antigravity.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-CODEX` | Codex + Claude (임베디드/UWB) | `DESKTOP_APP` | **`RUNNING`** | `UNKNOWN` | `2026-12-10T23:54` | `OK` / `FRESH` | `2026-12-11T09:06` | Windows tasklist (codex.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-GROKBOT` | Grokbot + Claude (필드/로봇/운영) | `CLOUD_GATEWAY_APP` | **`RUNNING`** | `UNKNOWN` | `2026-11-20T17:03` | `OK` / `FRESH` | `2026-12-11T09:06` | Windows tasklist (grok bot.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |

### AI 세션/파일 관측 메타데이터 (Codex `session_index.jsonl` 비식별 제목 및 파일 시각 분리)
| AI 그룹 | 세션/소스 ID | 비식별 제목(`masked_thread_name`) | 세션 기록 시각(`session_updated_at`) | 파일 수정 시각(`index_file_mtime`) | 최신성 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| `AG-ANTIGRAVITY` | `ANTIGRAVITY-VAULT-` | Obsidian 99_시스템/AI관제 문서 동기화 및 통합 아키텍처 관제 *** [비식별화됨] | `2026-12-11T09:01` | `2026-12-11T09:01` | `FRESH` |
| `AG-CODEX` | `01a26261-3dc4-79e1` | Complete RC2 review... *** [비식별화됨] | `2026-12-10T23:54` | `2026-12-11T08:54` | `FRESH` |
| `AG-CODEX` | `01a25d90-07fb-7b53` | 이어받아 RC2 인수 검증 *** [비식별화됨] | `2026-12-10T01:28` | `2026-12-11T08:54` | `FRESH` |
| `AG-CODEX` | `01a259a9-8ddc-76c3` | Temporal Z 부분 근거 비교... *** [비식별화됨] | `2026-12-09T07:16` | `2026-12-11T08:54` | `STALE` |
| `AG-CODEX` | `01a258fb-ec32-77e0` | A2 Z-PDoA 연속 위상 분석 재... *** [비식별화됨] | `2026-12-09T04:07` | `2026-12-11T08:54` | `STALE` |
| `AG-CODEX` | `01a2587a-1f09-7f31` | Guardian review *** [비식별화됨] | `2026-12-09T01:45` | `2026-12-11T08:54` | `STALE` |
| `AG-CODEX` | `01a25869-60b3-7e32` | 개선 A2 Z-PDoA 수직 추정 *** [비식별화됨] | `2026-12-09T01:27` | `2026-12-11T08:54` | `STALE` |
| `AG-CODEX` | `01a25850-a038-7781` | Guardian review *** [비식별화됨] | `2026-12-09T01:00` | `2026-12-11T08:54` | `STALE` |

---

## 2. 10개 등록 프로젝트 현황 (차등 STALE 정책 · 비중복 집계 적용)

| 코드 | 프로젝트명 | 운영 상태 | 기준선 상태 | Shipping 잠금 | 차등 STALE 정책 / 보고 상태 | 집계 방식 | STATUS.md 파싱 (지금/다음/막힘) | 수집 상태 / 파이프라인 최신성 | 마지막 보고 / 수집 시각 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `PRJ-BOTBOX-MCU` | **봇박스 메인보드 제어 펌웨어 (STM32F767)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STALE` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-BOTBOX-PROD` | **봇박스 제품군 (v1/v2/JR 수치기준본·안전성)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `6 / 1 / 1` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-11T09:06` |
| `PRJ-ESS-CART` | **ESS 운반차 (배터리 이슈·플렉싱크 GPS)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `1 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-11T09:06` |
| `PRJ-JEJU-EXPO` | **제주 감귤박람회 (재고 6대 정비)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `STANDARD_72H(72h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `0 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-11T09:06` |
| `PRJ-JP-EXPORT` | **일본 수출 (JR 나고야 실증·유니전자·기테키)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `1 / 0 / 0` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-11T09:06` |
| `PRJ-KAIST-LOC` | **KAIST 필드측위 및 VLM 데이터 수집 (Orin/ROS2)** | `ACTIVE` | `DRAFT` | OPEN | `CUSTOM(36h)` / **`REPORT_STALE`** | `DEDICATED_SOURCE` | `202 / 10 / 6` | `OK` / `FRESH` | 보고 `2026-11-17T10:48`<br>수집 `2026-12-11T09:06` |
| `PRJ-UWB-MOD` | **UWB 추종 모듈화 (L1~L4 / CAN 인터페이스)** | `ACTIVE` | `CANDIDATE` | OPEN | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `3 / 5 / 2` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-11T09:06` |
| `PRJ-VAULT-DOC` | **전사 기술문서 통합 및 Obsidian/Notion 운영** | `ACTIVE` | `CANDIDATE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STALE` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-UWB-BASE` | **UWB 제품 기준선 (STM32G474 CH9)** | `MAINTENANCE` | `FROZEN` | 🔒 LOCKED | `FROZEN_EXEMPT(0h)` / **`STATIC_FROZEN`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STATIC_FROZEN` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-BOTBOX-M` | **봇박스-M 조달 (혁신시제품·국방 261-10)** | `WAITING` | `DRAFT` | OPEN | `WAITING_STATE(0h)` / **`WAITING_STATE`** | `SHARED_UNCLASSIFIED` | `SHARED_UNCLASSIFIED` | `OK` / `FRESH` | 보고 `2026-11-03T18:30`<br>수집 `2026-12-11T09:06` |

---

## 3. STATUS.md 원본 파일별 비중복 집계 검증 (File-Level Partition)

| 스냅샷 ID | 원본 파일 경로 | 파일 유형 | 수집 상태 / 최신성 | 원본 총계 (지금/다음/막힘) | 미분류 공유(`SHARED_UNCLASSIFIED`) | 프로젝트별 비중복 분할 내역 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `SNP-20261103-0001` | `C:\Users\ryan\projects\KAIST\STATUS.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`202 / 10 / 6`** | `0건` | `PRJ-KAIST-LOC`(202/10/6) |
| `SNP-20261103-0002` | `C:\Users\ryan\projects\봇박스\STATUS.md` | `SHARED_MULTI_PROJECT` | `OK` / `FRESH` | **`12 / 8 / 5`** | `3건` | `PRJ-ESS-CART`(1/1/0), `PRJ-JP-EXPORT`(1/0/0), `PRJ-JEJU-EXPO`(0/1/0), `PRJ-BOTBOX-PROD`(6/1/1), `PRJ-UWB-MOD`(3/5/2), `SHARED_UNCLASSIFIED`(1/0/2) |

---

## 4. 관제 대상 Git Repository 읽기 전용 스냅샷 (총 15개 — 활성 6 · 동결 2 · 보관 7)
> 무관 저장소 4개(`artwa-docs`, `money-game`, `multi-agent-prompt-ops`, `project_template`)는 관제 집계에서 분리 제외됨.

| Repo ID | 저장소명 | 계층 역할 | 관제 범위 | 브랜치 | HEAD | 최근 커밋 시각 | 워킹트리 | 수집 상태 / 최신성 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| `REPO-BOTBOX-STM32` | botbox-stm32 (F767 Mainboard) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `d0677a6` | `2026-10-12T14:09` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-01-EVB` | 01_stm32-dw3000-g474re-evb | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `main` | `fca6267` | `2026-09-03T11:54` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-HOST-CORE` | uwb-host-core (Wire Harness) | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `master` | `779cd07` | `2026-10-06T14:39` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-ROOT` | UWB_STM32 (Root Governance & Contracts) | `ROOT_GOVERNANCE` | `MONITORED_ACTIVE` | `main` | `4a7cacd` | `2026-10-20T09:25` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-VIS` | uwb-visualization (Telemetry & HIL Logger) | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `main` | `5362572` | `2026-12-07T18:18` | `DIRTY (17)` | `OK` / `FRESH` |
| `REPO-VAULT-MAIN` | TheRobotics (Obsidian Vault) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `07b2ac8` | `2026-12-10T17:57` | `DIRTY (3)` | `OK` / `FRESH` |
| `REPO-UWB-02-PROD` | 02_stm32-dw3000-g474re (Product FW SSOT) | `NESTED_INDEPENDENT` | `MONITORED_FROZEN` | `codex/hold-window-25hz` | `a5400ef` | `2026-11-12T18:01` | `CLEAN` | `OK` / `STATIC_FROZEN` |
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
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] Complete RC2 review... *** [비식별화됨] (세션 ID: 01a26261...) | `2026-12-10T23:54` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 07b2ac8): docs(uwb): 12/10 A2 RF2 적용·재확인, A1 고정 포트·CPERR 작업 기록 4건 반영 | `2026-12-10T17:57` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ aeb65c7): docs(uwb): 12/10 Ibo 관찰(1800) 연구 브랜치 f0e92e5·57f1700 반영 | `2026-12-10T17:53` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] 이어받아 RC2 인수 검증 *** [비식별화됨] (세션 ID: 01a25d90...) | `2026-12-10T01:28` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ a882237): docs(md-auto): WORK-20261209-1809-UWB-rf2-zpdoa 외 1건 반영 | `2026-12-09T18:50` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ ddbef52): docs(uwb): 12/09 Ibo 관찰(1800) viz 연구 브랜치 9044897 반영 | `2026-12-09T18:02` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] Temporal Z 부분 근거 비교... *** [비식별화됨] (세션 ID: 01a259a9...) | `2026-12-09T07:16` | `OBSERVED_SESSION_META_ONLY` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] A2 Z-PDoA 연속 위상 분석 재... *** [비식별화됨] (세션 ID: 01a258fb...) | `2026-12-09T04:07` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 899741d): docs(uwb): 12/08 Ibo 관찰(1758) 연구 브랜치 9c9b353·ec6f8bb·39247c2 반영 | `2026-12-08T18:01` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] uwb-visualization (Telemetry & HIL Logger) (main @ 5362572): docs(agents): Front/Rear NO-GO 범위를 PDoA·위상 기반으로 한정 명시 (12/7 결정) | `2026-12-07T18:18` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 8461d2c): docs(uwb): 12/03 Ibo 관찰(1755) 연구 브랜치 787e2c1·5ed7a18 반영 | `2026-12-03T17:54` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `AI_SESSION_METADATA_UPDATED` | `PRJ-UWB-MOD` | `AG-CODEX` | [Codex 세션 인덱스 관측] 완료되지 않은 UWB 공간 시각화 이... *** [비식별화됨] (세션 ID: 01a2398c...) | `2026-12-03T01:37` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 7d0ddee): docs(uwb): 12/02 XZ PDoA+Dual-TWR 연구 문서 5종 요약 반영 | `2026-12-02T17:58` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ cfea554): docs(uwb): 12/02 Ibo 관찰(1800) viz 연구 브랜치 7cabfb4 반영 | `2026-12-02T17:55` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `AI_SESSION_METADATA_UPDATED` | `PRJ-UWB-MOD` | `AG-CODEX` | [Codex 세션 인덱스 관측] 구현 UWB Backend DM1–D... *** [비식별화됨] (세션 ID: 01a234b6...) | `2026-12-02T03:04` | `OBSERVED_SESSION_META_ONLY` |
