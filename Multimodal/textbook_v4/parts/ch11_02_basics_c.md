### 기초 6. Diffusion과 flow matching: 노이즈에서 행동(action)을 깎아 내기

#### 6.1 한 문장 직관

조각가가 돌덩이에서 조각상을 깎아 내듯, **무작위 노이즈 덩어리에서 시작해 여러 번에 걸쳐 조금씩 다듬어 진짜 행동(action) 열로 만드는** 생성 방법이다. 이미지 생성 모델(지난 장들의 rectified flow, video model)이 쓰는 방식을 **행동 열**에 그대로 적용한 것이 diffusion policy / flow matching policy다. "노이즈에서 행동으로"의 길을 모델이 배운다.

#### 6.2 flow matching을 숫자로 따라가기 (pi0 규약)

이 식들이 하려는 말은 이렇다. 노이즈에서 정답까지 곧은 길을 긋고, 그 길 위 어느 지점에서든 "정답 쪽으로 어떻게 가야 하는가"를 모델이 맞히게 한다. 용어: $A$는 정답 행동(action) chunk(예: 50 x 18개 숫자), $\epsilon\sim\mathcal N(0,I)$는 같은 모양의 가우시안 노이즈, $\tau\in[0,1]$은 **flow 시간**이다. **pi0는 $\tau=0$이 순수 노이즈, $\tau=1$이 정답 행동**으로 둔다 (논문). 노이즈와 정답을 $\tau$ 비율로 섞은 "노이즈 낀 행동"은

$$A^\tau=\tau A+(1-\tau)\,\epsilon,\qquad u=\frac{dA^\tau}{d\tau}=A-\epsilon$$

이다. 첫 식은 "$\tau$가 0이면 노이즈, 1이면 정답이고 그 사이는 섞은 비율"이라는 말이고, 둘째 식은 이 직선 위를 걷는 속도가 $A-\epsilon$라는 말이다. 이 속도 $u=A-\epsilon$(정답 방향 벡터)가 "**정답 속도장(velocity field)**"이다. 모델 $v_\theta(A^\tau,\,o)$는 관측(observation) $o$(이미지, 글, 상태)를 보고 이 속도를 맞히도록 학습한다. 아래 식은 "모델이 낸 속도와 정답 속도의 차이를 제곱해 평균 낸 값을 줄여라"는 뜻이다.

$$\mathcal L(\theta)=\mathbb E_{\tau,\epsilon,A}\big\|v_\theta(A^\tau,o)-(A-\epsilon)\big\|^2$$

- $v_\theta$: 모델이 낸 속도(화살표).
- $A-\epsilon$: 정답 속도.
- $\mathbb E_{\tau,\epsilon,A}$: $\tau$, $\epsilon$, $A$를 무작위로 뽑아 낸 평균.

**아주 작은 예(일)**: 행동(action)이 성분 2개, $A=(0.5,\,-0.2)$, 노이즈 $\epsilon=(0.1,\,-0.4)$, $\tau=0.3$이라 하자.

- 섞은 행동(action): $A^{0.3}=0.3A+0.7\epsilon=(0.15+0.07,\ -0.06-0.28)=(0.22,\,-0.34)$.
- 정답 속도: $u=A-\epsilon=(0.4,\,0.2)$.
- 모델이 $v=(0.3,\,0.3)$을 냈다면 손실(loss)은 $(0.3-0.4)^2+(0.3-0.2)^2=0.02$다.

![flow_toy 노이즈에서 행동까지 직선 경로와 Euler 10 step](figures/11_diag_flow_toy.png)

(일: 직접 그린 도식) 왼쪽: 노이즈 $\epsilon=(0.1,-0.4)$에서 정답 $A=(0.5,-0.2)$까지 직선. 점은 $\tau=0,0.1,\dots,1.0$이다. 오른쪽: **추론(inference)**은 노이즈에서 출발해 모델이 가리키는 속도 방향으로 조금씩 걷는다(Euler 적분). 나침반을 보며 열 걸음에 나눠 목적지로 가는 것과 같다. $\delta=0.1$이면 10걸음이고, $x\leftarrow x+\delta\,v_\theta(x,o)$를 10번 한다. 모델이 완벽해 $v=u$면 정확히 $A$에 도착한다. 이 표의 마지막 줄 $(0.50,-0.20)$이 그것이다. 실제 모델은 **분포 전체**를 근사하므로 이렇게 깔끔하지는 않다.

**추론(inference) 절차 요약**: (1) $x\leftarrow\epsilon\sim\mathcal N(0,I)$. (2) $\tau=0,0.1,\dots,0.9$에 대해 $x\leftarrow x+0.1\,v_\theta(x,o)$. (3) 최종 $x$가 행동(action) chunk다. pi0는 이렇게 **10 step**을 쓴다(논문).

**학습할 때 $\tau$를 어떻게 뽑는가.** 결론부터 말하면, 균등하게 뽑지 않고 노이즈가 많은 쪽(작은 $\tau$)을 더 자주 뽑는다. 어려운 문제를 더 자주 연습시키는 셈이다. pi0 논문은 $p(\tau)=\mathrm{Beta}\big(\tfrac{s-\tau}{s};1.5,1\big)$, $s=0.999$를 쓴다. 계산해 보면(일) $u=(s-\tau)/s\sim\mathrm{Beta}(1.5,1)$이라 평균 $\tau\approx0.40$이고 $P(\tau<0.5)=1-0.5^{1.5}=0.646$, 즉 **학습(training) 표본의 약 65%가 노이즈가 더 많은 절반**에서 나온다. 논문은 이유를 "관측(observation)이 매우 정보가 많아서 $E[A\mid o]$(관측을 보고 행동의 평균을 맞히는 일)가 이미지 생성보다 어려운 문제이기 때문"이라고 설명한다.

> **규약 주의.** 논문마다 시간 방향이 다르다. pi0, LingBot-VA: 0이 노이즈, 1이 데이터. Fast-WAM, ImageWAM: $y_t=(1-t)y+t\epsilon$로 쓰므로 **0이 데이터, 1이 노이즈**이고 타깃 속도는 $\epsilon-y$로 부호도 반대다. 모두 같은 직선 경로를 반대로 읽을 뿐이다 (논문).

#### 6.3 왜 다봉 행동(action)을 다룰 수 있는가

앞의 장애물 예시를 다시 보자. 정답이 $a=-1$ 또는 $+1$ 반반이다. 정확한 속도장(velocity field)을 계산하면($x_\tau=\tau a+(1-\tau)\epsilon$, 위 규약) $v(x,\tau)=\dfrac{E[a\mid x_\tau=x]-x}{1-\tau}$이고 $E[a\mid x]=\tanh\!\big(\tau x/(1-\tau)^2\big)$다 (일, 두 점 분포의 사후 평균). 말로 하면 "지금 있는 자리에서 볼 때 정답이 어디쯤일지(평균)를 향해 가는 속도"다. 이 속도장으로 가우시안 노이즈에서 Euler 10 step을 적분해 보았다.

![flow_multimodal 두 모드로 갈라지는 flow 경로](figures/11_diag_flow_multimodal.png)

(일: 직접 그린 도식) 왼쪽: 표본 40개의 경로. 같은 속도장(velocity field), 다른 시작 노이즈에서 출발한 경로가 중간에 **두 갈래**로 갈라져 -1 또는 +1로 간다. 가운데: $\tau=0$에서는 단봉 가우시안. 오른쪽: $\tau=1$에서 표본 300개가 모두 $\pm1$ 근처(가장 가까운 값이 $|x|=0.99996$)에 모였고 평균은 -0.13이다(우연한 편차, 기대값 0). 즉 **"평균인 0"으로 가는 표본은 하나도 없다.** 연속 값을 직접 내는 회귀 head는 평균 0을 내지만, 생성형 head는 표본마다 한 모드를 고른다. 갈림길에서 동전을 던져 길을 정하는 것과 같고, 노이즈의 무작위성이 그 동전(주사위) 역할을 한다.

**왜 "이산 토큰 분포"도 다봉을 다루는데 flow를 따로 쓰는가?** 토큰은 한 칸 단위로 분포를 표현하므로 가능하지만 해상도가 bin 너비로 제한되고 토큰 수가 늘어난다(기초 4). flow는 **연속값에서 고해상도로** 다봉을 표현한다. 필자의 정리(추정)다.

#### 6.4 비용: 한 chunk에 네트워크를 10번

flow/diffusion policy는 한 chunk를 만들려고 같은 네트워크를 여러 번 돌린다. Diffusion Policy는 DDIM 10 step으로 RTX 3080에서 약 0.1초 지연이라고 보고한다(논문). 이 비용을 줄이는 방법이 7절의 **KV cache + 작은 expert**다.

![dp_fig2 Diffusion Policy의 입력, 확산, 행동 열 출력](figures/11_paper_dp_fig2.png)

(논문: Diffusion Policy, Fig. 2) 일반적인 형태: 최근 관측(observation) $O_t$를 조건으로 행동(action) 열 $A_t$를 노이즈에서 $K$번 denoise해 출력하고, 예측한 $T_p$개 중 $T_a$개를 실행한다(receding horizon). 이 장의 모델은 조건 입력 $O_t$ 자리에 "VLM의 토큰들"이 들어간다고 생각하면 된다.

그림은 세 구역이다. **왼쪽**은 입출력이다. 위쪽 `Input: Image Observation Sequence`는 로봇 시점 이미지 몇 장과 `Robot Pose`(로봇 자세)이고, 아래쪽 `Output: Action Sequence`는 같은 장면에 행동(action) 열을 점으로 그린 것이다. 점이 흩어진 $A_t^K$(노이즈)에서 $A_t^3$을 거쳐 한 줄의 깨끗한 경로 $A_t^0$으로 모이는 모습이 denoising의 시각화다. **가운데** `a) Diffusion Policy General Formulation`은 최근 관측(observation) $O_t$($o_{t-2},o_{t-1},o_t$)를 조건으로 확산 모델(diffusion model) $\varepsilon_\theta(O,A,k)$가 `Action Sequence` $A_t$를 내는 구조이고, `Prediction Horizon` $T_p$ 중 앞의 몇 개($a_t..a_{t+3}$, 진한 칸)만 실행한 뒤 다음 관측 $O_{t+4}$로 넘어간다(receding horizon). **오른쪽** b)와 c)는 그 확산 모델의 두 가지 구현으로, b) CNN 기반은 관측을 FiLM으로 주입하고 c) Transformer 기반은 cross-attention으로 읽는다. 둘 다 `x K`로 표시된 만큼 반복한다. 이 장의 모델과 비교하면 **조건 입력 $O_t$ 자리에 VLM의 토큰이 들어가고 반복되는 네트워크가 작은 action expert로 바뀐 것**이 pi0다(4절). 즉 Diffusion Policy는 "행동만을 위한 작은 확산 모델", pi0는 "그 조건에 대규모 VLM을 붙인 것"으로 볼 수 있다(필자 정리, 추정).

#### 스스로 점검 (기초 6)

1. **Q.** pi0 규약에서 $\tau=0$과 $\tau=1$은 각각 무엇인가? **A.** $\tau=0$ 순수 노이즈, $\tau=1$ 정답 행동(action).
2. **Q.** $A=(0.5,-0.2)$, $\epsilon=(0.1,-0.4)$일 때 정답 속도는? **A.** $A-\epsilon=(0.4,0.2)$.
3. **Q.** Euler 10 step의 $\delta$는? **A.** 0.1.
4. **Q.** 정답이 -1/+1 반반일 때 MSE 회귀 head와 flow head의 출력은 어떻게 다른가? **A.** 회귀는 평균 0, flow는 표본마다 -1 또는 +1 근처.
5. **Q.** Fast-WAM이 pi0와 반대로 쓰는 것은? **A.** 시간 방향(0이 데이터, 1이 노이즈)과 속도 타깃의 부호($\epsilon-y$).

---

### 기초 7. Mixture / 별개 가중치(weights): 작은 action expert를 따로 두는 이유

#### 7.1 Transformer 한 층에는 무엇이 있는가

Transformer 한 층은 (1) attention: $W_Q,W_K,W_V$로 Q/K/V를 만들고 섞은 뒤 $W_O$로 내보내는 부분, (2) FFN(MLP): 각 토큰을 따로 변환하는 큰 행렬들로 이루어진다. **파라미터(가중치(weights))의 대부분은 이 행렬들에 있다.** 보통은 모든 토큰이 같은 행렬을 쓴다.

#### 7.2 Mixture of experts와 pi0의 방식

**Mixture of experts(MoE)**는 한 층에 "전문가"(행렬 묶음)를 여러 벌 두고 토큰마다 어떤 전문가를 쓸지 고르는 구조다. 병원 접수처가 환자를 증상별 진료과로 보내는 것과 같다. 보통은 **학습되는 라우터**가 고른다(sparse MoE). pi0는 전문가를 **2벌**만 두고 라우팅을 **토큰 종류로 고정**한다. 접수원 없이, 이미지와 글은 큰 전문가로, 상태와 행동은 작은 전문가로 무조건 보낸다는 규칙이다.

- 전문가 1 (VLM, 큼): 이미지와 글 토큰이 쓴다. PaliGemma 초기화. 폭 2048, MLP 16384, 18층.
- 전문가 2 (action expert, 작음): 상태와 노이즈 행동(action) 토큰이 쓴다. 처음부터 학습(training). 폭 1024, MLP 4096, 같은 18층. 약 300M 파라미터(parameter).

논문 표현: "각 토큰은 두 전문가 중 하나로 보내지고, **가중치(weights)는 transformer의 self-attention 층에서만 서로 상호작용한다**" (pi0 부록 B). 슬라이드 p14가 "VLM과 action model이 별개지만, Attention은 한 통이고 하나의 트랜스포머 안에서 토큰 종류에 따라 weight만 나눠 쓰는 구조"라고 요약한 바로 그것이다.

![moe_weights 별개 가중치와 한 통의 attention](figures/11_diag_moe_weights.png)

(일: 직접 그린 도식, 논문 부록 B 수치) 한 층에서 일어나는 일: (1) VLM 토큰은 VLM의 $W_Q,W_K,W_V$로, expert 토큰은 expert의 $W_Q,W_K,W_V$로 각자 Q/K/V를 만든다(위/아래 둘 다 같은 head 차원, 즉 같은 "공용 어휘"로 맞춘다). (2) 두 쪽의 Q, K, V를 **한 줄로 이어 붙여 한 번의 self-attention**을 계산한다(mask가 허용하는 만큼만 본다). (3) 결과를 토큰 종류별로 잘라 각자의 $W_O$와 FFN으로 돌려보낸다. 다음 층에서 이것을 반복한다.

모양으로 보면(일): VLM 토큰이 $n_v\approx788$개, expert 토큰이 $n_e=51$개(상태 1 + 행동(action) 50)일 때, 공동 attention의 점수 행렬은 $(788+51)\times(788+51)=839\times839$이다.

#### 7.3 왜 가중치(weights)를 따로 두는가

1. **다른 종류의 "말".** VLM 토큰은 단어와 이미지 의미가 담긴 벡터, 행동(action) 토큰은 관절 각도의 노이즈 낀 연속값에서 온 벡터다. 같은 행렬로 둘을 모두 처리하면 서로 간섭한다. 교수의 말을 풀면 "VLM의 feature space는 '셔츠' 같은 의미를 담고, action 쪽은 전혀 다른 공간에 산다" (🎓 강의 메모, CLOVA 20:30).
2. **VLM이 새 입력 때문에 흐트러지는 것을 줄인다.** 행동(action) 토큰은 VLM이 사전학습(pretraining) 때 본 적 없는 입력이라, 같은 가중치(weights)로 섞으면 사전학습된 표현을 해칠 수 있다. 논문이 가중치 분리 자체에 대해 쓴 말은 "성능이 개선되었다"뿐이고(IV절), 이 설명은 필자의 추정이다. 다만 mask 설계에서는 같은 취지("사전학습 입력이 새 입력을 보지 못하게 해 분포 변화를 최소화")를 논문이 직접 든다 (논문 부록 B).
3. **작게 만들 수 있다.** 행동(action) expert는 10번 반복해 돌려야 하므로 작을수록 빠르다. 폭이 절반(1024)이고 MLP가 1/4이라 FFN 파라미터(parameter)는 층당 대략 1/8 수준이다(일, FFN이 폭 x MLP 차원에 비례한다고 단순화). 두 전문가는 attention에서만 만나므로 폭과 MLP 차원이 달라도 된다(논문).
4. **Transfusion과 같은 계열.** 한 transformer에서 연속 출력은 flow matching, 이산 출력은 cross-entropy로 학습하는 구조(Transfusion)에서 영감을 받았고, 거기에 "로봇 전용 토큰은 별도 가중치(weights)"를 더해 성능이 올랐다고 논문이 적는다(pi0 IV절).

#### 7.4 cross-attention과의 관계

한 학생이 질문했고(CLOVA 19:11, 19:47) 교수가 답했다(20:30-22:28). **결론부터 말하면**, 교수는 이 구조를 encoder-decoder로 보기보다 **오른쪽은 generator, 왼쪽 VLM은 그 generator의 조건**으로 이해하라고 했고, 이는 결국 cross-attention과 같은 말이라고 했다. 학생의 질문은 "LLM은 원래 encoder-decoder에서 cross-attention을 하다가 decoder에서 self-attention만 하는 쪽이 더 잘 돼서 발전한 것 같은데, 왜 반대로 하는 쪽이 더 잘 되는가, 모달리티가 달라서인가"였다. 교수는 잘 이해하지 못한 부분을 되물었고, 학생이 다시 말했다: GPT처럼 토큰을 줄 세워 자기회귀(AR)로 계속 디코딩하는 쪽으로 발전했는데 여기서는 다시 cross-attention 같은 메커니즘으로 가는 것 같아 직관이 안 맞는다. 교수의 답은 세 단계였다. (1) 예전 encoder-decoder를 한 덩어리로 묶은 것은 입력과 출력의 modality가 같아서 괜찮았지만 여기서는 입력(이미지, 글)과 출력(행동)의 modality가 아주 다르고 토큰의 의미도 다르므로 둘을 나눈 것이 encoder-decoder처럼 보일 만하다. (2) 그러나 자기 생각에는 위처럼 보는 편이 좋다. 원래 generator에 글 조건을 cross-attention으로 주던 것을 똑같이 하려는 것이다. (3) "통으로 self-attention"이라고 했지만 정확히는 mask를 건 self-attention이라 화살표가 오른쪽으로만 가고, 오른쪽(action) 토큰이 Query, 왼쪽(VLM) 토큰이 Key/Value 역할을 하므로 결국 cross-attention과 같은 말이라고 했다(🎓 강의 메모). 정확히는 다음과 같다.

| | cross-attention | pi0식 공동 self-attention + mask |
|---|---|---|
| Q는 어디서 | 행동(생성) 쪽 | 행동(생성) 쪽 |
| K, V는 어디서 | 조건(VLM) 쪽 | 조건(VLM) 쪽 **+ 행동(action) 쪽 자신** |
| 조건 쪽이 서로를 볼 수 있나 | 해당 없음(조건은 입력일 뿐) | mask로 정함. pi0는 prefix 블록이 자기들끼리 양방향 |
| 층마다 갱신되나 | 보통 조건은 고정 또는 인코더 출력 | **층마다 양쪽이 함께 갱신**(같은 층 번호끼리 만남) |

즉 "행동(action) 토큰의 Q가 prefix 토큰의 K/V를 읽는" 부분은 cross-attention과 같지만, 한 열에 행동 토큰의 K/V도 함께 들어가 행동 토큰끼리의 self-attention도 한 번에 하고, 양쪽이 **같은 깊이(층)에서** 계속 정보를 주고받는다.

#### 7.5 세 가지 mask 모양 정리

| mask | 누가 누구를 보나 | 쓰는 곳 |
|---|---|---|
| causal | 자기보다 앞 토큰만 | OpenVLA(Llama 2), LingBot-VA(시간 방향) |
| prefix-LM | prefix 전체는 서로 양방향, 출력(suffix)만 causal | PaliGemma(이미지+프롬프트 = prefix) |
| blockwise causal | 블록 안은 양방향, 앞 블록은 볼 수 있고 뒤 블록은 못 봄 | pi0 (3블록: 이미지+글 / 상태 / 행동(action)) |
| 구조화 mask | 토큰 그룹별로 허용 칸을 직접 지정 | Fast-WAM(f0, 미래 영상, 행동(action) 5x5 그룹) |

(논문 + 필자 정리) 각 모델에서의 구체적 모양은 해당 절의 mask 도식에서 하나씩 그린다.

#### 스스로 점검 (기초 7)

1. **Q.** pi0의 mixture는 sparse MoE와 어떻게 다른가? **A.** 전문가가 2벌뿐이고, 학습되는 라우터 대신 토큰 종류(이미지/글 vs 상태/행동(action))로 라우팅이 고정되어 있다.
2. **Q.** 두 전문가는 어디서 상호작용하는가? **A.** self-attention 층에서만(Q/K/V를 한 열로 합쳐서). FFN과 투영 행렬은 따로다.
3. **Q.** 행동(action) expert를 작게 만드는 가장 큰 이유는? **A.** denoising을 10번 반복해야 하므로 한 번의 비용을 줄이려고.
4. **Q.** 공동 attention에서 점수 행렬 크기는? **A.** 전체 토큰 수의 제곱(예: 839 x 839).

---
