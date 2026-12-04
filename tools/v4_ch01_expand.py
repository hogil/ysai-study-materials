#!/usr/bin/env python
"""Chapter 01 helper: insert the supplementary explanation blocks (parts/adds_*.txt) into parts/ch01_*.md.

Each block is keyed '@@pNN' (a slide image figures/01_pNN.png) or '@@img:<file>.png' (any other image) and is inserted
right after the first explanatory paragraph that follows that image, so the text sits next to the picture it explains.
Idempotent: a block is skipped when its marker comment '<!--adds:KEY-->' is already present.
Also applies the small caption fixes listed in CAPTION_FIXES (alt texts must not contain ']').
Only touches this chapter's own parts files. Usage: python -P tools/v4_ch01_expand.py
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(os.path.dirname(HERE), "Multimodal", "textbook_v4")
PARTS = os.path.join(BOOK, "parts")

CAPTION_FIXES = [
    ("![p12 신호등: 카메라 -> [code for counting the red pixels] -> red](", "![p12 신호등: 카메라, 빨간 픽셀을 세는 코드 상자, 출력 red](" ),
    ("![p49 Personalization / Customization (Multi-subject): 두 참조 [V1], [V2]를 함께 넣은 네 장면](", "![p49 Personalization / Customization (Multi-subject): 두 참조 V1, V2를 함께 넣은 네 장면]("),
    ("![같은 점수 [2,1,0]에 온도 0.5/1/2를 적용한 확률과 구간 샘플링](", "![같은 점수 2, 1, 0에 온도 0.5, 1, 2를 적용한 확률과 구간 샘플링]("),
    ("![DreamBooth 논문 Fig. 3: 입력 이미지 3~5장과 \"A [V] dog\"로 미세 조정(빨강 잠금: 원래 모델, 노랑: 미세 조정 중인 모델), 재구성 손실과 클래스 보존 손실](", "![DreamBooth 논문 Fig. 3: 입력 이미지 3~5장과 A V dog 프롬프트로 미세 조정(빨강 잠금: 원래 모델, 노랑: 미세 조정 중인 모델), 재구성 손실과 클래스 보존 손실]("),
]


def parse_adds():
    adds = {}
    for p in sorted(glob.glob(os.path.join(PARTS, "adds_*.txt"))):
        key, buf = None, []
        for line in open(p, encoding="utf-8").read().split("\n"):
            m = re.match(r"^@@(\S+)\s*$", line)
            if m:
                if key:
                    adds[key] = "\n".join(buf).strip("\n")
                key, buf = m.group(1), []
            else:
                buf.append(line)
        if key:
            adds[key] = "\n".join(buf).strip("\n")
    return adds


def image_pattern(key):
    if key.startswith("img:"):
        return re.compile(r"^!\[.*\]\(figures/" + re.escape(key[4:]) + r"\)")
    base = re.match(r"(p\d\d)", key).group(1)  # keys like p07b are second blocks for the same slide
    return re.compile(r"^!\[.*\]\(figures/01_" + base + r"\.png\)")


def insert(lines, key, text):
    pat = image_pattern(key)
    for i, line in enumerate(lines):
        if pat.match(line):
            break
    else:
        return False
    j = i + 1
    while j < len(lines):
        # collect one block
        while j < len(lines) and lines[j].strip() == "":
            j += 1
        start = j
        while j < len(lines) and lines[j].strip() != "":
            j += 1
        block = "\n".join(lines[start:j])
        if block and block[0] not in "|!>#" and len(block) >= 120 and not block.startswith("<!--"):
            lines[j:j] = ["", "<!--adds:%s-->" % key, text]
            return True
    return False


def main():
    adds = parse_adds()
    files = sorted(glob.glob(os.path.join(PARTS, "ch01_*.md")))
    done, missing = [], set(adds)
    for f in files:
        s = open(f, encoding="utf-8").read()
        orig = s
        for a, b in CAPTION_FIXES:
            s = s.replace(a, b)
        lines = s.split("\n")
        for key, text in adds.items():
            marker = "<!--adds:%s-->" % key
            if any(marker in open(g, encoding="utf-8").read() for g in files if g != f) or marker in "\n".join(lines):
                missing.discard(key)
                continue
            if insert(lines, key, text):
                done.append(key)
                missing.discard(key)
        s = "\n".join(lines)
        if s != orig:
            open(f, "w", encoding="utf-8").write(s)
    print("inserted:", len(done), done)
    print("not found / not inserted:", sorted(missing))


if __name__ == "__main__":
    main()
