"""Shared matplotlib helpers for the chapter-13 diagrams (textbook v4). Import only; run v4_ch13_diags_*.py."""
import os
import io

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
FORCE = bool(os.environ.get("CH13_FORCE"))

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

BLUE = "#a9c6dd"
GREEN = "#b6d7a8"
YELLOW = "#f9d46b"
RED = "#e08a8a"
PURPLE = "#cdb8e0"
GRAY = "#dddddd"
ORANGE = "#f4b183"
PINK = "#f5c6d6"
DARK = "#333333"


def new(w=11, h=6):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc=BLUE, ec=DARK, fs=10, bold=False, round_=0.08, lw=1.2, ha="center", tc=DARK):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={round_}", fc=fc, ec=ec, lw=lw)
    ax.add_patch(p)
    if text:
        tx = x + w / 2 if ha == "center" else x + 0.08
        ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal", linespacing=1.3)
    return p


def arrow(ax, p1, p2, color=DARK, lw=1.6, style="-|>", ls="-", rad=0.0, ms=14):
    a = FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=ms, lw=lw, color=color, linestyle=ls,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)
    return a


def txt(ax, x, y, s, fs=10, ha="center", va="center", color=DARK, bold=False, rot=0):
    ax.text(x, y, s, ha=ha, va=va, fontsize=fs, color=color, fontweight="bold" if bold else "normal", rotation=rot, linespacing=1.35)


def save(fig, name, dpi=130):
    p = os.path.join(FIG, name)
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        plt.close(fig)
        return
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    kb = os.path.getsize(p) // 1024
    if kb > 780:
        im = Image.open(p)
        im = im.resize((int(im.width * 0.8), int(im.height * 0.8)), Image.LANCZOS)
        im.save(p, optimize=True)
        kb = os.path.getsize(p) // 1024
    print("wrote", name, kb, "KB")


def title(ax, s, w, h, fs=13):
    ax.text(w / 2, h - 0.25, s, ha="center", va="center", fontsize=fs, fontweight="bold", color=DARK)
