# changelog_K_easy_06_3 (ch06 group 3, easy rewrite, SPEC_EASY2 strong + length rule)

Backups: parts\backup_round_k\ch06_05_sec4_dream_a.md, ch06_06_sec4_dream_b.md, ch06_07_sec5_6.md (originals, untouched).
Check: v4_easy_check.py --dedupe PASS for all three. Ratio = new/original characters (CRLF-normalised).

| file | ratio | rewritten paragraphs |
|---|---|---|
| ch06_05_sec4_dream_a.md | 1.040 | 15 |
| ch06_06_sec4_dream_b.md | 1.034 | 12 |
| ch06_07_sec5_6.md | 1.055 | 15 |

Method: scene/analogy first for the hardest paragraphs (dream definition, out-of-range warning, real-vs-dream learning, discounted return, h hand-off, exploit toy, compounding error, mode collapse, tau, curiosity, replay, capacity, Dyna, planning, bootstrap). The plain restatement was merged into the original sentence; no boxes added. Added "여기서 한 일" to the bootstrap calculation (6.265). Files stay CRLF.

Left unchanged (and why): tables, figure-reading paragraphs (슬라이드/논문 시각 묘사, 정보 밀도 높고 중복 없음), Table 2 number line (all values needed), 🎓 memos, self-check blocks, PlaNet/MuZero/DreamerV3 abstract summaries (only glossed in-line), section 6.5 cross-references.

Suspected errors (wording kept): 
- ch06_05 4.2: C input "[z, h] 288 / [z, c, h] 1,088" and C parameter count 1,088 for Controller coincide (1,088 params vs 1,088 input dim); and ch06_07 table says C is "867개" (CarRacing). Possibly consistent, but worth verifying against the paper.
- ch06_06 4.4: Fig.18 caption says the tau in mode-collapse discussion is "논문 4.5절" while other places cite 4.3절 for the same dream-training claims; section numbering of the paper may be mixed.
- ch06_06 Table 2 text "tau가 1.0 이상인 세 설정이 모두 이를 넘거나 근처다(868, 1092, 753)" vs self-check Q4 "해결 기준 750을 넘은 설정" lists 753 as above 750 (fine), but 820 comparison for 753 is "근처" (loosely stated).
