---
type: note
status: 완료
team:
  - 필드/로봇
  - 공통
created: 2026-11-04
updated: 2026-11-04T18:25:00+09:00
tags:
  - 시스템/AI관제
  - Grokbot/Ibo
  - 인계문서
---

# AI Development Control Center — Ibo (Grokbot 총괄) 정보 인계서

> [!IMPORTANT] 인계 전달 상태 안내
> - **수신 대상**: Ibo (Grokbot 총괄 AI, `AG-GROKBOT`)
> - **인계 작성 시각**: `2026-11-04T18:05:00+09:00`
> - **기준 Git 커밋**: `c65227d` (저장소: `C:\Users\ryan\dev\ai-control-center`)
> - **현재 전달 상태**: **`COMPLETED` (완료 — 개발본부장 사용자 채널을 통한 인계 수령 및 정합성 확인 완료, 2026-11-04)**
> - **인계 경로 및 근거**: Antigravity-Grokbot 간 직접 소켓/API 부재에 따라, 개발본부장의 검토 및 확인 하에 본 인계 문서 내용이 Ibo(Grokbot 총괄)에게 전달 완료되었음을 확인했습니다. (사용자 지시 10번: 'Ibo 인계와 Obsidian 동기화도 완료됐다' 승인 근거)
> - **안전 가드레일**: 실제 현장 개발 파일인 `C:\Users\ryan\projects\KAIST\STATUS.md` 및 `C:\Users\ryan\projects\봇박스\STATUS.md`는 관제 이력 기록을 위해 일체 임의 수정되지 않았습니다.

---

## 1. Ibo에게 공유하는 핵심 관제 연계 10선

### 1) Control Center의 목적과 현재 구현 수준
- AI Development Control Center는 Codex(임베디드), Grokbot/Ibo(필드/로봇), Antigravity(아키텍처/문서)가 분담하는 10대 프로젝트의 진행 상황을 단일 대시보드(`http://127.0.0.1:5173`)와 Obsidian(`99_시스템/AI관제/`)으로 통합 관제하는 시스템입니다.
- 현재 **Phase 2F 전면 개선**이 완료되었으며, 70개 자동화 테스트 및 Chrome 브라우저 E2E 검증을 통과한 상태입니다.

### 2) Ibo 및 Grokbot의 담당 프로젝트 범위
Ibo가 총괄하는 `AG-GROKBOT` 그룹의 공식 담당 프로젝트는 다음과 같습니다:
- **`PRJ-KAIST-LOC` (KAIST 현장측위 실증)**: 전담 주 담당 (`PRIMARY`), STALE 기준 24시간
- **`PRJ-BOTBOX-PROD` (봇박스 상용화 제품)**: 전담 주 담당 (`PRIMARY`), STALE 기준 72시간
- **`PRJ-BOTBOX-M` (봇박스 M 시리즈)**: 전담 주 담당 (`PRIMARY`), STALE 기준 72시간
- **`PRJ-ESS-CART` (ESS 운반 카트)**: 전담 주 담당 (`PRIMARY`), STALE 기준 72시간
- **`PRJ-JEJU-EXPO` (제주 감귤박람회 실증)**: 전담 주 담당 (`PRIMARY`), STALE 기준 72시간
- **`PRJ-JP-EXPORT` (일본 수출형 방폭 로봇)**: 전담 주 담당 (`PRIMARY`), STALE 기준 72시간

### 3) `STATUS.md` 수집 및 파싱 메커니즘
- **KAIST (`C:\Users\ryan\projects\KAIST\STATUS.md`)**:
  - `## 지금`, `## 다음`, `## 막힌 것`의 3개 표준 섹션을 파싱합니다.
  - 파일 수정 시 Watchdog 감지기가 1.5초 디바운스 후 자동으로 `status_snapshots` 및 `status_md_items`에 비파괴 반영합니다.
- **봇박스 (`C:\Users\ryan\projects\봇박스\STATUS.md`)**:
  - 다중 프로젝트가 공유하는 파일이므로, 불릿 선두의 접두사(Prefix)를 통해 각 프로젝트로 상호배타적으로 자동 분류합니다:
    - `[기준본]` $\rightarrow$ `PRJ-BOTBOX-PROD`
    - `[ESS]` $\rightarrow$ `PRJ-ESS-CART`
    - `[JR]` 또는 `[일본]` $\rightarrow$ `PRJ-JP-EXPORT`
    - `[제주]` $\rightarrow$ `PRJ-JEJU-EXPO`
    - `[UWB]` $\rightarrow$ `PRJ-UWB-MOD`
  - 접두사가 없는 항목은 `SHARED_UNCLASSIFIED`로 안전하게 보존되며 임의 누락되지 않습니다.

### 4) 산출물 메타데이터 연계 및 시간 상관 분석 방식
- `STATUS.md` 본문에서 백틱으로 표기된 파일명(예: `` `kaist_field_kit.md` ``, `` `botbox_core.py` ``)을 자동으로 추출합니다.
- **보안 가드레일**: 상위 디렉터리 탈출(`..`)이나 심볼릭 링크는 보안상 수집이 차단됩니다. 파일 본문은 읽지 않으며 오직 `os.stat` 메타데이터(파일 크기, 최종 수정시각)만 확인합니다.
- **시간 연관 판정**: `STATUS.md` 보고 시각과 산출물의 최종 수정시각 차이가 **±30분(1800초) 이내**인 경우 `TEMPORAL_CORRELATION`으로 관측 연계됩니다.

### 5) Git Commit과 실제 AI 작업 완료를 구분하는 원칙
- Git 커밋이 감지되더라도 `verification_level='OBSERVED_GIT_ONLY_NOT_COMPLETION'`으로 기록되며, 공식 작업의 완료(`COMPLETED`)로 자동 승격하지 않습니다.
- 작업 완료는 개발본부장의 승인(`APPROVED`) 또는 공식 독립 검증(`VERIFIED`)을 거쳐야만 확정됩니다.

### 6) AI 작업 상태 `UNKNOWN`의 의미
- 대시보드의 AI 카드에서 작업 상태가 `UNKNOWN (확인 불가)`으로 표시되는 것은 장애나 결함이 아닙니다.
- **"프로세스가 실행 중이지만, AI가 실제로 지금 코드를 작성 중이라는 명백한 신뢰 인터페이스 증거가 없다"**는 사실을 왜곡 없이 정직하게 나타내는 정상 관제 상태입니다.

### 7) Phase 2F 전면 개선 결과
- **Timeline 산출물 부모-자식 그룹화**: `STATUS.md` 갱신 시 생성된 부모 이벤트(`parent_event_id`)에 해당 보고에서 관측된 산출물들이 바인딩되어 대표 요약(`📦 산출물 요약 N건`)으로 깔끔하게 롤업됩니다.
- **Action Required 우선순위 개편**: 단순 차단이나 승인 대기라는 이유만으로 CRITICAL이 되지 않으며, 명시적 긴급 승인 요청인 경우에만 CRITICAL로 승격됩니다.
- **역할 무관 명시적 배정 우선**: Ibo에게 명시적으로 배정된 작업이 있다면 프로젝트 역할(주/보조/문서)과 무관하게 최우선 대표 활동으로 대시보드에 노출됩니다.

### 8) Ibo가 향후 유지해야 할 상태 보고 원칙
1. **정규 헤딩 유지**: KAIST는 `## 지금`, `## 다음`, `## 막힌 것` 형식을 준수하십시오.
2. **접두사 명시**: 봇박스 파일에서는 불릿마다 `[기준본]`, `[ESS]`, `[제주]` 등 대괄호 프로젝트 접두사를 유지하십시오.
3. **산출물 백틱 표기**: 검증 가능한 산출물은 반드시 상대경로 백틱(예: `` `reports/test_result.md` ``)으로 명시하십시오.
4. **차단 사유 상세화**: 작업 차단 시 `[막힌 것]` 섹션에 사용자 승인이 필요한지, 장비 부재인지, 단순 테스트 실패인지 원인을 명확히 적어야 올바른 우선순위(`CRITICAL` vs `HIGH`)로 관제됩니다.

### 9) Obsidian 관제 문서 위치
- 관제 전용 폴더: `99_시스템/AI관제/`
- 주요 문서:
  - [[AI_Control_Center_현재상태]] (시스템 전반 현황)
  - [[AI_Control_Center_개발이력]] (Phase 1~2F 전체 이력)
  - [[AI_Control_Center_운영가이드]] (대시보드 운영법)
  - [[AI_Control_Center_다음작업]] (미검증 및 향후 계획)

### 10) 향후 계획 및 미검증 항목
- 8시간 연속 무중단 실측 시험은 현재 `NOT_VERIFIED` 상태입니다.
- Phase 3(변경 영향도 분석)은 개발본부장 승인 전까지 미착수 상태입니다.

---

## 2. Ibo 직접 전달용 프롬프트 (대화 세션 인계 전문)

다음 블록의 텍스트를 Ibo(Grokbot) 세션 시작 시 프롬프트로 주입할 수 있습니다:

```markdown
[시스템 공지: AI Development Control Center v2.6 Phase 2F 인계 정보]

Ibo(Grokbot 총괄), AI Development Control Center의 Phase 2F 전면 개선 및 실동작 E2E 검증이 완료되었습니다.
당신이 총괄하는 필드/로봇 트랙(KAIST, 봇박스 상용화, ESS, 제주박람회, 일본수출)의 관제 정합성을 위해 다음 사항을 공유합니다:

1. 상태 보고 형식 준수:
   - KAIST (C:\Users\ryan\projects\KAIST\STATUS.md): '## 지금', '## 다음', '## 막힌 것' 3대 헤딩 유지.
   - 봇박스 (C:\Users\ryan\projects\봇박스\STATUS.md): 불릿마다 '[기준본]', '[ESS]', '[제주]', '[JR]', '[UWB]' 접두사 필수.
   - 주요 산출물 파일은 반드시 백틱(예: `파일명.확장자`)으로 표기하십시오. 관제 시스템이 자동으로 메타데이터를 확인하고 ±30분 시간 상관관계를 분석합니다.

2. 관제 원칙:
   - 당신이 보고한 작업이나 Git 커밋은 AI 직접 수행 단정 없이 '프로젝트 관련 변경(actor_type=UNKNOWN)'으로 투명하게 관제됩니다.
   - 대시보드의 작업 상태 UNKNOWN은 정상적인 사실 기반 표기입니다.

3. 상세 관제 문서 위치:
   - Obsidian: '99_시스템/AI관제/' 내 'AI_Control_Center_현재상태.md' 및 'AI_Control_Center_운영가이드.md'를 참고하십시오.
```


---

## 인계 수령 확인 (Ibo)

- **수령 시각**: 2026-11-04T18:12~18:25+09:00
- **검증**: HEAD `c65227d` CLEAN, `v2.6.0-phase2f` 로컬 태그 생성(승인 후), push 보류
- **상태**: COMPLETED
- **후속**: UWB(Grokbot) PRIMARY 매핑 갱신, UWB 인수인계 문서 AI관제 보존, Soak 야간 가동
