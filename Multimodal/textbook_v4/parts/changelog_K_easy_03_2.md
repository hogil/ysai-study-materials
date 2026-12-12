# changelog K easy 03_2 (ch03_02a, 02b, 02c)

Backups: parts\backup_round_k\ch03_02a_inflation_refs_limits.md, ch03_02b_videonative_latent_arch.md, ch03_02c_conditioning_data_timeline.md. All three pass `v4_easy_check.py --dedupe`. Style kept as the files' own `~습니다` voice. Ratio = new / original in characters.

## ch03_02a_inflation_refs_limits.md
- Ratio 1.044 (9434 -> 9849 chars).
- Rewritten paragraphs: 11 (p15 intro, 교수의 구두 설명, four idea bullets, p16 그림 읽기, 4.1 opening, 4.2 attention-pattern figure, 4.2 비용, 4.3). The 4.2 "숫자로 다시 세면..." paragraph was folded into the pattern-figure paragraph (same counts 4/3/6/12 kept); the cost paragraph was split into two.
- Left unchanged: table, p15 한 줄 요약, p16 opening, 4.1 second paragraph, CogVideoX Fig.5 paragraph, 정밀하게 읽기, 4.4 table and notes, 자기 점검, 자주 헷갈리는 점 (already plain, or precise wording needed).
- Suspected errors: none.

## ch03_02b_videonative_latent_arch.md
- Ratio 1.008 (17316 -> 17448 chars).
- Rewritten: 8 whole paragraphs (p17 map, 1.1 not-a-slide note merged with the exam one-liner, why-1.1-first, 네 축 맞물림 (now a 4-item list), p19 그림 읽기, Wan Fig.9 (two paragraphs merged into one), 한 블록 모양 (now a numbered list), full 3D 가능 이유 (split in two)), plus 9 light edits (a plain sentence or scene added at the start of: 3D VAE, causal, 압축 세게, patchify, AdaLN-Zero, flash attention memory, flow matching step; the long CogVideoX ablation paragraph split into three).
- Removed as duplicate: the standalone "시험 대비로는 세 항목의 순서와..." paragraph (content moved into the preceding paragraph) and the first Wan Fig.9 paragraph (kept the other, which says the same).
- Left unchanged: tables, 그림 읽기 of p20 blocks, Wan-VAE and CogVideoX VAE figure walkthroughs, causal figure paragraph, 첫 프레임 paragraph, 강조/희생 paragraphs, 자기 점검, 자주 헷갈리는 점 (dense number-bearing text that is already stepwise).
- Suspected inconsistencies (wording left as is): (a) the two Wan Fig.9 paragraphs disagreed on where umT5 sits ("아래쪽" vs "위에서"); in the merged paragraph I dropped the position words and kept only "umT5가 텍스트를 임베딩해 Cross Attention으로". (b) The gate symbol is `α` in the AdaLN-Zero paragraph here but Gate is `γ` in the CogVideoX figure paragraph of 02c (and Scale & Shift is `α, β` there); each source figure probably uses its own notation. (c) "토큰이 3.7배" (33 vs 9 latent) and "3.9배" (121 vs 31) are both fine for their own examples.

## ch03_02c_conditioning_data_timeline.md
- Ratio 1.003 (14602 -> 14646 chars).
- Rewritten: 4 whole paragraphs (attention-mask explanation: the two paragraphs describing the same figure merged, counts 35/4/39/49 kept; DiT Fig.3 split into short sentences; CogVideoX Fig.3 with a "왜 따로 둘까요" step; SVD Fig.2 explanation: the two paragraphs reading the same figure merged), plus 4 light edits (HunyuanVideo "각자 자기 방" sentence, 수치 비교 lead, 파이프라인 lead, 캡션 분포 lead).
- Left unchanged: slide-reading paragraphs of p21/p22, the SVD funnel paragraph, 정제 bullet list (numbers and proper nouns only, no easier restatement possible without loss), timeline table and its 읽는 법, 오픈 모델 사실 list, 자기 점검, 자주 헷갈리는 점.
- Suspected errors: the 시간 `t` into AdaLN claim and 15% overhead are left as written; no clear error found. The "실제 비디오에서 0.92%만 다릅니다" is the in-context vs video-only self-attention figure (matches the later 수치로 비교 bullet), not a difference between the two methods' total cost; wording left as is.
