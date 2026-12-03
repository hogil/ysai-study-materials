#!/usr/bin/env python
"""Chapter 08 diagrams, part B (PhysWorld, comparison, study guide). Usage: python -P tools/v4_ch08_diags_b.py
PhysWorld Fig. 4 / Fig. 6 / Table II numbers were read from the paper (Fig. 4: pixel measurement of the ten
bar panels, 10 rollouts each, so every value is a multiple of 10). Existing files are never overwritten unless CH08_FORCE=1."""
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("\\", 1)[0] if "\\" in __file__ else __file__.rsplit("/", 1)[0])
from v4_ch08_lib import *  # noqa: E402,F403
from v4_ch08_diags_a import grouped  # noqa: E402


def d_pw_pipeline_types():
    W, H = 13.5, 7.6
    fig, ax = new(W, H)
    title(ax, "PhysWorld 파이프라인: 각 블록의 입력/출력 자료형 (논문 Sec. III; 크기 표기는 일: 설명용)", W, H, fs=12)
    top = [("입력\nRGB-D 이미지 I0\n+ 과제 문장", BLUE), ("영상 생성 (Veo3)\nI1..IT\n(T장, RGB)", YELLOW), ("MegaSaM\n프레임별 깊이 D'_t\n(상대 스케일)", GREEN),
           ("스케일/이동 보정\nalpha D' + beta ~ D0\n-> 미터 단위 D_t", GREEN), ("역투영\n동적 점군 P_t\n(T x N x 3)", GREEN)]
    for i, (t, c) in enumerate(top):
        box(ax, 0.3 + i * 2.65, 5.4, 2.3, 1.4, t, fc=c, fs=9)
        if i:
            arrow(ax, (0.3 + i * 2.65 - 0.35, 6.1), (0.3 + i * 2.65, 6.1))
    mid = [("분리 + 인페인팅\n배경 이미지 Ib\n물체 크롭 Io", PINK), ("image-to-3D\n물체 메시 M^o\n(텍스처 포함)", PINK), ("배경 메시 M^b\n광선 교차로 가려진 곳 채움\n+ 높이맵 삼각화", PINK),
           ("정합(registration)\n크기/위치를 P0에 맞춤\n-> 장면 메시", PINK), ("물성/중력/충돌\nVLM 질량, RANSAC 법선,\nSDF 높이 조정", ORANGE)]
    for i, (t, c) in enumerate(mid):
        box(ax, 0.3 + i * 2.65, 3.1, 2.3, 1.5, t, fc=c, fs=8.6)
        if i:
            arrow(ax, (0.3 + i * 2.65 - 0.35, 3.85), (0.3 + i * 2.65, 3.85))
    bot = [("물체 포즈 추적\nFoundationPose\nx^o_t = [p(3), q(4)]\n(T x 7)", PURPLE), ("잔차 RL (PPO)\nobs 36+차원 -> 6차원 잔차\nreward = trk + grasp + plan", YELLOW), ("실제 로봇\nzero-shot 실행", GREEN)]
    for i, (t, c) in enumerate(bot):
        box(ax, 0.3 + i * 4.4, 0.7, 3.8, 1.7, t, fc=c, fs=9.2)
        if i:
            arrow(ax, (0.3 + i * 4.4 - 0.6, 1.55), (0.3 + i * 4.4, 1.55))
    arrow(ax, (12.4, 3.1), (2.2, 2.4))
    txt(ax, 6.5, 0.25, "같은 생성 영상에서 뽑은 물체 포즈 궤적 x^o_t가 RL의 목표(target)가 된다. 기본 행동(grasp + 모션 플래너)은 별도로 계산된다.", fs=9)
    save(fig, "08_diag_pw_pipeline_types.png")


def d_pinhole():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    ax.set_xlim(-0.1, 1.3)
    ax.set_ylim(-0.5, 0.5)
    ax.plot([0], [0], "ko")
    ax.text(0, -0.12, "카메라", ha="center")
    ax.plot([0.5, 0.5], [-0.3, 0.3], color="gray", lw=3)
    ax.text(0.5, 0.33, "이미지 평면\n(f=500px)", ha="center", fontsize=9)
    ax.plot([0, 1.0], [0, 0.2], color="#c1121f", lw=1.5)
    ax.plot([0.5], [0.1], "o", color="#c1121f")
    ax.plot([1.0], [0.2], "s", color="#c1121f")
    ax.text(0.52, 0.03, "픽셀: 중심에서\n오른쪽 100px", fontsize=8.5)
    ax.text(1.0, 0.26, "3D 점: Z=1.0m, X=0.2m", fontsize=9, ha="center")
    ax.annotate("", xy=(1.0, -0.2), xytext=(0, -0.2), arrowprops=dict(arrowstyle="<->"))
    ax.text(0.5, -0.28, "깊이 Z = 1.0 m", ha="center")
    ax.axis("off")
    ax.set_title("핀홀 카메라 위에서 본 그림 (일)", fontsize=10)
    ax = axs[1]
    ax.axis("off")
    lines = ["X = (u - cx) Z / f", "Y = (v - cy) Z / f", "", "f = 500, (cx, cy) = (320, 240)", "픽셀 (420, 240), Z = 1.0 m",
             "X = (420-320) x 1.0 / 500 = 0.2 m", "Y = (240-240) x 1.0 / 500 = 0 m", "", "픽셀 (320, 140), Z = 2.0 m",
             "X = 0, Y = (140-240) x 2.0 / 500 = -0.4 m", "(이미지 y는 아래로 증가 -> 위쪽 점은 음수)", "", "프레임마다 반복 -> 점군 시퀀스 = '4D'"]
    for i, l in enumerate(lines):
        ax.text(0.02, 0.95 - i * 0.07, l, fontsize=10.5, family=["Malgun Gothic", "DejaVu Sans"], va="top")
    ax.set_title("역투영(un-projection) 손계산", fontsize=10)
    save(fig, "08_diag_pinhole.png")


def d_scale_shift():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    Dp = np.array([1, 2, 3, 4, 5.0])
    D0 = np.array([0.6, 1.0, 1.4, 1.8, 0.0])
    ax.scatter(Dp[:4], D0[:4], s=60, color="#2a6f97", label="유효 픽셀")
    ax.scatter(Dp[4:], D0[4:], s=80, color="#c1121f", marker="x", label="센서 구멍(무효/이상치)")
    xs = np.linspace(0.5, 5.5, 10)
    ax.plot(xs, 0.4 * xs + 0.2, color="#2a9d8f", lw=2, label="alpha=0.4, beta=0.2")
    ax.set_xlabel("MegaSaM 깊이 D'0 (상대 스케일)")
    ax.set_ylabel("실제 센서 깊이 D0 (m)")
    ax.legend(fontsize=9)
    ax.grid(alpha=0.3)
    ax.set_title("식 (1): 전역 scale alpha, shift beta (일: 가상 값)", fontsize=10)
    ax = axs[1]
    ax.axis("off")
    L = ["min_{alpha,beta} sum_p w_p (alpha D'0(p) + beta - D0(p))^2", "", "w_p: Huber 가중치 (이상치는 작게)", "",
         "유효 4점: 0.4*[1,2,3,4] + 0.2 = [0.6, 1.0, 1.4, 1.8]  -> 잔차 0", "이상치 (5, 0.0): 예측 2.2 m vs 측정 0 -> 오차 2.2",
         "제곱합이면 이 한 점이 직선을 끌어당김;", "Huber는 큰 오차를 선형으로만 키워 영향 감소", "", "보정된 (alpha, beta)를 모든 프레임 D'_t에 같이 적용",
         "-> 프레임 간 상대 깊이는 유지, 절대 크기는 미터로 고정"]
    for i, l in enumerate(L):
        ax.text(0.02, 0.97 - i * 0.082, l, fontsize=10.2, va="top")
    ax.set_title("왜 보정하나: 모노큘러 깊이는 '크기'를 모른다", fontsize=10)
    save(fig, "08_diag_scale_shift.png")


def d_gravity_collision():
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.8))
    ax = axs[0]
    th = math.radians(15)
    ax.plot([-1, 1], [-math.tan(th), math.tan(th)], color="#6c757d", lw=4)
    n = (-math.sin(th), math.cos(th))
    ax.annotate("", xy=(n[0] * 0.8, n[1] * 0.8), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#c1121f", lw=2))
    ax.annotate("", xy=(0, 0.8), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#2a9d8f", lw=2, ls="--"))
    ax.text(n[0] - 0.25, 0.72, "법선 n", color="#c1121f", fontsize=10)
    ax.text(0.05, 0.85, "world up e_z", color="#2a9d8f", fontsize=10)
    ax.text(-0.15, 0.2, "15도", fontsize=10)
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-0.5, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("중력 정렬: theta = arccos(n . e_z) = 15도\n장면 전체를 이 각만큼 회전 (일)", fontsize=10)
    ax = axs[1]
    ax.axhline(0, color="#6c757d", lw=4)
    ax.add_patch(Rectangle((-0.4, -0.2), 0.8, 0.5, fc=RED, ec=DARK))
    ax.text(0, 0.05, "물체 (바닥이\n2mm 파묻힘)", ha="center", fontsize=9)
    ax.annotate("", xy=(0.7, 0), xytext=(0.7, -0.2), arrowprops=dict(arrowstyle="<->"))
    ax.text(0.75, -0.12, "phi=-2 mm", fontsize=9)
    ax.set_xlim(-1, 1.3)
    ax.set_ylim(-0.5, 0.7)
    ax.axis("off")
    ax.set_title("충돌 최적화 전: 시작부터 침투\n(SDF 값이 음수)", fontsize=10)
    ax = axs[2]
    ax.axhline(0, color="#6c757d", lw=4)
    ax.add_patch(Rectangle((-0.4, 0.0), 0.8, 0.5, fc=GREEN, ec=DARK))
    ax.text(0, 0.25, "tau = +2 mm 올림\n(침투 0)", ha="center", fontsize=9)
    ax.annotate("", xy=(0.7, 0.0), xytext=(0.7, -0.2), arrowprops=dict(arrowstyle="->", color="#c1121f"))
    ax.text(0.75, -0.12, "z축 평행이동 tau", fontsize=9)
    ax.set_xlim(-1, 1.5)
    ax.set_ylim(-0.5, 0.7)
    ax.axis("off")
    ax.set_title("min sum_o (1/N) sum_i [max(0, -phi_bg(v+tau e_z))]^2\n-> 침투 항이 0이 되는 최소 이동", fontsize=9.5)
    save(fig, "08_diag_gravity_collision.png")


def d_reward_curves():
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
    ax = axs[0]
    d = np.linspace(0, 0.4, 200)
    for k, c in [(5, "#2a9d8f"), (10, "#f77f00"), (20, "#c1121f")]:
        ax.plot(d, np.exp(-k * d), color=c, lw=2, label=f"k = {k}")
    for dd in (0.05, 0.1, 0.2):
        ax.scatter([dd], [math.exp(-10 * dd)], color="k", zorder=5)
        ax.annotate(f"{math.exp(-10*dd):.3f}", (dd, math.exp(-10 * dd)), xytext=(dd + 0.01, math.exp(-10 * dd) + 0.05), fontsize=8.5)
    ax.set_xlabel("위치 오차 ||p_obj - p_o|| (m)")
    ax.set_ylabel("위치항 w_pos exp(-k d) (w=1)")
    ax.legend()
    ax.grid(alpha=0.3)
    ax.set_title("식 (8) 위치항: 오차 0이면 1, 멀수록 0", fontsize=10)
    ax = axs[1]
    d2 = np.linspace(0, 0.1, 400)
    ax.plot(d2, -0.2 * (d2 > 0.03), color="#c1121f", lw=2.5)
    ax.axvline(0.03, ls="--", color="gray")
    ax.text(0.032, -0.1, "tau = 0.03 m", fontsize=9)
    ax.set_xlabel("||p_ee - p_obj|| (m)")
    ax.set_ylabel("grasp reward (w_grasp=0.2)")
    ax.grid(alpha=0.3)
    ax.set_title("식 (9): 임계값을 넘으면 벌점 -w_grasp (계단)", fontsize=10)
    ax = axs[2]
    ax.axis("off")
    L = ["한 스텝 합계 손계산 (일: 가상 값)", "w_pos=1, k_pos=10, 위치 오차 0.05 m -> 0.6065", "w_ori=0.5, k_ori=2, 자세 오차 0.5 -> 0.5 x e^-1 = 0.1839",
         "r_trk = 0.6065 + 0.1839 = 0.7904", "", "거리 0.02 m <= tau : r_grasp = 0  -> 합계 0.790", "거리 0.05 m >  tau : r_grasp = -0.2 -> 합계 0.590", "",
         "(논문엔 r_plan도 있음: IK/모션플래닝 실패 시 음의 보상)"]
    for i, l in enumerate(L):
        ax.text(0.0, 0.95 - i * 0.1, l, fontsize=10.3, va="top", fontweight="bold" if i == 0 else "normal")
    save(fig, "08_diag_reward_curves.png")


def d_residual_rl():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axs[0]
    t = np.linspace(0, 1, 6)
    base = np.stack([0.1 + 0.5 * t, 0.1 + 0.3 * t + 0.05 * np.sin(np.pi * t) * 0], axis=1)
    target = np.stack([0.1 + 0.5 * t, 0.1 + 0.36 * t], axis=1)
    resid = target - base
    ax.plot(base[:, 0], base[:, 1], "o--", color="#2a6f97", label="기본 계획 x_base (grasp + 모션플래너)")
    ax.plot(target[:, 0], target[:, 1], "s-", color="#2a9d8f", label="목표: 영상 속 물체 궤적 x^o")
    cmd = base + resid * 0.9
    ax.plot(cmd[:, 0], cmd[:, 1], "^-", color="#c1121f", label="실행 명령 = x_base + 잔차")
    for i in range(1, 6):
        ax.annotate("", xy=cmd[i], xytext=base[i], arrowprops=dict(arrowstyle="->", color="#c1121f"))
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.legend(fontsize=8.5, loc="upper left")
    ax.grid(alpha=0.3)
    ax.set_title("잔차 RL: 기본 계획이 조금 틀려도 작은 보정만 학습 (일: 2D 토이)", fontsize=10)
    ax = axs[1]
    ax.axis("off")
    L = ["a_t = a_base_t + pi_theta(o_t)          (식 5)", "p_cmd = p_base + dp,  dp in R^3             (식 7)", "q_cmd = exp([w]x) q_base,  w in R^3",
         "", "손계산 (일: 가상 값)", "p_base = (0.30, 0.10, 0.20) m", "dp     = (0.01, -0.02, 0.00) m", "p_cmd  = (0.31, 0.08, 0.20) m", "w = (0, 0, 0.1 rad) -> z축 회전 0.1 rad = 5.7도", "",
         "기본 행동의 성공은 필요 없다: 잔차가 어긋난 기본 행동을 고친다 (논문)"]
    for i, l in enumerate(L):
        ax.text(0.0, 0.97 - i * 0.085, l, fontsize=10.3, va="top", fontweight="bold" if i in (0, 4) else "normal")
    save(fig, "08_diag_residual_rl.png")


def d_obs_layout():
    W, H = 13.5, 5.2
    fig, ax = new(W, H)
    title(ax, "PhysWorld 정책의 입력 o_t (식 6)와 출력 (식 7): 상태 기반(state-based) 정책", W, H, fs=12)
    fields = [("x_ee\n7", "로봇 끝단 포즈", BLUE), ("x_obj\n7", "현재 물체 포즈", BLUE), ("tau_t\n1", "정규화 시간 [0,1]", GRAY), ("x^o_t\n7", "영상이 준 목표 포즈", GREEN),
              ("x_grasp\n7", "파지 제안", ORANGE), ("d_pre\n?", "사전 파지 오프셋", ORANGE), ("x_base_t\n7", "계획된 끝단 포즈", ORANGE)]
    x = 0.3
    for n, d, c in fields:
        box(ax, x, 2.5, 1.6, 1.2, n, fc=c, fs=10)
        txt(ax, x + 0.8, 2.15, d, fs=8)
        x += 1.75
    txt(ax, 6.5, 4.4, "o_t = [x_ee, x_obj, tau, x^o, x_grasp, d_pre, x_base]   (포즈 = 위치 3 + 사원수 4 = 7)", fs=10.5)
    arrow(ax, (6.5, 2.5), (6.5, 1.6))
    box(ax, 4.2, 0.7, 4.6, 0.9, "정책 pi_theta (PPO로 학습)  ->  잔차 [dp(3), w(3)] = 6차원", fc=YELLOW, fs=10)
    txt(ax, 6.5, 0.25, "d_pre의 차원은 논문에 명시되어 있지 않다(확인 불가). 나머지 합: 7+7+1+7+7+7 = 36.", fs=9)
    save(fig, "08_diag_obs_layout.png")


def d_obj_vs_embodiment():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    box(ax, 0.2, 4.4, 2.2, 1.0, "생성된 영상\n(사람 손 + 물체)", fc=BLUE, fs=9)
    box(ax, 3.4, 4.7, 3.0, 0.9, "손 메시 복원\n-> 손가락 keypoint", fc=RED, fs=9)
    box(ax, 7.2, 4.7, 4.4, 0.9, "keypoint -> 로봇 끝단 궤적으로 대응", fc=RED, fs=9)
    box(ax, 3.4, 2.6, 3.0, 0.9, "물체 포즈 추정\n(FoundationPose)", fc=GREEN, fs=9)
    box(ax, 7.2, 2.6, 4.4, 0.9, "물체가 그 궤적을 따르게\n로봇을 학습(RL)", fc=GREEN, fs=9)
    arrow(ax, (2.4, 4.9), (3.4, 5.1))
    arrow(ax, (2.4, 4.6), (3.4, 3.1))
    arrow(ax, (6.4, 5.15), (7.2, 5.15))
    arrow(ax, (6.4, 3.05), (7.2, 3.05))
    txt(ax, 6, 5.95, "embodiment-centric (손을 따라 함)", fs=10, bold=True, color="#8a1c1c")
    txt(ax, 6, 3.75, "object-centric (물체를 따라 함, PhysWorld)", fs=10, bold=True, color="#1b6b3a")
    txt(ax, 6, 1.4, "생성 영상의 손은 환각(hallucination)이나 일관되지 않은 운동학을 자주 보인다. 물체의 움직임은 가려져도 더 안정적으로 추정된다 (논문 Sec. IV-C).", fs=9)
    ax = axs[1]
    labs = ["책을 책장에", "신발을 신발상자에"]
    ax.bar(np.arange(2) - 0.18, [30, 10], 0.36, label="embodiment-centric", color="#e08a8a")
    ax.bar(np.arange(2) + 0.18, [90, 80], 0.36, label="object-centric", color="#7fc08a")
    for i, (a, b) in enumerate([(30, 90), (10, 80)]):
        ax.text(i - 0.18, a + 2, f"{a}%", ha="center")
        ax.text(i + 0.18, b + 2, f"{b}%", ha="center")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(labs)
    ax.set_ylim(0, 110)
    ax.legend(fontsize=9)
    ax.set_title("논문 Table II (10회 시도)", fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "08_diag_obj_vs_embodiment.png")


def d_pw_results():
    fig, axs = plt.subplots(1, 2, figsize=(15, 5.2), gridspec_kw={"width_ratios": [2.6, 1]})
    tasks = ["칠판 닦기", "꽃에 물주기", "책 꽂기", "생선 붓기", "뚜껑 덮기", "숟가락 팬에", "신발 상자에", "사탕 붓기", "쓰레기 쓸기", "토마토 붓기"]
    P = [100, 90, 90, 60, 80, 100, 80, 80, 70, 70]
    R = [90, 80, 80, 50, 70, 100, 50, 60, 40, 50]
    G = [80, 80, 10, 30, 60, 80, 50, 30, 30, 10]
    A = [40, 50, 20, 10, 60, 70, 30, 10, 0, 10]
    grouped(axs[0], tasks, {"PhysWorld": P, "RIGVid": R, "Gen2Act": G, "AVDC": A}, ["#4285f4", "#ea4335", "#fbbc04", "#34a853"], (0, 112), "{:.0f}")
    axs[0].legend(ncol=4, fontsize=9)
    axs[0].tick_params(axis="x", labelrotation=30)
    axs[0].set_title("논문 Fig. 4: 실제 로봇 10과제 x 10회, 성공률 % (막대 높이를 그림에서 측정, 10의 배수)", fontsize=10)
    ax = axs[1]
    avg = [np.mean(P), np.mean(R), np.mean(G), np.mean(A)]
    ax.bar(["PhysWorld", "RIGVid", "Gen2Act", "AVDC"], avg, color=["#4285f4", "#ea4335", "#fbbc04", "#34a853"])
    for i, v in enumerate(avg):
        ax.text(i, v + 1.5, f"{v:.0f}%", ha="center")
    ax.set_ylim(0, 100)
    ax.set_title("평균 (논문 본문: 82% vs 67%)", fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "08_diag_pw_results.png")


def d_pw_failure_usable():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    ax = axs[0]
    cats = ["성공", "grasping", "dynamics", "tracking", "reconstruction"]
    cols = ["#9ad1f5", "#d99ad9", "#f5b999", "#f7f08a", "#8fd19e"]
    rows = {"RIGVid": [67, 18, 10, 5, 0], "PhysWorld": [82, 3, 8, 0, 7]}
    for r, (name, vals) in enumerate(rows.items()):
        left = 0
        for v, c, cat in zip(vals, cols, cats):
            if v:
                ax.barh(r, v, left=left, color=c, edgecolor="white", label=cat if r == 0 or cat == "reconstruction" else None)
                ax.text(left + v / 2, r, f"{v}%", ha="center", va="center", fontsize=9)
            left += v
    ax.set_yticks([0, 1])
    ax.set_yticklabels(list(rows.keys()))
    ax.set_xlim(0, 100)
    ax.legend(ncol=3, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, -0.35))
    ax.set_title("논문 Fig. 6: 실패 유형 분해 (합 100%)", fontsize=10)
    ax = axs[1]
    names = ["Veo3", "Tesseract", "CogVideoX\n1.5-5B", "Cosmos-2B"]
    v = [70, 36, 4, 2]
    ax.bar(names, v, color="#1d3b72")
    for i, x in enumerate(v):
        ax.text(i, x + 1.5, f"{x}%\n(10개 중 {x/10:.1f}개)", ha="center", fontsize=8.5)
    ax.set_ylim(0, 90)
    ax.set_title("논문 Table I / 슬라이드 p34: 사용 가능한 영상 비율\n(과제당 10개 생성, 물체 포즈가 안정적으로 복원되는 비율)", fontsize=9.5)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "08_diag_pw_failure_usable.png")


def d_ppo_clip():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    r = np.linspace(0, 2, 200)
    eps = 0.2
    for ax, A, tt in [(axs[0], 2.0, "이득 A > 0 (좋았던 행동)"), (axs[1], -2.0, "이득 A < 0 (나빴던 행동)")]:
        ax.plot(r, r * A, "--", color="gray", label="r x A (clip 없음)")
        ax.plot(r, np.minimum(r * A, np.clip(r, 1 - eps, 1 + eps) * A), color="#c1121f", lw=2.5, label="PPO: min(rA, clip(r) A)")
        ax.axvline(1 - eps, color="#aaa", lw=0.8)
        ax.axvline(1 + eps, color="#aaa", lw=0.8)
        ax.set_xlabel("r = pi_new(a|o) / pi_old(a|o)")
        ax.legend(fontsize=8.5)
        ax.grid(alpha=0.3)
        ax.set_title(tt, fontsize=10)
    axs[0].annotate("r=1.5, A=2 -> min(3.0, 2.4) = 2.4", (1.5, 2.4), xytext=(0.2, 3.3), arrowprops=dict(arrowstyle="->"), fontsize=9)
    save(fig, "08_diag_ppo_clip.png")


def d_rl_loop_pw():
    W, H = 12.5, 5.6
    fig, ax = new(W, H)
    title(ax, "PhysWorld의 RL 루프: 환경 = 재구성한 물리 시뮬레이터, 보상 = 영상 속 물체 궤적 따라가기", W, H, fs=12)
    box(ax, 0.4, 3.2, 2.6, 1.3, "정책 pi_theta\n(잔차 6차원)", fc=YELLOW)
    box(ax, 3.8, 3.2, 2.6, 1.3, "기본 행동 a_base\n(grasp + planner)", fc=ORANGE)
    box(ax, 7.2, 3.2, 2.0, 1.3, "더하기\na = a_base + 잔차", fc=GRAY, fs=9)
    box(ax, 9.9, 3.2, 2.4, 1.3, "물리 시뮬레이터\n(재구성한 장면, 질량 등)", fc=GREEN, fs=9.5)
    arrow(ax, (1.7, 4.5), (8.2, 4.5), rad=-0.12)
    arrow(ax, (6.4, 3.85), (7.2, 3.85))
    arrow(ax, (9.2, 3.85), (9.9, 3.85))
    box(ax, 9.9, 1.0, 2.4, 1.3, "새 상태 o_t+1\n물체 x_obj, 끝단 x_ee", fc=BLUE, fs=9.5)
    arrow(ax, (11.1, 3.2), (11.1, 2.3))
    box(ax, 5.2, 1.0, 3.8, 1.3, "보상: r_trk(8) + r_grasp(9) + r_plan\n(목표 x^o는 영상에서 고정)", fc=PINK, fs=9.5)
    arrow(ax, (9.9, 1.65), (9.0, 1.65))
    arrow(ax, (5.2, 1.65), (1.7, 3.2), rad=-0.2)
    txt(ax, 2.5, 1.0, "PPO 업데이트\n(수백 iteration, 논문 Sec. IV-C)", fs=9)
    save(fig, "08_diag_rl_loop_pw.png")


def d_compare_pipelines():
    W, H = 13, 6.4
    fig, ax = new(W, H)
    title(ax, "UniPi vs PhysWorld: 같은 질문('비디오 모델 = 정책?'), 다른 해법", W, H)
    txt(ax, 3.2, 5.5, "UniPi (비디오가 계획 그 자체)", fs=11, bold=True)
    txt(ax, 9.8, 5.5, "PhysWorld (비디오는 물체 움직임의 제안)", fs=11, bold=True)
    L = [("텍스트 + 현재 관측", BLUE), ("비디오 diffusion (+tiling, temporal SR)\n-> 로봇 영상 계획", YELLOW), ("역동역학 CNN: 프레임 -> 행동\n(GT 행동-영상 쌍 필요)", ORANGE), ("행동 실행 (open-loop)", GREEN)]
    R = [("이미지(RGB-D) + 텍스트", BLUE), ("Veo3 영상 (사람 손이 나와도 됨)", YELLOW), ("재구성: 점군 -> 메시 -> 물리 장면\n(VLM 질량, 중력, 충돌)", PINK), ("물체 포즈 추적 + 잔차 RL(PPO)\n보상 = 궤적 따라가기", ORANGE), ("실제 로봇 zero-shot", GREEN)]
    for i, (t, c) in enumerate(L):
        y = 4.3 - i * 1.15
        box(ax, 0.4, y, 5.6, 0.85, t, fc=c, fs=9.2)
        if i:
            arrow(ax, (3.2, y + 1.15 - 0.3), (3.2, y + 0.85))
    for i, (t, c) in enumerate(R):
        y = 4.3 - i * 0.9
        box(ax, 7.0, y, 5.6, 0.7, t, fc=c, fs=9)
        if i:
            arrow(ax, (9.8, y + 0.9 - 0.2), (9.8, y + 0.7))
    txt(ax, 3.2, 0.55, "병목: 역동역학 데이터/로봇별 학습, 영상 속 오류가 그대로 행동으로", fs=9, color="#8a1c1c")
    txt(ax, 9.8, 0.0 + 0.3, "병목: 영상 생성기 품질(usable 비율), 재구성 오차(7%), 시뮬-현실 차이", fs=9, color="#8a1c1c")
    save(fig, "08_diag_compare_pipelines.png")


def d_sim2real_chain():
    W, H = 13, 4.6
    fig, ax = new(W, H)
    title(ax, "오차가 쌓이는 사슬: 영상 -> 재구성 -> 시뮬레이터 -> 실제 (추정: 필자의 정리)", W, H, fs=12)
    items = [("생성 영상\n환각, 비물리적\n(usable 70%)", RED), ("재구성\n가려진 곳 추정\n(실패의 7%)", ORANGE), ("물성\nVLM이 말한 평균값\n(실제와 다를 수 있음)", ORANGE), ("시뮬레이터\n근사 물리\n(sim-to-real gap)", YELLOW), ("실제 로봇\n82% (10과제 평균)", GREEN)]
    for i, (t, c) in enumerate(items):
        box(ax, 0.3 + i * 2.55, 1.6, 2.2, 1.7, t, fc=c, fs=9.3)
        if i:
            arrow(ax, (0.3 + i * 2.55 - 0.35, 2.45), (0.3 + i * 2.55, 2.45))
    txt(ax, 6.5, 0.8, "논문 한계(Limitations): '물리 세계 모델링은 물리 시뮬레이터의 충실도에 묶이며 추가 sim-to-real gap이 생길 수 있다'", fs=9.5)
    save(fig, "08_diag_sim2real_chain.png")


def d_concept_map():
    W, H = 13, 7
    fig, ax = new(W, H)
    title(ax, "8장 개념 지도: 'Video model == policy?'", W, H)
    box(ax, 4.6, 5.3, 3.8, 1.0, "생성된 비디오에서\n행동을 뽑을 수 있는가?", fc=YELLOW, bold=True, fs=10.5)
    box(ax, 0.4, 3.2, 5.2, 1.3, "UniPi (비디오 = 계획)\n역동역학 회귀 / reward 불필요", fc=BLUE, fs=10)
    box(ax, 7.4, 3.2, 5.2, 1.3, "PhysWorld (비디오 = 제안)\n재구성 + 잔차 RL / reconstruction reward", fc=GREEN, fs=10)
    arrow(ax, (5.2, 5.3), (3.0, 4.5))
    arrow(ax, (7.8, 5.3), (10.0, 4.5))
    for i, t in enumerate(["tiling, 계층적 계획", "작은 CNN 역동역학", "조합 일반화 60.1% vs 13.2%", "사전학습 효과"]):
        box(ax, 0.2 + i * 1.45, 1.5, 1.35, 1.0, t, fc=GRAY, fs=7.8)
    for i, t in enumerate(["4D 점군 -> 메시", "VLM 질량/중력/충돌", "식 (8)(9) 보상", "Veo3 70% usable"]):
        box(ax, 7.2 + i * 1.45, 1.5, 1.35, 1.0, t, fc=GRAY, fs=7.8)
    txt(ax, 6.5, 0.6, "공통 한계: 영상 품질 / 행동 변환 비용 / 현실과의 차이. 교수: '현재로서는 괜찮지 않다, 이를 해결하는 것이 풀어야 할 문제'", fs=9.5)
    save(fig, "08_diag_concept_map.png")


if __name__ == "__main__":
    for fn in [d_pw_pipeline_types, d_pinhole, d_scale_shift, d_gravity_collision, d_reward_curves, d_residual_rl, d_obs_layout,
               d_obj_vs_embodiment, d_pw_results, d_pw_failure_usable, d_ppo_clip, d_rl_loop_pw, d_compare_pipelines, d_sim2real_chain, d_concept_map]:
        fn()



