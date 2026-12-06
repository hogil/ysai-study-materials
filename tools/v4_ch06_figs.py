#!/usr/bin/env python
"""Chapter 06 (World Models for RL, Week 7 part 2) slide crops and paper figures for textbook v4.

Usage: python -P tools/v4_ch06_figs.py [crops|paper|all]
Inputs : Multimodal/Week7/멀티모달및비디오 world models for RL.pdf (25 pages, 907x510 pt)
         the paper PDF (Ha & Schmidhuber 2018, arXiv 1803.10122v4): path from env CH06_PAPER or the
         session scratchpad copy; downloaded from arxiv.org if missing.
Outputs: Multimodal/textbook_v4/figures/06_pNN_crop_a.png ... (slide crops, >= 200 dpi)
         Multimodal/textbook_v4/figures/06_paper_ha_<name>.png (paper figures, cropped from the PDF page at 220 dpi)
Existing files are never overwritten unless CH06_FORCE=1 (only files made by this script).
Coordinates are fractions of the slide page (x0,y0,x1,y1) or PDF points on the paper page.
"""
import io
import os
import sys
import urllib.request

import fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
PDF = os.path.join(ROOT, "Multimodal", "Week7", "멀티모달및비디오 world models for RL.pdf")
PAPER = os.environ.get("CH06_PAPER") or os.path.join(os.environ.get("TEMP", "."), "ha2018_1803.10122v4.pdf")
FORCE = bool(os.environ.get("CH06_FORCE"))
MAX_KB = 780

SLIDE_CROPS = {
    "06_p09_crop_a.png": (9, (0.06, 0.17, 0.28, 0.95), 220),   # legend text column of the agent figure
    "06_p09_crop_b.png": (9, (0.27, 0.17, 0.70, 0.35), 220),   # the three observations with the 1s/3s/2s labels
    "06_p09_crop_c.png": (9, (0.27, 0.47, 0.70, 0.97), 220),   # M row and C row with z, h, a arrows
    "06_p10_crop_a.png": (10, (0.05, 0.27, 0.30, 0.75), 220),  # original observed frame
    "06_p10_crop_b.png": (10, (0.69, 0.27, 0.95, 0.75), 220),  # reconstructed frame
    "06_p12_crop_a.png": (12, (0.28, 0.20, 0.52, 0.97), 220),  # one time step of the MDN-RNN
    "06_p15_crop_a.png": (15, (0.58, 0.72, 0.93, 0.95), 220),  # controller equation
    "06_p16_crop_a.png": (16, (0.04, 0.19, 0.54, 0.80), 220),  # block diagram
    "06_p16_crop_b.png": (16, (0.05, 0.77, 0.36, 0.96), 220),  # parameter table
    "06_p16_crop_c.png": (16, (0.54, 0.18, 0.83, 0.93), 220),  # rollout code
    "06_p18_crop_a.png": (18, (0.05, 0.17, 0.93, 0.55), 200),  # baselines rows (DQN, A3C, leaderboard)
    "06_p18_crop_b.png": (18, (0.05, 0.54, 0.93, 0.82), 200),  # V only / V+hidden / full rows
    "06_p20_crop_a.png": (20, (0.62, 0.45, 0.96, 0.70), 220),  # past/future internal state arrow
    "06_p22_crop_a.png": (22, (0.04, 0.19, 0.52, 0.85), 220),  # pipeline with 'wrong' observation
    "06_p24_crop_a.png": (24, (0.28, 0.76, 0.72, 0.97), 220),  # demo icons, tau slider and caption
    "06_p25_crop_a.png": (25, (0.64, 0.28, 0.84, 0.60), 220),  # dream-frame thumbnail
    "06_p25_crop_b.png": (25, (0.69, 0.70, 0.91, 0.96), 220),  # z-slider thumbnail
}

# raw-image crops: name -> (source file in figures/, fraction box)
RAW_CROPS = {
    "06_p11_crop_a.png": ("06_raw11_1.png", (0.33, 0.03, 0.62, 0.84)),   # the 16 z sliders with the two images beside them
}

# paper figures: name -> (page 1-based, (x0,y0,x1,y1) in PDF points)
PAPER_CROPS = {
    "06_paper_ha_fig3.png": (2, (55, 170, 290, 295)),
    "06_paper_ha_fig5_vae.png": (3, (55, 70, 290, 148)),
    "06_paper_ha_fig5_vae_full.png": (3, (55, 62, 290, 157)),  # round D: same figure with the top labels and the caption kept
    "06_paper_ha_fig7_sketchrnn.png": (3, (307, 70, 543, 184)),
    "06_paper_ha_fig10_vaerecon.png": (5, (55, 228, 289, 348)),
    "06_paper_ha_fig11_vonly.png": (5, (307, 246, 541, 415)),
    "06_paper_ha_fig12_full.png": (6, (55, 67, 289, 236)),
    "06_paper_ha_fig13_cardream.png": (6, (307, 207, 541, 441)),
    "06_paper_ha_fig14_takecover.png": (7, (55, 67, 289, 242)),
    "06_paper_ha_fig15_dream_doom.png": (7, (307, 457, 541, 691)),
    "06_paper_ha_fig16_transfer.png": (8, (55, 492, 289, 608)),
    "06_paper_ha_fig17_vaedoom.png": (8, (307, 67, 541, 187)),
    "06_paper_ha_fig18_adversarial.png": (9, (55, 221, 289, 455)),
    "06_paper_ha_table2_tau.png": (10, (55, 183, 330, 285)),
    "06_paper_ha_fig19_memory.png": (10, (307, 490, 543, 560)),
    "06_paper_ha_fig20_1990.png": (11, (55, 397, 289, 575)),
    "06_paper_ha_fig22_convvae.png": (13, (355, 139, 485, 355)),
    "06_paper_ha_fig23_mdnrnn.png": (14, (55, 245, 292, 385)),
    "06_paper_ha_fig24_cmaes.png": (14, (307, 398, 545, 543)),
    "06_paper_ha_fig25_hist.png": (15, (55, 62, 290, 219)),
    "06_paper_ha_fig26_zonly.png": (15, (55, 350, 290, 512)),
    "06_paper_ha_fig27_zhidden.png": (15, (55, 535, 290, 694)),
    "06_paper_ha_fig28_doomrnn.png": (15, (307, 212, 545, 358)),
    "06_paper_ha_fig29_doomhist.png": (15, (307, 525, 545, 675)),
}


def save_png(img, name):
    out = os.path.join(FIG, name)
    if os.path.exists(out) and not FORCE:
        print("skip (exists)", name)
        return
    img = img.convert("RGB")
    while True:
        buf = io.BytesIO()
        img.save(buf, "PNG", optimize=True)
        if buf.tell() <= MAX_KB * 1024 or img.width < 400:
            break
        img = img.resize((int(img.width * 0.88), int(img.height * 0.88)), Image.LANCZOS)
    with open(out, "wb") as f:
        f.write(buf.getvalue())
    print(f"{name}: {img.width}x{img.height}, {buf.tell() // 1024} KB")


def crops():
    doc = fitz.open(PDF)
    for name, (pno, (x0, y0, x1, y1), dpi) in SLIDE_CROPS.items():
        page = doc[pno - 1]
        r = page.rect
        clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
        pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
        save_png(Image.open(io.BytesIO(pix.tobytes("png"))), name)
    for name, (src, (x0, y0, x1, y1)) in RAW_CROPS.items():
        im = Image.open(os.path.join(FIG, src))
        w, h = im.size
        save_png(im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), name)


def paper():
    if not os.path.exists(PAPER):
        print("downloading paper to", PAPER)
        urllib.request.urlretrieve("https://arxiv.org/pdf/1803.10122v4", PAPER)
    doc = fitz.open(PAPER)
    for name, (pno, (x0, y0, x1, y1)) in PAPER_CROPS.items():
        pix = doc[pno - 1].get_pixmap(dpi=360, clip=fitz.Rect(x0, y0, x1, y1), alpha=False)
        save_png(Image.open(io.BytesIO(pix.tobytes("png"))), name)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("crops", "all"):
        crops()
    if mode in ("paper", "all"):
        paper()
