---
type: project
status: 진행
project: "[[KAIST필드측위_허브]]"
team:
  - 기계
  - HW
  - SW
created: 2026-10-26
updated: 2026-12-11
tags: []
---

# KAIST필드측위_허브

## 1. 개요 및 목표
- 개요: 농가 필드에 설치한 UWB 앵커 + 로봇 태그로 필드 좌표계상 위치를 추정하고 ROS 주행과 연계해 자율주행까지 확장. KAIST(최경환 교수 연구실 / 김지윤 연구원) 공동 R&D와 데이터 수집 기체 제공이 매개.
- 최근 합의 방향(2026-10-29~30, 김지윤 회신 반영): RealSense는 **ROS2 Wrapper → RGB/Depth 토픽 → rosbag2 기록**으로 구현·검증. 안정성 확인 후 농경지 수집 일정을 구체화하고, UWB·기타 센서를 단계적으로 통합해 전체 데이터 수집 파이프라인을 정리.

## 2. 범위 (Scope)
- 현행 프로세스(일정·완성도는 **미정**):
  1. 카메라 ROS2 기반 테스트(프레임 간격·저장 안정성)
  2. 결과 OK → 테스트 필드 확보
  3. 테스트 필드에서 테스트·검증·반복
  4. 자동화까지 확대
  5. 그 사이 센서 데이터 통합 병행
- 장소 가설: 대표는 제주 농경지 검토 중. 초기에는 접근성 좋은 **내륙 기존 테스트 필드**로 안정화 후 실농지로 확대하는 안을 제안(2026-10-29 메일). 내륙 필드는 작물 생육(잎·열매)이 부족해 VLM용 데이터 적합성이 제한될 수 있음 → KAIST에 초기 단계 필요 작물 환경 수준 문의 중.
- 기존: Phase 0 오프라인 측위 PoC(53/53, 미커밋). 수집 구성 A/B/C 비교 완료, 조건부 1순위 A. 제품 UWB 기준선은 동결 유지.
- SSD: **구매 완료**(근거: 김지윤 연구원 2026-11-04 14:34 KST 회신 — Samsung 990 PRO 4TB, 2026-11-05 아침 브리프 기록). **입고·장착·증빙 수령은 미확인/대기**. 현장 장시간 검증 전 단계 승격 금지.

## 3. 일정 및 마일스톤
- 위 ROS2 → 테스트필드 → 자동화·통합 일련 프로세스의 **일정·완성도는 미정**(2026-10-30 본인 확인).
- 참고(구 기록): 올해 데이터 수집·내년 6~7월 시험 목표는 9/16 경영회의 기준이었으나, 현 프로세스 일정으로 재확정되지 않음.
- **1차 데이터 수집(확정)**: 2026-11-30(월) 10:00 KST, 대전 유성구 계산동. MD가 2026-11-20 17:55 KST `[공유] 더로보틱스 일정`을 읽기 전용 조회로 확인(이벤트 `[KAIST] 1차 데이터 수집 (대전 유성구 계산동)`). 종료 12:00은 캘린더상 임시(설명: 종료 시각 미정, 오전으로 임시 설정). 캘린더 수정 없음. 김지윤 11/20 회신·교수님 전달 완료는 캘린더 설명 기재(MD 메일 미재검증).
- 기체: Jetson 수령·카메라/Jetson 장착 완료(10/27). RealSense 프레임 간격 검증 결과 공유(10/29) 후 ROS2 경로로 전환 합의.

```dataview
TABLE status AS "상태", priority AS "우선순위", start_date AS "시작", end_date AS "종료", progress AS "진행률(%)"
FROM "02_프로젝트/00_마일스톤" WHERE type = "milestone" AND project = "KAIST필드측위" SORT end_date ASC
```

## 4. 담당 (팀별 역할)
- 기계: 카메라 위치·짐벌·Jetson 보드함 브라켓
- HW: 데이터 수집 보드 설계·3D 프린팅 지원
- SW: ROS2 RealSense Wrapper·rosbag2 수집, 이후 UWB 등 통합·자동화
- 대외: 이민혁 ↔ 김지윤(MIC). 장소·일정은 KAIST 의견 + 대표 논의로 확정.

## 5. 주요 리스크 및 대응 방안
- 프로세스 일정 미정 → 마일스톤 날짜는 임시·재확정 필요.
- 초기 내륙 테스트 필드 vs VLM용 실작물 환경 요구 불일치 가능 → KAIST 의견 대기.
- 자동화·데이터 통합은 안정적 수집 환경 확보 후 단계 적용(당장 전부 적용하지 않음).
- 제품 UWB 기준선 동결 유지. 연구 경로를 제품에 넣는 결정은 별도.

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
- [x] RealSense ROS2 Wrapper + rosbag2 구현·단기 검증 및 현황 공유 메일 발송(2026-11-02 완료). RGB 프레임 간격 이상: 주요 원인 판단(Jetson 동적 클럭), 부팅 시 클럭 고정 적용(손실 단계 미확인) — 담당: SW
- [ ] KAIST(김지윤) — 초기 수집에 필요한 작물 환경 수준 회신 대기 — 담당: 이민혁
- [ ] 회신·테스트 결과 바탕으로 테스트 필드 장소·일정 대표와 확정 — 담당: 이민혁/대표
- [x] SSD 구매 완료(김지윤 2026-11-04 14:34 회신, 2026-11-05 브리프) — **입고·장착·증빙 수령 대기(미확인)**

## 8. 관련 문서 링크
```dataview
TABLE doc_kind AS "종류", version AS "버전", doc_date AS "날짜" FROM "02_프로젝트/KAIST필드측위/문서" WHERE type = "doc" AND status = "현행" SORT doc_date DESC
```
- [[RealSense_D455_KAIST_외부공유용_2026-11-02]]
- [[RealSense_D455_ROS2_수집환경_검증현황_2026-11-02]]
- [[UWB_STM32_Orin_연동작업_2026-11-03]]
- 관련: [[DP2026-0472_추가설명_회신_총합본|DP2026-0472]] 특허와 병행. [[UWB 필드 측위 및 KAIST 협업 액션플랜]], [[UGV_시스템_아키텍처_및_제어_인터페이스_설계서_v1.3]], [[애로기술(최경환)_농업용UGV_연구제안서_v4]]
- 최신 대외 회신 요지(2026-10-29 발송): ROS2 경로 합의, 농경지 일정은 테스트 후 구체화, 초기 내륙 필드 선호·작물 환경 문의, SSD 감사.
- 최신 대외 발송(2026-11-02): RealSense D455 ROS 2 수집 검증 현황 공유 및 3건 문의(제공 데이터 형식, 추가 SSD 지원, 1차 수집 장소 — 내륙 테스트 필드 vs 제주).

## 9. 노트 목록

> Dataview(제8절)에 안 잡히는 노트·비교표까지 포함한 전체 목록입니다. (2026-11-03 정리)

- [[KAIST 카메라 고정 구조물 사진]]
- [[RealSense_D455_KAIST_외부공유용_2026-11-02]]
- [[RealSense_D455_ROS2_수집환경_검증현황_2026-11-02]]
- [[UGV_Architecture_Baseline_v1.3_compatible]]
- [[UGV_시스템_아키텍처_및_제어_인터페이스_설계서_v1.3]]
- [[UWB 필드 측위 및 KAIST 협업 액션플랜]]
- [[UWB_STM32_Orin_연동작업_2026-11-03]]
- [[애로기술(최경환)_농업용UGV_연구제안서_v4]]

## 게이트 (2026-11-03 갱신)
- **게이트 오픈 (2026-11-04 아침 브리프 기록)**: 김지윤 연구원 회신 수신 2026-11-03 13:30 KST(RE: RealSense 데이터 수집 환경 구축 현황 공유 및 데이터 제공 방식 문의, 최경환 교수님 참조) · 16:28 KST 추가 회신(SSD 990 PRO 4TB 장착 가능 여부 문의). 요지: DB3 원본 유지, 30/15fps 비교 제안, SSD 지원 가능, 장소=과수원 구조(열매 불필요). → ROS2 테스트·필드 준비 시작해도 됨. 본부장 답장 발송 11/03 14:41·18:13 KST.
- **답장 수신 (2026-11-05 아침 브리프 기록)**: 김지윤 연구원 2026-11-04 14:34 KST 회신(RE: Re: RealSense 데이터 수집 환경 구축 현황 공유 및 데이터 제공 방식 문의). 요지: Samsung 990 PRO 4TB SSD 구매 완료, 도착 시 증빙 사진·배송 일정 공유 예정. 게이트는 11/04 오픈 유지. 본부장 답장(원인·결과 메일, PDF 첨부) 11/04 16:45 KST 발송.

- **대기**: KAIST fps 선택, SSD 배송 일정(구매 완료·입고·장착·증빙 미확인). 작물 환경 수준 회신은 기존 대기 유지.
- **오픈 조건**: 해당 회신 수신 → ROS2 테스트·테스트필드 준비 프로세스 시작.
- 알람: 평일 업무시간 메일 감시 루틴이 회신 오면 알림 후 이 게이트를 갱신.

### 11/5 기준 진행
- RGB 프레임 간격 이상: 주요 원인 판단(Jetson 동적 클럭), 부팅 시 클럭 고정 적용. 역검증으로 판단 강화 (손실 단계 미확인)
- 실내 검증: 30fps 60분 수신 통과, 현장 키트 v2.1 리허설 OK, 압축 시험(녹화 중 zstd 27~38% 감소, 누락 0)
- 11/4 결과 메일·보고서 발송 (fps 선택 요청) / KAIST 4TB SSD 구매 (배송 미정)
- 다음: 11/6 과수원 사전 답사 → SSD 60분 저장 시험(무압축, 녹화 중 zstd) → 현장 조건
- 대기: KAIST fps 선택, SSD 배송 일정

### 검토 의견 — Judge (2026-11-03 검토, 2026-11-10 소급 작업 기록(작업 인계서) `RCPT-20261110-1414-JUDGE-KAIST`)
- 성격: Judge red-team **검토 의견**(판정 CONCERN). 이 의견만으로 진행·완료 상태를 바꾸지 않음.
- **지금**: 대상 KAIST 프로젝트 `systemd_auto_collect_design.md`(설계 초안). 1차 CRITICAL 1~4와 재검토 CRITICAL A(카메라 Restart가 record 재시작으로 번질 위험)는 Judge 의견상 **설계상 해소**. MD 확인(읽기 전용): 문서 변경 이력에 2026-11-03 V12 실기 확인(systemd 249.11, `PropagatesStopTo` 사용 가능)·CRITICAL A 설계 반영·§4 `ready.ok` 명시 기재 있음.
- **다음**: V11a(stop 요청 경로)·V11b(SIGKILL→Restart 경로) 실기 시험. PASS 기록 시 Judge 재판정 대상.
- **막힌 것**: V11a/V11b 실기 결과 없음(문서 기준) — 동작 확정 아님. V11b에서 stop 미전파 시 녹화 잔류 가능성 [추정](Judge 의견, A 범위 밖 잔여 시험).

## 지금 (2026-11-17 KST 갱신 · MD 자동 문서화 J1~J7, J6-b 현장 실행·J6-c·저장 위치 절·J6-c 2차/현장·J6-d 제안·J6-e-1·도우미 v5·J6-e 계획·11/12 과수원·J6-e B/C/D·키트 v2.6·J6-e 설치(REPORTED)·계획 G/H·J6-e 3차·1단계(REPORTED)·IF-4 명세 검토·C9/C10)
- 근거: KAIST 봇 작업 기록 `RCPT-20261109-1645`·`RCPT-20261110-1054`·`RCPT-20261110-1240`·`RCPT-20261110-1408`(-KAIST-KAIST, OBSERVED) + MD 읽기 전용 재검증(원격 `ls-remote`, 산출물 sha256 9건 일치). 테스트 수치는 보고서·로그 원문 기준이며 MD 재실행 없음.
- **J1~J1c (11/9) — 시뮬 범위 완료** (verdict DONE): `botbox-stm32` `feat/kaist-jetson-link`에 Jetson 녹화 트리거 수신 서비스·키트 v2.2. `b21f0e2` → `c3a2ee7` → `8004a97`, 원격 tip `8004a97` 일치. J1-c 보고서: 박스 pytest 94 passed / PC 71 passed·23 skipped, shellcheck error 0, visudo parsed OK. Jetson 실기 설치·메인보드 왕복은 범위 밖.
- **J2 (11/10) — 시뮬 범위 완료** (verdict DONE): `feat/jetson-if4-rx`에 IF-4 UART 수신 모니터(`jetson/if4/`), `11a7b99` = 원격 tip 일치. J2 보고서: 박스 if4 42 passed·kaist_trigger 94 passed, PC if4 40 passed·2 skipped. 60초 socket:// 시뮬 PASS는 작업 기록·보고서 기재. 실기 `/dev/ttyTHS1` 수신은 범위 밖.
- **J3 (11/10) — 진행** (verdict PARTIAL): ttyTHS1(UARTA) RX PIO 전환 오버레이 `uarta-pio.dtbo`·적용 블록 전달(12:40). 적용·재부팅은 사용자. 12:53 적용 후 점검 통과는 **사용자 보고**뿐, 원시 출력 파일 없음 [미확인]. 저장소 커밋 없음.
- **J4 (11/10) — C 단계(설치·시뮬레이터 연동 시험) 완료** (verdict DONE, 작업 기록 `RCPT-20261110-1438-KAIST-KAIST`가 1429·1408본 대체; 실 UART 연결·서비스 enable·SSD 시험은 범위 밖): C-1 설치 확인 PASS(13:39, `c1_check2.out`). C-2 첫 시험 `run_134207` NG는 이력 — fps 두 값은 같은 녹화의 서로 다른 지표(analyzer `meas_fps` 29.63/29.64, 카메라 `actual_fps` 약 29.45, 후자는 J4 보고서 기재). 조명 후 재실행 `run_140732` verify OK(meas_fps 30.16). C-3(데몬+mb_sim, enable 없음): ① `run_141049` PASS, ② `run_142730` PASS, ③ 첫 실행 `run_142826` VERIFY_FAIL(이력) → **재실행 `run_143745`(14:37~14:38, Wi-Fi 절전 off·조명 고정) PASS**: `c3_sc3_run2.out`에 녹화기 유닛 active running 유지 → 재시작 데몬 `IDLE -> RECORDING` 이어 받음 → `SUMMARY: OK verify run_143745`, meas_fps 30.00/30.00, miss_est 0/0, 이미지 100.2%. C-4 정리 PASS(14:38:37, `c4r_cleanup.out` eMMC 여유 23G). 데몬 SIGKILL(pid 13817) 기록은 보고서 기재. 근거: 산출물 10건 sha256 일치, 원격 `feat/jetson-if4-rx` = `11a7b99`, 테스트 MD 재실행 없음.
- **J5 (11/10) — 1)·2)·4) 완료, 3) 보류** (verdict DONE, 작업 기록 `WORK-20261110-1629-KAIST-KAIST`가 `RCPT-20261110-1510-KAIST-KAIST` 대체): 1) 재시작 직후 0x430 IDLE 깜빡임 수정, 2) 시험 모드 녹화 중 여유 경고 25 GB, 4) `jetson/README.md` 'Jetson 준비' 절·`uarta-pio.dts`·`extlinux_uartapio.py` → 커밋 `198b173`(`feat/jetson-if4-rx` fast-forward, 원격 tip `198b173` 일치, `11a7b99` 대비 ahead 1·behind 0). 시험(출력 원문): 박스 kaist_trigger 105 passed·if4 41 passed 1 skipped, PC 82 passed 23 skipped·if4 40 passed 2 skipped, shellcheck rc=0·bash -n rc=0. 3) 컬러 `auto_exposure_priority`는 본부장 16:27 지시로 **보류** — realsense-ros 4.58.1 `rs_launch.py`가 해당 launch 인자를 노드에 넘기지 않음(J5 보고서). 현재 장치 값 `False`, `enable_auto_exposure` `True`(16:13 읽기 전용 `ros2 param get`, `a_param.out`). 1) 램프 판단은 펌웨어 소스 기준 [추정].
- **J6-a (11/10) — 녹화 프로토콜 v2 Jetson 측 구현·시험 완료** (verdict DONE, 작업 기록 `WORK-20261110-1746-KAIST-KAIST`): `kaist_trigger`에 VER 0x02 코덱, REC_CMD/REC_ACK 세션 규칙, 0x704 VER 0x01 10 Hz, RAW→rosbag2 sqlite3, `botbox_msgs`, 키트 v2.3. 새 브랜치 `feat/jetson-rec-v2` `132f552` → `d2d826f`(fast-forward, GitHub compare ahead 1·behind 0). 시험(출력 원문): 박스 kaist_trigger 158 passed, if4 41 passed 1 skipped, 루트 318 passed, shellcheck rc=0, SHA256SUMS v2.3/v2.2/v2.1 OK. PC kaist_trigger 131 passed 27 skipped, if4 40 passed 2 skipped. Jetson·보드 실기 시험 없음.
  - **J6-b (11/10) — 설치 계획 단계, 실행 대기** (verdict DONE, 작업 기록 `WORK-20261110-1822-KAIST-KAIST`): `feat/jetson-rec-v2` `7460a75`(fast-forward `d2d826f..7460a75`)에서 RAW 큐를 규격대로 가장 오래된 샘플부터 버리도록 수정하고, OPS_STATE 0x420 오류 집계 빈틈을 수정. Jetson 설치·부팅 자동 실행 계획(`J6_rec_v2_20261110/J6b_plan.md`)과 단계별 명령 블록(`J6b_blocks.txt`: sudo 7개+reboot, sudo 없음 11개, 되돌리기 2개). 시험(출력 원문): 박스 kaist_trigger 163 passed, if4 41 passed 1 skipped, 루트 318 passed, shellcheck rc=0; PC kaist_trigger 135 passed 28 skipped, if4 40 passed 2 skipped. **Jetson에서는 아무것도 실행하지 않음 — 본부장 승인 대기.** 이번 부팅이 uartapio(PIO)인지, Jetson 현재 설치 상태(마지막 기록 `/opt` `11a7b99`·유닛 미설치), orin journal 권한·colcon 유무·apt 인터넷은 [미확인]. 근거: 산출물 sha256 일치(STATUS.md 제외), 커밋 존재 확인.
- **J7 (11/10) — 젯슨 브랜치 안내 문서 반영** (verdict DONE, 작업 기록 `WORK-20261110-1826-KAIST-KAIST`): 세 브랜치 `jetson/README.md` 맨 위와 PC `00_젯슨_브랜치_안내.md`에 브랜치 안내를 추가(문서 커밋만, 각 커밋 diff = `jetson/README.md` 1개). `feat/kaist-jetson-link` `839bda1`, `feat/jetson-if4-rx` `4c29db7`, `feat/jetson-rec-v2` `0aa2c3a`(부모 `7460a75`) — 원격 tip 3건 일치·fast-forward. 브랜치 관계(작업 기록 18:23 대조): link `8004a97` ⊂ if4-rx ⊂ rec-v2, `kaist-vlm` `4a55c2d`(분기점 main `321ccc1`). 현장 사실(같은 모드 버튼 재전송 없음·`~/if4_field` 도구·PIO 적용)은 작업 기록상 "현장 확인(본부장)" 표시 유지, MD 독립 확인 아님 [미확인]. 현재 원격 `feat/jetson-rec-v2` tip은 `0aa2c3a`.
- **J6-b 실행 (11/11) — 젯슨 설치·부팅 자동 실행 완료 (현장 보고, REPORTED)** (작업 기록 `WORK-20261111-1037-KAIST-KAIST`; 승인 1단계 기록 `WORK-20261111-0908-KAIST-KAIST`는 이 기록으로 대체): 승인 1단계 PC-1(tar 해시 PC=젯슨 일치)·N-0~N-4 통과(09:03~09:04, 0908 기록 기재). 이후 본부장 VNC 실행 보고 — 시험 1(09:42) START 지연 7.396 s → OK/RECORDING, kaist-stop 후 OK/VERIFY_OK(첫 STOP부터 8 s) / 재부팅(09:50) enabled·active, NRestarts 0 / 시험 2(10:11) OK/VERIFY_OK(첫 STOP부터 8 s, 녹화 약 17 s). 현장에서 보드 HB 0x702가 1 Hz(규격 10 Hz)여서 `/etc/kaist-trigger.conf` `hb_offline_ms` 500→1500으로 변경. 원시 출력은 본부장 보관으로 MD 미확인 → 근거 등급 REPORTED(`J6_rec_v2_20261110/J6b_report.md` 2절).
- **J6-c (11/11) — `hb_offline_ms` 기본값 1500·rec_cmd health 변경 journal 로그** (verdict DONE, 같은 작업 기록): `feat/jetson-rec-v2` `3d20cdc`(코드 + 시험 `test_j6c.py` 5개, 부모 `0aa2c3a`) → `f4e5f6f`(안내 문서), `feat/kaist-jetson-link` `a91a1fd`, `feat/jetson-if4-rx` `a671884`(각 `jetson/README.md` 안내 갱신, fast-forward). 시험: 박스 kaist_trigger 168 passed·if4 41 passed 1 skipped·루트 318 passed(작업 기록 기재), PC kaist_trigger 140 passed 28 skipped·if4 40 passed 2 skipped·루트 1 failed 317 passed(`test_matches_firmware_c`는 Core/ 소스·gcc 필요, 이번 변경과 무관 — `J6_rec_v2_20261110/pc_pytest_3d20cdc.txt` 원문 확인). 재설치 블록 `J6_rec_v2_20261110/J6c_reinstall_blocks.txt`는 작성만, **젯슨 재설치는 실행하지 않음(승인 대기)**.
- **젯슨 저장 위치 절 (11/11)** (verdict DONE, 작업 기록 `WORK-20261111-1043-KAIST-KAIST`): `J6_rec_v2_20261110/J6b_report.md` 9절, 세 브랜치 `jetson/README.md`(`c10c1f6`·`fa79ee0`·`0d8be61`, 각 커밋 diff = `jetson/README.md` 1개), PC `00_젯슨_브랜치_안내.md`에 저장 위치 표 추가. `7460a75` 코드·`J6b_blocks.txt`로 17행 대조, 7칸 수정(실전 경로 `/data/bags/YYYYMMDD/run_HHMMSS`, 시험 모드 삭제 범위 등). `/etc/kaist-trigger.conf.bak.hb500`·`~/if4_field` 도구 존재는 현장 보고뿐 [미확인].
- 근거(MD 읽기 전용 재검증, 2026-11-11 10:51 KST): 커밋 7건 로컬 객체 존재·부모 일치. 원격 tip(`ls-remote`) `feat/jetson-rec-v2` `c10c1f6`·`feat/kaist-jetson-link` `fa79ee0`·`feat/jetson-if4-rx` `0d8be61` = 1043 기재와 일치, 1037 커밋 3건은 각 tip에 포함(ancestor) 확인, `main` `321ccc1` 그대로. 산출물 sha256: 1043 기재 4건 일치. 1037 기재 7건 중 4건(tar·`j6c.bundle`·`pc_pytest_3d20cdc.txt`·`J6c_reinstall_blocks.txt`) 일치, `J6b_report.md`·`00_젯슨_브랜치_안내.md`·`STATUS.md` 3건은 이후 1043 갱신으로 현재값 = 1043 기재값. 현재 원격 `feat/jetson-rec-v2` tip은 `c10c1f6`. 테스트 MD 재실행 없음.
- **J6-c 2차 (11/11 오후) — FAULT 10 s 재점검·ASCII health journal 로그, SSD 마운트 가드·키트 v2.4** (verdict DONE, 작업 기록 `WORK-20261111-1530-KAIST-KAIST`): `feat/jetson-rec-v2` `89da738`(FAULT 동안 10 s 재점검) → `562ec43`(안내) → `da1b3ea`(SSD 모드는 실제 `/data` 마운트일 때만 녹화, 키트 v2.4) → `5756939`(안내), `feat/kaist-jetson-link` `b0fa803`→`2993225`, `feat/jetson-if4-rx` `9fd4188`→`cc5ae6a`(각 `jetson/README.md` 안내). 시험: 박스 kaist_trigger 191 passed·if4 41 passed 1 skipped·루트 318 passed(작업 기록 기재), PC kaist_trigger 158 passed 33 skipped·if4 40 passed 2 skipped·루트 1 failed 317 passed(`test_matches_firmware_c` 환경 문제, 이전과 같음 — `J6_rec_v2_20261110/pc_pytest_da1b3ea.txt` 원문 확인). 재설치 tar `kaist_jetson_da1b3ea.tar`·블록 `J6c_blocks.txt` 작성(기록 시점 미실행). SSD 장치·fstab·HB 값은 본부장 보고(REPORTED).
- **J6-c 1단계 (11/11 15:4x) — 진행** (verdict PARTIAL, `WORK-20261111-1550-KAIST-KAIST`): 블록 수정 커밋 `41c09a6`(SSD-3 install-kit 줄 삭제·순서·S-3 머리, diff 1파일). 젯슨에서 D-1(읽기 전용 진단)·PC-1(tar 복사)·N-1(풀기·비교)만 블록 그대로 실행 — 원시 출력 `j6c_run/D-1_out.txt`(rc=2, clock_locked true, ssd false, 부팅 14:38:52 rc=1 → 14:39:51 rc=2)·`PC-1_out.txt`(PC=젯슨 tar sha256 `1a5a6464…e975` 일치)·`N-1_out.txt`(SHA256SUMS OK) MD 확인. sudo 단계(S-1~)는 이 기록 범위 밖.
- **J6-c 현장 결과 (11/11 16:03~16:36, REPORTED)** (verdict PARTIAL, `WORK-20261111-1645-KAIST-KAIST`, 코드 변경·커밋 없음): 본부장 VNC 실행 보고 기준 SSD 실전 설치·T-1 통과 — T-1(16:03) START 지연 8.141 s, 녹화 약 15 s, OK/VERIFY_OK(첫 STOP부터 6 s), `/data/bags/20261111/run_160335` `bag_0.db3` 1.6 GB, verify OK(fps 30.10, miss_est 0/0). **T-2(16:10:46~16:35:54, 약 25분) verify NG** — 녹화 1499.5 s·142 GB·db3 6개(약 96 MB/s), kaist-stop 6.9 s·최종 응답 8.6 s(45 s 기준 통과)·검증 1.66 s, color 44999/45000(miss_est 1, 최대 간격 66.757 ms)·depth 45000/45000 → FAILED/VERIFY_FAIL/RECORDER_ERROR. 원시 출력은 사용자 보관, MD는 `J6c_report.md` 10절과 대조만.
- **J6-d 녹화 상태등 — 조사·제안 단계(완료 아님)** (verdict PASS(조사), `WORK-20261111-1625-KAIST-KAIST`, 커밋 없음): `J6_rec_v2_20261110/J6d_led_proposal.md` — 현재 보드는 젯슨이 혼자 닫은 세션을 버튼 STOP 전까지 모름. 추천: 안 B(젯슨이 최종 REC_ACK 자발 송신) + 안 A(보드가 0x704 RUN 이탈 감지). 채택은 본부장 결정·동료 합의·규격 v0.12 한 줄 필요. 새 보드 펌웨어(0x421/0x431) 동작은 소스 없음 [미확인].
- **J6-e-1 verify 3단계 판정 GOOD/USABLE/NG·키트 v2.5 (11/11 17:xx) — 코드·시험 완료, 젯슨 미설치** (verdict DONE, `WORK-20261111-1730-KAIST-KAIST`, 작성 KAIST 봇(모듈화·젯슨 연동)): `feat/jetson-rec-v2` `1adbcae`(부모 `41c09a6`, 3단계 판정·`analyze_bag_meta.py`·`kaist-verify`·session.json `verify_grade`) → `ef3b884`(Windows 호환 시험 수정). 시험: 박스 kaist_trigger 238 passed(test_j6e_grade 47, T-2 = GOOD 판정; 원문 `box_pytest_ef3b884.txt` 17:43 깨끗한 worktree 재실행, sha256 확인 — MD 17:5x 재검증)·if4 41 passed 1 skipped·루트 318 passed(작업 기록 기재), PC 원문 `pc_pytest_ef3b884.txt` kaist_trigger 201 passed 37 skipped(합계 238)·if4 40 passed 2 skipped·루트 1 failed 317 passed(같은 환경 문제). **젯슨에는 아직 설치하지 않음** — 재설치 블록·tar는 LED(J6-d) 결정 뒤.
- 근거(MD 읽기 전용 재검증, 2026-11-11 17:41 KST): 커밋 11건 로컬 객체 존재·부모 일치. 원격 tip(`ls-remote`) `feat/jetson-rec-v2` `ef3b884`(1730 기재와 일치; 1530·1550 커밋은 포함(ancestor) 확인), `feat/kaist-jetson-link` `2993225`·`feat/jetson-if4-rx` `cc5ae6a`(1530 기재와 일치), `main` `321ccc1`·`kaist-vlm` `4a55c2d`·`jr-japan` `306bb5a` 그대로. 산출물 sha256: 1530 기재 9건 중 6건 일치, `J6c_blocks.txt`(현재값 = 1550 기재)·`J6c_report.md`(현재값 = 1645 기재)·`STATUS.md`는 이후 기록의 갱신으로 불일치. 1550 4건·1625 1건·1645 1건 일치(각 `STATUS.md`는 이후 갱신). 1730은 YAML 머리 없이 한 줄 형식(문자열로 읽음, 산출물 해시 없음). 테스트 MD 재실행 없음.

- **젯슨 수동 변경 a–d (11/11~11/16, REPORTED)** (작업 기록 `WORK-20261116-1130-KAIST-KAIST`, 젯슨 접근·재확인 없음): 사용자 보고 — (a) `~/.local/bin/kaist` v5(sha256 앞 8자 `d5281dd7`), (b) `/etc/kaist-trigger.conf` `test_mode=false`, `hb_offline_ms=1500`, `link_lost_s=2.0`, (c) `/data/bags` 소유 orin, `kaist-recorder@.service.d/10-data-mount.conf`(`After=data.mount`), (d) `run_141901` bag 목차 복구(`metadata.yaml.empty` 백업), `bag_meta` → `bag_meta.broken_powercut`. 저장소 `jetson/tools/kaist` blob sha256은 아래 재검증에서 확인. 젯슨 경로의 동일 여부와 conf·마운트·복구는 MD 미확인(REPORTED).
- **11/12 과수원 필드 녹화 (REPORTED, 실측 검증 아님)** (같은 작업 기록): 녹화 7건, 실제 순서 `run_135504`(복숭아·약) → `run_135239`(복숭아·강) → `run_141534`(배·강, 진흙에 빠져 중단) → `run_141901`(배·강, 이어서, 끝 4초 손실) → `run_135930`(배·약) → `run_141828`(사과·약) → `run_143305`(사과·강). 합계 41분 27초, 원본 252.8 GB(젯슨 SSD 보관), 전부 verify OK, 누락 0 — 수치는 작업 기록 기재이며, 로컬 `share_field_20261112/summary.txt` 문구와 일치하나 원본 bag·젯슨 실측은 MD 미확인. 현장 인터넷 없음 → 폴더 시각은 실제 시각이 아님(작업 기록). 문제 5건은 아래 '막힌 것'.
- **도우미 v5·J6-e 계획 (11/16) — 커밋·원격 반영, 구현 없음** (verdict DONE은 계획·헬퍼 커밋 범위, 같은 작업 기록): `feat/jetson-rec-v2` `93dbd7a`(부모 `ef3b884`, `jetson/tools/kaist` 모드 100755·LF, sha256 `D5281DD7C49428D265B4263C37BD1CB64B980AE671AE4AFE0D3C09303DF62861`, 함께 `jetson/tools/.gitattributes` 추가) → `29bcc7c`(부모 `93dbd7a`, `jetson/j6e/J6e_plan.md`만 추가, 계획만·구현 없음). 원격 tip(`ls-remote`) `29bcc7c` 일치. PC 사본 `J6_rec_v2_20261110/J6e_plan.md` sha256 `27451DA447A80F8C24508DBCB6ED0ABF9294F7D9703130BE635414347C89B50E` = 저장소 blob. 우선순위 제안: C(SSD 모드 녹화 삭제 금지) > B(STOP 후 sync+metadata 검사) > D(`events.csv` fsync) > E(journald 영구 저장) > A(부팅 번호 정렬) > J6-e-2 나머지. J6-e 구현은 사용자 승인 대기. 작업 기록 기재 시험(박스 `kaist_trigger` `ef3b884` 코드 237 passed 1 skipped, J6-e-2 WIP stash 별도 worktree 248 passed 1 skipped·미커밋)은 MD 이번 재실행 없음.
- 근거(MD 읽기 전용 재검증, 2026-11-16 11:32 KST): 커밋 2건 로컬 객체 존재·부모 일치. 원격 `feat/jetson-rec-v2` tip `29bcc7c`(`ls-remote`) = 기재와 일치, `93dbd7a`는 tip에 포함(ancestor). 산출물 sha256 3건 일치(`jetson/tools/kaist`, `J6e_plan.md`, `STATUS.md` — STATUS는 대조만, 미수정). 필드 수치·젯슨 수동 변경은 REPORTED(실측 검증 아님).

- **J6-e B·C·D 구현·키트 v2.6·도우미 v6 (11/16) — 코드·박스 시험 완료, 젯슨 미설치** (verdict DONE은 코드·블록 작성 범위, 작업 기록 `WORK-20261116-1156-KAIST-KAIST`): `feat/jetson-rec-v2` `b4da016`(부모 `29bcc7c`, B: STOP 끝·검증 뒤 sync 후 최종 REC_ACK, `metadata.yaml` 비거나 없으면 verify NG `index_missing`, C: SSD 모드 삭제 방어, D: `events.csv` 줄마다 fsync·NUL 무시, 키트 v2.6, 도우미 v6) → `2faf442`(부모 `b4da016`, `jetson/j6e/J6e_blocks.txt`만 추가). 원격 tip(`ls-remote`) `2faf442` 일치. E·HB는 블록만(E-1 journald `Storage=persistent`·`SystemMaxUse=500M`, HB-1 읽기 전용 확인) — 이 커밋들에 기능 구현 아님. 박스 시험 원문 확인: `box_pytest_b4da016_kaist_trigger.txt` 265 passed(sha256 일치), `box_pytest_b4da016_if4_root.txt` if4 41 passed 1 skipped·루트 318 passed(sha256 일치). 블록 구문(`bash -n`)은 작업 기록 기재, MD 미재실행. **젯슨에는 설치·블록 실행하지 않음** — 사용자 검토 대기(실기 완료 아님). 블록 순서: D-0(읽기 전용, `run_135043` 원인) → PC-1 → N-1 → S-1 → S-2 → N-H → N-2 → T-1 → HB-1 → E-1 → 재부팅 → N-3, 되돌리기 R-1·R-E. 키트 수정은 원인이 키트일 때만. J6-e-2 WIP stash는 유지·미혼합(작업 기록). 커밋 메시지에 Approved 2026-11-16 11:39 기재.
- 근거(MD 읽기 전용 재검증, 2026-11-16 11:59 KST): 커밋 2건 로컬 객체 존재·부모 일치. 원격 `feat/jetson-rec-v2` tip `2faf442`(`ls-remote`) = 기재와 일치, `b4da016`은 tip에 포함(ancestor). 산출물 sha256 6건 일치(`kaist_jetson_b4da016.tar`, `J6e_blocks.txt`=저장소 blob, `jetson/tools/kaist` v6, pytest 원문 2건, `STATUS.md` — STATUS는 대조만, 미수정). 젯슨 실기 없음.

- **J6-e 젯슨 설치 (11/16 14:02~14:15, 사용자 VNC, REPORTED, 실측 검증 아님)** (verdict DONE은 설치 보고 반영·계획 갱신 범위, 작업 기록 `WORK-20261116-1421-KAIST-KAIST`, 원시 출력은 사용자 보관·MD 미확인): D-0 원인(나) — `~/.bash_history` 1928행 `kaist clean run_135043`, 당시 설치본은 `da1b3ea`. S-1 백업 `/var/backups/kaist-j6e-20261116_140238`, 해시 4개 일치, 설정 해시 `aea74690…` 유지. S-2 새 해시 7개 일치·권한 0755, 설정 해시 같음, health BOOT → READY. N-H 도우미 v6(`a392d04d`), v5는 `~/.local/bin/kaist.v5.bak`. N-2·HB-1은 생략, S-2 직전 stats `tx_hb`·`hb702_rx` 1분 600씩 → 10 Hz(REPORTED). **T-1** `run_140715` 29.8 s: sync 0.004/0.016 s, `metadata.yaml` 3개 OK, `--cleanup`·삭제 없음, 그러나 grade=NG(color 누락 1/886, consec 1, 0.1129 % > 0.1 %) → FAILED/VERIFY_FAIL → 계획 G. E-1 백업 `/var/backups/kaist-journald-20261116_140943`, persistent 500M, `--flush` 후 재부팅. N-3 `list-boots` 2·`-b -1` 있음, NRestarts 0, FAULT → DEGRADED 10 s, 14:14:28 `kaist-trigger` stop timeout(녹화 아님) → 계획 H.
- **계획 G·H 추가 (11/16) — 문서 커밋만, 구현 없음**: `feat/jetson-rec-v2` `7f2c41d`(부모 `6e31539`, `jetson/j6e/J6e_plan.md`·`J6e_blocks.txt`만 변경, 코드 변경·시험 없음). 원격 tip(`ls-remote`) `7f2c41d` 일치. PC 사본 sha256은 저장소 blob과 일치. G: 짧은 녹화 비율 기준에 최소 허용치 — 계획 문서 제안은 안 1(`miss_est <= 3`이고 `max_consec <= 1`이면 USABLE). H: 종료 timeout(SIGTERM·`TimeoutStopSec`), 읽기 전용 블록 H-0. 남은 순서 G → H → A → J6-e-2. G·H 구현은 다음 지시 대기.
- 근거(MD 읽기 전용 재검증, 2026-11-16 14:25 KST): 커밋 `7f2c41d` 로컬 객체 존재·부모 `6e31539` 일치. 원격 `feat/jetson-rec-v2` tip `7f2c41d`(`ls-remote`) = 기재와 일치, `6e31539`·`2faf442`·`b4da016`은 tip에 포함(ancestor). `2faf442`와 `7f2c41d` 사이 중간 커밋 `6e31539`(12:07 KST, `J6e_blocks.txt` S-2에 `analyze_bag_meta.py`·`kit_bag_info.py` 0755 설치 추가)는 별도 작업 기록 없음. 산출물 sha256 3건 일치(`J6e_plan.md` `407696F8…BE2E57`, `J6e_blocks.txt` `C2512422…B3441A`, `STATUS.md` `2C3117BA…FD44E3` — STATUS는 대조만, 미수정). 블록 구문(`bash -n`)은 작업 기록 기재, MD 미재실행. 젯슨 설치 수치·로그는 REPORTED(실측 검증 아님).

- **J6-e 3차·1단계 설치·시험 (11/16 17:43·11/17 09:30, 사용자, REPORTED, 실측 검증 아님)** (verdict DONE은 설치·시험 보고 반영 범위, 작업 기록 `WORK-20261117-0941-KAIST-KAIST`, 원시 출력은 사용자 보관·MD 미확인): 3차 설치본 `c44e0db`(백업 `/var/backups/kaist-j6e3-20261116_174340` 기재). 1단계 tar `d84cdf9`, 블록 C7 `086181f`(백업 `/var/backups/kaist-j6e3s1-20261117_093025` 기재). 커밋 사슬 C1 `d174416`(16:36) → C2 `4ddd2f2` → C3 `c44e0db`(17:23, 설치 보고 시각 17:43) → C4 `98840fa` → C5 `3e70b51`(11/17 08:57, 도우미 v8) → C6 `d84cdf9`(09:09, selftest·manifest) → C7 `086181f`(09:10, 부모 `d84cdf9`). 원격 `feat/jetson-rec-v2` tip(`ls-remote`) `086181f` 일치(C1~C6는 ancestor).
  - sync=fail 원인·해결(REPORTED): 종료 때 `/data`가 서비스와 병렬 언마운트(유닛에 `After=data.mount` 없음) → eMMC 빈 마운트 지점에 닿아 Errno 13. 유닛에 `After=data.mount`만 추가(`Requires` 없음). N-9에서 서비스 정지 18:08:11.920 → `/data` 언마운트 18:08:11.922 기재.
  - 3차 시험(REPORTED): T-5 `run_B0001-01_175816` 37 s GOOD; T-6/T-6b 이어받기 B0001-02 76 s GOOD, unsolicited 0, 98.3 %는 비율 분모(main bag Duration) 문제·누락 0; T-7/T-7b `camera_or_meta_lost`, unsolicited ACK 2 s 간격, 보드가 수동 버튼에 스스로 닫음(STOP 안 옴); S-9/N-9 SHUTDOWN rc=0 sync=ok, metadata.yaml 3개, boot_no 1→2, AUTOVERIFY GOOD, STOP 결과 유지.
  - 1단계(REPORTED): 도우미 v8 `dfbafff5`, manifest `07000ef5`, `kaist selftest` OVERALL PASS 8/0/0/0, board-hz 10.0, 수정 1(`run_B0001-04_180707`)·수정 2(`run_B0001-03_180318`) 표시 확인.
  - 시험 단계 규칙(11/16 도입, 작업 기록): 1 표시/도우미/로그 문구 = 설치 + 짧은 녹화 1번, 2 시작/정지/검증 = + 수동 정지, 3 재시작/이어받기 = + 서비스 재시작 1번, 4 종료 처리/유닛 = + 전원 끄기 1번. 계획마다 맨 앞에 "시험 단계 + 이유".
  - `kaist selftest`: 젯슨에서 한 줄(읽기 전용, sudo·sleep 없음)로 설치 해시(manifest, 설치 때마다 갱신, 목록 밖 파일 WARN)·유닛·conf·서비스·`/data`·보드 Hz(stats 줄 2개, 미만 SKIP)·health·최근 세션 — 작업 기록 기재, MD 젯슨 미실행.
- 근거(MD 읽기 전용 재검증, 2026-11-17 09:43 KST): 작업 기록 sha256 `4FB88D186DE4D9128DCF0EB254F0DF7FC4D931DF2CA4F0C41F04A070CFFAC957` 일치. 커밋 7건 로컬 객체 존재·부모 사슬 일치(C7 부모 = C6). 원격 tip `086181f` 일치. 산출물 sha256 4건 일치(`kaist_jetson_c44e0db.tar` `DF69F4C6…DC43F4`, `kaist_jetson_d84cdf9.tar` `7CE3DFCF…15DFA57`, `J6e_blocks.txt` `FAEEA66A…BCB5A0C`, `STATUS.md` `2EF0BC3F…6A2998` — STATUS는 대조만, 미수정). 박스 시험(C3 384 / C5 393 / C6 401 / tests/kaist 3 passed)은 작업 기록 기재, MD 미재실행. 젯슨 설치·시험 수치는 REPORTED.

- **IF-4 명세 v0.11 정합 검토·C9/C10 (1048, 커밋·산출물은 MD 재검증, 젯슨 미실행)** (verdict DONE은 검토·커밋·블록 작성 범위, 작업 기록 `WORK-20261117-1048-KAIST-KAIST`): 읽기 전용 명세 대조 결과는 작업 기록 기재 — HB 배치·노드 ID 일치, KAIST 확장 ID(0x420/0x421/0x430/0x431, 0x440~0x442 UART 전용) v1.0 등록 권고, UART 921600 충족, USB-CDC는 핀 충돌(CAN1·USART1)로 HW 변경 필요. **Q1~Q3 A안은 잠정(KAIST 제안·사용자 미확정)** — 기록에 사용자 판정 근거 없음. 같은 시각(09:58) 이민혁 판정은 PDoA LR NVM save(1000)이며 IF-4 A안 채택 근거로 보지 않음. KAIST Q3 회신 시 재검토 기재.
  - C9 `ad1d791`(부모 `086181f`, 10:46): 도우미 v9 — 0x702 state 2를 'board alive (fw sends RUN fixed) [state=2]'로 표시, selftest board-err WARN(+10/24h 또는 255, FAIL 아님, relink reset 무시). C10 `d2d7a00`(부모 `ad1d791`, 10:46): 1단계 블록 PC-5·S-11·N-11(녹화 제외)·R-5. 원격 `feat/jetson-rec-v2` tip(`ls-remote`) `d2d7a00` 일치. **C10 블록은 젯슨에서 아직 실행하지 않음**(작업 기록).
  - ROS 2 브리지 계획(미구현): 별도 노드 `kaist-botbox-bridge`(rclpy)가 서비스 로컬 소켓으로 NAV/HB/OPS를 받아 `/botbox/nav/odom`(`nav_msgs/Odometry`)·`/botbox/nav/state`·`/botbox/ops_state`·`/diagnostics` 발행, seq 하한선 피팅 시각, bag_meta에 함께 녹화. 펌웨어 선행 기재: 0x410(명세), 0x411, SHADOW→0x412, NAV on UART4, `fw_build`/`proto_ver` 번호(UWB 봇 v1.0, 11/30).
  - 모듈화 허브 겹침: 어제 5절(방향 enum·0x240 주기)과는 모순 없음. 모듈화 허브 'IF-4: USB-CDC 우선(기획)'과 이번 USB-CDC 핀 충돌 지적은 겹치나, 기획 문구는 이번 기록만으로 수정하지 않음.
- 근거(MD 읽기 전용 재검증, 2026-11-17 10:50 KST): 작업 기록 sha256 `676884D23E7A17DBC6344FEE9B7E22F00401A3D761C961E798636F0DF137F161` 일치. 커밋 2건 존재·부모 일치. 원격 tip `d2d7a00` 일치. 산출물 sha256 일치(`kaist_jetson_ad1d791.tar` `F65669FF…16E5091`, 저장소 `jetson/tools/kaist` `D5FB020A…AAC896`, `MANIFEST.sha256` `E176591E…A7DB6E`, `J6e_blocks.txt` `BD223A29…129B21`). 박스 시험(C9 410 passed 등)은 작업 기록 기재, MD 미재실행. STATUS.md 미수정.
- **모듈화 허브 5절**: 어제 반영분(enum 일치, 0x240 default OFF·250ms·최대 4 Hz, 명세 5 Hz는 납품 프로파일)과 이번 IF-4 검토는 대상이 달라 모순 없음. 모듈화 허브 미수정.

## MD 자동 문서화 — 1차 수집 일정·C27 산출물 (2026-11-20 17:56 KST · `WORK-20261120-1753-IBO-KAIST`)
- [KAIST] Ibo 18:00 관찰 기록(OBSERVED, verdict 없음, STATUS 미수정). 1차 수집 일정은 위 3절·공유 캘린더 확인(종료 12:00 임시).
- C27 산출물 5건 sha256 일치(`J6_rec_v2_20261110`: `JW_blocks.txt` `F9EE164B…23F4`, `JT_blocks.txt` `2DAA2DBB…034C`, `kaist_jetson_c5d5cee.tar` `8331B8EA…8262` 1,945,600 B, `kaist_jetson_bca3bec.tar` `517589C5…45F7`, `kaist_jetson_c22.tar` `41EED048…A19`). 블록 머리말은 C27 화면(kaist-web)만, 11/20 승인(pt53u), 소유자 지시 전 실행 금지. **설치·실행 완료로 보지 않음.**

## MD 자동 문서화 — Ibo 관찰 (2026-12-01 18:00 KST · `WORK-20261201-1755-IBO-KAIST`)
- [KAIST] Ibo 18:00 관찰 기록(OBSERVED, verdict 없음). `C:\Users\ryan\projects\KAIST\STATUS.md`는 읽기 전용만 확인(mtime 2026-11-20 15:48:01 KST, sha256 `B4E00C2C…7F78CF3`)했고 **미수정**.
- 산출물 2건 sha256·크기 일치(VERIFIED, mtime 2026-12-01 17:33 KST): `OrinNano/kit_v211_install.sh` `304836DECA96B3114464492804BB98DBE8367CB07A97F63D24B78846E0A9DB12` 54,171 B; `OrinNano/OrinNano_setup_guide_ko.md` `06060059D941F0B38CD697C507E4D30DFD56C1C94B696B3AECB8BDFEF0D53E00` 86,935 B. 가이드 제목은 「KAIST 현장 녹화 키트 — Jetson Orin Nano 재현 셋업 가이드」(작성 2026-12-01, 키트 v2.11 설치 스크립트와 짝).
- 11/30 1차 수집 관련: 이 기록에는 수집 결과·일정 갱신이 없음. 허브 3절의 11/30 10:00 일정은 11/20 캘린더 확인분 그대로(이번 미재조회). 가이드 본문의 「11/30 필드 배포본」「11/30 필드, KAIST 반납」「11/30 운용 상태」등은 문서 기재(REPORTED/[미확인], MD가 현장·STATUS로 재검증하지 않음). 가이드가 인용한 `7744f6c`·`0722360` 원격 반영·젯슨 실설치·박스 시험 수치도 이번 미검증(REPORTED). 설치·실행 완료로 보지 않음.

## MD 자동 문서화 — Ibo 관찰 (2026-12-11 17:57 KST · `WORK-20261211-1755-IBO-KAIST`)
- [Ibo/KAIST] `WORK-20261211-1755-IBO-KAIST`(1,506 B, sha256 `0981E99C…3E8A`, OBSERVED, verdict NONE). KAIST `STATUS.md` 최종 수정 13:47 KST, 13:22 기록의 sha256_after와 다름 → 이후 재수정.
- [KAIST] MD 읽기 전용 sha256: 현재 `STATUS.md` `DB793F04…078B`(98,631 B, mtime 13:47:14) = Ibo 기재값. 13:22 기록 `WORK-20261211-1322-KAIST-KAIST`의 sha256_after `07EC37D4…C920` = 백업 `STATUS.md.bak-20261211b`(mtime 13:22:29). `STATUS.md.bak-20261211c` `F685DAB1…7C77`(mtime 13:28:10). 세 값 모두 기록과 일치 — VERIFIED. **STATUS.md 미수정.**
- [KAIST] 13:22본(bak-b) → 현재 diff: 676→680줄, 삭제 없음. 13:28 수정(+3줄): 「우선순위 (본부장 지시 12/11)」 블록 추가(1) KAIST 최우선 UWB Multi-Anchor 측위, 개발 현황 [미확인]; 2) C25/C27 현장 젯슨 설치·v3 설계 승인·구현은 (1) 이후), v3 설계·C27·C25 줄 끝에 「→ 12/11: UWB Multi-Anchor 측위 완료 후 진행」. 13:47 수정(+1줄): 1) 아래 「최우선 선행 조건 「12/11 본부장 지시」: UWB 앵커를 맵처럼 배치해서 로봇 위치를 실시간으로 표시하는 기능(Multi-Anchor 측위) 개발이 최우선 선행 조건이다.」 추가, 0x241 허브 repo 확인 보류 TODO 끝에 「→ 선행 조건: UWB Multi-Anchor 측위 (12/11 본부장 지시)」. 본부장 지시 내용은 STATUS·작업 기록 기재(REPORTED).
- [KAIST] `projects/KAIST/WORK-20261211-1322-KAIST-KAIST.md` sha256 `51736548…AF1D` 일치(VERIFIED), md_state pending. md_inbox에는 없음 → 이번 처리 대상 아님, 파일 미수정.

## 다음
- **남은 일 (1048)**: (a) 사용자가 C10 블록 PC-5/S-11/N-11 실행(1단계, 녹화 없음), (b) ROS 브리지 계획은 펌웨어 선행(0x410·0x411·SHADOW→0x412, UART4 NAV, 번호 체계).
- **남은 일 (0941, 일부 유지)**: (a) 다음 4단계 변경과 함께 키트 `stop_reason=system_shutdown`, (b) 수정 3(녹화 중 Why)은 다음 녹화에서 확인. (c) 0x702 표시·board-err는 C9 도우미에 반영됐으나 젯슨 미적용·펌웨어/동료 측은 1048 (b)와 연계.
- (이력, 0941, REPORTED) J6-e 3차(`c44e0db`)·1단계(`d84cdf9`/`086181f`) 설치·시험 통과 보고. 이전 계획 G·H '구현은 다음 지시 대기'(1421)는 이 3차 시험 보고(T-5 GOOD, S-9/N-9 sync=ok)로 대체. 구현 세부는 작업 기록 기재, MD 코드 재독 없음.
- (이력, 1421, REPORTED) J6-e 젯슨 설치(14:02~14:15, 사용자 VNC) 및 D-0 원인(`kaist clean run_135043`). 이 기록의 커밋 `7f2c41d`는 문서만, 코드 변경 없음.
- (이력, 1130·1156) J6-e B·C·D 코드는 `b4da016`, 블록은 `2faf442`→`6e31539`(작업 기록 없음)→`7f2c41d`.
- 결정 필요(1645): verify 허용 기준 — 프레임 1개 누락으로 NG 판정됨(T-2). J6-e-1 3단계 판정(GOOD/USABLE/NG)이 대안으로 코드·시험 완료(1730, T-2 = GOOD) — **젯슨 설치는 LED 결정 뒤**.
- 결정 필요(1625·1645): 녹화 중 젯슨이 세션을 혼자 닫을 때 보드 알림 — J6-d 안 B(최종 REC_ACK 자발 송신)+안 A. 본부장 결정·동료 합의·규격 v0.12. 동료 메시지 초안은 `J6d_led_proposal.md` 5절(발송은 사용자 승인 뒤).
- 30 s 넘는 백그라운드 검증 경로 실기 확인(T-2 검증 1.66 s라 경로를 타지 않음, 1645).
- D-1 유닛 패턴 `jetson_clocks*`가 `jetson-clocks.service`를 못 잡음 → 패턴 수정 여부 결정(1550).
- (이력) J6-c 재설치·SSD 전환: 2026-11-11 오후 `J6c_blocks.txt`로 현장 설치·T-1 통과(REPORTED, 1645). 이전 계획 `J6c_reinstall_blocks.txt`(1037·1043).
- 계획 T0 "kaist-check --quick rc 0" 기준을 시험 모드에서는 rc 2 허용으로 수정(작업 기록 1037). SSD 모드·장시간 녹화 시험, J5 3번, D4/D6/D7 남음.
- (이력) J6-b 실행: 2026-11-11 현장 완료(REPORTED, 위 '지금'). 당초 순서 `J6b_blocks.txt`(N-0 → S-0 → PC-1 → N-1 … S-5 → N-9). RAW 실수신 시 drop-oldest·seq 실기 확인, SSD 장착 후 장시간 측정. 이전 항목: J6-b(Jetson 실기): rosbag2_py 실기록, `botbox_msgs` colcon build, ros2 bag info/play, MCAP 플러그인 유무, 30분 SSD 녹화 STOP→파일 닫힘·검증 시간(45 s / 30 s), START 지연(D6), 키트 v2.3 설치·실제 UART. 보드 펌웨어는 LEN>8을 받지 못해 업데이트 필요.
- J4·J5 후속: Jetson 재설치(`11a7b99` → `198b173`)는 본부장 확인 후. 실 UART `/dev/ttyTHS1` 연결(메인보드 0x420 이후, `/etc/kaist-trigger.conf` device 변경)·`kaist-trigger.service` enable, SSD 마운트 후 SSD 모드·60분 시험, 실 UART 연결 뒤 재시작 중 AUT 램프 실기 확인.
- 결정 필요(J6-a 작업 기록): D4, D6, D7, RAW 큐 drop-newest vs 규격 drop-oldest(`7460a75`에서 drop-oldest로 수정, J6-b 작업 기록). J5 1)과 REC_ACK 새 사양의 관계 [미확인].
- J3: 적용 후 점검 원문 보관 여부 결정. 메인보드 → `/dev/ttyTHS1` 실기 IF-4는 별도 단계.
- 열린 질문: 현장 컬러 auto_exposure_priority — J5 3)으로 보류(현재 장치 값 `False`, 방식 A 코드는 push하지 않은 로컬 브랜치에만). 어두우면 fps 29.4~29.6으로 verify NG 재발 가능. NTP 미동기 시 kaist-start 정책, 대기 점검 eMMC 20 GB vs 녹화 중 경고 25 GB 정합.

## 막힌 것
- (11/16 설치, REPORTED, 1421) T-1 `run_140715` 29.8 s grade=NG — color 누락 1/886(0.1129 % > 0.1 %, consec 1) → FAILED/VERIFY_FAIL. 계획 G(구현 없음).
- (11/16 설치, REPORTED, 1421) 재부팅 직전 14:14:28 `kaist-trigger` stop timeout(녹화 아님). 계획 H, 블록 H-0 미실행.
- (11/12 과수원, REPORTED, 1130) 부팅마다 시계 13:48:54, 폴더 시각 겹침 → 계획 A, F.
- (11/12 과수원, REPORTED, 1130) STOP 직후 전원 차단: `metadata.yaml` 0 B, `bag_meta` 손상, `events.csv` NUL 439 B, 그러나 verify OK(`run_141901`) → 계획 B, D. 저장소 `b4da016` 대응 코드는 11/16 설치 보고(REPORTED, 1421). T-1에서 sync·`metadata.yaml` 3개 OK·삭제 없음(REPORTED).
- (해소, REPORTED, 1421) `run_135043`(sid `3F588DC4C74840F9`) 폴더째 삭제 — D-0: 사람이 `kaist clean run_135043` 실행(`~/.bash_history` 1928행). 당시 설치본은 `da1b3ea`(키트 원인 아님). `b4da016` 삭제 방어는 11/16 설치 보고(REPORTED).
- (해소, REPORTED, 1421) journald 재부팅 때 소실 — E-1 persistent 500M, N-3 `list-boots` 2·`-b -1` 있음(사용자 VNC).
- (11/12 과수원, REPORTED, 1130) 보드 RAW 0x440~0x442 0건 → 보드 쪽.
- T-2(약 25분 SSD 녹화) verify NG — color 1프레임 누락(miss_est 1). 현장 원인(손실 단계) [미확인] (1645, REPORTED).
- 보드 HB 0x702 1 Hz(규격 10 Hz) 이슈(1530·1645) — 11/16 설치 시 S-2 직전 stats `tx_hb`·`hb702_rx` 1분 600씩 → 10 Hz(REPORTED, 1421, N-2·HB-1 생략). 11/11 1 Hz 관측의 원인 변화 여부는 [미확인].
- J6-b 현장 [미확인]: 부팅 직후 rc=1 실제 원인(클럭 미고정 또는 키트 파일 없음, 클럭으로 [추정]), 대기 중 health READY/DEGRADED 여부, RAW 수신 0 원인(보드 미구현 [추정]), START 7~8 s 항목별 내역.
- (해소, REPORTED) SSD `/data` 미마운트 문제 — 11/11 SSD `/dev/nvme0n1p1`·fstab `nofail`·`/data` orin:orin 마운트(본부장 보고, 1530), T-1 SSD 녹화 확인(1645). 이전: eMMC 시험 녹화가 키트 20 GB 하한에 걸릴 수 있음(C-2 재실행 21→19 GB low_space 정지 관측).
- Jetson 링크 불안정(13:56~14:01 손실, 14:11:57~14:22:54 SSH 끊김), 원인 [미확인] — Wi-Fi 절전 off 뒤 끊김 없음, 절전 원인은 [추정].
- 카메라 fps 저하(29.4~29.5, C-2 첫 NG·C-3 ③ 첫 실행) 원인으로 조명·자동 노출은 [추정]. 현재 `rgb_camera.auto_exposure_priority` 값은 `False`(16:13 확인), 변경 방식은 J5 3) 보류.
