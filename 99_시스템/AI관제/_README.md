---
type: note
status: 진행
team:
  - 공통
created: 2026-11-10
updated: 2026-11-10T00:01:32+09:00
tags:
  - 시스템/AI관제
---

# 99_시스템 / AI관제 (관제 시스템 전용 격리 폴더 v2.6 Phase 2F)

> [!IMPORTANT] 기존 볼트 보호 및 격리 원칙
> - 이 폴더(`99_시스템/AI관제/`)는 `C:\Users\ryan\dev\ai-control-center` 관제 시스템이 단방향으로 상태를 출력하는 **유일한 허용 경로**입니다.
> - 기존 프로젝트 허브(`02_프로젝트/*_허브.md`), `제품 수치 기준본.md`, 마일스톤, ADR, 회의록은 관제 시스템이 절대 자동 변경하지 않습니다.
> - `PRJ-UWB-BASE`는 운영 상태 `MAINTENANCE`, 기준선 상태 `FROZEN`으로 분리 관리하며, 공식 Product 기준선 및 Shipping Gate는 어떠한 경우에도 자동 변경되지 않습니다.
> - 변경된 데이터가 없을 경우 파일을 재기록하지 않아 불필요한 디스크 I/O 및 Notion 동기화 충돌을 방지합니다.

## 관제 전용 노트 목록

### 1. 종합 관제 및 개발 현황 문서 (Phase 2F 동기화)
- [[AI_Control_Center_현재상태]] — 3대 AI 그룹 및 10개 프로젝트 현황, 최신 커밋(`3c8809a`), 동결 기준선, 시스템 운영 상태 및 미검증 사항 요약
- [[AI_Control_Center_개발이력]] — Phase 1부터 Phase 2F까지의 개발 목적, 구현 기능, 기술 결정, 테스트 결과 및 Git 이력
- [[AI_Control_Center_운영가이드]] — 시스템 기동/종료, 4대 탭(OVERVIEW/TASKS/TIMELINE/SYSTEM) 관제법, 데이터 해석 4대 원칙 및 트러블슈팅
- [[AI_Control_Center_다음작업]] — 현재 완료·진행중·미검증·보류 상태 매트릭스, Phase 2F 동결 계획 및 8시간 무중단 시험 과제
- [[Ibo_인계문서]] — Grokbot 총괄 AI(Ibo)를 위한 필드 트랙 관제 연계 10선 및 직접 전달용 프롬프트 (전달 대기)

### 2. 자동 내보내기 뷰 (SQLite 단방향 동기화)
- [[AI관제_대시보드]] — Action Required 요약, 3대 AI 그룹 현황 및 비식별 세션 메타데이터, 10개 프로젝트(차등 STALE 정책 적용), 공유 `STATUS.md` 비중복 집계, 통합 Timeline 요약
- [[AI관제_작업목록]] — 초기 시드(`INITIAL_SEED`), AI 실제 보고(`AI_REPORTED_FILE`), 사용자 수동 등록(`USER_MANUAL_UI`) 구분 및 5축 상태 분리 표
