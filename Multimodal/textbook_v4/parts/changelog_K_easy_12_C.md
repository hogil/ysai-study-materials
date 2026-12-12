# changelog K easy 12 C (ch12_07_training.md, ch12_08_experiments.md)

Backups: parts\backup_round_k\ch12_07_training.md, ch12_08_experiments.md. Check: v4_easy_check.py --dedupe PASS for both.

## ch12_07_training.md
- ratio new/original (chars): 1.018 (21453 -> 21840 approx.)
- rewritten paragraphs: 25 (7.1 L16/18/20/22/24, 7.2 L39/41/43, 7.3 L81/83/87/95/102/106/111/117/119/130/132/138/142, 7.4 L189/200 by original line number)
- strong rewrites: Stage 1 purpose (index-table scene, merged duplicate "offline" sentence), what can go wrong (scene), why freeze (inks scene + toy kept), x/actor/critic diagram reading (split into list), actor Gaussian (one-line meaning, symbol glosses), beta dial, reference dropout (copying-student scene), critical-phase handover.
- left unchanged: table lines, algorithm 1 code block, loop bullets (Warmup/Rollout/Subsampling/Update), design-choice table, lecture-note quotes (CLOVA), self-check Q/A. Reason: tables/code/tags/quotes are fixed by SPEC or already short and plain.
- suspected errors (wording not changed): lecture note L26 says the freeze icon (snowflake) is in p28 Stage 2 encoder-decoder, while the text of 7.2 says the same (consistent, but CLOVA misrecognition is only an estimate); "알고리즘 1의 11행" (L134, L239) does not match the 7-step pseudo-code printed in 7.4 (the numbering refers to the paper's own algorithm line, not the Korean pseudo-code); sigma, beta, N_warm values are stated absent from the paper.

## ch12_08_experiments.md
- ratio new/original (chars): 1.017
- rewritten paragraphs: 18 (L22, 24, 35, 57, 64, 108, 143, 153, 191, 197, 201, 212, 242, 261, 272, 350, 379, 400 by original line number)
- strong rewrites: why critical phase = 1/6 matters (driving practice scene), error bars (meaning of "흔들림의 폭"), Wilson interval gloss, throughput = success rate x speed (quiz scene, "이 식이 하려는 말"), timestep unit (conclusion first), Q2 proof/non-proof (split into 3+3), histogram (class-grouping scene).
- merged duplicates: removed the repeated color-per-method sentence in L242 (colors already given in the per-bar list); the repeated "5-20 s = 250-1000 steps" arithmetic kept once.
- left unchanged: all tables, lecture-note quotes, figure captions of paper (English quotes), self-check Q/A, per-figure value listings (numbers fixed). 9.1 L216/L218 repeat the same per-time numbers at different precision (90/15 vs 89.6/15.4); kept both because the distinct values 89.6, 15.4, 35.5 appear only in L218.
- suspected errors (wording not changed): body says "50% 감소" for RL-token ablation while graph gives -60 to -72% (already flagged in the text); Base success rate 98.0 in 9.1 vs 98.1 in 9.2 vs 98.2 in Fig. 8 (different figures, rounding); Fig. 8 caption-based "절반이 모든 시연보다 빠르다" vs 47% (already flagged in text).
