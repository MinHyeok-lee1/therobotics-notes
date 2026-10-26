---
type: project
status: 진행
project: "[[봇박스-M_조달_허브]]"
team:
  - 기계
  - HW
  - SW
  - 영업
created: 2026-10-22
tags: []
---

# 봇박스-M_조달_허브

## 1. 개요 및 목표
- **배경/목적**: (작성 필요)
- **핵심 목표**: (작성 필요)
- **수요처/고객**: (작성 필요)

## 2. 범위 (Scope)
- **포함 범위 (In-Scope)**:
  - (작성 필요)
- **제외 범위 (Out-of-Scope)**:
  - (작성 필요)

## 3. 일정 및 마일스톤
| 마일스톤 | 목표 일자 | 산출물 / 완료 기준 | 상태 | 비고 |
| :--- | :---: | :--- | :---: | :--- |
| (작성 필요) | (작성 필요) | (작성 필요) | 예정 | (작성 필요) |

## 4. 담당 (팀별 역할)
- **기계팀**: (작성 필요)
- **HW팀**: (작성 필요)
- **SW팀**: (작성 필요)
- **영업/사업**: (작성 필요)

## 5. 주요 리스크 및 대응 방안
| 리스크 항목 | 영향도 | 대응 방안 | 담당 | 상태 |
| :--- | :---: | :--- | :---: | :---: |
| (작성 필요) | (작성 필요) | (작성 필요) | (작성 필요) | (작성 필요) |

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
- **기계 설계**: (작성 필요)
- **HW 설계**: (작성 필요)
- **SW / 펌웨어**: (작성 필요)
- **기술의사결정 (ADR)**: (작성 필요)
- **특허 / 지재권**: (작성 필요)
- **사업 / 영업 문서**: (작성 필요)
