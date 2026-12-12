# changelog K easy (strong) ch02 group E

Check: tools/v4_easy_check.py old(new) vs backup_round_k original -> PASS for all three files (numbers, backticks, images, headings, tags identical).

| file | rewritten paragraphs/lines | length ratio of changed lines (new/old) | whole file |
|---|---|---|---|
| ch02_11_sec10_conic.md | 19 | 1.23 | 1.10 |
| ch02_12_sec11_metrics.md | 18 | 1.11 | 1.07 |
| ch02_14_exam_glossary_appendix.md | 11 prose paragraphs + 36 glossary definitions | 1.20 | 1.05 |

## Method
- Everyday scene first (exam-answer-book, globe route, map of a school, ruler), then the concept term; one-line "what this formula says" before formulas; long sentences split; original sentences kept.
- No new numbers; "영" used instead of the digit 0 where a plain word was needed.
- 🌱/🔤/🧒 boxes, tables (except glossary cells), code blocks, figure lines, Q&A answers untouched.

## Passages left unchanged (and why)
- ch02_11: 10.2 symbol bullet list (lines 58-65, already symbol = plain words), slerp formula, tables (design choices, ablation), 핵심 정리/자주 헷갈리는 점/스스로 점검 (answers/summary lists).
- ch02_12: bullets of 핵심 정리/자주 헷갈리는 점, 스스로 점검 answers, 11.3 table, the 🧒/🌱 boxes.
- ch02_14: all exam/O-X/calculation/예상 질문 Q&A answers, 서술형 요점, 자주 틀리는 포인트 bullets (answer content), all tables other than the glossary, 강조 table, 슬라이드-절 대응 table, 더 읽을 거리 paper list, 해결된/남은 불확실성 bullets (fact lists).
- Glossary (table) cell definitions were rewritten at the lead's instruction (term column, digits and backtick spans preserved); note SPEC says tables stay fixed, so revert those lines from backup if undesired.
