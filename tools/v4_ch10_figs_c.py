#!/usr/bin/env python
"""Chapter 10 figures, chunk C: pixels, patches, Vision Transformer.
Run via: PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_c_   (also 10_paper_vit_)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *   # register, paper_crop, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C
import numpy as np

# ------------------------------------------------------------------ paper figures
@register("10_paper_vit_fig1")
def _():
    paper_crop("2010.11929", 3, (0.14, 0.07, 0.82, 0.332), "10_paper_vit_fig1")

@register("10_paper_vit_fig6")
def _():
    paper_crop("2010.11929", 8, (0.645, 0.435, 0.82, 0.655), "10_paper_vit_fig6")

@register("10_paper_vit_fig7")
def _():
    paper_crop("2010.11929", 9, (0.14, 0.10, 0.84, 0.272), "10_paper_vit_fig7")


# ------------------------------------------------------------------ toy data (same numbers as in the text)
MEAN = np.array([0.48145466, 0.4578275, 0.40821073])
STD = np.array([0.26862954, 0.26130258, 0.27577711])
R4 = np.array([[255, 200, 30, 0], [240, 180, 40, 10], [90, 60, 20, 5], [50, 30, 10, 0]])
G4 = np.array([[40, 60, 80, 90], [50, 70, 90, 100], [120, 110, 100, 95], [130, 120, 110, 100]])
B4 = np.array([[30, 40, 200, 255], [35, 45, 210, 250], [60, 70, 220, 245], [65, 75, 230, 240]])
IMG4 = np.stack([R4, G4, B4], -1)


def toy6():
    rng = np.random.RandomState(7)
    return rng.randint(0, 10, size=(6, 6, 3))


def _mat(ax, M, cmap, fmt="{:.0f}", fs=9, title=None, vmin=None, vmax=None, dark_thr=None):
    ax.imshow(M, cmap=cmap, vmin=vmin, vmax=vmax)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            col = "black"
            if dark_thr is not None and v > dark_thr:
                col = "white"
            ax.text(j, i, fmt.format(v), ha="center", va="center", fontsize=fs, color=col)
    ax.set_xticks([]); ax.set_yticks([])
    if title:
        ax.set_title(title, fontsize=10)


@register("10_diag_c_pixels_norm")
def _():
    plt = setup_mpl()
    fig = plt.figure(figsize=(12, 6.4))
    gs = fig.add_gridspec(2, 4, width_ratios=[1.15, 1, 1, 1], hspace=0.28, wspace=0.12)
    ax = fig.add_subplot(gs[:, 0])
    ax.imshow(IMG4.astype(np.uint8), interpolation="nearest")
    ax.set_title("4x4 컬러 이미지\n(H=4, W=4, 3채널)", fontsize=10)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0, 0, "(0,0)", ha="center", va="center", fontsize=8, color="white")
    ax.text(3, 0, "(0,3)", ha="center", va="center", fontsize=8, color="white")
    for k, (nm, M, cm) in enumerate([("R 채널 (0-255)", R4, "Reds"), ("G 채널", G4, "Greens"), ("B 채널", B4, "Blues")]):
        a = fig.add_subplot(gs[0, k + 1])
        _mat(a, M, cm, title=nm, vmin=0, vmax=300, dark_thr=190)
    N = (IMG4 / 255.0 - MEAN) / STD
    for k, (nm, cm) in enumerate([("R 정규화", "RdBu_r"), ("G 정규화", "RdBu_r"), ("B 정규화", "RdBu_r")]):
        a = fig.add_subplot(gs[1, k + 1])
        _mat(a, N[..., k], cm, fmt="{:.2f}", title=f"{nm}: (x/255-평균)/표준편차", vmin=-2.5, vmax=2.5, fs=8.5)
    fig.text(0.62, 0.02, "위: 원래 정수(0-255)    아래: 같은 칸의 CLIP 정규화 값 (평균 0.481/0.458/0.408, 표준편차 0.269/0.261/0.276)",
             ha="center", fontsize=9, color="#444")
    return fig


@register("10_diag_c_tensor_layout")
def _():
    fig, ax = new_ax(12, 4.6, (0, 120), (0, 46), "이미지 한 장은 숫자 3겹: 같은 숫자, 두 가지 배치")

    def sheet(x, y, w, h, fc, lab):
        from matplotlib.patches import Rectangle
        ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="#333", lw=1.2))
        ax.text(x + w / 2, y + h / 2, lab, ha="center", va="center", fontsize=9)
    # CHW stack
    for k, (col, nm) in enumerate([("#ffb3b3", "R"), ("#b3ffb3", "G"), ("#b3b3ff", "B")]):
        sheet(8 + k * 4, 12 + k * 4, 22, 16, col, f"{nm}\nH x W")
    text(ax, 8, 38, "(3, H, W)  = C x H x W", fs=11, bold=True)
    text(ax, 8, 6, "PyTorch 모델이 받는 배치. 채널이 맨 앞", fs=9.5)
    # HWC grid
    from matplotlib.patches import Rectangle
    for i in range(4):
        for j in range(5):
            ax.add_patch(Rectangle((52 + j * 6, 14 + i * 5), 6, 5, fc="#f4f4f4", ec="#555", lw=0.8))
    for k, col in enumerate(["#d62728", "#2ca02c", "#1f77b4"]):
        ax.add_patch(Rectangle((52 + 2 * 6 + k * 2, 14 + 1 * 5), 2, 5, fc=col, ec="#333", lw=0.8, alpha=0.8))
    text(ax, 52, 38, "(H, W, 3)  = H x W x C", fs=11, bold=True)
    text(ax, 52, 9.5, "칸마다 (R,G,B) 3개가 붙어 있다.\nPIL/numpy 이미지가 이 순서", fs=9.5)
    arrow(ax, (44, 22), (50, 22), "permute", fs=9)
    # batch + example
    box(ax, 88, 17, 30, 15, "배치: (B, 3, H, W)\n예) (1, 3, 336, 336)\n= 3 x 336 x 336 = 338,688개 숫자", fc=C["img"], fs=9.5)
    text(ax, 88, 12, "336 x 336 이미지: 픽셀 112,896개 (일)\n각 픽셀에 숫자 3개 -> 숫자 338,688개 (일)", fs=9.2)
    return fig


@register("10_diag_c_tokens_quadratic")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.1, 1]})
    Ns = [196, 256, 576, 729, 1024, 1536, 112896]
    labs = ["224/16\n196", "224/14\n256", "336/14\n576", "384/14\n729", "448/14\n1,024", "672x448/14\n1,536", "336, 픽셀당 1토큰\n112,896"]
    ax = axs[0]
    ns = np.logspace(2, 5.2, 50)
    ax.loglog(ns, ns ** 2, color="#999", lw=1.2, label="N^2 (attention 칸 수)")
    ax.loglog(ns, ns, color="#bbb", lw=1.2, ls="--", label="N")
    for n, l in zip(Ns, labs):
        ax.plot([n], [n * n], "o", color=C["acc"] if n == 112896 else C["blue"], ms=7)
    ax.annotate("336x336을 픽셀당 1토큰\nN=112,896 -> N^2 = 1.27e10", (112896, 112896 ** 2), xytext=(1500, 3e9), fontsize=9,
                arrowprops=dict(arrowstyle="->"))
    ax.annotate("336/14: N=576\nN^2 = 331,776", (576, 576 ** 2), xytext=(130, 3e6), fontsize=9, arrowprops=dict(arrowstyle="->"))
    ax.set_xlabel("토큰 수 N (로그 눈금)", fontsize=10); ax.set_ylabel("N x N (로그 눈금)", fontsize=10)
    ax.set_title("토큰이 늘면 attention 칸은 제곱으로 는다", fontsize=11, loc="left")
    ax.legend(fontsize=9, loc="upper left"); ax.grid(alpha=0.3, which="both")
    ax = axs[1]
    ns2 = [196, 256, 576, 729, 1024, 1536]
    ax.bar(range(6), [n * n / 1e6 for n in ns2], color=C["blue"])
    for i, n in enumerate(ns2):
        ax.text(i, n * n / 1e6 + 0.05, f"{n*n/1e6:.2f}M", ha="center", fontsize=9)
    ax.set_xticks(range(6)); ax.set_xticklabels([l for l in labs[:6]], fontsize=8.5)
    ax.set_ylabel("N^2 (백만 칸), 한 head / 한 층", fontsize=10)
    ax.set_title("현실적인 해상도만 선형 눈금으로: 1,536 토큰은 196 토큰의 약 61배", fontsize=10.5, loc="left")
    ax.grid(alpha=0.3, axis="y")
    fig.tight_layout()
    return fig


@register("10_diag_c_cost_share")
def _():
    plt = setup_mpl()
    D = 1024
    fig, ax = plt.subplots(figsize=(8.5, 4.3))
    Ns = np.logspace(2, 5.2, 80)
    lin = 12 * Ns * D * D
    att = 2 * Ns ** 2 * D
    ax.semilogx(Ns, att / (lin + att) * 100, color=C["acc"], lw=2)
    ax.axvline(6 * D, color="#666", ls="--")
    ax.text(6 * D * 1.1, 20, "N = 6D = 6,144\n(두 항이 같아지는 곳)", fontsize=9)
    for n, l in [(577, "577"), (1537, "1,537"), (112897, "112,897")]:
        v = 2 * n * n * D / (12 * n * D * D + 2 * n * n * D) * 100
        ax.plot([n], [v], "o", color=C["blue"]); ax.text(n, v + 4, f"N={l}\n{v:.1f}%", fontsize=8.5, ha="center")
    ax.set_xlabel("토큰 수 N (ViT-L, D=1024)", fontsize=10)
    ax.set_ylabel("한 블록의 곱셈 중 attention 점수 항의 비율 (%)", fontsize=9.5)
    ax.set_title("(일) 한 Transformer 블록: 선형 12ND^2 대 attention 2N^2 D", fontsize=10.5, loc="left")
    ax.grid(alpha=0.3, which="both"); ax.set_ylim(0, 105)
    return fig


@register("10_diag_c_patchify_6x6")
def _():
    plt = setup_mpl()
    im = toy6()
    fig = plt.figure(figsize=(12, 4.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.3, 0.1, 1.5], wspace=0.05)
    ax = fig.add_subplot(gs[0, 0])
    ax.imshow((im / 9.0 * 255).astype(np.uint8), interpolation="nearest")
    for k in range(1, 6):
        ax.axhline(k - .5, color="white", lw=0.6); ax.axvline(k - .5, color="white", lw=0.6)
    ax.axhline(2.5, color="black", lw=3); ax.axvline(2.5, color="black", lw=3)
    for r in range(2):
        for c in range(2):
            ax.text(c * 3 + 1, r * 3 + 1, f"패치 {r*2+c}", ha="center", va="center", fontsize=12, color="white", fontweight="bold",
                    bbox=dict(fc="black", alpha=0.45, pad=2, ec="none"))
    ax.set_title("6x6 이미지 (RGB 합성, 값 0-9) -> 3x3 패치 4개", fontsize=10.5)
    ax.set_xticks(range(6)); ax.set_yticks(range(6)); ax.tick_params(labelsize=8)
    ax2 = fig.add_subplot(gs[0, 2])
    ax2.axis("off"); ax2.set_xlim(0, 60); ax2.set_ylim(0, 40)
    ax2.set_title("읽는 순서(raster): 왼->오, 위->아래", fontsize=10.5, loc="left")
    for k in range(4):
        x = 2 + k * 14.5
        box(ax2, x, 20, 12, 12, f"패치 {k}\n3x3x3\n= 27개", fc=C["img"], fs=9.5)
        if k < 3:
            arrow(ax2, (x + 12.2, 26), (x + 14.3, 26))
        box(ax2, x, 4, 12, 8, f"토큰 {k}\nD차원", fc=C["vis"], fs=9.5)
        arrow(ax2, (x + 6, 19.8), (x + 6, 12.3))
    ax2.text(30, 34.5, "(화살표 아래: 같은 E를 4개 패치 모두에 곱한다)", ha="center", fontsize=9.5, color=C["acc"])
    ax2.text(30, 1, "N = (6/3) x (6/3) = 4 토큰", ha="center", fontsize=10.5, fontweight="bold")
    return fig


@register("10_diag_c_patch_flatten_proj")
def _():
    plt = setup_mpl()
    im = toy6()
    p0 = im[0:3, 0:3, :]
    fig = plt.figure(figsize=(13, 5.2))
    gs = fig.add_gridspec(2, 5, width_ratios=[1, 1, 1, 0.12, 2.2], hspace=0.35, wspace=0.18)
    for k, (nm, cm) in enumerate([("R", "Reds"), ("G", "Greens"), ("B", "Blues")]):
        a = fig.add_subplot(gs[0, k])
        _mat(a, p0[..., k], cm, title=f"패치 0의 {nm} (3x3)", vmin=0, vmax=14, dark_thr=6.5)
    ax = fig.add_subplot(gs[1, :3])
    ax.axis("off"); ax.set_xlim(0, 27); ax.set_ylim(0, 3)
    flat = p0.reshape(-1)
    for i, v in enumerate(flat):
        ch = i % 3
        ax.add_patch(__import__("matplotlib").patches.Rectangle((i, 1), 1, 1, fc=["#ffcccc", "#ccffcc", "#ccccff"][ch], ec="#333", lw=0.7))
        ax.text(i + .5, 1.5, str(v), ha="center", va="center", fontsize=8.5)
    ax.text(0, 2.45, "펼친 27개 벡터: (행, 열, 채널) 순 = R G B, R G B, ... (P x P x 3)", fontsize=9.5)
    ax.text(0, 0.35, "처음 3개 = 패치의 (0,0)칸의 R,G,B = 4, 9, 6 (일)", fontsize=9, color="#444")
    ax = fig.add_subplot(gs[:, 4])
    ax.axis("off"); ax.set_xlim(0, 40); ax.set_ylim(0, 40)
    box(ax, 1, 22, 13, 10, "x (27)", fc=C["img"], fs=10)
    arrow(ax, (14.3, 27), (18, 27))
    box(ax, 18, 19, 12, 16, "E\n(27 x 4)\n학습되는\n가중치", fc=C["train"], fs=10)
    arrow(ax, (30.3, 27), (33.5, 27))
    box(ax, 33.5, 22, 6, 10, "z\n(4)", fc=C["vis"], fs=10)
    ax.text(1, 12.5, "z = x E   (z_d = 열 d와 x의 내적)", fontsize=10)
    ax.text(1, 8, "이 토이 E: 열0=R 합, 열1=G 합,\n열2=B 합, 열3=R의 윗줄 합 - 아랫줄 합", fontsize=9.5)
    ax.text(1, 2.5, "패치 0 -> z = [36, 55, 41, 11] (일)", fontsize=10.5, fontweight="bold")
    return fig


@register("10_diag_c_conv_equiv")
def _():
    fig, ax = new_ax(12.5, 4.6, (0, 125), (0, 46), "패치 분할 + 선형 투영 = Conv2d(kernel = stride = P)")
    box(ax, 2, 14, 17, 18, "이미지\n(3, 336, 336)", fc=C["img"], fs=10)
    arrow(ax, (19.3, 23), (25, 23))
    box(ax, 25, 10, 25, 26, "Conv2d\nin=3, out=D=1024\nkernel=14, stride=14\n(bias 없음)\n가중치 (1024,3,14,14)", fc=C["train"], fs=9.5)
    arrow(ax, (50.3, 23), (56, 23), "")
    box(ax, 56, 14, 19, 18, "(1024, 24, 24)\n24 = 336/14", fc=C["vis"], fs=10)
    arrow(ax, (75.3, 23), (81, 23), "flatten(2)\n+ transpose", fs=9, off=(0, 1.5))
    box(ax, 81, 14, 20, 18, "(576, 1024)\n패치 토큰 576개", fc=C["vis"], fs=10, bold=True)
    text(ax, 2, 5.5, "같은 계산의 다른 표현:  unfold로 14x14x3=588개씩 잘라 (576, 588) 행렬을 만들고,", fs=9.5)
    text(ax, 2, 2, "Linear(588 -> 1024)를 곱한다. 두 결과의 최대 차이: 2.7e-6 (float32 반올림 수준, 일)", fs=9.5)
    box(ax, 104, 14, 19, 18, "E 크기\n588 x 1024\n= 602,112개", fc=C["white"], fs=9.5)
    return fig


@register("10_diag_c_posemb_table")
def _():
    fig, ax = new_ax(12.5, 5, (0, 125), (0, 50), "위치 임베딩: (N+1) x D 표를 더한다 (ViT 논문 식 1)")
    labs = ["[CLS]"] + [f"p{i}" for i in range(1, 5)] + ["...", "p576"]
    cols = ["#ffe08a"] + [C["vis"]] * 4 + ["#ffffff"] + [C["vis"]]
    # patch embeddings
    for k, (l, c) in enumerate(zip(labs, cols)):
        box(ax, 3, 40 - k * 5.2, 12, 4.2, l, fc=c, fs=9)
    text(ax, 3, 47.2, "패치 임베딩 x_p E", fs=10, bold=True)
    text(ax, 17.5, 26, "+", fs=22, bold=True)
    for k, (l, c) in enumerate(zip(labs, cols)):
        box(ax, 22, 40 - k * 5.2, 12, 4.2, (f"E_pos[{k}]" if k < 5 else "E_pos[576]") if l != "..." else "...", fc="#fbe0e0" if l != "..." else "#fff", fs=9)
    text(ax, 21, 47.2, "E_pos (N+1, D)", fs=10, bold=True)
    text(ax, 36.5, 26, "=", fs=22, bold=True)
    for k, (l, c) in enumerate(zip(labs, cols)):
        box(ax, 41, 40 - k * 5.2, 14, 4.2, (f"z0[{k}]" if k < 5 else "z0[576]") if l != "..." else "...", fc=c, fs=9)
    text(ax, 41, 47.2, "입력 z0", fs=10, bold=True)
    box(ax, 66, 26, 55, 17, "N=576일 때 E_pos는 577 x 1024 = 590,848개 숫자 (일)\n"
        "행 k는 \"k번째 칸\"이라는 꼬리표 벡터. 위치 꼬리표만 더하므로\n입력 길이는 그대로 577. 어떤 이미지가 들어와도 같은 표를 쓴다.", fc="#fafafa", fs=9.5, ha="left")
    box(ax, 66, 4, 55, 17, "표가 N+1 행으로 고정이면 입력 해상도가 달라질 때\n"
        "(예: 224 -> 336) 행 수가 맞지 않는다.\n-> 2D 격자로 보고 보간하거나 (아래 그림), 2D-RoPE로 교체 (3.7절)", fc="#fff3e0", fs=9.5, ha="left")
    return fig


@register("10_diag_c_posemb_interp")
def _():
    import torch, torch.nn.functional as F
    plt = setup_mpl()
    fig = plt.figure(figsize=(12.5, 4.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1.5, 1.3], wspace=0.25)
    g = torch.tensor([[0., 1.], [2., 3.]])[None, None]
    up = F.interpolate(g, size=(4, 4), mode="bilinear", align_corners=False)[0, 0].numpy()
    a = fig.add_subplot(gs[0, 0])
    _mat(a, g[0, 0].numpy(), "YlOrRd", fmt="{:.2f}", title="사전학습: 2x2 격자\n(값 = 임베딩의 한 성분, 토이)", vmin=0, vmax=3, fs=12)
    b = fig.add_subplot(gs[0, 1])
    _mat(b, up, "YlOrRd", fmt="{:.2f}", title="더 큰 해상도: 4x4 격자 (쌍선형 보간)", vmin=0, vmax=3, fs=10.5)
    c = fig.add_subplot(gs[0, 2])
    c.axis("off"); c.set_xlim(0, 30); c.set_ylim(0, 30)
    c.text(0, 28, "실제 ViT에서는", fontsize=10.5, fontweight="bold", va="top")
    c.text(0, 24, "표 (N+1) x D 에서\nCLS 행은 떼어 두고,\n나머지 N행을 sqrt(N) x sqrt(N) x D\n격자로 접어 2D 보간한 뒤\n다시 펼쳐 CLS 행을 붙인다.\n\n"
           "예) 224/14=16x16=256 칸\n-> 336/14=24x24=576 칸\n(보간 방식(bicubic 등)은\n논문이 아니라 구현의 선택)", fontsize=9.5, va="top")
    return fig


@register("10_diag_c_cls_vs_patches")
def _():
    fig, ax = new_ax(12.5, 5.6, (0, 125), (0, 56), "[CLS]와 패치 토큰: 같은 Transformer 안에서 서로 읽고, 쓰이는 곳이 다르다")
    labs = ["[CLS]", "p1", "p2", "p3", "...", "p576"]
    cols = ["#ffe08a"] + [C["vis"]] * 3 + ["#fff"] + [C["vis"]]
    box(ax, 4, 4, 50, 5, "입력: z0 (577 x 1024) = [CLS] + 패치 576", fc=C["img"], fs=9.5)
    token_row(ax, 4, 12, labs, cols, w=7.5, h=4.5, gap=0.6, fs=9)
    box(ax, 4, 20, 50, 10, "ViT 인코더 24 블록 (양방향 attention)", fc=C["llm"], fs=10.5)
    token_row(ax, 4, 34, labs, cols, w=7.5, h=4.5, gap=0.6, fs=9)
    text(ax, 4, 41, "마지막 층 출력 (577 x 1024)", fs=9.5)
    # CLS path
    arrow(ax, (7.7, 39), (7.7, 48), color=C["acc"], lw=2)
    box(ax, 2, 48, 28, 6, "LN -> 투영 W_i (1024->768)\n-> 이미지 임베딩 1개 (CLIP)", fc="#ffe0e0", fs=9)
    # patch path
    arrow(ax, (38, 39), (70, 48), color=C["green"], lw=2)
    box(ax, 62, 48, 31, 6, "CLS 버린 576 x 1024\n-> connector -> LLM (LLaVA)", fc="#e0ffe0", fs=9)
    box(ax, 66, 8, 56, 32, "", fc="#fafafa", ec="#bbb")
    text(ax, 68, 37, "읽는 법", fs=10, bold=True)
    text(ax, 68, 32.5, "- [CLS]: 입력에서는 아무 이미지 내용도 없는\n  학습되는 빈 벡터. 24층을 지나며 모든 패치를 읽어\n  \"이미지 전체 요약\" 한 개가 되도록 학습된다.", fs=9)
    text(ax, 68, 22, "- 패치 토큰: 각자 자기 칸에서 출발하지만 attention으로\n  전체 문맥을 섞은 \"칸별 feature\". 위치(격자)가 남는다.", fs=9)
    text(ax, 68, 12, "- 대조 학습(CLIP)은 요약 1개면 충분, VLM은 칸별\n  feature 전부가 필요 -> 쓰는 토큰이 다르다.", fs=9)
    return fig


@register("10_diag_c_vit_shapes")
def _():
    fig, ax = new_ax(13, 5.2, (0, 130), (0, 52), "ViT-L/14 @ 336 의 텐서 모양 흐름 (CLIP 비전 인코더, 일: 직접 그린 도식)")
    items = [
        ("이미지\n3 x 336 x 336", C["img"]),
        ("패치 Conv\nk=s=14, D=1024\n-> 1024 x 24 x 24", C["train"]),
        ("flatten\n576 x 1024", C["vis"]),
        ("[CLS] 붙임\n577 x 1024", "#ffe08a"),
        ("+ E_pos\n(577 x 1024)\n-> ln_pre", "#fbe0e0"),
        ("블록 x 24\n577 x 1024\n(모양 불변)", C["llm"]),
        ("CLS 행 선택\n-> ln_post\n-> 1024", "#ffe0e0"),
        ("투영\n1024 -> 768\n이미지 임베딩", "#ffe0e0"),
    ]
    w, step = 11.8, 15.5
    for i, (l, c) in enumerate(items):
        x = 2 + i * step
        box(ax, x, 28, w, 14, l, fc=c, fs=8.5)
        if i < len(items) - 1:
            arrow(ax, (x + w + 0.1, 35), (x + step - 0.1, 35))
    box(ax, 2 + 5 * step - 1, 12, w + 2, 10, "한 블록 안:\nLN->MSA(16 head)\nLN->MLP(4096)", fc="#ffffff", fs=8.5)
    arrow(ax, (2 + 5 * step + w / 2, 27.8), (2 + 5 * step + w / 2, 22.2))
    text(ax, 2, 20, "VLM(LLaVA-1.5)은 마지막(24번째) 블록과 오른쪽 두 상자를 쓰지 않는다:", fs=10, bold=True)
    text(ax, 2, 15.5, "23번째 블록의 출력(577 x 1024)에서 CLS를 떼고", fs=9.5)
    text(ax, 2, 11.5, "576 x 1024 를 connector로 보낸다.", fs=9.5)
    text(ax, 2, 5, "층 수 24, D=1024, head 16, MLP 4096: 논문 Table 1 ViT-Large와 CLIP 논문 Table 20 일치", fs=9, color="#444")
    return fig


@register("10_diag_c_attn_mask_toy")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.2))
    n = 5
    names = ["CLS", "p1", "p2", "p3", "p4"]
    full = np.ones((n, n)); causal = np.tril(np.ones((n, n)))
    for ax, M, t in [(axs[0], full, "ViT (양방향): 25칸 모두 허용"), (axs[1], causal, "GPT류 LLM (causal): 15칸만 허용")]:
        ax.imshow(M, cmap="Greens", vmin=0, vmax=1.6)
        ax.set_xticks(range(n)); ax.set_xticklabels(names, fontsize=9); ax.set_yticks(range(n)); ax.set_yticklabels(names, fontsize=9)
        for i in range(n):
            for j in range(n):
                ax.text(j, i, "O" if M[i, j] else "x", ha="center", va="center", fontsize=10, color="#222" if M[i, j] else "#aaa")
        ax.set_title(t, fontsize=10); ax.set_xlabel("읽히는 쪽 (key)", fontsize=9); ax.set_ylabel("읽는 쪽 (query)", fontsize=9)
    fig.tight_layout()
    return fig


def _attn_toy():
    gr, gc = 4, 4
    ys, xs = np.mgrid[0:gr, 0:gc]
    q = (1, 2)
    d = np.sqrt((ys - q[0]) ** 2 + (xs - q[1]) ** 2)
    def sm(s):
        e = np.exp(s - s.max()); return e / e.sum()
    local = sm(-d ** 2 / (2 * 0.8 ** 2))
    glob = sm(-d ** 2 / (2 * 6.0 ** 2))
    obj = np.zeros((gr, gc)); obj[1:3, 1:4] = 1   # "object" cells
    sem = sm(2.2 * obj - 0.15 * d)
    return d, local, glob, sem, obj, q


@register("10_diag_c_attn_toy_grid")
def _():
    plt = setup_mpl()
    d, local, glob, sem, obj, q = _attn_toy()
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.8))
    for ax, A, t in [(axs[0], local, "초반 층, 지역 head (토이)"), (axs[1], glob, "초반 층, 전역 head (토이)"), (axs[2], sem, "후반 층, 의미 head (토이)")]:
        _mat(ax, A, "Blues", fmt="{:.2f}", fs=10, vmin=0, vmax=0.5, dark_thr=0.3)
        ax.add_patch(__import__("matplotlib").patches.Rectangle((q[1] - .5, q[0] - .5), 1, 1, fill=False, ec=C["acc"], lw=3))
        md = (A * d).sum()
        ax.set_title(f"{t}\n평균 attention 거리 = {md:.2f} 칸", fontsize=10)
    axs[2].add_patch(__import__("matplotlib").patches.Rectangle((0.5, 0.5), 3, 2, fill=False, ec="#2ca02c", lw=2, ls="--"))
    fig.suptitle("토이(만든 숫자): 4x4 격자, 빨간 테두리 = 읽는 쪽(query) 패치, 칸 = 그 패치가 각 칸에 주는 attention 비율 (합 1). 초록 점선 = 가상의 물체", fontsize=9.5, y=0.02)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    return fig


@register("10_diag_c_receptive_field")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.6))
    n = 9
    cfg = [("CNN 1층 (3x3)", 1), ("CNN 2층 (5x5)", 2), ("CNN 3층 (7x7)", 3), ("ViT 1층 (global attention)", None)]
    for ax, (t, r) in zip(axs, cfg):
        M = np.zeros((n, n))
        if r is None:
            M[:] = 1
        else:
            M[4 - r:5 + r, 4 - r:5 + r] = 1
        ax.imshow(M, cmap="Greens", vmin=0, vmax=1.5)
        ax.add_patch(__import__("matplotlib").patches.Rectangle((3.5, 3.5), 1, 1, fc=C["acc"], ec="k"))
        for k in range(n + 1):
            ax.axhline(k - .5, color="#999", lw=0.4); ax.axvline(k - .5, color="#999", lw=0.4)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t, fontsize=10)
    fig.suptitle("한 칸(빨강)이 한 층 뒤에 볼 수 있는 범위 (초록): CNN은 층마다 한 겹씩, ViT는 첫 층에서 전부 (일: 개념도)", fontsize=10)
    fig.tight_layout()
    return fig


@register("10_diag_c_layer_minus2")
def _():
    fig, ax = new_ax(12.5, 5.6, (0, 125), (0, 56), "어느 층의 출력을 쓰나: CLIP은 마지막 CLS, LLaVA는 마지막에서 두 번째 층의 패치")
    ys = [6 + i * 6.2 for i in range(6)]
    names = ["입력 임베딩 z0", "블록 1", "...", "블록 22", "블록 23  (= 끝에서 둘째, 'layer -2')", "블록 24 (마지막)"]
    cols = ["#fbe0e0", C["llm"], "#fff", C["llm"], "#d9f2d9", C["llm"]]
    for y, n, c in zip(ys, names, cols):
        box(ax, 4, y, 44, 5, n, fc=c, fs=9.5)
    for y0, y1 in zip(ys[:-1], ys[1:]):
        arrow(ax, (26, y0 + 5.1), (26, y1 - 0.1))
    box(ax, 56, 40, 66, 12, "CLIP 이미지 임베딩 (대조 학습, 논문/OpenAI 코드):\n마지막 블록 출력의 CLS 행 -> ln_post -> proj (width -> 임베딩 차원)\n나머지 패치 토큰은 사용하지 않음 (OpenAI CLIP model.py)", fc="#ffe0e0", fs=9, ha="left")
    arrow(ax, (48.2, 39.5), (56, 44), color=C["acc"], lw=2)
    box(ax, 56, 20, 66, 16, "LLaVA / LLaVA-1.5 (논문 + 공식 저장소):\n블록 23의 출력 격자 feature 576 x 1024 사용 (select_layer = -2),\nselect_feature='patch' -> 첫 토큰(CLS) 제거\n-> projector(선형 또는 2층 MLP) -> LLM 입력", fc="#e0ffe0", fs=9, ha="left")
    arrow(ax, (48.2, 33.3), (56, 28), color=C["green"], lw=2)
    box(ax, 56, 4, 66, 12, "논문의 ablation: 마지막 층 feature는 ScienceQA 89.96%로\n끝에서 둘째 층보다 0.96%p 낮았다. 저자들의 가설: 마지막 층은 전역적/추상적,\n그 앞은 국소적 세부 정보에 더 열려 있다 (추정, 논문 가설)", fc="#fff8e1", fs=8.8, ha="left")
    return fig


@register("10_diag_c_pretrain_flavours")
def _():
    fig, ax = new_ax(13, 6.2, (0, 130), (0, 62), "비전 인코더를 만드는 네 가지 사전학습 (일: 직접 그린 개념도)")
    cols = [("지도 분류\n(ViT: JFT-300M)", "#cfe8ff", ["이미지", "ViT", "클래스 확률\n(18k 클래스)"], "정답: 사람이 붙인 라벨"),
            ("언어 대조\n(CLIP, SigLIP)", "#c8f0c8", ["이미지 + 문장\n(짝)", "이미지/텍스트\n인코더 2개", "짝은 가깝게\n아닌 쌍은 멀게"], "정답: 웹의 이미지-글 짝"),
            ("자기지도: 증류\n(DINOv2)", "#e6d4f5", ["같은 이미지의\n다른 크롭 2개", "학생 ViT\n<- 교사 ViT", "같은 이미지면\n같은 출력"], "정답: 교사의 출력 (라벨 없음)"),
            ("자기지도: 복원\n(MAE)", "#ffe7b3", ["패치의 75%를\n가린 이미지", "ViT(보이는 25%)\n+ 작은 디코더", "가려진 곳의\n픽셀 복원"], "정답: 원본 픽셀 (라벨 없음)")]
    for k, (t, c, st, ans) in enumerate(cols):
        x = 2 + k * 32
        box(ax, x, 50, 29, 8, t, fc=c, fs=10, bold=True)
        for j, s in enumerate(st):
            y = 38 - j * 12
            box(ax, x, y, 29, 9, s, fc="#ffffff", fs=9)
            if j < 2:
                arrow(ax, (x + 14.5, y - 0.1), (x + 14.5, y - 2.9))
        text(ax, x + 14.5, 4.5, ans, fs=8.8, ha="center")
    return fig


@register("10_diag_c_video_frames")
def _():
    fig, ax = new_ax(12.5, 4.4, (0, 125), (0, 44), "영상 = 이미지의 쌓기: 프레임 수 x 프레임당 패치 수 (슬라이드 5절 예고)")
    for k in range(4):
        x = 4 + k * 12
        for i in range(3):
            for j in range(3):
                ax.add_patch(__import__("matplotlib").patches.Rectangle((x + j * 2.6, 26 - i * 2.6 + k * 0.0), 2.6, 2.6, fc=C["vis"], ec="#333", lw=0.6))
        text(ax, x + 3.9, 17.5, f"프레임 {k+1}", fs=9, ha="center")
    text(ax, 53, 26, "...", fs=20)
    box(ax, 60, 22, 14, 10, "프레임 T=8", fc=C["vis"], fs=9.5)
    box(ax, 82, 10, 40, 24, "T x N 토큰\n8 프레임 x 576 = 4,608 토큰 (일)\n32 프레임 x 576 = 18,432 토큰 (일)\n-> 각 프레임을 독립 이미지처럼 패치화하면\n토큰이 곱으로 는다. 압축/샘플링이 필요", fc="#fff8e1", fs=9.3, ha="left")
    text(ax, 4, 6, "attention 칸 수는 (T x N)^2 : 4,608 토큰이면 21,233,664칸 (일)", fs=9.5)
    return fig
