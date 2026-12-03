#!/usr/bin/env python
"""Assemble textbook v4 chapter 08 (Physical AI) from parts/ch08_*.md and verify it.

Usage: python -P tools/v4_ch08_build.py            # build 08_physical_ai.md and print the verification report
       python -P tools/v4_ch08_build.py --check    # verify only (no write)
Never touches other chapters, v3, or any slide/figure file. Output: Multimodal/textbook_v4/08_physical_ai.md
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4")
OUT = os.path.join(BOOK, "08_physical_ai.md")
NPAGES = 37


def build():
    parts = sorted(glob.glob(os.path.join(BOOK, "parts", "ch08_*.md")))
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
    slide = [r for r in refs if re.fullmatch(r"figures/08_p\d\d\.png", r)]
    crops = [r for r in refs if "_crop_" in r]
    raws = [r for r in refs if "08_raw_" in r]
    paper = [r for r in refs if "08_paper_" in r]
    diag = [r for r in refs if "08_diag_" in r]
    print("image refs:", len(refs), "unique:", len(set(refs)))
    print("slide images:", len(slide), "unique:", len(set(slide)))
    print("crops:", len(set(crops)), "raw:", len(set(raws)), "paper figs:", len(set(paper)), "diagrams:", len(set(diag)))
    print("extra visuals (crops+raw+paper+diag):", len(set(crops)) + len(set(raws)) + len(set(paper)) + len(set(diag)))
    print("missing files:", missing)
    nums = [int(re.search(r"p(\d\d)", r).group(1)) for r in slide]
    covered = sorted(set(nums))
    skipped = [i for i in range(1, NPAGES + 1) if i not in covered]
    print("slide pages covered:", len(covered), "skipped:", skipped)
    print("slide images in ascending order:", nums == sorted(nums))
    print("duplicate slide refs:", sorted({r for r in slide if slide.count(r) > 1}))
    bad = [pat for pat in ("textbook_v3", "../textbook", "textbook_v2", "D:\\", "C:\\", "scratchpad", "figures_hi") if pat in text]
    print("old/absolute path references:", bad)
    big = [(r, os.path.getsize(os.path.join(BOOK, r)) // 1024) for r in set(refs) if os.path.exists(os.path.join(BOOK, r)) and os.path.getsize(os.path.join(BOOK, r)) > 800 * 1024]
    print("images over 800 KB:", big)
    print("chapter size: %d KB, %d lines, %d chars" % (os.path.getsize(OUT) // 1024, text.count("\n"), len(text)))
    heads = re.findall(r"^## .+$", text, flags=re.M)
    print("## sections:", len(heads))
    for h in heads:
        print("   ", h[:90])
    print("### sections:", len(re.findall(r"^### ", text, flags=re.M)))
    print("lecture memo callouts:", text.count("> 🎓 강의 메모"))
    print("self-check blocks:", text.count("**스스로 점검"))
    print("placeholders:", re.findall(r"TODO|XXX|mm:xx|\bTBD\b", text))
    all_figs = sorted(os.path.basename(p) for p in glob.glob(os.path.join(BOOK, "figures", "08_*.png")))
    unused = [f for f in all_figs if "figures/" + f not in set(refs)]
    print("08_* figure files not referenced:", unused)


if __name__ == "__main__":
    t = open(OUT, encoding="utf-8").read() if "--check" in sys.argv else build()
    verify(t)
