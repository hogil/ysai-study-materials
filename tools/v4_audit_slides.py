#!/usr/bin/env python
"""Audit a textbook_v4 chapter: thin slide explanations, stacked images, thin extra-image walkthroughs.

usage: python -P tools/v4_audit_slides.py <chapter.md> [--thin 1200] [--extra 350]
The chapter number is taken from the file name prefix (09_, 10_, 11_, 12_).
"""
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
IMG = re.compile(r"!\[([^\n]*?)\]\((figures/[^)\s]+\.png)\)")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(zip([a for a in sys.argv[1:] if a.startswith("--")], [None] * 9))
    thin_limit = 1200
    extra_limit = 350
    if "--thin" in sys.argv:
        thin_limit = int(sys.argv[sys.argv.index("--thin") + 1])
        args = [a for a in args if a != str(thin_limit)]
    if "--extra" in sys.argv:
        extra_limit = int(sys.argv[sys.argv.index("--extra") + 1])
        args = [a for a in args if a != str(extra_limit)]
    path = args[0]
    name = path.replace("\\", "/").split("/")[-1]
    prefix = name[:2]
    lines = open(path, encoding="utf-8").read().split("\n")
    slide_re = re.compile(rf"{prefix}_p(\d+)\.png$")

    anchors = []
    all_imgs = []
    for i, line in enumerate(lines):
        for m in IMG.finditer(line):
            all_imgs.append((i, m.group(2)))
            s = slide_re.search(m.group(2))
            if s:
                anchors.append((i, int(s.group(1))))

    def prose_between(a, b):
        total = 0
        for x in range(a + 1, b):
            L = lines[x]
            if IMG.search(L) or L.startswith("|") or L.startswith("---") or re.match(r"^#{1,4} ", L):
                continue
            total += len(re.sub(r"\s+", "", L))
        return total

    thin, rows = [], []
    for k, (i, pg) in enumerate(anchors):
        end = anchors[k + 1][0] if k + 1 < len(anchors) else len(lines)
        for x in range(i + 1, end):
            if re.match(r"^#{1,2} ", lines[x]):
                end = x
                break
        prose = prose_between(i, end)
        rows.append((pg, prose))
        if prose < thin_limit:
            thin.append((pg, prose))

    stacked, thin_extra = [], []
    for k in range(len(all_imgs) - 1):
        a, f = all_imgs[k]
        b, g = all_imgs[k + 1]
        between = prose_between(a, b)
        if between < 80 and a != b:
            stacked.append((f.split("/")[-1], g.split("/")[-1], a + 1))
    for k, (a, f) in enumerate(all_imgs):
        if slide_re.search(f):
            continue
        b = all_imgs[k + 1][0] if k + 1 < len(all_imgs) else len(lines)
        for x in range(a + 1, b):
            if re.match(r"^#{1,4} ", lines[x]):
                b = x
                break
        if prose_between(a, b) < extra_limit:
            thin_extra.append((f.split("/")[-1], a + 1, prose_between(a, b)))

    print(f"{name}: slide groups={len(rows)} avg prose={sum(p for _, p in rows)//max(1, len(rows))} chars")
    print(f"thin slides (<{thin_limit}): {len(thin)} -> " + ", ".join(f"p{p}({c})" for p, c in thin))
    print(f"stacked images (<80 chars between): {len(stacked)} -> " + "; ".join(f"{a}->{b}@{ln}" for a, b, ln in stacked))
    print(f"thin extra images (<{extra_limit} chars after): {len(thin_extra)} -> " + "; ".join(f"{f}@{ln}({c})" for f, ln, c in thin_extra))


if __name__ == "__main__":
    main()
