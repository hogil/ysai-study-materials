#!/usr/bin/env python3
"""Compare old/new part file: numeric tokens, backtick spans, image lines, heading lines, tags must match.
Usage: python -P tools/v4_easy_check.py OLD NEW [--dedupe]
--dedupe: numbers/backticks/boxes (🌱🔤🧒) may lose repeated occurrences, but every distinct value must still appear;
images, headings and the other tags (슬라이드/논문/강의/일/추정/확인 불가/🎓) must stay identical."""
import re
import sys
from collections import Counter

TAGS = ["(슬라이드)", "(논문)", "(강의)", "(일", "(추정)", "확인 불가", "> 🎓", "> 🌱", "> 🔤", "> 🧒"]


def load(p):
    return open(p, encoding="utf-8").read()


def feats(t):
    lines = t.split("\n")
    return {
        "numbers": Counter(re.findall(r"\d+(?:\.\d+)?", t)),
        "backticks": Counter(re.findall(r"`[^`\n]*`", t)),
        "images": Counter(l for l in lines if l.startswith("![")),
        "headings": Counter(l for l in lines if re.match(r"#{1,6} ", l)),
        "tags": Counter({k: t.count(k) for k in TAGS}),
    }


def main():
    old, new = load(sys.argv[1]), load(sys.argv[2])
    dedupe = "--dedupe" in sys.argv
    fo, fn = feats(old), feats(new)
    bad = 0
    for k in fo:
        if dedupe and k in ("numbers", "backticks"):
            miss = set(fo[k]) - set(fn[k])
            extra = set(fn[k]) - set(fo[k])
            if miss or extra:
                bad += 1
                print(f"[DIFF] {k}: values lost={sorted(miss)[:20]} added={sorted(extra)[:20]}")
            else:
                print(f"[OK] {k}: all {len(fo[k])} distinct values kept ({sum(fo[k].values())} -> {sum(fn[k].values())} occurrences)")
            continue
        if dedupe and k == "tags":
            soft = {"> 🌱", "> 🔤", "> 🧒"}
            d1 = Counter({a: v for a, v in (fo[k] - fn[k]).items() if a not in soft})
            d2 = Counter({a: v for a, v in (fn[k] - fo[k]).items() if a not in soft})
        else:
            d1, d2 = fo[k] - fn[k], fn[k] - fo[k]
        if d1 or d2:
            bad += 1
            print(f"[DIFF] {k}: removed={dict(d1)} added={dict(d2)}")
        else:
            print(f"[OK] {k}: {sum(fo[k].values())} items identical")
    print("RESULT:", "FAIL" if bad else "PASS")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
