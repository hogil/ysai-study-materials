# changelog_K_easy_11_C (easy rewrite, ch11 group C)

Backups: parts\backup_round_k\ (ch11_05_pi0, ch11_05x_pi0_extra, ch11_05y_pi0_params, ch11_06_wam). Check: v4_easy_check.py --dedupe PASS for all four.

| file | size ratio | rewritten paragraphs |
|---|---|---|
| ch11_05_pi0.md | 1.051 (20371 -> 21418) | 17 |
| ch11_05x_pi0_extra.md | 1.034 (3538 -> 3660) | 3 |
| ch11_05y_pi0_params.md | 1.037 (1933 -> 2005) | 2 |
| ch11_06_wam.md | 1.012 (31743 -> 32136) | 22 |

## ch11_05_pi0
Rewritten: 4.1 (reasons, 256-bin quantization in plain words, 50 Hz in plain words, professor contrast split into short sentences), p13 robot paragraph (DoF explained, padding-to-largest-size scene), 2.6B vs 3B (which part each number counts), Fig. 3 caption paraphrase, flow matching loss (meaning line before, symbol glosses after), 4.5 reading guide (two-department scene), 4.5 gains/costs, weights-merge paragraph, 4.6 "periodic attend" (twice), mask rule (info flows only forward), text-to-action path, mask gains/costs, KV cache scene (problem sheet / answer sheet), cache size, cost-calculation intro, 73 ms paragraph, 4.9 experiments.
Left unchanged: all tables, all code/figure lines, all lecture memos (4.2, 4.5, 4.6, 4.7), 4.8 freeze discussion (already explicit; wording is evidence-heavy), 4.10 table, 4.11, self-check, the beginner commentary after the 4.6 memo (already plain).
Suspected errors (not changed): 4.7 says FLOP-based prefix share is 93%, while 4.13 (ch11_05y) computes 92%; the two roundings come from different FLOP inputs (2.6B vs 2.51B).

## ch11_05x_pi0_extra
Rewritten: pretraining vs post-training (cook scene, removed duplicated "(pre-training)"), pi0 vs pi0-FAST (one framing sentence), 50 Hz numbers (three-way comparison laid out as separate sentences).
Left unchanged: tables, language-following, tier and long-task paragraphs (already plain lists).

## ch11_05y_pi0_params
Rewritten: intro (shop-sales scene for parameter counting), embedding note. Table and the five conclusions kept as is.
Suspected error: the paper's `num heads=18` is already flagged in the text as likely confused with depth (left).

## ch11_06_wam
Rewritten: 5.1 training-signal (exam-question framing), representation entanglement, 5.2 latent token meaning, p18 lecture sentence split (and a duplicate "preview" sentence merged away), VAE latent toy calc (patchify step written out), Joint design meaning, Joint train/inference mismatch, "joint training vs joint generation" (recipe/cooking scene), IDM figure paragraph (split sentences), IDM train-test gap (answer-key scene), eq (8) (meaning line, symbol list), "why video first" (two stages in plain words), inverse dynamics (before/after photo scene), eq (9) (meaning line, symbol list), IDM role/risk, dual-stream sentence, Noisy History Augmentation (blurry-photo scene), p24-p25 "생성한다" memo (practice game vs real game), caution list, p25 intuition (merged into the 5.7 intuition above it), 5.8 train-test sentence (replaced by a pointer to 5.5 since 5.5 already explains it; numbers 0.5 and 4.1 kept).
Left unchanged: all tables, lecture memos, figure descriptions of p19-p23 (their backtick labels must stay and are listed once in each of two paragraphs), 5.6.2 block list and table, experiments paragraph, 5.9, self-check.
Suspected errors (not changed): (1) 5.4 "Joint ... 가장 느리다" while 5.5 says IDM is slowest (810 ms vs 580 ms); the first sentence should probably read "느리다" without "가장". (2) 5.2 "그림은 세 장만 그렸지만" vs text elsewhere describing different K values (3, 4); consistent as a simplification, only noting. (3) The LingBot-VA noisy-history integration bound inconsistency (s=0.5 vs 0.6) is already flagged in the text as a paper-internal inconsistency.
