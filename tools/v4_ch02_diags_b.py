#!/usr/bin/env python
"""Chapter 02 self-made diagrams, part B (theory): Gaussian paths OT vs diffusion, conditional flow, CFM numeric
examples (1-D and 2-D), continuity equation, CFG.  Usage: python -P tools/v4_ch02_diags_b.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch02_lib import *  # noqa: E402,F401,F403


def d_gaussian_paths():
    t = np.linspace(0.001, 1, 400)
    a_ot, s_ot = t, 1 - t
    bmin, bmax = 0.1, 20.0
    sg = 1 - t  # s = 1 - t ; T(s) = s*bmin + s^2/2*(bmax-bmin)
    T = sg * bmin + sg ** 2 / 2 * (bmax - bmin)
    a_vp = np.exp(-0.5 * T); s_vp = np.sqrt(1 - a_vp ** 2)
    fig, axs = plt.subplots(1, 3, figsize=(14.5, 4.3))
    ax = axs[0]
    ax.plot(t, a_ot, c="#1976d2", lw=2.5, label="OT(직선) 경로: alpha_t = t (데이터 비중)")
    ax.plot(t, s_ot, c="#1976d2", lw=2.5, ls="--", label="OT: sigma_t = 1-t (노이즈 비중)")
    ax.plot(t, a_vp, c="#d9822b", lw=2.5, label="VP 확산 경로: alpha_t")
    ax.plot(t, s_vp, c="#d9822b", lw=2.5, ls="--", label="VP 확산 경로: sigma_t")
    ax.set_xlabel("시간 t (0=노이즈, 1=데이터)"); ax.legend(fontsize=7.5, loc="center right")
    ax.set_title("(a) X_t = alpha_t X1 + sigma_t X0 의 두 스케줄\nVP는 끝(t~1) 직전까지 데이터가 거의 안 보인다", fontsize=10)
    ax = axs[1]
    x0, x1 = 0.8, 2.0
    ax.plot(t, a_ot * x1 + s_ot * x0, c="#1976d2", lw=2.8, label="OT: 직선")
    ax.plot(t, a_vp * x1 + s_vp * x0, c="#d9822b", lw=2.8, label="VP: 휘어진 선")
    ax.plot([0, 1], [x0, x1], "k:", lw=1)
    ax.set_xlabel("시간 t"); ax.set_ylabel("X_t"); ax.legend(fontsize=9)
    ax.set_title("(b) 같은 쌍 (X0=0.8, X1=2.0)의 한 점이 가는 길\nOT는 직선, VP는 끝으로 가며 가파르게 휜다", fontsize=10)
    ax = axs[2]
    dt = t[1] - t[0]
    ax.plot(t, np.gradient(a_ot * x1 + s_ot * x0, dt), c="#1976d2", lw=2.8, label="OT 속도: 항상 X1-X0 = 1.2")
    ax.plot(t, np.gradient(a_vp * x1 + s_vp * x0, dt), c="#d9822b", lw=2.8, label="VP 속도: 시간에 따라 크게 변함")
    ax.set_xlabel("시간 t"); ax.set_ylim(-1, 12); ax.legend(fontsize=9)
    ax.set_title("(c) 그 점의 속도 dX_t/dt\n속도가 일정할수록 큰 보폭(적은 스텝)이 가능", fontsize=10)
    save(fig, "02_diag_gaussian_paths")


def d_cond_flow():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    rng = np.random.default_rng(5)
    x0 = rng.standard_normal(14); x1 = 3.0
    ax = axs[0]
    tt = np.linspace(0, 0.93, 11); xx = np.linspace(-3, 4.5, 15)
    T, X = np.meshgrid(tt, xx)
    U = (x1 - X) / (1 - T)
    n = np.sqrt(1 + (0.25 * U) ** 2)
    ax.quiver(T, X, 1 / n, 0.25 * U / n, color="#c9d3dd", angles="xy", scale=34, width=0.003)
    for a in x0:
        ax.plot([0, 1], [a, x1], c="#4a78a8", lw=1.2)
    ax.plot([1], [x1], "o", c="#c62828", ms=10, zorder=5)
    ax.set_xlabel("시간 t"); ax.set_ylabel("위치 x"); ax.set_xlim(-0.02, 1.05); ax.set_ylim(-3, 4.5)
    ax.set_title("(a) 데이터 점 하나 x1=3 에 대한 조건부 flow\n모든 X0에서 출발한 직선이 한 점 x1으로 모인다", fontsize=10)
    ax.text(0.03, 3.9, "회색 화살표 = 조건부 속도장 u_t(x|x1) = (x1 - x)/(1 - t)", fontsize=8.5)
    ax = axs[1]
    xs = np.linspace(-4, 5, 300)
    for t, c in zip([0, .25, .5, .75, .95], plt.cm.viridis(np.linspace(0, .9, 5))):
        m, s = t * x1, 1 - t
        ax.plot(xs, np.exp(-(xs - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi)), c=c, lw=2, label=f"t={t:g}: N({m:.2f}, {s:.2f}^2)")
    ax.set_ylim(0, 2.2); ax.legend(fontsize=8.5)
    ax.set_xlabel("x"); ax.set_title("(b) 조건부 확률 경로 p_{t|1}(x|x1)=N(t x1, (1-t)^2)\n폭이 1에서 0으로 줄며 점 x1로 수렴", fontsize=10)
    save(fig, "02_diag_cond_flow")


def d_cfm_1d_numbers():
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
    ax = axs[0]
    tt = np.linspace(0, 1, 50)
    ax.plot(tt, -1 + 4 * tt, c="#1976d2", lw=2.5, label="쌍 A: X0=-1 -> X1=3 (속도 +4)")
    ax.plot(tt, np.ones_like(tt), c="#2e7d32", lw=2.5, label="쌍 B: X0=1 -> X1=1 (속도 0)")
    ax.plot([0.5], [1], "o", c="#c62828", ms=11, zorder=5)
    ax.annotate("t=0.5, x=1 에서 만난다\n정답이 4와 0 두 개 -> 평균 2", xy=(0.5, 1), xytext=(0.05, 2.3), fontsize=9.5, arrowprops=dict(arrowstyle="->"))
    ax.set_xlabel("시간 t"); ax.set_ylabel("X_t"); ax.legend(fontsize=8, loc="lower right")
    ax.set_title("(a) 1차원 두 쌍: 선형 보간 경로가 한 점에서 교차", fontsize=10)
    ax = axs[1]
    w = np.linspace(-1, 5, 200)
    L = 0.5 * ((w - 4) ** 2 + w ** 2)
    ax.plot(w, L, c="#6a1b9a", lw=2.5)
    for ww in [0, 2, 4]:
        l = 0.5 * ((ww - 4) ** 2 + ww ** 2)
        ax.plot([ww], [l], "o", c="#c62828", ms=8); ax.text(ww + 0.08, l + 0.8, f"w={ww}: {l:g}", fontsize=9)
    ax.axhline(4, c="gray", ls=":")
    ax.text(2.6, 4.7, "최소 = 4 (더 못 내림)", fontsize=9, color="gray")
    ax.set_xlabel("모델 출력 w (같은 입력 (x=1,t=.5)에 대한 예측)"); ax.set_ylabel("CFM loss L(w) = 1/2[(w-4)^2 + (w-0)^2]")
    ax.set_title("(b) 정답이 두 개면 MSE 최적은 평균 w=2\nloss 바닥 4 = 정답들의 분산", fontsize=10)
    ax = axs[2]
    xs = np.array([-0.5, 1.5, 0.5, 2.5]); us = np.array([1, 5, -1, 3])
    labs = ["(-1->0)", "(-1->4)", "(1->0)", "(1->4)"]
    ax.scatter(xs, us, s=70, c="#d9822b", zorder=4)
    for x, u, l in zip(xs, us, labs):
        ax.text(x + 0.07, u + 0.25, l, fontsize=8.5)
    xl = np.linspace(-1, 3, 10)
    ax.plot(xl, 1.2 * xl + 0.8, c="#4a78a8", lw=2.5, label="선형 모델 u = 1.2 x + 0.8")
    ax.set_xlabel("X_t (t=0.5)"); ax.set_ylabel("정답 속도 X1-X0"); ax.legend(fontsize=9)
    ax.set_title("(c) 네 쌍을 t=0.5에서 보면: 점 4개 (x_t, 정답)\n최소제곱 직선의 평균 loss = 3.2", fontsize=10)
    save(fig, "02_diag_cfm_1d_numbers")


def d_cfm_2d_numbers():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1.15, 1]})
    ax = axs[0]
    ax.plot([-1, 1], [1, -1], c="#1976d2", lw=2.5); ax.plot([-1, 1], [-1, 1], c="#2e7d32", lw=2.5)
    for p, c in [((-1, 1), "#1976d2"), ((-1, -1), "#2e7d32")]:
        ax.plot(*p, "o", c=c, ms=9); ax.text(p[0] - 0.35, p[1] + 0.08, f"X0={p}", fontsize=8.5)
    for p, c in [((1, -1), "#1976d2"), ((1, 1), "#2e7d32")]:
        ax.plot(*p, "s", c=c, ms=9); ax.text(p[0] + 0.05, p[1] + 0.08, f"X1={p}", fontsize=8.5)
    ax.plot(0, 0, "o", c="#c62828", ms=12, zorder=6)
    ax.annotate("", xy=(0.8, -0.8), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#1976d2", lw=2.5))
    ax.annotate("", xy=(0.8, 0.8), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#2e7d32", lw=2.5))
    ax.annotate("", xy=(1.0, 0.0), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#c62828", lw=3))
    ax.text(0.85, -0.95, "(2,-2)", color="#1976d2", fontsize=9); ax.text(0.85, 0.85, "(2,2)", color="#2e7d32", fontsize=9)
    ax.text(1.02, 0.05, "평균 (2,0)", color="#c62828", fontsize=10, fontweight="bold")
    ax.set_xlim(-1.8, 2.2); ax.set_ylim(-1.5, 1.5); ax.set_aspect("equal")
    ax.set_title("(a) t=0.5 에서 두 직선이 (0,0)에서 만난다 (화살표는 0.4배 축소)", fontsize=10)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    rows = [("모델 출력 u_theta(0,0)=(1.5,0.5)", ""),
            ("쌍 A 정답 (2,-2): ||(.5,-.5)-(...)||", ""),]
    ax.text(0.1, 9.3, "모델이 (1.5, 0.5)를 낸다고 하자", fontsize=11, fontweight="bold")
    ax.text(0.1, 8.2, "쌍 A: |(1.5,0.5)-(2,-2)|^2 = 0.25 + 6.25 = 6.5", fontsize=10)
    ax.text(0.1, 7.2, "쌍 B: |(1.5,0.5)-(2, 2)|^2 = 0.25 + 2.25 = 2.5", fontsize=10)
    ax.text(0.1, 6.2, "평균 CFM loss = (6.5 + 2.5)/2 = 4.5", fontsize=10.5, fontweight="bold", color="#c62828")
    box(ax, 0.1, 3.4, 9.6, 2.0, "", fc="#f6f6f6")
    ax.text(0.3, 4.9, "분해:  4.5  =  4  +  0.5", fontsize=11.5, fontweight="bold")
    ax.text(0.3, 4.2, "           분산(정답들이 흩어진 정도)  +  |u_theta - 평균|^2", fontsize=9.5)
    ax.text(0.3, 3.65, "           = 0과 4의 평균 제곱거리    = |(1.5,.5)-(2,0)|^2", fontsize=9.5)
    ax.text(0.1, 2.5, "분산 4는 모델이 어떻게 해도 못 줄이는 바닥.", fontsize=10)
    ax.text(0.1, 1.6, "모델이 평균 (2,0)을 내면 loss=4 (최소)가 된다.", fontsize=10)
    ax.text(0.1, 0.6, "=> CFM으로 회귀해도 최적해는 marginal 속도 (2,0)", fontsize=10.5, color="#1976d2", fontweight="bold")
    save(fig, "02_diag_cfm_2d_numbers")


def d_continuity():
    fig, ax = canvas(12.5, 4.8, (0, 12.5), (0, 4.8))
    ax.text(6.2, 4.55, "연속 방정식 (질량 보존)의 직관: 구간 [a,b] 안의 확률 질량 변화 = 들어오는 양 - 나가는 양", ha="center", fontsize=11.5, fontweight="bold")
    ax.plot([0.5, 12], [2.2, 2.2], c="k", lw=1)
    box(ax, 4.2, 1.5, 3.8, 1.5, "구간 [a, b]\n안의 질량 M(t)", fc=YELLOW, fs=10.5)
    ax.plot([4.2, 4.2], [1.2, 3.3], c="k", lw=2); ax.plot([8.0, 8.0], [1.2, 3.3], c="k", lw=2)
    ax.text(4.2, 0.95, "a", ha="center", fontsize=11); ax.text(8.0, 0.95, "b", ha="center", fontsize=11)
    arrow(ax, 1.5, 2.2, 4.1, 2.2, color="#1976d2", lw=3); arrow(ax, 8.1, 2.2, 10.7, 2.2, color="#c2185b", lw=3)
    ax.text(2.8, 2.55, "유입 = p(a) u(a)", ha="center", fontsize=10, color="#1976d2")
    ax.text(9.4, 2.55, "유출 = p(b) u(b)", ha="center", fontsize=10, color="#c2185b")
    ax.text(0.2, 0.55, "숫자 예: p(a)=0.5, u(a)=2 -> 유입 1.0 / p(b)=0.3, u(b)=2 -> 유출 0.6 => dM/dt = 1.0 - 0.6 = +0.4 (질량이 늘어남)", fontsize=9.8)
    ax.text(0.2, 0.05, "구간을 아주 좁게 하면  dp/dt = -d/dx( p u )  (연속 방정식).  d차원: dp/dt + div(p u) = 0.  이 식이 p와 (p u)에 선형이라 '평균'이 보존된다.", fontsize=9.8)
    save(fig, "02_diag_continuity", 130)


def d_cfg_vectors():
    fig, axs = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.05, 1]})
    ax = axs[0]
    u, uy = np.array([1., 0.]), np.array([2., 1.])
    ax.annotate("", xy=u, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#2e7d32", lw=3))
    ax.annotate("", xy=uy, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#1976d2", lw=3))
    ax.text(1.05, -0.2, "u(x) = (1,0)\n(무조건)", color="#2e7d32", fontsize=9.5)
    ax.text(2.05, 1.0, "u(x|y) = (2,1)\n(조건부)", color="#1976d2", fontsize=9.5)
    for w, c in [(2, "#f4b183"), (3, "#e08a8a"), (5, "#c62828")]:
        v = (1 - w) * u + w * uy
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=2))
        ax.text(v[0] + 0.1, v[1] - 0.15, f"w={w}: ({v[0]:g},{v[1]:g})", color=c, fontsize=9.5)
    ax.plot([-0.5, 6.5], [-1.5 / 1 * 0 + (-0.5) * 1, 4.5 * 1 - 0.5 * 0 + 0 - 0], alpha=0)
    ax.set_xlim(-0.5, 7.5); ax.set_ylim(-1, 5.8); ax.set_aspect("equal"); ax.grid(alpha=.3)
    ax.set_title("CFG: u~ = (1-w) u(x) + w u(x|y) = u(x) + w [u(x|y) - u(x)]\n(w=1: 조건부 그대로, w>1: 조건 방향으로 외삽)", fontsize=10)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    box(ax, 0.2, 7.0, 3.0, 2.0, "(X_t, t, y)\n라벨/텍스트 y", fc=YELLOW, fs=9.5)
    box(ax, 0.2, 2.5, 3.0, 2.0, "(X_t, t, null)\n빈 조건", fc=GRAY, fs=9.5)
    box(ax, 4.2, 4.8, 2.4, 2.4, "같은 신경망\nu_theta\n2번 호출\n(NFE x2)", fc=PURPLE, fs=9.5)
    arrow(ax, 3.2, 8.0, 4.2, 6.6); arrow(ax, 3.2, 3.5, 4.2, 5.4)
    box(ax, 7.4, 6.4, 2.4, 1.3, "u(x|y)", fc=BLUE, fs=10); box(ax, 7.4, 3.3, 2.4, 1.3, "u(x|null)", fc=GREEN, fs=10)
    arrow(ax, 6.6, 6.5, 7.4, 7.0); arrow(ax, 6.6, 5.5, 7.4, 4.0)
    box(ax, 4.6, 0.2, 5.2, 1.5, "u~ = u(x|null) + w (u(x|y) - u(x|null))\n-> ODE 스텝에 사용", fc=RED, fs=9.5, bold=True)
    arrow(ax, 8.6, 6.4, 8.0, 1.7); arrow(ax, 8.6, 3.3, 8.2, 1.7)
    ax.text(0.2, 0.3, "학습: 약 일부 확률로 y를\nnull로 바꿔 한 신경망이 둘 다 학습", fontsize=8.5)
    save(fig, "02_diag_cfg_vectors", 130)


if __name__ == "__main__":
    d_gaussian_paths(); d_cond_flow(); d_cfm_1d_numbers(); d_cfm_2d_numbers(); d_continuity(); d_cfg_vectors()
