#!/usr/bin/env python
"""Shared helpers for chapter 02 self-made diagrams (matplotlib). Import with python -P."""
import os

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4", "figures")
FORCE = bool(os.environ.get("CH02_FORCE"))
plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
BLUE, GREEN, YELLOW, RED, PURPLE, GRAY, ORANGE, DARK = "#a9c6dd", "#b6d7a8", "#f9d46b", "#e08a8a", "#cdb8e0", "#e3e3e3", "#f4b183", "#333333"


def save(fig, name, dpi=130):
    p = os.path.join(FIG, name + ".png")
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        plt.close(fig)
        return
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name, os.path.getsize(p) // 1024, "KB")


def box(ax, x, y, w, h, text="", fc=GRAY, ec=DARK, fs=9, lw=1.0, ls="-", tc=DARK, bold=False, ha="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.05", fc=fc, ec=ec, lw=lw, ls=ls))
    if text:
        tx = x + w / 2 if ha == "center" else x + 0.05
        ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal")


def arrow(ax, x0, y0, x1, y1, color=DARK, lw=1.2, style="-|>", ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=10, color=color, lw=lw, ls=ls,
                                 connectionstyle=f"arc3,rad={rad}"))


def canvas(w, h, xlim=None, ylim=None):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*(xlim or (0, w)))
    ax.set_ylim(*(ylim or (0, h)))
    ax.axis("off")
    return fig, ax


def kernel_velocity(x_pts, t, x0, x1, h):
    """Ideal marginal velocity u_t(x)=E[x1-x0 | X_t=x] estimated with a Gaussian kernel over (x0,x1) pairs (1-D)."""
    xt = (1 - t) * x0 + t * x1
    u = x1 - x0
    d = (x_pts[:, None] - xt[None, :]) / h
    w = np.exp(-0.5 * d * d)
    return (w * u[None, :]).sum(1) / np.maximum(w.sum(1), 1e-12)


def integrate_flow(z0, x0, x1, h, steps=200):
    """Euler-integrate dZ/dt = kernel marginal velocity, returns trajectory array [steps+1, N]."""
    z = z0.copy()
    traj = [z.copy()]
    dt = 1.0 / steps
    for k in range(steps):
        t = k * dt
        z = z + dt * kernel_velocity(z, t, x0, x1, h)
        traj.append(z.copy())
    return np.array(traj)
