# changelog_K_easy_03_4 (ch03 group 4, easy rewrite round K)

Backups: parts/backup_round_k/ (ch03_04a, ch03_04b, ch03_05, same names). Check: v4_easy_check.py --dedupe PASS for all three. Style kept as the original 합니다체.

## ch03_04a_camera_motion_other.md
- Ratio: 10268 -> 10730 chars = 1.045
- Rewritten paragraphs: 21 (L5, 9, 11, 15, 17-20, 24, 26 (split into 3 paras), 30, 39, 49, 53, 55, 57, 67, 69, 73, 75, 77)
- Method: photographer-walking scene for the pose sequence; one running analogy (absolute = address, relative = distance between two cameras) reused in the (일) toy example; snowflake-drift scene for warped noise; meaning line before the Q/K attention formula plus Q/K/D gloss (no new backtick spans); merged the duplicated "5.4절 계획하지 않은 modality" sentence (kept once, in L73).
- Left unchanged: image lines, p41 bullets' figure captions, > 🎓 강의 메모, 자기 점검 Q&A, 11.1 "9절의 궤적 방법과의 관계" (already plain), 11.1 self-check.
- Suspected errors: none found.

## ch03_04b_action_loops_eval.md
- Ratio: 13700 -> 13914 chars = 1.016
- Rewritten paragraphs: 13 (L11, 13, 15, 30 (+L32 merged in), 38, 42, 46, 75, 100, 104, 108, 127, 129); L44 (open/closed 악보 비유) moved up to open 12.2 as the opening scene and the duplicated slide-structure intro (L30/L32) merged into one paragraph, so one analogy only.
- Method: score/performer scene first for open vs closed loop; FVD "what it measures" sentence and a one-line meaning of the formula before it; PSNR/CLIPSIM plain restatement.
- Left unchanged: p45 image description (L7, plain description), 12.1 lecture note, 12.2 L36/L48/L56, 12.3 chart-reading paragraphs (L62-73, already plain), Wan-Bench table and its reading (L123), 13.5 bullets, all 자기 점검 Q&A.
- Suspected errors: L13 says 5.4절 "03_diag_seq_layouts의 셋째 줄" (cross-reference not verified); L69/L86 "Wan 14B ... 86.22%" not checked. Not changed.

## ch03_05_summary_exam_glossary_appendix.md
- Ratio: 25974 -> 26623 chars = 1.025
- Rewritten: 한 쪽 요약 "큰 줄기" and "평가" paragraphs, the 서술형/예상질문 intro note (L189), 12 bullets of "자주 틀리는 포인트" (L219-230), appendix C (L343), and the 뜻 cell of 41 glossary rows (UCPE row left as is: it is only an expansion of the name).
- Left unchanged: all tables other than glossary 뜻 cells, 요약 1-5, "숫자." paragraph (L86, number list), "시험에서 틀리기 쉬운 포인트", 계산 연습, 서술형 연습, all 예상 질문 모범 답안, 더 읽을 거리, appendix A/B/D/E/F (lists and cross-reference tables, no explanatory prose to simplify; F is an edit history list).
- Suspected errors: 한 쪽 요약 table says "토큰 3.9배 감소, attention 15배 감소" and Q1 answer repeats them; consistent with 요약 5 (15.2배). 계산 연습 4 gives (81/21)^2 = 14.9배 vs 요약 5's 15.2배 for 121 frames (different inputs, not an error). Nothing changed.
