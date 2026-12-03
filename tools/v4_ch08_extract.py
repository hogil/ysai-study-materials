#!/usr/bin/env python
"""Chapter 08 (Physical AI, Week 9) raw-image extraction, slide crops and paper-figure crops for textbook v4.

Usage:  python -P tools/v4_ch08_extract.py [raw|crops|paper|all]
Inputs: Multimodal/Week9/멀티모달및비디오 physical ai.pdf (37 pages, 720x405 pt);
        UniPi (arXiv 2302.00111v3) and PhysWorld (arXiv 2511.07416v1) PDFs, downloaded into $CH08_PAPERS
        (default: <system temp>/ch08_papers) when missing.
Outputs (Multimodal/textbook_v4/figures/, existing files are never overwritten unless CH08_FORCE=1):
  08_raw_pNN_K.png      raster images embedded in the slides, extracted losslessly (first slide that holds the xref)
  08_pNN_crop_x.png     200 dpi crops of slide regions (coordinates in PDF points, read off the rendered slides)
  08_paper_*.png        figure/table crops from the two papers (coordinates in PDF points of the arXiv PDFs)
  08_paper_pw_fig4_*    the ten bar panels of PhysWorld Fig. 4 (raster images inside the PDF) are NOT re-plotted here
"""
import io
import os
import sys
import tempfile
import urllib.request

import fitz  # PyMuPDF
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
PDF = os.path.join(ROOT, "Multimodal", "Week9", "멀티모달및비디오 physical ai.pdf")
PAPERS = os.environ.get("CH08_PAPERS") or os.path.join(tempfile.gettempdir(), "ch08_papers")
FORCE = bool(os.environ.get("CH08_FORCE"))
MAX_KB = 780

# slide crops: name -> (page, (x0, y0, x1, y1) in pt on the 720x405 page, dpi)
SLIDE_CROPS = {
    "08_p06_crop_a.png": (6, (396, 166, 581, 399), 240),    # UniPi box (tiling, video diffusion, temporal SR)
    "08_p06_crop_b.png": (6, (588, 186, 714, 399), 240),    # inverse dynamics + robot actions
    "08_p06_crop_c.png": (6, (8, 184, 388, 390), 220),      # three text-conditioned plans
    "08_p09_crop_a.png": (9, (240, 70, 714, 272), 240),     # tiling region with the yellow labels
    "08_p10_crop_a.png": (10, (113, 205, 522, 396), 240),   # coarse sparse frames -> temporal super resolution
    "08_p11_crop_a.png": (11, (496, 100, 714, 396), 240),   # inverse dynamics panel, 'small model, per-task'
    "08_p12_crop_a.png": (12, (330, 58, 714, 396), 240),    # H frames arrows (the loop back to the first frame)
    "08_p13_crop_a.png": (13, (5, 128, 703, 334), 220),     # Table 1
    "08_p15_crop_a.png": (15, (78, 60, 641, 170), 220),     # unseen goals: row 1 (orange left of red)
    "08_p15_crop_b.png": (15, (78, 262, 641, 360), 220),    # unseen goals: row 3 (yellow in brown box)
    "08_p16_crop_a.png": (16, (262, 52, 600, 345), 220),    # UniPi bars only
    "08_p21_crop_a.png": (21, (0, 95, 720, 310), 200),      # VLM / VLA / image-to-video table
    "08_p26_crop_a.png": (26, (55, 148, 628, 342), 220),    # agent-environment loop
    "08_p27_crop_a.png": (27, (150, 158, 510, 272), 240),   # 4D point cloud -> mesh -> physical scene
    "08_p27_crop_b.png": (27, (170, 284, 510, 383), 240),   # object-centric learning in simulation
    "08_p27_crop_c.png": (27, (525, 55, 690, 384), 240),    # zero-shot deployment on the real robot
    "08_p31_crop_a.png": (31, (150, 100, 706, 280), 240),   # point cloud, meshes, physical scene (VLM mass)
    "08_p32_crop_a.png": (32, (200, 272, 456, 399), 240),   # collision optimisation before/after
    "08_p33_crop_a.png": (33, (30, 138, 484, 202), 260),    # Eq. (8) with 'generated' / 'simulation' labels
    "08_p33_crop_b.png": (33, (95, 252, 484, 302), 260),    # Eq. (9)
    "08_p34_crop_a.png": (34, (0, 150, 720, 385), 200),     # usable-video bars
}

# paper crops: name -> (pdf key, page (1-based), (x0, y0, x1, y1) in pt, dpi)
PAPER_CROPS = {
    "08_paper_unipi_fig1.png": ("unipi", 2, (95, 55, 520, 192), 200),
    "08_paper_unipi_fig2.png": ("unipi", 4, (282, 262, 420, 420), 280),
    "08_paper_unipi_fig3.png": ("unipi", 6, (115, 184, 500, 338), 230),
    "08_paper_unipi_fig4.png": ("unipi", 6, (304, 444, 506, 542), 260),
    "08_paper_unipi_fig5.png": ("unipi", 7, (115, 64, 505, 207), 230),
    "08_paper_unipi_table2.png": ("unipi", 7, (170, 224, 436, 308), 280),
    "08_paper_unipi_fig7.png": ("unipi", 7, (300, 414, 506, 494), 260),
    "08_paper_unipi_fig6.png": ("unipi", 8, (115, 72, 505, 258), 230),
    "08_paper_unipi_table3.png": ("unipi", 8, (175, 276, 440, 362), 280),
    "08_paper_unipi_fig8.png": ("unipi", 9, (115, 70, 322, 194), 260),
    "08_paper_unipi_fig9.png": ("unipi", 9, (322, 70, 506, 194), 260),
    "08_paper_unipi_table4.png": ("unipi", 9, (150, 236, 460, 288), 280),
    "08_paper_pw_fig1.png": ("physworld", 1, (50, 150, 562, 356), 200),
    "08_paper_pw_fig2.png": ("physworld", 3, (60, 48, 554, 300), 240),
    "08_paper_pw_fig3.png": ("physworld", 4, (62, 40, 550, 176), 240),
    "08_paper_pw_fig5.png": ("physworld", 6, (52, 48, 564, 378), 220),
    "08_paper_pw_fig6.png": ("physworld", 7, (54, 52, 304, 152), 300),
    "08_paper_pw_fig7.png": ("physworld", 7, (312, 52, 554, 214), 280),
    "08_paper_pw_tbl1.png": ("physworld", 6, (54, 408, 308, 492), 260),
}
PAPER_URL = {"unipi": "https://arxiv.org/pdf/2302.00111v3", "physworld": "https://arxiv.org/pdf/2511.07416v1"}


def save_png(img, name):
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
    print("wrote", name, len(buf.getvalue()) // 1024, "KB", im.size, "(scaled %.2f)" % scale if scale != 1 else "")


def raw():
    doc = fitz.open(PDF)
    seen = {}
    for pno, page in enumerate(doc, 1):
        for info in page.get_image_info(xrefs=True):
            x = info["xref"]
            if x in seen:
                continue
            seen[x] = pno
            k = sum(1 for v in seen.values() if v == pno)
            pix = fitz.Pixmap(doc, x)
            if pix.n - pix.alpha > 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            save_png(img, f"08_raw_p{pno:02d}_{k}.png")


def crops():
    doc = fitz.open(PDF)
    for name, (pno, box, dpi) in SLIDE_CROPS.items():
        pix = doc[pno - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(*box), alpha=False)
        save_png(Image.open(io.BytesIO(pix.tobytes("png"))), name)


def paper():
    os.makedirs(PAPERS, exist_ok=True)
    docs = {}
    for k, url in PAPER_URL.items():
        p = os.path.join(PAPERS, k + ".pdf")
        if not os.path.exists(p):
            print("downloading", url)
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=120) as r, open(p, "wb") as f:
                f.write(r.read())
        docs[k] = fitz.open(p)
    for name, (k, pno, box, dpi) in PAPER_CROPS.items():
        pix = docs[k][pno - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(*box), alpha=False)
        save_png(Image.open(io.BytesIO(pix.tobytes("png"))), name)
    # PhysWorld Fig. 4: ten raster bar panels -> one 2x5 montage (full resolution panels downscaled to 600 px wide)
    name = "08_paper_pw_fig4.png"
    if FORCE or not os.path.exists(os.path.join(FIG, name)):
        d = docs["physworld"]
        order = [396, 395, 394, 397, 398, 393, 399, 400, 391, 392]
        tiles = []
        for x in order:
            pix = fitz.Pixmap(d, x)
            if pix.n - pix.alpha > 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            tiles.append(im.resize((600, int(600 * im.height / im.width)), Image.LANCZOS))
        tw, th = tiles[0].size
        sheet = Image.new("RGB", (tw * 5, th * 2), "white")
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % 5) * tw, (i // 5) * th))
        save_png(sheet, name)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    os.makedirs(FIG, exist_ok=True)
    if what in ("raw", "all"):
        raw()
    if what in ("crops", "all"):
        crops()
    if what in ("paper", "all"):
        paper()


