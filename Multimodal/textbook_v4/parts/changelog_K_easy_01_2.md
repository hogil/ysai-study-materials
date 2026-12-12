# changelog K easy 01_2 (ch01 group 2)

Backups: parts\backup_round_k\ (same file names). Checker: `python -P tools\v4_easy_check.py <backup> <new> --dedupe` PASS for all three. Ratio = new chars / original chars.

| file | ratio | rewritten paragraphs | check |
|---|---|---|---|
| ch01_04_sec2_rule_data.md | 1.0168 (9923 -> 10090) | 20 | PASS |
| ch01_05_sec3_disc_gen.md | 1.0296 (11784 -> 12133) | 22 | PASS |
| ch01_06_sec4_diffusion_a.md | 1.0237 (12958 -> 13265) | 24 | PASS |

## Method
- Everyday scene or plain restatement merged into the original sentence (not stacked); no new boxes created.
- Duplicates merged, information kept: ch01_04 (expert-system definition, 2^n combinations, threshold toy and precision/recall toy reordered and linked); ch01_05 (the two "숫자로 들어가는 길" passages joined, probability-vector sentence shortened); ch01_06 (two entropy/time-reversal paragraphs merged into one, the "왜 합격" style repeats removed).
- Sections reordered: ch01_04 2.1 (규칙 구조 -> 아직 쓰이는 곳 -> 한계 -> p12 토이 -> 정밀도/재현율 -> 특징).

## Passages left unchanged and why
- Quoted slide text, label lists, tables, code-like backtick spans, 🎓 notes, "자주 헷갈리는 점", "핵심 정리", "스스로 점검" answers: spec says never change.
- Lecture-transcript paraphrases (강의, mm:ss) and the score/Langevin numeric blocks (ch01_06 4.3 table, 도식 설명, 한 걸음 계산): already number-by-number; only a one-line plain gloss added.
- p.22 raster description and p.24 crop a/b descriptions (ch01_06): slide-structure descriptions, kept to preserve figure details.
