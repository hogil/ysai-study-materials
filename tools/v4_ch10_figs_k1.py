#!/usr/bin/env python
"""Chapter 10 figures, chunk K1: section 7 (evaluation, summary, next week).
Run via: PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_k1_   (also 10_p36_crop, 10_p37_crop, 10_paper_*)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # noqa: F401,F403

# ---------------------------------------------------------------- slide crops


@register("10_p36_crop_a")
def _():
    slide_crop(36, (0.03, 0.14, 0.50, 0.62), "10_p36_crop_a")


@register("10_p36_crop_b")
def _():
    slide_crop(36, (0.50, 0.14, 0.97, 0.55), "10_p36_crop_b")


@register("10_p37_crop_a")
def _():
    slide_crop(37, (0.10, 0.14, 0.90, 0.82), "10_p37_crop_a")


# ---------------------------------------------------------------- paper figures


@register("10_paper_mmmu_fig1")
def _():
    paper_crop("2311.16502", 1, (0.08, 0.40, 0.93, 0.526), "10_paper_mmmu_fig1")


@register("10_paper_mmmu_fig5")
def _():
    paper_crop("2311.16502", 8, (0.08, 0.04, 0.50, 0.255), "10_paper_mmmu_fig5")


@register("10_paper_videomme_fig2")
def _():
    paper_crop("2405.21075", 5, (0.08, 0.075, 0.95, 0.405), "10_paper_videomme_fig2")


@register("10_paper_pope_fig3")
def _():
    paper_crop("2305.10355", 6, (0.08, 0.07, 0.93, 0.285), "10_paper_pope_fig3")


@register("10_paper_pope_fig1")
def _():
    paper_crop("2305.10355", 2, (0.08, 0.07, 0.93, 0.282), "10_paper_pope_fig1")


@register("10_paper_mmstar_fig1")
def _():
    paper_crop("2403.20330", 2, (0.08, 0.07, 0.93, 0.327), "10_paper_mmstar_fig1")
