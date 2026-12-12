# changelog_K_easy_10_02 (easy-ch10-01)

## ch10_01_basic3_transformer.md
- Backup: parts\backup_round_k\ch10_01_basic3_transformer.md (newly created; round_a and round_j backups were left untouched).
- Check: v4_easy_check.py --dedupe PASS (272 distinct numbers, 385 distinct backtick spans, 27 images, 30 headings, 85 tags all kept).
- Size ratio: 46,736 -> 48,870 characters = 1.046 (limit 1.10).
- Rewritten paragraphs: 36 whole paragraphs (a: 3, b: 5 including the step-by-step lines, sqrt(d_k) 2, cost 1; c: 3; d: 10 including the RoPE derivation; e: 6; f: 5; g-h: 3; i: 3; j: 3) plus 8 one-line insertions.
- Method: everyday scene first (whisper game vs meeting for RNN/attention, glasses for multi-head, swivel chairs for RoPE, dice for sqrt(d_k), voting for softmax and masks, answers beside exam questions for causal mask, dictation for teacher forcing, drawer for KV cache), plain restatement merged into the original sentence, "여기서 한 일" lines on the 3-token toy steps and the RoPE derivation (conclusion -> intuition -> steps), symbol glosses as a list after the loss formula.
- Merged to save length: the "이 그림을 보는 순서 (일)" paragraphs for B-1, B-5, B-8, B-11 were shortened where they only repeated the figure caption (tags and every number kept).
- Left unchanged and why: line 3 and the map (already plain), tables, code blocks, captions, the Table 1 / quote sentences with `(논문)` (exact citations), B-13 and B-14 figure-reading paragraphs (little duplication), parameter-count and KV-cache arithmetic (numbers only), self-check Q1-Q6 and the closing section (answers must stay identical).

## Suspected errors (wording left as is)
- B-8 "이 그림을 보는 순서": says "4 x 4 히트맵", but the example has 3 tokens (3 x 3 matrices); also B-1 uses 4 tokens, so the "4 x 4" may be copied from another example.
- B-11 text says the position difference is "모두 1" for (1, 0) and (4, 3), while the table lists n-m = -1 (sign only).
- Self-check Q5 answer: "KV head가 query head 28개의 1/7" while the section text says Qwen2-VL is "Vicuna-7B의 약 1/9" (different comparisons, both appear consistent: 4/28 = 1/7 vs 56 KiB / 0.5 MiB), noted only for clarity.
- Section (b) says SwiGLU "행렬이 세 개라서 ... 안쪽 차원 m을 (2/3) x 4d로 줄인다" and "(1,0) 점수 3.098" vs table 3.0981 (rounding only).
