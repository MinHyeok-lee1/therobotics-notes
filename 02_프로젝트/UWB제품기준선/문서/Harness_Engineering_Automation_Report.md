---
type: doc
title: "Harness_Engineering_Automation_Report"
doc_kind: 보고서
version: ""
doc_date: 2026-07-06
status: 현행
project: "[[UWB제품기준선_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\UWB\\Harness_Engineering_Automation_Report.pdf"
sha256: "a6f01ef86ae6"
size_mb: 0.61
tags: [문서]
---
# Harness_Engineering_Automation_Report

> [!info] 원본 파일
> - 현행: [[02_프로젝트/UWB제품기준선/문서/원본/Harness_Engineering_Automation_Report.pdf]]

## 목차
- 1. 하네스 자동 방어 체계 9단계 구축 내역
- 2. 하네스 엔지니어링 개념 매핑 매트릭스
- 3. 마감 시점 로컬 작업 공간 최종 확정 명령
- ■ 02 Product 저장소 무결성 검증
- ■ 03 Customer 저장소 무결성 검증
- 4. 향후 운영 가이드 및 유지보수 루틴
- [상시 대응 가이드라인]
- 대시보드 시각화 저장소 정기 검사 상태 조회
- 펌웨어 코어/업스트림 저장소 경계 무결성 상태 조회

> [!quote]- 원문 텍스트 (자동 추출, 검색용)
> BotBox2 UWB STM32 프로젝트 하네스 엔지니어링 결과 보고서
> 본부장 보고용 | 일자: 2026년 7월 6일 | 아키텍트: Ryan
> 전체 요약: "AI 에이전트가 코드를 잘못 건드려도 사람이 매번 검토하지 않아도 되도록, 여러 겹의 자동 방어 장
> 치를 만들고 실제로 작동하는지 리허설 검증을 완료했습니다."
> 본 보고서는 uwb-visualization 데스크톱 애플리케이션 및 UWB_STM32 (01 EVB / 02 Product / 03 Customer) 3개 레
> 포지토리의 거버넌스를 물리적으로 강제하기 위해 구축된 하네스 엔지니어링(Harness Engineering) 체계의 최종 결과물
> 과 운영 지침을 기록합니다. 프롬프트 기반의 '확률적 준수' 정책을 탈피하여, 시스템 아키텍처 레벨에서의 '결정론적 강제' 체
> 계로 전환을 완료했습니다.
> 1. 하네스 자동 방어 체계 9단계 구축 내역
> 1단계 — 가드 (Guides): 규칙의 문서 명문화
> uwb-visualization 및 UWB_STM32(01/02/03) 개별 저장소에 AGENTS.md를 각각 작성하여, AI 에이전트가 세션 진입 시
> 읽고 준수해야 하는 저장소별 권한과 행동 금지 제약 사항을 엄격하게 선언했습니다.
> 2단계 — 검증 (Sensors): 자동 런타임 검증 스크립트 확보
> verify_package.ps1 및 verify_pan_id.mjs를 통해 패키징 배포본 압축 파일 내부 구조와 실제 HTML 코드 내의 PAN ID 기하
> 학 연산 공식의 일치 여부를 정밀 분석합니다. 아울러 check_repo_boundaries.ps1 스캐너를 배치하여 승인되지 않은 내부 문
> 서나 개발 히스토리가 Customer 클린 레포지토리로 오염 유입되는 현상을 자동으로 스캔하도록 구현했습니다.
> 3단계 — 로컬 게이트: Git 커밋 단계의 물리적 차단
> 로컬 개발 환경에 pre-commit Git Hook을 결합하여, 2단계의 검증 센서 중 하나라도 실패(FAIL)를 반환할 경우 로컬 컴퓨터
> 에서 커밋( git commit) 자체가 성립되지 않도록 물리적 게이트를 구축했습니다.
> 4단계 — 원격 안전망: Push 및 PR 시점의 2차 방어선
> GitHub 원격 서버 측에 CI 파이프라인( verify.yml, boundary-check.yml)을 구성하여, 작업자가 로컬 훅을 강제로 우회하거
> 나 무효화하여 Push를 시도하더라도 클라우드 배포 관문에서 최종적으로 트래픽을 차단하도록 2중 방어망을 견고히 했습니다.
> 5단계 — 자가진단: 방어 시스템 감시 엔진 (harness_doctor.ps1)
> 자동화 장치의 마모와 고장을 방어하기 위해 harness_doctor.ps1 자가진단 툴을 추가했습니다. 이 툴은 로컬의 pre-commit
> hook 비활성화 여부, 원격 CI 상태, 악성/우회적 커밋 패턴 발생 여부를 스스로 추적하고 보고합니다.
> 6단계 — 정기 실행: 무인(無人) 상시 모니터링 자동화
> 사람이 수동으로 확인하지 않아도 주간 스케줄 워크플로우(Cron Job)가 백그라운드에서 주기적으로 가동되어, 매주
> harness_doctor와 저장소 경계 스캐너( boundary-check)를 강제 재실행하고 아키텍처의 무결성을 감시합니다.
> BotBox2 UWB STM32 Project - Internal Governance Page 1
> 
> 7단계 — 예외 관리: 오탐 및 기지(Known) 사실 화이트리스트 격리
> boundary_warn_baseline.json 및 harness_known_exceptions.json을 도입했습니다. 엔지니어가 이미 인지하고 검증 완료
> 한 설계상 불가피한 예외 항목을 베이스라인으로 등록함으로써, 반복적인 허위 경보(False Positive)로 인한 알람 피로도를 차단
> 했습니다.
> 8단계 — 문서화: 시스템 가시성(Observability) 자산 확보
> 이 모든 방어 파이프라인의 유기적 관계와 구동 명령어 세트를 총망라한 마스터 거버넌스 가이드라인 문서인 HARNESS.md를
> 루트 명세로 확정하여, 향후 새로 합류할 개발자나 AI 에이전트 세션의 즉각적인 컨텍스트 동기화를 보장했습니다.
> 9단계 — 실전 카오스 리허설 및 실제 크리티컬 결함 조치 완료
> 일부러 제약 조건을 위반하는 격리 코드를 주입하는 카오스 엔지니어링 리허설을 수행했습니다. 이 과정에서 방어 장치의 정상
> 차단 동작을 확인했을 뿐만 아니라, 실제 운영 환경에 잠복해 있던 아래 2개의 중대 결함을 사전에 탐지하여 완벽히 패치했습니
> 다.
> • [수정 완료] PAN ID Drift 오류: 기존 PAN ID 연동 검증이 실제 구동 중인 HTML 가동 코드가 아닌, 테스트용 가짜 재구현 수
> 식을 검증하고 있어 실제 하드웨어 주소 오차가 유발될 수 있었던 문제를 정밀 수정했습니다.
> • [수정 완료] CI 환경 불일치 오류: CI 빌드 서버가 개발자의 로컬 저장소에만 격리되어 있던 임시 산출물 및 특정 펌웨어 이진 파
> 일의 존재를 전제로 작동하여 빌드가 상시 실패하던 파이프라인 종속성 문제를 완전히 해소했습니다.
> 2. 하네스 엔지니어링 개념 매핑 매트릭스
> 이번 아키텍처 최적화 작업은 하네스 엔지니어링의 핵심 통제 요소들을 완벽하게 충족하고 있습니다.
> 하네스 엔지니어링 기하학적 개념 이번 프로젝트에 맵핑 및 구현된 아티팩트
> 가드 (Feedforward Control)
> 각 레포지토리 루트에 영구 배치된 AGENTS.md 규칙 정의서
> 사전 행동 제약 및 방향 고정
> 센서 (Feedback Loop)
> verify_package.ps1, check_repo_boundaries.ps1
> 자율 교정을 위한 실시간 상태 확인
> 결정론적 강제 (Deterministic
> Constraint) 로컬 pre-commit hook 게이트웨이 및 원격 GitHub Actions CI Fail 트리거
> 위반 행위의 물리적 차단 및 격리
> 관찰가능성 (Observability)
> harness_doctor.ps1 자가진단 결과 아웃풋
> 방어 시스템 자체의 상태 보고
> 자동화 (Automation)
> GitHub Actions 주간 Cron 크론 스케줄러 연동
> 인간의 개입 없는 자생적 감시
> 평가 가능성 (Evaluability)
> 9단계의 일부러 위반 코드를 주입한 '실전 차단 리허설' 프로세스
> 가드 장치 자체에 대한 검증
> BotBox2 UWB STM32 Project - Internal Governance Page 2
> 
> 3. 마감 시점 로컬 작업 공간 최종 확정 명령
> 하네스 시스템 구축이 완벽히 종료되었으므로, 본부장님께서는 아래 명령어를 터미널에 복사하여 02 Product 및 03
> Customer 저장소의 최종 동기화 상태만 육안으로 확인하시면 됩니다.
> ■ 02 Product 저장소 무결성 검증
> cd C:\Users\ryan\dev\embedded\UWB_STM32\02_stm32-dw3000-g474re
> git status
> git log --oneline -3
> ■ 03 Customer 저장소 무결성 검증
> cd C:\Users\ryan\dev\embedded\UWB_STM32\03_stm32-dw3000-G474RE-customer
> git status
> git log --oneline -3
> 두 저장소 모두 "working tree clean" 및 "up to date with origin/main" 상태가 나타나면 오늘 마일스톤은 완벽히
> 종료된 것입니다. 만약 로컬 작업 내용이 원격 서버보다 앞서 있는 ahead of origin 경고가 발생할 경우, 아래 명령어를 실행
> 하여 태그와 함께 강제 릴리즈 동기화를 수행하십시오.
> git push origin main --tags
> 4. 향후 운영 가이드 및 유지보수 루틴
> 금일 부로 시스템이 완전 자동 제어 모드로 전환되었기 때문에, 향후 작업 시 하네스 시스템에 대해 사람이 수동으로 추가 스
> 크립트를 작성하거나 지시할 필요가 없습니다. 오직 아래의 단 하나의 상시 루틴만 유지하십시오.
> [상시 대응 가이드라인]
> 평소처럼 에이전트에게 "이 UI 컴포넌트 추가해줘", "버그 고쳐줘"라고 자연어로 명령하십시오. 세션 시작 시 주입되는 하네
> 스가 알아서 동작합니다. 작업자는 오직 매주 월요일 GitHub Actions 워크플로우에 실패 알람(빨간불)이 빌드되었을 때만
> 터미널을 열고 아래 상태 조회 명령을 실행하여 확인하면 됩니다.
> # 대시보드 시각화 저장소 정기 검사 상태 조회
> gh run list --workflow=harness-doctor-scheduled.yml -R MinHyeok-lee1/uwb-visualization
> # 펌웨어 코어/업스트림 저장소 경계 무결성 상태 조회
> gh run list --workflow=boundary-check.yml -R MinHyeok-lee1/stm32-dw3000-g474re-evb
> - 문서 종료 -
> BotBox2 UWB STM32 Project - Internal Governance Page 3
