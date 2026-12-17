#!/usr/bin/env python3
"""Manage tri-color LaTeX review macros (\revmod blue, \revkeep red) cleanly.

Usage:
    # Add review macros to main.tex preamble
    python toggle_review_colors.py --init-macros path/to/main.tex

    # Strip all \revmod{...} and \revkeep{...} wrappers (nested-brace safe)
    python toggle_review_colors.py --strip path/to/manuscript_dir_or_file [--dry-run]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple


MACRO_BLOCK = (
    "% --- Review color macros (auto-removable via toggle_review_colors.py) ---\n"
    "\\usepackage{xcolor}\n"
    "\\newcommand{\\revmod}[1]{\\textcolor{blue}{#1}}\n"
    "\\newcommand{\\revkeep}[1]{\\textcolor{red}{#1}}\n"
    "% --- End review color macros ---\n"
)


def unwrap_command(text: str, cmd: str) -> Tuple[str, int]:
    """Unwrap all occurrences of \\cmd{...}, safely handling arbitrarily nested braces."""
    token = f"\\{cmd}{{"
    out: List[str] = []
    i = 0
    n = len(text)
    count = 0

    while i < n:
        pos = text.find(token, i)
        if pos == -1:
            out.append(text[i:])
            break
        # Ensure we didn't match a suffix of a longer macro name
        if pos > 0 and text[pos - 1] == "\\":
            out.append(text[i : pos + len(token)])
            i = pos + len(token)
            continue

        out.append(text[i:pos])
        j = pos + len(token)
        depth = 1
        while j < n and depth > 0:
            ch = text[j]
            if ch == "\\" and j + 1 < n:
                j += 2
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            j += 1

        if depth == 0:
            inner = text[pos + len(token) : j - 1]
            # Recursively unwrap nested calls of the same command
            inner_clean, sub_cnt = unwrap_command(inner, cmd)
            out.append(inner_clean)
            count += 1 + sub_cnt
            i = j
        else:
            # Unbalanced brace fallback: keep untouched to avoid corruption
            out.append(text[pos:])
            break

    return "".join(out), count


def strip_tex_file(path: Path, dry_run: bool = False) -> Tuple[int, int]:
    orig = path.read_text(encoding="utf-8")
    text = orig

    # Remove macro definitions and marker comments
    text = re.sub(r"% --- Review color macros[^\n]*\n?", "", text)
    text = re.sub(r"% --- End review color macros[^\n]*\n?", "", text)
    text = re.sub(r"\\newcommand\{\\revmod\}\[1\]\{[^\n]*\}\n?", "", text)
    text = re.sub(r"\\newcommand\{\\revkeep\}\[1\]\{[^\n]*\}\n?", "", text)

    text, c_mod = unwrap_command(text, "revmod")
    text, c_keep = unwrap_command(text, "revkeep")

    # Remove \usepackage{xcolor} only if no other color commands remain
    if not re.search(r"\\(?:textcolor|color|colorbox|fcolorbox|definecolor|pagecolor)\b", text):
        text = re.sub(r"\\usepackage(?:\[[^\]]*\])?\{xcolor\}\n?", "", text)

    if text != orig and not dry_run:
        path.write_text(text, encoding="utf-8")
    return c_mod, c_keep


def init_macros(main_tex: Path) -> bool:
    text = main_tex.read_text(encoding="utf-8")
    if "\\newcommand{\\revmod}" in text:
        print(f"Review macros already present in {main_tex}")
        return False

    anchor = "\\begin{document}"
    idx = text.find(anchor)
    if idx == -1:
        print(f"[ERROR] Could not find {anchor} in {main_tex}", file=sys.stderr)
        return False

    block = MACRO_BLOCK
    if re.search(r"\\usepackage(?:\[[^\]]*\])?\{xcolor\}", text):
        block = block.replace("\\usepackage{xcolor}\n", "")

    updated = text[:idx] + block + "\n" + text[idx:]
    main_tex.write_text(updated, encoding="utf-8")
    print(f"Inserted review macros into {main_tex}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize or strip LaTeX tri-color review macros.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--init-macros", help="Main .tex file to inject \\revmod / \\revkeep macros into")
    group.add_argument("--strip", help="Single .tex file or directory to strip review macros from")
    parser.add_argument("--dry-run", action="store_true", help="Report counts without modifying files")
    args = parser.parse_args()

    if args.init_macros:
        ok = init_macros(Path(args.init_macros))
        return 0 if ok else 0

    target = Path(args.strip)
    if not target.exists():
        print(f"[ERROR] Path not found: {target}", file=sys.stderr)
        return 1

    files = [target] if target.is_file() else sorted(p for p in target.rglob("*.tex") if "archive" not in p.parts)
    total_mod = 0
    total_keep = 0
    for f in files:
        cm, ck = strip_tex_file(f, dry_run=args.dry_run)
        if cm or ck:
            tag = "[DRY-RUN] " if args.dry_run else ""
            print(f"{tag}{f}: unwrapped {cm} \\revmod, {ck} \\revkeep")
        total_mod += cm
        total_keep += ck

    print(f"Total unwrapped: {total_mod} \\revmod, {total_keep} \\revkeep across {len(files)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
