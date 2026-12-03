#!/usr/bin/env python
"""Chapter 13 (Memory, Week 14) slide crops and raw-embedded-image extraction for textbook v4.

Usage:  python -P tools/v4_ch13_crops.py [raw|crops|all]
Inputs: Multimodal/Week14/멀티모달 12 Memory.pdf  (31 pages, 960x540 pt)
Outputs (Multimodal/textbook_v4/figures/, existing files are never overwritten):
  13_pNN_img_K.png         raster images embedded in the slide, extracted losslessly with PyMuPDF
                           (only the FIRST slide on which an xref appears; repeats are skipped)
  13_pNN_crop_a/b/..png    crops at >= 200 dpi of vector content of the slide (SLIDE_CROPS) or
                           sub-regions of an extracted raw image (RAW_CROPS)
Coordinates below are fractions of the slide page (x0, y0, x1, y1), read off the rendered slide images.
Set CH13_FORCE=1 to regenerate files that this script made.
"""
import os
import sys
import io

import fitz  # PyMuPDF
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
PDF = os.path.join(ROOT, "Multimodal", "Week14", "멀티모달 12 Memory.pdf")
FORCE = bool(os.environ.get("CH13_FORCE"))
MAX_KB = 780

# --- crops of the slide itself (vector content: Venn diagrams, text boxes, formulas) -------------
# name -> (page, (x0, y0, x1, y1) as fraction of page, dpi)
SLIDE_CROPS = {
    "13_p07_crop_a.png": (7, (0.26, 0.36, 0.70, 0.85), 220),   # Venn diagram
    "13_p08_crop_a.png": (8, (0.12, 0.36, 0.93, 0.86), 220),   # Venn with the two one-line descriptions
    "13_p15_crop_a.png": (15, (0.12, 0.36, 0.93, 0.92), 220),  # Venn with MosaicMem description
    "13_p09_crop_a.png": (9, (0.00, 0.12, 0.99, 0.23), 200),   # definition text only (diagram = raw image)
    "13_p09_crop_b.png": (9, (0.00, 0.69, 0.55, 0.99), 200),   # related papers list
    "13_p10_crop_a.png": (10, (0.00, 0.12, 0.97, 0.40), 200),  # pros and cons
    "13_p13_crop_a.png": (13, (0.00, 0.12, 0.93, 0.22), 200),  # definition line
    "13_p13_crop_b.png": (13, (0.00, 0.76, 0.40, 0.99), 200),  # related papers
    "13_p14_crop_a.png": (14, (0.00, 0.12, 0.97, 0.52), 200),  # pros and cons of implicit memory
    "13_p16_crop_a.png": (16, (0.00, 0.14, 0.82, 0.58), 200),  # configuration list + task definition
    "13_p21_crop_a.png": (21, (0.38, 0.32, 0.88, 0.45), 200),  # Q1/A1 text
    "13_p22_crop_a.png": (22, (0.34, 0.45, 0.95, 0.80), 200),  # Q2/A2 and the formula explanation
    "13_p22_crop_b.png": (22, (0.34, 0.80, 0.90, 0.97), 200),  # symbol legend
    "13_p25_crop_a.png": (25, (0.02, 0.15, 0.50, 0.30), 200),  # PRoPE heading
    "13_p25_crop_b.png": (25, (0.00, 0.80, 1.00, 0.99), 200),  # camera projection matrix text
    "13_p26_crop_a.png": (26, (0.00, 0.15, 0.72, 0.50), 200),  # the three choices
    "13_p31_crop_a.png": (31, (0.00, 0.12, 0.80, 0.28), 200),  # conclusion text
}

# --- crops of an extracted raw image: name -> (source file name in figures/, fraction box) ---------
RAW_CROPS = {
    "13_p17_crop_a.png": ("13_p17_img_1.png", (0.00, 0.00, 0.71, 0.34)),   # three memory types (point cloud / frames / patches)
    "13_p17_crop_b.png": ("13_p17_img_1.png", (0.00, 0.34, 0.71, 0.68)),   # aspect comparison table (colour bars)
    "13_p17_crop_c.png": ("13_p17_img_1.png", (0.71, 0.00, 1.00, 0.68)),   # right panels (A) camera, (B) dynamics
    "13_p27_crop_a.png": ("13_p27_img_1.png", (0.00, 0.03, 1.00, 0.37)),   # header + explicit-memory rows
    "13_p27_crop_b.png": ("13_p27_img_1.png", (0.00, 0.72, 1.00, 1.00)),   # MosaicMem (full) row + caption
    "13_p28_crop_a.png": ("13_p27_img_1.png", (0.00, 0.36, 1.00, 0.50)),   # implicit-memory rows
    "13_p29_crop_a.png": ("13_p27_img_1.png", (0.00, 0.50, 1.00, 0.79)),   # ablation block + full row
    "13_p30_crop_a.png": ("13_p27_img_1.png", (0.00, 0.60, 1.00, 0.79)),  # warped latent vs warped RoPE vs full
    "13_p12_crop_a.png": ("13_p12_img_1.png", (0.00, 0.20, 0.62, 0.80)),   # dynamic-entity evolution + static accumulation
    "13_p12_crop_b.png": ("13_p12_img_1.png", (0.58, 0.20, 1.00, 0.82)),   # projection, state adapter, video DiT, legend
    "13_p12_crop_c.png": ("13_p12_img_2.png", (0.00, 0.00, 0.32, 0.80)),   # evolution of monitor 2 (dog)
    "13_p12_crop_d.png": ("13_p12_img_2.png", (0.30, 0.05, 0.76, 0.90)),   # evolved world states + monitors + target trajectory
}


def save_png(img: Image.Image, name: str):
    p = os.path.join(FIG, name)
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        return
    scale = 1.0
    while True:
        im = img if scale == 1.0 else img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        if len(buf.getvalue()) <= MAX_KB * 1024 or scale < 0.3:
            break
        scale *= 0.85
    with open(p, "wb") as f:
        f.write(buf.getvalue())
    print("wrote", name, im.size, len(buf.getvalue()) // 1024, "KB")


def extract_raw(doc):
    seen = set()
    for pno in range(len(doc)):
        page = doc[pno]
        k = 0
        for info in page.get_image_info(xrefs=True):
            xref = info["xref"]
            if xref in seen:
                continue
            seen.add(xref)
            k += 1
            pix = fitz.Pixmap(doc, xref)
            if pix.colorspace is not None and pix.colorspace.n >= 4:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            if pix.alpha:
                pix = fitz.Pixmap(pix, 0)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            save_png(img, f"13_p{pno + 1:02d}_img_{k}.png")


def make_crops(doc):
    for name, (pg, box, dpi) in SLIDE_CROPS.items():
        page = doc[pg - 1]
        r = page.rect
        clip = fitz.Rect(r.x0 + box[0] * r.width, r.y0 + box[1] * r.height, r.x0 + box[2] * r.width, r.y0 + box[3] * r.height)
        pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        save_png(img, name)
    for name, (src, box) in RAW_CROPS.items():
        sp = os.path.join(FIG, src)
        if not os.path.exists(sp):
            print("missing source", src)
            continue
        im = Image.open(sp).convert("RGB")
        w, h = im.size
        c = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
        # upsample small crops so that labels stay legible when the page is zoomed
        if c.width < 900:
            f = 900 / c.width
            c = c.resize((900, int(c.height * f)), Image.LANCZOS)
        save_png(c, name)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    doc = fitz.open(PDF)
    if mode in ("raw", "all"):
        extract_raw(doc)
    if mode in ("crops", "all"):
        make_crops(doc)
