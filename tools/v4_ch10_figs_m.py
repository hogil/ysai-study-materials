#!/usr/bin/env python
"""Chapter 10 figures, chunk M (written by the coordinator): Qwen2-VL / Qwen2.5-VL (3.7-3.8) and video token budget (5.x).
Run via tools/v4_ch10_figs.py --only 10_diag_m_  (or 10_p19 / 10_p20 / 10_paper_qwen for crops). Python: `python -P`."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v4_ch10_lib import *  # noqa: F401,F403
import numpy as np

QW2, QW25 = "2409.12191", "2502.13923"


# ------------------------------------------------------------------ slide crops / paper figures
@register("10_p19_crop_a")
def _():
    slide_crop(19, (0.02, 0.12, 0.98, 0.97), "10_p19_crop_a")


@register("10_p20_crop_a")
def _():
    slide_crop(20, (0.04, 0.12, 0.96, 0.80), "10_p20_crop_a")


@register("10_paper_qwen2vl_fig2")
def _():
    paper_crop(QW2, 4, (0.10, 0.075, 0.92, 0.475), "10_paper_qwen2vl_fig2")


@register("10_paper_qwen2vl_fig3")
def _():
    paper_crop(QW2, 5, (0.10, 0.075, 0.92, 0.215), "10_paper_qwen2vl_fig3")


@register("10_paper_qwen2vl_tab8_fig5")
def _():
    paper_crop(QW2, 15, (0.10, 0.085, 0.92, 0.435), "10_paper_qwen2vl_tab8_fig5")


@register("10_paper_qwen25vl_fig1")
def _():
    paper_crop(QW25, 3, (0.10, 0.07, 0.92, 0.46), "10_paper_qwen25vl_fig1")


# ------------------------------------------------------------------ diagrams
def _tokens(h, w, merge=2, patch=14):
    f = patch * merge
    return (h // f) * (w // f)


@register("10_diag_m_qwen_forward")
def _():
    H, W = 700, 1260
    gh, gw = H // 14, W // 14          # 50 x 90 patches
    n_patch = gh * gw                  # 4500
    n_tok = n_patch // 4               # 1125
    fig, ax = new_ax(15, 8.4, (0, 150), (0, 84), "Qwen2-VL-7B: 700 x 1260 이미지 한 장의 forward 모양 (일: 직접 그린 도식, 설정은 HF config.json)")
    box(ax, 1, 58, 22, 18, f"이미지\n3 x {H} x {W}\n(28의 배수: 리사이즈 없음)", fc=C["img"], fs=9)
    box(ax, 27, 58, 28, 18, f"패치화 14 x 14\n{gh} x {gw} = {n_patch}개\n(이미지는 같은 프레임 2장으로 취급:\n2 x 14 x 14 x 3 = 1,176개 값/패치)", fc="#fff2cc", fs=8.5)
    box(ax, 61, 56, 40, 22, f"ViT 675M (학습)\n32층, 폭 1280, 16 head, 2D-RoPE\n(절대 위치 임베딩 없음)\n입력/출력 {n_patch} x 1280", fc=C["train"], fs=9)
    box(ax, 107, 58, 41, 18, f"2 x 2 병합 MLP (학습)\n{n_patch} x 1280 -> 이웃 4개를 이어 붙여\n{n_tok} x 5120 -> MLP -> {n_tok} x 3584", fc=C["train"], fs=8.5)
    for a, b in [(21, 27), (55, 61), (101, 107)]:
        arrow(ax, (a + 0.3, 67), (b - 0.3, 67), "")
    arrow(ax, (127, 57.5), (127, 46), f"{n_tok} x 3584")
    box(ax, 62, 22, 86, 22, "", fc="#ffffff", lw=1.6)
    text(ax, 105, 41.3, f"LLM 입력 줄 = <|vision_start|> + 시각 토큰 {n_tok}개 + <|vision_end|> + 글 토큰", fs=9.5, ha="center", bold=True)
    token_row(ax, 64, 27, ["글\n(앞)", "start", f"시각 토큰 x {n_tok}", "end", "글\n(질문)"], [C["txt"], C["act"], C["vis"], C["act"], C["txt"]], w=16, h=9, gap=0.8, fs=8.5)
    box(ax, 62, 4, 86, 14, "Qwen2-7B (학습 2-3단계)  28층, 폭 3584, 28 head, KV head 4 (GQA), M-RoPE(t,h,w = 16,24,24 쌍)\n시각 토큰도 글 토큰과 같은 causal self-attention으로 처리", fc=C["llm"], fs=9)
    arrow(ax, (105, 21.5), (105, 18.3), "")
    text(ax, 1, 40, "토큰 수 공식 (일 + 논문)", fs=10, bold=True)
    text(ax, 1, 33, f"토큰 = (H / 28) x (W / 28)\n     = {H // 28} x {W // 28} = {n_tok}\n(14 px 패치 {n_patch}개를 2 x 2로 병합)", fs=9.5)
    text(ax, 1, 18, "논문 예: 224 x 224 -> 16 x 16 = 256패치 -> 64토큰\n+ start/end 2개 = 66토큰", fs=9)
    return fig


@register("10_diag_m_qwen_slide_tokens")
def _():
    plt = setup_mpl()
    items = [("Picture 1\n8204 x 1092", 8204, 1092, 11427), ("Picture 2\n28 x 224", 28, 224, 8), ("Picture 3\n700 x 1260", 700, 1260, 1125)]
    fig, axs = plt.subplots(1, 2, figsize=(14, 5.2), gridspec_kw={"width_ratios": [1.1, 1]})
    a = axs[0]
    names = [i[0] for i in items]
    calc = [_tokens(h, w) for _, h, w, _ in items]
    sl = [i[3] for i in items]
    x = np.arange(3)
    a.bar(x - 0.2, sl, 0.38, color="#9ecae1", label="슬라이드/논문 Fig. 2의 숫자")
    a.bar(x + 0.2, calc, 0.38, color="#fd8d3c", label="공식 (H/28) x (W/28)")
    a.set_yscale("log")
    for i in range(3):
        a.text(i - 0.2, sl[i] * 1.1, f"{sl[i]:,}", ha="center", fontsize=9)
        a.text(i + 0.2, calc[i] * 1.1, f"{calc[i]:,}", ha="center", fontsize=9)
    a.set_xticks(x)
    a.set_xticklabels(names, fontsize=9)
    a.set_ylim(3, 4e4)
    a.set_title("세 이미지: 공식이 슬라이드 숫자와 정확히 일치", fontsize=10.5, fontweight="bold")
    a.legend(fontsize=8.5, loc="upper right")
    b = axs[1]
    b.axis("off")
    rows = [("가설", "프레임 간격", "시간 묶음 수", "묶음당 토큰", "합계"),
            ("(A) 1 fps", "16 프레임", "16 / 2 = 8", "12 x 23 = 276", "8 x 276 = 2,208"),
            ("(B) 2 fps, 그대로", "32 프레임", "32 / 2 = 16", "276", "16 x 276 = 4,416"),
            ("(C) 2 fps, 해상도 절반", "32 프레임", "16", "6 x 23 = 138\n(168 x 644)", "16 x 138 = 2,208")]
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            b.text(c * 0.2 + 0.01, 0.9 - r * 0.2, v, fontsize=8.8, va="top", fontweight="bold" if r == 0 else "normal",
                   color=("#d62728" if (r == 2 and c == 4) else "black"))
    b.set_xlim(0, 1)
    b.set_ylim(0, 1)
    b.set_title("Video 1 (16 s, 336 x 644, 2,208토큰): 같은 숫자를 만드는 세 가지 계산", fontsize=10.5, fontweight="bold")
    fig.tight_layout()
    return fig


@register("10_diag_m_policy_curve")
def _():
    plt = setup_mpl()
    fig, axs = plt.subplots(1, 2, figsize=(14, 5.2))
    a = axs[0]
    side = np.arange(112, 1793, 28)
    native = (side // 28) ** 2
    fixed = np.full_like(side, 576)
    # AnyRes-like tiles: ceil(side/336)^2 tiles x 576 + 576 thumbnail, capped at 5 tiles for ploting clarity
    tiles = np.maximum(1, np.ceil(side / 336)) ** 2
    anyres = np.where(side <= 336, 576, tiles * 576 + 576)
    a.plot(side, fixed, label="고정 336 px (LLaVA-1.5): 576", color="#6baed6", lw=2)
    a.plot(side, anyres, label="336 px 타일 + 전체 (AnyRes식)", color="#fd8d3c", lw=2)
    a.plot(side, native, label="네이티브 (Qwen2-VL): (변/28)^2", color="#d62728", lw=2)
    a.set_yscale("log")
    a.set_xlabel("정사각 이미지 한 변 (px)")
    a.set_ylabel("이미지 한 장의 시각 토큰 수")
    a.set_title("해상도 정책별 토큰 수 (정사각 입력 가정, 일)", fontsize=10.5, fontweight="bold")
    a.grid(alpha=0.3)
    a.legend(fontsize=8.5)
    b = axs[1]
    toks = np.array([576, 1125, 2880, 11427])
    names = ["LLaVA-1.5\n576", "Qwen2-VL\n700x1260\n1,125", "336 타일\n2x2+전체\n2,880", "Qwen2-VL\n8204x1092\n11,427"]
    llava_kv = toks * 0.5                      # MiB, 7B MHA fp16: 2*32*4096*2 B = 0.5 MiB
    qwen_kv = toks * (2 * 28 * 4 * 128 * 2) / 2**20   # MiB, GQA: 2 x 28 layers x 4 kv-head x 128 x 2 B
    x = np.arange(4)
    b.bar(x - 0.2, llava_kv, 0.38, color="#9ecae1", label="Vicuna-7B식 (MHA): 0.5 MiB/토큰")
    b.bar(x + 0.2, qwen_kv, 0.38, color="#fb6a4a", label="Qwen2-7B식 (GQA, KV head 4): 0.0547 MiB/토큰")
    for i in range(4):
        b.text(i - 0.2, llava_kv[i] * 1.03, f"{llava_kv[i]:,.0f}", ha="center", fontsize=8.5)
        b.text(i + 0.2, qwen_kv[i] * 1.03, f"{qwen_kv[i]:,.0f}", ha="center", fontsize=8.5)
    b.set_xticks(x)
    b.set_xticklabels(names, fontsize=8.5)
    b.set_ylabel("KV cache (MiB, fp16, 시각 토큰만)")
    b.set_title("같은 토큰 수라도 LLM의 KV head 수에 따라 캐시가 다르다", fontsize=10.5, fontweight="bold")
    b.legend(fontsize=8.5, loc="upper left")
    fig.tight_layout()
    print("qwen KV MiB/token", 2 * 28 * 4 * 128 * 2 / 2**20, "tokens", toks.tolist(), "llava", llava_kv.tolist(), "qwen", np.round(qwen_kv, 1).tolist())
    return fig


def _mrope_table():
    """text 'Describe this' (3 tokens, ids 0..2), <|vision_start|> (id 3), image grid h=2,w=3 (start=4), then text."""
    rows = []
    for i, t in enumerate(["Describe", "this", ":"]):
        rows.append((t, i, i, i))
    rows.append(("<|vision_start|>", 3, 3, 3))
    start, gh, gw = 4, 2, 3
    for h in range(gh):
        for w in range(gw):
            rows.append((f"img({h},{w})", start, start + h, start + w))
    nxt = start + max(gh, gw)
    rows.append(("<|vision_end|>", nxt, nxt, nxt))
    rows.append(("What", nxt + 1, nxt + 1, nxt + 1))
    return rows


@register("10_diag_m_mrope_ids")
def _():
    plt = setup_mpl()
    rows = _mrope_table()
    fig, ax = plt.subplots(figsize=(13, 5.6))
    ax.axis("off")
    heads = ["토큰", "t", "h", "w", "1D-RoPE였다면"]
    ncol = len(rows)
    for c, (name, t, h, w) in enumerate(rows):
        col = "#c8f0c8" if name.startswith("img") else ("#ffd9a6" if "vision" in name else "#ffe7b3")
        ax.add_patch(plt.Rectangle((c, 0), 0.95, 1.2, fc=col, ec="#333"))
        ax.text(c + 0.47, 1.0, name.replace("<|vision_", "<v_").replace("|>", ">"), ha="center", va="center", fontsize=7.6, rotation=0)
        for r, v in enumerate([t, h, w]):
            ax.add_patch(plt.Rectangle((c, -(r + 1) * 0.9), 0.95, 0.85, fc="white", ec="#888"))
            ax.text(c + 0.47, -(r + 1) * 0.9 + 0.42, str(v), ha="center", va="center", fontsize=10,
                    color=("#d62728" if (name.startswith("img") and r > 0) else "black"))
        ax.add_patch(plt.Rectangle((c, -4 * 0.9), 0.95, 0.85, fc="#eeeeee", ec="#888"))
        ax.text(c + 0.47, -4 * 0.9 + 0.42, str(c), ha="center", va="center", fontsize=10, color="#555")
    for r, lab in enumerate(["t (시간)", "h (높이)", "w (너비)", "1D-RoPE 위치"]):
        ax.text(-0.15, -(r + 1) * 0.9 + 0.42, lab, ha="right", va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(-2.3, ncol + 0.3)
    ax.set_ylim(-4.6, 1.8)
    ax.set_title("M-RoPE 위치 ID 토이: 글 3토큰 + vision_start + 이미지 격자 2 x 3 + vision_end + 글 (일, 논문 규칙)", fontsize=11, fontweight="bold", loc="left")
    ax.text(-2.2, -5.0, "규칙: 글은 (t,h,w)가 같다(= 1D RoPE). 이미지는 t 고정, (h,w)는 격자 위치. 다음 글은 앞 모달리티의 최대 ID + 1에서 시작.\n"
            "격자 6칸이 1D로는 6자리를 쓰지만 M-RoPE는 최대 ID가 3(=max(h,w) 폭)만 늘어난다.", fontsize=8.8, va="top")
    print("mrope rows", rows)
    return fig


@register("10_diag_m_abs_time_ids")
def _():
    plt = setup_mpl()
    fig, ax = plt.subplots(figsize=(13, 4.8))
    ax.axis("off")
    # 6 seconds of video. Qwen2.5-VL: temporal id = tokens_per_second(2) x start time of the temporal group (seconds)
    tps = 2
    cases = [("2 fps 샘플링: 프레임 12개 -> 시간 묶음 6개 (묶음당 1초)", [0, 1, 2, 3, 4, 5]),
             ("1 fps 샘플링: 프레임 6개 -> 시간 묶음 3개 (묶음당 2초)", [0, 2, 4])]
    for r, (ttl, starts) in enumerate(cases):
        y = 3.0 - r * 2.6
        ax.text(-0.2, y + 1.15, ttl, fontsize=10.5, fontweight="bold")
        for s in starts:
            dur = 1 if len(starts) == 6 else 2
            ax.add_patch(plt.Rectangle((s * 1.8, y), dur * 1.8 - 0.1, 0.9, fc="#c8f0c8", ec="#333"))
            ax.text(s * 1.8 + dur * 0.9 - 0.05, y + 0.62, f"{s}-{s + dur} s", ha="center", fontsize=8.5)
            ax.text(s * 1.8 + dur * 0.9 - 0.05, y + 0.2, f"t-ID = {tps * s}", ha="center", fontsize=10, fontweight="bold", color="#d62728")
    ax.text(-0.2, -2.6, "Qwen2.5-VL 규칙(코드): 시간 ID 간격 = tokens_per_second x (한 묶음이 덮는 초). 7B 설정 tokens_per_second = 2이므로 ID 1칸 = 0.5초.\n"
            "묶음이 몇 개이든 '3초 지점'의 ID는 6으로 같다. Qwen2-VL(프레임 번호 기준)에서는 2 fps와 1 fps에서 같은 시각의 ID가 달랐다.", fontsize=9, va="top")
    ax.set_xlim(-0.3, 11.3)
    ax.set_ylim(-3.6, 4.6)
    ax.set_title("절대 시간 정렬 M-RoPE 토이: 6초 영상, fps가 달라도 같은 시각은 같은 시간 ID (일, 코드 확인)", fontsize=11, fontweight="bold", loc="left")
    return fig
