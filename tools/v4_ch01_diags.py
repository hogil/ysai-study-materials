#!/usr/bin/env python
"""Chapter 01 (Course intro + generative-model basics, Week 2) self-made diagrams for textbook v4: figures/01_diag_*.png

Usage: python -P tools/v4_ch01_diags.py [all|<name>]   (python -P, not -I: matplotlib needs the user site)
All numbers are toy values computed here (seeded) and quoted in the chapter text, or numbers read from the slides/papers.
Existing files are never overwritten (set CH01_FORCE=1 to regenerate OUR files).
"""
import math
import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4", "figures")
FORCE = bool(os.environ.get("CH01_FORCE"))
plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

BLUE, GREEN, YELLOW, RED, PURPLE, GRAY, ORANGE, DARK = "#a9c6dd", "#b6d7a8", "#f9d46b", "#e08a8a", "#cdb8e0", "#dddddd", "#f4b183", "#333333"


def save(fig, name, dpi=130):
    p = os.path.join(FIG, name + ".png")
    if os.path.exists(p) and not FORCE:
        print("skip (exists)", name)
        plt.close(fig)
        return
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name, os.path.getsize(p) // 1024, "KB")


def box(ax, x, y, w, h, text="", fc=GRAY, ec=DARK, fs=9, lw=1.0, ls="-", tc=DARK, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06", fc=fc, ec=ec, lw=lw, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal")


def arrow(ax, x0, y0, x1, y1, color=DARK, lw=1.2, style="-|>", ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=11, color=color, lw=lw, ls=ls, connectionstyle=f"arc3,rad={rad}"))


def blank(ax, xl, yl):
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.axis("off")
    ax.set_aspect("equal")


def mix_pdf(x):
    return 0.5 * np.exp(-(x + 2) ** 2 / 2) / math.sqrt(2 * math.pi) + 0.5 * np.exp(-(x - 2) ** 2 / 2) / math.sqrt(2 * math.pi)


def mix_score(x):
    a = np.exp(-(x + 2) ** 2 / 2)
    b = np.exp(-(x - 2) ** 2 / 2)
    return (-(x + 2) * a - (x - 2) * b) / (a + b)


# 1 least-squares "learning" -------------------------------------------------------------------------------------
def d_fit():
    xs = np.array([1, 3, 5, 7.0])
    ys = np.array([40, 52, 60, 74.0])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axes[0]
    xx = np.linspace(0, 11, 50)
    for a, b, c, lab in [(4, 40, GRAY, "a=4, b=40 (오차제곱합 52)"), (6, 30, ORANGE, "a=6, b=30 (36)"), (5.5, 34.5, GREEN, "a=5.5, b=34.5 (6, 최소)")]:
        ax.plot(xx, a * xx + b, color=c if c != GRAY else "#999999", lw=2.5 if c == GREEN else 1.5, label=lab)
    for x, y in zip(xs, ys):
        ax.plot([x, x], [y, 5.5 * x + 34.5], color=RED, lw=1.5)
    ax.scatter(xs, ys, s=60, color="#1f4e79", zorder=5, label="데이터 (연차, 연봉)")
    ax.scatter([5], [62], s=90, color="red", zorder=6, marker="D", label="5년 차 예측 62.0")
    ax.set_xlabel("연차 (년)")
    ax.set_ylabel("연봉 (백만 원, 토이)")
    ax.set_xlim(0, 11)
    ax.set_ylim(25, 100)
    ax.legend(fontsize=8, loc="upper left")
    ax.set_title("직선을 \"데이터에 맞춘다\" = 오차(빨간 선)를 줄이는 a, b 찾기", fontsize=10)
    ax = axes[1]
    ax.bar(["a=4,b=40", "a=6,b=30", "a=5.5,b=34.5"], [52, 36, 6], color=["#999999", ORANGE, GREEN])
    for i, v in enumerate([52, 36, 6]):
        ax.text(i, v + 1, str(v), ha="center", fontsize=10)
    ax.set_ylabel("오차 제곱 합 (낮을수록 좋음)")
    ax.set_title("세 직선의 손실 비교", fontsize=10)
    ax.tick_params(axis="x", labelsize=8)
    save(fig, "01_diag_fit")


# 2 random input + function = distribution ------------------------------------------------------------------------
def d_dist():
    rng = np.random.default_rng(1)
    fig, axes = plt.subplots(1, 3, figsize=(14, 3.8))
    ax = axes[0]
    vals = np.array([3, 5, 7, 9, 11, 13])
    ax.bar(vals, np.full(6, 1 / 6), width=1.4, color=BLUE, ec=DARK)
    for v in vals:
        ax.text(v, 1 / 6 + 0.005, "1/6", ha="center", fontsize=8)
    ax.set_xticks(vals)
    ax.set_ylim(0, 0.25)
    ax.set_xlabel("f(z) = 2z + 1")
    ax.set_ylabel("확률")
    ax.set_title("(a) 주사위 z(1~6) -> f(z)=2z+1\n함수는 결정적이어도 출력은 분포", fontsize=10)
    ax = axes[1]
    z = rng.normal(0, 1, 20000)
    out = np.where(z < 0, -2, 2) + 0.7 * z
    xs = np.linspace(-5, 5, 300)
    ax.hist(z, bins=60, density=True, color=GRAY, alpha=0.8, label="입력 z ~ N(0,1) (뽑기 쉬움)")
    ax.hist(out, bins=60, density=True, color=ORANGE, alpha=0.7, label="출력 f(z) = ±2 + 0.7z (토이)")
    ax.plot(xs, 0.5 * np.exp(-(xs + 2) ** 2 / (2 * 0.49)) / (0.7 * math.sqrt(2 * math.pi)) + 0.5 * np.exp(-(xs - 2) ** 2 / (2 * 0.49)) / (0.7 * math.sqrt(2 * math.pi)), "k--", lw=1, label="목표 데이터 분포(두 군집)")
    ax.legend(fontsize=7.5, loc="upper right")
    ax.set_xlabel("값")
    ax.set_title("(b) 한 봉우리 -> 두 봉우리\n함수가 분포의 모양을 바꾼다", fontsize=10)
    ax = axes[2]
    blank(ax, (0, 10), (0, 6))
    box(ax, 0.2, 2.3, 1.8, 1.4, "랜덤 z\n(뽑기 쉬움)", fc=GRAY, fs=9)
    box(ax, 3.2, 2.3, 2.2, 1.4, "함수 f_theta\n(학습됨)", fc=YELLOW, fs=9)
    box(ax, 6.6, 2.3, 3.0, 1.4, "출력 분포\n= 데이터 분포?", fc=GREEN, fs=9)
    arrow(ax, 2.0, 3.0, 3.2, 3.0)
    arrow(ax, 5.4, 3.0, 6.6, 3.0)
    ax.text(5, 5.0, "생성 학습의 목표 (슬라이드 p.60)", ha="center", fontsize=10, fontweight="bold")
    ax.text(5, 4.4, "출력 분포를 학습 데이터의 분포와 맞춘다", ha="center", fontsize=9)
    ax.text(5, 1.2, "(c) 입력 분포 -> 함수 -> 출력 분포", ha="center", fontsize=10)
    save(fig, "01_diag_dist")


# 3 softmax + temperature ------------------------------------------------------------------------------------------
def d_softmax():
    fig, axes = plt.subplots(1, 4, figsize=(15, 3.6), gridspec_kw={"width_ratios": [1, 1, 1, 1.2]})
    labs = ["밝다", "어둡다", "불확실하다"]
    logit = np.array([2, 1, 0.0])
    for ax, T in zip(axes[:3], [0.5, 1, 2]):
        p = np.exp(logit / T) / np.exp(logit / T).sum()
        ax.bar(labs, p, color=[BLUE, ORANGE, GREEN], ec=DARK)
        for i, v in enumerate(p):
            ax.text(i, v + 0.02, "%.3f" % v, ha="center", fontsize=9)
        ax.set_ylim(0, 1.0)
        ax.set_title("온도 T = %s" % T + (" (쏠림)" if T < 1 else (" (표준)" if T == 1 else " (평평)")), fontsize=10)
        ax.tick_params(axis="x", labelsize=8)
    ax = axes[3]
    blank(ax, (0, 10), (0, 5))
    ax.add_patch(Rectangle((0.5, 2.5), 5.985, 0.9, fc=BLUE, ec=DARK))
    ax.add_patch(Rectangle((6.485, 2.5), 2.205, 0.9, fc=ORANGE, ec=DARK))
    ax.add_patch(Rectangle((8.69, 2.5), 0.81, 0.9, fc=GREEN, ec=DARK))
    ax.text(3.5, 2.95, "밝다 [0, 0.665)", ha="center", fontsize=8)
    ax.text(7.6, 2.95, "어둡다", ha="center", fontsize=8)
    ax.text(9.1, 2.95, "불", ha="center", fontsize=7)
    ax.annotate("난수 0.70", xy=(0.5 + 0.70 * 9.0, 2.5), xytext=(5.2, 1.2), arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.text(5, 4.2, "T=1: 0~1 선분을 확률 폭으로 나눠 난수로 고른다", ha="center", fontsize=9)
    ax.text(5, 0.4, "난수 0.70 -> 누적 0.665 이후이므로 \"어둡다\"", ha="center", fontsize=9)
    save(fig, "01_diag_softmax")


# 4 autoregressive chain -------------------------------------------------------------------------------------------
def d_ar():
    fig, ax = plt.subplots(figsize=(13, 4.4))
    blank(ax, (0, 13), (0, 4.4))
    steps = [
        ("The boy went to the", "park 0.55\nstore 0.33\ngrocery 0.08\n...", "park"),
        ("The boy went to the park", "and 0.40\nwith 0.30\nto 0.10\n...", "and"),
        ("The boy went to the park and", "played 0.45\nsaw 0.25\nate 0.10\n...", "played"),
    ]
    for i, (ctx, dist, pick) in enumerate(steps):
        x = 0.2 + i * 4.3
        box(ax, x, 3.1, 3.9, 0.9, "문맥: " + ctx, fc=BLUE, fs=8.5)
        arrow(ax, x + 1.95, 3.1, x + 1.95, 2.75)
        box(ax, x + 0.5, 1.0, 2.9, 1.7, "P(다음 단어 | 문맥)\n" + dist, fc=YELLOW, fs=8)
        arrow(ax, x + 1.95, 1.0, x + 1.95, 0.6)
        ax.text(x + 1.95, 0.3, "주사위로 뽑기 -> \"%s\"" % pick, ha="center", fontsize=8.5, color="#a00000")
        if i < 2:
            arrow(ax, x + 3.9, 0.35, x + 4.5, 3.4, color="#a00000", ls="--", rad=-0.2)
    ax.text(6.5, 4.25, "자기회귀(autoregressive) 생성: 뽑은 단어를 문맥 뒤에 붙여 다시 입력한다 (확률 값은 설명용 토이)", ha="center", fontsize=10, fontweight="bold")
    save(fig, "01_diag_ar")


# 5 autoencoder / VAE -----------------------------------------------------------------------------------------------
def d_vae():
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.6), gridspec_kw={"width_ratios": [1.45, 1]})
    ax = axes[0]
    blank(ax, (0, 14), (0, 5))
    box(ax, 0.2, 1.4, 1.6, 2.2, "입력 x\n28x28\n=784개 수", fc=GRAY, fs=8.5)
    box(ax, 2.5, 1.0, 2.0, 3.0, "인코더\n(신경망)\n784->128->..", fc=BLUE, fs=8.5)
    box(ax, 5.4, 2.7, 1.5, 0.8, "mu (2개)", fc=YELLOW, fs=8.5)
    box(ax, 5.4, 1.5, 1.5, 0.8, "sigma (2개)", fc=YELLOW, fs=8.5)
    box(ax, 7.3, 2.0, 2.4, 1.0, "z = mu + sigma*eps\n(eps~N(0,1))", fc=ORANGE, fs=7.5)
    box(ax, 10.1, 1.0, 1.9, 3.0, "디코더\n(신경망)\n2->128->..784", fc=GREEN, fs=8.5)
    box(ax, 12.4, 1.4, 1.5, 2.2, "복원 x'\n28x28", fc=GRAY, fs=8.5)
    for a, b, c, d in [(1.8, 2.5, 2.5, 2.5), (4.5, 5.4, 3.1, 3.1), (4.5, 5.4, 1.9, 1.9)]:
        pass
    arrow(ax, 1.8, 2.5, 2.5, 2.5)
    arrow(ax, 4.5, 3.0, 5.4, 3.1)
    arrow(ax, 4.5, 2.0, 5.4, 1.9)
    arrow(ax, 6.9, 3.1, 7.3, 2.7)
    arrow(ax, 6.9, 1.9, 7.3, 2.3)
    arrow(ax, 9.7, 2.5, 10.1, 2.5)
    arrow(ax, 12.0, 2.5, 12.4, 2.5)
    ax.text(7, 4.6, "VAE: 입력 -> 분포(mu, sigma) -> 샘플 z -> 복원", ha="center", fontsize=10, fontweight="bold")
    ax.text(7, 0.45, "손실 = 복원 오차 + KL( N(mu,sigma^2) || N(0,1) ).   예: mu=1, sigma=0.5 -> KL=0.818, eps=0.8 이면 z=1.4", ha="center", fontsize=8.5)
    ax = axes[1]
    rng = np.random.default_rng(3)
    cents = {"0": (-2, 1.5), "1": (2, 1.8), "7": (1.8, -1.6), "9": (-1.5, -1.8)}
    cols = [BLUE, ORANGE, GREEN, PURPLE]
    for (k, c), col in zip(cents.items(), cols):
        pts = rng.normal(c, 0.55, (60, 2))
        ax.scatter(pts[:, 0], pts[:, 1], s=14, color=col, label="숫자 " + k)
    ax.scatter([0.3], [0.1], marker="*", s=220, color="red", zorder=5)
    ax.annotate("군집 사이 빈 곳에서\n뽑은 z -> 새 모양", xy=(0.3, 0.1), xytext=(-0.9, 3.0), arrowprops=dict(arrowstyle="->"), fontsize=8.5)
    ax.set_title("2차원 잠재공간(토이): 비슷한 입력은 가까이", fontsize=10)
    ax.legend(fontsize=7.5, loc="lower center", ncol=4)
    ax.set_xlim(-4, 4)
    ax.set_ylim(-3.2, 4)
    save(fig, "01_diag_vae")


# 6 GAN -------------------------------------------------------------------------------------------------------------
def d_gan():
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.4), gridspec_kw={"width_ratios": [1.2, 1.2]})
    ax = axes[0]
    blank(ax, (0, 12), (0, 5.5))
    box(ax, 0.2, 3.7, 1.8, 1.0, "랜덤 z", fc=GRAY, fs=9)
    box(ax, 2.6, 3.5, 2.4, 1.4, "생성자 G\n(위조범)", fc=ORANGE, fs=9)
    box(ax, 5.6, 3.6, 1.8, 1.2, "가짜 G(z)", fc=GRAY, fs=9)
    box(ax, 5.6, 0.6, 1.8, 1.2, "진짜 x\n(데이터)", fc=GRAY, fs=9)
    box(ax, 8.3, 2.0, 2.4, 1.6, "판별자 D\n(감정사)", fc=BLUE, fs=9)
    box(ax, 10.9, 2.2, 1.0, 1.2, "진짜\n확률", fc=YELLOW, fs=8.5)
    arrow(ax, 2.0, 4.2, 2.6, 4.2)
    arrow(ax, 5.0, 4.2, 5.6, 4.2)
    arrow(ax, 7.4, 4.1, 8.3, 3.3)
    arrow(ax, 7.4, 1.2, 8.3, 2.3)
    arrow(ax, 10.7, 2.8, 10.9, 2.8)
    arrow(ax, 9.5, 2.0, 4.0, 3.5, color="#a00000", ls="--", rad=0.25)
    ax.text(6.4, 0.1, "D는 진짜->1, 가짜->0 으로 맞히도록, G는 D를 속이도록 번갈아 학습", ha="center", fontsize=8.5)
    ax.text(6, 5.3, "GAN: 두 신경망의 적대적 게임", ha="center", fontsize=10, fontweight="bold")
    ax = axes[1]
    xs = np.linspace(-6, 8, 400)
    real = np.exp(-(xs - 2) ** 2 / (2 * 1.0)) / math.sqrt(2 * math.pi)
    ax.plot(xs, real, color="green", lw=2.5, label="진짜 분포")
    for mu, ls_, lab in [(-3, ":", "학습 초기 가짜"), (0.0, "--", "중간"), (1.9, "-", "수렴 후 (D=0.5)")]:
        ax.plot(xs, np.exp(-(xs - mu) ** 2 / 2) / math.sqrt(2 * math.pi), color="#c0392b", ls=ls_, lw=1.6, label=lab)
    ax.set_title("개념도: 가짜 분포가 진짜 분포 쪽으로 이동 (실제 학습 결과 아님)", fontsize=9)
    ax.legend(fontsize=8)
    ax.set_xlabel("x")
    save(fig, "01_diag_gan")


# 7 forward noising of 2-D clusters ---------------------------------------------------------------------------------
def d_noising2d():
    rng = np.random.default_rng(5)
    a = rng.normal((-2, -2), 0.35, (150, 2))
    b = rng.normal((2, 2), 0.5, (200, 2))
    x0 = np.vstack([a, b])
    eps = rng.normal(0, 1, x0.shape)
    fig, axes = plt.subplots(1, 5, figsize=(16, 3.5), sharex=True, sharey=True)
    for ax, ab in zip(axes, [1.0, 0.64, 0.2, 0.04, 0.0001]):
        xt = math.sqrt(ab) * x0 + math.sqrt(1 - ab) * eps
        ax.scatter(xt[:150, 0], xt[:150, 1], s=6, color=BLUE)
        ax.scatter(xt[150:, 0], xt[150:, 1], s=6, color=ORANGE)
        ax.set_title("abar=%g\n신호 %.2f, 노이즈 %.2f" % (ab, math.sqrt(ab), math.sqrt(1 - ab)), fontsize=9)
        ax.set_xlim(-5, 5)
        ax.set_ylim(-5, 5)
        ax.set_aspect("equal")
    fig.suptitle("순방향(노이즈 더하기): 두 군집(데이터)이 점점 표준 가우시안 구름으로 녹는다. 역방향이 생성 (토이 2D 점 350개)", fontsize=10)
    save(fig, "01_diag_noising2d")


# 8 score of a mixture, Langevin ---------------------------------------------------------------------------------------
def d_score():
    fig, axes = plt.subplots(1, 3, figsize=(15, 3.9))
    xs = np.linspace(-5, 5, 400)
    ax = axes[0]
    ax.plot(xs, mix_pdf(xs), color="#1f4e79", lw=2, label="p(x) (두 군집)")
    ax.fill_between(xs, mix_pdf(xs), color=BLUE, alpha=0.5)
    ax2 = ax.twinx()
    ax2.plot(xs, mix_score(xs), color="#c0392b", lw=2, label="score = d/dx log p(x)")
    ax2.axhline(0, color="gray", lw=0.6)
    ax.set_title("(a) 확률 p(x)와 score(빨강)", fontsize=10)
    ax.set_xlabel("x")
    ax.legend(loc="upper left", fontsize=8)
    ax2.legend(loc="upper right", fontsize=8)
    for xv in [-3, -0.5, 0, 0.5, 1, 3]:
        ax2.scatter([xv], [mix_score(np.array(xv))], color="#c0392b", s=25, zorder=5)
    rng = np.random.default_rng(0)
    x = rng.normal(0, 3, 5000)
    y = x.copy()
    eps = 0.1
    for _ in range(1000):
        x = x + eps * mix_score(x) + math.sqrt(2 * eps) * rng.normal(size=x.shape)
        y = y + eps * mix_score(y)
    ax = axes[1]
    ax.hist(y, bins=60, range=(-5, 5), density=True, color=ORANGE, alpha=0.8)
    ax.plot(xs, mix_pdf(xs), "k--", lw=1)
    ax.set_title("(b) 노이즈 없이 score만 따라가면\n두 중심(-2, +2)으로 붕괴 (5000개, 1000 step)", fontsize=10)
    ax = axes[2]
    ax.hist(x, bins=60, range=(-5, 5), density=True, color=GREEN, alpha=0.8)
    ax.plot(xs, mix_pdf(xs), "k--", lw=1, label="목표 p(x)")
    ax.set_title("(c) Langevin = score + sqrt(2 eps) x 난수\n목표 분포를 따라 퍼진다 (평균 0.03, 표준편차 2.22)", fontsize=10)
    ax.legend(fontsize=8)
    save(fig, "01_diag_score")


# 9 DDPM schedule -------------------------------------------------------------------------------------------------------
def d_schedule():
    T = 1000
    beta = np.linspace(1e-4, 0.02, T)
    abar = np.cumprod(1 - beta)
    t = np.arange(1, T + 1)
    fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
    ax = axes[0]
    ax.plot(t, np.sqrt(abar), color="#1f4e79", lw=2, label="신호 계수 sqrt(abar_t)")
    ax.plot(t, np.sqrt(1 - abar), color="#c0392b", lw=2, label="노이즈 계수 sqrt(1-abar_t)")
    for tt in [100, 250, 500, 750]:
        ax.scatter([tt, tt], [math.sqrt(abar[tt - 1]), math.sqrt(1 - abar[tt - 1])], color="k", s=14)
    ax.set_xlabel("step t (T=1000, beta 선형 1e-4 -> 0.02)")
    ax.set_title("(a) DDPM 선형 스케줄: 두 계수", fontsize=10)
    ax.legend(fontsize=8)
    ax = axes[1]
    blank(ax, (0, 10), (0, 6))
    rows = [(100, 0.947, 0.321), (250, 0.724, 0.690), (500, 0.280, 0.960), (750, 0.058, 0.998), (1000, 0.006, 1.000)]
    ax.text(5, 5.5, "(b) 대표 시점 (python 계산, 논문 설정 T=1000)", ha="center", fontsize=10, fontweight="bold")
    ax.text(1.5, 4.8, "t", ha="center", fontsize=9)
    ax.text(4.5, 4.8, "신호 계수", ha="center", fontsize=9)
    ax.text(7.5, 4.8, "노이즈 계수", ha="center", fontsize=9)
    for i, (a, b, c) in enumerate(rows):
        y = 4.1 - i * 0.75
        ax.text(1.5, y, str(a), ha="center", fontsize=9)
        ax.text(4.5, y, "%.3f" % b, ha="center", fontsize=9)
        ax.text(7.5, y, "%.3f" % c, ha="center", fontsize=9)
    ax.text(5, 0.2, "t=500 에서도 신호 0.28이 남는다. 순수 노이즈는 끝(t=1000)에서야 완성", ha="center", fontsize=8.5)
    save(fig, "01_diag_schedule")


# 10 flow: crossing and Euler steps -------------------------------------------------------------------------------------
def d_flow():
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
    ax = axes[0]
    ax.plot([-1, 3], [2, 0], color="#1f4e79", lw=2)
    ax.plot([-1, 3], [0, 2], color="#2e7d32", lw=2)
    ax.scatter([-1, -1], [2, 0], color="purple", s=60)
    ax.scatter([3, 3], [0, 2], color="red", s=60)
    ax.scatter([1], [1], color="k", marker="x", s=80, zorder=5)
    ax.annotate("교차점 (1,1)\nA 속도 (4,-2)\nB 속도 (4,+2)\n평균 (4,0)", xy=(1, 1), xytext=(-0.2, -0.3), fontsize=8.5, arrowprops=dict(arrowstyle="->"))
    ax.text(-1, 2.15, "노이즈 A", color="purple", fontsize=8)
    ax.text(-1, -0.3, "노이즈 B", color="purple", fontsize=8)
    ax.text(3, -0.3, "데이터 A (3,0)", color="red", fontsize=8, ha="right")
    ax.text(3, 2.15, "데이터 B (3,2)", color="red", fontsize=8, ha="right")
    ax.set_title("(a) 짝지은 직선이 교차하면\n한 점의 방향이 둘 -> 평균 -> 경로가 휨", fontsize=10)
    ax.set_xlim(-1.5, 3.5)
    ax.set_ylim(-0.7, 2.6)
    ax = axes[1]
    ts = np.linspace(0, 1, 200)
    ax.plot(np.sin(math.pi * ts / 2), 1 - np.cos(math.pi * ts / 2), color="gray", lw=2, label="휜 경로 (사분원)")
    ax.plot([0, 1], [0, 1], color="green", lw=2, label="직선 경로")
    for N, col in [(1, "#c0392b"), (4, "#e67e22")]:
        p = np.array([0.0, 0.0])
        pts = [p.copy()]
        for i in range(N):
            t = i / N
            v = np.array([math.pi / 2 * math.cos(math.pi * t / 2), math.pi / 2 * math.sin(math.pi * t / 2)])
            p = p + v / N
            pts.append(p.copy())
        pts = np.array(pts)
        ax.plot(pts[:, 0], pts[:, 1], "o-", color=col, ms=4, label="Euler N=%d 도착 (%.2f, %.2f)" % (N, pts[-1, 0], pts[-1, 1]))
    ax.scatter([1], [1], color="k", marker="*", s=150, zorder=6)
    ax.legend(fontsize=7.5, loc="upper left")
    ax.set_title("(b) 휜 경로는 step을 적게 쓰면 목표(1,1)를 빗나간다", fontsize=10)
    ax.set_aspect("equal")
    ax = axes[2]
    Ns = [1, 2, 4, 8, 100]
    errs = [1.151, 0.560, 0.278, 0.139, 0.011]
    ax.bar([str(n) for n in Ns], errs, color=ORANGE, ec=DARK)
    for i, e in enumerate(errs):
        ax.text(i, e + 0.02, "%.3f" % e, ha="center", fontsize=9)
    ax.axhline(0, color="green", lw=2)
    ax.text(2.0, 0.05, "직선 경로는 N=1에서도 오차 0", color="green", fontsize=9, ha="center")
    ax.set_xlabel("Euler step 수 N")
    ax.set_ylabel("목표와의 거리")
    ax.set_title("(c) 휜 경로의 step 수 대 오차", fontsize=10)
    save(fig, "01_diag_flow")


# 11 classifier-free guidance --------------------------------------------------------------------------------------------
def d_cfg():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
    ax = axes[0]
    eu = np.array([0.10, -0.20])
    ec = np.array([0.40, 0.10])
    ax.annotate("", xy=eu, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="gray", lw=2))
    ax.annotate("", xy=ec, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#1f4e79", lw=2))
    for s, col in [(3, "#c0392b"), (7.5, "#8e44ad")]:
        v = eu + s * (ec - eu)
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2))
        ax.text(v[0] + 0.03, v[1], "s=%g -> (%.2f, %.2f)" % (s, v[0], v[1]), color=col, fontsize=9)
    ax.plot([eu[0], 2.35], [eu[1], 2.05], color="k", ls=":", lw=1)
    ax.text(eu[0] - 0.05, eu[1] - 0.15, "조건 없는 예측 (0.10,-0.20)", color="gray", fontsize=8.5)
    ax.text(ec[0] + 0.03, ec[1] - 0.15, "조건 예측 s=1 (0.40,0.10)", color="#1f4e79", fontsize=8.5)
    ax.set_xlim(-0.4, 3.2)
    ax.set_ylim(-0.6, 2.4)
    ax.set_aspect("equal")
    ax.axhline(0, color="#ccc", lw=0.5)
    ax.axvline(0, color="#ccc", lw=0.5)
    ax.set_title("(a) eps_tilde = eps(무조건) + s (eps(조건) - eps(무조건))\n조건이 만든 차이를 s배로 증폭 (토이 2차원 노이즈 예측)", fontsize=9.5)
    ax = axes[1]
    xs = np.linspace(-6, 8, 400)
    pu = np.exp(-(xs - 0) ** 2 / (2 * 2.2 ** 2)) / (2.2 * math.sqrt(2 * math.pi))
    pc = np.exp(-(xs - 2) ** 2 / (2 * 1.0)) / math.sqrt(2 * math.pi)
    ax.plot(xs, pu, color="gray", lw=2, label="무조건 p(x)")
    ax.plot(xs, pc, color="#1f4e79", lw=2, label="조건 p(x|c), s=1")
    for s, col in [(3, "#c0392b")]:
        sc = pu ** (1 - s) * pc ** s
        sc = sc / np.trapezoid(sc, xs)
        ax.plot(xs, sc, color=col, lw=2, label="증폭 p(x)^(1-s) p(x|c)^s, s=3 (정규화)")
    ax.legend(fontsize=8)
    ax.set_xlabel("x (1차원 토이)")
    ax.set_title("(b) 분포로 보면: 조건 쪽으로 더 몰리고 더 좁아진다 (다양성 감소)", fontsize=9.5)
    save(fig, "01_diag_cfg")


# 12 latent compression --------------------------------------------------------------------------------------------------
def d_latent():
    fig, ax = plt.subplots(figsize=(13, 4.3))
    blank(ax, (0, 14), (0, 5))
    box(ax, 0.2, 1.2, 2.8, 2.8, "이미지 x\n512x512x3\n= 786,432개 수", fc=GRAY, fs=9)
    box(ax, 3.5, 1.7, 1.8, 1.8, "인코더 E\n(압축)", fc=BLUE, fs=9)
    box(ax, 5.8, 2.2, 1.2, 0.8, "z\n64x64x4\n=16,384", fc=YELLOW, fs=8)
    box(ax, 7.5, 1.0, 3.0, 3.0, "확산(diffusion)\n여기서 수행\n(U-Net/Transformer)\n+ 텍스트 조건", fc=ORANGE, fs=8.5)
    box(ax, 11.0, 1.7, 1.4, 1.8, "디코더 D\n(복원)", fc=GREEN, fs=9)
    box(ax, 12.6, 2.2, 1.2, 0.8, "이미지", fc=GRAY, fs=8.5)
    arrow(ax, 3.0, 2.6, 3.5, 2.6)
    arrow(ax, 5.3, 2.6, 5.8, 2.6)
    arrow(ax, 7.0, 2.6, 7.5, 2.6)
    arrow(ax, 10.5, 2.6, 11.0, 2.6)
    arrow(ax, 12.4, 2.6, 12.6, 2.6)
    ax.text(7, 4.6, "잠재 확산(Latent Diffusion, Stable Diffusion 계열): 압축 공간에서 확산한다 (값 = 일반적 SD 설정 예)", ha="center", fontsize=10, fontweight="bold")
    ax.text(7, 0.35, "786,432 / 16,384 = 48배 적은 수 -> 같은 일을 훨씬 싸게. 이름이 Latent Diffusion 인 이유 (슬라이드 p.26 출처 논문)", ha="center", fontsize=9)
    save(fig, "01_diag_latent")


# 13 FID toy ---------------------------------------------------------------------------------------------------------------
def d_fid():
    fig, axes = plt.subplots(1, 4, figsize=(15, 3.4), sharey=True)
    xs = np.linspace(-5, 6, 300)
    g = lambda m, s: np.exp(-(xs - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
    for ax, (nm, m, s) in zip(axes, [("C: 완벽", 0, 1), ("A: 평균이 0.5 어긋남", 0.5, 1), ("B: 너무 좁다(다양성 부족)", 0, 0.5), ("D: 평균이 2 어긋남", 2, 1)]):
        ax.fill_between(xs, g(0, 1), color=GRAY, alpha=0.7, label="진짜 N(0,1)")
        ax.plot(xs, g(m, s), color="#c0392b", lw=2, label="생성 N(%g,%g^2)" % (m, s))
        d = (m - 0) ** 2 + (s - 1) ** 2
        ax.set_title("%s\n거리 = %.2f" % (nm, d), fontsize=9)
        ax.legend(fontsize=7)
    fig.suptitle("FID의 1차원 직관: 거리 = (평균 차)^2 + (표준편차 차)^2  (실제 FID는 Inception 특징의 다변량 가우시안끼리 같은 식)", fontsize=10, y=1.12)
    save(fig, "01_diag_fid")


# 14 bias binomial -----------------------------------------------------------------------------------------------------------
def d_bias():
    from math import comb
    fig, ax = plt.subplots(figsize=(9, 4))
    k = np.arange(7)
    for p, off, col in [(0.9, -0.2, "#c0392b"), (0.5, 0.2, "#1f4e79")]:
        pr = [comb(6, i) * p ** i * (1 - p) ** (6 - i) for i in k]
        ax.bar(k + off, pr, width=0.4, color=col, label="학습 데이터의 여성 비율 %d%%" % int(p * 100))
        ax.text(6 + off, pr[6] + 0.01, "%.3f" % pr[6], ha="center", fontsize=8.5, color=col)
    ax.set_xlabel("생성한 6장 중 여성이 나온 장 수")
    ax.set_ylabel("확률")
    ax.set_title("분포를 충실히 학습하면 6장 모두 여성일 확률: 0.9^6=0.531 대 0.5^6=0.0156 (토이)", fontsize=10)
    ax.legend()
    save(fig, "01_diag_bias")


# 15 course map -------------------------------------------------------------------------------------------------------------
def d_coursemap():
    fig, ax = plt.subplots(figsize=(14, 5.6))
    blank(ax, (0, 14), (0, 5.6))
    items = [
        ("Week2", "intro\n생성모델 기초\n(이 장 01)", BLUE),
        ("Week3", "Flow Matching\n(02장)", GREEN),
        ("Week4", "Video Models\n(03장)\nGenCeption(04장)", GREEN),
        ("Week7", "World Models\n(05, 06장)", YELLOW),
        ("Week8", "Forcing\n(07장)", YELLOW),
        ("Week9", "Physical AI\n(08장)", YELLOW),
        ("Week10 이후", "Audio-Video, VLM,\nVLA, RL, Memory\n(09-13장)", ORANGE),
    ]
    for i, (w, t, c) in enumerate(items):
        x = 0.4 + i * 1.95
        box(ax, x, 2.2, 1.75, 1.8, t, fc=c, fs=8)
        ax.text(x + 0.88, 4.2, w, ha="center", fontsize=8.5, fontweight="bold")
        if i < 6:
            arrow(ax, x + 1.75, 3.1, x + 1.95, 3.1)
    ax.text(7, 5.3, "이 교재의 장 배치 (강의 슬라이드 p.3의 계획과 실제 진행은 다르다: 부록 참조)", ha="center", fontsize=10, fontweight="bold")
    ax.text(7, 1.4, "공통 골격: 랜덤 입력(+조건) -> 학습된 함수 -> 출력, 목표 = 출력 분포를 데이터 분포에 맞추기", ha="center", fontsize=9.5)
    ax.text(7, 0.7, "그 함수를 만드는 법: 자기회귀 / VAE / GAN / diffusion / flow", ha="center", fontsize=9.5)
    save(fig, "01_diag_coursemap")


# 16 attention toys (P2P and swapping self-attention) --------------------------------------------------------------------------
def d_attn():
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.2))
    ax = axes[0]
    blank(ax, (0, 12), (0, 5.4))
    ax.text(6, 5.1, "Prompt-to-Prompt 토이: 어텐션 가중치는 고정, 값 벡터만 교체", ha="center", fontsize=10, fontweight="bold")
    box(ax, 0.0, 2.9, 4.6, 1.4, "원래: 가중치 (cat 0.7, bicycle 0.3)\n값 v_cat=(1,0), v_bicycle=(0,1)\n출력 = (0.7, 0.3)", fc=BLUE, fs=8.5)
    box(ax, 0.0, 0.7, 4.6, 1.4, "편집: 가중치 그대로 (0.7, 0.3)\nbicycle -> car, v_car=(0,2)\n출력 = (0.7, 0.6)", fc=GREEN, fs=8.5)
    ax.text(4.9, 3.5, "->", fontsize=16)
    ax.text(4.9, 1.3, "->", fontsize=16)
    ax.text(5.8, 3.7, "무엇이 어디에 있는가(구도)는 그대로", fontsize=9)
    ax.text(5.8, 3.2, "\"어느 단어를 얼마나 보나\" 가 구도를 정한다", fontsize=9)
    ax.text(5.8, 1.5, "바뀐 단어의 내용(값)만 반영된다", fontsize=9)
    ax = axes[1]
    blank(ax, (0, 12), (0, 5.4))
    ax.text(6, 5.1, "Swapping self-attention 토이 (d=2, q=(1,0))", ha="center", fontsize=10, fontweight="bold")
    box(ax, 0.0, 2.9, 6.6, 1.4, "자기 K=[(1,0),(0,1)], V=[(10,0),(0,10)]\n가중치 (0.670, 0.330) -> 출력 (6.70, 3.30)", fc=BLUE, fs=8.5)
    box(ax, 0.0, 0.7, 6.6, 1.4, "참조 K'=[(0,1),(1,0)], V'=[(0,5),(5,0)]로 교체\n가중치 (0.330, 0.670) -> 출력 (3.35, 1.65)", fc=GREEN, fs=8.5)
    ax.text(6.9, 3.6, "질의 q(내 위치의 요구)는 그대로", fontsize=9)
    ax.text(6.9, 1.4, "읽어 오는 값은 참조 이미지의 것", fontsize=9)
    save(fig, "01_diag_attn")


# 17 conditioning map ------------------------------------------------------------------------------------------------------------
def d_cond():
    fig, ax = plt.subplots(figsize=(14, 5.4))
    blank(ax, (0, 14), (0, 5.4))
    box(ax, 5.2, 1.7, 3.6, 2.0, "생성 함수 f\n(diffusion / flow)\n입력: 랜덤 z + 조건", fc=YELLOW, fs=10, bold=True)
    ax.text(7, 5.1, "슬라이드가 보여 준 조건(control) 방식들: 랜덤 입력은 언제나 남는다", ha="center", fontsize=10, fontweight="bold")
    conds = [
        (0.1, 3.9, "클래스 이름\n(p.17)", GRAY),
        (0.1, 2.6, "텍스트 프롬프트\n(p.18, 35, 36)", BLUE),
        (0.1, 1.3, "참조 이미지의 스타일\n(Visual Style Prompting p.40-44)", GREEN),
        (0.1, 0.0, "엣지/키포인트/깊이 이미지\n(ControlNet p.46)", ORANGE),
        (10.0, 3.9, "개념을 담은 몇 장의 사진\n(DreamBooth / DCO / MuDI p.47-49)", PURPLE),
        (10.0, 2.3, "편집된 프롬프트 + 고정된 어텐션\n(Prompt-to-Prompt p.35)", BLUE),
        (10.0, 0.7, "프롬프트를 단계적으로 추가\n(multi-step, p.36-37)", GRAY),
    ]
    for x, y, t, c in conds:
        box(ax, x, y, 3.9, 0.95, t, fc=c, fs=8)
        if x < 5:
            arrow(ax, x + 3.9, y + 0.47, 5.2, 2.7 + (y - 2) * 0.1)
        else:
            arrow(ax, x, y + 0.47, 8.8, 2.7 + (y - 2) * 0.1)
    save(fig, "01_diag_cond")


# 18 generative families comparison -----------------------------------------------------------------------------------------------
def d_families():
    fig, ax = plt.subplots(figsize=(14, 4.8))
    blank(ax, (0, 14), (0, 4.8))
    cols = [
        ("자기회귀", "조각 하나씩\n앞의 것을 조건으로\n확률 분포에서 뽑기", "텍스트(GPT류)", BLUE),
        ("VAE", "인코더-디코더\nz ~ N(0,1) 에서 디코드", "압축/잠재 공간", GREEN),
        ("GAN", "생성자 vs 판별자\n한 번에 생성", "빠르나 학습 불안정", ORANGE),
        ("Diffusion", "노이즈를 단계적으로 제거\nscore/노이즈 예측", "품질, 안정 학습", YELLOW),
        ("Flow matching", "노이즈->데이터 속도장\n직선이면 소수 step", "diffusion의 발전형", PURPLE),
    ]
    for i, (n, d, e, c) in enumerate(cols):
        x = 0.2 + i * 2.8
        box(ax, x, 3.3, 2.6, 0.9, n, fc=c, fs=10, bold=True)
        box(ax, x, 1.7, 2.6, 1.4, d, fc="white", fs=8)
        box(ax, x, 0.5, 2.6, 0.9, e, fc="#f5f5f5", fs=8)
    ax.text(7, 4.55, "생성 모델의 다섯 계열: 모두 \"랜덤성 + 학습된 함수 -> 데이터 분포\"의 다른 구현", ha="center", fontsize=10, fontweight="bold")
    save(fig, "01_diag_families")


# 19 rule vs data vs generative I/O ------------------------------------------------------------------------------------------------------
def d_io():
    fig, ax = plt.subplots(figsize=(14, 4.6))
    blank(ax, (0, 14), (0, 4.6))
    rows = [
        ("규칙 기반 (p.11-12)", "빨간 픽셀 수", "사람이 쓴 규칙\nif 빨강 > 임계값", "stop", GRAY),
        ("데이터 기반 판별 (p.13-15 왼쪽)", "이미지 x", "학습된 f(x)\n(파라미터 수백만~)", "라벨 \"mushroom\"", BLUE),
        ("데이터 기반 생성 (p.15-18)", "랜덤 z (+조건 c)", "학습된 f(z, c)", "새 이미지", GREEN),
    ]
    for i, (n, a, f, o, c) in enumerate(rows):
        y = 3.2 - i * 1.5
        ax.text(0.1, y + 0.55, n, fontsize=9, fontweight="bold", va="center")
        box(ax, 3.8, y, 2.4, 1.0, a, fc="white", fs=8.5)
        box(ax, 7.0, y, 3.0, 1.0, f, fc=c, fs=8.5)
        box(ax, 10.8, y, 2.8, 1.0, o, fc="white", fs=8.5)
        arrow(ax, 6.2, y + 0.5, 7.0, y + 0.5)
        arrow(ax, 10.0, y + 0.5, 10.8, y + 0.5)
    ax.text(7, 4.4, "세 가지 \"함수\": 누가 함수를 정하고, 입력과 출력은 무엇인가", ha="center", fontsize=10, fontweight="bold")
    save(fig, "01_diag_io")


ALL = [d_fit, d_dist, d_softmax, d_ar, d_vae, d_gan, d_noising2d, d_score, d_schedule, d_flow, d_cfg, d_latent, d_fid, d_bias, d_coursemap, d_attn, d_cond, d_families, d_io]

if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for f in ALL:
        if which == "all" or f.__name__ == which or f.__name__[2:] == which:
            f()
