# changelog K easy 12-A (ch12 part files, group A)

Backups: parts\backup_round_k\ (5 files, no overwrite). Check: v4_easy_check.py --dedupe PASS for all five (numbers, images, headings, tags identical or kept).

| file | orig chars | new chars | ratio | paragraphs rewritten |
|---|---|---|---|---|
| ch12_00_intro.md | 723 | 757 | 1.047 | 2 |
| ch12_01_basics_a.md | 6661 | 6937 | 1.041 | 12 |
| ch12_02_basics_b.md | 7699 | 7934 | 1.031 | 13 |
| ch12_03_basics_c.md | 13163 | 13556 | 1.030 | 14 |
| ch12_05_prelim.md | 18344 | 18779 | 1.024 | 9 |

Method: everyday scene merged into the original sentence (exam score / menu / navigation / error notebook / cooking / relay game / onion peeling), one-line meaning before the Bellman and chunk-target equations, Bellman expansion rewritten as conclusion -> intuition -> steps with "여기서 한 일", Ethernet four-step walk turned into a list, duplicated sentences merged (target-network twin-critic sentence, TD3 Fig.1 reading paragraph). No new emoji boxes; no figures, headings, tables, code, tags, numbers touched.

Left unchanged and why:
- All `> 🎓 강의 메모` boxes and the `교정` box (spec: keep as is; transcription facts with timestamps).
- ch12_05 slide-reading lists (p12 block-by-block items, p13 taxonomy, p14 four-step list, p16/p17 crop readings): factual slide descriptions with (슬라이드 이미지)/(추정) tags; only item 3 and the chunk/Bellman explanation paragraphs were simplified.
- ch12_03 lecture cost-list box and HIL-SERL / RECAP figure paragraphs: paper-fact descriptions, already one paragraph per figure.
- Self-check Q/A blocks (answers must stay).

Suspected errors (wording left as is):
- ch12_05 4.4 "교수의 3분의 1 예": the memo says next-state action average over 3 actions, the calc paragraph lists (아래, 왼쪽, 위); different action sets than the memo's (오른쪽, 아래, 왼쪽). Not an error in the claim, just inconsistent examples.
- ch12_05 4.4 gamma note says the HIL-SERL table has gamma = 0.985 while toys use 0.99; both marked as assumptions, consistent.
- ch12_03 3.3 toy: 1000 episodes x 20 s = 20,000 s = 5.6 h and robot time 1.4 h checks out (5 s x 1000 = 5000 s = 1.39 h).
