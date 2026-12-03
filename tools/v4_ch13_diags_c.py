#!/usr/bin/env python
"""Chapter 13 diagrams, part C (related concepts, WorldMem toy, latent vs RGB, cross-week map).
Run: python -P tools/v4_ch13_diags_c.py"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch13_lib import *
import numpy as np


def kv_cache():
    fig, axs = plt.subplots(1, 2, figsize=(12.4, 4.6), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axs[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    ax.set_title("KV 캐시: 이미 본 토큰의 K, V를 저장해 두고 새 토큰의 Q만 계산", fontsize=10.5)
    for i in range(4):
        box(ax, 0.5 + i * 1.5, 3.6, 1.3, 0.8, f"토큰 {i+1}\nK{i+1}, V{i+1}", GREEN, fs=9)
    box(ax, 6.7, 3.6, 1.6, 0.8, "새 토큰 5\n(Q5, K5, V5 계산)", YELLOW, fs=9)
    ax.text(3.2, 4.65, "캐시에 저장됨 (다시 계산 안 함)", ha="center", fontsize=9, color="#2a6")
    box(ax, 2.0, 1.6, 4.2, 0.9, "Attention(Q5, [K1..K5], [V1..V5])", ORANGE, fs=10)
    arrow(ax, (3.2, 3.6), (3.6, 2.5)); arrow(ax, (7.5, 3.6), (5.6, 2.5))
    box(ax, 6.9, 1.6, 2.6, 0.9, "다음 단어 확률", BLUE, fs=10)
    arrow(ax, (6.2, 2.05), (6.9, 2.05))
    ax.text(5.0, 0.7, "캐시는 메모리를 먹는다: 토큰이 늘수록 K, V 저장량도 선형으로 늘어난다", ha="center", fontsize=9.5, color="#a33")
    ax = axs[1]
    N = np.arange(1, 101)
    ax.plot(N, N * (N + 1) / 2, color=RED, lw=2, label="캐시 없음: 매 단계 앞 토큰의 K,V 재계산 (누적 n(n+1)/2)")
    ax.plot(N, N, color="#2a6", lw=2, label="캐시 있음: 단계마다 새 토큰 1개만 계산 (누적 n)")
    ax.set_xlabel("생성한 토큰 수 n"); ax.set_ylabel("K,V 계산한 토큰 수(누적)")
    ax.legend(fontsize=8, loc="upper left")
    ax.set_title("n=100이면 5,050 대 100 (일: 토이 계산)", fontsize=10)
    fig.suptitle("(일: 직접 그린 도식) KV 캐시의 기본 아이디어 (일반 지식)", fontsize=11)
    save(fig, "13_diag_kv_cache.png")


def retrieval_toy():
    items = {"긴 복도, 문이 있는 곳": (0.9, 0.3), "주방 도마": (-0.4, 0.9), "비 오는 골목": (-0.8, -0.5),
             "복도 끝의 문": (0.8, 0.5), "공원 벤치": (0.1, -0.9)}
    q = np.array([0.95, 0.35])
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    ax.set_aspect("equal"); ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2)
    ax.axhline(0, color="#ccc"); ax.axvline(0, color="#ccc")
    th = np.linspace(0, 2 * np.pi, 200); ax.plot(np.cos(th), np.sin(th), color="#ddd")
    sims = {}
    for k, v in items.items():
        v = np.array(v); sims[k] = float(q @ v / (np.linalg.norm(q) * np.linalg.norm(v)))
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#2a6" if sims[k] > 0.9 else "#888", lw=1.6))
        ax.text(v[0] * 1.12, v[1] * 1.12, k, fontsize=8, ha="center")
    ax.annotate("", xy=q, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.4))
    ax.text(q[0] * 1.05, q[1] - 0.12, "질의(query)", color="#a33", fontsize=9, ha="center")
    ax.set_title("임베딩 공간(2차원 토이): 방향이 비슷할수록 비슷한 내용", fontsize=10)
    ax = axs[1]
    order = sorted(sims.items(), key=lambda kv: -kv[1])
    ax.barh([k for k, _ in order][::-1], [v for _, v in order][::-1], color=[GREEN if v > 0.9 else GRAY for _, v in order][::-1], ec=DARK)
    for i, (k, v) in enumerate(order[::-1]):
        ax.text(max(v, 0) + 0.02, i, f"{v:.2f}", va="center", fontsize=9)
    ax.set_xlim(-1, 1.2)
    ax.set_title("코사인 유사도 순위 -> 상위 k=2개를 꺼내 쓴다 (top-k 검색)", fontsize=10)
    fig.suptitle("(일: 직접 계산) 임베딩 검색의 기본: 질의와 저장된 기억의 코사인 유사도로 읽을 기억을 고른다 (일반 지식, 토이 수치)", fontsize=10.5)
    save(fig, "13_diag_retrieval_toy.png")


def memory_lifecycle():
    W, H = 13.6, 6.6
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 기억의 생애: 쓰기 -> 저장 -> 읽기 -> 갱신 -> 잊기, 그리고 각 방법의 대표 선택", W, H)
    stages = [("쓰기 (write)", BLUE), ("저장 (store)", GREEN), ("읽기 (read)", YELLOW), ("갱신 (update)", ORANGE), ("잊기 (forget)", PINK)]
    X0, CW, STEP = 2.6, 2.05, 2.15
    for i, (t, c) in enumerate(stages):
        x = X0 + i * STEP
        box(ax, x, 5.0, CW, 0.8, t, c, fs=11, bold=True)
    rows = [
        ("명시적\n(GEN3C 등)", ["깊이 추정 후\n3D 점으로 들어 올림", "점 구름 / 가우시안", "목표 카메라로 렌더", "새 프레임 점을 추가", "확인 불가"]),
        ("암묵적\n(Context-as-Memory)", ["생성 프레임을\n포즈와 함께 추가", "프레임 latent 전체", "FOV 겹침 검색 + 연결", "새 프레임 추가", "삭제 없음. 검색에서\n안 뽑히면 잊은 셈"]),
        ("MosaicMem", ["패치를 깊이로\n3D에 들어 올림", "패치 + 3D 위치", "보이는 패치 선택 + Warp", "청크 생성 후 기록", "삭제·이동·복제\n가능(편집용)"]),
        ("LiveWorld", ["정적: SLAM 점 구름\n동적: monitor 등록", "점 구름 + monitor", "목표 궤적에 투영", "monitor가 계속 진행", "monitor 수 M 제한,\n가장 먼 것 폐기"]),
    ]
    for r, (name, cells) in enumerate(rows):
        y = 3.9 - r * 1.15
        box(ax, 0.2, y, 2.25, 0.95, name, "#e6e6e6", fs=8.8, bold=True)
        for i, c in enumerate(cells):
            box(ax, X0 + i * STEP, y, CW, 0.95, c, "#f4f4f4", fs=8.3)
    save(fig, "13_diag_memory_lifecycle.png")


def worldmem_bank():
    fig, axs = plt.subplots(1, 2, figsize=(12.4, 4.6), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axs[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    ax.set_title("WorldMem: 메모리 단위 = (프레임 토큰, 포즈, 타임스탬프)", fontsize=10.5)
    units = [("m1", 0.8, 5), ("m2", 0.5, 40), ("m3", 0.3, 8), ("m4", 0.85, 90)]
    for i, (n, o, t) in enumerate(units):
        box(ax, 0.3 + i * 2.35, 2.9, 2.1, 1.3, f"{n}\n겹침 o={o}\n시점차 d={t}", BLUE, fs=9.5)
    wo, wt = 1.0, 0.01
    alphas = [o * wo - d * wt for _, o, d in units]
    for i, (a, (_, o, d)) in enumerate(zip(alphas, units)):
        box(ax, 0.3 + i * 2.35, 1.3, 2.1, 0.8, f"a = o*w_o - d*w_t\n= {a:.2f}", GREEN if a == max(alphas) else GRAY, fs=8.5)
        arrow(ax, (1.35 + i * 2.35, 2.9), (1.35 + i * 2.35, 2.1))
    ax.text(5.0, 0.6, "토이: w_o=1, w_t=0.01 (논문의 가중치 값은 확인 불가). 가장 높은 것부터 고르고,\n이미 고른 것과 너무 비슷한(유사도 > tr) 후보는 지운다", ha="center", fontsize=9, color="#a33")
    ax = axs[1]
    ax.bar([u[0] for u in units], alphas, color=[GREEN if a == max(alphas) else GRAY for a in alphas], ec=DARK)
    for i, a in enumerate(alphas):
        ax.text(i, a + 0.01, f"{a:.2f}", ha="center", fontsize=9)
    ax.set_ylim(-0.7, 1.0)
    ax.axhline(0, color="#777")
    ax.set_title("신뢰도 순위 (시점차 90은 겹침이 커도 큰 감점)", fontsize=10)
    fig.suptitle("(일: 직접 계산, 토이) WorldMem의 메모리 검색 알고리즘 1의 아이디어: 겹침 점수 - 시간 차 벌점", fontsize=10.5)
    save(fig, "13_diag_worldmem_bank.png")


def latent_vs_rgb():
    W, H = 12.4, 5.8
    fig, ax = new(W, H)
    title(ax, "(일: 직접 계산, 토이) 왜 latent 메모리는 가벼운가: 프레임 한 장 기준 저장 원소 수", W, H)
    # RGB
    box(ax, 0.4, 3.4, 5.4, 1.2, "RGB 점 구름 메모리\n프레임 640x352 = 225,280 픽셀 -> 점 225,280개\n(점마다 3차원 좌표 + RGB 색)", RED, fs=9.5)
    box(ax, 6.4, 3.4, 5.6, 1.2, "latent 메모리 (LSM-World)\nVAE 공간 stride s=8 가정: 80x44 = 3,520 칸 -> 점 3,520개\n(점마다 3차원 좌표 + C차원 latent)", GREEN, fs=9.5)
    txt(ax, 6.2, 2.75, "점 개수 비율 = s^2 = 64배  (논문 캡션: 'cache footprint를 VAE 압축률의 제곱만큼 줄인다')", fs=10.5, bold=True)
    box(ax, 0.4, 0.5, 5.4, 1.6, "읽을 때: 렌더(픽셀 해상도) -> VAE 인코딩 -> latent\n= '렌더-인코드 왕복'이 매 단계 필요\n(VAE 재구성 오차와 분포 불일치도 섞임)", "#f9dede", fs=9.2)
    box(ax, 6.4, 0.5, 5.6, 1.6, "읽을 때: 점을 목표 카메라 격자(latent 해상도)에\n바로 투영(z-buffer) -> 이미 latent라 그대로 사용\n논문: 최대 10.57배 빠름, 3D 캐시 GPU 메모리 최대 55배 적음", "#dff0d8", fs=9.2)
    save(fig, "13_diag_latent_vs_rgb.png")


def world_model_loop():
    W, H = 12.6, 5.6
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 메모리를 가진 세계 모델의 순환: 행동/카메라 -> (메모리 읽기) -> 생성 -> (메모리 쓰기)", W, H)
    box(ax, 0.3, 3.2, 2.4, 1.0, "사용자 입력\n카메라 궤적 C, 텍스트 L", BLUE, fs=9.5)
    box(ax, 3.4, 3.2, 2.6, 1.0, "메모리 읽기\n(지금 필요한 과거만)", YELLOW, fs=10)
    box(ax, 6.7, 3.2, 2.6, 1.0, "생성기 (비디오 DiT)\n+ 컨텍스트 프레임", ORANGE, fs=10)
    box(ax, 10.0, 3.2, 2.3, 1.0, "새 프레임/청크 X", GREEN, fs=10)
    for a, b in [(2.7, 3.4), (6.0, 6.7), (9.3, 10.0)]:
        arrow(ax, (a, 3.7), (b, 3.7))
    box(ax, 4.5, 1.0, 4.6, 1.0, "메모리 (3D 캐시 / 프레임 뱅크 / 패치 / monitor)", GREEN, fs=10)
    arrow(ax, (11.1, 3.2), (9.1, 1.6), color="#a33", rad=0.1)
    txt(ax, 10.7, 2.3, "쓰기(write)", fs=10, color="#a33", bold=True)
    arrow(ax, (4.7, 2.0), (4.7, 3.2), color="#2a6")
    txt(ax, 3.9, 2.6, "읽기", fs=10, color="#2a6", bold=True)
    txt(ax, 6.3, 0.35, "생성기는 매 단계 짧은 컨텍스트만 보지만, 메모리가 있어 '지나온 곳'의 정보가 계속 살아 있다", fs=9.5)
    save(fig, "13_diag_world_model_loop.png")


def weeks_map():
    W, H = 12.8, 6.2
    fig, ax = new(W, H)
    title(ax, "(일: 직접 그린 도식) 이 교재의 앞 장들에서 '기억'과 닿는 곳 (장 이름으로 연결)", W, H)
    rows = [
        ("앞선 주차: 비디오 생성, 세계 모델, forcing", "자기회귀로 청크를 이어 만들 때, 앞 청크가 곧 컨텍스트(짧은 작업 기억)", BLUE),
        ("09장 오디오-비디오 (Syncphony)", "이전 구간을 조건으로 다음 구간 생성 + 먼 과거는 해상도를 낮춰 압축(Pyramid Flow)", GREEN),
        ("10장 VLM", "이미지·비디오 토큰이 LLM 컨텍스트 창을 먹는다: '토큰 예산', 토큰 압축", YELLOW),
        ("11장 VLA", "행동 청크(action chunk), 미래를 그리는 WAM: 짧은 지평선의 예측 상태", ORANGE),
        ("12장 RL Token", "VLA 상태를 1 x 2048 토큰으로 압축(병목), replay buffer에 경험 저장", PURPLE),
        ("13장 Memory (이 장)", "장기 공간 기억: 되돌아와도 같은 장면, 명시적 대 암묵적 대 혼합", PINK),
    ]
    for i, (a, b, c) in enumerate(rows):
        y = 5.0 - i * 0.85
        box(ax, 0.3, y, 4.4, 0.7, a, c, fs=9.5, bold=True)
        box(ax, 4.9, y, 7.6, 0.7, b, "#f5f5f5", fs=9)
    save(fig, "13_diag_weeks_map.png")


def explicit_implicit_axes():
    fig, ax = plt.subplots(figsize=(7.6, 6.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.set_xlabel("메모리가 구조(3D 기하)를 명시적으로 가진 정도 ->", fontsize=10)
    ax.set_ylabel("동적·비강체 장면을 다루는 유연함 ->", fontsize=10)
    pts = [("GEN3C, VMem,\nVWM 등 명시적", 8.5, 2.5, RED), ("Context-as-Memory,\nWorldMem 등 암묵적", 1.5, 8.0, BLUE),
           ("MosaicMem\n(혼합)", 6.2, 6.8, GREEN), ("LiveWorld\n(명시적 + 동적 보완)", 7.8, 5.0, YELLOW)]
    for n, x, y, c in pts:
        ax.scatter([x], [y], s=900, color=c, ec=DARK, zorder=3)
        ax.text(x, y - 1.2, n, ha="center", fontsize=9)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("(일: 직접 그린 도식) 개념 지도: 위치는 필자의 정성적 배치이며 측정값이 아님", fontsize=10.5)
    save(fig, "13_diag_design_axes.png")


if __name__ == "__main__":
    for fn in (kv_cache, retrieval_toy, memory_lifecycle, worldmem_bank, latent_vs_rgb, world_model_loop, weeks_map, explicit_implicit_axes):
        fn()
