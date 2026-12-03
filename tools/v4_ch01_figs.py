#!/usr/bin/env python
"""Chapter 01 (Course intro + generative-model basics, Week 2) slide crops, raw slide rasters and paper figures for textbook v4.

Usage: python -P tools/v4_ch01_figs.py [all|crops|raw|paper]
Outputs go to Multimodal/textbook_v4/figures/ with prefix 01_ :
  01_pNN_crop_*.png   200-dpi crops of the lecture slides (box given as FRACTIONS of the page)
  01_raw_*.png        slide-embedded raster images extracted losslessly with PyMuPDF
  01_paper_*.png      figures cut out of the cited papers (arXiv PDFs, downloaded to a cache dir)
Slide pages 01_pNN.png themselves come from tools/render_slides.py (not modified). Existing files are never overwritten.
Needs PyMuPDF, Pillow. Network only to download the paper PDFs.
"""
import glob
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
SLIDES = glob.glob(os.path.join(ROOT, "Multimodal", "Week2", "*.pdf"))[0]
PDF_DIR = os.environ.get("CH01_PDF_DIR") or os.path.join(tempfile.gettempdir(), "v4_ch01_pdf")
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
    "01_p12_crop_a": (12, (0.54, 0.28, 1.00, 0.95)),   # code box + server + 1-D axis
    "01_p14_crop_a": (14, (0.50, 0.12, 1.00, 0.97)),   # salary scatter + line
    "01_p24_crop_a": (24, (0.00, 0.15, 0.62, 0.97)),   # data samples -> score matching -> scores
    "01_p24_crop_b": (24, (0.40, 0.15, 1.00, 0.97)),   # scores -> Langevin -> new samples
    "01_p32_crop_a": (32, (0.00, 0.08, 1.00, 0.72)),   # four panels (a)-(d)
    "01_p38_crop_a": (38, (0.05, 0.10, 0.98, 0.46)),   # prompt template
}


def make_crops():
    doc = fitz.open(SLIDES)
    for name, (pg, (a, b, c, d)) in SLIDE_CROPS.items():
        r = doc[pg - 1].rect
        clip = fitz.Rect(r.x0 + a * r.width, r.y0 + b * r.height, r.x0 + c * r.width, r.y0 + d * r.height)
        save_pix(doc[pg - 1].get_pixmap(dpi=200, clip=clip, alpha=False), name + ".png")


# ---------------------------------------------------------------- raw rasters embedded in the slides (page, xref)
RAW = {
    "01_raw_p19_bars": (19, 177),
    "01_raw_p22_2d": (22, 201),
    "01_raw_p24_nd": (24, 215),
    "01_raw_p25_noising": (25, 222),
    "01_raw_p32_panels": (32, 272),
    "01_raw_p35_p2p": (35, 293),
    "01_raw_p36_consistent": (36, 302),
    "01_raw_p42_vsp_cmp": (42, 352),
}


def make_raw():
    doc = fitz.open(SLIDES)
    for name, (pg, xref) in RAW.items():
        info = doc.extract_image(xref)
        save_image(Image.open(io.BytesIO(info["image"])), name + ".png")


# ---------------------------------------------------------------- paper figures
PDF_URLS = {
    "ddpm": ("2006.11239.pdf", "https://arxiv.org/pdf/2006.11239"),
    "sde": ("2011.13456.pdf", "https://arxiv.org/pdf/2011.13456"),
    "ldm": ("2112.10752.pdf", "https://arxiv.org/pdf/2112.10752"),
    "rf": ("2209.03003.pdf", "https://arxiv.org/pdf/2209.03003"),
    "p2p": ("2208.01626.pdf", "https://arxiv.org/pdf/2208.01626"),
    "cn": ("2302.05543.pdf", "https://arxiv.org/pdf/2302.05543"),
    "db": ("2208.12242.pdf", "https://arxiv.org/pdf/2208.12242"),
    "vsp": ("2402.12974.pdf", "https://arxiv.org/pdf/2402.12974"),
    "cfg": ("2207.12598.pdf", "https://arxiv.org/pdf/2207.12598"),
    "gan": ("1406.2661.pdf", "https://arxiv.org/pdf/1406.2661"),
    "vae": ("1312.6114.pdf", "https://arxiv.org/pdf/1312.6114"),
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


# name, pdf key, page (1-based), ("auto", caption prefix) or box in pt, dpi
PAPER_FIGS = [
    ("01_paper_ddpm_fig2.png", "ddpm", 2, (150, 68, 470, 119), 260),
    ("01_paper_ddpm_fig6.png", "ddpm", 7, ("auto", "Figure 6"), 200),
    ("01_paper_sde_fig1.png", "sde", 2, (28, 72, 373, 200), 260),
    ("01_paper_ldm_fig2.png", "ldm", 2, ("auto", "Figure 2"), 220),
    ("01_paper_ldm_fig3.png", "ldm", 4, ("auto", "Figure 3"), 220),
    ("01_paper_rf_fig3.png", "rf", 7, ("auto", "Figure 3"), 200),
    ("01_paper_p2p_fig3.png", "p2p", 4, ("auto", "Figure 3"), 200),
    ("01_paper_p2p_fig4.png", "p2p", 5, ("auto", "Figure 4"), 200),
    ("01_paper_cn_fig2.png", "cn", 3, (300, 36, 588, 184), 260),
    ("01_paper_cn_fig3.png", "cn", 4, ("auto", "Figure 3"), 230),
    ("01_paper_db_fig3.png", "db", 4, ("auto", "Figure 3"), 220),
    ("01_paper_vsp_fig3.png", "vsp", 3, (50, 66, 296, 282), 230),
    ("01_paper_cfg_fig2.png", "cfg", 2, ("auto", "Figure 2"), 230),
    ("01_paper_gan_fig1.png", "gan", 3, ("auto", "Figure 1"), 230),
    ("01_paper_vae_fig4.png", "vae", 10, ("auto", "Figure 4"), 200),
]


def auto_box(page, prefix):
    """region between the last wide text paragraph above the caption and the caption itself (column-aware)"""
    cap = None
    for b in page.get_text("blocks"):
        if b[4].strip().replace("\n", " ").startswith(prefix):
            cap = b
            break
    if cap is None:
        raise RuntimeError("caption not found: " + prefix)
    narrow = (cap[2] - cap[0]) < 300
    x0, x1 = (cap[0] - 4, cap[2] + 4) if narrow else (page.rect.x0 + 40, page.rect.x1 - 40)
    top = 40.0
    for b in page.get_text("blocks"):
        wide = (b[2] - b[0]) > (200 if narrow else 300)
        same_col = (not narrow) or (b[0] < x1 and b[2] > x0)
        if b[3] < cap[1] and wide and (b[3] - b[1]) > 20 and same_col and b[4].strip() and not b[4].startswith("Figure"):
            top = max(top, b[3] + 2)
    return (x0, top, x1, cap[1] - 2)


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
