# changelog_K_easy_13_C (round K, easy rewrite, ch13 group C)

Backups: parts\backup_round_k\ch13_08_sec5.md, ch13_10_sec7.md, ch13_12_sec9.md (copied before editing).
Check: `python -P tools\v4_easy_check.py <backup> <file> --dedupe` -> PASS for all three.

| file | chars old -> new | ratio | rewritten paragraphs |
|---|---|---|---|
| ch13_08_sec5.md | 20558 -> 21552 | 1.048 | 21 |
| ch13_10_sec7.md | 17974 -> 18907 | 1.052 | 14 |
| ch13_12_sec9.md | 12204 -> 12672 | 1.038 | 7 |

## Method
Everyday scene or one-line meaning first (e.g. order form for the task definition, group photo for Temporal Unfold, home addresses for the relative-transform proof), hard dense paragraphs turned into bullets, equations preceded by a one-line meaning and followed by symbol glosses (식 1, 식 3, 식 5, TSDF), the 식 2 proof as conclusion -> intuition -> steps with "여기서 한 일". Original sentence and plain restatement merged. Duplicates merged: sec5 p17 overview (the "세 장의 확대" sentence said twice), sec7 식 4 (P~ construction stated twice), sec7 식 5 and the "아래 두 줄 읽기" paragraph (re-explained the same two lines; shortened).

## Left unchanged (and why)
- sec5: lines with 🎓 lecture memos, "자주 헷갈리는 점", 핵심 정리, 스스로 점검 (fixed content per spec); figure-only/short reading paragraphs (p18 caption, p19 note) already short.
- sec7: PRoPE original-paper results paragraph (many numbers, table-like; restructuring risked mixing values), 식 2 lecture memo, Temporal Unfold lecture memo, tables of numbers in 핵심 정리.
- sec9: all tables (fixed), 9.3 table note, 9.4 table, 망각과 통합 paragraph, 9.6 bullets, 스스로 점검 (already plain or fixed).

## Suspected errors (wording left as is)
- sec7 식 5 original said "이 식 2의 D_t1 D_t2^-1 중 위쪽 블록" (typo-like phrase, kept the meaning, rewritten as "식 2의").
- sec7 "슬라이드 27쪽의 메모" (논문 p27 slide) and sec7 7절 first paragraph note about title overlap: not verified against slides.
- sec5 p17 summary says "하이브리드가 유일하게 최고점이 아닌 항목"은 Memory Storage뿐이나, 표에서 Memory Update/Manipulation 등은 최고점이므로 일치(문제 없음). Table cell for Hybrid Memory Storage is 노랑 2 as stated.
- sec9 TSDF toy values unchanged (D' = 0.215, 0.2545 checked by hand: correct).
