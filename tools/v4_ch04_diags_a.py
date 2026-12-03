#!/usr/bin/env python
"""Chapter 04 concept diagrams (block diagrams, timelines, shape/token layouts). Run: python -P tools/v4_ch04_diags_a.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch04_lib import *
import numpy as np


def nlp_vs_cv():
    fig, ax = new(12, 6.4)
    txt(ax, 6, 6.1, "NLP는 세 칸이 모두 하나로 통일, CV는 칸마다 따로 (슬라이드 p.2-3의 구조를 도식으로)", 12, bold=True)
    cols = [(1.6, "목표(objective)"), (5.2, "모델(model)"), (8.8, "사용 방식(interface)")]
    for x, t in cols:
        box(ax, x, 5.0, 3.0, 0.6, t, fc=YELLOW, bold=True, fs=11)
    txt(ax, 0.8, 3.9, "NLP\n(LLM)", 12, bold=True)
    box(ax, 1.6, 3.4, 3.0, 1.2, "next-token prediction\n하나뿐", fc=GREEN)
    box(ax, 5.2, 3.4, 3.0, 1.2, "공유 backbone 하나\n(task transfer)", fc=GREEN)
    box(ax, 8.8, 3.4, 3.0, 1.2, "프롬프트(글) 넣고\n글을 받는다", fc=GREEN)
    txt(ax, 0.8, 1.7, "CV\n(기존)", 12, bold=True)
    box(ax, 1.6, 1.0, 3.0, 1.4, "task별 loss\n(분할 CE, 깊이 L1,\n박스 회귀 ...)", fc=RED)
    box(ax, 5.2, 1.0, 3.0, 1.4, "task별 backbone + head\nSAM / Depth Anything /\nYOLO", fc=RED)
    box(ax, 8.8, 1.0, 3.0, 1.4, "모델마다 입력/출력\n형식이 다르다", fc=RED)
    txt(ax, 6, 0.35, "이 덱의 질문: 비전에서 '목표-모델-사용 방식'을 한꺼번에 통일해 줄 사전학습은 무엇인가?", 11, color="#b00000", bold=True)
    save(fig, "04_diag_nlp_vs_cv.png")


def prompting_ladder():
    fig, ax = new(12, 6.2)
    txt(ax, 6, 5.9, "LLM의 프롬프팅 사다리와 비디오 모델의 대응물 (일: 직접 그린 도식)", 12, bold=True)
    rows = [("zero-shot", "지시문만 준다\n'다음 글을 영어로 번역해'", "첫 프레임 + 지시문만 준다\n(Veo 3, 이 덱 p.7)"),
            ("few-shot", "예시 풀이 몇 개를 같이 준다\n(CoT 그림의 Roger 예시)", "(이 덱에는 없음. 논문 인용 [1]은\n few-shot LoRA 적응을 다룸)"),
            ("chain-of-thought", "풀이 과정을 글 토큰으로\n단계별로 쓴다 (p.12 왼쪽)", "풀이 과정이 프레임 순서로\n나타난다 = chain-of-frames (p.12 오른쪽)"),
            ("post-training", "instruction tuning / RLHF\n(GPT-3 -> ChatGPT)", "GenCeption: 합성 데이터로\n파인튜닝 (p.16-24)")]
    box(ax, 0.2, 4.9, 2.2, 0.6, "", fc="white", ec="white")
    box(ax, 2.6, 4.9, 4.4, 0.6, "LLM (NLP)", fc=BLUE, bold=True)
    box(ax, 7.2, 4.9, 4.6, 0.6, "비디오 생성 모델 (CV)", fc=ORANGE, bold=True)
    for i, (a, b, c) in enumerate(rows):
        y = 3.7 - i * 1.15
        box(ax, 0.2, y, 2.2, 0.95, a, fc=YELLOW, bold=True)
        box(ax, 2.6, y, 4.4, 0.95, b, fc="#e8f1f8")
        box(ax, 7.2, y, 4.6, 0.95, c, fc="#fdeede")
    save(fig, "04_diag_prompting_ladder.png")


def timeline():
    fig, ax = new(12, 5.6)
    txt(ax, 6, 5.3, "세 논문의 계보: 무엇을 보였고 무엇이 남았나 (논문 본문 기준 정리, 일: 직접 그린 도식)", 12, bold=True)
    ax.plot([0.8, 11.4], [3.3, 3.3], color=DARK, lw=2)
    items = [(1.7, "2025-09", "Video models are\nzero-shot learners\nand reasoners", "Veo 3, 프롬프트만\n폭을 확인", BLUE),
             (5.1, "2026-04", "Vision Banana\n(Image Generators are\nGeneralist Vision Learners)", "이미지 생성기를 가볍게\ninstruction-tuning\n출력은 RGB 이미지", GREEN),
             (8.6, "2026-07", "GenCeption\n(Video Generation Models\nare General-Purpose\nVision Learners)", "비디오 DiT를 한 번에\n통과하는 perceiver로\n파인튜닝", YELLOW)]
    for x, d, t, s, c in items:
        ax.plot([x + 0.8], [3.3], "o", color=DARK, ms=9)
        txt(ax, x + 0.8, 3.75, d, 10, bold=True)
        box(ax, x - 0.5, 4.0, 2.6, 1.0, t, fc=c, fs=8.5)
        box(ax, x - 0.5, 1.7, 2.6, 1.3, s, fc="white", fs=9)
    txt(ax, 6, 0.9, "남은 한계 -> 다음 단계: 정밀 출력 불가 -> RGB 시각화로 풀기 -> 비디오로 확장 + 1-step\n그러나 RGB가 아닌 출력(키포인트)은 여전히 별도 MLP가 필요 (p.26 토론)", 10, color="#b00000")
    save(fig, "04_diag_timeline.png")


def video_shapes():
    fig, ax = new(12.5, 6.2)
    txt(ax, 6.2, 5.9, "GenCeption 입력의 텐서 모양 (논문 4.1절의 수치 + Wan 2.1 공개 설정에서 계산, 일)", 12, bold=True)
    box(ax, 0.2, 3.9, 2.3, 1.2, "입력 비디오\n81 프레임 x 3(RGB)\nx 480 x 832", fc=GRAY, fs=9)
    box(ax, 3.2, 3.9, 2.7, 1.2, "VAE encoder (frozen)\n시간 /4, 공간 /8\n(81-1)/4+1 = 21", fc=BLUE, fs=9)
    box(ax, 6.6, 3.9, 2.8, 1.2, "latent z\n21 x 60 x 104 x 16ch\n(채널 16은 Wan VAE, 일)", fc=GREEN, fs=9)
    box(ax, 10.0, 3.9, 2.3, 1.2, "patchify 1x2x2\n21 x 30 x 52\n= 32,760 토큰", fc=YELLOW, fs=9)
    for a, b in [(2.5, 3.2), (5.9, 6.6), (9.4, 10.0)]:
        arrow(ax, (a, 4.5), (b, 4.5))
    box(ax, 0.2, 2.0, 3.6, 1.1, "텍스트 프롬프트 'Depth' ...\n-> text encoder (frozen)\n-> 텍스트 토큰 (최대 수백 개, 일)", fc=ORANGE, fs=9)
    box(ax, 4.2, 2.0, 3.6, 1.1, "learnable token T = 81개\n(프레임당 1개, 학습됨)\nRoPE 위치는 보간(position interp.)", fc=PINK, fs=9)
    box(ax, 8.2, 2.0, 4.1, 1.1, "DiT 입력 = 영상 토큰 32,760\n+ 학습 토큰 81 (self-attn 시퀀스)\n텍스트는 cross-attn (Wan 구조, 일)", fc=PURPLE, fs=9)
    arrow(ax, (11.2, 3.9), (10.6, 3.1)); arrow(ax, (7.8, 2.55), (8.2, 2.55))
    txt(ax, 6.2, 1.2, "32,760 = 21 x 30 x 52.  81개 학습 토큰은 영상 토큰의 0.25%에 불과 (81/32,760)", 10, bold=True)
    txt(ax, 6.2, 0.5, "주의: 채널 수 16, 패치 1x2x2, 텍스트가 cross-attention이라는 점은 이 논문이 아니라 Wan 2.1 공개 구성에 대한 필자의 기억이다 (추정, 확인 불가)", 8.5, color="#b00000")
    save(fig, "04_diag_video_shapes.png")


def diffusion_vs_ff():
    fig, ax = new(12.5, 6.0)
    txt(ax, 6.2, 5.7, "원래 비디오 diffusion(50 step)과 GenCeption(1 step, t=0)의 호출 방식 비교", 12, bold=True)
    txt(ax, 0.6, 4.6, "생성\n(원래)", 11, bold=True)
    box(ax, 1.2, 4.1, 1.6, 1.0, "노이즈 z_T\n(가우시안)", fc=GRAY, fs=9)
    xs = [3.3, 4.7, 6.1]
    for i, x in enumerate(xs):
        box(ax, x, 4.1, 1.1, 1.0, f"DiT\nt={['T','T-1','...'][i]}", fc=GREEN, fs=9)
        arrow(ax, (x - 0.5 if i else 2.8, 4.6), (x, 4.6))
    box(ax, 7.5, 4.1, 1.3, 1.0, "DiT\nt=1", fc=GREEN, fs=9)
    arrow(ax, (7.2, 4.6), (7.5, 4.6))
    box(ax, 9.3, 4.1, 1.5, 1.0, "깨끗한 latent\n-> VAE dec.", fc=BLUE, fs=9)
    arrow(ax, (8.8, 4.6), (9.3, 4.6))
    txt(ax, 11.7, 4.6, "x 50 step\n(Wan 기본,\n논문 4.2절)", 9)
    txt(ax, 0.6, 2.2, "GenCeption\n(perceiver)", 11, bold=True)
    box(ax, 1.2, 1.7, 2.2, 1.0, "입력 영상의\n깨끗한 latent", fc=BLUE, fs=9)
    box(ax, 4.2, 1.7, 2.4, 1.0, "DiT 1회 통과\nt = 0 고정\n출력 부호 반전(-v)", fc=GREEN, fs=9)
    box(ax, 7.4, 1.7, 2.2, 1.0, "VAE dec.\n-> depth 영상 등", fc=BLUE, fs=9)
    arrow(ax, (3.4, 2.2), (4.2, 2.2)); arrow(ax, (6.6, 2.2), (7.4, 2.2))
    txt(ax, 10.9, 2.2, "x 1 pass\n1.3B: DiT 0.96 s\n14B: DiT 5.11 s", 9)
    txt(ax, 6.2, 0.7, "14B DiT 한 번이 5.11 s이면, 같은 모델을 50 step 돌릴 때 DiT만 약 256 s (4분 이상)로 추정된다 (일: 5.11 x 50, CFG 등 무시)", 10, bold=True)
    save(fig, "04_diag_diffusion_vs_ff.png")


def veo_pipeline():
    fig, ax = new(12.5, 5.6)
    txt(ax, 6.2, 5.3, "Veo 3 zero-shot 실험의 데이터 흐름: 정답은 '어느 프레임'인가 (논문 2절, 4절)", 12, bold=True)
    box(ax, 0.2, 3.6, 2.2, 1.1, "첫 프레임 이미지\n(문제를 그림으로)", fc=GRAY, fs=9)
    box(ax, 0.2, 2.1, 2.2, 1.1, "텍스트 지시문\n(프롬프트)", fc=ORANGE, fs=9)
    box(ax, 3.2, 2.7, 2.2, 1.4, "프롬프트 rewriter\n(LLM, Vertex API)\n+ Veo 3 (frozen)", fc=GREEN, fs=9)
    arrow(ax, (2.4, 4.1), (3.2, 3.6)); arrow(ax, (2.4, 2.65), (3.2, 3.2))
    arrow(ax, (5.4, 3.4), (6.1, 3.4))
    box(ax, 6.1, 2.8, 5.0, 1.2, "8 s x 24 FPS = 192 프레임, 720p 16:9", fc=BLUE, fs=10, bold=True)
    for i in range(12):
        ax.add_patch(Rectangle((6.15 + i * 0.4, 2.85), 0.32, 0.4, fc="white", ec=DARK, lw=0.6))
    txt(ax, 8.6, 3.5, "프레임 1 ... 192", 9)
    box(ax, 6.1, 1.2, 2.3, 1.1, "last frame\n미리 정해진 프레임\n(보수적)", fc=YELLOW, fs=9)
    box(ax, 8.8, 1.2, 2.3, 1.1, "best frame\n어느 프레임이 좋은지\n미리 알 수 없다(상한)", fc=YELLOW, fs=9)
    arrow(ax, (7.2, 2.8), (7.2, 2.3)); arrow(ax, (9.9, 2.8), (9.9, 2.3))
    txt(ax, 6.2, 0.5, "Veo는 과제를 끝낸 뒤에도 장면을 계속 움직이는 경향이 있어 last frame이 손해를 본다 (논문 4절)", 10, color="#b00000")
    save(fig, "04_diag_veo_pipeline.png")


def hierarchy():
    fig, ax = new(12.5, 6.4)
    txt(ax, 6.2, 6.1, "능력 4계층과 슬라이드에 나온 success rate (12회 시도 기준; p.8-p.13)", 12, bold=True)
    layers = [("Perception", BLUE, ["edge detection 0.92", "segmentation 0.33", "(그림 p.13: 가장 높은 쪽 1.0 가까이, 낮은 쪽 0.33)"]),
              ("Modeling", PURPLE, ["rigid body 1.0 (꽃병 옆으로 눕히기)", "soft body 0.67 (실크 스카프)"]),
              ("Manipulation", PINK, ["style transfer 0.75", "colorization 0.08"]),
              ("Reasoning", RED, ["maze, sudoku, rule extrapolation ...", "(p.13: 1.0 ~ 0.05 사이로 넓게 분포)"])]
    for i, (n, c, items) in enumerate(layers):
        y = 4.6 - i * 1.4
        box(ax, 0.4 + i * 0.4, y, 2.6, 1.1, n, fc=c, bold=True, fs=12)
        for j, it in enumerate(items):
            txt(ax, 3.9 + i * 0.4, y + 0.8 - j * 0.35, "- " + it, 10, ha="left")
    ax.annotate("", xy=(11.8, 1.0), xytext=(11.8, 5.6), arrowprops=dict(arrowstyle="-|>", lw=2, color=DARK))
    txt(ax, 11.8, 3.3, "위 계층 위에\n아래 계층이 쌓임\n(논문 3절)", 9, rot=90)
    save(fig, "04_diag_hierarchy.png")


def cof_maze():
    fig, axs = plt.subplots(2, 5, figsize=(12.5, 4.6), gridspec_kw={"height_ratios": [3, 1]})
    # 5x5 cell toy maze: 0 wall, 1 path. path from S(0,0) to G(4,4) as a snake
    grid = np.zeros((5, 5)); path = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4)]
    for r, c in path: grid[r, c] = 1
    steps = [0, 2, 4, 6, 8]
    for k, s in enumerate(steps):
        ax = axs[0, k]; ax.imshow(grid, cmap="gray", vmin=0, vmax=1); ax.axis("off")
        r, c = path[s]
        ax.add_patch(Circle((c, r), 0.3, fc="red")); ax.add_patch(Circle((4, 4), 0.28, fc="lime", alpha=0.0 if s == 8 else 1))
        ax.set_title(f"프레임 {k * 48 + 1} (이동 {s}칸)", fontsize=9)
    for k in range(5):
        ax = axs[1, k]; ax.axis("off")
    ax = axs[1, 0]; ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.text(0.0, 0.5, "chain-of-frames: 빨간 원이 길을 따라 한 칸씩 움직이는\n프레임 열이 곧 '풀이 과정'이다.\n벽을 통과하면(illegal move) 실패 (논문 B.5절).", fontsize=10, va="center")
    ax = axs[1, 2]; ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.text(-0.3, 0.5, "비교: Nano Banana = 경로 전체를 한 장에 그림(한 번에)\nGemini 2.5 Pro T2T = 좌표 리스트 [(r,c), ...]를 글로 출력", fontsize=10, va="center")
    fig.suptitle("미로 풀이를 프레임 열로 보기 (일: 직접 그린 장난감 예. 실제 미로 아님)", fontsize=12, fontweight="bold")
    save(fig, "04_diag_cof_maze.png")


def vb_decode():
    fig, ax = new(12.5, 5.6)
    txt(ax, 6.2, 5.3, "Vision Banana의 발상: 정답을 '색'으로 칠하게 하고, 색에서 정답을 다시 읽는다 (VB 논문 2-3절)", 12, bold=True)
    box(ax, 0.2, 3.2, 2.6, 1.4, "프롬프트\n'cat=red, lock=pink,\nbackground=yellow\n로 semantic seg.'", fc=ORANGE, fs=9)
    box(ax, 3.4, 3.2, 2.6, 1.4, "Vision Banana\n(Nano Banana Pro를\ninstruction-tune)", fc=GREEN, fs=9)
    box(ax, 6.6, 3.2, 2.4, 1.4, "생성된 RGB 이미지\n픽셀이 지정한 색으로\n칠해짐", fc=BLUE, fs=9)
    box(ax, 9.6, 3.2, 2.7, 1.4, "복호: 각 픽셀을\nRGB 거리가 가장 가까운\n클래스 색에 배정", fc=YELLOW, fs=9)
    for a, b in [(2.8, 3.4), (6.0, 6.6), (9.0, 9.6)]:
        arrow(ax, (a, 3.9), (b, 3.9))
    txt(ax, 6.2, 2.4, "예: 픽셀 (250, 20, 30) -> red (255,0,0)와의 거리 = sqrt(25+400+900) = 36.4 / yellow (255,255,0)와는 약 235 -> 'cat'", 10)
    txt(ax, 6.2, 1.6, "깊이(depth)는 색 하나로 못 쓰므로: 멱변환으로 [0,inf) -> [0,1) 압축 후 RGB 큐브 모서리를 따라 흑->백으로 칠함 (가역, 아래 그림)", 10)
    txt(ax, 6.2, 0.8, "장점: 가중치 하나, 프롬프트만 변경, 원래 이미지 생성 능력 유지.  한계: 출력이 항상 RGB 이미지", 10, bold=True)
    save(fig, "04_diag_vb_decode.png")


def raymap_layout():
    fig, ax = new(11, 5.2)
    txt(ax, 5.5, 4.9, "'Rothko' raymap: 6채널 카메라 정보를 3채널 한 장에 배치 (논문 3.3절 설명을 도식화, 비율은 설명용)", 11, bold=True)
    ax.add_patch(Rectangle((0.5, 1.0), 4.4, 3.4, fc="#8aa8ff", ec=DARK, lw=1.5))
    ax.add_patch(Rectangle((1.7, 1.8), 2.0, 1.8, fc="#4cc9a0", ec=DARK, lw=1.5))
    txt(ax, 2.7, 2.7, "중앙: 광선 원점\n(translation)\n3ch", 9)
    txt(ax, 2.7, 4.1, "둘레: 광선 방향 (rotation) 3ch", 9)
    txt(ax, 6.6, 3.6, "원래 raymap = 픽셀마다 (원점 3 + 방향 3) = 6채널", 10, ha="left")
    txt(ax, 6.6, 3.0, "VAE/DiT는 3채널 RGB만 받으므로\n프레임을 공간적으로 나눠 담음", 10, ha="left")
    txt(ax, 6.6, 2.1, "-> 단일 decoder, 단일 loss 유지\n-> 카메라 포즈는 이 raymap에서 계산(후처리)", 10, ha="left", bold=True)
    save(fig, "04_diag_raymap_layout.png")


def arch_blocks():
    fig, ax = new(13, 7.2)
    txt(ax, 6.5, 6.9, "GenCeption 블록 다이어그램 (슬라이드 p.16 / 논문 Fig. 4에 모양과 손실 위치를 덧붙인 필자 도식)", 12, bold=True)
    box(ax, 0.2, 4.6, 1.9, 1.0, "입력 비디오\n81x480x832x3", fc=GRAY, fs=8.5)
    box(ax, 2.5, 4.6, 1.7, 1.0, "VAE enc.\n(frozen)", fc=BLUE, fs=9)
    box(ax, 4.6, 4.6, 1.8, 1.0, "영상 토큰\n32,760", fc=GREEN, fs=9)
    box(ax, 0.2, 3.0, 1.9, 1.0, "텍스트\n'Depth'", fc=GRAY, fs=9)
    box(ax, 2.5, 3.0, 1.7, 1.0, "text enc.\n(frozen)", fc=ORANGE, fs=9)
    box(ax, 4.6, 3.0, 1.8, 1.0, "텍스트 토큰", fc=ORANGE, fs=9)
    box(ax, 4.6, 1.4, 1.8, 1.0, "학습 토큰 x81\n(학습됨)", fc=PINK, fs=9)
    for y in (5.1, 3.5):
        arrow(ax, (2.1, y), (2.5, y)); arrow(ax, (4.2, y), (4.6, y))
    box(ax, 7.1, 1.4, 2.2, 4.2, "Pretrained DiT\n(Wan 2.1 1.3B/14B)\n전체 파인튜닝\nt = 0, 1 pass\n출력 부호 반전", fc="#a8d08d", fs=10, bold=True)
    for y in (5.1, 3.5, 1.9):
        arrow(ax, (6.4, y), (7.1, y))
    box(ax, 9.9, 4.6, 1.5, 1.0, "영상 토큰\n(출력)", fc=GREEN, fs=9)
    box(ax, 11.7, 4.6, 1.2, 1.0, "VAE dec.\n(frozen)", fc=BLUE, fs=9)
    arrow(ax, (9.3, 5.1), (9.9, 5.1)); arrow(ax, (11.4, 5.1), (11.7, 5.1))
    txt(ax, 11.6, 6.1, "Dense: depth, normal, seg, DensePose,\nraymap = RGB 영상 (L2는 latent에서)", 9)
    box(ax, 9.9, 1.4, 1.5, 1.0, "학습 토큰\n(출력)", fc=PINK, fs=9)
    box(ax, 11.7, 1.4, 1.2, 1.0, "MLP\n(학습)", fc=RED, fs=9)
    arrow(ax, (9.3, 1.9), (9.9, 1.9)); arrow(ax, (11.4, 1.9), (11.7, 1.9))
    txt(ax, 11.6, 0.8, "Sparse: 2D/3D keypoint, (K차원/프레임)\nL2는 출력 공간에서", 9)
    txt(ax, 6.5, 0.2, "눈송이=frozen: VAE enc/dec, text enc.   불꽃=학습: DiT, 학습 토큰, MLP  (슬라이드의 아이콘 관례)", 9, color="#555555")
    save(fig, "04_diag_arch_blocks.png")


def token_layout():
    fig, ax = new(13, 5.4)
    txt(ax, 6.5, 5.1, "DiT 입력 토큰 시퀀스와 attention (누가 누구를 보는가). 논문은 '학습 토큰을 입력에 추가'까지만 밝힘, 마스크는 확인 불가 -> 전면 self-attn 가정(추정)", 10.5, bold=True)
    ax.add_patch(Rectangle((0.5, 3.3), 8.5, 0.7, fc=GREEN, ec=DARK)); txt(ax, 4.75, 3.65, "영상 토큰 21x30x52 = 32,760 (시간 x 높이 x 너비)", 10)
    ax.add_patch(Rectangle((9.0, 3.3), 1.2, 0.7, fc=PINK, ec=DARK)); txt(ax, 9.6, 3.65, "학습 x81", 9)
    ax.add_patch(Rectangle((0.5, 1.9), 3.0, 0.7, fc=ORANGE, ec=DARK)); txt(ax, 2.0, 2.25, "텍스트 토큰 (cross-attn 경로)", 9)
    arrow(ax, (2.0, 2.6), (3.0, 3.3), ls="--")
    txt(ax, 6.5, 1.5, "3D RoPE: 영상 토큰은 (t,h,w)에 따른 회전 위치. 학습 토큰은 공간 위치를 모르므로 학습 가능 위치, 시간은 81 -> 21 범위로 보간", 10)
    txt(ax, 6.5, 0.9, "강조되는 것: 영상 토큰 32,760개가 압도적 다수이고 학습 토큰 81개는 소수의 '질문자'(프레임마다 영상 토큰을 읽어 요약; 추정)", 10)
    txt(ax, 6.5, 0.3, "희생: 학습 토큰은 처음부터 학습되어 사전학습 attention 역학을 흔든다 (논문 4.5절의 joint training 악화 원인 추정)", 10, color="#b00000")
    save(fig, "04_diag_token_layout.png")


def dense_sparse():
    fig, ax = new(12.5, 5.6)
    txt(ax, 6.2, 5.3, "Dense 경로와 Sparse 경로: 같은 DiT, 다른 출구, 같은 L2 (논문 3.3, 3.5절)", 12, bold=True)
    box(ax, 0.3, 3.4, 2.6, 1.2, "Dense 출력\n(픽셀마다 값)\ndepth, normal, mask, pose, raymap", fc=BLUE, fs=9)
    box(ax, 3.4, 3.4, 2.4, 1.2, "영상 토큰\n(21x30x52 x D)", fc=GREEN, fs=9)
    box(ax, 6.3, 3.4, 2.2, 1.2, "VAE decoder\n(frozen)\n-> RGB 비디오", fc=BLUE, fs=9)
    box(ax, 9.0, 3.4, 3.3, 1.2, "loss: L2( 예측 latent , VAE(정답 RGB 영상) )\n= latent 공간 L2", fc=YELLOW, fs=9)
    arrow(ax, (2.9, 4.0), (3.4, 4.0)); arrow(ax, (5.8, 4.0), (6.3, 4.0)); arrow(ax, (8.5, 4.0), (9.0, 4.0))
    box(ax, 0.3, 1.4, 2.6, 1.2, "Sparse 출력\n(소수의 숫자)\n2D/3D keypoint", fc=PINK, fs=9)
    box(ax, 3.4, 1.4, 2.4, 1.2, "학습 토큰 x81\n(프레임당 1개)", fc=PINK, fs=9)
    box(ax, 6.3, 1.4, 2.2, 1.2, "MLP\n(학습)\n-> K차원/프레임", fc=RED, fs=9)
    box(ax, 9.0, 1.4, 3.3, 1.2, "loss: L2( MLP 출력 , 정답 좌표 )\n= 출력 공간 L2", fc=YELLOW, fs=9)
    arrow(ax, (2.9, 2.0), (3.4, 2.0)); arrow(ax, (5.8, 2.0), (6.3, 2.0)); arrow(ax, (8.5, 2.0), (9.0, 2.0))
    txt(ax, 6.2, 0.6, "'하나의 loss' = 둘 다 L2 (종류는 하나). 다만 어디서(latent vs 출력) 재는지가 다르고, sparse에만 MLP가 있다 -> p.17 '진짜 head-free는 아님'", 10, bold=True)
    save(fig, "04_diag_dense_sparse.png")


def taxonomy():
    fig, ax = new(12, 6.2)
    txt(ax, 6, 5.9, "p.19 오른쪽 2x2 분류: 무엇을 통일했는가 (슬라이드 + 대표 모델 예는 필자 추가, 일)", 12, bold=True)
    cells = [("Specialized Vision Model", "backbone 따로 + head 따로 + loss 따로", "예: YOLO, 각 task 전용 모델", RED, 0.5, 3.0),
             ("Specialized-Head Vision Model", "backbone 통일, head/loss는 task별", "예: ViT 백본 + 분할 head / 깊이 head", ORANGE, 6.2, 3.0),
             ("Specialized-Loss Vision Model", "backbone+head 통일, loss는 task별", "예: 통일 head, task별 loss", YELLOW, 0.5, 0.3),
             ("Unified Vision Model (Ours)", "backbone + head + loss 모두 통일, task는 프롬프트로", "GenCeption (단 sparse는 MLP가 추가, p.17)", GREEN, 6.2, 0.3)]
    for t, a, b, c, x, y in cells:
        box(ax, x, y, 5.3, 2.5, f"{t}\n\n{a}\n{b}", fc=c, fs=10)
    ax.add_patch(Rectangle((6.15, 0.25), 5.4, 2.6, fill=False, ec="blue", lw=3))
    save(fig, "04_diag_taxonomy.png")


def syn_data():
    fig, ax = new(12.5, 5.2)
    txt(ax, 6.2, 4.9, "합성 데이터 파이프라인 (논문 3.4절)", 12, bold=True)
    box(ax, 0.2, 3.2, 2.4, 1.1, "RenderPeople 3D 인물\n800개", fc=BLUE, fs=9)
    box(ax, 0.2, 1.8, 2.4, 1.1, "CMU mocap 동작\n200개", fc=BLUE, fs=9)
    box(ax, 0.2, 0.4, 2.4, 1.1, "3D 장면 / HDRI 배경\n초점거리, 카메라 궤적", fc=BLUE, fs=9)
    box(ax, 3.4, 1.8, 2.4, 1.6, "Blender 렌더\n-> 영상 7,500개", fc=GREEN, fs=10, bold=True)
    for y in (3.7, 2.3, 0.9):
        arrow(ax, (2.6, y), (3.4, 2.6))
    box(ax, 6.6, 3.5, 2.6, 0.9, "RGB (입력)", fc=GRAY, fs=9)
    box(ax, 6.6, 2.4, 2.6, 0.9, "렌더 패스: normal,\ndepth, mask", fc=YELLOW, fs=9)
    box(ax, 6.6, 1.3, 2.6, 0.9, "리그된 관절: 2D/3D\nkeypoint, dense pose", fc=YELLOW, fs=9)
    box(ax, 6.6, 0.2, 2.6, 0.9, "카메라 궤적: raymap", fc=YELLOW, fs=9)
    for y in (3.9, 2.85, 1.75, 0.65):
        arrow(ax, (5.8, 2.6), (6.6, y))
    box(ax, 10.0, 1.4, 2.3, 1.6, "미리 latent/임베딩\n계산해 캐시\n(오프라인)", fc=PURPLE, fs=9)
    arrow(ax, (9.2, 2.2), (10.0, 2.2))
    save(fig, "04_diag_syn_data.png")


def layers_transfer():
    fig, ax = new(12, 5.4)
    txt(ax, 6, 5.1, "'사전학습 레이어를 k개 가져온다'의 의미 (p.22 실험 설계의 도식화; k = 0, 8, 16, 24, 32, 40)", 11.5, bold=True)
    for r, k in enumerate([0, 16, 40]):
        y = 3.9 - r * 1.4
        txt(ax, 0.8, y + 0.2, f"k = {k}", 11, bold=True)
        for i in range(40):
            c = GREEN if i < k else GRAY
            ax.add_patch(Rectangle((1.6 + i * 0.24, y), 0.2, 0.45, fc=c, ec=DARK, lw=0.5))
        txt(ax, 11.5, y + 0.2, ["scratch\n(전부 무작위)", "앞 16층만\n사전학습", "전부 사전학습"][r], 9)
    txt(ax, 6, 0.7, "초록 = 비디오 생성 사전학습 가중치로 초기화, 회색 = 무작위 초기화. 어느 층을 가져오는지(앞쪽인지)는 슬라이드/논문에 명시 없음 (확인 불가)", 9.5, color="#b00000")
    txt(ax, 6, 0.2, "결과: k가 클수록 학습 loss가 빨리 내려간다 (p.22, 논문 Fig. 9)", 10, bold=True)
    save(fig, "04_diag_layers_transfer.png")


if __name__ == "__main__":
    for f in [nlp_vs_cv, prompting_ladder, timeline, video_shapes, diffusion_vs_ff, veo_pipeline, hierarchy,
              cof_maze, vb_decode, raymap_layout, arch_blocks, token_layout, dense_sparse, taxonomy, syn_data, layers_transfer]:
        f()
