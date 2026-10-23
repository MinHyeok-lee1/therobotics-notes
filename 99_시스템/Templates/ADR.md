<%*
const today = tp.date.now("YYYY-MM-DD");
if (tp.file.title.startsWith("제목 없음") || tp.file.title.startsWith("Untitled")) {
  const adrTopic = await tp.system.prompt("기술의사결정(ADR) 주제를 입력하세요", "기술주제");
  await tp.file.rename(`ADR-${tp.date.now("YYYYMMDD")}-${adrTopic || "기술주제"}`);
}
-%>
---
type: adr
status: 진행
project: "[[(작성 필요)]]"
team:
  - 기계
  - HW
  - SW
created: <% tp.date.now("YYYY-MM-DD") %>
tags: []
---

# <% tp.file.title %>

- **결정일**: (작성 필요)
- **관련 프로젝트**: [[(작성 필요)]]

## 1. 배경 (Context)
- (작성 필요)

## 2. 검토한 대안 (Options Considered)
| 구분 | 대안 내용 | 장점 | 단점 / 리스크 |
| :--- | :--- | :--- | :--- |
| **대안 1** | (작성 필요) | (작성 필요) | (작성 필요) |
| **대안 2** | (작성 필요) | (작성 필요) | (작성 필요) |

## 3. 결정 (Decision)
- (작성 필요)

## 4. 근거 (Rationale)
- (작성 필요)

## 5. 영향 (Consequences)
- **기계 관점**: (작성 필요)
- **HW 관점**: (작성 필요)
- **SW 관점**: (작성 필요)
- **영업/사업 관점**: (작성 필요)
