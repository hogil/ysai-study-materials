## 시험 대비 총정리

> **이 절은 필자가 만든 자습용 정리이며 교수가 공지한 출제 범위가 아니다.** Week3 강의 전사(CLOVA 자동 인식, 오류 많음)에는 시험 범위나 문제 유형에 대한 직접 발언이 없다. Week2 전사에는 "상대 평가는 퀴즈 3개로 나눠 두었고 퀴즈는 거창하지 않으며 수업을 잘 들었다면 5-10분 안에 풀 수 있는 간단한 문제"라는 취지의 말이 있으나 전사가 틀렸을 수 있으며 이 강의 내용이 출제된다는 뜻은 아니다. 아래는 교수가 강조한 부분(강의 메모로 표시한 것)과 이 장의 핵심을 기준으로 한 공부 목록이다.

### 교수가 강조한 점 (전사 기준, 강조 정도로만 읽을 것)

| 강조 | 근거(전사) | 이 장 |
|---|---|---|
| flow-based model != flow matching | 01:07, 슬라이드 p3 | 1절 |
| forward = diffusion(퍼짐), reverse = generative | 02:12 | 1절 |
| score = log 확률을 올리는 방향의 기울기 | 03:10 | 1절 |
| 생성 모델링 = 쉬운 분포에서 데이터로 가는 함수를 알아내기 | 04:20 | 1절 |
| 확산은 경로가 휘어 50번쯤 네트워크를 태움, 곧게 만들고 싶다 | 08:17 | 1절 |
| marginal 개념(주사위/동전), 시각마다 확률분포의 면적은 1 | 09:10, 10:35 | 기초 1, 2절 |
| 학습 = 속도 회귀, 샘플링 = 속도를 따라가기 (핵심 두 문장) | 14:27, 26:11 | 2-3절 |
| 조건부 flow(타겟 점 하나)를 평균하면 전체 flow | 21:53-25:25 | 3절 |
| "이 수학은 참 알아야 되는 중요한 사실은 아니다" | 25:25 | 3절 |
| 소스는 가우시안이 아니어도 된다 (사람 -> 고양이) | 27:56-29:29 | 3절 |
| 클래스 레이블, 저해상도 이미지, 텍스트 조건 | 30:33-32:18 | 5절 |
| FM도 완전 직선은 불가능 (교차, 평균 속도) | 33:34, 36:08 | 6절 |
| reflow = 새 쌍, 비용 감소(삼각부등식), 직선화, 분포 보존 | 39:22-45:05 | 7절 |
| 직선화의 목적 = 적은 스텝에서도 정확 | 51:27-52:55 | 6절 |
| "뚫고 간다"는 설명은 정확한 표현이 아니었다 | 53:37-54:36 | 6절 |
| reflow 오차 -> 분포 drift, 재구성 실험 | 1:02:24-1:07:07 | 9절 |
| real sample을 역방향으로 보내고 섭동 | 1:08:11-1:09:41 | 10절 |
| 곡률과 IVD (첫 벨로시티가 정답에 가까워야 1스텝) | 1:10:46-1:12:27 | 11절 |

### 외워야 할 식 (모두 유도 가능해야 함)

1. `X_t = (1-t)X_0 + tX_1`, 정답 속도 `X_1 - X_0`, `L = E||u_theta(X_t,t) - (X_1 - X_0)||^2`.
2. `d/dt psi_t(x) = u_t(psi_t(x))` (flow-속도), `dp/dt + div(p u) = 0` (연속 방정식).
3. `p_{t|1}(x|x_1) = N(t x_1, (1-t)^2 I)`, `u_t(x|x_1) = (x_1 - x)/(1-t)`.
4. `u_t(x) = E[u_t(X_t|X_1) | X_t = x]`, `p_t(x) = E_{X_1} p_{t|1}(x|X_1)`.
5. `L_CFM = L_FM + C`, 따라서 `grad L_FM = grad L_CFM`.
6. CFG: `u~ = (1-w) u(x) + w u(x|y)`, `w = 1`이면 guidance 없음.
7. reflow: `Z^{k+1} = RectFlow((Z_0^k, Z_1^k))`, `E c(Z_1 - Z_0) <= E c(X_1 - X_0)`.
8. 곡률 `S(Z) = ∫ E||(Z_1 - Z_0) - Z_dot_t||^2 dt`, `IVD(Z, t_0) = E||(Z_1 - Z_0) - Z_dot_{t_0}||^2`.
9. conic: `Conic = t X_1 + (1-t) slerp(Z_{0,R}, eps, zeta)`, 정답 `X_1 - slerp(...)`.

### 서술형 연습 문제 (모범 답안의 요점 포함)

**Q1. flow matching의 학습과 샘플링 절차를 쓰고, 왜 학습 때 ODE 시뮬레이션이 필요 없는지 설명하라.** 요점: 학습 = 쌍 `(X_0, X_1)`, `t ~ U[0,1]`, 보간 `X_t`, 정답 `X_1 - X_0`, MSE. 정답 속도가 보간식의 시간 미분(뺄셈 한 번)이라 계산이 닫혀 있고, 입력 `(X_t, t)`를 직접 만들 수 있으므로 ODE를 풀 필요가 없다. 샘플링 = `X_0 ~ N(0,I)`에서 학습된 속도로 ODE를 푼다(Euler/Midpoint, NFE).

**Q2. 조건부 flow matching 손실이 flow matching 손실과 gradient가 같음을 보여라.** 요점: 제곱을 세 항으로 펼침. 첫 항은 `x`의 주변분포가 `p_t`이므로 같음, 교차항은 `∫ u_theta(x) · [∫ u(x|x_1) p(x|x_1) q(x_1) dx_1] dx = ∫ u_theta(x) · u_t(x) p_t(x) dx`로 같음, 마지막 항은 theta와 무관. 따라서 `L_CFM = L_FM + C`.

**Q3. marginalization trick(Theorem)을 증명하라.** 요점: 조건부 연속 방정식 `dp_{t|1}/dt = -div(u(x|x_1) p_{t|1})`에 `q(x_1)`을 곱해 적분. 선형이라 적분과 div 교환. `∫ u(x|x_1) p_{t|1} q dx_1 = u_t p_t`로 `dp_t/dt = -div(p_t u_t)`.

**Q4. 선형 보간으로 학습한 flow가 왜 완전히 곧지 않은가? 2차원 숫자 예로 설명하라.** 요점: 교차점에서 같은 `(x,t)`에 서로 다른 정답이 있고 MSE 최적은 평균. 예: 쌍 A `(-1,1)->(1,-1)`, B `(-1,-1)->(1,1)`이 `t = 0.5`에 `(0,0)`을 지남. 정답 `(2,-2)`, `(2,2)`의 평균 `(2,0)`, 최소 손실 4. 단, "서로 뚫고 간다"는 표현은 부정확.

**Q5. reflow의 절차와 세 가지 성질을 서술하고 한 성질의 증명 스케치를 쓰라.** 요점: 절차는 7.1. 성질: 비용 감소(Jensen 두 번 또는 재배선 + 삼각부등식), 직선화(`min S <= E||X_1-X_0||^2/K`), 분포 보존(`Law(Z_t) = Law(X_t)`, marginalization trick의 따름정리). 숫자 예 `5.657 -> 4.0`.

**Q6. 원래의 reflow에서 분포 drift가 생기는 이유와 그 증거를 설명하라.** 요점: 1-rectified flow가 불완전해 `pi_1' != pi_1`, 가짜 쌍만으로 재학습하면 `pi_1'`가 목표가 되어 누적. 증거: p48(Boosting 대 Degradation), p49(fake는 재구성되고 real은 안 됨), p50(KL 1.4 -> 5.4), CIFAR-10 RK45 FID 2.58 -> 3.36 -> 3.96.

**Q7. conic reflow의 real pair와 손실식을 설명하고 각 설계 선택의 이유를 쓰라.** 요점: `Z_{0,R} = v^{-1}(X_1)`, slerp 섭동 `zeta`, `Conic`, 정답 `X_1 - slerp`, fake 손실 병행, 주기적 갱신, slerp는 구면 유지. ablation(Fixed 6.69, No slerp 6.60, Ours 5.98).

**Q8. 곡률과 IVD를 정의하고 차이를 설명하라. `t_0 = 0`에서 IVD가 Euler 1스텝 오차와 같음을 보여라.** 요점: 정의와 직관, 1스텝 도착점 `Z_0 + Z_dot_0`이라 오차 `||(Z_1 - Z_0) - Z_dot_0||^2`.

**Q9. 확산 모델(DDPM)과 rectified flow를 경로, 학습 대상, 샘플러, 속도 측면에서 비교하라.** 요점: 4.4절 표. 노이즈 예측과 속도 예측은 아핀 변환(`u = (x - eps)/t`, 직선 경로).

**Q10. classifier-free guidance를 베이즈 정리로 유도하고 flow matching의 식을 쓰라.** 요점: `grad log p_{t|Y} = grad log p_t + grad log p_{Y|t}`, 분류기 항을 차이로 치환해 `(1-w) grad log p_t + w grad log p_{t|Y}`. 가우시안 경로의 `u = a_t x + b_t score`로 `u~ = (1-w) u(x) + w u(x|y)`. 숫자 `w = 3`, `(1,0)`, `(2,1)` -> `(4,3)`.

### 계산 문제 (정답 포함)

1. `X_0 = -2`, `X_1 = 6`, `t = 0.75`일 때 `X_t`와 정답 속도? `X_t = 0.25 x (-2) + 0.75 x 6 = 4.0`, 속도 `8`.
2. 같은 입력에 정답 2, 6, 10이 나오는 경우 MSE 최적 출력과 최소 MSE? 평균 6, `((16 + 0 + 16)/3) = 10.67`.
3. 타겟이 `x_1 = 4`로 고정된 조건부 flow에서 `t = 0.6`, `x = 2.8`의 속도? `(4 - 2.8)/(0.4) = 3`. (확인: `X_0 = (2.8 - 2.4)/0.4 = 1`, `4 - 1 = 3`.)
4. `dx/dt = 2` 상수 속도의 Euler 1스텝 오차? 0. `dx/dt = 3 - x`, `x_0 = -1`의 Euler 2스텝 도착점? 2.000.
5. 소스 `A(0,0)`, `B(0,2)`, 타겟 `C(4,2)`, `D(4,0)`에서 `A->C`, `B->D`의 비용 합과 reflow로 풀어 `A->D`, `B->C`로 이은 비용 합? 각 `sqrt(16+4) = 4.472`, 합 8.944. 풀면 각 4, 합 8.0.
6. CFG에서 `u(x) = (0,1)`, `u(x|y) = (2,3)`, `w = 4`일 때 `u~`? `(1-4)(0,1) + 4(2,3) = (-0,-3) + (8,12) = (8, 9)`.
7. 경로 `z(t) = (4t, 2 sin(pi t))`의 곡률 `S`와 `IVD(t_0 = 0)`? `Z_1 - Z_0 = (4,0)`, `z' = (4, 2 pi cos(pi t))`, `S = (2 pi)^2/2 = 19.74`, `IVD = (2 pi)^2 = 39.48`.
8. 직교하는 단위 벡터를 `zeta = 0.4`로 섞은 lerp의 길이? `sqrt(0.36 + 0.16) = 0.721`. slerp는 1.

### O/X 확인

1. flow matching은 normalizing flow와 같은 학습 방식이다. (X)
2. CFM 손실이 0이 되지 않는 것은 학습이 잘못된 것이다. (X, 정답들의 분산이 바닥)
3. 1-rectified flow의 학습식은 선형 보간 flow matching과 같다. (O)
4. reflow 후에는 새 쌍의 선형 보간의 중간 분포가 원래와 같다. (X, 끝점만 같음; 보존되는 것은 rectified flow와 그 보간 과정의 중간 분포)
5. FLUX.1 Kontext는 reflow로 빨라졌다. (X, 증류)
6. CFG에서 `w = 1`은 가장 강한 guidance이다. (X, guidance 없음)
7. IVD는 Euler 1스텝 생성 오차와 직접 연결된다. (O, `t_0 = 0`)
8. 곡률이 낮으면 항상 FID가 낮다. (X)
9. RK-45는 NFE가 45라는 뜻이다. (X, 적응형 Runge-Kutta 5(4)차 solver)
10. 가짜 쌍만으로 reflow하면 1스텝은 좋아지고 full-step은 나빠질 수 있다. (O)

## 용어집

| 용어 | 뜻 |
|---|---|
| ODE | 상미분방정식. 위치 변화율이 현재 위치와 시간의 함수인 식 `dX/dt = u_t(X)` |
| Euler법 | 현재 속도로 보폭 h만큼 직진하는 가장 단순한 ODE 풀이 |
| Midpoint법 | 반 걸음 가서 속도를 다시 재고 그 속도로 한 걸음 가는 2차 풀이 (스텝당 NFE 2) |
| NFE | 샘플링 때 신경망을 부르는 횟수, 생성 비용의 단위 |
| RK45 | 적응형 스텝의 5(4)차 Runge-Kutta solver (NFE는 허용 오차로 정해짐) |
| 분포, 샘플, 밀도 | 값이 나오는 규칙, 거기서 뽑은 값, 규칙의 곡선(넓이 1) |
| marginal | 다른 변수를 합/적분해 없앤 분포 |
| 확률 경로 `p_t` | `p_0 = p`에서 `p_1 = q`로 가는, 시각마다 유효한 분포의 열 |
| flow `psi_t(x)` | x에서 출발한 점이 시각 t에 있는 위치를 주는 변환(워핑) |
| 속도장 `u_t(x)` | 위치 x, 시각 t의 방향과 빠르기 (flow의 시간 미분) |
| 생성(generate) | 속도의 flow가 `psi_t(X_0) ~ p_t`를 만족함 |
| 연속 방정식 | 확률 질량 보존을 나타내는 `dp/dt + div(p u) = 0` |
| coupling `pi_{0,1}` | `(X_0, X_1)` 쌍을 짝짓는 규칙(독립, OT, reflow 등) |
| 조건부 flow/속도 | 타겟 점 `x_1`(또는 쌍) 하나에 대한 flow/속도 |
| marginalization trick | 조건부 속도의 사후 평균이 marginal 속도이고 marginal 경로를 생성한다는 정리 |
| FM 손실, CFM 손실 | marginal 속도에 대한 MSE(계산 불가), 조건부 속도에 대한 MSE(계산 가능). gradient 같음 |
| simulation-free | 학습 중 ODE를 풀지 않는 것 |
| score | `grad_x log p(x)`, 확률이 오르는 방향의 화살표 |
| score matching | score를 신경망으로 회귀하는 학습 (확산 모델의 다른 이름) |
| diffusion/forward, generative/reverse | 노이즈를 섞는 과정, 노이즈를 걷는 생성 과정 |
| 가우시안 경로 | `N(alpha_t x_1, sigma_t^2 I)` 꼴의 조건부 경로 (OT, VP 등) |
| OT 경로 | `alpha_t = t`, `sigma_t = 1 - t`인 직선 경로 |
| VP 경로 | 분산 보존(`alpha^2 + sigma^2 = 1`) 확산 경로 |
| 노이즈 예측 `eps_theta` | 확산 모델이 맞추는 노이즈 (속도, score와 아핀 관계) |
| conditional model | 레이블/텍스트 `y`를 입력해 `q(x_1|y)`를 모델링 |
| classifier guidance / CFG | 분류기 기울기로 / 조건부-무조건 차이로 조건 방향 외삽 |
| rectified flow | 선형 보간 + 속도 회귀로 정의된 ODE. `X`(보간 과정)와 `Z`(ODE 과정) 구분 |
| 재배선(rewiring) | 교차하던 쌍을 교차점에서 갈아타 교차 없는 쌍으로 이은 것 (슬라이드 용어) |
| reflow | 학습된 flow가 만든 새 쌍으로 다시 학습하는 반복 |
| k-rectified flow | k번 reflow한 flow `Z^k` |
| transport cost | 점의 이동 거리 `E c(Z_1 - Z_0)` |
| straight coupling | 선형 보간 경로가 교차하지 않아 reflow의 고정점인 쌍 |
| 증류(distillation) | `Z_0 -> Z_1`을 한 번에 내는 신경망을 따로 학습 (reflow와 다름) |
| LADD, guidance distillation | FLUX.1 Kontext가 쓴 증류 기법의 이름들 |
| fake pair / real pair | 모델이 만든 샘플의 쌍 / 실제 이미지 `X_1`의 역변환과의 쌍 |
| drift | reflow 반복으로 생성 분포가 실제 분포에서 이탈하는 현상 |
| 재구성 오차 `L_recon` | 이미지를 역방향 후 정방향 ODE로 되돌렸을 때의 오차 (perturbed는 노이즈 추가) |
| conic reflow | real pair 주변을 slerp 섭동으로 감독하는 reflow. balanced는 fake와 번갈아 |
| slerp | 구면 선형 보간. 두 노이즈의 노름을 유지 |
| 곡률 `S` | 경로 전체의 직선 이탈 평균 (0이면 직선) |
| IVD | 시작 시점의 속도 편차. 1스텝 생성 오차와 동일 |
| FID, Precision, Recall | 생성 분포 대 실제 분포 거리(낮을수록), 품질, 다양성(높을수록) |
| latent | 자동 인코더가 압축한 이미지 표현. 현대 모델은 여기서 flow matching |
| in-context 편집 | 참조 이미지와 지시문을 조건으로 생성/편집 (FLUX.1 Kontext) |
| 3D RoPE | 시공간 `(t, h, w)` 좌표를 쓰는 회전 위치 임베딩 |

## 더 읽을 거리

이 장은 아래 논문을 열어 읽고 쓴 것이다(arXiv 번호). 슬라이드 인용 중 직접 읽지 않은 것은 따로 표시한다.

- **Lipman et al. (2022), *Flow Matching for Generative Modeling*, arXiv 2210.02747.** CFM 손실, 가우시안/OT 경로, ImageNet 실험(Table 1, 2), solver 비교(Fig. 7). 3-5절의 근거.
- **Liu, Gong, Liu (2022), *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow*, arXiv 2209.03003.** rectified flow, reflow, Theorem 3.3/3.5/3.6/3.7, 곡률 정의. 6-7절의 근거.
- **Albergo, Vanden-Eijnden (2022), *Building Normalizing Flows with Stochastic Interpolants*, arXiv 2209.15571.** 슬라이드 p15 인용 중 하나. 이 장에서는 인용 표기만 확인.
- **Lipman et al. (2024), *Flow Matching Guide and Code*, arXiv 2412.06264.** NeurIPS 2024 튜토리얼의 문서판. 조건부 모델과 CFG(4.10절), 다중 샘플 coupling. 5절의 근거.
- **Kim, Kwon, Jeong, Uh (2025), *Balanced Conic Rectified Flow*, NeurIPS 2025, arXiv 2510.25229.** 슬라이드 p47-p56의 논문. 9-11절의 근거.
- **Labs et al. (2025), *FLUX.1 Kontext: Flow Matching for In-Context Image Generation and Editing in Latent Space*, arXiv 2506.15742.** 8절의 근거.
- **Ho, Jain, Abbeel (2020), *Denoising Diffusion Probabilistic Models*, arXiv 2006.11239.** 확산 복습(기초 4).
- **Song et al. (2021), *Score-Based Generative Modeling through Stochastic Differential Equations*, arXiv 2011.13456.** score, SDE와 probability flow ODE(4.3절).
- 슬라이드 p30 인용(직접 읽지는 않음): Zheng et al. (2023) *Guided Flows for Generative Modeling and Decision Making*, Yariv et al. (2023) *Mosaic-SDF*, Vyas et al. (2023) *Audiobox*, Esser et al. (2024) *Scaling Rectified Flow Transformers for High-Resolution Image Synthesis*, Polyak et al. (2024) *Movie Gen*. 슬라이드 p27 인용(읽지 않음): Nichol et al. (2021) *GLIDE*.
- NeurIPS 2024 튜토리얼 페이지(슬라이드 p57의 링크)와 `github.com/black-forest-labs/flux`.

## 부록: 읽기 안내

### A. 출처 태그

| 태그 | 뜻 |
|---|---|
| (슬라이드) / (슬라이드 이미지) | 슬라이드에 적힌 글 또는 그림에서 읽은 것 |
| (논문) | 논문 원문(본문, 표, 그림 캡션)에서 확인한 것 |
| (강의) | 교수의 발언(전사에서 확인, 시각 표기) |
| (일) | 일반 지식 또는 필자가 직접 그린 도식, 직접 계산한 숫자 예 |
| (추정) | 근거가 약한 필자의 해석 |
| `확인 불가` | 자료에서 확인되지 않음 |

### B. 전사 오인식 정정 (CLOVA 자동 인식)

| 전사 표기 | 뜻으로 읽은 것 |
|---|---|
| 클로우 베이스 모델, 클로우 매칭 | flow-based model, flow matching |
| 노멀 라이딩 클로우 | normalizing flow |
| 벨로스키, 벨로시티, 밸러스티 | velocity |
| 마지널 라이즈, 마지막 | marginalize, marginal |
| 포스트, 코스트 | cost (transport cost) |
| 리와이어, 리바이어 | rewire (또는 reflow 문맥) |
| 미니얼 인플레이션, 인터폴레이션 | interpolation |
| 컨디셔널 플로 | conditional flow |
| 페이스 바이 프리밸런스, 크리스 파이어 프리 | classifier-free guidance |
| 플러스, 플러스 콘텍스트 | FLUX, FLUX Kontext |

심하게 훼손된 구간(26:53 이후 일부, 41:00-43:45, 53:37-54:36 이후, 1:00:37 전후, 1:10:46 이후 일부)은 문장이 확정되지 않아 `확인 불가`로 처리했다.

### C. 슬라이드-절 대응

| 슬라이드 | 절 | 슬라이드 | 절 |
|---|---|---|---|
| p1 제목, p2 목차 | (생략) | p32-p33 | 6.1, 6.2 |
| p3 | 1.1 | p34-p38 | 6.3-6.7 |
| p4-p5 | 1.2, 1.3 | p39 | 7.1 |
| p6-p8 | 1.4-1.6 | p40 | 7.2 |
| p9 | 2.1 | p41 | 7.3 |
| p10-p11 | 2.2, 2.3 | p42 | 7.4 |
| p12-p14 | 2.4-2.6 | p43-p45 | 8.1-8.3 |
| p15-p16 | 3.1, 3.2 | p46 | 8.4 |
| p17-p19 | 3.3-3.5 | p47-p48 | 9.1, 9.2 |
| p20 | 3.6 | p49-p51 | 9.3-9.5 |
| p21-p22 | 3.7, 3.8 | p52-p53 | 10.1, 10.2 (10.3은 종합) |
| p23 구분, p24-p27 | 5.1-5.4 | p54-p56 | 11.1-11.3 |
| p28-p30 | 5.5-5.7 | p57 참고문헌 | 12 |
| p31 목차 | (생략) | | |

생략한 슬라이드: p1(제목), p2와 p31(목차), p23(구분 제목), p57(참고문헌, 12절에서 목록으로 소개). 나머지 52쪽은 모두 이미지로 삽입하고 풀이했다. p7과 p8은 같은 틀의 강조만 바뀐 연속 슬라이드, p17-p19와 p35-p38은 같은 그림에 항목을 덧붙이는 build 슬라이드다.

### D. 해결된 불확실성과 남은 불확실성

**해결된 것 (이전 판 대비)**

- "RK-45 = NFE 45?": **아니다.** SciPy RK45(적응형 5(4)차 Runge-Kutta)이며 CIFAR-10의 NFE는 104-127(논문). LSUN의 NFE는 확인 불가.
- "FLUX가 reflow를 쓰는가": **쓰지 않는다.** rectified flow 목적 + 증류(LADD, guidance distillation)(논문).
- "slerp와 `zeta`의 관계": 논문 식 (7)로 확인(`zeta`는 보간 비율).
- "conic 이름의 유래": 논문이 "경로들이 원뿔 모양"이라고 명시(3.3절).
- p41(d) 그래프: transport cost는 급감이 아니라 완만한 감소(이전 판 오기 정정).
- "p49-p50 서술": p49는 재구성 실험, p50이 KL 그래프(이전 판 귀속 정정).
- "재배선 용어": 슬라이드 p39-p40의 표기이며 교수의 38:09 발언으로 귀속한 이전 판의 오류를 정정(슬라이드 용어).
- "수천 번 호출": 강의는 50번만 언급(이전 판의 근거 없는 표현 삭제).

**남은 것**

- p6의 코기 사진 "x"의 의도, p21 영상의 구체적 내용, p52-p53의 `Z_{0,K}`의 `K`(확인 불가, 추정만).
- 53:37-54:36 교수의 자기정정의 구체적 내용(전사 훼손).
- p41(d)와 p55 그래프의 정확한 눈금값(그래프 근사).
- 이 장의 1차원 시뮬레이션(6-7절)과 토이(9절)는 **이상적 속도장/유추 실험**이며 신경망 학습 결과가 아니다.
- Kim 2025의 결과는 이미지 데이터(CIFAR-10, ImageNet 64, LSUN)로 한정되고 비디오나 대형 text-to-image 모델에서의 효과는 확인 불가.
