# changelog K easy ch05 group 1

Backups: parts\backup_round_k\ch05_00..03 (original text). Check: v4_easy_check --dedupe PASS on all four.

| file | ratio (chars new/orig) | rewritten paragraphs |
|---|---|---|
| ch05_00_intro_basics.md | 1.021 (4476 -> 4569) | 6 (기초 1 x2, 기초 2, 기초 3 x2 merged, 기초 4 VAE bullet) |
| ch05_01_recap_a.md | 0.947 (10016 -> 9490) | 20 |
| ch05_02_recap_b.md | 0.963 (8565 -> 8251) | 12 |
| ch05_03_def_action.md | 1.033 (14411 -> 14881) | 14 |

## Merges / reordering (no info dropped)
- ch05_01: p3 "손으로 해 보는 확인" + "가장 작은 예" merged into one worked example (the two "(일: 직접 계산)" tags are kept, one placed on the conclusion sentence, to keep tag counts). p3 "두 그림 비교" merged into "그림 읽기". p2 "어떻게 쓰는가" merged into "슬라이드가 보여 주는 것" (the quiz-week sentence was dropped because the column list already carries 퀴즈1/2/3 positions; 4/8/11 values all remain). p4 crop-a caption paragraph merged into 그림 읽기; loss formula now has one-line meaning + symbol list. p5 paragraphs reordered (슬라이드 -> 비디오 모델 -> 그림 -> 평가 눈).
- ch05_02: 1.5 "읽기 전에: U-Net" merged into "그림 읽기"; 1.6 "먼저 전체 그림" merged into "슬라이드 읽기"; 1.7 "먼저 한 줄로" shortened. Table rows untouched.
- ch05_03: 2.3 open-loop "가정" paragraph merged into "위 줄"; 2.4 "먼저 큰 구도" merged into the opening paragraph; equation block got a plain one-liner and symbol list; 2.3 got a letter-vs-phone scene (with its limit stated).
- New everyday scenes added (all analogies, not claims): game state/screen (기초 1), foggy mountain path (기초 2, existing), classroom turns (기초 3), thumbnail (VAE), sand pile (p3), travel map / quiz practice (p4), vending machine (p5), painter (1.6, existing), order form (1.7), movie vs game pad (2.1), dream practice field (DIAMOND), guessing buttons from video (Genie), letter vs phone (2.3).

## Left unchanged (and why)
- ch05_00 "이 장의 목표와 읽는 법" bullets and 자기 점검 Q/A: reader guide / answer content must stay.
- ch05_01 p4 code walkthrough, paper citation list, 🎓 notes; ch05_02 1.5 numeric bullets, HARIVO paper paragraph, table, 자기 점검; ch05_03 GameNGen/DIAMOND/Genie figure-description paragraphs (dense but every number and paper-source tag is load-bearing), lecture quotes, 자기 점검.

## Suspected errors (wording left as is)
- ch05_00 기초 3: "마지막 16번 토큰은 앞의 15개와 자기 자신까지 16칸" OK; the 7th-row sentence consistent. No error found.
- ch05_01 p5/1.4: "교수가 ... 02:16, 30:17의 언급" timestamps unverified (원문 그대로).
- ch05_02 1.5: "길이가 5초 ... 7.5배 더 커진다" (120/16 = 7.5, OK). "토큰은 16배인데 어텐션 쌍은 256배" OK.
- ch05_02 1.6: "시간 층이 1억개" spacing typo kept as in the original; "Youngjung Uh = 어영정" identity is already marked (추정).
- ch05_03 2.2 GameNGen: "50%(우연 수준)" vs "58-60%" both from the paper per the original; not verified. DIAMOND "10만 스텝(약 2시간 분량)": 100k steps at 4 frames/skip -> original claim, not verified.
- ch05_03 2.1: "슬라이드 9쪽의 텍스트 레이어" claim kept as original.
