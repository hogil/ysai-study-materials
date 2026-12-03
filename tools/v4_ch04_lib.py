"""Shared matplotlib helpers for the chapter-04 diagrams (textbook v4). Import only; run v4_ch04_diags_*.py with python -P."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
FORCE = bool(os.environ.get("CH04_FORCE"))
plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

BLUE, GREEN, YELLOW, RED = "#a9c6dd", "#b6d7a8", "#f9d46b", "#e08a8a"
PURPLE, GRAY, ORANGE, PINK, DARK = "#cdb8e0", "#dddddd", "#f4b183", "#f5c6d6", "#333333"


def new(w=11, h=6):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc=BLUE, ec=DARK, fs=10, bold=False, lw=1.2, ha="center", tc=DARK, ls="-"):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=lw, linestyle=ls)
    ax.add_patch(p)
    if text:
        tx = x + w / 2 if ha == "center" else x + 0.1
        ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=tc,
                fontweight="bold" if bold else "normal", linespacing=1.3)


def arrow(ax, p1, p2, color=DARK, lw=1.6, style="-|>", ls="-", rad=0.0, ms=14):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=ms, lw=lw, color=color,
                                 linestyle=ls, connectionstyle=f"arc3,rad={rad}"))


def txt(ax, x, y, s, fs=10, ha="center", va="center", color=DARK, bold=False, rot=0):
    ax.text(x, y, s, ha=ha, va=va, fontsize=fs, color=color, fontweight="bold" if bold else "normal",
            rotation=rot, linespacing=1.35)


def save(fig, name, dpi=130):
    p = os.path.join(FIG, name)
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name); plt.close(fig); return
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    kb = os.path.getsize(p) // 1024
    if kb > 780:  # shrink
        from PIL import Image
        im = Image.open(p); im = im.resize((int(im.width * .75), int(im.height * .75)), Image.LANCZOS); im.save(p, optimize=True)
        kb = os.path.getsize(p) // 1024
    print("wrote", name, kb, "KB")
