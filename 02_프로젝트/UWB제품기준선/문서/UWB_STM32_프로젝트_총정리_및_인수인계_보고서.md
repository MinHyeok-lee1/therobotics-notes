---
type: doc
title: "UWB_STM32_프로젝트_총정리_및_인수인계_보고서"
doc_kind: 보고서
version: ""
doc_date: 2026-10-12
status: 현행
project: "[[UWB제품기준선_허브]]"
original_path: "C:\\Users\\ryan\\Downloads\\UWB_STM32_프로젝트_총정리_및_인수인계_보고서.pdf"
sha256: "a7548e6379c3"
size_mb: 0.41
tags: [문서]
conversion: 완전
conversion_tool: "markitdown"
converted_chars: 19511
---
# UWB_STM32_프로젝트_총정리_및_인수인계_보고서

> [!info] 원본 파일
> - 현행: [[02_프로젝트/UWB제품기준선/문서/원본/UWB_STM32_프로젝트_총정리_및_인수인계_보고서.pdf]]

## 본문

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
UWB_STM32
프로젝트 총정리 및 인수인계 보고서
BotBox UWB 추종 시스템 · Product Firmware · Mainboard · Diagnostic · Release
문서 목적
현재 프로젝트의 구조, 저장소/폴더 역할, 시스템 동작, 빌드 모드, 통신, 저전력, 진단 기능, 출하 기준, 검증 상태, 남은 Gate와 재
시작 방법을 한 문서에서 파악하기 위한 사람용 Master Summary입니다. 세부 프로토콜 필드나 구현 판단은 canonical 문서와 실
제 소스가 최종 기준입니다.
기준일: 2026-10-12
1

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
1. Executive Summary - 지금 프로젝트는 어떤 상태인가
최종 상태
기본 UWB Product 기준선과 사람/AI 인수인계 문서는 정리 완료 상태입니다. 완료된 WP를 재오픈할 이유는 없으며, 현재
Mandatory Next WP는 없습니다. Physical CAN, DriveScale, Encoder/D1, 거리·방향 정량 성능, L4 실제 모터 구동은 필요할
때만 별도 Gate로 재개합니다.
|     | 영역  |     | 현재 상태 |     | 핵심 의미 |
| --- | --- | --- | ----- | --- | ----- |
전체 구조·통신·빌드·저전력·진단·출하 기준
| 시스템 문서화 |     | COMPLETE / CLOSED |     |     |     |
| ------- | --- | ----------------- | --- | --- | --- |
정리 완료
3 Anchor 기반 거리 추종 + F767 제어 구조
| 기본 UWB Product |     | BASELINE PRESERVED |     |     |     |
| -------------- | --- | ------------------ | --- | --- | --- |
유지
| Release / LowPower     |     | 기존 Acceptance 유지     |     | 새 변경이 없으면 반복 검증 불필요         |     |
| ---------------------- | --- | -------------------- | --- | --------------------------- | --- |
| PDoA / RXDIAG          |     | 문서/진단 체계 완료          |     | PDoA 물리 AoA 정확도 완료를 뜻하지 않음  |     |
| Formal Shipping v1.0.2 |     | FROZEN               |     | 기존 공식 artifact와 hash 고정     |     |
| Physical CAN           |     | DEFERRED             |     | 실물 ACK 환경에서 필요 시 검증         |     |
| DriveScale             |     | HOLD / NOT QUALIFIED |     | L4 실제 구동 추진 시 물리 스케일 검증 필요  |     |
| Encoder / D1           |     | DECISION PENDING     |     | 측정 속도 feedback을 위한 별도 제품 결정 |     |
| Accuracy Stage-A       |     | HOLD                 |     | 정량 성능 사양이 필요할 때 재개          |     |
새 Release Candidate마다 영향 기반 승인
| 신규 Release |     | NOT APPROVED |     |     |     |
| ---------- | --- | ------------ | --- | --- | --- |
필요
2. 프로젝트 개요
UWB_STM32는 BotBox가 작업자를 추종하기 위한 UWB 거리 측정, 차량 메인보드 제어, 진단·프로비저닝, 통신 계약과 출하
관리까지 포함하는 멀티 저장소 프로젝트입니다. 작업자가 휴대하는 UWB Tag와 차량의 3개 Anchor 간 거리 측정 결과를 차량
메인보드가 수집하여 기존 Left / Right / Back differential ranging 로직으로 주행 명령을 생성합니다.
현재 Product 핵심
Tag ↔ Anchor A1/A2/A3 UWB ranging → Anchor observation CAN3 → F767 Mainboard Collector → Control/Safety →
CAN2 D3PC motor command. Product CH9 기준 ranging cycle은 약 5 Hz(약 200 ms)이며, PDoA는 Release 기본
steering authority가 아닙니다.
3. 프로젝트 폴더 / 저장소 구조
실무적으로는 UWB_STM32 루트 안의 주요 4개 프로젝트 폴더를 먼저 구분하고, 별도 연관 저장소 2개를 함께 이해하면 됩니
다.
2

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
3.1 UWB_STM32 루트 내 주요 4개 폴더
폴더 역할 수정 원칙 언제 보는가
EVB / upstream / DW3000 실험·알 DW3000 드라이버/실험 원형, EVB
01_stm32-dw3000-g474re-evb Product 기능을 직접 넣지 않음
고리즘 연구용 재현, upstream 비교
Product Firmware Authority. Release, LowPower,
02_stm32-dw3000-g474re G474 + DW3000의 실제 제품 소스 제품 변경은 여기서 수행 PDoA/RXDIAG, CAN observation,
기준 NVM, 출하 artifact
03_stm32-dw3000-G474RE-
고객 납품용 clean/sanitized export 직접 수정 금지. 02에서 export 고객 전달본 생성·검토 시
customer
Electron 기반 dashboard / 보드 설정, 플래싱, UART/CAN 시각
uwb-visualization 펌웨어/wire 정의를 재정의하지 않음
provisioning / flashing consumer 화, calibration workflow
3.2 연관 저장소 및 외부 제어 프로젝트
저장소 역할 주의점
호스트 parser/replay 및 wire/telemetry 검 Product firmware source가 아니라
uwb-host-core
증 하네스 protocol consumer/support 역할
STM32F767 차량 Mainboard. CAN3
실제 차량 모션과 안전의 최종 권한. UWB
botbox-stm32 UWB 수집, follow/control, safety, CAN2
Product repo와 역할을 혼동하지 않음
D3PC/L4 interface
C:\Users\ryan\dev\embedded\UWB_STM32
├─ 01_stm32-dw3000-g474re-evb
├─ 02_stm32-dw3000-g474re
├─ 03_stm32-dw3000-G474RE-customer
├─ uwb-host-core
├─ uwb-visualization
└─ docs / contracts / antigravity / governance files
별도 차량 제어 repo:
C:\Users\ryan\dev\embedded\botbox-stm32
4. 현재 시스템 동작 구조
[작업자 Tag 0x1001]
⇅ UWB ranging (Product CH9 기준 약 5 Hz / 약 200 ms)
[Anchor A1 0x2001] [A2 0x2002] [A3 0x2003]
└──── CAN3 250 kbps: 0x201..0x203 거리 관측 ────┐
▼
[F767 Mainboard]
Collector → Control → Safety
Left/Right/Back differential ranging
│
CAN2 250 kbps: 0x301 / 0x302
▼
[D3PC Motor Driver]
▼
[Robot]
CAN1: Ultrasonic ring 0x521..0x528
CAN2: D3PC + optional IF-4/L4/shadow/system management
CAN3: UWB observation bus
현재 제품은 generic trilateration이나 wheel encoder 기반 dead reckoning을 기본 추종 알고리즘으로 사용하지 않습니다.
PDoA는 관측·진단 경로가 구현되어 있지만 물리 AoA/절대 방위각이 확립된 steering authority로 취급하지 않습니다.
3

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
5. 현재 Product 추종 로직
구분 현재 기준
거리 입력 Anchor A1/A2/A3의 거리 관측
좌우 판단 Left / Right 거리 차이를 이용한 differential ranging
전후 판단 Front pair와 Back anchor 관계를 이용한 기존 follow logic
PDoA 관측/진단/보정 인프라 존재. Release 기본 steering authority 아님
현재 measured wheel velocity feedback 미확립. Decision D1 별
Encoder
도
NAV_GOAL/NAV_STATE shadow 경로는 존재하나 actual motor
L4
execution은 BLOCKED
6. 빌드 / Preset 총정리
Product repo의 canonical preset은 목적별로 분리되어 있습니다. Release, HIL, Diagnostic을 서로 같은 출하 펌웨어로 취급
하면 안 됩니다.
| Preset              | 채널  | Low Power              | 목적                  | 출하 여부          |
| ------------------- | --- | ---------------------- | ------------------- | -------------- |
|                     |     | Mode 2 Standby / Auto  | 기본 Product release  |                |
| Product-Release-CH9 | CH9 |                        |                     | 새 후보는 별도 승인 필요 |
|                     |     | Entry ON               | profile             |                |
Mode 2 Standby / Auto
Product-Release-CH5 CH5 CH5 release profile CH5 사용 시 별도 승인 범위
Entry ON
Product-HIL-Runtime-CH9 CH9 Mode 2 / Auto Entry OFF 연속 runtime/HIL 확인 출하용 아님
| Product-HIL-LowPower- |     |                        | Standby/Wake low-power  |        |
| --------------------- | --- | ---------------------- | ----------------------- | ------ |
|                       | CH9 | Mode 2 / Auto Entry ON |                         | 출하용 아님 |
| CH9                   |     |                        | 검증                      |        |
PDoA probe/telemetry
| Product-PDoA-Diagnostic | CH9 | Mode 0 |     | 진단 전용 |
| ----------------------- | --- | ------ | --- | ----- |
engineering
| Product-RX-Diagnostic- |     |        | DW3000 RX diagnostic  |       |
| ---------------------- | --- | ------ | --------------------- | ----- |
|                        | CH9 | Mode 0 |                       | 진단 전용 |
| CH9                    |     |        | UART logging          |       |
Product-RX-Diagnostic-
|     | CH5 | Mode 0 | CH5 RX diagnostic | 진단 전용 |
| --- | --- | ------ | ----------------- | ----- |
CH5
구분 원칙
Release = 제품 운용 후보 profile, HIL = 검증 profile, PDoA/RXDIAG = 진단 profile입니다. Diagnostic profile은 출하 승인 대
상으로 취급하지 않습니다.
| 7. Release 와 Formal Shipping |     |     |     |     |
| ---------------------------- | --- | --- | --- | --- |
항목 현재 기준
Product-Release-CH9는 현재 소스에서 재현 가능한 Product
Release profile
profile
4

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
항목 현재 기준
| Formal Shipping tag |     |     | v1.0.2-shipping-build-stabilization      |     |     |
| ------------------- | --- | --- | ---------------------------------------- | --- | --- |
| Commit              |     |     | e49567af815828538b7d748a85ac608f0041fba2 |     |     |
| Source provenance   |     |     | f8dce32c4d9a                             |     |     |
02_stm32-dw3000-g474re/delivery/
Artifact
firmware_product_ch9.bin
| Size |     |     | 56,108 bytes |     |     |
| ---- | --- | --- | ------------ | --- | --- |
615EEC2487330845A293BAAB1A435BC91434361B0F7265
SHA-256
AC12AFE434E1505980
기존 v1.0.2를 재사용하는 경우 frozen artifact의 provenance와 hash를 유지합니다. 최신 main을 새 제품에 반영하려면 그
빌드를 자동으로 “출하본”이라 부르지 않고 별도 Release Candidate 승인 절차를 거쳐야 합니다.
8. Low Power 구조
|        | 모드/입력 |                  | 의미  |                    | 현재 운용 원칙 |
| ------ | ----- | ---------------- | --- | ------------------ | -------- |
| Mode 0 |       | Low power 진입 비활성 |     | Diagnostic 계열에서 사용 |          |
Mode 1 STOP1 MCU 저전력 상태, retention 경로 실험/검증 이력과 source 기준으로 취급
Product 기본 low-power mode. Wake 시
| Mode 2 Standby |     |     |     | Release/HIL-LowPower 핵심 |     |
| -------------- | --- | --- | --- | ----------------------- | --- |
reset 경로
| PC13 / WKUP2 |     | Standby wake/start 입력 |     | 제품 wake path                 |     |
| ------------ | --- | --------------------- | --- | ---------------------------- | --- |
| PB5          |     | Low-power request 입력  |     | runtime request path         |     |
| PC0          |     | User/test action 입력   |     | PRODUCT_PC0_USER_ACTION으로 제어 |     |
중요
MCU STOP/Standby와 DW3000 Deep Sleep은 다른 개념입니다. Product runtime에서 DW3000 deep sleep을 재시도하는
작업은 금지 상태를 유지합니다. 정확한 소비전류 수치는 실측 evidence가 확인된 값만 공식 수치로 사용합니다.
9. CAN 통신 아키텍처
9.1 버스 역할
Bus 현재 역할
| CAN1 |     |     | Ultrasonic sensor ring: 0x521..0x528 |     |     |
| ---- | --- | --- | ------------------------------------ | --- | --- |
D3PC 0x301/0x302, optional IF-4/L4 0x400/0x410, relay
CAN2
0x240, system mgmt 0x082/0x702, third-party drive 0x100
UWB subsystem observations: distance 0x201..0x203, PDoA
CAN3
V2 0x211..0x213, optional modular 0x240
5

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
9.2 주요 ID와 상태
|     | CAN ID |     | 기능  |     | 상태  |
| --- | ------ | --- | --- | --- | --- |
0x201..0x203 Anchor distance observation IMPLEMENTED / Product core
IMPLEMENTED / FEATURE GATED / Release 기
| 0x211..0x213 |     | PDoA V2 observation |     |     |     |
| ------------ | --- | ------------------- | --- | --- | --- |
본 OFF
| 0x240 |     | UWB_RESULT_A modular result |     | IMPLEMENTED / DEFAULT OFF |     |
| ----- | --- | --------------------------- | --- | ------------------------- | --- |
0x301 / 0x302 D3PC left/right command IMPLEMENTED / current drive path
IMPLEMENTED / SOFTWARE TESTED /
| 0x100 |     | DRIVE_CMD third-party v,w |     |     |     |
| ----- | --- | ------------------------- | --- | --- | --- |
DEFAULT OFF / BACKEND GATED
0x400 / 0x410 NAV_GOAL / NAV_STATE SHADOW ONLY / actual motion blocked
0x082 / 0x702 SYS_FAULT / SYS_HEARTBEAT IMPLEMENTED / DEFAULT OFF
| 0x010 |     | SYS_ESTOP |     | CONTRACT / runtime RX not wired |     |
| ----- | --- | --------- | --- | ------------------------------- | --- |
0x110 / 0x111 DRIVE_FB BLOCKED / measured velocity not established
| 0x250 |     | UWB_MAP_RANGE |     | DEFERRED |     |
| ----- | --- | ------------- | --- | -------- | --- |
contract-defined; runtime writer/read path
| 0x582 / 0x602 |     | CFG_RSP / CFG_REQ |     |     |     |
| ------------- | --- | ----------------- | --- | --- | --- |
limited
10. PDoA / RX Diagnostic
|     | 구분  |                                   | 현재 가능한 것 |                                             | 현재 금지/미확립 |
| --- | --- | --------------------------------- | -------- | ------------------------------------------- | --------- |
|     |     | V2 observation frame, telemetry,  |          | physical AoA, absolute azimuth, front/rear  |           |
PDoA Observation
|     |     | calibration backend/NVM          |     | from PDoA alone                 |     |
| --- | --- | -------------------------------- | --- | ------------------------------- | --- |
|     |     | 위상/품질 engineering 관찰, 기존 frozen  |     | 문제 없는데 random retuning, direct  |     |
PDoA Diagnostic
|     |     | baseline 확인 |     | steering authority |     |
| --- | --- | ----------- | --- | ------------------ | --- |
별도 0x502/0x503 diagnostic CAN frame 생
| RX Diagnostic |     | UART 기반 DW3000 RX 상태/품질 분석 |     |     |     |
| ------------- | --- | -------------------------- | --- | --- | --- |
성
synthetic Page126 값을 qualification으로 취
| Calibration storage |     | Page126 PDoA calibration NVM |     |     |     |
| ------------------- | --- | ---------------------------- | --- | --- | --- |
급
| Product config |     | Page127 configuration |     | Page126과 혼동 금지 |     |
| -------------- | --- | --------------------- | --- | -------------- | --- |
Synthetic NVM 주의
COM5에 과거 synthetic Page126 값(C=12000, L=-25000, R=30000)이 남아 있을 수 있으므로
TEST_SYNTHETIC_NOT_QUALIFIED로 취급합니다.
6

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
11. 완료된 작업과 현재 Gate
11.1 완료 / 동결된 큰 작업
영역 상태 설명
DW3000 boot recovery software fault-
Boot Recovery CLOSED
injection acceptance 완료
UART error recovery software acceptance
UART RX Recovery CLOSED
완료
continuous runtime, Standby/Wake 등 기존
Runtime / LowPower 기존 HIL acceptance 유지
evidence 유지
Product Release/HIL/Diagnostic profiles 정
Preset normalization CLOSED
리
Observation contract, calibration backend,
PDoA contracts / calibration FROZEN
dashboard integration 완료
Mainboard observer / modular result FROZEN UWB observer와 0x240 경로 software 구현
Third-party drive abstraction FROZEN 0x100 구현/테스트, default off
System management FROZEN heartbeat/fault reporting default off
policy/shadow path 검증, actual actuation
L4 shadow / AutoSource FROZEN
금지
Documentation / Handover CLOSED Human Master Guide + AI handover ready
11.2 아직 남아 있는 Gate
Gate 상태 재개 조건
실제 receiver/ACK와 적절한 CAN harness가
Physical Multi-Node CAN Continuity DEFERRED
준비될 때
L4/third-party metric drive를 실제 제품화할
DriveScale Physical Qualification HOLD / NOT QUALIFIED
때
measured velocity/closed-loop 요구가 확정
Wheel Encoder / Decision D1 DECISION PENDING
될 때
제품 사양/고객/인증에서 정량 성능값이 필요할
Distance / Direction Accuracy Stage-A HOLD
때
DriveScale 외에도 v/w limits, execution
WP33-C2 Actual L4 Motion BLOCKED mapping, physical CAN/safety validation 필
요
실제 변경분을 출하할 필요가 생길 때 영향 기반
New Release Candidate Approval NOT APPROVED
regression/approval
12. 문서 위치 및 내용 요약
사람이 프로젝트를 다시 인수받을 때는 아래 순서를 권장합니다. Historical WP 자료는 provenance/evidence 확인용이며
canonical 문서를 덮어쓰지 않습니다.
7

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
|     | 우선순위 |     | 문서 위치 |     | 내용 / 언제 읽는가 |
| --- | ---- | --- | ----- | --- | ----------- |
사람용 최상위 진입점. 프로젝트 구조, 현재 상태,
| 1   |     | docs/UWB_SYSTEM_MASTER_GUIDE.md |     |     |     |
| --- | --- | ------------------------------- | --- | --- | --- |
build, CAN, low power, shipping, gate 총정리
| 2   |     | docs/UWB_PROGRAM_OVERVIEW.md |     | 개발자용 시스템 개요와 전체 동작 흐름 |     |
| --- | --- | ---------------------------- | --- | --------------------- | --- |
Release/HIL/PDoA/RXDIAG preset과 build
| 3   |     | docs/UWB_BUILD_AND_MODE_GUIDE.md |     |     |     |
| --- | --- | -------------------------------- | --- | --- | --- |
option 기준
|     |     | docs/ |     | CAN1/2/3 topology, 주요 ID, sender/receiver,  |     |
| --- | --- | ----- | --- | ------------------------------------------- | --- |
4
|     |     | UWB_COMMUNICATION_ARCHITECTURE.md |     | 구현 상태 |     |
| --- | --- | --------------------------------- | --- | ----- | --- |
STOP1/Standby, PC13/PB5/PC0,
| 5   |     | docs/UWB_LOW_POWER_GUIDE.md |     |     |     |
| --- | --- | --------------------------- | --- | --- | --- |
wake/recovery 정책
6 docs/UWB_DIAGNOSTIC_MODES.md PDoA Diagnostic, RXDIAG 사용 목적과 제한
docs/
| 7   |     | UWB_TOTAL_TECHNICAL_STANDARD_v1.1. |     | 세부 기술 표준과 시스템 정의 |     |
| --- | --- | ---------------------------------- | --- | ---------------- | --- |
md
|     |     | docs/contracts/ |     | 모듈화 통신 인터페이스의 canonical protocol  |     |
| --- | --- | --------------- | --- | --------------------------------- | --- |
8
|     |     | UWB_MODULAR_INTERFACE_SPEC_v0.6.md |     | contract |     |
| --- | --- | ---------------------------------- | --- | -------- | --- |
새 AI 세션 진입점. 이후 AGENTS.md → 관련
| AI  |     | docs/AI_ENGINEERING_HANDOVER.md |     |     |     |
| --- | --- | ------------------------------- | --- | --- | --- |
canonical docs → source 순서
작업상태 docs/task.md / NEXT_STEPS.md 현재 WP/task ledger와 다음 작업 상태
과거 WP plans/walkthroughs. historical
| 증거  |     | docs/antigravity/... |     |     |     |
| --- | --- | -------------------- | --- | --- | --- |
evidence, canonical master truth 아님
12.1 코드/설정에서 자주 찾는 위치
대상 위치/기준
| Product presets |     |     | 02_stm32-dw3000-g474re/CMakePresets.json |     |     |
| --------------- | --- | --- | ---------------------------------------- | --- | --- |
Product compile options 02_stm32-dw3000-g474re/CMakeLists.txt
Formal shipping binary 02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin
Mainboard UWB collector/control botbox-stm32/Core/App/controller 및 manager 계열
PDoA CAN contract 02 Product의 product_pdoa_can.* + modular contract
| Dashboard/provisioning |     |     | uwb-visualization |     |     |
| ---------------------- | --- | --- | ----------------- | --- | --- |
| Host parser/replay     |     |     | uwb-host-core     |     |     |
13. 다시 시작할 때의 진입 경로
|     | 상황  |                                      | 첫 진입점 |                                    | 주의  |
| --- | --- | ------------------------------------ | ----- | ---------------------------------- | --- |
|     |     | Formal shipping artifact 또는 Product- |       | 기존 v1.0.2와 새 Release Candidate를 혼동 |     |
기존 제품 출하/유지
|     |     | Release-CH9 검토 |     | 하지 않음 |     |
| --- | --- | -------------- | --- | ----- | --- |
Standby/Wake 문제 Product-HIL-LowPower-CH9 원인 확인 후 필요 시 Release regression
| UWB RX 이상 |     | Product-RX-Diagnostic-CH9/CH5 |     | Release 소스부터 수정하지 않음 |     |
| --------- | --- | ----------------------------- | --- | -------------------- | --- |
8

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
|     | 상황  |                                    | 첫 진입점 |                                      | 주의  |
| --- | --- | ---------------------------------- | ----- | ------------------------------------ | --- |
|     |     | Frozen baseline 확인 → Product-PDoA- |       | 새 defect가 없으면 calibration/tuning 재개  |     |
PDoA 이상
|     |     | Diagnostic |     | 금지  |     |
| --- | --- | ---------- | --- | --- | --- |
Physical CAN acceptance가 DEFERRED였음
| Mainboard UWB 수신 불가 |     | CAN3 + 0x201..0x203 확인 |     |     |     |
| ------------------- | --- | ---------------------- | --- | --- | --- |
을 기억
DriveScale만 끝내면 즉시 actuation 가능하다
| L4 개발 재개 |     | WP33-C2 선행 gate 재검토 |     |     |     |
| -------- | --- | ------------------- | --- | --- | --- |
고 단정하지 않음
| 새 하드웨어 |     | 변경 영향 분석 |     | 영향받는 acceptance만 재검증 |     |
| ------ | --- | -------- | --- | -------------------- | --- |
현재 Mandatory Next WP
없음. 장애, 신규 요구사항, 하드웨어 변경, 신규 출하 후보가 생길 때 해당 범위만 다시 엽니다.
14. 작업 금지 / Governance
 03_stm32-dw3000-G474RE-customer를 직접 수정하지 않는다.
 Formal shipping artifact를 임의로 덮어쓰거나 최신 빌드를 자동으로 출하본이라 부르지 않는다.
 DW3000 deep sleep 재시도를 제품 작업으로 열지 않는다.
 새 결함/요구가 없는데 PDoA random retuning이나 3-point calibration campaign을 재개하지 않는다.
 PDoA를 physical AoA / absolute azimuth / standalone steering authority로 과장하지 않는다.
 DriveScaleConfig.is_qualified를 물리 qualification 없이 true로 승격하지 않는다.
 NAV_GOAL을 안전/authority policy를 우회하여 motor command에 직접 연결하지 않는다.
 문서와 source에 없는 새로운 CAN ID나 protocol field를 즉흥적으로 추가하지 않는다.
CLOSED/ACCEPTED WP를 단지 시간이 지났다는 이유로 다시 검증하지 않는다.

9

UWB_STM32 프로젝트 총정리 및 인수인계 보고서
15. 한 페이지 상태 요약
CURRENT BASELINE
- 기본 UWB Product 구조: PRESERVED
- Product CH9 ranging: 5 Hz (~200 ms)
- Follow: Left / Right / Back differential ranging
- Human/AI handover: READY
CURRENT PRODUCT
- UWB Anchor A1/A2/A3 → CAN3 → F767 Collector/Control/Safety → CAN2 D3PC
- CAN1 ultrasonic, CAN2 drive/optional L4, CAN3 UWB
- PDoA observation: implemented / feature-gated / Release default OFF
CURRENT SHIPPING
- v1.0.2-shipping-build-stabilization
- firmware_product_ch9.bin / 56,108 bytes
- SHA256 615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980
CURRENT BLOCKERS / HOLD
- Physical Multi-Node CAN: DEFERRED
- DriveScale: HOLD / NOT QUALIFIED
- Encoder D1: DECISION PENDING
- Accuracy Stage-A: HOLD
- L4 actual motion: BLOCKED
- New Release shipping: NOT APPROVED
SAFE NEXT ACTION
- Mandatory Next WP: NONE
- 실제 장애/제품 요구/하드웨어 변경/신규 출하 후보가 생길 때 해당 범위만 재개
DO NOT TOUCH
- Customer repo direct edit
- DW3000 deep sleep retry
- Random PDoA retuning
- Unqualified DriveScale enable
- New CAN ID invention
- Frozen shipping artifact overwrite
END OF REPORT
10
