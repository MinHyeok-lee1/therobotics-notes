---
type: project
status: 보류
project: "[[UWB제품기준선_허브]]"
team:
  - HW
  - SW
created: 2026-10-26
updated: 2026-11-03
tags: []
---

# UWB제품기준선_허브

## 1. 개요 및 목표
- 개요: 현행 추종 제품의 UWB 펌웨어(STM32G474 + DW3000/DW3120)와 메인보드(botbox-stm32, F767) 기준선. 2026-10-12부터 BASELINE FROZEN, 필수 후속 WP 없음, 사업 요구나 현장 이슈일 때만 재개.

## 2. 범위 (Scope)
- 출하 기준: 태그 1 + 앵커 3 DS-TWR, CH9 5 Hz, 공식 출하 태그 v1.0.2-shipping-build-stabilization (firmware_product_ch9.bin).
- 측정 근거(제품 보증값 아님): DS-TWR 앵커당 약 178~180 Hz, 표준편차 7~8 mm. CH9 안정화(7월): 펌웨어 결함 2건 수정, 4보드 699/699, 저전력 225/225. SN 000D 포함 4보드 정상 확인, 하드웨어 불량 아님(2026-10-27 확정).
- 상태표: Physical Multi-Node CAN 보류 / DriveScale 미승인 / Encoder D1 결정 대기 / 정확도 Stage-A 보류 / PDoA 동결 / L4 실모터 차단 / 신규 출하 미승인.

## 3. 일정 및 마일스톤
```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "UWB제품기준선" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- 저장소: 01 EVB·02 Product·uwb-visualization은 개인 계정(MinHyeok-lee1), 03 Customer·botbox-stm32는 회사 조직, UWB_STM32 루트·uwb-host-core는 원격 없음 → (본부 결정 필요: 회사 조직 이관·백업).

## 5. 주요 리스크 및 대응 방안
- 주장 금지: 물리 방위각(AoA), PDoA 직접 조향, L4 자율주행·맵 이동을 현재 기능으로 서술하지 않는다.

## 6. 관련 회의록
```dataview
TABLE WITHOUT ID
  file.link AS "회의록",
  created AS "일자",
  team AS "참여팀"
FROM "07_기록/회의록"
WHERE type = "meeting" AND (contains(string(project), this.file.name) OR contains(file.outlinks, this.file.link))
SORT created DESC
```

## 7. 할 일 (Tasks)
```tasks
not done
(path includes {{query.file.folder}}) OR (description includes {{query.file.filenameWithoutExtension}})
sort by due
```

## 8. 관련 문서 링크
```dataview
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/UWB제품기준선/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- 재개 진입점: [[UWB_SYSTEM_MASTER_GUIDE]] (사람), [[AI_ENGINEERING_HANDOVER]] (AI).

## 현재 상황 (2026-11-03)

- 연결 마일스톤: [[UWB제품기준선 동결 유지]] (의도적 동결·필수 WP 없음).
- 2026-11-03: 로컬 UWB_STM32(커밋 4a7cacd) 마스터 가이드 및 AI 핸드오버 최종본 볼트 등록 완료.

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-11-03 정리)

- [[AI_ENGINEERING_HANDOVER]]
- [[CH9 최종 통합 조사 보고서 (2026-07-15)]]
- [[CH9_통신실패_조사보고서]]
- [[Harness_Engineering_Automation_Report]]
- [[UWB_PROJECT_SESSION_HANDOFF_v1.0.0]]
- [[UWB_STM32 문서 사용 및 작업 재개 가이드]]
- [[UWB_STM32_프로젝트_총정리_및_인수인계_보고서]]
- [[UWB_SYSTEM_MASTER_GUIDE]]
- [[코드_UWB_고도화_로드맵]]
- [[코드_UWB_프로젝트_종합정리_및_다음계획]]
