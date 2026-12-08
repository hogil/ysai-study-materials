## 8. FLUX와 FLUX.1 Kontext: 직선 경로 학습이 만든 응용, 그리고 열린 질문 (슬라이드 p43-p46)

슬라이드 p43-p45는 FLUX.1 Kontext 논문(arXiv 2506.15742, Black Forest Labs)의 그림이다. 교수는 "이 알고리즘 덕분에 나온 것이 FLUX라는 모델인데 요즘도 제일 잘 되는 이미지 모델 가운데 하나"라고 소개했다(강의 45:05, 전사 훼손). 이 절에서는 그림이 무엇을 보이는지 읽고, **논문 본문으로 그 모델이 실제로 어떻게 만들어졌는지**를 확인한다. 특히 이전 판의 미해결 질문 "FLUX가 reflow를 쓰는가"를 논문으로 정리한다.

![p43 FLUX: FLUX.1 Kontext 논문 Figure 1, 컨텍스트 이미지에서 시작한 반복 편집](figures/02_p43.png)

### 8.1 p43: 한 장의 컨텍스트 이미지에서 여러 장면으로

슬라이드 p43은 제목 "FLUX" 아래 논문 그림이다. 맨 위 (a) **"Context image generated with FLUX.1"** 은 VR 고글을 쓴 흰 새 캐릭터 사진이다. 그 아래 네 장이 있다. (b) 컨텍스트 Figure 1a에서 **"The bird is now sitting in a bar and enjoying a beer."**, (c) Figure 1b에서 **"There are now two of these birds."**, (d) Figure 1c에서 **"Watch them from behind."**, (e) Figure 1d에서 **"The two bird characters are now sitting in a movie theater."** 각 이미지는 앞 단계의 결과를 컨텍스트로 삼고 지시문만 바꾼 것이다. (슬라이드, 논문)

이 그림이 말하는 능력은 **in-context 생성/편집**이다. 지금까지(5절) 조건 `y`는 클래스나 텍스트였다. Kontext에서는 조건이 **참조 이미지 `y`와 지시문 `c`의 쌍**이다. 모델은 `y`의 캐릭터(새의 생김새, 고글, 질감)를 보존하면서 `c`가 지시하는 변화만 만든다. 논문은 이것을 `p(x | y, c)`를 근사하는 것으로 쓴다. `x`는 출력 이미지, `y`는 컨텍스트 이미지(또는 없음 `∅`), `c`는 자연어 지시문이다. `y = ∅`이면 일반 text-to-image가 되므로 한 모델이 생성과 편집을 모두 한다(논문 3절). 그림처럼 반복하면 캐릭터의 일관성이 유지되는지가 중요한 평가 지점이고, 논문은 반복 편집 중 캐릭터가 변해 버리는 문제를 "character drift during multi-turn edits"라 부르며 해결 대상으로 삼는다(논문 5절).

**모델이 실제로 무엇인가 (논문 2절).** FLUX.1은 **rectified flow transformer**이고 이미지 자동 인코더의 **latent 공간**에서 학습된다. 자동 인코더는 합성곱 구조로 적대적 목적으로 처음부터 학습했고 **16개의 latent 채널**을 쓴다. 전체 구조는 **double stream 블록과 single stream 블록의 혼합**이다. double stream 블록은 이미지 토큰과 텍스트 토큰에 **별도의 가중치**를 쓰면서 두 토큰열을 이어 붙인 위에서 attention을 한다. 그 뒤 두 열을 합쳐 **38개의 single stream 블록**을 통과시킨다. 마지막에 텍스트 토큰은 버리고 이미지 토큰만 복원한다. 위치 정보는 시공간 좌표 `(t, h, w)`를 인덱스로 하는 3차원 RoPE(회전 위치 임베딩)로 준다(단일 이미지에서는 `t = 0`). (논문)

**이전 판의 질문에 대한 답.** "FLUX가 reflow를 쓰는가?"는 이 슬라이드/강의로는 확정되지 않았으나 논문으로는 확정된다. **FLUX.1 Kontext는 reflow를 쓰지 않는다.** 논문은 (i) FLUX.1을 "rectified flow transformer"라고 부르며 선형 보간 `z_t = (1-t)x + t eps`의 **rectified flow 학습 목적**(식 (3))으로 학습하고, (ii) 적은 스텝 샘플링은 reflow가 아니라 **증류**로 해결한다고 쓴다. [pro] 버전은 flow 목적 뒤에 **latent adversarial diffusion distillation(LADD)** 을, [dev] 버전은 12B 규모 확산 트랜스포머에 **guidance distillation**을 적용한다(논문 3절). 즉 "직선 경로로 학습한 속도 회귀(1-rectified flow)" + "증류"가 현대 모델의 실전 레시피이고, reflow는 선택 사항이다. 이 사실은 Kim 2025 논문도 확인한다. "Flux, SD3, AuraFlow 모두 1-rectified flow로 최고 품질을 내며 약 30 NFE가 필요하다"(논문 1절). 따라서 교수의 "이거 덕분에 나온 게 FLUX"는 **rectified flow 계열 이론의 응용**이라는 큰 의미로 읽어야 한다. 이는 reflow의 사용을 뜻하지 않는다. (논문)

![슬라이드 p43에 들어 있는 원본 그림: Kontext Figure 1 전체](figures/02_raw43_1.png)

**(슬라이드 안의 원본 이미지)** 원본 해상도에서는 각 지시문과 이미지가 선명하다. 두 가지를 확인하자. 첫째, 두 번째 새를 만드는 (c) 단계에서 두 새의 생김새가 동일하고 (d)에서 뒷모습으로 돌려도 고글과 흰 깃털이 유지된다. 이는 컨텍스트 이미지 토큰이 attention으로 직접 참조되기 때문이다(아래 토큰 도식). 둘째, 장면(바, 영화관)은 크게 바뀌어도 캐릭터는 같다. 즉 모델은 "무엇을 바꾸고 무엇을 지킬지"를 지시문에서 읽는다. 이것이 5절의 설계 표에서 말한 **토큰 이어 붙이기가 강조하는 것**(조건과 이미지의 양방향 상호작용)이다.

> 🎓 강의 메모: 교수는 "FLUX Dev라는 버전이 있고 FLUX Kontext라는 버전이 있다"고 소개하며, Kontext는 기존 이미지를 입력해 제품 이미지에 맞춰 장면을 만들거나 여행지에 인물을 넣는 등의 편집을 한다고 설명했다(강의 45:05-46:56, 전사 훼손). 학생들이 직접 검색해 써 보라는 취지였다.

![p44 FLUX: Kontext Figure 2, 지시문 기반 반복 편집(가림 제거 -> 프라이부르크 거리 -> 눈 오는 날)](figures/02_p44.png)

### 8.2 p44: 지시문으로 단계적으로 편집하기

슬라이드 p44는 Kontext 논문의 Figure 2이다. (a) **Input image**: 얼굴이 눈송이 같은 것으로 가려진 젊은 여성의 사진. (b) **"remove the thing from her face"**: 가림이 제거된 사진. (c) **"she is now taking a selfie in the streets of Freiburg, it's a lovely day out."**: 같은 인물이 프라이부르크 거리 배경에서. (d) **"it's now snowing, everything is covered in snow."**: 눈이 내려 쌓인 같은 거리. 캡션: "Iterative, instruction-driven editing. Starting from a reference photo (a), our model successively applies three natural-language edits - first removing an occlusion (b), then relocating the subject to a different scene (c), and finally transforming the scene into snowy weather (d). Character, pose, clothing, and overall photographic style remain consistent throughout the sequence." (슬라이드, 논문 캡션)

이 그림은 세 종류의 편집이 하나의 모델로 처리된다는 것을 보인다. **국소 편집**(가림 제거: 얼굴 일부만 고치고 나머지는 그대로), **장면 전환**(배경은 완전히 바뀌고 인물은 그대로), **전역 변환**(날씨와 질감이 이미지 전체에 영향). 논문은 Kontext가 "국소 편집과 생성 과제를 모두" 다룬다고 쓴다(논문 초록). 이전의 편집 모델들은 마스크(편집할 영역 표시)나 별도의 inpainting 모델이 필요했다. 지시문만으로 하나의 모델이 하는 이유는 학습 데이터가 **수백만 개의 관계 쌍 `(x | y, c)`** 로 구성되어 있기 때문이다(논문 3절, 쌍의 구축 방법은 설명하지 않는다. 확인 불가).

이 편집을 가능하게 하는 입력 구성을 풀어 보자. **토큰 시퀀스 구성** (논문 3절). (1) 컨텍스트 이미지 `y`를 FLUX의 **고정된(frozen) 자동 인코더**로 latent 토큰으로 바꾼다. (2) 그 토큰들을 **타깃 이미지 토큰 `x`(노이즈가 섞인 쪽) 뒤에 이어 붙여** 모델의 이미지 스트림에 넣는다. (3) 위치는 3차원 RoPE `(t, h, w)`로 인코딩하는데, **타깃 토큰은 `(0, h, w)`, 컨텍스트 토큰은 `(i, h, w)`(`i = 1, 2, ...`)** 로 **시간 축에 상수 오프셋**을 준다. 오프셋을 "가상의 시간 스텝"으로 취급해 컨텍스트와 타깃 블록을 깨끗하게 구분하면서도 각 이미지 안의 공간 구조는 그대로 둔다(논문 식 (2)). 이렇게 단순히 시퀀스를 이어 붙이는 방식은 (i) 입력과 출력의 해상도, 종횡비가 달라도 되고 (ii) 컨텍스트 이미지가 여러 장(`y_1, ..., y_N`)으로 쉽게 확장된다. 논문은 **채널 방향으로 `x`와 `y`를 이어 붙이는 방식도 시험했으나 초기 실험에서 더 나빴다**고 보고한다. (논문)

![FLUX.1 Kontext의 토큰 시퀀스: 텍스트, 노이즈 토큰, 컨텍스트 토큰을 이어 붙이고 3D RoPE의 시간 오프셋으로 구분(필자 도식, 논문 3절 기반)](figures/02_diag_kontext_tokens.png)

**(일: 직접 그린 도식)** 맨 위 한 줄이 입력 토큰 시퀀스다. 노란 상자는 지시문 `c`의 텍스트 토큰, 파란 상자는 노이즈가 섞인 **타깃 latent 토큰** `z_t`(RoPE 시간 좌표 0), 초록 상자는 **컨텍스트 이미지의 latent 토큰**(고정, 노이즈 없음, RoPE 시간 좌표 1)이다. 보라색 블록이 double stream(텍스트/이미지 별도 가중치, attention은 전체 연결)과 38개의 single stream이고 **모든 토큰이 서로를 본다(full attention)**. 마지막 빨간 상자는 텍스트와 컨텍스트 토큰을 버리고 타깃 토큰만 남겨 속도 `v_theta`를 내고 디코더로 이미지를 만든다는 뜻이다. 아래 주석의 손실식은 논문 식 (3)과 같다.

**설계 선택의 의미 (이 구조가 강조하는 것과 희생하는 것).**

| 선택 | 강조하는 것 | 희생하는 것 |
|---|---|---|
| 컨텍스트를 **토큰으로 이어 붙임** (채널 연결이 아님) | 컨텍스트가 모든 위치에서 attention으로 직접 참조됨. 크기와 종횡비가 달라도 됨, 여러 장 가능 | 시퀀스 길이가 늘어 attention 비용 증가(컨텍스트 해상도에 비례) |
| 컨텍스트에 **노이즈를 더하지 않음**, frozen 인코더 | 원본 내용이 깨끗하게 유지되어 보존 쉬움 | 컨텍스트 오류가 그대로 전달 |
| **3D RoPE 오프셋**으로 구분 | 컨텍스트와 타깃의 공간 구조 유지, 같은 위치끼리 대응 쉬움 | 오프셋 규칙이 어긋나면 혼동(논문은 고정 규칙 사용) |
| `y = ∅` 허용 | 한 모델이 생성과 편집 모두 | 순수 생성 능력 유지를 위해 데이터 혼합 필요 |
| 텍스트와 이미지를 **같은 시퀀스**에서 처리 | 지시문의 영향력이 모든 이미지 토큰에 미침 | 텍스트 스트림이 이미지에 압도될 수 있음(일, 추정) |

**학습.** 시작점은 **FLUX.1 text-to-image 체크포인트**이고, image-to-image와 text-to-image를 함께 미세조정한다(논문 3절). 손실은 rectified flow 식이다. `L = E ||v_theta(z_t, t, y, c) - (eps - x)||^2`, `z_t = (1-t) x + t eps`이다. **여기서 방향이 이 장과 반대다.** 논문은 `t = 0`이 데이터 `x`, `t = 1`이 노이즈 `eps`이고 속도 `eps - x`를 회귀한다(이 장의 `X_1 - X_0`에서 `t -> 1 - t`로 바꾸면 부호가 반대). 시간 샘플링은 균일이 아니라 **logit-normal shift 스케줄**을 쓰고 해상도에 따라 모드를 바꾼다(논문). 순수 text-to-image 쌍(`y = ∅`)은 `y` 토큰을 생략한다. 이 장의 식으로 옮겨 쓰면 이전 절의 기본 학습식(3절)과 같은 틀임을 알 수 있다.

![p45 FLUX: Kontext Figure 6, 제품 사진: 입력, 치마만 추출, 천 확대](figures/02_p45.png)

### 8.3 p45: 제품 사진과 국소 요소 추출

슬라이드 p45는 논문의 Figure 6 "Product Photography"이다. (a) **Input image**: 초록 풀밭에 앉아 두 손으로 얼굴을 가린 흰 블라우스와 꽃무늬 치마를 입은 여성 사진. (b) **"extract only the skirt over a white background, product photography style"**: 흰 배경에 치마만 전시한 사진. (c) **"show me an extreme closeup of the fabric"**: 천의 꽃무늬와 질감을 극단적으로 확대. 캡션: "(a) Input image showing the full outfit. (b) Extracted skirt on a white background in a product-photography style. (c) Extreme close-up of the skirt's fabric, highlighting texture and pattern details." (슬라이드, 논문)

이 예는 "편집"이 아니라 **재구성**에 가깝다. 입력 이미지에서 치마만 골라 새 배경으로 옮기고(b), 같은 치마의 천을 더 가까이 본 새로운 시점의 이미지(c)를 만든다. 즉 모델이 입력의 **의미 단위(치마, 천, 무늬)** 를 이해하고 있다. 입력에는 없던 해상도의 디테일(천의 올)을 만들어 낸다는 점에서, 이것은 복사가 아니라 **조건부 분포 `q(x | y, c)`에서의 샘플링**이다. 같은 지시를 주어도 시드가 다르면 결과가 조금씩 다르다는 5절의 Q&A 결과와 이어진다. 한계는 논문도 인정한다. 과도한 반복 편집은 **시각적 아티팩트**를 만들어 품질을 떨어뜨릴 수 있고 지시를 정확히 따르지 못하는 경우도 있으며, 증류 과정이 아티팩트를 만들 수 있다고 쓴다(논문 5절 Limitations). 평가를 위해 **KontextBench**(실제 사용 사례 1,026개 이미지-프롬프트 쌍, 여섯 과제)를 새로 만들었다(논문). 이 장에서는 Kontext 자체의 성능 비교표는 다루지 않는다.

슬라이드 p43-p45가 이 장에서 맡는 역할은 세 가지다. 첫째, **이론(직선 경로 + 속도 회귀)이 현실의 최고 수준 모델의 기반**이라는 사실. 둘째, 조건 설계(토큰 이어 붙이기)가 5절의 조건부 flow matching의 실제 구현이라는 사실. 셋째, 몇 스텝으로 줄이는 방법이 reflow만이 아니라 **증류, 가이던스 증류**를 포함한다는 사실이다. 교수는 이어서 "이 이미지를 latent 공간에서 flow matching하는 것"이라고 말했다(강의 47:45, 전사 훼손). 요즘 이미지 모델은 픽셀이 아니라 압축된 latent(위의 16채널 자동 인코더)에서 flow matching을 한다. 차원이 작아서 attention이 감당 가능하기 때문이다(일).

**실무에서의 의미: 컨텍스트가 있으면 시퀀스가 길어진다.** FLUX 계열은 보통 이미지를 8배 다운샘플한 latent에서 `2 x 2` 패치로 토큰을 만든다(일반 구현 지식이며 이 논문 본문의 숫자는 아님, 일). 이 가정으로 `1024 x 1024` 이미지는 latent `128 x 128`, 토큰 `64 x 64 = 4096`개다. 컨텍스트 이미지를 하나 붙이면 이미지 토큰이 약 `8192`개로 두 배가 되고, 전체 attention의 비용은 토큰 수의 제곱에 비례하므로 이미지 부분의 attention 비용은 약 **4배**가 된다(텍스트 토큰은 별도). 이것이 토큰 이어 붙이기의 비용 측면의 대가이며, 논문이 "추론 지연 감소"를 앞으로의 과제로 꼽는 이유 중 하나일 것이다(추정). 한편 조건이 정보가 풍부하다는 점은 5절의 숫자 예(정답의 흩어짐 감소)와 맞물려 학습 안정성에 이득이 된다. 제품 사진 예에서 "치마만 추출"이라는 지시는 조건 분포를 매우 좁게 만들어 결과가 일관되게 나오는 이유이기도 하다.

![p46 Discussion points: 2D is ok. How about images and videos? How straight are the flows? Error due to the reflow?](figures/02_p46.png)

### 8.4 p46: 열린 질문, 이미지와 비디오에서도 곧은가? reflow의 오차는?

슬라이드 p46의 제목은 "Discussion points"이고 두 줄이다. **"2D is ok. How about images and videos? How straight are the flows?"** 그리고 **"Error due to the reflow?"** 가 전부이다. (슬라이드)

교수의 해설(강의 47:45-49:46, 전사 훼손)을 정리하면 두 질문이다. **(1) 2차원에서는 곧아지는 것이 눈에 보이지만(6-7절의 시뮬레이션), 이미지나 비디오 같은 고차원에서 정말 곧아지는가?** 그림으로 볼 수 없으니 곡률 같은 **측정 지표가 필요**하다(11절). **(2) 그리고 reflow 과정에서 오차가 생기지 않는가?** 교수는 "인터폴레이션을 벨로시티로 해서 모델을 배운 것이니, 그 모델의 벨로시티를 따라서 만든 [쌍]이 실제 [분포]가 아닐 수도 있다"고 말했다(49:19, 전사 훼손; 대괄호는 필자 복원). 이 한 문장이 9절 전체의 출발점이다. 학습된 속도장은 완벽하지 않으므로 그 속도장을 따라 만든 `Z_1`은 진짜 데이터 `X_1`과 같지 않다. 그런 `Z_1`을 다음 학습의 정답으로 쓰면 오차가 대물림된다.

이 두 질문을 구분해서 기억하자. 질문 1은 **직선성 측정**(곡률 `S`, IVD)의 필요, 질문 2는 **분포 drift**(fake pair 문제)이다. 이후 슬라이드가 둘 다 답한다. p47-p53이 질문 2(문제와 해결), p54-p56이 질문 1(측정과 실험)이다. 교수는 이어서 이 부분이 "엄청 메이저 업그레이드는 아니고 저희 연구실에서 연구했던 업그레이드"라고 소개했다(강의 1:02:24). 아래 두 절은 Kim 등 *Balanced Conic Rectified Flow*(NeurIPS 2025)의 내용이다.

**핵심 정리 (8절)**

- FLUX.1 Kontext는 latent 공간의 rectified flow transformer(double stream + 38 single stream 블록, 16채널 latent, 3D RoPE)이다. **reflow를 쓰지 않고** 선형 보간 flow matching 학습 + 증류(LADD, guidance distillation)로 빠르게 만든다(논문).
- 조건화: 컨텍스트 이미지 토큰을 타깃 토큰 뒤에 이어 붙이고 3D RoPE의 시간 오프셋으로 구분한다. 채널 연결은 초기 실험에서 더 나빴다.
- 손실: `||v_theta(z_t, t, y, c) - (eps - x)||^2`, `z_t = (1-t)x + t eps` (논문은 `t = 1`이 노이즈이므로 이 장과 방향이 반대).
- 열린 질문: 고차원에서의 직선성은 어떻게 재는가? reflow 오차는 분포를 얼마나 어긋나게 하는가?

**자주 헷갈리는 점 (8절)**

- "FLUX는 reflow로 빨라졌다"는 오해: 논문상 증류로 줄인다. 1-rectified flow만으로도 최고 품질이 가능하다.
- "latent 공간 flow matching"의 `x`는 픽셀이 아니라 자동 인코더의 latent이다. 샘플링 마지막에 디코더로 이미지를 복원한다.
- 지시문(텍스트)과 컨텍스트 이미지는 **둘 다 조건**이다. 컨텍스트는 노이즈 없는 토큰으로, 타깃은 노이즈가 있는 토큰으로 들어간다.

**스스로 점검 (8절)**

1. Q. Kontext가 조건으로 받는 것은? A. 컨텍스트 이미지 `y`(없을 수 있음)와 자연어 지시문 `c`. 모델은 `p(x | y, c)`를 근사한다.
2. Q. 컨텍스트 이미지는 어떻게 모델에 들어가나? A. frozen 자동 인코더로 latent 토큰이 되어 타깃 이미지 토큰 뒤에 이어 붙고, 3D RoPE의 시간 좌표 오프셋(`i = 1, 2, ...`)으로 구분된다.
3. Q. FLUX 계열은 몇 스텝 샘플링을 어떻게 달성하는가? A. reflow가 아니라 증류(LADD, guidance distillation)다.
4. Q. 논문의 `z_t = (1-t)x + t eps`와 이 장의 `X_t = (1-t)X_0 + tX_1`은 방향이 어떻게 다른가? A. 논문은 `t = 0`이 데이터, 이 장은 `t = 0`이 노이즈이다. 그래서 논문의 속도는 `eps - x`, 이 장은 `X_1 - X_0`이다.
5. Q. p46의 두 질문을 요약하면? A. (1) 고차원에서도 flow가 곧은가(측정 필요), (2) reflow 과정의 오차는 없는가(drift).
