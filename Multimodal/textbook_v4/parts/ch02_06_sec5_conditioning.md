## 5. 조건부 생성과 Guidance (슬라이드 p23-p30)

지금까지의 모델은 "데이터 분포에서 아무 샘플이나" 만든다. 그러나 실제로는 "허스키 사진을 만들어 줘", "이 저해상도 이미지를 고해상도로", "이 문장대로 그려 줘"처럼 **원하는 것을 지정**하고 싶다. 이 절은 flow matching에 조건을 넣는 방법(p24-p27)과 조건의 영향을 키우는 guidance(p28-p30)를 다룬다. 슬라이드 p23은 "Conditioning and Guidance"라는 제목만 있는 구분 슬라이드라 따로 풀이하지 않는다.

![p24 Conditioning and Guidance: Goal: learn q(x_1 | y), 레이블 Y in R^k](figures/02_p24.png)

### 5.1 p24: 목표는 조건부 분포 `q(x_1 | y)`

슬라이드 p24의 위쪽 파란 상자는 **"Goal: learn `q(x_1 | y)`"** 이다. 그림은 p6과 같은 틀(소스 `X_0 ~ p`, 데이터 공간 `R^d`, 타겟 `q`)이고, 오른쪽에 허스키 사진과 문자열 **"Husky"** 가 쌍으로 괄호에 묶여 있으며 "Label `Y in 𝒴 ⊆ R^k`"라고 적혀 있다. 타겟 분포 `q` 위의 점에서 허스키 사진으로 가는 선이 그어져 있다. (슬라이드)

무엇이 달라졌는지 정리하자. 지금까지는 `q(x_1)`(모든 이미지의 분포)에서 샘플을 만드는 **무조건(unconditional)** 생성이었다. 이제는 데이터가 `(이미지, 레이블)` **쌍** `(x_1, y)`로 주어진다. 목표는 레이블 `y`가 주어졌을 때의 조건부 분포 `q(x_1 | y)`를 학습하는 것이다. 예를 들어 `y = "Husky"`이면 허스키 사진들만의 분포이고, 모델은 `y`를 바꿔 넣을 때마다 그 레이블의 분포에서 샘플을 만들어야 한다.

**레이블 `y`는 숫자 벡터여야 한다.** 슬라이드의 `Y ⊆ R^k`가 이를 뜻한다. 예를 들어 ImageNet처럼 클래스가 1,000개라면 "Husky"는 해당 위치만 1인 **one-hot 벡터**(길이 `k = 1000`)나 학습되는 **클래스 임베딩**(길이 k의 실수 벡터)이다. 텍스트라면 문장을 인코더에 통과시킨 벡터(들)다. 슬라이드는 y가 어떤 인코더의 출력인지 정하지 않는다(확인 불가). 중요한 것은 y가 "신경망에 넣을 수 있는 숫자"라는 점이다. 교수는 이 슬라이드에서 "단순히 클래스 레이블을 붙여 주는 설정으로 시작하겠다"고 했다(강의 29:39-30:33).

> 🎓 강의 메모: 교수는 "무작위 생성 모델에서는 아무 샘플이나 뽑으면 되는데 실제로는 허스키 사진을 만들어 주세요처럼 원하는 걸 지정하고 싶다"는 동기를 먼저 설명했다. 지금까지 쓴 "conditional"(타겟 한 점 `x_1`을 조건으로 하는 수학적 도구, p17)과 이번의 "conditional"(레이블 `y`가 입력)이 서로 다른 층위임도 짚었다(강의 20:08, 30:33).

![p25 Conditional Models: 레이블에 조건부인 marginal 확률 경로와 marginal 속도](figures/02_p25.png)

### 5.2 p25: 레이블에 조건부인 확률 경로와 속도

슬라이드 p25의 위 중앙에는 **`p_{t,1|Y}(x, x_1 | y) = p_{t|1}(x | x_1) q(x_1 | y)`** 가 적혀 있다. 왼쪽에는 두 식이 있다. 위쪽은 "Marginal probability path conditioned on a label": **`p_{t|Y}(x | y) = E_{X_1}[ p_{t|1}(x | X_1) | Y = y ]`** 이고, 아래쪽은 "Marginal velocity conditioned on a label": **`u_t(x | y) = E[ u_t(X_t | X_1) | X_t = x, Y = y ]`** 이다. 오른쪽에는 두 그림이 있는데 위 그림은 `p`(소스)에서 `q(x_1 | y = "Husky")`(타겟의 **한 봉우리만 진하게**)로 가는 경로 `p_t`이고, 아래 그림은 같은 틀에 허스키 사진과 `u_t(x | y = "Husky")`라는 이름의 속도 화살표를 보인다. (슬라이드)

식을 3절의 것과 나란히 놓고 보면 "평균을 내는 분포가 `q(x_1)`에서 `q(x_1|y)`로 바뀐 것"이 전부다. 3절에서는 `p_t(x) = E_{X_1 ~ q}[p_{t|1}(x|X_1)]`이었다. 이제는 `X_1`이 해당 레이블의 이미지들 사이에서만 뽑힌다(`X_1 ~ q(.|y)`). 맨 위의 식이 이 약속을 정확히 말한다. 확률 경로의 결합은 `p_{t|1}(x|x_1) q(x_1|y)`로 쓰이며, 이는 **조건부 경로 `p_{t|1}(x|x_1)`이 `y`에 의존하지 않는다**(타겟 점 `x_1`이 정해지면 `y`는 더 이상 경로에 영향을 주지 않는다)는 가정을 넣은 것이다. 직관적으로도 맞다. 직선으로 `x_1`로 가는 규칙은 그 사진이 허스키인지 코기인지 몰라도 같다.

그러므로 3절의 모든 정리가 **그대로** 성립한다. 조건부 속도를 사후확률로 평균하면 `y`에 조건부인 marginal 속도 `u_t(x|y)`이고, 이것이 `p_{t|Y}(x|y)`를 생성하며, CFM 손실과 FM 손실의 gradient가 같다. 증명은 3절과 같다. `q(x_1)`을 `q(x_1|y)`로 바꾸기만 하면 된다(논문 Flow Matching Guide 4.10절). 그림의 윗줄이 `p_{t|Y}`(점 구름의 영화), 아랫줄이 `u_t(x|y)`(그 영화를 만드는 화살표 장)다.

**"허스키" 조건에서는 소스에서 출발한 점이 허스키 봉우리 쪽으로만 흘러가고, "코기" 조건에서는 코기 봉우리 쪽으로 흘러간다.** 같은 소스에서 출발해도 y가 다르면 화살표 장이 달라서 도착하는 곳이 다르다. 이를 한 장의 신경망으로 만드는 방법이 p26이다.

![p26 Conditional Models: Train same neural network on all conditions, L_CFM과 u_t^theta(x|y)의 정의](figures/02_p26.png)

### 5.3 p26: 모든 조건을 한 신경망으로 학습한다

슬라이드 p26의 왼쪽에는 "Train same neural network on all conditions:"와 손실식 **`L_CFM(theta) = E_{t, (X_0, X_1, Y) ~ pi_{0,1,Y}} || u_t(X_t | X_1) - u_t^theta(X_t | Y) ||^2`** 가 있고 아래에 **"where `u_t^theta(x|y): [0,1] x R^d x R^k -> R^d`"** 라고 쓰여 있다(`R^k`가 파랗게 강조되어 있다). 오른쪽에는 두 그림이 있다. 위는 `u_t^theta(x | y = "Husky")`, 아래는 `u_t^theta(x | y = "Corgi")`이고, 같은 소스 `p`에서 각각 다른 봉우리(허스키, 코기)로 가는 경로를 보인다. (슬라이드)

손실식은 3절의 CFM과 **오직 한 군데**만 다르다. 신경망의 입력에 `Y`(파랑)가 들어갔다. `u_t^theta(X_t | Y)`가 그것이다. 정답 `u_t(X_t | X_1)`은 여전히 `X_1 - X_0`다. 아래의 타입 표기를 읽자. `[0,1] x R^d x R^k -> R^d`는 "입력은 **시간 `t`(0과 1 사이의 수), 위치 `x`(d차원), 레이블 `y`(k차원)**이고 출력은 d차원 속도"라는 뜻이다. 이미지 모델이면 구체적으로 다음과 같다.

```
입력:  x_t  [B, 3, 256, 256]   (노이즈 섞인 이미지 또는 latent)
       t    [B]                (시간)
       y    [B, k]             (레이블 임베딩, 또는 텍스트 토큰들 [B, L, k])
출력:  u    [B, 3, 256, 256]   (속도, x_t와 같은 모양)
```

한 신경망이 모든 레이블을 학습하는 이유는 데이터를 공유해서 효율적이고, 서로 다른 레이블의 이미지들이 공유하는 구조(질감, 형태)를 한 모델이 배울 수 있기 때문이다. 교수의 설명(강의 30:33-32:18): 레이블별로 이미지를 모아 학습하되, 마지막에는 클래스 레이블에 대해 marginalize한 전체 flow matching 모델 하나에 레이블만 입력으로 추가한다. 그러면 허스키를 넣으면 허스키 쪽으로, 코기를 넣으면 코기 쪽으로 간다. "컨디셔널 플로 매칭을 한 이유가 이거예요. 데이터 샘플로도 컨디셔닝할 수 있지만 레이블로도 할 수 있습니다."

![p26 크롭: 조건부 CFM 손실과 입력 타입](figures/02_p26_crop_a.png)

크롭의 박스 안 식에서 파란 `Y`가 조건 입력이다. `t, (X_0, X_1, Y) ~ pi_{0,1,Y}`는 `(소스, 타겟, 레이블)` 세 개를 함께 뽑는다는 뜻이다. 데이터셋에서 `(이미지, 레이블)` 쌍을 하나 뽑고, 그 이미지를 `X_1`, 그 레이블을 `Y`, 새로 뽑은 노이즈를 `X_0`로 쓴다.

**레이블을 신경망에 어떻게 넣는가 (설계 선택의 의미).** 슬라이드는 이를 정하지 않는다(확인 불가). 일반적으로 쓰는 방식과 그것이 강조하고 희생하는 것을 정리한다(일).

| 방식 | 어떻게 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|
| 시간처럼 더하기(adaLN 등) | `y` 임베딩을 `t` 임베딩과 합쳐 각 층의 정규화/스케일에 주입 | 클래스처럼 **작고 전역적인 조건**을 모든 층이 쓰게 함. 싸다 | 문장처럼 구조가 있는 조건에는 표현력이 부족 |
| 입력에 채널로 연결 | 조건 이미지를 `x_t`와 채널 방향으로 이어 붙임 | **픽셀 단위로 정렬된 조건**(저해상도 이미지, 스케치)에 강함 | 정렬되지 않은 조건(텍스트)에는 부적합. 해상도가 같아야 함 |
| cross-attention | 이미지 토큰이 조건 토큰(텍스트)을 attention으로 읽음 | 텍스트의 **단어별 영향**을 위치마다 다르게 반영 | 이미지->텍스트의 일방향 |
| 토큰 이어 붙이기(sequence concat) | 조건 토큰을 이미지 토큰 옆에 붙이고 전체 attention | 조건과 이미지가 **서로를 양방향으로** 봄(FLUX.1 Kontext, 8절) | 시퀀스가 길어져 attention 비용이 커짐 |

이 표는 이 장 전체 주제인 "어떤 조건이 어디서 얼마나 영향을 주는가"의 기본 틀이다. 8절에서 FLUX.1 Kontext의 **토큰 이어 붙이기**를 논문으로 확인하고, 논문이 채널 연결을 먼저 시도했으나 더 나빴다고 보고한다는 사실을 인용한다(논문).

![p27 Conditional Models - Examples: Class Conditioning, Inverse Problems(Super-resolution), Text-2-Image](figures/02_p27.png)

### 5.4 p27: 조건의 예, 클래스, 역문제, 텍스트

슬라이드 p27에는 세 개의 예가 있다. **(1) Class Conditioning**: `(허스키 사진, "Husky")`. **(2) Inverse Problems**: "Super-resolution `64 x 64 -> 256 x 256`"이라는 설명 아래 새 두 마리와 검은 개를 담은 사진 네 장(`[Lipman et al. '22]` 인용)이 있다. 각 쌍에서 왼쪽이 저해상도 입력, 오른쪽이 생성된 고해상도로 보인다. **(3) Text-2-Image**: 텍스트 "A cozy living room with a painting of a corgi on the wall above a couch and a round coffee table in front of a couch and a vase of flowers on a coffee table"(`[Nichol et al. '22]`, GLIDE)와 그에 맞는 거실 이미지 네 장이 있다. 아래 작은 인용: Lipman 2022(Flow Matching), Nichol 2021(GLIDE). (슬라이드)

세 예는 **조건 `y`의 종류와 정렬 방식**이 다르다. 클래스는 `y`가 작은 벡터이다. **역문제(inverse problem)** 는 "저해상도 이미지로부터 고해상도를 복원하라"처럼 관측(결과)으로부터 원인을 추정하는 문제인데, 이때 `y`는 **같은 공간에 정렬된 이미지**다. `64 x 64 x 3 = 12,288`개의 숫자에서 `256 x 256 x 3 = 196,608`개의 숫자(16배)를 만들어야 하므로 **정답이 하나가 아니다**. 같은 저해상도 이미지에서 나올 수 있는 고해상도 이미지가 무수히 많다. 그래서 조건부 *분포*를 모델링한다. 텍스트는 `y`가 문장을 인코딩한 벡터들(토큰 수 L x 차원 k)이고 이미지와 정렬되어 있지 않다.

Lipman 논문은 ImageNet 64x64 -> 256x256 초해상에서 FM(OT 경로)을 평가했다(논문 Table 2, 숫자는 ImageNet 검증 세트 기준): **FM w/ OT: FID 3.4, IS 200.8, PSNR 24.7, SSIM 0.747**, 기준선 SR3는 FID 5.2, IS 180.1, PSNR 26.4, SSIM 0.762, 회귀(regression, 평균을 맞추는 모델)는 FID 15.2, IS 121.1, PSNR 27.9, SSIM 0.801이다(참고로 원본 이미지의 FID는 1.9, IS는 240.8). 읽는 법: **FID와 IS(분포의 품질과 다양성)는 생성 모델 FM이 좋고, PSNR과 SSIM(픽셀 단위 일치도)은 오히려 회귀 모델이 높다.** 회귀는 가능한 정답들의 평균을 내므로 흐릿해도 픽셀 오차는 작기 때문이다(기초 3의 사실). 논문은 PSNR/SSIM이 생성 품질의 좋은 지표가 아니고 FID와 IS가 더 낫다는 Saharia 등의 논의를 따른다고 쓴다. (논문)

> 🎓 강의 메모: 교수는 이 슬라이드에서 클래스 레이블, 저해상도 이미지를 고해상도로 복원하는 것, 텍스트를 조건으로 쓸 수 있다는 점을 소개했다(강의 32:18). 세부 수식이나 결과 숫자는 설명하지 않았다.

![p28 Guidance for Score Matching (diffusion model): Classifier Guidance와 Classifier-Free Guidance](figures/02_p28.png)

### 5.5 p28: Guidance, 확산 모델에서의 원래 형태

슬라이드 p28의 제목은 "Guidance for Score Matching (diffusion model)"이고 박스에 **"Guide unconditional model with classifier to sample from conditional distribution"** 이 있다. 두 식이 있다.

```
Classifier Guidance:        grad log p~_{t|Y}(x|y) = grad log p_t(x) + w * grad log p_{Y|t}(y|x)
Classifier-Free Guidance:   grad log p~_{t|Y}(x|y) = (1 - w) * grad log p_t(x) + w * grad log p_{t|Y}(x|y)
```

(슬라이드, 색이 입혀진 항: `p_t` 무조건 score = 초록, `p_{Y|t}` 분류기 = 보라, `p_{t|Y}` 조건부 = 파랑.)

![p28 크롭: classifier guidance와 classifier-free guidance 식](figures/02_p28_crop_a.png)

이 두 식을 **처음부터** 유도해 보자. 출발점은 베이즈 정리다. 조건부 분포는 `p_{t|Y}(x|y) = p_{Y|t}(y|x) p_t(x) / p_Y(y)`이다. 양변에 로그를 취하고 `x`에 대해 기울기를 구하면 `p_Y(y)`는 `x`와 무관해 사라지므로

```
grad log p_{t|Y}(x|y) = grad log p_t(x) + grad log p_{Y|t}(y|x)        (*)
(조건부 score)       (무조건 score)       (분류기의 score)
```

이다. 즉 **조건부로 가는 방향 = 무조건 방향 + "이 x가 레이블 y로 분류될 가능성을 키우는 방향"**이다. 이것을 쓰려면 분류기 `p_{Y|t}(y|x)`가 필요하고 이것이 **classifier guidance**다. 실제로는 분류기의 영향을 키워 더 레이블스러운 샘플을 얻기 위해 가중치 `w`를 곱한다(`w > 1`이면 강한 guidance). 슬라이드 첫 식이 이것이다. `w = 1`이면 (*)과 같고 `w = 0`이면 무조건이다.

그러나 분류기를 노이즈가 섞인 이미지 `x_t`에서 따로 학습해야 해서 번거롭다. **classifier-free guidance(CFG)** 는 (*)을 다시 써서 분류기를 없앤다. 분류기의 score를 `grad log p_{Y|t}(y|x) = grad log p_{t|Y}(x|y) - grad log p_t(x)`로 바꿔 첫 식에 넣으면

```
grad log p~ = grad log p_t + w ( grad log p_{t|Y} - grad log p_t ) = (1 - w) grad log p_t + w grad log p_{t|Y}
```

이다. 슬라이드의 둘째 식이다. **조건부 모델과 무조건 모델(둘 다 확산 score)만 있으면 된다.** 의미: 무조건 방향에서 조건부 방향을 향한 변화량 `(p_{t|Y} - p_t)`를 `w`배로 증폭한다. `w = 1`이면 조건부 모델 그대로, `w > 1`이면 조건 방향으로 **외삽**한다. 숫자 예: 각 점의 score가 무조건 `(1, 0)`, 조건부 `(2, 1)`이면 `w = 3`에서 `(1-3)(1,0) + 3(2,1) = (-2, 0) + (6, 3) = (4, 3)`이다. 그래서 CFG는 "샘플이 조건에 더 충실하도록 더 세게 민다"는 효과를 낸다. (일: 직접 유도)

![p29 Guidance for Flow Matching: Gaussian path로 학습한 속도장에서의 Classifier Guidance와 CFG](figures/02_p29.png)

### 5.6 p29: Flow matching에서의 guidance, 같은 식을 속도에 적용

슬라이드 p29의 제목은 "Guidance for Flow Matching", 첫 줄 "Assume a velocity field trained with **Gaussian paths**."이다. 두 식이 있다.

```
Classifier Guidance:        u~_t(x|y) = u_t(x) + w * b_t * grad log p_{Y|t}(y|x)
Classifier-Free Guidance:   u~_t(x|y) = (1 - w) * u_t(x) + w * u_t(x|y)
```

![p29 크롭: flow matching의 classifier guidance와 CFG 식](figures/02_p29_crop_a.png)

확산 식(p28)의 `grad log p`(score) 자리에 속도 `u`가 들어갔고, classifier guidance 식에는 시간에 따른 계수 `b_t`가 붙었다. 왜 이렇게 바뀌는가? **가우시안 경로에서는 속도와 score가 선형 관계 `u_t(x) = a_t x + b_t grad log p_t(x)`** 이기 때문이다(4절에서 유도, `a_t = alpha'_t/alpha_t`, `b_t = sigma_t (sigma_t alpha'_t / alpha_t - sigma'_t)`). 조건부에도 같은 관계 `u_t(x|y) = a_t x + b_t grad log p_{t|Y}(x|y)`가 성립한다. 그러면 p28의 score 식을 속도로 옮기는 것은 단순 대입이다.

- **classifier guidance**: `grad log p_{t|Y} = grad log p_t + grad log p_{Y|t}`의 양변에 `b_t`를 곱하고 `a_t x`를 더하면 `u_t(x|y) = u_t(x) + b_t grad log p_{Y|t}(y|x)`. 가중치 `w`를 곱하면 슬라이드의 첫 식이다.
- **CFG**: score 쪽 CFG `s~ = (1-w) s + w s_y`에 `u~ = a_t x + b_t s~`를 적용하면 `u~ = (1-w)(a_t x + b_t s) + w (a_t x + b_t s_y) = (1-w) u_t(x) + w u_t(x|y)`. `a_t x`는 `(1-w) + w = 1`이라 그대로 남고 `b_t`도 공통이라 사라진다. 슬라이드의 둘째 식이다. **시간에 따른 계수가 사라지기 때문에 CFG는 속도에 아주 간단하게 적용된다.** (논문 Flow Matching Guide 식 4.87-4.93, 일: 풀이)

> 🎓 강의 메모: 교수는 학생에게 "classifier-free guidance 안 배우셨어요?"라고 묻고, 예전 확산 모델에서 하던 CFG를 똑같이 하면 flow matching에서도 잘 된다고만 정리했다(강의 32:54-33:13, 전사 훼손). 이 슬라이드의 수식을 깊게 다루지는 않았다.

![CFG의 속도 벡터와 계산 흐름: 같은 신경망을 조건 있음/없음으로 두 번 호출하고 외삽(필자 도식)](figures/02_diag_cfg_vectors.png)

**(일: 직접 그린 도식)** 왼쪽 그림에서 초록 화살표 `u(x) = (1, 0)`는 무조건 속도, 파란 화살표 `u(x|y) = (2, 1)`은 조건부 속도다. `w = 1`이면 결과가 파란 화살표와 같다. `w = 2`이면 `(1-2)(1,0) + 2(2,1) = (3, 2)`, `w = 3`이면 `(4, 3)`, `w = 5`이면 `(6, 5)`로 **파란 화살표의 방향 연장선 위로** 점점 길어진다. 이것이 "조건 방향으로 외삽"이다. 오른쪽은 계산 흐름이다. 한 신경망이 `(x_t, t, y)`와 `(x_t, t, null)` 두 입력으로 **두 번 불리고**(그래서 NFE가 두 배), 두 출력을 `u~ = u(null) + w (u(y) - u(null))`로 섞은 속도로 ODE를 한 스텝 간다. 

**학습은 어떻게 하는가.** 하나의 모델이 조건부와 무조건을 모두 내려면 **학습 중 일부 확률로 레이블을 "빈 값(null, 논문 기호 ∅)"으로 바꿔서** 넣는다. Flow Matching Guide는 이를 손실 `E || psi'_t(X_0|X_1) - u_t^theta(X_t | (1 - xi) Y + xi ∅) ||`로 쓴다(`xi`는 베르누이 변수, 논문 4.10절). 그러면 같은 가중치가 `u(x|y)`와 `u(x|∅)`를 모두 낸다. 슬라이드에는 이 세부가 없고 확률 값도 명시되지 않는다(확인 불가).

**표로 확인 (무조건 `(1,0)`, 조건부 `(2,1)`).**

| w | `u~ = (1-w) u(x) + w u(x|y)` | 해석 |
|---|---|---|
| 0 | (1, 0) | 무조건 (조건 무시) |
| 1 | (2, 1) | guidance 없음 (조건부 그대로) |
| 2 | (3, 2) | 조건 방향으로 외삽 |
| 3 | (4, 3) | 더 강한 외삽 |
| 5 | (6, 5) | 매우 강함 (일: 지나치면 다양성과 품질이 떨어질 수 있다) |

**자주 하는 실수**: "w = 1이 가장 강한 guidance"가 아니다. **w = 1은 guidance가 없는 상태**이고 w > 1에서 외삽이 시작된다. FLUX.1 Kontext 논문은 flow matching 모델의 샘플링이 보통 50-250번의 guided 네트워크 평가를 쓰며, guidance는 가끔 채도가 과한 샘플 같은 시각적 아티팩트를 만들 수 있다고 지적한다(논문). 이 두 문제(느림, 아티팩트)를 해결하려고 증류(distillation)를 쓴다(8절).

![p30 Guidance for Flow Matching: Flow Matching with Classifier-Free guidance를 쓰는 논문 목록](figures/02_p30.png)

### 5.7 p30: CFG를 쓰는 flow matching 계열 논문들

슬라이드 p30은 p29와 같은 제목이고 식은 없으며 **"Flow Matching with Classifier-Free guidance:"** 아래에 다섯 편의 논문 인용만 있다. (1) *Guided Flows for Generative Modeling and Decision Making*, Zheng et al. (2023), (2) *Mosaic-SDF for 3D Generative Models*, Yariv et al. (2023), (3) *Audiobox: Unified Audio Generation with Natural Language Prompts*, Vyas et al. (2023), (4) *Scaling Rectified Flow Transformers for High-Resolution Image Synthesis*, Esser et al. (2024), (5) *Movie Gen: A Cast of Media Foundation Models*, Polyak et al. (2024). (슬라이드)

이 목록은 "flow matching + CFG가 이미지, 3D, 오디오, 비디오까지 이미 널리 쓰인다"는 증거 목록이다. 각 논문을 한 줄씩 소개한다. (일, 제목에서 알 수 있는 범위) **Guided Flows(2023)** 는 flow matching에 CFG를 체계적으로 적용한 논문이다(Flow Matching Guide가 CFG의 속도 식을 이 논문 덕으로 소개한다). **Mosaic-SDF**는 3차원 형상 생성, **Audiobox**는 자연어 프롬프트로 하는 오디오 생성, **Scaling Rectified Flow Transformers**는 Stable Diffusion 3의 논문으로 직선 경로(rectified flow)와 Transformer를 결합한 고해상도 이미지 생성, **Movie Gen**은 비디오 생성 모델이다. 슬라이드 p31의 목차에서 "Rectified flow" 덩어리로 넘어가기 전에 이 목록을 둔 의도는 "이 이론이 현대 모델의 기반"이라는 것을 보이는 것이라고 읽을 수 있다(추정). 오디오-비디오 쪽(9장)이 다루는 모델들도 대부분 이 틀을 쓴다.

### 5.8 Q&A: 강의 후반의 질문 두 개 (조건의 개수, 짝 데이터)

슬라이드는 아니지만 이 절의 주제와 이어지는 학생 질문이 두 번 있었다. 전사(CLOVA 자동 인식)가 많이 훼손되어 있으므로 큰 줄기만 정리한다. (강의)

**질문 1 (55:30-57:57): 조건은 하나만 쓸 수 있는가? 같은 조건이면 같은 결과인가?** 교수는 조건에 따라 도착하는 곳이 달라진다고 답했다(허스키 조건이면 허스키 분포 쪽으로, 다른 조건이면 다른 곳으로, 56:34). 그리고 "컨디션을 하나만 쓰는 건 설명드렸지만 사실 컨디션을 여러 개를 [동시에 쓸 수 있다]"며 텍스트와 이미지를 함께 조건으로 줄 수 있다고 했다(57:24). 또 같은 이미지를 조건으로 주어도 **무작위 요인에 따라 결과가 조금씩 달라진다**고 했다. 허스키 중에서 어떤 허스키가 나올지 모르는 것과 같은 불확실성이 여기에도 있다는 취지다(57:57). 필자 해석: 조건 `y`는 목적지의 "종류"만 정하고 목적지 안의 어느 점인지는 정하지 않으며, 시작 노이즈 `X_0`가 다르면 같은 조건에서도 `q(.|y)` 안의 다른 샘플이 나온다. 같은 시드(같은 `X_0`)이면 ODE가 결정적이라 같은 결과가 나온다는 것은 일반 사실이며 이 질문에서 직접 언급되지는 않았다. (일)

**질문 2 (59:44-1:01:46): 조건 쌍(이미지-조건)은 어떻게 준비하나?** 학생은 조건으로 텍스트나 다른 이미지를 줄 수 있는데 학습 데이터셋에서 "(이미지, 조건)의 쌍"을 어떻게 준비하는지 궁금해했다(전사 훼손). 교수는 "쌍들을 미리 준비해 둔다"고 하고 "어떻게 하느냐는 뒤에 아마 설명이 되는데 나중에 찾아보시죠"라며 자세한 설명을 미뤘다(1:01:27). 이어서 "보통 무언가를 만든다고 하면 데이터셋을 어떻게 만들까가 되게 중요하고 많은 논문들이 데이터셋 만드는 법을, 또는 데이터셋을 공개하지 않는다. 특히 대기업들이"라고 덧붙였다(1:01:46). 일반적으로는 이미지-캡션 쌍 수집, 편집 전후 이미지 쌍 합성, 사람의 라벨링 등이 쓰이지만 이것은 교수의 발언이 아니라 필자 보충이다. 8절의 FLUX.1 Kontext 논문이 "수백만 개의 관계 쌍 `(x | y, c)`를 수집, 선별했다"고만 쓰는 것이 같은 맥락이다(논문). (일)

**핵심 정리 (5절)**

- 조건부 생성의 목표는 `q(x_1 | y)`. 레이블 `y`를 신경망 입력에 추가(`u_theta(x, t, y)`)하고 손실은 3절 CFM과 같다. 3절의 정리가 `q(x_1)`을 `q(x_1|y)`로 바꿔 그대로 성립한다.
- 조건 `y`의 종류(클래스, 정렬된 이미지, 텍스트)에 따라 주입 방식(adaLN, 채널 연결, cross-attention, 토큰 이어 붙이기)이 다르다.
- guidance는 조건의 영향을 키우는 외삽이다. classifier guidance는 분류기의 기울기를, CFG는 조건부-무조건 차이를 `w`배로 키운다.
- flow matching의 CFG: `u~ = (1-w) u(x) + w u(x|y)`. 가우시안 경로에서 속도가 `a_t x + b_t * score`라서 score의 CFG가 속도에 그대로 옮겨진다. `w = 1`은 guidance 없음.
- CFG는 신경망을 두 번 불러 NFE가 두 배. 학습 때 일부 확률로 레이블을 null로 대체해 한 모델이 둘 다 낸다.

**자주 헷갈리는 점 (5절)**

- 이 절의 `y`(레이블)와 3절의 `x_1`(타겟 점 조건)은 별개다. 앞의 것은 사용자가 주는 **입력**, 뒤의 것은 학습용 **수학 도구**다.
- "조건을 주면 같은 결과만 나온다": 아니다. 조건은 분포 `q(x_1|y)`를 정하고, 시작 노이즈에 따라 그 안에서 샘플이 달라진다.
- "w를 크게 할수록 항상 좋다": 조건 충실도는 올라가지만 다양성이 줄고 아티팩트가 생길 수 있다.
- "CFG는 분류기가 필요하다": 그건 classifier guidance다. **CFG는 분류기 없이** 조건/무조건 두 출력만 쓴다.

**스스로 점검 (5절)**

1. Q. 조건부 속도의 정의 `u_t(x|y) = E[u_t(X_t|X_1) | X_t = x, Y = y]`는 3절의 정의와 무엇이 다른가? A. `X_1`이 `q(x_1)`이 아니라 레이블이 `y`인 `q(x_1|y)`에서 뽑힌다는 점만 다르다.
2. Q. `u_t^theta(x|y): [0,1] x R^d x R^k -> R^d`의 세 입력은? A. 시간 t, 위치 x(d차원), 레이블 y(k차원).
3. Q. CFG 식 `u~ = (1-w) u(x) + w u(x|y)`에서 `u(x) = (1,0)`, `u(x|y) = (3,2)`, `w = 2`이면? A. `(1-2)(1,0) + 2(3,2) = (-1,0) + (6,4) = (5, 4)`.
4. Q. classifier guidance와 CFG의 차이는? A. classifier guidance는 별도의 분류기 기울기가 필요하고, CFG는 한 모델이 조건부와 무조건을 모두 내서 그 차이로 대신한다.
5. Q. 베이즈 정리로 `grad log p_{t|Y} = grad log p_t + grad log p_{Y|t}`가 되는 이유는? A. `log p_{t|Y} = log p_{Y|t} + log p_t - log p_Y`이고 `p_Y(y)`는 `x`와 무관하므로 기울기에서 사라진다.
6. Q. 슈퍼해상도에서 회귀 모델의 PSNR이 FM보다 높은데 FID는 나쁜 이유는? A. 회귀는 가능한 정답들의 평균(흐릿한 이미지)을 내서 픽셀 오차는 작지만 분포의 사실감은 떨어지기 때문이다(기초 3).
