# Multimodal 서술형 연습문제 (덱별 + 교차 주제)

근거: 각 챕터 NN_*.md. (일)=일반지식. 덱별 5-7문항 + 교차 10문항.

---


- 근거: `01_intro.md`, `02_flowmatching.md`, `03_video_models.md`. 표기: 태그 없음 = 교재(강의) 내용, **(일)** = 일반 지식 보충. 수치는 각 장의 예시를 그대로 사용했다.
- 배점은 제안값(문항당 10점 기준)이다.

---

## 덱 01: Course Intro & 생성모델 기초

### 문제 1-1. 판별 AI와 생성 AI, 그리고 "무작위 입력"
**질문.** 판별 AI와 생성 AI를 입력/출력/학습 대상 관점에서 비교하고, 생성 모델의 입력이 왜 "무작위 값"인지 논증하라. 같은 조건(예: "빵")을 주고도 매번 다른 결과가 나오는 이유도 설명하라. **(배점 10점)**

**모범답안.**
1. 정의: 지능을 "입력을 받아 이해/생각 후 알맞은 출력을 내는 것"으로 좁히면 AI는 그 입출력 관계의 함수이다. 함수를 사람이 규칙으로 짜면 규칙 기반, 데이터로 파라미터를 학습하면 데이터 기반이다.
2. 판별: 입력=이미지, 출력=라벨(분류/이해). 학습 대상은 p(y|x) (일).
3. 생성: 출력이 이미지/텍스트 같은 새 데이터이고 입력은 랜덤 값(+조건). 학습 대상은 p(x) 또는 p(x|c) (일).
4. 왜 랜덤 입력인가: "코끼리 사진 하나 뽑아줘"에서 기존 사진 중 하나를 고르면 외워서 출력한 것이지 생성이 아니다. 그래서 "뽑기 쉬운 값(가우시안 등)"을 하나 얻고, 그로부터 사람이 그릴 법한 이미지를 만드는 함수를 학습한다.
5. Why: 샘플링이 쉬운 분포를 입력으로 쓰면 매번 새 출력이 나온다. 함수가 결정적이어도 입력이 랜덤이므로 출력 분포가 생기고, 이 출력 분포를 데이터 분포에 맞추는 것이 학습 목표이다.
6. 조건부 생성: f(z, c)에서 c는 같아도 z가 다르면 출력이 다르다. 토이 예(일): c="표범", z1=(0.3,-1.2) -> 이미지 A, z2=(1.1,0.4) -> 이미지 B. 교수가 "중요한 거 하나"로 강조한 점은 조건이 들어가도 랜덤 입력이 여전히 남아 있다는 것이다.
7. 결론: 판별은 결정적 매핑, 생성은 "분포에서 분포로의 매핑"이며 랜덤성이 핵심이다.

**채점 포인트.**
- 입력/출력/학습 대상 3항목 비교 (3점, p(y|x) vs p(x)는 (일))
- "암기 출력 방지 + 샘플링 쉬운 분포 -> 데이터 분포" 논리 (4점)
- 조건부에서도 랜덤 입력이 남아 다양성을 만든다는 설명 (3점)

---

### 문제 1-2. 언어 모델은 생성 모델인가
**질문.** 언어 모델을 이미지 생성과 대응시켜 "생성 모델"로 설명하라. 문맥 "비즈니스의 미래는" 뒤 후보 {밝다, 어둡다, 불확실하다}의 로짓이 [2, 1, 0]일 때 각 단어의 확률을 계산하고, 이 확률에서 어떻게 문장이 만들어지는지 설명하라. **(배점 8점)**

**모범답안.**
1. 대응: 조건 = 앞 문맥(질문), 랜덤성 = 확률적 샘플링, 출력 = 다음 토큰. 교수는 다음 단어가 확률 실험으로 정해지고 그 확률을 내는 함수를 학습한다고 설명했다.
2. 계산 (필자 토이, 일): softmax(l_i) = e^{l_i} / sum_j e^{l_j}.
   - 분모 = e^2 + e^1 + e^0 = 7.389 + 2.718 + 1 = 11.107.
   - P(밝다) = 7.389/11.107 = 0.665, P(어둡다) = 2.718/11.107 = 0.245, P(불확실) = 1/11.107 = 0.090. 합 = 1.
3. 생성 절차: 이 분포에서 한 단어를 샘플링해 문맥에 붙이고 다시 다음 단어 확률을 구한다(자기회귀 반복).
4. Why 생성 모델인가: argmax만 고르면 결정적이지만, 확률에서 뽑으므로 같은 문맥에서도 다른 문장이 나올 수 있다. 학습 대상은 p(다음 토큰 | 문맥)이다.
5. 이미지 생성과의 차이: 토큰 단위 순차 생성(느림) vs diffusion은 노이즈에서 반복 업데이트.

**채점 포인트.**
- 조건/랜덤성/출력 대응 (3점)
- softmax 수치 정확 (0.665/0.245/0.090) (3점)
- 샘플링 후 문맥에 붙여 반복(자기회귀) (2점)

---

### 문제 1-3. Score의 의미와 Langevin dynamics
**질문.** Diffusion 모델에서 score를 정의하고 "p(x)가 커지는 방향"이라는 의미를 설명하라. 왜 p가 아니라 log p의 gradient를 쓰는가? p = N(3, 1)에서 score를 유도하고, x0 = 1, eps = 0.5로 노이즈 항을 뺀 Langevin 업데이트를 3회 수행하라. **(배점 12점)**

**모범답안.**
1. 정의 (p.24): s_theta(x) ≈ grad_x log p(x). 점 x에서 확률(log density)을 가장 빨리 올리는 방향의 벡터이다. 모델은 좌표 x를 입력받아 그 점에서의 방향(벡터)을 출력한다.
2. 학습/생성 파이프라인 (p.24 도식): data samples ~ p(x) -> (score matching) -> scores s_theta -> (Langevin dynamics) -> new samples. 임의 점에서 시작해 score를 따라가면 데이터 분포 쪽 새 샘플에 도착한다.
3. 왜 log인가 (일): grad log p = grad p / p이므로 정규화 상수 Z가 미분에서 사라진다. 따라서 Z를 계산할 수 없는 분포에서도 다룰 수 있다.
4. 유도: log p = -(x-3)^2/2 + const -> score = -(x-3). x=1에서 +2(평균 방향), x=5에서 -2, x=3에서 0.
5. Langevin (결정적 버전, 일): x <- x + eps * score.
   - x0 = 1: score = 2 -> x1 = 1 + 0.5*2 = 2.
   - x1 = 2: score = 1 -> x2 = 2.5.
   - x2 = 2.5: score = 0.5 -> x3 = 2.75. 평균 3으로 수렴.
6. 노이즈 항 sqrt(2 eps) z를 빼면 모든 점이 모드(평균)로만 모인다. 분포 전체를 덮는 샘플을 얻으려면 노이즈 항이 필요하다 (일).

**채점 포인트.**
- score 정의와 직관(확률 증가 방향) (3점)
- log 사용 이유 (일, 정규화 상수 소거) (2점)
- 1D 가우시안 score = -(x-3) 유도 (3점)
- 3회 업데이트 결과 2, 2.5, 2.75 (3점)
- 노이즈 항의 역할 (1점)

---

### 문제 1-4. Forward noising의 닫힌 형태
**질문.** DDPM의 forward 과정이 x_t = sqrt(abar_t) x0 + sqrt(1-abar_t) eps로 쓰임을 이용해, x0 = 2.0, eps = -1일 때 abar = 0.64와 abar = 0.04에서 x_t를 계산하라. 이 결과가 "샘플링 쉬운 분포"를 만든다는 말과 어떻게 연결되는지 설명하라. **(배점 8점, 이 식은 강의 슬라이드에 없고 필자의 일 보충임)**

**모범답안.**
1. 식의 의미 (일): 신호 계수 sqrt(abar_t)와 노이즈 계수 sqrt(1-abar_t)의 제곱합이 1이라 분산이 보존된다.
2. abar = 0.64: x_t = 0.8*2 + 0.6*(-1) = 1.6 - 0.6 = 1.0. (0.64 + 0.36 = 1)
3. abar = 0.04: x_t = 0.2*2 + sqrt(0.96)*(-1) = 0.4 - 0.980 = -0.580. 신호 계수 0.2, 노이즈 계수 0.98로 신호는 거의 사라진다.
4. t가 클수록 abar_t -> 0이므로 x_t ≈ eps ~ N(0, I). 즉 데이터가 완전히 "뽑기 쉬운 가우시안"으로 바뀐다.
5. 생성은 이 과정을 역으로 수행: 가우시안 샘플에서 출발해 score(노이즈를 걷어내는 방향)를 따라 데이터로 돌아온다. 교수의 잉크 확산 비유와 일치한다: 퍼지는 정방향은 쉽고(닫힌 형태), 되돌리는 역방향을 학습한다.
6. 이미지에 적용하면 이미지(약 100x100x3=3만 차원의 한 점)에 노이즈를 알아볼 수 없을 때까지 가하고 되돌아가는 "화살표들"(score)을 배운다.

**채점 포인트.**
- 두 계산값 1.0, -0.580 (4점)
- 분산 보존(0.64+0.36=1) 언급 (1점)
- abar -> 0이면 N(0,I)이고 생성은 역과정이라는 연결 (3점)

---

### 문제 1-5. Diffusion에서 Flow matching으로
**질문.** Week2 intro에서 diffusion -> flow matching으로 간 동기를 설명하라. 노이즈 점 x0 = (-1,2), 데이터 점 x1 = (3,0)일 때 직선 보간의 속도와 t=0.25, 0.5에서의 위치, Euler 1 step 결과를 구하고, 경로가 직선이 아닐 때 왜 여러 step이 필요한지 서술하라. **(배점 12점)**

**모범답안.**
1. 동기: diffusion은 경로가 구불구불해 여러 step을 따라가야 해서 느리다(옛날엔 이미지 한 장에 10분). 한 번에 뽑고 싶다면 경로를 직선으로 만들면 한 번에 도착한다. 교수는 두 접근이 수학적으로 같다는 결과가 있으나 증명은 안 한다고 했다.
2. 학습 대상: diffusion = score, flow matching = 속도장 (일).
3. 계산 (일, 토이): x_t = (1-t)x0 + t x1, v = x1 - x0 = (4,-2).
   - t=0.25: 0.75*(-1,2) + 0.25*(3,0) = (0, 1.5).
   - t=0.5: (1, 1).
   - Euler 1 step(크기 1): x0 + 1*v = (3,0) = x1. 직선이면 정확히 도착.
4. 경로가 휘면 속도가 위치(와 시간)에 따라 달라지므로 시작점 속도 하나로는 1 step이 부정확하다 -> 여러 step 필요.
5. 교차 문제 (일): 쌍 A:(-1,2)->(3,0)와 B:(-1,0)->(3,2)는 (1,1)에서 교차하고 속도는 (4,-2), (4,2). 학습된 속도장은 평균 (4,0)을 내어 쌍 매칭이 섞이고 경로가 휜다. Rectify(재학습)하면 교차가 풀려 직선화된다.
6. 표 정리: Diffusion = 확률적/구불구불, 샘플링 비용 높음 / Flow matching = 직선화 가능(rectified), 적은 step.

**채점 포인트.**
- 동기(휘어진 경로 -> 많은 step -> 느림) (3점)
- (4,-2), (0,1.5), (1,1), 1 step = (3,0) 정확 (4점)
- 곡선이면 1 step이 부정확한 이유 (2점)
- 교차 시 평균 속도 문제 (일) (3점)

---

### 문제 1-6. 편향, 텍스트 모호성, 생성의 목표
**질문.** (a) 간호사/법관 프롬프트 사례로 보이는 문제를 설명하고, (b) "생성의 목표"를 교수의 표현으로 정의하라. (c) low-poly style horse 사례로 텍스트 프롬프트만으로 제어가 어려운 이유와 이를 보완하는 방법(Visual Style Prompting, ControlNet, DreamBooth)의 동기를 서술하라. **(배점 12점)**

**모범답안.**
1. (a) 간호사 프롬프트는 전부 여성 간호사, 법관/변호사 프롬프트는 남성 위주로 나온다. 모델은 데이터셋에 모인 분포대로 생성하기 때문에 데이터의 쏠림이 결과에 반영된다.
2. (b) 교수: 생성의 목표는 "데이터셋이 했었을 만한 기저의 확률분포와 최대한 맞아야 한다". 즉 f(x)의 출력 분포 = 데이터 분포. 따라서 편향은 모델의 결함이라기보다 목표를 충실히 달성한 결과이다.
3. 해결 방향: 편향을 반영/배제할지는 필요에 따라 다르므로 목적에 따라 데이터나 방법을 조정한다. 예: 다양한 low-poly horse를 원하면 데이터를 다양하게 모아야 한다. "대다수 홀스에 맞춘 결과물이 나온다".
4. (c) 텍스트에는 어쩔 수 없는 시각적 모호함이 있다. "low-poly style horse"는 다양한 이미지로 발산하므로, 스타일이 마음에 들어 horse만 car로 바꿔도 스타일이 달라진다.
5. 보완: 참조 이미지로 스타일을 고정(Visual Style Prompting, 교수 연구실; 세부 메커니즘은 슬라이드 제목에서 유추한 (일)), 말로 표현하기 어려운 포즈는 ControlNet(엣지/키포인트/깊이 이미지 조건), 특정 대상(우리집 강아지)은 DreamBooth 등 개인화.
6. 같은 맥락에서 Prompt-to-Prompt는 한 단어만 바꿔도 전체가 변하는 문제를 cross-attention 제어로 해결한다 (일, 원리).
7. 연결: 랜덤 입력(1-1), score(1-3), flow(1-5)는 모두 "분포를 맞춘다"는 한 목표의 다른 구현이다.

**채점 포인트.**
- 간호사/법관 사례와 "데이터 분포 반영" 인과 (3점)
- 생성의 목표 정의 (3점)
- 텍스트 모호성 설명 + 최소 2개 해법과 그 동기 (4점)
- 목적에 따른 데이터 조정 언급 (2점)

---

## 덱 02: Flow Matching / Rectified Flow

### 문제 2-1. Flow matching의 학습과 샘플링 전 과정
**질문.** Flow matching(선형 보간 버전)의 학습 절차와 샘플링 절차를 수식과 함께 설명하라. X0 = -1.0, X1 = 3.0, t = 0.25일 때의 학습 샘플 하나(입력, 정답)를 구하고, 네트워크 출력이 3.0일 때 손실을 계산하라. 또한 normalizing flow와의 차이를 한 문장으로 서술하라. **(배점 12점)**

**모범답안.**
1. 설정: source(X0 ~ p, 샘플하기 쉬운 가우시안), target(X1 ~ q, 데이터), 0≤t≤1. 이 덱은 X0 = 노이즈, X1 = 데이터. 모델은 속도장 u_t^theta를 학습한다.
2. 학습 (simulation-free): (i) 임의 짝 (X0, X1)을 뽑는다(독립 짝이어도 된다). (ii) X_t = (1-t)X0 + tX1. (iii) 시간 미분 dX_t/dt = X1 - X0 가 정답 속도. (iv) 손실 L = E ||u_t^theta(X_t) - (X1 - X0)||^2, MSE 하나.
3. 샘플링: X0 ~ p에서 시작해 ODE dX_t/dt = u_t^theta(X_t)를 수치 적분한다. Euler: X_{t+h} = X_t + h u_t^theta(X_t), 슬라이드 권장은 Midpoint. 교수 요약: "양쪽에서 샘플해 보간하고 속도를 학습, 그 속도를 따라가면 데이터 샘플이 나온다".
4. 수치: 정답 속도 u = 3.0 - (-1.0) = 4.0.
   - t=0.25: X_t = 0.75*(-1.0) + 0.25*3.0 = 0.0.
   - 학습 샘플 = (x_t=0.0, t=0.25) -> 정답 4.0.
   - 모델 출력 3.0이면 loss = (3.0 - 4.0)^2 = 1.0.
5. Why 속도인가: 속도는 시간 미분이라 국소 방향 벡터이고 정답이 보간의 미분으로 쉽게 만들어진다 (일). 관계식 dpsi_t/dt = u_t(psi_t): Velocity -> Flow는 ODE를 풀고, Flow -> Velocity는 미분.
6. normalizing flow와의 차이: normalizing flow는 가역 변환과 야코비안으로 likelihood를 정확히 계산하는 반면(일), flow matching은 속도장을 회귀로 학습하며 likelihood 계산이 없다. 교수도 "이름만 같고 다르다"고 경고했다.

**채점 포인트.**
- 학습식 X_t, 정답 속도, MSE (4점)
- 샘플링 = ODE 적분(Euler/Midpoint) (3점)
- 수치 계산 0.0, 4.0, loss 1.0 (3점)
- normalizing flow와의 구분 (2점)

---

### 문제 2-2. Marginal/Conditional 구조와 CFM loss, Guidance
**질문.** (a) 조건부 flow를 평균해 전체(marginal) flow를 만드는 방식과 FM loss vs CFM loss의 관계를 설명하라. (b) 학습 가능한 이유(왜 CFM을 써도 되는가)를 MSE의 성질로 설명하라. (c) 조건부 생성에서 CFG를 flow matching에 어떻게 적용하는지 쓰고, 무조건 속도 (1,0), 조건부 속도 (2,1), w=3일 때 값을 구하라. **(배점 14점)**

**모범답안.**
1. (a) 여기서 "조건"은 타겟 점 x1 하나이다. 조건부 경로 X_t = (1-t)X0 + t x1, 조건부 속도 u_t(x|x1). 전체는 평균: p_t(x) = E_{X1}[p_{t|1}(x|X1)], u_t(x) = E[u_t(X_t|X1) | X_t = x] (조건부 기대).
2. Marginalization trick: marginal velocity가 marginal probability path를 generate한다 (p.19). 조건부 flow 각각이 p_{t|1}을 만들고, 연속 방정식이 pu에 대해 선형이므로 가중 평균으로도 p_t가 만들어진다 (일).
3. 손실: L_FM = E||u^theta(X_t) - u_t(X_t)||^2 (marginal 속도는 계산 불가능), L_CFM = E||u^theta(X_t) - u_t(X_t|X1)||^2 (계산 가능). Theorem: grad L_FM = grad L_CFM (값은 상수 차이).
4. (b) (일) MSE 최소화자는 조건부 평균이므로, X1에 대해 평균하면 최적해가 E[u(.|X1)|X_t=x] = marginal u가 된다. 교수는 "이 증명은 중요하지 않다"고 했고 결론(그래디언트 동일)만 알면 된다.
5. (c) 조건 y를 네트워크 입력에 넣어 하나의 네트워크로 모든 조건을 학습한다: u_t^theta(x|y). CFG (Gaussian path 가정): ũ = (1-w) u_t(x) + w u_t(x|y).
6. 수치: w=3이면 ũ = (-2)(1,0) + 3(2,1) = (-2,0) + (6,3) = (4,3). w=1이면 (2,1)(가이던스 없음), w=0이면 (1,0)(무조건). w>1은 조건 방향으로 외삽한다.
7. Why 동작하나(일): Gaussian path에서 score와 속도가 선형 관계라 score 기반 CFG 식이 속도에 그대로 적용된다. 이 덱은 이 관계를 증명하지 않는다. 교수도 CFG 수식은 깊게 다루지 않았다.

**채점 포인트.**
- marginal = 조건부의 조건부 기대 (3점)
- FM vs CFM: 계산 가능성, 그래디언트 동일 (3점)
- MSE 최적해 = 조건부 평균 설명 (일) (3점)
- CFG 식과 (4,3) 계산, w의 의미 (5점)

---

### 문제 2-3. 직선이 완전히 되지 않는 이유 (교차 문제)
**질문.** 선형 보간으로 학습한 flow matching의 궤적이 왜 완전한 직선이 아닌지 설명하라. X0 = (-1,1) -> X1 = (1,-1)와 X0' = (-1,-1) -> X1' = (1,1) 두 쌍으로 t=0.5에서의 상황을 수치로 보이고, 이 점에서의 최소 손실을 구하라. 그리고 rectified flow의 "no crossing"이 ODE의 어떤 성질에서 오는지 서술하라. **(배점 12점)**

**모범답안.**
1. 원인: 정답 속도 X1 - X0는 (X0, X1) 쌍을 알아야 정해지지만 네트워크 v_theta는 (X_t, t)만 입력받는다. 무작위 짝의 직선들이 중간에서 교차하면 같은 (x,t)에 여러 정답이 존재한다. 교수: "교차점에서는 구분할 수 없고 강물처럼 퍼진다".
2. 수치: 쌍 1의 속도 u = (2,-2), 쌍 2의 속도 u' = (2,2). t=0.5에서 둘 다 X_t = (0,0).
3. MSE 최적 예측은 평균 ((2+2)/2, (-2+2)/2) = (2,0). 이것이 marginal velocity u_{0.5}((0,0)).
4. 남는 분산(손실 최솟값) = ((0)^2 + (-2)^2 + 0^2 + 2^2)/2 = 4 > 0. 이 점에서는 완벽 피팅이 불가능하다.
5. 결과: ODE로 따라가면 원래 짝과 다른 경로를 타며 궤적이 교차점에서 꺾이거나 휜다. 교수: "플로우 매칭도 여전히 뽀글뽀글하다. 완전히 일직선은 불가능".
6. 따라서 1-rectified flow = 선형 보간 flow matching과 학습식이 동일하지만, 학습된 흐름은 직선이 아니다 (p.33 "Not straight!").
7. no crossing: ODE에서는 (x,t)마다 속도가 하나로 정해지므로 두 궤적이 같은 (x,t)에서 만나면 이후 같은 경로가 된다(해의 유일성, 일). 따라서 학습된 flow는 교차 대신 "재배선(rewire)"된다.
8. 한계: 1-rectified flow는 iterative sampling이 필요하며 아직 straight하지 않다 -> reflow의 동기.

**채점 포인트.**
- 쌍 의존 정답 vs (x,t) 입력의 불일치 (3점)
- (2,-2), (2,2) -> (2,0), 손실 4 (4점)
- ODE 유일성 기반 no crossing/재배선 (3점)
- 1-rectified flow의 한계와 reflow 연결 (2점)

---

### 문제 2-4. Reflow의 절차와 세 가지 성질
**질문.** Reflow 절차를 단계별로 쓰고, 이론적 성질 세 가지(transport cost 감소, straightness, marginal preserving)를 설명하라. 소스 A(-1,1), B(-1,-1), 타겟 C(1,-1), D(1,1)에서 초기 쌍 A->C, B->D와 reflow 후 쌍 A->D, B->C의 총 길이를 비교하라. **(배점 14점)**

**모범답안.**
1. 절차: (1) 무작위 쌍으로 1-rectified flow 학습. (2) 학습된 flow를 시뮬레이션해 Z0 = X0 -> Z1을 얻는다. (3) 새 쌍 (Z0, Z1)로 다시 선형 보간 Z_t = tZ1 + (1-t)Z0, 속도 회귀 -> 2-rectified flow. (4) 반복: Z^{k+1} = RectFlow((Z0^k, Z1^k)).
2. (1) Transport cost: Theorem 3.5, 모든 convex cost c에 대해 E[c(Z1 - Z0)] ≤ E[c(X1 - X0)]. 교차하는 선분을 재배선하면 삼각부등식으로 합이 같거나 줄어든다 ("두 변의 합 > 나머지 한 변").
3. 수치 (일): A->C, B->D 길이는 각각 sqrt(2^2 + 2^2) = 2.828이고 합 5.657. A->D, B->C는 각각 2.0이고 합 4.0. 감소율 (5.657 - 4.0)/5.657 = 29.3%. AD, BC는 평행(속도 (2,0), (2,0))이라 교차가 사라져 속도 충돌이 없다.
4. (2) Straightness: k가 커질수록 경로가 직선에 가깝다. S(Z) = ∫E||(Z1-Z0) - Ż_t||^2 dt, 0이면 완전 직선. Reflow step 대비 cost와 straightness가 급감한다 (p.41).
5. (3) Marginal preserving (Theorem 3.3): Law(Z_t) = Law(X_t) for all t. 짝은 바뀌어도 각 시각의 분포는 유지된다. 교수 직관: 중간에서 "들어가는 flow = 나가는 flow". 식 증명보다 결론("각 t의 분포가 보존")을 기억하라고 함.
6. Why 중요한가: 짝이 바뀌어도 타겟 분포 Z1 ~ X1이 유지되므로 reflow가 생성 분포를 해치지 않는다는 이론적 보장이다. 단 이는 완벽 학습일 때의 보장이며 실제는 drift가 생긴다 (2-6).

**채점 포인트.**
- 4단계 절차, 특히 "새 쌍(Z0,Z1) 재학습" (3점)
- cost 감소 + 삼각부등식/재배선 (3점)
- 수치 5.657 -> 4.0, 29.3% (3점)
- straightness 정의/경향 (2점)
- marginal preserving의 의미와 "이상적 학습" 단서 (3점)

---

### 문제 2-5. 직선화의 목적은 무엇인가 (Euler 오차 계산)
**질문.** "flow를 직선으로 만드는 이유는 품질을 올리기 위함인가, step을 줄이기 위함인가?"라는 학생 질문에 교수가 어떻게 답했는지 서술하고, X0 = -1.0, 정확해 X1 = 3.0, 진짜 속도 u(t) = 2 + 4t일 때 Euler 1/2/4 step 오차를 계산하라. 직선(속도 4 상수)일 때와 대조하라. **(배점 12점)**

**모범답안.**
1. 교수 답(Q&A): 정답 속도를 만 번에 나눠 짧게 가면 정확하나 오래 걸린다. 4 step처럼 적게 가면 "특별한 걸 하지 않아도 그냥 빨라진다. 다만 많이 틀린 곳에 도착한다". 직선화는 같은 4 step으로 오차 없이 도착하게 하는 것이다.
2. 요지: 직선화 = 적은 step에서의 정확도 향상(속도 이득). 충분히 많은 step에서는 직선이든 아니든 정확하다. 비용 예: 50 step이면 네트워크를 50번 태운다.
3. 직선: 속도 4 상수, h=1 -> -1 + 4 = 3.0 (정확). h=0.5 두 번 -> 1.0 -> 3.0. 스텝 수와 무관하게 정확.
4. 곡선 (설명용 가상, 일): ∫_0^1 (2+4t) dt = 4라서 정확해 3.0.
   - 1 step: -1 + 1*u(0) = -1 + 2 = 1.0, 오차 2.0.
   - 2 step(h=0.5): -1 + 0.5*2 = 0.0, 이어 0.5*u(0.5) = 0.5*4 = 2.0 -> 2.0, 오차 1.0.
   - 4 step(h=0.25): u = 2, 3, 4, 5 -> -0.5, 0.25, 1.25, 2.5, 오차 0.5.
5. 오차가 step 수에 반비례해 줄지만 0이 되지는 않는다. 이것이 교수가 말한 "곡선 쪽에서는 오차가 많다"의 정량적 모습이다.
6. 연결: Euler 1 step 결과는 x0 + u(x0, 0)이므로 초기 속도만 맞으면 1 step이 성공한다 -> IVD가 1 step 품질의 대리 지표 (2-6). 또한 무작위 쌍의 교차 평균 속도 때문에 1 step이 두 모드의 중간으로 갈 수 있다 (일).

**채점 포인트.**
- 교수 답의 요지 (속도/정확도 트레이드오프) (4점)
- 직선: step 무관 정확 (2점)
- 곡선 오차 2.0, 1.0, 0.5 (4점)
- 1 step = x0 + u(0)와 IVD 연결 (2점)

---

### 문제 2-6. Reflow의 drift, Conic reflow, 평가 지표
**질문.** (a) fake pair만으로 reflow하면 왜 target 분포에서 drift하는지 설명하고, 1-step과 multi-step 품질이 각각 어떻게 변하는지 쓰라. (b) Conic reflow의 아이디어(real pair + perturbation)를 설명하라. (c) Curvature와 IVD를 정의하고 IVD가 왜 1-step 품질 지표인지 서술하라. (d) LSUN Bedroom 결과(1-step Euler FID 139.98 -> 26.54)를 해석하라. **(배점 16점)**

**모범답안.**
1. (a) 1-rectified flow는 target을 완벽히 맞추지 못하므로 생성 샘플 Z1 = v(Z0)의 분포 pi_1'는 실제 데이터 pi_1과 약간 다르다. Reflow는 fake pair (Z0, Z1)만 학습하므로 pi_1'을 타겟으로 삼아 편향이 누적된다 (distribution shift, 일). 모델은 자기 출력 분포에서만 정확하고 실제 데이터 위의 점에서는 속도를 학습한 적이 없다.
2. 결과: 1-step 품질은 reflow 후 개선(Boosting)되지만 multi-step 품질은 Degradation. KL divergence가 reflow step 1->19에서 약 1.4->5.5로 증가(그래프 근사). 교수 실험: 실제 샘플을 역적분 후 재적분(재구성)하면 fake는 잘 돌아오나 real은 많이 달라지고, reflow 단계가 올라갈수록 커진다.
3. (b) Fake pair (Z0,F, Z1,F)에 더해 real pair (Z0,R, X1) = (v^{-1}(X1), X1)을 쓴다. Z0,R는 실제 이미지를 역방향 ODE로 노이즈 쪽으로 보낸 점이며, 그 flow가 틀렸으므로 slerp 기반 섭동(perturbation, 강도 zeta)을 준다: Conic(X1, eps, zeta, t) = tX1 + (1-t) slerp(Z0,R, eps, zeta). 두 loss를 함께 학습한다.
4. slerp를 쓰는 이유(일): 고차원 가우시안은 반지름 sqrt(d) 구면 근처에 집중하므로 선형 보간이 아닌 구면 보간으로 섭동해야 노이즈 분포 위에 머문다. 원뿔(cone) 영역 그림이 이름 유래라는 정확한 서술은 확인 불가.
5. (c) Curvature S(Z) = ∫_0^1 E||(Z1 - Z0) - Ż_t||^2 dt: 전 경로에서 순간 속도가 직선 방향에서 얼마나 벗어나는가. IVD(Z, t0) = E||(Z1 - Z0) - Ż_{t0}||^2: 시작 시점의 속도 편차만 본다.
6. IVD가 1-step 대리 지표인 이유: Euler 1 step은 X0 + u(X0,0)이므로 첫 속도가 정답 방향에 가까워야 한다 (교수: "시작점의 벨로시티를 따라 원 스텝 샘플하면 엉뚱하게 도착").
7. (d) FID 139.98 -> 26.54로 1-step 품질이 크게 개선, RK(45 NFE) FID 24.76 -> 24.14로 multi-step 저하를 막는다. IVD 1.1790 -> 0.9103. 즉 1-step 이득을 유지하면서 drift를 억제한다. 교수는 "엄청 메이저 업그레이드는 아니고 연구실 업그레이드"라 소개했다.

**채점 포인트.**
- fake pair -> pi_1' 편향 누적 논리 (4점)
- 1-step 개선 vs multi-step 악화 (3점)
- conic reflow의 real pair + 섭동 + 두 loss (4점)
- Curvature/IVD 정의와 1-step 연결 (3점)
- LSUN 수치 해석 (2점)

---

## 덱 03: Video Models

### 문제 3-1. Inflation 방식과 그 한계 3가지
**질문.** 이미지 모델을 비디오로 "부풀리는(inflate)" 접근의 구성과 동기를 설명하고, 한계 세 가지를 각각 원인과 함께 서술하라. 왜 이 한계 때문에 video-native 설계로 이동했는가? **(배점 12점)**

**모범답안.**
1. 동기: 비디오 = 이미지 + 시간 축이라 연산/데이터가 폭증한다(30fps 1초 = 30장; 1280x720x3 이미지 1장 2,764,800 값, 15초 450장 약 1.24G 값). 작은 연구실은 어렵고, T2I 모델이 이미 잘 발전했으므로 이미지 모델을 불려 쓴다.
2. 구성 (p.4): Frozen T2I + temporal layer만 학습 + 공개 데이터셋/backbone. 예: Align your Latents(이미지 LDM 고정, 삽입된 temporal layer만 학습), AnimateDiff, VDM(factorized attention, 이미지+비디오 혼합 학습), HARIVO.
3. 한계 1: per-frame 2D VAE는 시간 중복을 압축하지 못한다. U-Net을 3D로 바꿔도 VAE는 프레임 한 장씩 태워야 해서 이웃 프레임의 유사성을 활용하지 못해 비효율이다.
4. 한계 2: factorized attention은 대각선을 못 따라간다. 공간 attention과 시간 attention을 따로 하면 시간+공간으로 동시에 이동한 위치(다음 프레임에서 조금 이동한 머리)와의 관계를 볼 수 없다. 시간축만 보면 같은 위치, 공간만 보면 같은 시각만 본다.
5. 한계 3: frozen image prior가 움직임 크기를 제한한다. 이미지 모델이 고정되어 있어 시간 축을 바꿔도 작은 움직임만 가능하다.
6. 결론: 세 한계는 각각 Latent(3D causal VAE), Architecture(full 3D attention DiT), 이미지 prior 의존 해소(비디오 데이터 직접 학습)로 대응되며, 4축 체크리스트(Latent/Architecture/Conditioning/Data)로 정리된다 (CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1).

**채점 포인트.**
- 구성(frozen + temporal layer + 공개 데이터)과 동기 (3점)
- 한계 3가지 각각의 원인 (6점)
- video-native 4축으로의 연결 (3점)

---

### 문제 3-2. HARIVO의 구성요소와 loss
**질문.** HARIVO의 네 가지 요소(Mapping network, regularization loss, smoothness loss, contrastive loss, frame-wise text tokens 중 핵심들)가 각각 무엇을 해결하는지 설명하라. 특히 (a) Mapping network의 필요성, (b) L_reg의 수식과 의미, (c) contrastive loss의 InfoNCE 계산(positive logit 2.0, negative 0.5/0.2/0.1)을 서술하라. **(배점 16점)**

**모범답안.**
1. (a) Mapping network: 이미지 모델은 입력 노이즈가 비슷하면 결과도 비슷하다(locally continuous). 이웃 프레임은 비슷해야 하므로 이웃 프레임의 입력 노이즈도 비슷해야 자연스럽다. 그러나 비디오 모델 입력은 비디오 크기의 독립 랜덤 노이즈라 이웃 프레임 노이즈가 무상관이다. 이 갭을 메우는 앞단 네트워크 l_theta^M이 노이즈를 이미지 모델이 받기 좋은 형태로 바꾼다. 이미지 모델은 얼려 있어 입력 쪽을 맞추는 것이다. 교수가 "제일 중요하게 생각했다"고 한 요소.
2. (b) L_reg = lambda_t || f_{l^M, theta, phi}(x_t,t,c) - f_{l^M, phi}(x_t,t,c) ||_2^2. phi = 얼린 이미지 모델, theta = temporal layer, 첫 항 = temporal layer 포함 비디오 출력, 둘째 항 = temporal layer 없는 이미지 모델 출력. 비디오 모델이 이미지 모델의 좋은 능력에서 "멀리 가지 마"라는 제약. 주 loss는 diffusion denoising loss + 이 regularization loss.
3. Smoothness: L_TRS = Σ_i Σ_{j=2..F} lambda_i |A_i^(j) - A_i^(j-1)|, 이웃 프레임의 self-attention map(레이어 i, 프레임 j)이 비슷해야 한다는 사전 지식(prior) 주입.
4. Contrastive: 같은 비디오의 두 프레임 feature는 유사, 다른 비디오는 비유사. positive = 같은 비디오 다른 프레임, negative = 이전 iteration에서 저장해 둔 다른 비디오 feature(매번 샘플링은 비싸므로). softmax + cross-entropy 형태.
5. (c) InfoNCE 계산 (일): 분모 = e^2.0 + e^0.5 + e^0.2 + e^0.1 = 7.389 + 1.649 + 1.221 + 1.105 = 11.364. p(pos) = 7.389/11.364 = 0.650, loss = -ln 0.650 = 0.430. positive가 3.0이면 20.086/(20.086+3.975) = 0.835, loss = 0.180. positive를 당기고 negative를 밀수록 loss가 감소.
6. Frame-wise text tokens: 같은 condition이면 같은 출력을 내려는 이미지 모델 때문에 이웃 프레임이 지나치게 비슷해진다. 프레임마다 다른 K개 토큰(F x K x D)을 텍스트 토큰에 붙인다. 빼면 이웃 프레임이 매우 비슷하고 움직임이 작아 "미끄러지듯" 걷고, 넣으면 움직임이 커지고 다리가 엇갈린다.
7. 교수: 아키텍처보다 loss가 중요하다. HARIVO는 "비디오에 대해 우리가 아는 추가 inductive bias".

**채점 포인트.**
- Mapping network의 필요성 논리 (4점)
- L_reg 수식과 각 항의 의미 (3점)
- smoothness/contrastive 목적 (3점)
- InfoNCE 수치 0.650, 0.430 (4점)
- frame-wise tokens와 ablation (2점)

---

### 문제 3-3. 3D causal VAE의 압축과 토큰 수
**질문.** 3D causal VAE의 "8x 공간, 4x 시간, 16 채널" 설정과 첫 프레임을 1프레임만 넣는 이유를 설명하라. 5초, 24fps(121프레임), 1280x720 비디오의 latent 프레임 수, latent 값 수, 압축비, patchify 2x2 후 토큰 수를 계산하고, per-frame 2D VAE였다면 full attention 비용이 얼마나 커지는지 구하라. **(배점 14점)**

**모범답안.**
1. 변화 1: 시간 축 압축. 이미지 VAE는 100프레임을 100번 태워야 하지만 3D VAE는 4프레임씩 묶어 latent로 보낸다. 슬라이드: "encoder never looks forward in time", 즉 causal이라 스트리밍 encode/decode가 가능하다. 슬라이드 요약: Compression -> less token budget, Split frames -> streaming.
2. 변화 2: 첫 latent는 4프레임이 아니라 1프레임. I2V에서는 첫 프레임을 이미지로 condition하는 경우가 많은데, VAE가 4프레임만 받으면 condition도 4프레임이 필요하기 때문. "causal 3D VAE가 이미 이미지 하나를 인코딩"하므로 추가 비용이 작다.
3. 계산: 121 = 1 + 4*30 -> latent 프레임 = 1 + (121-1)/4 = 31.
4. 공간: 720/8 = 90, 1280/8 = 160 -> latent 31 x 90 x 160 x 16 = 7,142,400 값.
5. 픽셀 121 x 720 x 1280 x 3 = 334,540,800 값 -> 압축비 ≈ 46.8배 (이상값 8x8x4 x 3/16 = 48에서 첫 프레임 효과로 소폭 감소).
6. Patchify 2x2 (일, DiT 통상): 프레임당 45 x 80 = 3,600 토큰, 총 3,600 x 31 = 111,600 토큰. 슬라이드 p.20의 N ≈ 10^5 (5 s, 720p)와 일치.
7. 2D VAE였다면 latent 프레임 121개 -> 토큰 3,600 x 121 = 435,600. full attention 비용 비 (121/31)^2 ≈ 15.2배. 시간 압축은 attention 비용에 제곱으로 효과.
8. 왜 100프레임을 한 번에 압축하지 않나: 압축만 보면 한 번에가 최선이지만 4/8프레임 단위로 인코딩해야 긴 비디오를 10초씩 이어 생성하는 스트리밍이 가능하다(월드 모델 떡밥).

**채점 포인트.**
- causal/시간 압축/스트리밍 설명 (3점)
- 첫 프레임 1프레임인 이유(I2V) (3점)
- 31, 7,142,400, 약 46.8배, 111,600 (5점)
- 2D VAE 대비 15.2배와 "제곱 효과" (3점)

---

### 문제 3-4. Factorized vs Full 3D attention
**질문.** Factorized attention과 full 3D attention의 연산 복잡도를 쓰고, S = 3,600, T = 31일 때 비용 비를 계산하라. factorized가 싼 이유와 그럼에도 full이 기본값이 된 이유를 서술하라. "대각선을 못 따라간다"의 의미도 함께 설명하라. **(배점 12점)**

**모범답안.**
1. 복잡도(슬라이드): factorized O(T S^2 + S T^2), full 3D O((TS)^2). T = 프레임 수, S = 프레임당 공간 토큰 수.
2. 싼 이유 (일): 공간 attention은 프레임별 S^2를 T번, 시간 attention은 위치별 T^2를 S번만 계산하므로 곱이 아니라 합이 된다.
3. 계산: TS = 111,600.
   - full: 111,600^2 ≈ 1.2455 x 10^10 쌍.
   - factorized: 31 x 12,960,000 + 3,600 x 961 ≈ 4.05 x 10^8 쌍.
   - 비 ≈ 30.7배, full이 약 31배 비싸다.
4. 대각선 문제: 사람이 다음 프레임에서 조금 이동하면 다음 프레임의 머리(Q)는 이전 프레임의 다른 위치의 머리와 연관된다. 시간축만 보면 같은 위치만, 공간만 보면 같은 시각만 보므로 시간+공간 동시 이동 관계를 연결할 방법이 없다.
5. Full이 기본이 된 이유: 슬라이드 "Full 3D attention by default, not because it is cheap". 싸서가 아니라 patchify를 잘 하는 법과 Flash attention 같은 효율 구현이 나와 감당이 가능해졌기 때문이다 (교수). 이는 "되게 큰 변화".
6. 파이프라인: noisy latent -> patchify -> 토큰(N ≈ 10^5) -> N x [full 3D self-attention / text attention / MLP] (AdaLN from t) -> unpatchify -> velocity. 출력이 02장 flow matching의 속도이다. 시간 압축과 함께 쓰이므로 토큰 수 자체를 줄이는 것(3-3)이 전제이다.
7. 비용 함의: 스텝 수가 곧 비용이다. 111,600 토큰 full attention을 매 호출마다 수행하므로 flow의 직선화(02장)로 step을 줄이는 것이 중요하다 (일).

**채점 포인트.**
- 두 복잡도 식과 factorized가 싼 이유 (3점)
- 4.05x10^8 vs 1.2455x10^10, 약 31배 (3점)
- 대각선 의미 설명 (3점)
- Flash attention 등 "싸서가 아님" (3점)

---

### 문제 3-5. Conditioning 방식, 데이터, 그리고 prompt rewriter
**질문.** (a) cross-attention과 in-context(token concatenation) conditioning을 비교하고 어느 쪽이 확장성이 좋은지 이유와 함께 쓰라(영상 토큰 111,600, 텍스트 512 가정). (b) 왜 대부분의 비디오 모델이 prompt rewriter를 제공하는가? (c) 데이터 축에서 VLM recaption과 필터링의 역할, 그리고 open–closed gap의 위치를 서술하라. **(배점 16점)**

**모범답안.**
1. (a) Cross-attention: 별도 layer에서 video token(query)이 text token(key/value)을 본다. 슬라이드: "one fixed slot per modality, decided at design time" (예: Wan 2.1 텍스트). In-context: 하나의 sequence에 text/image/video/action 토큰을 이어 붙이고 self-attention. "add a modality by appending tokens, including ones you did not plan for" (예: HunyuanVideo, MMDiT, Cosmos 3).
2. 교수: 어느 쪽이 낫다고 정착되지 않았지만 in-context 개념을 알아두라고 했다. 새 modality(action 등)를 토큰 덧붙이기만으로 추가 가능해 확장성이 좋다.
3. 비용 (계산, 텍스트 512는 일 가정): cross = 111,600 x 512 ≈ 5.7 x 10^7 쌍 (full self-attention 1.2455 x 10^10의 약 0.46%). in-context = 112,112^2 ≈ 1.2571 x 10^10, 약 0.93% 증가. 텍스트 토큰이 영상 토큰에 비해 매우 적어 비용 차이는 작고 선택 기준은 유연성이다.
4. (b) Rewriter: 학습 때 비디오 -> VLM -> 매우 자세한 캡션(고양이 품종, 조명, 카메라 등)으로 학습한다. 추론 때 사용자는 "고양이가 소파에 있어요" 같은 짧은 문장을 주며, 모델은 이런 분포를 본 적이 없다(학습-추론 분포 불일치). Rewriter가 짧은 입력을 학습 캡션 형태로 확장한다. 슬라이드: "you are searching for the caption your training video was labelled with". HunyuanVideo, Wan 2.1이 weight와 함께 공개.
5. (c) Data: 비디오는 크롤링으로 모이나 캡션은 사람이 달기 비싸므로 VLM recaption. "model learns the caption distribution, not English". 필터링: motion, aesthetics, shot 전환/overlay(워터마크, 로고) 제거. under-filtering은 정적/워터마크 비디오로 나타난다(HARIVO 예: Shutterstock 워터마크).
6. 파이프라인: raw video -> shot detection -> motion+aesthetics -> logo/text removal -> VLM recaption -> training set. "surviving fraction은 모델 고유이고 거의 공개되지 않는다. 단계는 선택이 아니다."
7. Open-closed gap은 data에 있다: 오픈 모델은 데이터/수집법을 공개하는 편, 대기업은 비공개. 일화: "농구 경기를 못 만든다 -> 농구 경기 데이터셋을 많이 모으면 된다".

**채점 포인트.**
- 두 방식 구조 비교와 확장성 논거 (4점)
- 비용 수치와 "선택 기준은 유연성" (3점)
- rewriter의 분포 불일치 논리 (4점)
- 데이터 파이프라인/필터링과 open-closed gap (5점)

---

### 문제 3-6. 조건 주입: What x When, Open/Closed loop, Trajectory
**질문.** (a) "what x when" 표에서 text, image, pose/depth/flow, camera, drag, action이 어디에 위치하는지 쓰고 open loop와 closed loop의 차이를 설명하라. (b) 교수가 "여기 속으시면 안 돼요"라고 한 이유를 설명하라. (c) Motion Prompting과 Wan-Move를 encode/inject 두 질문으로 비교하라. **(배점 16점)**

**모범답안.**
1. (a) 표 (when \ what): once before generation = text(content), image/reference(appearance). per frame open loop = depth/pose/flow(structure), camera(viewpoint, UCPE), drag/warped noise(motion). per frame closed loop = action(dynamics).
2. Open loop: 생성 전에 모든 조건을 주고 모든 프레임을 한 번에 생성 ("everything we can say, said in advance"). Closed loop: 모델이 프레임 t를 낸 뒤 action a_t가 도착해 다음 프레임 조건이 된다 ("the condition arrives after the model has spoken"). 게임처럼 키 입력 -> 프레임 (GameNGen, Genie 2, DIAMOND, Cosmos 3). 이를 위해 프레임 단위 생성 능력이 필요하며 월드 모델로 이어진다.
3. (b) 궤적 데모(motion-prompting, wan-move)에서 마우스와 결과가 동시에 일어나는 것처럼 보이지만, 실제로는 마우스 궤적을 미리 다 준 뒤 모델을 돌리고 결과를 마우스 포인트와 함께 그렸을 뿐이다. 즉 open loop이다. Temporal 문제의 동기: "quickly turns head"의 속도/궤적/가감속은 text나 first frame으로 지정 불가하여 dense condition이 필요하다.
4. (c) Motion Prompting (CVPR 2025): Encode = Track P ∈ R^{N x T x 2}, track마다 C차원 고유 embedding을 지나는 (t,x,y)에 같은 벡터로 래스터화 -> c ∈ R^{T x H x W x C}. Inject = ControlNet (원본 T2V 복사 branch + zero conv). c와 비디오의 (T,H,W)가 같은 모양이라 가능하나 아키텍처가 두 배라 파라미터/메모리/계산도 두 배.
5. Wan-Move (NeurIPS 2025): Encode = VAE를 거친 첫 프레임 latent feature를 각 track의 이후 프레임 궤적 위치에 복제(덮어쓰기). Inject = noisy feature와 channel concat해 DiT에 입력 ("no aux model"), DiT blocks fine-tune. track별 embedding 불필요, 한 모델이라 더 작고 계산이 적다 (교수 의견, "조금 더 낫다고 생각하지만 아직 다양한 방법이 시도 중").
6. 수치 (일, 가정값): f_s=8, f_t=4, 81프레임, 480x832 -> latent 21 x 60 x 104. 한 track은 21개 위치를 채우고 N=10이면 최대 210/131,040 ≈ 0.16%만 채워진다 -> sparse trajectory를 dense tensor로 표현.
7. Why dense인가: ControlNet-in-time(pose skeleton)은 생성 전에 한 번 줬어도 모든 프레임에 준다는 점에서 dense이다(교수 정의). "the motion is transferred, not invented".

**채점 포인트.**
- what x when 배치 6개 (4점)
- open/closed loop 정의와 데모 경고의 의미 (4점)
- Motion Prompting encode/inject/단점 (3점)
- Wan-Move encode/inject/장점, 두 방법 비교 (4점)
- 21x60x104 격자와 sparse -> dense 표현 (일) (1점)

---


- 근거: 04_genception.md, 05_world_models.md, 06_world_models_RL.md 만.
- 표기: 태그 없음 = 챕터(강의/슬라이드) 내용. (일) = 일반 지식 또는 챕터에서 도출한 보충. 챕터가 (일)로 표시한 수치 예제는 그대로 (일).
- 수치 중 그래프에서 눈으로 읽은 값은 "약"으로 표기했다.

---

## 덱 04: GenCeption (Video models are zero-shot learners / GenCeption)

### 문제 4-1 (배점 10점)
**질문.** NLP는 "objective와 interface를 함께 통일"했는데 CV는 그렇지 못하다는 문제의식을 설명하고, 저자들이 제시한 범용 visual foundation model의 3요건과 비디오 생성 모델이 그 후보가 되는 이유를 논하라.

**모범답안.**
1. NLP: objective = next-token prediction(재사용 가능한 language prior), model = 하나의 공유 backbone, interface = prompt/instruction. 입력과 출력이 모두 텍스트이므로 task가 바뀌어도 모델, 손실, 사용법을 바꿀 필요가 없다. 이 통일이 foundation model의 조건이라는 것이 덱 전체의 문제의식이다.
2. CV(기존): SAM, Depth Anything, YOLO 등은 모두 specialized backbone + head + loss를 쓴다. 사용법도 모델마다 다르다. 즉 objective도 interface도 task별로 분리되어 있다.
3. 범용 비디오 foundation model의 3요건: (i) spatio-temporal / world prior (geometry, motion, interaction), (ii) vision-language alignment (자연어 지시를 그대로 따름), (iii) scalability (data/model 규모, broad distribution).
4. 비디오 생성 모델이 후보인 이유(슬라이드/녹취 근거를 풀어쓴 것): 텍스트 조건으로 대규모 비디오를 학습하므로 (i) 움직임, 기하, 상호작용이 prior로 들어가고, (ii) 텍스트 조건 때문에 언어 정렬이 이미 되어 있으며, (iii) 인터넷 규모 데이터로 스케일이 가능하다.
5. 두 논문의 공통 가정: "대규모 text-to-video 생성은 재사용 가능한 spatio-temporal visual prior를 학습한다." 이 가정 하에 한 논문은 prior를 확인하고, 다른 논문은 그것을 쓸 수 있는 형태로 만든다.
6. 결론 문장: 비디오 생성 모델은 단순 픽셀 생성기가 아니라 world를 학습한 general-purpose vision learner다(p.25).

**채점 포인트.**
- NLP의 objective + interface 동시 통일을 정확히 서술 (3점)
- CV의 task별 backbone/head/loss/사용법 분리 (2점)
- 3요건 세 가지 명시 (3점)
- 비디오 생성 모델이 3요건을 충족하는 이유를 각각 연결 (2점)

---

### 문제 4-2 (배점 12점)
**질문.** "Video models are zero-shot learners and reasoners"의 실험 설정을 설명하고, Edge detection success rate 0.92와 Instance segmentation success rate 0.33의 차이가 무엇을 의미하는지 논하라. success rate를 12회 반복 성공률로 정의할 때 두 값이 대략 몇 회 성공에 해당하는지 계산하라.

**모범답안.**
1. 설정: fine-tuning 없음, task-specific head 없음, "Just prompt the video model." frozen Veo 3에 (1) 첫 프레임으로 쓸 입력 이미지, (2) 텍스트 task prompt를 주면 8초 비디오가 생성되고, 정답은 프레임으로 읽는다("answer as frames").
2. 예: 자동차 사진에 "테두리에 강조하는 선을 그어 달라"고 하면 생성 과정에서 엣지가 드러난다. 별도 엣지 모델이 필요 없다.
3. (일) 이것이 가능한 이유: image-to-video는 "초기 상태 -> 지시에 따라 변하는 상태 시퀀스"이므로, 한 프레임을 답으로 읽으면 편집, 분할, 경로 찾기 등을 모두 상태 변환으로 표현할 수 있다.
4. 논문의 목적은 성능이 아니라 "가능한 task의 폭"을 보이는 것이며, 그래서 success rate를 측정한다. 능력 계층: Perception (segmentation, edge, keypoint) -> Modeling (물리, world state) -> Manipulation (editing, reposing) -> Reasoning (maze, navigation, symmetry).
5. 계산: 0.92 x 12 = 11.04 -> 약 11/12 (11/12 = 0.917). 0.33 x 12 = 3.96 -> 약 4/12 (4/12 = 0.333). 즉 엣지는 12회 중 약 11회, 분할은 약 4회 성공. (12회가 모든 task에 공통인지는 챕터상 확인 불가.)
6. 편차의 이유: 엣지는 비교적 단순한 task이고, semantic segmentation은 배경을 제외하고 대상만 단색으로 칠해야 하는 "high semantic을 요구하는 task"라서 낮다. 같은 Perception 계층이어도 난이도 차이가 크다 -> zero-shot 능력은 task에 따라 편차가 크다.
7. 시사: 가능한 task의 폭은 넓지만 곧바로 task-specific 모델을 대체할 수준은 아니다(p.13 한계와 연결).

**채점 포인트.**
- frozen Veo 3, 첫 프레임 + 텍스트 -> 8초 비디오 -> 프레임으로 답을 읽음 (3점)
- 평가 목적이 성능이 아닌 task 폭, success rate 정의 (2점)
- 11/12, 4/12 계산 (3점)
- 편차 원인(단순 task vs high semantic) (3점)
- 능력 계층 4단계 언급 (1점)

---

### 문제 4-3 (배점 15점)
**질문.** Chain-of-Frames(CoF)를 Chain-of-Thought(CoT)와 비교하여 설명하고, maze 실험이 이 주장을 얼마나 지지하는지 비판적으로 평가하라. 또한 pass@k와 success rate의 차이를 쓰고, 시도당 성공 확률 p = 0.2일 때 pass@1, pass@5, pass@10을 계산하라.

**모범답안.**
1. CoT: LLM이 중간 단계를 텍스트 토큰으로 쓰며 순차 풀이. 입출력이 모두 텍스트이므로 한 단계의 답이 다음 단계의 입력이 된다(26+35에서 6+5=11, 올림 1, ... 식). 이미지 모델은 한 장만 내므로 이런 연속적 사고가 어렵다.
2. CoF: 비디오 모델은 프레임을 순차 생성하며 중간 프레임을 거쳐 시공간 추론을 한다. 중간 단계가 텍스트 토큰이 아니라 프레임이라는 점만 다르다.
3. Maze 실험: 5x5, 7x7, 9x9 grid와 irregular 미로. 프롬프트는 "빨간 원이 흰 길을 따라 미끄러져 초록 원에서 멈춘다". 비교: Veo 3, Veo 2, Nano Banana(이미지), Gemini 2.5 Pro(I2T/T2T). 지표 Pass@k (k=1~10).
4. 읽은 근사값(k=10): 5x5에서 Veo 3 약 78, Nano Banana 약 74, Gemini T2T 약 92, Veo 2 약 14. irregular에서 Veo 3 약 75, 나머지는 0 근처.
5. 정직한 해석: 정사각 grid에서는 Nano Banana가 Veo 3와 비슷하거나 높은 구간이 있고, Gemini의 ASCII 텍스트 입력은 더 높다. 비디오 모델이 확실히 앞서는 곳은 irregular 미로(약 75% vs 거의 0)다. 따라서 "image model보다 좋다"는 슬라이드 문구는 시공간 추론이 더 요구되는 문제에서 특히 성립한다고 말하는 것이 안전하다. grid별 수치는 눈으로 읽은 근사다.
6. Veo 2는 작은 미로도 못 풀고(초반 불법 이동), Veo 3는 multiple attempts의 이득을 본다.
7. 정의 차이: success rate(p.9)는 12회 반복 중 성공 비율(평균 성공률). pass@k는 k번 시도 중 최소 한 번 성공한 비율.
8. (일) 독립 시행이면 pass@k = 1 - (1 - p)^k. p = 0.2: pass@1 = 0.20, pass@5 = 1 - 0.8^5 = 0.672, pass@10 = 1 - 0.8^10 = 0.893. 곡선이 k에 따라 오르는 이유는 여러 번 시도할수록 이득이 있기 때문. 실제 시도는 독립이 아닐 수 있어 근사다.

**채점 포인트.**
- CoT와 CoF의 중간 단계 표현 차이(토큰 vs 프레임) (3점)
- maze 설정과 비교 모델, 지표 (2점)
- irregular 미로에서 비디오 우위, grid에서는 이미지 모델/텍스트 입력이 비슷하거나 높다는 비판적 해석 (4점)
- success rate와 pass@k 구분 (2점)
- 0.672, 0.893 계산과 독립 가정의 한계 (4점)

---

### 문제 4-4 (배점 15점)
**질문.** Veo 3 zero-shot 접근의 한계 세 가지를 쓰고, GenCeption이 각각에 어떻게 대응하는지 설명하라. 특히 dense task와 sparse task의 출력 표현 차이와 "진짜 head-free는 아니다"라는 비판의 의미를 논하라.

**모범답안.**
1. Veo 3 한계(p.13): (a) 어느 프레임을 최종 output으로 쓸지 불명확(마지막 프레임이 항상 정답이 아니고 중간 프레임이 나을 수도 있음), (b) native mask/depth/coordinate 출력 불가(정확한 수치가 필요한 task), (c) task-specific 모델을 대체할 수 없음(성능 하락).
2. GenCeption의 틀: Video DiT를 fine-tuning하여 single-pass perceiver로 만든다(도식의 "one forward pass", t=0). 원래 생성은 오래 걸리므로 원스텝으로 단순화한다. (일 해석) 인식 task는 입력 비디오에서 정답이 결정적으로 나오므로 반복 denoising이 필요 없다.
3. 대응 (a): 단일 forward pass로 출력이 고정되어 "어느 프레임" 문제가 없다.
4. 대응 (b): 출력 표현을 task에 맞게 customization한다. Dense task(depth, normal, segmentation 등, 픽셀마다 값)는 RGB 비디오로 출력하고 모두 이미지 레벨 loss로 학습한다. Sparse task(2D/3D keypoint, pose)는 learnable token으로 출력하고 MLP decoder로 정량적, discrete한 값을 낸다.
5. 대응 (c): post-training으로 DepthAnything V3, SAM3, VGGT Omega, Sapiens-2B 등과 비교해 대체로 좋은 쪽의 성능(p.20, SOTA Generalist Capability).
6. "하나의 아키텍처, 하나의 loss"를 표방하지만, sparse task용 MLP decoder가 추가되므로 엄밀히 task-specific 요소가 남는다. 이는 발표자 의견(녹취 14:27)이다.
7. 남는 문제: 느린 생성은 원스텝으로 완화했지만 14B 비용 문제는 남는다(p.26).

| Veo 3 한계 | GenCeption 대응 |
|---|---|
| 프레임 선택 불명 | single forward pass |
| mask/depth/coordinate 불가 | dense = RGB + 이미지 loss, sparse = token + MLP |
| 대체 불가(성능) | post-training으로 SOTA급 |

**채점 포인트.**
- 한계 3가지 정확히 (3점)
- single-pass 구조와 그 이유 (3점)
- dense/sparse 표현 차이와 예 (4점)
- head-free 비판 (발표자 의견임을 구분) (3점)
- 비용 한계 언급 (2점)

---

### 문제 4-5 (배점 15점)
**질문.** GenCeption이 "비디오 생성 사전학습은 재사용 가능한 spatio-temporal prior를 갖는다"는 주장을 어떤 실험 증거로 뒷받침하는지 세 가지 이상 들어 설명하라. 학습 데이터 구성(synthetic data)과 data efficiency 비교 수치를 포함하라.

**모범답안.**
1. 학습 데이터(p.18): 하나의 비디오에 depth, normal, keypoint 등 모든 label이 있는 데이터셋은 만들기 어렵다. Blender synthetic data만 100% 사용하여 한 scene에서 RGB, depth, normal, mask, pose, camera label을 정확히 얻는다. 규모는 약 7,500 비디오로 "되게 적은 양"이다. (일) 실사라면 label 종류 수만큼 데이터셋을 합쳐야 한다.
2. 증거 1, data efficiency(p.20, 그림에서 읽은 근사값): Wan 14B(1.23M frames) AbsRel 약 0.07, DepthAnything V3(200M frames) 약 0.095. 프레임 수 비율 200M / 1.23M = 약 163배인데도 더 낮은 오차. 단 VGGT Omega(600M)는 약 0.067로 비슷하거나 약간 낮아 "항상 이긴다"는 주장은 아니다(값은 눈으로 읽은 것).
3. 증거 2, backbone 비교(p.21): 같은 dataset으로 학습할 때 Wan 2.1 backbone이 V-JEPA, VideoMAE보다 depth error가 낮다. V-JEPA 등은 world model/semantic을 잘 담는다고 주장되지만 이 ablation에서는 "잘 만든 비디오 생성 backbone 하나"가 낫다. (일 해석) 이 조건의 결과이며 일반화는 확인 불가.
4. 증거 3, 사전학습 layer 이전량(p.22): Wan 2.1의 40개 layer 중 일부만, 전부, 또는 하나도 안 가져오고(scratch) 학습. 더 많이 이전할수록 loss가 빨리 떨어진다. 10층 = 25%, 20층 = 50%, 40층 = 100%.
5. 논리: scratch와 차이가 없다면 사전학습 가중치에 유용한 정보가 없다는 뜻이다. 이전량이 늘수록 수렴과 성능이 좋아지므로 사전학습이 유용한 prior를 담고 있다.
6. 증거 4, generalization(p.24): single human synthetic video로 학습해도 multiple instances와 unseen categories(animals)에서 잘 동작. 사전학습에 많고 다양한 데이터가 있었으므로 그 능력을 꺼내 쓰는 것.
7. 종합: 소량(약 7,500) 라벨로도 적응되는 것은 prior가 이미 있기 때문이다.

**채점 포인트.**
- Blender synthetic 100%, 약 7,500, 한 scene에서 라벨 6종 (3점)
- 200M vs 1.23M, 약 163배 계산과 AbsRel 비교 (3점)
- Wan > V-JEPA, VideoMAE (2점)
- layer 이전량 실험과 논리(scratch 대비) (4점)
- generalization 증거 (2점)
- 수치가 근사임을 인지 (1점)

---

### 문제 4-6 (배점 18점)
**질문.** GenCeption에서 joint training(Generalist)이 항상 이득이 아니라는 결과를 설명하고, 발표자가 제기한 한계(계산 비용, RGB 출력의 한계, interface 통일)를 종합하여 "비디오 모델이 vision foundation model의 해답인가?"에 대해 논하라. 계산 비용의 수치 비교를 포함하라.

**모범답안.**
1. Joint training 결과(p.23): Specialist-L(task별 학습) -> Generalist-L(한 번에 학습)에서 Depth 하락, Camera pose 하락, Foreground segmentation 향상, 3D keypoint 크게 하락.
2. 해석: 발표자 추측은 3D keypoint가 RGB 레벨 task와 성격이 달라 gap이 커서 크게 떨어졌다는 것(논문 확인 불가). (일) 용어로 negative transfer(task 간 간섭). 하나의 모델로 통합하는 것이 항상 이득은 아니다.
3. 비용(p.26): SAM 약 1.1B vs Wan2.1 14B. 14 / 1.1 = 약 12.7배(녹취 "거의 13배"). 더 좋은 GPU/VRAM이 필요하다. 속도는 SAM이 한 장에 1초 미만, 비디오 한 번에 분 단위라는 것은 발표자 발언으로 확인 불가. 비유: "배보다 배꼽이 커진다". 범용으로 쓸 수는 있지만 쓸 것 같지는 않다는 것이 발표자 의견.
4. RGB 한계: 모든 vision task의 출력을 RGB로 표현할 수 없다. token(MLP)을 추가했지만 RGB task와 joint training하면 성능이 하락한다(p.23과 연결).
5. Interface 통일: NLP처럼 입력/출력 형태를 항상 같게 하는 것이 목적이라면 RGB 출력 video model로는 부족하다. RGB가 아닌 출력도 가능해야 한다.
6. 대안(발표자 생각): reasoning + generation이 모두 가능한 모델(NVIDIA Cosmos 3 등, LLM과 비전 결합). RGB 출력은 generation에서, RGB가 아닌 출력은 텍스트 reasoning에서 만들면 진짜 범용이 될 수 있다.
7. 종합 평가: 두 논문은 "비디오 생성 모델이 world prior를 학습했다"는 존재 증명은 하지만, 효율(12.7배 파라미터), 출력 표현, joint training 간섭 때문에 NLP식 통일에는 아직 도달하지 못했다. 이 덱은 교수가 아니라 대학원생 발표이므로 토론 부분은 발표자 의견이라는 점을 명시한다.

**채점 포인트.**
- joint training 네 가지 결과(향상 1, 하락 3)를 정확히 (4점)
- 14/1.1 = 약 12.7배 계산 (3점)
- RGB 출력 한계와 sparse token의 joint 하락 연결 (3점)
- interface 통일 관점의 비판과 Cosmos 3 대안 (3점)
- 발표자 의견과 챕터 사실을 구분한 균형 잡힌 결론 (3점)
- negative transfer 개념 (2점)

---

## 덱 05: World Models (비디오 모델에서 월드 모델로)

### 문제 5-1 (배점 12점)
**질문.** 이 수업의 정의에 따라 이미지 모델, 비디오 모델, 월드 모델을 "무엇을 모델링하는가" 관점에서 비교하고, open loop와 closed loop의 차이를 수식과 예시로 설명하라. "무엇 x 언제" 표에서 월드 모델이 차지하는 칸은 어디인가.

**모범답안.**
1. 사다리: 이미지 모델 = 월드의 한 순간(스냅샷), 비디오 모델 = 월드의 촬영본(시간 포함, 일어남직한 일), 월드 모델 = 월드가 돌아가는 방식(사용자 개입에 대한 반응). 슬라이드 한 줄: Text prompt + action -> video.
2. 교수가 "월드 모델이라는 걸 사람마다 정의하는 게 조금씩 다르다"고 경고했으므로, 답안에 "이 수업의 정의(비디오 모델에서 확장된 관점)"임을 명시한다.
3. open loop: 텍스트, 포즈, 카메라, 액션 시퀀스 전체를 한 번에 넣고 전체 프레임을 한 방에 생성. 되돌아오는 경로가 없다. (일, 해석용) video = G(c_text, a_1, ..., a_T).
4. closed loop: 프레임(또는 짧은 청크)마다 새 액션을 주고, 출력이 다음 입력에 영향. (일) x_{t+1} = G(x_{<=t}, a_t), a_{t+1} = User(x_{t+1}). 사용자가 결과를 보고 다음 액션을 정한다.
5. 수치 예(일): 25프레임 클립에서 open loop는 첫 액션과 마지막 액션이 모두 사전 입력. closed loop는 25번의 (관측 -> 액션 -> 생성) 왕복이며 15번째 액션을 중간 프레임을 보고 바꿀 수 있다.
6. 교수의 예: 물병을 넘어뜨리고 싶을 때 "오른쪽으로 간다, 아직 안 넘어졌다, 더 간다, 이제 그만" -> 순간순간 상태를 보고 액션을 바꾸는 순환 구조. 페인트 롤러: 첫 액션으로 약 1초 생성 -> 오른쪽 화살표 -> 오른쪽 벽이 칠해짐.
7. "무엇 x 언제" 표: 월드 모델은 per frame, closed loop 행의 dynamics(action) 칸을 채운다. 이전 주차의 open loop(포즈, 카메라)와 구분된다.
8. 비디오 모델 vs 월드 모델의 구분 기준: (i) 액션에 조건화, (ii) 물리적 타당성(의자 영상에서 사람이 사라지면 비디오 모델은 허용되지만 월드 모델은 실격).

**채점 포인트.**
- 세 모델의 모델링 대상 비교 (3점)
- 정의의 가변성 언급 (1점)
- open/closed loop의 조건 입력 시점, 되돌아오는 경로 (4점)
- 표의 칸(per frame, closed loop, action) (2점)
- 구체 예시 1개 이상 (2점)

---

### 문제 5-2 (배점 12점)
**질문.** 인터랙티브 월드 모델의 3요건을 쓰고, "bidirectional(full) attention이 3요건을 모두 위반한다"는 것을 설명하라. 16 fps의 프레임당 시간 예산을 계산하고, 이것이 샘플링 스텝 수 설계에 주는 함의를 논하라.

**모범답안.**
1. 3요건(p13): (1) Causal: frame t는 t+1을 볼 수 없다. (2) Real-time: 약 16 fps 정도여야 인터랙티브하다. (3) Unbounded length inside a bounded context: 한정된 attention 메모리 안에서 무한 길이.
2. 위반 설명: (1) full attention은 모든 프레임이 서로를 본다. 사용자의 미래 액션은 아직 존재하지 않으므로 미래를 보고 생성하면 인과가 깨진다. (2) 전체 클립을 한 번에 생성하므로 "액션을 줬는데 1분 후에 나오면" 상호작용이 불가능하다. (3) 비디오 길이가 고정(예: 5초)이며 사용자가 원하는 만큼 계속 칠할 수 없다.
3. 계산: 16 fps -> 프레임당 1/16 s = 62.5 ms. 25 fps이면 40 ms. (일) 한 프레임 생성에 디퓨전 스텝 N번이면 스텝당 62.5/N ms. N=4이면 약 15.6 ms.
4. 함의(일): 스텝 수를 줄이는 distillation 계열(CausVid, Self-Forcing)이 필요하다. 챕터에서는 이름만 슬라이드 footnote에 있다.
5. (일) 길이 계산: 600프레임(16 fps로 37.5 s)에서 모든 과거를 보면 쌍이 600^2 = 360,000. 윈도우를 8프레임으로 제한하면 프레임당 8쌍으로 길이에 선형.
6. (일) causal이면 과거 K,V를 캐시해 속도와 길이에도 유리하다. 양방향은 새 프레임마다 과거 표현이 바뀌어 캐시가 불가능하다. 강의에서 KV 캐시를 직접 언급하지는 않았다.

**채점 포인트.**
- 3요건 정확히 (3점)
- full attention의 각 요건별 위반 이유 (4점)
- 62.5 ms 계산 (2점)
- 스텝 수 제한의 함의 (2점)
- (일) 표시 구분 (1점)

---

### 문제 5-3 (배점 10점, 계산형)
**질문.** 5개 프레임을 생성할 때 full attention과 causal attention이 각각 몇 개의 (query, key) 쌍을 사용하는지 계산하고, N 프레임으로 일반화하라. 또한 causal mask 적용 후 attention weight를 다시 정규화하는 예(journey 토큰 행: 마스킹 전 [0.20, 0.16])를 계산하라.

**모범답안.**
1. 프레임 i가 보는 범위: full은 1~5 전부(5개씩), causal은 1..i. 쌍 수: full = 5 x 5 = 25. causal = 1+2+3+4+5 = 15 = 5*6/2.
2. 마스킹으로 25개 중 10개를 막는다. N 프레임이면 full = N^2, causal = N(N+1)/2 (하삼각 행렬 포함 대각선). (일)
3. 슬라이드 p16 예(6토큰 "Your journey starts with one step"): 마스크 없는 행은 합이 1(0.19+0.16+0.16+0.15+0.17+0.15 = 0.98, 반올림 오차). 미래 토큰을 마스킹하면 각 행이 다시 합 1이 되도록 정규화한다.
4. journey 행: 원래 [0.20, 0.16], 합 0.36 -> 0.20/0.36 = 0.555, 0.16/0.36 = 0.444 -> 슬라이드의 0.55, 0.44와 일치.
5. starts 행: [0.20, 0.16, 0.16], 합 0.52 -> 0.385, 0.308, 0.308 -> 슬라이드 0.38, 0.30, 0.31.
6. (일) 구현은 softmax 이전에 -inf로 마스킹하거나 이후에 재정규화한다. 첫 행(Your)은 자기 자신만 보므로 [1.0].
7. 비디오에서는 같은 마스크를 토큰이 아니라 프레임 단위로 적용한다.
8. 의미: causal은 인터랙티비티의 필요조건이지만 학습/샘플링 불일치(forcing 문제)가 커진다(10.3 비교표: 학습-샘플링 불일치 full 작음, causal 큼).

**채점 포인트.**
- 25, 15 계산 (3점)
- N^2 vs N(N+1)/2 일반화 (2점)
- 재정규화 계산 0.555/0.444 (3점)
- causal의 한계(불일치) 연결 (2점)

---

### 문제 5-4 (배점 15점)
**질문.** 자기회귀 비디오 생성에서 "학습 조건 != 샘플링 조건" 문제가 생기는 이유를 단계별로 설명하고, 이것이 왜 비디오 붕괴로 이어지는지 오차 누적 모형으로 보여라. forcing 기술은 이 문제와 어떤 관계인가.

**모범답안.**
1. 학습: 실제 비디오를 노이즈와 선형 보간해 샘플을 만든다(flow matching 학습 샘플). 2번 프레임을 만들 때 1번, 2번 입력을 attend, 3번은 1,2,3을 attend. 즉 학습에서 조건으로 쓰이는 이전 프레임은 항상 "진짜 데이터셋 프레임"이다.
2. 샘플링: 무작위 노이즈에서 첫 프레임을 생성하고, 이 "생성된" 프레임을 조건으로 2번 프레임을 만든다. 그런데 모델은 생성된 프레임을 조건으로 해 본 적이 없다(교수: "해본 적이 없는 짓을 자꾸 하게 된다").
3. 생성물은 학습 데이터와 필연적으로 다르므로 편차가 생기고, 편차 위에 다음 생성이 쌓여 비디오가 부서진다.
4. 오차 누적 모형(일, 가상 예): 프레임당 조건 오차 e에서 이전 오차가 다음에 (1+r)배로 이어지면 e_t = e*(1+r)^{t-1}. e=0.02, r=0.05라면 챕터 값으로 t=1 -> 0.020, t=10 -> 0.031, t=50 -> 약 0.215, t=100 -> 약 2.6. 지수적으로 폭주한다. 강의에서 이 수치를 말한 것은 아니다.
5. 핵심 인과: (훈련 조건 != 샘플링 조건) -> 편차 -> 편차 위에 다음 생성 -> 누적.
6. 해결: forcing 기술군(Teacher forcing, Diffusion forcing, Self forcing 등). 강의에서는 "무언가를 하도록 강제하는 기술"이며 상세는 다음 주(Week 8)로 미뤘고, 이 챕터에서는 원인을 아는 것까지가 범위. 슬라이드 footnote: Diffusion Forcing, CausVid, Self-Forcing, Causal Forcing, Helios.
7. (일) 일반 용어로 exposure bias: 학습 때는 정답 이전 입력, 추론 때는 자기 출력을 입력으로 쓰는 불일치.
8. 결론: causal 구조는 인터랙티비티의 필요조건이지만 충분조건이 아니다. 잘 돌아가게 하려면 forcing류가 필요하다.

**채점 포인트.**
- 학습에서 조건 프레임이 실제 데이터라는 점 (3점)
- 샘플링에서 생성 프레임을 조건으로 쓰는 불일치 (3점)
- 누적 오차의 인과 설명과 수치 모형 (4점)
- forcing의 역할과 범위(상세는 다음 주) (3점)
- (일) 표시와 exposure bias (2점)

---

### 문제 5-5 (배점 15점)
**질문.** 피지컬 AI에서 월드 모델이 필요한 이유(p24)를 설명하고, Cosmos 3가 "하나의 모델"로 통합한 구조를 Reasoner와 Generator의 attention 방식을 중심으로 설명하라. 기존 피지컬 AI 구조(3덩어리)와 비교하라.

**모범답안.**
1. 기존 구조(p22): Perception(Eyes) -> Intelligence(Brain, Reason) -> Action(Body), Connection(Nervous System)으로 연결. 각각 별도 모델이 필요했다("Separate models?").
2. 필요성(p24): 현실에서 에이전트를 학습시키면 위험하고, 비싸고, 느리다(경고 표지, 불타는 돈다발, 달팽이와 시계). 교수: 테슬라는 카메라를 단 차의 사용자 운전 데이터를 모았고 이는 "돈이 많기 때문". 대안: 월드 모델 속에서 운전을 시켜 비디오 + 액션을 모아 데이터셋으로 쓴다.
3. 조건: 합성 데이터로 쓰려면 액션에 조건화된 비디오와 물리적 타당성이 필요하다(일: 물리적으로 엉터리면 에이전트가 현실에서 실패).
4. Cosmos 3(p23): Omnimodal World Model, 모달리티 5개(Language, Image, Video, Audio, Action), 한 네트워크로 VLM, Image Generation, Audio-Visual Generation, Policy/World-Action, Forward Dynamics(이미지/비디오 + 액션 -> 비디오), Inverse Dynamics(일: 관측 변화에서 액션 추정)를 구현.
5. 구조(p25): 왼쪽 AR subsequence = Reasoner(VLM, Vision Encoder ViT + Language Tokenizer), Causal Self-Attn Attn(Q_AR, K_AR, V_AR) -> 다음 언어 토큰. 오른쪽 Diffusion subsequence = Generator(VAE, Audio, Action Encoder), 노이즈 낀 토큰, Full Attention Attn(Q_DM, [K_AR; K_DM], [V_AR; V_DM]) -> 비디오, 오디오, 액션. Generator는 Reasoner에서 초기화("init from Reasoner").
6. (일, 구조에서 도출한 해석) 이해(텍스트 출력)는 AR + causal이 자연스럽고, 연속값 생성은 diffusion/flow가 자연스럽다. 두 시퀀스가 K,V를 공유해 생성 쪽이 이해 쪽 표현을 읽는다. 교수는 세부를 의도적으로 생략했다.
7. 포스트트레이닝 3갈래(p27): T2I/I2V = Synthetic Data Generation, Policy = Task-Specific Specialization, Interactive Environment = Training Environment. 오픈소스이지만 GPU가 필요.

**채점 포인트.**
- 위험, 비용, 느림과 합성 데이터 대안 (3점)
- 기존 3덩어리 구조 vs 단일 모델 (2점)
- 5 모달리티와 forward/inverse dynamics 포함 모델 클래스 (3점)
- Reasoner(causal) + Generator(full, K,V 참조) 구조와 init from Reasoner (4점)
- 포스트트레이닝 3갈래 (2점)
- (일) 해석 표시 (1점)

---

### 문제 5-6 (배점 18점)
**질문.** 비디오 월드 모델의 장기 일관성 문제(Minecraft 예)의 원인을 설명하고, 이를 해결하기 위한 "명시적 월드 표현" 방법의 4개 모듈과 루프 구조를 설명하라. 또한 물리적 타당성 문제를 생성 측면과 평가 측면으로 나누어 논하라.

**모범답안.**
1. 문제(p31): 하늘을 봤다가 다시 바닥을 보니 잔디밭이 사라지고 엉뚱한 것이 있다. 교수: 비디오 모델의 고질적 한계. 처음 본 상태로 돌아와야 한다. (일) 용어 world consistency / object permanence.
2. 원인(일): 사라진 영역이 context window 밖으로 나가거나, 명시적 월드 상태가 없어 기억이 모델의 암묵적 표현에만 있다.
3. 해결 1(p32): World Denoiser(고정 크기의 블록 월드 생성, 예 가로 세로 100, 깊이 50; 100x100x50 = 500,000 셀, 교수가 "예를 들어"라고 든 값) -> Camera Model(카메라 파라미터 결정) -> World Projection(블록 월드를 카메라 시점으로 투영) -> Pixel Denoiser(투영된 블록을 이미지로 디코드) -> 루프로 반복.
4. 일관성이 유지되는 이유: 월드(상태)와 렌더링(관측)을 분리했기 때문이다. 카메라를 어떻게 돌리든 월드는 가만히 있고 카메라에 렌더된 것만 이미지로 바꾸면 된다. 이것이 이 슬라이드가 말하는 "world"에 해당한다.
5. 해결 2(p33, 연구실 wip, UniState): 객체 상태(예: 3D 박스의 위치/자세)를 입력하면 나머지는 모델이 물리적으로 그럴듯하게 채운다. 시연: 불도저를 옮기면 건드리지 않은 돌도 밀려남, 고양이 몸통만 끌어도 팔다리가 따라 움직임, 가림 유지, 카메라를 돌렸다 와도 객체 위치 유지. 방법론 세부는 강의에서 말하지 않았다.
6. 물리 타당성(p30 쿠션 예): 무거운 케틀벨은 쿠션을 움푹 들어가게 하고 가벼운 종이는 구부러지는 것이 기대 물리. 두 연구 방향: (i) 생성된 비디오가 물리적으로 말이 되게 만드는 방법(생성 측), (ii) 물리적으로 말이 되는지 평가하는 방법(평가 측: VideoPhy, Physics-IQ, PhyWorldBench, WorldScore).
7. 범위: 물리 평가의 본격적 내용은 Week 9 physical AI 덱으로 이어진다. 강의 수준에서는 벤치마크 이름과 두 방향 구분까지만 답한다.
8. 요약: 월드 모델에 기대하는 3성질: 액션에 잘 맞는 비디오, 액션과 생성이 번갈아 도는 closed loop, 물리적 타당성(교수 마무리 발언).

**채점 포인트.**
- Minecraft 예와 원인 (3점)
- 4모듈과 루프 순서 정확히 (5점)
- 월드/렌더링 분리가 일관성을 보장하는 이유 (3점)
- 상태 제어(UniState) 예시 (2점)
- 물리 타당성의 생성/평가 구분과 벤치마크 (3점)
- (일) 표시 및 wip 한계 인식 (2점)

---

## 덱 06: World Models for RL (강화학습을 위한 월드 모델)

### 문제 6-1 (배점 12점)
**질문.** "월드 모델은 세계 전체를 복원하는 것이 아니라 필요한 것만 모델링한다"는 철학을 카페 계산대 예와 CarRacing 예로 설명하라. 에이전트 구조 V + M + C에서 월드 모델에는 어떤 모듈이 포함되는지, 각 모듈의 입출력과 역할을 쓰라.

**모범답안.**
1. 카페 예(p2, p6): 계산대의 색은 useless, 위치는 커피 주문에 필요. 교수 본인도 색을 기억하지 못한다. 병을 밀면 넘어지는 것은 머릿속에 있지만 뚜껑 여부는 기억 못 한다. Forrester(1971): "누구도 세계 전체를 상상하지 않는다. 선택된 개념들과 그 관계만".
2. CarRacing(p8): 목표는 회색 길을 따라가는 것이고 잔디는 가면 안 된다. 짙은 초록과 밝은 초록은 구분할 필요가 없다. 모델 내부 표현에서도 회색/초록 구분은 명확하지만 초록 간 구분은 명확하지 않다.
3. Why: 모델의 목적이 행동 결정이므로 보상에 영향이 없는 정보는 표현 용량 낭비다. 좋은 표현 -> 강력한 policy(p7).
4. 구조(p9): Agent = V + M + C. World Model = V + M(p14), 컨트롤러는 포함되지 않는다.

| 모듈 | 입력 | 출력 | 역할 |
|---|---|---|---|
| V (VAE) | 관측 o_t | 잠재 z_t | 공간 압축, "z should be compact" |
| M (MDN-RNN) | z_t, a_t, h_{t-1} | z_{t+1}의 분포, h_t | 시간적 예측/기억 |
| C (선형 1층) | [z_t, h_t] | a_t | policy |

5. Why 압축(병목): z가 작으면 복원에 필요한 정보만 남고, (일) M이 예측할 대상이 작아져 쉬워진다.
6. 주의: 교수는 마지막에 "유용한 것만 모델하는 것을 원할 수도 있다. 무조건 좋다는 뜻은 아니다"라고 단서를 달았다.

**채점 포인트.**
- 카페, CarRacing 예의 정확한 설명과 Why (4점)
- World model = V + M (C 제외) (3점)
- V, M, C 입출력/역할 (3점)
- 압축의 이유와 교수의 단서 (2점)

---

### 문제 6-2 (배점 12점, 계산형)
**질문.** 슬라이드 p16의 파라미터 표(VAE 4,348,547 / MDN-RNN 422,368 / Controller 867)를 이용해 총 파라미터와 비중을 계산하고, 컨트롤러가 극단적으로 작게 설계된 이유를 "Rich loss / Sparse loss" 관점에서 논하라. Controller 867이 선형 1층과 일치함을 검산하라.

**모범답안.**
1. 합계: 4,348,547 + 422,368 + 867 = 4,771,782.
2. 비중(일, 계산): VAE 약 91.1%, MDN-RNN 약 8.9%, Controller 약 0.018%. VAE : Controller = 4,348,547 / 867 = 약 5,016배.
3. 검산(일): C는 a_t = W_c [z_t h_t] + b_c. z=32, h=256, 행동 3개(CarRacing: 조향/가속/브레이크)이면 (32+256) x 3 + 3 = 288 x 3 + 3 = 867. 일치한다. 단 z, h 차원은 슬라이드에 없고 867에서의 (일) 추정이다.
4. Rich vs Sparse: V는 Large, Rich loss (픽셀 복원은 매 프레임 풍부한 학습 신호). C는 Small, Sparse loss (보상은 드물고 약하다). 신호가 적은 곳에 큰 모델을 쓰면 학습하기 어렵다.
5. 설계 의도: 무거운 이해는 V/M이 비지도(자기지도)로 하고 행동 학습은 아주 작은 부분만 한다. (일) 867개 정도면 CMA-ES 같은 비경사 방법도 가능(논문). 단 M의 손실 성격(예측), 학습 방식 칸은 슬라이드에 없는 (일) 보충이다.
6. 연결: 보상에 필요한 정보는 z와 h에 이미 압축되어 있으므로 정책이 작아도 된다(p7의 "good representation -> powerful policy").

**채점 포인트.**
- 합계 4,771,782와 비중 계산 (3점)
- 867 검산 (3점)
- Rich/Sparse loss 대비와 Large/Small (3점)
- 표현이 좋으면 정책이 작아도 된다는 논리 (2점)
- (일) 표시 구분 (1점)

---

### 문제 6-3 (배점 10점)
**질문.** M이 MDN(Mixture Density Network)으로 다음 z를 stochastic하게 예측하는 이유를 설명하라. K=2, pi=(0.7, 0.3), mu=(-1, +2), sigma=(0.5, 0.5)인 1차원 예에서 단일 가우시안과의 차이를 보여라.

**모범답안.**
1. 구조(p12): RNN이 (a_t, z_t, h_{t-1})을 받아 h_t를 내고, 그 위의 MDN이 z_{t+1}을 stochastic하게 예측한다. tau(온도)가 MDN에 입력된다.
2. 교수는 MDN을 "너무 많은 설명이라 욕심이었다"며 넘어갔다. 따라서 아래 수식은 (일)이며 시험 출제 가능성은 낮다(일 추정).
3. (일) p(z_{t+1} | a_t, z_t, h_t) = sum_{k=1..K} pi_k * N(z_{t+1}; mu_k, sigma_k^2).
4. Why 혼합: 미래가 여러 갈래(적이 총을 쏠지 말지)이면 단일 가우시안은 평균(존재하지 않는 중간 상태)으로 뭉개진다. 혼합은 갈래(mode)를 따로 표현한다.
5. 예(일): 단일 가우시안 근사 평균 = 0.7 x (-1) + 0.3 x 2 = -0.1. 어느 갈래에도 속하지 않는 값이 최빈 예측이 된다. 혼합이면 -1 근처(70%)와 +2 근처(30%) 두 봉우리를 유지한다.
6. stochastic 출력이어야 하는 이유는 꿈에서 tau로 무작위성을 조절하려면 분포가 필요하기 때문이다(6-6과 연결).
7. 교수의 설명 방향: z에 액션을 가하면 미래가 바뀌고, 그 미래를 V로 디코드해 보면 잘 맞아야 하며, 그 상태를 다음 시간으로 넘겨 다시 예측한다.

**채점 포인트.**
- RNN + MDN 구조와 stochastic 예측 (3점)
- 혼합 수식 (2점)
- 평균으로 뭉개짐 문제와 -0.1 계산 (3점)
- tau와의 연결, (일) 표시 (2점)

---

### 문제 6-4 (배점 15점)
**질문.** CarRacing에서 V만 쓴 에이전트보다 V+M을 쓴 에이전트가 좋은 이유("Prediction is crucial")를 p18 표의 수치(평균 +- 표준편차)로 논하라. 점수 증가율을 계산하고, 평균뿐 아니라 분산을 보아야 하는 이유를 쓰라.

**모범답안.**
1. 표: DQN 343 +- 18, A3C(continuous) 591 +- 45, A3C(discrete) 652 +- 10, ceobillionaire's algorithm 838 +- 11, V only (z) 632 +- 251, V only (z + hidden layer) 788 +- 141, Full World Model (z and h) 906 +- 21.
2. 교수의 관찰: V만 쓰면 꾸물렁꾸물렁하며 좌우로 흔들흔들하고, V+M은 흔들리긴 하지만 덜하다. "메모리 모듈이라는 게 필요합니다". 점수는 바퀴가 구른 거리가 아니라 길을 따라 멀리 간 거리다.
3. 수치(일, 계산): 906 vs 632은 +274 (약 +43%), 906 vs 788은 +118 (약 +15%), 906 vs 343(DQN)은 약 2.6배.
4. 분산: V only 632 +- 251은 편차가 매우 커 불안정하고, Full 906 +- 21은 안정적이다. (일 해석) h가 미래 예측 정보를 담아 정책이 앞으로 길이 어떻게 휠지 알 수 있어 흔들림이 줄어든다.
5. 핵심 해석(일): V만 쓰고 은닉층을 붙여 정책 용량을 키워도(788) 전체 모델(906)에 못 미친다. 따라서 이득의 원천은 정책 크기가 아니라 예측 정보 h이다.
6. Why(일): 한 프레임 z만으로는 속도/방향 변화 같은 시간 정보가 없다. h는 과거 요약이자 다음에 일어날 일의 단서라 정책이 반응이 아니라 예견으로 움직인다. 타자가 공이 오기 전에 스윙을 시작하는 것(p5)과 같은 논리.
7. 주의: 교수가 직접 말한 것은 "전체 모델 점수가 V만 쓴 것보다 좋았다"까지이고, 개별 수치 언급은 전사에 없다. 표 값은 슬라이드 이미지에서 읽은 값이다.

**채점 포인트.**
- 표의 핵심 수치(906 +- 21, 632 +- 251, 788) (3점)
- 증가율 계산 (3점)
- 분산/안정성 해석 (3점)
- 788 < 906으로부터 "예측 정보가 핵심"이라는 논증 (3점)
- Why(시간 정보, 예견)와 한계 표시 (3점)

---

### 문제 6-5 (배점 15점)
**질문.** Dreaming(꿈속 학습)을 정의하고, 진짜 환경에서의 학습과 비교하여 필요한 구성요소, 이점, 위험을 설명하라. 한 step 예측 오차가 5%이고 매 step 곱셈으로 누적될 때 H=1, 5, 10, 20 step 후 오차 계수를 계산하고 이것이 cheating과 어떻게 연결되는지 논하라.

**모범답안.**
1. 정의(p19): 카페에서 사람이 줄 서 있으면 내 차례가 몇 분 후일 것이라 상상하는 것. 교수: 그것을 드리밍이라고 한다. 슬라이드 하단 "trained with ~5 people -> imagine ~5 people"은 (일 해석) 학습 범위 안의 상상만 믿을 만하다는 분포 이동의 직관이다.
2. 진짜 환경 학습: 관측 -> V -> z -> 컨트롤러, 액션을 환경에 적용해 보상으로 학습. V와 실제 환경(렌더링 포함)이 필요하다.
3. 꿈속 학습(교수): "비전 모델 없이 z만으로 M을 잘 학습해 놓은 상태에서, 비주얼 입력 없이 z와 h만 가지고 액션을 만든다". M이 다음 z를 상상하고 컨트롤러가 z와 h로 행동한다. 환경 시뮬레이터가 필요 없다.
4. 이점: "렌더링을 덜 하고 학습도 더 빨리, 비슷한 성능"(슬라이드: less rendering = quicker training). VizDoom에서 적의 사격을 피하도록 학습.
5. 위험: 모델 오차. (일, 가상 수치) 오차 e=5%가 곱셈 누적이라면 (1.05)^H: H=1 1.05, H=5 1.276, H=10 1.629, H=20 2.653. 20 step 상상하면 처음 오차의 약 2.65배.
6. Why 누적: M은 이전 예측(자기 출력 z)을 다시 입력으로 쓰므로 오차가 다음 step 입력에 섞인다(autoregressive 특성). 이는 5-4의 학습/샘플링 불일치와 같은 구조이다.
7. 연결: 모델은 학습 데이터가 닿지 않는 곳에서 틀리고, 컨트롤러는 모델 보상을 최대화하려 하므로 틀리는 영역(쉬운 꿈)을 exploit한다(cheating, 6-6).
8. 비교표 요지: 진짜 trial = 기준 성능, 느림, 렌더링 필요 / 드리밍 = 빠름, "비슷한 성능", cheating 위험.

**채점 포인트.**
- 드리밍의 정의와 V 불필요(z, h만) (4점)
- 이점(less rendering, quicker, 비슷한 성능) (3점)
- 누적 오차 계산 1.05, 1.276, 1.629, 2.653 (4점)
- 누적의 Why와 cheating 연결 (3점)
- (일) 표시 (1점)

---

### 문제 6-6 (배점 18점)
**질문.** 꿈속 학습에서 cheating이 생기는 이유와 온도 tau를 높였을 때 이를 완화하는 이유를 설명하라. logit이 [2, 1, 0]인 세 갈래 결과에서 tau = 0.5, 1, 2의 softmax 확률을 계산하고 해석하라. 또한 gamma = 0.9, 상상한 보상열 (0, 1, 0, 3)의 할인 수익을 계산하라.

**모범답안.**
1. Cheating(p22): 꿈속에서 에이전트가 왔다 갔다 하며 시간만 가고 변화가 없거나 쏘는 것이 없도록 한다. 관측에 "wrong"이 표시된다. Why: 컨트롤러는 모델의 보상을 최대화하려 하므로 모델이 잘못 예측하는 영역(쉬운 꿈)을 exploit한다. 모델은 학습 데이터가 닿지 않은 곳에서 틀린다(일).
2. 온도(p23~24): M이 tau를 입력으로 받아 온도가 높으면 무작위 출력, 낮으면 정해진 출력을 낸다. 높은 tau는 "하드코어 난이도"의 악몽(nightmare). 교수: 예정대로 오는 미사일은 쉬운 난이도, 유도탄으로 오면 어려운 난이도. 데모: 온도가 낮으면 cheating 가능, 올리면 cheating이 불가능해지고, 더 올리면 미사일이 제대로 날아온다.
3. 계산(일, 로짓에 온도를 적용한다고 단순화): p_i = softmax(logit_i / tau).
   - tau=0.5: exp(4, 2, 0) = 54.6, 7.39, 1.0 (합 62.99) -> 0.867 / 0.117 / 0.016.
   - tau=1.0: exp(2, 1, 0) = 7.39, 2.72, 1.0 (합 11.11) -> 0.665 / 0.245 / 0.090.
   - tau=2.0: exp(1, 0.5, 0) = 2.72, 1.65, 1.0 (합 5.37) -> 0.506 / 0.307 / 0.186.
4. 해석: "크게 휨"(가장 예측하기 어려운 갈래)의 확률이 1.6% -> 9.0% -> 18.6%. tau를 올리면 드문 사건이 더 자주 나와 에이전트가 대비해야 하며 cheating 여지가 줄어든다. 낮은 tau는 거의 결정적이라 쉬운 꿈이다.
5. trade-off(일): tau가 너무 높으면 학습이 어려워진다. 높을수록 좋은 것이 아니라 적정선이 설계 포인트. 에이전트는 높은 tau의 꿈에서 학습해 더 불확실한 환경에서도 견디는 정책이 된다.
6. 할인 수익(일): G = sum gamma^t r_t = 0 + 0.9 x 1 + 0 + 0.729 x 3 = 0.9 + 2.187 = 3.087. 뒤의 보상일수록 할인된다. 참고로 슬라이드 p16 코드는 단순 합산이므로 gamma=1에 해당하며 할인 사용 여부는 슬라이드에 없다(같은 보상열이면 합 4).
7. 결론: 꿈의 빈틈 -> cheating -> tau로 난이도 조절. 이는 앞서 MDN 설명을 생략했던 부분이 여기서 구체적으로 돌아온 것(교수 1:03:56).

**채점 포인트.**
- cheating 현상과 exploit이라는 원인 (4점)
- tau의 효과(높음 = 무작위 = 악몽, 낮음 = 쉬움) (3점)
- softmax 계산 3 케이스 (5점)
- 확률 변화(1.6% -> 9.0% -> 18.6%) 해석과 trade-off (3점)
- 할인 수익 3.087과 gamma=1 코드와의 구분 (3점)

---


> 근거: `07_forcing.md`, `08_physical_ai.md`, `09_audio_video.md`, `10_vlm.md` 만 사용.
> 표기: 태그 없음 = 교재(강의) 내용, **(일)** = 일반 지식 보충(강의 주장 아님). 수치 예시 중 "가상값"은 교재가 설명용으로 둔 값이다.
> 배점은 제안값이며 문항당 대략 10-20분 분량 기준.

---

## 덱 07: Forcing (Teacher / Diffusion / Self Forcing)

### 문제 7-1. 왜 Forcing이 필요한가 (배점 10점, 난이도 하)
(1) DiT 방식 비디오 모델과 AR 방식의 장단점을 비교하고, (2) 월드 모델에서 "학습 조건 != 샘플링 조건" 문제가 왜 생기는지, (3) 왜 처음부터 AR로 학습하지 않고 DiT로 먼저 학습한 뒤 forcing을 post-training으로 쓰는지 설명하라.

**모범답안**
1. 비교 [p.7-8]: DiT는 전체 프레임을 한 번에 denoise하므로 visual fidelity가 Good, 그러나 5초 비디오를 만드는 데 5초가 걸리면 끝까지 기다려야 첫 화면이 나오므로 streaming이 Poor. AR은 프레임을 하나씩 만들어 바로 내보내므로 streaming이 Good이고 시간의 인과 구조(causal structure)와 정렬되지만 화질은 Poor. 목표는 "양쪽의 좋은 점을 다 챙기는 것"이다.
2. 학습/샘플링 불일치: DiT 비디오 모델은 액션 시퀀스 전체를 넣고 비디오 전체를 받는 방식으로 학습한다. 그런데 월드 모델은 샘플링 때 "입력 한 번, 결과 확인, 다시 입력"으로 한 스텝씩 진행한다. 즉 추론은 AR인데 학습 데이터/방식은 통 생성이어서 조건이 다르다. 교수 표현: 학습과 추론이 다르면 "제대로 동작할 리가 없다".
3. DiT 먼저, AR 주입은 나중: 처음부터 AR로 학습하면 화질이 좋지 않다. 그래서 통 생성으로 화질 좋은 모델을 먼저 만들고 AR 능력을 주입한다. 이것이 forcing이 post-training으로 쓰이는 이유다 [L47-49].
4. 따라서 forcing의 핵심 과제는 "AR 추론 조건에 맞게 학습 조건을 바꾸되 DiT의 화질을 유지"하는 것이며, 그 해법이 TF -> DF -> SF의 3단계로 이어진다.

**채점 포인트**
- DiT(화질 Good/스트리밍 Poor)와 AR(반대)의 표 수준 비교 (3점)
- 학습=통 생성, 추론=한 스텝씩 AR이라는 불일치 지적 (3점)
- "AR 학습 시 화질 저하 -> DiT 선학습 후 AR 주입(post-training)" 논리 (3점)
- 3단계 흐름(TF, DF, SF) 언급 (1점)

---

### 문제 7-2. Teacher Forcing과 Diffusion Forcing 비교 (배점 15점, 난이도 중)
5개 프레임 F1-F5를 가정하여 Full-sequence diffusion, Teacher Forcing, Diffusion Forcing의 **학습 시 프레임별 노이즈 레벨**을 표로 그리고(0 = clean, 1000 = 순수 노이즈, 가상값), 두 방식의 조건 프레임·노이즈 샘플링·학습 효율 차이를 설명하라. 또 두 방식이 공통으로 갖는 한계를 쓰라.

**모범답안**
| 방식 | F1 | F2 | F3 | F4 | F5 |
|---|---|---|---|---|---|
| Full-seq diffusion | 600 | 600 | 600 | 600 | 600 |
| Teacher Forcing | 0 | 0 | 0 | 0 | 600 |
| Diffusion Forcing | 130 | 870 | 400 | 20 | 660 |

1. Full-seq: 모든 프레임이 같은 타임스텝을 공유(shared)하고 한 번에 denoise [p.13].
2. TF: 조건으로 clean ground truth 프레임을 넣고, 미래 프레임 **하나에만** 노이즈를 먹여 denoise하게 학습한다. 한 forward에서 학습되는 프레임은 1개이므로 "트레이닝이 엄청 비효율적"이다 [L148].
3. DF: 조건 프레임이 clean GT 대신 **noisy GT**가 된다(교수: "클린에서 노이지로 바뀐 것" [L99-100]). 프레임마다 타임스텝을 **독립적으로 샘플링**한다(sampled independently for each frame). 여기서 아래첨자 t는 프레임 인덱스가 아니라 denoising timestep이다 [L105]. 5개 프레임 모두가 denoise 대상이면서 서로 조건이 되므로 한 번에 병렬 학습되어 효율적이다(TF 1프레임 대 DF 5프레임, 이 5배는 설명용 (일)).
4. 노이즈를 마스킹으로 볼 수 있다: 노이즈가 클수록 정보가 가려진다("Noise as Masking") [p.14].
5. 공통 한계 [p.15]: 학습에 쓰는 조건은 둘 다 **데이터셋의 GT 프레임**(clean 또는 noisy)이고, loss는 둘 다 **프레임별 denoising loss**다. 추론에서는 자기가 만든 불완전한 프레임을 이어받으므로 exposure bias(error accumulation)가 남는다.

**채점 포인트**
- 표에서 TF는 과거 clean + 마지막 1프레임만 노이즈, DF는 프레임별로 서로 다른 값 (4점)
- DF의 t = denoising timestep(프레임 인덱스 아님) (2점)
- TF 비효율(프레임당 1회) vs DF 병렬 학습 (3점)
- 공통 한계: GT 조건 + frame-wise loss -> exposure bias (4점)
- Full-seq와의 차이(shared t) 언급 (2점)

---

### 문제 7-3. Exposure bias의 정의와 누적 오차 계산 (배점 15점, 난이도 중, 수치)
(1) Exposure bias를 정의하라. (2) 프레임당 상대 오차 5%가 복리로 쌓인다고 단순화할 때 5번째, 10번째 프레임의 조건 오차를 계산하라. (3) 이 계산이 train-test mismatch를 어떻게 보여주는지, 그리고 Self Forcing이 이를 어떻게 해소하는지 서술하라.

**모범답안**
1. 정의 [p.16]: AR 모델이 ground-truth context로 학습되지만 추론에서는 **자신의 불완전한 출력**을 조건으로 시퀀스를 생성해야 하는 불일치. 쉬운 말로 error accumulation. 학습 distribution에서 조금씩 벗어난 것이 계속 쌓여 "프레임이 갈수록 점점 부서진다" [L168-170]. 슬라이드 16의 서핑하는 수달 예에서 Model A, B는 120초까지 열화되고 Model C는 안정적이다.
2. 계산 (복리 단순 모형, 교재 5.2절): 추론에서 프레임 k의 누적 조건 오차 = 1.05^(k-1) - 1.
   - k=5: 1.05^4 - 1 = 1.2155 - 1 = 약 21.6%
   - k=10: 1.05^9 - 1 = 1.5513 - 1 = 약 55%
   - 학습(TF)의 조건 오차는 항상 0%.
3. 의미: 학습에서 모델은 "조건 오차 0%" 영역만 본다. 추론에서 조건 오차가 커지면 한 번도 본 적 없는 입력(distribution shift)이 되어 다음 오차가 더 커진다. 복리 모형은 직관용 단순화이다.
4. Self Forcing의 해법: 학습 때도 모델 자신이 생성한 프레임을 조건으로 사용(self-rollout)한다. GT가 조건으로 들어가지 않으므로 학습 중 조건 오차 분포 = 추론 중 조건 오차 분포가 된다. 또한 loss를 전체 비디오 분포 매칭(holistic)으로 두어 누적 오차가 loss에 반영되게 한다 (해석은 (일)).

**채점 포인트**
- 정의: GT로 학습 vs 자기 출력으로 추론, error accumulation (4점)
- 계산 21.6%, 약 55% (각 2점, 식 1점)
- 학습 0% vs 추론 증가 -> distribution shift 설명 (3점)
- Self Forcing = 학습에서 자기 출력 사용 (3점)

---

### 문제 7-4. KV cache와 Self Forcing의 학습 방식 (배점 15점, 난이도 중상)
(1) KV cache가 무엇이며 왜 원래 추론에서만 쓰였는지 설명하라. (2) TF/DF가 학습에서 custom attention mask를 쓰는 이유와, Self Forcing이 학습 중 KV cache를 쓸 때의 이점을 설명하라. (3) 5프레임 AR 생성에서 캐시 유무에 따라 과거 K,V 계산 횟수를 비교하라.

**모범답안**
1. KV cache [p.19]: attention의 Key, Value를 저장해 이전 토큰의 K,V를 재사용한다. 새 토큰 하나분만 추가 계산하면 되고, 안 쓰면 매번 곱셈을 새로 해야 한다. 학습 때는 전체 문장(비디오)이 데이터셋에 이미 있으므로 순서대로 계산할 필요 없이 한 번에 계산하므로 **추론에서만** 쓴다 -> "training & inference mismatch" [p.20].
2. TF/DF: 전체 비디오를 병렬로 학습하되 causal dependency를 **custom attention mask**로 강제한다. 추론은 KV cache 순차 생성이므로 계산 방식이 다르다 [p.21 Fig.2 캡션].
3. Self Forcing: 학습이 AR 추론과 같이 KV cache로 진행(첫 프레임을 flow matching으로 denoise -> 그 K,V를 다음 프레임 학습에 사용)되므로 특별한 마스크가 필요 없다. 그 결과 Flash Attention을 그대로 쓸 수 있어 더 빠르다. 복잡한 마스크에서는 Flash Attention 효율이 떨어진다(교수는 확신을 낮춰 말함) [L226-231].
4. 계산 횟수 (교재 7.2절, 가상 비교): 새 프레임 F2..F5를 만들 때 캐시 없음 = 1+2+3+4 = 10회, 캐시 사용 = 0회(저장분 사용). n프레임이면 캐시 없음은 n(n-1)/2에 비례(5프레임 10, 100프레임 4950), 캐시는 n에 선형. 단 메모리는 n에 비례해 커진다 (일) -> Rolling KV cache 동기.

**채점 포인트**
- KV cache 정의와 "추론 전용" 이유(학습은 전체 시퀀스 보유) (4점)
- TF/DF = custom mask 병렬 학습, 추론과 불일치 (3점)
- SF = 학습에서도 KV cache, 마스크 불필요, Flash Attention 호환 (4점)
- 10 대 0, n(n-1)/2 (4점)

---

### 문제 7-5. 긴 비디오: sliding window 3방식과 Rolling KV cache (배점 15점, 난이도 상, 수치)
슬라이드의 세 방식 (a) bidirectional sliding window, (b) causal sliding window + KV recomputation, (c) causal sliding window + Rolling KV cache의 복잡도를 쓰고, T=4, L=3과 L=21일 때 각 값을 계산하라. 왜 (c)가 가장 효율적인지 서술하라. (T = denoising step 수, L = window size)

**모범답안**
1. 복잡도 [p.24-26]: (a) O(T L^2), (b) O(L^2 + T L), (c) O(T L).
2. 계산 (교재 8.3절, 상수 무시한 비교용):
   - T=4, L=3: (a) 4 x 9 = 36, (b) 9 + 12 = 21, (c) 12.
   - L=21: (a) 4 x 441 = 1764, (b) 441 + 84 = 525, (c) 84.
3. 이유: (a)는 양방향이므로 KV cache를 쓸 수 없고(Teacher/Diffusion Forcing 쪽) 윈도우마다 전체를 다시 계산한다. (b)는 causal이라 캐시 개념은 쓰지만 윈도우가 이동할 때 **겹치는 프레임의 KV를 다시 계산**해야 한다(L^2 항). (c)는 가장 오래된 KV를 evict하고 새 프레임만 추가하므로 재계산이 없고 O(TL)이다. L이 커질수록 L^2 항이 지배하므로 (c)의 이점이 커진다.
4. 필요성: 500, 1000, 10000 프레임으로 가면 캐시가 계속 커져 메모리가 터지므로 sliding window로 캐시 크기를 한정한다 [p.23]. 줄어드는 것은 메모리와 계산 모두다.
5. 주의: T는 denoising step 수, L은 윈도우 크기이며 전체 프레임 수가 아니다. 교수는 Rolling KV cache의 세부 동작은 설명하지 않았다("방식을 조금 까먹었다")[L263-275]. 슬라이드에서 확인되는 것은 oldest KV evict + 새 프레임 추가뿐이므로 그 이상은 쓰지 말 것.

**채점 포인트**
- 세 복잡도식 정확 (3점)
- 수치 36/21/12, 1764/525/84 (4점)
- (a)=KV cache 불가, (b)=겹침 재계산, (c)=evict로 재계산 제거 (5점)
- 메모리 한정 동기 및 T, L 정의 (3점)

---

### 문제 7-6. Self Forcing 결과 해석과 chunk-wise vs frame-wise (배점 15점, 난이도 중상)
VBench 결과표를 근거로 (1) Self Forcing이 Wan2.1 및 CausVid 대비 무엇을 달성했는지, (2) chunk-wise AR(chunk=3)과 frame-wise AR의 throughput/latency 차이를 해석하라. (3) Ablation에서 어떤 결론이 나오며 holistic distribution matching loss와 어떻게 연결되는지 서술하라.

**모범답안**
1. 표 [p.28-29]: Wan2.1(통 생성) 0.78 FPS, latency 103 s, Total 84.26. CausVid 17.0 FPS, 0.69 s, Total 81.20. Self Forcing chunk-wise 17.0 FPS, 0.69 s, Total 84.31. -> 같은 스트리밍 속도의 CausVid보다 화질(Total) 약 3.1점 높고, Wan2.1과 화질이 비슷하면서 latency 103 s -> 0.69 s로 약 149배(슬라이드 "x150") 빠르다. "17 FPS + sub-second latency + 좋은 화질"이 목표를 만족한다.
2. chunk vs frame: frame-wise는 8.9 FPS, latency 0.45 s. chunk-wise는 17.0 FPS(약 1.9배), latency 0.69 s. chunk는 3프레임을 한 번에 만들어야 하므로 한 번의 생성 시간이 길지만 단위시간당 프레임 수가 많다. 3배가 아닌 이유는 교수가 "여러 다른 요인"이라고만 말했다. 교수의 가상 예: 같은 시간에 frame-wise 5회 = 5프레임, chunk-wise 4회 x 3 = 12프레임.
3. Ablation [p.32] (frame-wise, 4-step, Total): DF+DMD 80.56, TF+DMD 78.12, Self Forcing(DMD) 84.26, SF(SiD) 83.54, SF(GAN) 83.27. 결론은 "Self Forcing + DMD가 최고". chunk-wise에서도 SF(DMD) 84.31 > DF+DMD 82.76 > TF+DMD 82.32.
4. 연결: TF/DF는 프레임별 denoising loss, SF는 여러 프레임을 denoise한 결과의 전체 비디오 분포를 맞추는 holistic distribution matching loss이다 [p.22]. 자기 출력이 이어진 전체 결과를 평가하므로 누적 오차가 loss에 반영된다는 해석은 (일)이며, 교수는 DMD 내부 식은 다루지 않았다.

**채점 포인트**
- Wan2.1 대비 latency 약 149배, 화질 유사 / CausVid 대비 화질 우위 (4점)
- chunk-wise 17.0 대 frame-wise 8.9 FPS, latency는 반대로 0.69 대 0.45와 그 이유 (4점)
- Ablation 수치와 "SF + DMD 최고" 결론 (4점)
- Frame-wise 대 holistic loss 연결 (3점)

---

## 덱 08: Physical AI (UniPi, PhysWorld)

### 문제 8-1. MDP 대 Unified Predictive Decision Process (배점 10점, 난이도 하)
"Video model == policy인가?"라는 질문에 UniPi가 "Yes"라고 답하는 조건을 쓰고, 고전 MDP의 세 가지 불편함과 UniPi가 각각을 어떻게 대체하는지 설명하라.

**모범답안**
1. 조건 [p.6]: "if we can extract control actions from a generated video". 비디오 모델이 로봇이 움직이는 비디오를 만들 수 있고, 그 비디오에서 액션을 뽑을 수 있으면 policy 역할을 한다.
2. MDP의 세 불편함 [p.7, 09:38-16:23]
   - 상태 인터페이스: 환경 하나에 상태 정의 하나 -> UniPi는 **video == state**. 어떤 환경이든 카메라로 찍으면 같은 인터페이스.
   - Reward function: 태스크마다 설계해야 해서 번거롭고 일반화가 어렵다 -> **보상 함수 불필요**. 비디오 데이터(예: 축구 선수 영상)에 "공으로 가까이 간다"는 행동이 암묵적으로 들어 있어 비디오 모델이 무엇이 잘하는 행동인지 데이터 분포로 이미 안다(교수는 어떤 행동을 보게 하느냐는 데이터 선택이 좌우한다고 단서를 붙임).
   - Dynamics model: 환경마다, 같은 환경이라도 에이전트마다 필요해서 조합적으로 폭증 -> **any video-based planner**로 통합.
3. 원리: 상태 = 이미지/비디오, 목표 = 텍스트, 전이 = 생성모델이 학습한 비디오의 시간적 일관성으로, 세 요소를 하나의 생성모델이 흡수한다 [2.3절].
4. 공짜는 아니다: 마지막 액션 추출용 inverse dynamics는 로봇/태스크마다 필요하며, 이 약점을 PhysWorld가 공격한다.

**채점 포인트**
- "생성 비디오에서 control action 추출 가능하면 Yes" (3점)
- 3항목 대응표(상태/보상/동역학) 정확 (5점)
- 보상이 필요 없는 이유(데이터 분포에 내재) 또는 한계(inverse dynamics) 언급 (2점)

---

### 문제 8-2. UniPi 파이프라인 4단계와 폐루프 필요성 (배점 15점, 난이도 중, 수치)
UniPi의 4단계(첫 프레임 조건/계층적 계획/inverse dynamics/action execution)를 순서대로 쓰고 각 단계의 이유를 설명하라. 개방루프로 20스텝을 실행할 때 스텝당 성공확률이 0.95, 0.99이면 전체 성공확률은 얼마인가? 이를 폐루프 재계획의 동기와 연결하라.

**모범답안**
1. Step 1 첫 프레임 조건 + tiling [p.9]: 첫 프레임을 모든 미래 프레임 슬롯에 복제하여 조건으로 concat. 시간이 지나면 색이 바뀌거나 건드리지 않은 물체가 사라지는 일관성 붕괴가 생기므로, 첫 프레임의 주황 블록이 마지막 프레임에도 같은 위치/색으로 있게 한다.
2. Step 2 계층적 계획, coarse-to-fine temporal super-resolution [p.10]: 듬성듬성한 키프레임을 먼저 생성하고 그 사이를 시간축 super-resolution으로 채운다. 이미지 SR이 가로세로를 키우듯 시간축을 키우는 것(슬로모션). 이것이 로봇의 plan이 된다. 긴 비디오를 한 번에 촘촘히 만들면 비용과 오차가 커지기 때문 (일).
3. Step 3 inverse dynamics [p.11]: a_t = f_inv(x_t, x_{t+1}). 인접 프레임에서 사이의 액션을 복원. inverse kinematics 비유. "small model, per-task", GT action-video pair 필요.
4. Step 4 action execution [p.12]: H개 프레임의 액션을 실행하고, 환경의 새 관측을 다시 첫 프레임으로 삼아 재생성(폐루프). 오차가 쌓이기 전에 실제 관측으로 리셋한다.
5. 수치 (일): 개방루프 성공확률 p^N. 0.95^20 = 약 0.358(36%), 0.99^20 = 약 0.818. 스텝당 5% 실패만으로도 20스텝 뒤에는 절반 이상 실패한다. 폐루프는 매 H스텝마다 편차를 교정하므로 단순 곱보다 높아질 수 있다. 이 수치는 강의에서 말한 것이 아니고 동기를 보이기 위한 계산이다.
6. 토이 예 (일): 위치 (10,20)->(12,20)->(14,18)->(14,15)이면 a_0 = (+2,0), a_1 = (+2,-2), a_2 = (0,-3). 실행 후 실제 위치가 (13.5, 14.8)이면 이를 새 첫 프레임으로 삼아 0.5cm 오차를 다음 라운드에서 보정한다.

**채점 포인트**
- 4단계 순서와 각 이유 (8점)
- inverse dynamics 식, 학습 데이터 요건 (2점)
- 0.358, 0.818 계산 (3점)
- 폐루프(매 H스텝 재관측) 연결 (2점)

---

### 문제 8-3. 평가 방식과 combinatorial generalization (배점 15점, 난이도 중)
(1) UniPi가 FID/FVD 대신 task completion accuracy를 쓰는 이유와 VLM 판정의 문제점을 서술하라. (2) Table 1에서 UniPi와 baseline의 성능을 비교하고 Novel 설정에서 무엇이 드러나는지 해석하라. (3) combinatorial generalization의 정의와 왜 가능한지 설명하라.

**모범답안**
1. 지표 [p.13, 28:43-31:23]: 비디오 품질 지표(FID, FVD)는 로봇 성능을 대변하지 않으며 궁극 지표는 태스크 성공 여부이다. 시뮬레이션이면 상태에서 규칙 기반으로 판정, 어려우면 VLM에게 "태스크가 잘 수행됐나요?"를 묻는다. 교수는 VLM마다/호출마다 점수 스케일이 달라질 수 있고(1-5점에서 어떤 VLM은 후하고 어떤 건 짜다) 평가가 아직 정립되지 않았으므로 어떤 프로젝트/모델/질문을 썼는지 명시해야 한다고 했다.
2. Table 1: UniPi는 Seen Place 59.1, Seen Relation 53.2, Novel Place 60.1, Novel Relation 46.1. baseline은 대부분 한 자릿수~10%대(예: State + Transformer BC 19.4/8.2/11.9/3.7). Novel Place 기준 UniPi 60.1 대 최고 baseline 13.2로 약 4.6배. 대부분의 모델이 Seen보다 Novel에서 못하는 반면 UniPi는 Novel에서도 높다.
3. combinatorial generalization [p.14-16]: unseen combination of goals에 대한 일반화. 학습에 (색 x 모양 x 관계)의 모든 조합이 없어도 본 요소들의 새 조합("orange block을 red block 왼쪽에")을 만든다. 이유 (일): 생성모델이 객체/속성/관계를 분해된 표현으로 학습해 새 조합을 합성하는 반면, BC baseline은 (상태, 액션)을 암기하는 경향이 크다.
4. Place는 "X를 Y에 놓아라", Relation은 "X를 Y의 왼쪽에 놓아라"로 더 어렵다.

**채점 포인트**
- 성공/실패 지표의 이유와 VLM 판정 한계(스케일, 설정 명시) (5점)
- Table 1 핵심 수치와 4.6배 계산, Novel에서의 의의 (5점)
- combinatorial generalization 정의와 원리 (5점)

---

### 문제 8-4. PhysWorld: 파이프라인과 reward 식 (배점 20점, 난이도 상, 수치)
(1) PhysWorld가 고전 RL의 environment와 reward를 무엇으로 대체하는지 쓰고 파이프라인 순서를 설명하라. (2) object tracking reward (식 8)와 grasp reward (식 9)를 쓰고 의미를 설명하라. (3) w_pos = 1, k_pos = 10 (m 단위), 방향항 무시로 위치 오차 0 m, 0.05 m, 0.2 m의 위치항을 계산하고, tau = 0.03 m일 때 거리 0.05 m와 0.02 m의 grasp reward를 구하라.

**모범답안**
1. 대체 [p.26]: environment -> a world model(비디오 생성 + 시뮬레이션 재구성), reward -> reconstruction. 월드 모델의 상태 변화(생성 비디오)를 시뮬에서 따라 하는 것이 reward다.
2. 파이프라인 [p.27-30]: 이미지 + task prompt -> task-conditioned video generation -> depth 추정, 모든 프레임을 3D로 unproject하여 4D point cloud -> 물체별 textured mesh -> physical scene reconstruction. 후처리 3가지: Physical properties(VLM으로 질량 추정 후 할당, 비디오 모델은 물성 라벨이 없다), Gravity alignment(지지면 법선을 월드 위쪽에 맞춤), Collision optimization(초기 penetration을 줄이도록 높이 조정). 그다음 RL로 정책 학습, 실세계 zero-shot 배포.
3. 식 (8): r_trk = w_pos exp(-k_pos ||p_obj - p_o||_2) + w_ori exp(-k_ori ||q_obj - q_o||_2). p_o, q_o는 비디오가 생성한(관측된) 물체 위치/자세, p_obj, q_obj는 시뮬 물체의 값. 시뮬 물체가 비디오 궤적에 가까울수록 reward가 1에 가깝다.
4. 식 (9): r_grasp = -w_grasp * 1[||p_ee - p_obj||_2 > tau]. end-effector와 물체 거리가 임계값 tau보다 멀면 벌점으로 안정적 파지를 유도한다.
5. 교수 핵심 [1:03:10]: 비디오에서 관측된 물체 궤적은 바꿀 수 없는 고정 목표이고 바꿀 수 있는 것은 시뮬 안 로봇의 행동뿐이다. 그래서 "고정된 목표 궤적에 시뮬 물체를 맞추는" 문제가 되고 reward가 태스크 무관하게 단순해진다.
6. 계산 (가상값): 오차 0 m -> e^0 = 1.0, 0.05 m -> e^-0.5 = 약 0.607, 0.2 m -> e^-2 = 약 0.135. grasp: 0.05 m > 0.03 m이므로 r = -w_grasp, 0.02 m이면 0.

**채점 포인트**
- environment/reward 대체 관계 (3점)
- 파이프라인 순서와 후처리 3가지 (5점)
- 식 (8), (9) 항 해석 (5점)
- 수치 1.0 / 0.607 / 0.135 / -w_grasp / 0 (4점)
- 고정 궤적 때문에 reward가 단순해진다는 논점 (3점)

---

### 문제 8-5. UniPi와 PhysWorld 비교 및 생성기 품질 (배점 15점, 난이도 중상)
UniPi와 PhysWorld를 (비디오의 역할, 액션 획득 방법, 추가 학습/데이터, 병목) 관점에서 비교하라. 또 usable video 비율 표가 시사하는 바를 쓰라.

**모범답안**
1. 비교 (8.1절)
   - 비디오의 역할: UniPi는 plan 자체, PhysWorld는 물체 움직임의 제안(목표 궤적).
   - 액션 획득: UniPi는 inverse dynamics로 프레임쌍 -> 액션 회귀, PhysWorld는 시뮬에서 RL.
   - 추가 요구: UniPi는 태스크별 작은 inverse dynamics 모델과 GT action-video pair [p.22], PhysWorld는 시뮬 환경 재구성(depth, mesh, VLM 질량)과 RL.
   - reward: UniPi 불필요, PhysWorld reconstruction 기반(tracking + grasp).
   - 물리가 틀린 비디오: UniPi는 inverse dynamics가 그대로 따라가려 하고, PhysWorld는 시뮬레이터가 물리 피드백으로 제약한다. 결론 문장: "Generated video proposes object motion. A reconstructed simulator supplies physical feedback." [p.35]
   - 병목: UniPi는 inverse dynamics 데이터/태스크별 학습, PhysWorld는 비디오 생성기 품질과 재구성 비용.
2. 교수 요약: 첫 방식은 생성 비디오를 입력으로 액션을 직접 회귀, 두 번째는 비디오가 생성한 것을 로봇이 따라 하도록 reward를 설계.
3. 생성기 품질 [p.34]: usable(물체 pose가 신뢰할 만한) 비율은 Veo3 70%, Tesseract 36%, CogVideoX 1.5-5B 4%, Cosmos-2B 2%. Veo3 대 Cosmos-2B는 70/2 = 35배. 100개 생성 중 Veo3는 30개를 버리고, Cosmos-2B는 사실상 쓸 수 없다. "Video generator should be better."
4. 교수의 비평(녹취 불확실): Veo3는 내부 모델이라 재현이 어렵고 Cosmos는 가장 작은 모델을 비교 대상으로 가져온 점은 공정하지 않다.

**채점 포인트**
- 액션 획득 방식 차이(회귀 대 RL) (4점)
- UniPi 한계(GT action-video pair, task별)가 PhysWorld 동기라는 연결 (3점)
- 물리 피드백/병목 대조 (4점)
- usable 비율 4개 수치와 35배, 의미 (4점)

---

### 문제 8-6. VLM, VLA, image-to-video의 차이 (배점 10점, 난이도 하)
"How do we make a robot pick up a cup?"를 예로 VLM, VLA, image-to-video 모델의 출력 차이를 설명하고, 이 장의 두 논문이 image-to-video로 로봇을 움직이게 하는 방식을 한 줄씩 요약하라.

**모범답안**
1. 표 [p.21]: VLM은 language response(컵이 어디 있는지 설명), VLA는 robot action(그리퍼를 컵으로 이동 -> 모터 명령), image-to-video는 future visual frames(컵이 집어지는 모습을 보여줌).
2. VLA는 VLM에 액션 출력을 붙인 것이고, image-to-video 모델은 원래 로봇을 위한 모델이 아니다.
3. UniPi: 생성된 프레임열에서 inverse dynamics로 액션을 회귀한다. PhysWorld: 생성 비디오를 3D 시뮬로 재구성하고 reconstruction reward로 RL을 돌려 정책을 얻는다.
4. 참고 (일): VLA는 로봇 액션 라벨이 필요하다. 이는 강의 p.21의 내용이 아니라 일반 지식이다.

**채점 포인트**
- 세 모델의 출력 유형 구분 (5점)
- 두 논문의 한 줄 요약 정확 (4점)
- 일반 지식 표기 (1점)

---

## 덱 09: Audio-Video (Syncphony, JAM-Flow)

### 문제 9-1. 기존 Audio-to-Video의 한계와 Syncphony의 설계 동기 (배점 10점, 난이도 하)
기존 audio-to-video 방법의 두 가지 접근과 각각이 세밀한 동기화에 실패하는 이유를 설명하고, 이것이 Syncphony의 어떤 설계로 이어지는지 쓰라.

**모범답안**
1. Magnitude-based adjustment [p.3 [1]]: 소리 크기에 따라 움직임 크기를 조절한다. "소리가 큰 곳에 움직임이 크다"는 가정이 틀릴 수 있다. 병을 들어 책상을 탁 칠 때는 움직임이 멈추는 순간에 소리가 난다. 즉 크기 != 움직임이다. 사자 으르렁 예처럼 1-to-1 대응도 아니다.
2. Audio-to-text projection [p.3 [2]]: T2V 모델의 텍스트 자리에 오디오를 투영한다. 텍스트와 비디오는 시간축을 공유하지 않는다는 구조적 한계가 있다. 텍스트에 "1초에 한 번 짖는다"고 쓸 수는 있어도 비디오에 1초마다 신호를 줄 수는 없고, 텍스트 전체가 통째로 뜻을 가질 뿐이라 간접적이다.
3. 공통 원인: 간접 매핑이 오디오의 복잡하고 세부적인 시간 구조를 반영하지 못한다.
4. 설계 동기 (일): 오디오는 시간 해상도를 가지므로 프레임 t의 쿼리가 오디오 t의 키를 직접 보게 해야 한다. Syncphony는 오디오를 cross-attention(Q = 비디오 토큰, K/V = 오디오 토큰)으로 주입하고 RoPE로 시간을 정렬한다.
5. 부가: 이름은 audio-to-video이지만 텍스트도 암묵적으로 입력된다("audio-and-text-to-video") [01:06].

**채점 포인트**
- magnitude 방식의 실패 이유와 책상 치기 예 (3점)
- audio-to-text 방식의 시간축 비공유 지적 (3점)
- 직접 시간 대응을 가능케 하는 설계(cross-attention + RoPE)로의 연결 (3점)
- 텍스트 암묵 가정 또는 1-to-1 아님 (1점)

---

### 문제 9-2. RoPE와 시간 정렬 (배점 15점, 난이도 중, 수치)
(1) Syncphony에서 비디오와 오디오 토큰의 RoPE를 어떻게 정렬하며 왜 sync에 도움이 되는지, RoPE가 없으면 어떻게 되는지 설명하라. (2) 25 fps 비디오에서 프레임 간격과 44.1 kHz 오디오의 프레임당 샘플 수를 계산하라. (3) 단순 2차원 모형(각도 10도 x 위치)에서 위치 차 0, 1, 5, 9에 대한 점수 cos 값을 구하라.

**모범답안**
1. RoPE: 위치 임베딩을 feature에 concat하는 대신 위치에 따라 벡터를 **회전**시킨다(첫 번째 10도, 두 번째 20도, ...). concat과 효과는 같고 학습이 더 잘 된다(교수). 수식 유도는 생략되었다.
2. 정렬: 25 fps면 프레임 간격 1/25 = 0.04 s. 프레임 4개의 위치 0,1,2,3, 오디오도 [0,0.04), [0.04,0.08), ... 4개 chunk에 같은 위치 0,1,2,3을 부여한다. 같은 시간의 비디오와 오디오 토큰은 같은 각도로 회전하므로 Query-Key 유사도가 최대가 되어 해당 시점 오디오 Value를 가장 많이 가져온다. RoPE가 없으면 "temporal sync collapses" [p.4], 즉 생성 비디오가 오디오에 잘 맞지 않는다.
3. 수치 (일): 25 fps -> 0.04 s. 44100/25 = 1764 샘플/프레임. 5초 클립은 125 프레임, 220,500 샘플.
4. 회전 모형 (일): q_m . k_n = |q||k| cos(theta (m - n)), theta = 10도. 차 0 -> cos 0 = 1.000, 차 1 -> cos 10도 = 0.985, 차 5 -> cos 50도 = 0.643, 차 9 -> cos 90도 = 0. 점수가 절대 위치가 아니라 상대 위치 차의 함수라는 점이 핵심이다. 실제 RoPE는 차원쌍마다 주파수가 다르므로 단일 각도는 단순화다.
5. 보충 [20:28-22:29]: 시간 해상도 차이는 data loader/인코더가 구간에 맞게 잘라서 맞추고, 표현 공간 차이는 linear(projector) 층이 맞춘다. RoPE가 하는 일이 아니다.

**채점 포인트**
- 회전 개념과 "같은 시간 = 같은 위치(각도)" (4점)
- 유사도 최대 -> sync 향상, RoPE 없으면 sync 붕괴 (3점)
- 0.04 s, 1764 샘플 (3점)
- cos 값 4개 (3점)
- 시간 해상도(loader) / 공간 차이(projector)는 RoPE가 아님 (2점)

---

### 문제 9-3. Motion-aware Loss (배점 15점, 난이도 중상, 수치)
(1) Motion-aware Loss 식을 쓰고 각 항의 역할을 설명하라. (2) 원래 flow matching 항을 남기는 이유를 설명하라. (3) 스칼라 latent GT가 z = [0.0, 0.0, 0.8, 0.8]이고 lambda = 1, 모든 프레임의 속도 예측 오차가 0.1일 때 프레임별 loss를 계산하라.

**모범답안**
1. 식 (p.8, 식 (1)): L = ||v_hat_t - v_t^GT||^2 + sum_l lambda ||(v_hat_t^(l) - v_t^GT(l)) (.) (z_1^GT(l) - z_1^GT(l-1))||^2, lambda = 1. 첫 항은 원래 flow matching loss, 둘째 항은 프레임 l의 속도 오차에 **인접 GT 프레임 latent 차이(= motion)** 를 원소별 곱한 값이다. 움직임이 큰 곳의 loss는 증폭되고 작은 곳은 덜 반영된다. 가중은 예측이 아니라 GT 프레임 latent 차이로 계산한다.
2. 동기 [p.7]: 움직임은 시공간적으로 국소화되어 있다(볼링공이 구르는 곳, 핀이 쓰러지는 곳). 표준 diffusion loss만으로는 sync가 잘 안 맞았다 [p.5]. 교수는 "소리 큰 곳에 움직임이 많다"가 엄밀히는 틀렸고 최소한 움직임과 소리 사이에 correlation이 있다고 정정했다.
3. 원래 항을 남기는 이유 [26:00]: 움직임이 없으면 인접 프레임 차이가 0이라 둘째 항이 항상 0이므로 학습 신호가 없어진다. 움직임이 작아도 생성은 잘해야 하므로 모든 곳에 기본 loss를 걸고 가중항을 추가한다.
4. 계산 (일): 인접 차이 m = [-, 0, 0.8, 0].
   - 정지 프레임(l=2, 4): 둘째 항 (0.1 x 0)^2 = 0, 총 0.01 (첫 항만, 0.1^2).
   - 움직임 프레임(l=3): 둘째 항 (0.1 x 0.8)^2 = 0.0064, 총 0.0164로 같은 오차에서 64% 더 큰 loss.
   - 오차 0.2이면 첫 항 0.04, 둘째 (0.2 x 0.8)^2 = 0.0256, 합 0.0656. 정지 프레임은 0.04 그대로.
5. 효과 [38:37]: 이 loss가 없으면 개구리 울음주머니/사자 입이 소리가 끝난 뒤에도 부푼 채/벌린 채 유지되고, 풀 모델은 소리 끝에 맞춰 멈춘다. 원소별 곱이므로 시간뿐 아니라 공간적으로도 움직임 위치에 집중한다.

**채점 포인트**
- 식과 GT 차이 가중 (4점)
- 원래 항 유지 이유(정지 시 둘째 항 0) (4점)
- 0.01 / 0.0164 / 0.0656 (4점)
- 효과(소리 종료 후 움직임 지속 방지) 또는 국소화 동기 (3점)

---

### 문제 9-4. CFG의 유도와 Audio Sync Guidance (배점 20점, 난이도 상, 수치)
(1) 베이즈 정리로부터 classifier-free guidance가 어떻게 나오는지 유도하라. (2) Audio Sync Guidance의 식과 CFG의 대응 관계, off-sync 모델을 만드는 방법(오디오를 0으로 넣는 것과의 차이)을 설명하라. (3) v_full = [1.0, 0.5], v_off = [0.6, 0.4], w = 3일 때 가이드된 속도를 계산하고 검산하라.

**모범답안**
1. 유도 [31:58, p.18-22]: p(c|z) = p(z|c) p(c) / p(z). 분자는 같고 분모에 p(c)만 추가되므로 p(c|z)와 p(z|c)/p(z)는 비례한다. 로그와 gradient를 취하면 p(c)는 z와 무관하므로 grad log p(c|z) = grad log p(z|c) - grad log p(z), 즉 "조건 있을 때의 방향 - 조건 없을 때의 방향"이 classifier가 알려주는 방향이다(implicit classifier). 별도 classifier(classifier guidance)가 필요 없고, 하나의 네트워크가 가중치를 공유하며 cond/uncond 모두 학습(무조건 입력 = 빈 문자열)한다. 결합식 eps_tilde = (1+w) eps(z,c) - w eps(z).
2. Audio Sync Guidance [p.9]: v_tilde^w = (1+w) v_theta(z_t) - w v_theta^off-sync(z_t). Full model은 모든 레이어를 사용하고, off-sync model은 **오디오 cross-attention 레이어를 건너뛴다(instead of audio to zero)**. 대응: 조건 있는 모델 <-> full, 조건 없는 모델 <-> off-sync. 추가 모델 학습이 필요 없고 forward 2회가 필요하다.
3. 대수: (1+w) v_full - w v_off = v_full + w (v_full - v_off). 오디오 레이어가 기여하는 방향을 w배 더 민다.
4. 계산 (일): d = v_full - v_off = [0.4, 0.1]. v_tilde = 4[1.0, 0.5] - 3[0.6, 0.4] = [4.0 - 1.8, 2.0 - 1.2] = [2.2, 0.8]. 검산 v_full + 3d = [1.0 + 1.2, 0.5 + 0.3] = [2.2, 0.8]로 일치. w = 0이면 가이던스 없음, w가 크면 과증폭 위험(일). p.23에서 omega = 3을 사용.
5. 왜 0 입력이 아닌 skip인가: 슬라이드는 "instead of audio to zero"만 명시하고 이유는 강의에서 설명하지 않았다. 0 입력이 학습 분포 밖이라 불안정할 수 있다는 것은 (일, 추측)으로만 쓴다.
6. 효과 [37:37]: 가이던스가 없으면 세 번 치는 예에서 한 번이 공중에서 멈추는 등 움직임이 이상해진다.

**채점 포인트**
- 베이즈 비례 -> log 차 -> 조건 - 무조건 (5점)
- 공유 가중치, 빈 문자열, CFG 식 (3점)
- Audio Sync Guidance 식과 off-sync = 레이어 skip (4점)
- [2.2, 0.8] 계산과 검산 (5점)
- (일)/(추측) 구분 표기 (3점)

---

### 문제 9-5. CycleSync 지표 (배점 10점, 난이도 중)
기존 sync 지표의 문제점을 지적하고, CycleSync의 절차와 왜 이런 방식인지 설명하라. 표 7, 8의 수치로 그 타당성을 논증하라.

**모범답안**
1. 기존 지표(AV-Align, RelSync, AlignSync)는 "그럴듯한 동적 움직임"을 선호한다 [p.26]. 사람은 Syncphony가 낫다고 보는데 지표는 Pyramid Flow가 낫다고 나왔고, 동시 촬영된 실제 영상에서 오디오-비디오 시간을 어긋나게 해도 지표가 제대로 반응하지 않았다.
2. CycleSync 절차 [p.27, 40:39]: (a) 입력 오디오 A로 A2V가 비디오 V 생성, (b) 기존 V2A 모델로 V에서 오디오 A' 재생성(비디오 생성은 어렵지만 비디오로부터 오디오 생성은 쉽다), (c) A와 A'의 **피크 타이밍**을 비교(소리 자체가 아니라 피크 위치). 되돌아오므로 Cycle.
3. 이유 (일): 비디오에 소리 타이밍 정보가 충분히 들어 있어야 V2A가 같은 피크를 복원하므로 sync를 정보량 관점에서 측정한다.
4. 근거 [p.28]: 사람 선호와의 상관 CycleSync 0.486(95% CI 0.053~0.919), AV-Align 0.043, RelSync -0.623, AlignSync -0.625. 표 8에서 Pyramid Flow는 Human 2.68, CycleSync 8.15, Syncphony는 Human 4.30, CycleSync 22.04로 **CycleSync만** 사람 선호와 같은 순위를 낸다(다른 3개는 Pyramid Flow가 더 높음).
5. 주의: CI가 넓다(표본이 작다는 신호, (일)).

**채점 포인트**
- 기존 지표 문제(그럴듯한 움직임 선호, 오프셋 검증 실패) (3점)
- A2V -> V2A -> 피크 비교 절차 (3점)
- 상관 수치 4개 및 순위 일치 논증 (3점)
- CI 한계 또는 정보량 해석 (1점)

---

### 문제 9-6. JAM-Flow의 구조와 Syncphony와의 비교 (배점 20점, 난이도 상)
(1) JAM-Flow가 Syncphony와 달리 해결하려는 문제와 입력 조합의 flexibility를 설명하라. (2) selective fusion, aligned RoPE, asymmetric masks, inpainting loss 각각의 내용과 이유를 설명하라. (3) 오디오와 모션의 표현(mel-spectrogram, keypoint)을 선택한 이유와 디코더를 쓰라.

**모범답안**
1. 문제 설정 [p.33]: Syncphony는 오디오 = 입력, 비디오 = 출력의 한 방향이다. JAM-Flow는 오디오와 모션을 **동시에(joint)** 생성하며 둘이 서로 조건이자 출력이 될 수 있다. 텍스트만 주면 비디오와 오디오를, 오디오만 주면 비디오와 자막을 낸다(flexible inputs). 이름에 text가 빠져도 텍스트는 입력된다.
2. MM-DiT [p.34]: 원래 text-to-image 구조로, 조건에 cross-attention 대신 **모든 것을 self-attention**으로 처리한다. 각 모달리티 Q,K,V를 합쳐 하나의 attention을 수행한다. cross-attn은 정보가 한 방향이고 joint attention은 양방향이라 두 모달리티가 모두 생성 대상일 때 자연스럽다(일).
3. Selective fusion [p.36]: 레이어의 절반(N/2)만 joint attention, 나머지는 모달리티 전용으로 두어 모달리티 고유 강점을 보존한다.
4. Aligned RoPE [p.37]: 모션과 오디오의 토큰 수(시퀀스 길이)가 달라 단순 인덱스 공유가 불가능하므로 시간 위치를 **정규화**한다. 예 (일, 가정): 5초에서 모션 125토큰, 오디오 500토큰이면 p = (index + 0.5)/길이로 모션 62번 -> 0.5, 오디오 249번 -> 0.499로 같은 시간이 거의 같은 값을 받는다. 슬라이드에 수식이 없어 정확한 정규화식은 확인 불가.
5. Asymmetric masks [p.38]: 허용된 영역만 attention을 계산하게 강제하며 RoPE보다 강력한 hard 제약이다. 모션 mask는 시간상 가까운 이웃만(local), 오디오 mask는 글로벌 컨텍스트를 유지한다. 이유(교수): 텍스트와 맞춰 볼 때 "Hi, how are you"의 단어들이 오디오 어디에 들어갈지 알 수 없어 오디오 안에서는 유연하게 섞게 한다. 토이 예 (일): 8토큰, 이웃 반경 1이면 모션 토큰 i=3은 모션 3개 + 대응 오디오 3개 = 6개, 오디오 토큰 j=3은 오디오 8개 + 대응 모션 3개 = 11개(full은 16개).
6. Inpainting loss [p.39]: L = L_audio + L_motion, 각각 마스크된 위치에만 flow matching loss(속도 목표 e_1 - e_0, a_1 - a_0). 보이는 토큰은 조건, 안 보이는 토큰만 생성 대상이므로 한 학습으로 입력 조합이 달라져도 처리한다. 토이 (일): 마스크 토큰 오차가 오디오 0.04, 모션 0.09이면 L = 0.13. 오디오 전부 마스크 + 모션 보임이면 L_audio만, 반대면 L_motion만, 둘 다 마스크면 완전 joint.
7. 표현 [p.40]: 오디오 = mel-spectrogram을 생성하고 Vocos decoder(vocoder)로 파형 복원. 모션은 비디오가 아니라 **keypoint**이며 입 모양이 중요하므로 21개 중 4개만 사용하고 pretrained 렌더러(LivePortrait Decoder)로 비디오를 만든다. 아키텍처에 비디오 픽셀이 들어가지 않는다. 저차원이라 joint 학습이 효율적이라는 해석은 (일)이다.

**채점 포인트**
- 단방향 대 joint, flexible inputs (3점)
- joint self-attention 대 cross-attention, selective fusion (3점)
- aligned RoPE: 길이가 달라 시간 정규화 (3점)
- asymmetric masks: 모션 local / 오디오 global, 이유 (4점)
- inpainting loss: 마스크 위치만, L_audio + L_motion, 이유 (4점)
- 표현/디코더 (3점)

---

## 덱 10: VLM

### 문제 10-1. CLIP의 대칭 InfoNCE 손계산 (배점 20점, 난이도 상, 수치)
배치 N=3의 cosine 유사도 행렬(행 = 이미지 I1-I3, 열 = 텍스트 T1-T3)이 다음과 같다.

```
        T1    T2    T3
I1     0.8   0.3   0.1
I2     0.2   0.7   0.4
I3     0.1   0.3   0.6
```
(1) CLIP의 대칭 InfoNCE 손실식을 쓰고 positive/negative를 지정하라. (2) 온도 tau = 0.1 (logit = 10 x s)일 때 image->text 손실과 I1 행의 softmax 확률을 계산하라. (3) text->image 방향에서 T3 열의 손실을 계산하고 왜 image->text보다 큰지 설명하라. (4) 왜 두 방향을 평균하는가, tau를 1로 올리면 어떻게 되는가.

**모범답안**
1. 식 [p.9]: L = 1/2 (CE_{i->t} + CE_{t->i}). 풀어 쓰면 L = -(1/2N) sum_i [log(e^{t x_i.y_i} / sum_j e^{t x_i.y_j}) + log(e^{t x_i.y_i} / sum_j e^{t x_j.y_i})]. 대각선(i = j)이 positive, 비대각이 negative. 행 softmax = "이미지 i가 N개 텍스트 중 어느 것인가", 열 softmax = "텍스트 i가 N개 이미지 중 어느 것인가".
2. image->text (logit 행렬 [8,3,1], [2,7,4], [1,3,6]):
   - I1: exp = [2980.96, 20.09, 2.72], 합 3003.77, p(정답) = 0.9924, loss = -ln 0.9924 = 0.0076.
   - I2: exp = [7.39, 1096.63, 54.60], 합 1158.62, p = 0.9465, loss = 0.0550. I3: p = 0.9465, loss = 0.0550.
   - 평균 CE_{i->t} = (0.0076 + 0.0550 + 0.0550)/3 = 0.0392.
3. text->image, T3 열 logit = (1, 4, 6): exp = [2.72, 54.60, 403.43], 합 460.75, p(I3) = 0.8756, loss = -ln 0.8756 = 0.1329. 행 방향 I3의 0.0550보다 큰 이유는 T3 열에서 I2(유사도 0.4)가 hard negative로 경쟁하기 때문이다. 열 평균은 (0.0034 + 0.0360 + 0.1329)/3 = 0.0574이고 L = 0.5 x (0.0392 + 0.0574) = 0.0483.
4. 두 방향 평균의 이유: 행은 텍스트 3개를, 열은 이미지 3개를 경쟁 상대로 삼아 서로 다른 구조를 학습한다. 한쪽만 쓰면 반대쪽 구조가 학습되지 않는다 (일 해석, 교재 예제에서 두 손실이 달라지는 것으로 확인).
5. tau = 1 (logit = s): I1 행 p(정답) = 2.226/4.681 = 0.4755, loss 0.7431. I2, I3는 p = 0.4260, loss 0.8535. 행 평균 0.8167로 tau = 0.1 때(0.0392)의 약 20배다. softmax가 평평해져 positive를 충분히 밀어주지 못한다. 작은 tau는 hard negative에 gradient를 몰아주지만 너무 작으면 불안정하다(일). CLIP은 tau를 학습 파라미터로 둔다(일).
6. 효과: 내적만으로 이미지와 텍스트 유사도를 계산하는 인코더 쌍이 얻어진다 [14:12]. 배치 안의 다른 샘플을 공짜 negative로 쓰므로 배치가 클수록 negative가 많아진다(일).

**채점 포인트**
- 식, 대각 = positive, 행/열 softmax 의미 (4점)
- 행 방향 계산(0.9924 / 0.0076 / 0.0392) (4점)
- 열 방향 T3 계산 0.1329와 hard negative 해석 (4점)
- 대칭 평균의 이유 (3점)
- tau 변화 효과(0.8167, flat softmax) (3점)
- 계산 규칙이 맞으면 반올림 오차는 감점하지 않는다

---

### 문제 10-2. SigLIP과 CLIP 비교 (배점 20점, 난이도 상, 수치)
(1) SigLIP이 CLIP의 무엇을 바꾸었고 손실식이 어떻게 되는지 쓰라. (2) 위 3x3 행렬에서 t=10, b=-5 (가정)일 때 SigLIP 손실을 계산하라. (3) 왜 sigmoid 손실은 batch 전체 정규화가 필요 없는지, bias b를 음수로 두는 이유와 함께 설명하라. 강의 내용과 일반 지식을 구분하라.

**모범답안**
1. 변경 [p.11]: CLIP의 C(Contrastive) 부분만 바꿔 **softmax -> pairwise sigmoid**. CLIP은 이미지 1과 텍스트 1..N을 한 번에 softmax하지만, SigLIP은 모든 쌍 (i,j)를 독립적인 이진 분류("맞는 쌍인가")로 처리한다. L = -(1/|B|) sum_i sum_j log( 1 / (1 + e^{z_ij(-t x_i.y_j + b)}) ), z_ij = +1 (i=j), -1 (i != j). 교수: "1년 지나고부터는 전부 SigLIP", 슬라이드: 최근 VLM의 default vision encoder.
2. 계산 (교재 1.6절): logit = 10 s - 5 -> [[3,-2,-4],[-3,2,-1],[-4,-2,1]].
   - Positive (z=+1): ln(1+e^-3) = 0.0486, ln(1+e^-2) = 0.1269, ln(1+e^-1) = 0.3133, 합 0.4888.
   - Negative (z=-1): 손실 = ln(1+e^{logit}). I1: 0.1269, 0.0181. I2: 0.0486, 0.3133. I3: 0.0181, 0.1269. 합 0.6519.
   - 총합 1.1407, 1/|B| = 1/3 -> L = 0.3802.
3. 관찰: 9개의 독립 이진 분류(positive 3 + negative 6)이므로 행 안에서 여러 개가 동시에 높아도 서로 억누르지 않는다. 가장 큰 기여는 hard negative I2-T3 (0.3133)이며 이는 CLIP에서 T3 열 손실이 가장 컸던 위치와 같다.
4. (일) 효율 논거: softmax의 분모는 배치 전체를 알아야 계산되어 여러 GPU에서 feature를 all-gather해야 하고 행/열 두 방향이 모두 필요하다. sigmoid 항은 (i,j) 한 쌍만 보면 되고 정규화 상수가 없어 부분 합을 더해도 같으므로 메모리/통신 효율이 좋고 배치 크기와 손실 정의가 분리된다. 이는 강의에 없는 SigLIP 논문의 주장이다. 강의에서 확인되는 것은 "softmax를 pairwise sigmoid로 바꿨고 downstream이 더 잘 되더라"까지.
5. (일) bias b: negative가 positive보다 압도적으로 많다(N^2 - N 대 N, 여기서 6 대 3). b = -5이면 정보가 없을 때 sigmoid(-5) = 약 0.007로 "대부분 negative"라는 prior를 깔아 학습 초기 불균형을 흡수한다.
6. 비교표: CLIP = 대칭 InfoNCE, 배치 전체 정규화, 온도만 / SigLIP = pairwise sigmoid, 정규화 없음, 온도 t + bias b.

**채점 포인트**
- softmax -> pairwise sigmoid, z_ij 정의와 식 (5점)
- positive 0.4888, negative 0.6519, 최종 0.3802 (6점)
- 독립 이진 분류/비경쟁 성질 설명 (3점)
- 정규화 불필요와 b의 이유 (4점)
- 강의 내용 대 (일) 구분 (2점)

---

### 문제 10-3. CLIP/SigLIP의 한계와 LLM 기반 VLM으로의 전환 (배점 10점, 난이도 중)
CLIP/SigLIP의 한계 4가지를 쓰고, contrastive 목적이 왜 개수/위치/순서 정보를 담지 못하는지 설명하라. 이 한계가 어떤 설계 방향으로 이어지는가? 또 zero-shot 분류 절차를 쓰라.

**모범답안**
1. 한계 [p.12, 20:08-23:50]: (a) 이미지당 **하나의 global vector** (강아지 외 잔디밭도 있는데 하나로 요약). (b) counting, spatial relation, fine-grained grounding에 약하다(one dog / two dogs 프롬프트 구분 실패, 고양이가 강아지 왼쪽/오른쪽, 택시에 매달린 사람의 위치). (c) text encoder가 **bag of words**처럼 동작해 단어 순서를 구분 못한다("I ride horses" 대 "horses ride I"). (d) 결론: 언어 모델이 시각 토큰을 읽어야 한다.
2. 이유 (일): 대조 학습은 "이 이미지 전체가 이 캡션과 맞는가"라는 전역 매칭만 요구하므로 개수/위치/순서 없이도 손실을 낮출 수 있다(shortcut). 웹 캡션이 개수/위치를 거의 서술하지 않는 것도 원인이다.
3. 설계 방향: 이미지와 텍스트를 한 공간에 넣는 것(CLIP)에서, 이미지를 보고 instruction에 답하는 모델은 꼭 한 공간일 필요가 없으므로 vision encoder + connector + LLM 구조로 간다 [10절 마무리].
4. Zero-shot 분류 [p.10]: 클래스명을 "a photo of a {class}."로 만들고 텍스트 인코더로 t_1..t_K를 얻은 뒤, 이미지 feature v와 cosine 유사도가 최대인 클래스를 예측(argmax). 학습에 분류 라벨 없이 임의 문장과 이미지를 정렬했으므로 새 클래스명도 같은 공간에 임베딩된다(일).

**채점 포인트**
- 한계 3개 + 결론 (4점)
- 전역 매칭 shortcut 이유 (3점)
- zero-shot 절차 (2점)
- LLM+connector 방향 연결 (1점)

---

### 문제 10-4. 시각 토큰 산수와 커넥터 비교 (배점 20점, 난이도 상, 수치)
(1) ViT-L/14에서 224x224와 336x336 입력의 토큰 수를 계산하고, self-attention 비용 비율을 구하라. 28x224 이미지가 2x2 merge 후 몇 토큰인지 구하라. (2) Flamingo, BLIP-2, LLaVA-1.5, Qwen2-VL의 connector, 토큰 수, LLM 상태를 표로 쓰라. (3) Perceiver Resampler의 동작 원리와 왜 입력 크기에 무관한 고정 길이 출력이 나오는지, BLIP-2와 Flamingo의 LLM 처리 차이를 설명하라.

**모범답안**
1. 토큰 수 = (H/P)(W/P). 224/14 = 16 -> 16^2 = 256, 336/14 = 24 -> 24^2 = 576. attention은 O(N^2)이므로 576^2/256^2 = 5.06배(토큰은 2.25배). 28x224는 2x16 = 32 패치, 2x2 merge로 8토큰(교수 Qwen2-VL 예). 슬라이드 요지: more pixels -> more tokens -> more compute.
2. 표 [p.20]

| Model | Connector | 토큰 | LLM |
|---|---|---|---|
| Flamingo | Perceiver Resampler + gated xattn | 64 | Frozen |
| BLIP-2 | Q-Former | 32 | Frozen |
| LLaVA-1.5 | MLP projector | 576 (336 px) | Fine-tuned |
| Qwen2-VL | MLP + 2x2 merge | Dynamic | Fine-tuned |

3. Resampler [30:50-32:58]: 고정된 개수(64)의 **learnable query**를 만들고, 인코더 출력 토큰을 key/value로 cross-attention한다. Out = softmax(QK^T/sqrt(d)) V, Q는 64 x d, K,V는 M x d이므로 출력은 항상 64 x d, 즉 출력 개수 = query 수이다(입력 해상도/프레임 수 M과 무관). 필요한 것을 골라 합치므로 resampler라 부르며, 비디오 프레임에도 같은 모듈을 쓴다(프레임당 64, 총 토큰은 프레임 수에 비례한다는 점은 (일)).
4. 압축률 (일): 576토큰 기준 Resampler 9배, Q-Former 18배, 2x2 merge 4배. MLP는 정보를 보존하나 토큰 수가 해상도에 비례하고, learned query는 못 고른 세부(OCR, 세밀 grounding)가 영구 손실될 수 있다.
5. BLIP-2 대 Flamingo [38:12]: 둘 다 vision encoder와 LLM을 얼리지만 Flamingo는 LM 블록 사이에 gated cross-attention 층을 **끼워 넣어** 엄밀히는 LLM을 고친 것이고, BLIP-2는 Q-Former 출력(32토큰)을 선형층으로 LLM 입력 차원에 맞춘 soft prompt로 붙여 LLM을 진짜 그대로 둔다. LLM 능력 보존이 장점이다.
6. BLIP-2 Q-Former 2단계: Stage 1 표현 학습(ITC, ITM, ITG), Stage 2 생성 학습.

**채점 포인트**
- 256/576, 5.06배, 8토큰 (5점)
- 커넥터 표 정확 (5점)
- Resampler 원리: learned query + cross-attn, 출력 수 = query 수 (5점)
- Flamingo 대 BLIP-2 LLM 처리 차이 (3점)
- 압축/정보손실 trade-off (2점)

---

### 문제 10-5. 학습 레시피와 환각 (배점 15점, 난이도 중상)
(1) VLM의 3단계 학습 파이프라인과 단계별 freeze/train 표를 쓰라. (2) 왜 connector를 먼저 학습하는가? (3) LLaVA의 데이터 생성 방식과 2-stage 학습을 설명하라. (4) 환각의 정의와 대책 3가지, RLHF의 부작용을 쓰라.

**모범답안**
1. 3단계 [p.22, 25]: Stage 1 alignment pre-training(image-caption으로 connector 학습), Stage 2 instruction tuning/SFT(VQA, conversation, OCR, chart, document), Stage 3 preference learning(RLHF/DPO).

| Stage | Vision encoder | Connector | LLM |
|---|---|---|---|
| 1 | Frozen | Train | Frozen |
| 2 | Frozen or tuned | Train | Train |
| 3 | Frozen | Frozen or train | Train |

2. 이유 [56:30-57:41]: 비전 인코더와 LLM은 엄청 큰 사전학습 모델이 기준 축을 잡고 있고 connector는 작다(리니어 2개). 작은 것을 먼저 맞춘 뒤 큰 것을 학습해야 하며, 커넥터를 안 맞추고 전체를 풀면 "휘청휘청"(불안정)한다. (일) 랜덤 초기화된 connector의 무의미한 시각 토큰 gradient가 사전학습된 LLM 지식을 망가뜨릴 수 있다.
3. LLaVA [39:11-41:34]: CLIP ViT-L/14 + projector + Vicuna. LLaVA-1.5에서 projector를 선형 1층 -> 2-layer MLP로 바꿔 개선. 데이터는 GPT-4에게 이미지를 보여주지 않고 caption과 bounding box 좌표 텍스트만 주어 instruction 샘플 158K를 만들게 했다(당시 GPT-4가 텍스트 전용이었기 때문, (일)). 학습: Stage 1 projector만, Stage 2 projector + LLM(vision encoder는 계속 frozen) -> 표준이 되었다. 이를 visual instruction tuning이라 부른다.
4. 환각 [p.24]: 이미지에 없는 물체를 묘사(배가 없는데 "배가 흰색"이라 답함). 대책: (a) LLaVA-RLHF의 factually augmented reward model(환각 없는 답에 보상), (b) RLAIF-V(사람 피드백이 비싸므로 오픈소스 모델 피드백), (c) DPO on (faithful, hallucinated) response pairs. RLHF는 사람이 좋아하는 답을 만들지만 오히려 과적합되어 엉뚱한 소리를 하기도 한다(교수). 환각 평가 벤치마크(POPE)는 낚시 질문을 쓴다.

**채점 포인트**
- 3단계와 표 (5점)
- connector 우선 학습 이유 (3점)
- LLaVA 데이터(캡션+박스, 158K)와 2-stage (4점)
- 환각 정의, 대책 3종 (3점)

---

### 문제 10-6. 비디오 VLM의 토큰 예산과 시간 위치 인코딩 (배점 20점, 난이도 상, 수치)
(1) 프레임당 576토큰, 64프레임이면 총 토큰 수와 8프레임 대비 attention 비용 배율을 구하라. 2x2 pooling, Resampler 64/프레임, LLaMA-VID 2/프레임을 적용한 총 토큰도 구하라. (2) 프레임 샘플링 3방식과 토큰 압축 3방식을 설명하라. (3) 일반 1D RoPE가 비디오에서 문제인 이유, M-RoPE, Qwen2.5-VL의 절대 시간 정렬을 설명하라. (4) 긴 비디오 접근과 미해결 문제를 쓰라.

**모범답안**
1. 계산 [p.27, 교재 4.1절]: 576 x 64 = 36,864. 8프레임은 4,608토큰이므로 토큰 8배, attention(N^2) 64배. 2x2 pooling: 144 x 64 = 9,216(attention 1/16), Resampler: 64 x 64 = 4,096, LLaMA-VID: 2 x 64 = 128(288배 감소). 1시간 @1fps에 576/프레임이면 2,073,600(사실상 불가), 2/프레임이면 7,200. 줄이는 두 축은 프레임 수와 프레임당 토큰(분류는 (일)).
2. 프레임 샘플링 [p.28]: (a) uniform(8-32프레임, 가장 간단), (b) keyframe selection(유사도 기반은 확 바뀔 때, 질의 기반은 질문에 맞는 프레임; MPEG I-frame 비유), (c) dynamic FPS(Qwen2.5-VL, 다양한 FPS/길이로 학습). 토큰으로 만들기 전에 프레임을 고르는 이야기다.
3. 토큰 압축 [p.29]: (a) 프레임별 spatial pooling, (b) LLaMA-VID 프레임당 2토큰(context + content; 각 내용은 강의에서 설명 없음, 원 논문 해석은 (일)), (c) token merging(비슷한 토큰을 공간+시간 축으로 병합, 바다 영역 100토큰을 1토큰으로). 인접 프레임이 redundant하므로 손실이 작다.
4. 위치 인코딩 [p.30, 1:03:00-1:06:38]: 시공간 토큰을 일렬로 펼쳐 1D RoPE로 번호를 매기면 같은 위치 픽셀의 다음 프레임은 높이 x 너비만큼 멀고 옆 픽셀은 거리 1로 실제 관계와 비대칭이다. (일) 16 x 16 토큰 프레임이면 다음 프레임이 +256 떨어진다. **M-RoPE**는 t, h, w에 각각 별도 rotary ID를 부여한다(같은 시간 프레임이면 시간 ID 통일). **Qwen2.5-VL**은 temporal ID를 절대 시간에 정렬(3초 프레임이면 3에 해당하는 값)하여 "언제 넘어지나요?" -> "7초" 같은 second-level event localization을 가능하게 한다. (일) dynamic FPS에서는 k번째 프레임의 실제 시각이 일정하지 않으므로 인덱스 대신 실제 시간에 맞춘다. 비디오 생성의 3D RoPE(Week 3), 오디오-비디오 RoPE와 연결된다.
5. 긴 비디오 [p.31]: 한 시간짜리 영상은 어떤 context window도 초과한다. (a) memory bank + streaming encoder(슬라이딩 윈도우로 스트리밍, 중요한 것만 저장하고 query), (b) 클립으로 미리 분할하고 질문에 맞는 클립만 검색해 답하기(RAG와 같은 방식). 미해결 문제: temporal reasoning(계란을 깬 다음에?), causality(왜 넘어져 있나?), event counting(몇 번 때렸나?). (일) CLIP의 counting 한계와 같은 뿌리.

**채점 포인트**
- 36,864, 64배, 압축 후 토큰 수 (5점)
- 샘플링 3방식, 압축 3방식 (5점)
- 1D RoPE의 비대칭 문제와 M-RoPE, 절대 시간 정렬의 목적 (6점)
- 긴 비디오 접근 2종과 미해결 3종 (4점)

---

### 문제 10-7. 통합 이해/생성 모델 비교와 VLM의 역할 (배점 15점, 난이도 중상)
(1) Chameleon, Transfusion, Janus, BAGEL을 이미지 표현, 손실, attention, 한계 관점에서 비교하라. (2) Transfusion에서 텍스트는 causal, 이미지 내부는 bidirectional attention인 이유를 설명하라. (3) 생성 모델 수업에서 VLM이 쓰이는 세 가지 용도와 VLM-as-a-judge의 주의점, 벤치마크 평가의 caveat 3가지를 쓰라.

**모범답안**
1. 비교 [p.33-35]
   - Chameleon: 이미지를 VQ 이산 토큰으로 바꿔 하나의 AR transformer로 텍스트와 이미지 토큰을 next-token prediction. **Early fusion**(LLM에 들어가기 전부터 섞음). 한계: VQ가 디테일을 잃고(detail loss) 대규모 학습이 불안정하다(논문이 안정화 레시피를 여럿 제시).
   - Transfusion: 하나의 transformer, **두 손실** - 텍스트는 next-token prediction, 이미지는 연속 latent에 대한 diffusion(flow matching도 가능). VQ 없이 연속 latent를 써서 VQ 손실 문제를 피한다는 해석은 (일).
   - Janus: 이해 인코더(SigLIP)와 생성 토크나이저(VQ)를 **분리**하고 transformer는 하나를 공유(decoupled encoders, one shared transformer). 이유는 (일): 이해는 의미 정보, 생성은 세부 복원 정보가 필요해 요구가 상충한다.
   - BAGEL: Mixture-of-Transformers(이해 expert + 생성 expert를 self-attention으로 엮음), interleaved web and video data로 학습, emergent editing and world navigation(교수는 world navigation을 설명하지 않았음).
2. Transfusion attention: 텍스트는 앞 토큰이 뒤 토큰을 못 보게 causal mask. 이미지 내부는 패치끼리 앞뒤를 모두 보는 bidirectional(고양이 귀가 귀임을 아는 것은 같은 이미지의 다른 부분을 볼 수 있기 때문).
3. VLM의 용도 [p.5-7]: Condition encoder(생성기의 조건 feature), Data engine(비디오를 VLM에 넣어 re-captioning), Evaluator(VLM-as-a-judge). 주의: judge 프롬프트와 점수 척도(1-5 대 1-10)에 따라 점수가 달라지므로 논문이 어떤 프롬프트/척도를 썼는지 확인해야 한다.
4. 평가 [p.36]: MMMU, Video-MME, POPE. Caveat 3가지: benchmark contamination, LLM-as-judge bias, text-only shortcuts(이미지 없이 풀리는 문제는 언어 prior를 재는 것, (일)).
5. 표에서 슬라이드/강의에 근거가 없는 칸("-")은 쓰지 말 것.

**채점 포인트**
- 4모델의 핵심 구분(VQ/early fusion, 두 손실, 인코더 분리, MoT) (6점)
- Chameleon 한계 2개, Transfusion attention 이유 (4점)
- VLM의 3가지 용도 (2점)
- judge 주의점과 caveat 3가지 (3점)

---

## 교차 주제 문제 10선

범례: (일) = 강의에 없는 일반 지식/필자 계산. 표기 없는 내용은 해당 챕터 근거. 각 문항 배점은 20점 만점 기준(총 200점, 시험에서는 비율로 환산). 수치 예시 중 "가상"은 설명용 값이다.

---

### 문제 1. Flow matching은 비디오 생성과 오디오-비디오 생성의 공통 백본이다

**질문**: Flow matching의 학습식과 샘플링 방식을 쓰고, 이것이 (a) 비디오 생성 모델(03장)의 DiT 출력, (b) Syncphony의 Audio Sync Guidance, (c) JAM-Flow의 inpainting loss(09장), (d) Transfusion의 이미지 손실(10장)에서 각각 어떤 역할을 하는지 비교하여 서술하라. 왜 "속도(velocity) 회귀"라는 하나의 형식이 이렇게 다양한 모델에 재사용될 수 있는지 설명하라.

**배점**: 20점

**모범답안**:
1. 학습: 소스 X_0 ~ p, 타겟 X_1 ~ q에서 임의 짝을 뽑아 X_t=(1-t)X_0+tX_1로 보간하면 정답 속도는 X_1-X_0이고, 손실은 E||u_t^θ(X_t)-(X_1-X_0)||^2 하나의 MSE다 (02장). 학습에 ODE 시뮬레이션이 필요 없다(simulation-free).
2. 생성: 학습된 속도를 따라 ODE dX/dt=u^θ(X,t)를 적분한다(Euler, Midpoint 등). 경로가 직선에 가까울수록 적은 스텝으로 충분하다.
3. 이것이 성립하는 이유: 조건부 속도 u_t(x|x_1)의 조건부 기대가 marginal 속도이고, L_FM과 L_CFM의 그래디언트가 같기 때문이다. 즉 계산 가능한 손실로 계산 불가능한 marginal 흐름을 학습한다.
4. (a) 비디오(03장): noisy latent를 patchify하여 N개 블록을 통과시킨 뒤 unpatchify하면 그것이 곧 velocity다. 5초·720p에서 토큰이 약 10^5개(111,600, 일 계산)이므로 매 ODE 스텝이 한 번의 거대한 full 3D attention이다. 스텝 수가 곧 비용이며, 직선 경로일수록 스텝을 줄일 수 있다.
5. (b) Syncphony(09장): 가이던스가 속도 공간의 선형결합이다. v~=(1+w)v_full - w v_off-sync = v_full + w(v_full - v_off). 오디오 cross-attention 레이어를 건너뛴 모델을 "off-sync" 기준으로 삼아 오디오 기여 방향을 w배 증폭한다. 가이던스가 속도의 덧셈·뺄셈으로 쓰이는 것은 02장 CFG식 ũ=(1-w)u+w u(·|y)와 같은 계열이다.
6. (c) JAM-Flow(09장): 오디오(mel)와 모션(keypoint) 각각에 속도 회귀 손실 L=L_audio+L_motion을 걸되, 마스크된 위치에만 건다. 보이는 부분은 조건, 가려진 부분은 생성 대상이므로 오디오만/모션만/텍스트만 입력해도 한 모델이 처리한다.
7. (d) Transfusion(10장): 텍스트는 next-token prediction, 이미지는 연속 latent의 diffusion(강의에서 flow matching도 가능하다고 언급)이라는 두 손실을 한 transformer에 둔다.
8. 재사용 가능한 이유: 목표가 "각 점에서의 방향 벡터" 회귀이므로 (i) 출력이 연속 텐서이기만 하면 모달리티(비디오 latent, mel, keypoint, 이미지 latent)를 가리지 않고, (ii) 조건은 입력 토큰이나 가이던스로 자유롭게 붙일 수 있고, (iii) 소스 분포가 가우시안일 필요가 없어(02장 사람->고양이 예) 구조가 유연하다. (일) 가우시안 경로를 쓰면 DDPM 계열과도 연결되지만 이 동치는 강의에서 다루지 않았다.
9. 요약: flow matching은 "어떤 연속 모달리티든 같은 손실과 같은 샘플러로 다룬다"는 점에서 공통 백본이다.

**채점 포인트**:
- 정답 속도 X_1-X_0, MSE 손실, ODE 적분 샘플링을 정확히 서술 (5점)
- (a)-(d) 중 3개 이상에서 구체적 역할 서술 (8점)
- 가이던스 식 또는 마스크 inpainting 중 하나를 수식/예로 설명 (4점)
- "왜 재사용 가능한가"에 대한 논리(연속 출력, 조건 자유도) (3점)

**관련 챕터**: 02_flowmatching, 03_video_models, 09_audio_video, 10_vlm (5_world_models의 forcing 부분에서 flow matching 학습 샘플로 재등장)

---

### 문제 2. Exposure bias와 월드 모델 롤아웃의 오차 누적은 같은 문제인가

**질문**: (a) 05장의 "학습 조건 != 샘플링 조건", 07장의 exposure bias, 06장 World Models의 dreaming에서의 compounding error와 cheating을 하나의 틀로 설명하라. (b) Teacher Forcing, Diffusion Forcing, Self Forcing이 이 문제를 어떻게 다르게 다루는지 조건 프레임의 출처 관점에서 비교하라. (c) 06장의 온도 τ는 어떤 의미에서 07장의 해법과 다른 종류의 처방인지 논하라.

**배점**: 20점

**모범답안**:
1. 공통 구조: 모델이 학습 때는 "정답(실제 데이터) 과거"를 조건으로 다음을 예측하는데, 생성(롤아웃) 때는 "자기 출력"을 조건으로 쓴다. 자기 출력은 데이터 분포에서 조금 벗어나 있고, 모델은 그런 입력을 본 적이 없다(교수: "생성된 비디오를 컨디션으로 해본 적이 없다"). 편차가 다음 입력에 섞여 누적된다.
2. 수치 직관: 프레임당 상대 오차 5%가 복리로 쌓인다고 가정(가상)하면 H 스텝 뒤 계수는 1.05^H다. H=10이면 1.63, H=20이면 2.65 (06장). 07장 표에서는 TF 학습의 조건 오차가 0%인데 추론 20프레임에서는 약 150%가 된다. 학습이 0% 영역만 보므로 추론의 큰 오차는 분포 밖 입력이고, 그래서 선형이 아닌 가속적 붕괴가 된다. 07장의 서핑 수달 예시(120초에 걸친 열화)가 이 현상이다.
3. 06장의 M(MDN-RNN)은 이전 예측 z를 다시 입력으로 쓰므로 같은 AR 구조의 오차 누적을 가진다. 여기에 컨트롤러가 모델의 빈틈을 최적화하면 cheating이 발생한다. 즉 컨트롤러는 모델 보상을 최대화하므로 모델이 틀리는 영역(쉬운 꿈)을 착취한다. 이는 오차 누적에 "최적화 압력"이 더해진 형태다.
4. TF: 조건 = 데이터 GT(clean), 학습은 한 프레임씩이라 비효율적이다. DF: 조건 = GT + 프레임별 독립 노이즈, 병렬 학습이 가능하나 여전히 GT 기반이다. 둘 다 프레임별 denoising loss이므로 exposure bias가 남는다(07장 4.5절). SF: 조건 = 모델 자신의 생성물, self-rollout 후 전체 비디오에 holistic distribution matching loss를 건다. 따라서 학습 중 조건 오차 분포가 추론 중 분포와 같아진다. 또한 학습에서도 KV cache를 써서 마스크가 필요 없다.
5. 06장 τ는 해법 계통이 다르다. SF는 학습-추론 불일치를 "없애는" 방법(분포 정렬)이고, τ는 모델의 불확실성을 키워 컨트롤러가 쉬운 꿈에 안주하지 못하게 하는 "정책 강건화" 방법이다. 예: 로짓 [2,1,0]에서 τ=0.5, 1, 2일 때 "크게 휨" 확률이 1.6%, 9.0%, 18.6% (06장 계산). 다만 τ를 너무 높이면 학습이 어려워지는 trade-off가 있다(06장 (일)).
6. 결론: 같은 뿌리(분포 불일치 + 자기회귀 오차 전파)이지만, 영상 월드 모델은 "분포 정렬"로, RL용 월드 모델은 "불확실성을 통한 강건화"로 대응했다.

**채점 포인트**:
- 학습/샘플링 조건 불일치를 공통 원인으로 명시 (4점)
- 복리 누적 수치 또는 07장 표 예시 (3점)
- TF/DF/SF의 조건 프레임 출처 비교(GT, GT+noise, self) (6점)
- cheating과 τ의 역할, 처방의 성격 차이 (5점)
- 가상 수치임을 구분 (2점)

**관련 챕터**: 05_world_models, 06_world_models_RL, 07_forcing

---

### 문제 3. 비디오 모델을 정책으로 쓰는 것과 월드 모델로 쓰는 것

**질문**: UniPi(08장)는 비디오 모델을 정책으로, World Models(06장)의 V+M+C와 PhysWorld(08장)는 비디오/월드 모델을 환경으로 사용한다. 세 접근에서 (a) 상태·보상·동역학 세 요소가 각각 어디에서 오는지 표로 비교하고, (b) 오차가 어떻게 교정/누적되는지, (c) 병목이 무엇인지 논하라. 어떤 상황에서 어느 쪽이 유리한지 근거와 함께 주장하라.

**배점**: 20점

**모범답안**:
1. 고전 MDP: 환경마다 상태 인터페이스, 보상 함수 설계, 에이전트/환경별 동역학 모델이 필요하다 (08장). 조합적으로 모델 수가 폭증한다.
2. UniPi: 상태 = 비디오(어느 환경이든 카메라로 찍힘), 목표 = 텍스트, 전이 = 비디오 모델이 학습한 시간적 일관성이므로 보상 함수가 필요 없다. 파이프라인은 첫 프레임 조건 -> 계층적 temporal super-resolution -> inverse dynamics로 프레임쌍에서 액션 복원 -> 실행 후 새 관측으로 재생성(폐루프)이다. 병목은 inverse dynamics가 GT 액션-영상 쌍을 필요로 하고 태스크별로 학습해야 한다는 점이다.
3. World Models(06장): V(VAE, 4,348,547 파라미터)가 관측을 z로 압축, M(MDN-RNN, 422,368)이 다음 z를 예측, C(선형 1층, 867)가 정책이다. 보상은 환경에서 온다. M은 환경의 대리자가 되어 dreaming으로 렌더링 없이 학습한다. 병목은 모델 오차와 cheating이며 온도 τ로 완화한다.
4. PhysWorld(08장): 비디오 모델이 물체 움직임을 "제안"하고, 비디오에서 재구성한 시뮬레이터가 물리 피드백을 준다. 보상 = 시뮬 물체와 비디오 속 물체 궤적의 일치(tracking, 지수 감쇠) + grasp 벌점이라 태스크 무관하게 단순하다. 병목은 비디오 생성기 품질(usable 비율: Veo3 70%, Tesseract 36%, CogVideoX 1.5-5B 4%, Cosmos-2B 2%)과 질량 추정 같은 휴리스틱이다.
5. 오차: UniPi는 개방루프로 N스텝을 한 번에 계획하면 성공확률이 p^N이다(예: 0.95^20 약 36%, 일 계산). 그래서 H스텝마다 실제 관측으로 재생성(폐루프)해 교정한다. 06장은 꿈이 길수록 모델 오차가 커지므로 실제 환경으로 재검증한다는 구도이고, PhysWorld는 시뮬레이터가 비디오의 비물리성을 제약한다.
6. 구조적 차이: UniPi는 "정책 = 생성+역동역학"이라 추론 때마다 비디오를 생성하고, 06장/PhysWorld는 "모델에서 학습한 뒤 가벼운 정책을 배포"한다. 06장 C는 전체 파라미터의 약 0.018%로 아주 작다.
7. 주장 예: 새 태스크를 빠르게 쓰고 텍스트로 지시해야 하면 UniPi가, 안전·비용 때문에 실제 시도가 어렵고 가벼운 정책을 배포해야 하면 월드 모델/PhysWorld 방식이 유리하다. UniPi는 Novel Place에서 60.1%로 최고 baseline 13.2% 대비 약 4.6배(08장 표). 단 교수는 "비디오와 실제 수행의 불일치는 현재 괜찮지 않고 풀어야 할 문제"라고 평했다.

**채점 포인트**:
- 상태/보상/동역학 출처 비교를 세 접근에 정확히 배치 (6점)
- UniPi의 inverse dynamics와 폐루프, PhysWorld의 tracking reward (5점)
- 오차 교정 방식 비교 (4점)
- 병목 및 유리한 상황에 대한 근거 있는 주장 (5점)

**관련 챕터**: 06_world_models_RL, 08_physical_ai, 05_world_models

---

### 문제 4. CLIP 이해 모델에서 생성까지: 이해와 생성의 통합

**질문**: CLIP/SigLIP, LLaVA류 VLM, 그리고 Chameleon, Transfusion, Janus, BAGEL, Cosmos 3을 "이미지 표현을 무엇으로 하고 어떤 손실로 학습하는가" 축으로 정리하라. 이해용 표현과 생성용 표현이 왜 충돌하며, 각 모델이 이를 어떻게 풀었는지 설명하라.

**배점**: 20점

**모범답안**:
1. CLIP: 대칭 InfoNCE로 이미지/텍스트를 한 공간에 정렬한다. L=1/2(CE_{i->t}+CE_{t->i}). 한계는 이미지당 전역 벡터 하나, counting/공간관계/grounding에 약함, 텍스트 인코더가 bag-of-words처럼 동작한다는 점이다(10장). 전역 매칭만 맞히면 손실이 줄어드는 shortcut이 원인이다(일).
2. SigLIP: softmax(배치 정규화)를 쌍별 sigmoid로 교체해 z_ij=±1의 이진 분류로 만들었다. 최근 VLM의 기본 vision encoder다.
3. VLM(이해 전용): Vision encoder -> Connector -> LLM. 이미지는 입력 토큰일 뿐이며 출력은 언어다. 연결 방식은 Flamingo(64 토큰, gated xattn), BLIP-2(32 토큰), LLaVA-1.5(576 토큰 MLP), Qwen2-VL(동적)이다.
4. 생성으로 확장(10장 5절): Chameleon = VQ 이산 토큰 + 하나의 AR transformer + early fusion. 비용은 VQ의 디테일 손실과 대규모 학습 불안정이다. Transfusion = 연속 latent, 텍스트는 next-token + 이미지는 diffusion(또는 flow matching), 텍스트는 causal, 이미지 내부는 bidirectional attention. Janus = 이해는 SigLIP, 생성은 VQ로 인코더를 분리하고 transformer는 공유. BAGEL = 이해/생성 expert를 둔 Mixture-of-Transformers, interleaved web+video 데이터로 emergent editing/world navigation.
5. 충돌의 원인: 이해는 의미(semantic) 정보, 생성은 픽셀 복원에 필요한 세부 정보가 중요하다(Janus 분리 이유는 강의 근거가 아닌 (일) 해석). 이산화(VQ)는 세부를 잃고, 연속 latent는 AR 토큰 예측과 손실이 달라 두 손실이 필요하다.
6. Cosmos 3(05장): Reasoner(VLM, AR causal attention)와 Generator(diffusion, 비디오/오디오/액션을 full attention)를 K,V 공유 attention으로 묶고 Generator를 Reasoner로 초기화한다. 입출력 모달리티가 언어/이미지/비디오/오디오/액션 5개이며 하나의 네트워크가 VLM, 이미지 생성, 오디오-비디오 생성, 정책/월드-액션, 순/역동역학 모델을 구현한다. 이해에는 AR+causal, 연속 신호 생성에는 diffusion/flow라는 이 분업은 05장의 (일) 해석이다.
7. 04장 GenCeption의 토론도 같은 방향이다: RGB 출력만으로는 범용 인터페이스가 부족하므로 reasoning(텍스트)+generation(RGB)을 모두 가진 모델(Cosmos 3)이 대안이라는 발표자 의견.
8. 결론: 통합의 핵심 설계 변수는 (i) 이산/연속 표현, (ii) 한 손실/두 손실, (iii) 인코더 공유 여부, (iv) attention 마스크(텍스트 causal, 이미지 bidirectional)다.

**채점 포인트**:
- CLIP/SigLIP 손실과 한계 (4점)
- 4개 통합 모델의 표현·손실 비교 (8점)
- 충돌 원인과 각 모델의 해법 논리 (4점)
- Cosmos 3 또는 GenCeption 연결 (4점)

**관련 챕터**: 10_vlm, 05_world_models, 04_genception, 02_flowmatching

---

### 문제 5. 비디오, 오디오, VLM의 토큰·연산 예산

**질문**: 비디오 생성(03장), 월드 모델(05, 07장), 오디오-비디오(09장), 비디오 VLM(10장)에서 "토큰 예산"이 핵심 제약인 이유를 attention 비용 관점에서 설명하고, 각 분야가 토큰 수(또는 연산)를 줄이기 위해 쓰는 기법을 비교하라. 구체적 수치를 들어 계산하라.

**배점**: 20점

**모범답안**:
1. 공통 원리: 총 토큰 N = (프레임당 토큰) x (프레임 수), full self-attention 비용 ~ N^2. 프레임을 8배로 늘리면 비용이 64배다.
2. 비디오 생성(03장): 5초 24fps 720p에서 3D VAE(공간 8x, 시간 4x, 16채널)를 쓰면 latent 프레임이 1+(121-1)/4=31개, 값 개수 압축비 약 46.8배다. patchify 2x2 후 프레임당 3,600 토큰으로 총 111,600 토큰(일 계산, 슬라이드의 N≈10^5와 일치). per-frame 2D VAE였다면 435,600 토큰이고 attention 비용은 (121/31)^2 약 15.2배. 즉 시간 압축은 비용에 제곱으로 작용한다. 또한 flow matching 스텝 수가 곧 모델 호출 횟수이므로 총 비용 = 스텝 수 x N^2이다.
3. 월드 모델(05, 07장): 16 fps이면 프레임당 예산이 62.5 ms(일 계산)다. 600프레임 전체를 보면 비용이 600^2인데, 윈도우를 L로 제한하면 길이에 선형이 된다. 07장의 Rolling KV cache는 복잡도를 sliding window 양방향 O(T L^2) -> KV 재계산 O(L^2+TL) -> Rolling O(TL)로 줄이고(T = denoising step), Self Forcing(chunk 3, 4-step)은 17 FPS, 지연 0.69초로 Wan2.1(0.78 FPS, 103초)의 약 150배 낮은 지연을 보인다. TF/DF의 bidirectional 구조는 KV cache를 쓸 수 없다.
4. 오디오-비디오(09장): 100초를 한 번에 생성하면 메모리가 크므로 5초 정도씩 autoregressive로 이어 붙인다. 비디오 25 fps(0.04초/프레임)에 오디오를 같은 구간으로 자르고 RoPE를 공유한다. JAM-Flow는 비디오 대신 입 keypoint 4/21개 + mel을 모델링해 시퀀스를 줄인다(3D 좌표 가정 시 프레임당 12차원, (일) 수치). Syncphony는 사전학습 DiT의 앞 레이어를 freeze하고 후반만 학습해 학습 비용을 줄인다.
5. 비디오 VLM(10장): 576 x 64 프레임 = 36,864 토큰, 1시간 @1fps에서 576/프레임이면 2,073,600 토큰(불가능). 줄이는 축은 (a) 프레임 수: uniform 8-32프레임, keyframe, dynamic FPS, (b) 프레임당 토큰: 2x2 pooling(144), Resampler(64), LLaMA-VID(프레임당 2토큰이면 128로 288배 감소), token merging, (c) 긴 비디오: memory bank/streaming, 클립 검색(RAG 방식). 이미지 측 해상도도 336px(576토큰)는 224px(256토큰) 대비 토큰 2.25배, attention 약 5배다.
6. 비교: 생성 쪽은 "잠재 공간 압축 + 윈도우/캐시", 이해 쪽은 "토큰 압축 + 프레임 선택", 오디오 쪽은 "저차원 표현 + 구간 분할"로 같은 N^2 제약을 다르게 피한다. 정보 손실의 대가도 다르다: query 기반 압축은 OCR/세밀 grounding 정보를 영구히 잃을 수 있다(일).

**채점 포인트**:
- N^2 attention과 N=프레임당 x 프레임 수 원리 (4점)
- 03장 토큰 수 계산(31 latent 프레임, 약 111,600 등) (4점)
- 07장 윈도우/캐시 복잡도 또는 FPS/지연 수치 (4점)
- 10장 토큰 예산 표(36,864, 128 등)와 압축 기법 분류 (5점)
- 오디오-비디오의 예산 절감 방식 (3점)

**관련 챕터**: 03_video_models, 05_world_models, 07_forcing, 09_audio_video, 10_vlm

---

### 문제 6. 비디오 모델의 zero-shot 추론과 피지컬 AI

**질문**: Veo 3의 zero-shot 능력과 Chain-of-Frames(04장)가 08장의 UniPi, PhysWorld가 비디오 모델을 정책 도구로 쓰는 것의 근거가 될 수 있는지 논하라. 04장의 한계(프레임 선택, 정확한 수치 출력 불가, 전문가 모델 대체 불가)가 피지컬 AI에서 어떻게 나타나는지 연결하고, 각 방법이 이를 어떻게 보완하는지 서술하라.

**배점**: 20점

**모범답안**:
1. 04장 주장: 비디오 생성 모델은 단순 픽셀 생성기가 아니라 world를 학습한 범용 vision learner다. Frozen Veo 3에 첫 프레임+텍스트 프롬프트만 주어 perception(edge 0.92, instance segmentation 0.33의 성공률, 12회 반복 기준), modeling(강체/연성 동역학 prior), manipulation, reasoning(maze, symmetry 등)을 수행한다.
2. CoF: LLM의 CoT가 중간 단계를 텍스트 토큰으로 쓰듯, 비디오 모델은 프레임을 순차 생성하며 시공간 추론을 한다. 단, 04장 정직한 해석: 정사각 grid 미로에서는 Nano Banana(이미지 모델)가 Veo 3와 비슷하거나 더 높은 구간이 있고, Veo 3가 확실히 앞서는 곳은 irregular 미로(Veo 3 약 75% vs 이미지 모델 거의 0, 그래프 눈금 근사)다. 따라서 "image model보다 항상 좋다"고 일반화하면 안 된다.
3. 피지컬 AI와 연결: UniPi는 생성한 미래 프레임 시퀀스를 "계획"으로 쓴다(CoF와 같은 발상: 중간 프레임이 곧 추론/계획). 비디오 모델 사전학습이 도움이 되고(Scratch는 물체가 흐려지고 Pretrained는 보존), 새 목표 조합에 일반화한다(combinatorial generalization). 이는 zero-shot 능력이 로봇 계획의 prior가 된다는 증거다.
4. 한계의 대응: (a) "어느 프레임이 답인가"는 UniPi에서 coarse-to-fine temporal super-resolution과 inverse dynamics가 프레임쌍을 액션으로 바꾸고, GenCeption은 단일 forward pass 출력으로 고정한다. (b) "정확한 좌표/수치 출력 불가"는 UniPi에서 inverse dynamics 회귀 모델이, PhysWorld에서는 depth 추정->4D point cloud->mesh->시뮬레이터가 수치 표현을 대신한다. (c) "전문가 모델을 대체 못함"은 PhysWorld의 usable 비율(Veo3 70% vs Cosmos-2B 2%)로 나타난다. 비디오 생성기가 충분히 좋아야 한다는 조건이다.
5. 피지컬 AI 고유의 추가 한계: 생성 비디오는 물리적으로 틀릴 수 있다(05장 쿠션 예시, Minecraft 장기 일관성). PhysWorld는 VLM으로 질량을 추정해 할당하고 중력 정렬, 충돌 최적화를 하며 "비디오는 움직임을 제안, 시뮬레이터는 물리 피드백" 구조로 보정한다. 교수는 논문의 "zero-shot" 표현에 약간의 유보를 보였고(전사 오인식 소지, 추정), 비디오와 실제 수행의 불일치는 미해결 문제라고 했다.
6. 비용 측면: 04장 토론은 SAM 약 1.1B 대비 Wan2.1 14B로 약 13배, 비디오 한 번 생성에 분 단위가 걸릴 수 있다(발표자 발언, 확인 불가)고 지적했다. 로봇 제어에는 실시간성이 필요하므로(05장 16 fps 요건) 이는 UniPi 계열의 실질적 병목이다.
7. 결론: zero-shot reasoning은 "가능성의 증거"이고, 피지컬 AI는 이를 inverse dynamics/시뮬레이터/RL로 "신뢰 가능한 제어"로 변환하는 단계다.

**채점 포인트**:
- 04장 zero-shot 능력과 CoF 개념, 수치 (5점)
- 이미지 모델과의 비교에 대한 정직한 해석 (3점)
- 한계 3가지가 피지컬 AI에서 나타나는 방식과 보완 (7점)
- 비용/물리적 타당성/불일치 문제 (3점)
- 결론의 논리성 (2점)

**관련 챕터**: 04_genception, 08_physical_ai, 05_world_models

---

### 문제 7. 조건 주입 방식의 계보: cross-attention에서 in-context(joint attention)까지

**질문**: 비디오 생성(03장), Syncphony와 JAM-Flow(09장), VLM 커넥터(10장), Cosmos 3(05장)에서 조건(텍스트, 오디오, 이미지, 액션)을 주입하는 방식을 cross-attention과 in-context(토큰 연결)로 분류하고, 각각 어떤 상황에 어느 쪽이 적합한지 정보 흐름의 방향과 비용 관점에서 논하라.

**배점**: 20점

**모범답안**:
1. 03장 정의: cross-attention은 별도 레이어에서 video token(Q)이 text token(K,V)을 본다. modality마다 고정 슬롯을 설계 때 정해야 한다(Wan 2.1). in-context는 하나의 sequence에 text, image, video, action 토큰을 이어 붙이고 self-attention한다. 설계에 없던 modality도 토큰을 덧붙이는 것만으로 추가할 수 있다(HunyuanVideo, MMDiT, Cosmos 3). 교수는 "어느 쪽이 낫다고 정착되지 않았다"고 했다.
2. 비용 계산(03장, 가정 텍스트 512토큰): 영상 111,600 토큰에서 cross-attention은 111,600 x 512 약 5.7x10^7 쌍으로 full self-attention(약 1.25x10^10)의 0.46%, in-context는 시퀀스 112,112 토큰에서 약 0.93%만 증가한다. 텍스트가 영상에 비해 매우 짧으면 비용 차이는 작고, 선택 기준은 유연성이다.
3. 정보 흐름 방향: cross-attention은 Q=생성, K/V=조건으로 한 방향이다. joint attention은 시퀀스를 합쳐 양방향이다(09장). Syncphony는 오디오가 입력일 뿐이라 cross-attention(오디오는 후반 레이어에만, 텍스트는 모든 레이어)이 적합하다. JAM-Flow는 오디오와 모션이 모두 생성 대상이므로 MM-DiT식 joint self-attention이 자연스럽다. 단 모든 레이어를 섞지 않고 절반만 joint(selective fusion)로 하여 모달리티 고유 강점을 보존한다(슬라이드 문구). 이후 asymmetric mask로 모션은 로컬, 오디오는 글로벌 컨텍스트를 갖게 한다.
4. VLM 커넥터(10장): Flamingo는 gated cross-attention을 LLM 블록 사이에 삽입하므로 엄밀히는 LLM을 조금 고친 것이고, BLIP-2는 LLM을 그대로 두고 32개 query의 출력을 soft prompt로 붙인다. LLaVA는 이미지 토큰을 텍스트 토큰처럼 입력 시퀀스에 넣는 in-context 방식이다(576토큰, 2-stage: projector만 -> projector+LLM). 즉 비전 분야에서도 cross-attention에서 입력 토큰화로 중심이 이동했다.
5. Cosmos 3(05장): Generator의 attention이 Attn(Q_DM, [K_AR;K_DM], [V_AR;V_DM])으로 AR(Reasoner) 쪽 K,V와 자기 K,V를 모두 쓰는 joint 형태이고 Reasoner에서 초기화된다.
6. 선택 기준 정리: (i) 조건이 항상 입력이고 modality가 고정이면 cross-attention(단순, 사전학습 가중치 보존), (ii) modality 추가가 잦거나 양방향 상호작용이 필요하면 in-context/joint, (iii) 사전학습 LLM을 보존해야 하면 BLIP-2식 connector로 시각 토큰만 입력에 붙인다.
7. (일) in-context의 단점은 조건 토큰이 늘수록 시퀀스가 길어지는 점이다(10장 해상도 타일링에서 5x576=2,880 토큰이 되는 것과 같은 문제).

**채점 포인트**:
- 두 방식의 정의와 장단점(슬롯 고정 vs 토큰 추가) (5점)
- 03장 비용 수치 (3점)
- Syncphony(cross) vs JAM-Flow(joint) 선택 이유 (5점)
- VLM 커넥터와 Cosmos 3 사례 (5점)
- 적합 조건 정리 (2점)

**관련 챕터**: 03_video_models, 09_audio_video, 10_vlm, 05_world_models

---

### 문제 8. 시간·위치 정보를 어떻게 줄 것인가: RoPE, 마스크, causal 구조

**질문**: 3D RoPE(비디오 생성), 시간 정렬 RoPE와 asymmetric mask(09장), M-RoPE와 Qwen2.5-VL의 절대 시간 정렬(10장), causal attention(05, 07장)을 "시간 구조를 모델에 주입하는 장치"라는 관점에서 하나로 비교하라. 각각 해결하는 문제와 그 강제 강도(soft/hard)를 설명하라.

**배점**: 20점

**모범답안**:
1. 공통 문제: Transformer는 순서를 모르므로 시간(및 공간) 정보를 별도로 줘야 하고, 멀티모달에서는 서로 다른 모달리티의 시간 해상도를 맞춰야 한다.
2. RoPE 일반(09장): 위치에 따라 feature를 회전시킨다(교수 비유: 10도, 20도, 30도). q.k 점수는 절대 위치가 아니라 위치 차의 함수다(일). 2차원 토이: 회전각 θ=10도일 때 위치 차 0이면 cos0=1.000, 차 1이면 0.985, 차 5이면 0.643, 차 9이면 0(직교)(일 계산).
3. 오디오-비디오(Syncphony): 25fps에서 0.04초 단위로 비디오 프레임 위치 0,1,2,3을 주고, 같은 시간 구간의 오디오 chunk에 같은 위치 0,1,2,3을 준다. 같은 시간이면 같은 회전각이므로 Q와 K의 유사도가 최대가 되어 해당 오디오 Value를 가장 많이 가져온다. RoPE 없이는 시간 동기가 무너진다(슬라이드). 시간 해상도 차(영상 25fps vs 오디오 44.1kHz)는 data loader가 비디오 시간에 맞춰 오디오를 자르고 projection 층이 공간을 맞춘다. 강제 강도는 soft(유사도 최대화).
4. JAM-Flow: 모션과 오디오의 토큰 수가 달라 시간 위치를 정규화한 Aligned RoPE를 쓰고(수식은 슬라이드에 없어 개념만 확정, 정규화 산수는 (일)), 여기에 asymmetric mask를 더한다. mask는 허용 영역 밖의 attention 계산 자체를 하지 않으므로 RoPE보다 hard하다. 모션은 로컬, 오디오는 텍스트와의 대응 위치가 불명확하므로 글로벌 컨텍스트를 유지한다. 토이: 모션 토큰 i=3은 같은 모션 {2,3,4}+대응 오디오 {2,3,4}=6개를 보고 오디오 j=3은 오디오 8개 전체+대응 모션 3개=11개를 본다(일, full이면 16개).
5. 비디오 VLM(10장): 격자를 일렬로 펴서 1D RoPE를 쓰면 16x16 프레임에서 같은 위치의 다음 프레임이 +256 떨어져 시공간 관계와 번호 거리가 비대칭이다. M-RoPE는 t, h, w에 별도 ID를 주어 다음 프레임은 t만 +1이다. Qwen2.5-VL은 temporal ID를 프레임 인덱스가 아닌 절대 시간에 정렬해 dynamic FPS에서도 "7초에 넘어진다" 같은 second-level event localization을 가능케 한다. 교수도 "비디오 생성의 3D RoPE, 오디오-비디오의 RoPE와 다 연결된다"고 했다.
6. 시간 방향 제약: causal attention은 RoPE와 다른 종류의 장치로, 위치 정보를 주는 것이 아니라 어디를 볼 수 있는지를 제한한다. 05장 예: 5프레임에서 full은 25쌍, causal은 15쌍(N(N+1)/2)이다. 사용자의 미래 액션이 아직 없으므로 causal이 필수이고, 인터랙티비티 3요건(causal, 약 16fps, 한정 context 내 무한 길이)을 만족하려면 causal+AR이 필요하다. 10장 Transfusion에서도 텍스트는 causal, 이미지 내부는 bidirectional로 구분한다.
7. 종합: 시간 정보를 (i) 위치 인코딩으로 주는 soft 방식(RoPE, M-RoPE), (ii) 접근 가능 범위로 제한하는 hard 방식(mask, causal)으로 분류할 수 있다.

**채점 포인트**:
- RoPE 원리와 "같은 시간=같은 위치" 논리 (5점)
- JAM-Flow의 Aligned RoPE+asymmetric mask와 soft/hard 비교 (5점)
- M-RoPE의 문제 설정(+256 거리)과 절대 시간 정렬의 목적 (5점)
- causal attention의 역할 및 위치 인코딩과의 구분 (5점)

**관련 챕터**: 03_video_models, 05_world_models, 07_forcing, 09_audio_video, 10_vlm

---

### 문제 9. 화질-스트리밍 trade-off: 양방향 DiT와 자기회귀 생성, 그리고 LLM식 구조

**질문**: 비디오 생성에서 DiT(양방향, 통 생성)와 AR(causal)의 장단점을 비교하고, 왜 AR을 처음부터 학습하지 않고 DiT를 사전학습한 뒤 forcing으로 AR 능력을 주입하는지 설명하라. 이 trade-off가 Cosmos 3(05장)과 Transfusion(10장)의 attention 설계에서는 어떻게 나타나는지 연결하라.

**배점**: 20점

**모범답안**:
1. DiT는 visual fidelity가 좋지만 streaming이 나쁘고, AR은 반대다(07장). 5초 비디오 생성에 5초 걸리면 DiT는 첫 화면까지 기다려야 하고, AR은 프레임을 만들어 바로 보낸다. AR은 시간 매체의 인과 구조와 정렬된다. 교수는 화질 차이를 "머릿속 전체 그림을 두고 한 번에 그리기 vs 순간순간 결정하며 그리기"로 비유했다(추측이라 전제).
2. 월드 모델의 3요건(05장): causal, real-time(약 16 fps), 한정된 context 안에서 무한 길이다. 양방향 full attention은 세 요건을 모두 위반한다. 그러나 causal이 필요조건이지만 충분조건은 아니다. 학습-샘플링 불일치(exposure bias)를 forcing으로 풀어야 한다.
3. 왜 사전학습 후 주입하나: 교수는 "처음부터 AR로 학습하면 화질이 좋지 않다"고 했다(07장). 그래서 DiT 방식으로 통 생성을 먼저 학습한 뒤 self-rollout으로 AR 능력을 주입하는 post-training이다. Self Forcing은 Wan2.1 T2V 백본, 4-step denoising, chunk size 3, DMD로 약 1.5시간(64 H100)에 수렴한다.
4. 결과(VBench, 07장): Wan2.1(통 생성) 0.78 FPS/지연 103초/총점 84.26, CausVid 17.0 FPS/0.69초/81.20, Self Forcing chunk-wise 17.0 FPS/0.69초/84.31, frame-wise 8.9 FPS/0.45초/84.26. 즉 화질을 거의 유지하면서 지연을 약 150배 낮췄다(103/0.69 약 149). chunk-wise가 throughput은 약 1.9배 높고 지연은 더 길다. Ablation에서 SF+DMD가 가장 좋고 DF+DMD 80.56, TF+DMD 78.12(frame-wise)로 낮다.
5. 양방향의 이점을 어디서 쓰고 어디서 버리는가: Transfusion은 텍스트에 causal attention, 이미지 내부에는 bidirectional을 적용한다. 교수 예: 고양이 귀가 귀임을 알려면 같은 이미지의 다른 부분을 볼 수 있어야 한다. 이는 "프레임 내부 양방향(화질), 프레임 간 causal(스트리밍)"이라는 07장 chunk-wise AR(3프레임 청크 내 양방향)과 같은 정신이다.
6. Cosmos 3: Reasoner는 causal self-attention으로 언어를 출력하고(AR), Generator는 full attention으로 비디오/오디오/액션을 denoise하며 Reasoner K,V를 참조한다. 이해/인과적 텍스트 출력은 causal, 연속 신호의 품질은 양방향이라는 분업이다(05장 (일) 해석).
7. 정리: 하나의 구조로 두 요구를 만족하기 어려우므로 모델은 (i) 사전학습+post-training(07장), (ii) 모달리티별 attention 차등(Transfusion), (iii) 두 시퀀스를 K,V 공유로 결합(Cosmos 3) 중 하나로 trade-off를 해결한다.

**채점 포인트**:
- DiT/AR 비교와 3요건 (5점)
- 사전학습 후 주입 이유와 SF 방식 (5점)
- VBench 수치 해석(FPS, 지연, 총점) (5점)
- Transfusion, Cosmos 3과의 연결 (5점)

**관련 챕터**: 05_world_models, 07_forcing, 10_vlm

---

### 문제 10. 생성 파이프라인 속의 VLM과 평가의 신뢰성

**질문**: VLM이 생성 모델 파이프라인에서 수행하는 역할(condition encoder, data engine, evaluator, 그 밖의 역할)을 03장, 08장, 10장의 사례로 설명하고, VLM을 데이터 생성과 평가에 쓸 때 생기는 위험(캡션 분포 불일치, judge 편향, 환각, 벤치마크 오염)을 구체적으로 논하라. 이를 줄이기 위한 방법을 제시하라.

**배점**: 20점

**모범답안**:
1. 10장 0.1절의 세 역할: (a) Condition encoder: 텍스트/이미지 feature를 생성기에 조건으로 제공(cross-attention 또는 토큰 연결). (b) Data engine: 비디오-텍스트 쌍을 사람이 만들기 어려우므로 VLM으로 re-captioning한다. (c) Evaluator: VLM-as-a-judge로 "뭐가 이상한가", "물리 법칙에 맞게 생성됐나"를 묻는다. 다음 주제는 VLM+action head=VLA다.
2. Data engine 사례(03장 Axis 4): 파이프라인은 raw video -> shot detection -> motion+aesthetics 필터 -> logo/text removal -> VLM recaption -> training set이며 "모델이 영어가 아니라 캡션 분포를 학습한다". 함정: VLM 캡션은 매우 자세해서 사용자의 짧은 프롬프트와 분포가 다르다(03장 7.2절에서 다룸). 필터 부족은 정적이거나 워터마크가 있는 비디오로 나타난다. 오픈-클로즈드 격차의 상당 부분이 데이터에 있다.
3. 물리량 추정 사례(08장 PhysWorld): 비디오 생성 모델은 질량 같은 물성의 정답 라벨이 없으므로 VLM으로 물체 카테고리의 대략적 질량(예: 토마토)을 추정해 mesh에 할당한다. 이는 evaluator가 아니라 VLM이 "상식 prior 제공자"로 쓰인 예이며 휴리스틱의 한계가 병목(08장 비교표)이다.
4. 위험 1 judge 편향: 교수는 "논문이 VLM으로 평가했다 하면 judge 프롬프트와 척도(1-5 vs 1-10)를 읽어보라"고 했다. 같은 영상도 질문 설계에 따라 판정이 뒤집힐 수 있다. 10장 요약의 caveats도 LLM-as-judge bias를 포함한다.
5. 위험 2 환각: VLM이 없는 물체를 묘사한다(배가 없는데 색을 답함). RLHF가 오히려 과적합하기도 한다. 완화: LLaVA-RLHF(factually augmented reward model), RLAIF-V(오픈소스 모델 피드백), DPO(faithful vs hallucinated 응답 쌍). POPE 같은 낚시 질문 벤치마크로 측정. VLM 캡션을 학습 데이터로 쓰면 환각이 생성 모델로 전파될 수 있다(일 추론).
6. 위험 3 벤치마크 오염, text-only shortcut(10장): 정답이 학습 데이터에 섞이거나 이미지 없이 언어 prior로 풀리는 경우 이미지 능력을 재지 못한다. 04장의 success rate(12회 반복 성공 비율)와 pass@k(k번 중 한 번이라도 성공, 독립 가정 시 1-(1-p)^k, 예 p=0.2이면 pass@10 약 0.893)처럼 평가 지표의 정의에 따라 같은 모델이 달리 보이는 것도 같은 문제다. 05장은 물리 평가 벤치마크(VideoPhy, Physics-IQ, PhyWorldBench, WorldScore)를 언급하며 "물리를 아는지 어떻게 아는가"를 열린 질문으로 두었다.
7. 완화 방법: (i) judge 프롬프트와 척도를 공개/고정하고 여러 프롬프트로 일관성 검증, (ii) 인간 평가 또는 규칙 기반 지표(예: PhysWorld의 usable == 물체 포즈의 신뢰성)로 교차검증, (iii) 캡션 길이 분포를 사용자 프롬프트에 맞추는 단계(07장이 아닌 03장 7.2절의 문제의식), (iv) 환각 평가용 별도 벤치마크 병행, (v) 오염 점검과 이미지 제거 시 성능 하락 확인(일).
8. 결론: VLM은 생성 파이프라인의 조건·데이터·평가 세 곳에 모두 들어가므로 VLM의 오류가 모델 전체에 증폭될 수 있어, 각 역할에 맞는 검증이 필요하다.

**채점 포인트**:
- 세 역할 설명과 각 사례(03장 recaption, 08장 질량 추정) (6점)
- 위험 4가지 중 3개 이상 구체적 서술 (7점)
- 환각 완화(RLHF/RLAIF-V/DPO)나 평가 지표 정의 차이 언급 (4점)
- 대책 제시의 타당성 (3점)

**관련 챕터**: 10_vlm, 03_video_models, 08_physical_ai, 04_genception, 05_world_models
