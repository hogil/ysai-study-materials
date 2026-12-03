#!/usr/bin/env python
"""Chapter 03 self-made diagrams, part C (causal convolution padding, patchify toy, TRS toy, prompt-rewriter distribution, CFG).
Usage: python -P tools/v4_ch03_diags_c.py -> figures/03_diag_*.png (existing files kept; CH03_FORCE=1 rewrites OUR files). All numbers are toy values (일)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch03_lib import *  # noqa: E402,F401,F403


def d_causal_conv():
    fig, axs = plt.subplots(2, 1, figsize=(11.5, 5.2))
    for ax, causal in zip(axs, (False, True)):
        ax.set_xlim(-2.2, 9.5)
        ax.set_ylim(0, 3)
        ax.axis("off")
        n = 8
        for i in range(n):
            ax.add_patch(Rectangle((i, 1.6), 0.9, 0.8, fc=BLUE, ec=DARK))
            ax.text(i + 0.45, 2.0, f"f{i}", ha="center", va="center", fontsize=8)
        pads = [(-1, "0")] if causal else [(-1, "0"), (n, "0")]
        if causal:
            pads = [(-2, "0"), (-1, "0")]
        for x, t in pads:
            ax.add_patch(Rectangle((x, 1.6), 0.9, 0.8, fc="white", ec="#999", ls="--"))
            ax.text(x + 0.45, 2.0, t, ha="center", va="center", fontsize=8, color="#999")
        t0 = 4
        ks = (t0 - 2, t0 - 1, t0) if causal else (t0 - 1, t0, t0 + 1)
        for k in ks:
            ax.add_patch(Rectangle((k - 0.03, 1.57), 0.96, 0.86, fc="none", ec="#d62728", lw=2))
        ax.add_patch(Rectangle((t0, 0.5), 0.9, 0.6, fc=YELLOW, ec=DARK))
        ax.text(t0 + 0.45, 0.8, f"출력 f{t0}", ha="center", va="center", fontsize=8)
        for k in ks:
            arrow(ax, k + 0.45, 1.57, t0 + 0.45, 1.1, color="#d62728")
        ax.set_title("causal 3D conv (시간 커널 3): 패딩을 모두 앞쪽(과거)에 -> 출력 f4는 f2,f3,f4만 사용 (미래 불가)" if causal else "일반(대칭) 3D conv: 출력 f4가 미래 프레임 f5를 본다 -> 스트리밍/자기회귀 생성에 부적합", fontsize=9.5, loc="left")
    fig.suptitle("causal convolution의 뜻 (논문: CogVideoX Fig.4b, Wan-VAE; 일: 직접 그린 도식)", fontsize=10)
    save(fig, "03_diag_causal_conv")


def d_patchify_toy():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    ax = axs[0]
    ax.set_xlim(0, 4); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("프레임 하나의 latent 4x4 (채널 생략)\n2x2 패치 -> 토큰 4개", fontsize=9)
    cols = [BLUE, YELLOW, GREEN, ORANGE]
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((j, 3 - i), 1, 1, fc=cols[(i // 2) * 2 + (j // 2)], ec="#555"))
    ax = axs[1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis("off")
    ax.set_title("프레임 3장, 시간 패치 1: 토큰 12개\n(각 토큰 = 2x2x1 칸 x C채널)", fontsize=9)
    for f in range(3):
        for k in range(4):
            ax.add_patch(Rectangle((0.3 + (f * 4 + k) * 0.75, 2.0), 0.7, 0.8, fc=cols[k], ec="#555"))
            ax.text(0.3 + (f * 4 + k) * 0.75 + 0.35, 2.4, f"f{f}", ha="center", va="center", fontsize=6)
    ax.text(0.3, 1.3, "토큰 12개 -> full attention 점수 12x12 = 144쌍", fontsize=8.5)
    ax = axs[2]
    ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis("off")
    ax.set_title("시간 패치 3 (프레임 3장을 한 토큰으로): 토큰 4개\n(각 토큰 = 2x2x3 칸)", fontsize=9)
    for k in range(4):
        ax.add_patch(Rectangle((0.5 + k * 1.2, 2.0), 1.1, 0.8, fc=cols[k], ec="#555"))
        ax.text(0.5 + k * 1.2 + 0.55, 2.4, "f0-f2", ha="center", va="center", fontsize=7)
    ax.text(0.3, 1.3, "토큰 4개 -> 점수 16쌍 (9배 적음)\n단, 한 토큰 안에서 시간 해상도가 사라짐", fontsize=8.5)
    fig.suptitle("patchify 장난감 예: 토큰 수 = 프레임 수 x 패치 격자 수 (슬라이드 p20; Wan은 커널 (1,2,2) = 시간 패치 1; 일)", fontsize=10)
    save(fig, "03_diag_patchify_toy")


def d_trs_toy():
    A1 = np.array([[.1, .2], [.3, .4]])
    A2 = np.array([[.1, .25], [.3, .35]])
    A3 = np.array([[.4, .1], [.1, .4]])
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.6))
    for ax, A, t in zip(axs[:3], (A1, A2, A3), ("프레임 1 map", "프레임 2 map", "프레임 3 map")):
        ax.imshow(A, cmap="viridis", vmin=0, vmax=0.45)
        ax.set_title(t, fontsize=9)
        ax.set_xticks([]); ax.set_yticks([])
        for i in range(2):
            for j in range(2):
                ax.text(j, i, f"{A[i,j]:.2f}", ha="center", va="center", color="w", fontsize=11)
    ax = axs[3]
    ax.bar(["|A2-A1|", "|A3-A2|"], [np.abs(A2 - A1).sum(), np.abs(A3 - A2).sum()], color=[GREEN, RED])
    for i, v in enumerate([np.abs(A2 - A1).sum(), np.abs(A3 - A2).sum()]):
        ax.text(i, v + 0.02, f"{v:.2f}", ha="center")
    ax.set_title("L_TRS (한 레이어, λ=1)\n= 0.10 + 0.70 = 0.80", fontsize=9)
    fig.suptitle("temporal regularized self-attention loss 손계산 (2x2 가짜 attention map; 일). 급변 구간(프레임2->3)이 벌칙의 대부분", fontsize=10)
    save(fig, "03_diag_trs_toy")


def d_rewriter_dist():
    rng = np.random.default_rng(3)
    train = rng.normal(62, 18, 4000).clip(5)
    user = rng.gamma(2.5, 3.2, 4000) + 3
    fig, ax = plt.subplots(figsize=(9, 3.9))
    ax.hist(train, bins=50, alpha=0.6, label="학습 캡션 (VLM이 쓴 긴 문장, 가정: 평균 ~60단어)", color=ORANGE)
    ax.hist(user, bins=50, alpha=0.6, label="사용자가 치는 프롬프트 (짧음, 가정: 평균 ~11단어)", color=BLUE)
    ax.set_xlabel("프롬프트 길이 (단어 수)")
    ax.set_ylabel("개수")
    ax.annotate("prompt rewriter:\n짧은 분포를 긴 분포 쪽으로 옮김", xy=(40, 150), xytext=(60, 420), arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.legend(fontsize=8)
    ax.set_title("학습-추론 분포 불일치와 rewriter (슬라이드 p27의 취지; 분포 모양과 숫자는 가정 (일))", fontsize=9.5)
    save(fig, "03_diag_rewriter_dist")


def d_cfg_toy():
    fig, ax = canvas(11.5, 3.9, (0, 11.5), (0, 3.9))
    ax.text(5.7, 3.65, "classifier-free guidance(CFG)의 한 스텝: 조건 있는 예측과 없는 예측을 섞는다 (DiT 논문 식; 일: 숫자 장난감)", ha="center", fontsize=9.5)
    box(ax, 0.3, 1.9, 2.4, 1.0, "v(x_t, t, ∅)\n(조건 없음) = [1.0, 0.0]", fc=GRAY, fs=8.5)
    box(ax, 0.3, 0.4, 2.4, 1.0, "v(x_t, t, c)\n(텍스트 c) = [1.2, 0.5]", fc=BLUE, fs=8.5)
    box(ax, 4.0, 1.1, 3.4, 1.5, "v̂ = v(∅) + s·(v(c) - v(∅))\ns = 5 -> [1.0, 0] + 5·[0.2, 0.5]\n= [2.0, 2.5]", fc=YELLOW, fs=8.5)
    box(ax, 8.7, 1.1, 2.5, 1.5, "s>1: 조건 방향을\n증폭 (프롬프트에\n더 충실, 다양성 감소)", fc=GREEN, fs=8.5)
    arrow(ax, 2.7, 2.4, 4.0, 2.0); arrow(ax, 2.7, 0.9, 4.0, 1.6); arrow(ax, 7.4, 1.85, 8.7, 1.85)
    ax.text(0.3, 0.05, "비디오에서는 매 스텝 모델 호출이 2배가 된다(조건/무조건). 학습 때 조건 c를 일정 확률로 비워(예: Wan-Move는 모션 조건을 5% 드롭) 두 경로를 한 모델이 배운다.", fontsize=8)
    save(fig, "03_diag_cfg_toy")


if __name__ == "__main__":
    for fn in (d_causal_conv, d_patchify_toy, d_trs_toy, d_rewriter_dist, d_cfg_toy):
        fn()
