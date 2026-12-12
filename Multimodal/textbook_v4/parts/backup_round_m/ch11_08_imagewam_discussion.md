## 7. ImageWAM: 비디오 백본 대신 이미지 편집 백본 (슬라이드 p35-p36)

### 7.1 동기와 구조 (p35)

![p35 Fast WAM → Image WAM: 이미지 편집 backbone을 쓰자](figures/11_p35.png)

(슬라이드 이미지) 제목 "Fast WAM → Image Wam". 슬라이드 설명: "Video backbone: 너무 무겁고, video generation 중에 wrong generation 같은 uncertainty 때문에 오히려 추론시 video generation 부분이 성능을 안 좋게 만든다. ⇒ **Image editing backbone의 prior를 사용하자.** (● Fast wam with image editing backbone)". 논문은 ImageWAM(Zhang et al. 2026, arXiv 2606.19531, 제목 "Do World Action Models Really Need Video Generation, or Just Image Editing?")이다.

**왜 영상이 아니라 이미지 편집인가 (논문 서론의 세 주장).** 로봇이 행동을 정하려면 영화 한 편이 필요한지, 도착한 모습 한 장이면 되는지가 쟁점이다. 논문은 영상 생성 WAM에 문제가 셋 있다고 본다. (1) 여러 프레임의 조밀한 미래 토큰 때문에 추론(inference)이 비싸고, (2) 행동(action)과 무관한 시간적, 외형적 세부까지 모델링하느라 용량을 쓰고, (3) 긴 미래를 상상하는 중에 생긴 **오류가 행동 예측을 오도할 수 있다**. 반면 이미지 편집 모델은 "소스 이미지를 글 지시에 따라 변환"하도록 학습되었으므로 (a) 지시와 변화의 정렬, (b) 한 장의 "끝 상태"라는 더 쉬운 대리 목표, (c) 작은 추론이 로봇 정책(policy)에 더 맞는다고 논문은 주장한다.

🎓 강의 메모: 교수는 ImageWAM으로 넘어가며 지금까지의 흐름을 정리했다(CLOVA 43:02-46:41). VLM에서 시작해 비디오와 별 관련 없는 곳에서 액션을 붙이고, 그다음 월드 모델을 가져와 "좋다"는 순서로 왔는데, 최근에는 반대로 월드 모델(비디오 모델)이 크고 무거우니 이미지 모델만으로도 똑같이 할 수 있다는 연구가 나온다는 것이다. 이미지 편집 모델은 입력 이미지와 지시를 받아 도착(결과) 이미지 하나만 만든다. 로봇이 움직이는 비디오 전체가 아니라 시작과 끝만 만들 줄 알면 액션을 배우는 데 충분하다는 이야기다. 비디오 모델은 생성이 틀릴 수 있어 오히려 성능을 해칠 수 있으므로 처음과 나중 프레임만 두고 액션을 생성하자는 것이며, 교수는 이를 "약간 약을 파는 얘기"라고 표현했다. 예를 들어 컵을 옮길 때 꼭 왼쪽에서 오른쪽으로만 옮겨야 하는 것이 아니라 위로 들어 오른쪽으로 옮겨 내릴 수도 있는데 비디오 모델이 옆으로만 움직이게 만들었으면 액션은 그것을 따라가야 하므로, 비디오 모델이 정해 주지 않는 여지가 더 있는 편이 좋을 수 있다고 했다. 논문 제목(월드 액션 모델이 정말 비디오 생성이 필요한가, 이미지 편집이 중요한가)이 "프레시 톡" 하는 느낌이라며 "정말 춘추 전국 시대"라고 했다(전사의 "프레시 톡"은 확인 불가). 이 논문은 Fast-WAM보다 자기네가 더 좋다고 하고 pre-training이 없는 것은 같으며 이미지 모델이라 계산량도 작다고 하는데, 교수는 "과연 어디까지 맞는 말일지, 어떤 데이터셋에서 쟀는지가 사람마다 설정이 엄청 달라 이걸 어떻게 reproduce할 수 있을지도 의문"이라고 했다(46:21).

![p35 crop ImageWAM 구조도](figures/11_p35_crop_a.png)

(슬라이드 이미지 확대, 논문 Fig. 2) 블록을 구석에서부터 읽는다. 눈송이(❄) 아이콘이 `Frozen`, 불꽃이 `Tunable`이다.

- **Text tokenizer ❄ + Large Language Model ❄**: "Put the shoes into the box." 지시를 토큰화하고 **얼린 LLM**이 글 hidden state(`Text Hidden State`)를 만든다. 점선 화살표로 편집 backbone에 전달.
- **관측(observation) $o_t$ → VAE Enc. ❄**: 현재 이미지를 VAE로 잠재 토큰으로 만든다(얼림).
- **Image Editing Backbone 🔥(빨간 점선, 슬라이드가 강조)**: 확산(diffusion) branch가 `Noise` 토큰, 소스 이미지 잠재, 글 hidden state를 받아 편집 결과를 만든다. **학습(training) 대상.**
- **KV**(회색 화살표): 편집 backbone의 **층별 key/value 캐시**가 `Action Expert`로 전달된다.
- **Action Expert 🔥**: `State` 토큰 + `Action Noise` 토큰을 받아 KV를 joint attention으로 읽으며 행동(action) $a_t:a_{t+H}$를 낸다. **학습(training) 대상.**
- **VAE Dec. ❄ → $\hat o_{t+H+1}$**: 학습(training) 때만 편집 결과 이미지(끝 프레임)를 복원해 손실(loss)을 계산한다. **추론(inference) 때는 디코딩하지 않는다.**

**무엇이 frozen인가 (불확실성 해소).** frozen은 학습 중에 값을 바꾸지 않고 고정해 둔다는 뜻이다. v3에서는 VAE의 frozen 표시가 슬라이드 그림에만 있다고 적었다. 이번에 논문 본문(3.2절)을 확인하니 "편집 모델의 **VLM과 멀티모달 이해 구성 요소(글과 시각 맥락을 인코딩하는 모듈 포함)는 frozen**, **확산 이미지 생성 branch와 action expert만 학습(training)**"이라고 쓴다. 논문 Fig. 2는 그림에 `Text tokenizer`, `LLM`, `VAE Enc.`, `VAE Dec.`를 모두 frozen으로 표시한다. 따라서 VAE의 frozen 표시는 논문 그림에 있고 본문은 "이해 구성 요소"를 명시한다. 이유는 역할 분담이다. 논문은 "얼린 VLM은 안정적인 언어-시각 조건을, 학습되는 확산 branch는 과제와 관련된 미래 프레임 예측과 행동(action)에 유용한 편집 캐시를 만든다"를 든다. 또 통합 이해-생성 모델(UniVLA, BagelVLA)처럼 한 모델을 전부 함께 최적화하면 "이해는 고수준 의미, 생성은 세밀한 공간 구조를 요구해 서로 간섭할 수 있다"고 보고 두 역할을 **분리**한다(Q2, 표 6).

![imagewam_fig2 ImageWAM 파이프라인 (논문 Fig. 2)](figures/11_paper_imagewam_fig2.png)

(논문: ImageWAM, Fig. 2) 슬라이드의 원본이다. 캡션: "편집 backbone이 미래 프레임 $\hat o_{t+H+1}$을 합성하고, action expert가 그 과정의 **중간 KV 특징을 joint attention으로 통합**해 현재 로봇 상태와 행동(action) 노이즈에서 미래 행동을 예측한다."

이 그림의 흐름은 이렇다. `Image Editing Backbone`이 글 hidden state와 소스 이미지 잠재를 받아 노이즈 토큰에서 **미래 이미지 한 장**을 만들어 간다. 이 계산의 **중간 K/V**가 회색 화살표로 `Action Expert`에 전달된다. 행동 expert는 완성된 그림이 아니라 그리는 도중에 적어 둔 메모를 읽는 셈이다. 그림 아래쪽 `VAE Dec.`는 그 이미지를 복원해 손실(loss) $\mathcal L_{img}$를 계산하는 점선 경로이고 **학습(training) 때만** 쓰인다. 전체 모양은 Fast-WAM의 "비디오 backbone -> K/V -> 행동(action) expert"와 같다. 달라진 점은 backbone이 **이미지 편집 모델**이라는 것, 그리고 K/V가 최종 이미지가 아니라 **편집이 진행되는 중간 단계의 것**이라는 것이다.

![imagewam_fig1 비디오 생성 WAM 대 ImageWAM (논문 Fig. 1)](figures/11_paper_imagewam_fig1.png)

(논문: ImageWAM, Fig. 1) (a) 영상 생성 WAM은 전체 미래 영상을 예측해 중복 시각 세부, 높은 지연, 잘못된 생성 위험이 있고, ImageWAM은 지시에 따른 **하나의 편집된 상태**만 쓴다. (b) 구조: 잠재 노이즈와 소스 관측(observation), 지시가 편집 backbone에 들어가고 KV가 action expert로 넘어간다. (c) 슬라이드 p36의 막대 그림 원본.

**블록별 요약과 식(논문 3.2-3.4절).**

| 블록 | 입력 → 출력 | 학습(training) | 하는 일 |
|---|---|---|---|
| 글 인코더(LLM) | 지시 → text hidden state | frozen | 지시를 안정된 표현으로 |
| VAE 인코더/디코더 | $o_t$ ↔ 잠재 | frozen | 이미지 ↔ 잠재 변환 |
| 편집 backbone (확산 branch) | 소스 잠재 + 노이즈 + 글 hidden → 층별 $(K^\tau_\ell,V^\tau_\ell)$ | **학습(training)** | 글 지시와 소스 이미지로 "어떻게 변해야 하는지"를 계산, 그 중간 캐시를 제공 |
| Action expert | 상태, 행동(action) 노이즈, KV 캐시 → 행동 속도 | **학습(training)** | 캐시를 읽으며 행동 denoise |

정식화를 한 줄로 말하면, 영상 WAM은 미래 영상 전체를 거쳐 행동을 내고 ImageWAM은 **끝 프레임 하나**만 거친다는 것이다. 영상 WAM은 $(o_t,l)\to\hat o_{t+1:t+H+1}\to a_{t:t+H}$인 반면 ImageWAM은 $(o_t,l)\to\hat o_{edit}\equiv\hat o_{t+H+1}\to a_{t:t+H}$이다. 학습(training)에서는 편집 denoising 시각 $\tau$를 무작위로 골라 편집 branch를 해당 시각에서 한 번 실행하고, 층별 K/V 캐시 $C^\tau_{edit}=\{(K^\tau_\ell,V^\tau_\ell)\}_{\ell=1}^L$을 뽑아 action expert에 준다. 손실(loss)은 행동 손실과 이미지 손실을 더한 값이며 식은 다음과 같다.

$$\mathcal L=\mathcal L_{act}+\mathcal L_{img},\quad \mathcal L_{img}=\mathbb E\,\big\|u_\phi(z_r,r\mid o_t,l)-(\epsilon_z-z^*_{t+H+1})\big\|^2,\quad z_r=(1-r)z^*+r\,\epsilon_z$$

여기서 $z^*$는 끝 프레임의 VAE 잠재, $r$은 이미지 flow 시간(0이면 정답 잠재, 1이면 노이즈), $\epsilon_z$는 노이즈, $u_\phi$는 모델이 내는 속도다. 이미지 쪽은 정답과 노이즈를 $r$ 비율로 섞은 점에서 속도 $\epsilon_z-z^*$를 맞히는 회귀다. $\mathcal L_{act}$는 행동(action) flow matching 손실(Fast-WAM과 같은 시간 규약, 0이 데이터)이다. **추론(inference)**은 고정된 편집 시각 $\tau^\star$에서 **편집 branch를 한 step만** 실행해 캐시 $C^{\tau^\star}_{edit}$를 얻고 action expert가 그것을 읽으며 denoise한다. 이미지를 끝까지 denoise하거나 디코딩하지 않는다.

![imagewam_blocks ImageWAM 구조와 지연/FLOPs](figures/11_diag_imagewam_blocks.png)

(일: 직접 그린 도식, 수치는 논문) 왼쪽이 구조(학습(training)만의 경로는 점선), 오른쪽이 지연과 FLOPs 비교다.

**attention mask.** 논문은 mask 도식을 따로 제시하지 않았다. 서술상 action expert가 편집 backbone의 K/V를 읽는 **joint attention**이고 편집 branch는 action 토큰을 보지 않는다(추정: 캐시를 만드는 단계에서 행동(action) 토큰은 아직 없다).

**attention 시각화(논문 Fig. 4, 4.3절).** attention은 모델이 입력의 어디에 주목하는지를 나타낸 값이다. 논문은 ImageWAM의 attention이 조작되는 물체, 목표 용기, 접촉 영역 같은 **변화가 일어나는 곳**에 모이고 배경은 억제된다고 보고한다. FastWAM과 비교한 정성적 그림이다(수치 근거는 아님).

### 7.2 결과: ImageWAM > Fast-WAM > VLA (p36)

![p36 Image Wam > Fast WAM > VLA: RoboTwin 표와 (c) Better performance](figures/11_p36.png)

(슬라이드 이미지) 제목 "Image Wam > Fast WAM > VLA". 왼쪽은 논문 Table 1(RoboTwin 2.0), 오른쪽은 Fig. 1(c) "Better performance"다.

![p36 crop RoboTwin 표](figures/11_p36_crop_a.png)

(슬라이드 이미지 확대) 표 값(Clean / Rand. / Avg, P.T.는 정책(policy) 사전학습(pretraining) 여부):

표를 읽는 요령. `P.T.`(policy pre-training) 열은 로봇 데이터로 정책(policy)을 사전학습했는지(앞 쪽의 embodied PT와 같은 개념)이고, `Clean`은 깨끗한 환경, `Rand.`는 물체와 배경이 무작위로 바뀌는 환경(domain randomization), `Avg`는 둘의 평균이다. 눈여겨볼 점이 둘이다. (1) **Clean과 Rand.의 간격**: 시험 환경이 어지러워져도 점수가 덜 떨어지는지 본다. pi0는 65.92에서 58.40으로 7.5점 떨어지고 pi0.5는 5.98점 떨어지는 반면, FastWAM(91.88 대 91.78)과 ImageWAM(93.20 대 93.56)은 거의 차이가 없고 ImageWAM은 오히려 Rand.가 더 높다. 무작위 환경에서도 성능이 유지되는 점은 WAM 계열의 강점으로 보이나 원인은 논문이 분리해 보여 주지 않는다(추정). (2) **P.T.가 ✗인 모델이 ✓인 모델과 겨룬다**: ImageWAM(93.38)과 FastWAM(91.83)은 ✗인데 ✓인 pi0, pi0.5, Motus보다 높고 LingBot-VA(92.20)와 비슷하거나 높으며, ABot-M0(✗, 80.80)도 pi0.5(79.75)보다 높다. 다만 평균 차이 1.55점은 표준오차 수준일 수 있다(RoboTwin 100회 시도, 과제별 편차는 미반영, 일).

| 방법 | P.T. | Clean | Rand. | Avg |
|---|---|---|---|---|
| pi0 | ✓ | 65.92 | 58.40 | 62.16 |
| pi0.5 | ✓ | 82.74 | 76.76 | 79.75 |
| ABot-M0 | ✗ | 81.20 | 80.40 | 80.80 |
| Motus | ✓ | 88.66 | 87.02 | 87.80 |
| LingBot-VA | ✓ | 92.90 | 91.50 | 92.20 |
| FastWAM | ✗ | 91.88 | 91.78 | 91.83 |
| **ImageWAM** | ✗ | **93.20** | **93.56** | **93.38** |

차이 검산(일): ImageWAM 대 FastWAM은 +1.55점(Avg), 대 LingBot-VA는 +1.18점, 대 pi0.5는 +13.6점이다.

![p36 crop 막대와 지연/FLOPs](figures/11_p36_crop_b.png)

(슬라이드 이미지 확대) (c)의 위 막대(세 쌍)는 VLA(회색), WAM(연한 주황), ImageWAM(초록)의 성공률(success rate)이다. `Clean`, `Rand.`는 RoboTwin, `LIBERO`와 `LIBERO-Plus`, `Real-world`가 이어진다. LIBERO에서는 세 방법이 비슷하고 **LIBERO-Plus**(시각, 배치 섭동이 많은 어려운 버전)에서 WAM 막대가 크게 낮고 ImageWAM이 가장 높다. 아래 두 그래프는 `Latency`와 `FLOPs`로 빨간 곡선 화살표가 **1/4**과 **1/6**을 가리킨다.

**"1/4, 1/6"은 무엇에 대한 비율인가 (불확실성 해소).** ImageWAM 논문 Table 5(A6000 GPU):

| 방법 | 지연 | TFLOPs | 중간 표현 |
|---|---|---|---|
| FastWAM-IDM (영상 rollout) | 1081 ms | 63.65 | Video |
| FastWAM (1 step) | 302 ms | 13.21 | Cache |
| **ImageWAM** | **263 ms** | **9.72** | Cache |

비율 계산(일): 슬라이드의 "1/4, 1/6"은 **영상 rollout 방식(FastWAM-IDM)** 이 기준이다. 대 FastWAM-IDM: 지연 $263/1081=0.243\approx1/4$, FLOPs $9.72/63.65=0.153\approx1/6$. 그러나 **Fast-WAM의 1-step 캐시 방식**과 비교하면 지연 $263/302=0.87$(1.15배 빠름), FLOPs $9.72/13.21=0.74$로 이득이 훨씬 작다. 부록 표 11의 **prefix-only** 설정에서는 FastWAM 194 ms 대 ImageWAM 198 ms로 **이득이 없다**. 즉 느린 영상 rollout 방식과 견주면 크게 빠르지만, 이미 최적화된 Fast-WAM과 견주면 거의 같다. 또 Fast-WAM 논문의 190 ms(RTX 5090D V2)와 이 표의 302 ms(A6000)는 **GPU가 달라** 직접 비교할 수 없다.

**LIBERO / LIBERO-Plus / 실세계(논문).**

| 지표 | 값 |
|---|---|
| LIBERO 평균 | ImageWAM 98.4 (Spatial 97.2, Object 99.2, Goal 98.8, Long 98.4), Fast-WAM 97.6, LingBot-VA 98.5 |
| LIBERO-Plus 평균 | FastWAM **51.5**, ImageWAM(OmniGen2) 71.8, ImageWAM(Ovis-U1) 71.2, **ImageWAM(FLUX.2 4B) 83.1**, 더 큰 FLUX.2 백본 85.21 |
| 실세계(Dobot XTrainer 양팔, 4과제 x 100 궤적) | pi0 55.8, pi0.5 72.3, FastWAM 79.0, **ImageWAM 84.5** |

LIBERO-Plus의 51.5 대 83.1이 가장 큰 차이이고 그 효과가 슬라이드 (c)의 LIBERO-Plus 막대다. 단 백본마다 점수가 크게 달라(71.2-83.1) **어떤 편집 모델을 쓰느냐가 결과를 좌우한다**.

### 7.3 ImageWAM의 주의점

1. **지표와 기준선의 일관성.** 논문 Table 2의 GR00T N1 행이 OpenVLA 행과 같은 숫자(84.7/88.4/79.2/53.7/76.5)로 적혀 있다. 복사 실수일 가능성이 있다(필자 관찰, 확인 불가).
2. **실세계 평가.** 과제 4개, 100번씩 시도한다(논문 4.1절). 백본은 FLUX.2 4B로 보이나 본문이 모든 표에서 같은 백본인지 명시하지 않았다(확인 불가).
3. **사전학습(pretraining) 비교.** ImageWAM, FastWAM, ABot-M0는 P.T. ✗이지만 이미지 편집 모델 자체가 대규모 이미지로 사전학습되어 있다. 같은 "P.T. 없음"이라는 표기가 같은 조건을 뜻하지 않는다(필자 지적).
4. **편집 backbone의 prior 의존.** 백본을 바꾸면 LIBERO-Plus가 71.2에서 83.1로 오르므로 성능 상당 부분이 편집 모델의 질에 의존한다.
5. **끝 프레임 하나의 한계.** 도착한 모습만 보면 어떤 길로 갔는지는 알 수 없다. 중간 경로가 중요한 과제(예: 물컵을 반드시 옆으로만 옮겨야 하는 제약)에서는 끝 상태만으로 경로를 정할 수 없다(필자 추정). 교수의 예와 같은 문제의 반대쪽 모양이다.

### 7.4 설계 선택의 의미

| 설계 선택 | 의미 (강조 / 희생) |
|---|---|
| 영상 대신 이미지 편집 backbone | **강조**: "현재 → 끝 상태 변화"에 집중한 prior, 가벼움(지연 263 ms, 9.72 TFLOPs). **희생**: 중간 동역학과 시간 일관성 |
| 끝 프레임 하나 | **강조**: 조밀한 미래 토큰 제거, 잘못된 긴 상상의 위험 감소. **희생**: 경로 정보 |
| KV 캐시로 전달, 디코딩 안 함 | **강조**: 추론(inference) 중 이미지 생성 없음. **희생**: 상상 결과를 눈으로 확인할 수 없음 |
| 글 이해는 frozen LLM, 편집은 학습(training) | **강조**: 지시가 "변화 영역"에 접지되도록 편집 모델이 해석. 언어 능력 보존. **희생**: 로봇 특화 언어 조정 불가 |
| 편집 branch + action expert를 함께 학습(training) | **강조**: 행동(action)에 유용한 편집 캐시를 학습. **희생**: 두 branch의 균형 조정 필요($\mathcal L_{act}+\mathcal L_{img}$) |

### 스스로 점검 (7절)

1. **Q.** ImageWAM이 영상 대신 이미지 편집을 쓰는 이유 세 가지는? **A.** 조밀한 미래 토큰으로 비쌈, 행동(action)과 무관한 세부 모델링, 긴 상상의 오류가 행동을 오도.
2. **Q.** 추론(inference) 때 ImageWAM은 무엇을 하는가? **A.** 편집 branch를 한 step만 forward해 K/V 캐시를 얻고 action expert가 그것을 읽어 행동(action)을 denoise한다. 이미지는 디코딩하지 않는다.
3. **Q.** 슬라이드의 1/4과 1/6은 무엇에 대한 비율인가? **A.** FastWAM-IDM(영상 rollout) 대비 지연 0.243, FLOPs 0.153. Fast-WAM(1 step) 대비는 약 0.87, 0.74.
4. **Q.** 무엇이 frozen이고 무엇이 학습되는가? **A.** 텍스트 tokenizer/LLM과 VAE는 frozen, 편집 backbone의 확산 branch와 action expert는 학습(training).
5. **Q.** 백본을 바꾸면 어떻게 되는가? **A.** LIBERO-Plus 평균이 71.2-83.1로 크게 달라진다(FLUX.2 4B가 최고).

---

## 8. Discussion: 교수의 세 가지 소감 (슬라이드 p37)

![p37 Discussion](figures/11_p37.png)

(슬라이드 이미지) 슬라이드 원문:

1. "test-time imagination보다 joint-training이 더 중요하다: **동의가 됨**."
2. "생성시에 video를 같이 생성하지 않는 거랑 같이 생성하는 거랑 큰 차이가 없다. – **아직 잘 모름**" 원인 후보: (a) 평가한 Robot action task가 충분히 복잡하지 않거나, (b) Video backbone이 아직까지 충분히 좋지 않거나, (c) Joint generation mechanism이 아직 충분히 발전되기 전이라 그런 게 아닐까.
3. "반대로 생각하면, video backbone(or world model)의 특정한 문제를 개선하는 데에 inference logic을 바꾸는 게 아니라 **새로운 object를 같이 training 해보는 것**일 수 있다."

(슬라이드의 "생성하지 않는 거랑 같이 생성하지 않는 거랑"은 "같이 생성하는 거랑 같이 생성하지 않는 거랑"의 오타로 읽힌다.)

### 8.1 소감 1: co-training이 test-time imagination보다 중요하다

근거는 6절의 두 표다. 쉽게 말해 연습 때 영상을 같이 배웠는지가, 시험 때 영상을 상상하는지보다 훨씬 중요했다는 것이다. 같은 구조에서 영상 co-training만 빼면 LIBERO 97.6 → 93.5, RoboTwin 91.8 → 83.8, 실세계 성공률(success rate) 약 75% → 10%로 떨어지는 반면, 추론(inference) 때 영상을 만드는 Joint/IDM 변형은 0.4-1.2점 정도 차이에 그친다. 이 점에 슬라이드는 "동의가 됨"이라고 적었다(슬라이드). 강의에서 교수는 Fast-WAM이 "학습 때만 잘 하면 추론 때 비디오를 생성하는 것보다 중요하다"고 말한다고 요약하고, 이것이 "저희 연구실에서 최근에 한 비슷한 관측"과 같다고 했다(CLOVA 46:41-47:58; 🎓 강의 메모). 이어지는 말은 두 전사가 다르다. Whisper v2는 "VLA를 한 건 아니고, 학습할 때만 (안내/사전 지식)을 잘 넣어 주기만 하면 더 좋아진다"로, CLOVA는 "학습할 때 클레이를 잘 넣어 주기만 하면 성능이 더 좋아질 수"로 적었다. 핵심 명사는 확인 불가이고, "학습 때 무언가를 잘 넣어 주면 추론 때 이득이 난다"는 요지와 "VLA 연구는 아니다"(Whisper v2만)가 확인된다.

**필자가 덧붙이는 조건(추정)**: 이 결론은 (i) 한 모델 구조(MoT, Wan2.2 백본), (ii) 이 세 벤치마크, (iii) co-training의 가중치(weights) $\lambda$가 한 값일 때의 결과다. "영상 학습(training)이 중요하다"는 결론과 "영상을 안 만들어도 된다"는 결론은 같은 말이 아니다. 앞의 것은 ablation(한 부품을 빼 보는 실험)으로 강하게 지지되고, 뒤의 것은 Joint/IDM이 비슷하다는 사실에 의존한다.

### 8.2 소감 2: 영상을 같이 생성하는지의 차이는 아직 모른다

세 후보 원인을 하나씩 따져 보자.

| 후보 | 뜻 | 확인 방법 | 이 장의 근거 |
|---|---|---|---|
| (a) 과제가 덜 복잡 | LIBERO는 천장(약 98%), 수건 접기 하나 | 더 어려운 과제, 긴 horizon, 접촉이 많은 과제에서 비교 | LingBot-VA는 horizon 3에서 격차가 커진다고 보고(논문), LIBERO-Plus에서 WAM의 차이가 크다(ImageWAM 논문) |
| (b) 비디오 백본이 아직 부족 | 생성 영상에 아티팩트, 비물리적 장면이 있어 foresight가 쓸모없거나 해로움 | 더 좋은 영상 모델로 교체 | ImageWAM Fig. 5: 영상 WAM의 상상이 물체 주변에서 왜곡 |
| (c) joint 생성 방법이 미성숙 | 영상과 행동(action)을 함께 생성하는 학습(training)/추론(inference) 알고리즘이 아직 단순 | 새 학습/추론 방식 | 교수: 지금까지는 기존에 하던 방식(VLA fine-tuning, VL 조건, joint, 생성 영상 재입력)만 해왔다 |

교수는 이 영역을 "아직 잘 모르겠다"고 했다(CLOVA 47:58-50:15). 후보별로 보면, 후보 (a)에 해당하는 말은 이렇다. 액션을 생성할 때 비디오를 같이 생성하는 것과 안 하는 것이 별 차이가 없다는데, 이 논문이 제시한 데이터에서는 그렇다고 하지만 다른 로봇 액션 데이터셋에서는 아닐 수도 있고 이 연구들은 (영상이) 간단한 데서만 [평가했을 수도 있다]는 취지였다(마지막 말이 전사에서 깨짐). 후보 (b)에서는 비디오 백본이 과연 얼마나 좋은가를 두고 "요즘도 비디오를 생성해 보면 말도 안 되는 게 많이 나온다. 사람이 문을 통과한다든가, 사람이 한 명 없어진다든가"라고 예를 들었다(48:34). 후보 (c)에서는 "joint generation"의 joint가 비디오와 액션의 joint임을 밝히고, 지금까지는 기존에 하던 방식(VLA를 그냥 fine-tuning하는 전통적 방식, VL 부분을 액션 생성의 condition으로 쓰는 방식, 이렇게 joint 생성하는 방식, 생성된 비디오를 다시 넣는 방식)만 해 왔으며 이를 위한 특별한 아키텍처, 학습 방법, 추론 방법이 개발되면 더 좋아질 수도 있다고 했다(🎓 강의 메모).

### 8.3 소감 3: 거꾸로, 비디오/월드 모델을 개선하는 방법일 수 있다

방향을 뒤집어 보자. 쉽게 말해 영상 모델이 영상만 배우지 말고 행동도 같이 배우게 하면 영상 모델이 좋아질지 묻는 것이다. 원래 "행동(action) 생성을 위해 영상을 함께 학습하니 행동이 좋아진다"는 관측(observation)은 **"영상 백본에 행동이라는 추가 목표를 함께 학습시키면 영상/월드 모델이 좋아질 수 있다"**는 가능성도 뜻한다. 즉 비디오 모델의 특정 문제(예: 물리적 일관성)를 개선할 때 **추론(inference) 로직을 바꾸는 대신 새로운 학습(training) 대상(object)을 함께 학습**해 보라는 제안이다. 이 제안은 이 장의 실험에 근거가 없으며(행동으로 영상 품질이 좋아졌는지 측정한 실험은 없다) 교수의 **연구 방향 제안**이다(논문 근거는 확인 불가, 강의 CLOVA 50:21-51:23).

🎓 강의 메모: 교수는 소감 3을 이렇게 풀었다(CLOVA 50:21-51:37). 비디오 생성을 정말 잘하고 싶은데 문제가 많고 그중 개선하고 싶은 문제가 있을 때, VLA에서는 액션을 잘 생성하려고 비디오를 같이 생성해 보면(학습 때만 느리더라도) 더 좋아졌다는 이야기였다. 그렇다면 비디오(또는 월드 모델) 백본을 더 잘 만들기 위해서도 비디오만 생성하는 데 그치지 않고 무언가를 추가로 생성하게 하는 등 학습 incentive를 더 주면 비디오/월드 모델이 더 좋아질 수 있다는 의문을 갖게 해 주는 요즘 연구 흐름이라고 했다. **끝맺음:** CLOVA 전사는 51:37 "…VLA 얘기를 다뤄봤는데 이제."에서 끝나 끝인사가 없다. Whisper v2의 끝부분(53:05-54:09)에는 "오늘은 생성하는 대상 중 하나로 액션을 다뤘다. 로봇을 더 다루실 분은 로봇 계열 수업을 보라. 다음 시간부터는 최근 비디오 생성 계열과 아직 못 푼 문제 등을 다룬다. 질문 있으신가요? 다음 주에 뵙겠습니다"는 취지가 있다(Whisper v2만, 일부 깨짐). 시험, 퀴즈, 과제, 공지에 대한 언급은 CLOVA, Whisper v2, v1 모두에서 찾지 못했으므로 이 장은 평가 범위를 주장하지 않는다.

### 스스로 점검 (8절)

1. **Q.** 소감 1의 근거는? **A.** 영상 co-training을 빼면 크게 떨어지고(LIBERO 97.6 → 93.5 등), 추론(inference) 방식(Joint/IDM)은 거의 차이가 없다.
2. **Q.** 소감 2의 세 후보 원인은? **A.** 과제가 단순, 비디오 백본 부족, joint 생성 메커니즘 미성숙.
3. **Q.** 소감 3의 요지는? **A.** 행동(action) 학습(training)이 영상/월드 모델을 개선하는 방향도 가능하다. 추론(inference) 로직 대신 학습 대상을 늘리는 접근.

---
