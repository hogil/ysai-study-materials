#!/usr/bin/env python
"""Chapter 03 self-made diagrams, part B (HARIVO toy examples, conditioning, data, evaluation, open/closed loop).
Usage: python -P tools/v4_ch03_diags_b.py -> figures/03_diag_*.png (existing files kept; CH03_FORCE=1 rewrites OUR files)
Numbers come from the HARIVO paper (arXiv 2410.07763), SVD (2311.15127), Wan (2503.20314) or are toy values labelled (일)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch03_lib import *  # noqa: E402,F401,F403


def d_harivo_shapes():
    fig, ax = canvas(13.5, 6.4, (0, 13.5), (0, 6.4))
    ax.text(6.7, 6.1, "HARIVO의 데이터 흐름과 학습 대상 (SD v1.5 기반, 24프레임 x 512x512 -> latent 64x64x4; 논문 Sec.3, 부록 A; 일: 모양 정리)", ha="center", fontsize=10)
    box(ax, 0.1, 3.2, 1.9, 1.5, "IID 가우시안\n노이즈 x_T\n[b,f=24,4,64,64]", fc=GRAY, fs=8)
    box(ax, 2.5, 3.2, 2.2, 1.5, "Mapping network l^M\n3D conv + 시간 attn\n+ linear (학습)", fc=ORANGE, fs=8)
    box(ax, 5.2, 2.0, 5.3, 3.7, "", fc="#f5f5f5")
    ax.text(7.85, 5.4, "Frozen SD v1.5 U-Net (φ, 고정) + 삽입된 temporal layer (θ, 학습)", ha="center", fontsize=8.5)
    for i, (t, c) in enumerate([("공간 층 φ (ResBlock, self-attn, cross-attn)", GRAY), ("시간 층 θ: 시간 attention", ORANGE), ("공간 층 φ ...", GRAY), ("시간 층 θ ...", ORANGE)]):
        box(ax, 5.5, 4.6 - i * 0.62, 4.7, 0.5, t, fc=c, fs=7.5)
    ax.text(7.85, 2.2, "temporal layer 입력: (b f) c h w -> (b h w) c f  (위치마다 길이 24 시퀀스)", ha="center", fontsize=7.5, color="#7a1f1f")
    box(ax, 10.9, 3.2, 2.4, 1.5, "출력 ε/v 예측\n[b,24,4,64,64]\nL_simple + 보조 loss", fc=PURPLE, fs=8)
    arrow(ax, 2.0, 3.95, 2.5, 3.95)
    arrow(ax, 4.7, 3.95, 5.2, 3.95)
    arrow(ax, 10.5, 3.95, 10.9, 3.95)
    box(ax, 0.1, 0.4, 2.4, 1.2, "텍스트 'A video of human'\n[M=77, D=768]", fc=BLUE, fs=8)
    box(ax, 3.0, 0.4, 2.6, 1.2, "token generator t_θ\nlinear+SiLU+1D conv (학습)\n-> [F=24, K=3, D=768]", fc=ORANGE, fs=7.5)
    box(ax, 6.1, 0.4, 3.0, 1.2, "토큰 이어 붙임 [77+3, 768]\n(프레임마다 다른 3개)\n-> cross-attention", fc=YELLOW, fs=8)
    arrow(ax, 2.5, 1.0, 3.0, 1.0)
    arrow(ax, 5.6, 1.0, 6.1, 1.0)
    arrow(ax, 7.6, 1.6, 7.6, 2.0)
    box(ax, 9.6, 0.4, 3.8, 1.2, "보조 loss 3개\nL_reg (λ_t=1-t/T)  L_TRS (λ_i=i/N)\nL_DC (τ=0.1, h-space)  모두 λ=0.1", fc="#fff2cc", fs=7.5)
    ax.text(6.7, 6.4 - 0.05, "", fontsize=1)
    save(fig, "03_diag_harivo_shapes")


def d_noise_corr():
    rng = np.random.default_rng(0)
    d, Fn = 4096, 8
    iid = rng.standard_normal((Fn, d))
    rho = 0.9
    base = rng.standard_normal(d)
    ar = np.zeros((Fn, d))
    ar[0] = rng.standard_normal(d)
    for i in range(1, Fn):
        ar[i] = rho * ar[i - 1] + np.sqrt(1 - rho ** 2) * rng.standard_normal(d)
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.1))
    for ax, X, ttl in [(axs[0], iid, "독립(IID) 노이즈\n(비디오 모델이 받는 입력)"), (axs[1], ar, "이웃 상관 0.9 노이즈\n(이미지 모델이 '이웃 프레임'으로 소화하기 쉬운 형태, 가정)")]:
        Cm = np.corrcoef(X)
        im = ax.imshow(Cm, vmin=-0.2, vmax=1, cmap="viridis")
        ax.set_title(ttl, fontsize=9)
        ax.set_xlabel("프레임"); ax.set_ylabel("프레임")
        for i in range(Fn):
            for j in range(Fn):
                if abs(i - j) <= 1:
                    ax.text(j, i, f"{Cm[i,j]:.2f}", ha="center", va="center", fontsize=6, color="white")
    fig.colorbar(im, ax=axs[:2], shrink=0.8)
    ax = axs[2]
    ax.axis("off")
    ax.text(0, 0.9, "프레임 8개, 노이즈 차원 d=4096 (일: numpy 시뮬레이션)", fontsize=9, va="top")
    ax.text(0, 0.7, "왼쪽: 이웃 프레임 상관계수 = 0 근처 (±1/√d ≈ 0.016)\n         -> '비슷한 입력 -> 비슷한 출력' 가정이 깨짐\n가운데: 이웃 상관 ≈ 0.9\nHARIVO의 mapping network는 이런 분포를\n'학습으로' 만들어 주는 앞단 (정확한 분포는 확인 불가,\n논문: 학습된 암묵적 분포 + 재매개변수화 유효)", fontsize=8.5, va="top")
    save(fig, "03_diag_noise_corr")


def d_infonce():
    logit = np.array([2.0, 0.5, 0.2, 0.1])
    p = np.exp(logit) / np.exp(logit).sum()
    logit2 = np.array([3.0, 0.5, 0.2, 0.1])
    p2 = np.exp(logit2) / np.exp(logit2).sum()
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
    names = ["positive", "neg 1", "neg 2", "neg 3"]
    axs[0].bar(names, p, color=[GREEN, RED, RED, RED]); axs[0].set_ylim(0, 1)
    axs[0].set_title(f"logit 2.0/0.5/0.2/0.1 -> p(pos)={p[0]:.3f}\nInfoNCE loss = -ln p = {-np.log(p[0]):.3f}", fontsize=9)
    axs[1].bar(names, p2, color=[GREEN, RED, RED, RED]); axs[1].set_ylim(0, 1)
    axs[1].set_title(f"positive logit을 3.0으로 -> p(pos)={p2[0]:.3f}\nloss = {-np.log(p2[0]):.3f}  (더 좋음)", fontsize=9)
    dc1 = -2.0 + np.log(np.exp(0.5) + np.exp(0.2) + np.exp(0.1))
    dc2 = -3.0 + np.log(np.exp(0.5) + np.exp(0.2) + np.exp(0.1))
    axs[2].bar(["InfoNCE\n(2.0)", "InfoNCE\n(3.0)", "Decoupled\n(2.0)", "Decoupled\n(3.0)", "무작위\nln 4"], [-np.log(p[0]), -np.log(p2[0]), dc1, dc2, np.log(4)], color=[BLUE, BLUE, ORANGE, ORANGE, GRAY])
    axs[2].axhline(0, color="k", lw=0.5)
    axs[2].set_title("같은 logit에서 두 loss 비교\nDecoupled = 분모에서 positive 항 제거 (논문 식 4)", fontsize=9)
    for i, v in enumerate([-np.log(p[0]), -np.log(p2[0]), dc1, dc2, np.log(4)]):
        axs[2].text(i, v + (0.05 if v >= 0 else -0.12), f"{v:.3f}", ha="center", fontsize=8)
    fig.suptitle("contrastive loss 손계산 (일: τ=1 장난감 값; HARIVO 실제는 τ=0.1, 코사인 유사도)", fontsize=10)
    save(fig, "03_diag_infonce")


def d_i2v_concat():
    fig, ax = canvas(13, 5.0, (0, 13), (0, 5.0))
    ax.text(6.5, 4.75, "I2V와 first-last-frame 조건: 잡음 latent 옆에 '조건 latent'를 채널 방향으로 이어 붙임 (Wan-I2V, HunyuanVideo I2V, Wan-Move의 공통 틀; 논문 + 일)", ha="center", fontsize=9.5)
    labels = [("T2V", [0] * 9), ("I2V", [1] + [0] * 8), ("FLF2V", [1] + [0] * 7 + [1])]
    for r, (nm, m) in enumerate(labels):
        y = 3.5 - r * 1.2
        ax.text(0.1, y + 0.3, nm, fontsize=9.5, fontweight="bold")
        for i in range(9):
            box(ax, 1.3 + i * 0.62, y, 0.56, 0.6, "", fc=BLUE if m[i] else "white", lw=1)
            ax.text(1.3 + i * 0.62 + 0.28, y + 0.3, "주어짐" if m[i] else "?", ha="center", va="center", fontsize=5.5 if m[i] else 8, color="#555")
        ax.text(7.2, y + 0.3, f"생성할 칸 {9 - sum(m)}/9", fontsize=8.5)
    box(ax, 9.3, 2.0, 1.55, 1.8, "noisy latent\nx_t\n[T',h,w,C]", fc=YELLOW, fs=8)
    box(ax, 10.95, 2.0, 1.0, 1.8, "mask\n(있다면)\n[T',h,w,1]", fc=GRAY, fs=7.5)
    box(ax, 12.0, 2.0, 1.0, 1.8, "조건 latent\nVAE(첫 프레임\n+0 채움)", fc=ORANGE, fs=6.5)
    ax.text(11.1, 1.65, "채널 방향 concat -> DiT 입력 [T',h,w, 2C(+1)]", ha="center", fontsize=8.5)
    ax.text(0.1, 0.5, "핵심: 조건이 '토큰'이 아니라 '채널'로 들어가므로 위치가 정렬된다(조건 latent의 프레임 i가 잡음 latent의 프레임 i와 같은 자리). Wan-Move 논문: 이 조건 latent z_image의 빈 프레임(0 채움)에 첫 프레임 feature를 궤적 따라 복제하여 모션을 알림.", fontsize=8.2, wrap=True)
    save(fig, "03_diag_i2v_concat")


def d_wanmove_toy():
    fig, axs = plt.subplots(1, 4, figsize=(14, 4.0))
    G = 6
    path = [(1, 1), (2, 2), (3, 3), (4, 4)]
    feat = {"A": "#d62728"}
    for k, ax in enumerate(axs):
        ax.set_xlim(0, G); ax.set_ylim(0, G); ax.set_aspect("equal"); ax.axis("off")
        for i in range(G):
            for j in range(G):
                ax.add_patch(Rectangle((j, G - 1 - i), 1, 1, fc="white", ec="#aaa", lw=0.6))
        if k == 0:
            ax.set_title("1) 첫 프레임 latent z[0]\n(칸마다 feature, 빨강 = 점 A의 feature)", fontsize=9)
            i, j = path[0]; ax.add_patch(Rectangle((j, G - 1 - i), 1, 1, fc="#d62728", ec="k", lw=1.5)); ax.text(j + .5, G - 0.5 - i, "A", ha="center", va="center", color="w", fontweight="bold")
        else:
            ax.set_title(f"{k+1}) latent 프레임 {k}의 condition feature\n궤적이 지나는 칸에만 A의 feature를 복제, 나머지 0", fontsize=9)
            for q in range(1, k + 1):
                i, j = path[q - 1] if k == 1 else path[q]
            i, j = path[k] if k < len(path) else path[-1]
            ax.add_patch(Rectangle((j, G - 1 - i), 1, 1, fc="#d62728", ec="k", lw=1.5)); ax.text(j + .5, G - 0.5 - i, "A", ha="center", va="center", color="w", fontweight="bold")
            ip, jp = path[k - 1]
            ax.add_patch(Rectangle((jp, G - 1 - ip), 1, 1, fc="none", ec="#d62728", lw=1, ls=":"))
    fig.suptitle("Wan-Move의 latent feature replication 장난감 예 (6x6 latent, 점 A, 4개 latent 프레임; 논문 식 (3)의 단순화; 일)\n나머지 칸은 모두 0이며 빈 프레임은 '0 채움' 상태에서 시작", fontsize=10)
    save(fig, "03_diag_wanmove_toy")


def d_motion_prompting_toy():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.2))
    G = 6
    tracks = {"n=1": [(0, 1), (1, 2), (2, 3), (3, 4)], "n=2": [(4, 1), (3, 2), (2, 3), (1, 3)]}
    colors = {"n=1": "#d4a017", "n=2": "#1f77b4"}
    ax = axs[0]
    ax.set_xlim(0, 4); ax.set_ylim(0, 6); ax.axis("off")
    ax.set_title("1) 트랙 p ∈ R^{N x T x 2}\n(N=2, T=4; (행, 열) 좌표)", fontsize=9)
    for n, pts in tracks.items():
        ax.text(0.1, 5.2 if n == "n=1" else 3.4, f"{n}: " + " -> ".join(f"({a},{b})" for a, b in pts), fontsize=8, color=colors[n])
    ax.text(0.1, 2.0, "각 트랙에 무작위 고유 임베딩 ϕ_n ∈ R^C\n(트랙을 구별하는 이름표일 뿐)", fontsize=8.5)
    for t in (1, 2):
        ax = axs[t]
        ax.set_xlim(0, G); ax.set_ylim(0, G); ax.set_aspect("equal"); ax.axis("off")
        tt = 1 if t == 1 else 3
        ax.set_title(f"{t+1}) 시각 t={tt}의 조건 c[t] ∈ R^(H x W x C)\n트랙이 지나는 칸에 ϕ_n을 씀, 나머지는 0", fontsize=9)
        for i in range(G):
            for j in range(G):
                ax.add_patch(Rectangle((j, G - 1 - i), 1, 1, fc="white", ec="#aaa", lw=0.6))
        for n, pts in tracks.items():
            i, j = pts[tt]
            ax.add_patch(Rectangle((j, G - 1 - i), 1, 1, fc=colors[n], ec="k"))
            ax.text(j + .5, G - .5 - i, "ϕ" + n[-1], ha="center", va="center", fontsize=8)
    fig.suptitle("Motion Prompting의 인코딩 (논문 식 (1): c[t, x, y] = v[n,t] ϕ_n; 겹치면 더함; 일: 직접 그린 도식)", fontsize=10)
    save(fig, "03_diag_motionprompting_toy")


def d_controlnet_zero():
    fig, ax = canvas(12.5, 4.5, (0, 12.5), (0, 4.5))
    ax.text(6.2, 4.25, "ControlNet의 zero convolution: 학습 시작 직후에는 원래 모델과 완전히 같은 출력 (일: 숫자 장난감; 구조는 논문 Fig.2)", ha="center", fontsize=9.5)
    box(ax, 0.3, 2.0, 2.2, 1.0, "입력 x\n[2.0, -1.0]", fc=YELLOW, fs=9)
    box(ax, 3.4, 2.5, 2.7, 0.9, "잠금된 원본 블록 F(x)\n= [1.0, 0.5]", fc=GRAY, fs=9)
    box(ax, 3.4, 0.6, 2.7, 1.2, "trainable copy F'(x + Z1(c))\nc=조건 (예: 트랙)", fc=BLUE, fs=8.5)
    box(ax, 6.7, 0.7, 1.5, 0.9, "Z2 (zero conv)\n가중치 0", fc=ORANGE, fs=8.5)
    box(ax, 9.0, 1.9, 3.0, 1.2, "y_c = F(x) + Z2(F'(...))\n초기: [1.0, 0.5] + [0,0]\n= [1.0, 0.5]", fc=GREEN, fs=8.5)
    arrow(ax, 2.5, 2.5, 3.4, 2.9); arrow(ax, 2.5, 2.4, 3.4, 1.4); arrow(ax, 6.1, 2.95, 9.0, 2.7); arrow(ax, 6.1, 1.2, 6.7, 1.15); arrow(ax, 8.2, 1.15, 9.0, 2.1)
    ax.text(0.3, 0.2, "학습이 진행되면 Z2의 가중치가 0에서 벗어나며 조건 신호가 서서히 스며듦. 그래서 사전학습된 모델이 처음부터 망가지지 않는다. 대가: 복사본 때문에 메모리/연산이 대략 2배(교수 강의).", fontsize=8.5)
    save(fig, "03_diag_controlnet_zero")


def d_camera_invariance():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.3))
    ax = axs[0]
    ax.set_xlim(-1, 15); ax.set_ylim(-1, 4); ax.set_aspect("equal")
    ax.plot([1, 3], [1, 1], "o", color="#d2691e", ms=10); ax.plot([11, 13], [1, 1], "o", color="#1f77b4", ms=10)
    ax.annotate("", xy=(3, 1.3), xytext=(1, 1.3), arrowprops=dict(arrowstyle="<->")); ax.text(2, 1.6, "상대 이동 Δx = 2", ha="center", fontsize=8)
    ax.annotate("", xy=(13, 1.3), xytext=(11, 1.3), arrowprops=dict(arrowstyle="<->")); ax.text(12, 1.6, "상대 이동 Δx = 2", ha="center", fontsize=8)
    ax.text(2, 0.2, "장면 A: 절대 x = 1, 3", ha="center", fontsize=8.5, color="#d2691e"); ax.text(12, 0.2, "장면 B (+10 평행이동): 절대 x = 11, 13", ha="center", fontsize=8.5, color="#1f77b4")
    ax.set_title("절대 인코딩은 값이 바뀌고 상대 인코딩은 그대로\n(슬라이드 p41의 'Better generalization' 직관; 일)", fontsize=9.5)
    ax.axis("off")
    ax = axs[1]
    ax.set_xlim(-1.2, 1.6); ax.set_ylim(-1.2, 1.6); ax.set_aspect("equal"); ax.axis("off")
    o = np.array([1.0, 0.0]); d = np.array([0.0, 1.0])
    ax.plot(*o, "ko"); ax.text(o[0] + .05, o[1] - .15, "o=(1,0)", fontsize=8)
    ax.annotate("", xy=o + d, xytext=o, arrowprops=dict(arrowstyle="->", color="r", lw=2)); ax.text(o[0] + .05, 0.5, "d=(0,1)", color="r", fontsize=8)
    m = o[0] * d[1] - o[1] * d[0]
    ax.text(-1.1, 1.45, f"Plücker 6차원: (d, m=o×d)  (3D: o=(1,0,0), d=(0,0,1) -> m=(0,-1,0))\n2D 장난감: m = o_x d_y - o_y d_x = {m:.0f}", fontsize=8.2, va="top")
    ax.set_title("화소마다 광선 한 개를 (방향, 모멘트)로 적음\n한 프레임 -> H x W x 6 맵", fontsize=9.5)
    save(fig, "03_diag_camera_plucker")


def d_open_closed():
    fig, axs = plt.subplots(2, 1, figsize=(12.5, 5.6))
    ax = axs[0]
    ax.set_xlim(0, 20); ax.set_ylim(0, 3); ax.axis("off")
    ax.set_title("open loop: 조건을 미리 다 주고 5프레임 x 4스텝을 '한 덩어리'로 노이즈 제거 (모델 호출 4번, 각 호출이 5프레임 전체)", fontsize=9.5, loc="left")
    for s in range(4):
        for f in range(5):
            ax.add_patch(Rectangle((3 + s * 4 + f * 0.7, 1.0), 0.65, 1.0, fc=[RED, ORANGE, YELLOW, GREEN][s], ec=DARK, lw=0.5))
        ax.text(3 + s * 4 + 1.7, 0.6, f"호출 {s+1}", ha="center", fontsize=8)
    ax.text(0.1, 1.4, "조건 전부\n(text, pose,\ncamera)", fontsize=8)
    ax = axs[1]
    ax.set_xlim(0, 20); ax.set_ylim(0, 3); ax.axis("off")
    ax.set_title("closed loop: 프레임이 나올 때마다 action 입력 (프레임당 4스텝이면 5 x 4 = 20번 호출, 각 호출은 1프레임 분량; 일: 단순화 가정)", fontsize=9.5, loc="left")
    for f in range(5):
        x = 0.5 + f * 3.8
        for s in range(4):
            ax.add_patch(Rectangle((x + s * 0.55, 1.0), 0.5, 1.0, fc=[RED, ORANGE, YELLOW, GREEN][s], ec=DARK, lw=0.5))
        ax.text(x + 1.1, 0.55, f"프레임 {f+1}", ha="center", fontsize=8)
        ax.text(x + 2.6, 1.5, f"a{f+1}", fontsize=10, color="#b02020", fontweight="bold")
        ax.annotate("", xy=(x + 3.3, 1.5), xytext=(x + 2.3, 1.5), arrowprops=dict(arrowstyle="->", color="#b02020"))
    save(fig, "03_diag_open_closed")


def d_data_funnel():
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.4))
    ax = axs[0]
    names = ["LVD (필터 전)", "LVD-F (필터 후)", "WebVid-10M", "InternVid"]
    vals = [577, 152, 10.7, 234]
    ax.barh(names, vals, color=[GRAY, GREEN, BLUE, BLUE])
    for i, v in enumerate(vals):
        ax.text(v + 6, i, f"{v}M 클립", va="center", fontsize=9)
    ax.invert_yaxis(); ax.set_xlim(0, 700)
    ax.set_title("Stable Video Diffusion의 큐레이션 (논문 Table 1)\n577M -> 152M 클립, 212.09 -> 50.64년 분량(약 26%만 남음)", fontsize=9.5)
    ax = axs[1]
    ax.axis("off")
    stages = ["raw video", "shot detection", "motion + aesthetics", "logo/text removal", "VLM recaption", "training set"]
    keep = [100, 85, 60, 52, 52, 52]
    ax.set_xlim(0, 10); ax.set_ylim(0, 7)
    for i, (s, k) in enumerate(zip(stages, keep)):
        w = 8 * k / 100
        ax.add_patch(Rectangle((5 - w / 2, 6.2 - i * 1.0), w, 0.8, fc=[GRAY, GRAY, YELLOW, YELLOW, BLUE, GREEN][i], ec=DARK))
        ax.text(5, 6.6 - i * 1.0, f"{s}  ({k}%)", ha="center", va="center", fontsize=8.5)
    ax.set_title("슬라이드 p22의 파이프라인과 '남는 비율'의 예 (비율은 가정 (일); 실제 비율은 모델별 비공개)", fontsize=9)
    save(fig, "03_diag_data_funnel")


def d_eval_toys():
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.1))
    ax = axs[0]
    x = np.linspace(-5, 6, 400)
    g = lambda m, s: np.exp(-(x - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
    ax.plot(x, g(0, 1), label="진짜 비디오 feature: N(0, 1)"); ax.plot(x, g(0.5, 1.5), label="생성 비디오 feature: N(0.5, 1.5²)")
    ax.legend(fontsize=7.5)
    ax.set_title("FVD의 핵심: 두 가우시안 사이의 거리\n1차원 장난감: (0-0.5)² + (1 + 2.25 - 2·1·1.5) = 0.25 + 0.25 = 0.5", fontsize=9)
    ax = axs[1]
    names = ["프레임 일관성\n(A 영상)", "프레임 일관성\n(B 영상)"]
    ax.bar(["이웃 프레임 유사도\nA (매끈)", "B (깜빡임)"], [0.97, 0.78], color=[GREEN, RED])
    ax.set_ylim(0, 1); ax.set_title("깜빡임/부드러움류 지표(예: VBench의 temporal flickering, motion smoothness)의 직관\n수치는 가정 (일)", fontsize=9)
    ax = axs[2]
    ax.axis("off")
    ax.text(0, 0.95, "비디오 평가의 세 갈래", fontsize=10, fontweight="bold", va="top")
    ax.text(0, 0.82, "1) 분포 지표: FVD (I3D feature의 평균/공분산)\n     낮을수록 좋음. 영상 품질+움직임을 한 숫자로\n2) 정렬 지표: CLIPSIM = 영상 프레임-텍스트\n     CLIP 코사인 유사도 평균 (높을수록 좋음)\n3) 다차원 벤치마크: VBench(16개 차원), Wan-Bench\n     + 사람 선호 평가(승/무/패율)\n4) 조건 제어 지표: PSNR/SSIM, EPE(궤적 끝점 오차)\n     예: Wan-Move EPE 2.6 vs 3.2~3.4 (논문 Table 1)", fontsize=8.5, va="top")
    save(fig, "03_diag_eval_toys")


def d_what_when():
    fig, ax = canvas(13, 5.6, (0, 13), (0, 5.6))
    ax.text(6.5, 5.35, "슬라이드 p25/p47의 what x when 표에 이 장의 방법을 얹은 지도 (일: 직접 그린 도식)", ha="center", fontsize=10)
    cols = ["content", "appearance", "structure", "viewpoint", "motion", "dynamics"]
    rows = ["per frame,\nclosed loop", "per frame,\nopen loop", "once, before\ngeneration"]
    for j, c in enumerate(cols):
        ax.text(2.6 + j * 1.75, 4.8, c, ha="center", fontsize=9, fontweight="bold")
    for i, r in enumerate(rows):
        ax.text(1.3, 3.8 - i * 1.3, r, ha="center", va="center", fontsize=9)
        for j in range(6):
            ax.add_patch(Rectangle((1.75 + j * 1.75, 3.3 - i * 1.3), 1.75, 1.3, fc="#fbe5d6" if i == 0 else "white", ec="#bbb"))
    cell = {(0, 5): "action\n(GameNGen, Genie 2,\nDIAMOND, Cosmos)", (1, 2): "pose, depth, flow\n(ControlNet계,\nAnimate Anyone)", (1, 3): "camera\n(Plücker, PRoPE,\nUCPE)", (1, 4): "drag, track\n(Motion Prompting,\nWan-Move, warped noise)", (2, 0): "text\n(+ prompt rewriter)", (2, 1): "image, reference\n(첫 프레임, FLF)"}
    for (i, j), t in cell.items():
        box(ax, 1.85 + j * 1.75, 3.4 - i * 1.3, 1.55, 1.1, t, fc=BLUE, fs=6.8)
    ax.text(6.5, 0.2, "행 = 조건이 도착하는 시점, 열 = 신호의 의미. 맨 위 행만 closed loop (월드 모델로 이어짐). 같은 열이라도 시점이 다르면 다른 칸.", ha="center", fontsize=8.5)
    save(fig, "03_diag_what_when")


if __name__ == "__main__":
    for fn in (d_harivo_shapes, d_noise_corr, d_infonce, d_i2v_concat, d_wanmove_toy, d_motion_prompting_toy, d_controlnet_zero, d_camera_invariance, d_open_closed, d_data_funnel, d_eval_toys, d_what_when):
        fn()
