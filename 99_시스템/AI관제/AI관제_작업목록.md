---
type: note
status: 진행
team:
  - 공통
created: 2026-12-11
updated: 2026-12-11T00:02:56+09:00
tags:
  - 시스템/AI관제
---

# AI관제 — 통합 작업 및 출처(초기 시드 vs 실제 AI 보고 vs 수동 등록) 분리 목록

- **최종 동기화 시각**: `2026-12-11T00:02:56+09:00`
- **구분 원칙**:
  - `AI_REPORTED_FILE`: AI가 기록한 로컬 `STATUS.md`에서 실제 확인된 보고 항목
  - `INITIAL_SEED`: 관제 시스템 초기 구축 시 기준선/배경 추적을 위해 시드로 넣은 스냅샷 항목 (실제 AI 실시간 작업 중으로 오인 금지)
  - `USER_MANUAL_UI`: 사용자가 웹 대시보드에서 직접 등록/갱신한 항목

## 전체 등록 작업 (Tasks)

| Task ID | 프로젝트 | 작업 구분(`origin_type`) | 담당 AI (세부) | 작업 제목 | 진행 단계 | 차단(Blocked) | 자체 테스트 / 독립 검증 | 승인 상태 | 기준선 상태 | 수집 상태 / 최신성 | 마지막 보고 / 실제 수집 / 출처 |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `TSK-20261103-0001` | `PRJ-KAIST-LOC` | **`AI_REPORTED_FILE`** | `AG-GROKBOT` (KAIST) | D455 30fps vs 15fps 비교 검증 (경로 A SDK / 경로 B ROS2 DB3) | **`COMPLETED`** | NO | `PASSED` / `VERIFIED_BY_JUDGE` | `PENDING_APPROVAL` | `RESEARCH_ONLY` | `OK` / `FRESH` | 보고:`2026-11-03T15:50`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\KAIST\STATUS.md (Line 9~33) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0002` | `PRJ-KAIST-LOC` | **`AI_REPORTED_FILE`** | `AG-GROKBOT` (KAIST) | Jetson Orin 카메라 녹화 자동화 (systemd 서비스 설계 완료, 구현 대기) | **`TODO`** | NO | `PARTIAL` / `VERIFIED_BY_JUDGE` | `NOT_REQUIRED` | `RESEARCH_ONLY` | `OK` / `FRESH` | 보고:`2026-11-03T15:50`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\KAIST\STATUS.md (Line 42~43, 100) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0003` | `PRJ-KAIST-LOC` | **`AI_REPORTED_FILE`** | `AG-GROKBOT` (KAIST) | ROS2 수집 파이프라인 장시간 안정성 및 RGB 프레임 간격 이상 원인 규명 | **`TESTING`** | ⛔ YES (RGB 프레임 간격 이상 근본 원인 미확정 및 내륙 과수원 후보지 미지정) | `PARTIAL` / `UNVERIFIED` | `PENDING_APPROVAL` | `RESEARCH_ONLY` | `OK` / `FRESH` | 보고:`2026-11-03T15:50`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\KAIST\STATUS.md (Line 40, 54~58) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0005` | `PRJ-UWB-MOD` | **`AI_REPORTED_FILE`** | `AG-CODEX` (Codex-Firmware) | UWB 추종 모듈 통신 인터페이스 명세서 v1.0(80%) 대표 검토 및 D1 피드백 결정 | **`IMPLEMENTED`** | ⛔ YES (대표 검토 대기 / D1 속도 피드백 방식 미결정 / 이브이텍 진재승 피드백 대기) | `PASSED` / `VERIFIED_BY_CLAUDE` | `PENDING_APPROVAL` | `CANDIDATE_PROPOSED` | `OK` / `FRESH` | 보고:`2026-11-03T13:07`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\봇박스\STATUS.md (Line 20, 32, 41) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0007` | `PRJ-ESS-CART` | **`AI_REPORTED_FILE`** | `AG-GROKBOT` (봇박스) | ESS 운반차 배터리 이슈 퀀텀솔루션 재요청 및 농가 중간안내 초안 발송 대기 | **`IMPLEMENTED`** | ⛔ YES (퀀텀솔루션 수신자(담당 변경)·전달 경로·4분기 방문 일정 미확인) | `NOT_RUN` / `VERIFIED_BY_JUDGE` | `PENDING_APPROVAL` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-03T13:07`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\봇박스\STATUS.md (Line 17, 23~27, 36~38) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0008` | `PRJ-JP-EXPORT` | **`AI_REPORTED_FILE`** | `AG-GROKBOT` (봇박스) | 일본 JR 나고야 실증(11/10) 준비 및 기테키 외주 견적(20%)·PSE 서류 반영 확인 | **`IN_PROGRESS`** | NO | `NOT_RUN` / `VERIFIED_BY_USER` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-03T13:07`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\봇박스\STATUS.md (Line 16, 28~29, 33) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0009` | `PRJ-JEJU-EXPO` | **`AI_REPORTED_FILE`** | `AG-GROKBOT` (봇박스) | 제주 감귤박람회(11/19~23) 출품용 재고 6대(신탄진 4 + 창고 2) 정비 및 동행 확정 | **`TODO`** | ⛔ YES (정비 미착수(0%) 및 동행 인원 1명 미확정) | `NOT_RUN` / `NOT_REQUIRED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-03T13:07`<br>수집:`2026-11-03T18:30`<br>C:\Users\ryan\projects\봇박스\STATUS.md (Line 18, 30, 40) (`AGENT_SELF_REPORT`) |
| `TSK-20261103-0006` | `PRJ-BOTBOX-MCU` | **`INITIAL_SEED`** | `AG-CODEX` (Codex-Firmware) | [초기시드 기준점] 봇박스 앞뒤 UWB 센서 간격(1200 vs 1450) 실측 및 출고 펌웨어 확인 | **`TODO`** | ⛔ YES (기체 실측 및 업로더 연결 확인 필요 (초기 시드 등록 항목, 현재 AI 실행 중 아님)) | `NOT_RUN` / `UNVERIFIED` | `PENDING_APPROVAL` | `CANDIDATE_PROPOSED` | `OK` / `FRESH` | 보고:`2026-10-29T09:19`<br>수집:`2026-11-03T18:30`<br>02_프로젝트/봇박스제품/제품 수치 기준본.md (Initial Seed Snapshot) (`INITIAL_SEED_SNAPSHOT`) |
| `TSK-20261103-0010` | `PRJ-VAULT-DOC` | **`INITIAL_SEED`** | `AG-ANTIGRAVITY` (Vault-Doc) | [초기시드 기준점] Obsidian 관제 전용 노트(99_시스템/AI관제/) 격리 구축 | **`COMPLETED`** | NO | `PASSED` / `VERIFIED_BY_USER` | `APPROVED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-03T16:00`<br>수집:`2026-11-03T18:30`<br>AI Control Center MVP Seeder (Initial Seed) (`INITIAL_SEED_SNAPSHOT`) |
| `TSK-20261103-0004` | `PRJ-UWB-BASE` | **`INITIAL_SEED`** | `AG-CODEX` (Codex-Firmware) | [초기시드 기준점] UWB 제품 기준선(v1.0.2-shipping-build-stabilization) 동결 보호 | **`COMPLETED`** | NO | `PASSED` / `VERIFIED_BY_USER` | `APPROVED` | `PROTECTED_FROZEN_NO_AUTO_CHANGE` | `OK` / `FRESH` | 보고:`2026-10-12T00:00`<br>수집:`2026-11-03T18:30`<br>02_프로젝트/UWB제품기준선/UWB제품기준선_허브.md (Initial Seed Snapshot) (`INITIAL_SEED_SNAPSHOT`) |
| `TSK-20261104-0011` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`COMPLETED`** | NO | `NOT_RUN` / `UNVERIFIED` | `APPROVED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-20T10:54`<br>수집:`2026-11-20T10:54`<br>Web Dashboard (User Manual Update) (`USER_MANUAL`) |
| `TSK-20261104-0012` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-04T18:28`<br>수집:`2026-11-04T18:28`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261104-0013` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-04T18:29`<br>수집:`2026-11-04T18:29`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261105-0014` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-05T17:47`<br>수집:`2026-11-05T17:47`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261105-0015` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 1793868498 | **`COMPLETED`** | NO | `NOT_RUN` / `UNVERIFIED` | `APPROVED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-05T17:48`<br>수집:`2026-11-05T17:48`<br>Web Dashboard (User Manual Update) (`USER_MANUAL`) |
| `TSK-20261118-0016` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-18T15:47`<br>수집:`2026-11-18T15:47`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261119-0017` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-19T10:01`<br>수집:`2026-11-19T10:01`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261120-0018` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-20T10:50`<br>수집:`2026-11-20T10:50`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261120-0019` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-20T10:53`<br>수집:`2026-11-20T10:53`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261120-0020` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`TODO`** | NO | `NOT_RUN` / `UNVERIFIED` | `NOT_REQUIRED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-20T10:54`<br>수집:`2026-11-20T10:54`<br>Web Dashboard (User Manual Input) (`USER_MANUAL`) |
| `TSK-20261120-0021` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`COMPLETED`** | NO | `NOT_RUN` / `UNVERIFIED` | `APPROVED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-20T10:55`<br>수집:`2026-11-20T10:55`<br>Web Dashboard (User Manual Update) (`USER_MANUAL`) |
| `TSK-20261120-0022` | `PRJ-KAIST-LOC` | **`USER_MANUAL_UI`** | `AG-GROKBOT` (KAIST) | [브라우저 E2E 검증] 자동 갱신 중에도 손실되지 않는 입력 텍스트 시험 | **`COMPLETED`** | NO | `NOT_RUN` / `UNVERIFIED` | `APPROVED` | `NONE` | `OK` / `FRESH` | 보고:`2026-11-20T15:26`<br>수집:`2026-11-20T15:26`<br>Web Dashboard (User Manual Update) (`USER_MANUAL`) |
