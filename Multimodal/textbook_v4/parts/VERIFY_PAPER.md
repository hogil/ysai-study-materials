# Textbook v4 - round F: re-check (논문)-tagged numbers against the original papers. Output language: Korean.

READ-ONLY task. Do NOT edit, move or delete any existing file. Write ONLY your report file (path given in your task). No git add/commit. No sub-agents. No GPU. Use `python -P` (not -I) with PYTHONIOENCODING=utf-8 if you run Python.

## Goal
The textbook chapters (D:\project\YSAI-26-2\Multimodal\textbook_v4\NN_*.md) tag many claims with `(논문)`. Some were copied from a sub-agent's reading of the paper. For exam use, numbers must be right. For each assigned chapter:

1. Extract every line containing `(논문` that carries a checkable number (percent, score, dataset size, parameter count, step count, resolution, fps, hyperparameter, ablation table value, equation constant, year, count of items). Skip purely qualitative lines. (grep -n "(논문" then filter.)
2. For each such line identify which paper it refers to (the chapter's `더 읽을 거리` / nearby text names it; arXiv id if given).
3. Open the paper (tools: mcp__arxiv__read_paper / read_paper_section / search_paper_text / get_paper_latex; or mcp__fetch__fetch on arxiv.org/abs|html/<id>). Locate the number in the paper's text/table/figure caption. Prefer search_paper_text with the number or key phrase to jump to the place; do not read whole papers if search is enough. Cache nothing in the repo.
4. Classify each claim: OK (matches), MISMATCH (different number; give the paper's value and location, e.g. "Table 2", "Sec 4.1"), NOT FOUND (could not locate after reasonable search; say what you tried), AMBIGUOUS (version differences, rounding, different setting/table; explain).
5. Budget: ~40-60 papers' worth of lookups is too many; group claims by paper, check all number-bearing claims of one paper in one pass. If a chapter has more than ~70 such lines, check all HEADLINE numbers (results tables, main hyperparameters, dataset/model sizes) first and mark the rest `unchecked` in the report rather than guessing. Never invent a verification: if you did not see the number in the paper, it is NOT FOUND.

## Report format (Markdown, Korean), file given in the task
```
# 논문 수치 재대조: 장 NN
요약: 확인 대상 N줄 / OK a / MISMATCH b / NOT FOUND c / AMBIGUOUS d / unchecked e
## MISMATCH (먼저, 가장 중요)
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) |
## NOT FOUND / AMBIGUOUS
(같은 표)
## OK 목록
(줄 번호와 논문만 간단히)
## 확인하지 못한 논문 / 접근 실패
```
Every MISMATCH row must quote the paper's number exactly and name where you saw it. Final reply (under 6 lines): counts per category and the report path.
