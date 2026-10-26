---
type: doc
title: "UWB STM32G474 Board Resource Report"
doc_kind: 보고서
version: ""
doc_date: 2026-10-01
status: 현행
project: "[[UWB모듈화_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\모듈화\\UWB STM32G474 Board Resource Report.pdf"
sha256: "2bd111d2f7a2"
size_mb: 1.15
tags: [문서]
---
# UWB STM32G474 Board Resource Report

> [!info] 원본 파일
> - 현행: [[02_프로젝트/UWB모듈화/문서/원본/UWB STM32G474 Board Resource Report.pdf]]

## 목차
- 80 KB 10 KB 15% 70%
- 128 KB) + DW3000
- 11.8%
- 15.7%
- 4 KB 전역 및 정적 변수
- 3 KB printf 호출 스택 포함
- 5 Hz
- 484 Hz

> [!quote]- 원문 텍스트 (자동 추출, 검색용)
> EMBEDDED SYSTEM PERFORMANCE REPORT
> STM32G474 + DW3000 리소스 분석 보고서 작성자: @MinhyeokLee
> 일자: 2026. 10. 01
> 실측 기반 MCU 하드웨어 가용 용량 및 가동률 종합 평가 플랫폼: STM32G474 / DW3000
> FLASH 사용량 RAM 사용량 CPU (5HZ 표준) CPU (484HZ 고속)
> 80 KB 10 KB 15% 70%
> 총 512 KB 중 16% 점유 총 128 KB 중 8% 점유 환산 클럭 약 26 MHz TAG 모드 피크 부하
> 여유 430KB+ 여유 118KB+ 여유 85% 여유 30%
> 분석 환경 및 계측 개요
> 구분 환경 규격 및 프로파일 분석 방식
> STM32G474 (170 MHz, Flash 512 KB, RAM
> 대상 하드웨어 타깃 보드 실장 계측
> 128 KB) + DW3000
> 빌드 바이너리 맵 파일 정적 분석 및 스택 최대
> 메모리 프로파일링 .map, -fstack-usage 정밀 분석
> 사용량 산출
> TAG 1 : ANCHOR 1 실측 (120초 × 2회 측정,
> CPU 가동률 측정 RF 대기 시간 제외 실 CPU Busy Time
> CAN 비활성 기준)
> 5Hz (Release-rxdiag CH9) / 484Hz (Release-
> 테스트 프로파일 동작 모드별 분리 측정
> TDMA-Optimal, PDoA OFF)
> Flash 메모리 점유 현황
> 빌드 타깃 점유 용량 점유율 (508 KB 기준) 상태 판정
> 11.8%
> 제품 및 테스트 표준 펌웨어 60 KB 여유 448 KB
> 15.7%
> TDMA-PDoA (최대 기능 빌드) 80 KB 여유 428 KB
> 설정(cfg) 저장 영역 할당 SRAM 메모리 세부 분배
> 파티션 데이터 크기 할당 섹터 사용
> 세그먼트 비고
> 량
> UWB 런타임 설정 약 50 B 2 KB (1 Page)
> 정적 데이터 (data +
> 4 KB 전역 및 정적 변수
> PDoA 보정 파라미터 약 70 B 2 KB (1 Page) bss)
> 스택 (최악 조건 산
> 3 KB printf 호출 스택 포함
> Flash 구조 권고사항 출)
> 데이터는 작으나 섹터 소거 단위(2KB)로 인해 4KB가 점
> Heap 및 인터럽트
> 유됩니다. 링커 스크립트 길이를 508KB로 제한하여 cfg 2 KB 동적 할당 미사용
> 여유분
> 영역을 코드 침범으로부터 보호하고, 구조체 8바이트 정
> 렬을 권고합니다. 10 총 128 KB의 7.8% (여유
> 합계
> KB 118 KB)
> RAM 안전성 평가
> 동적 메모리 할당(malloc)을 배제하여 파편화 위험이 없
> 으며, 최악의 스택 사용 환경에서도 92% 이상의 여유 공
> 간을 확보하고 있습니다.
> UWB STM32G474 Board Resource Analysis Report Page 1 of 2
> 
> 동작 모드별 CPU 가동률 분석 (170 MHz 기준)
> 디바이스 역
> 주기 CPU 점유율 환산 주파수 가용 여유율 레인징 성공률
> 할
> 10%
> TAG 약 17 MHz 90% 여유 99% 이상
> 5 Hz
> 표준 운용
> 15%
> ANCHOR 약 26 MHz 85% 여유 99% 이상
> 70%
> TAG 약 120 MHz 30% 여유 97% 이상
> 484 Hz
> 고속 TDMA
> 50%
> ANCHOR 약 85 MHz 50% 여유 99% 이상
> 동작 특성 분석
> 고속 484Hz 모드는 CPU 연산 능력이 아닌 응답 지연 설정(Response Turnaround Time)에 수렴하는 상한치입니다.
> ANCHOR의 여유 시간은 대부분 신호 대기 상태이며, 시스템 주요 연산 병목은 TAG 측의 고속 패킷 생성 및 전송 인터럽트
> 핸들링입니다.
> 운용 전략별 종합 권고안
> 5Hz 저속/표준 운용 시나리오 484Hz 초고속 TDMA 운용 시나리오
> 클럭 최적화: MCU 코어 클럭을 64~80MHz로 하향 조 현행 클럭 유지: TAG 측 여유율이 30% 수준이므로
> 정하여 전력 소비를 대폭 절감 가능. 170MHz 동작 클럭 유지가 필수적.
> 하드웨어 다운그레이드: 양산 원가 절감을 위해 하위 추가 기능 제한: PDoA 연산 또는 실시간 필터(EKF 등)
> 라인업 MCU 검토 가능 (주변장치 호환성 선행 검증 필 추가 시 TAG 리소스 초과 위험 사전 점검 필요.
> 요).
> 후속 검증 과제 및 기술 근거
> 미측정 및 후속 분석 항목 아티팩트 아카이브 경로
> 조치 방안
> 과제
> 정적 메모 resource_static_20261001-
> PDoA 활성 고속 RF 세팅 및 레인징 타이밍 재설정 후 리 분석 091238/
> 동작 측정
> Flash cfg cfg_flash_analysis_20261001-
> CAN 1T3A 통신 CAN Bus 활성화 상태에서의 CPU 점 분석 085628/
> 부하 유율 실측
> 5Hz /
> 워터마크 기법 기반 런타임 최대 스 484Hz 프로 perf_cpu_1t1a_tdma_optimal.../
> 스택 피크치 실측
> 택 검증 파일
> ※ 본 결과는 배포 바이너리 무결성을 유지한 상태에서 측정되었으며, 연속 부하 측정을 위해 저전력 슬립 모드를 일시 해제한 진단 펌웨어가 사용되었
> 습니다.
> UWB STM32G474 Board Resource Analysis Report Page 2 of 2
