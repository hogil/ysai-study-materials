#!/usr/bin/env python
"""Ch11 diagrams, part B: model architectures (OpenVLA, pi0, WAM family). Run via tools/v4_ch11_diags.py"""
import numpy as np
from v4_ch11_lib import *


def _col(n):
    return {"img": C_IMG, "txt": C_TXT, "state": C_STATE, "act": C_ACT, "vid": C_VID}[n]


@register("11_diag_openvla_blocks")
def openvla_blocks():
    fig, ax = new(13, 7.2); ax.set_xlim(0, 26); ax.set_ylim(0, 14.4)
    text(ax, 13, 14.0, "OpenVLA 블록별 텐서 모양 (논문의 구성 + 폭은 각 백본의 표준 값, 추정)", fs=12, bold=True)
    box(ax, 0.3, 1.0, 3.6, 2.2, "이미지 1 장\n224x224x3", fc="#d9e8f5", fs=9)
    arrow(ax, (3.9, 2.1), (5.0, 2.1)); arrow(ax, (3.9, 2.1), (5.0, 4.3), rad=0.0)
    box(ax, 5.0, 0.8, 4.0, 1.9, "SigLIP ViT-SO400M/14\n256 x 1152", fc=C_IMG, fs=9); box(ax, 5.0, 3.6, 4.0, 1.9, "DINOv2 ViT-L/14\n256 x 1024", fc="#c7e9c0", fs=9)
    arrow(ax, (9.0, 1.75), (10.2, 3.2)); arrow(ax, (9.0, 4.55), (10.2, 3.4))
    box(ax, 10.2, 2.0, 3.4, 2.4, "channel-wise concat\n256 x 2176", fc="#eeeeee", fs=9)
    arrow(ax, (13.6, 3.2), (14.8, 3.2)); box(ax, 14.8, 2.0, 3.4, 2.4, "MLP 프로젝터\n(2 층)\n256 x 4096", fc="#fdd49e", fs=9)
    arrow(ax, (18.2, 3.2), (19.4, 5.8))
    box(ax, 0.3, 6.0, 8.7, 1.5, "지시 \"What should the robot do to {task}? A:\"\n-> Llama 토큰 L 개 -> 임베딩 L x 4096", fc=C_TXT, fs=8.8)
    arrow(ax, (9.0, 6.75), (19.4, 6.4), color="#555")
    box(ax, 19.4, 4.6, 6.3, 3.6, "Llama 2 7B (32 층, 폭 4096)\ncausal self-attention\n입력: [이미지 256][글 L]\n(256 + L) x 4096", fc="#eeeeee", fs=9.5, bold=True)
    arrow(ax, (22.5, 8.2), (22.5, 9.6))
    box(ax, 19.4, 9.6, 6.3, 1.6, "어휘 끝 256 개 = 행동 토큰\n7 번 자기회귀로 생성 (7 x 256 분류)", fc=C_ACT, fs=9)
    arrow(ax, (22.5, 11.2), (22.5, 12.1)); box(ax, 19.4, 12.1, 6.3, 0.9, "de-tokenizer -> 7D 행동 (Δx, Δθ, ΔGrip)", fc="#fff2cc", fs=8.5)
    box(ax, 0.3, 8.8, 17.0, 3.2, "학습 (논문): Prismatic-7B VLM 을 로봇 데이터로 fine-tuning\n- 970k 궤적 (OXE 일부), A100 64 장 x 14 일, 27 epoch, lr 2e-5\n- loss = 행동 토큰에만 cross-entropy (글 loss 없음)\n- 비전 인코더도 학습 (고정하면 80.0% -> 46.7%)\n- 224 px 입력, 한 번에 행동 1 개 (chunk 없음), 6 Hz (RTX 4090)", fc="#fffbe6", fs=9, ha="left")
    save(fig, "11_diag_openvla_blocks")


@register("11_diag_openvla_tokens")
def openvla_tokens():
    setup()
    labels = ["I1", "I2", "I3", "T1", "T2", "A1", "A2", "A3"]
    cols = [C_IMG] * 3 + [C_TXT] * 2 + [C_ACT] * 3
    M = np.tril(np.ones((8, 8), int))
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.6), gridspec_kw={"width_ratios": [1, 1.1]})
    ax = axs[0]; ax.axis("off"); ax.set_xlim(-1.5, 5.5); ax.set_ylim(-6.2, 1.8)
    mask_matrix(ax, M, labels, cols, x0=0, y0=0, cell=0.6, fs=8, title="OpenVLA: 8 토큰 토이의 causal mask")
    ax.text(2.4, -5.9, "I=이미지 토큰, T=글 토큰, A=행동 토큰 (초록 = 볼 수 있음)\n이미지 토큰 I1~I3 는 뒤의 글 T 를 못 본다", ha="center", fontsize=9)
    ax = axs[1]; ax.axis("off"); ax.set_xlim(0, 20); ax.set_ylim(0, 10)
    text(ax, 10, 9.5, "실제 길이 (224 px, 7D 행동)", fs=11, bold=True)
    box(ax, 0.5, 7.0, 1.0, 1.4, "BOS", fc="#dddddd", fs=7); box(ax, 1.6, 7.0, 9.0, 1.4, "이미지 토큰 256", fc=C_IMG, fs=9); box(ax, 10.7, 7.0, 4.0, 1.4, "글 토큰 L (~20)", fc=C_TXT, fs=9); box(ax, 14.8, 7.0, 3.4, 1.4, "행동 7 + EOS", fc=C_ACT, fs=9)
    ax.text(10, 6.2, "전체 약 285 토큰. 행동 토큰은 앞의 모든 것 + 이미 만든 행동 토큰을 본다", ha="center", fontsize=9)
    ax.text(0.5, 4.6, "의미 (설계 선택)", fontsize=10.5, fontweight="bold")
    ax.text(0.5, 1.2, "- 행동은 어휘의 일부: 같은 LM head, 같은 cross-entropy, 같은 샘플링\n- 순서: 이미지 -> 글 -> 행동. causal 이라 이미지 표현이 지시를 보고 바뀌지 않는다\n  (PaliGemma 는 prefix 양방향이라 이미지 토큰이 지시를 본다)\n- 7 개 토큰을 순서대로: 앞 차원이 틀리면 뒤 차원도 그 위에서 이어진다\n- 한 번에 행동 1 개 -> 제어 주기마다 이 전체 추론이 필요 (6 Hz)", fontsize=9, va="bottom")
    save(fig, "11_diag_openvla_tokens")


@register("11_diag_action_vocab")
def action_vocab():
    fig, ax = new(13, 4.8); ax.set_xlim(0, 26); ax.set_ylim(0, 9)
    text(ax, 13, 8.5, "행동 토큰을 LLM 어휘에 넣는 법 (OpenVLA: 어휘 끝 256 개를 덮어쓴다)", fs=12, bold=True)
    box(ax, 0.5, 5.6, 17, 1.6, "Llama 어휘 약 32,000 개: 글 조각 토큰 (예: 'fold', 'shirt', 'the', ...)", fc=C_TXT, fs=9.5)
    box(ax, 17.5, 5.6, 8, 1.6, "마지막 256 개 -> 행동 bin 0..255", fc=C_ACT, fs=9.5)
    ax.text(21.5, 5.2, "(덜 쓰이는 토큰이라 덮어써도 글 능력 손실이 작다는 선택)", ha="center", fontsize=8)
    rows = [("x 이동 a = 0.0123 m", "구간 번호 180", "토큰 = 어휘 끝쪽 한 칸"), ("정규화: 1~99 분위수", "-> [-1, 1]", "구간 256 등분"), ("복호", "번호 -> 구간 중앙값", "(오차 <= 구간 너비/2)")]
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            box(ax, 0.5 + j * 8.4, 3.3 - i * 1.0, 8.2, 0.85, t, fc="#ffffff", fs=9)
    text(ax, 13, 0.1, "RT-2: 같은 아이디어 (8 정수: 종료 플래그 + 6 자유도 + 그리퍼, 각 256 bin) + 디코딩 때 행동 토큰만 허용 (논문)", fs=9, color="#444")
    save(fig, "11_diag_action_vocab")


@register("11_diag_pi0_blocks")
def pi0_blocks():
    fig, ax = new(14, 7.9); ax.set_xlim(0, 28); ax.set_ylim(0, 15.6)
    text(ax, 14, 15.2, "pi0 블록별 텐서 모양 (3 카메라, H=50, 최대 18 차원 로봇; 토큰 수의 일부는 추정)", fs=12, bold=True)
    for i in range(3):
        box(ax, 0.3 + i * 3.1, 0.6, 2.9, 1.6, f"이미지 {i+1}\n224x224x3", fc="#d9e8f5", fs=8)
        box(ax, 0.3 + i * 3.1, 3.0, 2.9, 1.6, "SigLIP\n256 x 1152", fc=C_IMG, fs=8)
        arrow(ax, (1.75 + i * 3.1, 2.2), (1.75 + i * 3.1, 3.0), lw=1); arrow(ax, (1.75 + i * 3.1, 4.6), (1.75 + i * 3.1, 5.4), lw=1)
        box(ax, 0.3 + i * 3.1, 5.4, 2.9, 1.1, "선형 -> 256 x 2048", fc="#fdd49e", fs=7.5)
    box(ax, 9.9, 5.4, 3.6, 1.1, "지시 l: L x 2048\n(L ~ 20)", fc=C_TXT, fs=8)
    box(ax, 14.2, 5.4, 3.0, 1.1, "상태 q_t (18)\n-> 1 x 1024", fc=C_STATE, fs=8)
    box(ax, 18.0, 5.4, 9.5, 1.1, "노이즈 행동 A^τ (50 x 18) + τ -> MLP -> 50 x 1024", fc=C_ACT, fs=8.5)
    box(ax, 0.3, 7.6, 13.2, 3.6, "VLM 가중치 (PaliGemma 초기화, 3B)\n블록 1: [이미지 768 + 글 L] ~ 788 토큰 x 2048\n(prefix: 자기들끼리만 양방향 attention)", fc="#e8f1fa", fs=9.5)
    box(ax, 14.2, 7.6, 13.3, 3.6, "action expert 가중치 (300M, 처음부터 학습)\n블록 2: 상태 1 토큰      블록 3: 행동 50 토큰 (자기들끼리 양방향)\n블록 3 은 블록 1, 2 전체를 본다 (K/V 를 prefix 에서 가져옴)", fc="#fde8e7", fs=9.5)
    for x in (4.5, 11.5):
        arrow(ax, (x, 6.5), (x, 7.6), lw=1)
    arrow(ax, (11.7, 6.5), (11.7, 7.6), lw=1); arrow(ax, (15.7, 6.5), (15.7, 7.6), lw=1); arrow(ax, (22.0, 6.5), (22.0, 7.6), lw=1)
    box(ax, 14.2, 11.7, 13.3, 1.0, "18 층 모두 공동 self-attention (한 통) + 층마다 가중치는 따로", fc="#fff8dc", fs=9)
    arrow(ax, (22.0, 12.7), (22.0, 13.4), lw=1.5)
    box(ax, 14.2, 13.4, 13.3, 1.0, "행동 토큰 출력 50 x 1024 -> 선형 -> v_θ (50 x 18)", fc=C_ACT, fs=9)
    text(ax, 7, 12.3, "추론: 블록 1,2 의 K/V 는 한 번만 계산(KV cache),\n블록 3 만 10 번 반복 (Euler δ=0.1)", fs=9, color="#444")
    save(fig, "11_diag_pi0_blocks")


@register("11_diag_pi0_mask")
def pi0_mask():
    setup()
    n1, n2, n3 = 5, 1, 4
    labels = ["I1", "I2", "I3", "T1", "T2", "q", "a1", "a2", "a3", "a4"]
    cols = [C_IMG] * 3 + [C_TXT] * 2 + [C_STATE] + [C_ACT] * 4
    blk = [0] * 5 + [1] + [2] * 4
    M = np.array([[1 if blk[j] <= blk[i] else 0 for j in range(10)] for i in range(10)])
    fig, axs = plt.subplots(1, 2, figsize=(13.5, 5.8), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axs[0]; ax.axis("off"); ax.set_xlim(-1.2, 6.5); ax.set_ylim(-8.0, 1.8)
    mask_matrix(ax, M, labels, cols, x0=0, y0=0, cell=0.6, fs=8, title="pi0 blockwise causal mask (토이: 10 토큰, 3 블록)")
    ax.text(3.0, -7.2, "블록 1 [이미지+글]: 자기들끼리 양방향, 미래 블록은 못 본다\n블록 2 [상태]: 블록 1+2 를 본다 (K/V 캐시 가능)\n블록 3 [행동]: 전체를 본다, 행동끼리는 양방향", ha="center", fontsize=8.5)
    ax = axs[1]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    nn = [788, 1, 50]; tot = sum(nn); allowed = 788 * 788 + 1 * 789 + 50 * 839
    off = 0
    ax.text(5, 9.5, f"실제 크기 (3 카메라: {tot} 토큰)", fontsize=11, ha="center", fontweight="bold")
    scale = 7.0 / tot
    # block-level proportional picture
    x0, y0 = 1.2, 8.6
    for i, (ni, ci) in enumerate(zip(nn, [C_IMG, C_STATE, C_ACT])):
        for j, nj in enumerate(nn):
            if j <= i:
                xi = x0 + sum(nn[:j]) * scale; yi = y0 - sum(nn[:i + 1]) * scale
                ax.add_patch(Rectangle((xi, yi), max(nj * scale, 0.04), max(ni * scale, 0.04), fc="#4c9f70", ec="#222", lw=0.6))
    ax.add_patch(Rectangle((x0, y0 - tot * scale), tot * scale, tot * scale, fc="none", ec="#222", lw=1))
    ax.text(5, 0.3, f"허용된 칸 {allowed:,} / 전체 {tot*tot:,} = {allowed/(tot*tot)*100:.1f}%\n= 788² + 1x789 + 50x839 (일 계산)\n행동 50 줄 전체와 글/이미지 788 줄의 블록이 대부분", ha="center", fontsize=8.8)
    save(fig, "11_diag_pi0_mask")
    print("pi0 mask allowed", allowed, tot * tot)


@register("11_diag_pi0_timeline")
def pi0_timeline():
    setup()
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1.2, 1]})
    ax = axs[0]
    parts = [("이미지 인코더 14", 14, C_IMG), ("관측(prefix) forward 32", 32, C_TXT), ("행동 expert x10 = 27", 27, C_ACT), ("네트워크 지연 13 (off-board)", 13, "#dddddd")]
    left = 0
    for lab, v, c in parts:
        ax.barh(0, v, left=left, color=c, ec="#444"); ax.text(left + v / 2, 0, f"{v} ms", ha="center", va="center", fontsize=9)
        left += v
    ax.set_yticks([]); ax.set_xlim(0, 95); ax.set_title("pi0 한 번 추론 (RTX 4090, 3 카메라, 논문 표 I): on-board 73 ms, off-board 86 ms", fontsize=10)
    ax.legend([Rectangle((0, 0), 1, 1, fc=c, ec="#444") for _, _, c in parts], [p[0] for p in parts], fontsize=8, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.5))
    ax = axs[1]
    names = ["OpenVLA\n(1 행동)", "pi0 flow\n(50 행동)", "pi0-FAST\n(1 초 chunk)"]
    ms = [1000 / 6, 73, 750]
    ax.bar(names, ms, color=["#fb9a99", "#66c2a5", "#fdbf6f"]); ax.set_ylabel("추론 1 회 시간 (ms)")
    for i, v in enumerate(ms):
        ax.text(i, v + 15, f"{v:.0f} ms", ha="center", fontsize=9)
    ax.set_title("같은 4090 기준 비교 (OpenVLA: 6 Hz 논문 3.5절,\nFAST: 논문의 pi0 100 ms 미만 대 750 ms)", fontsize=9.5)
    save(fig, "11_diag_pi0_timeline")


@register("11_diag_language_paths")
def language_paths():
    fig, ax = new(14, 7); ax.set_xlim(0, 28); ax.set_ylim(0, 14)
    text(ax, 14, 13.5, "지시 글은 행동에 어떤 경로로 영향을 주는가", fs=13, bold=True)
    rows = [("OpenVLA", "글 토큰이 이미지 뒤에 같은 열로 들어감.\n행동 토큰이 causal 로 글과 이미지를 모두 읽음", "LLM 전체(7B)가 행동 생성기.\n글 이해 능력이 행동 head 와 같은 몸", "그림 1 줄: [이미지][글] -> [행동 토큰]", C_TXT),
            ("pi0", "글은 VLM prefix (이미지와 양방향).\n행동 expert 는 공동 attention 으로 prefix 의 K/V 를 읽음", "VLM 은 이해, expert 는 생성.\n가중치 분리로 글 표현은 expert 학습에 덜 휘둘림", "prefix(K/V 캐시) -> expert 의 Q 가 읽음", C_IMG),
            ("Fast-WAM", "T5 글 임베딩에 모든 토큰이 cross-attention.\n영상/행동은 shared self-attention", "글은 '조건 입력'일 뿐, 별도 LM 이 없음.\n문장 이해는 T5 가 담당", "T5 -> (cross-attn) -> video DiT, action DiT", C_VID),
            ("LingBot-VA", "frozen T5 -> cross-attention.\n영상/행동 두 stream 은 MoT 공동 attention", "글 모델 고정. 영상 사전학습이 몸통", "T5(frozen) -> 두 stream", C_VID),
            ("ImageWAM", "frozen LLM 의 text hidden state 가 편집 backbone 으로 들어감.\n행동 expert 는 편집 backbone 의 KV 를 읽음", "글은 '편집 지시'로 먼저 해석되어 변화 영역에 접지됨", "LLM -> 편집 backbone -> KV -> expert", C_TXT)]
    for i, (m, a, b, c, col) in enumerate(rows):
        y = 10.8 - i * 2.4
        box(ax, 0.3, y, 3.6, 2.0, m, fc=col, fs=11, bold=True)
        box(ax, 4.1, y, 9.4, 2.0, a, fc="#ffffff", fs=8.5); box(ax, 13.7, y, 8.2, 2.0, b, fc="#fffbe6", fs=8.5); box(ax, 22.1, y, 5.6, 2.0, c, fc="#f2f2f2", fs=8)
    text(ax, 8.8, 12.8, "글이 들어가는 방식", fs=9.5, bold=True); text(ax, 17.8, 12.8, "의미 (이 선택이 강조하는 것)", fs=9.5, bold=True); text(ax, 24.9, 12.8, "요약", fs=9.5, bold=True)
    save(fig, "11_diag_language_paths")


@register("11_diag_wam_paradigms")
def wam_paradigms():
    fig, ax = new(15, 7.4); ax.set_xlim(0, 30); ax.set_ylim(0, 15)
    text(ax, 15, 14.5, "WAM 세 가지 추론 방식 (Fast-WAM 논문 Fig.1 의 구분, 지연은 논문 Fig.4: RTX 5090D V2)", fs=12, bold=True)
    cols = [("(A) Joint", "영상+행동을 함께 denoise", ["f0 + 노이즈 f1..fh\n+ 노이즈 a1..ah", "Video DiT / Action DiT\n공동 denoising x10", "미래 영상 + 행동 동시 출력"], "580 ms (3.05x)"),
            ("(B) Video -> Action (IDM형)", "영상을 먼저, 그 다음 행동", ["1) f0 -> 영상 denoise x10\n(미래 f1..fh 생성)", "2) 영상 KV cache 를 읽으며\n행동 denoise x10", "생성한 미래에 조건 걸린 행동"], "810 ms (4.26x)"),
            ("(C) Fast-WAM", "미래 영상 생성 없이 행동만", ["1) f0 만 Video DiT 에\n한 번(single forward)", "2) 그 KV cache 를 읽으며\n행동 denoise x10", "미래 영상은 만들지 않음\n(학습 때만 목표)"], "190 ms (1x)")]
    for i, (t, sub, steps, lat) in enumerate(cols):
        x = 0.5 + i * 9.8
        box(ax, x, 11.8, 9.2, 1.7, f"{t}\n{sub}", fc=["#e8e8e8", "#e8e8e8", "#d5f0d5"][i], fs=9.5, bold=True)
        for k, s in enumerate(steps):
            y = 8.6 - k * 2.9
            box(ax, x + 0.3, y, 8.6, 2.4, s, fc=[C_VID, C_ACT, "#fff2cc"][k], fs=8.8)
            if k < 2:
                arrow(ax, (x + 4.6, y), (x + 4.6, y - 0.5), lw=1.2)
        box(ax, x + 1.2, 0.4, 6.8, 1.0, "지연: " + lat, fc="#ffffff", fs=10, bold=True)
    text(ax, 15, -0.5, "표기: x10 은 논문 기본 denoising 10 step. 3.05x = 580/190, 4.26x = 810/190 (일 계산). 슬라이드의 'x4'는 (B)에 해당하고 (A)는 약 3 배.", fs=8.5, color="#444")
    save(fig, "11_diag_wam_paradigms")


@register("11_diag_fastwam_mask")
def fastwam_mask():
    setup()
    labels = ["f0a", "f0b", "f1a", "f1b", "f2a", "f2b", "a1", "a2", "a3"]
    cols = [C_IMG] * 2 + [C_VID] * 4 + [C_ACT] * 3
    g = [0, 0, 1, 1, 1, 1, 2, 2, 2]
    Mt = np.zeros((9, 9), int)
    for i in range(9):
        for j in range(9):
            if g[i] == 0: Mt[i][j] = 1 if g[j] == 0 else 0   # f0 group sees only itself (paper: clean first-frame tokens do not attend to any other tokens)
            elif g[i] == 1: Mt[i][j] = 1 if g[j] in (0, 1) else 0
            else: Mt[i][j] = 1 if g[j] in (0, 2) else 0
    idx = [0, 1, 6, 7, 8]; Mi = Mt[np.ix_(idx, idx)]
    fig, axs = plt.subplots(1, 3, figsize=(15, 5.4), gridspec_kw={"width_ratios": [1.15, 0.8, 1]})
    ax = axs[0]; ax.axis("off"); ax.set_xlim(-1, 6); ax.set_ylim(-7.2, 1.9)
    mask_matrix(ax, Mt, labels, cols, x0=0, y0=0, cell=0.55, fs=7, title="학습 mask (토이: 프레임당 토큰 2)")
    ax.text(2.5, -6.9, "f0: 자기 자신만 (clean 첫 프레임, 앵커)\n미래 영상 f1,f2: f0 와 서로를 봄\n행동 a: f0 와 행동끼리, 미래 영상은 못 본다", ha="center", fontsize=8.5)
    ax = axs[1]; ax.axis("off"); ax.set_xlim(-1, 4); ax.set_ylim(-4.6, 1.9)
    mask_matrix(ax, Mi, [labels[i] for i in idx], [cols[i] for i in idx], x0=0, y0=0, cell=0.55, fs=7, title="추론 mask")
    ax.text(1.4, -4.1, "미래 영상 토큰 자체가 없음\n(학습 때 a 가 못 봤으므로 일치)", ha="center", fontsize=8.5)
    ax = axs[2]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    G = np.array([[1, 0, 0, 0, 0], [1, 1, 1, 0, 0], [1, 1, 1, 0, 0], [1, 0, 0, 1, 1], [1, 0, 0, 1, 1]])
    ax.text(5, 9.4, "슬라이드/논문의 5x5 그룹 표현", ha="center", fontsize=10.5, fontweight="bold")
    names = ["f0", "f1", "fh", "a1", "ah"]
    for i in range(5):
        for j in range(5):
            ax.add_patch(Rectangle((2 + j * 1.1, 7.6 - i * 1.1), 1.1, 1.1, fc="#4c9f70" if G[i, j] else "#fff", ec="#777", lw=0.6))
        ax.text(1.6, 7.6 - i * 1.1 + 0.55, names[i], ha="right", va="center", fontsize=8); ax.text(2 + i * 1.1 + 0.55, 8.9, names[i], ha="center", fontsize=8)
    ax.text(5, 1.5, f"허용 {int(G.sum())}/25 (학습), 추론 3x3 에서 7/9 (일 계산)\n빨간 상자 영역(행동 -> 미래 영상) 이 비어 있음이 핵심", ha="center", fontsize=8.8)
    save(fig, "11_diag_fastwam_mask")


@register("11_diag_fastwam_blocks")
def fastwam_blocks():
    fig, ax = new(14, 7.2); ax.set_xlim(0, 28); ax.set_ylim(0, 14.5)
    text(ax, 14, 14.0, "Fast-WAM 블록 (논문 4.1절 수치 + 일부 추정)", fs=12, bold=True)
    box(ax, 0.3, 0.6, 4.6, 1.8, "현재 프레임 (카메라들을\n하나의 이미지로 이어 붙임)", fc="#d9e8f5", fs=8)
    arrow(ax, (2.6, 2.4), (2.6, 3.3)); box(ax, 0.3, 3.3, 4.6, 1.6, "Wan2.2 VAE 인코더\n(고정 추정) -> 잠재 f0", fc=C_IMG, fs=8)
    box(ax, 6.2, 0.6, 4.6, 1.8, "행동 chunk a1..a32\n(32 x 행동 차원) + 노이즈", fc=C_ACT, fs=8)
    arrow(ax, (8.5, 2.4), (8.5, 3.3)); box(ax, 6.2, 3.3, 4.6, 1.6, "Action Encoder (MLP)\n-> 32 x 1024", fc="#fdd49e", fs=8)
    box(ax, 12.0, 0.6, 4.6, 1.8, "미래 영상 f1..f8 + 노이즈\n(학습에만 쓰임)", fc=C_VID, fs=8)
    arrow(ax, (14.3, 2.4), (14.3, 3.3)); box(ax, 12.0, 3.3, 4.6, 1.6, "VAE 인코더 -> 8 프레임 잠재", fc=C_IMG, fs=8)
    box(ax, 0.3, 5.9, 16.3, 3.6, "Mixture-of-Transformer (MoT), shared attention\nVideo DiT: Wan2.2-5B (폭 3072, 30 층 추정)   Action expert DiT: 폭 1024 (약 1B)\n토큰 그룹: [f0 clean][미래 영상 noisy (학습만)][행동 noisy]  + structured mask", fc="#eef3fb", fs=9.5)
    for x in (2.6, 8.5, 14.3):
        arrow(ax, (x, 4.9), (x, 5.9), lw=1.2)
    box(ax, 17.6, 5.9, 4.6, 3.6, "T5 텍스트 인코더\n(Wan2.2 내장)\n\"Fold the cloth\"\n-> cross-attention\n(모든 토큰 그룹에)", fc=C_TXT, fs=8.5)
    arrow(ax, (17.6, 7.7), (16.6, 7.7), lw=1.5)
    arrow(ax, (6.0, 9.5), (6.0, 10.5)); box(ax, 0.3, 10.5, 7.0, 1.6, "행동 head -> v_hat (32 x 행동 차원)\n손실 L_act = ||f - (ε - a)||²", fc=C_ACT, fs=8.5)
    arrow(ax, (13.0, 9.5), (13.0, 10.5)); box(ax, 9.0, 10.5, 7.6, 1.6, "영상 head -> 미래 잠재의 속도\n손실 λ L_vid  (추론 땐 없음)", fc=C_VID, fs=8.5)
    box(ax, 23.2, 0.6, 4.5, 8.9, "수치 (논문)\n\n총 6B = 5B + 1B\nh = 32 행동\n영상 9 프레임 (f0+8)\n(시간 4 배 축소)\n10 denoising step\nCFG 1.0\nlr 1e-4, AdamW\nRTX 5090D V2\n190 ms\n\n손실\nL = L_act + λ L_vid", fc="#fffbe6", fs=8.5)
    save(fig, "11_diag_fastwam_blocks")


@register("11_diag_lingbot_blocks")
def lingbot_blocks():
    fig, ax = new(14.5, 7.4); ax.set_xlim(0, 29); ax.set_ylim(0, 14.5)
    text(ax, 14.5, 14.0, "LingBot-VA: 영상 stream + 행동 stream, 자기회귀(causal) 교차 시퀀스 (논문 3.3, 4.2절)", fs=12, bold=True)
    seq = ["z0", "z1", "a01", "a02", "a03", "a04", "z2", "a11", "a12", "a13", "a14"]
    cc = [C_IMG] + [C_IMG] + [C_ACT] * 4 + [C_IMG] + [C_ACT] * 4
    for i, (s, c) in enumerate(zip(seq, cc)):
        box(ax, 0.6 + i * 1.7, 11.0, 1.5, 1.1, s, fc=c, fs=8, r=0.03)
    text(ax, 10, 12.6, "시퀀스 [z_t, a_{t,1}..a_{t,τ}, z_{t+1}, ...]  (τ = 4: 영상 프레임 1 개당 행동 4 개, 영상은 12.5 Hz, 행동은 50 Hz)", fs=9)
    box(ax, 0.6, 6.6, 12.6, 3.3, "Video stream (Wan2.2-5B 초기화)\n폭 d_v = 3072, 30 층\n토큰: 프레임당 N = 192 공간 토큰 (3 시점 가로 연결)\nVAE: 4x16x16 압축 + patchify 2", fc="#f3eefa", fs=9)
    box(ax, 13.8, 6.6, 8.4, 3.3, "Action stream\n폭 d_a = 768 (4 배 작음), 30 층\n영상 가중치를 보간해 초기화\n(출력 분산 보존 α = √(d_v/d_a))", fc="#fde8e7", fs=9)
    box(ax, 22.8, 6.6, 5.7, 3.3, "공동 attention\n(MoT: 각자 QKV,\n행동을 영상 폭으로\n선형 투영해 합침)", fc="#fff8dc", fs=8.8)
    box(ax, 0.6, 3.6, 8, 1.8, "frozen T5 -> cross-attention\n(지시 글)", fc=C_TXT, fs=9)
    box(ax, 9.3, 3.6, 9.5, 1.8, "KV cache: 과거 영상/행동 토큰을 저장\n새 토큰만 attention 계산", fc="#f2f2f2", fs=9)
    box(ax, 19.5, 3.6, 9, 1.8, "추론: 영상 Euler 3 step (s=0.6 까지, 부분 denoise)\n행동 Euler 10 step, K=4 chunk", fc="#fffbe6", fs=8.8)
    box(ax, 0.6, 0.4, 27.9, 2.2, "Teacher forcing: 학습 때 이전 토큰은 정답, causal mask (각 토큰은 앞의 토큰만). Noisy History Augmentation (p=0.5, s_aug∈[0.5,1])으로 영상이 덜 깨끗해도 행동이 나오게 학습.\n비동기 추론 + FDM: 로봇이 현재 chunk 를 실행하는 동안 다음 chunk 를 계산, 낡은 예측은 정방향 동역학 모델(FDM)로 갱신.", fc="#ffffff", fs=8.5)
    save(fig, "11_diag_lingbot_blocks")


@register("11_diag_imagewam_blocks")
def imagewam_blocks():
    setup()
    fig = plt.figure(figsize=(14, 5.6))
    ax = fig.add_axes([0, 0, 0.64, 1]); ax.axis("off"); ax.set_xlim(0, 17); ax.set_ylim(0, 11)
    text(ax, 8.5, 10.5, "ImageWAM: 끝 프레임 한 장 정식화 (논문 3절)", fs=11.5, bold=True)
    box(ax, 0.2, 7.6, 3.6, 1.6, "Text tokenizer [frozen]\n+ LLM [frozen]", fc=C_TXT, fs=8.5); box(ax, 4.3, 7.6, 3.2, 1.6, "관측 o_t\nVAE Enc [frozen]", fc=C_IMG, fs=8.5)
    box(ax, 0.2, 3.6, 8.0, 3.2, "Image-editing backbone (OmniGen2 / Ovis-U1 / FLUX.2)\n확산 branch 만 학습 [tunable]\n편집 timestep τ 를 임의로 뽑아 K/V cache 추출", fc="#e8f1fa", fs=8.8)
    arrow(ax, (2.0, 7.6), (2.0, 6.8)); arrow(ax, (5.9, 7.6), (5.9, 6.8))
    box(ax, 9.4, 3.6, 3.4, 3.2, "KV\nL 층의\n(K^τ_l, V^τ_l)", fc="#fff8dc", fs=8.5); arrow(ax, (8.2, 5.2), (9.4, 5.2), lw=2)
    box(ax, 13.2, 3.6, 3.6, 3.2, "Action expert [tunable]\n상태 + 행동 noise\n-> a_t : a_{t+H}", fc=C_ACT, fs=8.5); arrow(ax, (12.8, 5.2), (13.2, 5.2), lw=2)
    box(ax, 0.2, 0.4, 8.0, 2.4, "학습만: 끝 프레임 ô_{t+H+1} 예측 L_img (VAE Dec [frozen])\n추론: 디코딩하지 않음", fc="#f2f2f2", fs=8.5, ls="--")
    arrow(ax, (4.2, 3.6), (4.2, 2.8), ls="--")
    box(ax, 9.4, 0.4, 7.4, 2.4, "L = L_act + L_img\n추론: 편집 branch 한 step (τ*) 만 forward\n-> 행동 expert 가 그 cache 를 읽으며 denoise", fc="#fffbe6", fs=8.5)
    ax2 = fig.add_axes([0.68, 0.14, 0.30, 0.74]); ax2.set_title("지연 / FLOPs (논문 표 5, A6000)", fontsize=10)
    labs = ["FastWAM-IDM\n(영상 rollout)", "FastWAM\n(1 step)", "ImageWAM"]; lat = [1081, 302, 263]; fl = [63.65, 13.21, 9.72]
    x = np.arange(3)
    ax2.bar(x - 0.2, lat, 0.4, color="#fb9a99", label="지연 ms"); ax2.set_ylabel("ms"); ax2.set_xticks(x); ax2.set_xticklabels(labs, fontsize=8)
    for i, v in enumerate(lat): ax2.text(i - 0.2, v + 20, str(v), ha="center", fontsize=8)
    ax3 = ax2.twinx(); ax3.bar(x + 0.2, fl, 0.4, color="#66c2a5", label="TFLOPs"); ax3.set_ylabel("TFLOPs")
    for i, v in enumerate(fl): ax3.text(i + 0.2, v + 1, f"{v}", ha="center", fontsize=8)
    fig.text(0.68, 0.02, "ImageWAM/IDM: 지연 0.243, FLOPs 0.153 (슬라이드 1/4, 1/6)\nImageWAM/FastWAM(1 step): 지연 0.87, FLOPs 0.74 (일 계산)", fontsize=8.5)
    save(fig, "11_diag_imagewam_blocks")


@register("11_diag_results_bars")
def results_bars():
    setup()
    fig, axs = plt.subplots(1, 2, figsize=(15, 6.2))
    fig.subplots_adjust(wspace=0.75, bottom=0.2)
    lib_ = [("OpenVLA", 76.5, 1), ("pi0", 94.1, 1), ("pi0.5", 96.9, 1), ("Motus", 97.7, 1), ("LingBot-VA", 98.5, 1), ("ImageWAM*", 98.4, 0), ("Fast-WAM", 97.6, 0), ("Fast-WAM-Joint", 98.5, 0), ("Fast-WAM-IDM", 98.0, 0), ("Fast-WAM w/o video co-train", 93.5, 0)]
    rt = [("pi0", 62.2, 1), ("pi0.5", 79.8, 1), ("Motus", 87.8, 1), ("Motus from WAN2.2", 77.3, 0), ("LingBot-VA", 92.2, 1), ("LingBot-VA from WAN2.2", 80.6, 0), ("Fast-WAM", 91.8, 0), ("Fast-WAM-Joint", 90.6, 0), ("Fast-WAM-IDM", 91.3, 0), ("Fast-WAM w/o video co-train", 83.8, 0), ("ImageWAM*", 93.38, 0)]
    for ax, data, t, lo in [(axs[0], lib_, "LIBERO 평균 성공률 (%)", 70), (axs[1], rt, "RoboTwin 2.0 평균 성공률 (%)", 55)]:
        names = [d[0] for d in data][::-1]; vals = [d[1] for d in data][::-1]; pt = [d[2] for d in data][::-1]
        ax.barh(names, vals, color=["#1f77b4" if p else "#ff7f0e" for p in pt])
        for i, v in enumerate(vals): ax.text(v + 0.2, i, f"{v:g}", va="center", fontsize=8)
        ax.set_xlim(lo, 101 if lo > 60 else 100); ax.set_title(t, fontsize=10.5)
    axs[0].legend([Rectangle((0, 0), 1, 1, fc="#1f77b4"), Rectangle((0, 0), 1, 1, fc="#ff7f0e")], ["embodied pretraining 있음", "없음 (해당 논문 주장)"], fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.08), ncol=2)
    fig.text(0.5, 0.02, "출처: Fast-WAM 논문 표 1, 2 (슬라이드 p31, p33, p34) + ImageWAM 논문 표 1, 2 (*는 ImageWAM 논문 수치). 막대 시작이 0 이 아님에 주의. (일: 직접 그린 도식)", ha="center", fontsize=8.5)
    save(fig, "11_diag_results_bars")


@register("11_diag_latency_compare")
def latency_compare():
    setup()
    fig, ax = plt.subplots(figsize=(12.5, 5.2))
    items = [("OpenVLA (1 행동)", 1000 / 6, "RTX 4090", "#1f77b4"), ("pi0 flow (50 행동)", 73, "RTX 4090", "#1f77b4"), ("pi0-FAST (1 s chunk)", 750, "RTX 4090", "#1f77b4"),
             ("pi0.5 (towel 실험)", 180, "RTX 5090D V2", "#ff7f0e"), ("Fast-WAM", 190, "RTX 5090D V2", "#ff7f0e"), ("Fast-WAM-Joint", 580, "RTX 5090D V2", "#ff7f0e"), ("Fast-WAM-IDM", 810, "RTX 5090D V2", "#ff7f0e"),
             ("FastWAM-IDM (ImageWAM 논문)", 1081, "A6000", "#2ca02c"), ("FastWAM 1 step", 302, "A6000", "#2ca02c"), ("ImageWAM", 263, "A6000", "#2ca02c"), ("FastWAM prefix-only", 194, "A6000", "#2ca02c"), ("ImageWAM prefix-only", 198, "A6000", "#2ca02c")]
    names = [i[0] for i in items][::-1]; v = [i[1] for i in items][::-1]; c = [i[3] for i in items][::-1]
    ax.barh(names, v, color=c)
    for k, val in enumerate(v): ax.text(val + 10, k, f"{val:.0f} ms", va="center", fontsize=8.5)
    ax.legend([Rectangle((0, 0), 1, 1, fc=x) for x in ("#1f77b4", "#ff7f0e", "#2ca02c")], ["RTX 4090 (pi0, OpenVLA, FAST 논문)", "RTX 5090D V2 (Fast-WAM 논문)", "A6000 (ImageWAM 논문)"], fontsize=8.5, loc="lower right")
    ax.set_xlabel("추론 1 회 지연 (ms)"); ax.set_title("서로 다른 GPU 와 조건의 수치를 한 그림에 놓았다: 같은 색끼리만 비교할 것 (일: 직접 그린 도식)", fontsize=10.5)
    save(fig, "11_diag_latency_compare")


@register("11_diag_cycle_compare")
def cycle_compare():
    fig, ax = new(15, 7.6); ax.set_xlim(0, 30); ax.set_ylim(0, 15)
    text(ax, 15, 14.5, "한 번의 제어 주기에서 일어나는 forward 횟수 (개념 도식, 상자 폭은 비례 아님)", fs=12, bold=True)
    rows = [("OpenVLA", [("ViT x2\n(1 회)", C_IMG), ("Llama 7B\nprefill 1 회", "#cccccc"), ("행동 토큰 7 회\n순차 디코딩", C_ACT)], "결과: 행동 1 개"),
            ("pi0", [("SigLIP 3 장\n(1 회)", C_IMG), ("VLM prefix\n1 회 + KV 저장", "#cccccc"), ("expert x10\n(prefix K/V 재사용)", C_ACT)], "결과: 행동 50 개 chunk"),
            ("Fast-WAM", [("VAE enc\n(f0)", C_IMG), ("Video DiT\nf0 1 회 + KV", C_VID), ("Action DiT x10\n(KV 재사용)", C_ACT)], "결과: 행동 32 개 chunk"),
            ("Fast-WAM-IDM", [("VAE enc", C_IMG), ("Video DiT\n영상 denoise x10\n(미래 f1..f8)", C_VID), ("Action DiT x10\n(영상 KV 읽음)", C_ACT)], "결과: 행동 + 상상한 영상"),
            ("ImageWAM", [("LLM + VAE enc", C_TXT), ("편집 backbone\n1 step -> KV", C_VID), ("Action expert x?\n(KV 읽음)", C_ACT)], "결과: 행동 chunk (영상 안 그림)")]
    for i, (m, parts, res) in enumerate(rows):
        y = 11.5 - i * 2.7
        box(ax, 0.3, y, 3.8, 2.2, m, fc="#f2f2f2", fs=11, bold=True)
        x = 4.5
        for lab, c in parts:
            w = 6.4
            box(ax, x, y, w, 2.2, lab, fc=c, fs=8.8); x += w + 0.4
        box(ax, 25.8, y, 4.0, 2.2, res, fc="#fffbe6", fs=8)
    text(ax, 15, 0.1, "ImageWAM 의 행동 denoise step 수는 논문 본문에서 확인하지 못함 (Table 11 은 3 step 사용). 표현: x10 = 10 번 반복.", fs=8.5, color="#444")
    save(fig, "11_diag_cycle_compare")
