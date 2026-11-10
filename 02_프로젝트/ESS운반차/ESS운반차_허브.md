---
type: project
status: 진행
project: "[[ESS운반차_허브]]"
team:
  - HW
  - SW
  - 영업
created: 2026-10-26
tags: []
---

# ESS운반차_허브

## 1. 개요 및 목표
- 개요: 전기차 사용후 배터리팩 활용 농촌형 UPS ESS 실증지원사업의 운반차 10대(01·02·04~11호기). 기체는 자사, 배터리는 퀀텀솔루션 공급, 데이터 플랫폼은 플렉싱크.

## 2. 범위 (Scope)
- 현장 점검(10/14~15): 5대 점검, 5대 미점검(연락 불가 등). 02호기 모터드라이버 교체로 정지 증상 해결, 04호기 GPS 모듈 재부착, 10호기 USB 포트 불량·LED 하우징 임시 조치, 11호기 배터리 소모·조작 레버 불편 호소.

## 3. 일정 및 마일스톤
```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "ESS운반차" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- SW팀: 플렉싱크 데이터 수집 미니서버, 운영 데이터 분석 프로그램. 참고: SAFYON BMS 사양서 검토 중 (확인 필요: 배터리 교체 검토 목적).

## 5. 주요 리스크 및 대응 방안
- 외부 요청(10/19): 퀀텀솔루션 — 용량 부족, BMS 대기전력 자가방전, 11호기 전원 재기동, 09호기 부저 경고, 이상 배터리 제조사 회수. 예정(2026-10-30): 감귤박람회 말미 AS 투어 + 퀀텀 배터리 논의 자료 + 양민권 손잡이 교체·농검정 문서 / 플렉싱크 — INVALID 시 마지막 VALID 좌표 유지(방안 A) 또는 경로 이력 조회(방안 B) 택1.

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
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/ESS운반차/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- 관련 문서: 농촌형_UPS_ESS_운반차_현장점검_결과보고서_20261014-15.pdf, ESS_배터리_이슈_확인_요청_퀀텀솔루션.pdf, ESS_사용후배터리_운반차_데이터_개선_요청_플렉싱크.pdf, BMS 사양서_SAFYON.pdf
- 원시 데이터: C:\Users\ryan\Desktop\Notepad\_데이터\ESS\robotics_data_20261013_015920.csv (92.8MB, 플렉싱크 수집분)

## 예정 (2026-10-30 동기화)

- **제주 감귤박람회**: 2026-11-19(목)~11-23(월) (공식 안내 / 볼트 제주감귤박람회와 동일 창). 종료일·캘린더 이벤트는 Google Calendar 연결 후 재확인.
- 박람회 **마지막날쯤(~11/23)**: 대표님이 ESS 운반차 돌며 **AS** 예정.
- 그 일정에 맞춰 우리 측 **자료 준비 → 퀀텀솔루션과 배터리 문제 논의**.
- 이전 현장 요청분: **손잡이(조작 레버) 교체** 및 **농검정 관련 문서**를 **양민권 농가(11호기)** 에 제공 예정.

## 검토 의견 — Judge (2026-11-03 검토 2회, 2026-11-10 소급 작업 기록(작업 인계서) `RCPT-20261110-1414-JUDGE-BBX`)
- [ESS] 성격: Judge red-team **검토 의견**(판정 CONCERN). Judge는 검토만 했고 수정·발송 없음. 이 의견만으로 전달·진행 상태를 바꾸지 않음.
- [ESS] 대상: 봇박스 프로젝트 `ESS_퀀텀_재요청_초안.md`(①), `ESS_고객_중간안내_초안.md`(②). MD 확인: 두 파일 존재(최종 수정 2026-11-03 13:25 KST). 실제 전달·발송 여부 [미확인].
- [ESS] 의견 요지: 1차 지적(10/19 '전달 완료' 단정, '확인 중' 과대표현, 기체·예비배터리 혼재, 11/10 확정 안내, 포괄 사과)은 재검토본에서 해소. 재검토본 신규 치명 없음. 단 ① 전달·기록 전에 ②를 쓰면 '요청해 두었다' 문구가 사실과 어긋남(순서 조건).
- [ESS] 중요 의견: 양쪽 서명 휴대폰 [미확인] 플레이스홀더(확정 전 전달 불가) / ① 퀀텀 수신자·경로·전달 기록 미정 / ① 회신 희망 11/5 vs ② 11/6 — 당일 전달 전제 명시 필요 / ② '4분기 방문' 문구 수정·가드 문구 추가는 BBX 보고 사항(Judge 미확인).

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-10-30 정리)

- [[ESS_배터리_이슈_확인_요청_퀀텀솔루션]]
- [[ESS_사용후배터리_운반차_데이터_개선_요청_플렉싱크]]
- [[농촌형_UPS_ESS_운반차_현장점검_결과보고서_20261014-15]]
- [[플렉싱크 ESS 대시보드 화면 (2026-10-13)]]
