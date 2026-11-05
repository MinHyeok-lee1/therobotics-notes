---
title: "문서관리 SSOT 레지스트리"
date: 2026-11-05
updated: 2026-11-05T14:40:00+09:00
type: note
doc_role: ssot
status: 진행
tags:
  - 시스템/문서관리
  - SSOT
related:
  - "[[UWB_STM32_Handover_20261104]]"
  - "[[UWB_STM32_인수인계_20261104]]"
  - "[[KAIST필드측위_허브]]"
  - "[[AI_Control_Center_현재상태]]"
  - "[[최신화 절차]]"
  - "[[속성·태그 규칙]]"
---

# 문서관리 SSOT 레지스트리

> [!info] 목적
> 중복·유사 문서의 **대표 문서(SSOT)·증거·참고·이전·자동생성** 역할을 한곳에 기록한다. 이 레지스트리는 문서를 이동·삭제·병합하지 않으며 기존 링크를 유지한다.
> 역할 값: `ssot`(대표) · `evidence`(원본 증거) · `reference`(참고·축약) · `superseded`(과거/이전) · `auto`(자동생성, 수기 수정 금지)
> 적용 상태: `적용`(frontmatter `doc_role` 표시함) · `적용 보류(dirty)`(타 작업자 미커밋 변경 보호로 파일 미수정) · `미적용`(레지스트리에만 기록)

## 1. UWB Handover

| 역할 | 경로 | 적용 | 비고 |
|---|---|---|---|
| ssot | `03_개발/UWB_STM32_Handover_20261104.md` | 적용 | 2026-11-04 18:10 KST 실행 스탬프 포함 원문(상세) |
| reference | `99_시스템/AI관제/UWB_STM32_인수인계_20261104.md` | 적용 | 관제 축약·보존본, 원문 링크 유지 |
| reference | `02_프로젝트/UWB제품기준선/문서/AI_ENGINEERING_HANDOVER.md` | 적용 보류(dirty) | 제품 기준선 AI 엔지니어링 핸드오버(기준선 관점). 미커밋 변경 보호 |
| evidence | `02_프로젝트/UWB제품기준선/문서/원본/AI_ENGINEERING_HANDOVER.md` | 미적용 | 수신 원본 사본 |
| reference | `02_프로젝트/UWB제품기준선/문서/UWB_SYSTEM_MASTER_GUIDE.md` | 적용 보류(dirty) | 시스템 마스터 가이드. 미커밋 변경 보호 |
| reference | `02_프로젝트/UWB제품기준선/문서/UWB_STM32_프로젝트_총정리_및_인수인계_보고서.md` | 미적용 | 총정리 보고서(역할 확인 필요) |
| superseded | `02_프로젝트/UWB제품기준선/문서/_이전버전/*` | 미적용 | 이전 버전 보관 |

## 2. STM32 보드 리소스 보고서 (`02_프로젝트/UWB모듈화/문서/`)

> [!warning] 대표 문서 **미확정 — 사용자 승인 대기**. 4개 모두 `doc_date: 2026-10-01`, `status: 현행`으로 frontmatter상 우열 없음.

| 역할 | 경로 | 적용 | 비고 |
|---|---|---|---|
| ssot **후보** | `UWB STM32G474 보드 리소스 사용 최종 보고서_GEMINI.md` | 미적용 | `version: 최종`, 한국어, 본문 최대(16KB). 1순위 후보 |
| evidence | `Claude_보드_리소스_UWB_STM32G474.md` | 미적용 | 교차검증 근거(10.8KB) |
| evidence | `GPT_보드_리소스_UWB_STM32G474.md` | 미적용 | 교차검증 근거(6.9KB) |
| reference | `UWB STM32G474 Board Resource Report.md` | 미적용 | 영문판(외부 공유용 후보) |
| reference | `stm32-canhub-g474re_v1.0.md` | 적용 보류(dirty) | `.ioc` 설정 명세. 미커밋 변경 보호 |

## 3. KAIST 기술 문서

| 역할 | 경로 | 적용 | 비고 |
|---|---|---|---|
| ssot | `02_프로젝트/KAIST필드측위/KAIST필드측위_허브.md` | 미적용(KAIST 검토게이트 미커밋) | 운영 SSOT |
| evidence | `02_프로젝트/KAIST필드측위/문서/KAIST_2026-11-04_RealSense_D455_RGB_프레임누락_원인확인_및_수집키트_내부검증.md` | 미적용(미커밋) | 11/04 내부검증 카드 |
| evidence | `02_프로젝트/KAIST필드측위/문서/KAIST_2026-11-04_RealSense_D455_외부공유용.md` | 미적용(미커밋) | 11/04 외부공유 카드 |
| superseded | `02_프로젝트/KAIST필드측위/문서/RealSense_D455_KAIST_외부공유용_2026-11-02.md` | 미적용 | 11/04 외부공유판으로 대체 |
| superseded | `02_프로젝트/KAIST필드측위/문서/RealSense_D455_ROS2_수집환경_검증현황_2026-11-02.md` | 미적용 | 11/04 내부검증판으로 대체(참고 유지) |

## 4. AI Control Center (`99_시스템/AI관제/`)

| 역할 | 경로 | 적용 | 비고 |
|---|---|---|---|
| ssot | `AI_Control_Center_현재상태.md` | 적용 | 정적 SSOT. 마지막 확인 시각 명시 |
| reference | `AI_Control_Center_운영검증_20261105.md` | 미적용 | 파생(운영검증) |
| reference | `AI_Control_Center_다음작업.md` | 미적용 | 파생(다음작업) |
| reference | `AI_Control_Center_개발이력.md` | 미적용 | 파생(개발이력) |
| reference | `AI_Control_Center_운영가이드.md` · `Ibo_인계문서.md` · `STATUS_종합브리프_20261104.md` | 미적용 | 파생·인계 |
| auto | `AI관제_대시보드.md` | 적용 보류(dirty) | exporter 생성. 수기 수정 금지 |
| auto | `AI관제_작업목록.md` | 미적용 | exporter 생성. 수기 수정 금지 |
| auto | `_README.md` | 미적용 | 고정 목차형. 내용 변경 없으면 미갱신 정상 |

## 5. 최신성 표기 규칙

정적 문서는 아래 6항목을 **분리** 표기한다. 하나로 합치거나 과거 HEAD를 "현재 HEAD"로 쓰지 않는다.

| 항목 | 의미 | 확인 명령 예 |
|---|---|---|
| Git 동결 태그 | 기준선 태그명 | `git tag -l` |
| 동결 태그 대상 Commit | 태그가 가리키는 커밋 | `git rev-parse --short <tag>^{commit}` |
| 마지막 확인 HEAD | 확인 시점 HEAD(이후 변할 수 있음) | `git rev-parse --short HEAD`, `git describe --tags` |
| 마지막 확인 시각 | KST ISO8601 | `Get-Date -Format o` |
| 실행 중인 검증 | IN_PROGRESS 항목·PID·목표 종료 | 프로세스·로그 재조회 |
| 검증 완료 결과 | 최종 보고서로 확인된 것만 VERIFIED | 결과 보고서 경로 |

- 자동생성 문서는 exporter가 쓴 `updated`를 기준 시각으로 사용한다.
- Soak 등 장시간 검증은 최종 실측 보고서 확인 전 `NOT_VERIFIED` 유지.

## 6. Notion 동기화 주의

- `notion_sync.py`는 `type: milestone` 노트만 대상. 작업 폴더의 **디스크 내용**을 읽으므로 `--all`·파일 지정 시 미커밋 변경도 업로드된다.
- 보호 dirty 마일스톤이 있을 때 `sync --all`·`노션_전체동기화.cmd` 사용 금지. 커밋 시 `NOTION_SYNC_SKIP_HOOK=1` 사용.