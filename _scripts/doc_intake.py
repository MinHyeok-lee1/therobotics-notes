#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
문서 수신 및 변환 카드 생성 스크립트 (TheRobotics)
"""

import os
import sys
import re
import shutil
import hashlib
import argparse
from pathlib import Path
from datetime import datetime

# Windows 콘솔 인코딩 대응
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

VAULT = Path(__file__).resolve().parent.parent
EXCLUDE_DIRS = {".git", ".obsidian", ".trash", "_scripts", "node_modules"}
EXCLUDE_RULE_PATTERNS = re.compile(r"이력서|사직서|재무제표|사업자등록증|영수증|거래명세서|거래내역")

PRIVACY_PATTERNS = [
    re.compile(r"(?<!\d)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])-?[1-4]\d{6}(?!\d)"),    # 주민번호
    re.compile(r"(?<!\d)01[016789][-. ]?\d{3,4}[-. ]?\d{4}(?!\d)"),                       # 휴대전화
    re.compile(r"[a-zA-Z0-9_.+-]+@(gmail|naver|daum|hanmail|kakao|nate)\.[a-zA-Z0-9-.]+"), # 개인 메일
]


def yaml_str(s):
    if s is None:
        return '""'
    escaped = str(s).replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def get_sha256(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()


def find_existing_cards_by_sha():
    sha_map = {}
    for md_file in VAULT.rglob("*.md"):
        rel = md_file.relative_to(VAULT).as_posix()
        parts = rel.split("/")
        if any(p in EXCLUDE_DIRS for p in parts[:-1]):
            continue
        try:
            with open(md_file, "r", encoding="utf-8-sig", errors="ignore") as f:
                header = []
                for _ in range(35):
                    line = f.readline()
                    if not line:
                        break
                    header.append(line)
                    if line.strip() == "---" and len(header) > 1:
                        break
                header_text = "".join(header)
                if "type: doc" in header_text:
                    m = re.search(r'sha256:\s*["\']?([0-9a-fA-F]+)', header_text)
                    if m:
                        sha_val = m.group(1).lower()
                        sha_map[sha_val[:12]] = rel
        except Exception:
            continue
    return sha_map


def extract_text(file_path):
    ext = file_path.suffix.lower()
    tool = "markitdown"
    text = ""
    error = None

    if ext in [".pdf", ".docx", ".pptx", ".xlsx", ".html", ".htm"]:
        try:
            from markitdown import MarkItDown
            md = MarkItDown()
            res = md.convert(str(file_path))
            text = res.text_content or ""
        except Exception as e:
            error = f"markitdown 오류: {e}"[:200]
            text = ""
        
        # PDF OCR fallback if text < 300 chars
        if ext == ".pdf" and len(text.strip()) < 300:
            try:
                import fitz
                from PIL import Image
                import pytesseract
                doc = fitz.open(str(file_path))
                ocr_part = []
                for page in doc:
                    pix = page.get_pixmap()
                    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                    ocr_part.append(pytesseract.image_to_string(img, lang="kor+eng"))
                if ocr_part:
                    ocr_combined = "\n".join(ocr_part)
                    if len(ocr_combined.strip()) > len(text.strip()):
                        text = ocr_combined
                        tool = "tesseract kor+eng"
                        error = None
            except Exception as e:
                ocr_err = f"OCR 오류: {e}"[:200]
                error = f"{error}; {ocr_err}" if error else ocr_err

    elif ext == ".hwp":
        tool = "pyhwp(hwp5txt)"
        hwp_cmd = shutil.which("hwp5txt")
        if not hwp_cmd:
            candidate = Path(sys.executable).parent / "Scripts" / "hwp5txt.exe"
            if candidate.exists():
                hwp_cmd = str(candidate)
        if not hwp_cmd:
            error = "hwp5txt 없음(PATH)"
        else:
            try:
                import subprocess
                res = subprocess.run([hwp_cmd, str(file_path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
                if res.returncode == 0:
                    text = res.stdout
                else:
                    error = (res.stderr[:200].strip() or f"hwp5txt 오류(code {res.returncode})")
            except Exception as e:
                error = f"hwp5txt 실행 오류: {e}"[:200]

    elif ext == ".hwpx":
        tool = "hwpx_xml"
        try:
            import zipfile
            import xml.etree.ElementTree as ET
            parts = []
            with zipfile.ZipFile(file_path, "r") as z:
                for name in z.namelist():
                    if name.startswith("Contents/section") and name.endswith(".xml"):
                        tree = ET.fromstring(z.read(name))
                        for elem in tree.iter():
                            if elem.text:
                                parts.append(elem.text)
            text = " ".join(parts)
        except Exception as e:
            error = f"hwpx 추출 오류: {e}"[:200]
            text = ""

    elif ext in [".png", ".jpg", ".jpeg", ".bmp", ".tiff"]:
        tool = "tesseract kor+eng"
        try:
            from PIL import Image
            import pytesseract
            text = pytesseract.image_to_string(Image.open(file_path), lang="kor+eng")
        except Exception as e:
            error = f"tesseract 오류: {e}"[:200]
            text = ""

    else:
        tool = "text"
        try:
            text = file_path.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            error = f"텍스트 읽기 오류: {e}"[:200]
            text = ""

    return text, tool, error


def mask_privacy(text):
    total_count = 0
    masked_text = text
    for pat in PRIVACY_PATTERNS:
        matches = list(pat.finditer(masked_text))
        total_count += len(matches)
        masked_text = pat.sub("[가림]", masked_text)
    return masked_text, total_count


def process_file(file_path, args, sha_map):
    fname = file_path.name
    if EXCLUDE_RULE_PATTERNS.search(fname):
        print(f"제외(규칙): {fname}")
        return

    full_sha = get_sha256(file_path)
    sha12 = full_sha[:12].lower()

    if sha12 in sha_map:
        print(f"중복: {sha_map[sha12]}")
        return

    to_rel = Path(args.to)
    target_to_dir = (VAULT / to_rel).resolve()
    doc_dir = target_to_dir / "문서"
    orig_dir = doc_dir / "원본"

    # Destination paths with collision avoidance
    orig_stem = file_path.stem
    orig_suffix = file_path.suffix
    target_orig_file = orig_dir / fname
    idx = 2
    while target_orig_file.exists():
        chosen_fname = f"{orig_stem} ({idx}){orig_suffix}"
        target_orig_file = orig_dir / chosen_fname
        idx += 1
    
    # Text extraction & privacy masking
    raw_text, tool, error = extract_text(file_path)
    clean_text, masked_count = mask_privacy(raw_text)
    char_count = len(clean_text.strip())

    if "tesseract" in tool:
        conversion = "OCR"
    elif char_count > 50:
        conversion = "완전"
    elif char_count > 0:
        conversion = "부분"
    else:
        conversion = "실패"

    # Card title and unique file name
    base_stem = file_path.stem
    card_title = base_stem
    card_file = doc_dir / f"{card_title}.md"
    c_idx = 2
    while card_file.exists():
        card_title = f"{base_stem} ({c_idx})"
        card_file = doc_dir / f"{card_title}.md"
        c_idx += 1

    card_rel = card_file.relative_to(VAULT).as_posix()
    orig_rel = target_orig_file.relative_to(VAULT).as_posix()

    # Project link determination
    to_parts = to_rel.parts
    if len(to_parts) >= 2 and to_parts[0] == "02_프로젝트":
        project_name = to_parts[1]
        project_link = f'"[[{project_name}_허브]]"'
    else:
        project_link = '""'

    doc_date = datetime.now().strftime("%Y-%m-%d")
    size_mb = file_path.stat().st_size / (1024 * 1024)
    doc_kind = args.kind or "보고서"
    err_suffix = f" 오류={error}" if error else ""

    if args.dry_run:
        print(f"생성 예정: {card_rel} / 원본: {orig_rel} (변환={tool}, {char_count}자, 가림 {masked_count}건){err_suffix}")
        return

    # Actual file operations: ensure directory and double check destination does not exist
    orig_dir.mkdir(parents=True, exist_ok=True)
    if target_orig_file.exists():
        print(f"오류: 대상 원본 파일이 이미 존재합니다 (덮어쓰기 방지): {target_orig_file}", file=sys.stderr)
        return

    inbox_dir = (VAULT / "00_수신함" / "문서").resolve()
    is_inbox = file_path.parent.resolve() == inbox_dir

    if is_inbox:
        shutil.move(str(file_path), str(target_orig_file))
    else:
        shutil.copy2(str(file_path), str(target_orig_file))

    # Generate Card
    err_line = f"conversion_error: {yaml_str(error)}\n" if error else ""
    card_content = f"""---
type: doc
title: {yaml_str(card_title)}
doc_kind: {doc_kind}
version: ""
doc_date: {doc_date}
status: 현행
project: {project_link}
original_path: {yaml_str(orig_rel)}
sha256: "{sha12}"
size_mb: {size_mb:.2f}
tags: [문서]
conversion: {conversion}
conversion_tool: {yaml_str(tool)}
converted_chars: {char_count}
masked_count: {masked_count}
{err_line}---
# {card_title}

> [!info] 원본 파일
> - 현행: [[{orig_rel}]]

## 본문

{clean_text}
"""
    with open(card_file, "w", encoding="utf-8") as f:
        f.write(card_content)

    sha_map[sha12] = card_rel
    print(f"생성: {card_rel} / 원본: {orig_rel} (변환={tool}, {char_count}자, 가림 {masked_count}건){err_suffix}")


def main():
    parser = argparse.ArgumentParser(description="문서 수신 및 변환 카드 생성")
    parser.add_argument("path", help="처리할 원본 파일 또는 00_수신함/문서 디렉터리")
    parser.add_argument("--to", required=True, help="저장할 볼트 상대 디렉터리 (예: 02_프로젝트/일본수출)")
    parser.add_argument("--kind", default="보고서", help="문서 종류 (기본값: 보고서)")
    parser.add_argument("--dry-run", action="store_true", help="실제 파일 변경 없이 시뮬레이션")

    args = parser.parse_args()

    target_path = Path(args.path)
    if not target_path.is_absolute():
        target_path = (VAULT / target_path).resolve()

    if not target_path.exists():
        print(f"오류: 경로가 존재하지 않습니다: {target_path}", file=sys.stderr)
        sys.exit(1)

    sha_map = find_existing_cards_by_sha()

    if target_path.is_dir():
        files = [p for p in target_path.iterdir() if p.is_file() and p.name != ".gitkeep"]
        if not files:
            print("수신함에 처리할 파일이 없습니다.")
            return
        for f in files:
            process_file(f, args, sha_map)
    else:
        process_file(target_path, args, sha_map)


if __name__ == "__main__":
    main()