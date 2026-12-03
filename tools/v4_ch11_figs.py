#!/usr/bin/env python
"""Chapter 11 (VLA, Week 12) textbook v4: slide crops + paper figure extraction.

Usage:  python -I -X utf8 tools/v4_ch11_figs.py [--out Multimodal/textbook_v4/figures] [--pdfs <cache dir>]
  1. (prerequisite, run once) python tools/render_slides.py "Multimodal/Week12/멀티모달및비디오 vla.pdf" <out> 11
  2. this script: 200-dpi slide crops (11_pNN_crop_*.png) and paper figures (11_paper_*.png).
Papers are downloaded from arxiv.org/pdf/<id> into the cache dir if absent. Existing files are never overwritten.
Diagrams (11_diag_*.png) come from tools/v4_ch11_diags_*.py (run by tools/v4_ch11_diags.py).
"""
import argparse, os, sys, tempfile, urllib.request
import fitz
fitz.TOOLS.mupdf_display_errors(False)

SLIDES = "Multimodal/Week12/멀티모달및비디오 vla.pdf"
PX = 1300 / 720.0   # 130-dpi render px per PDF point (slide = 720 x 405 pt)

# (page, name, box in 130-dpi render pixels x0,y0,x1,y1)
SLIDE_CROPS = [
    (4,  "a", (110, 330, 1200, 700)),   # common VLM template
    (5,  "a", (200, 100, 1100, 700)),   # VLM block diagram
    (12, "a", (240, 125, 1110, 590)),   # OpenVLA internals
    (13, "a", (270, 100, 1030, 470)),   # pi0 VLM + expert
    (13, "b", (1040, 200, 1285, 520)),  # pi0 robots on the right
    (13, "c", (30, 200, 265, 490)),     # pi0 data sources on the left
    (16, "a", (270, 230, 1030, 520)),   # prefix KV cache arrow
    (19, "a", (60, 230, 1100, 570)),    # WAM joint generation
    (20, "a", (30, 220, 1130, 580)),    # WAM IDM
    (21, "a", (30, 170, 1230, 640)),    # LingBot-VA
    (28, "a", (700, 160, 1240, 580)),   # Fast-WAM inference
    (29, "a", (680, 180, 890, 590)),    # Fast-WAM mask matrices
    (29, "b", (60, 180, 650, 600)),     # Fast-WAM architecture
    (31, "a", (100, 220, 1130, 620)),   # LIBERO table
    (34, "a", (170, 250, 1100, 560)),   # RoboTwin table
    (35, "a", (60, 90, 1240, 560)),     # ImageWAM
    (36, "a", (30, 230, 790, 600)),     # ImageWAM table
    (36, "b", (850, 70, 1225, 700)),    # ImageWAM bars
]

# paper figures: (arxiv id, page, caption start, output short name, optional clip override (x0,y0,x1,y1) in pt)
PAPER_FIGS = [
    ("2307.15818", 2, "Figure 1 |", "rt2_fig1", None),
    ("2406.09246", 4, "Figure 2:", "openvla_fig2", None),
    ("2406.09246", 7, "Figure 3:", "openvla_fig3", None),
    ("2410.24164", 4, "Fig. 3:", "pi0_fig3", None),
    ("2410.24164", 8, "Fig. 7:", "pi0_fig7", (25, 78, 295, 202)),
    ("2501.09747", 5, "Fig. 4:", "fast_fig4", None),
    ("2603.16666", 2, "Figure 1:", "fastwam_fig1", None),
    ("2603.16666", 5, "Figure 2:", "fastwam_fig2", None),
    ("2603.16666", 9, "Figure 4:", "fastwam_fig4", None),
    ("2601.21998", 4, "Figure 2.", "lingbot_fig2", None),
    ("2601.21998", 7, "Figure 3.", "lingbot_fig3", None),
    ("2601.21998", 9, "Figure 4.", "lingbot_fig4", None),
    ("2606.19531", 2, "Figure 1 Previous", "imagewam_fig1", None),
    ("2606.19531", 4, "Figure 2 ImageWAM", "imagewam_fig2", None),
    ("2303.04137", 5, "Figure 3. Multimodal", "dp_fig3", (38, 20, 300, 136)),
    ("2303.04137", 3, "Figure 2. Diffusion", "dp_fig2", None),
    ("2304.13705", 3, "Fig. 3: Left", "act_fig3", (27, 40, 606, 192)),
    ("2310.08864", 1, "Fig. 1:", "oxe_fig1", None),
    ("2405.12213", 3, "Fig. 2:", "octo_fig2", None),
]


def figure_region(page, cap_y0):
    rects = []
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.y1 <= cap_y0 + 1:
            rects.append(r)
    for im in page.get_image_info():
        r = fitz.Rect(im["bbox"])
        if r.y1 <= cap_y0 + 1:
            rects.append(r)
    rects = [r for r in rects if r.width < page.rect.width * 0.99 or r.height < page.rect.height * 0.9]
    if not rects:
        return None
    rects.sort(key=lambda r: -r.y1)
    cur = fitz.Rect(rects[0])
    for r in rects[1:]:
        if r.y1 >= cur.y0 - 25:
            cur |= r
    return cur


def save_png(pix, path, max_kb=780):
    data = pix.tobytes("png")
    if len(data) > max_kb * 1024:
        # re-render lower: caller passes a callable instead; fallback shrink
        pix = fitz.Pixmap(pix, 0) if pix.alpha else pix
    with open(path, "wb") as f:
        f.write(data)
    return len(data) // 1024


def get_pdf(pid, cache):
    path = os.path.join(cache, pid + ".pdf")
    if not os.path.exists(path):
        os.makedirs(cache, exist_ok=True)
        urllib.request.urlretrieve("https://arxiv.org/pdf/" + pid, path)
    return path


def render_clip(page, clip, path, dpi=200, max_kb=780):
    if os.path.exists(path):
        print("skip (exists)", path); return
    while True:
        pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
        data = pix.tobytes("png")
        if len(data) <= max_kb * 1024 or dpi <= 60:
            break
        dpi = int(dpi * 0.85)
    with open(path, "wb") as f:
        f.write(data)
    print(f"{os.path.basename(path)} dpi={dpi} {len(data)//1024} KB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="Multimodal/textbook_v4/figures")
    ap.add_argument("--pdfs", default=os.path.join(tempfile.gettempdir(), "v4_ch11_pdfs"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    doc = fitz.open(SLIDES)
    for pg, nm, (x0, y0, x1, y1) in SLIDE_CROPS:
        clip = fitz.Rect(x0 / PX, y0 / PX, x1 / PX, y1 / PX)
        render_clip(doc[pg - 1], clip, os.path.join(a.out, f"11_p{pg:02d}_crop_{nm}.png"))
    for pid, pg, cap, name, ov in PAPER_FIGS:
        d = fitz.open(get_pdf(pid, a.pdfs))
        p = d[pg - 1]
        hits = p.search_for(cap)
        if not hits:
            print("caption not found", pid, cap); continue
        capr = hits[0]
        if ov:
            clip = fitz.Rect(*ov)
        else:
            rg = figure_region(p, capr.y0)
            if rg is None:
                print("no figure region", pid, cap); continue
            clip = fitz.Rect(max(0, rg.x0 - 6), max(0, rg.y0 - 6), min(p.rect.width, rg.x1 + 6), capr.y0 - 2)
        render_clip(p, clip, os.path.join(a.out, f"11_paper_{name}.png"), dpi=170)


if __name__ == "__main__":
    sys.exit(main())
