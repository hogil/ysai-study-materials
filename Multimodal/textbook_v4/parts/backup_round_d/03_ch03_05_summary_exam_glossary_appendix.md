## 한 장 요약

### 요약 1. 비디오 모델의 발전을 한 문장씩

1. 비디오 = 이미지 + 시간 축이라 연산량과 데이터가 폭증한다(기초 B1, 1절).
2. 첫 해법은 **이미지 모델을 얼리고 시간 층만 끼워 넣는 inflation**(AnimateDiff, Video LDM, HARIVO)이었다(2-3절).
3. 한계 세 가지: 프레임별 2D VAE는 시간 중복을 못 줄이고, factorized attention은 대각선을 직접 못 보고, 얼린 prior는 움직임 크기를 제한한다(4절).
4. 그래서 **video-native 설계**: Latent(3D causal VAE), Architecture(patchify + full 3D attention DiT), Conditioning(cross-attention 대 in-context), Data(VLM recaption + 필터링)(5절).
5. 조건은 **무엇(content, appearance, structure, viewpoint, motion, dynamics) x 언제(한 번 / 프레임별 open loop / 프레임별 closed loop)**로 정리한다(7-12절).
6. closed loop(action이 프레임 뒤에 도착)는 **월드 모델로 가는 다리**다(12절).

### 요약 2. Inflation 계열 대 video-native 계열 (축별)

| 축 | Inflation (2022-2024 초) | Video-native (CogVideoX, HunyuanVideo, LTX-Video, Wan) |
|---|---|---|
| Latent | 프레임별 2D VAE(시간 압축 없음; Video LDM은 디코더를 시간적으로 파인튜닝) | 3D causal VAE, 8x 공간, 4x 시간, 16채널(LTX는 1:192) |
| Architecture | U-Net + 삽입 temporal layer, factorized attention `O(TS²+ST²)` | patchify + DiT/MMDiT, full 3D attention `O((TS)²)` + Flash attention |
| 텍스트 주입 | cross-attention | cross-attention(Wan) 또는 in-context(CogVideoX, HunyuanVideo single-stream, MMDiT) |
| 이미지 prior | 얼림(움직임 크기 제한) | 비디오 데이터로 직접 학습 |
| 학습 목표 | `ε` 예측(HARIVO) | v-prediction(CogVideoX), flow matching(Wan) |
| Data | 공개 데이터(워터마크 포함) | VLM recaption + 움직임/미관/오버레이 필터 |
| 대표 | VDM, Video LDM, SVD(전체 파인튜닝), AnimateDiff, HARIVO | CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1 |

### 요약 3. 조건 주입 방법 비교

| 방법 | 신호 | 인코딩 | 주입 | 장점 / 단점 |
|---|---|---|---|---|
| 텍스트(+rewriter) | 문장 | 텍스트 인코더 | cross-attn 또는 이어 붙임 | 학습 캡션 분포에 맞춰야 함 |
| 첫 프레임(I2V), FLF | 이미지 | 첫 프레임(+0 채움)을 VAE로 | 잡음 latent와 채널 concat | 데이터가 거의 공짜 / 시작 장면을 고정 |
| ControlNet식(pose, depth, flow) | 프레임별 control map | 프레임별 map | 복제 branch + zero conv | 구조 전달 정확 / 모델 2배 |
| Motion Prompting | 점 궤적 | 트랙별 무작위 임베딩을 `(T,H,W)`에 래스터화 | ControlNet | 임의 개수 궤적 / 2배, 외형 정보 없음 |
| Wan-Move | 점 궤적 | 첫 프레임 feature를 궤적 따라 복제 | 채널 concat, 보조 모델 없음 | 작고 효율적, 외형 포함 / DiT 파인튜닝 |
| Go-with-the-Flow | optical flow | flow로 warp한 상관 노이즈 | 입력 노이즈 | 구조 변경 0 / 외부 flow 필요 |
| 카메라(절대) | 포즈, Plücker `(d, o×d)` | `H x W x 6` 맵 등 | 모듈/adapter | 단순 / 좌표계 종속 |
| 카메라(상대) | PRoPE, Relative Ray | 광선별 상대 변환 | attention 수식 | 일반화 / 구현 복잡 |
| Action | 키 입력 | 토큰 | closed loop 되먹임 | 월드 모델로 연결 |

### 요약 4. 조건 시점 비교

| | open loop | closed loop |
|---|---|---|
| 조건 도착 시점 | 생성 전에 전부 | 모델이 프레임을 낸 뒤 |
| 생성 단위 | 전체 프레임 한 번에 | 프레임(또는 chunk)별 순차 |
| 모델 호출(5프레임 x 4스텝) | 4번 | 20번 |
| 예 | text, image, pose, camera, drag | action(GameNGen, Genie 2, DIAMOND, Cosmos 3) |
| 이 덱 내 위치 | Part 2 | Part 2 끝, Part 3(월드 모델) 시작 |

### 요약 5. 기억해야 할 숫자

| 항목 | 값 |
|---|---|
| 1280x720 이미지 한 장 | 2,764,800 값 |
| 121프레임 비디오 | 334,540,800 값 |
| latent 프레임 수 | `1 + (F−1)/4` (121 -> 31) |
| 압축 후 latent | `[31, 90, 160, 16]` = 7,142,400 (46.8배) |
| 토큰 수 (패치 2x2) | 111,600 |
| full 3D / factorized 비용 | 30.7배 (`S=3600, T=31`) |
| 2D VAE(T=121) / 3D VAE(T=31)의 full attention | 15.2배 |
| in-context 추가 비용(텍스트 512) | 영상 self-attn 대비 +0.92% |
| HARIVO 설정 | `M=77, D=768, K=3, F=24`, `τ=0.1`, `λ=0.1`, `α=40` |
| HARIVO ablation FVD | 1934.72 -> 1099.33 -> 1001.41 -> 922.67 -> 787.87 |
| SVD 정제 | 577M -> 152M 클립 (약 26%) |
| Wan-Move 격자(예) | 131,040칸 중 210칸(0.16%) |

---

## 시험 대비 총정리

> 이 절은 **필자가 만든 학습 가이드**이며 교수가 공지한 출제 범위가 아닙니다. 전사에는 교수가 이 주제의 시험 범위를 직접 말한 구간이 **없습니다**(퀴즈가 다음 주에 있다는 일정 안내뿐). 전사는 자동 인식이라 틀렸을 수 있습니다. 아래는 교수가 반복해서 강조한 것과 슬라이드 구조상 중심인 것에 대한 필자의 판단입니다.

### 꼭 말할 수 있어야 하는 개념 (우선순위)

1. **Inflation의 세 요소와 한계 세 가지.** 얼린 T2I + 시간 층만 학습 + 공개 데이터. 한계: 프레임별 2D VAE(시간 중복 미압축), factorized attention(대각선), frozen prior(움직임 제한). 각 한계가 왜 생기는지 한 문장씩.
2. **HARIVO의 다섯 요소**(mapping network: 교수가 가장 중요하게 여김, `L_reg`, `L_TRS`, `L_DC`, frame-wise token)와 각 식의 기호 의미. 추론의 MG sampling.
3. **contrastive loss = softmax/cross-entropy 분류 구조**. 교수가 "기억해 두시면 좋겠다"고 했음. InfoNCE 손계산(0.650, 0.430).
4. **네 축 체크리스트와 핵심 문장**: 3D causal VAE(8x, 4x, 16채널, 첫 프레임이 1프레임인 이유, causal의 뜻), patchify -> full 3D attention(Flash attention 덕, "not because it is cheap"), cross-attention 대 in-context(교수: 정착되지 않음), data(VLM recaption, 필터링, open-closed 격차).
5. **토큰/압축 계산**: latent 프레임 `1 + (F−1)/4`, 토큰 = latent 프레임 x `(H/8/p)` x `(W/8/p)`. 5초 720p = 111,600, factorized 대 full 30.7배, 시간 압축의 제곱 효과 15.2배.
6. **prompt rewriter의 이유**: 학습은 긴 VLM 캡션, 추론은 짧은 사용자 문장.
7. **what x when 표와 open 대 closed loop**: 교수가 계속 강조("속으시면 안 돼요").
8. **궤적 조건 비교**: Motion Prompting 대 Wan-Move를 encode/inject 틀로.
9. **카메라**: absolute 대 relative, Plücker, UCPE가 가장 최근/최고라는 교수 평. 세부는 교수가 생략했으므로 깊은 출제 가능성은 낮다고 추정(확정 아님).
10. 오픈 대 클로즈드 대응(p23), SVD의 기여(data curation), Audio/Speech/Multi-shot, "농구 경기 데이터셋" 일화.

### 계산 연습 (정답 포함)

1. `X_0 = −1`, `X_1 = 2`, `t = 0.25`일 때 `X_t`와 정답 속도 `v`는? -> `X_t = 0.75·(−1) + 0.25·2 = −0.25`, `v = 3`.
2. 81프레임, `480x832`, 공간 8배, 시간 4배, 패치 `2x2`의 토큰 수? -> latent 프레임 `1 + 80/4 = 21`, 공간 `60 x 104`, 패치 후 `30 x 52 = 1,560`, 총 `21 x 1,560 = 32,760`토큰.
3. 위 토큰 수의 full attention 점수 쌍은? -> `32,760² = 1.0732 x 10^9`.
4. 같은 영상을 프레임별 2D VAE로 인코딩(latent 프레임 81개)하면 full attention은 몇 배? -> `(81/21)² = 14.9`배.
5. HARIVO 24프레임, `64x64` latent에서 temporal attention과 spatial attention 한 층의 점수 쌍은? -> 시간 `4096 x 24² = 2,359,296`, 공간 `24 x 4096² = 402,653,184`.
6. InfoNCE: positive 3.0, negative 0.5/0.2/0.1이면 loss는? -> 분모 `20.086 + 1.649 + 1.221 + 1.105 = 24.061`, `p = 0.835`, loss `0.181`.
7. in-context의 추가 비용: 영상 111,600, 텍스트 512일 때 영상 self-attention 대비? -> `112,112² / 111,600² = 1.0092`, 약 +0.92%.
8. 카메라 두 대의 절대 `x`가 1과 3일 때 장면을 +10 평행이동하면 상대 이동은? -> 그대로 2.
9. 프레임 5개, 프레임당 4스텝에서 closed loop의 호출 수는? -> 20번(open loop는 4번).
10. Wan-Move 격자 `21 x 60 x 104`에서 궤적 10개가 채우는 최대 칸 수와 비율은? -> 210칸, 0.16%.

### 서술형 연습 (모범 답안의 뼈대)

**Q1. 이미지 모델을 얼리고 시간 층만 학습하는 방식의 장점과 세 가지 한계를 설명하고, video-native 설계가 각 한계를 어떻게 푸는지 쓰시오.**
- 장점: 이미지 모델의 품질/다양성 재사용, 가벼운 학습, 기성 도구(ControlNet, DreamBooth, LoRA) 호환, 공개 데이터로 가능.
- 한계 1(2D VAE) -> 3D causal VAE로 시간 4배 압축(토큰 3.9배 감소, attention 15배 감소).
- 한계 2(대각선) -> 패치화로 토큰을 `10^5`로 줄이고 Flash attention으로 full 3D attention.
- 한계 3(frozen prior) -> 비디오 데이터로 직접 학습, 데이터 정제와 VLM recaption.

**Q2. HARIVO의 mapping network가 필요한 이유와 `L_reg`의 역할을 쓰시오.**
- 이미지 모델은 locally continuous. IID 노이즈를 이웃 프레임에 넣으면 비슷한 이미지를 만들기 어렵다. 앞단 네트워크가 IID 노이즈를 비디오에 맞는 입력으로 학습해서 바꾼다(재매개변수화 트릭 유지, PYoCo식 공유 노이즈와 대비).
- `L_reg`: 시간 층 포함 출력과 이미지 경로 출력의 L2 차이를 줄여 이미지 모델 능력 보존. `λ_t = 1 − t/T`.

**Q3. cross-attention과 in-context 조건 주입을 마스크, 비용, 확장성 관점에서 비교하시오.**
- 마스크: 단방향 대 전체 양방향. 비용: 텍스트가 짧아 차이 작음(+0.92%). 확장성: 새 modality를 토큰으로 덧붙이면 되는 in-context가 유리. 교수: 정착되지 않음. 예: Wan(cross) 대 HunyuanVideo(dual -> single), CogVideoX(이어 붙임 + expert AdaLN).

**Q4. Motion Prompting과 Wan-Move의 궤적 encode/inject 방식을 비교하고 각각의 장단점을 쓰시오.** (9.6절 표 참조)

**Q5. open loop와 closed loop의 차이와, 왜 closed loop가 월드 모델로 이어지는지 설명하시오.** (12.2절)

### 시험에서 틀리기 쉬운 포인트

- latent 프레임 수는 `F/4`가 아니라 `1 + (F−1)/4`.
- causal은 "과거를 못 쓴다"가 아니라 "미래를 안 본다".
- `L_reg`는 정답이 아니라 이미지 경로 출력과 비교.
- full 3D attention은 싸지 않다("not because it is cheap").
- dense/sparse와 open/closed는 다른 축.
- 궤적 데모는 open loop(실시간 상호작용이 아님).
- p38의 uncond/cond는 CFG 분기가 아니다.
- recaption은 영어 실력이 아니라 캡션 분포를 배운다.

---

## 용어집

| 용어 | 뜻 |
|---|---|
| Action | 사용자/에이전트의 행동 입력(키 입력 등). closed loop 조건 |
| AdaLN (adaLN-Zero) | 시간(조건) 임베딩에서 scale, shift, gate를 만들어 정규화 층에 주입(Zero는 gate를 0 초기화) |
| Appearance | 외형, 정체성을 알려 주는 조건(참조 이미지 등) |
| Attention map | 각 위치가 어느 위치를 참고하는지의 가중치 격자 |
| Causal (convolution/VAE) | 미래 프레임을 보지 않도록 패딩을 앞쪽에 둔 구조. 스트리밍 가능 |
| CFG | classifier-free guidance. `v̂ = v(∅) + s(v(c) − v(∅))` |
| CLIPSIM | 프레임-텍스트 CLIP 코사인 유사도 평균 |
| Closed loop | 조건이 모델의 출력 뒤에 도착하고 그 출력에 의존 |
| ControlNet | 원본 블록을 잠그고 학습 가능한 복사본을 zero conv로 연결해 조건을 더하는 방법 |
| Contrastive loss | 같은 비디오의 feature는 가깝게, 다른 비디오의 feature는 멀게 |
| Decoupled contrastive loss | InfoNCE 분모에서 positive 항을 뺀 변형(HARIVO 식 4) |
| Dense / Sparse 조건 | 프레임마다 주는 조건 대 생성 전에 한 번 주는 조건(교수의 정의) |
| DiT | Diffusion Transformer. 패치 토큰에 Transformer 블록을 적용 |
| Dual-stream -> Single-stream | HunyuanVideo: 초반은 modality별 파라미터, 후반은 이어 붙여 공유 |
| EPE | end-point error. 지정 궤적과 생성 영상 점 사이의 평균 거리 |
| FLF2V | first-last-frame to video. 첫+끝 프레임 조건(보간) |
| Flash attention | `N x N` 표를 저장하지 않고 블록 단위로 계산하는 attention 구현 |
| Flow matching | 직선 경로의 속도를 학습하는 생성 방법(02장) |
| Frame-wise token | 프레임마다 다른 추가 텍스트 토큰(HARIVO) |
| FVD | Fréchet Video Distance. I3D feature 분포 사이의 거리(낮을수록 좋음) |
| h-space | U-Net 병목의 가장 깊은 feature 공간 |
| In-context (token concatenation) | 모든 condition을 토큰으로 이어 붙여 한 시퀀스에서 self-attention |
| Inductive bias | 학습 전에 모델/loss에 넣은 가정 |
| Inflation | 사전학습 T2I를 얼리고 시간 층을 끼워 비디오 모델로 확장(교수 표현) |
| InfoNCE | softmax + cross-entropy 형태의 contrastive loss |
| Latent | (a) 시작 노이즈, (b) 확산 중간 상태, (c) VAE의 압축 표현 |
| Locally continuous | 비슷한 입력이면 비슷한 출력 |
| Mapping network | IID 노이즈를 비디오용 입력으로 바꾸는 앞단 네트워크(HARIVO) |
| MG sampling | mitigating gradient sampling. 이웃 프레임 유사도 gradient로 추론 보정 |
| MMDiT | 텍스트와 이미지 토큰을 modality별 파라미터로 처리하며 함께 attention하는 DiT 변형 |
| Open loop | 모든 조건을 생성 전에 주고 한 번에 생성 |
| Patchify / Unpatchify | latent를 토큰으로 자르기 / 출력 토큰을 latent 모양으로 합치기 |
| Plücker encoding | 화소 광선의 `(d, o×d)` 6차원 카메라 인코딩 |
| Prompt rewriter | 짧은 사용자 프롬프트를 학습 캡션 분포의 상세 프롬프트로 확장 |
| Relative Ray Encoding | 광선 기준 국소 좌표계로 상대 카메라 변환을 쓰는 UCPE의 핵심 |
| Self-attention map loss (TRS) | 이웃 프레임 attention map의 차이를 줄이는 loss |
| Temporal layer | 이웃 프레임을 서로 보게 하는 층(시간 conv, 시간 attention) |
| Track embedding | 궤적마다 붙이는 고유 벡터(Motion Prompting) |
| 3D causal VAE | 시간까지 압축하고 미래를 보지 않는 VAE(첫 프레임 1, 이후 4프레임 단위) |
| UCPE | Unified Camera Positional Encoding |
| VAE | 변분 오토인코더. latent를 정돈하는 KL 항을 가진 인코더-디코더 |
| VBench | 16개 차원의 비디오 생성 평가 벤치마크 |
| VLM recaption | VLM으로 비디오에 자세한 캡션을 자동 생성 |
| Zero convolution | 가중치와 편향을 0으로 초기화한 1x1 conv(ControlNet) |

---

## 더 읽을 거리

이 장에서 실제로 읽고 인용한 논문입니다(제목과 arXiv ID).

- HARIVO: Harnessing Text-to-Image Models for Video Generation (Kwon et al., ECCV 2024), arXiv 2410.07763.
- CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer (ICLR 2025), arXiv 2408.06072.
- Wan: Open and Advanced Large-Scale Video Generative Models (2025), arXiv 2503.20314.
- HunyuanVideo: A Systematic Framework For Large Video Generative Models (2024), arXiv 2412.03603.
- LTX-Video: Realtime Video Latent Diffusion (2024), arXiv 2501.00103.
- Scalable Diffusion Models with Transformers (DiT, Peebles and Xie, ICCV 2023), arXiv 2212.09748.
- Video Diffusion Models (Ho et al., 2022), arXiv 2204.03458.
- Align your Latents (Blattmann et al., CVPR 2023), arXiv 2304.08818.
- Stable Video Diffusion (Blattmann et al., 2023), arXiv 2311.15127.
- AnimateDiff (Guo et al., ICLR 2024), arXiv 2307.04725.
- Adding Conditional Control to Text-to-Image Diffusion Models (ControlNet, ICCV 2023), arXiv 2302.05543.
- Motion Prompting: Controlling Video Generation with Motion Trajectories (CVPR 2025), arXiv 2412.02700.
- Wan-Move: Motion-controllable Video Generation via Latent Trajectory Guidance (NeurIPS 2025), arXiv 2512.08765.
- CameraCtrl: Enabling Camera Control for Video Diffusion Models (ICLR 2025), arXiv 2404.02101.
- Unified Camera Positional Encoding for Controlled Video Generation (UCPE), arXiv 2512.07237.
- Go-with-the-Flow: Motion-Controllable Video Diffusion Models Using Real-Time Warped Noise (CVPR 2025), arXiv 2501.08331.

슬라이드가 인용하지만 이 장에서 직접 읽지 않은 논문: Imagen Video, Make-A-Video, Mochi, Movie Gen, MotionCtrl, ReCamMaster, TrajectoryCrafter, DragNUWA, Tora, Gen-1, Animate Anyone, GameNGen, Genie 2, DIAMOND, Cosmos 3, Generative Video Motion Editing with 3D Point Tracks, MMDiT. 이들에 대한 서술은 슬라이드 문구의 범위를 넘지 않았습니다.

---

## 부록: 읽기 안내

### A. 출처 태그

| 태그 | 뜻 |
|---|---|
| (슬라이드), (슬라이드 이미지) | 강의 슬라이드의 텍스트 / 렌더 이미지에서 직접 읽은 것 |
| (논문) | 원 논문(arXiv PDF)에서 확인한 것 |
| (강의) | 전사에서 교수가 한 말(요약 표현) |
| (일) | 필자의 직접 계산 또는 장난감 예(가정 포함) |
| (추정) | 필자의 추론 |
| 확인 불가 | 슬라이드, 논문, 전사로 확인하지 못함 |

### B. 전사 오인식 교정 (CLOVA 자동 전사)

| 전사 표기 | 해석(문맥) |
|---|---|
| 카리보 | HARIVO |
| 유니치 모델 | U-Net 모델 |
| 템플롤/템퍼롤 레이어 | temporal layer |
| 인터넷 프레임들 | 이웃(neighboring) 프레임들 |
| 스테이블 시션 | Stable Diffusion |
| VA | VAE |
| bo3 | Veo 3 |
| 원 모드 | Wan-Move |
| 댄스, 스파이스 | dense, sparse |
| 오픈 룸 / 클로즈드 룸 | open loop / closed loop |
| 컨트롤렛 | ControlNet |
| 제너럴 로고 디자인 오너 | General-Purpose Vision Learners(다음 주 04장 주제) |
| 15초 = 이미지 150장 | 30fps x 15초는 450장(구두 실수 또는 인식 오류, 확인 불가) |

### C. 일정 안내 (전사 00:00)

교수는 원래 5주 차로 계획했던 비디오 모델 관련 발표(제너럴 퍼포스 비전 러너 계열)를 다음 주에 다룬다고 했고, 다음 주는 교수가 출장이라 **대학원생이 대리 강의**를 하며 교수가 그 발표를 미리 보고 수업에 써도 되겠다고 확인했다고 말했습니다. 퀴즈가 예정되어 있다고 했고 구체 범위는 전사에서 확인되지 않습니다. 다음 주 내용은 이 책의 04장(GenCeption)입니다. 전사에 "5주 차에 오디오 비디오 모델로 넘어가 보겠다"는 문장이 있으나 오인식이 겹쳐 주차 번호는 확인 불가입니다.

### D. 슬라이드-절 대응표 (video models.pdf, 48쪽)

| 슬라이드 | 이 장의 위치 | 슬라이드 | 이 장의 위치 |
|---|---|---|---|
| p1 표지 | 건너뜀 | p25 What x when 중간판 | 7.2 |
| p2 강의 계획 | 건너뜀(교재 위치는 이 책 개요) | p26 목차(2.2 강조) | 건너뜀(7.1 언급) |
| p3 Image vs Video | 1 | p27 Text | 7.3 |
| p4 Inflating T2I | 2 | p28 Image | 7.4 |
| p5 HARIVO 표지 | 건너뜀 | p29 첫 프레임 유무 | 7.5 |
| p6 HARIVO 소속 | 2 | p30 목차(2.3 강조) | 건너뜀 |
| p7 p3 중복 | 건너뜀(1에 언급) | p31 Temporal condition | 8.1 |
| p8 p4 중복 | 건너뜀(2에 언급) | p32 Structure | 8.2 |
| p9 Mapping network | 2.1 | p33 Let's use trajectories | 9.1 |
| p10 Training | 2.2 | p34 링크 페이지 | 9.1(함께 설명) |
| p11 smoothness | 2.3 | p35-36 Motion Prompting | 9.2-9.3 |
| p12 contrastive | 2.4 | p37-39 Wan-Move | 9.4-9.6 |
| p13 Frame-wise tokens | 2.5 | p40 목차(2.4 강조) | 건너뜀 |
| p14 QR 표지 | 건너뜀(2에 언급) | p41 Viewpoint | 10 |
| p15 inflation 참고문헌 | 3 | p42 목차(2.5 강조) | 건너뜀 |
| p16 Limitations | 4 | p43 Motion | 11.1 |
| p17 Part 1 | 5.1 | p44 Audio/Speech/Multi-shot | 11.2 |
| p18 네 축 | 5.1 | p45 Action? | 12.1 |
| p19 Latent | 5.2 | p46 open/closed loop | 12.2 |
| p20 Architecture | 5.3 | p47 What x when 최종판 | 12.3 |
| p21 Conditioning | 5.4 | p48 Thank you | 건너뜀 |
| p22 Data | 5.5 | (슬라이드에 없는 보충) | 13(평가) |
| p23 Timeline | 6 | p24 Part 2 목차 | 7.1 |

### E. 이전 판본의 불확실성 중 해소된 것과 남은 것

**해소됨.**
- HARIVO의 소속: 슬라이드 p6의 이미지에서 Yonsei University, Adobe, UIUC, Portland State University, GivernyAI가 읽힘(논문 첫 쪽과 일치).
- "Decoupled" contrastive loss의 이름과 식: 논문 식 (4)로 확인(분모에서 positive 항 제거, `τ=0.1`, negative 큐).
- Go-with-the-Flow의 warped noise: optical flow로 warp한 시간적 상관 노이즈, 공간적 가우시안 유지(논문 초록).
- Wan-Move의 `uncond/cond`: 교수가 얹은 주석이며 채널 concat은 논문으로 확인. CFG 분기 해석은 채택하지 않음.
- UCPE: 논문(arXiv 2512.07237)을 찾아 Relative Ray Encoding, 1% 미만 adapter 확인.
- zero convolution: 논문 Fig. 2 캡션으로 확인(`1x1` conv, 가중치와 편향 0 초기화).
- Plücker, AdaLN-Zero, 3D RoPE 분할, Wan-VAE의 `1+T` 구조: 논문으로 확인.

**남음 (확인 불가).**
- HARIVO mapping network 출력의 실제 상관 구조(논문이 측정하지 않음).
- p14 QR 코드의 목적지.
- Wan의 prompt rewriter 세부, 2026년 모델들(Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2)의 사양, Veo 3, Sora, Kling, Seedance, Genie 3의 세부.
- DragNUWA, Tora, Gen-1, Animate Anyone, GameNGen, Genie 2, DIAMOND의 구조 세부.
- p43의 슬라이드에 이어지는 데모 영상의 내용(PDF에는 정지 이미지).
- 퀴즈 범위와 5주 차/오디오-비디오 주차 번호.
- "15초 = 150장" 발언의 원인.

### F. 이전 판본(리뷰 보고서)의 지적 반영

(1) Week5 전사가 Audio-Video가 아니라 GenCeption 발표라는 점을 부록 C에 반영. (2) `112,112² = 1.2569 x 10^10`(증가율 0.92%)로 정정. (3) p38 `uncond/cond`는 CFG 분기가 아니라 교수가 두 입력 텐서에 붙인 주석으로 정정. (4) HARIVO 소속은 p6 이미지로 근거를 확보. (5) p3 하단의 그림(데이터베이스, 서버실, 불타는 돈)은 렌더 이미지로 직접 확인해 서술. (6) 00:00 일정 안내를 부록 C에 반영. (7) 카메라의 "두 방향"(절대/상대)은 전사 "절대적으로"와 슬라이드 p41의 분류로 연결. (8) VLM 캡션의 함정과 prompt rewriter의 연결을 5.5절과 7.3절에 반영. 또한 모든 계산 수치(46.8, 111,600, 30.7, 15.2, 0.430, 0.181, 0.46%, 131,040, 0.16%, Euler)는 이번 판에서 다시 계산했습니다.
