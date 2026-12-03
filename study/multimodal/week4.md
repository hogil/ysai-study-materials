# Multimodal Week 4 정리 (Video Models)

근거: `video models.pdf`(48p, 본 강의 슬라이드), `GenCeption.pdf`(26p, 5주차 대학원생 발표용 -> 이번 녹취에서 다루지 않음), `week4_lecture_transcript.md`(75:01, CLOVA 오인식 많음 -> 문맥 교정). 매칭은 키워드 대조라 일부 '추정'.

## 1. 【최우선】 녹취록 - 슬라이드 매칭표 (video models.pdf)

| 녹취 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:00-02:37 | 공지(5주차는 출장으로 대학원생 대체 강의 = Video models are zero-shot learners / GenCeption, 퀴즈 예정). 이미지 -> 비디오: 시간 축 추가로 30fps면 1초=30장, 계산/데이터 폭증 -> 큰 기업만 가능. "어떻게 효율적으로?"가 출발점 | p.3 (Generating images vs videos) |
| 02:37-05:00 | **Inflation**: frozen text-to-image(T2I) 모델에 temporal layer를 끼워넣어 비디오 모델로 확장. 공개 데이터셋/백본 사용. 자기 연구실 논문 HARIVO | p.4, p.8 (Inflating T2I model: Frozen T2I, Train temporal layers, Public dataset/backbones), p.5 (HARIVO, ECCV 2024) |
| 05:36-09:35 | **Mapping network**(가장 중요하다고 강조): 이미지 모델은 비슷한 입력 노이즈여야 이웃 프레임이 비슷해짐, 그러나 비디오 모델 입력 노이즈는 프레임마다 독립 -> 그 간극을 메우는 mapping network 도입(어원은 GAN의 mapping network) | p.9 (Mapping network: video vs image latents 다름) |
| 09:42-11:45 | Temporal layer 종류(시간축 conv, full self-attention 등; 아키텍처는 덜 중요). Loss가 중요: (1) 일반 denoising loss, (2) **Regularization loss**: 비디오 모델 출력과 (temporal layer 건너뛴) 원래 이미지 모델 출력의 차이를 줄여 이미지 prior에서 멀어지지 않게 | p.10 (Training: denoising loss, video = image + temporal) |
| 11:45-14:39 | **Smoothness(temporal regularized self-attention) loss**: 이웃 프레임의 self-attention map이 비슷하도록. "사람이 아는 prior를 loss에 주입" | p.11 (More losses: smoothness, attention maps similar) |
| 14:39-19:59 | **Contrastive loss (Decoupled)**: 한 비디오 내 프레임의 중간 feature는 유사(positive), 다른 비디오는 비유사(negative; 이전 iteration feature를 저장해 사용). 구현 = softmax/cross-entropy 형태(CLIP, self-supervised learning과 동일 방식). 투영층 사용 | p.12 (contrastive loss: maximize similarity within video, minimize with other videos) |
| 19:59-22:53 | **Frame-wise text tokens**: 이미지 모델은 같은 조건이면 같은 출력 -> 프레임마다 조건을 조금씩 다르게(텍스트 임베딩에 프레임별 토큰 추가). 넣으면 움직임 커짐(걷기가 sliding에서 다리 엇갈림으로 개선), 빼면 움직임 작음 | p.13 (Frame-wise text tokens) |
| 22:53-24:54 | 공개 데이터셋만 사용(워터마크 있는 Shutterstock 등 크롤링 데이터와 대비). 유사 선행 연구: 3D U-Net 시공간 분해, 이미지/비디오 joint training, **Stable Video Diffusion**(데이터 큐레이션으로 유명) | p.15 (References of inflation: Video Diffusion Models, Imagen Video, Make-A-Video, Align your Latents, SVD) |
| 25:24-30:13 | **Inflation의 한계**: (1) 프레임별 2D VAE가 시간 중복을 압축 못함, (2) factorized(공간/시간 분리) attention은 대각선(공간+시간 동시 이동, 예: 움직이는 머리) 관계를 못 봄, (3) frozen image prior가 움직임 크기를 제한 | p.16 (Limitations: per-frame 2D VAE, factorized attention cannot follow a diagonal, frozen image prior caps motion) |
| 30:13-34:02 | 본격 비디오 모델 4축 소개 및 용어 정리: latent의 3가지 의미(샘플링 시작점 / diffusion 중간 변수 / VAE latent). 본 슬라이드는 VAE latent | p.17-18 (Part 1 Foundations, 1.3 Video-native design: Latent, Architecture, Conditioning, Data; CogVideoX/HunyuanVideo/LTX-Video/Wan 2.1) |
| 34:02-37:41 | **Axis 1 Latent**: 시간 축도 압축하는 3D causal VAE(예: 4프레임씩 묶음). **첫 프레임은 1프레임만** 넣음 -> 첫 프레임 이미지 조건/ I2V 가능. 압축은 계산량 감소, 분할 인코딩은 스트리밍 위함(월드모델에서 재다룸) | p.19 (Axis 1: latent; compression, split frames, 3D causal VAE) |
| 37:41-39:52 | **Axis 2 Architecture**: Transformer(DiT). 패치화(공간+시간) -> 토큰 -> Transformer -> unpatchify -> velocity(flow matching). **Full 3D attention**(이전의 factorized 대신), Flash attention 같은 효율화 덕분 | p.20 (Axis 2: Patchify then N blocks, AdaLN for t, full 3D attention by default, Flash attention, DiT, MMDiT) |
| 39:52-41:11 | **Conditioning 주입 방식**: cross-attention(텍스트) vs in-context(토큰 concatenation; 텍스트/이미지/latent 토큰을 모두 시퀀스에 넣음, MMDiT). 어느 쪽이 낫다 정착 안 됨 | p.21 (Axis 3: Conditioning; Wan 2.1 cross-attn, HunyuanVideo dual->single stream, MMDiT) |
| 41:11-45:13 | **Axis 4 Data**(매우 강조): VLM으로 recaption(수동 캡션은 비쌈), 움직임/aesthetic/오버레이/워터마크/장면 전환 필터링, 대기업은 데이터 비공개(open-closed gap은 대부분 데이터). 메타 강연 일화: 농구 영상 약하면 "농구 데이터를 더 모으면 된다". 오디오-비디오 때도 curation 얘기 예고 | p.22 (Axis 4: Data; recaption with VLM, filter motion/aesthetics/overlays, open-closed gap) |
| 45:13-45:55 | 상용 모델(Imagen Video, Make-A-Video, Veo 3, Sora 등)은 비공개 API. 대응하는 오픈소스(CogVideoX, HunyuanVideo, Wan 등) 활용 | p.23 (Timeline) 추정 |
| 45:55-48:09 | 비디오 "묘사(describe)" 프레임워크: 가로축 = 무엇을(content/appearance/structure/viewpoint/motion), 세로축 = 언제 주는가(한 번 sparse / 모든 프레임 dense / 생성 중 interactive). "모델 굽는다" 표현 설명 | p.24-26 (Part 2: Describing the video, What x when) |
| 48:09-52:58 | **Text 조건**: 사용자의 짧은 프롬프트를 VLM 캡션 스타일(상세)로 바꾸는 **prompt rewriter**(대부분 모델이 동봉). "지시하는 게 아니라 학습 캡션 분포 속 캡션을 찾는 것". **Image 조건**: 첫 프레임 -> 생성이 '예측'이 됨, 첫+마지막 프레임 -> interpolation, 데이터 준비 쌈(비디오에서 프레임만 뽑으면 됨). 공이 파이프에서 나와 경사면 오르는 예(t2v vs i2v vs GT) | p.27 (Text: rewriter), p.28 (Image: first frame, first+last), p.29 (With/without first frame, t2v/i2v/GT) |
| 55:08-56:19 | Temporal 조건의 문제: "곰이 머리를 빨리 돌린다"는 속도/방향/가속이 지정 불가 -> sparse(텍스트/이미지 1회) vs dense 조건 필요 | p.31 (Temporal condition? Problem: how quick is quickly...) |
| 56:19-57:39 | **Dense structural condition**: 모든 프레임에 skeleton/pose 제공. ControlNet을 시간축으로 확장(Animate Anyone, Gen-1). "생성 전에 미리 줌 = open-loop" 개념 | p.32 (Structure: ControlNet moved into time) |
| 57:39-1:05:10 | **궤적(trajectory) 조건**: 마우스 화살표로 이동 지정(결과가 마우스와 동시 생성처럼 보이나 사실 미리 준 것). 두 접근: (a) Motion Prompting: 궤적 위에 track별 임베딩 벡터를 시공간에 채움 + **ControlNet**으로 주입(아키텍처 복제 -> 메모리/계산 2배), (b) **Wan-Move**: 첫 프레임 feature를 궤적 위치에 복사/덮어쓰기 + concat해 한 모델로 처리(별도 aux 모델 불필요, uncond/cond CFG), DiT block fine-tune | p.33 (Let's use trajectories: how to encode / inject), p.34 (사이트), p.35-36 (MotionPrompting CVPR 2025 Oral: track condition, ControlNet), p.37-39 (Wan-Move NeurIPS 2025: duplicate first-frame features, concat, training) |
| 1:05:25-1:07:37 | **Viewpoint(카메라)**: 카메라 궤적 조건(MotionCtrl, CameraCtrl, Unified Camera Positional Encoding 등). 3D 사전지식 필요, 자세히 안 다룸. 3D+motion 동시(optical flow+depth) 계열 | p.41 (Viewpoint(camera)), p.43 (Motion: DragNUWA, Tora, Go-with-the-Flow, 3D Point Tracks) |
| 1:07:37-1:09:41 | Audio(효과음) vs Speech(사람 말), lip-synced video, **Multi-shot**(스토리보드; 터널 전/속/후 샷 예) | p.44 (Audio generated with the video, Speech, Multi-shot storyboards) |
| 1:09:41-1:13:59 | **Action 조건과 open-loop vs closed-loop**: Open-loop(여기서 다룸) = 모든 조건을 미리 주고 한 번에 생성. Closed-loop = 한 프레임 생성 -> 유저 입력(왼쪽 이동, 발사 등) -> 다음 프레임(월드 모델, 게임 GameNGen/Genie 2/DIAMOND/Cosmos). 월드 모델에서 재다룸(7주차). 전체 What x When 표 복습 | p.45-46 (Action as a native modality), p.47 (A big picture: What x When) |

## 2. 시험 단서
- 00:00: "다음 주에 퀴즈" (5주차 시간, 퀴즈 1: 강의계획 `video models.pdf` p.2에 'Audio-Video Models, 퀴즈1'). 5주차 내용은 대학원생 발표(Video models are zero-shot learners and reasoners / GenCeption)이며, 교수님이 "발표 보고 수업에 써도 되겠다고 확인한 것이니 믿고 들어라"고 언급. 퀴즈 범위는 이전 내용 포함 가능성(추정).
- 05:36: mapping network를 "저희가 제일 중요하게 생각했다"고 강조.
- 10:00-14:39: loss 설명 "아키텍처보다 loss가 중요해서 설명한다".
- 19:59: contrastive loss(softmax/cross-entropy 형태, CLIP과 동일 방식) "기억해 두시면 좋겠다".
- 39:52: cross-attention vs in-context(token concatenation) 개념을 "잘 알아두셨으면 좋겠다".
- 41:11-45:13: 데이터가 중요(VLM recaption, 필터링, open-closed gap) 반복 강조 (메타 일화).
- 55:08-57:39, 1:09:41-1:13:15: sparse/dense, open-loop/closed-loop 구분을 "나중에 월드 모델에서 쓸 것"이라며 거듭 강조.
- 직접적인 "시험에 나온다" 발언은 없음.

## 3. 핵심 개념
- 비디오 = 이미지에 시간 축 추가 -> 계산/데이터 폭증(30fps x 초).
- **Inflation**: frozen T2I + 학습 가능한 temporal layer(+ mapping network, 몇 가지 loss). 구성: mapping network(프레임 독립 노이즈 -> 이웃 프레임이 유사한 이미지가 나오는 입력), temporal layer(conv/attention), denoising loss + regularization loss(이미지 모델과의 출력 차이) + smoothness loss(self-attention map 유사) + decoupled contrastive loss(같은 비디오 feature 유사, 다른 비디오 비유사) + frame-wise text tokens(프레임별 조건 차이로 큰 움직임).
- Inflation 한계: 2D VAE per-frame, factorized attention(대각선 못 봄), frozen image prior가 움직임 제한.
- **Video-native 4축**: Latent(3D causal VAE, 시간 압축, 첫 프레임 단독), Architecture(DiT: patchify -> full 3D attention -> unpatchify, flow matching velocity), Conditioning(cross-attention vs in-context token concat), Data(VLM recaption, 필터링, open-closed gap).
- 조건 분류 What x When: What = content/appearance(text, image) / structure(depth, pose, trajectory) / viewpoint(camera) / motion(drag); When = sparse(1회) / dense(모든 프레임) / interactive(closed-loop action).
- Prompt rewriter(학습 캡션 분포에 맞춤), First/last frame conditioning(예측/보간).
- 궤적 조건: Motion Prompting(track embedding + ControlNet) vs Wan-Move(첫 프레임 feature 복사 + concat; 더 가볍다는 교수 의견).
- Open-loop vs Closed-loop(world model의 기반).
- 용어: latent의 세 가지 의미, "모델을 굽는다" = 학습.
- 5주차 예고(GenCeption.pdf 요약, 녹취에는 없음): NLP는 objective+interface 통일 vs CV는 task-specific; Veo 3 zero-shot(perception/modeling/manipulation/reasoning, Chain-of-Frames); GenCeption = video DiT를 fine-tune해 single-pass perceiver, synthetic data(Blender 7,500 videos)로 학습, Wan2.1 backbone이 V-JEPA/VideoMAE보다 우수.

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
- 슬라이드만: p.6 (빈 슬라이드), p.14, p.23 timeline 도표 세부, p.30/40/42 목차 반복, p.32 Gen-1/ControlNet 인용 논문, p.34 프로젝트 사이트 링크, p.48; 아키텍처 수식/세부(AdaLN, MMDiT dual->single stream, Cosmos 3), 카메라 조건 세부(ReCamMaster, TrajectoryCrafter).
- GenCeption.pdf 전체(26p)는 본 녹취에서 다루지 않음(5주차 발표 자료).
- 녹취만: 메타 농구 데이터 일화, "굽는다" 표현, Shutterstock 워터마크, 상용 모델에 대한 개인 의견, 컨트롤넷/CLIP 선수지식 안내, "마우스 동시 생성처럼 보이는 것은 착시" 설명, 퀴즈/대체 강의 공지.

## 5. 예상 문제
1. 비디오 모델이 이미지 모델보다 어려운 이유와, inflation 접근의 기본 아이디어는? 정답: 시간 축 추가로 계산/데이터 폭증. 학습된 T2I 모델을 얼리고(frozen) 프레임 사이를 잇는 temporal layer만 삽입해 학습.
2. Mapping network가 필요한 이유는? 정답: 이미지 모델은 입력 노이즈가 비슷해야 이웃 프레임이 비슷한 이미지를 낳는데, 비디오 생성용 노이즈는 프레임마다 독립이라 다름 -> 이를 이미지 모델이 받기 좋은 형태로 바꿔주는 간극 메우기.
3. Inflation 논문에서 사용한 추가 loss 세 가지와 목적은? 정답: regularization loss(비디오 모델 출력과 원 이미지 모델 출력을 가깝게, 이미지 prior 보존), smoothness loss(이웃 프레임 self-attention map 유사), decoupled contrastive loss(같은 비디오 프레임 feature끼리 유사 / 다른 비디오는 비유사).
4. Video-native 모델의 4축과 각 핵심 변화를 쓰라. 정답: Latent(3D causal VAE로 시간 압축, 첫 프레임 단독 처리), Architecture(DiT, patchify 후 full 3D attention, Flash attention), Conditioning(cross-attention vs in-context token concatenation), Data(VLM recaption, 움직임/aesthetic/워터마크 필터, open-closed gap).
5. Open-loop와 closed-loop 조건 방식의 차이와 각각의 예는? 정답: Open-loop = 텍스트/pose/궤적/카메라 등 모든 조건을 생성 전에 한 번에(또는 프레임별로 미리) 주고 한 번에 비디오 생성. Closed-loop = 한 프레임 생성 후 사용자 action(이동, 발사 등)이 들어와 다음 프레임 생성(게임/world model: GameNGen, Genie 2, DIAMOND).
(추가) 6. Wan-Move와 Motion Prompting(ControlNet) 방식 차이는? 정답: Motion Prompting은 궤적별 track embedding을 시공간에 채워 ControlNet 분기(아키텍처 복제로 메모리/계산 2배)로 주입, Wan-Move는 첫 프레임 feature를 궤적 위치로 복사해 입력에 concat, 단일 모델로 처리(가벼움).
