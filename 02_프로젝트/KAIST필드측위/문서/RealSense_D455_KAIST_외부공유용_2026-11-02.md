---
type: doc
title: "RealSense_D455_KAIST_외부공유용_2026-11-02"
doc_kind: 보고서
version: ""
doc_date: 2026-11-03
status: 현행
project: "[[KAIST필드측위_허브]]"
original_path: "02_프로젝트/KAIST필드측위/문서/원본/RealSense_D455_KAIST_외부공유용_2026-11-02.pdf"
sha256: "d5d4083f1864"
size_mb: 0.08
tags: [문서]
conversion: 완전
conversion_tool: "markitdown"
converted_chars: 7313
masked_count: 0
---
# RealSense_D455_KAIST_외부공유용_2026-11-02

> [!info] 원본 파일
> - 현행: [[02_프로젝트/KAIST필드측위/문서/원본/RealSense_D455_KAIST_외부공유용_2026-11-02.pdf]]

## 본문

RealSense D455 / Jetson ROS 2 데이터 수집 환경 구축 및 검
증 현황
• 작성일: 2026-11-02
• 상태: 수집 파이프라인 구현 및 단기 기능 검증 완료 / RGB 프레임 주기 이상 원인 미확정 / 연구용 안정성 최종 승인 전
• 대상: KAIST MIC 협업 기술 현황 공유
• 문서 성격: 실제 실행 로그(R1~R13)에 근거한 기술 검증 현황. 확인 사실과 미확정 사항을 구분함.
1. 핵심 요약
Jetson AGX Orin에서 Intel RealSense D455를 위한 ROS 2 Humble 및 RealSense ROS Wrapper를 구축했다.
RGB·Depth·CameraInfo·Metadata 토픽 발행과 rosbag2(SQLite3 기반 DB3) 저장이 동작함을 확인했다. rosbag2 구독 QoS를
VOLATILE로 명시한 R3에서는 RGB Image/Metadata 728쌍, Depth Image/Metadata 729쌍의 헤더 타임스탬프 일치가 확인됐다. 다
만 모든 시험과 녹화 조건에서 메시지 정합성 및 장시간 안정성이 보장된 것은 아니다.
핵심 미해결 현상: RGB 연속 프레임 간격이 정상 약 33.37 ms에서 간헐적으로 66.7~500.7 ms로 늘어난다. 프레임 번호가 연속인 상태에
서도 이러한 시간이 관측되며, ROS 2를 제외한 librealsense SDK 직접 취득에서도 재현된다. 따라서 ROS Wrapper 또는 rosbag2만의
문제로 귀속할 수 없다. Device 관련 타임스탬프의 차이 역시 증가하지만 카메라 내부·USB/UVC·드라이버·SDK 중 실제 근본 원인은 확정
되지 않았다.
USB 런타임 전원 관리 auto → on 이후 개선된 R10·R11이 관찰됐으나, auto로 복원한 R12·R13에서도 비슷하게 안정적이었다. 전원
관리 설정을 원인 또는 해결책으로 확정할 수 없다.
후속 방향: 현재까지의 검증 결과와 미확정 사항을 공유하고, 내륙 환경에서 1차 RGB-D 영상 수집 및 안정성 검증을 병행한다. 이후
UWB·IMU 등 센서 데이터 통합과 카메라 실행·녹화 자동화는 단계적으로 검토·구현한다. 자동화 기능 구현과 영상 품질 검증은 별도로 판
단한다.
2. 시험 환경
구분 확인된 사양·설정
수집 장비 NVIDIA Jetson AGX Orin
OS Ubuntu 22.04 / JetPack 6.2.3, L4T 36.5.2
커널 5.15.199-tegra (aarch64)
카메라 Intel RealSense D455, Firmware 5.17.3.10
카메라 연결 tegra-xusb → Realtek 4-Port USB 3.0 Hub (0bda:0420) → D455 (8086:0b5c, 2-3.2), 장치 링크 5000M
librealsense 2.58.1, /usr/local 설치
ROS 2 Humble
RealSense Wrapper realsense-ros 4.58.1
ROS 작업 공간 ~/ros2_ws
RGB RGB8, 1280×720, 30 fps 설정
Depth Z16, 640×480, 30 fps 설정 (RGB-D 시험)
기록 방식 rosbag2 SQLite3 (.db3), RGB/Depth/Image/Metadata/CameraInfo
ROS 녹화 QoS 이미지와 메타데이터 구독에 RELIABLE / VOLATILE override 적용(R3 이후)
THE ROBOTICS | 1

참고: power/control=auto일 때 비사용 중인 장치의 runtime_status=suspended가 관찰됐다. 이것만으로 스트리밍 중 절전
이 발생했다고 판단할 수 없다. uvcvideo의 Unknown video format 초기화 경고가 관찰됐지만 프레임 간격 이상과의 인과관계
는 미확인이다.
3. 검증 이력과 관측 결과
3.1 rosbag2 저장 및 ROS 경로: R1~R5
시
구성 주요 관측
험
R1 RGB-D 동시 스트리밍·녹 RGB 474 / Depth 475 Image. RGB 약 66.744 ms 간격 1회, RGB 프레임 번호 연속.
화
R2 RGB-D 동시 스트리밍·녹 RGB Image 444, Metadata 443; 녹화 시작에 이전 시점 RGB Image 1개 혼입(헤더 약 83분 이전). Depth
화 Metadata 445, Image 444; 프레임 번호 183370 대응 Image 없음. RGB 약 66.745 ms 간격 1회.
R3 RGB-D 동시 스트리밍·녹 약 24.319초, RGB Image/Metadata 각 728, Depth 각 729; 각 프레임의 Image·Metadata Header 정확
화, VOLATILE 구독 QoS 히 일치. RGB 66.737 ms 간격 1회, Depth Header >50 ms 없음.
R4 RGB 단독 스트리밍·녹화, 약 24.305초, RGB Image/Metadata 각 729, Header 일치, Frame Number 불연속 0, Header 최대
VOLATILE 구독 QoS 33.382 ms.
R5 RGB-D 구동, RGB만 녹화, 약 24.301초, RGB Image 715 / Metadata 714. RGB Header >50 ms 11회, 최대 133.520 ms. Image-
VOLATILE 구독 QoS only 1개는 녹화 종료 경계에 위치함(원인 미확정). Metadata 프레임 번호 불연속 0.
• 정합성 주의: 메시지 개수가 일치하는 것과 프레임별 Header가 일치하는 것은 별개다. R3·R4는 프레임별 정합성 확인; R5는 종료 시
점 Image-only 1건을 확인했다.
• QoS 해석 주의: R2의 오래된 Image 혼입은 이미지 발행 QoS TRANSIENT_LOCAL과 관련될 가능성이 있으나, 단 한 번의 R3 개선만
으로 직접 원인을 확정하지 않는다.
• 관측 기준 주의: rosbag2 record timestamp의 지터와 Image.header.stamp/RealSense Metadata 간격은 동일하지 않다.
3.2 메타데이터 경량 측정 및 SDK 직접 취득: R6~R9
시 프레임 번호 불연
구성 프레임/간격 >50 ms 간격 최대 간격
험 속
R6 RGB-D 구동, RGB Metadata만 구독, 영상 저장 없음 1,686 / 78 (4.629%) 233.625 0
1,685 ms
R7 RGB 단독, AE ON, RGB Metadata만 구독 1,634 / 67 (4.103%) 367.069 0
1,633 ms
R8 RGB 단독, AE OFF, 노출 설정값 166, Metadata만 구독 1,601 / 102 333.855 0
1,600 (6.375%) ms
R9 RGB 단독, ROS 미사용, librealsense SDK 직접 취득, 영상 저장 1,529 / 58 (3.796%) 500.680 0
없음 1,528 ms
• R9 SDK 프로그램 ~/Documents/realsense_direct_test.cpp는 rs2::pipeline, wait_for_frames(),
get_timestamp()를 사용하며 1280×720 RGB8 30 fps를 활성화하고 SDK Metadata를 CSV로 기록한다.
• R9 이상 구간에서 SDK frame_timestamp_ms와 device_frame_timestamp_raw 차이가 함께 증가했다. 예: Frame
1026→1027, 500.680 ms 및 장치 관련 원시 타임스탬프 차이 500641. 원시값의 단위·의미는 SDK 필드 정의에 따라 해석해야 하
며, 이것만으로 물리적 센서 노출 누락을 단정하지 않는다.
• AE OFF에서도 현상 재현: Auto Exposure는 필수 원인이 아니다. 다만 AE가 발생률에 영향을 미치는지는 분리 검증이 충분하지 않다.
THE ROBOTICS | 2

3.3 USB 전원 관리 비교: R10~R13
시험 USB power/control 수집 프레임 >50 ms 간격 비율 최대 간격 프레임 번호 불연속
R9(참조) 시험 당시 미기록 1,529 58 3.796% 500.680 ms 0
R10 on 1,781 1 0.056% 233.675 ms 0
R11 on 1,768 4 약 0.226% 별도 미분석 미분석
R12 auto 1,762 3 약 0.170% 134.107 ms 0
R13 auto 유지 1,754 3 약 0.171% 별도 미분석 미분석
• R10의 유일한 >50 ms 간격은 시작 직후 Frame 5→6(233.675 ms)이었다.
• R12의 3회 간격은 Frame 5→6(134.107 ms, 시작 약 0.686초), 1222→1223(67.838 ms, 약 41.983초), 1474→1475(66.747
ms, 약 50.453초)였다. 정상 시작 구간 이외에도 발생할 수 있다.
• 결론: R10 이후 발생 빈도가 크게 낮아진 것은 확인됐으나, auto 복원 후에도 낮은 수준이 유지됐으므로 power/control=on을 확
정 해결책으로 채택할 수 없다. R9의 조건 차이/장치 상태/환경 변화는 미확정이다.
4. 결론: 확인 사실과 미확정 사항
확인된 사실
1. Jetson의 ROS 2 RGB-D 토픽 발행 및 rosbag2 DB3 저장 경로는 구현·단기 동작 검증됐다.
2. 일부 시험에서 프레임별 Image와 Metadata의 Header 일치가 확인됐으나 모든 조건에서 완전한 정합성을 보장하지는 않는다.
3. RGB 연속 프레임의 타임스탬프 간격이 여러 배 늘어나는 현상이 반복적으로 관측된다.
4. 이 현상은 **RGB 단독, 영상 저장 없음, Auto Exposure OFF, ROS Wrapper 미사용(SDK 직접)**에서도 발생한다. 즉 이 네 요소는 개
별적으로 필수 조건이 아니다.
5. frame_number의 연속성은 정상 시간 간격을 의미하지 않는다. 프레임 번호가 연속이면서 장치 관련 타임스탬프 간격이 증가했다.
6. USB auto 상태에서도 후속 시험의 간격 증가 비율이 낮았다. USB 자동 절전 정책 단독 원인은 입증되지 않았다.
미확정·제한 사항
• 카메라 내부 이미지 생성, USB/UVC 전송, 커널 드라이버, librealsense 처리 중 정확한 발생 위치 및 근본 원인.
• 현상의 환경 의존성: 카메라 구동 시간, 재초기화, 조명, USB 허브·케이블, 호스트 부하 등의 상대적 영향.
• 시험 조건 전체에 걸친 장시간 안정성 및 실제 농경지 진동·조명·전원 환경에서의 재현성.
• RGB-D 장시간 녹화에서 누락 없는 Image·Metadata 정합성, 기록 중 저장 공간 부족/예기치 않은 종료 대응.
• R11·R13의 프레임 번호 연속성과 최대 간격은 제공된 요약 로그만으로 확정하지 않음.
현재 검증 상태:수집 구조 단기 동작 확인 / RGB 프레임 주기 안정성 추가 검증 필요 / 근본 원인 미확정.
5. KAIST MIC 공유 범위와 협업 진행 방향
현재 공유 사항
• Jetson AGX Orin에서 RealSense ROS 2 Wrapper를 통해 RGB·Depth 토픽을 발행하고 DB3로 저장하는 구조를 구현했으며, 단기
동작을 확인함.
• 일부 시험에서 Image/Metadata의 타임스탬프 정합성을 확인했으나, RGB 프레임 간격 증가 현상의 근본 원인은 미확정임.
• 동일 유형의 현상이 ROS를 사용하지 않은 SDK 직접 취득에서도 재현되어 ROS 2 또는 rosbag2만의 문제로 단정할 수 없음.
• 시험 조건과 실행 시점에 따라 발생 빈도가 달랐으며, 일부 후속 시험에서는 낮은 비율로 관찰됨. 이를 근본 원인 해결로 해석하지 않음.
현장 수집 및 협업 계획
• 2026년 11월 첫째 주 또는 둘째 주 중 내륙 테스트 환경에서 RGB·Depth 영상의 1차 수집을 추진함. 실제 장소 및 촬영 조건은 협의·확
정 예정임.
• 초기 촬영은 영상 데이터 확보와 현장 수집 환경 확인을 목적으로 하며, 이를 연구용 데이터 품질의 최종 승인으로 간주하지 않음.
THE ROBOTICS | 3

• 반복 검증에 활용 가능한 테스트 필드와 향후 통신 인프라(Wi-Fi 등)의 활용 가능성을 함께 검토함. 통신 인프라는 최초 촬영의 필수 전
제 조건이 아님.
• 초기 수집에서 요구되는 작물 환경 수준 및 데이터 제공 형식(DB3 원본 또는 RGB MP4·CSV, Depth 16bit PNG·CSV)은 KAIST 측 의
견을 확인한 후 결정할 예정임.
• 유사한 RGB 타임스탬프 이상에 대한 경험, 의심 원인 또는 권장 점검 방법이 있다면 기술적 의견을 요청함.
6. 향후 추진 단계 (계획)
| 구분          | 주요 작업                             | 상태 및 전제     |
| ----------- | --------------------------------- | ----------- |
| 1. 수집 구조 구축 | ROS 2 RGB-D 토픽 발행 및 rosbag2 기록    | 단기 기능 검증 완료 |
| 2. 기술 현황 공유 | R1~R13 결과 공유, 데이터 전달 형식과 기술 의견 협의 | KAIST 협의 사항 |
3. 현장 1차 수집 내륙 테스트 환경에서 RGB·Depth 영상 확보 11월 첫째~둘째 주 추진, 장소 미확정
4. 안정성 검증 프레임 주기, Image/Metadata 정합성, 연속 기록 및 현장 재현성 확인 추가 검증 필요
5. 센서 통합 UWB·IMU 등 기체 센서 데이터를 Jetson ROS 2 수집 구조에 단계적으로 연계 향후 구현 계획
| 6. 운영 자동화   | 부팅 또는 지정 조건에 따른 카메라 실행·녹화, 안전 종료 및 상태 점검 | 단계적 검토·구현     |
| ----------- | ---------------------------------------- | ------------- |
| 7. 통합 기본 검증 | 카메라·기체 센서 통합 수집의 기본 동작과 안정성 확인           | 기체 전달 전 검증 기준 |
8. 기체 기반 협업 검증 후 KAIST 측에 기체를 전달하여 실기체 연구 및 검증 추진 전달 시점·운영 방식 추후 협의
진행 원칙: 현장 수집, 안정성 검증, 센서 통합 및 운영 자동화는 여건에 따라 일부 병행할 수 있다. 자동화 기능의 전체 완성을 기체 전
달의 필수 조건으로 설정하지 않으며, 통합 수집 구조의 기본 검증과 구체적인 인계 조건을 별도로 협의한다.
7. 검증 근거 자료
본 문서는 Jetson AGX Orin에서 확보한 ROS 2 녹화 결과, RealSense SDK 직접 취득 결과, 프레임별 메타데이터 및 시험 로그(R1~R13)
를 기반으로 작성하였다. 상세 CSV 및 로그는 개발 환경에 보관 중이며, 기술 검토에 필요한 자료는 협의 후 별도로 공유할 수 있다.
본 문서는 확보된 시험 기록과 관측 결과를 기반으로 작성되었으며, 미수행 시험이나 미확정 원인을 확정 사실로 기재하지 않았다.
THE ROBOTICS | 4
