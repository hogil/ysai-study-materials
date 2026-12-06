# changelog_01 (textbook v4, chapter 01: Course intro + generative-model basics, Week 2)

Built from scratch in the v4 style. Base text: study/multimodal/textbook_v2/01_intro.md (+ v1, review/verify_01-05.md, changelog_01 of v2); every required review fix is kept (see below). Output: Multimodal/textbook_v4/01_intro.md (assembled from parts/ch01_*.md by tools/v4_ch01_build.py; supplementary blocks parts/adds_*.txt are merged into the parts by tools/v4_ch01_expand.py).

## Numbers
- Assembled chapter: about 366 KB, 1,894 lines, 16 part files; 18 `##` sections (short front matter, 기초 다지기, 11 lecture sections, 한 장 요약, 시험 대비 총정리, 용어집, 더 읽을 거리, 부록).
- Slide images: 59 of 62 pages (all re-rendered with tools/render_slides.py, prefix 01, 130 dpi, each <= 700 KB). Skipped (3): p.1 (title), p.2 (survey link/QR), p.4 (grading text "퀴즈 30% / 기말 70%", kept as text in section 1.1). Audit: `python -P tools/v4_audit_slides.py textbook_v4/01_intro.md --thin 1500` -> 59 slide groups, avg prose 1,796 chars, 0 thin slides, 0 stacked images, 0 thin extra images.
- Extra visuals referenced: 46 = 6 slide crops (200 dpi) + 6 raw slide rasters + 15 paper figures + 19 own diagrams. Unreferenced leftovers in figures/: 01_raw_p24_nd.png, 01_raw_p32_panels.png (duplicates of the slide/crop), 01_raw_p58_mechanics.png (extracted from an unexpected xref, not used), 01_p01/p02/p04 (skipped pages). Nothing was deleted; the first-try paper crops that were wrong (ddpm_fig2, sde_fig1, cn_fig2, vsp_fig3) were moved to the scratchpad and regenerated.
- Scripts (all with shebang, chmod +x): tools/v4_ch01_figs.py (crops, raw, paper), tools/v4_ch01_diags.py (19 matplotlib diagrams, seeded), tools/v4_ch01_build.py (assemble + verify), tools/v4_ch01_expand.py (merge supplementary blocks, idempotent). Run with `python -P`.

## Review fixes from verify_01-05.md (all applied, plus the v2 changelog corrections)
Attendance rule "자동 F(학칙)" -> transcript word is a recognition error, result not stated (확인 불가); 100x100x3 tagged (일) with 256x256x3 and 512x512x3; "Stable Diffusion 6년 넘음" not asserted (arXiv 2112.10752 = Dec 2021); "community moved to Flux" supported by the p.31 meme but marked as caricature, not statistics; "Diffusion path: stochastic" removed/tagged; p.36 = "(1) SDXL = Diverse / (2) FLUX = Consistent" and p.35 = Prompt-to-Prompt four examples, clearly separated; "Huskey" spelling noted; lecturer's policy (diffusion only briefly, no heavy derivations next week, equivalence not proved) stated up front in sections 4 and 6; p.35/p.36 prompt columns written out; p.27/31/33/45 image-only pages explained.

## New vs v2 (selected)
- Beginner-first "기초 다지기" (functions and learning with a least-squares toy, distributions and sampling, softmax/temperature, autoregressive, AE/VAE, GAN, latent diffusion, conditioning and CFG, evaluation metrics FID/IS/CLIP). The slides contain none of VAE, GAN, CFG, metrics; these parts are tagged (일) and say so.
- Every slide has its own explanation block directly under the image (>= 1,500 chars each, audit-verified), crops and paper figures each with a walkthrough.
- Paper-grounded details (read from the PDFs): DDPM (T=1000, beta 1e-4..0.02, Algorithms 1-2, FID 3.17), Score-SDE Fig. 1, LDM Fig. 2-3, Rectified Flow Fig. 2-3 (slide p.32 is its Fig. 2), P2P Fig. 3-4, ControlNet Eq. 2 / Fig. 2-3 / 50% prompt dropout, DreamBooth Fig. 3, Visual Style Prompting (swap K,V in late upblocks only; content leakage; metrics DINO/CLIP/LPIPS), CFG Algorithm 1 and Fig. 2, GAN Fig. 1, VAE Fig. 4; abstracts of SDXL, SD3, REPA, DCO, MuDI, Pyramidal Flow, MeshFormer, DreamGaussian4D.
- Toy calculations recomputed with python: least squares (a=5.5, b=34.5, SSE 6/36/52), softmax/temperature, Langevin with and without noise (5000 chains: collapse to +-2 vs mean 0.03, std 2.22), DDPM schedule values, Euler step errors, crossing-velocity toy, CFG vectors, KL(mu=1,sigma=0.5)=0.818, GAN value -0.3285, FID 1-D, binomial 0.9^6=0.531, KL(0.9,0.1 | 0.5,0.5)=0.368, 120x512x512x3 frames = 94,371,840 numbers, etc.
- Corrections to v2 found by looking at the slides again: p.6 is an Oxford dictionary definition (not "title only"); p.33 shows three SDXL-style images (word "SDXL" in the picture); p.37 is a 2-instrument x 3-place prompt grid and does not clearly keep one identity (v2 claimed it did); p.57 prompt contains a literal `<person>` placeholder; p.58 has a leftover crossed-out empty box; p.59 left is a Google search for "훈련소 사진"; p.45's winner list contains "Youngjung Uh", which matches the title-slide name 어영정 (추정).

## Remaining uncertainties
1. Transcript passages that stay unrecoverable: attendance rule outcome, 10:09 "...스타일" phrase, 32:18 comments on lawyer/ROTC/training camp, 35:20+ audio-video demo.
2. p.5: whether all 12 images are generated is inferred from their reuse in p.15-17; p.12 right-hand axis meaning is inferred; p.36 "Consistent" row (FLUX itself vs a method) and its source paper unknown; p.37 identity consistency not judgeable from the thumbnail.
3. Not found or only abstract-level: Kwon+ (p.50) arXiv id, Flux paper, Mochi details, StyleAlign/IP-Adapter/DB-LoRA/StyleDrop (one-line descriptions are general knowledge); REPA, SDXL, SD3, DCO, MuDI, Pyramidal Flow, MeshFormer, DreamGaussian4D were read at abstract level only. Gender readings in p.56-58 are the author's visual impression of small images, separated from the lecturer's words.
4. The arXiv API was rate-limited during the work; PDFs were fetched directly instead.

## 보강 이력 (round D)
- `## 시험 대비 총정리`(A. 개념 / B. 계산 10문항 / C. 서술형 뼈대 6문항 / D. 흔한 함정) 유지. 추가(part: ch01_15_summary_exam_end.md): `### 한 쪽 요약`, `### 꼭 구분할 것`(표 4개: 규칙/판별/생성, score/노이즈/속도, diffusion/flow matching, 조종 기법별 학습/고정과 득실), `### 예상 질문과 모범 답안`(8문항: 계산/추적, 비교, 한계; 기존 C의 뼈대와 겹치지 않는 유형), `### 자주 틀리는 포인트`(12항목, 기존 D에 없는 `자주 헷갈리는 점` 항목만).
- `### 직접 풀어 보기`는 기존 `B. 손으로 풀 수 있는 계산`(10문항)이 같은 역할이라 추가하지 않음. Part B 그림 없음.
- 새 사실/숫자 없이 장 안의 값만 사용. 크기 366 KB -> 384 KB. 슬라이드 감사: thin 0, stacked 0, thin extra 0.
- 백업: parts/backup_round_d/01_01_intro.md, 01_ch01_15_summary_exam_end.md.
