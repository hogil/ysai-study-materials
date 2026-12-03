#!/usr/bin/env python
"""Chapter 13 diagrams, part B (MosaicMem internals, results). Run: python -P tools/v4_ch13_diags_b.py"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch13_lib import *
import numpy as np


def token_layout():
    W, H = 12.6, 6.2
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) MosaicMem의 DiT 입력 토큰 나열과 '누가 누구를 보는가'", W, H)
    # sequence
    x = 0.6
    parts = [("깨끗한 latent\n(첫 프레임 등)", GREEN, 2.6), ("Mosaic 메모리 패치\n(워핑 후 flatten)", PINK, 3.6), ("noisy latent\n(지금 생성할 청크)", GRAY, 3.6)]
    xs = []
    for t, c, w in parts:
        box(ax, x, 4.3, w, 1.0, t, c, fs=9.5)
        xs.append((x, w))
        x += w + 0.1
    txt(ax, 0.6, 5.65, "토큰 나열(self-attention의 입력, 한 줄)", fs=10, ha="left", bold=True)
    box(ax, 0.6, 3.35, 5.4, 0.55, "텍스트 프롬프트: cross-attention으로만 들어감 (줄에 끼지 않음)", ORANGE, fs=9)
    box(ax, 6.2, 3.35, 3.2, 0.55, "카메라 정보: PRoPE로 self-attn에", PURPLE, fs=9)
    # attention matrix 3x3
    names = ["깨끗", "메모리", "noisy"]
    ox, oy, cs = 7.6, 0.15, 0.75
    txt(ax, ox + 1.1, 3.05, "self-attention 가시성 (행=질의 Q, 열=키 K)", fs=9.5, bold=True)
    for i in range(3):
        for j in range(3):
            c = "#a8d5a2" if True else GRAY
            ax.add_patch(Rectangle((ox + j * cs, oy + (2 - i) * cs), cs, cs, fc=c, ec=DARK))
        txt(ax, ox - 0.45, oy + (2 - i) * cs + cs / 2, names[i], fs=8.5)
        txt(ax, ox + i * cs + cs / 2, oy + 3 * cs + 0.2, names[i], fs=8.5)
    txt(ax, 2.2, 1.5, "가정: 마스크 없이 전부 서로 본다 (full self-attention)\n"
        "논문은 '메모리 패치를 context로 DiT에 준다'고만 서술 (마스크 구조는 확인 불가)\n"
        "손실(loss)은 noisy latent 쪽에서만 계산되는 것이 일반적 (추정)\n"
        "-> 메모리 패치는 읽히기만 하고, 새 내용은 noisy 쪽에서 만들어진다", fs=9, ha="center")
    save(fig, "13_diag_token_layout.png")


def warp_rope_vs_latent():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    vals = np.array([[10, 20], [30, 40]], float)
    # source 2x2 grid
    ax = axs[0]
    ax.set_title("소스 latent 격자 (2 x 2) 값", fontsize=10)
    for i in range(2):
        for j in range(2):
            ax.add_patch(Rectangle((j, 1 - i), 1, 1, fc=BLUE, ec=DARK))
            ax.text(j + 0.5, 1 - i + 0.5, f"{vals[i,j]:.0f}\n위치({j},{i})", ha="center", va="center", fontsize=9)
    ax.set_xlim(-0.2, 2.2); ax.set_ylim(-0.2, 2.2); ax.axis("off"); ax.set_aspect("equal")
    # warped rope
    ax = axs[1]
    ax.set_title("Warped RoPE: 값은 그대로, 위치 좌표만 이동\n(소수 좌표 유지)", fontsize=10)
    shift = 0.4
    for i in range(2):
        for j in range(2):
            ax.add_patch(Rectangle((j + shift, 1 - i), 1, 1, fc=GREEN, ec=DARK))
            ax.text(j + shift + 0.5, 1 - i + 0.5, f"{vals[i,j]:.0f}\n위치({j+shift:.1f},{i})", ha="center", va="center", fontsize=9)
    ax.set_xlim(-0.2, 2.6); ax.set_ylim(-0.2, 2.2); ax.axis("off"); ax.set_aspect("equal")
    ax.text(1.3, -0.15, "특징 벡터 불변, RoPE 회전각만 바뀜", ha="center", fontsize=9, color="#a33")
    # warped latent: bilinear to integer grid shifted by 0.4 -> target cell (j) sample at j-0.4
    ax = axs[2]
    ax.set_title("Warped Latent: 값 자체를 정수 격자로 재샘플\n(쌍선형 보간)", fontsize=10)
    for i in range(2):
        for j in range(3):
            xs = j - shift  # source coordinate for target column j
            if xs < 0:
                v = np.nan
            else:
                x0 = int(np.floor(xs)); x1 = min(x0 + 1, 1); a = xs - x0
                v = (1 - a) * vals[i, x0] + a * vals[i, x1]
            fc = PURPLE if not np.isnan(v) else GRAY
            ax.add_patch(Rectangle((j, 1 - i), 1, 1, fc=fc, ec=DARK))
            ax.text(j + 0.5, 1 - i + 0.5, ("없음" if np.isnan(v) else f"{v:.0f}") + f"\n위치({j},{i})", ha="center", va="center", fontsize=9)
    ax.set_xlim(-0.2, 3.2); ax.set_ylim(-0.2, 2.2); ax.axis("off"); ax.set_aspect("equal")
    ax.text(1.5, -0.15, "예: 목표 (1,0) <- 소스 좌표 0.6: 0.4*10 + 0.6*20 = 16 (값이 섞임)", ha="center", fontsize=9, color="#a33")
    fig.suptitle("(일: 직접 계산, 1차원 이동 토이) 두 가지 워핑: 소스 값 [10,20 / 30,40], 목표 뷰에서 +0.4칸 이동", fontsize=11)
    save(fig, "13_diag_warp_rope_vs_latent.png")


def prope_matrix():
    W, H = 12, 5.8
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) PRoPE의 토큰별 변환 D_t: 특징 차원 d를 반으로 나눠 쓴다", W, H)
    ox, oy, s = 0.8, 1.0, 3.4
    ax.add_patch(Rectangle((ox, oy + s / 2), s / 2, s / 2, fc=PURPLE, ec=DARK, lw=1.5))
    ax.add_patch(Rectangle((ox + s / 2, oy), s / 2, s / 2, fc=GREEN, ec=DARK, lw=1.5))
    ax.add_patch(Rectangle((ox, oy), s / 2, s / 2, fc="white", ec=DARK))
    ax.add_patch(Rectangle((ox + s / 2, oy + s / 2), s / 2, s / 2, fc="white", ec=DARK))
    txt(ax, ox + s / 4, oy + 3 * s / 4, "D_proj\n= I(d/8) (x) P\n(카메라 투영\n4x4 블록 반복)", fs=9)
    txt(ax, ox + 3 * s / 4, oy + s / 4, "D_RoPE\n= RoPE(x) , RoPE(y)\n(패치 2D 위치)", fs=9)
    txt(ax, ox + s / 4, oy + s / 4, "0", fs=14)
    txt(ax, ox + 3 * s / 4, oy + 3 * s / 4, "0", fs=14)
    txt(ax, ox + s / 2, oy - 0.3, "d x d 블록 대각 행렬 (d/2 + d/2)", fs=10)
    # right: use in attention
    box(ax, 5.6, 3.7, 2.0, 0.8, "Q, K, V\n(한 토큰의 d차원)", BLUE, fs=9.5)
    box(ax, 8.2, 3.7, 3.4, 0.8, "Q <- D^T Q,  K <- D^-1 K,\nV <- D^-1 V", YELLOW, fs=9.5)
    box(ax, 8.2, 2.5, 3.4, 0.8, "일반 attention(softmax(QK^T)V)", ORANGE, fs=9.5)
    box(ax, 8.2, 1.3, 3.4, 0.8, "출력에 D를 다시 곱함 (D (.) Attn)", GREEN, fs=9.5)
    arrow(ax, (7.6, 4.1), (8.2, 4.1)); arrow(ax, (9.9, 3.7), (9.9, 3.3)); arrow(ax, (9.9, 2.5), (9.9, 2.1))
    txt(ax, 6.7, 2.3, "점곱 결과:\nQ_t1^T (D_t1 D_t2^-1) K_t2\n= 두 토큰 사이 '상대' 변환\n(전역 좌표계에 무관)", fs=9, color="#a33")
    save(fig, "13_diag_prope_matrix.png")


def temporal_unfold():
    W, H = 12.4, 5.6
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 시간 압축 4배: 한 latent 토큰에 카메라가 네 개 -> 어떻게 넣나?", W, H)
    for k in range(4):
        box(ax, 0.4 + k * 0.9, 4.0, 0.8, 0.8, f"프레임\n4l+{k}", GRAY, fs=8.5)
        txt(ax, 0.8 + k * 0.9, 3.7, f"P{k}", fs=9)
    arrow(ax, (2.2, 3.5), (2.2, 3.0))
    txt(ax, 3.4, 3.25, "3D VAE: 시간 4배 압축", fs=9)
    box(ax, 1.4, 2.1, 1.6, 0.8, "latent 토큰 1개", BLUE, fs=9.5)
    opts = [("1) 하나만 대표로 선택", "첫 / 중간 / 마지막 중 무엇?\n나머지 세 카메라 정보 버림", YELLOW, "기존 방식 중 하나"),
            ("2) 네 카메라를 평균", "정보가 뭉개짐\n(회전 평균 등 문제)", YELLOW, "기존 방식 중 하나"),
            ("3) 네 개 모두 유지 (Temporal Unfold)", "토큰의 특징 차원을 k=0..3 별로\nP_{l,k}를 각각 적용", GREEN, "MosaicMem의 선택")]
    for i, (a, b, c, d) in enumerate(opts):
        y = 3.3 - i * 1.05
        box(ax, 4.9, y, 3.2, 0.85, a, c, fs=9.5, bold=(i == 2))
        box(ax, 8.2, y, 4.0, 0.85, b, "white", fs=9)
        arrow(ax, (3.0, 2.5), (4.9, y + 0.42), color="#888")
        txt(ax, 6.5, y - 0.12, d, fs=7.5, color="#a33")
    save(fig, "13_diag_temporal_unfold.png")


def table1_bars():
    fig, axs = plt.subplots(1, 4, figsize=(14, 4.2))
    labels = ["VMem", "GEN3C", "SEVA", "VWM", "WorldMem", "CaM", "Mosaic"]
    colors = [RED] * 4 + [BLUE] * 2 + [GREEN]
    rot = [1.59, 1.61, 1.42, 1.50, 5.87, 4.65, 0.51]
    fvd = [363.34, 372.08, 301.77, 323.67, 403.50, 392.11, 232.95]
    ssim = [0.64, 0.64, 0.66, 0.65, 0.47, 0.49, 0.75]
    dyn = [1.18, 1.21, 1.22, 1.41, 1.67, 1.72, 2.58]
    for ax, v, t, lower in zip(axs, [rot, fvd, ssim, dyn],
                               ["RotErr (도) 낮을수록 좋음", "FVD 낮을수록 좋음", "Consistency SSIM 높을수록 좋음", "Dynamic 높을수록 좋음"],
                               [True, True, False, False]):
        ax.bar(labels, v, color=colors, ec=DARK)
        ax.set_title(t, fontsize=10)
        ax.tick_params(axis="x", rotation=60, labelsize=8.5)
        for i, y in enumerate(v):
            ax.text(i, y, f"{y:g}", ha="center", va="bottom", fontsize=7.5)
    fig.suptitle("슬라이드 p27-p28 / 논문 Table 1의 수치를 다시 그린 것 (빨강=명시적, 파랑=암묵적, 초록=MosaicMem(full)) (일: 직접 그린 도식)", fontsize=10.5)
    fig.subplots_adjust(bottom=0.25, top=0.82)
    save(fig, "13_diag_table1_bars.png")


def ablation_chain():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.2))
    labels = ["ControlMLP\nalone", "PRoPE\nalone", "Mosaic\nw/o PRoPE", "PRoPE +\nWarp Latent", "PRoPE +\nWarp RoPE", "Mosaic\n(full)"]
    rot = [6.51, 4.91, 0.79, 0.66, 0.70, 0.51]
    fvd = [458.45, 412.85, 250.84, 268.13, 243.59, 232.95]
    ssim = [0.37, 0.45, 0.68, 0.65, 0.69, 0.75]
    cols = [GRAY, GRAY, YELLOW, PURPLE, GREEN, "#7fc97f"]
    for ax, v, t in zip(axs, [rot, fvd, ssim], ["RotErr (낮을수록 좋음)", "FVD (낮을수록 좋음)", "Consistency SSIM (높을수록 좋음)"]):
        ax.bar(range(6), v, color=cols, ec=DARK)
        ax.set_xticks(range(6)); ax.set_xticklabels(labels, fontsize=7.5)
        ax.set_title(t, fontsize=10)
        for i, y in enumerate(v):
            ax.text(i, y, f"{y:g}", ha="center", va="bottom", fontsize=8)
    fig.suptitle("슬라이드 p29-p30 / 논문 Table 1 Ablations 수치를 다시 그린 것 (일: 직접 그린 도식)", fontsize=10.5)
    fig.subplots_adjust(top=0.82, bottom=0.2)
    save(fig, "13_diag_ablation_chain.png")


def table2_bars():
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
    labels = ["Matrix-\nGame", "RELIC", "Mosaic-\nWRoPE", "Mosaic\n(full)"]
    tot = [75.11, 79.08, 77.81, 81.11]
    rot = [5.32, 4.99, 1.63, 0.89]
    ssim = [0.524, 0.591, 0.566, 0.652]
    for ax, v, t in zip(axs, [tot, rot, ssim], ["Quality Total (높을수록 좋음)", "RotErr (낮을수록 좋음)", "SSIM (높을수록 좋음)"]):
        ax.bar(labels, v, color=[GRAY, GRAY, YELLOW, GREEN], ec=DARK)
        ax.set_title(t, fontsize=10)
        for i, y in enumerate(v):
            ax.text(i, y, f"{y:g}", ha="center", va="bottom", fontsize=8.5)
        ax.tick_params(axis="x", labelsize=8.5)
    fig.suptitle("논문 Table 2(자기회귀 생성)에서 세 열만 다시 그림. 슬라이드에는 없는 표 (일: 직접 그린 도식)", fontsize=10.5)
    fig.subplots_adjust(top=0.8)
    save(fig, "13_diag_table2_bars.png")


def design_compare():
    W, H = 12.6, 6.2
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 세 설계의 선택 비교: 저장 단위, 읽기 방식, 조건 주입", W, H)
    cols = ["", "명시적(Explicit)", "암묵적(Implicit)", "MosaicMem(Hybrid)"]
    rows = [("저장 단위", "점 / 복셀 / 3D 가우시안", "프레임 전체(또는 압축 토큰)", "latent 패치 (3D 위치를 붙임)"),
            ("쓰기", "깊이 추정 -> 전역 3D 재구성", "프레임 + 카메라 포즈를 뱅크에 추가", "패치별 깊이로 3D 위치만 기록"),
            ("읽기(retrieval)", "목표 카메라로 투영·렌더 (광학)", "FOV 겹침 규칙 + attention", "3D 위치로 보이는 패치 선택"),
            ("조건 주입", "ControlNet / 채널 연결", "프레임 축 토큰 연결", "토큰 연결 + Warp (RoPE/latent)"),
            ("강점", "기하 일관성, 새 도메인에도 덜 무너짐", "동적·비강체 유연, 끝단 미분 가능", "정확한 카메라 + 텍스트 동역학"),
            ("약점", "정적 장면 위주, 움직이는 물체 갱신 어려움", "카메라 오차, drift, 중복으로 느림", "큰 시점 변화에서 패치 부족(PRoPE로 보완)")]
    cw = [1.7, 3.5, 3.5, 3.6]
    x0, y0 = 0.3, 0.3
    rh = 0.78
    colcol = ["#ffffff", "#f8d0d0", "#d6e6f5", "#d4ecd0"]
    for c in range(4):
        xx = x0 + sum(cw[:c])
        box(ax, xx, y0 + rh * 6, cw[c] - 0.05, rh - 0.08, cols[c], colcol[c], fs=10, bold=True)
    for r, row in enumerate(rows):
        for c in range(4):
            xx = x0 + sum(cw[:c])
            box(ax, xx, y0 + rh * (5 - r), cw[c] - 0.05, rh - 0.08, row[c], "#eeeeee" if c == 0 else colcol[c], fs=8.8, bold=(c == 0))
    save(fig, "13_diag_design_compare.png")


def livewor_timeline():
    fig, ax = plt.subplots(figsize=(11.5, 4.4))
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.5); ax.axis("off")
    ax.set_title("(일: 직접 그린 도식) LiveWorld의 문제: 시야 밖 사건은 '얼어붙는다'", fontsize=11.5)
    ax.annotate("", xy=(9.8, 3.3), xytext=(0.2, 3.3), arrowprops=dict(arrowstyle="-|>", lw=0), zorder=0)
    ax.text(0.2, 3.65, "관찰자 시간", fontsize=9)
    ax.add_patch(Rectangle((2.0, 3.1), 3.0, 0.4, fc=GREEN, ec=DARK, alpha=0.6)); ax.text(3.5, 3.3, "개가 시야 안", ha="center", fontsize=9)
    ax.add_patch(Rectangle((5.0, 3.1), 2.8, 0.4, fc=GRAY, ec=DARK)); ax.text(6.4, 3.3, "시야 밖 (개 안 보임)", ha="center", fontsize=9)
    ax.add_patch(Rectangle((7.8, 3.1), 1.8, 0.4, fc=GREEN, ec=DARK, alpha=0.6)); ax.text(8.7, 3.3, "다시 시야", ha="center", fontsize=9)
    ax.text(0.1, 2.25, "기존 모델\n(시야 밖은 얼어붙음)", fontsize=9.5, va="center")
    ax.add_patch(Circle((5.0, 2.25), 0.18, fc=RED)); ax.add_patch(Circle((8.7, 2.25), 0.18, fc=RED))
    ax.annotate("", xy=(8.5, 2.25), xytext=(5.2, 2.25), arrowprops=dict(arrowstyle="-", ls="--", color=RED))
    ax.text(6.9, 2.5, "같은 자리, 같은 자세 (시간이 흐르지 않음)", ha="center", fontsize=9, color="#a33")
    ax.text(0.1, 0.95, "LiveWorld\n(monitor가 계속 진행)", fontsize=9.5, va="center")
    xs = [5.0, 5.8, 6.6, 7.4, 8.2, 8.7]
    ys = [0.7, 1.0, 0.9, 1.3, 1.1, 1.35]
    ax.plot(xs, ys, "o-", color="#2a6")
    ax.text(6.9, 0.35, "monitor가 시야 밖에서 개의 움직임을 이어서 생성 -> 돌아오면 경과 시간만큼 이동해 있음", ha="center", fontsize=9, color="#2a6")
    save(fig, "13_diag_liveworld_timeline.png")
    plt.close("all")


if __name__ == "__main__":
    for fn in (token_layout, warp_rope_vs_latent, prope_matrix, temporal_unfold, table1_bars, ablation_chain, table2_bars, design_compare, livewor_timeline):
        fn()
