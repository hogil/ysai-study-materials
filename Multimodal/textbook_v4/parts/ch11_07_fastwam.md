## 6. Fast-WAM: 학습(training)은 joint로, 추론(inference)은 action only로 (슬라이드 p26-p34)

Fast-WAM(Yuan et al., Tsinghua/Galaxea AI, 2026, arXiv 2603.16666)의 제목은 "Do World Action Models Need Test-time Future Imagination?", 곧 "WAM은 쓸 때 미래를 상상해야 하는가?"이다. 시험 점수가 오른 이유가 평소 공부법 덕인지 시험장에서 쓴 요령 덕인지 모르면 둘을 따로 실험해 봐야 한다. 기존 WAM도 같은 상태다. 이득이 (i) 학습(training) 때의 영상 예측 목표에서 오는지, (ii) 추론(inference) 때 미래를 실제로 상상하는 데서 오는지가 **뒤섞여** 있다. 그래서 이 논문은 둘을 **분리하는 실험**을 설계하고, 5절 끝의 p24-p25 주장을 검증한다.

### 6.1 학습(training): 첫 프레임만 조건으로 joint training (p26)

![p26 Fast-WAM: Joint Training (action conditioned on obs. + video denoising)](figures/11_p26.png)

(슬라이드 이미지) 부제는 `Fast-WAM (World Action Model) - Joint Training & Action only inference`. 왼쪽 `Joint Training` 그림만 나타나 있고 오른쪽 `Inference`는 제목만 있다(그림은 다음 쪽부터). 위 범례: 진한 상자 = GT(정답) 잠재 프레임/행동(action), 연한 상자 = 노이즈 낀 잠재 프레임/행동, 점선 `mask visibility` 상자 = **같은 점선 안의 토큰끼리 서로 본다**는 표시다. 그림은 **점선 영역이 두 개**다: 왼쪽 `Action conditioned on obs.`(행동 $a_{1..h}$와 $f_0$가 한 영역), 오른쪽 `Video Denoising`($f_{1..h}$가 한 영역). 가운데 `Action DiT`와 `Video DiT`가 겹쳐 있는 것은 두 상자가 attention을 **공유**함을 뜻한다. 아래 글: "Initial observation만 condition으로 가지고 joint training".

🎓 강의 메모: 교수는 Fast-WAM을 이렇게 소개했다(CLOVA 32:48-34:03). initial observation으로 비디오를 생성하도록, 그리고 액션을 생성하도록 joint training을 하고, 추론 때는 video DiT로 비디오를 생성하지 않고 "그냥 싱글 포워드"만 태운 다음 그 KV cache를 가져다 액션을 생성하면 잘 된다는 것이다. 비디오 생성은 flow matching이라 원래 여러 번 forward해야 하는데 그렇게 하지 않는다. "이게 생성을 안 한다는 게 핵심이고요. 마지막 덩어리가 패스트잖아요. 빨리 하는 건 분명히 뭔가 생략하는 게 있을 텐데, 그 생략하는 대상이 생성하는 과정"이라고 했다.

**학습(training) 입력(논문 3.2절)**: 모델에 들어가는 토큰을 세 그룹으로 나눈다. 첫 프레임은 "문제지", 미래 영상은 학습 때만 쓰는 "보조 숙제", 행동은 "진짜 풀어야 할 문제"로 보면 된다.
1. **깨끗한 첫 프레임 잠재 $f_0$**: "공유 시각 앵커".
2. **노이즈 낀 미래 영상 잠재 $f_{1..h}$**: **학습(training) 때만** 쓴다(영상 모델링 목표).
3. **행동(action) 토큰 $a_{1..h}$**(노이즈 낀 것): Action expert가 처리.

**손실(논문 식 5-9).** 모델에게 "정답에 노이즈를 섞은 점에서 정답 쪽으로 어느 방향, 얼마나 빨리 가야 하는가"를 맞히게 하고 틀린 만큼 벌점(손실)을 매긴다. 정답 $y$(행동(action) chunk 또는 미래 영상 잠재)에 노이즈 $\epsilon\sim\mathcal N(0,I)$를 섞은 점이 $y_t$이고, 식은 다음과 같다.

$$y_t=(1-t)\,y+t\,\epsilon,\qquad \mathcal L_{FM}(y)=\mathbb E\,\big\|f_\theta(y_t,t,o,l)-(\epsilon-y)\big\|_2^2$$

- $t$: 섞는 정도(0이면 정답 그대로, 1이면 노이즈 그대로).
- $f_\theta(y_t,t,o,l)$: 모델이 내놓은 속도 예측. $\epsilon-y$: 정답 속도(정답에서 노이즈 쪽으로 $t$가 자랄 때의 속도, 아래 규약 참고).
- $\mathbb E\|\cdot\|_2^2$: 예측과 정답의 차이를 제곱해 평균 낸 값.

행동(action) 손실(loss)은 $\mathcal L_{act}=\mathcal L_{FM}(a_{1:H})$, 영상 손실은 $\mathcal L_{vid}=\mathcal L_{FM}(z_{1:T})$(미래 프레임의 VAE 잠재)이고 전체는 둘의 가중합이다.

$$\mathcal L=\mathcal L_{act}+\lambda\,\mathcal L_{vid}$$

$\lambda$는 두 학습(training)의 균형 가중치(weights)다(값은 확인 불가). **규약 주의**: pi0는 $A^\tau=\tau A+(1-\tau)\epsilon$이라 $\tau=0$이 노이즈지만, Fast-WAM은 $t=0$이 데이터, $t=1$이 노이즈이고 타깃이 $\epsilon-y$(pi0는 $A-\epsilon$)로 **부호가 반대**다. 기초 6의 토이 $A=(0.5,-0.2)$, $\epsilon=(0.1,-0.4)$에서 같은 점 $(0.22,-0.34)$를 pi0는 $\tau=0.3$으로, Fast-WAM은 $t=0.7$로 부르며 타깃은 $(0.4,0.2)$ 대 $(-0.4,-0.2)$다(일). 같은 직선을 반대 방향으로 읽을 뿐이다. 학습 설정: AdamW, lr $1\times10^{-4}$, weight decay 0.01, cosine, 혼합 정밀도, gradient clip 1.0. $t$는 Wan2.2를 따라 logit-normal 분포에서 뽑는다(논문 4.1절).

### 6.2 추론(inference) 1단계: 첫 프레임을 비디오 백본에 한 번만 통과 (p27)

![p27 Fast-WAM inference 1: initial condition을 video backbone에 넣어 KV cache (생성 X)](figures/11_p27.png)

(슬라이드 이미지) 오른쪽에 `Inference` 그림이 나타난다. 빨간 점선 상자가 왼쪽 부분 `1. Single Forward Pass`: `Video DiT`에 $f_0$ 하나만 들어간다. 오른쪽 점선 상자에는 `KV Cache`를 받는 `Action DiT`와 노이즈 낀(빗금) $a_1\dots a_h$가 있다. 그림 아래 라벨: "(C) Ours: Action prediction without attending future video. Video prediction only as objective." 슬라이드 설명: "Inference: 1. initial condition을 video backbone에 넣어서 video token을 KV Cache (**생성 X**)".

핵심은 **"생성하지 않는다"**다. 영상은 flow matching이라 원래 여러 번 forward해 denoise해야 한다. 그것을 **한 번의 forward**로 대체한다. 이때 얻는 것은 영상이 아니라 Video DiT 각 층의 **K/V(첫 프레임에 대한 내부 표현)**뿐이다.

#### 그림의 요소와 "한 번의 통과"가 뜻하는 것

오른쪽 `Inference` 그림을 왼쪽에서 오른쪽으로 읽는다. 범례는 위에 있다(실선 상자 = denoise가 끝난 잠재 프레임/행동(action), 빗금 상자 = 순수 노이즈). 빨간 점선이 가리키는 왼쪽 상자 `1. Single Forward Pass`에는 `Video DiT`와 그 아래의 진한 파란 `f0`가 있다. 입력이 **현재 프레임 $f_0$ 하나뿐**이고 미래 프레임 $f_1..f_h$는 상자 안에 아예 없다. `KV Cache`라는 화살표가 오른쪽 상자 `2. Denoise Action`(위의 노란 $a_1..a_h$는 완성된 출력, 아래의 빗금 $a_1..a_h$는 노이즈 입력)으로 이어진다.

**"한 번의 통과(single forward pass)"를 풀어 말하면.** 그림을 처음부터 그려 완성하는 화가와, 완성된 사진 한 장을 한 번 훑어 보고 메모만 남기는 사람을 떠올리자. 원래 영상 생성 모델은 노이즈에서 시작해 같은 네트워크를 여러 번(Fast-WAM의 설정으로 10 step) 지나며 영상을 깎아 내는 화가다. Fast-WAM은 **이미 깨끗한 $f_0$를 비디오 DiT의 모든 층에 딱 한 번 통과시켜** 각 층의 K/V만 꺼낸다. 메모만 남기는 사람이다. 논문의 표현으로는 사전학습된 비디오 DiT를 행동(action) 생성을 위한 "**한 번에 끝나는 세계 인코더(single-pass world encoder)**"로 재사용하는 것이다(논문 1절). 비디오 모델을 "영상을 그리는 기계"가 아니라 "장면을 이해하는 표현 추출기"로 쓰는 발상의 전환이다.

**이 한 번의 통과가 학습(training)과 일치하는 이유.** 연습 때 쓴 도구와 시험장 도구가 같아야 연습이 소용 있다. 학습에서 $f_0$는 깨끗한 정답 토큰으로 들어가고 다른 토큰을 보지 않았다(p29의 mask). 추론(inference)에서도 $f_0$는 똑같이 깨끗하고 혼자 처리된다. 즉 추론의 K/V는 **학습 중 행동(action)이 읽던 것과 같은 종류의 값**이고, "영상을 그리지 않아도 된다"는 주장이 성립하려면 이 일치가 필요하다.

**지시 글은 어디서 들어오나.** T5 글 임베딩(embedding)은 모든 토큰 그룹에 cross-attention으로 들어간다(논문 3.2절). 그래서 이 한 번의 통과에서 $f_0$의 표현도 이미 **지시의 영향을 받은** 채 K/V에 담긴다. 행동(action) 토큰은 그 K/V를 읽으면서 지시도 직접 cross-attention으로 읽는다. 지시가 행동에 닿는 길이 둘(이미지 표현을 거쳐서, 직접)이다(추정: 논문이 두 경로를 구분해 분석하지는 않는다).

**강조하는 것과 희생하는 것.** 강조: 영상 생성의 반복 비용 제거(토큰-패스 17,280에서 192로, 6.13절 토이), 오류 섞인 상상에 끌려가지 않음. 희생: 입력이 **현재 프레임 한 장**뿐이라 과거 이력과 미래 단서가 없다. 이 단계의 K/V는 이후 10 step 동안 변하지 않으므로 캐시는 정확한 재사용이다(기초 8.3의 토이).

### 6.3 추론(inference) 2단계: 캐시된 영상 토큰을 읽으며 행동(action)만 denoise (p28)

![p28 Fast-WAM inference 2: 행동이 denoise되는 동안 cache된 video token을 self-attn (shared attn)](figures/11_p28.png)

(슬라이드 이미지) 이번에는 빨간 점선이 오른쪽 `2. Denoise Action` 상자로 옮겨 간다. 슬라이드 설명(원문 오타 "shard attn"은 shared attn): "Inference: 2. action이 denoising 될 때 cache된 video token을 self-attn(shared attn)하면서 action을 generation".

![p28 crop Fast-WAM 추론](figures/11_p28_crop_a.png)

(슬라이드 이미지 확대) 행동(action)은 순수 노이즈($a_1..a_h$ 빗금)에서 시작해 Action DiT에서 **10번** denoise된다(논문 4.1절). 매 step마다 **같은 캐시**(첫 프레임의 K/V)를 읽는다. 캐시된 영상 토큰의 K/V는 행동 step마다 달라지지 않으므로 pi0의 KV cache와 같은 원리다. 교수도 "액션 DiT가 생성할 때 각 타임스텝에 맞는 비디오 DiT 피처가 필요할 것 같은데 그럴 필요가 없이 **캐시한 것 한 번만** 가져다 쓸 수 있다는 게 되게 중요하다"고 강조했다(🎓 강의 메모, CLOVA 34:03-34:58: 학습 때는 액션도 비디오 DiT도 여러 번 forward해 iterative denoising을 하는데 추론에서는 이를 생략할 수 있다는 점).

**추론(inference) 절차(요약)**: (1) 현재 카메라 이미지(여러 카메라를 하나로 이어 붙임)를 VAE로 인코딩 → $f_0$. (2) Video DiT에 $f_0$(+ T5 글 cross-attention)를 한 번 forward → K/V 캐시. (3) 행동(action) 노이즈에서 시작해 Action DiT를 10 step 돌린다(각 step이 캐시를 읽음). (4) 행동 chunk 32개를 낸다.

#### 행동(action) denoising 10 step을 숫자 하나로 따라가기

안개 낀 길에서 목적지 방향을 알려 주는 표지판을 보며 한 걸음씩 걷는 장면을 떠올리자. p28의 핵심은 "행동(action) 토큰이 캐시를 읽으며 노이즈에서 행동으로 간다"는 것이고, 걸음 하나가 denoise step 하나다. Fast-WAM의 시간 규약($t=1$ 노이즈, $t=0$ 데이터, 타깃 속도 $\epsilon-y$, 6.1절)으로 아주 작은 토이를 따라가 보자(일). 행동 성분 하나, 정답 $y=0.2$, 시작 노이즈 $\epsilon=0.8$이면 정답 속도는 $\epsilon-y=0.6$이다. 모델이 완벽하다면 $x\leftarrow x-\delta\cdot v$를 $\delta=0.1$로 10번 하면 된다. 한 걸음마다 $x$가 같은 폭씩 줄어 $0.8$에서 $0.2$에 닿는다(아래 표).

| step | 0 | 1 | 2 | 3 | ... | 10 |
|---|---|---|---|---|---|---|
| $x$ | 0.80 | 0.74 | 0.68 | 0.62 | ... | 0.20 |

실제 모델은 속도를 완벽히 맞히지 못하고 step마다 달라진다. 또 간격은 균등하지 않을 수 있다(logit-normal 시간 분포는 학습(training) 쪽 이야기고 추론(inference) 간격은 논문이 따로 적지 않아 확인 불가). 토이가 보여 주는 것은 **한 step이 하는 일**이 "캐시와 현재 행동(action)을 보고 속도 하나를 예측한 뒤 조금 걷는 것"이라는 점이다.

**한 step 안의 계산(일, 모양은 가정).** 한 step에서 행동(action) 토큰은 "내가 지금 무엇을 읽어야 하나"를 묻는 query가 되어, 캐시된 첫 프레임의 key와 자기들끼리의 key를 훑어 값을 가져온다. Action DiT의 한 층에서 행동 토큰 32개가 폭 1024의 벡터로 들어와 각자의 가중치(weights)로 Q, K, V를 만든다. 이어 비디오 쪽의 **캐시된 $f_0$ K/V**(약 192토큰)와 행동 자신의 K/V(32토큰)를 이어 붙여 224개의 key에 대해 attention한다. 점수 행렬은 32 x 224이다. 학습(training) mask(p29)와 같은 규칙이라 행동 토큰은 $f_0$와 행동끼리만 본다. 같은 일이 모든 층에서 일어나고, 층마다 대응하는 비디오 층의 캐시를 읽는다(shared attention, 논문 3.2절; 같은 층 번호끼리 만난다는 것은 MoT의 일반적 방식에서 온 추정). CFG가 1.0이라 조건 없는 예측을 한 번 더 돌리지 않으므로 step당 forward는 한 번이다(기초 6a).

**캐시가 읽기 전용인 이유.** 도서관의 참고서는 읽는 사람이 바뀌어도 내용이 그대로다. mask에서 $f_0$ 행이 다른 토큰을 보지 않으므로 행동(action)이 바뀌어도 $f_0$의 K/V는 바뀌지 않는다. 그래서 10 step 내내 같은 캐시를 읽어도 "근사"가 아니라 "정확한 재사용"이다(기초 8.3에서 6토큰으로 확인한 것과 같은 논리). 비교하면 LingBot-VA의 캐시는 chunk가 진행될수록 과거 영상과 행동이 **누적되어 자라고**, Fast-WAM의 캐시는 매 chunk마다 $f_0$ 하나로 **새로 시작**한다.

**강조하는 것과 희생하는 것.** 강조: 매 step의 attention 대상이 224개 정도로 작아 빠르고(영상 전체 1,728개와 비교, 일), 행동(action)이 영상 표현을 **모든 층에서** 읽는다. 희생: 행동이 읽는 영상 정보는 $f_0$ 하나의 표현에 한정되고 미래에 대한 직접 단서는 없다. 교수가 "캐시한 것 한 번만 가져다 쓸 수 있다는 게 되게 중요하다"고 한 이유가 위의 정확한 재사용이다.

### 6.4 구조와 attention mask: 5 x 5 행렬 읽기 (p29)

![p29 Fast-WAM 구조와 학습/추론 mask](figures/11_p29.png)

(슬라이드 이미지) 슬라이드 설명: "Training 할 때, action들은 $f_0$ (initial observation)만 attend 하도록 한다. (inference 할 때 $f_1,\dots,f_h$가 없으므로)". 왼쪽이 모델 구조 (a), 오른쪽이 mask (b)다. 빨간 점선은 학습(training) mask의 `행동 행 x 미래 영상 열` 영역(비어 있음)을 강조한다.

🎓 강의 메모: 교수는 "학습용과 추론용이 같이 그려져 있다"며 구조와 mask를 이렇게 읽었다(CLOVA 34:58-38:01). 학습 때 initial frame(f0)은 다른 프레임을 보지 않고, 미래 프레임(f1부터 fH)은 f0부터 fH까지 모두 볼 수 있다. 액션을 생성할 때 액션은 미래(생성될) 프레임을 보지 않도록 되어 있다. 교수는 36:02에 "모든 프레임"을 보지 않는다고 덧붙였으나 바로 뒤에서 "프레임이 0번밖에 없어도 된다"고 하므로 f0 이외의 모든 프레임을 뜻한 것으로 읽는다(필자 해석, 논문의 mask와 맞춤). 이렇게 비워 둔 덕분에 추론에서는 f0만 있으면 되고, video DiT는 생성을 안 하므로 노이즈도 주지 않고 initial frame에 대한 forward만 한다. 교수가 "앞장에서 깜빡 빠뜨렸다"며 보충한 점: 학습에서는 f1..fH까지 다 생성하지만 추론에서는 initial frame만 들어간다. 이것이 가능한 이유는 학습 때도 action DiT가 생성될 미래 프레임을 보지 않게 해 두었기 때문이며, 그 부분을 빼고 계산해도 학습 때 쓴 계산과 같다(37:46).

![p29 crop 구조 (a)](figures/11_p29_crop_b.png)

(슬라이드 이미지 확대, 논문 Fig. 2a) 구성: 아래 왼쪽 `Current Frame` 이미지와 미래 프레임들이 `VAE Encoder`를 거쳐 $f_0$(진한 파랑, 깨끗함)과 $f_1\dots f_h$(연한, `noise`가 더해짐)가 된다. 아래 오른쪽 `Action Chunk`(노란 곡선)는 `Action Encoder`를 거쳐 $a_1\dots a_h$(+ `noise`)가 된다. 이들이 `Video DiT`(왼쪽 큰 상자)와 `Action DiT`(오른쪽 상자) 안에 점선으로 묶여 있다(mask visibility). 왼쪽 `Text Encoder`("Fold the cloth")에서 나오는 화살표 `cross-attn`이 **점선 전체(모든 토큰 그룹)**로 들어간다. 위로는 미래 (잠재) 프레임 $f_{1..h}$와 행동(action) chunk가 출력된다.

![p29 crop 마스크 (b)](figures/11_p29_crop_a.png)

(슬라이드 이미지 확대, 논문 Fig. 2b) mask는 "누가 누구의 노트를 볼 수 있는가"를 적은 좌석표다. 이 쪽의 요점은 한 가지, 행동 학생이 미래 영상 학생의 노트를 보지 못하게 한다는 것이다. **5x5 학습(training) mask**: 열(key) $f_0,f_1,f_h,a_1,a_h$, 행(query) 같은 순서. 칠해진 칸 = 볼 수 있음.

- $f_0$ 행: 오직 $f_0$만(자기 자신 그룹). **깨끗한 첫 프레임은 다른 어떤 토큰도 보지 않는다.**
- $f_1, f_h$ 행: $f_0, f_1, f_h$ (미래 영상끼리는 양방향 + 앵커 $f_0$).
- $a_1, a_h$ 행: $f_0, a_1, a_h$ — **미래 영상 열은 비어 있다**(빨간 점선). 행동(action)은 앵커와 행동끼리만 본다.

**추론(inference) mask**는 $3\times3$이다($f_0,a_1,a_h$): $f_0$는 자기만, 행동(action)은 $f_0$와 행동끼리. 학습(training) mask에서 미래 영상 열을 지우면 정확히 추론 mask가 된다.

5x5 mask를 **열 방향으로도** 읽어 보자(일). 행으로 읽으면 "이 토큰은 누구를 보는가"이고, 열로 읽으면 "이 토큰은 누구에게 보이는가"이다. 열 $f_0$는 모든 행에 칠해져 있다. 즉 **모든 토큰이 $f_0$를 볼 수 있다.** 논문이 $f_0$를 "공유 시각 앵커"라 부르는 이유다. 열 $f_1,f_h$는 $f_1,f_h$ 행에만 칠해져 **미래 영상은 미래 영상끼리만** 읽힌다. 열 $a_1,a_h$는 $a_1,a_h$ 행에만 칠해져 **행동(action)은 행동끼리만** 읽힌다. 행의 칸 수를 세면 $f_0$ 1칸, $f_1,f_h$ 각 3칸, $a_1,a_h$ 각 3칸이라 합쳐서 $1+3+3+3+3=13$칸이다(25칸 중). 빨간 점선이 가리키는 "행동 행 x 미래 영상 열" 구역이 비어 있다는 것이 이 mask의 설계 요점이다. 이 한 구역이 칠해져 있느냐가 Fast-WAM과 Joint 변형의 차이이기도 하다(Joint는 영상과 행동 사이의 attention을 허용한다, 논문 4.1절).

![fastwam_mask Fast-WAM의 학습/추론 mask (토큰 수준 토이)](figures/11_diag_fastwam_mask.png)

(일: 직접 그린 도식) 프레임당 토큰 2개, 미래 프레임 2개, 행동(action) 3개로 줄여 토큰 수준에서 그린 mask다. 오른쪽 5x5 그룹 표현의 허용 칸은 학습(training) 13/25, 추론(inference) 7/9다(일 계산: 학습 $1+3+3+3+3=13$, 추론 $1+3+3=7$).

**왜 이 mask가 핵심인가 (설계의 의미).**
1. **학습(training)-추론(inference) 일치.** 행동(action)이 학습 때 미래 영상 $f_{1..h}$를 봤다면, 미래 영상이 없는 추론 때는 **학습 때와 다른 입력**을 받아 성능이 무너진다. 그래서 학습 때부터 행동이 미래 영상을 **못 보게** 막는다. 한편 미래 영상 $f_{1..h}$는 학습에서 $f_0$와 서로를 보며 **영상 목표**를 채운다. 행동이 못 보는 영상 branch가 학습에 **보조 손실(loss)의 gradient**를 흘려 주는 구조다.
2. **$f_0$가 다른 토큰을 보지 않는 이유(추정).** $f_0$의 내부 표현이 학습(training) 때나 추론(inference) 때나 **똑같이 $f_0$ 자신만으로 계산**되려면 미래 영상 같은 다른 토큰을 봐서는 안 된다. 그래야 추론 때 한 번 계산한 K/V와 학습 때 행동(action)이 읽던 K/V가 같은 함수의 결과가 된다. 논문은 "clean first-frame tokens do not attend to any other tokens"라고 쓴다(3.2절).
3. **글은 cross-attention.** 모든 토큰 그룹이 T5 글 임베딩(embedding)에 cross-attention한다(3.2절). pi0처럼 글이 같은 토큰 열 안에 들어가지 않는다. 글이 **조건 입력**으로 모든 층에서 영상, 행동(action) 양쪽에 영향을 준다. 이 선택은 "글 이해를 별도 모델(T5)에 맡기고 영상 백본은 시각 동역학에 집중"하게 한다(추정).

![fastwam_fig2 Fast-WAM 구조와 mask (논문 Fig. 2)](figures/11_paper_fastwam_fig2.png)

(논문: Fast-WAM, Fig. 2) 슬라이드 p29의 원본 그림이다.

슬라이드보다 원본에서 더 잘 보이는 것은 **그림 (a)의 라벨들**이다. 왼쪽 아래 `Current Frame`이 `VAE Encoder`를 거쳐 $f_0$가 되고, 미래 프레임들(`Future Frames`)도 같은 인코더를 통과한 뒤 `+ noise`로 흐려진다. 행동(action)은 `Action Encoder`를 거쳐 `+ noise`와 합쳐진다. 왼쪽 위 `Text Encoder`는 `Language` "Fold the cloth"를 읽어 `cross-attn` 화살표로 두 DiT의 모든 토큰 그룹에 전달한다. 그림 (b)는 5x5(학습(training))와 3x3(추론(inference))의 두 mask이고, 학습 mask에서 행동 행의 미래 영상 열이 비어 있는 것이 그림에서도 확인된다. 논문 본문은 이 그림을 한 문장으로 요약한다: 미래 영상 토큰은 영상 branch 안에서 양방향으로 보고 깨끗한 첫 프레임은 볼 수 있으며, **행동 토큰은 미래 영상 토큰을 볼 수 없고 첫 프레임 토큰은 다른 어떤 토큰도 보지 않는다**(3.2절). 두 mask를 한 그림에 놓은 이유는 "학습 mask에서 미래 영상 열을 지우면 추론 mask가 된다"는 점을 한눈에 보여 주기 위해서다.

### 6.5 블록별 모양 (논문 4.1절)

![fastwam_blocks Fast-WAM 블록과 수치](figures/11_diag_fastwam_blocks.png)

(일: 직접 그린 도식. 폭 3072, 30층은 Wan2.2-5B의 표준 구성으로 논문에 직접 적혀 있지 않아 추정) 수치(논문): 백본 **Wan2.2-5B**(비디오 DiT, 텍스트 인코더(text encoder) T5, 비디오 VAE를 모두 재사용), 행동(action) expert는 같은 구조에 **은닉 폭 $d_a=1024$**로 **약 1B**, 전체 **6B**. 행동 horizon **$h=32$**. 영상은 시간적으로 **4배 축소**되어 chunk당 **9프레임**(= 첫 프레임 1 + 미래 8; 32개 행동을 4로 나눈 8프레임과 합이 맞는다, 일). **여러 카메라 이미지를 하나로 이어 붙인 후** VAE에 넣는다. 추론(inference)은 **10 denoising step**, CFG 1.0. 지연은 RTX 5090D V2 한 장에서 측정했다.

도식은 공장의 생산 라인처럼 아래(재료)에서 위(제품)로 읽는다. 맨 아래 줄은 **세 종류의 입력**이다. 왼쪽 파랑은 현재 카메라 프레임(여러 대를 하나의 이미지로 이어 붙임), 가운데 빨강은 노이즈 낀 행동(action) chunk(32 x 행동 차원), 오른쪽 보라는 미래 영상 $f_1..f_8$과 노이즈(학습(training)에만 쓰임)다. 한 칸 위에서 각각 `Wan2.2 VAE 인코더`($f_0$), `Action Encoder(MLP)`(32 x 1024), `VAE 인코더`(8프레임 잠재)를 지난다. 이 인코더들은 이미지와 행동을 모델이 읽는 토큰으로 바꾸는 창구다. 가운데 큰 상자가 **MoT 공유 attention** 본체이고 토큰 그룹 `[f0 clean][미래 영상 noisy(학습만)][행동 noisy]`에 구조화 mask가 걸린다. 오른쪽 초록 `T5 텍스트 인코더`는 "Fold the cloth"를 읽어 모든 토큰 그룹에 cross-attention으로 들어간다. 맨 위 두 상자는 출력이다. 행동 head는 $\hat v$(32 x 행동 차원)를 내고 손실(loss) $L_{act}$를 만들며, 영상 head는 미래 잠재의 속도와 $\lambda L_{vid}$를 만들고 **추론(inference) 때는 없다.** 오른쪽 노란 상자의 수치(6B = 5B + 1B, $h=32$, 9프레임, 10 step, CFG 1.0, lr 1e-4, RTX 5090D V2, 190 ms)는 논문 4절에서 온 값이다. 도식에서 "고정 추정"이라고 적힌 VAE의 freeze 여부는 논문에 명시가 없다(확인 불가). 이 그림에서 기억할 것은 **영상 head가 학습에만 있고 추론 경로에서는 사라진다**는 점이다.

| 블록 | 입력 → 출력 | 하는 일 | 바꾸면 |
|---|---|---|---|
| VAE 인코더 | 카메라 이미지(이어 붙임) → $f_0$ 잠재 토큰 | 이미지를 압축 토큰으로 | - |
| Video DiT (Wan2.2-5B) | $f_0$ (+ 학습(training) 때 노이즈 낀 $f_{1..8}$) → K/V (+ 영상 속도) | 세계의 동역학을 담은 표현을 만든다 | 비디오 사전학습(pretraining)이 없으면 prior 상실 |
| Action Encoder | 행동(action) chunk(32 x 행동 차원) + 노이즈 → 32 x 1024 | 행동을 토큰으로 | - |
| Action DiT (약 1B) | 행동(action) 토큰 + 캐시된 K/V → 행동 속도 | 행동을 denoise | 크기를 줄이면 빠르나 용량 감소 |
| T5 + cross-attn | 지시 → 모든 그룹에 주입 | 글 조건 | - |

### 6.6 속도: "x4"의 정체 (p30)

![p30 그냥 WAM보다 x4 정도 더 빠르다](figures/11_p30.png)

(슬라이드 이미지) p29와 같은 그림이고 아래 문장만 바뀐다: "그냥 WAM(joint generation, IDM)보다 x4 정도 더 빠르다." 이 문장의 근거를 논문에서 찾았다.

🎓 강의 메모: 교수는 이 구조로 "그냥 WAM(joint, IDM)보다 4배 정도 더 빠르다"고 짚었다(CLOVA 38:01). 슬라이드의 x4와 같은 말이며 정확한 계산은 이 절의 논문 Fig. 4 비교를 따른다.

- 초록(abstract): "It runs in real time with **190 ms** latency, **over 4× faster than existing imagine-then-execute WAMs**."
- 본문 4.3.3절과 Fig. 4: Fast-WAM **190 ms**, Fast-WAM-Joint **580 ms**, Fast-WAM-IDM **810 ms**(같은 GPU), 참고로 pi0.5는 180 ms다.

계산하면(일) $810/190=4.26$배, $580/190=3.05$배다. 따라서 슬라이드의 "x4"는 **IDM 변형(video-then-action)**에는 맞고 Joint 변형에는 약 3배다. 초록의 "existing WAMs" 문구는 이 두 변형이 대표하는 기존 패러다임을 묶어 말한 것으로 읽힌다(추정). v3에서 "Joint의 지연은 확인 불가"였으나 이번에 Fig. 4로 확인했다. 또 이 비교는 **같은 구현 틀 안의 변형끼리**(같은 백본, 같은 GPU)의 비교이지 원 논문 모델(LingBot-VA 등)의 직접 측정이 아니다.

#### 지연 190 ms를 로봇의 시간으로 바꿔 읽기

이 숫자가 실제 로봇에서 무슨 뜻인지 따져 보자. 먼저 용어 둘. **"imagine-then-execute"**는 "먼저 미래를 상상(영상 생성)한 뒤 실행(행동(action))한다"는 기존 WAM의 모양을 가리키는 논문의 표현이다(초록). 지연(latency)은 이 모델을 **한 번 호출해 행동 chunk 한 개를 얻는 데 걸리는 시간**이다(논문 Fig. 4, 같은 GPU 한 장, RTX 5090D V2 32GB).

식당에 비유하면 한 접시를 내는 데 걸리는 시간이 지연이고, 손님이 한 접시를 먹는 시간보다 짧아야 손님이 기다리지 않는다. 시간 감각을 붙이면(일, 가정) 논문은 이 로봇의 제어 주기를 이 부분에서 명시하지 않으므로 30 Hz 또는 50 Hz로 가정하자. chunk가 32개이니 한 chunk는 30 Hz에서 약 1.07초, 50 Hz에서 0.64초 분량의 동작이다. 지연 190 ms는 이 시간의 18-30%라 **다음 호출을 미리 시작하는 식으로 이으면 로봇이 멈추지 않을** 가능성이 높다. 반면 IDM 변형의 810 ms는 50 Hz 기준으로 chunk 시간(640 ms)보다 길어 **호출이 실행보다 느려서** 로봇이 기다려야 한다. 그래서 LingBot-VA가 비동기 실행과 부분 denoise라는 별도의 가속 장치를 필요로 한 것이다(5.6.2절).

**막대 하나하나의 의미.** Fig. 4 오른쪽 막대는 pi0.5 180 ms, Fast-WAM 190 ms, 영상 co-training을 뺀 변형 190 ms(구조가 같아 지연이 같다), Joint 580 ms, IDM 810 ms다. Fast-WAM이 대규모 VLA(pi0.5)와 **거의 같은 지연**이라는 점이 "WAM은 느리다"는 통념을 깬다. 다만 190 ms 안의 세부 구성(VAE 인코딩, T5, 비디오 DiT 한 번, 행동(action) 10 step)별 시간은 논문이 나누어 보여 주지 않는다(확인 불가).

**강조하는 것과 희생하는 것.** 이 설계는 속도를 얻는 대신 추론(inference) 중 영상 상상을 포기한다. 이 포기가 성능을 해치지 않았다는 것이 다음 쪽(p31)의 표가 확인하는 내용이다.

![fastwam_fig4 실세계 수건 접기 결과와 지연 (논문 Fig. 4)](figures/11_paper_fastwam_fig4.png)

(논문: Fast-WAM, Fig. 4) 왼쪽: 성공률(세로)과 평균 완료 시간(가로, 짧을수록 좋음). 오른쪽: 지연. 오른쪽 막대의 값은 pi0.5 180, Fast-WAM 190, "w.o. video co-train" 190(구조가 같아 지연이 같다), Joint 580, IDM 810 ms다. 왼쪽 점의 위치(그래프에서 눈으로 읽은 근사값, 일): pi0.5(사전학습(pretraining) 있음) 성공률(success rate) 약 1.0, Fast-WAM-IDM 약 0.9, Fast-WAM 약 0.75, Joint 약 0.7, pi0.5 w.o. pretrain 약 0.4, Fast-WAM w.o. video co-train 약 0.1. 본문은 **w.o. video co-train이 10%**임을 명시한다. 평가 과제는 Galaxea R1 Lite에서 60시간 원격조종 시연으로 학습한 **수건 접기 한 개**다. 즉 실세계 결과는 과제 하나이고 시도 횟수는 본문에서 확인하지 못했다.

### 6.7 결과 1: LIBERO 표와 co-training의 효과 (p31)

![p31 Joint(co) training >> test-time imagination: LIBERO 표](figures/11_p31.png)

(슬라이드 이미지) 제목 "Joint(co) training >> test-time imagination". 표는 논문 Table 2다. 열: 방법, Embodied PT(✓/✗), LIBERO의 네 묶음(Spatial, Object, Goal, Long)과 평균. 빨간 점선이 **Fast-WAM 변형 네 줄 중 위 세 줄**을 묶는다.

🎓 강의 메모: 교수는 성능 표에서 "먼저 주목할 것은 아래쪽"이라며, Fast-WAM 구조, joint training, IDM 세 변형이 video co-training을 하지 않은 것(93.5)보다 "4에서 5 가까이" 높다는 점을 첫째로 짚었고, 여기서 주장하는 것은 WAM이 좋은 것은 video training을 해서라는 것이라고 했다(CLOVA 38:17-39:11). CLOVA의 93.5, 97.6, "98대"는 표의 값(93.5, 97.6, 98.0-98.5)과 맞는다. 이전 판이 의존한 Whisper v2는 "13.5", "7.6랑 90"으로 어긋나 있었다.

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
1. **영상 co-training이 있느냐가 크다.** 같은 구조에서 영상 학습(training)만 뺀 w.o. video co-train은 93.5로 Fast-WAM(97.6)보다 **4.1점** 낮고, 특히 Spatial(-9.0)과 Long(-5.2)에서 크게 떨어진다. Object는 거의 차이가 없다(-0.8).
2. **추론(inference) 방식 차이는 작다.** Fast-WAM(영상 생성 없음) 97.6, Joint 98.5, IDM 98.0으로 **0.4-0.9점** 차이다. LIBERO는 이미 천장(약 98%)에 가까워 이 차이가 우연인지 알기 어렵다. 2000번 시도에서 성공률(success rate) 약 97.6%일 때 이항 근사 표준오차가 약 0.34점이므로(일), 1점 이내의 차이는 구분하기 어렵다.
3. 슬라이드 하단 결론(p31): "With co training >> W.O co training, Co-training variants끼리는 비슷함: **WAM의 gain은 대부분 co-training이다.**"

**표의 구조와 평가 설정.** 열의 `Embodied PT`는 "비디오 백본을 로봇 데이터로 한 번 더 사전학습했는가"이고(p33에서 다룬다), `Spatial/Object/Goal/Long`은 LIBERO의 네 묶음이다. 각 묶음은 10개 과제, 시연 500개로 이루어지고(논문 4.2절) 모든 모델이 20k step 학습되며 평가는 40개 과제에 걸쳐 총 2,000회 시도한다. 그러므로 한 칸의 성공률(success rate)은 과제당 50회 정도의 평균이다. 슬라이드가 빨간 점선으로 묶은 것은 **Fast-WAM 변형 네 줄 중 위 세 줄**(Fast-WAM, Joint, IDM)이다. 하단 문장 "With co training >> W.O co training, Co-training variants끼리는 비슷함"에서 `>>`는 "훨씬 크다"는 뜻이며, 위의 첫째와 둘째 읽기가 곧 이 두 규칙이다. 영상 co-training의 유무는 4.1점 차이로 크고(97.6 대 93.5), 추론(inference) 방식의 차이는 0.4-0.9점 안(97.6, 98.5, 98.0)으로 작다.

**이 차이가 우연일 가능성을 가늠해 보자(일, 대략).** 동전을 던져 앞면이 나온 횟수가 우연히 흔들리는 폭을 표준오차라 한다. 성공률 97.6%를 2,000회로 재면 이 폭은 $\sqrt{0.976\times0.024/2000}\approx0.34$점이고, 두 모델의 차이의 표준오차는 $\sqrt2\times0.34\approx0.48$점이다. 그러면 4.1점 차이는 약 8.5 표준오차라 우연으로 보기 어렵다(93.5% 쪽의 폭 0.55점을 따로 쓰면 차이의 표준오차가 약 0.65점이라 약 6.3 표준오차이고, 결론은 같다, 일: 직접 계산). 그리고 0.9점(Joint 대 Fast-WAM)은 약 1.9 표준오차로 경계선이다. 이 계산은 시도가 독립이고 학습(training)을 한 번만 했다고 가정한 것이라 실제로는 더 불확실하다(과제별 편차와 학습 시드 차이는 반영되지 않음; 논문이 시드를 몇 개 썼는지는 확인 불가). 그래서 "학습 목표가 중요하고 추론(inference) 방식은 비슷하다"는 결론이 **방향으로는 설득력 있되 수치 순위는 믿기 어렵다**고 읽는 것이 안전하다. 실제로 RoboTwin에서는 Fast-WAM(91.8) > IDM(91.3) > Joint(90.6)이고 LIBERO에서는 Joint(98.5) > IDM(98.0) > Fast-WAM(97.6)으로 **순서가 뒤집힌다.** 한 벤치마크에서의 작은 순위 차이는 의미를 부여하기 어렵다는 증거다.

**co-training 없이 떨어지는 부분.** w.o. video co-train은 Object에서는 거의 차이가 없고(99.2 대 100.0) Spatial(89.2 대 98.2)과 Long(90.0 대 95.2)에서 크게 떨어진다. 공간 배치와 긴 과제처럼 **장면의 변화를 이해해야 하는** 묶음이 영향받는다는 해석이 가능하지만 논문이 이를 직접 분석하지는 않는다(추정).

**RoboTwin에서도 같은 방향이다**(논문 표 1, 다음 절의 p34 표): Fast-WAM 91.8, Joint 90.6, IDM 91.3, w.o. video co-train 83.8(-8.0). 단, Joint/IDM보다 Fast-WAM이 오히려 **높다**.

### 6.8 같은 표, 다른 질문: Fast-WAM과 나머지의 차이는 무엇 때문인가 (p32)

![p32 Fast-WAM과 나머지(joint generation, idm)의 차이는 생성 단계가 아니라 video와 더 깊게 attend되기 때문](figures/11_p32.png)

(슬라이드 이미지) 같은 표에서 빨간 점선이 **Fast-WAM, Fast-WAM-Joint, Fast-WAM-IDM 세 줄만** 묶는다. 아래 문장이 바뀐다: "Fast wam과 나머지(joint generation, idm)의 차이는 생성 단계가 아니라, video와 더 깊게 attend 되어있기 때문에 얻는 gain이다 → **추가 실험은 없습니다. 그냥 주장**."

의미를 풀면: Fast-WAM이 Joint/IDM과 **성능이 비슷하거나 RoboTwin에서는 오히려 높은** 이유를 논문은 "영상 토큰과 더 깊게 attend하기 때문"이라고 설명하지만, 이 설명을 **직접 검증하는 실험은 없다**는 지적이다. 이 장에서도 논문 본문에서 이 문장을 검증하는 ablation을 찾지 못했다(확인 불가). 슬라이드의 이 문장은 논문이 아니라 **발표자의 평가**다.

#### 슬라이드의 한 문장을 비판적으로 읽는 법

주장을 들으면 먼저 "누가, 무엇을 근거로 말하는가"를 묻는다. 이 쪽의 표는 p31과 같고 새 정보는 위의 한 문장뿐이다. 읽는 순서는 이렇다.

1. **무엇을 주장하는가.** 세 변형이 성능이 비슷한 이유를 "추론(inference) 때 영상을 만드느냐"가 아니라 "영상 backbone과 **더 깊게(모든 층에서)** attention을 주고받기 때문"이라고 해석한다. Fast-WAM에서 행동(action) 토큰은 비디오 backbone의 K/V를 매 층에서 읽는다(shared attention).
2. **누구의 주장인가.** 이 장은 논문 v2의 본문에서 이 문장에 해당하는 서술을 찾지 못했다(확인 불가). 논문이 직접 내세우는 결론은 "WAM의 이득은 학습(training) 중 영상 목표로 세계 표현이 좋아지는 데 있을 수 있다"이다(초록, 5절). 슬라이드는 한 걸음 더 나아가 "깊은 attention이 원인"이라고 쓰고 이를 "그냥 주장"이라 평한 것이다.
3. **어떤 실험이 있어야 확인되나(필자 제안).** (a) 행동(action)이 비디오 특징을 마지막 층에서만 읽게 제한한 변형과 모든 층에서 읽는 변형을 비교, (b) 같은 attention 깊이에서 추론(inference) 때 영상을 생성하는 변형과 안 하는 변형을 비교, (c) 비디오 backbone을 다른 이미지 backbone으로 바꿔 보기. 논문에는 이런 ablation이 없다(확인 불가).

**표 자체가 알려 주는 것.** 세 변형의 순위는 LIBERO와 RoboTwin에서 뒤집히므로(p31의 계산) 이 표만으로는 "Fast-WAM이 더 좋다"도 "Joint가 더 좋다"도 말할 수 없다. 이런 데이터에서 안전한 결론은 "추론(inference) 때 영상을 안 그려도 성능이 크게 떨어지지 않는다" 정도이고, 그 **원인**을 깊은 attention으로 돌리는 것은 가설이다.

**자주 헷갈리는 점.** "더 깊게 attend"는 attention 층 수가 많다는 뜻이 아니라 **영상 backbone의 중간 표현(여러 층의 K/V)을 직접 읽는다**는 뜻으로 읽힌다(필자 해석). VLA인 pi0는 VLM prefix의 K/V를 읽고, Fast-WAM은 비디오 DiT의 K/V를 읽는다. 읽는 방식은 같고 읽는 대상이 정지 이미지-글 모델에서 영상 모델로 바뀐 것이다. 그러므로 "깊은 attention"만으로는 pi0와 Fast-WAM의 차이를 설명하지 못하고, 결국 **무엇을 사전학습한 backbone인가**(영상 대 이미지-글)의 차이가 남는다(추정).

🎓 강의 메모: 교수는 Fast-WAM(97.6)과 Joint/IDM(98대) 사이의 작은 차이에 대해 "사실 별로 언급하고 싶지 않은데 엄밀하지는 않다"고 했다(CLOVA 39:11-40:06). 슬라이드 p32가 적은 설명, 즉 이 차이는 생성 단계가 아니라 video와 더 깊게 attend하기 때문이라는 논문의 주장에 대해 이를 직접 검증한 실험이 없으니(슬라이드: "추가 실험은 없습니다. 그냥 주장") 더 의문을 가져 보라는 취지로 읽힌다. 두 전사 모두 이 문장이 일부 깨져 있어 위 해석은 슬라이드 p32의 글과 맞춰 읽은 것이다.

### 6.9 결과 2: Embodied pretraining 없이도 충분하다 (p33)

![p33 Ours: 대규모 robot dataset으로 다시 training하지 않아도 충분히 좋다](figures/11_p33.png)

(슬라이드 이미지) 제목 "Ours: 대규모 robot dataset으로 다시 training 하지 않아도 충분히 좋다." 빨간 점선이 **Embodied PT 열 전체**와 **Average 열**을 묶는다. 아래 정의: "**Embodied PT: Pre-trained video backbone을 대규모 robot dataset으로 다시 training하는 작업**".

의미: 비디오 백본(Wan2.2)은 일반 영상으로 사전학습된 모델이다. LingBot-VA와 Motus 같은 모델은 그 위에 **대규모 로봇 데이터로 한 번 더 사전학습(pretraining)**(embodied PT)을 한다. Fast-WAM은 이 단계를 **생략**하고(✗) LIBERO 평균 97.6%를 얻었다. 이는 pi0(94.1), pi0.5(96.9)보다 높고 LingBot-VA(98.5), Motus(97.7)에는 조금 못 미치거나 비슷하다.

#### 세 단계의 학습(training)을 구분하면 "embodied PT"가 보인다

p33은 한 개념의 정의에 비중을 둔다. 요리사로 치면 "요리 일반을 배운 사람"이 "대형 주방에서 한 번 더 수련"을 하고 "이 가게 메뉴를 익힌다"는 순서다. 로봇 정책(policy)도 보통 세 단계로 만든다고 보면 이해가 쉽다(필자 정리).

| 단계 | 내용 | 누가 하나 |
|---|---|---|
| 0. 일반 사전학습(pretraining) | 인터넷 영상으로 비디오 생성 모델을 만든다(Wan2.2 등) | 공개된 모델을 가져다 씀 |
| 1. **Embodied PT** | 그 비디오 모델을 **대규모 로봇 데이터**(영상 + 행동(action))로 한 번 더 학습(training) | LingBot-VA, Motus는 함, Fast-WAM은 안 함 |
| 2. 과제 학습(training) | 평가할 벤치마크의 시연 데이터로 학습 | 모두 함 |

슬라이드의 정의 "Pre-trained video backbone을 대규모 robot dataset으로 다시 training하는 작업"이 1단계다. 단계 1은 규모가 크다. 예를 들어 LingBot-VA는 로봇 조작 영상 약 16K 시간으로 사전학습한다(논문, 이 장 5.6절). 비교로 Fast-WAM의 실세계 학습(training)은 수건 접기 60시간 분량의 시연이다. 두 수치는 용도가 달라 직접 비교할 수 없지만 규모의 감각은 얻을 수 있다(일). 단계 1을 생략하면 **데이터 수집과 계산 비용**이 크게 줄고 다른 로봇으로 옮기기도 쉽다.

**단계 2의 데이터는 작지 않다.** Fast-WAM이 RoboTwin에서 학습하는 데이터는 깨끗한 환경 시연 2,500개와 강한 무작위화 환경 시연 25,000개(약 50개 과제), LIBERO는 네 묶음에 시연 500개씩(논문 4.2절)이다. 따라서 "사전학습(pretraining) 없음"은 "데이터 없음"이 아니라 "로봇 데이터를 **벤치마크 안에서만** 쓴다"는 뜻이다. 이 점을 보면 슬라이드의 "충분히 좋다"가 **벤치마크 내 데이터가 충분한 설정에서**의 이야기라는 것이 분명해진다.

**표 읽기(p33의 하이라이트).** 빨간 점선이 묶은 `Average` 열과 `Embodied PT` 열의 뜻은 ✓인 모델(pi0, pi0.5, Motus, LingBot-VA)과 ✗인 모델(Fast-WAM)을 평균 성공률(success rate)로 비교하라는 것이다. LIBERO 평균은 pi0 94.1(✓), pi0.5 96.9(✓), LingBot-VA 98.5(✓), Motus 97.7(✓), Fast-WAM 97.6(✗)이다. 즉 ✗인 Fast-WAM이 ✓인 pi0, pi0.5보다 높고 LingBot-VA, Motus와는 1점 이내다.

**"충분히 좋다"가 아닌 것.** 이 비교는 "PT가 필요 없다"를 증명하지 않는다. Fast-WAM에 PT를 더했을 때의 성능이 보고되지 않았기 때문에 PT가 더 높였을지는 알 수 없다. 교수의 표현대로 "더 잘하지는 않았다, 비슷한 정도는 했다"가 정확한 해석이다(🎓 강의 메모와 같은 취지).

🎓 강의 메모: 교수는 위쪽의 embodied pre-training(실제 로봇 데이터셋으로 비디오 백본을 다시 학습하는 것)을 쓴 모델과 비교해도 "우리는 그걸 안 썼는데도 충분히 좋다"고 하는데, "충분히 좋다는 건 더 잘하지는 않았다, 대충 비슷한 정도로 했다는 것이고 아무튼 pre-train을 안 해도 되니 이득"이라고 해석했다(CLOVA 40:06-41:00). 또 다른 모델들은 embodied PT를 쓴 것과 안 쓴 것의 격차가 매우 큰데 Fast-WAM은 안 쓰고도 그 쓴 것에 거의 가까이 갔다고 강조했고, Motus(전사의 "모터스"/"오터스")에 대해서는 PT를 쓴 것보다 자기네가 더 잘한다는 취지로 들리나 전사가 깨져 있어 확인 불가다(41:00-41:41).

### 6.10 결과 3: RoboTwin 표와 "Embodied PT O/X 비교" (p34)

![p34 Ours 2: Fast WAM도 Embodied PT O/X 비교가 있었으면 더 좋았을 듯](figures/11_p34.png)

(슬라이드 이미지) 제목 "...충분히 좋다2". 표는 논문 Table 1(RoboTwin). 빨간 점선이 **Motus** 두 줄(`Motus`, `Motus from WAN2.2`)과 **LingBot-VA** 두 줄(`LingBot-VA`, `LingBot-VA from WAN2.2`)을 묶는다. 아래 한 줄: "Fast WAM도 Embodied PT O/X 비교가 있었으면 더 좋았을 듯".

🎓 강의 메모: 교수는 이 표 뒤에 일반 주의를 길게 했다(CLOVA 41:41-43:02). VLA 계열에서는 아직 "이렇게 하면 잘 된다"는 정석이 정해지지 않았고, pre-training을 하는 설정과 안 하는 설정, 데이터셋을 쓰는 설정과 안 쓰는 설정 등 설정이 매우 많다. 그래서 논문을 읽을 때 이 설정을 먼저 읽고 나머지를 읽기를 추천한다고 했다. "뭐가 좋아요, 뭐가 좋아요" 하고 한참 써 놓고 나중에 보니 설정이 달라서 좋았던 것일 수 있기 때문이다. 가장 심각한 것은 성공/실패를 실제 로봇으로 쟀는가 시뮬레이션으로 쟀는가이며 "이것도 아주 큰 문제"라 비교할 때는 동등한 기준을 맞춰야 한다(종합 9.6절에 정리).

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

핵심은 점선의 두 쌍이다. 같은 모델에서 수련 단계(embodied PT)만 빼 보는 실험이다. Motus와 LingBot-VA는 **같은 모델에서 embodied PT를 뺀 행("from WAN2.2")이 각각 10점, 12점 가까이 낮다**(87.8 → 77.3, 92.2 → 80.6). Fast-WAM은 PT 없이 91.8로 **PT를 쓴 LingBot-VA(92.2)에 거의 닿는다.** 그래서 슬라이드는 "Fast-WAM은 pretraining이 없어도 된다"는 주장이 설득력이 있다고 본다. 그러나 **Fast-WAM 자신의 ✓/✗ 비교는 없다.** 즉 "Fast-WAM에 embodied PT를 더하면 얼마나 오르는가"는 알 수 없고, "from WAN2.2" 행의 학습(training) 조건이 Fast-WAM과 얼마나 같은지(백본, 학습 step, 데이터)도 표만으로는 판단할 수 없다. 논문의 결론도 "대규모 사전학습(pretraining) 데이터와 모델 규모의 효과를 보는 것"을 향후 과제로 남긴다.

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
| 학습(training) 때 영상 co-training | **강조**: 영상 예측이 만드는 "세계 표현"이 행동(action)에 도움(성능 이득의 대부분). **희생**: 학습 비용(영상 branch 포함) |
| 추론(inference) 때 영상 생성 안 함 | **강조**: 지연 190 ms, 오류가 섞인 상상에 끌려가지 않음. **희생**: 미래 foresight를 명시적으로 쓰지 않음, 해석 불가 |
| $f_0$만 보는 행동(action) + 미래 영상 못 보는 mask | **강조**: 학습(training)-추론(inference) 일치, 캐시 1회. **희생**: 미래에 대한 직접 단서 없음 |
| MoT shared attention | **강조**: 영상 backbone의 표현을 행동(action)이 층마다 읽음(pi0의 별개 가중치(weights)와 같은 철학). **희생**: 모델이 6B로 큼 |
| 글은 T5 cross-attention | **강조**: 글 조건이 모든 그룹에 균일. **희생**: VLM 같은 문장 이해, 웹 상식 지식은 없음 |
| embodied PT 생략 | **강조**: 로봇 데이터 사전학습(pretraining) 비용 절약. **희생**: PT를 더했을 때의 이득이 확인되지 않음 |

### 스스로 점검 (6절)

1. **Q.** Fast-WAM은 학습(training)과 추론(inference)에서 영상을 어떻게 다르게 쓰는가? **A.** 학습: 미래 영상 예측을 보조 목표로 함께 학습. 추론: 미래 영상 없이 현재 프레임 $f_0$ 한 번 forward로 K/V만 얻고 행동(action)만 denoise.
2. **Q.** 행동(action) 토큰이 미래 영상 토큰을 보지 못하게 하는 이유는? **A.** 추론(inference) 때 미래 영상이 없으므로 학습(training)-추론 입력을 일치시키려고.
3. **Q.** 슬라이드 p30의 x4의 근거는? **A.** 논문 초록의 "over 4x faster than existing imagine-then-execute WAMs"와 Fig. 4의 810 ms(IDM) 대 190 ms(4.26배). Joint는 580 ms로 약 3.05배.
4. **Q.** LIBERO에서 w.o. video co-train과 Fast-WAM의 평균 차이는? **A.** 97.6 - 93.5 = 4.1점.
5. **Q.** Embodied PT가 무엇이고 Fast-WAM은 쓰는가? **A.** 비디오 백본을 대규모 로봇 데이터로 한 번 더 학습하는 일. Fast-WAM은 쓰지 않는다.
6. **Q.** p34의 지적은? **A.** Motus와 LingBot-VA는 PT O/X 비교가 있는데 Fast-WAM은 없어 PT의 효과를 알 수 없다.

---
