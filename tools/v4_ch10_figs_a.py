#!/usr/bin/env python
"""Chapter 10 figures, chunk A: roadmap + foundations 1-2 (neural nets, tokens, embeddings, next-token).
Run via: PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_a_
"""
import os
import sys
import math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # noqa: F401,F403
import numpy as np

# ---------------------------------------------------------------- 1. roadmap


@register("10_diag_a_roadmap")
def _():
    fig, ax = new_ax(13, 7.0, (0, 130), (-9, 62), "VLM 한 장 지도: 이미지가 글 답으로 바뀌는 길과 이 장의 절 배치")
    # row of main blocks
    y = 30
    box(ax, 2, y, 16, 12, "이미지/영상\n(H x W x 3)", fc=C["img"], fs=10, bold=True)
    box(ax, 27, y, 20, 12, "비전 인코더 (눈)\nViT: CLIP / SigLIP\n패치 격자 -> 특징", fc=C["vis"], fs=10, bold=True)
    box(ax, 57, y, 20, 12, "Connector (통역기)\nMLP / Q-Former /\nResampler", fc=C["act"], fs=10, bold=True)
    box(ax, 87, y, 20, 12, "LLM (뇌)\nTransformer 디코더\n다음 토큰 예측", fc=C["llm"], fs=10, bold=True)
    box(ax, 115, y, 13, 12, "글 답\n(토큰 열)", fc=C["txt"], fs=10, bold=True)
    arrow(ax, (18, y + 6), (27, y + 6), "픽셀")
    arrow(ax, (47, y + 6), (57, y + 6), "N x Dv")
    arrow(ax, (77, y + 6), (87, y + 6), "시각 토큰\nN x d")
    arrow(ax, (107, y + 6), (115, y + 6), "")
    # text prompt
    box(ax, 87, 8, 20, 8, "질문 글\n(토큰 -> 임베딩)", fc=C["txt"], fs=9)
    arrow(ax, (97, 16), (97, y), "L x d")
    # foundations annotation above
    def tag(x, w, s, yy=48, col="#fff4cc"):
        box(ax, x, yy, w, 7, s, fc=col, fs=9)
    tag(2, 22, "기초 4 (픽셀, 패치, ViT)")
    tag(24, 26, "기초 4-5 (ViT, CLIP, SigLIP)")
    tag(57, 20, "기초 6 + 3절 (connector)")
    tag(83, 28, "기초 1-3 (학습, 토큰, attention)")
    for xc in (13, 37, 67, 97):
        arrow(ax, (xc, 48), (xc, 43), "", color=C["gray"], lw=1)
    # bottom sections
    labels = [(2, "1절 개요 (p2-p7)\n왜 VLM을 배우나"), (28, "2절 대조 표현 (p8-p12)\nCLIP, SigLIP"),
              (54, "3절 connector (p13-p20)\nFlamingo, BLIP-2, LLaVA, Qwen"), (80, "4절 학습 레시피 (p21-p25)\n3단계, 데이터, 환각")]
    for x, s_ in labels:
        box(ax, x, 1, 24, 6.5, s_, fc="#e8f1ff", fs=8)
    box(ax, 106, 1, 22, 6.5, "5절 영상 VLM (p26-p31)", fc="#e8f1ff", fs=8)
    box(ax, 2, -7, 38, 6.5, "6절 이해+생성 통합 (p32-p35)\nChameleon, Transfusion, Janus, BAGEL", fc="#e8f1ff", fs=8)
    box(ax, 44, -7, 38, 6.5, "7절 평가, 다음 주 VLA (p36-p38)\n8절 종합 (슬라이드 없음)", fc="#e8f1ff", fs=8)
    box(ax, 86, -7, 42, 6.5, "기초 1-2 = 학습, 토큰 (이 장의 출발점)\n기초 3-6 = attention, 이미지, CLIP, connector", fc="#ffe0e0", fs=8)
    ax.set_ylim(-9, 62)
    return fig


# ---------------------------------------------------------------- 2. neuron + knobs


@register("10_diag_a_neuron")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axs[0]
    ax.set_xlim(0, 100); ax.set_ylim(0, 50); ax.axis("off")
    box(ax, 3, 20, 14, 10, "입력 x\n= 3", fc=C["img"], fs=11, bold=True)
    box(ax, 37, 17, 26, 16, "뉴런\ny = w x + b", fc=C["llm"], fs=12, bold=True)
    box(ax, 83, 20, 14, 10, "출력 y\n= 7", fc=C["txt"], fs=11, bold=True)
    arrow(ax, (17, 25), (37, 25), "", lw=2)
    arrow(ax, (63, 25), (83, 25), "", lw=2)
    box(ax, 38, 38, 10, 7, "w = 2\n(다이얼)", fc=C["train"], fs=10)
    box(ax, 52, 38, 10, 7, "b = 1\n(다이얼)", fc=C["train"], fs=10)
    arrow(ax, (43, 38), (46, 33), "", color=C["acc"]); arrow(ax, (57, 38), (54, 33), "", color=C["acc"])
    text(ax, 3, 8, "정답 t = 10  ->  오차 y - t = -3, 손실 (y - t)^2 = 9", fs=10)
    text(ax, 3, 2.5, "기울기: dL/dw = 2(y-t)x = -18,  dL/db = 2(y-t) = -6", fs=10)
    ax.set_title("뉴런 하나: 다이얼(파라미터) 두 개", fontsize=12, fontweight="bold", loc="left")
    ax = axs[1]
    xs = np.linspace(-1, 5, 50)
    for w, c in [(0, "#aaaaaa"), (1, "#7fa6d9"), (2, C["acc"]), (3, "#2ca02c")]:
        ax.plot(xs, w * xs + 1, color=c, lw=2, label=f"w={w}, b=1")
    ax.scatter([3], [10], color="k", zorder=5); ax.annotate("정답점 (x=3, t=10)", (3, 10), (0.2, 11), fontsize=9)
    ax.scatter([3], [7], color=C["acc"], zorder=5); ax.annotate("w=2의 예측 7", (3, 7), (3.2, 8.2), fontsize=9)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(fontsize=9); ax.set_ylim(-1, 17)
    ax.set_title("w를 돌리면 직선의 기울기가 바뀐다", fontsize=12, fontweight="bold", loc="left")
    return fig


# ---------------------------------------------------------------- 3. MLP forward


@register("10_diag_a_mlp_forward")
def _():
    fig, ax = new_ax(13, 6.2, (0, 130), (0, 62), "MLP 3 -> 4 -> 2 순전파 (숫자는 직접 계산)")
    xs = [1, 2, -1]
    z1 = [0, 1.5, 1, -4]
    h = [0, 1.5, 1, 0]
    o = [1.25, 1.0]
    X0, X1, X2, X3 = 14, 50, 88, 118
    ys_in = [44, 31, 18]
    ys_h = [50, 39, 28, 17]
    ys_o = [42, 24]
    W1 = [[1, 0, 1], [0.5, 1, 0], [-1, 1, 0.5], [0, -1, 2]]
    W2 = [[1, 0.5, 0, 1], [-1, 0, 1, 0.5]]
    for j, yh in enumerate(ys_h):
        for i, yi in enumerate(ys_in):
            ax.plot([X0 + 3, X1 - 3], [yi, yh], color="#bbbbbb", lw=0.8, zorder=1)
        for k, yo in enumerate(ys_o):
            ax.plot([X2 - 3 + 0, X2 - 3 + 0], [0, 0], lw=0)
    for j, yh in enumerate(ys_h):
        for k, yo in enumerate(ys_o):
            ax.plot([X1 + 3, X2 - 3], [yh, yo], color="#bbbbbb", lw=0.8, zorder=1)
    from matplotlib.patches import Circle
    for i, (yi, v) in enumerate(zip(ys_in, xs)):
        ax.add_patch(Circle((X0, yi), 3.2, fc=C["img"], ec="k", zorder=3)); text(ax, X0, yi, f"{v}", fs=11, ha="center", bold=True)
    for j, (yh, a, b) in enumerate(zip(ys_h, z1, h)):
        ax.add_patch(Circle((X1, yh), 3.6, fc=C["vis"] if b > 0 else "#e0e0e0", ec="k", zorder=3))
        text(ax, X1, yh, f"{b:g}", fs=11, ha="center", bold=True)
        text(ax, X1 + 5, yh + 2.8, f"z={a:g}", fs=8, color=C["gray"])
    for k, (yo, v) in enumerate(zip(ys_o, o)):
        ax.add_patch(Circle((X2, yo), 3.6, fc=C["txt"], ec="k", zorder=3)); text(ax, X2, yo, f"{v:g}", fs=11, ha="center", bold=True)
    text(ax, X0, 56, "입력 x\n(3,)", ha="center", fs=10, bold=True)
    text(ax, X1, 58, "은닉층 h = ReLU(W1 x + b1)\n(4,)   [z 값은 ReLU 전]", ha="center", fs=10, bold=True)
    text(ax, X2, 52, "출력 o = W2 h + b2\n(2,)", ha="center", fs=10, bold=True)
    text(ax, 98, 31, "-> softmax\n[0.562, 0.438]", fs=10, ha="left", bold=True, color=C["acc"])
    text(ax, 2, 6, "W1: (4 x 3) = [[1,0,1],[0.5,1,0],[-1,1,0.5],[0,-1,2]],  b1 = [0,-1,0.5,0]", fs=9)
    text(ax, 2, 2, "W2: (2 x 4) = [[1,0.5,0,1],[-1,0,1,0.5]],  b2 = [0.5, 0]    파라미터 수 = 4x3+4 + 2x4+2 = 26", fs=9)
    return fig


# ---------------------------------------------------------------- 4. activations


@register("10_diag_a_activations")
def _():
    plt = setup_mpl()
    from math import erf, sqrt
    x = np.linspace(-4, 4, 400)
    relu = np.maximum(x, 0)
    gelu = np.array([v * 0.5 * (1 + erf(v / sqrt(2))) for v in x])
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    ax.plot(x, relu, label="ReLU = max(0, x)", lw=2.2, color=C["blue"])
    ax.plot(x, gelu, label="GELU = x * Phi(x)", lw=2.2, color=C["acc"])
    for v in (-1, 0.5, 2):
        g = v * 0.5 * (1 + erf(v / sqrt(2)))
        ax.scatter([v], [max(v, 0)], color=C["blue"], zorder=5); ax.scatter([v], [g], color=C["acc"], zorder=5)
    ax.axhline(0, color="k", lw=0.6); ax.axvline(0, color="k", lw=0.6)
    ax.set_title("활성화 함수: ReLU와 GELU", fontsize=12, fontweight="bold", loc="left"); ax.legend(fontsize=10)
    ax.text(-3.8, 3.2, "x=-1: ReLU 0, GELU -0.159\nx=0.5: ReLU 0.5, GELU 0.346\nx=2: ReLU 2, GELU 1.954", fontsize=9)
    ax = axs[1]
    # two linear layers collapse into one line; with ReLU a bend appears
    xs = np.linspace(-3, 3, 200)
    lin = 2 * (0.5 * xs + 1) - 1  # two linear layers = one line 1*x+1
    bent = 2 * np.maximum(0.5 * xs + 1, 0) - 1.5 * np.maximum(-xs + 0.5, 0)
    ax.plot(xs, lin, label="선형 2층 = 선형 1층 (직선)", lw=2.2, color=C["gray"])
    ax.plot(xs, bent, label="사이에 ReLU: 꺾인 함수", lw=2.2, color=C["acc"])
    ax.set_title("비선형이 없으면 층을 쌓아도 직선 하나", fontsize=12, fontweight="bold", loc="left"); ax.legend(fontsize=9)
    ax.axhline(0, color="k", lw=0.6)
    return fig


# ---------------------------------------------------------------- 5. softmax + CE


@register("10_diag_a_softmax_ce")
def _():
    plt = setup_mpl()
    z = np.array([2.0, 1.0, 0.1])
    p = np.exp(z) / np.exp(z).sum()
    names = ["고양이", "개", "새"]
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.0))
    axs[0].bar(names, z, color=["#9ecae1", "#c6dbef", "#deebf7"], ec="k")
    for i, v in enumerate(z): axs[0].text(i, v + 0.05, f"{v}", ha="center", fontsize=10)
    axs[0].set_title("1) logit (아직 확률이 아님)", fontsize=11, fontweight="bold")
    e = np.exp(z)
    axs[1].bar(names, e, color=["#fdae6b", "#fdd0a2", "#fee6ce"], ec="k")
    for i, v in enumerate(e): axs[1].text(i, v + 0.1, f"e^z={v:.3f}", ha="center", fontsize=9)
    axs[1].text(1, 6.2, "합 = 11.213", ha="center", fontsize=10, color=C["acc"])
    axs[1].set_title("2) exp 후 합으로 나눈다", fontsize=11, fontweight="bold")
    axs[2].bar(names, p, color=["#a1d99b", "#c7e9c0", "#e5f5e0"], ec="k")
    for i, v in enumerate(p): axs[2].text(i, v + 0.015, f"{v:.3f}", ha="center", fontsize=10)
    axs[2].set_ylim(0, 0.85)
    axs[2].text(0.5, 0.72, "정답=고양이: 손실 -ln 0.659 = 0.417\n정답=개: 1.417    정답=새: 2.317", ha="center", fontsize=9, color=C["acc"])
    axs[2].set_title("3) 확률 (합 = 1)", fontsize=11, fontweight="bold")
    for a in axs: a.spines[["top", "right"]].set_visible(False)
    return fig


# ---------------------------------------------------------------- 6. GD steps (curve + 4 steps)


@register("10_diag_a_gd_steps")
def _():
    plt = setup_mpl()
    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    w = np.linspace(-0.6, 6.6, 300)
    ax.plot(w, (w - 3) ** 2, color="#555555", lw=2, label="손실 L(w) = (w - 3)^2")
    lr = 0.3
    ws = [0.0]
    for _ in range(4):
        ws.append(ws[-1] - lr * 2 * (ws[-1] - 3))
    offs = [(0.3, 1.2), (0.45, 1.6), (0.2, 2.0), (1.0, 3.6), (1.7, 5.4)]
    for i, wi in enumerate(ws):
        L_ = (wi - 3) ** 2
        ax.scatter([wi], [L_], color=C["acc"], zorder=5, s=50)
        ax.annotate(f"w{i}={wi:.4f}  L={L_:.4f}", (wi, L_), (wi + offs[i][0], L_ + offs[i][1]), fontsize=9,
                    arrowprops=dict(arrowstyle="-", color=C["gray"], lw=0.7))
    for a, b in zip(ws[:-1], ws[1:]):
        ax.annotate("", (b, (b - 3) ** 2), (a, (a - 3) ** 2), arrowprops=dict(arrowstyle="->", color=C["acc"], lw=1.6, connectionstyle="arc3,rad=-0.25"))
    ax.set_xlabel("파라미터 w (다이얼 하나)"); ax.set_ylabel("손실 L")
    ax.set_title("경사 하강법 4 걸음 (시작 w=0, 학습률 0.3)", fontsize=12, fontweight="bold", loc="left")
    ax.legend(fontsize=10, loc="upper right"); ax.set_ylim(-0.5, 11)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@register("10_diag_a_gd_lr")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.3), sharey=True)
    w = np.linspace(-8, 11, 300)
    cfgs = [(0.05, "학습률 0.05: 너무 작다\n(6걸음 후에도 w=1.41)", 6), (0.3, "학습률 0.3: 적당\n(4걸음에 w=2.92)", 4), (1.1, "학습률 1.1: 너무 크다\n(발산: 6걸음 후 L=80)", 6)]
    for ax, (lr, title, n) in zip(axs, cfgs):
        ax.plot(w, (w - 3) ** 2, color="#555555", lw=1.5)
        ws = [0.0]
        for _ in range(n):
            ws.append(ws[-1] - lr * 2 * (ws[-1] - 3))
        for a, b in zip(ws[:-1], ws[1:]):
            ax.annotate("", (b, (b - 3) ** 2), (a, (a - 3) ** 2), arrowprops=dict(arrowstyle="->", color=C["acc"], lw=1.3))
        ax.scatter(ws, [(x - 3) ** 2 for x in ws], color=C["acc"], zorder=5, s=25)
        ax.set_title(title, fontsize=11, fontweight="bold"); ax.set_xlabel("w")
        ax.set_ylim(-3, 95); ax.set_xlim(-8, 11)
        ax.spines[["top", "right"]].set_visible(False)
    axs[0].set_ylabel("손실 L")
    return fig


# ---------------------------------------------------------------- 7. backprop


@register("10_diag_a_backprop")
def _():
    fig, ax = new_ax(13, 5.8, (0, 130), (0, 58), "역전파: 계산 그래프와 연쇄 법칙 (x=2, w1=0.5, w2=3, 정답 t=1)")
    # forward chain
    y0 = 33
    items = [(3, "x = 2", C["img"]), (24, "a = w1 x\n= 1", C["vis"]), (46, "h = ReLU(a)\n= 1", C["vis"]), (70, "y = w2 h\n= 3", C["llm"]), (94, "L = (y - 1)^2\n= 4", C["txt"])]
    for x, s, c in items:
        box(ax, x, y0, 18, 9, s, fc=c, fs=10, bold=True)
    for x0 in (21, 42, 64, 88):
        arrow(ax, (x0, y0 + 4.5), (x0 + 3, y0 + 4.5), "", lw=2)
    box(ax, 22, 47, 9, 5, "w1 = 0.5", fc=C["train"], fs=9); arrow(ax, (26.5, 47), (28, y0 + 9), "", color=C["acc"])
    box(ax, 66, 47, 9, 5, "w2 = 3", fc=C["train"], fs=9); arrow(ax, (70.5, 47), (74, y0 + 9), "", color=C["acc"])
    text(ax, 3, 55, "순전파 (왼쪽 -> 오른쪽)", fs=10, bold=True)
    # backward
    y1 = 12
    back = [(94, "dL/dy = 2(y-t)\n= 4"), (70, "dL/dh = dL/dy x w2\n= 4 x 3 = 12"), (46, "dL/da = dL/dh x 1\n(ReLU 기울기 1) = 12"), (22, "dL/dw1 = dL/da x x\n= 12 x 2 = 24")]
    for x, s in back:
        box(ax, x - 4, y1, 22, 9, s, fc="#ffe8e8", fs=9)
    for x in (90, 66, 42):
        arrow(ax, (x - 1, y1 + 4.5), (x - 5.5, y1 + 4.5), "", color=C["acc"], lw=2)
    text(ax, 3, 24.5, "역전파 (오른쪽 -> 왼쪽): 연쇄 법칙", fs=10, bold=True, color=C["acc"])
    text(ax, 3, 4.5, "w2의 기울기: dL/dw2 = dL/dy x h = 4 x 1 = 4.  손실이 w1에 민감한 정도(24)는 경로를 따라 곱해서 얻는다.", fs=9.5)
    text(ax, 3, 0.5, "학습률 0.01 한 걸음: w1 = 0.5 - 0.01x24 = 0.26,  w2 = 3 - 0.01x4 = 2.96,  손실 4.000 -> 0.291", fs=9.5)
    return fig


# ---------------------------------------------------------------- 8. frozen vs trained


@register("10_diag_a_frozen_trained")
def _():
    fig, ax = new_ax(13, 6.6, (0, 130), (0, 66), "FROZEN vs TRAINED: 기울기는 얼린 블록을 '통과'해도 그 블록의 가중치는 바뀌지 않는다")
    y = 30
    box(ax, 3, y, 18, 12, "입력\n(이미지)", fc=C["img"], fs=10, bold=True)
    box(ax, 30, y, 24, 12, "블록 A: 비전 인코더\nFROZEN (얼림)", fc=C["frozen"], fs=10, bold=True)
    box(ax, 63, y, 24, 12, "블록 B: connector\nTRAINED (학습)", fc=C["train"], fs=10, bold=True)
    box(ax, 96, y, 24, 12, "블록 C: LLM\nFROZEN (얼림)", fc=C["frozen"], fs=10, bold=True)
    box(ax, 96, 6, 24, 8, "손실 L\n(답 토큰 cross-entropy)", fc=C["txt"], fs=9)
    for x in (21, 54, 87):
        arrow(ax, (x, y + 6), (x + 9, y + 6), "순전파", lw=2)
    arrow(ax, (104, y), (104, 14), "순전파", lw=2, off=(-5, 0))
    arrow(ax, (113, 14), (113, y), "", color=C["acc"], lw=2.5)
    text(ax, 115, 22, "기울기", fs=9, color=C["acc"])
    # backward arrows
    arrow(ax, (96, 22), (87, 22), "", color=C["acc"], lw=2.5)
    text(ax, 91.5, 19.5, "기울기", fs=9, ha="center", color=C["acc"])
    arrow(ax, (63, 22), (54, 22), "", color=C["acc"], lw=2.5, ls="--")
    text(ax, 58.5, 19.5, "(더 이상\n필요 없음)", fs=8, ha="center", color=C["gray"])
    text(ax, 108, 58, "C: 기울기가 안으로 '통과'하지만\nC의 가중치는 업데이트하지 않음", fs=9.5, ha="center", color=C["acc"])
    text(ax, 86, 46, "B: 기울기를 받아 가중치 갱신 -> 유일하게 바뀌는 부분", fs=9.5, ha="center", color=C["acc"], bold=True)
    text(ax, 34, 50, "A: 기울기를 아예 계산하지 않아도 됨\n(B 앞쪽에 학습 대상이 없으므로)", fs=9.5, ha="center", color=C["gray"])
    text(ax, 3, 3.5, "핵심: 얼림(requires_grad=False)은 '이 블록의 가중치를 바꾸지 않는다'는 뜻이다. 기울기 전달을 끊는다는 뜻이 아니다.", fs=10)
    text(ax, 3, -0.5, "손실 -> C(통과) -> B(갱신). 만약 C가 기울기를 막았다면 B는 어떤 신호도 받지 못해 학습할 수 없다.", fs=10)
    ax.set_ylim(-3, 66)
    return fig


# ---------------------------------------------------------------- 9. training stages


@register("10_diag_a_train_stages")
def _():
    fig, ax = new_ax(13, 5.4, (0, 130), (0, 54), "사전학습 -> 지시 튜닝 -> 선호 학습: 같은 파라미터를 점점 좁은 목적으로 다듬는다")
    cols = [(3, "사전학습 (pretraining)", "데이터: 웹 글 수조 토큰\n(정답 라벨 없음)\n목표: 다음 토큰 예측\n결과: 말은 잇지만\n질문에 답하는 법은 모름", C["frozen"]),
            (45, "지시 튜닝 (SFT)", "데이터: (지시, 좋은 답) 쌍\n수만~수십만 개\n목표: 답 토큰의 cross-entropy\n결과: 지시를 따라\n답하는 형식을 익힘", C["vis"]),
            (87, "선호 학습 (RLHF/DPO)", "데이터: (좋은 답, 나쁜 답) 쌍\n목표: 사람이 더 좋아하는\n답의 확률을 올림\n결과: 환각, 말투, 안전성\n조정", C["act"])]
    for x, t, s, c in cols:
        box(ax, x, 34, 40, 10, t, fc=c, fs=11, bold=True)
        box(ax, x, 6, 40, 26, s, fc="#ffffff", fs=10)
    arrow(ax, (43, 39), (45, 39), "", lw=2.5); arrow(ax, (85, 39), (87, 39), "", lw=2.5)
    text(ax, 3, 48, "VLM은 여기에 '시각 정렬' 단계가 앞에 붙는다 (4절): connector만 먼저 학습 -> 지시 튜닝 -> 선호 학습", fs=10, color=C["acc"])
    text(ax, 3, 2, "데이터 양은 점점 줄고(수조 -> 수십만 -> 수만 쌍), 한 걸음에 바꾸는 폭(학습률)도 작아진다.", fs=10)
    return fig


# ---------------------------------------------------------------- 10. overfit


@register("10_diag_a_overfit")
def _():
    plt = setup_mpl()
    ep = np.arange(1, 31)
    train = 2.0 * np.exp(-ep / 6) + 0.08
    val = 2.0 * np.exp(-ep / 6) + 0.55 + 0.0125 * np.maximum(ep - 12, 0) ** 1.6 * 0.12
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.plot(ep, train, label="학습 손실 (훈련 데이터)", color=C["blue"], lw=2)
    ax.plot(ep, val, label="검증 손실 (본 적 없는 데이터)", color=C["acc"], lw=2)
    ax.axvline(21, ls="--", color=C["gray"]); ax.text(21.4, 1.5, "여기서 멈추는 것이 좋다\n(early stopping)", fontsize=9)
    ax.set_xlabel("epoch"); ax.set_ylabel("손실")
    ax.set_title("과적합: 학습 손실은 계속 내려가는데 검증 손실이 다시 오른다 (모양 설명용 그림)", fontsize=10, fontweight="bold", loc="left")
    ax.legend(fontsize=9); ax.spines[["top", "right"]].set_visible(False)
    return fig


# ---------------------------------------------------------------- 11. param memory


@register("10_diag_a_param_memory")
def _():
    plt = setup_mpl()
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    names = ["fp32 추론\n(4 B/param)", "bf16 추론\n(2 B/param)", "int8 추론\n(1 B/param)", "int4 추론\n(0.5 B/param)", "bf16 + Adam 학습\n(약 16 B/param)"]
    vals = [28, 14, 7, 3.5, 112]
    cols = ["#9ecae1", "#6baed6", "#3182bd", "#08519c", C["acc"]]
    b = ax.bar(names, vals, color=cols, ec="k")
    for r, v in zip(b, vals): ax.text(r.get_x() + r.get_width() / 2, v + 2, f"{v:g} GB", ha="center", fontsize=10, fontweight="bold")
    ax.set_ylabel("메모리 (GB, 가중치 위주)"); ax.set_ylim(0, 128)
    ax.set_title("7B(70억) 파라미터 모델의 메모리 어림 (활성화, KV cache 제외)", fontsize=11, fontweight="bold", loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


# ---------------------------------------------------------------- 기초 2: tokens


@register("10_diag_a_tokenization")
def _():
    fig, ax = new_ax(13, 6.0, (0, 130), (0, 60), "같은 문장을 세 가지 단위로 자르면: 글자 / 단어 / 서브워드")
    sent = "unbelievably lowest"
    rows = [("글자 단위", ["u", "n", "b", "e", "l", "i", "e", "v", "a", "b", "l", "y", "_", "l", "o", "w", "e", "s", "t"], "#fde0dd", "19 토큰: 시퀀스가 길고, 각 토큰은 의미가 거의 없음"),
            ("단어 단위", ["unbelievably", "lowest"], "#e0f3db", "2 토큰: 짧지만 사전에 없는 단어는 <unk>(모름)로 처리해야 함"),
            ("서브워드 (BPE)", ["un", "believ", "ably", "_low", "est"], "#deebf7", "5 토큰: 흔한 조각은 한 토큰, 처음 보는 단어도 조각으로 표현 가능")]
    y = 46
    text(ax, 2, 57, f"예문: \"{sent}\"", fs=11, bold=True)
    for name, toks, col, note in rows:
        text(ax, 2, y + 3, name, fs=10, bold=True)
        x = 24
        w_each = 3.8 if name.startswith("글자") else (len(max(toks, key=len)) * 1.4 + 3)
        for t in toks:
            w = 3.8 if name.startswith("글자") else (len(t) * 1.5 + 3)
            box(ax, x, y, w, 6, t, fc=col, fs=9 if name.startswith("글자") else 10)
            x += w + 0.6
        text(ax, 24, y - 3.2, note, fs=9, color=C["gray"])
        y -= 14
    text(ax, 2, 3, "(서브워드 분할은 설명용 예시. 실제 토크나이저의 분할은 학습된 병합 규칙에 따라 다르다.)", fs=9, color=C["gray"])
    return fig


@register("10_diag_a_bpe_merges")
def _():
    fig, ax = new_ax(13, 7.2, (0, 130), (0, 72), "BPE 병합 5단계 (말뭉치: low x5, lower x2, newest x6, widest x3; 단어 끝은 </w>)")
    steps = [("시작", ["l o w </w> (5)", "l o w e r </w> (2)", "n e w e s t </w> (6)", "w i d e s t </w> (3)"], "최빈 쌍 (e,s)=9,\n(s,t)=9, (t,</w>)=9\n동률 -> 먼저 나온 (e,s)"),
             ("1: e+s -> es", ["l o w </w>", "l o w e r </w>", "n e w es t </w>", "w i d es t </w>"], "다음 최빈 쌍\n(es,t)=9"),
             ("2: es+t -> est", ["l o w </w>", "l o w e r </w>", "n e w est </w>", "w i d est </w>"], "다음 최빈 쌍\n(est,</w>)=9"),
             ("3: est+</w> -> est</w>", ["l o w </w>", "l o w e r </w>", "n e w est</w>", "w i d est</w>"], "다음: (l,o)=7, (o,w)=7\n동률 -> (l,o)"),
             ("4: l+o -> lo", ["lo w </w>", "lo w e r </w>", "n e w est</w>", "w i d est</w>"], "다음 최빈 쌍\n(lo,w)=7"),
             ("5: lo+w -> low", ["low </w>", "low e r </w>", "n e w est</w>", "w i d est</w>"], "어휘 = 글자 +\nes, est, est</w>, lo, low")]
    x0 = 2
    colw = 21
    for i, (t, ws, note) in enumerate(steps):
        x = x0 + i * 21.2
        box(ax, x, 60, colw - 1, 8, t, fc="#ffe9b0" if i else "#dddddd", fs=9, bold=True)
        for j, w in enumerate(ws):
            box(ax, x, 48 - j * 9, colw - 1, 7.5, w, fc="#eef6ff", fs=8)
        ax.text(x, 12, note, fontsize=8.5, ha="left", va="top", color=C["acc"])
    text(ax, 2, 2, "새 단어 'lowest'는 같은 순서로 규칙을 적용: l o w e s t </w> -> ... -> [low] [est</w>]  (훈련에 없던 단어도 두 토큰으로 표현)", fs=9.5)
    return fig


@register("10_diag_a_token_pipeline")
def _():
    fig, ax = new_ax(13, 5.0, (0, 130), (0, 50), "글자가 LLM 안으로 들어가고 다음 토큰 확률로 나오기까지")
    steps = [("문자열", '"the cat sat"', C["txt"]), ("토크나이저", "ids\n[1, 2, 4]\n(L,)", C["img"]), ("임베딩 표", "L x d\n(3 x 4)", C["vis"]),
             ("Transformer\n블록들", "L x d\n(3 x 4)", C["llm"]), ("출력 헤드\n(d -> V)", "L x V\n(3 x 6)", C["train"]), ("softmax", "각 위치마다\nV개 확률", C["act"])]
    x = 2
    for i, (t, s, c) in enumerate(steps):
        box(ax, x, 22, 19, 14, t, fc=c, fs=10, bold=True)
        text(ax, x + 9.5, 17, s, fs=9, ha="center", va="top")
        if i < len(steps) - 1:
            arrow(ax, (x + 19, 29), (x + 21.5, 29), "", lw=2)
        x += 21.5
    text(ax, 2, 44, "위치 t의 출력 = 토큰 1..t를 읽고 낸 '다음 토큰(t+1)' 확률분포.  마지막 위치의 분포로 다음 글자를 뽑아 이어 붙인다 (자기회귀).", fs=10)
    text(ax, 2, 6, "토이 크기: 어휘 V=6, 은닉 차원 d=4.  실제 7B 모델은 V = 3만~15만, d = 4096.", fs=9.5, color=C["gray"])
    return fig


@register("10_diag_a_special_tokens")
def _():
    fig, ax = new_ax(13, 6.2, (0, 130), (0, 62), "특수 토큰과 채팅 템플릿: 한 줄의 토큰 열 안에 역할 표시가 들어간다 (예시 형식)")
    labels = ["<bos>", "<|user|>", "<image>", "<image>", "...", "<image>", "이 사진", "에 뭐가", "보여?", "<|end|>", "<|asst|>", "강아지", "가", "뛰고", "있어요", "<eos>"]
    cols = [C["gray"], "#ffd9a0", C["vis"], C["vis"], C["vis"], C["vis"], C["txt"], C["txt"], C["txt"], "#ffd9a0", "#ffd9a0", C["llm"], C["llm"], C["llm"], C["llm"], C["gray"]]
    pos = token_row(ax, 2, 38, labels, cols, w=7.4, h=7, gap=0.4, fs=7.5)
    text(ax, 2, 50, "입력 줄(왼쪽에서 오른쪽): 모델은 이 한 줄을 처음부터 끝까지 읽는다", fs=10, bold=True)
    # brackets
    def span(i, j, s, y, col):
        x0 = pos[i][0] - 3.7; x1 = pos[j][0] + 3.7
        ax.plot([x0, x1], [y, y], color=col, lw=2)
        text(ax, (x0 + x1) / 2, y - 3, s, fs=9, ha="center", color=col, bold=True)
    span(2, 5, "<image> 자리 N개:\n나중에 시각 토큰으로 채워짐", 36, "#2e7d32")
    span(6, 8, "질문 (손실 계산 X)", 36, "#b57a00")
    span(11, 15, "답 (손실 계산 O)", 36, "#6a1b9a")
    text(ax, 2, 22, "역할 표시 토큰(<|user|>, <|asst|>, <|end|>)은 모델마다 이름이 다르다. 같은 모델은 학습 때 쓴 템플릿을 추론 때도 정확히 지켜야 한다.", fs=9.5)
    text(ax, 2, 17, "<bos>: 문장 시작 표시, <eos>: 생성 종료 신호, <image>: 이미지가 들어갈 자리 표시자 (3.5절, 4절에서 구체화).", fs=9.5)
    text(ax, 2, 12, "생성은 <asst> 뒤에서 시작해 <eos>를 뽑으면 멈춘다. <eos>를 학습하지 않으면 모델은 멈추는 법을 모른다.", fs=9.5)
    return fig


# ---------------------------------------------------------------- embedding


@register("10_diag_a_embedding_lookup")
def _():
    plt = setup_mpl()
    E = np.array([[0.1, 0.0, 0.2, -0.1], [0.5, 0.1, 0.0, 0.3], [0.9, 0.8, 0.1, 0.0], [0.8, 0.9, 0.2, 0.1], [0.0, 0.3, 0.9, 0.7], [0.7, -0.2, 0.1, 0.8]])
    vocab = ["<bos>", "the", "cat", "dog", "sat", "mat"]
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.4), gridspec_kw={"width_ratios": [1.1, 0.9, 1.1]})
    ids = [1, 2, 4]
    oh = np.eye(6)[ids]
    heatmap(axs[0], oh, xt=[f"{i}" for i in range(6)], yt=["the", "cat", "sat"], fmt="{:.0f}", cmap="Greens", fs=10, vmin=0, vmax=1)
    axs[0].set_title("one-hot (3 x 6)", fontsize=11, fontweight="bold")
    axs[1].axis("off"); axs[1].text(0.5, 0.5, "x\n\n(3x6)(6x4)\n= (3x4)\n\n행 선택과 같은 결과", ha="center", va="center", fontsize=11)
    heatmap(axs[2], E, xt=["d0", "d1", "d2", "d3"], yt=[f"{i} {v}" for i, v in enumerate(vocab)], fmt="{:.1f}", cmap="Oranges", fs=10, vmin=-0.2, vmax=1.2)
    for i in ids:
        from matplotlib.patches import Rectangle
        axs[2].add_patch(Rectangle((-0.5, i - 0.5), 4, 1, fill=False, ec=C["acc"], lw=2.5))
    axs[2].set_title("임베딩 표 E (V=6 x d=4); 빨간 테두리 = 뽑힌 행", fontsize=11, fontweight="bold")
    return fig


@register("10_diag_a_embed_geometry")
def _():
    plt = setup_mpl()
    pts = {"cat": (0.9, 0.8), "dog": (0.8, 0.9), "mat": (0.7, -0.2), "sat": (0.0, 0.3), "the": (0.5, 0.1)}
    # first two coords only (for display)
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.6))
    ax = axs[0]
    for k, (x, y) in pts.items():
        ax.annotate("", (x, y), (0, 0), arrowprops=dict(arrowstyle="->", lw=2, color=C["acc"] if k in ("cat", "dog") else C["blue"]))
        ax.text(x + 0.02, y + 0.03, k, fontsize=11)
    ax.set_xlim(-0.2, 1.1); ax.set_ylim(-0.4, 1.1); ax.axhline(0, color="k", lw=0.5); ax.axvline(0, color="k", lw=0.5)
    ax.set_title("임베딩의 앞 두 차원만 그린 화살표 (실제는 4차원)", fontsize=11, fontweight="bold", loc="left")
    ax.set_aspect("equal")
    ax = axs[1]
    M = np.array([[1, 0.987, 0.366, 0.232], [0.987, 1, 0.361, 0.0], [0.366, 0.361, 1, 0.0], [0.232, 0.0, 0.0, 1]])
    names = ["cat", "dog", "mat", "sat"]
    E = np.array([[0.9, 0.8, 0.1, 0.0], [0.8, 0.9, 0.2, 0.1], [0.7, -0.2, 0.1, 0.8], [0.0, 0.3, 0.9, 0.7]])
    n = E / np.linalg.norm(E, axis=1, keepdims=True)
    M = n @ n.T
    heatmap(ax, M, xt=names, yt=names, fmt="{:.2f}", cmap="Blues", fs=10, vmin=0, vmax=1)
    ax.set_title("코사인 유사도: cat-dog 0.99 (비슷), cat-sat 0.23 (다름)", fontsize=11, fontweight="bold", loc="left")
    return fig


@register("10_diag_a_seq_matrix")
def _():
    fig, ax = new_ax(13, 6.8, (0, 130), (0, 68), "LLM의 입력은 L x d 행렬: 문장은 L개의 행, 나중에 시각 토큰도 같은 행렬에 들어간다")
    # left: text only
    text(ax, 2, 63, "(a) 글만: 'the cat sat' (L=3 + <bos>)", fs=10, bold=True)
    rows = [("<bos>", C["gray"]), ("the", C["txt"]), ("cat", C["txt"]), ("sat", C["txt"])]
    for i, (r, c) in enumerate(rows):
        box(ax, 2, 50 - i * 8, 10, 6.5, r, fc=c, fs=9)
        box(ax, 14, 50 - i * 8, 38, 6.5, "d = 4096 개의 실수 (토이: d=4)", fc="#fff6e0", fs=8.5)
    text(ax, 2, 14, "모양: (L, d) = (4, 4096).  LLM은 이 행렬만 본다:\n글자도 '행의 숫자'로 바뀐 뒤에야 계산된다.", fs=9.5)
    # right: with visual
    text(ax, 68, 63, "(b) 이 장 뒤쪽(기초 6, 3절)의 모양: 시각 토큰이 같은 행렬에", fs=10, bold=True)
    rows2 = [("<bos>", C["gray"], "임베딩 표 행"), ("v1", C["vis"], "connector 출력"), ("v2", C["vis"], "connector 출력"), ("...", C["vis"], "N개"),
             ("vN", C["vis"], "connector 출력"), ("이 사진", C["txt"], "임베딩 표 행"), ("뭐야?", C["txt"], "임베딩 표 행")]
    for i, (r, c, s) in enumerate(rows2):
        box(ax, 68, 55 - i * 7.2, 10, 5.8, r, fc=c, fs=9)
        box(ax, 80, 55 - i * 7.2, 30, 5.8, "d = 4096 개의 실수", fc="#fff6e0", fs=8.5)
        text(ax, 112, 55 - i * 7.2 + 2.9, s, fs=8, color=C["gray"])
    text(ax, 68, 2, "한 줄: LLM 입장에서 시각 토큰은 'd차원 벡터 한 줄'일 뿐이다.\n전체 모양 (1 + N + 질문 길이, d). 그래서 연결 방법은 기초 6에서 다룬다.", fs=9.5)
    return fig


# ---------------------------------------------------------------- next token


@register("10_diag_a_next_token")
def _():
    fig, ax = new_ax(13, 7.0, (0, 130), (0, 70), "다음 토큰 예측: 입력을 한 칸 밀면 정답 라벨이 공짜로 생긴다 (자기지도)")
    seq = ["<bos>", "the", "cat", "sat", "<eos>"]
    inp = seq[:-1]
    tgt = seq[1:]
    ptrue = [0.20, 0.10, 0.50, 0.40]
    text(ax, 2, 66, "원문 토큰 열", fs=10, bold=True)
    token_row(ax, 28, 63, seq, [C["gray"], C["txt"], C["txt"], C["txt"], C["gray"]], w=14, h=5, gap=0.8, fs=10)
    text(ax, 2, 52, "입력 (앞 4개)", fs=10, bold=True)
    token_row(ax, 28, 49, inp, [C["img"]] * 4, w=14, h=5, gap=0.8, fs=10)
    text(ax, 2, 40, "정답 (한 칸 밀림)", fs=10, bold=True)
    token_row(ax, 28, 37, tgt, [C["vis"]] * 4, w=14, h=5, gap=0.8, fs=10)
    text(ax, 2, 28, "모델이 정답에 준 확률", fs=10, bold=True)
    for i, p in enumerate(ptrue):
        x = 28 + i * 14.8
        box(ax, x, 25, 14, 5, f"p = {p:.2f}", fc="#fff6e0", fs=10)
        box(ax, x, 17, 14, 5, f"-ln p = {-math.log(p):.3f}", fc="#ffe0e0", fs=10)
    text(ax, 2, 19.5, "위치별 손실", fs=10, bold=True)
    text(ax, 2, 10, "평균 손실 = (1.609 + 2.303 + 0.693 + 0.916) / 4 = 1.380,  perplexity = exp(1.380) = 3.98", fs=11, bold=True, color=C["acc"])
    text(ax, 2, 4.5, "위치 1(<bos>)에서 'the', 위치 2('the')에서 'cat' ... 를 맞히게 한다. 각 위치는 자기보다 앞의 토큰만 본다(causal mask, 기초 3절).", fs=9.5)
    return fig


@register("10_diag_a_temperature")
def _():
    plt = setup_mpl()
    z = np.array([3.0, 1.0, 0.5, 0.2, -1.0, 0.0])
    toks = ["mat", "dog", "sat", "cat", "the", "."]
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.8), sharey=True)
    for ax, T in zip(axs, [0.5, 1.0, 2.0, 0.1]):
        e = np.exp((z - z.max()) / T); p = e / e.sum()
        ax.bar(toks, p, color=["#d62728"] + ["#6baed6"] * 5, ec="k")
        for i, v in enumerate(p): ax.text(i, v + 0.02, f"{v:.3f}" if v >= 0.0005 else "0.000", ha="center", fontsize=8)
        ax.set_title(f"T = {T}", fontsize=11, fontweight="bold"); ax.set_ylim(0, 1.12)
        ax.spines[["top", "right"]].set_visible(False)
    axs[0].set_ylabel("확률")
    fig.suptitle("온도(temperature): logit [3.0, 1.0, 0.5, 0.2, -1.0, 0.0]을 T로 나눈 뒤 softmax. T가 낮으면 뾰족, 높으면 평평", fontsize=11, fontweight="bold", x=0.01, y=1.08, ha="left")
    return fig
