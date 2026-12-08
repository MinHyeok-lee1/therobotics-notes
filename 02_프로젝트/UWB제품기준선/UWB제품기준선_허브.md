---
type: project
status: 보류
project: "[[UWB제품기준선_허브]]"
team:
  - HW
  - SW
created: 2026-10-26
updated: 2026-12-08
tags: []
---

# UWB제품기준선_허브

## 1. 개요 및 목표
- 개요: 현행 추종 제품의 UWB 펌웨어(STM32G474 + DW3000/DW3120)와 메인보드(botbox-stm32, F767) 기준선. 2026-10-12부터 BASELINE FROZEN, 필수 후속 WP 없음, 사업 요구나 현장 이슈일 때만 재개.

## 2. 범위 (Scope)
- 출하 기준: 태그 1 + 앵커 3 DS-TWR, CH9 5 Hz, 공식 출하 태그 v1.0.2-shipping-build-stabilization (firmware_product_ch9.bin).
- 측정 근거(제품 보증값 아님): DS-TWR 앵커당 약 178~180 Hz, 표준편차 7~8 mm. CH9 안정화(7월): 펌웨어 결함 2건 수정, 4보드 699/699, 저전력 225/225. SN 000D 포함 4보드 정상 확인, 하드웨어 불량 아님(2026-10-27 확정).
- 상태표: Physical Multi-Node CAN 보류 / DriveScale 미승인 / Encoder D1 결정 대기 / 정확도 Stage-A 보류 / PDoA 동결 / L4 실모터 차단 / 신규 출하 미승인.

## 3. 일정 및 마일스톤
```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "UWB제품기준선" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- 저장소: 01 EVB·02 Product·uwb-visualization은 개인 계정(MinHyeok-lee1), 03 Customer·botbox-stm32는 회사 조직, UWB_STM32 루트·uwb-host-core는 원격 없음 → (본부 결정 필요: 회사 조직 이관·백업).

## 5. 주요 리스크 및 대응 방안
- 주장 금지: 물리 방위각(AoA), PDoA 직접 조향, L4 자율주행·맵 이동을 현재 기능으로 서술하지 않는다.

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
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/UWB제품기준선/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- 재개 진입점: [[UWB_SYSTEM_MASTER_GUIDE]] (사람), [[AI_ENGINEERING_HANDOVER]] (AI).
- 2026-11-04 인수인계: [[UWB_STM32_Handover_20261104]] (원문) · [[UWB_STM32_인수인계_20261104]] (관제 축약).

## 현재 상황 (2026-11-05 정정)

- 연결 마일스톤: [[UWB제품기준선 동결 유지]] (의도적 동결·필수 WP 없음). Formal Shipping 기준선은 아래 1항이며, 연구 커밋으로 해석·변경하지 않는다.

### 1. 출하 기준선 (Formal Shipping · 불변)
- Git 태그: `v1.0.2-shipping-build-stabilization` (저장소 `02_stm32-dw3000-g474re`)
- 태그 대상 커밋: `e49567af815828538b7d748a85ac608f0041fba2` (`docs: update task board for Phase J clean provenance delivery rebuild`, 2026-10-02)
- 산출물: `delivery/firmware_product_ch9.bin`
- 현행 바이트·SHA-256: 58,160 B / `C96F7EF9E0B8BBB4C9226F06DC1B2EBC91A6B9DE0F1B776A044ADB2CA9BBE2D5` (2026-11-02 `9e7e91d`, `chore: CH9 Formal Shipping을 검증된 fde8d4f 산출물로 교체`. MD가 작업 트리와 해당 커밋 blob을 재해시해 일치 확인. `9e7e91d`는 원격 `main` tip과 일치). 본 허브 수정으로 태그·바이너리를 변경하지 않음.
- 이력: `615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980`(56,108 B)는 2026-10-02 출하 태그 대상 `e49567af`·`f68b35d` 산출물. 02 저장소 `docs/task.md` 236·253행에 이전 해시가 남아 있음(저장소 미수정, 불일치만 기록). 해당 행은 git=`f8dce32c4d9a`로 적혀 있으나, 그 커밋의 실제 delivery blob은 56,108 B / `3380BFCA0AC7FDDCE82842291D6995AFA2C7BCFC7B5F30A07EF6A07785E44644`(MD 재해시).
- 검증: 출하 기준선 **동결 유지**. 아래 연구 경로와 독립.

### 2. 현재 Product 개발 기준선 (`02` main)
- HEAD: `ff5e3da` — `feat: 연구용 RAM XTAL trim 비교와 상대 클럭 원시값 기록 추가` (2026-11-03 09:04 KST)
- `git describe`: `v1.0.2-shipping-build-stabilization-48-gff5e3da` (출하 태그 이후 main 위 커밋 존재)
- 의미: Product 저장소 **현재 개발 tip**. 출하 태그 교체가 아님. 출하 승인·Shipping Gate 변경 아님.

### 3. 연구 커밋 (출하 기준선과 독립 · main 미병합 포함)
| 구분 | 커밋 | 위치 | 관측 사실 (메시지·ancestry만) | 검증 |
|---|---|---|---|---|
| 루트 문서 저장소 | `4a7cacd` | `UWB_STM32` 루트 `main` HEAD | `docs: correct frozen baseline status and unsupported figures` (2026-10-20). 마스터 가이드·핸드오버 문서 커밋. **펌웨어 빌드 커밋 아님** | 문서 등록 근거로만 사용 |
| Product main 연구 | `0b09938` (11-02), `1e81aa5` (11-02), `ff5e3da` (11-03) | `02` `main` | PDoA 재생/필터·부팅 configure 계측·RAM XTAL trim 연구 커밋 | 성능 수치 미기재. 출하 불변 |
| PDoA 연구 브랜치 | `052857fb` → `2f7365c` → `4cd6af7` | `02` 브랜치 `codex/pdoa-calibration-impl` (**main 조상 아님**, `merge-base --is-ancestor` 실패 확인) | ADC warning 플래그(default-off)·재개 검증 기록·세션 S 측면 명령 실패/복구 기록 | **진행/연구**. 출하 기준선 변경으로 해석 금지 |

### 4. 볼트 문서 연결
- 2026-11-03: 루트 `4a7cacd` 기준 [[UWB_SYSTEM_MASTER_GUIDE]]·[[AI_ENGINEERING_HANDOVER]] 볼트 등록 (문서 동기화. 빌드 tip ≠ `4a7cacd`).
- 2026-11-04 Handover: 원문 [[UWB_STM32_Handover_20261104]](`03_개발/`) · 관제 축약 [[UWB_STM32_인수인계_20261104]](`99_시스템/AI관제/`). 출하 SHA 보존·연구 경로(`052857fb` @ `codex/pdoa-calibration-impl`) 분리 기록.


### 5. MD 자동 문서화 반영 — `RCPT-20261110-1410-UWB-UWB-BASE` (2026-11-10 KST)
- 근거 등급: 작업 기록(작업 인계서) `evidence_level: OBSERVED`(UWB 봇 작성) + MD 읽기 전용 재검증(2026-11-10 14:1x KST). 작업 기록 verdict **PARTIAL** → 완료로 기록하지 않음.
- **지금 (확인된 사실, MD 재검증)**
  - `052857f` (`feat(pdoa): add default-off ADC warning (0x0080) allow flag and 0x08 diagnostic reason bit`, 2026-11-04 17:42 KST) 객체 존재, `codex/pdoa-calibration-impl` 조상, `origin/codex/pdoa-calibration-impl`에 포함.
  - 같은 브랜치 tip은 `b858d92` (로컬 = `ls-remote` 원격 일치). `052857f` 이후 커밋 14개 존재 — 후속 커밋 내용은 UWB 봇 작업이 아니며 미검토 [미확인]. 위 3항 표의 연구 브랜치 행(`4cd6af7`까지)을 이 tip으로 보완.
  - `docs/research/pdoa_adc_warning_flag_R_20261104.md`는 `052857f`에 포함, 이후 `2f7365c`에서 갱신.
  - `uwb-visualization` 미커밋 2파일 `src/pdoa_spatial_view.js`, `stm32_dw3000_uwb_analytics_hub_3page_reality_autoscroll.html`: sha256 작업 기록 값과 일치, `git status` 수정(M) 상태.
  - 루트 `docs/research/UWB_STM32_Handover_20261104.md` (`.gitignore` 대상, 비추적): sha256 일치.
  - 지시 R host unit 결과 파일 `summary.json` 30/30 PASS 확인 (2026-11-04 결과, MD 재실행 아님).
- **작업 기록 기재만 (MD 재실행 안 함) [미확인]**: 출하 구성 빌드 SHA 동일성(58160 B), P세션 정면 60초 재생, `uwb-visualization` npm test 148/148.
- **다음**: `uwb-visualization` 2파일 로컬 커밋 여부 본부장 결정. `run_verification.ps1` Step1의 delivery→visualization 동기화 부작용 재발 방지 검토(작업 기록 기재).
- **막힌 것**: 루트 `NEXT_STEPS.md`는 2026-10-20(`4a7cacd`) 기준 `PDoA tuning | FROZEN` 표기 — 11월 HIL PDoA 작업과의 정합 갱신은 UWB 소유·본부장 승인 사항(MD 미수정). `052857f` push 주체 [미확인].
- 출하 기준선(1항)·출하 태그 변경 없음. 연구 브랜치 진행을 출하 기준선 변경으로 해석하지 않음.

### 6. MD 자동 문서화 반영 — `WORK-20261112-1753-IBO-UWB` (2026-11-12 17:57 KST)
- 근거 등급: Ibo 18:00 루틴 관찰 기록(`evidence_level: OBSERVED`, verdict NONE — 완료 판정 없음) + MD 읽기 전용 재검증(커밋 객체·ancestry, 기준선 문서 본문, 측정 집계 원문, BIN sha256). 작업 기록은 YAML 따옴표 안 역슬래시로 엄격 파싱 실패 → 문자열로 판독.
- **지금 (확인된 사실, MD 재검증)**
  - `02_stm32-dw3000-g474re` 로컬 `main` 신규 커밋 9건 `f727b6e` → `851c87f` → `80d8c15` → `b29f653` → `1766fc5` → `b9ded1e` → `1731f44` → `5159db2` → `9f68d3c`(2026-11-12 08:59~13:30 KST): 모두 객체 존재·`main` 조상·부모 연속. 현재 로컬 HEAD `9f68d3c`. 내용(커밋 제목): KF replay 출력 격자 간격 검증, hold·recovery 중 거리 신선도 보존, 25 Hz 거리 CAN 계약 강제, CAN 거리 수신 참조 파서·통합 안내, RR 부팅 시 저장 설정 유효성 요구, RR 설정 승인 전 CAN 시작 지연, tick 0 유효 거리 보존, 기준선 동결 문서.
  - **push 안 됨**: 원격 `main`(`ls-remote`) = `9e7e91d`, 로컬 `main`이 15커밋 앞섬(작업 기록 `pushed: false`와 일치). 그사이 11-11 커밋 `9000e9f`(25 Hz 실험 레인징·N-앵커 RR 통합)·`5e9cf5f`(KF 간격 분석 시험)는 작업 기록 범위 밖 [작업 기록 미기재].
  - `9f68d3c` = `docs/validation/uwb_ch9_25hz_rr_n1_baseline_20261112.md` 1파일: **CH9 DS-TWR 25 Hz RR N=1 통합 실기 기준선 — 실기 PASS·기준선 동결**(문서 판정). 펌웨어 기준 커밋 `5159db2`(clean). 1TAG(`0027`/COM6, 프리셋 `Product-Release-CH9-25Hz-CAN5Hz-RR`)·1ANCHOR(`0031`/COM5, `0x2001`, `Product-Release-CH9-25Hz-CAN5Hz-1A`). BIN sha256 `EB5581EE…820EA4`(TAG, 59,396 B)·`D71327AC…A3CB17`(ANCHOR, 59,244 B) — MD가 `build/` 파일 해시로 일치 확인.
  - 60초 결과(측정 집계 `C:/HIL/RR_INTEGRATED_5159DB2_20261112_120901/measurement_summary.json` 원문 확인): TAG `DS_OK` 1,500건·25.0 Hz, ANCHOR 유효 거리 1,500건·25.0 Hz, `dt` 중앙값 40 ms·P95 40 ms(39~41 ms), DIAG_HOLD·COMM_LOST·timeout·RF 진단 오류·USB 오류 각 0.
  - PASS 범위(문서 기재): 이 두 보드·이 BIN 조합의 RR N=1 DS-TWR 동작과 UART 관측만. **N=2/3 실기, 실제 CAN 송신 성능, 물리 Wake-up은 제외.**
- **출하 기준선(1항) 변경 아님**: 문서도 정식 출하 기준은 `Product-Release-CH9`(CH9 5 Hz)·`delivery/firmware_product_ch9.bin`이며 위 두 BIN은 25 Hz 실험 기준선이라고 명시. 출하 태그 `v1.0.2-shipping-build-stabilization` 그대로(태그 미변경). 2항 "현재 Product 개발 기준선" HEAD는 `ff5e3da`에서 `9f68d3c`(로컬, 미push)로 이동.
- **다음**: N=2/3 실기·실제 CAN 송신 성능·물리 Wake-up 검증, 로컬 15커밋 push 여부(저장소 소유·본부장 결정). 메인보드(`botbox-stm32`) 쪽 25 Hz 거리 CAN 수신 연동은 별도.
- **막힌 것**: 이 커밋들의 작성 주체·시험(빌드·호스트 시험) 원문은 작업 기록에 없음 [미확인]. 루트 `NEXT_STEPS.md`·STATUS 정합 갱신은 UWB 소유(MD 미수정).


### 7. MD 자동 문서화 반영 — `WORK-20261116-1525`~`1730` (2026-11-16 17:37 KST)
- 근거: UWB 봇 작업 기록 17건(시간순) + MD 읽기 전용 재검증. 후속 대기로 대체된 `1615`(PF5 대기)·`1622`(PF6 대기)는 superseded. NEXT_STEPS.md·STATUS는 미수정. 미push 커밋은 로컬만.
- **판정 (1548, VERIFIED, 이민혁 15:48; 1555에서 정리 승인 재확인)**: 25Hz 측정/CAN 5Hz 실험 빌드와 거리 성능 개선은 보류 유지. 개발 목표는 (1) PDoA+TWR 결합 (2) 가림·반사 때 추종 방향이 튀는 문제 (3) 결합 로직 모듈화. TWR 거리는 방향 신뢰도 평가에만 쓰고, 거리 정확도·측정 주기 상향은 독립 목표로 추진하지 않음. Product/Shipping 기준선과 보호 브랜치는 변경하지 않음. hold 한도 255 변경은 증거 저장 후 폐기(`C:\HIL\HOLD_LIMIT_EVIDENCE_20261116`, sha256 3건 MD 일치, 02 clean·delivery 불변 기재).
- **지금 (확인된 사실)**
  - `02_stm32-dw3000-g474re` 현재 체크아웃·로컬 `main` tip = `a5400ef`(부모 `9f68d3c`, 2026-11-12 18:01, `fix(uwb): validate stored CRC before role recovery`). **로컬만**: 원격 `main`(`ls-remote`) = `9e7e91d`, `codex/hold-window-25hz` 원격 브랜치 없음. 출하 기준선(1항)·출하 태그 변경 아님.
  - 현재 `delivery/firmware_product_ch9.bin` sha256 `C96F7EF9E0B8BBB4C9226F06DC1B2EBC91A6B9DE0F1B776A044ADB2CA9BBE2D5`(58,160 B, 1545·1745·MD 재해시 일치). 1항 현행 해시를 이 값으로 갱신(1745). 이전 기재 `615EEC24…`(56,108 B)는 2026-10-02 이력. 출하 태그는 변경하지 않음. 02 `docs/task.md` 236·253행에 이전 해시가 남아 있음(저장소 미수정).
  - 정리(PF4, 1605, REPORTED): 병합 완료 로컬 브랜치 5개만 삭제. A(캐시·빈 폴더·build)는 실행 환경 정책 차단, experiment 3개는 미병합으로 건너뜀, worktree 5개·아카이브 태그는 보존/미생성, D 보류. 원인은 PF5(1620, REPORTED)에서 확인했고, 1622 지시로 남은 정리는 현 상태로 둠.
- **결합·가림 기존 기록 (PF6~PF8, REPORTED, MD 원문 재독 없음)**
  - PF6: `codex/fusion-offline-design`에 가림·반사 방향 튐의 명시 기록이 검색되지 않음. 결합 설계는 거리(5Hz 필터) 중심, main 코드 반영 없음(작업 기록).
  - PF7: AH2는 ip_pwr_mean 등 롤링 통계로 가림 분류(BA 약 0.76~0.83 기재). main의 `nlos_score`/`los_conf`와 매핑은 PF8.
  - PF8: main NLOS는 단일 프레임 고정 임계, AH2의 롤링·페어별 학습 임계와 다름. `los_conf`는 KF R·UART·품질 HOLD에 사용. PDoA 방향 경로 전달 여부는 [미확인]. AJ0(2026-09-10) 'PDoA 단독 조향 권한 NO-GO'와의 관계(결합이 그 결정 안인지)는 결정권자 확인이 남아 있음.
- **모듈화 명세-코드 정합 (PF9·PF10 + 본부장 판정(UWB 봇 전달) 17:32)**
  - 방향 enum 일치·0x240 현재 동작(default OFF, 250ms·새 결과만, 최대 4 Hz)은 [[UWB모듈화_허브]] 5절 및 명세 v0.11 md 비고에 반영. `botbox-stm32` `d0677a6`는 **로컬만**(원격 `main` `321ccc1`과 분기). 코드 변경 없음.
- **결정권자 결정 (1740, UWB 봇 전달, 2026-11-16 17:35)**: 2026-09-10 'PDoA 단독 조향 권한 PRODUCT NO-GO'를 다시 연다. PDoA 단독 좌우 판정 고도화를 시도하고, 안 되면 포기한다. 이전 목표 판정 중 'PDoA 단독 LR 경로는 택하지 않음'(1530·1548 취지)은 이 결정으로 대체. 기준점 `codex/pdoa-calibration-impl` `b858d92`(2026-11-06, AF, 부모 `80c179b`). MD 재검증: 객체 존재, 원격 같은 브랜치 tip과 일치(1745에서 기록 `pushed:true`로 정정. push 시점·주체 [미확인]. 원격 `main`에는 없음). 작업 기록 문서 2개 blob 존재, `C:\HIL\PDOA_CAL_AF`·`C:\HIL\PDOA_CAL_M\worktree` 존재. 출하 delivery sha256 `C96F7EF9…BE2D5` 유지(MD 재확인). AF 수치·게이트 기본값·SOFTWARE VERIFIED는 작업 기록 기재, MD 원문 재독 없음. 남은 항목(로봇 장착 후 부호 재확인 등)은 물리 조건 필요. 다음은 PF11(LR 코드·설계 정합, 출력 연결 경로, 읽기 전용).
- **PF11 (1750, REPORTED/PARTIAL, MD가 `b858d92` 소스·문서 재열람)**: 작업 트리 `C:\HIL\PDOA_CAL_M\worktree`는 `b858d92`·clean. 기록의 'main보다 20커밋 앞'은 로컬 `main`(`a5400ef`) 기준(20앞·12뒤, 분기). 원격 `main`(`9e7e91d`) 기준으로는 24앞·0뒤. `product_pdoa_lr.c`는 5표본 원형 평균, deviation=`sign×wrap(avg−φ0)`, 20° 초과 LEFT, −20° 미만 RIGHT, `|d|<15°` CENTER, 1000ms 초과 UNKNOWN. 출력은 STS diagnostic UART 문자열에만 부가(`printf`/`hr_emit`). `product_pdoa_can` 패킷(위상·거리·품질·시퀀스)에 LR 상태 없음. stabilizer DIR 텔레메트리와는 별개 경로. `pdoa_lcr_direction_classifier_v1.md` 본문은 3점 보정·10도 마진·7 FIFO 중 5일치·R≥0.50과 대체로 일치하나, 2026-10-28 머리글에 '현재 구현의 기준 문서가 아님'이 있음. 현재 코드는 `pdoa_left_right_result_20261105.md` 7절 계획(짧은 평균, φ0 비교, 히스테리시스, 부호 설정값)을 따른 X 구현으로 보임. 이번 고도화 기준을 X/AF로 본다는 것은 UWB 판단(결정권자 확인 필요 시 정정). v1 작성일과 10-02 종료 문서 '3-Point Calibration / CLOSED' 항의 대응은 [미확인] 유지(종료 문서에는 별도로 Standalone L/C/R NO-GO 항도 있음).
- **결정권자 결정 (1755, UWB 봇 전달, 2026-11-16 17:47)**: PDoA LR 실물 확인은 (1) 앵커 고정·태그 이동으로 방향 영향 확인, (2) 로봇 장착 후 부호 재확인 순. 보드는 AA~AE 배정을 그대로 쓴다. AD/AE 기록·세션: 앵커 COM5, ST-Link `0031001F4142501820353451`, ANCHOR 0x2001, PAN 0x2001, DS, 목록 0x2001/0x2002/0x2003, cfg `8e66fca5…16da`, Page 126 `d0ff1b29…c5b8`. 태그 COM6, short_addr 0x1001(`tag_0x1001_0027.jsonl`). 세션 `ports.json`/`preflight_ports.json`에 태그 ST-Link 전체 시리얼 `0027000D4142500220353451`이 있음(기록은 접미 0027만 확인·[미확인]이었음). cfg `993430e0…d08b`, Page 126 `71acb5c9…8074`. AE 종료 후 두 보드 Formal Shipping `C96F7EF9…`(58,160 B) 복구, cfg·Page 126은 시험 전 파일과 동일(MD가 `restoration.json` 및 바이너리 재해시). AE 연구 이미지 `ad28845`(`b858d92`의 조상, 2026-11-05): 앵커 83,024 B `c2dbf72a…`, 태그 79,772 B `7b2bac0b…`, LR `s=+1` — `builds.json` 및 해당 바이너리 재해시 일치. AF 이후 기본 `PRODUCT_PDOA_LR_SIGN`은 −1(`product_pdoa_lr.h`). 현재 COM 유지·11-06 이후 재기록 여부는 [미확인]. 다음은 PF12(현재 연결 vs 이전 식별, 읽기 전용·SWD).
- **PF12·PF13 (1800·1805, UWB 전달, REPORTED)**: PF12(1800, verdict=DONE)에서 COM5=ANCHOR 0x2001, COM6=TAG 0x1001, 둘 다 출하 이미지(출하 sha256 c96f7ef9…)임을 작업 기록이 보고. PF13(1805, verdict=**BLOCKED**): 연구 이미지(`b858d92`, 원격 `codex/pdoa-calibration-impl` tip 일치·MD 확인)로 앵커 고정·태그 이동 세션을 시도했으나 중심 캡처가 HIGH_CIRCULAR_VARIANCE로 실패(accepted=32, attempts=52, capture=0)해 5·6단계(자세별 기록·집계)는 미실행. 두 보드는 출하 이미지로 복구됨(펌웨어·cfg·Page126 SHA 사전 보관값 일치 보고, MD는 보드 상태 직접 확인 못함). 품질 기준(PDOA_PHYS_MIN_R_MILLI 966)은 낮추지 않음. [미확인] 실패 캡처의 원형 σ, 책상 반사·태그 파지 영향 분리. 작업 기록 `C:\HIL\PDOA_CAL_AG` 경로 존재는 MD 확인.
- **PF14~PF17 (1000, REPORTED, verdict=BLOCKED)**: 세션 `C:\HIL\PDOA_CAL_AG\SESSION_20261117_{0838,0850,0906}` 존재(MD 경로 확인). PF14 오프라인 σ는 작업 기록 기재(중심 구간 σ 79.42°, R×1000 382.61; Y 8.20°/989.80, AE 14.03°/970.46). PF14-재개 ABORTED(COM6 OutputLost, center 송신 0회, 출하 복구 restored=true 기재). PF14-재개2 PARTIAL(center OK phi0=25635 σ8.41°, front1 CENTER 100%, tag_ccw 대기 중 COM5 무출력 3초 감시로 중단, 복구 PASS 기재). PF15 PARTIAL(center OK phi0=-60828 σ11.65°, 5자세 50/50 기록, LR 전부 UNKNOWN, 복구 PASS 기재). 실물 위상(PF15, 기준값 소실 후라 위상만 유효 기재): 앵커 고정·태그 회전만으로 front1 대비 +12~+60° 이동, tag_return1 +60.04°로 원위치 미복귀 — AF 위험 기록과 같은 방향(작업 기록). 무출력 구간 원인은 [미확인](자세 전환 중 링크 끊김으로 추정, 태그는 T행 계속 출력 기재).
  - PF16/PF17 원인(MD가 `b858d92` 소스 재열람으로 경로 확인): `main.c:10361` `ANCHOR_LINK_TIMEOUT_MS`(5000 ms) 후 `:10366` `#if PRODUCT_EXPERIMENTAL_PDOA_PROBE`에서 `product_pdoa_stabilizer_reset` → `stabilizer_init` → `product_pdoa_physical_init`의 `memset`으로 RAM 물리 보정(φ0) 소실 가능. 기본/출하 `PRODUCT_EXPERIMENTAL_PDOA_PROBE`는 0이라 이 경로는 컴파일되지 않음. 무출력 9건·#3에서 state 1→0 등 세션 수치는 REPORTED.
- **이민혁 판정 (UWB 봇 전달, 2026-11-17 09:58)**: 2번 — center 직후 save로 NVM 기준 사용, 코드 수정 없음, 이번 세션 한정으로 save 허용, 출하 복구 때 Page 126 원복(`d0ff1b29…` 일치 필수 기재).
- **수집 보드 연계 인터페이스 검토 (0946, CODE-READ, 패킷·ID·주기는 제안·미확정, MD가 02 트리 읽기 전용 재검증)**: 기록 `WORK-20261120-0946-UWB-UWB-BASE`(46,636 B, sha256 `7F5CB770959264F4EB857BCD4F329D66701AD3D2CD69E6F8F70984B1C0BBF450` 일치). 코드·빌드·플래시·커밋 없음(작업 기록). 기준선 `fde8d4f77f7cf2ff7b55df2901954cbcf378962c`(부모 `1357de74…`, 2026-10-29 08:54 KST, origin/main `9e7e91d`의 부모). 참고 `a5400ef78cc3f110adec2b8be69dbf3379cb921d`는 로컬 `main`·`codex/hold-window-25hz` tip(**로컬만**). `b858d921ce7a603b0985a95ec56037ccddf77f24`는 원격 `codex/pdoa-calibration-impl` tip. uwb-visualization `0fd4030`은 이번 PC에서 저장소 경로를 찾지 못해 미재검증.
- **출하 CAN 현황 (fde8d4f, MD 소스 확인)**: PDoA V2(`0x211–0x213`)는 `PRODUCT_PDOA_CAN_ENABLE`가 `main.h` 기본 0이라 꺼짐. 송신은 레거시 거리 `0x200+(AID&0x0F)` DLC 4. `product_pdoa_can.h`는 같은 매크로 기본 1(M8, 헤더 불일치·코드 미수정). 0x240은 세 트리 Core에 없고 문서(`UWB_MODULAR_INTERFACE_SPEC_v0.6.md` 등)만 있음 — IF-1 `UWB_RESULT_A`는 F767/수집 역할(모듈화 허브 §5와 정합). F767 비트 배치·실제 주기·CAN3 큐는 작업 기록도 소스 미확인(§9). MD가 이전에 botbox-stm32 `d0677a6`에서 확인한 동작(default OFF, 250 ms, 새 결과만, 최대 4 Hz)과 모순 없음. 출하 CH9 빌드(`CMakePresets` `UWB_RF_CHANNEL=9`, 파이프라인·128Hz 실험 플래그 소스 기본 0)에서 `TAG_RANGING_RATE_HZ=5U`. 실제 버스 주기·부하 실측은 없음. CMake 미지정 기본은 채널 5·`TAG_RANGING_RATE_HZ=4U`. 작업 기록 §9-2는 아카이브에 빌드 정본이 없다고 했으나, 02 `fde8d4f` 저장소에는 `CMakeLists.txt`·`CMakePresets.json`이 있다.
- **제안(미확정, BBX 합의 전 채택 아님)**: IF-0 신규 `0x220+AID` 원시 관측(사건 기준), `0x230+AID` 보정 상태(1 Hz+변경 즉시). V2를 V3로 올리지 않음(작업 기록: F767이 version≠2 거부). IF-1은 0x240 배치 유지, 신규 `0x242` `UWB_RESULT_C`에 LR/track/flags 등(LR 열거 재매핑 필요: 펌웨어 CENTER=0…UNKNOWN=3 vs 제안 UNKNOWN=0). 0x240 direction은 0으로 두고 LR은 0x242만(제안). ID `0x220–0x22F`·`0x230–0x23F`·`0x242`는 세 트리·spec02 표 기준 충돌 없음(작업 기록; MD는 spec02 PDF·F767 소스는 이번 미재검증). IF-4 중계 규칙(0x240·0x250만)에 0x242를 넣으려면 규칙 개정 필요(제안). 25 Hz 부하 수치(1앵커 20.1 kbps 8.0%, 3앵커 44.7 kbps 17.9% 등)는 작업 기록 계산·[추정], MD 미재계산. 25 Hz는 보류 유지. §8은 보류 해제 시 최소 항목이지 착수 제안이 아님. PDoA 단독 LR은 사전 기준 3번·결론 미정, 태그 자세 고정+실제 좌우 이동 시험은 아직 없음(작업 기록).
- **사용자·BBX 결정 필요**: (1) M2 0x240 status 비트, M4 seq(고정주기 vs 새 결과), M5 4 Hz vs 5 Hz. (2) IF-0 `0x220`/`0x230` 배치 채택 여부. (3) `0x242` 배치·열거·타임아웃, IF-4 중계 포함 여부. (4) 0x240 direction과 LR 관계(기록 제안: 0x240=0, LR은 0x242만). (5) 모듈화 허브 IF-4 USB-CDC 우선(기획)은 기존과 같이 사용자 결정 대기 — 이번 해당 항목 미수정. POLL vs FINAL 송신 시점, STS q 상한은 미확인. DS 모드 태그가 같은 CAN에 붙으면 ID 충돌 가능(작업 기록 §9-3, 미확인).
- **IF-0 연구 펌웨어 (1055, OBSERVED, 연구용·미채택, MD가 커밋·산출물 재검증)**: 기록 `WORK-20261120-1055-UWB-UWB-BASE`(2,004 B, sha256 `6B14CE70E3D30C41F2C4FCB100DE7B2B1347D6CC8DD3EFDF4BF9B314D6992AC7` 일치). 본부장 판정(UWB 봇 전달, 2026-11-20 10:30): BotBox+에서 PDoA+TWR 단일 앵커 추종 가능성 확인, DRAFT v2 보존, v3·v0.12 보류, 연구 커밋·일반 push 승인, 플래시는 Codex와 별도 협의. **출하 기준선과 25 Hz 보류 결정을 해제하지 않음.** 브랜치 `codex/if0-pdoa-obs-25hz`(기반 `b858d92`), 워크트리 `C:\HIL\IF0_PDOA_OBS_20261120\02_stm32-dw3000-g474re`.
  - `c3c67fd`(부모 `b858d92`, 2026-11-20 10:45:53 KST): 25 Hz 연구 이미지 `8CCEFF03…5150` 83,172 B 소스 보존(해당 bin 해시 일치).
  - `a7a2467`(부모 `c3c67fd`, 2026-11-20 10:54:37 KST): IF-0 구현. `PRODUCT_EXPERIMENTAL_PDOA_IF0_CAN` 기본 0(`main.c:125`, `0e44bc4`에서도 동일). 이미지 `build\if0_25hz_anchor_a7a2467\stm32-dw3000-g474re-ioc-shell.bin` 84,316 B, sha256 `2DFE65AF3688247EA9B64709FEECEFCD3475446393D8DF279598AFE395E03895` 일치. 출하 Product-Release-CH9 재빌드 `C96F7EF9…E2D5` 58,160 B 동일(워크트리 `shipping_check_ch9` 및 02 `delivery\firmware_product_ch9.bin`).
  - 코드 ID는 `0x223+(AID&0x0F)` OBS / `0x233+(AID&0x0F)` CAL. 기록의 `0x224`/`0x234`는 AID=1일 때. 0946 제안 `0x220+AID`/`0x230+AID`와 다름. **연구 구현이며 제품 채택 아님.**
  - 1055 시점 플래시 안 함(작업 기록). 호스트 시험 4구성 PASS·회귀 3종 exit 0은 **REPORTED**(MD 미재실행). 25 Hz 태그 빌드 미실행(작업 기록). 부하 25 Hz 최악 5885 bps(2.35%)는 작업 기록 계산·[추정], MD 미재계산.
  - 기록은 원격 head를 `a7a2467`로 기재했으나, MD `ls-remote`(2026-11-20 17:01 KST) 기준 원격 `codex/if0-pdoa-obs-25hz` tip은 `5f4204b`(13:07:42 KST, IF-0 연구 앵커 CAN 500 kbps). 로컬 tip `0e44bc4`(16:47:13 KST, 링크 상실 시 센터 보정 유지, 부모 `5f4204b`)는 **로컬만**(origin 대비 ahead 1). 중간 `db1ae2b`(11:17:53 KST, 실보드 CAN 검증 준비) 존재. 500 kbps 변경이 HUB 출력 포트 Classic 500k 요건 충족인지는 [미확인](DRIFT-1659).
  - IF0 계약서 sha: 기록의 `E88C687C…`는 불일치. `a7a2467` 트리 문서는 `B3138785…`(12,800 B). `5f4204b`/`0e44bc4` 트리와 프로젝트 사본은 `F0710F1F…`(13,784 B)로 서로 일치.
- **t66u 인계 점검 (1008, code-read+file-evidence, 읽기 전용, 연구용·미채택, MD 재검증)**: 기록 `WORK-20261123-1008-UWB-UWB-BASE`(10,396 B, sha256 `C0C021B5066F939886F9A3C0586AD9032636C7C4D7108E61CC303BAAFDACD13F` 일치). 코드·빌드·플래시·커밋 없음(작업 기록). **출하 기준선·25 Hz 보류는 해제하지 않음.**
  - IF-0 워크트리 `C:\HIL\IF0_PDOA_OBS_20261120\02_stm32-dw3000-g474re` HEAD=`0e44bc4`, clean, origin 대비 0/0. MD `ls-remote`(2026-11-23 17:54 KST) 원격 `codex/if0-pdoa-obs-25hz` tip=`0e44bc40e09f60a87f24105a4303ecd4e40fbff4` — 11/20에 로컬만이던 커밋이 원격에 반영됨. 이미지 `build\if0_25hz_anchor_cal_preserve_0e44bc4\…bin` 84,520 B, sha256 `60409115600A51E8B9F058286445A22236D030B792CC27DAD80060F9350DDAB8` 일치. 출하 `C96F7EF9…E2D5` 58,160 B 불변. 02 본트리 는 `codex/hold-window-25hz` `a5400ef`(로컬만) 유지.
  - 실보드 PASS 센터 영속성(`C:\HIL\PDOA_ANCHOR_CAL_PRESERVE_20261123_093529`, MD가 JSON·PASS 문서 확인): `verification.json` `app_sha`=`60409115…`, page126/cfg 일치. `power_cycle_verification.json` `page126_and_cfg_unchanged_after_both=true`. TAG 컷 gap 85,044.2 ms·첫 D 2026-11-23 09:42:17.662 KST(JSON `00:42:17.662Z`)·V3 67.2 ms, ANCHOR 컷 52,107.6 ms·after_tick 286·09:43:53.002 KST·525.4 ms, 복귀 센터 35,176 m°. precheck는 적용 전 `5f4204b`(app `f6a23e31…`), φ0=35176, gen=1, `physical_sign=0`, COM5, ANCHOR 0x2001, ST-Link `0031001F4142501820353451`.
  - **주의(MD가 `recording.jsonl` 60354–60538행 재확인, 11/24 표기 정정)**: PASS 이후 같은 기록, 09:51:53–09:51:55 KST에 `op=center`→`capture`→`save result=OK`. **세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인.** 실행 주체는 기록에 없음. UWB는 하드웨어 접근 금지(Codex 시험 충돌 방지)로 재조회·복원하지 않음. 재캡처 의도 여부는 본부장 확인 대기(UWB 전달).
  - PDoA 24.59 Hz는 작업 기록 [사용자](파일 근거 미확인). 실제 CAN 25 Hz는 PASS 문서도 미검증.
  - `uwb-visualization`(개인 레거시, `MinHyeok-lee1/uwb-visualization`): 1008 시점 e1 HEAD `4d45a87349971cbb3c8262295e97c4790a2492f2`는 객체 존재(2026-11-20 16:47:39 KST, 부모 `f1a5e23`). MD `ls-remote` 17:54 기준 원격 `codex/uwb-embedded-e1` tip은 이후 `289b4c7`(1800). `main` 워크트리 `0fd4030`=origin, dirty/미추적 다수(미터치). 회사 계정 저장소는 없음(위치표와 일치).
  - 코드 검토 요지(작업 기록, MD는 소스 전수 재검증 아님): TAG Standby는 연구 빌드 설정으로 출하 경로를 켤 수 있다는 분석(미구현). 링크 상실 시 φ0 유지는 IF-0 연구 빌드에서만 분리. TAG SN 재시작 시 수신측 폐기 위험. 0x244 연동 빈틈(CAL LR_SIGN≠3, RESTARTED, obs_age/rf_age·sn/seq). 계약 줄 번호 어긋남. `NEXT_STEPS.md`는 11/20 연구 범위 미반영 — **MD 미수정**.
  - `현재_기준선.md`의 IF-0 원격 tip `5f4204b`는 이 조회로 `0e44bc4`로 이동. 금요 DRIFT가 아니라 기준선 문서는 **미수정**(보고만).
- **Ibo 18:00 관찰 (1800, OBSERVED, verdict 없음)**: `uwb-visualization-e1` 커밋 3건 존재하고 원격 tip과 일치(Ibo는 pushed unknown, MD `ls-remote`로 **원격 반영 확인**): `101138a`(11/23 14:46, PDoA 멀티패스 연구 종료·실차 인계 기록) → `d03df09`(16:35, Shadow 순번 공백 후 자동 복구) → `289b4c759de6f4d3b5ba93e84fac04e92e635a90`(16:55:59, Action Chunk 독립 연구 이미지, 당시 원격·로컬 tip; 커밋 객체 확인, **내용 [미확인](UWB)**). 워크트리에 추가 미커밋(`embedded/uwb_action_research` 등)과 `uwb_core.tar` 미추적 — 미터치. HIL `C:\HIL\PDOA_M3_TDOA_20261123_153018\src`는 detached `0e44bc4`, 미커밋(`CMakeLists.txt`, `main.c`, `product_pdoa_poll_tdoa.*`) — **소스 미터치**, 관찰만.
- **Ibo 18:00 관찰 (2026-11-24 1800, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261124-1800-IBO-UWB`(4,331 B, sha256 `C6CEF9A8641B197EAEA175F699C8EAABA95A3139486100FDF76705A31B3DD6A5` 일치). 본문은 「오늘(KST) 새 커밋 관측 기록(완료 판정 없음).」뿐. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 02 원본은 개인 `MinHyeok-lee1/stm32-dw3000-g474re`(위치표와 동일, MD `ls-remote` 2026-11-24 17:49 KST).
  - 출하 `origin/main`은 여전히 `9e7e91d`.
  - 새 브랜치 `codex/product-25hz-acceptance` 원격 tip=`1e4463d9187a824e9f601b6841ef5ecc42c661e7`(17:48:26 KST, 거리 이중 추적·거리·분산 인계 연구). 체인 `b47b02c`(16:45, 호스트 비교 재생)→`10af314`(16:53, 시간축 합의·격리 C)→`2935e72`(17:38, MCU 후보 성능 평가 재생)→`1e4463d`. 워크트리 `C:\HIL\PRODUCT_25HZ_C\worktree` HEAD=`1e4463d`, clean. **불일치**: Ibo는 `1e4463d`를 `pushed: false`로 기재(로컬 upstream 미설정). MD `ls-remote` 원격 브랜치 tip이 동일 SHA → **원격 반영됨**. 이 브랜치는 출하 `9e7e91d`의 자손이 아님(공통 조상 `fde8d4f`, 분기 `014e098` 11/03 수락 gate).
  - `codex/if0-pdoa-obs-25hz` 원격 tip은 `0e44bc4`에서 `156a2780b6a2aebf8f0c653717229a1f330c58bb`(11/24 10:12:13 KST, ANCHOR RESP 마감 기준선 SRAM 계측, 부모 `0e44bc4`)로 이동. `현재_기준선.md`는 금요 DRIFT가 아니라 **미수정**(보고만).
  - 같은 IF0 워크트리(`C:\HIL\IF0_PDOA_OBS_20261120\02_stm32-dw3000-g474re`)는 `codex/anchor-pdoa-live-shadow`로 전환, HEAD=`43b4e6e7c67d88b3a93fcf57975d0e80fdbd021f`=원격 tip, clean, origin 대비 0/0. `0e44bc4`→`156a278`→…→`43b4e6e`(17:06:36, 거리 추정 V2 실시간 Shadow 계측) 오늘 12커밋 모두 객체 존재·원격 tip의 조상, Ibo `pushed: true`와 일치. 연구용·미채택. 02 본트리는 `codex/hold-window-25hz` `a5400ef`(로컬만, 원격 refs 없음) 유지.
  - `uwb-visualization-e1`(개인): 원격 tip `01c53cae0adb46e3a61ffad88f0ba5053a393f91`(17:26:56, MCU 거리 후보 성능 평가 화면). 11/23 tip `289b4c7`의 자손, 오늘 12커밋 모두 존재·원격 반영(Ibo `pushed: true` 일치). 워크트리 HEAD=`01c53ca`, 미추적 `__pycache__`·`uwb_core.tar`만(미터치). `main` `0fd4030`=origin, dirty/미추적 다수(미터치). **커밋 객체·메시지 확인, 내용(코드)은 UWB [미확인] — `289b4c7` 포함 유지.**
- **Ibo 18:00 관찰 (2026-11-25 1800, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261125-1800-IBO-UWB`(593 B, sha256 `F27E8E03CBF4679F02CEE99687B5C291A7D25F0D46D201F45A53E663D9BE4CF1` 일치, LF). YAML만 있고 본문 없음. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 02 원본은 개인 `MinHyeok-lee1/stm32-dw3000-g474re`(MD `ls-remote` 2026-11-25 17:57 KST).
  - 출하 `origin/main`은 여전히 `9e7e91d`. `codex/if0-pdoa-obs-25hz` 원격 tip은 여전히 `156a278`. 02 본트리 `codex/hold-window-25hz` `a5400ef`(로컬만, 원격 refs 없음) 유지. `현재_기준선.md` 미수정.
  - `codex/anchor-pdoa-live-shadow`: 워크트리 `C:\HIL\IF0_PDOA_OBS_20261120\02_stm32-dw3000-g474re` HEAD=`4bdc16b33e3bb3dba547777bb55b1b5ff6d1e0fa`(17:16:11 KST, ANCHOR 추종 판단 비교 Shadow 추가), clean, origin 대비 0/0. 원격 tip 동일. Ibo는 `pushed: unknown` → MD **원격 반영 확인**. 어제 tip `43b4e6e`의 자손, 이후 6커밋(`680d028` 11/24 17:57 IDE V3 → `92f5ef9` V4-S/V4-M → `b36bbd7` 인계 속도 유효성 → `3131983` 수집 지연 계측 → `a7ff17b` V4-S 독립 검증 빌드 → `4bdc16b`).
  - `codex/product-25hz-acceptance`: 워크트리 `C:\HIL\PRODUCT_25HZ_C\worktree` HEAD=`9b4150e5aa3621d9f01634feb36ae32532cd8944`(09:43:15 KST, 커밋 메시지 `docs: UWB 연구 자산 및 개발 기준선 확정`), clean, 로컬 upstream 미설정. 원격 tip 동일. Ibo는 `pushed: unknown` → MD **원격 반영 확인**. 어제 tip `1e4463d`의 자손, 이후 7커밋(`35f3388` 11/24 18:06 상대속도·예측 비교 → `6cfb1c5` 관측 품질·불확실성 → `1cb2c65` 연구 기준선·다중 앵커 준비 기록 → `242d2b6` 다중 앵커 좌표·시차 재생 → `01999e0` 시공간 융합·HUB 시차 → `93991f3` 비동기 추정·격리 EKF → `9b4150e`). **커밋 제목의 「기준선 확정」은 연구 브랜치 문서 커밋 메시지일 뿐**, 출하 기준선·볼트 `현재_기준선.md` 변경이 아니며 본부장 판단도 아님. 이 브랜치는 출하 `9e7e91d`의 자손이 아님(공통 조상 `fde8d4f`).
- **Ibo 18:00 관찰 (2026-11-26 1800, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261126-1800-IBO-UWB`(764 B, sha256 `2585F290BB8C85B17F5823DA2D43B0D7DEFBFDBDF227B1D3C568C2A6C44827CB` 일치, CRLF). YAML만 있고 본문 없음. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치·워크트리 관측만(미채택). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 02 원본은 개인 `MinHyeok-lee1/stm32-dw3000-g474re`, viz는 개인 `MinHyeok-lee1/uwb-visualization`(MD `ls-remote` 2026-11-26 17:55 KST).
  - 출하 `origin/main`은 여전히 `9e7e91d`. `codex/if0-pdoa-obs-25hz` tip은 여전히 `156a278`. `codex/product-25hz-acceptance` tip은 여전히 `9b4150e`. 02 본트리 `codex/hold-window-25hz` `a5400ef`(로컬만, 원격 refs 없음) 유지. `현재_기준선.md`는 목요일·금요 DRIFT가 아니라 **미수정**(보고만: shadow 원격 tip 이동).
  - `a1ee3191f02892da3ac1f4a003414d352501e9ef`(09:34:07 KST, 추종 Shadow에 방향 비교 후보 두 종 추가, 부모 `4bdc16b`). Ibo는 워크트리 `C:\HIL\FOLLOWING_DUAL_FRAME_20261126\anchor`, branch `HEAD`, `pushed: unknown`. MD: detached HEAD=`a1ee319`, **워크트리 dirty**(수정 11·미추적 4, 소스 미터치). 동일 SHA는 원격 `codex/anchor-pdoa-live-shadow` tip(IF0 워크트리도 이 tip) → Ibo unknown이나 **shadow 브랜치로는 원격 반영 확인**. 어제 tip `4bdc16b`의 자식 1커밋.
  - `24a891a1154f5a541235ae6b7049986a7f841c43`(15:07:36 KST, ANCHOR 공통 CAN SOF 및 RF 시각 연결). 워크트리 `C:\HIL\FOLLOWING_PHASE7_ANCHOR_20261126`, 브랜치 `codex/following-can-sync-anchor`, clean, 로컬 upstream 미설정. 체인 `a1ee319`→`8eb0757`(14:31, 격리 연구 전송)→`210e385`(14:51, CAN 연구 전송·시계 관측)→`24a891a`. Ibo `pushed: unknown`. MD `ls-remote`에 해당 브랜치/SHA refs 없음 → **로컬만**.
  - `0a226f056ab0fdcd4bf6d421c6c3134da1ba70ca`(14:16:07 KST, UWB 통합 추종 연구 시각화 추가, 부모 `01c53ca`). 워크트리 `C:\HIL\UWB_VIS_PHASE6_20261126`, 브랜치 `codex/following-research-visualization`, clean, upstream 미설정. Ibo `pushed: unknown`. MD `ls-remote`는 `main` `0fd4030`·`codex/uwb-embedded-e1` `01c53ca`만 있고 해당 브랜치 없음 → **로컬만**. 커밋 객체·메시지 확인, 내용(코드)은 [미확인](UWB, `289b4c7` 포함 유지).
- **Ibo 18:00 관찰 (2026-11-27 1800, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261127-1800-IBO-UWB`(824 B, sha256 `ECB01BB7AA30E6EA730B58A439D3353F95920E8C484E841C89948FFF3777330C` 일치, LF). YAML만 있고 본문 없음. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치·워크트리 관측만(미채택). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 금요일이나 미처리 DRIFT 파일은 없음(`DRIFT-20261120-1659`만 있고 이미 applied) → `현재_기준선.md`는 **미수정**(금요 DRIFT 미도착). 02 원본은 개인 `MinHyeok-lee1/stm32-dw3000-g474re`, viz는 개인 `MinHyeok-lee1/uwb-visualization`(MD `ls-remote` 2026-11-27 17:50 KST).
  - 출하 `origin/main`은 여전히 `9e7e91d`. `codex/if0-pdoa-obs-25hz` tip은 여전히 `156a278`. `codex/anchor-pdoa-live-shadow` tip은 여전히 `a1ee319`. `codex/product-25hz-acceptance` tip은 여전히 `9b4150e`. `codex/following-can-sync-anchor`는 원격 refs 없음(로컬만 유지).
  - `d2af3e558f7f3c7cd096875119f0f54d9494566c`(08:56:02 KST, P1 비블로킹 UWB 원시 관측 바이너리 송신, 부모 `bc7bf60` 08:55 통합 PDoA 연구 기준 보존). 워크트리 `C:\HIL\UWB_RAW_P1_20261127\anchor`, 브랜치 `codex/uwb-raw-binary-p1`, clean, upstream 미설정. Ibo `pushed: true (origin/codex/uwb-acquisition-p2p3 contains)` → MD **확인**: `d2af3e5`는 원격 tip `412e128`의 조상. 브랜치 이름 `codex/uwb-raw-binary-p1` 자체는 원격 refs 없음. 어제 shadow tip `a1ee319`의 자손.
  - `412e128ef7d1fee41b38a2edfcd395b7e4333ebd`(10:40:27 KST, isolated UWB install-mode discovery). 워크트리 `C:\HIL\UWB_ACQUISITION_20261127\anchor`, 브랜치 `codex/uwb-acquisition-p2p3`, clean, upstream 미설정. Ibo `pushed: true (origin/codex/uwb-acquisition-p2p3)` → MD `ls-remote` 원격 tip 동일, **원격 반영 확인**. `a1ee319` 이후 10커밋(`bc7bf60`→`d2af3e5`→`2ecd849` 관측 ABI·수집 엔진 → `55f95f7` 인식·행동 계획 → `0a2d9ea` 런타임 설정 → `639084a` 복수 PDoA 공간 관측 → `deb794a` 공간 합성 평가 → `a9bdc4f` P2 타임스탬프·진단 → `fce33b8` 읽기 전용 장치 관리 → `412e128`).
  - `8688bc2ee01da763651b5a70ef3e18da02203fa5`(17:36:33 KST, UWB Studio 작업 흐름과 단일 앵커 3D 표시 개선, 부모 `ffd92ba`). 워크트리 `C:\HIL\FOLLOWING_UNIFIED_20261126\visualization`, 브랜치 `codex/pdoa-unified-research`, **dirty**(수정 8·미추적 8, 소스 미터치), upstream 미설정. Ibo `pushed: unknown`. MD `ls-remote`는 `main` `0fd4030`·`codex/uwb-embedded-e1` `01c53ca`만 있고 해당 브랜치 없음 → **로컬만**. `01c53ca` 이후 13커밋. 어제 로컬 `0a226f0`(`codex/following-research-visualization`)과는 형제(공통 조상 `01c53ca`). 커밋 객체·메시지 확인, 내용(코드)은 [미확인](UWB).
- **Ibo 18:00 관찰 (2026-11-30 1750, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261130-1750-IBO-UWB`(904 B, sha256 `93D2FA1D1B4801D044D2195E7440FA269AE95DB663A974931592957FCEF79487` 일치, LF). 열림 `---` 없이 YAML만 있고 본문 없음. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 미처리 DRIFT 없음(`DRIFT-20261120-1659`만 있고 이미 applied) → `현재_기준선.md`는 월요일이며 금요 DRIFT가 아니라 **미수정**. 02 원본은 개인 `MinHyeok-lee1/stm32-dw3000-g474re`, viz는 개인 `MinHyeok-lee1/uwb-visualization`(MD `ls-remote` 2026-11-30 17:51 KST).
  - 출하 `origin/main`은 여전히 `9e7e91d`. `codex/if0-pdoa-obs-25hz` tip은 여전히 `156a278`. `codex/anchor-pdoa-live-shadow` tip은 여전히 `a1ee319`. `codex/product-25hz-acceptance` tip은 여전히 `9b4150e`.
  - `codex/uwb-acquisition-p2p3`: 원격 tip은 여전히 `412e128`. 로컬 워크트리 `C:\HIL\UWB_ACQUISITION_20261127\anchor` HEAD=`8bfbb4a2b059daed6f787990a53744716e278711`(16:52:03 KST, P2의 POLL·FINAL 개별 RF 오류 진단 추가), 부모 `e171cf6694c3632264045c7c0c6f0d38d06927d9`(15:36:41, 독립 POLL·FINAL 방향 비교 추가, 부모 `412e128`). 체인 확인. Ibo 두 커밋 모두 `pushed: false` → MD `ls-remote`로 **로컬만 확인**. 워크트리 **dirty**(staged/unstaged 다수, 소스 미터치). upstream 미설정.
  - `codex/pdoa-unified-research`: 워크트리 `C:\HIL\FOLLOWING_UNIFIED_20261126\visualization` HEAD=`358c976e076b23d3352eee8fb976144f568f5c08`(16:52:03 KST, 동일 제목), 부모 `5a773667a984fbe6925be9994a95b58819b508fc`(15:36:41, 동일 제목, 부모 `8688bc2`). Ibo 두 커밋 모두 `pushed: false` → MD `ls-remote`는 `main` `0fd4030`·`codex/uwb-embedded-e1` `01c53ca`만 있고 해당 브랜치 없음 → **로컬만**. 워크트리 **dirty**(수정·미추적 다수, 소스 미터치). 커밋 객체·메시지 확인, 내용(코드)은 [미확인](UWB).
- **UWB 멀티 앵커 연구 (2026-12-01 1735, 작업 기록, MD 재검증)**: 기록 `WORK-20261201-1735-UWB-MULTI-ANCHOR`(3,420 B, sha256 `0DFC8415EBA2123DE555D6A3144AC42BAFD28FB7E82D069CAE42EE1BEA5623DB` 일치, BOM+LF, YAML에 md_state 없음). 기록 표기 status는 「구현 완료(로컬 커밋), 실물 검증 대기」이나 **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 관측만(미채택). 플래시·실장비 시험 미승인. 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 미처리 DRIFT 없음 → `현재_기준선.md` 미수정. 사용자 결정(t80u, UWB 작업 기록): 로컬 커밋 보존, push 금지, 다중 COM 최우선, E0 초기 RF 기준, 실장비 플래싱 미승인.
  - 출하 `origin/main`은 여전히 `9e7e91d`. 출하 bin `firmware_product_ch9.bin` sha256 `C96F7EF9E0B8BBB4C9226F06DC1B2EBC91A6B9DE0F1B776A044ADB2CA9BBE2D5` 58,160 B를 02 본트리·TRACK A/B·IF0 워크트리에서 재확인(불변). `if0-pdoa-obs-25hz` tip `156a278`, shadow tip `a1ee319`, product-25hz tip `9b4150e`, acquisition-p2p3 원격 tip `412e128` 유지.
  - TRACK A: 워크트리 `C:\HIL\MULTI_ANCHOR_20261201\anchor`, 브랜치 `codex/multi-anchor-integration`, HEAD=`ff80757d867560694666c1579e88a98ead0b2c9d`(17:31:18 KST, 플랫폼 Direct Multi-COM 수집 추가), 부모 `054908d`(16:11:56, 플랫폼 기본 포트 8792), 14파일 +2034/−15 일치, clean. 원격 tip은 `73723b9`(15:42:37) → 로컬 2커밋(`054908d`·`ff80757`) **로컬만**(기록의 push 없음과 일치). 합성/재생 검증·LIVE 다중 공간 추정 UNVERIFIED·8792/8788 서비스 상태는 작업 기록(REPORTED, MD 미재현).
  - TRACK B: 워크트리 `C:\HIL\RF_MULTI_ANCHOR_20261201\anchor` detached HEAD=`019b9547bf62715d58f9408d20eabba05498dce9`(17:13:12 KST, E0 다중 ANCHOR 연구 기준), 부모 `a201715`, 8파일 +409/−71 일치, clean, 원격 refs 없음(**로컬만**). TRACK A와는 `73723b9`에서 분기. 이미지(미플래시, MD sha256 일치): `E0_TAG_N2` `6B3EE08B…056D` 80,572 B, `E0_TAG_N8` `7A8FF0C6…3969` 80,580 B, `A1` `224FDA8A…686C` 111,364 B, `A2` `30385046…D576` 111,364 B, `COMPAT_A2` `6E15997E…3675` 110,468 B. 8대 주기 33.4 ms·최악 약 24.3 Hz와 CH9 공존 위험은 작업 기록 [추정], RF 미검증. hook FAIL 0은 작업 기록(REPORTED).
  - 승인 대기(작업 기록): COM5 이관 시험, 8792 새 코드 재시작, 연구 보드 3대 E0 플래시·D12 근처 CH9 공존·새 COM 연결. PDoA 단독 조향 NO-GO, Action Chunk NO_ACTION 유지(작업 기록).
- **Ibo 18:00 관찰 (2026-12-01 1755, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261201-1755-IBO-UWB`(763 B, sha256 `7C79DED0E02AC3B544F496BAFB44BC3708BECDB91411F3B443F64D251F83A4E1` 일치, LF, YAML `md_state: pending`). **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 미처리 DRIFT 없음 → `현재_기준선.md` 미수정. 같은 시각 추가 pending `WORK-20261201-1800-UWB-COM5-DIRECT`는 이번 미처리.
  - viz `C:\HIL\MULTI_ANCHOR_20261201\visualization` 브랜치 `codex/multi-anchor-integration`: Ibo 기재 SHA `45748bc5fb7e2f9a9bf53d62a55fb432b3c7a089`(17:26:58 KST, 실시간 공간 그래프와 보호된 LAN 실행 추가, 부모 `ae0cf94`)는 커밋 객체로 확인. 기록 시각(17:55:01) 이후 워크트리 HEAD는 `0c01509a1684e3d0642b3e9d70d17d5e1e26b913`(17:56:04, Direct Serial 장치 연결을 Studio에 통합, 부모 `45748bc`)로 이동(관측 이후 tip 이동). 원격 tip `5445cfb`(15:43:55) 대비 현재 HEAD는 로컬 5커밋·`45748bc` 기준 4커밋 **로컬만**(Ibo `pushed: false`와 일치). 워크트리 clean. viz `origin/main`은 여전히 `0fd4030`. 커밋 내용(코드)은 [미확인](UWB).
  - `codex/uwb-acquisition-p2p3` 워크트리 `C:\HIL\UWB_ACQUISITION_20261127\anchor` HEAD=`09f116cb0d510d2d8ac7034addeb9fe9a3c9cb38`(09:10:48 KST, 장치 스냅샷 저장 실패를 LIVE 기록에서 격리, 부모 `325acfe`) 기록과 일치, clean, upstream 없음. 원격 tip은 여전히 `412e128` → 로컬 5커밋(`e171cf6`·`8bfbb4a`·`fd8610f`·`325acfe`·`09f116c`) **로컬만**. 출하 `origin/main` `9e7e91d` 유지.
  - viz `C:\HIL\FOLLOWING_UNIFIED_20261126\visualization` 브랜치 `codex/pdoa-unified-research` HEAD=`2b9aaad84ecd2e30ab57e9ea8d98c402e36fb6c6`(09:30:19 KST, Studio LIVE 실제 방향 구간 라벨 추가, 부모 `6f092bf`) 기록과 일치. `ls-remote --heads`에 해당 브랜치 없음(`main` `0fd4030`·`multi-anchor-integration` `5445cfb`·`e1` `01c53ca`만) → **로컬만**. 워크트리 **dirty**(수정 8·미추적 다수, 소스 미터치). 커밋 내용(코드)은 [미확인](UWB).
- **UWB COM5 직접 Serial 시험 (2026-12-01 1800, 작업 기록, MD 재검증)**: 기록 `WORK-20261201-1800-UWB-COM5-DIRECT`(2,389 B, sha256 `047640CD382005D541DF00AED8EC0CE8ACB84DA45D201057F6830442435D099D` 일치, BOM+LF). 기록 표기 status는 「완료(로컬 커밋), push 없음」이나 **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 관측만(미채택). 시험이 보고한 약 25.0 Hz는 해당 세션 관측 주기일 뿐이며, 보정 세대 25와도 출하 보류 해제와 무관. 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 미처리 DRIFT 없음 → `현재_기준선.md` 미수정. 승인: 기록은 「사용자 승인(t83u)」만 기재(Electron COM5 직렬 일시 해제, 18792 시험, PASS 후 8792 교체, 신규 Platform COM5 직접 연결). **본부장 발언 근거는 기록에 없음** → 본부장 판정으로 올리지 않음(사용자 승인(t83u, UWB 작업 기록)). 플래싱·TAG 변경·push·보정 변경·CFG SAVE는 미승인(기록).
  - TRACK A 워크트리 `C:\HIL\MULTI_ANCHOR_20261201\anchor` 브랜치 `codex/multi-anchor-integration` HEAD=`989cc50dd08807ef039617a477b3a1dd62365cd2`(17:54:43 KST, 실제 COM5 직접 연결 검증 반영, 부모 `ff80757`) 기록과 일치, 7파일 +228/−131, clean. 원격 tip은 여전히 `73723b9` → 로컬 3커밋(`054908d`·`ff80757`·`989cc50`) **로컬만**(기록의 push 없음과 일치). 출하 `origin/main` `9e7e91d` 유지. API 문서 `docs/research/UWB_PLATFORM_SERIAL_API.md`는 해당 커밋에 포함(파일 sha256 `236769B8F3B201F020AC961203CD927E7482FD03DE587CDA26BDDEB9FD408AFE` 21,458 B, 연구용 구현·실제 다중 ANCHOR RF는 미검증이라고 문서가 명시).
  - 산출물 디렉터리 `C:\HIL\MULTI_ANCHOR_20261201\state\trackA_com5\` 존재 확인. `rec/ports/COM5/.../quality.json`(sha256 `B466CD11…8251`, 2,287 B)과 `uart.bin`(316,965 B, sha256 `8CDC7E5B…814C`)을 파일 대조한 결과, 기록의 type 8 2096건·83.8 s(`elapsed_ms` 83829)·약 25.0 Hz(`observation_hz` 24.991)·간격 40~41 ms·POLL 유효 2096·FINAL 유효 509·거리 원값 유효 372·queue_drops 0·resync 0과 일치. `rec2/ports/port_COM5/` 세션(quality sha256 `48C026FA…7776`, uart.bin 56,873 B)도 존재(폴더명 `port_COM5`). 실행·포트 소유권·PID·Gateway LIVE 상태·Electron 해제·18792 PASS 세부(UID/PAN/CH9/pdoa_mode·보정 −558 mdeg·CRC 0 등)와 방향·XYZ는 **REPORTED**(MD 미재현·미재계산). `replace8792.txt`에는 중복 Platform PID 5개 CTRL_C와 신규 8792 PID 24888(`989cc50`, 17:55:16) 기재가 있으나, 현재 프로세스 생존은 미확인(REPORTED).
  - 인계(작업 기록, REPORTED): `hostbridge.ts`에 serial/source 추가(작업 사본, 미커밋), `run-integrated-studio.ps1`의 owned-services·`--serial-allow/connect COM5`·종료 방식은 결정 필요. 연구 보드 3대 E0 플래시·D12 근처 CH9 공존은 계속 미승인.
- **UWB E0 연구 수집 SW 준비·D12 A/B 준비 (2026-12-02 0927·1058, 작업 기록, MD 재검증)**: 기록 `WORK-20261202-0927-UWB-E0-SW-PREP`(2,632 B, sha256 `44F20E7CE1958B4107ADCBC62D24B3713BA9B7C0BA6BA1A222B5E5257C791A60` 일치, LF, `md_state: pending`)와 `WORK-20261202-1058-UWB-D12-AB-PLATFORM`(3,130 B, sha256 `88B11BA745021D2CBF3C97902D85F081CACDAD07F4D82C05A083D191B53E37D8` 일치, LF, pending). 기록 status는 「완료(로컬 커밋)/부분 완료」이나 **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 관측만(미채택). 플래싱·D12·TAG 변경은 미승인(두 기록). 승인 근거는 「사용자 지시(t85u·t86u)」뿐이며 **본부장 발언 근거는 기록에 없음** → 본부장 판정으로 올리지 않음. 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 미처리 DRIFT 없음 → `현재_기준선.md` 미수정. `WORK-20261202-1750-UWB-XZ-PDOA-DOCS`는 이번(MD-10) 미처리.
  - TRACK A `C:\HIL\MULTI_ANCHOR_20261201\anchor` `codex/multi-anchor-integration`: 커밋 `6570fb6e9fc7986349596747522902ea804ca64d`(09:25:59 KST, 부모 `989cc50`, type 9 v2·공통 이벤트·Solver·종료 계약, 21파일 +2881/−58) 기록과 일치. 원격 tip은 여전히 `73723b9`. 재검증 시점 HEAD는 `20e99df64d12d65d312a6a596ea2a6a00a3992b0`(17:38:49, 부모 `b0b50fd`)로 이동했고 `6570fb6`의 자손이다(원격 대비 로컬 7커밋, **로컬만**). 0927·1058 이후 추가 커밋(`a2ff3f9`·`b0b50fd`·`20e99df`) 본문은 이번 미상술. 출하 `origin/main` `9e7e91d` 유지. 워크트리 추적 파일은 clean이나 연구 문서 5종이 untracked(원본 미터치).
  - RF 워크트리 `C:\HIL\RF_MULTI_ANCHOR_20261201\anchor` detached HEAD=`b47fa922dd733235ac12a720fa662964d1ff5a38`(12/1 18:05:05, 부모 `019b954`, E0 2-ANCHOR 시험 착수 준비 문서, clean, 원격 refs 없음·**로컬만**). 0927 기록의 「RF 변경·커밋 없음」과 현재 HEAD가 일치. visualization은 0927 작업으로 변경 0건(기록, REPORTED). 이후 viz tip 이동은 이번 미상술.
  - 0927 PC 시험·격리 종료 시각·8792 당시 PID/수신 0건은 **REPORTED**(MD 미재현). 합성 2/4/8대 종단(공통 이벤트 60/60, Solver 오차 등)은 작업 기록이 **합성·실제 RF 아님**으로 명시(REPORTED, 출하 채택 아님). 실제 비콘 수신률·STS/PDoA 유효율·D12 공존 등은 기록도 미검증.
  - 1058: 인계 `C:\HIL\MULTI_ANCHOR_20261201\state\HANDOFF-20261202-1100-PLATFORM-6570fb6-RESEARCH.md` 존재(8,736 B, sha256 `8DB8C191AE29BF51D5DB48C4E06F0C86A7EA60D6FD0E637514B52248B218D811`, 파일 mtime 02:00:16은 기록이 말한 PC 시계 약 9시간 지연과 부합). D12 BIN 109,860 B sha256 `0DCD402639D011FCF37A10F1521672E4600FB8E28F60D04B9A494E4EF634E48E`를 `UWB_STUDIO_20261130\p2-final-sts\d12-verified\stm32-dw3000-g474re-ioc-shell.bin`과 `live-validation\D12\installed.bin`에서 확인(일치). 크기상 범위 끝 `0x0801AD23`, Page126 `0x0807F000`까지 410,332 B 여유(산술 일치). 11/30 `uid.bin` 원시 `19003C00 09503138 43383920`·LE u32 `003C0019 38315009 20393843` 일치(오늘 실측 아님). 보호영역 Page126 4 KB `protected-before/after/final.bin` sha256 `B048D199F4F98F74F061CFB573136836E5A43F335F9878B43381141CBEF8BF2D`로 세 시점 동일(11/30 기록 대조). 오늘 ST-Link/COM5 부재·백업·UID 실측 실패·8792를 `6570fb6`으로 기동·HTTP 200·D12 fixture replay(REPLAY 190, 23.9 Hz, research 0)·쓰기 0건은 **REPORTED**(MD 미재현, 플래싱 없음). 링커 508K 주장은 이번 미재검증(REPORTED).
- **Ibo 18:00 관찰 (2026-12-02 1800, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261202-1800-IBO-UWB-VIS`(427 B, sha256 `EA1D327248841BD8171C5FB5ABDFBBBA6793CB6F3866ED8A0976460CFDC1CA9B` 일치, LF, 열림 `---` 없이 YAML만, `md_state: pending`). **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 미처리 DRIFT 없음 → `현재_기준선.md` 미수정.
  - viz 워크트리 `C:\HIL\MULTI_ANCHOR_20261201\visualization` 브랜치 `codex/multi-anchor-integration` HEAD=`7cabfb46174c2292b8f80921059a7fb49ef5724d`(17:38:49 KST, 설치 지도에 로봇 정면 기준 연구 화면 추가, 부모 `1ea0000`) 기록과 일치, 3파일 +153(RobotReferencePanel.tsx 신규 144, MultiAnchorView.tsx +5, api.ts +4), clean. 원격 tip은 여전히 `5445cfb`(15:43:55, 12/1) → 로컬 12커밋 **로컬만**(Ibo `pushed: false`와 일치). viz `origin/main`은 여전히 `0fd4030`. 커밋 내용(코드)은 [미확인](UWB).
- **Ibo 18:00 관찰 (2026-12-03 1755, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261203-1755-IBO-UWB`(594 B, sha256 `ED159BF915A8AA2EBF9F4711DED247D63D6FCA599516D9F150606B5E861F3948` 일치). **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 본부장 발언 근거 없음(Ibo 전달, 완료 판정 없음). 12/2 XZ PDoA 표기 유지(NO-GO 미해제, MCU 보정값 +118519/+174204 gen=1 TBD·충돌, 합성≠RF 실측). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 오늘은 목요일·미처리 DRIFT 없음 → `현재_기준선.md` 미수정.
  - TRACK A `C:\HIL\MULTI_ANCHOR_20261201\anchor` 브랜치 `codex/multi-anchor-integration` HEAD=`787e2c1d2aa4df63dcc4509241bef9f57b32f643`(12:15:09 KST, Keep matched dual ranges as the basis of XZ fusion, 부모 `7dbef12`) 기록과 일치, 8파일 +314/−86. 원격 tip은 여전히 `73723b9` → 로컬 17커밋 **로컬만**(Ibo `pushed: false`와 일치). 출하 `origin/main`은 여전히 `9e7e91d`. 12/2 문서화 HEAD `20e99df`의 자손(그 이후 로컬 10커밋, 중간 커밋 본문은 이번 미상술). 워크트리 dirty(12/2 원본 5종 등 untracked 잔존)는 미터치. 커밋 내용(코드)은 [미확인](UWB).
  - viz `C:\HIL\MULTI_ANCHOR_20261201\visualization` 같은 브랜치 HEAD=`5ed7a1845d2b754d902b2d1c3885d6028b0f6d2b`(12:15:09 KST, Render range-first tracking support and matched range shells, 부모 `9a3f34b`) 기록과 일치, 5파일 +69/−49. 원격 tip은 여전히 `5445cfb` → 로컬 22커밋 **로컬만**. viz `origin/main`은 여전히 `0fd4030`. 12/2 문서화 HEAD `7cabfb4`의 자손(그 이후 로컬 10커밋, 중간 커밋 본문은 이번 미상술). 워크트리 dirty는 미터치. 커밋 내용(코드)은 [미확인](UWB).
- **Ibo 18:00 관찰 (2026-12-07 1800, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261207-1800-IBO-UWB`(515 B, sha256 `3A05F2B3739A1C3C9918F73FBA0F636406C3940318C3F207738118616928E375` 일치, 열림 `---` 없이 YAML만, `md_state: pending`). Ibo는 short SHA·`pushed: unknown`으로 기재. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 본부장 발언 근거 없음(Ibo 전달, 완료 판정 없음). 12/2 XZ PDoA 표기 유지(NO-GO 미해제, MCU 보정값 +118519/+174204 gen=1 TBD·충돌, 합성≠RF 실측). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 12/3 이후 큐를 재검색했으나 12/4~12/6 작업 기록·12/4 금요 DRIFT는 없음(inbox의 DRIFT는 `DRIFT-20261120-1659` applied만) → `현재_기준선.md` 미수정.
  - TRACK A `C:\HIL\MULTI_ANCHOR_20261201\anchor` 브랜치 `codex/multi-anchor-integration` HEAD=`c2b9e3a37f0f105d34d93521ca555350d3c358c2`(Ibo `c2b9e3a`와 유일 일치, 09:34:13 KST, feat: 1T2A 물리 추정과 관측별 추적을 보존, 부모 `787e2c1`) 기록과 일치, 22파일 +2785/−41. 원격 tip은 여전히 `73723b9` → 로컬 18커밋 **로컬만**(Ibo `pushed: unknown`을 MD `ls-remote`로 확인). 출하 `origin/main`은 여전히 `9e7e91d`. 12/3 문서화 HEAD `787e2c1`의 바로 다음 1커밋. 커밋 메시지의 Python 회귀 36개·RF Replay는 **REPORTED**(MD 미재실행). 워크트리 dirty(미커밋)는 미터치. 커밋 내용(코드)은 [미확인](UWB).
  - 같은 커밋에 12/2 시점 untracked였던 연구 문서 5종과 `UWB_XZ_PHYSICAL_CONSTRAINTS.md`(3,667 B, sha256 `AEEC560EABDBE630FD88C23644B8E6152457FFD4A2D7D0F28A2820F10A056870`)가 추가됨. 12/2 해시 대조: `UWB_XZ_PDOA_DUAL_TWR_OBSERVATION_MODEL.md`만 동일(`9AEF5D37…3F08`, 25,075 B). 나머지 4종은 줄바꿈 정규화로도 12/2 해시와 불일치(내용 변경, 본문은 이번 미상술). 연구 미채택. 볼트 12/2 요약 [[2026-12-02_UWB_XZ_PDOA_Dual_TWR_연구문서]]는 덮어쓰지 않음.
  - viz `C:\HIL\MULTI_ANCHOR_20261201\visualization` 같은 브랜치 HEAD=`a009224ef8691164ac08ffbe2fbac51fce1a7f70`(Ibo `a009224`와 유일 일치, 09:34:04 KST, feat: 독립 UWB 관측 레이어와 TAG 추적 표시 보존, 부모 `5ed7a18`) 기록과 일치, 10파일 +380/−76, clean. 원격 tip은 여전히 `5445cfb` → 로컬 23커밋 **로컬만**. viz `origin/main`은 여전히 `0fd4030`. 12/3 문서화 HEAD `5ed7a18`의 바로 다음 1커밋. 커밋 내용(코드)은 [미확인](UWB).
- **Ibo 18:00 관찰 (2026-12-08 1758, OBSERVED, verdict 없음, MD 재검증)**: 기록 `WORK-20261208-1758-IBO-UWB`(2,272 B, sha256 `2D422C0E67565EA542D3A02CD650283454A37E37D8CB2CB907C0EFE96357E85B` 일치, 열림 `---` 있음, `md_state: pending`). Ibo 기재 오늘 새 커밋 9건, `pushed: false`. **출하 기준선·25 Hz 보류는 해제하지 않음.** 연구 브랜치 관측만(미채택). 본부장 발언 근거 없음(Ibo 전달, 완료 판정 없음). 12/2 XZ PDoA 표기 유지(NO-GO 미해제, MCU 보정값 +118519/+174204 gen=1 TBD·충돌, 합성≠RF 실측). 11/23 09:51 재캡처 표기는 새 근거 없어 유지(세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인). 큐에 12/4 금요 DRIFT 없음(inbox DRIFT는 `DRIFT-20261120-1659` applied만) → `현재_기준선.md` 미수정. 커밋 메시지의 “Verified” 문구는 **REPORTED**(MD 미재실행). 커밋 내용(코드)은 [미확인](UWB).
  - TRACK A `C:\HIL\MULTI_ANCHOR_20261201\anchor` 브랜치 `codex/multi-anchor-integration` HEAD=`9c9b3532c14536ee62d70f1037f3b25dd6a2910a`(10:31:05 KST, feat: 검증된 제품 프로파일을 LIVE 연구에 연결, 부모 `2abb2e6`, 4파일 +184). 직전 `2abb2e6ac25957c16035b829ee053761be65c0cb`(10:02:48 KST, fix: 수신 주소 기반 MCU 센터 연결과 호스트 보정 정상화, 부모 `c2b9e3a`, 6파일 +245/−17). 12/7 문서화 HEAD `c2b9e3a`의 다음 2커밋. 원격 tip은 여전히 `73723b9` → 로컬 20커밋 **로컬만**(Ibo `pushed: false`와 일치). 출하 `origin/main`은 여전히 `9e7e91d`. 워크트리 dirty(미커밋)는 미터치.
  - 새 워크트리 `C:\Users\ryan\.codex\worktrees\dw3220-rf-metadata\02_stm32-dw3000-g474re` 브랜치 `codex/dw3220-rf-metadata` HEAD=`ec6f8bb372ab72417d8bca949a526daf5895317b`(15:49:26 KST, feat: D12 Type 11 RF 메타데이터 실수집 연결, 부모 `46eae94`, 9파일 +588/−14). 직전 `46eae949fa1cd33cedcc4eb405cb465bb890eaa1`(15:23:40 KST, feat: D12 RF 메타데이터 연구 프레임 시제품 추가, 부모 `9c9b353`, 6파일 +330). `9c9b353` 이후 이 브랜치 2커밋. `git ls-remote origin refs/heads/codex/dw3220-rf-metadata`는 원격 refs 없음 → **로컬만**. 이 커밋들을 포함하는 로컬 브랜치는 `codex/dw3220-rf-metadata`만 확인. 워크트리 dirty 미터치. 워크트리 관리 디렉터리 생성 시각 15:15는 Ibo 기재(REPORTED, MD 미확인).
  - viz `C:\HIL\MULTI_ANCHOR_20261201\visualization` 브랜치 `codex/multi-anchor-integration` HEAD=`39247c28a64f87cb6f3419155e570d359271d696`(14:58:57 KST, feat: Experimental 방향 구역의 경로차 교집합 보존, 부모 `0b8c455`, 5파일 +300/−6), clean. 그 앞 연구 커밋(12/7 HEAD `a009224` 다음, 시간순): `24824c2`(10:04:04, 13파일 +820/−13), `9b58a4a`(10:31:05, 8파일 +503/−4), `23cf58c`(14:28:08, 8파일 +292/−5), `0b8c455`(14:51:09, 9파일 +783/−3). 5건 모두 선형 자손. 원격 tip은 여전히 `5445cfb` → 로컬 28커밋 **로컬만**. viz `origin/main`은 `53625728316da2a92b3d83fbb10b0eed89c9d894`(12/7 18:18:53, docs(agents): Front/Rear NO-GO 범위를 PDoA·위상 기반으로 한정 명시 (12/7 결정), `0fd4030`의 다음 1커밋). 12/7 볼트 기록의 viz `origin/main` `0fd4030` 이후 원격 main이 이동한 관측이며, 연구 브랜치 채택이 아님.
- **다음**: PF18(center → save → show/Page126 검증 → SWD 리셋 생존 확인 → 5자세 → 출하 복구, Page126 `d0ff1b29…` 일치). 연구 브랜치 reset 때 물리 보정 유지 수정은 PF18 이후 판정 후보(작업 기록). 모듈화 타사 배포 전 주기 재검토. 25Hz 재개는 결정권자 지시 시에만. 로컬 `main`(`a5400ef`) push 여부는 저장소 소유·본부장 결정.
- **막힌 것**: 루트·02 `NEXT_STEPS.md`·`docs/task.md` 정합 갱신은 UWB 소유(MD 미수정). 책상 보드 2대로는 3앵커 실기·CAN 5Hz 수신 확인 불가(1525).

## MD 자동 문서화 — XZ PDoA + Dual-TWR 연구 문서 5종 (2026-12-02 17:57 KST · `WORK-20261202-1750-UWB-XZ-PDOA-DOCS`)
- [UWB] 원본 5종은 TRACK A `docs/research/`에 untracked(HEAD `20e99df`). 볼트에는 요약만 신규 추가: [[2026-12-02_UWB_XZ_PDOA_Dual_TWR_연구문서]]. 확정 구조는 좌우 분리, A1=X·A2=Z, Y=Dual-TWR(본부장 결정, Ibo 전달). 기존 NO-GO는 해제되지 않음. 보정값 +118519/+174204 gen=1 vs 17.379° gen25 vs −558 mdeg gen25는 충돌(확정 단정 안 함). 합성 계산은 RF 실측 아님. 출하·25 Hz 보류·연구 미채택·재캡처 표기 유지.

## MD 자동 문서화 — Ibo 관찰 (2026-12-03 17:53 KST · `WORK-20261203-1755-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `787e2c1`(12:15:09, 부모 `7dbef12`, 8파일 +314/−86, 원격 tip `73723b9` 대비 로컬 17커밋). viz 같은 브랜치 HEAD `5ed7a18`(12:15:09, 부모 `9a3f34b`, 5파일 +69/−49, 원격 tip `5445cfb` 대비 로컬 22커밋). 둘 다 로컬만. 출하 `9e7e91d`·viz `0fd4030`·25 Hz 보류·12/2 XZ PDoA 표기(NO-GO 미해제, 보정값 충돌·TBD, 합성≠RF 실측)·연구 미채택·재캡처 표기 유지. 워크트리 dirty 미터치.

## MD 자동 문서화 — Ibo 관찰 (2026-12-07 17:56 KST · `WORK-20261207-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `c2b9e3a`(09:34:13, 부모 `787e2c1`, 22파일 +2785/−41, 원격 tip `73723b9` 대비 로컬 18커밋). viz 같은 브랜치 HEAD `a009224`(09:34:04, 부모 `5ed7a18`, 10파일 +380/−76, 원격 tip `5445cfb` 대비 로컬 23커밋). 둘 다 로컬만. 12/2 연구 문서 5종이 이 로컬 커밋에 포함됐으나 OBSERVATION_MODEL만 12/2 해시와 일치, 나머지 4종은 변경(본문 미상술). 출하 `9e7e91d`·viz `0fd4030`·25 Hz 보류·12/2 XZ PDoA 표기(NO-GO 미해제, 보정값 충돌·TBD, 합성≠RF 실측)·연구 미채택·재캡처 표기 유지. 12/4 금요 DRIFT 없음 → `현재_기준선.md` 미수정. TRACK A 워크트리 dirty 미터치.

## MD 자동 문서화 — Ibo 관찰 (2026-12-08 18:00 KST · `WORK-20261208-1758-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `9c9b353`(10:31:05, 부모 `2abb2e6`)와 `2abb2e6`(10:02:48, 부모 `c2b9e3a`). 원격 tip `73723b9` 대비 로컬 20커밋. 새 워크트리 `codex/dw3220-rf-metadata` HEAD `ec6f8bb`(15:49:26, 부모 `46eae94`)와 `46eae94`(15:23:40, 부모 `9c9b353`), 원격 refs 없음(로컬만). viz 같은 연구 브랜치 HEAD `39247c2`(14:58:57) 및 그 앞 `0b8c455`·`23cf58c`·`9b58a4a`·`24824c2`. 원격 tip `5445cfb` 대비 로컬 28커밋. viz `origin/main`은 `5362572`(12/7 18:18:53, `0fd4030` 다음). 출하 02 `9e7e91d`·25 Hz 보류·12/2 XZ PDoA 표기(NO-GO 미해제, 보정값 충돌·TBD, 합성≠RF 실측)·연구 미채택·재캡처 표기 유지. 워크트리 dirty 미터치.

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-11-03 정리)

- [[AI_ENGINEERING_HANDOVER]]
- [[CH9 최종 통합 조사 보고서 (2026-07-15)]]
- [[CH9_통신실패_조사보고서]]
- [[Harness_Engineering_Automation_Report]]
- [[UWB_PROJECT_SESSION_HANDOFF_v1.0.0]]
- [[UWB_STM32 문서 사용 및 작업 재개 가이드]]
- [[UWB_STM32_프로젝트_총정리_및_인수인계_보고서]]
- [[UWB_SYSTEM_MASTER_GUIDE]]
- [[UWB_STM32_Handover_20261104]]
- [[코드_UWB_고도화_로드맵]]
- [[코드_UWB_프로젝트_종합정리_및_다음계획]]
- [[2026-12-02_UWB_XZ_PDOA_Dual_TWR_연구문서]]
