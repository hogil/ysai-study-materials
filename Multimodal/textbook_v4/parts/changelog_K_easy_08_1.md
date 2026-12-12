# changelog_K_easy_08_1 (ch08 group 1, easy rewrite round K)

Backups: parts\backup_round_k\ch08_00_intro.md, ch08_01_roadmap_unipi_intro.md, ch08_02_updp.md, ch08_03_video_plan.md. v4_easy_check.py --dedupe: PASS for all four.

| file | ratio (new/orig chars) | rewritten paragraphs |
|---|---|---|
| ch08_00_intro.md | 1.094 (5122 -> 5605) | 11 |
| ch08_01_roadmap_unipi_intro.md | 0.979 (15520 -> 15194) | 14 (p3 two paragraphs merged into one; duplicate sentences removed) |
| ch08_02_updp.md | 1.046 (7978 -> 8343) | 11 |
| ch08_03_video_plan.md | 1.013 (10327 -> 10460) | 7 |

## What was done
- Everyday scene first (dog training, chess, relay race, bakery, game rulebook, architect/foreman is NOT used; Seoul-Busan route, slow motion), merged with the original sentence instead of stacking.
- Equations: one-line meaning before, symbol gloss after (kinematics, UPDP tuple, policy pi, offline dataset D, classifier-free guidance).
- Dedupe: ch08_01 p2 schedule paragraph vs p1; p3 So-far list vs chain paragraph (merged); raw p5 image paragraph vs p5 paragraph; p6 crop paragraphs vs p6 middle-box paragraph; p8 question paragraph vs step-list paragraph; ch08_03 Minecraft paragraphs, p10 anchor paragraph.

## Passages left unchanged and why
- All figures, headings, tables, code, tags, 🎓 notes, self-check answers (fixed by spec).
- ch08_01 lines on p6 box descriptions (middle box, Fig. 1 / Fig. 2 paragraphs): pure figure readouts, already sequential; only duplicates trimmed.
- ch08_03 T5 paragraph (item 2), tiling hand calculation, block list items 1,3,5,6, ch08_03 hierarchical diagram paragraph: already have worked numbers or "what/why/what changes" structure; length budget.
- ch08_02 line "p8 목차" paragraph and Sec. 2.2 "MDP 암묵적 계획" paragraph: only light edits.

## Suspected errors (wording left as is)
- ch08_00 기초 2: "구성 요소는 다섯이다" lists five, then "이 네 요소(상태, 행동, 전이, 보상)" for MDP; consistent but may read as inconsistent.
- ch08_01 p4 paragraph: "arXiv 2023년 1월" while arXiv id 2302.00111 is a February 2023 number (submission date may be 31 Jan 2023).
- ch08_01 p4 paragraph: claims Yilun Du appears in the PhysWorld author list (not verifiable here).
- ch08_01 "자기 점검 4번": question asks for two sacrifices but the answer lists three (left as is, answer content is fixed).
- ch08_02 "UPDP 튜플을 네 개 짜리" spacing, and "$H\in\mathbb N$ 유한한 지평" fine; the guidance formula is stated as in the paper.
- ch08_03 item 3 vs 4: "Video U-Net (1.7B)" and "T5-XXL 46억" figures taken from the paper as written.
