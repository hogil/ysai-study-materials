
## ch10_03_basic5_contrastive.md (agent easy-ch10-04)
- Backup: parts/backup_round_k/ch10_03_basic5_contrastive.md. Check: PASS (--dedupe). Size ratio new/original = 28373/27383 = 1.036 (chars).
- Rewritten paragraphs: about 22. Strong rewrite (everyday scene -> restatement -> term/formula, one-line meaning before formulas, symbol glosses after): intro, 5-1 (both), 5-2 (length), 5-3 (two towers), 5-4 (matrix game), 5-5 (softmax/t/InfoNCE, glosses for CE terms), 5-6 (temperature, gradient as conclusion -> intuition -> numbers), 5-7 (batch size + loss formula glossed), 5-8 intro, 5-9 intro and prompt design, 5-10, 5-11 (O/X quiz, sign convention conclusion first, softmax vs sigmoid as ranking vs pass line, b initial value), 5-12 intro and bag of words.
- Dedupe: every "이 그림을 보는 순서" paragraph was shortened (repeated caption sentences, "읽을 때는 ..." closers); the 5-11d/5-11e/5-11f walk-throughs lost duplicated chunked/sign-convention explanations (kept all numbers, tags and headings).
- Left unchanged: captions, figures, code blocks, table, self-check Q&A, the 5-3 implementation-numbers paragraph, 5-9 zero-shot steps/performance paragraph, 5-11 "실험과 쓰임" (dense facts, nothing to simplify).
- Suspected errors (wording left as is):
  1. 5-5: softmax of [0.8, 0.3, 0.1] without t is about [0.48, 0.29, 0.24]; the text says [0.46, 0.28, 0.23].
  2. 5-10 (and the 5-10 walk-through): "통신과 메모리가 N^2로 늘어난다" - memory for the logit matrix is N^2, but all-gather traffic grows roughly linearly in N.
  3. 5-8 caption of 5-8b: text says the paper code does not name the loss_i/loss_t axis direction; not verifiable here.
