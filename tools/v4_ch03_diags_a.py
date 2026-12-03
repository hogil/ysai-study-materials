#!/usr/bin/env python
"""Chapter 03 self-made diagrams, part A (video as data, latent compression, attention patterns, DiT block, sequences).
Usage: python -P tools/v4_ch03_diags_a.py   -> figures/03_diag_*.png (existing files kept; CH03_FORCE=1 rewrites OUR files)
All numbers are computed here from the stated toy/assumed sizes (5 s, 24 fps, 121 frames, 1280x720, 8x8x4 VAE, 16 ch, patch 2x2)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch03_lib import *  # noqa: E402,F401,F403

F, H, W = 121, 720, 1280
PIX = F * H * W * 3
LAT_T, LAT_H, LAT_W, C = 1 + (F - 1) // 4, H // 8, W // 8, 16
LAT = LAT_T * LAT_H * LAT_W * C
TOK = LAT_T * (LAT_H // 2) * (LAT_W // 2)


def d_video_tensor():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.15, 1]})
    ax = axs[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.set_title("비디오 = 프레임을 시간 순서로 쌓은 4차원 배열 (F x H x W x 3)", fontsize=10)
    for i in range(6):
        x = 0.6 + i * 0.9
        ax.add_patch(Rectangle((x, 1.8 + i * 0.12), 2.2, 1.6, fc="#f2f2f2", ec=DARK))
        ax.add_patch(Rectangle((x + 0.2 + 0.1 * i, 2.1 + i * 0.12), 0.5, 0.5, fc=ORANGE, ec="none"))
    ax.text(1.4, 1.3, "프레임 1", fontsize=8)
    ax.text(5.1, 1.3, "프레임 F", fontsize=8)
    arrow(ax, 0.6, 0.8, 7.6, 0.8)
    ax.text(4.0, 0.35, "시간 t (30 fps면 1초에 30장)", ha="center", fontsize=9)
    ax.text(8.6, 3.4, "한 프레임:\nH x W 픽셀,\n픽셀마다 R,G,B 3값", fontsize=9, va="center")
    ax.text(0.2, 5.3, "이미지 1장 (1280x720): 2,764,800 값\n비디오 1초 (30장): 82,944,000 값\n비디오 5초 (121장): " + f"{PIX:,}" + " 값", fontsize=9.5, va="top")
    ax = axs[1]
    labels = ["이미지 1장", "1초 (30프레임)", "5초 (121프레임)"]
    vals = [1280 * 720 * 3, 30 * 1280 * 720 * 3, PIX]
    ax.barh(labels, vals, color=[BLUE, YELLOW, RED])
    ax.set_xscale("log")
    ax.set_xlabel("픽셀 값 개수 (로그 눈금)")
    for i, v in enumerate(vals):
        ax.text(v * 1.15, i, f"{v:,}", va="center", fontsize=8.5)
    ax.set_xlim(1e6, 4e9)
    ax.invert_yaxis()
    ax.set_title("같은 해상도에서 길이만 늘려도 값이 급증 (일: 직접 계산)", fontsize=10)
    save(fig, "03_diag_video_tensor")


def d_pipeline_shapes():
    fig, ax = canvas(13, 4.3, (0, 13), (0, 4.3))
    items = [
        ("픽셀 비디오", "[121, 720, 1280, 3]", f"{PIX:,} 값", GRAY),
        ("3D VAE 인코더\n(공간 8x, 시간 4x)", "[31, 90, 160, 16]", f"{LAT:,} 값 (46.8배 작음)", BLUE),
        ("패치화 (2x2)", "[31x45x80 = 111,600, D]", "토큰 111,600개", YELLOW),
        ("DiT 블록 x N\n(3D self-attn + 텍스트 + MLP)", "[111,600, D] 유지", "시간 t는 AdaLN으로", GREEN),
        ("언패치화 + VAE 디코더", "[31,90,160,16] -> 픽셀", "속도 v를 적분해 얻은 latent", PURPLE),
    ]
    w = 2.3
    for i, (t, s, n, c) in enumerate(items):
        x = 0.2 + i * 2.55
        box(ax, x, 1.5, w, 1.7, t, fc=c, fs=9, bold=True)
        ax.text(x + w / 2, 1.1, s, ha="center", fontsize=8, color="#7a1f1f")
        ax.text(x + w / 2, 0.65, n, ha="center", fontsize=8)
        if i < len(items) - 1:
            arrow(ax, x + w, 2.35, x + 2.55, 2.35)
    ax.text(6.5, 4.0, "5초, 24fps, 720p 비디오가 DiT에 들어가기까지의 모양 변화 (일: 직접 계산, 슬라이드 p19-p20의 8x/4x/16ch, N~10^5와 일치)", ha="center", fontsize=10)
    ax.text(6.5, 3.6, "프레임 수 121 = 1 + 4x30 이라서 latent 프레임은 1 + 120/4 = 31", ha="center", fontsize=9, color="#555")
    save(fig, "03_diag_pipeline_shapes")


def d_vae_groups():
    fig, axs = plt.subplots(2, 1, figsize=(12.5, 5.6))
    ax = axs[0]
    ax.set_xlim(0, 33)
    ax.set_ylim(0, 3)
    ax.axis("off")
    ax.set_title("3D causal VAE: 첫 프레임은 혼자, 이후 4프레임씩 한 묶음 (33프레임 -> latent 9개; 121프레임이면 31개)", fontsize=10)
    for i in range(33):
        g = 0 if i == 0 else 1 + (i - 1) // 4
        col = [BLUE, YELLOW, GREEN][g % 3] if g else RED
        ax.add_patch(Rectangle((i + 0.05, 1.5), 0.9, 1.0, fc=col, ec=DARK, lw=0.5))
        ax.text(i + 0.5, 2.0, str(i + 1), ha="center", va="center", fontsize=6)
    ax.text(0.2, 0.95, "프레임 1 (혼자) -> z1", fontsize=8, color="#7a1f1f")
    ax.text(0.2, 0.45, "프레임 2-5 -> z2 | 6-9 -> z3 | 10-13 -> z4 ...   (슬라이드 p19의 9칸 예시와 같은 규칙)", fontsize=8)
    ax = axs[1]
    ax.set_xlim(0, 33)
    ax.set_ylim(0, 3)
    ax.axis("off")
    ax.set_title("비교: 프레임별 2D VAE는 시간 중복을 그대로 둔다 (프레임 33장 -> latent 33개)", fontsize=10)
    for i in range(33):
        ax.add_patch(Rectangle((i + 0.05, 1.5), 0.9, 1.0, fc=GRAY, ec=DARK, lw=0.5))
    ax.text(0.2, 0.9, "latent 33개 vs 3D VAE의 9개: 토큰 3.7배, full attention 비용은 제곱 (33/9)^2 = 13.4배", fontsize=9)
    ax.text(0.2, 0.35, "(일: 직접 계산)", fontsize=8, color="#555")
    save(fig, "03_diag_vae_groups")


def grid_panel(ax, T, S, qpos, mode, title):
    ax.set_xlim(0, S)
    ax.set_ylim(0, T)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=9)
    qt, qs = qpos
    for t in range(T):
        for s in range(S):
            on = False
            if mode == "spatial":
                on = t == qt
            elif mode == "temporal":
                on = s == qs
            elif mode == "fact":
                on = (t == qt) or (s == qs)
            elif mode == "full":
                on = True
            fc = "#1f4e79" if (t, s) == qpos else (BLUE if on else "#f5f5f5")
            ax.add_patch(Rectangle((s + 0.04, T - 1 - t + 0.04), 0.92, 0.92, fc=fc, ec="#888", lw=0.8))
    ax.text(-0.2, T - 0.5, "t=0", fontsize=7, ha="right", va="center")
    ax.text(-0.2, 0.5, f"t={T-1}", fontsize=7, ha="right", va="center")


def d_attn_patterns():
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.9))
    T, S, q = 3, 4, (1, 2)
    grid_panel(axs[0], T, S, q, "spatial", "공간 attention만\n(같은 프레임 안: 4칸)")
    grid_panel(axs[1], T, S, q, "temporal", "시간 attention만\n(같은 위치, 모든 프레임: 3칸)")
    grid_panel(axs[2], T, S, q, "fact", "factorized = 공간 + 시간\n(십자: 4+3-1 = 6칸)")
    grid_panel(axs[3], T, S, q, "full", "full 3D attention\n(전부: 12칸)")
    ax = axs[2]
    ax.add_patch(Rectangle((0.04, 2.04), 0.92, 0.92, fc="none", ec=RED, lw=2.5))
    ax.text(0.5, 3.15, "H", color="#b02020", fontsize=10, ha="center", fontweight="bold")
    fig.suptitle("q(진한 칸)가 한 층에서 직접 볼 수 있는 토큰. 빨간 H = 이전 프레임에서 머리가 있던 곳(대각선): factorized는 못 보고 full 3D는 본다 (일)", fontsize=10)
    save(fig, "03_diag_attn_patterns")


def d_attn_cost():
    S = 3600
    Ts = np.array([1, 4, 8, 16, 31, 61, 121])
    full = (Ts * S) ** 2.0
    fact = Ts * S ** 2.0 + S * Ts ** 2.0
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.3))
    ax = axs[0]
    ax.plot(Ts, full, "o-", color="#b02020", label="full 3D  (TS)^2")
    ax.plot(Ts, fact, "s-", color="#1f4e79", label="factorized  TS^2 + ST^2")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("latent 프레임 수 T (S=3,600 고정)")
    ax.set_ylabel("attention 점수 쌍의 개수")
    ax.axvline(31, color="#999", ls="--")
    ax.text(31, full[0], " T=31", fontsize=8)
    ax.axvline(121, color="#999", ls=":")
    ax.text(121, full[0], "T=121 (2D VAE) ", fontsize=8, ha="right")
    ax.legend()
    ax.set_title("프레임이 늘수록 full은 제곱, factorized는 거의 선형 (일: 직접 계산)", fontsize=9.5)
    ax = axs[1]
    names = ["T=31\nfactorized", "T=31\nfull 3D", "T=121 full 3D\n(프레임별 2D VAE)"]
    vals = [31 * S ** 2 + S * 31 ** 2, (31 * S) ** 2, (121 * S) ** 2]
    ax.bar(names, [v / 1e9 for v in vals], color=[BLUE, RED, "#8b0000"])
    for i, v in enumerate(vals):
        ax.text(i, v / 1e9 + 2, f"{v:.3e}\n(bf16, head 1개: {v*2/1e9:.1f} GB)", ha="center", fontsize=8)
    ax.set_ylabel("점수 쌍 (10^9)")
    ax.set_ylim(0, 230)
    ax.set_title("full 3D / factorized = 30.7배,  2D VAE(T=121)는 full 3D의 15.2배", fontsize=9.5)
    save(fig, "03_diag_attn_cost")


def d_dit_block():
    fig, ax = canvas(12.5, 8.2, (0, 12.5), (0, 8.2))
    ax.text(6.2, 7.95, "Wan 2.1형 비디오 DiT 한 블록: 텐서 모양 추적 (5초 720p 예, D는 모델 폭; 일: 직접 정리 + 논문 Fig.10 구조)", ha="center", fontsize=10)
    box(ax, 4.0, 0.2, 4.4, 0.8, "입력 토큰 x : [111,600, D]  (영상 토큰 V)", fc=YELLOW, fs=9)
    box(ax, 8.9, 0.2, 3.4, 0.8, "텍스트 토큰 : [512, D]\n(umT5 출력 -> 투영)", fc=BLUE, fs=8)
    box(ax, 0.2, 0.2, 3.4, 0.8, "시간 t -> 임베딩 -> SiLU+Linear\n-> 변조값 6개 (γ,β,α x 2)", fc=ORANGE, fs=8)
    ys = [1.6, 2.9, 4.2, 5.5]
    labels = [
        ("LayerNorm + (scale, shift) 변조 (AdaLN)", "[111,600, D] 모양 유지"),
        ("3D self-attention (영상 토큰끼리 전부, 3D RoPE)", "점수 111,600 x 111,600, Flash attention"),
        ("LayerNorm -> cross-attention (query=영상, key/value=텍스트)", "점수 111,600 x 512: 텍스트가 영상에 주입됨"),
        ("LayerNorm + 변조 -> FFN(MLP) -> gate(α) -> 잔차 합", "[111,600, D] -> [111,600, 4D] -> [111,600, D]"),
    ]
    for (t, s), y in zip(labels, ys):
        box(ax, 3.9, y, 5.0, 0.95, t, fc=GREEN if "self" in t else (BLUE if "cross" in t else GRAY), fs=8.5, bold=True)
        ax.text(9.1, y + (0.78 if "cross" in t else 0.47), s, fontsize=8, va="center", color="#7a1f1f")
    arrow(ax, 6.2, 1.0, 6.2, 1.6)
    arrow(ax, 6.2, 2.55, 6.2, 2.9)
    arrow(ax, 6.2, 3.85, 6.2, 4.2)
    arrow(ax, 6.2, 5.15, 6.2, 5.5)
    arrow(ax, 12.3, 0.6, 12.3, 4.45, color="#4a7ebb", style="-")
    arrow(ax, 12.3, 4.45, 8.9, 4.45, color="#4a7ebb")
    arrow(ax, 1.9, 1.0, 1.9, 6.0, color="#d2691e", ls="--")
    ax.text(0.2, 6.15, "t는 모든 블록의 AdaLN으로", fontsize=8, color="#d2691e")
    box(ax, 3.9, 6.8, 5.0, 0.8, "출력: [111,600, D] -> 선형 -> 언패치화 -> 속도 v [31,90,160,16]", fc=PURPLE, fs=8.5)
    arrow(ax, 6.2, 6.45, 6.2, 6.8)
    ax.text(0.2, 7.5, "x N 반복", fontsize=9, color="#555")
    save(fig, "03_diag_dit_block")


def d_conditioning_masks():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.9))
    labs = ["T", "T", "V", "V", "V", "V", "V"]
    M1 = np.zeros((7, 7))
    M1[2:, 2:] = 1
    M1[2:, :2] = 1
    axs[0].imshow(M1, cmap="Blues", vmin=0, vmax=1.4)
    axs[0].set_title("cross-attention형 (Wan 2.1)\n영상 query만 텍스트를 본다. 텍스트는 영상 정보를 받지 않음", fontsize=9)
    M2 = np.ones((7, 7))
    axs[1].imshow(M2, cmap="Blues", vmin=0, vmax=1.4)
    axs[1].set_title("in-context형 (MMDiT, HunyuanVideo single-stream)\n한 시퀀스 전체가 서로를 봄: 텍스트도 영상 정보를 받음", fontsize=9)
    for ax in axs:
        ax.set_xticks(range(7))
        ax.set_yticks(range(7))
        ax.set_xticklabels(labs, fontsize=8)
        ax.set_yticklabels(labs, fontsize=8)
        ax.axhline(1.5, color=RED, lw=1)
        ax.axvline(1.5, color=RED, lw=1)
        ax.set_xlabel("key / value (보이는 대상)", fontsize=8)
        ax.set_ylabel("query (보는 쪽)", fontsize=8)
    fig.suptitle("누가 누구를 보나 (T=텍스트 토큰 2개, V=영상 토큰 5개의 장난감 예, 진한 칸 = 볼 수 있음; 일: 직접 그린 도식)", fontsize=10)
    save(fig, "03_diag_cond_masks")


def d_sequence_layouts():
    fig, ax = canvas(13, 4.6, (0, 13), (0, 4.6))
    ax.text(6.5, 4.3, "in-context로 modality를 덧붙이는 토큰 줄 (슬라이드 p21의 확장 그림; 일)", ha="center", fontsize=10)
    rows = [
        ("T2V", ["T", "T", "T", "V", "V", "V", "V", "V", "V"]),
        ("I2V (첫 프레임 이미지 토큰 덧붙임)", ["T", "T", "T", "I", "V", "V", "V", "V", "V", "V"]),
        ("T2V + action (월드 모델형)", ["T", "T", "I", "A", "A", "V", "V", "V", "V"]),
    ]
    col = {"T": BLUE, "V": GRAY, "I": ORANGE, "A": "#e6a0c4"}
    for r, (name, seq) in enumerate(rows):
        y = 3.1 - r * 1.15
        ax.text(0.1, y + 0.35, name, fontsize=9, va="center")
        for i, s in enumerate(seq):
            box(ax, 4.2 + i * 0.85, y, 0.78, 0.7, s, fc=col[s], fs=9, bold=True)
    ax.text(6.5, 0.15, "T=텍스트  I=이미지  V=생성할 비디오 latent 토큰  A=action : 새 modality는 토큰을 덧붙이기만 하면 됨 (슬라이드: including ones you did not plan for)", ha="center", fontsize=8.5)
    save(fig, "03_diag_seq_layouts")


if __name__ == "__main__":
    for fn in (d_video_tensor, d_pipeline_shapes, d_vae_groups, d_attn_patterns, d_attn_cost, d_dit_block, d_conditioning_masks, d_sequence_layouts):
        fn()
