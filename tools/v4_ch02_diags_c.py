#!/usr/bin/env python
"""Chapter 02 self-made diagrams, part C: 1-D rectified-flow simulation (crossing, rewiring, reflow, marginal preserving),
transport cost, straightness/IVD, reflow cycle, drift toy, conic/slerp, FLUX Kontext tokens, DDPM-vs-FM, concept map.
Usage: python -P tools/v4_ch02_diags_c.py   (the 1-D simulation uses an ideal kernel-estimated marginal velocity, not a trained network)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch02_lib import *  # noqa: E402,F401,F403

RNG = np.random.default_rng(0)
N = 600
X0 = RNG.choice([-1, 1], N) + 0.12 * RNG.standard_normal(N)
X1 = RNG.choice([-1, 1], N) + 0.12 * RNG.standard_normal(N)
H = 0.10


def straight(traj):
    dt = 1 / (len(traj) - 1)
    v = np.diff(traj, axis=0) / dt
    d = traj[-1] - traj[0]
    return float(np.mean((d[None, :] - v) ** 2))


def d_sim1d():
    traj1 = integrate_flow(X0, X0, X1, H, 200)
    Z1 = traj1[-1]
    traj2 = integrate_flow(X0, X0, Z1, H, 200)
    tt = np.linspace(0, 1, 201)
    fig, axs = plt.subplots(1, 4, figsize=(17, 4.6), sharey=True)
    col = np.where(X0 < 0, "#1976d2", "#2e7d32")
    idx = np.arange(0, N, 6)
    ax = axs[0]
    for i in idx:
        ax.plot([0, 1], [X0[i], X1[i]], c=col[i], lw=0.7, alpha=.7)
    ax.set_title("(a) 무작위 쌍을 직선으로 이음 (1-rectified 학습 데이터)\n교차 많음. 평균 이동비용 E|X1-X0|^2 = %.2f" % np.mean((X1 - X0) ** 2), fontsize=9.5)
    ax = axs[1]
    for i in idx:
        ax.plot(tt, traj1[:, i], c=col[i], lw=0.7, alpha=.8)
    ax.set_title("(b) 학습된(이상적) 속도장을 따른 ODE 궤적 Z_t\n교차 없음, 갈아탐(rewire). 비용 %.3f, 휘어짐 S=%.2f" % (np.mean((Z1 - X0) ** 2), straight(traj1)), fontsize=9.5)
    ax = axs[2]
    for i in idx:
        ax.plot([0, 1], [X0[i], Z1[i]], c=col[i], lw=0.7, alpha=.8)
    ax.set_title("(c) reflow: 새 쌍 (Z0, Z1)을 직선으로 이음\n서로 교차하지 않는 평행한 선", fontsize=9.5)
    ax = axs[3]
    for i in idx:
        ax.plot(tt, traj2[:, i], c=col[i], lw=0.7, alpha=.8)
    ax.set_title("(d) 2-rectified flow의 ODE 궤적\n거의 직선: S=%.5f (1-rectified는 %.2f)" % (straight(traj2), straight(traj1)), fontsize=9.5)
    for ax in axs:
        ax.set_xlabel("시간 t")
    axs[0].set_ylabel("위치 (1차원)")
    save(fig, "02_diag_sim1d_reflow", 125)
    print("sim stats: cost0 %.3f cost1 %.4f S1 %.3f S2 %.6f" % (np.mean((X1 - X0) ** 2), np.mean((Z1 - X0) ** 2), straight(traj1), straight(traj2)))
    return traj1, traj2


def d_sim1d_marg(traj1):
    Z1 = traj1[-1]
    fig, axs = plt.subplots(2, 3, figsize=(14.5, 7.4))
    fig.subplots_adjust(hspace=0.5)
    t_idx = 100
    bins = np.linspace(-2, 2, 41)
    a = 0.5 * X0 + 0.5 * X1
    b = traj1[t_idx]
    c = 0.5 * X0 + 0.5 * Z1
    for ax, d, ttl, colr in zip(axs[0], [a, b, c], ["(a) Law(X_t): 원래 쌍의 선형 보간", "(b) Law(Z_t): 학습된 flow의 ODE", "(c) 새 쌍(Z0,Z1)의 선형 보간 (다른 경로)"], ["#4a78a8", "#d9822b", "#6aa84f"]):
        ax.hist(d, bins=bins, color=colr, alpha=.8, density=True)
        ax.set_title(ttl + "\nt=0.5: 평균 %.2f, 표준편차 %.2f" % (d.mean(), d.std()), fontsize=9.5)
    axs[0][0].set_ylabel("t = 0.5 에서의 분포")
    u0 = kernel_velocity(X0, 0.0, X0, X1, H)
    one = X0 + u0
    traj2 = integrate_flow(X0, X0, Z1, H, 200)
    u0b = kernel_velocity(X0, 0.0, X0, Z1, H)
    for ax, d, ttl, colr in zip(axs[1], [X1, one, X0 + u0b], ["데이터 X1 (목표: 두 덩어리)", "1-rectified, Euler 1스텝 도착점\n(중간 0 근처로 뭉개짐)", "2-rectified, Euler 1스텝 도착점\n(두 덩어리로 정확히 도착)"], ["#4a78a8", "#e08a8a", "#6aa84f"]):
        ax.hist(d, bins=np.linspace(-2, 2, 41), color=colr, alpha=.85, density=True)
        ax.set_title(ttl, fontsize=9.5)
    axs[1][0].set_ylabel("t = 1 (도착) 분포")
    save(fig, "02_diag_sim1d_marginal", 125)
    print("t=.5 means/stds", [(round(float(d.mean()), 3), round(float(d.std()), 3)) for d in (a, b, c)])
    print("1-step mid fraction (|x|<0.5): rect1 %.3f rect2 %.3f" % (np.mean(np.abs(one) < 0.5), np.mean(np.abs(X0 + u0b) < 0.5)))


def d_cost_triangle():
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 5))
    A, B, C, D = (-1, 1), (-1, -1), (1, -1), (1, 1)
    ax = axs[0]
    ax.plot([A[0], C[0]], [A[1], C[1]], c="#1976d2", lw=3); ax.plot([B[0], D[0]], [B[1], D[1]], c="#2e7d32", lw=3)
    for p, n in [(A, "A(-1,1)"), (B, "B(-1,-1)")]:
        ax.plot(*p, "o", c="#6a1b9a", ms=10); ax.text(p[0] - 0.55, p[1] + 0.08, n, fontsize=9.5)
    for p, n in [(C, "C(1,-1)"), (D, "D(1,1)")]:
        ax.plot(*p, "s", c="#c62828", ms=10); ax.text(p[0] + 0.05, p[1] + 0.08, n, fontsize=9.5)
    ax.plot(0, 0, "o", c="k", ms=6); ax.text(0.05, 0.05, "교점 O", fontsize=9)
    ax.set_title("(a) 원래 쌍 A->C, B->D (교차)\n각 길이 2.828, 합 5.657", fontsize=10.5)
    ax.set_xlim(-1.8, 1.9); ax.set_ylim(-1.5, 1.5); ax.set_aspect("equal")
    ax = axs[1]
    ax.plot([A[0], D[0]], [A[1], D[1]], c="#1976d2", lw=3); ax.plot([B[0], C[0]], [B[1], C[1]], c="#2e7d32", lw=3)
    ax.plot([A[0], 0, B[0]], [A[1], 0, B[1]], c="#bbb", lw=1, ls=":")
    for p, n in [(A, "A"), (B, "B")]:
        ax.plot(*p, "o", c="#6a1b9a", ms=10); ax.text(p[0] - 0.2, p[1] + 0.08, n, fontsize=10)
    for p, n in [(C, "C"), (D, "D")]:
        ax.plot(*p, "s", c="#c62828", ms=10); ax.text(p[0] + 0.05, p[1] + 0.08, n, fontsize=10)
    ax.set_title("(b) 교차를 풀어 다시 이음 A->D, B->C\n각 길이 2.0, 합 4.0 (29.3% 감소, 평행=교차 없음)", fontsize=10.5)
    ax.set_xlim(-1.8, 1.9); ax.set_ylim(-1.5, 1.5); ax.set_aspect("equal")
    save(fig, "02_diag_cost_triangle")


def d_straight_ivd():
    t = np.linspace(0, 1, 201)
    fig, axs = plt.subplots(1, 3, figsize=(14.5, 4.6))
    for ax, k, ttl in zip(axs[:2], [0.0, 1.2], ["곧은 경로 (S=0)", "휜 경로"]):
        z = np.c_[2 * t, k * np.sin(np.pi * t)]
        ax.plot(z[:, 0], z[:, 1], c="#c62828", lw=2.5, label="실제 경로 Z_t"); ax.plot([0, 2], [0, 0], c="#1976d2", lw=1.5, label="직선 Z1-Z0")
        v = np.gradient(z, t, axis=0)
        for i in range(0, 201, 40):
            ax.annotate("", xy=z[i] + 0.2 * v[i] / 2, xytext=z[i], arrowprops=dict(arrowstyle="-|>", color="#2e7d32", lw=1.8))
        S = np.mean(np.sum(((z[-1] - z[0])[None, :] - v) ** 2, axis=1))
        ivd = np.sum(((z[-1] - z[0]) - v[0]) ** 2)
        ax.set_title(f"{ttl}\n곡률 S = {S:.2f},  IVD(t0=0) = {ivd:.2f}", fontsize=10)
        ax.legend(fontsize=8, loc="upper left"); ax.set_ylim(-0.6, 2.2)
    ax = axs[2]
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.text(0.1, 9.2, "경로 z(t) = (2t, k sin(pi t)),  Z1-Z0=(2,0)", fontsize=10.5, fontweight="bold")
    ax.text(0.1, 8.0, "속도 z'(t) = (2, k pi cos(pi t))", fontsize=10)
    ax.text(0.1, 6.9, "편차 (Z1-Z0) - z'(t) = (0, -k pi cos(pi t))", fontsize=10)
    ax.text(0.1, 5.6, "S = mean_t (k pi cos(pi t))^2 = k^2 pi^2 / 2", fontsize=10.5, color="#c62828")
    ax.text(0.1, 4.6, "   k=1.2:  1.44 x 9.87 / 2 = 7.11", fontsize=10)
    ax.text(0.1, 3.5, "IVD(t0=0) = (k pi)^2 = 14.21 (k=1.2)", fontsize=10.5, color="#c62828")
    ax.text(0.1, 2.3, "Euler 1스텝 도착점 = Z0 + z'(0) = (2, k pi)\n= (2, 3.77): 목표 (2,0)에서 3.77 어긋남", fontsize=10)
    ax.text(0.1, 0.8, "IVD=0 이어도 중간이 휘면 S>0 (시작 속도만 보므로)", fontsize=9.5, color="#555")
    save(fig, "02_diag_straight_ivd")
    k = 1.2
    print("S", k * k * np.pi ** 2 / 2, "IVD", (k * np.pi) ** 2, "1step y", k * np.pi)


def d_reflow_cycle():
    fig, ax = canvas(13.5, 5.2, (0, 13.5), (0, 5.2))
    ax.text(6.7, 4.95, "reflow 한 바퀴 (k-rectified -> (k+1)-rectified)", ha="center", fontsize=12, fontweight="bold")
    box(ax, 0.2, 2.8, 2.5, 1.5, "쌍 (Z0^k, Z1^k)\n처음엔 (X0, X1)\n독립 쌍", fc=YELLOW, fs=9.5)
    box(ax, 3.4, 2.8, 2.6, 1.5, "선형 보간 + MSE 회귀\nZ_t = (1-t)Z0 + t Z1\n정답 Z1 - Z0", fc=GRAY, fs=9.5)
    box(ax, 6.7, 2.8, 2.4, 1.5, "속도장 v^(k+1)\n(k+1)-rectified flow", fc=PURPLE, fs=9.5)
    box(ax, 9.8, 2.8, 3.5, 1.5, "ODE 시뮬레이션\nZ0 -> Z1^(k+1) (n스텝)\n새 쌍 생성 (비용 큼!)", fc=ORANGE, fs=9.5)
    for a, b in [(2.7, 3.4), (6.0, 6.7), (9.1, 9.8)]:
        arrow(ax, a, 3.55, b, 3.55, lw=2)
    arrow(ax, 11.5, 2.8, 1.5, 2.8, color="#c62828", lw=2, rad=-0.3)
    ax.text(6.7, 0.95, "반복할수록: 이동비용 E c(Z1-Z0) 감소 (삼각부등식), 경로 S -> 0 (직선화), 각 t의 분포 Law(Z_t) 보존 (이상적일 때)", ha="center", fontsize=10)
    ax.text(6.7, 0.35, "그러나 Z1^(k+1)은 '모델이 만든 가짜 샘플' -> 오차가 쌓인다 (drift, p47-51)", ha="center", fontsize=10, color="#c62828")
    save(fig, "02_diag_reflow_cycle", 130)


def d_drift_toy():
    rng = np.random.default_rng(7)
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.4))
    ax = axs[0]
    gens = 12
    for run in range(8):
        mu, sd = 2.0, 0.5
        mus, sds = [mu], [sd]
        for g in range(gens):
            s = rng.normal(mu, sd, 20)
            mu, sd = s.mean(), s.std(ddof=0)
            mus.append(mu); sds.append(sd)
        ax.plot(range(gens + 1), sds, c="#d9822b", lw=1.2, alpha=.8)
    ax.axhline(0.5, c="k", ls=":")
    ax.set_xlabel("세대 (이전 세대가 만든 샘플 20개로 다시 학습)"); ax.set_ylabel("표준편차 (실제 0.5)")
    ax.set_title("(a) '복사본의 복사본' 토이: 8번 시행, 세대가 지날수록\n분포 폭이 줄고 흩어진다 (일: 가상 유추 실험)", fontsize=10)
    ax = axs[1]
    gens_kl = np.arange(0, gens + 1)
    mus_all = []
    for run in range(200):
        mu, sd = 2.0, 0.5; kl = [0.0]
        for g in range(gens):
            s = rng.normal(mu, sd, 20); mu, sd = s.mean(), max(s.std(ddof=0), 1e-3)
            k = np.log(sd / 0.5) * -1 + (0.5 ** 2 + (2.0 - mu) ** 2) / (2 * sd ** 2) - 0.5
            kl.append(k)
        mus_all.append(kl)
    m = np.mean(mus_all, axis=0)
    ax.plot(gens_kl, m, "o-", c="#c62828", lw=2)
    ax.set_xlabel("세대"); ax.set_ylabel("KL(실제 || 세대 분포) 평균 (200회)")
    ax.set_title("(b) 슬라이드 p50 그래프(KL이 reflow 단계마다 증가)와\n같은 모양의 증가: 오차가 세대마다 누적", fontsize=10)
    save(fig, "02_diag_drift_toy")
    print("drift KL means", [round(float(x), 3) for x in m[:6]])


def d_conic_slerp():
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
    ax = axs[0]
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(th), np.sin(th), c="#bbb", lw=1.5)
    z0 = np.array([1.0, 0.0]); eps = np.array([0.0, 1.0])
    ax.plot(*z0, "o", c="#1976d2", ms=11); ax.text(1.05, -0.12, "Z_{0,R}(역방향으로 구한 노이즈)", color="#1976d2", fontsize=8.5)
    ax.plot(*eps, "o", c="#6a1b9a", ms=11); ax.text(0.05, 1.07, "eps ~ N(0,I)", color="#6a1b9a", fontsize=8.5)
    for zeta, c in [(0.15, "#2e7d32"), (0.3, "#388e3c")]:
        phi = np.pi / 2
        sl = np.sin((1 - zeta) * phi) / np.sin(phi) * z0 + np.sin(zeta * phi) / np.sin(phi) * eps
        le = (1 - zeta) * z0 + zeta * eps
        ax.plot(*sl, "^", c="#2e7d32", ms=10); ax.plot(*le, "x", c="#c62828", ms=10, mew=2.5)
        ax.text(sl[0] + 0.03, sl[1] + 0.05, f"slerp {zeta}\n|.|={np.linalg.norm(sl):.2f}", fontsize=8, color="#2e7d32")
        ax.text(le[0] - 0.62, le[1] - 0.2, f"lerp {zeta} |.|={np.linalg.norm(le):.3f}", fontsize=8, color="#c62828")
    ax.set_aspect("equal"); ax.set_xlim(-0.2, 1.9); ax.set_ylim(-0.3, 1.3)
    ax.set_title("(a) 90도인 두 점 사이: slerp는 원 위(길이 1),\nlerp는 안쪽 (길이 <1)", fontsize=10)
    ax = axs[1]
    z = np.linspace(0, 1, 101)
    ax.plot(z, np.sqrt((1 - z) ** 2 + z ** 2), c="#c62828", lw=2.5, label="lerp: 거의 직교하는 고차원 두 벡터의 길이 비")
    ax.plot(z, np.ones_like(z), c="#2e7d32", lw=2.5, label="slerp: 항상 1 (구면 유지)")
    ax.set_xlabel("보간 비율 zeta"); ax.set_ylabel("|결과| / |Z0R|"); ax.legend(fontsize=8)
    ax.set_title("(b) 고차원(d 큼)에서 두 가우시안 노이즈는 거의 직교\nlerp 중간(0.5)은 길이 0.707 -> 노이즈 구면 밖(안쪽)", fontsize=10)
    ax = axs[2]
    tp = np.linspace(0, 1, 200)
    ax.plot(1 - tp, 0.13 * 2 * tp ** 2 / (1 + tp ** 2), c="#1976d2", lw=2.5, label="zeta(t') = zeta_max * 2 t'^2/(1+t'^2) (zeta_max=0.13, CIFAR-10)")
    ax.plot(1 - tp, 0.23 * 2 * tp ** 2 / (1 + tp ** 2), c="#d9822b", lw=2.5, label="zeta_max=0.23 (ImageNet)")
    ax.set_xlabel("한 번의 conic 단계 진행 (0=시작 ... 1=끝)"); ax.set_ylabel("섭동 세기 zeta"); ax.legend(fontsize=7.5)
    ax.set_title("(c) 논문 식 (3.5절): 단계가 진행될수록 섭동을 줄임\n(디노이징처럼 점점 정밀하게)", fontsize=10)
    save(fig, "02_diag_conic_slerp")


def d_conic_pairs():
    fig, ax = canvas(13.5, 5.8, (0, 13.5), (0, 5.8))
    ax.text(6.7, 5.55, "fake pair vs real pair vs conic (논문 3.2-3.4절, 슬라이드 p51-53)", ha="center", fontsize=12, fontweight="bold")
    box(ax, 0.2, 3.4, 6.2, 1.8, "Fake pair (원래 reflow)\nZ0 ~ N(0,I) --(1-rectified 순방향 ODE)--> Z1,F = v(Z0)\n정답 속도: Z1,F - Z0,F        손실 식 (10)", fc=ORANGE, fs=9.3)
    box(ax, 7.0, 3.4, 6.3, 1.8, "Real pair (conic reflow)\n실제 이미지 X1 --(역방향 ODE v^-1)--> Z0,R\n짝 (Z0,R, X1). 그 주변 구면에서 slerp(Z0,R, eps, zeta)로 섭동", fc=GREEN, fs=9.3)
    box(ax, 0.2, 0.5, 6.2, 2.2, "학습 입력/정답\nX_t = t Z1,F + (1-t) Z0,F\n정답 = Z1,F - Z0,F\n(전부 모델이 만든 샘플이라 실제 분포에서 점점 이탈)", fc=GRAY, fs=9.3)
    box(ax, 7.0, 0.5, 6.3, 2.2, "Conic(X1, eps, zeta, t) = t X1 + (1-t) slerp(Z0,R, eps, zeta)\n정답 = X1 - slerp(Z0,R, eps, zeta)   (식 (9))\n원뿔 안 여러 시작점 -> 하나의 실제 X1로 모이도록 학습", fc=GRAY, fs=9.3)
    arrow(ax, 3.3, 3.4, 3.3, 2.7); arrow(ax, 10.1, 3.4, 10.1, 2.7)
    ax.text(6.7, 0.1, "Balanced: 학습 iteration마다 두 손실을 번갈아 쓴다 (식 11: chi_fake, chi_real 지시함수)", ha="center", fontsize=10, color="#1b5e20")
    save(fig, "02_diag_conic_pairs", 130)


def d_kontext_tokens():
    fig, ax = canvas(13.5, 6.0, (0, 13.5), (0, 6.0))
    ax.text(6.7, 5.75, "FLUX.1 Kontext: 시퀀스 연결(token concatenation) 조건화 (논문 3절)", ha="center", fontsize=12, fontweight="bold")
    xs = 0.3
    ax.text(xs, 4.9, "토큰 시퀀스:", fontsize=10, fontweight="bold")
    boxes = [("텍스트 c\n(지시문)\n텍스트 토큰", 1.8, YELLOW), ("노이즈 z_t\n(타깃 x의 latent)\nRoPE (0,h,w)", 3.2, BLUE), ("컨텍스트 y의 latent\n(고정, 노이즈 없음)\nRoPE (1,h,w)", 3.6, GREEN)]
    x = 2.2
    for lab, w, c in boxes:
        box(ax, x, 4.35, w, 1.1, lab, fc=c, fs=8.8); x += w + 0.1
    arrow(ax, 6.7, 4.35, 6.7, 3.6, lw=2)
    box(ax, 2.2, 2.4, 8.7, 1.2, "double-stream 블록 (텍스트/이미지 가중치 따로, attention은 전체 연결) -> 38 single-stream 블록 (전체 토큰 함께)", fc=PURPLE, fs=9.3)
    arrow(ax, 6.7, 2.4, 6.7, 1.65, lw=2)
    box(ax, 3.7, 0.5, 5.9, 1.1, "텍스트/컨텍스트 토큰은 버리고 타깃 토큰만 -> 속도 v_theta -> 디코더 -> 편집된 이미지", fc=RED, fs=9.3)
    ax.text(0.2, 3.6, "모든 토큰이\n서로를 본다\n(full attention)", fontsize=9, color="#555")
    ax.text(11.1, 3.9, "컨텍스트가 y=null 이면\n순수 text-to-image", fontsize=9, color="#555")
    ax.text(11.1, 1.6, "손실: ||v_theta(z_t,t,y,c) - (eps - x)||^2\n(논문 표기: z_t=(1-t)x+t eps)", fontsize=9, color="#555")
    save(fig, "02_diag_kontext_tokens", 130)


def d_ddpm_vs_fm():
    fig, ax = canvas(14, 6.0, (0, 14), (0, 6.0))
    ax.text(7, 5.75, "DDPM(확산)과 flow matching(직선 경로)의 학습-샘플링 비교", ha="center", fontsize=12, fontweight="bold")
    box(ax, 0.2, 2.9, 6.6, 2.6, "DDPM (Ho 2020)\n학습: x_t = sqrt(abar_t) x0 + sqrt(1-abar_t) eps\n손실: ||eps_theta(x_t, t) - eps||^2  (노이즈 예측)\n샘플링: t = T..1 (보통 수백~1000 스텝),\n매 스텝 노이즈 다시 섞는 SDE(확률적)", fc=ORANGE, fs=9.3)
    box(ax, 7.2, 2.9, 6.6, 2.6, "Rectified flow / FM (OT 경로)\n학습: X_t = (1-t) X0 + t X1\n손실: ||u_theta(X_t, t) - (X1 - X0)||^2  (속도 회귀)\n샘플링: t = 0..1, ODE (결정적), 스텝 수 적게\n(reflow로 1~몇 스텝)", fc=BLUE, fs=9.3)
    box(ax, 0.2, 0.3, 13.6, 2.2, "공통 뼈대: 둘 다 'x_t = alpha_t x_data + sigma_t noise' 꼴의 가우시안 경로. 속도와 노이즈 예측은 아핀 변환으로 서로 바뀐다:\n   u_t = (alpha'_t/alpha_t) x_t + (sigma'_t - alpha'_t sigma_t/alpha_t) eps    (직선 경로: alpha=t, sigma=1-t  ->  u = (x_t - eps)/t)\n차이는 (1) 스케줄(경로 모양)  (2) 손실 가중과 파라미터화  (3) 샘플러(SDE 대 ODE)  (4) reflow 같은 쌍 재구성 여부", fc=GRAY, fs=9.3)
    arrow(ax, 3.5, 2.9, 3.5, 2.5); arrow(ax, 10.5, 2.9, 10.5, 2.5)
    save(fig, "02_diag_ddpm_vs_fm", 130)


def d_normflow_vs_fm():
    fig, ax = canvas(13.5, 4.6, (0, 13.5), (0, 4.6))
    ax.text(6.7, 4.35, "Normalizing flow(flow-based model) != Flow matching (슬라이드 p3 경고)", ha="center", fontsize=12, fontweight="bold")
    rows = [("", "Normalizing flow", "Flow matching"),
            ("변환", "가역 신경망을 층층이 쌓아 변수 변환", "속도장 신경망 u_theta; 변환은 ODE를 풀어서 얻음"),
            ("학습", "정확한 likelihood 최대화 (야코비안 행렬식 필요)", "속도 MSE 회귀, 시뮬레이션 불필요"),
            ("제약", "구조 제약: 역함수/행렬식 계산 가능해야", "신경망 구조 자유 (U-Net, Transformer)"),
            ("공통점", "둘 다 '쉬운 분포 -> 데이터' 변환을 학습", "(Continuous Normalizing Flow를 훈련하는 새로운 방법)")]
    ys = [3.5, 2.7, 1.9, 1.1, 0.3]
    for (a, b, c), y in zip(rows, ys):
        hd = a == ""
        box(ax, 0.2, y, 1.6, 0.7, a, fc=GRAY if not hd else "white", fs=9.5, bold=True, ec=DARK if not hd else "white")
        box(ax, 1.9, y, 5.6, 0.7, b, fc=ORANGE if hd else "#fff4e8", fs=9.3, bold=hd)
        box(ax, 7.6, y, 5.7, 0.7, c, fc=BLUE if hd else "#eef5fb", fs=9.3, bold=hd)
    save(fig, "02_diag_normflow_vs_fm", 130)


def d_concept_map():
    fig, ax = canvas(14, 7.2, (0, 14), (0, 7.2))
    ax.text(7, 6.95, "이 장의 개념 지도 (슬라이드 p3-p56)", ha="center", fontsize=13, fontweight="bold")
    nodes = [(0.3, 5.5, 3.2, 1.0, "생성 문제: 쉬운 p -> 데이터 q\n(p4-p8)", YELLOW), (4.3, 5.5, 3.2, 1.0, "확률 경로 p_t, flow psi_t,\n속도 u_t, ODE (p9-p14)", BLUE),
             (8.3, 5.5, 5.4, 1.0, "FM = 속도 회귀 / 샘플링 = ODE 적분\n선형 보간 X1-X0 (p15-p22)", GREEN),
             (0.3, 3.6, 4.0, 1.1, "조건부 flow -> 평균 = 전체 flow\nCFM 손실 (p16-p20)", PURPLE), (4.8, 3.6, 4.0, 1.1, "조건부 생성 + Guidance\nCFG: (1-w)u + w u|y (p23-p30)", PURPLE),
             (9.3, 3.6, 4.4, 1.1, "직선성 문제: 교차 -> 평균 속도\n완전 직선 불가 (p32-p38)", ORANGE),
             (0.3, 1.8, 4.0, 1.1, "reflow: 새 쌍으로 재학습\n비용 감소, 직선화, 분포 보존 (p39-p42)", RED), (4.8, 1.8, 4.0, 1.1, "FLUX / Kontext 응용 (p43-p45)", GRAY),
             (9.3, 1.8, 4.4, 1.1, "reflow의 한계: fake pair drift\n-> conic reflow (p47-p53)", ORANGE),
             (4.8, 0.2, 4.4, 1.0, "지표: 곡률 S, IVD, FID (p54-p56)", GREEN)]
    for x, y, w, h, t, c in nodes:
        box(ax, x, y, w, h, t, fc=c, fs=9.3)
    for (a, b, c, d) in [(3.5, 6.0, 4.3, 6.0), (7.5, 6.0, 8.3, 6.0), (10.5, 5.5, 2.3, 4.7), (10.5, 5.5, 6.8, 4.7), (11.5, 5.5, 11.5, 4.7), (11.5, 3.6, 2.3, 2.9), (2.3, 3.6, 2.3, 2.9), (4.3, 2.35, 4.8, 2.35), (8.8, 2.35, 9.3, 2.35), (11.5, 1.8, 7.0, 1.2)]:
        arrow(ax, a, b, c, d, lw=1.4)
    save(fig, "02_diag_concept_map", 130)


if __name__ == "__main__":
    t1, t2 = d_sim1d()
    d_sim1d_marg(t1)
    d_cost_triangle(); d_straight_ivd(); d_reflow_cycle(); d_drift_toy(); d_conic_slerp(); d_conic_pairs()
    d_kontext_tokens(); d_ddpm_vs_fm(); d_normflow_vs_fm(); d_concept_map()
