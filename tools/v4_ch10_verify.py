#!/usr/bin/env python
"""Verify textbook v4 chapter 10: python -I tools/v4_ch10_verify.py
Checks: figure refs exist, slide coverage p1-p38, counts per kind, size, old-path references, duplicate embeds,
PNG size limit, heading skeleton."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
MD = os.path.join(BOOK, "10_vlm.md")


def main():
    txt = open(MD, encoding="utf-8").read()
    print(f"10_vlm.md: {len(txt.encode('utf-8'))/1024:.1f} KB, {txt.count(chr(10))} lines")
    refs = re.findall(r"!\[[^\]]*\]\((figures/[^)\s]+)\)", txt)
    print("image embeds:", len(refs), "unique:", len(set(refs)))
    missing = [r for r in set(refs) if not os.path.exists(os.path.join(BOOK, r))]
    print("missing files:", missing)
    allrefs = set(re.findall(r"figures/[\w\-.]+\.png", txt))
    print("missing (any mention):", [r for r in allrefs if not os.path.exists(os.path.join(BOOK, r))])
    slide = sorted(set(r for r in refs if re.fullmatch(r"figures/10_p\d\d\.png", r)))
    crops = sorted(set(r for r in refs if "_crop_" in r))
    paper = sorted(set(r for r in refs if "10_paper_" in r))
    diag = sorted(set(r for r in refs if "10_diag_" in r))
    print(f"slides {len(slide)} | crops {len(crops)} | paper {len(paper)} | diagrams {len(diag)} | extra total {len(crops)+len(paper)+len(diag)}")
    pages = {int(re.search(r"p(\d\d)", r).group(1)) for r in slide}
    print("slide pages not embedded:", sorted(set(range(1, 39)) - pages))
    dup = sorted({r for r in refs if refs.count(r) > 1})
    print("duplicate embeds:", dup)
    order = [int(re.search(r"p(\d\d)", r).group(1)) for r in refs if re.fullmatch(r"figures/10_p\d\d\.png", r)]
    print("slide embed order monotone:", order == sorted(order), order if order != sorted(order) else "")
    bad = [m for m in re.findall(r"(textbook_v3|textbook_v2|\.\./textbook|\.\./figures)", txt)]
    print("old-path refs:", bad[:10], len(bad))
    big = []
    figdir = os.path.join(BOOK, "figures")
    for f in os.listdir(figdir):
        if f.startswith("10_") and os.path.getsize(os.path.join(figdir, f)) > 800 * 1024:
            big.append(f)
    print("PNG > 800KB:", big)
    unused = sorted(f for f in os.listdir(figdir) if f.startswith("10_") and f.endswith(".png") and f"figures/{f}" not in allrefs)
    print("figures on disk not referenced:", unused)
    heads = re.findall(r"^(#{1,3}) (.+)$", txt, re.M)
    print("## headings:")
    for h, t in heads:
        if h in ("#", "##"):
            print("  ", h, t)
    print("### count:", sum(1 for h, _ in heads if h == "###"))
    print("스스로 점검 count:", len(re.findall(r"스스로 점검", txt)))
    print("lecture memo callouts:", txt.count("강의 메모"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
