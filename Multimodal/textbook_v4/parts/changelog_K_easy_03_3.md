# changelog_K_easy_03_3 (ch03 group 3: 03a, 03b, 03c)

Register: ch03 body is 합니다체, kept as is. Sizes are character counts. Backups in `parts\backup_round_k\` (same names). v4_easy_check --dedupe: PASS for all three.

## ch03_03a_part2_text_image.md
- Ratio: 13361 -> 13798 = 1.033
- Rewritten paragraphs: 17 (intro 7.1 line 7, 7.1 trade-off sentence, bottom-reference paragraph (trimmed duplicate of the table), 7.2 sparse/dense + orchestra analogy (analogy moved before the terms), 7.3 rewriter (restaurant scene, "distribution" glossed, "search not instruct" restated), prompt-rewriter meaning, training-free wording, 7.4 mask strip (exam-sheet analogy), 7.4 meaning ("Cheap to add" two senses), I2V concat paragraph (one-line meaning + symbol glosses), count example lead, 7.5 p29 description (split), interpretation (everyday scene), merged the two "look again" paragraphs into one).
- Deleted: 1 duplicate paragraph (7.5 "사진을 한 번 더 자세히 보면"), its content merged into the preceding paragraph.
- Left unchanged: self-checks, tables, tag/lecture-memo lines, 7.1 usage-flow example (already example-first), 7.2 axes list, 7.4 slide bullets and figure reading, 7.5 "confusing points".
- Suspected errors: none found. Note only: "FLF" (first and last frame) is used in the 7.4 count paragraph without definition, as in the original; left. The "121프레임 ... 마지막 latent 한 칸이 4프레임" claim is marked (필자의 추정) in the original; left.

## ch03_03b_dense_structure_traj_intro.md
- Ratio: 9096 -> 9545 = 1.049
- Rewritten paragraphs: 8 (8.1 slide description split; "왜 안 되나" taxi scene; numeric example with symbol gloss; ControlNet definition with chef/apprentice scene and its limit; merged Fig. 2 reading paragraphs; zero-conv as conclusion -> speaker volume intuition -> steps + "여기서 한 일"; frame-by-frame alignment scene; 9.1 encode/inject parcel analogy and "trajectory" plain definition).
- Deleted: 1 duplicate paragraph (the second Fig. 2 reading, merged into the first).
- Left unchanged: 8.1 three-question list, sparse->dense paragraph, 8.2 slide description, professor's definition paragraph, trade-off paragraph, tracks/density paragraphs, demo warning, all self-checks. Reason: already plain or number/definition heavy; budget kept for harder passages.
- Suspected errors: none.

## ch03_03c_motionprompting_wanmove.md
- Ratio: 19262 -> 19909 = 1.034
- Rewritten paragraphs: 13 (Motion Prompting intro sentences split; merged the two equation-reading paragraphs (p, v) into one with a one-line meaning first; encoding procedure with theater-seat scene, symbol gloss and analogy limit; toy figure description placed before the "three points"; sparse-count lead; Fig. reading split; ControlNet-fit transparency-film line; Wan-Move equation lead and symbol gloss; "why it works" as conclusion -> intuition -> reason; count lead; training-setup lead; results conclusion first).
- Deleted: 1 duplicate paragraph (the separate p-equation reading), merged into the first.
- Left unchanged: checklist, comparison frame, slide readings of p36/p38/p39, training observations, metric numbers paragraph, comparison table, self-checks, "confusing points". Reason: figure/number reading that is already stepwise, or table content that must not change.
- Suspected errors (wording left as is): (1) 9.5 text says Wan-Move "Noisy feature(uncond)/Condition feature(cond)" labels are the professor's annotation and not CFG; the original already carries an erratum note. (2) 9.4 count example "21 latent frames x 60 x 104 = 131,040" and "210/131,040 = 0.16%" are consistent; but the 9.2 count says tracks fill "810 cells" assuming each track is visible in all 81 frames (stated as example). (3) In 9.3, the Original T2V figure uses Stable Diffusion block names for Lumiere; the original already flags this as (필자의 추정).
