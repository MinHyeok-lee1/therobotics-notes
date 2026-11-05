---
type: project
status: 진행
project: "[[KAIST필드측위_허브]]"
team:
  - 기계
  - HW
  - SW
created: 2026-10-26
updated: 2026-11-03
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
- SSD: KAIST 측 지원 가능 여부 확인 중(김지윤 → 교수님 확인 후 회신 예정).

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
- [x] RealSense ROS2 Wrapper + rosbag2 구현·단기 검증 및 현황 공유 메일 발송(2026-11-02 완료, RGB 프레임 간격 원인은 추가 확인 중) — 담당: SW
- [ ] KAIST(김지윤) — 초기 수집에 필요한 작물 환경 수준 회신 대기 — 담당: 이민혁
- [ ] 회신·테스트 결과 바탕으로 테스트 필드 장소·일정 대표와 확정 — 담당: 이민혁/대표
- [ ] SSD 지원 여부 KAIST 회신 대기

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

- **대기**: 김지윤 연구원(JiyunKim@kaist.ac.kr)의 다음 회신 — 11/02 현황 공유 메일에 대한 회신(데이터 형식·추가 SSD·1차 수집 장소 및 작물 환경 수준).
- **오픈 조건**: 해당 회신 수신 → ROS2 테스트·테스트필드 준비 프로세스 시작.
- 알람: 평일 업무시간 메일 감시 루틴이 회신 오면 알림 후 이 게이트를 갱신.
