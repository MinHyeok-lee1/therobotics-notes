---
type: doc
doc_date: 2026-10-22
status: 현행
project: "[[UWB제품기준선_허브]]"
original_path: "C:\\Users\\ryan\\Downloads\\UWB_STM32 문서 사용 및 작업 재개 가이드 (2).md"
tags: [문서]
---

# UWB\_STM32 프로젝트 현황 및 개발 재개 기준

Oct 14, 2026 · @MinhyeokLee

**핵심 결론:** 현장 장애, 신규 제품 요구, 출하 변경 필요가 없으면 새 WP를 열지 않습니다. 필요가 생긴 경우에만 관련 Gate를 선택적으로 재개합니다.

**적용 범위:** 이 문서의 동결 판정은 기존 추종 제품(Left / Right / Back 거리 추종)과 공식 출하본에 적용한다. 신규 필드 측위 연구(고정 앵커 기반 위치추정)는 이 동결과 별도로 진행하며 UWB 필드 측위 및 KAIST 협업 액션플랜에서 관리한다.

| 항목 | 내용 |
| --- | --- |
| 기준일 | 2026-10-12 |
| 관리 판정 | `BASELINE FROZEN` · `Mandatory Next WP = NONE` |
| 문서 목적 | 현재 제품·출하 기준선을 유지하면서 개발 재개 조건과 승인 경계를 정한다 (01\~07). 실제 재개 시 어느 문서·repo·preset부터 시작할지 안내한다 (08\~10). |

## 01 관리 결론

신규 개발 WP를 임의로 열지 않습니다. 기존 UWB Product 기준선과 공식 출하본을 유지하고, 사업·제품 요구나 현장 장애가 확인될 때만 관련 Gate를 재개합니다.

- 개발 완료, 문서화 종료, 향후 개선 가능성은 서로 구분한다.
- HOLD / FROZEN은 실패 판정이 아니라 통제된 보류 상태다.

## 02 현재 제품 기준선

### 02.1 제품 동작과 무선 운용

| 항목 | 기준 |
| --- | --- |
| 제품 동작 | 모바일 Tag 1개 + 차량 Anchor 3개로 DS-TWR 거리 측정. 메인보드가 Left / Right / Back 거리 편차로 추종 |
| 무선 운용 | Product CH9, 5 Hz (약 200 ms 주기) |

**주의:** 과거 6 Hz 연구 구성이나 50\~100 ms 주기 표기와 혼동하지 않는다.

### 02.2 저장소 역할

| 저장소 | 역할 |
| --- | --- |
| `02_stm32-dw3000-g474re` | Product 펌웨어 소스 기준 |
| `03_stm32-dw3000-G474RE-customer` | 고객 전달용 미러 (직접 수정 금지) |
| `botbox-stm32` | 메인보드, 최종 모터·안전 제어 권한 |

### 02.3 기능별 상태

| 구분 | 기능 |
| --- | --- |
| 현재 운용 기준선 | 기본 거리 추종, 안전 제어 |
| 승인된 제품 기능 아님 | PDoA 물리적 방위각·직접 조향, L4 실모터 실행, 정량 정확도 보증 |

## 03 Release / Shipping 기준

| 항목 | 값 |
| --- | --- |
| 공식 출하 태그 | `v1.0.2-shipping-build-stabilization` |
| 바이너리 | `02_stm32-dw3000-g474re/delivery/firmware_product_ch9.bin` |
| 크기 | 56,108 bytes |
| SHA-256 | `615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980` |

- 최신 main의 `Product-Release-CH9` 빌드가 있다는 사실만으로 공식 출하물이 바뀌지 않는다.
- 새 기능을 제품에 넣기로 결정하면 별도 Release Candidate 검증과 승인을 거친다.
- 실제 납품·시연 대상 보드가 승인된 출하본을 써야 하는 상황에서만 대상과 아티팩트 무결성을 확인한다.
- 프로젝트 HOLD를 이유로 일괄 재플래싱하지 않는다.

## 04 목적별 재개 Gate

업무 목적에 맞는 Gate만 엽니다. 증상이나 승인된 요구가 없으면 착수하지 않습니다.

| 업무 목적 | 재개 Gate | 착수 조건 | 세부 절차 |
| --- | --- | --- | --- |
| 기존 BotBox 생산·납품 | Release / Shipping 확인 | 출하 일정 또는 대상 식별 시 | 09.1 |
| 현장 추종 정상 운용 | Product baseline 유지 | 증상이 없으면 추가 WP 불필요 | – |
| 신규 펌웨어 출하 | New Release Candidate | 출하할 변경사항 승인 후 | 09.1 |
| Standby / Wake 장애 | `Product-HIL-LowPower-CH9` | 증상 발생 시 | 09.2 |
| UWB 수신·거리 이상 | `Product-RX-Diagnostic-CH9` | 증상 발생 시 | 09.3 |
| PDoA 이상 | Frozen baseline → Diagnostic | 증상 및 원인 분리 필요 시 | 09.4 |
| Mainboard UWB 수신 불가 | CAN3 / `0x201~0x203` | 현장 통신 장애 시 | 09.5 |
| L4 / Jetson 연동 | WP33-C2 선행 Gate | 개발 목표 승인 시(실제 모터 구동 연계 기준) | 05.1, 09.6 |
| 더 정밀한 속도 제어 | DriveScale / Encoder D1 개별 Gate | 제어 성능 요구 확정 시 | 05.2 |
| 거리·방향 정량 사양 | Accuracy Stage-A | 계약·인증·사양 요구 시 | 05.3 |

## 05 고도화 작업의 재개 조건

### 05.1 L4 / 상위 제어

아래 Gate를 순서대로 통과해야 합니다. 현재 Shadow 상태를 출하 기능으로 승격하지 않습니다.

1. 사업 목표 승인
2. DriveScale 물리 qualification
3. 제품 v/w 운용 한계 결정
4. metric v,w → 휠 지령 변환 검증
5. 실제 Computing/CAN 물리 검증
6. 안전 조건 아래 실모터 실행

**적용 범위:** 위 Gate는 제품의 실제 모터 구동 연계에 적용한다. 연구용 데이터 수집, offline 위치 계산 및 구동과 분리된 Jetson·ROS 수신 연구는 해당 목적의 입력·통신 조건에 따라 별도로 진행할 수 있다.

### 05.2 Encoder D1

실측 속도 피드백과 폐루프 제어를 위한 별도 하드웨어 의사결정입니다.

**주의:** open-loop 명령 대비 물리 속도 스케일을 검증하는 DriveScale과 같은 Gate가 아니다.

### 05.3 정확도 Stage-A

거리 ±10 cm 보증, 고객 요구, 인증, 사양서 수치화 등 측정 목표가 확정될 때만 착수합니다.

**주의:** 통제된 시험 환경 없이 임의로 성능을 튜닝하지 않는다.

### 05.4 PDoA

| 항목 | 상태 |
| --- | --- |
| 관측·진단 baseline | `FROZEN` |
| 물리 방위각, Steering Authority | `NOT ESTABLISHED` |

**주의:** 이상이 생기면 기준선과 telemetry 동등성부터 진단한다. 재보정이나 실차 조향으로 바로 넘어가지 않는다.

## 06 변경 통제 원칙

### 06.1 유지할 것

- 공식 Shipping artifact
- Product 기준선
- 저장소 역할
- 통신 계약
- 현재 검증 상태와 증거 경계

### 06.2 금지할 것

- 출하 바이너리 임의 덮어쓰기
- 03 고객 저장소 직접 수정
- 검증 없이 DriveScale을 qualified로 승격
- PDoA 직접 조향
- 안전 인터록 우회
- 임의 신규 CAN ID 생성

### 06.3 재개 승인 최소 조건

1. 사업 또는 현장 요구 명시
2. 관련 Gate와 acceptance 정의
3. 영향 범위 한정
4. 필요한 검증 증거 확보
5. 승인·출하 여부 별도 판정

### 06.4 판정의 유효범위

이 문서는 제공된 인수인계 브리핑과 현황 결정을 근거로 관리 상태를 정리한 것입니다. 저장소·장비·출하 현장을 새로 실시간 재검증했다는 뜻이 아닙니다.

## 07 의사결정 흐름

현장 장애나 실제 제품 요구가 있는지부터 판단합니다.

- **없음** → `BASELINE FROZEN` 유지, 추가 WP 없음
- **있음** → 유형에 따라 진행
  - 기존 제품 출하 → 승인된 Shipping artifact 확인 (09.1)
  - 현장 장애 → 관련 Diagnostic / HIL Gate만 개방 (09.2\~09.5)
  - 신규 기능·성능 요구 → 요구사항 확정 → 선행 Gate → 증거 검증 → Release Candidate (출하 변경 시에만)

**최종 관리 문구**

```text
CURRENT: BASELINE FROZEN / MANDATORY NEXT WP: NONE / REOPEN: BUSINESS NEED OR FIELD ISSUE ONLY
```

**참고 근거:** 사용자가 제공한 프로젝트 정지·재개 판정, 「UWB\_STM32 시스템 인수인계 및 프로젝트 오리엔테이션 브리핑」. 기존 브리핑에 남은 '즉시 실행 Action Items'와 50\~100 ms 주기 표기는 이 문서의 최신 관리 판정 및 Product CH9 5 Hz와 구분한다.

## 08 문서 사용 방법

문서는 목적에 따라 세 종류로 나뉩니다: 전체 구조를 이해하는 문서, 특정 기능을 확인하는 문서, 과거 검증 근거를 확인하는 문서. 작업을 다시 시작할 때 모든 문서를 처음부터 읽지 말고, 아래 순서로 필요한 문서만 확인합니다.

### 08.1 사람 개발자 시작 순서

1. `docs/UWB_SYSTEM_MASTER_GUIDE.md`로 현재 상태 파악
   - 시스템 전체 구조, 현재 Product 기준선
   - Build / CAN / LowPower / Diagnostic / Shipping 상태
2. 작업 유형 결정: 출하 · LowPower · RX · PDoA · CAN · L4 · Dashboard/Provisioning
3. 해당 canonical 문서 확인 (08.3 표 참고)
4. 관련 repo와 실제 source 확인
5. 기존 판정 범위(CLOSED / FROZEN / HOLD / BLOCKED) 확인
6. 다음 중 하나로 진행
   - 기존 범위 안의 문제 → 진단만 수행
   - 신규 요구사항 또는 결함 → 필요한 범위만 WP 생성

### 08.2 AI 세션 시작 순서

새 AI 세션은 아래 순서를 기본 진입점으로 사용합니다.

1. `docs/AI_ENGINEERING_HANDOVER.md`
2. `AGENTS.md`
3. `docs/UWB_SYSTEM_MASTER_GUIDE.md`
4. 관련 canonical 문서
5. 실제 source
6. 필요한 경우에만 historical WP evidence

AI는 과거 `docs/antigravity/...` 문서를 먼저 읽고 현재 상태를 판단하지 않습니다. Historical WP 문서는 현재 판정의 근거 자료일 뿐, 현재 canonical 문서를 덮어쓸 수 없습니다.

### 08.3 문서별 사용 목적

| 문서 | 사용 목적 | 언제 보는가 |
| --- | --- | --- |
| `docs/UWB_SYSTEM_MASTER_GUIDE.md` | 사람용 전체 프로젝트 총정리 | 작업 재개 시 가장 먼저 |
| `docs/AI_ENGINEERING_HANDOVER.md` | AI 세션 인수인계 | 새 AI 세션 시작 시 |
| `docs/UWB_PROGRAM_OVERVIEW.md` | 시스템 및 런타임 구조 개요 | 전체 동작 흐름을 다시 이해할 때 |
| `docs/UWB_BUILD_AND_MODE_GUIDE.md` | Release / HIL / PDoA / RXDIAG 빌드 기준 | 사용할 preset을 확인할 때 |
| `docs/UWB_COMMUNICATION_ARCHITECTURE.md` | CAN1/2/3, 주요 ID, sender/receiver | 통신 문제나 인터페이스 개발 시 |
| `docs/UWB_LOW_POWER_GUIDE.md` | STOP1, Standby, PC13 / PB5 / PC0 | 저전력 문제나 변경 시 |
| `docs/UWB_DIAGNOSTIC_MODES.md` | PDoA / RX Diagnostic | UWB 수신·PDoA 이상 분석 시 |
| `docs/UWB_TOTAL_TECHNICAL_STANDARD_v1.1.md` | 세부 기술 표준 | 구체적인 기술 정의 확인 시 |
| `docs/contracts/UWB_MODULAR_INTERFACE_SPEC_v0.6.md` | 모듈 통신 계약 | CAN protocol field 변경·검토 시 |
| `docs/task.md`, `NEXT_STEPS.md` | 작업 상태와 현재 Gate | WP 상태 확인 시 |
| `docs/antigravity/...` | 과거 작업계획·검증 증거 | 기존 판정 근거를 확인할 때만 |

### 08.4 문서와 소스가 충돌할 때

| 자료 | 판단 기준 |
| --- | --- |
| 현재 canonical 문서 | 시스템 운영 및 상태 |
| 실제 source | 구현 사실 |
| contract / technical standard | protocol·field 정의 |
| historical WP | 과거 검증 근거, provenance |

canonical 문서와 source가 충돌하면 어느 한쪽을 바로 고치지 않습니다. 먼저 어느 쪽이 stale인지 확인합니다.

### 08.5 주의사항

- 전체 문서를 매번 다시 읽지 않는다.
- CLOSED / FROZEN WP를 시간이 지났다는 이유로 다시 열지 않는다.
- Historical WP의 수치나 실험 결과를 현재 Product 기준으로 자동 승격하지 않는다.
- `Release`, `HIL`, `Diagnostic`, `Formal Shipping`을 같은 개념으로 취급하지 않는다.
- 새 CAN ID나 field가 필요해 보여도 기존 contract와 현재 source를 먼저 확인한다.
- 현재 Product baseline과 고도화 기능을 분리해서 판단한다.

## 09 작업 재개 실무 가이드

상황별로 어디서 시작할지 아래 표에서 먼저 찾고, 세부 절차는 09.1\~09.7을 봅니다. 문서는 모두 `docs/` 아래에 있습니다.

| 상황 | 첫 문서 | 첫 repo | 시작점 | 핵심 확인 |
| --- | --- | --- | --- | --- |
| 09.1 출하·유지보수 | `UWB_SYSTEM_MASTER_GUIDE`, `UWB_BUILD_AND_MODE_GUIDE` | `02_stm32-dw3000-g474re` | preset `Product-Release-CH9` | release tag, binary size, SHA-256, Product configuration |
| 09.2 LowPower·Standby·Wake | `UWB_LOW_POWER_GUIDE` | `02_stm32-dw3000-g474re` | preset `Product-HIL-LowPower-CH9` | `main.c` low-power path, PC13 / PB5 / PC0 |
| 09.3 UWB 수신·거리 이상 | `UWB_DIAGNOSTIC_MODES` | `02_stm32-dw3000-g474re` | preset `Product-RX-Diagnostic-CH9` | RX quality, CIR, preamble, framing/error (UART 출력) |
| 09.4 PDoA 이상 | `UWB_DIAGNOSTIC_MODES` | `02_stm32-dw3000-g474re` | preset `Product-PDoA-Diagnostic` | frozen baseline, telemetry schema, calibration (Page126) |
| 09.5 Mainboard UWB 수신·CAN | `UWB_COMMUNICATION_ARCHITECTURE` | `botbox-stm32` | CAN3, ID `0x201~0x203` | UWB collector/controller, `0x211~0x213` (PDoA feature-gated) |
| 09.6 L4·Jetson·외부 Computing | `UWB_SYSTEM_MASTER_GUIDE`, WP33 문서 | `botbox-stm32` | WP33-C2 선행 조건 | `NAV_GOAL 0x400`, `NAV_STATE 0x410`, AutoSource (현재 Shadow only) |
| 09.7 Dashboard·Provisioning | `UWB_SYSTEM_MASTER_GUIDE` | `uwb-visualization` (연계: `02_stm32-dw3000-g474re`) | firmware command / config contract | flash, provisioning, configuration, diagnostic UI |

### 09.1 기존 제품 출하 / 유지보수

출하 기준은 기존 Formal Shipping artifact이거나, 승인된 신규 Release Candidate입니다.

1. 출하 일정이 생기면 기존 v1.0.2를 그대로 쓸지 확인
2. 다음 중 하나로 진행
   - 그대로 사용 → frozen shipping artifact 사용
   - 최신 변경 반영 필요 → New Release Candidate 정의 → 영향 범위 regression → 승인 → Customer clean export

**주의:** 최신 main 빌드를 자동으로 출하본으로 간주하지 않는다.

### 09.2 LowPower / Standby / Wake 문제

주요 확인 플래그: `PRODUCT_LOW_POWER_MODE`, `PRODUCT_LOW_POWER_AUTO_ENTRY`, `PRODUCT_PC0_USER_ACTION`

1. `Product-HIL-LowPower-CH9` preset으로 재현
2. PC13 / PB5 / backup state / wake path 확인
3. source 이상 여부 판단
4. 필요한 경우에만 Product regression

**주의:** DW3000 Deep Sleep 문제와 MCU Standby를 혼동하지 않는다. Release source부터 바로 수정하지 않는다.

### 09.3 UWB 수신 / 거리 이상

1. 거리 튐·수신 불안정이 생기면 RX Diagnostic으로 원인 분리
2. RF / antenna / environment / firmware 중 어디서 생긴 문제인지 구분
3. 실제 firmware defect가 확인되면 그 범위만 수정

**주의:** RX Diagnostic 결과를 Product 기능 변경으로 바로 연결하지 않는다.

### 09.4 PDoA 이상

1. PDoA 값이 이상하면 기존 frozen baseline과 비교
2. telemetry schema / firmware / configuration 동등성 확인
3. 새 defect인지 판정
4. 새 defect가 확인된 경우에만 추가 실험 또는 calibration 재개

**금지 사항**

- Random retuning
- PDoA를 physical AoA로 단정
- PDoA 단독 steering authority
- 기존 3-point calibration을 이유 없이 재수행 (calibration은 자동으로 다시 수행하지 않음)

### 09.5 Mainboard UWB 수신 이상 / CAN 문제

1. Mainboard에서 UWB가 수신되지 않으면, Anchor가 `0x201~0x203`을 실제로 송신하는지 확인
2. CAN3 physical / termination / bitrate 확인
3. F767 filter / RX callback / collector 확인
4. software 문제인지 physical 문제인지 분리

**주의:** CAN1·CAN2와 혼동하지 않는다. Physical Multi-Node CAN Acceptance는 현재 `DEFERRED` 상태임을 유지한다.

### 09.6 L4 / Jetson / 외부 Computing 개발

현재 상태는 Shadow only이며, 첫 Gate는 WP33-C2 선행 조건 검토입니다. 실제 모터 구동까지는 아래 Gate를 순서대로 통과해야 합니다.

1. 사업 목표 승인
2. DriveScale physical qualification
3. 제품 v/w limit 정의
4. metric v,w → wheel command mapping
5. physical Computing/CAN 검증
6. safety acceptance
7. actual motor execution

**적용 범위:** 위 Gate는 제품의 실제 모터 구동 연계에 적용한다. 연구용 데이터 수집, offline 위치 계산 및 구동과 분리된 Jetson·ROS 수신 연구는 해당 목적의 입력·통신 조건에 따라 별도로 진행할 수 있다.

**주의:** DriveScale 하나만 끝내고 바로 motor enable하지 않는다. Encoder D1은 별도 제품 결정 사항이다.

### 09.7 Dashboard / Provisioning

1. 보드 설정·Flash·UI 변경이 필요하면 현재 firmware command / config contract 확인
2. Dashboard consumer 변경
3. 필요 시 Product backend와 함께 영향 분석

**주의:** Dashboard가 firmware contract를 새로 정의하지 않는다.

## 10 작업 재개 공통 절차

어떤 기능이든 아래 순서를 기본으로 따릅니다. 핵심은 신규 요구일 때만 WP를 만들고, 구현 전에 Acceptance 기준부터 정하는 것입니다.

1. 실제 요구 또는 장애 확인
2. `UWB_SYSTEM_MASTER_GUIDE`에서 해당 영역 확인
3. 관련 canonical 문서 확인
4. 실제 source 확인
5. 기존 상태 판정(CLOSED / FROZEN / HOLD / BLOCKED) 확인
6. 기존 기능의 단순 문제인지, 신규 요구사항인지 구분
7. 신규 요구일 때만 WP 정의
8. Acceptance 기준을 먼저 정의
9. 필요한 범위만 구현
10. 필요한 범위만 검증
11. 출하에 영향을 주는 변경이면 Release Candidate 절차 진행
