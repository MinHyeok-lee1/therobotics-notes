---
type: doc
title: "UWB_STM32_Handover_20261104"
date: 2026-11-04
status: 참고
doc_role: ssot
ssot_registry: "[[문서관리_SSOT]]"
project: UWB_STM32
tags: [UWB, STM32, handover, 2026-11-04, 인수인계]
related:
  - "[[UWB_STM32_인수인계_20261104]]"
  - "[[UWB제품기준선_허브]]"
  - "[[AI_ENGINEERING_HANDOVER]]"
  - "[[UWB_SYSTEM_MASTER_GUIDE]]"
---

> **문서 역할**: 본 파일은 2026-11-04 UWB_STM32 인수인계 **원문(상세)**. 관제용 축약·보존본은 [[UWB_STM32_인수인계_20261104]](`99_시스템/AI관제/`). 출하 기준선(`v1.0.2-shipping-build-stabilization` → `e49567af`)과 연구 경로(`codex/pdoa-calibration-impl`, 지시 R `052857fb`, Product main tip `ff5e3da`)는 분리 해석한다.

# [실행 상태 스탬프 — UWB 에이전트 2026-11-04 18:10 KST]

| Task | 상태 | 근거 |
|---|---|---|
| Task 1 delivery 복구 | **DONE** | `uwb-visualization` delivery tracked 3파일 restore, untracked RELEASE_NOTES/archive 삭제. status에 delivery 항목 없음 |
| Task 2 지시 R 로컬 커밋 | **DONE** | `C:\HIL\PDOA_CAL_M\worktree` @ `codex/pdoa-calibration-impl` → `052857fb` · push 안 함 · Drivers 무수정 |
| Task 3 메인보드 제거 + PDoA ID | **DONE (미커밋)** | `activeTab:'provision'`, `pageTabList=['provision','logs','uwb']`, `pdoaDiagStripRawPhaseVal` 적용 · `npm test` **148/148 PASS** · visualization 커밋 보류 |

> 아래 본문은 인수인계 원문이다. §3 To-Do는 위 스탬프 기준으로 이미 완수된 항목이다.

---

# UWB_STM32 통합 프로젝트 작업 인수인계서 (Technical Handover Document)

**문서 버전:** v1.0.0  
**작성 일시:** 2026-11-04  
**작성자:** UWB_STM32 시스템 아키텍트 & 개발 에이전트  
**대상 시스템:** `C:\Users\ryan\dev\embedded\UWB_STM32` 멀티 저장소 워크스페이스 전반  
**수신자:** 후속 개발/검증 AI 에이전트 및 기술개발본부장(Ryan, 이민혁)

---

## 1. 현재 프로젝트 개요 및 최종 목표

### 1.1 프로젝트 개요
본 프로젝트는 **STM32G474RE MCU와 Qorvo DW3000/DW3120 UWB 트랜시버**를 기반으로 하는 산업용 자율주행 모바일 로봇(BotBox 기체)의 **고신뢰성 실시간 정밀 측위(TWR 거리 측정) 및 PDoA(Phase Difference of Arrival) 방향 추정 시스템**을 구축·안정화하는 전사적 임베디드 SW/FW 및 대시보드 엔지니어링 프로젝트입니다.

### 1.2 최종 목표 (Target Goals)
1. **UWB 런타임 펌웨어 안정화 (`02_stm32-dw3000-g474re`)**:
   - RF 채널 9(6489.6 MHz) 기준 고속/저전력 TWR 레인징 및 실시간 PDoA 3방향(LEFT / CENTER / RIGHT) 상대 참조 보정 확립.
   - STS(Scrambled Timestamp Sequence) 품질 계층의 ADC 경고(`0x0080`) 허용 플래그를 통한 수신 유효율 극대화(44% → 100%) 및 보정 곡선 왜곡 방지.
   - 기 정식 출하 빌드(`v1.0.2-shipping-build-stabilization`, 58,160 bytes)의 바이너리 SHA 동일성을 100% 보존하면서 결함 복구(WP19 부팅 복구, WP25 UART 에러 복구) 및 보정 인프라 통합.
2. **현장 진단 및 프로비저닝 포터블 키트 완성 (`uwb-visualization`)**:
   - 불필요한 메인보드 플래시 탭을 완전히 걷어내고, 순수 UWB 전용 펌웨어 플래시 및 40바이트 런타임 CFG 생성기로 개편.
   - 펌웨어 권위(`[PDOA][ANC][DIR]`) 기반의 직관적인 PDoA 실시간 3방향 뷰, 실시간 STS 진단, N초/N샘플 통계 벤치마크, NVM Flash Page 126 보정 위저드 단일화.
   - 단일 패키지(`release/UWB_Dashboard_Kit.zip`) 배포 무결성 및 148개 이상의 자동화 단위 테스트 전수 통과 보장.
3. **상위 로봇 플랫폼 통합 (WP30 ~ WP34)**:
   - FDCAN 기반 거리/방향 데이터 전송, L4 컴퓨팅(자율주행 제어)과의 안전 연동(비상 정지, 모션 인터록) 및 수동 모드 안전 경로 확립.

---

## 2. 지금까지 진행된 작업 사항 (As-Is)

### 2.1 워크스페이스 구조 및 5대 저장소 현행 기준선
본 프로젝트는 단일 루트(`C:\Users\ryan\dev\embedded\UWB_STM32`) 아래 역할이 엄격히 분리된 **5개의 독립 Git 저장소**와 루트 거버넌스 도구로 구성됩니다.

| 저장소 식별자 | 저장소 역할 | 브랜치 및 HEAD 상태 | 핵심 역할 및 불변 규칙 |
|---|---|---|---|
| **루트 저장소** | Shared Governance Tools | `main` (`4a7cacd1`) | `harness_doctor.ps1`, `check_repo_boundaries.ps1`, `HARNESS.md` 관리. 로컬 전용. |
| `01_stm32-dw3000-g474re-evb` | EVB / Reference Upstream | `main` (`fca6267d`) | DW3000 reset/init/SPI bring-up 및 공통 UWB core 검증. Product 전용 CAN/전원관리 역류 절대 금지. |
| `02_stm32-dw3000-g474re` | Product / Integration | `main` (`ff5e3dac`) | **런타임 펌웨어의 유일한 권위(Single Source of Truth)**. 출하Release: `v1.0.2` (SHA: `c96f7ef9... / 58160 B`). |
| `03_stm32-dw3000-G474RE-customer` | Customer / Delivery | `main` (`6695d03e`) | 고객 전달용 정화 저장소. 내부 문서(`docs/antigravity`, `task.md` 등) 유입 100% 차단. |
| `uwb-host-core` | Reference Contract Harness | `master` (`779cd076`) | v0.2 wire contract 참조 구현체, 호스트 수신 적합성 검증용 Frozen Support Repo. |
| `uwb-visualization` | Dashboard & Provisioning Kit | `main` (`50fdaa79`) | Electron 기반 실시간 모니터링/프로비저닝 도구. `npm test` 148/148 PASS. |

### 2.2 `02_stm32-dw3000-g474re` — PDoA 지시 Q 및 R 작업 내역
- **격리 작업 환경**: `C:\HIL\PDOA_CAL_M\worktree` (브랜치: `codex/pdoa-calibration-impl`)
- **지시 Q (원인 분석 및 벤더 가이드 조사)**:
  - `0x0080`(ADC count warning)과 `0x0100`(Peak growth rate warning)의 하드웨어 특성 분석.
  - 정면 300표본 분석 결과 `0x0080` 단독 발생군이 정상군 대비 위상 평균 +2.481° 편향(43.581° → 46.062°) 및 분산 확대를 확인하여, **"안전성 입증 전 상용 기본값 변경 불가(기본값 0 유지)"**로 결정.
- **지시 R (선택적 허용 플래그 및 정보 비트 구현 마무리)**:
  - **허용 플래그 추가**: `Core/Inc/product_pdoa_stabilizer.h`에 `PRODUCT_EXPERIMENTAL_PDOA_ALLOW_ADC_WARNING` (기본값 `0`) 정의.
  - **비대칭 판정 로직 유지**:
    - 플래그 `OFF(0)`: 기존 규칙 유지 (st0는 `0x0100`만 허용, st1은 `0`만 허용).
    - 플래그 `ON(1)`: st0는 `0x0100 | 0x0080` 허용, st1은 `0x0080` 추가 허용. (st1의 `0x0100` 비대칭 거절 규칙은 불변).
  - **진단 사유 코드(`reason`) 분리**: `Core/Inc/product_pdoa_sts_diagnostic.h`에 `PRODUCT_PDOA_STS_REASON_ADC_ALLOWED (0x08U)` 신설. 거절 비트(1=quality, 2=st0, 4=st1)와 분리하여, ADC 경고 덕분에 구제된 표본에만 `0x08` 정보 비트 표시.
  - **검증 완료 내역**:
    1. 호스트 단위 테스트 30/30 조합 전수 통과 (`tests/test_product_pdoa_adc_warning.c`).
    2. 출하 구성 빌드 바이너리 SHA 동일성 100% 일치 (`c96f7ef9... / 58160 B`).
    3. P 세션 정면 60초 재생: 유효율 44%(132/300) → 100%(300/300), 위상 원형 평균 43.129° → 44.933°, 원형 σ 4.900° → 4.470°.
    4. 기술 결과 보고서 작성: `docs/research/pdoa_adc_warning_flag_R_20261104.md`.

### 2.3 `uwb-visualization` — 대시보드 구조 분석 및 개편 준비
- **배포 및 빌드 규격 확립**: 단일 파일 `release/UWB_Dashboard_Kit.zip` 배포 체계, 40바이트 런타임 CFG 바이너리 무결성, PAN ID 매핑 불변성(`VER1=0x1000`, `VER2=0x2000`, `MODULAR=0x3000` + Robot No).
- **테스트 현황**: `npm test` 실행 시 6개 스위트, 148개 테스트 케이스 100% PASS (DOM 의존성 전수 조사 완료).
- **코드 버그 진단 완료**:
  - `pdoa_spatial_view.js`와 `pdoa_live_view.js`가 동일한 DOM ID를 매 프레임 서로 덮어쓰는 레이스 컨디션 발견.
  - `stm32_dw3000_uwb_analytics_hub_3page_reality_autoscroll.html` 내 `id="pdoaLiveRawPhaseVal"`이 상단 카드와 하단 스트립에 중복 선언되어 하단 스트립이 죽어 있는 현상 확인.

---

## 3. 현재 직면한 문제점 및 바로 다음에 해야 할 작업 (To-Do)

### 3.1 해결 중인 이슈 및 즉각적인 To-Do

#### [To-Do 1] `uwb-visualization/delivery` 변경사항 원상복구
- **문제**: `tools/run_verification.ps1` Step 1 실행 도중 `02/delivery`를 복사하면서 `uwb-visualization/delivery/` 내 파일 3개가 수정되고 untracked 파일 2개가 생성됨.
- **조치**: 
  ```bash
  cd C:\Users\ryan\dev\embedded\UWB_STM32\uwb-visualization
  git restore delivery/
  # delivery/ 내 생성된 untracked 임시 파일만 제거 (기존 hil_logger 등은 보존)
  ```

#### [To-Do 2] `C:\HIL\PDOA_CAL_M\worktree` — 지시 R 로컬 커밋
- **상태**: 9개 파일(+389/-6) 수정 및 테스트 검증 완료, 로컬 커밋만 대기 중.
- **조치**: `Drivers/` 폴더가 전혀 수정되지 않았음을 확인하고, 로컬 브랜치(`codex/pdoa-calibration-impl`)에 커밋 실행 (원격 push 금지):
  ```bash
  git commit -m "feat(pdoa): add default-off ADC warning (0x0080) allow flag and 0x08 diagnostic reason bit

  - Add PRODUCT_EXPERIMENTAL_PDOA_ALLOW_ADC_WARNING flag (default: 0)
  - Allow 0x0080 on st0/st1 when enabled while preserving st1 0x0100 asymmetric rejection
  - Add PRODUCT_PDOA_STS_REASON_ADC_ALLOWED (0x08U) information reason bit
  - Add docs/research/pdoa_adc_warning_flag_R_20261104.md
  - Verified: host 30/30 combinations PASS, shipping binary SHA unchanged (58160 B), P-session 60s frontal replay verified"
  ```

#### [To-Do 3] `uwb-visualization` — 첫 페이지 제거 및 PDoA 화면 정상화
1. **첫 페이지(`메인보드 업로드`) 제거 및 순수 UWB 프로비저닝 첫 화면 고정**:
   - `stm32_dw3000_uwb_analytics_hub_3page_reality_autoscroll.html`에서 `#tab-btn-mainboard` 및 `#tab-content-mainboard` 블록 제거.
   - `#tab-btn-provision`(`📡 UWB 업로드`)에 `app-page-tab-active` 및 `aria-selected="true"` 부여, `#tab-content-provision`의 `hidden` 클래스 제거.
   - 인라인 스크립트의 `State.activeTab` 초기값을 `'provision'`으로 변경, `pageTabList = ['provision', 'logs', 'uwb']`로 수정.
   - **주의**: `main.js`와 `preload.js`의 `selectMainboardFirmwareFile` IPC 핸들러는 UWB 로컬 `.bin` 선택(`selectProvisionFirmwareFile`)에서 내부적으로 호출하므로 지우지 말고 유지할 것.
2. **중복 DOM ID `pdoaLiveRawPhaseVal` 분리**:
   - 상단 `#pdoaLiveViewCard`의 `id="pdoaLiveRawPhaseVal"`은 기존 테스트(`pdoa_live_view.test.js`)를 위해 유지.
   - 하단 `#pdoaDiagSnapshotCard` 스트립의 ID를 `id="pdoaDiagStripRawPhaseVal"`로 변경하고, `pdoa_spatial_view.js`의 `renderFirmwareDirectionView`에서 해당 ID를 참조하도록 수정.
3. **검증**: `npm test`를 실행하여 148개 테스트가 모두 PASS하는지 확인.

### 3.2 차기 작업 로드맵 (Next Milestones)
- **차기 세션 1: PDoA 다각도 보정 세션 (플래그 ON 실험)**:
  - 플래그 `PRODUCT_EXPERIMENTAL_PDOA_ALLOW_ADC_WARNING=1` 상태로 빌드한 실험용 펌웨어를 보드에 올려 각도별(-60° ~ +60°) 데이터를 수집.
  - `0x08` 비트로 분리된 구제 표본이 보정 곡선을 왜곡하는지, 단순 오프셋으로 수렴하는지 확인하여 상용 기본값 채택 여부 최종 결정.
- **차기 세션 2: 대시보드 내 실전 PDoA 테스트 패널(60초 벤치마크) 추가**:
  - 원클릭으로 60초간 유효율(%), 위상 원형 평균±σ, 거리 평균±σ, STS 비트 분포(`0x0080`/`0x08`)를 화면에 표시하고 CSV로 내보내는 기능 구현.

---

## 4. 핵심 코드 조각, 설정 및 설계 규격

### 4.1 `02_stm32-dw3000-g474re` PDoA STS 경고 허용 플래그 및 진단 비트

#### `Core/Inc/product_pdoa_stabilizer.h` (line 50-52)
```c
#define PRODUCT_PDOA_STS_ADC_COUNT_WARNING_MASK   0x0080U

#ifndef PRODUCT_EXPERIMENTAL_PDOA_ALLOW_ADC_WARNING
#define PRODUCT_EXPERIMENTAL_PDOA_ALLOW_ADC_WARNING 0
#endif
```

#### `Core/Src/product_pdoa_stabilizer.c` (line 59-64)
```c
#if PRODUCT_EXPERIMENTAL_PDOA_ALLOW_ADC_WARNING
    /* ON: st0는 0x0100 및 0x0080 허용, st1은 0x0080 허용 (st1의 0x0100 거절은 엄격 유지) */
    uint16_t st0_allowed = PRODUCT_PDOA_STS_PEAK_GROWTH_WARNING_MASK | PRODUCT_PDOA_STS_ADC_COUNT_WARNING_MASK;
    uint16_t st1_allowed = PRODUCT_PDOA_STS_ADC_COUNT_WARNING_MASK;
#else
    /* OFF (출하 기본값): st0는 0x0100만 허용, st1은 완전 0만 허용 */
    uint16_t st0_allowed = PRODUCT_PDOA_STS_PEAK_GROWTH_WARNING_MASK;
    uint16_t st1_allowed = 0x0000U;
#endif
```

#### `Core/Inc/product_pdoa_sts_diagnostic.h` (line 13)
```c
/* 정보 비트: ADC 경고 허용 플래그로 인해 구제된 유효 표본임을 표시 (거절 비트 1, 2, 4와 독립) */
#define PRODUCT_PDOA_STS_REASON_ADC_ALLOWED       0x08U
```

#### 비트 조합별 판정 진리표 (Truth Table)
| `st0` (수신안테나0) | `st1` (수신안테나1) | 기본 OFF 판정 (valid / reason) | 실험 ON 판정 (valid / reason) | 의미 및 해석 |
|:---:|:---:|:---:|:---:|---|
| `0x0000` | `0x0000` | **valid / 0** | **valid / 0** | 순수 정상 표본 |
| `0x0080` | `0x0000` | invalid / 2 (st0 error) | **valid / 8** (ADC 구제 표본) | st0 ADC count warning 구제 |
| `0x0000` | `0x0080` | invalid / 4 (st1 error) | **valid / 8** (ADC 구제 표본) | st1 ADC count warning 구제 |
| `0x0080` | `0x0080` | invalid / 6 (st0+st1 error) | **valid / 8** (ADC 구제 표본) | 양쪽 모두 ADC warning 구제 |
| `0x0100` | `0x0000` | **valid / 0** | **valid / 0** | 기존 비대칭 규칙 허용 (Peak growth) |
| `0x0000` | `0x0100` | invalid / 4 (st1 error) | invalid / 4 (st1 error) | **st1 Peak growth는 ON에서도 거절** |
| `0x0180` | `0x0080` | invalid / 6 | **valid / 8** | 복합 경고 구제 |
| `0x0180` | `0x0180` | invalid / 6 | invalid / 4 | st1의 0x0100으로 인해 거절 |

---

### 4.2 펌웨어 UART 텔레메트리 방출 규격 (Single Source of Truth)

대시보드(`uwb-visualization`) 파서와 호스트 하네스는 펌웨어가 방출하는 아래 문자열 형식을 토큰 단위로 파싱합니다.

1. **원시 PDoA 및 진단 스트림 (`[PDOA][ANC][RAW]`)** — `main.c:3584`
   ```text
   [PDOA][ANC][RAW] aid=0x2001 tag=0x1001 tid=0x1001 sn=123 pdoa=-1420 pdoa_mdeg=-39726 pdoa_valid=1 sts_qual=85 st0=0x0080 st1=0x0000 diag_ok=1 tdoa_dtu=0 dt_us=1234
   ```
2. **STM32 권위 3방향 판정 스트림 (`[PDOA][ANC][DIR]`)** — `product_pdoa_stabilizer.c:553`
   ```text
   [PDOA][ANC][DIR] stable_mdeg=-402 rel_mdeg=-402 center_mdeg=0 u_mdeg=-402 coord=-120 cand=CENTER dir=CENTER r_milli=995 valid_count=7 invalid_streak=0
   ```
   - `dir`: `LEFT` | `CENTER` | `RIGHT` | `UNKNOWN` (STM32 펌웨어가 유일한 결정 권위)
   - `coord`: `[-1000, +1000]` 연속 횡방향 상대 좌표
   - `r_milli`: `0 ~ 1000` (원형 통집도 R, `1000 = 1.000`)
3. **NVM Flash Page 126 보정 응답 스트림 (`[CMD][PDOA]`, `[PDOA][NVM]`)**
   ```text
   [CMD][PDOA] cal CENTER committed ref=-402 r_milli=995 mask=0x01
   [CMD][PDOA][STATUS] mask=0x07 armed=NONE (collected=0/7) C=-402 L=167401 R=127835 nvm_persisted=1
   [PDOA][NVM] successfully saved V3 to flash (C=... L=... R=... map_valid=1)
   ```
4. **부팅 설정 식별 스트림 (`[UWB][FW]`, `[UWB][CFG]`)**
   ```text
   [UWB][FW] rf_channel=9 rxdiag=0 profile=default verbose_tag_diag=0
   [UWB][CFG] chan=9 plen=512 pac=16 sfdType=0 dr=6800
   ```

---

### 4.3 `uwb-visualization` 핵심 데이터 계약 및 아키텍처 규격

#### PAN ID 및 로봇 번호(Robot No) 매핑 불변 공식
- **자동 계산 (`manualPanToggle = false`)**:
  $$\text{Base} = \begin{cases} 0x1000 & (\text{version} == \text{'VER1'}) \\ 0x3000 & (\text{version} == \text{'MODULAR'}) \\ 0x2000 & (\text{기본, VER2}) \end{cases}$$
  $$\text{PAN ID} = \text{Base} + \text{Robot No (1~4095)}$$
- **수동 역산 (`manualPanToggle = true`)**:
  $$\text{Robot No} = \text{PAN ID} \ \& \ \text{0x0FFF}$$
  *(로봇 아카이브 폴더는 항상 `robot-XXXX` 형식, 예: 로봇 번호 27 → `robot-0027`)*

#### 런타임 CFG 바이너리 규격 (40 Bytes)
`main.js`의 `buildRuntimeCfgBuffer()` 함수에 의해 생성되며 바이트 단위로 검증됩니다.
- `0x00 ~ 0x03` (4B): Magic `0x55574243` (리틀엔디안 "CBWU")
- `0x04 ~ 0x05` (2B): Version (`1`)
- `0x06 ~ 0x07` (2B): Size (`40`)
- `0x08` (1B): Role (`0` = ANCHOR, `1` = TAG)
- `0x09` (1B): Mode (`0` = SS-TWR, `1` = DS-TWR)
- `0x0A ~ 0x0B` (2B): PAN ID (uint16_le)
- `0x0C ~ 0x0D` (2B): Short Address (uint16_le)
- `0x0E` (1B): Anchor Count
- `0x14 ~ 0x23` (16B): Anchor Short Address List (최대 8개, 각 uint16_le)
- `0x24 ~ 0x27` (4B): Hardware Ethernet CRC32 (`0x04C11DB7`, 초기값 `0xFFFFFFFF`)

---

## 5. 작업 시 유지해야 할 제약 조건 및 거버넌스 규칙

### 5.1 저장소 거버넌스 및 경계 규칙 (`HARNESS.md`, `AGENTS.md`)
1. **역류 및 무단 복사 금지**:
   - `02 Product`의 기능이 `01 EVB`로 역류하는 것은 엄격히 금지됩니다.
   - `02`에서 `03 Customer`로의 전달은 내부 메타데이터 정화(`docs/PRODUCT_TO_CUSTOMER_ADAPTATION_CHECKLIST.md`)를 거쳐 수동 적응합니다.
2. **벤더 드라이버 불변 원칙**:
   - `Drivers/decadriver/` 내부 소스(예: `deca_device.c`)는 절대로 직접 수정하지 않습니다. 상위 어플리케이션 계층(`product_pdoa_*.c`)에서 처리합니다.
3. **공식 출하 빌드 보존 원칙**:
   - `02` 저장소의 출하 빌드 프리셋(`v1.0.2-shipping-build-stabilization`) SHA 해시와 58,160 bytes 크기는 1바이트도 변경되어서는 안 됩니다.

### 5.2 엄격한 기술/물리 한계선 (Strict Engineering Boundaries)
다음 항목들은 연구용 또는 미확립 상태로 동결되어 있으므로, UI나 코드에서 임의로 주장하거나 변경해서는 안 됩니다:
- **Physical AoA (물리 도달각) 단정 금지**: UI상에 "각도(°)"로 표시되는 값은 PDoA 위상 관측값일 뿐 물리적 도달각(AoA)이 아닙니다. `(NOT PHYSICAL ANGLE / NOT AOA)` 표기를 유지합니다.
- **전/후방(Front/Rear) 구분 불가**: 하드웨어 단일 안테나 페어 특성상 물리적으로 지원되지 않습니다 (`NOT SUPPORTED`).
- Front/Rear NO-GO는 PDoA·위상 기반 전후 판정만 뜻하고, 좌·우·후 물리 앵커 거리 비교는 포함하지 않는다(12/7 결정).
- **독립적 절대 L/C/R 판정 금지**: 캘리브레이션 없는 절대 방향 판정은 금지되며, STM32 권위 및 3점 상대 참조 보정 체계만 유효합니다.
- **DW3000 Deep Sleep Retry 금지**: 부팅 실패 시 재시도 규율(WP19)을 준수합니다.

### 5.3 커밋 및 푸시 정책 (Commit Policy)
- **로컬 커밋만 수행**: 작업 완료 보고 전 반드시 정형화된 커밋 메시지 초안을 작성하여 로컬 브랜치에만 커밋합니다.
  - 형식: `<type>: <핵심 변경 요약>` + 세부 변경 불릿 + `Verified: <검증 결과>`
- **원격 `git push` 절대 금지**: push 여부 및 태그 생성은 오직 기술개발본부장(Ryan)의 직접 결정에 따릅니다.
- **커밋 전 사전 검증 의무화**:
  - `uwb-visualization` 작업 후: 반드시 `npm test` (또는 `tools/run_verification.ps1`) 통과 확인.
  - `02` 펌웨어 작업 후: `tools/check_repo_boundaries.ps1` 및 호스트 단위 테스트 통과 확인.

---

## 6. 인수인계 직후 작업 명령 가이드 (Next AI Action Checklist)

이 인수인계서를 수신한 후속 에이전트는 다음 명령을 차례대로 수행하면 됩니다:

1. **`uwb-visualization/delivery` 복구 확인**:
   ```powershell
   cd C:\Users\ryan\dev\embedded\UWB_STM32\uwb-visualization
   git restore delivery/
   git clean -fd delivery/
   ```
2. **`02` 지시 R 로컬 커밋 상태 확인 및 커밋 실행**:
   ```powershell
   cd C:\HIL\PDOA_CAL_M\worktree
   git status
   git commit -m "feat(pdoa): add default-off ADC warning (0x0080) allow flag and 0x08 diagnostic reason bit"
   ```
3. **대시보드 첫 페이지(`mainboard`) 제거 및 PDoA 중복 ID 수정 반영**:
   - `stm32_dw3000_uwb_analytics_hub_3page_reality_autoscroll.html` 편집.
   - `npm test` 실행하여 148개 테스트 ALL PASS 확인.
4. **결과 보고**: 변경된 `git diff --stat` 및 테스트 결과를 사용자에게 보고.
