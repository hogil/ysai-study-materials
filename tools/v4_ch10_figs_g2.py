#!/usr/bin/env python
"""Chapter 10 figures, chunk G2: LLaVA (3.5) and LLaVA-1.5 / HD (3.6).
Run via:  PYTHONIOENCODING=utf-8 python -I tools/v4_ch10_figs.py --only 10_diag_g2_   (also 10_p17_/10_p18_/10_paper_llava).
Slide crops, paper-figure crops (arXiv 2304.08485 LLaVA, 2310.03744 LLaVA-1.5) and matplotlib diagrams (own drawings).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # register, slide_crop, paper_crop, new_ax, box, arrow, text, token_row, save_fig, heatmap, setup_mpl, C

import numpy as np

LLAVA, LLAVA15 = "2304.08485", "2310.03744"


# ------------------------------------------------------------------ slide crops
@register("10_p17_crop_a")
def _():
    slide_crop(17, (0.41, 0.57, 1.0, 0.95), "10_p17_crop_a")


@register("10_p18_crop_a")
def _():
    slide_crop(18, (0.0, 0.33, 0.70, 0.83), "10_p18_crop_a")


@register("10_p18_crop_b")
def _():
    slide_crop(18, (0.50, 0.33, 1.0, 0.83), "10_p18_crop_b")


# ------------------------------------------------------------------ paper figures
@register("10_paper_llava_fig1")
def _():
    paper_crop(LLAVA, 4, (0.20, 0.355, 0.78, 0.465), "10_paper_llava_fig1")


@register("10_paper_llava_tab1")
def _():
    paper_crop(LLAVA, 3, (0.12, 0.085, 0.88, 0.445), "10_paper_llava_tab1")


@register("10_paper_llava_tab2")
def _():
    paper_crop(LLAVA, 5, (0.12, 0.085, 0.88, 0.20), "10_paper_llava_tab2")


@register("10_paper_llava_tab45")
def _():
    paper_crop(LLAVA, 7, (0.10, 0.085, 0.90, 0.39), "10_paper_llava_tab45")


@register("10_paper_llava15_fig1")
def _():
    paper_crop(LLAVA15, 1, (0.50, 0.27, 0.97, 0.70), "10_paper_llava15_fig1")


@register("10_paper_llava15_tab1")
def _():
    paper_crop(LLAVA15, 3, (0.50, 0.085, 0.93, 0.52), "10_paper_llava15_tab1")


@register("10_paper_llava15_fig2")
def _():
    paper_crop(LLAVA15, 4, (0.08, 0.085, 0.93, 0.225), "10_paper_llava15_fig2")


@register("10_paper_llava15_tab2")
def _():
    paper_crop(LLAVA15, 4, (0.08, 0.305, 0.53, 0.51), "10_paper_llava15_tab2")


@register("10_paper_llava15_tab34")
def _():
    paper_crop(LLAVA15, 5, (0.08, 0.075, 0.93, 0.59), "10_paper_llava15_tab34")


@register("10_paper_llava15_tab78")
def _():
    paper_crop(LLAVA15, 9, (0.50, 0.08, 0.93, 0.445), "10_paper_llava15_tab78")


# ------------------------------------------------------------------ diagrams
@register("10_diag_g2_forward15")
def _():
    fig, ax = new_ax(15, 8.2, (0, 150), (0, 82), "LLaVA-1.5 7B: 한 번의 forward에서 텐서 모양 (일: 직접 그린 도식)")
    # ---- vision path (top)
    box(ax, 1, 58, 17, 14, "이미지\n3 x 336 x 336\n(pad to square,\n정규화)", fc=C["img"], fs=9)
    box(ax, 25, 54, 34, 22, "CLIP ViT-L/14-336 (frozen)\n14x14 패치 24x24 = 576개 + [CLS]\n24층, 폭 1024, head 16\n입력 시퀀스 577 x 1024", fc=C["frozen"], fs=9)
    arrow(ax, (18, 65), (25, 65), "")
    box(ax, 65, 56, 26, 18, "hidden_states[-2]\n= 23번째 층 출력\n(마지막 층 직전)\n[CLS] 버리기: 577 -> 576", fc="#fff2cc", fs=9)
    arrow(ax, (59, 65), (65, 65), "")
    box(ax, 97, 56, 28, 18, "MLP projector (학습)\nLinear 1024->4096\nGELU\nLinear 4096->4096", fc=C["train"], fs=9)
    arrow(ax, (91, 65), (97, 65), "576 x 1024", off=(0, 1.5))
    text(ax, 111, 52.5, "출력 576 x 4096 (토큰마다 독립 적용)", fs=9, ha="center")
    # ---- text path (middle)
    box(ax, 1, 33, 40, 14, "텍스트 프롬프트 (문자열)\nA chat between ... USER: <image>\\n What color ...?\nASSISTANT:", fc=C["txt"], fs=8.5)
    box(ax, 47, 33, 26, 14, "tokenizer + embedding table\n(Vicuna, vocab 32,000, 4096-d)\n<image> 자리만 비워 둠", fc=C["txt"], fs=9)
    arrow(ax, (41, 40), (47, 40), "")
    arrow(ax, (73, 40), (82, 40), "")
    # ---- splice
    box(ax, 82, 29, 44, 20, "", fc="#ffffff", lw=1.6)
    text(ax, 104, 46.5, "입력 시퀀스 (N x 4096), N = 약 60 + 576", fs=9.5, ha="center", bold=True)
    token_row(ax, 84, 36, ["시스템\n+USER:", "576개 시각 토큰", "\\n 질문\nASSISTANT:"], [C["txt"], C["vis"], C["txt"]], w=12.5, h=7, gap=0.5, fs=8)
    # widen the visual cell visually by overlay
    box(ax, 97.0, 36, 13, 7, "576 x 4096", fc=C["vis"], fs=8.5)
    arrow(ax, (111, 65 - 12), (104, 49.5), "<image> 위치에 끼워 넣기", off=(7, 1.0), color=C["acc"])
    # ---- LLM
    box(ax, 82, 6, 44, 17, "Vicuna-7B v1.5\n32층, 폭 4096, head 32, FFN 11008\n(causal mask, RoPE)  Stage 1 frozen / Stage 2 학습", fc=C["llm"], fs=9)
    arrow(ax, (104, 29), (104, 23), "N x 4096", off=(8, 0))
    box(ax, 30, 6, 44, 17, "logits N x 32000 -> softmax\n마지막 위치에서 다음 토큰\n'Yellow' -> '</s>' (자기회귀)", fc=C["white"], fs=9)
    arrow(ax, (82, 14.5), (74, 14.5), "")
    text(ax, 2, 14.5, "출력: 답 토큰\n(loss는 답 토큰에만)", fs=9.5, color=C["acc"], bold=True)
    arrow(ax, (30, 14.5), (21, 14.5), "")
    return fig


@register("10_diag_g2_forwardv1")
def _():
    fig, ax = new_ax(15, 6.0, (0, 150), (0, 60), "원 LLaVA (2023.4)와 LLaVA-1.5 (2023.10): 같은 뼈대, 바뀐 모양 (일: 직접 그린 도식)")
    rows = [
        (36, "원 LLaVA (13B 기준)", ["3x224x224", "CLIP ViT-L/14 (224)\n16x16 = 256 패치\n+ [CLS] = 257 x 1024", "마지막 층 직전\n[CLS] 제거\n256 x 1024", "선형 W (학습)\n1024 -> 5120\n(1 x Linear)", "256 x 5120", "Vicuna-13B\n40층, 폭 5120"]),
        (6, "LLaVA-1.5 (7B 기준)", ["3x336x336", "CLIP ViT-L/14-336\n24x24 = 576 패치\n+ [CLS] = 577 x 1024", "마지막 층 직전\n[CLS] 제거\n576 x 1024", "2층 MLP (학습)\nLinear+GELU\n+Linear\n1024->4096->4096", "576 x 4096", "Vicuna-7B v1.5\n32층, 폭 4096"]),
    ]
    xs = [1, 17, 47, 77, 105, 125]
    ws = [14, 28, 28, 26, 18, 24]
    cols = [C["img"], C["frozen"], "#fff2cc", C["train"], C["vis"], C["llm"]]
    for y, name, labs in rows:
        text(ax, 1, y + 17.5, name, fs=11, bold=True)
        for x, w, lab, col in zip(xs, ws, labs, cols):
            box(ax, x, y, w, 14, lab, fc=col, fs=8.5)
        for i in range(5):
            arrow(ax, (xs[i] + ws[i], y + 7), (xs[i + 1], y + 7), "")
    text(ax, 1, 1.5, "원 LLaVA의 256과 1.5의 576은 논문 본문에 숫자로 적혀 있지 않다. 공개 코드의 vision tower 이름(patch14 / patch14-336)과 CLIP 설정에서 계산한 값이다.", fs=8.5, color=C["gray"])
    return fig


@register("10_diag_g2_seqlayout")
def _():
    fig, ax = new_ax(15, 6.4, (0, 150), (0, 64), "학습 시퀀스 한 줄: 무엇이 입력이고 무엇이 loss 대상인가 (LLaVA-1.5, v1 템플릿) (일: 직접 그린 도식)")
    spec = [("시스템 프롬프트\n(약 35 토큰)", 22, C["txt"], False), ("USER:", 7, C["txt"], False), ("<image> -> 576개\n시각 토큰 (4096-d)", 30, C["vis"], False),
            ("\\n", 3.5, C["txt"], False), ("What color is the shirt?\nAnswer ... single word or phrase.", 26, C["txt"], False),
            ("ASSISTANT:", 11, C["txt"], False), ("Yellow", 8, "#ffd1d1", True), ("</s>", 6, "#ffd1d1", True)]
    x = 3
    pos = []
    for lab, w, col, tgt in spec:
        box(ax, x, 38, w, 12, lab, fc=col, fs=8.5)
        pos.append((x, w, tgt))
        x += w + 0.6
    text(ax, 3, 54, "입력 순서  (왼쪽 -> 오른쪽, causal 방향)", fs=10, bold=True)
    for (xx, w, tgt) in pos:
        lab = "target: 토큰 id" if tgt else "IGNORE_INDEX = -100"
        box(ax, xx, 24, w, 8, "" , fc=("#ff9e9e" if tgt else "#eeeeee"), fs=7)
        ax.text(xx + w / 2, 28, "예측\n대상" if tgt else "-100", ha="center", va="center", fontsize=8, color="black")
    text(ax, 3, 35, "labels (loss 마스크)", fs=10, bold=True)
    text(ax, 3, 19.5, "붉은 칸만 cross-entropy에 들어간다. 시각 토큰 자리의 labels도 코드에서 -100으로 채워진다.", fs=9.5)
    text(ax, 3, 14.5, "한 칸 어긋남: 위치 t의 logits는 위치 t+1의 토큰을 예측한다. 'ASSISTANT:'의 마지막 위치가 'Yellow'를, 'Yellow'의 위치가 '</s>'를 예측한다.", fs=9.5)
    text(ax, 3, 9.5, "문자열: SYSTEM USER: <image>\\nQUESTION ASSISTANT: ANSWER</s>   (USER 뒤 공백 ' ', ASSISTANT 답 뒤 '</s>')", fs=9.5, color=C["blue"])
    text(ax, 3, 4.5, "Stage 1 (plain 템플릿)은 훨씬 짧다: <image> + 캡션 + '\\n'. 질문 문장 없이 캡션 토큰만 target.", fs=9.5, color=C["gray"])
    return fig


@register("10_diag_g2_causalmask")
def _():
    plt = setup_mpl()
    toks = ["v1", "v2", "v3", "v4", "what", "color", "?", "Yellow", "</s>"]
    kinds = ["img"] * 4 + ["q"] * 3 + ["a"] * 2
    N = len(toks)
    M = np.tril(np.ones((N, N)))
    col = {"img": "#c8f0c8", "q": "#ffe7b3", "a": "#ffd1d1"}
    fig, ax = plt.subplots(figsize=(8.8, 7.2))
    for i in range(N):
        for j in range(N):
            if M[i, j]:
                ax.add_patch(plt.Rectangle((j, N - 1 - i), 1, 1, fc=col[kinds[j]], ec="#555", lw=0.8))
                ax.text(j + .5, N - 1 - i + .5, "1", ha="center", va="center", fontsize=10)
            else:
                ax.add_patch(plt.Rectangle((j, N - 1 - i), 1, 1, fc="#f2f2f2", ec="#bbb", lw=0.6))
                ax.text(j + .5, N - 1 - i + .5, "0", ha="center", va="center", fontsize=9, color="#aaa")
    ax.set_xlim(0, N); ax.set_ylim(0, N); ax.set_aspect("equal")
    ax.set_xticks([k + .5 for k in range(N)]); ax.set_xticklabels(toks, fontsize=10)
    ax.set_yticks([k + .5 for k in range(N)]); ax.set_yticklabels(toks[::-1], fontsize=10)
    ax.xaxis.tick_top()
    ax.set_xlabel("")
    ax.set_title("행 = 질의(보는 쪽), 열 = 키(보이는 쪽), 1 = 볼 수 있음\n(일: 직접 그린 도식, 시각 토큰 4개 토이)", fontsize=11, pad=34)
    ax.text(N + 0.3, N - 2, "v1..v4 = 이미지 4칸 (토이)\n행 v1은 자기 자신만 본다:\n이미지 토큰끼리도 앞쪽만 본다", fontsize=9.5, va="center")
    ax.text(N + 0.3, N - 5.4, "행 what..?: 이미지 4개 + 앞선\n질문 토큰을 본다 (읽기 가능)", fontsize=9.5, va="center")
    ax.text(N + 0.3, N - 8.0, "행 Yellow, </s>: 전부 본다\n빈 칸(0) 위쪽 오른편의\n(v행, 질문 열) 12칸 = 이미지는\n질문을 볼 수 없다", fontsize=9.5, va="center")
    ax.add_patch(plt.Rectangle((4, N - 4), 3, 4, fc="none", ec=C["acc"], lw=2.2, ls="--"))
    ax.text(5.5, N - 4.35, "이미지가 질문을 못 보는 영역 (12칸)", ha="center", fontsize=8.5, color=C["acc"])
    fig.subplots_adjust(right=0.62)
    print("allowed", int(M.sum()), "of", N * N, "; image-rows x question-cols blocked:", 4 * 3)
    return fig


@register("10_diag_g2_gpt4pipe")
def _():
    fig, ax = new_ax(15, 7.6, (0, 150), (0, 76), "LLaVA-Instruct-158K: GPT-4는 픽셀을 한 번도 보지 않는다 (일: 직접 그린 도식, 논문 3절, Table 1 기반)")
    box(ax, 2, 50, 22, 18, "COCO 이미지\n(픽셀)", fc=C["img"], fs=10)
    box(ax, 32, 56, 38, 14, "Context 1: Captions (사람이 쓴 5문장)\n'People try to fit all of their luggage in an SUV.'", fc=C["txt"], fs=8.5)
    box(ax, 32, 38, 38, 14, "Context 2: Boxes (COCO 주석)\nperson: [0.681, 0.242, 0.774, 0.694]\nbackpack: [0.384, 0.696, 0.485, 0.914] ...", fc=C["txt"], fs=8.5)
    arrow(ax, (24, 62), (32, 63), "")
    arrow(ax, (24, 55), (32, 46), "")
    box(ax, 78, 44, 24, 22, "text-only GPT-4\n+ 직접 쓴 seed 예시\n(few-shot, in-context)", fc=C["llm"], fs=9.5)
    arrow(ax, (70, 63), (78, 58), "텍스트만")
    arrow(ax, (70, 45), (78, 50), "")
    arrow(ax, (24, 52), (78, 50), "", color=C["acc"], ls="--", rad=-0.35)
    text(ax, 40, 29.5, "X  이미지는 GPT에 전달되지 않는다", fs=10, color=C["acc"], bold=True)
    box(ax, 112, 58, 36, 10, "대화 (conversation)  58K\n여러 턴, 질문 다양", fc="#ffe0e0", fs=9)
    box(ax, 112, 44, 36, 10, "상세 설명 (detailed)  23K\n질문 1개 -> 긴 설명", fc="#ffe0e0", fs=9)
    box(ax, 112, 30, 36, 10, "복잡한 추론 (reasoning)  77K\n단계별 논리", fc="#ffe0e0", fs=9)
    for y in (63, 49, 35):
        arrow(ax, (102, 55), (112, y), "", rad=0.0)
    text(ax, 112, 25, "58K + 23K + 77K = 158K 샘플", fs=10, bold=True)
    # training use
    box(ax, 2, 4, 32, 14, "학습 때: (진짜 이미지 + 질문)\n-> LLaVA -> 답", fc=C["vis"], fs=9.5)
    box(ax, 44, 4, 44, 14, "정답 = GPT-4가 캡션과 박스로 쓴 글\n=> 답의 어휘와 관점이 캡션/박스에서 온다", fc=C["white"], fs=9.5)
    box(ax, 98, 4, 50, 14, "이미지에서 캡션에 없는 세부\n(작은 글자, 정확한 색 등)는 정답에 없음\n-> 모델도 그런 세부를 배울 신호가 약하다 (추정)", fc="#fff2cc", fs=9)
    arrow(ax, (34, 11), (44, 11), "")
    arrow(ax, (88, 11), (98, 11), "")
    return fig


@register("10_diag_g2_stages")
def _():
    fig, ax = new_ax(15, 8.0, (0, 150), (0, 80), "무엇이 얼어 있고 무엇이 학습되나: 두 모델 x 두 단계 (일: 직접 그린 도식, 논문 4.2 / A.3 / 공개 스크립트)")
    cols = [("원 LLaVA\nStage 1", 24), ("원 LLaVA\nStage 2", 54), ("LLaVA-1.5\nStage 1", 84), ("LLaVA-1.5\nStage 2", 114)]
    for lab, x in cols:
        box(ax, x, 68, 28, 8, lab, fc="#dddddd", fs=9.5, bold=True)
    rowdef = [("비전 인코더 (CLIP)", 56), ("Projector", 46), ("LLM (Vicuna)", 36)]
    state = {  # F frozen, T trained
        0: ["F", "F", "F", "F"], 1: ["T", "T", "T", "T"], 2: ["F", "T", "F", "T"]}
    for r, (name, y) in enumerate(rowdef):
        text(ax, 1, y + 4, name, fs=10, bold=True)
        for c, (lab, x) in enumerate(cols):
            s = state[r][c]
            box(ax, x, y, 28, 8, "frozen" if s == "F" else "학습", fc=(C["frozen"] if s == "F" else C["train"]), fs=10)
    lines = [
        ("데이터", ["CC3M 필터 595K\n(캡션)", "LLaVA-Instruct 158K", "558K 캡션\n(BLIP-LAION-CC-SBU)", "665K 혼합"]),
        ("lr / 배치", ["2e-3 / 128", "2e-5 / 32", "1e-3 / 256", "2e-5 / 128"]),
        ("epoch", ["1", "3", "1", "1"]),
        ("시간 (8xA100)", ["4시간 이내", "10시간 이내", "약 6시간(13B)", "약 20시간(13B)"]),
    ]
    y = 28
    for name, vals in lines:
        text(ax, 1, y - 1.5, name, fs=10, bold=True)
        for (lab, x), v in zip(cols, vals):
            box(ax, x, y - 5, 28, 7, v, fc=C["white"], fs=8.5)
        y -= 7.6
    text(ax, 1, -3.5, "Stage 1 = 시각 토큰을 얼어 있는 LLM이 읽을 수 있는 임베딩 공간으로 정렬 (논문: 'compatible visual tokenizer'). 1.5의 6h/20h는 논문 3.3절 (13B 기준 표기 아님: 둘 다 8xA100).", fs=8.5, color=C["gray"])
    return fig


@register("10_diag_g2_maskedloss")
def _():
    plt = setup_mpl()
    # toy: 4-word vocab; positions that predict the answer tokens
    vocab = ["Yellow", "Blue", "</s>", "The"]
    z1 = np.array([2.0, 0.5, -1.0, 0.0])    # at 'ASSISTANT:' position, target = Yellow
    z2 = np.array([-0.5, -1.0, 3.0, 0.2])   # at 'Yellow' position,    target = </s>
    def sm(z):
        e = np.exp(z - z.max()); return e / e.sum()
    p1, p2 = sm(z1), sm(z2)
    l1, l2 = -np.log(p1[0]), -np.log(p2[2])
    mean_masked = (l1 + l2) / 2
    # wrong alternative: also average 6 prompt tokens whose (assumed) loss is 3.0 each
    mean_all = (l1 + l2 + 6 * 3.0) / 8
    print("p1", np.round(p1, 4), "p2", np.round(p2, 4))
    print("l1 %.4f l2 %.4f mean_masked %.4f mean_all(6 prompt tokens @3.0) %.4f" % (l1, l2, mean_masked, mean_all))
    fig, ax = new_ax(13, 6.2, (0, 130), (0, 62), "마스크된 loss 토이: 답 토큰 2개만 평균 (일: 직접 계산, logits는 가정)")
    labels = ["USER:", "<image>x576", "What color?", "ASSISTANT:", "Yellow", "</s>"]
    xs = [3, 22, 44, 70, 92, 112]
    ws = [17, 20, 24, 20, 16, 14]
    for x, w, lab, k in zip(xs, ws, labels, range(6)):
        box(ax, x, 46, w, 8, lab, fc=(C["vis"] if k == 1 else (C["txt"] if k < 4 else "#ffd1d1")), fs=9)
        tgt = k >= 4
        box(ax, x, 34, w, 8, "target id" if tgt else "-100", fc=("#ff9e9e" if tgt else "#eeeeee"), fs=9)
    text(ax, 1, 57.5, "입력 토큰", fs=9.5, bold=True); text(ax, 1, 44.5, "labels", fs=9.5, bold=True)
    box(ax, 70, 20, 20, 9, "logits (가정)\n[2.0, 0.5, -1.0, 0.0]", fc=C["white"], fs=8)
    box(ax, 92, 20, 36, 9, "p(Yellow) = %.4f\nloss1 = -ln p = %.4f" % (p1[0], l1), fc="#ffe0e0", fs=8.5)
    box(ax, 70, 8, 20, 9, "logits (가정)\n[-0.5, -1.0, 3.0, 0.2]", fc=C["white"], fs=8)
    box(ax, 92, 8, 36, 9, "p(</s>) = %.4f\nloss2 = -ln p = %.4f" % (p2[2], l2), fc="#ffe0e0", fs=8.5)
    arrow(ax, (80, 33), (80, 30), "")
    text(ax, 2, 25, "평균 loss(답 토큰만) = (%.4f + %.4f) / 2 = %.4f" % (l1, l2, mean_masked), fs=10.5, bold=True, color=C["acc"])
    text(ax, 2, 18, "만약 프롬프트 토큰 6개(가정: 각 loss 3.0)까지 평균했다면\n(%.4f + %.4f + 6x3.0) / 8 = %.4f  -> 질문 문장을 외우는 방향의 gradient가 섞인다" % (l1, l2, mean_all), fs=9.5)
    text(ax, 2, 6, "시각 토큰 576개는 labels = -100이라 평균의 분모에도 들어가지 않는다.", fs=9.5, color=C["gray"])
    return fig


@register("10_diag_g2_attn_toy")
def _():
    plt = setup_mpl()
    rng = np.random.default_rng(0)
    G = 24
    # semantic map: 0 = sky, 1 = road, 2 = car, 3 = person
    sem = np.zeros((G, G), dtype=int)
    sem[14:, :] = 1
    sem[9:18, 3:15] = 2      # car (9 x 12 = 108 patches)
    sem[5:11, 17:20] = 3     # person (6 x 3 = 18 patches)
    K = np.eye(4)[sem] * 2.0 + rng.normal(0, 0.3, (G, G, 4))   # toy key vectors (4-d: sky, road, car, person)
    def attn(q):
        s = (K.reshape(-1, 4) @ q) / np.sqrt(4)
        e = np.exp(s - s.max()); a = e / e.sum()
        return a.reshape(G, G)
    q_car = np.array([0, 0, 3.0, 0.2])
    q_sky = np.array([3.0, 0, 0, 0])
    a1, a2 = attn(q_car), attn(q_sky)
    uni = 1 / (G * G)
    m1 = a1[sem == 2].sum(); m2 = a2[sem == 0].sum()
    print("car patches", int((sem == 2).sum()), "mass(car|q_car)=%.4f" % m1, " sky patches", int((sem == 0).sum()), "mass(sky|q_sky)=%.4f" % m2,
          "uniform car mass=%.4f sky=%.4f" % ((sem == 2).sum() * uni, (sem == 0).sum() * uni), "max a1 %.5f uniform %.5f" % (a1.max(), uni))
    fig, axs = plt.subplots(1, 3, figsize=(13.2, 4.6))
    cm = np.array(["#9ecae1", "#bdbdbd", "#fd8d3c", "#74c476"])
    from matplotlib.colors import ListedColormap
    axs[0].imshow(sem, cmap=ListedColormap(cm)); axs[0].set_title("토이 장면 24 x 24 패치 (576)\n하늘/도로/자동차(108)/사람(18)", fontsize=10)
    axs[1].imshow(a1, cmap="Reds"); axs[1].set_title("질문 'color of the car' 의 attention\n자동차 패치에 %.1f%% (균등이면 %.1f%%)" % (100 * m1, 100 * (sem == 2).sum() * uni), fontsize=10)
    axs[2].imshow(a2, cmap="Blues"); axs[2].set_title("질문 'is the sky clear?' 의 attention\n하늘 패치에 %.1f%% (균등이면 %.1f%%)" % (100 * m2, 100 * (sem == 0).sum() * uni), fontsize=10)
    for a in axs:
        a.set_xticks(range(0, G, 6)); a.set_yticks(range(0, G, 6)); a.tick_params(labelsize=8)
    fig.suptitle("같은 576개 이미지 토큰, 질문에 따라 읽는 자리가 달라진다 (일: 지어낸 토이, 키 벡터 4-d)", fontsize=11, y=1.02)
    return fig


@register("10_diag_g2_patch14")
def _():
    plt = setup_mpl()
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(8.6, 6.4))
    W = 140  # data units = pixels; axes 8.6in -> 1 px ~ 4.4pt
    ax.set_xlim(0, W); ax.set_ylim(0, 112); ax.invert_yaxis(); ax.set_aspect("equal")
    ax.add_patch(Rectangle((0, 0), W, 112, fc="#f7f1e1", ec="#444", lw=1.5))
    for g in range(0, W + 1, 14):
        ax.axvline(g, color="#6b8fb5", lw=0.7)
    for g in range(0, 113, 14):
        ax.axhline(g, color="#6b8fb5", lw=0.7)
    # text lines of char heights 28, 14, 8 px (char width ~ 0.6 h)
    y = 4
    for h, s in ((28, "STOP"), (14, "EXIT 12"), (8, "SMALL PRINT 2024")):
        cw = 0.6 * h
        fs = h * 0.72 * 72 / (8.6 * 72 / W) * 0.0 + h * 0.72 * (8.6 * 72 / W) / 1.0 * 0.0
        pt = h * 0.72 * (6.4 * 72 / 112) * 0.0
        # px -> pt: axes spans W units over about 7.6 in
        px_pt = (7.6 * 72) / W
        ax.text(2, y + h / 2, s, fontsize=h * 0.72 * px_pt, va="center", ha="left", family="DejaVu Sans", fontweight="bold")
        n_chars = len(s); width_px = n_chars * cw
        ax.text(W - 2, y + h / 2, "높이 %d px\n한 패치(14 px)에 글자 %.1f개" % (h, 14 / cw), ha="right", va="center", fontsize=9, color=C["acc"],
                bbox=dict(fc="white", ec="none", alpha=0.85))
        y += h + 8
    ax.set_xticks(range(0, W + 1, 14)); ax.set_yticks(range(0, 113, 14)); ax.tick_params(labelsize=7)
    ax.set_title("패치 격자(14 x 14 px)와 글자 크기 (일: 지어낸 토이, 글자 폭 = 0.6 x 높이 가정)\n패치 1개 = 입력 588개 값 (14x14x3) -> 시각 토큰 1개 (1024-d)", fontsize=10)
    return fig


@register("10_diag_g2_tokencost")
def _():
    plt = setup_mpl()
    names = ["LLaVA\n224 px\n(256)", "LLaVA-1.5\n336 px\n(576)", "HD 2x2\n224 타일\n+전체 (1280)", "336 타일 2x2\n(2304)", "336 타일 2x2\n+전체 (2880)"]
    N = np.array([256, 576, 1280, 2304, 2880])
    T = N + 60                                   # + 60 text tokens (assumed prompt length)
    kv = T * 0.5                                 # MiB, 7B fp16: 2*32*4096*2 B = 0.5 MiB per token
    ent = T.astype(float) ** 2 / 1e6             # score entries per layer per head, millions
    print("tokens", N.tolist(), "KV MiB", kv.tolist(), "entries(M)", np.round(ent, 3).tolist())
    fig, axs = plt.subplots(1, 3, figsize=(14.4, 4.6))
    colors = ["#9ecae1", "#6baed6", "#fdae6b", "#fd8d3c", "#e6550d"]
    for a, vals, ttl, fmt in ((axs[0], N, "이미지 토큰 수", "{:.0f}"), (axs[1], kv, "KV cache (MiB, 7B fp16, 텍스트 60 토큰 포함)", "{:.0f}"),
                              (axs[2], ent, "attention 점수 칸 수 / (층 x head) (백만)", "{:.2f}")):
        b = a.bar(range(5), vals, color=colors, ec="#333")
        for i, v in enumerate(vals):
            a.text(i, v, fmt.format(v), ha="center", va="bottom", fontsize=9)
        a.set_xticks(range(5)); a.set_xticklabels(names, fontsize=8); a.set_title(ttl, fontsize=10)
        a.spines[["top", "right"]].set_visible(False)
    fig.suptitle("해상도를 올리면 토큰은 선형, attention 칸은 제곱, KV cache는 선형으로 는다 (일: 직접 계산)", fontsize=11, y=1.03)
    return fig


@register("10_diag_g2_hdpipe")
def _():
    fig, ax = new_ax(15, 8.2, (0, 150), (0, 82), "LLaVA-1.5-HD: 224 px 타일을 따로 인코딩하고 전체 축소본을 덧붙인다 (일: 직접 그린 도식, 논문 A.1)")
    box(ax, 1, 56, 16, 20, "입력 이미지\n(임의 크기,\n예 448x448)", fc=C["img"], fs=9)
    box(ax, 22, 56, 26, 20, "목표 해상도 선택\n(최대 6격자: 1x1..1x6,\n2x2, 2x3 + 전치)\n+ 패딩 / 리사이즈", fc="#fff2cc", fs=8.5)
    arrow(ax, (17, 66), (22, 66), "")
    box(ax, 53, 56, 24, 20, "224x224 타일로 분할\n예: 2x2 = 4장\n각 3x224x224", fc=C["img"], fs=9)
    arrow(ax, (48, 66), (53, 66), "")
    box(ax, 82, 56, 30, 20, "CLIP ViT-L/14 (224, frozen)\n타일마다 독립 인코딩\n257x1024 -> [CLS] 제거\n-> 16x16x1024", fc=C["frozen"], fs=8.5)
    arrow(ax, (77, 66), (82, 66), "x4")
    box(ax, 117, 56, 32, 20, "특징 지도로 되붙이기\n2x2 -> 32x32x1024\n패딩 토큰 제거\n각 행 끝에 row-end 토큰\n32 x (32+1) = 1056", fc="#e6f3d6", fs=8.5)
    arrow(ax, (112, 66), (117, 66), "")
    # global path
    box(ax, 22, 28, 26, 16, "전체 이미지를\n정사각 패딩 + 224로 축소\n(전역 문맥)", fc=C["img"], fs=8.5)
    arrow(ax, (9, 56), (9, 36), "")
    arrow(ax, (9, 36), (22, 36), "")
    box(ax, 82, 28, 30, 16, "같은 CLIP (224)\n257x1024 -> 16x16x1024\n= 256 토큰", fc=C["frozen"], fs=8.5)
    arrow(ax, (48, 36), (82, 36), "")
    box(ax, 117, 28, 32, 16, "합치기: 1056 + 256\n= 1312 x 1024\n(둘의 순서는 논문에 명시 없음)", fc="#e6f3d6", fs=8.5)
    arrow(ax, (112, 36), (117, 36), "")
    arrow(ax, (133, 56), (133, 44), "")
    box(ax, 117, 6, 32, 14, "MLP projector -> 1312 x 4096\n-> Vicuna-13B (LLaVA-1.5-HD)", fc=C["llm"], fs=9)
    arrow(ax, (133, 28), (133, 20), "")
    text(ax, 1, 18, "추가 학습: 고해상도 전용 사전학습 없음 (A.1.2).\n기존 LLaVA-1.5 데이터로 같은 절차의 visual instruction tuning만 한다.\nViT는 224 px 입력 그대로라 위치 임베딩 보간이 필요 없다.", fs=9)
    text(ax, 1, 5, "토큰 수 1312 = 1024 + 32 + 256 은 필자 계산 (정사각 448 입력, 패딩 없음 가정).", fs=9, color=C["gray"])
    return fig


@register("10_diag_g2_hdlayout")
def _():
    plt = setup_mpl()
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(13.4, 6.2))
    ax.set_xlim(0, 134); ax.set_ylim(0, 62); ax.axis("off")
    tcol = ["#6a8fd8", "#f0a050", "#a8a8a8", "#7cc47c"]  # tiles A,B,C,D like the slide
    s = 3       # toy tile = 3x3 tokens (real: 16x16)
    cell = 4.2
    ox, oy = 4, 20
    num = 1
    order = {}
    for r in range(2 * s):
        for c in range(2 * s):
            t = (r // s) * 2 + (c // s)
            x = ox + c * cell + (1.2 if c >= s else 0)
            y = oy + (2 * s - 1 - r) * cell
            ax.add_patch(Rectangle((x, y), cell, cell, fc=tcol[t], ec="white", lw=1))
            order[(r, c)] = None
        # row-end token
        x = ox + 2 * s * cell + 2.4
        y = oy + (2 * s - 1 - r) * cell
        ax.add_patch(Rectangle((x, y), cell, cell, fc="#d62728", ec="white", lw=1))
    # numbering in flatten order (row-major over stitched map, row-end after each row)
    k = 1
    for r in range(2 * s):
        for c in range(2 * s):
            x = ox + c * cell + (1.2 if c >= s else 0)
            y = oy + (2 * s - 1 - r) * cell
            ax.text(x + cell / 2, y + cell / 2, str(k), ha="center", va="center", fontsize=8, color="white", fontweight="bold")
            k += 1
        x = ox + 2 * s * cell + 2.4
        y = oy + (2 * s - 1 - r) * cell
        ax.text(x + cell / 2, y + cell / 2, str(k), ha="center", va="center", fontsize=8, color="white", fontweight="bold")
        k += 1
    n_grid = k - 1
    # global (purple) 3x3
    gx, gy = 66, 30
    for r in range(s):
        for c in range(s):
            ax.add_patch(Rectangle((gx + c * cell, gy + (s - 1 - r) * cell), cell, cell, fc="#8e5bb5", ec="white", lw=1))
            ax.text(gx + c * cell + cell / 2, gy + (s - 1 - r) * cell + cell / 2, str(n_grid + r * s + c + 1), ha="center", va="center", fontsize=8, color="white", fontweight="bold")
    total = n_grid + s * s
    ax.text(ox, oy + 2 * s * cell + 3, "분할한 타일 2x2를 인코딩한 뒤 되붙인 특징 지도 (토이: 타일당 3x3, 실제는 16x16)", fontsize=10, fontweight="bold", va="bottom")
    ax.text(ox + 2 * s * cell + 2.4 + cell / 2, oy - 2.2, "row-end\n토큰", fontsize=8.5, color="#d62728", ha="center", va="top")
    ax.text(gx, gy + s * cell + 2, "전체 축소본 3x3 (실제 16x16)", fontsize=10, fontweight="bold", va="bottom", color="#8e5bb5")
    ax.text(66, 18, "번호 = LLM 입력 순서. 행 우선(row-major)이라 한 줄이 두 타일을\n가로지른다: 1~3은 왼쪽 위 타일(파랑), 4~6은 오른쪽 위 타일(주황),\n7은 row-end 토큰. 타일 하나씩 이어 붙이는 것이 아니다.", fontsize=9.5, va="top")
    ax.text(66, 5.5, "토이 합계 = 6x6 + 6 + 3x3 = %d 토큰.  실제(정사각 448 입력, 패딩 없음) = 32x32 + 32 + 256 = 1312 토큰 (필자 계산)." % total, fontsize=9.5, color=C["gray"])
    ax.text(0, 61, "LLaVA-1.5-HD 시각 토큰의 순서 (일: 직접 그린 도식, 논문 A.1 서술을 풀어 그림)\n(합친 순서(전체 축소본이 앞/뒤)는 논문에 명시 없음: 여기서는 뒤에 그렸다)", fontsize=10.5, fontweight="bold", va="top")
    print("toy total", total, "grid part", n_grid)
    return fig


@register("10_diag_g2_ablation15")
def _():
    plt = setup_mpl()
    labs = ["0 LLaVA(7B,224)", "1 +VQAv2", "2 +format prompt", "3 +MLP connector", "4 +OKVQA/OCR", "5 +region VQA", "6 +336 px", "7 +GQA", "8 +ShareGPT", "9 +LLM 13B"]
    gqa = [np.nan, 47.0, 46.8, 47.3, 50.0, 50.3, 51.4, 62.0, 62.0, 63.3]
    mme = [809.6, 1197.0, 1323.8, 1355.2, 1377.6, 1426.5, 1450, 1469.2, 1510.7, 1531.3]
    mmv = [25.5, 27.7, 26.3, 27.8, 29.6, 30.8, 30.3, 30.7, 31.1, 36.1]
    print("MLP step deltas: GQA %.1f MME %.1f MM-Vet %.1f" % (gqa[3] - gqa[2], mme[3] - mme[2], mmv[3] - mmv[2]))
    print("format step delta MME %.1f" % (mme[2] - mme[1]))
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 5.0), sharey=True)
    y = np.arange(len(labs))[::-1]
    hl = {2: "#fd8d3c", 3: "#e31a1c", 6: "#6a51a3", 9: "#1f78b4"}
    for a, vals, ttl in ((axs[0], gqa, "GQA (7번 이후 *: 학습에 GQA 이미지 포함)"), (axs[1], mme, "MME (perception)"), (axs[2], mmv, "MM-Vet")):
        cols = [hl.get(i, "#9ecae1") for i in range(len(labs))]
        a.barh(y, [0 if np.isnan(v) else v for v in vals], color=cols, ec="#333")
        for yy, v in zip(y, vals):
            if not np.isnan(v):
                a.text(v, yy, " %g" % v, va="center", fontsize=8.5)
        a.set_title(ttl, fontsize=10)
        a.spines[["top", "right"]].set_visible(False)
    axs[0].set_yticks(y); axs[0].set_yticklabels(labs, fontsize=9)
    axs[0].set_xlim(0, 75); axs[1].set_xlim(0, 1800); axs[2].set_xlim(0, 45)
    fig.suptitle("LLaVA-1.5 논문 Table 2 (7B, 행 9만 13B): 데이터 단계가 크고, MLP 단계(주황 빨강)는 작다. 진한 막대 = 형식 프롬프트(2), MLP(3), 336 px(6), 13B(9)", fontsize=10.5, y=1.02)
    return fig


@register("10_diag_g2_mix665")
def _():
    plt = setup_mpl()
    data = [("LLaVA-Instruct", 158, "대화/설명/추론", "conv", "(형식 프롬프트 없음)"), ("ShareGPT", 40, "텍스트 전용 대화", "conv", "(없음)"),
            ("VQAv2", 83, "짧은 VQA", "vqa", "single word or phrase"), ("GQA", 72, "짧은 VQA", "vqa", "single word or phrase"),
            ("OKVQA", 9, "지식 VQA", "vqa", "single word or phrase"), ("OCRVQA", 80, "OCR", "ocr", "single word or phrase"),
            ("A-OKVQA", 66, "객관식", "vqa", "option's letter"), ("TextCaps", 22, "글자 있는 캡션", "ocr", "one-sentence caption"),
            ("RefCOCO", 48, "영역 <-> 설명", "reg", "short description / bounding box"), ("Visual Genome", 86, "영역 <-> 설명", "reg", "short description / bounding box")]
    tot = sum(d[1] for d in data)
    print("sum of rows", tot, "(paper total 665K; rounding)")
    col = {"conv": "#6baed6", "vqa": "#fd8d3c", "ocr": "#74c476", "reg": "#9e9ac8"}
    fig, ax = plt.subplots(figsize=(12.5, 5.6))
    y = np.arange(len(data))[::-1]
    ax.barh(y, [d[1] for d in data], color=[col[d[3]] for d in data], ec="#333")
    for yy, d in zip(y, data):
        ax.text(d[1] + 1.5, yy, "%dK  %s  |  prompt: %s" % (d[1], d[2], d[4]), va="center", fontsize=9)
    ax.set_yticks(y); ax.set_yticklabels([d[0] for d in data], fontsize=10)
    ax.set_xlim(0, 340); ax.set_xlabel("샘플 수 (K)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("LLaVA-1.5 Stage 2 데이터 혼합 665K (논문 Table 7; 행 합 = %dK, 논문 합계 665K와 반올림 차이) (일: 직접 그린 도식)" % tot, fontsize=10.5)
    return fig
