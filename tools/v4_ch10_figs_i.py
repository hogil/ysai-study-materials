#!/usr/bin/env python
"""Chapter 10 figures, chunk I (written by the coordinator): video VLMs (section 5).
Run via tools/v4_ch10_figs.py --only 10_diag_i_  (or 10_p30 / 10_paper_<name> for crops). Python: `python -P`."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # noqa: F401,F403
import numpy as np


@register("10_p30_crop_a")
def _():
    slide_crop(30, (0.50, 0.17, 0.99, 0.75), "10_p30_crop_a")


@register("10_paper_llamavid_fig2")
def _():
    paper_crop("2311.17043", 3, (0.07, 0.055, 0.93, 0.31), "10_paper_llamavid_fig2")


@register("10_paper_tome_fig1")
def _():
    paper_crop("2210.09461", 3, (0.10, 0.07, 0.92, 0.28), "10_paper_tome_fig1")


@register("10_paper_tome_fig6")
def _():
    paper_crop("2210.09461", 9, (0.09, 0.37, 0.52, 0.56), "10_paper_tome_fig6")


@register("10_paper_chatunivi_fig3")
def _():
    paper_crop("2311.08046", 3, (0.07, 0.06, 0.93, 0.485), "10_paper_chatunivi_fig3")


@register("10_paper_mrope_survey_fig1")
def _():
    paper_crop("2510.23095", 3, (0.08, 0.40, 0.93, 0.665), "10_paper_mrope_survey_fig1")


@register("10_diag_i_budget")
def _():
    plt = setup_mpl()
    frames = np.array([8, 16, 32, 64, 128])
    series = [("프레임당 576 (LLaVA-1.5 그대로)", 576, "#d62728"), ("2 x 2 풀링 후 144", 144, "#fd8d3c"),
              ("프레임당 64 (Flamingo식)", 64, "#6baed6"), ("프레임당 2 (LLaMA-VID)", 2, "#2ca02c")]
    fig, axs = plt.subplots(1, 2, figsize=(14, 5.2))
    for name, k, col in series:
        axs[0].plot(frames, frames * k, marker="o", label=name, color=col)
        axs[1].plot(frames, frames * k * 0.5 / 1024, marker="o", label=name, color=col)
    for a in axs:
        a.set_xscale("log", base=2)
        a.set_yscale("log")
        a.set_xticks(frames)
        a.set_xticklabels(frames)
        a.set_xlabel("프레임 수")
        a.grid(alpha=0.3)
    axs[0].set_ylabel("시각 토큰 수")
    axs[0].set_title("토큰 = 프레임당 토큰 x 프레임 수 (일)", fontsize=10.5, fontweight="bold")
    axs[0].axhline(36864, color="gray", ls="--")
    axs[0].text(8.5, 40000, "슬라이드 p27: 576 x 64 = 36,864", fontsize=9)
    axs[1].set_ylabel("KV cache (GiB, 7B MHA fp16, 토큰당 0.5 MiB)")
    axs[1].set_title("같은 토큰 수의 KV cache (시각 토큰만)", fontsize=10.5, fontweight="bold")
    axs[1].axhline(18, color="gray", ls="--")
    axs[1].text(8.5, 20, "36,864토큰 = 18 GiB", fontsize=9)
    axs[0].legend(fontsize=8.5, loc="lower right")
    fig.tight_layout()
    print("budget 64x576", 64 * 576, 64 * 576 * 0.5 / 1024)
    return fig


@register("10_diag_i_sampling")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(4, 1, figsize=(13, 6.2), sharex=True)
    T = 60
    ev = (23.0, 24.2)   # a 1.2 s event
    rows = [("균등 8프레임 (간격 7.5 s)", np.linspace(3.75, T - 3.75, 8)),
            ("균등 32프레임 (간격 1.875 s)", np.linspace(0.94, T - 0.94, 32)),
            ("키프레임: 질문과 가까운 구간을 촘촘히 (예시 가정)", np.concatenate([np.linspace(2, 18, 3), np.linspace(21, 27, 9), np.linspace(35, 58, 4)])),
            ("동적 FPS: 움직임 많은 구간은 높은 fps (예시 가정)", np.concatenate([np.arange(0, 20, 4), np.arange(20, 28, 0.5), np.arange(28, 60, 4)]))]
    for a, (name, ts) in zip(axs, rows):
        a.axvspan(*ev, color="#ffd1d1", alpha=0.9)
        a.vlines(ts, 0, 1, color="#1f77b4", lw=1.4)
        hit = ((ts >= ev[0]) & (ts <= ev[1])).sum()
        a.set_yticks([])
        a.set_title(f"{name}: 총 {len(ts)}프레임, 사건 구간(분홍) 안의 프레임 {hit}개", fontsize=9.5, loc="left")
    axs[-1].set_xlabel("영상 시간 (초), 60초 영상, 1.2초짜리 사건 (일)")
    fig.tight_layout()
    return fig


def _tome_toy():
    X = np.array([[1.0, 0.0], [0.9, 0.2], [0.0, 1.0], [0.1, 0.9], [-1.0, 0.0], [0.95, 0.1]])
    names = ["t1", "t2", "t3", "t4", "t5", "t6"]
    A, B = [0, 2, 4], [1, 3, 5]            # alternate split: odd/even positions
    Xn = X / np.linalg.norm(X, axis=1, keepdims=True)
    S = Xn[A] @ Xn[B].T                    # cosine, rows A, cols B
    best = S.argmax(axis=1)
    score = S.max(axis=1)
    r = 2
    order = np.argsort(-score)[:r]         # merge the r most similar A tokens into their best B partner
    merged = X.copy()
    size = np.ones(6)
    keep = set(range(6))
    for ai in order:
        a, b = A[ai], B[best[ai]]
        merged[b] = (merged[b] * size[b] + merged[a] * size[a]) / (size[a] + size[b])
        size[b] += size[a]
        keep.discard(a)
    return X, names, S, best, score, order, merged, size, sorted(keep), A, B


@register("10_diag_i_pool_tome")
def _():
    plt = setup_mpl()
    X, names, S, best, score, order, merged, size, keep, A, B = _tome_toy()
    fig, axs = plt.subplots(1, 3, figsize=(16, 4.9), gridspec_kw={"width_ratios": [1.15, 1.15, 1]})
    a = axs[0]
    g = np.array([[1, 3, 2, 0], [1, 1, 4, 4], [0, 2, 3, 3], [2, 2, 1, 1]], float)
    pooled = g.reshape(2, 2, 2, 2).mean(axis=(1, 3))
    a.imshow(g, cmap="Blues", vmin=0, vmax=5)
    for i in range(4):
        for j in range(4):
            a.text(j, i, f"{g[i, j]:.0f}", ha="center", va="center", fontsize=11)
    for k in (1.5,):
        a.axhline(k, color="#d62728", lw=2)
        a.axvline(k, color="#d62728", lw=2)
    a.set_title("(a) 2 x 2 평균 풀링: 4 x 4 -> 2 x 2 (토큰 16 -> 4)", fontsize=10, fontweight="bold")
    a.set_xticks([]); a.set_yticks([])
    a.text(0, 4.35, "풀링 결과 = " + str(pooled.tolist()) + "\n(왼쪽 위 블록 [1,3 / 1,1]은 평균 1.5로: 3이라는 튀는 값이 묻힘)", fontsize=8.5, va="top")
    b = axs[1]
    for i, (x, n) in enumerate(zip(X, names)):
        b.scatter(*x, s=180, color=("#1f77b4" if i in A else "#ff7f0e"), zorder=3)
        b.text(x[0] + 0.04, x[1] + 0.05, n, fontsize=10)
    for ai in order:
        a_i, b_i = A[ai], B[best[ai]]
        b.annotate("", xy=X[b_i], xytext=X[a_i], arrowprops=dict(arrowstyle="->", color="#d62728", lw=2))
    b.set_xlim(-1.3, 1.3); b.set_ylim(-0.3, 1.3)
    b.set_title("(b) ToMe: A(파랑)의 각 토큰이 가장 닮은 B(주황)를 고르고\n가장 닮은 r=2쌍만 평균으로 합친다 (토큰 6 -> 4)", fontsize=9.5, fontweight="bold")
    b.grid(alpha=0.3)
    c = axs[2]
    c.axis("off")
    lines = ["코사인 유사도 (행 A: t1,t3,t5 / 열 B: t2,t4,t6)"]
    for i, ai in enumerate(A):
        lines.append("  " + names[ai] + ": " + "  ".join(f"{S[i, j]:.3f}" for j in range(3)) + f"   최대 -> {names[B[best[i]]]}")
    lines.append("")
    lines.append("가장 높은 두 쌍을 합침:")
    for ai in order:
        lines.append(f"  {names[A[ai]]} -> {names[B[best[ai]]]} (유사도 {score[ai]:.3f})")
    lines.append("")
    lines.append("남은 토큰 4개와 크기(합쳐진 개수):")
    for k in keep:
        lines.append(f"  {names[k]} = ({merged[k][0]:+.3f}, {merged[k][1]:+.3f}), 크기 {size[k]:.0f}")
    c.text(0, 1, "\n".join(lines), fontsize=9, va="top", family="Malgun Gothic")
    fig.tight_layout()
    print("tome", np.round(S, 4).tolist(), best.tolist(), np.round(score, 4).tolist(), order.tolist(), {names[k]: (np.round(merged[k], 4).tolist(), size[k]) for k in keep})
    print("pool", pooled.tolist())
    return fig


@register("10_diag_i_flatten_ids")
def _():
    plt = setup_mpl()
    groups = np.arange(1, 33)                 # temporal groups (= 2 frames each at 2 fps)
    per = 12 * 23                             # 276 tokens per group for 336 x 644
    oneD = groups * per
    mrope = np.maximum(np.maximum(groups, 12), 23)   # next text ID offset = max(T, H, W) (Qwen2-VL rule)
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    a = axs[0]
    a.plot(groups, oneD, color="#d62728", lw=2, label="1D로 펼친 번호: 묶음 수 x 276")
    a.plot(groups, mrope, color="#2ca02c", lw=2, label="M-RoPE: 다음 글 ID 증가량 = max(T, H, W)")
    a.set_yscale("log")
    a.set_xlabel("시간 묶음 수 (프레임 2장 = 1묶음)")
    a.set_ylabel("영상이 소비하는 위치 ID 범위")
    a.set_title("영상 뒤에 오는 글의 위치 ID (336 x 644, 묶음당 12 x 23 토큰, 일)", fontsize=10, fontweight="bold")
    a.grid(alpha=0.3)
    a.legend(fontsize=9)
    b = axs[1]
    b.axis("off")
    rows = [("같은 위치 패치의 인접 프레임 거리", "1D 펼침: 276 (묶음당 토큰 수)", "M-RoPE: 시간 축으로 1"),
            ("바로 아래 이웃 패치", "1D: 23 (한 줄 너비)", "M-RoPE: 높이 축으로 1"),
            ("8묶음(16프레임) 뒤 글 ID", "1D: 8 x 276 = 2,208", "M-RoPE: max(8,12,23) = 23"),
            ("16묶음(32프레임) 뒤 글 ID", "1D: 16 x 276 = 4,416", "M-RoPE: max(16,12,23) = 23")]
    for r, row in enumerate(rows):
        b.text(0.0, 0.92 - r * 0.22, row[0], fontsize=9.5, fontweight="bold", va="top")
        b.text(0.03, 0.92 - r * 0.22 - 0.07, row[1], fontsize=9, va="top", color="#d62728")
        b.text(0.03, 0.92 - r * 0.22 - 0.13, row[2], fontsize=9, va="top", color="#2ca02c")
    b.set_xlim(0, 1); b.set_ylim(0, 1)
    fig.tight_layout()
    return fig


@register("10_diag_i_longvideo")
def _():
    plt = setup_mpl()
    rows = [("균등 64프레임 x 576", 64 * 576), ("1 fps, 1시간 x 576", 3600 * 576), ("1 fps, 1시간 x 144", 3600 * 144),
            ("1 fps, 1시간 x 64", 3600 * 64), ("1 fps, 1시간 x 2 (LLaMA-VID)", 3600 * 2)]
    fig, ax = plt.subplots(figsize=(12, 4.6))
    names = [r[0] for r in rows]
    vals = np.array([r[1] for r in rows], float)
    ax.barh(names[::-1], vals[::-1], color=["#2ca02c", "#6baed6", "#fd8d3c", "#d62728", "#9ecae1"])
    ax.set_xscale("log")
    for i, v in enumerate(vals[::-1]):
        ax.text(v * 1.1, i, f"{v:,.0f} 토큰 ({v * 0.5 / 1024:,.1f} GiB KV)", va="center", fontsize=9)
    ax.axvline(128000, color="gray", ls="--")
    ax.text(128000 * 1.05, 0.2, "128K 문맥", fontsize=9, color="gray")
    ax.set_xlim(1e3, 3e8)
    ax.set_title("한 시간 영상은 어떤 압축을 써도 문맥 한도와 부딪힌다 (일: 직접 계산, 7B MHA fp16 KV 0.5 MiB/토큰)", fontsize=10.5, fontweight="bold")
    fig.tight_layout()
    print("long", vals.tolist())
    return fig
