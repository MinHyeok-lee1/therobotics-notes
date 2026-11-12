---
type: note
status: 현행
updated: 2026-11-12
tags: [시스템, 자동화]
---
# 자동화 및 AI 운영 구성

## 자동 실행
| 이름 | 어디서 | 언제 | 하는 일 |
| --- | --- | --- | --- |
| 다운로드 정리와 미커밋 요약 | Grok Bot Ibo 루틴 | 평일 18:00 (±15분) | `C:\Users\ryan\dev\tools\downloads_organizer.py --apply`로 바탕화면 번호 폴더 정리 + 저장소 미커밋 요약(읽기 전용) |
| TheRobotics-DownloadSort | PC 작업 스케줄러 | **사용 안 함(Disabled, 2026-11-09)** — 삭제하지 않음 | 구 `_scripts/download_sort.py`(09:00). 유효 규칙은 organizer로 흡수 |
| 아침 프로젝트·메일 브리프 | Grok Bot Ibo 루틴 | 평일 09:00 (±30분) | 관제 생존 확인, 프로젝트 진행·막힌 것, 김지윤·진재승 회신 등 메일 요약 |
| 블로커 레이더 | Grok Bot Ibo 루틴 | 평일 13:30 | 아침 대비 신규·악화 블로커만 알림 |
| 주간 결산 | Grok Bot Ibo 루틴 | 금 17:00 | 주간 진척·블로커 변화·주요 산출물 목록 |
| 볼트 자동 커밋·push | Obsidian Git 플러그인 2.42.0 | 편집이 멈춘 뒤 60분 (Obsidian 실행 중) | `backup(자동): {{numFiles}} files - {{files}}` 자동 커밋 후 원격 push (`autoBackupAfterFileChange: true`, `autoSaveInterval: 60`, `disablePush: false` — 2026-11-12 data.json 변경, 본부장 승인 절충안. Obsidian 재시작 또는 플러그인 끄기/켜기 후 적용. 이전: 10분 고정 주기·`vault: {{date}}`). `.obsidian/workspace*.json` 레이아웃 파일은 `.gitignore` 등록 |
| Notion 동기화 | post-commit 훅 | 커밋할 때 | 마일스톤 → Notion DB. Antigravity 커밋은 훅을 건너뛰고 포그라운드로 실행 |

## 다운로드 자동 정리 규칙
> 2026-11-09부터 `downloads_organizer.py` + `downloads_rules.json`(`C:\Users\ryan\dev\tools\`)으로 단일화. 상세·사전 승인 범위는 [[Ibo_루틴_및_자동화_운영가이드]] 3절. 아래는 구 `download_sort.py` 기준 기록(이전).

- 파일 이름 키워드로 대상 폴더를 정한다 (규칙 목록: `_scripts/download_sort.py`의 RULES)
- 규칙에 안 맞으면 다운로드에 그대로 둔다 ("미분류")
- 같은 이름이 있으면: 내용이 같으면 다운로드 쪽을 휴지통으로, 다르면 `_다운로드YYYY-MM-DD`를 붙여 이동
- 설치 파일·Office 잠금 파일은 하루가 지나면 휴지통으로. 영구 삭제는 하지 않는다
- 기록: `_scripts/download_sort.log` (git 제외)

## Grok Bot 구성 (2026-11-03부터)
| Bot | 맡는 일 |
| --- | --- |
| Ibo | 총괄: 메일 브리프, 일정·마감, 프로젝트 현황 취합, 볼트 반영용 Antigravity 프롬프트 |
| KAIST | KAIST 필드측위·데이터수집 (현황: Bot 공유 컴퓨터 ~/projects/KAIST/STATUS.md) |
| 봇박스 | 봇박스 제품·일본수출·제주·ESS·UWB 모듈화 (현황: ~/projects/봇박스/STATUS.md) |
| Judge | 독립 검토 (만드는 작업에는 참여하지 않음) |
| MD | 옵시디언 볼트 정적 기술문서 작성·갱신(허브·마일스톤·데일리·`99_시스템/AI관제/` 정적 문서). 볼트 쓰기 담당. 각 STATUS.md·자동생성본은 수정하지 않음 |
| UWB | `C:\Users\ryan\dev\embedded\UWB_STM32` 멀티 저장소 펌웨어·대시보드 엔지니어링 (현황: UWB `NEXT_STEPS.md`) |

- 숨김(삭제 안 함): Cody, Volt, Scout, Pitch — 1~2주 운영 후 삭제 여부 결정
- 대외 발송·일정 등록·발주는 모든 Bot이 승인 후에만 한다
- 에이전트(MD 등)는 볼트 작업이 끝나면 `docs(카테고리): 핵심 변경` 형식으로 명시 경로만 즉시 로컬 커밋한다(자동 커밋이 편집을 흡수하지 않도록). 사람이 직접 고친 문서는 `C:\Users\ryan\dev\tools\vault_commit\vault_commit.bat`(초안, 요약 확인 후 Y/N, push 없음)으로 커밋할 수 있다
- 볼트는 Obsidian Git이 자동 push하므로 볼트에 쓰는 내용은 원격 공개를 전제로 한다. 코드 저장소 push·Notion 동기화·메일/메시지 발송은 사용자 승인 후
- MD 자동 문서화 파이프라인 (2026-11-10 채택, Ibo 전달): 큐 `C:\Users\ryan\dev\tools\md_inbox\`(볼트·Git 밖)의 작업 기록(작업 인계서)을 재검증 후 볼트에 반영. 상세 [[Ibo_루틴_및_자동화_운영가이드]] · 원본 `README_IBO_AUTOMATION.md` 8절
  - 처리 대상: 신규 `WORK-*.md`(필드 `work_id`)와 기존 호환 `RCPT-*.md`(필드 `receipt_id`), Drift 리포트 `DRIFT-*.md`. 기존 `RCPT-*` 파일명·ID는 그대로 유지.
  - 실행 경로: 평일 18:00 Ibo 루틴에 이은 연쇄 실행이 주 경로. 'MD 18:30 작업 기록 백업 루틴'은 백업이며, 작업 기록 알림 시 수시 실행도 같은 절차.
  - 동시 처리 방지: `md_inbox\.md_auto.lock` — 시작 시 확인, 60분 이내 lock이 있으면 중단, 없거나 60분 초과면 새로 만들고(시작 시각 KST) 종료·실패 시 삭제.
  - 근거: 18:00 연쇄 주 경로·lock 규칙은 2026-11-10 운영 지시 기준. `README_IBO_AUTOMATION.md` 8절 본문은 아직 'MD 평일 18:30 KST 루틴 + 작업 기록 알림 시'로 적혀 있음(README 미갱신, Ibo 소관).

## 역할 분담
- Claude: 브리핑·검토·Antigravity 프롬프트 작성, 결과 로그 검토
- Antigravity: 볼트·PC 파일 작업 실행