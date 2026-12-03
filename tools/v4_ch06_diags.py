#!/usr/bin/env python
"""Chapter 06 (World Models for RL) own diagrams for textbook v4 (matplotlib).

Usage: python -P tools/v4_ch06_diags.py [name ...]   (default: all)
Outputs Multimodal/textbook_v4/figures/06_diag_<name>.png (each <= ~800 KB). Numbers printed to stdout are the
ones quoted in the chapter text (toy calculations are the author's own: tag (일)).
"""
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4", "figures")
BL, GR, OR, RD, PU, GY = "#cfe3f7", "#d5efd5", "#fde3c2", "#f8d0d0", "#e5dcf3", "#eeeeee"


def save(fig, name):
    p = os.path.join(FIG, f"06_diag_{name}.png")
    fig.savefig(p, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(name, os.path.getsize(p) // 1024, "KB")


def box(ax, x, y, w, h, text, fc=BL, fs=10, ec="#333", bold=False, lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")


def arr(ax, x0, y0, x1, y1, text=None, fs=9, color="#333", rad=0.0, ls="-", tx=0, ty=0.12):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14, color=color, lw=1.4,
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls))
    if text:
        ax.text((x0 + x1) / 2 + tx, (y0 + y1) / 2 + ty, text, ha="center", va="bottom", fontsize=fs, color=color)


def canvas(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, xl)
    ax.set_ylim(0, yl)
    ax.axis("off")
    return fig, ax


def conv(i, o, k):
    return i * o * k * k + o


def parts():
    vae = {"conv1 3->32 k4": conv(3, 32, 4), "conv2 32->64 k4": conv(32, 64, 4), "conv3 64->128 k4": conv(64, 128, 4),
           "conv4 128->256 k4": conv(128, 256, 4), "fc mu 1024->32": 1024 * 32 + 32, "fc logvar 1024->32": 1024 * 32 + 32,
           "fc dec 32->1024": 32 * 1024 + 1024, "deconv1 1024->128 k5": conv(1024, 128, 5), "deconv2 128->64 k5": conv(128, 64, 5),
           "deconv3 64->32 k6": conv(64, 32, 6), "deconv4 32->3 k6": conv(32, 3, 6)}
    lstm = 4 * 256 * (32 + 3 + 256) + 4 * 256
    mdn = 256 * (3 * 5 * 32) + 3 * 5 * 32
    ctrl = (32 + 256) * 3 + 3
    return vae, lstm, mdn, ctrl


def d_params():
    vae, lstm, mdn, ctrl = parts()
    sv = sum(vae.values())
    print("VAE", sv, "LSTM", lstm, "MDN head", mdn, "MDN-RNN", lstm + mdn, "C", ctrl, "total", sv + lstm + mdn + ctrl)
    assert sv == 4348547 and lstm + mdn == 422368 and ctrl == 867
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2), gridspec_kw={"width_ratios": [2.2, 1.2, 1]})
    names = list(vae.keys())
    vals = [vae[k] for k in names]
    axs[0].barh(names[::-1], vals[::-1], color="#6baed6")
    for i, v in enumerate(vals[::-1]):
        axs[0].text(v, i, f" {v:,}", va="center", fontsize=8)
    axs[0].set_title(f"V (ConvVAE, z=32): 합계 {sv:,}", fontsize=10)
    axs[0].set_xlim(0, 4.3e6)
    axs[0].tick_params(labelsize=8)
    axs[1].barh(["MDN 머리\n256->480", "LSTM\n(35+256)->256 x4"], [mdn, lstm], color=["#fd8d3c", "#fdae6b"])
    for i, v in enumerate([mdn, lstm]):
        axs[1].text(v, i, f" {v:,}", va="center", fontsize=8)
    axs[1].set_title(f"M (MDN-RNN): 합계 {lstm + mdn:,}", fontsize=10)
    axs[1].set_xlim(0, 4.2e5)
    axs[1].tick_params(labelsize=8)
    axs[2].barh(["W_c (288x3)", "b_c (3)"], [288 * 3, 3], color="#74c476")
    for i, v in enumerate([288 * 3, 3]):
        axs[2].text(v, i, f" {v}", va="center", fontsize=8)
    axs[2].set_title(f"C (선형 1층): 합계 {ctrl}", fontsize=10)
    axs[2].set_xlim(0, 1100)
    axs[2].tick_params(labelsize=8)
    fig.suptitle("논문 표의 파라미터 수를 층 구조에서 다시 맞춰 본 결과 (일: 직접 계산, 세 값 모두 정확히 일치)", fontsize=11)
    save(fig, "param_check")


def d_shapes():
    fig, ax = canvas(14, 7.0, 14, 7.0)
    box(ax, 0.2, 4.6, 2.0, 1.2, "관측 o_t\n64x64x3\n(=12,288개 값)", GY)
    box(ax, 3.0, 4.4, 2.6, 1.6, "V: ConvVAE 인코더\n4x Conv(stride 2)\n-> mu, sigma (각 32)", BL, bold=True)
    box(ax, 6.4, 4.6, 1.8, 1.2, "z_t\n32차원", BL, bold=True)
    box(ax, 3.0, 2.3, 2.6, 1.3, "(학습 때만) 디코더\n-> 재구성 64x64x3", GY, fs=9)
    box(ax, 6.0, 2.0, 2.8, 1.6, "M: LSTM 256\n입력 [z_t(32), a_t(3)]\n+ h_(t-1)(256)", OR, bold=True)
    box(ax, 9.4, 2.0, 2.2, 1.6, "MDN 머리\n256 -> 480\n(5혼합 x 32차원 x 3)", OR)
    box(ax, 9.4, 4.4, 2.2, 1.2, "다음 z' 의 분포\n-> tau로 샘플", OR, fs=9)
    box(ax, 6.0, 0.2, 2.8, 1.0, "h_t 256차원 (기억)", OR)
    box(ax, 9.4, 0.2, 2.2, 1.0, "C: [z_t, h_t] 288\n-> 선형 -> 행동 3", GR, bold=True)
    box(ax, 12.1, 0.2, 1.7, 1.0, "a_t\n조향/가속/브레이크", GR, fs=8)
    box(ax, 12.0, 4.6, 1.8, 1.2, "환경\n(게임/시뮬레이터)", GY)
    arr(ax, 2.2, 5.2, 3.0, 5.2)
    arr(ax, 5.6, 5.2, 6.4, 5.2)
    arr(ax, 7.3, 4.6, 7.3, 3.6, "z_t", tx=0.35, ty=-0.1)
    arr(ax, 4.3, 4.4, 4.3, 3.6, "z에서 복원", fs=8, tx=0.6)
    arr(ax, 8.8, 2.8, 9.4, 2.8)
    arr(ax, 10.5, 3.6, 10.5, 4.4)
    arr(ax, 7.4, 2.0, 7.4, 1.2, "h_t", tx=0.3, ty=-0.1)
    arr(ax, 8.8, 0.7, 9.4, 0.7)
    arr(ax, 11.6, 0.7, 12.1, 0.7)
    arr(ax, 12.95, 1.2, 12.95, 4.6, "행동 a_t -> 환경", fs=9, tx=-0.75, ty=0.1)
    ax.plot([12.9, 12.9, 1.2], [5.8, 6.35, 6.35], ls="--", color="#777", lw=1.3)
    arr(ax, 1.2, 6.35, 1.2, 5.8, None, ls="--", color="#777")
    ax.text(7.2, 6.4, "다음 관측 o_(t+1) (점선): 환경이 행동 결과를 돌려준다", fontsize=8, color="#777", ha="center")
    arr(ax, 8.2, 4.95, 9.9, 1.2, None, rad=0.1, color="#2a7a2a")
    ax.text(0.2, 3.5, "파란색 V: 눈 (큰 모델, 풍부한 손실)\n주황색 M: 기억과 예측 (중간 모델)\n초록색 C: 손발 (867개 파라미터)\n초록 화살표: z_t 가 C로 직접 들어감", fontsize=9, va="top")
    ax.text(7, 6.9, "에이전트 V+M+C의 데이터 흐름과 텐서 모양 (CarRacing 설정, 논문 부록 값)", fontsize=12, ha="center", fontweight="bold")
    save(fig, "shapes")


def d_pipeline():
    fig, ax = canvas(14, 5.2, 14, 5.2)
    xs = [0.2, 3.0, 5.8, 8.6, 11.3]
    items = [("1. 데이터 수집", "무작위 정책으로\n환경 10,000 에피소드\n(관측 + 행동 저장)", GY),
             ("2. V 학습", "ConvVAE (1 epoch)\n손실: 재구성(L2)+KL\n보상 정보 안 씀", BL),
             ("3. 전 프레임 -> z", "학습된 V로 모든 프레임을\nz 로 변환 (V 고정)", BL),
             ("4. M 학습", "MDN-RNN (20 epoch)\nteacher forcing\n손실: 다음 z 의 NLL", OR),
             ("5. C 학습", "CMA-ES: 후보 64개 x\n각 16번 rollout\n보상 평균 = 적합도", GR)]
    for x, (t, d, c) in zip(xs, items):
        box(ax, x, 1.7, 2.5, 2.4, f"{t}\n\n{d}", c, fs=9)
    for i in range(4):
        arr(ax, xs[i] + 2.5, 2.9, xs[i + 1], 2.9)
    ax.text(0.2, 1.2, "1-4단계는 정답(라벨)이 필요 없는 자기지도 학습이고, 보상은 5단계에서만 쓰인다 (논문)", fontsize=10)
    ax.text(0.2, 0.7, "꿈 학습(VizDoom)은 5단계의 환경을 'M으로 만든 가상 환경'으로 바꾸고, M은 다음 z 외에 죽음(done)도 예측한다 (논문 4.2절)", fontsize=10)
    ax.text(0.2, 0.2, "각 모델은 따로 학습한다 (논문 각주: 원리상 end-to-end 도 가능, 따로 학습해도 충분했고 각 1시간 미만/GPU 1장)", fontsize=10)
    ax.text(7, 4.9, "World Models 학습 5단계 (CarRacing)", fontsize=12, ha="center", fontweight="bold")
    save(fig, "pipeline")


def d_compress():
    rng = np.random.RandomState(0)
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8), gridspec_kw={"width_ratios": [1.2, 0.5, 1.6]})
    img = np.full((16, 16, 3), [0.4, 0.8, 0.4])
    img[:, 6:10] = [0.4, 0.4, 0.4]
    img[13:15, 7:9] = [0.9, 0.1, 0.1]
    img = img + rng.uniform(-0.04, 0.04, img.shape)
    axs[0].imshow(np.clip(img, 0, 1))
    axs[0].set_xticks([])
    axs[0].set_yticks([])
    axs[0].set_title("입력: 64x64x3 = 12,288개 숫자\n(그림은 16x16으로 줄인 모형)", fontsize=10)
    axs[1].axis("off")
    axs[1].annotate("", xy=(0.95, 0.5), xytext=(0.05, 0.5), arrowprops=dict(arrowstyle="-|>", lw=2))
    axs[1].text(0.5, 0.62, "인코더", ha="center", fontsize=10)
    axs[1].text(0.5, 0.35, "12,288 / 32\n= 384배 압축", ha="center", fontsize=9)
    z = np.random.RandomState(3).randn(32)
    axs[2].bar(range(32), z, color="#6baed6")
    axs[2].set_title("z: 32개 숫자 (예시 값은 임의)", fontsize=10)
    axs[2].set_xlabel("z의 성분 번호")
    fig.suptitle("압축 병목: 길 위치, 자동차 같은 '행동에 필요한 것'만 남고 풀 무늬 같은 디테일은 사라진다 (일: 직접 그린 모형)", fontsize=10)
    save(fig, "compress")


def d_mdn():
    def g(x, m, s):
        return np.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))
    pi = (0.7, 0.3)
    mu = (-1, 2)
    sg = (0.5, 0.5)
    mean = 0.7 * -1 + 0.3 * 2
    var = sum(p * (s * s + m * m) for p, m, s in zip(pi, mu, sg)) - mean ** 2
    sd = math.sqrt(var)

    def mix(x):
        return pi[0] * g(x, mu[0], sg[0]) + pi[1] * g(x, mu[1], sg[1])

    def single(x):
        return g(x, mean, sd)
    print("mean", mean, "var", var, "sd", sd)
    for x in (-1, mean, 2):
        print("x=%.1f mix %.3f single %.3f" % (x, mix(x), single(x)))
    xs = np.linspace(-3.5, 4.5, 400)
    fig, ax = plt.subplots(figsize=(8.5, 4))
    ax.plot(xs, mix(xs), lw=2.5, color="#d95f02", label="혼합 가우시안 (pi=0.7/0.3, mu=-1/+2, sigma=0.5)")
    ax.plot(xs, single(xs), lw=2.5, color="#1b9e77", ls="--", label=f"평균·분산을 맞춘 단일 가우시안 (평균 {mean:.1f}, 표준편차 {sd:.3f})")
    for x in (-1, mean, 2):
        ax.plot([x], [mix(x)], "o", color="#d95f02")
        ax.plot([x], [single(x)], "s", color="#1b9e77")
    ax.annotate(f"단일: {single(mean):.3f}\n혼합: {mix(mean):.3f}\n(존재하지 않는 중간)", xy=(mean, single(mean)), xytext=(0.9, 0.5), arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.set_xlabel("다음 z 의 값 (1차원 장난감)")
    ax.set_ylabel("확률 밀도")
    ax.legend(fontsize=8, loc="upper right")
    ax.set_title("왜 '혼합'인가: 갈래가 둘이면 단일 가우시안은 중간에 가장 큰 밀도를 준다 (일: 계산)", fontsize=10)
    save(fig, "mdn_toy")


def d_temp():
    pi = np.array([0.7, 0.3])
    lg = np.array([2, 1, 0.0])
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    taus = [0.5, 1.0, 2.0]
    w = 0.25
    for k, t in enumerate(taus):
        q = pi ** (1 / t)
        q = q / q.sum()
        print("pi tau", t, q.round(3))
        axs[0].bar(np.arange(2) + (k - 1) * w, q, w, label=f"tau={t}")
        for i, v in enumerate(q):
            axs[0].text(i + (k - 1) * w, v + .01, f"{v:.3f}", ha="center", fontsize=8)
    axs[0].set_xticks([0, 1])
    axs[0].set_xticklabels(["갈래 1 (pi=0.7)", "갈래 2 (pi=0.3)"])
    axs[0].legend()
    axs[0].set_ylim(0, 1)
    axs[0].set_title("혼합 가중치 pi^(1/tau) 를 정규화 (일: 계산)", fontsize=10)
    for k, t in enumerate(taus):
        e = np.exp(lg / t)
        p = e / e.sum()
        print("softmax tau", t, p.round(3))
        axs[1].bar(np.arange(3) + (k - 1) * w, p, w, label=f"tau={t}")
        for i, v in enumerate(p):
            axs[1].text(i + (k - 1) * w, v + .01, f"{v:.3f}", ha="center", fontsize=8)
    axs[1].set_xticks([0, 1, 2])
    axs[1].set_xticklabels(["곧장", "약간 휨", "크게 휨"])
    axs[1].legend()
    axs[1].set_ylim(0, 1)
    axs[1].set_title("softmax(logit/tau), logit=[2,1,0] (일: 계산)", fontsize=10)
    fig.suptitle("온도 tau가 높을수록 드문 결과가 더 자주 뽑힌다: 낮은 tau 는 쉬운 꿈, 높은 tau 는 악몽", fontsize=11)
    save(fig, "temperature")


def d_table2():
    tau = [0.10, 0.50, 1.00, 1.15, 1.30]
    v = [2086, 2060, 1145, 918, 732]
    ve = [140, 277, 690, 546, 269]
    a = [193, 196, 868, 1092, 753]
    ae = [58, 50, 511, 556, 139]
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    x = np.arange(5)
    ax.errorbar(x - 0.05, v, ve, fmt="o-", color="#d95f02", capsize=3, label="꿈(가상 환경) 점수")
    ax.errorbar(x + 0.05, a, ae, fmt="s-", color="#1b9e77", capsize=3, label="실제 환경 점수")
    ax.axhline(210, color="gray", ls=":")
    ax.text(4.1, 225, "무작위 정책 210", fontsize=8, color="gray", ha="right")
    ax.axhline(820, color="purple", ls=":")
    ax.text(4.1, 835, "리더보드 820", fontsize=8, color="purple", ha="right")
    ax.axhline(750, color="red", ls="--", lw=0.8)
    ax.text(-0.3, 700, "'해결' 기준 750", fontsize=8, color="red")
    ax.set_xticks(x)
    ax.set_xticklabels([str(t) for t in tau])
    ax.set_xlabel("온도 tau")
    ax.set_ylabel("생존 시간 (time step)")
    ax.legend(fontsize=9)
    ax.set_title("Take Cover: tau 가 낮으면 꿈 점수는 높지만 실제 점수는 무작위 수준 (논문 Table 2)", fontsize=10)
    save(fig, "table2_plot")


def d_table1():
    names = ["DQN", "A3C\n(continuous)", "A3C\n(discrete)", "leaderboard\n(unpublished)", "V only\n(z)", "V only\n+hidden", "Full\n(z+h)"]
    m = [343, 591, 652, 838, 632, 788, 906]
    s = [18, 45, 10, 11, 251, 141, 21]
    col = ["#bbbbbb"] * 4 + ["#6baed6", "#6baed6", "#fd8d3c"]
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    ax.bar(range(7), m, yerr=s, color=col, capsize=4)
    for i, (a, b) in enumerate(zip(m, s)):
        ax.text(i, a + b + 12, f"{a}±{b}", ha="center", fontsize=9)
    ax.axhline(900, color="red", ls="--", lw=1)
    ax.text(-0.4, 915, "'해결' 기준: 평균 900 (논문 각주)", color="red", fontsize=8)
    ax.set_xticks(range(7))
    ax.set_xticklabels(names, fontsize=8)
    ax.set_ylim(0, 1150)
    ax.set_ylabel("평균 점수 (100개 무작위 트랙)")
    ax.set_title("CarRacing 점수와 표준편차: 막대 위 선이 길수록 불안정 (슬라이드 p18 = 논문 Table 1)", fontsize=10)
    save(fig, "table1_bars")


def d_dream_real():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.0))
    for ax in axs:
        ax.set_xlim(0, 7)
        ax.set_ylim(0, 6)
        ax.axis("off")
    ax = axs[0]
    ax.set_title("진짜 환경에서 학습 (렌더링 필요)", fontsize=11, fontweight="bold")
    box(ax, 0.2, 4.4, 2.2, 1.0, "진짜 환경\n(게임 엔진)", GY)
    box(ax, 0.2, 2.6, 2.2, 1.0, "V: 이미지 -> z", BL)
    box(ax, 3.0, 2.6, 1.8, 1.0, "M: h 갱신", OR)
    box(ax, 3.0, 0.8, 3.6, 1.0, "C: [z,h] -> 행동 a", GR)
    arr(ax, 1.3, 4.4, 1.3, 3.6, "관측(그림)", tx=0.5, ty=-0.1)
    arr(ax, 2.4, 3.1, 3.0, 3.1)
    arr(ax, 1.9, 2.6, 3.4, 1.8)
    arr(ax, 3.9, 2.6, 4.2, 1.8)
    arr(ax, 5.8, 1.8, 2.4, 4.8, "행동 a -> 환경", rad=0.3, tx=1.2, ty=0.3)
    ax.text(0.2, 0.2, "매 step 게임 엔진이 화면을 그려야 함 (느리고 비쌈)", fontsize=9)
    ax = axs[1]
    ax.set_title("꿈 속에서 학습 (렌더링 없음, V 불필요)", fontsize=11, fontweight="bold")
    box(ax, 0.2, 2.6, 2.6, 1.3, "M (+tau): 다음 z', done\n예측해 샘플", OR, bold=True)
    box(ax, 0.2, 0.8, 2.6, 1.0, "C: [z,h] -> 행동 a", GR)
    arr(ax, 1.5, 2.6, 1.5, 1.8, "z', h", tx=0.4, ty=-0.1)
    arr(ax, 2.8, 1.3, 4.0, 3.2, "a를 M에 넣음", rad=-0.3, tx=0.8)
    box(ax, 4.0, 2.7, 2.7, 1.2, "다음 상상 step\n(done 도 M이 예측)", GY)
    ax.text(0.2, 0.15, "게임 엔진 없이 잠재 공간(z,h)에서 반복: GPU로 빠르게, 병렬로", fontsize=9)
    fig.suptitle("진짜 학습 vs 꿈 학습: 달라지는 것은 '다음 관측을 누가 만드는가' 뿐이다", fontsize=11)
    save(fig, "dream_vs_real")


def d_compound():
    H = np.arange(0, 31)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    for e, c in [(0.02, "#74c476"), (0.05, "#fd8d3c"), (0.10, "#e31a1c")]:
        axs[0].plot(H, (1 + e) ** H, color=c, lw=2, label=f"1 step 오차 {int(e * 100)}%")
    for h in (1, 5, 10, 20):
        print("1.05^%d = %.3f" % (h, 1.05 ** h))
    axs[0].set_xlabel("상상한 step 수 H")
    axs[0].set_ylabel("오차 배율 (1+e)^H")
    axs[0].legend()
    axs[0].set_title("오차가 곱셈으로 불어난다는 단순 모형 (일)", fontsize=10)
    rng = np.random.RandomState(1)
    t = np.arange(0, 41)
    real = np.sin(t / 6.0)
    axs[1].plot(t, real, "k", lw=2, label="실제 환경의 궤적")
    for k in range(4):
        d = np.cumsum(rng.randn(41) * 0.12) + real
        d[0] = real[0]
        axs[1].plot(t, d, lw=1.2, alpha=0.8, label="꿈 궤적" if k == 0 else None, color="#d95f02")
    axs[1].set_xlabel("step")
    axs[1].set_title("같은 시작점에서 출발한 꿈은 점점 현실에서 멀어진다 (개념도)", fontsize=10)
    axs[1].legend()
    fig.suptitle("모델 오차 누적(compounding error): 꿈이 길수록 믿기 어렵다 (일: 직접 만든 모형, 논문 수치 아님)", fontsize=10)
    save(fig, "compound")


def d_es():
    def f(w):
        return -(w - 2.0) ** 2
    rng = np.random.RandomState(7)
    mean, sd = 0.0, 1.0
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2), sharey=True)
    xs = np.linspace(-3, 5, 200)
    for g in range(3):
        pop = mean + sd * rng.randn(8)
        fit = f(pop)
        idx = np.argsort(-fit)[:4]
        new = pop[idx].mean()
        print("gen", g, "mean %.3f" % mean, "pop", pop.round(2), "top4", pop[idx].round(2), "new mean %.3f" % new)
        axs[g].plot(xs, f(xs), "k", lw=1.2)
        axs[g].plot(pop, fit, "o", color="#9ecae1")
        axs[g].plot(pop[idx], fit[idx], "o", color="#e6550d", label="상위 4개 (엘리트)")
        axs[g].axvline(mean, color="gray", ls="--")
        axs[g].axvline(new, color="#e6550d")
        axs[g].set_title(f"세대 {g}: 평균 {mean:.2f} -> {new:.2f}", fontsize=10)
        axs[g].set_xlabel("컨트롤러 파라미터 w (1개짜리 장난감)")
        mean = new
        sd *= 0.8
    axs[0].set_ylabel("적합도 = 누적 보상")
    axs[0].legend(fontsize=8)
    fig.suptitle("진화 전략(ES)의 감각: 후보를 뿌려 점수를 재고 좋은 쪽으로 평균을 옮긴다 (일: 단순화한 장난감, 실제는 CMA-ES)", fontsize=9)
    save(fig, "es_toy")


def d_exploit():
    x = np.linspace(-3, 3, 600)
    true = -(x - 0.5) ** 2 + 3
    model = true + 8.0 * np.exp(-((x + 2.0) / 0.25) ** 2)
    xb = x[np.argmax(model)]
    print("model argmax x=%.2f model %.2f true %.2f; true argmax x=%.2f true %.2f" % (xb, model.max(), np.interp(xb, x, true), x[np.argmax(true)], true.max()))
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.plot(x, true, "k", lw=2, label="진짜 환경의 기대 점수")
    ax.plot(x, model, color="#d95f02", lw=2, ls="--", label="월드 모델이 예측한 기대 점수")
    ax.plot([xb], [model.max()], "o", color="#d95f02", ms=10)
    ax.plot([xb], [np.interp(xb, x, true)], "ko", ms=8)
    ax.annotate("정책이 찾은 '꿈의 허점'\n(모델은 높게, 현실은 낮게)", xy=(xb, model.max()), xytext=(-0.5, 5.2), arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.set_xlabel("정책의 행동 방식 (1차원으로 단순화)")
    ax.set_ylabel("기대 점수")
    ax.legend(loc="lower right", fontsize=9)
    ax.set_title("Cheating: 정책이 모델이 틀리는 곳을 찾아 점수를 올린다 (일: 개념 장난감)", fontsize=10)
    save(fig, "exploit_toy")


def d_mbrl():
    fig, ax = canvas(14, 6.4, 14, 6.4)
    ax.text(7, 6.15, "월드 모델을 RL에 쓰는 네 가지 방법 (이 장의 논문은 1, 2번. 3, 4번은 슬라이드 밖 확장)", fontsize=11, ha="center", fontweight="bold")
    rows = [("1) 특징 추출기", "모델의 내부 상태(z,h)를\n정책의 입력으로 쓴다", "World Models의 V+M -> C\n(CarRacing 906점)", BL),
            ("2) 시뮬레이터 (꿈)", "모델이 만든 가상 환경에서\n정책을 학습한다", "World Models VizDoom,\nDyna 계열(일)", OR),
            ("3) 행동 직전 계획", "모델 안에서 여러 행동열을 시험해\n최선을 고른다", "PlaNet(CEM 계획), MuZero(트리 탐색)", GR),
            ("4) 상상 속 기울기", "상상 궤적 위로 가치의 기울기를\n역전파해 정책을 학습한다", "Dreamer 계열\n(잠재 상상)", PU)]
    for i, (a, b, c, col) in enumerate(rows):
        y = 4.6 - i * 1.4
        box(ax, 0.2, y, 3.0, 1.1, a, col, fs=11, bold=True)
        box(ax, 3.4, y, 5.2, 1.1, b, col, fs=10)
        box(ax, 8.8, y, 5.0, 1.1, c, col, fs=9)
    ax.text(0.2, 0.2, "공통점: 실제 환경과의 상호작용은 '모델을 만들 데이터'를 모으는 데 쓰고, 정책 개선은 모델 안에서 많이 한다. 공통 위험: 모델 오차 누적과 정책의 모델 착취.", fontsize=9)
    save(fig, "mbrl_map")


def d_dreamer():
    fig, ax = canvas(14, 5.6, 14, 5.6)
    box(ax, 0.2, 3.6, 2.6, 1.3, "실제 환경\n행동 -> 관측, 보상", GY, bold=True)
    box(ax, 3.4, 3.6, 2.6, 1.3, "경험 버퍼\n(replay)", GY)
    box(ax, 6.6, 3.6, 3.0, 1.3, "월드 모델 학습\n관측 복원 + 보상 예측\n+ 다음 잠재 상태 예측", OR, bold=True)
    box(ax, 10.2, 3.6, 3.4, 1.3, "잠재 상상 (imagination)\n버퍼의 상태에서 출발해\n정책으로 H step 굴림", PU, bold=True)
    box(ax, 10.2, 1.4, 3.4, 1.3, "행동자(actor)/비평자(critic)\n상상 궤적의 보상 합으로 학습", GR, bold=True)
    box(ax, 0.2, 1.4, 2.6, 1.3, "정책으로 행동 선택\n(잠재 상태 입력)", GR)
    arr(ax, 2.8, 4.25, 3.4, 4.25)
    arr(ax, 6.0, 4.25, 6.6, 4.25)
    arr(ax, 9.6, 4.25, 10.2, 4.25)
    arr(ax, 11.9, 3.6, 11.9, 2.7)
    arr(ax, 10.2, 2.05, 2.8, 2.05, "갱신된 정책을 환경에서 사용", tx=0, ty=0.1)
    arr(ax, 1.5, 2.7, 1.5, 3.6)
    ax.text(0.2, 0.7, "반복: (1) 환경에서 경험 모으기 -> (2) 월드 모델 학습 -> (3) 모델 안 상상으로 정책 학습 -> 다시 (1)", fontsize=10)
    ax.text(0.2, 0.2, "이 장 논문(World Models)의 기본 실험은 '한 번 수집 -> 모델 -> 정책'이고, Dreamer는 위 고리를 계속 돈다 (논문 5절의 iterative 절차와 같은 정신).", fontsize=9)
    ax.text(7, 5.35, "Dreamer형 학습 고리 (개념도, 슬라이드 밖 확장 - 일)", fontsize=12, ha="center", fontweight="bold")
    save(fig, "dreamer_loop")


def d_slidemap():
    fig, ax = canvas(14, 4.6, 14, 4.6)
    items = [("p2-p8", "무엇을 모델링하나\n(카페, 자전거, 타자,\nCarRacing)", GY), ("p9-p16", "에이전트 V+M+C\n(구조, rollout,\n파라미터)", BL),
             ("p17-p18", "V만으로는 부족\n(예측이 중요)\n점수 906", OR), ("p19-p24", "Dreaming\n(VizDoom, cheating,\n온도 tau)", PU), ("p25", "Takeaways\n(렌더링 적게,\n유용한 신호)", GR)]
    for i, (p, t, c) in enumerate(items):
        x = 0.2 + i * 2.8
        box(ax, x, 1.3, 2.5, 2.2, f"{p}\n\n{t}", c, fs=10)
        if i < 4:
            arr(ax, x + 2.5, 2.4, x + 2.8, 2.4)
    ax.text(0.2, 0.7, "큰 줄기: '필요한 것만 압축해 기억하고 -> 다음을 예측하고 -> 작은 정책이 행동한다 -> 그 예측 세계(꿈)에서 정책을 훈련한다'", fontsize=10)
    ax.text(0.2, 0.2, "각 덩어리의 질문: 무엇을 담나? -> 어떻게 만드나? -> 정말 도움이 되나? -> 꿈에서도 되나? -> 그래서 무엇을 배우나?", fontsize=10)
    ax.text(7, 4.2, "슬라이드 25쪽의 흐름 (일: 직접 그린 지도)", fontsize=12, ha="center", fontweight="bold")
    save(fig, "slidemap")


def d_rollout_toy():
    W = np.array([0.5, -0.2, 0.3, 0.1])
    b = 0.05
    Wh = np.array([[0.5, 0.0], [0.0, 0.5]])
    Wz = np.array([[0.3, 0.1], [-0.2, 0.4]])
    wa = np.array([0.2, -0.1])
    zs = [np.array([0.2, -1.0]), np.array([0.6, -0.5]), np.array([1.0, 0.0])]
    rewards = [0.5, 0.4, 0.8]
    h = np.zeros(2)
    rows = []
    R = 0
    for t, (z, r) in enumerate(zip(zs, rewards)):
        x = np.concatenate([z, h])
        pre = float(W @ x + b)
        a = float(np.tanh(pre))
        hn = np.tanh(Wh @ h + Wz @ z + wa * a)
        R += r
        rows.append((t, z.copy(), h.copy(), pre, a, r, R, hn.copy()))
        print("t", t, "z", z, "h", h.round(3), "pre %.3f" % pre, "a %.3f" % a, "h_new", hn.round(3), "R", R)
        h = hn
    fig, ax = canvas(13.5, 3.6, 13.5, 4.2)
    hdr = ["t", "z_t (V가 준 값)", "h_t (M의 기억)", "W_c[z h]+b_c", "a_t = tanh(...)", "보상 r", "누적 보상", "h_(t+1)"]
    cx = [0.3, 1.1, 3.4, 5.8, 8.0, 9.8, 10.9, 12.0]
    for x, t in zip(cx, hdr):
        ax.text(x, 3.7, t, fontsize=9, fontweight="bold")
    for i, (t, z, hh, pre, a, r, R_, hn) in enumerate(rows):
        y = 2.9 - i * 0.8
        vals = [str(t), f"({z[0]:.1f}, {z[1]:.1f})", f"({hh[0]:.3f}, {hh[1]:.3f})", f"{pre:.3f}", f"{a:.3f}", f"{r:.1f}", f"{R_:.1f}", f"({hn[0]:.3f}, {hn[1]:.3f})"]
        for x, v in zip(cx, vals):
            ax.text(x, y, v, fontsize=9)
    ax.text(0.3, 0.35, "장난감 설정: z 2차원, h 2차원, 행동 1개. W_c=[0.5,-0.2,0.3,0.1], b_c=0.05, h 갱신은 tanh(0.5h + [[.3,.1],[-.2,.4]] z + [0.2,-0.1] a) (실제 LSTM 아님). 한 줄 = rollout 코드의 while 한 바퀴.", fontsize=8)
    save(fig, "rollout_toy")


ALL = {"params": d_params, "shapes": d_shapes, "pipeline": d_pipeline, "compress": d_compress, "mdn": d_mdn, "temp": d_temp,
       "table2": d_table2, "table1": d_table1, "dream_real": d_dream_real, "compound": d_compound, "es": d_es, "exploit": d_exploit,
       "mbrl": d_mbrl, "dreamer": d_dreamer, "slidemap": d_slidemap, "rollout": d_rollout_toy}

if __name__ == "__main__":
    want = sys.argv[1:] or list(ALL)
    for k in want:
        ALL[k]()
