# 매핑: 03_video_models (video models.pdf, 48p)

전사 파일은 **Week4/week4_lecture_transcript.md (2026-09-21, 75분)** 한 개뿐이다. 교수가 00:00에 "원래 5주 차 계획이었던 비디오 모델"이라고 말하는 것과 슬라이드 내용(Video models, HARIVO, 4축, 조건)이 일치한다. Week5 전사는 대학원생 대리 발표(다른 주제, Audio-Video 논문)라 이 덱과 무관하고, Week2/3/7~11은 grep 결과 이 덱의 키워드(inflation, HARIVO, Wan-Move 등)가 없었다(Week3은 flow matching 선수 지식으로만 연결).
슬라이드 3~16은 교수 본인 논문 HARIVO 설명이고, 17~23의 "Part 1 / 4축 / Timeline" 은 전사에서는 "본격 비디오 모델 4개의 축"으로 압축되어 나온다. 슬라이드 6~8, 14는 5, 4와 중복(전사 구분 없음).

| 전사 (Week4) 시각/줄 | 슬라이드 | 내용 | 신뢰도 |
|---|---|---|---|
| 00:00–01:23 (L10–19) | p1–3 | 일정 안내, 이미지 vs 비디오(시간 축 추가, 30fps) | 높음 |
| 01:23–02:37 (L20–28) | p3 | 비디오 연산/데이터 폭증, 큰 기업만 가능 | 높음 |
| 02:37–05:36 (L29–55) | p4–5, 7–8 | inflation 개념, HARIVO 개요, 데모 영상 | 높음 |
| 05:36–09:35 (L56–77) | p9 | Mapping network | 높음 |
| 09:42–11:45 (L82–101) | p10 | temporal layer, denoising loss + regularization loss | 높음 |
| 11:45–14:39 (L102–117) | p11 | smoothness loss (self-attention map) | 높음 |
| 14:39–19:59 (L119–165) | p12 | contrastive loss (InfoNCE 방식, 저장된 feature) | 높음 |
| 19:59–22:53 (L166–186) | p13 | frame-wise text tokens, 모듈 ablation | 높음 |
| 22:53–23:46 (L187–195) | p4(Public dataset) | 공개 데이터, 워터마크 | 높음 |
| 23:46–25:24 (L197–206) | p15 | inflation 계열 논문 표(VDM, Imagen Video, Align your Latents, SVD, AnimateDiff) | 높음(표는 슬라이드, 설명은 3D U-Net/factorized/SVD 데이터만 구두) |
| 25:24–30:13 (L209–245) | p16 | 한계 3가지: per-frame 2D VAE, factorized attention, frozen prior | 높음 |
| 30:13–31:10 (L246–248) | p17–18 | Part 1 / 4축 예고 | 추정(p17 Part1 슬라이드 자체는 구두 언급 없음) |
| 31:10–36:32 (L249–291) | p19 | Axis 1 latent (3D causal VAE, 1+4+4) | 높음 |
| 36:32–39:52 (L292–305) | p20 | Axis 2 architecture (patchify, full 3D attention) | 높음 |
| 39:52–41:11 (L307–313) | p21 | Axis 3 conditioning (cross-attn vs in-context) | 높음 |
| 41:11–44:00 (L314–343) | p22 | Axis 4 data (VLM recaption, filtering, open-closed gap) | 높음 |
| 44:00–45:55 (L344–351) | p23 | Timeline (오픈/클로즈드 모델 대응) | 높음 |
| 45:55–48:09 (L353–366) | p24–26 | Part 2 도입, What x when 표 | 높음 |
| 48:09–51:49 (L368–399) | p27 | 텍스트 + prompt rewriter | 높음 |
| 51:49–55:08 (L400–420) | p28–29 | 첫 프레임 I2V, 첫/끝 프레임, t2v vs i2v 비교 | 높음 |
| 55:08–56:19 (L422–430) | p31 | Temporal condition 문제, sparse vs dense | 높음 |
| 56:19–58:34 (L432–446) | p32 | Structure (pose/skeleton, ControlNet) | 높음 |
| 58:34–1:00:15 (L451–464) | p33–34 | 궤적 데모 (곰, 마우스 궤적) | 높음 |
| 1:00:15–1:03:28 (L466–490) | p35–36 | Motion Prompting: track, ControlNet 주입 | 높음 |
| 1:03:28–1:05:10 (L490–504) | p37–39 | Wan-Move: first-frame feature 복제, concat, DiT fine-tune | 높음 |
| 1:05:25–1:07:37 (L508–522) | p41, p43 | Viewpoint(카메라), 3D+motion, Motion(DragNUWA 등) | 높음(p43 Motion 슬라이드는 이미지 위주라 구두 설명 일부만 대응; 추정) |
| 1:07:37–1:08:54 (L523–533) | p44 | Audio/Speech/Multi-shot | 높음 |
| 1:08:54–1:12:10 (L534–564) | p45–46 | Action: open loop vs closed loop | 높음 |
| 1:12:10–1:14:33 (L565–577) | p47 | 전체 What x when 요약 | 높음 |
| 1:14:33– (L578–582) | p48 | 질문, 마무리 | 높음 |
