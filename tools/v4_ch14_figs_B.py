#!/usr/bin/env python
"""Extra figures for textbook v4 chapter 14 (review lecture), part B (slides p26-p42).

Usage:  PYTHONIOENCODING=utf-8 python -P tools/v4_ch14_figs_B.py

Outputs (never overwrites an existing file) go to Multimodal/textbook_v4/figures/:
  14_crop_b_p40_lostline.png  - the bottom of the original audio-video deck slide 8
                                (equation 1 + the full caption paragraph that the review
                                slide p40 cuts off after 'between consecutive frames,').
Needs PyMuPDF and Pillow.  Original deck: Multimodal/Week10/멀티모달및비디오 08 audio-video.pdf
"""
import io
import os

import fitz
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Multimodal", "textbook_v4", "figures")
DECK09 = os.path.join(ROOT, "Multimodal", "Week10", "멀티모달및비디오 08 audio-video.pdf")
MAX_BYTES = 780 * 1024


def save(img, name):
    path = os.path.join(OUT, name)
    if os.path.exists(path):
        print("skip (exists)", name)
        return
    img = img.convert("RGB")
    scale = 1.0
    while True:
        im = img if scale == 1.0 else img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        if buf.tell() <= MAX_BYTES or scale < 0.4:
            break
        scale *= 0.85
    with open(path, "wb") as f:
        f.write(buf.getvalue())
    print("saved", name, buf.tell() // 1024, "KB")


def render(pdf, page_no, dpi=200):
    doc = fitz.open(pdf)
    pix = doc[page_no - 1].get_pixmap(dpi=dpi)
    return Image.open(io.BytesIO(pix.tobytes("png")))


def crop_frac(img, x0, y0, x1, y1):
    w, h = img.size
    return img.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))


def main():
    page = render(DECK09, 8)
    # equation (1) with its original/motion braces and the full paragraph below it
    save(crop_frac(page, 0.03, 0.56, 0.87, 0.85), "14_crop_b_p40_lostline.png")


if __name__ == "__main__":
    main()
