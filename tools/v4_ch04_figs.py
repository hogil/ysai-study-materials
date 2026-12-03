#!/usr/bin/env python
"""Chapter 04 (GenCeption: video models as zero-shot learners / general-purpose vision learners) figure builder, textbook v4.

Usage: python -P tools/v4_ch04_figs.py [crops|raw|paper|all]
Outputs go to Multimodal/textbook_v4/figures/ with prefix 04_ :
  04_pNN_crop_*.png   200-dpi crops of Week4/GenCeption.pdf (zoom on small labels)
  04_raw_pNN_k.png    raster images embedded in the slide PDF, extracted losslessly (PyMuPDF)
  04_paper_*.png      figures cut from the cited papers (arXiv PDFs; downloaded to the scratchpad if missing)
Slide pages 04_pNN.png come from tools/render_slides.py. Existing files are never overwritten.
"""
import os
import sys
import urllib.request

import fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
SLIDES = os.path.join(ROOT, "Multimodal", "Week4", "GenCeption.pdf")
PDF_DIR = os.environ.get("CH04_PDF_DIR", os.path.join(os.environ.get("TEMP", "."), "ch04_pdfs"))
FORCE = bool(os.environ.get("CH04_FORCE"))
MAXKB = 780


def save_pix(pix, name):
    p = os.path.join(FIG, name)
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        return
    data = pix.tobytes("png")
    if len(data) > MAXKB * 1024:
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        s = 0.8
        while True:
            im2 = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            im2.save(p, optimize=True)
            if os.path.getsize(p) <= MAXKB * 1024 or s < 0.3:
                break
            s *= 0.85
    else:
        with open(p, "wb") as f:
            f.write(data)
    print("wrote", name, os.path.getsize(p) // 1024, "KB")


# ---------------------------------------------------------------------------
# 1. slide crops: (page, (x0,y0,x1,y1) in pt of the 720x405 slide page), rendered at 200 dpi
# ---------------------------------------------------------------------------
SLIDE_CROPS = {
    "04_p07_crop_a": (7, (8, 52, 720, 292)),
    "04_p07_crop_b": (7, (352, 135, 720, 230)),
    "04_p08_crop_a": (8, (15, 45, 428, 255)),
    "04_p09_crop_a": (9, (8, 125, 430, 268)),
    "04_p09_crop_b": (9, (8, 264, 430, 405)),
    "04_p10_crop_a": (10, (86, 112, 636, 218)),
    "04_p10_crop_b": (10, (86, 220, 636, 395)),
    "04_p11_crop_a": (11, (118, 110, 602, 262)),
    "04_p11_crop_b": (11, (118, 268, 602, 405)),
    "04_p12_crop_a": (12, (4, 160, 298, 312)),
    "04_p12_crop_b": (12, (312, 115, 720, 392)),
    "04_p13_crop_a": (13, (88, 48, 632, 236)),
    "04_p15_crop_a": (15, (70, 148, 440, 384)),
    "04_p15_crop_b": (15, (458, 148, 656, 384)),
    "04_p16_crop_a": (16, (12, 105, 310, 343)),
    "04_p16_crop_b": (16, (293, 105, 708, 343)),
    "04_p17_crop_a": (17, (12, 214, 706, 398)),
    "04_p19_crop_a": (19, (34, 52, 334, 356)),
    "04_p19_crop_b": (19, (340, 72, 706, 348)),
    "04_p20_crop_a": (20, (4, 106, 356, 368)),
    "04_p20_crop_b": (20, (356, 106, 716, 368)),
    "04_p21_crop_a": (21, (2, 175, 720, 309)),
    "04_p22_crop_a": (22, (156, 145, 568, 352)),
    "04_p23_crop_a": (23, (20, 211, 694, 284)),
    "04_p24_crop_a": (24, (0, 185, 356, 346)),
    "04_p24_crop_b": (24, (360, 128, 720, 405)),
}


def make_crops():
    doc = fitz.open(SLIDES)
    for name, (pg, box) in SLIDE_CROPS.items():
        pix = doc[pg - 1].get_pixmap(dpi=200, clip=fitz.Rect(*box), alpha=False)
        save_pix(pix, name + ".png")


# ---------------------------------------------------------------------------
# 2. raw raster images embedded in the slide PDF (lossless)
# ---------------------------------------------------------------------------
RAW_PAGES = [3, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 19, 20, 21, 22, 23, 24]


def make_raw():
    doc = fitz.open(SLIDES)
    for pg in RAW_PAGES:
        seen = set()
        k = 0
        for img in doc[pg - 1].get_images(full=True):
            xref = img[0]
            if xref in seen:
                continue
            seen.add(xref)
            pix = fitz.Pixmap(doc, xref)
            if img[1]:  # soft mask: compose onto white
                mask = fitz.Pixmap(doc, img[1])
                try:
                    pix = fitz.Pixmap(pix, mask)
                except Exception:
                    pass
            if pix.alpha:
                pix = fitz.Pixmap(fitz.csRGB, pix)  # drop alpha (white background not guaranteed, fine for slides)
            if pix.colorspace is None or pix.colorspace.n != 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            if pix.width < 120 or pix.height < 80:
                continue
            k += 1
            save_pix(pix, f"04_raw_p{pg:02d}_{k}.png")


# ---------------------------------------------------------------------------
# 3. figures cut from papers
# ---------------------------------------------------------------------------
PDF_URLS = {
    "veo": ("2509.20328.pdf", "https://arxiv.org/pdf/2509.20328v2"),
    "gen": ("2607.09024.pdf", "https://arxiv.org/pdf/2607.09024v1"),
    "vb": ("2604.20329.pdf", "https://arxiv.org/pdf/2604.20329v3"),
}


def get_pdf(key):
    fn, url = PDF_URLS[key]
    os.makedirs(PDF_DIR, exist_ok=True)
    p = os.path.join(PDF_DIR, fn)
    if not os.path.exists(p):
        print("downloading", url)
        urllib.request.urlretrieve(url, p)
    return p


# name, key, page (1-based), box in pt (x0,y0,x1,y1), dpi.  Boxes were fixed after looking at each page.
PAPER_FIGS = [
    # filled in by CH04_PAPER_BOXES below (kept in one table so the script is reproducible)
]
exec(open(os.path.join(HERE, "v4_ch04_paperboxes.py"), encoding="utf-8").read()) if os.path.exists(
    os.path.join(HERE, "v4_ch04_paperboxes.py")) else None


def make_paper():
    docs = {}
    for name, key, pg, box, dpi in PAPER_FIGS:
        if key not in docs:
            docs[key] = fitz.open(get_pdf(key))
        pix = docs[key][pg - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(*box), alpha=False)
        save_pix(pix, name)


if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("crops", "all"):
        make_crops()
    if what in ("raw", "all"):
        make_raw()
    if what in ("paper", "all"):
        make_paper()
