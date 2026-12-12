# changelog_K_easy_08_2 (ch08_04, ch08_05, ch08_06)

Backups: parts\backup_round_k\ (same file names). v4_easy_check --dedupe: PASS for all three. Ratios are new/original characters.

## ch08_04_action.md - ratio 1.085, rewritten paragraphs: 11
- Strong rewrites: p11 intro (why a translation step is needed), inverse dynamics definition (comic-strip scene, one-line meaning of the equation, symbol glosses), block structure (one-line meaning of MSE), training-data paragraph, p12 execution stage (route-guidance scene), crop paragraph (two "H frames" paragraphs merged, duplicate H explanation removed), open-loop/closed-loop (eyes-closed walking scene, meaning of p^N, symbol gloss), design-choice paragraph (architect/work-crew scene with its limit, three costs split out).
- Light edits: gripper gloss, hand-calculation paragraph (subtraction sentence), Fig. 4 paragraphs.
- Left unchanged: p11 crop paragraph (line 15, except gripper gloss), block bullets, Sec. 3.2 quote paragraph, PyBullet paragraph, tables and self-check (exact claims).
- Suspected errors: none found.

## ch08_05_eval.md - ratio 0.990, rewritten paragraphs: 17
- Strong rewrites: metric paragraph (cooking-contest scene), table axes and baselines (behavior cloning explained in plain words), Seen/Novel ratio paragraph, environment and baseline setup, p14 photo (two paragraphs merged; the CLEVR caveat kept once in each of the two places that carried "확인 불가"), instruction decomposition (Lego scene), first-row crop (two paragraphs merged), p16 graph resolution paragraphs (duplicates merged), p16 zoom (two paragraphs merged), ablation increments, steering (waypoint scene, plain meaning of multiplying h), design-choice paragraph (study scene).
- Left unchanged: Fig. 3 and Fig. 7 paragraphs, ablation table, FAQ table, self-check.
- Suspected errors / oddities (wording left as is): the "정확도는 아래와 같다." sentence precedes two explanatory paragraphs and the table itself comes later; p16 slide bar for Novel Relation (about 41) vs Table 1 (46.1) is already flagged in the text.

## ch08_06_real_world.md - ratio 1.018, rewritten paragraphs: 14
- Strong rewrites: p17 intro, shows / does-not-show paragraph (recipe-video scene), original-image paragraphs (two merged), data-layers paragraph, p18 intro (two-students scene), p18 original-image paragraphs (two merged into one controlled-comparison paragraph), Fig. 8 pair paragraph, Fig. 9 paragraph, p19 conclusion (USB-connector scene; the limit of "universal" stays in the next paragraph), limitations (distillation and fully observed glossed).
- Light edits: metric glosses (CLIP, FID, FVD), Table 4 and Table 3 ratio explanations, plus sign meaning.
- Left unchanged: Table 4/Table 3 value paragraphs, Fig. 5, FAQ table, self-check.
- Suspected errors: none found. Unverifiable from the text alone: the baseline numbers quoted in the Table 3 paragraph (9.8, 5.3, 11%) were not checked against the figure.
