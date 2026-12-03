#!/usr/bin/env python
"""Verify textbook v4 chapter 09: figure references, counts, size, forbidden references.

Usage: python -I tools/v4_ch09_verify.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V4 = os.path.join(ROOT, "Multimodal", "textbook_v4")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    t = open(os.path.join(V4, "09_audio_video.md"), encoding="utf-8").read()
    refs = re.findall(r"\]\((figures/[^)]+)\)", t)
    missing = [r for r in refs if not os.path.exists(os.path.join(V4, r))]
    big = [r for r in set(refs) if os.path.exists(os.path.join(V4, r)) and os.path.getsize(os.path.join(V4, r)) > 800 * 1024]
    slides = sorted(set(int(x) for x in re.findall(r"figures/09_p(\d\d)\.png", t)))
    print("figure refs", len(refs), "unique", len(set(refs)))
    print("missing:", missing)
    print("over 800 KB:", big)
    print("slide images:", len(slides), "not embedded:", [i for i in range(1, 44) if i not in slides])
    u = set(refs)
    print("crops:", sum("_crop_" in r for r in u), "paper:", sum("_paper_" in r for r in u), "diagrams:", sum("_diag_" in r for r in u))
    print("extra visuals total:", sum(("_crop_" in r or "_paper_" in r or "_diag_" in r) for r in u))
    for pat in ("textbook_v3", "../textbook", "D:\\", "<<V3", "v3/"):
        print("forbidden", repr(pat), t.count(pat))
    print("size KB:", len(t.encode("utf-8")) // 1024)
    for h in ("## 이 장의 목표와 읽는 법", "## 기초 다지기", "## 한 장 요약", "## 용어집", "## 더 읽을 거리"):
        print("heading", h, h in t)
    ok = not missing and not big and len(slides) == 41
    print("OK" if ok else "PROBLEMS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
