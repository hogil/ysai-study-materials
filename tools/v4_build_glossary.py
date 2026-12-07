#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build textbook_v4/00_통합_용어집_색인.md : merged glossary of chapters 01-14 + concept index.

Usage:  python -P tools/v4_build_glossary.py [--out PATH] [--index-size N] [--report FILE] [--sample N --seed S]

1. parses every chapter's `## 용어집` (tables or bullet lists)           [tools/v4_overview_lib.py]
2. folds variants: same normalised key (case / spaces / hyphens / trailing parenthesis / translation variants via the
   small SYN and FORCE tables below); compound entries ("A / B") whose parts all exist elsewhere are attached to them
3. keeps ONE definition per term: the one from the chapter that introduces it, unless a later one is far longer;
   `→ N장` lists every chapter that defines (bold) or uses (>= 3 mentions) the term
4. writes a Korean (가나다) group and an English/symbol (A-Z) group, then the index `개념 -> 장/절`
   for the most important concepts (>= 2 glossaries, or headings in >= 2 chapters)
Never modifies chapter files.  Run with `python -P` and PYTHONIOENCODING=utf-8.
"""
import argparse, random, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v4_overview_lib as L


def clean(s):
    s = re.sub(r"`[^`]*`", "", s)            # inline formula pieces
    s = re.sub(r"\$[^$]*\$", "", s)
    s = s.replace("**", "").replace("\\|", "|")
    return re.sub(r"\s+", " ", s).strip()


def disp(t):
    return re.sub(r"\s+", " ", t.replace("**", "")).strip()


def nk(s):
    return re.sub(r"[^0-9a-z가-힣α-ωΑ-Ω]", "", clean(s).lower())


def split_parens(term):
    """-> (text outside top-level parentheses, [(content, is_last)])"""
    base, par, depth, cur = [], [], 0, []
    for ch in term:
        if ch == "(":
            if depth == 0:
                cur = []
            else:
                cur.append(ch)
            depth += 1
        elif ch == ")":
            depth = max(depth - 1, 0)
            if depth == 0:
                par.append(["".join(cur), len("".join(base))])
            else:
                cur.append(ch)
        elif depth > 0:
            cur.append(ch)
        else:
            base.append(ch)
    b = "".join(base)
    out = []
    for content, pos in par:
        is_last = not b[pos:].strip()
        out.append((content, is_last))
    return re.sub(r"\s+", " ", b).strip(), out


SLIDE_REF = re.compile(r"^(p\.?\s*\d|슬라이드|논문)")

# translation / notation variants -> canonical key (both sides already normalised with nk)
SYN = {"kv캐시": "kvcache", "euler방법": "euler법", "euler적분": "euler법", "잠재공간": "latent",
       "latentspace": "latent", "흐름매칭": "flowmatching", "velocity": "속도장", "노출편향": "exposurebias",
       "classifierfreeguidance": "cfg", "ar": "자기회귀", "크로스어텐션": "crossattention",
       "mixtureoftransformers": "mot", "temperature": "온도", "온도tau": "온도"}
# whole-term overrides (key = nk of the cleaned raw term): force a merge, or force two senses apart
FORCE = {"frozentrained": "frozen", "frozentunable": "frozen", "시각토큰visualtokenhv": "시각토큰",
         "시각토큰visualtoken자리표시": "시각토큰", "criticfakescore": "critic#dmd", "criticqfunction": "critic#rl",
         "위치인코딩rope": "위치인코딩", "flashattentionflexattention": "flashattention",
         "siglipdinov2": "siglip", "latentlatentpatch": "latent"}
# paren contents that must never be used as aliases (qualifiers, not synonyms)
BAD_ALIAS = {"jamflow", "샘플링", "convolutionvae"}
# senses of a shared word: index pointers only in the chapters that define them
ONLY_DEF = {"criticfakescore", "criticqfunction", "score"}
# generic words that stay in the glossary but are too unspecific for the concept index
STOP_INDEX = {"손실loss", "파라미터", "상태state", "gradient기울기", "head", "ai인공지능", "깊이depth", "projectionpi",
              "토큰bpe어휘", "softmaxcrossentropy", "역전파", "causalconvolutionvae", "frozen", "ablation", "chunk청크",
              "관측observation", "환경environment", "에이전트agent", "보상reward", "backbone", "rollout", "동역학dynamics",
              "가우시안정규분포", "편향bias", "마스크재정규화", "fvd", "임베딩embedding", "action"}


class Entry:
    def __init__(self, ch, term, definition, line):
        self.ch, self.term, self.defn, self.line = ch, term, definition, line
        t = clean(term)
        t = re.sub(r"\((?:p\.?\s*\d[^)]*|슬라이드[^)]*)\)", "", t).strip()
        self.base, pars = split_parens(t)
        self.parts = [p.strip() for p in re.split(r"\s*/\s*|\s*,\s*|\s*;\s*", self.base) if p.strip()]
        self.compound = len(self.parts) > 1
        full = nk(t)
        nb = SYN.get(nk(self.base), nk(self.base))
        if full in FORCE:
            self.keys, self.compound = {FORCE[full]}, False
        else:
            keys = {nb} if nb else set()
            for content, is_last in pars:
                if not is_last:
                    continue
                for q in re.split(r"\s*,\s*", content):
                    k = SYN.get(nk(q), nk(q))
                    if (len(k) >= 2 and not SLIDE_REF.match(q.strip()) and not k.isdigit() and k not in BAD_ALIAS
                            and not (not self.compound and k != nb and (nb in k or k in nb))):
                        keys.add(k)
            self.keys = keys
        self.pkeys = {SYN.get(nk(p), nk(p)) for p in self.parts}


def merge(es):
    parent = list(range(len(es)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    owner = {}
    for i, e in enumerate(es):
        for k in e.keys:
            if k in owner:
                a, b = find(i), find(owner[k])
                if a != b:
                    parent[a] = b
            else:
                owner[k] = i
    groups = defaultdict(list)
    for i in range(len(es)):
        groups[find(i)].append(i)
    key2g = {}
    for g, idx in groups.items():
        for i in idx:
            if not es[i].compound:
                for k in es[i].keys:
                    key2g[k] = g
    final, attached = {}, []
    for g, idx in groups.items():
        simple = [i for i in idx if not es[i].compound]
        if simple:
            final[g] = idx
            continue
        # compound-only group: attach to the parts' groups when all parts exist elsewhere
        tg = [key2g.get(k) for k in es[idx[0]].pkeys]
        if tg and all(t is not None for t in tg):
            attached += [(i, sorted(set(tg))) for i in idx]
        else:
            final[g] = idx
    return final, attached


def choose(es, idx):
    idx = sorted(idx, key=lambda i: (es[i].ch, es[i].line))
    first = idx[0]
    longest = max(idx, key=lambda i: len(es[i].defn))
    return first if len(es[first].defn) >= 0.6 * len(es[longest].defn) else longest


def build(index_size=150):
    es = [Entry(n, t, d, l) for n in L.CHAPTERS for (t, d, l) in L.glossary(n)]
    final, attached = merge(es)
    att_map = defaultdict(list)
    for i, tg in attached:
        for t in tg:
            att_map[t].append(i)
    recs = []
    for g, idx in final.items():
        b = choose(es, idx)
        e = es[b]
        att = att_map.get(g, [])
        e0_term = es[sorted(idx, key=lambda i: (es[i].ch, es[i].line))[0]].term
        variants = []
        for i in sorted(idx, key=lambda i: (es[i].ch, es[i].line)):
            t = clean(es[i].term)
            if nk(t) != nk(e0_term) and disp(es[i].term) not in variants:
                variants.append(disp(es[i].term))
        al = {clean(e.base)}
        for i in idx:
            x = es[i]
            al.add(clean(x.base))
            for c, last in split_parens(clean(x.term))[1]:
                if last:
                    al.add(clean(c))
            if x.compound:
                al.update(x.parts)
        al = sorted({a for a in al if len(nk(a)) >= 2 and not SLIDE_REF.match(a) and not nk(a).isdigit()
                     and nk(a) not in BAD_ALIAS}, key=lambda a: (-len(a), a))
        e0 = es[sorted(idx, key=lambda i: (es[i].ch, es[i].line))[0]]
        recs.append({"term": disp(e0.term), "defn": re.sub(r"\s*\n\s*", " ", e.defn).strip(), "from": e.ch,
                     "def_ch": sorted({es[i].ch for i in idx} | {es[j].ch for j in att}), "variants": variants,
                     "n_raw": len(idx) + len(att), "members": [(es[i].ch, es[i].term) for i in idx],
                     "att": [(es[j].ch, es[j].term) for j in att], "alias": al, "simple": any(not es[i].compound for i in idx)})
    return es, recs


# ------------------------------------------------------------------ usage / headings
def prepare_text():
    low, nkt = {}, {}
    for n in L.CHAPTERS:
        t = "\n".join(L.chapter_lines(n))
        i = t.find("\n## 용어집")
        j = t.find("\n## ", i + 5) if i >= 0 else -1
        if i >= 0:
            t = t[:i] + (t[j:] if j > 0 else "")
        low[n] = t.lower()
        nkt[n] = re.sub(r"[^0-9a-z가-힣α-ωΑ-Ω]", "", low[n])
    return low, nkt


_RE_CACHE = {}


def ascii_re(alias):
    """word-boundary regex (case-insensitive use on lower-cased text) for purely ASCII aliases, else None"""
    al = alias.lower()
    if alias not in _RE_CACHE:
        rx = None
        if re.fullmatch(r"[a-z0-9 \-_./+%]+", al):
            toks = re.findall(r"[a-z0-9]+", al)
            if toks:
                rx = re.compile(r"(?<![a-z0-9])" + r"[\s\-_]*".join(map(re.escape, toks)) + r"(?![a-z0-9])")
        _RE_CACHE[alias] = rx
    return _RE_CACHE[alias]


def make_counter(low, nkt):
    cache = {}

    def count(alias, n):
        key = (alias, n)
        if key in cache:
            return cache[key]
        rx = ascii_re(alias)
        if rx is not None:
            c = len(rx.findall(low[n]))
        else:
            k = nk(alias)
            c = nkt[n].count(k) if len(k) >= 3 else low[n].count(alias.lower())
        cache[key] = c
        return c
    return count



def title_match(title, alias):
    rx = ascii_re(alias)
    if rx is not None:
        return rx.search(title.lower()) is not None
    k = nk(alias)
    return len(k) >= 2 and k in nk(title)


def ptr_of(h):
    return L.ptr_short(h)


def units(n):
    """(start_line, pointer) of numbered H2 sections and `기초 k` H3 subsections"""
    out = []
    for h in L.all_headings(n):
        if h.level == 2 and h.num:
            out.append((h.line, f"§{h.num}"))
        elif h.level == 3 and h.num and re.match(r"^(기초|B)\d+$", h.num):
            out.append((h.line, L.basic_label(h.num)))
        elif h.level == 2:
            out.append((h.line, None))
    return out


def unit_density(n, alias, cache={}):
    if n not in cache:
        us = units(n)
        lines = L.chapter_lines(n)
        bounds = [u[0] for u in us] + [len(lines) + 1]
        cache[n] = [(us[k][1], chr(10).join(lines[bounds[k] - 1:bounds[k + 1] - 1]).lower()) for k in range(len(us))]
    best, bc = None, 0
    rx = ascii_re(alias)
    for p, txt in cache[n]:
        if p is None:
            continue
        c = len(rx.findall(txt)) if rx is not None else txt.count(alias.lower())
        if c > bc:
            best, bc = p, c
    return best, bc


def index_rows(recs, count, size):
    cand = []
    for r in recs:
        hm = {}
        for n in L.CHAPTERS:
            for h in L.all_headings(n):
                if h.level > 4 or h.title.startswith(("용어집", "한 장 요약", "시험 대비", "더 읽을", "부록", "이 장의 목표")):
                    continue
                if any(title_match(h.title, a) for a in r["alias"] if len(nk(a)) >= 3 or a.isascii()):
                    p = ptr_of(h)
                    if p:
                        hm.setdefault(n, [])
                        if p not in hm[n]:
                            hm[n].append(p)
        r["_hm"] = hm
        chs = set(hm) | set(r["def_ch"]) | set(r["use_ch"])
        if r["simple"] and nk(r["term"]) not in STOP_INDEX and (len(r["def_ch"]) >= 2 or len(hm) >= 1):
            cand.append((len(chs), len(r["def_ch"]), len(hm), r))
    cand.sort(key=lambda x: (-x[0], -x[1], -x[2], x[3]["term"].casefold()))
    chosen = [c[3] for c in cand[:size]]
    rows = []
    for r in chosen:
        cells = []
        for n in L.CHAPTERS:
            if nk(r["term"]) in ONLY_DEF and n not in r["def_ch"]:
                continue
            ps = list(r["_hm"].get(n, []))
            generic = [x for x in ps if x.startswith("「")]
            if generic and len(generic) < len(ps):
                ps = [x for x in ps if not x.startswith("「")]
            if len(ps) > 4:
                ps = ps[:4]
            if not ps:
                best, bc = None, 0
                for a in r["alias"][:4]:
                    b, c = unit_density(n, a)
                    if c > bc:
                        best, bc = b, c
                if best and bc >= 8:
                    ps = [best]
                elif n in r["def_ch"]:
                    ps = ["「용어집」"]
            if ps:
                cells.append(f"{n}장 " + ", ".join(ps))
        rows.append((r, cells))
    return rows, len(cand)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(L.BOOK / "00_통합_용어집_색인.md"))
    ap.add_argument("--index-size", type=int, default=150)
    ap.add_argument("--report", default=None, help="write merge report (txt) here")
    ap.add_argument("--sample", type=int, default=0)
    ap.add_argument("--seed", type=int, default=26)
    a = ap.parse_args()

    es, recs = build()
    low, nkt = prepare_text()
    count = make_counter(low, nkt)
    for r in recs:
        use = {}
        for n in L.CHAPTERS:
            if n in r["def_ch"]:
                continue
            c = max([count(x, n) for x in r["alias"][:6]] or [0])
            if c >= 3:
                use[n] = c
        r["use_ch"] = sorted(use)

    dup = len(es) - len(recs)
    multi = sum(1 for r in recs if len(r["def_ch"]) >= 2)

    def first_char(t):
        c = re.sub(r"^[^0-9A-Za-z가-힣α-ωΑ-Ω]+", "", t)
        return c[:1]

    def is_ko(r):
        c = first_char(r["term"])
        return bool(c) and "가" <= c <= "힣"

    def skey(r):
        return (re.sub(r"^[^0-9A-Za-z가-힣α-ωΑ-Ω]+", "", r["term"]).casefold(), r["term"])

    ko = sorted([r for r in recs if is_ko(r)], key=skey)
    en = sorted([r for r in recs if not is_ko(r)], key=skey)

    def ptrs(r):
        s = "**" + ", ".join(map(str, r["def_ch"])) + "장**"
        if r["use_ch"]:
            s += " · " + ", ".join(map(str, r["use_ch"])) + "장"
        return s

    def row(r):
        alt = ""
        v = [x for x in r["variants"] if len(x) <= 44][:3]
        if v:
            alt = " (= " + "; ".join(v) + ")"
        esc = lambda x: x.replace("|", "\\|")
        return f"| {esc(r['term'] + alt)} | {esc(r['defn'])} | → {ptrs(r)} |"

    xs_en, xs_ko = set(), set()
    for r in recs:
        for v in r["variants"]:
            f = first_char(v)
            if not f or len(v) > 44:
                continue
            vko = "가" <= f <= "힣"
            if vko != is_ko(r):
                (xs_ko if vko else xs_en).add((v, r["term"]))

    rows, ncand = index_rows(recs, count, a.index_size)

    out = ["# 통합 용어집과 개념 색인 (1~14장)\n",
           "14개 장의 `## 용어집`을 한데 모아 같은 용어를 하나로 합치고, 개념마다 어느 장 어느 절에서 다루는지 찾아가게 만든 부록입니다. "
           "정의는 장마다 조금씩 다르게 쓰였으므로 여기에는 그 용어를 처음 소개한 장의 정의(다른 장의 것이 훨씬 자세하면 그쪽)를 하나만 실었습니다. "
           "자세한 쓰임은 각 장 본문에서 확인하세요. 전체 흐름은 `00_전체_지도.md`에 있습니다.\n",
           "읽는 법: 오른쪽 `→` 열의 **굵은 숫자**는 그 장의 `용어집`에 같은 용어가 실려 있는 장, 굵지 않은 숫자는 본문에서 3번 이상 쓰이는 장입니다. "
           "`(= ...)`는 장마다 달랐던 표기입니다. 이 파일은 `tools\\v4_build_glossary.py`가 장 파일에서 자동으로 만들었습니다.\n",
           f"- 합치기 전 {len(es)}개 항목, 합친 뒤 {len(recs)}개 항목(표기만 다른 항목과 `A / B` 꼴 복합 항목 {dup}개를 다른 항목에 합쳤습니다). "
           f"한글 항목 {len(ko)}개, 영어와 기호 항목 {len(en)}개. 둘 이상의 장 용어집에 실린 용어는 {multi}개입니다.\n",
           "## 용어집 (가나다순, 한글 항목)\n", "| 용어 | 뜻 | 장 |", "|---|---|---|"]
    out += [row(r) for r in ko]
    out += ["", "## 용어집 (A-Z순, 영어와 기호 항목)\n", "| 용어 | 뜻 | 장 |", "|---|---|---|"]
    out += [row(r) for r in en]
    out += ["", "### 다른 표기로 찾기\n",
            "장마다 다르게 쓴 표기에서 위 표의 항목으로 가는 길입니다.\n", "| 표기 | 위 표의 항목 |", "|---|---|"]
    out += [f"| {v} | {t} |" for v, t in sorted(xs_en, key=lambda x: x[0].casefold())]
    out += [f"| {v} | {t} |" for v, t in sorted(xs_ko)]
    out += ["", "## 색인: 개념 -> 장/절\n",
            f"둘 이상의 장 용어집에 나오거나 장 제목에 나오는 개념 {ncand}개 가운데, 용어집·제목·본문(3번 이상)으로 여러 장에 걸쳐 나오는 순서대로 {len(rows)}개를 골랐습니다. "
            "`§5.2`는 그 장의 5.2절, `기초 3`은 `기초 다지기`의 기초 3, `「용어집」`은 제목에는 없고 용어집에만 있다는 뜻입니다. "
            "제목에 용어가 들어 있는 절을 먼저, 제목에 없으면 그 용어가 가장 많이 나오는 절을 하나 적었습니다.\n",
            "| 개념 | 장별 위치 |", "|---|---|"]
    for r, cells in rows:
        out.append(f"| {r['term']} | " + "<br>".join(cells) + " |")
    out.append("")
    Path(a.out).write_text("\n".join(out), encoding="utf-8")
    print(f"raw {len(es)} -> merged {len(recs)} (folded {dup}; Korean {len(ko)}, English/symbol {len(en)}; "
          f"in >=2 chapter glossaries {multi}); index {len(rows)} of {ncand} candidates; "
          f"cross-refs {len(xs_en)}+{len(xs_ko)}; wrote {a.out} ({Path(a.out).stat().st_size/1024:.1f} KB)")
    if a.report:
        rep = ["== merged groups (n_raw > 1) =="]
        for r in sorted(recs, key=lambda r: -r["n_raw"]):
            if r["n_raw"] > 1:
                rep.append(f"{r['n_raw']} | keep[{r['from']}] {r['term']} <= " + " ; ".join(f"{c}:{t}" for c, t in r["members"]) +
                           (" | attached: " + " ; ".join(f"{c}:{t}" for c, t in r["att"]) if r["att"] else ""))
        if a.sample:
            rep.append("\n== random sample for hand check ==")
            rnd = random.Random(a.seed)
            for r in rnd.sample(recs, a.sample):
                rep.append(f"[{r['term']}] from ch{r['from']} def_ch={r['def_ch']} use={r['use_ch']}\n   {r['defn']}")
        Path(a.report).write_text("\n".join(rep), encoding="utf-8")


if __name__ == "__main__":
    main()
