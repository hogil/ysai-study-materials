# changelog K easy 07 (group 2): ch07_04 - ch07_08

Backups: parts\backup_round_k\ (same file names). Check: v4_easy_check.py --dedupe PASS for all five. Ratio = new chars / original chars (Python len).

| file | ratio | rewritten paragraphs |
|---|---|---|
| ch07_04_sec4_concept_pitfall.md | 1.088 | 7 |
| ch07_05_sec5_exposure_bias.md | 1.050 | 6 |
| ch07_06_sec6_self_forcing.md | 1.041 | 10 |
| ch07_07_sec7_kvcache.md | 1.032 | 8 |
| ch07_08_sec8_holistic_loss.md | 1.054 | 9 |

## What was done (all files)
Everyday scene first (그림 네 장, 일기예보, 시험 연습, 말 전달 놀이, 복사본의 복사본, 적금 이자, 도서관, 요리사, 선생님 두 명, 제비뽑기), plain restatement merged into the original sentence, a one-line meaning before formulas and symbol glosses after (frame-wise KL, softmax attention, DMD gradient, frame-wise loss, 복리 모형). Hard algorithm walk-through (Algorithm 1) got a one-sentence summary first. No new numbers or backtick spans. No 🌱/🔤/🧒 boxes added.

## Passages left unchanged and why
- ch07_04: the Training/Sampling slide-reading paragraphs (line ~15, ~17 body after the scene) keep their long figure-description form; splitting them would not shorten and the length cap was nearly used up. The comparison table and the ASCII sampling diagram untouched.
- ch07_05: slide-reading and "세 줄을 눈으로 따라가기" paragraphs are figure descriptions, left as is.
- ch07_06: the 6.1 slide-reading paragraph (very long figure description) and the paper-result preview (many numbers) left as is.
- ch07_07: the 7.3 slide-reading paragraph (Fig. 2 description with caption quote) and the "원본 그림으로 블록 읽기" paragraph left as is (length cap).
- ch07_08: the 8.2 DMD Fig. 2 reading and the CausVid Fig. 6 reading paragraphs left as is (figure descriptions); 8.1 symbol glosses already inline.

## Suspected errors (wording left unchanged)
- ch07_06 (6.1, "왜 이 한 장이 '지도'인가"): "18절 전의 슬라이드 18과 21-22는 항목 1의 상세" - the chapter has no 18절; probably means "슬라이드 18" or an earlier section number.
- ch07_06 (6.2, 알고리즘 읽기): original text numbers lines "8-14 if j = s ... 15-19 else" and "23 Update"; not verifiable without the figure.
- ch07_07 (7.1 memory estimate): 6 KB per layer vs "2 x 1536 x 2바이트 = 6 KB" and the 290 MB / 6 GB totals are the original author's own estimates marked as 확인 필요; not re-derived.
- ch07_08 (8.2 table): "DMD는 Wan2.1-14B(CFG 3.0)" and later "생성기 갱신 대 critic 갱신 비 5" are flagged in the original as uncertain; left.
