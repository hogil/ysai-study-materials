#!/usr/bin/env python
"""Chapter 10 figures, chunk J: unified understanding and generation (Chameleon, Transfusion, Janus, BAGEL).
Run via tools/v4_ch10_figs.py --only 10_diag_j_  (or --only 10_p3 / 10_paper_cham ...) with python -I."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *            # register, slide_crop, paper_crop, paper_find, paper_preview, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C

# ------------------------------------------------------------------ slide crops
@register("10_p33_crop_a")
def _():
    slide_crop(33, (0.50, 0.17, 0.745, 0.62), "10_p33_crop_a")

@register("10_p33_crop_b")
def _():
    slide_crop(33, (0.735, 0.17, 0.99, 0.62), "10_p33_crop_b")

@register("10_p34_crop_a")
def _():
    slide_crop(34, (0.02, 0.60, 0.99, 0.985), "10_p34_crop_a")

@register("10_p35_crop_a")
def _():
    slide_crop(35, (0.02, 0.58, 0.48, 0.93), "10_p35_crop_a")

@register("10_p35_crop_b")
def _():
    slide_crop(35, (0.50, 0.60, 0.97, 0.92), "10_p35_crop_b")

# ------------------------------------------------------------------ paper figures
@register("10_paper_cham_fig5")
def _():
    paper_crop("2405.09818", 6, (0.08, 0.06, 0.93, 0.31), "10_paper_cham_fig5")

@register("10_paper_cham_fig6")
def _():
    paper_crop("2405.09818", 7, (0.08, 0.06, 0.93, 0.28), "10_paper_cham_fig6")

@register("10_paper_transfusion_fig3")
def _():
    paper_crop("2408.11039", 5, (0.08, 0.06, 0.50, 0.42), "10_paper_transfusion_fig3")

@register("10_paper_transfusion_fig4")
def _():
    paper_crop("2408.11039", 5, (0.50, 0.10, 0.93, 0.42), "10_paper_transfusion_fig4")

@register("10_paper_transfusion_fig5")
def _():
    paper_crop("2408.11039", 9, (0.10, 0.05, 0.90, 0.61), "10_paper_transfusion_fig5")

@register("10_paper_janus_fig3")
def _():
    paper_crop("2410.13848", 5, (0.10, 0.07, 0.92, 0.27), "10_paper_janus_fig3")

@register("10_paper_janus_tab5")
def _():
    paper_crop("2410.13848", 10, (0.10, 0.435, 0.93, 0.665), "10_paper_janus_tab5")

@register("10_paper_bagel_fig3")
def _():
    paper_crop("2505.14683", 6, (0.10, 0.08, 0.92, 0.31), "10_paper_bagel_fig3")

@register("10_paper_bagel_fig7")
def _():
    paper_crop("2505.14683", 13, (0.08, 0.06, 0.93, 0.47), "10_paper_bagel_fig7")

@register("10_paper_bagel_fig14")
def _():
    paper_crop("2505.14683", 24, (0.05, 0.08, 0.95, 0.53), "10_paper_bagel_fig14")

@register("10_paper_bagel_fig15")
def _():
    paper_crop("2505.14683", 31, (0.10, 0.12, 0.90, 0.46), "10_paper_bagel_fig15")

@register("10_paper_mot_fig3")
def _():
    paper_crop("2411.04996", 8, (0.08, 0.19, 0.93, 0.66), "10_paper_mot_fig3")

@register("10_paper_mot_fig2")
def _():
    paper_crop("2411.04996", 7, (0.10, 0.45, 0.92, 0.72), "10_paper_mot_fig2")
