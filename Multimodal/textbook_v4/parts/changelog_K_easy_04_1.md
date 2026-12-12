# changelog K easy ch04 group 1 (SPEC_EASY2, strong + length rule)

Backups: parts\backup_round_k\ (ch04_00_intro_basics_a.md, ch04_01_basics_b.md, ch04_02_sec2_veo_a.md). v4_easy_check --dedupe PASS for all three. Ratio = new/original characters (Python len, CRLF normalized).

## ch04_00_intro_basics_a.md
- Ratio 1.032 (9972 -> 10288). Rewritten paragraphs/lines: 17 (goal bullet, 1.1 intro, term list items 2 and 4, p.2-3 diagram text, task-table intro, dense/sparse paragraph, three requirements, why-video paragraph, ladder diagram, iterative denoising, 50-step vs 1-step diagram, shape calculation).
- Method: sentence splitting, plain gloss merged into the original sentence (forward pass, dense/sparse, iterative denoising, zero-shot as an exam), one-line "why" before concepts. No new numbers, no new 🌱/🔤/🧒 boxes.
- Left unchanged: tables, code-free figures, 🎓 box, self-checks, 자주 헷갈리는 점 box, VAE/DiT/ZIP and TV-screen glosses (already plain), 2.2 loss-target list (already short).
- Suspected errors (wording kept): none certain. Note line 116 "+1" rule and channel 16 are already marked 추정/확인 불가 in the source.

## ch04_01_basics_b.md
- Ratio 1.001 (15897 -> 15914). Rewritten paragraphs: 17 (pass@k with shot analogy and formula gloss, pass@k diagram, best/last frame, normal-RGB diagram, 1.1 "한 걸음 더", comparison exercise, thought experiment, rebuttal, slide rhetoric (merged with the slide description above it), practice exercise, requirement 1, timeline diagram, why-generation, authors/positioning, exact meaning of zero-shot).
- Method: merged duplicates (strikethrough description, thought experiment overlapping the employee analogy), split long sentences, added short glosses (표준오차, 법선, rewriter). Same analogy (single "만능 직원") kept once.
- Left unchanged: metric table, definitions in 4.1-4.3, self-check lists, 1.2 slide description and the term list (already plain), 🎓 boxes, final 자주 헷갈리는 점 box. Because savings from merged text paid for the added glosses, some paragraphs (1.2 table remarks, 1.4 comparison table) were not touched.
- Suspected errors (wording kept): 1.1 says "목표가 같아도 ... 모델 하나의 출력을 다음 모델의 입력으로 바로 이을 수 있다" is presented as general fact (일), OK; 3.1 pass@k independence claim is already flagged as an upper-bound approximation. In 1.4 the claim "Veo 2 as comparison" appears only in self-check answer. No contradictions found.

## ch04_02_sec2_veo_a.md
- Ratio 0.991 (10154 -> 10067). Rewritten paragraphs: 13 (opening, setup intro, task prompt item, 4-frame paragraph, original-image paragraph (duplicate "문제 전체" statement merged), pipeline diagram, Fig. 3 reading, why-video, common misconceptions, hierarchy intro, slide-description (turned into a four-item bullet list), "단계로 읽는 방법", hierarchy diagram, 성능보다 폭).
- Left unchanged: items 1, 3-5 of the left-to-right list, 4-layer definitions (64-69), Fig. 1 paragraph, 🎓 boxes, self-checks, 7-task list.
- Suspected errors (wording kept): slide p.8 third list titled "Perception" (already noted in source as slide typo, Manipulation correct). Source says "p.7 확대: 8초 영상은 192프레임" computed from 24 FPS x 8 s, consistent.
- Structure note: the slide-description paragraph (line 60) now contains a bullet list (4 bullets); headings and image lines untouched.
