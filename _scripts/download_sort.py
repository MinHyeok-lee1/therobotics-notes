"""다운로드 폴더의 문서를 바탕화면 번호 폴더로 옮긴다 (작업 스케줄러: 매일 09:00).

사용: pythonw download_sort.py            실제 실행
      python  download_sort.py --dry-run  계획만 출력 (아무것도 바꾸지 않음)

규칙
- 파일 이름 키워드로 대상 폴더를 정한다 (RULES 위에서부터 처음 맞는 것).
- 맞는 규칙이 없으면 다운로드에 그대로 둔다 (로그에 "미분류").
- 대상에 같은 이름이 있으면: 내용이 같으면 다운로드 쪽을 휴지통으로, 다르면 "_다운로드YYYY-MM-DD"를 붙여 옮긴다.
- 설치 파일(.exe .msi .msix .appx)과 오래된 Office 잠금 파일(~$*)은 하루가 지나면 휴지통으로 보낸다.
- 받는 중인 파일(.crdownload .part .tmp)과 10분 안에 바뀐 파일, 폴더는 건드리지 않는다.
- 영구 삭제는 하지 않는다. 지우는 것은 모두 휴지통으로 간다.
- 기록: 같은 폴더의 download_sort.log (UTF-8)
"""
import argparse
import hashlib
import os
import re
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path

HOME = Path(os.environ.get("USERPROFILE") or Path.home())
DL = HOME / "Downloads"
DESK = HOME / "Desktop"
DEV = DESK / "0. 개발 문서"
OPS = DESK / "1. 운영 문서"
APPL = DESK / "4. 지원자 모음"
LOG = Path(__file__).with_name("download_sort.log")

# (대상 폴더, 파일 이름 정규식) — 위에서부터 처음 맞는 규칙을 쓴다. 대소문자 무시.
RULES = [
    (APPL, r"이력서|resume|포트폴리오|portfolio|면접|자기소개서"),
    (OPS / "사업비 증빙", r"영수증|receipt|invoice|인보이스|결제내역|거래내역|거래명세서|cinv-"),
    (OPS / "특허", r"DP20\d\d-\d{4}|특허|지식재산|출원"),
    (OPS / "봇박스M조달", r"혁신시제품|수요자제안|지정공고|조달"),
    (OPS / "일본수출", r"유니전자|일본|japan"),
    (OPS / "홍보영상", r"홍보|콘티"),
    (DEV / "인증 관련", r"telec|기테키|技適|kemi|전파인증|kc인증"),
    (DEV / "카이스트", r"kaist|카이스트|realsense|리얼센스|jetson|젯슨|rosbag|최경환|애로기술|\.db3$"),
    (DEV / "모듈화", r"모듈화|canhub|인터페이스_?명세서|(^|[^a-z])pcb([^a-z]|$)|\.ioc$"),
    (DEV / "UWB", r"uwb|dw3000|dwm3000|dw3120|stm32|이브이텍"),
    (DEV / "ESS운반차", r"(^|[^a-z])ess([^a-z]|$)|운반차|퀀텀솔루션|플렉싱크"),
    (DEV / "기계팀", r"(^|[^a-z])bom([^a-z]|$)|기계|에이엠텍|solidworks|\.sldprt$|\.sldasm$|\.step$|\.stp$"),
    (DEV / "봇박스", r"botbox|봇박스|safyon|(^|[^a-z])bms([^a-z]|$)|ugv"),
    (OPS, r"회의록|청사진|업무현황|업무 현황|출장|경영회의|(^|[^a-z])ir([^a-z]|$)|ir용|국방|견적서"),
]
RULES = [(dest, re.compile(pat, re.IGNORECASE)) for dest, pat in RULES]

INSTALLER_EXT = {".exe", ".msi", ".msix", ".appx"}
PARTIAL_EXT = {".crdownload", ".part", ".partial", ".tmp", ".download"}
SKIP_NAMES = {"desktop.ini", "thumbs.db"}
MIN_AGE_S = 10 * 60          # 10분 안에 바뀐 파일은 건너뜀
JUNK_AGE_S = 24 * 60 * 60    # 설치 파일·잠금 파일은 하루 지난 것만 휴지통으로


def to_recycle_bin(path: Path) -> bool:
    """Windows 휴지통으로 보낸다. 실패하면 False."""
    if os.name != "nt":
        return False
    import ctypes
    from ctypes import wintypes

    class SHFILEOPSTRUCTW(ctypes.Structure):
        _fields_ = [
            ("hwnd", wintypes.HWND),
            ("wFunc", wintypes.UINT),
            ("pFrom", wintypes.LPCWSTR),
            ("pTo", wintypes.LPCWSTR),
            ("fFlags", ctypes.c_uint16),
            ("fAnyOperationsAborted", wintypes.BOOL),
            ("hNameMappings", ctypes.c_void_p),
            ("lpszProgressTitle", wintypes.LPCWSTR),
        ]

    FO_DELETE = 3
    flags = 0x0040 | 0x0010 | 0x0004 | 0x0400  # ALLOWUNDO | NOCONFIRMATION | SILENT | NOERRORUI
    op = SHFILEOPSTRUCTW(None, FO_DELETE, str(path) + "\0", None, flags, False, None, None)
    rc = ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op))
    return rc == 0 and not op.fAnyOperationsAborted and not path.exists()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def same_content(a: Path, b: Path) -> bool:
    return a.stat().st_size == b.stat().st_size and sha256(a) == sha256(b)


def pick_dest(name: str):
    for dest, pat in RULES:
        if pat.search(name):
            return dest
    return None


def free_name(dest_dir: Path, src: Path) -> Path:
    tag = datetime.fromtimestamp(src.stat().st_mtime).strftime("%Y-%m-%d")
    cand = dest_dir / f"{src.stem}_다운로드{tag}{src.suffix}"
    n = 2
    while cand.exists():
        cand = dest_dir / f"{src.stem}_다운로드{tag}_{n}{src.suffix}"
        n += 1
    return cand


def run(dry: bool) -> list:
    now = time.time()
    lines = []

    def rec(result, name, where=""):
        lines.append(f"{result} | {name}" + (f" | {where}" if where else ""))

    if not DL.is_dir():
        rec("오류", str(DL), "다운로드 폴더 없음")
        return lines

    for p in sorted(DL.iterdir(), key=lambda x: x.name):
        name = p.name
        if p.is_dir():
            rec("건너뜀(폴더)", name)
            continue
        if name.lower() in SKIP_NAMES:
            continue
        age = now - p.stat().st_mtime
        ext = p.suffix.lower()

        if ext in PARTIAL_EXT:
            rec("건너뜀(받는 중)", name)
            continue
        if name.startswith("~$") or ext in INSTALLER_EXT:
            if age < JUNK_AGE_S:
                rec("건너뜀(하루 안 지남)", name)
            elif dry:
                rec("휴지통 예정", name)
            else:
                rec("휴지통" if to_recycle_bin(p) else "휴지통 실패", name)
            continue
        if age < MIN_AGE_S:
            rec("건너뜀(10분 안에 바뀜)", name)
            continue

        dest_dir = pick_dest(name)
        if dest_dir is None:
            rec("미분류(그대로 둠)", name)
            continue
        if not dest_dir.is_dir():
            rec("건너뜀(대상 폴더 없음)", name, str(dest_dir))
            continue

        target = dest_dir / name
        if target.exists():
            if same_content(p, target):
                if dry:
                    rec("중복 → 휴지통 예정", name, str(target))
                else:
                    rec("중복 → 휴지통" if to_recycle_bin(p) else "중복 → 휴지통 실패", name, str(target))
                continue
            target = free_name(dest_dir, p)

        if dry:
            rec("이동 예정", name, str(target))
        else:
            try:
                shutil.move(str(p), str(target))
                rec("이동", name, str(target))
            except OSError as err:
                rec("이동 실패", name, f"{target} ({err})")
    return lines


def main():
    ap = argparse.ArgumentParser(description="다운로드 → 바탕화면 번호 폴더 정리")
    ap.add_argument("--dry-run", action="store_true", help="계획만 출력")
    args = ap.parse_args()

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = run(args.dry_run)
    moved = sum(1 for l in lines if l.startswith("이동 |") or l.startswith("이동 예정"))
    head = f"[{stamp}] {'계획(dry-run)' if args.dry_run else '실행'}: 이동 {moved}건, 전체 기록 {len(lines)}줄"
    out = [head] + [f"[{stamp}]   {l}" for l in lines]

    for l in out:
        try:
            print(l)
        except Exception:
            pass
    if not args.dry_run:
        with LOG.open("a", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()