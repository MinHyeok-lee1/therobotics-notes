---
type: doc
doc_date: 2026-07-24
status: 현행
project: "[[KAIST필드측위_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\카이스트\\UGV_시스템_아키텍처_및_제어_인터페이스_설계서_v1.3.md"
tags: [문서]
---

# UGV 시스템 아키텍처 및 제어 인터페이스 설계서

**Architecture Baseline v1.3**

> **목적**  
> KAIST Jetson 기반 고수준 자율주행 계층과 더로보틱스 차량 플랫폼 간의 시스템 아키텍처, 책임 경계, 메시지 인터페이스, 안전 상태 머신 및 상세설계 검증 항목을 정의한다.

---

## 1. 전체 시스템 아키텍처

KAIST의 고수준 인지·판단 영역(Jetson)과 더로보틱스의 센서·구동 영역(Gateway + Main MCU)을 분리한다.

Jetson은 UWB·비전·IMU·Odom을 융합해 추정한 **현재 위치(Current Pose)** 및 **VLM 상황인지 Context**를 상태 정보로 제공하고, 불확실성과 VLM 맥락이 반영된 **목표 위치(Target Waypoint)** 및 **행위 맥락(Planning Context)**을 주행 명령으로 전달한다.

```text
                    KAIST 영역 (High-Level)
┌───────────────────────────────────────────────────────────┐
│                     Jetson Orin NX                        │
│                                                           │
│ - VLM Scene Context Analysis (Scene, Hazards, Margins)   │
│ - Sensor Fusion (UWB + Vision/VIO + IMU + Odom)          │
│ - Localization (x, y, yaw + Covariance/Uncertainty)      │
│ - Uncertainty-aware Waypoint-level Planning              │
│ - Logging & Rosbag2 Replay Engine                        │
└──────────────▲───────────────────────────────┬────────────┘
               │                               │
   Sensor Data │                               │ Navigation Output
               │                               │
   UWB / IMU   │                               │ 1) State: CurrentPoseState
   Odom/Health │                               │ 2) Command: TargetWaypointCommand
               │                               ▼
────────────────────────────────────────────────────────────
          Jetson ↔ Vehicle Interface
          (ROS 2 Node / Driver ↔ Gateway Protocol)
────────────────────────────────────────────────────────────
               │                               │
┌──────────────┴───────────────────────────────▼────────────┐
│              Sensor & Vehicle Gateway MCU                │
│                                                          │
│ - UWB / IMU Data Acquisition                             │
│ - Odom / Vehicle State Collection                        │
│ - Sensor CFG / Preset Source of Truth (Version/CRC)      │
│ - Time Sync Master (PTP Primary / Custom Packet Fallback)│
│ - Sensor Health & Diagnostics                            │
│ - Protocol Conversion & Command Validation               │
└──────▲───────────────────────▲───────────────┬────────────┘
       │                       │               │
UWB ───┤                  Odom │               │ Navigation Output
IMU ───┘         Vehicle State │               │ (State + Command + Context)
                               │               ▼
                               │      ┌─────────────────────────────┐
                               └──────┤          Main MCU           │
                                      │                             │
                                      │ - Safety State Machine Owner│
                                      │ - Waypoint Tracking Adapter │
                                      │   (VLM & Speed Scaling)     │
                                      │ - Existing Driving Control  │
                                      │ - Motion / Motor Control    │
                                      │ - Hardware Local Safety     │
                                      └────▲─────────────────┬──────┘
                                           │                 │
                                   Encoder │                 │ Motor CAN
                                           │                 ▼
                                          UGV
```

---

## 2. 상세 인터페이스 메시지 명세

### 2.1 `SensorHealth.msg`

```text
# Status Enum Definitions
uint8 STATUS_GOOD = 0
uint8 STATUS_DEGRADED = 1
uint8 STATUS_NLOS = 2
uint8 STATUS_FAULT = 3

uint8 status                     # Sensor operational state
float32 confidence               # 0.0 ~ 1.0 confidence level
uint8 num_anchors                # Active UWB anchors count (UWB specific)
float32 avg_range                # Average range distance (meters)
```

### 2.2 `HazardInfo.msg`

```text
# Hazard Type Enum
uint8 TYPE_UNKNOWN = 0
uint8 TYPE_TREE = 1
uint8 TYPE_POLE = 2
uint8 TYPE_PERSON = 3
uint8 TYPE_VEHICLE = 4

uint8 type                       # Detected hazard category
float32 distance                 # Distance to hazard (meters)
float32 angle                    # Relative angle in base_link (rad)
float32 risk_level               # Risk severity: 0.0 (Safe) ~ 1.0 (Critical)
```

### 2.3 `CurrentPoseState.msg`

```text
std_msgs/Header header                      # stamp (ROS 2 Time), frame_id ("map")

# 1. Pose Data
geometry_msgs/Point position                # x, y, z=0 (meters)
float32 yaw                                 # heading angle (rad, CCW)

# 2. Uncertainty & Confidence
# Main MCU 연산 최적화: Diagonal Covariance
float32[3] position_variance                # Var(x), Var(y), Var(z)
float32 yaw_variance                        # Var(yaw)
float32 overall_confidence                  # 0.0 ~ 1.0 (Integrated confidence)

# 3. Sensor Health
SensorHealth uwb_health                     # UWB subsystem health
SensorHealth vision_health                  # Vision/VIO health
SensorHealth imu_odom_health                # Dead reckoning health

# 4. VLM Context
uint8 SCENE_UNKNOWN = 0
uint8 SCENE_ROW_FOLLOWING = 1
uint8 SCENE_ROW_END = 2
uint8 SCENE_TURN_SPACE = 3
uint8 SCENE_OBSTACLE = 4
uint8 SCENE_OPEN_AREA = 5

uint8 scene_type                            # Structured Scene Category
bool vlm_available                          # Quick fallback flag when VLM fails
float32 row_direction                       # Crop row orientation angle (rad)
float32 left_margin                         # Left drivable margin (meters)
float32 right_margin                        # Right drivable margin (meters)
float32 forward_clear                       # Forward obstacle-free distance (meters)

HazardInfo[] hazards                        # Dynamic & Static hazards
bool row_end_detected                       # Row end approach flag
bool turn_feasible                          # Turning maneuver space availability
string scene_description                    # Raw VLM output text (Optional for Logging/Debug)
```

### 2.4 `TargetWaypointCommand.msg`

```text
std_msgs/Header header                      # stamp (ROS 2 Time), frame_id ("map")

# 1. Waypoint Target
geometry_msgs/Point target_waypoint         # Target x, y (meters in map frame)
float32 target_yaw                          # Optional target heading (rad)

# 2. Planning Context
uint8 CMD_UNKNOWN = 0
uint8 CMD_ROW_FOLLOW = 1
uint8 CMD_APPROACH_ROW_END = 2
uint8 CMD_EXECUTE_TURN = 3
uint8 CMD_AVOID_OBSTACLE = 4
uint8 CMD_STOP = 5
uint8 CMD_RECOVER = 6

uint8 command_type                          # High-level behavior intent
uint8 priority                              # 1 (Lowest) ~ 10 (Highest)
float32 confidence                          # Planner algorithm confidence (0.0~1.0)
float32 max_speed_limit                     # High-level suggested speed cap (m/s)
bool emergency_stop                         # Immediate stop override request from VLM

# 3. Validation & Relative Timeout
uint32 sequence_id                          # Command continuity check ID
builtin_interfaces/Duration timeout         # Relative validity duration (e.g., 200ms)
```

---

## 3. Main MCU 내부 제어 흐름 및 Adapter 구현

Main MCU는 수신된 `CurrentPoseState`와 `TargetWaypointCommand`를 바탕으로 상대 좌표 연산을 수행하고, Sequence ID 검증(Dead-man switch), VLM 맥락, 불확실성 및 Risk 기반 Non-linear Speed Scaling을 거쳐 하위 Existing Driving Logic으로 주행 인자를 전달한다.

```cpp
#include <algorithm>
#include <cmath>

struct RelativeCommand {
    float x_rel;
    float y_rel;
    float heading_error;
    float dist;
    float speed_limit;
    bool stop_requested;
};

class WaypointTrackingAdapter {
private:
    uint32_t last_sequence_id_{0};
    uint32_t missing_seq_count_{0};

    const float CRITICAL_RISK_THRESHOLD = 0.85f;
    const float HIGH_UNCERTAINTY_THRESH = 0.50f;

    float getHighestHazardRisk(const std::vector<HazardInfo>& hazards) {
        float max_risk = 0.0f;
        for (const auto& h : hazards) {
            if (h.risk_level > max_risk) max_risk = h.risk_level;
        }
        return max_risk;
    }

public:
    float computeSpeedScale(const CurrentPoseState& state,
                            const TargetWaypointCommand& cmd) {
        float scale = 1.0f;

        // 1. Localization Uncertainty Scaling
        if (state.overall_confidence < HIGH_UNCERTAINTY_THRESH) {
            scale *= std::max(0.3f, state.overall_confidence * 1.4f);
        }

        // 2. Hazard Risk Non-Linear Scaling
        float max_risk = getHighestHazardRisk(state.hazards);
        if (max_risk > 0.7f) {
            scale *= (1.0f - (max_risk * 0.8f));
        }

        // 3. Scene-specific Behavior Modulation
        if (state.scene_type == CurrentPoseState::SCENE_ROW_END) {
            scale *= 0.75f;
        } else if (state.scene_type == CurrentPoseState::SCENE_OBSTACLE) {
            scale *= 0.50f;
        }

        // 4. Dead-man Switch: Sequence ID Continuity Check
        if (cmd.sequence_id != last_sequence_id_ + 1) {
            missing_seq_count_++;
            if (missing_seq_count_ > 3) {
                scale *= 0.5f;
            }
        } else {
            missing_seq_count_ = 0;
        }

        return std::clamp(scale * cmd.max_speed_limit,
                          0.0f,
                          cmd.max_speed_limit);
    }

    RelativeCommand computeRelativeCommand(
        const CurrentPoseState& state,
        const TargetWaypointCommand& cmd) {

        RelativeCommand rel_cmd;
        rel_cmd.stop_requested = false;

        // Immediate Emergency Stop Request from High-Level Planner / VLM
        if (cmd.emergency_stop || !state.vlm_available) {
            rel_cmd.stop_requested = true;
            rel_cmd.speed_limit = 0.0f;
            return rel_cmd;
        }

        // 1. World (map) -> Robot (base_link) Relative Transform
        TransformMapToBase(cmd.target_waypoint,
                           state.position,
                           state.yaw,
                           rel_cmd.x_rel,
                           rel_cmd.y_rel,
                           rel_cmd.heading_error,
                           rel_cmd.dist);

        // 2. Compute Modulated Speed Limit
        rel_cmd.speed_limit = computeSpeedScale(state, cmd);

        // 3. Risk Threshold Hard Override
        if (getHighestHazardRisk(state.hazards) >= CRITICAL_RISK_THRESHOLD) {
            rel_cmd.stop_requested = true;
            rel_cmd.speed_limit = 0.0f;
            return rel_cmd;
        }

        // Update Sequence Tracking State
        last_sequence_id_ = cmd.sequence_id;

        // 4. Final Delegation to Existing Driving Control Logic
        return existingDrivingLogic(rel_cmd.x_rel,
                                    rel_cmd.y_rel,
                                    rel_cmd.heading_error,
                                    rel_cmd.speed_limit);
    }
};
```

---

## 4. Safety State Machine 및 전환 규약

Main MCU가 전체 시스템의 **Final Safety Authority**를 가진다.

### 4.1 State Machine

```mermaid
stateDiagram-v2
    [*] --> POWER_ON
    POWER_ON --> INIT
    INIT --> SAFE_STOP : Self-Test Passed
    INIT --> FAULT : Self-Test Failed

    SAFE_STOP --> MANUAL : Remote Controller Input Detected
    SAFE_STOP --> KAIST_AUTONOMOUS : Jetson Ready & Heartbeat OK & User Start
    SAFE_STOP --> EXISTING_FOLLOW : Jetson Offline & UWB Active & User Select

    state KAIST_AUTONOMOUS {
        [*] --> NORMAL_NAV
        NORMAL_NAV --> RECOVERY : VLM CMD_RECOVERY & Hazard Obstacle Stuck
        RECOVERY --> NORMAL_NAV : Recovery Sequence Complete
    }

    KAIST_AUTONOMOUS --> DEGRADED : Pose Age > 400ms OR VLM Conf < 0.25 OR Comm Timeout > 300ms
    KAIST_AUTONOMOUS --> MANUAL : Manual Override Input Detected
    KAIST_AUTONOMOUS --> SAFE_STOP : E-Stop / Bumper / Risk > 0.85

    DEGRADED --> EXISTING_FOLLOW : Operator Manual Confirm + UWB Health GOOD + Jetson Lost > 5s
    DEGRADED --> SAFE_STOP : Unrecoverable Risk (>0.95) OR Comm Lost > 800ms
    DEGRADED --> KAIST_AUTONOMOUS : Heartbeat Recovered & Pose Valid

    EXISTING_FOLLOW --> MANUAL : Manual Override Input Detected
    EXISTING_FOLLOW --> SAFE_STOP : E-Stop / Bumper / UWB Loss

    MANUAL --> SAFE_STOP : Manual Disengaged & Vehicle Stopped
    FAULT --> SAFE_STOP : Hard Reset / System Clear
```

### 4.2 State Transition Matrix

| Source State | Target State | Trigger / Conditions | Recovery / Action |
|---|---|---|---|
| ANY | SAFE_STOP | Physical E-Stop, Bumper Collision, Critical Hardware Fault | Immediate Motor Power Cutoff & Mechanical Brake Enable |
| ANY | MANUAL | Joystick / Remote Controller manual input detected | Overrides all autonomous controls immediately |
| SAFE_STOP | KAIST_AUTONOMOUS | System Ready + Jetson Heartbeat (<50ms) + Pose Valid + Operator Start Command | Enable Waypoint Tracking Adapter |
| KAIST_AUTONOMOUS | DEGRADED | `pose_age > 400ms` OR `vlm_confidence < 0.25` OR `cmd_type == UNKNOWN` 3회 연속 OR Comm Timeout >300ms | Speed capped to 30%, warning alert |
| KAIST_AUTONOMOUS | RECOVERY | `CMD_RECOVER` received due to stuck or obstacle dead-end | Execute local backing-up / turning recovery sequence |
| DEGRADED | EXISTING_FOLLOW | Jetson Offline >5.0s AND Operator Confirmation AND UWB Health GOOD | Switch input from Jetson Adapter to Legacy UWB Follow Logic |
| DEGRADED | SAFE_STOP | Comm Lost >800ms OR Unrecoverable Hazard Risk >0.95 | Controlled Deceleration to STOP |

### 4.3 Tiered Watchdog & Safety Hierarchy

- **Tier 1 - Main MCU Local Hardware:** E-Stop, Bumper (0ms Latency), independent motor cut.
- **Tier 2 - Gateway-Main Watchdog:** 200ms Timeout → Controlled Safe Stop.
- **Tier 3 - Jetson-Gateway Watchdog:** 500ms Timeout → DEGRADED 전환.

---

## 5. 시스템 FMEA

| 고장 모드 (Failure Mode) | 원인 (Cause) | 시스템 영향 (Impact) | 자동 대응 및 안전 메커니즘 (Mitigation) |
|---|---|---|---|
| Jetson 통신 단절 | Cable disconnect, System Crash | State/Command 메시지 미수신 | Gateway/Main Watchdog(300ms) 발동 → DEGRADED → 800ms 경과 시 SAFE_STOP |
| VLM 환각 (Hallucination) | 역광, 먼지, 신규 장애물 오인 | 잘못된 `scene_type` 또는 `hazards` 출력 | Main MCU에서 confidence 결합 검증 + Distance/Margin 하드웨어 센서 검증 → `speed_scale` 자동 감속 |
| UWB NLOS / 음영 | 과수 나무 줄기, 차폐 구조물 | `position_variance` 급증 | `overall_confidence` 하락 → Adapter Speed Scaling → DEGRADED |
| Gateway Clock Drift | MCU 타이머 오차 | Timestamp 정렬 오차 및 Pose Age 왜곡 | Gateway PTP Master + Fallback Custom Sync Packet으로 오차 1ms 이내 유지 |
| Main MCU Overload | 연산 부하 증가 | 제어 주기 jitter | Covariance를 Diagonal Array(`float32[3]`)로 축소 처리하여 연산 부하 최소화 |

---

## 6. 모듈별 핵심 책임 및 소유권 (R&R & Ownership)

| 주체 / 모듈 | 핵심 책임 및 소유권 범위 |
|---|---|
| **Jetson (KAIST)** | **"어디에 있고, 어디로 갈지 결정 & Logging"** - UWB·Vision/VIO·IMU·Odom 융합 위치 추정, VLM Scene Context/Hazards 도출, 동기화 데이터의 rosbag2 기록 |
| **Gateway (TheRobotics)** | **"센서/차량 I/O & Sensor CFG Source of Truth & Time Master"** - UWB·IMU 수집, Timestamp 관리, PTP Primary/Custom Packet Fallback Time Sync Master, Sensor CFG/Preset 및 Extrinsics Calibration의 Source of Truth |
| **Main MCU (TheRobotics)** | **"상위 목표 실행 & Safety State Machine Owner"** - Safety State Machine 최종 권한, Waypoint Tracking Adapter, 상대좌표 및 Non-linear Speed Scaling, 실시간 최우선 Safety 집행 |

---

## 7. 필수 사양 - 좌표계 및 프레임 규약

### 7.1 프레임 정의

ROS Mobile Robot Convention을 따른다.

- **`map` Frame:** 전역 기준 좌표계
- **`odom` Frame:** 연속적인 로컬 이동 좌표계
- **`base_link` Frame:** 차량 본체 중심 기준 좌표계

### 7.2 Sensor Extrinsics Calibration

- **Target Yaw Policy:** `target_yaw`는 radian 단위의 `map` 프레임 기준 heading이며 `yaw_variance`와 함께 전달한다.
- **Extrinsics Calibration:** UWB 안테나, IMU, Camera의 `base_link` 기준 3차원 변량 `[x, y, z, roll, pitch, yaw]`은 Gateway가 중앙 관리하고, Adapter 변환 연산 시 변환 행렬로 참조한다.

---

## 8. 향후 상세설계 검증 안건

1. **Existing Driving Logic 코드 경계 분석**  
   Main MCU 내 기존 UWB 추종 판단부와 Motion Control 계층 간 인터페이스 분리점 확인

2. **Waypoint Adapter 구조 및 연산 부하 검증**  
   World → Robot 좌표변환 및 VLM Context/Uncertainty 기반 Speed Scaling 연산 시 Main MCU 연산 부하 측정

3. **Encoder/Odom 생성 위치 및 주기**  
   Main MCU 측 획득 시점 Timestamp 보존 및 Gateway 전송 주기 확정

4. **Gateway ↔ Main 통신 규격 및 Bus Load Budget**  
   CAN-FD 기반 물리 계층, 대역폭 Budget 및 프로토콜 정의

5. **Jetson ↔ Gateway 물리 인터페이스**  
   CAN-FD / Ethernet 등 물리 인터페이스 및 ROS 2 Driver/Node 패킷 명세

6. **Tiered Update Rate, Freshness & Timeout Policy**  
   `pose_age < 300ms` Warning, `< 400ms` Degrade, `< 800ms` Safe Stop 등 단계별 Timeout 및 Watchdog 산정

7. **Time Synchronization**  
   Gateway PTP Primary Clock 기반 시간 동기화 및 Fallback Custom Sync Packet 정렬 방식 확정

8. **Mode & Safety State Machine Implementation**  
   KAIST Auto / Recovery / Existing Follow / Manual / Safe Stop / Fault 간 Transition Condition 구현

9. **Sensor Calibration & Frame Extrinsics**  
   UWB·IMU·Camera의 `base_link` 기준 Extrinsic Parameter 및 Version/CRC 관리 체계 정의

10. **Configuration Ownership & Versioning**  
    Gateway 중심의 Sensor CFG/Preset Source of Truth, 설정 적용·검증 원격 프로토콜 정의

11. **Logging / Diagnostics / Replay Simulation**  
    UWB·IMU·Odom·Pose·Waypoint·VLM Raw Text를 공통 시간축으로 기록하는 rosbag2 Replay 기반 Jetson Simulation Mode 구축

---

## 9. 기준안 결론

본 문서는 **KAIST Jetson 기반 고수준 자율주행 계층과 더로보틱스 차량 플랫폼 간 시스템 아키텍처 및 책임 경계를 정의하는 Architecture Baseline v1.3**으로 사용한다.

향후 Main MCU 코드 분석을 통해 기존 Driving/Motion Control의 재사용 범위를 확정하고, Gateway I/O 및 Jetson-Gateway-Main 간 메시지, 주기, Timeout, 시간 동기화 규격을 상세 설계한다.
