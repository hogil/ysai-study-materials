#!/usr/bin/env python
"""Chapter 12 (RL token, Week 13) figure builder for textbook v4.

Usage:
  python -I tools/v4_ch12_figs.py [all|crops|paper|data|basics|method|extra] [--pdf-dir DIR]

Outputs go to Multimodal/textbook_v4/figures/ with prefix 12_ :
  12_pNN_crop_*.png      200-dpi crops of the lecture slides (zoom on small labels)
  12_paper_*.png         figures cut out of the cited papers' PDFs (arXiv)
  12_diag_*.png          self-made matplotlib diagrams / re-plots
Slide pages 12_pNN.png themselves come from tools/render_slides.py (not modified).
Existing files are never overwritten.

Paper numbers (bars, curves, histogram) are read from the VECTOR drawing commands of the
RL Token paper PDF (arXiv 2604.23073), not by eye: see extract_paper_values().
Needs: PyMuPDF (fitz), matplotlib, numpy, Pillow. Network only if PDFs are not cached.
"""
import os
import sys
import json
import site
import tempfile
import urllib.request

# `python -I` drops the per-user site-packages (where `packaging` lives): add it back.
try:
    _us = site.getusersitepackages()
    if os.path.isdir(_us) and _us not in sys.path:
        sys.path.append(_us)
except Exception:
    pass

import numpy as np
import fitz  # PyMuPDF
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
SLIDES = os.path.join(ROOT, "Multimodal", "Week13", "멀티모달및비디오 rltoken.pdf")
PDF_DIR = None  # set in main
PREFIX = "12"
FORCE = bool(os.environ.get("CH12_FORCE"))  # regenerate files that THIS script made (never touches slide pages 12_pNN.png)

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# palette (colour-blind friendly-ish)
C_BLUE = "#a9c6dd"
C_GREEN = "#b6d7a8"
C_YELLOW = "#f9d46b"
C_RED = "#e08a8a"
C_PURPLE = "#cdb8e0"
C_GRAY = "#dddddd"
C_ORANGE = "#f4b183"
C_DARK = "#333333"


def out_path(name):
    return os.path.join(FIG, name)


def save_fig(fig, name, dpi=130):
    p = out_path(name)
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        plt.close(fig)
        return
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name, os.path.getsize(p) // 1024, "KB")


def save_pix(pix, name):
    p = out_path(name)
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        return
    data = pix.tobytes("png")
    if len(data) > 780 * 1024:  # keep each png small
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        s = 0.8
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        im.save(p, optimize=True)
    else:
        with open(p, "wb") as f:
            f.write(data)
    print("wrote", name, os.path.getsize(p) // 1024, "KB")


def get_pdf(name, url):
    p = os.path.join(PDF_DIR, name)
    if not os.path.exists(p):
        os.makedirs(PDF_DIR, exist_ok=True)
        print("downloading", url)
        urllib.request.urlretrieve(url, p)
    return p


# ---------------------------------------------------------------------------
# 1. slide crops (box in px of the 1300x732 130-dpi slide image -> pt -> 200 dpi)
# ---------------------------------------------------------------------------
SLIDE_CROPS = {
    "12_p12_crop_a": (12, (80, 190, 940, 712)),
    "12_p17_crop_a": (17, (700, 125, 1260, 560)),
    "12_p17_crop_b": (17, (10, 165, 620, 610)),
    "12_p20_crop_a": (20, (770, 140, 1245, 575)),
    "12_p25_crop_a": (25, (500, 140, 1295, 375)),
    "12_p25_crop_b": (25, (80, 415, 1170, 610)),
    "12_p28_crop_a": (28, (470, 150, 920, 620)),
    "12_p28_crop_b": (28, (800, 280, 1275, 705)),
    "12_p28_crop_c": (28, (20, 130, 420, 700)),
    "12_p29_crop_a": (29, (160, 495, 610, 650)),
    "12_p31_crop_a": (31, (300, 150, 1240, 410)),
    "12_p31_crop_b": (31, (300, 420, 1240, 690)),
    "12_p32_crop_a": (32, (380, 215, 960, 505)),
    "12_p33_crop_a": (33, (690, 60, 1265, 400)),
    "12_p33_crop_b": (33, (410, 400, 880, 732)),
    "12_p33_crop_c": (33, (30, 200, 370, 420)),
    "12_p34_crop_a": (34, (240, 160, 920, 470)),
}


def make_crops():
    doc = fitz.open(SLIDES)
    k = 72.0 / 130.0
    for name, (pg, (x0, y0, x1, y1)) in SLIDE_CROPS.items():
        clip = fitz.Rect(x0 * k, y0 * k, x1 * k, y1 * k)
        pix = doc[pg - 1].get_pixmap(dpi=200, clip=clip, alpha=False)
        save_pix(pix, name + ".png")


# ---------------------------------------------------------------------------
# 2. figures cut from papers (box in pt of the PDF page)
# ---------------------------------------------------------------------------
PAPER_FIGS = [
    # name, pdf-file-key, page(1-based), (x0,y0,x1,y1) pt, dpi
    ("12_paper_rlt_fig1.png", "rlt", 1, (49, 190, 563, 352), 220),
    ("12_paper_rlt_fig2.png", "rlt", 4, (49, 52, 301, 300), 260),
    ("12_paper_rlt_fig3.png", "rlt", 6, (49, 52, 563, 305), 180),
    ("12_paper_rlt_fig4.png", "rlt", 8, (49, 52, 563, 176), 220),
    ("12_paper_rlt_fig5.png", "rlt", 8, (49, 192, 563, 330), 220),
    ("12_paper_rlt_fig6.png", "rlt", 8, (49, 350, 301, 500), 260),
    ("12_paper_rlt_fig7.png", "rlt", 9, (49, 52, 301, 168), 260),
    ("12_paper_rlt_fig8.png", "rlt", 9, (49, 252, 301, 372), 260),
    ("12_paper_rlt_fig9.png", "rlt", 9, (312, 52, 563, 168), 260),
    ("12_paper_hilserl_fig3.png", "hil", 8, (58, 66, 540, 322), 200),
    ("12_paper_recap_fig1.png", "recap", 1, (49, 184, 563, 388), 200),
    ("12_paper_td3_fig1.png", "td3", 3, (300, 38, 550, 176), 260),
]
PDF_URLS = {
    "rlt": ("c12_rlt_v2.pdf", "https://arxiv.org/pdf/2604.23073v2"),
    "hil": ("c12_2410.21845.pdf", "https://arxiv.org/pdf/2410.21845"),
    "recap": ("c12_2511.14759.pdf", "https://arxiv.org/pdf/2511.14759"),
    "td3": ("c12_1802.09477.pdf", "https://arxiv.org/pdf/1802.09477"),
}


def make_paper_figs():
    docs = {}
    for name, key, pg, box, dpi in PAPER_FIGS:
        if key not in docs:
            fn, url = PDF_URLS[key]
            docs[key] = fitz.open(get_pdf(fn, url))
        pix = docs[key][pg - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(*box), alpha=False)
        save_pix(pix, name)


# ---------------------------------------------------------------------------
# 3. exact numbers from the vector charts of the RL Token paper (Fig. 4-9)
# ---------------------------------------------------------------------------
def _words(page, box):
    out = []
    for w in page.get_text("words"):
        x0, y0, x1, y1, t = w[:5]
        if box[0] <= x0 <= box[2] and box[1] <= y0 <= box[3]:
            out.append(((x0 + x1) / 2, (y0 + y1) / 2, t))
    return out


def _bars(page, box, minw=15):
    res = []
    for d in page.get_drawings():
        r, f = d["rect"], d.get("fill")
        if f and r.width > minw and r.height >= 0.3 and f not in [(1.0, 1.0, 1.0), (0.0, 0.0, 0.0)] \
                and box[0] <= r.x0 <= box[2] and box[1] <= r.y0 <= box[3]:
            res.append((r, tuple(round(c, 2) for c in f)))
    return res


def _whiskers(page, box):
    ws = []
    for d in page.get_drawings():
        r = d["rect"]
        if d["type"] == "s" and r.width < 0.2 and r.height > 2 and box[1] <= r.y0 <= box[3]:
            ws.append((r.x0, r.y0, r.y1))
    return ws


def extract_paper_values():
    """Return dict with exact chart values (to the precision of the PDF vector data)."""
    doc = fitz.open(get_pdf(*PDF_URLS["rlt"]))
    p8, p9 = doc[7], doc[8]
    res = {}
    names = ["Full-Screwdriver", "Full-ZipTie", "Crit-Screwdriver", "Crit-ZipTie", "Crit-Ethernet", "Crit-Charger"]
    # Fig. 4 throughput (y 54..172), Fig. 5 success (y 195..330)
    labs = _words(p8, (0, 60, 612, 160))
    bars4 = _bars(p8, (0, 54, 612, 172))
    wh4 = _whiskers(p8, (0, 54, 172, 172))
    fig4 = {}
    for i, n in enumerate(names):
        x0 = 80.7 + 85 * i
        pb = [b for b in bars4 if x0 - 2 <= b[0].x0 <= x0 + 40]
        lab = [(l[1], float(l[2])) for l in labs if x0 - 30 <= l[0] <= x0 - 5 and l[2].replace(".", "").isdigit()]
        v = np.array([a[1] for a in lab]); y = np.array([a[0] for a in lab])
        a, b = np.polyfit(v, y, 1)
        base = pb[0][0].y1
        vals = [(base - r.y0) / (-a) for r, f in pb]
        wl = []
        for (r, f) in pb:
            cx = (r.x0 + r.x1) / 2
            w = [w for w in wh4 if abs(w[0] - cx) < 1.5]
            if w:
                wl.append((max(0.0, (base - w[0][2]) / (-a)), (base - w[0][1]) / (-a)))
            else:
                wl.append(None)
        fig4[n] = {"base": round(vals[0], 1), "rlt": round(vals[1], 1),
                   "base_whisker": [round(x, 1) for x in wl[0]] if wl[0] else None,
                   "rlt_whisker": [round(x, 1) for x in wl[1]] if wl[1] else None}
    res["fig4_throughput"] = fig4
    bars5 = _bars(p8, (0, 195, 612, 330))
    wh5 = _whiskers(p8, (0, 195, 330, 330))
    fig5 = {}
    z, top = 306.4, 239.0  # 0% and 100% tick positions of Fig. 5
    for i, n in enumerate(names):
        x0 = 80.7 + 85 * i
        pb = [b for b in bars5 if x0 - 2 <= b[0].x0 <= x0 + 40]
        vals = [(z - r.y0) / (z - top) * 100 for r, f in pb]
        wl = []
        for (r, f) in pb:
            cx = (r.x0 + r.x1) / 2
            w = [w for w in wh5 if abs(w[0] - cx) < 1.5]
            wl.append([round(max(0, (z - w[0][2]) / (z - top) * 100), 1), round(min(100, (z - w[0][1]) / (z - top) * 100), 1)] if w else None)
        fig5[n] = {"base": round(vals[0], 1), "rlt": round(vals[1], 1), "base_whisker": wl[0], "rlt_whisker": wl[1]}
    res["fig5_success_pct"] = fig5
    # Fig. 6 (Ethernet baselines): 5 methods, bar order DAgger, HIL-SERL, PLD, DSRL, RLT
    z6, t6 = 476.6, 393.6  # 0% and 100%
    bars6 = _bars(p8, (60, 380, 170, 480), minw=8)
    sx = {83: "DAgger", 118: "PLD", 136: "DSRL", 153: "RLT"}
    succ = {"DAgger": 0, "HIL-SERL": 0, "PLD": 0, "DSRL": 0, "RLT": 0}
    for r, f in bars6:
        cx = (r.x0 + r.x1) / 2
        for k, nm in sx.items():
            if abs(cx - k) < 4:
                succ[nm] = (z6 - r.y0) / (z6 - t6) * 100
    thr = {"DAgger": 0, "HIL-SERL": 0, "PLD": 0, "DSRL": 0, "RLT": 0}
    a6 = -0.21666666666666667
    sx2 = {211: "DAgger", 246.7: "PLD", 264.4: "DSRL", 282: "RLT"}
    for r, f in _bars(p8, (190, 380, 300, 480), minw=8):
        cx = (r.x0 + r.x1) / 2
        for k, nm in sx2.items():
            if abs(cx - k) < 4:
                thr[nm] = (476.5 - r.y0) / (-a6)
    res["fig6_ethernet"] = {"success_pct": {k: round(v, 1) for k, v in succ.items()},
                            "throughput": {k: round(v, 1) for k, v in thr.items()},
                            "base_success_pct": round((z6 - 395.2) / (z6 - t6) * 100, 1),
                            "base_throughput": round((476.5 - 444.6) / (-a6), 1)}
    # Fig. 7 / 8 markers (x = 0, 5, 10, 15 minutes)
    colors = {(0.98, 0.83, 0.36): "RLT", (0.88, 0.48, 0.48): "w/o Pass-Through", (0.72, 0.64, 0.79): "w/o RL Token",
              (0.48, 0.64, 0.79): "w/o Chunk", (0.53, 0.53, 0.53): "w/o BC Regularizer"}
    mk = {v: {} for v in colors.values()}
    for d in p9.get_drawings():
        f, r = d.get("fill"), d["rect"]
        if d["type"] == "fs" and len(d["items"]) == 8 and f:
            nm = colors.get(tuple(round(c, 2) for c in f))
            cx = (r.x0 + r.x1) / 2
            cy = (r.y0 + r.y1) / 2
            for mi, xx in enumerate([75.7, 147.1, 218.6, 290.0]):
                if abs(cx - xx) < 1.0:
                    mk[nm].setdefault(mi * 5, []).append(cy)
    thr7, suc8 = {}, {}
    for nm, dd in mk.items():
        thr7[nm], suc8[nm] = {}, {}
        for minute, ys in dd.items():
            ys = sorted(ys)
            if not ys:
                continue
            # upper chart (Fig.7) y<200, lower chart (Fig.8) y>200
            up = [y for y in ys if y < 200]
            lo = [y for y in ys if y > 200]
            if up:
                thr7[nm][minute] = max(0.0, round((143.8 - up[0]) / 0.18925, 1))
            if lo:
                suc8[nm][minute] = min(100.0, max(0.0, round((350.2 - lo[0]) / 84.8 * 100, 1)))
    res["fig7_throughput_vs_minutes"] = thr7
    res["fig8_success_pct_vs_minutes"] = suc8
    res["fig7_base"] = round((143.8 - 116.0) / 0.18925, 1)
    res["fig8_base_pct"] = round((350.2 - 266.9) / 84.8 * 100, 1)
    # Fig. 9 histogram: x: 0 at 330.1pt, 50 per 28.22pt; y: 0 at 146.4pt, 5% per 13.5pt
    hist = {}
    for d in p9.get_drawings():
        f, r = d.get("fill"), d["rect"]
        if d["type"] == "fs" and f and r.x0 > 310 and r.y0 < 165 and 4 < r.width < 5 and d.get("color") and tuple(round(c, 2) for c in d["color"]) == (0.25, 0.24, 0.22):
            col = tuple(round(c, 2) for c in f)
            nm = {(0.61, 0.75, 0.44): "Teleop", (0.88, 0.48, 0.48): "Base", (0.98, 0.83, 0.36): "RLT"}.get(col)
            if nm is None:
                continue
            b0 = (r.x0 - 330.1) / 28.22 * 50
            pct = (146.4 - r.y0) / 13.5 * 5
            hist.setdefault(nm, []).append((round(b0, 1), round(pct, 2)))
    for nm in hist:
        hist[nm] = sorted(set(hist[nm]))
    res["fig9_hist_bin_start_pct"] = hist
    # medians from the dashed vertical lines
    res["fig9_medians"] = {"Teleop": round((412.5 - 330.1) / 28.22 * 50, 1), "Base": round((458.8 - 330.1) / 28.22 * 50, 1),
                           "RLT": round((367.7 - 330.1) / 28.22 * 50, 1)}
    return res


def print_values():
    v = extract_paper_values()
    print(json.dumps(v, ensure_ascii=False, indent=1))
    return v


# ---------------------------------------------------------------------------
# generic drawing helpers
# ---------------------------------------------------------------------------
def new_ax(w, h, xlim=(0, 100), ylim=(0, 60)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc=C_BLUE, ec=C_DARK, fs=9, lw=1.2, r=0.6, bold=False, color=C_DARK, ls="-", ha="center"):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=%s" % r, fc=fc, ec=ec, lw=lw, ls=ls)
    ax.add_patch(p)
    if text:
        tx = x + w / 2 if ha == "center" else x + 0.8
        ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=color,
                fontweight="bold" if bold else "normal", linespacing=1.25)
    return p


def arrow(ax, x0, y0, x1, y1, text="", color=C_DARK, lw=1.4, fs=8, rad=0.0, ls="-", style="-|>", tdx=0, tdy=0.8, ha="center"):
    a = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=12, lw=lw, color=color,
                        connectionstyle="arc3,rad=%s" % rad, ls=ls)
    ax.add_patch(a)
    if text:
        ax.text((x0 + x1) / 2 + tdx, (y0 + y1) / 2 + tdy, text, fontsize=fs, ha=ha, va="bottom", color=color)


def txt(ax, x, y, s, fs=9, ha="left", va="center", color=C_DARK, bold=False, style="normal"):
    ax.text(x, y, s, fontsize=fs, ha=ha, va=va, color=color, fontweight="bold" if bold else "normal",
            linespacing=1.3, fontstyle=style)


def tokens(ax, x, y, n, w=2.2, h=2.2, gap=0.5, fc=C_BLUE, labels=None, fs=7, ec=C_DARK):
    for i in range(n):
        box(ax, x + i * (w + gap), y, w, h, labels[i] if labels else "", fc=fc if not isinstance(fc, (list, tuple)) else fc[i], fs=fs, lw=0.9, r=0.3, ec=ec)
    return x + n * (w + gap) - gap


# ---------------------------------------------------------------------------
# 4. data re-plots (exact values)
# ---------------------------------------------------------------------------
def diag_results_exact(v):
    names = ["Full\nScrewdriver", "Full\nZip Tie", "Crit.\nScrewdriver", "Crit.\nZip Tie", "Crit.\nEthernet", "Crit.\nCharger"]
    keys = ["Full-Screwdriver", "Full-ZipTie", "Crit-Screwdriver", "Crit-ZipTie", "Crit-Ethernet", "Crit-Charger"]
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.4))
    x = np.arange(6)
    b = [v["fig4_throughput"][k]["base"] for k in keys]
    r = [v["fig4_throughput"][k]["rlt"] for k in keys]
    ax = axs[0]
    ax.bar(x - 0.2, b, 0.4, color="#9fc87a", ec=C_DARK, label="Base policy")
    ax.bar(x + 0.2, r, 0.4, color=C_YELLOW, ec=C_DARK, label="RLT")
    ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels(names, fontsize=8)
    for i in range(6):
        ax.text(x[i] - 0.2, b[i] * 1.1, f"{b[i]:g}", ha="center", fontsize=7.5)
        ax.text(x[i] + 0.2, r[i] * 1.1, f"{r[i]:g}", ha="center", fontsize=7.5)
        ax.text(x[i], max(r[i], b[i]) * 2.6, f"x{r[i] / b[i]:.1f}", ha="center", fontsize=8.5, color="#b03030", fontweight="bold")
    ax.set_ylim(1, 3000); ax.set_ylabel("처리량: 10분당 성공 횟수 (로그 눈금)"); ax.legend(loc="upper left", fontsize=8)
    ax.set_title("처리량 (논문 Fig. 4, PDF 벡터에서 추출한 값)", fontsize=10)
    b2 = [v["fig5_success_pct"][k]["base"] for k in keys]
    r2 = [v["fig5_success_pct"][k]["rlt"] for k in keys]
    ax = axs[1]
    ax.bar(x - 0.2, b2, 0.4, color="#9fc87a", ec=C_DARK, label="Base policy")
    ax.bar(x + 0.2, r2, 0.4, color=C_YELLOW, ec=C_DARK, label="RLT")
    for i in range(6):
        ax.text(x[i] - 0.2, b2[i] + 1.5, f"{b2[i]:.0f}", ha="center", fontsize=7.5)
        ax.text(x[i] + 0.2, r2[i] + 1.5, f"{r2[i]:.0f}", ha="center", fontsize=7.5)
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=8); ax.set_ylim(0, 115); ax.set_ylabel("성공률 (%)")
    ax.set_title("성공률 (논문 Fig. 5, 추출한 값)", fontsize=10); ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    save_fig(fig, "12_diag_results_exact.png")


def diag_ablation_exact(v):
    mins = [0, 5, 10, 15]
    order = ["RLT", "w/o Pass-Through", "w/o RL Token", "w/o Chunk", "w/o BC Regularizer"]
    col = {"RLT": "#e6b800", "w/o Pass-Through": "#d05a5a", "w/o RL Token": "#9a78b8", "w/o Chunk": "#5b8db8",
           "w/o BC Regularizer": "#777777"}
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.4))
    for nm in order:
        t = v["fig7_throughput_vs_minutes"][nm]
        axs[0].plot(mins, [t.get(m, 0) for m in mins], "-o", color=col[nm], label=nm, lw=2)
        for m in (5, 10, 15):
            axs[0].annotate(f"{t.get(m, 0):.0f}", (m, t.get(m, 0)), textcoords="offset points", xytext=(4, 5), fontsize=7, color=col[nm])
        s = v["fig8_success_pct_vs_minutes"][nm]
        axs[1].plot(mins, [s.get(m, 0) for m in mins], "-o", color=col[nm], label=nm, lw=2)
    axs[0].axhline(v["fig7_base"], ls="--", color="#7aa84c"); axs[0].text(0.3, v["fig7_base"] + 8, f"Base {v['fig7_base']:.0f}", color="#5b8a30", fontsize=8)
    axs[1].axhline(v["fig8_base_pct"], ls="--", color="#7aa84c"); axs[1].text(0.3, v["fig8_base_pct"] - 7, f"Base {v['fig8_base_pct']:.0f}%", color="#5b8a30", fontsize=8)
    axs[0].set_xlabel("실제 로봇 데이터 (분)"); axs[0].set_ylabel("처리량 (성공/10분)"); axs[0].set_title("Ethernet: 처리량 (논문 Fig. 7)", fontsize=10)
    axs[1].set_xlabel("실제 로봇 데이터 (분)"); axs[1].set_ylabel("성공률 (%)"); axs[1].set_title("Ethernet: 성공률 (논문 Fig. 8)", fontsize=10)
    axs[0].legend(fontsize=7.5, loc="upper left"); axs[0].set_xticks(mins); axs[1].set_xticks(mins)
    fig.tight_layout()
    save_fig(fig, "12_diag_ablation_exact.png")


def diag_baselines_exact(v):
    m = ["DAgger", "HIL-SERL", "PLD", "DSRL", "RLT"]
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4))
    cols = ["#5aa05a", "#cc7777", "#c97b7b", "#7aa7c7", "#e6b800"]
    cols = ["#5aa05a", "#b0b0b0", "#c97b7b", "#7aa7c7", "#f0c419"]
    s = [v["fig6_ethernet"]["success_pct"][k] for k in m]
    t = [v["fig6_ethernet"]["throughput"][k] for k in m]
    axs[0].bar(m, s, color=cols, ec=C_DARK); axs[0].axhline(v["fig6_ethernet"]["base_success_pct"], ls="--", color="#7aa84c")
    axs[1].bar(m, t, color=cols, ec=C_DARK); axs[1].axhline(v["fig6_ethernet"]["base_throughput"], ls="--", color="#7aa84c")
    for i in range(5):
        axs[0].text(i, s[i] + 2, f"{s[i]:.0f}", ha="center", fontsize=9)
        axs[1].text(i, t[i] + 6, f"{t[i]:.0f}", ha="center", fontsize=9)
    axs[0].set_ylim(0, 115); axs[0].set_ylabel("성공률 (%)"); axs[0].set_title("Insert Ethernet 성공률 (논문 Fig. 6, 추출)", fontsize=10)
    axs[1].set_ylabel("처리량 (성공/10분)"); axs[1].set_title("Insert Ethernet 처리량", fontsize=10)
    axs[0].text(3.4, v["fig6_ethernet"]["base_success_pct"] - 8, "Base", color="#5b8a30", fontsize=8)
    axs[1].text(0.0, v["fig6_ethernet"]["base_throughput"] + 8, "Base 147", color="#5b8a30", fontsize=8)
    fig.tight_layout()
    save_fig(fig, "12_diag_baselines_exact.png")


def diag_hist_exact(v):
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    col = {"RLT": "#f0c419", "Teleop": "#7fb069", "Base": "#d9706f"}
    for nm in ["Base", "Teleop", "RLT"]:
        h = v["fig9_hist_bin_start_pct"][nm]
        ax.bar([a + 4.07 for a, _ in h], [p for _, p in h], width=8.14, color=col[nm], alpha=0.6, ec="#555555", lw=0.4, label=f"{nm} (median {v['fig9_medians'][nm]:.0f})")
        ax.axvline(v["fig9_medians"][nm], color=col[nm], ls="--", lw=2)
    ax.set_xlabel("에피소드 길이 (timestep; 50 Hz로 읽으면 /50 = 초, 본문 참조)"); ax.set_ylabel("비율 (%)")
    ax.set_title("Ethernet 정밀 구간 속도 분포 (논문 Fig. 9, PDF 벡터에서 재구성)", fontsize=10)
    ax.legend(fontsize=9); ax.set_xlim(0, 400)
    fig.tight_layout()
    save_fig(fig, "12_diag_hist_exact.png")


def hist_stats(v):
    out = {}
    for nm, h in v["fig9_hist_bin_start_pct"].items():
        tot = sum(p for _, p in h)
        mean = sum((a + 4.07) * p for a, p in h) / tot
        out[nm] = {"sum_pct": round(tot, 1), "mean_step": round(mean, 1), "min_bin_start": min(a for a, _ in h), "max_bin_start": max(a for a, _ in h)}
    return out


# EXTRA_PARTS is filled by the part-B / part-C blocks appended below
PARTS = {}


# ---------------------------------------------------------------------------
# 5. BASICS diagrams (RL from zero)
# ---------------------------------------------------------------------------
def diag_rl_loop():
    fig, ax = new_ax(11, 5.4, (0, 110), (0, 54))
    box(ax, 8, 28, 30, 18, "에이전트 (agent)\n= 정책 π (policy)\n로봇의 '두뇌'", fc=C_BLUE, fs=11, bold=True)
    box(ax, 70, 28, 32, 18, "환경 (environment)\n= 로봇이 놓인 세계\n(물체, 책상, 물리 법칙)", fc=C_GREEN, fs=11, bold=True)
    arrow(ax, 38, 41, 70, 41, "", lw=2)
    txt(ax, 54, 44.5, "행동 a_t (action)", fs=11, ha="center", bold=True)
    txt(ax, 54, 38, "예: 관절을 +0.03 rad 움직여라", fs=8.5, ha="center", color="#555")
    arrow(ax, 70, 34, 38, 34, "", lw=2, color="#b03030")
    txt(ax, 54, 31.2, "상태 s_{t+1} (state)", fs=11, ha="center", bold=True, color="#b03030")
    arrow(ax, 70, 29.5, 38, 29.5, "", lw=2, color="#b03030", ls="--")
    txt(ax, 54, 26.5, "보상 r_t (reward): 성공 1 / 그 외 0", fs=11, ha="center", bold=True, color="#b03030")
    box(ax, 4, 3, 102, 16, "", fc="#f6f6f6", ec="#aaaaaa", ls="--")
    txt(ax, 6, 16, "이 장의 로봇에 대응시키면 (일: 대응표)", fs=10, bold=True)
    txt(ax, 6, 11.5, "상태 s  = 카메라 영상 + 팔의 관절 값(고유수용 상태) + 지시문      행동 a = 앞으로 움직일 관절 값들(행동 덩어리)", fs=9)
    txt(ax, 6, 7.5, "보상 r  = 에피소드 끝에 사람이 '성공/실패'를 알려 줌 (논문: r_T = 1 또는 0)      에피소드 = 한 번의 시도(시작~성공/실패)", fs=9)
    txt(ax, 54, 51, "강화학습(RL)의 기본 고리: 행동 -> 결과(상태+보상) -> 다음 행동 ...", fs=12, ha="center", bold=True)
    save_fig(fig, "12_diag_rl_loop.png")


def diag_gridworld3():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.0), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axs[0]
    ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
    labels = [("A\n(출발)", 8), ("B\n(중간)", 38), ("G\n(목표)", 68)]
    for t, x in labels:
        fc = C_GREEN if t.startswith("G") else (C_YELLOW if t.startswith("A") else C_BLUE)
        box(ax, x, 26, 22, 18, t, fc=fc, fs=12, bold=True)
    arrow(ax, 30, 38, 38, 38, "", lw=2); arrow(ax, 60, 38, 68, 38, "", lw=2)
    txt(ax, 64, 47, "G에 들어오면 보상 r = +1\n(그 외 모든 이동의 r = 0)", fs=9, ha="center", color="#b03030", bold=True)
    txt(ax, 3, 55, "3-상태 격자 세계 (일): 행동은 '오른쪽(R)' 또는 '제자리(S)'", fs=11, bold=True)
    txt(ax, 3, 51, "γ = 0.9. G는 종점. 가치는 뒤에서부터 손으로 계산한다.", fs=9)
    txt(ax, 3, 19, "최선 정책(항상 R):  Q*(B,R) = 1 + 0.9 x 0 = 1.000 (G에 들어오는 즉시 +1, G는 종점이라 이후 0)     V*(B) = 1", fs=9)
    txt(ax, 3, 14.5, "Q*(B,S) = 0 + 0.9 x V*(B)  = 0.9 x 1     = 0.900          V*(A) = Q*(A,R) = 0 + 0.9 x V*(B) = 0.900", fs=9)
    txt(ax, 3, 10, "Q*(A,S) = 0 + 0.9 x V*(A)  = 0.9 x 0.9   = 0.810          (한 칸 멀수록 x0.9)", fs=9)
    txt(ax, 3, 5, "무작위 정책(R, S 반반): V(B) = 0.5x1 + 0.5x0.9 V(B) -> V(B) = 0.909,   V(A) = 0.5x0.9 V(B) + 0.5x0.9 V(A) -> 0.744", fs=9)
    ax = axs[1]
    ax.axis("off")
    rows = [["상태", "행동", "Q (최선 이후)", "Q (무작위 이후)"],
            ["B", "R (G로)", "1.000", "1.000"],
            ["B", "S (제자리)", "0.900", "0.818"],
            ["A", "R (B로)", "0.900", "0.818"],
            ["A", "S (제자리)", "0.810", "0.669"]]
    tb = ax.table(cellText=rows[1:], colLabels=rows[0], loc="center", cellLoc="center", colWidths=[0.15, 0.3, 0.3, 0.33])
    tb.auto_set_font_size(False); tb.set_fontsize(10); tb.scale(1, 2.2)
    for (r, c), cell in tb.get_celld().items():
        if r == 0:
            cell.set_facecolor(C_GRAY); cell.set_text_props(fontweight="bold")
    ax.set_title("Q(s,a) 표: 같은 상태에서도 행동마다 값이 다르다", fontsize=11)
    fig.tight_layout()
    save_fig(fig, "12_diag_gridworld3.png")


def diag_discount():
    fig, axs = plt.subplots(1, 3, figsize=(14, 3.9))
    ax = axs[0]
    r = [0, 0, 0, 1]
    ax.bar(range(1, 5), r, color=[C_GRAY, C_GRAY, C_GRAY, C_YELLOW], ec=C_DARK)
    ax.set_xticks(range(1, 5)); ax.set_xlabel("시점 t"); ax.set_ylabel("보상 r_t"); ax.set_ylim(0, 1.2)
    ax.set_title("보상은 마지막에만 1 (희소 보상)", fontsize=10)
    ax = axs[1]
    q = [0.9 ** 3, 0.9 ** 2, 0.9, 1.0]
    ax.bar(range(1, 5), q, color=C_BLUE, ec=C_DARK)
    for i, v in enumerate(q):
        ax.text(i + 1, v + 0.02, f"{v:.3f}", ha="center", fontsize=10)
    ax.set_xticks(range(1, 5)); ax.set_xlabel("시점 t"); ax.set_ylabel("Q_t (γ=0.9)"); ax.set_ylim(0, 1.2)
    ax.set_title("뒤에서부터 계산: Q4=1, Q3=0.9, Q2=0.81, Q1=0.729", fontsize=10)
    ax = axs[2]
    k = np.arange(0, 61)
    for g, c in [(0.9, "#c0504d"), (0.99, "#4f81bd"), (0.999, "#7aa84c")]:
        ax.plot(k, g ** k, color=c, lw=2, label=f"γ={g}")
    ax.axvline(25, color="#888", ls=":"); ax.text(25.5, 0.9, "한 chunk(10)씩 25번\n= 250 스텝", fontsize=7.5, color="#555")
    ax.set_xlabel("보상까지의 스텝 수 k"); ax.set_ylabel("γ^k"); ax.legend(fontsize=8)
    ax.set_title("할인율 γ: 먼 미래를 얼마나 깎나", fontsize=10)
    fig.tight_layout()
    save_fig(fig, "12_diag_discount.png")


def diag_pg_vs_value_ac():
    fig, ax = new_ax(14, 5.6, (0, 140), (0, 56))
    cols = [(2, "정책 기울기 (policy gradient)\nactor만"), (50, "가치 기반 (value-based)\ncritic만"), (98, "Actor-Critic\n둘 다 (이 장의 방식)")]
    for x, t in cols:
        box(ax, x, 40, 40, 11, t, fc=C_GRAY, fs=10, bold=True)
    # PG
    box(ax, 6, 22, 14, 9, "정책 π_θ\n(행동을 직접 출력)", fc=C_BLUE, fs=8.5)
    box(ax, 26, 22, 12, 9, "총점 R\n(에피소드 끝)", fc=C_YELLOW, fs=8.5)
    arrow(ax, 20, 26.5, 26, 26.5); txt(ax, 22, 20, "행동 -> 결과", fs=7.5, ha="center")
    txt(ax, 3, 15, "높은 총점을 받은 행동의 확률을 키운다\n+ 간단, 하지만 점수 한 개로 어느 스텝이\n  잘못인지 모름 -> 분산이 크고 데이터를 많이 씀", fs=8.2)
    # value
    box(ax, 54, 22, 15, 9, "Q(s,a) 표/망\n(행동별 점수)", fc=C_PURPLE, fs=8.5)
    box(ax, 75, 22, 12, 9, "행동 =\nargmax_a Q", fc=C_GREEN, fs=8.5)
    arrow(ax, 69, 26.5, 75, 26.5)
    txt(ax, 51, 15, "점수가 가장 높은 행동을 고른다\n+ 이산 행동에 좋음. 관절 값처럼 연속인 행동은\n  argmax를 매번 풀어야 해서 어렵다", fs=8.2)
    # AC
    box(ax, 101, 29, 15, 9, "Actor π_θ\n(행동을 낸다)", fc=C_BLUE, fs=8.5)
    box(ax, 101, 16, 15, 9, "Critic Q_ψ\n(행동을 채점)", fc=C_PURPLE, fs=8.5)
    arrow(ax, 108.5, 29, 108.5, 25, "")
    arrow(ax, 101, 20.5, 101, 33.5, "", rad=-0.8, color="#b03030")
    txt(ax, 118, 33, "critic의 점수가 높아지는 방향으로\nactor를 갱신(critic을 통과한 gradient)", fs=7.8, color="#b03030")
    txt(ax, 97, 6, "매 스텝 critic이 점수를 주므로 학습 신호가 촘촘하고\nreplay buffer를 써서 데이터를 재사용할 수 있다", fs=8.2)
    save_fig(fig, "12_diag_pg_value_actor_critic.png")


def diag_td_error():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axs[0]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 2, 56, "TD 오차(시간차 오차) 손계산 (일)", fs=12, bold=True)
    lines = ["현재 critic 예측:        Q(s,a) = 0.40",
             "방금 받은 보상:          r = 0 (성공 전)",
             "다음 상태의 (목표망) 값: Q'(s',a') = 0.62,   γ = 0.9",
             "TD 목표(target):         y = r + γ Q' = 0 + 0.9 x 0.62 = 0.558",
             "TD 오차:                 δ = y - Q = 0.558 - 0.40 = +0.158",
             "손실:                    L = δ² = 0.025",
             "학습률 0.5의 한 걸음:    Q <- 0.40 + 0.5 x 0.158 = 0.479"]
    for i, l in enumerate(lines):
        txt(ax, 3, 48 - 6.2 * i, l, fs=10, color="#b03030" if i == 4 else C_DARK)
    txt(ax, 3, 3, "해석: 예측이 목표보다 낮다 -> 이 (s,a)는 생각보다 좋다 -> Q를 올린다.", fs=9.5, bold=True)
    ax = axs[1]
    ax.set_xlim(0.3, 0.7); ax.set_ylim(-1, 1); ax.axis("off")
    ax.hlines(0, 0.32, 0.68, color=C_DARK, lw=2)
    for v, lab, c in [(0.40, "현재 Q = 0.40", "#4f81bd"), (0.479, "한 걸음 뒤 0.479", "#7aa84c"), (0.558, "목표 y = 0.558", "#c0504d")]:
        ax.plot([v], [0], "o", ms=12, color=c); ax.text(v, 0.28 if lab[0] != "한" else -0.35, lab, ha="center", fontsize=9.5, color=c)
    ax.annotate("", xy=(0.558, 0.1), xytext=(0.40, 0.1), arrowprops=dict(arrowstyle="<->", color="#b03030", lw=2))
    ax.text(0.479, 0.55, "δ = +0.158", ha="center", fontsize=11, color="#b03030", fontweight="bold")
    ax.set_title("수직선 위에서 본 TD 갱신", fontsize=10)
    fig.tight_layout()
    save_fig(fig, "12_diag_td_error.png")


def diag_target_network():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.3))
    ax = axs[0]
    t = np.arange(0, 3001)
    online = 1 - np.exp(-t / 400.0) + 0.04 * np.sin(t / 60.0)
    tau = 0.005
    tgt = np.zeros_like(online)
    for i in range(1, len(t)):
        tgt[i] = tgt[i - 1] + tau * (online[i - 1] - tgt[i - 1])
    ax.plot(t, online, color="#c0504d", lw=1.4, label="온라인 critic Q_ψ (매 스텝 흔들림)")
    ax.plot(t, tgt, color="#4f81bd", lw=2.4, label="목표망 Q_ψ' (τ=0.005로 천천히 따라감)")
    ax.set_xlabel("gradient step"); ax.set_ylabel("같은 (s,a)에 대한 값"); ax.legend(fontsize=8)
    ax.set_title("목표망: 움직이는 표적을 천천히 움직이게 만든다 (TD3의 τ 값, 곡선은 일)", fontsize=9.5)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 2, 56, "쌍둥이 critic과 최솟값 (일: 숫자 예)", fs=11, bold=True)
    box(ax, 4, 30, 24, 11, "Q1'(s',a') = 0.62", fc=C_PURPLE, fs=10)
    box(ax, 4, 14, 24, 11, "Q2'(s',a') = 0.55", fc=C_PURPLE, fs=10)
    box(ax, 40, 22, 22, 12, "min(·,·)\n= 0.55", fc=C_YELLOW, fs=11, bold=True)
    arrow(ax, 28, 35, 40, 30); arrow(ax, 28, 19, 40, 26)
    box(ax, 72, 22, 26, 12, "목표 y = r + γ·0.55\n(낙관 편향 억제)", fc=C_GREEN, fs=9.5)
    arrow(ax, 62, 28, 72, 28)
    txt(ax, 2, 7, "하나의 critic은 '우연히 높게 틀린 값'을 actor가 이용하게 만든다(과대추정).\n둘 중 낮은 값을 쓰면 낙관을 줄인다. 논문은 앙상블 2개와 최솟값을 쓴다(부록 B).", fs=8.5)
    fig.tight_layout()
    save_fig(fig, "12_diag_target_network.png")


def diag_td3_tricks():
    fig, ax = new_ax(14, 5.2, (0, 140), (0, 52))
    items = [(2, "1) 쌍둥이 critic (Clipped Double Q)", "y = r + γ min(Q1', Q2')", "낙관적 과대추정을 막는다", C_PURPLE),
             (48, "2) 지연된 정책 갱신 (Delayed update)", "critic 2번 갱신 당 actor 1번 (d=2)", "채점자가 먼저 믿을 만해진 뒤 선수를 가르친다", C_BLUE),
             (94, "3) 목표 정책 평활화 (Target smoothing)", "a' = π'(s') + clip(N(0,0.2), -0.5, 0.5)", "뾰족한 Q 봉우리에 과적합하지 않게 한다", C_GREEN)]
    for x, t, f, e, c in items:
        box(ax, x, 36, 44, 11, t, fc=c, fs=9.5, bold=True)
        box(ax, x, 22, 44, 11, f, fc="white", fs=9)
        txt(ax, x + 22, 16, e, fs=8.8, ha="center")
    txt(ax, 70, 50.5, "TD3 (Fujimoto 등, arXiv 1802.09477)의 세 장치. 수치(d=2, σ=0.2, 절단 0.5, τ=0.005)는 TD3 논문의 값.", fs=10, ha="center", bold=True)
    txt(ax, 70, 8, "RL Token 논문이 가져온 것: 쌍둥이 critic(앙상블 2, 최솟값), 목표망, '2:1' 갱신(critic 2번 : actor 1번). 목표 정책 평활화는 논문이 언급하지 않았다(확인 불가).", fs=9, ha="center", color="#b03030")
    save_fig(fig, "12_diag_td3_tricks.png")


def diag_on_off_policy():
    fig, ax = new_ax(14, 5.8, (0, 140), (0, 58))
    txt(ax, 2, 54, "On-policy (예: PPO)", fs=12, bold=True)
    box(ax, 2, 40, 18, 9, "현재 정책 π_k\n로 로봇 실행", fc=C_BLUE, fs=8.5)
    box(ax, 28, 40, 18, 9, "새 데이터\n(한 묶음)", fc=C_YELLOW, fs=8.5)
    box(ax, 54, 40, 18, 9, "π_k -> π_{k+1}\n갱신", fc=C_GREEN, fs=8.5)
    arrow(ax, 20, 44.5, 28, 44.5); arrow(ax, 46, 44.5, 54, 44.5)
    box(ax, 80, 40, 22, 9, "쓴 데이터는 버린다\n(정책이 바뀌었으므로)", fc="#f3c6c6", fs=8.5)
    arrow(ax, 72, 44.5, 80, 44.5)
    txt(ax, 2, 33, "한 번 얻은 시도를 사실상 1번만 쓴다 -> 로봇 시간이 많이 든다", fs=9, color="#b03030")
    txt(ax, 2, 28, "Off-policy (예: TD3, SAC, 이 논문)", fs=12, bold=True)
    box(ax, 2, 14, 18, 9, "어떤 정책이든\n(VLA, RL actor,\n사람 개입)", fc=C_BLUE, fs=8)
    box(ax, 30, 12, 26, 13, "Replay buffer B\n(s, a, r, s') 저장", fc=C_YELLOW, fs=9, bold=True)
    box(ax, 66, 14, 22, 9, "무작위로 뽑아\n여러 번 학습\n(UTD = 5)", fc=C_GREEN, fs=8.5)
    arrow(ax, 20, 18.5, 30, 18.5); arrow(ax, 56, 18.5, 66, 18.5)
    arrow(ax, 66, 13, 56, 13, "", rad=-0.3, color="#888")
    txt(ax, 94, 19, "같은 데이터를 여러 번 재사용\n사람 시연/개입도 같은 버퍼에 섞기", fs=8.5, color="#2f6f2f")
    txt(ax, 2, 6, "toy (일): 새 전이 100개. on-policy는 100개로 갱신 1회. UTD 5의 off-policy는 같은 100개에 갱신 500회(critic 2 : actor 1이면 critic 500, actor 250).", fs=8.8)
    save_fig(fig, "12_diag_on_off_policy.png")


def diag_real_robot_cost():
    fig, axs = plt.subplots(1, 2, figsize=(14, 4.9), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axs[0]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 1, 57, "실제 로봇 RL이 비싼 이유 (강의 메모의 항목 + 논문 p9)", fs=11, bold=True)
    items = [("로봇 가격", "수천만 원 (교수 경험담)", 47), ("놓을 공간", "공간도 비싸다 (교수)", 40), ("사람 감독", "로봇을 지켜봐야 함 = 인건비", 33),
             ("에피소드 시간", "한 번 돌릴 때마다 시간 (슬라이드)", 26), ("실패 뒤 리셋", "떨어뜨린 물건을 사람이 제자리에", 19),
             ("마모", "내구도, 팁 부분 교체 (교수)", 12), ("몇 시간의 연습", "의미 있는 적응에 몇 시간 (슬라이드)", 5)]
    for t, d, y in items:
        box(ax, 1, y - 2.5, 20, 5.2, t, fc=C_ORANGE, fs=9, bold=True)
        txt(ax, 24, y, d, fs=9)
    ax = axs[1]
    labels = ["에피소드\n실행", "리셋\n(가정)", "라벨/대기\n(가정)"]
    run, reset, wait = 5, 10, 5
    ax.bar(["1 에피소드의\n벽시계 시간"], [run], color=C_BLUE, ec=C_DARK, label=f"로봇 실행 {run} s")
    ax.bar(["1 에피소드의\n벽시계 시간"], [reset], bottom=[run], color=C_RED, ec=C_DARK, label=f"사람 리셋 {reset} s (가정)")
    ax.bar(["1 에피소드의\n벽시계 시간"], [wait], bottom=[run + reset], color=C_GRAY, ec=C_DARK, label=f"라벨/점검 {wait} s (가정)")
    ax.set_ylabel("초")
    ax.legend(fontsize=8, loc="upper right")
    ax.set_title("로봇이 움직이는 시간은 전체의 일부 (toy, 일)\n1000 에피소드 x 20 s = 약 5.6 h, 그중 로봇 실행은 1.4 h", fontsize=9.5)
    ax.set_ylim(0, 28)
    fig.tight_layout()
    save_fig(fig, "12_diag_real_robot_cost.png")


def diag_il_vs_rl():
    fig, axs = plt.subplots(1, 2, figsize=(14, 4.8), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 56)
    txt(ax, 1, 53, "모방 학습 (imitation learning, 예: BC)", fs=11, bold=True)
    box(ax, 2, 34, 18, 11, "사람이 원격조종\n(시연)", fc=C_GREEN, fs=9)
    box(ax, 28, 34, 22, 11, "(관측, 행동) 쌍\n데이터셋", fc=C_YELLOW, fs=9)
    box(ax, 58, 34, 22, 11, "지도학습:\n정책 행동 ≈ 시연 행동", fc=C_BLUE, fs=9)
    arrow(ax, 20, 39.5, 28, 39.5); arrow(ax, 50, 39.5, 58, 39.5)
    txt(ax, 82, 39.5, "신호: '이렇게 해'\n상한 = 시연의 질/속도", fs=8.8, color="#b03030")
    txt(ax, 1, 25, "강화학습 (reinforcement learning)", fs=11, bold=True)
    box(ax, 2, 6, 18, 11, "정책이 직접\n시도", fc=C_BLUE, fs=9)
    box(ax, 28, 6, 22, 11, "결과 점수(보상)\n성공 1 / 실패 0", fc=C_YELLOW, fs=9)
    box(ax, 58, 6, 22, 11, "점수가 높은 행동\n쪽으로 갱신", fc=C_GREEN, fs=9)
    arrow(ax, 20, 11.5, 28, 11.5); arrow(ax, 50, 11.5, 58, 11.5)
    txt(ax, 82, 11.5, "신호: '이 결과는 좋았다'\n시연에 없던 전략도 가능", fs=8.8, color="#2f6f2f")
    ax = axs[1]
    names = ["기본 VLA\n(모방)", "사람 시연\n(teleop)", "RLT\n(RL 후)"]
    med = [228, 146, 66]
    ax.bar(names, med, color=["#d9706f", "#7fb069", "#f0c419"], ec=C_DARK)
    for i, v in enumerate(med):
        ax.text(i, v + 5, str(v), ha="center", fontsize=11, fontweight="bold")
    ax.set_ylabel("Ethernet 정밀 구간 에피소드 길이의 중앙값 (timestep)")
    ax.set_title("논문 Fig. 9: 작을수록 빠름. RL은 사람 시연도 넘어섰다", fontsize=9.5)
    ax.set_ylim(0, 260)
    fig.tight_layout()
    save_fig(fig, "12_diag_il_vs_rl.png")


def diag_base_then_rl():
    fig, ax = new_ax(15, 5.6, (0, 150), (0, 56))
    st = [(2, "1. 사전학습\n웹 + 로봇 데이터\n(일반 VLA)", C_GRAY, "11장"),
          (32, "2. 과제 시연으로 미세조정\n+ RL token 학습\n(시연 1~10시간)", C_BLUE, "모방 (offline)"),
          (66, "3. VLA와 RL token 동결\n작은 actor/critic을 온라인 RL\n(400~1000 에피소드)", C_YELLOW, "RL (online)"),
          (110, "4. 개선된 정책\n정밀 구간 속도 최대 3x,\n성공률 상승", C_GREEN, "결과")]
    for x, t, c, tag in st:
        box(ax, x, 22, 29 if x < 100 else 36, 20, t, fc=c, fs=9.2, bold=True)
        txt(ax, x + 1, 46, tag, fs=9, color="#555", bold=True)
    arrow(ax, 31, 32, 32, 32); arrow(ax, 61, 32, 66, 32); arrow(ax, 95, 32, 110, 32)
    ax.annotate("", xy=(75, 18), xytext=(75, 6), arrowprops=dict(arrowstyle="<->", color="#b03030", lw=2))
    txt(ax, 78, 12, "사람: 성공/실패 라벨, 개입, 핸드오버, 리셋 (human-in-the-loop)", fs=9.2, color="#b03030")
    txt(ax, 2, 12, "offline-to-online RL의 모양 (일): 먼저 데이터로 시작점을 만들고,\n그 위에서 실제 로봇으로 이어서 학습한다.", fs=9)
    save_fig(fig, "12_diag_base_then_rl.png")


def diag_hil_serl_vs_rlt():
    fig, ax = new_ax(14, 6.4, (0, 140), (0, 64))
    txt(ax, 1, 61, "HIL-SERL (Luo 등, arXiv 2410.21845)  대  RL Token", fs=12, bold=True)
    hdr = ["", "HIL-SERL", "RL Token (RLT)"]
    rows = [("정책 입력(상태)", "작은 ResNet-10 인코더 위에서 처음부터 학습", "VLA에서 뽑은 RL token(1x2048) + 고유수용"),
            ("정책 크기", "작은 MLP (256x256 등)", "작은 MLP actor/critic (은닉 256, 2층)"),
            ("행동 단위", "한 스텝 (원 논문 10 Hz)", "행동 덩어리 C=10 (50 Hz)"),
            ("시작점", "시연 20~30개 (RLPD 버퍼)", "미세조정된 VLA가 낸 참조 행동 덩어리 a~"),
            ("보상", "성공 판별 classifier (ResNet-10, 정확도 95% 이상)", "사람이 에피소드 끝에 성공/실패 라벨"),
            ("사람 개입", "초반에 많이, 점차 줄임", "선택적 개입 + 핸드오버 시점 선택"),
            ("본 논문에서의 결과", "Ethernet에서 학습 실패(0%)", "성공 유지 + 처리량 약 2.7배")]
    colx = [1, 30, 85]
    for j, h in enumerate(hdr):
        if h:
            box(ax, colx[j] - 0.5, 53, 52 if j else 28, 6, h, fc=C_YELLOW if j == 2 else C_BLUE, fs=10.5, bold=True)
    for i, (a, b, c) in enumerate(rows):
        y = 46 - 6.6 * i
        txt(ax, colx[0], y, a, fs=9.3, bold=True)
        txt(ax, colx[1], y, b, fs=8.8)
        txt(ax, colx[2], y, c, fs=8.8)
    save_fig(fig, "12_diag_hil_serl_vs_rlt.png")


def diag_param_scale():
    fig, axs = plt.subplots(1, 2, figsize=(13.5, 4.6))
    ax = axs[0]
    names = ["VLA 전체\n(SigLIP 0.4B + Gemma 4B\n+ action expert 0.86B)", "RLT의 actor + critic 2개\n(작은 MLP, 일 계산)", "actor만"]
    vals = [5.26e9, 1.94e6, 0.67e6]
    ax.bar(names, vals, color=[C_RED, C_YELLOW, C_GREEN], ec=C_DARK)
    ax.set_yscale("log"); ax.set_ylabel("파라미터 수 (로그 눈금)")
    for i, v in enumerate(vals):
        ax.text(i, v * 1.4, f"{v:,.0f}", ha="center", fontsize=9)
    ax.set_ylim(1e5, 3e10)
    ax.set_title("온라인 RL이 갱신하는 크기: 약 2,700배 차이 (일: p=28 가정)", fontsize=9.5)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 2, 56, "상태 표현의 크기 (일: N=768 가정)", fs=11, bold=True)
    box(ax, 4, 30, 90, 14, "VLA 마지막 층 임베딩 z_{1:M}\nM x 2048 = 768 x 2048 = 1,572,864개 숫자", fc=C_RED, fs=10)
    box(ax, 4, 10, 18, 14, "RL token\n1 x 2048\n= 2,048개", fc=C_YELLOW, fs=10, bold=True)
    txt(ax, 26, 17, "<- 768배 압축. 논문은 토큰 수 M(=N)을 밝히지 않았다(확인 불가).\n    이 숫자는 크기 감각용 가정이다.", fs=9)
    fig.tight_layout()
    save_fig(fig, "12_diag_param_scale.png")


def diag_residual_vs_rlt():
    fig, ax = new_ax(15, 6.6, (0, 150), (0, 66))
    txt(ax, 1, 63, "VLA를 얼린 채 '작은 정책'으로 고치는 세 가지 방법", fs=12, bold=True)
    cols = [(1, "① 잔차 (Policy Decorator, PLD)", C_BLUE), (52, "② 잠재 노이즈 조종 (DSRL)", C_PURPLE), (103, "③ 참조 행동을 입력받아 편집 (RLT)", C_YELLOW)]
    for x, t, c in cols:
        box(ax, x, 53, 46, 7, t, fc=c, fs=10, bold=True)
    # 1
    box(ax, 4, 38, 16, 8, "VLA\n행동 a~", fc=C_GRAY, fs=9)
    box(ax, 4, 24, 16, 8, "작은 정책\n잔차 Δ", fc=C_GREEN, fs=9)
    box(ax, 28, 31, 18, 9, "a = a~ + k·Δ\n(k = 손으로 정한 배율)", fc="white", fs=8.5)
    arrow(ax, 20, 42, 28, 37); arrow(ax, 20, 28, 28, 34)
    txt(ax, 2, 15, "정책이 VLA 출력에 더할 '보정량'만 학습.\n한 스텝 단위(PLD)라 긴 지평 문제가 남고\n배율 k를 사람이 정해야 한다.", fs=8.3)
    # 2
    box(ax, 55, 38, 16, 8, "정책 π_w\n(노이즈 w 선택)", fc=C_GREEN, fs=9)
    box(ax, 78, 38, 18, 8, "동결 VLA\n(노이즈 -> 행동)", fc=C_GRAY, fs=9)
    arrow(ax, 71, 42, 78, 42)
    txt(ax, 55, 30, "행동은 항상 'VLA가 만들 수 있는 것' 안에 있다\n-> 안정적이지만 개선 여지가 작다(논문 Q2)", fs=8.3)
    txt(ax, 55, 20, "논문의 DSRL 구현: (1,32) 잠재 행동을\n50번 반복해 VLA의 노이즈 입력에 넣음(부록 C)", fs=8.3)
    # 3
    box(ax, 106, 38, 16, 8, "VLA 참조\n행동 a~ (140)", fc=C_GRAY, fs=9)
    box(ax, 106, 26, 16, 8, "RL token +\n고유수용 x", fc=C_GRAY, fs=9)
    box(ax, 129, 31, 18, 10, "Actor μ(x, a~)\n-> a (140)", fc=C_GREEN, fs=9, bold=True)
    arrow(ax, 122, 42, 129, 38); arrow(ax, 122, 30, 129, 34)
    txt(ax, 103, 17, "a~는 입력이자 정규화 대상 (식 4, 5).\n행동 덩어리 단위, 배율 없음.\n입력에서 a~를 빼면(pass-through 제거) 학습이 느려지고\n초기 탐색이 흔들린다(논문 Q3).", fs=8.3)
    save_fig(fig, "12_diag_residual_vs_rlt.png")


def diag_vla_refresher():
    fig, ax = new_ax(15, 6, (0, 150), (0, 60))
    txt(ax, 1, 57, "VLA 복습 (자세한 내용은 11장): 관측 + 지시 -> 행동 덩어리", fs=12, bold=True)
    box(ax, 2, 30, 24, 16, "관측 (observation)\n카메라 3~4대 영상\n+ 팔 관절 값(고유수용)", fc=C_GREEN, fs=9)
    box(ax, 2, 10, 24, 12, "지시 (instruction)\n\"insert screw\"", fc="#f7d6d6", fs=9)
    box(ax, 36, 18, 40, 28, "VLA  (π0.6)\nVLM 본체: SigLIP 0.4B + Gemma 4B\n(영상+글 토큰을 한 줄로 읽음)\n+ action expert 0.86B\n(flow matching: 노이즈 -> 행동)", fc=C_BLUE, fs=9.5, bold=True)
    arrow(ax, 26, 38, 36, 34); arrow(ax, 26, 16, 36, 26)
    box(ax, 86, 30, 62, 14, "", fc="white")
    for i in range(10):
        box(ax, 88 + i * 5.9, 32, 5.2, 10, "", fc=C_GREEN, fs=6)
    txt(ax, 117, 47.5, "행동 덩어리 (action chunk): H = 50 스텝 = 1초 (한 스텝 20 ms, 50 Hz)", fs=9.5, ha="center", bold=True)
    txt(ax, 117, 27, "(그림은 10칸만. 실제는 50칸, 한 칸 = 14개 숫자: 양팔 관절 목표 등)", fs=8.5, ha="center")
    arrow(ax, 76, 37, 86, 37)
    box(ax, 86, 12, 22, 12, "실제 실행:\n앞 약 20스텝만", fc=C_YELLOW, fs=9)
    box(ax, 114, 12, 34, 12, "새 관측으로 다시 계획\n(open-loop 실행 뒤 재계획)", fc=C_GRAY, fs=9)
    arrow(ax, 108, 18, 114, 18)
    txt(ax, 2, 3, "모방 학습으로 만든 기본 정책: 사람 시연을 따라 하도록 학습. RL Token 논문은 이 VLA를 '기본 정책(base policy)'으로 쓴다.", fs=9)
    save_fig(fig, "12_diag_vla_refresher.png")


BASICS = [diag_rl_loop, diag_gridworld3, diag_discount, diag_pg_vs_value_ac, diag_td_error, diag_target_network, diag_td3_tricks,
          diag_on_off_policy, diag_real_robot_cost, diag_il_vs_rl, diag_base_then_rl, diag_hil_serl_vs_rlt, diag_param_scale,
          diag_residual_vs_rlt, diag_vla_refresher]
PARTS["basics"] = BASICS


def _run_list(fns):
    for f in fns:
        try:
            f()
        except Exception as e:  # keep going so one bad figure does not stop the rest
            import traceback
            print("FAILED", f.__name__, e)
            traceback.print_exc()


# ---------------------------------------------------------------------------
# 6. METHOD diagrams (RL token, actor/critic, training loop, results)
# ---------------------------------------------------------------------------
def diag_chunk_timeline():
    fig, ax = plt.subplots(figsize=(14, 4.6))
    ax.set_xlim(0, 52); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(0, 9.3, "시간축: 제어 스텝 (한 스텝 = 20 ms, 50 Hz). 50 스텝 = 1초", fontsize=10, fontweight="bold")
    # VLA chunk
    ax.add_patch(Rectangle((0, 7), 50, 1.3, fc=C_BLUE, ec=C_DARK)); ax.text(25, 7.65, "VLA 행동 덩어리  H = 50 (1초)  = 50 x 14 = 700개 숫자", ha="center", va="center", fontsize=9)
    ax.add_patch(Rectangle((0, 7), 20, 1.3, fc=C_YELLOW, ec=C_DARK, alpha=0.8)); ax.text(10, 6.5, "실제 실행: 앞 약 20 스텝 후 재계획 (논문 III절)", ha="center", fontsize=8.5)
    # RL chunks
    for i in range(5):
        ax.add_patch(Rectangle((i * 10, 4.4), 10, 1.3, fc=C_GREEN if i % 2 == 0 else "#cfe6c4", ec=C_DARK))
        ax.text(i * 10 + 5, 5.05, f"RL chunk {i + 1}\nC = 10 (0.2초)", ha="center", va="center", fontsize=7.8)
    ax.text(0, 3.75, "RL actor/critic은 C=10 스텝(= 10 x 14 = 140개 숫자)을 한 단위로 결정한다. 5개 chunk = 1초", fontsize=8.5)
    # stride
    for k in range(6):
        y = 2.9 - 0.42 * k
        ax.add_patch(Rectangle((2 * k, y), 10, 0.32, fc=C_ORANGE, ec=C_DARK, lw=0.6))
        ax.text(2 * k + 10.4, y + 0.16, f"전이 {k + 1}: 시작 스텝 {2 * k}", fontsize=7, va="center")
    ax.text(30, 2.2, "stride 2로 저장: 한 번의 실행에서\n겹치는 전이를 여러 개 만든다.\n1초(50스텝)당 약 25개 RL 샘플\n(논문 부록 B)", fontsize=8.5, va="center",
            bbox=dict(fc="#fff7e0", ec="#cca", boxstyle="round"))
    ax.set_xticks([0, 10, 20, 30, 40, 50]); ax.axis("on")
    for sp in ["top", "right", "left"]:
        ax.spines[sp].set_visible(False)
    ax.set_yticks([]); ax.set_xlabel("스텝")
    save_fig(fig, "12_diag_chunk_timeline.png")


def diag_credit_chain():
    fig, axs = plt.subplots(1, 2, figsize=(13.5, 4.3))
    ax = axs[0]
    L = [250, 1000]
    x = np.arange(2)
    ax.bar(x - 0.2, L, 0.4, color=C_RED, ec=C_DARK, label="한 스텝씩 (C=1)")
    ax.bar(x + 0.2, [l // 10 for l in L], 0.4, color=C_GREEN, ec=C_DARK, label="chunk 단위 (C=10)")
    for i, l in enumerate(L):
        ax.text(i - 0.2, l + 15, str(l), ha="center", fontsize=10); ax.text(i + 0.2, l // 10 + 15, str(l // 10), ha="center", fontsize=10)
    ax.set_xticks(x); ax.set_xticklabels(["critical phase 5초\n(250 스텝)", "critical phase 20초\n(1000 스텝)"])
    ax.set_ylabel("성공 보상이 구간 시작의 Q에 닿기까지\n필요한 TD 백업 횟수 (일: 계산)"); ax.legend(fontsize=9)
    ax.set_title("TD 백업의 연쇄 길이: 10배 짧아진다", fontsize=10.5)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 2, 56, "왜 짧은 연쇄가 중요한가 (일)", fs=11, bold=True)
    s = ["보상은 구간 끝에서만 1. 처음엔 모든 Q ≈ 0이다.",
         "TD 갱신 한 번은 '바로 다음' Q 값 하나에서 정보를 가져온다.",
         "-> 신호가 시작점까지 가려면 연쇄 길이만큼 갱신이 쌓여야 한다.",
         "-> 250스텝이면 250번의 '전달', chunk면 25번.",
         "",
         "HIL-SERL/PLD(한 스텝 방식)가 Ethernet에서 학습에 실패한",
         "이유로 논문이 든 것이 바로 이 긴 신용 할당이다 (Q2).",
         "",
         "주의: gamma 값은 논문에 없다. 위 횟수는 gamma와 무관한 '길이' 계산."]
    for i, l in enumerate(s):
        txt(ax, 2, 49 - 5.2 * i, l, fs=9.3)
    fig.tight_layout()
    save_fig(fig, "12_diag_credit_chain.png")


def diag_rltoken_blocks():
    fig, ax = new_ax(15.5, 9.2, (0, 155), (0, 92))
    # inputs
    box(ax, 2, 3, 30, 9, "카메라 3대 영상\n(손목 2 + 베이스 1)", fc=C_GREEN, fs=9)
    box(ax, 36, 3, 22, 9, "지시문 (과제마다 고정)\n\"insert screw\" 등", fc="#f7d6d6", fs=8.5)
    box(ax, 2, 17, 56, 17, "동결 VLA (π0.6)   [동결]\nSigLIP 0.4B + Gemma 4B  (영상+글 토큰 -> Transformer)", fc=C_BLUE, fs=10, bold=True)
    arrow(ax, 17, 12, 17, 17); arrow(ax, 47, 12, 47, 17)
    # action expert
    box(ax, 66, 17, 34, 17, "action expert 0.86B   [동결]\nflow matching\n노이즈 -> 행동", fc=C_GREEN, fs=9.5, bold=True)
    arrow(ax, 58, 25.5, 66, 25.5, "VLM 토큰", fs=7.5)
    box(ax, 66, 3, 34, 8, "노이즈 (50 x 14)", fc=C_GRAY, fs=8.5)
    arrow(ax, 83, 11, 83, 17)
    box(ax, 108, 17, 42, 17, "참조 행동 덩어리 ã\nH x 14 = 50 x 14 = 700\n(RL은 앞 C=10 -> 10 x 14 = 140)", fc=C_YELLOW, fs=9.5, bold=True)
    arrow(ax, 100, 25.5, 108, 25.5)
    # final-layer tokens
    box(ax, 2, 41, 56, 9, "마지막 층 토큰 임베딩  z_{1:M}  :  M x 2048  (M은 논문에 없음)", fc="white", fs=10, bold=True)
    arrow(ax, 30, 34, 30, 41, "마지막 층 출력", fs=8, tdx=10)
    # encoder
    box(ax, 2, 56, 56, 9, "인코더 입력:  [ z_1, ..., z_M, e_rl ]  =  (M+1) x 2048", fc="#eef5fb", fs=9.5)
    box(ax, 2, 69, 56, 8, "인코더 Transformer g_φ   [학습: Stage 1]", fc=C_PURPLE, fs=10, bold=True)
    arrow(ax, 30, 50, 30, 56); arrow(ax, 30, 65, 30, 69)
    box(ax, 62, 56, 30, 9, "학습되는 e_rl = e_φ(<rl>)\n1 x 2048", fc=C_ORANGE, fs=9)
    arrow(ax, 62, 60.5, 58, 60.5)
    box(ax, 2, 80, 56, 8, "출력의 (M+1)번째 위치 = RL token  z_rl   (1 x 2048)", fc=C_YELLOW, fs=10.5, bold=True)
    arrow(ax, 30, 77, 30, 80)
    # decoder
    box(ax, 66, 69, 40, 8, "디코더 Transformer d_φ + 선형층 h_φ  [학습]", fc=C_PURPLE, fs=9.5, bold=True)
    box(ax, 66, 80, 40, 8, "입력: [ z_rl, sg(z_1), ..., sg(z_{M-1}) ]  (teacher forcing)", fc="#eef5fb", fs=8.8)
    arrow(ax, 58, 84, 66, 84)
    arrow(ax, 86, 80, 86, 77)
    box(ax, 110, 69, 42, 8, "출력: ẑ_1 ... ẑ_M  (M x 2048)", fc="white", fs=9.5)
    arrow(ax, 106, 73, 110, 73)
    box(ax, 110, 80, 42, 8, "손실 L_ro = Σ_i || ẑ_i - sg(z_i) ||²", fc="#fde9e9", fs=10, bold=True)
    arrow(ax, 131, 77, 131, 80)
    txt(ax, 62, 53.2, "정지 기울기 sg: 손실이 VLA로 역전파되지 않는다 (VLA는 L_ro에 대해 동결)", fs=8.5, color="#b03030")
    # stage 2 outputs
    box(ax, 66, 41, 40, 9, "Stage 2: z_rl + 고유수용 s^p -> 상태 x", fc=C_YELLOW, fs=9.5)
    box(ax, 110, 41, 42, 9, "actor/critic (작은 MLP)  [학습: Stage 2]", fc=C_GREEN, fs=9.5, bold=True)
    arrow(ax, 106, 45.5, 110, 45.5)
    arrow(ax, 130, 34, 130, 41, "ã", fs=9, tdx=2)
    txt(ax, 2, 90.5, "RL token 추출 (Stage 1) 과 사용 (Stage 2) 의 블록 구성 (일: 직접 그린 도식, 논문 Fig. 2 + 식 1, 2)", fs=11, bold=True)
    save_fig(fig, "12_diag_rltoken_blocks.png")


def diag_rltoken_toy():
    fig, axs = plt.subplots(1, 2, figsize=(14.5, 5.0), gridspec_kw={"width_ratios": [1, 1.15]})
    z = np.array([[1.0, 0.0], [0.8, 0.2], [0.0, 1.0], [0.1, 0.9]])
    w = np.array([0.40, 0.30, 0.15, 0.15])
    zrl = (w[:, None] * z).sum(0)
    ax = axs[0]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 1, 57, "토이 (일): 토큰 4개, 폭 2로 줄인 읽기(readout)", fs=11, bold=True)
    for i in range(4):
        box(ax, 3, 42 - 9.5 * i, 22, 7, f"z_{i + 1} = ({z[i, 0]:.1f}, {z[i, 1]:.1f})", fc=C_BLUE, fs=9)
        arrow(ax, 25, 45.5 - 9.5 * i, 48, 24, "", lw=0.9 + 4 * w[i], color="#8a8a8a")
        txt(ax, 29, 44.5 - 9.5 * i, f"주의 {w[i]:.2f}", fs=8, color="#555")
    box(ax, 48, 16, 28, 13, "e_rl 위치의 출력\nz_rl = Σ w_i z_i\n= (%.3f, %.3f)" % tuple(zrl), fc=C_YELLOW, fs=9.5, bold=True)
    txt(ax, 3, 6, "e_rl은 입력과 무관한 학습 상수. self-attention으로 모든 토큰을 읽어 와\n그 자리의 출력이 요약이 된다. (진짜 인코더는 여러 층/헤드, 이건 단순화한 비유)", fs=8.3)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 1, 57, "디코더가 z_rl + 정답 앞부분으로 i번째 임베딩을 맞힌다 (토이, 일)", fs=10.5, bold=True)
    pred = []
    for i in range(4):
        if i == 0:
            p = zrl.copy()
        else:
            p = 0.5 * z[i - 1] + 0.5 * zrl
        pred.append(p)
    pred = np.array(pred)
    err = ((pred - z) ** 2).sum(1)
    hdr = ["i", "디코더 입력", "예측 ẑ_i", "정답 z_i", "제곱 오차"]
    xs = [2, 9, 40, 62, 84]
    for x, h in zip(xs, hdr):
        txt(ax, x, 50, h, fs=9, bold=True)
    ins = ["[z_rl]", "[z_rl, z1]", "[z_rl, z1, z2]", "[z_rl, z1, z2, z3]"]
    for i in range(4):
        y = 42 - 7.5 * i
        txt(ax, xs[0], y, str(i + 1), fs=9); txt(ax, xs[1], y, ins[i], fs=8.5)
        txt(ax, xs[2], y, "(%.2f, %.2f)" % tuple(pred[i]), fs=9); txt(ax, xs[3], y, "(%.1f, %.1f)" % tuple(z[i]), fs=9)
        txt(ax, xs[4], y, "%.3f" % err[i], fs=9, color="#b03030")
    txt(ax, 2, 10, "L_ro = Σ 제곱 오차 = %.3f  (이 값을 줄이도록 g_φ, d_φ, h_φ, e_rl 갱신)" % err.sum(), fs=9.5, bold=True)
    txt(ax, 2, 4, "i=1은 RL token만으로 맞혀야 한다. i>=2는 정답 앞부분도 보므로 RL token에 대한 의존이 줄 수 있다 (일, 논문 논의 없음).", fs=8.3)
    fig.tight_layout()
    save_fig(fig, "12_diag_rltoken_toy.png")


def diag_enc_dec_masks():
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.9), gridspec_kw={"width_ratios": [1.1, 1, 1]})
    ax = axs[0]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 1, 57, "토큰 배치 (M=4로 줄여 그림)", fs=11, bold=True)
    txt(ax, 1, 50, "인코더 입력 (길이 M+1 = 5)", fs=9, bold=True)
    labs = ["z1", "z2", "z3", "z4", "e_rl"]
    for i, l in enumerate(labs):
        box(ax, 1 + i * 11, 43, 10, 5.5, l, fc=C_YELLOW if l == "e_rl" else C_BLUE, fs=9, r=0.3)
    txt(ax, 1, 38, "-> 출력 5개 중 마지막(5번째) 위치 = RL token z_rl", fs=8.5, color="#b03030")
    txt(ax, 1, 30, "디코더 입력 (teacher forcing, 길이 M = 4)", fs=9, bold=True)
    labs2 = ["z_rl", "sg(z1)", "sg(z2)", "sg(z3)"]
    for i, l in enumerate(labs2):
        box(ax, 1 + i * 14, 23, 13, 5.5, l, fc=C_YELLOW if i == 0 else C_BLUE, fs=8.5, r=0.3)
    txt(ax, 1, 19, "디코더 출력 위치 i가 맞힐 정답", fs=8.5)
    for i, l in enumerate(["z1", "z2", "z3", "z4"]):
        box(ax, 1 + i * 14, 12, 13, 5.5, l, fc="#fde9e9", fs=9, r=0.3)
    txt(ax, 1, 6, "(입력이 한 칸 밀려 있다: 첫 입력이 RL token이므로)", fs=8.3)
    ax = axs[1]
    n = 5
    m1 = np.ones((n, n))
    ax.imshow(m1, cmap="Greens", vmin=0, vmax=1.5)
    ax.set_xticks(range(n)); ax.set_yticks(range(n)); ax.set_xticklabels(labs, fontsize=8); ax.set_yticklabels(labs, fontsize=8)
    ax.set_xlabel("읽히는 쪽 (key)"); ax.set_ylabel("읽는 쪽 (query)")
    ax.set_title("인코더: 양방향(전부 서로 보임)\n(추정: 논문이 마스크를 명시하지 않음)", fontsize=9)
    ax = axs[2]
    n = 4
    m2 = np.tril(np.ones((n, n)))
    ax.imshow(m2, cmap="Blues", vmin=0, vmax=1.5)
    ax.set_xticks(range(n)); ax.set_yticks(range(n)); ax.set_xticklabels(labs2, fontsize=8); ax.set_yticklabels(labs2, fontsize=8)
    ax.set_xlabel("읽히는 쪽 (key)"); ax.set_ylabel("읽는 쪽 (query)")
    ax.set_title("디코더: 인과(causal) 마스크\n(추정: '자기회귀' 복원이므로)", fontsize=9)
    fig.tight_layout()
    save_fig(fig, "12_diag_enc_dec_masks.png")


def diag_stage2_blocks():
    fig, ax = new_ax(15, 7.4, (0, 150), (0, 74))
    txt(ax, 1, 71, "Stage 2: 작은 actor와 critic이 보는 것 / 내는 것 (논문 식 3-5, 부록 B; 모양은 일)", fs=11.5, bold=True)
    box(ax, 2, 50, 30, 11, "RL token z_rl\n(2048)", fc=C_YELLOW, fs=9.5)
    box(ax, 2, 34, 30, 11, "고유수용 s^p (p차원)\n관절 위치/속도 또는 EE pose\n(p는 논문에 없음)", fc=C_GREEN, fs=8.2)
    box(ax, 40, 41, 20, 12, "상태 x = [z_rl ; s^p]\n(2048 + p)", fc="white", fs=9.5, bold=True)
    arrow(ax, 32, 55, 40, 49); arrow(ax, 32, 39.5, 40, 45)
    box(ax, 2, 12, 30, 12, "VLA 참조 ã_{1:C}\n10 x 14 = 140\n(학습 중 50% 0으로 가림)", fc=C_ORANGE, fs=8.8)
    # actor
    box(ax, 72, 46, 34, 16, "Actor π_θ  [MLP 은닉 256, 2층]\n입력: x, ã (2048+p+140)\n출력: 평균 μ (140)\na ~ N(μ, σ² I), σ 작은 고정값", fc=C_BLUE, fs=9, bold=True)
    arrow(ax, 60, 49, 72, 54); arrow(ax, 32, 18, 72, 48, "", rad=-0.15)
    box(ax, 112, 46, 34, 16, "행동 덩어리 a_{1:C}\n(140) -> 로봇 실행\n(50 Hz에서 0.2초)", fc=C_GREEN, fs=9.5, bold=True)
    arrow(ax, 106, 54, 112, 54)
    # critic
    box(ax, 72, 16, 34, 18, "Critic Q_ψ x 2 (앙상블)  [MLP 은닉 256, 2층]\n입력: x, a_{1:C} (2048+p+140)\n출력: 스칼라 Q\n목표에는 두 값 중 최솟값", fc=C_PURPLE, fs=9, bold=True)
    arrow(ax, 60, 43, 72, 28, "", rad=0.1); arrow(ax, 129, 46, 106, 30, "a", fs=9, rad=-0.2)
    box(ax, 112, 16, 34, 18, "TD 목표 Q̂ = Σ γ^{t'-1} r_{t'}\n + γ^C Q_ψ'(x', a')\n(목표망 ψ', a' ~ π_θ)", fc="white", fs=9)
    arrow(ax, 112, 25, 106, 25)
    txt(ax, 2, 5, "학습: critic은 L_Q = (Q̂ - Q_ψ)² 로, actor는 L_π = -Q_ψ(x, a) + β||a - ã||² 로 갱신(critic 2번 : actor 1번, UTD 5). 동결: VLA, RL token 인코더.", fs=9)
    txt(ax, 2, 0.5, "작은 MLP라서 한 번의 갱신이 가볍고, 입력의 대부분(2048개)이 이미 '요약된' RL token이라 적은 데이터로도 학습이 가능하다는 것이 설계의 요점.", fs=9, color="#b03030")
    save_fig(fig, "12_diag_stage2_blocks.png")


def diag_actor_edit_toy():
    fig, axs = plt.subplots(1, 2, figsize=(14, 4.6), gridspec_kw={"width_ratios": [1.3, 1]})
    t = np.arange(10)
    ref1 = np.linspace(0.20, 0.50, 10)
    ref2 = np.linspace(-0.10, -0.40, 10)
    d1 = 0.03 * np.sin(np.linspace(0, np.pi, 10)); d2 = -0.02 * np.sin(np.linspace(0, np.pi, 10))
    ax = axs[0]
    ax.plot(t, ref1, "o--", color="#4f81bd", label="참조 ã (관절 1)"); ax.plot(t, ref1 + d1, "o-", color="#c0504d", label="actor 평균 μ (관절 1)")
    ax.plot(t, ref2, "s--", color="#7aa84c", label="참조 ã (관절 2)"); ax.plot(t, ref2 + d2, "s-", color="#e6a000", label="actor 평균 μ (관절 2)")
    ax.set_xlabel("chunk 안의 스텝 (C = 10)"); ax.set_ylabel("행동 값 (정규화된 관절 목표, 일)")
    ax.legend(fontsize=8, ncol=2); ax.set_title("'국소 행동 편집': actor는 참조를 크게 바꾸지 않고 조금 고친다", fontsize=10)
    sq = (d1 ** 2).sum() + (d2 ** 2).sum()
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 1, 56, "편집량 계산 (일)", fs=11, bold=True)
    txt(ax, 1, 48, "두 관절 x 10스텝 (실제는 14관절 x 10스텝 = 140)", fs=9)
    txt(ax, 1, 41, "최대 편집: 관절1 +%.3f, 관절2 %.3f" % (d1.max(), d2.min()), fs=9)
    txt(ax, 1, 34, "||a - ã||² = Σ (편집량)² = %.4f" % sq, fs=10, bold=True, color="#b03030")
    txt(ax, 1, 25, "β = 0.5이면 벌점 = 0.5 x %.4f = %.4f" % (sq, 0.5 * sq), fs=9)
    txt(ax, 1, 17, "critic이 Q를 이보다 더 올려 준다면 편집이 이득.\n아니면 참조로 돌아간다. (β, σ 값은 논문에 없다)", fs=8.8)
    fig.tight_layout()
    save_fig(fig, "12_diag_actor_edit_toy.png")


def diag_beta_tradeoff():
    fig, axs = plt.subplots(1, 2, figsize=(14, 4.5))
    a = np.linspace(0, 1.6, 400)
    ref = 0.5
    Q = 0.6 - (a - 0.8) ** 2
    ax = axs[0]
    for beta, c in [(0, "#c0504d"), (0.1, "#e6a000"), (0.5, "#4f81bd"), (2, "#7aa84c")]:
        L = -Q + beta * (a - ref) ** 2
        astar = (0.8 + beta * ref) / (1 + beta)
        ax.plot(a, L, color=c, lw=2, label=f"β={beta}: 최적 a* = {astar:.3f}")
        ax.plot([astar], [-(0.6 - (astar - 0.8) ** 2) + beta * (astar - ref) ** 2], "o", color=c)
    ax.axvline(ref, color="#888", ls=":"); ax.text(ref - 0.02, 0.97, "VLA 참조 ã = 0.5", fontsize=8, rotation=90, va="top", ha="right", color="#555", transform=ax.get_xaxis_transform())
    ax.axvline(0.8, color="#bbb", ls=":"); ax.text(0.82, 0.97, "critic이 가장 높게 보는 a = 0.8", fontsize=8, rotation=90, va="top", ha="left", color="#555", transform=ax.get_xaxis_transform())
    ax.set_xlabel("행동 a (1차원 토이)"); ax.set_ylabel("actor 손실 L(a) = -Q(a) + β (a - ã)²")
    ax.set_title("β가 클수록 최소점이 참조 ã 쪽으로 당겨진다 (일)", fontsize=10); ax.legend(fontsize=8.5)
    ax = axs[1]
    Qw = 0.6 - (a - 0.8) ** 2 + 0.6 * np.exp(-((a - 1.4) / 0.06) ** 2)  # critic's spurious peak
    for beta, c in [(0, "#c0504d"), (0.5, "#4f81bd")]:
        L = -Qw + beta * (a - ref) ** 2
        i = np.argmin(L)
        ax.plot(a, L, color=c, lw=2, label=f"β={beta}: 최소점 a = {a[i]:.2f}")
        ax.plot([a[i]], [L[i]], "o", color=c)
    ax.axvline(1.4, color="#c0504d", ls=":"); ax.text(0.97, 0.45, "critic의 잘못된 봉우리\n(데이터가 적을 때 흔함)", fontsize=8, color="#b03030", ha="right", transform=ax.transAxes)
    ax.set_xlabel("행동 a"); ax.set_ylabel("L(a)")
    ax.set_title("β=0이면 actor가 critic의 헛점수를 쫓는다 (논문 ablation: 학습 붕괴)", fontsize=10); ax.legend(fontsize=8.5)
    fig.tight_layout()
    save_fig(fig, "12_diag_beta_tradeoff.png")


def diag_ref_dropout():
    fig, ax = plt.subplots(figsize=(12, 4.6))
    ax.set_xlim(0, 12); ax.set_ylim(0, 9.8); ax.axis("off")
    rng = np.random.RandomState(3)
    mask = np.array([1, 0, 1, 0, 0, 1, 1, 0])
    ax.text(0.1, 9.2, "참조 행동 dropout: 학습 배치(8개)에서 약 50%의 ã를 0으로 (논문 부록 B)", fontsize=11, fontweight="bold")
    for j, h in enumerate(["상태 x\n(z_rl, s^p)", "참조 ã (140)", "actor가 실제로 보는 입력"]):
        ax.text(2 + j * 3.4, 8.3, h, ha="center", fontsize=9, fontweight="bold")
    for i in range(8):
        y = 7.3 - i * 0.88
        ax.text(0.2, y + 0.3, f"전이 {i + 1}", fontsize=8.5)
        ax.add_patch(Rectangle((1.2, y), 1.6, 0.6, fc=C_YELLOW, ec=C_DARK))
        ax.add_patch(Rectangle((4.6, y), 1.6, 0.6, fc=C_ORANGE if mask[i] else "#e6e6e6", ec=C_DARK))
        ax.text(5.4, y + 0.3, "ã" if mask[i] else "0 ... 0", ha="center", va="center", fontsize=8.5)
        ax.add_patch(Rectangle((8.0, y), 1.4, 0.6, fc=C_YELLOW, ec=C_DARK)); ax.add_patch(Rectangle((9.4, y), 1.6, 0.6, fc=C_ORANGE if mask[i] else "#e6e6e6", ec=C_DARK))
        ax.text(10.2, y + 0.3, "ã" if mask[i] else "0", ha="center", va="center", fontsize=8.5)
        ax.text(11.2, y + 0.3, "-> 편집 학습" if mask[i] else "-> 독립 경로", fontsize=7.5, va="center", color="#2f6f2f" if mask[i] else "#b03030")
    ax.text(0.1, 0.1, "추론(실제 로봇 실행) 때는 ã를 항상 준다. 학습 때 가린 덕분에 actor는 (1) ã를 보고 고치는 법과 (2) ã 없이 상태만으로 행동을 내는 법을 둘 다 익힌다.", fontsize=8.5)
    save_fig(fig, "12_diag_ref_dropout.png")


def diag_training_loop():
    fig, ax = new_ax(15.5, 8.4, (0, 155), (0, 84))
    txt(ax, 1, 81, "RLT 전체 학습 루프 (논문 알고리즘 1 + V절, 일: 직접 그린 도식)", fs=12, bold=True)
    box(ax, 2, 62, 34, 14, "Stage 1 (오프라인)\n시연 1~10시간\nRL token + VLA 미세조정\n2,000~10,000 gradient step", fc=C_BLUE, fs=9, bold=True)
    box(ax, 44, 62, 30, 14, "Warmup\n동결 VLA로 N_warm 스텝 실행\n-> 버퍼 B 미리 채움\n(N_warm 값은 논문에 없음)", fc=C_GRAY, fs=8.8, bold=True)
    arrow(ax, 36, 69, 44, 69)
    box(ax, 82, 62, 70, 14, "에피소드는 기본 VLA로 시작 -> 사람이 정밀 구간(critical phase)에서\n제어를 RL 정책에 넘김 -> 사람이 성공/실패 신호를 주면 RL 구간 종료", fc="#fff7e0", fs=9)
    arrow(ax, 74, 69, 82, 69)
    # loop
    steps = [("1) 참조 chunk 샘플\nã ~ π_vla(s_t)", C_GREEN), ("2) 상태 구성\nx_t = (z_rl, s^p)", C_YELLOW), ("3) 행동 선택\n사람 개입 / 워밍업 ã /\nactor 샘플 a ~ π_θ", C_BLUE),
             ("4) 실행, 보상·다음\n관측 수집", C_GREEN), ("5) 개입이면 ã <- a_human\n6) 전이를 B에 저장\n(stride 2)", C_ORANGE)]
    for i, (t, c) in enumerate(steps):
        box(ax, 2 + i * 30.5, 38, 28, 17, t, fc=c, fs=8.8)
        if i:
            arrow(ax, 2 + i * 30.5 - 2.5, 46.5, 2 + i * 30.5, 46.5)
    txt(ax, 2, 58.5, "로봇 쪽 (chunk 경계마다, C = 10 스텝 = 0.2초)", fs=9.5, bold=True, color="#2f6f2f")
    box(ax, 2, 12, 148, 18, "", fc="#f4f4f4", ls="--")
    txt(ax, 4, 27, "학습 쪽 (비동기로 따로 돈다)", fs=9.5, bold=True, color="#2f4f8f")
    box(ax, 6, 14, 40, 9, "7) 배치 b ~ B 무작위 추출", fc=C_YELLOW, fs=9)
    box(ax, 52, 14, 46, 9, "8) critic 갱신 (L_Q, 쌍둥이 + 목표망)", fc=C_PURPLE, fs=9)
    box(ax, 104, 14, 44, 9, "9) actor 갱신 (L_π = -Q + β||a-ã||²)\ncritic 2번에 1번, UTD 5", fc=C_BLUE, fs=8.5)
    arrow(ax, 46, 18.5, 52, 18.5); arrow(ax, 98, 18.5, 104, 18.5)
    arrow(ax, 124, 38, 124, 30, "버퍼에 새 전이", fs=8, tdx=10, tdy=-1)
    arrow(ax, 10, 30, 10, 38, "새 actor 가중치", fs=8, tdx=11, tdy=-1)
    txt(ax, 2, 6, "마지막: 사람의 개입 라벨로 VLA가 '언제 RL 정책에 넘길지'도 예측하도록 짧게 미세조정하면 테스트 때 자동 전환이 가능하다 (논문 V절).", fs=8.8)
    txt(ax, 2, 2, "사람이 하는 일: 성공/실패 라벨, (선택) 개입, 핸드오버 시점, 리셋 -> 논문이 인정한 한계 (VII절).", fs=8.8, color="#b03030")
    save_fig(fig, "12_diag_training_loop.png")


def diag_utd_schedule():
    fig, ax = plt.subplots(figsize=(13, 3.9))
    ax.set_xlim(0, 21); ax.set_ylim(0, 6.6); ax.axis("off")
    ax.text(0.1, 6.0, "갱신 비율: critic 2번당 actor 1번 (논문 V절), UTD = 5 (한 번 모은 데이터당 gradient 갱신 5번)", fontsize=10.5, fontweight="bold")
    ax.text(0.1, 5.2, "아래 배열은 '한 번 데이터를 모은 뒤 G=5번 돌 때'의 한 가지 해석(추정, 정확한 순서는 논문에 없음)", fontsize=8.5, color="#555")
    seq = ["C", "C", "A", "C", "C", "A", "C", "C", "A", "C"]
    for i, s in enumerate(seq):
        ax.add_patch(Rectangle((0.3 + i * 1.5, 3.4), 1.3, 1.0, fc=C_PURPLE if s == "C" else C_BLUE, ec=C_DARK))
        ax.text(0.95 + i * 1.5, 3.9, "critic" if s == "C" else "actor", ha="center", va="center", fontsize=8)
    ax.text(0.3, 2.9, "시간 ->  (critic은 actor의 2배로 자주 갱신: 채점자를 먼저 믿을 만하게)", fontsize=8.8)
    ax.add_patch(Rectangle((0.3, 1.2), 4.5, 1.1, fc=C_YELLOW, ec=C_DARK)); ax.text(2.55, 1.75, "새 chunk 전이 도착", ha="center", va="center", fontsize=8.5)
    ax.add_patch(Rectangle((5.5, 1.2), 7.5, 1.1, fc="#eeeeee", ec=C_DARK)); ax.text(9.25, 1.75, "UTD 5: 그 데이터를 포함한 버퍼에서 5번 갱신", ha="center", va="center", fontsize=8.5)
    ax.text(0.3, 0.4, "UTD가 크면 같은 데이터를 더 짜내 sample-efficient. 대가: 과적합과 value 발산 위험 -> 쌍둥이 critic, BC 정규화, 목표망이 안전장치 (일).", fontsize=8.5)
    save_fig(fig, "12_diag_utd_schedule.png")


def diag_design_compare():
    fig, ax = new_ax(16, 7.2, (0, 160), (0, 72))
    txt(ax, 1, 69, "VLA 위의 온라인 개선 방법 비교 (논문 II절, VI절, 부록 C 정리 + 일)", fs=12, bold=True)
    cols = ["방법", "갱신하는 것", "정책 입력 / 행동 단위", "VLA 사용 방식", "Ethernet 결과(논문 Fig. 6)"]
    xs = [1, 22, 58, 100, 130]
    for x, h in zip(xs, cols):
        txt(ax, x, 63, h, fs=9.2, bold=True)
    rows = [("DAgger", "VLA 전체 (SFT)", "-", "개입 데이터로 미세조정", "성공 100%, 처리량 180"),
            ("HIL-SERL", "작은 actor/critic (처음부터)", "ResNet-10 특징 / 한 스텝", "사용 안 함", "성공 0%, 학습 실패"),
            ("PLD", "한 스텝 잔차 정책", "VLA 행동 + 잔차 / 한 스텝", "동결, 행동에 더함", "성공 40%, 처리량 45"),
            ("DSRL", "잠재 노이즈 정책", "노이즈 w / (VLA chunk)", "동결, 생성기 조종", "성공 98%, 처리량 210"),
            ("RECAP (π*0.6)", "VLA 전체, offline RL", "VLA 전체 / chunk", "전부 갱신 (advantage 조건)", "(직접 비교 없음)"),
            ("RLT (이 논문)", "작은 actor/critic", "RL token + 고유수용 + ã / chunk C=10", "동결 + 참조 행동 + 토큰", "성공 100%, 처리량 400")]
    for i, r in enumerate(rows):
        y = 56 - 7.6 * i
        if i == 5:
            box(ax, 0, y - 3.2, 158, 6.8, "", fc="#fff3c4", ec="#e0b800", lw=1)
        for x, c in zip(xs, r):
            txt(ax, x, y, c, fs=8.4, bold=(x == xs[0]))
    txt(ax, 1, 5, "읽는 법: 'VLA 일반화를 지키면서(동결) 작은 모듈만 학습'하는 계열(PLD, DSRL, RLT) 안에서, RLT는 (1) 압축 상태(RL token), (2) chunk 단위 RL, (3) 참조 행동 입력+정규화로 구별된다.", fs=8.8)
    txt(ax, 1, 1.2, "RECAP 행의 결과 칸: 논문 II절은 RECAP을 관련 연구로만 소개하고 같은 과제에서 비교하지 않았다.", fs=8.4, color="#555")
    save_fig(fig, "12_diag_design_compare.png")


def diag_throughput_decomp(v):
    keys = ["Full-Screwdriver", "Full-ZipTie", "Crit-Screwdriver", "Crit-ZipTie", "Crit-Ethernet", "Crit-Charger"]
    names = ["Full\nScrewdriver", "Full\nZip Tie", "Crit.\nScrewdriver", "Crit.\nZip Tie", "Crit.\nEthernet", "Crit.\nCharger"]
    b = [600.0 / v["fig4_throughput"][k]["base"] for k in keys]
    r = [600.0 / v["fig4_throughput"][k]["rlt"] for k in keys]
    fig, axs = plt.subplots(1, 2, figsize=(14, 4.5), gridspec_kw={"width_ratios": [1.2, 1]})
    ax = axs[0]
    x = np.arange(6)
    ax.bar(x - 0.2, b, 0.4, color="#9fc87a", ec=C_DARK, label="Base"); ax.bar(x + 0.2, r, 0.4, color=C_YELLOW, ec=C_DARK, label="RLT")
    ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels(names, fontsize=8)
    for i in range(6):
        ax.text(x[i] - 0.2, b[i] * 1.12, f"{b[i]:.1f}", ha="center", fontsize=8); ax.text(x[i] + 0.2, r[i] * 1.12, f"{r[i]:.1f}", ha="center", fontsize=8)
    ax.set_ylabel("600초 / 처리량 = 성공 1회당 평균 시간(초, 일)"); ax.legend(); ax.set_ylim(0.5, 400)
    ax.set_title("처리량의 역수 = 성공 한 번에 걸린 시간 (환산, 일)", fontsize=10)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    txt(ax, 1, 56, "처리량 = 성공률 x (10분에 시도할 수 있는 횟수)", fs=10.5, bold=True)
    sb, sr = v["fig5_success_pct"]["Crit-Charger"]["base"] / 100, v["fig5_success_pct"]["Crit-Charger"]["rlt"] / 100
    tb, tr = v["fig4_throughput"]["Crit-Charger"]["base"], v["fig4_throughput"]["Crit-Charger"]["rlt"]
    lines = ["Charger (정밀 구간):", f"  처리량 {tb:.0f} -> {tr:.0f}  (x{tr / tb:.1f})", f"  성공률 {sb * 100:.0f}% -> {sr * 100:.0f}%  (x{sr / sb:.2f})",
             f"  => 속도(시도 횟수) 쪽 기여  x{(tr / tb) / (sr / sb):.1f}", "",
             "Ethernet (이미 98%):", "  처리량 147 -> 400 (x2.7), 성공률 x1.02", "  => 거의 전부 속도의 향상", "",
             "주의: 시도당 시간이 일정하다는 단순 가정 (일).", "리셋 시간 포함 여부는 논문에 정의가 없다."]
    for i, l in enumerate(lines):
        txt(ax, 2, 48 - 4.2 * i, l, fs=9)
    fig.tight_layout()
    save_fig(fig, "12_diag_throughput_decomp.png")


def diag_failure_modes():
    fig, ax = new_ax(16, 7.4, (0, 160), (0, 74))
    txt(ax, 1, 71, "무엇이 깨질 수 있는가: 설계 선택과 위험의 짝 (논문 VII절 + 일/추정)", fs=12, bold=True)
    rows = [("RL token으로 압축", "1 mm 단서가 토큰에서 사라지면 actor가 볼 수 없다", "ResNet-10으로 바꾸면 처리량 -50% (논문). 정보 보존은 간접 증거뿐"),
            ("VLA 동결", "VLA가 낼 수 없는 전략은 참조가 없고, 참조에서 먼 곳은 정규화가 막는다", "개선의 상한이 VLA 분포 근처(일). 대신 일반화는 유지"),
            ("작은 MLP actor/critic", "표현력이 작아 아주 다른 행동은 못 만든다", "적은 데이터에서 과적합 감소(일). 쉬운 대가"),
            ("β 정규화 (참조에 묶음)", "너무 작으면 critic의 헛점수를 쫓고, 너무 크면 개선이 없다", "β=0은 모든 시점 성공 0 (논문 Ablation). β 값은 논문에 없음"),
            ("희소 이진 보상 + 사람 라벨", "라벨 오류와 사람 노동이 병목", "논문이 인정한 한계. 보상 모델/진행도 예측은 향후 과제"),
            ("critical phase만 RL + 사람 핸드오버", "구간 진입 시점이 어긋나면 분포가 달라진다", "full-task 평가에서 성공률이 낮아짐 (논문). 자동 전환은 짧은 미세조정으로"),
            ("과제별 학습", "과제마다 RL token, actor, critic을 새로 학습", "여러 과제 공유 여부는 확인 불가")]
    xs = [1, 36, 92]
    for x, h in zip(xs, ["설계 선택", "깨질 수 있는 지점", "증거 / 완화"]):
        txt(ax, x, 65, h, fs=9.5, bold=True)
    for i, r in enumerate(rows):
        y = 58 - 7.7 * i
        if i % 2 == 0:
            box(ax, 0, y - 3.4, 159, 7.2, "", fc="#f6f6f6", ec="#f6f6f6", r=0.2)
        for x, c in zip(xs, r):
            txt(ax, x, y, c, fs=8.4, bold=(x == 1))
    save_fig(fig, "12_diag_failure_modes.png")


def diag_state_choices():
    fig, ax = new_ax(16, 6.2, (0, 160), (0, 62))
    txt(ax, 1, 59, "RL의 상태(state)로 무엇을 쓸까: 후보와 RLT의 선택", fs=12, bold=True)
    cols = ["후보", "크기", "좋은 점", "나쁜 점", "논문/슬라이드의 근거"]
    xs = [1, 36, 56, 96, 128]
    for x, h in zip(xs, cols):
        txt(ax, x, 53, h, fs=9.3, bold=True)
    rows = [("VLA 모든 층의 전체 임베딩", "층 x M x 2048", "정보가 가장 많다", "너무 크고 어느 층이 좋은지 불명", "p18: 고차원, 비효율"),
            ("VLA 마지막 층 토큰 전부", "M x 2048", "행동 생성에 가까운 층", "여전히 M배 크다", "식 (1)의 입력 z_{1:M}"),
            ("평균 풀링 한 벡터 (가상)", "1 x 2048", "단순, 무학습", "어느 토큰이 중요한지 학습 못 함", "논문에 비교 없음(추정)"),
            ("ImageNet ResNet-10 (w/o RL token)", "작음", "가볍다, HIL-SERL이 사용", "조작에 관련한 구조가 약함", "처리량 -50% (논문 Q3)"),
            ("RL token (RLT)", "1 x 2048", "재구성 병목이 정보를 보존하게 압박", "정밀 정보 보존은 간접 증거만", "p20-p25, 식 (1)(2)")]
    for i, r in enumerate(rows):
        y = 46 - 8.2 * i
        if i == 4:
            box(ax, 0, y - 3.6, 159, 7.6, "", fc="#fff3c4", ec="#e0b800")
        for x, c in zip(xs, r):
            txt(ax, x, y, c, fs=8.3, bold=(x == xs[0]))
    txt(ax, 1, 4, "한 줄: RL token은 '토큰 수'를 M -> 1로 줄여 RL이 소화할 크기로 만들되, 재구성 손실로 과제에 필요한 정보를 남기도록 학습시킨 요약이다.", fs=8.8)
    save_fig(fig, "12_diag_state_choices.png")


def diag_world_model_rl():
    fig, ax = new_ax(14, 5.4, (0, 140), (0, 54))
    txt(ax, 1, 51, "p35 서베이의 연결고리: 월드 모델을 '학습된 시뮬레이터'로 쓰는 RL (서베이 5.1절)", fs=11.5, bold=True)
    box(ax, 4, 30, 28, 12, "정책 π_θ\n(VLA)", fc=C_BLUE, fs=10, bold=True)
    box(ax, 50, 30, 46, 12, "월드 모델 p_φ(ô_{t+1}, r̂_t, d̂_t | o_{≤t}, a_{≤t}, l)\n(영상 생성 모델 기반 '상상 속 환경')", fc=C_PURPLE, fs=9, bold=True)
    arrow(ax, 32, 38, 50, 38, "행동 a_t", fs=9); arrow(ax, 50, 33, 32, 33, "상상한 관측 + 보상", fs=9, tdy=-3.2)
    box(ax, 4, 6, 60, 13, "실제 로봇 RL (이 장의 RLT): 현실이 환경\n시간, 마모, 리셋 비용이 든다", fc="#fde9e9", fs=9.5)
    box(ax, 72, 6, 64, 13, "월드 모델 RL: 환경이 학습된 모델\n로봇 비용은 없지만 모델이 틀리면 정책도 틀어진다", fc="#e9f3e0", fs=9.5)
    txt(ax, 100, 46, "서베이: 정책을 상상 롤아웃으로 개선\n(GRPO 계열 목적함수 등을 사용)", fs=8.8, ha="center")
    save_fig(fig, "12_diag_world_model_rl.png")


METHOD = [diag_chunk_timeline, diag_credit_chain, diag_rltoken_blocks, diag_rltoken_toy, diag_enc_dec_masks, diag_stage2_blocks,
          diag_actor_edit_toy, diag_beta_tradeoff, diag_ref_dropout, diag_training_loop, diag_utd_schedule, diag_design_compare,
          diag_failure_modes, diag_state_choices, diag_world_model_rl]
PARTS["method"] = METHOD


def make_data_figs():
    v = extract_paper_values()
    _run_list([lambda: diag_results_exact(v), lambda: diag_ablation_exact(v), lambda: diag_baselines_exact(v),
               lambda: diag_hist_exact(v), lambda: diag_throughput_decomp(v)])
    print("hist stats:", hist_stats(v))


def main():
    global PDF_DIR
    args = [a for a in sys.argv[1:]]
    if "--pdf-dir" in args:
        i = args.index("--pdf-dir")
        PDF_DIR = args[i + 1]
        del args[i:i + 2]
    PDF_DIR = PDF_DIR or os.environ.get("CH12_PDF_DIR") or os.path.join(tempfile.gettempdir(), "ch12_pdfs")
    what = args[0] if args else "all"
    os.makedirs(FIG, exist_ok=True)
    if what in ("all", "crops"):
        make_crops()
    if what in ("all", "paper"):
        make_paper_figs()
    if what in ("all", "data"):
        make_data_figs()
    if what in ("all", "basics"):
        _run_list(PARTS["basics"])
    if what in ("all", "method"):
        _run_list(PARTS["method"])
    if what == "values":
        print_values()
    if what in ("all", "extra") and "extra" in PARTS:
        _run_list(PARTS["extra"])


if __name__ == "__main__":
    main()
