---
type: project
status: 진행
project: "[[KAIST필드측위_허브]]"
team:
  - 기계
  - HW
  - SW
created: 2026-10-26
tags: []
---

# KAIST필드측위_허브

## 1. 개요 및 목표
- 개요: 농가 필드에 설치한 UWB 앵커 + 로봇 태그로 필드 좌표계상 위치를 추정하고 ROS 주행과 연계해 자율주행까지 확장. KAIST(최경환 교수 연구실) 공동 R&D와 데이터 수집 기체 제공이 매개.

## 2. 범위 (Scope)
- 현황: Phase 0 완료 — 합성 거리 기반 오프라인 측위 PoC(자동 검증 53/53, uwb-visualization/tools/offline_positioning, 미커밋). 실측 정확도·실시간 연계는 미확립. 수집 구성 A/B/C 비교 완료, 조건부 1순위 A(고정 앵커 DS 결과 집약). 
- 원칙: 제품 기준선은 동결 유지, 연구 경로를 제품 입력으로 승격하는 결정은 별도. VLM은 이번 범위에서 제외(IP 제약 협의 이력).

## 3. 일정 및 마일스톤
- KAIST 과제 일정: 올해 데이터 수집, 내년 6~7월 테스트 목표(9/16 경영회의).
- 다음: Q1 앵커 전원·통신 인프라(내부), Q2 공간·운동 조건, Q3 KAIST가 원시 관측과 실시간 위치 중 무엇을 먼저 쓰는지(KAIST) → 거리 수집 위치 결정 → Phase 2 현장 수집.

```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "KAIST필드측위" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- 데이터 수집 기체: 기계팀 카메라 위치·짐벌·Jetson 보드함 브라켓, HW팀 데이터 수집 보드 설계·3D 프린팅 지원, SW팀 수집 보드 선구현. 현황(2026-10-27): Jetson 수령, 카메라·Jetson 장착 완료, 짐벌 시험 결과 피드백 교환 중. 다음 최장 작업은 필드 테스트 준비(테스트 환경·자동화). 기체 전달 방식 확인 필요.

## 5. 주요 리스크 및 대응 방안
- 실측 정확도·실시간 연계는 미확립. 제품 기준선은 동결 유지, 연구 경로를 제품 입력으로 승격하는 결정은 별도. VLM은 이번 범위에서 제외(IP 제약 협의 이력).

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
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/KAIST필드측위/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- 관련: [[DP2026-0472]] 특허와 병행. 관련 문서: UWB 필드 측위 및 KAIST 협업 액션플랜, UGV_시스템_아키텍처_및_제어_인터페이스_설계서_v1.3, 애로기술(최경환)_농업용UGV_연구제안서_v4

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-10-30 정리)

- [[KAIST 카메라 고정 구조물 사진]]
- [[UGV_Architecture_Baseline_v1.3_compatible]]
- [[UGV_시스템_아키텍처_및_제어_인터페이스_설계서_v1.3]]
- [[UWB 필드 측위 및 KAIST 협업 액션플랜]]
- [[애로기술(최경환)_농업용UGV_연구제안서_v4]]
