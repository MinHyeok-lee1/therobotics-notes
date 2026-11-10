---
type: project
status: 보류
project: "[[UWB제품기준선_허브]]"
team:
  - HW
  - SW
created: 2026-10-26
updated: 2026-11-10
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
- 문서 기준 바이트·SHA-256: [[AI_ENGINEERING_HANDOVER]] 기재값 (58,160 B / `615EEC2487330845A293BAAB1A435BC91434361B0F7265AC12AFE434E1505980`). 본 허브 수정으로 태그·바이너리를 변경하지 않음.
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
