---
type: milestone
title: "KAIST 데이터 수집 기체 전달"
project: "KAIST필드측위"
status: In Progress
priority: "High"
start_date: 2026-09-01
end_date: 2026-11-30
progress: 60
notion_page_id: "4056575314bb81d58c44c415faec72b4"
created: 2026-10-26
tags: [milestone, 일정확인]
---

## 일정 개요

> [!info] 차트 날짜는 노트를 만들 때 한 번 채워집니다. 일정이 바뀌면 위 속성(start_date, end_date)과 아래 차트를 함께 고쳐주세요. Notion 타임라인은 속성 기준으로 움직입니다.

```mermaid
gantt
    title KAIST 데이터 수집 기체 전달
    dateFormat YYYY-MM-DD
    axisFormat %m/%d
    section 진행 단계
    진행            :a1, 2026-09-01, 2026-11-30
    마무리          :milestone, m1, 2026-11-30, 0d
```

## 목표와 완료 기준

- 목표: 카메라 짐벌·Jetson 보드함 브라켓·데이터 수집 보드 (진행률은 2026-10-26 문서 기준 추정)
- 완료 기준(Definition of Done): KAIST에 기체 전달 완료

## 세부 체크리스트

- [x] Jetson 수령
- [x] 카메라·Jetson 기체 장착
- [ ] 짐벌 시험 피드백 반영
- [ ] 기체 전달 방식·일정 확정 (KAIST로 전달 / 공동 시험)

## 산출물 / 관련 문서

- 

## 감사(Audit) 로그

| 일자 | 검토자 | 결과 | 메모 |
| --- | --- | --- | --- |
|  |  |  |  |

## 동기화 메모 (2026-10-30)

- 장착(Jetson·카메라) 완료 이후 초점은 **RealSense ROS2 수집 경로**로 이동(김지윤 합의).
- 짐벌 피드백은 과거 이슈로 남기되, 현재 게이트는 ROS2 프레임/저장 안정성.
- 기체 '전달' 자체보다 공동 테스트(내륙 필드 → 실농지) 흐름이 우선. 전달 방식 확정은 테스트 결과·장소 논의 후.
