---
type: milestone
title: "KAIST 필드 테스트 준비 (테스트 환경·자동화)"
project: "KAIST필드측위"
status: In Progress
priority: "High"
start_date: 2026-11-02
end_date: 2027-05-31
progress: 25
notion_page_id: "4066575314bb81128044e546d9164381"
created: 2026-10-27
updated: 2026-11-03
tags: [milestone, 일정확인]
---

## 일정 개요

> [!warning] 2026-10-30 동기화: ROS2 → 테스트필드 → 검증 반복 → 자동화·데이터통합 프로세스의 **일정·완성도는 미정**. 아래 start/end는 임시값이며 확정 전 재설정 필요.

```mermaid
gantt
    title KAIST 필드 테스트 준비 (테스트 환경·자동화)
    dateFormat YYYY-MM-DD
    axisFormat %m/%d
    section 진행 단계
    진행            :a1, 2026-11-02, 2027-05-31
    마무리          :milestone, m1, 2027-05-31, 0d
```

## 현재 상황

- 2026-11-03: RealSense 검증현황·외부공유용 문서 등록, UWB_STM32(xtal-62, hil_logger) × Jetson AGX Orin 원격 연동 및 ROS 2 토픽 점검 진행.

## 목표와 완료 기준

- 목표: RealSense ROS2 수집 안정화 후 테스트 필드에서 검증·반복하고, 자동화 및 센서 데이터 통합까지 가는 기반을 만든다.
- 완료 기준(Definition of Done): (미정 — 프로세스 일정 확정 시 채움)
- 프로세스 순서(일정 미정):
  1. 카메라 ROS2 기반 테스트
  2. 결과 OK → 테스트 필드 확보
  3. 테스트 필드 테스트·검증·반복
  4. 자동화
  5. 병행: 데이터 통합(UWB 등)

## 세부 체크리스트

- [x] RealSense ROS2 Wrapper + rosbag2 구현
- [x] 테스트 환경에서 프레임 간격·저장 안정성 검증 및 KAIST 결과 공유 (2026-11-02 발송 완료)
- [ ] **게이트: 김지윤 회신 대기** (오면 프로세스 시작)
- [ ] KAIST — 초기 수집에 필요한 작물 환경 수준 회신
- [ ] 테스트 필드 확보(초기 내륙 기존 필드 우선안 / 제주·실농지 확대는 이후)
- [ ] 테스트 필드에서 테스트·검증·반복
- [ ] 센서 데이터 통합(UWB 등) 단계 적용
- [ ] 데이터 수집 자동화
- [ ] 일정·완성도 기준 확정 후 본 마일스톤 날짜 갱신

## 산출물 / 관련

- [[KAIST필드측위_허브]]
- 김지윤 회신 반영 메일(2026-10-29 발송) 요지: ROS2 경로, 일정은 테스트 후 구체화
- [[RealSense_D455_KAIST_외부공유용_2026-11-02]]
- [[RealSense_D455_ROS2_수집환경_검증현황_2026-11-02]]
- [[UWB_STM32_Orin_연동작업_2026-11-03]]

## 감사(Audit) 로그

| 일자 | 검토자 | 결과 | 메모 |
| --- | --- | --- | --- |
| 2026-11-03 | 이민혁·Gemini | status In Progress 전환, progress 5→25 | ROS 2 수집 검증 문서 등록·메일 발송(11/02) 및 UWB_STM32 × Orin 원격 연동(11/03) 반영 |