#!/usr/bin/env python
"""Ch11 diagrams, part D: mask gallery and token layouts of all models."""
import numpy as np
from v4_ch11_lib import *


def _grp_mask(g):
    n = len(g)
    return np.array([[1 if g[j] <= g[i] else 0 for j in range(n)] for i in range(n)])


@register("11_diag_mask_gallery")
def mask_gallery():
    setup()
    fig, axs = plt.subplots(2, 3, figsize=(15.5, 10.5))
    specs = []
    # (a) causal
    lab = ["I1", "I2", "I3", "T1", "T2", "A1", "A2", "A3"]; col = [C_IMG] * 3 + [C_TXT] * 2 + [C_ACT] * 3
    specs.append(("(a) OpenVLA: causal", np.tril(np.ones((8, 8), int)), lab, col, "모든 토큰이 앞 토큰만 본다. I 는 뒤의 T 를 못 본다"))
    # (b) prefix-LM
    lab = ["I1", "I2", "I3", "P1", "P2", "O1", "O2", "O3"]; col = [C_IMG] * 3 + [C_TXT] * 2 + ["#dddddd"] * 3
    M = np.zeros((8, 8), int); M[:5, :5] = 1
    for i in range(5, 8):
        M[i, :i + 1] = 1
    specs.append(("(b) PaliGemma prefix-LM (pi0 의 VLM 쪽)", M, lab, col, "이미지+프롬프트 prefix 는 서로 양방향, 출력만 causal"))
    # (c) pi0
    lab = ["I1", "I2", "I3", "T1", "T2", "q", "a1", "a2", "a3", "a4"]; col = [C_IMG] * 3 + [C_TXT] * 2 + [C_STATE] + [C_ACT] * 4
    specs.append(("(c) pi0: blockwise causal", _grp_mask([0] * 5 + [1] + [2] * 4), lab, col, "블록 [이미지,글]/[상태]/[행동]. 블록 안 양방향"))
    # (d) Fast-WAM training
    lab = ["f0a", "f0b", "f1a", "f1b", "f2a", "f2b", "a1", "a2", "a3"]; col = [C_IMG] * 2 + [C_VID] * 4 + [C_ACT] * 3
    g = [0, 0, 1, 1, 1, 1, 2, 2, 2]
    M = np.zeros((9, 9), int)
    for i in range(9):
        for j in range(9):
            if g[i] == 0: M[i][j] = 1 if g[j] == 0 else 0
            elif g[i] == 1: M[i][j] = 1 if g[j] in (0, 1) else 0
            else: M[i][j] = 1 if g[j] in (0, 2) else 0
    specs.append(("(d) Fast-WAM 학습 mask", M, lab, col, "f0 는 자기만, 미래 영상은 f0 + 서로, 행동은 f0 + 행동 (미래 영상 못 봄)"))
    # (e) LingBot teacher forcing (clean part)
    lab = ["z0", "z1", "a01", "a02", "z2", "a11", "a12"]; col = [C_IMG, C_IMG, C_ACT, C_ACT, C_IMG, C_ACT, C_ACT]
    specs.append(("(e) LingBot-VA: 시간순 causal", _grp_mask([0, 1, 2, 2, 3, 4, 4]), lab, col, "시간 앞의 영상/행동은 모두 볼 수 있다. 같은 chunk 안은 양방향"))
    # (f) ImageWAM (concept)
    lab = ["txt", "src", "noi", "q", "an1", "an2"]; col = [C_TXT, C_IMG, C_VID, C_STATE, C_ACT, C_ACT]
    M = np.zeros((6, 6), int); M[:3, :3] = 1; M[3:, :] = 1
    specs.append(("(f) ImageWAM (개념도, 논문에 mask 도식 없음)", M, lab, col, "행동 쪽이 편집 backbone 의 K/V 를 읽는다 (편집 쪽은 행동을 안 봄)"))
    for ax, (t, M, lab, col, note) in zip(axs.ravel(), specs):
        n = len(lab); ax.axis("off"); ax.set_xlim(-1.4, n * 0.6 + 0.2); ax.set_ylim(-n * 0.6 - 1.4, 1.5)
        mask_matrix(ax, M, lab, col, x0=0, y0=0, cell=0.6, fs=7.5, title=t)
        ax.text(n * 0.3, -n * 0.6 - 0.5, f"{note}\n허용 {int(M.sum())}/{n*n} 칸", ha="center", fontsize=8.5, va="top")
    fig.suptitle("한눈에 보는 attention mask 비교 (행 = 읽는 토큰, 열 = 읽히는 토큰, 초록 = 볼 수 있음)", fontsize=12.5, y=0.99)
    save(fig, "11_diag_mask_gallery")


@register("11_diag_token_layouts")
def token_layouts():
    fig, ax = new(15, 8); ax.set_xlim(0, 30); ax.set_ylim(0, 16)
    text(ax, 15, 15.4, "모델별 토큰 열 배치 (폭은 대략의 비율, 숫자는 논문/가정)", fs=12.5, bold=True)
    rows = [
        ("OpenVLA", [("BOS", 0.8, "#dddddd"), ("이미지 256", 8.5, C_IMG), ("글 ~20", 3.2, C_TXT), ("행동 7", 2.0, C_ACT), ("EOS", 0.8, "#dddddd")], "한 열, causal. 행동 토큰 = LM 어휘의 마지막 256 중 하나"),
        ("pi0", [("이미지 3x256", 10.0, C_IMG), ("글 ~20", 2.0, C_TXT), ("상태 1", 0.8, C_STATE), ("행동(노이즈) 50", 4.5, C_ACT)], "블록 3개. 앞 둘은 VLM 가중치, 뒤 둘은 expert 가중치. 총 약 839"),
        ("Fast-WAM 학습", [("f0 (N)", 2.2, C_IMG), ("미래 영상 f1..f8 (8N, 노이즈)", 9.0, C_VID), ("행동 32 (노이즈)", 4.0, C_ACT)], "글 = T5 cross-attn (별도). 행동은 f0 만 본다"),
        ("Fast-WAM 추론", [("f0 (N)", 2.2, C_IMG), ("행동 32 (노이즈)", 4.0, C_ACT)], "미래 영상 없음, f0 의 K/V 를 캐시"),
        ("LingBot-VA", [("z0", 1.2, C_IMG), ("z1", 1.2, C_IMG), ("a 4", 1.2, C_ACT), ("z2", 1.2, C_IMG), ("a 4", 1.2, C_ACT), ("...", 1.0, "#eeeeee"), ("z_t+1", 1.2, C_IMG), ("a 4", 1.2, C_ACT)], "프레임 1 개(192 토큰)당 행동 4 개를 시간순으로 교차. 글 = frozen T5 cross-attn"),
        ("ImageWAM", [("글 hidden", 2.2, C_TXT), ("소스 이미지 잠재", 3.6, C_IMG), ("편집 노이즈", 3.2, C_VID), ("| K/V |", 1.2, "#fff8dc"), ("상태 1", 1.0, C_STATE), ("행동 노이즈", 3.0, C_ACT)], "편집 backbone 이 만든 층별 K/V 를 action expert 가 읽는다"),
    ]
    for i, (name, parts, note) in enumerate(rows):
        y = 13.0 - i * 2.35
        box(ax, 0.2, y, 3.4, 1.5, name, fc="#f2f2f2", fs=9.5, bold=True)
        x = 3.9
        for lab, w, c in parts:
            box(ax, x, y, w, 1.5, lab, fc=c, fs=7.8, r=0.03); x += w + 0.08
        text(ax, 3.9, y - 0.45, note, fs=8, ha="left", color="#444")
    save(fig, "11_diag_token_layouts")
