---
type: doc
title: "Botbox+-SystemArchitecture(세로)"
doc_kind: 구조도
version: ""
doc_date: 2026-08-31
status: 현행
project: "[[봇박스제품_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\봇박스\\Botbox+-SystemArchitecture(세로).pdf"
sha256: "f8c9fc9e9397"
size_mb: 0.31
tags: [문서]
conversion: OCR
conversion_tool: "tesseract kor+eng"
converted_chars: 1209
---
# Botbox+-SystemArchitecture(세로)

> [!info] 원본 파일
> - 현행: [[02_프로젝트/봇박스제품/문서/원본/Botbox+-SystemArchitecture(세로).pdf]]

## 본문

> [!note] 그림 속 글자를 OCR로 추출한 내용입니다. 원본 그림을 함께 보세요.

BOTBOX+

2 궤도 운반차

SYSTEM ARCHITECTURE

BOTBOX+ 농업
시스템 구조

UWB 자동추종 + 좌ㆍ우 독립 궤도 구동 + 다중 계층 안전제어 + 유압 리프트/덤프

01 ㆍ 운용자 및 입력  OPERATOR & INPUT

차체 조작 조이스틱                             RF 무선 리모컨

비상 정지 스위치                                  리프트 / 덤프 조작 스위치
|

02 ㆍ 인지 및 상대측위  SENSING & FOLLOWING

UWB 앵커 3개ㆍ좌 / 2 / 후방     UWB 상대거리 측정

전ㆍ후방 초음파 센서         전ㆍ후방 범퍼 충돌 센서

STM32 + FreeRTOS 메인 컨트롤

센서 데이터 처리

006.

TRACKED

운용자 UWB 태그

+
of
0뚜
ost
db
1
a
ox!

배터리 전압 감시

REAL-TIME CONTROL CORE

04 ㆍ 다중 계층 안전제어 SAFETY SYSTEM
장애물 감지 > 자동 정지                       범퍼 충돌 감지 -> 구동 정지                    비상정지 -> 출력 차단
저전압 감지 -> 경고 ㆍ속도 제한                                                          시동 시 오동작 방지

05 ㆍ 구동 AS  DRIVE SYSTEM

좌ㆍ우 독립 모터 제어

LEFT TRACK

800 06 구동 모터 × 2
RIGHT TRACK
좌ㆍ우 궤도 구동 - 전ㆍ후진 ㆍ선회 ㆍ제자리 선회

체 계   CARGO & WORK SYSTEM

적재 하중 300 kg

최대 덤프

[0]
Oo

>
=
yO

Pal
2

각도 45°

07 ㆍ 상태 HA 및 피드백  STATUS & USER FEEDBACK
LED 상태 표시                                     경고 부저
SYSTEM FEEDBACK 40\8 상대거리 초음파 근접신호 범퍼 충돌신호 배터리 전압 구동ㆍ작업 At

50 : 1 감속기

CONTROL LOOP
태그 -> 상대측위 > 거리 방향

컨트롤러 -> 안전제어 -> 좌-우 출력

UWB Automatic Following + Independent Tracked Drive + Multi-layer Safety Control + Hydraulic

Lift/Dump
