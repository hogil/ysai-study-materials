#!/usr/bin/env python
"""Chapter 02 self-made diagrams, part A (basics): distributions, marginal table, ODE/Euler, flow vs velocity,
probability path, training pipeline, sampling loop.  Usage: python -P tools/v4_ch02_diags_a.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch02_lib import *  # noqa: E402,F401,F403


def d_dist_sampling():
    rng = np.random.default_rng(1)
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
    ax = axs[0]
    x = rng.standard_normal((300, 2))
    ax.scatter(x[:, 0], x[:, 1], s=8, c="#4a78a8", alpha=.7)
    ax.set_title("(a) 쉬운 분포 p: 2차원 표준 가우시안\n점 하나 = 샘플 하나 (X0 ~ p)", fontsize=10)
    ax.set_aspect("equal"); ax.set_xlim(-4, 4); ax.set_ylim(-4, 4)
    ax = axs[1]
    th = rng.uniform(0, np.pi, 150); a = np.c_[np.cos(th), np.sin(th)]
    th2 = rng.uniform(0, np.pi, 150); b = np.c_[1 - np.cos(th2), 0.5 - np.sin(th2)]
    pts = np.r_[a, b] + 0.07 * rng.standard_normal((300, 2))
    ax.scatter(pts[:, 0], pts[:, 1], s=8, c="#d9822b", alpha=.7)
    ax.set_title("(b) 데이터 분포 q: 두 개의 반달(two moons)\n우리가 가진 것은 샘플 N개뿐 (공식 없음)", fontsize=10)
    ax.set_aspect("equal"); ax.set_xlim(-1.6, 2.6); ax.set_ylim(-1.2, 1.6)
    ax = axs[2]
    s = rng.normal(0, 1, 40)
    xs = np.linspace(-4, 4, 200)
    ax.plot(xs, np.exp(-xs ** 2 / 2) / np.sqrt(2 * np.pi), c="#4a78a8", lw=2, label="밀도 p(x)")
    ax.hist(s, bins=12, density=True, color="#a9c6dd", alpha=.8, label="샘플 40개의 히스토그램")
    ax.plot(s, np.zeros_like(s) - 0.02, "|", c="k", ms=10)
    ax.set_title("(c) 1차원: 밀도(곡선)와 샘플(아래 눈금)\n샘플이 많이 쌓이면 곡선 모양이 된다", fontsize=10)
    ax.legend(fontsize=8)
    save(fig, "02_diag_dist_sampling")


def d_marginal_table():
    fig, ax = canvas(7.5, 4.2, (0, 7.5), (0, 4.2))
    ax.text(3.7, 4.0, "동전(앞/뒤) x 주사위(1-6) 결합확률표: 각 칸 = 1/12", ha="center", fontsize=11, fontweight="bold")
    for r, name in enumerate(["앞", "뒤"]):
        ax.text(0.5, 2.9 - r * 1.1, name, ha="center", va="center", fontsize=12)
        for c in range(6):
            box(ax, 1.0 + c * 0.9, 2.45 - r * 1.1, 0.85, 0.9, "1/12", fc=YELLOW if r == 0 else GRAY, fs=10)
        box(ax, 6.5, 2.45 - r * 1.1, 0.95, 0.9, "합 1/2", fc=GREEN, fs=10, bold=True)
    for c in range(6):
        ax.text(1.42 + c * 0.9, 3.45, str(c + 1), ha="center", fontsize=11)
        box(ax, 1.0 + c * 0.9, 0.55, 0.85, 0.6, "1/6", fc=BLUE, fs=10, bold=True)
    ax.text(0.5, 0.85, "합", ha="center", fontsize=11)
    ax.text(3.7, 0.2, "'앞면' 줄의 6칸을 더하면 6 x 1/12 = 1/2 (주사위를 '없앤(marginalize)' 동전 확률)\n각 열의 합 = 1/6 (동전을 없앤 주사위 한 면의 확률)", ha="center", fontsize=9.5, va="center")
    save(fig, "02_diag_marginal_table", 140)


def d_ode_euler():
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2))
    ax = axs[0]
    xs = np.linspace(-1.5, 4.5, 13)
    ax.plot(xs, 3 - xs, c="#4a78a8", lw=2)
    ax.axhline(0, c="k", lw=.6)
    for x in [-1, 1, 3]:
        ax.annotate("", xy=(x, 3 - x), xytext=(x, 0), arrowprops=dict(arrowstyle="-|>", color="#d9822b", lw=2))
    ax.set_xlabel("위치 x"); ax.set_ylabel("속도 u(x) = 3 - x")
    ax.set_title("(a) 속도장(1차원): 각 위치에 속도가 하나씩\nx=-1에서 +4, x=1에서 +2, x=3에서 0", fontsize=10)
    ax = axs[1]
    t = np.linspace(0, 1, 100)
    ax.plot(t, 3 - 4 * np.exp(-t), "k", lw=2.5, label="정확한 해 x(t)=3-4e^{-t}  (x(1)=1.529)")
    for n, c in [(1, "#e08a8a"), (2, "#f4b183"), (4, "#6aa84f")]:
        h = 1 / n; x = -1.0; tt = [0]; xx = [x]
        for k in range(n):
            x = x + h * (3 - x); tt.append((k + 1) * h); xx.append(x)
        ax.plot(tt, xx, "o-", c=c, label=f"Euler {n}스텝 -> x(1)={xx[-1]:.3f}")
    ax.set_xlabel("시간 t"); ax.set_ylabel("위치 X_t"); ax.legend(fontsize=8)
    ax.set_title("(b) dX/dt = 3 - X, X_0 = -1 을 Euler로 풀기\n스텝이 많을수록 정확한 해에 가까워진다", fontsize=10)
    ax = axs[2]
    ns = np.array([1, 2, 4, 8, 16, 32, 64])
    ee, mm = [], []
    for n in ns:
        h = 1 / n; x = -1.0; y = -1.0
        for k in range(n):
            x = x + h * (3 - x)
            ym = y + h / 2 * (3 - y); y = y + h * (3 - ym)
        ee.append(abs(x - (3 - 4 / np.e))); mm.append(abs(y - (3 - 4 / np.e)))
    ax.loglog(ns, ee, "o-", c="#e08a8a", label="Euler (NFE = n)")
    ax.loglog(ns, mm, "s-", c="#6aa84f", label="Midpoint (NFE = 2n)")
    ax.set_xlabel("스텝 수 n"); ax.set_ylabel("|오차| at t=1"); ax.legend(fontsize=8)
    ax.set_title("(c) 스텝 수와 오차: Euler는 n에 반비례,\nMidpoint는 n^2 에 반비례해 줄어든다", fontsize=10)
    save(fig, "02_diag_ode_euler")
    print("euler errors", [round(e, 4) for e in ee], "mid", [round(e, 5) for e in mm])


def d_flow_velocity():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax = axs[0]
    g = np.linspace(-2.5, 2.5, 11); X, Y = np.meshgrid(g, g)
    U = -Y * 0.6 + 0.7; V = X * 0.6
    ax.quiver(X, Y, U, V, color="#9aa7b4", scale=22)
    for (x, y), c in zip([(-2, -1), (-1, 1.5), (0.5, -2)], ["#d9822b", "#4a78a8", "#6aa84f"]):
        p = np.array([x, y], float); tr = [p.copy()]
        for _ in range(400):
            u = np.array([-p[1] * .6 + .7, p[0] * .6]); p = p + 0.01 * u; tr.append(p.copy())
        tr = np.array(tr); ax.plot(tr[:, 0], tr[:, 1], c=c, lw=2.5)
        ax.plot(*tr[0], "o", c=c, ms=8)
    ax.set_title("속도장 u(x) (회색 화살표)와 그 위를 떠가는\n세 점의 궤적 (색 선) = flow", fontsize=10.5)
    ax.set_aspect("equal"); ax.set_xlim(-3, 3); ax.set_ylim(-3, 3)
    ax = axs[1]
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    box(ax, 0.5, 6.7, 4.2, 2.2, "속도 u_t(x)\n\"지금 여기서 어느 쪽으로\n얼마나 빨리?\"", fc=BLUE, fs=11)
    box(ax, 5.3, 6.7, 4.2, 2.2, "flow psi_t(x)\n\"x에서 출발해 시간 t에\n어디에 와 있나\"", fc=GREEN, fs=11)
    arrow(ax, 4.8, 8.3, 5.2, 8.3, color="#c2185b", lw=2.5)
    arrow(ax, 5.2, 7.3, 4.8, 7.3, color="#1976d2", lw=2.5)
    ax.text(5.0, 9.3, "ODE를 푼다 (적분)", ha="center", color="#c2185b", fontsize=10)
    ax.text(5.0, 6.2, "미분한다", ha="center", color="#1976d2", fontsize=10)
    ax.text(0.4, 4.9, "d/dt psi_t(x) = u_t( psi_t(x) )", fontsize=13, fontweight="bold")
    ax.text(0.4, 3.9, "왼쪽 = 점이 지나는 길의 접선 방향(기울기)", fontsize=10)
    ax.text(0.4, 3.2, "오른쪽 = 그 순간 그 자리에 놓인 속도 화살표", fontsize=10)
    ax.text(0.4, 2.2, "=> 점이 '속도장 화살표를 그대로 따라' 움직인 길이 flow", fontsize=10.5, color="#444")
    ax.text(0.4, 0.8, "예) 속도가 상수 4이면  psi_t(x) = x + 4t\n   x=-1 -> t=0.25: 0, t=0.5: 1, t=1: 3", fontsize=10)
    save(fig, "02_diag_flow_velocity")


def d_prob_path():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]
    xs = np.linspace(-3, 5, 400)
    cols = plt.cm.viridis(np.linspace(0, 0.9, 5))
    for k, t in enumerate([0, .25, .5, .75, 1]):
        m = 3 * t; s = np.sqrt((1 - t) ** 2 + (0.5 * t) ** 2)
        ax.plot(xs, np.exp(-(xs - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi)), c=cols[k], lw=2.2,
                label=f"t={t:g}: N({m:.2f}, {s:.3f}^2)")
    ax.set_xlabel("x"); ax.set_ylabel("밀도 p_t(x)")
    ax.set_title("확률 경로 p_t: 소스 N(0,1) (t=0) -> 데이터 N(3, 0.5^2) (t=1)\n각 t마다 '유효한 분포'(넓이 1)여야 한다", fontsize=10.5)
    ax.legend(fontsize=8.5)
    ax = axs[1]
    rng = np.random.default_rng(3)
    x0 = rng.standard_normal(12); x1 = 3 + 0.5 * rng.standard_normal(12)
    for a, b in zip(x0, x1):
        ax.plot([0, 1], [a, b], c="#9aa7b4", lw=1)
    for t, c in zip([0, .25, .5, .75, 1], cols):
        ax.plot([t] * 12, (1 - t) * x0 + t * x1, "o", c=c, ms=5)
    ax.set_xlabel("시간 t"); ax.set_ylabel("위치")
    ax.set_title("같은 경로를 점(샘플)으로 보면: 12쌍 (X0,X1)을\n직선으로 이은 선 위의 점 구름", fontsize=10.5)
    save(fig, "02_diag_prob_path")


def d_cfm_pipeline():
    fig, ax = canvas(13, 5.6, (0, 13), (0, 5.6))
    ax.text(6.5, 5.3, "flow matching 학습 1 iteration (배치 B, 이미지 3x256x256 예)", ha="center", fontsize=12, fontweight="bold")
    box(ax, 0.2, 3.6, 2.3, 1.1, "X1: 데이터 이미지\n[B,3,256,256]", fc=GREEN, fs=9)
    box(ax, 0.2, 2.1, 2.3, 1.1, "X0 ~ N(0,I)\n[B,3,256,256]", fc=BLUE, fs=9)
    box(ax, 0.2, 0.6, 2.3, 1.1, "t ~ U[0,1]\n[B] -> [B,1,1,1]", fc=YELLOW, fs=9)
    box(ax, 3.6, 2.6, 3.0, 1.7, "보간 (시뮬레이션 불필요)\nX_t = (1-t) X0 + t X1\n[B,3,256,256]", fc=GRAY, fs=9.5, bold=True)
    box(ax, 7.6, 3.3, 2.3, 1.2, "신경망 u_theta\n(U-Net/Transformer)\n입력 (X_t, t)", fc=PURPLE, fs=9)
    box(ax, 10.5, 3.3, 2.3, 1.2, "예측 속도 u_pred\n[B,3,256,256]", fc=PURPLE, fs=9)
    box(ax, 7.6, 1.0, 2.3, 1.2, "정답 속도 (뺄셈 한 번)\nX1 - X0\n[B,3,256,256]", fc=GREEN, fs=9)
    box(ax, 10.5, 1.5, 2.3, 1.3, "MSE loss\nmean ||u_pred-(X1-X0)||^2\n-> 스칼라", fc=RED, fs=9)
    for (a, b, c, d) in [(2.5, 4.15, 3.6, 3.7), (2.5, 2.65, 3.6, 3.3), (2.5, 1.15, 3.6, 2.8)]:
        arrow(ax, a, b, c, d)
    arrow(ax, 6.6, 3.45, 7.6, 3.9); arrow(ax, 9.9, 3.9, 10.5, 3.9)
    arrow(ax, 1.4, 3.6, 7.6, 1.8, color="#2e7d32", ls="--", rad=-0.15)
    arrow(ax, 1.4, 2.1, 7.6, 1.5, color="#2e7d32", ls="--", rad=-0.05)
    arrow(ax, 11.65, 3.3, 11.65, 2.8, color="#c62828")
    arrow(ax, 9.9, 1.6, 10.5, 2.0)
    ax.text(6.5, 0.15, "역전파는 loss -> u_theta 의 파라미터로만. X0, X1, t 는 '입력 데이터'이므로 학습 대상이 아니다. t를 신경망에 같이 넣는 이유: 같은 X_t라도 시간에 따라 알맞은 속도가 다르기 때문.", ha="center", fontsize=8.5)
    save(fig, "02_diag_cfm_pipeline", 130)


def d_sampling_loop():
    fig, ax = canvas(13, 4.6, (0, 13), (0, 4.6))
    ax.text(6.5, 4.35, "샘플링 = 학습한 속도장을 따라 ODE를 푸는 루프 (Euler, n 스텝, h = 1/n)", ha="center", fontsize=12, fontweight="bold")
    xs = [0.3, 3.0, 5.7, 8.4, 11.0]
    labs = ["X_0 ~ N(0,I)\n[1,3,256,256]\n(순수 노이즈)", "X_h", "X_2h", "...", "X_1 ~ q\n(생성 이미지)"]
    cols = [BLUE, GRAY, GRAY, GRAY, GREEN]
    for x, l, c in zip(xs, labs, cols):
        box(ax, x, 2.3, 1.9, 1.3, l, fc=c, fs=9)
    for k in range(4):
        arrow(ax, xs[k] + 1.9, 2.95, xs[k + 1], 2.95, lw=1.8)
    for k, x in enumerate(xs[:4]):
        box(ax, x - 0.1, 0.7, 2.1, 1.0, "u_theta(X, t)\n1회 호출 = NFE 1", fc=PURPLE, fs=8.5)
        arrow(ax, x + 0.95, 1.7, x + 0.95, 2.3, color="#6a1b9a")
    ax.text(6.5, 0.2, "한 스텝: X_{t+h} = X_t + h * u_theta(X_t, t).  NFE = n (Euler) 또는 2n (Midpoint).  경로가 직선이면 n=1 도 가능, 휘면 n을 키워야 한다.", ha="center", fontsize=9)
    save(fig, "02_diag_sampling_loop", 130)


if __name__ == "__main__":
    d_dist_sampling(); d_marginal_table(); d_ode_euler(); d_flow_velocity(); d_prob_path(); d_cfm_pipeline(); d_sampling_loop()
