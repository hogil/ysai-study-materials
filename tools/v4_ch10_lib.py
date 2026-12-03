#!/usr/bin/env python
"""Shared helpers for textbook v4 chapter 10 (VLM) figure scripts.

Not run directly; imported by tools/v4_ch10_figs.py and tools/v4_ch10_figs_*.py.
Always run Python as `python -I` (isolated); the driver adds this directory to sys.path itself.

Provides
  REG / register(name)      figure registry (name -> callable); callable may return a matplotlib figure
  slide_crop(...)           re-render a lecture-slide region at 200 dpi
  paper_crop(...)           crop a region of an arXiv paper page (PDF cached in the OS temp dir)
  paper_find(...)           locate text in a paper PDF (page, rect) to choose crop rectangles
  paper_preview(...)        write a low-dpi page PNG to the temp dir to look at it
  setup_mpl(), box(), arrow(), text(), token_row(), save_fig()  matplotlib drawing helpers
All outputs go to textbook_v4/figures/ . Existing files are overwritten only if they were created by these scripts
(same name) - nothing else is ever touched.
"""
import os
import sys
import tempfile
import urllib.request

import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # D:\project\YSAI-26-2
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
SLIDES_PDF = os.path.join(ROOT, "Multimodal", "Week11", "멀티모달및비디오 09 vlm.pdf")
CACHE = os.path.join(tempfile.gettempdir(), "v4_ch10_papers")
MAX_BYTES = 780 * 1024

REG = {}


def register(name):
    """Decorator: @register('10_diag_xxx') on a function that draws and returns a matplotlib figure
    (saved automatically) or returns None if it saved the file itself."""
    def deco(fn):
        REG[name] = fn
        return fn
    return deco


def _write_png_limited(pix_fn, out):
    """pix_fn(dpi) -> png bytes; lower dpi until <= MAX_BYTES."""
    dpi = 200
    while True:
        data = pix_fn(dpi)
        if len(data) <= MAX_BYTES or dpi <= 60:
            break
        dpi = int(dpi * 0.85)
    os.makedirs(FIG, exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    print(f"wrote {os.path.relpath(out, ROOT)} ({len(data)//1024} KB)")
    return out


def slide_crop(page, rect, name, dpi=200):
    """page: 1-based slide number. rect: (x0, y0, x1, y1) as FRACTIONS (0..1) of the slide.
    name: output stem, e.g. '10_p15_crop_a'."""
    doc = fitz.open(SLIDES_PDF)
    pg = doc[page - 1]
    W, H = pg.rect.width, pg.rect.height
    clip = fitz.Rect(rect[0] * W, rect[1] * H, rect[2] * W, rect[3] * H)

    def fn(d):
        return pg.get_pixmap(dpi=min(dpi, d), clip=clip, alpha=False).tobytes("png")
    return _write_png_limited(lambda d: fn(d), os.path.join(FIG, name + ".png"))


def paper_pdf(arxiv_id):
    """Download (once) https://arxiv.org/pdf/<id>.pdf into the OS temp dir and return the path."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, arxiv_id.replace("/", "_") + ".pdf")
    if not os.path.exists(path) or os.path.getsize(path) < 10000:
        req = urllib.request.Request(f"https://arxiv.org/pdf/{arxiv_id}.pdf", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def paper_find(arxiv_id, text, max_hits=10):
    """Return [(page_1based, (x0,y0,x1,y1) as fractions)] for every hit of `text` (case-sensitive search)."""
    doc = fitz.open(paper_pdf(arxiv_id))
    hits = []
    for i, pg in enumerate(doc, 1):
        for r in pg.search_for(text):
            W, H = pg.rect.width, pg.rect.height
            hits.append((i, (round(r.x0 / W, 3), round(r.y0 / H, 3), round(r.x1 / W, 3), round(r.y1 / H, 3))))
            if len(hits) >= max_hits:
                return hits
    return hits


def paper_preview(arxiv_id, page, dpi=80):
    """Write a preview PNG of the page into the temp cache and return its path (open it with the Read tool)."""
    doc = fitz.open(paper_pdf(arxiv_id))
    out = os.path.join(CACHE, f"{arxiv_id.replace('/', '_')}_p{page}.png")
    doc[page - 1].get_pixmap(dpi=dpi, alpha=False).save(out)
    return out


def paper_crop(arxiv_id, page, rect, name, dpi=200):
    """page: 1-based PDF page. rect: (x0,y0,x1,y1) FRACTIONS of the page. name e.g. '10_paper_clip_fig1'."""
    doc = fitz.open(paper_pdf(arxiv_id))
    pg = doc[page - 1]
    W, H = pg.rect.width, pg.rect.height
    clip = fitz.Rect(rect[0] * W, rect[1] * H, rect[2] * W, rect[3] * H)
    return _write_png_limited(lambda d: pg.get_pixmap(dpi=min(dpi, d), clip=clip, alpha=False).tobytes("png"),
                              os.path.join(FIG, name + ".png"))


# ---------------------------------------------------------------- matplotlib helpers
_MPL_READY = False
# colour palette used across the chapter's diagrams
C = dict(img="#cfe8ff", txt="#ffe7b3", vis="#c8f0c8", llm="#e6d4f5", frozen="#dddddd", train="#ffd1d1",
         edge="#333333", acc="#d62728", blue="#1f77b4", green="#2ca02c", gray="#888888", white="#ffffff",
         act="#ffc9e0", mask_ok="#8fd18f", mask_no="#f2f2f2")


def setup_mpl():
    global _MPL_READY
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import font_manager, rcParams
    if not _MPL_READY:
        for p in (r"C:\Windows\Fonts\malgun.ttf", r"C:\Windows\Fonts\malgunbd.ttf"):
            if os.path.exists(p):
                font_manager.fontManager.addfont(p)
        rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
        rcParams["axes.unicode_minus"] = False
        _MPL_READY = True
    import matplotlib.pyplot as plt
    return plt


def new_ax(w=10, h=5, xlim=(0, 100), ylim=(0, 50), title=None):
    """A blank canvas with data coordinates xlim x ylim (y up), no axes."""
    plt = setup_mpl()
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=13, fontweight="bold", loc="left")
    return fig, ax


def box(ax, x, y, w, h, label="", fc="#ffffff", ec="#333333", fs=10, lw=1.2, bold=False, ls="-", ha="center", color="black"):
    from matplotlib.patches import FancyBboxPatch
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.8", fc=fc, ec=ec, lw=lw, ls=ls)
    ax.add_patch(p)
    if label:
        tx = x + w / 2 if ha == "center" else x + 0.8
        ax.text(tx, y + h / 2, label, ha=ha, va="center", fontsize=fs, fontweight="bold" if bold else "normal",
                color=color, linespacing=1.25)
    return p


def arrow(ax, p0, p1, label="", color="#333333", lw=1.5, fs=9, style="-|>", ls="-", off=(0, 1.2), rad=0.0):
    from matplotlib.patches import FancyArrowPatch
    a = FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=14, lw=lw, color=color, ls=ls,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)
    if label:
        ax.text((p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1], label, ha="center", va="bottom", fontsize=fs,
                color=color)
    return a


def text(ax, x, y, s, fs=10, ha="left", va="center", color="black", bold=False, **kw):
    return ax.text(x, y, s, fontsize=fs, ha=ha, va=va, color=color, fontweight="bold" if bold else "normal",
                   linespacing=1.3, **kw)


def token_row(ax, x, y, labels, colors, w=6.0, h=3.2, gap=0.4, fs=8):
    """Draw a horizontal row of token cells; returns list of (x_center, y_center)."""
    pos = []
    for i, (lab, col) in enumerate(zip(labels, colors)):
        xi = x + i * (w + gap)
        box(ax, xi, y, w, h, lab, fc=col, fs=fs)
        pos.append((xi + w / 2, y + h / 2))
    return pos


def save_fig(fig, name):
    """Save matplotlib figure as figures/<name>.png under MAX_BYTES (lowers dpi if needed)."""
    plt = setup_mpl()
    os.makedirs(FIG, exist_ok=True)
    out = os.path.join(FIG, name + ".png")
    dpi = 150
    while True:
        fig.savefig(out, dpi=dpi, bbox_inches="tight", facecolor="white")
        sz = os.path.getsize(out)
        if sz <= MAX_BYTES or dpi <= 70:
            break
        dpi = int(dpi * 0.85)
    plt.close(fig)
    print(f"wrote {os.path.relpath(out, ROOT)} ({sz//1024} KB, dpi {dpi})")
    return out


def heatmap(ax, M, xt=None, yt=None, fmt="{:.2f}", cmap="Blues", fs=10, vmin=None, vmax=None, hl_diag=False):
    """Annotated matrix on ax (rows top-to-bottom)."""
    import numpy as np
    M = np.asarray(M, dtype=float)
    ax.imshow(M, cmap=cmap, vmin=vmin, vmax=vmax)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            ax.text(j, i, fmt.format(v), ha="center", va="center", fontsize=fs,
                    color="white" if (vmax is not None and v > 0.6 * vmax) else "black")
    if xt is not None:
        ax.set_xticks(range(len(xt)))
        ax.set_xticklabels(xt, fontsize=fs)
    if yt is not None:
        ax.set_yticks(range(len(yt)))
        ax.set_yticklabels(yt, fontsize=fs)
    if hl_diag:
        from matplotlib.patches import Rectangle
        for i in range(min(M.shape)):
            ax.add_patch(Rectangle((i - .5, i - .5), 1, 1, fill=False, ec=C["acc"], lw=2))
