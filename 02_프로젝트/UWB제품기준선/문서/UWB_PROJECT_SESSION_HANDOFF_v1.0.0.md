---
type: doc
doc_date: 2026-08-24
status: 현행
project: "[[UWB제품기준선_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\봇박스\\UWB_PROJECT_SESSION_HANDOFF_v1.0.0(3).md"
tags: [문서]
---

# UWB STM32 Project Session Handoff - v1.0.0

이 문서는 새 GPT/Codex/Antigravity 세션에 기본으로 업로드할 단일 canonical handoff 문서이다.

## 0. Purpose

This document is the compact handoff for the BotBox2 UWB STM32 three-repo project after the v1.0.0 Product and Customer release. Upload this single file at the start of a new GPT/Codex/Antigravity session unless a task explicitly needs detailed historical evidence.

Detailed evidence remains in existing repo docs, especially `docs/antigravity/analysis`, `docs/antigravity/walkthroughs`, and `docs/task.md`. Do not bulk-upload or delete those evidence trees by default.

Related documentation policy:

- `C:\Users\ryan\dev\embedded\UWB_STM32\DOCS_CONSOLIDATION_PLAN_v1.0.0.md`

## 1. Workspace And Repos

Workspace root:

```powershell
C:\Users\ryan\dev\embedded\UWB_STM32
```

Repositories:

| Repo | Path | Role |
| --- | --- | --- |
| 01 EVB | `01_stm32-dw3000-g474re-evb` | Upstream EVB experiments, UWB core validation, diagnostics, upstream candidate review. |
| 02 Product | `02_stm32-dw3000-g474re` | Product board runtime, Product acceptance, delivery generation, Product-to-Customer source. |
| 03 Customer | `03_stm32-dw3000-G474RE-customer` | Clean customer delivery repo and GitHub Release basis. |

Normal flow:

```text
01 EVB -> 02 Product -> 03 Customer
```

Exceptional post-release review flow:

```text
02 Product -> 01 EVB upstream candidate review
```

That exceptional flow is not a full reverse promotion. Only common UWB diagnostic/build/algorithm candidates may be considered for 01. Product CAN/FDCAN, pinmap, low-power board behavior, Customer export tooling, and release artifacts must not be copied into 01.

## 2. Current v1.0.0 State

### 2.1 01 EVB

Repo:

```powershell
C:\Users\ryan\dev\embedded\UWB_STM32\01_stm32-dw3000-g474re-evb
```

Current main:

```text
930f141 Merge branch 'review/product-v1.0.0-upstream-candidates'
79a6106 chore(uwb): review product v1.0.0 upstream candidates
```

Status:

```text
project: "[[UWB제품기준선_허브]]"
main and origin/main synchronized
working tree clean
review/product-v1.0.0-upstream-candidates merged and cleaned up
```

Applied upstream candidate files:

```text
CMakeLists.txt
CMakePresets.json
Core/Src/uwb_filter.c
docs/antigravity/analysis/2026-06-22-product-v1.0.0-upstream-candidate-review.md
```

Applied upstream candidate content:

- Added `UWB_RXDIAG_LOG_ENABLE` CMake option.
- Added `UWB_VERBOSE_TAG_DIAG_LOG_ENABLE` CMake option.
- Added generic `UWB_COPY_DELIVERY_ARTIFACTS` option.
- Added `Release-rxdiag` preset.
- Prevented RXDIAG build from overwriting delivery firmware artifacts.
- Fixed verbose filter skip log compile issue by using `quality_fail_reason` instead of `reason_str`.

Verification:

```powershell
cmake --preset Release
cmake --build build\Release --parallel 8
cmake --preset Release-rxdiag
cmake --build build\Release-rxdiag --parallel 8
```

Result:

```text
Release build PASS
Release-rxdiag build PASS
delivery firmware/config/manifest unchanged
```

### 2.2 02 Product

Repo:

```powershell
C:\Users\ryan\dev\embedded\UWB_STM32\02_stm32-dw3000-g474re
```

Final Product commit:

```text
49ddb2628330492d3b63ad5a1b2c64e0a0fe5188
test(uwb): align release gates with collector filtering
```

Tag:

```text
v1.0.0-product-accepted
```

Remote:

```text
https://github.com/MinHyeok-lee1/stm32-dw3000-g474re.git
```

Status:

```text
project: "[[UWB제품기준선_허브]]"
Product main pushed
v1.0.0-product-accepted tag pushed
Product release gate all PASS
working tree clean
```

Product gate result:

```text
Runtime acceptance PASS
Product/Customer sync PASS
Delivery config presets PASS
```

### 2.3 03 Customer

Repo:

```powershell
C:\Users\ryan\dev\embedded\UWB_STM32\03_stm32-dw3000-G474RE-customer
```

Final Customer commit:

```text
339797447686e317526834b7a714668ce9390b59
release(customer): prepare UWB firmware v1.0.0
```

Tag:

```text
v1.0.0
```

Remote:

```text
https://github.com/TheRobotics-SW/botbox2-uwb-stm32.git
```

GitHub Release:

```text
https://github.com/TheRobotics-SW/botbox2-uwb-stm32/releases/tag/v1.0.0
```

Release title:

```text
BotBox2 UWB STM32 Firmware v1.0.0
```

Release assets:

```text
firmware.bin
firmware.hex
firmware_product_ch5.bin
firmware_product_ch9.bin
firmware_rxdiag_ch5.bin
firmware_rxdiag_ch9.bin
firmware_variants.json
manifest.txt
configs_v1.0.0.zip
SHA256SUMS.txt
```

Status:

```text
project: "[[UWB제품기준선_허브]]"
Customer main pushed
v1.0.0 tag pushed
GitHub Release complete
working tree clean
```

## 3. Firmware And Config Model

Operating model:

```text
Golden firmware + replaceable cfg
```

Meaning:

- The same firmware image is flashed across devices.
- TAG/ANCHOR role, PAN, short address, anchor list, and ranging mode are selected by cfg binary.
- cfg binaries are managed under `delivery/configs/*.bin`.

Primary DS-TWR p2001 configs:

```text
tag_a1001_ds_3a_p2001.bin
anc_a2001_ds_p2001.bin
anc_a2002_ds_p2001.bin
anc_a2003_ds_p2001.bin
```

Additional p2002 configs included in Customer v1.0.0:

```text
tag_a1001_ds_3a_p2002.bin
anc_a2001_ds_p2002.bin
anc_a2002_ds_p2002.bin
anc_a2003_ds_p2002.bin
```

Do not directly edit cfg binaries.

## 4. CAN Contract

DS-TWR behavior:

- Each ANCHOR directly transmits its own distance frame over CAN.
- In communication-lost states, anchors send a 1 Hz `-1 mm` marker across anchor states.
- Product v1.0.0 moved distance filtering ownership to the downstream CAN collector.
- Product firmware preserves raw CAN distance TX and comm-lost marker behavior.

CAN ID mapping:

```text
AID 0x2001 -> CAN ID 0x201
AID 0x2002 -> CAN ID 0x202
AID 0x2003 -> CAN ID 0x203
```

CAN payload:

```c
Byte 0: 0xAA
Byte 1: distance LSB, int16_t, little-endian
Byte 2: distance MSB, int16_t, little-endian
Byte 3: checksum = byte[0] ^ byte[1] ^ byte[2]
```

Distance unit:

```text
mm
```

Do not change CAN packet structure or CAN ID mapping.

## 5. Product v1.0.0 Release Summary

Primary objectives:

```text
Product firmware v1.0.0 release
Customer clean delivery release
GitHub Release asset-based firmware version management
```

Key changes:

- Product release gate aligned with collector-owned filtering architecture.
- Legacy Product firmware LPF constant checks removed from release gate.
- Runtime acceptance now checks raw CAN distance TX, collector-owned filtering policy, comm-lost 1 Hz marker behavior, CAN packet contract, and DS delivery config linkage.
- Product/Customer sync checker no longer compares `uwb_distance_lpf_update_mm` as a main.c runtime marker.
- Product validated, officially exported to Customer, and released as Customer v1.0.0.

Important release constraint:

```text
Product firmware/Core runtime/DS-TWR/CAN payload/cfg binary were not arbitrarily changed during release gate adjustment.
```

## 6. 02 -> 01 Upstream Review Result

After Product v1.0.0, Product changes were reviewed for possible EVB upstream inclusion.

Conclusion:

```text
No full Product-to-EVB reverse promotion.
Only common UWB diagnostic/build infrastructure was minimally upstreamed.
```

Upstreamed to 01 EVB:

- RXDIAG build controls.
- `Release-rxdiag` preset.
- verbose filter compile fix.

Excluded as Product-only:

- CAN/FDCAN TX.
- comm-lost marker runtime behavior.
- Product low-power/standby/wake behavior.
- Product pinmap/FDCAN routing.
- Product/Customer sync gates.
- Product delivery package behavior.

Excluded as Customer/release-only:

- `firmware.bin`.
- `firmware.hex`.
- channel-specific firmware binaries.
- RXDIAG firmware binaries.
- `firmware_variants.json`.
- `manifest.txt`.
- config zip.
- GitHub Release assets.

Deferred future candidate:

- Product standalone distance LPF API.
- `uwb_distance_lpf_t`.
- `uwb_distance_lpf_reset()`.
- `uwb_distance_lpf_update_mm()`.

Deferred reason:

```text
EVB has no call site.
Product v1.0.0 does not apply this LPF before CAN TX.
Importing it now would add dead API without EVB runtime validation evidence.
```

## 7. Documentation Operating Policy

Canonical documentation consolidation report:

```text
C:\Users\ryan\dev\embedded\UWB_STM32\DOCS_CONSOLIDATION_PLAN_v1.0.0.md
```

Policy:

- This handoff is the single default new-session upload.
- Existing `docs/antigravity/analysis`, `docs/antigravity/walkthroughs`, `docs/antigravity/plans`, and `docs/task.md` are evidence/history and must not be bulk-deleted.
- Customer must stay clean: do not add antigravity docs, task logs, internal planning, EVB experiments, Product acceptance internals, or this workspace handoff to Customer.
- Future documentation cleanup should be index-first and deletion-last.

## 8. Common Commands

### 8.1 Product release gate

```powershell
cd C:\Users\ryan\dev\embedded\UWB_STM32\02_stm32-dw3000-g474re
powershell -ExecutionPolicy Bypass -File .\tools\uwb_ops.ps1 gate -Repo product
```

Expected:

```text
Runtime acceptance PASS
Product/Customer sync PASS
Delivery config presets PASS
```

### 8.2 Product Release build

```powershell
cd C:\Users\ryan\dev\embedded\UWB_STM32\02_stm32-dw3000-g474re
cmake --preset Release
cmake --build build\Release --parallel 8
```

### 8.3 Customer delivery validation

```powershell
cd C:\Users\ryan\dev\embedded\UWB_STM32\03_stm32-dw3000-G474RE-customer
powershell -ExecutionPolicy Bypass -File .\tools\check_delivery.ps1
powershell -ExecutionPolicy Bypass -File .\tools\validate_delivery_configs.ps1
```

### 8.4 EVB build validation

```powershell
cd C:\Users\ryan\dev\embedded\UWB_STM32\01_stm32-dw3000-g474re-evb
cmake --preset Release
cmake --build build\Release --parallel 8
cmake --preset Release-rxdiag
cmake --build build\Release-rxdiag --parallel 8
```

## 9. Remaining 01 EVB Local Branches

Known local unmerged branches that should not be deleted without branch-specific review:

```text
ioc-migration
relaunch/ds-runtime-ceiling-clean
rescue/bad-ds-ceiling-experiments-20260421-1206
```

Review commands:

```powershell
git log --oneline main..ioc-migration
git log --oneline main..relaunch/ds-runtime-ceiling-clean
git log --oneline main..rescue/bad-ds-ceiling-experiments-20260421-1206
```

## 10. Hard Rules For Future Sessions

Before making changes, classify the task by repo:

```text
Upstream UWB experiment/diagnostic/core validation -> 01 EVB
Product runtime/gate/acceptance -> 02 Product
Customer delivery/release -> 03 Customer
Electron UI/packaging -> uwb-visualization
```

Never do these without explicit, task-specific approval and evidence:

- Change DS-TWR timing/retry/protocol/ranging sequence.
- Change CAN packet structure.
- Change CAN ID mapping.
- Directly edit cfg binaries.
- Develop/test directly in 03 Customer.
- Copy Product CAN/FDCAN/pinmap/Customer release artifacts into 01 EVB.
- Copy EVB experiment docs or Product internal docs into 03 Customer.
- Modify Electron dashboard port selection, serial routing, raw terminal routing, or provisioning layers unless the task is explicitly about the dashboard.

## 11. Suggested First Message For Future Sessions

Paste this summary when starting a new session if the full handoff is not uploaded:

```text
I am working on a STM32G474RE + DW3000 based BotBox2 UWB firmware project.

There are three repos:

01_stm32-dw3000-g474re-evb:
- EVB upstream experiment/diagnostic/UWB core validation repo.
- Do not import Product CAN/FDCAN/pinmap/customer release artifacts here.

02_stm32-dw3000-g474re:
- Product board runtime repo.
- Product acceptance evidence and release gates are based here.
- v1.0.0-product-accepted exists.
- commit: 49ddb2628330492d3b63ad5a1b2c64e0a0fe5188

03_stm32-dw3000-G474RE-customer:
- Clean customer delivery repo.
- v1.0.0 tag and GitHub Release are complete.
- commit: 339797447686e317526834b7a714668ce9390b59
- release: https://github.com/TheRobotics-SW/botbox2-uwb-stm32/releases/tag/v1.0.0

v1.0.0 state:
- 02 Product main/tag push complete.
- 03 Customer main/tag/release complete.
- 01 EVB upstream candidate review complete and merged to main.
- Product gate all PASS.
- Customer config validation PASS.

Hard rules:
- Do not change DS-TWR timing/retry/protocol/ranging sequence.
- Do not change CAN packet structure or CAN ID mapping.
- Do not directly edit cfg binaries.
- Do not import Product-only features into 01 EVB.
- Do not develop/test directly in 03 Customer.
- Work only in the repo whose role matches the request.
```
