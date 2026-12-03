#!/usr/bin/env python
"""Assemble textbook v4 chapter 10 from Multimodal/textbook_v4/parts/ch10_*.md (sorted by file name).

Usage: python -P tools/v4_ch10_build.py [--out Multimodal/textbook_v4/10_vlm.md]
Never overwrites an existing output file (use --force only for the file this script itself created)."""
import argparse
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "Multimodal", "textbook_v4", "parts")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "Multimodal", "textbook_v4", "10_vlm.md"))
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if os.path.exists(a.out) and not a.force:
        print("output exists; pass --force to rebuild the file created by this script:", a.out)
        return 1
    files = sorted(glob.glob(os.path.join(PARTS, "ch10_*.md")))
    chunks = []
    for f in files:
        t = open(f, encoding="utf-8").read().strip("\n")
        chunks.append(t)
        print("part", os.path.basename(f), len(t.encode("utf-8")) // 1024, "KB")
    out = "\n\n---\n\n".join(chunks) + "\n"
    with open(a.out, "w", encoding="utf-8", newline="") as fh:
        fh.write(out)
    print("wrote", a.out, len(out.encode("utf-8")) // 1024, "KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
