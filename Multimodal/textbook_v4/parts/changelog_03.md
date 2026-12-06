# changelog_03 (textbook v4, 03_video_models.md, Week 4 video models.pdf 48 p)

## 산출물
- `Multimodal/textbook_v4/03_video_models.md` (약 279 KB, 1,661줄), 조각 파일 `parts/ch03_00 ... ch03_05_*.md` 12개를 `tools/v4_ch03_build.py`로 조립.
- 검증: `python -P tools/v4_audit_slides.py Multimodal/textbook_v4/03_video_models.md --thin 1500` -> 슬라이드 그룹 37개, 평균 해설 2,370자, thin 0, stacked 0, 해설 부족 추가 이미지 0. 빌드 검사: 모든 figures 참조 존재, 800 KB 초과 없음, v2/v3/절대경로 참조 없음.

## v2 대비 새로운 것
- 구성을 v4 형식으로 재작성: 짧은 서두(4단락) + `기초 다지기`(비디오 데이터, 생성모델/CFG 복습, VAE, attention/토큰) + 슬라이드 순서의 13개 절 + 한 장 요약 + 시험 대비 + 용어집 + 더 읽을 거리 + 부록(태그, 전사 교정, 슬라이드 대응표, 불확실성).
- 슬라이드 37장을 모두 임베드(각 그림 바로 아래 해설, 그룹 평균 2,370자). v2는 22장만 임베드했고 p3-p4 외 다수가 한두 문단이었음.
- 원 논문을 직접 읽어 보강: HARIVO(식 (4) decoupled contrastive, `λ_t=1−t/T`, `λ_i=i/N`, 계수 0.1, `τ=0.1`, `M=77/D=768/K=3`, MG sampling, Table 1-3, 부록 A 구조), CogVideoX(VAE 구조/ablation, 3D RoPE, Expert AdaLN, 데이터 필터, Fig. 5), Wan(Wan-VAE, 패치 (1,2,2), 공유 시간 MLP, flow matching, Wan-Bench/VBench), HunyuanVideo(dual/single stream, I2V 채널 concat), LTX-Video(1:192, 디코더 denoising), DiT(adaLN-Zero), VDM, Align your Latents, SVD(LVD 577M -> 152M), AnimateDiff, ControlNet(zero conv), Motion Prompting(Lumiere, 220만 영상, 식 (1), Table 1), Wan-Move(식 (1)-(3), 학습 설정, Table 1, MoveBench), CameraCtrl, UCPE(arXiv 2512.07237), Go-with-the-Flow.
- 새 절: 13절 평가(FVD, CLIPSIM, VBench, Wan-Bench, 사람 평가, EPE), 7.1/11.1/11.2/12.1의 확장, 슬라이드 p6(소속), p17, p18, p24, p34 해설.
- 새 수치 예(모두 재계산): 121프레임 모양 추적, 2D 대 3D VAE 비용, LTX 6,144 토큰, HARIVO temporal 대 spatial attention 쌍 수, CFG, L_reg/TRS/InfoNCE 손계산, 마스크 칸 수 39 대 49, 프레임 5 x 스텝 4의 호출 수 4 대 20, Wan-Move 131,040칸 중 210칸, FVD/PSNR/EPE 장난감.

## 리뷰(verify_01-05.md, 03절) 지적 반영
1. Week5 전사는 Audio-Video가 아니라 GenCeption 발표 -> 부록 C.
2. `112,112² = 1.2569 x 10^10` (+0.92%) -> 5.4절.
3. p38 `uncond/cond`는 CFG 분기가 아님(교수 주석, 논문 근거는 채널 concat) -> 9.5절.
4. HARIVO 소속: p6 이미지에서 직접 확인(Yonsei, Adobe, UIUC, PSU, GivernyAI) -> 2절.
5. p3 하단 그림 렌더 확인 -> 1절.
6. 00:00 일정 안내 -> 부록 C. 7. 카메라 두 갈래 -> 10절. 8. VLM 캡션 함정 연결 -> 5.5/7.3절.
9. 이전 판 수치 전부 재계산해 일치(46.8, 111,600, 30.7, 15.2, 0.430/0.181, 0.46%, 131,040/0.16%, Euler 2.0).

## 건너뛴 슬라이드 (11장)
p1 표지, p2 강의 계획, p5 HARIVO 표지(p6에 소속이 있어 p6만 임베드), p7(p3 중복), p8(p4 중복), p14(p6 + QR), p26/p30/p40/p42(목차 진행 표시, 각각 2.2/2.3/2.4/2.5 굵게), p48 Thank you. p34(링크 두 개)는 임베드하고 9.1절에서 데모 경고와 함께 해설.

## 추가 이미지 (66개: 슬라이드 37 제외)
- 확대 crop 19개 (`03_pNN_crop_*.png`, 200 dpi, 좌표표는 `tools/v4_ch03_figs.py`): p3, p4, p9, p10 x2, p11 x2, p12, p13, p35 x2, p36, p37 x2, p38, p39, p41 x2, p45.
- 슬라이드 내장 원본 raster 9개 (`03_raw*`, `tools/v4_ch03_raw.py`로 무손실 추출, 이 장은 p16, p19, p20, p21, p22, p25, p28, p46, p47의 큰 그림 사용; 나머지 추출분은 아이콘/중복이라 미사용): 슬라이드 PDF 자체.
- 논문 그림 13개 (`03_paper_*`, `tools/v4_ch03_paper.py`, 200 dpi): HARIVO Fig. 3, 4; CogVideoX Fig. 3, 4, 5; Wan Fig. 5, 9; HunyuanVideo Fig. 8; DiT Fig. 3; ControlNet Fig. 2; SVD Fig. 2; Motion Prompting Fig. 2; Wan-Move Fig. 2.
- 직접 그린 도식 26개 (`03_diag_*`, `tools/v4_ch03_diags_a/b/c.py`, 공통 `v4_ch03_lib.py`): video_tensor, pipeline_shapes, vae_groups, attn_patterns, attn_cost, dit_block, cond_masks, seq_layouts, harivo_shapes, noise_corr, infonce, i2v_concat, wanmove_toy, motionprompting_toy, controlnet_zero, camera_plucker, open_closed, data_funnel, eval_toys, what_when, causal_conv, patchify_toy, trs_toy, rewriter_dist, cfg_toy 등.

## 남은 불확실성 (확인 불가)
- HARIVO mapping network 출력의 실제 상관 구조(논문이 측정하지 않음), p14 QR 목적지.
- Wan prompt rewriter 세부, 2026년 모델(Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2)과 Veo 3, Sora, Kling, Seedance, Genie 3 사양.
- DragNUWA, Tora, Gen-1, Animate Anyone, GameNGen, Genie 2, DIAMOND 구조 세부; p43 데모 영상의 이어지는 내용.
- 퀴즈 범위, "15초=150장" 발언의 원인. 시험 범위를 교수가 직접 말한 구간은 전사에 없음(시험 대비 절은 필자의 학습 가이드).

## 메모
- 이번 라운드에서 만든 모든 `tools/v4_ch03_*.py`는 shebang이 있는 실행 파일이며, 커밋할 때 `git update-index --chmod=+x`로 100755를 확인해야 함(이번 작업에서는 git add/commit을 하지 않음).
- 이미지 alt 텍스트의 대괄호가 마크다운 이미지 정규식을 깨뜨려 소괄호로 바꿨음.
- 임시 파일(논문 PDF, 텍스트 추출)은 scratchpad에만 있음.

## 보강 이력 (round D)
- `## 시험 대비 총정리`(꼭 말할 수 있어야 하는 개념 / 계산 연습 / 서술형 연습 / 시험에서 틀리기 쉬운 포인트) 유지. 추가(part: ch03_05_summary_exam_glossary_appendix.md): `### 한 쪽 요약`(큰 줄기, 방법별 표, 숫자, 평가), `### 꼭 구분할 것`(표 4개: open/closed loop, inflation/video-native 네 축, cross-attention/in-context, Motion Prompting/Wan-Move), `### 예상 질문과 모범 답안`(8문항: 계산/추적, 그림 읽기, 이유, 비교, 한계; 기존 서술형 Q4, Q5의 완성 답안 포함), `### 자주 틀리는 포인트`(12항목, 기존 목록에 없는 `자주 헷갈리는 점` 항목만).
- `### 직접 풀어 보기`는 기존 `계산 연습 (정답 포함)`(10문항)이 같은 역할이라 추가하지 않음. Part B 그림 없음.
- 새 사실/숫자 없이 장 안의 값만 사용. 크기 279 KB -> 297 KB. 슬라이드 감사: thin 0, stacked 0, thin extra 0.
- 백업: parts/backup_round_d/03_03_video_models.md, 03_ch03_05_summary_exam_glossary_appendix.md.
