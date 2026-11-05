---
type: note
status: 진행
team:
  - 공통
created: 2026-11-04
updated: 2026-11-04T18:25:00+09:00
tags:
  - 시스템/AI관제
  - 다음작업
---

# AI Development Control Center — 향후 계획 및 다음 작업

현재 시점의 완료·진행 중·미검증·보류 상태를 명확히 구분하고, 향후 추진할 작업 로드맵을 정의합니다.

---

## 1. 현재 작업 상태 요약 (Status Matrix)

| 구분 | 대상 항목 | 현재 상태 | 비고 및 근거 |
| :---: | :--- | :---: | :--- |
| **완료** | Phase 1 ~ Phase 2E 전 구현 및 동결 | **`FROZEN`** | 태그 `v2.2.1-phase2a-frozen` ~ `v2.5.0-phase2e` 확립 |
| **완료** | Phase 2F 전면 개선 및 실동작 경로 E2E 검증 | **`VERIFIED`** | 커밋 `c65227d` (`88b8bcb`), 전체 70개 테스트 통과 |
| **완료** | Phase 2F 최종 기준선 동결 (`v2.6.0-phase2f`) | **`LOCAL_TAGGED`** | 2026-11-04 로컬 태그 생성(`c65227d`). 원격 push 보류 |
| **완료** | Ibo (Grokbot 총괄) 정보 인계 | **`COMPLETED`** | 2026-11-04 Ibo 수령·실측 검증·승인 반영 ([[Ibo_인계문서]]) |
| **미검증** | 8시간 연속 무중단 실측 시험 (Soak Test) | **`NOT_VERIFIED`** (`IN_PROGRESS`) | 2026-11-05 09:05:30 시작·목표 17:05:30. 13:30 재조회 시 프로세스 생존. 완료 전 통과 단정 금지. 동결=`c65227d`, HEAD=`8ab6994` |
| **미착수** | Phase 3: 변경 영향도 분석 및 AI 연계 | **`UNSTARTED`** | 개발본부장 별도 승인 전 사전 착수 엄격 금지 |

---

## 2. 운영 검증 단계 주요 작업

### 1) Phase 2F 최종 동결 태그 생성 완료
- **동결 상태**: `v2.6.0-phase2f` Annotated Tag 생성 완료 (`c65227d` 기준).
- **원격 정책**: `git push`는 개발본부장의 명시적 별도 승인 전까지 수행하지 않음 (로컬 유지).
- **보존 상태**: 기존 4종 동결 태그(`v2.2.1-phase2a-frozen`, `v2.3.0-phase2b`, `v2.4.0-phase2d`, `v2.5.0-phase2e`) 100% 보존.

### 2) Ibo(Grokbot 총괄)에게 인계 정보 전달
- [[Ibo_인계문서]]에 기술된 총괄 인계 내용을 Ibo와의 공식 대화 세션에 주입하여, 필드 및 상용화 트랙(`STATUS.md`, 산출물 명명, 작업 보고)과의 정합성을 일치시킴.

---

## 3. 미검증 및 장기 관제 시험 계획 (`NOT_VERIFIED`)

### 8시간 무중단 관제 실측 시험 (Soak Test)
- **현황**:
  - `scripts/run_soak_test.py` 스크립트 작성 완료.
  - 8대 수집 장애 주입/복구 단위 테스트 통과 완료.
  - 실제 개발본부 야간 운영 또는 8시간 연속 실측은 미수행.
- **수행 계획**:
  - 야간 또는 장시간 세션 가동 시 `python scripts/run_soak_test.py --duration-hours 8` 실행.
  - 메모리 릭(FastAPI/Uvicorn), SQLite WAL 체크포인트 비대화 여부, Windows 절전 복귀 시 타이머 오차 실측.
  - 실측 완료 후 `NOT_VERIFIED` $\rightarrow$ `VERIFIED` 상태로 전이.

---

## 4. 향후 로드맵 (Phase 3: 변경 영향도 분석 — 미착수)

> [!WARNING] 사전 착수 금지 원칙
> Phase 3는 사용자(개발본부장)의 명시적 지시가 있을 때까지 설계를 포함하여 일체 착수하지 않습니다.

### Phase 3 예정 기능 (참고용)
1. **파일·인터페이스 변경 시 타 프로젝트 영향도 분석**:
   - UWB 모듈(`PRJ-UWB-MOD`) 인터페이스 변경 시 봇박스 MCU(`PRJ-BOTBOX-MCU`) 영향도 자동 감지.
   - 공유 데이터 모델 변경 시 관련 리포지토리 경고 표출.
2. **AI 간 후속 작업 자동 제안 (Handoff Suggestion)**:
   - Codex가 펌웨어 API 커밋 시, Grokbot/Ibo에게 상위 애플리케이션 연동 태스크 후보 자동 추천.
