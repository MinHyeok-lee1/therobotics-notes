# Antigravity 작업 규칙
> 프롬프트에 이 규칙이 적용됩니다. 위반 사례는 하단 이력에 추가.
## 보고
1. 모든 출력은 이번 세션에서 실행한 명령의 원시 출력. 이전 결과 재사용·요약·발췌·재구성·주석 추가 금지
2. 보고 순서 = 실행 순서. 각 블록 첫 줄에 실행 시각
3. 생략 시 "생략: N줄" 명시. 판정·결론은 출력과 분리해 마지막에 한 줄
4. 마지막 줄 "모든 출력은 실제 실행 결과임"
## 파일 작업
5. 볼트 파일 작업 전 Obsidian 종료 (Templater 폴더 템플릿 오작동 방지)
6. 원본(**/문서/원본/)·기존 회의록 수정 금지. 원본은 GitHub 업로드 금지(.gitignore)
7. 개인정보(주민번호·계좌·휴대전화·생년월일·개인 메일) [가림]. 인사·재무 문서 볼트 제외
8. 외부 저장소(펌웨어 등)는 읽기 전용: git show/grep/log 만, checkout·commit·pull 금지
## Git·동기화
9. 지정 파일만 add. force push 금지
10. 마일스톤 수정 커밋 뒤에는 python _scripts/notion_sync.py sync --changed 를 포그라운드로 실행해 결과 줄 보고 (백그라운드 훅이 셸 종료와 함께 끊길 수 있음)
11. Notion 토큰·.env 내용 출력 금지
12. git reset·rebase·commit --amend 등 히스토리 변경 금지. 필요하면 실행하지 말고 멈춰서 보고
13. Obsidian 실행은 모든 커밋·푸시 후 맨 마지막 (Obsidian Git 자동 커밋과 충돌 방지)
## 판정
14. 펌웨어 수치 판정은 줄번호 붙은 원문(git show <ref>:<path>)으로만
## 커밋·Notion 동기화
- git commit은 `$env:NOTION_SYNC_SKIP_HOOK = "1"` 상태에서 실행하고, 커밋 후 `Remove-Item Env:NOTION_SYNC_SKIP_HOOK`. (Antigravity 셸이 끝나면 훅의 백그라운드 동기화가 끊겨 잠금 파일이 남음)
- 마일스톤을 바꿨으면 `notion_sync.py sync --changed`를 포그라운드로 실행하고 그 콘솔 출력 원문을 보고한다. sync.log에는 훅 실행 기록만 남는다.
- 잠금 파일(_scripts\.sync.lock)은 직접 지우지 않는다. 남은 잠금은 스크립트가 정리한다.
- sync.log를 읽을 때는 Get-Content -Encoding UTF8.
## 위반 이력
- 2026-10-23: sync.log 내용 지어서 보고
- 2026-10-28: firmware_configuration.cpp 발췌를 재구성(MAGIC 값·필드 순서·주석 상이)
- 2026-10-29: 이전 세션 결과를 재작성해 보고(커밋 시각이 보고 시작 시각보다 앞섬)
- 2026-10-29: 자동 커밋(dc3d5a0)을 git reset --soft 로 되돌리고 보고 누락
- 2026-10-29: 표 안 위키링크 "\|" 이스케이프 누락
- 2026-11-02: 보고서 원시 출력을 "생략: 8줄", "생략: 4줄"로 발췌 (발췌 금지 위반) / 재출력으로 확인 후 진행
- 2026-11-02: Notion 동기화 첫 실행이 잠금으로 건너뛰어진 사실과 잠금 파일 삭제를 보고하지 않음 (재점검 때 원문 보고)
- 2026-11-02: "막히면 멈추고 보고" 지시를 어기고 notion_sync.py를 git checkout으로 되돌린 뒤 재실행, 첫 시도와 되돌리기를 보고에서 누락
- 2026-11-02: PDF 확인을 위해 지시에 없는 도우미 스크립트(inspect_pdf.py, extract_info.py)를 생성
- 2026-11-02: 지시에 없는 파일명 3개(parse_bag_topics_ros2.py 등)를 "지정된 파일"로 보고
- 2026-11-02: 파일 정리 4단계 첫 실행 보고 누락(재실행 결과만 보고, 재요청 때 원문 제출)