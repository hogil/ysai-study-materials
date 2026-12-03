#!/usr/bin/env python
"""Chapter 03 (Video Models, Week 4) slide zoom crops for textbook v4: figures/03_pNN_crop_a.png ...

Usage: python -P tools/v4_ch03_figs.py
Coordinates are pixel boxes (x0, y0, x1, y1) on the 130-dpi slide render figures/03_pNN.png (made by tools/render_slides.py).
They are normalised by that PNG's size and re-rendered from the PDF at 200 dpi (PyMuPDF clip) so small labels stay legible.
Existing files are kept. Each PNG is shrunk if above ~780 KB.
"""
import io
import os

import fitz
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "Multimodal", "textbook_v4")
FIG = os.path.join(BOOK, "figures")
PDF = os.path.join(ROOT, "Multimodal", "Week4", "video models.pdf")
MAX = 780 * 1024

# page -> {suffix: (x0, y0, x1, y1)} in 130-dpi slide-render pixels
CROPS = {
    3: {"a": (40, 340, 1480, 690)},
    4: {"a": (630, 310, 1480, 780)},
    9: {"a": (270, 400, 1000, 850)},
    10: {"a": (290, 470, 1300, 830), "b": (780, 390, 1400, 470)},
    11: {"a": (750, 330, 1280, 460), "b": (420, 500, 1210, 910)},
    12: {"a": (300, 420, 1230, 890)},
    13: {"a": (300, 380, 1210, 830)},
    35: {"a": (40, 380, 420, 540), "b": (380, 380, 1460, 790)},
    36: {"a": (700, 320, 1300, 870)},
    37: {"a": (300, 440, 670, 940), "b": (850, 510, 1400, 830)},
    38: {"a": (370, 470, 1120, 810)},
    39: {"a": (210, 330, 1310, 725)},
    41: {"a": (0.02, 0.28, 0.56, 0.63), "b": (0.57, 0.24, 0.97, 0.80)},  # fractions (page 41 is a different size)
    45: {"a": (1000, 300, 1470, 640)},
}


def main():
    doc = fitz.open(PDF)
    for pno, boxes in CROPS.items():
        src = Image.open(os.path.join(FIG, f"03_p{pno:02d}.png"))
        W, H = src.size
        page = doc[pno - 1]
        for suf, (x0, y0, x1, y1) in boxes.items():
            out = os.path.join(FIG, f"03_p{pno:02d}_crop_{suf}.png")
            if os.path.exists(out):
                print("skip", os.path.basename(out))
                continue
            if x1 <= 1.0:
                fx0, fy0, fx1, fy1 = x0, y0, x1, y1
            else:
                fx0, fy0, fx1, fy1 = x0 / W, y0 / H, x1 / W, y1 / H
            r = page.rect
            clip = fitz.Rect(r.x0 + fx0 * r.width, r.y0 + fy0 * r.height, r.x0 + fx1 * r.width, r.y0 + fy1 * r.height)
            pix = page.get_pixmap(dpi=200, clip=clip, alpha=False)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            while True:
                buf = io.BytesIO()
                img.save(buf, "PNG", optimize=True)
                if buf.tell() <= MAX or img.width < 500:
                    break
                img = img.resize((int(img.width * 0.85), int(img.height * 0.85)), Image.LANCZOS)
            with open(out, "wb") as f:
                f.write(buf.getvalue())
            print("wrote", os.path.basename(out), f"{img.width}x{img.height}", buf.tell() // 1024, "KB")


if __name__ == "__main__":
    main()
