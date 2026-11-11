---
type: project
status: 진행
project: "[[KAIST필드측위_허브]]"
team:
  - 기계
  - HW
  - SW
created: 2026-10-26
updated: 2026-11-11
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

## 지금 (2026-11-11 KST 갱신 · MD 자동 문서화 J1~J7, J6-b 현장 실행·J6-c·저장 위치 절)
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

## 다음
- J6-c 재설치: `J6c_reinstall_blocks.txt` 본부장 승인·VNC 실행 대기(작업 기록 1037·1043).
- SSD 장착 시: `/data/bags` 마운트·orin 쓰기 권한, `test_mode=false`, 서비스 재시작, 마운트 순서 드롭인(install-kit.sh) 여부 결정(작업 기록 1043).
- 계획 T0 "kaist-check --quick rc 0" 기준을 시험 모드에서는 rc 2 허용으로 수정(작업 기록 1037). SSD 모드·장시간 녹화 시험, J5 3번, D4/D6/D7 남음.
- (이력) J6-b 실행: 2026-11-11 현장 완료(REPORTED, 위 '지금'). 당초 순서 `J6b_blocks.txt`(N-0 → S-0 → PC-1 → N-1 … S-5 → N-9). RAW 실수신 시 drop-oldest·seq 실기 확인, SSD 장착 후 장시간 측정. 이전 항목: J6-b(Jetson 실기): rosbag2_py 실기록, `botbox_msgs` colcon build, ros2 bag info/play, MCAP 플러그인 유무, 30분 SSD 녹화 STOP→파일 닫힘·검증 시간(45 s / 30 s), START 지연(D6), 키트 v2.3 설치·실제 UART. 보드 펌웨어는 LEN>8을 받지 못해 업데이트 필요.
- J4·J5 후속: Jetson 재설치(`11a7b99` → `198b173`)는 본부장 확인 후. 실 UART `/dev/ttyTHS1` 연결(메인보드 0x420 이후, `/etc/kaist-trigger.conf` device 변경)·`kaist-trigger.service` enable, SSD 마운트 후 SSD 모드·60분 시험, 실 UART 연결 뒤 재시작 중 AUT 램프 실기 확인.
- 결정 필요(J6-a 작업 기록): D4, D6, D7, RAW 큐 drop-newest vs 규격 drop-oldest(`7460a75`에서 drop-oldest로 수정, J6-b 작업 기록). J5 1)과 REC_ACK 새 사양의 관계 [미확인].
- J3: 적용 후 점검 원문 보관 여부 결정. 메인보드 → `/dev/ttyTHS1` 실기 IF-4는 별도 단계.
- 열린 질문: 현장 컬러 auto_exposure_priority — J5 3)으로 보류(현재 장치 값 `False`, 방식 A 코드는 push하지 않은 로컬 브랜치에만). 어두우면 fps 29.4~29.6으로 verify NG 재발 가능. NTP 미동기 시 kaist-start 정책, 대기 점검 eMMC 20 GB vs 녹화 중 경고 25 GB 정합.

## 막힌 것
- 보드 HB 0x702 1 Hz(규격 10 Hz) → 보드 쪽 수정 요청 또는 `link_lost_s` 상향 결정 필요. 1 Hz에서는 프레임 하나만 잃어도 2.0 s에 걸릴 수 있음 [추정](작업 기록 1037).
- J6-b 현장 [미확인]: 부팅 직후 rc=1 실제 원인(클럭 미고정 또는 키트 파일 없음, 클럭으로 [추정]), 대기 중 health READY/DEGRADED 여부, RAW 수신 0 원인(보드 미구현 [추정]), START 7~8 s 항목별 내역.
- SSD `/data` 미마운트 → eMMC 시험 녹화가 키트 20 GB 하한에 걸릴 수 있음(C-2 재실행 21→19 GB low_space 정지 관측).
- Jetson 링크 불안정(13:56~14:01 손실, 14:11:57~14:22:54 SSH 끊김), 원인 [미확인] — Wi-Fi 절전 off 뒤 끊김 없음, 절전 원인은 [추정].
- 카메라 fps 저하(29.4~29.5, C-2 첫 NG·C-3 ③ 첫 실행) 원인으로 조명·자동 노출은 [추정]. 현재 `rgb_camera.auto_exposure_priority` 값은 `False`(16:13 확인), 변경 방식은 J5 3) 보류.
