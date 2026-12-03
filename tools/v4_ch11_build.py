#!/usr/bin/env python
"""Assemble textbook_v4/11_vla.md from parts/ch11_*.md and verify it.
Usage: python -I -X utf8 tools/v4_ch11_build.py
Checks: every figures/... reference exists, slide pages covered, counts of extra visuals, size, no v3/old paths."""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
PARTS = sorted(glob.glob(os.path.join(BOOK, "parts", "ch11_*.md")))
OUT = os.path.join(BOOK, "11_vla.md")


def main():
    chunks = []
    for p in PARTS:
        t = open(p, encoding="utf-8").read().rstrip() + "\n"
        if re.match(r"ch11_[0-9][0-9][w-z]_", os.path.basename(p)) and chunks:
            # extra part: splice in before the last "### 스스로 점검" of the preceding part (or append at its end)
            prev = chunks[-1]
            i = prev.rfind("### 스스로 점검")
            chunks[-1] = (prev[:i] + t.rstrip() + "\n\n" + prev[i:]) if i >= 0 else (prev.rstrip() + "\n\n" + t)
        else:
            chunks.append(t)
    text = "\n".join(chunks)
    text = text.replace("❄", "[frozen]").replace("🔥", "[tunable]")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("assembled", len(PARTS), "parts ->", OUT, f"{len(text.encode('utf-8'))/1024:.1f} KB")
    refs = re.findall(r"!\[[^\]]*\]\((figures/[^)]+)\)", text)
    missing = [r for r in refs if not os.path.exists(os.path.join(BOOK, r))]
    print("image refs:", len(refs), "unique:", len(set(refs)), "missing:", missing)
    slides = sorted({int(m) for m in re.findall(r"figures/11_p(\d\d)\.png", text)})
    print("slide images:", len(slides), "pages:", slides)
    print("slides not embedded (1..37):", [i for i in range(1, 38) if i not in slides])
    crops = [r for r in set(refs) if "_crop_" in r]
    papers = [r for r in set(refs) if "11_paper_" in r]
    diags = [r for r in set(refs) if "11_diag_" in r]
    print("crops:", len(crops), "paper figures:", len(papers), "diagrams:", len(diags), "extra total:", len(crops) + len(papers) + len(diags))
    big = [(r, os.path.getsize(os.path.join(BOOK, r)) // 1024) for r in set(refs) if os.path.exists(os.path.join(BOOK, r)) and os.path.getsize(os.path.join(BOOK, r)) > 800 * 1024]
    print("images > 800 KB:", big)
    bad = [w for w in ("textbook_v3", "../textbook", "textbook_v2", "D:\\project", "../figures") if w in text]
    print("old/absolute path references:", bad)
    print("## headings:", len(re.findall(r"^## ", text, re.M)), "### headings:", len(re.findall(r"^### ", text, re.M)))
    print("self-check blocks:", len(re.findall(r"스스로 점검", text)), "lecture memos:", text.count("🎓 강의 메모"))
    heads = re.findall(r"^## .*$", text, re.M)
    print("\n".join(heads))
    return 0


if __name__ == "__main__":
    sys.exit(main())
