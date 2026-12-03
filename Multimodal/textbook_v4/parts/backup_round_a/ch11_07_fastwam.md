## 6. Fast-WAM: 학습은 joint로, 추론은 action only로 (슬라이드 p26-p34)

Fast-WAM(Yuan et al., Tsinghua/Galaxea AI, 2026, arXiv 2603.16666)의 제목은 "Do World Action Models Need Test-time Future Imagination?"이다. 기존 WAM의 이득이 (i) 학습 때의 영상 예측 목표에서 오는지, (ii) 추론 때 미래를 실제로 상상하는 데서 오는지가 **뒤섞여** 있어서 어느 쪽 덕인지 모른다고 지적하고, 둘을 **분리하는 실험**을 설계한다. 5절 끝의 p24-p25 주장을 이 논문이 검증한다.

### 6.1 학습: 첫 프레임만 조건으로 joint training (p26)

![p26 Fast-WAM: Joint Training (action conditioned on obs. + video denoising)](figures/11_p26.png)

(슬라이드 이미지) 부제는 `Fast-WAM (World Action Model) - Joint Training & Action only inference`. 왼쪽 `Joint Training` 그림만 나타나 있고 오른쪽 `Inference`는 제목만 있다(그림은 다음 쪽부터). 위 범례: 진한 상자 = GT(정답) 잠재 프레임/행동, 연한 상자 = 노이즈 낀 잠재 프레임/행동, 점선 `mask visibility` 상자 = **같은 점선 안의 토큰끼리 서로 본다**는 표시다. 그림은 **점선 영역이 두 개**다: 왼쪽 `Action conditioned on obs.`(행동 $a_{1..h}$와 $f_0$가 한 영역), 오른쪽 `Video Denoising`($f_{1..h}$가 한 영역). 가운데 `Action DiT`와 `Video DiT`가 겹쳐 있는 것은 두 상자가 attention을 **공유**함을 뜻한다. 아래 글: "Initial observation만 condition으로 가지고 joint training".

**학습 입력(논문 3.2절)**: 토큰을 세 그룹으로 나눈다.
1. **깨끗한 첫 프레임 잠재 $f_0$**: "공유 시각 앵커".
2. **노이즈 낀 미래 영상 잠재 $f_{1..h}$**: **학습 때만** 쓴다(영상 모델링 목표).
3. **행동 토큰 $a_{1..h}$**(노이즈 낀 것): Action expert가 처리.

**손실(논문 식 5-9).** 정답 $y$(행동 chunk 또는 미래 영상 잠재)에 노이즈 $\epsilon\sim\mathcal N(0,I)$를 섞어

$$y_t=(1-t)\,y+t\,\epsilon,\qquad \mathcal L_{FM}(y)=\mathbb E\,\big\|f_\theta(y_t,t,o,l)-(\epsilon-y)\big\|_2^2$$

로 속도를 맞힌다. 행동 손실 $\mathcal L_{act}=\mathcal L_{FM}(a_{1:H})$, 영상 손실 $\mathcal L_{vid}=\mathcal L_{FM}(z_{1:T})$(미래 프레임의 VAE 잠재)이고 전체는

$$\mathcal L=\mathcal L_{act}+\lambda\,\mathcal L_{vid}$$

이다($\lambda$: 두 학습의 균형 가중치. 값은 확인 불가). **규약 주의**: pi0는 $A^\tau=\tau A+(1-\tau)\epsilon$이라 $\tau=0$이 노이즈지만, Fast-WAM은 $t=0$이 데이터, $t=1$이 노이즈이고 타깃이 $\epsilon-y$(pi0는 $A-\epsilon$)로 **부호가 반대**다. 기초 6의 토이 $A=(0.5,-0.2)$, $\epsilon=(0.1,-0.4)$에서 같은 점 $(0.22,-0.34)$를 pi0는 $\tau=0.3$으로, Fast-WAM은 $t=0.7$로 부르며 타깃은 $(0.4,0.2)$ 대 $(-0.4,-0.2)$다(일). 같은 직선을 반대 방향으로 읽을 뿐이다. 학습 설정: AdamW, lr $1\times10^{-4}$, weight decay 0.01, cosine, 혼합 정밀도, gradient clip 1.0. $t$는 Wan2.2를 따라 logit-normal 분포에서 뽑는다(논문 4.1절).

### 6.2 추론 1단계: 첫 프레임을 비디오 백본에 한 번만 통과 (p27)

![p27 Fast-WAM inference 1: initial condition을 video backbone에 넣어 KV cache (생성 X)](figures/11_p27.png)

(슬라이드 이미지) 오른쪽에 `Inference` 그림이 나타난다. 빨간 점선 상자가 왼쪽 부분 `1. Single Forward Pass`: `Video DiT`에 $f_0$ 하나만 들어간다. 오른쪽 점선 상자에는 `KV Cache`를 받는 `Action DiT`와 노이즈 낀(빗금) $a_1\dots a_h$가 있다. 그림 아래 라벨: "(C) Ours: Action prediction without attending future video. Video prediction only as objective." 슬라이드 설명: "Inference: 1. initial condition을 video backbone에 넣어서 video token을 KV Cache (**생성 X**)".

핵심은 **"생성하지 않는다"**다. 영상은 flow matching이라 원래 여러 번 forward해 denoise해야 한다. 그것을 **한 번의 forward**로 대체한다. 이때 얻는 것은 영상이 아니라 Video DiT 각 층의 **K/V(첫 프레임에 대한 내부 표현)**뿐이다.

### 6.3 추론 2단계: 캐시된 영상 토큰을 읽으며 행동만 denoise (p28)

![p28 Fast-WAM inference 2: 행동이 denoise되는 동안 cache된 video token을 self-attn (shared attn)](figures/11_p28.png)

(슬라이드 이미지) 이번에는 빨간 점선이 오른쪽 `2. Denoise Action` 상자로 옮겨 간다. 슬라이드 설명(원문 오타 "shard attn"은 shared attn): "Inference: 2. action이 denoising 될 때 cache된 video token을 self-attn(shared attn)하면서 action을 generation".

![p28 crop Fast-WAM 추론](figures/11_p28_crop_a.png)

(슬라이드 이미지 확대) 행동은 순수 노이즈($a_1..a_h$ 빗금)에서 시작해 Action DiT에서 **10번** denoise된다(논문 4.1절). 매 step마다 **같은 캐시**(첫 프레임의 K/V)를 읽는다. 캐시된 영상 토큰의 K/V는 행동 step마다 달라지지 않으므로 pi0의 KV cache와 같은 원리다. 교수도 "액션 DiT가 생성할 때 각 타임스텝에 맞는 비디오 DiT 피처가 필요할 것 같은데 그럴 필요가 없이 **캐시한 것 한 번만** 가져다 쓸 수 있다는 게 되게 중요하다"고 강조했다(🎓 강의 메모).

**추론 절차(요약)**: (1) 현재 카메라 이미지(여러 카메라를 하나로 이어 붙임)를 VAE로 인코딩 → $f_0$. (2) Video DiT에 $f_0$(+ T5 글 cross-attention)를 한 번 forward → K/V 캐시. (3) 행동 노이즈에서 시작해 Action DiT를 10 step 돌린다(각 step이 캐시를 읽음). (4) 행동 chunk 32개를 낸다.

### 6.4 구조와 attention mask: 5 x 5 행렬 읽기 (p29)

![p29 Fast-WAM 구조와 학습/추론 mask](figures/11_p29.png)

(슬라이드 이미지) 슬라이드 설명: "Training 할 때, action들은 $f_0$ (initial observation)만 attend 하도록 한다. (inference 할 때 $f_1,\dots,f_h$가 없으므로)". 왼쪽이 모델 구조 (a), 오른쪽이 mask (b)다. 빨간 점선은 학습 mask의 `행동 행 x 미래 영상 열` 영역(비어 있음)을 강조한다.

![p29 crop 구조 (a)](figures/11_p29_crop_b.png)

(슬라이드 이미지 확대, 논문 Fig. 2a) 구성: 아래 왼쪽 `Current Frame` 이미지와 미래 프레임들이 `VAE Encoder`를 거쳐 $f_0$(진한 파랑, 깨끗함)과 $f_1\dots f_h$(연한, `noise`가 더해짐)가 된다. 아래 오른쪽 `Action Chunk`(노란 곡선)는 `Action Encoder`를 거쳐 $a_1\dots a_h$(+ `noise`)가 된다. 이들이 `Video DiT`(왼쪽 큰 상자)와 `Action DiT`(오른쪽 상자) 안에 점선으로 묶여 있다(mask visibility). 왼쪽 `Text Encoder`("Fold the cloth")에서 나오는 화살표 `cross-attn`이 **점선 전체(모든 토큰 그룹)**로 들어간다. 위로는 미래 (잠재) 프레임 $f_{1..h}$와 행동 chunk가 출력된다.

![p29 crop 마스크 (b)](figures/11_p29_crop_a.png)

(슬라이드 이미지 확대, 논문 Fig. 2b) **5x5 학습 mask**: 열(key) $f_0,f_1,f_h,a_1,a_h$, 행(query) 같은 순서. 칠해진 칸 = 볼 수 있음.

- $f_0$ 행: 오직 $f_0$만(자기 자신 그룹). **깨끗한 첫 프레임은 다른 어떤 토큰도 보지 않는다.**
- $f_1, f_h$ 행: $f_0, f_1, f_h$ (미래 영상끼리는 양방향 + 앵커 $f_0$).
- $a_1, a_h$ 행: $f_0, a_1, a_h$ — **미래 영상 열은 비어 있다**(빨간 점선). 행동은 앵커와 행동끼리만 본다.

**추론 mask**는 $3\times3$이다($f_0,a_1,a_h$): $f_0$는 자기만, 행동은 $f_0$와 행동끼리. 학습 mask에서 미래 영상 열을 지우면 정확히 추론 mask가 된다.

![fastwam_mask Fast-WAM의 학습/추론 mask (토큰 수준 토이)](figures/11_diag_fastwam_mask.png)

(일: 직접 그린 도식) 프레임당 토큰 2개, 미래 프레임 2개, 행동 3개로 줄여 토큰 수준에서 그린 mask다. 오른쪽 5x5 그룹 표현의 허용 칸은 학습 13/25, 추론 7/9다(일 계산: 학습 $1+3+3+3+3=13$, 추론 $1+3+3=7$).

**왜 이 mask가 핵심인가 (설계의 의미).**
1. **학습-추론 일치.** 만약 행동이 학습 때 미래 영상 $f_{1..h}$를 봤다면, 추론 때(미래 영상이 없는 상태)는 **학습 때와 다른 입력**을 받는 셈이 되어 성능이 무너진다. 그래서 학습 때부터 행동이 미래 영상을 **못 보게** 막는다. 한편 미래 영상 $f_{1..h}$는 학습에서 $f_0$와 서로를 보며 **영상 목표**를 채운다. 행동이 못 보는 영상 branch가 학습에 **보조 손실의 gradient**를 흘려 주는 구조다.
2. **$f_0$가 다른 토큰을 보지 않는 이유(추정).** $f_0$의 내부 표현이 학습 때나 추론 때나 **똑같이 $f_0$ 자신만으로 계산**되려면 다른 토큰(미래 영상)을 봐서는 안 된다. 그래야 추론 때 한 번 계산한 K/V를 행동이 읽는 것과 학습 때 읽던 K/V가 같은 함수의 결과가 된다. 논문은 "clean first-frame tokens do not attend to any other tokens"라고 쓴다(3.2절).
3. **글은 cross-attention.** 모든 토큰 그룹이 T5 글 임베딩에 cross-attention한다(3.2절). pi0처럼 글이 같은 토큰 열 안에 들어가지 않는다. 글이 **조건 입력**으로 모든 층에서 영상, 행동 양쪽에 영향을 준다. 이 선택은 "글 이해를 별도 모델(T5)에 맡기고 영상 백본은 시각 동역학에 집중"하게 한다(추정).

![fastwam_fig2 Fast-WAM 구조와 mask (논문 Fig. 2)](figures/11_paper_fastwam_fig2.png)

(논문: Fast-WAM, Fig. 2) 슬라이드 p29의 원본 그림이다.

### 6.5 블록별 모양 (논문 4.1절)

![fastwam_blocks Fast-WAM 블록과 수치](figures/11_diag_fastwam_blocks.png)

(일: 직접 그린 도식. 폭 3072, 30층은 Wan2.2-5B의 표준 구성으로 논문에 직접 적혀 있지 않아 추정) 수치(논문): 백본 **Wan2.2-5B**(비디오 DiT, 텍스트 인코더 T5, 비디오 VAE를 모두 재사용), 행동 expert는 같은 구조에 **은닉 폭 $d_a=1024$**로 **약 1B**, 전체 **6B**. 행동 horizon **$h=32$**. 영상은 시간적으로 **4배 축소**되어 chunk당 **9프레임**(= 첫 프레임 1 + 미래 8; 32개 행동을 4로 나눈 8프레임과 합이 맞는다, 일). **여러 카메라 이미지를 하나로 이어 붙인 후** VAE에 넣는다. 추론은 **10 denoising step**, CFG 1.0. 지연은 RTX 5090D V2 한 장에서 측정했다.

| 블록 | 입력 → 출력 | 하는 일 | 바꾸면 |
|---|---|---|---|
| VAE 인코더 | 카메라 이미지(이어 붙임) → $f_0$ 잠재 토큰 | 이미지를 압축 토큰으로 | - |
| Video DiT (Wan2.2-5B) | $f_0$ (+ 학습 때 노이즈 낀 $f_{1..8}$) → K/V (+ 영상 속도) | 세계의 동역학을 담은 표현을 만든다 | 비디오 사전학습이 없으면 prior 상실 |
| Action Encoder | 행동 chunk(32 x 행동 차원) + 노이즈 → 32 x 1024 | 행동을 토큰으로 | - |
| Action DiT (약 1B) | 행동 토큰 + 캐시된 K/V → 행동 속도 | 행동을 denoise | 크기를 줄이면 빠르나 용량 감소 |
| T5 + cross-attn | 지시 → 모든 그룹에 주입 | 글 조건 | - |

### 6.6 속도: "x4"의 정체 (p30)

![p30 그냥 WAM보다 x4 정도 더 빠르다](figures/11_p30.png)

(슬라이드 이미지) p29와 같은 그림이고 아래 문장만 바뀐다: "그냥 WAM(joint generation, IDM)보다 x4 정도 더 빠르다." 이 문장의 근거를 논문에서 찾았다.

- 초록(abstract): "It runs in real time with **190 ms** latency, **over 4× faster than existing imagine-then-execute WAMs**."
- 본문 4.3.3절과 Fig. 4: Fast-WAM **190 ms**, Fast-WAM-Joint **580 ms**, Fast-WAM-IDM **810 ms**(같은 GPU), 참고로 pi0.5는 180 ms다.

계산하면(일) $810/190=4.26$배, $580/190=3.05$배다. 따라서 슬라이드의 "x4"는 **IDM 변형(video-then-action)**에는 맞고 Joint 변형에는 약 3배다. 초록의 "existing WAMs" 문구는 이 두 변형이 대표하는 기존 패러다임을 묶어 말한 것으로 읽힌다(추정). v3에서 "Joint의 지연은 확인 불가"였으나 이번에 Fig. 4로 확인했다. 또 이 비교는 **같은 구현 틀 안의 변형끼리**(같은 백본, 같은 GPU)의 비교이지 원 논문 모델(LingBot-VA 등)의 직접 측정이 아니다.

![fastwam_fig4 실세계 수건 접기 결과와 지연 (논문 Fig. 4)](figures/11_paper_fastwam_fig4.png)

(논문: Fast-WAM, Fig. 4) 왼쪽: 성공률(세로)과 평균 완료 시간(가로, 짧을수록 좋음). 오른쪽: 지연. 오른쪽 막대의 값은 pi0.5 180, Fast-WAM 190, "w.o. video co-train" 190(구조가 같아 지연이 같다), Joint 580, IDM 810 ms다. 왼쪽 점의 위치(그래프에서 눈으로 읽은 근사값, 일): pi0.5(사전학습 있음) 성공률 약 1.0, Fast-WAM-IDM 약 0.9, Fast-WAM 약 0.75, Joint 약 0.7, pi0.5 w.o. pretrain 약 0.4, Fast-WAM w.o. video co-train 약 0.1. 본문은 **w.o. video co-train이 10%**임을 명시한다. 평가 과제는 Galaxea R1 Lite에서 60시간 원격조종 시연으로 학습한 **수건 접기 한 개**다. 즉 실세계 결과는 과제 하나이고 시도 횟수는 본문에서 확인하지 못했다.

### 6.7 결과 1: LIBERO 표와 co-training의 효과 (p31)

![p31 Joint(co) training >> test-time imagination: LIBERO 표](figures/11_p31.png)

(슬라이드 이미지) 제목 "Joint(co) training >> test-time imagination". 표는 논문 Table 2다. 열: 방법, Embodied PT(✓/✗), LIBERO의 네 묶음(Spatial, Object, Goal, Long)과 평균. 빨간 점선이 **Fast-WAM 변형 네 줄 중 위 세 줄**을 묶는다.

![p31 crop LIBERO 표](figures/11_p31_crop_a.png)

(슬라이드 이미지 확대) 표 값(%):

| 방법 | Embodied PT | Spatial | Object | Goal | Long | 평균 |
|---|---|---|---|---|---|---|
| OpenVLA | ✓ | 84.7 | 88.4 | 79.2 | 53.7 | 76.5 |
| pi0 | ✓ | 96.8 | 98.8 | 95.8 | 85.2 | 94.1 |
| pi0.5 | ✓ | 98.8 | 98.2 | 98.0 | 92.4 | 96.9 |
| LingBot-VA | ✓ | 98.5 | 99.6 | 97.2 | 98.5 | 98.5 |
| Motus | ✓ | 96.8 | 99.8 | 96.6 | 97.6 | 97.7 |
| **Fast-WAM** | ✗ | 98.2 | 100.0 | 97.0 | 95.2 | 97.6 |
| Fast-WAM-Joint | ✗ | 99.6 | 99.4 | 98.2 | 96.8 | 98.5 |
| Fast-WAM-IDM | ✗ | 98.8 | 97.8 | 97.8 | 97.6 | 98.0 |
| Fast-WAM w.o. video co-train | ✗ | 89.2 | 99.2 | 95.4 | 90.0 | 93.5 |

읽는 법과 검산(일): Fast-WAM 평균 $(98.2+100+97.0+95.2)/4=97.6$으로 표와 맞는다. 세 가지가 보인다.
1. **영상 co-training이 있느냐가 크다.** 같은 구조에서 영상 학습만 뺀 w.o. video co-train은 93.5로 Fast-WAM(97.6)보다 **4.1점** 낮고, 특히 Spatial(-9.0)과 Long(-5.2)에서 크게 떨어진다. Object는 거의 차이가 없다(-0.8).
2. **추론 방식 차이는 작다.** Fast-WAM(영상 생성 없음) 97.6, Joint 98.5, IDM 98.0으로 **0.4-0.9점** 차이다. LIBERO는 이미 천장(약 98%)에 가까워 이 차이가 우연인지 알기 어렵다. 2000번 시도에서 성공률 약 97.6%일 때 이항 근사 표준오차가 약 0.34점이므로(일), 1점 이내의 차이는 구분하기 어렵다.
3. 슬라이드 하단 결론(p31): "With co training >> W.O co training, Co-training variants끼리는 비슷함: **WAM의 gain은 대부분 co-training이다.**"

**RoboTwin에서도 같은 방향이다**(논문 표 1, 다음 절의 p34 표): Fast-WAM 91.8, Joint 90.6, IDM 91.3, w.o. video co-train 83.8(-8.0). 단, Joint/IDM보다 Fast-WAM이 오히려 **높다**.

### 6.8 같은 표, 다른 질문: Fast-WAM과 나머지의 차이는 무엇 때문인가 (p32)

![p32 Fast-WAM과 나머지(joint generation, idm)의 차이는 생성 단계가 아니라 video와 더 깊게 attend되기 때문](figures/11_p32.png)

(슬라이드 이미지) 같은 표에서 빨간 점선이 **Fast-WAM, Fast-WAM-Joint, Fast-WAM-IDM 세 줄만** 묶는다. 아래 문장이 바뀐다: "Fast wam과 나머지(joint generation, idm)의 차이는 생성 단계가 아니라, video와 더 깊게 attend 되어있기 때문에 얻는 gain이다 → **추가 실험은 없습니다. 그냥 주장**."

의미를 풀면: Fast-WAM이 Joint/IDM과 **성능이 비슷하거나 RoboTwin에서는 오히려 높은** 이유를 논문은 "영상 토큰과 더 깊게 attend하기 때문"이라고 설명하지만, 이 설명을 **직접 검증하는 실험은 없다**는 지적이다. 이 장에서도 논문 본문에서 이 문장을 검증하는 ablation을 찾지 못했다(확인 불가). 슬라이드의 이 문장은 논문이 아니라 **발표자의 평가**다.

🎓 강의 메모: 교수는 이 구간에서 Joint/IDM 변형과 Fast-WAM의 작은 차이를 놓고 "엄밀하지 않나요? 비디오랑 더 깊게 attend만 하면 이렇게 성능이 잘 나온다는 건 조금 약하다"는 취지의 의문을 제기했다. 전사에 숫자가 어긋난 곳이 있어 표의 값으로 대체했다.

### 6.9 결과 2: Embodied pretraining 없이도 충분하다 (p33)

![p33 Ours: 대규모 robot dataset으로 다시 training하지 않아도 충분히 좋다](figures/11_p33.png)

(슬라이드 이미지) 제목 "Ours: 대규모 robot dataset으로 다시 training 하지 않아도 충분히 좋다." 빨간 점선이 **Embodied PT 열 전체**와 **Average 열**을 묶는다. 아래 정의: "**Embodied PT: Pre-trained video backbone을 대규모 robot dataset으로 다시 training하는 작업**".

의미: 비디오 백본(Wan2.2)은 일반 영상으로 사전학습된 모델이다. LingBot-VA와 Motus 같은 모델은 그 위에 **대규모 로봇 데이터로 한 번 더 사전학습**(embodied PT)을 한다. Fast-WAM은 이 단계를 **생략**하고(✗) LIBERO 평균 97.6%를 얻었다. 이는 pi0(94.1), pi0.5(96.9)보다 높고 LingBot-VA(98.5), Motus(97.7)에는 조금 못 미치거나 비슷하다.

🎓 강의 메모: 교수는 "충분히 좋다는 건 더 잘하지는 않았다는 것, 비슷한 정도는 했다. 아무튼 프리트레인을 안 해도 되니까 이득"이라고 해석했고, pretrain을 쓴 경우와 안 쓴 경우의 격차가 큰 다른 모델들에 비해 그 격차를 거의 좁혔다는 점을 강조했다.

### 6.10 결과 3: RoboTwin 표와 "Embodied PT O/X 비교" (p34)

![p34 Ours 2: Fast WAM도 Embodied PT O/X 비교가 있었으면 더 좋았을 듯](figures/11_p34.png)

(슬라이드 이미지) 제목 "...충분히 좋다2". 표는 논문 Table 1(RoboTwin). 빨간 점선이 **Motus** 두 줄(`Motus`, `Motus from WAN2.2`)과 **LingBot-VA** 두 줄(`LingBot-VA`, `LingBot-VA from WAN2.2`)을 묶는다. 아래 한 줄: "Fast WAM도 Embodied PT O/X 비교가 있었으면 더 좋았을 듯".

![p34 crop RoboTwin 표](figures/11_p34_crop_a.png)

(슬라이드 이미지 확대) 표 값(Clean / Rand. / 평균):

| 방법 | Embodied PT | Clean | Rand. | 평균 |
|---|---|---|---|---|
| pi0 | ✓ | 65.92 | 58.40 | 62.2 |
| pi0.5 | ✓ | 82.74 | 76.76 | 79.8 |
| Motus | ✓ | 88.66 | 87.02 | 87.8 |
| Motus from WAN2.2 | ✗ | 77.56 | 77.00 | 77.3 |
| LingBot-VA | ✓ | 92.90 | 91.50 | 92.2 |
| LingBot-VA from WAN2.2 | ✗ | 80.60 | - | 80.6 |
| **Fast-WAM** | ✗ | 91.88 | 91.78 | 91.8 |

핵심은 점선의 두 쌍이다. Motus와 LingBot-VA는 **같은 모델에서 embodied PT를 뺀 행("from WAN2.2")이 각각 10점, 12점 가까이 낮다**(87.8 → 77.3, 92.2 → 80.6). Fast-WAM은 PT 없이 91.8로 **PT를 쓴 LingBot-VA(92.2)에 거의 닿는다.** 그래서 슬라이드는 "Fast-WAM은 pretraining이 없어도 된다"는 주장이 설득력이 있다고 본다. 그러나 **Fast-WAM 자신의 ✓/✗ 비교는 없다.** 즉 "Fast-WAM에 embodied PT를 더하면 얼마나 오르는가"는 알 수 없고, "from WAN2.2" 행의 학습 조건이 Fast-WAM과 얼마나 같은지(백본, 학습 step, 데이터)도 표만으로는 판단할 수 없다. 논문의 결론도 "대규모 사전학습 데이터와 모델 규모의 효과를 보는 것"을 향후 과제로 남긴다.

(필자 주: v3에서 Motus 논문의 같은 설정 수치가 Fast-WAM 표의 77.56과 다르게 보인다고 적었으나 이번에는 Motus 원문을 다시 대조하지 못했으므로 이 장에서는 Fast-WAM 논문의 표 값만 인용하고 그 차이를 확인 불가로 둔다.)

### 6.11 Fast-WAM의 한계와 주의

1. **영상 입력이 현재 프레임 하나($f_0$)뿐.** 과거 영상 이력이 없다. 과제가 "방금 무엇을 했는지"를 기억해야 하면 불리할 수 있다(추정). LingBot-VA는 KV cache에 이력을 쌓는다.
2. **실세계 평가가 과제 1개**(수건 접기), 시뮬레이션은 LIBERO와 RoboTwin. 어려운 장면의 일반화는 검증되지 않았다.
3. **LIBERO는 천장 효과**가 있어 변형 간 차이를 가려낼 힘이 약하다(0.4-0.9점은 표준오차 수준, 일).
4. **미래 영상을 만들지 않으므로 "그림으로 확인하는" 해석 가능성이 없다.** 어떤 미래를 가정했는지 볼 수 없다(필자 추정).
5. **지연 190 ms는 한 chunk당 값**이다. 실제 제어 주기와의 관계는 chunk 길이(32), 실행 개수에 따라 달라진다.

### 6.12 설계 선택의 의미 요약

| 설계 선택 | 의미 (강조 / 희생) |
|---|---|
| 학습 때 영상 co-training | **강조**: 영상 예측이 만드는 "세계 표현"이 행동에 도움(성능 이득의 대부분). **희생**: 학습 비용(영상 branch 포함) |
| 추론 때 영상 생성 안 함 | **강조**: 지연 190 ms, 오류가 섞인 상상에 끌려가지 않음. **희생**: 미래 foresight를 명시적으로 쓰지 않음, 해석 불가 |
| $f_0$만 보는 행동 + 미래 영상 못 보는 mask | **강조**: 학습-추론 일치, 캐시 1회. **희생**: 미래에 대한 직접 단서 없음 |
| MoT shared attention | **강조**: 영상 backbone의 표현을 행동이 층마다 읽음(pi0의 별개 가중치와 같은 철학). **희생**: 모델이 6B로 큼 |
| 글은 T5 cross-attention | **강조**: 글 조건이 모든 그룹에 균일. **희생**: VLM 같은 문장 이해, 웹 상식 지식은 없음 |
| embodied PT 생략 | **강조**: 로봇 데이터 사전학습 비용 절약. **희생**: PT를 더했을 때의 이득이 확인되지 않음 |

### 스스로 점검 (6절)

1. **Q.** Fast-WAM은 학습과 추론에서 영상을 어떻게 다르게 쓰는가? **A.** 학습: 미래 영상 예측을 보조 목표로 함께 학습. 추론: 미래 영상 없이 현재 프레임 $f_0$ 한 번 forward로 K/V만 얻고 행동만 denoise.
2. **Q.** 행동 토큰이 미래 영상 토큰을 보지 못하게 하는 이유는? **A.** 추론 때 미래 영상이 없으므로 학습-추론 입력을 일치시키려고.
3. **Q.** 슬라이드 p30의 x4의 근거는? **A.** 논문 초록의 "over 4x faster than existing imagine-then-execute WAMs"와 Fig. 4의 810 ms(IDM) 대 190 ms(4.26배). Joint는 580 ms로 약 3.05배.
4. **Q.** LIBERO에서 w.o. video co-train과 Fast-WAM의 평균 차이는? **A.** 97.6 - 93.5 = 4.1점.
5. **Q.** Embodied PT가 무엇이고 Fast-WAM은 쓰는가? **A.** 비디오 백본을 대규모 로봇 데이터로 한 번 더 학습하는 일. Fast-WAM은 쓰지 않는다.
6. **Q.** p34의 지적은? **A.** Motus와 LingBot-VA는 PT O/X 비교가 있는데 Fast-WAM은 없어 PT의 효과를 알 수 없다.

---
