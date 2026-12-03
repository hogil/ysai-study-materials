
## 6. FLUX 응용과 열린 질문 (p43-p46)

### 6.1 FLUX (p43-p45)

![p43 FLUX.1 Kontext 예시: 컨텍스트 이미지 + 지시문 편집 결과](../textbook/figures/02_p43.png)

- 교수 (45:05~): "이거 덕분에 나온 게 FLUX라는 모델인데 요즘도 제일 잘 되는 이미지 모델 가운데 [하나]. 지난 시간에 기타 치는 거 손가락 잘 나오는 모델이 FLUX ... FLUX Dev라는 버전이 있고 **FLUX Kontext**라는 버전이 있어요." (전사 일부 훼손) Kontext는 기존 이미지를 입력해 편집/맥락 유지 생성(제품 이미지에 맞춰 장면 만들기 등)을 한다.
- 슬라이드 p43: FLUX.1 Context image(캐릭터가 여러 장면으로 반복 편집). p44: iterative instruction-driven editing(얼굴 가림 제거 -> 프라이부르크 거리 -> 눈 오는 날). p45: product photography(치마만 추출, 확대). (그림 세부는 원본 렌더 기준)
- 참고 (p57): [2506.15742] FLUX.1 Kontext: Flow Matching for In-Context Image Generation and Editing in Latent Space; github black-forest-labs/flux.
- 교수 코멘트: 이미지를 latent 공간에서 flow matching ("요즘 latent 이미지라고 부르는 ... 공간에서 flow matching이 된다") (47:45). latent = 픽셀보다 작게 압축된 이미지 표현 (일).
- 한계: "FLUX가 reflow를 사용한다"는 서술은 교수의 암시("이거 덕분에 나온")이며 FLUX 내부의 reflow 사용 여부는 슬라이드/전사에 확정 서술이 없다 -> 확인 불가. (일) FLUX/SD3 계열은 rectified flow(선형 보간) 학습 목적을 쓰는 transformer로 알려져 있다.
- 14:11 이후 마무리(전사 훼손): 교수가 FLUX 관련 그림/Kontext 요약 슬라이드로 정리하는 것으로 보이나 내용 `전사 불명`.

### 6.2 Discussion points (p46)
- 슬라이드: "2D is ok. How about images and videos? How straight are the flows? Error due to the reflow?"
- 교수 (47:45~49:46): 2D에서는 직선화가 잘 보이지만 이미지/비디오에서 정말 직선이 되는지, 그리고 reflow 과정의 **오차**가 있는지가 문제. "인터폴레이션을 벨로시티로 해서 모델을 배운 거니, 그 모델의 벨로시티를 따라서 만든 [쌍]이 실제 [분포]가 아닐 수도 있다" (49:19; 전사 훼손). -> §7로 이어진다.

---

## 7. Reflow의 한계: 분포 drift와 Conic Reflow (p47-p53) -- 교수 연구실 결과

교수 소개 (1:02:24): "엄청 메이저 업그레이드는 아니고 저희 연구실에서 연구했던 [업그레이드]." "리플로우 하다 보면 오차가 생길 수밖에 없어요"가 출발점이다.

### 7.1 문제: fake pair만 쓰면 target이 drift한다 (p47-p51)

![p47 Original Reflow가 target 분포를 drift시킨다](../textbook/figures/02_p47.png)

그림 읽기 (p47): (b) 1-Rectified flow learned by (X_0, X_1)(보라 X_0, 초록 X_1, 재배선 경로) -> "Re-wiring Z_1 = v(Z_0)" -> (c) Linear trajectory Z_t = tZ_1+(1-t)Z_0: 새 쌍의 끝점 Z_1(**빨강**)이 초록 X_1 군집과 겹치지 않고 어긋나 있어 "drifted!" -> (d) 2-Rectified flow learned by (Z_0, Z_1)도 "drifted!". 아래 문장: "Since 1-Rectified Flow cannot perfectly match the target distribution, Reflow using only **fake pairs** becomes biased toward generated samples."

- 개념 (교수 1:02:24~1:08:11): 1-rectified flow가 완벽하지 않으므로 생성 샘플 Z_1 = v(Z_0)는 실제 데이터 π_1과 약간 다르다(π_1'). reflow는 이 **가짜 쌍 (Z_0, Z_1)** 만으로 학습하므로 π_1'을 타겟으로 삼아 편향이 누적된다.

![p48 Distribution drift degrades the quality of full-step generation](figures/02_p48_hi.png)

그림 읽기 (p48): 위 줄 = 1-Rectified flow, 아래 줄 = Reflow 후 2-Rectified flow. 왼쪽 "1-step generation"(파랑 직선 화살표): reflow 전에는 X_0(보라)에서 쏜 화살표가 X_1 군집(초록) 위쪽 멀리 주황 마름모(생성 샘플)에 도착하지만, reflow 후에는 초록 군집 안에 도착 -> **"Boosting"**. 오른쪽 "Multi-step generation"(빨강 곡선): reflow 전에는 곡선이지만 초록 군집 안(주황 마름모)에 도착하는데, reflow 후에는 곡선이 펴졌지만 도착점이 군집 위쪽 바깥 -> **"Degradation!"**. 범례: Boosting 1-step generation quality (Blue), Degradation multi-step generation quality (Red), 주황 마름모 = Generated sample.
- 한 줄 요약: **reflow는 1스텝 품질을 올려 주지만, fake pair만 쓰면 많은 스텝으로 가도 타겟에 정확히 도착하지 못한다(분포가 이동).**

![p50 Reflow step이 늘수록 분포가 target에서 벗어남, KL divergence 증가](../textbook/figures/02_p50.png)

- p49 (확인): π_0/π_1/π_1' 도식과 Fake vs Real 재구성 이미지(similar/different). p50: 왼쪽 6개 2D 패널(1-~6-Rectified flow; 파랑 target, 분홍 Gaussian, 노랑 generated)에서 reflow 횟수가 늘수록 노랑 샘플이 파랑 target(두 개의 반달 모양)에서 어긋난다. 오른쪽 그래프 "KL Divergence over Reflow steps": reflow step 1에서 약 1.4, step 5에서 약 4.2, step 19에서 약 5.4 (눈금 근사, 완만한 증가, 일부 구간 정체). v1의 "step 1->19에서 1.4->5.5"는 근사치 표현이다.
- 교수 실험 설명 (1:05:20~1:06:36): (i) 실제 샘플을 flow를 따라 노이즈 쪽으로 역방향 적분했다가 다시 정방향 적분(재구성, reconstruction)해 보면 **fake 샘플은 거의 원래대로 돌아오지만 real 샘플은 많이 달라진다.** (ii) 달라진 정도가 reflow 단계가 올라갈수록 커진다. 1:07:07: reflow가 반복될수록 [재구성 오차가] 늘어나더라 [교정].
- Why (필자 설명, 일): fake pair만 학습하면 모델은 자기 출력 분포에서만 정확해지고, 실제 데이터 분포 위의 점에서는 속도를 학습한 적이 없어 오차가 생긴다 -> **학습 분포 불일치(distribution shift)**.
- 쉬운 비유 (일): 복사본을 복사하면 점점 번지는 것처럼, "모델이 만든 그림"을 정답으로 다시 학습하면 오차가 세대마다 누적된다.

### 7.2 Fake pair와 Real pair (p51)
- Fake pair: (Z_0, v_θ(Z_0)) := (Z_{0,F}, Z_{1,F}): 노이즈에서 모델로 생성한 이미지와 짝 (슬라이드: Generated Image).
- Real pair: (Z_{0,R}, X_1) := (v^{-1}(X_1), X_1): 실제 이미지 X_1을 역방향 ODE로 노이즈 쪽으로 보내 얻은 Z_{0,R}과 짝 (슬라이드: Real Image).
- 교수 설명 (1:08:11~1:09:41): 원래 reflow는 노이즈에서 시작해 생성한 샘플로만 짝을 만들었다. 실제 데이터를 반영하려면 real sample을 flow를 거꾸로 따라가 노이즈 쪽으로 보낸 점을 쓰되, 그 flow가 틀렸으니 그 자리에 **조금 섭동(perturbation)** 을 주어 (원 소스 근방) 짝을 만든다.

### 7.3 Conic Reflow (p52-p53)

![p52 Conic Reflow: fake pair loss와 conic 구조](../textbook/figures/02_p52.png)

![p53 Methods - Conic Reflow: (a) original reflow, (b) conic reflow와 수식](figures/02_p53_hi.png)

그림 읽기 (p53, 고해상도): 
- (a) Original reflow: 왼쪽 회색 구(Z_0 ~ N(0,I))의 빨강 점들(노이즈) -> 점선(fake pair) -> 오른쪽 주황 분포 Z_1(= V(Z_0)). 아래 빨강 곡선 화살표 + 회색 나비 모양 아이콘 = rectified flow 모델이 forward sampling으로 생성.
- (b) Conic reflow: 오른쪽 초록 분포 X_1(실제 데이터)에서 출발해 파랑 곡선(reverse sampling, 모델을 거꾸로)으로 구 위의 점 Z_{0,K}(V^{-1}(X_1))에 도달. 그 점 주변에 **원뿔(cone)** 이 그려져 있고(검정 화살표 = Perturbation) 원뿔 안의 다른 점들이 X_1과 짝(real pair, 파랑 점선)이 된다. 범례: Forward sampling(빨강 화살표), Fake pair(빨강 점선), Reverse sampling(파랑 화살표), Real pair(파랑 점선), Perturbation(검정 화살표), Rectified flow model(회색 나비).
- 수식: θ̂ = argmin_θ ∫_0^1 E[ w_t || X_1 - slerp(Z_{0,R}, ε, ζ) - v_θ( Conic(X_1, ε, ζ, t) ) ||^2 ] dt, Conic(X_1,ε,ζ,t) = tX_1 + (1-t) slerp(Z_{0,R}, ε, ζ), ε ~ N(0,I), ζ: Perturbation intensity via Slerp.

알고리즘 요약:
1. 실제 이미지 X_1을 학습된 flow의 역방향 ODE로 노이즈 쪽에 보내 Z_{0,R} = v^{-1}(X_1)을 얻는다.
2. 가우시안 ε을 뽑아 slerp(Z_{0,R}, ε, ζ)로 Z_{0,R} 근처(원뿔 안)의 노이즈 점으로 섭동한다. ζ = 섭동 세기.
3. 섭동한 소스점과 실제 X_1 사이를 선형 보간한 Conic(X_1,ε,ζ,t)에서, 정답 속도 X_1 - slerp(...)를 회귀한다 (real pair loss).
4. fake pair loss(p52: argmin_θ E || Z_{1,F} - Z_{0,F} - v_θ( tZ_{1,F} + (1-t)Z_{0,F} ) ||^2)와 **두 loss를 함께** 학습한다.

- 교수 (1:09:41~): "여전히 fake 쌍을 쓰되 real sample을 같이 쓰기 때문에 ... 두 가지 로스를 가져다가 모델을 학습시키니 잘 된다" [교정].
- 왜 섭동(원뿔)인가: 역방향으로 얻은 Z_{0,R}은 **틀린 flow로 구한 점**이라 그 자체가 부정확하다. 한 점이 아니라 그 주변 영역에서 다양한 소스점을 X_1에 이어 주면 부정확성에 강건해지고, 원뿔 영역 안의 많은 소스점이 하나의 실제 X_1으로 모이도록 학습된다 (필자 설명; 슬라이드에는 그림만).
- slerp (일): 구면 선형 보간. 고차원 가우시안 노이즈는 반지름 √d 구면 근처에 집중하므로, 단순 선형 보간으로 섞으면 구 안쪽으로 들어가 노이즈 분포 밖이 된다. 작은 수치 예(두 단위벡터 (1,0), (0,1), 중간): 선형 보간 (0.5,0.5)의 길이 0.707 vs slerp (0.7071,0.7071)의 길이 1.0. 지점 0.25에서도 선형 0.79, slerp 1.0. ζ가 slerp의 보간 비율과 정확히 어떻게 대응하는지는 슬라이드에 "Perturbation intensity via Slerp"라고만 있어 확인 불가.
- 이름 유래: 그림의 원뿔(cone)에서 따온 것으로 보이나 슬라이드/전사에 명시 없음 (필자 추정).
- 참고 (p57): [2510.25229] Balanced conic rectified flow.

#### 스스로 점검 (Q&A)
1. Q: fake pair만 쓰는 reflow가 왜 drift하나? A: 1-rectified flow의 출력 분포 π_1'이 실제 π_1과 달라, π_1'을 타겟으로 반복 학습하면 오차가 누적된다.
2. Q: reflow 후 1-step과 multi-step 품질은? A: 1-step은 개선(Boosting), multi-step은 악화(Degradation) (p48).
3. Q: conic reflow의 real pair는 어떻게 만드나? A: 실제 이미지를 역방향 ODE로 노이즈에 보내고 그 근처를 slerp로 섭동해 짝을 짓는다.

---

## 8. 평가 지표와 실험 (p54-p56)

### 8.1 Curvature와 IVD (p54-p55)

![p54 Curvature and Initial Velocity Delta (IVD)](figures/02_p54_hi.png)

그림 읽기 (p54, 고해상도):
- 왼쪽 Curvature: Z_0에서 Z_1로 가는 **빨강 곡선(실제 경로)** 과 **파랑 직선(Z_1 - Z_0, 이상적인 직선 방향)**. 곡선 위 초록 화살표는 각 시점의 순간 속도 Ż_t. 식 S(Z) = ∫_0^1 E||(Z_1 - Z_0) - Ż_t||^2 dt.
- 오른쪽 IVD: 같은 곡선과 직선, 하지만 **시작점의 초록 화살표 Ż_{t0} 하나만** 표시. 식 IVD(Z, t_0) = E||(Z_1 - Z_0) - Ż_{t0}||^2.
- **Curvature**: 전체 경로에서 순간 속도 Ż_t가 직선 방향 Z_1 - Z_0에서 평균적으로 얼마나 벗어나는가. 작을수록 직선. (강의에서 straightness와 같은 식)
- **IVD**: 한 시점 t_0(여기서는 시작 t_0=0)의 속도 편차만 본다. 슬라이드 정의는 일반 t_0이고 "시작점"이라는 해석은 교수 발언(1:10:46)이 지지한다.
- 교수 (1:10:46~1:12:27): "구부러진 정도는 ... 차이를 전부 평균 낸 것. ... 시작점에서의 구부러짐도 되게 중요한데, 시작점에서의 벨로시티를 따라서 **원 스텝 샘플**을 한다고 치면 엉뚱하게 도착하잖아요. 그러니 첫 번째 벨로시티가 정답에 가까워야 한다." (전사 일부 훼손) -> IVD는 **1스텝 생성 품질의 대리 지표**.
- Why: Euler 1스텝은 X_0 + u(X_0, 0)이므로 초기 속도만 맞으면 1스텝이 성공한다 (§5.9).

#### 작은 수치 예 (일; 재계산)
Z_0 = (0,0), Z_1 = (2,0)이면 직선 방향 Z_1 - Z_0 = (2,0). 시작 속도가 Ż_0 = (1,1)이면 IVD(한 샘플) = ||(2,0)-(1,1)||^2 = 1^2 + 1^2 = **2**. Euler 1스텝(h=1): (0,0)+(1,1) = (1,1) -> 정답 (2,0)에서 √2 ≈ 1.41 떨어진 곳. 시작 속도가 (2,0)이었다면 IVD = 0, 1스텝 도착점 (2,0)으로 정확. 단, IVD=0이어도 중간 경로는 휠 수 있다(시작 속도만 보므로, 일).

### 8.2 평가 지표 해석 주의
- p55: 학습이 진행될수록 conic reflow(Ours)의 curvature와 IVD가 baseline(원 reflow)보다 낮아지고, 2-rectified -> 3-rectified에서도 지속 개선된다 (그래프 판독, 정확한 값 `확인 불가`).

### 8.3 고해상도 실험 (p56; LSUN Bedroom 256x256)

![p56 High resolution dataset (LSUN-Bedroom 256x256): Euler 1-step, Euler 2-step, RK-45 결과와 지표표](figures/02_p56_hi.png)

그림 읽기 (p56, 고해상도): 왼쪽은 침실 이미지 격자. 각 solver(Euler 1-step / Euler 2-step / RK-45)마다 위가 Original(원 reflow), 아래가 Ours(conic). 오른쪽 표(Original / Ours):

| 항목 | Original | Ours (conic) |
|---|---|---|
| 1-step Euler FID | 139.98 | **26.54** |
| RK FID | 24.76 | **24.14** |
| 1-step Euler Precision / Recall | 0.0290 / 0.0220 | **0.4822 / 0.2274** |
| RK Precision / Recall | 0.4525 / 0.2386 | **0.4703 / 0.2388** |
| IVD | 1.1790 | **0.9103** |
| L2 recon (Fake / Real) | 0.0822 / 0.1147 | **0.0487 / 0.0405** |
| P-Recon L2 (Fake / Real) | 0.0820 / 0.1146 | **0.0486 / 0.0407** |
| ΔL2 recon / ΔP-recon | 0.0325 / 0.0326 | **0.0083 / 0.0079** |

- 용어: FID는 생성 이미지 분포와 실제 이미지 분포의 거리(낮을수록 좋음, 일). Precision/Recall은 품질/다양성 지표(높을수록 좋음, 일). Recon은 재구성 오차로 낮을수록 좋다.
- 읽기 (재계산): 1-step FID는 139.98 -> 26.54로 약 5.3배 개선. IVD는 1.1790 -> 0.9103으로 0.2687(약 22.8%) 감소. **Real** 재구성 오차는 0.1147 -> 0.0405로 약 2.8배 감소(fake보다 real에서 개선이 더 크다 = real 샘플에서의 drift를 줄인 것과 일치).
- **RK-45 표기 주의**: 슬라이드는 solver를 "RK - 45"(Runge-Kutta 계열의 RK45 solver 이름)로만 표기한다. 이것이 "NFE = 45"라는 근거는 슬라이드/전사에 없다 -> **NFE는 확인 불가** (v1의 "45 NFE" 표현은 근거 없는 해석이라 삭제). RK 행의 FID 24.76 -> 24.14는 multi-step에서 큰 열화가 없음을 보인다.
- 해석: conic reflow는 **1스텝 품질을 크게 개선**하면서 multi-step(RK) 품질이 떨어지지 않게 한다.
- 교수 (1:13:25): "대부분의 실험은 소규모 데이터셋에서 했는데 ... 침실도 있고 건물도 있고" (고해상도 실험 포함; 전사 훼손으로 세부 `전사 불명`).

---

## 9. Diffusion vs Flow matching 비교

| 항목 | Diffusion (DDPM/score) | Flow matching / Rectified flow |
|---|---|---|
| 학습 대상 | score ∇log p_t (슬라이드 p5: score matching) 또는 노이즈 예측 (일) | **속도 u_t(x)** (p11, p13) |
| 경로 | 휘어진/지터 경로 (p7) | 선형 보간 등 직선에 가까운 경로 (p8, p15) |
| 샘플링 | 역과정 SDE/ODE, 스텝 수 많음 (교수 예: 50스텝, 08:17) | ODE 적분, 스텝 수 적음; reflow로 1~소수 스텝 |
| 소스 분포 | 가우시안(고정) | 임의 분포 가능 (p22 사람->고양이) |
| 학습 손실 | 노이즈/스코어 회귀 | MSE(u^θ, X_1-X_0) (p15) |
| 시뮬레이션 필요 | 학습 시 불필요(일), 샘플링 시 필요 | 학습 시 불필요, 샘플링 시 필요 (p11 Cons) |
| 조건 생성 | classifier/CFG (p28) | 동일 아이디어를 속도에 적용 (p29) |
| 속도 vs 품질 | 스텝 줄이면 품질 하락 | 직선일수록 스텝 줄여도 정확 (교수 52:55) |
| 대표 모델 | Stable Diffusion 등 (일) | FLUX (교수 45:05), SD3, Movie Gen (p30) |

교수 발언 (Week2, 21:00): "디퓨전에서 시작해서 플로우 매칭까지 이론이 발전하면서 모델이 더 좋아졌는데요. 확산 모델과 플로우 매칭이 **수학적으로는 같은 놈이다**라는 수식을 풀고 싶은 마음이 들지만 (여러분들이 지칠 테니 안 합니다) 사실 그건 논문 본문에도 안 실려 있다" [교정]. -> 이 덱에서 DDPM과의 수식 동치 증명은 **다루지 않는다**.
- 일반 지식 (일): 가우시안 확률 경로를 쓰면 flow matching은 DDPM/VP, VE 확산과 같은 계열이 된다. DDPM의 x_t = √ᾱ_t x_data + √(1-ᾱ_t) ε는 가우시안 경로의 한 스케줄이고, 선형 보간 X_t = (1-t)X_0 + tX_1은 σ_t = 1-t, α_t = t인 가장 단순한 스케줄이다. 확산의 확률적 reverse SDE와 같은 주변 분포를 갖는 결정적 ODE(probability flow ODE)도 존재한다.

---

## 10. 교수 강조점과 시험 힌트 (전사 기반)

> 출제 범위/형식에 대한 교수의 직접 발언이 없는 항목은 "강조 정도"로만 읽을 것. 출제 단정은 하지 않는다.

| 강조 | 근거(전사) | 시사 |
|---|---|---|
| "플로우 베이스 모델 != 플로우 매칭" | Week3 01:07; 슬라이드 p3 | 구분 개념 (교수가 경고) |
| forward = 확산(퍼지기), reverse = 생성 | 02:12 | 용어 정의 |
| score = 확률이 올라가는 방향의 기울기 | 03:10 | 정의 |
| 확산은 경로가 휘어 스텝이 많이 필요, 목표는 직선 | 02:12, 08:17 | "왜 flow matching인가" |
| marginal / 주사위 예시 | 09:10 | marginal 개념 |
| 학습 = 속도 회귀, 샘플링 = ODE | 14:27, 26:11 | **핵심 요약 문장** |
| 조건 x_1(점 하나)로 조건부 flow를 만들고 평균하면 전체 flow | 20:08~25:25 | 이론 흐름 |
| FM loss = CFM loss 그래디언트 동일 | 25:25 | 결론만 |
| "이게 참 알아야 되는 중요한 사실이냐 하면 그렇지는 않고요" | 25:25 | **수학 유도는 덜 중요** (교수 발언) |
| FM도 완전 직선은 불가능 (교차) | 33:34, 36:08 | 이유 설명 |
| Reflow = 새 쌍 구성 -> cost 감소, 직선화 | 39:22~42:20 | 도식/절차 |
| marginal preservation: 들어가는 flow = 나오는 flow | 42:39~45:05 | 성질 |
| 직선화의 목적 = 적은 스텝에서도 정확 | 51:27~52:55 | **교수가 Q&A로 강조** |
| 교차 설명 "뚫고 간다"는 정확한 표현이 아니었다 | 53:37~54:36 | 교차를 물리적 장애로 외우지 말 것 |
| 조건 여러 개 가능, 같은 조건도 무작위 요인에 따라 결과 다름 | 57:24~57:57 | 조건부 생성의 성질 |
| 조건 쌍 준비는 "나중에 찾아보라" | 1:01:27 | 이 강의 범위 밖 |
| 데이터셋 준비가 중요하고 공개 안 하는 경우 많음 | 1:01:46 | 일반 코멘트 |
| Reflow 오차 -> 분포 drift (fake pair만 쓸 때) | 1:02:24~1:07:07 | 최신 연구, 개념 이해 |
| Curvature / IVD 정의 | 1:10:46~1:12:27 | 정의 서술 |

**퀴즈 방식**: Week2에서 교수는 "상대 평가는 퀴즈 3개를 나눠놨고 ... 막 엄청 거창하게 볼 거 아니고요. 수업을 잘 들으셨다면 금방 대답하실 수 있는" 간단한 문제라고 했다. 이 덱에 특정 문제가 출제된다는 직접 언급은 확인 불가. 이 표의 "시사"는 필자 해석이다.

---

## 11. 용어 정리

| 용어 | 뜻 |
|---|---|
| source / target | 쉬운 분포 p(X_0) / 데이터 분포 q(X_1) |
| coupling π_{0,1} | (X_0,X_1) 쌍의 결합분포 (임의, 독립 또는 reflow로 재구성) |
| probability path p_t | t ∈ [0,1]에서 p -> q로 이어지는 분포의 경로 |
| marginal | 조건/다른 변수를 적분해 없앤 분포 |
| flow ψ_t | x_0를 X_t로 옮기는 warping 함수 |
| velocity u_t(x) | dψ_t/dt = u_t(ψ_t(x)), 시간 미분 |
| conditional flow/velocity | 타겟 x_1(또는 y)이 주어졌을 때의 flow/속도 |
| CFM loss | 조건부 속도에 대한 MSE. FM loss와 그래디언트 동일 |
| rectified flow | 선형 보간 + 속도 회귀 + (재귀적) reflow |
| reflow | 학습된 flow로 (Z_0,Z_1) 쌍을 만들어 재학습 (k-rectified flow) |
| transport cost | E[c(Z_1-Z_0)], 이동 거리의 기대값 |
| straightness / curvature | S(Z) = ∫E\|\|(Z_1-Z_0)-Ż_t\|\|^2 dt |
| IVD | t_0(초기)에서의 속도 편차 |
| fake pair / real pair | 모델 생성 쌍 / 실 데이터 기반 쌍 |
| conic reflow | real pair + perturbation(slerp)을 함께 쓰는 reflow |
| NFE | 샘플링 때 네트워크 호출 횟수 (일) |
| CFG | classifier-free guidance, ũ = (1-w)u + w u(·\|y) |
| Midpoint / Euler / RK | ODE 수치 해법 (RK-45는 슬라이드 표기, NFE 불명) |
| FLUX (Kontext) | rectified flow 계열 이미지 생성/편집 모델 (교수 소개) |

---

## 12. 이 덱의 핵심 포인트 (복습 체크리스트)

1. **Flow-based(normalizing) model != flow matching**: 이름이 비슷하지만 다르다 (p3).
2. **확산 vs flow matching**: 확산은 score를 학습하며 경로가 휘어 스텝이 많이 필요, flow matching은 **속도**를 학습하며 경로가 더 직선 (p5, p7-8, p11).
3. **핵심 한 줄**: "양쪽 점을 샘플 -> 보간 -> 속도 회귀 -> 학습된 속도를 따라 ODE 적분" (교수 26:11). 학습식 X_t = (1-t)X_0 + tX_1, 정답 속도 X_1 - X_0, L = E||u^θ(X_t,t) - (X_1 - X_0)||^2.
4. **ODE와 flow의 관계**: dψ_t/dt = u_t(ψ_t) (미분 <-> ODE 풀기). 속도장이 p_t를 "generate".
5. **Marginal vs conditional**: 조건부(타겟 하나) flow를 평균해 marginal flow를 만든다; L_FM과 L_CFM의 **그래디언트가 같다**.
6. **왜 완전한 직선이 안 되는가**: 같은 (x,t)에 여러 쌍의 정답이 있어 평균 속도가 되기 때문. 수치: (2,-2), (2,2) -> (2,0), 최소 손실 4. 단 "뚫고 간다"식 표현은 교수가 정정한 표현이다 (53:37-54:36).
7. **Reflow**: 새 쌍 (Z_0,Z_1)로 재학습; transport cost 감소(삼각부등식, 재배선), 반복할수록 직선화, 각 t의 marginal 분포 보존 (p39-42).
8. **직선화의 목적**: 정확도/화질 향상이 아니라 **적은 스텝에서도 오차 없이 생성** (교수 52:55).
9. **Reflow의 약점**: fake pair만 사용하면 생성 분포가 타겟에서 drift해 multi-step 품질이 악화 (p47-50). **Conic reflow**는 real pair + perturbation으로 보완 (p52-53).
10. **지표**: Curvature(전체 경로의 직선 편차), IVD(초기 속도 편차, 1스텝 품질의 대리 지표). LSUN 1-step Euler FID 139.98 -> 26.54, RK-45 24.76 -> 24.14 (p56).
11. **Guidance**: ũ = (1-w)u(x) + w u(x|y) (p29); w=1이면 가이던스 없음, w>1 외삽.
12. **조건부 생성 Q&A**: 여러 조건 동시 사용 가능, 같은 조건이어도 무작위 요인으로 결과가 다름 (57:24-57:57); 조건 쌍 준비는 이 강의에서 미룸 (1:01:27).
13. **응용**: FLUX / FLUX.1 Kontext (p43-45), 이미지 변환(사람->고양이)은 소스 분포를 데이터로 바꿀 수 있어서 가능 (p22).
