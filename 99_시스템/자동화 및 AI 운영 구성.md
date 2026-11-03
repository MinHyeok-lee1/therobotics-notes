---
type: note
status: 현행
updated: 2026-11-03
tags: [시스템, 자동화]
---
# 자동화 및 AI 운영 구성

## 자동 실행
| 이름 | 어디서 | 언제 | 하는 일 |
| --- | --- | --- | --- |
| TheRobotics-DownloadSort | PC 작업 스케줄러 | 매일 09:00 (놓치면 PC 켜진 뒤 바로) | 다운로드 문서를 바탕화면 번호 폴더로 정리 (`_scripts/download_sort.py`) |
| 아침 메일 브리프 | Grok Bot Ibo 루틴 | 매일 아침 | 프로젝트 메일, 김지윤·진재승 회신 여부, 프로젝트 STATUS의 마감·막힌 것 |
| Notion 동기화 | post-commit 훅 | 커밋할 때 | 마일스톤 → Notion DB. Antigravity 커밋은 훅을 건너뛰고 포그라운드로 실행 |

## 다운로드 자동 정리 규칙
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

- 숨김(삭제 안 함): Cody, Volt, Scout, Pitch — 1~2주 운영 후 삭제 여부 결정
- 대외 발송·일정 등록·발주는 모든 Bot이 승인 후에만 한다

## 역할 분담
- Claude: 브리핑·검토·Antigravity 프롬프트 작성, 결과 로그 검토
- Antigravity: 볼트·PC 파일 작업 실행