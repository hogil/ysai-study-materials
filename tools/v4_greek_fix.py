#!/usr/bin/env python3
"""Replace spelled-out Greek letter names inside inline `code` spans of textbook_v4 part files
with the real symbols (theta -> θ, Phi -> Φ ...). Only spans that look like math are touched.

  python -P tools/v4_greek_fix.py --list            # show every span that would change
  python -P tools/v4_greek_fix.py --apply 02 14     # back up parts to parts/backup_round_j/ and rewrite
Fenced code blocks (```) and $...$ math are never touched. Tokens preceded by a backslash or
adjacent to letters are skipped (so 'pipeline', '\\theta' stay).
"""
import argparse, glob, os, re, shutil, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Multimodal", "textbook_v4")
ROOT = os.path.normpath(ROOT)
SYM = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "varepsilon": "ε", "zeta": "ζ",
    "eta": "η", "theta": "θ", "vartheta": "ϑ", "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν",
    "xi": "ξ", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "φ", "varphi": "φ",
    "chi": "χ", "psi": "ψ", "omega": "ω",
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ",
    "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω", "nabla": "∇",
}
ALT = "|".join(sorted(SYM, key=len, reverse=True))
TOK = re.compile(r"(?<![A-Za-z\\])(" + ALT + r")(?![A-Za-z])")
SPAN = re.compile(r"`([^`\n]+)`")
# spans in which 'lambda' is Python code, not the Greek letter
PYCODE = re.compile(r"lambda\s+\w*\s*:|\bimport\b|\bdef\b|\breturn\b")


# spans that are URLs, config keys or search queries, not math
KEEP = re.compile(r"://|\.website|rope_theta|^pi[_ ]0\.\d+ vla$")


def fix_span(body):
    if PYCODE.search(body) or KEEP.search(body):
        return body
    return TOK.sub(lambda m: SYM[m.group(1)], body)


def fix_text(txt):
    out, fence = [], False
    changed = []
    for line in txt.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if fence:
            out.append(line)
            continue

        def sub(m):
            new = fix_span(m.group(1))
            if new != m.group(1):
                changed.append((m.group(1), new))
            return "`" + new + "`"

        out.append(SPAN.sub(sub, line))
    return "\n".join(out), changed


def part_files(chs):
    pats = [os.path.join(ROOT, "parts", f"ch{c}_*.md") for c in chs]
    for p in pats:
        for f in sorted(glob.glob(p)):
            b = os.path.basename(f)
            if "notes" in b or "image_match" in b or "deck_text_index" in b:
                continue
            yield f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="*", help="chapter numbers like 02 14 (default: 00-14)")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    chs = a.chapters or [f"{i:02d}" for i in range(0, 15)]
    total = 0
    for f in part_files(chs):
        txt = open(f, encoding="utf-8").read()
        new, ch = fix_text(txt)
        if not ch:
            continue
        total += len(ch)
        print(f"{os.path.basename(f)}: {len(ch)} spans")
        if a.list:
            for o, n in ch[:6]:
                print("   ", o, "->", n)
        if a.apply:
            bk = os.path.join(ROOT, "parts", "backup_round_j")
            os.makedirs(bk, exist_ok=True)
            dst = os.path.join(bk, os.path.basename(f))
            if not os.path.exists(dst):
                shutil.copy2(f, dst)
            open(f, "w", encoding="utf-8", newline="").write(new)
    print("total spans:", total)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
