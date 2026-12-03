#!/usr/bin/env python
"""Chapter 10 figures, chunk H: section 4 (training recipes). Run via tools/v4_ch10_figs.py --only 10_diag_h_ (python -I)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # register, slide_crop, paper_crop, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C

# ------------------------------------------------------------------ slide crops
@register("10_p22_crop_a")
def _():
    slide_crop(22, (0.20, 0.12, 0.80, 0.92), "10_p22_crop_a")

@register("10_p23_crop_a")
def _():
    slide_crop(23, (0.58, 0.14, 1.00, 0.84), "10_p23_crop_a")

@register("10_p24_crop_a")
def _():
    slide_crop(24, (0.15, 0.12, 0.85, 0.63), "10_p24_crop_a")

@register("10_p25_crop_a")
def _():
    slide_crop(25, (0.03, 0.17, 0.97, 0.54), "10_p25_crop_a")

# ------------------------------------------------------------------ paper figures
@register("10_paper_obelics_fig1")
def _():
    paper_crop("2306.16527", 2, (0.12, 0.10, 0.88, 0.34), "10_paper_obelics_fig1")

@register("10_paper_obelics_fig6")
def _():
    paper_crop("2306.16527", 8, (0.15, 0.40, 0.88, 0.575), "10_paper_obelics_fig6")

@register("10_paper_prismatic_fig4")
def _():
    paper_crop("2402.07865", 5, (0.06, 0.05, 0.94, 0.265), "10_paper_prismatic_fig4")

@register("10_paper_prismatic_fig5")
def _():
    paper_crop("2402.07865", 5, (0.07, 0.495, 0.45, 0.655), "10_paper_prismatic_fig5")

@register("10_paper_mm1_fig5")
def _():
    paper_crop("2403.09611", 9, (0.14, 0.105, 0.86, 0.60), "10_paper_mm1_fig5")

@register("10_paper_llavarlhf_fig1")
def _():
    paper_crop("2309.14525", 3, (0.08, 0.08, 0.93, 0.60), "10_paper_llavarlhf_fig1")

@register("10_paper_rlaifv_fig2")
def _():
    paper_crop("2405.17220", 3, (0.06, 0.08, 0.96, 0.31), "10_paper_rlaifv_fig2")

@register("10_paper_dpo_fig1")
def _():
    paper_crop("2305.18290", 2, (0.15, 0.08, 0.86, 0.19), "10_paper_dpo_fig1")
