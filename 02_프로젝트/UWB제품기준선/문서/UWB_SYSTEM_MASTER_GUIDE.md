---
type: doc
title: "UWB_SYSTEM_MASTER_GUIDE"
doc_kind: 보고서
version: ""
doc_date: 2026-11-03
status: 현행
project: "[[UWB제품기준선_허브]]"
original_path: "02_프로젝트/UWB제품기준선/문서/원본/UWB_SYSTEM_MASTER_GUIDE.md"
sha256: "00915107fce0"
size_mb: 0.03
tags: [문서]
conversion: 완전
conversion_tool: "text"
converted_chars: 27164
masked_count: 0
---
# UWB_SYSTEM_MASTER_GUIDE

> [!info] 원본 파일
> - 현행: [[02_프로젝트/UWB제품기준선/문서/원본/UWB_SYSTEM_MASTER_GUIDE.md]]

## 본문

# UWB System Master Guide

> **Document Type:** Level 1 Canonical Single-Entry Master Guide for Human Developers, Hardware Engineers, and Technical Leads  
> **Status:** AUTHORITATIVE SYSTEM SOURCE OF TRUTH  
> **Target Audience:** Embedded Software Engineers, Hardware Engineers, Project Leads, System Architects  
> **Last Updated:** 2026-10-12  
> **Companion Document:** For autonomous AI agents starting a new session, read [`docs/AI_ENGINEERING_HANDOVER.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/AI_ENGINEERING_HANDOVER.md).

---

## 1. System Summary & Scope

The **UWB_STM32** ecosystem is an industrial Ultra-Wideband (UWB) tracking and autonomous guidance system designed for **BotBox mobile logistics transport robots**.

### What This System Does
1. **RF Ranging & Phase Observation:** Mobile operators carry a battery-powered UWB Tag (`0x1001`). Three STM32G474RE UWB Anchor nodes mounted rigidly to the BotBox chassis perform IEEE 802.15.4z Double-Sided Two-Way Ranging (DS-TWR) and Phase Difference of Arrival (PDoA) observation against the Tag.
2. **Telemetry Collection & Processing:** The Anchors stream distance and phase observations over a dedicated CAN bus (**CAN3**) to the vehicle Mainboard (STM32F767), which runs FreeRTOS.
3. **Vehicle Motion Arbitration:** The Mainboard acts as the central motion and safety authority. It computes target tracking commands via differential ranging and drives onboard MD-D3PC motor controllers over **CAN2**.
4. **Autonomous Navigation Integration (L4):** An external computing board (ROS / Linux) can inject velocity-stream requests over CAN2. These are currently monitored in a safe, non-actuating **Shadow Mode** (`0x400 NAV_GOAL` / `0x410 NAV_STATE`).

### What Is Currently Product Authority & Shipping
- **Firmware Authority:** [`02_stm32-dw3000-g474re`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/02_stm32-dw3000-g474re) is the single source of truth for UWB Anchor and Tag firmware.
- **Formal Shipping Artifact:** Byte-locked binary [`delivery/firmware_product_ch9.bin`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin) (`v1.0.2-shipping-build-stabilization`, commit `e49567a`, source `f8dce32`, SHA-256 `615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980`).
- **Mainboard Authority:** `botbox-stm32` holds vehicle motion, safety arbitration, and motor driver execution.

### What Remains Experimental / Diagnostic / Deferred
- **Physical AoA & Azimuth:** NOT ESTABLISHED. Raw phase data is observed, but no calibrated metric angle of arrival exists.
- **L4 Motor Actuation:** BLOCKED until DriveScale physical calibration is qualified.
- **Physical Multi-Node CAN Continuity:** DEFERRED / BLOCKED awaiting hardware test-bench ACK node.

---

## 2. Multi-Repository Architecture Map

The project spans **6 distinct repositories** with rigid ownership boundaries:

```
                                  +------------------------------------+
                                  |         UWB_STM32 (Root)           |
                                  |   Governance, Contracts & Docs     |
                                  +------------------------------------+
                                      |            |            |
             +------------------------+            |            +------------------------+
             |                                     |                                     |
             v                                     v                                     v
+--------------------------+          +--------------------------+          +--------------------------+
| 01_stm32-dw3000-g474re   |          | 02_stm32-dw3000-g474re   |          | 03_stm32-dw3000-G474RE   |
| -evb (EVB / Upstream)    |          | (Product Authority)      |          | -customer (Delivery)     |
| Reference DW3000 drivers |          | FDCAN1, Standby power,   |          | Sanitized export only.   |
| Algorithms & experiments |          | NVM config & calibration |          | DIRECT EDITS FORBIDDEN   |
+--------------------------+          +--------------------------+          +--------------------------+
             |                                     |                                     |
             +------------------------+            |            +------------------------+
                                      |            |            |
                                      v            v            v
                                  +------------------------------------+
                                  |        botbox-stm32 (Mainboard)    |
                                  |  STM32F767 Motion & Safety Hub     |
                                  +------------------------------------+
                                      |                         |
                                      v                         v
                          +-----------------------+ +-----------------------+
                          |     uwb-host-core     | |   uwb-visualization   |
                          | Canonical wire harness| | Diagnostic dashboard  |
                          | v0.2 contract tests   | | Provisioning wizard   |
                          +-----------------------+ +-----------------------+
```

| Repository Directory | Role & Responsibility | Hardware Target | Governance Rule |
| :--- | :--- | :--- | :--- |
| **`UWB_STM32`** | Ecosystem Governance | Host / Cross-repo | System contracts, documentation master, and integration tooling. |
| **`01_stm32-dw3000-g474re-evb`** | Upstream EVB / Reference | NUCLEO-G474RE + DWM3000 | Algorithmic exploration, raw driver testing. **No production CAN or power management.** |
| **`02_stm32-dw3000-g474re`** | **Product Firmware Authority** | Custom G474 UWB Board | Single source of truth for production Tag/Anchor firmware. |
| **`03_stm32-dw3000-G474RE-customer`** | Customer Delivery Mirror | Custom G474 UWB Board | Clean sanitized export from `02`. **DIRECT MODIFICATIONS ARE STRICTLY FORBIDDEN.** |
| **`uwb-host-core`** | Protocol Wire Harness | Linux / Windows Host | Canonical v0.2 framing verification. Firmware edits forbidden. |
| **`uwb-visualization`** | GUI & Provisioning | Electron / Node.js | Live UART/CAN visualization, tag/anchor flashing & parameter provisioning. |
| **`botbox-stm32`** | Vehicle Control Board | Custom STM32F767 Mainboard | Motion planning, FreeRTOS tasks, safety interlocks, and motor execution. |

---

## 3. Physical & Runtime System Topology

### Physical CAN Bus Partitioning
The STM32F767 Mainboard manages **3 independent physical CAN controllers** at 250 kbps:

```text
========================================================================================
CAN3: UWB Subsystem Bus (bxCAN PB3/PB4, 250 kbps)
========================================================================================
  [Anchor A1 Front-Left  0x2001] ----+
  [Anchor A2 Front-Right 0x2002] ----+---> [STM32F767 CAN3 ISR] ---> [Collector Role]
  [Anchor A3 Back-Center 0x2003] ----+                                (Emits 0x240 IF-1)

========================================================================================
CAN2: Drive & Host Bus (bxCAN PB12/PB13, 250 kbps)
========================================================================================
  [Mainboard Control Role] <=====> [Left D3PC Motor Driver 0x301]  (50 Hz DAC Cmd & Echo)
                           <=====> [Right D3PC Motor Driver 0x302] (50 Hz DAC Cmd & Echo)
                           <=====> [L4 Computing Host 0x04]        (NAV_GOAL 0x400 / NAV_STATE 0x410)
                           -------> [0x240 Modular Result Relay]   (1:1 Copy of IF-1 to L4)
                           -------> [0x702 Heartbeat / 0x082 Fault](System Management, Default OFF)
                           -------> [0x100 DRIVE_CMD]              (IF-2 3rd-Party Drive, Default OFF)

========================================================================================
CAN1: Ultrasonic Sensor Bus (bxCAN PA11/PA12, 250 kbps)
========================================================================================
  [Mainboard Safety Interlock] <--- [Front / Back Ultrasonic Ring: 0x521..0x528]
```

### End-to-End Tracking Data Flow
1. **RF Measurement:** The mobile Tag initiates Double-Sided Two-Way Ranging (DS-TWR) against Anchors A1, A2, and A3.
2. **Anchor Transmission:** Each Anchor calculates line-of-sight distance and emits a CAN message on **CAN3** (`0x201` for A1, `0x202` for A2, `0x203` for A3). If PDoA V2 is active, observation frames `0x211..0x213` are also emitted.
3. **Collector Ingestion:** The Mainboard FreeRTOS `uwb_task` executes periodically at **250 ms (4.00 Hz)**. It collects valid anchor ranges bounded by a 1300 ms timeout.
4. **Follow Planning:** The Control role evaluates Left/Right/Back differential distances to determine vehicle direction and wheel speeds.
5. **Actuator Execution:** `output_task` dispatches 50 Hz speed commands over **CAN2** to Left (`0x301`) and Right (`0x302`) MD-D3PC motor controllers.
6. **No Separate Node 0x01:** The Collector and Control Board roles are co-located within the **same physical STM32F767 Mainboard MCU (Node 0x02)**. There is no external Node 0x01 hardware on the bus.

---

## 4. Current Follow Algorithm Reality

> [!IMPORTANT]
> **Current BotBox follow navigation uses Left / Right / Back differential ranging.**
> It does **NOT** use generic trilateration, dead-reckoning sensor fusion, or PDoA steering authority.

- **Lateral Steering ($\Delta D$):** Computes difference between front-left and front-right ranges:
  $$\Delta D = D_{\text{left}} - D_{\text{right}}$$
  A positive $\Delta D$ steers left; a negative $\Delta D$ steers right.
- **Front / Back Discrimination ($\Delta D_{FB}$):** Computes difference between front average and back anchor:
  $$\Delta D_{FB} = \frac{D_{\text{left}} + D_{\text{right}}}{2} - D_{\text{back}}$$
  When $\Delta D_{FB} > 450\text{ mm}$, target is classified in the `REAR` hemisphere.
- **Future Fusion:** Mathematical trilateration and IMU/odometry sensor fusion are **PLANNED / OPTIONAL ONLY**.
- **PDoA Role:** PDoA phase observations (`0x211..0x213`) are strictly diagnostic. **PDoA has zero motor steering authority.**

---

## 5. Master CMake Presets Matrix (`02_stm32-dw3000-g474re`)

The following reproducible profiles are defined in [`CMakePresets.json`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/02_stm32-dw3000-g474re/CMakePresets.json):

| Preset Identifier | RF Channel | `PRODUCT_LOW_POWER_MODE` | `PRODUCT_LOW_POWER_AUTO_ENTRY` | PDoA Probe / Telemetry | RX Diagnostic Logs | Shipping Suitability | When to Use |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Product-Release-CH9`** | **9** | **`2` (STANDBY)** | **`1` (ENABLED)** | **`0` / `0` (OFF)** | **`OFF`** | **RELEASE CANDIDATE** | Primary field deployment profile for BotBox fleets. Standby low power and auto-entry enabled. |
| **`Product-Release-CH5`** | **5** | **`2` (STANDBY)** | **`1` (ENABLED)** | **`0` / `0` (OFF)** | **`OFF`** | **LEGACY ONLY** | Legacy installations operating on RF Channel 5. |
| **`Product-HIL-Runtime-CH9`** | **9** | **`2` (STANDBY)** | **`0` (DISABLED)** | **`0` / `0` (OFF)** | **`OFF`** | **LAB HIL ONLY** | Automated continuous ranging soak test (WP26-A). Standby enabled without auto-entry. |
| **`Product-HIL-LowPower-CH9`**| **9** | **`2` (STANDBY)** | **`1` (ENABLED)** | **`0` / `0` (OFF)** | **`OFF`** | **LAB HIL ONLY** | Standby wake and power-cycle validation (WP26-B). Auto-entry enabled. |
| **`Product-PDoA-Diagnostic`** | **9** | **`0` (NONE)** | **`0` (DISABLED)** | **`1` / `1` (ON)** | **`OFF`** | **DIAGNOSTIC ONLY** | Real phase calibration acquisition via UART. Low power disabled. |
| **`Product-RX-Diagnostic-CH9`**| **9** | **`0` (NONE)** | **`0` (DISABLED)** | **`0` / `0` (OFF)** | **`ON`** | **DIAGNOSTIC ONLY** | Deep RF frame error and receiver sensitivity debug on Channel 9. |
| **`Product-RX-Diagnostic-CH5`**| **5** | **`0` (NONE)** | **`0` (DISABLED)** | **`0` / `0` (OFF)** | **`ON`** | **DIAGNOSTIC ONLY** | Channel 5 RF frame error and timing debugging. |

### Build Categories Explained
- **Release Profiles (`Product-Release-CHx`):** The reproducible baseline for product firmware. Low-power Standby mode is active with cold-boot auto-entry enabled.
- **HIL Profiles (`Product-HIL-*`):** Automated testing profiles used for test bench endurance (Runtime) and wake cycle verification (LowPower).
- **Diagnostic Profiles (`Product-*-Diagnostic`):** Non-shipping engineering builds. Low-power is completely disabled (`0`), and serial consoles stream high-bandwidth telemetry.

### Experimental / Opt-In Presets
The source also defines opt-in experimental profiles (e.g. `Release-PDoA-Canonical`, `Release-STOP1-Slow-Listen`, `Release-TDMA-Optimal`, `Release-TDMA-PDoA`, `Release-Adaptive-N`, `Release-DS-Filtered`). These are specialized research profiles and are **NOT** standard Product profiles.

---

## 6. Formal Shipping Artifact vs Release Preset

```
                      +---------------------------------------+
                      |       02_stm32-dw3000-g474re          |
                      |   Git Commit: f8dce32 (Tag: v1.0.2)   |
                      +---------------------------------------+
                                          |
                         Formal Production Build & Packaging
                                          v
                      +---------------------------------------+
                      |   delivery/firmware_product_ch9.bin   |
                      |   Size: 56,108 bytes                  |
                      |   SHA256: 615EEC2487330845A...        |
                      +---------------------------------------+
```

1. **Formal Shipping Binary is Locked:**
   - **Path:** [`02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin)
   - **Git Tag:** `v1.0.2-shipping-build-stabilization` (`e49567a`, source `f8dce32`)
   - **Size:** **`56,108 bytes`**
   - **SHA-256:** `615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980`
   - **Status:** Byte-locked artifact. Customer deliveries must match this exact checksum.
2. **`Product-Release-CH9` is a Reproducible Profile:**
   - Compiling the current `02` HEAD (`5bb60ac`) under preset `Product-Release-CH9` incorporates subsequent reliability improvements (WP19 boot retry, WP25 UART recovery, WP28 PDoA CAN V2).
   - It is a validated maintenance build, but **DO NOT label a local compilation as the shipping release** without formal tag promotion.

---

## 7. Low-Power Architecture & Wake Lifecycle

### Low-Power Modes Comparison
- **Mode 0 (`NONE`):** 저전력 기능을 끈 실행 모드이며 진단 프로필에서 사용한다. 제품 보드 소비전류는 공식 실측값 미확립이다.
- **Mode 1 (`STOP1`):** SRAM을 유지하고 WFI 이후 실행을 재개한다. 제품 보드 소비전류는 공식 실측값 미확립이다.
- **Mode 2 (`STANDBY` - Shipping Default):** 코어 전원을 끄며 휘발성 SRAM은 소실되고 Backup Domain은 유지된다. 깨어날 때 시스템 리셋이 발생한다. 제품 보드 소비전류는 공식 실측값 미확립이다.

### Hardware Pins & Triggers
- **`PC13` (`WKUP2`):** Primary wake pin. Grounding `PC13` via the push-button triggers hardware wakeup from Standby.
- **`PB5` (`MODE_MANUAL`):** EXTI falling-edge interrupt. Latches manual standby request during runtime (`product_manual_standby_request_latched = true`).
- **`PC0`:** Debug user action pin (`PRODUCT_PC0_USER_ACTION=1`). Disabled (`0`) in shipping builds.

### Backup Register & Auto-Entry Flow
- **Magic 상수:** `TAMP->BKP0R`에는 source의 `PRODUCT_STANDBY_MAGIC = 0x53544259`를 저장한다. 상위 바이트부터의 표기는 `"STBY"`이며 little-endian 메모리의 낮은 주소부터는 `59 42 54 53`이다 (`02_stm32-dw3000-g474re/Core/Src/main.c`).
- **Auto-Entry:** In production profiles (`PRODUCT_LOW_POWER_AUTO_ENTRY=1`), Tags enter Standby within 150 ms of cold battery insertion to preserve crate battery life.
- **Wake Identification:** When `PC13` is pressed, the MCU boots from reset, detects `PWR_FLAG_SB` and the backup magic, clears the flag, and **bypasses auto-standby** to begin ranging.
- **Anchor Exemption:** Fixed infrastructure Anchors unconditionally skip auto-standby.

### Critical Safety Invariant: DW3000 Sleep Distinction
> [!CRITICAL]
> **MCU Low Power (STOP / STANDBY) IS NOT DW3000 Transceiver Deep Sleep.**  
> - `dwt_entersleep()` is **NOT USED** in Product runtime.  
> - The DW3000 is placed into IDLE/TRXOFF state before MCU sleep, and cold-reset via GPIO upon wakeup.  
> - **DW3000 deep sleep retry is FORBIDDEN.**

---

## 8. Master CAN Identifier Registry

`0x211..0x213`은 `PRODUCT_PDOA_CAN_ENABLE`로 격리되며 Release preset의 기본값은 `0`이다. 진단 / 섀도우 관측 전용으로, physical AoA 및 direct steering authority는 **NOT ESTABLISHED**이며 PDoA 직접 조향은 금지된다. 근거: `02_stm32-dw3000-g474re/Core/Src/main.c`의 발행 조건과 `CMakePresets.json`의 `product-base`.

| Standard ID | Bus | Direction (Mainboard) | DLC | Framing Name | Implementation Status | Functional Role & Constraints |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`0x010`** | CAN1/2 | RX | 8 | `SYS_ESTOP` | **CONTRACT ONLY** | Remote E-stop latch (WP32-C/C1). Software contract verified; runtime parser not wired. |
| **`0x082`** | CAN2 | TX | 8 | `SYS_FAULT` | **IMPLEMENTED (OFF)** | Aggregated fault mask. 5 Hz or change-driven. Gated by `BOTBOX_IF5_REPORTING_ENABLE`. |
| **`0x100`** | CAN2 | TX | 8 | `DRIVE_CMD` | **IMPLEMENTED (OFF)** | IF-2 modular drive command ($v, \omega$). Software tested, backend-gated (`BOTBOX_DRIVE_BACKEND`). Default is `SELF_D3PC`. Physical 3rd-party drive interoperability is **NOT ESTABLISHED / DEFERRED**. |
| **`0x110`** | CAN2 | RX | 8 | `DRIVE_FB_LEFT` | **BLOCKED** | Left wheel measured velocity feedback (`DRIVE_FB_A`). Blocked on Decision D1. |
| **`0x111`** | CAN2 | RX | 8 | `DRIVE_FB_RIGHT`| **BLOCKED** | Right wheel measured velocity feedback (`DRIVE_FB_B`). Blocked on Decision D1. |
| **`0x201`** | CAN3 | RX | 8 | `UWB_DIST_A1` | **IMPLEMENTED** | Front-Left Anchor A1 line-of-sight distance (mm). |
| **`0x202`** | CAN3 | RX | 8 | `UWB_DIST_A2` | **IMPLEMENTED** | Front-Right Anchor A2 line-of-sight distance (mm). |
| **`0x203`** | CAN3 | RX | 8 | `UWB_DIST_A3` | **IMPLEMENTED** | Back-Center Anchor A3 line-of-sight distance (mm). |
| **`0x211`** | CAN3 | RX | 8 | `UWB_PDOA_A1` | IMPLEMENTED / FEATURE-GATED / Release default OFF / DIAGNOSTIC / SHADOW ONLY | Anchor A1 PDoA V2 observation (`0xAC` start, phase, quality metric). |
| **`0x212`** | CAN3 | RX | 8 | `UWB_PDOA_A2` | IMPLEMENTED / FEATURE-GATED / Release default OFF / DIAGNOSTIC / SHADOW ONLY | Anchor A2 PDoA V2 observation (`0xAC` start, phase, quality metric). |
| **`0x213`** | CAN3 | RX | 8 | `UWB_PDOA_A3` | IMPLEMENTED / FEATURE-GATED / Release default OFF / DIAGNOSTIC / SHADOW ONLY | Anchor A3 PDoA V2 observation (`0xAC` start, phase, quality metric). |
| **`0x240`** | CAN3 | TX | 8 | `UWB_RESULT_A` (IF-1) | **IMPLEMENTED (OFF)** | Synthesized target direction & distance. Max 4.00 Hz (250 ms), sequence-tracked. |
| **`0x240`** | CAN2 | TX | 8 | `UWB_RESULT_A` (IF-4) | **IMPLEMENTED (OFF)** | IF-4 relay to Computing. 100% bit copy of IF-1. No recomputation. |
| **`0x250`** | CAN2/3 | RX/TX | 8 | `UWB_MAP_RANGE` | **DEFERRED** | Autonomous SLAM mapping range (WP33 planning; no hardware allocated). |
| **`0x301`** | CAN2 | TX/RX | 8 | `D3PC_LEFT` | **IMPLEMENTED** | 50 Hz Left motor DAC speed request (0..4095) & command echo. |
| **`0x302`** | CAN2 | TX/RX | 8 | `D3PC_RIGHT` | **IMPLEMENTED** | 50 Hz Right motor DAC speed request (0..4095) & command echo. |
| **`0x400`** | CAN2 | RX | 8 | `NAV_GOAL` | **SHADOW ONLY** | L4 navigation velocity request. Evaluated in shadow runtime; zero motor actuation. |
| **`0x410`** | CAN2 | TX | 8 | `NAV_STATE` | **SHADOW ONLY** | Navigation arbitration state. Reflects `SHADOW_ACCEPTED (0x0A)`. |
| **`0x521..528`**| CAN1 | RX | 8 | `US_DIST_1..8` | **IMPLEMENTED** | CAN1 ultrasonic obstacle distance sensors for dynamic motion inhibition. |
| **`0x582`** | CAN2 | TX | 8 | `CFG_RSP` | **CONTRACT ONLY** | Configuration response parameter frame. Server not implemented. |
| **`0x602`** | CAN2 | RX | 8 | `CFG_REQ` | **CONTRACT ONLY** | Configuration write parameter frame. Parser not implemented. |
| **`0x702`** | CAN2 | TX | 8 | `SYS_HEARTBEAT` | **IMPLEMENTED (OFF)** | 5 Hz system alive heartbeat (`fw_build=0x0000`). Gated by `BOTBOX_IF5_REPORTING_ENABLE`. |

---

## 9. PDoA & Diagnostic Realities

### PDoA Science Boundaries (Frozen)
1. **PDoA Observation Supported:** PDoA V2 frames (`0x211..0x213`) transmit empirical phase spread and link quality $R$.
2. **Physical AoA NOT ESTABLISHED:** Antenna phase arrays are not calibrated to 3D spatial angles. Bearing fields remain sentinel `0x7FFF`.
3. **Absolute Azimuth NOT SUPPORTED:** Cannot determine absolute spatial bearing.
4. **Standalone Left / Center / Right is NO-GO:** Phase ambiguities prevent isolated L/C/R sector partitioning without multi-anchor ranging.
5. **Front / Rear Discrimination NOT SUPPORTED from PDoA Alone:** Antenna array has inherent $180^\circ$ phase symmetry.
6. **PDoA Direct Steering Authority FORBIDDEN:** Raw phase metrics must never command vehicle steering or motors.

### RX Diagnostics Reality
- **UART Only:** RX frame error logs, preamble tracking, and Channel Impulse Response (CIR) metrics stream exclusively over UART via `uwb_rxdiag_print_tag()` and `uwb_rxdiag_print_anchor()`.
- **No Special CAN Frames:** RX diagnostics do not emit on CAN.

### Flash NVM Memory Layout
- **Page 126 (`0x0807F000`, 2 KB):** Dedicated to PDoA Calibration NVM (`product_pdoa_calibration_v4.c`).
- **Page 127 (`0x0807F800`, 2 KB):** Dedicated to Product Node Configuration (`uwb_cfg.c` - Node ID, PAN ID, RF Channel).
- **COM5 Synthetic Calibration Warning:** Anchor Node COM5 contains synthetic calibration data (`C=12000, L=-25000, R=30000`, `CRC=0x18AD92D9`). Classified as **`TEST_SYNTHETIC_NOT_QUALIFIED`**. Must not be used for navigation.

---

## 10. Provisioning & Customer Delivery Pipeline

### Node Provisioning
- **Channel Configuration:** Default production fleet operates on **Channel 9** (64 MHz PRF). Channel 5 is legacy.
- **Node Address Assignment:** Derived from robot number ($PAN\_ID = 0x2000 + N$):
  - Tag: `0x1001`
  - Anchor A1 (Front-Left): `0x2001`
  - Anchor A2 (Front-Right): `0x2002`
  - Anchor A3 (Back-Center): `0x2003`

### Clean Customer Export Flow
1. Product code changes are made exclusively in [`02_stm32-dw3000-g474re`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/02_stm32-dw3000-g474re).
2. Code is sanitized and exported to [`03_stm32-dw3000-G474RE-customer`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/03_stm32-dw3000-G474RE-customer) via automated synchronization scripts.
3. **Direct edits in `03` are strictly forbidden.**

---

## 11. Subsystem Verification & Deferral Status

| Subsystem / Capability | Current Status | Established Reality | Active Blocker / Reason |
| :--- | :--- | :--- | :--- |
| **Build & Presets** | **COMPLETE** | 7 core presets defined, verified in CMakePresets.json. | None. Byte-locked delivery preserved. |
| **CAN Contracts** | **SOFTWARE VERIFIED** | All frame structures unit tested and static-asserted. | Physical multi-node continuity deferred. |
| **Product Low Power** | **ACCEPTED (HIL)** | Standby wake (20/20) and STOP wake verified. | New release candidates require separate approval. |
| **0x100 DRIVE_CMD** | **SOFTWARE VERIFIED** | Implemented, backend-gated, default `SELF_D3PC`. | Physical 3rd-party drive testing deferred. |
| **Physical Multi-Node CAN** | **DEFERRED / BLOCKED** | Transmit verified; bus-level multi-node reception pending. | Lacks hardware ACK receiver on bench harness. |
| **PDoA Physical AoA** | **NOT ESTABLISHED** | Raw phase observation only. Azimuth set to `0x7FFF`. | Requires characterized multi-antenna array. |
| **DriveScale Calibration** | **NOT QUALIFIED** | Parameter struct defined; `is_qualified = false`. | Physical 6m optical gate testing pending. |
| **Measured Velocity FB** | **NOT ESTABLISHED** | D3PC response is command echo, not true velocity. | Blocked on Decision D1 (wheel encoders). |
| **L4 Motor Actuation** | **BLOCKED (SHADOW ONLY)** | L4 requests evaluated; zero motor output. | Blocked on DriveScale qualification. |
| **Distance/Direction Tuning**| **HOLD** | Differential ranging baseline established. | Tuning campaign deferred until test track ready. |

---

## 12. Build-by-Build Next Gate Table

| Preset Name | Purpose | Current Software Status | Physical Verification Needed? | Shipping Approval Needed? | When to Use |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Product-Release-CH9`** | Production Release Profile (CH9) | Reproducible / Verified | YES (Regression soak) | YES (Explicit sign-off) | Standard mobile Tag and Anchor deployment. |
| **`Product-Release-CH5`** | Production Release Profile (CH5) | Reproducible / Verified | YES (RF verification) | YES (Explicit sign-off) | Legacy Channel 5 robot installations. |
| **`Product-HIL-Runtime-CH9`** | Continuous Ranging Soak | Verified (WP26-A) | Bench automated soak | NO (Internal lab only) | Verifying RF stability over thousands of cycles. |
| **`Product-HIL-LowPower-CH9`**| Standby Wake Validation | Verified (WP26-B) | Bench power analyzer | NO (Internal lab only) | Verifying auto-entry and button wakeup timing. |
| **`Product-PDoA-Diagnostic`** | PDoA Phase Acquisition | Verified | Physical turntable/RF jig | NO (Internal lab only) | Measuring antenna phase curves via UART. |
| **`Product-RX-Diagnostic-CH9`**| Low-Level RF Link Debug | Verified | Lab RF chamber / Sniffer | NO (Internal lab only) | Investigating preamble loss or CIR fading. |
| **`Product-RX-Diagnostic-CH5`**| Low-Level RF Link Debug (CH5)| Verified | Lab RF chamber / Sniffer | NO (Internal lab only) | Investigating Channel 5 RF link errors. |

---

## 13. Canonical Document Map

For detailed architectural specifications, consult the authoritative documents:

- **Build Profiles & Compilation:** [`docs/UWB_BUILD_AND_MODE_GUIDE.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_BUILD_AND_MODE_GUIDE.md)
- **CAN Topologies & Identifiers:** [`docs/UWB_COMMUNICATION_ARCHITECTURE.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_COMMUNICATION_ARCHITECTURE.md)
- **Low-Power & Wake Lifecycle:** [`docs/UWB_LOW_POWER_GUIDE.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_LOW_POWER_GUIDE.md)
- **Diagnostic Modes & PDoA Boundaries:** [`docs/UWB_DIAGNOSTIC_MODES.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_DIAGNOSTIC_MODES.md)
- **Interface Contract Specification:** [`docs/contracts/UWB_MODULAR_INTERFACE_SPEC_v0.6.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/contracts/UWB_MODULAR_INTERFACE_SPEC_v0.6.md)
- **Total Technical Standard:** [`docs/UWB_TOTAL_TECHNICAL_STANDARD_v1.1.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_TOTAL_TECHNICAL_STANDARD_v1.1.md)
- **AI Handover Entrypoint:** [`docs/AI_ENGINEERING_HANDOVER.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/AI_ENGINEERING_HANDOVER.md) (Dedicated entrypoint for autonomous AI agents)

