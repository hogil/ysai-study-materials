#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble textbook_v4/00_전체_지도.md from parts/ch00_*.md and resolve chapter pointers.

Usage:  python -P tools/v4_ch00_build.py [--check]

Pointer syntax inside the part files (resolved against the REAL headings of the chapter files, build fails otherwise):
    ⟦3:5⟧            -> 3장 §5
    ⟦3:5.2|t⟧        -> 3장 §5.2 「제목」
    ⟦3:5.2,5.4⟧      -> 3장 §5.2, §5.4
    ⟦3:기초2⟧ ⟦3:B3⟧ -> 3장 기초 2 / 3장 기초 B3
    ⟦3:~키워드⟧      -> 3장 §k 「키워드를 제목에 가진 첫 제목」
    ⟦3:page⟧         -> 3장 「한 쪽 요약」   (also: sum, exam, gloss, goal, basics, app, read)
Never modifies chapter files.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v4_overview_lib as L

PARTS = L.BOOK / "parts"
OUT = L.BOOK / "00_전체_지도.md"
PAT = re.compile(r"⟦(\d{1,2}):([^⟧|]+?)(\|t)?⟧")


def resolve(m, errors, where):
    ch, keys, t = int(m.group(1)), m.group(2), bool(m.group(3))
    outs = []
    for i, k in enumerate(x.strip() for x in keys.split(",")):
        try:
            full = L.render_ptr(ch, k, with_title=t)
        except KeyError as e:
            errors.append(f"{where}: {m.group(0)} -> missing heading {e}")
            return m.group(0)
        outs.append(full if i == 0 else full.split(" ", 1)[1])      # drop '3장 ' for the 2nd+ pointer
    return ", ".join(outs)


def main():
    files = sorted(PARTS.glob("ch00_*.md"))
    errors, n_ptr, chunks = [], 0, []
    for f in files:
        txt = f.read_text(encoding="utf-8")
        n_ptr += len(PAT.findall(txt))
        chunks.append(PAT.sub(lambda m: resolve(m, errors, f.name), txt).rstrip() + "\n")
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} unresolved pointers")
    body = "\n".join(chunks)
    for fig in re.findall(r"\]\((figures/[^)]+)\)", body):
        if not (L.BOOK / fig).exists():
            sys.exit(f"missing figure {fig}")
    if "⟦" in body:
        sys.exit("unresolved ⟦ left in output")
    OUT.write_text(body, encoding="utf-8")
    print(f"{len(files)} part files, {n_ptr} pointers resolved -> {OUT} ({OUT.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
