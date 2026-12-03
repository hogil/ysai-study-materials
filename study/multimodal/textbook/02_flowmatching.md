# 02. Flow Matching / Rectified Flow

> 출처 덱: `Multimodal/Week3/flowmatching.pdf` (57p, NeurIPS 2024 튜토리얼 "Flow Matching for Generative Modeling" 기반 + rectified flow + 교수 연구실의 conic reflow).
> 주 강의: Week3 (2026-09-14). 보조: Week2 (09-07, 예고), Week7 (10-12, 복습).
> 표기: 태그 없음 = 강의/슬라이드, `(일)` = 일반 지식(내가 보충), `확인 불가` = 자료에 근거 없음.
> 전사는 CLOVA 자동 인식이라 오인식이 많다. 인용문은 문맥으로 교정했고, 교정 전 표현이 심하게 깨진 경우 `[교정]`으로 표기한다.

---

## 0. 한 장 요약

1. 생성 모델 목표: 샘플하기 쉬운 분포 p(예: 가우시안)에서 시작해 샘플하기 어려운 데이터 분포 q로 가는 함수를 학습한다.
2. 확산 모델은 그 경로가 구불구불(curved/jaggy)해서 샘플링에 네트워크를 수십~수천 번 호출해야 한다.
3. Flow matching은 시간 t에서의 **속도장(velocity field) u_t(x)** 를 학습하고, 샘플링은 ODE dX/dt = u(X,t)를 풀어 얻는다.
4. 가장 단순한 버전(= rectified flow의 학습식): X_t=(1-t)X_0+tX_1, 정답 속도 = X_1-X_0, 손실은 MSE 하나.
5. 그래도 경로가 완전한 직선은 아니다(교차 지점에서 속도가 평균됨). **Reflow**로 짝(coupling)을 다시 맺어 점점 직선화 -> 소수 스텝/1스텝 생성.
6. 그러나 reflow는 가짜 쌍(fake pair)만 쓰면 분포가 drift한다 -> **conic reflow**(실 샘플+섭동)로 보완. 평가 척도: curvature, IVD.

교수가 직접 한 요약(26:11): "딱 이해 [하실 것] ... 양쪽에서 샘플 해가지고 인터폴레이션 하고 [그걸로] 밸러시티를 학습 ... 그걸 배우고 나면 그 배워둔 밸러시티에 따라서 가면 데이터 샘플이 나오고, 이렇게 두 개만 기억을 하시면 핵심을 잘 가져가시는 [것]" (Week3, 26:11) -> **학습 = 쌍 샘플링+보간+속도 회귀, 생성 = 학습한 속도를 따라 적분**.

---

## 1. 배경: 확산 모델의 복습과 한계 (p3-p8)

### 1.1 Disclaimer: flow-based model != flow matching (p3)
- 슬라이드 p3: "Flow-based models != flow matching".
- 교수: "저번 학기에 플로우 베이스 모델이라는 걸 들어보신 분 계실 거예요. 노멀라이징 플로우 어쩌고저쩌고 그런 거 ... 걔네들이랑 플로우 매칭이랑 다릅니다. ... 설렁설렁 듣다 보면 '이게 아닌데' 하실 거예요" (Week3, 01:07).
- Why: normalizing flow는 가역 변환 + 야코비안 계산이 필요하고 likelihood를 정확히 계산한다. Flow matching은 속도장을 회귀(regression)로 학습하며 likelihood 계산 없이 학습한다(일). 이름이 같은 "flow"여서 혼동하기 쉽다는 경고.

### 1.2 Forward / Reverse 용어 (p4)
- 슬라이드 p4: dots = data sample, heatmap = probability distribution. reverse process = generative process, forward process = diffusion process.
- 교수: forward/reverse라는 말이 헷갈리므로 "퍼져나가는 프로세스 = diffusion process(데이터 -> 노이즈)", "노이즈에서 real sample 방향으로 가는 것 = generative process"로 외우라고 한다 (Week3, 02:12).
- 교수 지적: 확산 모델은 경로가 지터(jaggy)하고 구부러져 "배우기가 되게 어렵습니다" (02:12). 구부러진 경로는 이후 모든 논의의 문제의식이다.

### 1.3 Score matching (p5)
- 슬라이드 p5: "Diffusion model = Score matching. Direction toward high probability for having real samples".
- 교수 정의: score = "x라는 점이 존재할 확률(log density)을 올리는 방향의 기울기" (Week3, 03:10).
  - 수식(일): score s(x) = ∇_x log p(x). 이것을 신경망 s_θ로 근사해 학습하는 것이 score matching.
- Why 중요한가: 확산 모델은 노이즈 섞인 분포의 score를 학습해 "데이터 쪽으로 가는 화살표"를 얻는다. Flow matching은 score 대신 **속도 u**를 직접 학습한다는 점이 차이.

### 1.4 설정: source -> target (p6)
- 슬라이드 p6: 왼쪽 "easy-to-sample (source) distribution", 오른쪽 "data (target) distribution", 둘을 잇는 함수 Φ.
- 교수: "샘플하기 쉬운 분포(가우시안)에서 시작해 오른쪽 데이터 분포로 보내는 어떤 함수를 알아내는 게 생성 모델링" (Week3, 04:20; 복습 Week7 00:53).
- 모델 = 연속시간 Markov process (X_t), 0≤t≤1.
  - X_{t+h} <- Φ_{t+h|t}(X_t): 이전 시점 X_t에서 다음 시점 X_{t+h}로 가는 전이 (p7).
  - 소스에서 t=0, 타겟에서 t=1 (확산의 노이즈 레벨 인덱스와 반대 방향일 수 있음에 주의. 이 덱은 X_0=노이즈, X_1=데이터).

### 1.5 휘어진 경로 vs 직선 경로 (p7-p8)
- 슬라이드 p7 "Diffusion: curved/jaggy path", p8 "Flow: straight path".
- 교수가 든 비용 예시 (Week3, 08:17): 경로가 구부러져 있으면 스텝을 잘게 쪼개야 하고, 50스텝이면 "네트워크를 50번 태워야 된다". "대신 하고 싶은 게 소스에서 시작해서 방향을 한 번 알았으면 이대로 그냥 곱하기 50 해서 쭉 가는 것. 그래서 최대한 직선으로 만들고 싶은데 확산 모델은 그게 잘 안 됐습니다" (08:17).
- Why: ODE를 Euler로 풀 때 곡률이 크면 한 스텝의 직선 근사 오차가 커진다. 직선이면 속도가 상수이므로 1스텝에 정확하다 (아래 §4.3 수치 예).

---

## 2. Flow matching의 이론 뼈대 (p9-p16)

### 2.1 Marginal probability path (p9)
- 슬라이드 p9: "For frozen t, marginal distribution p_t over x should be preserved". X_t ~ p_t, p_0=p(소스), p_1=q(타겟). p -> p_t -> q로 이어지는 **분포의 경로**.
- 교수 비유(Week3, 09:10): 주사위(1~6)와 동전(앞/뒤)의 결합확률표에서 동전 앞면인 칸을 모두 합치면 1/2 = **marginalize**. "여기서는 시간을 고정해 두고 나머지 x에 대한 확률을 알아보는 걸 marginal." 각 t에서 p_t의 면적(적분)은 항상 1이어야 확률분포다.
- 교수 경고: "이게 중요한 설정" - 식을 자유롭게 써선 안 되고 p_t가 항상 유효한 분포가 되도록 설계해야 한다 (10:35).

### 2.2 Flow = warping psi_t (p10, p12)
- X_t = ψ_t(X_0), t∈[0,1], X_0 ~ p (슬라이드 p10/p12: "= jump X0 to Xt", ψ = Warping, X_0 = Source).
- 교수: "x_0는 소스 분포에서 뽑은 한 점이고 그 점을 어떤 워핑 함수로 t 시간에 대해 변환한다" (10:35). x_0에서 한 번에 X_t로 "점프"하는 형태.
- Markov 버전: X_{t+h} = ψ_{t+h|t}(X_t) (p12). 즉 "t에서 h만큼만 가는" 함수로 쓸 수도 있다.

### 2.3 Flow = Velocity (p11, p13)
- 관계식 (p11):  d/dt ψ_t(x) = u_t(ψ_t(x)).
  - Velocity -> Flow: ODE를 푼다(Solve ODE). Flow -> Velocity: 미분한다(Differentiate).
- 슬라이드 p11 강조: "We will use this!" (u_t 쪽). Pros: velocity는 **linear**. Cons: simulate to sample (샘플링은 ODE 시뮬레이션 필요).
- 교수: "이 벨로시티를 앞으로 수식 유도하는 데 다 쓸 겁니다" (13:10).
- "Velocity u_t **generates** p_t if X_t=ψ_t(X_0) ~ p_t" (p13): 속도장이 확률 경로를 만들어낸다는 뜻. 소스 분포에서 뽑은 점을 속도를 따라 보내면 각 t의 분포가 p_t가 된다.
- Why 속도인가: 속도는 시간 미분이라 국소(local) 방향 벡터이고, 정답을 만들기 쉽다(보간의 미분). 반면 ψ 자체나 p_t를 직접 모델링하기는 어렵다. (일)

### 2.4 Flow matching = 두 단계 (p13-14)
- 슬라이드: "Train a velocity u_t^θ generating p_t with p_0=p, p_1=q" / "Sample from X_0 ~ p". "We model velocity to sample."
- 교수 목표 서술(Week3, 14:27~16:02): 실제 속도 u_t(정답)와 모델 u_t^θ(네트워크)를 가깝게 학습 -> "샘플하기 쉬운 분포에서 데이터 샘플로 가는 속도를 다 알고 있으면 데이터 분포를 모델한 것과 똑같다".

### 2.5 샘플링 (p14)
- 식: d/dt X_t = u_t^θ(X_t), X_0 ~ p. "Use any ODE numerical solver. One that works well: **Midpoint**" (슬라이드).
- Euler: X_{t+h} = X_t + h·u_t^θ(X_t). Midpoint: 중간점에서 속도를 한 번 더 평가 (일).
- 교수: 이 ODE는 결정적(deterministic)이어서 같은 X_0에서는 같은 결과(확산의 SDE 샘플링과 다름) - 이 부분 직접 언급은 확인 불가, (일).

---

## 3. 가장 단순한 flow matching: 선형 보간 (p15-p20)

### 3.1 학습식 (p15)
- 소스 X_0 ~ p, 타겟 X_1 ~ q에서 **임의 짝(coupling)** (X_0,X_1) ~ π_{0,1}을 뽑는다(독립 짝이어도 됨: "Arbitrary coupling").
- 보간: X_t = (1-t)X_0 + tX_1.
- 시간 미분: d/dt X_t = X_1 - X_0 -> **정답 속도 u(x_t, t) = x_1 - x_0** (슬라이드 p15의 큰 글씨).
- 손실: E_{t,X_0,X_1} || u_t^θ(X_t) - (X_1 - X_0) ||^2.
- 교수는 슬라이드 좌측의 파이썬 코드를 짚었다 (Week3, 16:38~20:08): 2D 데이터(`make_moons`, noise 0.05)에서 샘플 256개, `x_t=(1-t)*x_0+t*x_1`, `dx_t = x_1-x_0`, `loss=MSE(flow(x_t,t), dx_t)`, 10000 iteration. 교수: "코드 이 부분에서는 ... 샘플을 256개를 하고 ... 실행 계산합니다. 이게 심플하게 뺄셈" [교정] (18:16~18:49).
  - 핵심: 학습에 ODE 시뮬레이션이 필요 없다 (simulation-free). 쌍을 뽑고 보간점에서 회귀만 하면 끝.
- 이 식은 Lipman et al.(2022), Liu et al.(2022, rectified flow), Albergo et al.(2022)에서 독립적으로 제안 (p15 하단 인용).

### 3.2 왜 이게 동작하는가: 조건부 flow로 전체 flow를 만든다 (p16-p18)
- 슬라이드 p16 "Why does it work? Build flow from conditional flows / Regress conditional flows".
- 교수의 핵심 설정(20:08): 이전에 말한 conditional generative model(레이블 조건)과 달리, 여기서 "컨디션"은 **타겟 점 하나 x_1**이다 ("컨디션이라는 게 ... 컨디셔널 제너레이티브 모델이랑은 조금 다르게 포지션으로 점 하나를 쓸 겁니다").
- 점 x_1 하나를 만들 때의 조건부 경로/속도 (p17-18):
  - X_t = ψ_t(X_0 | x_1) = (1-t)X_0 + t x_1
  - p_{t|1}(x|x_1): 조건부 확률 경로, u_t(x|x_1): 조건부 속도.
- 전체(marginal) 경로/속도는 x_1에 대해 평균:
  - p_t(x) = E_{X_1}[ p_{t|1}(x | X_1) ]
  - u_t(x) = E[ u_t(X_t | X_1) | X_t = x ]   (조건부 속도들의 **조건부 기대**)
- 교수 설명(21:53~23:42): 데이터 샘플 하나만 보고 만든 flow는 쉽다. 전체 데이터에 대해서는 그것들을 평균하면 된다. 그래서 "x_1을 열심히 뽑아서 평균내는 것"이 곧 전체 flow.

### 3.3 Marginalization trick (p19)
- 슬라이드 p19 정리(Theorem*): marginal velocity가 marginal probability path를 생성한다.
  - u_t(x) = E[u_t(X_t|X_1) | X_t=x],  p_t(x) = E_{X_1} p_{t|1}(x|X_1).
- Why: 조건부 flow 각각이 자기 조건부 확률 경로 p_{t|1}을 만든다 -> 가중 평균(연속 방정식의 선형성)으로 전체도 p_t를 만든다. (일: continuity equation ∂_t p + ∇·(p u)=0이 p, u의 곱 pu에 대해 선형이기 때문.)

### 3.4 FM loss vs CFM loss (p20)
- Flow Matching loss: L_FM(θ) = E_{t,X_t} || u_t^θ(X_t) - u_t(X_t) ||^2   (u_t는 marginal 속도 = 계산 불가능)
- Conditional FM loss: L_CFM(θ) = E_{t,X_1,X_t} || u_t^θ(X_t) - u_t(X_t | X_1) ||^2   (조건부 속도 = 계산 가능)
- **Theorem: ∇_θ L_FM = ∇_θ L_CFM** (손실 값은 상수만큼 다르지만 그래디언트가 같음).
- 교수(25:25): "나중에 트레이닝 할 때는 [위] 식으로 써도 되고 아래 식으로 써도 되고 ... 근데 이게 참 알아야 되는 중요한 사실이냐 하면 그렇지는 않고요." -> **증명/유도 자체는 시험 필수 암기가 아니라고 시사**(교수 톤). 단, "CFM을 쓰면 되는 이유 = 그래디언트 동일" 정도는 알아둘 것.
- Why 동일한가(일): L_CFM = L_FM + (θ에 무관한 상수). E[ ||u^θ - u(·|X_1)||^2 ]를 X_1에 대해 먼저 평균하면 최적해가 조건부 기대 E[u(·|X_1) | X_t=x] = marginal u가 된다 (MSE의 최소화자는 조건부 평균).

### 3.5 구체적 수치 예 (일; 계산은 내가 수행)

**예 1 (1D, 한 쌍).** X_0 = -1.0, X_1 = 3.0.
- 정답 속도 u = X_1 - X_0 = 3.0 - (-1.0) = 4.0 (모든 t에서 동일).
- t=0.25: X_t = (1-0.25)(-1.0) + 0.25(3.0) = -0.75 + 0.75 = 0.0. 목표 속도 4.0.
- t=0.5: X_t = 0.5(-1)+0.5(3) = 1.0. t=0.75: X_t = 0.25(-1)+0.75(3) = 2.0.
- 학습 샘플 하나 = (입력 x_t=0.0, t=0.25) -> (정답 4.0). 네트워크가 u^θ=3.0이라 출력하면 loss = (3.0-4.0)^2 = 1.0.

**예 2 (2D).** X_0=(-1,1), X_1=(1,-1): u=(2,-2). t=0.5에서 X_t=(0,0).
X_0'=(-1,-1), X_1'=(1,1): u'=(2,2). t=0.5에서 X_t'=(0,0). **같은 점·같은 시각에 속도가 (2,-2)와 (2,2)로 상충**한다 (이것이 §5의 교차 문제).
- MSE의 최적 예측 = 평균 = ((2+2)/2, (-2+2)/2) = (2,0). 이 값이 marginal velocity u_{0.5}((0,0)).
- 이때 손실의 최솟값(남는 분산) = 평균 제곱 편차 = ( (0)^2+(-2)^2 + 0^2+2^2 )/2 = 4 > 0. 즉 이 점에서는 완벽 피팅이 불가능하다.

### 3.6 고차원 확장과 image-to-image (p21-p22)
- 교수(26:53~29:29): 지금까지 그림은 2차원이지만 이미지(가로세로 20x20 등)나 더 큰 고차원 이미지에도 "똑같은 짓을 하면 잘 된다". 슬라이드 p21은 영상 슬라이드(shutterstock 영상, 픽셀 확대 이미지 = 이미지도 고차원 점). 정확한 설명 내용은 전사 훼손 -> 확인 불가.
- p22 (image-to-image translation): π_0 = 표준 가우시안 노이즈, π_1 = 고양이 얼굴 / π_0 = 사람 얼굴, π_1 = 고양이 얼굴. N=1,2,5,10,1000은 ODE 스텝 수.
  - 교수: 소스를 가우시안으로 잡는 이유는 "0을 중심으로 값을 샘플하기 쉬워서"일 뿐이고, 소스 자리에 **다른 데이터 분포(사람 얼굴)**를 둬도 학습 가능하다 -> 사람 얼굴 -> 고양이 얼굴 변환 (28:00~29:29).
  - Why: flow matching은 소스가 "샘플 가능한 임의 분포"이기만 하면 되므로 확산 모델(소스=가우시안 고정)보다 일반적이다.

---

## 4. 조건부 생성과 Guidance (p23-p30)

### 4.1 Conditional models (p24-p26)
- 목표: q(x_1 | y) 학습, y = 레이블(예 "Husky", Y ⊆ R^k) (p24).
- 조건부 경로/속도 (p25):
  - p_{t|Y}(x|y) = E_{X_1}[ p_{t|1}(x|X_1) | Y=y ]
  - u_t(x|y) = E[ u_t(X_t|X_1) | X_t=x, Y=y ]
- **하나의 네트워크로 모든 조건 학습** (p26): L_CFM(θ) = E_{t,(X_0,X_1,Y)~π_{0,1,Y}} || u_t(X_t|X_1) - u_t^θ(X_t | Y) ||^2, u_t^θ(x|y): [0,1]×R^d×R^k -> R^d. 즉 네트워크 입력에 레이블 y를 추가.
- 교수(30:33~32:18): 레이블별로 이미지를 모아 학습하면 되고, 조건을 입력으로 넣은 한 네트워크가 "허스키" 입력 시 허스키 쪽으로, "코기" 입력 시 코기 쪽으로 속도를 낸다. "컨디셔널 플로 매칭을 한 이유가 이거예요. 데이터 샘플로도 컨디셔닝할 수 있지만 레이블로도 할 수 있습니다" (30:33).

### 4.2 예시 (p27)
- Class conditioning(레이블 "Husky"), Inverse problems(super-resolution 64x64 -> 256x256), Text-to-image(프롬프트).
- 교수(32:18): 클래스 레이블, 저해상도 이미지(고해상도로 복원), 텍스트 등을 조건으로 쓸 수 있다.

### 4.3 Guidance: 확산 vs flow matching (p28-p30)
- 슬라이드 p28 (diffusion, score matching 쪽):
  - Classifier guidance: ∇ log p̃_{t|Y}(x|y) = ∇ log p_t(x) + w ∇ log p_{Y|t}(y|x)
  - Classifier-free guidance(CFG): ∇ log p̃_{t|Y}(x|y) = (1-w) ∇ log p_t(x) + w ∇ log p_{t|Y}(x|y)
- 슬라이드 p29-30 (flow matching, **Gaussian path**로 학습한 속도장 가정):
  - Classifier guidance: ũ_t(x|y) = u_t(x) + w b_t ∇ log p_{Y|t}(y|x)
  - **CFG: ũ_t(x|y) = (1-w) u_t(x) + w u_t(x|y)**
- 교수(32:54~33:13): 학생에게 "classifier-free guidance 안 배우셨어요? 편하게 ... 안 그러셔도 됩니다" 후 "예전 확산 모델에서 CFG 하던 걸 똑같이 하면 잘 됩니다"로 정리. 즉 **CFG 수식은 깊게 다루지 않음**(시험 직접 출제 가능성은 낮다고 판단, 근거: 교수가 설명 생략).
- 수치 예 (일): 2D 위치에서 무조건 속도 u(x)=(1,0), 조건부 속도 u(x|y)=(2,1), w=3이면
  ũ = (1-3)(1,0) + 3(2,1) = (-2,0)+(6,3) = (4,3). w=1이면 ũ=u(x|y)=(2,1) (가이던스 없음), w=0이면 (1,0)(무조건). w>1은 조건 방향으로 **외삽(extrapolation)**한다.
- Why: score와 속도가 Gaussian path에서는 선형 관계라서 score 기반 CFG 식이 속도에도 그대로 적용된다 (일). 이 덱은 이 관계식을 증명하지 않는다.
- 참고 문헌(p30): Guided Flows(Zheng 2023), Mosaic-SDF, Audiobox, Scaling Rectified Flow Transformers(SD3, Esser 2024), Movie Gen(Polyak 2024) 등 -> flow matching + CFG가 현대 모델의 표준이라는 암시.

---

## 5. Rectified flow: 직선성 문제와 reflow (p31-p42)

### 5.1 왜 직선이 필요한가 (p32)
- 슬라이드 p32 (Rectified flow 논문 Fig.4): 곡선 ODE 궤적은 iterative sampling(slow), 직선 ODE 궤적은 **one-step sampling(fast)**. "ODEs with straight trajectories admit fast simulation."
- 교수(08:17; 51:27 Q&A): 직선이면 큰 스텝으로도 정확히 도착한다.

### 5.2 Flow matching도 직선이 아니다 (p33)
- 슬라이드 p33: 선형 보간으로 학습했지만 학습된 u^θ가 만드는 궤적은 "Not straight!".
- 교수(33:34): "플로우 매칭도 여전히 조금 뽀글뽀글하긴 합니다. 완전히 일직선이라는 건 사실 불가능하다." (뽀글뽀글 = 구불구불)

### 5.3 Corner case: 다중 타겟 / 교차 (p34-p37)
- 슬라이드 p34: v(X_t,t)=X_1-X_0 인데 **이 값은 (X_0,X_1) 쌍이 정해져야 알 수 있는 값**이고, 네트워크 v_θ는 (X_t,t)만 입력받는다. "?"가 표시된 지점 = 서로 다른 쌍의 직선이 교차하는 곳.
- 2x2 군집 그림: 왼쪽 보라 2군집(위/아래), 오른쪽 빨강 2군집. 무작위 짝지음이라 위->아래, 아래->위 직선(파랑/초록)이 가운데서 X자로 교차한다 (p35 "(a) Linear interpolation X_t = tX_1+(1-t)X_0").
- 교수 설명(36:08~37:45): "가운데쯤에서는 위로 가는 벨로시티와 아래로 가는 벨로시티가 평균되면 오른쪽으로만 가야 되고 ... 그래서 이 벨로시티는 교차점에서 구분할 수 없고 [경로가] 도로 퍼집니다. 강물이 흘러가는 걸 생각해 주시면 돼요." -> 서로 다른 쌍이 같은 (x,t)를 지나면 u는 그 평균 하나뿐이므로, ODE로 따라가면 원래 짝과 다른 경로를 타게 된다.
- 수치(§3.5 예2): 교차점 (0,0), t=0.5에서 상충 속도 (2,-2)와 (2,2) -> 학습된 속도는 (2,0). ODE 궤적은 교차점에서 꺾이거나 휘어 **직선이 깨진다**.
- p36-37: rectified flow의 정의(논문 인용). "Given X_0~π_0, X_1~π_1, the rectified flow induced from (X_0,X_1) is an ODE dZ_t = v(Z_t,t)dt, which converts Z_0 from π_0 to Z_1 following π_1. The drift force v is set to drive the flow to follow the direction (X_1-X_0) of the linear path as much as possible, by solving a simple least squares regression problem: min_v ∫_0^1 E[ ||(X_1-X_0) - v(X_t,t)||^2 ] dt with X_t = tX_1+(1-t)X_0."
  - 즉 **rectified flow의 1단계 학습 = 앞 절의 선형 보간 flow matching과 동일한 식**.
  - 교수 표기: 슬라이드의 "Just flow matching?" 질문(p35-38) -> 답: 1-rectified flow = flow matching이지만 rectified flow의 진짜 핵심은 다음 단계 reflow.
  - 주의: 슬라이드 p15는 X_t=(1-t)X_0+tX_1, p34는 X_t=tX_1+(1-t)X_0로 쓰나 동일식.

### 5.4 1-rectified flow의 장단점 (p38)
- Good: **no crossing**(rectified flow의 ODE 궤적은 교차하지 않음), **reduced cost** compared to the original coupling (다음 페이지).
- Bad: iterative sampling (not straight yet).
- Why no crossing: ODE의 해는 (x,t)마다 속도가 하나로 정해지므로 두 궤적이 같은 (x,t)에서 만나면 이후 같은 경로가 된다. 따라서 학습된 flow의 궤적은 교차 대신 **재배선(rewire)**된다 (일: ODE 유일성). 교수: "서로 교차하지 않고 갈아타는 걸 보고 '재배선'이라 부르자" 정도 의미 (38:09).

### 5.5 Reflow (p39)
- 알고리즘(교수 40:34 + 슬라이드 p39):
  1. (X_0,X_1) 무작위 쌍으로 1-rectified flow 학습.
  2. 학습된 flow를 시뮬레이션: Z_0=X_0 -> Z_1 (ODE 적분).
  3. **새 쌍 (Z_0, Z_1)** 로 다시 선형 보간 + flow matching: Z_t = tZ_1 + (1-t)Z_0 -> 2-rectified flow.
  4. 반복 (k-rectified flow: Z^{k+1} = RectFlow((Z_0^k, Z_1^k))).
- 슬라이드 p39 그림: (b) Rectified flow(재배선, 교차 없음) -> (c) 새 짝의 선형 보간(평행한 짧은 선) -> (d) Rectified flow Z'_t(직선!).
- 교수(39:22): "처음 한 단계를 이렇게 하고 ... 왼쪽에서 출발해서 오른쪽에 도착한 [짝]을 새 페어로 쓰고, 그 새 페어로 다시 인터폴레이션을 만들어서 네트워크가 배우세요 하면 ... 거리가 훨씬 짧게 되어 있어요. 훨씬 더 직선이 되든지 구부러진 게 다 없어져야" (39:22~40:34).

### 5.6 Reflow의 성질 세 가지 (p40-p42)
**(1) Transport cost 감소 (p40).** Theorem 3.5: 모든 convex cost c에 대해 E[c(Z_1-Z_0)] ≤ E[c(X_1-X_0)].
- c(·)=||·||이면 두 점을 잇는 직선의 기대 길이 = 이동 비용.
- 증명 스케치(슬라이드): (a) 원래 교차하는 직선 -> (b) 단순히 **재배선**(길이 합 동일, "Just rewiring") -> (c~d) 교차하는 두 선분을 한 쌍씩 새로 연결하면 **삼각부등식**으로 합이 같거나 짧아진다. 부등호 순서: E||Z_0-Z_1|| ≤ (b) Length = (a) E||X_0-X_1||.
- 교수(40:34): "삼각형의 두 변의 합은 나머지 한 변보다 크다 ... 이 작업을 반복하면 코스트가 줄어든다."
- **수치 예 (일).** 4점: 소스 A(-1,1), B(-1,-1), 타겟 C(1,-1), D(1,1). 초기 쌍 A->C, B->D: 길이 각각 √(2²+2²)=2.828, 합 5.657. Reflow로 교차를 풀면 A->D, B->C: 길이 각각 2.0, 합 4.0 < 5.657. 비용 감소율 (5.657-4.0)/5.657 = 29.3%. 또한 이때 선분 AD, BC는 교차하지 않고 서로 평행 -> 속도장 충돌이 사라져 §3.5 예2의 상충 속도가 없어진다 (AD 속도 (2,0), BC 속도 (2,0)).

**(2) Straightness (p41).** k-rectified flow의 경로는 k가 커질수록 직선에 가까워진다. 그림 (a) Z^1: 구부러짐(curved) -> (b) Z^2 -> (c) Z^3: 직선(straight). 그래프 (d): Reflow step 대비 transport cost(초록), straightness(파랑)가 급감.
- 교수(41:?~42:20): "한 번 반복하면 또 정리되고 또 반복하면 정리되어서" (42:20)으로 반복 시 점점 직선화함을 강조.
- Straightness 정의 (p54, 논문 정의 일부): S(Z) = ∫_0^1 E[ ||(Z_1 - Z_0) - Ż_t||^2 ] dt. 0이면 완전한 직선(속도가 항상 Z_1-Z_0).

**(3) Marginal preserving (p42).** Theorem 3.3: (Z_0,Z_1)은 (π_0,π_1)의 coupling이며 **Law(Z_t) = Law(X_t), ∀t**. 즉 reflow로 짝은 바뀌어도 각 시각의 분포는 유지 -> Z_1의 분포 = X_1의 분포(타겟).
- 슬라이드 박스: "Flow in & out (선형 보간) = Flow in & out (rectified), ∀ time & location => Law(Z_t)=Law(X_t)".
- 교수(42:39~45:05): marginal preservation은 "그림으로 보면 이 공간 안에서 중간에 들어가는 flow와 나가는 flow가 똑같아서" (들어간 양 = 나간 양) 분포가 그대로이다. "식을 열심히 풀면 나오기도 하지만 그냥 개념을 잘 보시면" (43:45). -> 증명 암기보다 **"각 t의 분포가 보존된다"는 결론**을 기억.
- Why 중요: reflow 이론상 타겟 분포가 그대로 유지된다. 그러나 이는 **이상적(완벽 학습)**일 때의 보장이고, 실제로는 §6의 drift가 발생한다.

### 5.7 직선화의 목적: 속도 vs 품질 (학생 질문; 51:22~55:30)
- 학생 질문: "스트레이트하게 만드는 이유가 생성할 때 스텝을 줄이기 위함인가, 아니면 품질/정확도 면에서도 ... 큰 차이 없는지".
- 교수 답 ("아주 좋은 질문이에요", 51:27~52:55): 정답 속도를 만 번에 나눠 짧게 가면 오래 걸리지만 정확하다. 4스텝처럼 적은 스텝은 "특별한 걸 하지 않아도 그냥 빨라진다. 다만 많이 틀린 곳에 도착한다." 직선화는 "정확하게/화질 좋게"라기보다 **같은 4스텝으로도 오차 없이 도착하게 하는** 것. "똑같이 4번을 갔다고 쳐도 왼쪽(곡선)에서는 오차가 많죠, 오른쪽(직선)에서는 4번 만에 오차 별로 없이 잘 도착했을 거예요."
- 정리: **직선화 = 적은 스텝에서의 정확도 향상(= 속도 이득), 충분히 많은 스텝에서는 직선이든 아니든 정확하다.** (교수 취지)

### 5.8 수치 예: Euler 스텝과 직선성 (일; 숫자는 설명용)
- 직선(1단계 쌍, 속도 상수 4): X_0=-1.0, 속도 4, 1스텝(h=1): X_1^ = -1.0+1×4 = 3.0 (정확). 2스텝(h=0.5): x=-1+0.5×4 = 1.0 -> 1.0+0.5×4 = 3.0 (동일). **직선이면 스텝 수가 무관**하다.
- 곡선(설명용 가상): 진짜 속도가 t에 따라 u(t)=2+4t (적분 ∫_0^1 (2+4t)dt = 4)라 하자. X_0=-1.0, 정확해 X_1=3.0.
  - Euler 1스텝: -1+1×u(0)=-1+2=1.0 (오차 2.0).
  - Euler 2스텝(h=0.5): 첫 스텝 -1+0.5×2=0.0, 둘째 u(0.5)=4: 0+0.5×4=2.0 (오차 1.0).
  - Euler 4스텝(h=0.25): u(0)=2 -> -0.5; u(0.25)=3 -> 0.25; u(0.5)=4 -> 1.25; u(0.75)=5 -> 2.5 (오차 0.5).
  - 스텝이 늘수록 오차가 줄지만 직선(오차 0)에는 못 미친다. 이것이 "4스텝이면 곡선 쪽이 오차가 많다"(교수 52:55)의 정량적 모습.
- 무작위 쌍 -> 교차 평균속도의 한계 (§3.5): 1스텝 샘플링이 두 모드의 **중간(평균) 값**에 도착해버릴 수 있다 (일).

---

## 6. FLUX와 reflow의 한계 (p43-p56)

### 6.1 FLUX (p43-p45)
- 교수(45:05~): "이거 덕분에 나온 게 FLUX라는 모델인데 요즘도 제일 잘 되는 이미지 모델 가운데 [하나]. 지난 시간에 기타 치는 거 손가락 잘 나오는 모델이 FLUX ... FLUX Dev라는 버전이 있고 **FLUX Kontext**라는 버전이 있어요." Kontext는 기존 이미지를 입력해 편집/맥락 유지 생성(제품 이미지에 맞춰 장면 만들기 등).
- 슬라이드 p43: FLUX.1 Context image(새 캐릭터가 맥주, 두 마리 등 반복 편집). p44: iterative instruction-driven editing(얼굴 가림 제거 -> 프라이부르크 거리 -> 눈 오는 날). p45: product photography(치마만 추출, 확대).
- 참고(p57): [2506.15742] FLUX.1 Kontext: Flow Matching for In-Context Image Generation and Editing in Latent Space; github black-forest-labs/flux.
- 내용 중 "FLUX가 reflow를 사용한다"는 서술은 교수의 암시(rectified flow 덕분에 나온 모델)이며, FLUX 내부의 reflow 사용 여부는 슬라이드/전사에 확정 서술 없음 -> 확인 불가. (일: FLUX/SD3는 rectified flow(선형 보간) 학습 목적을 사용하는 transformer.)
- 교수 코멘트: 이미지를 latent 공간에서 flow matching ("요즘 latent 이미지라고 부르는 ... 공간에서 flow matching이 된다") (47:45).

### 6.2 Discussion points (p46)
- "2D is ok. How about images and videos? How straight are the flows? Error due to the reflow?"
- 교수(47:45~49:46): 2D에서는 직선화가 잘 보이지만 이미지/비디오에서 정말 직선이 되는지, 그리고 reflow 과정의 **오차**가 있는지가 문제. "인터폴레이션을 벨로시티로 해서 모델을 배운 거니, 그 모델의 벨로시티를 따라서 만든 [쌍]이 실제 [분포]가 아닐 수도 있다" (49:19).

### 6.3 Reflow가 target 분포를 drift시킨다 (p47-p51) -- 교수 연구실 결과
- 슬라이드 p47: "Since 1-Rectified Flow cannot perfectly match the target distribution, Reflow using only **fake pairs** becomes biased toward generated samples."
- 개념(교수 1:02:24~1:08:11): 1-rectified flow가 완벽하지 않으므로 생성 샘플 Z_1 = v(Z_0) (노란/주황)은 실제 데이터 π_1(초록)과 약간 다르다(π_1'). reflow는 이 **가짜 쌍 (Z_0, Z_1)**만으로 학습하므로 π_1'을 타겟으로 삼아 편향이 누적된다. "reflow를 하다 보면 오차가 생길 수밖에 없다" (1:02:24).
- p48: 
  - 1-step 생성 품질은 reflow 후 **개선(Boosting, 파랑)**. 
  - 반면 multi-step(full-step) 생성 품질은 **Degradation(빨강)**: 2-rectified flow가 생성 샘플(주황 마름모) 쪽으로 치우쳐 실제 X_1 군집에서 벗어난다.
- p49-50: reflow 스텝이 늘수록 생성 샘플이 target에서 멀어짐. KL divergence(실 데이터 분포 대비)가 reflow step 1 -> 19에서 약 1.4 -> 5.5로 증가 (p50 그래프; 정확한 값은 그래프 눈금 근사).
- 교수 실험 설명(1:05:20~1:06:36): (i) 실제 샘플을 flow를 따라 노이즈 쪽으로 역방향 적분했다가 다시 정방향 적분(재구성, reconstruction)해 보면 fake 샘플은 거의 원래대로 돌아오지만 **real 샘플은 많이 달라진다.** (ii) 달라진 정도가 reflow 단계가 올라갈수록 커진다.
  - 교수 언급(1:07:07): "커리큘럼으로 활용을 할수록 [reflow가 반복될수록] ... [재구성 오차가] 늘어나더라" [교정].
- Why: fake pair만 학습하면 모델이 "자기 출력" 분포에만 정확해지고, 실제 데이터 분포 위의 점에서는 속도를 학습한 적이 없어 오차가 생긴다. 즉 **학습 분포 불일치(distribution shift)**. (일)

### 6.4 Fake pair와 Real pair (p51)
- Fake pair: (Z_0, v_θ(Z_0)) := (Z_{0,F}, Z_{1,F}) - 노이즈에서 모델로 생성한 이미지와 짝. 
- Real pair: (Z_{0,R}, X_1) := (v^{-1}(X_1), X_1) - 실제 이미지 X_1을 역방향 ODE로 노이즈 쪽으로 보내 얻은 Z_{0,R}과 짝 (Z_{0,K}(V^{-1}(X_1)) 표기).
- 교수 설명(1:08:11~1:09:41): 원래 reflow는 노이즈에서 시작해 생성한 샘플로만 짝을 만들었다. 실제 데이터를 반영하려면 real sample을 flow를 거꾸로 따라가 노이즈 쪽으로 보낸 점을 쓰되, 그 flow가 틀렸으니 그 자리에 **조금 섭동(perturbation)**을 주어 (원 소스 근방) 짝을 만든다.

### 6.5 Conic Reflow (p52-p53) -- 교수 연구실 방법
- 아이디어: fake pair 손실(원래 reflow)과 **perturbation 기반 real pair 손실**을 함께 학습.
- Fake pair 손실 (p52):  argmin_θ E || Z_{1,F} - Z_{0,F} - v_θ( tZ_{1,F} + (1-t)Z_{0,F} ) ||^2.
- Real pair 손실 (p53):  θ̂ = argmin_θ ∫_0^1 E[ w_t || X_1 - slerp(Z_{0,R}, ε, ζ) - v_θ( Conic(X_1, ε, ζ, t) ) ||^2 ] dt,
  - Conic(X_1,ε,ζ,t) = tX_1 + (1-t) slerp(Z_{0,R}, ε, ζ), ε ~ N(0,I), ζ = Slerp를 통한 **perturbation intensity**.
  - slerp = spherical linear interpolation(구면 선형 보간). 고차원 가우시안 노이즈는 반지름이 √d인 구면 근처에 집중하므로 선형 보간이 아닌 구면 보간으로 섭동하면 노이즈 분포 위에 머문다 (일). 슬라이드 그림에서 소스 구(sphere)에서 "원뿔(cone)" 모양 영역으로 섭동을 주는 것이 "conic"이라는 이름의 유래(그림 기반, 정확한 이름 유래 서술은 확인 불가).
- 교수(1:09:41~): "여전히 fake 쌍을 쓰되 real sample을 같이 쓰기 때문에 ... 두 가지 로스를 가져다가 모델을 학습시키니 잘 된다" [교정].
- 참고(p57): [2510.25229] Balanced conic rectified flow.

### 6.6 평가 지표: Curvature와 IVD (p54-p55)
- **Curvature** (p54): S(Z) = ∫_0^1 E[ ||(Z_1 - Z_0) - Ż_t||^2 ] dt. 전체 경로에서 순간 속도 Ż_t가 직선 방향 Z_1-Z_0에서 평균적으로 얼마나 벗어나는가. 작을수록 직선.
- **Initial Velocity Delta (IVD)** (p54): IVD(Z, t_0) = E[ ||(Z_1 - Z_0) - Ż_{t_0}||^2 ], 즉 **시작 시점 t_0=0 의 속도**만 본 편차.
- 교수(1:10:46~1:12:27): "구부러진 정도는 ... 차이를 전부 평균 낸 것. ... 시작점에서의 구부러짐도 되게 중요한데, 시작점에서의 벨로시티를 따라서 **원 스텝 샘플**을 한다고 치면 엉뚱하게 도착하잖아요. 그러니 첫 번째 벨로시티가 정답에 가까워야 한다." -> IVD는 **1스텝 생성 품질의 대리 지표**.
- Why: Euler 1스텝은 X_0 + u(X_0,0)이므로 초기 속도만 맞으면 1스텝이 성공한다 (§5.8: 1스텝 결과 = x0 + u(0)).
- p55: 학습이 진행될수록 conic reflow(Ours)의 curvature와 IVD가 baseline(원 reflow)보다 낮아지고, 2-rectified -> 3-rectified에서도 지속 개선 (그래프 판독).

### 6.7 고해상도 실험 (p56; LSUN Bedroom 256x256)
- 표 판독(원래 reflow / conic reflow): 
  - 1-step Euler FID **139.98 -> 26.54**, RK(Runge-Kutta, 45 NFE로 표기) FID **24.76 -> 24.14**. Precision 1-step 0.0290 -> 0.4822, Recall 0.0220 -> 0.2274.
  - IVD 1.1790 -> **0.9103**. Reconstruction 오차 L2 0.0822 -> 0.0487 등.
- 해석: conic reflow는 **1스텝 품질을 크게 개선**하면서 멀티스텝(RK) 품질 저하를 막는다.
- 교수(1:13:25): "대부분의 실험은 소규모 데이터셋에서 했는데 ... 침실도 있고 건물도 있고" (고해상도 실험 포함). 전사 훼손 -> 세부 확인 불가. 교수 평가: 이것은 "엄청 메이저 업그레이드는 아니고 저희 연구실에서 연구했던 업그레이드" (1:02:24)라고 겸손하게 소개.

---

## 7. Diffusion vs Flow matching 비교

| 항목 | Diffusion (DDPM/score) | Flow matching / Rectified flow |
|---|---|---|
| 학습 대상 | 노이즈 ε 또는 score ∇log p_t (슬라이드 p5: score matching) | **속도 u_t(x)** (p11, p13) |
| 경로 | 확률적 forward 과정, 휘어진/지터 경로 (p7) | 선형 보간 등 직선에 가까운 경로 (p8, p15) |
| 샘플링 | 역과정(SDE/ODE) 수십~수천 스텝 | ODE 적분, 스텝 수 적음; reflow로 1~소수 스텝 |
| 소스 분포 | 가우시안(고정) | 임의 분포 가능 (p22 사람->고양이) |
| 학습 손실 | 노이즈/스코어 회귀 | MSE(u^θ, X_1-X_0) (p15) |
| 시뮬레이션 필요 | 학습 시 불필요(일), 샘플링 시 필요 | 학습 시 불필요, 샘플링 시 필요 (p11 Cons) |
| 조건 생성 | classifier/CFG (p28) | 동일 아이디어를 속도에 적용 (p29-30) |
| 속도 vs 품질 | 스텝 줄이면 품질 하락 | 직선일수록 스텝 줄여도 정확 (교수 52:55) |
| 대표 모델 | Stable Diffusion 등(일) | FLUX, SD3(일), Movie Gen (p30) |

교수 발언(Week2, 21:00): "디퓨전에서 시작해서 플로우 매칭까지 이론이 발전하면서 모델이 더 좋아졌는데요. 확산 모델과 플로우 매칭이 **수학적으로는 같은 놈이다**라는 수식을 풀고 싶은 마음이 들지만(여러분들이 지칠 테니 안 합니다) 사실 그건 논문 본문에도 안 실려 있다" [교정]. -> 이 덱에서 DDPM과의 수식 동치 증명은 **다루지 않는다**.
- 일반 지식(일): 가우시안 확률 경로를 쓰면 flow matching은 DDPM/VP, VE 확산과 같은 계열이 된다. 예: DDPM의 x_t=√ᾱ_t x_data + √(1-ᾱ_t) ε는 flow matching의 "가우시안 경로" 중 한 스케줄이고, 선형 보간 X_t=(1-t)X_0+tX_1은 σ_t=1-t, α_t=t인 가장 단순한 스케줄이다. 확산의 확률적 reverse SDE와 같은 주변 분포를 갖는 결정적 ODE(probability flow ODE)도 존재한다.

---

## 8. 교수 강조점과 시험 힌트 (전사 기반)

| 강조 | 근거(전사) | 시사 |
|---|---|---|
| "플로우 베이스 모델 != 플로우 매칭" | Week3 01:07; 슬라이드 p3 | 구분 개념 문제 가능 |
| forward/reverse 용어: forward=확산(퍼지기), reverse=생성(노이즈 제거) | 02:12 | 용어 정의 |
| score = 확률이 올라가는 방향의 기울기 | 03:10 | 정의 |
| 확산은 경로가 휘어져 많은 스텝 필요, 목표는 직선 | 02:12, 08:17 | "왜 flow matching인가" 서술형 |
| marginal / 주사위 예시 | 09:10 | marginal 개념 |
| 학습=속도 회귀, 샘플링=ODE | 14:27, 26:11 | **핵심 요약 문장** |
| 조건 x_1(점 하나)로 조건부 flow를 만들고 평균하면 전체 flow | 20:08~25:25 | 이론 흐름 (유도는 간략) |
| FM loss = CFM loss 그래디언트 동일 | 25:25 | 결론만 암기 |
| "이게 참 알아야 되는 중요한 사실이냐 하면 그렇지는 않고요" | 25:25 | **수학 유도는 덜 중요** |
| FM도 완전 직선은 불가능 (교차) | 33:34, 36:08 | 이유 설명형 |
| Reflow = 새 쌍 구성(재배선) -> cost 감소, 직선화 | 38:09~42:20 | 서술형/도식 |
| marginal preservation: 들어가는 flow = 나오는 flow | 42:39~45:05 | 성질 |
| 직선화의 목적 = 적은 스텝에서도 정확 | 51:27~52:55 | **교수가 Q&A로 강조** |
| Reflow 오차 -> 분포 drift (fake pair만 쓸 때) | 1:02:24~1:07:07 | 최신 연구, 개념 이해 |
| Curvature / IVD 정의 | 1:10:46~1:12:27 | 정의 서술 |
| 데이터셋 준비가 중요하고 공개 안 하는 경우 많음 | 1:01:46 | 일반 코멘트 |

**퀴즈 방식**: Week2(00:xx)에서 교수는 "상대 평가는 퀴즈 3개를 나눠놨고 ... 막 엄청 거창하게 볼 거 아니고요. 수업을 잘 들으셨다면 금방 대답하실 수 있는" 간단한 문제라고 했다 (Week2 L11-12). 이 덱에 특정 문제가 출제된다는 직접 언급은 확인 불가.

---

## 9. 용어 정리

| 용어 | 뜻 |
|---|---|
| source / target | 쉬운 분포 p(X_0) / 데이터 분포 q(X_1) |
| coupling π_{0,1} | (X_0,X_1) 쌍의 결합분포 (임의, 독립 또는 reflow로 재구성) |
| probability path p_t | t∈[0,1]에서 p -> q로 이어지는 분포의 경로 |
| marginal | 조건/다른 변수를 적분해 없앤 분포 (시간 고정 x에 대한 분포) |
| flow ψ_t | x_0를 X_t로 옮기는 warping 함수 |
| velocity u_t(x) | dψ_t/dt = u_t(ψ_t(x)), 시간 미분 |
| conditional flow/velocity | 타겟 x_1(또는 y)이 주어졌을 때의 flow/속도 |
| CFM loss | 조건부 속도에 대한 MSE. FM loss와 그래디언트 동일 |
| rectified flow | 선형 보간 + 속도 회귀 + (재귀적) reflow |
| reflow | 학습된 flow로 (Z_0,Z_1) 쌍을 만들어 재학습 (k-rectified flow) |
| transport cost | E[c(Z_1-Z_0)], 이동 거리의 기대값 |
| straightness / curvature | S(Z)=∫E||(Z_1-Z_0)-Ż_t||^2 dt |
| IVD | t_0(초기)에서의 속도 편차 |
| fake pair / real pair | 모델 생성 쌍 / 실 데이터 기반 쌍 |
| conic reflow | real pair + perturbation(slerp)을 함께 쓰는 reflow |
| NFE | 샘플링 때 네트워크 호출 횟수 (일) |
| CFG | classifier-free guidance, ũ=(1-w)u+wu(·|y) |
| Midpoint / Euler / RK | ODE 수치 해법 |
| FLUX (Kontext) | rectified flow 계열 이미지 생성/편집 모델 |

---

## 10. 이 덱의 시험 포인트

1. **Flow-based(normalizing) model != flow matching**: 이름이 비슷하지만 다르다 (p3).
2. **확산 vs flow matching**: 확산은 score를 학습하며 경로가 휘어 스텝이 많이 필요, flow matching은 **속도**를 학습하며 경로가 더 직선 (p5, p7-8, p11).
3. **핵심 한 줄**: "양쪽 점을 샘플 -> 보간 -> 속도 회귀 -> 학습된 속도를 따라 ODE 적분" (교수 26:11). 학습식 X_t=(1-t)X_0+tX_1, 정답 속도 X_1-X_0, L = E||u^θ(X_t,t)-(X_1-X_0)||^2.
4. **ODE와 flow의 관계**: dψ_t/dt = u_t(ψ_t) (미분 <-> ODE 풀기). Velocity u_t가 p_t를 "generate"한다는 의미.
5. **Marginal vs conditional**: 조건부(타겟 하나) flow를 평균해 marginal flow를 만든다; L_FM과 L_CFM의 **그래디언트가 같다**. (수학 유도는 교수가 "중요하진 않다"고 함.)
6. **왜 완전한 직선이 안 되는가**: 무작위 짝의 직선이 교차하는 지점에서 상충하는 속도가 평균된다 (p34-37; 수치 예 (2,-2),(2,2) -> (2,0)).
7. **Reflow 절차와 성질**: 새 쌍 (Z_0,Z_1)로 재학습; transport cost 감소(삼각부등식, 재배선), 반복할수록 직선화, 각 t의 marginal 분포 보존(p39-42).
8. **직선화의 목적**: 정확도/화질 향상이 아니라 **적은 스텝(1스텝)에서도 오차 없이 생성** (교수 Q&A 52:55).
9. **Reflow의 약점(drift)**: fake pair만 사용하면 생성 분포가 타겟에서 벗어나 multi-step 품질이 악화 (p47-50). **Conic reflow**는 real pair + perturbation으로 보완 (p52-53).
10. **지표**: Curvature(전체 경로 직선 편차), IVD(초기 속도 편차, 1스텝 품질 지표). LSUN 1-step Euler FID 139.98 -> 26.54 (p56).
11. **Guidance**: flow matching CFG = ũ=(1-w)u(x)+w u(x|y) (p29-30); w=1이면 가이던스 없음, w>1 외삽.
12. **응용**: FLUX / FLUX.1 Kontext (이미지 생성·편집), 이미지 변환(사람->고양이)은 소스 분포를 데이터로 바꿀 수 있어서 가능 (p22, p43-45).
