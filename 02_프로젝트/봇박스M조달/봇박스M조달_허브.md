---
type: project
status: 기획
project: "[[봇박스M조달_허브]]"
team:
  - 기계
  - HW
  - SW
  - 영업
created: 2026-10-26
tags: []
---

# 봇박스M조달_허브

## 1. 개요 및 목표
- 개요: BOTBOX-M — 조달청 혁신시제품(2026.03 지정) → 시범구매. 국방 수요 261-10(보병분대급 전투보조용 자율주행 물자수송로봇) 대응.
- 단계: 기획. 서류 진행 완료·진행 중이며, 제품 기획·PoC 후 사양 맞춤 작업.


## 현재 상황 (2026-10-30 동기화)

- **기획 단계**. 조달·제안 **서류만** 진행. 제품 기획·PoC는 아직 필요.
- 운영 방침: 서류 사양에 맞춰 **필요할 때** 개발 작업에 들어간다 (상시 제품 개발 중이 아님).

## 2. 범위 (Scope)
- 요구 대비: 충족 — 크기, 적재 100 kg 이상, GPS 음영 추종, 리모컨, 탈착식 배터리 / 미달 — 속도 6 km/h(현재 2.4, JR 4.5), 운용 6 h(현재 3.5 h) / 검증 필요 — 경사 25°(현재 15°), 계단 20 cm·장애물 25 cm / 미구현 — 2½톤 카고 램프 하화 / 준비 필요 — 시험성적서·인증서.

## 3. 일정 및 마일스톤
```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "봇박스M조달" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- 영업 흐름(9/16): 조달청 혁신제품 시범사용 계획서(농업·국방 2건, 10월 신청 → 1월 말 집행), 국방 결재 라인 파악(이사).

## 5. 주요 리스크 및 대응 방안
- 리스크: 기존 제안서 내 M 적재중량 300/120/100 kg 혼재. 미래 확장(RGB-D·VLM)은 '미래 대응'으로만 표기.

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
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/봇박스M조달/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- 관련 문서: 261-10. 보병분대급 전투보조용 자율주행 물자수송로봇.hwp, [별첨1] 수요자제안형 혁신시제품제안서_최종_더로보틱스(주)_260831.hwpx, 개발본부_추가작성내용_봇박스-M_보강안.docx

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-10-30 정리)

- [[[별첨]양식 등]]
- [[[별첨1] 수요자제안형 혁신시제품제안서_최종_더로보틱스(주)_260831]]
- [[[별첨2-1]제품규격서(일반제품)-N_260818]]
- [[2026년도_혁신시제품_지정공고_수요자제안형(기관)_(4차) (1)]]
- [[261-10. 보병분대급 전투보조용 자율주행 물자수송로봇]]
- [[BotboxM-Diagram(가로)]]
- [[BotboxM-Diagram(세로)]]
- [[BotboxM-SystemArchitecture(가로)]]
- [[BotboxM-SystemArchitecture(세로)]]
- [[개발본부_보강문구_원본HWP반영용]]
- [[견적서_5군지여단]]
- [[봇박스 M 버전 (BOTBOX-M) 제품 정리]]
- [[수요자제안형(기관)  수요명세서(37개) (1)]]
- [[제품규격서(더로보틱스 주식회사)_최종]]
- [[혁신시제품 제안서(공급자제안형) 2025-12-31]]
