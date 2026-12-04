#!/usr/bin/env python
"""Assemble textbook v4 chapter 01 from parts/ch01_*.md and verify it.

Usage: python -P tools/v4_ch01_build.py            # build 01_intro.md and print the verification report
       python -P tools/v4_ch01_build.py --check    # verify only (no write)
Never touches v3, other chapters or any slide/figure file. Output: Multimodal/textbook_v4/01_intro.md
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4")
OUT = os.path.join(BOOK, "01_intro.md")
NPAGES = 62


def build():
    parts = sorted(glob.glob(os.path.join(BOOK, "parts", "ch01_*.md")))
    text = ""
    for p in parts:
        with open(p, encoding="utf-8") as f:
            t = f.read().strip("\n")
        text += t + "\n\n"
    text = text.rstrip("\n") + "\n"
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print("built", OUT, "from", len(parts), "parts")
    return text


def verify(text):
    refs = re.findall(r"!\[[^\]]*\]\((figures/[^)]+)\)", text)
    missing = [r for r in refs if not os.path.exists(os.path.join(BOOK, r))]
    slide = [r for r in refs if re.fullmatch(r"figures/01_p\d\d\.png", r)]
    crops = [r for r in refs if "_crop_" in r]
    raw = [r for r in refs if "01_raw_" in r]
    paper = [r for r in refs if "01_paper_" in r]
    diag = [r for r in refs if "01_diag_" in r]
    print("image refs:", len(refs), "unique:", len(set(refs)))
    print("slide images:", len(slide), "unique:", len(set(slide)))
    print("raw slide rasters:", len(set(raw)), "crops:", len(set(crops)), "paper figs:", len(set(paper)), "diagrams:", len(set(diag)))
    print("extra visuals (crops+raw+paper+diag):", len(set(crops)) + len(set(raw)) + len(set(paper)) + len(set(diag)))
    print("missing files:", missing)
    nums = [int(re.search(r"p(\d\d)", r).group(1)) for r in slide]
    covered = sorted(set(nums))
    skipped = [i for i in range(1, NPAGES + 1) if i not in covered]
    print("slide pages covered:", covered[0], "-", covered[-1], "count", len(covered), "skipped:", skipped)
    print("slide images in ascending order:", nums == sorted(nums))
    print("duplicate slide refs:", sorted({r for r in slide if slide.count(r) > 1}))
    bad = [pat for pat in ("textbook_v3", "../textbook", "textbook_v2", "D:\\\\", "C:\\\\", "scratchpad", "figures_hi") if pat in text]
    print("old/absolute path references:", bad)
    big = [(r, os.path.getsize(os.path.join(BOOK, r)) // 1024) for r in set(refs) if os.path.exists(os.path.join(BOOK, r)) and os.path.getsize(os.path.join(BOOK, r)) > 800 * 1024]
    print("images over 800 KB:", big)
    print("chapter size: %d KB, %d lines" % (os.path.getsize(OUT) // 1024, text.count("\n")))
    heads = re.findall(r"^## .+$", text, flags=re.M)
    print("## sections:", len(heads))
    for h in heads:
        print("   ", h)
    print("### sections:", len(re.findall(r"^### ", text, flags=re.M)))
    print("lecture memo callouts:", text.count("> 🎓 강의 메모"))
    print("self-check blocks:", text.count("**스스로 점검"))
    print("confusion boxes:", text.count("자주 헷갈리는 점"))
    placeholders = re.findall(r"TODO|XXX|mm:xx|\bTBD\b", text)
    print("placeholders:", placeholders)
    all_figs = sorted(os.path.basename(p) for p in glob.glob(os.path.join(BOOK, "figures", "01_*.png")))
    unused = [f for f in all_figs if "figures/" + f not in set(refs)]
    print("01_* figure files not referenced:", unused)


if __name__ == "__main__":
    t = open(OUT, encoding="utf-8").read() if "--check" in sys.argv else build()
    verify(t)
