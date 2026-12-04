## 10. Conic reflow: 진짜 이미지의 역변환과 그 주변을 함께 감독한다 (슬라이드 p52-p53)

9절의 문제를 정리하면 "reflow의 정답이 모두 가짜 샘플이라 실제 분포에서 이탈한다"이다. conic reflow의 해법은 한 문장이다. **실제 이미지를 역방향 ODE로 노이즈 쪽에 보내 얻은 점(과 그 주변)을 소스로 하고, 정답은 그 실제 이미지로 두어 학습하되, 원래의 가짜 쌍 손실도 함께 쓴다.** 이 절은 그 식과 설계 선택의 의미를 단계별로 푼다.

![p52 Methods - Conic Reflow: (a) Original reflow, (b) Conic reflow, 그리고 fake pair의 손실식](figures/02_p52.png)

### 10.1 p52: 원래의 reflow(가짜 쌍)의 손실

슬라이드 p52의 제목은 "Methods - Conic Reflow"이다. 위 큰 그림은 두 패널이다. **(a) Original reflow**(빨간 테두리 상자로 강조): 왼쪽 구(`Z_0 ~ N(0, I)`)의 빨간 점들이 점선으로 오른쪽 주황 분포 `Z_1 (= V(Z_0))`의 점들과 이어지고, 아래 빨간 곡선 화살표와 회색 나비 모양 아이콘(rectified flow 모델)이 있다. **(b) Conic reflow**는 흐리게 처리된 오른쪽 패널(실제 이미지 `X_1` 쪽 초록 분포, 파란 곡선, 구 위의 원뿔)이다. 범례: Forward sampling(빨간 화살표), Fake pair(빨간 점선), Reverse sampling(파란 화살표), Real pair(파란 점선), Perturbation(검은 화살표), Rectified flow model(회색 나비). 그림 아래 문장 **"Original reflow for Fake pairs"** 와 식 **`arg min_theta E[ || Z_{1,F} - Z_{0,F} - v_theta( t Z_{1,F} + (1-t) Z_{0,F} ) ||^2 ]`** 이 있다. (슬라이드)

![슬라이드 p52의 원본 그림: (a) Original reflow와 (b) Conic reflow](figures/02_raw52_1.png)

식을 3절 및 7절과 맞춰 읽자. `t Z_{1,F} + (1-t) Z_{0,F}`는 가짜 쌍의 **선형 보간**(입력), `Z_{1,F} - Z_{0,F}`는 **정답 속도**, `v_theta(...)`는 신경망 출력, 제곱 노름의 평균이 MSE이다. 즉 이것은 7절 reflow의 손실이고 **오직 가짜 쌍만 쓴다.** 이 손실은 슬라이드에서는 "Original reflow for Fake pairs"로 소개되고 논문에서는 식 (10)이다. conic reflow는 이 손실을 **버리지 않는다.** 이유는 가짜 쌍이 **노이즈 공간 전체를 균등하게 덮는** 감독이기 때문이다. 진짜 쌍만으로는 구 위의 일부(실제 이미지에서 역변환된 점들 주변)만 감독되므로 나머지 영역이 방치된다. 그래서 논문은 **두 손실을 번갈아** 쓴다(10.3).

크롭으로 식을 확인하자.

![p52 크롭: Original reflow for Fake pairs와 손실식](figures/02_p52_crop_a.png)

크롭의 위쪽 라벨 "(a) Original reflow", "(b) Conic reflow" 아래의 문장과 `arg min` 식이다. 이 식에서 `F`는 fake를 뜻하는 아래 첨자다. 이어지는 p53의 식에는 `R`(real)이 등장한다.

![p53 Methods - Conic Reflow: Perturbed based supervision for Real pairs, 손실식과 Conic operator의 정의](figures/02_p53.png)

### 10.2 p53: 진짜 쌍과 그 주변(원뿔)을 감독하는 손실

슬라이드 p53은 같은 그림에서 **(b) Conic reflow**를 파란 상자로 강조하고 아래에 **"Perturbed based supervision for Real pairs"** 와 식을 보인다.

```
theta_hat = argmin_theta ∫_0^1 E[ w_t || X_1 - slerp(Z_{0,R}, eps, zeta) - v_theta( Conic(X_1, eps, zeta, t) ) ||^2 ] dt
where  Conic(X_1, eps, zeta, t) = t X_1 + (1-t) slerp(Z_{0,R}, eps, zeta),   eps ~ N(0, I),   zeta : Perturbation intensity via Slerp
```

![p53 크롭: 진짜 쌍의 손실식과 Conic operator](figures/02_p53_crop_a.png)

기호를 모두 풀자 (논문 식 (6)-(9)로 확인).

- `X_1`: **실제 이미지**(학습 데이터에서 뽑음).
- `Z_{0,R} = v^{-1}(X_1)`: `X_1`을 **역방향 ODE**로 노이즈 쪽에 보낸 점(real pair의 노이즈 쪽).
- `eps ~ N(0, I)`: 새로 뽑은 **가우시안 노이즈**.
- `zeta`: **섭동 강도**. 0이면 섭동 없음(`Z_{0,R}` 그대로), 클수록 `eps` 쪽으로 더 많이 간다.
- `slerp(Z_{0,R}, eps, zeta)`: `Z_{0,R}`와 `eps`를 **구면 선형 보간(spherical linear interpolation)** 으로 `zeta` 비율만큼 섞은 점. **섭동된 소스점**이다.
- `Conic(X_1, eps, zeta, t) = t X_1 + (1-t) slerp(...)`: 섭동된 소스점과 실제 이미지 사이의 **선형 보간**. 신경망의 입력(위치)이다.
- 정답: `X_1 - slerp(Z_{0,R}, eps, zeta)`, 즉 **섭동된 소스점에서 실제 이미지로 가는 직선 속도**이다.
- `w_t`: 시간 가중치(기본 1). 논문은 시간 `t`를 지수형 분포에서 뽑는다고 쓴다(`t ~ exp([0,1])`, 논문 식 (9)의 표기).

즉 **원래 reflow와 같은 구조(선형 보간 + 직선 속도 회귀)** 이되, 소스점을 `Z_{0,R}` 한 점이 아니라 **그 주변 구면 위의 여러 점(원뿔)** 으로 바꾸고, 도착점은 **진짜 `X_1`로 고정**한 것이다. 학습 중 `eps`와 `zeta`를 여러 번 뽑아 원뿔 안의 점들이 하나의 `X_1`로 모이도록 감독한다. 이 모양이 원뿔이라서 conic(원뿔형)이라 이름 지었다(논문 3.3절: "As the collection of the paths over multiple iterations looks like a cone, we name our method as conic reflow").

**slerp이 무엇이고 왜 쓰는가.** 논문 식 (7)이다.

```
slerp(Z_{0,R}, eps, zeta) = [ sin((1 - zeta) phi) / sin(phi) ] * Z_{0,R} + [ sin(zeta phi) / sin(phi) ] * eps,     phi = arccos( Z_{0,R} . eps )
```

`phi`는 두 벡터 사이의 각이다(식은 단위 벡터를 가정한 표기이며 실제 구현은 정규화 처리를 한다, 추정). 단순 선형 보간 `(1 - zeta) Z_{0,R} + zeta eps`는 두 벡터를 섞으면 **길이가 줄어든다.** 숫자 예: 서로 직교하는 길이 1의 두 벡터를 `zeta = 0.3`으로 섞으면 선형 보간의 길이는 `sqrt(0.7^2 + 0.3^2) = sqrt(0.58) = 0.762`이다. slerp는 `sin(63deg) / 1 = 0.891`, `sin(27deg) = 0.454`로 길이 `sqrt(0.891^2 + 0.454^2) = sqrt(0.794 + 0.206) = 1.000`이다. **구 위의 두 점을 구면 위에서 잇는 호의 한 점**이므로 길이가 유지된다. 고차원 가우시안 노이즈는 **반지름 `sqrt(d)` 근처의 얇은 구면 껍질**에 몰려 있고(`d`가 클수록 두 독립 노이즈는 거의 직교), 선형 보간은 이 껍질 **안쪽**으로 들어가 훈련 때 본 적 없는 "너무 작은 노이즈"를 만든다. 그러면 모델이 평가되는 곳(노이즈 분포 위)과 감독되는 곳이 어긋난다. slerp는 이 문제를 피한다. 논문 표 3의 실험이 이를 확인한다. Slerp 계열의 FID는 6.63-6.70이고 선형 보간(Lerp)은 7.50으로 나쁘다(논문 4.4.2절).

![slerp와 선형 보간(lerp): (a) 90도인 두 점 사이, (b) 고차원에서의 길이, (c) 논문의 섭동 강도 스케줄(필자 도식)](figures/02_diag_conic_slerp.png)

**(일: 직접 그린 도식)** (a) 단위 원 위 `Z_{0,R}`(파란 점, 오른쪽)과 `eps`(보라 점, 위쪽)이 90도 떨어져 있다. 초록 삼각형(slerp, `zeta = 0.15, 0.3`)은 **원 위**(길이 1.00)에 있고 빨간 x(lerp)는 **안쪽**(길이 0.863, 0.762)이다. (b) 고차원(두 노이즈가 거의 직교)에서 보간 비율 `zeta`에 따른 결과의 길이 비이다. lerp(빨강)는 `zeta = 0.5`에서 0.707까지 푹 꺼지고, slerp(초록)는 항상 1이다. (c) 논문의 섭동 스케줄 `zeta(t') = zeta_max * 2 t'^2 / (1 + t'^2)`(논문 3.5절)이다. `t' = 1`이 한 conic 단계의 시작, `t' = 0`이 끝이며 섭동 세기가 점점 0으로 줄어든다. `zeta_max`는 CIFAR-10에서 0.13, ImageNet에서 0.23이다. 디노이징 확산의 "노이즈를 점점 줄인다"는 직관을 따른 것이다.

**`zeta_max`는 어떻게 정하는가 (논문 3.5절).** 워밍업 학습 후 실제 이미지 1만 장과 가짜 이미지 1만 장으로 `zeta in (0, 0.5]` 구간에서 **real과 fake의 섭동 재구성 오차의 격차가 최대가 되는 `zeta`** 를 고른다. 격차가 가장 큰 곳이 drift가 가장 뚜렷한 곳이라는 직관이다. 논문은 `zeta_max`가 데이터셋에 의존하고 이론적으로 명시적 해를 주기 어렵다는 점을 한계로 인정한다(논문 부록 L: 데이터의 내재 차원이 미지라서).

![Kim 등 Fig. 5: (a) 한 conic 단계의 slerp 노이즈 스케줄, (b) 전체 스케줄, (c) 곡률과 IVD의 학습 곡선, (d) 2 -> 3 rectified에서의 곡선](figures/02_paper_conic_fig5_schedule.png)

**(논문 Fig. 5)** 왼쪽 두 그림은 **slerp 노이즈 스케줄**이다. (a) "Slerp Noise Scheduling Curve (One Conic Step)"는 한 conic 단계(약 4만 step) 동안 `zeta`가 `zeta_max`에서 0으로 줄어드는 곡선, (b) "Total Conic Reflow Noise Schedule"은 전체 학습(약 22만 step)에서 conic reflow 구간(파랑)과 original reflow 구간(주황)이 번갈아 나타나고, 매번 **real pair를 다시 만드는 갱신("Repairing Real Pair")** 이 일어나는 것을 보인다. 오른쪽 두 그림은 11절에서 볼 곡률과 IVD의 학습 곡선이다. 갱신 시점마다 `zeta_max`를 `[K, K-1, ..., 1, 2, ..., K]`의 패턴으로 나눈 값으로 조절한다(논문 3.5절).

### 10.3 Balanced conic reflow: 두 손실을 번갈아 쓴다

논문이 제안하는 전체 학습(3.4절, 식 (11))은 **각 학습 iteration마다 두 손실 중 하나를 쓴다.** 어떤 iteration이 어느 쪽인지는 지시함수 `chi_fake`, `chi_real`이 정한다(둘 중 하나만 1).

```
min_v ∫_0^1 E[ chi_fake * || Z_dot_{t,F} - v_theta(Z_{t,F}) ||^2 + chi_real * || X_1 - slerp(Z_{0,R}, eps, zeta) - v_theta(Conic(X_1, eps, zeta, t)) ||^2 ] dt
```

(`Z_dot_{t,F}`는 가짜 쌍의 정답 속도 `Z_{1,F} - Z_{0,F}`.) 이 설계의 의미: **fake 손실은 노이즈 공간 전체를 감독하고 real 손실은 실제 분포에 닻을 내린다.** 논문의 말로, "진짜 쌍은 궤적이 정확히 진짜 분포로 향하게 하고, 가짜 쌍은 전체 도메인 분포가 감독을 받게 한다". 균형(balanced)은 이 둘의 비율을 맞춘다는 뜻이다. 알고리즘(논문 부록 K)을 단계로 쓰면 이렇다.

1. 1-rectified flow `v`를 학습한다(원래 rectified flow).
2. 워밍업 후 `zeta_max`를 식 (13)으로 계산한다.
3. `T` step마다 **real pair를 새로 만든다**: 현재 모델의 역방향 ODE로 `Z_{0,R} = v^{-1}(X_1)`을 다시 구하고 `zeta_max`를 `1/K`배 규칙으로 갱신한다.
4. 그 외의 iteration에서는 위 식 (11)의 손실로 모델을 한 걸음 갱신한다.
5. (선택) 증류.

![fake pair, real pair, conic의 비교(필자 도식, 논문 3.2-3.4절)](figures/02_diag_conic_pairs.png)

**(일: 직접 그린 도식)** 위 두 상자가 **fake pair**(주황: 노이즈 -> 정방향 ODE -> 가짜 `Z_1`)와 **real pair**(초록: 실제 `X_1` -> 역방향 ODE -> `Z_{0,R}`, 그 주변 slerp 섭동)의 구성이다. 아래 두 회색 상자는 각각의 학습 입력과 정답으로, 왼쪽은 "전부 모델이 만든 샘플이라 실제 분포에서 점점 이탈", 오른쪽은 "원뿔 안 여러 시작점이 하나의 실제 `X_1`로 모이도록 학습"이다. 맨 아래의 초록 문장이 balanced의 핵심(두 손실을 iteration마다 번갈아)이다.

![Kim 등 Fig. 1: 원래 rectified flow의 문제 (a)-(d)](figures/02_paper_conic_fig1_problem.png)

**(논문 Fig. 1)** 슬라이드 p47의 원본 그림이다. 왼쪽부터 (a) Linear trajectory(무작위 쌍의 선형 보간), (b) 1-Rectified flow(교차가 풀리고 재배선), (c) 새 쌍의 선형 궤적 `Z_t = tZ_1 + (1-t)Z_0`(`Z_1`이 `pi_1`에서 drifted), (d) 2-Rectified flow(drifted)이다. 오른쪽의 범례 상자는 소스(보라), 타겟(초록), `Z_1`(빨강)을 구분한다. 논문 캡션은 "Z_1이 `pi_1`에서 이탈했으므로 결과적으로 2-rectified flow의 속도장도 `X_1`에서 이탈한다"고 설명한다. 이 그림 하나가 9절 전체의 요약이다. (논문)

**설계 선택의 의미 (왜 이렇게 만들었나).**

| 선택 | 강조하는 것 | 희생하는 것 |
|---|---|---|
| **real pair**를 씀 (실제 `X_1`을 정답으로) | 진짜 분포에 정렬(재구성 격차를 줄임) | 노이즈 쪽 `Z_{0,R}`가 근사(역방향 ODE의 오차) |
| **원뿔(slerp 섭동)** | `Z_{0,R}`의 부정확함에 강건. 주변 영역도 감독. 실제 이미지 수가 적어도 노이즈 공간을 넓게 덮음 | 하이퍼파라미터 `zeta_max`가 데이터셋에 의존 |
| **fake 손실도 유지** | 노이즈 공간 전체를 감독, 가짜 쌍 수가 적어도(30만) 충분 | 가짜 쌍 생성 비용(그러나 원래의 400만 대비 훨씬 적음) |
| **real pair를 주기적으로 갱신** | 모델이 바뀌면 역변환도 바뀌므로 최신으로 유지 | 갱신 비용(역방향 ODE) |
| **slerp 대 lerp** | 노이즈 구면 위에 머무름(노름 보존) | 구현이 약간 복잡 |

**실험 결과의 요약 (논문; 슬라이드 p54-p56은 일부).** CIFAR-10에서 2-rectified flow의 Euler 1스텝 FID는 원래 **12.21**, 제안 방법은 **5.98**(IS 8.08 -> 8.79). 가짜 쌍은 원래 400만 개를 썼으나 제안은 **30만 개**를 썼다(논문 4.1절; 초록은 "7.2%"라고 쓴다). 3-rectified flow는 8.15에서 5.48이다. 적응형 RK45에서도 2-rectified FID 3.36 -> 3.24, NFE 110 -> 104이다(논문 Table 1). 증류(+Distill)까지 하면 2-rectified 4.85 -> 4.16으로 더 좋다. 또한 기존 방법 RF++에 이 방법을 붙이면(+ours) FID 4.43 -> 4.22로 더 낫다(논문). 모든 숫자는 낮을수록 좋은 FID이며 논문은 일반 diffusion 모델과의 비교를 부록 N에 별도로 싣는다.

**ablation (논문 Table 2, CIFAR-10, 1-step).**

| 설정 | FID | IS | 곡률 | IVD | Recon Real | Recon Fake |
|---|---|---|---|---|---|---|
| Original (원래 reflow) | 12.21 | 8.08 | 0.002837 | 0.295078 | 0.033668 | 0.024106 |
| **Ours (slerp + conic)** | **5.98** | **8.79** | **0.002295** | **0.253334** | **0.019404** | 0.023139 |
| Fixed real pair (한 번만 고정) | 6.69 | 8.59 | 0.002313 | 0.242444 | 0.020227 | 0.020607 |
| No slerp (섭동 없음) | 6.60 | 8.57 | 0.002322 | 0.240884 | 0.023380 | 0.020154 |

읽는 법: (1) Ours가 FID와 IS 모두 최고이고, **Recon Real(실제 이미지 재구성 오차)이 0.0337 -> 0.0194로 크게 줄어** 원래는 real이 fake보다 0.0096 높았던 격차가 사라져 real(0.0194)이 fake(0.0231)보다 오히려 낮아졌다. 즉 drift가 실제로 줄었다. (2) real pair를 한 번만 만들고 갱신하지 않으면(Fixed) FID 6.69로 나쁘다. 모델이 바뀌어도 낡은 역변환을 쓰기 때문이다("주기적으로 갱신"의 가치). (3) 섭동을 빼면(No slerp) 6.60으로 나쁘다. 곡률은 0.002322로 약간 크고 IVD는 0.2409로 오히려 더 작지만 Recon Real이 0.0234로 커서 "실제 이미지 주변의 연속성"이 약하다. 즉 **지표 하나가 아니라 FID와 재구성 오차를 함께 봐야 한다**. (논문; 곡률과 IVD는 11절)

**핵심 정리 (10절)**

- conic reflow = 원래 reflow(fake pair) + **real pair의 원뿔 감독**. 정답은 `X_1 - slerp(Z_{0,R}, eps, zeta)`, 입력은 `t X_1 + (1-t) slerp(...)`.
- `Z_{0,R} = v^{-1}(X_1)`은 역방향 ODE로 구한 노이즈 쪽 점. 주변 구면을 slerp로 섭동해(강도 `zeta`) 부정확성에 강건하게 한다.
- slerp는 구면 위의 점을 구면 위에서 섞어 노름을 보존한다. lerp는 고차원에서 구 안쪽으로 들어간다.
- balanced: fake 손실과 real 손실을 iteration마다 번갈아. real pair는 주기적으로 갱신. `zeta_max`는 real-fake 재구성 격차가 최대인 값(CIFAR-10 0.13, ImageNet 0.23).
- 효과: CIFAR-10 2-rectified 1-step FID 12.21 -> 5.98, 가짜 쌍 400만 -> 30만. ablation에서 갱신과 섭동이 각각 필요.

**자주 헷갈리는 점 (10절)**

- "conic"은 원뿔 모양의 감독 영역이라는 뜻이며 원뿔곡선(conic section)과 무관하다.
- real pair의 정답은 진짜 `X_1`이지만 **입력의 소스 점은 섭동된 `Z_{0,R}`** 다. 진짜 노이즈가 아니다.
- "real만 쓰면 되지 않나": 논문 부록에서 real-only 감독도 시험하나, balanced(fake 병행)가 구성이다. 노이즈 공간 전체의 감독이 필요하다는 것이 설계 근거다(논문 3.4절).
- 슬라이드의 `Z_{0,K}`와 식의 `Z_{0,R}`는 같은 대상을 가리키는 표기로 보이며(추정) K의 의미는 슬라이드에 없다.

**스스로 점검 (10절)**

1. Q. conic reflow의 손실에서 입력 위치와 정답 속도는? A. 입력 `Conic = t X_1 + (1-t) slerp(Z_{0,R}, eps, zeta)`, 정답 `X_1 - slerp(Z_{0,R}, eps, zeta)`.
2. Q. 왜 `Z_{0,R}` 한 점이 아니라 그 주변(slerp 섭동)을 쓰는가? A. `Z_{0,R}`는 틀린 flow로 구한 부정확한 점이므로 주변을 함께 감독해 강건하게 하고, 원뿔 안 여러 점이 하나의 실제 `X_1`으로 모이도록 학습한다.
3. Q. 직교하는 두 단위 벡터를 `zeta = 0.3`으로 섞은 lerp와 slerp의 길이는? A. lerp `sqrt(0.58) = 0.762`, slerp 1.000.
4. Q. balanced는 무엇을 번갈아 쓰는가? A. fake pair 손실(원래 reflow)과 real pair 손실(conic)을 iteration마다.
5. Q. ablation에서 "Fixed real pair"가 나쁜 이유는? A. 모델이 갱신되어도 낡은 `Z_{0,R}`를 계속 써서 실제 이미지와의 정렬이 틀어지기 때문(FID 6.69 대 5.98).
6. Q. `zeta_max`는 어떻게 고르는가? A. 워밍업 후 real-fake 섭동 재구성 오차의 격차가 최대가 되는 `zeta in (0, 0.5]`.
