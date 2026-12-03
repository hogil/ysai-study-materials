#!/usr/bin/env python
"""Chapter 08 diagrams, part A (policy basics, UniPi). Usage: python -P tools/v4_ch08_diags_a.py
Outputs figures/08_diag_*.png (existing files are never overwritten unless CH08_FORCE=1)."""
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("\\", 1)[0] if "\\" in __file__ else __file__.rsplit("/", 1)[0])
from v4_ch08_lib import *  # noqa: E402,F403


def d_policy_loop():
    W, H = 12, 6.2
    fig, ax = new(W, H)
    title(ax, "정책(policy)과 순차적 의사결정: 관측 -> 행동 -> 세상이 바뀜 -> 다음 관측", W, H)
    xs = [0.4, 4.4, 8.4]
    for i, x in enumerate(xs):
        box(ax, x, 3.6, 3.2, 1.2, f"관측 s{i}\n(카메라 영상 + 목표 문장)", fc=BLUE, fs=10)
        box(ax, x + 0.5, 1.9, 2.2, 0.9, f"정책 pi\n행동 a{i} = pi(s{i}, 목표)", fc=YELLOW, fs=9.5)
        arrow(ax, (x + 1.6, 3.6), (x + 1.6, 2.8))
        if i < 2:
            arrow(ax, (x + 2.7, 2.35), (xs[i + 1] + 1.6, 3.6), rad=-0.3)
            txt(ax, x + 3.6, 3.0, "세상이 바뀜\n(로봇 팔 이동)", fs=8.5, color="#8a1c1c")
    txt(ax, 6, 0.9, "행동을 한 번에 하나씩 내고, 그 결과(바뀐 장면)가 다음 결정의 입력이 된다 = sequential decision making\n"
        "정책은 '이 함수의 역할 이름'일 뿐이다: 신경망일 수도, 규칙일 수도, (UniPi처럼) 생성모델+역동역학 조합일 수도 있다.", fs=10)
    save(fig, "08_diag_policy_loop.png")


def d_mdp_vs_updp():
    W, H = 12, 6.4
    fig, ax = new(W, H)
    title(ax, "MDP(고전 RL)가 불편한 세 곳과 UniPi(UPDP)의 대응", W, H)
    box(ax, 0.3, 5.1, 5.2, 0.6, "Markov Decision Process (RL)", fc=GRAY, bold=True)
    box(ax, 6.5, 5.1, 5.2, 0.6, "Unified Predictive Decision Process (UniPi)", fc=GREEN, bold=True)
    rows = [("1. 환경마다 상태 인터페이스가 따로\n(MuJoCo 관절 공간 vs Atari 픽셀)", "1. 영상(이미지 열) = 공통 상태\n어떤 환경이든 카메라로 찍힘"),
            ("2. 보상 함수를 태스크마다 설계\n(서 있는 시간, 공과의 거리 ...)", "2. 텍스트로 목표를 말함\n보상 설계 불필요"),
            ("3. 동역학 T(s'|s,a)가 환경 x 에이전트마다 하나", "3. 어떤 비디오 기반 계획기든 교체 가능\n(행동 변환만 로봇별 소형 모델)")]
    for i, (l, r) in enumerate(rows):
        y = 3.9 - i * 1.5
        box(ax, 0.3, y, 5.2, 1.1, l, fc=RED, fs=9.5)
        box(ax, 6.5, y, 5.2, 1.1, r, fc=BLUE, fs=9.5)
        arrow(ax, (5.55, y + 0.55), (6.45, y + 0.55))
    txt(ax, 6, 0.3, "UPDP = <X(이미지 공간), C(텍스트 과제 공간), H(지평 길이), rho(.|x0,c) 조건부 비디오 생성기>  (논문 Sec. 2.2)", fs=9.5)
    save(fig, "08_diag_mdp_vs_updp.png")


def d_dyn_explosion():
    fig, axs = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1.2, 1]})
    ax = axs[0]
    E, A = 6, 4
    ax.set_xlim(0, A)
    ax.set_ylim(0, E)
    for e in range(E):
        for a in range(A):
            ax.add_patch(Rectangle((a, e), 0.92, 0.92, fc=RED, ec=DARK))
            ax.text(a + 0.46, e + 0.46, f"T(e{e+1},a{a+1})", ha="center", va="center", fontsize=7.5)
    ax.set_xticks([x + 0.46 for x in range(A)])
    ax.set_xticklabels([f"로봇 {i+1}" for i in range(A)])
    ax.set_yticks([y + 0.46 for y in range(E)])
    ax.set_yticklabels([f"환경 {i+1}" for i in range(E)])
    ax.set_title("고전 MDP: 환경 E x 에이전트 A = 24개의 동역학 모델 (그림 6x4)\nE=100, A=10이면 1,000개 (일: 가상 수치)", fontsize=10)
    ax = axs[1]
    ax.axis("off")
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 6)
    box(ax, 0.3, 3.2, 5.4, 1.6, "비디오 모델 1개 (공유)\n텍스트 + 첫 프레임 -> 미래 프레임", fc=GREEN, fs=10)
    for i in range(4):
        box(ax, 0.3 + i * 1.4, 1.0, 1.2, 1.2, f"역동역학\n로봇 {i+1}\n(소형)", fc=YELLOW, fs=8.5)
        arrow(ax, (0.9 + i * 1.4, 3.2), (0.9 + i * 1.4, 2.2))
    ax.set_title("UniPi: 큰 모델 1개 + 로봇별 작은 모델 A개", fontsize=10)
    save(fig, "08_diag_dyn_explosion.png")


def d_unipi_shapes():
    W, H = 13, 7.2
    fig, ax = new(W, H)
    title(ax, "UniPi의 텐서 흐름 (시뮬레이션 설정, 논문 부록 A.1의 값; 채널 수는 일: 컬러 3채널 가정)", W, H, fs=12)
    box(ax, 0.2, 5.4, 2.2, 1.0, "현재 관측 x0\n3 x 48 x 64", fc=BLUE, fs=9.5)
    box(ax, 0.2, 4.0, 2.2, 1.0, "텍스트 c -> T5-XXL\n(4.6B, 고정 임베딩)", fc=PINK, fs=9)
    box(ax, 3.0, 5.4, 2.4, 1.0, "tile: x0를 10번 복제\n10 x 3 x 48 x 64", fc=BLUE, fs=9.5)
    box(ax, 3.0, 4.0, 2.4, 1.0, "노이즈 tau_k\n10 x 3 x 48 x 64", fc=GRAY, fs=9.5)
    box(ax, 5.9, 4.4, 2.3, 1.7, "채널 concat\n10 x 6 x 48 x 64\n-> Video U-Net 1.7B\n(denoise 반복)", fc=YELLOW, fs=9)
    box(ax, 8.7, 5.0, 2.0, 1.0, "coarse 계획\n10프레임\n(8프레임 간격)", fc=GREEN, fs=9)
    box(ax, 8.7, 3.2, 2.2, 1.2, "temporal SR (1.7B)\n입력: 노이즈 20 x 3 +\ncoarse 계획 10 x 3\n-> 20 x 3 x 48 x 64", fc=YELLOW, fs=8.2)
    box(ax, 11.2, 3.2, 1.7, 1.2, "fine 계획\n20프레임\n(4프레임 간격)", fc=GREEN, fs=9)
    box(ax, 11.0, 1.4, 2.0, 1.2, "역동역학\n(소형 CNN)\n프레임 -> 제어", fc=ORANGE, fs=8.8)
    box(ax, 8.4, 1.4, 2.2, 1.2, "관절 6 + 접촉 1\n= 7-d 행동 x 20", fc=PINK, fs=9)
    arrow(ax, (2.4, 5.9), (3.0, 5.9))
    arrow(ax, (5.4, 5.9), (5.9, 5.6))
    arrow(ax, (5.4, 4.5), (5.9, 4.9))
    arrow(ax, (2.4, 4.5), (3.0, 4.5), ls="--")
    arrow(ax, (8.2, 5.4), (8.7, 5.5))
    arrow(ax, (9.7, 5.0), (9.7, 4.4))
    arrow(ax, (10.9, 3.8), (11.2, 3.8))
    arrow(ax, (12.0, 3.2), (12.0, 2.6), rad=0)
    arrow(ax, (11.0, 2.0), (10.6, 2.0))
    txt(ax, 6.5, 0.6, "실행: 7-d 행동을 PyBullet 관절 제어기로 실행(2초 timeout). 논문의 모든 실험은 open-loop(재계획 없음).\n"
        "슬라이드의 '첫 프레임으로 되돌아가는 화살표'는 closed-loop(MPC) 변형을 뜻한다 (논문 Sec. 3.2).", fs=9.5)
    save(fig, "08_diag_unipi_shapes.png")


def d_tiling_toy():
    W, H = 12, 6
    fig, ax = new(W, H)
    title(ax, "타일링(tiling) 손계산: 모든 미래 칸이 처음 장면을 직접 본다 (일: 장면을 숫자 1개로 단순화)", W, H, fs=12)
    txt(ax, 1.2, 5.1, "x0 = [5]", fs=11, bold=True)
    arrow(ax, (2.0, 5.1), (2.9, 5.1))
    for i in range(3):
        box(ax, 3.0 + i * 1.2, 4.7, 1.0, 0.8, "5", fc=BLUE, fs=12)
    txt(ax, 3.0 + 1.8, 5.8, "tile -> [5, 5, 5]", fs=10)
    txt(ax, 1.4, 3.6, "노이즈 칸", fs=10, bold=True)
    for i, v in enumerate([0.3, -1.2, 0.8]):
        box(ax, 3.0 + i * 1.2, 3.2, 1.0, 0.8, f"{v}", fc=GRAY, fs=12)
    txt(ax, 8.0, 4.3, "채널 방향으로 이어 붙임", fs=10)
    for i, v in enumerate([0.3, -1.2, 0.8]):
        box(ax, 3.0 + i * 1.2, 1.7, 1.0, 0.9, f"({v}, 5)", fc=YELLOW, fs=11)
    arrow(ax, (3.5, 4.7), (3.5, 2.6), ls="--")
    arrow(ax, (3.5, 3.2), (3.5, 2.6))
    txt(ax, 7.4, 2.15, "<- 각 칸의 입력 (노이즈, 조건): 칸 1, 2, 3 모두 '처음 값이 5'를 직접 본다", fs=10, ha="left")
    box(ax, 0.6, 0.2, 10.8, 0.9, "tiling 없이 '맨 앞에만 붙이면': 칸 3은 칸 1, 2를 거쳐서만 5를 짐작 -> 시간이 갈수록 색/물체가 바뀌는 drift\n"
        "논문: 모델 입력은 노이즈 프레임과 타일된 관측을 채널로 concat (Video U-Net의 입력 채널이 2배)", fc=GREEN, fs=9.5)
    save(fig, "08_diag_tiling_toy.png")


def d_temporal_hier():
    W, H = 13, 5.6
    fig, ax = new(W, H)
    title(ax, "계층적 계획: 듬성듬성한 키프레임 10장 -> 시간축 super-resolution으로 20장 (논문 부록 A.1의 값)", W, H, fs=12)
    n = 80
    x0, x1 = 0.8, 12.4
    for label, y, step, col in [("원래 시간축(80 프레임 길이)", 4.4, 1, GRAY), ("1단계 coarse: 8프레임 간격 = 10장", 3.0, 8, GREEN), ("2단계 fine: 4프레임 간격 = 20장", 1.6, 4, YELLOW)]:
        txt(ax, x0, y + 0.55, label, ha="left", fs=10, bold=True)
        ax.plot([x0, x1], [y, y], color=DARK, lw=1)
        for f in range(0, n, step):
            xx = x0 + (x1 - x0) * f / n
            if step == 1:
                ax.plot([xx, xx], [y - 0.07, y + 0.07], color=DARK, lw=0.4)
            else:
                ax.add_patch(Rectangle((xx - 0.12, y - 0.18), 0.24, 0.36, fc=col, ec=DARK))
    arrow(ax, (6.6, 3.0 - 0.25), (6.6, 1.6 + 0.3), color="#8a1c1c")
    txt(ax, 7.3, 2.3, "temporal super-resolution\n(빈 칸을 채운다)", fs=9.5, ha="left", color="#8a1c1c")
    txt(ax, 6.6, 0.5, "프레임이 모자란 칸을 모델이 만든 새 프레임으로 채우므로 '슬로모션'과 같다. 이미지 SR은 가로/세로 축을, 이 SR은 시간 축을 늘린다.\n(수치 80, 8, 4는 10x48x64 -> 20x48x64 설정에서 유추한 일: 설명용 길이)", fs=9)
    save(fig, "08_diag_temporal_hier.png")


def d_inverse_dyn_toy():
    fig, axs = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axs[0]
    pts = [(10, 20), (12, 20), (14, 18), (14, 15), (14, 15)]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, "o-", color="#2a6f97", lw=2)
    for i, (x, y) in enumerate(pts):
        ax.annotate(f"x{i}", (x, y), textcoords="offset points", xytext=(6, 6), fontsize=10)
    acts = [(2, 0), (2, -2), (0, -3), (0, 0)]
    for i, (dx, dy) in enumerate(acts):
        ax.annotate("", xy=(pts[i + 1][0], pts[i + 1][1]), xytext=pts[i], arrowprops=dict(arrowstyle="->", color="#c1121f", lw=1.8))
    ax.set_xlim(8, 16)
    ax.set_ylim(13, 22)
    ax.set_xlabel("그리퍼 x (cm)")
    ax.set_ylabel("그리퍼 y (cm)")
    ax.set_title("생성된 비디오 속 그리퍼 위치 (일: 가상 수치)", fontsize=10)
    ax.grid(alpha=0.3)
    ax = axs[1]
    ax.axis("off")
    rows = [["쌍", "(x_t, x_t+1)", "a_t = 차이"], ["0", "(10,20)->(12,20)", "(+2, 0)"], ["1", "(12,20)->(14,18)", "(+2, -2)"],
            ["2", "(14,18)->(14,15)", "(0, -3)"], ["3", "(14,15)->(14,15)", "(0, 0) 정지"]]
    tb = ax.table(cellText=rows, loc="center", cellLoc="center", colWidths=[0.15, 0.45, 0.4])
    tb.auto_set_font_size(False)
    tb.set_fontsize(10)
    tb.scale(1, 2)
    ax.set_title("인접 프레임 쌍 -> 행동 (실제는 픽셀 입력 CNN이 회귀)", fontsize=10)
    save(fig, "08_diag_inverse_dyn_toy.png")


def d_ik_fk():
    fig, axs = plt.subplots(1, 2, figsize=(11, 5))
    L = 1.0
    t1, t2 = math.radians(30), math.radians(60)
    ex = L * math.cos(t1) + L * math.cos(t1 + t2)
    ey = L * math.sin(t1) + L * math.sin(t1 + t2)
    j = (L * math.cos(t1), L * math.sin(t1))
    ax = axs[0]
    ax.plot([0, j[0], ex], [0, j[1], ey], "o-", lw=4, color="#2a6f97")
    ax.text(0.05, -0.12, "관절1 theta1=30도", fontsize=9)
    ax.text(j[0] + 0.05, j[1] - 0.1, "theta2=60도", fontsize=9)
    ax.text(ex + 0.05, ey, f"끝점 ({ex:.3f}, {ey:.2f})", fontsize=10, color="#c1121f")
    ax.set_title("Forward kinematics: 관절각 -> 끝점 (식 하나로 계산)", fontsize=10)
    ax.set_xlim(-0.3, 1.8)
    ax.set_ylim(-0.3, 2.0)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax = axs[1]
    t2b = -t2
    j2 = (L * math.cos(t1 + (t1 * 0) + math.atan2(math.sin(t2b), 1 + math.cos(t2b)) * 0), 0)
    a1 = math.atan2(ey, ex) - math.atan2(math.sin(t2b), 1 + math.cos(t2b))
    jb = (L * math.cos(a1), L * math.sin(a1))
    ax.plot([0, j[0], ex], [0, j[1], ey], "o-", lw=4, color="#2a6f97", label="해 1: (30도, +60도)")
    ax.plot([0, jb[0], ex], [0, jb[1], ey], "o--", lw=3, color="#f4a261", label="해 2: (%.0f도, -60도)" % math.degrees(a1))
    ax.legend(loc="lower right", fontsize=9)
    ax.set_title("Inverse kinematics: 끝점 -> 관절각 (해가 둘일 수 있음)", fontsize=10)
    ax.set_xlim(-0.3, 1.8)
    ax.set_ylim(-0.3, 2.0)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    save(fig, "08_diag_ik_fk.png")


def d_idm_arch():
    W, H = 13, 4.6
    fig, ax = new(W, H)
    title(ax, "UniPi 역동역학 모델 블록 (논문 부록 A.2): 이미지 -> 7차원 제어를 MSE로 회귀", W, H, fs=12)
    items = [("관측 이미지\n3 x 48 x 64", BLUE), ("Conv 3x3\n-> C채널", YELLOW), ("3 x [Conv 3x3\n+ 잔차 연결]", YELLOW), ("평균 풀링\n(모든 픽셀 위치)\n-> C", GREEN), ("MLP (128, 7)\n-> 7", ORANGE), ("제어 a\n관절 6 + 접촉 1", PINK)]
    for i, (t, c) in enumerate(items):
        box(ax, 0.3 + i * 2.1, 1.7, 1.8, 1.4, t, fc=c, fs=9.3)
        if i:
            arrow(ax, (0.3 + i * 2.1 - 0.3, 2.4), (0.3 + i * 2.1, 2.4))
    txt(ax, 6.5, 0.7, "Adam, 기울기 노름 clip 1, lr 1e-4, 2M step, 10k step 선형 warm-up. 채널 수 C는 논문에 적혀 있지 않다(확인 불가).\n"
        "소형 CNN이라 '태스크/로봇별로 따로 학습' 가능하지만, (프레임, 행동) 정답 쌍(GT action-video pairs)이 있어야 한다.", fs=9.3)
    save(fig, "08_diag_idm_arch.png")


def d_open_closed():
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 5), gridspec_kw={"width_ratios": [1.15, 1]})
    ax = axs[0]
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.text(5, 5.7, "open-loop vs closed-loop", ha="center", fontsize=11, fontweight="bold")
    ax.text(0.1, 4.7, "open-loop\n(논문 실험)", fontsize=9.5, va="center")
    box(ax, 1.9, 4.4, 1.6, 0.6, "계획 1회", fc=GREEN, fs=9)
    for i in range(5):
        box(ax, 3.8 + i * 1.2, 4.4, 1.0, 0.6, f"a{i}", fc=ORANGE, fs=9)
    arrow(ax, (3.5, 4.7), (3.8, 4.7))
    ax.text(5, 3.9, "계획한 행동 열을 끝까지 실행: 중간에 어긋나도 모른다", ha="center", fontsize=8.5, color="#8a1c1c")
    ax.text(0.1, 2.2, "closed-loop\n(MPC, 슬라이드 화살표)", fontsize=9.5, va="center")
    for k in range(2):
        x = 1.9 + k * 4.0
        box(ax, x, 2.4, 1.2, 0.6, "관측 -> 계획", fc=GREEN, fs=8.5)
        for i in range(2):
            box(ax, x + 1.4 + i * 0.8, 2.4, 0.7, 0.6, f"a{i}", fc=ORANGE, fs=8.5)
    arrow(ax, (3.5, 2.4), (5.9, 2.4), rad=0.0, ls="--")
    ax.text(5, 1.5, "H 스텝(또는 일부)마다 실제 새 관측으로 다시 계획: 오차가 쌓이기 전에 리셋\n단점: 매번 비디오 diffusion을 다시 돌려야 해서 느림(논문 한계: 영상 생성에 약 1분)", ha="center", fontsize=8.5)
    ax = axs[1]
    N = np.arange(0, 31)
    for p, c in [(0.90, "#d62828"), (0.95, "#f77f00"), (0.99, "#2a9d8f")]:
        ax.plot(N, p ** N, color=c, lw=2, label=f"스텝 성공확률 p={p}")
    ax.scatter([20, 20], [0.95 ** 20, 0.99 ** 20], color="k", zorder=5)
    ax.annotate("0.95^20 = 0.358", (20, 0.358), xytext=(21, 0.5), fontsize=9, arrowprops=dict(arrowstyle="->"))
    ax.annotate("0.99^20 = 0.818", (20, 0.818), xytext=(21, 0.9), fontsize=9, arrowprops=dict(arrowstyle="->"))
    ax.set_xlabel("계획 길이 N (독립 가정, 일)")
    ax.set_ylabel("전체 성공확률 p^N")
    ax.legend(fontsize=9)
    ax.grid(alpha=0.3)
    ax.set_title("오차 누적 산수: 긴 open-loop일수록 급락", fontsize=10)
    save(fig, "08_diag_open_closed.png")


def d_cfg_toy():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    ws = np.linspace(0, 4, 41)
    sc, su = 1.4, 1.0
    ax.plot(ws, (1 + ws) * sc - ws * su, lw=2.5, color="#2a6f97")
    for w in (0, 1, 3):
        v = (1 + w) * sc - w * su
        ax.scatter([w], [v], color="#c1121f", zorder=5)
        ax.annotate(f"w={w}: {v:.1f}", (w, v), xytext=(w + 0.1, v - 0.35), fontsize=9)
    ax.axhline(sc, ls="--", color="gray")
    ax.text(2.6, sc + 0.08, "s(조건) = 1.4", fontsize=9, color="gray")
    ax.set_xlabel("가이던스 세기 w")
    ax.set_ylabel("합성된 denoiser 값 (1차원 토이)")
    ax.set_title("s^ = (1+w) s(조건) - w s(무조건), s(조건)=1.4, s(무조건)=1.0 (일)", fontsize=10)
    ax.grid(alpha=0.3)
    ax = axs[1]
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    box(ax, 0.3, 4.0, 4.2, 1.2, "denoiser s(tau_k, k | c, x0)\n텍스트 + 첫 프레임 조건", fc=GREEN, fs=9.5)
    box(ax, 0.3, 1.6, 4.2, 1.2, "denoiser s(tau_k, k)\n조건 없음", fc=GRAY, fs=9.5)
    box(ax, 5.6, 2.8, 4.0, 1.3, "s^ = (1+w) s_c - w s_u\n'조건 방향'을 w배 더 밀어줌", fc=YELLOW, fs=9.5)
    arrow(ax, (4.5, 4.6), (5.6, 3.7))
    arrow(ax, (4.5, 2.2), (5.6, 3.2))
    ax.text(5, 0.7, "w가 크면 텍스트/첫 프레임에 더 충실하지만 다양성/자연스러움이 줄 수 있다 (일 해석)", ha="center", fontsize=9)
    ax.set_title("논문 Sec. 2.3의 classifier-free guidance", fontsize=10)
    save(fig, "08_diag_cfg_toy.png")


def grouped(ax, labels, series, colors, ylim=None, fmt="{:.1f}"):
    n = len(series)
    wd = 0.8 / n
    for i, (name, vals) in enumerate(series.items()):
        xs = np.arange(len(labels)) + i * wd - 0.4 + wd / 2
        b = ax.bar(xs, vals, wd, label=name, color=colors[i], edgecolor="white")
        for x, v in zip(xs, vals):
            ax.text(x, v + 0.8, fmt.format(v), ha="center", fontsize=7)
    ax.set_xticks(np.arange(len(labels)))
    ax.set_xticklabels(labels, fontsize=8)
    if ylim:
        ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.3)


def d_results_table1():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.6, 1]})
    models = ["State+\nTransf. BC", "Image+\nTransf. BC", "Image+TT", "Diffuser", "UniPi"]
    T = {"Seen Place": [19.4, 9.4, 17.4, 9.0, 59.1], "Seen Relation": [8.2, 11.9, 12.8, 11.2, 53.2],
         "Novel Place": [11.9, 9.7, 13.2, 12.5, 60.1], "Novel Relation": [3.7, 7.3, 9.1, 9.6, 46.1]}
    grouped(axs[0], models, T, ["#4285f4", "#ea4335", "#fbbc04", "#34a853"], (0, 70))
    axs[0].legend(fontsize=8)
    axs[0].set_ylabel("task completion accuracy (%)")
    axs[0].set_title("논문 Table 1 (슬라이드 p13). 슬라이드 p16의 막대그래프와 같은 데이터", fontsize=10)
    ax = axs[1]
    drop = {"State+BC": 11.9 - 19.4, "Image+TT": 13.2 - 17.4, "Diffuser": 12.5 - 9.0, "UniPi": 60.1 - 59.1}
    cols = ["#d62828" if v < 0 else "#2a9d8f" for v in drop.values()]
    ax.bar(list(drop.keys()), list(drop.values()), color=cols)
    for i, v in enumerate(drop.values()):
        ax.text(i, v + (0.3 if v >= 0 else -0.9), f"{v:+.1f}", ha="center", fontsize=9)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_title("Seen Place -> Novel Place 변화 (%p)", fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "08_diag_results_table1.png")


def d_ablation():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    labels = ["아무것도\n없음", "+첫 프레임\n조건", "+타일링\n(일관성)", "+시간\n계층(전체)"]
    grouped(ax, labels, {"Place": [13.2, 52.4, 53.2, 59.1], "Relation": [12.4, 34.7, 39.4, 53.2]}, ["#4285f4", "#ea4335"], (0, 70))
    ax.legend()
    ax.set_title("논문 Table 2: 구성요소 제거 실험 (seen 과제, %)", fontsize=10)
    ax = axs[1]
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    steps = [("없음", "13.2 / 12.4", GRAY), ("첫 프레임 조건 추가", "+39.2 / +22.3", GREEN), ("타일링 추가", "+0.8 / +4.7", GREEN), ("시간 계층(super-res) 추가", "+5.9 / +13.8", GREEN)]
    for i, (a, b, c) in enumerate(steps):
        box(ax, 0.3, 4.6 - i * 1.3, 4.6, 1.0, a, fc=c, fs=10)
        box(ax, 5.2, 4.6 - i * 1.3, 4.4, 1.0, "Place / Relation " + b, fc=YELLOW, fs=9.5)
    ax.set_title("단계별 증가분 (%p, 일: 직접 뺄셈)", fontsize=10)
    save(fig, "08_diag_ablation.png")


def d_table3_4():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.5, 1]})
    models = ["State+\nTransf. BC", "Image+\nTransf. BC", "Image+TT", "Diffuser", "UniPi"]
    T = {"Place Bowl": [9.8, 5.3, 4.9, 14.8, 51.6], "Pack Object": [21.7, 5.7, 19.8, 15.9, 75.5], "Pack Pair": [1.3, 7.8, 2.3, 10.5, 45.7]}
    grouped(axs[0], models, T, ["#4285f4", "#ea4335", "#fbbc04"], (0, 85))
    axs[0].legend(fontsize=8)
    axs[0].set_title("논문 Table 3: 멀티태스크 환경(새 과제 3개), %", fontsize=10)
    ax = axs[1]
    labels = ["CLIP\n(x1/2.5)", "FID (낮을수록\n좋음)", "FVD/10\n(낮을수록 좋음)", "성공\n분류기 %"]
    a = [24.43 / 2.5, 17.75, 28.802, 72.6]
    b = [24.54 / 2.5, 14.54, 26.466, 77.1]
    grouped(ax, labels, {"No Pretrain": a, "Pretrain": b}, ["#999999", "#2a9d8f"], (0, 90))
    ax.legend(fontsize=8)
    ax.set_title("논문 Table 4: 실세계(Bridge) 비디오 생성 품질 (일: 척도 맞춤 표기)", fontsize=9.5)
    save(fig, "08_diag_table3_4.png")


def d_vlm_vla_i2v():
    W, H = 12.5, 6
    fig, ax = new(W, H)
    title(ax, "'컵 집기'에서 세 모델의 입력/출력 (슬라이드 p21의 표를 그림으로)", W, H)
    rows = [("VLM", "이미지 + 질문", "말(텍스트)\n'컵은 빨간 튜브 옆'", GREEN, "그대로는 로봇을 못 움직임"),
            ("VLA", "이미지 + 지시문", "로봇 행동(모터 명령)\n'그리퍼를 컵 쪽으로'", YELLOW, "바로 쓰지만 행동 라벨 데이터 필요(일)"),
            ("Image-to-video", "이미지 (+ 텍스트)", "미래 프레임 열\n'컵이 집어지는 장면'", BLUE, "프레임 -> 행동 변환이 따로 필요")]
    for i, (n, i_, o, c, note) in enumerate(rows):
        y = 4.1 - i * 1.7
        box(ax, 0.3, y, 2.0, 1.1, n, fc=c, bold=True, fs=11)
        box(ax, 2.8, y, 2.6, 1.1, i_, fc=GRAY, fs=10)
        box(ax, 6.0, y, 3.0, 1.1, o, fc=c, fs=9.5)
        arrow(ax, (2.3, y + 0.55), (2.8, y + 0.55))
        arrow(ax, (5.4, y + 0.55), (6.0, y + 0.55))
        txt(ax, 10.6, y + 0.55, note, fs=8.8, ha="center")
    save(fig, "08_diag_vlm_vla_i2v.png")


if __name__ == "__main__":
    for fn in [d_policy_loop, d_mdp_vs_updp, d_dyn_explosion, d_unipi_shapes, d_tiling_toy, d_temporal_hier, d_inverse_dyn_toy,
               d_ik_fk, d_idm_arch, d_open_closed, d_cfg_toy, d_results_table1, d_ablation, d_table3_4, d_vlm_vla_i2v]:
        fn()


