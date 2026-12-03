#!/usr/bin/env python
"""Ch11 diagrams, part A: basics (robot, observation/action, BC, tokens, chunking, flow). Run via tools/v4_ch11_diags.py"""
import numpy as np
from v4_ch11_lib import *


@register("11_diag_robot_dof")
def robot_dof():
    setup()
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axs[0]
    L1, L2 = 0.4, 0.3

    def fk(q1, q2):
        a, b = np.radians(q1), np.radians(q1 + q2)
        j = (L1 * np.cos(a), L1 * np.sin(a))
        e = (j[0] + L2 * np.cos(b), j[1] + L2 * np.sin(b))
        return j, e
    for (q1, q2), col, lab in [((40, 50), "#1f77b4", "before q=(40, 50) deg"), ((45, 50), "#d62728", "after  q=(45, 50) deg")]:
        j, e = fk(q1, q2)
        ax.plot([0, j[0], e[0]], [0, j[1], e[1]], "-o", color=col, lw=4, ms=9, label=f"{lab}: end-effector=({e[0]:.4f}, {e[1]:.4f})")
    ax.plot([-0.1, 0.5], [0, 0], color="#555", lw=6)
    ax.text(-0.02, 0.03, "base (joint 1)", ha="right", fontsize=9)
    ax.annotate("", xy=(0.2567, 0.5817), xytext=(0.3064, 0.5571), arrowprops=dict(arrowstyle="->", color="#2ca02c", lw=2))
    ax.text(0.0, 0.67, "Δ end-effector = (-0.0497, +0.0246) m\n(joint 1 만 +5° 돌렸을 때)", fontsize=9, color="#2ca02c")
    ax.set_xlim(-0.15, 0.55); ax.set_ylim(-0.1, 0.75); ax.set_aspect("equal")
    ax.legend(loc="lower right", fontsize=8, bbox_to_anchor=(1.0, 0.04)); ax.set_title("2-link 팔(평면): 관절 각도 q -> 손끝 위치 (순운동학, 일)", fontsize=11)
    ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
    ax = axs[1]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    box(ax, 0.2, 8.0, 9.6, 1.5, "한 팔 = 관절(joint) 6~7개 + 그리퍼 1개\n관절 하나 = 독립 자유도(DoF) 1개", fc="#f0f0f0", fs=11)
    rows = [("6-DoF 팔 + 그리퍼", "6 + 1 = 7 차원", "UR5e 단일 팔 (7차원)"),
            ("양팔 (bimanual)", "2 x (6 + 1) = 14 차원", "Trossen/ARX/UR5e 양팔"),
            ("양팔 + 이동 베이스", "14 + 2 = 16 (비홀로노믹)\n14 + 3 = 17 (홀로노믹)", "Mobile ALOHA 류"),
            ("가장 큰 로봇 (pi0)", "18 차원", "나머지는 0 으로 padding")]
    for i, (a, b, c) in enumerate(rows):
        y = 6.2 - i * 1.6
        box(ax, 0.2, y, 3.1, 1.3, a, fc=C_IMG, fs=9); box(ax, 3.4, y, 3.1, 1.3, b, fc=C_ACT, fs=9); box(ax, 6.6, y, 3.2, 1.3, c, fc="#ffffff", fs=8.5)
    text(ax, 5, 0.4, "(논문) pi0 V-C절의 로봇별 차원 수, (일) 도식", fs=8, color="#555")
    save(fig, "11_diag_robot_dof")


@register("11_diag_obs_action")
def obs_action():
    fig, ax = new(12.5, 6)
    ax.set_xlim(0, 26); ax.set_ylim(0, 12)
    text(ax, 5.5, 11.4, "관측 (observation) o_t", fs=13, bold=True)
    for i, nm in enumerate(["카메라 1\n(손목 왼)", "카메라 2\n(손목 오른)", "카메라 3\n(베이스)"]):
        x = 0.5 + i * 3.6
        ax.add_patch(Rectangle((x, 7.4), 3.2, 3.2, fc="#d9e8f5", ec="#444"))
        ax.text(x + 1.6, 9.5, nm, ha="center", va="center", fontsize=9)
        ax.text(x + 1.6, 8.0, "224 x 224 x 3\n= 150,528 개 숫자", ha="center", va="center", fontsize=8)
    box(ax, 0.5, 5.0, 10.4, 1.7, "로봇 상태 (proprioception) q_t : 관절 각도 14 개 (+ 그리퍼)\n예) [0.12, -0.50, 0.83, ..., 0.05]  (rad)", fc=C_STATE, fs=9.5)
    box(ax, 0.5, 3.0, 10.4, 1.5, "작업 지시 l = \"fold shirt\"  ->  토큰 id 몇 개 (예: 3~20 개)", fc=C_TXT, fs=9.5)
    text(ax, 5.7, 2.0, "한 시점 입력 크기 = 3 x 150,528 + 14 + (토큰 수) ~ 45 만 개 숫자", fs=10, color="#444")
    arrow(ax, (11.2, 7), (13.0, 7), lw=2)
    box(ax, 13.0, 5.4, 3.4, 3.2, "정책\nπ(a | o, l)\n(VLA)", fc="#eeeeee", fs=12, bold=True)
    arrow(ax, (16.6, 7), (18.2, 7), lw=2)
    text(ax, 21.8, 11.4, "행동 (action) a_t   (14 차원, 한 제어 주기분)", fs=12.5, bold=True)
    names = ["왼팔 j1", "j2", "j3", "j4", "j5", "j6", "왼 그리퍼", "오른팔 j1", "j2", "j3", "j4", "j5", "j6", "오른 그리퍼"]
    vals = [0.10, -0.52, 0.80, 0.0, 0.31, -0.07, 1.0, 0.11, -0.48, 0.77, 0.0, 0.29, -0.05, 0.0]
    for i in range(14):
        col = 0 if i < 7 else 1
        r = i % 7
        x = 18.5 + col * 3.4; y = 9.9 - r * 1.05
        box(ax, x, y, 3.3, 0.95, f"{names[i]} = {vals[i]:+.2f}", fc=C_ACT if r < 6 else "#ffd966", fs=8)
    text(ax, 21.8, 2.4, "관절 목표 각도 6 개 + 그리퍼(1=닫음, 0=염)\n한 팔 7 개 x 양팔 = 14 개 (예시 숫자는 가정, 일)", fs=9, color="#444")
    ax.text(0.5, 0.5, "제어 주기 50 Hz 라면 20 ms 마다 위 14 개 숫자를 한 번 보낸다. 행동 chunk H=50 이면 이런 벡터 50 개(= 1 초분, 50 x 14 = 700 개 숫자)를 한 번에 낸다. (일)", fontsize=9.5)
    save(fig, "11_diag_obs_action")


@register("11_diag_control_loop")
def control_loop():
    fig, ax = new(12, 5.2); ax.set_xlim(0, 24); ax.set_ylim(0, 10)
    nodes = [(1, 6.5, "카메라 3 대\n+ 관절 센서 q_t", C_IMG), (7, 6.5, "정책 (VLA)\n추론 73 ms (pi0, RTX 4090)", "#eeeeee"),
             (14, 6.5, "행동 chunk\na_t ... a_{t+49}\n(50 x 18)", C_ACT), (20, 6.5, "저수준 제어기\n+ 로봇 팔", C_STATE)]
    for x, y, t, c in nodes:
        box(ax, x, y, 4.2, 2.4, t, fc=c, fs=10)
    for x0, x1 in [(5.2, 7), (11.2, 14), (18.2, 20)]:
        arrow(ax, (x0, 7.7), (x1, 7.7), lw=2)
    box(ax, 8.5, 1.0, 8, 2.2, "세상이 바뀐다 (물체, 조명, 옷감의 주름)\n-> 다음 관측이 바뀐다", fc="#fffbe6", fs=10)
    arrow(ax, (22.1, 6.5), (16.5, 2.5), rad=-0.2, lw=2); arrow(ax, (8.5, 2.1), (3.1, 6.5), rad=-0.2, lw=2)
    text(ax, 12, 9.6, "닫힌 루프(closed loop): 관측 -> 행동 -> 세상 변화 -> 새 관측", fs=12, bold=True)
    text(ax, 12, 4.9, "pi0: 50 Hz 로봇은 25 개 실행(0.5 s) 후 재추론, 20 Hz 로봇은 16 개 실행(0.8 s) 후 재추론 (논문 부록 D)", fs=9, color="#444")
    save(fig, "11_diag_control_loop")


@register("11_diag_bc_dataset")
def bc_dataset():
    fig, ax = new(12.5, 5.8); ax.set_xlim(0, 25); ax.set_ylim(0, 11)
    text(ax, 8.5, 10.4, "원격조종(teleoperation) 시연 1 편 = 시점별 (관측, 행동) 표", fs=12, bold=True)
    hdr = ["t", "이미지 3 장", "상태 q_t (일부)", "지시 l", "사람의 행동 a_t (일부)"]
    xs = [0.3, 1.6, 6.3, 10.4, 13.6]; ws = [1.2, 4.5, 3.9, 3.0, 4.4]
    for h, x, w in zip(hdr, xs, ws):
        box(ax, x, 8.7, w, 1.0, h, fc="#dddddd", fs=9, bold=True)
    rows = [(0, "[셔츠 펼침]", "[0.12, -0.50, ...]", "fold shirt", "[0.10, -0.52, ..., 0]"),
            (1, "[손 접근]", "[0.13, -0.49, ...]", "fold shirt", "[0.11, -0.50, ..., 0]"),
            (2, "[소매 잡음]", "[0.15, -0.46, ...]", "fold shirt", "[0.14, -0.45, ..., 1]"),
            (3, "[들어 올림]", "[0.19, -0.40, ...]", "fold shirt", "[0.19, -0.39, ..., 1]"),
            ("...", "...", "...", "...", "...")]
    cols = ["#ffffff", C_IMG, C_STATE, C_TXT, C_ACT]
    for k, r in enumerate(rows):
        y = 7.5 - k * 1.2
        for v, x, w, c in zip(r, xs, ws, cols):
            box(ax, x, y, w, 1.0, str(v), fc=c, fs=8.5)
    box(ax, 18.8, 5.0, 5.8, 4.4, "지도 학습 (behavior cloning)\n\n입력 (o_t, l)\n출력 a_t 를 정답으로\n\nloss = || π(o_t, l) - a_t ||²\n\n(이미지 분류와 같은 모양)", fc="#fff4e0", fs=9.5)
    arrow(ax, (18.0, 7.2), (18.8, 7.2), lw=2)
    text(ax, 12.5, 1.5, "규모 감각: pi0 사전학습 약 10,000 시간 / 9.03 억 시점(자체 데이터), OXE 1M 에피소드 / 22 로봇 형태 / 60 데이터셋 (논문). 표의 숫자는 가정 (일)", fs=9, color="#444")
    save(fig, "11_diag_bc_dataset")


@register("11_diag_compounding")
def compounding():
    setup()
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    rng = np.random.default_rng(3)
    ax = axs[0]
    T = 100; t = np.arange(T)
    for _ in range(6):
        e = np.cumsum(rng.normal(0, 0.012, T)); ax.plot(t, e * 0.15, color="#bbbbbb", lw=1)
    ax.fill_between(t, -0.05, 0.05, color="#cfe8cf", alpha=0.8, label="전문가가 방문한 영역(학습 분포)")
    d = 0.0; path = []
    for i in range(T):
        out = max(0.0, abs(d) - 0.05)
        err = 0.012 * rng.normal() + 0.004 + 0.18 * out
        d += err; path.append(d)
    ax.plot(t, path, color="#d62728", lw=2.5, label="학습한 정책의 궤적 (작은 오차가 눈덩이처럼)")
    ax.axhline(0, color="#2ca02c", lw=1.5, ls="--", label="전문가 궤적")
    ax.set_title("오차 누적 (compounding error) 토이 시뮬레이션 (일, 가정 값)", fontsize=10); ax.set_xlabel("시간 단계 t"); ax.set_ylabel("전문가와의 거리"); ax.legend(fontsize=8, loc="upper left")
    ax = axs[1]
    Ts = np.array([10, 50, 100, 200]); eps = 0.01
    ax.plot(Ts, Ts ** 2 * eps, "o-", color="#d62728", label="T² ε (BC 최악 상한)"); ax.plot(Ts, Ts * eps, "s-", color="#1f77b4", label="T ε (DAgger 형)")
    ax.plot(Ts, Ts, "k:", label="실수 1 번 비용 ≤ 1 이면 총비용 ≤ T")
    for a_, b_ in zip(Ts, Ts ** 2 * eps):
        ax.text(a_, b_ * 1.25, f"{b_:g}", ha="center", fontsize=8, color="#d62728")
    ax.set_yscale("log"); ax.set_title("ε = 0.01 일 때 상한 (DAgger 논문 정리, 최악 경우)", fontsize=10); ax.set_xlabel("에피소드 길이 T"); ax.legend(fontsize=8)
    save(fig, "11_diag_compounding")


@register("11_diag_multimodal")
def multimodal():
    setup()
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.4))
    ax = axs[0]; ax.set_xlim(-2, 2); ax.set_ylim(-0.5, 3); ax.set_aspect("equal")
    ax.add_patch(Rectangle((-0.35, 1.0), 0.7, 0.8, color="#888888")); ax.text(0, 1.4, "장애물", ha="center", va="center", color="white", fontsize=9)
    ax.plot([0, -1, 0], [0, 1.4, 2.8], "-", color="#1f77b4", lw=3, label="시연 A: 왼쪽 (a = -1)")
    ax.plot([0, 1, 0], [0, 1.4, 2.8], "-", color="#ff7f0e", lw=3, label="시연 B: 오른쪽 (a = +1)")
    ax.plot([0, 0, 0], [0, 1.4, 2.8], "--", color="#d62728", lw=3, label="평균 정책 (a = 0): 충돌")
    ax.plot(0, 0, "ko"); ax.plot(0, 2.8, "k*", ms=12); ax.legend(fontsize=7.5, loc="lower center"); ax.set_title("같은 상황, 두 가지 정답", fontsize=10)
    ax = axs[1]; a = np.linspace(-1.6, 1.6, 200); mse = ((a + 1) ** 2 + (a - 1) ** 2) / 2
    ax.plot(a, mse, color="#d62728", lw=2); ax.plot(0, 1, "o", color="#d62728"); ax.text(0.05, 1.15, "MSE 최소 = 1, 행동 0", fontsize=9)
    ax.plot([-1, 1], [2, 2], "o", color="#1f77b4"); ax.text(-1, 2.2, "한쪽 고르면 MSE = 2", ha="center", fontsize=8.5)
    ax.set_xlabel("정책이 내는 행동 a"); ax.set_ylabel("평균제곱오차 (정답 -1, +1 반반)"); ax.set_title("MSE 회귀는 '아무데도 아닌 0'을 고른다 (일)", fontsize=10)
    ax = axs[2]; rng = np.random.default_rng(0)
    s = np.concatenate([rng.normal(-1, 0.06, 500), rng.normal(1, 0.06, 500)])
    ax.hist(s, bins=40, color="#59a14f"); ax.set_title("생성형 정책(diffusion/flow): 분포에서 표본 추출\n한 번 뽑으면 한쪽 모드에 확정", fontsize=10); ax.set_xlabel("뽑은 행동 a"); ax.set_ylabel("횟수")
    save(fig, "11_diag_multimodal")


@register("11_diag_vlm_recap")
def vlm_recap():
    fig, ax = new(13, 6.2); ax.set_xlim(0, 26); ax.set_ylim(0, 12)
    text(ax, 13, 11.5, "VLM 복습 (PaliGemma 크기 기준 토이): 이미지와 글을 '같은 폭의 토큰 열'로 만들어 LLM 에 넣는다 (자세히는 10장)", fs=11.5, bold=True)
    ax.add_patch(Rectangle((0.3, 6.6), 3.0, 3.0, fc="#d9e8f5", ec="#444")); ax.text(1.8, 8.1, "이미지\n224x224x3", ha="center", va="center", fontsize=9)
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((4.2 + j * 0.7, 6.9 + (3 - i) * 0.7), 0.7, 0.7, fc="#d9e8f5", ec="#888", lw=0.6))
    ax.text(5.6, 6.5, "14x14 조각(patch) 16x16 = 256 개", ha="center", fontsize=8.5)
    ax.text(5.6, 10.0, "조각 하나 = 14x14x3 = 588 개 숫자", ha="center", fontsize=8.5)
    arrow(ax, (3.4, 8.1), (4.1, 8.1)); arrow(ax, (7.2, 8.1), (8.2, 8.1))
    box(ax, 8.2, 7.0, 3.4, 2.2, "ViT 인코더\n(SigLIP So400m)\n256 x 1152", fc=C_IMG, fs=9)
    arrow(ax, (11.6, 8.1), (12.6, 8.1)); box(ax, 12.6, 7.0, 3.0, 2.2, "프로젝터\n(선형층)\n256 x 2048", fc="#fdd49e", fs=9)
    box(ax, 8.2, 2.2, 7.4, 1.6, "글: \"fold shirt\"  ->  토큰 id 몇 개 -> 임베딩\n(L x 2048),  L ~ 3~20", fc=C_TXT, fs=9)
    arrow(ax, (15.6, 8.1), (17.0, 6.9)); arrow(ax, (15.6, 3.0), (17.0, 5.0))
    text(ax, 19.6, 8.7, "토큰 열 (prefix)", fs=10, bold=True)
    tokens(ax, 17.2, 5.7, 5, w=0.55, h=0.55, fc=C_IMG, labels=["i1", "i2", "...", "i255", "i256"], fs=6.5)
    tokens(ax, 17.2, 4.9, 3, w=0.55, h=0.55, fc=C_TXT, labels=["f", "old", "shirt"], fs=6)
    box(ax, 17.0, 2.0, 8.4, 2.4, "LLM (Gemma 2B, 폭 2048, 18 층)\nself-attention: 모든 토큰이 서로 본다\n(PaliGemma: 이미지+프롬프트는 양방향)", fc="#eeeeee", fs=9)
    box(ax, 0.3, 0.2, 25.2, 1.2, "핵심: 이미지 조각 하나가 LLM 에게는 단어 하나와 같은 크기(2048 차원) 벡터 하나다. 그래서 '이미지 토큰 256 + 글 토큰 L' 을 한 열로 이어 붙여 읽는다.", fc="#fffbe6", fs=9.5)
    save(fig, "11_diag_vlm_recap")


@register("11_diag_attention_toy")
def attention_toy():
    setup()
    x = np.array([[1., 0.], [0., 1.], [1., 1.]])
    S = x @ x.T / np.sqrt(2)

    def sm(M, mask):
        M = np.where(mask, M, -1e9); e = np.exp(M - M.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)
    full = np.ones((3, 3), bool); causal = np.tril(np.ones((3, 3), bool))
    Af, Ac = sm(S, full), sm(S, causal)
    fig, axs = plt.subplots(1, 4, figsize=(15, 4.4))
    lab = ["A", "B", "C"]
    axs[0].axis("off"); axs[0].set_title("토큰 3 개 (2차원, Wq=Wk=Wv=I 가정)", fontsize=10)
    for i in range(3):
        axs[0].text(0.05, 0.8 - i * 0.22, f"{lab[i]} = {x[i].tolist()}", fontsize=13, transform=axs[0].transAxes)
    axs[0].text(0.05, 0.1, "점수 S = Q K^T / √2\n(√d = √2 로 나눔)", fontsize=10, transform=axs[0].transAxes)
    for ax, M, t in [(axs[1], np.round(S, 2), "점수 S"), (axs[2], Af, "양방향 mask: softmax(S)"), (axs[3], Ac, "causal mask: softmax(S)")]:
        ax.imshow(M, cmap="Blues", vmin=0, vmax=max(1.0, M.max()))
        for i in range(3):
            for j in range(3):
                ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=11, color="black")
        ax.set_xticks(range(3)); ax.set_yticks(range(3)); ax.set_xticklabels(lab); ax.set_yticklabels(lab); ax.set_title(t, fontsize=10); ax.set_xlabel("key (읽히는 쪽)"); ax.set_ylabel("query (읽는 쪽)")
    Of = Af @ x; Oc = Ac @ x
    fig.text(0.1, -0.02, f"양방향 출력 (행=토큰): A={Of[0].round(2).tolist()}  B={Of[1].round(2).tolist()}  C={Of[2].round(2).tolist()}", fontsize=9.5)
    fig.text(0.1, -0.08, f"causal 출력: A={Oc[0].round(2).tolist()}  B={Oc[1].round(2).tolist()}  C={Oc[2].round(2).tolist()}  (A는 자기 자신만 본다)", fontsize=9.5)
    save(fig, "11_diag_attention_toy")
    print("attention toy:", S.round(3).tolist(), Af.round(3).tolist(), Ac.round(3).tolist(), Of.round(3).tolist(), Oc.round(3).tolist())


@register("11_diag_binning")
def binning():
    setup()
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
    lo, hi, a = -0.03, 0.03, 0.0123
    w = (hi - lo) / 256; b = int(np.floor((a - lo) / w)); dec = lo + (b + 0.5) * w
    ax = axs[0]
    ax.hlines(0, lo, hi, color="k", lw=2)
    for k in range(0, 257, 8):
        ax.vlines(lo + k * w, -0.08, 0.08, color="#888", lw=0.6)
    ax.vlines([lo + b * w, lo + (b + 1) * w], -0.25, 0.25, color="#d62728", lw=1.5)
    ax.plot(a, 0, "o", color="#1f77b4", ms=9); ax.plot(dec, 0.12, "v", color="#d62728", ms=8)
    ax.set_xlim(lo - 0.002, hi + 0.002); ax.set_ylim(-1, 1); ax.set_yticks([])
    ax.text(0, 0.55, f"구간 너비 = 0.06 / 256 = {w*1000:.4f} mm\n실제 a = {a} m  -> 구간 번호 {b}\n복호값 = {dec:.7f} m  (오차 {abs(dec-a)*1000:.4f} mm)", ha="center", fontsize=9.5)
    ax.set_title("행동 한 성분을 256 칸으로 나눈 토이 ([-0.03, 0.03] m)", fontsize=10); ax.set_xlabel("x 이동량 (m)")
    ax = axs[1]
    rng = np.random.default_rng(1); v = np.concatenate([rng.normal(0, 0.008, 5000), [0.25, -0.28, 0.3]])
    q1, q99 = np.quantile(v, [0.01, 0.99])
    ax.hist(v, bins=300, color="#9ecae1"); ax.set_yscale("log")
    ax.axvspan(q1, q99, color="#b2df8a", alpha=0.5, label=f"1~99 분위수 [{q1:.3f}, {q99:.3f}] -> 구간 {(q99-q1)/256*1000:.3f} mm")
    ax.axvline(v.min(), color="#d62728", ls="--"); ax.axvline(v.max(), color="#d62728", ls="--", label=f"min~max [{v.min():.2f}, {v.max():.2f}] -> 구간 {(v.max()-v.min())/256*1000:.2f} mm")
    ax.set_title("이상치 3 개가 있으면 min~max 는 해상도가 크게 나빠진다 (일)", fontsize=10); ax.legend(fontsize=8.5); ax.set_xlabel("행동 값")
    save(fig, "11_diag_binning")
    print("binning toy:", w, b, dec, (q99 - q1) / 256, (v.max() - v.min()) / 256)


@register("11_diag_fast_dct")
def fast_dct():
    setup()
    n = 50; t = np.linspace(0, 1, n, endpoint=False)
    a = 0.6 * np.sin(2 * np.pi * 0.75 * t + 0.4) + 0.25 * t - 0.1
    k = np.arange(n); nn = np.arange(n)
    Cmat = np.sqrt(2.0 / n) * np.cos(np.pi * (nn[None, :] + 0.5) * k[:, None] / n); Cmat[0] /= np.sqrt(2)
    c = Cmat @ a
    gamma = 10; cq = np.round(gamma * c)
    rec = Cmat.T @ (cq / gamma)
    nz = int((cq != 0).sum())
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.4))
    axs[0].plot(t, a, "o-", ms=3, label="원래 행동 (50 개, 50 Hz 1 초)"); axs[0].plot(t, rec, "-", color="#d62728", lw=2, label=f"DCT 계수 {nz} 개만으로 복원")
    axs[0].set_title("한 관절의 1 초 궤적", fontsize=10); axs[0].legend(fontsize=8); axs[0].set_xlabel("시간 (s)")
    axs[1].bar(k, np.abs(c), color="#9ecae1"); axs[1].set_title("DCT 계수 크기 (낮은 주파수에 집중)", fontsize=10); axs[1].set_xlabel("주파수 번호 k")
    axs[2].bar(k, cq, color="#fb9a99"); axs[2].set_title(f"x{gamma} 후 반올림: 0 이 아닌 계수 {nz} 개", fontsize=10); axs[2].set_xlabel("주파수 번호 k")
    fig.suptitle(f"FAST 아이디어 토이 (일): 단순 binning 은 이 차원에서 50 토큰, DCT 는 0 이 아닌 숫자 {nz} 개 (최대 복원 오차 {np.abs(rec-a).max():.3f})", fontsize=10)
    save(fig, "11_diag_fast_dct")
    print("dct toy: nz", nz, "maxerr", np.abs(rec - a).max(), "nonzero idx", np.nonzero(cq)[0].tolist(), cq[np.nonzero(cq)].tolist())


@register("11_diag_fast_tokens")
def fast_tokens():
    setup()
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    names = ["BridgeV2\n7차원, 5 Hz", "DROID\n7차원, 15 Hz", "Bussing\n7차원, 20 Hz", "Shirt Fold\n14차원, 50 Hz"]
    naive = [35, 105, 140, 700]; fast = [20, 29, 28, 53]
    x = np.arange(4)
    ax.bar(x - 0.2, naive, 0.4, label="단순 binning (차원 x 시간 단계)", color="#fb9a99"); ax.bar(x + 0.2, fast, 0.4, label="FAST (DCT + BPE)", color="#66c2a5")
    for i in range(4):
        ax.text(x[i] - 0.2, naive[i] + 8, str(naive[i]), ha="center", fontsize=9); ax.text(x[i] + 0.2, fast[i] + 8, f"{fast[i]}\n({naive[i]/fast[i]:.1f}x)", ha="center", fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(names); ax.set_ylabel("1 초 chunk 당 평균 토큰 수"); ax.legend(); ax.set_title("FAST 논문 표 I: 1 초 행동 chunk 의 토큰 수 (논문)", fontsize=10)
    save(fig, "11_diag_fast_tokens")


@register("11_diag_chunking")
def chunking():
    setup()
    fig, axs = plt.subplots(3, 1, figsize=(12, 6.8))
    for ax in axs:
        ax.set_xlim(0, 100); ax.set_ylim(0, 3); ax.set_yticks([])
    ax = axs[0]
    for i in range(0, 100, 4):
        ax.add_patch(Rectangle((i, 1), 3.4, 1, fc=C_ACT, ec="#666"))
    ax.set_title("(a) chunk 없음: 제어 주기마다 정책을 한 번 실행 (400 단계면 400 번 결정)", fontsize=10, loc="left")
    ax = axs[1]
    ax.add_patch(Rectangle((0, 1), 100, 1, fc=C_ACT, ec="#666", alpha=0.6)); ax.text(50, 1.5, "예측한 chunk: 행동 50 개 (50 Hz 면 1 초)", ha="center", fontsize=10)
    ax.add_patch(Rectangle((0, 0.2), 50, 0.6, fc=C_GREEN, ec="#666", alpha=0.7)); ax.text(25, 0.5, "실행 25 개 (0.5 s)", ha="center", fontsize=9)
    ax.set_title("(b) chunk H=50 예측, 앞 25 개만 실행 후 다시 예측 (receding horizon, pi0 50 Hz 로봇)", fontsize=10, loc="left")
    ax = axs[2]
    ax.add_patch(Rectangle((0, 1.6), 100, 0.7, fc=C_ACT, ec="#666", alpha=0.35)); ax.add_patch(Rectangle((50, 0.7), 100, 0.7, fc=C_ACT, ec="#666", alpha=0.35))
    ax.add_patch(Rectangle((0, 1.6), 50, 0.7, fc=C_GREEN, ec="#666")); ax.add_patch(Rectangle((50, 0.7), 50, 0.7, fc=C_GREEN, ec="#666"))
    ax.text(25, 1.95, "chunk 1 의 앞부분 실행", ha="center", fontsize=9); ax.text(75, 1.05, "chunk 2 의 앞부분 실행", ha="center", fontsize=9)
    ax.set_title("(c) 추론 73 ms 는 실행 500 ms 보다 훨씬 짧아 제어가 끊기지 않는다 (논문 + 일)", fontsize=10, loc="left"); ax.set_xlabel("제어 단계 (50 Hz 에서 1 칸 = 20 ms)")
    save(fig, "11_diag_chunking")


@register("11_diag_flow_toy")
def flow_toy():
    setup()
    A = np.array([0.5, -0.2]); eps = np.array([0.1, -0.4]); u = A - eps
    fig, axs = plt.subplots(1, 2, figsize=(13.5, 4.9))
    ax = axs[0]
    taus = np.linspace(0, 1, 11); pts = np.array([t * A + (1 - t) * eps for t in taus])
    ax.plot(pts[:, 0], pts[:, 1], "-", color="#aaaaaa", lw=2); ax.scatter(pts[:, 0], pts[:, 1], c=taus, cmap="viridis", s=45, zorder=3)
    for t in (0.0, 0.3, 0.5, 1.0):
        p = t * A + (1 - t) * eps; ax.text(p[0] + 0.012, p[1] - 0.03, f"τ={t}\n({p[0]:.2f}, {p[1]:.2f})", fontsize=8)
    ax.text(0.12, -0.15, "정답 속도 u = A - ε = (0.4, 0.2): 경로 위 어디서나 같음", color="#d62728", fontsize=9)
    ax.set_title("행동 한 개(2 성분): 노이즈 ε 에서 데이터 A 까지 직선 경로\n(pi0 규약: τ=0 노이즈, τ=1 데이터)", fontsize=9.5)
    ax.set_xlabel("행동 성분 1"); ax.set_ylabel("행동 성분 2"); ax.set_xlim(0.05, 0.65); ax.set_ylim(-0.48, -0.1)
    ax = axs[1]; ax.axis("off")
    rows = [["step", "τ", "현재 x", "정답 속도 u", "다음 x = x + 0.1 u"]]
    x = eps.copy()
    for i in range(10):
        nx = x + 0.1 * u; rows.append([i + 1, f"{i*0.1:.1f}", f"({x[0]:.2f}, {x[1]:.2f})", "(0.4, 0.2)", f"({nx[0]:.2f}, {nx[1]:.2f})"]); x = nx
    tb = ax.table(cellText=rows, loc="center", cellLoc="center"); tb.auto_set_font_size(False); tb.set_fontsize(9); tb.scale(1, 1.25)
    ax.set_title("Euler 10 step (δ=0.1): 완벽한 모델이면 정확히 A=(0.5, -0.2) 에 도착", fontsize=9.5)
    save(fig, "11_diag_flow_toy")


@register("11_diag_flow_multimodal")
def flow_multimodal():
    setup()
    rng = np.random.default_rng(7)

    def v(x, t):
        Ea = np.tanh(t * x / (1 - t) ** 2)
        return (Ea - x) / (1 - t)
    N = 300; x = rng.normal(size=N); traj = [x.copy()]; ts = np.linspace(0, 1, 11)
    for i in range(10):
        t = ts[i]; x = x + 0.1 * v(x, t); traj.append(x.copy())
    traj = np.array(traj)
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.4))
    ax = axs[0]
    for k in range(40):
        ax.plot(ts, traj[:, k], lw=0.8, color="#1f77b4" if traj[-1, k] > 0 else "#ff7f0e", alpha=0.8)
    ax.set_title("표본 40 개의 경로: 같은 속도장, 다른 노이즈 -> 두 모드로 갈라짐", fontsize=9.5); ax.set_xlabel("flow 시간 τ (0 노이즈 -> 1 행동)"); ax.set_ylabel("행동 값 a")
    ax = axs[1]; ax.hist(traj[0], bins=30, color="#bbbbbb"); ax.set_title("τ=0: 가우시안 노이즈 (단봉)", fontsize=10); ax.set_xlabel("값")
    ax = axs[2]; ax.hist(traj[-1], bins=30, color="#59a14f"); ax.set_title(f"τ=1 (10 step): 두 모드 -1, +1, 평균 {traj[-1].mean():+.2f}", fontsize=10); ax.set_xlabel("값")
    fig.suptitle("토이: 정답이 -1 또는 +1 (반반) 일 때 정확한 속도장 v = (E[a|x] - x)/(1-τ) 로 Euler 10 step 적분 (일)", fontsize=10)
    save(fig, "11_diag_flow_multimodal")
    print("flow multimodal frac>0", (traj[-1] > 0).mean(), "mean", traj[-1].mean(), "std", traj[-1].std(), "min|x|", np.abs(traj[-1]).min())


@register("11_diag_moe_weights")
def moe_weights():
    fig, ax = new(13, 6.6); ax.set_xlim(0, 26); ax.set_ylim(-0.8, 13)
    text(ax, 13, 12.5, "별개 가중치 + 한 통의 attention (pi0 의 한 층, 개념 도식)", fs=12, bold=True)
    box(ax, 0.3, 0.5, 8.5, 1.6, "VLM 쪽 토큰 (이미지 + 글)\nn_v ~ 788 개, 폭 2048", fc=C_IMG, fs=9.5)
    box(ax, 17.2, 0.5, 8.5, 1.6, "expert 쪽 토큰 (상태 1 + 노이즈 행동 50)\nn_e = 51 개, 폭 1024", fc=C_ACT, fs=9.5)
    for x0, c, nm in [(0.3, C_IMG, "VLM"), (17.2, C_ACT, "expert")]:
        for k, lab in enumerate(["W_Q", "W_K", "W_V"]):
            box(ax, x0 + k * 2.9, 3.4, 2.6, 1.2, f"{lab}\n({nm})", fc=c, fs=8.5)
            arrow(ax, (x0 + k * 2.9 + 1.3, 2.1), (x0 + k * 2.9 + 1.3, 3.4), lw=1)
    box(ax, 8.6, 6.0, 8.8, 3.6, "", fc="#fff8dc"); text(ax, 13, 8.9, "공동 self-attention (한 통)", fs=11, bold=True)
    text(ax, 13, 7.5, "Q = [Q_vlm ; Q_exp],  K = [K_vlm ; K_exp],  V = [V_vlm ; V_exp]\n(두 쪽 토큰을 한 열로 이어 붙임: n_v + n_e 개)\nsoftmax(Q K^T / √d + mask) V", fs=9)
    arrow(ax, (4.5, 4.6), (9.6, 6.0), lw=1.2, color="#777"); arrow(ax, (21.5, 4.6), (16.4, 6.0), lw=1.2, color="#777")
    arrow(ax, (9.6, 6.0), (4.5, 10.3), lw=1.2, color="#2ca02c", rad=0.0); arrow(ax, (16.4, 6.0), (21.5, 10.3), lw=1.2, color="#2ca02c")
    box(ax, 0.3, 10.3, 8.5, 1.3, "VLM: 폭 2048, MLP 16384, 18 층,\nKV 헤드 1, head_dim 256", fc="#f2f2f2", fs=8.5)
    box(ax, 17.2, 10.3, 8.5, 1.3, "expert: 폭 1024, MLP 4096, 같은 18 층 (약 300M)", fc="#f2f2f2", fs=8.5)
    text(ax, 13, 4.9, "attention 결과를 토큰 종류별로 잘라\n각자의 W_O, FFN 으로 돌려보낸다 (초록 화살표)", fs=8.5, color="#2ca02c")
    text(ax, 13, -0.5, "논문: 'the weights interact only through the transformer's self-attention layers' - 라우팅은 학습 라우터가 아니라 토큰 종류로 고정", fs=8.5, color="#444")
    save(fig, "11_diag_moe_weights")


@register("11_diag_embodiment_pad")
def embodiment_pad():
    fig, ax = new(13, 5); ax.set_xlim(0, 26); ax.set_ylim(-0.6, 9)
    text(ax, 13, 8.5, "로봇마다 차원이 다르다 -> pi0 는 가장 큰 로봇(18 차원)에 맞춰 0 으로 채우고, 없는 카메라는 가린다", fs=11.5, bold=True)
    rows = [("UR5e (단일 팔)", 7, "카메라 2 대"), ("Franka", 8, "카메라 2 대"), ("양팔 UR5e / Trossen / ARX", 14, "카메라 3 대"), ("모바일 양팔 (비홀로노믹)", 16, "카메라 3 대"), ("가장 큰 구성", 18, "카메라 3 대")]
    for i, (nm, d, cam) in enumerate(rows):
        y = 6.6 - i * 1.4
        text(ax, 3.2, y + 0.45, nm, fs=9, ha="center")
        for j in range(18):
            box(ax, 7 + j * 0.9, y, 0.8, 0.9, "a" if j < d else "0", fc=C_ACT if j < d else "#eeeeee", fs=7, r=0.02)
        text(ax, 24.2, y + 0.45, f"{d} 차원 / {cam}", fs=7.5, ha="center")
    text(ax, 13, -0.3, "(논문 V-A, V-C절) 회색 칸 = 0 padding. q_t 와 a_t 모두 같은 길이 18. 카메라가 3 대보다 적으면 빈 이미지 칸을 mask. (일) 도식", fs=8.5, color="#444")
    save(fig, "11_diag_embodiment_pad")
