#!/usr/bin/env python3
r"""check_placeholders.py — list unfinished items before submission.

Finds \todo{...}, \fixme{...}, \draftnote{...}, \lipsum and the template's
placeholder text ("Your Name", "Month Year", "Supervisor Name", ...) in the .tex
files a thesis is built from. The template itself is full of these by design, so
this is not part of `make`; run it before submitting.

A page switched off in preamble/config.tex (\RUdedicationfalse) is not in the thesis,
so a file that starts with \RUoptionalpage{dedication} is skipped when its switch is
false.

    python3 scripts/check_placeholders.py            # the repository
    python3 scripts/check_placeholders.py DIR        # another directory

Exit 0: nothing found. 1: unfinished items, listed as file:line.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN = ["main.tex", "preamble/metadata.tex", "frontmatter", "chapters", "appendices"]
MARKERS = re.compile(r"\\(todo|fixme|draftnote|RUoptionalpage)\{|\\lipsum\b")
OPTIONAL_PAGE = re.compile(r"\\RUoptionalpage\{([A-Za-z]+)\}")
SWITCH = re.compile(r"\\RU([A-Za-z]+)(true|false)(?![A-Za-z])")
PLACEHOLDERS = [
    "Your Name", "Month Year", "YYYY", "Mánuður Ár", "Supervisor Name", "Co-Supervisor Name",
    "Examiner Name", "Title of the Thesis", "Titill ritgerðarinnar", "Short Title of the Thesis",
    "keyword 1", "lykilorð 1", "0000-0000-0000-0000", "student@ru.is",
    "Department of XXX", "Name of Program",
]


def files(base: Path) -> list[Path]:
    out: list[Path] = []
    for item in SCAN:
        p = base / item
        if p.is_file():
            out.append(p)
        elif p.is_dir():
            out.extend(sorted(p.rglob("*.tex")))
    return out


def code(line: str) -> str:
    """The line without its comment."""
    return line.split("%", 1)[0] if not line.lstrip().startswith("%") else ""


def switched_off(base: Path) -> set[str]:
    """Switches whose last setting in preamble/config.tex is false."""
    config = base / "preamble" / "config.tex"
    state: dict[str, str] = {}
    if config.is_file():
        for line in config.read_text(encoding="utf-8").splitlines():
            for name, value in SWITCH.findall(code(line)):
                state[name] = value
    return {name for name, value in state.items() if value == "false"}


def scan(base: Path) -> list[str]:
    found = []
    off = switched_off(base)
    for path in files(base):
        text = path.read_text(encoding="utf-8")
        page = OPTIONAL_PAGE.search("\n".join(code(l) for l in text.splitlines()))
        if page and page.group(1) in off:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            code_part = code(line)
            if not code_part.strip():
                continue
            hits = [m.group(0) for m in MARKERS.finditer(code_part)] + [p for p in PLACEHOLDERS if p in code_part]
            if hits:
                rel = path.relative_to(base)
                found.append(f"{rel}:{n}: {', '.join(hits)}")
    return found


def main(argv: list[str]) -> int:
    base = Path(argv[1]).resolve() if len(argv) > 1 else ROOT
    found = scan(base)
    for f in found:
        print(f"  ✗ {f}")
    print(f"check_placeholders: {len(found)} unfinished item(s)" + (" — clean" if not found else ""))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
