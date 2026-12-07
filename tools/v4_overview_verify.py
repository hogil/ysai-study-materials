#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Verify textbook_v4/00_전체_지도.md and 00_통합_용어집_색인.md against the 14 chapter files.

Usage:  python -P tools/v4_overview_verify.py [--numbers]

Checks (exit code 1 if a hard check fails):
  1. every chapter pointer  `N장 §5.2` / `N장 기초 3` / `N장 기초 B3` / `N장 「제목」`  (and the `, §7` continuations)
     matches a REAL heading of chapter N; a trailing 「short title」 must equal that heading's title
  2. every figures/... reference exists
  3. every definition in the merged glossary occurs verbatim in some chapter's `## 용어집`
  4. (--numbers) numeric tokens of 00_전체_지도.md that do not occur anywhere in the chapter files (manual review list)
Never modifies anything.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v4_overview_lib as L

FILES = [L.BOOK / "00_전체_지도.md", L.BOOK / "00_통합_용어집_색인.md"]
ITEM = r"(?:§\d+(?:\.\d+)*|기초 B?\d+|「[^」]+」)"
PTR = re.compile(rf"(\d{{1,2}})장 ({ITEM}(?: 「[^」]+」)?(?:, {ITEM}(?: 「[^」]+」)?)*)")
SPLIT = re.compile(rf"({ITEM})(?: 「([^」]+)」)?")


def check_item(n, item, title, errs, where):
    hs = L.all_headings(n)
    if item.startswith("§"):
        h = next((x for x in hs if x.num == item[1:]), None)
        if h is None:
            errs.append(f"{where}: {n}장 {item} has no such heading")
            return
    elif item.startswith("기초"):
        key = "기초" + item[3:] if not item[3:].startswith("B") else item[3:]
        h = next((x for x in hs if x.num == key), None)
        if h is None:
            errs.append(f"{where}: {n}장 {item} has no such basics heading")
            return
    else:
        name = item[1:-1]
        h = next((x for x in hs if x.title.startswith(name) or name in x.title), None)
        if h is None:
            errs.append(f"{where}: {n}장 {item} has no such heading")
            return
        return
    if title:
        st = L.short_title(h.title)
        t0 = title.rstrip("…")
        if not (st == title or st.startswith(t0) or t0.startswith(st.rstrip("…"))):
            errs.append(f"{where}: {n}장 {item} title mismatch: {title!r} vs {st!r}")


def main():
    errs, n_ptr, n_item = [], 0, 0
    for f in FILES:
        if not f.exists():
            errs.append(f"missing {f}")
            continue
        text = f.read_text(encoding="utf-8")
        for m in PTR.finditer(text):
            n = int(m.group(1))
            if not 1 <= n <= 14:
                continue
            n_ptr += 1
            for im in SPLIT.finditer(m.group(2)):
                n_item += 1
                check_item(n, im.group(1), im.group(2), errs, f.name)
        for fig in re.findall(r"\]\((figures/[^)]+)\)", text):
            if not (L.BOOK / fig).exists():
                errs.append(f"{f.name}: missing figure {fig}")
    # glossary definitions verbatim
    gl = FILES[1]
    if gl.exists():
        defs = set()
        for n in L.CHAPTERS:
            for t, d, _ in L.glossary(n):
                defs.add(d.strip())
        bad = 0
        n_rows = 0
        for line in gl.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^\| (.+?) \| (.+) \| → .*\|$", line)
            if m and "<br>" not in line:
                n_rows += 1
                d = m.group(2).replace("\\|", "|")
                if d not in defs:
                    bad += 1
                    if bad <= 5:
                        errs.append(f"glossary definition not found verbatim: {d[:60]}")
        print(f"glossary rows checked: {n_rows}, definitions not verbatim in a chapter glossary: {bad}")
    print(f"pointer groups checked: {n_ptr}, individual pointers: {n_item}, errors: {len(errs)}")
    for e in errs[:40]:
        print("  ERROR", e)
    if "--numbers" in sys.argv:
        corpus = "\n".join("\n".join(L.chapter_lines(n)) for n in L.CHAPTERS)
        text = FILES[0].read_text(encoding="utf-8")
        text = PTR.sub(" ", text)
        text = re.sub(r"Week \d+(?:-\d+)?|\d+장|\d+절|\d+주|`[^`]*(?:tools|parts|figures|\.md|\.py)[^`]*`|\(figures/[^)]+\)", " ", text)
        text = re.sub(r"\d{2}_[A-Za-z_]+\.md|\bv4\b", " ", text)
        toks = sorted(set(re.findall(r"\d[\d,]*\.\d+|\d{2,}(?:,\d{3})*", text)))
        miss = [t for t in toks if t not in corpus and t.rstrip(".") not in corpus]
        print(f"numeric tokens: {len(toks)}, not found verbatim in chapters: {len(miss)}")
        print("  ", ", ".join(miss))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
