## 9. Reflow의 한계: 가짜 쌍만 쓰면 분포가 어긋난다 (drift) (슬라이드 p47-p51, 교수 연구실 연구)

여기서부터 슬라이드는 교수 연구실의 논문 Kim 등 *Balanced Conic Rectified Flow*(NeurIPS 2025, arXiv 2510.25229)의 그림이다. 교수는 "엄청 메이저 업그레이드는 아니고 저희 연구실에서 연구했던 업그레이드"라고 소개하며 "리플로우 하다 보면 오차가 생길 수밖에 없다"가 출발점이라고 했다(강의 1:02:24). 이 절은 **무엇이 문제인지**(p47-p51)를, 다음 절이 **어떻게 고치는지**를 다룬다. 용어 하나를 먼저 정한다. 앞으로 **fake pair(가짜 쌍)** 는 `(Z_0, v(Z_0))`처럼 **모델이 만든 샘플로 구성된 쌍**, **real pair(진짜 쌍)** 는 **실제 데이터 이미지를 포함한 쌍**이다.

![p47 Original Reflow process drift target distribution: (b) 1-Rectified flow, 재배선 Z_1 = v(Z_0), (c) 새 쌍의 선형 궤적, (d) 2-Rectified flow가 drifted!](figures/02_p47.png)

### 9.1 p47: 원래의 reflow는 타겟 분포를 이동(drift)시킨다

슬라이드 p47의 제목은 "Original Reflow process drift target distribution"이다. 네 패널이 있다. **(b) 1-Rectified flow learned by `(X_0, X_1)`**: 보라색 `X_0` 군집과 초록색 `X_1` 군집을 잇는 파란/초록 선이 교차하다 재배선된 모양. 가운데 **"Re-wiring `Z_1 = v(Z_0)`"** 이라는 글과 X자 아이콘. **(c) Linear trajectory** `Z_t = tZ_1 + (1-t)Z_0`: 소스 `X_0`(보라)에서 **빨간색 `Z_1` 군집**으로 가는 평행한 선들인데, 빨간 군집이 초록 `X_1` 군집과 **겹치지 않고 위/아래로 어긋나** 있고 **"drifted!"** 라는 빨간 상자가 붙어 있다. **(d) 2-Rectified flow learned by `(Z_0, Z_1)`**: 같은 어긋난 빨간 군집으로 향하는 선들에 또 **"drifted!"**. 우측 범례: `X_0`(보라), `X_1`(초록), `Z_1`(빨강), 그리고 Rectified flow / Linear interpolation trajectory의 선 색. 아래 문장: **"Since 1-Rectified Flow cannot perfectly match the target distribution, Reflow using only fake pairs becomes biased toward generated samples."** (슬라이드)

![슬라이드 p47의 원본 그림: 어긋난 Z_1 군집에 대한 reflow](figures/02_raw47_1.png)

**(슬라이드 안의 원본 이미지)** 원본을 보면 (b)에서 파란/초록 다발이 재배선되고 그 오른쪽의 새 쌍 그림 (c), (d)에서 **빨강 군집이 초록 군집(`X_1`, 진짜 데이터)과 다른 위치**에 있음이 분명하다. 이 어긋남이 이 절의 핵심이다. 원인을 단계별로 쓰자.

1. 1-rectified flow의 속도 `v`는 **완벽하지 않다.** 신경망이 유한한 데이터로 학습한 근사이기 때문이다.
2. 그 `v`를 따라 소스 `Z_0`를 보내 얻은 `Z_1 = v(Z_0)`(이 식의 `v(·)`는 ODE를 푼 변환)의 분포는 진짜 데이터 분포 `pi_1`과 **약간 다른** 분포 `pi_1'`이다.
3. reflow는 이 쌍 `(Z_0, Z_1)`로만 다시 학습한다. 정답으로 쓰이는 `Z_1`이 이미 어긋나 있으므로 2-rectified flow는 `pi_1'`을 **목표 분포로 착각**한다(그림 (d)의 drifted).
4. 3-rectified에서는 `pi_1'`이 또 어긋난 `pi_1''`가 된다. 오차가 **누적**된다.

비유하자면 **복사본을 복사하는 것**이다. 원본(진짜 데이터)을 한 번도 다시 보지 않고 복사본만 복사하면 세대마다 번진다. 슬라이드의 문장 "becomes biased toward generated samples"는 이 상태를 말한다. 앞서 미리 보았던 토이 시뮬레이션(아래 그림)으로 이 구조를 확인해 보자.

![복사본의 복사본 토이: 이전 세대가 만든 샘플 20개로 다시 학습할 때 분포가 어긋남(필자 유추 실험)](figures/02_diag_drift_toy.png)

**(일: 직접 그린 가상 유추 실험; reflow 자체의 시뮬레이션이 아님)** 가장 단순한 모델 "샘플의 평균과 표준편차를 맞춰 가우시안을 만든다"를 이전 세대가 만든 20개의 샘플로 반복 학습한다고 하자(실제 분포 `N(2, 0.5^2)`). 왼쪽 그림은 8번 시행에서 세대별 표준편차이다. 실제 값 0.5(점선)에서 세대가 갈수록 **흩어지고 평균적으로 줄어든다.** 오른쪽은 200번 시행의 `KL(실제 || 세대 분포)` 평균으로 세대가 지날수록 증가한다(1세대 0.14, 2세대 0.36, 3세대 0.55, 4세대 0.76, 5세대 1.09 ...). 슬라이드 p50 그래프와 같은 모양(오차의 단조 증가)이다. 이것은 reflow의 정확한 시뮬레이션이 아니라 "모델이 만든 데이터로 다시 학습하면 오차가 쌓인다"는 구조를 보이는 비유이다. 논문도 이 현상을 "self-consuming training"과 연결한다(논문 초록, 1절).

> 🎓 강의 메모: 교수는 "왼쪽처럼 플로우를 한번 배워 놓고 리와이어를 하고 났더니 원래 샘플은 초록색 안에 있어야 하는데 이 벨로시티를 따라가서 보니 오차가 발생했다. 그러면 리와이어해 놓은 걸 그대로 배우면 당연히 제너레이션이 틀려진다"고 설명했다(강의 1:02:24-1:03:33, 전사 훼손).

![p48 Distribution drift degrades the quality of full-step generation: 1-step은 Boosting, multi-step은 Degradation](figures/02_p48.png)

### 9.2 p48: 1스텝은 좋아지고 full-step은 나빠진다

슬라이드 p48의 제목은 "Distribution drift degrades the quality of full-step generation"이다. 왼쪽 열은 위에서 아래로 **1-Rectified flow**, 노란 화살표(**Reflow**), **2-Rectified flow**이다. 두 열이 있다. **1-step generation**(파란 직선 화살표): 위(1-rectified)에서는 `X_0`(보라)에서 쏜 화살표가 `X_1`(초록 군집)의 **위쪽 멀리** 주황 마름모(생성된 샘플, "Generated sample")에 도착한다. 아래(2-rectified)에서는 화살표가 초록 군집 안에 도착하고 **"Boosting"** 이라는 상자가 있다. **Multi-step generation**(빨간 곡선 화살표): 위(1-rectified)에서는 곡선이지만 군집 안의 마름모에 도착한다. 아래(2-rectified)에서는 곡선이 펴졌지만 도착점이 군집 위쪽 **바깥**이고 **"Degradation!"** 상자가 있다. 아래 범례: "Boosting 1-step generation quality (Blue)", "Degradation Multi-step generation quality (Red)". (슬라이드)

![p48 크롭 a: 1-step generation과 Boosting](figures/02_p48_crop_a.png)

참고로 이 그림은 개념도이고 수치 그래프가 아니다. 화살표의 방향과 길이는 "더 좋아졌다"의 질적 표현이며 실제 이미지 모델에서 같은 모양의 편차가 나온다는 보증은 아니다. 정량 증거는 다음 슬라이드 p49-p50의 재구성 오차와 KL 곡선이다.

크롭 a의 위 그림은 reflow 전, 아래 그림은 reflow 후다. 두 그림에서 파란 화살표의 길이와 방향이 바뀐 것이 보이는가? 위에서는 화살표가 초록 군집 위쪽 멀리까지 뻗고, 아래에서는 군집 중심 쪽으로 정확히 향한다. 이 변화가 "첫 속도가 평균이 아니라 개별 도착점을 향한다"는 곧기의 효과다. 오른쪽 상자 "Boosting"이 이 개선을 한 단어로 요약한다.

왼쪽 크롭은 1-step 열이다. 위 줄은 reflow 전(1-rectified flow)로, `X_0`에서 한 스텝으로 쏘면 `X_1` 군집 밖에 도착한다. 이것은 6절의 "첫 속도가 두 타겟의 평균을 향하므로 한 스텝은 뭉개진 평균에 도착한다"와 같은 현상이다. 아래 줄은 reflow 후로 같은 한 스텝이 군집 안에 도착한다("Boosting"). 직선화가 1스텝 정확도를 높인 것이다(7절의 성질 2).

![p48 크롭 b: Multi-step generation과 Degradation](figures/02_p48_crop_b.png)

오른쪽 크롭은 multi-step 열이다. 위 줄(reflow 전)에서는 곡선을 많은 스텝으로 정확히 따라가 군집 안에 도착한다. 이 도착이 정답에 가장 가깝다. 아래 줄(reflow 후)의 곡선은 더 곧아졌지만 **ODE를 정확히 풀어도 도착점이 군집을 벗어난다("Degradation!")**. 이유는 9.1에서 설명한 `pi_1'`이다. 2-rectified flow가 정확히 배운 것은 **어긋난 분포의 flow**이므로 ODE를 아무리 정확히 풀어도 목표(실제 데이터)가 아니라 어긋난 분포에 도착한다. 즉 **스텝을 늘려도 해결되지 않는 편향**이다.

이 슬라이드는 앞 절에서 본 숫자(CIFAR-10, RK45 FID 1-RF 2.58 -> 2-RF 3.36 -> 3-RF 3.96)와 정확히 맞는다. 1스텝은 378 -> 12.21 -> 8.15로 극적으로 좋아지지만 full-step은 조금씩 나빠진다. 한 문장으로 요약하자: **reflow는 1스텝 품질을 올리지만(Boosting), 가짜 쌍만 쓰면 full-step 품질을 해친다(Degradation).** 이 trade-off가 conic reflow의 동기다. 논문은 두 요인이 겹친다고 본다. 하나는 이 drift이고, 다른 하나는 이전 연구가 지적한 "합성 쌍으로 반복 학습하면 가중치 노름이 소멸하는 denoising autoencoder의 붕괴"이며, 논문은 자신의 핵심 통찰이 **오차 누적이나 가중치 소멸만으로는 설명이 안 되고 reflow 자체가 분포 drift를 일으킨다는 것**이라고 밝힌다(논문 1절).

**두 슬라이드(p47-p48)에서 얻을 결론의 숫자 감각.** 1-rectified flow가 목표 분포의 평균을 `0.1`(표준편차 단위)만큼 어긋나게 학습했다고 하자. 그러면 2-rectified flow는 이 어긋난 분포를 정답으로 삼으므로 목표와의 어긋남이 최소 `0.1`에서 시작한다. 그 flow도 다시 `0.1`만큼 어긋나면 3-rectified의 목표는 `0.2`, 다음은 `0.3`으로 오차가 **더해진다**(편향이 같은 방향이면). 이 때문에 reflow 횟수가 늘수록 어긋남이 커진다. 반대로 **1스텝 오차**는 곧기에 지배되어 reflow마다 줄고, 두 흐름이 서로 다른 방향으로 작동하는 것이 p48의 Boosting과 Degradation이다. 1스텝 정확도 향상(첫 속도의 평균 편향 제거)이 어긋남의 누적보다 클 때에만 총합이 이득이다. (일: 직관을 위한 단순한 산술, 논문의 정량 결과가 아님)

![p49 Drift of target distribution in the original Reflow process: pi_0, pi_1, pi_1' 도식과 fake/real 샘플의 재구성 비교](figures/02_p49.png)

### 9.3 p49: 가짜는 잘 돌아오고 진짜는 못 돌아온다 (재구성 실험)

슬라이드 p49의 제목은 "Drift of target distribution in the original Reflow process"이다. 왼쪽 도식: 회색 큰 원 `pi_0`(소스), 초록 타원 `pi_1`(진짜 타겟), 주황 타원 `pi_1'`(reflow된 모델이 만든 분포로 `pi_1`과 겹치되 어긋나 있다). 빨간 화살표는 "1 step forward sampling", 파란 화살표는 "1 step reverse sampling", 검은 짧은 화살표는 "Perturbation"이다(작은 범례). 오른쪽 표: 위쪽 머리글 **Fake**와 **Real**, 세로축 **Sample**(맨 위 줄), **Reconstruction non-perturbed**(가운데 줄), **Reconstruction perturbed**(맨 아래 줄). Fake 열의 비행기와 강아지 이미지는 모두 세 줄이 **비슷하고(similar, 웃는 얼굴)**, Real 열의 배와 비행기 이미지는 재구성 줄이 **달라지며(different, 놀란 얼굴)** 특히 perturbed 줄에서 더 다르다. (슬라이드)

![슬라이드 p49의 원본 그림](figures/02_raw49_1.png)

이 실험을 처음부터 읽자(논문 Fig. 2a). **재구성(reconstruction)** 이란 이미지를 flow를 **거꾸로**(역방향 ODE) 노이즈 쪽으로 보냈다가 다시 **정방향**으로 돌려 보내 원래 이미지로 돌아오는지를 보는 것이다. 완벽한 flow라면 가역이므로 원래 이미지가 그대로 돌아와야 한다. **perturbed 재구성**은 역방향으로 얻은 노이즈에 **작은 노이즈(`0.05 x eps`)를 더한 뒤** 정방향으로 돌린다. 연속적인 flow라면 노이즈를 조금 더해도 이미지가 비슷해야 한다. 결과: **fake 이미지(2-rectified flow가 만든 샘플)는 두 경우 모두 원래대로 돌아온다**(비슷, 웃는 얼굴). 반면 **real 이미지(실제 데이터)는 역-정방향만으로도 주된 대상이 사라지고 노이즈를 더하면 더 나빠진다**(달라짐). 논문의 해석: 2-rectified flow가 **fake 샘플에 과적합**되어 있다. (논문)

![Kim 등 Fig. 2: 2-rectified flow의 fake/real 재구성(a)과 2,3-rectified flow의 재구성 오차(b)](figures/02_paper_conic_fig2_recon.png)

**(논문 Fig. 2)** 왼쪽 (a)가 슬라이드의 그림이다. 오른쪽 (b)는 오차 막대그래프로 "Recon and P-Recon Errors for 2,3-rectified flow"이다. 막대는 **Recon Fake / Recon Real / Recon Difference / Perturbed Recon Fake / Perturbed Recon Real / P-Recon Difference**이다. 2-rectified flow에서 Recon Fake가 약 0.023, Recon Real이 약 0.033, 차이가 약 0.010이고, 3-rectified flow에서도 Real 쪽이 Fake보다 크다(논문 그림의 수치 약 0.0233, 0.0335, 0.0101 등을 읽음; 정확한 값은 논문 Fig. 2(b)). 그림의 핵심은 **real의 재구성 오차가 fake보다 항상 크다**(차이가 양수)는 것이다. 논문은 재구성 오차를 `L_recon(X) = E_{x~X} || x - v(v^{-1}(x)) ||^2`, 섭동 재구성 오차를 `L_{p-recon}(X, eps) = E_{x~X, z~pi_0} || x - v(v^{-1}(x) + eps z) ||^2`(`eps = 0.05`, 1-step Euler)로 정의하고, 두 값의 **fake-real 차이가 reflow가 진행될수록 커진다**고 보고한다. (논문)

**이 실험이 보이는 것.** 모델이 아는 영역은 **fake 샘플 주변**이고, 실제 데이터 주변에서는 flow가 부정확하다. 이는 reflow가 fake 쌍만 학습했기 때문이다. 실제 데이터 `x`는 학습 때 한 번도 정답(`Z_1`)으로 쓰이지 않았으므로 `v(x)`의 방향은 검증된 적이 없다. 교수의 설명(강의 1:05:20-1:06:36): 실제 샘플을 flow를 따라 거꾸로 보냈다가 다시 정방향으로 돌려 보면 fake 샘플은 거의 원래대로 돌아오지만 real 샘플은 많이 달라지고(오른쪽 사진들), 달라진 정도를 측정해 보면 reflow를 거듭할수록 커진다(1:07:07)는 것이다(전사 훼손, 의미 정리).

![p50 Drift of target distribution in the original Reflow process: 2차원 토이에서 reflow 횟수별 생성 샘플과 KL divergence](figures/02_p50.png)

### 9.4 p50: reflow 횟수가 늘수록 생성 분포가 목표에서 멀어진다

슬라이드 p50은 p49와 같은 제목이다. 왼쪽은 6개의 2차원 패널로 **1-Rectified flow, 2-, 3-, 4-, 5-, 6-Rectified flow**이다. 각 패널의 범례는 파랑 `pi_1`(Target Samples, 두 개의 반달 모양), 분홍 `pi_0`(Gaussian Samples, 아래의 두 개의 분홍 점 덩어리), 노랑 Generated Samples이다. 오른쪽은 "KL Divergence over Reflow steps" 그래프로 가로축이 reflow step(1-19), 세로축이 KL divergence(1.5-5.5)이다. 캡션: **"Figure 3: (a) As reflow steps increase, generated samples diverge from the target distribution. (b) This drift is further evidenced by the rising KL divergence from the real data distribution."** (슬라이드, 논문 Fig. 3)

![슬라이드 p50의 원본 그림: 두 반달 토이에서 reflow 단계별 생성 분포와 KL divergence 곡선](figures/02_raw50_1.png)

(a)의 읽는 법: 반달 모양의 파란 점(진짜 목표)에 노란 점(생성 샘플)이 겹쳐 있다. 1-rectified flow에서는 노란 점이 반달을 비교적 잘 덮고, 단계가 올라갈수록 **노란 점이 반달 밖으로 흘러나오고 모양이 흐트러진다**. (b)의 곡선은 이 어긋남의 정량화다. reflow step 1에서 KL이 약 **1.4**, step 5에서 약 **4.2**, step 7 이후 4.5-5 사이에서 정체하다가 step 19에서 약 **5.4**로 계속 상승한다(눈금 읽은 근사값). KL divergence는 "생성 분포가 실제 분포에서 얼마나 벗어났는가"를 재는 수치(0이면 같음)이므로 **reflow 단계마다 목표에서 멀어진다**는 증거다. 논문은 KL을 가우시안 혼합으로 근사해 측정했다고 밝힌다(논문 각주). 이 단계적 누적이 앞의 토이 유추(`02_diag_drift_toy`) 오른쪽 그림과 같은 모양이다.

여기서 중요한 구분을 하자. 두 반달 같은 **2차원 토이**는 곧음과 분포 정확도를 모두 눈으로 볼 수 있어서 이 문제를 보이기 좋다. 이미지 같은 고차원에서는 KL을 직접 구하기 어려워서 **FID와 재구성 오차**를 대신 쓴다(11절). 논문은 같은 현상이 CIFAR-10과 LSUN에서도 재구성 격차로 나타난다고 보고한다.

**KL divergence를 어떻게 읽을 것인가.** 같은 표준편차 `sigma`를 가진 두 가우시안의 KL은 `(평균 차이)^2 / (2 sigma^2)`이다(일반 공식). 그래서 KL `1.4`는 평균이 약 `1.67 sigma`, KL `5.4`는 약 `3.3 sigma` 어긋난 것에 해당하는 감각이다(비유일 뿐이며 이 그래프의 분포는 가우시안 혼합 근사임). 처음에는 반달 모양이 대략 맞고 reflow가 쌓이면 노랑 샘플이 파랑 반달의 밖에 상당히 많이 놓이는 것이 이 숫자의 시각적 의미다. 또 한 가지 읽을 점은 곡선이 **점점 평평해진다**는 것이다. 어긋남이 한없이 커지는 것이 아니라 어느 시점부터는 모델이 이미 틀린 분포에 안정적으로 맞춰지는 상태에 들어간다. 그래서 오차가 "누적되지만 발산하지는 않는다"고 읽을 수 있다(추정). 슬라이드의 그래프는 20 step까지만 그려져 그 이후는 확인 불가다.

**그래프의 선택 효과.** KL을 재는 방식은 가우시안 혼합으로 생성 분포와 목표를 각각 근사한 뒤 비교하는 것이므로 혼합 근사의 정확도가 숫자에 영향을 준다. 그러나 곡선이 단조롭게 오르는 경향 자체는 왼쪽 패널의 노란 점이 반달에서 이탈하는 그림과 일치하므로 근사 오차만으로 설명되지 않는다. 같은 토이를 6단계까지가 아니라 19단계까지 돌린 것도 "대략 5단계 이후에는 포화"를 보이려는 구성으로 보인다(추정).

![p51 Fake pair and Real pair: 구면 위의 노이즈 Z_0와 생성 이미지 Z_1(왼쪽, 가짜 쌍), 실제 이미지 X_1과 역방향으로 구한 Z_0,R(오른쪽, 진짜 쌍)](figures/02_p51.png)

### 9.5 p51: 가짜 쌍과 진짜 쌍

슬라이드 p51의 제목은 "Fake pair and Real Pair"이다. 왼쪽 그림(**Fake Pair**, 위에 "Generated Image"): 회색 구(노이즈 공간 `Z_0 ~ N(0, I)`)의 빨간 점들과 오른쪽 주황 타원 `Z_1 (= V(Z_0))`의 빨간 점들을 **빨간 점선**으로 잇고, 구에서 타원으로 가는 빨간 곡선 화살표 아래에 회색 나비 모양 아이콘(rectified flow 모델)이 있다. 식: **`(Z_0, v_theta(Z_0)) := (Z_{0,F}, Z_{1,F})`**. 오른쪽 그림(**Real Pair**, 위에 "Real Image"): 구 위에 `Z_{0,K}(V^{-1}(X_1))`라고 쓰인 점과 오른쪽 초록 타원 `X_1`을 잇는 **파란 점선**, 초록에서 구로 향하는 파란 곡선 화살표 아래에 같은 나비 아이콘. 식: **`(Z_{0,R}, X_1) := (v^{-1}(X_1), X_1)`**. (슬라이드)

![슬라이드 p51의 원본 그림 왼쪽: Fake pair, 노이즈 구에서 모델이 만든 이미지로](figures/02_raw51_1.png)

구의 크기는 노이즈 분포 `N(0, I)`가 사는 고차원 구면 껍질을 그린 것이다. 고차원 가우시안은 반지름 `sqrt(d)` 근처에 몰려 있어 "구"로 그리는 것이 적절하다. 이 점은 다음 절의 slerp가 구면 위에서 섞는 이유와 직결된다.

왼쪽 그림에서 회색 구는 노이즈 공간이다. 구 위의 빨간 점 여러 개가 점선으로 주황 타원의 점들과 이어지는 것은 **구 전체에 걸친 감독**이 있다는 뜻이다. 아래 곡선 화살표와 나비 아이콘은 이 짝이 모델의 순방향 ODE에서 나왔음을 나타낸다.

**fake pair**의 구성: 노이즈 `Z_0`를 뽑아 **정방향 ODE**를 풀어 `Z_{1,F} = v_theta(Z_0)`를 얻고 `(Z_{0,F}, Z_{1,F})`를 한 쌍으로 쓴다. 원래의 reflow가 쓰는 쌍이 이것이다. 노이즈에서 출발했으므로 **구 위의 모든 점이 균등하게 덮인다**(전 영역 감독, 장점). 하지만 `Z_{1,F}`는 생성된(가짜) 이미지다.

![슬라이드 p51의 원본 그림 오른쪽: Real pair, 실제 이미지를 역방향으로 노이즈에 보낸 쌍](figures/02_raw51_2.png)

**real pair**의 구성: 실제 이미지 `X_1`을 뽑아 **역방향 ODE**(`v^{-1}`, 속도의 부호를 반대로)를 풀어 노이즈 쪽 점 `Z_{0,R} = v^{-1}(X_1)`을 얻고 `(Z_{0,R}, X_1)`을 한 쌍으로 쓴다. 이 쌍의 이미지 쪽은 **진짜 데이터**이다. 이름이 "real pair"이지만 `Z_{0,R}`는 모델의 역방향 flow로 얻은 점이라 진짜 노이즈 샘플이 아니다. 논문도 이 점을 인정하고 "real pair라는 용어를 남용한다"고 쓴다(논문 3.2절). 역방향 ODE는 결정적이므로 이 변환이 가능하고(2.2절 flow의 가역성), 원래의 rectified flow 논문도 이를 선택적 도구로 소개했다. 그림의 `Z_{0,K}`는 K가 무엇을 뜻하는지 슬라이드에 설명이 없다(확인 불가; 같은 그림이 논문 Fig. 4에서는 `Z_{0,R}`로 읽힌다).

두 쌍의 장단을 표로 정리하면 다음과 같다.

| | fake pair `(Z_{0,F}, Z_{1,F})` | real pair `(Z_{0,R}, X_1)` |
|---|---|---|
| 출발점 | 노이즈 `Z_0 ~ N(0, I)` | 실제 이미지 `X_1` |
| 구성 방향 | 정방향 ODE(생성) | 역방향 ODE(inversion) |
| 이미지 쪽 | 모델이 만든 샘플(어긋날 수 있음) | **진짜 데이터** |
| 노이즈 쪽 | 진짜 노이즈 | 역방향으로 구한 점(근사) |
| 장점 | 노이즈 공간 전체를 균등하게 감독 | 실제 분포에 닻을 내림 |
| 약점 | 오차가 대물림되어 drift | 노이즈 쪽이 부정확하고 한 점만 보면 구 위 일부만 덮음 |

그렇다면 둘을 **섞어** 쓰면 되지 않을까? 이 아이디어를 다듬은 것이 다음 절의 conic reflow이다. 단, real pair의 노이즈 쪽 `Z_{0,R}`가 부정확하므로 **그 주변을 함께 감독**하자는 것이 "conic(원뿔)"이다.

> 🎓 강의 메모: 교수는 원래 reflow가 노이즈에서 생성한 샘플로만 짝을 만들었다고 짚고, 실제 데이터를 반영하려고 real sample을 flow를 거꾸로 따라가 노이즈 쪽으로 보낸 점을 쓰되 그 flow가 틀렸으므로 그 자리에 조금 **섭동(perturbation)** 을 주어 짝을 만든다고 설명했다(강의 1:08:11-1:09:41, 전사 훼손).

**핵심 정리 (9절)**

- 1-rectified flow는 불완전하므로 `Z_1 = v(Z_0)`의 분포 `pi_1'`는 진짜 `pi_1`과 다르다. 가짜 쌍만으로 reflow하면 `pi_1'`을 목표로 학습해 오차가 누적된다(drift).
- 결과: reflow는 1스텝 품질을 올리지만(Boosting) full-step 품질은 나빠진다(Degradation). CIFAR-10 RK45 FID 2.58 -> 3.36 -> 3.96.
- 증거: (1) 재구성 실험 - fake는 역-정방향으로 잘 돌아오고 real은 못 돌아오며 격차가 reflow 단계마다 커진다. (2) 2차원 토이 - 생성 샘플이 반달에서 점점 벗어나고 KL이 1.4에서 5.4로 증가.
- fake pair `(Z_0, v(Z_0))` 대 real pair `(v^{-1}(X_1), X_1)`: 후자는 이미지 쪽이 진짜 데이터이나 노이즈 쪽이 근사.

**자주 헷갈리는 점 (9절)**

- "ODE를 정확히 풀면 drift가 사라진다"는 오해: 아니다. 정확히 푼 해가 **어긋난 분포**의 flow이기 때문에 사라지지 않는다(Degradation).
- "drift는 곡률이 커져서 생긴다"는 오해: 반대로 flow는 더 **곧아지는데** 목표가 어긋난다. 곧음과 분포 정확도는 별개의 축이다.
- real pair의 `Z_{0,R}`는 **진짜 노이즈가 아니다**(역방향 ODE로 구한 점).
- "reflow는 해롭다"가 아니다. 1스텝 품질은 크게 좋아지고, 문제는 가짜 쌍만 쓸 때 full-step이 나빠진다는 점이다.

**스스로 점검 (9절)**

1. Q. fake pair만 쓰는 reflow가 drift하는 이유는? A. 1-rectified flow의 출력 분포 `pi_1'`가 실제 `pi_1`과 달라서, `pi_1'`을 정답 분포로 삼아 반복 학습하면 오차가 누적된다.
2. Q. p48에서 Boosting과 Degradation은 각각 무엇을 가리키나? A. reflow 후 1-step 품질 향상(Boosting)과 multi-step 품질 저하(Degradation).
3. Q. 재구성 오차를 어떻게 정의하나? A. 이미지를 역방향 ODE로 노이즈에 보냈다가 정방향으로 되돌려 원래와의 L2 오차 `E||x - v(v^{-1}(x))||^2`를 잰다. 섭동 재구성은 중간에 작은 노이즈(0.05)를 더한다.
4. Q. 재구성 실험에서 fake와 real의 결과 차이는 무엇을 뜻하나? A. 모델이 fake 샘플 주변에만 과적합되어 있고 실제 데이터 주변의 flow는 부정확하다는 뜻이다.
5. Q. real pair `(Z_{0,R}, X_1)`를 만드는 방법은? A. 실제 이미지 `X_1`을 역방향 ODE로 풀어 `Z_{0,R} = v^{-1}(X_1)`을 얻어 짝짓는다.
6. Q. p50 그래프의 KL divergence가 의미하는 것은? A. 생성 분포가 실제 분포에서 얼마나 벗어났는가. reflow step이 늘수록 증가(약 1.4 -> 5.4)해 drift를 증명한다.
