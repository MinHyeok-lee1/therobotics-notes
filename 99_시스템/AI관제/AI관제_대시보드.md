---
type: note
status: 진행
team:
  - 공통
created: 2026-12-14
updated: 2026-12-14T11:14:36+09:00
tags:
  - 시스템/AI관제
---

# AI Development Control Center — 통합 관제 대시보드 (Obsidian View v2.3 Phase 2B)

- **최종 동기화 시각**: `2026-12-14T11:14:36+09:00`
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
- **차등 STALE 기준 대비 보고 미갱신 (`REPORT_STALE`)**: `4개 프로젝트` — `PRJ-BOTBOX-MCU`(24h 기준), `PRJ-ESS-CART`(24h 기준), `PRJ-KAIST-LOC`(36h 기준), `PRJ-UWB-MOD`(24h 기준)

---

## 1. 3대 AI 그룹 상태 및 관측된 활동 메타데이터 (프로세스 생존 vs 작업 상태 분리)

| AI 그룹 ID | 명칭 | 실행 형태 | 프로세스 상태 | 실시간 작업 상태 | 마지막 관측 활동 시각 | 수집 상태 / 최신성 | 수집 시각 | 데이터 출처 | 신뢰 수준 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `AG-ANTIGRAVITY` | Antigravity + Gemini (기술문서/볼트) | `IDE_AGENT` | **`RUNNING`** | `UNKNOWN` | `2026-12-14T11:09` | `OK` / `FRESH` | `2026-12-14T11:14` | Windows tasklist (antigravity.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-CODEX` | Codex + Claude (임베디드/UWB) | `DESKTOP_APP` | **`RUNNING`** | `UNKNOWN` | `2026-12-14T02:05` | `OK` / `FRESH` | `2026-12-14T11:14` | Windows tasklist (codex.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-GROKBOT` | Grokbot + Claude (필드/로봇/운영) | `CLOUD_GATEWAY_APP` | **`RUNNING`** | `UNKNOWN` | `2026-12-11T13:24` | `OK` / `FRESH` | `2026-12-14T11:14` | Windows tasklist (grok bot.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |

### AI 세션/파일 관측 메타데이터 (Codex `session_index.jsonl` 비식별 제목 및 파일 시각 분리)
| AI 그룹 | 세션/소스 ID | 비식별 제목(`masked_thread_name`) | 세션 기록 시각(`session_updated_at`) | 파일 수정 시각(`index_file_mtime`) | 최신성 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| `AG-ANTIGRAVITY` | `ANTIGRAVITY-VAULT-` | Obsidian 99_시스템/AI관제 문서 동기화 및 통합 아키텍처 관제 *** [비식별화됨] | `2026-12-14T11:09` | `2026-12-14T11:09` | `FRESH` |
| `AG-CODEX` | `01a2724c-a9e4-7071` | Guardian review *** [비식별화됨] | `2026-12-14T02:05` | `2026-12-14T11:05` | `FRESH` |
| `AG-CODEX` | `01a271e9-6b30-77e3` | PDoA 기반 위치 추정 고도화 *** [비식별화됨] | `2026-12-14T00:17` | `2026-12-14T11:05` | `FRESH` |
| `AG-CODEX` | `01a271df-8428-7361` | Guardian review *** [비식별화됨] | `2026-12-14T00:06` | `2026-12-14T11:05` | `FRESH` |
| `AG-CODEX` | `01a271dd-6da1-7563` | Guardian review *** [비식별화됨] | `2026-12-14T00:04` | `2026-12-14T11:05` | `FRESH` |
| `AG-CODEX` | `01a26446-e4e2-7531` | Guardian review *** [비식별화됨] | `2026-12-11T08:44` | `2026-12-14T11:05` | `STALE` |
| `AG-CODEX` | `01a26434-5290-75f3` | Guardian review *** [비식별화됨] | `2026-12-11T08:24` | `2026-12-14T11:05` | `STALE` |
| `AG-CODEX` | `01a26432-2265-7991` | Guardian review *** [비식별화됨] | `2026-12-11T08:22` | `2026-12-14T11:05` | `STALE` |

---

## 2. 10개 등록 프로젝트 현황 (차등 STALE 정책 · 비중복 집계 적용)

| 코드 | 프로젝트명 | 운영 상태 | 기준선 상태 | Shipping 잠금 | 차등 STALE 정책 / 보고 상태 | 집계 방식 | STATUS.md 파싱 (지금/다음/막힘) | 수집 상태 / 파이프라인 최신성 | 마지막 보고 / 수집 시각 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `PRJ-BOTBOX-MCU` | **봇박스 메인보드 제어 펌웨어 (STM32F767)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STALE` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-BOTBOX-PROD` | **봇박스 제품군 (v1/v2/JR 수치기준본·안전성)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `7 / 1 / 1` | `OK` / `FRESH` | 보고 `2026-12-11T13:24`<br>수집 `2026-12-14T11:14` |
| `PRJ-ESS-CART` | **ESS 운반차 (배터리 이슈·플렉싱크 GPS)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `1 / 0 / 0` | `OK` / `FRESH` | 보고 `2026-12-11T13:24`<br>수집 `2026-12-14T11:14` |
| `PRJ-JEJU-EXPO` | **제주 감귤박람회 (재고 6대 정비)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `0 / 0 / 0` | `OK` / `FRESH` | 보고 `2026-12-11T13:24`<br>수집 `2026-12-14T11:14` |
| `PRJ-JP-EXPORT` | **일본 수출 (JR 나고야 실증·유니전자·기테키)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `1 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-12-11T13:24`<br>수집 `2026-12-14T11:14` |
| `PRJ-KAIST-LOC` | **KAIST 필드측위 및 VLM 데이터 수집 (Orin/ROS2)** | `ACTIVE` | `DRAFT` | OPEN | `CUSTOM(36h)` / **`REPORT_STALE`** | `DEDICATED_SOURCE` | `213 / 10 / 6` | `OK` / `FRESH` | 보고 `2026-11-17T10:48`<br>수집 `2026-12-14T11:14` |
| `PRJ-UWB-MOD` | **UWB 추종 모듈화 (L1~L4 / CAN 인터페이스)** | `ACTIVE` | `CANDIDATE` | OPEN | `INTENSIVE_24H(24h)` / **`REPORT_STALE`** | `SHARED_PREFIX_PARSED` | `4 / 7 / 4` | `OK` / `FRESH` | 보고 `2026-12-11T13:24`<br>수집 `2026-12-14T11:14` |
| `PRJ-VAULT-DOC` | **전사 기술문서 통합 및 Obsidian/Notion 운영** | `ACTIVE` | `CANDIDATE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STALE` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-UWB-BASE` | **UWB 제품 기준선 (STM32G474 CH9)** | `MAINTENANCE` | `FROZEN` | 🔒 LOCKED | `FROZEN_EXEMPT(0h)` / **`STATIC_FROZEN`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STATIC_FROZEN` | 보고 `2026-11-03T18:30`<br>수집 `2026-11-03T18:30` |
| `PRJ-BOTBOX-M` | **봇박스-M 조달 (혁신시제품·국방 261-10)** | `WAITING` | `DRAFT` | OPEN | `WAITING_STATE(0h)` / **`WAITING_STATE`** | `SHARED_UNCLASSIFIED` | `SHARED_UNCLASSIFIED` | `OK` / `FRESH` | 보고 `2026-11-03T18:30`<br>수집 `2026-12-14T11:14` |

---

## 3. STATUS.md 원본 파일별 비중복 집계 검증 (File-Level Partition)

| 스냅샷 ID | 원본 파일 경로 | 파일 유형 | 수집 상태 / 최신성 | 원본 총계 (지금/다음/막힘) | 미분류 공유(`SHARED_UNCLASSIFIED`) | 프로젝트별 비중복 분할 내역 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `SNP-20261103-0001` | `C:\Users\ryan\projects\KAIST\STATUS.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`213 / 10 / 6`** | `0건` | `PRJ-KAIST-LOC`(213/10/6) |
| `SNP-20261103-0002` | `C:\Users\ryan\projects\봇박스\STATUS.md` | `SHARED_MULTI_PROJECT` | `OK` / `FRESH` | **`15 / 13 / 7`** | `8건` | `PRJ-ESS-CART`(1/0/0), `PRJ-JP-EXPORT`(1/1/0), `PRJ-BOTBOX-PROD`(7/1/1), `PRJ-UWB-MOD`(4/7/4), `SHARED_UNCLASSIFIED`(2/4/2) |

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
| `REPO-VAULT-MAIN` | TheRobotics (Obsidian Vault) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `2a91fc4` | `2026-12-11T17:57` | `DIRTY (3)` | `OK` / `FRESH` |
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
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] Guardian review *** [비식별화됨] (세션 ID: 01a2724c...) | `2026-12-14T02:05` | `OBSERVED_SESSION_META_ONLY` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] PDoA 기반 위치 추정 고도화 *** [비식별화됨] (세션 ID: 01a271e9...) | `2026-12-14T00:17` | `OBSERVED_SESSION_META_ONLY` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] Guardian review *** [비식별화됨] (세션 ID: 01a271df...) | `2026-12-14T00:06` | `OBSERVED_SESSION_META_ONLY` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] Guardian review *** [비식별화됨] (세션 ID: 01a271dd...) | `2026-12-14T00:04` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-KAIST-LOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 2a91fc4): docs(daily): 12/11 Ibo 17:55 관찰 — KAIST STATUS 13:28·13:47 재수정, uwb-visualization 연구 커밋 16건 반영 | `2026-12-11T17:57` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 4d3370d): docs(botbox): 봇박스 v2 현장확인 체크리스트 출처·용도 블록에 용도 한 줄 추가(12/11 13:47 본부장 지시, Ibo 전달) | `2026-12-11T13:49` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ cf88142): docs(본부운영): 본부장 기본 정보 노트 저장(12/11 13:46 본부장 지시, Ibo 전달) | `2026-12-11T13:49` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-BOTBOX-PROD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 37c69a7): docs(milestone): 12/11 본부장 답변 반영 — BOTBOX-M 2027-01-31 임시·이브이텍 STOP 메모·ESS 플렉싱크 중단(Ibo 전달) | `2026-12-11T13:31` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ e3e0223): docs(botbox): 봇박스 v2 현장 확인 체크리스트 양식 저장 | `2026-12-11T13:30` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 80bae5f): docs(botbox): 12/11 BBX STATUS 갱신 기록 반영(출고·이브이텍 STOP·ESS 퀀텀 보류 등, Ibo 전달) | `2026-12-11T13:28` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-ESS-CART` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 99aa6d7): docs(milestone): 11월 마감 마일스톤 3건 상태 정리·12월 말 일정 2건 반영(12/11 본부장 지시, Ibo 전달) | `2026-12-11T13:25` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `STATUS_MD_CHANGED` | `-` | `AG-GROKBOT` | [STATUS.md 갱신 감지] 봇박스 공유 상태파일 (지금 15 / 다음 13 / 막힘 7 / 미분류 8) | `2026-12-11T13:24` | `AGENT_SELF_REPORT` |
| `STATUS_MD_CHANGED` | `-` | `AG-GROKBOT` | [STATUS.md 갱신 감지] 봇박스 공유 상태파일 (지금 15 / 다음 13 / 막힘 7 / 미분류 8) | `2026-12-11T13:24` | `AGENT_SELF_REPORT` |
| `OBSERVED_GIT_COMMIT` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ a41b30a): backup(자동): 3 files - M 99_시스템/AI관제/AI관제_대시보드.md 99_시스템/AI관제/AI관제_작업목록.md 99_시스템/AI관제/_README.md | `2026-12-11T09:09` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `AI_SESSION_METADATA_UPDATED` | `-` | `AG-CODEX` | [Codex 세션 인덱스 관측] Guardian review *** [비식별화됨] (세션 ID: 01a26446...) | `2026-12-11T08:44` | `OBSERVED_SESSION_META_ONLY` |
