# changelog 08 (Physical AI, Week 9) - textbook v4

Output: `Multimodal/textbook_v4/08_physical_ai.md` (301 KB, about 1,680 lines), assembled by `tools/v4_ch08_build.py` from `parts/ch08_00..15_*.md`.
Base text: v2 (`study/multimodal/textbook_v2/08_physical_ai.md`, 75 KB) rebuilt from scratch in the v4 style; review file `study/multimodal/review/verify_06-10.md` applied; both papers read in full (UniPi arXiv 2302.00111v3, PhysWorld arXiv 2511.07416v1).

## Review fixes applied (verify_06-10.md, ch 08)
1. (M) Quiz-scope clue (Week9 transcript L25-26): quiz 1 probably = flow matching + video models, quiz 2 given in Week10, no explicit scope statement; written in section 1 and appendix D, and the exam guide states it is the author's own study guide.
2. (L) Fig-vs-table gap in slide p16 (Novel Relation about 41 vs 46.1): kept, tagged (일, 추정), table is the source.
3. (L) Cosmos "16 or 64 (B)" recorded as unconfirmed reading (section 16, appendix B, D).
4. (L) Real-world-transfer reasoning separated from the lecturer's statement (section 7).
5. Syllabus (p2): quiz 3 after VLA, final exam in week 15 (other-week transcript) added in section 1.

## Corrections of v2 found by reading the papers
- UniPi experiments are open-loop (paper Sec. 3.2); the loop-back arrow on p12 is the MPC extension (v2 presented closed loop as the policy).
- PhysWorld uses residual RL (grasp + motion planner baseline + PPO residual, state-based policy, observation eq. 6, residual action eq. 7, planning reward); v2 described it as plain RL exploration.
- p17 "77.1%" is a success-classifier verdict on generated videos, not a robot success rate.
- usable ratio = 10 videos per model per task; Tesseract is robot-data fine-tuned; UniPi still drops 7.1 points on Novel Relation (only Place does not drop).
- Added the paper-only material: UPDP definition, Table 2 ablation, Table 3 multitask, Table 4 pretrain, Figs 3-9, appendix hyper-parameters, limitations; PhysWorld eqs 1-9, Table II, Fig 4 (per-task values measured from the figure panels, 10 trials so multiples of 10), Fig 6, Fig 7.

## New vs v2
- Short front matter, `기초 다지기` (policy, RL in 5 lines, video generation, kinematics/dynamics, 3D geometry), appendix at the end.
- 35 slide pages (p2-p36) each with at least 1,500 chars of explanation (audit: avg 2,562, 0 thin), 21 crops, 19 raw slide images, 20 paper figures/tables, 30 own diagrams (total 90 extra visuals; 125 image refs).
- Block-by-block walkthroughs with shapes (UniPi tensor flow, inverse-dynamics CNN, PhysWorld data types, observation vector), design-choice meaning tables, hand calculations (tiling, CFG, inverse dynamics, p^N, depth scale/shift, pin-hole, gravity alignment, SDF, rewards, PPO clip, residual action), Q&A, comparison tables (sections 17-18), one-page summary, exam guide (essay, calculation, O/X), glossary, further reading, appendix.

## Skipped slide pages
p1 (title), p37 ("Next week: Quiz 2, audio-video models", one line of scheduling; described in appendix C).

## Extra figures (tools: v4_ch08_extract.py, v4_ch08_diags_a.py, v4_ch08_diags_b.py; lib v4_ch08_lib.py)
- Crops (200-260 dpi): p06 a-c, p09, p10, p11, p12, p13, p15 a-b, p16, p21, p26, p27 a-c, p31, p32, p33 a-b, p34.
- Raw slide images (lossless): p05, p06 x2, p09 x2, p13, p14, p15, p16, p17, p18, p20, p21, p23 x2, p24, p25, p26, p27, p31, p33, p34 (14+ referenced).
- Paper figures: UniPi Figs 1-9 (Fig 1, 2, 3, 4, 5, 6, 7, 8, 9), Tables 2, 3, 4; PhysWorld Figs 1-7 (Fig 4 as a 2x5 montage of the ten raster panels), Table I.
- Diagrams (08_diag_*): policy_loop, mdp_vs_updp, dyn_explosion, unipi_shapes, tiling_toy, temporal_hier, inverse_dyn_toy, ik_fk, idm_arch, open_closed, cfg_toy, results_table1, ablation, table3_4, vlm_vla_i2v, pw_pipeline_types, pinhole, scale_shift, gravity_collision, reward_curves, residual_rl, obs_layout, obj_vs_embodiment, pw_results, pw_failure_usable, ppo_clip, rl_loop_pw, compare_pipelines, sim2real_chain, concept_map.
- Files extracted but not referenced (duplicates of a crop already shown, or skipped pages): 08_p01, 08_p37, 08_raw_p13_1, 08_raw_p21_1, 08_raw_p34_1.

## Remaining uncertainties
1. Transcript (CLOVA) too damaged for sentence-level checking; quiz/exam scope not stated; Cosmos size "16 or 64 (B)" unresolved.
2. Not stated in the papers: UniPi inverse-dynamics input (one frame or two), conv channel counts, how text enters the U-Net; PhysWorld real-robot model, how object poses are obtained at deployment, dimension of d_pre, accuracy of VLM mass estimates.
3. Slide p14 photo is not from the UniPi paper (CLEVR-like, source unknown); p24 citation text is low-resolution (authors' spelling unconfirmed); p16 bar vs Table 1 (41 vs 46.1).
4. PPO, Imagen-Video cascade remarks and the sim-to-real error chain are supplements/inference (tagged 일/추정).

## 보강 이력 (round D)
- `## 시험 대비 총정리` 유지(A-E 그대로). 추가한 소절 4개(part: ch08_15_end.md): `### 한 쪽 요약`(요약표 + 한 줄 이유 + 식 3개 + 열린 문제), `### 꼭 구분할 것`(표 4개: UniPi 3층, 70/82/77.1 지표 구분, PhysWorld 재구성 용어, 모델 종류/개방-폐루프), `### 예상 질문과 모범 답안`(10문항, 기존 B의 7문항과 겹치지 않는 유형: 정의, 비교, 이유, 그림 읽기, 한계), `### 자주 틀리는 포인트`(12 항목, 15개 `자주 헷갈리는 점` 상자와 부록 B 정정에서).
- `### 직접 풀어 보기`는 기존 `C. 계산 문제와 해답`(10문항)이 같은 역할이라 추가하지 않음. Part B 그림 없음.
- 새 숫자/식/출처는 없고 모두 장 안의 값을 옮김. 크기 301 KB -> 318 KB. 슬라이드 감사: thin 0, stacked 0, thin extra 0.
- 백업: parts/backup_round_d/08_08_physical_ai.md, 08_ch08_15_end.md.
