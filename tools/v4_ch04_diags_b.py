#!/usr/bin/env python
"""Chapter 04 data plots and toy-calculation diagrams (numbers from slides/papers or own arithmetic). python -P tools/v4_ch04_diags_b.py"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch04_lib import *
import numpy as np


def passk():
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.6))
    ax = axs[0]
    ks = np.arange(1, 11)
    for p, c in [(0.08, "#8c564b"), (0.2, "#1f77b4"), (0.33, "#2ca02c"), (0.5, "#ff7f0e"), (0.75, "#9467bd"), (0.92, "#d62728")]:
        ax.plot(ks, 1 - (1 - p) ** ks, "-o", ms=3, label=f"p={p}", color=c)
    ax.set_xlabel("k (시도 횟수)"); ax.set_ylabel("pass@k = 1-(1-p)^k"); ax.set_ylim(0, 1.02); ax.grid(alpha=.3); ax.legend(ncol=2, fontsize=8)
    ax.set_title("독립 가정 하의 pass@k (일: 계산)\np=0.2: pass@5=0.672, pass@10=0.893", fontsize=10)
    ax = axs[1]
    n = 12
    for p, c, off in [(0.33, "#2ca02c", -0.2), (0.92, "#d62728", 0.2)]:
        pm = [math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(n + 1)]
        ax.bar(np.arange(n + 1) + off, pm, width=0.4, color=c, label=f"실제 p={p}")
    ax.set_xlabel("12번 중 성공 횟수"); ax.set_ylabel("확률"); ax.legend(fontsize=9); ax.grid(alpha=.3)
    ax.set_title("12번만 시도해 보면 관측되는 성공 횟수는 이렇게 흩어진다\n(p=0.33: 표준오차 0.136, p=0.92: 0.078)", fontsize=10)
    fig.tight_layout(); save(fig, "04_diag_passk_binom.png")


def maze_results():
    fig, ax = plt.subplots(figsize=(11, 4.6))
    labels = ["5x5", "7x7", "9x9", "irregular"]
    data = {"Veo 3": [78, 38, 12, 75], "Veo 2": [14, 2, 2, 0], "Nano Banana": [74, 40, 22, 0],
            "Gemini 2.5 Pro I2T": [16, 8, 0, 0], "Gemini 2.5 Pro T2T": [92, 72, 8, None]}
    cols = ["#e0267a", "#1f6fe0", "#777777", "#aaaaaa", "#444444"]
    w = 0.16
    for i, (k, v) in enumerate(data.items()):
        xs = np.arange(4) + (i - 2) * w
        vals = [0 if x is None else x for x in v]
        b = ax.bar(xs, vals, w, label=k, color=cols[i])
        for x, y, raw in zip(xs, vals, v):
            ax.text(x, y + 1, "n/a" if raw is None else str(raw), ha="center", fontsize=7)
    ax.set_xticks(range(4)); ax.set_xticklabels(labels); ax.set_ylabel("pass@10 (%)")
    ax.set_title("미로 pass@10 (논문 Fig. 7의 숫자 라벨; irregular의 Gemini는 곡선이 0 근처, T2T는 표시 없음)", fontsize=10)
    ax.legend(fontsize=8); ax.grid(axis="y", alpha=.3)
    fig.tight_layout(); save(fig, "04_diag_maze_results.png")


def veo_quant():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    ax = axs[0]
    names = ["edge OIS\n(best)", "edge OIS\n(last)", "seg mIoU\n(best,green)", "seg mIoU\n(last)"]
    v3 = [0.77, 0.74, 0.74, 0.56]; v2 = [0.57, 0.51, 0.52, 0.41]; nb = [0.74, 0.74, 0.73, 0.73]
    x = np.arange(4); w = 0.26
    ax.bar(x - w, v3, w, label="Veo 3", color="#e0267a"); ax.bar(x, v2, w, label="Veo 2", color="#1f6fe0"); ax.bar(x + w, nb, w, label="Nano Banana", color="#777777")
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=8); ax.set_ylim(0, 0.9); ax.legend(fontsize=8); ax.set_title("지각: pass@10 (Fig. 3, 4)", fontsize=10)
    ax = axs[1]
    names = ["shapes\nbest", "shapes\nlast", "random\nbest", "random\nlast"]
    v3 = [88, 44, 100, 72]; v2 = [20, 0, 0, 0]; nb = [37, 37, 28, 28]
    ax.bar(x - w, v3, w, color="#e0267a", label="Veo 3"); ax.bar(x, v2, w, color="#1f6fe0", label="Veo 2"); ax.bar(x + w, nb, w, color="#777777", label="Nano Banana")
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=8); ax.set_title("대칭 완성 pass@10 % (Fig. 8)", fontsize=10); ax.legend(fontsize=8)
    ax = axs[2]
    names = ["Color", "Resize", "Reflect", "Rotate"]
    v3 = [95, 67, 29, 19]; v2 = [68, 40, 23, 22]
    ax.bar(x - 0.2, v3, 0.4, color="#e0267a", label="Veo 3"); ax.bar(x + 0.2, v2, 0.4, color="#1f6fe0", label="Veo 2")
    ax.axhline(33, color="gray", ls=":"); ax.text(3.45, 34.5, "chance 33", fontsize=8, ha="right")
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=9); ax.set_title("시각 유추 pass@1 % (last frame, Fig. 9)", fontsize=10); ax.legend(fontsize=8)
    fig.tight_layout(); save(fig, "04_diag_veo_quant.png")


def depth_encoding():
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.4))
    d = np.linspace(0, 20, 200)
    ax = axs[0]
    for a, c in [(0.25, "#1f77b4"), (0.5, "#2ca02c"), (1.0, "#d62728")]:
        ax.plot(d, np.clip(a * np.log(d + 1), 0, 1), color=c, label=f"alpha={a}")
    ax.set_xlabel("중앙값으로 정규화된 깊이 d"); ax.set_ylabel("d' = clip(alpha*log(d+1), 0, 1)"); ax.legend(); ax.grid(alpha=.3)
    ax.set_title("GenCeption 깊이 인코딩 (논문 3.5절)\nalpha가 클수록 가까운 곳을 더 세밀하게", fontsize=10)
    ax = axs[1]
    lam, c = -3.0, 10 / 3
    dd = np.linspace(0, 40, 400)
    f = 1 - (1 - dd / (lam * c)) ** (lam + 1)
    ax.plot(dd, f, color="#9467bd")
    for m in [1, 5, 10, 20, 36]:
        fm = 1 - (1 - m / (lam * c)) ** (lam + 1)
        ax.plot([m], [fm], "ko", ms=4); ax.text(m + 0.5, fm - 0.06, f"{m} m -> {fm:.3f}", fontsize=7)
    ax.set_xlabel("미터 단위 깊이 d (m)"); ax.set_ylabel("f(d)"); ax.grid(alpha=.3); ax.set_ylim(0, 1.02)
    ax.set_title("Vision Banana 깊이 인코딩 (VB 논문 식 1)\nf=1-(1-d/(lam*c))^(lam+1), lam=-3, c=10/3", fontsize=10)
    ax = axs[2]
    ds = np.array([0.5, 2.0, 4.0, 8.0, 30.0])
    med = np.median(ds)
    dn = ds / med
    out = np.clip(0.5 * np.log(dn + 1), 0, 1)
    ax.bar(range(5), out, color="#bbbbbb"); ax.set_xticks(range(5)); ax.set_xticklabels([f"{x} m" for x in ds])
    for i, (a, b) in enumerate(zip(dn, out)):
        ax.text(i, b + 0.01, f"d={a:.2f}\n{b:.2f}", ha="center", fontsize=8)
    ax.set_ylim(0, 1.25); ax.set_title(f"장난감 예: 깊이 5개의 중앙값={med} m\n-> d/중앙값 -> alpha=0.5로 매핑 (일: 직접 계산)", fontsize=10)
    fig.tight_layout(); save(fig, "04_diag_depth_encoding.png")


def normal_rgb():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    ax.text(5, 5.6, "표면 법선 -> RGB (일: 직접 계산, 규약은 일반적인 (n+1)/2)", ha="center", fontsize=10, fontweight="bold")
    rows = [((0, 0, 1), "카메라를 향한 면"), ((1, 0, 0), "오른쪽을 향한 면"), ((0, 1, 0), "위를 향한 면"), ((0.577, 0.577, 0.577), "대각선 면")]
    for i, (n, nm) in enumerate(rows):
        rgb = tuple((np.array(n) + 1) / 2)
        y = 4.6 - i * 1.15
        ax.add_patch(Rectangle((0.3, y - 0.35), 0.9, 0.7, fc=rgb, ec="k"))
        ax.text(1.5, y, f"n={n} -> RGB=({rgb[0]:.2f}, {rgb[1]:.2f}, {rgb[2]:.2f})  {nm}", va="center", fontsize=9)
    ax = axs[1]
    ang = np.linspace(0, 180, 200)
    ax.plot(ang, ang, color="#d62728")
    ax.set_xlabel("예측 법선과 정답 법선 사이의 각도 (도)"); ax.set_ylabel("오차 (도)"); ax.grid(alpha=.3)
    ax.set_title("mAE = 법선 각도 오차의 평균 (낮을수록 좋음)\n예: 오차 [5, 10, 30]도 -> mAE = 15도", fontsize=10)
    fig.tight_layout(); save(fig, "04_diag_normal_rgb.png")


def loss_toy():
    fig, ax = new(12.5, 5.6)
    txt(ax, 6.2, 5.3, "L2 손실의 손계산 (일: 장난감 숫자, 실제 크기는 21x60x104x16)", 12, bold=True)
    box(ax, 0.3, 3.0, 5.6, 1.9, "Dense (latent 공간)\n정답 latent z* = [0.8, 0.2, -0.4, 0.6]\n예측 latent  ẑ = [0.7, 0.4, -0.5, 0.6]\n오차 = [-0.1, +0.2, -0.1, 0.0]\nL = mean(오차^2) = (0.01+0.04+0.01+0)/4 = 0.015", fc=BLUE, fs=10)
    box(ax, 6.4, 3.0, 5.8, 1.9, "Sparse (출력 공간)\n정답 관절 (x,y,z) = (0.10, 1.50, 0.30)\nMLP 출력           = (0.16, 1.44, 0.30)\n오차 = (+0.06, -0.06, 0.00)\nL = (0.0036+0.0036+0)/3 = 0.0024", fc=PINK, fs=10)
    box(ax, 0.3, 0.8, 11.9, 1.6, "같은 'L2'지만 스케일이 다르다: dense는 latent(VAE가 정규화한 값), sparse는 좌표 단위 값.\n둘을 한 손실에 더하면 가중치 균형은 데이터 혼합 비율로 조절한다고 논문이 말함 (3.5절). 구체적 가중치 값은 확인 불가.", fc=YELLOW, fs=10)
    save(fig, "04_diag_loss_toy.png")


def backbone_bars():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    names = ["V-JEPA-H\n0.6B", "VideoMAE2-H\n0.6B", "VideoMAE2-G\n1B", "Wan2.1-S\n1.3B", "Wan2.1-L\n14B"]
    ab = [0.281, 0.175, 0.154, 0.122, 0.093]; d1 = [52.2, 62.0, 66.9, 85.8, 90.7]
    cols = ["#999999", "#999999", "#999999", "#2ca02c", "#2ca02c"]
    axs[0].bar(names, ab, color=cols)
    for i, v in enumerate(ab): axs[0].text(i, v + 0.005, f"{v}", ha="center", fontsize=9)
    axs[0].set_title("평균 AbsRel (낮을수록 좋음), 모든 행 7.5K 영상 / 0.9M 프레임", fontsize=10)
    axs[1].bar(names, d1, color=cols)
    for i, v in enumerate(d1): axs[1].text(i, v + 1, f"{v}", ha="center", fontsize=9)
    axs[1].set_title("평균 delta1 (높을수록 좋음)", fontsize=10); axs[1].set_ylim(0, 100)
    for a in axs: a.tick_params(axis="x", labelsize=8)
    fig.tight_layout(); save(fig, "04_diag_backbone_bars.png")


def data_eff():
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    pts = [("Ours V-JEPA-H 0.6B", 0.9e6, 0.281, "#999999"), ("Ours VideoMAE2-G 1B", 0.9e6, 0.154, "#999999"),
           ("Ours Wan-S 1.3B", 0.9e6, 0.122, "#2ca02c"), ("Ours Wan-L 14B", 0.9e6, 0.093, "#2ca02c"),
           ("Ours Wan-S 1.3B", 1.23e6, 0.094, "#2ca02c"), ("Ours Wan-L 14B", 1.23e6, 0.071, "#1b7a1b"),
           ("DepthAnything V3", 200e6, 0.096, "#1f77b4"), ("D4RT", 86e6, 0.082, "#17a2b8"), ("VGGT-Omega", 600e6, 0.067, "#ff7f0e")]
    for n, x, y, c in pts:
        left = (x == 0.9e6)
        ax.scatter([x], [y], s=70, color=c)
        ax.annotate(f"{n}\n({y})", (x, y), textcoords="offset points", xytext=(-8, -3) if left else (6, 4),
                    ha="right" if left else "left", fontsize=7)
    ax.set_xscale("log"); ax.set_xlabel("고유 학습 프레임 수 (로그)"); ax.set_ylabel("평균 AbsRel (낮을수록 좋음)")
    ax.grid(alpha=.3); ax.set_xlim(1.5e5, 2e9); ax.set_ylim(0.05, 0.30)
    ax.set_title("data efficiency (논문 Table 2의 정확한 값으로 다시 그림). 1.23M 행은 4개 데이터셋 8.08K 영상", fontsize=10)
    fig.tight_layout(); save(fig, "04_diag_data_eff.png")


def joint_vs_spec():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    items = [("Normals Sintel mAE", 29.7, 29.3), ("Normals Hi4D mAE", 10.99, 11.47), ("Depth Sintel", 0.130, 0.156), ("Depth KITTI", 0.048, 0.048),
             ("Depth ETH3D", 0.037, 0.044), ("Depth Goliath", 0.008, 0.011), ("Cam ATE", 0.050, 0.062), ("Cam RPE-T", 0.018, 0.018), ("Cam RPE-R", 0.464, 0.485),
             ("FG seg V.Mat MSE", 0.0027, 0.0010), ("FG seg P.Mat MSE", 0.0009, 0.0008)]
    chg = [(b - a) / a * 100 for _, a, b in items]
    cols = ["#d62728" if c > 0.5 else ("#2ca02c" if c < -0.5 else "#999999") for c in chg]
    y = np.arange(len(items))
    ax.barh(y, chg, color=cols)
    ax.set_yticks(y); ax.set_yticklabels([n for n, _, _ in items], fontsize=9); ax.invert_yaxis(); ax.axvline(0, color="k")
    for i, c in enumerate(chg): ax.text(c + (1 if c >= 0 else -1), i, f"{c:+.1f}%", va="center", ha="left" if c >= 0 else "right", fontsize=8)
    ax.set_xlabel("Generalist-L 대비 Specialist-L의 오차 변화율 % (오른쪽 = 더 나빠짐, 왼쪽 = 좋아짐; 전부 낮을수록 좋은 지표)")
    ax.set_xlim(-70, 60)
    ax.set_title("논문 Table 1에서 계산 (일). J&F: Ref-DAVIS 76.4->75.8, MeViS 70.0->69.0 (높을수록 좋음, 소폭 하락); EMDB 3D: Generalist 결과 없음(~)", fontsize=9)
    fig.tight_layout(); save(fig, "04_diag_joint_vs_spec.png")


def grad_conflict():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    for ax, (g1, g2, ttl) in zip(axs, [((1.0, 0.2), (0.8, 0.6), "두 task의 기울기가 비슷한 방향 (도움)"), ((1.0, 0.2), (-0.7, 0.7), "서로 다른 방향 (간섭)")]):
        g1 = np.array(g1); g2 = np.array(g2); s = g1 + g2
        cos = g1 @ g2 / (np.linalg.norm(g1) * np.linalg.norm(g2))
        for v, c, n in [(g1, "#1f77b4", "task A"), (g2, "#d62728", "task B"), (s, "k", "합")]:
            ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=2)); ax.text(v[0], v[1], n, color=c, fontsize=9)
        ax.set_xlim(-1.2, 2); ax.set_ylim(-0.3, 1.5); ax.set_aspect("equal"); ax.grid(alpha=.3)
        ax.set_title(f"{ttl}\ncos = {cos:.2f}, |합|={np.linalg.norm(s):.2f} (|A|={np.linalg.norm(g1):.2f}, |B|={np.linalg.norm(g2):.2f})", fontsize=9)
    fig.suptitle("공유 가중치를 한 번의 갱신으로 함께 움직일 때 (일: 장난감 2차원 기울기, 실제 기울기 아님)", fontsize=11, fontweight="bold")
    fig.tight_layout(); save(fig, "04_diag_grad_conflict.png")


def cost():
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.2))
    axs[0].bar(["SAM\n(슬라이드)", "Wan 2.1\n(14B)"], [1.1, 14], color=["#1f77b4", "#d62728"])
    for i, v in enumerate([1.1, 14]): axs[0].text(i, v + 0.3, f"{v}B", ha="center")
    axs[0].set_title("파라미터 수 비교 (p.26): 14/1.1 = 12.7배", fontsize=10)
    axs[1].bar(["1.3B\nfeed-fwd", "14B\nfeed-fwd"], [5.92, 10.03], color=["#2ca02c", "#2ca02c"])
    axs[1].bar(["1.3B\nfeed-fwd", "14B\nfeed-fwd"], [0.96, 5.11], color=["#145214", "#145214"])
    for i, (a, b) in enumerate([(5.92, 0.96), (10.03, 5.11)]): axs[1].text(i, a + 0.2, f"전체 {a}s\n(DiT {b}s)", ha="center", fontsize=8)
    axs[1].set_title("논문 4.2절: 단일 v6e TPU, 81프레임 480x832 (진한 부분 = DiT)", fontsize=9)
    axs[2].bar(["14B DiT 1회\n(측정)", "50 step DiT\n(5.11x50, 추정)"], [5.11, 255.5], color=["#2ca02c", "#d62728"])
    for i, v in enumerate([5.11, 255.5]): axs[2].text(i, v + 5, f"{v:.1f} s", ha="center")
    axs[2].set_title("1-step 덕분에 절약되는 양 (일: 단순 곱, CFG 등 무시)", fontsize=9)
    fig.tight_layout(); save(fig, "04_diag_cost.png")


def frames_math():
    fig, ax = new(12, 4.6)
    txt(ax, 6, 4.3, "슬라이드 수치의 산수 모음 (일: 직접 계산)", 12, bold=True)
    lines = ["24 FPS x 8 s = 192 프레임 (Veo 3 출력).   GenCeption 입력: 81 프레임 / 24 FPS = 3.375 s",
             "잠재 시간 길이: (81-1)/4+1 = 21.   공간: 480/8 = 60, 832/8 = 104.   패치 1x2x2 -> 30 x 52",
             "토큰 수: 21 x 30 x 52 = 32,760.   학습 토큰: 81 (프레임당 1개)",
             "합성 데이터: 800 x 200 = 160,000 (인물, 동작) 조합 중 7,500개 영상 사용 (4.7%)",
             "7,500 영상 x 120 프레임 = 0.9M 프레임 (p.21 표).   8.08K 영상 -> 1.23M 프레임 = 152 프레임/영상",
             "200M / 1.23M = 163배, 600M / 1.23M = 488배 (논문 요약은 '7x~500x'라고 쓰나 7x의 기준은 확인 불가)"]
    for i, l in enumerate(lines): txt(ax, 0.3, 3.6 - i * 0.6, l, 10.5, ha="left")
    save(fig, "04_diag_arith.png")


if __name__ == "__main__":
    for f in [passk, maze_results, veo_quant, depth_encoding, normal_rgb, loss_toy, backbone_bars, data_eff, joint_vs_spec, grad_conflict, cost, frames_math]:
        f()
