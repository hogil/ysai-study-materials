# changelog_K_easy_14_B (ch14 group B, round K easy rewrite)

Backups: parts\backup_round_k\ (same names). Check: v4_easy_check.py --dedupe PASS for all four.

| file | size ratio | rewritten paragraphs | line endings |
|---|---|---|---|
| ch14_13b_a_sec3.md | 0.9989 | 15 (p13 status, setup, averaging, two crop notes, p37, reflow scene+algorithm, p39, cycle, 1D sim, p40, p41, p42, IVD, limits) | LF |
| ch14_14_a_sec4.md | 1.0619 | 9 (intro, p15 slide reading and method, Bayes derivation, implicit classifier, gradient derivation, CFG numbers, flow-matching CFG, CFG diagram) | LF |
| ch14_15a_a_sec5.md | 0.9864 | 7 (why freeze, component list, mapping network, TRS loss, p19 pipeline list, raw pipeline, SVD figure) | LF |
| ch14_15b_a_sec5.md | 1.0247 (CRLF-normalised) | 5 (p20 logic, p27 original, rewriter distribution, first-frame prediction, mask input) | CRLF kept (53/53) |

Style: everyday scene first (crossroads guide for averaging/uniqueness, menu translator for rewriter, blank page vs started drawing, coffee sugar difference for CFG, tall-people ratio for implicit classifier, painter + assistant for freezing); derivations as conclusion -> intuition -> steps with "여기서 한 일"; formula meaning sentence before formulas; plain restatement merged into the original sentence. Duplicates merged: 13b p13 raw / p39 panel recap / p40 / p41 (two 확인 불가 mentions kept because tag counts must match) / p42 recap; 14 CFG diagram recap; 15a pipeline step list vs "막으려는 실패" paragraph, SVD figure recap; 15b rewriter colour recap and distribution caveat.

Left unchanged (already plain or fragile): 13b p14 status and four-panel paragraph, 1-rectified pros/cons, lecture notes, summary, 헷갈리는 점, self-check; 14 p15/p16/p17 status lines, p28 slide paragraph, drawbacks, p17 U-Net reading, 1D toy paragraph, summary/self-check; 15a intro, p18 slide-reading, p9/p12/p13 crops, limitations, attention-pattern figure, four-axis map, funnel, notes; 15b status lines, p25 What x when map, raw28 mask paragraph, p29 photo paragraph, I2V diagram, notes.

Suspected issues (wording kept):
- 13b L17 (crop of p13): original says "기호 v와 u가 섞여 나오는 것도 정리해 두자" but never explains it; I kept it as "유의하자" without adding a claim.
- 13b: "세 번째 성질(주변분포 보존)"의 "두 계열이 매 시각 같은 점 구름을 만든다"는 이상적 학습 가정이 본문에서 p42 단락에서만 명시됨 (unchanged).
- 14 intro: original had duplicated "1장 기초 5(-> 1장 기초 5)"; collapsed to one reference (same numbers).
- 14 p17: `w` in noise-prediction CFG (1+w) vs flow CFG (w) differ, already flagged in original.
- 15a L67 original: "단위 10^7" histogram axis and SVD 4.2x ratio kept as written; not verified against the paper.
