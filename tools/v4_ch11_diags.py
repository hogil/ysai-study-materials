#!/usr/bin/env python
"""Driver: python -I -X utf8 tools/v4_ch11_diags.py [name ...]  -> writes Multimodal/textbook_v4/figures/11_diag_*.png
(Also run tools/v4_ch11_figs.py for slide crops and paper figures.)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site  # python -I hides the user site; matplotlib needs `packaging` from it
if site.getusersitepackages() not in sys.path:
    sys.path.append(site.getusersitepackages())
import v4_ch11_lib as lib
import v4_ch11_diags_a  # noqa
for _m in ("v4_ch11_diags_b", "v4_ch11_diags_c", "v4_ch11_diags_d"):
    try:
        __import__(_m)
    except ModuleNotFoundError:
        pass
only = set(sys.argv[1:]) or None
for name, fn in list(lib.REG.items()):
    if only and name not in only:
        continue
    fn()
