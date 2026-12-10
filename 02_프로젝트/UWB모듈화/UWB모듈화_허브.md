---
type: project
status: 진행
project: "[[UWB모듈화_허브]]"
team:
  - HW
  - SW
  - 영업
created: 2026-10-26
tags: []
---

# UWB모듈화_허브

## 1. 개요 및 목표
- 개요: UWB 추종 기술을 L1~L4 누적 모듈로 나눠 자사 로봇과 타사 주행부에 공급. 기본 라인업 4종(L1 연동, L1~L2 연동, L1~L3 일체, L1~L4 일체) + 특수 솔루션 2종(L1 직결형, L4 이식형). 현행 봇박스 v1·v2는 피드백을 끈 L1~L3 일체형.

## 2. 범위 (Scope)
- 현황: 레벨구조도 **개정6**(2026-10-27), 통신 인터페이스 명세서 **v0.11**(2026-10-27, CAN 3버스 250 kbps 초기값, 0x240 UWB_RESULT 배치 v0.6 이후 고정). 메시지 계약은 고정·물리계층·주기·타임아웃은 **제품 프로파일**로 출시 단위 동결. 신규 UWB 수집 보드(CAN 2채널) 설계 중. 컴퓨팅 보드는 수집 보드와 직결하지 않고 컨트롤 보드를 경유.
- 관문: 관문1 = L1 결과 송신 확인 + CH9·PA KC 인증 + 제품 수치 단일화 / 관문2 = 실제 속도 피드백(D1).
- 대표 결정 대기: D1 속도 피드백(① D3PC 자체 기능 확인 ② 엔코더 추가 ③ 피드백 MD 교체), D2 BMS 배터리, D3 운용 필드 범위·출력 주기, D4 확장 통신(CAN / +RS-485 / +USB-CDC).

## 3. 일정 및 마일스톤
```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "UWB모듈화" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- 외부: 이브이텍 — 봇박스 내장 회로를 통째로 공급한 이력, 패키징 모듈 설계 중. 가격 협상은 이사 담당(9/16 경영회의).
- 이브이텍 담당: **진재승 이사**(피드백 수신 시 게이트 오픈).


## 게이트 (이브이텍)

- 상태: **대기 (gate closed)** — 2026-10-30
- 담당: 이브이텍 **진재승 이사**
- 열림 조건: 진재승 측에서 UWB 모듈화(레벨구조·통신 IF·패키징 등) 관련 **피드백**이 오면 gate open
- 열리면: 허브·본 마일스톤에 「게이트 오픈」기록 후 후속 액션 진행

## 5. 주요 리스크 및 대응 방안
- 리스크(방향 enum, 해소 2026-11-16): 명세 v0.11과 botbox-stm32 `ResultDirection`(0 미정·1 전방·2 후방·3 좌측·4 우측) 일치 확인(PF9, `d0677a6` 코드 대조, MD 읽기 전용 재검증).
- 주기(현재 동작 명시, 코드 변경 없음, 본부장 판정(UWB 봇 전달) 2026-11-16 17:32): 0x240 모듈 경로는 현재 default OFF(`BOTBOX_UWB_MODULAR_RESULT_ENABLE`), `uwb_task` 250ms 주기에서 새 결과일 때만 송신(최대 4 Hz). 명세 현행 5 Hz는 기존 납품 프로파일 기준. 타사 배포 전 재검토.(PF10, botbox-stm32 `main` `d0677a6`, 로컬만).
- 리스크(유지): 실차 CAN 검증 보류(메인보드·ACK 노드 없음).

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
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/UWB모듈화/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- 관련 문서: 01_UWB_추종_모듈화_레벨구조도_개정6.pdf, 02_UWB_추종_모듈_통신_인터페이스_명세서_v0_11.pdf (이전 개정4·v0.9는 이력), 2026-10-07_UWB_통합_기술_기준서_총합본_v1.0.docx

## 최신 문서 동기화 (2026-10-30)

- [[01_UWB_추종_모듈화_레벨구조도_개정6]] (2026-10-27, 개정 6) — 이전 개정4 대체
- [[02_UWB_추종_모듈_통신_인터페이스_명세서_v0_11]] (2026-10-27, v0.11) — 이전 v0.9 대체
- 로드맵: 공통 기반(명세·제품 프로파일) → L1 → L2 → L3(피드백 D1) → L4. 일정·예산은 별도.
- IF-4: USB-CDC 우선(기획). L1 직결형 필수 안전: HW 비상정지·지령 상한·통신 단절 정지.
- 대표 결정 D1–D4·체크 1–14는 v0.11 미결 절과 동일 축.

## UF1 UWB 수집 흐름 조사 (2026-11-10 KST · MD 자동 문서화 `RCPT-20261110-1012-BBX-UWB-MOD-UF1A`)
- [UWB] 근거: BBX 작업 기록(작업 인계서)(OBSERVED) + MD 재검증(조사문 sha256 일치, `botbox-uwb-hub` 원격 `main` tip = `14627cb` 일치). verdict PARTIAL, 테스트 없음.
- [UWB] UF1 A 읽기 전용 조사: 수집 펌웨어 위치는 `TheRobotics-SW/botbox-uwb-hub` `main` @ `14627cb` (02 `feat/collector-v0` 아님).
- [UWB] **S2 금지**: 수집 보드의 0x701(SYS_HEARTBEAT)·0x241(UWB_RESULT_B)이 메인보드(`kaist-vlm` `4a55c2d`) CAN3 좌측 앵커 슬롯을 덮어씀 → 대책 결정 전 송신 금지(조사문 [확인]).
- [UWB] 다음: 0x701·0x241 대책 결정 후 S2 재검토, UF1 B/C/D 착수 여부 결정. [미확인]: 수집 보드 CAN1/CAN2 실장 구성, 메인보드 UART7–ST-Link 연결 여부.

## 외부 문의: 대만 Mori UWB 공동개발 (2026-11-11 KST · MD)
- [UWB] 2026-11-05 협의에서 대만 측(Mori)이 자사 **바퀴형** 추종 운반차에 당사 UWB 추종 모듈을 적용·단독 공급받을 수 있는지 문의(녹취 23:50~25:54). → [[2026-11-05 대만 Mori 협의 회의록]]
- [UWB] 당사 답변(엘빈·화자5, REPORTED): 현재 UWB 모듈을 독립 제품으로 팔기보다 농기계·장비 제조사 수주로 추종 기술 공급. 적용 가능. 장례식장 장비 모듈 공급 사례 영상 제시. 장애물 인식·정지 방식과 업체별 운용 프로토콜이 달라 규격화가 어렵지만 공동 개발로 요구사항을 맞추면 점차 제품화 가능.
- [UWB] 상태: 문의 단계. 공동개발 범위·조건·일정·견적 미정 [미확인]. 대만 측은 실무 시험이 필요하다는 의견.
- [UWB] 관련 요구: 좁은 출입구 문틀 거리 판단·통과(엘빈: 더 좋은 센서·고성능 컴퓨터 필요 가능, 개발팀 논의) — 추종 모듈 안전 사양과 연결될 수 있음 [추정].

## MD 자동 문서화 — 명세-코드 정합 (2026-11-16 17:37 KST · `WORK-20261116-1720`/`1730`)
- [UWB] PF9·PF10 및 본부장 판정(UWB 봇 전달, 2026-11-16 17:32): 코드 변경 없음. 5절 리스크를 위와 같이 갱신하고, 명세 md 비고에 현재 동작을 명시. PDF는 미수정.
- [UWB] MD 재검증(`botbox-stm32` `d0677a6`, 로컬만, 원격 `main`은 `321ccc1`로 분기): `ResultDirection` 0/1/2/3/4 일치, CMake `BOTBOX_UWB_MODULAR_RESULT_ENABLE` 기본 OFF, `uwb_task` `vTaskDelayUntil(250ms)`, publisher는 새 결과일 때만 0x240 송신.
- 0x240 구현 위치는 02가 아니라 botbox-stm32(작업 기록). 5 Hz 입력 때 250ms 폴링의 누락/합침·실제 버스 간격은 [미확인].

## MD 자동 문서화 — 수집 보드 연계 검토 (2026-11-20 09:52 KST · `WORK-20261120-0946-UWB-UWB-BASE`)
- [UWB] 0x240은 02(G474) Core에 없고 IF-1 `UWB_RESULT_A`(F767/수집 역할) — 5절·2026-11-16 기재와 정합(02 `fde8d4f`/`a5400ef`/`b858d92` `git grep`, Core 0건).
- 제안·미확정(BBX 합의 전): IF-0 `0x220+AID`/`0x230+AID`, IF-1 신규 `0x242`. 0x240 배치는 바꾸지 말 것(제안). M2 status 비트·M4 seq·M5 주기(4 vs 5 Hz) 및 0x242의 IF-4 중계 여부는 합의 필요.
- IF-4 항목(USB-CDC 우선(기획))은 이번 미수정(사용자 결정 대기).
- 상세·출하 CAN 현황은 [[UWB제품기준선_허브]].

## MD 자동 문서화 — IF01 초안·0x244 실차 시험 CAN (2026-11-20 17:05 KST · `WORK-20261120-1038-BBX-UWB-MOD`)
- [BBX] IF01 계약 초안 v0→v2 작성, **DRAFT v2 보존**, v3·명세 v0.12는 보류(작업 기록). 산출물 6건 sha256 MD 재해시 일치(`C:\Users\ryan\projects\봇박스\IF01_계약초안_20261120`, `PDoA실차시험_CAN_20261120`).
- 단일 앵커 PDoA 실차 시험용 CAN `0x244` v0.2(시험 초안·**제안·미확정**, 제품 명세 채택 아님). 본부장 판정(BBX 봇 전달, t43u): seq=새 결과, rf_age=실제 RF 관측, HELD=V2 유지 / REFERENCE=V3 현재 군집+이전 판단, E2 `e6e07c1` 근거(E2·uwb-visualization 경로는 이번 MD 미재검증). 0946의 `0x242` 제안·예비 `0x244`와 별개로 두고 합의 전.
- 0x244 예시 8건 인코딩/역디코딩 PASS는 작업 기록(**REPORTED**, MD 미재실행). 컨트롤 보드 개발요청서 작성(sha 일치).
- 남은 일(작업 기록): 컨트롤 보드 0x244 수신·신선도·조향/감속/정지 정책·원본 프레임 로그; UWB IF-0 연구 펌웨어·HUB 0x244 송신·HUB Classic 500k; 실차 위상 부호 확인. 블록(기록 시점): HUB 0x244 미구현, HUB 출력 Classic 500k 미설정(현재 FD+BRS), 위상 부호 실차 미확인, E2는 `e6e07c1`만 확인·작업트리 미커밋 있음.
- IF-4 항목(USB-CDC 우선(기획))은 이번 미수정(사용자 결정 대기). IF-0 연구 구현은 [[UWB제품기준선_허브]].

## MD 자동 문서화 — STATUS 동기화·HUB 원격 재확인 (2026-11-20 17:09 KST · `WORK-20261120-1703-BBX-BBX-기준본`)
- [BBX] STATUS 17:03: 시험용 CAN `0x244` v0.2 방향은 본부장 판정(BBX 봇/STATUS 전달, t43u)으로 '확정' 기재. **제품 명세 v0.12 채택은 아님**(v3·v0.12 보류 유지).
- HUB 원격 재확인(MD GitHub `ls-remote`): `botbox-uwb-hub` `main`=`14627cb466b7…`, 태그 `hub-v1.0.0-dev.1` 커밋 `4141d405d8ef…`. HUB 0x244는 태그에만 있고 `main` 미반영, Classic 500k 미설정·플래시·실측 없음 — 소스 줄은 **REPORTED**(BBX). 요건 충족 [미확인]. UF1 S2 송신 금지 유지.
- 실차 구동 시험 승인 범위는 본부장 결정 대기(작업 기록). IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — 단일 PDoA 추종 검토 관찰 (2026-11-20 17:56 KST · `WORK-20261120-1753-IBO-BBX`)
- [BBX] Ibo 18:00 관찰(OBSERVED, verdict 없음, STATUS 미수정). 산출물 `PDoA_single_follow_review_20261120.md` 36,046 B, sha256 `3308D76D5F4E833A0F8638751CEFC262D2A8EE471D6D6E27C6F61C491B7225FC` 일치(BBX, 본부장 요청 t33u, 읽기 전용 검토, **제안·합의 전**).
- 검토 결론 요지(문서 기재, MD는 파일 해시 확인·본문 요약이며 소스 줄 전수 재검증 아님): 단일 PDoA 추종은 kaist-vlm 계열 IF-1 수신부에 별도 결과 소스로 추가 가능, **출고 origin/main에는 그대로 붙이면 안 됨**. 기존 `0x240`으로는 좌우 추종 불가(direction 3/4는 MID·제자리 회전 매핑). V3는 PC 연구 도구에만 있음. 버스 속도 불일치(main 250 kbps vs kaist-vlm 500 kbps 등)가 선결. 안전 원칙·신규 패킷·IF-4 중계는 **제안·미확정**.
- IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — t66u 인계 점검 (2026-11-23 17:57 KST · `WORK-20261123-1008-UWB-UWB-BASE`)
- [UWB] IF-0 연구 앵커 `0e44bc4`가 원격 tip으로 반영됨(MD `ls-remote`, 11/23). 센터 영속성 PASS 후 같은 기록에 **세대 2, φ0 25.416°로 저장된 로그가 있으며, 보드 상태는 미확인**(11/24 표기 정정). 상세는 [[UWB제품기준선_허브]].
- 0x244 v0.2 연동 빈틈은 작업 기록 기재(CAL LR_SIGN≠3 처리, TAG SN 재시작 vs HUB RESTARTED, obs_age 1 ms vs rf_age 4 ms) — **제안·합의 전**, 이번 미확정. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-11-24 17:52 KST · `WORK-20261124-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 커밋 관측(완료 판정 없음). `codex/product-25hz-acceptance` 원격 tip `1e4463d`(Ibo는 unpushed로 기재했으나 MD `ls-remote`로 원격 반영 확인). IF0 워크트리는 `codex/anchor-pdoa-live-shadow` tip `43b4e6e`. viz-e1 tip `01c53ca`(내용은 UWB [미확인], `289b4c7` 포함 유지). 출하 `9e7e91d`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-11-25 17:59 KST · `WORK-20261125-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 tip 관측(완료 판정 없음). `codex/anchor-pdoa-live-shadow` 원격 tip `4bdc16b`, `codex/product-25hz-acceptance` 원격 tip `9b4150e`(Ibo는 pushed unknown, MD `ls-remote`로 둘 다 원격 반영 확인). 출하 `9e7e91d`·25 Hz 보류 미해제. 커밋 제목 「개발 기준선 확정」은 연구 문서 메시지일 뿐 출하 기준선 변경 아님. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-11-26 17:57 KST · `WORK-20261126-1800-IBO-UWB`)
- [Ibo] 연구 워크트리 커밋 관측(완료 판정 없음). shadow 원격 tip은 `a1ee319`(Ibo는 detached HEAD·pushed unknown, MD `ls-remote`로 원격 반영 확인). `codex/following-can-sync-anchor` `24a891a`와 viz `codex/following-research-visualization` `0a226f0`는 원격 refs 없음(로컬만). 출하 `9e7e91d`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-11-27 17:52 KST · `WORK-20261127-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). `codex/uwb-acquisition-p2p3` 원격 tip `412e128`(그 조상 `d2af3e5` 포함, Ibo pushed 기재와 일치). viz `codex/pdoa-unified-research` `8688bc2`는 원격 refs 없음(로컬만, 워크트리 dirty 미터치). 출하 `9e7e91d`·25 Hz 보류 미해제. 금요 DRIFT 미도착으로 `현재_기준선.md` 미수정. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-11-30 17:52 KST · `WORK-20261130-1750-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). `codex/uwb-acquisition-p2p3` 로컬 tip `8bfbb4a`(원격 tip은 여전히 `412e128`, Ibo `pushed: false`와 일치). viz `codex/pdoa-unified-research` 로컬 tip `358c976`도 원격 refs 없음(로컬만). 두 워크트리 dirty는 미터치. 출하 `9e7e91d`·25 Hz 보류 미해제. `현재_기준선.md` 미수정. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — UWB 멀티 앵커 연구 (2026-12-01 17:38 KST · `WORK-20261201-1735-UWB-MULTI-ANCHOR`)
- [UWB] 연구 로컬 커밋 관측(실물 검증 대기, 미채택). TRACK A `codex/multi-anchor-integration` 로컬 tip `ff80757`(원격 tip `73723b9`, 로컬만 2커밋). TRACK B detached `019b954`(로컬만, 미플래시 E0 이미지 sha 확인). 출하 `9e7e91d`·출하 bin `C96F7EF9…` 58,160 B·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-01 18:00 KST · `WORK-20261201-1755-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). viz `codex/multi-anchor-integration` Ibo 기재 `45748bc`는 확인했으나 재검증 시점 HEAD는 `0c01509`(부모 `45748bc`, 원격 tip `5445cfb` 대비 로컬 5커밋). acquisition-p2p3 로컬 tip `09f116c`(원격 tip 여전히 `412e128`). viz `codex/pdoa-unified-research` 로컬 tip `2b9aaad`(원격 refs 없음, dirty 미터치). 출하 `9e7e91d`·viz `0fd4030`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — UWB COM5 직접 Serial (2026-12-01 18:02 KST · `WORK-20261201-1800-UWB-COM5-DIRECT`)
- [UWB] 연구 로컬 커밋 관측(미채택). TRACK A `codex/multi-anchor-integration` HEAD `989cc50`(부모 `ff80757`, 원격 tip 여전히 `73723b9`, 로컬 3커밋). COM5 시험 수치는 산출물 `quality.json`과 파일 대조, 실행·포트 소유권은 REPORTED. 사용자 승인(t83u, UWB 작업 기록)이며 본부장 발언 근거는 기록에 없음. 출하 `9e7e91d`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — E0 연구 SW·D12 A/B 준비 (2026-12-02 17:50 KST · `WORK-20261202-0927`/`1058`)
- [UWB] 연구 로컬 커밋 `6570fb6`(부모 `989cc50`, 21파일 +2881/−58, 로컬만) 관측. 재검증 시점 TRACK A HEAD는 `20e99df`(자손, 이번 미상술). D12 BIN `0DCD4026…E48E` 109,860 B·11/30 Page126 보호영역 `B048D199…` 파일 대조. 플래싱·실측 백업은 미실시(ST-Link 부재, REPORTED). 사용자 지시(t85u·t86u, 작업 기록), 본부장 발언 근거 없음. 합성 시험은 실제 RF 아님. 출하 `9e7e91d`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-02 17:55 KST · `WORK-20261202-1800-IBO-UWB-VIS`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). viz `codex/multi-anchor-integration` HEAD `7cabfb4`(17:38:49, 부모 `1ea0000`, 3파일 +153, 원격 tip `5445cfb` 대비 로컬 12커밋). 출하 viz `0fd4030`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-03 17:53 KST · `WORK-20261203-1755-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `787e2c1`(원격 tip `73723b9` 대비 로컬 17커밋). viz 같은 브랜치 HEAD `5ed7a18`(원격 tip `5445cfb` 대비 로컬 22커밋). 출하 `9e7e91d`·viz `0fd4030`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-07 17:56 KST · `WORK-20261207-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `c2b9e3a`(원격 tip `73723b9` 대비 로컬 18커밋). viz 같은 브랜치 HEAD `a009224`(원격 tip `5445cfb` 대비 로컬 23커밋). 둘 다 로컬만. 출하 `9e7e91d`·viz `0fd4030`·25 Hz 보류 미해제. 12/4 금요 DRIFT 없음. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-08 18:00 KST · `WORK-20261208-1758-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `9c9b353`(원격 tip `73723b9` 대비 로컬 20커밋). 새 워크트리 `codex/dw3220-rf-metadata` HEAD `ec6f8bb`(원격 refs 없음, 로컬만). viz 같은 연구 브랜치 HEAD `39247c2`(원격 tip `5445cfb` 대비 로컬 28커밋). 출하 02 `9e7e91d`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-09 18:02 KST · `WORK-20261209-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). viz `codex/multi-anchor-integration` HEAD `9044897`(원격 tip `5445cfb` 대비 로컬 32커밋, 로컬만). 오늘 새 커밋 4건은 viz만. 출하 02 `9e7e91d`·viz `origin/main` `5362572`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — UWB RF2 Z-PDoA 연구 관측기·Codex 인계 (2026-12-09 18:47 KST · `WORK-20261209-1809-UWB-rf2-zpdoa` 외 1건)
- [UWB] 고정 RF2 POLL/FINAL 연구 관측기 오프라인 비교 1회(`WORK-20261209-1809-UWB-rf2-zpdoa`)와 C 원형 결합 관측기 Codex 인계 문서(`WORK-20261209-1822-UWB-rf2-zpdoa-handoff`). 두 기록 모두 YAML에 `md_state` 없음(18:00 연쇄 이후 적재). 기록 status는 완료로 적혀 있으나 verdict 없음 → MD는 완료로 올리지 않음. 산출물 zip 2건·입력 사본 해시 일치(확인). 기록 표기 「사용자 승인, PASS_WITH_LIMITATIONS」: C 원형 결합 + FINAL 무효 시 POLL 유지 채택, B·D 비채택. 수치는 `REPORT.md` 기재(REPORTED). 출하 02 `9e7e91d`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — Ibo 관찰 (2026-12-10 17:53 KST · `WORK-20261210-1800-IBO-UWB`)
- [Ibo] 연구 브랜치 관측(완료 판정 없음). TRACK A `codex/multi-anchor-integration` HEAD `f0e92e5`, 원격 tip도 `f0e92e5`. viz 같은 브랜치 HEAD `57f1700`, 원격 tip도 `57f1700`. Ibo `pushed: unknown`을 MD `ls-remote`로 원격 반영 확인. 출하 02 `9e7e91d`·viz `origin/main` `5362572`·25 Hz 보류 미해제. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## MD 자동 문서화 — UWB A2 RF2 적용·재확인, A1 고정 포트·CPERR (2026-12-10 17:56 KST · `WORK-20261210-0928` 외 3건)
- [UWB] `md_state` 없는 12/10 기록 4건. 기록 status 「완료」여도 verdict 없음 → MD는 완료로 올리지 않음. A2 RF2 이미지 앞 99,640 B `fbba29c6…`·전체 Flash `88402a5b…` 파일 대조. A1 백업 `446d5cbb…`·적용 후 전체 `55fd1d91…` 파일 대조. 프로그램 SHA `67d8be3b…` 이미지 파일은 [미확인]. CPERR 오프라인 2,500프레임·검산 13/13은 결과 파일 대조. 수치는 REPORTED. 연구 채택 아님. 상세는 [[UWB제품기준선_허브]]. IF-4 항목(USB-CDC 우선(기획))은 이번 미수정.

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-10-30 정리)

- [[01_UWB_추종_모듈화_레벨구조도_개정6]]
- [[02_UWB_추종_모듈_통신_인터페이스_명세서_v0_11]]
- [[2026-10-07_UWB_통합_기술_기준서_총합본_v1.0]]
- [[Claude_보드_리소스_UWB_STM32G474]]
- [[GPT_보드_리소스_UWB_STM32G474]]
- [[stm32-canhub-g474re_v1.0]]
- [[UWB STM32G474 Board Resource Report]]
- [[UWB STM32G474 보드 리소스 사용 최종 보고서_GEMINI]]
- [[UWB 데이터 수집·추종 관제 대시보드 시안]]
- [[수량별_모듈_견적서_더로보틱스]]
- [[이브이텍_UWB_추종모듈 미팅 사전공유]]
- [[이브이텍_모듈_견적서_더로보틱스_초안]]
