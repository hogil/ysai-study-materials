#!/usr/bin/env python
"""Chapter 10 figures, chunk N (written by the coordinator): unified understanding + generation (section 6).
Run via tools/v4_ch10_figs.py --only 10_diag_n_ . Python: `python -P`."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # noqa: F401,F403
import numpy as np


@register("10_diag_n_transfusion_mask")
def _():
    plt = setup_mpl()
    from matplotlib.patches import Rectangle
    toks = ["A", "B", "BOI", "p1", "p2", "p3", "EOI", "C", "D"]
    kind = ["t", "t", "t", "i", "i", "i", "t", "t", "t"]
    n = len(toks)
    M = np.tril(np.ones((n, n), bool))
    for i in range(n):
        for j in range(n):
            if kind[i] == "i" and kind[j] == "i":
                M[i, j] = True           # bidirectional inside the image
    causal = np.tril(np.ones((n, n), bool))
    fig, axs = plt.subplots(1, 2, figsize=(13.5, 5.8))
    for a, mat, ttl in [(axs[0], causal, f"(a) 순수 causal (글처럼 이미지도): 허용 {causal.sum()}칸"),
                        (axs[1], M, f"(b) Transfusion: 이미지 패치끼리 양방향: 허용 {M.sum()}칸")]:
        for i in range(n):
            for j in range(n):
                col = "#8fd18f" if mat[i, j] else "#f2f2f2"
                if mat[i, j] and not causal[i, j]:
                    col = "#f5a65b"
                a.add_patch(Rectangle((j, i), 1, 1, fc=col, ec="#999", lw=0.6))
        a.set_xlim(0, n); a.set_ylim(n, 0); a.set_aspect("equal")
        a.set_xticks(np.arange(n) + 0.5); a.set_xticklabels(toks, fontsize=9)
        a.set_yticks(np.arange(n) + 0.5); a.set_yticklabels(toks, fontsize=9)
        a.xaxis.tick_top()
        a.set_title(ttl, fontsize=10.5, fontweight="bold", pad=26, loc="left")
    fig.text(0.5, 0.01, "행 = 보는 쪽(질의), 열 = 보이는 쪽(키). 주황 = causal에서는 막히지만 이미지 내부라서 새로 열린 칸(p1, p2, p3끼리 3 x 3 중 위 삼각 3칸). "
             "글 C, D는 이미지 패치를 볼 수 있고 패치들은 앞의 글 A, B, BOI를 본다.", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    print("transfusion mask", int(causal.sum()), int(M.sum()))
    return fig


@register("10_diag_n_vq_toy")
def _():
    plt = setup_mpl()
    code = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    patches = np.array([[0.9, 0.1], [0.2, 0.8], [0.6, 0.6], [0.45, 0.05]])
    d = np.linalg.norm(patches[:, None, :] - code[None, :, :], axis=2)
    idx = d.argmin(axis=1)
    rec = code[idx]
    err = np.linalg.norm(patches - rec, axis=1)
    fig, axs = plt.subplots(1, 2, figsize=(13, 5))
    a = axs[0]
    for k, c in enumerate(code):
        a.scatter(*c, marker="s", s=260, color="#fd8d3c", zorder=2)
        a.text(c[0] + 0.04, c[1] + 0.05, f"코드 {k}", fontsize=9)
    for i, (p, r) in enumerate(zip(patches, rec)):
        a.scatter(*p, s=110, color="#1f77b4", zorder=3)
        a.text(p[0] + 0.03, p[1] - 0.08, f"패치{i}", fontsize=9, color="#1f77b4")
        a.annotate("", xy=r, xytext=p, arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.6))
    a.set_xlim(-0.2, 1.3); a.set_ylim(-0.2, 1.3); a.grid(alpha=0.3)
    a.set_title("(a) VQ: 각 패치 벡터를 가장 가까운 코드북 항목으로 바꾼다 (코드북 4개, 2차원 토이)", fontsize=10, fontweight="bold")
    b = axs[1]
    b.axis("off")
    lines = ["패치  원래 벡터      가장 가까운 코드   복원 벡터     오차"]
    for i in range(4):
        lines.append(f"{i}     ({patches[i,0]:.2f}, {patches[i,1]:.2f})     코드 {idx[i]}            ({rec[i,0]:.0f}, {rec[i,1]:.0f})        {err[i]:.3f}")
    lines += ["", "정수 토큰 열 = " + str(idx.tolist()) + "  (LLM은 이 정수만 본다)", "",
              "Chameleon 규모의 산수 (일, 논문 수치):",
              "  코드북 8,192개 -> 토큰 하나 = log2(8192) = 13비트",
              "  512 x 512 이미지 -> 1,024토큰 -> 13 x 1,024 = 13,312비트",
              "  원본 512 x 512 x 3 x 8비트 = 6,291,456비트",
              "  비율 = 6,291,456 / 13,312 = 약 473배 압축 (손실 압축)"]
    b.text(0, 1, "\n".join(lines), fontsize=9.5, va="top", family="Malgun Gothic")
    fig.tight_layout()
    print("vq", idx.tolist(), np.round(err, 3).tolist(), 6291456 / 13312)
    return fig


@register("10_diag_n_unified_compare")
def _():
    fig, ax = new_ax(15, 8.4, (0, 150), (0, 84), "이해와 생성을 한 모델로: 네 모델이 통일한 것과 분리한 것 (일: 직접 그린 도식)")
    cols = [("Chameleon\n(early fusion)", 2), ("Transfusion", 39), ("Janus", 76), ("BAGEL (MoT)", 113)]
    for name, x in cols:
        box(ax, x, 74, 34, 7, name, fc="#eeeeee", fs=10, bold=True)
    # Chameleon
    box(ax, 2, 6, 34, 10, "이미지 -> VQ 토크나이저\n-> 정수 토큰 (어휘 65,536 공유)", fc=C["img"], fs=8.5)
    box(ax, 2, 24, 34, 28, "하나의 Transformer\n(모든 가중치 공유)\n손실: 다음 토큰 하나 (글, 이미지 모두)", fc=C["llm"], fs=9)
    box(ax, 2, 58, 34, 10, "출력: 글 토큰 또는 이미지 토큰\n(VQ 디코더로 복원)", fc=C["act"], fs=8.5)
    # Transfusion
    box(ax, 39, 6, 34, 10, "이미지 -> VAE 잠재 -> 패치(연속)\n글은 토큰", fc=C["img"], fs=8.5)
    box(ax, 39, 24, 34, 28, "하나의 Transformer\n글: causal, 이미지 안: 양방향\n손실: LM + 5 x diffusion(MSE)", fc=C["llm"], fs=9)
    box(ax, 39, 58, 34, 10, "출력: 글 토큰 또는\n노이즈 제거된 패치 (연속)", fc=C["act"], fs=8.5)
    # Janus
    box(ax, 76, 6, 15, 10, "이해용\nSigLIP", fc=C["vis"], fs=8.5)
    box(ax, 94, 6, 16, 10, "생성용\nVQ 토크나이저", fc=C["img"], fs=8)
    box(ax, 76, 24, 34, 28, "하나의 LLM (공유)\n두 갈래 입력(눈 둘), 출력 헤드도 둘\n손실: 글 CE + 이미지 토큰 CE", fc=C["llm"], fs=9)
    box(ax, 76, 58, 34, 10, "출력: 글 헤드 / 이미지 헤드", fc=C["act"], fs=8.5)
    # BAGEL
    box(ax, 113, 6, 34, 10, "이해: SigLIP2 / 생성: FLUX VAE\n(연속 특징 두 종류)", fc=C["img"], fs=8)
    box(ax, 113, 24, 16, 28, "이해 전문가\n(글, ViT 토큰)\n자기 FFN, QKV", fc="#d9e8fb", fs=8.5)
    box(ax, 131, 24, 16, 28, "생성 전문가\n(VAE 토큰)\n자기 FFN, QKV", fc="#fde0dc", fs=8.5)
    box(ax, 113, 52.5, 34, 4.5, "공유 self-attention (모든 토큰이 서로 봄)", fc="#fff2cc", fs=8, lw=1.4)
    box(ax, 113, 58, 34, 10, "출력: 글(CE) / 잠재(MSE, flow)", fc=C["act"], fs=8.5)
    for _, x in cols:
        arrow(ax, (x + 17, 16.3), (x + 17, 23.7))
        arrow(ax, (x + 17, 52.3 if x < 113 else 57.7), (x + 17, 57.7))
    text(ax, 2, 71.5, "", fs=8)
    text(ax, 2, 1.6, "통일: 글과 이미지를 한 줄로 처리   |   분리: 이미지를 어떻게 표현하고(이산/연속), 어떤 손실을 쓰고, 가중치를 어디까지 공유하는가", fs=9)
    return fig
