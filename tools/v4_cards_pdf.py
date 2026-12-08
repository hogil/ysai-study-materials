#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""textbook_v4 flashcards (cards/cards_NN_*.csv) -> printable PDFs (HTML + MathML -> Chrome print via Playwright).

Usage:  python -P tools/v4_cards_pdf.py [--chapters 01 02 ...] [--out <dir>] [--work <dir>]   (default: all chapters)

Reads  Multimodal/textbook_v4/cards/cards_NN_<name>.csv  (read-only), writes new files into <out>
(default Multimodal/textbook_v4/cards/pdf):
  cards_NN_<name>_문제.pdf  A4 portrait: numbered questions with two blank answer lines, then the answer pages.
  cards_NN_<name>_카드.pdf  A4 landscape, 8 cards per sheet (2 rows x 4 columns), front sheet / back sheet alternate,
                            back sheet mirrored left-right (long-edge duplex). A row grows in height for long answers
                            (font size is never reduced); a very long row switches to 2 or 1 columns.
  cards_all_문제.pdf        all selected chapters (chapter cover + questions + answers), only when --chapters is not given
                            (or with --all).
Existing files are never overwritten: the run refuses if a target exists (use a new --out then).
"""
import argparse, csv, html, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "Multimodal" / "textbook_v4" / "cards"
PANDOC = os.environ.get("PANDOC") or shutil.which("pandoc") or r"C:\Users\hgcho\anaconda3\Scripts\pandoc.exe"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
FONT = "'Malgun Gothic','Noto Sans KR','Segoe UI','Segoe UI Emoji','Segoe UI Symbol',sans-serif"

# card sheet geometry (mm)
SHEET_W, SHEET_H, PAD = 297.0, 209.0, 8.0
CONTENT_W, CONTENT_H = SHEET_W - 2 * PAD, SHEET_H - 2 * PAD - 6.0  # 6mm for the sheet label line
MIN_ROW = 90.0
PX2MM = 25.4 / 96

MATH = re.compile(r"\$\$.+?\$\$|\$(?=\S)[^$\n]+?(?<=\S)\$", re.S)

BASE_CSS = f"""
:root {{ color-scheme: light; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: {FONT}; color: #1d1d1f; margin: 0; word-break: keep-all; overflow-wrap: anywhere; }}
math {{ font-family: 'Cambria Math','STIX Two Math','Latin Modern Math','Segoe UI Symbol',serif; font-size: 1.08em; }}
math[display="block"] {{ display: block math; margin: 3pt 0; text-align: center; }}
.t {{ white-space: pre-wrap; }}
"""

PORTRAIT_CSS = BASE_CSS + """
@page { size: A4; }
body { font-size: 10.5pt; line-height: 1.6; }
h1 { font-size: 20pt; color: #0b3d6e; margin: 0 0 6pt; line-height: 1.3; }
h2 { font-size: 15pt; color: #0b3d6e; border-bottom: 2px solid #0b3d6e; padding-bottom: 3pt; margin: 0 0 12pt;
  break-after: avoid; }
.key h2, .qs h2 { break-before: auto; }
.part { break-before: page; }
.cover { padding-top: 55mm; }
.cover.sep { break-after: page; }
.cover .kicker { color: #4a90c8; font-weight: 700; letter-spacing: 1px; font-size: 10pt; }
.cover .sub { color: #555; font-size: 11pt; margin: 6pt 0 14pt; }
.item { break-inside: avoid; page-break-inside: avoid; display: flex; gap: 8pt; margin: 0 0 12pt; }
.item .no { flex: 0 0 34pt; font-weight: 700; color: #174f86; text-align: right; }
.item .body { flex: 1 1 auto; min-width: 0; }
.item .ans { height: 7mm; border-bottom: 1px solid #9aa5b1; }
.item .ans:first-of-type { margin-top: 2pt; }
.key .item { margin-bottom: 9pt; }
.key .t { display: block; background: #f5f8fb; border-left: 3px solid #4a90c8; padding: 2pt 6pt; }
"""

CARD_CSS = BASE_CSS + f"""
@page {{ size: {SHEET_W}mm {SHEET_H}mm; margin: 0; }}
.sheet {{ width: {SHEET_W}mm; height: {SHEET_H}mm; padding: {PAD}mm; box-sizing: border-box; overflow: hidden;
  break-after: page; page-break-after: always; position: relative; }}
.sheet.last {{ break-after: auto; page-break-after: auto; }}
.label {{ height: 6mm; font-size: 7.5pt; color: #777; line-height: 6mm; }}
.row {{ display: flex; box-sizing: border-box; }}
.row.rev {{ flex-direction: row-reverse; }}
.card {{ box-sizing: border-box; border: 0.35mm dashed #8a96a3; padding: 3mm 3.5mm; font-size: 9.5pt; line-height: 1.55;
  break-inside: avoid; page-break-inside: avoid; overflow: hidden; }}
.card .no {{ font-size: 7.5pt; font-weight: 700; color: #174f86; margin-bottom: 1.5mm; }}
.card.back {{ background: #f3f7fb; }}
.card.back .no {{ color: #1b7a4b; }}
"""


def esc(s):
    return html.escape(s, quote=False)


def read_cards(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [(r["front"].strip(), r["back"].strip(), re.sub(r"^\d+\s+(?=\d)", "", r["chapter"].strip()))
                for r in csv.DictReader(f)]


def build_math(all_texts):
    """pandoc one batch: unique `$...$` spans -> MathML. Spans pandoc rejects stay as escaped source text."""
    uniq = sorted({m.group(0) for t in all_texts for m in MATH.finditer(t)})
    if not uniq:
        return {}
    md = "\n\n".join(re.sub(r"\n\s*\n", "\n", u) for u in uniq) + "\n"
    r = subprocess.run([PANDOC, "-f", "markdown+tex_math_dollars-smart", "-t", "html5", "--mathml"],
                       input=md.encode("utf-8"), capture_output=True, check=True)
    paras = re.findall(r"<p>(.*?)</p>", r.stdout.decode("utf-8"), re.S)
    out = {}
    if len(paras) == len(uniq):
        for u, p in zip(uniq, paras):
            if p.startswith("<math") and p.count("<math") == 1 and p.endswith("</math>"):
                out[u] = p
    for u in uniq:  # fallback for any mismatch: convert individually
        if u not in out:
            rr = subprocess.run([PANDOC, "-f", "markdown+tex_math_dollars-smart", "-t", "html5", "--mathml"],
                                input=u.encode("utf-8"), capture_output=True)
            mm = re.fullmatch(r"\s*<p>(<math.*</math>)</p>\s*", rr.stdout.decode("utf-8"), re.S)
            if mm:
                out[u] = mm.group(1)
    return out


def to_html(text, mathmap):
    parts, last = [], 0
    for m in MATH.finditer(text):
        parts.append(esc(text[last:m.start()]))
        parts.append(mathmap.get(m.group(0)) or esc(m.group(0)))
        last = m.end()
    parts.append(esc(text[last:]))
    return '<span class="t">' + "".join(parts) + "</span>"


def pdf_options(landscape_cards, title):
    if landscape_cards:
        return dict(prefer_css_page_size=True, print_background=True, outline=False, tagged=True,
                    margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    footer = ('<div style="font-family:\'Malgun Gothic\',sans-serif;font-size:8px;color:#666;width:100%;'
              'padding:0 16mm;display:flex;justify-content:space-between;">'
              f'<span>{esc(title[:70])}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    return dict(format="A4", print_background=True, display_header_footer=True, header_template="<div></div>",
                footer_template=footer, margin={"top": "16mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
                outline=True, tagged=True)


class Browser:
    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self.p = sync_playwright().start()
        kw = {"executable_path": CHROME} if os.path.exists(CHROME) else {"channel": "chrome"}
        self.b = self.p.chromium.launch(headless=True, **kw)
        return self

    def __exit__(self, *a):
        self.b.close()
        self.p.stop()

    def page(self, html_path):
        pg = self.b.new_page()
        pg.set_default_timeout(480000)
        pg.goto(Path(html_path).resolve().as_uri(), wait_until="load")
        pg.evaluate("document.fonts.ready.then(() => 0)")
        return pg

    def print(self, html_path, pdf, title, landscape_cards=False):
        pg = self.page(html_path)
        pdf.parent.mkdir(parents=True, exist_ok=True)
        pg.pdf(path=str(pdf), **pdf_options(landscape_cards, title))
        pg.close()


# ---------------- question / answer PDF ----------------
def questions_html(chapters, title, mathmap, covers):
    """chapters: list of (label, cards). Per chapter: [cover page], 문제, 정답 (answers start on a new page)."""
    out = [f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{esc(title)}</title>'
           f"<style>{PORTRAIT_CSS}</style></head><body>"]
    for ci, (label, cards) in enumerate(chapters):
        ctitle = cards[0][2]
        pre = f"{label}-" if covers else ""
        brk = ' part' if ci else ''
        if covers:
            out.append(f'<section class="cover sep{brk}"><div class="kicker">MULTIMODAL AI · FLASHCARDS v4</div>'
                       f'<h1>{esc(ctitle)}</h1><div class="sub">{len(cards)}문항 · 문제 {len(cards)}쪽분 + 정답</div></section>')
            out.append('<div class="qs"><h2>문제</h2>')
        else:
            out.append(f'<div class="qs"><div class="kicker" style="color:#4a90c8;font-weight:700;font-size:10pt">MULTIMODAL AI · FLASHCARDS v4</div>'
                       f'<h1>{esc(ctitle)}</h1><div class="sub" style="color:#555;margin:4pt 0 14pt">{len(cards)}문항 · 풀고 난 뒤 뒤쪽 정답과 맞춰 본다.</div><h2>문제</h2>')
        for i, (q, a, _) in enumerate(cards, 1):
            out.append(f'<div class="item"><div class="no">{pre}{i}</div><div class="body">{to_html(q, mathmap)}'
                       '<div class="ans"></div><div class="ans"></div></div></div>')
        out.append('</div><div class="key part"><h2>정답</h2>')
        for i, (q, a, _) in enumerate(cards, 1):
            out.append(f'<div class="item"><div class="no">{pre}{i}</div><div class="body">{to_html(a, mathmap)}</div></div>')
        out.append("</div>")
    out.append("</body></html>")
    return "\n".join(out)


# ---------------- card sheet PDF ----------------
def face_html(no, text, mathmap, cls, style=""):
    return f'<div class="card {cls}" style="{style}"><div class="no">{no}</div>{to_html(text, mathmap)}</div>'


def measure(br, cards, mathmap, work, tag):
    """natural height (mm) of every card (max of front/back) at 4, 2 and 1 column width."""
    h = ['<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CARD_CSS +
         ".m{position:absolute;left:0;top:0;visibility:hidden}</style></head><body>"]
    for c in (4, 2, 1):
        w = CONTENT_W / c
        for i, (q, a, _) in enumerate(cards):
            for side, txt in (("f", q), ("b", a)):
                h.append(f'<div class="m" style="width:{w:.3f}mm" data-k="{c}-{i}-{side}">'
                         + face_html(i + 1, txt, mathmap, "back" if side == "b" else "") + "</div>")
    h.append("</body></html>")
    path = work / f"measure_{tag}.html"
    path.write_text("".join(h), encoding="utf-8")
    pg = br.page(path)
    res = pg.evaluate("""() => { const o = {}; document.querySelectorAll('.m').forEach(d => {
        o[d.dataset.k] = d.firstElementChild.getBoundingClientRect().height; }); return o; }""")
    pg.close()
    H = {}
    for k, v in res.items():
        c, i, _ = k.split("-")
        key = (int(c), int(i))
        H[key] = max(H.get(key, 0.0), v * PX2MM)
    return H


def pack(cards, H):
    """rows of consecutive cards: (cols, [indices], height_mm); rows grouped into sheets (sum of heights <= CONTENT_H)."""
    rows, i, n = [], 0, len(cards)
    while i < n:
        for cols in (4, 2, 1):
            idx = list(range(i, min(i + cols, n)))
            hh = max(MIN_ROW, max(H[(cols, j)] for j in idx) + 0.8)
            if hh <= CONTENT_H or cols == 1:
                break
        rows.append((cols, idx, hh))
        i += len(idx)
    sheets, cur, used = [], [], 0.0
    for r in rows:
        if cur and used + r[2] > CONTENT_H:
            sheets.append(cur)
            cur, used = [], 0.0
        cur.append(r)
        used += r[2]
    if cur:
        sheets.append(cur)
    return sheets


def cards_html(cards, mathmap, sheets, title):
    out = [f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{esc(title)}</title>'
           f"<style>{CARD_CSS}</style></head><body>"]
    for si, rows in enumerate(sheets, 1):
        for side in ("front", "back"):
            last = " last" if si == len(sheets) and side == "back" else ""
            lab = f"{title} · 시트 {si}/{len(sheets)} · " + ("앞면 (문제)" if side == "front" else "뒷면 (정답, 좌우 뒤집힘: 긴 변 기준 양면 인쇄)")
            out.append(f'<div class="sheet{last}"><div class="label">{esc(lab)}</div>')
            for cols, idx, hh in rows:
                w = CONTENT_W / cols
                out.append(f'<div class="row{" rev" if side == "back" else ""}" style="height:{hh:.2f}mm">')
                for j in idx:
                    q, a, _ = cards[j]
                    txt, c2 = (q, "") if side == "front" else (a, "back")
                    out.append(f'<div style="width:{w:.3f}mm;height:{hh:.2f}mm">'
                               + face_html(j + 1, txt, mathmap, c2, f"height:{hh:.2f}mm") + "</div>")
                out.append("</div>")
            out.append("</div>")
    out.append("</body></html>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapters", nargs="+", default=None, help="chapter numbers, e.g. 01 02 (default: all)")
    ap.add_argument("--all", action="store_true", help="also build cards_all_문제.pdf when --chapters is given")
    ap.add_argument("--src", type=Path, default=SRC)
    ap.add_argument("--out", type=Path, default=None, help="output dir (default <src>/pdf)")
    ap.add_argument("--work", type=Path, default=Path(tempfile.gettempdir()) / "v4_cards_pdf")
    a = ap.parse_args()
    out = a.out or a.src / "pdf"
    a.work.mkdir(parents=True, exist_ok=True)
    files = sorted(a.src.glob("cards_[0-9][0-9]_*.csv"))
    if a.chapters:
        want = {f"{int(c):02d}" for c in a.chapters}
        files = [p for p in files if p.name[6:8] in want]
    if not files:
        sys.exit("no chapter csv selected")
    data = {p: read_cards(p) for p in files}
    mathmap = build_math([t for cards in data.values() for q, b, _ in cards for t in (q, b)])
    print(f"chapters={len(files)} cards={sum(len(c) for c in data.values())} math_spans={len(mathmap)}", flush=True)

    def target(name):
        t = out / name
        if t.exists():
            sys.exit(f"refusing to overwrite existing {t} (use a new --out)")
        return t

    made = []
    with Browser() as br:
        for p, cards in data.items():
            nn, name = p.stem.split("_", 2)[1:]
            title = cards[0][2]
            t1 = time.time()
            qpdf = target(f"cards_{nn}_{name}_문제.pdf")
            h = a.work / f"cards_{nn}_{name}_q.html"
            h.write_text(questions_html([(nn, cards)], title, mathmap, False), encoding="utf-8")
            br.print(h, qpdf, title)
            cpdf = target(f"cards_{nn}_{name}_카드.pdf")
            H = measure(br, cards, mathmap, a.work, nn)
            sheets = pack(cards, H)
            h2 = a.work / f"cards_{nn}_{name}_c.html"
            h2.write_text(cards_html(cards, mathmap, sheets, f"{nn} {name}"), encoding="utf-8")
            br.print(h2, cpdf, title, landscape_cards=True)
            made += [qpdf, cpdf]
            multi = sum(1 for s in sheets for r in s if r[0] < 4)
            print(f"[{nn}] {len(cards)} cards, {len(sheets)} sheets ({len(sheets) * 2} card pages), rows<4col={multi}, "
                  f"{time.time() - t1:.1f}s", flush=True)
        if a.chapters is None or a.all:
            apdf = target("cards_all_문제.pdf")
            h = a.work / "cards_all_q.html"
            h.write_text(questions_html([(p.stem.split("_")[1], c) for p, c in data.items()],
                                        "Multimodal textbook v4 암기 카드 전체", mathmap, True), encoding="utf-8")
            br.print(h, apdf, "Multimodal textbook v4 암기 카드 전체")
            made.append(apdf)
    try:
        from pypdf import PdfReader
    except ImportError:
        PdfReader = None
    tot = 0
    for f in made:
        pages = len(PdfReader(str(f)).pages) if PdfReader else "?"
        tot += f.stat().st_size
        print(f"{f.name}: {pages} pages, {f.stat().st_size / 1e6:.2f} MB")
    print(f"files={len(made)} total={tot / 1e6:.1f} MB -> {out}")


if __name__ == "__main__":
    main()
