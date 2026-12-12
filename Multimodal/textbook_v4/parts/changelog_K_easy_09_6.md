# changelog K easy 09-6: ch09_09b_jamflow.md

- Backup: parts\backup_round_k\ch09_09b_jamflow.md
- Size: 31951 -> 32069 chars (ratio 1.004, limit 1.10). v4_easy_check --dedupe: PASS.
- Rewritten paragraphs: about 14.
  - Added a plain lead before the hard part: 9.6 mask as an entry permit, 9.7.1 "what the equation says", 9.7.2 fill-in-the-blank scene, CFG one-line meaning plus symbol gloss (v_cond, v_uncond, gamma), the LivePortrait renderer one-liner (face from A, expression from B), the two-ruler picture for 125 vs 469 tokens, and "mean error" for the toy loss.
  - Split long sentences: 9.6.1 mask rule, the key-count reading (3+3=6, 8+1=9), the p39 left-crop reading, v_theta misconception.
  - Merged duplicates: the 9.7.3 figure paragraph and its "줄별로 한 번 더" paragraph were combined into one with a ①-⑤ list. The repeated condition paragraph after the 9.7.1 equation was merged into the existing "읽는 법 (일)" list.
- Passages left unchanged: professor quotes (lines 10-14, 123-126), tables, 9.8 figure readings except one added lead, 9.9.2 source-check paragraph, 9.10 and later. Reason: exact quotes and source facts, or no room needed.
- Suspected errors (wording left as is):
  - 9.6.1: "오디오 토큰 ... 모션은 같은 시각의 모션 토큰만 보고, 모션끼리의 self-attention은 완전히 막는다." The subject "모션" in the audio-token sentence probably should be 오디오 (audio sees only the same-time motion token), judging from the table and 9.6.1 key counts. Left as the original.
  - 9.10 asymmetric adaptation: stated both as motion barely changing (audio adjusts) and "모션이 더 고집이 세다"; consistent, but the claim "모션이 오디오를 이끈다" is marked 추정 in the source.
