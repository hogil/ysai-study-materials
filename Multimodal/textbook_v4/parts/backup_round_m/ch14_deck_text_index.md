# 전 강의자료 슬라이드 색인 (NN pXX = figures/NN_pXX.png, 슬라이드 글 앞부분)

검색: Grep으로 키워드를 찾으면 `NN pXX` 가 나온다. 슬라이드 PNG는 figures/NN_pXX.png.

01 p01 멀티모달및비디오 어영정
01 p02 설문 https://forms.gle/QxyVEbSEaUtKLjpi7
01 p03 강의계획 Course Introduction & 생성모델 기초 리뷰 Flow Matching Video Models Audio-Video Models, 퀴즈1 Video Models are General-Purpose Vision L
01 p04 퀴즈 30% 기말고사 70% 성적평가
01 p05 real / generated? 5 Yu+, Training Diffusion Transformers Is Easier Than You Think
01 p06 Intelligence 6
01 p07 input Intelligence 7 output
01 p08 input Intelligence 8 output 🤤
01 p09 input Artificial Intelligence 9 output
01 p10 3, +, 2 Artificial Intelligence? 10 5 output = function(3, +, 2)
01 p11 (traditional) Rule-based AIs 11
01 p12 (traditional) Rule-based AIs red light = stop! 12 red [code for counting the red pixels]
01 p13 (now) Data-driven AI 13 stop
01 p14 salary = AI(year) (now) Data-driven AI Salary of a employee at the 5th year? 14
01 p15 ??????? Some random image Discriminative AI vs Generative AI convertible / mushroom / cherry / Madagascar cat mite / container shi
01 p16 Generative AI 16
01 p17 Conditional Generative AI 17 Leopard Bread Bear Corgi Starfish Elephant Hammer Flower Turtle Yorkshire Parrot Huskey
01 p18 Conditional Generative AI 18
01 p19 Language Generative AI 19
01 p20 Diffusion 20
01 p21 Diffusion 21
01 p22 2D Diffusion 22 점 = data sample 주황색 진하기 = 확률분포 입력: 좌표 출력: 좌표
01 p23 23
01 p24 N-D Diffusion models 24
01 p25 Diffusion models 25 Ho+, Denoising Diffusion Probabilistic Models
01 p26 26 Stable diffusion Rombach+, High-Resolution Image Synthesis with Latent Diffusion Models
01 p27 27 Recent models
01 p28 “다른” 부분 찾기 28
01 p29 “틀린” 부분 찾기 29
01 p30 Recent models Flux 30
01 p31 31
01 p32 Diffusion models ⇒ Flow matching 32 noise data
01 p33 Awesome! 33
01 p34 Control? 34 Make him younger? Cat instead of dog? Morning?
01 p35 Multi-step 생성 Hertz+, Prompt-to-Prompt Image Editing with Cross-Attention Control Generated Generated
01 p36 Multi-step 생성 36 Consistent Diverse
01 p37 Multi-step 생성 37
01 p38 I love this low-poly style! Different objects in the same style? Detailed control? Not enough… why? �
01 p39 39 Controlling style with text prompts Texts have visual ambiguity. �
01 p40 Visual style prompting � Jeong+, Visual Style Prompting with Swapping Self-Attention
01 p41 Visual style prompting Jeong+, Visual Style Prompting with Swapping Self-Attention
01 p42 42 Visual style prompting
01 p43 43 Visual style prompting
01 p44 44 Visual style prompting
01 p45 45
01 p46 46 ControlNet: using (edge, keypoint, depth) images as conditions
01 p47 Personalization / Customization 우리집 강아지가 ... Ruiz+, DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Gene
01 p48 Personalization / Customization 48 Lee+, Direct Consistency Optimization for Compositional Text-to-Image Personalization
01 p49 Personalization / Customization 49 Jang+, MuDI: Identity Decoupling for Multi-Subject Personalization of Text-to-Image Models Mult
01 p50 50 Generating videos Kwon+, Harnessing Text-to-Image Models for Text-to-Video Generation
01 p51 51 Jin+, Pyramidal Flow Matching for Efficient Video Generative Modeling, 2024 Oct.
01 p52 52 https://mochi1ai.com
01 p53 Generating 3D 53 Liu+, MeshFormer: High-Quality Mesh Generation with 3D-Guided Reconstruction Model
01 p54 DreamGaussian4D Ren+, DreamGaussian4D: Generative 4D Gaussian Splatting
01 p55 ? 55
01 p56 56
01 p57 57
01 p58 58
01 p59 59
01 p60 생성의 목표? 60
01 p61 생성의 목표? 61
01 p62 몰아보기 생성형 AI Diffusion models 최근 모델들 결과물 조종하기 비디오 Bias / 생성의 목표 62
02 p01 Rectified flow credit: NeurIPS 2024 tutorial -- Flow Matching for Generative Modeling
02 p02 Contents Some preliminary theory Rectified flow
02 p03 Disclaimer Flow-based models != flow matching
02 p04 Diffusion model 4 dots = data sample Heatmap = probability distribution reverse process = generative process forward process = dif
02 p05 Diffusion model = Score matching 5 Direction toward high probability for having real samples
02 p06 Φ easy-to-sample (source) distribution data (target) distribution
02 p07 : curved/jaggy path previous timestep next timestep for
02 p08 : curved/jaggy path previous timestep next timestep for : straight path
02 p09 : straight path For frozen t, marginal distribution pt over x should be preserved
02 p10 = jump X0 to Xt
02 p11 ←We will use this!
02 p12 = jump X0 to Xt
02 p13 has two parts: We model velocity to sample
02 p14 
02 p15 u(xt, t) = x1 - x0 Training
02 p16 
02 p17 
02 p18 
02 p19 
02 p20 
02 p21 21
02 p22 Note: image-to-image translation 22
02 p23 Conditioning and Guidance
02 p24 
02 p25 conditioned on a label conditioned on a label
02 p26 
02 p27 
02 p28 (diffusion model)
02 p29 
02 p30 
02 p31 Contents Some preliminary theory Rectified flow
02 p32 Straight path Iterative sampling (slow) one-step sampling (fast)
02 p33 Not straight!
02 p34 A corner case: Multiple targets v(xt, t) = x1 - x0 ~ = learnable function ?
02 p35 Just flow matching?
02 p36 Just flow matching? v = learnable flow (parameters are omitted for brevity.)
02 p37 Just flow matching? v(xt, t) = x1 - x0 Z0 Z1
02 p38 Just flow matching? Good: ● no crossing ● reduced cost compared to the original coupling (next page) Bad: ● iterative sampling (no
02 p39 Reflow rewired without crossing New pairs Straight!
02 p40 Property - Reducing transport cost 40 Triangle inequality Just rewiring Z0 Z1 X0 X1 (a) (b) (c~d)
02 p41 Property - Straightness 41 curved straight
02 p42 Marginal preserving: p(Z1) == p(X1) 42
02 p43 FLUX
02 p44 FLUX
02 p45 FLUX
02 p46 Discussion points 2D is ok. How about images and videos? How straight are the flows? Error due to the reflow?
02 p47 Original Reflow process drift target distribution ● Since 1-Rectified Flow cannot perfectly match the target distribution, Reflow 
02 p48 Distribution drift degrades the quality of full-step generation ● 1-step generation 1-Rectified flow 2-Rectified flow Reflow Gener
02 p49 Drift of target distribution in the original Reflow process
02 p50 Drift of target distribution in the original Reflow process
02 p51 Fake pair and Real Pair ● Fake Pair ● Real Pair Generated Image Real Image
02 p52 Methods - Conic Reflow Original reflow for Fake pairs
02 p53 Methods - Conic Reflow Perturbed based supervision for Real pairs where Conic operator defined as, , : Perturbation intensity via 
02 p54 Curvature and Initial Velocity Delta (IVD) ● Curvature ● Initial Velocity Delta (IVD)
02 p55 Straightness and Initial Velocity Delta (IVD)
02 p56 High resolution dataset (Lsun-Bedroom 256x256)
02 p57 References https://neurips.cc/virtual/2024/tutorial/99531 [2210.02747] Flow Matching for Generative Modeling [2209.03003] Flow Str
03 p01 멀티모달및비디오 Video models 어영정
03 p02 강의계획 1. Course Introduction & 생성모델기초리뷰 2. Flow Matching 3. Video Models 4. Audio-Video Models, 퀴즈1 5. Video Models are General- Pu
03 p03 • Image • Video Generating images vs videos 3
03 p04 Inflating text-to-image model • Frozen T2I model • Train temporal layers • Public dataset / backbones ❄ 🔥 Mapping network Frame-wi
03 p05 HARIVO: Harnessing Text-to- image Models for Video Generation Mingi Kwon, Seoung Wug Oh, Yang Zhou, Difan Liu, Joon-Young Lee, Hao
03 p06 6
03 p07 • Image • Video Generating images vs videos 7
03 p08 Inflating text-to-image model • Frozen T2I model • Train temporal layers • Public dataset / backbones ❄ 🔥 Mapping network Frame-wi
03 p09 Mapping network • Video models deal with similar but different latents from image models. + Mapping network 9
03 p10 Training • Train the orange parts with two main losses: • typical denoising loss. • the video model == the image model + 🔥 ❄ 🔥 10
03 p11 More losses: smoothness • Adjacent frames are similar. • Image model is frozen. • Self-attention maps should be similar too. 11
03 p12 • Frames in a video = the same semantics. • They should have similar features! More losses: contrastive loss Maximize similarity M
03 p13 Frame-wise text tokens • Each frame should be free from a video description. A video of human Tokenizer Embedding Lookup !×# 𝑡!(⋅)
03 p14 14
03 p15 References of inflation 15 Paper The one idea Video Diffusion Models 2022 3D U-Net, factorized space–time attention; joint image +
03 p16 Limitations 16 • A per-frame 2D VAE never compresses temporal redundancy • Factorized attention cannot follow a diagonal • Frozen 
03 p17 Part 1: Foundations 17 from image models to video models 1.1 Diffusion → flow matching: what changed and why 1.2 The inflation era
03 p18 1.3: Video-native design 18 1 Latent 2 Architecture 3 Conditioning 4 Data the checklist is distilled from CogVideoX (ICLR 2025), H
03 p19 Axis 1: The latent 19 what does one token represent? Compression à less token budget Split frames à streaming (in Part 3) CogVideo
03 p20 Axis 2: The architecture 20 who attends to whom, and at what cost? • Patchify, then N blocks AdaLN for t, joint or cross attention
03 p21 Axis 3: Conditioning 21 Wan 2.1, 2025 (cross-attention for text) · HunyuanVideo, 2024 (dual → single stream) · Esser et al., MMDiT
03 p22 Axis 4: Data 22 • Recaption with a VLM the model learns the caption distribution, not English • Filter motion, aesthetics, overlay
03 p23 Timeline 23
03 p24 Part 2: Describing the video 24 What do we want to generate? 2.1 A big picture 2.2 Sparse, one-shot condiLons: text, image, refere
03 p25 A big picture: What × when 25
03 p26 Part 2: Describing the video 26 What do we want to generate? 2.1 A big picture 2.2 Sparse, one-shot conditions: text, image 2.3 De
03 p27 Text 27 • Every model ships a rewriter it was trained on long VLM captions. • You are not instructing it you are searching for the
03 p28 Image 28 • First frame à generation becomes prediction • First and last frame à interpolation • Cheap to add the causal 3D VAE alr
03 p29 With and without a ﬁrst frame 29 Text description : "A ball comes out of a black pipe and climbs a ramp. t2v i2v GT
03 p30 Part 2: Describing the video 30 What do we want to generate? 2.1 A big picture 2.2 Sparse, one-shot conditions: text, image, refer
03 p31 Temporal condition? 31 Problem - Temporal specification? e.g., “a bear quickly turns its head” 1) How quick is “quickly?” 2) What 
03 p32 Structure 32 ControlNet, moved into time Zhang et al., ControlNet, ICCV 2023 · Esser et al., Structure and Content-Guided Video Sy
03 p33 Let’s use trajectories. 33 1. How to encode? 2. How to inject?
03 p34 ● https://motion-prompting.github.io/ ● https://wan-move.github.io/
03 p35 MotionPrompting [CVPR 2025 Oral] 35 ● Let’s use trajectories. ○ How to encode? Track N: point trajectories T: frames 2: 2D coordin
03 p36 MotionPrompting [CVPR 2025 Oral] 36 ● Let’s use trajectories. ○ How to encode? ○ How to inject? ControlNet! Track condition Condit
03 p37 Wan-Move [NeurIPS 2025] 37 ○ How to encode? ○ How to inject? duplicate first frame features ● vs. motion prompting: first frame fe
03 p38 Wan-Move [NeurIPS 2025] 38 ○ How to encode? ○ How to inject? -> concat i.e., no aux model uncond cond
03 p39 Wan-Move [NeurIPS 2025] training 39 ● Fine-tune DiT blocks
03 p40 Part 2: Describing the video 40 What do we want to generate? 2.1 A big picture 2.2 Sparse, one-shot conditions: text, image, refer
03 p41 Viewpoint (camera) 41 MotionCtrl, SIGGRAPH 2024 · CameraCtrl, ICLR 2025 · geometry-proxy line: ReCamMaster, TrajectoryCrafter, 202
03 p42 Part 2: Describing the video 42 What do we want to generate? 2.1 A big picture 2.2 Sparse, one-shot conditions: text, image, refer
03 p43 Motion 43 DragNUWA, 2023 · Tora, 2024 · Go-with-the-Flow: Moaon-Controllable Video Diﬀusion Models Using Real-Time Warped Noise, C
03 p44 44 Audio generated with the video, not dubbed on afterwards — Veo 3 Speech lip-synced video driven by an audio track Multi-shot st
03 p45 Action? 45 GameNGen, 2024 · Genie 2, 2024 · DIAMOND, NeurIPS 2024 · Cosmos 3, 2026 — acaon as a naave modality ⬆⬆➡⬆⬇ model
03 p46 Action 46 GameNGen, 2024 · Genie 2, 2024 · DIAMOND, NeurIPS 2024 · Cosmos 3, 2026 — action as a native modality
03 p47 47 A big picture: What × when
03 p48 Thank you
04 p01 Video models are zero-shot learners and reasoners - Google Deepmind [Arxiv 24 Sep 2025] GenCeption - Google Deepmind [ECCV 2026] .
04 p02 NLP 2 Objective ● Next-token prediction ● Reusable language prior Model ● One shared backbone ● Task transfer INTERFACE ● Prompt /
04 p03 NLP vs CV 3 NLP Task-specific models → Unified foundation model CV Task-specific models → Unified foundation model Computer vision
04 p04 Generalist “Video” Foundation Models? 4 A universal visual foundation model must learn ● Spatio temporal / world priors ○ Geometry
04 p05 Generalist “Video” Foundation Models 5 Large-scale text-to-video generation learns reusable spatio-temporal visual priors. Video m
04 p06 Video-zero-shot Video models are zero-shot learners and reasoners - Google Deepmind [Arxiv 24 Sep 2025] 6 prompting만으로 task를 풀거에요
04 p07 Video models are zero-shot learners and reasoners 7 ● No fine-tuning ● No task-specific head ● Just prompt the video model. Veo 3 
04 p08 8 Hierarchy of Visual Capabilities ● Perception ○ segmentation ○ edge ○ keypoint ○ … ○ 시각 정보 이해 ● Modeling ○ 물리 법칙 ○ world state ○
04 p09 9 Perception ● Task-specific head 없이 zero-shot으로 할 수 있지만 ● task 별 편차가 크다 → 간단한 task에서 success rate 높음 (0.92) → high semantic을 요구하는
04 p10 10 Modeling ● Rigid object와 soft material에 다른 변화를 생성 ○ dynamics에 대한 prior가 있다.
04 p11 11 Manipulation ● 같은 interface로 다양한 editing task 를 할 수 있다. ● 원하는 attribute만 안정적으로 바꾸기는 어렵다.
04 p12 12 Reasoning (Chain-of-Frames; CoF) ● LLM의 Chain-of-Thought(CoT)처럼 ● 비디오 모델은 프레임을 순차적으로 생성(CoF)하며 시공간적 추론을 수행 ○ 특히 reasoning task에
04 p13 13 Veo 3’s zero-shot abilities 󰢏 ● 하나의 frozen model로 다양한 tasks 해결 ● prompting으로 task specification ⏳ ● 어느 프레임을 최종 output으로 사용해야 하는
04 p14 GenCeption: Video Generation Models are General-Purpose Vision Learners - Google Deepmind [ECCV 2026] 14 실제 Task에 효과적으로 적용하기
04 p15 이전 논문 : VisionBanana 15 ● image generation으로 학습된 generator가 다양한 tasks에 사용될 수 있도록 fine-tuning ● Specialized model 대신 Unified model 
04 p16 16 From Diffusion to Feed-Forward Perception t=0 one forward pass Video DiT –fine-tuning→ single-pass perceiver
04 p17 Task customization 17 ● 모든 Vision task를 하나의 아키텍처, 하나의 Loss로 해결 ● 다른 representation을 사용하여 Task customization ○ RGB / learnable toke
04 p18 Scalable Synthetic Data & Training 18 ● 다양한 label 한번에 있는 dataset은 만들기 어렵다. ● blender로 만든 synthetic data만 100% 사용 ○ 하나의 scene에서 → R
04 p19 19 post-training
04 p20 SOTA Generalist Capability 20 데이터 덜 써서 학습해도 성능 좋다. Data efficiency in fine tuning
04 p21 Video generation backbone 좋아요 21 ● dataset으로 backbone을 변경하여 학습했을 때 ○ WAN backbone이 representation-learning backbone보다 낮은 depth err
04 p22 Video generation backbone 좋아요 2 22 ● video model의 pretrained layer를 더 많이 transfer할 수록 학습 잘된다. → video generation이 reusable spatio-
04 p23 Joint training 좋을 수도 있고 안 좋을 수도 있다. 23 📉 ☹ 📈 😀 ● Specialist-L → Generalist-L 실험 ○ Depth estimation 성능 하락 ○ Camera pose estimation 
04 p24 24 Generalization ● single [human] object로 구성된 synthetic video 사용하여 학습했지만 ○ multiple instances ○ unseen categories (animals) 에서도 잘
04 p25 Summary & Conclusion 25 공통된 주장 ● Video 생성 모델 != 단순히 픽셀만 생성하는 모델이 아니다. ● World를 학습하는 General-purpose vision learner이다. ● Video-zero
04 p26 Discussion - GenCeption 26 ● Computational cost ○ SAM : 1.1B 정도 ○ Wan2.1 : 14B → 차이가 너무 크다.. ● 모든 vision tasks의 output을 RGB로 표현할 수
05 p01 멀티모달및비디오 World models 어영정
05 p02 강의계획 1. Course Introduction & 생성모델 기초 리뷰 2. Flow Matching 3. Video Models 4. (Audio-Video Models), 퀴즈1 5. Video Models are General
05 p03 Flow matching, recap
05 p04 Simplest version of Flow matching u(xt, t) = x1 - x0
05 p05 Video model, recap 5 Veo 3 · Google DeepMind, 2025 Text prompt, … à video
05 p06 • Image • Video Generating images vs videos 6
05 p07 Inﬂa;ng text-to-image model • Frozen T2I model • Train temporal layers • Public dataset / backbones ❄ 🔥 Mapping network Frame-wise
05 p08 A big picture: What × when 8 ⬆⬆➡⬆⬇ model
05 p09 World model 9 same machinery — different interface Text prompt + acMon à video Genie 3 · Google DeepMind, 2025 — promptable, real-
05 p10 Action? 10 GameNGen, 2024 · Genie 2, 2024 · DIAMOND, NeurIPS 2024 · Cosmos 3, 2026 — acCon as a naCve modality ⬆⬆➡⬆⬇ model
05 p11 Action 11 GameNGen, 2024 · Genie 2, 2024 · DIAMOND, NeurIPS 2024 · Cosmos 3, 2026 — acCon as a naCve modality
05 p12 12 A big picture: What × when
05 p13 Part 3: Interac;vity 13 three requirements Causal frame t cannot see frame t+1 Real-time about 16 fps, or it is not interactive Un
05 p14 Autoregressive image genera;on 14
05 p15 Autoregressive video genera;on 15
05 p16 Causal attention 16
05 p17 Forcing • Training condiMon != sampling condiMon 17 ⬆⬆➡⬆⬇ model
05 p18 Roadmap 18 • Part 1 Founda9ons ﬂow matching, architecture • Part 2 Condi9oning other than text • Part 3 Interac9vity • Part 4 Worl
05 p19 Part 4: World models 19 4.1 What would make it a world model? 4.2 Cosmos 3, brieﬂy 4.3 Does it know physics — and how would we kno
05 p20 ? 20
05 p21 Video model vs World model 21 • Condi9oned on ac9ons ⬆⬆➡⬆⬇ • Physically plausible
05 p22 (Reason) Separate models?
05 p23 One model !
05 p24 Why one model ? Training agents in the real world?
05 p25 init from Reasone 😲 Architecture
05 p26 Good for … Synthesize training data for Physical agents. Task-speciﬁc specializaMon (next page)
05 p27 
05 p28 Open source
05 p29 Video model vs World model 29 • Condi9oned on ac9ons ⬆⬆➡⬆⬇ • Physically plausible
05 p30 Physically plausible? 30
05 p31 ? 31
05 p32 Method 32
05 p33 Control with state (wip) 33 h5ps://curryjung.github.io/unistate/
05 p34 World model for RL (separate slides) 34
06 p01 멀티모달및비디오 World&models&for&RL 어영정
06 p02 What%do%we%model? What%color%is%the%cashier%desk%in%the%cafe%of%this%building? Where%is%the%cashier%desk%in%the%cafe%of%this%build
06 p03 World%model Mental'model'of'the'world Action
06 p04 “The image of the world around us, which we carry in our head, is just a model. Nobody in his head imagines all the world, governm
06 p05 The'batter'knows'when'to'swing from'the'world'model'in'him We'perceive'time'spatially
06 p06 What%do%we%model? What%color%is%the%cashier%desk%in%the%cafe%of%this%building? →%useless Where%is%the%cashier%desk%in%the%cafe%of%
06 p07 for%RL Good&representation&of&the&world&→&Powerful&policy&model ●What&color&is&the&cap&of&the&pither? ●When&does&the&ball&arrive&a
06 p08 for%RL Where&are&bright&blocks? Where&is&the&road?
06 p09 Agent%Model%=%V%+%M%+%C 1s 2s 3s
06 p10 Vision%Model z&should&be&compact.
06 p11 interactive%demo
06 p12 Memory%Model past future stochastic predict Mixture(Density(Network
06 p13 Mixture%Density%Network
06 p14 World%Model =&Vision&model&+&Memory&model
06 p15 Controller%Model%=%policy Small!0(a'single'linear'layer)
06 p16 Putting%Everything%Together def rollout(controller): ''' env, rnn, vae are ''' ''' global variables ''' obs = env.reset() h = rnn.
06 p17 V+M V%is%not%enough,%we%need%V+M V&only i.e.,%Prediction%is%crucial.
06 p18 
06 p19 Dreaming Your&cafe&model: if&people&line&up&→&I&line&up&→&my&turn&=&in&a&few&minutes if&N&people&line&up&→&my&turn&=&after&N&minut
06 p20 VizDoom past internal state future internal state
06 p21 Training%in%dreams past internal state future internal state
06 p22 Cheating wrong
06 p23 higher%temperature%for%nightmare
06 p24 
06 p25 Takeaways Agents&can&be&trained&in&its&simulated&world&model. =&less&rendering =&quicker&training We&want&world&models&to&model&us
07 p01 Forcing 1
07 p02 Contents Teacher forcing Diffusion forcing Self forcing 2
07 p03 (recap) World model 3
07 p04 Autoregressive image generation 4
07 p05 Autoregressive video generation 5
07 p06 Training condition != sampling condition DiT Video model 6 Autoregressive generation
07 p07 Goal of forcing Equip DiT video diffusion model with autoregressive (AR) generation capabilities 7 Why? DiT AR models VS Denoising
07 p08 Goal of forcing Equip DiT video diffusion model with autoregressive (AR) generation capabilities 8 Why? DiT AR models VS Denoising
07 p09 Autoregressive language model -- causal attention RNN-like behavior 9
07 p10 Teacher forcing 10
07 p11 Teacher forcing 훈련할때 이전 프레임들 컨디션들에 clean Ground truth frames 를 넣는다. 11 Red: Ground truth frames Grean: Generated frames
07 p12 Diffusion forcing 훈련할때 이전 프레임들 컨디션들에 noisy Ground truth frames 를 넣는다. (varying amount of noises) 12 Red: Ground truth frames Grean
07 p13 Teacher forcing vs. Diffusion forcing - 훈련할때 이전 프레임들 컨디션들로 clean 한 Ground truth frames 을 넣음 13 - 훈련할때 이전 프레임들 컨디션들로 noisy Ground t
07 p14 Conceptual figure 14
07 p15 Pitfalls 15 Frame-wise denoising loss →Exposure bias (Error accumulation) [Teacher Forcing] - 훈련할때 이전 프레임들 컨디션들로 clean 한 Ground tr
07 p16 Exposure bias 16 Model A Model B Model C �� Exposure bias: Autoregressive models trained on ground-truth context must generate seq
07 p17 [Self-Forcing] 1. Use self-generated outputs during training 17 Grean: Generated frames 2. Rolling KV cache mechanism 17FPS + sub 
07 p18 Autoregressive Diffusion Post-Training via Self-Rollout 18 Red: Ground truth frames Grean: Generated frames
07 p19 KV caching Reuse K,V from previous tokens only for inference 19 …
07 p20 KV caching Reuse K,V from previous tokens only for inference ⇒ training & inference mistmatch 20
07 p21 KV caching during training 21
07 p22 Holistic Distribution Matching loss Our training objective matches the holistic distribution of the entire video sequence to the d
07 p23 Long Video Generation with Rolling KV Cache Computational complexity with window sliding 23
07 p24 Long Video Generation with Rolling KV Cache Computational complexity with window sliding 24 KV-Cache 사용 못함 [Teacher Forcing, Diffu
07 p25 Long Video Generation with Rolling KV Cache Computational complexity with window sliding 25 Require recomputing KV cache for overl
07 p26 Long Video Generation with Rolling KV Cache Computational complexity with window sliding 26 do not require recomputing KV-cache
07 p27 Implementation details Denoising steps #: 4-step Backbone: Wan2.1 T2V Self-forcing variants - 1) Frame-wise autoregressive variant
07 p28 Quantitative comparison 28 [VBench]
07 p29 Quantitative comparison 29 [VBench]
07 p30 Qualitative comparison Wan2.1 (Basemodel) 과 비슷한 visual fidelity 30 x150 slow
07 p31 Qualitative comparison Wan2.1 (Basemodel) 과 비슷한 visual fidelity 31 x150 slow
07 p32 Ablation study 32 -> Self-forcing + DMD loss 가 제일 좋다.
07 p33 Self-forcing 어디에 쓰이나요? 33 Any-conditional DiT Model Real-time streaming model - Track conditioned video model - Depth conditioned 
07 p34 MotionStream - [MotionStream] = [MotionPrompting] + self-forcing style score distillation 34
07 p35 Self-forcing 이후 Comparison results in [Pack Forcing], [Self forcing] 은 forcing 류 초기논문! 35 ��
07 p36 Self-forcing 이후… 36
07 p37 8주차 == 중간고사 cheetsheet A4 앞뒤 1장 퀴즈와 비슷한 유형 9:15pm 이후 퇴실 가능 && 입실 불가 37
07 p38 끝 38
08 p01 멀티모달및비디오 World models for physical AI 어영정
08 p02 강의계획 Course Introduction & 생성모델 기초 리뷰 Flow Matching Video Models Video Models are General-Purpose Vision Learners Diffusion Forcin
08 p03 Overview So far … Rectified flow Video model general purpose World models forcing Today General-purpose Agent: sequential decision
08 p04 UniPi; Learning Universal Policies via Text-Guided Video Generation PhysWorld; Robot Learning from a Physical World Model Contents
08 p05 UniPi credit: https://research.google/blog/unipi-learning-universal-policies-via-text-guided-video-generation/
08 p06 Yes, if we can: extract control actions from a generated video Video model == policy?
08 p07 Why is this important? Markov Decision Process (RL) 1. One state interface for one env. 2. Reward function? 3. One dynamics model 
08 p08 Video generation Conditioned on the first frame ● Trajectory consistency: by tiling the first frame ● Temporal super-res with them
08 p09 Video generation First frame to all future consistency Re-purposed Super-res
08 p10 Video generation Coarse-to-fine planning
08 p11 Action adaptation small model, per-task Inverse Dynamics Action Execution
08 p12 Action adaptation Inverse Dynamics Action Execution H frames H frames
08 p13 Task completion accuracy == success or failure Evaluation
08 p14 Advantages Combinatorial generalization Multi-task learning Action planning Real world transfer
08 p15 Combinatorial generalization: Unseen combination of goals
08 p16 Combinatorial generalization: Unseen combination of goals
08 p17 Real world transfer
08 p18 Pre-trained video model helps.
08 p19 Conclusion video == a universal interface for action (←inverse dynamics model→) and observation text == a universal interface for 
08 p20 
08 p21 Context How do we make a robot pick up a cup?
08 p22 Inverse dynamics? Need GT action-video pairs
08 p23 environment agent Reinforcement learning 23
08 p24 Reinforcement learning in the real world
08 p25 Reinforcement learning in a world model
08 p26 RL needs 1. an environment 2. a reward function 1. a world model 2. reconstruction
08 p27 Overview
08 p28 Generate a simulation environment
08 p29 Run RL
08 p30 Deploy
08 p31 Simulation environment How much does the tomato weigh? …
08 p32 Simulation environment
08 p33 Reward generated simulation
08 p34 percentage of usable videos usable == object poses are reliable Video generator should be better.
08 p35 Conclusion 1. Generated video proposes object motion. 2. A reconstructed simulator supplies physical feedback.
08 p36 Summary Video models == policy
08 p37 Next week Quiz 2 audio-video models
09 p01 멀티모달및비디오 Audio-Video models 어영정
09 p02 Task: Audio-to-Video Generation To generate videos that are synchronized to audios - ex) - how many times and when the dog barks e
09 p03 Existing Audio-to-Video Generation Works • struggle with fine-grained synchronization between audio and motion • indirect mappings
09 p04 Overview of syncphony • apply cross-attention with RoPE to enable direct audio–video mapping. • Without RoPE, temporal sync collap
09 p05 Overview of syncphony • apply cross-attention with RoPE to enable direct audio–video mapping. • Without RoPE, temporal sync collap
09 p06 Method two core methods to improve synchronization: • training-time: Motion-aware Loss • sampling-time: Audio Sync Guidance 6
09 p07 Goal: To generate motion that aligns perfectly with the audio signal. Observation: Movements are spatially temporally localized. à
09 p08 Motion-aware Loss - = difference of ground truth frame latents motion l-th GT frame (l-1)-th GT frame How?: Provide stronger motio
09 p09 The model still hard to capture important but weak audio signals. Audio Sync Guidance Skip the audio layers to make the model off-
09 p10 
09 p11 conditioned on a label conditioned on a label
09 p12 
09 p13 (diffusion model)
09 p14 
09 p15 15 Changing the generative process? Dog
09 p16 16 Classifier-guidance Pre-train an extra classifier dog goldfish … spider
09 p17 17 Classifier-guidance Exploit its gradient dog goldfish … spider
09 p18 Implicit classifier = conditional diffusion / unconditional diffusion 18
09 p19 Sampling from conditional diffusion models Linear combination of cond & uncond 19
09 p20 Sampling Linear combination of cond & uncond = adding gradient from an implicit classifier 20
09 p21 Classifier-free guidance Unconditional diffusion model + conditional diffusion model instead of a separate classifier 21 c Shared 
09 p22 22 Classifier-free guidance
09 p23 Results well targeted 23 😢 😢 ω=3 😄
09 p24 Results properly initiate and terminate motion in sync 24 😄 😢
09 p25 Results properly initiate and terminate motion in sync 25 😄 😢 Good, but existing sync metrics do not align with the actual results
09 p26 Existing metrics prefer plausible dynamic motion. CycleSync 26
09 p27 a synchronization metric based on a video-to-audio (V2A) reconstruction process CycleSync evaluates whether the motion in a video 
09 p28 CycleSync 28 CycleSync achieves the highest positive correlation with human preference, while prior metrics show weak or negative 
09 p29 29 We achieve high quantitative scores.
09 p30 30
09 p31 • a high-quality audio-synchronized video generation framework • training: Motion-aware Loss encourages accurate timing by emphasi
09 p32 Jamflow 32
09 p33 Jamflow - overview Flexible inputs → one joint model → synchronized speech and motion. 33
09 p34 MM-DiT • For text-to-image 34
09 p35 MM-DiT for audio and video 35 SELECTIVE FUSION ALIGNED RoPE
09 p36 MM-DiT for audio and video 36 SELECTIVE FUSION Half the layers share joint attention; the rest preserve modality-specific strength
09 p37 MM-DiT for audio and video 37 ALIGNED RoPE Temporal positions are normalized so audio and motion tokens align across sequence leng
09 p38 MM-DiT for audio and video 38 ASYMMETRIC MASKS Motion attends locally while audio keeps global context, stabilizing synchronized g
09 p39 Loss: inpainting 39
09 p40 Compact motion representation • Only 4 of 21 keypoints control the mouth. 40
09 p41 Jamflow matches speech to video 41
09 p42 42
09 p43 끝 43
10 p01 멀티모달및비디오 Vision-Language Models 어영정
10 p02 So far … Rectified flow Video models World models Physical AI Audio-video models Today Vision-Language Models Image / video → lang
10 p03 Contents 1. Contrastive representations: CLIP, SigLIP 2. Connecting vision to LLMs: Flamingo, BLIP-2, LLaVA 3. Training recipes 4.
10 p04 Condition encoder Text / image features for generators Data engine Re-captioning training videos Evaluator VLM-as-a-judge Next wee
10 p05 Condition encoder Text / image features for generators Why VLMs in a generative-model course?
10 p06 Data engine Re-captioning training videos Why VLMs in a generative-model course?
10 p07 Evaluator VLM-as-a-judge Why VLMs in a generative-model course?
10 p08 Contrastive Representations
10 p09 CLIP Contrastive Language-Image Pre-Training Image encoder + text encoder 400M web image-text pairs Symmetric InfoNCE L = ½ (CE_im
10 p10 CLIP for Zero-shot classification Class names → text prompts "a photo of a {class}." Predict: argmax cos(image, prompt)
10 p11 Softmax → pairwise sigmoid Default vision encoder in recent VLMs SigLIP Sigmoid Loss for Language-Image Pre-Training
10 p12 Limits of CLIP & SigLIP One global vector per image Weak at counting, spatial relations, fine-grained grounding Text encoder behav
10 p13 Connecting Vision to LLMs
10 p14 Vision encoder ↓ Connector ↓ LLM Design choices How many visual tokens? Where to inject: input or cross-attention? What to freeze?
10 p15 Flamingo Frozen vision encoder (NFNet) Perceiver Resampler: Variable number of features → 64 tokens Learned latent queries cross-a
10 p16 32 learned queries Bridge frozen image encoder and frozen LLM BLIP-2: Q-Former Stage 1: representation learning ITC, ITM, ITG loss
10 p17 CLIP ViT-L/14 + projector + LLM (Vicuna) LLaVA-1.5: 2-layer MLP projector GPT-4 writes 158K instruction samples from captions and 
10 p18 More pixels → more tokens → more compute Multiple Resolutions (LLaVA-1.5) Resolution vs. token count
10 p19 More pixels → more tokens → more compute Dynamic resolution (Qwen2-VL) Resolution vs. token count
10 p20 Comparison Model Connector Visual tokens / image LLM Flamingo Perceiver Resampler + gated xattn 64 Frozen BLIP-2 Q-Former 32 Froze
10 p21 Training Recipes
10 p22 Stage 1: alignment pre-training Image-caption pairs, train connector Stage 2: instruction tuning (SFT) VQA, conversation, OCR, cha
10 p23 Data Caption pairs: LAION, CC Interleaved documents: MMC4, OBELICS OCR, chart and document data Synthetic instructions from strong
10 p24 VLMs describe objects not in the image LLaVA-RLHF: factually augmented reward model RLAIF-V: feedback from open-source models DPO 
10 p25 What to train at each stage Stage Vision encoder Connector LLM 1. Alignment Frozen Train Frozen 2. Instruction tuning Frozen or tu
10 p26 Video VLMs
10 p27 Tokens = tokens per frame × frames 576 × 64 frames = 36,864 tokens Adjacent frames are redundant Temporal order matters Why video 
10 p28 Uniform sampling (8–32 frames) Keyframe selection by similarity or query Dynamic FPS (Qwen2.5-VL) Frame sampling
10 p29 Spatial pooling per frame LLaMA-VID: 2 tokens per frame (context token + content token) Merge similar tokens across space and time
10 p30 M-RoPE: separate rotary IDs for t, h, w Qwen2.5-VL: temporal IDs aligned to absolute time → second-level event localization cf. 3D
10 p31 Long video understanding Hour-long video exceeds any context window Memory banks and streaming encoders Retrieve relevant clips, t
10 p32 Unified Understanding & Generation
10 p33 Image → VQ tokens One autoregressive transformer over mixed text and image tokens Cost: VQ loses detail Training instability at sc
10 p34 One transformer, two losses Text: next-token prediction Image: diffusion on continuous latents Transfusion Causal attention for te
10 p35 Janus Understanding encoder (SigLIP) ≠ generation tokenizer (VQ) Decoupled encoders, one shared transformer BAGEL Mixture-of-Trans
10 p36 Benchmarks MMMU: college-level multimodal reasoning Video-MME: video understanding POPE: object hallucination probing Caveats Benc
10 p37 Summary CLIP / SigLIP: shared image-text embedding space Connector + LLM: vision as tokens Video: the token budget is the main con
10 p38 Next week Vision-Language-Action Models VLM + action head
11 p01 멀티모달및비디오 Vision-Language Action Models 어영정
11 p02 So far … Rectified flow Video models World models Physical AI Audio-video models Vision-Language Models Today Vision-Language Acti
11 p03 Visual Question Answering
11 p04 Vision encoder ↓ Connector ↓ LLM Design choices How many visual tokens? Where to inject: input or cross-attention? What to freeze?
11 p05 Vision-Language Model
11 p06 
11 p07 Robotics https://openvla.github.io/
11 p08 Vision-based Robot Action Planning Q) Action planning 문제에서, visual information 이 “어디까지” 도움을 줄 수 있는가?
11 p09 Action Planner Multi view Observation View 1 View 2 View 3 Action task (Text) Robot action Planning : Observation (image) + Text →
11 p10 Robot action Planning : Observation (image) + Text → Action Action Planner Multi view Observation View 1 View 2 View 3 Action chun
11 p11 Robot action Planning : Observation (image) + Text → Action Action Planner Multi view Observation View 1 View 2 View 3 Action chun
11 p12 Robot action : VLA → WAM → Fast WAM VLM 자체를 action planner 로 fine tuning 하는 방법. Predicted action token Open VLA 2406.09246
11 p13 Robot action : VLA → WAM → Fast WAM VLM + Action expert (generator) $\pi_0$: A Vision-Language-Action Flow Model for General Robot
11 p14 Robot action : VLA → WAM → Fast WAM VLM 과 action model 이 별개지만, Attention은 한 통이고 하나의 트랜스포머 안에서 토큰 종류에 따라 weight만 나눠 쓰는 구조
11 p15 Robot action : VLA → WAM → Fast WAM Masked Self-attention으로 연결됨. Action 토큰의 query가 VLM 토큰의 K/V를 참조하면서 vision·language 정보를 주기적으로 at
11 p16 Robot action : VLA → WAM → Fast WAM TMI) 이때 VLM prefix(vision, language 토큰)의 K/V는 action을 generation 하는 중 값이 바뀌지 않으므로 KV 캐시로 한 번만 
11 p17 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) Q) Action planning 문제에서, visual information 이 “어디까지” 도움을 줄 수 있는가?
11 p18 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) Q) Action planning 문제에서, visual information 이 “어디까지” 도움을 줄 수 있는가? ⇒ O
11 p19 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) - Joint generation Joint Training Joint Generation Case1. Joint train
11 p20 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) - IDM (Inverse Dynamics Model) Joint Training Alternative Generation 
11 p21 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) - IDM (Inverse Dynamics Model) Case2. Initial observation 을 받아서 futur
11 p22 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) - IDM (Inverse Dynamics Model) Case2. 생성한 future observation 를 condit
11 p23 Robot action : VLA → WAM → Fast WAM Case2. 생성한 action 이 다시 condition 이 되서 다음 장면을 먼저 상상한다. WAM (World Action Model) - IDM (Inverse 
11 p24 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) - Co-training & Action only inference Q) Action planning 문제에서, visual
11 p25 Robot action : VLA → WAM → Fast WAM WAM (World Action Model) - Co-training & Action only inference Q) Action planning 문제에서, visual
11 p26 Robot action : VLA → WAM → Fast WAM Fast-WAM (World Action Model) - Joint Training & Action only inference Joint Training Inferenc
11 p27 Robot action : VLA → WAM → Fast WAM Fast-WAM (World Action Model) - Joint Training & Action only inference Joint Training Inferenc
11 p28 Robot action : VLA → WAM → Fast WAM Fast-WAM (World Action Model) - Joint Training & Action only inference Joint Training Inferenc
11 p29 Robot action : VLA → WAM → Fast WAM Fast-WAM (World Action Model) - Joint Training & Action only inference Training 할때, action 들은 
11 p30 Robot action : VLA → WAM → Fast WAM Fast-WAM (World Action Model) - Joint Training & Action only inference 그냥 WAM (joint generatio
11 p31 Joint(co) training >> test-time imagination With co training >> W.O co training , Co-training variants 끼리는 비슷함 : WAM 의 gain 은 대부분 
11 p32 Joint(co) training >> test-time imagination Fast wam 과 나머지 (joint generation, idm) 의 차이는 생성 단계가 아니라, video 와 더 깊게 attend 되어있기 때문에 
11 p33 Ours : 대규모 robot dataset으로 다시 training 하지 않아도 충분히 좋다. Embodied PT : Pre-trained video backbone 을 대규모 robot dataset으로 다시 training 하
11 p34 Ours : 대규모 robot dataset으로 다시 training 하지 않아도 충분히 좋다2. Fast WAM 도 Embodied PT O/X 비교가 있었으면 더 좋았을듯
11 p35 Fast WAM → Image Wam ImageWAM: Do World Action Models Really Need Video Generation, or Just Image Editing? Video backbone : 너무 무겁고
11 p36 Image Wam > Fast WAM > VLA ImageWAM: Do World Action Models Really Need Video Generation, or Just Image Editing?
11 p37 Discussion 1. test-time imagination 보다 joint - training 이 더 중요하다 : 동의가 됨. 2. 생성시에 video 를 같이 생성하지 않는거랑 같이 생성하지 않는거랑 큰 차이가 없다. – 아직
12 p01 멀티모달및비디오 Recent papers - 1 RL token
12 p02 RL Token: Bootstrapping Online RL with Vision-Language-Action Models 2
12 p03 논문 선정 이유 3 imitation learning vs RL
12 p04 Task https://www.pi.website/research/rlt Robot manipulation In the paper, authors specifically focus on the 4 challenging robot ma
12 p05 Problem - General purpose VLA learns diverse manipulation tasks from dataset - But, often struggle “in the last millimeter of exec
12 p06 Challenges A natural way to address this challenge is Fine-tuning VLAs with reinforcement learning (RL) . 6
12 p07 Challenges A natural way to address this challenge is Fine-tuning VLAs with reinforcement learning (RL) . For RL, operation of rea
12 p08 Challenges A natural way to address this challenge is Fine-tuning VLAs with reinforcement learning (RL) . For RL, operation of rea
12 p09 Challenges A natural way to address this challenge is Fine-tuning VLAs with reinforcement learning (RL) . For RL, operation of rea
12 p10 Challenges A natural way to address this challenge is Fine-tuning VLAs with reinforcement learning (RL) . For RL, operation of rea
12 p11 Limitation of the existing works Existing RL fine-tuning of VLAs: rely on large-scale data → inefficient for rapid online adaptati
12 p12 Preliminary: VLA 12 Backbone model: π0.6 -> produce an action chunk (1 chunk = 50 actions = 1 second) (an action; 20ms)
12 p13 Preliminary: Reinforcement Learning in Robot Learning Taxonomy 1) Policy (=Actor) - 어떤 행동을 할지 결정 (e.g., VLA) - Neural network 2) R
12 p14 Preliminary: Reinforcement Learning in Robot Learning Reinforcement learning process Actor (Policy) 어떤 행동을 할지 결정 Real Robot 행동 실행 
12 p15 Preliminary: Reinforcement Learning in Robot Learning Critic (=Q-function) 15 Bellman’s equation discount factor reward action sta
12 p16 Preliminary: Reinforcement Learning in Robot Learning Critic (=Q-function) 16 discount factor action state reward
12 p17 Preliminary: Reinforcement Learning in Robot Learning Critic (=Q-function) 17 discount factor action state reward Robot simulation
12 p18 Sample efficient online RL - Sample-efficient online RL depends on the choice of state representation. (Before) Applying RL direct
12 p19 Sample efficient online RL - Sample-efficient online RL depends on the choice of state representation. (Before) Applying RL direct
12 p20 RL-Token : a learned readout embedding that summarizes the VLA’s knowledge into a small vector serving as the RL state. 20
12 p21 RL-Token : a learned readout embedding that summarizes the VLA’s knowledge into a small vector serving as the RL state. Encoder-de
12 p22 RL-Token : a learned readout embedding that summarizes the VLA’s knowledge into a small vector serving as the RL state. Encoder-de
12 p23 RL-Token : a learned readout embedding that summarizes the VLA’s knowledge into a small vector serving as the RL state. Encoder-de
12 p24 RL-Token : a learned readout embedding that summarizes the VLA’s knowledge into a small vector serving as the RL state. Encoder-de
12 p25 RL-Token : a learned readout embedding that summarizes the VLA’s knowledge into a small vector serving as the RL state. Encoder-de
12 p26 Training 26 🔥 Stage1 Adapting the VLA to expose an RL interface Autoregressive reconstruction objective
12 p27 Training 27 🔥 Stage1 Stage2 ❄ Critic Actor 🔥 🔥 Adapting the VLA to expose an RL interface Training “Critic” and “RL Policy” Autore
12 p28 Training 28 🔥 Stage1 Stage2 ❄ Critic Actor 🔥 🔥 Proprioceptive state information Adapting the VLA to expose an RL interface Alterna
12 p29 Experiment details 29
12 p30 Experiment details 30 🔥 Stage1 Stage2 ❄ Critic Actor 🔥 🔥 Proprioceptive state information Adapting the VLA to expose an RL interfa
12 p31 Experimental results Q1. Does online RL improve over the base VLA policy? 31 단위 시간당 성공횟수 성공률
12 p32 Experimental results Q2. How does RLT compare to alternative methods? 32
12 p33 Experimental results Q3. How much does each component contribute? 33
12 p34 Experimental results Q4. Does RLT lead to more effective emergent strategies? 34 Dataset 보다 수행속도 증가
12 p35 more? a bit exhaustive 35
12 p36 Take home message - Pretrained VLA 도 robot manipulation에서 Ethernet 꼽기 정도의 쉬운 테스크는 100% 성공한다. (좀 느릴뿐) - Robotics Reinforcement lear
12 p37 딴 얘기 비디오 모델 연구하던 회사들 robotics 로 확장 중 37
12 p38 딴 얘기2 같은 연구분야로 묶기에는 로봇테스크 별로 직면한 문제들이 꽤 다르다. 38
12 p39 딴 얘기3 Physical AI 는 아직 하나의 architecture-development paradigm 으로 수렴하지 않았음. 39 https://www.youtube.com/watch?v=cojKrhhVOzo
12 p40 끝 40
13 p01 1 Youngjung Uh
13 p02 2 World Model World Model Result Explicit VS Implicit MosaicMem
13 p03 3 World Model World Model Result Explicit VS Implicit MosaicMem World models are rising fast — and they demand two key elements: ①
13 p04 4 World Model World Model Result Explicit VS Implicit MosaicMem World models are rising fast — and they demand two key elements: ②
13 p05 5 World Model World Model Result Explicit VS Implicit MosaicMem World models are rising fast — and they demand two key elements: ②
13 p06 6 World Model World Model Result Explicit VS Implicit MosaicMem World models are rising fast — and they demand two key elements: ②
13 p07 7 World Model - Memory World Model Result Explicit VS Implicit MosaicMem Explicit memory Implicit memory MosaicMem (today’s paper)
13 p08 8 World Model - Memory World Model Result Explicit VS Implicit MosaicMem Explicit memory Implicit memory MosaicMem (today’s paper)
13 p09 9 Explicit memory World Model Result Explicit VS Implicit MosaicMem 정의: input image나생성비디오(=만들고자하는scene)를external 3D geometric cach
13 p10 10 Explicit memory World Model Result Explicit VS Implicit MosaicMem + 기하학적일관성을직접강제(directly enforces geometric consistency) + Geo
13 p11 11 Explicit memory World Model Result Explicit VS Implicit MosaicMem Latent Spatial Memory for Video World Models
13 p12 12 Explicit memory World Model Result Explicit VS Implicit MosaicMem LiveWorld: Simulating Out-of-Sight Dynamics in Generative Vid
13 p13 13 Implicit memory World Model Result Explicit VS Implicit MosaicMem 정의: world state를model의latent representation에저장, posed frame을f
13 p14 14 Implicit memory World Model Result Explicit VS Implicit MosaicMem + Flexibility = dynamics, appearance change, non-rigid factor
13 p15 15 MosaicMem World Model Result Explicit VS Implicit MosaicMem Explicit memory Implicit memory MosaicMem -3D primitive 사용 - Featur
13 p16 16 MosaicMem World Model Result Explicit VS Implicit MosaicMem Configuration 1. Representation (like explicit memory) 2. Condition
13 p17 17 MosaicMem – representation World Model Result Explicit VS Implicit MosaicMem explicit memory unit: points or splats Implicit me
13 p18 18 MosaicMem – representation World Model Result Explicit VS Implicit MosaicMem
13 p19 19 MosaicMem – representation World Model Result Explicit VS Implicit MosaicMem Patch => latent patch일듯
13 p20 20 MosaicMem – Conditioning World Model Result Explicit VS Implicit MosaicMem As source latent
13 p21 21 MosaicMem – Conditioning World Model Result Explicit VS Implicit MosaicMem Q1. source image에서의patch를그대로사용하는가? A1. ㄴㄴ. Target vi
13 p22 22 MosaicMem – Conditioning World Model Result Explicit VS Implicit MosaicMem Q1. source image에서의patch를그대로사용하는가? A1. ㄴㄴ. Target vi
13 p23 23 MosaicMem – Retrieval World Model Result Explicit VS Implicit MosaicMem As source latent Attention에서retrieval
13 p24 24 MosaicMem – + for camera conditioning World Model Result Explicit VS Implicit MosaicMem WarpRoPE, WarpLatent는간접적인카메라정보만줄뿐이다. 직접
13 p25 25 MosaicMem – + for camera conditioning World Model Result Explicit VS Implicit MosaicMem Projective Positional Encoding (PRoPE) 
13 p26 26 MosaicMem – + for camera conditioning World Model Result Explicit VS Implicit MosaicMem Projective Positional Encoding (PRoPE) 
13 p27 Vs Explicit memory World Model Result Explicit VS Implicit MosaicMem • Implicit retrieval로, Dynamic score가좋음 • Explicit mem에비해Came
13 p28 Vs Implicit memory World Model Result Explicit VS Implicit MosaicMem • Explicit한anchor의영향으로Camera pose controllability + retrieval
13 p29 Ablation World Model Result Explicit VS Implicit MosaicMem ControlMLP < PRoPE < MosaicMem w/o PRoPE (only WarpLatent + WarpRoPE) :
13 p30 Ablation World Model Result Explicit VS Implicit MosaicMem Warped Latent가카메라정확도에좋고, 화질과dynamic score는Warped RoPE가낫다. Warped Laten
13 p31 Conclusion World Model Result Explicit VS Implicit MosaicMem + explicit/implicit이장점을보일부분에각각사용 Explicit 파트=> Explicit memory (3D pr