
## 2. Syncphony 개요: 구조와 시간 정렬 (슬라이드 p4-5)

### 2.1 Syncphony가 하는 일 (강의)

교수는 먼저 입력과 출력만으로 설명했다: 왼쪽 아래에 "강아지가 짖는다"라는 텍스트와 "월월월" 소리가 입력으로 들어가고, 네트워크를 거쳐 비디오가 나온다. flow matching 계열이라면 노이즈 비디오가 입력으로 들어가 노이즈를 걷어 낸 깨끗한 비디오가 되는 것이고, 거기에 **텍스트와 소리가 조건으로 함께 들어간다**. 오디오는 생성하지 않는다. "소리 없이 비디오만 생성하면 돼요. 소리는 입력으로 들어가는 거고 비디오만 생성해서 소리랑 그냥 합치는 겁니다" (강의).

### 2.2 전체 구조 그림 (p4)

![p04 Overview of syncphony. 왼쪽: 입력과 Diffusion Transformer(Early/Later Blocks), 아래: Text Encoder와 Audio Encoder/Projector, 오른쪽 위: Audio cross-attention with Audio RoPE 확대](figures/09_p04.png)

슬라이드 글(슬라이드):

- apply **cross-attention with RoPE** to enable direct audio-video mapping.
  - Without RoPE, temporal sync collapses. RoPE is essential for alignment.
- build a synchronized audio-to-video pipeline on top of a **pretrained video backbone**.

#### 2.2.0 확대해서 다시 읽기 (200 dpi 크롭)

![p4 확대: Syncphony 전체 구조 (슬라이드 p4를 200 dpi로 잘라 낸 것)](figures/09_p04_crop_a.png)

작은 글씨까지 확대한 그림에서 상자를 왼쪽부터 짚어 보자. 큰 흐름은 한 문장이다. **"이미 만든 영상 조각(또는 첫 프레임)과 새 노이즈를 합쳐 사전학습된 영상 DiT에 넣고, 텍스트는 모든 블록에, 오디오는 뒤쪽 블록에만 넣어, 나온 결과를 다시 다음 조각의 입력으로 쓴다."** 이미 요리를 잘하는 요리사(사전학습된 DiT)에게 "박자에 맞춰 썰어 달라"는 새 요청 하나만 가르치는 것과 같다. 눈여겨볼 것은 눈송이(freeze, 얼려 둠)와 불꽃(학습(training), 새로 배움) 아이콘의 **분포**다. 새로 만든 것은 오디오 쪽(Audio Projector와 Later Blocks 안의 오디오 cross-attention 층)뿐이고, 나머지 인코더와 앞쪽 블록은 얼려 있다. 배울 것이 적으므로 AVSync15 학습 영상 1,350개 수준의 작은 데이터(논문 I.1)로도 학습이 된다. 또 DiT 큰 사각형으로 들어오는 화살표 색이 다르다. 회색(텍스트)은 DiT 전체로, 주황(오디오)은 Later Blocks로만 들어간다. 이 **입구의 차이**가 "텍스트는 장면 전체, 오디오는 움직임의 타이밍"이라는 역할 분담(2.2.3절)의 그림 근거다.

| 라벨 | 의미 | 상태 |
|---|---|---|
| Previous Latents (or First Latent) | 앞서 만든 영상 latent들. 첫 구간에서는 입력 첫 프레임의 latent | 입력 |
| concat(+) | 이전 latent와 새 노이즈 latent를 이어 붙임 | 연산 |
| Noisy Latent | 이번 구간에서 새로 만들 부분의 시작점(노이즈) | 입력 |
| Diffusion Transformer(빨간 큰 사각형) 속 Early Blocks (x N), 눈송이 | 앞쪽 블록. 외형과 공간 구조 담당 | **freeze** |
| Later Blocks (x M), 불꽃 | 뒤쪽 블록. 움직임의 시간적 정교화 담당. 주황 층(오디오 cross-attention)이 여기에만 있다 | **학습(training)** |
| Text Encoder, "dog barking", 눈송이 | 텍스트 임베딩(embedding) | freeze |
| Audio Encoder, 눈송이 | 오디오 파형 -> feature | freeze |
| Audio Projector, 불꽃 | feature를 DiT의 공간으로 보내는 층 | **학습(training)** |
| Denoised Latent | 노이즈가 제거된 다음 영상 latent. 위의 초록 화살표로 "Previous Latents"에 되먹임 | 출력 |
| 범례 빨간 박스: Audio Cross-attention Layer | 새로 추가된 층(전체 구조에서 유일한 새 층) | 학습(training) |

> 슬라이드 그림 속 Later Blocks 안의 층 순서는 "연두(Joint self-attn) / 주황(Audio cross-attn) / 회색(FFN)"으로 그려져 있다. 논문 본문은 **audio cross-attention 층을 joint self-attention 층 앞에** 둔다고 적는다(논문 3.1절: "we insert a cross-attention layer before the joint self-attention layer in the later blocks"). 즉 한 블록 안에서 영상 토큰은 **먼저 오디오를 본 뒤**, 텍스트와 함께 joint self-attention으로 섞이고, 마지막에 FFN을 지난다(논문).

#### 2.2.1 그림의 상자와 화살표를 하나씩 읽기 (슬라이드 이미지)

| 번호 | 그림에서 보이는 것 | 의미 |
|---|---|---|
| 1 | **Previous Latents (or First Latent)**: 겹쳐 쌓인 강아지 이미지 | 이미 만들어진 이전 영상 latent들. 첫 구간에서는 **입력 첫 프레임**을 인코딩한 latent가 이 자리에 온다 |
| 2 | **concat(+)** 기호 | 이전 latent와 새 노이즈를 이어 붙인다 |
| 3 | **Noisy Latent**: 회색 노이즈 이미지 | 이번에 새로 만들어야 하는 부분의 시작점(노이즈) |
| 4 | **Diffusion Transformer**(빨간 큰 사각형): 안쪽에 **Early Blocks (x N)** 과 **Later Blocks (x M)** | 노이즈 제거 네트워크. 왼쪽 Early Blocks에는 **눈송이(freeze)**, 오른쪽 Later Blocks에는 **불꽃(학습(training))** 아이콘 |
| 5 | **Text Encoder**(눈송이), 입력 "dog barking" | 텍스트를 임베딩(embedding)으로. **freeze**. 회색 선이 DiT로 이어진다 |
| 6 | **Audio Encoder**(눈송이), 입력 오디오 파형 | 파형을 오디오 feature로. **freeze** |
| 7 | **Audio Projector**(불꽃) | 오디오 feature를 DiT가 쓰는 공간으로 보내는 학습층. **주황색 화살표가 Later Blocks로만** 간다 |
| 8 | **Denoised Latent**: 강아지 이미지 | DiT 출력. 노이즈가 제거된 다음 영상 latent |
| 9 | 맨 위 초록 선 **Auto-regressively generate next latent** | 출력을 다시 Previous Latents 자리로 되먹여 **다음 구간**을 만든다 |
| 10 | 범례: **Joint Self-attention Layer**(연두), **Audio Cross-attention Layer**(주황, 빨간 박스로 강조), **Feed Forward Layer**(회색) | 블록 안 층의 종류. Early Blocks는 (연두 + 회색), Later Blocks는 (연두 + **주황** + 회색) 구성으로 그려져 있다 |
| 11 | 오른쪽 위 작은 그림 **(a) Audio Cross-attention with Audio RoPE** | 아래 2.4절에서 자세히 풀이 |

그림에는 텐서 shape가 적혀 있지 않다(슬라이드에 shape 없음).


### 2.2.1b 논문의 도식 (Figure 3)으로 확인하기

![Syncphony 논문 Figure 3. (a) Audio cross-attention with Audio RoPE, (b) Audio Sync Guidance. 출처: Song et al., 2025](figures/09_paper_syncphony_fig3.png)

(a)는 아래 2.4절에서, (b)는 4절에서 자세히 본다. 슬라이드 p4 오른쪽 위와 p9 그림이 이 논문 그림을 그대로 가져온 것임을 알 수 있다.

**지금 이 그림에서 확인할 것 네 가지.**

1. **(a)의 세 갈래**: 영상 latent {z_0, ..., z_l}(초록 겹친 네모)는 Linear -> RoPE -> Query가 된다. 오디오 세그먼트 {A_0, ..., A_l}(노란 직사각형 겹침)는 두 갈래로 갈라져 한쪽은 Linear -> **Audio RoPE**(노란 상자) -> Key, 다른 쪽은 Linear -> Value가 된다. 색은 초록 = 영상, 노랑 = 오디오이고, RoPE 상자 안의 색은 "그 RoPE를 받는 쪽의 색"이다. 영상용 RoPE와 오디오용 RoPE는 **이름만 다른 같은 규칙**(같은 시각 = 같은 각도)이다. 다른 점은 입력 위치 번호를 만드는 방식뿐이다. 영상은 (l, h, w) 좌표를, 오디오는 보간한 시간 인덱스를 쓴다(2.4.1절).
2. **세그먼트 개수의 표기**: 영상 쪽은 z_0부터 z_l까지 l + 1개이고 오디오도 A_0부터 A_l까지 같은 개수다. 곧 **영상 latent 하나마다 오디오 세그먼트 하나**가 짝이다. 각 A_l은 오디오 feature 여러 개의 묶음이므로 영상 칸 수보다 오디오 feature 수가 훨씬 많아도 문제없다.
3. **(b)의 두 줄**: 위 줄 Full model은 회색 상자(Joint Self-attention Layer) 6개와 주황 상자(Audio Cross-attention Layer) 2개가 **섞여** 있다(회색 4개, 주황, 회색, 주황, 회색의 순서). 아래 줄 Off-sync model은 같은 배열에서 주황 두 자리만 점선 SKIP 상자다. 두 줄의 출력 라벨은 ε_θ(z_l^t)와 ε_θ^off-sync(z_l^t)이고, 각각 **(1 + w)** 와 **-w** 가 붙어 합쳐져 ε~_θ^w(z_l^t)가 된다. 그 오른쪽에 한 단계 노이즈가 덜한 z_l^(t-1)(강아지 얼굴)이 나온다.
4. **표기 차이**: 논문은 velocity 대신 노이즈 예측 ε로 쓰고, 슬라이드 p9는 v로 다시 적었다. 둘은 같은 구조의 다른 표기(flow matching의 v와 diffusion의 ε)다.

이 그림은 한 장에 구조(a)와 추론(inference) 기법(b)이 모두 있어서, 이 장의 Syncphony 부분 전체의 요약도로 삼을 만하다.

### 2.2.1c 블록별 데이터 흐름과 설계의 이유

아래 도식은 슬라이드 p4를 **텐서 모양**과 함께 다시 그린 것이다. 슬라이드에는 shape가 없으므로 기호로만 썼고, 실제 크기는 논문이 명시하지 않아 확인 불가다.

![Syncphony 블록 도식: freeze/학습, 오디오가 들어가는 위치, 자기회귀 되먹임 (일: 직접 그린 도식)](figures/09_diag_syncphony_blocks.png)

**그림 읽기.** 색은 역할을 뜻한다. 파랑 = 영상 latent 계열(왼쪽 위 두 상자: 이전 latent z_prev, 노이즈 latent z_t [T_lat, H', W', C]), 보라 = 텍스트, 주황 = 오디오 경로(왼쪽 아래 두 상자와 오른쪽 큰 주황 사각형 Later Blocks), 회색 = 중간 연산이다. 데이터는 **왼쪽 위에서 시작해 시계 방향으로** 흐른다. 이전 latent와 노이즈 latent가 concat -> patchify를 거쳐 토큰열 [N_v, D]가 되어 Early Blocks x N(freeze)로 들어가고, 여기에 보라 화살표로 텍스트 토큰이 합류한다. Early Blocks가 끝나면 아래의 Later Blocks x M(학습(training))로 내려간다. 주황 화살표는 오디오 파형(16 kHz) -> DenseAV 인코더(freeze) [L_a, D_a] -> Audio Projector(Linear, 학습) [L_a, D]를 거쳐 **Later Blocks에만** 들어간다. Later Blocks 안에는 순서대로 (1) audio cross-attention, (2) joint self-attention, (3) FFN이 있고, 이 사각형 글에 Q, K, V의 출처(Q = 영상 토큰 + RoPE(l, h, w), K = 오디오 세그먼트 + Audio RoPE(t_i), V = 오디오 세그먼트)가 적혀 있다. 그 오른쪽 상자가 velocity v_theta [N_v, D]이고, 30 step 적분을 거쳐 Denoised Latent가 되며, 맨 위 초록 선을 따라 **다음 구간의 "이전 latent"로 되먹임**된다. 오른쪽 위의 빨간 글은 추론할 때만 일어나는 일(ASG: Later Blocks의 audio cross-attention을 skip한 두 번째 순전파)이다. 아래 표는 상자 하나하나의 입력과 출력, 하는 일, 뺐을 때 일어나는 일을 정리한다. shape 기호(T_lat, H', W', C, N_v, D, L_a, D_a)는 이해용이며 실제 값은 논문에 명시되지 않았다(확인 불가). 눈여겨볼 것 하나: 오디오가 들어가는 화살표는 **한 방향**이다. 영상에서 오디오로 되돌아가는 화살표가 없다는 점이 9절 JAM-Flow의 양방향 구조와 대비된다.

| # | 블록 | 입력 -> 출력 | 하는 일 | 빼거나 바꾸면 |
|---|---|---|---|---|
| 1 | VAE 인코더 (freeze) | 첫 프레임 [380x640x3] -> latent z0 | 이미지를 latent로 압축. 외형 조건 | 외형을 만들어 내야 하므로 데이터가 적을 때 과적합(논문 I.1: AnimateDiff T2V 실험) |
| 2 | 텍스트 인코더(text encoder) CLIP + T5 (freeze) | 문장 -> [N_txt, D] | 의미("무엇이 일어나는가") | 의미적 지시가 사라진다 |
| 3 | concat + patchify | 이전 latent + 노이즈 latent -> 토큰 [N_v, D] | 이전 구간을 조건으로 다음 구간을 생성(자기회귀) | 구간 사이 연속성이 끊긴다 |
| 4 | Early Blocks x N (freeze, 0-7번) | 토큰 -> 토큰 | joint self-attention(텍스트+영상). Pyramid Flow의 앞쪽 블록은 **텍스트와 영상이 서로 다른 가중치(weights)**를 쓴다(논문 D.1.2). 외형과 공간 구조 담당 | 건드리면 사전학습된 화질이 망가진다. 블록 0-7을 건너뛰면 배경과 물체 구조가 크게 깨진다(논문) |
| 5 | 오디오 인코더 DenseAV (freeze) | 파형 16 kHz -> [L_a, D_a] | 영상과 연결 가능한 시간별 feature | 다른 인코더로 바꾸면 feature 공간이 달라 Projector를 다시 맞춰야 한다 |
| 6 | Audio Projector / W_K, W_V (학습(training)) | [L_a, D_a] -> [L_a, D] | 오디오 공간을 영상 DiT 공간에 맞춘다. **공간 차이를 맞추는 일은 RoPE가 아니라 이 Linear가 한다** | 없으면 q와 k의 내적이 의미를 갖지 못한다 |
| 7 | 오디오 세그먼트 선택 A_l (Delta=1) | 영상 latent l -> 오디오 feature 창 | 영상 칸마다 **자기 시각 근처의 짧은 창**만 본다 | 창을 넓히면 먼 시각 소리가 섞인다 |
| 8 | RoPE(영상) + Audio RoPE(오디오) | q, K에 회전 | 같은 시각이면 같은 각도 -> 점수 최대(2.4절) | 없으면 CycleSync 15.31 -> 14.41(논문 표 11) |
| 9 | Audio cross-attention (학습(training), Later Blocks 앞) | Q 영상, K/V 오디오 -> 영상 토큰 갱신 | 오디오 정보를 영상 토큰에 주입 | 없으면 "Pyramid Flow (fine-tuned)": CycleSync 12.34 vs 16.48(논문 표 1) |
| 10 | Joint self-attn + FFN, Later Blocks x M (학습(training), 8-23번) | 토큰 -> 토큰 | 텍스트, 영상을 섞고 움직임의 시간 구조를 정교화. 뒤쪽 블록은 텍스트/영상이 가중치(weights)를 **공유**한다(논문) | 블록 8-23을 건너뛰면 첫 프레임 외형은 유지되고 **움직임**만 영향받는다(논문) |
| 11 | 출력층 -> velocity(논문 식은 ε 표기) | 토큰 -> [N_v, D_out] | flow(denoising) 방향 예측. 30 step 적분 | - |
| 12 | VAE 디코더 + 오디오 합치기 | latent -> 영상 + 입력 오디오 | 오디오는 **생성하지 않고 그대로** 영상과 합친다 | - |

#### 2.2.2 한 번의 생성 구간에서 데이터가 흐르는 순서

1. 첫 구간: 입력 이미지를 VAE로 인코딩한 latent(그림의 First Latent)가 시작점이다. 이후 구간에서는 앞서 만든 latent가 이 자리에 온다(논문: 입력은 첫 프레임, 텍스트, 오디오 파형이다).
2. 이 latent와 **새 노이즈 latent를 이어 붙여(concat)** DiT에 넣는다.
3. 텍스트는 Text Encoder를 거쳐 DiT에 들어간다. 논문에 따르면 각 블록의 **joint self-attention이 텍스트 토큰과 영상 latent를 이어 붙인 시퀀스에서** 돌아간다(논문).
4. 오디오는 Audio Encoder -> Audio Projector를 거쳐 **Later Blocks의 audio cross-attention**에만 들어간다. 교수: 텍스트는 모든 레이어에, 오디오는 후반 레이어에만 들어가도록 설계했지만 "이건 중요한 건 아니라서 그냥 그런가 보다고 하시면 된다" (강의).
5. DiT가 velocity를 예측하고 이를 적분해 노이즈를 제거한다. 그 결과가 Denoised Latent다.
6. 이 출력이 **다음 구간의 Previous Latents**가 된다. 이렇게 이어 가며 긴 영상을 만든다(2.3절).
7. 마지막에 영상 latent를 디코딩하고 **입력 오디오와 합쳐서** 소리가 있는 영상을 낸다 (강의).

### 2.2.3 설계 선택이 뜻하는 것 (어느 조건이 어디에 더 영향을 주는가)

- **텍스트는 joint self-attention, 오디오는 cross-attention.** 텍스트 토큰은 영상 토큰과 **한 줄로 이어 붙어** 양방향으로 섞이고 **모든 블록**에 있다(뒤쪽은 가중치(weights)도 공유). 그래서 텍스트는 "장면 전체의 의미"에 넓게 영향을 준다. 반면 오디오는 **한 방향(오디오 -> 영상)**, **뒤쪽 블록**, **자기 시각 근처 창**으로만 들어간다. 오디오가 "무엇을 그릴지"가 아니라 "**언제 어떻게 움직일지**"에 영향을 주도록 의도한 배치다. 이 선택은 **움직임의 타이밍을 강조하고 외형 변화를 희생**한다.
- **Early Blocks freeze.** 사전학습된 화질, 장면 구조 능력을 그대로 보존한다. 대가로 오디오가 외형(예: 소리에 따라 물체의 모양이 달라지는 것)에 영향을 줄 길이 닫혀 있다.
- **영상은 오디오에 영향을 줄 수 없다.** 오디오는 입력일 뿐이므로 "영상이 이상해서 소리를 고치는" 일이 불가능하다. 이것이 9절 JAM-Flow의 양방향 구조와 대비되는 점이다.
- **sync 보장의 강도.** 시간 맞춤은 **학습된 attention과 RoPE의 부드러운 편향**으로만 얻는다. attention 마스크처럼 하드하게 "이 영역만 봐라"를 강제하는 장치는 없다(오디오 창 ±1칸은 예외적으로 하드한 창이다). 따라서 sync는 확률적이며 loss(3절)와 가이던스(4절)로 보강한다.

### 2.3 긴 영상은 autoregressive로 이어 만든다 (강의)

긴 이야기를 쓸 때 한 장씩 이어 쓰듯, 영상도 조각을 이어 만든다. 영상 모델은 5초 정도의 영상은 한 번에 만들 수 있지만 "한 100초짜리를 만들고 싶다면 한 번에 생성하기 어렵다. **메모리가 많이 든다.**" 그래서 한 번 만든 출력을 **다음 입력**으로 삼고, 거기에 다음 텍스트와 오디오를 붙여 또 만들고, 다시 연결해 또 만든다. 교수는 "월드 모델에서 autoregressive로 이어 만들던 방식"이라고 상기시켰다 (강의). 슬라이드 p4의 초록 되먹임 화살표가 이것이다.

**논문의 보충** (논문): 이 구조의 바탕은 **Pyramid Flow**라는 사전학습(pretraining) autoregressive diffusion transformer다. 이전 chunk와 텍스트 프롬프트를 조건으로 다음 chunk를 순차 생성한다. Syncphony는 380 x 640 해상도, 24fps, **최대 5초** 길이 영상을 만든다고 논문이 밝힌다. 즉 논문의 실험은 5초 이내 클립이며 "100초 영상"은 교수의 가정적 예시로 읽는 것이 안전하다(추정).

![Pyramid Flow의 temporal pyramid. (a) 각 단계에서 압축된 저해상도 history를 조건으로 삼는다. (b) 공간 pyramid에서는 외삽, 시간 pyramid에서는 내삽하는 위치 인코딩 (논문 Fig. 3, 출처: Jin et al., Pyramidal Flow Matching, ICLR 2025)](figures/09_paper_pyramidflow_fig3.png)

**위 그림 읽기 (논문, Pyramid Flow).** Syncphony가 물려받은 "자기회귀" 구조의 핵심이다. 두루마리 그림을 한 폭씩 이어 그리면서, 먼 과거의 폭은 흐릿한 축소본만 옆에 두는 것과 같다. (a) 가로로 긴 영상은 한 번에 만들지 않고 **한 구간(latent 한 칸)씩** 만든다. 새로 만들 구간(오른쪽 "Prediction")은 이전 구간들(왼쪽 "History condition")을 조건으로 삼는데, 먼 과거일수록 **해상도를 낮춰서(압축해서)** 넣는다. 해상도가 낮은 history는 토큰 수가 적어 계산이 가볍고, 먼 과거는 세부 외형보다 큰 의미만 필요하다는 관찰에 기반한다(논문). 학습(training) 때 history에 **작은 노이즈를 섞어** 자기회귀의 오류 누적을 완화한다(논문 식 16). (b)는 해상도가 서로 다른 history를 같은 위치 체계로 맞추는 위치 인코딩 방식이다. Syncphony는 이 backbone의 구조를 바꾸지 않고 오디오 cross-attention만 더했다. 또 Pyramid Flow의 첫 프레임은 이미지 조건처럼 작동하므로 T2V로만 학습했어도 이미지-to-영상이 가능하다(논문).

**주의**: Syncphony 논문은 이 backbone이 3D RoPE를 쓴다고 서술하나(D.1.1), Pyramid Flow 논문은 공간은 sinusoidal, 시간 축은 1D RoPE라고 적는다(논문). 두 서술이 완전히 일치하지 않는다. 세부는 확인 불가다.

### 2.4 Cross-attention과 Audio RoPE (p4 오른쪽 위)

슬라이드 p4 오른쪽 위의 작은 그림 (a)를 읽으면 다음과 같다(슬라이드 이미지).

- 왼쪽 열: **Video Latents {z_0, ..., z_l}** -> Linear -> **RoPE** -> **Query**
- 오른쪽 열: **Audio Segments {A_0, ..., A_l}** -> Linear -> **Audio RoPE** -> **Key**, 또 다른 Linear -> **Value**
- 세 흐름이 **Audio cross-attention** 상자로 모인다.

즉 **Q는 영상, K와 V는 오디오**다. 교수의 설명 (강의): 조건(텍스트나 오디오)이 들어갈 때는 주로 cross-attention을 쓰고, 생성될 비디오 부분이 Query, 조건이 될 쪽이 Key와 Value가 된다.


![p4 (a) 확대: Video Latents {z_0..z_l} -> Linear -> RoPE -> Query, Audio Segments {A_0..A_l} -> Linear -> Audio RoPE -> Key, 또 다른 Linear -> Value. 세 흐름이 Audio cross-attention으로 모인다 (슬라이드 p4 오른쪽 위, 200 dpi 크롭)](figures/09_p04_crop_b.png)

그림을 위에서 아래로 읽으면 이렇다(이 그림 전체가 논문 Fig. 3(a)와 같은 것이다). 먼저 **왜 이런 모양인가**를 짚자. 영상 토큰은 이미 joint self-attention으로 텍스트와 섞이고 있다. 오디오까지 같은 줄에 이어 붙이면 오디오 토큰 수만큼 시퀀스가 길어지고 "오디오의 어느 칸이 영상의 어느 칸에 대응하는가"를 구조로 지정할 수 없다. 그래서 오디오는 **별도의 cross-attention 층**으로 들어가, 질의하는 쪽(영상)이 필요한 칸을 가져가게 했다. 도서관에 비유하면 Query는 영상이 던지는 질문, Key는 책등에 붙은 라벨, Value는 책 내용이다. **Query 열**(초록 네모들 -> Linear -> **RoPE**)과 **Key 열**(노란 직사각형들 -> Linear -> **Audio RoPE**)은 위치에 맞는 회전을 받는다. **Value 열**(같은 오디오 세그먼트 -> 또 다른 Linear)은 **RoPE를 받지 않는다**. 세 열이 맨 아래 분홍 상자 Audio cross-attention에서 만난다. 위치 정보는 q와 k의 **점수 계산**에만 영향을 주고, 건네주는 내용(v)은 위치와 무관하다. 이는 RoPE의 일반적 사용법이다(일).

#### 2.4.1 "Audio Segments"가 의미하는 것 (논문)

영상의 한 칸이 오디오 전체를 듣는 것이 아니라 자기 시각 근처만 듣게 하는 장치다. 각 영상 latent z_l에 대해 대응하는 **오디오 세그먼트** A_l을 정의한다. 영상 인덱스 l을 오디오 인덱스로 옮기는 비율 alpha를 곱해 이웃 구간까지 포함한다: A_l = { a_i : i in [alpha(l - Delta), alpha(l + Delta)] }, Delta = 1 (논문). 즉 영상 latent 하나는 오디오의 **자기 시각 근처 짧은 창**만 본다.

RoPE 적용 순서(논문):

1. 영상 latent z_l에는 3차원 좌표 (l, h, w)를 준다(시간, 높이, 폭).
2. 오디오 세그먼트 안의 각 특징에는 [l - (Delta + 0.5), l + (Delta + 0.5)] 범위에서 **선형 보간한 시간 인덱스** t_i를 준다. 세그먼트 중심이 정확히 l이 되도록 한다.
3. q = W_Q z_l, K = {W_K a_i}를 만들고, q에는 RoPE(q, (l, h, w)), K에는 RoPE(W_K a_i, (t_i, 0, 0))를 적용한다.
4. softmax(q K^T / sqrt(d)) 로 가중치(weights)를 구해 W_V a_i 들을 가중합한다.

**토이 (일, 위 규칙의 적용 예)**: 결론부터 말하면 같은 시각 근처의 오디오가 가장 크게 반영된다. l = 4 이고 Delta = 1 이면 오디오 키의 시간 인덱스는 [2.5, 5.5] 사이에 있고 중심이 4.0 이다. 키가 시간 4.0 에 있으면 위치 차 0 이므로 RoPE 점수가 최대다. 2.5 나 5.5 에 있으면 위치 차 1.5 다. 회전각이 한 단위당 10도라면 cos(15도) = 0.966 으로 약간 낮다(기초 8의 단순화 가정). 

![오디오 세그먼트의 시간 인덱스 보간과 RoPE 점수 (일: 직접 그린 도식, 논문 D.2 규칙을 따른 토이)](figures/09_diag_audio_window.png)

위 그림은 위의 토이를 그림으로 그린 것이다. 위쪽 파란 상자가 영상 latent z0...z8, 빨간 z4가 지금 보는 칸이다. 그 아래 주황 눈금이 오디오 feature의 **보간된 시간 인덱스** t_i = [2.5, 5.5]이고 중심이 정확히 4.0이다. 아래 막대는 각 key와 z4 사이의 RoPE 점수(10도/단위 가정)다. **같은 시각(4.0)에서 최대**이고 양 끝(1.5 떨어짐)에서 cos 15도 = 0.966으로 약간 낮다. 점수 차가 크지 않다는 점이 중요하다. RoPE는 "같은 시각을 조금 선호하는 편향"을 주고, 실제로 누구를 더 볼지는 학습된 Linear(W_Q, W_K)가 정한다(일).

**α는 몇인가 (일: 계산, 논문은 값을 명시하지 않음 -> 추정).** 5초 영상이 latent 약 16칸이고 오디오 feature가 50 Hz라면 5초는 약 250개다. 그러면 영상 index를 오디오 index로 옮기는 α는 대략 250/16 = 약 15.6이고, Delta = 1이면 한 영상 latent는 오디오 feature 약 31개(약 0.62초) 창을 본다. 정확한 값은 확인 불가다.


#### 2.4.2 "같은 시간 = 같은 회전" (강의)

교수의 설명을 순서대로 정리한다.

- 비디오에 프레임이 여러 개 있다. 예시 그림에서는 4개이고, RoPE로 0번, 1번, 2번, 3번 위치를 준다.
- 그에 상응하는 **오디오 덩어리**도 있다. 영상이 25fps이면 0.04초 구간에 해당하는 첫 오디오 덩어리, 0.04-0.08초에 해당하는 두 번째 덩어리, ... 4개의 오디오 덩어리가 있고, **그 오디오 덩어리의 시간에 맞춰** RoPE를 똑같이 준다. 즉 같은 시간의 비디오 토큰과 오디오 토큰은 **같은 만큼 회전**한다.
- "비디오 피처를 첫 구간에서 10도 돌렸으면 오디오 피처도 첫 구간이니까 10도 돌립니다." 이렇게 해야 0초 부분 영상을 만들 때 0초 부분 오디오를, 1초 부분 영상을 만들 때 1초 부분 오디오를 따르게 된다.
- "이걸 하지 않으면 생성된 비디오가 오디오에 잘 맞지 않더라고요" (강의).

**왜 같은 회전이 sync로 이어지나 (강의 + 일)**: 학생이 "시간 차가 준다는 게 이해가 안 된다"고 질문했고 교수는 이렇게 답했다. 영상 feature와 오디오 feature가 같다고 가정해 보자. 같은 시각이면 같은 만큼 회전하므로 시곗바늘이 같은 각도를 가리키듯 q와 k의 **유사도가 최대**가 되고, 그래서 그 시각 오디오의 value를 **가장 많이 가져온다**. 실제로는 영상과 오디오의 feature가 서로 다른데, 이 차이는 RoPE가 아니라 **그 사이의 linear 층(행렬)** 이 맞춰 준다. 교수는 "여기는 비디오가 사는 공간이고 저기는 오디오가 사는 공간인데, 이 둘을 맞춰 주는 것은 어떤 linear가 와서 공통 공간으로 보내 주는 것"이라고 설명했다.

**역할 분담표 (강의 + 일)**

| 문제 | 누가 해결하나 |
|---|---|
| 시간 해상도가 다르다(영상 25fps, 오디오 44.1kHz) | data loader가 구간을 자르고, 영상 VAE와 오디오 인코더가 규칙에 따라 시간 단위 feature를 만든다 |
| 영상 feature와 오디오 feature의 공간이 다르다 | Linear/Projector(구조도의 Audio Projector, W_Q, W_K) |
| 같은 시각끼리 서로 가장 잘 보게 만든다 | RoPE (같은 시각 = 같은 위치 번호) |

#### 2.4.3 RoPE 없이는? (슬라이드 vs 논문)

슬라이드는 "Without RoPE, temporal sync collapses. RoPE is essential for alignment"라고 강하게 쓴다. 논문의 ablation 표에서 Audio RoPE의 효과는 AVSync15 기준 **CycleSync 14.41(없음) -> 15.31(있음)** 이다(논문). 숫자로 보면 "완전한 붕괴"가 아니라 의미 있는 개선이다. 논문 본문은 RoPE 없이는 "모션이 오디오 단서보다 앞서거나 뒤처지는 불일치가 자주 나타난다"고 설명한다(논문). 슬라이드의 "collapse"는 강조 표현으로 읽는 것이 안전하다(추정).

#### 2.4.4 질문 응답 요약 (강의)

학생이 "비슷한 데이터를 모아 준다고 하셨는데 어떤 특정한 loss로 하는 건가요?"라고 물었다. 교수의 답: 특별한 loss가 아니다. 보통 diffusion이면 denoising loss, flow matching이면 flow matching loss로만 학습하고, 그 loss를 줄이려면 linear가 잘 만들어져야 하므로 **linear가 잘 학습되기를 기대**하는 것이다. 이어지는 Motion-aware Loss도 "꼭 linear를 위한 것은 아니고 loss를 조금 더 고쳐 보자는 정도"라고 했다. 또 "요즘은 어떤 아키텍처가 loss를 특별히 더 잘 줄일 수 있다는 연구는 별로 안 되고 그냥 트랜스포머에 다 때려넣으면 잘 된다"고 덧붙였다 (강의).

### 2.5 사전학습(pretraining) backbone과 부분 학습(training) (강의)

교수: 파이프라인 전체를 처음부터 학습할 수도 있지만 요즘은 좋은 비디오 모델이 많다. 그래서 그런 모델의 DiT 부분을 **가져와 초기값으로 삼고** 거기서부터 학습한다. 그리고 얼음 표시(freeze)와 불꽃 표시(학습(training))가 있는데 **초반 레이어는 freeze, 후반 레이어만 학습**한다. 주황색 부분(오디오가 들어가는 층)은 오른쪽에 확대해 그려져 있고, 비디오 latent는 왼쪽에서 흘러 들어오고 오디오 세그먼트는 audio projector를 거쳐 들어와 **주황색에서 만난다**.

전사에서 backbone의 이름은 "와도 있고 호스머스도 있고"로 깨져 있어 확인할 수 없다 [교정 불가]. 논문은 backbone이 **Pyramid Flow**라고 명시한다(논문).


**논문이 알려 주는 숫자** (논문):

- Pyramid Flow의 transformer block은 24개다. 블록을 하나씩 건너뛰어 보는 **layer-wise 민감도 분석**을 했다(Figure 10, 11). 앞쪽 블록(0-7)을 건너뛰면 배경과 물체 구조가 크게 망가지고(외형 담당), 뒤쪽 블록(8-23)을 건너뛰면 첫 프레임의 외형은 대부분 유지되고 **움직임**만 영향을 받는다.
- 그래서 **마지막 16개 블록(8-23)만** 미세조정한다. 따라서 슬라이드 p4의 **x N = 8(0-7번), x M = 16(8-23번)** 으로 읽을 수 있다. 슬라이드에는 숫자가 없지만 논문의 서술과 정확히 맞는다(논문 D.1.2).
- 논문은 이 기능 분리가 구조와도 맞는다고 설명한다. 앞쪽 블록은 텍스트와 영상에 **별도의 attention 가중치(weights)**를 쓰고, 뒤쪽 블록은 **공유**한다(논문 D.1.2).
- 오디오 인코더는 **DenseAV**, 오디오 샘플링은 16 kHz, 텍스트 인코더(text encoder)로는 CLIP과 T5를 쓴다. 학습(training)은 RTX 3090 4장, 총 배치 32, 33,000 step에 34시간, 추론(inference)은 denoising 30 step, 5초 영상 생성에 최소 GPU 메모리 16 GB가 필요하다고 한다(논문 I.2).

![Syncphony 논문 Figure 10. 24개 transformer block을 하나씩 건너뛰고 I2V를 생성한 프레임 결과. 맨 위 None이 정상. 1-8번 블록을 건너뛰면 외형이 무너지고 9번 이후는 외형이 유지된다 (논문 Fig. 10, 출처: Song et al., 2025)](figures/09_paper_syncphony_fig10.png)

그림은 행마다 "그 블록 하나만 건너뛴 결과"의 프레임들이다. 기계에서 부품을 하나씩 빼 보며 어느 부품이 무슨 일을 하는지 알아보는 실험이다. 1-block, 2-block 행에서 배경 숲이 사라지거나 흐려지고, 8-block 행에서는 개의 모양이 크게 달라진다. 9-block 이후에는 처음 프레임의 개와 눈 덮인 배경이 정상(None)과 거의 같다. 이 결과가 "앞 8개 = 외형, 뒤 16개 = 움직임" 분할의 근거다. (그림의 라벨은 1부터 세므로 1-block = 0번 블록이다.)

**왜 이렇게 하나 (일)**: 이미 잘 만든 집은 그대로 두고 새로 낼 창문만 손보는 것과 같다. 사전학습된 시각 생성 능력(외형, 질감, 장면 구조)은 이미 훌륭하므로 건드리지 않고, 새로 들어오는 오디오 경로와 움직임 쪽만 적응시키면 **데이터가 적어도, 계산이 적어도** 학습할 수 있다.

**I2V backbone을 고른 이유** (논문): 논문은 T2V 모델 AnimateDiff에 같은 방법을 적용해 AVSync15(1,350개 학습(training) 영상)로 학습해 보았는데, 오디오에 맞는 움직임은 나왔지만 **과적합**되어 외형의 다양성이 부족했다고 한다. I2V 모델은 첫 이미지가 주어져 외형은 해결된 상태에서 **움직임 예측에만 집중**하므로 데이터가 적어도 덜 과적합된다는 설명이다(논문).

### 2.6 p5: 표준 loss만으로는 부족하다

![p05 Overview of syncphony(p4와 같은 그림) 위에 "Training with the standard diffusion loss alone does not yield good audio-motion synchronization" 박스가 덮임](figures/09_p05.png)

p5는 p4와 같은 그림 위에 주황색 박스를 덮은 슬라이드다(슬라이드 이미지). 박스의 문장: "Training with the standard diffusion loss alone does not yield good audio-motion synchronization." 교수는 "디노이징 로스나 플로우 매칭 로스 같은 걸 쓸 텐데 그냥 그런 로스들만 가지고는 싱크가 잘 안 맞았습니다"라고 했다 (강의). 그래서 **두 기술**이 등장한다: 학습(training) 때 Motion-aware Loss, 샘플링 때 Audio Sync Guidance(p6, 3-4절).

**논문이 왜 표준 loss가 부족하다고 보는가** (논문): MSE 계열 loss는 **정지 영역과 움직이는 영역을 똑같이** 취급한다. 화면 대부분이 가만히 있는 배경이라, 영상 전체 외형이 정답과 비슷하면 총을 쏘는 동작이 늦게 나오거나 약해도 오차가 낮게 나온다. 그러면 모델은 "싱크가 안 맞는 예측도 성공"이라고 학습해 버린다.

### 2.7 흔한 헷갈림

| 헷갈림 | 정리 |
|---|---|
| "오디오도 생성되나?" | 아니다. Syncphony에서 오디오는 **입력(조건)** 일 뿐이며, 생성한 영상에 입력 오디오를 합친다 (강의). |
| "RoPE가 시간 해상도 차이도 해결하나?" | 아니다. 구간 자르기는 data loader/인코더, 공간 차이는 linear, RoPE는 "같은 시각 = 같은 위치 번호"를 맞춘다 (강의). |
| "Early block도 오디오를 보나?" | 슬라이드 그림에서 오디오는 Later Blocks로만 간다(슬라이드 이미지). 교수는 이 배치가 중요하지 않다고 했다. |
| "Syncphony의 오디오는 텍스트처럼 모든 토큰에 섞인다?" | 아니다. 영상 latent 하나는 자기 시각 근처의 짧은 오디오 창만 본다(논문 Delta = 1). |

### 2.8 자기 점검 (2절)

1. Q. Syncphony의 Q, K, V는 각각 어디서 오나? A. Q = 영상 latent(Linear + RoPE), K = 오디오 세그먼트(Linear + Audio RoPE), V = 오디오 세그먼트(Linear) (슬라이드 p4 (a)).
2. Q. 25fps에서 프레임 4개의 RoPE 위치와 대응 오디오 구간은? A. 위치 0, 1, 2, 3 / 구간 [0, 0.04), [0.04, 0.08), [0.08, 0.12), [0.12, 0.16)초. 같은 위치 = 같은 회전각 (강의).
3. Q. 44.1kHz 오디오, 25fps 영상에서 프레임 하나당 오디오 샘플 수? A. 44,100 / 25 = 1,764 (일).
4. Q. freeze와 학습(training) 대상을 나열하라. A. Text Encoder, Audio Encoder, DiT Early Blocks = freeze(눈송이). Audio Projector, DiT Later Blocks = 학습(불꽃) (슬라이드 이미지).
5. Q. 긴 영상은 어떻게 만드나? A. 한 구간을 만든 뒤 출력을 다음 입력으로 되먹이는 autoregressive 방식 (강의).
6. Q. 영상 feature와 오디오 feature의 공간이 다른 문제는 누가 맞추나? A. RoPE가 아니라 linear/projector 층. 교수는 특별한 loss 없이 flow matching loss만으로 linear가 잘 학습되기를 기대한다고 했다 (강의).

### 2.9 설계 선택 요약: Syncphony 구조는 무엇을 강조하고 무엇을 희생하는가

| 설계 선택 | 의미 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|
| 사전학습(pretraining) I2V backbone (Pyramid Flow) | 외형은 첫 프레임과 backbone이 해결 | 화질, 적은 데이터로 학습(training) | 외형 다양성 조절(오디오가 외형을 바꾸지 못함) |
| Early Blocks freeze, Later Blocks 학습(training) | 외형 = 고정, 움직임 = 적응 | 움직임의 타이밍 | 외형 적응력 |
| 오디오는 cross-attention (한 방향) | 오디오는 조건, 영상은 결과 | 오디오 -> 영상의 직접 매핑 | 영상 -> 오디오 방향(예: 영상에 맞춰 소리 수정) |
| 오디오 창 ±1 latent 칸 | 국소 시간 대응 | 정확한 시점 일치 | 먼 맥락(수 초 단위 리듬, 반복 패턴은 history latent에만 의존) |
| Audio RoPE(같은 시각 = 같은 각도) | 시간 정렬 편향 | 시점 일치(소프트) | 하드 보장은 없음 |
| 텍스트는 joint self-attention | 장면 전체 의미 | 의미적 지시의 영향 폭 | - |
| 자기회귀 구간 생성 | 긴 영상을 메모리 안에서 | 길이 | 구간 경계의 오류 누적 가능 |

### 스스로 점검 (2절 보강)

1. Q. Later Blocks 안에서 audio cross-attention은 joint self-attention의 앞인가 뒤인가? A. 논문은 **앞**이라고 쓴다.
2. Q. 슬라이드 p4의 x N, x M 값은? A. N = 8(블록 0-7, freeze), M = 16(블록 8-23, 학습(training)). 논문 D.1.2로 확인.
3. Q. Value에도 RoPE를 거는가? A. 아니다. Query와 Key에만 건다(논문 식 9).
4. Q. 오디오 세그먼트가 보간된 시간 인덱스를 받는 범위는? A. [l - (Delta + 0.5), l + (Delta + 0.5)], Delta = 1이면 [l - 1.5, l + 1.5], 중심은 l.
5. Q. 텍스트와 오디오 중 모든 블록에 영향을 주는 것은? A. 텍스트(joint self-attn, 모든 블록). 오디오는 뒤쪽 블록의 cross-attention에만 들어간다.

---
