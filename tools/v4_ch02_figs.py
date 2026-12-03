#!/usr/bin/env python
"""Chapter 02 (Flow Matching, Week 3) crops for textbook v4.

Usage: python -P tools/v4_ch02_figs.py
 (1) slide zoom crops figures/02_pNN_crop_x.png: boxes are FRACTIONS (x0,y0,x1,y1) of the slide page,
     re-rendered from Multimodal/Week3/flowmatching.pdf at 200 dpi (PyMuPDF clip).
 (2) paper figure crops figures/02_paper_<name>.png from PDFs in a cache dir (arXiv PDFs, downloaded by hand into
     the scratchpad; pass PAPER_DIR env var), boxes are fractions of the page, rendered at 220 dpi.
Existing files are kept. Each PNG is shrunk if above ~780 KB.
"""
import io
import os

import fitz
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
PDF = os.path.join(ROOT, "Multimodal", "Week3", "flowmatching.pdf")
PAPER_DIR = os.environ.get("PAPER_DIR", "")
MAX = 780 * 1024

SLIDE = {
    11: {"a": (0.62, 0.04, 0.98, 0.97), "b": (0.0, 0.10, 0.55, 0.95)},
    12: {"a": (0.02, 0.33, 0.77, 0.70)},
    13: {"a": (0.2, 0.27, 0.8, 0.92)},
    14: {"a": (0.65, 0.45, 1.0, 0.90)},
    15: {"a": (0.0, 0.33, 0.30, 0.60), "b": (0.30, 0.78, 0.72, 0.90)},
    17: {"a": (0.55, 0.15, 1.0, 0.97)},
    19: {"a": (0.02, 0.28, 0.98, 0.66)},
    20: {"a": (0.02, 0.10, 0.98, 0.68), "b": (0.02, 0.78, 0.98, 0.98)},
    26: {"a": (0.0, 0.30, 0.67, 0.72)},
    28: {"a": (0.03, 0.34, 0.98, 0.74)},
    29: {"a": (0.03, 0.34, 0.97, 0.72)},
    34: {"a": (0.42, 0.10, 1.0, 0.65)},
    36: {"a": (0.03, 0.18, 0.98, 0.80)},
    40: {"a": (0.02, 0.38, 0.99, 0.96), "b": (0.66, 0.0, 1.0, 0.36)},
    41: {"a": (0.76, 0.30, 0.95, 0.62)},
    42: {"a": (0.0, 0.12, 1.0, 0.60), "b": (0.0, 0.84, 1.0, 0.99)},
    48: {"a": (0.0, 0.14, 0.55, 0.99), "b": (0.50, 0.14, 1.0, 0.99)},
    52: {"a": (0.0, 0.54, 1.0, 0.92)},
    53: {"a": (0.0, 0.74, 1.0, 0.99)},
    54: {"a": (0.0, 0.15, 0.52, 0.98), "b": (0.50, 0.15, 1.0, 0.98)},
    56: {"a": (0.46, 0.12, 0.98, 0.68)},
}

# name -> (pdf file, 1-based page, (x0,y0,x1,y1) fractions)
PAPER = {
    "lipman_fig2_paths": ("2210.02747.pdf", 6, (0.10, 0.08, 0.95, 0.205)),
    "lipman_fig4_checker": ("2210.02747.pdf", 7, (0.10, 0.08, 0.95, 0.24)),
    "lipman_fig6_samplepaths": ("2210.02747.pdf", 8, (0.10, 0.235, 0.95, 0.40)),
    "lipman_fig7_solvers": ("2210.02747.pdf", 9, (0.10, 0.08, 0.95, 0.22)),
    "conic_fig1_problem": ("2510.25229.pdf", 2, (0.10, 0.08, 0.95, 0.30)),
    "conic_fig2_recon": ("2510.25229.pdf", 3, (0.10, 0.08, 0.95, 0.30)),
    "conic_fig5_schedule": ("2510.25229.pdf", 6, (0.10, 0.08, 0.95, 0.30)),
}


def shrink(img):
    while True:
        buf = io.BytesIO()
        img.save(buf, "PNG", optimize=True)
        if buf.tell() <= MAX or img.width < 500:
            return buf.getvalue(), img
        img = img.resize((int(img.width * 0.85), int(img.height * 0.85)), Image.LANCZOS)


def clip_render(page, box, dpi):
    r = page.rect
    x0, y0, x1, y1 = box
    clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
    pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    return Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")


def main():
    doc = fitz.open(PDF)
    for pno, boxes in SLIDE.items():
        for suf, box in boxes.items():
            out = os.path.join(FIG, f"02_p{pno:02d}_crop_{suf}.png")
            if os.path.exists(out):
                print("skip", os.path.basename(out))
                continue
            data, img = shrink(clip_render(doc[pno - 1], box, 200))
            open(out, "wb").write(data)
            print("wrote", os.path.basename(out), f"{img.width}x{img.height}", len(data) // 1024, "KB")
    if PAPER_DIR:
        for name, (f, pno, box) in PAPER.items():
            out = os.path.join(FIG, f"02_paper_{name}.png")
            if os.path.exists(out):
                print("skip", os.path.basename(out))
                continue
            d = fitz.open(os.path.join(PAPER_DIR, f))
            data, img = shrink(clip_render(d[pno - 1], box, 220))
            open(out, "wb").write(data)
            print("wrote", os.path.basename(out), f"{img.width}x{img.height}", len(data) // 1024, "KB")


if __name__ == "__main__":
    main()
