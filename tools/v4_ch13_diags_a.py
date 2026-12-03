#!/usr/bin/env python
"""Chapter 13 diagrams, part A (basics and the two memory families). Run: python -P tools/v4_ch13_diags_a.py"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch13_lib import *
import numpy as np


def context_cost():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    frames = np.array([4, 20, 100, 400])
    tok = frames * 100
    ax = axs[0]
    ax.bar([str(f) for f in frames], tok, color=BLUE, ec=DARK)
    for i, t in enumerate(tok):
        ax.text(i, t * 1.02, f"{t:,}", ha="center", va="bottom", fontsize=9)
    ax.set_title("토큰 수 n = 프레임 수 x 100 (선형 증가)", fontsize=10)
    ax.set_xlabel("저장해 둔 프레임 수 (가정: 프레임당 100 토큰)")
    ax.set_ylabel("토큰 수")
    ax = axs[1]
    pairs = tok.astype(float) ** 2
    ax.bar([str(f) for f in frames], pairs, color=ORANGE, ec=DARK)
    ax.set_yscale("log")
    for i, t in enumerate(pairs):
        ax.text(i, t * 1.3, f"{t:.1e}", ha="center", va="bottom", fontsize=9)
    ax.set_title("self-attention의 쌍 수 n^2 (로그 눈금, 제곱으로 증가)", fontsize=10)
    ax.set_xlabel("저장해 둔 프레임 수")
    ax.set_ylabel("쌍(pair) 수")
    ax.set_ylim(1e4, 1e12)
    fig.suptitle("그림 (일: 직접 그린 도식, 토이 수치) 문맥(context)이 길어지면 attention 비용은 제곱으로 늘어난다", fontsize=11)
    save(fig, "13_diag_context_cost.png")


def human_memory():
    W, H = 12, 6.8
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 사람의 기억 분류와 AI 세계 모델 메모리의 대응", W, H)
    box(ax, 0.3, 4.9, 2.2, 0.8, "감각 기억\n(수 초 미만)", GRAY, fs=10)
    box(ax, 0.3, 3.5, 2.2, 0.8, "작업 기억\n(지금 쓰는 것, 용량 작음)", YELLOW, fs=10)
    box(ax, 0.3, 0.3, 2.2, 3.0, "", GREEN, fs=11, bold=True)
    txt(ax, 1.4, 3.1, "장기 기억", fs=11, bold=True)
    box(ax, 0.5, 2.0, 1.8, 0.7, "일화 기억\n(언제 어디서 무엇을)", "#e3f2d3", fs=8.5)
    box(ax, 0.5, 1.3, 1.8, 0.7, "의미 기억\n(사실, 지식)", "#e3f2d3", fs=8.5)
    box(ax, 0.5, 0.5, 1.8, 0.7, "절차 기억\n(몸에 밴 기술)", "#e3f2d3", fs=8.5)
    txt(ax, 7.5, 5.95, "세계 모델(비디오 생성)에서 대응되는 것", fs=11, bold=True)
    txt(ax, 1.4, 5.95, "사람의 기억", fs=11, bold=True)
    rows = [
        (4.9, "입력 프레임이 잠깐 VAE/패치 토큰이 되는 단계 (대응은 필자의 비유)", GRAY),
        (3.5, "최근 컨텍스트 프레임, 이번 청크의 noisy latent\n(VWM 논문: short-term working memory)", YELLOW),
        (2.1, "저장해 둔 과거 참조 프레임, WorldMem의 memory bank\n(VWM 논문: sparse long-term episodic memory)", "#e3f2d3"),
        (1.3, "3D 캐시(점 구름, 3D 가우시안), 패치-3D 위치\n(VWM 논문: long-term spatial memory)", "#e3f2d3"),
        (0.5, "모델 가중치 (학습으로 굳은 물리 법칙, 질감 사전지식)", "#e3f2d3"),
    ]
    for y, s, c in rows:
        box(ax, 3.4, y, 8.2, 0.7 if y < 3 else 0.8, s, c, fs=9)
        arrow(ax, (2.5, y + 0.35), (3.4, y + 0.35), color="#666")
    save(fig, "13_diag_human_memory.png")


def revisit():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.8))
    th = np.linspace(0, 2 * np.pi, 400)
    # path: out along a corridor and back
    for k, ax in enumerate(axs):
        ax.set_aspect("equal")
        ax.set_xlim(-0.5, 10.5)
        ax.set_ylim(-2.5, 3.5)
        ax.axis("off")
        ax.add_patch(Rectangle((0, 0.6), 10, 0.15, fc="#888"))
        ax.add_patch(Rectangle((0, -0.75), 10, 0.15, fc="#888"))
        ax.add_patch(Rectangle((0.8, 0.45), 0.5, 0.15, fc=RED, ec=DARK))
        ax.text(1.05, 1.05, "문(door)", ha="center", fontsize=9, color="#a33")
        xs = np.linspace(0.5, 9.0, 60)
        ax.plot(xs, 0.0 * xs - 0.0, color="#2a6", lw=2)
        ax.annotate("", xy=(9.0, 0), xytext=(8.6, 0), arrowprops=dict(arrowstyle="-|>", color="#2a6", lw=2))
        ax.text(0.5, -0.25, "t=0 출발", fontsize=9)
        ax.text(9.0, -0.3, "t=T 도착", fontsize=9, ha="center")
        ax.text(5.1, 3.0, ("컨텍스트 창(마지막 k 프레임)만 사용" if k == 0 else "메모리에서 관련 과거를 꺼내 사용"), ha="center", fontsize=11, fontweight="bold")
        if k == 0:
            ax.add_patch(Rectangle((6.2, -0.9), 3.2, 1.8, fc="#ffe9a8", ec=DARK, alpha=0.7))
            ax.text(7.8, 1.2, "창", ha="center", fontsize=9)
            ax.text(5.0, 2.2, "되돌아와도 문이 보이던 곳은\n창 밖이라 기억이 없다 -> 문이 사라지거나 바뀜", ha="center", fontsize=9.5, color="#a33")
        else:
            ax.add_patch(Rectangle((6.2, -0.9), 3.2, 1.8, fc="#ffe9a8", ec=DARK, alpha=0.7))
            arrow(ax, (1.05, 0.4), (6.0, -1.7), color="#2a6", rad=-0.25)
            ax.add_patch(FancyBboxPatch((3.3, -2.3), 3.2, 0.6, boxstyle="round,pad=0.02", fc=GREEN, ec=DARK))
            ax.text(4.9, -2.0, "저장된 패치/프레임 (문 포함)", ha="center", fontsize=9, zorder=5)
            ax.text(5.0, 2.2, "현재 시점과 겹치는 과거만 읽어 오기(retrieval)\n-> 같은 문이 같은 위치에 다시 나온다", ha="center", fontsize=9.5, color="#2a6")
    fig.suptitle("(일: 직접 그린 도식) 되돌아옴(revisit) 문제: 짧은 컨텍스트 창 대 메모리", fontsize=11.5)
    save(fig, "13_diag_revisit.png")


def explicit_flow():
    W, H = 13.0, 5.2
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 명시적(explicit) 메모리 한 번의 순환: 쓰기 -> 읽기 -> 조건으로 주입", W, H)
    names = [("입력 이미지 /\n방금 생성한 프레임", BLUE), ("깊이 추정\n(3D estimator)", PURPLE), ("3D 캐시\n점 / 복셀 / 3D 가우시안", GREEN),
             ("목표 카메라로\n투영·렌더\n(광학 계산)", YELLOW), ("렌더 결과\n(빈 곳은 구멍)", GRAY), ("비디오 생성기\nControlNet 또는\n채널 연결", ORANGE), ("새 프레임", BLUE)]
    x = 0.2
    pos = []
    for i, (t, c) in enumerate(names):
        box(ax, x, 2.2, 1.55, 1.3, t, c, fs=8.8)
        pos.append(x)
        if i < len(names) - 1:
            arrow(ax, (x + 1.55, 2.85), (x + 1.8, 2.85))
        x += 1.8
    ax.plot([pos[-1] + 0.8, pos[0] + 0.8], [1.5, 1.5], color="#a33", ls="--", lw=1.6)
    ax.plot([pos[-1] + 0.8, pos[-1] + 0.8], [1.5, 2.2], color="#a33", ls="--", lw=1.6)
    arrow(ax, (pos[0] + 0.8, 1.5), (pos[0] + 0.8, 2.2), color="#a33", ls="--")
    txt(ax, 6.5, 0.9, "새 프레임을 다시 깊이 추정해 3D 캐시에 더한다 (Autoregressive Update)", fs=9.5, color="#a33")
    txt(ax, 2.5, 4.45, "쓰기(write): 2D -> 3D로 들어 올림(lift)", fs=10, bold=True)
    txt(ax, 8.2, 4.45, "읽기(read/retrieval): 광학 기반 렌더", fs=10, bold=True)
    txt(ax, 11.3, 4.45, "주입", fs=10, bold=True)
    save(fig, "13_diag_explicit_flow.png")


def implicit_flow():
    W, H = 12.5, 5.8
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 암묵적(implicit) 메모리: 포즈가 붙은 프레임을 쌓고, attention으로 꺼낸다", W, H)
    box(ax, 0.3, 3.9, 3.6, 1.0, "메모리 뱅크: (프레임, 카메라 포즈) 쌍이\n생성할수록 계속 늘어남", GREEN, fs=9.5)
    for i in range(6):
        box(ax, 0.4 + i * 0.58, 3.1, 0.5, 0.55, "", PINK if i in (1, 4) else GRAY, fs=8)
        ax.text(0.65 + i * 0.58, 3.37, f"f{i}", ha="center", va="center", fontsize=8)
    txt(ax, 2.15, 2.6, "분홍 = FOV 겹침이 큰 프레임(선택됨)", fs=8.5, color="#a33")
    box(ax, 4.5, 3.6, 2.1, 1.1, "검색 규칙\n(FOV 겹침, 거리,\n인접 중복 제거)", YELLOW, fs=9)
    box(ax, 7.2, 3.6, 2.2, 1.1, "VAE로 latent화 +\n프레임 축으로 이어붙임\n(context ++ noisy)", PURPLE, fs=9)
    box(ax, 10.0, 3.6, 2.2, 1.1, "DiT 블록\n(2D/3D attention,\ncross-attn, FFN)", ORANGE, fs=9)
    arrow(ax, (3.9, 4.1), (4.5, 4.15))
    arrow(ax, (6.6, 4.15), (7.2, 4.15))
    arrow(ax, (9.4, 4.15), (10.0, 4.15))
    box(ax, 7.2, 1.7, 2.2, 0.9, "목표 카메라 포즈", BLUE, fs=9.5)
    arrow(ax, (8.3, 2.6), (8.3, 3.6))
    arrow(ax, (7.2, 2.15), (5.6, 3.6))
    box(ax, 10.0, 1.7, 2.2, 0.9, "새 프레임 latent -> 디코드", BLUE, fs=9)
    arrow(ax, (11.1, 3.6), (11.1, 2.6))
    arrow(ax, (10.0, 1.9), (3.6, 3.3), color="#a33", rad=-0.12, ls="--")
    txt(ax, 6.3, 0.9, "새로 만든 프레임을 다시 뱅크에 추가(쓰기). 3D 구조는 만들지 않는다: 읽기와 조건 모두 attention이 한다.", fs=9.5, color="#a33")
    save(fig, "13_diag_implicit_flow.png")


def fov_toy():
    fig, ax = plt.subplots(figsize=(9.6, 6.0))
    ax.set_aspect("equal")
    ax.set_xlim(-6, 13)
    ax.set_ylim(-1.5, 8.2)
    half = np.deg2rad(30)

    def cone(x, y, yaw_deg, color, num, length=4.2, alpha=0.30):
        yaw = np.deg2rad(yaw_deg)
        p1 = (x + length * np.cos(yaw - half), y + length * np.sin(yaw - half))
        p2 = (x + length * np.cos(yaw + half), y + length * np.sin(yaw + half))
        ax.add_patch(Polygon([(x, y), p1, p2], fc=color, ec=DARK, alpha=alpha))
        ax.plot([x], [y], "o", color=DARK)
        ax.text(x, y - 0.55, num, ha="center", fontsize=12, fontweight="bold")

    cone(0, 0, 90, RED, "T", alpha=0.45)
    cone(-2.6, 0.2, 78, GREEN, "A")
    cone(3.0, 0.0, 20, BLUE, "B")
    cone(0.2, 7.4, -90, BLUE, "C")
    cone(-0.5, 0.0, 92, GRAY, "D")
    lines = ["T : 지금 생성할 프레임의 카메라 (위쪽을 봄)",
             "A : 시야가 T와 크게 겹침 -> 후보로 선택",
             "B : 오른쪽 바깥을 봄, 겹침 없음 -> 제외",
             "C : 마주 보지만 너무 멀다 -> 제외",
             "D : T와 거의 같은 자리 -> 중복, 하나만 남김"]
    for i, l in enumerate(lines):
        ax.text(6.0, 7.6 - i * 0.7, l, fontsize=10, ha="left")
    ax.set_title("(일: 직접 그린 도식, 토이) Context-as-Memory식 FOV 겹침 검색 (시야각 +-30도 가정)", fontsize=10.5)
    ax.axis("off")
    save(fig, "13_diag_fov_toy.png")


def mosaic_flow():
    W, H = 12.8, 6.4
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) MosaicMem 한 청크의 흐름: 쓰기(explicit식) -> 읽기·조건(implicit식)", W, H)
    box(ax, 0.2, 4.2, 2.3, 1.1, "프레임 -> VAE\n-> latent 패치", BLUE, fs=9.5)
    box(ax, 0.2, 2.5, 2.3, 1.1, "off-the-shelf 3D 추정기\n깊이 D + 카메라 K, T", PURPLE, fs=9)
    box(ax, 3.1, 3.3, 2.6, 1.5, "패치를 3D로 들어 올려 저장\n(패치, 3D 위치, 출처 카메라)\n= Mosaic 메모리", GREEN, fs=9)
    arrow(ax, (1.35, 4.2), (3.1, 4.1))
    arrow(ax, (1.35, 3.6), (1.35, 4.2))
    arrow(ax, (2.5, 3.05), (3.1, 3.7))
    box(ax, 6.3, 3.3, 2.5, 1.5, "목표 카메라에 맞춰\n보이는 패치만 검색\n+ Warp (RoPE 좌표 /\nlatent 재샘플)", YELLOW, fs=9)
    arrow(ax, (5.7, 4.05), (6.3, 4.05))
    box(ax, 6.3, 1.4, 2.5, 0.9, "목표 카메라 열(PRoPE)", BLUE, fs=9.5)
    arrow(ax, (7.5, 2.3), (7.5, 3.3))
    box(ax, 9.4, 3.3, 3.2, 1.5, "토큰 나열:\n[깨끗한 latent | Mosaic 패치(flatten) |\nnoisy latent]", PURPLE, fs=9)
    arrow(ax, (8.8, 4.05), (9.4, 4.05))
    box(ax, 9.4, 1.2, 3.2, 1.2, "DiT 블록 (self-attn에서\n메모리 읽기 + PRoPE, cross-attn: 텍스트)", ORANGE, fs=9)
    arrow(ax, (11.0, 3.3), (11.0, 2.4))
    box(ax, 9.4, 0.1, 3.2, 0.7, "출력 비디오 청크 (80 프레임)", GREEN, fs=9.5)
    arrow(ax, (11.0, 1.2), (11.0, 0.8))
    ax.plot([9.4, 1.35], [0.45, 0.45], color="#a33", ls="--", lw=1.6)
    arrow(ax, (1.35, 0.45), (1.35, 2.5), color="#a33", ls="--")
    txt(ax, 5.2, 0.75, "생성된 청크를 다시 메모리에 기록 (Autoregressive Update)", fs=9.5, color="#a33")
    save(fig, "13_diag_mosaic_flow.png")


def reproject_toy():
    fig, axs = plt.subplots(1, 2, figsize=(11.6, 4.8))
    f = 100.0
    # source view
    pts = [("P1 (가까움, D=2)", 40, 20, 2.0, RED), ("P2 (멀리, D=4)", 40, 20, 4.0, BLUE)]
    tx = 0.5  # target camera moves 0.5 right: world x - 0.5
    ax = axs[0]
    ax.set_xlim(-60, 60)
    ax.set_ylim(-5, 45)
    ax.set_title("소스 뷰 (u, v): 두 패치가 같은 자리 (40, 20)에 보임", fontsize=10)
    ax.axhline(0, color="#aaa"); ax.axvline(0, color="#aaa")
    for n, u, v, D, c in pts:
        ax.plot(u, v, "o", color=c, ms=(14 if D < 3 else 9))
    ax.text(40, 26, "P1과 P2\n겹쳐 보임", ha="center", fontsize=9)
    ax.set_xlabel("u (픽셀)"); ax.set_ylabel("v (픽셀)")
    ax = axs[1]
    ax.set_xlim(-60, 60)
    ax.set_ylim(-5, 45)
    ax.set_title("목표 뷰: 카메라가 오른쪽으로 0.5 이동 -> 식 (2)로 다시 투영", fontsize=10)
    ax.axhline(0, color="#aaa"); ax.axvline(0, color="#aaa")
    for n, u, v, D, c in pts:
        X = np.array([u / f * D, v / f * D, D])
        Xt = X - np.array([tx, 0, 0])
        up, vp = f * Xt[0] / Xt[2], f * Xt[1] / Xt[2]
        ax.plot(u, v, "o", color=c, ms=11, mfc="none")
        ax.plot(up, vp, "o", color=c, ms=11)
        ax.annotate("", xy=(up, vp), xytext=(u, v), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.6))
        ax.text(-55, 38 if "P1" in n else 8, f"{n}  (u',v')=({up:.1f}, {vp:.1f})", ha="left", fontsize=9.5, color=c)
    ax.set_xlabel("u' (픽셀)"); ax.set_ylabel("v' (픽셀)")
    fig.suptitle("(일: 직접 계산) 워핑(Warp)의 토이 계산: f=100, 주점=(0,0), 소스 카메라=원점, 목표 카메라=오른쪽 0.5 이동\n"
                 "역투영 X=(u/f*D, v/f*D, D) -> X-(0.5,0,0) -> (f*x/z, f*y/z): 가까운 것이 더 많이 움직인다(시차)", fontsize=10)
    fig.subplots_adjust(top=0.78)
    save(fig, "13_diag_reproject_toy.png")


if __name__ == "__main__":
    for fn in (context_cost, human_memory, revisit, explicit_flow, implicit_flow, fov_toy, mosaic_flow, reproject_toy):
        fn()
