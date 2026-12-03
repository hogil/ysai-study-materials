# Multimodal 서술형 문제 v2 (01~05 덱)

---

# 덱 01 서술형 문제 (v2): Course Intro & 생성모델 기초

표기: 무태그 = 강의/슬라이드, (일) = 일반 지식, (필자 추정). 수치는 python 재계산 검증. 문항 번호 1-1~1-6 유지, 1-7, 1-8 추가.

---

### 문제 1-1. 판별 AI와 생성 AI, 그리고 "무작위 입력" (10점)
**질문.** 판별 AI와 생성 AI를 입력/출력/학습 대상 관점에서 비교하고, 생성 모델의 입력이 왜 "무작위 값"인지 논증하라. 같은 조건(예: "빵")을 주고도 매번 다른 결과가 나오는 이유도 설명하라.

**모범답안.**
1. 지능을 "입력을 받아 이해/생각 후 알맞은 출력을 내는 것"으로 좁히면 AI는 그 입출력의 함수이다 (p.6-10). 함수를 사람이 규칙으로 짜면 규칙 기반, 데이터로 파라미터를 학습하면 데이터 기반이다 (p.11-14).
2. 판별: 입력 = 이미지, 출력 = 라벨. 학습 대상 p(y|x) (일). 생성: 입력 = 랜덤 값(+조건), 출력 = 새 데이터. 학습 대상 p(x) 또는 p(x|c) (일).
3. 랜덤인 이유: 기존 코끼리 사진 중 하나를 고르면 외운 것이지 생성이 아니다. 그래서 뽑기 쉬운 숫자를 얻고 그로부터 사람이 그릴 법한 이미지를 만드는 함수를 학습한다. (일) 입력이 랜덤이면 결정적 함수도 출력 분포를 만들고, 이를 데이터 분포에 맞추는 것이 목표이다.
4. 조건부: f(z, c)에서 c가 같아도 z가 다르면 출력이 다르다. 교수가 "중요한 거 하나"로 강조한 점은 조건이 들어가도 랜덤 입력이 남는다는 것이다.
5. 토이 (일): f(z) = 2z + 1, z는 주사위 1-6이면 출력은 {3, 5, 7, 9, 11, 13}이 각 1/6. 함수는 결정적이어도 출력은 분포.

**채점 루브릭 (10점).**
- 입력/출력/학습 대상 3항목 비교 3점 (학습 대상 p(y|x) vs p(x)는 (일)이므로 쓰지 못해도 2점까지 인정)
- "암기 출력 방지 + 샘플링 쉬운 분포에서 데이터 분포로" 논리 4점 (암기 방지 2점, 쉬운 분포->데이터 2점)
- 조건부에서도 랜덤 입력이 남아 다양성을 만든다 3점
**흔한 오답.** "조건을 주면 결과가 정해진다"(-3), "생성 모델은 학습 이미지를 저장했다가 꺼낸다"(-2), 판별 모델도 랜덤 입력이라 쓰기(-2).

---

### 문제 1-2. 언어 모델은 생성 모델인가 (8점)
**질문.** 언어 모델을 이미지 생성과 대응시켜 "생성 모델"로 설명하라. 문맥 "비즈니스의 미래는" 뒤 후보 {밝다, 어둡다, 불확실하다}의 로짓이 [2, 1, 0]일 때 각 확률을 계산하고, 난수 0.70이 나오면 어떤 단어가 선택되는지, 문장이 어떻게 만들어지는지 설명하라.

**모범답안.**
1. 대응: 조건 = 앞 문맥, 랜덤성 = 확률 실험, 출력 = 다음 단어. 교수는 다음 단어가 확률 실험으로 정해지고 그 확률을 내는 함수를 학습한다고 했다 (p.19).
2. 계산 (일): 분모 = e^2 + e^1 + e^0 = 7.389 + 2.718 + 1 = 11.107. P = 0.665, 0.245, 0.090 (합 1).
3. 누적구간 [0, 0.665) 밝다, [0.665, 0.910) 어둡다, [0.910, 1) 불확실. 난수 0.70 -> "어둡다".
4. 선택한 단어를 문맥에 붙이고 반복 (자기회귀).
5. 확률대로 뽑으므로 같은 문맥에서도 다른 문장이 나온다. argmax만 고르면 결정적이다.
6. 보충 (일): 온도 T = 0.5이면 [0.867, 0.117, 0.016]으로 쏠리고 T = 2이면 [0.506, 0.307, 0.186]으로 평평해진다.

**채점 루브릭 (8점).** 조건/랜덤성/출력 대응 3점, softmax 수치 3점(각 1점), 샘플링 후 문맥에 붙여 반복 2점.
**흔한 오답.** 합이 1이 아닌 확률, 로짓을 그대로 확률로 사용, "가장 큰 확률만 고른다"고 단정.

---

### 문제 1-3. Score의 의미와 Langevin dynamics (12점)
**질문.** Diffusion에서 score를 정의하고 "p(x)가 커지는 방향"의 의미를 설명하라. 왜 p가 아니라 log p의 gradient인가? p = N(3, 1)에서 score를 유도하고 x0 = 1, eps = 0.5로 노이즈 항을 뺀 Langevin 업데이트를 3회 수행하라. 노이즈 항의 역할은?

**모범답안.**
1. 정의 (p.24): s_theta(x) ~ grad_x log p(x). 점 x에서 확률(로그)을 가장 빨리 올리는 방향의 벡터. 모델은 좌표 x를 받아 같은 차원의 방향 벡터를 낸다 (p.22 "입력: 좌표, 출력: 좌표").
2. 파이프라인 (p.24): Data samples ~ p(x) -> (score matching) -> Scores -> (Langevin dynamics) -> New samples.
3. log의 이유 (일): grad log p = grad p / p. p = f/Z이면 log Z는 미분에서 사라져 Z를 몰라도 된다. (확인: Z = 1과 10에서 x = 1의 score는 모두 2.)
4. 유도: log p = -(x-3)^2/2 + c -> score = -(x-3). x = 1: +2, x = 5: -2, x = 3: 0.
5. Langevin (일): x <- x + eps * score. 1 -> 2 -> 2.5 -> 2.75 (평균 3으로 수렴).
6. 노이즈 항 sqrt(2 eps) z가 없으면 모든 점이 모드로만 모인다. 노이즈가 있어야 분포 전체를 덮는다. (z = (0.3, -0.5, 1.0)로 가정하면 2.3, 2.15, 3.575.)

**채점 루브릭 (12점).** score 정의와 직관 3점(방향 벡터임을 명시 1점), log 이유 2점, 1D 가우시안 유도 2점, 세 번 업데이트 3점(각 1점), 노이즈 항 역할 2점.
**흔한 오답.** score = 확률 자체, 업데이트 부호 오류(x에서 score를 빼기), 1회만 계산하고 도착했다고 쓰기.

---

### 문제 1-4. Forward noising의 닫힌 형태 (8점, 이 식은 슬라이드에 없는 (일) 보충)
**질문.** x_t = sqrt(abar_t) x0 + sqrt(1-abar_t) eps일 때 x0 = 2.0, eps = -1에서 abar = 0.64와 0.04의 x_t를 계산하고, "샘플링 쉬운 분포"와 연결하라. 또 abar = 0.64, x_t = 1.0에서 모델이 eps_hat = -0.8을 예측하면 x0 추정은?

**모범답안.**
1. 신호/노이즈 계수 제곱합 = 1 (분산 보존).
2. abar = 0.64: 0.8 x 2 + 0.6 x (-1) = 1.0.
3. abar = 0.04: 0.2 x 2 - 0.980 = -0.580.
4. abar -> 0이면 x_t ~ eps ~ N(0, I). 생성은 이를 역으로 수행 (p.25의 아래 화살표). 잉크 확산 비유와 일치: 퍼지는 정방향은 쉽고 되돌림을 학습.
5. x0_hat = (1.0 - 0.6 x (-0.8)) / 0.8 = 1.48 / 0.8 = 1.85 (정답 2.0, 손실 (eps_hat - eps)^2 = 0.04).
6. 이미지는 3만 개 값의 한 점이라고 교수가 말했다 (100x100x3은 (일) 계산).

**채점 루브릭 (8점).** 두 계산 4점, 분산 보존 1점, N(0, I)와 생성의 역과정 연결 2점, x0 추정 1점.
**흔한 오답.** 계수를 abar로 곱하고 sqrt를 빼먹기(0.64 x 2 ...), 노이즈 더하는 과정을 학습 대상이라고 쓰기.

---

### 문제 1-5. Diffusion에서 Flow matching으로 (12점)
**질문.** diffusion -> flow matching으로 간 동기를 p.32를 이용해 설명하라. x0 = (-1, 2), x1 = (3, 0)에서 직선 보간 속도, t = 0.25, 0.5 위치, Euler 1 step 결과를 구하고, 경로가 휘면 왜 여러 step이 필요한지, 교차 문제를 서술하라.

**모범답안.**
1. 동기: 경로가 휘어 점이 flow를 여러 번 따라가야 해서 느리다 (옛날 이미지 한 장 10분). 직선이면 한 번에 도착 (교수). 교수는 둘이 수학적으로 같다는 결과가 있으나 증명은 안 한다고 했다.
2. p.32: (a) 노이즈-데이터를 선형으로 짝지으면 선이 교차, (b) rectified flow는 교차를 피하되 휘어짐, (c)(d) 다시 짝지으면 평행한 직선.
3. 학습 대상: diffusion = score, flow = 속도장 (일).
4. 계산 (일): v = (4, -2). t = 0.25: (0, 1.5). t = 0.5: (1, 1). Euler 1 step = (3, 0) = x1.
5. 휘면: 속도가 위치/시간에 따라 달라 시작점 속도 하나로는 부정확. 사분원 토이 (일): N = 1, 2, 4, 8, 100의 끝점 오차 1.151, 0.560, 0.278, 0.139, 0.011.
6. 교차 (일): A: (-1, 2) -> (3, 0), B: (-1, 0) -> (3, 2)는 (1, 1)에서 교차, 속도 (4, -2)와 (4, 2)의 평균 (4, 0). 짝을 바꾸면 교차가 없어지고 직선화.

**채점 루브릭 (12점).** 동기 3점, p.32 패널 설명 2점, 계산 3점((4,-2), (0,1.5), (1,1), (3,0) 중 3개 이상 정확 시 3점), 휘면 여러 step 2점, 교차 평균 문제 2점.
**흔한 오답.** "diffusion은 확률적이고 flow는 결정적"이라 단정(강의 근거 없음), 직선이면 품질이 항상 더 좋다고 쓰기.

---

### 문제 1-6. 편향, 텍스트 모호성, 생성의 목표 (12점)
**질문.** (a) 간호사/변호사(법관) 프롬프트 사례의 문제를 설명하고 (b) "생성의 목표"를 교수의 표현으로 정의하라. (c) low-poly horse로 텍스트만으로 제어가 어려운 이유와 보완 방법의 동기를 서술하라.

**모범답안.**
1. (a) p.56 간호사 프롬프트 6장이 전부 여성, p.57 변호사 프롬프트는 슬라이드상 남성 위주로 보인다 (교수의 법관 관련 문장은 전사가 깨져 확인 불가). 채용/ROTC 이미지는 남녀 한 명씩 나오나 현실은 그렇지 않다 (교수). 데이터에 모은 분포가 결과에 반영된다.
2. (b) "데이터셋이 했었을 만한 기저의 확률분포와 최대한 맞아야 한다": f(x)의 출력 분포 = 데이터 분포. 따라서 (필자 추정) 편향은 모델이 목표를 충실히 따른 결과로 볼 수 있으나, 교수의 말은 "데이터셋에 모은 대로 나오는 게 좋은지는 필요에 따라 다르다"까지이다.
3. 대응: 목적에 따라 데이터를 다양하게 모으거나 방법을 조정 (교수 33:06).
4. (c) 텍스트에는 시각적 모호성이 있다 (p.39). p.38에서 horse를 rhino/motorcycle/truck으로 바꾸면 스타일이 제각각.
5. 보완: Visual Style Prompting (참조 이미지, p.40-44, Swapping Self-Attention; 세부 메커니즘은 확인 불가), ControlNet (말로 표현하기 어려운 구조, p.46), DreamBooth/DCO/MuDI (특정 대상 개인화, p.47-49), Prompt-to-Prompt (한 단어만 바꾸기, p.35).
6. 연결: 랜덤 입력(1-1), score(1-3), flow(1-5)는 모두 분포를 맞추는 구현.
7. (일) 6장이 모두 여성일 확률은 실제 비율 0.5라면 0.5^6 = 0.0156, 0.9라면 0.9^6 = 0.531. 표본이 작아 확정 근거는 못 되지만 쏠림의 정황 증거다.

**채점 루브릭 (12점).** 사례와 인과 3점, 생성의 목표 정의 3점, 텍스트 모호성 + 해법 2개 이상 4점, 목적에 따른 데이터 조정 2점.
**흔한 오답.** "편향은 모델 버그"로만 단정, 교수가 하지 않은 말(편향이 목표의 충실한 결과)을 교수 발언으로 인용, 해법의 이름만 쓰고 동기를 쓰지 않기.

---

### 문제 1-7 (신규). 규칙 기반 vs 데이터 기반과 최소제곱 (8점, 계산 (일))
**질문.** (연차, 연봉) = (1, 40), (3, 52), (5, 60), (7, 74)에서 직선 salary = a x year + b를 구하고 5년 차를 예측하라. 이 과정이 왜 "AI를 만든 것"인지 규칙 기반과 대비해 설명하라.

**모범답안.** 평균 (4, 56.5). a = 110/20 = 5.5, b = 56.5 - 22 = 34.5. 예측 62.0. 오차 제곱 합 6 (a = 4, b = 40이면 52, a = 6, b = 30이면 36). 교수: 기울기와 절편을 알아내면 인공지능을 만들었다고 한다 (p.14). 규칙 기반(p.11-12)은 사람이 규칙(빨간 픽셀 세기)을 코딩하고, 데이터 기반(p.13-14)은 데이터로 파라미터를 정한다.
**채점 루브릭 (8점).** a 2점, b 2점, 예측 1점, 규칙 대 데이터 대비 3점. **흔한 오답.** 평균을 빼지 않고 계산, 학습 범위 밖(10년 차 89.5) 예측을 신뢰.

---

### 문제 1-8 (신규). p.36 SDXL vs FLUX와 Prompt-to-Prompt (8점)
**질문.** 제어에서 "일관성 유지"가 왜 어려운지 p.35, p.36을 이용해 설명하라.

**모범답안.** 붐비는 길에서 단어 하나만 빼도 완전히 새로운 이미지가 나온다 (교수 25:29). p.35 Prompt-to-Prompt 예: crowded 변경, bicycle -> car, "Children drawing of" 추가, decorations -> jelly beans, 구도는 유지. p.36은 프롬프트를 누적("+ dog wearing a blue hat", "+ cat wearing yellow glasses", "+ casting shadows")할 때 (1) SDXL 행은 Diverse(개/고양이/길이 변함), (2) FLUX 행은 Consistent. Consistent 행이 모델 자체의 성질인지 특정 방법인지는 슬라이드에서 확인 불가. 원리 (일): cross-attention 고정(토이: 가중치 (0.7, 0.3) 고정, bicycle 값 (0,1) -> car 값 (0,2)이면 출력 (0.7, 0.3) -> (0.7, 0.6)).
**채점 루브릭 (8점).** 문제 상황 2점, p.35 예 2점, p.36 라벨 정확 2점, 원리 2점(일). **흔한 오답.** p.35와 p.36을 혼동, 라벨 SDXL/FLUX 뒤바꿈.

---

# 덱 02 서술형 문제 (v2): Flow Matching / Rectified Flow

> 문항 번호 2-1 ~ 2-6은 원본 `essay_questions.md`와 동일, 2-7, 2-8은 신규. 모든 수치는 python으로 재계산했다.
> 태그: 무태그 = 슬라이드/전사, (일) = 일반 지식, (필자 추정). 교재 본문은 `../02_flowmatching.md`.
> v2 수정: "RK(45 NFE)" 삭제(슬라이드는 RK-45 표기뿐), transport cost는 완만 감소/straightness만 급감, 재배선 용어는 슬라이드 p39-40 표기, KL은 1.4->약 5.4 근사.

---

## 문제 2-1. Flow matching의 학습과 샘플링 전 과정 (12점)

**질문.** 선형 보간 flow matching의 학습 절차와 샘플링 절차를 수식과 함께 설명하라. X0 = -1.0, X1 = 3.0, t = 0.25일 때 학습 샘플 하나(입력, 정답)를 구하고, 네트워크 출력이 3.0일 때 손실을 계산하라. normalizing flow와의 차이를 한 문장으로 서술하라.

**모범답안.**
1. 설정: source X0 ~ p(가우시안), target X1 ~ q(데이터), 0 ≤ t ≤ 1. 이 덱은 X0 = 노이즈, X1 = 데이터. 모델은 속도장 u_t^θ.
2. 학습 (simulation-free): (i) 임의 짝 (X0, X1) 추출(독립이어도 됨), t ~ U[0,1] (일). (ii) X_t = (1-t)X0 + tX1. (iii) dX_t/dt = X1 - X0이 정답 속도. (iv) L = E||u_t^θ(X_t) - (X1 - X0)||^2.
3. 샘플링: X0 ~ p에서 ODE dX_t/dt = u_t^θ(X_t)를 수치 적분. Euler: X_{t+h} = X_t + h u^θ(X_t); 슬라이드 권장 Midpoint.
4. 수치: u = 3.0 - (-1.0) = 4.0. X_0.25 = 0.75(-1.0) + 0.25(3.0) = 0.0. 학습 샘플 = (x_t = 0.0, t = 0.25) -> 4.0. 출력 3.0이면 loss = (3.0-4.0)^2 = 1.0.
5. 교수 요약(26:11): 양쪽 샘플 -> 보간 -> 속도 학습 -> 그 속도를 따라가면 데이터 샘플.
6. normalizing flow: 가역 변환과 야코비안으로 likelihood를 정확히 계산(일), flow matching은 속도장 회귀이며 likelihood 계산이 없다. 교수는 "이름만 같고 다르다"(01:07)고 경고.

**채점 루브릭 (12점).**
| 항목 | 배점 |
|---|---|
| X_t 보간식과 정답 속도 X1-X0 | 2 |
| MSE 손실식, simulation-free 언급 | 2 |
| 샘플링 = ODE 적분 (Euler/Midpoint 중 하나) | 3 |
| 수치 0.0, 4.0, 1.0 (각 1점) | 3 |
| normalizing flow와의 구분(likelihood/야코비안 vs 회귀) | 2 |

**흔한 오답.** 정답 속도를 t에 따라 변한다고 씀(한 쌍에서는 상수); 학습에 ODE를 풀어야 한다고 씀; (1-t)와 t의 역할 혼동(이 덱은 X0=노이즈); normalizing flow와 동일시.

---

## 문제 2-2. Marginal/Conditional 구조와 CFM loss, Guidance (14점)

**질문.** (a) 조건부 flow를 평균해 marginal flow를 만드는 방식과 FM loss vs CFM loss의 관계를 설명하라. (b) 왜 CFM을 써도 되는지 MSE의 성질로 설명하라. (c) flow matching의 CFG식을 쓰고 무조건 속도 (1,0), 조건부 속도 (2,1), w=3일 때 값을 구하라.

**모범답안.**
1. (a) 여기서 "조건"은 타겟 점 x1 하나다. 조건부 경로 X_t = (1-t)X0 + t x1, 조건부 속도 u_t(x|x1). 전체는 평균: p_t(x) = E_{X1}[p_{t|1}(x|X1)], u_t(x) = E[u_t(X_t|X1) | X_t = x]. (p19: marginal velocity가 marginal path를 generate)
2. L_FM = E||u^θ(X_t) - u_t(X_t)||^2 (marginal 속도는 계산 불가), L_CFM = E||u^θ(X_t) - u_t(X_t|X1)||^2 (계산 가능). ∇L_FM = ∇L_CFM (p20).
3. (b) (일) MSE 최소화자는 조건부 평균이므로 X1에 대해 평균하면 최적해가 marginal u. 수치 예: 정답이 0, 4 둘이면 예측 0 -> 8, 2 -> 4(최소), 4 -> 8. 교수는 "이 증명은 중요한 사실이냐 하면 그렇지는 않고요"(25:25).
4. (c) CFG (Gaussian path 가정): ũ = (1-w)u_t(x) + w u_t(x|y). w=3: (-2)(1,0) + 3(2,1) = (4,3). w=1 -> (2,1)(가이던스 없음), w=0 -> (1,0), w>1은 외삽.
5. 하나의 네트워크 u^θ(x|y)에 y를 입력으로 넣어 모든 조건을 학습(p26).
6. (일) Gaussian path에서 score와 속도가 선형 관계라 score 기반 CFG식이 속도에 적용된다. 교수는 CFG 수식을 깊게 다루지 않았다(32:54~33:13).

**채점 루브릭 (14점).**
| 항목 | 배점 |
|---|---|
| marginal = 조건부의 조건부 기대 (두 식 중 하나 이상) | 3 |
| FM은 계산 불가/CFM은 가능, 그래디언트 동일 | 3 |
| MSE 최적해 = 조건부 평균 (일) | 3 |
| CFG식 | 2 |
| (4,3) 계산과 w의 의미(w=1 무가이던스, w>1 외삽) | 3 |

**흔한 오답.** "CFM = FM의 근사"; "w=1이 가장 강한 가이던스"; 조건 x1(수학 도구)과 조건 y(사용자 입력)를 혼동; CFG를 (u + w(u_cond - u))로 쓰는 것은 동치(1-w)u + w u_cond이므로 정답으로 인정.

---

## 문제 2-3. 직선이 완전히 되지 않는 이유 (교차 문제) (12점)

**질문.** 선형 보간으로 학습한 flow matching의 궤적이 왜 완전한 직선이 아닌지 설명하라. X0=(-1,1)->X1=(1,-1), X0'=(-1,-1)->X1'=(1,1) 두 쌍으로 t=0.5의 상황을 수치로 보이고 이 점에서의 최소 손실을 구하라. rectified flow의 "no crossing"은 ODE의 어떤 성질에서 오는가?

**모범답안.**
1. 원인: 정답 X1-X0는 쌍을 알아야 정해지지만 네트워크 v_θ는 (X_t, t)만 입력받는다(p34). 교차하는 곳에서는 같은 (x,t)에 여러 정답이 있다. 교수: 교차점에서 속도들이 평균되어 구분할 수 없고 "강물"처럼 퍼진다(36:08~37:45); "여전히 뽀글뽀글, 완전한 일직선은 불가능"(33:34).
2. 수치: 쌍1 속도 (2,-2), 쌍2 속도 (2,2). t=0.5에서 둘 다 (0,0).
3. 최적 예측 = 평균 (2,0). 최소 손실 = ((0+4)+(0+4))/2 = 4 > 0 (한쪽 (2,-2)만 따르면 평균 손실 8).
4. no crossing: ODE에서 (x,t)마다 속도가 하나이므로 두 궤적이 같은 (x,t)에서 만나면 이후 경로가 같다(해의 유일성, 일). 그래서 교차 대신 방향을 바꾸는 재배선(슬라이드 p39 표기).
5. 한계: 1-rectified flow는 iterative sampling이 필요하며 not straight yet(p38) -> reflow.
6. 주의: 교수는 53:37~54:36에서 앞서 "그걸 뚫고 가야 돼서"라는 교차 설명이 딱 맞는 표현이 아니었고 헷갈리게 했다고 정정했다(정정 내용은 전사 불명). 따라서 "선들이 서로 뚫고 지나간다/막는다"는 서술보다 "한 점에서 여러 정답의 평균 속도"를 쓸 것.

**채점 루브릭 (12점).**
| 항목 | 배점 |
|---|---|
| 정답은 쌍 의존, 입력은 (x,t)뿐이라는 불일치 | 3 |
| (2,-2), (2,2) -> (2,0) | 2 |
| 최소 손실 4 | 2 |
| ODE 유일성 기반 no crossing/재배선 | 3 |
| 한계와 reflow 연결 | 2 |
(교차를 "물리적으로 뚫고 간다"는 식으로만 서술하면 원인 항목에서 감점 1~2점.)

**흔한 오답.** 평균을 (0,0)이나 (2,2)로 계산; 최소 손실을 0이라 함; "교차를 막는 힘이 있다"고 서술; no crossing을 학습으로 강제된 것이라 서술(ODE의 성질이다).

---

## 문제 2-4. Reflow의 절차와 세 가지 성질 (14점)

**질문.** Reflow 절차를 단계별로 쓰고 세 가지 성질(transport cost 감소, straightness, marginal preserving)을 설명하라. 소스 A(-1,1), B(-1,-1), 타겟 C(1,-1), D(1,1)에서 초기 쌍 A->C, B->D와 reflow 후 쌍 A->D, B->C의 총 길이를 비교하라.

**모범답안.**
1. 절차: (1) 무작위 쌍으로 1-rectified flow 학습. (2) 학습된 flow를 시뮬레이션해 Z0 = X0 -> Z1. (3) 새 쌍 (Z0,Z1)로 선형 보간 Z_t = tZ1 + (1-t)Z0, 속도 회귀 -> 2-rectified flow. (4) 반복 Z^{k+1} = RectFlow((Z0^k, Z1^k)).
2. transport cost (Thm 3.5): 모든 convex c에 대해 E[c(Z1-Z0)] ≤ E[c(X1-X0)]. 재배선만으로는 길이가 같고(Just rewiring), 삼각부등식으로 같거나 줄어든다(p40). 교수: "삼각형의 두 변의 합은 나머지 한 변보다 크다"(40:34).
3. 수치: A->C, B->D는 각각 √8 = 2.828, 합 5.657. A->D, B->C는 각각 2.0, 합 4.0. 감소율 29.3%. AD, BC 평행(속도 (2,0))이라 교차 소멸.
4. straightness: k가 커질수록 직선(p41). S(Z) = ∫E||(Z1-Z0) - Ż_t||^2 dt, 0이면 직선. 그래프 (d): straightness는 step 1에서 거의 0으로 급감, transport cost는 큰 폭 하락 후 완만 감소(v1의 "둘 다 급감"은 정정).
5. marginal preserving (Thm 3.3): Law(Z_t) = Law(X_t) ∀t. 짝은 바뀌어도 각 시각 분포 유지. 교수: 들어가는 flow = 나가는 flow(42:39~45:05), 결론만 기억하면 됨(43:45).
6. 단서: 완벽 학습일 때의 보장이며 실제는 drift(2-6).

**채점 루브릭 (14점).**
| 항목 | 배점 |
|---|---|
| 4단계 절차, 특히 새 쌍 (Z0,Z1)로 재학습 | 3 |
| cost 감소 + 삼각부등식/재배선 | 3 |
| 수치 5.657 -> 4.0, 29.3% | 3 |
| straightness 정의/경향 | 2 |
| marginal preserving 의미와 "이상적 학습" 단서 | 3 |

**흔한 오답.** 새 쌍을 원래 데이터 쌍과 혼동; 길이 합 계산 오류(4.0 vs 5.657 뒤바뀜); marginal 보존을 "경로가 보존된다"로 서술(분포만 보존, 짝/경로는 바뀜); cost 감소를 재배선 자체의 효과라고 서술(재배선은 길이 불변, 줄이는 것은 삼각부등식).

---

## 문제 2-5. 직선화의 목적은 무엇인가 (Euler 오차 계산) (12점)

**질문.** "flow를 직선으로 만드는 이유는 품질을 올리기 위함인가, step을 줄이기 위함인가?"라는 학생 질문에 교수가 어떻게 답했는지 서술하고, X0 = -1.0, 정확해 X1 = 3.0, 진짜 속도 u(t) = 2 + 4t일 때 Euler 1/2/4 step 오차를 계산하라. 직선(속도 4 상수)과 대조하라.

**모범답안.**
1. 교수 답(51:27~52:55): 정답 속도를 만 번에 나눠 짧게 가면 정확하지만 오래 걸린다. 4번처럼 적게 가면 "특별한 걸 하지 않아도 그냥 빨라진다. 다만 좀 많이 틀린 곳에 도착". 직선화는 같은 4번으로 곡선(왼쪽)에서는 오차가 많고 직선(오른쪽)에서는 오차 없이 도착하게 한다.
2. 요지: 직선화 = 적은 step에서의 정확도(속도 이득). 충분히 많은 step에서는 직선이든 아니든 정확. 예: 50 step이면 네트워크 50회(08:17).
3. 직선: h=1 -> -1+4 = 3.0, h=0.5 두 번 -> 3.0. step 무관.
4. 곡선: ∫(2+4t)dt = 4 -> 정확해 3.0. 1 step: -1+2 = 1.0 (오차 2.0). 2 step: 0.0 -> 2.0 (오차 1.0). 4 step: u = 2,3,4,5 -> -0.5, 0.25, 1.25, 2.5 (오차 0.5).
5. 오차는 step 수에 반비례하나 0이 되지 않는다. 1 step 결과 = x0 + u(x0,0) -> 초기 속도가 중요, IVD와 연결.
6. 보충(일): Midpoint 1 step은 이 예에서 -1 + u(0.5) = 3.0으로 정확(속도가 시간의 1차식). 교수는 Midpoint 언급 없이 슬라이드 p14에서 Midpoint를 권장.

**채점 루브릭 (12점).**
| 항목 | 배점 |
|---|---|
| 교수 답의 요지(속도/정확도 구분, 적은 step에서의 오차) | 4 |
| 직선은 step 무관 정확 | 2 |
| 곡선 오차 2.0, 1.0, 0.5 (각 1점, 계산 과정 포함 1점) | 4 |
| 1 step = x0 + u(0)와 IVD 연결 | 2 |

**흔한 오답.** "직선화하면 화질이 좋아진다"; Euler 1 step을 -1 + 1x4로 계산(곡선 예에서는 u(0)=2); 4 step 계산에서 u를 t=0.25,0.5,0.75,1로 평가(왼쪽 끝점 규칙 사용해야 함, 0,0.25,0.5,0.75).

---

## 문제 2-6. Reflow의 drift, Conic reflow, 평가 지표 (16점)

**질문.** (a) fake pair만으로 reflow하면 왜 target에서 drift하는지, 1-step과 multi-step 품질이 어떻게 변하는지 쓰라. (b) Conic reflow의 아이디어를 설명하라. (c) Curvature와 IVD를 정의하고 IVD가 왜 1-step 품질 지표인지 서술하라. (d) LSUN Bedroom 결과(1-step Euler FID 139.98 -> 26.54)를 해석하라.

**모범답안.**
1. (a) 1-rectified flow는 target을 완벽히 맞추지 못해 생성 분포 π_1'이 실제 π_1과 다르다. Reflow는 fake pair (Z0,Z1)만 학습해 π_1'을 타겟으로 삼으므로 편향이 누적된다(p47; distribution shift, 일). 결과: 1-step은 Boosting, multi-step은 Degradation(p48). KL divergence는 reflow step 1에서 약 1.4, step 19에서 약 5.4(p50 그래프 근사). 교수 실험: 실제 샘플을 역적분 후 재적분하면 fake는 원래대로 돌아오나 real은 많이 달라지고, reflow가 반복될수록 커진다(1:05:20~1:07:07).
2. (b) Fake pair loss에 real pair (Z0,R, X1) = (v^{-1}(X1), X1)의 loss를 더한다. Z0,R는 실제 이미지를 역방향 ODE로 노이즈에 보낸 점이며 flow가 틀렸으므로 slerp로 섭동(강도 ζ): Conic(X1,ε,ζ,t) = tX1 + (1-t)slerp(Z0,R,ε,ζ). 두 loss를 함께 학습(1:09:41).
3. slerp (일): 고차원 가우시안은 반지름 √d 구면 근처에 집중하므로 선형 보간(길이가 줄어듦: 예 (1,0),(0,1) 중점 길이 0.707)이 아니라 구면 보간(길이 1.0 유지)을 쓴다. 원뿔(cone) 이름 유래는 그림 기반이며 명시 서술은 확인 불가.
4. (c) Curvature S(Z) = ∫_0^1 E||(Z1-Z0) - Ż_t||^2 dt, IVD(Z,t0) = E||(Z1-Z0) - Ż_{t0}||^2. Euler 1 step은 X0 + u(X0,0)이므로 첫 속도가 정답 방향이어야 한다. 교수: "시작점의 벨로시티를 따라 원 스텝 샘플하면 엉뚱하게 도착"(1:10:46~1:12:27). 수치 예: Z1-Z0 = (2,0), Ż_0 = (1,1)이면 IVD = 2.
5. (d) 1-step Euler FID 139.98 -> 26.54(약 5.3배 개선), Precision 0.0290 -> 0.4822, Recall 0.0220 -> 0.2274. RK-45 FID 24.76 -> 24.14로 multi-step 품질이 유지됨. IVD 1.1790 -> 0.9103(약 22.8% 감소), real 재구성 L2 0.1147 -> 0.0405. 즉 1-step 이득을 유지하면서 drift를 억제. "RK-45"는 solver 표기이며 NFE=45라는 근거는 없다(v1 "45 NFE" 정정). 교수는 "엄청 메이저 업그레이드는 아니고 연구실 업그레이드"라고 소개(1:02:24).

**채점 루브릭 (16점).**
| 항목 | 배점 |
|---|---|
| fake pair -> π_1' 편향 누적 논리 (self-training 오차 누적) | 4 |
| 1-step 개선 vs multi-step 악화 | 3 |
| conic reflow: real pair + 섭동 + 두 loss | 4 |
| Curvature/IVD 정의 + 1-step 연결 | 3 |
| LSUN 수치 해석 (FID, RK 유지, IVD 중 2개 이상) | 2 |

**흔한 오답.** reflow가 모든 면에서 품질을 높인다고 서술; IVD를 전체 경로 지표라 서술; "RK는 45 NFE"라고 쓰기; conic reflow가 fake pair를 버린다고 서술(fake pair도 유지, real을 추가); FID가 높을수록 좋다고 해석.

---

## 문제 2-7 (신규). 교수의 자기정정과 교차 설명 (10점)

**질문.** 교수는 Week3 53:37~54:36에서 앞선 교차 설명을 정정했다. (a) 정정의 내용을 전사에 근거해 서술하고, 전사에서 확인할 수 없는 부분을 구분하라. (b) 정정을 반영해 "교차 문제"를 안전하게 설명하는 문장을 쓰라.

**모범답안.**
1. (a) 교수는 설명하다 "제가 약간 헷갈리게 만들 수도 있었다"고 하며, 앞서 "그걸 뚫고 가야 돼서 이렇게 합니다"라고 한 설명이 "딱 맞는 표현이 아니고 되게 헷갈리게 만들어진 것"이라고 인정했다. 헷갈리니 "1번 2번 3번 4번 4개의 점"을 붙여 다시 설명하겠다고 했고 "아까 예시와 똑같이 네 번만 한다고 치면"으로 이어졌다.
2. 확인 불가: 4개의 점이 구체적으로 무엇인지, 정정된 설명의 내용(전사 훼손). 소스 2 + 타겟 2일 것이라는 것은 필자 추정.
3. (b) "교차점에서는 같은 (x,t)에 여러 쌍의 정답 속도가 존재하고, 네트워크는 (x,t)만 보므로 그 평균 속도 하나를 출력한다. 그래서 ODE 경로는 원래 짝의 직선을 따르지 못하고 다른 짝으로 갈아탄다(재배선)."

**채점 루브릭 (10점).**
| 항목 | 배점 |
|---|---|
| 교수가 정정한 사실(헷갈리게 한 표현 인정, 4개 점으로 재설명 시도) | 3 |
| 전사로 확인할 수 없는 부분을 명시 | 2 |
| 안전한 설명 문장 (평균 속도, 재배선) | 5 |

**흔한 오답.** 정정의 구체적 내용을 지어내서 서술(전사로 확인 불가); 교차를 물리적 충돌/장애로 서술.

---

## 문제 2-8 (신규). 조건부 생성 Q&A (10점)

**질문.** (a) 한 네트워크로 여러 조건을 어떻게 학습하는가? (b) 같은 조건(예: "허스키")을 줄 때마다 결과가 다른 이유와 조건을 여러 개 쓸 수 있는지에 대한 교수의 답(56:12~57:57)을 서술하라. (c) 조건 데이터 쌍 준비 방법에 대한 질문(59:44~1:01:27)에 교수는 어떻게 답했는가?

**모범답안.**
1. (a) 네트워크 입력에 y를 추가해 u^θ(x|y)를 하나로 학습(p26). 레이블별 이미지를 모아 학습하면 y에 따라 해당 분포 쪽으로 속도를 낸다(30:33).
2. (b) 조건은 목적지 종류만 정하고, 시작 노이즈 등 무작위 요인에 따라 그 분포 안의 다른 샘플이 나온다. 교수: "똑같은 이미지로 컨텐츠를 주더라도 무작위 요인에 따라 조금씩 다르다"(57:57; 전사 훼손). 또한 조건은 하나만이 아니라 텍스트와 이미지 등 여러 개를 쓸 수 있다(57:24).
3. 해석(필자): flow matching은 분포 q(x_1|y)를 학습하므로 조건이 같아도 샘플은 분포에서 뽑힌다. 같은 X0(시드)면 ODE가 결정적이라 같은 결과 (일).
4. (c) 교수는 이미지-조건 페어를 미리 준비해 둔다고만 하고 자세한 방법은 "뒤에 아마 설명이 되는데 나중에 찾아보시죠"라며 이번 강의에서는 다루지 않았다. 덧붙여 데이터셋 구축이 중요하나 많은 논문, 특히 대기업이 공개하지 않는다고 말했다(1:01:46).

**채점 루브릭 (10점).**
| 항목 | 배점 |
|---|---|
| y를 입력으로 넣는 단일 네트워크 | 2 |
| 결과가 달라지는 이유(무작위 요인) | 3 |
| 다중 조건 가능 | 2 |
| 쌍 준비 질문: 교수가 미뤘다는 점 정확히 서술(지어내지 않기) | 3 |

**흔한 오답.** 조건 쌍 준비 방법을 교수가 설명한 것처럼 서술; 같은 조건이면 같은 이미지가 나온다고 서술.

---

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

---

## 덱 04: GenCeption (Video models are zero-shot learners / GenCeption) - v2 서술형

공통 주의: 이 덱은 교수가 아닌 대학원생 발표이며 시험 출제 여부는 확인 불가다. 문항은 슬라이드/녹취 내용에서 만든 연습용이다. 수치 중 "근사"는 슬라이드 그림에서 읽은 값이다. 아래 모든 계산은 재계산 검증했다.

### 문제 4-1 (배점 10점)
**질문.** NLP는 "objective와 interface를 함께 통일"했는데 CV는 그렇지 못하다는 문제의식을 설명하고, 저자들이 제시한 범용 visual foundation model의 3요건과 비디오 생성 모델이 그 후보가 되는 이유를 논하라.

**모범답안.**
1. NLP: objective = next-token prediction(재사용 가능한 language prior), model = 하나의 공유 backbone, interface = prompt/instruction. 입출력이 모두 텍스트라 task가 바뀌어도 모델, 손실, 사용법을 바꿀 필요가 없다.
2. CV(기존): SAM, Depth Anything, YOLO는 각각 specialized backbone + head + loss를 쓰고 사용법도 다르다. objective와 interface 모두 task별로 분리.
3. 3요건: (i) spatio-temporal / world prior (geometry, motion, interaction), (ii) vision-language alignment (자연어 지시를 따름), (iii) scalability (data/model 규모, broad distribution).
4. 비디오 생성 모델이 후보인 이유(슬라이드/녹취를 풀어쓴 것): 텍스트 조건으로 대규모 비디오를 학습하므로 (i) 움직임, 기하, 상호작용이 prior로 들어가고, (ii) 텍스트 조건 때문에 언어 정렬이 되어 있고, (iii) 인터넷 규모 데이터로 스케일 가능하다.
5. 두 논문의 공통 가정: "대규모 text-to-video 생성은 재사용 가능한 spatio-temporal visual prior를 학습한다." 한 논문은 prior를 확인하고, 다른 논문은 쓸 수 있는 형태로 만든다.
6. 결론(p.25): 비디오 생성 모델은 단순 픽셀 생성기가 아니라 world를 학습한 general-purpose vision learner.

**채점 루브릭(10).** NLP의 objective + interface 동시 통일을 정확히 (3) / CV의 task별 backbone, head, loss, 사용법 분리 (2) / 3요건 세 가지 명시 (3) / 각 요건과 비디오 생성 모델 연결 (2).

**흔한 오답.** (a) NLP가 "모델 크기가 커서" 통일되었다고 쓴다(슬라이드 근거는 objective와 interface 통일). (b) 3요건에 "정확도"나 "속도"를 넣는다. (c) "CV에는 foundation model이 없다"고 단정(SAM 등은 있으나 task별로 분리라는 것이 요지).

---

### 문제 4-2 (배점 12점)
**질문.** "Video models are zero-shot learners and reasoners"의 실험 설정을 설명하고, Edge detection success rate 0.92와 Instance segmentation 0.33의 차이가 무엇을 의미하는지 논하라. success rate를 12회 반복 성공률로 정의할 때 두 값이 대략 몇 회 성공인지 계산하라. 또한 Modeling과 Manipulation의 슬라이드 수치 두 쌍을 들어 "계층 안에서도 편차가 크다"를 보여라.

**모범답안.**
1. 설정: fine-tuning 없음, task-specific head 없음, "Just prompt the video model." frozen Veo 3에 (1) 첫 프레임이 될 입력 이미지, (2) 텍스트 task prompt를 주면 8초 비디오가 생성되고 정답은 프레임으로 읽는다("answer as frames").
2. 예: 자동차 사진 + "테두리에 강조하는 선을 그어 달라" -> 생성 과정에서 엣지가 드러남. 별도 엣지 모델 불필요.
3. (일) 가능한 이유: image-to-video는 "초기 상태 -> 지시에 따라 변하는 상태 시퀀스"이므로 한 프레임을 답으로 읽으면 편집, 분할, 경로 찾기 등을 상태 변환으로 표현할 수 있다.
4. 목적은 성능이 아니라 "가능한 task의 폭"이며 그래서 success rate를 측정. 능력 계층: Perception -> Modeling -> Manipulation -> Reasoning.
5. 계산: 0.92 x 12 = 11.04 -> 약 11/12 (0.917). 0.33 x 12 = 3.96 -> 약 4/12 (0.333). 12회가 모든 task 공통인지는 확인 불가.
6. 편차 이유(발표자 해석): 엣지는 비교적 단순, segmentation은 배경 제외하고 대상만 단색으로 칠해야 하는 high semantic task.
7. 계층 내 편차: Modeling에서 rigid 1.0 vs soft 0.67, Manipulation에서 style transfer 0.75 vs colorization 0.08 (p.10-11).
8. 시사: task 폭은 넓지만 곧바로 task-specific 모델 대체 수준은 아님(p.13 한계).
9. (선택 가점, 일) 12회 시행에서 0.33의 표준오차는 약 0.136이므로 작은 차이는 구분이 어렵다.

**채점 루브릭(12).** frozen Veo 3, 첫 프레임 + 텍스트 -> 8초 비디오 -> 프레임으로 읽음 (3) / 평가 목적과 success rate 정의 (2) / 11/12, 4/12 계산 (2) / 편차 원인 (2) / 계층 내 편차 수치 쌍 (2) / 4계층 명시 (1).

**흔한 오답.** (a) success rate를 pass@k와 혼동. (b) 0.33을 "33번 중"으로 해석(12회 기준이므로 약 4회). (c) 학습 없이도 모든 task를 잘 푼다고 결론(colorization 0.08, segmentation 0.33이 반례). (d) 컬러화를 성공 사례로 서술(슬라이드는 0.08).

---

### 문제 4-3 (배점 15점)
**질문.** Chain-of-Frames(CoF)를 Chain-of-Thought(CoT)와 비교하고, maze 실험이 이 주장을 얼마나 지지하는지 비판적으로 평가하라. pass@k와 success rate의 차이를 쓰고 p = 0.2일 때 pass@1, pass@5, pass@10을 계산하라. 또 슬라이드 CoT 그림에서 27과 9가 무엇인지 설명하라.

**모범답안.**
1. CoT: LLM이 중간 단계를 텍스트 토큰으로 쓰며 순차 풀이. 입출력이 모두 텍스트라 한 단계의 답이 다음 단계 입력이 된다(26+35 = 61: 6+5=11, 올림 1, 2+3+1=6).
2. CoF: 비디오 모델이 프레임을 순차 생성하며 시공간 추론. 중간 단계가 토큰이 아니라 프레임이라는 점이 다르다. 이미지 모델은 한 장만 낸다.
3. 슬라이드 그림: 예시 풀이는 Roger 테니스공(답 11), 실제 질문은 cafeteria 사과(23-20+6 = 9). 표준 프롬프팅 출력 27(오답), CoT 출력 9(정답). 둘 다 사과 문제의 모델 출력.
4. Maze: 5x5, 7x7, 9x9, irregular. 프롬프트 "빨간 원이 흰 길을 따라 미끄러져 초록 원에서 멈춘다". Veo 3, Veo 2, Nano Banana(이미지), Gemini 2.5 Pro(I2T, T2T). 지표 Pass@k(k=1~10).
5. k=10 라벨 값: 5x5 Veo 3 78 / Nano 74 / Gemini T2T 92 / Veo 2 14; 7x7 Veo 3 38 / Nano 40 / T2T 72; 9x9 Veo 3 12 / Nano 22; irregular Veo 3 75 / 나머지 0.
6. 비판적 해석: 정사각 grid에서는 Nano Banana가 비슷하거나 높고(7x7 40 vs 38, 9x9 22 vs 12), ASCII 텍스트 입력 Gemini가 더 높다. 비디오 우위는 irregular(75 vs 0)에서 가장 뚜렷. 따라서 "image model보다 좋다"는 시공간 추론이 더 필요한 문제에서 성립한다고 쓰는 것이 안전. Veo 2는 작은 미로도 못 풀고, Veo 3는 multiple attempts의 이득을 본다.
7. success rate(p.9) = 12회 반복 성공 비율(평균). pass@k = k번 중 하나라도 성공한 비율.
8. (일) 독립이면 pass@k = 1-(1-p)^k. p=0.2: pass@1 = 0.20, pass@5 = 1-0.8^5 = 0.672, pass@10 = 1-0.8^10 = 0.893. 실제 시도는 독립이 아닐 수 있어 근사.

**채점 루브릭(15).** CoT/CoF 중간 단계 차이 (3) / 27, 9, 11의 정확한 구분 (2) / maze 설정 (2) / irregular 우위 + grid에서의 반례를 포함한 비판 (3) / success rate와 pass@k 구분 (2) / 0.672, 0.893 계산과 독립 가정 한계 (3).

**흔한 오답.** (a) 27을 Roger 문제의 답으로 서술. (b) "모든 미로에서 비디오가 압도"라고 단정. (c) pass@5를 5 x 0.2 = 1.0으로 계산(확률 단순 합산 오류). (d) pass@k 그래프가 오르는 이유를 모델이 학습해서라고 설명(여러 번 시도하는 설정 때문).

---

### 문제 4-4 (배점 15점)
**질문.** Veo 3 zero-shot의 한계 세 가지와 GenCeption의 대응을 설명하라. p.16 도식에서 어떤 부품이 frozen이고 어떤 부품이 학습되는지, dense와 sparse의 출력 경로 차이, "진짜 head-free는 아니다"의 의미를 논하라.

**모범답안.**
1. 한계(p.13): (a) 어느 프레임을 최종 output으로 쓸지 불명확, (b) native mask/depth/coordinate 출력 불가, (c) task-specific 대체 불가(성능 하락).
2. 구조(p.16): Input Video -> VAE Encoder(frozen) -> video tokens; Target Task 텍스트 -> Text Encoder(frozen) -> text tokens; Learnable Tokens(학습) -> 셋 모두 Pretrained DiT(학습, t=0, one forward pass)로. 출력 video tokens -> VAE Decoder(frozen) -> dense 결과 영상(normal, depth, foreground/open-world segmentation, DensePose, camera raymap). 출력 learnable tokens -> MLP(학습) -> 2D/3D keypoints, camera pose.
3. 대응 (a): single forward pass로 출력이 고정. (b): dense는 RGB 비디오 + 이미지 레벨 loss, sparse는 learnable token + MLP decoder로 정량적, discrete 값 출력. (c): post-training으로 DepthAnything V3, SAM3, VGGT Omega, Sapiens-2B 등과 비교해 대체로 좋은 쪽(p.20).
4. "하나의 아키텍처, 하나의 loss"를 표방하나 sparse용 MLP decoder가 추가되어 task-specific 요소가 남는다(발표자 의견, 녹취 14:27). sparse의 loss 종류는 확인 불가.
5. 남는 문제: 14B 비용(p.26).

| Veo 3 한계 | GenCeption 대응 |
|---|---|
| 프레임 선택 불명 | single forward pass |
| mask/depth/coordinate 불가 | dense = RGB + 이미지 loss, sparse = token + MLP |
| 대체 불가(성능) | post-training으로 SOTA급 |

**채점 루브릭(15).** 한계 3가지 (3) / 구조 블록과 frozen/학습 구분 (4) / single-pass와 t=0의 이유 (2) / dense vs sparse 경로 (3) / head-free 비판을 발표자 의견으로 구분 (2) / 비용 (1).

**흔한 오답.** (a) VAE와 text encoder도 학습된다고 서술(슬라이드 아이콘은 frozen). (b) GenCeption이 head가 전혀 없다고 서술. (c) t=0을 "시간 0초 프레임"으로 해석(슬라이드는 한 번 통과를 뜻하는 것으로 읽힘). (d) Veo 3를 파인튜닝했다고 서술(GenCeption은 Wan 2.1).

---

### 문제 4-5 (배점 15점)
**질문.** GenCeption이 "비디오 생성 사전학습은 재사용 가능한 spatio-temporal prior를 갖는다"를 뒷받침하는 실험 증거를 세 가지 이상 들고, 학습 데이터 구성과 data efficiency, backbone 표 수치를 포함해 설명하라. 증거의 한계도 쓰라.

**모범답안.**
1. 데이터(p.18): 다양한 label이 한꺼번에 있는 dataset은 만들기 어려워 Blender 합성 데이터만 100%, 한 scene에서 RGB, depth, normal, mask, pose, camera label 획득, 약 7,500 비디오("되게 적은 양"). 7.5K 비디오 = 0.9M 프레임(p.21).
2. 증거 1, data efficiency(p.20, 근사): Wan 14B(1.23M frames) AbsRel 약 0.07 vs DepthAnything V3(200M) 약 0.095. 200M/1.23M = 약 163배 적은 프레임. 단 VGGT Omega(600M)는 약 0.067로 비슷하거나 약간 낮다.
3. 증거 2, backbone(p.21, 같은 7.5K 비디오): 평균 AbsRel V-JEPA-H 0.281, VideoMAE V2-H 0.175, V2-G 0.154, Wan 2.1-S 0.122, Wan 2.1-L 0.093. 0.281/0.093 = 3.02배. 생성 백본이 표현학습 백본보다 낮은 오차.
4. 증거 3, 레이어 이전량(p.22): 0/8/16/24/32/40층(0/20/40/60/80/100%)을 이전. 이전할수록 loss가 빨리 떨어지고 scratch(0층)는 높게 머문다.
5. 증거 4, generalization(p.24): single human 합성 영상 학습 -> multiple instances, unseen categories(동물)에서 동작(정성 결과).
6. 한계: 모델 크기, 데이터, 사전학습이 섞여 "프레임 수/사전학습만의 효과"를 분리하지 못함; 그래프의 값은 눈으로 읽은 근사; generalization은 정량 수치 없음; p.22는 학습 loss 속도이며 최종 성능 증명은 아님.

**채점 루브릭(15).** Blender 100%, 7,500, 라벨 종류 (2) / 200M vs 1.23M 약 163배와 VGGT 단서 (3) / p.21 표 수치와 Wan > V-JEPA, VideoMAE (3) / p.22 레이어 이전 실험과 scratch 논리, 슬라이드 범례 단계(0~40) (3) / generalization (2) / 한계 인식 (2).

**흔한 오답.** (a) 레이어 이전을 10/20/40층 25/50/100%로 서술(슬라이드 범례는 0/8/16/24/32/40). (b) "Wan 14B가 모든 모델을 이긴다"(VGGT Omega 반례). (c) V-JEPA가 틀린 모델이라고 결론(이 조건의 ablation 결과일 뿐).

---

### 문제 4-6 (배점 18점)
**질문.** Joint training(Generalist)이 항상 이득이 아니라는 결과를 설명하고, 발표자의 한계 제기(계산 비용, RGB 출력의 한계, interface 통일)를 종합해 "비디오 모델이 vision foundation model의 해답인가?"를 논하라. 비용 수치와 표의 해석상 주의점을 포함하라.

**모범답안.**
1. 결과(p.23) 슬라이드 요약: Specialist-L -> Generalist-L에서 Depth 하락, Camera pose 하락, Foreground seg 향상, 3D keypoint 크게 하락.
2. 표 수치(읽을 수 있는 것): Depth Sintel AbsRel 0.130 -> 0.156(+20%), Goliath 0.008 -> 0.011, Camera ATE 0.050 -> 0.062(+24%), RPE-R 0.464 -> 0.485, Normals Hi4D 10.99 -> 11.47, 반면 Normals Sintel 29.7 -> 29.3(소폭 향상).
3. 주의: 표에서 Generalist의 3D keypoint(EMDB) 칸은 "~"이고 foreground seg Generalist 수치는 가려져 있어, 이 두 항목은 슬라이드 요약 글과 발표자 발언에 의존한다(확인 불가).
4. 해석: 발표자 추측은 3D keypoint가 RGB 레벨 task와 성격이 달라 gap이 커서 하락했다는 것(논문 확인 불가). (일) negative transfer.
5. 비용(p.26): SAM 약 1.1B vs Wan2.1 14B -> 14/1.1 = 12.7배(녹취 "거의 13배"). VRAM, 속도 문제. 속도는 발표자 기억에 근거해 확인 불가. "배보다 배꼽이 커진다".
6. RGB 한계: 모든 vision task의 출력을 RGB로 표현할 수 없어 token + MLP를 추가했지만 RGB task와 joint training하면 성능이 하락.
7. Interface 통일: NLP처럼 입출력 형태를 항상 같게 하려면 RGB 출력 video model로는 부족. 발표자의 대안은 reasoning + generation이 모두 가능한 모델(예: NVIDIA Cosmos 3): RGB 출력은 generation, 비RGB는 텍스트 reasoning에서.
8. 종합: 두 논문은 "비디오 생성 모델이 world prior를 가졌다"는 존재 증명이지만 효율(12.7배), 출력 표현, joint 간섭 때문에 NLP식 통일에는 미도달. 토론 부분은 발표자 의견임을 명시.

**채점 루브릭(18).** joint 결과 방향(향상 1, 하락 3) (3) / 표 수치 1~2개와 Normals Sintel 같은 예외 인식 (3) / "~" 칸의 한계 인식 (2) / 14/1.1 = 12.7배 (2) / RGB 한계와 sparse joint 하락 연결 (3) / interface 통일 비판과 Cosmos 3 대안 (2) / 발표자 의견과 슬라이드 사실 구분 + 균형 잡힌 결론 (2) / negative transfer 개념 (1).

**흔한 오답.** (a) 비용 12.7배를 "속도 12.7배 느림"으로 서술(파라미터 비율). (b) Generalist가 모든 task에서 하락한다고 서술(foreground seg는 향상, Normals Sintel은 소폭 향상). (c) Cosmos 3 대안을 슬라이드 사실로 단정(발표자의 생각).

---

### 문제 4-7 (신규, 배점 10점, 계산/해석형)
**질문.** (1) 정답 depth [2.0, 2.0, 3.3], 예측 [2.2, 1.5, 3.0]일 때 AbsRel을 구하라. (2) p.21 표에서 Wan 2.1-L(14B)의 평균 AbsRel이 V-JEPA-H 대비 몇 % 낮은가? (3) 어떤 task의 success rate가 0.5(12회 기준)일 때 pass@3(독립 가정)은?

**모범답안.**
1. 각 픽셀의 |예측-정답|/정답 = 0.2/2.0 = 0.10, 0.5/2.0 = 0.25, 0.3/3.3 = 0.0909. 평균 = (0.10+0.25+0.0909)/3 = 0.147.
2. 1 - 0.093/0.281 = 0.669 -> 약 67% 낮다 (3.02배 차).
3. 12회 중 6회 성공이므로 p=0.5. pass@3 = 1 - 0.5^3 = 0.875 (독립 가정, 근사).

**채점 루브릭(10).** (1) 정의와 계산 4점 / (2) 계산 3점 / (3) 계산과 독립 가정 언급 3점.
**흔한 오답.** AbsRel 분모에 예측값을 쓴다; "3.02배"와 "67% 낮다"를 혼동한다; pass@3 = 3 x 0.5로 계산.

---

# essay_05 (덱 05 World Models) - v2

> 태그: 무태그 = 슬라이드/전사, (일) 일반지식, (필자 추정). 교수의 시험 출제 언급은 전사에 없다. 배점/루브릭은 필자 설계이다. 수치는 Python 재계산.

## 문제 5-1 (12점) 정의, open/closed loop

**질문.** 이미지/비디오/월드 모델을 "무엇을 모델링하는가"로 비교하고, open loop와 closed loop의 차이를 도식(p11)과 수식, 예시로 설명하라. "무엇 x 언제" 표에서 월드 모델의 칸은?

**모범답안.**
1. 이미지 = 월드의 한 순간, 비디오 = 월드의 촬영본(일어남직한 일), 월드 모델 = 사용자 개입에 월드가 어떻게 변하는지(슬라이드: Text prompt + action -> video). 교수가 "정의는 사람마다 다르다"고 했으므로 "이 수업의 정의"라고 명시.
2. open loop: 텍스트, 포즈, 카메라, 액션 시퀀스 전체를 미리 넣어 모든 프레임을 한 번에(p11: all frames at once). 되돌아오는 경로 없음. (일) video = G(c, a_1..a_T).
3. closed loop: 모델이 frame t를 만들면 사용자가 보고 action a_t를 주고 frame t+1이 나옴(p11: the next condition depends on the frame just produced). (일) x_{t+1}=G(x_{<=t}, a_t).
4. 예: 물병("아직 안 넘어졌네요, 더 갑니다"), 페인트 롤러(1초 생성 후 다음 액션). 25프레임 클립: open은 호출 1회에 액션 25개 사전 입력, closed는 25번 왕복이며 중간에 액션 변경 가능 (일).
5. 표의 칸: per frame, closed loop 행의 dynamics(action). (슬라이드 p8은 이 행이 맨 위, p12 메모 "Part 2 ends here. Part 3 starts here.")
6. 구분 기준 추가: 액션 조건화 + 물리적 타당성(의자 영상에서 사람이 사라지는 예).

**루브릭.** 세 모델 대상 비교 3 / 정의의 가변성 1 / open-closed 시점과 되돌아오는 경로 4 / 표의 칸 2 / 예시 2.
**흔한 오답.** "closed loop = 프레임을 하나씩 만드는 것"만 쓰고 사용자 되먹임 누락(-2); 포즈 시퀀스 입력을 closed로 분류(-2); 표 칸을 once 행에 둠.

## 문제 5-2 (12점) 3요건과 시간 예산

**질문.** 인터랙티브 월드 모델의 3요건을 쓰고, full attention이 어떻게 이를 어기는지 논하라(교수가 설명한 부분과 해석을 구분). 16 fps 프레임당 예산과 함의를 계산하라.

**모범답안.**
1. 3요건(p13): Causal(frame t는 t+1을 못 봄), Real-time(약 16 fps, 아니면 인터랙티브 아님), Unbounded length inside a bounded context. 슬라이드 결론: Bidirectional (full) attention violates all.
2. 교수가 설명한 위반: causal(full은 모든 프레임이 서로를 봄, 판서 5프레임 [19:06]). 2, 3번 위반의 이유는 교수 설명이 없고 (일/필자 해석): 클립 전체를 한 번에 만들어 첫 반응이 늦고, N^2 비용과 고정 길이 학습으로 무한 길이가 어렵다.
3. 계산: 16 fps=62.5 ms, 25 fps=40 ms. 스텝 N=4이면 15.6 ms, N=8이면 7.8 ms (일).
4. 함의(일): 스텝 수를 줄여야 하며 CausVid, Self-Forcing(슬라이드 각주)이 그 방향이라는 것은 일반지식.
5. 길이(일): 600프레임에서 양방향 360,000쌍, causal 180,300쌍, 8프레임 창 4,800쌍 이하.
6. (일) KV cache는 causal에서만 가능, 교수는 언급하지 않음.

**루브릭.** 3요건 3 / causal 위반 설명 2 / 2,3번 위반 이유(해석 표시 포함) 2 / 62.5 ms와 스텝 예산 3 / 태그 구분 2.
**흔한 오답.** 16 fps를 "실시간의 정의"로 단정; 2,3번 위반을 교수 발언처럼 서술; unbounded를 메모리 무한으로 해석.

## 문제 5-3 (10점) causal mask 계산

**질문.** 5프레임에서 full/causal의 (query,key) 쌍 수를 구하고 N으로 일반화하라. p16 journey 행 [0.20, 0.16]의 재정규화를 계산하라. 슬라이드 값과의 차이를 해석하라.

**모범답안.**
1. full 25, causal 1+2+3+4+5=15, 막힌 칸 10. 일반화: N^2, N(N+1)/2, 막힌 칸 N(N-1)/2 (N=16: 256, 136, 120).
2. journey: 합 0.36 -> 0.556, 0.444 (슬라이드 0.55, 0.44는 버림으로 보임). starts: [0.20,0.16,0.16] -> 0.385, 0.308, 0.308 (슬라이드 0.38, 0.30, 0.31). with: 합 0.65 -> 0.277, 0.246, 0.246, 0.231.
3. one 행은 반올림 값으로 재현하면 0.222, 0.198, ... 이고 슬라이드는 0.21, 0.19, ... 이다. 슬라이드 숫자가 더 정밀한 원값에서 나왔고 행 합이 정확히 1이 아니다(필자 추정).
4. (일) 구현: softmax 전 -inf 마스킹, 또는 후 재정규화. 점수 [2,1,0.5]: [0.629,0.231,0.140]; 마지막을 가리면 [0.731,0.269].
5. 비디오에서는 토큰이 아니라 프레임 단위 마스크 [21:42].

**루브릭.** 25, 15 계산 3 / 일반화 2 / 재정규화 계산 3 / 슬라이드 차이 해석이나 방식 설명 2.
**흔한 오답.** causal 쌍을 10으로 계산(대각선 제외); 재정규화 없이 0.20, 0.16을 그대로 사용; 분모를 1로 가정.

## 문제 5-4 (15점) 학습/샘플링 불일치

**질문.** "Training condition != sampling condition"이 생기는 이유를 단계별로 설명하고, 오차 누적 모형으로 붕괴를 보여라. forcing과의 관계는?

**모범답안.**
1. 학습: 실제 비디오를 노이즈와 선형 보간해 샘플을 만들고, 2번 프레임은 1,2를, 3번은 1,2,3을 attend. 조건으로 쓰는 앞 프레임은 항상 진짜 데이터 (p17의 x^1, x^2 깨끗한 프레임).
2. 샘플링: 무작위 노이즈에서 생성한 첫 프레임을 조건으로 둘째를 생성. 교수: 생성된 프레임을 조건으로 해 본 적이 없다, "해본 적이 없는 짓을 자꾸 하게" [24:01].
3. 결과: 편차 위에 편차가 쌓여 "비디오가 부서진다".
4. 모형(일, 교수 수치 아님): e_t = e(1+r)^(t-1), e=0.02, r=0.05: t=10 0.031, t=20 0.050, t=50 0.218, t=100 2.505 (v1 값 0.215, 2.6은 오차).
5. forcing = 이를 해결하는 기술군(Teacher, Diffusion, Self forcing 등). 교수는 상세를 다음 주로 미뤘다 [25:14]. 이 덱의 범위는 원인까지.
6. (일) exposure bias.
7. causal은 필요조건이지만 충분조건이 아니다 [25:34].

**루브릭.** 학습 조건이 진짜 프레임 3 / 샘플링에서 생성 프레임 사용 3 / 누적 인과와 모형 4 / forcing의 위치와 범위 3 / (일) 표시와 exposure bias 2.
**흔한 오답.** 학습 때도 생성 프레임을 쓴다고 서술; forcing을 단일 기법으로 설명하며 세부를 지어냄; 오차 모형을 교수 발언으로 귀속.

## 문제 5-5 (15점) 피지컬 AI와 Cosmos 3

**질문.** 월드 모델이 피지컬 AI에 필요한 이유(p24)와 Cosmos 3의 통합 구조(Reasoner/Generator, p25)를 설명하라. 기존 3덩어리 구조와 비교하라.

**모범답안.**
1. 기존(p22): Perception(눈) -> Intelligence/Reason(뇌) -> Action(몸), Connection(신경계), 각각 별도 모델("Separate models?").
2. 필요성(p24): 현실 학습은 위험, 비쌈, 느림. 테슬라는 "돈이 많아서" 가능했다 [30:17]. 대안: 월드 모델 속 운전 비디오 + 액션을 데이터셋으로 [31:35]. 조건: 액션 조건화와 물리적 타당성(일).
3. Cosmos 3(p23): 5모달리티와 6클래스(VLM: T,I,V->T; Image gen: T->I; AV gen: T,I,V->video+audio; Policy: T,I,V->video+action; Forward dynamics: T,I,V,action->video; Inverse dynamics: T,video->action).
4. 구조(p25): AR subsequence(ViT+Language Tokenizer) = Reasoner, causal self-attn Attn(Q_AR,K_AR,V_AR); Diffusion subsequence(VAE, Audio, Action encoder, 노이즈 토큰) = Generator, full attn Attn(Q_DM,[K_AR;K_DM],[V_AR;V_DM]); Layer Norm -> Shared Multimodal Attention -> Layer Norm -> MLP를 L번; init from Reasoner. 교수는 세부를 생략.
5. (일/필자 해석) 이해는 AR+causal, 연속값 생성은 diffusion이 자연스럽고 K,V 공유로 생성이 이해 표현을 참조.
6. 포스트트레이닝(p27): T2I/I2V = 합성 데이터, Policy = 과제 특화, Interactive Environment(점선) = 학습 환경. 오픈소스이나 GPU 필요.

**루브릭.** 위험/비용/느림과 합성 대안 3 / 3덩어리 대비 2 / 모달리티와 클래스 3 / Reasoner-Generator attention과 init 4 / 포스트트레이닝 2 / 해석 표시 1.
**흔한 오답.** Generator도 causal이라고 서술; 두 모델을 독립이라고 서술; Inverse dynamics를 정방향으로 설명.

## 문제 5-6 (18점) 장기 일관성, 물리

**질문.** Minecraft 예의 원인과 p32 명시적 월드 표현(4모듈, 입출력, 루프), 일관성이 유지되는 이유, 물리적 타당성의 생성/평가 구분, p33 상태 제어를 논하라.

**모범답안.**
1. 문제(p31): 카메라를 올렸다 내리면 잔디밭이 사라짐 [37:40]. 원인(일): context 창 밖으로 사라짐, 명시적 월드 상태 없음.
2. p32: Init(컨트롤러, 카메라, 이미지) -> World Denoiser(월드 큐브 생성) -> Camera Model(카메라 결정) -> World Projection(월드를 카메라로 투영) -> Pixel Denoiser(이미지로 디코드) -> 출력이 위 순환 화살표로 되먹임. 예: 100x100x50 = 500,000 셀(교수의 "예를 들어").
3. 이유: 월드(상태)와 렌더링(관측)의 분리. 카메라가 돌아도 월드는 고정.
4. 출처 표기가 없고 한계는 확인 불가(필자 추정: 블록 세계 중심).
5. p30: 무거운 케틀벨은 쿠션을 누르고 종이는 구부러짐 [36:15]. 생성 쪽(물리적으로 말이 되게) / 평가 쪽(VideoPhy, Physics-IQ, PhyWorldBench, WorldScore, 상세는 08장).
6. p33 (wip): 초록 박스와 축으로 객체 상태를 움직이면 상호작용(불도저가 돌을 밂, 고양이 몸통만 끌어도 팔다리 이동, 가림 유지, 카메라 후 영속성). 방법론 세부는 강의에 없음.
7. 마무리 3성질: 액션에 맞는 영상, 액션-생성 순환, 물리적 타당성 [43:45].

**루브릭.** 문제와 원인 3 / 4모듈 순서와 입출력 5 / 분리의 이유 3 / 생성-평가 구분과 벤치마크 3 / 상태 제어 2 / 한계 인식과 태그 2.
**흔한 오답.** Init을 "초기 월드"로만 서술(실제는 컨트롤러+카메라+이미지); World Projection을 신경망이라고 단정; wip의 방법론을 지어냄.
