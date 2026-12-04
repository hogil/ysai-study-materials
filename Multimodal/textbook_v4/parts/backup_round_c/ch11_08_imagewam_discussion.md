## 7. ImageWAM: 비디오 백본 대신 이미지 편집 백본 (슬라이드 p35-p36)

### 7.1 동기와 구조 (p35)

![p35 Fast WAM → Image WAM: 이미지 편집 backbone을 쓰자](figures/11_p35.png)

(슬라이드 이미지) 제목 "Fast WAM → Image Wam". 슬라이드 설명: "Video backbone: 너무 무겁고, video generation 중에 wrong generation 같은 uncertainty 때문에 오히려 추론시 video generation 부분이 성능을 안 좋게 만든다. ⇒ **Image editing backbone의 prior를 사용하자.** (● Fast wam with image editing backbone)". 논문은 ImageWAM(Zhang et al. 2026, arXiv 2606.19531, 제목 "Do World Action Models Really Need Video Generation, or Just Image Editing?")이다.

**왜 영상이 아니라 이미지 편집인가 (논문 서론의 세 주장).** 영상 생성 WAM은 (1) 여러 프레임의 조밀한 미래 토큰 때문에 추론(inference)이 비싸고, (2) 행동(action)과 무관한 시간적, 외형적 세부까지 모델링하느라 용량을 쓰고, (3) 긴 미래를 상상하는 중에 생긴 **오류가 행동 예측을 오도할 수 있다**. 이미지 편집 모델은 "소스 이미지를 글 지시에 따라 변환"하도록 학습되었으므로 (a) 지시와 변화의 정렬, (b) 한 장의 "끝 상태"라는 더 쉬운 대리 목표, (c) 작은 추론이 로봇 정책(policy)에 더 맞는다고 논문은 주장한다.

🎓 강의 메모: 교수는 예를 들어 풀었다. 컵을 반드시 왼쪽에서 오른쪽으로만 옮기라는 지시가 있는데 위로 들었다 내려놓아도 되는 상황에서, 비디오 모델이 그냥 옆으로 미는 영상을 만들면 행동(action)이 그것을 따라가 버린다. 영상이 틀릴 수 있으니 시작 프레임과 끝 프레임만 두고 행동을 생성하자는 발상이라는 것이다. 또 이 논문이 "Fast-WAM보다 낫고 계산량도 작다"고 주장하지만 그 측정 조건이 어디까지 맞는지는 봐야 한다고 말했다.

![p35 crop ImageWAM 구조도](figures/11_p35_crop_a.png)

(슬라이드 이미지 확대, 논문 Fig. 2) 블록을 구석에서부터 읽는다. 눈송이(❄) 아이콘이 `Frozen`, 불꽃이 `Tunable`이다.

- **Text tokenizer ❄ + Large Language Model ❄**: "Put the shoes into the box." 지시를 토큰화하고 **얼린 LLM**이 글 hidden state(`Text Hidden State`)를 만든다. 점선 화살표로 편집 backbone에 전달.
- **관측(observation) $o_t$ → VAE Enc. ❄**: 현재 이미지를 VAE로 잠재 토큰으로 만든다(얼림).
- **Image Editing Backbone 🔥(빨간 점선, 슬라이드가 강조)**: 확산(diffusion) branch가 `Noise` 토큰, 소스 이미지 잠재, 글 hidden state를 받아 편집 결과를 만든다. **학습(training) 대상.**
- **KV**(회색 화살표): 편집 backbone의 **층별 key/value 캐시**가 `Action Expert`로 전달된다.
- **Action Expert 🔥**: `State` 토큰 + `Action Noise` 토큰을 받아 KV를 joint attention으로 읽으며 행동(action) $a_t:a_{t+H}$를 낸다. **학습(training) 대상.**
- **VAE Dec. ❄ → $\hat o_{t+H+1}$**: 학습(training) 때만 편집 결과 이미지(끝 프레임)를 복원해 손실(loss)을 계산한다. **추론(inference) 때는 디코딩하지 않는다.**

**무엇이 frozen인가 (불확실성 해소).** v3에서는 VAE의 frozen 표시가 슬라이드 그림에만 있다고 적었다. 이번에 논문 본문(3.2절)을 확인하니 "편집 모델의 **VLM과 멀티모달 이해 구성 요소(글과 시각 맥락을 인코딩하는 모듈 포함)는 frozen**, **확산 이미지 생성 branch와 action expert만 학습(training)**"이라고 쓴다. 논문 Fig. 2는 그림에 `Text tokenizer`, `LLM`, `VAE Enc.`, `VAE Dec.`를 모두 frozen으로 표시한다. 따라서 VAE의 frozen 표시는 논문 그림에 있고 본문은 "이해 구성 요소"를 명시한다. 이 선택의 이유로 논문은 "얼린 VLM은 안정적인 언어-시각 조건을, 학습되는 확산 branch는 과제와 관련된 미래 프레임 예측과 행동(action)에 유용한 편집 캐시를 만든다"를 든다. 또 통합 이해-생성 모델(UniVLA, BagelVLA)처럼 한 모델을 전부 함께 최적화하면 "이해는 고수준 의미, 생성은 세밀한 공간 구조를 요구해 서로 간섭할 수 있다"고 보고 두 역할을 **분리**한다(Q2, 표 6).

![imagewam_fig2 ImageWAM 파이프라인 (논문 Fig. 2)](figures/11_paper_imagewam_fig2.png)

(논문: ImageWAM, Fig. 2) 슬라이드의 원본이다. 캡션: "편집 backbone이 미래 프레임 $\hat o_{t+H+1}$을 합성하고, action expert가 그 과정의 **중간 KV 특징을 joint attention으로 통합**해 현재 로봇 상태와 행동(action) 노이즈에서 미래 행동을 예측한다."

이 그림을 읽을 때는 아이콘 두 가지부터 구분한다. 눈송이는 `Frozen`(학습하지 않음), 불꽃은 `Tunable`(학습함)이다. 왼쪽 위의 `Text tokenizer`와 `LLM`(글 지시를 이해하는 부분)과 `VAE Enc.`(현재 이미지 $o_t$를 잠재로 압축)이 눈송이이고, 가운데 `Image Editing Backbone`의 확산 branch와 오른쪽 `Action Expert`가 불꽃이다. 흐름은 이렇다. 글 hidden state와 소스 이미지 잠재가 편집 backbone으로 들어가고, 노이즈 토큰에서 **미래 이미지 한 장**을 만들어 가는 계산의 **중간 K/V**가 회색 화살표로 `Action Expert`에 전달된다. 그림 아래쪽의 `VAE Dec.`는 그 이미지를 복원해 손실(loss) $\mathcal L_{img}$를 계산하는 길로, **학습(training) 때만** 쓰이는 점선 경로다. 즉 이 그림은 Fast-WAM의 "비디오 backbone -> K/V -> 행동(action) expert"와 같은 모양에서 backbone만 **이미지 편집 모델**로 바꾸고, 그 K/V가 최종 이미지가 아니라 **편집이 진행되는 중간 단계의 것**이라는 점이 다름을 보여 준다.

![imagewam_fig1 비디오 생성 WAM 대 ImageWAM (논문 Fig. 1)](figures/11_paper_imagewam_fig1.png)

(논문: ImageWAM, Fig. 1) (a) 영상 생성 WAM은 전체 미래 영상을 예측해 중복 시각 세부, 높은 지연, 잘못된 생성 위험이 있고, ImageWAM은 지시에 따른 **하나의 편집된 상태**만 쓴다. (b) 구조: 잠재 노이즈와 소스 관측(observation), 지시가 편집 backbone에 들어가고 KV가 action expert로 넘어간다. (c) 슬라이드 p36의 막대 그림 원본.

**블록별 요약과 식(논문 3.2-3.4절).**

| 블록 | 입력 → 출력 | 학습(training) | 하는 일 |
|---|---|---|---|
| 글 인코더(LLM) | 지시 → text hidden state | frozen | 지시를 안정된 표현으로 |
| VAE 인코더/디코더 | $o_t$ ↔ 잠재 | frozen | 이미지 ↔ 잠재 변환 |
| 편집 backbone (확산 branch) | 소스 잠재 + 노이즈 + 글 hidden → 층별 $(K^\tau_\ell,V^\tau_\ell)$ | **학습(training)** | 글 지시와 소스 이미지로 "어떻게 변해야 하는지"를 계산, 그 중간 캐시를 제공 |
| Action expert | 상태, 행동(action) 노이즈, KV 캐시 → 행동 속도 | **학습(training)** | 캐시를 읽으며 행동 denoise |

정식화: 영상 WAM은 $(o_t,l)\to\hat o_{t+1:t+H+1}\to a_{t:t+H}$인 반면 ImageWAM은 **끝 프레임 하나**만 쓴다: $(o_t,l)\to\hat o_{edit}\equiv\hat o_{t+H+1}\to a_{t:t+H}$. 학습(training)에서는 편집 denoising 시각 $\tau$를 무작위로 골라 편집 branch를 해당 시각에서 한 번 실행하고, 층별 K/V 캐시 $C^\tau_{edit}=\{(K^\tau_\ell,V^\tau_\ell)\}_{\ell=1}^L$을 뽑아 action expert에 준다. 손실(loss)은

$$\mathcal L=\mathcal L_{act}+\mathcal L_{img},\quad \mathcal L_{img}=\mathbb E\,\big\|u_\phi(z_r,r\mid o_t,l)-(\epsilon_z-z^*_{t+H+1})\big\|^2,\quad z_r=(1-r)z^*+r\,\epsilon_z$$

이다($z^*$: 끝 프레임의 VAE 잠재, $r$: 이미지 flow 시간). $\mathcal L_{act}$는 행동(action) flow matching 손실(Fast-WAM과 같은 시간 규약, 0이 데이터). **추론(inference)**은 고정된 편집 시각 $\tau^\star$에서 **편집 branch를 한 step만** 실행해 캐시 $C^{\tau^\star}_{edit}$를 얻고 action expert가 그것을 읽으며 denoise한다. 이미지를 끝까지 denoise하거나 디코딩하지 않는다.

![imagewam_blocks ImageWAM 구조와 지연/FLOPs](figures/11_diag_imagewam_blocks.png)

(일: 직접 그린 도식, 수치는 논문) 왼쪽이 구조(학습(training)만의 경로는 점선), 오른쪽이 지연과 FLOPs 비교다.

**attention mask.** 논문은 mask 도식을 따로 제시하지 않았다. 서술상 action expert가 편집 backbone의 K/V를 읽는 **joint attention**이고 편집 branch는 action 토큰을 보지 않는다(추정: 캐시를 만드는 단계에서 행동(action) 토큰은 아직 없다). 즉 구조는 Fast-WAM의 "영상 backbone → K/V → 행동 expert"와 같고, 다른 점은 **backbone이 영상 DiT가 아니라 이미지 편집 모델**이고 **KV가 편집 denoising 중간 단계의 것**이라는 점이다.

**attention 시각화(논문 Fig. 4, 4.3절).** 논문은 ImageWAM의 attention이 조작되는 물체, 목표 용기, 접촉 영역 같은 **변화가 일어나는 곳**에 모이고 배경은 억제된다고 보고한다. FastWAM과 비교한 정성적 그림이다(수치 근거는 아님).

### 7.2 결과: ImageWAM > Fast-WAM > VLA (p36)

![p36 Image Wam > Fast WAM > VLA: RoboTwin 표와 (c) Better performance](figures/11_p36.png)

(슬라이드 이미지) 제목 "Image Wam > Fast WAM > VLA". 왼쪽은 논문 Table 1(RoboTwin 2.0), 오른쪽은 Fig. 1(c) "Better performance"다.

![p36 crop RoboTwin 표](figures/11_p36_crop_a.png)

(슬라이드 이미지 확대) 표 값(Clean / Rand. / Avg, P.T.는 정책(policy) 사전학습(pretraining) 여부):

표를 읽는 요령. `P.T.`(policy pre-training) 열은 로봇 데이터로 정책(policy)을 사전학습했는지(앞 쪽의 embodied PT와 같은 개념)이고, `Clean`은 깨끗한 환경, `Rand.`는 물체와 배경이 무작위로 바뀌는 환경(domain randomization), `Avg`는 둘의 평균이다. 눈여겨볼 점이 둘이다. (1) **Clean과 Rand.의 간격**: pi0는 65.92에서 58.40으로 7.5점 떨어지고 pi0.5는 5.98점 떨어지는 반면, FastWAM(91.88 대 91.78)과 ImageWAM(93.20 대 93.56)은 거의 차이가 없고 ImageWAM은 오히려 Rand.가 더 높다. 무작위 환경에서도 성능이 유지되는 점은 WAM 계열의 강점으로 보이나 원인은 논문이 분리해 보여 주지 않는다(추정). (2) **P.T.가 ✗인 모델이 ✓인 모델과 겨룬다**: ImageWAM(93.38)과 FastWAM(91.83)은 ✗인데 ✓인 pi0, pi0.5, Motus보다 높고 LingBot-VA(92.20)와 비슷하거나 높으며, ABot-M0(✗, 80.80)도 pi0.5(79.75)보다 높다. 다만 평균 차이 1.55점은 표준오차 수준일 수 있다(RoboTwin 100회 시도, 과제별 편차는 미반영, 일).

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

비율 계산(일): 대 FastWAM-IDM: 지연 $263/1081=0.243\approx1/4$, FLOPs $9.72/63.65=0.153\approx1/6$. 그러나 **Fast-WAM의 1-step 캐시 방식**과 비교하면 지연 $263/302=0.87$(1.15배 빠름), FLOPs $9.72/13.21=0.74$이다. 또 부록 표 11의 **prefix-only** 설정에서는 FastWAM 194 ms 대 ImageWAM 198 ms로 **이득이 없다**. 정리하면 슬라이드의 "1/4, 1/6"은 **영상 rollout 방식(WAM)** 대비이고, 이미 최적화된 Fast-WAM 대비 이득은 훨씬 작다. 또 Fast-WAM 논문의 190 ms(RTX 5090D V2)와 이 표의 302 ms(A6000)는 **GPU가 달라** 직접 비교할 수 없다.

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
5. **끝 프레임 하나의 한계.** 중간 경로가 중요한 과제(예: 물컵을 반드시 옆으로만 옮겨야 하는 제약)에서는 끝 상태만으로 경로를 정할 수 없다(필자 추정). 교수의 예와 같은 문제의 반대쪽 모양이다.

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

근거는 6절의 두 표다. 같은 구조에서 영상 co-training만 빼면 LIBERO 97.6 → 93.5, RoboTwin 91.8 → 83.8, 실세계 성공률(success rate) 약 75% → 10%로 떨어지는 반면, 추론(inference) 때 영상을 만드는 Joint/IDM 변형은 0.4-1.2점 정도 차이에 그친다. 이 점에서 교수는 "동의가 된다"고 평가했다. 교수의 연구실에서도 **학습(training) 때만 어떤 안내(prior)를 잘 넣어 주면 더 좋아지는** 비슷한 관측(observation)이 있었다고 했다(VLA 연구는 아니라고 덧붙였다; 🎓 강의 메모).

**필자가 덧붙이는 조건(추정)**: 이 결론은 (i) 한 모델 구조(MoT, Wan2.2 백본), (ii) 이 세 벤치마크, (iii) co-training의 가중치(weights) $\lambda$가 한 값일 때의 결과다. "영상 학습(training)이 중요하다"는 결론과 "영상을 안 만들어도 된다"는 결론은 같은 말이 아니다. 앞의 것은 ablation으로 강하게 지지되고, 뒤의 것은 Joint/IDM이 비슷하다는 사실에 의존한다.

### 8.2 소감 2: 영상을 같이 생성하는지의 차이는 아직 모른다

세 후보 원인을 하나씩 따져 보자.

| 후보 | 뜻 | 확인 방법 | 이 장의 근거 |
|---|---|---|---|
| (a) 과제가 덜 복잡 | LIBERO는 천장(약 98%), 수건 접기 하나 | 더 어려운 과제, 긴 horizon, 접촉이 많은 과제에서 비교 | LingBot-VA는 horizon 3에서 격차가 커진다고 보고(논문), LIBERO-Plus에서 WAM의 차이가 크다(ImageWAM 논문) |
| (b) 비디오 백본이 아직 부족 | 생성 영상에 아티팩트, 비물리적 장면이 있어 foresight가 쓸모없거나 해로움 | 더 좋은 영상 모델로 교체 | ImageWAM Fig. 5: 영상 WAM의 상상이 물체 주변에서 왜곡 |
| (c) joint 생성 방법이 미성숙 | 영상과 행동(action)을 함께 생성하는 학습(training)/추론(inference) 알고리즘이 아직 단순 | 새 학습/추론 방식 | 교수: 지금까지는 기존에 하던 방식(VLA fine-tuning, VL 조건, joint, 생성 영상 재입력)만 해왔다 |

교수는 이 영역을 "아직 잘 모르겠다"고 하며, 영상 백본이 아직 완벽하지 않은 점(사람이 문을 통과하는 영상 같은 이상한 결과)을 언급했다(🎓 강의 메모).

### 8.3 소감 3: 거꾸로, 비디오/월드 모델을 개선하는 방법일 수 있다

방향을 뒤집으면, "행동(action) 생성을 위해 영상을 함께 학습하니 행동이 좋아진다"는 관측(observation)은 **"영상 백본에 행동이라는 추가 목표를 함께 학습시키면 영상/월드 모델이 좋아질 수 있다"**는 가능성도 뜻한다. 즉 비디오 모델의 특정 문제(예: 물리적 일관성)를 개선할 때 **추론(inference) 로직을 바꾸는 대신 새로운 학습(training) 대상(object)을 함께 학습**해 보라는 제안이다. 이 제안은 이 장의 실험에 근거가 없으며(행동으로 영상 품질이 좋아졌는지 측정한 실험은 없다) 교수의 **연구 방향 제안**이다(확인 불가, 강의).

🎓 강의 메모: 교수는 마무리로 오늘은 생성하는 대상 중 하나로 액션을 다뤘고, 다음 시간부터는 최근 비디오 생성 계열이 아직 못 푼 문제 등 다음 수업들의 주제로 넘어간다고 안내했다. 시험 범위나 퀴즈에 대한 언급은 전사에서 확인되지 않아 이 장은 평가 범위를 주장하지 않는다.

### 스스로 점검 (8절)

1. **Q.** 소감 1의 근거는? **A.** 영상 co-training을 빼면 크게 떨어지고(LIBERO 97.6 → 93.5 등), 추론(inference) 방식(Joint/IDM)은 거의 차이가 없다.
2. **Q.** 소감 2의 세 후보 원인은? **A.** 과제가 단순, 비디오 백본 부족, joint 생성 메커니즘 미성숙.
3. **Q.** 소감 3의 요지는? **A.** 행동(action) 학습(training)이 영상/월드 모델을 개선하는 방향도 가능하다. 추론(inference) 로직 대신 학습 대상을 늘리는 접근.

---
