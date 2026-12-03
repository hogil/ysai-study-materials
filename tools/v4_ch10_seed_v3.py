#!/usr/bin/env python
"""Seed the lecture-section part files of textbook v4 ch.10 from the verified v3 text (read-only on v3).

Usage: python -P tools/v4_ch10_seed_v3.py
Writes NEW files Multimodal/textbook_v4/parts/ch10_NN_*.md only if they do not exist yet (never overwrites).
Mechanical transforms applied to the v3 lines:
  1. v3 refresher references (0.6.x절) -> v4 foundation sections (기초 N절)
  2. lecture quotes longer than ~180 chars are shortened to their first sentence(s) (spec: short callouts only)
  3. paragraphs that start with '**강의에서 교수가 한 말**' become '> 🎓 강의 메모:' block quotes
All additions (new figures, design-choice analysis, tensor walk-throughs) are written by hand afterwards.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V3 = os.path.join(ROOT, "Multimodal", "textbook_v3", "10_vlm.md")
PARTS = os.path.join(ROOT, "Multimodal", "textbook_v4", "parts")

RANGES = [  # (file, first_line, last_line) 1-based inclusive
    ("ch10_05_sec1_2.md", 224, 691),
    ("ch10_06_sec3a.md", 694, 947),
    ("ch10_07_sec3b.md", 948, 1104),
    ("ch10_08_sec3c.md", 1105, 1220),
    ("ch10_09_sec4.md", 1223, 1452),
    ("ch10_10_sec5.md", 1455, 1791),
    ("ch10_11_sec6.md", 1794, 2109),
    ("ch10_12_sec7.md", 2112, 2197),
]

REFS = [
    ("0.6.1절", "기초 4절"), ("0.6.2절", "기초 5절"), ("0.6.3절", "기초 5절"), ("0.6.4절", "기초 3절"),
    ("0.6.5절", "기초 3절"), ("0.6.6절", "기초 3절"), ("0.6.7절", "6절 서두"), ("0.6.8절", "6.1절"),
    ("0.6.9절", "4.1절"),
]


def shorten_quote(m):
    q = m.group(1)
    if len(q) <= 180:
        return m.group(0)
    cut = -1
    for mm in re.finditer(r"[.?!]\s|요\.\s|다\.\s|죠\.\s", q):
        if 80 <= mm.end() <= 170:
            cut = mm.end()
    if cut < 0:
        cut = q.rfind(" ", 0, 150)
    return '"' + q[:cut].rstrip() + ' ..."'


def convert(lines):
    txt = "\n".join(lines)
    for a, b in REFS:
        txt = txt.replace(a, b)
    txt = re.sub(r'"([^"\n]{181,})"', shorten_quote, txt)
    paras = txt.split("\n\n")
    out = []
    for p in paras:
        if p.startswith("**강의에서 교수가 한 말**"):
            body = p.replace("**강의에서 교수가 한 말**", "🎓 강의 메모", 1)
            body = "\n".join("> " + ln if ln.strip() else ">" for ln in body.split("\n"))
            out.append(body)
        else:
            out.append(p)
    return "\n\n".join(out).strip() + "\n"


def main():
    v3 = open(V3, encoding="utf-8").read().split("\n")
    for name, a, b in RANGES:
        path = os.path.join(PARTS, name)
        if os.path.exists(path):
            print("exists, skip", name)
            continue
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(convert(v3[a - 1:b]))
        print("wrote", name, os.path.getsize(path) // 1024, "KB")


if __name__ == "__main__":
    sys.exit(main())
