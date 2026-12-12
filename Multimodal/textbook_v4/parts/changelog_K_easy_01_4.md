# changelog_K_easy_01_4 (ch01 group 4, strong easy rewrite, length rule 1.10x)

Backups: backup_round_k/ch01_11_sec8_style.md, ch01_12_sec9_cn_personal.md, ch01_13_sec10_video3d.md
Checker (--dedupe): all three PASS. Ratio = new chars / original chars.

| file | ratio | rewritten paragraphs |
|---|---|---|
| ch01_11_sec8_style.md | 1.027 | 17 (+2 one-sentence edits) |
| ch01_12_sec9_cn_personal.md | 1.058 | 9 |
| ch01_13_sec10_video3d.md | 0.996 | 12 |

Method: everyday scene first (식당 주문, 화가+참고 그림집, 골조/마감, 전학생 이름, 밑그림), plain restatement merged into the original sentence, equations with one-line meaning before and symbol glosses after (VSP attention, ControlNet y_c), conclusion-first for "왜 일부 층만 바꾸는가". Duplicates merged: 8절 p40c/p42c summaries trimmed; 9절 DCO merge sentence kept once (58 trimmed); 10절 pyramid abstract no longer repeats the cascade/flow-matching link, p52 diversity remark kept once (58). No boxes added; no numbers/tags/images/headings changed.

Left unchanged (and why):
- ch01_11: image-description paragraphs (lines 9, 24, 26, 30, 48, 65, 83, 87, 102, 109, 126), the 8.5 award paragraphs (145, 147): they describe slide contents already in plain words; 54 (library analogy) and 59/61 (step list, cost): already everyday-first.
- ch01_12: figure-reading paragraphs (9, 23, 33, 44, 48, 62), DreamBooth cost/eval (36, 38), table-reading 77: already plain or purely descriptive; changing risks losing slide facts.
- ch01_13: slide-description paragraphs (13, 29, 43, 80), 21, 25, 54, 72, 84: already plain; 80 states the "4D = 3D + time" gloss directly.
