# Multimodal 녹취 <-> 강의자료 내용 기준 매칭표 (통합)

주차 번호가 아니라 내용 기준. 덱별 상세는 아래 각 절 (원본: _map_NN_*.md).

---

# 매핑: 01_intro (슬라이드 `멀티모달및비디오 intro.pdf`, 62p)

- 전사본: Week2 (강의일 2026-09-07, 37:52). 슬라이드 순서와 전사 순서가 거의 일치함. 이 덱을 설명하는 구간은 Week2 전체이며, Week3 이후는 Flow Matching(다음 덱)부터 시작하므로 이 챕터에서는 사용하지 않음(확인: Week3 첫머리가 "플로우 매칭"으로 시작).
- 슬라이드 텍스트는 희박하여 PNG 렌더(100dpi 이하 contact sheet)로 p.3, 5, 10, 12, 14, 15, 17, 22-25, 32, 33, 35, 36, 38-40, 46, 50, 53-62를 직접 확인함. 나머지는 PyMuPDF 텍스트 + 전사 내용으로 판단.

| 전사 파일 | 구간(타임스탬프) | 슬라이드 | 내용 | 신뢰도 |
|---|---|---|---|---|
| Week2 | 00:03-01:58 | p.3-4 | 성적(퀴즈 3회, 출석 1/3 결석 시 F) | 높음 |
| Week2 | 02:58-05:39 | p.5-9 | 진짜/생성 구분, Intelligence=입력->이해->출력 | 높음 |
| Week2 | 05:39-07:47 | p.10-14 | 함수로서의 AI, 규칙 기반 vs 데이터 기반(연차->연봉) | 높음 |
| Week2 | 07:47-10:09 | p.15-18 | 판별 vs 생성, 랜덤 입력, 조건부 생성 | 높음 |
| Week2 | 10:21-11:33 | p.19 | 언어 생성 모델(다음 단어 확률 샘플링) | 높음 |
| Week2 | 11:33-15:05 | p.20-23 | 확산 직관, 2D diffusion | 높음 |
| Week2 | 15:05-18:37 | p.24 | N-D, score, Langevin dynamics | 높음 |
| Week2 | 18:37-20:07 | p.25-29 | DDPM, Stable Diffusion, 다른/틀린 곳 찾기 | 높음(p.25-26) / 추정(p.27-29 세부) |
| Week2 | 20:07-21:00 | p.30-31 | 최신 모델(Flux) | 높음 |
| Week2 | 21:00-24:25 | p.32-33 | Diffusion -> Flow matching, 직선 경로 | 높음 |
| Week2 | 24:25-26:28 | p.34-36 | 제어, Prompt-to-Prompt, consistent/diverse | 높음 |
| Week2 | 26:28-28:13 | p.37-45 | low-poly horse, 텍스트 모호성, Visual Style Prompting | 높음(p.38-40) / 추정(p.41-45) |
| Week2 | 28:13-29:50 | p.46-49 | ControlNet, DreamBooth, DCO, MuDI(개인화) | 추정(논문명은 슬라이드, 전사엔 개념만) |
| Week2 | 29:50-30:55 | p.50-52 | 비디오 생성(Teddy bear, Pyramidal Flow, Mochi) | 높음(p.50) / 추정(p.51-52) |
| Week2 | 30:30-30:55 | p.53-54 | 3D/4D 생성 | 높음 |
| Week2 | 30:55-33:46 | p.55-59 | 편향(간호사, 법관, 군인/ROTC 이미지 검색) | 높음 |
| Week2 | 33:06-34:42 | p.60-61 | 생성의 목표(low-poly horse, 데이터 분포 맞추기) | 높음 |
| Week2 | 34:42-36:44 | p.62, p.3 | 몰아보기, 강의계획, 오디오-비디오 예고 데모 | 추정 |

---

# 매핑: 02_flowmatching (flowmatching.pdf, 57p)

범례: 타임스탬프는 CLOVA 전사 파일의 `mm:ss` / `h:mm:ss` 블록 헤더. 전사는 오인식이 많아 내용 기준으로 매칭함.
Week3 전사의 슬라이드 순서와 강의 순서가 거의 일치한다(강의일 2026-09-14, 74분 57초).

| 전사 파일 | 타임스탬프 / 줄 | 대응 슬라이드 | 내용 요약 | 신뢰도 |
|---|---|---|---|---|
| Week3/week3_lecture_transcript.md | 00:10 ~ 01:07 (L11-20) | p1-3 | 오늘은 플로우 매칭; NeurIPS 2024 튜토리얼 슬라이드; "flow-based model != flow matching" | 높음 |
| Week3 | 01:07 ~ 03:10 (L21-32) | p3-4 | 확산 모델 forward/reverse 용어, 경로가 휘어 학습이 어려움 | 높음 |
| Week3 | 03:10 ~ 04:20 (L32-36) | p5 | score 정의, score matching | 높음 |
| Week3 | 04:20 ~ 06:14 (L37-48) | p6-7 | source/target, 연속시간 Markov process | 높음 |
| Week3 | 06:14 ~ 09:10 (L49-64) | p7-8 | 휘어진 경로 vs 직선 경로, 샘플링 NFE(네트워크 50번 호출) | 높음 |
| Week3 | 09:10 ~ 10:35 (L65-73) | p9 | marginal probability path (주사위 비유) | 높음 |
| Week3 | 10:35 ~ 12:15 (L73-83) | p10-12 | flow = warping psi_t, X_t = psi_t(X_0) | 높음 |
| Week3 | 12:29 ~ 16:38 (L86-111) | p11-13 | velocity u_t, ODE, "velocity가 p_t를 생성", FM의 두 파트(train/sample) | 높음 |
| Week3 | 16:38 ~ 20:08 (L111-137) | p14-16 | 선형 보간, 파이썬 코드(2D, 10000 iter), target = x1-x0 | 높음 |
| Week3 | 20:08 ~ 24:49 (L137-163) | p17-20 | 조건부 flow로 전체 flow 구성, marginalization trick | 높음 |
| Week3 | 24:49 ~ 26:53 (L164-178) | p19-20 | FM loss와 CFM loss 동치, "이것만 기억" 요약 | 높음 |
| Week3 | 26:53 ~ 29:29 (L178-197) | p21-22 | 이미지(고차원) 확장, image-to-image translation(사람얼굴->고양이) | 높음 |
| Week3 | 29:39 ~ 32:18 (L198-221) | p23-26 | conditioning(클래스 레이블), 하나의 네트워크로 모든 조건 | 높음 |
| Week3 | 32:18 ~ 33:34 (L222-234) | p27-30 | conditioning 예시, classifier-free guidance | 높음 (p28 CFG는 짧게만 언급) |
| Week3 | 33:34 ~ 36:08 (L234-248) | p31-34 | FM도 여전히 휨; 직선 불가능한 이유, one-step vs iterative | 높음 |
| Week3 | 36:08 ~ 38:09 (L248-262) | p34-37 | 무작위 coupling 시 교차(crossing), 평균 velocity | 높음 |
| Week3 | 38:09 ~ 42:39 (L262-282) | p38-41 | reflow(rewiring), transport cost 감소, 삼각부등식, 반복 시 직선화 | 높음 |
| Week3 | 42:39 ~ 45:05 (L283-297) | p42 | marginal preserving (in/out flow 동일) | 높음 |
| Week3 | 45:05 ~ 47:45 (L298-310) | p43-45 | FLUX / FLUX.1 Kontext 예시 | 높음 |
| Week3 | 47:45 ~ 51:22 (L311-335) | p46 | discussion: 이미지/비디오에서 얼마나 직선인가, reflow 오차 | 추정 |
| Week3 | 51:27 ~ 55:30 (L336-372) | p32,38 (직선화 목적) | 학생 질문 "왜 직선화?" -> 속도 vs 정확도 설명 | 높음 |
| Week3 | 56:12 ~ 1:02:24 (L373-416) | p23-26 (조건/데이터쌍) | 조건 여러 개, 데이터셋 준비 질문 | 추정 |
| Week3 | 1:02:24 ~ 1:08:11 (L417-455) | p47-51 | reflow의 분포 drift, fake pair vs real pair | 높음 |
| Week3 | 1:08:11 ~ 1:09:41 (L455-462) | p52-53 | conic reflow (실 샘플 + 섭동) | 높음 |
| Week3 | 1:09:41 ~ 1:12:27 (L462-472) | p54-55 | curvature, Initial Velocity Delta(IVD) | 높음 |
| Week3 | 1:12:27 ~ 1:14:51 (L473-490) | p56-57 | 실험(LSUN Bedroom), 마무리 | 추정 (전사 훼손) |
| Week2/week2_lecture_transcript.md | 11:33 ~ 12:46 (L89-95), 21:00 ~ 24:25 (L144-165) | p4-6, p32 (개요) | 확산 모델 직관, "수학적으로 diffusion=flow matching"이라는 언급, 다음 시간 예고 | 높음 (개요/예고 수준) |
| Week7/week7_lecture_transcript.md | 00:53 ~ 02:16 (L16-22) | p6, p14-16 | 복습: 쉬운 분포->생성 대상 함수, velocity 학습, 선형 보간 | 높음 |
| Week8/week8_lecture_transcript.md | L165, L216-234 | (없음, 응용) | 비디오 forcing에서 flow matching loss를 프레임별로 사용 | 추정 (이 덱의 직접 범위 아님) |
| Week4/week4_lecture_transcript.md | L303 | (없음) | "지난 시간 flow matching 모델의 velocity로 생성" 언급 | 추정 |

슬라이드 범위 메모: p4-5 슬라이드는 이미지/히트맵 위주라 전사로 보완. p44-45는 FLUX 이미지, p56은 표 이미지.

---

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

---

# 매핑: 04_genception (GenCeption.pdf, 26p)

슬라이드 파일: Week4/GenCeption.pdf (폴더는 Week4지만 실제 강의는 Week5 녹취). 확인 근거: Week5 녹취가 두 논문(Video models are zero-shot learners and reasoners / GenCeption)을 슬라이드 순서대로 설명. 녹취 머리말에 "대학원생 대리 발표, 녹음은 발표 도중부터 시작, 슬라이드 없음(퀴즈 주차)"이라 적혀 있으나 내용은 이 덱과 일치.

| 녹취 파일 | 시각 | 슬라이드 | 내용 | 신뢰도 |
|---|---|---|---|---|
| Week5 | 00:00-00:48 | p.2-3 | NLP 인터페이스 통일 vs CV 태스크별 모델 | 높음 |
| Week5 | 00:48-02:30 | p.3-4 | SAM/Depth Anything/YOLO, 범용 비디오 파운데이션 3요건 | 높음 |
| Week5 | 02:30-03:48 | p.5-6 | 두 논문의 역할 구분(검증 vs 활용 가능화) | 높음 |
| Week5 | 03:48-06:05 | p.7-8 | Veo 3, 프롬프트만, 엣지 디텍션 예, 능력 계층 | 높음 |
| Week5 | 06:05-08:11 | p.9-11 | 성공률 편차, 물성, 편집 한계 | 높음 |
| Week5 | 08:11-09:36 | p.12 | CoT와 CoF, 미로 비교(이미지 vs 비디오) | 높음 |
| Week5 | 09:36-11:09 | p.13 | Veo3 한계(프레임 선택, 정확한 수치 출력 불가) | 높음 |
| Week5 | 11:09-12:35 | p.14-15 | GenCeption 목표, VisionBanana | 높음 |
| Week5 | 12:35-14:27 | p.16-17 | 원스텝 파인튜닝, MLP 디코더 | 높음 |
| Week5 | 14:27-16:32 | p.17-18 | 하나의 아키텍처/로스, Blender 합성 7,500 비디오 | 높음 |
| Week5 | 16:32-17:19 | p.19-20 | 데이터 효율 | 중간 (녹취 일부 누락) |
| Week5 | 17:19-18:04 | p.21 | 백본 비교 Wan2.1 vs V-JEPA/VideoMAE | 중간 |
| Week5 | 18:04-19:10 | p.22 | 사전학습 레이어 이전량과 학습 속도 | 높음 |
| Week5 | 19:10-19:44 | p.23 | 전문가 vs 제너럴리스트 | 높음 |
| Week5 | 19:44-20:59 | p.24 | 일반화(단일 인물 합성 -> 다인/동물) | 높음 |
| Week5 | 20:59-22:14 | p.25 | 요약 | 높음 |
| Week5 | 22:14-24:54 | p.26 | 토론(비용 1.1B vs 14B, RGB 한계, Cosmos 3) | 높음 |
| Week4 | 00:00-01:00 부근 | - | 이 덱 예고(5주차에서 다룸) | 중간 |

---

# 05_world_models 매핑표

- 슬라이드: Week7 `멀티모달및비디오 world models.pdf` (34p, 텍스트 희박, 전 페이지 이미지 렌더링 후 확인)
- 녹취: Week7 `week7_lecture_transcript.md` (508줄, 69분 53초, 2026-10-12 강의). 한 녹취에 두 덱이 섞여 있음.
- 덱 분리 기준: 00:00~43:08 = 본 덱(world models, 비디오 모델에서 월드 모델로). 43:08~끝(44:10 이후) = "world models for RL" 덱(Ha & Schmidhuber식 V/M/C, 드림 학습). 슬라이드 p34가 "World model for RL (separate slides)"로 명시적으로 넘기는 지점이고, 녹취 44:10에 "슬라이드를 2개 올려드렸는데 다음 게 이거예요"로 전환된다. 43:08 이후는 다른 작성자 담당이며 본 챕터에서는 연결 설명만 짧게 다룬다.
- 슬라이드 PDF 텍스트 자체에는 Ha&Schmidhuber/Dreamer/Sora 언급 없음. 슬라이드에 등장하는 이름: Veo 3, Genie 3(2025), Genie 2, GameNGen, DIAMOND, Cosmos 3(2026), Diffusion Forcing, CausVid, Self-Forcing, Causal Forcing, Helios, VideoPhy, Physics-IQ, PhyWorldBench, WorldScore, HARIVO, UniState(자사 연구실).

| 녹취 파일 | 시각 / 줄 | 내용 | 슬라이드 | 신뢰도 |
|---|---|---|---|---|
| week7 | 00:00-00:53 / L10-13 | 오늘 흐름(비디오-월드-forcing-physics), 오디오 비디오는 뒤로 | p1-2 | 높음 |
| week7 | 00:53-03:10 / L15-26 | 플로우 매칭, 비디오 모델, T2I 확장 리캡 | p3-7 | 높음 |
| week7 | 03:10-06:06 / L28-47 | "무엇 x 언제" 표, 방향키 액션 입력 | p8, p10-11 | 높음 |
| week7 | 06:06-10:16 / L48-81 | 월드 모델 정의(이미지=스냅샷, 비디오=촬영, 월드=액션에 반응) | p9 | 높음 |
| week7 | 10:16-16:45 / L82-127 | 오픈 루프 vs 클로즈드 루프, 물병 예시 | p8, p12 | 높음 |
| week7 | 16:45-18:29 / L128-141 | 인터랙티비티 3요건(causal, real-time ~16fps, 무한 길이) | p13 | 높음 |
| week7 | 18:29-21:57 / L142-171 | 양방향 어텐션 문제, 자기회귀 생성, causal mask | p14-16 | 높음 |
| week7 | 21:57-26:18 / L171-199 | 학습/샘플링 조건 불일치, forcing 예고 | p17 | 높음 |
| week7 | 26:35-28:04 / L201-213 | 의자 발굴 영상, 사람이 사라짐, 비디오 vs 월드 | p20-21 | 높음 |
| week7 | 28:04-31:35 / L214-238 | 피지컬 AI 3분할 구조 vs 하나의 모델(Cosmos 3), 데이터 수집 비용 | p22-24 | 높음 |
| week7 | 31:59-33:44 / L239-248 | Cosmos 3 아키텍처(AR/diffusion 서브시퀀스) | p25 | 높음 |
| week7 | 33:44-36:08 / L249-266 | 용도(합성 데이터, 태스크 특화), 오픈소스 | p26-28 | 높음 |
| week7 | 36:15-37:40 / L269-276 | 쿠션 위 물체 예시, 물리 평가 방향 | p29-30 | 높음 |
| week7 | 37:40-39:53 / L276-290 | 마인크래프트 월드 모델, 월드 디노이저/카메라 모델/월드 프로젝션/픽셀 디노이저 | p31-32 | 높음(p32 도식은 이미지로 확인, 모듈명은 녹취 오인식 보정) |
| week7 | 39:53-43:08 / L291-317 | 자체 연구 UniState(객체 상태 제어) | p33 | 추정(슬라이드는 링크와 3장 이미지뿐, 녹취가 설명) |
| week7 | 43:08-44:10 / L317-326 | 본 덱 정리 및 RL 덱으로 전환 | p34 | 높음 |
| week7 | 44:10-1:09:53 / L324-508 | 멘탈 모델, V/M/C, 롤아웃, 드리밍, 온도 tau | RL 덱(타 작성자) | 높음(덱 귀속) |

## 오인식 보정 메모 (녹취)
- "디피션 폴싱 / 피스" -> Diffusion Forcing / physics. "bo 3" -> Veo 3. "미디어" -> Veo(문맥상 비디오 모델). "뮤지컬 AI" -> Physical AI. "캐서/커설" -> causal. "컨설 어텐션" -> causal attention. "오픈 루크/클로스트 룸/클로즈드 룸" -> open loop / closed loop. "코스모스라는 에피디아" -> NVIDIA Cosmos. "월드 디노 유저/셀 기노미저" -> World Denoiser / Pixel Denoiser. "템플릿처" -> temperature.
- Week8(forcing), Week9(physical ai) 덱은 본 챕터 범위 밖(별도 챕터). 본 덱 p17, p30 등이 그쪽 예고편 역할.

---

# 매핑표: 06_world_models_RL (슬라이드 25p) <-> 전사

- 슬라이드: `Multimodal/Week7/멀티모달및비디오 world models for RL.pdf` (어영정, 25p, 텍스트 거의 없음 -> 전 페이지 이미지 렌더 후 확인)
- 전사: `Multimodal/Week7/week7_lecture_transcript.md` 하나뿐. 같은 날 앞부분(약 0:00~44:10, 전사 1~323행)은 형제 덱 'world models'(비디오 모델 -> 월드 모델, Cosmos 등), 뒷부분 **44:10 (324행) ~ 1:09:39 (끝, 508행)** 이 이 덱(RL용 월드 모델 = Ha & Schmidhuber 2018 World Models 논문 소개). 경계는 교수 발언 "이제 월드 모델을 만드는 이유 중에 하나가 ... 에이전트를 학습하는 거라고 했잖아요. ... 제가 슬라이드를 2개 올려드렸는데 다음 게 이거예요"(44:10~44:44)로 판단. 신뢰도 높음.
- Week2,3,4,5,8,9,10,11 전사에는 'world model/월드 모델/Dreamer/dream' 언급이 0건(grep 확인). 따라서 이 덱 근거는 Week7 후반부뿐.
- 줄 번호는 위 전사 파일 기준. 타임스탬프는 해당 화자 블록 시작 시각.

| 전사 구간 (행 / 시각) | 내용 요약 | 슬라이드 p. | 신뢰도 |
|---|---|---|---|
| 324-334 / 44:10-45:xx | 월드 모델 복습, "이미지=스냅샷, 비디오=촬영, 월드 모델=돌아가는 것까지" 모델링, 이 덱 시작 | p1-p2 | 높음 |
| 335-347 / 45:xx-47:35 | 카페 계산대 색 vs 위치 질문, 필요한 것만 기억 | p2, p6 | 높음 |
| 348-353 / 47:35 | 자전거 페달 상상, "멘탈 모델 오브 더 월드" | p3 | 높음 |
| 354-358 / 48:11 | Forrester 인용문, 선택된 개념만 기억 | p4 | 높음 |
| 359-364 / 48:50 | 거꾸로 핸들 자전거 일화 (사족) | (슬라이드 없음, p3 연관) | 추정 |
| 365-372 / ~49:xx-50:01 | 타자 스윙 만화, 시간을 공간으로 지각 | p5 | 높음 |
| 373-376 / 50:58 | 좋은 표현 -> 강력한 policy | p7 | 높음 |
| 379-388 / 51:29-52:xx | CarRacing 회색 길/초록 잔디, 밝은 블록 구분 불필요 | p8 | 높음 |
| 389-392 / 52:50 | 에이전트 = V + M + C 개관 | p9 | 높음 |
| 393-403 / ~53:xx-54:53 | Vision(VAE), z는 compact, 인터랙티브 z 슬라이더 | p10, p11 | 높음 |
| 406-412 / 54:53-56:18 | Memory(RNN + MDN), 과거->미래 예측, MDN 설명은 생략, V+M = World Model | p12, p13, p14 | 높음 (p13 MDN 스케치는 "너무 욕심" 발언으로 생략 확인) |
| 414-422 / 56:18-57:31 | Controller = policy, 선형 1층 | p15 | 높음 |
| 423-436 / 57:31-58:48 | 전체 결합, rollout 정의, 비디오 모델의 closed-loop 연결 | p16 | 높음 |
| 438-452 / 1:00:09-1:02:06 | V만 vs V+M (꿈틀거림), 점수 비교 | p17, p18 (표는 이미지) | 높음 (p18 표 수치는 슬라이드 이미지에서 읽음) |
| 455-461 / 1:02:06-1:03:xx | 카페 줄서기 상상 = dreaming, VizDoom 회피 | p19, p20 | 높음 |
| 460-464 / 1:03:28 | 꿈속 학습 에이전트의 cheating (이전 슬라이드와 다른 환경에서 정책 실행) | p21, p22 | 추정 (전사가 p21/p22 경계를 말로 구분하지 않음) |
| 468-487 / 1:03:56-1:06:19 | 온도 tau, nightmare, 인터랙티브 데모 슬라이더 | p23, p24 | 높음 |
| 489-496 / 1:06:19-1:07:47 | 진짜 환경 학습 vs dream 학습 구분, 렌더링 적게/빠른 학습, 유용한 신호만 모델 | p21(?), p25 | 높음 (p25 문구와 일치) |
| 497-508 / 1:09:00-1:09:39 | 오늘 전체 정리 (두 덩어리: 월드 모델 성질/접근, 월드 모델 위 에이전트 학습) | (슬라이드 없음) | 높음 |

## 전사 오인식 교정 메모
- "컨트롤러/아트롤러", "폴리스티/플리시" = policy. "제트/제2" = z. "인코더"=encoder.
- "레버리지 스코어" -> 슬라이드는 "Average Score over 100 Random Tracks". "미스룸" -> VizDoom (슬라이드 p20). "템플릿/템플릿처" -> temperature (tau). "채팅" -> cheating. "닉스처 앤스티 네트워크" -> Mixture Density Network. "이전 모델만" (1:00:09) -> 비전(V) 모델만. "크로스트 롭" -> closed-loop (형제 덱에서 설명했다고 발언). "롤리 돌린다/아웃이 펴진다" -> rollout 어원 설명.
- 슬라이드 p9의 시각 라벨 "1s, 3s, 2s"는 time step 표기로 보이며 교수 발언으로는 설명되지 않음.

---

# 매핑: 07_forcing (슬라이드 `멀티모달및비디오 forcing.pdf`, 38p) ↔ 강의 녹취

녹취 파일: `D:\project\YSAI-26-2\Multimodal\Week8\week8_lecture_transcript.md` (2026-10-19 강의, 58분 24초, 368줄).
이 녹취에는 `MM:SS` 타임스탬프가 없다. 아래 위치는 **줄 번호**로 표기한다. 다른 주차 녹취는 forcing 내용을 다루지 않는다(Week9는 시험 공지 후속만 해당).
슬라이드는 텍스트가 거의 없어 이미지로 렌더링해 확인했다(p14, 16, 17, 21, 25, 26, 28, 32 등). 녹취 머리말에 "슬라이드: 미업로드"라고 되어 있으나 PDF는 Week8 폴더에 있다.

| 녹취 줄 | 내용 | 슬라이드 p | 신뢰도 |
|---|---|---|---|
| L10-27 | 월드 모델 복습, AR 비디오 생성, 통 생성 DiT의 train/sample 불일치 | 3-6 | 높음 |
| L28-50 | Forcing의 목표, DiT vs AR 장단점(화질/스트리밍), 왜 DiT 먼저 학습 후 AR 주입 | 7-8 | 높음 |
| L52-68 | RNN형 동작, Causal attention 마스크 | 9 | 높음 |
| L71-83 | 언어모델 Teacher Forcing 설명 | 10 | 높음 |
| L84-98 | 비디오 Teacher Forcing, 결합확률 식 | 11 | 높음 |
| L99-113 | Diffusion Forcing (클린 -> 노이지, 프레임별 t) | 12 | 높음 |
| L114-121 | TF vs DF 비교 (공유 t vs 독립 t, "30" 예시) | 13 | 높음 |
| L122-158 | 개념 그림(축 설명, full-seq / TF / DF의 샘플링과 학습) | 14 | 높음 |
| L163-175 | 함정: frame-wise loss, Exposure bias, 모델 A/B/C 예시 | 15-16 | 높음 |
| L176-183 | Self Forcing 아이디어 (자기 출력으로 학습, TF 제거) | 17 | 높음 |
| L184-192 | 3종 나란히 비교, post-training, self-rollout | 18 | 높음 |
| L194-208 | KV caching 설명 (추론 전용) | 19 | 높음 |
| L209-213 | 학습/추론 mismatch | 20 | 높음 |
| L214-232 | 학습 중 KV caching, 마스크 불필요, Flash Attention | 21 | 높음 (L224-225는 교수가 슬라이드 가림을 언급) |
| L233-239 | Holistic distribution matching loss | 22 | 중간 (교수가 "자세한 설명 안 함". DMD라는 이름은 슬라이드 27/32에서 확인) |
| L240-262 | 긴 비디오, 슬라이딩 윈도우, 양방향은 KV 못 씀, 재계산 문제 | 23-25 | 높음 |
| L263-275 | Rolling KV cache | 26 | 낮음 (교수가 "방식을 까먹었다"며 설명 포기, 논문 참조로 넘김) |
| L276-282 | 구현 디테일, frame-wise vs chunk-wise (chunk=3) | 27 | 높음 |
| L283-299 | VBench, throughput/latency 비교 | 28-29 | 높음 (L292-298 교수 예시 수치가 횡설수설, 표 수치로 재구성) |
| L301-311 | 정성 비교, Exposure bias 사례 | 30-31 | 중간 |
| L312-313 | Ablation | 32 | 중간 |
| L315-326 | 응용(any-conditional DiT), MotionStream | 33-34 | 높음 |
| L328-333 | 후속 forcing 논문(Pack/Rolling/Memory/...) | 35-36 | 높음 |
| L337-364 | 시험(중간고사) 공지, 점수 비율 | 37 | 높음. 단, Week9 L19에서 중간고사 취소됨 |

## 오인식 보정 메모
- "폴싱/피처 폴싱/티션 폴싱/디피션 폴싱" = forcing / teacher forcing / diffusion forcing
- "커서 어텐션/커슬/커설" = causal attention, "케이브/KB/kv" = KV
- "골드 모델" = world model(L49), "오토리그레스/오토레이" = autoregressive
- "홀리스틱 디트레션 매칭" = holistic distribution matching, "스루풋/레이턴시/익스포저 바이러스" = throughput/latency/exposure bias
- "1 2.1" = Wan2.1, "스카이힐스" = SkyReels, "퍼즈빌드" = Pyramid Flow(추정, 표에는 SkyReels-V2, MAGI-1, CausVid, NOVA, Pyramid Flow)
- L216 "플로우 매칭": 이 모델의 학습 목적이 flow matching 계열임을 전제

---

# 매핑: 08_physical_ai (슬라이드 `멀티모달및비디오 physical ai.pdf`, 37p <-> Week9 녹취)

녹취: `Week9/week9_lecture_transcript.md` (2026-10-26, 76분 21초, CLOVA 자동전사, 오인식 많음). 라인은 파일 줄번호.
슬라이드는 37장 전부 PNG로 렌더링해 확인함. 다른 주차(Week2~11) 녹취는 이 덱과 직접 대응하는 구간 없음(Week9 외 참조 안 함, 아래 "교차" 참고).

| 녹취 구간 (타임스탬프 / 줄) | 내용 | 슬라이드 | 신뢰도 |
|---|---|---|---|
| 00:00-01:32 / L12-23 | 7주차 파일 안내, 중간고사 미실시, 퀴즈2 다음 주로 연기 | p.2(강의계획), p.37 | 상 |
| 01:32-03:17 / L24-36 | 지난 흐름 복습(flow matching -> video -> world model), 월드모델의 동기(자율주행 사고 데이터) | p.3 | 중 (오인식 심함) |
| 03:17-04:54 / L37-39 | General-purpose agent = sequential decision making 문제, 액션 예시(로봇팔/운전대/브레이크) | p.3 | 중상 |
| 04:54-06:34 / L41-49 | "비디오 모델 == policy?" 질문, policy 정의, 논문 2편 소개, 논문 고르는 팁(좋은 저자) | p.3, p.4 | 상 (팁 부분은 오인식으로 중) |
| 06:34-08:41 / L50-58 | UniPi 제목 소개, 구글 블로그 그림, "생성된 비디오에서 control action을 뽑을 수 있으면 Yes" | p.5, p.6 | 상 |
| 08:41-09:38 / L59-66 | UniPi 그림 설명 (텍스트+첫 프레임 -> 비디오 -> 로봇 액션) | p.6 | 상 |
| 09:38-16:23 / L67-97 | 왜 중요한가: MDP(상태 인터페이스, reward, dynamics가 환경/에이전트마다 필요) vs 통합 예측 의사결정(비디오=상태) | p.7, p.23(RL 그림 재등장) | 상 (축구 에이전트 예시는 p.23 이미지와 대응하나 이 시점에 보였는지는 중) |
| 16:23-18:39 / L99-110 | reward 불필요(비디오 데이터가 암묵적 reward), 비디오 모델 교체 가능(Cosmos, Wan 등) | p.7 | 중 (모델명 오인식) |
| 18:39-22:49 / L111-141 | 비디오 생성: 첫 프레임 tiling으로 trajectory consistency, 계층적(coarse-to-fine) temporal super-resolution | p.8, p.9, p.10 | 상 |
| 22:49-26:57 / L141-153 | 두 번째 단계 inverse dynamics, forward/inverse kinematics 비유, 작은 모델을 task별로 학습 | p.8, p.11 | 상 |
| 26:57-28:34 / L155-158 | H개 프레임에 대한 액션 실행 -> 새 관측 -> 첫 프레임으로 재사용(receding horizon식 폐루프) | p.12 | 상 |
| 28:43-31:23 / L164-179 | 평가: FID/FVD 대신 task completion(성공/실패), place/relation, 판정은 시뮬레이터 또는 VLM(논란) | p.13 | 상 |
| 31:23-34:55 / L178-199 | seen/novel, 대부분 baseline은 novel에서 약함, UniPi 우위, combinatorial generalization 설명 | p.13, p.14, p.15, p.16 | 상 |
| 34:55-37:57 / L200-218 | 비디오 모델의 조합 일반화 (주황 블록 왼쪽 빨강 등), 아기 얼굴 수염 비유 | p.15, p.16 | 중 (비유 부분 오인식) |
| 37:57-39:39 / L220-231 | 실세계 전이(바나나/팬 등) | p.17 | 중 |
| 39:39-40:30 / L231-236 | 사전학습 비디오 모델이 도움, 비디오 모델이 좋아지면 policy도 좋아짐 | p.18 | 중 |
| 40:30-41:58 / L238-241 | UniPi 결론: 비디오=액션/관측의 universal interface, 텍스트=태스크 기술 인터페이스 | p.19 | 상 |
| 41:58-43:28 / L243-249 | 열린 문제: 텍스트 조건의 모호성(앞으로 걸어가라 vs 문 밀고 걸어가라), 속도 선택 | (슬라이드 없음, 구두) | 중 |
| 44:13-46:28 / L260-271 | PhysWorld 소개: 이미지->비디오->월드, 비디오 속 손이 로봇이 아니라 사람 손 | p.20 | 중상 |
| 46:28-49:13 / L274-288 | 맥락 설명: VLM vs VLA vs image-to-video (컵 예시) | p.21 | 상 (표가 슬라이드에 있음) |
| 49:13-50:59 / L288-296 | UniPi의 한계: task마다 inverse dynamics 학습, GT action-video pair 필요 | p.22 | 상 |
| 50:59-52:06 / L299-311 | 실세계 RL의 어려움(강아지 로봇 72분 영상) | p.23, p.24 | 상 |
| 52:06-53:36 / L314-323 | 월드모델 안에서 RL (Veo 비디오 영상) | p.25 | 중상 |
| 53:36-55:20 / L324-334 | RL이 필요로 하는 것(environment, reward) -> world model + reconstruction으로 대체 | p.26 | 상 |
| 55:20-57:41 / L334-345 | 전체 파이프라인: 이미지+텍스트 -> 비디오 -> depth -> 4D point cloud -> mesh -> 시뮬레이션 씬 | p.27, p.28 | 상 |
| 57:41-58:30 / L347-349 | RL 수행, 실세계 zero-shot 배포 (교수 "zero-shot이라 부르기엔 아쉽다" 뉘앙스) | p.29, p.30 | 중 |
| 59:11-1:00:23 / L354-362 | 물리 속성: VLM으로 질량 추정, 물리 엔진 | p.31 | 상 |
| 1:00:23-1:01:52 / L364-369 | gravity alignment, collision optimization, 점군의 빈 공간 문제 | p.32 | 중상 |
| 1:01:52-1:05:34 / L372-399 | Reward: object tracking reward(식 8), grasp reward(식 9) | p.33 | 상 (식은 슬라이드로 확정) |
| 1:06:15-1:08:25 / L403-416 | 비디오 생성기별 usable 비율(Veo3 70, Tesseract 36, CogVideoX 4, Cosmos-2B 2), 결론 | p.34, p.35 | 상 (수치는 슬라이드) |
| 1:08:25-1:09:52 / L417-419 | 두 논문 합쳐 요약, "비디오 모델 == policy", 다음 주 예고 | p.35, p.36, p.37 | 상 |
| 1:10:16-1:16:18 / L426-463 | Q&A (비디오 예측과 실제 결과의 불일치가 괜찮은가, 60% 성공, 깊이/센서, 중간 경로만 사용하는 방식) | (슬라이드 없음) | 하 (오인식 심함, 질문 내용 일부 추정) |

## 교차 참고
- 다른 주차(Week 2-8, 10, 11)의 녹취는 이 덱의 직접 근거로 쓰지 않았다. Week9 초반(L24-36)이 이전 주차(flow matching, video model, world model)를 복습하므로 해당 개념은 해당 장(01~07)과 연결하라.
- Week11 VLM/VLA 덱은 이 덱 p.21의 VLM/VLA 정의를 확장한다 (본 장에서는 p.21 표와 Week9 구두 설명 범위로만 서술).
- 슬라이드 p.20, p.28-30은 이미지 중심이라 위 라벨은 그림 확인 + 녹취 대응으로 판단.

---

# 매핑: 09_audio_video (Week10 `week10_lecture_transcript.md` <-> `멀티모달및비디오 08 audio-video.pdf`)

녹취는 슬라이드 p.2 설명 도중부터 시작. 슬라이드 p.10-15는 텍스트 없는 그림(guidance 복습), p.35-41은 JAM-Flow 그림 위주.

| 녹취 구간 | 내용 | 슬라이드 | 신뢰도 |
|---|---|---|---|
| 00:00-01:06 | A2V 과업 예시(개 짖음, 볼링) | p.2 | 높음 |
| 01:06-02:21 | 과업 이름의 암묵적 텍스트 가정 | p.2 | 높음 |
| 02:21-03:45 | 기존 방법: magnitude 기반, 사자 예시 | p.3 | 높음 |
| 03:45-05:09 | audio-to-text projection 한계(시간축 비공유) | p.3 | 높음 |
| 05:09-07:27 | Syncphony 입출력, 텍스트 전층/오디오 후반층, autoregressive 장기 생성 | p.4-5 | 중간(구조도 그림 기반) |
| 07:27-14:05 | cross-attention, RoPE, 25fps/0.04초 정렬 | p.4-5 | 높음 |
| 14:05-14:52 | RoPE 없으면 sync 불량 | p.4 | 높음 |
| 14:52-16:19 | 사전학습 DiT 초기화, 초반 freeze, audio projector | p.4-5 | 중간 |
| 16:19-18:43 | 표준 loss 한계, 두 기법 소개, 모션 국소성 | p.5-7 | 높음 |
| 19:02-24:37 | Q&A(linear가 공간 맞춤, 시간 해상도, 특별 loss 없음) | 슬라이드 없음(p.4-5 인접) | 중간 |
| 24:37-26:54 | Motion-aware Loss 수식 | p.8 | 높음 |
| 26:54-28:14 | Audio Sync Guidance 구조 | p.9 | 높음 |
| 28:14-36:44 | guidance 복습: conditioning, classifier/CFG, implicit classifier | p.10-22 | 높음 |
| 36:54-37:37 | Q&A: 비디오만 생성 후 오디오 합침 | 슬라이드 없음 | 높음 |
| 37:37-39:19 | 정성 결과(가이던스/모션 loss ablation) | p.23-24 | 중간 |
| 39:19-41:43 | 기존 지표 문제, CycleSync, 상관 | p.25-28 | 높음 |
| 41:43-44:00 | 정량 결과, 최신 모델 적용, 요약 | p.29-31 | 중간 |
| 44:00-45:51 | JAM-Flow 개요, flexible 입력 | p.32-33 | 높음 |
| 45:51-47:52 | MM-DiT, joint self-attention | p.34 | 높음 |
| 47:52-49:06 | 오디오-모션 MM-DiT, selective fusion | p.35-36 | 높음 |
| 49:06-50:00 | aligned RoPE | p.37 | 중간 |
| 50:00-54:06 | asymmetric masks(모션 local/오디오 global) | p.38 | 중간(51:20-52:00 전사 혼란) |
| 54:13-56:25 | inpainting loss, 마스크 | p.39 | 높음 |
| 56:25-1:00:05 | mel-spectrogram, keypoint, 입 4/21, LivePortrait/Vocos | p.35, p.40 | 높음 |
| 1:00:05-1:01:54 | 결과 시연, 다국어 립싱크, 종료 | p.41-42 | 중간 |

---

# 10_vlm 매핑표 (transcript -> 슬라이드)

- 슬라이드: `Week11/멀티모달및비디오 09 vlm.pdf` (38p)
- 녹취: `Week11/week11_lecture_transcript.md` (CLOVA 자동 전사, 87분). 타임스탬프는 녹취 파일의 `참석자 1 mm:ss` 헤더 기준. 줄번호는 같은 파일의 line.
- 확신도: 높음 = 슬라이드 키워드와 발화가 직접 일치 / 중간 = 흐름상 일치, 슬라이드 번호 인접 추정 / 낮음 = 오인식이 심해 문맥으로만 추정

| 녹취 (파일: 시각, line) | 슬라이드 | 내용 | 확신도 |
|---|---|---|---|
| week11: 00:16-08:12 (L14-L52) | p.2-7 | So far / Why VLMs in a generative-model course (조건 인코더, 데이터 엔진, 평가자 VLM-as-a-judge) | 높음 |
| week11: 08:42-14:12 (L57-L98) | p.9 | CLIP, N x N 유사도 행렬, 대칭 InfoNCE 수식 | 높음 |
| week11: 15:22-16:43 (L103-L113) | p.10 | CLIP zero-shot 분류 ("a photo of a {class}") | 높음 |
| week11: 17:19-19:56 (L116-L133) | p.11 | SigLIP, softmax -> pairwise sigmoid | 높음 |
| week11: 20:08-23:50 (L136-L158) | p.12 | CLIP/SigLIP 한계 (글로벌 벡터, 카운팅, 공간관계, bag of words) | 높음 |
| week11: 24:00-27:22 (L161-L183) | p.13-14 | VLM 공통 템플릿 (vision encoder -> connector -> LLM), 설계 선택 | 높음 |
| week11: 28:01-33:50 (L186-L221) | p.15 | Flamingo, Perceiver Resampler, 64 토큰, 비디오 프레임 | 높음 |
| week11: 34:31-38:12 (L227-L248) | p.16 | BLIP-2 Q-Former, 32 queries, 2 stage (ITC/ITM/ITG) | 높음 |
| week11: 39:11-41:34 (L254-L271) | p.17 | LLaVA, CLIP ViT-L/14, MLP 2층, GPT-4 instruction 데이터 | 높음 |
| week11: 42:21-44:55 (L274-L295) | p.18 | 해상도 vs 토큰 수, LLaVA-1.5 multi-resolution (split + resize) | 높음 |
| week11: 45:23-46:25 (L298-L305) | p.19 | Qwen2-VL dynamic resolution (녹취 "q1/qn" = Qwen) | 높음 |
| week11: 46:57-47:59 (L308-L311) | p.20 | 커넥터 비교표 | 높음 |
| week11: 47:59-49:08 (L314-L325) | p.22 | 3단계 파이프라인 (alignment, SFT, preference) | 높음 |
| week11: 50:21-51:24 (L329-L340) | p.23 | 데이터 (LAION, CC, MMC4, OBELICS, OCR/chart) | 높음 |
| week11: 52:48-55:52 (L343-L368) | p.24 | 환각 + preference (RLHF, RLAIF-V, DPO; 녹취 "BPO" = DPO) | 높음 |
| week11: 55:52-57:41 (L370-L379) | p.25 | 단계별 freeze/train 표 | 높음 |
| week11: 57:41-59:00 (L382-L388) | p.26-27 | 비디오가 어려운 이유 (프레임 수 x 토큰) | 중간 (36,864 수치는 슬라이드만) |
| week11: 59:01-1:00:52 (L391-L402) | p.28 | 프레임 샘플링 (uniform, keyframe, dynamic FPS) | 높음 |
| week11: 1:00:52-1:03:00 (L403-L412) | p.29 | 토큰 압축 (pooling, LLaMA-VID 프레임당 2토큰, token merging) | 높음 |
| week11: 1:03:00-1:06:38 (L413-L433) | p.30 | M-RoPE, Qwen2.5-VL 절대 시간 정렬, 3D RoPE 연결 | 높음 |
| week11: 1:07:11-1:10:53 (L436-L457) | p.31 | 긴 비디오 (메모리 뱅크, 스트리밍, 클립 분할+RAG), 열린 문제 | 높음 |
| week11: 1:11:23-1:15:39 (L463-L482) | p.32-33 | 이해+생성 통합, Chameleon early fusion (VQ 손실) | 높음 (모델명은 슬라이드에서) |
| week11: 1:15:39-1:17:58 (L484-L500) | p.34 | Transfusion (두 손실, causal + bidirectional) | 높음 (녹취 모델명 미인식) |
| week11: 1:17:58-1:20:23 (L503-L517) | p.35 | Janus (SigLIP vs VQ), BAGEL (Mixture-of-Transformers) | 높음 |
| week11: 1:20:23-1:21:53 (L519-L531) | p.36-37 | 평가(벤치마크, 환각 낚시 질문), 요약 | 중간 (벤치마크 이름은 슬라이드) |
| week11: 1:21:53-1:22:39 (L533-L536) | p.37-38 | Cosmos 3 / MovieDream 류 연결, 다음주 VLA | 중간 |
| week11: 1:22:39-끝 (L538-L570) | (없음) | 기말고사 일정 잡담 (15주차), 퀴즈 3 | - |
| 다른 주차 (Week2 flow matching, Week3 3D RoPE) | p.30, p.34 의 "cf." | 본 챕터에서는 슬라이드 cf. 표기와 week11 발화만 사용, 타 주차 transcript 내용은 인용하지 않음 | - |

## 오인식 정정 목록
- "VRM / 브이알엠 / 에덜랜드" = VLM / LLM
- "블랙 2 / 블리트 / 슈포머 / 큐 포머" = BLIP-2 / Q-Former
- "q1 / qn / 큐맨 / qva" = Qwen / Qwen2-VL 계열
- "플라밍고 퍼시벌 리샘플러" = Perceiver Resampler
- "NFN" = NFNet, "128k" = 슬라이드 기준 158K
- "BPO" = DPO, "RRHF/RNHS" = RLHF
- "인프앤c / 인거 앤티" = InfoNCE
- "이밸류에이터/지어지" = evaluator / judge
- "엠 로프" = M-RoPE, "에이치드 크로스 어텐션" = gated cross-attention
- "베이글" = BAGEL, "야누스" = Janus
