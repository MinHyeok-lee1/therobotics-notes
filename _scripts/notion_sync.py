#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Obsidian → Notion 마일스톤 단방향 동기화 (TheRobotics 보관함)

- 보관함 안에서 frontmatter에 `type: milestone` 이 있는 노트만 동기화한다.
- frontmatter → Notion DB 속성, 본문 → Notion 블록으로 변환해 생성/업데이트(Upsert)한다.
- 처음 생성되면 Notion page ID를 노트의 `notion_page_id`에 자동 기록한다.
- 방향은 Obsidian → Notion 한쪽뿐이다. Notion에서 고친 내용은 다음 동기화 때 덮어써진다.

사용법 (보관함 루트에서):
  python _scripts/notion_sync.py init                # Notion DB에 필요한 속성(컬럼) 자동 생성/점검
  python _scripts/notion_sync.py sync --all          # 전체 마일스톤 동기화
  python _scripts/notion_sync.py sync --changed      # 직전 커밋에서 바뀐 파일만 (Git hook용)
  python _scripts/notion_sync.py sync 경로.md ...     # 특정 파일만
  python _scripts/notion_sync.py sync --all --dry-run  # API 호출 없이 변환 결과만 확인
  python _scripts/notion_sync.py sync --all --force    # 변경 감지 무시하고 전부 다시 올림
  python _scripts/notion_sync.py install-hook        # Git post-commit hook 설치
  python _scripts/notion_sync.py prune [--yes]       # 삭제된 노트의 Notion 페이지를 휴지통으로

설정: _scripts/.env
  NOTION_TOKEN=ntn_xxx
  NOTION_DATABASE_ID=<DB 링크 또는 ID>

필요 패키지: pip install requests pyyaml
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path

try:
    import requests
    import yaml
except ImportError:
    print("필요 패키지가 없습니다: pip install requests pyyaml")
    sys.exit(1)

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# ---------------------------------------------------------------- 설정
SCRIPT_DIR = Path(__file__).resolve().parent
VAULT = SCRIPT_DIR.parent
ENV_FILE = SCRIPT_DIR / ".env"
STATE_FILE = SCRIPT_DIR / ".sync_state.json"
LOCK_FILE = SCRIPT_DIR / ".sync.lock"

API = "https://api.notion.com/v1"
NOTION_VERSION = "2025-09-03"
NOTE_TYPE = "milestone"

EXCLUDE_DIRS = {".git", ".obsidian", ".trash", "_scripts", "node_modules"}
EXCLUDE_PREFIXES = ("99_시스템/Templates/",)

# Notion DB 속성 이름 (frontmatter 키 → Notion 컬럼명)
PROP = {
    "title": "제목",
    "project": "프로젝트",
    "status": "상태",
    "priority": "우선순위",
    "dates": "일정",          # start_date ~ end_date 날짜 범위 (타임라인용)
    "progress": "진행률",     # 0~100 → Notion 퍼센트(0~1)
    "path": "Obsidian 경로",
}
STATUS_OPTIONS = [("Backlog", "gray"), ("In Progress", "blue"),
                  ("Audit (Claude)", "purple"), ("Done", "green")]
PRIORITY_OPTIONS = [("High", "red"), ("Medium", "yellow"), ("Low", "gray")]

CODE_LANGS = {
    "mermaid": "mermaid", "python": "python", "py": "python", "c": "c",
    "cpp": "c++", "c++": "c++", "h": "c", "js": "javascript",
    "javascript": "javascript", "ts": "typescript", "typescript": "typescript",
    "json": "json", "yaml": "yaml", "yml": "yaml", "bash": "bash",
    "sh": "shell", "shell": "shell", "powershell": "powershell",
    "ps1": "powershell", "md": "markdown", "markdown": "markdown",
    "sql": "sql", "html": "html", "css": "css", "java": "java", "go": "go",
    "rust": "rust", "makefile": "makefile", "diff": "diff",
}
TEXT_LIMIT = 2000      # Notion rich_text 한 조각 최대 글자수
RICH_MAX_ITEMS = 100   # 블록 하나당 rich_text 최대 개수
APPEND_BATCH = 100     # 한 번에 추가 가능한 블록 수

FM_RE = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def log(msg):
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}", flush=True)


# ---------------------------------------------------------------- 환경
def load_env():
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    token = os.environ.get("NOTION_TOKEN", "")
    db = os.environ.get("NOTION_DATABASE_ID", "")
    if not token or not db:
        log(f"설정 누락: {ENV_FILE} 에 NOTION_TOKEN, NOTION_DATABASE_ID를 넣어주세요.")
        sys.exit(2)
    return token, extract_id(db)


def extract_id(s):
    """Notion 링크/ID 문자열에서 32자리 ID를 뽑는다 (링크면 경로의 마지막 ID)."""
    s = (s or "").strip().split("?")[0].split("#")[0]
    found = re.findall(
        r"[0-9a-fA-F]{8}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{12}", s)
    return found[-1].replace("-", "").lower() if found else ""


# ---------------------------------------------------------------- Notion API
class NotionError(Exception):
    def __init__(self, status, body):
        super().__init__(f"HTTP {status}: {body}")
        self.status = status
        self.body = body


class Notion:
    def __init__(self, token):
        self.s = requests.Session()
        self.s.headers.update({
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        })
        self._last = 0.0

    def req(self, method, path, body=None, params=None):
        for attempt in range(6):
            wait = 0.35 - (time.time() - self._last)   # 평균 3req/s 제한
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                r = self.s.request(method, API + path, json=body, params=params, timeout=30)
            except requests.RequestException as e:
                if attempt == 5:
                    raise
                log(f"  네트워크 오류, 재시도: {e}")
                time.sleep(2 * (attempt + 1))
                continue
            if r.status_code == 429:
                time.sleep(float(r.headers.get("Retry-After", "1")))
                continue
            if r.status_code >= 500 and attempt < 5:
                time.sleep(2 * (attempt + 1))
                continue
            if r.status_code >= 400:
                try:
                    detail = r.json().get("message", r.text)
                except ValueError:
                    detail = r.text
                raise NotionError(r.status_code, detail)
            return r.json() if r.text else {}
        raise NotionError(429, "재시도 한도 초과")

    def data_source_id(self, db_id):
        """DB ID → data source ID (2025-09-03 API). data source ID를 직접 준 경우도 처리."""
        try:
            db = self.req("GET", f"/databases/{db_id}")
            sources = db.get("data_sources") or []
            if sources:
                return sources[0]["id"]
        except NotionError as e:
            if e.status not in (400, 404):
                raise
        ds = self.req("GET", f"/data_sources/{db_id}")
        return ds["id"]

    def children(self, block_id):
        out, cursor = [], None
        while True:
            params = {"page_size": 100}
            if cursor:
                params["start_cursor"] = cursor
            res = self.req("GET", f"/blocks/{block_id}/children", params=params)
            out.extend(res.get("results", []))
            if not res.get("has_more"):
                return out
            cursor = res.get("next_cursor")

    def append(self, block_id, blocks):
        for i in range(0, len(blocks), APPEND_BATCH):
            self.req("PATCH", f"/blocks/{block_id}/children",
                     {"children": blocks[i:i + APPEND_BATCH]})

    def replace_children(self, page_id, blocks):
        for b in self.children(page_id):
            self.req("DELETE", f"/blocks/{b['id']}")
        self.append(page_id, blocks)


# ---------------------------------------------------------------- frontmatter
def split_frontmatter(text):
    m = FM_RE.match(text)
    if not m:
        return None, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        log(f"  YAML 파싱 실패: {e}")
        return None, text
    if not isinstance(fm, dict):
        return None, text
    return fm, text[m.end():]


def fm_str(v):
    if v is None:
        return ""
    if isinstance(v, (list, tuple)):
        v = v[0] if v else ""
    if isinstance(v, (date, datetime)):
        return v.strftime("%Y-%m-%d")
    s = str(v).strip()
    m = re.fullmatch(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]+))?\]\]", s)  # [[링크|별칭]]
    if m:
        s = (m.group(2) or m.group(1)).strip()
    return s


def select_val(v):
    s = fm_str(v).replace(",", " ")[:100]
    return {"select": {"name": s}} if s else {"select": None}


def build_props(fm, rel, stem):
    props = {
        PROP["title"]: {"title": rich(fm_str(fm.get("title")) or stem)},
        PROP["project"]: select_val(fm.get("project")),
        PROP["status"]: select_val(fm.get("status")),
        PROP["priority"]: select_val(fm.get("priority")),
        PROP["path"]: {"rich_text": rich(rel, inline=False)},
    }
    start, end = fm_str(fm.get("start_date")), fm_str(fm.get("end_date"))
    start = start if DATE_RE.match(start) else ""
    end = end if DATE_RE.match(end) else ""
    if not start and end:
        start, end = end, ""
    if start and end and end < start:
        log(f"  경고: end_date({end})가 start_date({start})보다 빠름 → 종료일 무시")
        end = ""
    props[PROP["dates"]] = {"date": {"start": start, "end": end if end and end != start else None}} \
        if start else {"date": None}
    try:
        p = max(0.0, min(100.0, float(fm.get("progress"))))
        props[PROP["progress"]] = {"number": round(p / 100.0, 4)}
    except (TypeError, ValueError):
        props[PROP["progress"]] = {"number": None}
    return props


def write_page_id(path, page_id):
    """frontmatter의 notion_page_id 줄만 고친다 (나머지 서식·줄바꿈은 그대로 유지)."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    m = FM_RE.match(text)
    if not m:
        return
    nl = "\r\n" if "\r\n" in text else "\n"
    fm_text = m.group(1)
    line = f'notion_page_id: "{page_id}"'
    pat = re.compile(r"(?m)^notion_page_id:[^\r\n]*")
    new_fm = pat.sub(line, fm_text, count=1) if pat.search(fm_text) else fm_text + nl + line
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text[:m.start(1)] + new_fm + text[m.end(1):])


# ---------------------------------------------------------------- Markdown → Notion 블록
INLINE = re.compile(
    r"\*\*(?P<b>.+?)\*\*"
    r"|`(?P<c>[^`]+)`"
    r"|\[\[(?P<wl>[^\]|]+)(?:\|(?P<wla>[^\]]+))?\]\]"
    r"|\[(?P<lt>[^\]]+)\]\((?P<lu>https?://[^)\s]+)\)"
    r"|~~(?P<s>.+?)~~"
    r"|==(?P<h>.+?)=="
    r"|(?<![\*\w])\*(?P<i>[^\*\n]+?)\*(?![\*\w])"
)


def _piece(text, link=None, **ann):
    out = []
    for i in range(0, len(text), TEXT_LIMIT):
        t = {"type": "text", "text": {"content": text[i:i + TEXT_LIMIT]}}
        if link:
            t["text"]["link"] = {"url": link}
        if ann:
            t["annotations"] = ann
        out.append(t)
    return out


def rich(text, inline=True):
    if not text:
        return []
    if not inline:
        return _piece(text)[:RICH_MAX_ITEMS]
    out, pos = [], 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            out += _piece(text[pos:m.start()])
        g = m.groupdict()
        if g["b"] is not None:
            out += _piece(g["b"], bold=True)
        elif g["c"] is not None:
            out += _piece(g["c"], code=True)
        elif g["wl"] is not None:
            target = g["wl"].split("#")[0].strip() or g["wl"]
            out += _piece((g["wla"] or target).strip(), color="blue")
        elif g["lt"] is not None:
            out += _piece(g["lt"], link=g["lu"])
        elif g["s"] is not None:
            out += _piece(g["s"], strikethrough=True)
        elif g["h"] is not None:
            out += _piece(g["h"], color="yellow_background")
        elif g["i"] is not None:
            out += _piece(g["i"], italic=True)
        pos = m.end()
    if pos < len(text):
        out += _piece(text[pos:])
    return out[:RICH_MAX_ITEMS]


def _blk(kind, text="", **extra):
    return {"object": "block", "type": kind, kind: {"rich_text": rich(text), **extra}}


def _code(content, lang):
    lang = CODE_LANGS.get((lang or "").lower(), "plain text")
    return {"object": "block", "type": "code",
            "code": {"rich_text": rich(content, inline=False) or _piece(" "), "language": lang}}


def _cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
CALLOUT_ICON = {"warning": "⚠️", "caution": "⚠️", "danger": "🚨", "error": "🚨",
                "tip": "💡", "info": "ℹ️", "note": "📝", "todo": "☑️",
                "question": "❓", "success": "✅", "check": "✅", "bug": "🐞"}


def md_to_blocks(body):
    lines = body.splitlines()
    blocks, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()

        fence = re.match(r"^\s*(`{3,}|~{3,})\s*([\w+#.-]*)", line)
        if fence:
            mark, lang, buf = fence.group(1), fence.group(2), []
            i += 1
            while i < n and not lines[i].strip().startswith(mark):
                buf.append(lines[i])
                i += 1
            i += 1
            blocks.append(_code("\n".join(buf), lang))
            continue

        if s.startswith("%%"):                          # Obsidian 주석 건너뜀
            if not (s.endswith("%%") and len(s) > 2):
                i += 1
                while i < n and "%%" not in lines[i]:
                    i += 1
            i += 1
            continue

        if not s:
            i += 1
            continue

        if s.startswith("|") and i + 1 < n and TABLE_SEP.match(lines[i + 1]):
            rows = [_cells(lines[i])]
            i += 2
            while i < n and lines[i].strip().startswith("|"):
                rows.append(_cells(lines[i]))
                i += 1
            width = max(len(r) for r in rows)
            blocks.append({"object": "block", "type": "table", "table": {
                "table_width": width, "has_column_header": True, "has_row_header": False,
                "children": [{"object": "block", "type": "table_row",
                              "table_row": {"cells": [rich(c) for c in r + [""] * (width - len(r))]}}
                             for r in rows[:100]]}})
            continue

        h = re.match(r"^(#{1,6})\s+(.*)", s)
        if h:
            blocks.append(_blk(f"heading_{min(len(h.group(1)), 3)}", h.group(2).strip()))
            i += 1
            continue

        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            blocks.append({"object": "block", "type": "divider", "divider": {}})
            i += 1
            continue

        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            c = re.match(r"^\[!(\w+)\][-+]?\s*(.*)", buf[0])
            if c:
                text = "\n".join(([c.group(2)] if c.group(2) else []) + buf[1:])
                blocks.append(_blk("callout", text,
                                   icon={"type": "emoji", "emoji": CALLOUT_ICON.get(c.group(1).lower(), "💡")}))
            else:
                blocks.append(_blk("quote", "\n".join(buf)))
            continue

        todo = re.match(r"^\s*[-*+]\s+\[([ xX/\-])\]\s*(.*)", line)
        if todo:
            blocks.append(_blk("to_do", todo.group(2), checked=todo.group(1) in "xX"))
            i += 1
            continue

        bullet = re.match(r"^\s*[-*+]\s+(.*)", line)
        if bullet:
            blocks.append(_blk("bulleted_list_item", bullet.group(1)))
            i += 1
            continue

        num = re.match(r"^\s*\d+[.)]\s+(.*)", line)
        if num:
            blocks.append(_blk("numbered_list_item", num.group(1)))
            i += 1
            continue

        blocks.append(_blk("paragraph", s))
        i += 1
    return blocks


# ---------------------------------------------------------------- 파일 탐색 / 상태
def is_excluded(rel):
    parts = rel.split("/")
    return any(p in EXCLUDE_DIRS for p in parts[:-1]) or rel.startswith(EXCLUDE_PREFIXES)


def all_notes():
    for p in VAULT.rglob("*.md"):
        rel = p.relative_to(VAULT).as_posix()
        if not is_excluded(rel):
            yield p


def changed_notes():
    try:
        out = subprocess.run(
            ["git", "-C", str(VAULT), "diff-tree", "--root", "--no-commit-id",
             "--name-only", "-r", "-z", "HEAD"],
            capture_output=True, check=True).stdout.decode("utf-8", "replace")
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        log(f"git 변경 목록 조회 실패: {e}")
        return []
    files = []
    for rel in filter(None, out.split("\0")):
        p = VAULT / rel
        if rel.endswith(".md") and p.exists() and not is_excluded(rel):
            files.append(p)
    return files


def load_state():
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}


def save_state(state):
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")


def digest(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- 명령
def cmd_init(notion, db_id):
    ds_id = notion.data_source_id(db_id)
    ds = notion.req("GET", f"/data_sources/{ds_id}")
    props = ds.get("properties", {})
    title_name = next((k for k, v in props.items() if v.get("type") == "title"), None)
    want = {
        PROP["project"]: ("select", {"select": {}}),
        PROP["status"]: ("select", {"select": {"options": [{"name": n, "color": c} for n, c in STATUS_OPTIONS]}}),
        PROP["priority"]: ("select", {"select": {"options": [{"name": n, "color": c} for n, c in PRIORITY_OPTIONS]}}),
        PROP["dates"]: ("date", {"date": {}}),
        PROP["progress"]: ("number", {"number": {"format": "percent"}}),
        PROP["path"]: ("rich_text", {"rich_text": {}}),
    }
    patch = {}
    if title_name and title_name != PROP["title"]:
        patch[title_name] = {"name": PROP["title"]}
    for name, (typ, schema) in want.items():
        if name not in props:
            patch[name] = schema
        elif props[name].get("type") != typ:
            log(f"경고: '{name}' 속성 타입이 {props[name].get('type')} 입니다 (필요: {typ}). Notion에서 수정해 주세요.")
    if patch:
        notion.req("PATCH", f"/data_sources/{ds_id}", {"properties": patch})
        log(f"속성 생성/수정 완료: {', '.join(patch)}")
    else:
        log("필요한 속성이 모두 있습니다.")
    log(f"data source ID: {ds_id}")


def page_alive(notion, page_id):
    try:
        p = notion.req("GET", f"/pages/{page_id}")
        return not (p.get("in_trash") or p.get("archived"))
    except NotionError as e:
        if e.status in (400, 404):
            return False
        raise


def sync_file(notion, ds_id, path, state, dry=False, force=False):
    with open(path, "r", encoding="utf-8-sig") as f:
        text = f.read()
    fm, body = split_frontmatter(text)
    if not fm or str(fm.get("type", "")).strip() != NOTE_TYPE:
        return "skip"
    rel = path.relative_to(VAULT).as_posix()
    props = build_props(fm, rel, path.stem)
    blocks = md_to_blocks(body)
    hp, hb = digest(props), digest(blocks)
    page_id = extract_id(fm_str(fm.get("notion_page_id")))
    st = {} if force else state.get(rel, {})

    if dry:
        log(f"[dry-run] {rel}: 속성 {len(props)}개, 블록 {len(blocks)}개, page_id={page_id or '(신규)'}")
        return "dry"

    if page_id and st.get("page_id") != page_id and not page_alive(notion, page_id):
        log(f"  {rel}: 기존 Notion 페이지가 없거나 휴지통에 있음 → 새로 생성")
        page_id = ""

    if not page_id:
        res = notion.req("POST", "/pages", {
            "parent": {"type": "data_source_id", "data_source_id": ds_id},
            "properties": props,
            "children": blocks[:APPEND_BATCH],
        })
        page_id = res["id"].replace("-", "")
        notion.append(page_id, blocks[APPEND_BATCH:])
        write_page_id(path, page_id)
        result = "created"
    else:
        result = "unchanged"
        if st.get("props") != hp:
            notion.req("PATCH", f"/pages/{page_id}", {"properties": props})
            result = "updated"
        if st.get("body") != hb:
            notion.replace_children(page_id, blocks)
            result = "updated"

    for old in [k for k, v in state.items() if k != rel and v.get("page_id") == page_id]:
        state.pop(old)   # 파일 이름/폴더를 바꾼 경우 예전 경로 기록 제거
    state[rel] = {"page_id": page_id, "props": hp, "body": hb}
    if result != "unchanged":
        log(f"  {result}: {rel}")
    return result


def cmd_sync(args):
    if args.all:
        files = list(all_notes())
    elif args.changed:
        files = changed_notes()
    else:
        files = [Path(f).resolve() for f in args.files]
    if not files:
        log("동기화할 파일 없음")
        return

    if args.dry_run:
        state = {}
        for p in files:
            sync_file(None, None, p, state, dry=True)
        if args.dump:
            fm, body = split_frontmatter(Path(files[0]).read_text(encoding="utf-8-sig"))
            print(json.dumps({"properties": build_props(fm or {}, "x", "x"),
                              "children": md_to_blocks(body)}, ensure_ascii=False, indent=1))
        return

    token, db_id = load_env()
    notion = Notion(token)
    ds_id = notion.data_source_id(db_id)
    state = load_state()
    counts = {}
    for p in files:
        try:
            r = sync_file(notion, ds_id, p, state, force=args.force)
        except NotionError as e:
            r = "error"
            log(f"  실패: {p.name}: {e}")
        counts[r] = counts.get(r, 0) + 1
        save_state(state)
    log("결과: " + (", ".join(f"{k} {v}" for k, v in counts.items() if k != "skip") or "변경 없음")
        + (f" (마일스톤 아닌 파일 {counts['skip']}개 제외)" if counts.get("skip") else ""))


def cmd_prune(args):
    token, _ = load_env()
    notion = Notion(token)
    state = load_state()
    alive_ids = {v.get("page_id") for k, v in state.items() if (VAULT / k).exists()}
    gone = [rel for rel, v in state.items()
            if not (VAULT / rel).exists() and v.get("page_id") not in alive_ids]
    for rel in [k for k in state if not (VAULT / k).exists() and k not in gone]:
        state.pop(rel)   # 이름만 바뀐 노트: 페이지는 살리고 예전 기록만 정리
    if not gone:
        save_state(state)
        log("정리할 항목 없음")
        return
    for rel in gone:
        log(f"{'휴지통 이동' if args.yes else '대상'}: {rel}")
        if args.yes:
            try:
                notion.req("PATCH", f"/pages/{state[rel]['page_id']}", {"in_trash": True})
            except NotionError as e:
                log(f"  실패: {e}")
            state.pop(rel, None)
    if args.yes:
        save_state(state)
    else:
        log("실제로 실행하려면 --yes 를 붙이세요.")


HOOK_MARK = "# notion-sync (auto-generated)"


def cmd_install_hook(_):
    hooks = VAULT / ".git" / "hooks"
    if not hooks.parent.exists():
        log("Git 저장소가 아닙니다.")
        sys.exit(1)
    hooks.mkdir(exist_ok=True)
    hook = hooks / "post-commit"
    if hook.exists() and HOOK_MARK not in hook.read_text(encoding="utf-8", errors="ignore"):
        hook.rename(hook.with_suffix(".bak"))
        log("기존 post-commit hook을 post-commit.bak 으로 백업했습니다.")
    py = Path(sys.executable).as_posix()
    hook.write_bytes((
        "#!/bin/sh\n"
        f"{HOOK_MARK}\n"
        'cd "$(git rev-parse --show-toplevel)" || exit 0\n'
        '[ -n "$NOTION_SYNC_SKIP_HOOK" ] && exit 0\n'
        f'"{py}" "_scripts/notion_sync.py" sync --changed >> "_scripts/sync.log" 2>&1 &\n'
        "exit 0\n").encode("utf-8"))
    try:
        hook.chmod(0o755)
    except OSError:
        pass
    log(f"설치 완료: {hook}")


def _pid_alive(pid):
    """잠금에 적힌 PID 프로세스가 살아 있는지 확인. Windows에서 os.kill(pid, 0)은 Ctrl+C 신호라 쓰지 않음."""
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.OpenProcess.restype = wintypes.HANDLE
        k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        k32.GetExitCodeProcess.restype = wintypes.BOOL
        k32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        k32.CloseHandle.argtypes = [wintypes.HANDLE]
        h = k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        try:
            code = wintypes.DWORD()
            if not k32.GetExitCodeProcess(h, ctypes.byref(code)):
                return False
            return code.value == 259  # STILL_ACTIVE
        finally:
            k32.CloseHandle(h)
    try:
        os.kill(pid, 0)
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def with_lock(fn, *a):
    if LOCK_FILE.exists():
        age = time.time() - LOCK_FILE.stat().st_mtime
        try:
            pid = int(LOCK_FILE.read_text().strip() or 0)
        except (OSError, ValueError):
            pid = 0
        if age < 600 and (pid == 0 or _pid_alive(pid)):
            log(f"다른 동기화가 실행 중이라 건너뜁니다. (PID {pid})")
            return
        log(f"남은 잠금 정리: PID {pid}, {int(age)}초 경과")
        LOCK_FILE.unlink(missing_ok=True)
    LOCK_FILE.write_text(str(os.getpid()))
    try:
        fn(*a)
    finally:
        LOCK_FILE.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser(description="Obsidian → Notion 마일스톤 동기화")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    s = sub.add_parser("sync")
    g = s.add_mutually_exclusive_group()
    g.add_argument("--all", action="store_true")
    g.add_argument("--changed", action="store_true")
    s.add_argument("files", nargs="*")
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--dump", action="store_true", help="dry-run 시 첫 파일의 변환 JSON 출력")
    s.add_argument("--force", action="store_true")
    p = sub.add_parser("prune")
    p.add_argument("--yes", action="store_true")
    sub.add_parser("install-hook")
    args = ap.parse_args()

    if args.cmd == "init":
        token, db_id = load_env()
        cmd_init(Notion(token), db_id)
    elif args.cmd == "sync":
        if not (args.all or args.changed or args.files):
            ap.error("--all, --changed, 또는 파일 경로를 지정하세요.")
        if args.dry_run:
            cmd_sync(args)
        else:
            with_lock(cmd_sync, args)
    elif args.cmd == "prune":
        cmd_prune(args)
    elif args.cmd == "install-hook":
        cmd_install_hook(args)


if __name__ == "__main__":
    main()
