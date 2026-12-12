# changelog K easy 11 D (easy-ch11-D)

Backups: parts\backup_round_k\ (same names). Checker: v4_easy_check.py --dedupe, all PASS.

| file | ratio (new/orig chars) | rewritten paragraphs |
|---|---|---|
| ch11_06x_wam_extra.md | 1.085 (2379 -> 2582) | 7 (5.10 scene + equation lead-in, 5.10 closing, 5.11 lead/closing, 5.12 lead + closing) |
| ch11_06z_lingbot_ablation.md | 1.067 (1866 -> 1991) | 5 (ablation analogy, items 1-3 merged restatement, init scene, sample-efficiency lead) |
| ch11_07_fastwam.md | 1.023 (28277 -> 28928) | 17 (intro scene; 6.1 input groups and loss with symbol glosses; 6.2 single-pass scene, train/infer match, text path; 6.3 denoise walk scene, per-step attention, read-only cache; 6.4 mask lead, column reading, design points; 6.5 diagram reading; 6.6 latency; 6.7 table/SE; 6.8 critical reading; 6.9 three stages) |
| ch11_07x_fastwam_extra.md | 1.04 (2014 -> 2095) | 4 (toy A scene + merged closing, toy B scene + merged explanation) |

Duplicates merged (no information lost): 6.6 "x4 vs x3 summary" paragraph (same numbers/claims already in the earlier 810/190, 580/190 paragraph) and the repeated "p30 picture same as p29" sentence; 6.7 duplicated "rule 1/rule 2" lines folded into one sentence, SE sentence dedup; 6.8 repeated "p32 table is same as p31" sentence; 6.9 repeated highlight sentence.

Left unchanged (already plain or must stay exact): all tables, figure captions, code/equations, lecture memos (🎓), self-check Q&A, 6.11-6.12 lists, 6.4 grid reading of the 5x5 mask (only a one-line row/column meaning added).

Suspected errors (wording left as is):
- 6.1 intro says "5절 끝의 p24-p25 주장을 이 논문이 검증한다" while 6.8 later says the slide's depth-of-attention claim has no experiment; not contradictory but the verification scope is only the co-training vs test-time imagination split.
- 6.3 table: after 10 steps x goes 0.80 -> 0.20 with v=0.6, delta=0.1 gives 0.06 per step; table is consistent. Fine.
- 6.6 says "이 로봇의 제어 주기를 명시하지 않아 30/50 Hz 가정" (author assumption, tagged 일).
- 6.9 "Motus 1점 이내" uses 97.7 vs 97.6, ok; LingBot-VA 98.5 vs 97.6 is 0.9, ok.
- 6.7 item 2: 0.4-0.9 point differences in LIBERO include Joint 98.5 - Fast-WAM 97.6 = 0.9; IDM 98.0 - 97.6 = 0.4; ok.
