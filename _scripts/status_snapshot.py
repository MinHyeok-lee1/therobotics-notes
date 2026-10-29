#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""볼트 상태 스냅샷 (Claude 최신화 브리핑용)
사용: python _scripts/status_snapshot.py [일수=7]
출력: _scripts/snapshot.md (git 제외)
"""
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

V = Path(__file__).resolve().parent.parent
OUT = V / "_scripts" / "snapshot.md"
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 7
SINCE = datetime.now() - timedelta(days=DAYS)
SKIP = {".git", ".obsidian", ".trash", "_scripts", "node_modules"}


def read(p):
    return p.read_text(encoding="utf-8-sig", errors="replace")


def split_fm(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"').strip("'")
    return fm, m.group(2)


def strip_code(body):
    out, fence = [], False
    for ln in body.splitlines():
        if ln.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            out.append(ln.rstrip())
    return out


def section(lines, pat, limit=15):
    out, on = [], False
    for ln in lines:
        if re.match(r"^#{1,4}\s", ln):
            if on:
                break
            on = re.search(pat, ln) is not None
            continue
        if on and ln.strip():
            out.append(ln)
    return out[:limit]


def mtime(p):
    return datetime.fromtimestamp(p.stat().st_mtime)


def git(*args):
    try:
        r = subprocess.run(["git", "-C", str(V), *args], capture_output=True,
                           text=True, encoding="utf-8", errors="replace")
        return r.stdout.strip()
    except Exception as e:
        return f"(git 오류: {e})"


o = ["# 볼트 상태 스냅샷",
     f"- 생성 {datetime.now():%Y-%m-%d %H:%M} · 최근 {DAYS}일 · HEAD {git('rev-parse', '--short', 'HEAD')}", ""]

# 1. 마일스톤
o += ["## 1. 마일스톤",
      "| 프로젝트 | 마일스톤 | 상태 | 우선 | 진행 | 시작 | 종료 | 수정 | 미완료 체크(최대 3) |",
      "|---|---|---|---|---|---|---|---|---|"]
rows = []
for p in (V / "02_프로젝트" / "00_마일스톤").glob("*.md"):
    fm, body = split_fm(read(p))
    if fm.get("type") != "milestone":
        continue
    todo = [re.sub(r"^\s*- \[ \]\s*", "", l) for l in body.splitlines() if re.match(r"^\s*- \[ \]", l)]
    rows.append((fm.get("project", ""), p.stem, fm, mtime(p), todo))
for proj, name, fm, mt, todo in sorted(rows, key=lambda r: (r[0], r[1])):
    cell = " / ".join(t.replace("|", "/") for t in todo[:3])
    o.append(f"| {proj} | {name} | {fm.get('status', '')} | {fm.get('priority', '')} | {fm.get('progress', '')} | "
             f"{fm.get('start_date', '')} | {fm.get('end_date', '')} | {mt:%m-%d} | {cell} |")

# 2. 허브
o += ["", "## 2. 프로젝트 허브 (현황 발췌)"]
for hub in sorted((V / "02_프로젝트").rglob("*_허브.md")):
    _, body = split_fm(read(hub))
    lines = strip_code(body)
    sec = section(lines, r"현황|지금|상태|요약|개요|진행")
    if not sec:
        sec = [l for l in lines if l.strip() and not l.startswith("#")][:10]
    o += ["", f"### {hub.stem} (수정 {mtime(hub):%m-%d})"] + sec

# 3. 한장요약
s = V / "01_본부운영" / "본부 한장요약.md"
if s.exists():
    fm, body = split_fm(read(s))
    lines = strip_code(body)
    o += ["", f"## 3. 한장요약 (updated {fm.get('updated', '?')})"]
    for label, pat in (("한 줄 총평", r"한 줄 총평"), ("프로젝트", r"프로젝트$"), ("이번 주", r"이번 주")):
        o += [f"**{label}**"] + section(lines, pat, 20)

# 4. 데일리
o += ["", "## 4. 데일리 노트"]
start = SINCE.replace(hour=0, minute=0, second=0, microsecond=0)
for p in sorted((V / "07_기록" / "데일리").glob("*.md")):
    try:
        d = datetime.strptime(p.stem[:10], "%Y-%m-%d")
    except ValueError:
        continue
    if d >= start:
        _, body = split_fm(read(p))
        o += ["", f"### {p.stem}"] + [l for l in strip_code(body) if l.strip()][:40]

# 5. 회의록
o += ["", "## 5. 최근 회의록"]
mins = [p for p in (V / "07_기록" / "회의록").rglob("*.md") if mtime(p) >= SINCE]
o += [f"- {p.stem} ({mtime(p):%m-%d})" for p in sorted(mins, key=mtime, reverse=True)] or ["- 없음"]

# 6. 커밋
o += ["", "## 6. 커밋 (자동 커밋 제외)"]
log = git("log", f"--since={DAYS} days ago", "--no-merges", "--date=format:%m-%d %H:%M", "--format=%ad %h %s")
lines = log.splitlines() if log else []
manual = [l for l in lines if " vault: " not in l]
o += [f"- {l}" for l in manual[:40]] or ["- 없음"]
o.append(f"- (자동 커밋 {len(lines) - len(manual)}건 생략)")

# 7. 문서
o += ["", "## 7. 문서"]
inbox = V / "00_수신함" / "문서"
pending = [p.name for p in inbox.glob("*") if p.is_file() and p.name != ".gitkeep"] if inbox.exists() else []
o.append(f"- 수신함 대기: {', '.join(pending) if pending else '없음'}")
cards = []
for p in V.rglob("*.md"):
    parts = p.relative_to(V).parts
    if parts[0] in SKIP or "원본" in parts or mtime(p) < SINCE:
        continue
    fm, _ = split_fm(read(p))
    if fm.get("type") == "doc":
        cards.append(p)
o.append(f"- 최근 {DAYS}일 수정된 문서 카드: {len(cards)}건 (최근 15건 표시)")
o += [f"  - {p.relative_to(V).as_posix()} ({mtime(p):%m-%d})" for p in sorted(cards, key=mtime, reverse=True)[:15]]

# 8. 열린 확인 항목
o += ["", "## 8. 열린 확인 항목"]
for rel in ("02_프로젝트/봇박스제품/제품 수치 기준본.md", "01_본부운영/본부 한장요약.md"):
    p = V / rel
    if p.exists():
        items = [l.strip() for l in read(p).splitlines() if re.match(r"^\s*- \[ \]", l)]
        o += [f"- ({Path(rel).stem}) {i[6:]}" for i in items]

OUT.write_text("\n".join(o) + "\n", encoding="utf-8")
print(f"저장: {OUT.relative_to(V).as_posix()} ({len(o)}줄, {OUT.stat().st_size // 1024}KB)")