---
type: note
status: 진행
team:
  - 공통
created: 2026-10-22
tags:
  - 대시보드
---

# 더로보틱스 개발본부 대시보드 (Home)

> **조직**: 기계팀 · HW팀 · SW팀 (영업 조직 협업) | **운영 기준**: [[속성·태그 규칙]]

---

## 1. 주요 폴더 및 허브 바로가기

### 진행 프로젝트 허브
- [[봇박스-M_조달_허브]] (`02_프로젝트/봇박스-M_조달`)
- [[UGV_플랫폼_허브]] (`02_프로젝트/UGV_플랫폼`)
- [[UWB_펌웨어_허브]] (`02_프로젝트/UWB_펌웨어`)

### 최상위 폴더 안내 (`_README`)
- [[00_Inbox/_README|00_Inbox]] | [[01_본부운영/_README|01_본부운영]] | [[02_프로젝트/_README|02_프로젝트]] | [[03_개발/_README|03_개발]] | [[04_특허/_README|04_특허]]
- [[05_사업영업/_README|05_사업영업]] | [[06_대외협력/_README|06_대외협력]] | [[07_기록/_README|07_기록]] | [[90_아카이브/_README|90_아카이브]] | [[99_시스템/_README|99_시스템]]

---

## 2. 00_Inbox 미분류 노트 현황

```dataview
TABLE WITHOUT ID
  length(rows) AS "미분류 노트 수 (건)",
  rows.file.link AS "노트 목록"
FROM "00_Inbox"
WHERE file.name != "_README"
GROUP BY true
```

---

## 3. 진행 중 프로젝트 목록

```dataview
TABLE WITHOUT ID
  file.link AS "프로젝트 허브",
  status AS "상태",
  team AS "참여 팀",
  created AS "생성일"
FROM "02_프로젝트"
WHERE type = "project" AND status = "진행"
SORT file.name ASC
```

---

## 4. 진행 중 마일스톤

```dataview
TABLE project AS "프로젝트", status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
WHERE type = "milestone" AND status != "Done"
SORT end_date ASC
```

---

## 5. 마감 임박 할 일 (Tasks)

```tasks
not done
has due date
due before in 14 days
hide backlink
sort by due
```

---

## 6. 이번 주 회의록

```dataview
TABLE WITHOUT ID
  file.link AS "회의록",
  project AS "관련 프로젝트",
  team AS "참여 팀",
  created AS "일자"
FROM "07_기록/회의록"
WHERE type = "meeting" AND date(created) >= date(today) - dur(7 days)
SORT created DESC
```

---

## 7. 진행 중 특허 아이디어

```dataview
TABLE WITHOUT ID
  file.link AS "특허 노트",
  status AS "상태",
  project AS "관련 프로젝트",
  team AS "관련 팀",
  created AS "생성일"
FROM "04_특허"
WHERE type = "patent" AND status = "진행"
SORT created DESC
```
