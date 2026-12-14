#!/usr/bin/env python3
r"""build_variant.py — build the template with the overrides in tests/variants/<name>.tex,
in a scratch copy, and run the quality gates on the result.

A variant file holds only overrides (\renewcommand{\RUlanguage}{icelandic}, \RUcoifalse,
...). They are added to the end of the current preamble/config.tex, which ruthesis.cls
then reads, so a variant can never fall out of step with config.tex. Files under
tests/variants/<name>.files/ are copied into the scratch copy (e.g. placeholder PDFs).
A variant containing "% EXPECT-ERROR: <text>" must FAIL to build with <text> in its log.

Every switch in preamble/config.tex has a variant that exercises it, so a change to
the template cannot silently break a configuration nobody built.

    python3 scripts/build_variant.py icelandic          # one variant
    python3 scripts/build_variant.py --all              # every tests/variants/*.tex
    python3 scripts/build_variant.py --list [--json]

Output PDFs land in .build/variants/<name>.pdf for inspection; logs beside them.
Exit 0 when every requested variant builds and passes the gates, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VARIANTS = ROOT / "tests" / "variants"
OUT = ROOT / ".build" / "variants"
SKIP = {".git", ".build", "main.pdf", "output", ".scratch", "__pycache__"}


def copy_tree(dst: Path) -> None:
    for item in ROOT.iterdir():
        if item.name in SKIP:
            continue
        if item.is_dir():
            shutil.copytree(item, dst / item.name, ignore=shutil.ignore_patterns("__pycache__", ".build"))
        else:
            shutil.copy2(item, dst / item.name)


def build(name: str) -> bool:
    variant = VARIANTS / f"{name}.tex"
    if not variant.exists():
        print(f"✗ {name}: no such variant ({variant})")
        return False
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f"ruvariant-{name}-") as tmp:
        work = Path(tmp)
        copy_tree(work)
        overrides = variant.read_text(encoding="utf-8")
        config = (ROOT / "preamble" / "config.tex").read_text(encoding="utf-8")
        (work / "preamble" / "config.tex").write_text(
            config.rstrip("\n") + f"\n% --- overrides from tests/variants/{name}.tex ---\n" + overrides + "\n",
            encoding="utf-8")
        files = VARIANTS / f"{name}.files"
        if files.is_dir():
            shutil.copytree(files, work, dirs_exist_ok=True)
        expect = next((l.split("EXPECT-ERROR:", 1)[1].strip() for l in overrides.splitlines() if "EXPECT-ERROR:" in l), None)
        cmd = ["latexmk", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
        res = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
        log = work / "main.log"
        if log.exists():
            shutil.copy2(log, OUT / f"{name}.log")
        if expect is not None:
            text = log.read_text(encoding="latin-1") if log.exists() else ""
            if res.returncode != 0 and expect in text:
                print(f"✓ {name}: failed as expected ({expect!r} in the log)")
                return True
            print(f"✗ {name}: expected the build to fail with {expect!r}; exit {res.returncode}")
            return False
        if res.returncode != 0 or not (work / "main.pdf").exists():
            print(f"✗ {name}: LaTeX build failed (exit {res.returncode}); log: {OUT / (name + '.log')}")
            err = [l for l in log.read_text(encoding="latin-1").splitlines() if l.startswith("!")] if log.exists() else []
            for l in err[:5]:
                print(f"    {l}")
            return False
        shutil.copy2(work / "main.pdf", OUT / f"{name}.pdf")
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "run_gates.py"), str(OUT / f"{name}.log")],
                           capture_output=True, text=True)
        ok = r.returncode == 0
        if not ok:
            print(f"✗ {name}: a quality gate failed\n{r.stdout.strip()}")
        if ok:
            print(f"✓ {name}: built and clean -> {OUT / (name + '.pdf')}")
        return ok


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("names", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--json", action="store_true", help="with --list: print the names as a JSON array (for CI)")
    args = ap.parse_args(argv)
    names = sorted(p.stem for p in VARIANTS.glob("*.tex"))
    if args.list:
        print(json.dumps(names) if args.json else "\n".join(names))
        return 0
    todo = names if args.all or not args.names else args.names
    results = [build(n) for n in todo]
    print(f"build_variant: {sum(results)} of {len(results)} variant(s) clean")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
