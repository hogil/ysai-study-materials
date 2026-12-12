### 6.14 심화: Fast-WAM 한 번의 추론(inference)을 숫자로 따라가기 (일, 일부 가정)

가정(앞의 논문 수치 + 다른 논문에서 가져온 추정): 카메라 3대 이미지를 이어 붙여 하나의 이미지로 만든다. VAE가 만드는 프레임당 토큰 수는 $N=192$다(LingBot-VA의 보고값, Fast-WAM 논문은 해상도를 명시하지 않음). 행동(action) horizon은 $h=32$, 행동 차원은 14, 은닉 폭은 Video DiT 3072 / Action DiT 1024다(후자만 논문).

| 단계 | 일어나는 일 | 모양 |
|---|---|---|
| 1 | 3대 카메라 이미지를 이어 붙임 → VAE 인코더 | $f_0$: 약 192 토큰 |
| 2 | 지시를 T5로 인코딩(모든 그룹이 cross-attention으로 읽을 글 임베딩(embedding)) | 글 임베딩 열 |
| 3 | **Video DiT 한 번**: $f_0$만 입력, 각 층의 K/V를 저장 | 192 토큰, 층별 K/V |
| 4 | 행동(action) 노이즈 $a^{(1)}\sim\mathcal N(0,I)$ 생성 | $32\times14$ |
| 5 | Action Encoder(MLP) → 행동(action) 토큰 | $32\times1024$ |
| 6 | **Action DiT 10 step**: 각 step마다 캐시된 $f_0$ K/V를 읽으며 속도 예측, Euler로 갱신 | step마다 32 토큰 |
| 7 | 행동(action) head → 행동 chunk | $32\times14$ |

주목할 점은 네 가지다. (i) 3번에서 영상 branch는 **한 번**만 일하고 이후 10번은 작은 행동(action) expert만 일한다. 큰 일꾼이 밑그림을 한 번 그리면 작은 일꾼이 열 번 다듬는 모양이다. (ii) 5-6번의 행동 토큰은 32개뿐이라 한 step의 계산량이 영상 토큰 192개보다 작다. (iii) 논문 4.1절은 CFG 1.0을 쓴다고 적는다. 이는 classifier-free guidance를 쓰지 않는 값이다. (iv) 이 7단계 중 **미래 영상은 한 번도 만들어지지 않는다.** 학습(training)에서 만든 미래 영상 표현이 3번에서 얻은 K/V 안에 "녹아 있다"고 기대할 뿐이다.

**LingBot-VA와 비교한 한 줄**: LingBot-VA는 7번 대신 (영상 3 step) → (행동(action) 10 step)을 **chunk마다 반복**하고 그 사이에 과거 K/V에 진짜 관측(observation)을 덧붙여 간다. 같은 "KV cache + MoT"라도 캐시에 **이력이 쌓이는** 점이 다르다(5.6절). 메모를 계속 이어 쓰는 쪽이 LingBot-VA이고, 처음 쓴 메모 한 장만 읽는 쪽이 Fast-WAM이다.

