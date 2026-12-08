---
type: note
status: 진행
team:
  - 공통
created: 2026-12-08
updated: 2026-12-08T10:45:52+09:00
tags:
  - 시스템/AI관제
---

# AI Development Control Center — 통합 관제 대시보드 (Obsidian View v2.3 Phase 2B)

- **최종 동기화 시각**: `2026-12-08T10:45:52+09:00`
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
- **차등 STALE 기준 대비 보고 미갱신 (`REPORT_STALE`)**: `0개 프로젝트` — 없음

---

## 1. 3대 AI 그룹 상태 및 관측된 활동 메타데이터 (프로세스 생존 vs 작업 상태 분리)

| AI 그룹 ID | 명칭 | 실행 형태 | 프로세스 상태 | 실시간 작업 상태 | 마지막 관측 활동 시각 | 수집 상태 / 최신성 | 수집 시각 | 데이터 출처 | 신뢰 수준 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `AG-ANTIGRAVITY` | Antigravity + Gemini (기술문서/볼트) | `IDE_AGENT` | **`RUNNING`** | `UNKNOWN` | `2026-12-08T10:45` | `OK` / `FRESH` | `2026-12-08T10:45` | Windows tasklist (antigravity.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-CODEX` | Codex + Claude (임베디드/UWB) | `DESKTOP_APP` | **`RUNNING`** | `UNKNOWN` | `2026-12-08T10:45` | `OK` / `FRESH` | `2026-12-08T10:45` | Windows tasklist (codex.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |
| `AG-GROKBOT` | Grokbot + Claude (필드/로봇/운영) | `CLOUD_GATEWAY_APP` | **`RUNNING`** | `UNKNOWN` | `2026-12-01T08:58` | `OK` / `FRESH` | `2026-12-08T10:45` | Windows tasklist (grok bot.exe); work_activity=UNKNOWN (No forced wrapper) | `OBSERVED_PROCESS` |

### AI 세션/파일 관측 메타데이터 (Codex `session_index.jsonl` 비식별 제목 및 파일 시각 분리)
| AI 그룹 | 세션/소스 ID | 비식별 제목(`masked_thread_name`) | 세션 기록 시각(`session_updated_at`) | 파일 수정 시각(`index_file_mtime`) | 최신성 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| `AG-ANTIGRAVITY` | `ANTIGRAVITY-VAULT-` | Obsidian 99_시스템/AI관제 문서 동기화 및 통합 아키텍처 관제 *** [비식별화됨] | `2026-12-08T09:33` | `2026-12-08T09:33` | `FRESH` |
| `AG-CODEX` | `01a2398c-5579-7d13` | 완료되지 않은 UWB 공간 시각화 이... *** [비식별화됨] | `2026-12-03T01:37` | `2026-12-03T10:37` | `STALE` |
| `AG-CODEX` | `01a234b6-18be-7883` | 구현 UWB Backend DM1–D... *** [비식별화됨] | `2026-12-02T03:04` | `2026-12-03T10:37` | `STALE` |
| `AG-CODEX` | `01a234a7-3aff-7f23` | Guardian review *** [비식별화됨] | `2026-12-02T02:48` | `2026-12-03T10:37` | `STALE` |
| `AG-CODEX` | `01a2349f-c600-7653` | Guardian review *** [비식별화됨] | `2026-12-02T02:40` | `2026-12-03T10:37` | `STALE` |
| `AG-CODEX` | `01a23285-1b7b-7fb1` | D12 RF 미수신 조사 *** [비식별화됨] | `2026-12-01T16:51` | `2026-12-03T10:37` | `STALE` |
| `AG-CODEX` | `01a1f62e-d0ac-7b53` | 지능형 UWB 센싱 R&D 이어가기 *** [비식별화됨] | `2026-11-19T23:40` | `2026-12-03T10:37` | `STALE` |
| `AG-CODEX` | `01a1e324-f79c-7d71` | Execute UWB_STM32 cl... *** [비식별화됨] | `2026-11-16T06:57` | `2026-12-03T10:37` | `STALE` |

---

## 2. 10개 등록 프로젝트 현황 (차등 STALE 정책 · 비중복 집계 적용)

| 코드 | 프로젝트명 | 운영 상태 | 기준선 상태 | Shipping 잠금 | 차등 STALE 정책 / 보고 상태 | 집계 방식 | STATUS.md 파싱 (지금/다음/막힘) | 수집 상태 / 파이프라인 최신성 | 마지막 보고 / 수집 시각 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `PRJ-ADE` | **TheRobotics ADE 개발 및 운영** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `FRESH` | 보고 `2026-12-08T10:45`<br>수집 `2026-12-08T10:45` |
| `PRJ-BOTBOX-MCU` | **봇박스 메인보드 제어 펌웨어 (STM32F767)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `INTENSIVE_24H(24h)` / **`FRESH`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `FRESH` | 보고 `2026-12-08T10:45`<br>수집 `2026-12-08T10:45` |
| `PRJ-BOTBOX-PROD` | **봇박스 제품군 (v1/v2/JR 수치기준본·안전성)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `6 / 1 / 1` | `OK` / `FRESH` | 보고 `2026-11-20T17:56`<br>수집 `2026-12-08T10:45` |
| `PRJ-ESS-CART` | **ESS 운반차 (배터리 이슈·플렉싱크 GPS)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `INTENSIVE_24H(24h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `1 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-11-20T17:56`<br>수집 `2026-12-08T10:45` |
| `PRJ-JEJU-EXPO` | **제주 감귤박람회 (재고 6대 정비)** | `ACTIVE` | `NOT_APPLICABLE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `0 / 1 / 0` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-08T10:45` |
| `PRJ-JP-EXPORT` | **일본 수출 (JR 나고야 실증·유니전자·기테키)** | `ACTIVE` | `CANDIDATE` | 🔒 LOCKED | `STANDARD_72H(72h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `1 / 0 / 0` | `OK` / `FRESH` | 보고 `2026-11-20T17:03`<br>수집 `2026-12-08T10:45` |
| `PRJ-KAIST-LOC` | **KAIST 필드측위 및 VLM 데이터 수집 (Orin/ROS2)** | `ACTIVE` | `DRAFT` | OPEN | `INTENSIVE_24H(24h)` / **`FRESH`** | `DEDICATED_SOURCE` | `202 / 10 / 6` | `OK` / `FRESH` | 보고 `2026-12-01T18:00`<br>수집 `2026-12-08T10:45` |
| `PRJ-UWB-MOD` | **UWB 추종 모듈화 (L1~L4 / CAN 인터페이스)** | `ACTIVE` | `CANDIDATE` | OPEN | `INTENSIVE_24H(24h)` / **`FRESH`** | `SHARED_PREFIX_PARSED` | `3 / 5 / 2` | `OK` / `FRESH` | 보고 `2026-12-07T17:56`<br>수집 `2026-12-08T10:45` |
| `PRJ-VAULT-DOC` | **전사 기술문서 통합 및 Obsidian/Notion 운영** | `ACTIVE` | `CANDIDATE` | OPEN | `STANDARD_72H(72h)` / **`FRESH`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `FRESH` | 보고 `2026-12-08T10:45`<br>수집 `2026-12-08T10:45` |
| `PRJ-UWB-BASE` | **UWB 제품 기준선 (STM32G474 CH9)** | `MAINTENANCE` | `FROZEN` | 🔒 LOCKED | `FROZEN_EXEMPT(0h)` / **`STATIC_FROZEN`** | `DEDICATED_SOURCE` | `DEDICATED_SOURCE` | `OK` / `STATIC_FROZEN` | 보고 `2026-12-08T10:45`<br>수집 `2026-12-08T10:45` |
| `PRJ-BOTBOX-M` | **봇박스-M 조달 (혁신시제품·국방 261-10)** | `WAITING` | `DRAFT` | OPEN | `WAITING_STATE(0h)` / **`WAITING_STATE`** | `SHARED_UNCLASSIFIED` | `SHARED_UNCLASSIFIED` | `OK` / `FRESH` | 보고 `2026-12-08T10:45`<br>수집 `2026-12-08T10:45` |

---

## 3. STATUS.md 원본 파일별 비중복 집계 검증 (File-Level Partition)

| 스냅샷 ID | 원본 파일 경로 | 파일 유형 | 수집 상태 / 최신성 | 원본 총계 (지금/다음/막힘) | 미분류 공유(`SHARED_UNCLASSIFIED`) | 프로젝트별 비중복 분할 내역 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `SNAP-HUB-PRJ-BOTBOX-PROD` | `C:\Users\ryan\Desktop\Notepad\TheRobotics\02_프로젝트\봇박스제품\봇박스제품_허브.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`10 / 0 / 0`** | `0건` | `PRJ-BOTBOX-PROD`(10/0/0) |
| `SNAP-HUB-PRJ-ESS-CART` | `C:\Users\ryan\Desktop\Notepad\TheRobotics\02_프로젝트\ESS운반차\ESS운반차_허브.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`5 / 0 / 0`** | `0건` | `PRJ-ESS-CART`(5/0/0) |
| `SNAP-HUB-PRJ-KAIST-LOC` | `C:\Users\ryan\Desktop\Notepad\TheRobotics\02_프로젝트\KAIST필드측위\KAIST필드측위_허브.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`4 / 0 / 1`** | `0건` | `PRJ-KAIST-LOC`(4/0/1) |
| `SNAP-HUB-PRJ-UWB-BASE` | `C:\Users\ryan\Desktop\Notepad\TheRobotics\02_프로젝트\UWB제품기준선\UWB제품기준선_허브.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`0 / 0 / 3`** | `0건` | `PRJ-UWB-BASE`(0/0/3) |
| `SNAP-HUB-PRJ-UWB-MOD` | `C:\Users\ryan\Desktop\Notepad\TheRobotics\02_프로젝트\UWB모듈화\UWB모듈화_허브.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`17 / 0 / 15`** | `0건` | `PRJ-UWB-MOD`(17/0/15) |
| `SNP-20261208-0001` | `C:\Users\ryan\projects\KAIST\STATUS.md` | `DEDICATED_PROJECT` | `OK` / `FRESH` | **`202 / 10 / 6`** | `0건` | `PRJ-KAIST-LOC`(202/10/6) |
| `SNP-20261208-0002` | `C:\Users\ryan\projects\봇박스\STATUS.md` | `SHARED_MULTI_PROJECT` | `OK` / `FRESH` | **`12 / 8 / 5`** | `3건` | `PRJ-ESS-CART`(1/1/0), `PRJ-JP-EXPORT`(1/0/0), `PRJ-JEJU-EXPO`(0/1/0), `PRJ-BOTBOX-PROD`(6/1/1), `PRJ-UWB-MOD`(3/5/2), `SHARED_UNCLASSIFIED`(1/0/2) |

---

## 4. 관제 대상 Git Repository 읽기 전용 스냅샷 (총 15개 — 활성 6 · 동결 2 · 보관 7)
> 무관 저장소 4개(`artwa-docs`, `money-game`, `multi-agent-prompt-ops`, `project_template`)는 관제 집계에서 분리 제외됨.

| Repo ID | 저장소명 | 계층 역할 | 관제 범위 | 브랜치 | HEAD | 최근 커밋 시각 | 워킹트리 | 수집 상태 / 최신성 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| `REPO-ADE-MAIN` | ai-control-center (ADE) | `STANDALONE` | `MONITORED_ACTIVE` | `release/s1-orch-readonly-phase2f` | `65f632a` | `2026-12-01T08:58` | `DIRTY (335)` | `OK` / `FRESH` |
| `REPO-BOTBOX-STM32` | botbox-stm32 (F767 Mainboard) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `d0677a6` | `2026-10-12T14:09` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-01-EVB` | 01_stm32-dw3000-g474re-evb | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `main` | `fca6267` | `2026-09-03T11:54` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-HOST-CORE` | uwb-host-core (Wire Harness) | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `master` | `779cd07` | `2026-10-06T14:39` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-ROOT` | UWB_STM32 (Root Governance & Contracts) | `ROOT_GOVERNANCE` | `MONITORED_ACTIVE` | `main` | `4a7cacd` | `2026-10-20T09:25` | `CLEAN` | `OK` / `FRESH` |
| `REPO-UWB-VIS` | uwb-visualization (Telemetry & HIL Logger) | `NESTED_INDEPENDENT` | `MONITORED_ACTIVE` | `main` | `5362572` | `2026-12-07T18:18` | `DIRTY (17)` | `OK` / `FRESH` |
| `REPO-VAULT-MAIN` | TheRobotics (Obsidian Vault) | `STANDALONE` | `MONITORED_ACTIVE` | `main` | `2c89e07` | `2026-12-07T18:13` | `DIRTY (3)` | `OK` / `FRESH` |
| `REPO-UWB-02-PROD` | 02_stm32-dw3000-g474re (Product FW SSOT) | `NESTED_INDEPENDENT` | `MONITORED_FROZEN` | `codex/hold-window-25hz` | `a5400ef` | `2026-11-12T18:01` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-UWB-03-CUST` | 03_stm32-dw3000-G474RE-customer (Export Only) | `NESTED_INDEPENDENT` | `MONITORED_FROZEN` | `main` | `6695d03` | `2026-10-06T16:16` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-LEG-BOTBOX3000` | botbox-uwb-3000 (Legacy) | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-LEG-ESP` | esp_uwb (Legacy) | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-LEG-PICO` | pico-dw3000 (Legacy v1) | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-F746` | stm32-dw3000-F746ZG | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-MULTI` | UWB_Multi-Ranging_DW3000 | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-POS` | positioning-system-stm32-dwm3000 | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |
| `REPO-RND-SNIFFER` | uwb-sniffer | `STANDALONE` | `ARCHIVED_LEGACY` | `None` | `None` | `UNKNOWN` | `CLEAN` | `OK` / `STATIC_FROZEN` |

---

## 5. 최근 통합 Timeline (최근 15건 — 발생 시각 vs 수집 시각 분리)
> `OBSERVED_GIT_COMMIT` 이벤트는 Git 커밋 관측 사실만 기록하며 작업 완료(`COMPLETED`)나 테스트 통과로 단정하지 않습니다.

| 이벤트 유형 | 프로젝트 | AI 그룹 | 제목 | 발생 시각(`occurred_at`) | 검증 수준(`verification_level`) |
| :---: | :---: | :---: | :--- | :---: | :---: |
| `USER_APPROVAL_DECISION` | `PRJ-VAULT-DOC` | `AG-ANTIGRAVITY` | [사용자 승인 결정] TSK-20261103-0010 -> APPROVED | `2026-12-08T10:45` | `USER_CONFIRMED` |
| `USER_APPROVAL_DECISION` | `PRJ-UWB-BASE` | `AG-CODEX` | [사용자 승인 결정] TSK-20261103-0004 -> APPROVED | `2026-12-08T10:45` | `USER_CONFIRMED` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] uwb-visualization (Telemetry & HIL Logger) (main @ 5362572): docs(agents): Front/Rear NO-GO 범위를 PDoA·위상 기반으로 한정 명시 (12/7 결정) | `2026-12-07T18:18` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 2c89e07): docs(uwb): 인수인계 전/후방 미지원 줄에 NO-GO 범위 한정 문구 보강(12/7 본부장 추가 결정, Ibo 전달) | `2026-12-07T18:13` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 42449ce): docs(uwb): Front/Rear NO-GO 범위 한정 문구 보강(12/7 본부장 결정, Ibo 전달) | `2026-12-07T18:07` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-ANTIGRAVITY` | [프로젝트 관련 Git 변경 관측] TheRobotics (Obsidian Vault) (main @ 7d209eb): docs(uwb): 12/07 Ibo 관찰(1800) 연구 브랜치 c2b9e3a·a009224 반영 | `2026-12-07T17:57` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `AI_SESSION_METADATA_UPDATED` | `PRJ-UWB-MOD` | `AG-CODEX` | [Codex 세션 인덱스 관측] 완료되지 않은 UWB 공간 시각화 이... *** [비식별화됨] (세션 ID: 01a2398c...) | `2026-12-03T01:37` | `OBSERVED_SESSION_META_ONLY` |
| `AI_SESSION_METADATA_UPDATED` | `PRJ-UWB-MOD` | `AG-CODEX` | [Codex 세션 인덱스 관측] 구현 UWB Backend DM1–D... *** [비식별화됨] (세션 ID: 01a234b6...) | `2026-12-02T03:04` | `OBSERVED_SESSION_META_ONLY` |
| `OBSERVED_GIT_COMMIT` | `PRJ-ADE` | `AG-GROKBOT` | [프로젝트 관련 Git 변경 관측] ai-control-center (ADE) (release/s1-orch-readonly-phase2f @ 65f632a): docs: update task board and add PDoA CAN 0x244 dev implementation plan | `2026-12-01T08:58` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `STATUS_MD_CHANGED` | `-` | `AG-GROKBOT` | [STATUS.md 갱신 감지] 봇박스 공유 상태파일 (지금 12 / 다음 8 / 막힘 5 / 미분류 3) | `2026-11-20T17:03` | `AGENT_SELF_REPORT` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] uwb-visualization (Telemetry & HIL Logger) (main @ 0fd4030): feat: 안정적 경계 관측을 구분하는 UWB V3 추가 | `2026-11-20T09:20` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-MOD` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] uwb-visualization (Telemetry & HIL Logger) (main @ 8e2e116): fix: PF13 연구 화면의 선택적 바로가기 처리 | `2026-11-20T09:19` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `STATUS_MD_CHANGED` | `PRJ-KAIST-LOC` | `AG-GROKBOT` | [STATUS.md 갱신 감지] KAIST (지금 202 / 다음 10 / 막힘 6) | `2026-11-17T10:48` | `AGENT_SELF_REPORT` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (codex/hold-window-25hz @ a5400ef): fix(uwb): validate stored CRC before role recovery | `2026-11-12T18:01` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
| `OBSERVED_GIT_COMMIT` | `PRJ-UWB-BASE` | `AG-CODEX` | [프로젝트 관련 Git 변경 관측] 02_stm32-dw3000-g474re (Product FW SSOT) (codex/hold-window-25hz @ 9f68d3c): docs(uwb): freeze CH9 25 Hz RR N=1 hardware baseline | `2026-11-12T13:30` | `OBSERVED_GIT_ONLY_NOT_COMPLETION` |
