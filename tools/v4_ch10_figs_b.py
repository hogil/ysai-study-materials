#!/usr/bin/env python
"""Chapter 10 figures, chunk B: Transformer from zero (attention, position, masks, generation).
Run via: PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_b_   (also 10_paper_attn / 10_paper_roformer)
This module is also the single source of the toy numbers (see `numbers()` at the bottom; run it directly to print them).
"""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from v4_ch10_lib import *  # register, paper_crop, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C

# ----------------------------------------------------------------------------- toy data (single source of truth)
TOK = ["철수가", "사과를", "먹었다"]
X = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 0]], float)          # 3 tokens x d_model=3
WQ = np.array([[0, 1], [0, 0], [2, 1]], float)                   # 3 x d_k=2
WK = np.array([[1, 1], [2, 0], [0, 1]], float)
WV = np.array([[1, 0], [0, 1], [1, 1]], float)


def softmax(S, axis=-1):
    S = np.asarray(S, float)
    E = np.exp(S - np.nanmax(np.where(np.isfinite(S), S, -1e30), axis=axis, keepdims=True))
    return E / E.sum(axis=axis, keepdims=True)


def attn3(Xin=X, mask=None):
    Q, K, V = Xin @ WQ, Xin @ WK, Xin @ WV
    S = Q @ K.T
    Ss = S / math.sqrt(WQ.shape[1])
    if mask is not None:
        Ss = np.where(mask, Ss, -np.inf)
    P = softmax(Ss)
    return Q, K, V, S, Ss, P, P @ V


def causal(n):
    return np.tril(np.ones((n, n), bool))


def rot(theta):
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s], [s, c]])


# ----------------------------------------------------------------------------- small drawing helpers
def _hm(ax, M, xt, yt, fmt="{:.2f}", cmap="Blues", fs=10, vmin=None, vmax=None, title=None):
    M = np.asarray(M, float)
    ax.imshow(np.where(np.isfinite(M), M, np.nan), cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    top = np.nanmax(M) if vmax is None else vmax
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            lab = "-inf" if not np.isfinite(v) else fmt.format(v)
            ax.text(j, i, lab, ha="center", va="center", fontsize=fs,
                    color="white" if (np.isfinite(v) and v > 0.6 * top) else "black")
    ax.set_xticks(range(M.shape[1]))
    ax.set_xticklabels(xt, fontsize=fs - 1)
    ax.set_yticks(range(M.shape[0]))
    ax.set_yticklabels(yt, fontsize=fs - 1)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    if title:
        ax.set_title(title, fontsize=fs, pad=22 if M.shape[0] > 1 else 6)


def _mask_panel(ax, M, toks, title, fs=9):
    M = np.asarray(M, bool)
    n = M.shape[0]
    for i in range(n):
        for j in range(n):
            ax.add_patch(__import__("matplotlib.patches", fromlist=["Rectangle"]).Rectangle(
                (j, n - 1 - i), 1, 1, fc=C["mask_ok"] if M[i, j] else C["mask_no"], ec="#555", lw=0.8))
            ax.text(j + .5, n - 1 - i + .5, "O" if M[i, j] else "x", ha="center", va="center", fontsize=fs,
                    color="#064" if M[i, j] else "#999")
    ax.set_xlim(0, n)
    ax.set_ylim(0, n)
    ax.set_xticks([j + .5 for j in range(n)])
    ax.set_xticklabels(toks, fontsize=fs)
    ax.set_yticks([n - 1 - i + .5 for i in range(n)])
    ax.set_yticklabels(toks, fontsize=fs)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, fontsize=fs + 1, fontweight="bold", pad=24)


# ============================================================================= paper figures
@register("10_paper_attn_fig1")
def _():
    paper_crop("1706.03762", 3, (0.28, 0.07, 0.70, 0.47), "10_paper_attn_fig1")


@register("10_paper_attn_fig2")
def _():
    paper_crop("1706.03762", 4, (0.20, 0.07, 0.78, 0.30), "10_paper_attn_fig2")


@register("10_paper_roformer_fig1")
def _():
    paper_crop("2104.09864", 5, (0.22, 0.52, 0.80, 0.81), "10_paper_roformer_fig1")


# ============================================================================= (a) problem
@register("10_diag_b_problem")
def _():
    fig, ax = new_ax(11, 6.6, (0, 100), (0, 68), "(a) 같은 글 안에서 토큰들은 서로의 정보가 필요하다")
    toks = ["철수가", "사과를", "어제", "먹었다"]
    xs = [8, 30, 52, 74]
    text(ax, 1, 63, "RNN: 앞에서부터 한 칸씩 전달 (철수가 -> 먹었다까지 3번 전달)", fs=10, bold=True)
    for x, t in zip(xs, toks):
        box(ax, x, 50, 16, 7, t, fc=C["txt"], fs=11)
    for i in range(3):
        arrow(ax, (xs[i] + 16, 53.5), (xs[i + 1], 53.5), "h", color=C["blue"], fs=8)
    text(ax, 1, 45, "거치는 칸이 많을수록 정보가 흐려지고, 앞 토큰이 끝나야 다음 토큰을 계산한다(순차)", fs=9, color=C["gray"])
    text(ax, 1, 38, "Attention: 모든 쌍을 한 번에 직접 연결 (길이 1)", fs=10, bold=True)
    text(ax, 1, 33, "빨간 화살표: '먹었다'가 주어(철수가)와 목적어(사과를)를 직접 참조", fs=9, color=C["acc"])
    for x, t in zip(xs, toks):
        box(ax, x, 3, 16, 7, t, fc=C["txt"], fs=11)
    cx = [x + 8 for x in xs]
    for i in range(4):
        for j in range(i + 1, 4):
            red = (i, j) in [(0, 3), (1, 3)]
            arrow(ax, (cx[i], 10.5), (cx[j], 10.5), rad=-0.35, style="<|-|>",
                  color=C["acc"] if red else "#bbbbbb", lw=2.2 if red else 0.9)
    return fig


# ============================================================================= (b) self-attention
@register("10_diag_b_qkv_flow")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Q, K, V, S, Ss, P, O = attn3()
    fig, axs = plt.subplots(2, 4, figsize=(15, 7.6))
    dm = ["d1", "d2", "d3"]
    dk = ["c1", "c2"]
    _hm(axs[0, 0], X, dm, TOK, "{:.0f}", "Greens", title="X  (3 x 3)\n토큰 임베딩", vmax=3)
    _hm(axs[0, 1], Q, dk, TOK, "{:.0f}", "Oranges", title="Q = X W_Q  (3 x 2)\n'무엇을 찾나'", vmax=6)
    _hm(axs[0, 2], K, dk, TOK, "{:.0f}", "Purples", title="K = X W_K  (3 x 2)\n'무엇을 제공하나'", vmax=6)
    _hm(axs[0, 3], V, dk, TOK, "{:.0f}", "Greys", title="V = X W_V  (3 x 2)\n'넘겨줄 내용'", vmax=6)
    _hm(axs[1, 0], S, TOK, TOK, "{:.0f}", "Oranges", title="점수 S = Q K^T  (3 x 3)\n행=묻는 토큰, 열=답하는 토큰", vmax=8)
    _hm(axs[1, 1], Ss, TOK, TOK, "{:.2f}", "Oranges", title="S / sqrt(d_k) = S / 1.414", vmax=6)
    _hm(axs[1, 2], P, TOK, TOK, "{:.3f}", "Blues", title="softmax(행마다)\n각 행의 합 = 1", vmin=0, vmax=1)
    _hm(axs[1, 3], O, dk, TOK, "{:.2f}", "Greens", title="출력 O = P V  (3 x 2)\nV 행들의 가중 평균", vmax=3)
    fig.tight_layout(h_pad=3.0)
    return fig


@register("10_diag_b_attn_heat")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Q, K, V, S, Ss, P, O = attn3()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.6), gridspec_kw={"width_ratios": [1, 1.1]})
    _hm(a1, P, TOK, TOK, "{:.3f}", "Blues", fs=11, vmin=0, vmax=1, title="attention 가중치 P (행=보는 토큰)")
    a1.set_ylabel("보는 쪽 (query)", fontsize=10)
    a2.set_xlim(0, 10)
    a2.set_ylim(0, 8)
    a2.axis("off")
    ys = [6.3, 3.9, 1.5]
    for i in range(3):
        a2.text(1.0, ys[i], TOK[i], ha="center", va="center", fontsize=12, bbox=dict(boxstyle="round", fc=C["txt"]))
        a2.text(8.8, ys[i], TOK[i], ha="center", va="center", fontsize=12, bbox=dict(boxstyle="round", fc=C["vis"]))
    for i in range(3):
        for j in range(3):
            a2.annotate("", xy=(7.8, ys[j]), xytext=(2.0, ys[i]),
                        arrowprops=dict(arrowstyle="-|>", lw=0.5 + 9 * P[i, j], color=C["acc"], alpha=0.25 + 0.7 * P[i, j]))
    a2.text(1.0, 7.5, "보는 쪽(Q)", ha="center", fontsize=10)
    a2.text(8.8, 7.5, "보이는 쪽(K, V)", ha="center", fontsize=10)
    a2.set_title("화살표 굵기 = 가중치", fontsize=10)
    fig.tight_layout()
    return fig


@register("10_diag_b_scale_demo")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(0)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    for dk, col in [(4, C["blue"]), (64, C["green"]), (512, C["acc"])]:
        q = rng.standard_normal((20000, dk))
        k = rng.standard_normal((20000, dk))
        s = (q * k).sum(1)
        a1.hist(s, bins=120, range=(-80, 80), alpha=0.55, color=col, density=True,
                label=f"d_k={dk}: 표준편차 {s.std():.1f} (이론 {math.sqrt(dk):.1f})")
    a1.set_xlabel("q . k  (원소가 평균 0, 분산 1인 난수일 때)")
    a1.set_title("스케일 전: 차원이 커질수록 점수 폭이 sqrt(d_k)배 커진다", fontsize=10)
    a1.legend(fontsize=8)
    z = np.array([8.0, 4.0, 0.0, -4.0, -8.0])            # d_k=64 쯤에서 흔한 폭(표준편차 8)의 점수 5개
    w = np.arange(5)
    a2.bar(w - 0.2, softmax(z), 0.4, color=C["acc"], label="스케일 없이 softmax")
    a2.bar(w + 0.2, softmax(z / 8.0), 0.4, color=C["green"], label="sqrt(64)=8로 나눈 뒤 softmax")
    a2.set_xticks(w)
    a2.set_xticklabels([f"점수 {v:+.0f}" for v in z], fontsize=9)
    a2.set_ylabel("가중치")
    a2.set_title("d_k=64, 점수 [8,4,0,-4,-8]: 스케일 없으면 거의 one-hot", fontsize=10)
    a2.legend(fontsize=8)
    fig.tight_layout()
    return fig


@register("10_diag_b_attn_size")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Ls = [576, 2304, 36864]
    ent = [L * L for L in Ls]
    mib = [e * 2 / 2**20 for e in ent]
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    bars = ax.bar([f"L={L:,}" for L in Ls], mib, color=[C["blue"], C["green"], C["acc"]])
    ax.set_yscale("log")
    ax.set_ylabel("attention 행렬 1개 (MiB, fp16)")
    for b, e, m in zip(bars, ent, mib):
        ax.text(b.get_x() + b.get_width() / 2, m * 1.15, f"{e:,}개\n{m:,.1f} MiB", ha="center", fontsize=10)
    ax.set_ylim(0.2, 20000)
    ax.set_title("토큰 수 L이 64배면 attention 행렬은 4,096배 (헤드 1개, 층 1개 기준)", fontsize=10)
    fig.tight_layout()
    return fig


# ============================================================================= (c) multi-head
@register("10_diag_b_multihead")
def _():
    fig, ax = new_ax(13, 6.6, (0, 130), (0, 66), "(c) multi-head attention: d_model=8, h=2, d_k=4  (L = 토큰 수)")
    box(ax, 2, 28, 14, 10, "X\nL x 8", fc=C["txt"], fs=11)
    box(ax, 24, 50, 14, 8, "W_Q  8x8", fc=C["train"], fs=9)
    box(ax, 24, 29, 14, 8, "W_K  8x8", fc=C["train"], fs=9)
    box(ax, 24, 8, 14, 8, "W_V  8x8", fc=C["train"], fs=9)
    for y in (54, 33, 12):
        arrow(ax, (16, 33), (24, y))
    box(ax, 44, 50, 12, 8, "Q  L x 8", fc="#ffe0b0", fs=9)
    box(ax, 44, 29, 12, 8, "K  L x 8", fc="#e0d0f5", fs=9)
    box(ax, 44, 8, 12, 8, "V  L x 8", fc="#e5e5e5", fs=9)
    for y in (54, 33, 12):
        arrow(ax, (38, y), (44, y))
    # split
    box(ax, 62, 44, 22, 18, "head 1\nQ1,K1,V1 : L x 4\nsoftmax(Q1K1^T/2) V1\n-> L x 4", fc=C["vis"], fs=9)
    box(ax, 62, 10, 22, 18, "head 2\nQ2,K2,V2 : L x 4\nsoftmax(Q2K2^T/2) V2\n-> L x 4", fc=C["llm"], fs=9)
    arrow(ax, (56, 54), (62, 56)); arrow(ax, (56, 33), (62, 50)); arrow(ax, (56, 12), (62, 46))
    arrow(ax, (56, 54), (62, 24)); arrow(ax, (56, 33), (62, 20)); arrow(ax, (56, 12), (62, 14))
    text(ax, 40, 63, "Q,K,V를 열 0-3 / 4-7로 나눠 head 1, 2에 배분", fs=8.5, color=C["gray"])
    box(ax, 90, 28, 12, 10, "concat\nL x 8", fc="#fff2c0", fs=10)
    arrow(ax, (84, 53), (90, 36)); arrow(ax, (84, 19), (90, 30))
    box(ax, 108, 28, 12, 10, "W_O 8x8\n-> L x 8", fc=C["train"], fs=9)
    arrow(ax, (102, 33), (108, 33))
    text(ax, 2, 2.5, "파라미터: W_Q, W_K, W_V, W_O 각 8x8=64 -> 합 256개. 헤드 수 h가 2든 4든 같다 (d_k = d_model/h).", fs=9, color=C["gray"])
    return fig


@register("10_diag_b_heads_two")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Q, K, V, S, Ss, P1, O1 = attn3()
    # head 2: 다른 W_Q, W_K
    WQ2 = np.array([[1, 0], [0, 1], [0, 0]], float)
    WK2 = np.array([[1, 0], [0, 1], [0, 0]], float)
    Q2, K2 = X @ WQ2, X @ WK2
    S2 = Q2 @ K2.T / math.sqrt(2)
    P2 = softmax(S2)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.2))
    _hm(a, P1, TOK, TOK, "{:.2f}", "Blues", fs=11, vmin=0, vmax=1, title="head 1 (W_Q, W_K 위 예제)")
    _hm(b, P2, TOK, TOK, "{:.2f}", "Blues", fs=11, vmin=0, vmax=1, title="head 2 (다른 W_Q, W_K) -> 다른 패턴")
    fig.tight_layout()
    return fig


# ============================================================================= (d) position
@register("10_diag_b_permute")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    perm = [2, 0, 1]
    Xp = X[perm]
    O = attn3()[6]
    Op = attn3(Xp)[6]
    fig, axs = plt.subplots(1, 4, figsize=(15, 4.0))
    _hm(axs[0], X, ["d1", "d2", "d3"], TOK, "{:.0f}", "Greens", vmax=3, title="입력 순서 A")
    _hm(axs[1], O, ["c1", "c2"], TOK, "{:.2f}", "Greens", vmax=3, title="출력 A")
    _hm(axs[2], Xp, ["d1", "d2", "d3"], [TOK[i] for i in perm], "{:.0f}", "Greens", vmax=3, title="입력 순서 B (섞음)")
    _hm(axs[3], Op, ["c1", "c2"], [TOK[i] for i in perm], "{:.2f}", "Greens", vmax=3, title="출력 B = 출력 A의 행을 같은 순서로 섞은 것")
    for a in axs:
        a.title.set_fontsize(10)
    fig.tight_layout(w_pad=2.5)
    return fig


def sinus_pe(npos, d):
    pe = np.zeros((npos, d))
    for pos in range(npos):
        for i in range(d // 2):
            pe[pos, 2 * i] = math.sin(pos / 10000 ** (2 * i / d))
            pe[pos, 2 * i + 1] = math.cos(pos / 10000 ** (2 * i / d))
    return pe


@register("10_diag_b_posenc")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1.2, 1]})
    pe = sinus_pe(64, 32)
    im = a.imshow(pe, cmap="RdBu", aspect="auto", vmin=-1, vmax=1)
    a.set_xlabel("차원 (0..31): 왼쪽은 빠르게, 오른쪽은 느리게 진동")
    a.set_ylabel("위치 pos (0..63)")
    a.set_title("sinusoidal 위치 인코딩 (d=32)", fontsize=10)
    fig.colorbar(im, ax=a, fraction=0.04)
    b.axis("off")
    b.set_xlim(0, 10)
    b.set_ylim(0, 10)
    b.text(0, 9.3, "learned absolute: 표(table)에서 위치 번호로 벡터를 꺼낸다", fontsize=10, fontweight="bold")
    for r in range(5):
        b.add_patch(__import__("matplotlib.patches", fromlist=["Rectangle"]).Rectangle((0.5, 7.4 - r * 1.2), 4.5, 1.0, fc=C["train"], ec="#333"))
        b.text(0.2, 7.9 - r * 1.2, str(r), ha="right", va="center", fontsize=9)
        b.text(2.75, 7.9 - r * 1.2, "p_%d = [ ... d개 학습 값 ... ]" % r, ha="center", va="center", fontsize=8)
    b.text(0.5, 1.2, "... (최대 길이 L_max개 행)", fontsize=9)
    b.text(5.6, 7.8, "입력 = 토큰 임베딩 e_t + p_t\n(길이 L_max를 넘는 위치는 행이 없음)", fontsize=9, va="center")
    b.text(5.6, 4.5, "sinusoidal은 학습하는 값이 없고\n수식으로 정해진다 (논문 3.5절)", fontsize=9, va="center")
    fig.tight_layout()
    return fig


@register("10_diag_b_rope_rot")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    th = math.radians(30)
    q = np.array([2.0, 1.0])
    k = np.array([1.0, 1.0])
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.2))
    a.set_aspect("equal")
    a.set_xlim(-3.3, 4.8)
    a.set_ylim(-0.6, 3.4)
    a.axhline(0, color="#aaa", lw=0.8)
    a.axvline(0, color="#aaa", lw=0.8)
    cols = ["#999999", C["blue"], C["acc"]]
    for m, col in zip([0, 1, 2], cols):
        v = rot(m * th) @ q
        a.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2))
        a.text(v[0] * 1.06, v[1] * 1.06, f"R({m})q\n위치 {m}: {m*30} 도 회전", fontsize=9, color=col, ha="left" if v[0] > 0 else "right")
    a.set_title("q를 위치 m에 비례하는 각도(m x 30 도)만큼 회전", fontsize=11)
    b.set_aspect("equal")
    b.set_xlim(-3.3, 3.3)
    b.set_ylim(-0.6, 3.4)
    b.axhline(0, color="#aaa", lw=0.8)
    b.axvline(0, color="#aaa", lw=0.8)
    for (m, n, col, ls) in [(1, 0, C["blue"], "-"), (4, 3, C["acc"], "--")]:
        vq = rot(m * th) @ q
        vk = rot(n * th) @ k * 1.0
        b.annotate("", xy=vq, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2, ls=ls))
        b.annotate("", xy=vk, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.2, ls=ls))
        b.text(vq[0], vq[1] + 0.12, f"q@{m}", color=col, fontsize=9)
        b.text(vk[0] + 0.12, vk[1] - 0.32, f"k@{n}", color=col, fontsize=9)
        b.text(-3.1, 3.1 - 0.35 * (0 if m == 1 else 1), f"(m={m}, n={n}): m-n=1, 내적 = {float(vq @ vk):.4f}", color=col, fontsize=10)
    b.set_title("(1,0)쌍과 (4,3)쌍: 둘 다 m-n=1 -> 두 벡터 사이 각도가 같아 내적이 같다", fontsize=10)
    fig.tight_layout()
    return fig


@register("10_diag_b_rope_rel")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    th = math.radians(30)
    q = np.array([2.0, 1.0])
    k = np.array([1.0, 1.0])
    n = 8
    M = np.array([[float((rot(m * th) @ q) @ (rot(j * th) @ k)) for j in range(n)] for m in range(n)])
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.1, 1]})
    _hm(a, M, [str(j) for j in range(n)], [str(m) for m in range(n)], "{:.2f}", "RdBu_r", fs=8, vmin=-3.2, vmax=3.2,
        title="점수 <R(m)q, R(n)k>   (행 m, 열 n)\n같은 대각선 = 같은 값")
    a.set_xlabel("k의 위치 n")
    a.set_ylabel("q의 위치 m")
    # 다중 주파수: q=k=all ones, d=64
    d = 64
    th_i = np.array([10000 ** (-2 * i / d) for i in range(d // 2)])
    delta = np.arange(0, 400)
    sc = [float((2 * np.cos(dl * th_i)).sum()) for dl in delta]
    b.plot(delta, sc, color=C["blue"])
    b.set_xlabel("상대 거리 |m - n|")
    b.set_ylabel("점수 (q = k = 전부 1인 벡터)")
    b.set_title("d=64, 32개 주파수 쌍을 합치면 거리에 따라 대체로 감소하며 요동", fontsize=10)
    b.axhline(0, color="#999", lw=0.8)
    fig.tight_layout()
    return fig


@register("10_diag_b_rope_freq")
def _():
    fig, ax = new_ax(13, 7.2, (0, 130), (0, 72), "RoPE: 차원 쌍마다 다른 주파수, 그리고 이미지/영상용 확장 미리보기")
    text(ax, 1, 66, "1D RoPE (글): head 차원 d=8 -> 4개 쌍, 쌍 i는 theta_i = 10000^(-2i/8) rad/위치", fs=10, bold=True)
    th = [10000 ** (-2 * i / 8) for i in range(4)]
    for i in range(4):
        box(ax, 4 + i * 28, 52, 24, 9, f"쌍 {i}: (x{2*i}, x{2*i+1})\ntheta = {th[i]:.3g}", fc=[C["acc"] and "#ffd1d1", "#ffe7b3", "#c8f0c8", "#cfe8ff"][i], fs=9)
    text(ax, 4, 47.5, "빠르게 도는 쌍(앞쪽)은 가까운 거리를 구별, 느리게 도는 쌍(뒤쪽)은 먼 거리를 구별한다", fs=9, color=C["gray"])
    text(ax, 1, 40, "2D-RoPE 미리보기 (이미지 패치, 기초 4 / 3.7절): 쌍의 절반은 행 번호(row), 나머지 절반은 열 번호(col)로 회전", fs=10, bold=True)
    for i in range(8):
        box(ax, 4 + i * 14, 28, 13, 8, "row" if i < 4 else "col", fc="#cfe8ff" if i < 4 else "#c8f0c8", fs=9)
    text(ax, 4, 24.5, "패치 (r=3, c=5)이면 앞 쌍들은 3만큼, 뒤 쌍들은 5만큼 회전 -> 같은 행/열의 이웃을 상대 거리로 구별", fs=9, color=C["gray"])
    text(ax, 1, 17, "M-RoPE 미리보기 (Qwen2-VL, 3.7절 / 5.4절): 쌍을 시간(t), 높이(h), 너비(w) 세 구간으로 나눈다", fs=10, bold=True)
    secs = [(16, "t (시간) 16쌍", "#ffd1d1"), (24, "h (높이) 24쌍", "#cfe8ff"), (24, "w (너비) 24쌍", "#c8f0c8")]
    x = 4
    for n_, lab, col in secs:
        w = n_ * 1.7
        box(ax, x, 5, w, 8, lab, fc=col, fs=9)
        x += w + 0.4
    text(ax, 4, 1.5, "Qwen2-VL-7B-Instruct config.json: mrope_section = [16, 24, 24] (합 64쌍 = head_dim 128 / 2)", fs=9, color=C["gray"])
    return fig


# ============================================================================= (e) block
@register("10_diag_b_block")
def _():
    fig, ax = new_ax(13, 8.6, (0, 130), (0, 86), "(e) Transformer 블록 한 개 (LLaMA식 pre-norm): 입력 L x d -> 출력 L x d")
    x0 = 12
    box(ax, x0, 3, 26, 6, "입력 h_in : L x d", fc=C["txt"], fs=10)
    # attention sub-layer
    box(ax, x0, 16, 26, 6, "RMSNorm   (L x d)", fc="#e6e6e6", fs=9)
    box(ax, x0, 26, 26, 12, "Multi-head self-attention\nQ,K,V : L x d -> 헤드별 L x d_head\nconcat -> W_O -> L x d", fc="#ffe0b0", fs=9)
    box(ax, x0 + 7, 43, 12, 5, "+  (잔차 합)", fc="#ffffff", fs=9)
    box(ax, x0, 54, 26, 6, "RMSNorm   (L x d)", fc="#e6e6e6", fs=9)
    box(ax, x0, 64, 26, 12, "FFN (MLP): d -> 4d급 -> d\nSwiGLU: (SiLU(xW_g)*xW_u) W_d\n(각 토큰 위치에 독립 적용)", fc="#c8f0c8", fs=9)
    box(ax, x0 + 7, 79, 12, 5, "+  (잔차 합)", fc="#ffffff", fs=9)
    arrow(ax, (x0 + 13, 9), (x0 + 13, 16)); arrow(ax, (x0 + 13, 22), (x0 + 13, 26)); arrow(ax, (x0 + 13, 38), (x0 + 13, 43))
    arrow(ax, (x0 + 13, 48), (x0 + 13, 54)); arrow(ax, (x0 + 13, 60), (x0 + 13, 64)); arrow(ax, (x0 + 13, 76), (x0 + 13, 79))
    # residual skip arcs
    arrow(ax, (x0 + 2, 6), (x0 + 7, 45.5), rad=-0.45, color=C["acc"], lw=2)
    text(ax, 1, 28, "잔차\n(그대로\n전달)", fs=8, color=C["acc"])
    arrow(ax, (x0 + 26, 45.5), (x0 + 19, 81.5), rad=0.35, color=C["acc"], lw=2)
    text(ax, 56, 20, "", fs=8)
    # explanation panel
    text(ax, 50, 78, "읽는 순서 (아래 -> 위)", fs=11, bold=True)
    items = [
        "1. RMSNorm: 각 토큰 벡터의 크기를 맞춘다 (모양 불변)",
        "2. 어텐션: 토큰 사이 정보 교환 (L x d -> L x d)",
        "3. 잔차: 어텐션 출력을 원래 입력에 더한다 (h = h_in + attn)",
        "4. RMSNorm 다시",
        "5. FFN: 토큰별로 d -> 확장 -> d (정보 '처리'. 토큰끼리는 안 섞임)",
        "6. 잔차: h_out = h + ffn(norm(h))",
        "블록을 N번 쌓는다. 모양은 계속 L x d.",
        "Vicuna-7B(LLaMA 계열): N=32, d=4096, 헤드 32, d_head=128, FFN 11008",
        "원래 논문(Attention Is All You Need): N=6, d=512, 헤드 8, FFN 2048, post-LN",
    ]
    for i, s in enumerate(items):
        text(ax, 50, 71 - i * 6.2, s, fs=9.5, bold=(i >= 6))
    return fig


@register("10_diag_b_prepost")
def _():
    fig, ax = new_ax(12, 6.4, (0, 120), (0, 64), "pre-LN과 post-LN: 정규화를 잔차 합의 '앞'에 둘까 '뒤'에 둘까")
    for xo, ttl, order in [(8, "post-LN (원 논문)", ["x", "Sublayer", "Add (x + .)", "LayerNorm", "y"]),
                           (68, "pre-LN (LLaMA, GPT-2 이후 다수)", ["x", "Norm", "Sublayer", "Add (x + .)", "y"])]:
        text(ax, xo, 59, ttl, fs=11, bold=True)
        for i, lab in enumerate(order):
            y = 6 + i * 10.5
            fc = "#ffe0b0" if "Sublayer" in lab else ("#e6e6e6" if ("Norm" in lab) else ("#ffffff" if "Add" in lab else C["txt"]))
            box(ax, xo + 6, y, 24, 7, lab, fc=fc, fs=10)
            if i < len(order) - 1:
                arrow(ax, (xo + 18, y + 7), (xo + 18, y + 10.5))
    arrow(ax, (8 + 6, 9), (8 + 6, 29), rad=-0.6, color=C["acc"], lw=1.6)
    arrow(ax, (68 + 6, 9), (68 + 6, 40), rad=-0.6, color=C["acc"], lw=1.6)
    text(ax, 40, 30, "빨간 선 = 잔차 경로\npost-LN은 이 경로 위에\nLayerNorm이 끼어 있다", fs=9, color=C["acc"])
    text(ax, 99, 30, "pre-LN은 잔차 경로가\n끝까지 '깨끗한 덧셈'\n-> 깊게 쌓아도 학습이 안정적", fs=9, color=C["acc"])
    return fig


@register("10_diag_b_residual")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.4))
    n = np.arange(0, 33)
    a.semilogy(n, 0.1 ** n, color=C["acc"], label="잔차 없음: (0.1)^n")
    a.semilogy(n, 1.1 ** n, color=C["green"], label="잔차 있음: (1 + 0.1)^n")
    from matplotlib.ticker import FuncFormatter
    a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "1e%d" % int(round(math.log10(v)))))
    a.set_xlabel("층 수 n")
    a.set_ylabel("기울기 크기 (스칼라 장난감)")
    a.set_title("층마다 f'(x)=0.1일 때 입력까지 되돌아오는 기울기", fontsize=10)
    a.legend(fontsize=9)
    x = np.array([1.0, 2.0, 3.0, 4.0])
    mu, var = x.mean(), x.var()
    ln = (x - mu) / math.sqrt(var + 1e-5)
    rms = math.sqrt((x ** 2).mean())
    rn = x / rms
    w = np.arange(4)
    b.bar(w - 0.27, x, 0.27, color="#bbbbbb", label="입력 x = [1,2,3,4]")
    b.bar(w, ln, 0.27, color=C["blue"], label="LayerNorm (평균 0, 분산 1)")
    b.bar(w + 0.27, rn, 0.27, color=C["green"], label="RMSNorm (평균을 안 뺀다)")
    b.set_xticks(w)
    b.set_xticklabels([f"x{i+1}" for i in w])
    b.axhline(0, color="#555", lw=0.8)
    b.legend(fontsize=8)
    b.set_title("같은 벡터를 두 가지로 정규화 (gamma=1)", fontsize=10)
    fig.tight_layout()
    return fig


# ============================================================================= (f) masks
@register("10_diag_b_masks")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    t5 = ["t1", "t2", "t3", "t4", "t5"]
    bid = np.ones((5, 5), bool)
    cau = causal(5)
    pre = causal(5).copy()
    pre[:2, :2] = True               # 앞 2개(prefix)끼리는 서로 모두 본다
    pad = np.ones((5, 5), bool)
    pad[:, 3:] = False               # 뒤 2개는 padding
    fig, axs = plt.subplots(1, 4, figsize=(17, 4.9))
    _mask_panel(axs[0], bid, t5, "bidirectional\n(BERT, ViT)")
    _mask_panel(axs[1], cau, t5, "causal\n(GPT, LLaMA)")
    _mask_panel(axs[2], pre, t5, "prefix-LM (미리보기)\nt1,t2 = prefix")
    _mask_panel(axs[3], pad, t5, "padding mask\nt4,t5 = <pad>")
    fig.text(0.5, 0.01, "행 = 보는 토큰(query), 열 = 보이는 토큰(key).  O(초록) = 볼 수 있다, x = 못 본다 (softmax 전에 -inf).", ha="center", fontsize=10)
    fig.tight_layout(rect=(0, 0.04, 1, 1), w_pad=2)
    return fig


@register("10_diag_b_mask_effect")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Q, K, V, S, Ss, Pb, Ob = attn3()
    Mk = causal(3)
    Sc = np.where(Mk, Ss, -np.inf)
    Pc = softmax(Sc)
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.3))
    _hm(axs[0], Ss, TOK, TOK, "{:.2f}", "Oranges", vmax=4, title="1) 스케일된 점수 S/sqrt(d_k)")
    _hm(axs[1], np.where(Mk, 0.0, -np.inf), TOK, TOK, "{:.0f}", "Greys", vmax=1, title="2) 마스크 M (0 또는 -inf)")
    _hm(axs[2], Sc, TOK, TOK, "{:.2f}", "Oranges", vmax=4, title="3) S + M")
    _hm(axs[3], Pc, TOK, TOK, "{:.3f}", "Blues", vmin=0, vmax=1, title="4) softmax(S + M)  (각 행 합 = 1)")
    for a in axs:
        a.title.set_fontsize(10)
    fig.tight_layout(w_pad=2.5)
    return fig


# ============================================================================= (g)(h) architectures and cross-attention
@register("10_diag_b_archs")
def _():
    fig, ax = new_ax(13, 6.2, (0, 130), (0, 62), "(g) 세 가지 배치: 마스크와 연결 방식이 다르다")
    specs = [(2, "encoder-only", "BERT, ViT, CLIP의 이미지 인코더(ViT)", "양방향 마스크", "입력 토큰마다 이해 벡터\n(분류, 검색, 임베딩)"),
             (46, "decoder-only", "GPT, LLaMA, Vicuna, Qwen (VLM의 LLM)", "causal 마스크", "다음 토큰 확률 -> 글 생성"),
             (90, "encoder-decoder", "원 Transformer, T5, (BART)", "인코더 양방향 + 디코더 causal\n+ cross-attention", "입력 전체를 읽고(인코더)\n출력을 생성(디코더)")]
    for x, nm, ex, mk, out in specs:
        text(ax, x, 56, nm, fs=12, bold=True)
        text(ax, x, 51.5, ex, fs=8.5, color=C["gray"])
        if nm != "encoder-decoder":
            box(ax, x, 28, 36, 16, "Transformer 블록 x N\n" + mk, fc="#e6d4f5" if nm == "decoder-only" else "#cfe8ff", fs=9.5)
            arrow(ax, (x + 18, 20), (x + 18, 28))
            arrow(ax, (x + 18, 44), (x + 18, 50))
            text(ax, x + 18, 16, "입력 토큰", fs=9, ha="center")
            text(ax, x + 18, 6, out, fs=9, ha="center")
        else:
            box(ax, x, 33, 17, 11, "인코더\n양방향", fc="#cfe8ff", fs=9)
            box(ax, x + 20, 28, 17, 16, "디코더\ncausal +\ncross-attn", fc="#e6d4f5", fs=9)
            arrow(ax, (x + 17, 38), (x + 20, 38), "K,V", fs=8)
            arrow(ax, (x + 8, 20), (x + 8, 33))
            arrow(ax, (x + 28, 20), (x + 28, 28))
            arrow(ax, (x + 28, 44), (x + 28, 50))
            text(ax, x + 8, 16, "입력", fs=9, ha="center")
            text(ax, x + 28, 16, "지금까지의\n출력", fs=9, ha="center")
            text(ax, x + 18, 6, out, fs=9, ha="center")
    return fig


def cross_example():
    Qc = np.array([[1.0, 0.0], [0.0, 1.0]])
    Kc = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [-1.0, 0.0]])
    Vc = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0], [7.0, 8.0]])
    S = Qc @ Kc.T / math.sqrt(2)
    P = softmax(S)
    return Qc, Kc, Vc, S, P, P @ Vc


@register("10_diag_b_cross")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    Qc, Kc, Vc, S, P, O = cross_example()
    fig, axs = plt.subplots(1, 5, figsize=(17, 4.0))
    _hm(axs[0], Qc, ["c1", "c2"], ["q1", "q2"], "{:.0f}", "Oranges", vmax=2, title="Q  (2 x 2)\n질문하는 쪽 (예: 텍스트)")
    _hm(axs[1], Kc, ["c1", "c2"], ["k1", "k2", "k3", "k4"], "{:.0f}", "Purples", vmax=2, title="K  (4 x 2)\n정보 쪽 (예: 이미지 4패치)")
    _hm(axs[2], Vc, ["c1", "c2"], ["v1", "v2", "v3", "v4"], "{:.0f}", "Greys", vmax=9, title="V  (4 x 2)")
    _hm(axs[3], P, ["k1", "k2", "k3", "k4"], ["q1", "q2"], "{:.3f}", "Blues", vmin=0, vmax=1, title="softmax(Q K^T / 1.414)\n(2 x 4)")
    _hm(axs[4], O, ["c1", "c2"], ["q1", "q2"], "{:.2f}", "Greens", vmax=8, title="출력 P V  (2 x 2)\n행 수 = query 수")
    for a in axs:
        a.title.set_fontsize(9.5)
    fig.tight_layout(w_pad=2.5)
    return fig


# ============================================================================= (i) generation
VOCAB = ["맑", "흐리", "다", ".", "<eos>", "비"]
GEN_LOGITS = [np.array([3.0, 1.0, 0.5, 0.0, -1.0, 0.5]),
              np.array([-1.0, -1.0, 3.5, 1.0, 0.0, -1.0]),
              np.array([-2.0, -2.0, -1.0, 1.5, 2.5, -2.0])]


@register("10_diag_b_gen_loop")
def _():
    fig, ax = new_ax(13, 6.6, (0, 130), (0, 66), "(i) 생성: prefill 한 번 + decode 반복 (자기회귀)")
    text(ax, 1, 61, "prefill: 프롬프트(예: 시각 토큰 576개 + 질문)를 한 번에 병렬 처리하고 모든 위치의 K, V를 캐시에 저장", fs=10, bold=True)
    box(ax, 4, 46, 60, 9, "프롬프트 토큰 p1 p2 ... pN  (N개 전부 한 번에)", fc=C["txt"], fs=10)
    box(ax, 70, 46, 28, 9, "KV cache 채움\n(N개 토큰 x 층)", fc=C["train"], fs=9)
    arrow(ax, (64, 50.5), (70, 50.5))
    box(ax, 104, 46, 22, 9, "마지막 위치의\n다음 토큰 분포 p(.)", fc=C["vis"], fs=9)
    arrow(ax, (98, 50.5), (104, 50.5))
    text(ax, 1, 38, "decode: 토큰 한 개씩. 새 토큰의 q, k, v만 계산하고, 과거의 k, v는 캐시에서 읽는다", fs=10, bold=True)
    labs = ["step 1", "step 2", "step 3"]
    toks = ["맑", "다", "<eos>"]
    for i in range(3):
        x = 4 + i * 42
        box(ax, x, 22, 18, 9, f"{labs[i]}\nprefill의 출력 분포" if i == 0 else f"{labs[i]}\n입력: ‘{toks[i-1]}’ 1개", fc=C["llm"], fs=8.5)
        box(ax, x + 22, 22, 14, 9, "분포 -> 선택\n= " + toks[i], fc=C["vis"], fs=8.5)
        arrow(ax, (x + 18, 26.5), (x + 22, 26.5))
        if i < 2:
            arrow(ax, (x + 29, 22), (x + 42 + 9, 22), rad=0.6, color=C["acc"])
        box(ax, x, 9, 36, 6, "읽기: KV cache 전부 / 쓰기: 새 k,v 1개", fc=C["train"], fs=8)
    text(ax, 4, 3, "<eos>가 뽑히면 멈춘다 (또는 최대 길이). 선택된 토큰은 다음 step의 입력이 된다 (빨간 화살표).", fs=9, color=C["gray"])
    return fig


@register("10_diag_b_gen_probs")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    ctx = ["오늘 날씨는", "오늘 날씨는 맑", "오늘 날씨는 맑 다"]
    fig, axs = plt.subplots(1, 3, figsize=(14, 3.8), sharey=True)
    for i, (a, lg) in enumerate(zip(axs, GEN_LOGITS)):
        p = softmax(lg)
        cols = [C["acc"] if j == int(p.argmax()) else C["blue"] for j in range(len(VOCAB))]
        a.bar(VOCAB, p, color=cols)
        for j, v in enumerate(p):
            a.text(j, v + 0.015, f"{v:.3f}", ha="center", fontsize=8)
        a.set_title(f"step {i+1}: 입력 '{ctx[i]}'\n-> 선택 '{VOCAB[int(p.argmax())]}' (greedy)", fontsize=9.5)
        a.set_ylim(0, 1.0)
    axs[0].set_ylabel("p(다음 토큰)")
    fig.tight_layout()
    return fig


def kv_bytes(layers, heads_kv, d_head, nbytes=2):
    return 2 * layers * heads_kv * d_head * nbytes


@register("10_diag_b_kvcache")
def _():
    setup_mpl()
    import matplotlib.pyplot as plt
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1, 1]})
    # left: schematic of cache growing
    a.set_xlim(0, 10)
    a.set_ylim(0, 8)
    a.axis("off")
    Rect = __import__("matplotlib.patches", fromlist=["Rectangle"]).Rectangle
    for t in range(6):
        for r, (nm, col) in enumerate([("K", "#e0d0f5"), ("V", "#e5e5e5")]):
            fc = col if t < 5 else "#ffd1d1"
            a.add_patch(Rect((0.8 + t * 1.3, 5.4 - r * 1.2), 1.15, 1.0, fc=fc, ec="#333"))
            a.text(0.8 + t * 1.3 + .57, 5.9 - r * 1.2, f"{nm}{t+1}", ha="center", va="center", fontsize=9)
    a.text(0.8, 7.2, "KV cache (한 층의 한 헤드): 토큰 t마다 k_t, v_t를 한 번만 계산해 저장", fontsize=10, fontweight="bold")
    a.text(0.8, 3.7, "step 6의 새 토큰: q6, k6, v6만 계산 (빨강 = 새로 쓰는 칸)\n점수 = q6 . [k1..k6],  출력 = softmax(점수) [v1..v6]\n과거 k, v를 다시 계산하지 않고 읽기만 한다", fontsize=9.5, va="top")
    a.text(0.8, 1.3, "저장량 = 2(K,V) x 층 x KV헤드 x d_head x 바이트 x 토큰 수", fontsize=10, color=C["acc"])
    toks = [576, 2304, 36864]
    mha = [kv_bytes(32, 32, 128) * t / 2**20 for t in toks]
    gqa = [kv_bytes(28, 4, 128) * t / 2**20 for t in toks]
    w = np.arange(3)
    b.bar(w - 0.2, mha, 0.4, color=C["acc"], label="Vicuna-7B (MHA, 32층, 32 KV헤드): 0.5 MiB/토큰")
    b.bar(w + 0.2, gqa, 0.4, color=C["green"], label="Qwen2-VL-7B의 LLM (GQA, 28층, 4 KV헤드): 56 KiB/토큰")
    b.set_yscale("log")
    b.set_xticks(w)
    b.set_xticklabels([f"{t:,} 토큰" for t in toks])
    b.set_ylabel("KV cache (MiB, fp16/bf16)")
    for i in range(3):
        b.text(i - 0.2, mha[i] * 1.15, f"{mha[i]:,.0f}", ha="center", fontsize=8)
        b.text(i + 0.2, gqa[i] * 1.15, f"{gqa[i]:,.0f}", ha="center", fontsize=8)
    b.set_ylim(10, 60000)
    b.legend(fontsize=8, loc="upper left")
    b.set_title("시각 토큰 수가 늘면 KV cache가 그대로 비례해 커진다", fontsize=10)
    fig.tight_layout()
    return fig


# ============================================================================= (j) training
@register("10_diag_b_teacher")
def _():
    fig, ax = new_ax(13, 8.2, (0, 130), (0, 82), "(j) teacher forcing: 정답 문장을 통째로 넣고, 모든 위치의 다음 토큰을 병렬로 학습")
    seq_in = ["<bos>", "맑", "다", "."]
    seq_tg = ["맑", "다", ".", "<eos>"]
    pr = [0.50, 0.80, 0.25, 0.90]
    text(ax, 2, 74, "입력(정답 문장을 한 칸 밀어서)", fs=10, bold=True)
    text(ax, 84, 18, "아래 줄 = 정답(타깃):\n입력을 한 칸 왼쪽으로 민 것", fs=10, bold=True)
    box(ax, 4, 34, 76, 20, "Transformer (causal mask)\n네 위치를 한 번에 병렬 계산\n위치 i는 입력 1..i만 본다", fc=C["llm"], fs=10)
    for i in range(4):
        x = 4 + i * 20
        box(ax, x, 64, 16, 7, seq_in[i], fc=C["txt"], fs=11)
        box(ax, x, 14, 16, 7, seq_tg[i], fc=C["vis"], fs=11)
        box(ax, x, 3, 16, 7, f"p = {pr[i]:.2f}\n-ln p = {-math.log(pr[i]):.3f}", fc=C["train"], fs=8.5)
        arrow(ax, (x + 8, 34), (x + 8, 21.5))
        arrow(ax, (x + 8, 64), (x + 8, 54.5))
        arrow(ax, (x + 8, 14), (x + 8, 10.5), color=C["acc"])
    # draw mask triangle separately on the right
    text(ax, 90, 74, "손실 = 네 위치의 -ln p 평균", fs=10, bold=True)
    text(ax, 90, 69, f"= ({' + '.join(f'{-math.log(p):.3f}' for p in pr)}) / 4", fs=9)
    text(ax, 90, 64.5, f"= {np.mean([-math.log(p) for p in pr]):.3f}", fs=11, color=C["acc"], bold=True)
    for i in range(4):
        for j in range(4):
            fc = C["mask_ok"] if j <= i else C["mask_no"]
            box(ax, 92 + j * 6, 36 + (3 - i) * 6, 5.4, 5.4, "O" if j <= i else "x", fc=fc, fs=8)
        text(ax, 90, 38.7 + (3 - i) * 6, f"위치{i+1}", fs=8, ha="right")
    text(ax, 92, 32, "행 = 위치, 열 = 보이는 위치", fs=8, color=C["gray"])
    return fig


@register("10_diag_b_sft_mask")
def _():
    fig, ax = new_ax(13, 6.0, (0, 130), (0, 60), "SFT 손실 마스킹 (미리보기): 답 토큰의 위치에서만 손실을 계산")
    toks = ["[IMG]"] * 4 + ["이", "사진", "뭐", "야", "?"] + ["고양이", "야", "<eos>"]
    kinds = ["img"] * 4 + ["q"] * 5 + ["a"] * 3
    col = {"img": C["img"], "q": C["txt"], "a": C["vis"]}
    w = 9.0
    for i, (t, k) in enumerate(zip(toks, kinds)):
        box(ax, 3 + i * (w + 0.5), 40, w, 7, t, fc=col[k], fs=8.5)
    text(ax, 3, 52, "입력 줄:  시각 토큰 4개 | 질문 | 답", fs=10, bold=True)
    # labels shifted by one: position i predicts token i+1
    for i in range(len(toks)):
        nxt = toks[i + 1] if i + 1 < len(toks) else "(없음)"
        isans = (i + 1 < len(toks)) and kinds[i + 1] == "a"
        box(ax, 3 + i * (w + 0.5), 22, w, 7, nxt if isans else "무시", fc=C["train"] if isans else "#eeeeee", fs=8.5,
            color="black" if isans else "#888")
        arrow(ax, (3 + i * (w + 0.5) + w / 2, 40), (3 + i * (w + 0.5) + w / 2, 29))
    text(ax, 3, 18, "위 화살표 끝 = 이 위치가 맞혀야 하는 다음 토큰", fs=9, color=C["gray"])
    text(ax, 3, 11, "손실이 걸리는 위치 = 다음 토큰이 답 토큰인 위치 (질문 마지막 '?' 위치 ~ 답의 '야' 위치). label이 '무시'인 위치는 -100으로 마스크.", fs=9)
    text(ax, 3, 5, "시각 토큰과 질문은 '조건(입력)'일 뿐 맞혀야 할 대상이 아니다. 단, 이 위치들의 hidden state는 답 위치의 attention을 통해 학습에 간접 기여한다.", fs=9)
    return fig


# ============================================================================= numbers (for the text)
def numbers():
    np.set_printoptions(precision=4, suppress=True, linewidth=150)
    Q, K, V, S, Ss, P, O = attn3()
    print("X", X, "WQ", WQ, "WK", WK, "WV", WV, "Q", Q, "K", K, "V", V, "S=QK^T", S, "S/sqrt2", Ss, "P", P, "rowsum", P.sum(1), "O", O, sep="\n")
    # scaling demo
    rng = np.random.default_rng(0)
    for dk in (4, 64, 512):
        s = (rng.standard_normal((20000, dk)) * rng.standard_normal((20000, dk))).sum(1)
        print("dk", dk, "std", round(s.std(), 2), "theory", round(math.sqrt(dk), 2))
    z = np.array([8.0, 4.0, 0.0, -4.0, -8.0])
    print("softmax z", softmax(z), "softmax z/8", softmax(z / 8))
    for L in (576, 2304, 36864):
        print("L", L, "entries", L * L, "MiB fp16", L * L * 2 / 2**20, "GiB", L * L * 2 / 2**30)
    print("ratio", (36864 / 576), (36864 / 576) ** 2)
    # perm
    perm = [2, 0, 1]
    O2 = attn3(X[perm])[6]
    print("perm O", O2, "equal to O[perm]:", np.allclose(O2, O[perm]))
    pos = np.array([[0.5, 0, 0], [0, 0.5, 0], [0, 0, 0.5]])
    OA = attn3(X + pos)[6]
    OB = attn3(X[perm] + pos)[6]
    print("with learned pos: OA", OA, "OB", OB, "OA[perm]", OA[perm])
    print("sinus PE d=4", sinus_pe(4, 4))
    # RoPE
    th = math.radians(30)
    q = np.array([2.0, 1.0]); k = np.array([1.0, 1.0])
    for m, n in [(0, 0), (1, 0), (4, 3), (3, 1), (5, 3), (10, 8), (4, 1), (7, 7)]:
        print("rope", m, n, "m-n", m - n, float((rot(m * th) @ q) @ (rot(n * th) @ k)))
    print("q.k", float(q @ k), "|q||k|", np.linalg.norm(q) * np.linalg.norm(k))
    print("q rotated", [(m, rot(m * th) @ q) for m in range(4)])
    print("theta d=8", [10000 ** (-2 * i / 8) for i in range(4)], "d=128 first/last", 10000 ** 0, 10000 ** (-2 * 63 / 128))
    # RoPE full 8-d invariance
    d = 8
    r = np.random.default_rng(1)
    qq, kk = r.standard_normal(d), r.standard_normal(d)
    ths = np.array([10000 ** (-2 * i / d) for i in range(d // 2)])

    def rope(x, p):
        y = x.copy()
        for i in range(d // 2):
            c, s = math.cos(p * ths[i]), math.sin(p * ths[i])
            y[2 * i], y[2 * i + 1] = c * x[2 * i] - s * x[2 * i + 1], s * x[2 * i] + c * x[2 * i + 1]
        return y
    vals = [float(rope(qq, m) @ rope(kk, n)) for m, n in [(5, 2), (10, 7), (103, 100), (3, 0)]]
    print("8d rope same delta=3:", vals, "unrotated:", float(qq @ kk))
    # norms
    x = np.array([1.0, 2.0, 3.0, 4.0])
    mu, var = x.mean(), x.var()
    print("LN", mu, var, (x - mu) / math.sqrt(var + 1e-5), "RMS", math.sqrt((x ** 2).mean()), x / math.sqrt((x ** 2).mean()))
    print("resid 0.1^32", 0.1 ** 32, "1.1^32", 1.1 ** 32, "0.5^32", 0.5 ** 32)
    # masks
    Mk = causal(3)
    Sc = np.where(Mk, Ss, -np.inf)
    print("causal S", Sc, "P", softmax(Sc), "O", softmax(Sc) @ V)
    # cross
    Qc, Kc, Vc, Sx, Px, Ox = cross_example()
    print("cross S", Sx, "P", Px, "rowsum", Px.sum(1), "O", Ox)
    # generation
    for i, lg in enumerate(GEN_LOGITS):
        print("step", i + 1, "probs", dict(zip(VOCAB, np.round(softmax(lg), 3))), "T=0.5", np.round(softmax(lg / 0.5), 3), "T=2", np.round(softmax(lg / 2), 3))
    # kv cache
    print("kv/token vicuna", kv_bytes(32, 32, 128), kv_bytes(32, 32, 128) / 2**20, "MiB; qwen2 gqa", kv_bytes(28, 4, 128), kv_bytes(28, 4, 128) / 1024, "KiB")
    for t in (576, 2304, 36864):
        print("tokens", t, "vicuna MiB", kv_bytes(32, 32, 128) * t / 2**20, "GiB", kv_bytes(32, 32, 128) * t / 2**30, "qwen MiB", kv_bytes(28, 4, 128) * t / 2**20)
    print("no-cache projections", sum(575 + j for j in range(1, 101)), "with cache", 576 + 100)
    # params
    d, f, Nl, v = 4096, 11008, 32, 32000
    att = 4 * d * d
    ffn = 3 * d * f
    tot = Nl * (att + ffn + 2 * d) + 2 * v * d + d
    print("vicuna per layer att", att, "ffn", ffn, "layer", att + ffn + 2 * d, "x32", Nl * (att + ffn + 2 * d), "embed", v * d, "total", tot)
    print("attn paper: attention params", 4 * 512 * 512, "ffn params", 2 * 512 * 2048 + 512 + 2048, "per-head dk", 512 // 8)
    print("8/3*4096", 8 / 3 * 4096)
    # training
    pr = [0.50, 0.80, 0.25, 0.90]
    print("train -ln p", [-math.log(p) for p in pr], "mean", np.mean([-math.log(p) for p in pr]))
    pa = [0.6, 0.9, 0.5]
    print("sft -ln p", [-math.log(p) for p in pa], "mean", np.mean([-math.log(p) for p in pa]))


if __name__ == "__main__":
    numbers()
