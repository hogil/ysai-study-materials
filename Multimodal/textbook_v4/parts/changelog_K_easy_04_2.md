# changelog_K_easy_04_2 (ch04 group 2: 03 veo_b, 04 veo_c, 05 vb_arch)

Register kept as is (~다 plain). Sizes are character counts. Backups in `parts\backup_round_k\` (same names). v4_easy_check --dedupe: PASS for all three.

## ch04_03_sec2_veo_b.md
- Ratio: 12684 -> 12976 = 1.023
- Rewritten paragraphs: 12 (edge-detection reading with tracing-paper scene; segmentation difficulty with coloring-book scene; raw-image note shortened; success-rate with free-throw scene; segmentation quantitative eval with IoU / class-agnostic glosses; Fig. 4 reading with "keep editing a right answer" scene and merged best/last repetition; rigid-body reading; soft-body reading with scarf scene; style-transfer filter scene; colorization scene; manipulation quantitative eval with connected-component and chance glosses; Fig. 5 reading, duplicates merged).
- Left unchanged: slide descriptions (p9, p10, p11 "슬라이드가 보여 주는 것"), "더 읽기" perception list, "왜 편차가 큰가", Modeling extra tasks, raw-image notes for p10/p11, Fig. 6 reading, lecture memos, self-checks, "자주 헷갈리는 점". Reason: caption/number transcription or already plain.
- Suspected errors (wording left): (1) p9 slide text says 0.33 for segmentation is "12번 중 4번"; consistent. (2) The Fig. 5 paragraph says "0.93/0.63" while the preceding text says 93%/63%; consistent. None found.

## ch04_04_sec2_veo_c.md
- Ratio: 15945 -> 16190 = 1.015
- Rewritten paragraphs: 10 (CoT "why steps help" with 26+35 scene first; maze figure axis-scale reading; maze setup with ball-to-exit scene; "정직한 해석" conclusion first; Fig. 8 mirror scene; Fig. 9 analogy rule gloss and merged reading order; pass@k exam analogy; limit 1 (frame as answer sheet); Fig. 62 depth-failure merged duplicate closing sentences; 2.7 item 1 "zero-shot" with prior-practice student scene).
- Left unchanged: CoT standard-vs-CoT cell-by-cell reading, "두 문제를 섞지 말자", results table and its erratum note, toy maze/bar-chart paragraphs, p13 bar-graph task list, Fig. 63 reading, prompt-tips list, self-checks, 2.7 items 2-5 and closing line.
- Suspected errors (wording left): (1) Maze table row "irregular, Gemini I2T: 0 근처" vs the original's own erratum note; left as is. (2) The p12 section says Veo 3 irregular 75 vs Nano Banana 0 and the symmetry paragraph says "Veo 2 shapes best 20, 나머지 0", consistent with the later bar chart. (3) Fig. 8 text "random 28" for Nano Banana is a single value while shapes lists "37(best, last)"; left.

## ch04_05_sec3_vb_arch.md
- Ratio: 15357 -> 15878 = 1.034
- Rewritten paragraphs: 11 (section lead sentence on what GenCeption does; decode diagram with map-color scene and "decode = turn color back into the answer"; Vision Banana training with "low-ratio mix" lead and fixed awkward advantage sentence; radar chart one-line meaning; depth encoding with route-map scene; depth-power formula as meaning -> formula -> symbol gloss; block-diagram reading with pot-and-plates scene; Fig. 4 caption commentary shortened; sign-flip as conclusion -> reason -> "여기서 한 일"; "feature extractor" plain restatement; diffusion vs feed-forward with sketch-redrawing scene).
- Left unchanged: slide descriptions (p15, p16), left diagram readings, Table 1, Vision Banana limits, input/output block lists, block table, three-modification quotes, design-choice bullets, self-checks, "자주 헷갈리는 점". Reason: transcription of slide/figure labels, table content, or already stepwise.
- Suspected errors (wording left): (1) Section 3 header says arXiv 2607.09024 submitted 2026-07-10 and Vision Banana is arXiv 2604.20329, which cannot be verified here. (2) "-v = x0 - epsilon" sign-flip argument is the author's own derivation and is marked (추정); I left it. (3) The depth-encoding line says f(d) maps to [0,1) while the first paragraph says d from 0 to infinity; consistent. (4) Original table row "VAE encoder 81x480x832x3 -> 21x60x104x16" vs self-check later use 21 x 30 x 52 = 32,760 tokens: different stages (latent vs patch tokens), original wording left.
