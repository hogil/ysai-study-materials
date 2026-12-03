#!/usr/bin/env python
"""Assemble Multimodal/textbook_v4/09_audio_video.md from parts/ch09_*.md.

A part file may contain lines like `<<V3 168-179>>`, which are replaced by those
(1-indexed, inclusive) lines of the previous-edition chapter (read-only), after the
fixed clean-ups below (transcript timestamps removed, section cross references remapped,
a few statements that the papers have since resolved replaced).

Usage: python -I tools/v4_ch09_build.py
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V4 = os.path.join(ROOT, "Multimodal", "textbook_v4")
V3 = os.path.join(ROOT, "Multimodal", "textbook_v3", "09_audio_video.md")
OUT = os.path.join(V4, "09_audio_video.md")

TS = re.compile(r"\s?\[\d{1,2}:\d{2}(?::\d{2})?(?:\s*[-~]\s*\d{1,2}:\d{2}(?::\d{2})?)?\]")
XREF = {
    "0.6.1": "기초 4", "0.6.2": "기초 5", "0.6.3": "기초 5", "0.6.4": "기초 7", "0.6.5": "기초 8",
    "0.6.6": "기초 1-3", "0.6.7": "기초 9", "0.6.8": "기초 6",
}
# exact replacements of v3 statements resolved by reading the papers (old, new)
EXACT = [
    ("(이전 판에서 \"FC는 불명\"이라 적었던 부분은 논문 확인으로 해결되었다.)", ""),
    (" 이전에는 이 숫자를 \"표의 합이 300이므로 선호 투표 수일 가능성이 높다(추정)\"고만 적었는데 논문에서 확인되었다.", ""),
]


def clean(text):
    text = TS.sub("", text)
    for k, v in XREF.items():
        text = text.replace(k + "절", v)
        text = text.replace(k, v)
    for old, new in EXACT:
        text = text.replace(old, new)
    return text


def main():
    with open(V3, encoding="utf-8") as f:
        v3 = f.read().split("\n")
    parts = sorted(glob.glob(os.path.join(V4, "parts", "ch09_[0-9]*.md")))
    out = []
    for p in parts:
        with open(p, encoding="utf-8") as f:
            for line in f.read().split("\n"):
                m = re.fullmatch(r"<<V3 (\d+)-(\d+)>>", line.strip())
                if m:
                    a, b = int(m.group(1)), int(m.group(2))
                    out.append(clean("\n".join(v3[a - 1 : b])))
                else:
                    out.append(line)
    text = "\n".join(out)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", OUT, len(text.encode("utf-8")) // 1024, "KB,", len(parts), "parts")


if __name__ == "__main__":
    sys.exit(main())
