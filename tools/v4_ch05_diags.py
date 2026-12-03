#!/usr/bin/env python
"""Chapter 05 (World models, Week 7 part 1): self-made matplotlib diagrams for textbook v4.

Usage: python -P tools/v4_ch05_diags.py [all|<name> ...]
Writes Multimodal/textbook_v4/figures/05_diag_<name>.png (never overwrites unless CH05_FORCE=1).
All numbers drawn here are either read from the slides/papers (noted in the chapter) or computed in this file.
"""
import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
FORCE = bool(os.environ.get("CH05_FORCE"))

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

BLUE, GREEN, YELLOW, RED = "#a9c6dd", "#b6d7a8", "#f9d46b", "#e08a8a"
PURPLE, GRAY, ORANGE, DARK = "#cdb8e0", "#dddddd", "#f4b183", "#333333"
LBLUE, LGREEN, LORANGE = "#dbe8f3", "#e3f0dc", "#fbe3d0"


def save(fig, name, dpi=130):
    p = os.path.join(FIG, "05_diag_" + name + ".png")
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        plt.close(fig)
        return
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name, os.path.getsize(p) // 1024, "KB")


def box(ax, x, y, w, h, text, fc=GRAY, ec=DARK, fs=10, lw=1.2, style="round,pad=0.02,rounding_size=0.08", ls="-", tc=DARK, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=style, fc=fc, ec=ec, lw=lw, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal")


def arrow(ax, p, q, color=DARK, lw=1.5, style="-|>", ms=14, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, lw=lw, color=color, ls=ls, connectionstyle=f"arc3,rad={rad}"))


def blank(ax, xl, yl):
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.axis("off")


# ---------------------------------------------------------------- 1 flow matching toy
def fm_toy():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.0), gridspec_kw={"width_ratios": [1.05, 1]})
    ax = axs[0]
    x0, x1 = np.array([0.0, 0.0]), np.array([4.0, 2.0])
    ax.plot([x0[0], x1[0]], [x0[1], x1[1]], color="#4a86c5", lw=2.5, zorder=1)
    for t in (0.25, 0.5, 0.75):
        xt = (1 - t) * x0 + t * x1
        ax.scatter(*xt, s=70, color=ORANGE, ec=DARK, zorder=3)
        ax.text(xt[0] + 0.12, xt[1] - 0.42, f"t={t}: x_t=({xt[0]:.0f}, {xt[1]:.1f})", fontsize=9, ha="left")
        ax.annotate("", xy=xt + np.array([0.0, 0.0]) + np.array([0.55, 0.27]), xytext=xt, arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.6))
    ax.scatter(*x0, s=120, color=GRAY, ec=DARK, zorder=3)
    ax.scatter(*x1, s=120, color=GREEN, ec=DARK, zorder=3)
    ax.text(0.05, -0.55, "x0 = (0, 0) (잡음 쪽 점)", fontsize=9.5, ha="left")
    ax.text(3.95, 2.3, "x1 = (4, 2) (데이터 쪽 점)", fontsize=9.5, ha="right")
    ax.text(-0.5, 3.35, "빨간 화살표 = 정답 속도 u = x1 - x0 = (4, 2)\n(어느 t에서나 같은 벡터, 길이는 보기 좋게 줄여 그림)", fontsize=9.5, color="#c0392b", ha="left", va="top")
    ax.set_xlim(-0.6, 4.6)
    ax.set_ylim(-0.8, 3.4)
    ax.set_title("학습 샘플 하나: 직선 위의 점과 정답 속도", fontsize=11)
    ax.set_xticks([])
    ax.set_yticks([])
    ax = axs[1]
    blank(ax, (0, 10), (0, 7.6))
    ax.set_title("샘플링: 속도를 따라 4걸음 걷기 (오일러, 스텝 0.25)", fontsize=11)
    rows = [("k", "t", "현재 위치 x", "속도 u", "x + 0.25*u")]
    pos = np.array([0.0, 0.0])
    u = np.array([4.0, 2.0])
    for k in range(4):
        nxt = pos + 0.25 * u
        rows.append((str(k), f"{0.25 * k:.2f}", f"({pos[0]:.0f}, {pos[1]:.1f})", "(4, 2)", f"({nxt[0]:.0f}, {nxt[1]:.1f})"))
        pos = nxt
    xs = [0.3, 1.6, 3.2, 5.6, 7.4]
    for r, row in enumerate(rows):
        y = 6.6 - r * 1.1
        for c, v in enumerate(row):
            ax.text(xs[c], y, v, fontsize=10.5, fontweight="bold" if r == 0 else "normal", va="center")
        ax.plot([0.1, 9.9], [y - 0.55, y - 0.55], color="#bbbbbb", lw=0.8)
    ax.text(0.3, 0.55, "마지막 위치 (4, 2) = x1. 속도가 정확하면 잡음 점이 정확히 데이터 점에 도착한다.\n실제 신경망의 속도는 근사라서 스텝 수가 적으면 오차가 남는다. (일: 직접 계산)", fontsize=9.5, va="center")
    save(fig, "fm_toy")


# ---------------------------------------------------------------- 2 ladder
def ladder():
    fig, ax = plt.subplots(figsize=(12.5, 4.8))
    blank(ax, (0, 12.5), (0, 5.2))
    cols = [
        ("이미지 모델", "월드의 한 순간 (스냅샷)", "텍스트 등", "이미지 1장", LBLUE),
        ("비디오 모델", "월드의 촬영본: 시간표까지 붙은\n 일어남직한 사건", "텍스트, 카메라,\n포즈, 참조 이미지", "비디오 (한 통)", LGREEN),
        ("월드 모델 (이 수업의 정의)", "사용자가 개입하면 월드가\n어떻게 변하는지", "텍스트 + 액션\n(방향키, 시점 이동 ...)", "액션에 반응하는 비디오\n(고리가 닫힘)", LORANGE),
    ]
    for i, (name, what, inp, out, col) in enumerate(cols):
        x = 0.3 + i * 4.1
        box(ax, x, 3.9, 3.8, 0.9, name, fc=col, fs=12.5, bold=True)
        ax.text(x + 1.9, 3.35, "무엇을 모델링하나", fontsize=9, ha="center", color="#666666")
        box(ax, x, 2.45, 3.8, 0.85, what, fc="white", fs=9.5)
        ax.text(x + 1.9, 2.0, "입력", fontsize=9, ha="center", color="#666666")
        box(ax, x, 1.15, 3.8, 0.8, inp, fc="white", fs=9.5)
        arrow(ax, (x + 1.9, 1.1), (x + 1.9, 0.75))
        box(ax, x, 0.0, 3.8, 0.7, out, fc=col, fs=9.5)
    arrow(ax, (4.1, 4.35), (4.4, 4.35), lw=2)
    arrow(ax, (8.2, 4.35), (8.5, 4.35), lw=2)
    ax.text(6.25, 5.0, "사다리를 한 칸 오를 때마다 '모델링하는 대상'이 넓어진다 (강의 06:06-09:45의 논법, 도식은 필자 정리)", fontsize=10.5, ha="center")
    save(fig, "ladder")


# ---------------------------------------------------------------- 3 open vs closed loop
def open_closed():
    fig, axs = plt.subplots(2, 1, figsize=(12.5, 7.2))
    ax = axs[0]
    blank(ax, (0, 13), (0, 3.4))
    ax.set_title("open loop: 조건을 미리 다 주고, 결과가 한 번에 나온다", fontsize=12, loc="left")
    box(ax, 0.2, 1.0, 3.0, 1.4, "조건 묶음\n텍스트 + a1 a2 a3 a4 a5\n(전부 사전에 결정)", fc=GRAY, fs=9.5)
    arrow(ax, (3.3, 1.7), (4.2, 1.7))
    box(ax, 4.3, 1.0, 2.0, 1.4, "모델\n(호출 1번)", fc="white", fs=10.5, bold=True)
    arrow(ax, (6.4, 1.7), (7.3, 1.7))
    for i in range(5):
        box(ax, 7.4 + i * 1.0, 1.15, 0.85, 1.1, f"x{i + 1}", fc=LGREEN, fs=10.5)
    ax.text(12.9, 0.45, "프레임 5장이 동시에 나온다", fontsize=9.5, va="center", ha="right")
    ax.text(0.2, 0.45, "출력이 입력으로 돌아가는 화살표가 없다 (사용자는 끝난 뒤에 본다)", fontsize=9.5, color="#555555")
    ax = axs[1]
    blank(ax, (0, 13), (0, 4.3))
    ax.set_title("closed loop: 방금 나온 프레임을 보고 다음 액션을 고른다", fontsize=12, loc="left", color="#b03a0a")
    box(ax, 0.3, 2.4, 2.0, 1.3, "모델", fc="white", fs=11, bold=True)
    xs = [3.3, 6.0, 8.7]
    for i, x in enumerate(xs):
        box(ax, x, 2.45, 1.8, 1.2, f"frame t+{i}" if i else "frame t", fc=LORANGE, fs=10)
    arrow(ax, (2.4, 3.05), (3.25, 3.05), color="#b03a0a")
    arrow(ax, (5.2, 3.05), (5.95, 3.05), color="#b03a0a")
    arrow(ax, (7.9, 3.05), (8.65, 3.05), color="#b03a0a")
    for i, x in enumerate(xs[:2]):
        box(ax, x - 0.1, 0.55, 2.0, 0.9, f"액션 a_t{'' if i == 0 else '+1'}\n(사용자가 반응)", fc=LBLUE, ec="#2c5f8a", fs=9)
        arrow(ax, (x + 0.9, 2.4), (x + 0.9, 1.5), color="#2c5f8a")
        arrow(ax, (x - 0.15, 1.0), (1.3, 1.0) if i == 0 else (x - 0.9, 1.0), color="#2c5f8a")
    arrow(ax, (1.3, 1.05), (1.3, 2.35), color="#2c5f8a")
    ax.text(12.9, 3.05, "다음 조건은\n방금 나온 프레임에\n달려 있다", fontsize=9.5, va="center", ha="right", color="#b03a0a")
    ax.text(0.3, 0.1, "(슬라이드 p11 구조를 시간순으로 펼친 도식. 한 바퀴마다 모델 호출 1번)  일: 직접 그린 도식", fontsize=8.5, color="#666666")
    save(fig, "open_closed")


# ---------------------------------------------------------------- 4 attention masks
def attn_masks():
    n = 5
    full = np.ones((n, n))
    causal = np.tril(np.ones((n, n)))
    fig, axs = plt.subplots(1, 2, figsize=(10.6, 4.9))
    for ax, M, title, cnt in zip(axs, (full, causal), ("full(양방향) attention", "causal attention"), (25, 15)):
        ax.imshow(M, cmap="Blues", vmin=0, vmax=1.6)
        for i in range(n):
            for j in range(n):
                ax.text(j, i, "O" if M[i, j] else "X", ha="center", va="center", fontsize=13, color="#08306b" if M[i, j] else "#bb3333")
        ax.set_xticks(range(n))
        ax.set_xticklabels([f"{j + 1}" for j in range(n)])
        ax.set_yticks(range(n))
        ax.set_yticklabels([f"프레임 {i + 1}" for i in range(n)])
        ax.xaxis.tick_top()
        ax.set_xlabel("보이는 쪽(열) 프레임 번호", fontsize=10)
        ax.xaxis.set_label_position("top")
        ax.set_title(f"{title}: 볼 수 있는 쌍 {cnt}개", fontsize=11.5, y=-0.12)
    fig.suptitle("행 = 지금 만드는 프레임(질문하는 쪽), 열 = 그 프레임이 참고할 수 있는 프레임. O 보임, X 가림", fontsize=10.5, y=1.0)
    save(fig, "attn_masks")


# ---------------------------------------------------------------- 5 softmax renormalization
def softmax_renorm():
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
    ax = axs[0]
    raw = np.array([0.20, 0.16])
    ren = raw / raw.sum()
    ax.bar([0, 1], raw, color=BLUE, ec=DARK, width=0.55)
    ax.bar([2.6, 3.6], ren, color=ORANGE, ec=DARK, width=0.55)
    for x, v in zip([0, 1, 2.6, 3.6], list(raw) + list(ren)):
        ax.text(x, v + 0.01, f"{v:.3f}" if v > 0.3 else f"{v:.2f}", ha="center", fontsize=10)
    ax.set_xticks([0, 1, 2.6, 3.6])
    ax.set_xticklabels(["Your", "journey", "Your", "journey"], fontsize=9.5)
    ax.set_title("'journey' 행: 미래 칸 지운 뒤 다시 합 1로\n0.20/0.36=0.556, 0.16/0.36=0.444", fontsize=10)
    ax.set_ylim(0, 0.68)
    ax = axs[1]
    scores = np.array([2.0, 1.0, 0.5])
    sm = np.exp(scores) / np.exp(scores).sum()
    sm2 = np.exp(scores[:2]) / np.exp(scores[:2]).sum()
    ax.bar([0, 1, 2], sm, color=BLUE, ec=DARK, width=0.55)
    ax.bar([3.6, 4.6, 5.6], list(sm2) + [0], color=ORANGE, ec=DARK, width=0.55)
    for x, v in zip([0, 1, 2, 3.6, 4.6, 5.6], list(sm) + list(sm2) + [0]):
        ax.text(x, v + 0.015, f"{v:.3f}", ha="center", fontsize=9.5)
    ax.set_xticks([0, 1, 2, 3.6, 4.6, 5.6])
    ax.set_xticklabels(["a", "b", "c(미래)", "a", "b", "c(가림)"], fontsize=9)
    ax.set_title("점수 [2.0, 1.0, 0.5]: softmax 전에 c를 -inf로\n(0.629, 0.231, 0.140) -> (0.731, 0.269, 0)", fontsize=10)
    ax.set_ylim(0, 0.85)
    ax = axs[2]
    blank(ax, (0, 10), (0, 8))
    lines = ["마스킹의 두 방법 (결과 동일)", "", "(1) softmax 전에 미래 칸 점수를 -inf로\n    -> exp(-inf)=0, 나머지는 자동으로 합 1", "", "(2) softmax 후 미래 칸을 0으로 하고\n    남은 칸을 합으로 나눠 다시 합 1", "", "검산: 0.629 / (0.629+0.231) = 0.731"]
    for i, l in enumerate(lines):
        ax.text(0.2, 7.4 - i * 1.05, l, fontsize=10, va="top", fontweight="bold" if i == 0 else "normal")
    save(fig, "softmax_renorm")


# ---------------------------------------------------------------- 6 attention cost vs length
def attn_cost():
    N = np.arange(1, 601)
    full = N**2
    causal = N * (N + 1) // 2
    win = np.array([sum(min(i, 8) for i in range(1, n + 1)) for n in N])
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.5))
    for ax, logy in zip(axs, (False, True)):
        ax.plot(N, full, label="full: N^2", color="#c0392b", lw=2)
        ax.plot(N, causal, label="causal(전체 과거): N(N+1)/2", color="#2c5f8a", lw=2)
        ax.plot(N, win, label="causal + 최근 8프레임 창: 8N-28", color="#2e8b57", lw=2)
        if logy:
            ax.set_yscale("log")
        ax.set_xlabel("프레임 수 N (프레임당 토큰 1개로 단순화)")
        ax.set_ylabel("볼 수 있는 (질문, 대상) 쌍의 수")
        ax.grid(alpha=0.3)
    axs[0].legend(fontsize=9, loc="upper left")
    axs[0].set_title("선형 눈금: N=600에서 360,000 / 180,300 / 4,772", fontsize=10.5)
    axs[1].set_title("로그 눈금: 창이 있으면 길이에 선형으로 증가", fontsize=10.5)
    axs[0].annotate("360,000", (600, 360000), textcoords="offset points", xytext=(-52, -2), fontsize=9)
    axs[0].annotate("180,300", (600, 180300), textcoords="offset points", xytext=(-52, 6), fontsize=9)
    axs[0].annotate("4,772", (600, 4772), textcoords="offset points", xytext=(-40, 10), fontsize=9)
    save(fig, "attn_cost")


# ---------------------------------------------------------------- 7 frame budget
def frame_budget():
    steps = [1, 2, 4, 8, 20, 50]
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    x = np.arange(len(steps))
    b16 = [62.5 / s for s in steps]
    b25 = [40.0 / s for s in steps]
    ax.bar(x - 0.2, b16, width=0.4, color=BLUE, ec=DARK, label="16 fps (프레임당 62.5 ms)")
    ax.bar(x + 0.2, b25, width=0.4, color=ORANGE, ec=DARK, label="25 fps (프레임당 40 ms)")
    for i in range(len(steps)):
        ax.text(x[i] - 0.2, b16[i] + 1, f"{b16[i]:.1f}", ha="center", fontsize=9)
        ax.text(x[i] + 0.2, b25[i] + 1, f"{b25[i]:.1f}", ha="center", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{s}스텝" for s in steps])
    ax.set_ylabel("디노이징 1스텝에 쓸 수 있는 시간 (ms)")
    ax.set_title("프레임 1장을 s번의 스텝으로 만들 때 스텝당 시간 예산 (인코딩/디코딩 시간은 무시한 단순 계산)", fontsize=10.5)
    ax.legend(fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "frame_budget")


# ---------------------------------------------------------------- 8 training vs sampling condition
def train_vs_sample():
    fig, axs = plt.subplots(2, 1, figsize=(12.5, 6.6))
    for ax, title, tag in zip(axs, ("학습: 조건으로 들어가는 앞 프레임은 데이터셋의 진짜 프레임", "샘플링: 조건으로 들어가는 앞 프레임은 모델이 방금 만든 프레임"), ("train", "sample")):
        blank(ax, (0, 13), (0, 3.2))
        ax.set_title(title, fontsize=12, loc="left", color="#2c5f8a" if tag == "train" else "#b03a0a")
        for i in range(4):
            x = 0.5 + i * 3.1
            fc = LGREEN if tag == "train" else LORANGE
            label = f"진짜 x{i + 1}" if tag == "train" else (f"입력 x1(처음)" if i == 0 else f"생성 x̂{i + 1}")
            box(ax, x, 1.7, 2.0, 0.95, label, fc=fc, fs=10.5)
            if i > 0:
                arrow(ax, (x - 1.1, 2.17), (x - 0.05, 2.17), color="#2c5f8a" if tag == "train" else "#b03a0a")
        if tag == "train":
            ax.text(0.5, 1.05, "x3를 만들 때 조건 = 진짜 x1, x2 (모델이 이런 입력만 보고 배운다)", fontsize=10)
            ax.text(0.5, 0.45, "학습 때 한 번도 보지 못한 입력 유형: '모델이 만든 프레임'", fontsize=10, color="#555555")
        else:
            ax.text(0.5, 1.05, "x̂3를 만들 때 조건 = 생성된 x̂1, x̂2 (진짜와 조금 다르다)", fontsize=10)
            ax.text(0.5, 0.45, "조금 다른 입력 -> 조금 틀린 출력 -> 그것이 다시 입력 ... 오차가 눈덩이처럼 쌓인다 (슬라이드 p17: Training condition != sampling condition)", fontsize=10, color="#b03a0a")
    save(fig, "train_vs_sample")


# ---------------------------------------------------------------- 9 error growth
def error_growth():
    t = np.arange(1, 101)
    e = 0.02 * 1.05 ** (t - 1)
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    ax.plot(t, e, color="#c0392b", lw=2.2)
    pts = [1, 10, 20, 50, 100]
    offs = {1: (4, 28), 10: (4, 46), 20: (4, 64), 50: (-6, 12), 100: (-6, 9)}
    for p in pts:
        v = 0.02 * 1.05 ** (p - 1)
        ax.scatter(p, v, color=DARK, zorder=3)
        ax.annotate(f"t={p}: {v:.3f}" if v < 1 else f"t={p}: {v:.2f}", (p, v), textcoords="offset points", xytext=offs[p], fontsize=9.5, ha="right" if p > 60 else "left", arrowprops=dict(arrowstyle="-", color="#888888", lw=0.7) if p <= 20 else None)
    ax.set_xlabel("프레임 번호 t")
    ax.set_ylabel("조건 오차 e_t")
    ax.set_title("오차 누적 가상 모형 e_t = 0.02 x 1.05^(t-1)  (설명용 모형, 실제 모델의 측정값이 아님)", fontsize=10.5)
    ax.grid(alpha=0.3)
    save(fig, "error_growth")


# ---------------------------------------------------------------- 10 kv cache
def kv_cache():
    fig, ax = plt.subplots(figsize=(10, 4.4))
    steps = np.arange(1, 6)
    no_cache = steps
    cache = np.ones(5)
    ax.bar(steps - 0.2, no_cache, width=0.4, color=ORANGE, ec=DARK, label="캐시 없음: 매번 과거 전체 재계산 (합 15)")
    ax.bar(steps + 0.2, cache, width=0.4, color=GREEN, ec=DARK, label="KV cache: 새 프레임분만 계산 (합 5)")
    for s in steps:
        ax.text(s - 0.2, s + 0.08, str(s), ha="center", fontsize=10)
        ax.text(s + 0.2, 1.08, "1", ha="center", fontsize=10)
    ax.set_xticks(steps)
    ax.set_xlabel("k번째 프레임을 만드는 단계")
    ax.set_ylabel("그 단계에서 새로 계산하는 프레임 분량")
    ax.set_ylim(0, 6.2)
    ax.legend(fontsize=9, loc="upper left")
    ax.set_title("5프레임을 하나씩 만들 때의 계산량 (프레임당 토큰 수는 같다고 둔 단순 계산, 일)", fontsize=10.5)
    save(fig, "kv_cache")


# ---------------------------------------------------------------- 11 memory window
def memory_window():
    fig, ax = plt.subplots(figsize=(12.5, 4.0))
    blank(ax, (-1, 50), (0, 6.4))
    n = 48
    for i in range(n):
        if i < 8:
            col, lab = LGREEN, ""
        elif i < 24:
            col, lab = BLUE, ""
        elif i < 40:
            col, lab = LORANGE, ""
        else:
            col, lab = GRAY, ""
        ax.add_patch(Rectangle((i, 3.6), 0.92, 1.0, fc=col, ec="#777777", lw=0.6))
    ax.text(4, 4.85, "프레임 0-7: 아래(잔디)", ha="center", fontsize=9.5)
    ax.text(16, 4.85, "8-23: 위(하늘)를 본다", ha="center", fontsize=9.5)
    ax.text(32, 4.85, "24-39: 다시 아래를 본다 -> 잔디가 보여야 한다", ha="center", fontsize=9.5)
    ax.add_patch(Rectangle((16, 2.75), 8, 0.6, fc="none", ec="#c0392b", lw=2.2))
    ax.text(20, 2.3, "프레임 24를 만들 때 모델이 볼 수 있는 창 = 최근 8프레임(16-23)\n(16 fps에서 0.5초)", ha="center", fontsize=9.5, color="#c0392b", va="top")
    ax.annotate("", xy=(4, 3.5), xytext=(4, 2.1), arrowprops=dict(arrowstyle="-|>", color="#2e8b57", lw=1.8))
    ax.text(4, 1.8, "잔디를 본 프레임은 창 밖\n-> 모델은 잔디를 기억하지 못한다", ha="center", fontsize=9.5, color="#2e8b57", va="top")
    ax.set_title("창이 8프레임(0.5초)인 자기회귀 모델이 '위를 봤다가 다시 아래를 보면' 생기는 일 (설명용 가정, 일)", fontsize=10.5)
    save(fig, "memory_window")


# ---------------------------------------------------------------- 12 cosmos token layout + mask
def cosmos_tokens():
    AR = ["l1", "l2", "l3", "l4", "EOS", "BOG"]
    DM = ["v1a", "v1b", "v1c", "v1d", "ṽ2a", "ṽ2b", "ṽ2c", "ṽ2d", "ṽ3a", "ṽ3b", "ṽ3c", "ṽ3d", "s̃1", "s̃2", "ã1", "ã2"]
    toks = AR + DM
    n = len(toks)
    M = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i < 6:
                M[i, j] = 1 if (j <= i) else 0
            else:
                M[i, j] = 1
    fig, axs = plt.subplots(1, 2, figsize=(14, 6.4), gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axs[0]
    blank(ax, (0, 10), (0, 12))
    ax.set_title("토큰 한 줄의 배치 (이미지->비디오 + 오디오 + 액션 예, 장난감 크기)", fontsize=10.5)
    cols = {"AR": LBLUE, "clean": LGREEN, "noisy": LORANGE, "aud": PURPLE, "act": "#d7ecd0"}
    items = [("언어 토큰 l1-l4", 4, cols["AR"]), ("EOS, BOG (특수)", 2, GRAY), ("깨끗한 조건 프레임 v1 (2x2)", 4, cols["clean"]), ("노이즈 낀 프레임 ṽ2, ṽ3 (2x2씩)", 8, cols["noisy"]), ("노이즈 낀 오디오 s̃", 2, cols["aud"]), ("노이즈 낀 액션 ã", 2, cols["act"])]
    y = 11.0
    for lab, cnt, col in items:
        for k in range(cnt):
            ax.add_patch(Rectangle((0.2 + k * 0.52, y - 0.55), 0.46, 0.5, fc=col, ec=DARK, lw=0.8))
        ax.text(0.2 + 8 * 0.52 + 0.1 if cnt < 8 else 0.2 + 8 * 0.52 + 0.1, y - 0.3, f"{lab} ({cnt}개)", fontsize=9, va="center")
        y -= 0.85
    ax.plot([0.1, 9.9], [5.85, 5.85], color="#999999", lw=0.8)
    ax.text(0.2, 5.45, "AR 부분군 = 앞 6개, 확산(DM) 부분군 = 뒤 16개, 합계 22개", fontsize=10, fontweight="bold")
    ax.text(0.2, 4.7, "규칙 (논문 2.2.1절)", fontsize=10, fontweight="bold")
    rules = ["1. AR 토큰이 DM 토큰보다 앞에 놓인다", "2. DM 안에서 모달리티마다 깨끗한 조건 토큰이 노이즈 토큰보다 앞", "3. 조건/노이즈 부분군 모두 비전, 오디오, 액션 순서"]
    for i, r in enumerate(rules):
        ax.text(0.3, 4.2 - i * 0.6, r, fontsize=9.3)
    ax.text(0.2, 2.2, "허용되는 (질문, 대상) 쌍", fontsize=10, fontweight="bold")
    ax.text(0.3, 1.6, f"AR 6개 x 자기 앞쪽(삼각형) = 6x7/2 = 21", fontsize=9.3)
    ax.text(0.3, 1.05, f"DM 16개 x 전체 22개 = 352", fontsize=9.3)
    ax.text(0.3, 0.5, f"합계 21 + 352 = 373 / 전체 22x22 = 484", fontsize=9.3)
    ax = axs[1]
    ax.imshow(M, cmap="Blues", vmin=0, vmax=1.6)
    ax.set_xticks(range(n))
    ax.set_xticklabels(toks, rotation=90, fontsize=8)
    ax.set_yticks(range(n))
    ax.set_yticklabels(toks, fontsize=8)
    ax.xaxis.tick_top()
    ax.axhline(5.5, color="#c0392b", lw=1.4)
    ax.axvline(5.5, color="#c0392b", lw=1.4)
    ax.text(2.5, 12.5, "AR 질문:\n자기 앞쪽만\n(causal)", ha="center", va="center", fontsize=9, color="#08306b")
    ax.text(15.5, 2.5, "AR 질문은 DM을\n절대 보지 않는다", ha="center", va="center", fontsize=9, color="#bb3333")
    ax.text(14.5, 17.5, "DM 질문: AR과 DM 전부 (full)", ha="center", va="center", fontsize=9.5, color="#08306b", bbox=dict(fc="white", ec="none", alpha=0.7))
    ax.set_title("행 = 질문(Q), 열 = 대상(K,V). 파랑 = 볼 수 있음 (슬라이드 p25 오른쪽 아래 식의 마스크)", fontsize=10, y=1.12)
    save(fig, "cosmos_tokens")


# ---------------------------------------------------------------- 13 cosmos dual-tower block
def cosmos_block():
    fig, ax = plt.subplots(figsize=(12.5, 7.4))
    blank(ax, (0, 12.5), (0, 8.2))
    ax.set_title("Cosmos 3 (Nano) 한 층의 데이터 흐름. 모양은 논문 표 2의 수치로 계산한 것 (도식은 필자)", fontsize=11)
    box(ax, 0.3, 7.0, 4.6, 0.7, "AR 토큰 (L_ar x 4096)", fc=LBLUE, fs=10)
    box(ax, 7.6, 7.0, 4.6, 0.7, "DM 토큰 (L_dm x 4096)", fc=LORANGE, fs=10)
    for x0, fc, nm in ((0.3, LBLUE, "Reasoner 탑"), (7.6, LORANGE, "Generator 탑")):
        box(ax, x0, 5.95, 4.6, 0.6, "LayerNorm (탑 전용 파라미터)", fc=fc, fs=9.5)
        box(ax, x0, 4.85, 4.6, 0.75, "Q/K/V 투영 (탑 전용)\nQ: 32 heads x 128, K,V: 8 heads x 128", fc=fc, fs=9)
        arrow(ax, (x0 + 2.3, 7.0), (x0 + 2.3, 6.55))
        arrow(ax, (x0 + 2.3, 5.95), (x0 + 2.3, 5.6))
        arrow(ax, (x0 + 2.3, 4.85), (6.25, 4.2), color="#555555")
    box(ax, 2.2, 3.2, 8.1, 1.0, "공유 attention 연산 (한 시퀀스 위에서)\nAR 질문 -> AR의 K,V만 (causal) | DM 질문 -> [K_AR; K_DM], [V_AR; V_DM] 전부 (full)", fc="#eeeeee", fs=9.5, bold=True)
    for x0, fc in ((0.3, LBLUE), (7.6, LORANGE)):
        arrow(ax, (6.25 + (-1.7 if x0 < 5 else 1.7), 3.2), (x0 + 2.3, 2.8), color="#555555")
        box(ax, x0, 2.1, 4.6, 0.7, "출력 투영 + 잔차 합 (탑 전용)", fc=fc, fs=9.5)
        arrow(ax, (x0 + 2.3, 2.1), (x0 + 2.3, 1.75))
        box(ax, x0, 0.9, 4.6, 0.8, "LayerNorm + MLP (탑 전용, 은닉 4096 -> 12,288 -> 4096)", fc=fc, fs=9)
        arrow(ax, (x0 + 2.3, 0.9), (x0 + 2.3, 0.5))
    ax.text(2.6, 0.2, "x36 층 반복 -> 다음 언어 토큰 예측", fontsize=9.5, ha="center")
    ax.text(9.9, 0.2, "x36 층 반복 -> 속도(velocity) 예측", fontsize=9.5, ha="center")
    ax.text(6.25, 7.9, "두 탑은 같은 VLM(Qwen3-VL 8B 구조)에서 초기화된 서로 다른 파라미터 묶음이다", fontsize=9.5, ha="center", color="#444444")
    save(fig, "cosmos_block")


# ---------------------------------------------------------------- 14 cosmos modes
def cosmos_modes():
    fig, ax = plt.subplots(figsize=(13, 5.6))
    blank(ax, (0, 13), (0, 7.6))
    ax.set_title("같은 토큰 배치에서 '어느 토큰이 깨끗하고 어느 토큰이 노이즈인가'만 바꾸면 모드가 바뀐다 (논문 2.2.2절, 그림 4)", fontsize=10.5)
    heads = ["모드", "언어 (AR)", "깨끗한 비전", "노이즈 비전", "깨끗한 액션", "노이즈 액션", "수업 용어"]
    xs = [0.2, 2.5, 4.3, 6.0, 7.7, 9.4, 11.0]
    for x, h in zip(xs, heads):
        ax.text(x, 7.1, h, fontsize=9.5, fontweight="bold")
    modes = [
        ("언어 생성", [1, 0, 0, 0, 0], "VLM"),
        ("텍스트->이미지", [1, 0, 1, 0, 0], "이미지 생성"),
        ("이미지->비디오", [1, 1, 1, 0, 0], "비디오 생성"),
        ("Forward dynamics", [1, 1, 1, 1, 0], "월드 모델(수업 정의)"),
        ("Inverse dynamics", [1, 1, 0, 0, 1], "액션 추정"),
        ("Policy", [1, 1, 1, 0, 1], "World-Action 모델"),
    ]
    colors = [LBLUE, LGREEN, LORANGE, "#d7ecd0", "#fbe3d0"]
    styles = ["-", "-", "--", "-", "--"]
    for r, (name, flags, cls) in enumerate(modes):
        y = 6.2 - r * 0.98
        ax.text(0.2, y + 0.22, name, fontsize=9.5, va="center")
        for c, f in enumerate(flags):
            if f:
                ax.add_patch(FancyBboxPatch((xs[c + 1], y), 1.3, 0.45, boxstyle="round,pad=0.02", fc=colors[c], ec=DARK, ls=styles[c], lw=1.4))
        ax.text(xs[6], y + 0.22, cls, fontsize=9.3, va="center")
    ax.text(0.2, 0.2, "실선 = 깨끗한(조건) 토큰, 점선 = 노이즈를 입혀 놓고 복원할 토큰. 비어 있으면 그 모드에서 쓰이지 않음. (일: 필자 정리, 장난감 단순화)", fontsize=9, color="#555555")
    save(fig, "cosmos_modes")


# ---------------------------------------------------------------- 15 VAE token count
def vae_tokens():
    fig, ax = plt.subplots(figsize=(12.5, 4.6))
    blank(ax, (0, 12.5), (0, 5.2))
    ax.set_title("Cosmos 3 생성용 VAE: 시간 4배, 공간 32 x 32배 압축 (논문 2.1.1절). 832x480, 81프레임 영상의 토큰 수 계산", fontsize=10.5)
    box(ax, 0.2, 3.1, 2.7, 1.3, "원본 영상\n81 x 480 x 832 x 3", fc=GRAY, fs=10)
    arrow(ax, (3.0, 3.75), (3.9, 3.75))
    box(ax, 4.0, 3.1, 3.2, 1.3, "VAE 인코더\n(16x16 압축 + 2x2 패치 병합)", fc=LORANGE, fs=10)
    arrow(ax, (7.3, 3.75), (8.2, 3.75))
    box(ax, 8.3, 3.1, 4.0, 1.3, "잠재 토큰 격자\n21 프레임 x 15 x 26", fc=LGREEN, fs=10)
    lines = ["공간: 480/32 = 15, 832/32 = 26  ->  프레임당 15 x 26 = 390 토큰", "시간: (81-1)/4 + 1 = 21 잠재 프레임 (첫 프레임 1 + 4프레임당 1; Wan 계열 관례, 일)", "전체: 21 x 390 = 8,190 토큰  (픽셀 위치 81 x 480 x 832 = 32,348,160개의 약 1/3,950)"]
    for i, l in enumerate(lines):
        ax.text(0.3, 2.3 - i * 0.6, l, fontsize=10)
    ax.text(0.3, 0.35, "논문의 학습 문맥 예산은 시퀀스당 74,000 토큰(고정). 이 영상 한 편은 그중 약 11%. (UniState 논문은 Cosmos3-Nano로 832x480, 81프레임, 16 fps를 생성했다고 보고)", fontsize=9, color="#555555")
    save(fig, "vae_tokens")


# ---------------------------------------------------------------- 16 physical AI separate vs one
def physical_ai():
    fig, axs = plt.subplots(2, 1, figsize=(12.5, 6.4))
    ax = axs[0]
    blank(ax, (0, 13), (0, 3.2))
    ax.set_title("전통적 구조 (슬라이드 p22): 모델이 셋, 사이에 '연결'", fontsize=11.5, loc="left")
    names = [("Perception (눈)\n카메라 영상 -> 상황 인식", LBLUE), ("Intelligence / Reason (뇌)\n이해하고 할 일 결정", LGREEN), ("Action (몸)\n관절을 어떻게 움직일지", LORANGE)]
    for i, (t, c) in enumerate(names):
        box(ax, 0.4 + i * 4.3, 0.7, 3.5, 1.5, t, fc=c, fs=9.8)
        if i < 2:
            arrow(ax, (4.0 + i * 4.3, 1.45), (4.6 + i * 4.3, 1.45), lw=2)
    ax.text(6.5, 0.25, "각각 따로 만들고 학습한 모델 + 이들을 잇는 연결부 (신경계 비유)", fontsize=9.5, ha="center")
    ax = axs[1]
    blank(ax, (0, 13), (0, 3.6))
    ax.set_title("Cosmos 3 (슬라이드 p23): 입출력 구성만 바꾸는 하나의 네트워크", fontsize=11.5, loc="left")
    box(ax, 4.2, 1.3, 4.6, 1.6, "Cosmos 3\n(Reasoner 탑 + Generator 탑, 공유 attention)", fc="#e3f0dc", fs=10.5, bold=True)
    left = ["언어", "이미지", "비디오", "오디오", "액션"]
    for i, l in enumerate(left):
        box(ax, 0.3, 3.0 - i * 0.62, 1.8, 0.5, l, fc="white", fs=9)
        arrow(ax, (2.15, 3.25 - i * 0.62), (4.15, 2.1), lw=0.8, ms=8)
        box(ax, 10.9, 3.0 - i * 0.62, 1.8, 0.5, l, fc="white", fs=9)
        arrow(ax, (8.85, 2.1), (10.85, 3.25 - i * 0.62), lw=0.8, ms=8)
    ax.text(2.2, 0.05, "입력으로 켜는 모달리티", fontsize=9, ha="center")
    ax.text(11.8, 0.05, "출력으로 켜는 모달리티", fontsize=9, ha="center")
    ax.text(6.5, 0.45, "켜는 조합에 따라 VLM / 이미지 생성 / 소리 있는 비디오 / 정책 / forward / inverse dynamics가 된다", fontsize=9.3, ha="center")
    save(fig, "physical_ai")


# ---------------------------------------------------------------- 17 PERSIST loop with shapes
def persist_loop():
    fig, ax = plt.subplots(figsize=(13.5, 6.2))
    blank(ax, (0, 13.5), (0, 7))
    ax.set_title("PERSIST (슬라이드 p32)의 한 스텝: 월드 프레임 -> 카메라 -> 투영 -> 픽셀 (논문 5절). 모양은 논문 기호, 숫자 예시는 장난감", fontsize=10.5)
    mods = [("World Denoiser", GREEN, "월드 프레임 w_t\n(에이전트 중심 3D 복셀,\n논문 데이터: 48^3 격자)"),
            ("Camera Model", RED, "카메라 c_t = (위치 3, 회전 6,\n시야각 1) = 10차원"),
            ("World Projection", "#eeeeee", "R(c, w) = (w2D, d)\nw2D: h x w x l x m\nd: h x w x l"),
            ("Pixel Denoiser", BLUE, "픽셀 잠재 o_t\n(렌더링 담당 'deferred shader')")]
    for i, (n, c, out) in enumerate(mods):
        x = 0.3 + i * 3.35
        box(ax, x, 3.6, 2.7, 1.3, n, fc=c, fs=11, bold=True)
        box(ax, x, 1.5, 2.7, 1.6, out, fc="white", fs=8.8)
        arrow(ax, (x + 1.35, 3.6), (x + 1.35, 3.15))
        if i < 3:
            arrow(ax, (x + 2.75, 4.25), (x + 3.3, 4.25), lw=2)
    ax.annotate("", xy=(1.6, 5.6), xytext=(12.2, 5.6), arrowprops=dict(arrowstyle="-|>", lw=1.8, color=DARK, connectionstyle="arc3,rad=0"))
    ax.plot([1.6, 1.6], [4.95, 5.6], color=DARK, lw=1.8)
    ax.plot([12.2, 12.2], [4.95, 5.6], color=DARK, lw=1.8)
    ax.text(6.9, 5.85, "다음 스텝으로 되먹임 (자기회귀 루프). 입력 조건: 액션 a_t + 이전 월드/카메라/픽셀", fontsize=10, ha="center")
    ax.text(0.3, 0.95, "장난감 숫자: 투영 후 픽셀당 복셀 특징 l=4개, 채널 m=16이면 w2D의 채널 z = l x (m+1) = 4 x 17 = 68. (논문 식 z = l x (m+1), 숫자는 설명용 가정)", fontsize=9.3)
    ax.text(0.3, 0.45, "논문: 월드 프레임/픽셀은 각각 3D-VAE / 2D-VAE 잠재 공간에서 확산(정류 흐름, causal DiT)으로 생성. 추론 20 디노이징 스텝/프레임.", fontsize=9.3)
    save(fig, "persist_loop")


# ---------------------------------------------------------------- 18 unistate math toy
def unistate_math():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    ax = axs[0]
    ax.set_title("식 (1): 선택된 3D 잠재의 위치만 G_t로 옮기고 나머지는 그대로", fontsize=10.5)
    rng = np.random.RandomState(3)
    bg = rng.uniform([0, 0], [6, 4], size=(26, 2))
    obj0 = np.array([[1.0, 1.0], [1.4, 1.0], [1.0, 1.4], [1.4, 1.4]])
    G = np.array([3.0, 1.5])
    ax.scatter(bg[:, 0], bg[:, 1], s=28, color="#bbbbbb", label="안 고른 영역 X_t,i = X_0,i")
    ax.scatter(obj0[:, 0], obj0[:, 1], s=60, color=BLUE, ec=DARK, label="고른 물체 (t=0)")
    ax.scatter(obj0[:, 0] + G[0], obj0[:, 1] + G[1], s=60, color=ORANGE, ec=DARK, label="X_t,i = G_t X_0,i (t초 뒤)")
    ax.annotate("", xy=(obj0[0, 0] + G[0] + 0.2, obj0[0, 1] + G[1] + 0.2), xytext=(1.2, 1.2), arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=2))
    ax.text(2.6, 1.6, "G_t: 3D 이동+회전\n(여기서는 이동 (3.0, 1.5))", fontsize=9, color="#c0392b")
    ax.legend(fontsize=8.5, loc="upper left")
    ax.set_xlim(-0.3, 6.6)
    ax.set_ylim(-0.3, 4.4)
    ax.set_xticks([])
    ax.set_yticks([])
    ax = axs[1]
    blank(ax, (0, 10), (0, 8.2))
    ax.set_title("식 (2),(3): 속도 예측 두 개를 마스크로 섞는다 (장난감 숫자)", fontsize=10.5)
    ax.text(0.2, 7.3, "한 픽셀 위치에서 장면 앵커 예측 Vs = 1.0, 결합 예측 Vj = 3.0 이라고 하자", fontsize=9.5)
    ax.text(0.2, 6.4, "마스크 Gs: 배경 위치는 1, 물체가 지나가는 위치는 0", fontsize=9.5)
    rows = [("배경 위치 (Gs=1)", 1.0, 3.0), ("물체 위치 (Gs=0)", 0.0, 3.0)]
    ax.text(0.2, 5.5, "Vrouted = Gs*Vs + (1-Gs)*Vj,   Vfinal = a*Vj + (1-a)*Vrouted,  a = 0.25 (논문 기본값)", fontsize=9.5)
    for i, (nm, gs, vj) in enumerate(rows):
        vs = 1.0
        vr = gs * vs + (1 - gs) * vj
        vf = 0.25 * vj + 0.75 * vr
        y = 4.5 - i * 1.5
        ax.text(0.2, y, f"{nm}: Vrouted = {gs:g}x1.0 + {1 - gs:g}x3.0 = {vr:g},", fontsize=9.5)
        ax.text(0.7, y - 0.55, f"Vfinal = 0.25x3.0 + 0.75x{vr:g} = {vf:g}", fontsize=9.5, fontweight="bold")
    ax.text(0.2, 1.1, "배경은 카메라만 움직였을 때의 예측(1.0)에 가깝게(1.5),\n물체는 결합 예측(3.0)을 그대로 따른다. a=0이면 배경은 정확히 1.0,\na=1이면 어디서나 3.0 (논문 4.4절: 중간 a가 가장 정확)", fontsize=9, color="#444444")
    save(fig, "unistate_math")


# ---------------------------------------------------------------- 19 GameNGen noise augmentation buckets
def noise_aug():
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.5))
    ax = axs[0]
    blank(ax, (0, 10), (0, 7))
    ax.set_title("GameNGen의 조건 오염 (논문 3.2.1절)", fontsize=11)
    steps = ["1. 맥락 프레임 64장을 잠재로 인코딩 (자기 출력)", "2. 학습 때 노이즈 수준 α를 0~0.7에서 균등하게 뽑고\n    10개 구간(버킷) 중 하나로 이산화", "3. 맥락 잠재에 α만큼 가우시안 노이즈를 더함", "4. α의 버킷 번호를 임베딩해 모델에 알려 줌", "5. 모델은 '조금 망가진 맥락'에서도 다음 프레임을\n    잘 만들도록 배운다 -> 샘플링 때 자기 출력의\n    작은 오차를 스스로 고친다"]
    for i, s in enumerate(steps):
        ax.text(0.2, 6.5 - i * 1.25, s, fontsize=9.5, va="top")
    ax = axs[1]
    ax.set_title("10개 버킷이 덮는 노이즈 수준 (균등 이산화 가정, 일)", fontsize=10.5)
    edges = np.linspace(0, 0.7, 11)
    for i in range(10):
        ax.add_patch(Rectangle((edges[i], 0.2), 0.07, 0.6, fc=plt.cm.Oranges(0.15 + 0.07 * i), ec=DARK))
        ax.text(edges[i] + 0.035, 0.5, str(i), ha="center", va="center", fontsize=10)
    ax.set_xlim(-0.02, 0.74)
    ax.set_ylim(0, 1.3)
    ax.set_xlabel("노이즈 수준 α (최대 0.7)")
    ax.set_yticks([])
    ax.text(0.35, 1.0, "버킷 폭 = 0.7 / 10 = 0.07", ha="center", fontsize=10)
    save(fig, "noise_aug")


# ---------------------------------------------------------------- 20 action dims
def action_dims():
    fig, ax = plt.subplots(figsize=(10.6, 4.6))
    names = ["자율주행차", "카메라 이동", "단일 팔 로봇", "양팔 로봇", "휴머노이드", "1인칭 사람 동작"]
    dims = [9, 9, 10, 20, 29, 57]
    cols = [LBLUE, LBLUE, LGREEN, LGREEN, LGREEN, LORANGE]
    ax.barh(names[::-1], dims[::-1], color=cols[::-1], ec=DARK)
    for i, d in enumerate(dims[::-1]):
        ax.text(d + 0.8, i, f"{d}D", va="center", fontsize=10)
    ax.set_xlabel("행동 벡터 차원 (논문 그림 3)")
    ax.set_title("Cosmos 3의 통일 행동 표현: 몸마다 길이가 다르지만 같은 기하 부품(3D 이동 + 6D 회전, 잡기 상태)으로 만든다", fontsize=10)
    ax.set_xlim(0, 66)
    ax.text(0, -1.25, "9D = 위치 3 + 회전 6,  잡기: 그리퍼 1D 또는 손가락 5개 x 3D = 15D\n57D = 머리 9 + 왼손(9+15) + 오른손(9+15)", fontsize=9, color="#444444")
    save(fig, "action_dims")


# ---------------------------------------------------------------- 21 synthetic data loop
def synth_loop():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
    ax = axs[0]
    blank(ax, (0, 7), (0, 5))
    ax.set_title("현실에서 직접 모으기 (p24)", fontsize=11)
    box(ax, 0.3, 3.2, 2.0, 1.0, "사람/로봇이\n실제 환경에서 행동", fc=LORANGE, fs=9.3)
    arrow(ax, (2.4, 3.7), (3.3, 3.7))
    box(ax, 3.4, 3.2, 1.6, 1.0, "카메라 +\n센서 기록", fc=GRAY, fs=9.3)
    arrow(ax, (5.1, 3.7), (5.7, 3.7))
    box(ax, 5.8, 3.2, 1.0, 1.0, "데이터셋", fc=LGREEN, fs=9.3)
    ax.text(0.3, 2.3, "위험 (충돌, 파손, 사람 안전)", color="#b03a0a", fontsize=9.8)
    ax.text(0.3, 1.7, "비용 (차량, 인건비, 장비)", color="#b03a0a", fontsize=9.8)
    ax.text(0.3, 1.1, "느림 (실시간으로만 쌓인다)", color="#b03a0a", fontsize=9.8)
    ax = axs[1]
    blank(ax, (0, 7), (0, 5))
    ax.set_title("월드 모델 안에서 모으기 (강의 31:35의 제안)", fontsize=11)
    box(ax, 0.2, 2.6, 1.7, 1.2, "에이전트\n(정책)", fc=LBLUE, fs=9.5)
    box(ax, 4.3, 2.6, 1.9, 1.2, "월드 모델\n(액션 -> 영상)", fc=LORANGE, fs=9.5)
    arrow(ax, (1.95, 3.45), (4.25, 3.45), color="#2c5f8a")
    ax.text(3.1, 3.7, "액션 a_t", fontsize=9, ha="center")
    arrow(ax, (4.25, 2.95), (1.95, 2.95), color="#b03a0a")
    ax.text(3.1, 2.55, "생성 프레임 x_t+1", fontsize=9, ha="center")
    box(ax, 2.1, 0.7, 2.4, 0.9, "(영상, 액션) 쌍 저장\n= 데이터셋", fc=LGREEN, fs=9.3)
    arrow(ax, (1.2, 2.55), (2.4, 1.65), lw=1)
    ax.text(0.2, 4.4, "위험 없음 / 반복 가능 / 병렬화 가능 -- 단, 월드 모델의 영상이 물리적으로 틀리면\n거기서 배운 에이전트도 틀린다 (그래서 '물리적 타당성'이 필요, p21/p30)", fontsize=9, color="#444444")
    save(fig, "synth_loop")


# ---------------------------------------------------------------- 22 state / observation / action loop
def state_obs():
    fig, ax = plt.subplots(figsize=(12, 4.8))
    blank(ax, (0, 12), (0, 5))
    ax.set_title("세계의 숨은 상태 s와 우리가 보는 관측 o (GameNGen/PERSIST 논문의 정식화, 도식은 필자)", fontsize=10.5)
    for i in range(3):
        x = 0.5 + i * 4.0
        box(ax, x, 3.0, 1.9, 1.0, f"상태 s_{i}\n(숨어 있음)", fc=GRAY, fs=10)
        box(ax, x, 1.0, 1.9, 0.9, f"관측 o_{i}\n(화면 한 장)", fc=LGREEN, fs=10)
        arrow(ax, (x + 0.95, 3.0), (x + 0.95, 1.95))
        ax.text(x + 1.05, 2.45, "Ω (보이는 부분만)", fontsize=8.5, color="#555555")
        if i < 2:
            arrow(ax, (x + 1.95, 3.5), (x + 3.95, 3.5), color="#b03a0a")
            ax.text(x + 2.9, 3.75, f"액션 a_{i}", fontsize=9.5, ha="center", color="#b03a0a")
            ax.text(x + 2.9, 3.1, "p(s'|s,a)", fontsize=9, ha="center", color="#b03a0a")
    ax.text(0.5, 0.35, "비디오/월드 모델이 실제로 만드는 것은 o(화면)의 열이다. s를 직접 만들지 않는다. 그래서 '무엇을 기억하나'의 선택(화면 기록 vs 명시적 상태)이 설계의 핵심이 된다.", fontsize=9.3)
    save(fig, "state_obs")


# ---------------------------------------------------------------- 23 autoregressive raster order
def ar_raster():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
    n = 4
    ax = axs[0]
    ax.set_title("토큰 번호 (래스터 순서: 위에서 아래, 왼쪽에서 오른쪽)", fontsize=10)
    for r in range(n):
        for c in range(n):
            k = r * n + c + 1
            ax.add_patch(Rectangle((c, n - 1 - r), 1, 1, fc=BLUE if k < 7 else (YELLOW if k == 7 else "white"), ec=DARK))
            ax.text(c + 0.5, n - 1 - r + 0.5, str(k), ha="center", va="center", fontsize=12)
    ax.set_xlim(0, n)
    ax.set_ylim(0, n)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(2, -0.35, "7번(노랑)을 만들 때 볼 수 있는 것 = 1-6번(파랑)뿐", ha="center", fontsize=10)
    ax = axs[1]
    ax.set_title("16x16 마스크에서 7번 행 (O = 볼 수 있음)", fontsize=10)
    M = np.tril(np.ones((16, 16)))
    ax.imshow(M, cmap="Blues", vmin=0, vmax=1.6)
    ax.add_patch(Rectangle((-0.5, 5.5), 16, 1, fc="none", ec="#c0392b", lw=2))
    ax.set_xticks(range(0, 16, 3))
    ax.set_xticklabels([str(i + 1) for i in range(0, 16, 3)])
    ax.set_yticks(range(0, 16, 3))
    ax.set_yticklabels([str(i + 1) for i in range(0, 16, 3)])
    ax.set_xlabel("대상 토큰 번호")
    ax.set_ylabel("질문 토큰 번호")
    save(fig, "ar_raster")


ALL = [fm_toy, ladder, open_closed, attn_masks, softmax_renorm, attn_cost, frame_budget, train_vs_sample, error_growth,
       kv_cache, memory_window, cosmos_tokens, cosmos_block, cosmos_modes, vae_tokens, physical_ai, persist_loop,
       unistate_math, noise_aug, action_dims, synth_loop, state_obs, ar_raster]


def main():
    names = sys.argv[1:] or ["all"]
    for f in ALL:
        if "all" in names or f.__name__ in names:
            f()


if __name__ == "__main__":
    main()
