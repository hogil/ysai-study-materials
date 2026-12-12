# changelog_K_easy_07_1 (ch07 group 1, easy rewrite)

Backups: parts\backup_round_k\ (ch07_00..03, copied before editing). Check: `python -P tools\v4_easy_check.py <backup> <file> --dedupe` PASS for all four. Ratio = characters, new/original.

| file | ratio | rewritten paragraphs |
|---|---|---|
| ch07_00_intro_basics.md | 1.054 (7292 -> 7688) | 15 |
| ch07_01_sec1_background.md | 0.993 (14438 -> 14340) | 16 (+1 merged: "아주 쉬운 비유" folded into "왜 이 장이 월드 모델 바로 뒤에 오는가", tag "(일: 비유)" kept) |
| ch07_02_sec2_causal_tf_lm.md | 1.035 (8195 -> 8482) | 9 |
| ch07_03_sec3_tf_df.md | 1.025 (10508 -> 10771) | 12 |

Method: everyday scene or plain restatement merged into the original sentence (not stacked); equations kept, with a one-line meaning before and symbol gloss after where missing (ch07_00 diffusion loss, ch07_03 `!=`); "결론부터" first for the hard calculations (1.4 mismatch numbers, 2.1 softmax, 3.1 TF vs initial form, DF one-step). No new numbers or claims; no new boxes.

Passages left unchanged and why
- All 슬라이드 읽기 / 슬라이드가 보여 주는 것 descriptions (1.1-1.6, 2.1-2.2, 3.1-3.3): pure transcription of the slide, already plain; rewriting would only add length.
- 자기 점검 Q/A, 자주 헷갈리는 점 tables, 🎓 강의 메모 blocks, code/equation blocks: fixed by spec.
- 3.2 "DF의 다른 쓰임" and 3.3 five-sentence/diagram paragraphs (the latter only lightly condensed): content-dense, length budget.

Suspected errors (wording left as is)
- ch07_01 1.1: "다만 비디오 DiT는 5절의 기초에서 봤듯..." likely means 기초 5 (not 5절); left.
- ch07_01 1.6: original "세 가지가 서로 당기는 힘이 있다" lists only two things (quality vs streaming); I wrote "이 둘이 서로 당기는 힘이 있다" (number word only), no technical change.
- ch07_01 1.2: "슬라이드 앞의 AR 이미지에서는" is awkward/unclear; left.
- ch07_01 1.4: "프레임 7장 / 화살표 5개 / 5프레임" inconsistency is stated by the original text itself as a diagram convenience; left.
- ch07_02 2.1 Q1: journey row sum 0.99 vs "합 1" statement elsewhere (rounding; original notes it); left.
- ch07_00 기초 2: the 1560-token / 32,760 computation depends on remembered Wan2.1 settings (original already flags it as (일) and unverified).
