#!/usr/bin/env python
"""Chapter 07 (Forcing, Week 8) slide crops, raw slide rasters and paper figures for textbook v4.

Usage: python -P tools/v4_ch07_figs.py [all|crops|raw|paper]
Outputs go to Multimodal/textbook_v4/figures/ with prefix 07_ :
  07_pNN_crop_*.png   200-dpi crops of the lecture slides (box given as FRACTIONS of the page)
  07_raw_*.png        slide-embedded raster images extracted losslessly with PyMuPDF
  07_paper_*.png      figures cut out of the cited papers (arXiv PDFs, downloaded to a cache dir)
Slide pages 07_pNN.png themselves come from tools/render_slides.py (not modified). Existing files are never overwritten.
Needs PyMuPDF, Pillow. Network only to download the paper PDFs.
"""
import io
import os
import sys
import tempfile
import urllib.request

import fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
SLIDES = os.path.join(ROOT, "Multimodal", "Week8", "멀티모달및비디오 forcing.pdf")
PDF_DIR = os.environ.get("CH07_PDF_DIR") or os.path.join(tempfile.gettempdir(), "v4_ch07_pdf")
MAXKB = 780


def save_image(im, name):
    p = os.path.join(FIG, name)
    if os.path.exists(p):
        print("skip (exists)", name)
        return
    im = im.convert("RGB")
    while True:
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        if len(buf.getvalue()) <= MAXKB * 1024 or im.width < 500:
            break
        im = im.resize((int(im.width * 0.85), int(im.height * 0.85)), Image.LANCZOS)
    with open(p, "wb") as f:
        f.write(buf.getvalue())
    print("wrote", name, len(buf.getvalue()) // 1024, "KB", im.size)


def save_pix(pix, name):
    save_image(Image.frombytes("RGB", (pix.width, pix.height), pix.samples), name)


# ---------------------------------------------------------------- slide crops (fractions of the page: x0,y0,x1,y1)
SLIDE_CROPS = {
    "07_p15_crop_a": (15, (0.00, 0.20, 0.50, 0.86)),
    "07_p18_crop_c": (18, (0.65, 0.16, 1.00, 0.82)),
    "07_p22_crop_a": (22, (0.00, 0.10, 1.00, 0.62)),
    "07_p29_crop_a": (29, (0.10, 0.60, 0.90, 0.92)),
    "07_p33_crop_a": (33, (0.55, 0.45, 1.00, 0.92)),
    "07_p36_crop_a": (36, (0.00, 0.08, 0.50, 1.00)),
    "07_p36_crop_b": (36, (0.50, 0.04, 1.00, 0.92)),
}


def make_crops():
    doc = fitz.open(SLIDES)
    for name, (pg, (a, b, c, d)) in SLIDE_CROPS.items():
        r = doc[pg - 1].rect
        clip = fitz.Rect(r.x0 + a * r.width, r.y0 + b * r.height, r.x0 + c * r.width, r.y0 + d * r.height)
        save_pix(doc[pg - 1].get_pixmap(dpi=200, clip=clip, alpha=False), name + ".png")


# ---------------------------------------------------------------- raw rasters embedded in the slides (page, xref)
RAW = {
    "07_raw_p04_arimage": (4, 30),
    "07_raw_p05_paint": (5, 39),
    "07_raw_p09_attn": (9, 68),
    "07_raw_p11_tf": (11, 83),
    "07_raw_p12_df": (12, 92),
    "07_raw_p14_concept": (14, 106),
    "07_raw_p16_exposure": (16, 120),
    "07_raw_p18_sf_fig1": (18, 140),
    "07_raw_p21_masks": (21, 160),
    "07_raw_p23_rolling": (23, 177),
    "07_raw_p28_table1": (28, 206),
    "07_raw_p30_qual_a": (30, 220),
    "07_raw_p31_qual_b": (31, 221),
    "07_raw_p32_ablation": (32, 236),
    "07_raw_p35_followups": (35, 263),
}


def make_raw():
    doc = fitz.open(SLIDES)
    for name, (pg, xref) in RAW.items():
        info = doc.extract_image(xref)
        save_image(Image.open(io.BytesIO(info["image"])), name + ".png")


# ---------------------------------------------------------------- paper figures
PDF_URLS = {
    "sf": ("2506.08009.pdf", "https://arxiv.org/pdf/2506.08009"),
    "df": ("2407.01392.pdf", "https://arxiv.org/pdf/2407.01392"),
    "cv": ("2412.07772.pdf", "https://arxiv.org/pdf/2412.07772"),
    "dmd": ("2311.18828.pdf", "https://arxiv.org/pdf/2311.18828"),
    "ms": ("2511.01266.pdf", "https://arxiv.org/pdf/2511.01266"),
}


def get_pdf(key):
    name, url = PDF_URLS[key]
    p = os.path.join(PDF_DIR, name)
    if not os.path.exists(p):
        os.makedirs(PDF_DIR, exist_ok=True)
        print("downloading", url)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req) as r, open(p, "wb") as f:
            f.write(r.read())
    return p


# name, pdf key, page (1-based), box in pt (x0,y0,x1,y1) or ("auto", caption prefix), dpi
PAPER_FIGS = [
    ("07_paper_sf_fig1.png", "sf", 2, (100, 120, 512, 243), 230),
    ("07_paper_sf_alg12.png", "sf", 5, (105, 84, 508, 390), 200),
    ("07_paper_sf_fig3.png", "sf", 7, (100, 70, 512, 188), 260),
    ("07_paper_sf_fig4.png", "sf", 7, (305, 505, 510, 619), 260),
    ("07_paper_sf_fig6.png", "sf", 10, (100, 62, 505, 207), 230),
    ("07_paper_sf_fig7.png", "sf", 18, (100, 70, 508, 290), 200),
    ("07_paper_sf_fig8.png", "sf", 18, (255, 385, 510, 628), 230),
    ("07_paper_df_fig2.png", "df", 3, ("auto", "Figure 2"), 220),
    ("07_paper_df_fig3.png", "df", 7, ("auto", "Figure 3"), 200),
    ("07_paper_cv_fig5.png", "cv", 7, ("auto", "Figure 5"), 220),
    ("07_paper_cv_fig6.png", "cv", 8, ("auto", "Figure 6"), 220),
    ("07_paper_dmd_fig2.png", "dmd", 3, (50, 60, 545, 243), 200),
    ("07_paper_ms_fig2.png", "ms", 4, ("auto", "Figure 2"), 200),
]


def auto_box(page, prefix):
    """region between the last wide text paragraph above the caption and the caption itself"""
    cap = None
    for b in page.get_text("blocks"):
        if b[4].strip().replace("\n", " ").startswith(prefix):
            cap = b
            break
    if cap is None:
        raise RuntimeError("caption not found: " + prefix)
    top = 40.0
    for b in page.get_text("blocks"):
        if b[3] < cap[1] and (b[2] - b[0]) > 300 and (b[3] - b[1]) > 20:
            top = max(top, b[3] + 2)
    return (page.rect.x0 + 40, top, page.rect.x1 - 40, cap[1] - 2)


def make_paper():
    docs = {}
    for name, key, pg, box, dpi in PAPER_FIGS:
        if key not in docs:
            docs[key] = fitz.open(get_pdf(key))
        page = docs[key][pg - 1]
        if box[0] == "auto":
            box = auto_box(page, box[1])
        pix = page.get_pixmap(dpi=dpi, clip=fitz.Rect(*box), alpha=False)
        save_pix(pix, name)


if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "crops"):
        make_crops()
    if what in ("all", "raw"):
        make_raw()
    if what in ("all", "paper"):
        make_paper()
