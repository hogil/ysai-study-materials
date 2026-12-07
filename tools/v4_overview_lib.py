# -*- coding: utf-8 -*-
"""Shared helpers for the textbook_v4 chapter-00 tools (overview, glossary/index, verification).

Parses the 13 chapter files (01_*.md ... 13_*.md, ASCII file names only) into headings and glossary entries.
Nothing here writes files.  Use with `python -P` (not -I) and PYTHONIOENCODING=utf-8.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "Multimodal" / "textbook_v4"
CHAPTERS = list(range(1, 15))
WEEK = {1: 2, 2: 3, 3: 4, 4: "4-5", 5: 7, 6: 7, 7: 8, 8: 9, 9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15}


def chapter_path(n):
    c = [p for p in sorted(BOOK.glob(f"{n:02d}_*.md")) if re.match(rf"{n:02d}_[A-Za-z]", p.name)]
    return c[0]


_text_cache = {}


def chapter_lines(n):
    if n not in _text_cache:
        _text_cache[n] = chapter_path(n).read_text(encoding="utf-8").split("\n")
    return _text_cache[n]


class Heading:
    __slots__ = ("ch", "level", "title", "line", "num", "h2", "basic")

    def __init__(self, ch, level, title, line):
        self.ch, self.level, self.title, self.line = ch, level, title, line
        self.num = None   # '5', '5.2', '기초3' or None
        self.h2 = None    # key of enclosing numbered H2 ('5') or the title of an unnumbered H2
        self.basic = None  # '기초3' / 'B3' when inside that subsection of `기초 다지기`

    def __repr__(self):
        return f"H{self.level}[{self.ch:02d}:{self.num or self.h2}] {self.title}"


def headings(n):
    """All headings level 2-5 of chapter n (fenced code skipped), with section keys."""
    out, fence, cur_h2, cur_basic = [], False, None, None
    for i, l in enumerate(chapter_lines(n)):
        if l.startswith("```"):
            fence = not fence
        if fence:
            continue
        m = re.match(r"^(#{2,5}) (.*?)\s*$", l)
        if not m:
            continue
        lv, t = len(m.group(1)), m.group(2)
        h = Heading(n, lv, t, i + 1)
        mm = re.match(r"(\d+)\.\s", t)
        m2 = re.match(r"(\d+(?:\.\d+)+)\.?\s", t)
        mb = re.match(r"(기초|B)\s?(\d+)", t)
        if lv == 2:
            cur_h2 = mm.group(1) if mm else t.split(":")[0].strip()
            cur_basic = None
            h.num = mm.group(1) if mm else None
        elif cur_h2 == "기초 다지기":
            if lv == 3 and mb:
                cur_basic = ("기초" if mb.group(1) == "기초" else "B") + mb.group(2)
                h.num = cur_basic
            elif lv == 3:
                cur_basic = None          # e.g. `기초 2의 보충`, `기초 다지기 핵심 정리`
            h.basic = cur_basic
        elif m2 and m2.group(1).split(".")[0] == cur_h2:
            h.num = m2.group(1)
        h.h2 = cur_h2
        out.append(h)
    return out


_head_cache = {}


def all_headings(n):
    if n not in _head_cache:
        _head_cache[n] = headings(n)
    return _head_cache[n]


def short_title(t, limit=30):
    t = re.sub(r"^(?:기초|B)\s?\d+\.\s*", "", t)
    t = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", t)
    t = re.sub(r"^p\.?\d+(?:[-~,]\s*p?\d+)*\s*[:：]\s*", "", t)
    t = re.sub(r"\s*\((?:슬라이드|p\.?)[^)]*\)\s*$", "", t)
    t = t.replace("`", "")
    if len(t) > limit:
        t = t[:limit].rstrip(" ,:;·") + "…"
    return t


def find_heading(n, key):
    """Resolve a pointer key to a Heading or None.
    key: '5' (H2), '5.2' (H3/H4), '기초3', '~keyword' (first heading containing keyword)."""
    hs = all_headings(n)
    if key.startswith("~"):
        kw = key[1:]
        for h in hs:
            if kw in h.title:
                return h
        return None
    for h in hs:
        if h.num == key:
            return h
    return None


def section_key(h):
    """'5' for a numbered section, else the title of the unnumbered H2."""
    return h.h2


def basic_label(num):
    return "기초 " + num[2:] if num.startswith("기초") else "기초 " + num      # 기초3 -> '기초 3', B3 -> '기초 B3'


def ptr_short(h):
    """Pointer text without chapter prefix for a heading: '§5.2', '§5', '기초 3', or 「title」."""
    if h.h2 == "기초 다지기":
        return basic_label(h.basic) if h.basic else "「기초 다지기」"
    if h.num:
        return f"§{h.num}"
    if h.h2 and h.h2[0].isdigit():
        return f"§{h.h2}"
    return f"「{h.h2}」" if h.h2 else None


def render_ptr(n, key, with_title=False):
    """Markdown text for a pointer; raises KeyError when the heading does not exist."""
    named = {"page": ("한 쪽 요약", "「한 쪽 요약」"), "gloss": ("용어집", "「용어집」"), "sum": ("한 장 요약", "「한 장 요약」"),
             "exam": ("시험 대비 총정리", "「시험 대비 총정리」"), "goal": ("이 장의 목표", "「이 장의 목표와 읽는 법」"),
             "basics": ("기초 다지기", "「기초 다지기」"), "app": ("부록", "「부록: 읽기 안내」"),
             "read": ("더 읽을 거리", "「더 읽을 거리」")}
    if key in named:
        wanted, label = named[key]
        if not any(h.title.startswith(wanted) for h in all_headings(n)):
            raise KeyError(f"{n:02d}:{key}")
        return f"{n}장 {label}"
    h = find_heading(n, key)
    if h is None:
        raise KeyError(f"{n:02d}:{key}")
    base = f"{n}장 {ptr_short(h)}"
    if key.startswith("~") or with_title:
        base += f" 「{short_title(h.title)}」"
    return base


# ---------------------------------------------------------------- glossary parsing
_GL_ROW = re.compile(r"^\|\s*(.+?)\s+\|\s+(.*?)\s*\|\s*$")
_GL_BUL = re.compile(r"^[-*]\s+\*\*(.+?)\*\*\s*[:：]\s*(.*)$")


def glossary(n):
    """List of (term, definition, line) from chapter n's `## 용어집` (tables or bullet lists)."""
    L = chapter_lines(n)
    i = next(k for k, l in enumerate(L) if l.startswith("## 용어집"))
    j = next((k for k in range(i + 1, len(L)) if L[k].startswith("## ")), len(L))
    out, cur = [], None
    for k in range(i + 1, j):
        l = L[k]
        if l.startswith("|"):
            if re.match(r"^\|[\s:|-]+\|\s*$", l):
                continue
            m = _GL_ROW.match(l)
            if not m or m.group(1) in ("용어",):
                continue
            term = m.group(1).replace("**", "").strip()
            out.append([term, m.group(2).strip(), k + 1])
            cur = None
        else:
            m = _GL_BUL.match(l)
            if m:
                out.append([m.group(1).strip(), m.group(2).strip(), k + 1])
                cur = out[-1]
            elif cur is not None and l.strip() and not l.startswith("#") and l.startswith(("  ", "\t")):
                cur[1] += " " + l.strip()   # continuation line of a bullet
    return [tuple(x) for x in out]
