#!/usr/bin/env python
"""Chapter 10 figures, chunk E: connector and visual tokens (기초 6).
Run via: PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_e_
All numbers drawn in the figures are computed in this file (numpy, fixed seeds); the textbook text quotes the same values.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from v4_ch10_lib import *   # register, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C


# ------------------------------------------------------------------ shared numeric toys
def _sm(x, axis=-1):
    e = np.exp(x - x.max(axis=axis, keepdims=True))
    return e / e.sum(axis=axis, keepdims=True)


def toy_cosine_hist(d, n=20000, seed=0):
    rng = np.random.default_rng(seed + d)
    a = rng.standard_normal((n, d)); b = rng.standard_normal((n, d))
    return (a * b).sum(1) / np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1)


def toy_rotation():
    d = 64
    rng = np.random.default_rng(1)
    base = {n: rng.standard_normal(d) for n in ["animal", "vehicle", "fruit"]}
    mk = lambda b: b + 0.5 * rng.standard_normal(d)
    names = ["cat", "dog", "car", "truck", "banana"]
    kinds = ["animal", "animal", "vehicle", "vehicle", "fruit"]
    E = np.stack([mk(base[k]) for k in kinds])
    Q, _ = np.linalg.qr(np.random.default_rng(2).standard_normal((d, d)))
    E2 = E @ Q
    cs = lambda A, B: (A @ B.T) / np.linalg.norm(A, axis=1)[:, None] / np.linalg.norm(B, axis=1)[None, :]
    return names, cs(E, E), cs(E2, E2), cs(E, E2)


def toy_grad():
    A = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, -1.0]])
    z = np.array([1.0, 0.5]); W = np.array([[0.1, 0.0], [0.0, 0.1]])
    losses = []
    for _ in range(6):
        p = _sm(A @ (W @ z)); losses.append(-np.log(p[0]))
        g = p.copy(); g[0] -= 1
        W = W - 0.5 * np.outer(A.T @ g, z)
    return losses


def toy_resampler():
    X = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [-1.0, 0.5]])
    Q = np.array([[2.0, 0.0], [0.0, 2.0]])
    A = _sm(Q @ X.T / np.sqrt(2))
    return X, Q, A, A @ X


def toy_gate():
    y = np.array([1.0, -0.5, 0.3, 0.8]); a = np.array([0.5, 0.5, -1.0, 0.2])
    return y, a, [(al, np.tanh(al), y + np.tanh(al) * a) for al in [0.0, 0.1, 0.5, 2.0]]


def toy_steer():
    K = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [0.5, 0.5, 0.0]])
    qs = {"질문 A: 자동차는 무슨 색?": np.array([0.0, 3.0, 0.0]), "질문 B: 사람은 몇 명?": np.array([0.0, 0.0, 3.0])}
    return K, {k: _sm(q @ K.T / np.sqrt(3)) for k, q in qs.items()}


def mask_matrices():
    """7 tokens V1 V2 V3 Q1 Q2 A1 A2 -> boolean allowed matrices for panels a, c; b uses order Q V A."""
    n = 7
    causal = np.tril(np.ones((n, n), bool))
    pre = causal.copy(); pre[:5, :5] = True
    return causal, pre


def _grid(ax, x, y, vals, cell=5.0, fmt="{:.2f}", fs=9, cmap=None, vmax=None, edge="#333333"):
    """draw a numeric grid, top-left at (x, y) with y going downward in data space."""
    vals = np.asarray(vals)
    nr, nc = vals.shape
    from matplotlib.patches import Rectangle
    for i in range(nr):
        for j in range(nc):
            v = vals[i, j]
            if cmap is None:
                fc = "white"
            else:
                import matplotlib.pyplot as plt
                fc = plt.get_cmap(cmap)(0.05 + 0.75 * (v / (vmax if vmax else vals.max() or 1)))
            ax.add_patch(Rectangle((x + j * cell, y - (i + 1) * cell), cell, cell, fc=fc, ec=edge, lw=1.0))
            ax.text(x + j * cell + cell / 2, y - i * cell - cell / 2, fmt.format(v), ha="center", va="center", fontsize=fs)


# ------------------------------------------------------------------ 1. two spaces
@register("10_diag_e_spaces")
def _():
    fig, ax = new_ax(12.5, 6.2, (0, 125), (0, 62), "비전 인코더의 출력 공간과 LLM의 입력 공간은 서로 다른 세계다")
    rng = np.random.default_rng(5)
    # left world
    box(ax, 2, 14, 46, 40, "", fc="#f2fbf2", ec=C["green"], lw=1.6)
    text(ax, 4, 51, "비전 인코더 출력 공간  R^1024", fs=11, bold=True, color="#1d6b1d")
    pts = rng.normal([22, 32], [7, 5], (60, 2))
    ax.scatter(pts[:, 0], pts[:, 1], s=16, c=C["green"], alpha=0.7)
    text(ax, 4, 18.5, "ViT 한 장 = 패치 벡터 576개 (점 60개로 줄여 그림)", fs=9)
    # right world
    box(ax, 77, 14, 46, 40, "", fc="#faf4ff", ec="#7b3fa0", lw=1.6)
    text(ax, 79, 51, "LLM 입력 임베딩 공간  R^4096", fs=11, bold=True, color="#5a2d78")
    words = {"cat": (88, 40), "dog": (94, 37), "car": (108, 28), "truck": (113, 31), "red": (98, 24), "a": (86, 28)}
    for w, (x, y) in words.items():
        ax.scatter([x], [y], s=60, c="#7b3fa0", zorder=3)
        text(ax, x + 1.2, y + 1.8, w, fs=9)
    text(ax, 79, 18.5, "LLM이 학습 중 본 영역 = 임베딩 표의 단어 점들 부근", fs=9)
    # forbidden arrow
    arrow(ax, (49, 33), (76, 33), "", color=C["acc"], lw=2.5)
    text(ax, 62.5, 38, "그대로 넣으면?", fs=11, ha="center", color=C["acc"], bold=True)
    text(ax, 62.5, 29.5, "X", fs=26, ha="center", color=C["acc"], bold=True)
    # three reasons
    y0 = 9.5
    box(ax, 2, 1.5, 38, 9.5, "(1) 차원이 다르다\n1024 vs 4096: 내적조차 계산 불가", fc="#fff3f3", fs=9, ec=C["acc"])
    box(ax, 43, 1.5, 38, 9.5, "(2) 축의 의미가 다르다\n차원이 같아도 i번째 축이 가리키는 것이 다름", fc="#fff3f3", fs=9, ec=C["acc"])
    box(ax, 84, 1.5, 39, 9.5, "(3) 개수가 다르다\nViT는 576개 벡터, 단어 자리는 1개씩 순서대로", fc="#fff3f3", fs=9, ec=C["acc"])
    return fig


# ------------------------------------------------------------------ 2. cosine toys
@register("10_diag_e_cosine")
def _():
    plt = setup_mpl()
    names, W1, W2, X = toy_rotation()
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.6), gridspec_kw={"width_ratios": [1.25, 1, 1]})
    ax = axs[0]
    for d, col in [(16, "#ff7f0e"), (64, "#1f77b4"), (1024, "#2ca02c"), (4096, "#d62728")]:
        c = toy_cosine_hist(d)
        ax.hist(c, bins=np.linspace(-1, 1, 81), density=True, alpha=0.55, color=col, label=f"d={d}  (표준편차 {c.std():.3f})")
    ax.set_xlabel("두 독립 임베딩 표에서 '같은 개념'의 코사인", fontsize=10)
    ax.set_ylabel("밀도", fontsize=10)
    ax.set_title("(a) 독립 초기화 두 표: 코사인은 0 근처 잡음", fontsize=11, loc="left", fontweight="bold")
    ax.legend(fontsize=9)
    for k, (M, ttl) in enumerate([(W1, "(b) 같은 표 안: 의미 구조가 있다"), (X, "(c) 표 1 vs 축을 돌린 표 2: 같은 개념끼리도 무관")]):
        a = axs[k + 1]
        a.imshow(M, cmap="RdBu_r", vmin=-1, vmax=1)
        for i in range(5):
            for j in range(5):
                a.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=9)
        a.set_xticks(range(5)); a.set_xticklabels(names if k == 0 else [n + "'" for n in names], fontsize=9)
        a.set_yticks(range(5)); a.set_yticklabels(names, fontsize=9)
        a.set_title(ttl, fontsize=10, loc="left", fontweight="bold")
        if k == 1:
            from matplotlib.patches import Rectangle
            for i in range(5):
                a.add_patch(Rectangle((i - .5, i - .5), 1, 1, fill=False, ec="black", lw=2))
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ 3. projection shapes
@register("10_diag_e_proj_shapes")
def _():
    fig, ax = new_ax(13, 6.6, (0, 130), (0, 66), "연결 부품 = 행렬곱: 선형 투영과 2층 MLP의 모양과 파라미터 수")
    # linear row
    text(ax, 2, 61, "(A) 선형 투영 (LLaVA 1.0, PaliGemma)", fs=11, bold=True)
    box(ax, 2, 38, 16, 18, "Z\n576 x 1024\n(ViT 패치\n특징, frozen)", fc=C["frozen"], fs=9)
    text(ax, 20.3, 47, "x", fs=16, ha="center")
    box(ax, 23, 38, 13, 18, "W\n1024 x 4096\n학습", fc=C["train"], fs=9, bold=True)
    text(ax, 38.3, 47, "=", fs=16, ha="center")
    box(ax, 41, 38, 22, 18, "H\n576 x 4096\n(시각 토큰: LLM 입력\n임베딩과 같은 모양)", fc=C["vis"], fs=9)
    text(ax, 66, 54, "파라미터 = 1024 x 4096 = 4,194,304", fs=10, bold=True)
    text(ax, 66, 49.5, "(+ 편향 4096 = 4,198,400)", fs=10)
    text(ax, 66, 44.5, "7B LLM 대비 약 0.06 %", fs=10)
    text(ax, 66, 40.0, "모든 패치에 같은 W를 적용 (행마다 독립)", fs=10)
    # mlp row
    text(ax, 2, 31, "(B) 2층 MLP (LLaVA-1.5 계열)", fs=11, bold=True)
    box(ax, 2, 8, 16, 18, "Z\n576 x 1024", fc=C["frozen"], fs=9)
    arrow(ax, (18.5, 17), (22, 17))
    box(ax, 22, 8, 14, 18, "W1\n1024 x 4096\n+ b1 4096\n학습", fc=C["train"], fs=9, bold=True)
    arrow(ax, (36.5, 17), (40, 17))
    box(ax, 40, 11, 9, 12, "GELU\n(비선형)", fc="#ffffff", fs=9)
    arrow(ax, (49.5, 17), (53, 17))
    box(ax, 53, 8, 14, 18, "W2\n4096 x 4096\n+ b2 4096\n학습", fc=C["train"], fs=9, bold=True)
    arrow(ax, (67.5, 17), (71, 17))
    box(ax, 71, 8, 17, 18, "H\n576 x 4096", fc=C["vis"], fs=9)
    text(ax, 91, 24, "W1: 1024x4096 + 4096 = 4,198,400", fs=10)
    text(ax, 91, 19.5, "W2: 4096x4096 + 4096 = 16,781,312", fs=10)
    text(ax, 91, 14.0, "합계 20,979,712 (약 21.0 M)", fs=10, bold=True)
    text(ax, 91, 9.5, "7B 대비 약 0.30 %", fs=10)
    return fig


# ------------------------------------------------------------------ 4. training flow through frozen LLM
@register("10_diag_e_train_flow")
def _():
    plt = setup_mpl()
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(14, 6), gridspec_kw={"width_ratios": [2.35, 1]})
    ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
    ax.set_title("projector 학습: 손실 기울기는 frozen LLM을 '통과'해 projector에만 도착한다", fontsize=12, fontweight="bold", loc="left")
    box(ax, 2, 40, 14, 12, "이미지", fc=C["img"], fs=10)
    arrow(ax, (16.5, 46), (20, 46))
    box(ax, 20, 38, 17, 16, "비전 인코더\n(frozen)", fc=C["frozen"], fs=10)
    arrow(ax, (37.5, 46), (41, 46))
    text(ax, 39, 56.2, "Z 576x1024", fs=9, ha="center")
    box(ax, 41, 38, 16, 16, "projector W\n(학습)", fc=C["train"], fs=10, bold=True)
    arrow(ax, (57.5, 46), (62, 46))
    text(ax, 60, 56.2, "H 576x4096", fs=9, ha="center")
    box(ax, 62, 38, 36, 16, "", fc="#ffffff")
    text(ax, 80, 49.5, "LLM 입력 줄", fs=9, ha="center")
    token_row(ax, 63.5, 40, ["V1", "...", "V576", "프롬프트"], [C["vis"], C["vis"], C["vis"], C["txt"]], w=7.6, h=6, gap=0.8, fs=8)
    box(ax, 41, 14, 57, 18, "LLM (frozen): 가중치는 한 번도 갱신되지 않는다\n각 위치에서 다음 토큰 확률 p(.) 계산", fc=C["frozen"], fs=10)
    arrow(ax, (80, 38.5), (80, 32.5))
    box(ax, 62, 1.5, 36, 8, "정답 캡션 토큰과 비교  ->  손실 L (cross-entropy)", fc=C["txt"], fs=9)
    arrow(ax, (80, 13.5), (80, 9.8))
    arrow(ax, (62, 5.5), (46, 5.5), "", color=C["acc"], lw=2.2, ls="--")
    arrow(ax, (46, 5.5), (46, 13.8), "", color=C["acc"], lw=2.2, ls="--")
    arrow(ax, (46, 32.5), (48, 37.7), "", color=C["acc"], lw=2.2, ls="--")
    text(ax, 3, 24, "역전파 (빨간 점선):\n기울기가 LLM 안을 지나\nprojector W까지 도달.\nLLM 가중치는 기울기를 받아도\n갱신하지 않는다 (frozen).", fs=9, color=C["acc"])
    text(ax, 3, 8, "회색 = frozen, 분홍 = 학습되는 부분", fs=9)
    # loss curve
    ls = toy_grad()
    ax2.plot(range(6), ls, "o-", color=C["acc"])
    for i, v in enumerate(ls):
        ax2.text(i, v + 0.04, f"{v:.3f}", fontsize=9, ha="center")
    ax2.set_xlabel("update 횟수 (lr 0.5)", fontsize=10)
    ax2.set_ylabel("정답 단어의 -ln p", fontsize=10)
    ax2.set_title("장난감: 2x2 W만 갱신해도 손실이 준다", fontsize=10, loc="left", fontweight="bold")
    ax2.set_ylim(0, 1.2)
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ 5. family 1: per-token projection (+ 2x2 merge)
@register("10_diag_e_linear")
def _():
    from matplotlib.patches import Rectangle
    fig, ax = new_ax(13, 6.4, (0, 130), (0, 64), "계열 1: 토큰별 투영 (linear/MLP). 토큰 개수는 그대로, 차원만 바뀐다")
    text(ax, 2, 59, "(A) 기본형: N개 입, N개 출 (LLaVA)", fs=11, bold=True)
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((3 + j * 3.2, 38 + (3 - i) * 3.2), 3.2, 3.2, fc=C["vis"], ec="#333", lw=0.8))
    text(ax, 3, 35.0, "ViT 패치 특징 Z\n(예: 4x4=16개, d_v=1024)", fs=9)
    arrow(ax, (17, 44), (24, 44))
    box(ax, 24, 36, 18, 16, "같은 W (또는 MLP)\n토큰마다 따로 적용\n학습", fc=C["train"], fs=9, bold=True)
    arrow(ax, (42.5, 44), (49.5, 44))
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((50 + j * 3.2, 38 + (3 - i) * 3.2), 3.2, 3.2, fc="#e8f7e8", ec="#333", lw=0.8))
    text(ax, 50, 35.0, "H: 16개 시각 토큰, d=4096\n(공간 격자 그대로 보존)", fs=9)
    arrow(ax, (64, 44), (70, 44))
    box(ax, 70, 38, 22, 12, "LLM 입력 줄에\n16토큰을 그대로 더한다", fc=C["llm"], fs=9)
    text(ax, 95, 44, "얻는 것: 패치 단위 디테일 보존\n잃는 것: 토큰 수 = 패치 수\n(해상도 2배 -> 토큰 4배)", fs=9)
    text(ax, 2, 28, "(B) 2x2 병합형: 이웃 4패치를 채널로 이어 붙인 뒤 투영 (Qwen2-VL 계열)", fs=11, bold=True)
    for i in range(4):
        for j in range(4):
            col = ["#c8f0c8", "#a9dca9"][((i // 2) + (j // 2)) % 2]
            ax.add_patch(Rectangle((3 + j * 3.2, 7 + (3 - i) * 3.2), 3.2, 3.2, fc=col, ec="#333", lw=0.8))
    ax.add_patch(Rectangle((3, 13.4), 6.4, 6.4, fill=False, ec=C["acc"], lw=2))
    text(ax, 3, 4.2, "Z: 16개 x d_v (2x2씩 묶음)", fs=9)
    arrow(ax, (17, 14), (24, 14))
    box(ax, 24, 6, 18, 16, "2x2 이웃을 이어 붙여\n4 d_v 채널로\n -> MLP (학습)", fc=C["train"], fs=9, bold=True)
    arrow(ax, (42.5, 14), (49.5, 14))
    for i in range(2):
        for j in range(2):
            ax.add_patch(Rectangle((50 + j * 6.4, 7 + (1 - i) * 6.4), 6.4, 6.4, fc="#e8f7e8", ec="#333", lw=1.0))
    text(ax, 50, 4.2, "H: 4개 시각 토큰, d=4096", fs=9)
    text(ax, 68, 14, "토큰 수 1/4 (576 -> 144).\n4패치의 정보가 한 토큰 벡터 안에\n함께 담긴다.", fs=9)
    return fig


# ------------------------------------------------------------------ 6. family 2: learned-query resampler
@register("10_diag_e_resampler")
def _():
    plt = setup_mpl()
    X, Q, A, O = toy_resampler()
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(14.5, 6), gridspec_kw={"width_ratios": [1.5, 1]})
    ax.set_xlim(0, 100); ax.set_ylim(0, 64); ax.axis("off")
    ax.set_title("계열 2: learned-query resampler. 출력 개수 = 질의 개수 M", fontsize=11, fontweight="bold", loc="left")
    box(ax, 3, 36, 26, 20, "시각 특징 X (frozen 인코더)\nN x d  (장난감 N=4, d=2)\n= keys 와 values", fc=C["frozen"], fs=9)
    box(ax, 3, 6, 26, 20, "학습되는 질의 Q\nM x d  (장난감 M=2)\n입력과 무관한\n파라미터 행렬", fc=C["train"], fs=9, bold=True)
    box(ax, 41, 18, 24, 26, "cross-attention\nsoftmax(Q X^T / sqrt d)\n   -> A  (M x N)\nA 곱하기 X\n   -> O  (M x d)", fc=C["llm"], fs=9, bold=True)
    arrow(ax, (29.5, 46), (40.5, 36)); arrow(ax, (29.5, 16), (40.5, 26))
    box(ax, 73, 22, 25, 18, "O: M x d\nM개의 시각 토큰\n(-> 선형층 -> LLM)", fc=C["vis"], fs=9)
    arrow(ax, (65.5, 31), (72.5, 31))
    text(ax, 3, 1.5, "N이 4든 400이든 출력은 M x d", fs=10, color=C["acc"], bold=True)
    text(ax, 3, 60.5, "Flamingo: M=64 (Perceiver Resampler), BLIP-2: M=32 (Q-Former)", fs=9)
    ax2.imshow(A, cmap="Blues", vmin=0, vmax=0.6)
    for i in range(2):
        for j in range(4):
            ax2.text(j, i, f"{A[i, j]:.3f}", ha="center", va="center", fontsize=11)
    ax2.set_xticks(range(4)); ax2.set_xticklabels([f"x{j+1}={X[j].tolist()}" for j in range(4)], fontsize=8, rotation=25)
    ax2.set_yticks(range(2)); ax2.set_yticklabels([f"q{i+1}={Q[i].tolist()}\n출력 {np.round(O[i], 3).tolist()}" for i in range(2)], fontsize=9)
    ax2.set_title("실제 계산한 attention 가중치 A (각 행 합 1)", fontsize=10, loc="left", fontweight="bold")
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ 7. family 3: gated cross-attention inside the LLM
@register("10_diag_e_xattn")
def _():
    plt = setup_mpl()
    y, a, rows = toy_gate()
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(14.5, 6.6), gridspec_kw={"width_ratios": [1.2, 1]})
    ax.set_xlim(0, 100); ax.set_ylim(0, 70); ax.axis("off")
    ax.set_title("계열 3: LLM 층 사이의 gated cross-attention (Flamingo)", fontsize=11, fontweight="bold", loc="left")
    box(ax, 4, 3, 40, 8, "글 토큰 임베딩  L x 4096  (이미지 토큰 없음)", fc=C["txt"], fs=9)
    box(ax, 4, 15, 40, 9, "LLM 블록 k  (frozen)", fc=C["frozen"], fs=10)
    box(ax, 4, 29, 40, 13, "gated cross-attention (학습)\nQ = 글의 은닉 상태 y\nK, V = 시각 토큰", fc=C["train"], fs=9, bold=True)
    box(ax, 4, 47, 40, 9, "LLM 블록 k+1  (frozen)", fc=C["frozen"], fs=10)
    for y0, y1 in [(11, 15), (24, 29), (42, 47), (56, 60)]:
        arrow(ax, (24, y0), (24, y1))
    text(ax, 24, 63, "... 다음 층 ... 다음 토큰 확률", fs=9, ha="center")
    box(ax, 58, 29, 38, 13, "시각 토큰 64 x d\n(Perceiver Resampler 출력)", fc=C["vis"], fs=9)
    arrow(ax, (57.5, 35.5), (44.5, 35.5))
    text(ax, 51, 38.5, "K, V", fs=9, ha="center")
    text(ax, 50, 22, "글 토큰이 질의이므로 출력 개수 = 글 토큰 수 L.\n시각 토큰 64개는 시퀀스 길이를 늘리지 않는다.", fs=9)
    text(ax, 50, 12, "y' = y + tanh(alpha) * XATTN(y, Z')\nalpha: 학습 가능한 스칼라, 초기값 0", fs=9, bold=True)
    ax2.axis("off")
    ax2.set_title("tanh 게이트 장난감\ny = [1.0, -0.5, 0.3, 0.8],  XATTN 출력 a = [0.5, 0.5, -1.0, 0.2]", fontsize=9, loc="left", fontweight="bold")
    cells = [[f"{al:g}", f"{g:.3f}", "[" + ", ".join(f"{v:.3f}" for v in yp) + "]"] for al, g, yp in rows]
    tb = ax2.table(cellText=cells, colLabels=["alpha", "tanh(alpha)", "y' = y + tanh(alpha) a"], loc="center", cellLoc="center")
    tb.auto_set_font_size(False); tb.set_fontsize(10); tb.scale(1, 2.2)
    ax2.text(0.0, 0.14, "alpha=0 이면 y' = y: LLM이 이미지를 없는 것처럼 시작한다.\n기울기: d tanh/d alpha = 1 (alpha=0), 0.071 (alpha=2).", fontsize=9, transform=ax2.transAxes)
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ 8. family 4: pooling vs merge
@register("10_diag_e_merge")
def _():
    fig, ax = new_ax(13, 5.8, (0, 130), (0, 58), "계열 4: 병합과 풀링으로 토큰 줄이기. 평균은 흐리게, 채널 병합은 보존")
    G = np.zeros((4, 4)); G[1, 2] = 1.0
    text(ax, 2, 53, "원본 4x4 패치\n(한 패치만 값 1: 가는 선)", fs=10, bold=True)
    _grid(ax, 3, 47, G, cell=5.5, fmt="{:.0f}", fs=10)
    pooled = G.reshape(2, 2, 2, 2).mean(axis=(1, 3))
    text(ax, 40, 53, "(a) 2x2 평균 풀링 -> 4토큰", fs=10, bold=True)
    _grid(ax, 41, 49, pooled, cell=9, fmt="{:.2f}", fs=11, cmap="Blues", vmax=1.0)
    arrow(ax, (26.5, 36), (39.5, 36))
    text(ax, 40, 25.5, "1이 0.25로 희석. 이웃 3칸이 0이라\n값 1이 어느 칸에 있었는지 알 수 없다.", fs=9)
    Mg = G.reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(2, 2, 4)
    text(ax, 78, 53, "(b) 2x2 채널 병합 -> 4토큰 x 4채널", fs=10, bold=True)
    for i in range(2):
        for j in range(2):
            _grid(ax, 78 + j * 25, 48 - i * 9, Mg[i, j].reshape(1, 4), cell=5.0, fmt="{:.0f}", fs=10, cmap="Reds", vmax=1.0)
    text(ax, 78, 24, "토큰 4개가 되었지만 각 토큰은 4개 값을 모두 보유\n(채널 순서가 4칸 중 어느 칸인지를 말해 준다).\n이후 MLP가 4 d_v -> 4096으로 투영.", fs=9)
    text(ax, 3, 8, "공통: 토큰 수 576 -> 144 (1/4). 풀링은 파라미터가 없고, 병합은 MLP 파라미터가 있다.\n둘 다 이웃끼리 비슷하다는 가정에 기댄다. 작은 글자나 가는 선처럼 값이 한 칸에 몰린 디테일에 약하다.", fs=9)
    return fig


# ------------------------------------------------------------------ 9. family 5: discretise (VQ)
@register("10_diag_e_vq")
def _():
    fig, ax = new_ax(13, 5.6, (0, 130), (0, 56), "계열 5 (맛보기): 연결 부품 없이 이미지를 같은 어휘의 정수 토큰으로 (Chameleon, 6.1절)")
    box(ax, 2, 30, 16, 16, "이미지\n512x512", fc=C["img"], fs=10)
    arrow(ax, (18.5, 38), (23, 38))
    box(ax, 23, 30, 20, 16, "VQ 인코더\n+ 코드북 8192\n(가장 가까운\n항목 번호)", fc=C["train"], fs=9)
    arrow(ax, (43.5, 38), (48, 38))
    text(ax, 33, 27, "출력: 1024개 id", fs=9, ha="center")
    token_row(ax, 48, 35, ["7415", "902", "5", "...", "3321"], [C["vis"]] * 5, w=8.5, h=6, gap=0.8, fs=9)
    text(ax, 48, 31.5, "이미지 토큰 id (예시값)", fs=9)
    token_row(ax, 4, 14, ["a", "photo", "of", "<img>", "7415", "902", "...", "</img>", "cat"], [C["txt"], C["txt"], C["txt"], C["act"], C["vis"], C["vis"], C["vis"], C["act"], C["txt"]], w=11.5, h=7, gap=1.0, fs=9)
    text(ax, 4, 9.5, "하나의 어휘 (65,536개)에 글 토큰과 이미지 토큰 8192개가 함께 있다. 다음 토큰 예측 하나로 둘을 모두 다룬다.", fs=9)
    text(ax, 4, 4, "얻는 것: connector 없음, 이미지도 생성 가능.  잃는 것: 코드북 반올림으로 디테일 손실.", fs=9, bold=True)
    return fig


# ------------------------------------------------------------------ 10. concrete input-sequence layout
@register("10_diag_e_layout")
def _():
    fig, ax = new_ax(14, 7.4, (0, 140), (0, 74), "LLM 입력 줄: <image> 한 칸이 시각 토큰 576개로 바뀐다 (장난감 길이: 글 40토큰 + 시각 576토큰)")
    text(ax, 2, 68, "(1) 토크나이즈 직후: 글 id 열, <image>는 자리표시 1토큰 (길이 41)", fs=10, bold=True)
    token_row(ax, 2, 61, ["BOS", "시스템\n프롬프트 15", "<image>", "질문 12", "답변 12\n(EOS 포함)"],
              [C["txt"], C["txt"], C["act"], C["txt"], "#f6d8a8"], w=22, h=5.5, gap=1.2, fs=9)
    arrow(ax, (37, 60.5), (37, 55))
    text(ax, 40, 57.5, "자리표시를 연결 부품 출력 H (576 x 4096)로 교체", fs=9, color=C["acc"], bold=True)
    text(ax, 2, 52, "(2) 임베딩 이후: 벡터 열 616 x 4096 (모양만 비례)", fs=10, bold=True)
    xs = [2, 12, 28, 100, 113]
    ws = [9, 15, 71, 12, 14]
    labs = ["BOS\n1", "시스템 15\n(1+15=16행)", "V1 ... V576   (시각 토큰 576행, connector가 만든 벡터)", "질문\n12", "답변\n12"]
    cols = [C["txt"], C["txt"], C["vis"], C["txt"], "#f6d8a8"]
    for x, w, l, c in zip(xs, ws, labs, cols):
        box(ax, x, 44, w, 6.5, l, fc=c, fs=9)
    # position ids
    text(ax, 2, 41, "위치 id: 0", fs=9)
    text(ax, 12, 41, "1 ... 15", fs=9)
    text(ax, 28, 41, "16 ... 591  (576개. 격자의 아래 이웃은 id가 24 차이)", fs=9)
    text(ax, 100, 41, "592 ... 603", fs=9)
    text(ax, 113, 41, "604 ... 615", fs=9)
    # shapes
    text(ax, 2, 34, "(3) 모양 계산", fs=10, bold=True)
    box(ax, 2, 22, 40, 9, "글 임베딩 E_text\n(1+15+12+12 = 40) x 4096\n임베딩 표에서 id로 조회", fc=C["txt"], fs=9)
    box(ax, 48, 22, 40, 9, "시각 임베딩 H\n576 x 4096\nZ(576x1024) -> projector", fc=C["vis"], fs=9)
    arrow(ax, (42.5, 26.5), (47.5, 26.5), "", style="-")
    text(ax, 45, 27.2, "+", fs=16, ha="center")
    arrow(ax, (88.5, 26.5), (95, 26.5))
    box(ax, 96, 20, 42, 12, "LLM 입력  (576 + 40) x 4096 = 616 x 4096\n한 줄. 순서: 앞 16행 / 시각 576행 / 뒤 24행", fc=C["llm"], fs=9, bold=True)
    text(ax, 2, 14, "LLM이 보는 것은 616개의 4096차원 벡터뿐이다. 어느 행이 이미지에서 왔는지는 입력 어디에도 적혀 있지 않다.\n그 사실을 아는 것은 학습으로 projector가 그렇게 만들었기 때문이다.", fs=10)
    text(ax, 2, 5, "참고: 구현에 따라 <image> 앞뒤에 <im_start>, <im_end> 같은 구분 토큰을 더 쓰기도 한다. 위의 길이는 설명용 가정이다.", fs=9, color=C["gray"])
    return fig


# ------------------------------------------------------------------ 11. attention masks
@register("10_diag_e_masks")
def _():
    plt = setup_mpl()
    from matplotlib.patches import Rectangle
    n = 7
    causal, pre = mask_matrices()
    toks_a = ["V1", "V2", "V3", "Q1", "Q2", "A1", "A2"]
    toks_b = ["Q1", "Q2", "V1", "V2", "V3", "A1", "A2"]
    fig, axs = plt.subplots(1, 4, figsize=(20, 5.6), gridspec_kw={"width_ratios": [1, 1, 1, 1.15]})
    def draw(a, M, rows, cols, ttl, hl=None, cross=None):
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                col = "#8fd18f" if M[i, j] else "#f2f2f2"
                if cross is not None and j >= cross:
                    col = "#9fc5f0" if M[i, j] else "#f2f2f2"
                a.add_patch(Rectangle((j, i), 1, 1, fc=col, ec="#999", lw=0.6))
        a.set_xlim(0, M.shape[1]); a.set_ylim(M.shape[0], 0)
        a.set_xticks(np.arange(M.shape[1]) + 0.5); a.set_xticklabels(cols, fontsize=9)
        a.set_yticks(np.arange(M.shape[0]) + 0.5); a.set_yticklabels(rows, fontsize=9)
        a.xaxis.tick_top(); a.set_aspect("equal")
        a.set_title(ttl, fontsize=10, fontweight="bold", loc="left", pad=28)
        if hl is not None:
            r0, r1, c0, c1, lab = hl
            a.add_patch(Rectangle((c0, r0), c1 - c0, r1 - r0, fill=False, ec=C["acc"], lw=2.5, ls="--"))
            a.set_xlabel(lab, fontsize=10, color=C["acc"], labelpad=8)
    draw(axs[0], causal, toks_a, toks_a, "(a) 이미지 먼저 + causal\n(LLaVA, BLIP-2 계열)  허용 28쌍", hl=(0, 3, 3, 5, "V는 Q를 볼 수 없다"))
    draw(axs[1], causal, toks_b, toks_b, "(b) 이미지를 질문 뒤에 + causal\n허용 28쌍", hl=(2, 5, 0, 2, "V는 Q를 볼 수 있다"))
    draw(axs[2], pre, toks_a, toks_a, "(c) prefix-LM (이미지+질문 양방향)\nPaliGemma  허용 38쌍", hl=(0, 3, 3, 5, "V가 Q를 본다"))
    # cross attention panel
    M = np.zeros((4, 7), bool)
    for i in range(4):
        for j in range(4):
            M[i, j] = j <= i
        M[i, 4:] = True
    rows = ["Q1", "Q2", "A1", "A2"]; cols = ["Q1", "Q2", "A1", "A2", "V1", "V2", "V3"]
    draw(axs[3], M, rows, cols, "(d) cross-attention (Flamingo)\n글 self 10쌍 + 글->이미지 12쌍", cross=4,
         hl=(0, 4, 4, 7, "V는 LLM 시퀀스에 없다 (K,V일 뿐)"))
    fig.text(0.5, 0.01, "녹색 = 볼 수 있음, 회색 = 볼 수 없음 (행이 질의 토큰, 열이 키 토큰), 파란색 = 글 토큰이 시각 토큰에 거는 cross-attention", ha="center", fontsize=10)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    return fig


# ------------------------------------------------------------------ 12. loss masking
@register("10_diag_e_loss")
def _():
    plt = setup_mpl()
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(15, 5.2), gridspec_kw={"width_ratios": [2.4, 1]})
    ax.set_xlim(0, 100); ax.set_ylim(0, 52); ax.axis("off")
    ax.set_title("손실 마스킹: 답변 토큰 위치에서만 cross-entropy를 계산한다", fontsize=12, fontweight="bold", loc="left")
    toks = ["BOS", "시스템", "V1", "...", "V576", "질문 Q1", "...", "ASSIST:", "yellow", "taxi", "EOS"]
    cols = [C["txt"], C["txt"], C["vis"], C["vis"], C["vis"], C["txt"], C["txt"], C["txt"], "#f6d8a8", "#f6d8a8", "#f6d8a8"]
    pos = token_row(ax, 1, 34, toks, cols, w=8.2, h=7, gap=0.8, fs=8)
    text(ax, 1, 44.5, "입력 줄 (한 샘플)", fs=10, bold=True)
    text(ax, 1, 29, "label (정답 id)", fs=9, bold=True)
    labs = ["-100"] * 8 + ["yellow", "taxi", "EOS"]
    for i, (x, y) in enumerate(pos):
        on = i >= 8
        box(ax, x - 4.1, 20.5, 8.2, 6, labs[i], fc=("#ffd1d1" if on else "#eeeeee"), fs=8, bold=on)
    text(ax, 1, 17.5, "손실 계산 여부", fs=9, bold=True)
    for i, (x, y) in enumerate(pos):
        on = i >= 8
        text(ax, x, 13, "O" if on else "X", fs=14, ha="center", color=(C["acc"] if on else C["gray"]), bold=True)
    text(ax, 1, 5.5, "-100 = 무시(PyTorch cross-entropy ignore_index). 시각 토큰, 시스템, 질문에는 정답 id가 없으므로 손실 항이 없다.\n(위치 t의 출력이 t+1 토큰을 맞히는 구조이므로 label은 한 칸 어긋나게 정렬된다. 그림은 개념도.)", fs=9)
    # numeric
    p = np.array([0.5, 0.25, 0.8]); nll = -np.log(p)
    ax2.bar(["yellow", "taxi", "EOS"], nll, color=C["acc"], alpha=0.8)
    for i, v in enumerate(nll):
        ax2.text(i, v + 0.03, f"p={p[i]}\n-ln p={v:.3f}", ha="center", fontsize=9)
    ax2.axhline(nll.mean(), color="black", ls="--")
    ax2.text(2.45, nll.mean() + 0.03, f"평균 {nll.mean():.3f}", ha="right", fontsize=10)
    ax2.set_ylim(0, 1.9)
    ax2.set_title("답 토큰 3개의 손실과 평균", fontsize=10, loc="left", fontweight="bold")
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ 13. two-stage training
@register("10_diag_e_twostage")
def _():
    fig, ax = new_ax(14, 6.8, (0, 140), (0, 68), "2단계 학습의 논리 (LLaVA의 설정). 먼저 통역사만, 그다음 LLM까지")
    def stage(x0, title, enc, con, llm, data, lr):
        text(ax, x0, 62, title, fs=11, bold=True)
        for k, (nm, tr) in enumerate([("비전 인코더", enc), ("connector\n(projection)", con), ("LLM", llm)]):
            box(ax, x0, 46 - k * 14, 30, 11, nm + ("   학습" if tr else "   frozen"), fc=(C["train"] if tr else C["frozen"]), fs=10, bold=tr)
        text(ax, x0, 11, data, fs=9)
        text(ax, x0, 5, lr, fs=9)
    stage(3, "단계 1: 특징 정렬 (alignment)", False, True, False,
          "데이터: 필터링한 CC3M 이미지-캡션 595K쌍\n질문은 '간단히 묘사하라'류, 답 = 원래 캡션", "1 epoch, lr 2e-3, batch 128 (논문)")
    stage(52, "단계 2: 지시 튜닝 (end-to-end)", False, True, True,
          "데이터: LLaVA-Instruct-158K (대화, 상세 묘사, 추론)\n답 토큰만 손실", "3 epoch, lr 2e-5, batch 32 (논문)")
    text(ax, 98, 62, "읽는 법", fs=11, bold=True)
    text(ax, 98, 56, "단계 1: 이미지를 LLM이 읽을 수 있는\n'단어'로 번역하는 법만 배운다.\nLLM의 가중치는 손대지 않으므로\n글 능력이 상하지 않는다.", fs=9)
    text(ax, 98, 38, "단계 2: LLM도 풀어서 '이미지를 보고\n질문에 지시대로 답하는' 행동을\n배운다. 인코더는 두 단계 모두 frozen.", fs=9)
    text(ax, 98, 22, "Flamingo, BLIP-2: LLM을 끝까지 frozen.\nPrismatic 연구: 단계 1을 건너뛴\n단일 단계가 성능이 같거나 더 좋았다.\n(4.1절)", fs=9, color=C["blue"])
    return fig


# ------------------------------------------------------------------ 14. steering: question tokens select among fixed visual tokens
@register("10_diag_e_steer")
def _():
    plt = setup_mpl()
    K, W = toy_steer()
    fig, axs = plt.subplots(1, 3, figsize=(17, 5.4), gridspec_kw={"width_ratios": [1, 1, 1.5]})
    names = ["P1\n하늘", "P2\n자동차", "P3\n사람", "P4\n도로"]
    for a, (q, w), col in zip(axs[:2], W.items(), ["#1f77b4", "#d62728"]):
        a.bar(names, w, color=col, alpha=0.8)
        for i, v in enumerate(w):
            a.text(i, v + 0.015, f"{v:.3f}", ha="center", fontsize=10)
        a.set_ylim(0, 0.8)
        a.set_title(q + "\n(질의 벡터가 다름, 시각 토큰은 동일)", fontsize=10, loc="left", fontweight="bold")
        a.set_ylabel("질문 토큰의 attention 가중치", fontsize=9)
    a = axs[2]
    a.set_xlim(0, 100); a.set_ylim(0, 60); a.axis("off")
    a.set_title("질문이 시각 정보에 개입하는 두 지점", fontsize=10, loc="left", fontweight="bold")
    text(a, 1, 55, "BLIP-2 (instruction-agnostic)", fs=9, bold=True)
    box(a, 1, 40, 22, 11, "이미지 특징", fc=C["frozen"], fs=9)
    box(a, 30, 40, 26, 11, "Q-Former\n(질의만)", fc=C["train"], fs=9)
    box(a, 63, 40, 34, 11, "LLM: 시각 토큰 + 질문", fc=C["llm"], fs=9)
    arrow(a, (23.5, 45.5), (29.5, 45.5)); arrow(a, (56.5, 45.5), (62.5, 45.5))
    text(a, 1, 33, "InstructBLIP (instruction-aware)", fs=9, bold=True)
    box(a, 1, 18, 22, 11, "이미지 특징", fc=C["frozen"], fs=9)
    box(a, 30, 18, 26, 11, "Q-Former\n(질의 + 지시문)", fc=C["train"], fs=9)
    box(a, 63, 18, 34, 11, "LLM: 시각 토큰 + 질문", fc=C["llm"], fs=9)
    arrow(a, (23.5, 23.5), (29.5, 23.5)); arrow(a, (56.5, 23.5), (62.5, 23.5))
    box(a, 30, 3, 26, 8, "지시문 텍스트", fc=C["txt"], fs=9)
    arrow(a, (43, 11.5), (43, 17.5))
    text(a, 60, 7, "시각 특징 추출 단계에서도\n질문을 반영한다", fs=9, color=C["acc"])
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ 15. where is the image injected
@register("10_diag_e_inject")
def _():
    fig, ax = new_ax(15, 6.6, (0, 150), (0, 66), "이미지를 어디에 넣는가: 세 가지 주입 위치")
    def llm(x, y, w, h, lab="LLM (decoder)"):
        box(ax, x, y, w, h, lab, fc=C["llm"], fs=10)
    # A
    text(ax, 2, 61, "(A) 입력 이어 붙이기", fs=11, bold=True)
    token_row(ax, 3, 6, ["V"] * 4 + ["T"] * 3, [C["vis"]] * 4 + [C["txt"]] * 3, w=5.2, h=5, gap=0.6, fs=9)
    llm(3, 18, 40, 30)
    arrow(ax, (23, 11.3), (23, 17.7))
    text(ax, 3, 52, "시각 토큰이 글 토큰과 한 줄에 선다\n층마다 self-attention으로 섞인다", fs=9)
    text(ax, 3, 1.5, "LLaVA, PaliGemma, Qwen2-VL", fs=9, bold=True)
    # B
    text(ax, 53, 61, "(B) LLM 층 사이 cross-attention", fs=11, bold=True)
    token_row(ax, 54, 6, ["T"] * 4, [C["txt"]] * 4, w=5.2, h=5, gap=0.6, fs=9)
    box(ax, 54, 18, 30, 7, "LLM 블록 (frozen)", fc=C["frozen"], fs=9)
    box(ax, 54, 28, 30, 7, "gated x-attn (학습)", fc=C["train"], fs=9, bold=True)
    box(ax, 54, 38, 30, 7, "LLM 블록 (frozen)", fc=C["frozen"], fs=9)
    box(ax, 89, 28, 12, 7, "시각 토큰", fc=C["vis"], fs=9)
    arrow(ax, (88.5, 31.5), (84.5, 31.5))
    arrow(ax, (74, 11.3), (74, 17.7))
    text(ax, 54, 52, "시퀀스에는 글만 있다. 이미지는 K,V로만 참조", fs=9)
    text(ax, 54, 1.5, "Flamingo", fs=9, bold=True)
    # C
    text(ax, 103, 63.5, "(C) 학습 질의로 먼저 압축", fs=11, bold=True)
    box(ax, 103, 8, 18, 8, "이미지 특징\nN x d", fc=C["frozen"], fs=9)
    box(ax, 103, 21, 18, 10, "Q-Former\nM 질의", fc=C["train"], fs=9, bold=True)
    arrow(ax, (112, 16.3), (112, 20.7))
    token_row(ax, 103, 34, ["Q"] * 3 + ["T"] * 2, [C["vis"]] * 3 + [C["txt"]] * 2, w=5.2, h=4.5, gap=0.6, fs=9)
    arrow(ax, (112, 31.3), (112, 33.7))
    llm(103, 43, 36, 12)
    arrow(ax, (121, 38.7), (121, 42.7))
    text(ax, 103, 59.3, "M개(32)로 줄인 토큰을 입력 앞에 붙인다", fs=9)
    text(ax, 103, 1.5, "BLIP-2 (+ 선형층)", fs=9, bold=True)
    return fig
