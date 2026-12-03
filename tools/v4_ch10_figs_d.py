#!/usr/bin/env python
"""Chapter 10 figures, chunk D: contrastive learning (CLIP, InfoNCE, SigLIP, zero-shot).
Run via tools/v4_ch10_figs.py --only 10_diag_d_  (or 10_paper_ / 10_p09 / 10_p11 for crops).
All numbers drawn in the diagrams are computed in this file (numpy) so they can be reproduced."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # register, slide_crop, paper_crop, new_ax, box, arrow, text, save_fig, setup_mpl, C
import numpy as np

# toy similarity matrix used throughout the chapter section (rows = images, cols = texts)
S3 = np.array([[.8, .3, .1], [.2, .7, .4], [.1, .3, .6]])
IMG = ["I1 개", "I2 고양이", "I3 토끼"]
TXT = ["T1 '개'", "T2 '고양이'", "T3 '토끼'"]


def _plt():
    plt = setup_mpl()
    import matplotlib
    matplotlib.rcParams["mathtext.fontset"] = "dejavusans"
    return plt


def _logy(ax, ks):
    ax.set_yticks([10.0 ** k for k in ks])
    ax.set_yticklabels([("1" if k == 0 else f"1e{k}") for k in ks])
    ax.minorticks_off()


def _sm(x, axis):
    e = np.exp(x - x.max(axis=axis, keepdims=True))
    return e / e.sum(axis=axis, keepdims=True)


def _hm(ax, M, title, fmt="{:.2f}", cmap="Blues", vmin=None, vmax=None, xt=None, yt=None, fs=11, diag=True, thr=None):
    from matplotlib.patches import Rectangle
    M = np.asarray(M, float)
    ax.imshow(M, cmap=cmap, vmin=vmin, vmax=vmax)
    lo = M.min() if vmin is None else vmin
    hi = M.max() if vmax is None else vmax
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            if cmap == "RdBu_r":
                dark = abs(v) / max(abs(lo), abs(hi)) > (0.6 if thr is None else thr)
            else:
                dark = (v - lo) / (hi - lo + 1e-12) > (0.6 if thr is None else thr)
            ax.text(j, i, fmt.format(v), ha="center", va="center", fontsize=fs, color="white" if dark else "black")
    ax.set_xticks(range(M.shape[1]))
    ax.set_yticks(range(M.shape[0]))
    ax.set_xticklabels(xt if xt is not None else TXT[:M.shape[1]], fontsize=9)
    ax.set_yticklabels(yt if yt is not None else IMG[:M.shape[0]], fontsize=9)
    ax.set_title(title, fontsize=11, fontweight="bold")
    if diag:
        for i in range(min(M.shape)):
            ax.add_patch(Rectangle((i - .5, i - .5), 1, 1, fill=False, ec=C["acc"], lw=2.2))
    ax.tick_params(length=0)


# ------------------------------------------------------------------ paper figures and slide crops
@register("10_paper_clip_fig1")
def _():
    paper_crop("2103.00020", 2, (0.07, 0.075, 0.94, 0.307), "10_paper_clip_fig1")


@register("10_paper_clip_fig3")
def _():
    paper_crop("2103.00020", 5, (0.07, 0.083, 0.49, 0.362), "10_paper_clip_fig3")


@register("10_paper_siglip_alg1")
def _():
    paper_crop("2303.15343", 2, (0.50, 0.082, 0.94, 0.225), "10_paper_siglip_alg1")


@register("10_paper_siglip_fig1")
def _():
    paper_crop("2303.15343", 3, (0.07, 0.055, 0.94, 0.3725), "10_paper_siglip_fig1")


@register("10_paper_siglip_fig2")
def _():
    paper_crop("2303.15343", 4, (0.07, 0.06, 0.94, 0.281), "10_paper_siglip_fig2")


@register("10_p09_crop_a")
def _():
    slide_crop(9, (0.50, 0.38, 1.0, 0.66), "10_p09_crop_a")


@register("10_p11_crop_a")
def _():
    slide_crop(11, (0.0, 0.14, 1.0, 0.50), "10_p11_crop_a")


# ------------------------------------------------------------------ (a) problem
@register("10_diag_d_closed_vs_open")
def _():
    fig, ax = new_ax(12, 5.6, (0, 120), (0, 56), "닫힌 라벨 집합 vs 열린 캡션: 무엇으로 학습하나")
    text(ax, 3, 51, "(A) 분류 라벨 학습 (닫힌 집합)", 11, bold=True)
    box(ax, 3, 36, 14, 9, "이미지\n[3,224,224]", C["img"], fs=9)
    arrow(ax, (17, 40.5), (25, 40.5))
    box(ax, 25, 36, 16, 9, "CNN/ViT", C["vis"], fs=10)
    arrow(ax, (41, 40.5), (49, 40.5))
    box(ax, 49, 33, 22, 15, "1000개 로짓\n(고정된 클래스)\n개 / 고양이 / ...", C["train"], fs=9)
    text(ax, 3, 28, "- 라벨: 사람이 1000개 중 하나를 고른다 (비쌈)", 9.5)
    text(ax, 3, 24.5, "- 목록에 없는 클래스('코기가 낮잠 자는 사진')는 표현 불가", 9.5)
    text(ax, 3, 21, "- 새 클래스를 넣으려면 마지막 층부터 다시 학습", 9.5)
    text(ax, 3, 17.5, "- 학습이 끝난 모델이 아는 것: 클래스 번호 0..999", 9.5)
    text(ax, 3, 11.5, " ", 9.5)
    ax.plot([76, 76], [4, 52], color=C["gray"], lw=1, ls="--")
    text(ax, 80, 51, "(B) 웹 캡션 학습 (열린 어휘)", 11, bold=True)
    box(ax, 80, 36, 14, 9, "이미지", C["img"], fs=10)
    box(ax, 78, 22, 20, 9, "자유 문장\n'Pepper the aussie pup'", C["txt"], fs=8.5)
    arrow(ax, (94, 40.5), (101, 36))
    arrow(ax, (98, 26.5), (103, 31))
    box(ax, 101, 28, 16, 12, "같은 공간의\n벡터 두 개\n(가까워야 함)", C["llm"], fs=9)
    text(ax, 80, 17.5, "- 라벨 비용 0: alt-text 등이 이미 있음", 9.5)
    text(ax, 80, 14.5, "- 어휘 제한 없음: 어떤 문장이든 입력", 9.5)
    text(ax, 80, 11.5, "- 새 클래스 = 새 문장, 재학습 없음", 9.5)
    box(ax, 3, 1, 113, 6, "목표: 이미지와 그 캡션이 임베딩 공간에서 가까이 놓이는 두 인코더를 학습한다", C["white"], fs=10.5, bold=True)
    return fig


@register("10_diag_d_embedding_space")
def _():
    plt = _plt()
    rng = np.random.default_rng(3)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    pts = rng.uniform(-1, 1, size=(4, 2))
    names = ["개", "고양이", "토끼", "자동차"]
    cols = ["#d62728", "#1f77b4", "#2ca02c", "#9467bd"]
    ti_before = rng.uniform(-1, 1, size=(4, 2))
    ti_after = pts + np.array([[0.16, -0.12], [-0.15, -0.14], [0.17, 0.13], [-0.16, 0.12]])
    for ax, tp, ttl in [(axs[0], ti_before, "학습 전: 사진과 글이 제멋대로 흩어져 있다"),
                        (axs[1], ti_after, "학습 후: 짝은 가깝고 다른 짝은 멀다")]:
        for k in range(4):
            ax.scatter(*pts[k], marker="o", s=170, c=cols[k], edgecolor="k", zorder=3)
            ax.scatter(*tp[k], marker="s", s=150, c=cols[k], edgecolor="k", zorder=3)
            ax.plot([pts[k][0], tp[k][0]], [pts[k][1], tp[k][1]], color=cols[k], lw=1, ls="--", zorder=1)
            if ax is axs[1]:
                sx, sy = np.sign(tp[k] - pts[k])
                ax.annotate(names[k] + " 사진", pts[k], textcoords="offset points", xytext=(-58, 2) if sx > 0 else (12, 8), fontsize=9)
                ax.annotate("'" + names[k] + "' 글", tp[k], textcoords="offset points", xytext=(12, -16) if sx > 0 else (-52, -16), fontsize=9)
            else:
                ax.annotate(names[k] + " 사진", pts[k], textcoords="offset points", xytext=(-14, 12), fontsize=9)
                ax.annotate("'" + names[k] + "' 글", tp[k], textcoords="offset points", xytext=(-10, -18), fontsize=9)
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.4, 1.4)
        ax.set_title(ttl, fontsize=11, fontweight="bold")
        ax.set_xticks([])
        ax.set_yticks([])
    axs[0].text(-1.45, -1.3, "원 = 이미지 벡터, 네모 = 글 벡터 (개념도, 좌표는 임의)", fontsize=9)
    return fig


# ------------------------------------------------------------------ (b) vectors
@register("10_diag_d_vectors_angles")
def _():
    plt = _plt()
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 5.2))
    ax = axs[0]
    vecs = {"a=(3,4)": (3, 4), "b=(6,8)": (6, 8), "e=(4,3)": (4, 3), "c=(4,-3)": (4, -3), "f=(-3,-4)": (-3, -4)}
    cols = {"a=(3,4)": "k", "b=(6,8)": "#2ca02c", "e=(4,3)": "#1f77b4", "c=(4,-3)": "#ff7f0e", "f=(-3,-4)": "#d62728"}
    for n, v in vecs.items():
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=cols[n], lw=2.2 if n != "b=(6,8)" else 1.4,
                                                            ls="-" if n != "b=(6,8)" else "--"))
        ax.text(v[0] + .2, v[1] + .3, n, fontsize=10, color=cols[n])
    ax.set_xlim(-5, 8)
    ax.set_ylim(-6, 9.5)
    ax.axhline(0, color="#bbb", lw=.8)
    ax.axvline(0, color="#bbb", lw=.8)
    ax.set_aspect("equal")
    ax.set_title("2차원 벡터와 a=(3,4)에 대한 코사인", fontsize=11, fontweight="bold")
    rows = [("b=(6,8)", "50", "1.00", "0 deg"), ("e=(4,3)", "24", "0.96", "16.3 deg"), ("c=(4,-3)", "0", "0.00", "90 deg"),
            ("f=(-3,-4)", "-25", "-1.00", "180 deg")]
    ax.text(-4.8, 9.3, "벡터    a와의 내적   코사인   각도\n" + "\n".join(f"{r[0]:<10}{r[1]:>5}{r[2]:>9}{r[3]:>10}" for r in rows),
            fontsize=8.5, family="Malgun Gothic", va="top")
    ax = axs[1]
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(th), np.sin(th), color="#888", lw=1)
    for n, v in vecs.items():
        u = np.array(v) / np.hypot(*v)
        ax.annotate("", xy=u, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=cols[n], lw=2.2 if n != "b=(6,8)" else 1.4,
                                                            ls="-" if n != "b=(6,8)" else "--"))
    ax.text(0.62, 0.86, "a, b -> (0.6, 0.8)", fontsize=10)
    ax.text(0.86, 0.46, "e -> (0.8, 0.6)", fontsize=10, color="#1f77b4")
    ax.text(0.45, -0.88, "c -> (0.8, -0.6)", fontsize=10, color="#ff7f0e")
    ax.text(-0.95, -0.9, "f -> (-0.6,-0.8)", fontsize=10, color="#d62728")
    ax.set_xlim(-1.3, 1.5)
    ax.set_ylim(-1.2, 1.2)
    ax.set_aspect("equal")
    ax.axhline(0, color="#ddd", lw=.8)
    ax.axvline(0, color="#ddd", lw=.8)
    ax.set_title("L2 정규화: 모두 길이 1(단위원 위)로 -> 방향만 남는다", fontsize=11, fontweight="bold")
    return fig


# ------------------------------------------------------------------ (c) dual encoder
@register("10_diag_d_dual_encoder")
def _():
    fig, ax = new_ax(13, 7, (0, 130), (0, 70), "CLIP의 two-tower 구조 (ViT-L/14@336px 설정, 배치 n)")
    for (yy, lab, col, enc, encc, wl, shp_f, shp_e, fin, finc) in [
        (50, "이미지\n[n,336,336,3]", C["img"], "이미지 인코더\nViT-L/14 (24층, 폭 1024)\n패치 24x24=576개 + [CLS]", C["vis"], "선형 투영 W_i\n[1024,768]", "I_f [n,1024]", "I_e [n,768]", "단위벡터 n개\n(이미지 쪽)", C["img"]),
        (22, "글 (토큰 id)\n[n, l<=76]", C["txt"], "텍스트 인코더\nTransformer 12층, 폭 768\n(causal mask, [SOS]..[EOS])", C["llm"], "선형 투영 W_t\n[768,768]", "T_f [n,768]", "T_e [n,768]", "단위벡터 n개\n(글 쪽)", C["txt"])]:
        yc = yy + 5.5
        box(ax, 1, yy, 18, 11, lab, col, fs=9)
        arrow(ax, (19, yc), (23, yc))
        box(ax, 23, yy - 2, 27, 15, enc, encc, fs=9)
        arrow(ax, (50, yc), (63, yc), shp_f, off=(0, 1.5), fs=9)
        box(ax, 63, yy, 17, 11, wl, C["train"], fs=9)
        arrow(ax, (80, yc), (85, yc))
        box(ax, 85, yy, 14, 11, "L2 정규화", C["white"], fs=9)
        arrow(ax, (99, yc), (108, yc), shp_e, off=(0, 1.5), fs=9)
        box(ax, 108, yy, 21, 11, fin, finc, fs=9)
    arrow(ax, (118.5, 50), (118.5, 43), "", lw=1.8)
    arrow(ax, (118.5, 33), (118.5, 36), "", lw=1.8, style="-")
    box(ax, 82, 37, 47, 5.5, "logits = I_e @ T_e.T * exp(t)   [n,n]", C["acc"], fs=9, color="white", bold=True)
    box(ax, 1, 3, 128, 12,
        "모든 가중치(두 인코더 + W_i, W_t + t)를 처음부터 함께 학습한다.\n글의 특징은 문장 끝 [EOS] 위치의 최상위 층 활성(LayerNorm 후)을 쓴다. ViT-B/32 설정이면 d_i=768, d_t=512, d_e=512.", C["white"], fs=9)
    return fig


# ------------------------------------------------------------------ (d) matrix, softmax, temperature
@register("10_diag_d_sim_matrix")
def _():
    plt = _plt()
    fig, ax = plt.subplots(figsize=(7.4, 5.4))
    _hm(ax, S3, "N x N 코사인 행렬 S (N=3): 행 = 이미지, 열 = 글", cmap="Blues", vmin=0, vmax=1, fs=13)
    ax.set_xlabel("글 T_j (텍스트 인코더 출력)\n열 하나 = '이 글의 짝은 어느 사진?'", fontsize=10)
    ax.set_ylabel("이미지 I_i (이미지 인코더 출력)", fontsize=10)
    ax.annotate("", xy=(2.75, 1), xytext=(2.55, 1))
    ax.text(3.0, 0, "<- 행 하나 = '이 사진의 짝은\n   어느 글?' (N지선다)", fontsize=9, va="center", color=C["blue"])
    ax.text(3.0, 2, "빨간 테두리 = 정답 칸(대각)\n나머지 = negative", fontsize=9, va="center", color=C["acc"])
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(2.5, -0.5)
    return fig


@register("10_diag_d_rowcol_softmax")
def _():
    plt = _plt()
    t = 10
    Z = t * S3
    Pr, Pc = _sm(Z, 1), _sm(Z, 0)
    lr, lc = -np.log(np.diag(Pr)), -np.log(np.diag(Pc))
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.9))
    _hm(axs[0], Z, "(1) logit = t x cos,  t=10", fmt="{:.0f}", vmin=0, vmax=10, fs=13)
    _hm(axs[1], Pr, "(2) 행 방향 softmax (image->text)", fmt="{:.4f}", vmin=0, vmax=1, fs=11)
    _hm(axs[2], Pc, "(3) 열 방향 softmax (text->image)", fmt="{:.4f}", vmin=0, vmax=1, fs=11, cmap="Greens")
    for i in range(3):
        axs[1].text(2.55, i, f"-ln p = {lr[i]:.4f}", fontsize=10, va="center", color=C["acc"])
        axs[2].text(i, 3.05, f"{lc[i]:.4f}", fontsize=10, ha="center", color=C["acc"])
    axs[1].text(0.5, 3.5, f"CE(image->text) = 평균 = {lr.mean():.4f}", fontsize=10.5, ha="center")
    axs[2].text(1.0, 3.5, f"CE(text->image) = 평균 = {lc.mean():.4f}", fontsize=10.5, ha="center")
    axs[2].text(-0.45, 3.05, "열별 -ln p:", fontsize=9, color=C["acc"], ha="right", va="center")
    fig.text(0.5, -0.02, f"대칭 InfoNCE  L = 1/2 x ({lr.mean():.4f} + {lc.mean():.4f}) = {0.5 * (lr.mean() + lc.mean()):.4f}",
             ha="center", fontsize=13, fontweight="bold")
    fig.subplots_adjust(wspace=0.95)
    return fig


@register("10_diag_d_temperature")
def _():
    plt = _plt()
    fig = plt.figure(figsize=(14, 8.2))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.05, 1])
    for k, t in enumerate([1, 10, 100]):
        ax = fig.add_subplot(gs[0, k])
        P = _sm(t * S3, 1)
        _hm(ax, P, f"행 softmax 확률, t={t}", fmt="{:.3f}", vmin=0, vmax=1, fs=11)
    ax = fig.add_subplot(gs[1, :2])
    ts = np.geomspace(0.5, 100, 60)
    Ls = []
    for t in ts:
        Pr, Pc = _sm(t * S3, 1), _sm(t * S3, 0)
        Ls.append(0.5 * (-np.log(np.diag(Pr)).mean() - np.log(np.diag(Pc)).mean()))
    ax.semilogy(ts, Ls, color=C["blue"], lw=2)
    for t, lab in [(1, "t=1  L=0.817"), (10, "t=10  L=0.0483"), (14.2857, "t=14.29 (=1/0.07, CLIP 초기 배율)\nL=0.0155"), (100, "t=100 (CLIP 상한)\nL=3e-10")]:
        Pr, Pc = _sm(t * S3, 1), _sm(t * S3, 0)
        L = 0.5 * (-np.log(np.diag(Pr)).mean() - np.log(np.diag(Pc)).mean())
        ax.plot([t], [L], "o", color=C["acc"])
        off = {1: (8, -4), 10: (-120, 6), 14.2857: (10, -30), 100: (-150, 6)}[t]
        ax.annotate(lab, (t, L), textcoords="offset points", xytext=off, fontsize=9)
    ax.set_xscale("log")
    ax.set_ylim(1e-11, 5)
    ax.set_yticks([10.0 ** -k for k in (0, 2, 4, 6, 8, 10)])
    ax.set_yticklabels(["1", "1e-2", "1e-4", "1e-6", "1e-8", "1e-10"])
    ax.set_xlabel("t (logit 배율, 높을수록 softmax가 뾰족)", fontsize=10)
    ax.set_ylabel("대칭 InfoNCE 손실 (log 축)", fontsize=10)
    ax.set_title("같은 3x3 행렬, t만 바꿨을 때의 손실", fontsize=11, fontweight="bold")
    ax.grid(alpha=.3)
    ax = fig.add_subplot(gs[1, 2])
    sh = []
    for t in [1, 10, 100]:
        p = _sm(t * S3[1], 0)
        sh.append(p[2] / (p[0] + p[2]))
    ax.bar(["t=1", "t=10", "t=100"], sh, color=["#9ecae1", "#4292c6", "#08519c"])
    for i, v in enumerate(sh):
        ax.text(i, v + .02, f"{v:.2f}", ha="center", fontsize=10)
    ax.set_ylim(0, 1.15)
    ax.set_title("행 I2에서 어려운 negative(T3)가\n오답 gradient 중 차지하는 비율", fontsize=10.5, fontweight="bold")
    fig.tight_layout()
    return fig


@register("10_diag_d_gradient")
def _():
    plt = _plt()
    t = 10
    Pr, Pc = _sm(t * S3, 1), _sm(t * S3, 0)
    G = (t / 6.0) * ((Pr - np.eye(3)) + (Pc - np.eye(3)))  # d L_sym / d cos, N=3
    Sn = S3 - 0.5 * G
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.9))
    _hm(axs[0], G, "dL/d(cos): 음수 = 올려야 함, 양수 = 내려야 함", fmt="{:+.3f}", cmap="RdBu_r", vmin=-0.3, vmax=0.3, fs=11, thr=0.7)
    _hm(axs[1], S3, "gradient step 전의 cos", cmap="Blues", vmin=-0.1, vmax=1, fs=11)
    _hm(axs[2], Sn, "한 걸음(lr=0.5) 후: 정답 칸 up, 어려운 negative down", cmap="Blues", vmin=-0.1, vmax=1, fs=11)
    axs[2].text(1.0, 3.2, f"손실 {0.0483:.4f} -> 0.0078", ha="center", fontsize=10.5, color=C["acc"])
    fig.subplots_adjust(wspace=0.45)
    return fig


@register("10_diag_d_batch_negatives")
def _():
    plt = _plt()
    rng = np.random.default_rng(0)
    Ns = [4, 32, 256, 2048, 32768]
    mx = []
    for N in Ns:
        tr = 200 if N <= 2048 else 20
        mx.append(np.mean([rng.normal(0.10, 0.08, N - 1).max() for _ in range(tr)]))
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.8))
    ax = axs[0]
    ax.semilogx(Ns, mx, "o-", color=C["blue"], lw=2)
    ax.axhline(0.30, color=C["acc"], ls="--")
    ax.text(5, 0.31, "정답 쌍의 cos = 0.30 (고정)", color=C["acc"], fontsize=9.5)
    for N, m in zip(Ns, mx):
        ax.annotate(f"{m:.3f}", (N, m), textcoords="offset points", xytext=(0, -14), fontsize=9, ha="center")
    ax.set_xlabel("배치 크기 N", fontsize=10)
    ax.set_ylabel("가장 어려운 negative의 cos 기대값", fontsize=10)
    ax.set_ylim(0.13, 0.46)
    ax.set_title("negative를 N-1개 뽑을수록 '가장 닮은 오답'이 정답에 가까워진다\n(가정: negative cos ~ N(0.10, 0.08^2), 시뮬레이션)", fontsize=10, fontweight="bold")
    ax.grid(alpha=.3)
    ax = axs[1]
    Nn = np.array([4, 32, 256, 2048, 32768])
    L = np.log(1 + (Nn - 1) * np.exp(-50 * 0.2))
    ax.semilogx(Nn, L, "s-", color=C["green"], lw=2)
    for N, v in zip(Nn, L):
        ax.annotate(f"{v:.4f}" if v < .1 else f"{v:.3f}", (N, v), textcoords="offset points", xytext=(0, 8), fontsize=9, ha="center")
    ax.set_xlabel("배치 크기 N", fontsize=10)
    ax.set_ylabel("행 하나의 손실 ln(1+(N-1)e^(-t*gap))", fontsize=10)
    ax.set_title("정답 0.30, 모든 오답 0.10, t=50: 같은 모델이어도\nN이 클수록 문제가 어렵다", fontsize=10, fontweight="bold")
    ax.grid(alpha=.3)
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ (e) pseudo-code with shapes
@register("10_diag_d_pseudocode_shapes")
def _():
    fig, ax = new_ax(14, 8.2, (0, 140), (0, 82), "CLIP pseudo-code(논문 Fig. 3)를 한 줄씩: 텐서 모양 (n=32,768, d_i=1024, d_t=768, d_e=768)")
    rows = [
        ("I_f = image_encoder(I)", "I[n,h,w,c] -> I_f [n, d_i]", "[32768,1024]", C["img"]),
        ("T_f = text_encoder(T)", "T[n,l] -> T_f [n, d_t]", "[32768,768]", C["txt"]),
        ("I_e = l2_normalize(np.dot(I_f, W_i), axis=1)", "[n,d_i] x [d_i,d_e] -> [n,d_e], 각 행 길이 1", "[32768,768]", C["img"]),
        ("T_e = l2_normalize(np.dot(T_f, W_t), axis=1)", "[n,d_t] x [d_t,d_e] -> [n,d_e], 각 행 길이 1", "[32768,768]", C["txt"]),
        ("logits = np.dot(I_e, T_e.T) * np.exp(t)", "[n,d_e] x [d_e,n] -> [n,n], 칸 = cos x exp(t)", "[32768,32768]", C["acc"]),
        ("labels = np.arange(n)", "정답 열 번호 = 행 번호 (대각선)", "[32768]", C["white"]),
        ("loss_i = cross_entropy_loss(logits, labels, axis=0)", "한 방향 softmax CE (axis=0: 열 방향 정규화)", "scalar", C["white"]),
        ("loss_t = cross_entropy_loss(logits, labels, axis=1)", "다른 방향 softmax CE (axis=1: 행 방향 정규화)", "scalar", C["white"]),
        ("loss = (loss_i + loss_t)/2", "두 방향 평균 = 대칭 InfoNCE", "scalar", C["white"]),
    ]
    y = 73
    text(ax, 1, y + 4, "코드 한 줄", 10, bold=True)
    text(ax, 56, y + 4, "무슨 일이 일어나나", 10, bold=True)
    text(ax, 118, y + 4, "결과 모양", 10, bold=True)
    for code, desc, shp, col in rows:
        box(ax, 1, y - 3.2, 52, 6.4, "", col)
        ax.text(2, y, code, fontsize=8.8, family="monospace", va="center")
        text(ax, 56, y, desc, 9.2)
        box(ax, 117, y - 2.6, 21, 5.2, shp, C["white"], fs=9, bold=True)
        y -= 7.6
    text(ax, 1, 2.5, "주의: 논문 코드는 loss_i, loss_t의 axis 방향과 '이미지->글/글->이미지' 이름의 대응을 적어 두지 않았다. 어느 쪽이든 행/열 두 방향 softmax의 평균이다.", 8.8)
    return fig


# ------------------------------------------------------------------ (f) zero-shot
@register("10_diag_d_zeroshot_flow")
def _():
    fig, ax = new_ax(14, 7.4, (0, 140), (0, 74), "zero-shot 분류 = 클래스 이름으로 만든 분류기 (3-클래스 예)")
    box(ax, 2, 52, 22, 14, "클래스 이름\ncat / dog / car", C["txt"], fs=10)
    arrow(ax, (24, 59), (31, 59))
    box(ax, 31, 52, 28, 14, "프롬프트 템플릿\n'a photo of a {class}.'", C["white"], fs=9.5)
    arrow(ax, (59, 59), (66, 59))
    box(ax, 66, 52, 22, 14, "텍스트 인코더\n(3번 실행)", C["llm"], fs=10)
    arrow(ax, (88, 59), (95, 59))
    box(ax, 95, 46, 42, 26, "분류기 W  [3,3]  (행 = 클래스 벡터)\ncat  (0.98, 0.00, 0.20)\ndog  (0.00, 0.98, 0.20)\ncar  (0.10, 0.10, 0.99)", C["train"], fs=9.5)
    box(ax, 2, 24, 22, 14, "분류할 사진\n[3,H,W]", C["img"], fs=10)
    arrow(ax, (24, 31), (31, 31))
    box(ax, 31, 24, 28, 14, "이미지 인코더 + 투영\n+ L2 정규화", C["vis"], fs=9.5)
    arrow(ax, (59, 31), (66, 31))
    box(ax, 66, 24, 22, 14, "이미지 벡터 v\n(0.20, 0.90, 0.40)", C["img"], fs=9.5)
    arrow(ax, (88, 31), (95, 29.5), "")
    arrow(ax, (116, 46), (116, 38))
    box(ax, 95, 22, 42, 15, "cos = W @ v = [0.273, 0.956, 0.502]\nargmax -> dog\n(t=10이면 softmax [0.001, 0.988, 0.011])", C["white"], fs=9.5)
    box(ax, 2, 4, 135, 12,
        "텍스트 인코더는 클래스 수 K번만 돌리고 W를 캐시한다. 이미지마다 인코더 1번 + [K,d_e] x [d_e] 행렬곱 1번이 전부다.\n"
        "클래스 목록을 바꾸면 분류기가 즉시 바뀐다(재학습 없음). 예측 규칙: argmax_k cos(v, W_k).", C["white"], fs=9.5)
    return fig


@register("10_diag_d_prompt_ensemble")
def _():
    plt = _plt()
    fig, ax = plt.subplots(figsize=(8.4, 6.4))
    angs = {"'a photo of a big dog.'": 8.0, "'a photo of a small dog.'": 38.0, "'a photo of the dog.'": 20.0}
    cols = ["#1f77b4", "#ff7f0e", "#2ca02c"]
    th = np.linspace(0, np.pi / 2, 100)
    ax.plot(np.cos(th), np.sin(th), color="#bbb")
    vs = []
    ypos = {"'a photo of a big dog.'": 0.10, "'a photo of the dog.'": 0.26, "'a photo of a small dog.'": 0.70}
    for (n, a_), c in zip(angs.items(), cols):
        v = np.array([np.cos(np.radians(a_)), np.sin(np.radians(a_))])
        vs.append(v)
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8))
        ax.annotate(n, xy=v, xytext=(1.12, ypos[n]), fontsize=9, color=c, arrowprops=dict(arrowstyle="-", color=c, lw=.8))
    m = np.mean(vs, axis=0)
    ax.annotate("", xy=m, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="k", lw=2.4))
    ax.annotate(f"평균 (길이 {np.linalg.norm(m):.3f} < 1)", xy=m * 0.7, xytext=(0.04, 0.60), fontsize=9,
                arrowprops=dict(arrowstyle="-", color="k", lw=.8))
    u = m / np.linalg.norm(m)
    ax.annotate("", xy=u, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#d62728", lw=2, ls="--"))
    ax.annotate("재정규화 = 앙상블 분류기 벡터", xy=u, xytext=(1.12, 0.40), fontsize=9, color="#d62728",
                arrowprops=dict(arrowstyle="-", color="#d62728", lw=.8))
    img = np.array([np.cos(np.radians(25)), np.sin(np.radians(25))])
    ax.annotate("", xy=img, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#9467bd", lw=1.5))
    ax.annotate("이미지 벡터(25도)", xy=img, xytext=(1.12, 0.52), fontsize=9, color="#9467bd",
                arrowprops=dict(arrowstyle="-", color="#9467bd", lw=.8))
    ax.set_xlim(-0.05, 1.75)
    ax.set_ylim(-0.05, 1.05)
    ax.set_aspect("equal")
    ax.set_title("템플릿별 글 벡터는 문구마다 조금씩 흔들린다 -> 평균 후 재정규화", fontsize=10.5, fontweight="bold")
    ax.set_xticks([])
    ax.set_yticks([])
    ang_u = np.degrees(np.arctan2(u[1], u[0]))
    cs = [float(img @ v) for v in vs]
    ax.text(0.04, 0.97, "cos(이미지, 템플릿별) = " + ", ".join(f"{c:.3f}" for c in cs) + f"\ncos(이미지, 앙상블) = {float(img @ u):.3f}  (앙상블 각도 {ang_u:.1f}도)", fontsize=9, va="top")
    return fig


# ------------------------------------------------------------------ (g) softmax at scale
@register("10_diag_d_allgather_memory")
def _():
    plt = _plt()
    fig, axs = plt.subplots(1, 2, figsize=(14, 5.4), gridspec_kw={"width_ratios": [1.05, 1]})
    ax = axs[0]
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    ax.set_title("softmax 손실: 모든 장치의 벡터가 모두에게 필요하다", fontsize=11, fontweight="bold", loc="left")
    for d in range(4):
        x = 4 + d * 24
        box(ax, x, 40, 20, 12, f"장치 {d + 1}\n이미지 b개\n글 b개", C["img"], fs=9)
        arrow(ax, (x + 10, 40), (x + 10, 33), "")
    box(ax, 4, 22, 92, 10, "all-gather: 모든 장치가 이미지 N개 + 글 N개 벡터를 전부 받는다 (통신)", C["train"], fs=9.5)
    arrow(ax, (50, 22), (50, 16))
    box(ax, 4, 4, 92, 12, "N x N 로짓 + 행 softmax(분모) + 열 softmax(분모)\n각 칸이 같은 행/열의 모든 칸과 분모로 묶인다", C["acc"], fs=9.5, color="white", bold=True)
    ax = axs[1]
    Ns = np.array([1024, 4096, 16384, 32768, 98304, 262144, 1048576], float)
    gib = Ns ** 2 * 4 / 2 ** 30
    ax.loglog(Ns, gib, "o-", color=C["acc"], lw=2)
    for n, g in zip(Ns, gib):
        lab = f"{g:.4g} GiB" if g < 1000 else f"{g:.0f} GiB"
        ax.annotate(f"N={int(n):,}\n{lab}", (n, g), textcoords="offset points", xytext=(-6, 8), fontsize=8, ha="right")
    ax.set_xlabel("배치 크기 N", fontsize=10)
    ax.set_ylabel("N x N 로짓 한 장 (fp32), GiB", fontsize=10)
    ax.set_title("로짓 행렬 메모리는 N^2", fontsize=11, fontweight="bold")
    ax.grid(alpha=.3)
    ax.set_xlim(300, 3e6)
    ax.set_ylim(1e-4, 3e4)
    _logy(ax, [-4, -2, 0, 2, 4])
    ax.grid(alpha=.3, which="major")
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ (h) sigmoid
@register("10_diag_d_sigmoid_matrix")
def _():
    plt = _plt()
    t, b = 10, -5
    Z = t * S3 + b
    Y = 2 * np.eye(3) - 1
    P = 1 / (1 + np.exp(-Z))
    Lm = np.log1p(np.exp(-Y * Z))
    fig, axs = plt.subplots(1, 4, figsize=(18, 4.9))
    _hm(axs[0], Y, "(1) 라벨 z_ij (대각 +1, 나머지 -1)", fmt="{:+.0f}", cmap="RdBu_r", vmin=-1.5, vmax=1.5, fs=13, thr=0.7)
    _hm(axs[1], Z, "(2) logit = t x cos + b\n(t=10, b=-5)", fmt="{:.0f}", cmap="RdBu_r", vmin=-8, vmax=8, fs=13, thr=0.7)
    _hm(axs[2], P, "(3) P(짝이다) = sigmoid(logit)\n행 합이 1이 아님", fmt="{:.3f}", vmin=0, vmax=1, fs=11)
    _hm(axs[3], Lm, "(4) 쌍별 손실 ln(1+exp(-z*logit))", fmt="{:.4f}", cmap="Oranges", vmin=0, vmax=0.4, fs=11)
    axs[3].text(1.0, 3.25, f"합 {Lm.sum():.4f} -> /3 = {Lm.sum() / 3:.4f}", ha="center", fontsize=11, color=C["acc"], fontweight="bold")
    for i in range(3):
        axs[2].text(2.6, i, f"합 {P[i].sum():.2f}", va="center", fontsize=9, color=C["gray"])
    fig.subplots_adjust(wspace=0.5)
    return fig


@register("10_diag_d_softmax_vs_sigmoid")
def _():
    plt = _plt()
    t, b = 10, -5
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax, row, ttl in [(axs[0], np.array([0.8, 0.3, 0.1]), "정상 배치: 정답 하나 (행 I1: cos 0.8, 0.3, 0.1)"),
                         (axs[1], np.array([0.8, 0.75, 0.1]), "T2가 사실상 같은 설명이면 (cos 0.8, 0.75, 0.1)")]:
        sm = _sm(t * row, 0)
        sg = 1 / (1 + np.exp(-(t * row + b)))
        x = np.arange(3)
        ax.bar(x - 0.2, sm, 0.38, label=f"softmax (합={sm.sum():.2f})", color="#4292c6")
        ax.bar(x + 0.2, sg, 0.38, label=f"sigmoid (합={sg.sum():.2f})", color="#fd8d3c")
        for i in range(3):
            ax.text(i - 0.2, sm[i] + .02, f"{sm[i]:.3f}", ha="center", fontsize=9)
            ax.text(i + 0.2, sg[i] + .02, f"{sg[i]:.3f}", ha="center", fontsize=9)
        ax.set_xticks(x)
        ax.set_xticklabels(["T1", "T2", "T3"])
        ax.set_ylim(0, 1.2)
        ax.set_title(ttl, fontsize=10.5, fontweight="bold")
        ax.legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    return fig


@register("10_diag_d_bias_init")
def _():
    plt = _plt()
    N = 32768
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1, 1.1]})
    ax = axs[0]
    z = np.linspace(-14, 6, 200)
    ax.semilogy(z, 1 / (1 + np.exp(-z)), color=C["blue"], lw=2)
    ax.axhline(1 / N, color=C["acc"], ls="--")
    ax.text(-14.5, 0.55 / N, "실제 짝 비율 1/N = 3.05e-5 (N=32768)", color=C["acc"], fontsize=9, va="top")
    for lg, c in [(0, "k"), (-10, C["green"])]:
        v = 1 / (1 + np.exp(-lg))
        ax.plot([lg], [v], "o", color=c)
        ax.annotate(f"logit={lg}\nP={v:.3g}", (lg, v), textcoords="offset points", xytext=(8, -4) if lg == 0 else (10, 14), fontsize=9)
    ax.set_xlabel("logit = t x cos + b (초기에 cos~0이면 logit=b)", fontsize=10)
    ax.set_ylabel("sigmoid(logit)", fontsize=10)
    ax.set_title("초기 확률이 prior(1/N)과 같은 자릿수여야 한다", fontsize=10.5, fontweight="bold")
    ax.set_ylim(1e-6, 2)
    _logy(ax, [-6, -5, -4, -3, -2, -1, 0])
    ax.grid(alpha=.3)
    ax = axs[1]
    vals = []
    for b in (0, -10):
        s = 1 / (1 + np.exp(-b))
        vals.append(((N * N - N) * s, N * (1 - s)))
    x = np.arange(2)
    ax.bar(x - 0.2, [v[0] for v in vals], 0.38, color="#d62728", label="negative 쪽 gradient 질량")
    ax.bar(x + 0.2, [v[1] for v in vals], 0.38, color="#1f77b4", label="positive 쪽 gradient 질량")
    ax.set_yscale("log")
    for i, v in enumerate(vals):
        ax.text(i - 0.2, v[0] * 1.3, f"{v[0]:.3g}", ha="center", fontsize=9)
        ax.text(i + 0.2, v[1] * 1.3, f"{v[1]:.3g}", ha="center", fontsize=9)
        ax.text(i, 3e9, "negative:positive = " + (f"{v[0] / v[1]:,.0f}" if v[0] / v[1] > 100 else f"{v[0] / v[1]:.2f}") + " : 1", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(["b = 0", "b = -10"])
    ax.set_ylim(1, 5e10)
    _logy(ax, [0, 2, 4, 6, 8])
    ax.set_title("초기(cos=0 가정) gradient 질량: sum |sigmoid(logit) - label|", fontsize=10.5, fontweight="bold")
    ax.legend(fontsize=9, loc="upper right", bbox_to_anchor=(1, 0.80))
    fig.tight_layout()
    return fig


@register("10_diag_d_chunked_ring")
def _():
    plt = _plt()
    from matplotlib.patches import Rectangle
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.6))
    D, b = 3, 4
    cols = ["#9ecae1", "#fdd0a2", "#c7e9c0"]
    ttls = ["시작: 장치마다 이미지 b=4, 글 b=4", "step 1: 로컬 글과 계산\n(positive 포함)", "step 2: 글 chunk를 옆 장치로\n돌려(permute) 계산", "step 3: 한 번 더. 이제 모든 쌍이\n한 번씩 만났다 -> 합산"]
    for k, ax in enumerate(axs):
        ax.set_xlim(0, 12)
        ax.set_ylim(12, 0)
        ax.set_aspect("equal")
        ax.set_xticks(np.arange(0, 13, 4))
        ax.set_yticks(np.arange(0, 13, 4))
        ax.grid(color="#ccc", lw=.8)
        ax.set_title(ttls[k], fontsize=9.5, fontweight="bold")
        ax.set_xlabel("글 T1..T12 (열)", fontsize=9)
        if k == 0:
            ax.set_ylabel("이미지 I1..I12 (행)", fontsize=9)
        for d in range(D):
            if k == 0:
                ax.add_patch(Rectangle((d * 4, d * 4), 4, 4, fc=cols[d], ec="k", lw=1.2, alpha=.6))
            else:
                for s in range(k):
                    j = (d + s) % D
                    ax.add_patch(Rectangle((j * 4, d * 4), 4, 4, fc=cols[d], ec="k", lw=1.2, alpha=.85 if s == k - 1 else .35))
                    if s == k - 1:
                        ax.text(j * 4 + 2, d * 4 + 2, f"장치{d + 1}\n4x4", ha="center", va="center", fontsize=8.5)
        if k == 0:
            for d in range(D):
                ax.text(d * 4 + 2, d * 4 + 2, f"장치{d + 1}", ha="center", va="center", fontsize=8.5)
    fig.suptitle("SigLIP chunked 손실 (장치 3개, 전체 배치 12): all-gather 없이, 한 순간에는 4x4 블록만 메모리에 있다", fontsize=11.5, fontweight="bold")
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ (i) what is kept/lost
@register("10_diag_d_global_vector")
def _():
    fig, ax = new_ax(13, 6.6, (0, 130), (0, 66), "이미지 하나 -> 벡터 하나: 무엇이 남고 무엇이 사라지나")
    box(ax, 2, 22, 40, 32, "", C["white"])
    box(ax, 4, 24, 36, 10, "잔디밭", "#c8f0c8", fs=9)
    for k in range(3):
        box(ax, 7 + 11 * k, 36, 8, 8, "개", "#ffe0b2", fs=9)
    box(ax, 28, 46, 11, 5, "STOP", "#ffcccc", fs=8)
    text(ax, 3, 18, "장면: 개 3마리가 잔디 위에, 오른쪽 위에 작은 표지판", 9)
    arrow(ax, (42, 38), (52, 38))
    box(ax, 52, 30, 24, 16, "ViT\n-> 벡터 1개\n[1,768]", C["vis"], fs=10)
    arrow(ax, (76, 38), (84, 38))
    box(ax, 84, 44, 44, 12, "남는 것: '개', '잔디', 야외, 사진 스타일\n(짧은 캡션이 말해 주는 것)", "#d9f0d3", fs=9)
    box(ax, 84, 24, 44, 17, "사라지기 쉬운 것: 개의 수(3마리),\n각 개의 위치(왼/오), 표지판의 글자 'STOP',\n작은 물체 (캡션이 거의 말하지 않는 것)", "#fde0dd", fs=9)
    box(ax, 2, 3, 126, 11,
        "이유 1) 손실은 '이 이미지 전체가 이 캡션과 맞는가'만 묻는다. 2) 웹 캡션은 대개 짧고 개수/위치/글자를 적지 않는다.\n3) 768개의 숫자 하나로 요약하므로 정보 병목이 있다.  -> 패치별 feature를 LLM에 주는 이유(기초 6, 3절)", C["white"], fs=9)
    return fig


@register("10_diag_d_bow_toy")
def _():
    fig, ax = new_ax(12.5, 5.2, (0, 125), (0, 52), "bag of words 직관: 단어 순서가 사라지면 두 문장이 같다")
    box(ax, 2, 36, 30, 9, "'dog bites man'", C["txt"], fs=10.5)
    box(ax, 2, 20, 30, 9, "'man bites dog'", C["txt"], fs=10.5)
    arrow(ax, (32, 40.5), (45, 40.5), "단어 개수만 센다")
    arrow(ax, (32, 24.5), (45, 24.5), "단어 개수만 센다")
    box(ax, 45, 36, 32, 9, "(dog=1, bites=1, man=1)", C["white"], fs=10)
    box(ax, 45, 20, 32, 9, "(dog=1, bites=1, man=1)", C["white"], fs=10)
    arrow(ax, (77, 40.5), (88, 33))
    arrow(ax, (77, 24.5), (88, 32))
    box(ax, 88, 26, 35, 14, "코사인 = 1.0000\n(같은 벡터)\n그림 속 장면은 정반대인데도", C["train"], fs=9.5)
    box(ax, 2, 3, 121, 12,
        "실제 CLIP 텍스트 인코더는 Transformer라 순서 정보를 '쓸 수는' 있다. 문제는 학습 손실이 순서를 구분하도록 압박하지 않는다는 점이다\n"
        "(배치 안 negative가 보통 '다른 장면'이라 단어 주머니만으로도 정답을 맞힌다). ARO 벤치마크(논문 2210.01936)가 이 경향을 측정했다.", C["white"], fs=9)
    return fig


# ------------------------------------------------------------------ (j) where contrastive models are used
@register("10_diag_d_where_used")
def _():
    fig, ax = new_ax(14, 7.6, (0, 140), (0, 76), "대조 학습 모델이 쓰이는 세 가지 방식")
    # lane A
    text(ax, 2, 72, "(A) 그대로 사용: zero-shot 분류, 검색", 10.5, bold=True)
    box(ax, 2, 58, 22, 9, "이미지/글", C["img"], fs=9.5)
    arrow(ax, (24, 62.5), (32, 62.5))
    box(ax, 32, 56, 30, 13, "CLIP/SigLIP\n두 타워 모두 사용", C["vis"], fs=9.5)
    arrow(ax, (62, 62.5), (70, 62.5))
    box(ax, 70, 58, 40, 9, "cos 비교 -> 분류, text<->image 검색", C["white"], fs=9.5)
    # lane B
    text(ax, 2, 50, "(B) 비전 타워만 떼어 VLM의 눈으로 (이 장의 주제)", 10.5, bold=True)
    box(ax, 2, 36, 22, 9, "이미지", C["img"], fs=9.5)
    arrow(ax, (24, 40.5), (30, 40.5))
    box(ax, 30, 34, 26, 13, "SigLIP/CLIP ViT\n(텍스트 타워 버림)", C["vis"], fs=9.5)
    arrow(ax, (56, 40.5), (62, 40.5), "패치 feature", off=(0, 4.5), fs=8)
    box(ax, 62, 34, 22, 13, "connector\n(기초 6)", C["train"], fs=9.5)
    arrow(ax, (84, 40.5), (90, 40.5), "시각 토큰", off=(0, 4.5), fs=8)
    box(ax, 90, 34, 22, 13, "LLM", C["llm"], fs=10)
    # lane C
    text(ax, 2, 28, "(C) 글 타워만 떼어 생성 모델의 조건 인코더로", 10.5, bold=True)
    box(ax, 2, 14, 22, 9, "프롬프트", C["txt"], fs=9.5)
    arrow(ax, (24, 18.5), (30, 18.5))
    box(ax, 30, 12, 26, 13, "CLIP 텍스트 타워\n(이미지 타워 버림)", C["llm"], fs=9.5)
    arrow(ax, (56, 18.5), (62, 18.5), "토큰별 feature", off=(0, 4.5), fs=8)
    box(ax, 62, 12, 32, 13, "확산 모델의 cross-attention\n(조건)", C["white"], fs=9.5)
    box(ax, 2, 1.5, 135, 7.5, "같은 사전학습 결과물에서 '어느 타워를 가져가나'가 다르다. (B)는 '읽는 쪽', (C)는 '쓰는 쪽'에서 쓴다.", C["white"], fs=9.5)
    return fig
