#!/usr/bin/env python
"""Chapter 10 figures, round-A fixes (new files only; originals are kept).
Run via tools/v4_ch10_figs.py --only 10_paper_blip2_fig5_fix"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # register, paper_crop

B2 = "2301.12597"


@register("10_paper_blip2_fig5_fix")
def _blip2_fig5_fix():
    # BLIP-2 paper page 7, Figure 5 (left column, above its caption at y~379-421 pt of 792)
    paper_crop(B2, 7, (0.07, 0.315, 0.50, 0.545), "10_paper_blip2_fig5_fix")
