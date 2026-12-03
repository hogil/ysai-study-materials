#!/usr/bin/env python
"""Ch11 diagrams, part C: numeric toys (joint attention + KV cache, flow step count, mask mismatch, token cost, lineage, decoding)."""
import numpy as np
from v4_ch11_lib import *


def softmax(x, mask):
    x = np.where(mask, x, -1e9)
    e = np.exp(x - x.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)


@register("11_diag_joint_attention_toy")
def joint_attention_toy():
    setup()
    # tokens: P1 P2 P3 (VLM prefix, block 1), S (state, block 2), A1 A2 (actions, block 3). Q/K/V already projected (head dim 2).
    names = ["P1", "P2", "P3", "S", "A1", "A2"]
    blk = [0, 0, 0, 1, 2, 2]
    Q = np.array([[1, 0], [0, 1], [1, 1], [1, -1], [1, 0.5], [0.5, 1]], float)
    K = np.array([[1, 0], [0, 1], [1, 1], [1, 0], [0.5, 0.5], [0, 1]], float)
    V = np.array([[1, 0], [0, 2], [2, 2], [1, 1], [0.5, 0], [0, 0.5]], float)
    M = np.array([[blk[j] <= blk[i] for j in range(6)] for i in range(6)])
    S = Q @ K.T / np.sqrt(2)
    W = softmax(S, M)
    O = W @ V
    # second denoising step: action tokens' Q,K,V change (new noisy action); prefix rows must not change
    Q2, K2, V2 = Q.copy(), K.copy(), V.copy()
    Q2[4:] = [[0.2, 0.9], [0.9, 0.1]]; K2[4:] = [[0.1, 0.8], [0.7, 0.2]]; V2[4:] = [[1.5, 0.5], [0.2, 1.0]]
    W2 = softmax(Q2 @ K2.T / np.sqrt(2), M); O2 = W2 @ V2
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 5.0), gridspec_kw={"width_ratios": [1, 1.1, 1.2]})
    ax = axs[0]; ax.imshow(M, cmap="Greens", vmin=0, vmax=1.4)
    ax.set_xticks(range(6)); ax.set_yticks(range(6)); ax.set_xticklabels(names); ax.set_yticklabels(names)
    ax.set_title("mask (행=읽는 토큰, 열=읽히는 토큰)\n블록1 P / 블록2 S / 블록3 A", fontsize=10)
    for i in range(6):
        for j in range(6):
            ax.text(j, i, "1" if M[i, j] else "0", ha="center", va="center", fontsize=9)
    ax = axs[1]; ax.imshow(W, cmap="Blues", vmin=0, vmax=1)
    ax.set_xticks(range(6)); ax.set_yticks(range(6)); ax.set_xticklabels(names); ax.set_yticklabels(names)
    ax.set_title("step 1: attention 가중치 softmax(QK^T/√2 + mask)", fontsize=10)
    for i in range(6):
        for j in range(6):
            ax.text(j, i, f"{W[i, j]:.2f}", ha="center", va="center", fontsize=8.5)
    ax = axs[2]; ax.axis("off")
    rows = [["토큰", "step 1 출력", "step 2 출력(행동 입력만 바뀜)"]]
    for i in range(6):
        rows.append([names[i], f"({O[i,0]:.3f}, {O[i,1]:.3f})", f"({O2[i,0]:.3f}, {O2[i,1]:.3f})"])
    tb = ax.table(cellText=rows, loc="center", cellLoc="center"); tb.auto_set_font_size(False); tb.set_fontsize(9); tb.scale(1.0, 1.5)
    for i in range(1, 4):
        for j in range(3):
            tb[(i, j)].set_facecolor("#dcebf7")
    for i in (5, 6):
        for j in range(3):
            tb[(i, j)].set_facecolor("#fbd9d7")
    ax.set_title("P, S 행은 두 step에서 같다 -> K/V 캐시 가능\n(A 행만 바뀜)", fontsize=10)
    fig.suptitle("토이 (일): pi0식 blockwise mask 에서 공동 attention (Q/K/V 는 이미 각자의 가중치로 투영된 값이라 가정)", fontsize=10.5, y=1.06)
    save(fig, "11_diag_joint_attention_toy")
    print("joint toy same prefix rows:", np.allclose(O[:4], O2[:4]), "A rows differ:", not np.allclose(O[4:], O2[4:]))
    print("W A1:", W[4].round(3).tolist(), "A2:", W[5].round(3).tolist(), "O:", O.round(3).tolist())


@register("11_diag_flow_steps")
def flow_steps():
    setup()
    rng = np.random.default_rng(11)

    def v(x, t):
        return (np.tanh(t * x / (1 - t) ** 2) - x) / (1 - t)
    x0 = rng.normal(size=4000)
    fig, axs = plt.subplots(1, 5, figsize=(16, 3.6), sharey=True)
    stats = []
    for ax, n in zip(axs, [1, 2, 3, 5, 10]):
        x = x0.copy(); ts = np.linspace(0, 1, n + 1)
        for i in range(n):
            d = ts[i + 1] - ts[i]
            x = x + d * v(x, ts[i]) if ts[i] < 0.999 else x
        ax.hist(x, bins=40, range=(-2, 2), color="#59a14f")
        near = float((np.abs(np.abs(x) - 1) < 0.15).mean()); mid = float((np.abs(x) < 0.5).mean())
        ax.set_title(f"{n} step\n+-1 근처 {near*100:.0f}%, 0 근처 {mid*100:.0f}%", fontsize=9.5)
        stats.append((n, near, mid, float(x.mean()), float(x.std())))
    fig.suptitle("토이 (일): 같은 속도장으로 Euler step 수만 바꾸기 - 1 step 은 두 모드의 평균(0)으로 무너진다", fontsize=10.5, y=1.08)
    save(fig, "11_diag_flow_steps")
    print("flow steps stats", stats)


@register("11_diag_mask_mismatch")
def mask_mismatch():
    setup()
    keys = {"f0": (np.array([1., 0.]), np.array([1., 0.])), "f1": (np.array([0., 1.]), np.array([0., 2.])), "f2": (np.array([1., 1.]), np.array([2., 2.]))}
    q = np.array([1., 1.])

    def read(names):
        K = np.array([keys[n][0] for n in names]); V = np.array([keys[n][1] for n in names])
        s = K @ q / np.sqrt(2); w = np.exp(s - s.max()); w /= w.sum()
        return w, w @ V
    w_all, o_all = read(["f0", "f1", "f2"]); w_one, o_one = read(["f0"])
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.2))
    ax = axs[0]; ax.axis("off")
    rows = [["상황", "읽는 키", "가중치", "출력"],
            ["학습(누출)", "f0, f1, f2", ", ".join(f"{x:.2f}" for x in w_all), f"({o_all[0]:.2f}, {o_all[1]:.2f})"],
            ["추론", "f0 뿐", "1.00", f"({o_one[0]:.2f}, {o_one[1]:.2f})"],
            ["Fast-WAM 학습", "f0 뿐", "1.00", f"({o_one[0]:.2f}, {o_one[1]:.2f})"]]
    tb = ax.table(cellText=rows, loc="center", cellLoc="center"); tb.auto_set_font_size(False); tb.set_fontsize(9); tb.scale(1, 1.8)
    ax.set_title("토이 (일): 행동 query q=(1,1) 이 읽는 값", fontsize=10.5)
    ax = axs[1]
    ax.bar(["학습(누출)", "추론", "Fast-WAM 학습"], [np.linalg.norm(o_all - o_one), 0.0, 0.0], color=["#d62728", "#999", "#2ca02c"])
    ax.set_ylabel("추론 출력과의 거리"); ax.set_title(f"학습 때 미래 영상을 읽었다면 추론 입력과 {np.linalg.norm(o_all-o_one):.2f} 만큼 어긋난다", fontsize=10)
    save(fig, "11_diag_mask_mismatch")
    print("mismatch", w_all.round(3).tolist(), o_all.round(3).tolist(), o_one.tolist(), np.linalg.norm(o_all - o_one))


@register("11_diag_token_cost")
def token_cost():
    setup()
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
    N = 192; fut = 8 * N; act = 32
    idm_video = 10 * (N + fut); fast_video = N
    ax = axs[0]
    ax.bar(["영상 rollout 후 행동\n(IDM형)", "Fast-WAM"], [idm_video, fast_video], color=["#cab2d6", "#9ecae1"])
    for i, v in enumerate([idm_video, fast_video]): ax.text(i, v * 1.02, f"{v:,}", ha="center", fontsize=9)
    ax.set_title(f"비디오 DiT 를 지나는 토큰 수\n(프레임당 {N} 토큰, 8 프레임, 10 step 가정: {idm_video/fast_video:.0f} 배)", fontsize=9.5); ax.set_ylabel("토큰 x 패스 횟수")
    ax = axs[1]
    ax.bar(["IDM형", "Fast-WAM"], [810, 190], color=["#cab2d6", "#9ecae1"])
    for i, v in enumerate([810, 190]): ax.text(i, v + 15, f"{v} ms", ha="center", fontsize=9)
    ax.set_title(f"실측 지연 (논문 Fig. 4): {810/190:.2f} 배\n토큰 수 비 {idm_video/fast_video:.0f} 배보다 훨씬 작다", fontsize=9.5)
    ax = axs[2]
    ax.bar(["OpenVLA\n7 토큰", "OpenVLA식\n700 토큰", "FAST\n53 토큰"], [7, 700, 53], color=["#fb9a99", "#e31a1c", "#fdbf6f"])
    for i, v in enumerate([7, 700, 53]): ax.text(i, v + 12, str(v), ha="center", fontsize=9)
    ax.set_title("순차 디코딩해야 하는 토큰 수\n(14차원 50 Hz 1 초 chunk 와 7D 1 개 행동)", fontsize=9.5)
    fig.suptitle("토이 (일): 토큰 수(계산량 근사)와 실측 지연은 비례하지 않는다 - VAE, T5, 행동 10 step 같은 고정 비용 때문 (추정)", fontsize=10.5, y=1.08)
    save(fig, "11_diag_token_cost")
    print("token cost", idm_video, fast_video, idm_video / fast_video)


@register("11_diag_family_tree")
def family_tree():
    fig, ax = new(15, 7); ax.set_xlim(0, 33); ax.set_ylim(0, 14)
    text(ax, 16, 13.4, "이 장의 계보 (arXiv 번호의 연월 기준, 화살표는 '영향/발전')", fs=12.5, bold=True)
    nodes = {
        "ACT/ALOHA\n2304 (chunk)": (1.0, 9.8, C_STATE), "Diffusion Policy\n2303 (확산 행동)": (1.0, 6.8, C_STATE), "OXE 2310\n공개 데이터": (1.0, 3.8, "#eeeeee"),
        "RT-2\n2307 (행동=토큰)": (8.0, 11.0, C_TXT), "OpenVLA\n2406": (14.5, 11.0, C_TXT), "pi0\n2410 (flow expert)": (14.5, 7.2, C_IMG),
        "FAST\n2501 (압축 토큰)": (21.5, 11.0, C_TXT), "pi0.5\n2504": (21.5, 7.2, C_IMG),
        "LingBot-VA\n2601 (AR 월드)": (14.5, 3.0, C_VID), "Fast-WAM\n2603 (추론은 행동만)": (21.5, 3.0, C_VID), "ImageWAM\n2606 (이미지 편집)": (27.0, 3.0, C_VID),
    }
    for k, (x, y, c) in nodes.items():
        box(ax, x, y, 5.0, 2.0, k, fc=c, fs=8.8)
    def mid(k, side): x, y, _ = nodes[k]; return {"r": (x + 5.0, y + 1.0), "l": (x, y + 1.0), "t": (x + 2.5, y + 2.0), "b": (x + 2.5, y)}[side]
    E = [("RT-2\n2307 (행동=토큰)", "r", "OpenVLA\n2406", "l"), ("OpenVLA\n2406", "r", "FAST\n2501 (압축 토큰)", "l"),
         ("ACT/ALOHA\n2304 (chunk)", "r", "pi0\n2410 (flow expert)", "l"), ("Diffusion Policy\n2303 (확산 행동)", "r", "pi0\n2410 (flow expert)", "l"),
         ("pi0\n2410 (flow expert)", "r", "pi0.5\n2504", "l"), ("pi0\n2410 (flow expert)", "b", "LingBot-VA\n2601 (AR 월드)", "t"),
         ("LingBot-VA\n2601 (AR 월드)", "r", "Fast-WAM\n2603 (추론은 행동만)", "l"), ("Fast-WAM\n2603 (추론은 행동만)", "r", "ImageWAM\n2606 (이미지 편집)", "l"),
         ("OXE 2310\n공개 데이터", "r", "OpenVLA\n2406", "b")]
    for a, sa, b, sb in E:
        arrow(ax, mid(a, sa), mid(b, sb), lw=1.3, color="#666", rad=0.1)
    text(ax, 14.5, 0.7, "VLA(토큰) -> VLA(연속 flow) -> WAM(영상 포함) -> Fast-WAM(영상은 학습만) -> ImageWAM(영상 대신 이미지). (일: 직접 그린 도식, 화살표는 필자의 구성)", fs=9, color="#444")
    save(fig, "11_diag_family_tree")


@register("11_diag_decode_toy")
def decode_toy():
    setup()
    fig, axs = plt.subplots(1, 3, figsize=(14.5, 4.2))
    bins = np.arange(256)
    # unimodal prediction around bin 180
    p1 = np.exp(-0.5 * ((bins - 180) / 3.0) ** 2); p1 /= p1.sum()
    # bimodal prediction (left/right obstacle) bins 60 and 196
    p2 = 0.5 * np.exp(-0.5 * ((bins - 60) / 3.0) ** 2) + 0.5 * np.exp(-0.5 * ((bins - 196) / 3.0) ** 2); p2 /= p2.sum()
    for ax, p, t in [(axs[0], p1, "분포가 한 봉우리: 구간 180 중심"), (axs[1], p2, "분포가 두 봉우리 (왼쪽/오른쪽 시연)")]:
        ax.bar(bins, p, width=1.0, color="#fb9a99"); ax.set_title(t, fontsize=10); ax.set_xlabel("bin 번호 (0-255)"); ax.set_ylabel("모델의 softmax 확률")
    ax = axs[1]; mean_bin = (bins * p2).sum()
    ax.axvline(mean_bin, color="#2ca02c", ls="--"); ax.text(mean_bin + 3, p2.max() * 0.8, f"기대값 {mean_bin:.0f}\n(회귀면 여기 = 장애물)", color="#2ca02c", fontsize=8.5)
    rng = np.random.default_rng(5); draw = rng.choice(bins, size=2000, p=p2)
    axs[2].hist(draw, bins=60, range=(0, 256), color="#59a14f"); axs[2].set_title("샘플링 2000 번: 항상 60 근처 또는 196 근처", fontsize=10); axs[2].set_xlabel("뽑은 bin 번호")
    near_mid = float(((draw > 90) & (draw < 165)).mean())
    fig.suptitle(f"토이 (일): 행동 토큰은 분류라서 다봉 분포를 그대로 표현한다 (가운데 구간을 뽑은 비율 {near_mid*100:.1f}%)", fontsize=10.5)
    save(fig, "11_diag_decode_toy")
    print("decode toy mean bin", mean_bin, "near mid", near_mid)
