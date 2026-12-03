#!/usr/bin/env python
"""Generate the extra figures of textbook v4 chapter 09 (audio-video models).

Usage:
  python -I tools/v4_ch09_figs.py paper    # figures cut from the cited arXiv papers
  python -I tools/v4_ch09_figs.py crops    # 200 dpi zoom crops of the lecture slides
  python -I tools/v4_ch09_figs.py diag     # self-made matplotlib diagrams
  python -I tools/v4_ch09_figs.py all

Outputs go to Multimodal/textbook_v4/figures/ (09_paper_*.png, 09_pNN_crop_*.png,
09_diag_*.png).  Existing files are never overwritten (skipped with a notice) unless
--force is given.  Slide pages must already be rendered with tools/render_slides.py.
The arXiv PDFs are downloaded once to a temp cache dir.
"""
import argparse
import io
import os
import sys
import tempfile
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
SLIDES = os.path.join(ROOT, "Multimodal", "Week10", "멀티모달및비디오 08 audio-video.pdf")
CACHE = os.path.join(tempfile.gettempdir(), "v4_ch09_papers")
FORCE = False
MAX_BYTES = 780 * 1024


# --------------------------------------------------------------------------- utils
def save_png(img, name):
    """Save a PIL image under OUT, lowering size until <= MAX_BYTES. Never overwrite."""
    from PIL import Image

    path = os.path.join(OUT, name)
    if os.path.exists(path) and not FORCE:
        print("skip (exists)", name)
        return
    os.makedirs(OUT, exist_ok=True)
    img = img.convert("RGB")
    scale = 1.0
    while True:
        im = img if scale == 1.0 else img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        if buf.tell() <= MAX_BYTES or scale < 0.35:
            break
        # first try palette quantisation (keeps text sharp), then shrink
        q = im.quantize(colors=128, method=Image.MEDIANCUT)
        buf = io.BytesIO()
        q.save(buf, "PNG", optimize=True)
        if buf.tell() <= MAX_BYTES:
            break
        scale *= 0.85
    with open(path, "wb") as f:
        f.write(buf.getvalue())
    print("saved", name, f"{buf.tell() // 1024} KB")


def trim(img, pad=8):
    from PIL import Image, ImageChops

    bg = Image.new(img.mode, img.size, (255, 255, 255))
    diff = ImageChops.difference(img.convert("RGB"), bg.convert("RGB"))
    bbox = diff.getbbox()
    if not bbox:
        return img
    x0, y0, x1, y1 = bbox
    return img.crop((max(0, x0 - pad), max(0, y0 - pad), min(img.width, x1 + pad), min(img.height, y1 + pad)))


def get_pdf(arxiv_id):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, arxiv_id + ".pdf")
    if not os.path.exists(p):
        print("download", arxiv_id)
        req = urllib.request.Request(f"https://arxiv.org/pdf/{arxiv_id}", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(p, "wb") as f:
            f.write(r.read())
    return p


def render_region(pdf, page_no, bbox, dpi):
    import fitz
    from PIL import Image

    doc = fitz.open(pdf)
    page = doc[page_no - 1]
    rect = fitz.Rect(*bbox) if bbox else page.rect
    pix = page.get_pixmap(dpi=dpi, clip=rect, alpha=False)
    return Image.open(io.BytesIO(pix.tobytes("png")))


# --------------------------------------------------------------------------- paper figures
# (output name, arXiv id, page, bbox in PDF points (None = full width margins), dpi)
W = (20, 0, 592, 0)  # x range helper; y filled per item
PAPER = [
    ("09_paper_syncphony_fig2.png", "2509.21893", 4, (20, 46, 592, 346), 230),
    ("09_paper_syncphony_fig3.png", "2509.21893", 5, (20, 46, 592, 205), 260),
    ("09_paper_syncphony_fig5.png", "2509.21893", 9, (100, 35, 592, 181), 230),
    ("09_paper_syncphony_fig6.png", "2509.21893", 10, (100, 35, 592, 184), 230),
    ("09_paper_syncphony_fig7.png", "2509.21893", 15, (20, 46, 592, 238), 220),
    ("09_paper_syncphony_fig8.png", "2509.21893", 19, (100, 343, 510, 432), 220),
    ("09_paper_syncphony_fig10.png", "2509.21893", 22, (20, 46, 592, 632), 130),
    ("09_paper_jamflow_fig1.png", "2506.23552", 2, (120, 172, 500, 326), 260),
    ("09_paper_jamflow_fig2.png", "2506.23552", 5, (100, 106, 592, 224), 260),
    ("09_paper_jamflow_fig3.png", "2506.23552", 7, (100, 106, 592, 286), 280),
    ("09_paper_jamflow_figA1A2.png", "2506.23552", 26, (100, 106, 592, 225), 220),
    ("09_paper_pyramidflow_fig3.png", "2410.05954", 6, (20, 46, 592, 207), 230),
    ("09_paper_sd3_fig2.png", "2403.03206", 5, (20, 46, 592, 389), 200),
    ("09_paper_f5tts_fig1.png", "2410.06885", 2, (65, 58, 530, 372), 220),
    ("09_paper_liveportrait_fig2.png", "2407.03168", 4, (40, 50, 560, 218), 260),
    ("09_paper_avsyncd_fig3.png", "2403.05659", 9, (20, 71, 592, 242), 230),
    ("09_paper_vaura_fig1.png", "2409.13689", 2, (45, 38, 305, 272), 260),
    ("09_paper_denseav_fig3.png", "2406.05629", 3, (20, 46, 592, 220), 230),
]


def do_paper(only=None):
    for name, aid, pg, bbox, dpi in PAPER:
        if only and only not in name:
            continue
        if os.path.exists(os.path.join(OUT, name)) and not FORCE:
            print("skip (exists)", name)
            continue
        img = trim(render_region(get_pdf(aid), pg, bbox, dpi))
        save_png(img, name)


# --------------------------------------------------------------------------- slide crops
# (name, slide page, (x0, y0, x1, y1) as fractions of the page)
CROPS = [
    ("09_p04_crop_a.png", 4, (0.06, 0.22, 0.765, 0.64)),   # whole Syncphony overview
    ("09_p04_crop_b.png", 4, (0.77, 0.24, 0.97, 0.48)),   # (a) audio cross-attention with Audio RoPE
    ("09_p08_crop_a.png", 8, (0.05, 0.545, 0.88, 0.85)),   # Motion-aware loss equation
    ("09_p08_crop_b.png", 8, (0.47, 0.32, 0.93, 0.495)),   # GT frame difference = motion map
    ("09_p09_crop_a.png", 9, (0.20, 0.27, 0.80, 0.61)),   # Audio Sync Guidance diagram
    ("09_p13_crop_a.png", 13, (0.06, 0.37, 0.94, 0.67)),  # score-matching guidance equations
    ("09_p14_crop_a.png", 14, (0.06, 0.37, 0.94, 0.67)),  # flow-matching guidance equations
    ("09_p26_crop_a.png", 26, (0.22, 0.35, 0.76, 0.55)),  # existing metrics table
    ("09_p27_crop_a.png", 27, (0.17, 0.33, 0.83, 0.71)),  # CycleSync pipeline
    ("09_p28_crop_a.png", 28, (0.30, 0.41, 0.70, 0.57)),  # Table 7 correlation
    ("09_p28_crop_b.png", 28, (0.23, 0.65, 0.77, 0.76)),  # Table 8 ranking
    ("09_p29_crop_a.png", 29, (0.16, 0.243, 0.80, 0.51)),  # Table 1 AVSync15
    ("09_p29_crop_b.png", 29, (0.16, 0.513, 0.80, 0.74)),  # Table 2 TheGreatestHits
    ("09_p33_crop_a.png", 33, (0.03, 0.385, 0.33, 0.84)),  # flexible inputs
    ("09_p33_crop_b.png", 33, (0.33, 0.385, 0.64, 0.84)),  # joint MM-DiT
    ("09_p33_crop_c.png", 33, (0.66, 0.385, 0.97, 0.84)),  # outputs
    ("09_p34_crop_a.png", 34, (0.36, 0.12, 0.97, 0.87)),  # MM-DiT for text-to-image
    ("09_p35_crop_a.png", 35, (0.05, 0.25, 0.40, 0.80)),  # selective fusion (training stack)
    ("09_p35_crop_b.png", 35, (0.385, 0.24, 0.63, 0.74)),  # block + masks
    ("09_p35_crop_c.png", 35, (0.61, 0.26, 0.88, 0.79)),  # inference flow
    ("09_p35_crop_d.png", 35, (0.38, 0.25, 0.61, 0.41)),  # the two attention masks
    ("09_p39_crop_a.png", 39, (0.02, 0.27, 0.37, 0.85)),  # loss structure
    ("09_p39_crop_b.png", 39, (0.31, 0.29, 0.99, 0.64)),  # loss equations
    ("09_p40_crop_a.png", 40, (0.03, 0.40, 0.575, 0.80)),  # LivePortrait renderer
    ("09_p40_crop_b.png", 40, (0.58, 0.40, 0.97, 0.78)),  # 21 keypoints / selected 4
]


def do_crops(only=None):
    import fitz
    from PIL import Image

    doc = fitz.open(SLIDES)
    for name, pg, fr in CROPS:
        if only and only not in name:
            continue
        if os.path.exists(os.path.join(OUT, name)) and not FORCE:
            print("skip (exists)", name)
            continue
        page = doc[pg - 1]
        r = page.rect
        clip = fitz.Rect(r.x0 + fr[0] * r.width, r.y0 + fr[1] * r.height, r.x0 + fr[2] * r.width, r.y0 + fr[3] * r.height)
        pix = page.get_pixmap(dpi=200, clip=clip, alpha=False)
        save_png(Image.open(io.BytesIO(pix.tobytes("png"))), name)


# --------------------------------------------------------------------------- diagrams
DIAGS = {}  # name -> function(plt) registered by @diag


def diag(name):
    def deco(fn):
        DIAGS[name] = fn
        return fn

    return deco


def do_diag(only=None):
    import site

    if site.getusersitepackages() not in sys.path:  # python -I hides the user site; matplotlib needs `packaging` from it
        sys.path.append(site.getusersitepackages())
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    for fam in ("Malgun Gothic", "NanumGothic", "AppleGothic"):
        if any(f.name == fam for f in font_manager.fontManager.ttflist):
            plt.rcParams["font.family"] = fam
            break
    plt.rcParams["axes.unicode_minus"] = False
    for name, fn in DIAGS.items():
        if only and only not in name:
            continue
        if os.path.exists(os.path.join(OUT, name)) and not FORCE:
            print("skip (exists)", name)
            continue
        fig = fn(plt)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        from PIL import Image

        buf.seek(0)
        save_png(Image.open(buf), name)


# @@DIAGRAMS@@ (diagram definitions are appended below)

# ---- shared drawing helpers -------------------------------------------------
C_VID, C_AUD, C_TXT, C_GRAY, C_GRN, C_RED = "#4A90D9", "#E8873A", "#8E6BBF", "#8A8A8A", "#3AA655", "#D64545"
L_VID, L_AUD, L_TXT, L_GRAY = "#DCEBFA", "#FBE3CF", "#E8DDF5", "#EEEEEE"


def _box(ax, x, y, w, h, text, fc="#EEEEEE", ec="#555555", fs=9, bold=False, lw=1.2, ls="-"):
    from matplotlib.patches import FancyBboxPatch

    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.08", fc=fc, ec=ec, lw=lw, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")


def _arrow(ax, x0, y0, x1, y1, color="#444444", lw=1.4, style="-|>", ls="-"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle=style, color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0))


@diag("09_diag_waveform_sampling.png")
def d_wave(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
    t = np.linspace(0, 1, 2000)

    def sig(t):
        return 0.8 * np.sin(2 * np.pi * 3 * t) + 0.3 * np.sin(2 * np.pi * 7 * t)

    for ax, fs, title in ((axs[0], 8, "낮은 샘플링 레이트: 1초에 8번만 잰다"), (axs[1], 32, "높은 샘플링 레이트: 1초에 32번 잰다")):
        ax.plot(t, sig(t), color="#999999", lw=1.2, label="실제 소리 (연속적인 압력 변화)")
        ts = np.arange(0, 1, 1 / fs)
        ax.vlines(ts, 0, sig(ts), color=C_VID, lw=1)
        ax.plot(ts, sig(ts), "o", color=C_VID, ms=4, label="샘플 (숫자로 저장되는 값)")
        ax.axhline(0, color="k", lw=0.5)
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("시간 (초)")
        ax.set_ylabel("진폭")
        ax.set_ylim(-1.3, 1.5)
    axs[0].legend(loc="upper right", fontsize=8)
    fig.suptitle("파형(waveform)과 샘플링: 소리는 '시간 순서로 나열된 숫자 열'이다 (44.1 kHz = 1초에 44,100개)", fontsize=11)
    fig.tight_layout()
    return fig


@diag("09_diag_spectrogram.png")
def d_spec(plt):
    import numpy as np

    sr = 16000
    t = np.arange(0, 1.0, 1 / sr)
    x = 0.5 * np.sin(2 * np.pi * (300 + 700 * t) * t)
    rs = np.random.RandomState(0)
    for c in (0.3, 0.6, 0.85):
        i = int(c * sr)
        x[i : i + 300] += rs.randn(300) * 0.8 * np.exp(-np.arange(300) / 60)
    n_fft, hop = 512, 128
    win = np.hanning(n_fft)
    frames = [x[i : i + n_fft] * win for i in range(0, len(x) - n_fft, hop)]
    S = np.abs(np.fft.rfft(np.array(frames), axis=1)).T

    def hz2mel(f):
        return 2595 * np.log10(1 + f / 700)

    def mel2hz(m):
        return 700 * (10 ** (m / 2595) - 1)

    n_mel = 40
    mpts = mel2hz(np.linspace(hz2mel(0), hz2mel(sr / 2), n_mel + 2))
    bins = np.floor((n_fft + 1) * mpts / sr).astype(int)
    fb = np.zeros((n_mel, n_fft // 2 + 1))
    for m in range(1, n_mel + 1):
        a, b, c = bins[m - 1], bins[m], bins[m + 1]
        for k in range(a, b):
            fb[m - 1, k] = (k - a) / max(1, b - a)
        for k in range(b, c):
            fb[m - 1, k] = (c - k) / max(1, c - b)
    M = fb @ S
    fig, axs = plt.subplots(3, 1, figsize=(9, 8.2), sharex=True)
    axs[0].plot(t, x, lw=0.5, color="#555555")
    axs[0].set_title("(1) 파형: 시간 -> 진폭 (16,000개/초)", fontsize=10)
    axs[0].set_ylabel("진폭")
    axs[1].imshow(20 * np.log10(S + 1e-3), origin="lower", aspect="auto", extent=[0, 1, 0, sr / 2], cmap="magma")
    axs[1].set_title("(2) 스펙트로그램: 짧은 창(n_fft=512)마다 주파수별 에너지. 가로=시간, 세로=주파수(Hz), 밝기=세기", fontsize=10)
    axs[1].set_ylabel("주파수 (Hz)")
    axs[2].imshow(20 * np.log10(M + 1e-3), origin="lower", aspect="auto", extent=[0, 1, 0, n_mel], cmap="magma")
    axs[2].set_title("(3) mel-spectrogram: 세로축을 사람 청각에 맞춘 mel 눈금 40칸으로 묶음 (낮은 음은 촘촘, 높은 음은 성김)", fontsize=10)
    axs[2].set_ylabel("mel 대역 번호")
    axs[2].set_xlabel("시간 (초)  -  세 번의 '탁' 소리는 세로 줄무늬로 나타난다")
    fig.suptitle("소리를 그림으로 바꾸기 (필자가 만든 합성 신호)", fontsize=11)
    fig.tight_layout()
    return fig


@diag("09_diag_av_timeline.png")
def d_timeline(plt):
    import numpy as np

    fig, ax = plt.subplots(figsize=(12.5, 5.0))
    rows = [
        ("영상 프레임 (24 fps)", 24, C_VID, "1칸 = 1/24 s = 0.0417 s"),
        ("영상 latent (시간 8배 압축, 3개/s)", 3, "#2B5F9E", "1칸 = 약 0.333 s (프레임 8장 분량)"),
        ("오디오 feature (HuBERT류 50 Hz, 추정)", 50, C_AUD, "1칸 = 0.02 s"),
        ("mel 프레임 (24 kHz, hop 256 -> 93.75/s)", 93.75, "#B5651D", "1칸 = 약 10.7 ms"),
        ("얼굴 모션 keypoint (25 fps)", 25, C_GRN, "1칸 = 0.04 s"),
    ]
    for i, (name, rate, col, note) in enumerate(rows):
        y = len(rows) - 1 - i
        xs = np.arange(0, int(rate) + 1) / rate
        xs = xs[xs < 1.0]
        ax.vlines(xs, y - 0.3, y + 0.3, color=col, lw=1.6 if rate < 30 else 0.8)
        ax.text(1.02, y, f"{name}\n{note}", va="center", fontsize=8.5)
    ax.axvline(0.5, color=C_RED, ls="--", lw=1)
    ax.text(0.5, len(rows) - 0.35, "같은 시각 t = 0.5 s", color=C_RED, ha="center", fontsize=9)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(-0.7, len(rows))
    ax.set_yticks([])
    ax.set_xlabel("실제 시간 (초), 1초 구간만 확대")
    ax.set_title("같은 1초 안에 들어 있는 칸 수가 시퀀스마다 다르다 -> '같은 시각'을 맞추는 규칙이 필요하다", fontsize=11)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    fig.subplots_adjust(right=0.6)
    return fig


@diag("09_diag_flow_matching.png")
def d_flow(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    x0, x1 = 0.0, 2.0
    ts = np.linspace(0, 1, 50)
    ax.plot(ts, (1 - ts) * x0 + ts * x1, color="#444444", lw=2)
    for t in (0.25, 0.5, 0.75):
        xt = (1 - t) * x0 + t * x1
        ax.plot([t], [xt], "o", color=C_VID)
        ax.annotate("", xy=(t + 0.12, xt + 0.24), xytext=(t, xt), arrowprops=dict(arrowstyle="-|>", color=C_RED, lw=1.5))
        ax.text(t + 0.02, xt - 0.28, f"t={t}  x_t={xt:.1f}", fontsize=8)
    ax.text(0.02, 2.3, "정답 velocity = x1 - x0 = 2 (어느 t에서도 같다)\n모델이 1.6을 냈다면 오차^2 = (1.6-2)^2 = 0.16", fontsize=9, color=C_RED, va="top")
    ax.plot([0], [x0], "s", color="#888888", ms=9)
    ax.plot([1], [x1], "s", color=C_GRN, ms=9)
    ax.text(0.02, -0.3, "x0 = 0 (노이즈)", fontsize=9)
    ax.text(0.7, 1.75, "x1 = 2 (데이터)", fontsize=9, color=C_GRN)
    ax.set_xlabel("시간 t (0 = 노이즈, 1 = 데이터)")
    ax.set_ylabel("값 x_t")
    ax.set_ylim(-0.5, 2.5)
    ax.set_title("1차원 장난감: 노이즈에서 데이터로 가는 직선 x_t = (1-t) x0 + t x1", fontsize=10)
    ax = axs[1]
    rng = np.random.RandomState(1)
    n = 60
    p0 = rng.randn(n, 2) * 0.6 + np.array([-2.0, 0.0])
    ang = rng.rand(n) * 2 * np.pi
    r = rng.rand(n) ** 0.5
    p1 = np.stack([2 + 0.45 * np.cos(ang) * r, 0.9 + 0.45 * np.sin(ang) * r], 1)
    p1[: n // 2] += np.array([0, -1.8])
    for a, b in zip(p0, p1):
        ax.plot([a[0], b[0]], [a[1], b[1]], color="#CCCCCC", lw=0.6)
    ax.scatter(*p0.T, s=14, color=C_GRAY, label="t=0 노이즈 x0")
    ax.scatter(*p1.T, s=14, color=C_GRN, label="t=1 데이터 x1")
    mid = 0.5 * (p0 + p1)
    ax.scatter(*mid.T, s=8, color=C_VID, label="t=0.5 중간 x_t")
    ax.legend(fontsize=8, loc="upper center", ncol=3)
    ax.set_title("2차원 장난감: 노이즈 점이 데이터 점으로 직선 이동\n(추론 때는 모델이 예측한 velocity를 따라 조금씩 이동)", fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylim(-2.6, 2.4)
    fig.tight_layout()
    return fig


@diag("09_diag_cfg_vectors.png")
def d_cfg(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
    specs = [
        ("ε(빈 조건) 조건 없음", "ε(c) 조건 있음", np.array([0.5, 0.2]), np.array([0.9, 0.1]), (1, 2), "CFG: 조건을 비운 출력 대 조건을 넣은 출력", C_VID),
        ("v_off (오디오 층 skip)", "v_full (전체 모델)", np.array([0.6, 0.4]), np.array([1.0, 0.5]), (1, 2, 3), "Audio Sync Guidance: skip한 출력 대 전체 출력", C_AUD),
    ]
    for ax, (nm_u, nm_c, u, c, ws, title, cu) in zip(axs, specs):
        ax.annotate("", xy=u, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#777777", lw=2))
        ax.annotate("", xy=c, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=cu, lw=2))
        ax.text(u[0] - 0.05, u[1] + 0.03, nm_u, fontsize=8.5, color="#555555", ha="right")
        ax.text(c[0] - 0.02, c[1] - 0.09, nm_c, fontsize=8.5, color=cu, ha="right")
        d = c - u
        prev = c
        for w in ws:
            p = c + w * d
            ax.annotate("", xy=p, xytext=prev, arrowprops=dict(arrowstyle="-|>", color=C_RED, lw=1.5, ls="--"))
            ax.plot(*p, "o", color=C_RED, ms=5)
            ax.text(p[0] + 0.03, p[1] + 0.03, f"w={w}: [{p[0]:.1f}, {p[1]:.2f}]", fontsize=8, color=C_RED)
            prev = p
        ax.set_xlim(-0.1, 2.8)
        ax.set_ylim(-0.1, 1.0)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("출력 벡터의 첫 성분")
        ax.set_ylabel("둘째 성분")
        ax.grid(alpha=0.3)
    axs[0].text(0.0, 0.82, "(1+w)·ε(c) - w·ε(빈) = ε(c) + w·(ε(c) - ε(빈))\n'조건이 만든 차이'를 w배 더 민다", fontsize=8.5)
    axs[1].text(0.0, 0.88, "(1+w)·v_full - w·v_off = v_full + w·(v_full - v_off)\n'오디오가 만든 차이'를 w배 더 민다", fontsize=8.5)
    fig.suptitle("가이던스 = 두 출력의 차이 방향으로 더 밀기 (본문 토이 숫자 그대로)", fontsize=11)
    fig.tight_layout()
    return fig


@diag("09_diag_attention_toy.png")
def d_attn(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4), gridspec_kw={"width_ratios": [1.0, 1.1]})
    ax = axs[0]
    labels = ["k1=[1,0]\n(v1=[10,0])", "k2=[0,1]\n(v2=[0,10])", "k3=[-1,0]\n(v3=[-10,0])"]
    scores = np.array([1, 0, -1]) / np.sqrt(2)
    w = np.exp(scores) / np.exp(scores).sum()
    ax.bar(range(3), w, color=[C_VID, "#9BBFE6", "#CFE0F3"])
    for i, v in enumerate(w):
        ax.text(i, v + 0.01, f"{v:.3f}", ha="center", fontsize=10)
    ax.set_xticks(range(3))
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylim(0, 0.7)
    ax.set_ylabel("attention 가중치 (합 = 1)")
    ax.set_title("영상 토큰 q=[1,0] 이 오디오 키 3개를 보는 비율\n출력 = 0.576·v1 + 0.284·v2 + 0.140·v3 = [4.36, 2.84]", fontsize=10)
    ax = axs[1]
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.text(5, 9.7, "cross-attention  대  joint attention", ha="center", fontsize=11, fontweight="bold")
    for i in range(3):
        _box(ax, 0.4 + i * 1.0, 7.0, 0.8, 0.8, f"V{i}", L_VID, C_VID, 8)
        _box(ax, 5.6 + i * 1.0, 7.0, 0.8, 0.8, f"A{i}", L_AUD, C_AUD, 8)
    ax.text(0.4, 8.0, "Query (영상)", fontsize=8, color=C_VID)
    ax.text(5.6, 8.0, "Key/Value (오디오)", fontsize=8, color=C_AUD)
    _arrow(ax, 5.5, 7.4, 3.6, 7.4, C_AUD, 2)
    ax.text(0.4, 6.1, "정보 흐름: 오디오 -> 영상 (한 방향). Syncphony의 오디오 경로", fontsize=8.5)
    for i in range(3):
        _box(ax, 0.4 + i * 1.0, 3.0, 0.8, 0.8, f"V{i}", L_VID, C_VID, 8)
        _box(ax, 3.4 + i * 1.0, 3.0, 0.8, 0.8, f"A{i}", L_AUD, C_AUD, 8)
    ax.text(0.4, 4.0, "[ 영상 토큰 | 오디오 토큰 ] 을 한 줄로 이어 붙여 self-attention", fontsize=8)
    ax.annotate("", xy=(0.8, 2.9), xytext=(3.8, 2.9), arrowprops=dict(arrowstyle="<|-|>", color="#444", lw=1.5, connectionstyle="arc3,rad=0.5"))
    ax.text(0.4, 1.2, "정보 흐름: 영상 <-> 오디오 (양방향). JAM-Flow의 MM-DiT\n(마스크로 누가 누구를 볼 수 있는지 제한)", fontsize=8.5)
    fig.tight_layout()
    return fig


@diag("09_diag_rope_rotation.png")
def d_rope(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.2), gridspec_kw={"width_ratios": [1, 1, 1.2]})
    ax = axs[0]
    for pos in range(4):
        a = np.deg2rad(10 * pos)
        ax.annotate("", xy=(np.cos(a), np.sin(a)), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=C_VID, lw=1.8))
        ax.text(1.05 * np.cos(a), 1.05 * np.sin(a) + 0.01 + 0.0 * pos, f"위치 {pos}: {10*pos}도", fontsize=8)
    ax.set_xlim(-0.1, 1.9)
    ax.set_ylim(-0.1, 0.8)
    ax.set_aspect("equal")
    ax.set_title("RoPE: 같은 벡터를 (위치 x 10도) 회전\n(2차원 단순화)", fontsize=10)
    ax.axis("off")
    ax = axs[1]
    d = np.arange(0, 19)
    ax.plot(d, np.cos(np.deg2rad(10 * d)), "o-", color=C_AUD)
    for dd in (0, 1, 5, 9):
        ax.text(dd + 0.3, np.cos(np.deg2rad(10 * dd)) + 0.04, f"{np.cos(np.deg2rad(10*dd)):.3f}", fontsize=8)
    ax.set_xlabel("위치 차이 |m - n|")
    ax.set_ylabel("q·k 점수 (같은 방향, 길이 1)")
    ax.set_title("점수는 '절대 위치'가 아니라 '위치 차이'로 결정\n차이 0이면 최대", fontsize=10)
    ax.grid(alpha=0.3)
    ax = axs[2]
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title("영상과 오디오에 '같은 시각 = 같은 위치 번호'를 주면", fontsize=10)
    for i in range(4):
        _box(ax, 0.6 + i * 2.2, 7.4, 1.8, 1.0, f"영상 프레임\n위치 {i}", L_VID, C_VID, 8)
        _box(ax, 0.6 + i * 2.2, 4.6, 1.8, 1.0, f"오디오 덩어리\n위치 {i}", L_AUD, C_AUD, 8)
        _arrow(ax, 1.5 + i * 2.2, 5.7, 1.5 + i * 2.2, 7.3, C_RED, 1.5, "<|-|>")
    ax.text(0.3, 2.6, "같은 시각이면 같은 각도로 회전 -> q·k 점수 최대\n-> 그 시각의 오디오 value를 가장 많이 가져온다\n(영상/오디오 특징 공간의 차이는 Linear가 맞춘다)", fontsize=8.5)
    fig.tight_layout()
    return fig


@diag("09_diag_latent_video.png")
def d_latent(plt):
    fig, ax = plt.subplots(figsize=(12, 3.6))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4)
    for i in range(6):
        _box(ax, 0.2 + i * 0.28, 1.4 + i * 0.12, 1.2, 0.9, "", L_VID, C_VID)
    ax.text(0.2, 3.0, "픽셀 영상\n5초 x 24fps = 121장 (논문 설정 가정)\n프레임 1장: 380 x 640 x 3(RGB)", fontsize=9, va="bottom")
    ax.text(0.2, 0.8, "숫자 개수 = 121 x 380 x 640 x 3\n= 약 8,830만 개", fontsize=9, color="#555")
    _arrow(ax, 2.6, 1.9, 4.4, 1.9, "#444", 2)
    _box(ax, 2.7, 2.1, 1.6, 0.6, "3D VAE 인코더\n(시간/공간 8배 압축)", L_GRAY, "#555", 8)
    for i in range(4):
        _box(ax, 4.8 + i * 0.35, 1.5 + i * 0.12, 0.9, 0.6, "", "#B7D3F0", "#2B5F9E")
    ax.text(4.8, 3.0, "영상 latent  (시간 압축 후 약 16칸)\n한 칸: 약 48 x 80 x C 채널 (C는 확인 불가)", fontsize=9, va="bottom")
    ax.text(4.8, 0.8, "1 + 120/8 = 16 latent frame (일: 첫 프레임을 따로\n세는 방식 가정). latent 1칸 ≈ 0.33초", fontsize=9, color="#555")
    _arrow(ax, 7.3, 1.9, 8.7, 1.9, "#444", 2)
    _box(ax, 8.8, 1.2, 3.0, 1.4, "Diffusion Transformer 는\nlatent 위에서만 작동\n(생성 후 VAE 디코더로 픽셀 복원)", L_VID, C_VID, 9)
    ax.set_title("영상 표현: 픽셀 영상 -> latent 영상 (생성 모델은 작은 쪽에서 일한다)", fontsize=11)
    return fig


@diag("09_diag_syncphony_blocks.png")
def d_sync_blocks(plt):
    fig, ax = plt.subplots(figsize=(13, 7.2))
    ax.axis("off")
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7.2)
    _box(ax, 0.2, 5.6, 2.2, 0.9, "이전 latent z_prev\n(첫 구간은 첫 프레임 latent)", L_VID, C_VID, 8)
    _box(ax, 0.2, 4.4, 2.2, 0.9, "노이즈 latent z_t\n[T_lat, H', W', C]", L_VID, C_VID, 8)
    _box(ax, 2.9, 4.9, 1.5, 1.0, "concat ->\npatchify\n토큰 [N_v, D]", L_GRAY, "#555", 8)
    _arrow(ax, 2.4, 6.0, 2.9, 5.5)
    _arrow(ax, 2.4, 4.8, 2.9, 5.3)
    _box(ax, 0.2, 2.9, 2.2, 0.9, "텍스트 'dog barking'\nCLIP + T5 (freeze)\n-> [N_txt, D]", L_TXT, C_TXT, 8)
    _box(ax, 0.2, 0.9, 2.2, 0.9, "오디오 파형 16 kHz\nDenseAV 인코더 (freeze)\n-> [L_a, D_a]", L_AUD, C_AUD, 8)
    _box(ax, 2.9, 0.9, 1.6, 0.9, "Audio Projector\n(Linear, 학습)\n-> [L_a, D]", L_AUD, C_AUD, 8, lw=2)
    _arrow(ax, 2.4, 1.35, 2.9, 1.35, C_AUD)
    # early blocks
    _box(ax, 5.2, 4.2, 3.2, 2.4, "Early Blocks x N (freeze)\n\n[ joint self-attn (텍스트+영상 토큰 이어 붙임) -> FFN ]\n앞쪽 블록은 텍스트/영상이 서로 다른 가중치를 쓰는\nMM-DiT식 (논문 D.1.2)\n외형, 장면 구조 담당", "#F4F4F4", "#2B5F9E", 8)
    _arrow(ax, 4.4, 5.4, 5.2, 5.4)
    _arrow(ax, 2.4, 3.35, 5.2, 4.6, C_TXT, 1.2)
    # later blocks
    _box(ax, 5.2, 0.9, 3.2, 3.0, "Later Blocks x M (학습)\n\n1) audio cross-attention\n    Q = 영상 토큰 + RoPE(l,h,w)\n    K = 오디오 세그먼트 + Audio RoPE(t_i)\n    V = 오디오 세그먼트\n2) joint self-attn (텍스트+영상)\n3) FFN\n움직임의 타이밍, 정교화 담당", L_AUD, C_AUD, 8, lw=2)
    _arrow(ax, 6.8, 4.2, 6.8, 3.9)
    _arrow(ax, 4.5, 1.35, 5.2, 1.7, C_AUD, 2)
    _box(ax, 9.0, 2.2, 1.7, 1.2, "velocity 예측\nv_theta\n[N_v, D]", L_GRAY, "#555", 8)
    _arrow(ax, 8.4, 2.6, 9.0, 2.8)
    _box(ax, 11.0, 2.2, 1.8, 1.2, "적분(30 step)\n-> Denoised latent", L_VID, C_VID, 8)
    _arrow(ax, 10.7, 2.8, 11.0, 2.8)
    _arrow(ax, 11.9, 3.4, 11.9, 6.3, C_GRN, 1.8)
    _arrow(ax, 11.9, 6.3, 1.3, 6.3, C_GRN, 1.8, "-")
    _arrow(ax, 1.3, 6.3, 1.3, 6.5, C_GRN, 1.8)
    ax.text(5.0, 6.55, "자기회귀: 출력 latent 를 다음 구간의 '이전 latent' 로 되먹임", color=C_GRN, fontsize=9)
    ax.text(9.0, 5.0, "추론 시 ASG 는 Later Blocks 의\naudio cross-attention 만 skip 한\n두 번째 순전파를 추가로 돌린다", fontsize=8.5, color=C_RED)
    ax.text(0.2, 0.1, "(일: 직접 그린 도식. 기호 shape 는 이해용이며 실제 크기는 논문에 명시되지 않음. N+M = 24, M = 16은 논문 D.1.2)", fontsize=8, color="#555")
    ax.set_title("Syncphony 블록 도식과 데이터 흐름 (freeze/학습, 오디오가 들어가는 위치)", fontsize=12)
    return fig


@diag("09_diag_audio_window.png")
def d_audio_window(plt):
    import numpy as np

    fig, axs = plt.subplots(2, 1, figsize=(11, 6.2), gridspec_kw={"height_ratios": [1.1, 1]})
    ax = axs[0]
    ax.set_xlim(-0.3, 8.8)
    ax.set_ylim(-1.2, 2.4)
    ax.axis("off")
    for l in range(9):
        _box(ax, l - 0.35, 1.5, 0.7, 0.6, f"z{l}", "#FFD9D9" if l == 4 else L_VID, C_RED if l == 4 else C_VID, 9)
    ax.axvspan(2.5, 5.5, ymin=0.0, ymax=0.55, color=L_AUD, alpha=0.8)
    ts = np.linspace(2.5, 5.5, 13)
    for t in ts:
        ax.vlines(t, 0.1, 0.7, color=C_AUD, lw=1.4)
        ax.text(t, -0.05, f"{t:.2f}".rstrip("0").rstrip("."), ha="center", fontsize=6.5, rotation=90, va="top")
    ax.annotate("", xy=(4, 1.45), xytext=(4, 0.75), arrowprops=dict(arrowstyle="<|-", color=C_RED, lw=1.5))
    ax.text(0.0, 0.35, "A_4 (Delta=1): 오디오 feature 들의 시간 인덱스를\n[l-1.5, l+1.5] = [2.5, 5.5] 에 선형 보간\n(중심 = 4.0 = 영상 위치 l)", fontsize=8.5, va="center")
    ax.text(0.0, 2.3, "영상 latent z_l 은 (l, h, w) 3차원 위치, 오디오 key 는 (t_i, 0, 0) 위치를 받는다 (논문 D.2)", fontsize=9)
    ax = axs[1]
    d = ts - 4
    score = np.cos(np.deg2rad(10 * d))
    ax.bar(ts, score, width=0.18, color=C_AUD)
    ax.set_ylim(0.9, 1.01)
    ax.set_xlabel("오디오 key 의 시간 인덱스 t_i  (영상 query 위치 l = 4)")
    ax.set_ylabel("RoPE q·k 점수 (10도/단위 가정)")
    ax.set_title("l=4 인 영상 토큰에게는 같은 시각(4.0)의 오디오가 점수 최대, 1.5 떨어진 곳은 cos 15도 = 0.966 (일: 토이)", fontsize=9)
    fig.tight_layout()
    return fig


@diag("09_diag_motion_weight.png")
def d_motion_weight(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 3, figsize=(13.5, 3.9))
    z = np.array([0, 0, 0, 0.8, 0.8, 0.8, 0, 0])
    m = np.abs(np.diff(z, prepend=z[0]))
    z2 = np.array([0, 0, 0, 0, 0.8, 0.8, 0, 0])
    m2 = np.abs(np.diff(z2, prepend=z2[0]))
    z2 = np.array([0, 0, 0, 0.8, 0.8, 0, 0, 0])
    x = np.arange(1, 9)
    ax = axs[0]
    zz = np.array([0.0, 0.0, 0.0, 0.8, 0.8, 0.0, 0.0, 0.0])
    mm = np.abs(np.diff(zz, prepend=zz[0]))
    ax.plot(x, zz, "o-", color=C_VID, label="정답 latent z (스칼라)")
    ax.bar(x, mm, color=C_RED, alpha=0.5, label="움직임 m = |z_l - z_(l-1)|")
    ax.legend(fontsize=8)
    ax.set_xlabel("프레임 l")
    ax.set_title("정답 latent 와 움직임 지도 (토이)", fontsize=10)
    ax = axs[1]
    w = 1 + 1.0 * mm**2
    ax.bar(x, w, color=[C_RED if v > 1 else "#9BBFE6" for v in w])
    for xi, v in zip(x, w):
        ax.text(xi, v + 0.01, f"{v:.2f}", ha="center", fontsize=8)
    ax.set_ylim(0.9, 1.8)
    ax.set_title("오차^2 에 붙는 가중치 (1 + λ m^2), λ=1\n정지 프레임은 1.00 (원래 loss 그대로)", fontsize=10)
    ax.set_xlabel("프레임 l")
    ax = axs[2]
    e2 = 0.01
    base = np.full(8, e2)
    mal = e2 * w
    ax.bar(x - 0.2, base, width=0.4, color="#9BBFE6", label=f"원래 loss  (합 {base.sum():.3f})")
    ax.bar(x + 0.2, mal, width=0.4, color=C_RED, label=f"Motion-aware (합 {mal.sum():.4f})")
    ax.legend(fontsize=8)
    ax.set_title("같은 오차(0.1)라도 움직이는 프레임의 loss 가 커진다\n(두 프레임 몫 25% -> 35% 로 상승: 본문 토이 B)", fontsize=10)
    ax.set_xlabel("프레임 l")
    fig.tight_layout()
    return fig


@diag("09_diag_asg_three_pass.png")
def d_asg3(plt):
    fig, ax = plt.subplots(figsize=(12.5, 4.8))
    ax.axis("off")
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 4.8)
    _box(ax, 0.2, 1.9, 1.5, 1.0, "현재 latent\nz_t", L_VID, C_VID, 9)
    rows = [
        (3.5, "① full model (텍스트 c + 오디오 a 모두 사용)\nε(z, c, a)", L_AUD, C_AUD),
        (2.0, "② off-sync model (오디오 cross-attn 층만 skip)\nε_off(z, c)", L_GRAY, "#555"),
        (0.5, "③ null-text (텍스트를 비움, 오디오는 사용)\nε(z, ∅_text)", L_TXT, C_TXT),
    ]
    for y, t, fc, ec in rows:
        _box(ax, 2.5, y, 4.6, 0.9, t, fc, ec, 8.5)
        _arrow(ax, 1.7, 2.4, 2.5, y + 0.45)
        _arrow(ax, 7.1, y + 0.45, 8.0, 2.4)
    _box(ax, 8.0, 1.6, 4.3, 1.6, "ε~ = ε_full\n  + w_a·(ε_full - ε_off)   <- 오디오가 만든 차이 (싱크)\n  + w_t·(ε_full - ε_null)  <- 텍스트가 만든 차이 (의미)\nw_a = 2, w_t = 4 (논문 식 6)", "#FFFBE6", "#B58900", 8.5)
    ax.text(0.2, 4.3, "추론 한 step 당 순전파 3번 (논문: 5초 영상 ASG 사용 2분 53초, 미사용 2분 01초)", fontsize=9, color=C_RED)
    ax.text(8.0, 0.8, "토이: v_full=[1.0,0.5], v_off=[0.6,0.4], v_null=[0.2,0.3]\n-> [1.0,0.5] + 2[0.4,0.1] + 4[0.8,0.2] = [5.0, 1.5]", fontsize=8.5)
    ax.set_title("오디오 가이던스(ASG) 와 텍스트 가이던스(CFG)를 더하는 방식 (논문 B.2)", fontsize=11)
    return fig


@diag("09_diag_cyclesync_toy.png")
def d_cycle(plt):
    import numpy as np

    A = np.array([0.4, 1.2, 2.0])
    B = np.array([0.4, 1.25, 2.8])
    tol = 0.1
    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_ylim(-0.6, 2.3)
    ax.set_xlim(0, 3.2)
    ax.set_yticks([0.4, 1.6])
    ax.set_yticklabels(["복원 오디오 Â\n(V2A 출력)", "원본 오디오 A"])
    for a in A:
        ax.axvspan(a - tol, a + tol, ymin=0.58, ymax=0.9, color=L_AUD)
        ax.vlines(a, 1.3, 1.9, color=C_AUD, lw=3)
        ax.text(a, 2.0, f"{a}", ha="center", fontsize=9)
    for b in B:
        ax.vlines(b, 0.1, 0.7, color=C_VID, lw=3)
        ax.text(b, -0.2, f"{b}", ha="center", fontsize=9)
    for a, b, ok in ((0.4, 0.4, True), (1.2, 1.25, True), (2.0, 2.8, False)):
        ax.annotate("", xy=(b, 0.72), xytext=(a, 1.28), arrowprops=dict(arrowstyle="-", color=C_GRN if ok else C_RED, lw=1.6, ls="-" if ok else ":"))
    ax.text(1.6, 1.0, "허용 오차 ±0.1 s 안이면 일치(초록)", fontsize=8.5, color=C_GRN, ha="center")
    ax.text(2.4, 1.0, "2.0 과 2.8 은 불일치(빨강)", fontsize=8.5, color=C_RED, ha="center")
    ax.set_xlabel("시간 (초)  (온셋 피크의 시각만 비교, 파형은 비교하지 않는다)")
    ax.set_title("CycleSync 직관 토이: A 의 2/3, Â 의 2/3 가 일치 -> (2+2)/(3+3) = 0.667 (일, 집합 정의는 논문과 다를 수 있음)", fontsize=10)
    fig.tight_layout()
    return fig


@diag("09_diag_syncnet_offset.png")
def d_syncnet(plt):
    import numpy as np

    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4))
    off = np.arange(-15, 16)
    rs = np.random.RandomState(3)
    d_ok = 6.5 + 0.25 * np.abs(off) ** 0.9 + rs.rand(len(off)) * 0.2 + 0.0
    d_ok[off == 0] = 5.4
    d_bad = 7.4 + rs.rand(len(off)) * 0.4
    for ax, dist, title in ((axs[0], d_ok, "입 모양과 소리가 맞는 영상"), (axs[1], d_bad, "소리와 무관한 입 움직임")):
        ax.plot(off, dist, "o-", ms=3, color=C_VID)
        i = np.argmin(dist)
        ax.plot(off[i], dist[i], "o", color=C_RED, ms=8)
        med = np.median(dist)
        ax.axhline(med, color="#999", ls="--", lw=1)
        ax.text(-14.5, med + 0.05, f"중앙값 {med:.2f}", fontsize=8, color="#666")
        ax.set_title(f"{title}\nLSE-D = 최솟값 {dist[i]:.2f} (낮을수록 좋음)\nLSE-C = 중앙값 - 최솟값 = {med - dist[i]:.2f} (높을수록 좋음)", fontsize=9)
        ax.set_xlabel("오디오를 영상에 대해 밀어 본 offset (프레임)")
        ax.set_ylabel("오디오창-입영상창 임베딩 거리")
    fig.suptitle("SyncNet 계열 LSE-D / LSE-C 의 직관 (합성 곡선, 정의는 일반 지식: 일)", fontsize=11)
    fig.tight_layout()
    return fig


@diag("09_diag_jamflow_blocks.png")
def d_jam_blocks(plt):
    fig, ax = plt.subplots(figsize=(13, 7.4))
    ax.axis("off")
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7.8)
    # inputs
    _box(ax, 0.3, 0.3, 3.4, 1.5, "Motion 입력 (T_f = 125, 25 fps)\ne_t^mouth  노이즈  [T_f, 4, 3]\ne~^masked  보이는/가린 입모션\ne^rest  나머지 표정  [T_f, 17, 3]", L_VID, C_VID, 8)
    _box(ax, 6.2, 0.3, 3.9, 1.5, "Audio 입력 (T_mel ≈ 469, 24 kHz hop 256)\na_t  노이즈 mel  [T_mel, 100]\na~^masked  보이는/가린 mel\nc^text  텍스트 (필러 토큰으로 길이를 맞춤)", L_AUD, C_AUD, 8)
    _box(ax, 0.3, 2.3, 3.4, 0.7, "Motion-DiT 입력층 -> [T_f, 1024]", "#C5DDF5", C_VID, 8)
    _box(ax, 6.2, 2.3, 3.9, 0.7, "Audio-DiT 입력층 -> [T_mel, 1024]", "#F8CFA8", C_AUD, 8)
    _arrow(ax, 2.0, 1.8, 2.0, 2.3)
    _arrow(ax, 8.15, 1.8, 8.15, 2.3)
    _box(ax, 0.3, 3.4, 9.8, 1.4, "Joint Branch (앞쪽 N/2 = 11 층)\n두 스트림은 각자 QKV/modulation/MLP 가중치를 쓰되, attention 만 [motion ; audio] 를 이어 붙여 계산\nAligned RoPE + 비대칭 마스크 (motion 질의: 국소 창 / audio 질의: audio 전역 + 같은 시각 motion)", "#E8E3F3", "#555", 8.5)
    _arrow(ax, 2.0, 3.0, 2.0, 3.4)
    _arrow(ax, 8.15, 3.0, 8.15, 3.4)
    _box(ax, 0.3, 5.2, 3.4, 0.8, "Motion Branch (뒤쪽 N/2 = 11 층)\n자기 스트림만", L_VID, C_VID, 8)
    _box(ax, 6.2, 5.2, 3.9, 0.8, "Audio Branch (뒤쪽 N/2 = 11 층)\n자기 스트림만", L_AUD, C_AUD, 8)
    _arrow(ax, 2.0, 4.8, 2.0, 5.2)
    _arrow(ax, 8.15, 4.8, 8.15, 5.2)
    _box(ax, 0.3, 6.3, 3.4, 0.7, "Final layer -> 예측 velocity [T_f, 12]", "#F3D4F5", "#8E3F9E", 8)
    _box(ax, 6.2, 6.3, 3.9, 0.7, "Final layer -> 예측 velocity [T_mel, 100]", "#F3D4F5", "#8E3F9E", 8)
    _arrow(ax, 2.0, 6.0, 2.0, 6.3)
    _arrow(ax, 8.15, 6.0, 8.15, 6.3)
    _box(ax, 10.6, 6.3, 2.2, 0.7, "LivePortrait\n렌더러 -> 얼굴 영상", L_GRAY, "#555", 8)
    _box(ax, 10.6, 5.2, 2.2, 0.7, "Vocos\n-> 음성 파형", L_GRAY, "#555", 8)
    _arrow(ax, 2.0, 7.0, 2.0, 7.35, "#8E3F9E", 1.2, "-", "--")
    _arrow(ax, 2.0, 7.35, 11.7, 7.35, "#8E3F9E", 1.2, "-", "--")
    _arrow(ax, 11.7, 7.35, 11.7, 7.0, "#8E3F9E", 1.2, "-|>", "--")
    _arrow(ax, 10.1, 5.6, 10.6, 5.6, "#8E3F9E", 1.2, "-|>", "--")
    ax.text(10.4, 3.5, "각 스트림: 22층, 은닉 1024,\n어텐션 헤드 16개 x 64\n(논문 supplementary A.2)\n전체 약 500M 파라미터\nAudio-DiT = F5-TTS 로 초기화", fontsize=8.5, color="#333")
    ax.text(10.4, 2.0, "손실: L = L_audio + L_motion\n(마스크된 위치에서만)", fontsize=8.5, color=C_RED)
    ax.text(0.3, 7.15, "", fontsize=1)
    ax.set_title("JAM-Flow 블록 도식 (일: 직접 그린 도식. 실제 수치는 논문 A.1, A.2의 값)", fontsize=12)
    return fig


@diag("09_diag_jamflow_tokens.png")
def d_jam_tokens(plt):
    fig, ax = plt.subplots(figsize=(13, 5.8))
    ax.axis("off")
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 6.2)
    tasks = [
        ("① 텍스트만\n-> 오디오 + 모션", "m", "m", True),
        ("② 텍스트 + 참조 목소리\n-> 오디오 + 모션", "m", "r", True),
        ("③ 참조 모션 + 텍스트\n-> 오디오 (더빙)", "v", "m", True),
        ("④ 참조 모션만\n-> 오디오 (텍스트 없음)", "v", "m", False),
        ("⑤ 참조 오디오\n-> 모션 (구동)", "m", "v", False),
    ]
    ax.text(3.9, 5.85, "모션 토큰 (10칸)", fontsize=9, color=C_VID, fontweight="bold")
    ax.text(8.6, 5.85, "오디오(mel) 토큰 (10칸)  + 텍스트", fontsize=9, color=C_AUD, fontweight="bold")
    for r, (name, mot, aud, txt) in enumerate(tasks):
        y = 4.7 - r * 1.0
        ax.text(0.1, y + 0.2, name, fontsize=8.5, va="center")
        for i in range(10):
            col = {"m": "#222222", "v": "#FFFFFF", "r": "#FFFFFF"}[mot]
            _box(ax, 3.9 + i * 0.34, y, 0.28, 0.4, "", col, C_VID, lw=1.2)
        for i in range(10):
            if aud == "m":
                col = "#222222"
            elif aud == "v":
                col = "#C9E7D0"
            else:  # reference voice for first 3 tokens
                col = "#C9E7D0" if i < 3 else "#222222"
            _box(ax, 8.6 + i * 0.34, y, 0.28, 0.4, "", col, C_AUD, lw=1.2)
        ax.text(12.0, y + 0.2, "text 있음" if txt else "text 없음", fontsize=8, va="center", color=C_TXT if txt else "#999")
    ax.text(0.1, 0.25, "검정 = 마스크(생성할 곳, loss 가 걸림), 흰색/연두 = 보이는 조건(참조), 한 모델이 마스크 패턴만 바꿔 다섯 과업을 모두 수행한다\n(과업 ①-④는 논문 Exclusive use cases, ⑤는 논문 요약의 audio-driven animation. 토큰 배치는 이해를 위한 필자 도식, 일)", fontsize=8.5)
    ax.set_title("inpainting 학습과 입력 조합: '무엇을 보여 주고 무엇을 가리는가' 가 곧 과업이다", fontsize=11)
    return fig


@diag("09_diag_attn_masks_toy.png")
def d_masks(plt):
    import numpy as np

    n = 8
    r = 1
    # keys: [motion 0..7 | audio 0..7]
    Mm = np.zeros((n, 2 * n))
    Ma = np.zeros((n, 2 * n))
    for i in range(n):
        for j in range(n):
            if abs(i - j) <= r:
                Mm[i, j] = 1
                Mm[i, n + j] = 1
        Ma[i, :n][i] = 1  # same timestamp motion
        Ma[i, n:] = 1  # global audio
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.6))
    for ax, M, title, col in (
        (axs[0], Mm, f"모션 질의 8개가 볼 수 있는 key\ne->e: 국소 창(±{r}), e->a: 대응 국소 창, 행당 key 수 = 6 (중앙)", "Blues"),
        (axs[1], Ma, "오디오 질의 8개가 볼 수 있는 key\na->a: 전역(8개 전부), a->e: 같은 시각 1개, 행당 key 수 = 9", "Oranges"),
    ):
        ax.imshow(M, cmap=col, vmin=0, vmax=1.3, aspect="equal")
        ax.axvline(n - 0.5, color="k", lw=1.5)
        ax.set_xticks(range(2 * n))
        ax.set_xticklabels([f"e{i}" for i in range(n)] + [f"a{i}" for i in range(n)], fontsize=7, rotation=90)
        ax.set_yticks(range(n))
        ax.set_yticklabels([f"{'e' if col == 'Blues' else 'a'}{i}" for i in range(n)], fontsize=8)
        ax.set_xlabel("key (열)")
        ax.set_ylabel("query (행)")
        ax.set_title(title, fontsize=9)
    fig.suptitle("JAM-Flow 의 비대칭 마스크 토이 (모션 8 + 오디오 8 토큰, 1:1 정렬 가정. 논문 4.4절 규칙과 Algorithm 2 를 따른 필자 도식, 일)", fontsize=10)
    fig.tight_layout()
    return fig


@diag("09_diag_aligned_rope.png")
def d_aligned(plt):
    import numpy as np

    Lm, La = 125, 469
    Lref = max(Lm, La)
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4))
    tm = np.arange(Lm) / Lm * 5
    ta = np.arange(La) / La * 5
    ax = axs[0]
    ax.plot(tm, np.arange(Lm), color=C_VID, label="모션: 위치 p = 0..124")
    ax.plot(ta, np.arange(La), color=C_AUD, label="오디오: 위치 p = 0..468")
    ax.axvline(1.0, color=C_RED, ls="--", lw=1)
    ax.text(1.05, 40, "t=1초: 모션 p=25\n오디오 p≈94\n-> 각도가 다르다", fontsize=8.5, color=C_RED)
    ax.set_title("정렬 없음: 각자 0,1,2,... 를 쓰면 같은 시각이 다른 각도", fontsize=10)
    ax.set_xlabel("실제 시간 (초)")
    ax.set_ylabel("RoPE 에 들어가는 위치 번호")
    ax.legend(fontsize=8)
    ax = axs[1]
    ax.plot(tm, np.arange(Lm) / Lm * Lref, color=C_VID, lw=5, alpha=0.6, label="모션: (p/125) x 469")
    ax.plot(ta, np.arange(La) / La * Lref, color=C_AUD, lw=1.5, label="오디오: (p/469) x 469")
    ax.set_title("Aligned RoPE: φ = (p/L)·L_ref·θ,  L_ref = max(L_a, L_m) = 469\n두 곡선이 겹친다 = 같은 시각 -> 같은 각도", fontsize=10)
    ax.set_xlabel("실제 시간 (초)")
    ax.set_ylabel("정규화된 위치 (p/L)·L_ref")
    ax.legend(fontsize=8)
    fig.suptitle("5초 클립 토이: 모션 25 fps = 125 토큰, mel 24 kHz/hop 256 = 약 469 토큰 (일: 논문 A.1 수치로 계산)", fontsize=10)
    fig.tight_layout()
    return fig


@diag("09_diag_keypoint_compact.png")
def d_compact(plt):
    fig, ax = plt.subplots(figsize=(10.5, 4))
    names = ["픽셀 영상\n(125 x 256 x 256 x 3)", "mel-spectrogram\n(469 x 100)", "전체 keypoint\n(125 x 21 x 3)", "입 keypoint e^mouth\n(125 x 4 x 3)"]
    vals = [125 * 256 * 256 * 3, 469 * 100, 125 * 21 * 3, 125 * 4 * 3]
    cols = ["#999999", C_AUD, "#7FB5E8", C_VID]
    ax.barh(names[::-1], vals[::-1], color=cols[::-1])
    ax.set_xscale("log")
    for i, v in enumerate(vals[::-1]):
        ax.text(v * 1.15, i, f"{v:,}", va="center", fontsize=9)
    ax.set_xlim(500, 2e9)
    ax.set_xlabel("5초 클립 하나를 표현하는 숫자 개수 (로그 눈금)")
    ax.set_title("JAM-Flow 가 모션을 '입 keypoint 4/21' 로 줄인 효과 (해상도 256x256 은 필자 가정, 일)", fontsize=10)
    fig.tight_layout()
    return fig


@diag("09_diag_design_compare.png")
def d_design(plt):
    fig, axs = plt.subplots(1, 2, figsize=(13, 5))
    for ax in axs:
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
    ax = axs[0]
    ax.set_title("Syncphony: 오디오는 '조건', 영상만 생성", fontsize=11)
    _box(ax, 0.5, 5.5, 3.5, 1.2, "오디오 (입력, freeze 인코더)", L_AUD, C_AUD, 9)
    _box(ax, 0.5, 2.5, 3.5, 1.5, "영상 latent 토큰\n(생성 대상, 사전학습 DiT)", L_VID, C_VID, 9)
    _arrow(ax, 2.25, 5.5, 2.25, 4.0, C_AUD, 3)
    ax.text(2.4, 4.7, "cross-attention (한 방향)", fontsize=8.5, color=C_AUD)
    _box(ax, 5.8, 2.5, 3.5, 1.5, "텍스트 + 첫 프레임", L_TXT, C_TXT, 9)
    _arrow(ax, 5.8, 3.25, 4.0, 3.25, C_TXT, 2)
    ax.text(0.3, 1.5, "강조: 영상의 타이밍(오디오가 지배)\n보장: 같은 시각 RoPE (소프트), ASG 로 증폭\n희생: 오디오는 수정 불가, 얼굴 외 일반 소리에 초점,\n영상 쪽이 오디오에 영향을 줄 수 없음", fontsize=8.5, va="top")
    ax = axs[1]
    ax.set_title("JAM-Flow: 오디오와 모션이 서로 조건이자 출력", fontsize=11)
    _box(ax, 0.5, 5.5, 3.5, 1.2, "오디오 mel (생성/조건)", L_AUD, C_AUD, 9)
    _box(ax, 0.5, 2.5, 3.5, 1.5, "입 keypoint 모션\n(생성/조건)", L_VID, C_VID, 9)
    ax.annotate("", xy=(2.25, 4.0), xytext=(2.25, 5.5), arrowprops=dict(arrowstyle="<|-|>", color="#444", lw=3))
    ax.text(2.4, 4.7, "joint attention (양방향)\n+ Aligned RoPE + 비대칭 마스크", fontsize=8.5)
    _box(ax, 5.8, 5.5, 3.5, 1.2, "텍스트 (Audio-DiT 로 입력)", L_TXT, C_TXT, 9)
    _arrow(ax, 5.8, 6.1, 4.0, 6.1, C_TXT, 2)
    ax.text(0.3, 1.5, "강조: 두 모달리티의 상호 조건화(텍스트는 오디오 쪽이 받음)\n보장: 마스크로 시간 대응 하드 제한 + inpainting 학습\n희생: 얼굴/음성 한정, 노이즈 데이터, 충돌 시 오디오가 더 많이 바뀜\n(논문 asymmetric adaptation)", fontsize=8.5, va="top")
    fig.suptitle("두 모델의 정보 흐름과 설계 선택의 의미 (일: 직접 그린 도식)", fontsize=12)
    fig.tight_layout()
    return fig

# @@MORE_DIAGRAMS@@


def main():
    global FORCE
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["paper", "crops", "diag", "all"])
    ap.add_argument("--only", help="substring filter on output name")
    ap.add_argument("--force", action="store_true", help="overwrite files created by this script")
    a = ap.parse_args()
    FORCE = a.force
    if a.what in ("paper", "all"):
        do_paper(a.only)
    if a.what in ("crops", "all"):
        do_crops(a.only)
    if a.what in ("diag", "all"):
        do_diag(a.only)


if __name__ == "__main__":
    sys.exit(main())
