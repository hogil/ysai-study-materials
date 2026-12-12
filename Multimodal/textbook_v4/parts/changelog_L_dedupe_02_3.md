# changelog L: ch02 dedupe (group 3)

Backups: parts\backup_round_l\ (current files before this round). Check: `v4_easy_check.py backup_round_k\<f> <f> --dedupe` PASS for all three. Sizes are characters.

| file | original (round K backup) | before | after | after/original |
|---|---|---|---|---|
| ch02_07_sec6_rectified.md | 20367 | 22455 | 20935 | 1.028 |
| ch02_08_sec7_reflow.md | 17402 | 20974 | 19046 | 1.094 |
| ch02_09_sec8_flux.md | 12248 | 13320 | 12343 | 1.008 |

## ch02_07_sec6_rectified.md
- Removed 🧒 boxes (6.2 numeric example, 6.6 crossing) whose content the body already says.
- Removed the "사거리 비유를 이어 가면" bridge line, the repeated 사거리 recap in 6.2, and the 신호등 sentence in 6.3 and the 수직선 두 사람 analogy in 6.6 (one analogy per concept).
- Merged duplicate figure restatements: p32 "쉽게 말해" sentence, p34 "쉽게 말해" sentences, and the p34 raw-image paragraph (setup now says once; the four-pair count is kept in the later 1/4, 1/2 paragraph).
- Merged "곧은 길이란 ..." paragraph into the next paragraph; dropped duplicate "초록 화살표" evidence sentence, "숫자로 확인하자" double lead-in, "비교하며 읽으면 좋다", "p35 이후" and "한마디로 줄이면" recaps.
- Removed the "두 정의의 구분을 외울 때는" paragraph (same content as 6.5 X/Z explanation and the 핵심 정리).

## ch02_08_sec7_reflow.md
- Removed 🌱 box of 7.1 and 🧒 boxes (new pairs, Jensen, marginal preserving) that the body repeats.
- Dropped the second analogy (산길) in the opener; the 연습 경기 analogy stays.
- Dropped the verbal recap of the 4 steps, the "효과와 부작용" paragraph (said in 7.3/9절 pointers), announcement sentences ("먼저 그림으로", "이제 같은 내용을", "이 성질이 하려는 말은 ..." x3, "크롭으로 자세히", "헷갈리기 쉬운 곳이므로").
- Merged the p41 and p40 duplicate crop descriptions (a)-(c), and the p40 crop-b panel recap.
- Compressed the raw p39 image sentence (list above already gives (a)-(d)).

## ch02_09_sec8_flux.md
- Removed 🧒 boxes (FLUX no-reflow, token-count compute) and 🔤 box on `y`/`x`/`(t, h, w)`, all repeated in the body.
- Removed the "p43-p45 역할 세 가지" list (kept in 핵심 정리) and the two-bullet question recap (merged into the pointer sentence with 곡률 `S`, IVD).
- Trimmed announcements ("이 절은 두 가지 일을 한다", "입력 구성을 풀어 보자", "세 단계로 보자") and the duplicate "요컨대" clause in the 🔤 box.

Not touched: headings, images, tables, code blocks, formulas, 🎓 notes, source tags, 자기 점검 Q&A.
