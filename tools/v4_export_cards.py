#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""textbook_v4 chapters 01-13 -> flashcard CSVs (self-check / exam-style Q&A blocks).

Usage:  python -P tools/v4_export_cards.py [--out <dir>] [--src <dir>] [--sample N] [--seed S]

Reads  <src>/NN_*.md (ASCII-named assembled chapters only; *_슬라이드별_새교재.md are ignored; never modified).
Writes <out>/cards_all.csv, <out>/cards_NN_<name>.csv per chapter (UTF-8 with BOM, columns:
front, back, chapter, section, source heading) and <out>/unsplit_report.txt. README.md is hand-written, not touched.
Default out: <src>/cards.  Re-runnable (files are overwritten).

Recognised Q&A blocks (label = heading or a bold-only line):
  스스로 점검 / 자기 점검 / 종합 스스로 점검 / 자주 묻는 질문 / 종합 확인 문제 / 예상 질문과 모범 답안 /
  서술형 ... (연습, 예상 질문, 문제, 문항) / 짧은 서술 문항 / 계산 문제·연습 / 개념 구분 문제 / O/X 문제
Recognised item shapes:
  `1. Q. ... A. ...`  `1. **Q.** ... **A.** ...`  `1. **question?** answer`  `**Q1. question**` + answer lines
  `**Q1. (tag)** question` + `**모범 답안.** ...`  `**문제 1.** ... **답.** ...`  `**Q1.** ...` + `> 답: ...`
  `1. question? answer`  `1. question. 답: answer`  `1. statement. **O**/**X** (why)`  and 2-3 column tables
  (문제|풀이|답, 헷갈리는 쌍|구분).
"""
import argparse, csv, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DEFAULT = ROOT / "Multimodal" / "textbook_v4"

# ---- which blocks are Q&A blocks -------------------------------------------------------------------------------------
KEEP = re.compile(r"스스로 점검|자기 점검|자주 묻는 질문|종합 확인 문제|예상 질문과 모범 답안|예상 문제와 모범 답안|"
                  r"서술형.*(연습|예상|문제|문항)|서술형으로 연습|짧은 서술|비교 질문 \(서술형")
KEEP_END = re.compile(r"(계산 (문제|연습)|개념 구분 문제|O/X 문제)(와 (풀이|해답)| \(.*\))?$")
SKIP = re.compile(r"한눈 비교|예상 문제 유형|질문 응답 요약|시험·퀴즈")
HEAD = re.compile(r"^(#{2,6})\s+(.*?)\s*#*\s*$")
LABEL = re.compile(r"^\*\*([^*]*(?:스스로 점검|자기 점검)[^*]*)\*\*\s*$")
HR = re.compile(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")

START_Q = re.compile(r"^(\*\*\s*(Q\s*\d+|문제\s*\d+|질문\s*\d+|\d+\s*\.)|Q\d+\s*[.)])")
START_NUM = re.compile(r"^(\d+)[.)]\s+")
START_BUL = re.compile(r"^[-*]\s+")
ITEMLIKE = re.compile(r"^(\d+[.)]\s|[-*]\s|\*\*\s*(Q|문제|질문|\d)|Q\d|>\s*\*{0,2}(답|A\.)|\s|\|)")

ANS_LINE = re.compile(r"^\s*>?\s*\*{0,2}(모범 답안 요지|모범 답안 요점|모범 답안|해답|정답|풀이|답안|답|요지|요점|뼈대)\*{0,2}\s*[.:]\*{0,2}\s*", re.M)
ANS_INLINE = re.compile(r"(?<=[?.)다요음임함라오\]\s])\s+\*{0,2}(모범 답안 요지|모범 답안|해답|정답|답|요지|요점|뼈대)\*{0,2}\s*[.:]\*{0,2}\s+")
QPREFIX = re.compile(r"^\s*(?:Q|문제|질문)?\s*\d*\s*[.:)]\s*(?:\([^)]{0,40}\)\s*)?")
OXTAIL = re.compile(r"^(.*?)\s*\*\*([OX])\*\*\s*(.*)$", re.S)

_PROT = re.compile(r"(`[^`\n]+`|\$\$.+?\$\$|\$(?=\S)[^$\n]+?(?<=\S)\$)", re.S)


def clean(t: str) -> str:
    """plain text: drop images, links->text, emphasis/backticks/html tags; keep $formulas$; tidy whitespace."""
    keep = []

    def hide(m):
        keep.append(m.group(0))
        return "\x00%d\x00" % (len(keep) - 1)

    t = _PROT.sub(hide, t)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</?(?:strong|em|b|i|span|u|sub|sup|mark)(?=[\s/>])[^>]*>", "", t, flags=re.I)
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t, flags=re.S)
    t = re.sub(r"__(.+?)__", r"\1", t, flags=re.S)
    t = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"\1", t)
    t = t.replace("**", "").replace("`", "")
    t = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))].strip("`") if keep[int(m.group(1))][0] == "`" else keep[int(m.group(1))], t)
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in t.split("\n")]
    t = "\n".join(lines)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def strip_answer_lead(a: str) -> str:
    a = a.strip()
    a = re.sub(r"^(->|=>|→|:)\s*", "", a)
    a = re.sub(r"^\*{0,2}(모범 답안 요지|모범 답안|정답|해답|답)\*{0,2}\s*[.:]\*{0,2}\s*", "", a)
    return a.strip()


def clean_q(q: str) -> str:
    q = QPREFIX.sub("", q, count=1) if re.match(r"^\s*(Q|문제|질문)?\s*\d*\s*[.:)]", q) and re.match(r"^\s*(Q|문제|질문)\s*\d*\s*[.:)]|^\s*\d+\s*[.:)]", q) else q
    q = re.sub(r"\s*\((필자 (예상|작성|추정)|일: 필자 (예상|작성))\)\s*$", "", q.strip())
    return q.strip()


# ---- item splitting --------------------------------------------------------------------------------------------------
def split_item(raw: str, ox: bool = False):
    """raw: item text (list marker removed, '> ' prefixes removed). Returns (q, a) or None."""
    s = raw.strip()
    plain = clean(s)

    # O/X statement
    m = OXTAIL.match(s) if ox else None
    if m and m.group(1).strip():
        tail = clean(m.group(3))
        return "[O/X] " + clean_q(clean(m.group(1))), re.sub(r"\s+([.,;)])", r"\1", m.group(2) + " " + tail).strip()

    # `Q. ... A. ...` (bold or not)
    if re.match(r"^Q\s*\d*\s*[.:)]", plain):
        m = re.match(r"^Q\s*\d*\s*[.:)]\s*(?:\([^)]{0,40}\)\s*)?(.*?)\s+A\s*\d*\s*[.:]\s*(.*)$", plain, re.S)
        if m and m.group(1).strip() and m.group(2).strip():
            return m.group(1).strip(), m.group(2).strip()

    # bold question first: **Q1. question?** answer   /   **Q1. (tag)** question \n **모범 답안.** ...
    mb = re.match(r"^\*\*(.+?)\*\*[ \t]*(.*)$", s, re.S)
    if mb and (mb.group(2).strip() or ANS_LINE.search(mb.group(1))):
        qb = clean_q(clean(mb.group(1)))
        rest = mb.group(2)
        if len(qb) >= 6 and not re.fullmatch(r"[\W\d]*", qb):
            a = strip_answer_lead(clean(rest))
            if a:
                return qb, a
        else:  # bold span is only a label ("Q1." / "Q1. (정의, 필자 예상)"): question follows it
            sub = split_by_marker(clean(rest))
            if sub:
                return sub
            sub = split_by_qmark(clean(rest))
            if sub:
                return sub

    # marker split (모범 답안: / 답: / 뼈대: ...)
    sub = split_by_marker(plain)
    if sub:
        return sub
    return split_by_qmark(plain)


def split_by_marker(t: str):
    t = t.strip()
    m = None
    for mm in ANS_LINE.finditer(t):
        if mm.start() > 0 or mm.end() < len(t):
            m = mm
            if mm.start() > 0:
                break
    cut = None
    if m and m.start() > 0:
        cut = (m.start(), m.end())
    else:
        m2 = ANS_INLINE.search(t)
        if m2:
            cut = (m2.start(), m2.end())
        elif m and m.start() == 0:
            return None
    if not cut:
        return None
    q, a = t[:cut[0]], t[cut[1]:]
    q, a = clean_q(q.strip()), a.strip()
    if q and a:
        return q, a
    return None


def split_by_qmark(t: str):
    t = t.strip()
    m = re.search(r"\?\)?(?:\s+|\s*(?:->|→)\s*|\n)(?=\S)", t)
    if not m:
        return None
    q = t[:m.start()] + "?"
    if t[m.start():m.end()].startswith("?)"):
        q = t[:m.start()] + "?)"
    a = strip_answer_lead(t[m.end():])
    q = clean_q(q)
    if len(q) >= 4 and a:
        return q, a
    return None


# ---- tables ----------------------------------------------------------------------------------------------------------
def split_row(line: str):
    line = line.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def table_cards(lines):
    """lines: consecutive table lines. returns list of (q, a) or None when it is not a Q&A table."""
    if len(lines) < 3:
        return None
    head = split_row(lines[0])
    h0 = head[0]
    out = []
    if re.search(r"문제|질문", h0):
        for l in lines[2:]:
            c = split_row(l)
            if len(c) < 2:
                continue
            q = re.sub(r"^\d+[.)]\s*", "", clean(c[0]))
            a = "\n".join(f"{h}: {clean(v)}" if len(c) > 2 else clean(v) for h, v in zip(head[1:], c[1:]) if clean(v))
            if q and a:
                out.append((q, a))
        return out
    if re.search(r"헷갈리는|구분", h0):
        for l in lines[2:]:
            c = split_row(l)
            if len(c) < 2:
                continue
            out.append((f"다음 쌍은 어떻게 구분하는가? {clean(c[0])}", "\n".join(clean(v) for v in c[1:] if clean(v))))
        return out
    return None


# ---- block extraction ------------------------------------------------------------------------------------------------
def parse_chapter(path: Path):
    lines = path.read_text(encoding="utf-8").split("\n")
    title = path.stem
    for l in lines:
        if l.startswith("# "):
            title = l[2:].strip()
            break
    chapter = f"{path.stem[:2]} {title}"
    n = len(lines)
    # heading map (outside fences)
    heads, fenced = [], False
    for i, l in enumerate(lines):
        if FENCE.match(l):
            fenced = not fenced
        if fenced:
            continue
        m = HEAD.match(l)
        if m:
            heads.append((i, len(m.group(1)), m.group(2)))

    def ctx(i):
        sec, sub = "", ""
        for hi, lv, tx in heads:
            if hi >= i:
                break
            if lv == 2:
                sec, sub = tx, ""
            elif lv >= 3:
                sub = tx
        return sec, sub

    blocks, consumed = [], -1
    fenced = False
    i = 0
    while i < n:
        l = lines[i]
        if FENCE.match(l):
            fenced = not fenced
        if fenced or i <= consumed:
            i += 1
            continue
        hm = HEAD.match(l)
        lm = LABEL.match(l.strip())
        kind = None
        if hm and (KEEP.search(hm.group(2)) or KEEP_END.search(hm.group(2))) and not SKIP.search(hm.group(2)):
            kind, level, label = "head", len(hm.group(1)), hm.group(2)
        elif lm:
            kind, level, label = "label", 9, lm.group(1)
        if kind:
            j = i + 1
            fz = False
            while j < n:
                lj = lines[j]
                if FENCE.match(lj):
                    fz = not fz
                if not fz:
                    h2 = HEAD.match(lj)
                    if h2 and len(h2.group(1)) <= (level if kind == "head" else 6):
                        break
                    if HR.match(lj):
                        break
                    if kind == "label" and LABEL.match(lj.strip()):
                        break
                j += 1
            blocks.append((i, j, kind, label))
            consumed = j - 1
            i = j
            continue
        i += 1

    cards, unsplit, nblocks = [], [], 0
    for (s, e, kind, label) in blocks:
        body = lines[s + 1:e]
        sec, sub = ctx(s)
        if kind == "label":
            src = f"{sub} > {label}" if sub else label
        else:
            src = label
        got = parse_block(body, s + 2, kind, label)
        if got is None:
            continue
        nblocks += 1
        for q, a, ln, ok in got:
            if ok:
                cards.append(dict(front=q, back=a, chapter=chapter, section=sec, source=src, line=ln))
            else:
                unsplit.append(dict(text=q, chapter=chapter, source=src, line=ln))
    return chapter, cards, unsplit, nblocks


def parse_block(body, first_line, kind, label):
    """returns list of (q, a, line, ok) or None if the block has no items."""
    # strip leading '> ' from blockquote lines inside answers is done per item; detect starts on raw lines
    starts_q = [k for k, l in enumerate(body) if START_Q.match(l)]
    starts_n = [k for k, l in enumerate(body) if START_NUM.match(l)]
    starts_b = [k for k, l in enumerate(body) if START_BUL.match(l) and not re.match(r"^[-*]{3,}", l)]
    if starts_q:
        starts, style = starts_q, "q"
    elif starts_n:
        starts, style = starts_n, "n"
    elif starts_b:
        starts, style = starts_b, "b"
    else:
        starts, style = [], ""
    results = []
    # tables inside the block
    k = 0
    tables = []
    while k < len(body):
        if body[k].lstrip().startswith("|"):
            t0 = k
            while k < len(body) and body[k].lstrip().startswith("|"):
                k += 1
            tables.append((t0, k))
        else:
            k += 1
    for (t0, t1) in tables:
        tc = table_cards(body[t0:t1])
        if tc:
            for q, a in tc:
                results.append((q, a, first_line + t0, True))
    if not starts:
        return results or None
    starts = [x for x in starts if not body[x].lstrip().startswith("|")]
    # list-style blocks stop at the first non-item prose paragraph (keeps trailing commentary out of the last answer)
    end_limit = len(body)
    if style in ("n", "b"):
        for k in range(starts[0], len(body)):
            if body[k].strip() == "":
                nxt = next((x for x in range(k + 1, len(body)) if body[x].strip()), None)
                if nxt is not None and not ITEMLIKE.match(body[nxt]) :
                    end_limit = k
                    break
    bounds = [x for x in starts if x < end_limit] + [end_limit]
    for idx in range(len(bounds) - 1):
        a0, a1 = bounds[idx], bounds[idx + 1]
        item = body[a0:a1]
        # drop a trailing table (handled separately) and blank tail
        cut = next((x for x, l in enumerate(item) if l.lstrip().startswith("|")), None)
        if cut is not None:
            item = item[:cut]
        txt = "\n".join(re.sub(r"^\s*>\s?", "", l) for l in item).strip()
        if style in ("n", "b"):
            txt = re.sub(r"^(\d+[.)]|[-*])\s+", "", txt, count=1)
        pair = split_item(txt, 'O/X' in label)
        if pair and pair[0] and pair[1]:
            results.append((pair[0], pair[1], first_line + a0, True))
        else:
            results.append((clean(txt)[:160].replace("\n", " "), "", first_line + a0, False))
    return results or None


# ---- main ------------------------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", type=Path, default=SRC_DEFAULT)
    ap.add_argument("--out", type=Path, default=None, help="output dir (default <src>/cards)")
    ap.add_argument("--sample", type=int, default=0, help="print N random cards with source line numbers for spot checks")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    out = a.out or a.src / "cards"
    out.mkdir(parents=True, exist_ok=True)
    chapters = sorted(p for p in a.src.glob("[0-1][0-9]_*.md") if re.match(r"\d\d_[A-Za-z]", p.name))
    allcards, report, stats = [], [], []
    cols = ["front", "back", "chapter", "section", "source heading"]
    for p in chapters:
        chapter, cards, unsplit, nb = parse_chapter(p)
        seen, uniq = set(), []
        for c in cards:
            key = (c["front"], c["back"])
            if key in seen:
                continue
            seen.add(key)
            c["file"] = p.name
            uniq.append(c)
        with open(out / f"cards_{p.stem}.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
            w.writerow(cols)
            for c in uniq:
                w.writerow([c["front"], c["back"], c["chapter"], c["section"], c["source"]])
        allcards += uniq
        stats.append((p.stem, nb, len(uniq), len(cards) - len(uniq), len(unsplit)))
        for u in unsplit:
            report.append(f"{p.name}:{u['line']} [{u['source']}] {u['text']}")
        print(f"{p.stem:24s} blocks={nb:3d} cards={len(uniq):4d} dup_removed={len(cards) - len(uniq):2d} unsplit={len(unsplit)}")
    with open(out / "cards_all.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        w.writerow(cols)
        for c in allcards:
            w.writerow([c["front"], c["back"], c["chapter"], c["section"], c["source"]])
    (out / "unsplit_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"TOTAL cards={len(allcards)} unsplit_items={len(report)} -> {out}")
    if report:
        print("unsplit examples:")
        for r in report[:12]:
            print("  ", r[:200])
    if a.sample:
        rnd = random.Random(a.seed)
        for c in rnd.sample(allcards, min(a.sample, len(allcards))):
            print(f"\n--- {c['file']}:{c['line']} | {c['source']}\nQ: {c['front']}\nA: {c['back'][:400]}")


if __name__ == "__main__":
    main()
