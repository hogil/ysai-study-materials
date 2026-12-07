#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Chapter-00 figure v2 for textbook_v4: the 13 chapters (Week 2-14) as one flow diagram + a wide bottom box for ch.14 (Week 15 review).

Usage:  python -P tools/v4_overview_figs_v2.py          (needs matplotlib + Malgun Gothic)
Output: Multimodal/textbook_v4/figures/00_diag_course_map_v2.png   (the old 00_diag_course_map.png and its script v4_overview_figs.py are untouched)

Boxes = chapters (name, week).  Arrows = "what the earlier chapter hands to the later one", worded from the
chapters' own storylines (see 00_전체_지도.md section `한 장으로 보는 14주`).  Solid = main line, dashed = side link.
Portrait layout (about 10.3 x 10.4 in) so that the labels stay legible when the PDF scales it to the page width.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures", "00_diag_course_map_v2.png")
plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

DARK = "#2b2b2b"
W, H = 10.4, 11.0
RAIL = 0.85            # extra width on the right for the dashed review connector
WW = W + RAIL
YLO = -1.0            # lower limit: room for the chapter-14 box and the legend
PITCH, BW, BH = 2.5, 2.15, 1.0
X0 = 0.3 + BW / 2
ROWS = [  # title, y centre of the row, box colour, band colour
    ("① 생성 모델의 기초", 9.45, "#cfe3f3", "#eef5fb"),
    ("② 비디오 모델과 그 확장", 7.0, "#d3ecd0", "#f0f8ef"),
    ("③ 월드 모델과 기억", 4.55, "#fbe3b6", "#fdf5e3"),
    ("④ 로봇 행동과 언어", 2.1, "#e5d3ee", "#f6eff9"),
]
BANDH = 1.95
# chapter -> (row, column, label)
NODES = {
    1: (0, 0, "01  강의 소개와\n생성 기초\n(Week 2)"),
    2: (0, 1, "02  Flow Matching\n(Week 3)"),
    3: (1, 1, "03  비디오 모델\n(Week 4)"),
    4: (1, 2, "04  GenCeption\n범용 비전 학습자\n(Week 4-5)"),
    9: (1, 3, "09  오디오-비디오\n(Week 10)"),
    5: (2, 0, "05  월드 모델\n(Week 7)"),
    6: (2, 1, "06  월드 모델로\n하는 RL\n(Week 7)"),
    7: (2, 2, "07  Forcing\n이어 쓰기 학습\n(Week 8)"),
    13: (2, 3, "13  월드 모델의\n메모리\n(Week 14)"),
    8: (3, 0, "08  Physical AI\n비디오 모델을 정책으로\n(Week 9)"),
    10: (3, 1, "10  Vision-Language\n모델\n(Week 11)"),
    11: (3, 2, "11  Vision-Language\n-Action\n(Week 12)"),
    12: (3, 3, "12  RL Token\nVLA 위의 RL\n(Week 13)"),
}
LBL = dict(boxstyle="round,pad=0.16", fc="white", ec="#b5b5b5", lw=0.6, alpha=0.97)


def pos(n):
    r, c, _ = NODES[n]
    return X0 + c * PITCH, ROWS[r][1] - 0.12


def pt(n, side, dx=0.0):
    x, y = pos(n)
    return {"r": (x + BW / 2, y), "l": (x - BW / 2, y), "t": (x + dx, y + BH / 2), "b": (x + dx, y - BH / 2)}[side]


def label(ax, x, y, s, fs=9.5):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, color="#1f1f1f", zorder=7, bbox=LBL, linespacing=1.25)


def arrow(ax, a, b, text="", tpos=None, ls="-", lw=2.2, rad=0.0, fs=9.5):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=17, lw=lw, color="#444444", linestyle=ls,
                                 shrinkA=1, shrinkB=1, zorder=3, connectionstyle=f"arc3,rad={rad}"))
    if text:
        label(ax, *(tpos or ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)), text, fs)


def main():
    fig, ax = plt.subplots(figsize=(WW, H - YLO + 0.2 - 0.2))
    ax.set_xlim(0, WW)
    ax.set_ylim(YLO, H - 0.2)
    ax.axis("off")
    for title, yc, fc, bg in ROWS:
        ax.add_patch(FancyBboxPatch((0.12, yc - BANDH / 2), W - 0.24, BANDH, boxstyle="round,pad=0.02,rounding_size=0.15",
                                    fc=bg, ec="#cfcfcf", lw=1.0, zorder=0))
        ax.text(0.3, yc + BANDH / 2 - 0.2, title, ha="left", va="center", fontsize=12.5, fontweight="bold", color="#1b3a57")
    for n, (r, c, text) in NODES.items():
        x, y = pos(n)
        ax.add_patch(FancyBboxPatch((x - BW / 2, y - BH / 2), BW, BH, boxstyle="round,pad=0.02,rounding_size=0.1",
                                    fc=ROWS[r][2], ec=DARK, lw=1.4, zorder=4))
        ax.text(x, y, text, ha="center", va="center", fontsize=11, color=DARK, linespacing=1.3, zorder=5, fontweight="bold")
    # row 1: 01 -> 02
    arrow(ax, pt(1, "r"), pt(2, "l"), lw=2.2)
    label(ax, (pos(1)[0] + pos(2)[0]) / 2, ROWS[0][1] - 0.78, "diffusion의 휜 경로\n-> 직선 속도장", fs=9)
    # 02 -> 03 (straight down)
    arrow(ax, pt(2, "b"), pt(3, "t"), "flow matching\n+ DiT를 비디오로", tpos=(pos(2)[0] + 0.0, 8.22))
    # row 2: 03 -> 04 (video model reused as a vision learner), 03 -> 09 dashed over the top
    arrow(ax, pt(3, "r"), pt(4, "l"), lw=2.2)
    label(ax, (pos(3)[0] + pos(4)[0]) / 2, ROWS[1][1] + 0.62, "같은 모델을\n범용 비전에 쓰기", fs=9)
    arrow(ax, pt(3, "b", 0.5), pt(9, "b", -0.3), ls="--", lw=1.7, rad=0.28)
    label(ax, (pos(3)[0] + pos(9)[0]) / 2, ROWS[1][1] - 0.78, "소리를 더하기 (09장)", fs=9)
    # 03 -> 05 (a closed loop = world model)
    arrow(ax, pt(3, "b", -0.5), pt(5, "t", 0.4), "조건이 프레임마다 오면\n= 월드 모델", tpos=(pos(5)[0] + 0.95, 5.85))
    # row 3: 05 -> 06, 05 -> 07 (dashed arc), 07 -> 13
    arrow(ax, pt(5, "r"), pt(6, "l"), lw=2.2)
    label(ax, (pos(5)[0] + pos(6)[0]) / 2, ROWS[2][1] - 0.8, "에이전트를\n월드 모델 안에서 학습", fs=9)
    arrow(ax, pt(5, "t", 0.4), pt(7, "t", -0.4), ls="--", lw=1.7, rad=-0.22)
    label(ax, pos(7)[0] - 0.05, ROWS[2][1] + 0.9, "학습-샘플링 불일치 -> forcing", fs=9)
    arrow(ax, pt(7, "r"), pt(13, "l"), ls="--", lw=1.7)
    label(ax, (pos(7)[0] + pos(13)[0]) / 2, ROWS[2][1] - 0.78, "창 밖은 잊는다 -> 기억", fs=9)
    # 05 -> 08
    arrow(ax, pt(5, "b"), pt(8, "t"), "비디오 모델에서\n행동 뽑기", tpos=(pos(5)[0], 3.3))
    # row 4: 10 -> 11 -> 12
    arrow(ax, pt(10, "r"), pt(11, "l"), lw=2.2)
    label(ax, (pos(10)[0] + pos(11)[0]) / 2, ROWS[3][1] + 0.62, "VLM + 행동 출력", fs=9)
    arrow(ax, pt(11, "r"), pt(12, "l"), lw=2.2)
    label(ax, (pos(11)[0] + pos(12)[0]) / 2, ROWS[3][1] + 0.62, "VLA는 얼리고\n그 위에서 RL", fs=9)
    label(ax, (pos(8)[0] + pos(10)[0]) / 2, ROWS[3][1] - 0.78, "VLM은 생성 수업에서 조건 인코더, 데이터 엔진, 평가자 (10장 1절)", fs=9)
    # ---- chapter 14 (Week 15 review): wide bottom box, thin dashed arrows to the four groups via a right-hand rail
    bx0, bx1, by0, by1 = 0.12, WW - 0.12, -0.1, 0.85
    ax.add_patch(FancyBboxPatch((bx0, by0), bx1 - bx0, by1 - by0, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc="#e3e3e3", ec=DARK, lw=1.6, zorder=4))
    ax.text((bx0 + bx1) / 2, (by0 + by1) / 2 + 0.2, "Week 15 복습 (14장): 위 전체를 60쪽으로 되짚기", ha="center", va="center",
            fontsize=13, fontweight="bold", color=DARK, zorder=5)
    ax.text((bx0 + bx1) / 2, (by0 + by1) / 2 - 0.22, "복습 슬라이드 60쪽 = 13개 절, 절마다 앞 장의 자세한 곳을 가리킨다 (새 내용 없음)", ha="center",
            va="center", fontsize=10, color="#333333", zorder=5)
    rx = W + RAIL * 0.5
    ax.plot([rx, rx], [by1, ROWS[0][1]], color="#555555", lw=1.0, ls=(0, (4, 3)), zorder=2)
    for _, yc, _, _ in ROWS:
        ax.add_patch(FancyArrowPatch((rx, yc), (W - 0.14, yc), arrowstyle="-|>", mutation_scale=11, lw=1.0, color="#555555",
                                     linestyle=(0, (4, 3)), shrinkA=0, shrinkB=0, zorder=2))
    label(ax, rx, (by1 + ROWS[3][1]) / 2 + 0.05, "되짚기", fs=9)
    ax.text(WW / 2, -0.6, "실선: 주된 흐름   점선: 곁가지   가는 점선(오른쪽): 14장이 네 묶음을 다시 훑음   (화살표 글은 각 장이 넘겨주는 것을 필자가 줄여 쓴 말이며 새 주장이 아님)",
            ha="center", va="center", fontsize=9, color="#555555")
    ax.set_title("멀티모달 및 비디오 교재 v4: 13개 장(Week 2-14)의 흐름과 Week 15 복습", fontsize=14.5, fontweight="bold", color="#0b3d6e", pad=4)
    fig.tight_layout()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    fig.savefig(OUT, dpi=125, facecolor="white")
    print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB")


if __name__ == "__main__":
    main()
