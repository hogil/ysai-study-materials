#!/usr/bin/env python
"""Chapter 07 (Forcing, Week 8) self-made diagrams for textbook v4: figures/07_diag_*.png

Usage: python -P tools/v4_ch07_diags.py [all|<name>]   (python -P, not -I: matplotlib needs the user site)
All numbers are either read from the slides/papers (Table 1/2 of Self Forcing, arXiv 2506.08009) or are toy values
that the chapter text labels as such. Existing files are never overwritten (set CH07_FORCE=1 to regenerate OUR files).
"""
import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4", "figures")
FORCE = bool(os.environ.get("CH07_FORCE"))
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


# 1 --------------------------------------------------------------------------------------------------------------
def ar_orders():
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    ax = axes[0]
    blank(ax, (0, 4), (-0.7, 4.4))
    k = 1
    for r in range(4):
        for c in range(4):
            box(ax, c, 3 - r, 0.92, 0.92, str(k), fc=YELLOW if k <= 6 else "white", fs=9)
            k += 1
    ax.text(2, 4.25, "AR 이미지 (슬라이드 4)\n패치를 래스터 순서로 1개씩", ha="center", fontsize=10)
    ax.text(2, -0.5, "노란 칸 = 이미 만든 조각(과거), 흰 칸 = 아직 없음", ha="center", fontsize=8.5)
    ax = axes[1]
    blank(ax, (0, 6), (-0.7, 4.4))
    for i in range(5):
        box(ax, 0.1 + i * 1.15, 1.6, 1.0, 1.0, f"프레임\n{i+1}", fc=YELLOW if i < 3 else "white", fs=8.5)
        if i < 4:
            arrow(ax, 1.12 + i * 1.15, 2.1, 1.25 + i * 1.15, 2.1)
    ax.text(3, 4.25, "AR 비디오 (슬라이드 5)\n프레임을 시간 순서로 1개씩", ha="center", fontsize=10)
    ax.text(3, 0.7, "한 칸 = 프레임 1장 (그 안의 수천 개 토큰은 한꺼번에 만든다)", ha="center", fontsize=8.5)
    ax = axes[2]
    blank(ax, (0, 6), (-0.7, 4.4))
    acts = ["↑", "↑", "→", "↑", "↓"]
    for i in range(5):
        box(ax, 0.1 + i * 1.15, 2.7, 1.0, 0.8, acts[i], fc=ORANGE, fs=14)
        box(ax, 0.1 + i * 1.15, 1.3, 1.0, 1.0, f"프레임\n{i+1}", fc=YELLOW if i < 3 else "white", fs=8.5)
        arrow(ax, 0.6 + i * 1.15, 2.7, 0.6 + i * 1.15, 2.35, color="#b45f06")
    ax.text(3, 4.25, "월드 모델 (슬라이드 5, 6)\n사용자 입력(화살표)이 프레임마다 들어간다", ha="center", fontsize=10)
    ax.text(3, 0.6, "프레임 i는 1..i-1과 행동 1..i를 보고 만든다 (일: 도식)", ha="center", fontsize=8.5)
    save(fig, "07_diag_ar_orders")


# 2 --------------------------------------------------------------------------------------------------------------
def causal_masks():
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.6))
    n = 6
    m1 = np.tril(np.ones((n, n)))
    fr = np.repeat(np.arange(3), 2)
    m2 = (fr[None, :] <= fr[:, None]).astype(float)
    m3 = np.ones((n, n))
    titles = ["(a) 토큰 단위 causal (언어모델, 슬라이드 9)", "(b) 프레임 단위 block-causal (프레임 3장 x 토큰 2개)", "(c) 양방향 (DiT 통 생성)"]
    labs = ["Your journey starts with one step".split(), ["f1a", "f1b", "f2a", "f2b", "f3a", "f3b"], ["f1a", "f1b", "f2a", "f2b", "f3a", "f3b"]]
    for ax, m, t, lab in zip(axes, [m1, m2, m3], titles, labs):
        ax.imshow(m, cmap="YlGn", vmin=0, vmax=1.3)
        ax.set_xticks(range(n))
        ax.set_yticks(range(n))
        ax.set_xticklabels(lab, rotation=45, fontsize=8)
        ax.set_yticklabels(lab, fontsize=8)
        ax.set_xlabel("참조되는 쪽 (Key)", fontsize=9)
        ax.set_ylabel("보는 쪽 (Query)", fontsize=9)
        ax.set_title(t, fontsize=9.5)
        for i in range(n):
            for j in range(n):
                ax.text(j, i, "O" if m[i, j] else "x", ha="center", va="center", fontsize=8, color="#2d5a27" if m[i, j] else "#aa4444")
    fig.suptitle("O = 볼 수 있음, x = 가려짐(-inf). 프레임 단위 마스크에서는 같은 프레임 안의 토큰끼리는 서로 본다 (일: 도식)", fontsize=10)
    save(fig, "07_diag_causal_masks")


# 3 --------------------------------------------------------------------------------------------------------------
def tf_language():
    fig, ax = plt.subplots(figsize=(11, 4.2))
    blank(ax, (0, 11), (0, 4.6))
    cols = ["스텝 1", "스텝 2", "스텝 3"]
    rows = [("모델 입력 (Teacher Forcing)", ["<Start>", "Two (정답)", "people (정답)"], GREEN),
            ("모델 출력(예측)", ["Two", "birds", "running"], YELLOW),
            ("모델 입력 (Without TF)", ["<Start>", "Two (자기 출력)", "birds (자기 출력)"], BLUE)]
    for j, c in enumerate(cols):
        ax.text(3.7 + j * 2.5, 4.3, c, ha="center", fontsize=11, fontweight="bold")
    for i, (name, cells, col) in enumerate(rows):
        y = 3.0 - i * 1.15
        ax.text(0.1, y + 0.4, name, fontsize=9.5, va="center")
        for j, cell in enumerate(cells):
            box(ax, 2.7 + j * 2.5, y, 2.2, 0.8, cell, fc=col, fs=10)
    ax.text(5.5, 0.1, "슬라이드 10의 단어(Two, birds, flying/running, people)를 그대로 옮긴 도식이다. TF에서는 스텝 2의 예측(birds)이 틀려도\n스텝 3의 입력은 정답(people)이라서, 데이터에 정답이 있는 위치에서 loss를 줄 수 있다. (일: 도식)", ha="center", fontsize=8.5)
    save(fig, "07_diag_tf_language")


# 4 --------------------------------------------------------------------------------------------------------------
def noise_levels():
    fig, ax = plt.subplots(figsize=(12, 5.2))
    blank(ax, (0, 13), (0, 6.6))
    schemes = [
        ("Full-sequence\n(통 생성 학습)", [600] * 5, "all"),
        ("Teacher Forcing", [0, 0, 0, 0, 600], "last"),
        ("Diffusion Forcing", [130, 870, 400, 20, 660], "all"),
        ("Self Forcing\n(self-rollout)", [None] * 5, "sf"),
    ]
    cm = plt.get_cmap("Blues")
    for r, (name, lv, kind) in enumerate(schemes):
        y = 5.0 - r * 1.5
        ax.text(0.1, y + 0.55, name, fontsize=10, va="center")
        for f in range(5):
            x = 3.0 + f * 1.8
            if kind == "sf":
                if f < 3:
                    box(ax, x, y, 1.6, 1.1, f"생성물 x̂{f+1}\n(조건, clean)", fc=GREEN, fs=8.5)
                else:
                    box(ax, x, y, 1.6, 1.1, f"순수 노이즈 ε\n(생성 대상)", fc=cm(0.95), fs=8.5, tc="white")
            else:
                v = lv[f]
                box(ax, x, y, 1.6, 1.1, f"t = {v}\n" + ("(조건 clean GT)" if v == 0 else ""), fc=cm(0.08 + 0.9 * v / 1000) if v else "white", fs=9, tc="white" if v > 600 else DARK)
        tag = {"all": "5칸 모두 denoise 대상", "last": "마지막 1칸만 대상", "sf": "순서대로 생성(롤아웃)"}[kind]
        ax.text(12.2, y + 0.55, tag, fontsize=8.5, va="center", color="#444")
    ax.text(3.0, 6.3, "프레임 1", fontsize=9)
    ax.text(3.0 + 4 * 1.8, 6.3, "프레임 5", fontsize=9)
    ax.text(6.5, -0.45, "숫자는 설명용 가상값(일). 진한 파랑 = 노이즈 많음(t 크다), 흰색 = clean. 슬라이드 13의 'shared vs independent timesteps'를 5칸으로 그린 것.", ha="center", fontsize=8.5)
    save(fig, "07_diag_noise_levels")


# 5 --------------------------------------------------------------------------------------------------------------
def train_masks():
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    # TF: sequence [clean f0 f1 f2 | noisy f0 f1 f2], 2 tokens per frame -> 12
    fr = np.array([0, 0, 1, 1] + [0, 0, 1, 1, 2, 2])
    isc = np.array([1] * 4 + [0] * 6)
    n = 10
    m = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if isc[i]:  # clean query sees clean keys of frames <= own
                m[i, j] = isc[j] and fr[j] <= fr[i]
            else:  # noisy query sees clean keys of earlier frames and noisy keys of own frame
                m[i, j] = (isc[j] and fr[j] < fr[i]) or ((not isc[j]) and fr[j] == fr[i])
    lab = [f"x{f}" for f in range(2) for _ in range(2)] + [f"x_t{f}" for f in range(3) for _ in range(2)]
    ax = axes[0]
    ax.imshow(m, cmap="YlGn", vmin=0, vmax=1.3)
    ax.set_title("(a) Teacher Forcing: [clean 2프레임 | noisy 3프레임] = 10 토큰\n마스크 10 x 10, 슬라이드 21의 축 라벨과 같은 구성", fontsize=9.5)
    ax.set_xticks(range(n)); ax.set_yticks(range(n)); ax.set_xticklabels(lab, rotation=90, fontsize=7); ax.set_yticklabels(lab, fontsize=7)
    ax.axhline(3.5, color="k", lw=1); ax.axvline(3.5, color="k", lw=1)
    # DF: noisy only with block-causal, 6x6
    fr6 = np.array([0, 0, 1, 1, 2, 2])
    m2 = (fr6[None, :] <= fr6[:, None]).astype(float)
    ax = axes[1]
    ax.imshow(m2, cmap="YlGn", vmin=0, vmax=1.3)
    ax.set_title("(b) Diffusion Forcing: 프레임별 다른 노이즈의 6 토큰\n(각 프레임이 자기 노이즈 t_i를 가진 채 block-causal)", fontsize=9.5)
    l2 = [f"x_t{f}" for f in range(3) for _ in range(2)]
    ax.set_xticks(range(6)); ax.set_yticks(range(6)); ax.set_xticklabels(l2, rotation=90, fontsize=8); ax.set_yticklabels(l2, fontsize=8)
    ax = axes[2]
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.set_title("(c) Self Forcing: 마스크 없이 KV cache를 이어 붙인다", fontsize=9.5)
    for r, (cached, cur) in enumerate([([], "프레임 0"), (["0"], "프레임 1"), (["0", "1"], "프레임 2")]):
        y = 7.2 - r * 2.6
        ax.text(0.0, y + 0.6, f"단계 {r+1}", fontsize=9, va="center")
        for k, c in enumerate(cached):
            box(ax, 1.5 + k * 1.6, y, 1.4, 1.2, f"KV(clean)\n프레임 {c}", fc="white", fs=7.5)
        x0 = 1.5 + len(cached) * 2.0
        box(ax, x0, y, 2.4, 1.2, f"{cur}\n(노이즈 -> clean)", fc=GREEN, fs=7.5)
        arrow(ax, x0 + 1.2, y - 0.05, x0 + 1.2, y - 0.6)
    ax.text(0.0, -0.4, "각 단계에서 현재 프레임의 모든 토큰은 캐시된 과거 KV 전체와\n자기 자신을 본다 = 전체 어텐션. 추론과 같은 계산이라 특수 마스크가 없다.", fontsize=8.5)
    fig.suptitle("슬라이드 21 / 논문 Fig. 2를 격자로 다시 그린 마스크 (프레임당 토큰 2개 가정, 일: 규칙에서 재구성)", fontsize=11)
    save(fig, "07_diag_train_masks")


# 6 --------------------------------------------------------------------------------------------------------------
def exposure_curves():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6))
    ax = axes[0]
    k = np.arange(1, 31)
    for g, c in [(1.02, "#4a90d9"), (1.05, "#d9534f"), (1.10, "#8e44ad")]:
        ax.plot(k, (g ** (k - 1) - 1) * 100, color=c, lw=2, label=f"프레임당 {int((g-1)*100)}% 증폭")
    ax.axhline(0, color="gray", lw=0.8)
    ax.set_xlabel("생성한 프레임 번호 k"); ax.set_ylabel("조건 프레임의 누적 상대 오차 (%)")
    ax.set_title("복리 모형: 1.05^(k-1) - 1 (가상값, 일)")
    ax.legend(); ax.grid(alpha=0.3)
    ax = axes[1]
    rng = np.random.default_rng(0)
    x = np.linspace(-1, 9, 400)
    g = lambda m, s: np.exp(-0.5 * ((x - m) / s) ** 2) / (s * np.sqrt(2 * np.pi))
    ax.fill_between(x, g(0, 0.12), color="#4a90d9", alpha=0.6, label="TF/DF 학습 중 조건 오차 (정답이라 0 근처)")
    ax.fill_between(x, g(3.2, 1.6), color="#d9534f", alpha=0.35, label="추론 중 조건 오차 (자기 출력, 퍼져 있음)")
    ax.fill_between(x, g(3.0, 1.5) * 0.98, color="#2ca02c", alpha=0.0)
    ax.plot(x, g(3.1, 1.55), color="#2ca02c", lw=2, ls="--", label="Self Forcing 학습 중 (추론과 같은 분포)")
    ax.set_xlabel("조건 프레임에 섞인 오차의 크기 (임의 단위)"); ax.set_ylabel("밀도")
    ax.set_title("모델이 '연습하는' 입력과 '시험 보는' 입력 (모양만 보는 도식, 일)")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    save(fig, "07_diag_exposure_curves")


# 7 --------------------------------------------------------------------------------------------------------------
def selfrollout_chunks():
    fig, ax = plt.subplots(figsize=(14, 6.4))
    blank(ax, (0, 15), (0, 7.4))
    T = [1000, 750, 500, 250]
    s = 3  # example exit index
    ax.text(0.1, 7.0, "Self Forcing 학습 한 번 (알고리즘 1): 9프레임 = chunk 3개, 4-step, 이 샘플의 종료 단계 s=3 (예)", fontsize=11, fontweight="bold")
    for c in range(3):
        y = 5.0 - c * 2.1
        ax.text(0.1, y + 0.7, f"chunk {c+1}\n(프레임 {3*c+1}-{3*c+3})", fontsize=9, va="center")
        for j, t in enumerate(T):
            idx = j + 1
            run = idx <= (4 - s + 1)  # steps executed: j = T..s -> T-s+1 steps
            last = idx == (4 - s + 1)
            fc = RED if last else (BLUE if run else "white")
            box(ax, 2.0 + j * 2.0, y, 1.8, 1.4, f"t={t}\n" + ("grad O" if last else ("no grad" if run else "(실행 안 함)")), fc=fc, fs=8.5, ls="-" if run else "--")
            if j < 3:
                arrow(ax, 3.8 + j * 2.0, y + 0.7, 4.0 + j * 2.0, y + 0.7)
        # kv cache box
        box(ax, 10.6, y, 2.1, 1.4, "x̂0 출력\n(여기서만 loss)", fc=GREEN, fs=8.5)
        box(ax, 13.0, y, 1.8, 1.4, "KV 저장\n(t=0, no grad)", fc=YELLOW, fs=8.5)
        arrow(ax, 9.9, y + 0.7, 10.6, y + 0.7)
        arrow(ax, 12.7, y + 0.7, 13.0, y + 0.7)
        if c < 2:
            arrow(ax, 13.9, y - 0.05, 13.9, y - 0.65, color="#b45f06")
            ax.text(14.0, y - 0.45, "다음 chunk의 조건", fontsize=7.5, color="#b45f06")
    ax.text(0.1, -0.2, "빨강 = 기울기를 흘리는 단 한 번의 forward. 앞 단계는 no grad로 노이즈를 걷어 내기만 하고, 완성 프레임의 KV는 detach된 채 다음 chunk로 간다.\n마지막에 9프레임 전체(모두 자기 생성물)에 DMD 같은 분포 매칭 loss를 한 번 준다. (논문 Alg. 1을 chunk 단위로 풀어 그림, 일)", fontsize=8.5)
    save(fig, "07_diag_selfrollout_chunks")


# 8 --------------------------------------------------------------------------------------------------------------
def kvcache_counts():
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
    n = 6
    for ax, mode in zip(axes[:2], ["cache 없음", "KV cache"]):
        ax.set_xlim(-0.5, n - 0.5); ax.set_ylim(n - 0.5, -0.5); ax.set_aspect("equal")
        for step in range(n):
            for j in range(step + 1):
                new = j == step
                if mode == "cache 없음":
                    fc, txt = ("#e08a8a", "new") if new else ("#f4b183", "재계산")
                else:
                    fc, txt = ("#e08a8a", "new") if new else ("#b6d7a8", "재사용")
                ax.add_patch(Rectangle((j - 0.45, step - 0.45), 0.9, 0.9, fc=fc, ec="k", lw=0.6))
                ax.text(j, step, txt, ha="center", va="center", fontsize=6.5)
        ax.set_xlabel("프레임(토큰)의 K,V"); ax.set_ylabel("생성 단계")
        ax.set_xticks(range(n)); ax.set_yticks(range(n)); ax.set_xticklabels([f"{i+1}" for i in range(n)]); ax.set_yticklabels([f"{i+1}" for i in range(n)])
        ax.set_title(mode)
    ax = axes[2]
    k = np.arange(1, 31)
    ax.plot(k, k * (k - 1) / 2, color="#d9534f", lw=2, label="cache 없음: n(n-1)/2")
    ax.plot(k, 0 * k, color="#2ca02c", lw=2, label="KV cache: 0 (과거 K,V는 저장분)")
    ax.set_xlabel("생성한 프레임 수 n"); ax.set_ylabel("과거 K,V를 다시 계산한 누적 횟수")
    ax.set_title("n=5: 10회, n=100: 4950회 (일)")
    ax.legend(); ax.grid(alpha=0.3)
    fig.suptitle("KV cache가 없애는 중복 계산 (일: 도식, 새 프레임 자신의 K,V 1회는 양쪽 모두 필요)", fontsize=11)
    save(fig, "07_diag_kvcache_counts")


# 9 --------------------------------------------------------------------------------------------------------------
def window_complexity():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6))
    T = 4
    L = np.arange(1, 41)
    ax = axes[0]
    ax.plot(L, T * L ** 2, color="#d9534f", lw=2, label="(a) 양방향 슬라이딩  O(T L^2)")
    ax.plot(L, L ** 2 + T * L, color="#f0ad4e", lw=2, label="(b) 인과 + KV 재계산  O(L^2 + T L)")
    ax.plot(L, T * L, color="#2ca02c", lw=2, label="(c) Rolling KV cache  O(T L)")
    ax.set_xlabel("윈도우 크기 L (프레임)"); ax.set_ylabel("상대 비용 (상수 무시, T=4)"); ax.set_yscale("log"); ax.grid(alpha=0.3, which="both"); ax.legend(fontsize=8)
    ax.set_title("윈도우를 한 칸 옮길 때의 비용 증가 모양")
    ax = axes[1]
    Ls = [3, 21]
    w = 0.25
    for i, Lv in enumerate(Ls):
        vals = [T * Lv ** 2, Lv ** 2 + T * Lv, T * Lv]
        xs = np.arange(3) + i * 4
        ax.bar(xs, vals, color=["#d9534f", "#f0ad4e", "#2ca02c"])
        for x, v in zip(xs, vals):
            ax.text(x, v, str(v), ha="center", va="bottom", fontsize=9)
    ax.set_xticks([1, 5]); ax.set_xticklabels(["L = 3", "L = 21"]); ax.set_ylabel("T L^2, L^2+T L, T L")
    ax.set_title("T=4 대입: L=3은 36/21/12, L=21은 1764/525/84")
    save(fig, "07_diag_window_complexity")


# 10 -------------------------------------------------------------------------------------------------------------
def rolling_cache_steps():
    fig, ax = plt.subplots(figsize=(13, 5.4))
    blank(ax, (0, 14), (0, 6.6))
    L = 4
    ax.text(0.1, 6.3, "Rolling KV cache (L=4 프레임 창): 가득 차면 가장 오래된 것만 빼고 새 것을 붙인다 (알고리즘 2)", fontsize=11, fontweight="bold")
    for step in range(5):
        y = 5.0 - step * 1.1
        cached = list(range(max(1, step + 1 - L + 1), step + 1)) if step + 1 > L else list(range(1, step + 1))
        # frames currently in cache before generating frame step+1
        cache = list(range(max(1, step + 1 - L), step + 1))
        ax.text(0.1, y + 0.4, f"프레임 {step+1} 생성", fontsize=9, va="center")
        for k in range(L):
            x = 2.2 + k * 1.5
            if k < len(cache):
                box(ax, x, y, 1.3, 0.8, f"KV{cache[k]}", fc="#cfe2f3", fs=9)
            else:
                box(ax, x, y, 1.3, 0.8, "", fc="white", ls="--")
        box(ax, 2.2 + L * 1.5 + 0.3, y, 1.6, 0.8, f"새 프레임 {step+1}\n(노이즈 -> clean)", fc=GREEN, fs=8)
        if len(cache) == L:
            ax.text(2.2 + L * 1.5 + 2.2, y + 0.4, f"<- 생성 뒤 KV{cache[0]} evict, KV{step+1} 추가", fontsize=8.5, color="#c0392b", va="center")
    ax.text(0.1, -0.1, "겹치는 프레임의 K,V는 이미 저장돼 있어서 다시 계산하지 않는다(O(TL)). 단, 논문은 첫 프레임 latent가 시간 압축 없이 이미지만 담고 있어 통계가 달라서,\n캐시에서 첫 chunk가 사라지면 깜빡임이 생긴다고 보고했고, 학습 때 '마지막 chunk를 만들 때 첫 chunk를 못 보게' 막아 해결했다. (논문 3.4절, 도식은 일)", fontsize=8.5)
    save(fig, "07_diag_rolling_cache_steps")


# 11 -------------------------------------------------------------------------------------------------------------
def grad_truncation():
    fig, ax = plt.subplots(figsize=(13, 4.8))
    blank(ax, (0, 14), (0, 5.4))
    ax.text(0.1, 5.1, "랜덤 종료 단계 s ~ Uniform{1,...,4}: 프레임 하나를 만드는 실행 단계 수 = T - s + 1 (알고리즘 1의 for j = T ... s)", fontsize=10.5, fontweight="bold")
    for s in range(1, 5):
        y = 3.6 - (s - 1) * 1.05
        ax.text(0.1, y + 0.35, f"s = {s}", fontsize=10, va="center")
        nrun = 4 - s + 1
        for j in range(4):
            idx = j + 1
            run = idx <= nrun
            last = idx == nrun
            box(ax, 1.5 + j * 2.1, y, 1.9, 0.75, ("t=%d " % [1000, 750, 500, 250][j]) + ("grad" if last else ("" if run else "-")), fc=RED if last else (BLUE if run else "white"), fs=9, ls="-" if run else "--")
        ax.text(10.2, y + 0.35, f"{nrun}번 forward, 마지막만 기울기", fontsize=9, va="center")
    ax.text(0.1, -0.15, "역전파는 항상 '마지막 실행 단계 1번'만 거친다(메모리 절약). 그러나 s가 매번 달라 모든 t(1000, 750, 500, 250)가 번갈아 supervision을 받는다.\n이전 프레임의 KV는 detach되어 현재 프레임의 loss가 과거 프레임으로 흘러가지 않는다. 한계: 장기 의존성 학습이 약해질 수 있다(논문 5절). (논문 3.2절, 도식은 일)", fontsize=8.5)
    save(fig, "07_diag_grad_truncation")


# 12 -------------------------------------------------------------------------------------------------------------
def dmd_flow():
    fig, ax = plt.subplots(figsize=(13, 6.0))
    blank(ax, (0, 14), (0, 7.0))
    box(ax, 0.2, 2.6, 2.6, 1.5, "AR 생성기 G_θ\n(few-step, causal\nWan2.1 1.3B)", fc=BLUE, fs=9)
    box(ax, 3.4, 2.6, 2.4, 1.5, "self-rollout으로\n만든 비디오 x̂\n(전체 N프레임)", fc=GREEN, fs=9)
    box(ax, 6.3, 2.6, 1.9, 1.5, "노이즈 주입\nx̂_t = Ψ(x̂, ε, t)", fc=GRAY, fs=9)
    box(ax, 9.0, 4.2, 3.2, 1.3, "real score s_real\n사전학습 확산모델 (고정)\nDMD: Wan2.1-14B", fc=PURPLE, fs=8.5)
    box(ax, 9.0, 1.2, 3.2, 1.3, "fake score s_fake = critic f_ψ\n(Wan2.1-1.3B로 초기화, 학습)", fc=YELLOW, fs=8.5)
    arrow(ax, 2.8, 3.35, 3.4, 3.35); arrow(ax, 5.8, 3.35, 6.3, 3.35)
    arrow(ax, 8.2, 3.7, 9.0, 4.7); arrow(ax, 8.2, 3.0, 9.0, 1.9)
    ax.add_patch(plt.Circle((13.1, 3.35), 0.45, fc="white", ec="#b45f06", lw=1.5))
    ax.text(13.1, 3.35, "-", ha="center", va="center", fontsize=16, color="#b45f06")
    arrow(ax, 12.2, 4.85, 12.8, 3.65, color="#b45f06"); arrow(ax, 12.2, 1.85, 12.8, 3.05, color="#b45f06")
    ax.plot([13.1, 13.1, 1.5], [3.8, 6.2, 6.2], color="#b45f06", lw=1.5)
    arrow(ax, 1.5, 6.2, 1.5, 4.15, color="#b45f06")
    ax.text(3.0, 6.45, "∇θ KL ≈ -E[(s_real - s_fake) ∂x̂/∂θ]  (논문 식 (2)): 이 기울기가 롤아웃을 타고 G_θ로 흐른다", fontsize=9.5, color="#b45f06")
    ax.text(9.0, 0.7, "critic은 G_θ의 출력 분포를 따라가도록 일반 denoising loss로 따로 학습", fontsize=8.5)
    ax.text(0.2, 0.1, "DMD의 직관: 진짜 분포가 'x̂를 더 그럴듯하게' 밀어 주는 방향(real score)에서, 지금 생성기 분포가 이미 밀고 있는 방향(fake score)을 빼서\n'아직 모자란 만큼'만 생성기에 알려 준다. (논문 3.3절과 부록 A, 도식은 일)", fontsize=8.5)
    save(fig, "07_diag_dmd_flow")


# 13 -------------------------------------------------------------------------------------------------------------
def speed_scatter():
    rows = [("LTX-Video", 8.98, 13.5, 80.00, "D"), ("Wan2.1", 0.78, 103, 84.26, "D"), ("SkyReels-V2", 0.49, 112, 82.67, "C"), ("MAGI-1", 0.19, 282, 79.18, "C"),
            ("CausVid", 17.0, 0.69, 81.20, "C"), ("Self Forcing\nchunk-wise", 17.0, 0.69, 84.31, "S"), ("NOVA", 0.88, 4.1, 80.12, "A"), ("Pyramid Flow", 6.7, 2.5, 81.72, "A"), ("Self Forcing\nframe-wise", 8.9, 0.45, 84.26, "S")]
    fig, ax = plt.subplots(figsize=(10, 6))
    col = {"D": "#4a90d9", "C": "#f0ad4e", "A": "#8e44ad", "S": "#d9534f"}
    for name, fps, lat, tot, k in rows:
        ax.scatter(fps, lat, s=(tot - 76) ** 2 * 12, color=col[k], alpha=0.7, edgecolor="k")
        dx, dy = (6, 6)
        if name == "CausVid":
            dx, dy = (-12, 22)
        if name.startswith("Self Forcing\nchunk"):
            dx, dy = (6, -28)
        ax.annotate(f"{name}  ({tot})", (fps, lat), textcoords="offset points", xytext=(dx, dy), fontsize=8.5)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("Throughput (FPS, 클수록 좋음, 로그축)"); ax.set_ylabel("Latency (s, 작을수록 좋음, 로그축)")
    ax.invert_yaxis()
    ax.set_title("논문 Table 1 (슬라이드 28)을 속도 평면에 다시 그림. 원 크기 = VBench Total, 괄호 = Total")
    ax.grid(alpha=0.3, which="both")
    ax.text(0.17, 0.5, "← 느리고 늦음", fontsize=9, color="gray")
    ax.text(10, 0.5, "빠르고 이른 쪽 (위 오른쪽) →", fontsize=9, color="gray")
    save(fig, "07_diag_speed_scatter")


# 14 -------------------------------------------------------------------------------------------------------------
def ablation_bars():
    labels = ["DF\n(many-step)", "TF\n(many-step)", "DF+DMD\n(4-step)", "TF+DMD\n(4-step)", "SF(DMD)", "SF(SiD)", "SF(GAN)"]
    chunk = [82.95, 83.58, 82.76, 82.32, 84.31, 84.07, 83.88]
    frame = [77.24, 80.34, 80.56, 78.12, 84.26, 83.54, 83.27]
    fig, ax = plt.subplots(figsize=(12, 5))
    x = np.arange(len(labels))
    b1 = ax.bar(x - 0.2, chunk, 0.4, label="chunk-wise AR", color="#4a90d9")
    b2 = ax.bar(x + 0.2, frame, 0.4, label="frame-wise AR", color="#f0ad4e")
    for b in list(b1) + list(b2):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.1, f"{b.get_height():.2f}", ha="center", fontsize=7.5, rotation=90, va="bottom")
    ax.set_ylim(75, 86.5); ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=9); ax.set_ylabel("VBench Total Score")
    ax.set_title("논문 Table 2 (슬라이드 32) 재작도: 학습 방식만 바꾼 통제 비교 (세로축이 75에서 시작함에 주의)")
    ax.legend(loc="upper left"); ax.grid(alpha=0.3, axis="y")
    save(fig, "07_diag_ablation_bars")


# 15 -------------------------------------------------------------------------------------------------------------
def frame_vs_chunk():
    fig, axes = plt.subplots(2, 1, figsize=(12, 5.2), sharex=True)
    for ax, name, lat, fps, per in [(axes[0], "frame-wise (8.9 FPS, latency 0.45 s)", 0.45, 8.9, 1), (axes[1], "chunk-wise 3프레임 (17.0 FPS, latency 0.69 s)", 0.69, 17.0, 3)]:
        ax.set_title(name, fontsize=10, loc="left")
        t_end = 2.0
        t = lat
        i = 0
        while t < t_end:
            ax.add_patch(Rectangle((t, 0.2), 0.04, 0.6, color="#d9534f" if i % per == 0 else "#4a90d9"))
            t += 1 / fps
            i += 1
        ax.axvline(lat, color="k", ls="--", lw=1)
        ax.text(lat + 0.01, 0.9, "첫 화면", fontsize=8)
        ax.set_yticks([]); ax.set_xlim(0, t_end); ax.set_ylim(0, 1.2)
    axes[1].set_xlabel("시간(초). 막대 하나 = 프레임 하나가 화면에 도착하는 시각 (단순 모형: 첫 화면 시각 + 1/FPS 간격, 일)")
    fig.suptitle("지연(latency)과 처리량(throughput)은 다른 양: chunk-wise는 첫 화면이 늦지만 이후 더 촘촘하다", fontsize=10.5)
    save(fig, "07_diag_frame_vs_chunk")


# 16 -------------------------------------------------------------------------------------------------------------
def family_tree():
    fig, ax = plt.subplots(figsize=(14, 5.6))
    blank(ax, (0, 15), (0, 6.2))
    items = [
        (0.2, 4.2, "Teacher Forcing\n(RNN 시대부터.\n슬라이드 10)", YELLOW),
        (3.4, 4.2, "Diffusion Forcing\narXiv 2407.01392\nNeurIPS 2024", ORANGE),
        (6.6, 4.2, "CausVid\narXiv 2412.07772\nCVPR 2025\nDF 입력 + DMD", PURPLE),
        (9.8, 4.2, "Self Forcing\narXiv 2506.08009\nNeurIPS 2025\nself-rollout + holistic loss", GREEN),
    ]
    for x, y, t, c in items:
        box(ax, x, y, 2.8, 1.6, t, fc=c, fs=8.5)
    for i in range(3):
        arrow(ax, items[i][0] + 2.8, 5.0, items[i + 1][0], 5.0)
    box(ax, 12.9, 4.2, 2.0, 1.6, "MotionStream\narXiv 2511.01266\n(슬라이드 34)", fc=BLUE, fs=8.5)
    arrow(ax, 12.6, 5.0, 12.9, 5.0)
    follow = ["Rolling Forcing\n(2509.25161)", "LongLive\n(2509.22622)", "Self-Forcing++", "Deep Forcing", "Pack Forcing", "Memory / Reward /\nLight / Context /\nRelax / Anchor /\nKnot Forcing ..."]
    for i, t in enumerate(follow):
        box(ax, 0.2 + i * 2.45, 1.4, 2.25, 1.5, t, fc="#eeeeee", fs=8)
    ax.text(0.2, 3.3, "슬라이드 35-36의 후속 연구들 (제목만 확인, 본문은 읽지 않음. arXiv 번호는 이 장이 확인한 두 편만 적음)", fontsize=9)
    ax.text(0.2, 0.6, "슬라이드 35의 비교 그림은 Pack Forcing 논문의 그림이라고 슬라이드가 밝힌다. 화살표는 '무엇을 바탕으로 했는가'의 대략적 계보 (필자 정리, 일)", fontsize=8.5)
    save(fig, "07_diag_family_tree")


# 17 -------------------------------------------------------------------------------------------------------------
def worldmodel_stream():
    fig, ax = plt.subplots(figsize=(13, 4.9))
    blank(ax, (0, 14), (0, 5.4))
    ax.text(0.1, 5.1, "스트리밍 월드 모델 루프 (chunk-wise, 3프레임씩). 사용자는 chunk마다 입력을 바꿀 수 있다 (일: 도식)", fontsize=10.5, fontweight="bold")
    acts = ["↑", "↑", "→", "↓"]
    for c in range(4):
        x = 0.5 + c * 3.3
        box(ax, x, 3.5, 1.0, 0.8, acts[c], fc=ORANGE, fs=14)
        box(ax, x + 1.2, 3.5, 1.9, 0.8, f"chunk {c+1} 생성\n(4-step denoise)", fc=BLUE, fs=8.5)
        box(ax, x + 1.2, 2.2, 1.9, 0.8, f"화면에 출력\n(프레임 {3*c+1}-{3*c+3})", fc=GREEN, fs=8.5)
        box(ax, x + 1.2, 0.9, 1.9, 0.8, f"KV cache에 추가\n({c+1}개 chunk)", fc=YELLOW, fs=8.5)
        arrow(ax, x + 1.0, 3.9, x + 1.2, 3.9)
        arrow(ax, x + 2.15, 3.5, x + 2.15, 3.0); arrow(ax, x + 2.15, 2.2, x + 2.15, 1.7)
        if c < 3:
            arrow(ax, x + 3.1, 1.3, x + 3.8, 3.5, color="#b45f06", rad=-0.2)
    ax.text(0.1, 0.2, "입력(주황)은 '그 chunk'부터 반영된다. 과거 chunk는 이미 화면에 나갔고 KV로 기억된다. 이것이 통 생성(액션 전체를 미리 주는 방식, 슬라이드 6 왼쪽)이 못 하는 일이다.", fontsize=8.5)
    save(fig, "07_diag_worldmodel_stream")


# 18 -------------------------------------------------------------------------------------------------------------
def shift_schedule():
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6))
    t = np.linspace(0, 1000, 400)
    k = 5
    tp = (k * t / 1000) / (1 + (k - 1) * t / 1000) * 1000
    ax = axes[0]
    ax.plot(t, t, color="gray", ls="--", label="shift 없음 (t' = t)")
    ax.plot(t, tp, color="#d9534f", lw=2, label="shift k=5")
    pts = np.array([250, 500, 750, 1000])
    q = (k * pts / 1000) / (1 + (k - 1) * pts / 1000) * 1000
    ax.scatter(pts, q, color="k", zorder=3)
    for a, b in zip(pts, q):
        ax.annotate(f"{a} -> {b:.1f}", (a, b), textcoords="offset points", xytext=(6, -14), fontsize=9)
    ax.set_xlabel("모델에 주는 단계 t"); ax.set_ylabel("실제 적용 t'"); ax.legend(); ax.grid(alpha=0.3)
    ax.set_title("t'(k,t) = (k t/1000) / (1+(k-1) t/1000) x 1000")
    ax = axes[1]
    ax.axis("off")
    rows = [["단계", "t", "t'", "t'/1000"]] + [[str(i + 1), str(int(a)), f"{b:.1f}", f"{b/1000:.4f}"] for i, (a, b) in enumerate(zip(pts[::-1], q[::-1]))]
    tb = ax.table(cellText=rows[1:], colLabels=rows[0], loc="center", cellLoc="center")
    tb.scale(1, 1.8); tb.set_fontsize(11)
    ax.set_title("4-step 스케줄 [t4,t3,t2,t1] = [1000,750,500,250]를 t'로 옮긴 값 (일: 계산)")
    save(fig, "07_diag_shift_schedule")


# 19 -------------------------------------------------------------------------------------------------------------
def softmax_toy():
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
    S = np.array([[2.0, 1.0, 0.0], [1.0, 2.0, 1.0], [0.0, 1.0, 2.0]])
    mask = np.tril(np.ones((3, 3)))
    Sm = np.where(mask > 0, S, -np.inf)
    def sm(M):
        e = np.exp(M - np.max(M, axis=1, keepdims=True))
        return e / e.sum(1, keepdims=True)
    mats = [S, np.where(mask > 0, S, np.nan), sm(Sm)]
    titles = ["원래 점수 (logit)", "causal mask 적용 (미래 = -inf)", "softmax 결과 (행 합 = 1)"]
    for ax, M, t in zip(axes, mats, titles):
        ax.imshow(np.nan_to_num(M, nan=-3), cmap="YlGn", vmin=-3 if M is not mats[2] else 0, vmax=3 if M is not mats[2] else 1)
        ax.set_xticks(range(3)); ax.set_yticks(range(3)); ax.set_xticklabels(list("ABC")); ax.set_yticklabels(list("ABC"))
        ax.set_title(t, fontsize=10)
        for i in range(3):
            for j in range(3):
                v = M[i, j]
                ax.text(j, i, "-inf" if np.isnan(v) else (f"{v:.3f}" if M is mats[2] else f"{v:.1f}"), ha="center", va="center", fontsize=11)
    fig.suptitle("3토큰 손계산 (가상 점수, 일): 행 B = [0.269, 0.731, 0], 행 C = [0.090, 0.245, 0.665]", fontsize=10.5)
    save(fig, "07_diag_softmax_toy")


ALL = [ar_orders, causal_masks, tf_language, noise_levels, train_masks, exposure_curves, selfrollout_chunks, kvcache_counts, window_complexity,
       rolling_cache_steps, grad_truncation, dmd_flow, speed_scatter, ablation_bars, frame_vs_chunk, family_tree, worldmodel_stream, shift_schedule, softmax_toy]

if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for f in ALL:
        if what == "all" or f.__name__ == what:
            f()
