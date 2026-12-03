#!/usr/bin/env python
"""Chapter 05 (World models, Week 7 part 1) crops + paper figures for textbook v4.

Usage: python -P tools/v4_ch05_figs.py [crops|paper|all] [--pdf-dir DIR]
Outputs go to Multimodal/textbook_v4/figures/ with prefix 05_ :
  05_pNN_crop_*.png    200-dpi crops of the lecture slides (fractions of the page, see CROPS)
  05_paper_*.png       figures cut out of the cited papers' PDFs (clip rectangles in PDF points, see PAPERS)
Slide pages 05_pNN.png come from tools/render_slides.py (not modified). Existing files are never overwritten
unless CH05_FORCE=1 (then only files made by this script are regenerated).
PDFs of the papers are downloaded from arxiv.org/pdf/<id> into --pdf-dir (default: a temp dir) when missing.
"""
import os
import sys
import tempfile
import urllib.request

import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
SLIDES = os.path.join(ROOT, "Multimodal", "Week7", "멀티모달및비디오 world models.pdf")
FORCE = bool(os.environ.get("CH05_FORCE"))
MAX_BYTES = 760 * 1024

# slide crops: (name, page, (x0, y0, x1, y1) as fractions of the page width/height)
CROPS = [
    ("05_p04_crop_a", 4, (0.32, 0.21, 0.69, 0.86)),   # velocity picture + loss
    ("05_p04_crop_b", 4, (0.06, 0.36, 0.31, 0.58)),   # code snippet
    ("05_p06_crop_a", 6, (0.06, 0.19, 0.94, 0.65)),   # image vs video denoiser
    ("05_p07_crop_a", 7, (0.42, 0.26, 0.94, 0.77)),   # inflated T2I diagram
    ("05_p08_crop_a", 8, (0.26, 0.24, 0.78, 0.71)),   # what x when table
    ("05_p08_crop_b", 8, (0.06, 0.68, 0.53, 0.87)),   # prompt rewriter
    ("05_p11_crop_a", 11, (0.10, 0.25, 0.86, 0.45)),  # open loop row
    ("05_p11_crop_b", 11, (0.10, 0.48, 0.88, 0.81)),  # closed loop row
    ("05_p12_crop_a", 12, (0.05, 0.27, 0.90, 0.76)),  # table with cell labels
    ("05_p16_crop_a", 16, (0.15, 0.19, 0.44, 0.82)),  # unmasked attention
    ("05_p16_crop_b", 16, (0.46, 0.19, 0.87, 0.70)),  # masked attention
    ("05_p17_crop_a", 17, (0.49, 0.30, 0.88, 0.87)),  # causal DiT
    ("05_p23_crop_a", 23, (0.33, 0.10, 0.66, 0.345)),  # header
    ("05_p23_crop_b", 23, (0.07, 0.355, 0.50, 0.60)),  # first three classes
    ("05_p23_crop_c", 23, (0.49, 0.355, 0.93, 0.60)),  # last three classes
    ("05_p25_crop_a", 25, (0.22, 0.03, 0.93, 0.34)),  # input tokens
    ("05_p25_crop_b", 25, (0.22, 0.32, 0.93, 0.61)),  # shared attention
    ("05_p25_crop_c", 25, (0.20, 0.58, 0.96, 0.98)),  # outputs
    ("05_p28_crop_a", 28, (0.31, 0.06, 0.55, 0.95)),  # file tree
    ("05_p32_crop_a", 32, (0.07, 0.16, 0.92, 0.57)),  # pipeline
    ("05_p32_crop_b", 32, (0.10, 0.54, 0.92, 0.83)),  # pictures
    ("05_p33_crop_a", 33, (0.07, 0.31, 0.35, 0.62)),
    ("05_p33_crop_b", 33, (0.36, 0.31, 0.64, 0.62)),
    ("05_p33_crop_c", 33, (0.65, 0.31, 0.94, 0.62)),
]

# paper figures: (name, arxiv id, page index (0-based), clip rect in PDF points)
PAPERS = [
    ("05_paper_cosmos3_fig3", "2606.02800", 7, (55, 66, 550, 298)),
    ("05_paper_cosmos3_fig4", "2606.02800", 9, (55, 530, 550, 652)),
    ("05_paper_cosmos3_fig5", "2606.02800", 10, (55, 64, 550, 292)),
    ("05_paper_cosmos3_fig6", "2606.02800", 12, (55, 64, 550, 203)),
    ("05_paper_persist_fig1", "2603.03482", 1, (50, 58, 565, 256)),
    ("05_paper_persist_fig5", "2603.03482", 6, (40, 47, 572, 386)),
    ("05_paper_persist_fig6", "2603.03482", 7, (52, 52, 300, 246)),
    ("05_paper_persist_fig8", "2603.03482", 8, (45, 52, 572, 322)),
    ("05_paper_gamengen_fig3", "2408.14837", 2, (95, 72, 520, 252)),
    ("05_paper_gamengen_fig4", "2408.14837", 3, (95, 70, 520, 214)),
    ("05_paper_gamengen_fig7", "2408.14837", 7, (95, 372, 520, 508)),
    ("05_paper_diamond_fig1", "2405.12399", 1, (95, 65, 312, 292)),
    ("05_paper_diamond_fig2", "2405.12399", 4, (305, 592, 520, 692)),
    ("05_paper_diffforcing_fig1", "2407.01392", 1, (100, 60, 510, 178)),
    ("05_paper_diffforcing_fig3", "2407.01392", 6, (100, 56, 510, 270)),
    ("05_paper_causvid_fig1", "2412.07772", 0, (60, 224, 570, 418)),
    ("05_paper_selfforcing_fig2", "2506.08009", 3, (95, 60, 520, 222)),
    ("05_paper_genie_fig3", "2402.15391", 3, (55, 55, 545, 198)),
    ("05_paper_unistate_fig1", "2610.25414", 1, (100, 75, 510, 292)),
    ("05_paper_unistate_fig2", "2610.25414", 3, (105, 78, 510, 280)),
    ("05_paper_unistate_fig3", "2610.25414", 6, (135, 66, 480, 302)),
    ("05_paper_physicsiq_fig1", "2501.09038", 1, (50, 53, 565, 202)),
    ("05_paper_physicsiq_fig4", "2501.09038", 4, (50, 60, 590, 300)),
]


def save_pix(page, clip, name, dpi):
    out = os.path.join(FIG, name + ".png")
    if os.path.exists(out) and not FORCE:
        print("skip (exists)", name)
        return
    while True:
        pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
        data = pix.tobytes("png")
        if len(data) <= MAX_BYTES or dpi <= 70:
            break
        dpi = int(dpi * 0.85)
    with open(out, "wb") as f:
        f.write(data)
    print("wrote", name, "dpi", dpi, len(data) // 1024, "KB")


def do_crops():
    doc = fitz.open(SLIDES)
    for name, pg, (a, b, c, d) in CROPS:
        page = doc[pg - 1]
        r = page.rect
        clip = fitz.Rect(r.x0 + a * r.width, r.y0 + b * r.height, r.x0 + c * r.width, r.y0 + d * r.height)
        save_pix(page, clip, name, 200)


def get_pdf(pid, pdf_dir):
    path = os.path.join(pdf_dir, pid + ".pdf")
    if not os.path.exists(path):
        print("downloading", pid)
        urllib.request.urlretrieve("https://arxiv.org/pdf/" + pid, path)
    return path


def do_papers(pdf_dir):
    cache = {}
    for name, pid, pg, clip in PAPERS:
        if pid not in cache:
            cache[pid] = fitz.open(get_pdf(pid, pdf_dir))
        save_pix(cache[pid][pg], fitz.Rect(*clip), name, 170)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pdf_dir = None
    if "--pdf-dir" in sys.argv:
        pdf_dir = sys.argv[sys.argv.index("--pdf-dir") + 1]
        args = [a for a in args if a != pdf_dir]
    pdf_dir = pdf_dir or os.path.join(tempfile.gettempdir(), "ch05_pdfs")
    os.makedirs(pdf_dir, exist_ok=True)
    what = args[0] if args else "all"
    os.makedirs(FIG, exist_ok=True)
    if what in ("crops", "all"):
        do_crops()
    if what in ("paper", "all"):
        do_papers(pdf_dir)


if __name__ == "__main__":
    main()
