#!/usr/bin/env python
"""Shared matplotlib helpers for textbook v4 chapter 11 (VLA) diagrams.
Imported by tools/v4_ch11_diags_*.py. Run Python as `python -I -X utf8`.
Outputs go to Multimodal/textbook_v4/figures/11_diag_*.png (only files created by these scripts are overwritten)."""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
MAX_KB = 780
REG = {}

# palette (colour-blind friendly-ish, pastel)
C_IMG, C_TXT, C_STATE, C_ACT, C_VID = "#a6cee3", "#b2df8a", "#fdbf6f", "#fb9a99", "#cab2d6"
C_GREY, C_DARK, C_RED, C_BLUE, C_GREEN = "#e5e5e5", "#333333", "#d62728", "#1f77b4", "#2ca02c"


def setup():
    names = {f.name for f in font_manager.fontManager.ttflist}
    for cand in ("Malgun Gothic", "NanumGothic", "AppleGothic", "DejaVu Sans"):
        if cand in names:
            plt.rcParams["font.family"] = cand
            break
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["figure.dpi"] = 100


def register(name):
    def deco(fn):
        REG[name] = fn
        return fn
    return deco


def new(w=11, h=5.5, axis_off=True):
    setup()
    fig, ax = plt.subplots(figsize=(w, h))
    if axis_off:
        ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc="#ffffff", ec="#444444", fs=10, lw=1.2, bold=False, r=0.04, color="black", ha="center", va="center", alpha=1.0, ls="-"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={r}", fc=fc, ec=ec, lw=lw, alpha=alpha, ls=ls)
    ax.add_patch(p)
    if text:
        tx = x + w / 2 if ha == "center" else (x + 0.08 if ha == "left" else x + w - 0.08)
        ax.text(tx, y + h / 2, text, ha=ha, va=va, fontsize=fs, fontweight="bold" if bold else "normal", color=color)
    return p


def arrow(ax, p0, p1, color="#444444", lw=1.5, style="-|>", ms=12, ls="-", rad=0.0):
    a = FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color, lw=lw, ls=ls,
                        connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    return a


def text(ax, x, y, s, fs=10, ha="center", va="center", color="black", bold=False, rot=0, style="normal"):
    ax.text(x, y, s, fontsize=fs, ha=ha, va=va, color=color, fontweight="bold" if bold else "normal", rotation=rot, fontstyle=style)


def tokens(ax, x, y, n, w=0.35, h=0.35, fc="#a6cee3", gap=0.05, labels=None, fs=8, ec="#444444"):
    """draw n small token squares starting at (x,y); returns x after the last."""
    for i in range(n):
        box(ax, x + i * (w + gap), y, w, h, labels[i] if labels else "", fc=fc, fs=fs, r=0.02, ec=ec, lw=0.9)
    return x + n * (w + gap)


def mask_matrix(ax, M, labels, colors=None, x0=0.0, y0=0.0, cell=0.5, fs=8, allowed="#4c9f70", blocked="#ffffff", title=None):
    """draw an n x n attention mask. M[i][j]=1 means query i can see key j. rows = queries (top->bottom)."""
    n = len(labels)
    for i in range(n):
        for j in range(n):
            ax.add_patch(Rectangle((x0 + j * cell, y0 - (i + 1) * cell), cell, cell, fc=allowed if M[i][j] else blocked, ec="#888888", lw=0.5))
    for k, l in enumerate(labels):
        c = colors[k] if colors else "#dddddd"
        ax.add_patch(Rectangle((x0 + k * cell, y0), cell, cell * 0.6, fc=c, ec="#666666", lw=0.5))
        ax.text(x0 + k * cell + cell / 2, y0 + cell * 0.3, l, ha="center", va="center", fontsize=fs)
        ax.add_patch(Rectangle((x0 - cell * 1.15, y0 - (k + 1) * cell), cell * 1.15, cell, fc=c, ec="#666666", lw=0.5))
        ax.text(x0 - cell * 0.575, y0 - (k + 0.5) * cell, l, ha="center", va="center", fontsize=fs)
    if title:
        ax.text(x0 + n * cell / 2, y0 + cell * 1.1, title, ha="center", va="bottom", fontsize=fs + 2, fontweight="bold")


def save(fig, name):
    os.makedirs(FIG, exist_ok=True)
    path = os.path.join(FIG, name + ".png")
    dpi = 150
    while True:
        fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
        kb = os.path.getsize(path) // 1024
        if kb <= MAX_KB or dpi <= 70:
            break
        dpi = int(dpi * 0.85)
    plt.close(fig)
    print(f"wrote {name}.png {kb} KB (dpi {dpi})")


def run(mod_globals_names=None, only=None):
    for name, fn in REG.items():
        if only and name not in only:
            continue
        fn()
