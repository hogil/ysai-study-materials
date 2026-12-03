## 4. 보충: 가우시안 경로, 확산(DDPM)과의 관계 (슬라이드에는 없고 Lipman 논문과 Week2 강의 언급을 바탕으로 한 필자 정리)

슬라이드 p28-p29는 "Gaussian path로 학습한 속도장"을 가정하고 guidance 식을 보여 주는데, 가우시안 경로가 무엇인지는 슬라이드에 없다. 또 Week2에서 교수는 "확산 모델과 flow matching이 수학적으로는 같은 놈"이라고 했지만 증명은 하지 않겠다고 했다(강의 Week2 21:00). 그래서 이 절에서 **p28-p29를 읽는 데 필요한 도구**와 "확산과 flow matching은 어디가 같고 어디가 다른가"를 단계별로 유도한다. 처음 읽을 때는 4.1의 결과와 4.5의 비교표만 잡고 5절로 가도 된다. (일, 논문 Lipman 2022)

### 4.1 가우시안 조건부 경로의 일반형

3절의 조건부 경로는 `p_{t|1}(x|x_1) = N(t x_1, (1-t)^2 I)`였다. 이것을 일반화한다. 평균이 `alpha_t x_1`, 표준편차가 `sigma_t`인 가우시안 경로를 생각한다.

```
p_{t|1}(x | x_1) = N( x | alpha_t x_1, sigma_t^2 I ),     alpha_0 = 0, alpha_1 = 1,  sigma_0 = 1, sigma_1 = 0
```

경계 조건의 의미: `t=0`에서는 데이터 비중 0, 노이즈 비중 1(순수 `N(0,I)`), `t=1`에서는 데이터 비중 1, 노이즈 비중 0(점 `x_1`)이다. 이 경로를 만드는 점의 이동은 `X_t = alpha_t x_1 + sigma_t X_0` (`X_0 ~ N(0,I)`)이다. 시간으로 미분하면 점의 속도는 `alpha'_t x_1 + sigma'_t X_0`이고, 위치 x의 함수로 쓰려면 `X_0 = (x - alpha_t x_1)/sigma_t`를 대입한다.

```
u_t(x | x_1) = alpha'_t x_1 + sigma'_t (x - alpha_t x_1)/sigma_t = (sigma'_t/sigma_t) x + (alpha'_t - sigma'_t alpha_t / sigma_t) x_1
```

(논문 Lipman 정리 3의 식과 같은 꼴이다.) 3절의 직선(OT) 경로는 `alpha_t = t`, `sigma_t = 1 - t`이다. 대입하면 `sigma'_t = -1`, `alpha'_t = 1`이고 `u = (-1/(1-t)) x + (1 + t/(1-t)) x_1 = (x_1 - x)/(1-t)`로 3절의 결과와 일치한다. 

**확산의 경로도 같은 꼴이다.** DDPM의 `x_t = sqrt(abar_t) x_data + sqrt(1 - abar_t) eps`는 (t의 방향만 반대로 읽으면) `alpha = sqrt(abar)`, `sigma = sqrt(1 - abar)`인 가우시안 경로다. Lipman 논문은 연속 시간 확산(VP, variance preserving)에 해당하는 경로를 `alpha_t = exp(-T(1-t)/2)`, `sigma_t = sqrt(1 - alpha_t^2)`로 쓴다. 여기서 `T(s) = ∫_0^s beta(r) dr`이고 `beta`는 노이즈 스케줄(논문에서 `beta_min = 0.1`에서 `beta_max = 20`까지 선형 증가)이다(논문 4절, 부록). 이름은 "`alpha_t^2 + sigma_t^2 = 1`로 전체 분산이 보존"된다는 뜻이다. **즉 확산 모델과 flow matching은 둘 다 "가우시안 경로 `(alpha_t, sigma_t)`를 고르고 그 경로의 속도를 배우는" 같은 틀이고, 다른 것은 어떤 `(alpha, sigma)`를 고르느냐**다. 그래서 교수가 "수학적으로 같은 놈"이라 한 것이다(강의 Week2 21:00).

![가우시안 경로 두 가지: OT(직선) 대 VP 확산. (a) alpha_t, sigma_t 스케줄, (b) 한 점의 경로, (c) 한 점의 속도(필자 도식)](figures/02_diag_gaussian_paths.png)

**(일: 직접 그린 도식)** (a)는 두 경로의 스케줄이다. 파란 직선은 OT 경로의 `alpha_t = t`(실선, 데이터 비중)와 `sigma_t = 1 - t`(점선, 노이즈 비중)로 서로 대칭으로 선형 변한다. 주황색은 VP 확산 경로로, 데이터 비중 `alpha_t`(실선)가 `t`가 약 0.6이 될 때까지 거의 0에 머물다가 끝에서 급격히 1로 오르고, 노이즈 비중 `sigma_t`(점선)는 거의 끝까지 1 근처에 머문다. 즉 **VP 경로에서는 대부분의 시간 동안 "거의 순수 노이즈"** 이다. (b)는 같은 한 쌍 `X_0 = 0.8`, `X_1 = 2.0`의 점이 가는 길이다. OT는 파란 직선, VP는 주황색 S자 곡선이며 **끝에 다가가며 2.0을 지나쳐 2.15까지 갔다가 돌아온다(overshoot)**. (c)는 그 점의 속도로, OT는 `X_1 - X_0 = 1.2`로 일정하고 VP는 중간에 3 가까이 올라가고 끝에서 음수가 된다. 이것이 Lipman 논문이 지적한 확산 경로의 문제이고("diffusion paths can overshoot the final sample, resulting in unnecessary backtracking", 논문 4절), 속도가 일정한 OT 경로는 큰 스텝이 잘 통하는 이유다(기초 2의 오차 분석).

![Lipman et al. Fig. 2: 확산 경로의 조건부 score(위)와 OT 경로의 조건부 벡터장(아래)을 t = 0, 1/3, 2/3, 1에서 본 모습](figures/02_paper_lipman_fig2_paths.png)

**(논문 Fig. 2)** 두 줄의 작은 그림이 각각 확산 경로(왼쪽 묶음)와 OT 경로(오른쪽 묶음)의 조건부 벡터장을 `t = 0, 1/3, 2/3, 1`에서 보인 것이다. 화살표 색은 크기(빨강 = 큼, 파랑 = 작음)이다. 논문 캡션의 요지는 이렇다. 확산 경로의 조건부 score 함수(회귀 대상)는 시간에 따라 방향과 크기가 크게 변하는 반면, **OT 경로의 조건부 벡터장은 방향이 시간에 따라 일정하고** 모델이 맞추기에 더 단순하다고 주장한다. 그림에서 맨 왼쪽의 작은 상자는 소스 분포(`0` 근처의 파란 구름)와 타겟 점 `x_1`(오른쪽 위)을 보여 준다. 확산 쪽 화살표는 모두 한 점으로 모이는데, 그 점이 `t = 0`에서는 소스의 중심 `0` 쪽에 있다가 `t = 1`에서는 `x_1`로 옮겨 가고, 그 사이 `t = 2/3`에서 `t = 1`로 가는 구간에서 방향이 크게 바뀐다. OT 쪽 화살표는 **모든 시점에서 같은 점 `x_1`을 향하고** 방향이 변하지 않으며 색(크기)만 변한다. 이 차이가 "OT 경로의 조건부 벡터장은 방향이 시간에 따라 일정하다"는 캡션의 뜻이다. (논문)

![Lipman et al. Fig. 4: 2차원 체커보드 데이터에서 세 학습 방식의 분포 경로(왼쪽)와 OT 경로의 NFE별 샘플링(오른쪽)](figures/02_paper_lipman_fig4_checker.png)

**(논문 Fig. 4)** 세 줄은 위에서부터 **Score matching w/ Diffusion**(확산 경로로 score 학습), **Flow Matching w/ Diffusion**(같은 확산 경로로 FM 학습), **Flow Matching w/ OT**(직선 경로로 FM 학습)이다. 열은 시간 `t = 0`(가우시안 소스)에서 `t = 1`(체커보드)로 간다. 논문 캡션은 "OT 경로는 체커보드 패턴을 훨씬 일찍 만들고 FM은 학습이 더 안정적이다"라고 쓴다. 오른쪽의 `NFE = 4, 8, 10, 20` 열은 OT 경로에서 midpoint solver로 적은 NFE만으로도 체커보드가 어느 정도 만들어짐을 보인다. 그림은 **경로 선택(확산 대 OT)과 학습 목표(score matching 대 FM)** 두 요인이 따로 효과를 낸다는 것을 한눈에 보여 준다. (논문)

![Lipman et al. Fig. 6: ImageNet 64x64에서 같은 초기 노이즈로 세 모델이 t = 0 ~ 1에서 만든 이미지](figures/02_paper_lipman_fig6_samplepaths.png)

**(논문 Fig. 6)** 세 줄(Score Matching w/ Diffusion, Flow Matching w/ Diffusion, Flow Matching w/ OT)이 같은 초기 노이즈에서 시작해, 왼쪽에서 오른쪽으로 시간이 흐르는 여러 시점에서 만드는 이미지다. 캡션: "OT 경로는 노이즈를 거의 선형으로 줄이고, 확산 경로는 끝부분에서야 노이즈가 눈에 띄게 걷힌다." 앞의 (a) 스케줄 그림(VP는 끝까지 노이즈)과 일치하는 관찰이다. 마지막 열의 이미지도 세 모델이 서로 다른 이미지를 만든다는 점을 캡션이 지적한다. (논문)

**Lipman 논문의 분리 실험 (Table 1).** 같은 U-Net, 같은 학습 횟수에서 CIFAR-10(NLL=bits/dim 낮을수록 좋음, FID 낮을수록 좋음, NFE 적응형 solver 평균): DDPM 3.12 / 7.48 / 274, Score Matching(확산 경로) 3.16 / 19.94 / 242, ScoreFlow 3.09 / 20.78 / 428, **FM w/ Diffusion 3.10 / 8.06 / 183, FM w/ OT 2.99 / 6.35 / 142**. 읽는 법: (1) 같은 확산 경로에서 score matching(19.94)보다 FM 손실(8.06)이 좋다 -> 학습 목표가 효과. (2) 같은 FM에서 확산 경로(8.06 / 183)보다 OT 경로(6.35 / 142)가 품질과 NFE 모두 좋다 -> 경로가 효과. (논문, 이 "FM w/ Diffusion"은 확산 모델과 같은 경로를 FM 손실로 학습한 것이다.)

### 4.2 노이즈 예측, score, 속도는 서로 아핀 변환이다

확산 모델이 배우는 것(노이즈 `eps` 또는 score)과 flow matching이 배우는 것(속도 `u`)이 같은 정보라는 것을 증명하자. 가우시안 경로 `x = alpha_t x_1 + sigma_t eps`에서 시작한다.

**(1) 속도와 노이즈.** `x_1 = (x - sigma_t eps)/alpha_t`를 `u = alpha'_t x_1 + sigma'_t eps`에 대입하면

```
u = (alpha'_t/alpha_t) x + ( sigma'_t - alpha'_t sigma_t / alpha_t ) eps
```

이다. `x`와 `t`는 알려진 값이므로 **`eps`를 알면 `u`를 알고, 반대도 성립**한다(계수가 0이 아니면). 직선 경로 `alpha = t`, `sigma = 1 - t`에서는 `u = x/t + (-1 - (1-t)/t) eps = (x - eps)/t`이다. 숫자 확인: `x_1 = 2`, `eps = 0.5`, `t = 0.8`이면 `x = 0.8 x 2 + 0.2 x 0.5 = 1.7`이고 정답 속도는 `x_1 - eps = 1.5`이다. 공식으로는 `(1.7 - 0.5)/0.8 = 1.5`로 일치한다. (일: 직접 계산)

**(2) 속도와 score.** 가우시안 경로의 조건부 score는 `grad log p_{t|1}(x|x_1) = -(x - alpha_t x_1)/sigma_t^2 = -eps/sigma_t`이다. marginal 속도에서는 `x_1` 대신 사후 평균 `E[x_1 | x]`가 들어가고, 가우시안 노이즈에 대한 Tweedie의 공식으로 `E[x_1|x] = (x + sigma_t^2 s(x))/alpha_t`(`s = grad log p_t`)이다. 앞의 `u(x|x_1) = (sigma'/sigma) x + (alpha' - sigma' alpha/sigma) x_1`에 이 평균을 넣고 정리하면

```
u_t(x) = a_t x + b_t * s_t(x),     a_t = alpha'_t / alpha_t,     b_t = sigma_t ( sigma_t alpha'_t / alpha_t - sigma'_t )
```

이 된다(논문 Lipman Guide의 `u_t(x) = a_t x + b_t grad log p_t(x)`와 같은 꼴, 식 4.87). 직선 경로에서는 `a_t = 1/t`, `b_t = (1-t)/t`이다. 숫자 확인: 위의 `x = 1.7`, `t = 0.8`, (타겟이 `x_1 = 2`로 고정된 조건부) score는 `-(1.7 - 1.6)/0.04 = -2.5`이고 `u = 1.25 x 1.7 + 0.25 x (-2.5) = 2.125 - 0.625 = 1.5`로 앞의 값과 같다. (일: 직접 계산)

**결론.** 속도 예측, 노이즈 예측, score 예측은 **`(x, t)`가 주어졌을 때 서로 아핀 변환으로 바뀐다.** 그래서 어떤 것을 출력하도록 신경망을 학습해도 같은 모델을 얻을 수 있다. 실제로 SD3, FLUX 같은 모델은 속도를 직접 출력한다(논문 FLUX.1 Kontext 식 (3)). 다른 점은 손실에 곱해지는 **가중치**(t마다 얼마나 중요하게 볼 것인가)이고, 이것이 학습의 안정성과 품질에 영향을 준다(일).

### 4.3 샘플러의 차이: SDE 대 ODE

이론적으로 같은 경로 `p_t`를 따르더라도 점을 옮기는 규칙에는 두 종류가 있다.

- **확률적(SDE)**: 매 스텝 새 노이즈를 더한다. DDPM의 기본 reverse. 같은 시작점에서 매번 다른 결과, 경로가 들쭉날쭉.
- **결정적(ODE)**: 노이즈 없이 속도장만 따른다. 같은 시작점은 같은 결과, 경로가 매끈. flow matching의 기본이고, 확산 모델에도 같은 주변분포를 만드는 **probability flow ODE**(Song 2021)가 있어 DDIM 등이 이것을 쓴다(일).

두 방식의 `p_t`가 같다는 것이 "분포를 보존한다"의 뜻이고, ODE 쪽이 큰 보폭에 유리하다. 교수가 슬라이드 p7의 "curved/jaggy path"로 확산의 경로를 표현한 것은 SDE 쪽 reverse를 염두에 둔 것으로 보인다(추정). 그렇더라도 ODE 쪽 확산 경로(VP)는 위 그림 (b)처럼 휘어 있어서 곧은 OT 경로보다 스텝이 더 필요하다.

### 4.4 확산과 flow matching을 한 장으로 비교

![DDPM과 flow matching의 학습, 샘플링, 공통 뼈대(필자 도식)](figures/02_diag_ddpm_vs_fm.png)

**(일: 직접 그린 도식)** 위 두 상자가 두 방법이다. 왼쪽 주황: **DDPM**은 `x_t = sqrt(abar_t) x_0 + sqrt(1-abar_t) eps`로 노이즈를 섞고 `eps_theta`가 노이즈를 맞히도록 학습하며, 샘플링은 수백~천 스텝의 확률적 reverse다. 오른쪽 파랑: **직선 경로 flow matching(rectified flow)** 은 `X_t = (1-t)X_0 + tX_1`로 섞고 속도 `u_theta`가 `X_1 - X_0`를 맞히도록 학습하며, 샘플링은 적은 스텝의 결정적 ODE다(reflow로 1-몇 스텝). 아래 회색 상자가 공통 뼈대다. 둘 다 `x_t = alpha_t x_data + sigma_t noise` 꼴이고 노이즈 예측과 속도 예측은 아핀 변환으로 바뀐다. 차이는 네 가지다. (1) 스케줄(경로 모양), (2) 손실 가중과 출력의 파라미터화, (3) 샘플러(SDE 대 ODE), (4) reflow 같은 **쌍 재구성**의 유무. (4)가 rectified flow만의 고유한 도구이고, 이 장의 6-10절이 그 이야기다.

| 항목 | DDPM(확산) | flow matching / rectified flow |
|---|---|---|
| 경로 `x_t` | `sqrt(abar_t) x_0 + sqrt(1-abar_t) eps` (VP) | `(1-t) X_0 + t X_1` (OT 직선) |
| 학습 대상 | 노이즈 `eps` (또는 score) | 속도 `u = X_1 - X_0` |
| 손실 | `||eps_theta - eps||^2` | `||u_theta - (X_1 - X_0)||^2` |
| 소스 분포 | 가우시안 고정 | 샘플 가능한 임의의 분포 (p22) |
| 학습 때 시뮬레이션 | 불필요 | 불필요 |
| 샘플링 | 확률적 reverse SDE 수백~천 스텝, 또는 ODE(DDIM 등) 수십 스텝 | ODE 수 스텝, reflow 후 1~몇 스텝 |
| 속도 측면 | 경로가 휘어 스텝이 많음 | 경로가 곧을수록 스텝이 적음 |
| 대표 모델 | Stable Diffusion 초기 버전 등 (일) | FLUX, SD3, Movie Gen (슬라이드 p30) |

**스스로 점검 (4절)**

1. Q. 가우시안 조건부 경로의 일반형과 경계 조건은? A. `p_{t|1} = N(alpha_t x_1, sigma_t^2 I)`, `alpha_0 = 0, alpha_1 = 1, sigma_0 = 1, sigma_1 = 0`.
2. Q. 직선 경로에서 `u`와 `eps`의 관계는? A. `u = (x - eps)/t`. (예: `x = 1.7`, `eps = 0.5`, `t = 0.8`이면 1.5)
3. Q. 확산 경로(VP)와 OT 경로의 속도 차이는? A. OT는 `X_1 - X_0`로 일정, VP는 시간에 따라 크게 변하고 끝에서 오버슈트한다.
4. Q. Lipman Table 1에서 FM w/ Diffusion과 FM w/ OT를 비교하면 무엇을 알 수 있는가? A. 같은 FM 손실에서 경로만 바꿔도(확산 -> OT) FID 8.06 -> 6.35, NFE 183 -> 142로 좋아진다.
5. Q. 속도, 노이즈, score 예측 중 무엇을 출력해도 되는 이유는? A. `(x, t)`가 알려져 있으면 서로 아핀 변환이기 때문이다.

**자주 헷갈리는 점 (4절)**

- "flow matching이 확산 모델을 대체했다"기보다 **확산 모델을 일반화한 틀**이다. 가우시안 경로 `(alpha, sigma)` 하나를 고르는 것이 확산이고, 직선 OT는 그 선택의 하나다.
- "ODE 샘플링이면 곧은 경로다"는 오해: ODE라도 확산 VP 경로는 휜다. **곧음은 경로의 선택(그리고 reflow)에서 오는 성질**이다.
- 위의 `t` 방향(0이 노이즈)은 이 장의 약속이다. DDPM 논문은 t = 0이 데이터, FLUX.1 Kontext 논문도 `z_t = (1-t)x + t eps`로 t = 1이 노이즈다. 공식을 가져올 때 `t -> 1-t`로 바꿔야 한다.
