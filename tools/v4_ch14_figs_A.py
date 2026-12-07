#!/usr/bin/env python
"""Chapter 14 (review lecture) part A: own diagrams. Run: python -P tools/v4_ch14_figs_A.py
Writes only NEW files into Multimodal/textbook_v4/figures/ (skips a file that already exists).
  14_diag_implicit_classifier.png : completes the cropped slide p16 (implicit classifier) with a 1-D numeric toy.
"""
import os
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4", "figures")

for name in ("Malgun Gothic", "NanumGothic", "AppleGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break
plt.rcParams["axes.unicode_minus"] = False


def npdf(x, m, s=1.0):
    return math.exp(-((x - m) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def implicit_classifier():
    out = os.path.join(FIG, "14_diag_implicit_classifier.png")
    if os.path.exists(out) and "--force" not in __import__("sys").argv:
        print("exists, skipped:", out)
        return
    xs = [i / 100 for i in range(-500, 501)]
    p_z_c = [npdf(x, 2.0) for x in xs]                       # p(z | c): class c lives around +2
    p_z_nc = [npdf(x, -2.0) for x in xs]                      # p(z | not c): class "other" around -2
    p_z = [0.5 * a + 0.5 * b for a, b in zip(p_z_c, p_z_nc)]  # unconditional p(z), p(c)=0.5
    ratio = [a / b for a, b in zip(p_z_c, p_z)]               # p(z|c)/p(z)  (= p(c|z)/p(c))
    p_c_z = [0.5 * r for r in ratio]                          # p(c|z)

    fig = plt.figure(figsize=(12.5, 5.6), dpi=150)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.25], wspace=0.08)
    ax0 = fig.add_subplot(gs[0])
    ax0.axis("off")
    lines = [
        ("슬라이드 p16이 아래에서 잘린 식의 전체", 0.96, 13, "bold"),
        ("p(c | z)  =  p(c, z) / p(z)", 0.84, 13, "normal"),
        ("p(z | c)  =  p(z, c) / p(c)", 0.74, 13, "normal"),
        ("따라서", 0.64, 12, "normal"),
        ("p(z | c) / p(z)  =  p(z, c) / ( p(c) p(z) )", 0.55, 13, "normal"),
        ("                         =  p(c | z) / p(c)", 0.46, 13, "normal"),
        ("p(c)는 z와 무관한 상수이므로", 0.38, 12, "normal"),
        ("p(c | z)  ∝  p(z | c) / p(z)", 0.29, 13, "bold"),
        ("분자: conditional diffusion model (조건 c 넣음)", 0.20, 11, "normal"),
        ("분모: unconditional diffusion model (조건 비움)", 0.12, 11, "normal"),
        ("=> 분류기 없이 \"z가 c일 확률\"을 두 모델의 비로 얻는다", 0.03, 11, "normal"),
    ]
    for t, y, s, w in lines:
        ax0.text(0.0, y, t, fontsize=s, fontweight=w, va="center", transform=ax0.transAxes)

    ax = fig.add_subplot(gs[1])
    ax.plot(xs, p_z_c, color="#1f77b4", lw=2, label="p(z | c)  조건부 모델 (c = '오른쪽 군집')")
    ax.plot(xs, p_z, color="#7f7f7f", lw=2, label="p(z)  무조건 모델 (두 군집 혼합, p(c)=0.5)")
    ax.plot(xs, p_c_z, color="#d62728", lw=2.2, ls="--", label="p(c | z) = 0.5 x p(z|c)/p(z)  (암묵적 분류기)")
    zq = 0.5
    ax.scatter([zq], [0.5 * npdf(zq, 2) / (0.5 * npdf(zq, 2) + 0.5 * npdf(zq, -2))], color="#d62728", zorder=5)
    pc = npdf(zq, 2) / (0.5 * npdf(zq, 2) + 0.5 * npdf(zq, -2))
    ax.annotate("z = 0.5 에서\np(z|c)=%.3f, p(z)=%.3f\n비 = %.2f -> p(c|z) = %.2f" % (
        npdf(zq, 2), 0.5 * npdf(zq, 2) + 0.5 * npdf(zq, -2), pc, 0.5 * pc),
        xy=(zq, 0.5 * pc), xytext=(-4.8, 0.62), fontsize=10,
        arrowprops=dict(arrowstyle="->", color="#d62728"))
    ax.set_xlim(-5, 5)
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("z (1차원 토이)")
    ax.set_ylabel("밀도 / 확률")
    ax.set_title("(일: 직접 그린 도식) 두 모델의 비가 분류기가 된다", fontsize=12)
    ax.legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.0, 0.58))
    ax.grid(alpha=0.25)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print("wrote", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    implicit_classifier()
