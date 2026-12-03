#!/usr/bin/env python
"""Chapter 02 (Flow Matching, Week 3) raw-image extraction for textbook v4.

Usage: python -P tools/v4_ch02_raw.py
Extracts raster images embedded in the slide PDF losslessly (PyMuPDF), first slide on which an xref appears,
to Multimodal/textbook_v4/figures/02_rawNN_<k>.png (original pixels; downscaled only if > 780 KB). Existing files are kept.
"""
import io
import os
import sys

import fitz
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
PDF = os.path.join(ROOT, "Multimodal", "Week3", "flowmatching.pdf")
MAX = 780 * 1024


def main():
    doc = fitz.open(PDF)
    seen = set()
    for pno, page in enumerate(doc, 1):
        k = 0
        for im in page.get_images(full=True):
            xref = im[0]
            if xref in seen:
                continue
            seen.add(xref)
            if im[2] * im[3] < 40000:
                continue
            k += 1
            pix = fitz.Pixmap(doc, xref)
            if pix.alpha or pix.colorspace.n != 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            if img.convert("L").getextrema()[1] == 0:
                print(f"p{pno:02d} xref {xref}: all-black video placeholder, skipped")
                continue
            out = os.path.join(FIG, f"02_raw{pno:02d}_{k}.png")
            if os.path.exists(out):
                print("skip", out)
                continue
            while True:
                buf = io.BytesIO()
                img.save(buf, "PNG", optimize=True)
                if buf.tell() <= MAX or img.width < 500:
                    break
                img = img.resize((int(img.width * 0.85), int(img.height * 0.85)), Image.LANCZOS)
            with open(out, "wb") as f:
                f.write(buf.getvalue())
            extrema = img.convert("L").getextrema()
            print(f"p{pno:02d} xref {xref} -> {os.path.basename(out)} {img.width}x{img.height} {buf.tell()//1024} KB gray-range {extrema}")


if __name__ == "__main__":
    main()
