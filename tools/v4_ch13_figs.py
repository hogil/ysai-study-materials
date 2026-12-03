#!/usr/bin/env python
"""Chapter 13 (Memory, Week 14) paper-figure extractor for textbook v4.

Usage:  python -P tools/v4_ch13_figs.py [paper|all] [--pdf-dir DIR]
  paper : cut the figures/tables listed in PAPER_FIGS out of the cited papers' arXiv PDFs (PyMuPDF clip render)
  all   : paper + (diagram scripts) tools/v4_ch13_diags_a.py, _b.py, _c.py are run separately:
          python -P tools/v4_ch13_diags_a.py   (etc.)
Outputs go to Multimodal/textbook_v4/figures/13_paper_<name>.png ; existing files are never overwritten
(CH13_FORCE=1 regenerates only files that THIS script made).
PDFs are downloaded from arxiv.org/pdf/<id> if not present in --pdf-dir (default: <tmp>/ch13_pdfs).
Clip rectangles (pt, origin top-left) were read off page previews with a 50-pt grid.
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
FORCE = bool(os.environ.get("CH13_FORCE"))
MAX_KB = 780

# name -> (arxiv id, 0-based page, (x0, y0, x1, y1) in pt, dpi)
PAPER_FIGS = {
    # MosaicMem, arXiv 2603.17117
    "13_paper_mosaicmem_fig2.png": ("2603.17117", 3, (132, 110, 482, 282), 330),
    "13_paper_mosaicmem_fig3.png": ("2603.17117", 4, (135, 236, 306, 372), 400),
    "13_paper_mosaicmem_fig4.png": ("2603.17117", 8, (132, 110, 482, 375), 300),
    "13_paper_mosaicmem_fig5.png": ("2603.17117", 11, (132, 110, 482, 412), 300),
    "13_paper_mosaicmem_fig6.png": ("2603.17117", 12, (132, 110, 482, 335), 300),
    "13_paper_mosaicmem_fig7.png": ("2603.17117", 12, (132, 333, 482, 482), 300),
    "13_paper_mosaicmem_fig8.png": ("2603.17117", 13, (132, 110, 482, 385), 300),
    "13_paper_mosaicmem_table1.png": ("2603.17117", 9, (130, 105, 485, 325), 330),
    "13_paper_mosaicmem_table2.png": ("2603.17117", 13, (130, 395, 485, 490), 330),
    # PRoPE, arXiv 2507.10496
    "13_paper_prope_fig1.png": ("2507.10496", 1, (100, 22, 512, 212), 300),
    # Context-as-Memory, arXiv 2506.03141
    "13_paper_cam_fig2.png": ("2506.03141", 2, (315, 78, 565, 292), 300),
    "13_paper_cam_fig3.png": ("2506.03141", 3, (50, 75, 565, 246), 300),
    "13_paper_cam_fig4.png": ("2506.03141", 4, (50, 82, 296, 215), 300),
    # Latent Spatial Memory (LSM-World), arXiv 2606.09828
    "13_paper_lsm_fig2.png": ("2606.09828", 1, (62, 62, 535, 316), 300),
    "13_paper_lsm_fig3.png": ("2606.09828", 4, (62, 60, 535, 375), 300),
    # LiveWorld, arXiv 2603.07145
    "13_paper_liveworld_fig3.png": ("2603.07145", 6, (30, 28, 385, 320), 400),
    # GEN3C, arXiv 2503.03751
    "13_paper_gen3c_fig3.png": ("2503.03751", 2, (55, 60, 558, 280), 300),
    # Video World Models with Long-term Spatial Memory (VWM), arXiv 2506.05284
    "13_paper_vwm_fig2.png": ("2506.05284", 3, (105, 62, 505, 322), 300),
    # WorldMem, arXiv 2504.12369
    "13_paper_worldmem_fig2.png": ("2504.12369", 3, (110, 75, 500, 340), 300),
}


def get_pdf(aid, pdf_dir):
    p = os.path.join(pdf_dir, aid + ".pdf")
    if not os.path.exists(p):
        os.makedirs(pdf_dir, exist_ok=True)
        print("download", aid)
        urllib.request.urlretrieve("https://arxiv.org/pdf/" + aid, p)
    return p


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
        scale *= 0.88
    with open(p, "wb") as f:
        f.write(buf.getvalue())
    print("wrote", name, im.size, len(buf.getvalue()) // 1024, "KB")


def paper(pdf_dir):
    docs = {}
    for name, (aid, pg, rect, dpi) in PAPER_FIGS.items():
        if aid not in docs:
            docs[aid] = fitz.open(get_pdf(aid, pdf_dir))
        page = docs[aid][pg]
        pix = page.get_pixmap(dpi=dpi, clip=fitz.Rect(*rect), alpha=False)
        save_png(Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB"), name)


if __name__ == "__main__":
    pdf_dir = os.path.join(tempfile.gettempdir(), "ch13_pdfs")
    if "--pdf-dir" in sys.argv:
        pdf_dir = sys.argv[sys.argv.index("--pdf-dir") + 1]
    paper(pdf_dir)
