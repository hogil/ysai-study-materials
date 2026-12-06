#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""textbook_v4 chapter Markdown -> A4 PDF (pandoc + MathML -> Chrome print via Playwright).

Usage:  python -P tools/v4_make_pdf.py 09 10 11 [12] [--out <dir>] [--work <dir>]   (00 = the two overview files 00_*.md)

Reads  Multimodal/textbook_v4/<NN>_*.md  (never modified; only ASCII-named chapter files are used),
writes <out>/<same basename>.pdf  (default Multimodal/textbook_v4/pdf).
Intermediate HTML goes to --work (default: system temp / v4_make_pdf). Images are referenced
in place via absolute file:/// URLs, nothing is copied. Re-runnable: output is overwritten.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DEFAULT = ROOT / "Multimodal" / "textbook_v4"
PANDOC = os.environ.get("PANDOC") or shutil.which("pandoc") or r"C:\Users\hgcho\anaconda3\Scripts\pandoc.exe"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CSS = r"""
@page { size: A4; }
:root { color-scheme: light; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Malgun Gothic','Noto Sans KR','Segoe UI','Segoe UI Emoji','Segoe UI Symbol',sans-serif;
  font-size: 10pt; line-height: 1.6; color: #1d1d1f; margin: 0; word-break: keep-all; overflow-wrap: anywhere; }
h1,h2,h3,h4,h5 { font-weight: 700; line-height: 1.3; page-break-after: avoid; break-after: avoid; }
h2 { font-size: 17pt; color: #0b3d6e; border-bottom: 2px solid #0b3d6e; padding-bottom: 3pt;
  margin: 20pt 0 10pt; page-break-before: auto; break-before: auto; }
h3 { font-size: 13.5pt; color: #174f86; margin: 18pt 0 6pt; border-left: 4px solid #4a90c8; padding-left: 7pt; }
h4 { font-size: 11.5pt; color: #222; margin: 14pt 0 4pt; }
h5 { font-size: 10.5pt; margin: 10pt 0 3pt; }
p { margin: 0 0 7pt; orphans: 3; widows: 3; }
ul,ol { margin: 0 0 7pt; padding-left: 1.5em; }
li { margin: 1.5pt 0; }
a { color: #0b5cad; text-decoration: none; }
hr { border: 0; border-top: 1px solid #ccc; margin: 12pt 0; }
img { display: block; max-width: 90%; max-height: 140mm; width: auto; height: auto; margin: 6pt auto;
  page-break-inside: avoid; break-inside: avoid; }
p > img:only-child { margin: 8pt auto; }
td img, th img { margin: 2pt auto; }
img[src$="00_diag_course_map.png"] { max-width: 100%; max-height: 215mm; } /* round E: full-page course map */
table { border-collapse: collapse; width: 100%; table-layout: auto; font-size: 8.5pt; line-height: 1.45;
  margin: 8pt 0 10pt; }
th, td { border: 1px solid #b9c2cc; padding: 2.5pt 4pt; vertical-align: top; overflow-wrap: break-word; word-break: keep-all; }
th { background: #e3edf7; font-weight: 700; text-align: left; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; break-inside: avoid; }
tbody tr:nth-child(even) td { background: #f7f9fb; }
blockquote { margin: 8pt 0 10pt; padding: 6pt 10pt; background: #eef4fb; border-left: 4px solid #4a90c8;
  border-radius: 0 4pt 4pt 0; page-break-inside: auto; }
blockquote > :last-child { margin-bottom: 0; }
blockquote p { margin-bottom: 4pt; }
code { font-family: 'Consolas','D2Coding','Malgun Gothic',monospace; font-size: 0.92em; background: #f1f1f4;
  padding: 0 2pt; border-radius: 2pt; overflow-wrap: anywhere; }
pre { background: #f5f5f7; border: 1px solid #dcdce2; border-radius: 3pt; padding: 6pt 8pt; margin: 6pt 0 9pt;
  white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-all; font-size: 8.5pt; line-height: 1.45; }
pre code { background: none; padding: 0; font-size: inherit; word-break: break-all; }
math { font-family: 'Cambria Math','STIX Two Math','Latin Modern Math','Segoe UI Symbol',serif; font-size: 1.08em; }
math[display="block"] { display: block math; margin: 8pt 0; text-align: center; page-break-inside: avoid; }
/* cover */
#cover { padding-top: 38mm; page-break-after: always; break-after: page; }
#cover .kicker { color: #4a90c8; font-weight: 700; letter-spacing: 1px; font-size: 10pt; }
#cover h1 { font-size: 25pt; color: #0b3d6e; margin: 6pt 0 10pt; line-height: 1.3; }
#cover .sub { color: #555; font-size: 10.5pt; margin-bottom: 18pt; }
#toc-wrap h2 { page-break-before: auto; break-before: auto; font-size: 13pt; margin-top: 0; }
nav#TOC { page-break-before: always; break-before: page; page-break-after: always; break-after: page; }
nav#TOC > h2 { page-break-before: auto; font-size: 15pt; }
nav#TOC > h2 { margin-bottom: 6pt; }
nav#TOC ul { list-style: none; padding-left: 0; margin: 0; font-size: 9pt; line-height: 1.35; }
nav#TOC ul ul { padding-left: 1.2em; font-size: 8.5pt; }
nav#TOC > ul > li { margin: 1.5pt 0; font-weight: 700; }
nav#TOC > ul > li > ul > li { font-weight: 400; }
nav#TOC a { color: #1d1d1f; }
#body-start { display: none; } /* the first h2 already breaks the page; a second forced break left a blank page */
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>$title$</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>""" + CSS.replace("$", "") + """</style></head>
<body>
<section id="cover"><div class="kicker">MULTIMODAL AI · STUDY TEXTBOOK v4</div>
<h1>$title$</h1><div class="sub">$subtitle$</div></section>
$if(toc)$<nav id="TOC" role="doc-toc"><h2>목차</h2>
$table-of-contents$
</nav>$endif$
<div id="body-start"></div>
$body$
</body></html>
"""

FOOTER = ('<div style="font-family:\'Malgun Gothic\',sans-serif;font-size:8px;color:#666;width:100%;'
          'padding:0 16mm;display:flex;justify-content:space-between;">'
          '<span>{title}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')


def _short(t, n=58):
    t = re.sub(r"<[^>]+>", "", t)
    return t if len(t) <= n else t[:n].rstrip() + "…"


def find_chapter(src: Path, num: str) -> Path:
    n = f"{int(num):02d}"
    c = [p for p in sorted(src.glob(f"{n}_*.md")) if re.match(rf"{n}_[A-Za-z]", p.name)]
    if not c:
        sys.exit(f"chapter {n}: no ASCII-named {n}_*.md in {src}")
    return c[0]


def find_chapters(src: Path, num: str) -> list:
    """Chapters 01-13 -> their single ASCII-named file. `00` (round E) -> the two Korean-named overview files
    00_*.md (00_전체_지도.md, 00_통합_용어집_색인.md), built one PDF each."""
    if int(num) == 0:
        c = sorted(src.glob("00_*.md"))
        if not c:
            sys.exit(f"chapter 00: no 00_*.md in {src}")
        return c
    return [find_chapter(src, num)]


_PROTECT = re.compile(r"(`+[^`\n]*?`+|\$\$.*?\$\$|\$(?=\S)[^$\n]*?(?<=\S)\$)")
_BOLD = re.compile(r"\*\*(?!\s)(.+?)\*\*")


def fix_bold(md: str) -> str:
    """CommonMark does not close **bold** right before a Hangul particle when the bold text ends in
    punctuation, e.g. '**학습(training)**은' -> literal asterisks. Convert to <strong> per line
    (code spans, math and fenced code are left alone)."""
    out, fenced = [], False
    for line in md.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if fenced or "**" not in line:
            out.append(line)
            continue
        keep = []

        def hide(mm):
            keep.append(mm.group(0))
            return "\x00%d\x00" % (len(keep) - 1)

        line = _PROTECT.sub(hide, line)
        line = _BOLD.sub(r"<strong>\1</strong>", line)
        line = re.sub(r"\x00(\d+)\x00", lambda mm: keep[int(mm.group(1))], line)
        out.append(line)
    return "\n".join(out)


def md_to_html(md_path: Path, work: Path) -> Path:
    text = md_path.read_text(encoding="utf-8")
    m = re.match(r"\s*#\s+(.+?)\s*\n", text)
    title, body_md = (m.group(1), text[m.end():]) if m else (md_path.stem, text)
    body_md = fix_bold(body_md)
    # brackets inside image alt text (e.g. "[1] AADiff") break pandoc's gfm image parsing: escape them
    body_md = re.sub(r"^!\[(.*)\]\(([^()\s]+)\)[ ]*$",
                     lambda mm: "![" + mm.group(1).replace("[", "\\[").replace("]", "\\]") + "](" + mm.group(2) + ")",
                     body_md, flags=re.M)
    work.mkdir(parents=True, exist_ok=True)
    tpl = work / "template.html"
    tpl.write_text(TEMPLATE, encoding="utf-8")
    src_md = work / (md_path.stem + ".body.md")
    src_md.write_text(body_md, encoding="utf-8")
    out = work / (md_path.stem + ".html")
    # printed TOC lists only `##` headings: pandoc counts absolute levels (## = 2). The PDF outline (bookmarks) is
    # built by Chrome from all headings, so it keeps the full ### depth.
    cmd = [PANDOC, "-f", "gfm+tex_math_dollars-smart", "-t", "html5", "--mathml", "--no-highlight",
           "--toc", "--toc-depth=2", "--template", str(tpl), "-M", f"title={title}",
           "-M", f"subtitle={md_path.stem}.md", str(src_md), "-o", str(out)]
    subprocess.run(cmd, check=True)
    h = out.read_text(encoding="utf-8")
    h = re.sub(r"<colgroup>.*?</colgroup>", "", h, flags=re.S)  # let browser auto-size columns
    img_base = md_path.parent.resolve().as_uri().rstrip("/") + "/"
    h = re.sub(r'(<img\b[^>]*?\bsrc=")(?!https?:|file:|data:)([^"]+)"',
               lambda mm: mm.group(1) + img_base + mm.group(2).replace(" ", "%20") + '"', h)
    out.write_text(h, encoding="utf-8")
    return out, title


def html_to_pdf(html: Path, pdf: Path, title: str, timeout_ms: int = 480000) -> dict:
    from playwright.sync_api import sync_playwright
    info = {"failed": [], "console": [], "broken_imgs": []}
    with sync_playwright() as p:
        kw = {"executable_path": CHROME} if os.path.exists(CHROME) else {"channel": "chrome"}
        b = p.chromium.launch(headless=True, **kw)
        pg = b.new_page()
        pg.on("requestfailed", lambda r: info["failed"].append(r.url))
        pg.on("console", lambda m: info["console"].append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
        pg.set_default_timeout(timeout_ms)
        pg.goto(html.resolve().as_uri(), wait_until="load", timeout=timeout_ms)
        pg.evaluate("""async () => { await document.fonts.ready;
            await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
            await Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0)); }""")
        info["images"] = pg.evaluate("document.images.length")
        info["wide_tables"] = pg.evaluate("""() => { const W = document.body.getBoundingClientRect().width;
            return [...document.querySelectorAll('table')].filter(t => t.getBoundingClientRect().right > W + 1)
              .map(t => (t.innerText || '').slice(0, 40)); }""")
        info["broken_imgs"] = pg.evaluate("[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
        pdf.parent.mkdir(parents=True, exist_ok=True)
        pg.pdf(path=str(pdf), format="A4", print_background=True, display_header_footer=True,
               header_template="<div></div>", footer_template=FOOTER.format(title=_short(title)),
               margin={"top": "16mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
               outline=True, tagged=True)
        b.close()
    return info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("chapters", nargs="+", help="chapter numbers, e.g. 09 10 11 12")
    ap.add_argument("--src", type=Path, default=SRC_DEFAULT)
    ap.add_argument("--out", type=Path, default=None, help="output dir (default <src>/pdf)")
    ap.add_argument("--work", type=Path, default=Path(tempfile.gettempdir()) / "v4_make_pdf")
    a = ap.parse_args()
    out = a.out or a.src / "pdf"
    mds = [md for num in a.chapters for md in find_chapters(a.src, num)]
    for md in mds:
        t0 = time.time()
        html, title = md_to_html(md, a.work)
        t1 = time.time()
        pdf = out / (md.stem + ".pdf")
        info = html_to_pdf(html, pdf, title)
        t2 = time.time()
        print(f"[{md.stem}] html {t1 - t0:.1f}s pdf {t2 - t1:.1f}s -> {pdf} ({pdf.stat().st_size / 1e6:.1f} MB) "
              f"imgs={info['images']} broken={len(info['broken_imgs'])} failed_req={len(info['failed'])} "
              f"console={len(info['console'])} wide_tables={len(info['wide_tables'])}", flush=True)
        for k in ("broken_imgs", "failed", "console", "wide_tables"):
            for x in info[k][:10]:
                print(f"   {k}: {x}")


if __name__ == "__main__":
    main()
