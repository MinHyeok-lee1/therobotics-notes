---
type: doc
title: "AI_ENGINEERING_HANDOVER"
doc_kind: 보고서
version: ""
doc_date: 2026-11-03
status: 현행
project: "[[UWB제품기준선_허브]]"
original_path: "02_프로젝트/UWB제품기준선/문서/원본/AI_ENGINEERING_HANDOVER.md"
sha256: "3363aa70530a"
size_mb: 0.02
tags: [문서]
conversion: 완전
conversion_tool: "text"
converted_chars: 16517
masked_count: 0
---
# AI_ENGINEERING_HANDOVER

> [!info] 원본 파일
> - 현행: [[02_프로젝트/UWB제품기준선/문서/원본/AI_ENGINEERING_HANDOVER.md]]

## 본문

# AI Engineering Handover: UWB & Modular Robotics Ecosystem

> **Document Type:** Level 1 Canonical Entrypoint for AI / Engineering Handover  
> **Target Audience:** Incoming Autonomous AI Agents, Lead System Architects, Embedded Firmware Developers  
> **Status:** AUTHORITATIVE & FROZEN BASELINE (DOCUMENTATION AUDIT)  
> **Last Updated:** 2026-10-12  
> **Scope:** Multi-Repository Topology, Authority Boundaries, Frozen Decisions, CAN Wire Map, Low Power Architecture, Build Presets, and Stalled/Blocked Work

---

## 1. Mandatory Reading Order

Any new AI session or engineer interacting with this workspace **MUST** read documents in this exact order:

1. **[`docs/AI_ENGINEERING_HANDOVER.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/AI_ENGINEERING_HANDOVER.md)** (This document: top-level authority map, frozen decisions, and boundaries)
2. **[`docs/UWB_PROGRAM_OVERVIEW.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_PROGRAM_OVERVIEW.md)** (System architectural concepts, board roles, runtime lifecycle, and developer onboarding)
3. **[`docs/UWB_BUILD_AND_MODE_GUIDE.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_BUILD_AND_MODE_GUIDE.md)** (Canonical CMake presets, compile options truth table, and delivery relationship)
4. **[`docs/UWB_COMMUNICATION_ARCHITECTURE.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_COMMUNICATION_ARCHITECTURE.md)** (CAN bus topology, complete 11-bit identifier master table, arbitration hierarchy, and timing models)
5. **[`docs/UWB_LOW_POWER_GUIDE.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_LOW_POWER_GUIDE.md)** (STM32G474 Standby/STOP1, PC13/PB5/PC0 GPIOs, backup markers, and DW3000 sleep distinction)
6. **[`docs/UWB_DIAGNOSTIC_MODES.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_DIAGNOSTIC_MODES.md)** (PDoA Diagnostic, RX Diagnostic, HIL runtime profiles, and test evidence limits)
7. **[`docs/contracts/UWB_MODULAR_INTERFACE_SPEC_v0.6.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/contracts/UWB_MODULAR_INTERFACE_SPEC_v0.6.md)** (Canonical wire contract v0.6: direction semantics, quality sentinel, and result cadence)
8. **[`docs/UWB_TOTAL_TECHNICAL_STANDARD_v1.1.md`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/docs/UWB_TOTAL_TECHNICAL_STANDARD_v1.1.md)** (Overall technical standard and product specifications)

---

## 2. Multi-Repository Authority Map

This workspace contains **6 distinct repositories** with rigid ownership boundaries. Cross-repository code or setting duplication is strictly forbidden without explicit authorization.

| Repository Directory | Role / Subsystem | Hardware Target | Ownership & Constraints | Upstream Remote / Head |
|---|---|---|---|---|
| **`UWB_STM32`** (Root) | Governance & Tools | Multi-node Host | Top-level contracts, architectural analysis, cross-repo tools (`tools/`). | Local Only (`main`) |
| **`01_stm32-dw3000-g474re-evb`** | EVB / Upstream Ref | NUCLEO-G474RE + DWM3000 | Core DW3000 bring-up, SPI driver, algorithmic reference. **NO Product CAN / power management code.** | `MinHyeok-lee1/...-evb`<br/>HEAD: `fca6267` |
| **`02_stm32-dw3000-g474re`** | Product Firmware | Custom STM32G474 UWB Board | **Product Firmware Single Source of Truth**. FDCAN distance broadcast, Standby power, Flash NVM. | `MinHyeok-lee1/...-g474re`<br/>HEAD: `5bb60ac` |
| **`03_stm32-dw3000-G474RE-customer`** | Customer Delivery | Custom STM32G474 UWB Board | Sanitized customer export from `02`. **DIRECT SOURCE EDITS FORBIDDEN.** | `TheRobotics-SW/...`<br/>HEAD: `6695d03` |
| **`uwb-host-core`** | Canonical Wire Harness | Host x86 / ARM | v0.2 wire contract reference harness. Validates packet formatting. **Firmware edits forbidden.** | Local Only (`master`)<br/>HEAD: `779cd07` |
| **`uwb-visualization`** | Telemetry & Dashboard | Electron / Node.js | Live UART/PDoA plotting, spatial view, board provisioning wizard. **UI/Consumer only.** | `MinHyeok-lee1/...`<br/>HEAD: `f46ff50` |
| **`botbox-stm32`** | Control Board Authority | Custom STM32F767 Mainboard | **Vehicle Motion & Safety Authority**. Consumes UWB over CAN3, controls motors over CAN2. | `feat/uwb-can-v2-consumer`<br/>HEAD: `d0677a6` |

---

## 3. Reproducible Release Presets vs Formal Shipping Artifact

> [!CRITICAL]
> **DO NOT confuse a local reproducible compiler release profile with the formal shipping artifact.**

1. **Reproducible `Product-Release-CH9` / `Product-Release-CH5` Profiles:**
   - Compiling the current `02` HEAD (`5bb60ac`) under CMake preset `Product-Release-CH9` or `Product-Release-CH5` produces a clean, reproducible maintenance build with Standby low power and auto-entry.
   - It is the current baseline build profile, but it is **NOT** a new shipping release tag and must **NEVER** overwrite the formal delivery image.
2. **Formal Shipping Release Binary (Locked Delivery):**
   - **File Path:** [`02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin`](file:///c:/Users/ryan/dev/embedded/UWB_STM32/02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin)
   - **Git Release Tag:** `v1.0.2-shipping-build-stabilization`
   - **Delivery Commit:** `e49567af815828538b7d748a85ac608f0041fba2`
   - **Source Provenance Tree:** `f8dce32c4d9a`
   - **File Size:** **`56,108 bytes`**
   - **SHA-256 Checksum:** `615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980`
   - **Policy:** Byte-locked artifact. Customer shipments and factory flashing must match this exact SHA-256.

---

## 4. Master CAN Communication Map

BotBox utilizes **3 physically separated CAN buses** on the STM32F767 Mainboard:
- **CAN3 (UWB Subsystem Bus):** Dedicated to Anchor range and PDoA observations (`0x201..0x203`, `0x211..0x213`) and optional modular result (`0x240`).
- **CAN2 (Drive & Host Bus):** D3PC motor control (`0x301/0x302`), IF-4 navigation shadow (`0x400/0x410`), IF-4 result relay (`0x240`), and system management (`0x702/0x082`).
- **CAN1 (Ultrasonic Sensor Bus):** Ultrasonic obstacle distance sensor ring (`0x521..0x528`).

### Canonical CAN Identifier Registry

| Standard ID | Bus | Direction (Mainboard) | Sender Node | Receiver Node | Contract Status | Functional Role & Constraints |
|---|---|---|---|---|---|---|
| **`0x010`** | CAN1/CAN2 | RX | Computing (`0x04`) | Mainboard (`0x02`) | **CONTRACT ONLY** | Remote E-stop latch (WP32-C/C1). Software verified; runtime parser not wired. |
| **`0x082`** | CAN2 | TX | Mainboard (`0x02`) | Host / Diagnostics | **IMPLEMENTED (OFF)** | Aggregated fault mask (`SYS_FAULT`). Gated by `BOTBOX_IF5_REPORTING_ENABLE`. |
| **`0x100`** | CAN2 | TX | Mainboard (`0x02`) | Third-Party Drive | **IMPLEMENTED (OFF)** | IF-2 modular drive command ($v, \omega$). Software tested, backend-gated (`BOTBOX_DRIVE_BACKEND`). Default backend is `SELF_D3PC`. Physical 3rd-party drive interoperability is **NOT ESTABLISHED / DEFERRED**. |
| **`0x110`** | CAN2 | RX | Third-Party Drive | Mainboard (`0x02`) | **BLOCKED** | Left wheel measured velocity feedback (`DRIVE_FB_A`). Blocked on Decision D1. |
| **`0x111`** | CAN2 | RX | Third-Party Drive | Mainboard (`0x02`) | **BLOCKED** | Right wheel measured velocity feedback (`DRIVE_FB_B`). Blocked on Decision D1. |
| **`0x201`** | CAN3 | RX | Anchor A1 (`0x2001`)| Mainboard Collector| **IMPLEMENTED** | Left anchor raw line-of-sight distance (mm). |
| **`0x202`** | CAN3 | RX | Anchor A2 (`0x2002`)| Mainboard Collector| **IMPLEMENTED** | Right anchor raw line-of-sight distance (mm). |
| **`0x203`** | CAN3 | RX | Anchor A3 (`0x2003`)| Mainboard Collector| **IMPLEMENTED** | Back anchor raw line-of-sight distance (mm). |
| **`0x211`** | CAN3 | RX | Anchor A1 (`0x2001`)| Mainboard Collector| **IMPLEMENTED (DIAG)**| Left anchor PDoA V2 observation (`0xAC` start, phase, quality). |
| **`0x212`** | CAN3 | RX | Anchor A2 (`0x2002`)| Mainboard Collector| **IMPLEMENTED (DIAG)**| Right anchor PDoA V2 observation (`0xAC` start, phase, quality). |
| **`0x213`** | CAN3 | RX | Anchor A3 (`0x2003`)| Mainboard Collector| **IMPLEMENTED (DIAG)**| Back anchor PDoA V2 observation (`0xAC` start, phase, quality). |
| **`0x240`** | CAN3 | TX | Mainboard Collector| External / Monitor | **IMPLEMENTED (OFF)** | `UWB_RESULT_A` (IF-1). 250 ms poll cadence, sequence-tracked. |
| **`0x240`** | CAN2 | TX | Mainboard Control | Computing (`0x04`) | **IMPLEMENTED (OFF)** | `UWB_RESULT_A` (IF-4 relay). 1:1 bit copy of IF-1. No recomputation. |
| **`0x250`** | CAN2/3 | RX/TX | Dedicated Node | Computing (`0x04`) | **DEFERRED** | `UWB_MAP_RANGE`. Ranging source unestablished; no hardware allocated. |
| **`0x301`** | CAN2 | TX/RX | Mainboard (`0x02`) | Left MD-D3PC Motor | **IMPLEMENTED** | 50 Hz Left motor speed command (0..4095) & command echo. |
| **`0x302`** | CAN2 | TX/RX | Mainboard (`0x02`) | Right MD-D3PC Motor| **IMPLEMENTED** | 50 Hz Right motor speed command (0..4095) & command echo. |
| **`0x400`** | CAN2 | RX | Computing (`0x04`) | Mainboard (`0x02`) | **SHADOW ONLY** | L4 `NAV_GOAL` velocity request. Evaluated by shadow policy; zero motor output. |
| **`0x410`** | CAN2 | TX | Mainboard (`0x02`) | Computing (`0x04`) | **SHADOW ONLY** | `NAV_STATE` arbitration response. Emits `SHADOW_ACCEPTED (0x0A)`. |
| **`0x521..528`**| CAN1 | RX | Ultrasonic Sensors | Mainboard (`0x02`) | **IMPLEMENTED** | Obstacle distance telemetry for dynamic motion inhibition. |
| **`0x582`** | CAN2 | TX | Mainboard (`0x02`) | Host / Diagnostics | **CONTRACT ONLY** | `CFG_RSP` parameter response. Runtime server not implemented. |
| **`0x602`** | CAN2 | RX | Host / Diagnostics | Mainboard (`0x02`) | **CONTRACT ONLY** | `CFG_REQ` parameter write request. Runtime parser not implemented. |
| **`0x702`** | CAN2 | TX | Mainboard (`0x02`) | Broadcast | **IMPLEMENTED (OFF)** | 5 Hz system alive heartbeat (`SYS_HEARTBEAT`). `fw_build=0x0000`. |

> [!WARNING]
> **REMOVED UNAUTHORIZED IDENTIFIERS:** Previous documentation drafts erroneously listed `0x420`, `0x430`, `0x440`, `0x450`, `0x500`, `0x501`, `0x502`, and `0x503` as canonical CAN IDs. These are **UNAUTHORIZED FICTIONS** not present in any contract or code, and are completely removed.

---

## 5. Absolute Safety & Command Authority Invariants

Incoming agents **MUST ENFORCE** these architectural laws without exception:

1. **Control Board (`botbox-stm32`) is Sole Motion Authority:**
   Neither the UWB anchors, the UWB Collector logic, nor the L4 Computing Board can actuate vehicle motors directly. All motion commands pass through `OutputManager` arbitration.
2. **Current Product UWB Flow & Follow Logic:**
   - Anchors A1/A2/A3 emit ranges on **CAN3** $\to$ Mainboard STM32F767 CAN3 ISR $\to$ Collector role in Node 0x02 $\to$ In-memory Control role $\to$ Local UWB follow logic.
   - **Algorithm Reality:** Current BotBox follow algorithm uses **Left / Right / Back differential ranging** (lateral differential $\Delta D = D_L - D_R$ and front/back differential $\Delta D_{FB} = D_{front\_avg} - D_{back}$), NOT generic trilateration or dead-reckoning fusion (future fusion is PLANNED/OPTIONAL only).
   - **Separate Physical Node 0x01:** **DOES NOT EXIST**. Collector and Control roles are co-located in Node 0x02.
3. **PDoA Science Boundaries (Frozen):**
   - **PDoA observation is supported** (`0x211..0x213` CAN V2 frames).
   - **Physical AoA is NOT ESTABLISHED**: Phase difference is not calibrated to physical spatial angle.
   - **Absolute azimuth is NOT SUPPORTED**: Bearing fields remain sentinel `0x7FFF`.
   - **Standalone absolute Left / Center / Right is NO-GO**: Phase wrapping and multipath prevent isolated L/C/R partitioning.
   - **Front / Rear discrimination from PDoA alone is NOT SUPPORTED**: Planar array possesses inherent $180^\circ$ phase symmetry; front/rear requires 3-anchor distance geometry.
   - **PDoA direct steering authority is FORBIDDEN**: Raw phase observations must never drive steering or wheel commands.
4. **Physical Interlocks Override All Software Modes:**
   - **PF9 Panel E-stop:** Hardware EXTI latch zeroes command accumulator and commands `MotorCommand::BRAKE`.
   - **PF6 / PF7 Bumpers:** Hardware EXTI latches crash state and commands `MotorCommand::BRAKE`.
   - **Ultrasonic Obstacle Hold:** Dynamic `LOCAL_MOTION_INHIBIT`; holds motion while obstacle is present, clears dynamically on departure.
   - **Manual Mode Button:** Overrides all autonomous sources unconditionally.
5. **D3PC Response (0x301/0x302 RX) Is Not Measured Velocity:**
   The MD-D3PC motor controller echoes commanded DAC register counts. It contains no encoder feedback.
6. **Actuator Command 4095 Is Not Speed:**
   The value `4095` is an open-loop 12-bit register DAC count (`0x0FFF`), not a physical velocity in mm/s.
7. **MCU Low Power != DW3000 Deep Sleep:**
   - `PRODUCT_LOW_POWER_MODE` controls STM32 MCU sleep (`1`=STOP1, `2`=Standby via `HAL_PWR_EnterSTANDBYMode()`).
   - `dwt_entersleep()` is **NOT USED** in Product runtime. DW3000 deep sleep retry is **FORBIDDEN**.
8. **Page 126 vs Page 127 Flash NVM:**
   - Page 126 (`0x0807F000`): PDoA Calibration NVM. Anchor on COM5 contains synthetic calibration (`C=12000, L=-25000, R=30000`), classified as **`TEST_SYNTHETIC_NOT_QUALIFIED`**.
   - Page 127 (`0x0807F800`): Product Config (Address, PAN ID, RF Channel).
9. **L4 Motion Actuation (WP33-C2) Is Strictly Blocked:**
   `NAV_GOAL (0x400)` runs strictly in a non-actuating shadow mode (`BOTBOX_L4_NAV_SHADOW_ENABLE`). Physical motor actuation is gated until DriveScale qualification is accepted.
10. **Physical CAN HIL is DEFERRED / BLOCKED:**
    Software runtime shadow verified only. Physical multi-board CAN continuity is not qualified.

---

## 6. Work Package Status & Engineering Ledger

| Work Package | Title / Scope | Authoritative Status | Established Reality | Active Blocker / Next Gate |
|---|---|---|---|---|
| **WP19** | UWB Boot Recovery | **ACCEPTED / CLOSED** | Cold boot DW3000 init retry loop with watchdog clearance. | None. Operational in main. |
| **WP25** | UART RX Recovery | **ACCEPTED / CLOSED** | LPUART1 framing/noise error clear and ring buffer recovery. | None. Operational in main. |
| **WP26** | Long-Duration HIL | **ACCEPTED / CLOSED** | 2-hr UWB soak (>35k ranges, 0 faults), Standby WKUP2 wake (20/20). | Physical CAN bus pending. |
| **WP27** | Preset Normalization | **ACCEPTED / CLOSED** | CMakePresets.json unified; build identity fingerprint hardened. | None. Byte-for-byte shipping preserved. |
| **WP28** | PDoA Productization | **ACCEPTED / CLOSED** | PDoA CAN V2 wire contract; Page 126 NVM persistence verified. | WP28-D Physical CAN bus deferred. |
| **WP29** | Modular Result Pipeline| **ACCEPTED / CLOSED** | `0x240` `UWB_RESULT_A` wire contract, 4 Hz poll cadence, sequence logic. | Bench HIL deferred. |
| **WP30** | IF-2 Drive Command | **ACCEPTED / CLOSED** | `0x100` `DRIVE_CMD` contract skeleton; `DriveScaleConfig` qualification gate. | Physical interoperability deferred. |
| **WP31** | Measured Velocity FB | **BLOCKED** | Closed-loop wheel velocity feedback specification. | **Blocked on Product Decision D1** (wheel encoder adoption). |
| **WP32** | IF-5 System Management| **ACCEPTED / CLOSED** | Node IDs 0x01..0x04, Heartbeat/Fault runtime publisher (5 Hz, default OFF). | SYS_ESTOP RX & CFG writer deferred. |
| **WP33** | IF-4 L4 Computing | **ACCEPTED / CLOSED** | `NAV_GOAL / NAV_STATE` wire contract, non-actuating shadow runtime. | **WP33-C2 (Physical Actuation) BLOCKED.** |
| **WP34** | DriveScale Qualification| **PLAN ACCEPTED / B0R**| 6m optical gate test protocol; Stage-A Level 1 (1500) readiness package. | **Physical run BLOCKED on facility setup.** |

---

## 7. Current Technical Blockers

1. **Product Decision D1 (Wheel Encoders):**
   BotBox hardware has no wheel encoders. Odometry feedback (`DRIVE_FB 0x110/0x111`) is physically blocked until executive decision D1 selects an encoder strategy.
2. **DriveScale Physical Qualification:**
   `DriveScaleConfig.is_qualified` is `false`. Metric $v, \omega$ commands cannot be executed physically until optical gate tests empirically qualify `nominal_linear_speed_mm_s` and `effective_track_width_mm`.
3. **Physical Test Facility Preconditions:**
   Stage-A physical test (`TR-L1-F-01`) is software-ready but physically blocked awaiting corridor tape survey ($6000\text{ mm} \pm 5\text{ mm}$), camera instrumentation, and safety briefings.
4. **Physical Multi-Node CAN Bus Continuity:**
   Anchor nodes transmit CAN observations, but physical Mainboard reception over multi-node harness lacks an external ACK node on test bench.

