# changelog_K_easy_09_2 (ch09_02, ch09_03, ch09_04)

backup: parts/backup_round_k/ (all three). check: v4_easy_check.py --dedupe PASS for all three.

| file | ratio (new/orig chars) | rewritten paragraphs |
|---|---|---|
| ch09_02_syncphony.md | 1.014 | about 11 (2.1, 2.2.0, 2.2.1b rewritten as 4-item list, 2.2.1c, 2.3, Pyramid figure, 2.4 QKV, 2.4.1 x3, 2.4.2, 2.5, 2.6) |
| ch09_03_motionloss.md | 0.997 | about 17 (3.1 x2, 3.2.1, 3.2.3, eq (1) lead-in, eq reading merged 2->1, motion-map figure merged 3->1, 3.3.1 conclusion->intuition->steps, 3.3.2, toy lead-in, 3.3.4, 3.3.5, 3.3.6, fig 6 reading merged 2->1, 3.4) |
| ch09_04_asg.md | 1.089 | about 17 (4.1 example + zoom list, 4.2, 4.3 equation meaning/symbol glosses/'여기서 한 일'/핵심 포인트, 4.4, 4.5, 4.6 x4, 4.7, 4.7.1) |

Merged duplicates (no info lost): ch09_03 p8 right-top photo paragraph folded into the crop_b motion-map paragraph; the two fig-6 reading paragraphs merged; the two eq (1) reading paragraphs merged.

Left unchanged: all tables, code/equations, image lines, headings, self-check Q/A, 🎓 note, slide/paper quotes (exact wording needed); ch09_02 2.2.2 step list, 2.2.3 bullets 2-4, 2.4.2 bullets, 2.8-2.9 (already short and plain).

Suspected errors (wording left as is):
- ch09_03 3.3.2: "답은에 있다." is a broken sentence (missing words before 에).
- ch09_03 3.3.3 toy B has a meta note ("이전 판에는 ... 바로잡았다") that reads like an edit log inside the text.
- ch09_02 2.4: Syncphony paper says 3D RoPE while Pyramid Flow says 1D RoPE on time (already flagged in text as 확인 불가).
- ch09_02 2.8 item 3 vs 2.4.2: 44.1kHz/25fps = 1,764 (correct); no error found there.
