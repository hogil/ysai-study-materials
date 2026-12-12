# changelog K easy ch05 group 2

Method: targeted paragraph edits (an everyday scene or one-line plain restatement merged into the existing sentence; long sentences split; duplicate sentences merged). Backups in parts\backup_round_k\. All four files PASS `v4_easy_check.py --dedupe`. Ratio = new/original in characters.

| file | ratio | paragraphs rewritten |
|---|---|---|
| ch05_04_interactivity.md | 1.050 | 9 (interactive definition, req 1/2/3 conflicts, CausVid figure, frame budget, AR order, one-shot vs AR, image/video AR) |
| ch05_05_causal.md | 1.045 | 10 (consistency, mask rule, frame-level causal count derivation, N(N+1)/2 gloss, KV cache, memory, pizza renormalization, softmax renorm) |
| ch05_06_forcing.md | 1.034 | 9 (exam scene, error model meaning + symbol gloss, doubling time, GameNGen duplicates merged, LPIPS/PSNR gloss, noise aug, Diffusion Forcing, Self Forcing sentence split) |
| ch05_07_roadmap_vs.md | 1.014 | 7 (roadmap colors merged, timeline scene, "loop is the model", Physics-IQ 100% baseline, 4.4 list, why evaluation) |

## Left unchanged and why
- Tables, figure captions, the numeric attention tables and the renormalization numbers paragraph (ch05_05, "한편 one 행은..."): all values and (일)/(추정) tags must stay; only light glosses added.
- ch05_05 "표 읽기 (확대 a)" sentence "값들이 거의 0.15-0.20로 비슷한 것은 ... (일)" repeats the earlier paragraph, but removing it would drop a (일 tag, so it stays.
- Self-check (스스로 점검) blocks, 🎓 notes, and "자주 헷갈리는 점" lists untouched.
- ch05_07 benchmark table and Physics-IQ figure numbers untouched.

## Suspected errors (wording left as is)
- ch05_04: "CausVid ... 9.4 FPS" vs slide 16 fps is already flagged by the original; no change.
- ch05_05: "표 읽기" says row sums 0.96-0.98 while one row (Your) sums 0.98; consistent. The softmax example [0.629, 0.231, 0.140] is correct.
- ch05_06: GameNGen text says degradation after "20-30스텝" in one place and "10-20프레임" (paper 5.2.2) in another; both come from the paper, left as is.
- ch05_07: 4.4 note says "전사의 '세트 분의'" style corrections are marked 전사 불명 already; PhyWorldBench "ICLR 2026" vs arXiv July 2025 is noted in the original.
