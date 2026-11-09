---
title: Ibo 루틴 및 자동화 운영가이드
date: 2026-11-09
tags:
  - 시스템/AI관제
  - 운영가이드
  - Ibo
status: 완료
doc_role: reference
source: C:\Users\ryan\dev\tools\README_IBO_AUTOMATION.md
related:
  - "[[AI_Control_Center_운영가이드]]"
  - "[[Ibo_인계문서]]"
---

> 원본: Ibo 작성 로컬 파일 `C:\Users\ryan\dev\tools\README_IBO_AUTOMATION.md` (2026-11-09 16:05 KST 사실 대조, Ibo 보고). 본문은 원본 그대로이며 6절 'MD 반영' 행만 반영일로 바꿈.
> 관련: [[AI_Control_Center_운영가이드]] · [[Ibo_인계문서]]

# Ibo 4대 정기 루틴 및 로컬 자동화 운영 명세서

> **문서 성격**: Grokbot Ibo 전용 공식 운영 가이드 (인수인계·레퍼런스용)  
> **작성일**: 2026-11-09 (KST)  
> **담당**: Ibo (운영·루틴·로컬 자동화)  
> **옵시디언 볼트 반영**: MD 봇 (`99_시스템/AI관제/`) — 본 문서는 로컬 사본  
> **상태 표기**: 사실 / [추정] / [미확인] 구분. 추측으로 채우지 않음.

---

## 1. 개요

오늘(2026-11-09 KST) 최종 확정·적용한 다음 항목을 단일 문서로 보존한다.

1. Grokbot **4대 정기 루틴** (평일 09:00 / 13:30 / 18:00, 금 17:00)
2. 다운로드 정리 **단일화** (`downloads_organizer.py` + 구 Windows 작업 비활성화)
3. AI Control Center **운영 분리** (`ai-control-center-prod` @ `c65227d` / 포트 8765) 및 로그인 자동 기동

**역할 경계**

- 프로젝트별 `STATUS.md`·`NEXT_STEPS.md` 본문 작성·수정: 프로젝트 봇 / MD
- 옵시디언 시스템 관제 문서(`99_시스템/AI관제/`): MD
- 본 로컬 파일(`C:\Users\ryan\dev\tools\README_IBO_AUTOMATION.md`): Ibo
- 자동 커밋·`git restore`·영구삭제·스크립트 임의 수정: **금지**

---

## 2. Grokbot 4대 정기 루틴 운영표 (KST)

| 순번 | 루틴 이름 | 실행 일정 (KST) | 핵심 역할 및 동작 방식 | 알림 방식 |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **아침 프로젝트·메일 브리프** | **평일 09:00** *(±30분)* | • **관제 생존 선확인**: AI Control Center(`127.0.0.1:8765`, `/api/v1/health`) 응답 및 수집 최신성을 먼저 체크해 **관제 중단**과 **실제 프로젝트 차단**을 구분<br>• **일일 종합**: 주요 프로젝트(`KAIST`, `봇박스`, `UWB` 등) 진행/막힌 것<br>• **메일**: 김지윤·진재승 회신 확인 포함 주요 메일 요약<br>• **월요일 특화**: 상단에 `NEXT_STEPS.md`(기준일 명시)와 최신 `STATUS.md`를 대조한 유효 HOLD 게이트 및 금주 납기 표시<br>• **레이더 기준선**: 13:30 블로커 레이더 비교용 기준선 라인 기록<br>• 전부 **읽기 전용** | **매일 아침 채팅 보고** |
| **2** | **블로커 레이더** | **평일 13:30** *(-10분 ~ +20분)* | • 관제가 최신일 때만 동작<br>• 아침 09:00 브리프 기준선 대비 **오전 사이 신규·악화 블로커**(승인 대기, 테스트 실패, 신규 지연)만 감지 | **조건부 알림**<br>*(신규·악화 건 없으면 무음)* |
| **3** | **다운로드 정리와 미커밋 요약** | **평일 18:00** *(±15분)* | • **다운로드 무인 정리**: 사전 승인 규칙에 따라 `downloads_organizer.py --apply` 즉시 실행<br>• `.exe`만 휴지통 이동; `.msi`/`.msix`/`.appx`는 `02_설치패키지_비실행파일` 보관<br>• `.crdownload`/`.part`/`.tmp`·최근 5분 변경·잠긴 파일 보호<br>• ZIP과 동명 압축해제 폴더는 **분리 처리**<br>• 예외 집계: 보호·잠김·미분류·무결성 실패<br>• **Git 요약**(읽기 전용): `GIT_OPTIONAL_LOCKS=0`, `git --no-optional-locks status --porcelain`<br>  - UWB_STM32 5개: `01_stm32-dw3000-g474re-evb`, `02_stm32-dw3000-g474re`, `03_stm32-dw3000-G474RE-customer`, `uwb-host-core`, `uwb-visualization`<br>  - `C:\HIL\{CONFIGURE_A,FUSION_F,PDOA_CAL_L,PDOA_CAL_M,PRODUCT_25HZ_C}\worktree`<br>• **금지**: commit / push / stash / restore / checkout / clean, 구 Windows 작업(`TheRobotics-DownloadSort`) 재활성화 | **매일 퇴근 전 채팅 보고** |
| **4** | **주간 결산** | **매주 금요일 17:00** *(±15분)* | • 한 주간 프로젝트 진척·블로커 변화 요약<br>• 금주 바탕화면 `0. 개발 문서`·`1. 운영 문서`로 정리된 주요 산출물·구매/예산 문서 목록<br>• MD 역할 경계: **옵시디언 파일 자동 생성 없음**, 채팅만 보고 | **금요일 오후 채팅 보고** |

---

## 3. 다운로드 정리 (단일화)

### 3.1 경로

| 항목 | 경로 | 2026-11-09 확인 |
| :--- | :--- | :--- |
| 실행 파일 | `C:\Users\ryan\dev\tools\downloads_organizer.py` | **존재** |
| 분류 규칙 | `C:\Users\ryan\dev\tools\downloads_rules.json` | **존재** |
| 일일 로그(본문) | `C:\Users\ryan\dev\tools\logs\downloads_cleanup_YYYY-MM-DD.md` | **패턴 확인** (예: `downloads_cleanup_2026-11-09.md`) |
| 실행 상세(jsonl) | `C:\Users\ryan\dev\tools\logs\downloads_cleanup_YYYY-MM-DD_YYYYMMDD_HHMM_{dryrun\|apply}.jsonl` | **존재** (부수 로그) |
| 패치 전 백업(py) | `C:\Users\ryan\dev\tools\backup\downloads_organizer.py.20261109_125702.bak` | **존재** |
| 패치 전 백업(json) | `C:\Users\ryan\dev\tools\backup\downloads_rules.json.20261109_125702.bak` | **존재** |

### 3.2 사전 승인(Auto-approve) 범위

**허용(사전 승인)**

- `downloads_organizer.py --apply`에 따른 분류 이동(바탕화면 `0.`~`5.` 하위 폴더)
- `.exe` → 휴지통(Recycle Bin) 이동
- 보호·잠김·미분류·무결성 실패 건의 **예외 집계·보고**

**제외(사전 승인 밖 — 별도 승인 필요)**

- 영구삭제(휴지통 우회)
- 기존 파일 덮어쓰기
- 스크립트·규칙 JSON의 임의 수정
- 구 Windows 작업 `TheRobotics-DownloadSort` 재활성화·삭제

### 3.3 Organizer 보완 내역 (2026-11-09 패치)

- PID 락; **30분** 초과 stale 락은 무시
- nested `.exe` 휴지통 이동 실패 시 **부모 폴더 이동 중단**(보호)
- `.exe`만 휴지통; `.msi`/`.msix`/`.appx` → `02_설치패키지_비실행파일`
- 기존 프로젝트 폴더 우선(신규 scaffold보다)
- ZIP과 동명 압축해제 폴더 **분리 처리 유지**
- 센서 CSV: 파일명 키워드 + 안전 헤더 판독 → `03_센서_실험로그_데이터`
- **월별 하위폴더 없음**
- 구 스크립트(`download_sort.py`) 유효 규칙 흡수: 특허·봇박스M조달·KAIST·UWB·인증/일본/증빙/홍보·지원자
- 요약에 보호·잠김·미분류·무결성 실패 건수 집계

**주의**: 실제 휴지통 API 호출은 **mock 테스트만** 수행됨(실기 휴지통 이동은 운영 실행 경로에서 수행).

### 3.4 구 Windows 작업 단일화 이력

| 항목 | 값 | 확인 |
| :--- | :--- | :--- |
| 작업 이름 | `\TheRobotics-DownloadSort` | 조회됨 |
| 상태 | **사용 안 함(Disabled)** — 삭제하지 않음 | **확인** |
| 기존 실행 | `pythonw.exe` → `...\TheRobotics\_scripts\download_sort.py` | 조회됨 |
| XML 백업 | `C:\Users\ryan\dev\tools\backup\TheRobotics-DownloadSort_20261109_125642.xml` | **존재** |
| vault 스크립트 | `download_sort.py` 자체는 **미수정** | 운영 방침 |

---

## 4. AI Control Center 운영 분리

### 4.1 상시 운영 (prod)

| 항목 | 값 | 확인 |
| :--- | :--- | :--- |
| 폴더 | `C:\Users\ryan\dev\ai-control-center-prod` | **존재** |
| Git 상태 | detached HEAD | **확인** |
| 커밋 | `c65227d` (`c65227dcdd222391127172255d36815ea6caeb6b`) | **확인** |
| 태그 | annotated tag `v2.6.0-phase2f` | **확인** (`git describe --exact-match`) |
| 태그 객체 | `5bde7d4` → 커밋 `c65227d` | **확인** (`git cat-file -p` object 라인) |
| 기동 | `python -m uvicorn app.main:app --host 127.0.0.1 --port 8765 --workers 1` | wrapper 스크립트와 일치 |
| cwd | `...\ai-control-center-prod\backend` | wrapper 확인 |
| venv | `C:\Users\ryan\dev\ai-control-center\backend\.venv` (개발 폴더 venv 공유) | **python.exe 존재** |
| 로그 | `...\ai-control-center-prod\logs\backend_stdout.log`, `backend_stderr.log` (+ `autostart_wrapper.log`) | **존재** |
| Health | `http://127.0.0.1:8765/api/v1/health` → status ok, collectors 4/4 HEALTHY | **2026-11-09 16:05 KST 확인** |
| 포트 | `127.0.0.1:8765` LISTENING | **확인** (PID 12364) |
| DB | `database` = junction → `C:\Users\ryan\dev\ai-control-center\database` | **fsutil 확인** |
| DB 백업 | `projects.db.bak_before_phase2f_prod_20261109_131207` (junction 대상 폴더에 존재) | **존재** |
| 수집기 4개 | `git_periodic_collector`, `status_md_watcher`, `obsidian_auto_exporter`, `ai_session_collector` | Health 응답으로 **확인** |
| `/api/v1/tasks` | Phase 2F 사양 유지 (localhost POST/PATCH) | 운영 방침(사용자 확정) |

**참고**: 루트 `/health`는 `Not Found`. 점검은 **`/api/v1/health`** 사용.

### 4.2 개발 폴더 (격리)

| 항목 | 값 |
| :--- | :--- |
| 폴더 | `C:\Users\ryan\dev\ai-control-center` |
| 용도 | Phase 2G 작업 공간 |
| 운영 반영 | **미적용**. P0 재검증 전까지 prod 반영 금지 |
| 비고 | 개발 폴더 코드·브랜치 보존. 본 문서 작성 시점 tip 내용 전수 검증은 범위 밖 |

### 4.3 로그인 자동 기동

| 항목 | 값 | 확인 |
| :--- | :--- | :--- |
| 작업 이름 | `\TheRobotics-ControlCenter-Prod` | 조회됨 |
| 상태 | **사용(Enabled)** / 준비 | **확인** |
| 트리거 | **로그온 시** | **확인** |
| 실행 계정 | `ryan` | **확인** |
| 명령 | `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:\Users\ryan\dev\tools\ops\start_control_center_prod.ps1"` | **확인** |
| 래퍼 | `C:\Users\ryan\dev\tools\ops\start_control_center_prod.ps1` | **존재** |
| 중복 방지 | 8765 LISTEN(+ health 200)이면 SKIP; LISTEN만 있어도 중복 기동 안 함 | 스크립트 읽기 확인 |
| 시간 제한 | 없음(`다음 시간 동안 실행되면 작업 중지: 사용 안 함`) | **확인** |
| XML 백업 | `C:\Users\ryan\dev\tools\backup\TheRobotics-ControlCenter-Prod_20261109_131527.xml` | **존재** |
| 실기 재부팅·재로그온 검증 | **미실시** | 명시 |
| 권한 수준(Highest vs Limited) 상세 필드 | schtasks LIST에서 제한/최고 권한 문자열 **미표시** | [미확인] (실행 계정 ryan·대화형만은 확인) |

### 4.4 알려진 공백

- 최초 관제 중단(2026-11-06 18:06~) **원인: [미확인]** (`backend_err`류는 기동 로그만 관측된 바 있음 — 과거 보고)
- 자동 기동: 실기 재부팅 검증 **미실시**

---

## 5. 점검·복구 명령 (읽기 전용 예시)

> 아래는 **조회·진단용**. 작업 재활성화·프로세스 kill·파일 삭제는 이 문서의 자동 허용 범위가 아님.

```bat
REM Health (올바른 경로)
curl -s http://127.0.0.1:8765/api/v1/health

REM 포트 리스닝
netstat -ano | findstr :8765

REM 구 다운로드 작업 상태 (Disabled 유지 확인)
schtasks /query /tn TheRobotics-DownloadSort /fo LIST /v

REM prod 자동 기동 작업
schtasks /query /tn TheRobotics-ControlCenter-Prod /fo LIST /v

REM prod HEAD / 태그
cd /d C:\Users\ryan\dev\ai-control-center-prod
git rev-parse --short HEAD
git describe --tags --exact-match HEAD
```

수동 기동(필요 시, 사용자 승인 후): `C:\Users\ryan\dev\tools\ops\start_control_center_prod.ps1`  
(이미 8765가 살아 있으면 래퍼가 SKIP)

---

## 6. 변경 이력

| 일자 (KST) | 내용 |
| :--- | :--- |
| 2026-11-09 | 다운로드 정리 단일화: organizer 패치, `TheRobotics-DownloadSort` Disabled, XML/코드 백업 |
| 2026-11-09 | Control Center A안: `ai-control-center-prod` detached worktree `c65227d` (`v2.6.0-phase2f`) @ 8765 기동 |
| 2026-11-09 | 로그인 자동 기동 `TheRobotics-ControlCenter-Prod` 등록(중복 방지 래퍼) |
| 2026-11-09 | 4대 정기 루틴(09:00 / 13:30 / 18:00 / 금 17:00) 확정·적용 |
| 2026-11-09 | 본 운영 명세서 로컬 최초 작성: `C:\Users\ryan\dev\tools\README_IBO_AUTOMATION.md` |
| 2026-11-09 | 동일 본문 옵시디언 `99_시스템/AI관제/Ibo_루틴_및_자동화_운영가이드.md` — **MD 반영** |

---

## 7. 관련 경로 빠른 색인

- Organizer: `C:\Users\ryan\dev\tools\downloads_organizer.py`
- Rules: `C:\Users\ryan\dev\tools\downloads_rules.json`
- Logs: `C:\Users\ryan\dev\tools\logs\`
- Backup: `C:\Users\ryan\dev\tools\backup\`
- Autostart wrapper: `C:\Users\ryan\dev\tools\ops\start_control_center_prod.ps1`
- Prod: `C:\Users\ryan\dev\ai-control-center-prod`
- Dev(격리): `C:\Users\ryan\dev\ai-control-center`
- Obsidian 관제(MD): `99_시스템/AI관제/`
