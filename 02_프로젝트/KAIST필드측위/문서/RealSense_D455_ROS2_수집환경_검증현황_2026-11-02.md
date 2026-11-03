---
type: doc
title: "RealSense_D455_ROS2_수집환경_검증현황_2026-11-02"
doc_kind: 보고서
version: ""
doc_date: 2026-11-03
status: 현행
project: "[[KAIST필드측위_허브]]"
original_path: "02_프로젝트/KAIST필드측위/문서/원본/RealSense_D455_ROS2_수집환경_검증현황_2026-11-02.md"
sha256: "41094f888d92"
size_mb: 0.01
tags: [문서]
conversion: 완전
conversion_tool: "text"
converted_chars: 7524
masked_count: 0
---
# RealSense_D455_ROS2_수집환경_검증현황_2026-11-02

> [!info] 원본 파일
> - 현행: [[02_프로젝트/KAIST필드측위/문서/원본/RealSense_D455_ROS2_수집환경_검증현황_2026-11-02.md]]

## 본문

# RealSense D455 / Jetson ROS 2 데이터 수집 환경 구축 및 검증 현황

- **작성일:** 2026-11-02
- **상태:** 수집 파이프라인 구현 및 단기 기능 검증 완료 / RGB 프레임 주기 이상 원인 미확정 / 연구용 안정성 최종 승인 전
- **대상:** 더로보틱스 개발본부 내부 검토 및 KAIST MIC 협업 현황 공유용
- **문서 성격:** 실제 실행 로그(R1~R13)에 근거한 현황 정리. 확정 사실과 추정·미검증 사항을 구분함.

## 1. 핵심 요약

Jetson AGX Orin에서 Intel RealSense D455를 위한 ROS 2 Humble 및 RealSense ROS Wrapper를 구축했다. RGB·Depth·CameraInfo·Metadata 토픽 발행과 rosbag2(SQLite3 기반 DB3) 저장이 동작함을 확인했다. rosbag2 구독 QoS를 `VOLATILE`로 명시한 R3에서는 RGB Image/Metadata 728쌍, Depth Image/Metadata 729쌍의 헤더 타임스탬프 일치가 확인됐다. 다만 모든 시험과 녹화 조건에서 메시지 정합성 및 장시간 안정성이 보장된 것은 아니다.

**핵심 미해결 현상:** RGB 연속 프레임 간격이 정상 약 33.37 ms에서 간헐적으로 66.7~500.7 ms로 늘어난다. 프레임 번호가 연속인 상태에서도 이러한 시간이 관측되며, ROS 2를 제외한 librealsense SDK 직접 취득에서도 재현된다. 따라서 ROS Wrapper 또는 rosbag2만의 문제로 귀속할 수 없다. Device 관련 타임스탬프의 차이 역시 증가하지만 카메라 내부·USB/UVC·드라이버·SDK 중 실제 근본 원인은 확정되지 않았다.

USB 런타임 전원 관리 `auto → on` 이후 개선된 R10·R11이 관찰됐으나, `auto`로 복원한 R12·R13에서도 비슷하게 안정적이었다. **전원 관리 설정을 원인 또는 해결책으로 확정할 수 없다.**

**진행 결정:** 현재 확보한 결과를 기준으로 분석을 잠정 종료하고 KAIST에 현황과 미해결 사항을 공유한다. 이후 Jetson 부팅·조건부 카메라 실행/rosbag2 녹화를 위한 systemd 기반 프로세스 운영 구조를 별도 개발한다. 자동화 성공을 영상 품질 검증 완료로 간주하지 않는다.

## 2. 시험 환경

| 구분 | 확인된 사양·설정 |
|---|---|
| 수집 장비 | NVIDIA Jetson AGX Orin |
| OS | Ubuntu 22.04 / JetPack 6.2.3, L4T 36.5.2 |
| 커널 | 5.15.199-tegra (`aarch64`) |
| 카메라 | Intel RealSense D455, Firmware 5.17.3.10 |
| 카메라 연결 | `tegra-xusb` → Realtek 4-Port USB 3.0 Hub (`0bda:0420`) → D455 (`8086:0b5c`, `2-3.2`), 장치 링크 5000M |
| librealsense | 2.58.1, `/usr/local` 설치 |
| ROS 2 | Humble |
| RealSense Wrapper | realsense-ros 4.58.1 |
| ROS 작업 공간 | `~/ros2_ws` |
| RGB | RGB8, 1280×720, 30 fps 설정 |
| Depth | Z16, 640×480, 30 fps 설정 (RGB-D 시험) |
| 기록 방식 | rosbag2 SQLite3 (`.db3`), RGB/Depth/Image/Metadata/CameraInfo |
| ROS 녹화 QoS | 이미지와 메타데이터 구독에 RELIABLE / VOLATILE override 적용(R3 이후) |

> **참고:** `power/control=auto`일 때 비사용 중인 장치의 `runtime_status=suspended`가 관찰됐다. 이것만으로 스트리밍 중 절전이 발생했다고 판단할 수 없다. `uvcvideo`의 `Unknown video format` 초기화 경고가 관찰됐지만 프레임 간격 이상과의 인과관계는 미확인이다.

## 3. 검증 이력과 관측 결과

### 3.1 rosbag2 저장 및 ROS 경로: R1~R5

| 시험 | 구성 | 주요 관측 |
|---|---|---|
| R1 | RGB-D 동시 스트리밍·녹화 | RGB 474 / Depth 475 Image. RGB 약 66.744 ms 간격 1회, RGB 프레임 번호 연속. |
| R2 | RGB-D 동시 스트리밍·녹화 | RGB Image 444, Metadata 443; 녹화 시작에 이전 시점 RGB Image 1개 혼입(헤더 약 83분 이전). Depth Metadata 445, Image 444; 프레임 번호 183370 대응 Image 없음. RGB 약 66.745 ms 간격 1회. |
| R3 | RGB-D 동시 스트리밍·녹화, VOLATILE 구독 QoS | 약 24.319초, RGB Image/Metadata 각 728, Depth 각 729; 각 프레임의 Image·Metadata Header 정확히 일치. RGB 66.737 ms 간격 1회, Depth Header >50 ms 없음. |
| R4 | RGB 단독 스트리밍·녹화, VOLATILE 구독 QoS | 약 24.305초, RGB Image/Metadata 각 729, Header 일치, Frame Number 불연속 0, Header 최대 33.382 ms. |
| R5 | RGB-D 구동, RGB만 녹화, VOLATILE 구독 QoS | 약 24.301초, RGB Image 715 / Metadata 714. RGB Header >50 ms 11회, 최대 133.520 ms. Image-only 1개는 녹화 종료 경계에 위치함(원인 미확정). Metadata 프레임 번호 불연속 0. |

- **정합성 주의:** 메시지 개수가 일치하는 것과 프레임별 Header가 일치하는 것은 별개다. R3·R4는 프레임별 정합성 확인; R5는 종료 시점 Image-only 1건을 확인했다.
- **QoS 해석 주의:** R2의 오래된 Image 혼입은 이미지 발행 QoS `TRANSIENT_LOCAL`과 관련될 가능성이 있으나, 단 한 번의 R3 개선만으로 직접 원인을 확정하지 않는다.
- **관측 기준 주의:** `rosbag2 record timestamp`의 지터와 `Image.header.stamp`/RealSense Metadata 간격은 동일하지 않다.

### 3.2 메타데이터 경량 측정 및 SDK 직접 취득: R6~R9

| 시험 | 구성 | 프레임/간격 | >50 ms 간격 | 최대 간격 | 프레임 번호 불연속 |
|---|---|---:|---:|---:|---:|
| R6 | RGB-D 구동, RGB Metadata만 구독, 영상 저장 없음 | 1,686 / 1,685 | 78 (4.629%) | 233.625 ms | 0 |
| R7 | RGB 단독, AE ON, RGB Metadata만 구독 | 1,634 / 1,633 | 67 (4.103%) | 367.069 ms | 0 |
| R8 | RGB 단독, AE OFF, 노출 설정값 166, Metadata만 구독 | 1,601 / 1,600 | 102 (6.375%) | 333.855 ms | 0 |
| R9 | RGB 단독, ROS 미사용, librealsense SDK 직접 취득, 영상 저장 없음 | 1,529 / 1,528 | 58 (3.796%) | **500.680 ms** | 0 |

- R9 SDK 프로그램 `~/Documents/realsense_direct_test.cpp`는 `rs2::pipeline`, `wait_for_frames()`, `get_timestamp()`를 사용하며 1280×720 RGB8 30 fps를 활성화하고 SDK Metadata를 CSV로 기록한다.
- R9 이상 구간에서 SDK `frame_timestamp_ms`와 `device_frame_timestamp_raw` 차이가 함께 증가했다. 예: Frame 1026→1027, 500.680 ms 및 장치 관련 원시 타임스탬프 차이 500641. 원시값의 단위·의미는 SDK 필드 정의에 따라 해석해야 하며, 이것만으로 물리적 센서 노출 누락을 단정하지 않는다.
- **AE OFF에서도 현상 재현:** Auto Exposure는 필수 원인이 아니다. 다만 AE가 발생률에 영향을 미치는지는 분리 검증이 충분하지 않다.

### 3.3 USB 전원 관리 비교: R10~R13

| 시험 | USB `power/control` | 수집 프레임 | >50 ms 간격 | 비율 | 최대 간격 | 프레임 번호 불연속 |
|---|---|---:|---:|---:|---:|---|
| R9(참조) | 시험 당시 미기록 | 1,529 | 58 | 3.796% | 500.680 ms | 0 |
| R10 | `on` | 1,781 | 1 | 0.056% | 233.675 ms | 0 |
| R11 | `on` | 1,768 | 4 | 약 0.226% | 별도 미분석 | 미분석 |
| R12 | `auto` | 1,762 | 3 | 약 0.170% | 134.107 ms | 0 |
| R13 | `auto` 유지 | 1,754 | 3 | 약 0.171% | 별도 미분석 | 미분석 |

- R10의 유일한 >50 ms 간격은 시작 직후 Frame 5→6(233.675 ms)이었다.
- R12의 3회 간격은 Frame 5→6(134.107 ms, 시작 약 0.686초), 1222→1223(67.838 ms, 약 41.983초), 1474→1475(66.747 ms, 약 50.453초)였다. 정상 시작 구간 이외에도 발생할 수 있다.
- **결론:** R10 이후 발생 빈도가 크게 낮아진 것은 확인됐으나, `auto` 복원 후에도 낮은 수준이 유지됐으므로 `power/control=on`을 확정 해결책으로 채택할 수 없다. R9의 조건 차이/장치 상태/환경 변화는 미확정이다.

## 4. 결론: 확인 사실과 미확정 사항

### 확인된 사실

1. Jetson의 ROS 2 RGB-D 토픽 발행 및 rosbag2 DB3 저장 경로는 구현·단기 동작 검증됐다.
2. 일부 시험에서 프레임별 Image와 Metadata의 Header 일치가 확인됐으나 모든 조건에서 완전한 정합성을 보장하지는 않는다.
3. RGB 연속 프레임의 타임스탬프 간격이 여러 배 늘어나는 현상이 반복적으로 관측된다.
4. 이 현상은 **RGB 단독, 영상 저장 없음, Auto Exposure OFF, ROS Wrapper 미사용(SDK 직접)**에서도 발생한다. 즉 이 네 요소는 개별적으로 필수 조건이 아니다.
5. `frame_number`의 연속성은 정상 시간 간격을 의미하지 않는다. 프레임 번호가 연속이면서 장치 관련 타임스탬프 간격이 증가했다.
6. USB `auto` 상태에서도 후속 시험의 간격 증가 비율이 낮았다. USB 자동 절전 정책 단독 원인은 입증되지 않았다.

### 미확정·제한 사항

- 카메라 내부 이미지 생성, USB/UVC 전송, 커널 드라이버, librealsense 처리 중 **정확한 발생 위치 및 근본 원인**.
- 현상의 환경 의존성: 카메라 구동 시간, 재초기화, 조명, USB 허브·케이블, 호스트 부하 등의 상대적 영향.
- 시험 조건 전체에 걸친 장시간 안정성 및 실제 농경지 진동·조명·전원 환경에서의 재현성.
- RGB-D 장시간 녹화에서 누락 없는 Image·Metadata 정합성, 기록 중 저장 공간 부족/예기치 않은 종료 대응.
- R11·R13의 프레임 번호 연속성과 최대 간격은 제공된 요약 로그만으로 확정하지 않음.

**현재 판정:** **구현 기능 PASS / 연구용 데이터 주기 안정성 미승인 / 근본 원인 미확정.**

## 5. KAIST MIC 공유 범위와 협업 진행 방향

**공유할 사실**

- Jetson AGX Orin에서 RealSense ROS 2 Wrapper를 통해 RGB·Depth를 토픽으로 발행하고 DB3로 녹화하는 구조를 구현함.
- Image/Metadata 정합성은 단기 시험에서 확인됐으며, RGB 타임스탬프 간격 증가라는 품질 이슈가 남아 있음.
- SDK 직접 취득에서도 동일 유형이 재현돼, ROS/rosbag2만의 문제로 단정할 수 없음.
- 반복 시험에서 일부 개선이 관찰됐지만 원인은 미확정이며 안정성 검증이 추가로 필요함.
- 실제 농경지 촬영 일정은 데이터 품질 검증과 별도로 협의·확정할 예정임. 향후 UWB·IMU·초음파 등을 Jetson ROS 2 수집 구조에 단계적으로 통합하는 구상은 유지함.

**피할 표현:** “프레임 드롭 해결”, “카메라 불량 확정”, “USB 전원 설정으로 근본 원인 해결”, “농경지 데이터 수집 준비 최종 완료”.

## 6. 향후 실행 순서 (결정)

1. **현황 확정:** 본 문서 R1~R13 결과로 검증 내용과 미해결 사항 정리. 추가 저수준 원인 분석은 별도 기술 과제로 관리.
2. **KAIST 회신:** 구현 현황, 품질 이슈, 현재 확인 범위, 추가 안정화 계획 전달. 해결 일정을 확정하지 않음.
3. **Jetson 자동 수집 프로세스 설계·구현:** 카메라 실행과 녹화 실행을 독립 제어하는 systemd 기반 서비스 구상. 카메라 연결·토픽 준비 확인, 녹화 시작·중지·안전한 종료, 로그/저장 공간 점검, 부팅 및 조건부 실행을 단계적으로 검증.
4. **최종 데이터 품질 게이트:** 자동화와 별개로 RGB-D 영상 주기, Image/Metadata 정합성, 일정 시간 연속 녹화, 파일 정상 종료, 실제 현장 재현성 확인.

## 7. 보존 자료 및 파일 위치

> 아래는 Jetson 내 실제 사용한 경로를 기록한 것이다. 문서 작성 시점에 외부 저장소로 복사됐다는 의미는 아니다.

- ROS 작업 공간: `~/ros2_ws`
- QoS Override: `~/Documents/rosbag_qos_volatile.yaml`
- RGB-D 녹화: `~/Documents/rosbag_rgbd_r1/`, `rosbag_rgbd_r2/`, `rosbag_rgbd_r3/`
- RGB 단독 녹화: `~/Documents/rosbag_rgb_only_r4/`
- RGB-D 구동/RGB 기록: `~/Documents/rosbag_rgb_from_rgbd_r5/`
- ROS Metadata 측정: `~/Documents/rgb_metadata_monitor_r6.log`, `r7.log`, `r8.log`
- SDK 직접 취득 소스·실행 파일: `~/Documents/realsense_direct_test.cpp`, `~/Documents/realsense_direct_test`
- SDK 직접 CSV/로그: `~/Documents/sdk_direct_rgb_r9.csv` ~ `sdk_direct_rgb_r13.csv` 및 해당 `.log`
- 기존 해시 파일: R1~R5 녹화 결과 일부 `~/Documents/*.sha256` (파일별 생성 여부는 별도 확인)

---

*본 문서는 제공된 터미널 로그와 검증 결과를 기반으로 작성되었으며, 미수행 시험이나 원인 확정 사실을 추가하지 않았다.*

