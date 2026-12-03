#!/usr/bin/env python
"""Render every page of a PDF to PNG with PyMuPDF.

Usage: python tools/render_slides.py <pdf> <out_dir> <prefix> [--dpi 130]
Output: <out_dir>/<prefix>_pNN.png (NN zero-padded to 2 digits).
Each PNG is kept under ~700 KB by lowering the dpi for that page if needed.
Existing files are never overwritten (skipped with a notice).
"""
import argparse
import os
import sys

import fitz  # PyMuPDF

MAX_BYTES = 700 * 1024


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf")
    ap.add_argument("out_dir")
    ap.add_argument("prefix")
    ap.add_argument("--dpi", type=int, default=130)
    a = ap.parse_args()

    os.makedirs(a.out_dir, exist_ok=True)
    doc = fitz.open(a.pdf)
    width = max(2, len(str(len(doc))))
    for i, page in enumerate(doc, 1):
        out = os.path.join(a.out_dir, f"{a.prefix}_p{i:0{width}d}.png")
        if os.path.exists(out):
            print(f"skip (exists) {out}")
            continue
        dpi = a.dpi
        while True:
            pix = page.get_pixmap(dpi=dpi, alpha=False)
            data = pix.tobytes("png")
            if len(data) <= MAX_BYTES or dpi <= 40:
                break
            dpi = int(dpi * 0.85)
        with open(out, "wb") as f:
            f.write(data)
        print(f"p{i:02d} dpi={dpi} {len(data)//1024} KB")
    print(f"done: {len(doc)} pages")


if __name__ == "__main__":
    sys.exit(main())
