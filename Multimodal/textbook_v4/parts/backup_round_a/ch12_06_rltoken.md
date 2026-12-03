
## 5. Sample-efficient online RL은 state representation에 달렸다 (슬라이드 p18-p19)

### 5.1 문제: VLA 전체에 RL을 바로 붙이면 (p18)

![p18 Sample efficient online RL. Sample-efficient online RL depends on the choice of state representation. (Before) Applying RL directly to the full VLA -> computationally expensive & sample-inefficient -> embeddings in each VLA transformer layer are high-dimensional (hard to learn)](figures/12_p18.png)

**슬라이드가 말하는 것** (슬라이드):

- "Sample-efficient online RL depends on the choice of **state representation**." (굵은 글씨)
- **(Before)** Applying RL directly to the full VLA
  - -> **computationally expensive & sample-inefficient**
  - -> **embeddings in each VLA transformer layer are high-dimensional** (hard to learn)

**풀어 읽기** (슬라이드 + 논문 IV-A절): 논문은 같은 말을 이렇게 쓴다. "VLA 전체에 RL을 바로 적용하는 것은 빠른 실세계 적응과 맞지 않는다. 표현이 고차원이고, 수십억 파라미터 모델의 온라인 갱신은 계산적으로 비싸고 sample-inefficient하다. 동시에 VLA가 웹과 로봇 데이터로 사전학습하며 얻은 표현을 쓰고 싶다. 그러나 트랜스포머 VLA의 **어느 특징이 온라인 RL에 좋은 표현인지** 명확하지 않고, **각 층의 임베딩은 고차원**이다." 그래서 목표를 이렇게 정한다. "RL을 위한 **압축된 임베딩**으로, 과제에 관련된 정보는 보존하면서도 가벼운 온라인 actor-critic 학습에 쓸 만큼 작은 것."

**"state representation(상태 표현)"이란** (일): RL의 critic은 Q(s, a)를, actor는 pi(a|s)를 **s로부터** 계산한다. 그러므로 **s를 어떤 숫자 벡터로 쓰는가**가 학습의 쉬움을 좌우한다. 기초 1의 격자에서는 s = (x, y) 두 숫자면 충분했다. 로봇에서는 "물체가 어디 있고, 그리퍼는 어디 있고, 지금 해야 할 지시는 무엇인가"가 s에 들어 있어야 한다. 가장 쉬운 답은 "카메라 영상 픽셀 전체"지만 그것은 수십만 개의 숫자라서 소수의 성공/실패 신호로 학습하기에는 너무 크다.

> 🎓 강의 메모: 교수는 "온라인 RL을 sample-efficient하게 하려면 **스테이트 표현을 잘해야 한다**"고 말한 뒤, 격자에서는 (0,0)이 곧 상태이지만 VLA에서는 카메라 입력으로 물체와 그리퍼 위치를 알아야 하고 지시문도 반영해야 한다고 짚었다. 그리고 "이 state를 잘 표현해야 이 action이 잘 나올 것"이라고 했다. VLA에 온라인 RL을 바로 하는 것은 "몇 빌리언씩 하는 모델"이라 당연히 비효율이고, 더구나 **모든 레이어의 embedding들**이 너무 많아 곤란하다고 했다.

![RL의 상태로 쓸 후보들. VLA 모든 층 임베딩, 마지막 층 토큰 전부, 평균 풀링, ResNet-10, RL token의 크기와 장단점](figures/12_diag_state_choices.png)

**(일: 직접 그린 표, 근거는 논문과 슬라이드)** RL의 상태로 쓸 수 있는 후보를 크기와 장단점으로 비교했다. 맨 위 "모든 층의 전체 임베딩"이 가장 정보가 많지만 가장 크고, 어느 층의 어느 토큰이 유용한지도 모른다(p18의 지적). 마지막 층 토큰 전부(M x 2048)는 식 (1)의 입력이다. 그래도 여전히 M배 크다. 평균 풀링 같은 단순한 요약은 논문에서 비교하지 않았다(그러므로 이 줄은 필자의 가상 후보이며 장단점은 추정이다). 논문이 **실제로 비교한 대안**은 ImageNet으로 사전학습한 ResNet-10 인코더(ablation "w/o RL token")이고, 이 경우 처리량이 크게 떨어진다(9절). RL token은 크기는 1 x 2048이지만 **재구성 손실이 정보를 남기도록 압박**한다는 점이 다르다. 그 대가는 "정밀한 정보가 실제로 보존되었는가"를 복원 오차만으로는 보장할 수 없다는 점이다(12절).

### 5.2 해법: RL Token (p19)

![p19 Sample efficient online RL 계속. (Ours) RL Token! 빨간 화살표가 "state representation"에서 "RL Token!"으로 향한다](figures/12_p19.png)

**슬라이드가 말하는 것** (슬라이드): p18에 **(Ours) RL Token!**이 빨간 글씨로 덧붙는다. 빨간 화살표가 맨 위 "state representation"에서 "RL Token!"으로 이어져 **RL token이 곧 이 논문이 제안하는 state representation**임을 보인다. 한 줄 요약: (Before) 거대한 임베딩 위에서 RL -> (Ours) **작은 한 개의 토큰** 위에서 RL. 다음 절이 그 내부다.

**스스로 점검 (5절)**

1. Q. 슬라이드가 "sample-efficient online RL이 달려 있다"고 한 것은? A. state representation의 선택.
2. Q. VLA 전체에 RL을 바로 적용할 때의 문제 둘은? A. 계산이 비싸고 sample-inefficient하다. 각 층의 임베딩이 고차원이라 학습이 어렵다.
3. Q. "RL token"은 무엇을 대신하는가? A. VLA의 고차원 임베딩을 대신하는 작은 state 표현(1 x 2048).

## 6. RL Token: VLA의 지식을 한 개의 토큰으로 읽어 내기 (슬라이드 p20-p25)

p20부터 p25는 **같은 그림(논문 Fig. 2) 위에 요소를 하나씩 더하는 build**다. 이 절은 p20에서 그림 전체를 한 번 읽고, p21-p25에서 더해지는 이름과 식을 차례로 푼다. 그리고 마지막에 **블록 하나하나가 왜 그렇게 생겼는지(설계 선택의 의미)** 를 따로 정리한다. 이 절이 이 장의 심장이다.

### 6.1 정의와 전체 그림 (p20)

![p20 RL-Token. a learned readout embedding that summarizes the VLA's knowledge into a small vector serving as the RL state. 오른쪽에 논문 Figure 2](figures/12_p20.png)

**슬라이드가 말하는 것** (슬라이드): **"RL-Token: a learned readout embedding that summarizes the VLA's knowledge into a small vector serving as the RL state."** 풀어 쓰면 "VLA의 지식을 **작은 벡터 하나**로 요약해서 **RL의 state로 쓰는, 학습된 readout(읽어내기) 임베딩**"이다. 빨간 화살표가 이 정의에서 그림 맨 위의 빨간 상자 "RL token, 1 x 2048"로 이어진다.

![p20 확대: 논문 Fig. 2. RL token 1 x 2048, encoder transformer, decoder transformer, image embeddings N x 2048, pi 0.6 vla, action expert, noise, prompts](figures/12_p20_crop_a.png)

![논문 Fig. 2 원본(논문 그림): Details on RL token extraction. 출처: Xu 등, RL Token, Fig. 2](figures/12_paper_rlt_fig2.png)

**그림 읽기: 블록 하나씩, 아래에서 위로** (슬라이드 이미지, 논문 Fig. 2 캡션: "RLT adds an encoder-decoder transformer to a pretrained VLA. It produces a compressed embedding of the VLA representation (the RL token). This representation then enables data and parameter efficient fine-tuning during online RL."):

1. **맨 아래**: 카메라 영상 3장, 프롬프트("insert screw", "fold laundry"). p12와 같은 VLA 입력이다.
2. **가운데 파란 띠 "pi_0.6 vla (SigLIP 400M + Gemma 4B)"** 와 오른쪽의 **action expert (860M)**. 노이즈에서 **action chunk**(초록 띠)가 나온다. 이 경로는 **원래의 행동 생성 경로**이고 이 논문이 건드리지 않는다.
3. **파란 띠의 위쪽 줄 타원들**: VLA **마지막 층의 출력 토큰**들. 여기서 위로 올라가는 화살표가 **"image embeddings, N x 2048"** 이라는 상자로 들어간다. 이것이 RL token의 **재료**다. (위쪽 줄이 마지막 층임은 p21, p23의 빨간 직사각형 강조와 논문 본문 "final-layer token embeddings"로 확인된다.)
4. **encoder transformer(왼쪽)**: 가장 위 칸의 노란 타원 **e_rl**("e_r l"로 표기)이 입력 열에 **추가로 붙는다**. 파란 타원들(왼쪽 열)은 image embeddings가 입력으로 들어가는 자리이고, 인코더 **출력(오른쪽 열)의 맨 아래 노란 타원**이 e_rl 위치의 출력이다.
5. **RL token 1 x 2048(빨간 상자)**: 인코더 출력의 그 노란 타원에서 화살표가 위로 올라가 RL token이 된다. 같은 화살표가 오른쪽 **decoder transformer**의 첫 칸(노란 타원)으로도 들어간다.
6. **decoder transformer(오른쪽)**: 첫 칸이 RL token이고, 오른쪽 열의 파란 타원들에는 **옆에서 들어오는 화살표**가 있다. 정답 토큰(image embeddings)이 **teacher forcing**으로 들어가는 경로로 읽힌다(p25 설명과 일치).
7. **왼쪽과 오른쪽을 잇는 긴 선**: image embeddings 상자에서 올라가는 선이 인코더 입력 열과 디코더 쪽 열 **양쪽**으로 갈라진다. 같은 VLA 임베딩이 **인코더의 입력이자 복원의 정답**이라는 뜻이다.

> **그림 읽기의 한계**: 슬라이드와 논문 그림은 인코더와 디코더의 층 수, 헤드 수, 폭을 적지 않는다. 본문도 "lightweight encoder transformer"라고만 쓴다. 따라서 g_phi와 d_phi의 크기는 **확인 불가**다. 또 그림은 "N x 2048"이라 쓰지만 식은 같은 토큰 개수를 M으로 쓴다(논문은 "z_{1:M}의 각 z_i는 입력 토큰 하나의 임베딩"이라고만 한다). 이 장은 N = M으로 읽는다(추정). 폭 2048이 VLM의 은닉 크기 그대로인지, 별도의 사영인지도 적혀 있지 않다(확인 불가).

![RL token 추출(Stage 1)과 사용(Stage 2)의 블록 구성과 텐서 모양. 입력 -> 동결 VLA -> 마지막 층 토큰 -> 인코더 -> RL token, 디코더와 재구성 손실, actor/critic](figures/12_diag_rltoken_blocks.png)

**(일: 직접 그린 도식, 식 (1), (2)와 논문 Fig. 2에 근거)** 위 그림은 논문 그림에 **텐서 모양**과 **무엇이 얼어 있고 무엇이 학습되는가**를 더해 다시 그린 것이다. 아래에서 위로 한 블록씩 읽자. "무엇인가 -> 입력/출력 모양 -> 계산 -> 왜 있는가 -> 없애면 어떻게 되는가" 순서다.

**블록 A. 동결 VLA(pi 0.6).**
- 무엇인가: 영상과 글을 한 줄의 토큰으로 읽는 VLM 본체(SigLIP + Gemma)와 action expert. 10장, 11장의 VLM과 VLA 그대로다.
- 입력 -> 출력: (카메라 3대 영상, 지시문) -> ① **마지막 층의 토큰 임베딩 z_{1:M}**(M x 2048) ② **참조 행동 덩어리 ã**(H x 14 = 50 x 14, RL은 앞 10 x 14 = 140). 두 출력이 서로 다른 길로 나간다.
- 계산: 사전학습 가중치로 forward만 한다. **이 장의 어느 단계에서도 RL의 gradient를 받지 않는다**(Stage 2에서는 완전 동결, Stage 1의 L_ro에 대해서도 동결).
- 왜 있는가: 웹과 로봇 데이터로 이미 배운 **지각과 행동 사전지식**의 전부다. "무엇이 어디 있는가"를 이해하고 합리적인 행동을 제안하는 능력이 여기서 나온다.
- 바꾸면: VLA를 갱신하면(전체 RL 미세조정) 계산과 데이터가 폭증하고 일반화가 흔들린다(기초 5). 얼려 두는 대가는 개선의 상한이 VLA가 제안할 수 있는 행동 근처로 제한될 수 있다는 점이다(일).

**블록 B. 마지막 층 토큰 임베딩 z_{1:M}.**
- 무엇인가: VLA 마지막 층이 내보낸 **토큰별 벡터 M개**. 각 벡터는 2048개 숫자다. "VLA가 이 장면을 읽고 난 뒤의 마지막 층 속마음"이다.
- 무엇을 담고 있는가: 영상 토큰의 마지막 층 벡터에는 그 위치의 시각 내용뿐 아니라 attention으로 다른 토큰(다른 영상 조각, 지시문)에서 모은 정보가 섞여 있다(일반적인 트랜스포머의 성질, 일). 지시문의 영향은 이미 영상 토큰의 벡터에 스며 있을 수 있다(추정: 11장의 pi 계열은 영상과 글을 한 prefix로 읽는다).
- 왜 마지막 층인가: 논문은 "어느 층의 어떤 특징이 좋은 표현인지 명확하지 않다"고 쓰고 마지막 층을 택한다. **다른 층과 비교한 실험은 제시하지 않았다**(확인 불가). 마지막 층은 모든 이전 층의 계산이 끝난 가장 가공된 표현이라는 점이 자연스러운 이유일 것이다(추정).
- 이 장에서의 크기: M은 논문에 없다(확인 불가). 크기 감각을 위해 768로 가정하면 1,572,864개 숫자다(기초 5).

> 🎓 강의 메모: 교수는 "이 토큰은 맨 처음에 있는 토큰이나 중간에 있는 토큰이 아니라 **마지막 레이어 토큰**을 쓴다"고 짚었고, 여기에 붙는 임베딩 하나가 **learnable**이라고 설명했다.

**블록 C. 학습되는 읽기 임베딩 e_rl.**
- 무엇인가: 특수 토큰 `<rl>`의 id에 대한 **학습되는 임베딩 벡터**(1 x 2048). 논문은 e_rl = e_phi(<rl>)라고 쓴다. 단어 임베딩 표의 한 줄과 같은 꼴이다(일).
- 계산: 입력과 무관한 **학습 상수**다. 인코더 입력 열의 **맨 끝(M+1번째)** 에 이어 붙는다.
- 왜 있는가: 인코더의 self-attention 안에서 이 자리는 다른 모든 토큰의 정보를 "끌어와" 섞는다. 그래서 **이 자리의 출력이 전체의 요약**이 된다. 빈 자리에 "요약을 담아 오라"고 시키는 질문 토큰이다.
- 없애면: 요약 자리를 어디서 읽을지 정할 수 없다. 평균 풀링 같은 고정 규칙으로 대체해야 하고, 그러면 "어느 토큰이 중요한지"를 학습할 수 없다(일).

**블록 D. 인코더 transformer g_phi.**
- 입력 -> 출력: [z_1, ..., z_M, e_rl] ((M+1) x 2048) -> 같은 길이의 (M+1) x 2048. 출력의 **(M+1)번째 위치의 벡터 1 x 2048이 RL token**이다.
- 크기: "lightweight encoder transformer"라고만 쓰여 있다. 층 수와 폭은 확인 불가다.
- 왜 transformer인가: 입력이 토큰의 열이고 "어떤 토큰을 얼마나 볼지"를 학습해야 하므로 attention이 자연스럽다. 이 크기의 열을 한 벡터로 줄이는 데 필요한 학습 파라미터가 작다는 것이 "경량"의 뜻이다.

**블록 E. 디코더 transformer d_phi와 선형 투영 h_phi, 그리고 손실 L_ro.**
- 입력 -> 출력: [RL token, sg(z_1), ..., sg(z_{M-1})] (M x 2048) -> d_phi -> h_phi -> **ẑ_1, ..., ẑ_M**(M x 2048). i번째 출력이 i번째 임베딩 z_i를 맞히려 한다.
- 왜 있는가: **RL token을 "정보를 담은 벡터"로 강제하기 위해서**다. RL token에서 원래 임베딩들을 복원할 수 있어야 하므로, 복원에 필요한 정보가 RL token에 들어갈 수밖에 없다. 이것이 **병목(bottleneck)** 이다. 학습이 끝나면 디코더는 버려도 된다. RL에서 쓰는 것은 **인코더의 RL token뿐**이다(일, 논문 IV-B에서 RL은 z_rl만 사용).
- 없애면: 인코더가 아무 벡터나 내도 손실이 없어서 RL token에 정보가 담긴다는 보장이 사라진다.

**블록 F. 정지 기울기 sg.**
- 무엇인가: 값은 그대로 쓰되 그쪽으로 gradient를 흘리지 않는 연산이다. z에 sg를 씌운 z-bar를 쓴다.
- 왜: 복원 손실이 **VLA를 바꾸지 않게** 하려고. 복원을 쉽게 하려고 VLA가 임베딩을 바꾸는 것(정답이 움직이는 것)을 막는다.

> 🎓 강의 메모: 교수는 RL token의 모양을 "dimension이 엄청 작다"고 하며 **1 x 2048**을 디코드해서 다시 **원래의 이미지 임베딩이 나오도록 reconstruction**하는 encoder-decoder 형태라고 설명했다(녹취는 "1x2"까지만 들린다). 이 설명은 정확하다. 디코더가 복원하는 대상은 **원본 사진의 픽셀이 아니라 VLA 마지막 층의 임베딩**이다.

> **자주 하는 혼동**: RL token이 "원본 이미지를 압축한 코드"라고 오해하기 쉽다. 아니다. 인코더의 입력은 VLA가 **이미 처리한** 마지막 층 임베딩(M x 2048)이고, 디코더가 복원하는 것도 그 임베딩이다. 이 논문의 실험은 과제마다 지시문이 고정이라 **언어 임베딩은 이 단계에서 뺀다**(논문 IV-A: "we drop language embeddings in this step").

### 6.2 인코더와 디코더의 이름 (p21)

![p21 RL-Token 계속. Encoder-decoder(빨간 글씨). 그림 속 encoder transformer에 g_phi, decoder transformer에 d_phi, RL token에 z_rl 기호가 붙고 빨간 사각형이 인코더-디코더 부분과 VLA 마지막 토큰 줄을 강조](figures/12_p21.png)

**슬라이드가 말하는 것** (슬라이드, 슬라이드 이미지): p20의 정의에 **"Encoder-decoder"**(빨간 글씨)가 더해지고 화살표가 그림의 인코더-디코더 묶음을 가리킨다. 그림에는 새 기호가 붙었다.

- encoder transformer = **g_phi**, decoder transformer = **d_phi**, RL token = **z_rl**.
- VLA의 파란 띠 **위쪽 줄 전체를 감싸는 작은 빨간 직사각형**: "RL token의 재료는 이 줄(마지막 층 토큰)"이라는 표시다.

두 모듈이 모두 **phi**를 첨자로 쓴다는 것은 둘의 파라미터를 합쳐 phi라고 부른다는 뜻이다. 선형 출력 투영 h_phi도 phi에 속한다(p25).

### 6.3 RL token을 만드는 식 (p22)

![p22 RL-Token 계속. 큰 회색 화살표가 "pretrained VLA for state s, language instruction l"에서 식 z_rl = g_phi((z_{1:M}, e_rl))_{M+1}로 향한다](figures/12_p22.png)

**그림 읽기** (슬라이드 이미지): 큰 회색 화살표가 왼쪽 아래의 "pretrained VLA for state s language instruction l"에서 오른쪽 위 식으로 올라간다. 식은 다음이다.

> **z_rl = g_phi( [ z_{1:M}, e_rl ] )_{M+1}**  (논문 식 (1))

**읽는 법** (논문 IV-A, 일):

1. **[ z_{1:M}, e_rl ]**: VLA의 마지막 층 토큰 임베딩 M개를 늘어놓고 그 **끝에** 학습되는 임베딩 e_rl 하나를 붙인다. 길이 M+1의 열이다.
2. **g_phi( ... )**: 이 열을 인코더 transformer에 통과시킨다. self-attention 층은 입력과 같은 길이를 내므로 출력도 길이 M+1의 열이다.
3. **( ... )_{M+1}**: 출력 열에서 **M+1번째 위치**, 즉 e_rl이 있던 자리의 벡터만 꺼낸다. 이것이 **RL token z_rl**이다.

전체 모양은 [M x 2048, 1 x 2048] -> (M+1) x 2048 -> 1 x 2048이다.

![토이: 토큰 4개, 폭 2에서 e_rl 자리의 출력이 주의(attention) 가중 평균처럼 요약을 만드는 모습과, 디코더의 재구성 손실 계산](figures/12_diag_rltoken_toy.png)

**(일: 직접 계산한 토이)** 왼쪽 그림은 토큰 4개(z_1 = (1.0, 0.0), z_2 = (0.8, 0.2), z_3 = (0.0, 1.0), z_4 = (0.1, 0.9), 폭 2로 줄임)를 e_rl이 읽는 모습이다. 이 자리가 토큰마다 주의 가중치 0.40, 0.30, 0.15, 0.15를 준다면 출력은 0.40 x (1.0, 0.0) + 0.30 x (0.8, 0.2) + 0.15 x (0.0, 1.0) + 0.15 x (0.1, 0.9) = **(0.655, 0.345)** 다. 진짜 인코더는 여러 층과 여러 헤드로 이를 반복하므로 이것은 단순화한 비유다. 핵심은 **e_rl은 입력과 무관한 상수이지만, 그 자리의 출력은 입력 전체에 의존하는 요약**이라는 점이다. 이것은 BERT의 [CLS] 토큰이나 10장의 BLIP-2의 Q-Former가 쓰는 "학습되는 읽기 전용 토큰"과 같은 계열이다(일, 비교는 필자의 것. 논문은 [CLS]와 직접 비교하지 않는다). 평균 풀링과 다른 점은 **무엇에 주의를 줄지를 학습**한다는 것이다.

**병목은 어디에 있는가** (일): RL token의 **채널 폭은 2048**로 VLA 토큰 하나의 폭과 같다. 줄어드는 것은 **토큰 개수**(M개 -> 1개)다. 모든 정보가 한 개의 2048차원 벡터를 지나야 하므로 그곳이 병목이다. 논문의 표현: "RL token의 표현은 디코더가 입력을 복원할 수 있을 만큼의 정보를 담아야 하기 때문에 병목으로 작용한다."

![인코더와 디코더의 토큰 배치와 attention 마스크. 인코더는 (z_1..z_M, e_rl) 전체가 서로 보이고, 디코더는 (z_rl, z_1..z_{M-1})에서 인과 마스크](figures/12_diag_enc_dec_masks.png)

**(일: 직접 그린 도식)** 왼쪽은 M = 4로 줄인 토큰 배치다. 인코더 입력은 [z1, z2, z3, z4, e_rl](길이 5)이고 5번째 출력이 RL token이다. 디코더 입력은 [z_rl, sg(z1), sg(z2), sg(z3)](길이 4)이고 위치 i의 출력이 z_i를 맞힌다. **입력이 한 칸 밀려 있는** 이유는 첫 입력이 RL token이기 때문이다. 가운데와 오른쪽은 누가 누구를 볼 수 있는가(attention 마스크)다. 인코더는 요약을 만들어야 하므로 **모든 토큰이 서로 보이는 양방향**이 자연스럽다. 디코더는 "자기회귀" 복원이므로 i번째 출력이 **앞(i 이전) 입력만** 보는 **인과(causal) 마스크**(아래 삼각)일 것이다. 다만 **논문은 마스크 구조를 명시하지 않았으므로 이 두 마스크는 모두 추정**이다. 마스크가 이렇다면 의미는 이렇다. 디코더의 첫 위치는 RL token만 보고 z_1을 맞혀야 하고, i >= 2에서는 RL token과 **정답 z_1..z_{i-1}** 을 함께 본다.

### 6.4 VLA의 마지막 층 임베딩 z (p23)

![p23 RL-Token 계속. 식 z = f(s, l; theta_vla)와 "final-layer token embeddings from pretrained VLA"가 파란 띠 위쪽 줄 옆에 추가된다](figures/12_p23.png)

**슬라이드가 말하는 것** (슬라이드 이미지): VLA 파란 띠 옆에 **z = f(s, l; theta_vla)** 와 "**final-layer token embeddings from pretrained VLA**"가 붙는다.

**기호 읽기** (논문 IV-A): **s**는 로봇 상태(카메라 영상 등 관측), **l**은 언어 지시, **theta_vla**는 사전학습된 VLA의 파라미터, **f(s, l; theta_vla)** 는 VLA 마지막 층이 내는 **토큰별 임베딩의 집합 z**다. 이 계산은 **chunk 경계마다 한 번**(0.2초마다) 현재 관측에 대해 일어난다. 따라서 RL token은 **현재 순간의 관측에서만** 만들어진다(과거 기록을 담지 않는다. 일). 6.7의 설계 논의에서 이것이 의미하는 바를 본다.

### 6.5 학습되는 임베딩 e_rl과 토큰 집합 z_{1:M} (p24)

![p24 RL-Token 계속. learned embedding e_rl 라벨과 z_{1:M} = {z_1, ..., z_M}이 인코더 왼쪽에 추가된다](figures/12_p24.png)

**슬라이드가 말하는 것** (슬라이드 이미지): 인코더의 입력 쪽에 두 가지가 표시된다. **learned embedding e_rl**은 인코더에 추가되는 특수 토큰이고(논문: e_rl = e_phi(<rl>)), **z_{1:M} = {z_1, ..., z_M}** 은 VLA 마지막 층의 토큰 임베딩을 M개로 나열한 것이다(각 z_i는 입력 토큰 하나에 대응).

**모양 정리** (일): M x 2048의 z_{1:M}에 e_rl(1 x 2048)을 이어 붙이면 입력은 (M+1) x 2048이다. 학습 파라미터는 e_rl 자체(2048개)와 인코더와 디코더의 가중치, h_phi다.

> 🎓 강의 메모: 교수는 이 슬라이드에서 색깔(노란 타원이 무엇인지)이 헷갈린다고 했고 "중요한 건 아니니까 제가 까먹었을 거예요"라고 넘어갔다. 그림에서 노란색은 e_rl과 그 출력(RL token)이다.

### 6.6 자기회귀 재구성 목적함수 (p25)

![p25 RL-Token 계속. 빨간 글씨 "Autoregressive reconstruction objective (teacher forcing on image embeddings)"와 식 L_ro, "linear output projection h_phi"](figures/12_p25.png)

![p25 확대 (위): 식 z_rl = g_phi(...)와 재구성 목적 L_ro의 식, 그림 속 g_phi, d_phi, z_rl 기호](figures/12_p25_crop_a.png)

![p25 확대 (아래): 식 z = f(s, l; theta_vla)와 VLA 마지막 층 토큰 줄의 빨간 강조](figures/12_p25_crop_b.png)

**슬라이드가 말하는 것** (슬라이드 이미지): 오른쪽에 빨간 글씨 "Autoregressive reconstruction objective (**teacher forcing on image embeddings**)"와 식이 있다. 식 아래에 "linear output projection h_phi"가 적혀 있다.

> **L_ro = E_D [ sum_{i=1}^{M} || h_phi( d_phi( [ z_rl, z-bar_{1:i-1} ] ) )_i - z-bar_i ||^2 ]**  (논문 식 (2))

**기호를 하나씩** (논문 IV-A):

- **D**: 이 과제의 **작은 시연 데이터셋**(논문은 small task-specific demonstration dataset). 기댓값은 시연 샘플들에 대한 평균이다.
- **z-bar_i = sg(z_i)**: VLA 임베딩에 **정지 기울기**를 씌운 것. 값만 쓰고 VLA 쪽으로는 gradient를 보내지 않는다.
- **[ z_rl, z-bar_{1:i-1} ]**: 디코더의 입력 열. **맨 앞이 RL token**이고 뒤에 **정답 앞 i-1개**가 붙는다.
- **d_phi(...)_i**: 디코더 출력 열의 **i번째 위치**. 입력의 i번째가 z-bar_{i-1}이므로 이 위치는 "i번째 토큰을 맞힐 차례"다.
- **h_phi**: 디코더 출력(은닉 벡터)을 원래 임베딩 공간(2048차원)으로 되돌리는 **선형** 층.
- **|| ... ||^2**: 예측과 정답 임베딩의 **제곱 오차**.
- **sum_{i=1}^{M}**: M개 토큰 전부에 대한 합.

**말로 풀면**: "RL token 한 개와 앞쪽 정답 일부만 보고도 VLA의 마지막 층 임베딩 M개를 **앞에서부터 하나씩 복원**할 수 있게 하라." LLM이 문장을 다음 단어로 학습하듯 다음 임베딩을 예측하는데, 입력으로 **모델 자신의 예측이 아니라 정답**을 주는 것이 **teacher forcing**이다.

**토이: 손실 한 번 계산** (일). 위 토이 그림의 오른쪽 표가 이것이다. 정답 z = [(1.0, 0.0), (0.8, 0.2), (0.0, 1.0), (0.1, 0.9)], RL token z_rl = (0.655, 0.345)라고 하자. 디코더가 i = 1에서는 z_rl 그대로, i >= 2에서는 "정답 바로 앞 토큰과 z_rl의 평균"을 낸다고 단순화하면 예측은 (0.66, 0.34), (0.83, 0.17), (0.73, 0.27), (0.33, 0.67)이고 토큰별 제곱 오차는 0.238, 0.002, 1.058, 0.104, 합 L_ro = **1.401**다. 학습은 이 값이 줄도록 g_phi, d_phi, h_phi, e_rl을 갱신한다(진짜 디코더는 훨씬 똑똑하다. 숫자는 흐름을 보이기 위한 것이다). VLA는 sg 때문에 이 gradient를 받지 않는다.

> 🎓 강의 메모: 교수는 이렇게 설명했다. RL token이 reconstruction을 잘하면서도 dimension을 엄청 낮추도록, 압축을 잘하고 decode를 잘하게 만드는 방식으로 학습했다. 그리고 reconstruction을 "통으로" 하지 않고 **autoregressive하게** 하는 이유를, VLA가 뱉은 토큰들이 LLM이니까 autoregressive하게 나온 것에 맞춘 것이라고 말했다. 이 이유는 **교수의 해석**이다. 논문은 자기회귀 복원을 택한 이유를 따로 쓰지 않았다(확인 불가). 또 VLM 본체의 한 층의 임베딩들은 한 번의 forward로 병렬로 계산된 것이라 "자기회귀로 나온 것"이라는 설명은 엄밀하지 않을 수 있다(일).

**학습 데이터와 VLA의 미세조정** (논문 IV-A, 부록 B). RL token의 파라미터 phi는 **과제별 시연 소량**으로 학습한다. VLA는 L_ro에 대해서는 얼려 있지만 선택적으로 VLA 자체의 지도 미세조정(SFT) 손실과 **함께** 학습한다(알고리즘 1의 3행: min over phi, theta_vla of L_ro(phi) + alpha L_vla(theta_vla). alpha > 0일 때만 theta_vla가 갱신된다). 이 논문의 실험에서는 "과제별 시연 1~10시간으로 **VLA를 미세조정하면서 RL token을 함께 학습**"해서 기본 VLA를 만들었다(VI-B절). 이후 theta_vla와 phi를 모두 **동결**하고 온라인 RL에 들어간다. 과제당 **2000~10000 gradient step**이다(부록 B).

### 6.7 설계 선택의 의미: RL token을 이렇게 만든 이유 (일, 논문에 근거)

위 블록들을 "무엇을 얻고 무엇을 잃는가"로 다시 정리한다. 모델이 어떤 정보를 어디에 쓰는지의 관점이다.

| 설계 선택 | 얻는 것 | 잃는 것 / 깨질 수 있는 것 | 근거 |
|---|---|---|---|
| **전체 특징 대신 병목 토큰 한 개** | RL이 소화할 크기(M x 2048 -> 1 x 2048). 작은 MLP로 학습 가능. sample-efficiency | 1 mm 같은 미세 정보가 토큰에서 사라질 수 있다. 복원 오차가 작아도 "RL에 필요한 정보"가 보존되었는지는 별개 | 논문 IV-A, ResNet-10 대비 성능(9절) |
| **마지막 층 임베딩을 재료로** | VLA가 이미 행동 생성을 위해 가공한 정보를 재사용 | 다른 층이 더 나을 가능성은 검증하지 않음 | 논문 IV-A(층 비교 없음) |
| **학습되는 e_rl로 읽기(readout)** | 어느 토큰이 중요한지를 학습으로 정함 | 인코더가 작아서 표현력이 제한될 수 있음(크기는 확인 불가) | 식 (1) |
| **재구성(decoder) 손실로 정보 보존 압박** | RL token이 임베딩 전체를 복원할 정보를 담음. 과제 레이블 없이(보상 없이) 학습 가능 | 복원 대상(마지막 층 임베딩) 전체를 평균적으로 보존하려 하므로 **정밀 구간의 정보에 특별한 우선순위는 없다**(추정) | 식 (2) |
| **teacher forcing** | 학습이 안정적이고 병렬 계산 가능 | 디코더가 정답 앞부분을 보므로 RL token에 "모든 것"을 담을 압력이 약해질 수 있다. 첫 토큰만 RL token에 전적으로 의존. 논문에 이 효과의 분석은 없음 | 식 (2), 일 |
| **언어 임베딩 제외** | 과제마다 지시문이 고정이므로 상수 정보를 압축에서 뺌 | 여러 지시문을 한 RL token으로 다루는 일반 설정은 이 실험에서 검증 안 됨 | 논문 IV-A |
| **VLA 동결 + RL token 동결** | RL 동안 상태 표현이 고정되어 critic의 목표가 흔들리지 않음. 계산이 가벼움 | RL이 상태 표현을 과제에 맞게 더 고치지 못함 | 논문 IV-B |
| **과제별 소량 시연으로 학습** | 인코더-디코더를 가볍게 | 과제마다 새로 학습(공유 여부는 확인 불가) | 논문 부록 B |
| **현재 관측에서만 RL token 계산** | 간단, 지연이 작음 | 과거 이력(맥락)은 RL token에 없음. 시간 정보는 고유수용 상태(속도)로만 보충 | 일 |

**이 선택이 모달리티 사용에 갖는 의미** (일): RL token은 **영상(과 영상에서 읽은 지시)을 위주로 한 요약**이다. 로봇 자신의 몸 상태(고유수용)는 RL token에 포함되지 않고 **별도 채널로 actor/critic에 직접 연결**된다(7절). 정밀한 접촉에서 필요한 "내 손이 지금 어디/얼마나 빨리 움직이는가"는 영상보다 고유수용 값이 더 직접적이기 때문일 것이다(추정). 지시문은 과제 단위로 고정이라 RL 단계에서 새로 중요하지 않다. 그래서 이 설계는 "**영상에서 읽은 장면 이해는 RL token으로, 몸 상태는 숫자 그대로, 행동 제안은 참조 행동으로**" 세 갈래로 정보를 나누어 작은 네트워크에 준다. 이 나눔이 7절의 입력 x = (z_rl, s^p)와 ã다.

**스스로 점검 (6절)**

1. Q. RL token의 모양과 만드는 위치는? A. 1 x 2048. 인코더 입력의 (M+1)번째 위치(e_rl 자리)의 출력.
2. Q. z, z_{1:M}, e_rl은 각각 무엇인가? A. z는 VLA 마지막 층의 토큰 임베딩 f(s, l; theta_vla), z_{1:M}은 그 M개의 집합, e_rl은 인코더에 추가되는 학습 임베딩.
3. Q. 디코더가 복원하는 대상은? A. 원본 이미지가 아니라 VLA 마지막 층 임베딩 z-bar_i. (슬라이드의 "teacher forcing on image embeddings")
4. Q. stop-gradient는 무엇을 막는가? A. L_ro의 gradient가 VLA로 흐르는 것.
5. Q. 병목은 채널 폭인가 토큰 개수인가? A. 토큰 개수(M -> 1). 폭은 2048로 같다.
6. Q. 디코더는 RL 단계에서 쓰이나? A. 쓰이지 않는다. 학습 때 RL token이 정보를 담도록 압박하는 장치이고 RL은 z_rl만 쓴다.
7. Q. 인코더와 디코더의 attention은 어떻게 다를 것으로 추정되나? A. 인코더는 양방향(전부 서로 보임), 디코더는 자기회귀라 인과 마스크. 논문은 명시하지 않았다.
