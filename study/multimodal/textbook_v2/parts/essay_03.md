# 덱 03 Video Models: 서술형 문제 (v2)

> 표기: 무태그 = 슬라이드/전사(03_video_models.md v2) 내용, (일) = 일반 지식, (계산) = 재계산 수치, (가정) = 설명용 가정. 문항 번호 3-1 ~ 3-6은 원본 체계를 유지하고 3-7, 3-8을 추가했다. 배점은 원본을 유지하되 루브릭을 세분화했다. 수치는 전부 python으로 재계산했다. 교수가 시험 범위/형식을 말한 기록은 전사에 없으므로 문항은 연습용이다.
> 수정 반영: 3-5의 112,112² 값(1.2569e10, 증가율 약 0.92%)과 3-6의 Wan-Move uncond/cond 해석(CFG 분기라는 단정 삭제)을 고쳤다.

---

## 문제 3-1. Inflation 방식과 그 한계 3가지 (12점)
**질문.** 이미지 모델을 비디오로 "부풀리는(inflate)" 접근의 구성과 동기를 설명하고, 한계 세 가지를 각각 원인과 함께 서술하라. 왜 이 한계 때문에 video-native 설계로 이동했는가?

**모범답안.**
1. 동기: 비디오 = 이미지 + 시간 축이라 연산/데이터가 폭증한다(30fps 1초 = 30장; 1280x720x3 한 장 2,764,800 값, 450장 = 1,244,160,000 값). 작은 연구실은 어렵고 T2I가 이미 잘 발전했으므로 이미지 모델을 불려 쓴다. 데이터도 비싸 공개 데이터와 기존 backbone으로 한다.
2. 구성(p4): Frozen T2I + temporal layer만 학습 + 공개 데이터/backbone. 예: Align your Latents(이미지 LDM 고정, temporal layer만 학습), VDM(factorized attention, 이미지+비디오 혼합 학습), AnimateDiff, HARIVO.
3. 한계 1: per-frame 2D VAE는 시간 중복을 압축하지 못한다. 뒤 U-Net을 3D로 바꿔도 VAE는 프레임 한 장씩 태워야 한다.
4. 한계 2: factorized attention은 대각선을 못 따라간다. 공간 attention은 같은 시각만, 시간 attention은 같은 위치만 보므로, 시공간이 동시에 이동한 위치(다음 프레임에서 움직인 머리)와 한 층에서 직접 연결되지 않는다.
5. 한계 3: frozen image prior가 움직임 크기를 제한한다. 이미지 모델이 고정되어 시간 축을 바꿔도 작은 움직임만 가능.
6. 결론: 각 한계는 3D causal VAE(Latent), full 3D attention DiT(Architecture), 비디오 데이터 직접 학습과 데이터 큐레이션(Data)으로 대응된다. 4축 체크리스트 = Latent / Architecture / Conditioning / Data (CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1).

**채점 루브릭.**
- 동기(비용/데이터, 이미지 모델 재활용) 2점, 구성 3요소 2점 (계 4점의 구성: 동기 2 + 구성 2)
- 한계 3가지 각각 "무엇 + 원인" 1.5점씩 = 4.5점 (이름만 쓰면 0.5점)
- video-native 4축으로의 연결 3.5점 (축 이름 1점, 한계와의 대응 2.5점)
**흔한 오답.** (a) "temporal layer를 만들어서 이미지 모델 전체를 다시 학습" - 틀림: 이미지 모델은 frozen. (b) 한계 2를 "attention이 느리다"로만 쓰기 - 비용이 아니라 시공간 동시 이동 관계를 직접 못 본다는 점이 핵심. (c) 한계 3을 "데이터가 적다"로 쓰기 - 원인은 고정된 이미지 prior.

---

## 문제 3-2. HARIVO의 구성요소와 loss (16점)
**질문.** HARIVO의 구성요소(Mapping network, regularization loss, smoothness loss, contrastive loss, frame-wise text tokens)가 각각 무엇을 해결하는지 설명하라. 특히 (a) Mapping network의 필요성, (b) L_reg의 수식과 의미, (c) contrastive loss의 InfoNCE 계산(positive logit 2.0, negative 0.5/0.2/0.1)을 서술하라.

**모범답안.**
1. (a) 이미지 모델은 입력 노이즈가 비슷하면 결과도 비슷하다(locally continuous). 이웃 프레임은 비슷해야 하므로 이웃 프레임의 입력 노이즈도 비슷해야 자연스럽다. 그러나 비디오 입력은 독립 랜덤 노이즈라 이웃 프레임끼리 상관이 없다(예 (일): d=10,000 가우시안 두 벡터의 코사인 유사도는 0 근처). 이 갭을 메우는 앞단 네트워크 l_θ^M이 노이즈를 이미지 모델이 받기 좋은 형태로 바꾼다. 이미지 모델이 얼려 있어 입력 쪽을 맞춘다. 교수: 제일 중요하게 생각한 요소. 단, 이것만으로 충분하진 않아 아래 loss들이 추가된다.
2. (b) L_reg = λ_t ‖f_{l^M,θ,φ}(x_t,t,c) − f_{l^M,φ}(x_t,t,c)‖²₂. φ = 얼린 이미지 모델, θ = temporal layer. 첫 항 = temporal layer 포함 비디오 출력, 둘째 항 = θ를 뺀 이미지 모델 경로 출력. 두 출력의 차이를 줄여 "이미지 모델에서 멀리 가지 마"라는 제약. 주 loss = denoising loss + L_reg. 정답 비디오와 비교하는 loss가 아님에 주의. 작은 예(가정): 출력 차이 [0.2,-0.5,0,-0.5], 제곱합 0.54, λ_t=0.5면 0.27.
3. Smoothness: L_TRS = Σ_i Σ_{j=2..F} λ_i |A_i^(j) − A_i^(j−1)|; 이웃 프레임의 self-attention map(i = 레이어, j = 프레임)이 비슷해야 한다는 prior. 이미지 모델이 얼려 있으므로 모델 내부 feature, 더 좋은 변형으로 attention map을 건다.
4. Contrastive: 같은 비디오의 두 프레임 중간 feature(projection g_θ를 거친 z)는 유사, 다른 비디오는 비유사. negative는 이전 iteration에서 저장해 둔 feature(매번 샘플링은 비싸서). softmax + cross-entropy 형태, CLIP/self-supervised와 같은 계열. (Decoupled라는 이름의 이유는 슬라이드에 없음.)
5. (c) 분모 = e^2.0 + e^0.5 + e^0.2 + e^0.1 = 7.389 + 1.649 + 1.221 + 1.105 = 11.364. p(pos) = 0.650, loss = −ln 0.650 = 0.430. positive가 3.0이면 p = 20.086/24.061 = 0.835, loss = 0.181. 균등(p=0.25)이면 loss = 1.386.
6. Frame-wise text tokens: 같은 condition이면 같은 출력을 내려는 이미지 모델 때문에 이웃 프레임이 너무 비슷해진다. t_θ가 프레임마다 다른 K개 토큰(F x K x D)을 만들어 공유 텍스트 토큰(M x D)에 붙여 cross-attention에 넣는다. 빼면 움직임이 작아 미끄러지듯 걷고, 넣으면 다리가 엇갈린다. 프레임 차이가 커도 부드럽다.
7. 교수: 아키텍처보다 loss가 중요, HARIVO는 "비디오에 대해 우리가 아는 추가 inductive bias".

**채점 루브릭.**
- (a) 필요성 논리 4점: locally continuous 전제 1, 비디오 노이즈 무상관 1, 앞단에서 맞춘다 1, 이미지 모델 frozen 때문 1.
- (b) 수식 3점: 두 항 의미 2 + "이미지 모델에서 멀어지지 않게" 1.
- smoothness 1.5 + contrastive 2.5 (positive/negative 1, 저장된 feature 0.5, softmax-CE 1).
- (c) 수치 3점: 분모 11.364 1, p 0.650 1, loss 0.430 1.
- frame-wise tokens와 ablation 2점.
**흔한 오답.** (a) L_reg가 정답 비디오와의 차이라고 서술. (b) mapping network를 temporal layer와 혼동. (c) InfoNCE에서 분모에 positive를 빼고 계산(→ 0.650이 안 나옴). (d) contrastive의 negative가 "같은 비디오의 다른 프레임".

---

## 문제 3-3. 3D causal VAE의 압축과 토큰 수 (14점)
**질문.** 3D causal VAE의 "8x 공간, 4x 시간, 16 채널" 설정과 첫 프레임을 1프레임만 넣는 이유를 설명하라. 5초, 24fps(121프레임), 1280x720 비디오의 latent 프레임 수, latent 값 수, 압축비, patchify 2x2 후 토큰 수를 계산하고, per-frame 2D VAE였다면 full attention 비용이 얼마나 커지는지 구하라.

**모범답안.**
1. 시간 축 압축: 이미지 VAE는 100프레임을 100번 태우지만 3D VAE는 4프레임씩 묶어 latent로 보낸다. 슬라이드: encoder never looks forward in time -> 스트리밍 encode/decode 가능. Compression -> less token budget, Split frames -> streaming.
2. 첫 latent는 1프레임: I2V에서 첫 프레임을 condition하는 경우가 많은데 VAE가 4프레임만 받으면 condition도 4프레임이 필요하기 때문. "the causal 3D VAE already encodes one image".
3. 계산: latent 프레임 = 1 + (121−1)/4 = 31. 공간 90 x 160, 채널 16 -> 31 x 90 x 160 x 16 = 7,142,400 값. 픽셀 121 x 720 x 1280 x 3 = 334,540,800. 압축비 46.84배 (이상값 48에서 첫 프레임 효과로 감소).
4. Patchify 2x2 (일): 프레임당 45 x 80 = 3,600, 총 3,600 x 31 = 111,600 토큰 = 슬라이드 N ≈ 10^5.
5. 2D VAE: latent 프레임 121, 토큰 435,600, full attention 비용 (121/31)² = 15.24배. 시간 압축은 attention 비용에 제곱으로 효과.
6. 100프레임을 한 번에 압축하지 않는 이유: 압축만 보면 한 번이 최선이나 4/8프레임 단위여야 긴 비디오를 10초씩 이어 생성하는 스트리밍이 가능(교수, 월드 모델 예고).

**채점 루브릭.** causal/시간 압축/스트리밍 3점; 첫 프레임 1프레임 이유 3점; 31, 7,142,400, 46.8, 111,600 각 1점 = 4점(계산 과정 포함); 2D VAE 15.2배와 제곱 효과 3점; 스트리밍 사유 1점 (합 14).
**흔한 오답.** latent 프레임 = 121/4 = 30으로 계산; causal을 "과거 정보를 못 쓴다"로 해석; 압축비를 8x8x4 = 256으로 쓰고 채널 비율(3->16)을 빼먹음(값 개수 기준이면 48이 이상값); 토큰 수를 프레임 수 121 x 3,600으로 계산(2D VAE 경우와 혼동).

---

## 문제 3-4. Factorized vs Full 3D attention (12점)
**질문.** Factorized attention과 full 3D attention의 연산 복잡도를 쓰고, S = 3,600, T = 31일 때 비용 비를 계산하라. factorized가 싼 이유와 그럼에도 full이 기본값이 된 이유를 서술하라. "대각선을 못 따라간다"의 의미도 설명하라.

**모범답안.**
1. 복잡도(슬라이드): factorized O(TS² + ST²), full O((TS)²).
2. 싼 이유 (일): 공간 attention은 프레임별 S²를 T번, 시간 attention은 위치별 T²를 S번 계산하므로 곱이 아니라 합.
3. 계산: TS = 111,600. full = 1.2455 x 10^10. factorized = 31 x 12,960,000 + 3,600 x 961 = 401,760,000 + 3,459,600 = 4.052 x 10^8. 비 = 30.7배.
4. 대각선: 사람이 다음 프레임에서 조금 이동하면 다음 프레임의 머리(Q)는 이전 프레임의 다른 위치의 머리와 연관된다. 한 층에서 시간축만 보면 같은 위치만, 공간만 보면 같은 시각만 보므로 시공간 동시 이동 관계가 직접 연결되지 않는다. (일: 층을 쌓으면 우회 전달은 가능하지만 간접적.) 슬라이드 그림: 격자에서 십자 모양 vs 전체.
5. Full이 기본이 된 이유: "not because it is cheap". patchify를 잘 하는 법과 Flash attention 같은 효율 구현 덕에 감당 가능(교수: 되게 큰 변화).
6. 파이프라인: noisy latent -> patchify -> 토큰(≈10^5) -> N x [full 3D self-attention / text attention / MLP] (AdaLN from t) -> unpatchify -> velocity (02장 flow matching).
7. 함의: 스텝 수 = 비용. 111,600 토큰 full attention을 매 호출마다 수행하므로 flow 직선화로 스텝을 줄이는 것이 중요 (일).

**채점 루브릭.** 두 식 2점 + 싼 이유 1점; 계산 값 3점(1.2455e10 1, 4.05e8 1, 30.7배 1); 대각선 설명 3점(같은 행/열만 보는 점 1, 이동한 머리 예 1, full은 모두 연결 1); "싸서가 아님" + Flash attention 3점.
**흔한 오답.** factorized가 더 정확하다고 서술; full이 기본이 된 이유를 "싸서"라고 서술; 비용 비를 T로만 계산(31배는 우연히 비슷하나 근거가 다름: 실제 비는 TS²·T/(TS²+ST²) 형태로 약 30.7).

---

## 문제 3-5. Conditioning 방식, 데이터, prompt rewriter (16점)
**질문.** (a) cross-attention과 in-context(token concatenation) conditioning을 비교하고 어느 쪽이 확장성이 좋은지 이유와 함께 쓰라(영상 토큰 111,600, 텍스트 512 가정). (b) 왜 대부분의 비디오 모델이 prompt rewriter를 제공하는가? (c) 데이터 축에서 VLM recaption과 필터링의 역할, open-closed gap의 위치를 서술하라.

**모범답안.**
1. (a) cross-attention: 별도 층에서 video token(query)이 text token(key/value)을 본다("one fixed slot per modality, decided at design time", Wan 2.1 텍스트). in-context: 하나의 시퀀스에 text/image/video/action 토큰을 이어 붙이고 self-attention("add a modality by appending tokens, including ones you did not plan for"; HunyuanVideo, MMDiT, Cosmos 3). 교수: 어느 쪽이 낫다고 정착되지 않았지만 in-context 개념을 알아두라고 함. 새 modality를 토큰 덧붙임만으로 추가할 수 있어 확장성이 좋다.
2. 비용 (계산, 텍스트 512는 가정): cross = 111,600 x 512 = 5.71 x 10^7 (full self-attention 1.2455 x 10^10의 0.46%). in-context = 112,112² = 1.2569 x 10^10, full 대비 약 0.92% 증가. 텍스트가 적어 비용 차이는 작고 선택 기준은 유연성.
3. (b) 학습 때 비디오 -> VLM -> 매우 자세한 캡션으로 학습. 추론 때 사용자는 짧은 문장을 준다. 학습-추론 분포 불일치. rewriter가 짧은 입력을 학습 캡션 형태로 확장. 슬라이드: you are searching for the caption your training video was labelled with. 교수: "학습 때 쓰였을 법한 프롬프트를 찾아가는 역할(엄밀한 표현은 아님)". HunyuanVideo, Wan 2.1은 weight와 함께 공개.
4. (c) VLM recaption: 캡션을 사람이 다는 것은 비싸므로 VLM 사용. the model learns the caption distribution, not English. 필터링: motion, aesthetics, shot 전환/overlay(워터마크, 로고). under-filtering -> static, watermarked video (HARIVO의 Shutterstock 워터마크). 파이프라인: raw -> shot detection -> motion+aesthetics -> logo/text removal -> VLM recaption -> training set. surviving fraction은 모델 고유이고 거의 비공개, stages are not optional.
5. open-closed gap의 대부분은 Data: 오픈 모델은 데이터/수집법을 공개하는 편, 대기업은 비공개. 일화: "농구 경기 못 만든다 -> 농구 경기 데이터셋을 많이 모으면 된다".

**채점 루브릭.** (a) 구조 비교 2 + 확장성 논거 2 = 4점; 비용 수치 3점 (5.71e7 1, 1.2569e10 1, "선택 기준은 유연성" 1); (b) 분포 불일치 논리 4점 (학습 긴 캡션 1, 추론 짧은 문장 1, 확장 역할 1, 오픈 공개 사실 1); (c) 파이프라인/필터링 3점 + gap 위치와 일화 2점.
**흔한 오답.** in-context를 few-shot 프롬프트로 서술; in-context가 항상 우월하다고 단정; recaption으로 "영어 능력이 좋아진다"고 서술; 112,112²를 1.2571e10으로 계산(정확 값은 1.2569e10).

---

## 문제 3-6. 조건 주입: What x When, Open/Closed loop, Trajectory (16점)
**질문.** (a) "what x when" 표에서 text, image, pose/depth/flow, camera, drag, action의 위치와 open/closed loop의 차이를 설명하라. (b) 교수가 "여기 속으시면 안 돼요"라고 한 이유를 설명하라. (c) Motion Prompting과 Wan-Move를 encode/inject 두 질문으로 비교하라.

**모범답안.**
1. (a) once before generation = text(content), image/reference(appearance). per frame open loop = depth/pose/flow(structure), camera(viewpoint, UCPE), drag/warped noise(motion). per frame closed loop = action(dynamics). open loop: 생성 전에 모든 조건을 주고 모든 프레임을 한 번에 생성. closed loop: 모델이 프레임 t를 낸 뒤 action a_t가 도착해 다음 프레임 조건이 된다(GameNGen, Genie 2, DIAMOND, Cosmos 3). 프레임 단위 생성 능력이 필요하고 월드 모델로 이어진다.
2. (b) 궤적 데모에서 마우스와 결과가 동시에 일어나는 것처럼 보이지만, 마우스 궤적을 미리 다 준 뒤 모델을 돌리고 결과를 마우스 포인트와 함께 그렸을 뿐이다 = open loop. 동기: "quickly turns head"의 속도/궤적/가감속은 text나 첫 프레임으로 지정 불가해 dense condition이 필요.
3. (c) Motion Prompting: Encode = Track P ∈ R^{N×T×2}, track마다 C차원 고유 임베딩을 지나는 (t,x,y)에 같은 벡터로 래스터화(빈 곳 0) -> c ∈ R^{T×H×W×C}. Inject = ControlNet(원본 T2V 복사 branch + zero conv). c와 비디오의 (T,H,W)가 같은 모양이라 가능. 단점: 아키텍처 2배라 파라미터/메모리/계산도 2배.
4. Wan-Move: Encode = VAE를 거친 첫 프레임 latent feature를 각 track의 이후 프레임 궤적 위치에 복제(덮어쓰기). Inject = noisy feature와 condition feature를 concat해 DiT에 입력 (no aux model), DiT blocks fine-tune. track별 임베딩 불필요, 한 모델이라 더 작고 계산이 적다(교수 의견, "조금 더 낫다고 생각하지만 아직 다양한 방법이 시도 중"). 슬라이드 p38의 uncond/cond는 두 입력 텐서(noisy feature / condition feature)의 라벨이며 CFG 분기라는 해석은 근거가 약하다.
5. 수치 (가정): f_s=8, f_t=4, 81프레임, 480x832 -> latent 21 x 60 x 104 = 131,040칸. 한 track은 21칸, N=10이면 210칸 = 약 0.16%만 채워짐 -> sparse 궤적을 dense 텐서로 표현.
6. dense 정의: pose skeleton은 생성 전에 한 번 줬어도 모든 프레임에 주므로 dense(교수 정의). dense/sparse는 "프레임마다 주는가", open/closed는 "생성 중에 도착하는가"로 다른 축. "the motion is transferred, not invented".

**채점 루브릭.** (a) 6개 배치 3점 + loop 정의 2점; (b) 데모의 실제 과정 2점 + open loop 연결 1점; (c) Motion Prompting encode/inject/단점 3점, Wan-Move encode/inject/학습 3점, 비교 결론 1점; 수치 1점 (합 16).
**흔한 오답.** 궤적 입력을 closed loop로 분류; Wan-Move를 ControlNet이라고 서술; Motion Prompting의 임베딩을 "첫 프레임 feature"로 혼동; action을 항상 closed loop로 단정(미리 다 주면 open loop).

---

## 문제 3-7 (추가). Inflation에서 video-native로: 축별 변화와 연결 (10점)
**질문.** Latent, Architecture, Conditioning, Data 네 축에서 inflation 시대와 video-native 시대가 어떻게 달라졌는지 표로 정리하고, 한 축(자유 선택)에 대해 왜 그렇게 바뀌었는지 수치 하나를 들어 설명하라.

**모범답안.** 표: Latent = per-frame 2D VAE -> 3D causal VAE(8x 공간, 4x 시간, 16ch); Architecture = U-Net + temporal layer, factorized -> patchify + DiT, full 3D attention + Flash attention; Conditioning = cross-attention -> cross 또는 in-context(정착 안 됨); Data = 공개 데이터/워터마크 -> VLM recaption + motion/aesthetic/overlay 필터. 수치 예(Latent): 121프레임에서 latent 프레임 121 -> 31, 토큰 435,600 -> 111,600, full attention 비용 15.2배 감소. 또는 (Architecture) 30.7배 비용 차이를 감당하게 된 이유는 Flash attention 등 효율 구현.
**채점 루브릭.** 4축 표 각 1.5점(6점), 선택 축 이유 2점, 수치 정확 2점.
**흔한 오답.** Conditioning을 inflation의 한계 3개 중 하나로 서술; "모든 최신 모델이 in-context"라고 단정.

---

## 문제 3-8 (추가). Smoothness loss와 contrastive 계산 (8점)
**질문.** (a) 3프레임, 2x2 attention map A^(1) = [[.1,.2],[.3,.4]], A^(2) = [[.1,.25],[.3,.35]], A^(3) = [[.4,.1],[.1,.4]]에 대해 한 레이어의 L_TRS 안쪽 합(λ 제외)을 구하고 해석하라. (b) 두 InfoNCE 계산(positive 2.0 / 3.0)의 loss 차이를 해석하라.

**모범답안.** (a) |A²−A¹| 합 = 0.05 + 0.05 = 0.10, |A³−A²| 합 = 0.30 + 0.15 + 0.20 + 0.05 = 0.70, 총 0.80(λ_i 곱하기 전). 프레임 3에서 attention이 급변해 큰 벌칙 -> 이웃 프레임의 attention map이 비슷해지도록 유도. (b) loss 0.430 -> 0.181: positive를 당길수록 p(positive)가 0.650 -> 0.835로 올라가 loss 감소. 균등 기준선 1.386보다 낮다.
**채점 루브릭.** (a) 각 차이 1점씩 2점 + 합 1점 + 해석 1점; (b) 두 loss 값 2점 + 해석 1점.
**흔한 오답.** 제곱합으로 계산(식은 절대값); 프레임 1과 3을 직접 비교(식은 이웃 j, j−1).
