# changelog K easy 01-1 (ch01 group 1)

Backups: parts\backup_round_k\ (4 files, no overwrite). Check: v4_easy_check.py --dedupe PASS for all four.

| file | orig chars | new chars | ratio | paragraphs changed (of total) |
|---|---|---|---|---|
| ch01_00_front_basics_a.md | 6818 | 7019 | 1.030 | 14 / 33 |
| ch01_01_basics_b.md | 7463 | 7339 | 0.983 | 17 / 27 |
| ch01_02_basics_c.md | 7089 | 7155 | 1.009 | 15 / 27 |
| ch01_03_sec1_admin_intel.md | 15400 | 14310 | 0.929 | 30 / 52 |

Method: everyday scene first (vending machine, cookie cutter, phone autocomplete, summary-and-rewrite, restaurant order, travel timetable, phone book), equation meaning line + symbol gloss (chain rule, GAN objective, CFG, VAE mu/sigma, P(output|input)), duplicated figure explanations (the `<!--adds:...-->` paragraphs repeating the preceding caption paragraph) merged into one, `<!--adds-->` marker lines kept in place. No new numbers, no emoji boxes created, no figures/tables/headings/tags touched.

Left unchanged:
- ch01_00 front `## 이 장의 목표와 읽는 법` bullets 3-4 (reading guide / tag legend: reference text, only bullet 1-2 lightly simplified).
- ch01_00 "자주 헷갈리는 점", "스스로 점검", "핵심 정리" boxes (spec: keep as is).
- ch01_01-02 `(논문 ...)` figure captions (Fig. 4 VAE, Fig. 1 GAN, Fig. 2/3 LDM, Fig. 2 CFG): paper-fact descriptions, only merged/trimmed duplicates.
- ch01_03 p3/p4 plan-table list, p5 image list, p6 dictionary-screen description, 평가/출석 paragraph and 🎓 memo: transcription facts with 확인 불가 / timestamps, wording kept.
- Derivations: none in these files (no step-by-step proofs), so no "여기서 한 일" lines were added; KL numeric example (ch01_01) left as one line to avoid adding the intermediate values that are new numbers.
