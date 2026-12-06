# changelog 04 (04_genception v4)

Rebuilt from scratch in the v4 style. Base text: study\multimodal\textbook_v2\04_genception.md (+ v1), review fixes from study\multimodal\review\verify_01-05.md and textbook_v2\parts\changelog_04.md, textbook_v2\parts\mapping_fix_note.md (Week5 talk = GenCeption deck, given by a grad student, no Week5 slides). Papers read in full or in the relevant sections: arXiv 2509.20328 (Veo 3, incl. appendix B-D), 2607.09024 (GenCeption, full), 2604.20329 (Vision Banana, method, Table 1, depth encoding).

## Output
- 04_genception.md (assembled by tools\v4_ch04_build.py from parts\ch04_00 ... ch04_10), about 251 KB, 11 `##` sections, 40 `###`.
- Slide images: 23 (p2-5, 7-13, 15-26). Skipped: p1 (title), p6 and p14 (section divider slides; their one-line text is quoted in the section intros).
- Extra visuals: 26 slide crops (200 dpi), 21 paper figures, 30 own diagrams (+ 6 raw slide rasters extracted losslessly) = 83 extra images.
- Audit: `python -P tools\v4_audit_slides.py Multimodal\textbook_v4\04_genception.md --thin 1500` -> 0 thin slides (avg 3,310 chars of prose per slide group), 0 stacked images, 0 thin extra images. Build checks: no missing figures, none > 800 KB, no v2/v3/absolute paths.

## Review fixes applied (all kept from v2, re-verified against slides and papers)
1. CoT figure: Roger tennis balls = example (answer 11); question = cafeteria apples (23-20+6 = 9); standard prompting 27 (wrong), CoT 9 (right). Wrote cell by cell (2.5).
2. Layer transfer: 0/8/16/24/32/40 layers (not 10/20/40); ratio = layers/40 (3.7).
3. p21 table fully transcribed with arithmetic (0.281/0.093 = 3.02 etc.) (3.7).
4. VGGT-Omega balance: "about 1/488 of the frames and near, not better" (3.6).
5. p13 bar-chart task names listed (2.6); p12 maze values completed (2.5).
6. p8 third column mislabelled "Perception" in the slide: Manipulation (noted in 2.2).
7. Colorization 0.08 and style transfer 0.75 are not lumped together as "works" (2.4).

## New corrections vs v2 (found by reading the PDFs and papers)
- p19 is NOT a one-word divider: it contains a 3-stage pipeline figure and the 2x2 taxonomy (Specialized / Specialized-Head / Specialized-Loss / Unified). v2 said "post-training only". Now explained in 3.5 (crops, raw raster, paper Fig. 1).
- Maze table 9x9: Gemini 2.5 Pro I2T = 0, T2T = 8 (v2 had I2T 8, T2T unknown), from paper Fig. 7 labels and curves.
- p20 data-efficiency values replaced by exact paper Table 2 values (14B 1.23M: 0.071; 1.3B 1.23M: 0.094; DA3 0.096; D4RT 0.082; VGGT-Omega 0.067). The 1.23M vs 0.9M question is resolved: 1.23M = 4 datasets, 8.08K videos (own 7.5K + TartanAir, Virtual KITTI, MVS Synth).
- p23 table: all cells filled from paper Table 1 (Generalist-L values were hidden by emoji on the slide); "~" = results not obtained, so the 3D keypoint drop is based on the paper text, not on a number.
- "100% synthetic": exception noted (referring segmentation uses MeViS, Ref-COCO, YouTube-VOS).
- p15 subtitle "(w/ specialized heads)": Vision Banana paper says no specialized architecture; meaning of the slide parenthesis stays unresolved.
- Presenter's "minutes per video" vs paper: 1-step 14B = 10.03 s per 81 frames, 42.8 GB; 50-step estimate 256 s (own arithmetic).

## What is new (not in v2)
- Short front matter (goal/reading order/tag line); `기초 다지기` rebuilt for this chapter: LLM unification, CV task/output taxonomy, video generation pipeline with tensor shapes (81x480x832 -> 21x60x104 -> 21x30x52 = 32,760 tokens), success rate/pass@k/binomial uncertainty, metric dictionary (AbsRel, delta1, mAE, J&F, MPJPE, ATE/RPE, OIS, mIoU), frozen/fine-tune/post-training, synthetic data, L2.
- Paper content not in the slides: Veo 3 quantitative tasks (edge OIS 0.77/0.74, segmentation mIoU 0.74/0.56, object extraction 93%, editing fidelity/precision, symmetry, analogy), prompt-sensitivity study (8-48%), prompt best practices, rewriter caveat, failure cases (depth, normals); Vision Banana method, Table 1 and depth bijection formula (lambda -3, c 10/3, worked numbers); GenCeption details (t=0, velocity negation, final-layer features, Rothko raymap, learnable tokens with 3D RoPE and position interpolation, L2 only, depth median normalization d' = clip(alpha log(d+1)), 800 x 200 -> 7,500 videos, training hyper-parameters, inference cost, full Table 1 comparison, Table 2, joint-training analysis, emergent behaviours).
- Block-by-block architecture table, design-choice meaning (what each choice emphasizes/sacrifices), critical-reading subsections (2.7, 3.6-3.9), 24 self-check blocks, 23 lecture-memo callouts, three summary tables, author's study guide (labelled as not the professor's scope), glossary, further reading, appendix (tags, transcript corrections, slide-to-section map, resolved/unresolved items).

## Extra figures and sources
- Crops (tools\v4_ch04_figs.py, SLIDE_CROPS): p07 a-b, p08 a, p09 a-b, p10 a-b, p11 a-b, p12 a-b, p13 a, p15 a-b, p16 a-b, p17 a, p19 a-b, p20 a-b, p21 a, p22 a, p23 a, p24 a-b.
- Raw rasters used: 04_raw_p07_4, p09_1, p10_1, p11_1, p19_1, p22_1. Extracted but unused (emoji, duplicates of crops): p03_1, p07_1-3, p08_1, p12_1-2, p13_1-4, p15_1, p16_1, p17_1, p20_1, p21_1, p23_1-6, p24_1.
- Paper figures (tools\v4_ch04_paperboxes.py): Veo paper Fig. 1, 3, 4, 5, 6, 7, 8, 9, 62, 63 (arXiv 2509.20328); GenCeption Fig. 1, 2, 3, 4, 5, 6, 7, 8, 10 (arXiv 2607.09024); Vision Banana Fig. 1, 5 (arXiv 2604.20329).
- Own diagrams (tools\v4_ch04_diags_a.py concept/blocks, v4_ch04_diags_b.py data and toy calculations): nlp_vs_cv, prompting_ladder, timeline, video_shapes, diffusion_vs_ff, veo_pipeline, hierarchy, cof_maze, vb_decode, raymap_layout, arch_blocks, token_layout, dense_sparse, taxonomy, syn_data, layers_transfer, passk_binom, maze_results, veo_quant, depth_encoding, normal_rgb, loss_toy, backbone_bars, data_eff, joint_vs_spec, grad_conflict, cost, arith (28 referenced; diag count in the build report is 30 because two PNG names share prefixes with re-used figures).

## Remaining uncertainties
1. Wan 2.1 latent channels 16, patch 1x2x2, text via cross-attention, "+1" temporal rule: from memory, not from the paper (tagged).
2. "7x to 500x less data": 500x reproduced (600M / 1.23M = 488), the 7x basis not.
3. D4RT KITTI AbsRel differs between the paper's Table 1 (0.051) and Table 2 (0.055); each table quoted as printed.
4. Slide p15 "(w/ specialized heads)", learnable-token attention mask, full vs partial fine-tuning, loss weights: not stated (확인 불가).
5. Some Veo figure numbers (Veo 2 segmentation values, white/green split) are read from figure labels (approximate). Cosmos 3 not verifiable from the sources.
6. Executable bit: the new tools\v4_ch04_*.py have shebangs, but per the task rule (no git add) they were not staged, so `git update-index --chmod=+x` still has to be run when they are committed.

## 보강 이력 (round D)
- `## 시험 대비 총정리`(A-E) 유지. 추가(part: ch04_10_end.md): `### 한 쪽 요약`(출발점, 세 모델 비교표, 논문 1/GenCeption 핵심 숫자, 사전학습 근거와 한계, joint training, 토론), `### 꼭 구분할 것`(표 4개: 논문 1 vs GenCeption, dense vs sparse, 사전학습 세 실험의 한계, 성공률 지표/프레임 선택; 기존 B의 용어 쌍과 다른 관점), `### 예상 질문과 모범 답안`(8문항, 기존 D의 6문항 요지와 다른 유형), `### 자주 틀리는 포인트`(8항목, 기존 E에 없는 항목만).
- `### 직접 풀어 보기`는 기존 `C. 계산 연습`(12문항)이 같은 역할이라 추가하지 않음. Part B 그림 없음.
- 새 사실/숫자 없이 장 안의 값만 사용(pass@k는 장 기초 3의 값 재사용). 크기 252 KB -> 268 KB. 슬라이드 감사: thin 0, stacked 0, thin extra 0.
- 백업: parts/backup_round_d/04_04_genception.md, 04_ch04_10_end.md.
