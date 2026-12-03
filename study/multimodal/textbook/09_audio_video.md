# 09. Audio-Video 모델 (Audio-to-Video: Syncphony / 동시 생성: JAM-Flow)

> 출처: Week10 슬라이드 `멀티모달및비디오 08 audio-video.pdf` (43p), `week10_lecture_transcript.md` (CLOVA 자동전사, 오인식은 문맥 교정).
> 표기: 태그 없는 서술 = 강의/슬라이드 내용. **(일)** = 일반 지식(강의 주장 아님, 이해를 돕는 보충). `[mm:ss]` = 녹취 타임스탬프. `p.N` = 슬라이드 쪽수.
> 주의: 녹음은 슬라이드 p.2 설명 도중부터 시작한다(표지·퀴즈 2는 녹음에 없음). 교수는 Syncphony를 "저희 연구실 논문"이라고 밝힘 [~39:19].
> 오인식 교정: "싱크 포니"=Syncphony, "잼 플로우"=JAM-Flow, "사이클 싱크"=CycleSync, "로프"=RoPE, "프리 클래스파이어"=classifier-free, "멜 스펙 프로그램"=mel-spectrogram, "오코스 디코더"=Vocos 디코더.

---

## 0. 한눈에 보는 덱 구조

| 슬라이드 | 내용 | 비고 |
|---|---|---|
| p.2-3 | Audio-to-Video 과업 정의, 기존 방법의 한계 | 도입 |
| p.4-5 | Syncphony 개요: cross-attention + RoPE, 사전학습 비디오 backbone | 구조 |
| p.6-8 | 학습 시 기법: Motion-aware Loss | 핵심 1 |
| p.9 | 샘플링 시 기법: Audio Sync Guidance | 핵심 2 |
| p.10-22 | 복습: conditioning, classifier guidance, classifier-free guidance | 선행지식 복습 |
| p.23-25 | 정성 결과 | |
| p.26-28 | 지표 CycleSync | 핵심 3 |
| p.29-31 | 정량 결과, 결론 | |
| p.32-42 | JAM-Flow: MM-DiT, selective fusion, aligned RoPE, asymmetric masks, inpainting loss, keypoint 표현 | 핵심 4 |

두 논문의 관계: Syncphony는 오디오를 **입력(조건)** 으로만 쓰고 비디오만 생성한다(한 모달리티는 입력, 한 모달리티는 출력). JAM-Flow는 오디오와 모션을 **동시에 생성**하는 joint generation이다. 교수: "사실 JAM-Flow가 훨씬 일찍 나왔고 Syncphony가 더 늦게 나온 건데, 이해하기 쉬운 순서로 반대로 배치했다" [44:00].

---

## 1. Audio-to-Video 과업 (p.2-3)

### 1.1 과업 정의
- 목표: **오디오에 시간적으로 동기화된(synchronized) 비디오** 생성 (p.2).
- 예시(p.2): (a) 개가 짖는 영상에서 "몇 번, 정확히 언제" 짖는지가 오디오와 일치. (b) 볼링공이 언제 놓이고, 얼마나 빨리 구르고, 언제 핀을 치는지가 오디오와 일치.
  - 교수: "소리가 다섯 번이면 비디오도 딱 다섯 번 짖으면 좋겠죠" [00:00].
  - 같은 이미지 입력에 오디오를 **시프트**하면 영상 속 사건 시점도 따라 이동해야 한다 (p.2 "Shifted Audio with the Same Image Input").
- **이름의 암묵적 가정** [01:06]: 오디오만으로는 생성 대상을 조종할 수단이 한정되므로 텍스트 프롬프트도 함께 넣는다. 엄밀히는 "audio-and-text-to-video"지만 요즘 모든 생성 모델에 텍스트가 있으니 텍스트는 암묵적으로 가정하고 "Audio-to-Video"라 부른다. 교수 팁: 논문에서 과업 이름을 볼 때 "정확히 무엇이 입력이고 무엇이 출력인지" 세심히 보라.
  - JAM-Flow 이름에도 text가 빠져 있지만 텍스트는 입력된다. "요즘 대부분 이름 붙이는 방식의 특징" [44:48].

### 1.2 기존 방법의 한계 (p.3)
p.3 요지: 기존 연구는 오디오-모션 사이 **세밀한 동기화**에 취약하다. 이유는 **간접 매핑**이 오디오의 복잡하고 세부적인 시간 구조를 반영하지 못하기 때문. 대표 접근 두 가지(p.3 인용 [1] AADiff, [2] 텍스트-투-비디오 모델 적응 기반 audio-to-video):

| 접근 | 내용 | 왜 한계인가 (교수 설명) |
|---|---|---|
| Magnitude-based adjustment (p.3 [1]) | 소리 크기에 따라 움직임 크기를 조절 | "소리가 큰 곳에 움직임이 클 것"이라는 가정이 틀릴 수 있다. 병을 들어 책상을 탁 치면 움직임이 **멈추는 순간**에 소리가 난다 [02:21~03:45]. 즉 크기 != 움직임 |
| Audio-to-text projection (p.3 [2]) | T2V 모델의 텍스트 자리에 오디오를 투영해 넣음 | "텍스트와 비디오는 시간축이 서로 공유되지 않는다는 게 설계상 한계". 텍스트에 "1초에 한 번 짖는다"고 쓸 수는 있지만 비디오에 1초마다 신호를 줄 수는 없다. 텍스트 전체가 통째로 그런 뜻을 가질 뿐이라 **간접적** [03:45] |

- 부가 예시(p.3): "lions roaring" — 연속적인 으르렁 소리인데 움직임은 다를 수 있다 -> **1-to-1 오디오-모션 대응이 아님**. 교수는 재생 영상에서 "으르렁 소리와 움직임이 딱 맞지 않는다"고 지적 [02:21].
- **왜 시간축 공유가 중요한가** (일): 텍스트 토큰의 위치는 시간이 아니라 단어 순서라 비디오 프레임 t와 대응하는 키가 없다. 오디오는 시간 해상도를 가진 신호이므로 **프레임 t의 쿼리가 오디오 t의 키를 직접 보게** 해야 sync가 가능하다. 이것이 Syncphony의 설계 동기.

---

## 2. Syncphony 구조 (p.4-5)

### 2.1 입출력과 파이프라인 [05:09~07:27]
- 입력: 노이즈 비디오 latent + 텍스트 + 오디오. 출력: 노이즈가 제거된 비디오. 비디오 모델이 flow matching 계열이라는 가정으로 설명.
- 교수가 "중요하지 않다"고 한 설계: **텍스트는 모든 레이어에 입력, 오디오는 후반 레이어에만 입력** [06:01].
- **긴 비디오는 autoregressive 연결**: 한 번에 5초 정도를 생성하고 그 출력을 다음 입력으로 삼아 다음 텍스트+오디오로 이어 생성한다. 이유: 100초 영상을 한 번에 만들면 메모리가 너무 많이 든다 [06:44]. 교수: "월드 모델에서 autoregressive로 이어 만들던 방식".
- 오디오는 입력일 뿐이므로 비디오만 생성하고 최종적으로 오디오와 **합친다** [36:54].

### 2.2 Cross-attention (p.4)
- 조건(텍스트·오디오)은 주로 **cross-attention**으로 주입 [07:27]. Query = 생성될 비디오 토큰, Key/Value = 텍스트·오디오 토큰.
- 수식(일, 표준): Attn(Q,K,V) = softmax(Q K^T / sqrt(d)) V. 비디오 토큰 i의 출력은 오디오 Value의 가중합이고, 가중치는 q_i와 k_j의 유사도로 정해진다.
- 교수는 attention을 따로 배우지 않은 학생에게 "어디가 Q이고 어디가 K,V인지만 적어두라"고 안내 [07:27].

### 2.3 RoPE: 왜, 어떻게 [08:22~14:52]
**위치 임베딩 일반**: Transformer는 토큰이 몇 번째인지 알려줘야 한다. 흔한 방식은 위치 임베딩을 입력 feature에 **concat**. 대안이 **RoPE(Rotary Positional Embedding, 회전 위치 임베딩)**: feature 벡터를 위치에 따라 **회전**시킨다.
- 교수의 2차원 비유 [09:47]: "벡터를 이만큼씩 돌려요. 첫 번째는 10도, 두 번째는 20도, 세 번째는 30도..." "concat 방식과 효과는 같은데 학습이 더 잘 된다." 수식 유도는 생략(수학을 많이 다루길 원치 않는다고 하셔서). "RoPE는 알아두면 좋다. '위치 임베딩을 붙인다'고 하면 요즘은 대체로 RoPE" [11:09].
- 단일 모달리티는 쉽다: 언어는 1,2,3,4, 비전은 (행,열) 좌표 (0,0),(0,1),(1,0),(1,1) [12:09].
- **멀티모달은?** Audio-video 생성에서는 **시간을 맞춰서 오디오와 비디오 사이에 RoPE를 공유**한다 [12:09].

**정렬 RoPE의 산술 (교수 예시)** [12:49~14:05]:
- 비디오 25 fps -> 프레임 간격 1/25 = 0.04 s. 예시에서 프레임 4개 -> RoPE 위치 0,1,2,3.
- 오디오도 같은 시간 구간 [0,0.04), [0.04,0.08), [0.08,0.12), [0.12,0.16)로 4개 chunk -> 같은 RoPE 위치 0,1,2,3.
- 결과: 같은 시간의 비디오 토큰과 오디오 토큰은 **같은 각도만큼 회전**. 교수: "비디오 feature를 첫 구간에서 10도 돌렸으면 오디오 feature도 첫 구간이니까 10도 돌린다."
- **왜 sync에 도움이 되나** [14:05, 20:28]: 0초 부분 비디오를 생성할 때 0초 부분 오디오를 따라야 한다. 같은 시간이면 같은 회전 -> Query와 Key의 **유사도가 최대**가 되어 해당 오디오 Value를 가장 많이 가져온다.
- **RoPE 없이는?** p.4: "Without RoPE, temporal sync collapses - RoPE is essential for alignment." 교수: "하지 않으면 생성된 비디오가 오디오에 잘 맞지 않더라" [14:05].

**숫자로 보는 RoPE 직관 (일, 교수의 10도 비유 확장)**:
- 2차원 토이: 위치 m 토큰의 회전각을 theta*m, theta = 10도. q, k가 회전 전 같은 방향이면 q_m . k_n = |q||k| cos(theta (m - n)).
  - m = n (같은 시간): cos 0 = 1.000 (최대)
  - |m-n| = 1: cos 10도 = 0.985
  - |m-n| = 5: cos 50도 = 0.643
  - |m-n| = 9: cos 90도 = 0 (직교)
- 핵심: RoPE 점수는 **절대 위치가 아니라 위치 차 (m-n)** 의 함수 (일). "같은 시간 = 같은 위치 인덱스"만 맞춰주면 상대 시간차가 attention에 그대로 반영된다. (실제 RoPE는 차원쌍마다 다른 주파수를 쓰므로 단일 각도는 단순화, 일.)

**프레임레이트/샘플링레이트 차이 문제** [21:48~22:29, Q&A]:
- 질문: 비디오와 오디오는 시간 해상도가 다른데? 교수 답: "비디오는 25fps면 0.04초 단위, 오디오는 샘플링 레이트가 44.1kHz 정도로 훨씬 작은 구간." 그래서 비디오 시간에 맞춰 오디오를 **자르는 것은 쉽고**, 자르는 건 data loader가, 인코딩은 비디오 VAE(예: 0.04초씩)와 오디오 인코더가 정해진 규칙으로 한다.
- **산술 예 (일, 표준 값 가정)**: 44.1 kHz 오디오를 25 fps 영상에 맞추면 비디오 프레임당 44100/25 = 1764 샘플. 5초 클립이면 비디오 5x25 = 125 프레임, 오디오 5x44100 = 220,500 샘플. 비디오 VAE가 시간축 4배 압축(가정)이면 latent 프레임 ~32개, 각 latent 프레임 = 약 0.16초(4 프레임) 오디오에 대응. 오디오 인코더가 hop 441(100 token/s)이면 비디오 프레임 1개 = 오디오 토큰 4개(가정).
- **feature 공간 차이는 누가 맞추나** [20:28~21:48]: RoPE가 아니라 **linear/projection 층**(구조도의 audio projector)이 비디오 공간과 오디오 공간을 공통 공간으로 보낸다. 교수: 특별한 loss가 아니라 "보통 diffusion이면 denoising loss, flow matching이면 flow matching loss로만 학습하고 linear가 잘 학습되기를 기대한다... 요즘은 트랜스포머에 다 때려넣으면 잘 된다" [23:32].

### 2.4 사전학습 backbone + 부분 학습 [14:52~16:19]
- 처음부터 학습하지 않고 이미 좋은 비디오 모델의 DiT로 초기화(녹취상 모델명은 불명확). **초반 레이어는 freeze(얼음), 후반 레이어만 학습(불)** (p.4-5 구조도). 오디오 세그먼트는 audio projector를 거쳐 후반 DiT 레이어(구조도의 주황색)에서 비디오 latent와 만난다.
- 왜(일): 사전학습된 시각 생성 능력을 보존하며 새 조건(오디오) 경로만 적응시키면 데이터·계산이 적게 든다.

### 2.5 표준 loss만으로는 부족 (p.5)
- p.5: "Training with the standard diffusion loss alone does not yield good audio-motion synchronization." 교수: "그런 loss들만으로는 sync가 잘 안 맞았다" [16:19]. -> 두 기법(p.6): **학습 시 Motion-aware Loss, 샘플링 시 Audio Sync Guidance**.

---

## 3. Motion-aware Loss (p.7-8)

### 3.1 동기
- 목표(p.7): 오디오 신호에 **완벽히 맞는 움직임** 생성.
- 관찰(p.7): 움직임은 **시공간적으로 국소화(localized)** 되어 있다 -> 모델이 움직임에 더 집중해야 한다.
- 교수 [17:35~18:43]: 볼링 예시에서 공이 구르는 곳, 핀이 쓰러지는 곳에 움직임이 몰린다. 개가 가만있을 땐 소리가 없고 움직일 때가 중요한 순간이므로 그 구간 denoising/flow matching을 열심히 해야 한다. 교수는 앞서 한 "소리 큰 곳에 움직임이 많다"는 말이 **엄밀히는 틀렸다**고 정정하면서 "최소한 움직임과 소리 사이에 어떤 **correlation**은 있다"(움직임 후 조금 있다 소리, 또는 반대)고 했다 [17:35].

### 3.2 수식 (p.8, 식 (1))
L = || v_hat_t - v_t^GT ||^2 + sum_{l=1}^{L} { lambda * || (v_hat_t^(l) - v_t^GT(l)) (.) (z_1^GT(l) - z_1^GT(l-1)) ||^2 }
- 첫 항(original): 원래 flow matching loss. 둘째 항: 각 프레임 l의 예측 속도 오차에 **인접 GT 프레임 latent 차이(= motion)** 를 원소별 곱(.)하여 제곱합. lambda는 하이퍼파라미터, p.8: "we set lambda = 1".
- 해석: 이전 프레임과의 차이가 큰(움직임 큰) 곳은 loss 증폭, 작은 곳은 덜 반영 [24:37].
- **왜 첫 항을 남기나** [26:00]: 질문 "오른쪽 항만 있으면 되는 것 아닌가?" 답: 움직임이 전혀 없으면 인접 프레임 차이가 0이라 둘째 항이 항상 0 -> 학습 신호가 없어진다. 움직임이 크지 않아도 생성은 잘해야 하므로 "모든 곳에 기본 loss를 걸되 가중항을 추가".

### 3.3 토이 숫자 예 (일)
- 스칼라 latent로 단순화. 프레임 4개 GT: z = [0.0, 0.0, 0.8, 0.8] -> 인접 차이 m_l = z_l - z_{l-1}: l=2: 0, l=3: 0.8, l=4: 0. 모든 프레임의 속도 예측 오차가 0.1(제곱 0.01)이라 하자.
  - 정지 구간(l=2, l=4): 둘째 항 = (0.1 x 0)^2 = 0, 총 0.01(첫 항만).
  - 움직임 구간(l=3): 둘째 항 = 1 x (0.1 x 0.8)^2 = 0.0064, 총 0.01 + 0.0064 = 0.0164. 같은 오차라도 움직임 프레임에 **64% 더 큰** loss.
  - 오차가 0.2로 커지면 둘째 항 (0.2 x 0.8)^2 = 0.0256, 첫 항 0.04 -> 합 0.0656. 정지 프레임은 0.04 그대로.
- 구현상 원소별 곱이므로 latent 채널/공간 위치별로 움직임이 있는 곳만 가중된다. 즉 시간뿐 아니라 **공간적으로도** 움직임 위치에 집중한다(p.7 "spatially temporally localized", p.8 motion 맵).

### 3.4 결과에서의 효과 [38:37]
- Motion-aware loss를 쓰지 않으면 개구리 울음주머니/사자 입이 **소리가 끝난 뒤에도 계속 부푼 채/벌린 채** 유지된다. 풀 모델은 소리 끝에 맞춰 멈춘다 (p.24 "properly initiate and terminate motion in sync").

---

## 4. Audio Sync Guidance (p.9) + 가이던스 복습 (p.10-22)

### 4.1 문제 (p.9)
"모델이 여전히 **중요하지만 약한 오디오 신호**를 잡기 어렵다." -> 샘플링 시 오디오 반영을 증폭.

### 4.2 방법 (p.9 그림)
- Full model: 모든 레이어 사용 -> 속도 v_theta(z_t). Off-sync model: **오디오 cross-attention 레이어를 SKIP** -> v_theta^off-sync(z_t). 두 속도를 선형결합:
  v_tilde^w = (1 + w) v_theta(z_t) - w v_theta^off-sync(z_t)   (p.9 그림의 "1+w", "-w")
- 슬라이드 핵심 문장: "Skip the audio layers to make the model off-sync (**instead of audio to zero**). Use the difference of full model and off-sync model to guide synchronized generation."
  - 오디오를 0으로 넣는 것이 아니라 **오디오 레이어 자체를 건너뛴다**.
- 교수 [26:54]: "이해하는 데 노력이 필요한 부분"; 위에서 나온 velocity와 아래에서 나온 velocity를 (1+w), (-w)로 선형결합해 오디오를 위한 velocity로 쓴다.
- 변형식 (일, 대수): (1+w) v_full - w v_off = v_full + w (v_full - v_off). 즉 "오디오 레이어가 기여하는 방향(v_full - v_off)"을 w배 더 밀어준다.

### 4.3 토이 숫자 예 (일)
- 2차원 속도: v_full = [1.0, 0.5], v_off = [0.6, 0.4], w = 3.
  - 차이 d = v_full - v_off = [0.4, 0.1] (오디오 레이어가 만든 방향).
  - v_tilde = 4[1.0, 0.5] - 3[0.6, 0.4] = [4.0-1.8, 2.0-1.2] = [2.2, 0.8]. 검산: v_full + 3d = [1+1.2, 0.5+0.3] = [2.2, 0.8]. 일치.
  - w = 0이면 v_tilde = v_full(가이던스 없음). w가 커질수록 오디오 의존 방향을 과도하게 증폭, 오버슈트 위험(일).
- p.23 결과 슬라이드에 "omega = 3" 표시(가이던스 있음/없음 비교 이모지). 시험엔 "w=3 사용" 정도.

### 4.4 가이던스 복습 [28:14~36:44] (p.10-22)
교수가 "여기가 진짜 중요한 건데" 라며 짚은 대목 [29:24].

1. **Conditioning** (p.10-12): flow matching에서 q(x1 | y)를 학습. 같은 신경망을 모든 조건 y에 대해 학습(p.12): L_CFM = E || u_t(X_t | X_1) - u_t^theta(X_t | Y) ||^2. y="Husky"면 허스키 쪽, "Corgi"면 코기 쪽으로 속도장이 향한다 [28:14].
2. **Classifier guidance** (p.16-17): 생성 중간 이미지 x_t를 분류하는 **별도 classifier**를 학습하고 그 **gradient(dog 확률을 높이는 방향)** 로 샘플링 방향을 바꾼다 [30:43]. 단점: 별도 classifier가 필요 [31:41].
3. **Implicit classifier** (p.18): 베이즈 정리로 p(c|z) = p(z|c) p(c) / p(z). 교수의 전개 [31:58]: 왼쪽 p(c|z) = p(z,c)/p(z), 오른쪽 p(z|c)/p(z) = p(z,c)/(p(c) p(z)). 분자는 같고 분모에 p(c)만 추가 -> **비례 관계** -> 한쪽이 높아지면 다른 쪽도 높아진다. 로그를 씌우면 **뺄셈**: grad log p(c|z) = grad log p(z|c) - grad log p(z) (p(c)는 z와 무관, 일). 의미: "조건 있을 때의 방향 - 조건 없을 때의 방향" = classifier가 알려주는 방향.
4. **Classifier-free guidance** (p.19-22): eps_tilde(z, c) = (1 + w) eps_theta(z, c) - w eps_theta(z)  (p.22, c="deer", 무조건 = empty set).
   - **하나의 네트워크가 가중치를 공유**하며 cond/uncond 둘 다 학습(p.21 "Shared weights for cond/uncond").
   - 구현: 무조건 입력 = 텍스트 대신 **빈 문자열("")** [35:23].
   - 슬라이드마다 (1-w)+w / (1+w)-w 표기가 다른 것은 w 정의 차이일 뿐 같은 것 [35:23]. 교수: "그냥 선형결합이 있겠거니 정도만 기억".
5. **Audio Sync Guidance와의 대응**: 조건 있는 모델 <-> full model, 조건 없는 모델(빈 입력) <-> **audio-layer를 skip한 off-sync 모델**. 교수: "오디오를 넣은 버전과 안 넣은 버전에 선형결합을 써서 오디오를 넣어서 가야 할 방향으로 쓴다" [35:23].

| | Classifier-free guidance | Audio Sync Guidance |
|---|---|---|
| "기준(약한)" 모델 | 조건을 빈 값으로 둔 모델 | 오디오 cross-attn 레이어를 skip한 off-sync 모델 |
| "강한" 모델 | 조건 c를 넣은 모델 | 전 레이어 사용 full model |
| 결합식 | (1+w) f(c) - w f(empty) | (1+w) v_full - w v_off-sync |
| 목적 | 조건(클래스/텍스트) 충실도 | **오디오-모션 동기화 강화** |
| 추가 모델 학습 | 불필요(공유 가중치) | 불필요(레이어 건너뛰기만) |
| 비용 | forward 2회 | forward 2회 (off-sync는 일부 레이어 생략) |

- **왜 오디오를 0으로 넣지 않고 레이어를 skip하나?** 슬라이드는 "instead of audio to zero"만 명시하고 이유는 강의에서 설명되지 않았다. (일, 추측) 0 입력은 학습 분포 밖이라 속도 예측이 불안정할 수 있고, skip은 오디오 경로를 깨끗이 제거한다. 확인된 사실은 아님.

### 4.5 정성 결과 [37:37]
- "Audio Sync Guidance(오디오 스킵 가이던스)를 안 쓰면 중간에 움직임이 이상. 오디오 레이어를 아예 안 쓰면 제멋대로 움직인다." 세 번 치는 예에서 가이던스 없이는 한 번이 공중에서 멈춘다 [38:17].

---

## 5. 평가: 기존 지표의 문제와 CycleSync (p.25-28)

### 5.1 기존 지표의 문제 (p.25-26)
- p.25: 결과는 좋은데 "기존 sync 지표가 실제 결과와 맞지 않는다". p.26: "**기존 지표는 그럴듯한 동적 움직임(plausible dynamic motion)을 선호**한다."
- 교수 [39:19~40:39]: 사람이 보고 듣고 평가하면 시간이 많이 들고 주관적이라 수치 지표가 필요. 기존 지표(AV-Align, Relative Sync, Align Sync)로 비교하면 사람은 Syncphony가 낫다는데 지표는 Pyramid Flow가 낫다고 나왔다. **검증 실험**: 오디오와 비디오가 원래 동시 촬영된 실제 영상에서 둘의 시간을 어긋나게 해도 지표가 제대로 반응하지 않았다 -> "이 지표들이 엉망".

### 5.2 CycleSync (p.27-28)
- 정의(p.27): **비디오-to-오디오(V2A) 재구성 과정에 기반한 sync 지표.** 생성 비디오의 움직임이 **원래 오디오의 시간 구조를 복원하기에 충분한 신호**를 담고 있는지 평가.
- 절차 [40:39~41:43]:
  1. 입력 오디오 A로 A2V 모델이 비디오 V 생성.
  2. 기존 V2A 모델로 V -> 오디오 A' 재생성("비디오 생성은 어렵지만 비디오로부터 오디오 생성은 쉽다, 기존 모델이 꽤 잘한다").
  3. A와 A'를 비교하되 파형이 아니라 **피크가 나는 위치(타이밍)** 의 일치를 잰다(소리 자체는 달라도 됨).
  - "되돌아온다는 뜻에서 Cycle".
- 왜 이 방식인가(일): 비디오에 소리 타이밍 정보가 충분히 들어 있어야만 V2A가 같은 피크를 복원한다. sync를 **정보량 관점**으로 측정.
- **결과(p.28 표 7, 8, 슬라이드 이미지에서 확인)**:

| 지표 | 사람 선호와의 상관 |
|---|---|
| CycleSync | **0.486** (95% CI 0.053~0.919) |
| AV-Align | 0.043 |
| RelSync | -0.623 |
| AlignSync | -0.625 |

| 모델 | Human Score | CycleSync | AV-Align | RelSync | AlignSync |
|---|---|---|---|---|---|
| Pyramid Flow (I2V) | 2.68 | 8.15 | 24.96 | 55.36 | 27.75 |
| Syncphony (Ours) | 4.30 | 22.04 | 21.88 | 50.44 | 25.19 |

  - 해석: 표 8에서 **CycleSync만** 사람 선호(Syncphony > Pyramid Flow)와 같은 순위를 낸다. 나머지 세 지표는 Pyramid Flow가 더 높게 나와 순위 불일치. 교수: "기존 건 하나는 0에 가깝고 하나는 오히려 음의 상관" [41:43].
  - 주의: CI(0.053~0.919)가 넓다(표본이 작다는 신호, 일). 시험에서는 "CycleSync가 가장 높은 양의 상관, 기존은 약하거나 음"이 핵심.

### 5.3 결과/결론 (p.29-31)
- 정량 점수 높음(p.29). 최신 고화질 비디오 모델에도 동일하게 적용된다 [41:43~42:57]. 초기 실험은 연산 절약으로 작은 구형 모델을 써서 저해상도.
- **결론(p.31)**: (1) 고품질 오디오 동기 비디오 생성 프레임워크, (2) 학습: **Motion-aware Loss** (고움직임 영역 강조로 타이밍 정확도), (3) 샘플링: **Audio Sync Guidance** (추론 시 오디오 민감도 강화), (4) 평가: **CycleSync**. 교수 요약 [44:00]: 학습 시 loss, 샘플링 시 guidance, 측정 방법.

---

## 6. JAM-Flow (p.32-42): 오디오와 모션의 joint generation

### 6.1 개요 (p.33)
- JAM-Flow = **J**oint **A**udio-and-**M**otion Flow (녹취 [44:48] "조인트 오디오 엔드 모션").
- p.33: "Flexible inputs -> one joint model -> synchronized speech and motion."
- 구성 [44:48~45:51]: 가운데 모델 하나, 입력으로 모션·오디오·텍스트 중 **일부만** 줘도 된다.
  - 텍스트만 -> 텍스트에 맞는 비디오와 오디오 동시 생성.
  - 오디오만(텍스트 없이) -> 그에 맞는 비디오와 자막(텍스트) 출력.
  - 이런 여러 조합이 가능해서 "flexible".
- 출력: 비디오와 오디오가 싱크가 맞은 채. 교수 평: "입 모양이 엄청 맞지는 않는데 벌리고 닫는 건 잘 맞는다. 더 발전된 버전은 더 잘 맞는다" [44:48].
- Syncphony와의 차이: Syncphony는 오디오=입력, 비디오=출력(한 방향). JAM-Flow는 둘이 **서로 조건이자 출력**. 교수 [37:12]: "멀티모달 생성인데 한 모달리티는 입력, 하나는 출력이면 안 맞는다 -> 그에 맞는 게 다음 논문."

### 6.2 MM-DiT (p.34)
- 원래 **text-to-image**용 아키텍처 [45:51]. 왼쪽은 텍스트 임베딩, 오른쪽은 이미지 임베딩, 구조가 거의 같다.
- 핵심: 지금까지 조건에는 cross-attention을 쓴다고 했지만 여기서는 **셀프 어텐션으로 모든 것을 처리** [47:03]. 각 모달리티 토큰이 modulation + linear를 거쳐 만든 Q,K,V를 합쳐 하나의 self-attention을 수행 -> 텍스트와 이미지 토큰이 서로를 참조하며 업데이트. 레이어 후 모달리티별로 분리해 각 stream으로 보내고, 이를 반복한다.
- T2I에서는 텍스트=항상 입력, 이미지=항상 출력이었다.
- cross-attention vs joint attention (일): cross-attn은 Q=생성, K/V=조건으로 정보가 **한 방향**. joint attention은 시퀀스를 concat해 **양방향**으로 흐른다. 두 모달리티가 모두 생성 대상일 때 자연스럽다.

### 6.3 오디오-모션용 MM-DiT (p.35-38)
p.35 그림: Motion DiT(왼쪽, 파랑)와 Audio DiT(오른쪽, 주황)가 아래에서 **Joint Branch (N/2 x)** 를 공유한 뒤 위의 **Motion Branch / Audio Branch (N/2 x)** 로 갈라져 각각 Final Layer -> Predicted Flow. 입력 토큰: 모션 쪽은 e_t^mouth(노이즈 낀 입 표정 임베딩), e^masked, e^rest; 오디오 쪽은 a_t(노이즈 낀 mel), a^masked, c^text("Hello, world").

**(1) Selective Fusion (p.36)**: "Half the layers share joint attention; the rest preserve modality-specific strength." 교수 [48:00~49:06]: 레이어 중 **반은 joint attention**, 나머지는 각 모달리티 전용 attention.
- 왜: 슬라이드 문구는 "모달리티 고유 강점을 보존". (일) 전부 섞으면 오디오의 음향 모델링/모션의 시각 모델링 특성이 희석될 수 있고, 단일 모달 사전학습 가중치에서 시작하기 쉽다.

**(2) Aligned RoPE (p.37)**: "Temporal positions are normalized so audio and motion tokens align across sequence lengths." [49:06]
- 원래 MM-DiT는 위치 임베딩에 신경을 안 썼으나 여기서는 모션과 오디오가 **시간적으로 일치하는 위치끼리 같은 위치**를 갖게 RoPE를 맞춘다(Syncphony와 같은 철학).
- 난점: 두 모달리티의 **토큰 수(시퀀스 길이)가 다르다**. 그래서 단순 인덱스 공유 대신 시간 위치를 **정규화**한다.
- **산술 예 (일, 정규화 방식은 전형적 가정)**: 5초 클립, 모션 25 fps -> 125 토큰, 오디오 mel 100 frame/s(hop 441, 44.1kHz 가정) -> 500 토큰. 위치 p = (index + 0.5)/길이로 [0,1)에 매핑하면 모션 토큰 62번 -> 62.5/125 = 0.5, 오디오 토큰 249번 -> 249.5/500 = 0.499. 모션 25번(1초) -> 25.5/125 = 0.204, 오디오 100번 -> 100.5/500 = 0.201. 길이가 125 vs 500으로 달라도 같은 시간 위치가 거의 같은 값을 받는다.
- 이것이 p.37의 "normalized"의 정확한 수식인지는 슬라이드에 수식이 없어 **확인 불가**. 개념(시간 정규화로 길이가 달라도 정렬)만 확정.

**(3) Asymmetric Masks (p.38)**: "Motion attends locally while audio keeps global context, stabilizing synchronized generation."
- 교수 [50:00~54:06]: attention 행렬에서 **칠해진(허용된) 영역만** 가중치를 계산하고 나머지는 계산하지 않는다 -> attention 영역을 강제. 오디오 초반부는 모션 초반부만, 후반부는 후반부만 보게 하고, 모션의 초반부는 오디오의 초반부를 보게 한다. **RoPE보다 훨씬 강력**하게 "거기만 보라"는 효과 [51:58]. "RoPE를 씀과 동시에 attention mask도 써서 싱크가 잘 맞도록 강제."
- **비대칭**: 두 mask 모양이 다르다 [52:39].
  - 모션 mask: **로컬** — 시간상 가까운 이웃 프레임만 어텐션.
  - 오디오 mask: **글로벌 컨텍스트** 유지.
  - 이유 [52:39]: "비디오는 이웃하는 애들끼리만 비슷하면 되는데, 오디오는 텍스트와 맞춰 보면 예를 들어 'Hi, how are you'에서 이 단어들이 오디오 어디에 들어갈지 알 수 없다. 그래서 오디오 안에서는 서로 다 섞으면서 최대한 유연하게 처리하라고 글로벌 컨텍스트를 열어둔다."
- 녹취 주의: 51:20~52:00 구간은 교수가 마스크 설명을 읽다 "잘못 읽었어요, 죄송합니다"라고 정정하는 등 전사가 혼란스럽다. 확정 가능한 것은 위의 모션=로컬, 오디오=글로벌, 시간 대응 구간끼리 보게 강제. p.35 그림상 모션 마스크는 대각선 띠, 오디오 마스크는 더 넓게 채워진 형태.

**토이 마스크 예 (일, 설명용)**: 모션 8토큰, 오디오 8토큰이 시간 정렬되어 있고 이웃 반경 r = 1.
- 모션 토큰 i=3의 허용 키: 같은 모션 {2,3,4} + 시간 대응 오디오 {2,3,4} = 6개.
- 오디오 토큰 j=3의 허용 키: **모든** 오디오 8개(global) + 시간 대응 모션 {2,3,4} = 11개.
- full attention이면 둘 다 16개를 본다. 모션이 더 강하게 제한되는 "비대칭"을 보여주는 예.

### 6.4 Loss: inpainting (p.39)
**식 (슬라이드에서 확인)**: L = L_audio + L_motion
- L_motion = E_{e_0^mouth, e_1^mouth, t} [ || v_theta(e_t^mouth, t; f^audio, e~^masked, e^rest) - (e_1^mouth - e_0^mouth) ||^2 ]
- L_audio = E_{t, a_0, a_1} [ || v_theta(a_t, t; f^motion, a~^masked, c^text) - (a_1 - a_0) ||^2 ]
- 표기: expression embedding e^mouth, mel-spectrogram a_mel in R^{T_mel x d_mel}. 속도 목표 (e_1 - e_0), (a_1 - a_0)는 flow matching 직선 경로의 속도(일).
- 그림 상단: m_e (.) e_1 과 m_a (.) a_1 — **마스크 m**을 곱해 일부 위치에만 loss. 교수 [54:13]: 두 모달리티를 생성하도록 loss를 걸되 **항상 전부 생성하는 것은 아니다**. 입력에서 일부 오디오·모션 구간을 마스킹(안 보이게)하고 보이는 부분은 **조건**, 안 보이는 부분만 생성 대상. loss도 **마스크된 위치에만** flow matching을 건다 [54:13~56:25]. "애초에 토큰이 보이는 애들은 denoising 할 필요가 없고 마스크된 애들만 잘하면 된다."
- **왜 inpainting 형태인가**: 한 가지 학습 방식으로 입력 조합이 달라져도(오디오만/모션만/텍스트만) 같은 모델이 처리한다(6.1 flexible). 보이는 부분 = 조건. (일, 교수 설명의 논리적 귀결)
- **토이 숫자 예 (일)**: 오디오 mel 토큰 10개, 모션 토큰 10개. 학습 샘플에서 오디오 토큰 4개(idx 3~6)와 모션 토큰 전부가 마스크(생성 대상)라 하자. 마스크 토큰의 속도 오차 제곱 평균이 오디오 0.04, 모션 0.09라면 L_audio = 0.04, L_motion = 0.09, L = 0.13. 오디오의 보이는 6개 토큰은 loss에 들어가지 않고 조건으로만 쓰인다. "오디오 전부 마스크 + 모션 전부 보임"이면 L_audio만 활성화(모션 -> 오디오), 반대면 L_motion만(오디오 -> 모션), 둘 다 마스크면 완전 joint 생성.

### 6.5 표현 선택: 왜 비디오가 아니라 keypoint인가 (p.40-42)
- **오디오 표현**: **mel-spectrogram** — 교수 [56:25~57:21]: "소리의 높낮이에 따라 강도를 보여주는, 오디오 시각화에 많이 쓰는 그것." 학습 오디오를 mel-spectrogram으로 만들어 두고 이를 denoising/flow matching으로 **생성**하며, 다시 오디오로 바꾸는 건 간단("inverse Fourier transform 같은 것"). p.35 그림 우측에 **Vocos Decoder** 표기: 생성된 mel -> Vocos(vocoder) -> 파형 [1:00:05 "오코스 디코더"].
  - (일) mel 시퀀스 길이: 프레임/초 = sr/hop. 44.1kHz, hop 441 -> 100/s, hop 512 -> 약 86.13/s. 3초 클립이면 각각 300, ~258 프레임. 슬라이드의 d_mel은 mel bin 수(보통 80, 일).
- **모션 표현**: 교수 [57:21~1:00:05]: 모션은 사실 **비디오가 아니라 keypoint**를 쓴다. keypoint만 있으면 비디오가 나오는 **별도의 기존 아키텍처**를 사용: 외형(appearance) 인코더 + keypoint 인코더. 윗사람의 외형에 아랫사람의 keypoint를 합치면 윗사람이 아랫사람의 표정·움직임을 따라 한다. 이 pretrained 렌더러(p.35의 **LivePortrait Decoder**, 교수는 "라이브 포트레이트 네트워크"로 언급, 논문 이름은 기억 못함)를 가져다 쓴다.
  - **입 모양이 중요하므로 전체 keypoint(21개) 중 입에 해당하는 4개만 사용** (p.40 "Only 4 of 21 keypoints control the mouth"). 교수: "처음에 보여드린 건 비디오지만 아키텍처에는 비디오가 안 들어간다. keypoint만 들어 있다." [1:00:05]
  - 왜(일): 비디오 픽셀/latent 대신 저차원 keypoint 시퀀스를 모델링하면 시퀀스가 작아 오디오와 joint 학습이 효율적이고, 오디오와 대응이 강한 입 영역에 집중한다. 숫자 감각(3D 좌표 가정): 입 4 keypoint x 3 = 12차원/프레임 vs 비디오 VAE latent는 프레임당 수천 원소 이상.
- **전체 흐름** (p.35 오른쪽 그림, p.41): 텍스트/오디오/모션 입력(일부 mask) -> Motion & Audio Joint MM-DiT -> 모션 keypoint 시퀀스 + mel -> LivePortrait Decoder / Vocos Decoder -> 동기화된 비디오 + 음성. (p.35의 "throw away"는 조건으로만 쓰이고 출력에서 버려지는 부분, "(Optional) ref."는 선택적 참조 이미지. 그림 읽기 기반.)
- **결과** [1:00:59~1:01:54]: 음성-영상 매칭(p.41 "Jamflow matches speech to video"). 교수 시연: 원본 영상을 일본어·스페인어 발화로 바꾸는 립싱크 예시("요즘 기술이 여기까지 발전"). 인물 관련 발언은 전사가 불분명.

---

## 7. 핵심 비교표

### 7.1 Syncphony vs JAM-Flow
| 항목 | Syncphony (p.2-31) | JAM-Flow (p.32-42) |
|---|---|---|
| 과업 | Audio(+text) -> Video (조건 생성) | Audio와 Motion **동시** 생성 (joint) |
| 오디오 역할 | 입력(조건)만 | 입력도 출력도 가능 (flexible) |
| 조건 주입 | 오디오: **cross-attention**(Q=video, K/V=audio), 후반 레이어 | **joint self-attention**(MM-DiT), 레이어 절반 selective fusion |
| 시간 정렬 | RoPE: **같은 시간 = 같은 위치** | **Aligned RoPE**(시간 정규화) + **asymmetric masks** |
| 학습 loss | flow matching + **Motion-aware Loss** | **inpainting** flow matching (L_audio + L_motion) |
| 추론 기법 | **Audio Sync Guidance** | (강의에 별도 가이던스 언급 없음) |
| 평가 | CycleSync | (강의에서 지표 언급 없음) |
| 표현 | 비디오 latent | 오디오 = mel, 모션 = 입 keypoint 4/21 |
| 백본 | 사전학습 비디오 DiT (앞 레이어 freeze) | MM-DiT (Motion DiT + Audio DiT) |
| 장기 비디오 | autoregressive 이어 생성 | (강의 언급 없음) |

### 7.2 시간 정렬 장치
| 장치 | 어디서 | 강제 강도 | 메커니즘 |
|---|---|---|---|
| Time-aligned RoPE | Syncphony | 부드러움(유사도 최대화) | 같은 시간 -> 같은 회전각 -> q.k 최대 |
| Aligned RoPE | JAM-Flow | 부드러움 | 시퀀스 길이가 달라도 시간 정규화 |
| Asymmetric attention masks | JAM-Flow | **하드**(RoPE보다 강력) | 시간 대응 구간 밖은 attention 계산 자체를 안 함 |

### 7.3 가이던스 3종
| | 가이던스 신호 | 추가 모델 |
|---|---|---|
| Classifier guidance | 별도 classifier의 gradient | 필요 |
| Classifier-free guidance | cond - uncond 모델 출력 차 | 불필요(공유 가중치) |
| Audio Sync Guidance | full - audio-skip(off-sync) 출력 차 | 불필요 |

### 7.4 기존 지표 vs CycleSync
| | 기존(AV-Align, RelSync, AlignSync) | CycleSync |
|---|---|---|
| 성향 | 그럴듯한 동적 움직임 선호 (p.26) | 비디오에 오디오 시간구조 단서가 있는가 |
| 방식 | (슬라이드·강의에 상세 없음) | A2V -> V2A -> 피크 타이밍 비교 |
| 사람 선호와의 상관 (p.28) | 0.043 / -0.623 / -0.625 | **0.486** |
| 모델 순위 일치(표 8) | 불일치 (Pyramid Flow가 더 높음) | 일치 (Syncphony 22.04 > 8.15) |

---

## 8. 교수 강조점 (시험 단서)

- "**여기가 진짜 중요한 건데**" — classifier guidance / classifier-free guidance 복습 대목 [29:24]. Audio Sync Guidance 이해에 필수.
- "이해하는 데 노력이 필요한" Audio Sync Guidance [26:54]. 교수 자기평가 "속도는 괜찮았지만 이해는 안 괜찮으시네요" [36:44].
- "RoPE는 **알아두면 좋다**" [11:09] (수식 유도는 생략, 개념: 벡터를 위치에 따라 돌린다 / concat과 효과 같고 학습이 더 잘 됨).
- RoPE 정렬: "같은 시간의 비디오·오디오 토큰은 똑같은 회전" [12:49~14:05], "하지 않으면 생성된 비디오가 오디오에 잘 맞지 않더라" [14:05].
- Motion-aware Loss: "원래 항이 왜 필요하죠?" -> 움직임이 없으면 추가 항이 0 [26:00]. 소리 큼 != 움직임 큼의 정정 [17:35].
- 과업 이름을 정확히 읽는 습관: 무엇이 입력이고 출력인지 [01:06].
- "중요하지 않다"고 한 것(우선순위 낮음): 텍스트=전 레이어/오디오=후반 레이어 [06:01], w 정의에 따른 식 표기 차이 [35:23], 렌더러 논문 이름 [~58:49].
- 명시적인 "시험에 나온다/꼭 외워라" 발언은 녹취에서 확인되지 않음. 수업 전 퀴즈 2가 실시됨(끝인사 [1:01:54])이나 녹음에 퀴즈 내용은 없음.

---

## 9. 자주 틀릴 만한 지점 (일, 개념 정리)

1. **off-sync는 오디오를 0으로 넣은 것이 아니다**: 오디오 cross-attention 레이어를 skip (p.9).
2. **Motion-aware Loss의 가중은 GT 프레임 latent 차이**로 계산한다. 예측이 아닌 정답 (p.8 "difference of ground truth frame latents").
3. **CFG의 w**: 슬라이드마다 (1+w)/-w 또는 (1-w)/w 표기. w 정의 차이일 뿐 같은 것 [35:23].
4. **MM-DiT는 cross-attention이 아니라 joint (self-)attention** [47:03].
5. **JAM-Flow의 모션은 keypoint -> 렌더링**: 아키텍처 입력에 비디오가 없다 [1:00:05]. 입은 21개 중 4개 keypoint.
6. **오디오는 mel-spectrogram으로 생성**하고 vocoder(Vocos)로 파형 복원 [57:21].
7. Syncphony에서 **시간 해상도 차이**는 RoPE가 아니라 data loader/인코더가 구간을 맞추고, 표현 공간 차이는 linear(projector)가 맞춘다 [20:28~22:29].

---

## 10. 용어 정리

| 용어 | 정의 |
|---|---|
| A2V / Audio-to-Video | 오디오(+텍스트) 조건으로 시간 동기화된 비디오 생성 |
| V2A | 비디오로부터 오디오 생성 (CycleSync가 재구성에 사용) |
| Sync(동기화) | 오디오 사건(시작/끝/피크)과 영상 속 움직임의 시점 일치 |
| Cross-attention | Q=생성 대상, K/V=조건 (한 방향) |
| Joint attention | 두 모달리티 토큰을 이어 붙여 한 번에 self-attention (양방향) |
| RoPE | Rotary Positional Embedding. 위치에 따라 feature 벡터를 회전 |
| Aligned RoPE | 오디오/모션 토큰의 시간 위치를 정규화해 길이가 달라도 정렬 (JAM-Flow) |
| Motion-aware Loss | 인접 GT 프레임 latent 차이로 가중하는 추가 flow matching 항 |
| Audio Sync Guidance | full 모델과 오디오 레이어 skip 모델의 속도 선형결합 |
| Classifier guidance | 별도 분류기의 gradient로 생성 방향 유도 |
| Classifier-free guidance | 조건/무조건 모델 출력의 선형결합 (암묵적 분류기) |
| CycleSync | V2A 재구성의 피크 타이밍으로 측정하는 sync 지표 |
| MM-DiT | 텍스트-이미지용 multimodal diffusion transformer, joint attention |
| Selective Fusion | 레이어 절반만 joint attention, 나머지는 모달리티 전용 |
| Asymmetric masks | 모션=local, 오디오=global attention 마스크 |
| Inpainting loss | 마스크된 토큰에만 flow matching loss, 보이는 토큰은 조건 |
| Mel-spectrogram | 시간 x mel 주파수 bin의 소리 세기 표현. 생성 후 vocoder로 복원 |
| Vocos / LivePortrait | 슬라이드 p.35의 오디오 디코더(vocoder) / keypoint->얼굴 비디오 렌더러 |
| Keypoint | 얼굴 랜드마크 좌표. 21개 중 입 4개 사용 (p.40) |
| Velocity | flow matching에서 학습되는 벡터장 (u_t, v_theta) |

---

## 이 덱의 시험 포인트

1. **기존 A2V의 두 한계**: (a) magnitude 기반 — 소리 크기 != 움직임(책상 치기: 멈추는 순간에 소리); (b) audio-to-text projection — 텍스트와 비디오는 시간축 비공유라 간접적. 1-to-1 대응 아님(lions roaring).
2. **Syncphony 구조**: 사전학습 비디오 DiT(초반 freeze/후반 학습) + audio cross-attention(Q=video, K/V=audio) + **시간 정렬 RoPE**(같은 시간 = 같은 회전, 25fps -> 0.04초 chunk). RoPE 없으면 sync 붕괴.
3. **RoPE 개념**: concat 대신 feature 회전(10/20/30도), 학습이 더 잘 됨, 점수는 상대 위치의 함수(일).
4. **Motion-aware Loss 식**과 이유: L = FM + lambda sum || (v_hat^(l) - v^GT(l)) (.) (z^GT(l) - z^GT(l-1)) ||^2. 원래 항을 남기는 이유 = 정지 구간에서 추가항이 0. lambda = 1. 효과: 소리 끝난 뒤 움직임 지속 방지.
5. **Audio Sync Guidance**: (1+w) v_full - w v_off-sync, off-sync = 오디오 레이어 skip(0 입력 아님). CFG와의 대응표. w=3 예시 계산 가능해야 함.
6. **CFG 유도**: p(c|z) = p(z|c)p(c)/p(z) -> log 후 gradient 차 = 조건 - 무조건 -> 선형결합; 무조건 입력 = 빈 문자열.
7. **CycleSync**: A2V -> V2A 복원 -> 피크 위치 비교. 상관 0.486 vs 기존 0.043 / -0.623 / -0.625. 표 8에서 CycleSync만 Syncphony > Pyramid Flow 순위 재현.
8. **JAM-Flow**: joint audio-and-motion, flexible inputs. MM-DiT(joint self-attention), **selective fusion**(N/2 joint + N/2 modality-specific), **aligned RoPE**(시간 정규화), **asymmetric masks**(모션 local / 오디오 global, 이유: 텍스트-오디오 정렬 위치 불명), **inpainting loss**(마스크 위치만 flow matching, L = L_audio + L_motion).
9. **표현**: 오디오=mel-spectrogram -> Vocos; 모션=keypoint(21개 중 입 4개) -> LivePortrait. 아키텍처에 비디오 픽셀이 들어가지 않음.
10. **Syncphony vs JAM-Flow**: 단방향 조건 생성 vs 양방향 joint 생성; cross-attention vs joint attention; guidance/CycleSync는 Syncphony 소속.
