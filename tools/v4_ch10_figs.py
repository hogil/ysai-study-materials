#!/usr/bin/env python
"""Driver: regenerate every extra figure of textbook v4 chapter 10 (VLM).

Usage (python -I is preferred, but here matplotlib needs a user-site package so `python -P` is used instead):
  PYTHONIOENCODING=utf-8 python -P tools/v4_ch10_figs.py            # run everything
  PYTHONIOENCODING=utf-8 python -P tools/v4_ch10_figs.py --list     # list registered figure names
  PYTHONIOENCODING=utf-8 python -P tools/v4_ch10_figs.py --only 10_diag_attention   # name prefix filter

Slide pages themselves are rendered with  python -I tools/render_slides.py "<pdf>" Multimodal/textbook_v4/figures 10
This driver loads every sibling module tools/v4_ch10_figs_*.py (slide crops, paper-figure crops, matplotlib diagrams);
each module registers its figures with  @register('10_diag_name')  from v4_ch10_lib.
Paper PDFs are downloaded from arxiv.org into the OS temp dir on demand (network needed for 10_paper_* figures).
"""
import argparse
import glob
import importlib.util
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # needed because `python -I` does not add the script dir

import v4_ch10_lib as L  # noqa: E402


def load_modules():
    for path in sorted(glob.glob(os.path.join(HERE, "v4_ch10_figs_*.py"))):
        name = os.path.splitext(os.path.basename(path))[0]
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only", default="", help="run only figure names starting with this prefix")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    load_modules()
    names = sorted(n for n in L.REG if n.startswith(a.only))
    if a.list:
        print("\n".join(names))
        print(len(names), "figures")
        return 0
    fails = []
    for n in names:
        try:
            fig = L.REG[n]()
            if fig is not None:
                L.save_fig(fig, n)
        except Exception:
            fails.append(n)
            traceback.print_exc()
    print(f"done: {len(names) - len(fails)} ok, {len(fails)} failed {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
