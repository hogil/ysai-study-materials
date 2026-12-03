# 03. Video Models (video models.pdf, 48p / 2026-09-21 강의, Week4 전사)

> 출처 표기: 태그 없음 = 강의/슬라이드 내용. **(일)** = 일반 지식(내가 보충). 계산 예시는 직접 계산한 값이며 (계산)으로 표시한다.
> 전사는 CLOVA 자동 인식이라 오인식이 많다(예: "카리보" = HARIVO, "유니치 모델" = U-Net 모델, "템플롤/템퍼롤 레이어" = temporal layer, "VA" = VAE, "bo3" = Veo 3, "원 모드" = Wan-Move). 문맥으로 교정해서 기술한다.

---

## 0. 한 장 요약

1. 비디오 = 이미지 + 시간 축이라 **연산량과 데이터가 폭증**한다. 그래서 처음에는 "이미지 모델을 부풀려서(inflate) 비디오로" 가는 길을 택했다 (Frozen T2I + temporal layer 학습).
2. 이 방식의 한계 3가지: (1) frame별 2D VAE는 시간 중복을 압축하지 못함, (2) factorized attention은 대각선(시간+공간 동시 이동)을 못 따라감, (3) 얼린 이미지 prior가 움직임 크기를 제한.
3. 그래서 **video-native 설계**로 이동: 4개 축 = **Latent(3D causal VAE) / Architecture(patchify + full 3D attention DiT) / Conditioning(cross-attention vs in-context) / Data(VLM recaption + 필터링)**.
4. 생성 제어는 **"무엇을(content, appearance, structure, viewpoint, motion, dynamics) x 언제(한 번 / frame별 open loop / frame별 closed loop)"** 2차원 표로 정리한다.
5. closed loop(액션이 모델이 말한 뒤에 도착) = 월드 모델로 가는 다리. 이 덱은 거기까지 열어두고 끝난다.

---

## 1. 이미지 생성 vs 비디오 생성 (p3, 7)

### 1.1 핵심 개념
- 이미지: 가로 x 세로 x RGB 3. 해상도가 커져도 이미 연산/데이터가 많이 필요하다.
- 비디오: 여기에 **시간 축**이 추가. 교수 설명: "30fps 비디오라면 1초면 이미지 30장" (00:00–01:23). 그래서 계산도 데이터도 크게 늘고, "작은 연구실에서는 하기 어렵고 큰 기업만 비디오 모델을 연구할 수 있다".
- 이것이 "이걸 어떻게 효율적으로 하지"라는 **비디오 모델의 출발점**.

> 전사 주의: 교수가 "15초면 이미지 150장"이라고 말한 것으로 인식되는데 30fps x 15s = 450장이다. 전사 오류인지 구두 실수인지 **확인 불가**. 아래 표는 직접 계산.

### 1.2 구체 수치 (계산)
| 항목 | 값 |
|---|---|
| 이미지 1장, 1280x720x3 | 2,764,800 값 |
| 30fps, 1초 | 30장 = 82,944,000 값 |
| 30fps, 15초 | 450장 = 1,244,160,000 값 (약 1.24 G) |
| 30fps, 1분 | 1,800장 |

### 1.3 왜 이미지 모델에서 출발했나
- T2I 모델이 이미 잘 발전(Stable Diffusion 등)했고, "비디오는 이미지의 연속이니 이미지 모델을 불려서 쓰자"는 발상.
- 비디오 학습 데이터는 비싸다: Meta는 Instagram, Google은 YouTube 같은 소스가 있지만 학교는 접근 불가. 남이 모아둔 공개 데이터와 기존 backbone만으로 해야 함 (p4 "Public dataset / backbones").
- 슬라이드 p3 하단 그림: 데이터베이스 + 서버실 + 불타는 돈 = 데이터/계산/비용 폭증을 상징.

---

## 2. Inflating text-to-image model, HARIVO (p4–14)

슬라이드 p4: "Frozen T2I model / Train temporal layers / Public dataset / backbones". HARIVO (ECCV 2024; 연세대 + Adobe)는 **교수 연구실 논문**이다. 교수: "제가 저희 연구실에서 한 논문을 제일 잘 아니까 그걸 중심으로" (03:51).

### 2.1 전체 구조 (p4, 8)
- 회색 = 원래 T2I 모델(얼음 아이콘 = frozen). 그 층 사이사이에 **temporal layer**(주황색, 불 아이콘 = 학습)를 끼워 넣음.
- 추가 구성요소 4가지: **Mapping network**, **Temporal regularized self-attention loss**(smoothness), **Decoupled contrastive loss**, **Frame-wise token generator**.
- temporal layer 형태: 초기에는 이웃 시간끼리 보게 하는 **시간 축 convolution**, 그 외 **self-attention을 시간 축에 full로** 넣는 등 다양. 교수: "아키텍처는 검색하면 나오는 거라 자세히 다루지 않고 **loss가 중요**하다" (09:42–10:45).

### 2.2 Mapping network (p9)
**문제**: 생성 모델은 랜덤 노이즈에서 시작한다.
- 이미지 모델은 "입력 노이즈가 비슷하면 결과도 비슷하다"(locally continuous 가정). 이웃 프레임은 비슷해야 하니 이미지 모델 입장에서는 **이웃 프레임의 입력 노이즈가 비슷해야** 자연스럽다.
- 그런데 비디오 모델의 입력은 비디오 크기의 **독립 랜덤 노이즈**라 이웃 프레임의 노이즈가 **전혀 상관없다**.
- 이 갭을 메우는 것이 **Mapping network** = 이미지 모델이 받기 좋은 형태로 노이즈를 변환해 주는 앞단 네트워크 (슬라이드 기호 l_θ^M).
- 어원: GAN 시절 z를 바로 쓰지 않고 mapping network로 다른 벡터를 만들어 생성하면 더 잘 되던 흐름에서 이름을 가져옴. 교수는 "저희는 이걸 제일 중요하게 생각했다" (05:36).
- 슬라이드 문장: "Video models deal with similar but different latents from image models."
- 왜: 이미지 모델 prior는 얼려 두었으므로(입력 분포 가정 고정) 입력 쪽을 바꿔서 맞춘다.

### 2.3 Training: 2개의 주 loss (p10)
1. 일반 diffusion **denoising loss**.
2. **Regularization loss**: 비디오 모델 출력이 이미지 모델 출력과 너무 멀어지지 않게.

수식 (슬라이드 p10):
L_reg = λ_t || f_{l_θ^M, θ, φ}(x_t, t, c) − f_{l_θ^M, φ}(x_t, t, c) ||²₂
- φ = 얼린 이미지 모델 파라미터, θ = temporal layer 파라미터, l_θ^M = mapping network.
- 첫 항 = θ와 φ를 모두 쓴 비디오 모델 출력, 둘째 항 = θ를 빼고 φ만 쓴(주황 부분을 통과하지 않은) 이미지 모델 출력. 둘의 차이를 줄임.
- 교수 해석: "비디오 모델이 이미지 모델의 좋은 능력을 잘 가져다 쓰고 싶으니까 **멀리 가지 마세요**라는 제약" → 그래서 regularization loss (11:45).

### 2.4 Smoothness loss: Temporal regularized self-attention loss (p11)
- 목표: 이웃 프레임은 비슷해야 함(토끼가 다음 프레임에 쥐로 바뀌면 안 됨).
- 이미지 모델이 얼려 있으니 모델 내부 feature, 더 좋은 변형으로 **self-attention map**이 이웃 프레임끼리 비슷해야 한다고 건다.
- 수식: L_TRS = Σ_{i=1..N} Σ_{j=2..F} λ_i | A_i^(j) − A_i^(j−1) |
  - i = 레이어 번호, j = 프레임 번호(2번부터 F까지), A = self-attention map(히트맵: 밝을수록 가중치 높음). 교수는 "i는 제 기억에 레이어 번호"라고 말함 (12:38).
- 교수 관점: 사람이 아는 사전 지식(prior)을 loss에 주입한 것 (14:03). 슬라이드 p15에서도 HARIVO를 "additional inductive biases that we know about videos"로 요약.

### 2.5 Contrastive loss (p12)
- 가정: 한 비디오의 프레임들은 같은 semantics (사자 영상이면 사자가 계속 등장). 따라서 **같은 비디오의 무작위 두 프레임의 중간 feature는 유사**, **다른 비디오의 feature는 비유사**해야 함.
- 구현: 중간 feature h → projection layer g_θ → z. positive = 같은 비디오의 다른 프레임(maximize similarity), negative = 다른 비디오(minimize similarity). 다른 비디오 feature는 매번 샘플링하면 비싸므로 **이전 학습 iteration에서 뽑아 저장해 둔 feature**를 사용 (15:43–17:06).
- 형태: softmax 기반 = classification과 같은 문제. 교수 설명(17:06–19:59): 고양이 crop 2장, 강아지 crop 2장이 있으면 "고양이끼리 유사도가 높고 강아지와는 낮아야" → softmax + cross-entropy로 positive 쌍만 커지고 나머지는 작아지게.
- 교수 발언: "컨트라스티브라고 하면 대부분 이런 방식을 떠올린다. 엄밀하게는 다른 방식(hard negative 등)도 있지만 **제일 흔하고 요즘 제일 잘 된다고 알려진 방법은 이거라서 기억해 두시면 좋겠다**" + CLIP 학습, self-supervised learning과 연결 (18:46–19:59).
- 이름이 "Decoupled contrastive loss"인 이유는 슬라이드/전사에서 설명 없음 → **확인 불가**. (일) DCL(Decoupled Contrastive Learning)은 InfoNCE 분모에서 positive 항을 제거한 변형으로 알려져 있다.

#### 수치 예시 (계산): InfoNCE
anchor와의 logit이 positive 2.0, negative 3개가 0.5, 0.2, 0.1이라 하자.
- 분모: e^2.0 + e^0.5 + e^0.2 + e^0.1 = 7.389 + 1.649 + 1.221 + 1.105 = 11.364
- p(positive) = 7.389 / 11.364 = 0.650, loss = −ln 0.650 = 0.430
- positive가 3.0으로 올라가면: 20.086/(20.086+3.975)=0.835, loss=0.180. positive를 당기고 negative를 밀수록 loss가 감소. (일: 일반 InfoNCE 식; HARIVO 구체 식은 슬라이드에 없음)

### 2.6 Frame-wise text tokens (p13)
- 문제: 이미지 모델은 같은 condition을 받으면 같은 출력을 내려 한다. 그런데 비디오의 이웃 프레임은 조금씩 달라야 한다(다리가 엇갈림 등).
- 해법: 텍스트 → tokenizer → embedding lookup (M x D) → 작은 네트워크 t_θ(·)가 **프레임마다 다른 추가 토큰 (F x K x D)**을 만들어 텍스트 토큰에 붙여 cross-attention에 입력. 슬라이드: "Each frame should be free from a video description".
- 교수: 문장 단어 수(예: 4)를 M으로 두고 프레임마다 다른 K개를 덧붙여 "프레임마다 condition을 조금씩 바꿔주세요"를 기대하며 학습 (21:03).
- **Ablation**(21:52): 모듈을 빼면 이웃 프레임이 매우 비슷하고 움직임이 작음(사람이 **미끄러지듯** 걸음). 넣으면 이웃 프레임 사이 움직임이 커지고 다리가 엇갈림. 프레임 간 차이가 있어도 여전히 부드러움.

### 2.7 데이터와 결과 (p4)
- 공개 데이터셋만으로 학습. 교수: 원본 영상에 Shutterstock 같은 **워터마크**가 많아서 "다들 이런 걸 안 만들려고 난리, 저희는 반대로 public dataset만으로 했다는 증명으로 이런 게 들어 있다" (22:53–23:46).
- 데모: 곰, 말, 우주비행사, 해파리 풍선 등. 당시 기준 잘 만든 것이지만 지금 기준 화질은 낮음 ("찌글찌글", 25:24).

---

## 3. Inflation 계열 논문들 (p15)

| 논문 | 연도 | 핵심 아이디어 (슬라이드 원문 기반) |
|---|---|---|
| Video Diffusion Models (Ho et al.) | 2022 | 3D U-Net, factorized space-time attention; joint image + video training |
| Imagen Video, Make-A-Video | 2022 | cascades of spatial and temporal super-resolution stages |
| Align your Latents (Blattmann et al.) | 2023 | freeze the image LDM, train only the inserted temporal layers |
| Stable Video Diffusion | 2023 | 기여는 architecture가 아니라 data curation |
| AnimateDiff (Guo et al.) | 2024 | 하나의 motion module을 personalized checkpoint들에 이식 가능 |
| HARIVO | 2024 | 비디오에 대해 우리가 아는 추가 inductive bias |

교수 구두 설명(23:46–25:24):
- 3D U-Net을 그냥 쓰면 계산/데이터가 막대. 그래서 **공간(가로세로)과 시간 축을 나눠(factorize) 레이어를 설계**하고, 학습 때 **이미지만 / 비디오만 섞어서** 학습했더니 되더라(VDM).
- SVD는 "비디오 생성이 꽤 잘 되네"라고 인식된 논문. 이후 **"데이터를 잘 모아야 한다"**가 중요해짐. 이름이 Stable Diffusion과 닿아서 이름 덕인지 실력 덕인지는 "아무도 모른다"고 농담.

---

## 4. Inflation의 한계 3가지 (p16)

슬라이드: **per-frame 2D VAE never compresses temporal redundancy / Factorized attention cannot follow a diagonal / Frozen image prior caps motion magnitude**. 그림: factorized space-time vs full 3D attention (행 = 시간, 열 = 공간 위치).

### 4.1 한계 1: per-frame 2D VAE (25:24–28:11)
- 배경(Latent Diffusion): 1024x1024 픽셀 그대로 diffusion을 하면 계산/데이터가 막대 → VAE 인코더로 해상도를 줄이고, 작은 latent에서 diffusion 학습/생성 후 디코더로 복원. (단순 AE가 아니라 **variational** AE)
- 문제: 뒤쪽 U-Net을 3D로 바꿔도 **VAE는 프레임 한 장씩** 태워야 한다 → 시간 방향 중복(이웃 프레임 유사)을 압축하지 못함 → 비효율.

### 4.2 한계 2: factorized attention (28:11–30:13)
- 공간 attention과 시간 attention을 **따로** 하면 한 점이 시간과 공간에서 **동시에 이동한 위치**와의 관계를 못 본다.
- 교수 칠판 예: 사람이 다음 프레임에서 조금 이동. 다음 프레임의 머리(Q)는 이전 프레임의 **다른 위치에 있던 머리**와 연관되는데, 시간축만 보면 같은 위치만, 공간만 보면 같은 시각만 보므로 연결 방법이 없음. = 슬라이드의 "cannot follow a diagonal".
- 비용(슬라이드): factorized O(T S² + S T²) vs full 3D O((TS)²). (T = 프레임 수, S = 프레임당 공간 위치 수)

#### 수치 예시 (계산): attention 비용 비교
S = 3,600(프레임당 토큰, 60x60), T = 31 → TS = 111,600.
- full 3D: (TS)² = 111,600² ≈ 1.2455 x 10^10 쌍
- factorized: T S² + S T² = 31 x 12,960,000 + 3,600 x 961 ≈ 4.05 x 10^8 쌍
- 비율 약 30.7배. full이 약 31배 비싸다. 그럼에도 full을 택하게 된 이유는 5.2절.
- 왜 factorized는 싼가: 공간 attention은 프레임별 S² x T번, 시간 attention은 위치별 T² x S번만 계산하므로 곱이 아닌 합이 된다 (일).

### 4.3 한계 3: frozen image prior (29:08–30:13)
- 이미지 모델이 고정되어 있어서 시간 축을 아무리 바꿔도 **작은 움직임밖에** 못 만든다. 교수: 큰 걷는 움직임 예시는 "눈 빠지게 찾아서" 얻은 것이고 나머지는 "조금 돌아가기" 정도.
- 이 시점에서 "본격 비디오 모델을 만들 필요를 사람들이 느꼈다" → 4개 축(5장).

---

## 5. Video-native 설계: 4개의 축 (p17–22)

슬라이드 p17: Part 1 Foundations = 1.1 Diffusion → flow matching (지난 시간에 다룸) / 1.2 inflation era: video as image + motion / 1.3 video-native design. p18: "Latent / Architecture / Conditioning / Data" 체크리스트는 **CogVideoX (ICLR 2025), HunyuanVideo (2024), LTX-Video (2024), Wan 2.1 (2025)**에서 정리한 것. 교수 말: 지금 설명하는 테크닉은 Video Diffusion, Video LDM, CogVideoX 등에서 가져온 것 (44:00–45:13).

### 5.1 Axis 1: The Latent, "토큰 하나가 무엇을 나타내는가" (p19)

**용어 정리(교수, 31:10–34:02)**: "latent"는 맥락에 따라 3가지로 쓰인다. (a) 생성 모델이 샘플링을 시작하는 랜덤 노이즈 위치(z_T), (b) diffusion 중간 단계의 denoise 중인 버전(z_t, x_t), (c) **VAE의 압축된 중간 표현**. 이 슬라이드의 latent는 (c) **VAE latent**.

**변화 1: 시간 축 압축**
- 이미지 모델용 VAE를 그대로 쓰면 100프레임 비디오를 VAE에 100번 태워야 함. 대신 **시간 축을 묶어 latent로 보내는 VAE**를 학습: 예) 한 번에 4프레임씩 → VAE가 4프레임 사이의 시간 관계를 압축.
- 슬라이드 그림: pixel frames = 1 frame | 4 frames | 4 frames → z1, z2, z3. 문구: "encoder never looks forward in time → streaming encode / decode is possible", **"typical: 8x spatial, 4x temporal, 16 latent channels (LTX-Video pushes to ~1:192 overall)"**.
- 슬라이드 하단 요약: **Compression → less token budget**, **Split frames → streaming (Part 3)**.

**변화 2: 첫 프레임은 1프레임만 (구현 디테일)**
- 첫 latent에는 4프레임이 아니라 **1프레임**만 넣는다. 이유(34:02–35:48): 비디오 생성 때 **첫 프레임을 이미지로 condition**하고 나머지를 생성하는 경우가 많은데, VAE가 4프레임만 받을 수 있으면 condition으로도 4프레임이 있어야 시작 가능. 1프레임만 넣을 수 있게 해서 이를 방지. 나머지 묶음은 4, 8, 16프레임 등 논문/아키텍처마다 다름.
- 슬라이드 p28도 같은 말: "Cheap to add: the causal 3D VAE already encodes one image".
- 이것이 "**causal**" 3D VAE: 인코더가 미래 프레임을 보지 않음(슬라이드 문구).

**왜 100프레임을 한 번에 압축하지 않나**: 교수는 "압축 관점에서는 100프레임을 한 번에 하는 게 제일 좋다"고 인정하면서도 4/8프레임씩 나눠 인코딩하는 이유로 **스트리밍(긴 비디오를 10초씩 이어서 생성)**을 든다 (35:48–36:32). 월드 모델에서 다시 다룬다고 예고("떡밥").

#### 수치 예시 (계산): 3D VAE 압축과 토큰 수
5초, 24fps → 121프레임(=1+4x30), 해상도 1280x720, 8x 공간, 4x 시간, 16 채널(위 "typical").
- 시간: latent 프레임 = 1 + (121−1)/4 = **31**
- 공간: 720/8 = 90, 1280/8 = 160 → latent 31 x 90 x 160 x 16 ch = **7,142,400 값**
- 픽셀: 121 x 720 x 1280 x 3 = 334,540,800 값
- 값 개수 압축비 = 334,540,800 / 7,142,400 ≈ **46.8배** (= 8x8x4 x 3/16 = 48에서 첫 프레임 1프레임 때문에 소폭 감소)
- 비교: **per-frame 2D VAE**(시간 압축 없음)면 latent 프레임 121개 → 3.9배 많음.
- Patchify 2x2 (일: DiT 계열 통상값)면 프레임당 45 x 80 = 3,600 토큰 → 총 3,600 x 31 = **111,600 토큰**. 슬라이드 p20의 "N ≈ 10^5 tokens (5 s, 720p)"와 일치.
- 2D VAE였다면 3,600 x 121 = 435,600 토큰, full attention 비용은 (121/31)² ≈ **15.2배**. = 시간 압축이 attention 비용에 제곱으로 효과.

### 5.2 Axis 2: The Architecture, "누가 누구를 얼마의 비용으로 보는가" (p20)

슬라이드: **"Patchify, then N blocks: AdaLN for t, joint or cross attention for text" / "Full 3D attention by default, not because it is cheap, Flash attention"**. 그림: noisy latent → patchify → tokens (N ≈ 10^5, 5 s, 720p) → x N blocks [full 3D self-attention / text attention (joint / cross) / MLP] ← AdaLN from t → unpatchify → **velocity**. 참조: DiT (Peebles & Xie, ICCV 2023), MMDiT (Esser et al., ICML 2024), HunyuanVideo, Wan 2.1.

**단계별 메커니즘 (교수 설명 37:41–39:52)**
1. 노이즈 latent를 Transformer에 넣으려면 **토큰**으로 만든다 = **patchify**. 가로세로를 예를 들어 3x3으로 쪼개면 프레임당 9개 토큰. **시간 축으로도** 쪼갤 수 있다.
2. 토큰 전체를 Transformer N블록에 통과시켜 denoising용 출력(토큰)을 얻는다.
3. 출력 토큰을 patchify의 역순으로 합친다 = **unpatchify** → 지난 시간 flow matching에서 배운 **velocity**를 만든다. 이 velocity로 생성(ODE 적분).
4. 핵심: **3D attention을 full로** 한다. 이전(inflation)에는 공간 방향과 시간 방향 attention을 **factorize**했는데 이제 full attention이 가능해졌다 = "되게 큰 변화".
5. 가능해진 이유(교수): patchify를 잘 하는 법, 그리고 **self-attention 효율 구현(예: Flash Attention)**이 나왔기 때문. 슬라이드 문구: "not because it is cheap" = full attention이 싸서가 아니라 구현이 효율화되어 감당 가능해서 기본값이 된 것.
6. AdaLN은 timestep t를 normalization의 scale/shift로 주입 (슬라이드 "AdaLN from t"). (일: scale/shift 상세는 DiT 논문 내용, 강의에 설명 없음)

#### 수치 예시 (계산): flow matching 한 스텝
(일: 관례 x_t = (1−t) x0 + t ε, 목표 속도 v = ε − x0; 실제 부호/t 방향은 02장 flow matching 자료 기준을 따를 것.)
- 스칼라 한 값: x0 = 2, ε = −1, t = 0.5 → x_t = 0.5, v = −3.
- 모델이 v를 정확히 예측하면 t=0.5 → 0으로 Euler 1스텝: x = x_t − 0.5 x v = 0.5 + 1.5 = 2.0 = x0. 직선 경로이므로 1스텝에도 정확(이상적일 때).
- 4스텝(t=1→0, Δ=0.25)이면 모델 호출 4번. 비디오에서는 매 호출이 위 111,600 토큰 full attention이므로 스텝 수가 곧 비용.

### 5.3 Axis 3: Conditioning (p21)

슬라이드 두 방식:
| | cross-attention | in-context (token concatenation) |
|---|---|---|
| 구조 | 별도 cross-attention layer에서 video token(query)이 text token(key/value)을 봄 | **하나의 sequence**에 text, image, video, action 토큰을 이어 붙이고 self-attention |
| 슬라이드 설명 | "one fixed slot per modality, decided at design time" | "add a modality by appending tokens, including ones you did not plan for" |
| 사례 | Wan 2.1 (텍스트에 cross-attention) | HunyuanVideo (dual → single stream), MMDiT, NVIDIA Cosmos 3 (2026) |

- 교수(39:52–41:11): "어느 쪽이 더 낫다고 **정착되지 않은** 접근". 이미지 모델에서 쓰던 cross-attention을 유지한 비디오 모델도 있고, LLM처럼 질문 토큰/답변 토큰/RAG 토큰을 **전부 토큰으로 늘어놓듯** 비디오 모델도 텍스트 프롬프트 토큰 + 이미지 토큰 + 생성할 중간 latent 프레임을 한 sequence에 넣는다. 이를 **in-context 방식 / token concatenation**이라 부르며 "**이 개념을 잘 알아두셨으면 좋겠다**".
- 왜 in-context가 확장성이 좋은가: 새로운 modality(예: action)를 **토큰을 덧붙이는 것만으로** 추가. cross-attention은 modality마다 고정 슬롯을 설계 때 정해야 함 (슬라이드).

#### 수치 예시 (계산): 두 방식의 비용
영상 토큰 111,600, 텍스트 토큰 512 (일: 가정값).
- cross-attention: 111,600 x 512 ≈ 5.7 x 10^7 쌍 (full self-attention 1.2455x10^10의 약 0.46%)
- in-context: 시퀀스 길이 112,112 → 112,112² ≈ 1.2571 x 10^10, full self-attention 대비 약 0.93% 증가. 텍스트 토큰이 영상 토큰에 비해 매우 적어서 비용 차이는 작고, 선택 기준은 비용이 아니라 **유연성**.

### 5.4 Axis 4: Data (p22)

슬라이드 3줄: **"Recaption with a VLM: the model learns the caption distribution, not English" / "Filter motion, aesthetics, overlays: under-filtering shows up as static, watermarked video" / "Most of the open-closed gap lives here"**. 파이프라인 그림: raw video → shot detection → motion + aesthetics → logo/text removal → VLM recaption → training set. 문구: "the surviving fraction is model-specific and rarely published. the stages are not optional." (SVD curation stages, HunyuanVideo, Movie Gen).

교수 설명(41:11–44:00):
- 비디오는 크롤링하면 모이지만 **설명(caption)**은 사람이 다 봐야 해서 비싸다 → **VLM으로 캡션**(비디오를 넣고 "이거 설명해줘"). 함정이 하나 있고 다음 장(Part 2 텍스트)에서 설명: VLM 캡션은 매우 자세해서 사용자의 짧은 프롬프트와 분포가 다름 (6.1절).
- 좋은 데이터가 좋은 결과: 움직임이 부드럽고 진짜 같은 영상, **aesthetic**이 좋은 영상, **shot 전환(transition)/자료 화면**이 없도록 필터링. 앞의 워터마크 예가 under-filtering 사례.
- **Open–closed gap**: 오픈소스 모델은 데이터(또는 최소한 수집 방법)를 공개하는 편이고, 대기업 모델은 데이터/수집 방법을 공개하지 않는다. 교수는 Meta가 모델을 낼 때 제작/데이터 수집 방법을 자세히 써서 좋아한다고 말함 (Movie Gen).
- 일화(43:00–44:00): 메타 비디오 모델 발표 토크에서 "자동차는 잘 만드는데 농구 경기 영상은 못 만든다, 어떻게 보완하나?" 질문에 발표자가 **"농구 경기 데이터셋을 많이 모으면 됩니다"**라고 답함. 교수: "그만큼 중요하다. 데이터에 그만큼 공을 많이 들이셨으면 좋겠다."
- "모델을 굽는다"는 표현 = 학습시킨다(데이터와 계산을 잔뜩 넣어 모델이 나오는 과정이 도자기 굽기와 비슷, 46:50).

---

## 6. Timeline: 오픈 vs 클로즈드 (p23)

슬라이드 타임라인(상단 = closed / API only, 하단 = open weights):
| 연도 | closed / API only | open weights |
|---|---|---|
| 2022 | Imagen Video, Make-A-Video | Video Diffusion Models |
| 2023 | Gen-2 | Video LDM, SVD, AnimateDiff |
| 2024 | Sora | CogVideoX, Mochi, HunyuanVideo, LTX-Video |
| 2025 | Veo 3, Sora 2, Kling, Seedance, Genie 3 | Wan 2.1 / 2.2 |
| 2026 | ? | Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2 |

교수(45:13–45:55): 대기업 모델(Imagen Video, Make-A-Video, Sora, Veo 3 등)은 코드 공개 없이 **API call**로만 쓰게 한다("그런 애들을 저는 좀 미워하는 편"). 그래서 **상응하는 오픈소스 모델**을 같이 적어 두었다. 예) Veo 3를 많이 쓰고 싶은데 토큰 비용이 크면 오픈 모델을 받아서 직접 돌리면 "완전히 같은 품질은 아니어도 근접한 걸 얻을 수 있다".

---

## 7. Part 2: Describing the video, "무엇을 생성할 것인가" (p24–26, 47)

품질이 좋은 것만으로 끝이 아니라 **사용자가 원하는 것을 만들어야** 한다. 모델에게 "딸깍"을 잘 시키는 방법 = condition (45:55).

p24 목차: 2.1 big picture / 2.2 sparse, one-shot conditions: text, image, reference / 2.3 dense structural conditions / 2.4 viewpoint: camera as a first-class condition / 2.5 motion and trajectory / 2.6 interactive.

### 7.1 "What x when" 표 (p25, p47)

교수 설명(46:50–48:09): 가로축 = **어떤 신호를 줄 것인가(what)**, 세로축 = **그 condition을 언제 주는가(when)**. "두 흐름"을 구분하라고 강조(48:09).

| when \ what | content | appearance | structure | viewpoint | motion | dynamics |
|---|---|---|---|---|---|---|
| once, before generation | text | image/reference | | | | |
| per frame, open loop | | | depth, pose, flow | camera (UCPE) | drag, warped noise | |
| per frame, closed loop | | | | | | action |

- 슬라이드 p25: "what the signal specifies" 헤더, p47은 채워진 최종판. p25 우측 주석: "the loop closes here → Parts 3 and 4". p47 주석: **"Part 2 ends here. Part 3 starts here."**
- 한국어 풀이: content = 무엇이 들어 있나, appearance = 어떻게 보이나(교수가 "어떻게 보이는가 번역이 어렵다"고 언급, 48:09), structure = 포즈/구조, viewpoint = 카메라 각도, motion = 움직임, dynamics = 동작(action).
- 교수 정리(1:12:10–1:13:59): 아래 두 줄(once / per frame open loop)은 **생성 전에 모든 걸 주고 한 번에 결과를 만드는 계열**(open loop), 맨 위 closed loop(action)는 **한 프레임 나올 때마다 유저가 다시 입력**.

### 7.2 Text (p27)
- 슬라이드: "Every model ships a rewriter; it was trained on long VLM captions. / You are not instructing it, **you are searching for the caption your training video was labelled with.** → camera, lighting, motion as the captions". 참조: HunyuanVideo, Wan 2.1 (둘 다 rewriter를 weight와 함께 공개).
- 메커니즘 (48:09–51:49):
  1. 학습 때: 비디오 → VLM → **매우 자세한 캡션**(진저 태비 고양이, 햇살 조명, 카메라 등) → 이 캡션으로 비디오 모델 학습.
  2. 추론 때: 사용자는 "고양이가 소파에 있어요" 같은 **짧은 텍스트**. 모델은 "이런 건 본 적도 없다".
  3. 그래서 **Prompt rewriter**(파란색 단계)가 짧은 입력을 학습 때 쓰인 형태의 상세 캡션으로 확장. 대부분 모델이 rewriter를 함께 공개.
  4. 교수 해석: rewriter는 "사용자 프롬프트로부터 **학습 때 쓰였을 법한 프롬프트를 찾아가는** 역할 (엄밀한 표현은 아니지만)" (51:17). 사용자가 일일이 자세히 쓰지 않아도 되게 해 주는 편의 요소.
- 왜: 학습 분포(긴 VLM 캡션)와 추론 분포(짧은 사용자 문장)의 불일치 해소. 슬라이드 요지: "model learns the caption distribution, not English" (Axis 4와 연결).

### 7.3 Image: 첫 프레임 / 첫+끝 프레임 (p28, p29)
- 슬라이드: **First frame → generation becomes prediction / First and last frame → interpolation / Cheap to add: the causal 3D VAE already encodes one image**. 참조: SVD, CogVideoX-I2V, Wan 2.1 I2V.
- 설명(51:49–55:08): 텍스트만으로는 가능한 장면이 무궁무진(검은 파이프, 경사면의 모양 등). **첫 프레임을 condition으로** 주면 "첫 프레임에서 일어나는 일을 텍스트가 묘사했다"는 가정 하에 **미래를 예측**하는 형태로 task가 바뀐다. "여전히 생성 모델"이다. **첫+끝 프레임**이면 **interpolation**. 첫/끝 프레임은 어떤 비디오에서든 그냥 뜯어내면 되므로 **학습 데이터 준비가 저렴**.
- 도식(교수 판서): T2V = 모든 프레임 생성 / I2V = 파란 첫 프레임은 사용자 제공, 나머지 생성 / FLF = 첫+끝 주고 가운데 생성.
- p29 실험: 텍스트 "A ball comes out of a black pipe and climbs a ramp." **t2v**는 GT와 전혀 다른 장면(파이프/경사면이 무작위), **i2v**는 GT와 유사한 장면. 교수: 첫 프레임 사용/비사용은 **용도·의도의 차이**가 있다 (53:56). t2v 결과가 GT와 다른 건 test prompt를 학습에 쓰지 않았고 기대한 장면이 텍스트만으로 결정되지 않기 때문.

---

## 8. Dense 구조 조건과 Temporal condition (p31–39)

### 8.1 Temporal condition 문제 (p31)
- 슬라이드: first frame + text prompt ("Two elephants in the jungle") → Video Diffusion Model. 문제: **Temporal specification?** 예) "a bear quickly turns its head": **(1) "quickly"는 얼마나 빠른가? (2) 정확한 궤적은? (3) 가속해야 하나?**
- 교수(55:08–56:19): 텍스트/첫 프레임으로는 움직임의 속도, 방향(왼쪽/오른쪽), 가감속을 지정할 수 없다. 그래서 지금까지 본 **sparse(한 번만 줌)**와 달리 **dense(빽빽하게 줌)** condition이 필요. "Temporal condition을 줄 수가 없다"가 문제 제기.

### 8.2 Structure: ControlNet을 시간으로 (p32)
- 슬라이드: "ControlNet, moved into time". 그림: 첫 이미지(사람) + skeleton 시퀀스 → 생성 비디오. **control signal(pose, depth, flow)**를 **frame-by-frame**으로 맞춤: "the motion is transferred, not invented". 참조: ControlNet (ICCV 2023), Gen-1 (Structure and Content-Guided Video Synthesis), Animate Anyone (CVPR 2024).
- 교수(56:19–57:39): 이미지 계열 ControlNet이 이미 자세를 반영하므로 **같은 방식을 비디오에** 적용. skeleton은 모든 프레임에 대해 줌. 이를 "dense condition"이라 부른다. 다만 생성 **전에** 한 번 준 것이므로 "여전히 sparse라고 할 수도 있지만 **모든 프레임에서 줬다는 점에서 dense**"라고 교수가 정의. 나중에 월드 모델에서는 "미리 다 줬냐 vs 한 번씩 줬냐"를 구분해서 설명하겠다고 예고.

### 8.3 Trajectory (p33–39): 두 가지 질문
교수가 던진 설계 질문 2개: **(1) How to encode? (2) How to inject?** (p33: "Let's use trajectories"). 데모(p34): motion-prompting.github.io, wan-move.github.io (곰이 궤적을 따라 움직임, 사람 손을 드래그하면 복싱 자세를 따라 함).

> 교수 경고(58:34): 데모에서 마우스와 결과가 동시에 일어나는 것처럼 보이지만 **마우스를 미리 다 준 뒤 모델을 돌린 결과를 마우스 포인트와 함께 그렸을 뿐**이다. "여기 속으시면 안 돼요." (open loop 강조, 시험 포인트로 매우 적합)

#### 8.3.1 Motion Prompting (CVPR 2025 Oral) (p35–36)
- **Encode** (p35): Track P ∈ R^{N x T x 2} (N = point trajectory 수, T = 프레임 수, 2 = 2D 좌표). 각 track마다 **C차원 고유 embedding 벡터**(노랑, 빨강, 파랑 ...)를 준비해 그 track이 지나는 (t, x, y) 위치에 **똑같은 벡터를 시공간에 붙여 놓는다**(빈 곳은 0). 결과 = **Track condition c ∈ R^{T x H x W x C}** (rasterized conditioning signal).
- **Inject** (p36): **ControlNet**. 원래 T2V 모델(원본 branch)을 복사한 **conditioning branch**에 track condition을 입력하고, 그 중간 출력이 원래 branch에 영향(zero convolution으로 연결, 슬라이드 그림의 zero conv)을 주도록 연결.
- 왜 ControlNet이 맞나(교수, 1:02:12): 원본 비디오의 (T, H, W) 크기와 track condition의 (T, H, W) 크기가 **똑같이 생겼기** 때문에 아키텍처를 복사해서 같은 형태 입력을 받을 수 있다.
- 단점(교수, 1:04:06): 아키텍처가 **두 배**라 파라미터/메모리/계산도 두 배.

#### 8.3.2 Wan-Move (NeurIPS 2025) (p37–39)
- **Encode** (p37): **첫 프레임 feature를 복제(duplicate)**. VAE를 거친 **첫 프레임 latent feature**를 각 track이 이동할 이후 프레임의 **같은 궤적 위치에 덮어쓰기(Latent feature replication / trajectory transfer)**. 슬라이드 그림 라벨: H/f_s, W/f_s, 1+T/f_t (f_s = 공간 stride, f_t = 시간 stride) = latent 격자.
- **Inject** (p38): **concat**. 만들어진 condition feature를 noisy feature와 **channel concat**해서 DiT에 입력. "i.e., no aux model" = 보조 모델(ControlNet branch)이 없음. 슬라이드 그림에 **uncond / cond** 표시가 있어 CFG(classifier-free guidance)용 branch 구분으로 보임(해석 추정; 전사에서 설명 없음).
- **Training** (p39): **Fine-tune DiT blocks** (사전학습된 비디오 모델을 파인튜닝, 교수: "프리트레인드 비디오 모델을 가져다가 그냥 파인튜닝", 1:05:10).
- 교수 비교(1:03:28–1:05:10): Motion Prompting과 달리 **track마다 고유 embedding을 따로 준비할 필요가 없고**(= first frame feature vs track embedding, p37 슬라이드 하단 비교) 대신 첫 프레임 feature를 그대로 사용. ControlNet은 두 배 크기라 메모리/계산이 많은 반면 Wan-Move는 **concat해서 한 모델로 태우므로 더 작고 계산이 적다**. "제 생각엔 이게 조금 더 낫다고 생각하지만" 아직 다양한 방법이 시도 중이니 목표에 맞게 골라 쓰라고 함.

#### 수치 예시 (계산): Wan-Move의 latent 격자와 Motion Prompting 조건 크기
(일: 아래 해상도/프레임은 가정값. 슬라이드의 f_s, f_t 기호만 사용.) f_s = 8, f_t = 4, 81프레임, 480x832.
- latent 격자: 시간 1 + 80/4 = **21**, 공간 480/8 = 60, 832/8 = 104 → 21 x 60 x 104.
- 한 track이 매 latent 프레임마다 지나는 위치 1곳 = **21개 위치**에 첫 프레임 feature 벡터(C=16차원, 가정)를 덮어씀. track이 N=10개면 최대 210개 위치만 채워지고 나머지(21x60x104=131,040 중 약 0.16%)는 비어 있음 → **sparse한 trajectory를 dense한 tensor로 표현**.
- Motion Prompting의 c ∈ R^{T x H x W x C}도 동일 구조지만 **track별 고유 embedding**을 채운다는 점이 다름.

---

## 9. Viewpoint(카메라) 조건 (p41)

- 슬라이드: Viewpoint (camera). 참조: **MotionCtrl (SIGGRAPH 2024), CameraCtrl (ICLR 2025), geometry-proxy line: ReCamMaster, TrajectoryCrafter (2025), Unified Camera Positional Encoding for Controlled Video Generation (CVPR 2026)**.
- 슬라이드 그림: 카메라 포즈가 달라지는 고양이 영상 + 카메라 인코딩 비교: **(a) Direct Parameterization (T^wc ∈ SE(3), 초점거리/왜곡 등), (b) Plücker Encoding, (c) PRoPE, (d) Relative Ray Encoding (Ours)**. 분류: **Absolute Camera Encoding** (a, b) vs **Relative Camera Encoding** (c, d), "Better generalization → Towards general camera model".
- 교수 설명(1:05:25–1:07:37): 카메라가 위로 움직이는 condition을 주면 비디오가 올라가며 생성, 뒤로 멀어지는 카메라를 주면 고양이가 점점 작아짐. 자세히는 설명 안 함(복잡). **가장 최근이고 지금까지 제일 좋은 것은 Unified Camera Positional Encoding(UCPE)**. 3D 사전 지식이 필요("3D 다루는 다른 수업을 들었다면 수월"). 두 가지 큰 방향이 있다고 했으나 전사가 중단되어 **상세 분류는 확인 불가** (슬라이드의 absolute vs relative encoding으로 추정).
- 3D+motion 동시 고려 계열: 입력 비디오에서 **optical flow 등으로 뽑은 움직임을 카메라로부터의 depth와 함께 project해 옮기는** 접근 ("이런 게 있다" 수준, 1:06:47–1:07:37; p41 geometry-proxy line의 ReCamMaster, TrajectoryCrafter가 대응하는 것으로 추정).

---

## 10. Motion 조건과 그 밖의 조건 (p43–44)

- **Motion (p43)**: 입력 이미지 위를 **드래그**해서 움직임 지정. 참조: DragNUWA (2023), Tora (2024), **Go-with-the-Flow** (Motion-Controllable Video Diffusion Models Using Real-Time Warped Noise, CVPR 2025), Generative Video Motion Editing with 3D Point Tracks (CVPR 2026). 슬라이드 p47 표에는 "drag, warped noise"로 motion 열에 배치. Go-with-the-Flow의 warped noise 세부는 전사/슬라이드에 설명 없음 → **확인 불가** (일: 초기 noise를 optical flow로 warp해서 움직임을 주는 방식).
- **p44 세 카드**:
  - **Audio**: "generated with the video, not dubbed on afterwards — Veo 3 (native audio)". 교수: audio는 효과음 등을 포함하는 표현이고 speech는 사람이 말한 것으로 한정(논문마다 문맥이 다름).
  - **Speech**: "lip-synced video driven by an audio track" (립싱크).
  - **Multi-shot**: "storyboards as structured conditions". 교수 예: 터널에 들어가기 전 샷 / 터널 안 샷 / 터널을 나온 샷으로 **샷 단위 설명**을 나눠 줌(웹툰/드라마의 스토리보드). 오디오 계열은 이후 audio-video 모델 쪽에서 다룬다고 예고.

---

## 11. Action: open loop vs closed loop (p45–46)

- **p45**: 사용자 키 입력(방향키 화살표) → model → 연속 프레임 (페인트 롤러 영상). 제목 "Action?" 참조: GameNGen (2024), Genie 2 (2024), DIAMOND (NeurIPS 2024), Cosmos 3 (2026) — **"action as a native modality"**.
- **p46 두 구조**:
  - **Open loop — everything we can say, said in advance**: prompt / pose / camera / reference → model → **all frames at once**.
  - **Closed loop — the condition arrives after the model has spoken**: model → frame t → frame t+1 …, 각 프레임 뒤에 **action a_t ("the user reacts")**가 모델로 되먹임. 슬라이드: "the next condition depends on the frame just produced".
- 교수(1:08:54–1:12:10): 오늘은 **조건을 주는 방식**까지만. 비디오 모델을 **한 프레임씩** 생성하는 것은 **월드 모델** 파트에서 다룸("제가 슬라이드 구성을 약간 잘못했다"). open room(오픈 룸=open loop)은 텍스트, 포즈, 카메라, 이동 방향을 **미리 정해** 한 번에 생성. closed loop는 모델이 프레임을 낸 **뒤**에 유저가 "왼쪽/오른쪽, 발사" 같은 입력을 주고 그것이 다시 모델로 들어가 다음 프레임이 생성되는 **게임 같은** 방식. "**루프가 막혀(closed) 있다**" = 월드 모델로 가는 방향. 이것이 가능하려면 비디오 모델에 **프레임 단위 생성 능력**이 필요 (후속 주제).

---

## 12. 모델/논문별 비교표

### 12.1 Inflation 계열 vs video-native 계열 (축별)
| 축 | Inflation (2022–2024 초) | Video-native (CogVideoX, HunyuanVideo, LTX, Wan) |
|---|---|---|
| Latent | **per-frame 2D VAE** (시간 압축 없음) | **3D causal VAE**, 8x 공간, 4x 시간, 16ch (LTX-Video ~1:192) |
| Architecture | U-Net + 삽입 temporal layer, **factorized** attention O(TS²+ST²) | patchify + **DiT/MMDiT**, **full 3D attention** O((TS)²) + Flash attention |
| Text 주입 | cross-attention | cross-attention (Wan 2.1) 또는 **in-context** (HunyuanVideo, MMDiT) |
| 이미지 prior | **frozen** (움직임 크기 제한) | 비디오 데이터로 직접 학습 |
| Data | 공개 데이터, 워터마크 | **VLM recaption + motion/aesthetic/overlay 필터링** |
| 예시 | VDM, Video LDM, SVD, AnimateDiff, HARIVO | CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1 |

### 12.2 조건 주입 방법 비교
| 방법 | 신호 | 인코딩 | 주입 | 장점/단점 |
|---|---|---|---|---|
| ControlNet식 (Animate Anyone, Gen-1 등) | pose, depth, flow | frame별 control map | 복제 branch + zero conv | 구조 전달 정확(motion is transferred, not invented) / 모델 2배 |
| Motion Prompting | point track | track별 고유 embedding을 (T,H,W)에 래스터화 | ControlNet | 임의 track 가능 / 2배 크기, 메모리/계산 큼 |
| Wan-Move | point track | **첫 프레임 feature**를 궤적 따라 복제 | **channel concat** + DiT fine-tune | 보조 모델 없음, 작고 효율적 (교수 의견) |
| Camera (UCPE 등) | camera pose | absolute(직접 파라미터, Plücker) vs relative(PRoPE, relative ray) | (상세 확인 불가) | relative가 generalization 우수(슬라이드 "Better generalization") |
| Action | 키 입력 | 토큰 modality | closed loop로 되먹임 | 월드 모델로 연결 |

### 12.3 Condition 시점 비교
| | open loop | closed loop |
|---|---|---|
| 조건 도착 시점 | 생성 전에 전부 | 모델이 프레임을 낸 뒤 |
| 생성 단위 | 전체 프레임 한 번에 | 프레임(또는 chunk)별 순차 |
| 예 | text, image, pose, camera, drag | action (GameNGen, Genie 2, DIAMOND, Cosmos 3) |
| 이 덱 내 위치 | Part 2 | Part 2 끝, Part 3(월드 모델) 시작 |

---

## 13. 용어 정리

| 용어 | 뜻 |
|---|---|
| Inflation (inflating) | 사전학습 T2I 모델을 얼리고 temporal layer를 끼워 비디오 모델로 확장하는 방식 (교수: 논문마다 용어가 다르고 본인은 이렇게 표현) |
| Temporal layer | 이웃 프레임을 서로 보게 하는 층 (시간 conv, 시간 self-attention) |
| Mapping network | 독립 랜덤 노이즈를 이미지 모델이 받기 좋은 형태로 바꿔주는 앞단 네트워크 (HARIVO) |
| Regularization loss | 비디오 모델 출력이 얼린 이미지 모델 출력에서 멀어지지 않게 하는 L2 loss |
| Temporal regularized self-attention loss (smoothness) | 이웃 프레임의 self-attention map 차이를 줄이는 loss |
| Contrastive loss | 같은 비디오 프레임 feature는 가깝게, 다른 비디오는 멀게 (softmax/CE 형태, 저장된 feature 사용) |
| Frame-wise text tokens | 프레임마다 다른 추가 텍스트 토큰으로 프레임 간 차이 허용 |
| Factorized (space-time) attention | 공간 attention + 시간 attention을 분리, O(TS²+ST²), 대각선 관계 불가 |
| Full 3D attention | 모든 시공간 토큰이 서로 attention, O((TS)²), Flash attention으로 감당 |
| Latent (3가지 의미) | z_T 노이즈, diffusion 중간 z_t, VAE의 압축 표현 |
| 3D causal VAE | 시간 축까지 압축하고 인코더가 미래 프레임을 보지 않는 VAE (첫 프레임은 1프레임, 이후 4프레임 단위 등) |
| Patchify / unpatchify | latent를 토큰으로 쪼개기 / 출력 토큰을 다시 latent 모양으로 합치기 |
| AdaLN | timestep t를 normalization 파라미터로 주입 |
| In-context / token concatenation | 모든 condition을 토큰으로 이어 붙여 한 sequence에서 self-attention |
| VLM recaption | VLM으로 비디오에 자세한 캡션을 자동 생성 |
| Prompt rewriter | 짧은 사용자 프롬프트를 학습 캡션 분포의 상세 프롬프트로 확장 |
| I2V / T2V / FLF | 첫 프레임 조건 / 텍스트만 / 첫+끝 프레임(interpolation) |
| Sparse vs dense condition | 한 번 주는 조건(text, image) vs 프레임마다 주는 조건(pose, trajectory) |
| Open loop / closed loop | 조건을 생성 전에 다 줌 / 모델 출력 뒤에 유저가 반응해 줌 |
| Shot, storyboard | 한 장면 단위 / 샷 나열 설명 |
| "모델을 굽는다" | 모델을 학습시킨다는 속어 |

---

## 14. 이 덱의 시험 포인트

(전사에서 교수가 "시험에 나온다"고 직접 말한 구간은 **확인 불가**. 아래는 교수가 반복/강조했거나 슬라이드 구조상 핵심인 것.)

1. **inflation의 3요소와 한계 3가지**: Frozen T2I + temporal layer만 학습 + 공개 데이터. 한계 = per-frame 2D VAE / factorized attention의 대각선 불가 / frozen prior의 움직임 제한. (p4, p16) 각 한계가 왜 생기는지 한 문장씩 설명할 것.
2. **HARIVO 4요소**: Mapping network("제일 중요하게 생각", 이웃 프레임 노이즈 불일치 해소), regularization loss(멀리 가지 마), smoothness loss(self-attention map 유사), contrastive loss(같은 비디오 가깝게, 저장된 feature 사용), frame-wise text tokens(프레임마다 다른 condition → 움직임 증가, 빼면 sliding). 수식 L_reg, L_TRS 기호 의미 확인.
3. **Contrastive loss = softmax/cross-entropy 분류 형태**, "기억해 두시면 좋겠다"(CLIP, self-supervised와 연결). InfoNCE 계산(예: logit 2.0 vs 0.5/0.2/0.1 → loss 0.43)을 손으로 풀 수 있게.
4. **4축 체크리스트 (Latent / Architecture / Conditioning / Data)** 와 각 축의 핵심 문장: 3D causal VAE(8x공간, 4x시간, 16ch, 첫 프레임 1프레임인 이유 = I2V condition), patchify→full 3D attention(Flash attention 덕), cross-attention vs in-context("정착되지 않음", 이 개념을 아시면 좋겠다), data(VLM recaption, 필터링, open-closed gap은 data에 있음).
5. **토큰/압축 계산**: latent 프레임 = 1 + (F−1)/4, 토큰 = latent 프레임 x (H/8/p) x (W/8/p). 5초 720p ≈ 111,600 토큰(슬라이드 10^5와 일치). factorized vs full 비용 O(TS²+ST²) vs O((TS)²) 비교 (31배 예시), 시간 압축의 제곱 효과(15.2배).
6. **Prompt rewriter 이유**: 학습은 긴 VLM 캡션, 추론은 짧은 문장 → "학습 때 쓰인 프롬프트를 찾아가는 역할".
7. **What x when 표**: 각 조건의 배치(text/image = once; pose/depth/flow, camera, drag/warped noise = per frame open loop; action = per frame closed loop). **open vs closed loop 구분은 교수가 계속 강조**("속으시면 안 돼요", 궤적 데모는 사전 입력).
8. **Trajectory 조건 비교**: Motion Prompting (track embedding 래스터화 + ControlNet, 2배 모델) vs Wan-Move (첫 프레임 feature 복제 + concat, no aux model, DiT fine-tune). encode / inject 두 질문의 틀로 답할 것.
9. **카메라 인코딩**: absolute (direct, Plücker) vs relative (PRoPE, relative ray / UCPE), 가장 최근 UCPE가 최고라는 교수 평. 상세 메커니즘은 강의 설명 없음 → 시험에서 깊게 나올 가능성 낮다고 추정(교수가 "자세히 설명 안 한다"고 함).
10. **오픈 vs 클로즈드 모델 대응표 (p23)**: Veo 3, Sora 2, Kling 등은 API-only, 오픈은 Wan 2.1/2.2, HunyuanVideo, CogVideoX, LTX-Video 등. SVD의 기여 = data curation.
11. **Video 조건 3종 부가**: Audio(Veo 3, 영상과 함께 생성), Speech(립싱크), Multi-shot(스토리보드).
12. 교수 코멘트 기억: "농구 경기 데이터셋을 많이 모으면 된다" (데이터 중요성), 퀴즈는 다음 주(전사 00:00, 구체 범위 확인 불가).

