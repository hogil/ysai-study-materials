#!/usr/bin/env python
"""Chapter 10 figures, chunk G1: connector design (3.1-3.4: template, Flamingo, BLIP-2).
Run via:  PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_g1_   (also 10_p13/14/15/16_crop, 10_paper_flamingo, 10_paper_blip2, 10_paper_instructblip)
All numbers drawn in the toy diagrams are recomputed here with numpy (same formulas as the chapter text)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # noqa: F401,F403  register, slide_crop, paper_crop, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C

import numpy as np

# --------------------------------------------------------------------------- slide crops (200 dpi)


@register("10_p13_crop_a")
def _():
    slide_crop(13, (0.46, 0.00, 0.99, 0.46), "10_p13_crop_a")


@register("10_p13_crop_b")
def _():
    slide_crop(13, (0.46, 0.74, 0.99, 0.97), "10_p13_crop_b")


@register("10_p14_crop_a")
def _():
    slide_crop(14, (0.08, 0.45, 0.94, 0.97), "10_p14_crop_a")


@register("10_p15_crop_a")
def _():
    slide_crop(15, (0.48, 0.14, 1.00, 0.57), "10_p15_crop_a")


@register("10_p16_crop_a")
def _():
    slide_crop(16, (0.23, 0.32, 0.77, 0.76), "10_p16_crop_a")


# --------------------------------------------------------------------------- paper figures
FL, B2, IB = "2204.14198", "2301.12597", "2305.06500"


@register("10_paper_flamingo_fig3")
def _():
    paper_crop(FL, 4, (0.15, 0.075, 0.86, 0.30), "10_paper_flamingo_fig3")


@register("10_paper_flamingo_fig4")
def _():
    paper_crop(FL, 5, (0.16, 0.05, 0.86, 0.285), "10_paper_flamingo_fig4")


@register("10_paper_flamingo_fig5")
def _():
    paper_crop(FL, 23, (0.16, 0.075, 0.86, 0.345), "10_paper_flamingo_fig5")


@register("10_paper_flamingo_fig6")
def _():
    paper_crop(FL, 24, (0.10, 0.065, 0.90, 0.24), "10_paper_flamingo_fig6")


@register("10_paper_flamingo_fig7")
def _():
    paper_crop(FL, 24, (0.04, 0.325, 0.88, 0.49), "10_paper_flamingo_fig7")


@register("10_paper_blip2_fig2")
def _():
    paper_crop(B2, 3, (0.08, 0.065, 0.93, 0.215), "10_paper_blip2_fig2")


@register("10_paper_blip2_fig3")
def _():
    paper_crop(B2, 4, (0.08, 0.065, 0.93, 0.215), "10_paper_blip2_fig3")


@register("10_paper_blip2_fig4")
def _():
    paper_crop(B2, 5, (0.08, 0.06, 0.93, 0.66), "10_paper_blip2_fig4")


@register("10_paper_blip2_fig5")
def _():
    paper_crop(B2, 7, (0.50, 0.14, 0.94, 0.34), "10_paper_blip2_fig5")


@register("10_paper_blip2_fig7")
def _():
    paper_crop(B2, 13, (0.07, 0.36, 0.50, 0.545), "10_paper_blip2_fig7")


@register("10_paper_instructblip_fig3")
def _():
    paper_crop(IB, 5, (0.08, 0.08, 0.93, 0.36), "10_paper_instructblip_fig3")


# --------------------------------------------------------------------------- helper
def _lbl(ax, x, y, s, fs=9, **kw):
    return text(ax, x, y, s, fs=fs, **kw)


# --------------------------------------------------------------------------- D1: three families, same toy
@register("10_diag_g1_three_families")
def _():
    fig, ax = new_ax(15, 9.6, (0, 150), (0, 96))
    ax.set_title("같은 토이 입력(이미지 1장 = 시각 feature 6개, 글 5토큰)을 세 가지 방식으로 LLM에 연결하기", fontsize=13,
                 fontweight="bold", loc="left")
    cols = [(2, "A. 입력 줄에 이어 붙이기\n(LLaVA 계열: 선형/MLP 투영 W)"),
            (52, "B. LLM 블록 사이 cross-attention\n(Flamingo: Perceiver Resampler + gated xattn)"),
            (102, "C. Q-Former + soft prompt\n(BLIP-2: 입력 앞에 32개를 붙임)")]
    txt = ["Q", ":", "what", "animal", "?"]
    for x0, title in cols:
        box(ax, x0, 85, 46, 8, title, fc="#f4f4f4", fs=10, bold=True)
    # vision features (shared)
    for x0, _ in cols:
        _lbl(ax, x0 + 1, 7.0, "비전 인코더 출력 (6개)", fs=9, bold=True)
        token_row(ax, x0 + 1, 1.5, [f"f{i}" for i in range(1, 7)], [C["img"]] * 6, w=6.6, h=3.6, gap=0.75, fs=9)
    # ------------- A
    x0 = 2
    box(ax, x0 + 1, 11, 44, 5, "투영 W  (6개 -> 6개, 차원만 LLM에 맞춤)", fc="#ffe0b3", fs=9)
    for i in range(6):
        arrow(ax, (x0 + 4.3 + i * 7.35, 5.2), (x0 + 4.3 + i * 7.35, 11))
    box(ax, x0 + 1, 40, 44, 24, "LLM  (모든 층, self-attention)\n입력 길이 = 6 + 5 = 11\n시각 토큰도 글 토큰과 같은 줄에 선다", fc=C["llm"], fs=9)
    seqA = ["v1", "v2", "v3", "v4", "v5", "v6"] + txt
    colsA = [C["vis"]] * 6 + [C["txt"]] * 5
    token_row(ax, x0 + 0.6, 30.5, seqA, colsA, w=3.65, h=3.6, gap=0.28, fs=8)
    for i in range(6):
        arrow(ax, (x0 + 4.3 + i * 7.35, 16), (x0 + 2.5 + i * 3.93, 30.5))
    _lbl(ax, x0 + 1, 27.0, "LLM 입력 줄 (초록 = 시각, 노랑 = 글)", fs=9)
    token_row(ax, x0 + 0.6, 69.5, ["답"] + ["..."], [C["act"]] * 2, w=5, h=3.6, gap=0.5, fs=9)
    arrow(ax, (x0 + 24, 64), (x0 + 24, 69.4))
    _lbl(ax, x0 + 1, 76.5, "글 -> 시각: 글 토큰이 앞쪽 v1..v6를 self-attention으로 읽는다", fs=8.5)
    _lbl(ax, x0 + 1, 79.5, "(LLM이 모든 층에서 6개 전부를 본다. 어떤 것에 집중할지는 글 상태가 정함)", fs=8.5)
    # ------------- B
    x0 = 52
    box(ax, x0 + 1, 11, 44, 5, "Perceiver Resampler (6개 -> 3개, 토이 M = 3)", fc="#e6d4f5", fs=9)
    for i in range(6):
        arrow(ax, (x0 + 4.3 + i * 7.35, 5.2), (x0 + 4.3 + i * 7.35, 11))
    token_row(ax, x0 + 10, 19, ["r1", "r2", "r3"], [C["vis"]] * 3, w=6, h=3.6, gap=0.6, fs=9)
    for i in range(3):
        arrow(ax, (x0 + 13 + i * 6.6, 16), (x0 + 13 + i * 6.6, 19))
    _lbl(ax, x0 + 1, 24.0, "시각 토큰 r1..r3 (LLM 입력 줄에는 들어가지 않음)", fs=8.5)
    # LM stack with xattn
    for k, yy in enumerate([29, 41, 53]):
        box(ax, x0 + 1, yy, 28, 4.6, f"GATED XATTN-DENSE {k + 1}", fc=C["train"], fs=8.5)
        box(ax, x0 + 1, yy + 5.0, 28, 4.6, f"LM 블록 {k + 1} (frozen)", fc=C["frozen"], fs=8.5)
        arrow(ax, (x0 + 22, 22.6), (x0 + 30.2, yy + 2.3), color="#7b3fa0", lw=0.9, rad=-0.15 if k == 0 else 0)
    box(ax, x0 + 1, 66, 28, 4.6, "... (n번째까지 반복)", fc="#ffffff", fs=8.5)
    _lbl(ax, x0 + 31, 56, "LM 입력 줄\n= 글 5토큰만", fs=9, bold=True)
    token_row(ax, x0 + 31, 47, txt, [C["txt"]] * 5, w=2.9, h=3.6, gap=0.22, fs=7.5)
    token_row(ax, x0 + 10, 76, ["답"] + ["..."], [C["act"]] * 2, w=5, h=3.6, gap=0.5, fs=9)
    arrow(ax, (x0 + 14, 70.8), (x0 + 14, 75.9))
    _lbl(ax, x0 + 1, 82.0, "글 -> 시각: 글 상태 = query, r1..r3 = K,V. 삽입된 모든 층에서 반복해서 읽는다", fs=8.5)
    # ------------- C
    x0 = 102
    box(ax, x0 + 1, 11, 44, 5, "Q-Former (질의 2개; 토이 M = 2)\nf1..f6에 cross-attention", fc="#fff2b3", fs=9)
    for i in range(6):
        arrow(ax, (x0 + 4.3 + i * 7.35, 5.2), (x0 + 4.3 + i * 7.35, 11))
    token_row(ax, x0 + 14, 19, ["q1", "q2"], [C["vis"]] * 2, w=6, h=3.6, gap=0.6, fs=9)
    box(ax, x0 + 1, 25.5, 44, 3.6, "FC (768 -> LLM 차원)  : 글을 보지 않고 항상 같은 2개를 만든다", fc="#ffe0b3", fs=8)
    box(ax, x0 + 1, 40, 44, 24, "LLM (frozen, 층 수정 없음)\n입력 길이 = 2 + 5 = 7\n앞의 2개는 soft prompt", fc=C["llm"], fs=9)
    token_row(ax, x0 + 0.6, 33, ["p1", "p2"] + txt, [C["vis"]] * 2 + [C["txt"]] * 5, w=5.6, h=3.6, gap=0.5, fs=8)
    arrow(ax, (x0 + 17, 29.1), (x0 + 6, 33))
    token_row(ax, x0 + 18, 69.5, ["답"] + ["..."], [C["act"]] * 2, w=5, h=3.6, gap=0.5, fs=9)
    arrow(ax, (x0 + 24, 64), (x0 + 24, 69.4))
    _lbl(ax, x0 + 1, 76.5, "글 -> 시각: Q-Former는 질문을 모른다 (사전학습/제로샷).", fs=8.5)
    _lbl(ax, x0 + 1, 79.5, "LLM은 고정된 2개만 본다. 읽을 수 있는 시각 정보 = 병목", fs=8.5)
    # bottom summary strip
    return fig


# --------------------------------------------------------------------------- D2: Flamingo block diagram
@register("10_diag_g1_flamingo_blocks")
def _():
    fig, ax = new_ax(15, 9.2, (0, 150), (0, 92))
    ax.set_title("Flamingo 한 번의 forward: 모양(shape)과 학습/동결 구분 (Flamingo-80B 기준 D, 이미지 1장 가정)", fontsize=12.5,
                 fontweight="bold", loc="left")
    # legend
    box(ax, 100, 86, 5, 3, "", fc=C["frozen"]); _lbl(ax, 106, 87.5, "frozen (학습 안 함)", fs=9)
    box(ax, 100, 81.5, 5, 3, "", fc=C["train"]); _lbl(ax, 106, 83, "학습 (처음부터 초기화)", fs=9)
    # left column: vision path
    box(ax, 2, 4, 26, 10, "입력 이미지\n[3, 320, 320]\n(비디오: T 프레임, 1 FPS)", fc=C["img"], fs=9)
    box(ax, 2, 20, 26, 12, "NFNet-F6 비전 인코더\n(대조학습 사전학습,\nfrozen, 약 435M)", fc=C["frozen"], fs=9)
    arrow(ax, (15, 14), (15, 20), "")
    box(ax, 2, 38, 26, 12, "마지막 stage의 2D 격자\n[10, 10, D_v] -> flatten\n[100, D_v] (프레임당)", fc="#ffffff", fs=9)
    arrow(ax, (15, 32), (15, 38))
    box(ax, 2, 56, 26, 9, "+ 학습된 시간 임베딩\n(공간 위치 임베딩은 없음)\nflatten: [T x 100, D_v]", fc=C["train"], fs=9)
    arrow(ax, (15, 50), (15, 56))
    box(ax, 33, 56, 30, 22, "Perceiver Resampler\n6층, D = 1536, 16 head\nlatent 64개 [64, 1536]\nK,V = [시각 feature ; latent]\n(학습, 약 194M)", fc=C["train"], fs=9)
    arrow(ax, (28, 60.5), (33, 60.5))
    box(ax, 33, 38, 30, 11, "시각 토큰 X\n[64, 1536]\n(이미지 크기·프레임 수와 무관)", fc=C["vis"], fs=9)
    arrow(ax, (48, 56), (48, 49))
    _lbl(ax, 4, 69, "(D_v: NFNet-F6의 마지막 stage 채널 수.\n논문 본문에 숫자는 없음 -> 확인 불가)", fs=8.5)
    # right column: LM stack
    xs = 70
    box(ax, xs, 4, 36, 8, "글 토큰 (<image> 태그 포함)\n[L, 1]  -> 임베딩 [L, D]", fc=C["txt"], fs=9)
    ys = [16, 33, 50]
    for k, yy in enumerate(ys):
        box(ax, xs, yy, 36, 7, f"GATED XATTN-DENSE {k + 1 if k < 2 else 'n'}\nQ = 글 Y [L, D],  K,V = X [64, 1536]", fc=C["train"], fs=8.5)
        box(ax, xs, yy + 8, 36, 6, f"LM 블록 {k + 1 if k < 2 else 'n'} (Chinchilla, frozen)", fc=C["frozen"], fs=8.5)
        arrow(ax, (63, 43), (xs, yy + 3.5), color="#7b3fa0", lw=1.0, rad=0.12)
    arrow(ax, (xs + 18, 12), (xs + 18, 16))
    arrow(ax, (xs + 18, 30), (xs + 18, 33))
    arrow(ax, (xs + 18, 47), (xs + 18, 50))
    _lbl(ax, xs + 18, 31.8, ":", ha="center", fs=11)
    box(ax, xs, 68, 36, 7, "출력 로짓 [L, V] -> 다음 토큰", fc=C["act"], fs=9)
    arrow(ax, (xs + 18, 64), (xs + 18, 68))
    _lbl(ax, 108, 55, "- 삽입 빈도: 3B는 매 층,\n  9B는 4번째 층마다,\n  80B는 7번째 층마다\n- 각 gate: tanh(alpha) x (xattn 출력),\n  alpha = 0으로 시작\n- 시각 토큰은 LM 입력 줄의\n  길이(L)를 늘리지 않는다", fs=9)
    _lbl(ax, 108, 25, "학습: Resampler + GATED XATTN-DENSE만\n손실: 글 토큰의 다음 토큰 log-likelihood\n  (이미지 토큰에는 손실 없음)", fs=9)
    return fig


# --------------------------------------------------------------------------- D11: Gated xattn-dense layer with shapes
@register("10_diag_g1_gated_layer")
def _():
    fig, ax = new_ax(14, 8.2, (0, 140), (0, 82))
    ax.set_title("GATED XATTN-DENSE 한 층의 안쪽 (글 L토큰, 모델 폭 D, 시각 토큰 64개)", fontsize=12.5, fontweight="bold", loc="left")
    box(ax, 4, 3, 22, 7, "글 상태 Y  [L, D]", fc=C["txt"], fs=9.5)
    box(ax, 80, 3, 30, 7, "시각 토큰 X  [64, 1536]\n(Resampler 출력)", fc=C["vis"], fs=9)
    box(ax, 4, 17, 40, 8, "cross-attention (학습)\nQ = Y W_q [L, D]\nK = X W_k, V = X W_v  [64, D]\n점수 = Q K^T / sqrt(d)  [L, 64] (마스크 적용)", fc=C["train"], fs=8.5)
    arrow(ax, (15, 10), (15, 17))
    arrow(ax, (82, 10), (44, 21.5), rad=0.1)
    box(ax, 4, 30, 40, 5, "x tanh(alpha_xattn)   (alpha = 0으로 시작)", fc="#ffe0e0", fs=9)
    arrow(ax, (24, 25), (24, 30))
    box(ax, 4, 41, 40, 5, "잔차: Y1 = Y + tanh(a_x) x xattn(Y, X)", fc="#ffffff", fs=9)
    arrow(ax, (24, 35), (24, 41))
    arrow(ax, (5, 10), (5, 43.5), ls="--", color=C["gray"], rad=0.0)
    box(ax, 4, 52, 40, 8, "dense feed-forward (학습)\nSquared-ReLU, 은닉 4D  [L, D]", fc=C["train"], fs=8.5)
    arrow(ax, (24, 46), (24, 52))
    box(ax, 4, 64, 40, 5, "x tanh(alpha_dense)   (alpha = 0으로 시작)", fc="#ffe0e0", fs=9)
    arrow(ax, (24, 60), (24, 64))
    box(ax, 56, 41, 40, 5, "잔차: Y2 = Y1 + tanh(a_d) x ffw(Y1)", fc="#ffffff", fs=9)
    arrow(ax, (44, 66.5), (56, 46), rad=-0.1)
    box(ax, 56, 52, 40, 8, "원래 LM 블록 (frozen)\nself-attention (causal) + FFN", fc=C["frozen"], fs=9)
    arrow(ax, (76, 46), (76, 52))
    box(ax, 56, 64, 40, 5, "출력: 시각 정보가 섞인 글 상태 [L, D]", fc=C["act"], fs=9)
    arrow(ax, (76, 60), (76, 64))
    _lbl(ax, 100, 35, "alpha = 0이면\ntanh(alpha) = 0\n-> 새 층의 기여가 0\n-> 학습 시작 시점에\n   LM 출력 = 원래 LM", fs=9.5, bold=True)
    _lbl(ax, 100, 20, "읽는 주체: Y (글 상태)가 query\n-> 같은 이미지라도 글의 현재 상태에\n   따라 읽는 부분이 달라진다.\n이 층이 n번 반복된다.", fs=9)
    return fig


# --------------------------------------------------------------------------- D3: resampler toy
@register("10_diag_g1_resampler_toy")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Xf = np.array([[1.0, 0.0], [0.8, 0.6], [0.0, 1.0], [-0.6, 0.8], [-1.0, 0.0], [0.0, -1.0]])
    lat = np.array([[1.0, 0.5], [-0.5, 1.0]])
    d = 2
    KV = np.vstack([Xf, lat])
    S = lat @ KV.T / math.sqrt(d)
    e = np.exp(S - S.max(1, keepdims=True))
    A = e / e.sum(1, keepdims=True)
    out = A @ KV
    fig = plt.figure(figsize=(14, 5.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 2.1, 1.05], wspace=0.28)
    ax0 = fig.add_subplot(gs[0, 0])
    ax0.axis("off")
    ax0.set_title("입력 (d = 2)", fontsize=11, fontweight="bold", loc="left")
    rows = [f"f{i + 1} = ({x[0]:+.1f}, {x[1]:+.1f})" for i, x in enumerate(Xf)] + ["", "latent (학습되는 query)"] + \
           [f"l{i + 1} = ({x[0]:+.1f}, {x[1]:+.1f})" for i, x in enumerate(lat)]
    for i, r in enumerate(rows):
        ax0.text(0.02, 0.92 - i * 0.092, r, fontsize=10.5, va="center", transform=ax0.transAxes,
                 fontweight="bold" if r.startswith("latent") else "normal")
    ax0.text(0.02, 0.02, "K = V = [f1..f6 ; l1, l2]  (8개)\nQ = [l1, l2]  (2개)\n투영 W는 항등으로 단순화", fontsize=9.5,
             transform=ax0.transAxes, va="bottom", color="#444444")
    ax1 = fig.add_subplot(gs[0, 1])
    ax1.set_title("어텐션 가중치 softmax(Q K^T / sqrt(2))  [2 x 8]", fontsize=11, fontweight="bold", loc="left")
    ax1.imshow(A, cmap="Blues", vmin=0, vmax=0.35, aspect="auto")
    for i in range(2):
        for j in range(8):
            ax1.text(j, i, f"{A[i, j]:.3f}", ha="center", va="center", fontsize=10.5, color="black")
    ax1.set_xticks(range(8))
    ax1.set_xticklabels(["f1", "f2", "f3", "f4", "f5", "f6", "l1", "l2"], fontsize=10.5)
    ax1.set_yticks(range(2))
    ax1.set_yticklabels(["l1 (query)", "l2 (query)"], fontsize=10.5)
    ax1.axvline(5.5, color="#d62728", lw=2.0)
    ax1.text(2.5, 1.62, "시각 feature 6개", ha="center", fontsize=9.5, color="#d62728")
    ax1.text(6.5, 1.62, "latent 자신 2개", ha="center", fontsize=9.5, color="#d62728")
    ax1.set_ylim(1.9, -0.5)
    ax1.set_xlabel(f"행 합계: {A.sum(1)[0]:.0f}, {A.sum(1)[1]:.0f}   |   feature 쪽 가중치 합 {A[0, :6].sum():.3f}, {A[1, :6].sum():.3f}", fontsize=9.5)
    ax2 = fig.add_subplot(gs[0, 2])
    ax2.axis("off")
    ax2.set_title("출력", fontsize=11, fontweight="bold", loc="left")
    lines = ["어텐션 출력 = A V  [2 x 2]", f"  o1 = ({out[0, 0]:+.4f}, {out[0, 1]:+.4f})", f"  o2 = ({out[1, 0]:+.4f}, {out[1, 1]:+.4f})", "",
             "잔차 후 x + o:", f"  l1' = ({lat[0, 0] + out[0, 0]:+.4f}, {lat[0, 1] + out[0, 1]:+.4f})",
             f"  l2' = ({lat[1, 0] + out[1, 0]:+.4f}, {lat[1, 1] + out[1, 1]:+.4f})", "",
             "특징 개수가 6이든 100이든", "출력은 항상 [2 x 2]", "(실제: [64 x 1536])"]
    for i, r in enumerate(lines):
        ax2.text(0.0, 0.93 - i * 0.087, r, fontsize=10, va="center", transform=ax2.transAxes,
                 fontweight="bold" if i in (0, 4, 8, 9, 10) else "normal")
    fig.suptitle("Perceiver Resampler 토이: N = 6 feature, M = 2 latent (직접 계산)", fontsize=13, fontweight="bold", x=0.01, ha="left")
    return fig


# --------------------------------------------------------------------------- D4: flamingo mask
@register("10_diag_g1_flamingo_mask")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    toks = ["<BOS>", "<image>1", "A", "dog", ".", "<EOC>", "<image>2", "A", "cat", ".", "<EOC>"]
    phi = []
    cur = 0
    for t in toks:
        if t == "<image>1":
            cur = 1
        if t == "<image>2":
            cur = 2
        phi.append(cur)
    vp = 3
    M = np.zeros((len(toks), 2 * vp), int)
    for i, p in enumerate(phi):
        if p > 0:
            M[i, (p - 1) * vp:p * vp] = 1
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 6.4), gridspec_kw=dict(width_ratios=[1.0, 1.15], wspace=0.5))
    a1.imshow(M, cmap="Greens", vmin=0, vmax=1.4, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            a1.text(j, i, "1" if M[i, j] else "0", ha="center", va="center", fontsize=10, color="black" if M[i, j] else "#999999")
    a1.set_xticks(range(6))
    a1.set_xticklabels(["v1.1", "v1.2", "v1.3", "v2.1", "v2.2", "v2.3"], fontsize=10)
    a1.set_yticks(range(len(toks)))
    a1.set_yticklabels([f"{t}   (phi={p})" for t, p in zip(toks, phi)], fontsize=10)
    a1.xaxis.tick_top()
    a1.axvline(2.5, color="#d62728", lw=2)
    a1.set_title("글 토큰(행) -> 시각 토큰(열) cross-attention 마스크\n(토이: 이미지당 시각 토큰 3개, 실제는 64개)", fontsize=11, fontweight="bold", loc="left", pad=28)
    a1.set_xlabel(f"허용 칸 {M.sum()} / 전체 {M.size}   (가장 최근 이미지만)  vs  앞의 이미지를 모두 본다면 "
                  f"{sum(vp * p for p in phi)}칸", fontsize=9.5)
    # right: sequence & text self-attn causal
    n = len(toks)
    C2 = np.tril(np.ones((n, n), int))
    a2.imshow(C2, cmap="Blues", vmin=0, vmax=1.6, aspect="auto")
    for i in range(n):
        for j in range(n):
            if C2[i, j]:
                a2.text(j, i, "1", ha="center", va="center", fontsize=8, color="black")
    a2.set_xticks(range(n))
    a2.set_xticklabels(toks, rotation=60, ha="left", fontsize=9)
    a2.set_yticks(range(n))
    a2.set_yticklabels(toks, fontsize=9)
    a2.xaxis.tick_top()
    a2.set_title("같은 시퀀스의 LM self-attention (causal, 글 11토큰끼리)\n이전 이미지의 영향은 여기서 간접 전달", fontsize=11, fontweight="bold", loc="left", pad=28)
    a2.set_xlabel(f"허용 칸 {int(C2.sum())} / {C2.size}", fontsize=9.5)
    return fig


# --------------------------------------------------------------------------- D5: tanh gate
@register("10_diag_g1_tanh_gate")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(14.5, 4.8), gridspec_kw=dict(wspace=0.38))
    al = np.linspace(-4, 4, 400)
    a.plot(al, np.tanh(al), color="#1f77b4", lw=2.5)
    for v in [0.0, 0.5, 2.0]:
        a.plot([v], [math.tanh(v)], "o", color="#d62728", ms=8)
        a.annotate(f"alpha={v}\ntanh={math.tanh(v):.3f}", (v, math.tanh(v)), textcoords="offset points", xytext=(8, -26 if v == 0 else 6), fontsize=9.5)
    a.axhline(0, color="#999999", lw=0.8)
    a.axvline(0, color="#999999", lw=0.8)
    a.set_xlabel("alpha (층마다 하나인 학습 스칼라)", fontsize=10)
    a.set_ylabel("gate = tanh(alpha)", fontsize=10)
    a.set_title("gate 곡선: alpha = 0에서 시작", fontsize=11, fontweight="bold", loc="left")
    y = np.array([1.0, -0.5])
    f = np.array([0.8, 0.6])
    al_list = [0.0, 0.5, 2.0]
    outs = [y + math.tanh(v) * f for v in al_list]
    xs = np.arange(2)
    w = 0.2
    b.bar(xs - 1.5 * w, y, w, color="#bbbbbb", label="입력 y (잔차)")
    for k, (v, o) in enumerate(zip(al_list, outs)):
        b.bar(xs + (k - 0.5) * w, o, w, label=f"alpha={v}: 출력", color=["#9ecae1", "#4292c6", "#08519c"][k])
        for i in range(2):
            b.text(xs[i] + (k - 0.5) * w, o[i] + (0.04 if o[i] >= 0 else -0.12), f"{o[i]:.2f}", ha="center", fontsize=8.5)
    b.set_xticks(xs)
    b.set_xticklabels(["성분 1", "성분 2"], fontsize=10)
    b.axhline(0, color="#666666", lw=0.8)
    b.legend(fontsize=8.5, loc="upper right")
    b.set_title("출력 = y + tanh(alpha) x f(y, x)\n(f = (0.8, 0.6))", fontsize=11, fontweight="bold", loc="left")
    # gradients
    wv, u, yv, t = 0.7, 1.0, 1.0, 2.0
    vals = []
    for av in [0.0, 0.5]:
        o = yv + math.tanh(av) * wv * u
        d = o - t
        vals.append((d * math.tanh(av) * u, d * (1 - math.tanh(av) ** 2) * wv * u))
    cats = ["dL/dw\n(xattn 가중치)", "dL/dalpha\n(gate)"]
    x2 = np.arange(2)
    c.bar(x2 - 0.18, [abs(vals[0][0]), abs(vals[0][1])], 0.36, color="#fdae6b", label="alpha = 0 (시작)")
    c.bar(x2 + 0.18, [abs(vals[1][0]), abs(vals[1][1])], 0.36, color="#e6550d", label="alpha = 0.5")
    for i in range(2):
        c.text(x2[i] - 0.18, abs(vals[0][i]) + 0.01, f"{abs(vals[0][i]):.3f}", ha="center", fontsize=9.5)
        c.text(x2[i] + 0.18, abs(vals[1][i]) + 0.01, f"{abs(vals[1][i]):.3f}", ha="center", fontsize=9.5)
    c.set_xticks(x2)
    c.set_xticklabels(cats, fontsize=10)
    c.set_ylabel("기울기 크기 |.|", fontsize=10)
    c.legend(fontsize=9)
    c.set_title("alpha = 0에서도 gate는 학습된다\n(스칼라 토이: y=1, w=0.7, u=1, 목표 2)", fontsize=11, fontweight="bold", loc="left")
    return fig


# --------------------------------------------------------------------------- D6: Q-Former masks
def _qmasks(nq, nt):
    n = nq + nt
    itc = np.zeros((n, n), int)
    itc[:nq, :nq] = 1
    itc[nq:, nq:] = 1
    itm = np.ones((n, n), int)
    itg = np.zeros((n, n), int)
    itg[:nq, :nq] = 1
    itg[nq:, :nq] = 1
    for i in range(nt):
        itg[nq + i, nq:nq + i + 1] = 1
    return itc, itm, itg


@register("10_diag_g1_qformer_masks")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    labels = ["Q1", "Q2", "T1", "T2", "T3"]
    itc, itm, itg = _qmasks(2, 3)
    ms = [("ITC  (uni-modal mask)", itc, "query끼리, 글끼리만\nquery와 글은 서로 못 본다"),
          ("ITM  (bi-directional mask)", itm, "전부 전부를 본다\n(query가 글도 읽는다)"),
          ("ITG  (multimodal causal mask)", itg, "query는 query만 / 글은 모든 query +\n자기 앞 글 토큰 (미래 글은 못 봄)")]
    fig, axs = plt.subplots(1, 3, figsize=(14.5, 5.4), gridspec_kw=dict(wspace=0.35))
    for ax, (ttl, M, sub) in zip(axs, ms):
        ax.imshow(M, cmap="Greens", vmin=0, vmax=1.4)
        for i in range(5):
            for j in range(5):
                ax.text(j, i, str(M[i, j]), ha="center", va="center", fontsize=12, color="black" if M[i, j] else "#aaaaaa")
        ax.set_xticks(range(5))
        ax.set_xticklabels(labels, fontsize=11)
        ax.set_yticks(range(5))
        ax.set_yticklabels(labels, fontsize=11)
        ax.xaxis.tick_top()
        ax.axhline(1.5, color="#d62728", lw=1.8)
        ax.axvline(1.5, color="#d62728", lw=1.8)
        ax.set_title(f"{ttl}\n허용 칸 {M.sum()} / 25", fontsize=11, fontweight="bold", loc="left", pad=30)
        ax.set_xlabel(sub, fontsize=9.5)
    fig.suptitle("Q-Former 3종 self-attention 마스크 토이 (행 = 보는 쪽, 열 = 보이는 쪽, 1 = 허용; query 2개 + 글 3토큰)", fontsize=12, fontweight="bold", x=0.01, ha="left", y=1.03)
    return fig


# --------------------------------------------------------------------------- D7: Q-Former block diagram
@register("10_diag_g1_qformer_blocks")
def _():
    fig, ax = new_ax(15, 9, (0, 150), (0, 90))
    ax.set_title("Q-Former 구조와 한 번의 계산 (BLIP-2, 이미지 224 x 224, ViT-g/14 기준)", fontsize=12.5, fontweight="bold", loc="left")
    box(ax, 3, 3, 24, 10, "입력 이미지\n[3, 224, 224]", fc=C["img"], fs=9.5)
    box(ax, 3, 19, 24, 12, "ViT-g/14 (frozen)\n마지막 층 제거,\n끝에서 두 번째 층 출력", fc=C["frozen"], fs=9)
    arrow(ax, (15, 13), (15, 19))
    box(ax, 3, 37, 24, 12, "이미지 feature\n[257, 1408]\n= 16 x 16 패치 + CLS\n(논문 예: ViT-L은 [257, 1024])", fc="#ffffff", fs=9)
    arrow(ax, (15, 31), (15, 37))
    # Q-Former box
    ax.add_patch(__import__("matplotlib").patches.FancyBboxPatch((36, 4), 84, 76, boxstyle="round,pad=0,rounding_size=1", fc="#fffbe6", ec="#b8860b", lw=2))
    _lbl(ax, 78, 77, "Q-Former  (BERT-base로 초기화, 12 블록 x N=12, 학습)", fs=10.5, bold=True, ha="center")
    box(ax, 40, 6, 24, 7, "학습되는 query\n[32, 768]", fc=C["vis"], fs=9.5)
    box(ax, 92, 6, 24, 7, "글 (ITC/ITM/ITG 때만)\n[L, 768]", fc=C["txt"], fs=9.5)
    box(ax, 40, 22, 76, 9, "Self-Attention  (query와 글이 같은 가중치를 공유, 마스크로 접근 제어)", fc="#ffe0b3", fs=9.5)
    arrow(ax, (52, 13), (52, 22))
    arrow(ax, (104, 13), (104, 22))
    box(ax, 40, 37, 36, 9, "Cross-Attention (학습, 새로 초기화)\n[2개 블록마다 1개]  Q = query [32, 768]\nK,V = 이미지 feature [257, 768 투영]", fc=C["train"], fs=8.5)
    arrow(ax, (52, 31), (52, 37))
    arrow(ax, (27, 43), (40, 43), color=C["blue"], lw=2)
    box(ax, 40, 52, 36, 8, "Feed-Forward (query용)\n[32, 768] -> 3072 -> 768", fc="#ffffff", fs=9)
    arrow(ax, (52, 46), (52, 52))
    box(ax, 80, 37, 36, 9, "(cross-attention은 query만 사용;\n글 토큰은 이미지 feature를 직접 못 본다)", fc="#f6f6f6", fs=9)
    box(ax, 80, 52, 36, 8, "Feed-Forward (글용, 별도 가중치)\n[L, 768] -> 3072 -> 768", fc="#ffffff", fs=9)
    arrow(ax, (104, 31), (104, 52))
    box(ax, 40, 65, 36, 8, "출력 Z  [32, 768]\n(= 이미지의 32개 요약)", fc=C["act"], fs=9.5, bold=True)
    arrow(ax, (58, 60), (58, 65))
    box(ax, 80, 65, 36, 8, "글 출력 [L, 768]\n(ITC: [CLS] 임베딩 t)", fc="#ffffff", fs=9)
    arrow(ax, (98, 60), (98, 65))
    _lbl(ax, 123, 62, "2단계(생성)에서는\n글 경로를 쓰지 않는다:\nquery 경로만 사용\n(공식 구현은 글용\nFFN과 단어 임베딩을\n제거함)", fs=9)
    _lbl(ax, 123, 28, "크기 비교:\n257 x 1408 = 361,856개 값\n   -> 32 x 768 = 24,576개 값\n(약 14.7분의 1;\n토큰 수는 257 -> 32,\n약 8분의 1)", fs=9)
    return fig


# --------------------------------------------------------------------------- D8: BLIP-2 stage 2 sequence layout
@register("10_diag_g1_blip2_stage2")
def _():
    fig, ax = new_ax(15, 8.8, (0, 150), (0, 88))
    ax.set_title("BLIP-2 2단계(생성 학습): 입력 줄 배치와 손실이 걸리는 곳", fontsize=12.5, fontweight="bold", loc="left")
    # --- OPT
    _lbl(ax, 2, 83, "(a) 디코더형 LLM (OPT): 한 줄, 언어 모델링 손실", fs=10.5, bold=True)
    box(ax, 2, 62, 36, 8, "Q-Former 출력 Z  [32, 768]", fc=C["vis"], fs=9.5)
    box(ax, 2, 50, 36, 7, "FC (선형)  768 -> d_LLM\n(OPT-2.7B는 2560, OPT-6.7B는 4096)", fc="#ffe0b3", fs=8.5)
    arrow(ax, (20, 62), (20, 57))
    pos = token_row(ax, 46, 62, ["p1", "p2", "...", "p32"], [C["vis"]] * 4, w=6.5, h=4, gap=0.5, fs=9)
    pos2 = token_row(ax, 74, 62, ["Question:", "what", "is", "...?", "Answer:"], [C["txt"]] * 5, w=9, h=4, gap=0.5, fs=8)
    pos3 = token_row(ax, 124, 62, ["sun", "glasses"], [C["act"]] * 2, w=11, h=4, gap=0.5, fs=8.5)
    arrow(ax, (38, 53.5), (46, 62), rad=-0.1)
    _lbl(ax, 46, 58.2, "soft prompt: 32개, 글 앞에 붙음 (손실 없음)", fs=8.5, color="#2a7a2a")
    _lbl(ax, 74, 58.2, "프롬프트(손실 없음)", fs=8.5, color="#8a6d00")
    _lbl(ax, 124, 58.2, "정답 글(손실 있음)", fs=8.5, color="#b03060")
    box(ax, 46, 40, 104, 12, "LLM (frozen, causal mask)\n입력 [32 + 프롬프트 + 정답, d_LLM]   각 칸은 앞쪽 칸만 본다 -> 글 토큰은 32개 soft prompt를 볼 수 있지만, soft prompt는 질문을 못 본다", fc=C["llm"], fs=8.8)
    _lbl(ax, 46, 36.0, "손실 = 정답 글 토큰의 다음 토큰 cross-entropy 합 (soft prompt와 프롬프트 위치의 label은 무시)", fs=9)
    # --- FlanT5
    _lbl(ax, 2, 28, "(b) 인코더-디코더형 LLM (FlanT5): prefix 언어 모델링 손실", fs=10.5, bold=True)
    token_row(ax, 4, 17.5, ["p1", "...", "p32"], [C["vis"]] * 3, w=6.5, h=4, gap=0.5, fs=9)
    token_row(ax, 30, 17.5, ["prefix", "text"], [C["txt"]] * 2, w=9, h=4, gap=0.5, fs=8.5)
    box(ax, 4, 6, 46, 8, "LLM 인코더 (frozen, 양방향)\n입력 = [32 soft prompt ; prefix text]", fc=C["llm"], fs=8.8)
    arrow(ax, (27, 17.5), (27, 14))
    token_row(ax, 90, 17.5, ["suffix", "text"], [C["act"]] * 2, w=11, h=4, gap=0.5, fs=8.5)
    box(ax, 62, 6, 46, 8, "LLM 디코더 (frozen)\n목표 = suffix text (손실 있음)", fc=C["llm"], fs=8.8)
    arrow(ax, (50, 10), (62, 10), "인코더 출력\n(cross-attn)", off=(0, 1.0))
    arrow(ax, (95, 17.5), (95, 14))
    _lbl(ax, 112, 14, "ViT/Q-Former/FC는 둘 다 같다:\n바뀌는 것은 FC의 출력 차원\n(FlanT5-XL 2048, XXL 4096)\nd_LLM 값은 공개 모델 설정 기준(추정)", fs=8.5)
    return fig


# --------------------------------------------------------------------------- D9: where text steers vision
@register("10_diag_g1_text_steers_vision")
def _():
    fig, ax = new_ax(15, 10, (0, 150), (0, 100))
    ax.set_title("글(질문)이 시각 정보를 읽는 방식에 영향을 주는 지점: 네 가지 모델/설정 비교", fontsize=12.5, fontweight="bold", loc="left")
    lanes = [
        (84, "Flamingo", "삽입된 모든 gated xattn 층 (3B: 24곳, 9B: 10곳, 80B: 12곳)", "글 상태가 query -> 층마다 다시 읽음\n읽는 대상 = 64개 시각 토큰(고정)",
         "깊은 층일수록 글 상태가 풍부 -> 질문에 맞는 부분을 반복 조회", "64토큰 요약 자체는 질문과 무관 (Resampler는 글을 못 봄)"),
        (62, "BLIP-2 (사전학습 / 제로샷)", "Q-Former 안에서는 글이 없다 (2단계 입력 = 이미지뿐)",
         "LLM이 받는 32개는 질문과 무관하게 항상 같다\nLLM self-attention이 그 32개를 읽을 뿐", "요약이 질문에 맞게 바뀌지 않음 -> 병목", "대신 LLM 층/입력 줄 길이 유지, LLM 완전 frozen"),
        (40, "BLIP-2 VQA 미세조정 / InstructBLIP", "Q-Former self-attention에 질문 토큰을 함께 넣는다",
         "질문이 query와 self-attention -> cross-attention이\n질문에 맞는 이미지 영역을 보도록 유도", "요약 32개가 질문마다 달라짐 (instruction-aware)", "질문마다 Q-Former를 다시 돌려야 함 (이미지 캐시가 질문에 묶임)"),
        (18, "입력 이어 붙이기 (LLaVA 계열; 3.5절)", "LLM 모든 층의 self-attention",
         "시각 토큰 전체가 입력 줄에 있다 -> 글 토큰이 매 층에서 query\n단, 시각 토큰은 글보다 앞에 있으면 질문을 못 봄(causal)", "요약 없이 원본 feature 사용(576개 등) -> 세부 보존", "시퀀스 길이와 비용이 이미지 크기에 비례"),
    ]
    heads = ["모델/설정", "글이 영향을 주는 지점", "무엇이 일어나는가", "강조", "희생/비용"]
    xs = [2, 24, 58, 100]
    ws = [21, 33, 41, 48]
    box(ax, 2, 92, 146, 5, "", fc="#eeeeee")
    for x, h in zip([2, 24, 58, 100], ["모델 / 설정", "글이 시각 읽기에 끼어드는 지점", "무엇이 일어나는가", "강조  /  희생"]):
        _lbl(ax, x + 0.5, 94.5, h, fs=10, bold=True)
    for y0, name, where, what, emph, sacr in lanes:
        h = 19
        box(ax, 2, y0 - h + 7, 21, h - 1, name, fc="#e8f0fe", fs=9.5, bold=True)
        box(ax, 24, y0 - h + 7, 33, h - 1, where, fc="#ffffff", fs=8.8)
        box(ax, 58, y0 - h + 7, 41, h - 1, what, fc="#ffffff", fs=8.8)
        box(ax, 100, y0 - h + 7, 48, h - 1, "강조: " + emph + "\n희생: " + sacr, fc="#ffffff", fs=8.6)
    return fig


# --------------------------------------------------------------------------- D10: sequence length vs number of images
@register("10_diag_g1_token_budget")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    n = np.arange(1, 33)
    text_len = 20
    fig, ax = plt.subplots(1, 2, figsize=(14, 5.4), gridspec_kw=dict(wspace=0.28))
    a = ax[0]
    a.plot(n, 576 * n + text_len, label="이어 붙이기, 이미지당 576토큰 (LLaVA-1.5 형태)", color="#d62728", lw=2.2)
    a.plot(n, 256 * n + text_len, label="이어 붙이기, 이미지당 256토큰 (224px ViT-L/14 패치)", color="#ff7f0e", lw=2.2)
    a.plot(n, 32 * n + text_len, label="BLIP-2: 이미지당 32토큰 (입력 줄에 붙임)", color="#2ca02c", lw=2.2)
    a.plot(n, np.full_like(n, text_len), label="Flamingo: LM 입력 줄은 글만 (시각은 cross-attn)", color="#1f77b4", lw=2.2)
    a.set_yscale("log")
    a.set_xlabel("프롬프트에 들어간 이미지 수 N (글 20토큰 가정)", fontsize=10)
    a.set_ylabel("LLM self-attention 입력 길이 (토큰)", fontsize=10)
    a.set_title("LLM 입력 줄 길이", fontsize=11.5, fontweight="bold", loc="left")
    a.legend(fontsize=8.8, loc="lower right")
    a.grid(alpha=0.3)
    for k in [1, 8, 32]:
        a.text(k, 576 * k + text_len, f"{576 * k + text_len:,}", fontsize=8.5, va="bottom", color="#d62728")
        a.text(k, 32 * k + text_len, f"{32 * k + text_len:,}", fontsize=8.5, va="bottom", color="#2ca02c")
    b = ax[1]
    # Flamingo cross-attn cost per text token: 64 (just one image) regardless of N
    b.plot(n, np.full_like(n, 64), color="#1f77b4", lw=2.2, label="Flamingo: 글 토큰 하나가 읽는 시각 토큰 수 (마스크로 최근 이미지 1장 = 64)")
    b.plot(n, 64 * n, color="#9467bd", lw=2.2, ls="--", label="(가정) 앞의 이미지를 모두 읽는다면: 64 x N")
    b.plot(n, 32 * n, color="#2ca02c", lw=2.2, label="BLIP-2: soft prompt 전체 32 x N")
    b.set_xlabel("프롬프트에 들어간 이미지 수 N", fontsize=10)
    b.set_ylabel("글 토큰 하나가 (cross/self)-attention으로 읽는 시각 토큰 수", fontsize=9.5)
    b.set_title("글 토큰당 읽는 시각 토큰 수", fontsize=11.5, fontweight="bold", loc="left")
    b.legend(fontsize=8.5, loc="upper left")
    b.grid(alpha=0.3)
    fig.suptitle("연결 방식에 따른 비용 곡선 (직접 계산, 일)", fontsize=12.5, fontweight="bold", x=0.01, ha="left", y=1.02)
    return fig


# --------------------------------------------------------------------------- D12: few-shot prompt layout (Flamingo)
@register("10_diag_g1_flamingo_fewshot")
def _():
    fig, ax = new_ax(15, 6.2, (0, 150), (0, 62))
    ax.set_title("Flamingo의 few-shot 프롬프트 (VQA, 지원 예시 2개 + 질의 1개)와 추론 방식", fontsize=12.5, fontweight="bold", loc="left")
    seq = [("<BOS>", C["white"], 7), ("<image>", C["img"], 9), ("Question: What's the cat wearing? Answer: sunglasses", C["txt"], 40), ("<EOC>", C["white"], 7),
           ("<image>", C["img"], 9), ("Question: How many animals? Answer: 3", C["txt"], 30), ("<EOC>", C["white"], 7),
           ("<image>", C["img"], 9), ("Question: What is on the water? Answer:", C["act"], 35)]
    x = 2
    # two rows
    rows = [seq[:4], seq[4:]]
    y = 42
    for r in rows:
        x = 2
        for lab, col, w in r:
            box(ax, x, y, w, 6, lab, fc=col, fs=8.8)
            x += w + 0.8
        y -= 9
    _lbl(ax, 2, 29, "지원 예시 1 (이미지 + 정답)", fs=9, color="#555555")
    _lbl(ax, 2, 26, "지원 예시 2 (이미지 + 정답)  ->  질의 이미지 + 질문, 답 칸은 비워 둠", fs=9, color="#555555")
    box(ax, 2, 12, 60, 8, "열린 답변(open-ended): 질의 뒤에서 빔서치 (beam 3)로\n글을 생성, 첫 <EOC>가 나오면 중단", fc="#f4f4f4", fs=9)
    box(ax, 66, 12, 60, 8, "닫힌 답변(close-ended): 후보 답을 각각 붙인 뒤\nlog-likelihood로 순위를 매김", fc="#f4f4f4", fs=9)
    _lbl(ax, 2, 6, "가중치 갱신 없음(in-context): 예시를 늘려도 gradient step은 없다. 학습 때 본 이미지는 시퀀스당 최대 5개였지만\n평가에서는 최대 32 shot까지 사용 (논문). VisDial은 프롬프트가 길어 16 shot으로 제한.", fs=9)
    return fig
