#!/usr/bin/env python
"""Chapter 03 (Video Models, Week 4) paper-figure extraction for textbook v4.

Usage: python -P tools/v4_ch03_paper.py [PAPER_DIR]
Crops figures from the cited papers' arXiv PDFs (PyMuPDF, 200 dpi) to Multimodal/textbook_v4/figures/03_paper_<name>.png.
PDFs are downloaded to PAPER_DIR first (default: <tmp>/ch03_papers) with `curl https://arxiv.org/pdf/<id>`; existing files are kept.
Each entry: name -> (arxiv id, 1-based page, caption anchor text, y0 override or None, y1 override or None).
The crop spans from the last full-width text line above the caption (or y0) down to the caption's last line (or y1).
"""
import io
import os
import subprocess
import sys
import tempfile

import fitz
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
MAX = 780 * 1024

# name: (arxiv id, page, caption anchor, y0, y1)
FIGS = {
    "harivo_fig3": ("2410.07763", 6, "Fig. 3:", None, None),
    "harivo_fig4": ("2410.07763", 7, "Fig. 4:", None, None),
    "cogvideox_fig3": ("2408.06072", 3, "Figure 3:", None, None),
    "cogvideox_fig4": ("2408.06072", 4, "Figure 4:", None, None),
    "cogvideox_fig5": ("2408.06072", 5, "Figure 5:", None, None),
    "wan_fig5": ("2503.20314", 10, "Figure 5:", "Variational Autoencoder", None),
    "wan_fig9": ("2503.20314", 13, "Figure 9:", None, None),
    "hunyuan_fig8": ("2412.03603", 7, "Figure 8:", "VAE reconstruction case comparison", None),
    "dit_fig3": ("2212.09748", 3, "Figure 3. The Diffusion Transformer", None, None),
    "controlnet_fig2": ("2302.05543", 3, "Figure 2:", None, None),
    "motionprompting_fig2": ("2412.02700", 4, "Figure 2.", None, None),
    "wanmove_fig2": ("2512.08765", 4, "Figure 2:", None, None),
    "svd_fig2": ("2311.15127", 3, "Figure 2.", "Data Processing and Annotation", None),
}


# x-range overrides as page-width fractions (two-column papers: keep only the figure's column)
XR = {"svd_fig2": (0.5, 1.0), "controlnet_fig2": (0.5, 1.0), "cogvideox_fig5": (0.49, 1.0)}


def download(pid, pdir):
    out = os.path.join(pdir, pid + ".pdf")
    if not os.path.exists(out):
        subprocess.run(["curl", "-sL", "-m", "180", "-o", out, f"https://arxiv.org/pdf/{pid}"], check=True)
    return out


name_hint = [""]


def region(page, anchor, y0, y1):
    hits = page.search_for(anchor)
    if not hits:
        raise SystemExit(f"anchor {anchor!r} not found on page {page.number + 1}")
    cap = hits[0]
    W = page.rect.width
    blocks = page.get_text("blocks")
    # caption block bottom
    cap_bottom = cap.y1
    for b in blocks:
        if b[1] - 2 <= cap.y0 <= b[3] + 2 and b[6] == 0:
            cap_bottom = max(cap_bottom, b[3])
    if y1 is not None:
        cap_bottom = y1
    top = 0
    for b in blocks:
        if b[6] != 0 or b[3] > cap.y0 - 4:
            continue
        txt = b[4].strip()
        if (b[2] - b[0]) > 0.55 * W and len(txt) > 160:
            top = max(top, b[3])
    if isinstance(y0, str):
        top = page.search_for(y0)[0].y1
    elif y0 is not None:
        top = y0
    x0f, x1f = XR.get(name_hint[0], (0, 1))
    return fitz.Rect(max(20, W * x0f), max(0, top + 2), min(W - 20, W * x1f), cap_bottom + 3)


def main():
    pdir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), "ch03_papers")
    os.makedirs(pdir, exist_ok=True)
    for name, (pid, pg, anchor, y0, y1) in FIGS.items():
        out = os.path.join(FIG, f"03_paper_{name}.png")
        if os.path.exists(out):
            print("skip", name)
            continue
        doc = fitz.open(download(pid, pdir))
        page = doc[pg - 1]
        name_hint[0] = name
        clip = region(page, anchor, y0, y1)
        pix = page.get_pixmap(dpi=200, clip=clip, alpha=False)
        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        while True:
            buf = io.BytesIO()
            img.save(buf, "PNG", optimize=True)
            if buf.tell() <= MAX or img.width < 600:
                break
            img = img.resize((int(img.width * 0.85), int(img.height * 0.85)), Image.LANCZOS)
        with open(out, "wb") as f:
            f.write(buf.getvalue())
        print(name, pid, "p", pg, f"{img.width}x{img.height}", buf.tell() // 1024, "KB")


if __name__ == "__main__":
    main()
