---
type: doc
title: "BotboxM-Diagram(세로)"
doc_kind: 구조도
version: ""
doc_date: 2026-08-31
status: 현행
project: "[[봇박스M조달_허브]]"
original_path: "C:\\Users\\ryan\\Desktop\\0. 개발 문서\\봇박스\\봇박스M\\BotboxM-Diagram(세로).pdf"
sha256: "85059b08b88d"
size_mb: 0.18
tags: [문서]
conversion: OCR
conversion_tool: "tesseract kor+eng"
converted_chars: 584
---
# BotboxM-Diagram(세로)

> [!info] 원본 파일
> - 현행: [[02_프로젝트/봇박스M조달/문서/원본/BotboxM-Diagram(세로).pdf]]

## 본문

> [!note] 그림 속 글자를 OCR로 추출한 내용입니다. 원본 그림을 함께 보세요.

SYSTEM ARCHITECTURE

BOTBOX-M 험지형 물자수송 로봇

UWB 상대측위 기반 자동 추종 및 좌-우 독립구동 제어 기술 구조

ULTRASONIC
초음파 장애물 감지

저방

전방 근거리 지형물ㆍ인원 검출

UWB 기반 상대측위
앵커-태그 간 비행시간            ICHBHEE 없이 상대

위치 확정

상대거리ㆍ추종방향 산출

RANGE (0)

03 ㆍ 통합 제어기

목표 이격거리 유지

설정 거리 대비 오차를 속도

BEARING (°

IMU
IMU 자세-경사 감지

롤-피치-요 및 경사각 실시간 산출

)

자세-거리 변화      제어기로 재입력되어 매 주기 추종 명령을

년
고

:우 독립구동 무한궤도

LEFT TRACK                      RIGHT TRACK

x GPS 비의존                          x 카메라 비의존 추종
수신 음영 지역-산악 험지에서도 추종 유지                  야간-분진-역광 등 시야 제약 조건에 무

SIGNAL PATH UWB 태그 -> 상대측위 ->거리-방향 초음파 / IMU — 안전-자세 보정

통합 제어기
