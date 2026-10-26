---
type: doc
title: "GPT_보드_리소스_UWB_STM32G474"
doc_kind: 보고서
version: ""
doc_date: 2026-10-01
status: 현행
project: "[[UWB모듈화_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\모듈화\\GPT_보드_리소스_UWB_STM32G474.pdf"
sha256: "8d5e0247ff76"
size_mb: 0.18
tags: [문서]
conversion: 완전
conversion_tool: "markitdown"
converted_chars: 4020
---
# GPT_보드_리소스_UWB_STM32G474

> [!info] 원본 파일
> - 현행: [[02_프로젝트/UWB모듈화/문서/원본/GPT_보드_리소스_UWB_STM32G474.pdf]]

## 본문

UWB ENGINEERING REPORT STM32G474 RESOURCE UTILIZATION
FINAL RESOURCE REPORT
UWB STM32G474
보드 리소스 사용 최종 보고서
2026.10.01 | 작성: @MinhyeokLee
핵심 결론 메모리는 모든 구성에서 충분한 여유가 있다. 5Hz 운용에서는 CPU도 크게 남지만, 484Hz 고속
운용에서는 TAG 기준 여유가 약 30% 수준으로 줄어든다.
한눈에 보는 리소스 여유
FLASH RAM
≤ 16% ≤ 8%
사용 · 여유 430 KB 이상 매우 넉넉 사용 · 여유 118 KB 이상 매우 넉넉
CPU · 5Hz CPU · 484Hz
≤ 15% ≤ 70%
Busy 기준 · 여유 85% 이상 매우 넉넉 TAG 기준 · 여유 30% 이상 적정
측정 개요
항목 내용
대상 STM32G474 (170 MHz, Flash 512 KB, RAM 128 KB) + DW3000
메모리 빌드 산출물 정적 분석 (.map, -fstack-usage)
CPU TAG 1 : ANCHOR 1 실측, 120초 × 2회, CAN 비활성
5Hz 조건 Release-rxdiag · CH9 테스트 펌웨어
고속 조건 Release-TDMA-Optimal · 약 484Hz · PDoA OFF
측정 기준 CPU 사용률은 DW3000 대기 시간을 제외한 실제 처리 시간(Busy)을 기준으로 판단했다.
PAGE 1 / 4

UWB ENGINEERING REPORT STM32G474 RESOURCE UTILIZATION
  메모리 사용 현황
01
Flash, 설정 저장 영역, RAM을 보수적 기준으로 정리했다.
Flash
최대 기능 구성   16% 이하 사용   · 430 KB 이상 여유
| 빌드                | 사용량 (보수적) | 사용률 (508 KB 기준) |
| ----------------- | --------- | --------------- |
| 제품 / 테스트 펌웨어      | 약 60 KB   | 12% 이하          |
| TDMA-PDoA (최대 기능) | 약 80 KB   | 16% 이하          |
평가  매우 넉넉. 최대 기능 구성에서도 430 KB 이상 남아 용량 절감을 위한 최적화 필요성이 낮다.
권고  링커 스크립트의 Flash 길이를 508 KB로 제한해 cfg 페이지를 링커 단계에서 보호한다.
cfg 저장 영역
| 영역         | 데이터    | Flash 점유    |
| ---------- | ------ | ----------- |
| UWB 런타임 설정 | 약 50 B | 2 KB (1페이지) |
| PDoA 보정값   | 약 70 B | 2 KB (1페이지) |
평가  정상. 실제 데이터는 작지만 페이지 단위 erase 특성 때문에 총 4 KB를 전용으로 확보하는 구성이 타당하다.
권고  UWB 설정 구조체 정렬을 8바이트로 맞춰 Flash 쓰기 정렬 위험을 없앤다.
RAM
보수적 합계   8% 이하 사용   · 118 KB 이상 여유
항목 사용량 (보수적)
정적 데이터 (data + bss) 4 KB 이하
Heap 예약 1 KB 이하
스택 (printf 포함 최악) 3 KB 이하
인터럽트 여유분 1 KB 이하
합계 10 KB 이하 (128 KB의 8% 이하)
평가  매우 넉넉. 스택을 넉넉히 3 KB로 잡아도 118 KB 이상 남고, 동적 메모리 할당은 사용하지 않는다.
권고  스택 최대치는 정적 추정치이므로 추후 런타임 high-water 실측으로 확인한다.
PAGE 2 / 4

| UWB ENGINEERING REPORT |     | STM32G474 RESOURCE UTILIZATION |     |     |     |
| ---------------------- | --- | ------------------------------ | --- | --- | --- |
  CPU 가동률 및 운용 판단
02
고속 운용에서의 실질적 제약은 메모리보다 CPU와 RF 타이밍이다.
CPU 가동률
| 조건    | 역할     | CPU 사용률 | 환산 (170 MHz) | 여유     | 레인징 성공률 |
| ----- | ------ | ------- | ------------ | ------ | ------- |
| 5Hz   | TAG    | 10% 이하  | 약 17 MHz     | 90% 이상 | 99% 이상  |
| 5Hz   | ANCHOR | 15% 이하  | 약 26 MHz     | 85% 이상 | 99% 이상  |
| 484Hz | TAG    | 70% 이하  | 약 120 MHz    | 30% 이상 | 97% 이상  |
| 484Hz | ANCHOR | 50% 이하  | 약 85 MHz     | 50% 이상 | 99% 이상  |
해석  5Hz에서는 진단 로그가 켜진 테스트 펌웨어에서도 충분한 여유가 있다. 반면 484Hz에서는 TAG가
가장 바쁘며 기능 추가나 클럭 하향 여유가 상대적으로 작다.
484Hz는 CPU 한계가 아니라 응답 지연 설정이 정한 상한이며, ANCHOR의 남는 시간 대부분은 TAG 신호를 기다리는 수신 대기다.
종합 평가 및 권고
| 자원        | 판정    |     | 권고                       |     |     |
| --------- | ----- | --- | ------------------------ | --- | --- |
| Flash     | 매우 넉넉 |     | 최적화 불필요 · 링커에서 cfg 영역 보호 |     |     |
| RAM       | 매우 넉넉 |     | 최적화 불필요 · 스택 실측 추후 확인    |     |     |
| CPU 5Hz   | 매우 넉넉 |     | 클럭 하향 검토 가능 (타이밍 검증 전제)  |     |     |
| CPU 484Hz | 적정    |     | 현재 170 MHz 유지            |     |     |
운용 방향에 따른 판단
• 5Hz 전용 운용: 클럭을 낮추거나 하위 MCU로 변경할 여지가 크다. 단, 응답 타이밍과 주변장치 호환성 검증이 선행되어
야 한다.
• 고속 운용 유지: 현재 구성이 적정하다. PDoA 등 기능을 추가하면 TAG 쪽 CPU 여유가 부족해질 수 있다.
결론  현재 보드의 병목은 메모리가 아니라 고속 운용 시의 CPU와 RF 타이밍이다.
PAGE 3 / 4

UWB ENGINEERING REPORT STM32G474 RESOURCE UTILIZATION
미측정 항목 및 근거 자료
03
이번 결과를 적용할 때 함께 고려해야 할 검증 공백과 원본 로그 위치다.
미측정 항목과 후속 과제
☐ PDoA를 켠 고속 동작: 현재 고속 설정과 함께 켜면 레인징이 되지 않아 측정하지 못했다.
☐ PDoA 전용 고속 프로파일 동작 여부: 저전력 대기로 TAG가 송신하지 않아 미확인 상태다.
☐ 클럭 하향 시 응답 타이밍 마진: 단계별 클럭 하향 후 레인징 성공률과 응답 마진 재측정이 필요하다.
☐ 런타임 스택 최대치: 스택 페인팅 등으로 high-water 실측이 필요하다.
☐ CAN 송신 포함 부하 (1T3A): 이번 CPU 측정은 CAN 비활성 상태였다.
참고 제품 펌웨어는 부팅 직후 저전력 대기로 진입하므로 연속 성능 측정에는 저전력을 끈 테스트 펌웨어를
사용해야 한다.
근거 자료
실측 원값과 로그는 02_stm32-dw3000-g474re/artifacts/ 아래에 있다. 측정 후 소스는 원복했고, 정식 배포 펌웨어 해시는 변경되지
않았다.
내용 폴더
Flash·RAM 정적 분석 resource_static_20261001-091238/
resource_static_tdma_pdoa_20261001-091624/
cfg 영역 분석 cfg_flash_analysis_20261001-085628/
CPU 5Hz perf_cpu_1t1a_rxdiag_ch9_20261001-110500/
CPU 484Hz perf_cpu_1t1a_tdma_optimal_20261001-113000/
REPORT STATUS FINAL · 기준일 2026.10.01
PAGE 4 / 4
