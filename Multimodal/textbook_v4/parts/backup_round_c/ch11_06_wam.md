## 5. WAM (World Action Model): 미래를 그릴 줄 알면 행동(action)도 더 잘 내는가 (슬라이드 p17-p25)

### 5.1 동기: 질문이 반복된다 (p17)

![p17 WAM (World Action Model): 시각 정보가 어디까지 도움을 줄 수 있는가](figures/11_p17.png)

(슬라이드 이미지) 슬라이드 제목의 빨간 글씨가 VLA에서 **WAM**으로 옮겨 갔다. 이 쪽은 `WAM (World Action Model)`이라는 정의 제목과 p8과 같은 질문만 있다: "Action planning 문제에서, visual information이 '어디까지' 도움을 줄 수 있는가?"

VLA에서는 시각 정보가 **입력**이었다. 그런데 우리는 앞선 주제(Week 7-9)에서 **월드 모델**, 즉 "현재 장면과 행동(action)이 주어지면 미래 장면(영상)을 만들어 내는 모델"을 잘 만들게 되었다. 그렇다면 "미래를 그릴 줄 아는 모델이라면 행동도 더 잘 낼 것"이라는 가설이 자연스럽다. 교수의 표현을 풀면, 비디오 생성을 그렇게 열심히 해 놓았으니 그 월드 모델로 액션 모델을 만들어 보자는 흐름이다(🎓 강의 메모).

**이 쪽이 하는 일.** p17에서 새로 생긴 정보는 제목의 빨간 글씨가 VLA에서 **WAM**으로 옮겨 갔다는 것, 부제 `WAM (World Action Model)`, 그리고 p8과 똑같은 질문이다. 같은 질문을 되풀이하는 것은 군더더기가 아니라 구조다. 이 장의 모든 모델이 이 한 질문에 대한 서로 다른 대답이고, p12-p16의 대답(VLA: 시각은 입력일 뿐)이 끝났으니 다음 대답을 시작한다는 신호다.

**World Action Model이라는 이름.** 월드 모델(world model)은 "지금 장면과 행동(action)이 주어지면 다음 장면이 어떻게 바뀌는가"를 예측하는 모델이고, 앞 주제(Week 7-9)에서 영상 생성 모델의 응용으로 배운 것이다. WAM은 이 월드 모델이 **행동도 함께 다루게** 한 것이다. Fast-WAM 논문은 WAM을 "미래 시각 예측과 행동 모델링을 하나의 틀에서 결합한 모델"로 소개하고, 이 이름은 "World Action Models are Zero-shot Policies"(arXiv 2602.15922)의 용어를 따른다고 적는다(논문 1-2절). 같은 논문은 기존 VLA의 사전학습(pretraining)이 대체로 정지 이미지와 글에 기반해 "행동에 따라 물리 세계가 어떻게 변하는가"를 명시적으로 모델링하지 않는다고 지적한다(논문 2절).

**학습(training) 신호의 양을 비교해 보자(일).** VLA의 정답은 "다음 행동(action) chunk"뿐이다. 행동 32개 x 14차원 = 448개 숫자다. WAM은 여기에 "미래 프레임의 잠재 토큰"이 정답으로 더해진다. 프레임당 192토큰, 미래 8프레임이라 가정하면 1,536토큰이다(192는 LingBot-VA의 값을 빌린 가정, 5.3절). 토큰 수만 보면 WAM의 학습 신호가 수 배 이상 풍부하다. "영상을 예측하게 하면 모델의 내부 표현이 장면의 변화 규칙을 담게 된다"는 기대가 여기서 나온다. 다만 토큰 수가 곧 쓸모 있는 정보량은 아니라서 실제 이득은 실험으로 확인해야 한다(추정).

**LingBot-VA 논문이 지적하는 VLA의 약점(표현 얽힘).** 논문은 대부분의 VLA가 "관측(observation)에서 행동(action)으로 가는 하나의 신경망"이라서 시각 이해, 물리 동역학, 운동 제어를 **하나의 지도 신호**로 한꺼번에 배워야 하며, 이 얽힘 때문에 샘플 효율과 일반화가 낮다고 주장한다(1절). 월드 모델을 따로 두면 앞 단계(영상 예측)는 대규모 영상 데이터로 물리적 prior를 배우고 뒷 단계(행동)는 로봇 시연만으로 학습한다고 한다(3.1절). 이것은 논문의 주장이며 이 장이 독립적으로 검증한 것은 아니다.

**이후 쪽을 읽는 틀: 세 가설.**

| 이름 | 내용 | 이 장에서의 위치 |
|---|---|---|
| H0 (VLA) | 시각 정보는 입력으로만 써도 충분하다 | p12-p16 |
| H1 (학습(training) 때) | 학습 중 미래 영상을 예측하게 하면 표현이 좋아져 행동(action)이 나아진다 | p24-p25, p31 |
| H2 (추론(inference) 때) | 추론 중 미래 영상을 실제로 그려서 행동(action)에 쓰면 더 낫다 | p19-p23, p30 |

p18-p23은 H1과 H2를 모두 쓰는 구조(WAM)가 어떻게 생겼는지 보여 주고, p24 이후는 둘을 갈라 어느 쪽이 이득의 원인인지 가린다. 비유하면, 체스 선수가 수를 두기 전에 말을 옮긴 뒤의 판을 머릿속에 그려 보는 것이 H2이고, 수많은 대국을 복기하며 판이 변하는 규칙을 몸에 익히는 것이 H1이다. 숙련되면 일일이 상상하지 않아도 좋은 수가 나올 수 있다. 이 비유는 필자의 것이다.

### 5.2 WAM의 답: 미래 관측(observation)과 행동(action)을 함께 생성한다 (p18)

![p18 WAM: 미래 관측과 행동을 둘 다 생성하는 것이 action planning에 더 도움이 된다](figures/11_p18.png)

(슬라이드 이미지) 같은 p10 그림이지만 **출력에 미래 관측(Future Observation)이 추가**되었다. 빨간 점선 상자가 행동(action) chunk $a_t\dots a_{t+H}$와 미래 관측(observation) 이미지 3장(카메라 3대의 미래)을 묶어 강조한다. 슬라이드의 결론 문장: "⇒ Observation 뿐만이 아니라, **future observation과 action을 둘 다 생성하는 것이 action planning에 더 도움이 된다.**" 아래 질문: "future observation을 생성하는 게 어떻게 도움이 되나? → 뒤 두 장" 이 질문에 답하는 것이 p19-p20이고, 그 결론이 p24-p25다.

그림의 오른쪽 빨간 상자 안을 자세히 읽으면 출력이 **두 종류**임을 알 수 있다. 왼쪽 `Action chunk`($a_t,\ a_{t+1},\ \dots,\ a_{t+H}$)는 p10과 같은 행동(action) 열이고, 오른쪽 `Future Observation`은 **카메라 세 대에 대한 미래 장면 이미지 세 장**(옷감이 접히는 중인 모습)이다. 슬라이드 문장의 `+`가 이 둘의 결합이다. 입력은 p9와 같다(`View 1, 2, 3`과 `"fold shirt"`).

**"미래 관측(observation)을 생성한다"는 말의 정확한 뜻.** 모델이 내는 미래 관측은 카메라로 찍은 픽셀 이미지가 아니라 보통 **VAE 잠재 토큰**이다(5.3절). 필요하면 VAE 디코더로 이미지로 되돌릴 수 있다. 몇 프레임을 만드는지는 모델마다 다르다. Fast-WAM은 행동(action) 32개에 대응해 시간 4배 압축된 미래 8프레임 잠재를 쓴다(논문 4.1절, 일 계산: 32/4 = 8). 그림은 세 장만 그렸지만 개념을 보이려는 단순화다.

**왜 "더 도움이 된다"고 말하나.** 슬라이드의 한 줄 답은 가설이다. 근거는 두 갈래로 정리할 수 있다. (1) 미래 영상을 맞히려면 모델이 "행동(action)이 장면을 어떻게 바꾸는가"(물리 동역학)를 알아야 하므로 학습된 표현이 행동에도 도움이 된다. (2) 미래 영상을 실제로 그려서 행동의 조건으로 쓰면 "목표 장면"을 명시적으로 가지게 된다. 둘의 차이가 p17의 H1(학습(training) 때)과 H2(추론(inference) 때)이고, 이 쪽은 **둘을 구분하지 않고** 한꺼번에 주장한다. 구분은 p24부터다.

**한 번에 세 가지가 달라진다.** VLA(OpenVLA, pi0)와 비교하면 (a) 출력 모달리티가 둘이고, (b) 모델의 몸통이 VLM이 아니라 **영상 생성 모델**이며, (c) 학습(training) 손실(loss)이 행동(action) 하나에서 행동 + 영상 두 개로 늘어난다. 이 세 변화가 아래 p19-p23의 구조 그림에 하나씩 나타난다. 슬라이드 아래 문장 "future observation을 생성하는 게 어떻게 도움되나? -> 뒤 두 장"은 곧바로 p19와 p20이 Joint와 IDM 두 구조를 통해 설명한다는 예고다. 강의에서는 이 부분을 "왜 WAM이 좋은가"의 질문으로 이어 갔다(🎓 강의 메모).

### 5.3 WAM을 이해하는 데 필요한 부품 (기초 보충)

**월드 모델과 비디오 DiT.** 월드 모델은 "(현재 관측(observation), 행동(action)) → 미래 관측"을 예측한다. **DiT(Diffusion Transformer)**는 노이즈 낀 토큰 열을 transformer로 denoise하는 생성기다. 비디오 DiT는 **영상 잠재(latent) 토큰**을, 행동 DiT는 **행동 토큰**을 denoise한다.

**VAE 잠재(latent).** 영상을 픽셀 그대로 처리하면 너무 크다. 그래서 VAE 인코더로 **작은 격자의 잠재**로 압축한 뒤 그 위에서 생성한다. Wan2.2 계열의 VAE는 시간 4배, 가로세로 각 16배 압축이고 patchify로 공간을 2배 더 줄인다(LingBot-VA 4.2절). 숫자 감각을 위해 토이를 하나(일): 영상 33프레임은 시간 압축 후 $(33-1)/4+1=9$개의 잠재 프레임이 된다(첫 프레임은 따로 두는 인과적 VAE 구조, 추정). 한 시점 이미지를 가로세로 256px로 쓰면 공간은 $256/32=8$이라 한 프레임에 $8\times8=64$토큰이 된다. 카메라 3대를 이어 붙이면 프레임당 192토큰으로, LingBot-VA가 보고한 $N=192$와 같은 크기다(논문의 해상도는 확인 못 해 추정).

**프레임 기호.** 슬라이드의 $f_0, f_1,\dots,f_h$는 시간 순서의 **프레임 잠재**이고 $f_0$는 **지금의 관측(initial observation)**, $f_1..f_h$가 **미래**다. $a_1,\dots,a_h$는 행동(action) 잠재(행동 토큰)다. 색: 진한(테두리 굵은) 상자는 정답(GT), 연한 상자는 노이즈 낀 것(학습(training)), 빗금은 순수 노이즈(추론(inference))다.

**역동역학(IDM).** $a=g(o_t,o_{t+1})$, 즉 "장면 $o_t$에서 $o_{t+1}$로 가려면 어떤 행동(action)이 필요했는가"를 맞히는 모델이다. 정방향(행동 → 다음 장면)의 반대다. 월드 모델이 미래 장면을 만들고, IDM이 그 장면에 이르는 행동을 역산하면 행동이 나온다.

![wam_paradigms WAM 세 가지 추론 방식](figures/11_diag_wam_paradigms.png)

(일: 직접 그린 도식) Fast-WAM 논문의 Fig. 1이 정리한 구분이다. 이 쪽의 p19-p20, p26-p28이 각각 (A), (B), (C)에 해당한다. 아래 절에서 하나씩 본다.

도식은 세로 세 줄(A, B, C)이고 위에서 아래로 "입력 -> 계산 -> 출력 -> 지연"을 읽는다. **(A) Joint**의 계산 상자는 영상과 행동(action)의 **공동 denoising x10**(한 번의 반복에 둘을 같이)이고 출력은 미래 영상과 행동이다. **(B) IDM형**은 계산 상자가 둘이다. 먼저 영상을 10 step 완성하고 그 KV cache를 읽으며 행동을 10 step 돌린다. **(C) Fast-WAM**은 첫 프레임 $f_0$를 Video DiT에 **한 번만** 통과시켜(single forward) K/V를 얻고, 행동만 10 step denoise하며, 미래 영상은 만들지 않는다. 아래 상자는 지연이다. 580 ms, 810 ms, 190 ms를 190으로 나눈 3.05배, 4.26배, 1배는 일 계산이다. 도식에서 눈에 띄는 것은 (C)의 계산 상자 개수가 (A)와 같지만 **상자 안의 일의 양이 다르다**는 점이다. (C)의 첫 상자는 반복이 없는 한 번의 통과인 반면 (A)의 첫 상자는 영상 토큰 전체를 10번 반복한다. 슬라이드 p19-p20이 (A), (B)를, p26-p28이 (C)를 다룬다.

### 5.4 구조 1: Joint training + Joint generation (p19)

![p19 WAM Joint generation: 영상과 행동을 함께 denoise](figures/11_p19.png)

(슬라이드 이미지) 슬라이드의 "Case 1. Joint training ⇒ Joint generation 하는 방법. (WAM의 가장 기본 model architecture)". 왼쪽 `Joint Training`: 아래 입력 $f_0$(진한 파랑), $f_1\dots f_h$(연한 파랑, 노이즈), $a_1\dots a_h$(연한 노랑, 노이즈)가 `Video DiT`와 `Action DiT`를 통과해 위 출력 $f_1\dots f_h$, $a_1\dots a_h$가 된다. 아래 라벨은 `Joint Video & Action Denoising`이다. 오른쪽 `Joint Generation`: 추론(inference)도 같은 모양이지만 $f_1..f_h$와 $a_1..a_h$가 **빗금(순수 노이즈)**이다.

![p19 crop WAM joint](figures/11_p19_crop_a.png)

(슬라이드 이미지 확대) 학습(training)은 "현재 프레임 $f_0$를 조건으로 미래 영상과 행동(action)을 **동시에** 노이즈에서 깎아내는" 문제다. 추론(inference)도 똑같이 $f_0$만 가지고 영상과 행동을 함께 생성한다. 교수는 "지금까지 다뤄 온 월드 모델에 아무것도 안 붙이고 액션만 붙인 가장 기본 형태"라고 소개했다(🎓 강의 메모).

**블록별로 보면** (Fast-WAM 논문의 Joint 변형 설명):
- 입력: $f_0$(깨끗한 현재 잠재), 노이즈 낀 $f_{1:h}$(영상), 노이즈 낀 $a_{1:h}$(행동(action)), 글 지시, flow 시간.
- 처리: Video DiT와 Action DiT가 **attention을 공유**하며(양방향) 같은 denoising 단계를 함께 진행한다.
- 출력: 미래 영상 잠재의 속도와 행동(action)의 속도. 둘을 각각 flow matching 손실(loss)로 학습한다.

**설계의 의미.** 행동(action)이 denoise되는 모든 단계에서 **영상이 만들어지는 중간 상태**를 본다. 행동과 영상이 서로를 끌어 주므로 가장 "깊게" 결합되지만, **추론(inference) 때도 영상을 같이 denoise해야 해서 가장 느리다.** 이 장의 Fast-WAM 측정에서 Joint 변형의 지연은 580 ms다(논문 Fig. 4, 6절).

#### Joint 방식을 단계와 숫자로 따라가기 (일, Fast-WAM의 Joint 변형 기준)

그림 왼쪽 `Joint Training`을 아래에서 위로 읽으면 입력은 $f_0$(진한 파랑, 깨끗한 현재 프레임), $f_1\dots f_h$(연한 파랑, 노이즈 낀 미래 프레임), $a_1\dots a_h$(연한 노랑, 노이즈 낀 행동(action))이고, 모두 하나의 점선 상자(`Joint Video & Action Denoising`) 안에 있다. 점선은 "같은 상자 안의 토큰은 서로 볼 수 있다"는 뜻이다(mask visibility). 위로는 $f_1\dots f_h$와 $a_1\dots a_h$의 **깨끗한 정답 방향**이 나온다. 오른쪽 `Joint Generation`은 같은 구조에서 미래 영상과 행동이 **빗금(순수 노이즈)**이다. 단계별로 쓰면:

1. 현재 카메라 이미지를 VAE로 인코딩해 $f_0$를 만든다(깨끗한 첫 프레임).
2. 미래 프레임 잠재 $f_{1..h}$와 행동(action) $a_{1..h}$를 가우시안 노이즈로 초기화한다. Fast-WAM의 설정으로 쓰면 행동 32개, 영상은 미래 8프레임(논문 4.1절).
3. **10번의 denoising step**을 돈다. 매 step마다 Video DiT는 ($f_0$ + 노이즈 낀 8프레임)을, Action DiT는 32개 행동(action) 토큰을 처리하고, 두 쪽이 attention을 **서로 읽을 수 있게** 공유한다. 한 step이 끝나면 영상과 행동이 모두 한 걸음씩 깨끗해진다.
4. 10 step 뒤의 행동(action) 32개를 로봇에 보낸다. 영상은 버리거나 확인용으로 디코딩한다.

**손실(loss)은 둘이다.** 영상 잠재의 속도를 맞히는 flow matching 손실과 행동(action) 속도를 맞히는 flow matching 손실을 더한다($\mathcal L=\mathcal L_{act}+\lambda\mathcal L_{vid}$, 6.1절). 한 번의 forward가 두 목표에 동시에 gradient를 흘린다.

**강조하는 것과 희생하는 것.** 강조: 행동(action)이 매 step마다 **만들어지고 있는 영상**을 보며 서로 교정하므로 영상과 행동이 가장 깊게 묶이고, 구현이 단순하다(월드 모델에 행동 토큰만 추가). 희생: (1) 추론(inference)에서도 **영상 토큰 전체를 10번** 돌려야 해 느리다(Fast-WAM 틀에서 580 ms, 논문 Fig. 4). (2) 학습(training) 때와 추론 때 영상 입력이 다르다. 학습 때 노이즈 정도는 데이터에서 무작위로 뽑힌 값이고 추론 때는 전부 순수 노이즈에서 시작해 단계마다 모델 자신이 만든 값을 쓴다(일반 flow 모델과 같은 성질이라 Joint만의 문제는 아니다).

**용어 혼동 주의.** 슬라이드 문장 "Joint training => Joint generation"에서 앞의 **joint training**은 영상과 행동(action)을 같은 학습(training)에서 함께 맞히는 **학습 방식**이고, 뒤의 **joint generation**은 추론(inference) 때 영상과 행동을 한 번에 함께 만드는 **추론 방식**이다. 둘은 독립이다. 학습은 joint로 하고 추론은 다른 방식(p20의 순차 방식, p26 이후의 행동만)으로 할 수도 있다. 이 구분이 p24의 결론(학습이 중요하다)을 이해하는 열쇠다.

### 5.5 구조 2: IDM형, 미래를 먼저 만들고 그 조건으로 행동(action) (p20)

![p20 WAM IDM: 영상을 먼저 생성하고 그것을 조건으로 행동](figures/11_p20.png)

(슬라이드 이미지) 슬라이드의 "Case2. co-training, future observation을 생성하고, 그것이 다음 action generation에서의 condition이 된다." 왼쪽 `Joint Training`: 왼쪽 상자(`Video Denoising`)에서 $f_0$와 노이즈 $f_{1:h}$가 `Video DiT`를 지나 $f_{1:h}$를 낸다. 빨간 점선 상자와 화살표는 **이 출력 $f_{1:h}$가 오른쪽 `IDM: action conditioned on future`의 입력으로 들어감**을 강조한다. 오른쪽 `Alternative Generation`: 추론(inference)은 두 단계다. (1) `Denoise Video` (2) `KV Cache`를 넘겨 `Denoise Action`. 그림 아래 라벨 "(B) Future video prediction followed by action prediction".

![p20 crop WAM IDM](figures/11_p20_crop_a.png)

(슬라이드 이미지 확대) 학습(training) 때는 영상 branch와 IDM branch가 따로 보이지만 같은 데이터에서 **영상 손실(loss)과 행동(action) 손실을 함께** 학습한다. 추론(inference)은 먼저 영상을 완전히 denoise해 미래 $f_{1:h}$를 얻고, Video DiT의 **KV cache**를 Action DiT에 넘긴다. Action DiT가 그 K/V(미래 영상 정보)를 읽으며 행동을 denoise한다.

교수의 설명을 풀면: 이상적으로는 생성된 영상을 다시 입력으로 넣어 행동(action)을 만드는 것이 옳지만 그러면 Video DiT를 두 번 forward해야 한다. 그래서 **KV cache를 저장했다가 가져다 쓴다.** 엄밀히는 생성 중 중간 결과물과 완성된 영상 조건의 결과물이 다를 수 있으나 "모델이 알아서 맞추겠지" 하는 기대로 쓴다는 것이다(🎓 강의 메모).

**설계의 의미.** (A)와 달리 행동(action)이 **완성된 미래 영상**만 조건으로 삼는다(깨끗한 미래를 목표로 삼는 IDM). 단계별로 순차적이라 **추론(inference)이 가장 길다(810 ms)**. 미래 영상이 틀리면 행동도 틀린 영상에 맞춰질 수 있다는 위험이 있다(7절 ImageWAM의 동기).

#### IDM 방식을 단계와 숫자로 따라가기 (일, Fast-WAM의 IDM 변형 기준)

그림 왼쪽 `Joint Training`은 점선 영역이 **둘**이다. 왼쪽 `Video Denoising` 영역에서 $f_0$와 노이즈 낀 $f_{1..h}$가 Video DiT를 거쳐 영상 손실(loss)을 만들고, 오른쪽 `IDM: action conditioned on future` 영역의 입력에는 **노이즈 없는 진한 $f_{1..h}$**가 들어간다(빨간 점선 화살표가 위쪽 출력 $f_{1..h}$에서 아래쪽 IDM 입력으로 이어진다). 여기서 읽어야 할 사실은 학습(training) 때 IDM이 읽는 미래는 **모델이 만든 것이 아니라 데이터의 진짜 미래 프레임**(진한 상자 = GT, 위 범례)이라는 점이다. 추론(inference)은 그림 오른쪽 `Alternative Generation`이 보여 준다.

1. `1. Denoise Video`: $f_0$와 순수 노이즈(빗금) $f_{1..h}$에서 시작해 Video DiT를 10 step 돌려 미래 영상 $f_{1..h}$를 완성한다.
2. `KV Cache`: 그 Video DiT의 K/V를 저장해 Action DiT로 넘긴다.
3. `2. Denoise Action`: 노이즈 행동(action) $a_{1..h}$를 Action DiT가 10 step 돌려 denoise한다. 매 step마다 캐시된 영상 K/V를 읽는다.

**학습(training)과 추론(inference)이 어긋나는 지점.** 학습 때 IDM은 GT 미래를, 추론 때는 모델이 만든 미래를 읽는다. 생성된 미래에는 오차가 섞여 있으므로 IDM이 연습하지 못한 입력을 만날 수 있다. Fast-WAM 논문이 IDM 변형에서 GT 영상 토큰에 **노이즈 증강을 확률 0.5**로 적용하는 것도(LingBot-VA의 방식을 따른 것, 논문 4.1절) 이 간극을 줄이려는 장치다. 한편 교수는 "생성 중 중간 결과물과 완성된 영상을 조건으로 줬을 때의 결과물은 다를 수 있다"고 짚었다(🎓 강의 메모). 이는 KV cache에 담기는 값이 **완성된 영상을 다시 forward한 값이 아니라 생성 과정에서 이미 계산된 값**이라는 근사를 가리키는 것으로 읽힌다(필자 해석, 추정).

**비용을 읽는 법.** 영상을 먼저 끝까지 denoise한 뒤 행동(action)을 시작하므로 두 단계를 **겹칠 수 없다**. 같은 틀의 Joint 변형(580 ms)보다 IDM 변형이 더 느린 810 ms다(논문 Fig. 4). 두 변형이 영상 branch를 모두 10 step 돌린다는 점을 보면 차이가 어디서 나는지는 논문이 설명하지 않는다(확인 불가). 구현의 병렬화 차이일 수 있다(추정).

**강조하는 것과 희생하는 것.** 강조: 행동(action)이 **완성된 목표 영상**을 보고 정해지므로 "어떤 장면이 되어야 하는가"가 명시되고, 영상과 행동의 역할이 분리되어 영상은 영상대로, 행동은 행동대로 학습된다. 희생: (1) 가장 느리다. (2) 미래 영상이 틀리면 행동이 그 틀린 영상에 맞춰질 수 있다. (3) 학습(training)과 추론(inference)의 입력 분포가 다르다.

![fastwam_fig1 세 가지 WAM 패러다임 (논문 Fig. 1)](figures/11_paper_fastwam_fig1.png)

(논문: Fast-WAM, Fig. 1) 위가 학습(training), 아래가 추론(inference)이다. (A) Joint: 영상과 행동(action)을 함께 denoise. (B) Causal WAMs: 미래 영상을 먼저 만들고 행동을 그 조건으로 예측(논문은 이를 "video-then-action", 이 패러다임을 따르는 변형의 이름을 `IDM`이라 부른다). (C) 제안 방식. 슬라이드 p19-p20과 p26-p28은 이 그림을 쪼개 보여 준 것이다.

그림의 읽는 법. 범례는 위쪽에 있다: 진한 상자 = 정답(GT) 잠재 프레임/행동(action), 연한 상자 = 노이즈 낀 것, 빗금 = 순수 노이즈, 점선 상자 = `mask visibility`(같은 점선 안의 토큰끼리 서로 볼 수 있음)다. (A)는 학습(training) 줄에서 점선이 **하나의 큰 상자**로 영상과 행동을 모두 감싼다. (B)는 학습 줄이 둘로 갈라지는 것이 특징이다: 왼쪽 `Video Denoising`과 오른쪽 `IDM: action conditioned on future`가 각각의 점선을 가진다. (C)는 학습에서 점선이 `Action conditioned on obs.`(행동과 $f_0$)와 `Video Denoising`(미래 영상) 둘로 나뉘어, 행동이 미래 영상을 **보지 못한다**는 것이 그림에 나타난다. 추론(inference) 줄에서 (C)만 `1. Single Forward Pass`라는 작은 상자가 있다는 점도 확인하자. 논문은 비교를 단순하게 하려고 **하나의 행동 chunk만 생성하는 설정**으로 모든 변형을 구현했고 바깥의 자기회귀 루프는 생략했다고 적는다(1절). 그래서 이 그림의 (B)는 LingBot-VA의 "chunk를 이어 가는 구조"가 아니라 그 한 chunk 부분이다.

### 5.6 구조 2의 반복형: 인과적 영상-행동(action) 교차 모델, LingBot-VA (p21-p23)

슬라이드 p21-p23은 "Causal World Modeling for Robot Control"(LingBot-VA, Li et al. 2026, arXiv 2601.21998)의 그림을 쓴다. 여기서는 구조 2를 **한 chunk가 아니라 시간에 따라 계속 이어 가는** 모습을 보여 준다.

![p21 LingBot-VA: 초기 관측에서 미래 영상을 먼저 생성](figures/11_p21.png)

(슬라이드 이미지) 슬라이드의 "Case2. Initial observation을 받아서 future observation (video)를 먼저 생성". 그림의 구성 요소: 맨 아래 왼쪽 `Task Prompt` "Unpack delivery"(글 지시) → `Language Model`(파란 상자). 가운데 `Video Model`(베이지)과 `Action Model`(초록)이 번갈아 가로로 이어진다. 아래는 입력(`Initial Observation: O₁`, `Observation: [O₂, O₃, O₄]`, `Action: [A₂, A₃, A₄]`, `Observation: [O₅, O₆, O₇]`), 위는 출력(`Generated Video: [Ô₂, Ô₃, Ô₄]`, `Action: [Â₂, Â₃, Â₄]`, `Generated Video: [Ô₅, Ô₆, Ô₇]`, `Action: [Â₅, Â₆, Â₇]`)이다. 이 쪽의 빨간 상자는 **초기 관측(observation) $O_1$에서 시작해 미래 영상 $[\hat O_2,\hat O_3,\hat O_4]$이 먼저 생성되는** 부분이다.

이 그림은 처음 보면 복잡하지만 **왼쪽에서 오른쪽으로 시간이 흐르는 한 줄**이다. 입력(아래 화살표)은 시간순으로 `Initial Observation: O1`, `Observation: [O2, O3, O4]`, `Action: [A2, A3, A4]`, `Observation: [O5, O6, O7]`이고, 출력(위 화살표)은 `Generated Video: [Ô2, Ô3, Ô4]`, `Action: [Â2, Â3, Â4]`, `Generated Video: [Ô5, Ô6, Ô7]`, `Action: [Â5, Â6, Â7]`이다. 표기는 $O$가 **실제 카메라 관측(observation)**, $\hat O$가 **모델이 만든 영상**, $A$가 **실행한 행동(action)**, $\hat A$가 **모델이 예측한 행동**이다(모자 `^`가 "예측"이다). 큰 둥근 상자 안은 `Language Model`(파란색)과 `Video Model`(베이지)과 `Action Model`(초록)이 번갈아 가로로 이어진 한 줄의 transformer를 나타낸다. 점선 타원은 입력 토큰 위치와 출력 토큰 위치를 잇는다.

이 쪽이 강조하는 **첫 단계**는 빨간 점선이 가리키는 부분이다. 맨 아래의 `Initial Observation: O1` 한 장이 `Video Model`로 들어가 위의 `Generated Video: [Ô2, Ô3, Ô4]`가 나온다. 글 지시 `"Unpack delivery"`(택배 상자를 풀어라)는 `Language Model` 상자를 거쳐 모든 단계에 조건으로 전해진다. 식으로 쓰면 논문 식 (8)이다.

$$z_{t+1:t+K}\ \sim\ p_\theta\big(\,\cdot\mid z_{\le t},\ a_{<t}\big)$$

기호: $z_t$는 시각 $t$ 관측(observation)의 VAE 잠재 토큰, $K$는 한 번에 만드는 미래 프레임 수, $a_{<t}$는 지금까지 실행한 행동(action)의 이력이다. 즉 "지금까지의 장면과 행동 이력을 보고 다음 $K$프레임을 만든다"는 월드 모델이다. 슬라이드 그림은 $K=3$(Ô2-Ô4)으로 그렸고 논문의 배포 설정은 $K=4$다(4.2절). 이 그림에서 영상 프레임마다 행동이 하나씩인 것은 단순화이고 실제는 영상 프레임 하나당 행동이 4개 끼어 있다(5.6.2절 표).

**왜 "자기회귀"라고 부르나.** 글을 한 단어씩 쓸 때 다음 단어가 앞 단어들에 의존하듯, 이 모델은 영상과 행동(action)을 **한 덩어리(chunk)씩 시간순으로** 만들고 다음 chunk가 앞의 모든 chunk에 의존한다. 비유하면 연재 만화에서 다음 화가 앞 화를 이어받아 그려지는 것과 같다. 이 방식에서 앞 화(과거 K/V)는 KV cache에 저장해 두고 새 화만 새로 계산한다.

**왜 영상을 먼저 만드나.** 논문의 두 단계 분해(식 6)는 (1) 시각 동역학 예측 $o_{t+1}\sim p_\theta(\cdot\mid o_{\le t})$, (2) 역동역학 $a_t\sim g_\psi(\cdot\mid o_t,o_{t+1})$이다. 이렇게 하면 (1)은 막대한 영상 데이터로 물리 prior를 학습하고 (2)는 로봇 시연으로만 학습하면 된다는 것이 논문의 논리다(3.1절).

![p21 crop LingBot-VA 그림](figures/11_p21_crop_a.png)

(슬라이드 이미지 확대) 위쪽 타원 점선은 각 상자에서 출력이 위로 나가는 위치다. 시간순으로 **영상 → 행동(action) → 영상 → 행동**이 교차한다.

이 확대 그림에서 확인할 요소를 정리한다. 빨간 점선 상자가 둘이다. 아래쪽은 `Initial Observation: O1`(로봇 두 팔과 종이 상자가 보이는 한 장의 이미지), 위쪽은 `Generated Video: [Ô2, Ô3, Ô4]`(같은 장면의 세 프레임: 팔이 상자에 다가가는 모습)다. 두 상자를 잇는 빨간 화살표는 `Video Model` 위로 올라가며, 이는 **한 장의 현재 장면에서 세 장의 미래 장면이 나온다**는 뜻이다. 이어지는 `Action Model`(초록)에서 그 영상을 보고 `Action: [Â2, Â3, Â4]` = (1.7, 1.25, -3.1)이라는 **행동(action) 값 세 개**가 나온다(그림의 숫자는 예시). 이 숫자가 아래의 `Action: [A2, A3, A4]` 입력 칸에서 똑같이 (1.7, 1.25, -3.1)로 반복되는 것이 다음 쪽(p23)에서 강조된다. 맨 오른쪽의 두 번째 `Video Model`과 `Action Model`은 같은 일의 **다음 반복**이다. 이 그림에서 얻을 핵심 직관은 **모델이 한 번 호출되어 끝나는 것이 아니라, 같은 두 단계가 시간 축을 따라 계속 이어진다**는 것이다.

![p22 생성한 미래 관측을 조건으로 행동을 예측 (역동역학)](figures/11_p22.png)

(슬라이드 이미지) 같은 그림에 빨간 점선이 **생성된 영상 $[\hat O_2,\hat O_3,\hat O_4]$와 관측(observation) $[O_2,O_3,O_4]$를 입력(위/아래)으로 삼아 행동(action) $[\hat A_2,\hat A_3,\hat A_4]$를 예측**하는 부분을 강조한다. 라벨: "Case2. 생성한 future observation을 condition으로 삼아 → 이 observation이 만들어지게 필요한 action을 예측 (Inverse dynamics)".

#### 역동역학(inverse dynamics)을 단계별로 풀어 읽기

p22는 p21의 **다음 단계**다. 빨간 점선이 두 곳이다. 위의 `Generated Video: [Ô2, Ô3, Ô4]`와 아래의 `Observation: [O2, O3, O4]` 입력 칸, 그리고 위쪽 `Action: [Â2, Â3, Â4]`. 대각선 빨간 화살표는 **방금 만든 미래 영상이 `Action Model`이 읽는 관측(observation) 칸을 채운다**는 뜻이고, 그 칸에서 위로 향한 빨간 화살표는 거기서 **행동(action)이 나온다**는 뜻이다. 슬라이드 문장은 "생성한 future observation을 condition으로 삼아 -> 이 observation이 만들어지게 필요한 action을 예측 (Inverse dynamics)"이다.

**역동역학이 무엇인가.** 정방향 동역학은 (장면, 행동(action)) -> 다음 장면이다. **역**동역학은 반대로 (지금 장면, 다음 장면) -> **그 변화를 일으킨 행동**이다. 아주 작은 토이(일): 한 관절만 있는 팔이 있고 지금 각도가 0.30 rad, 다음 프레임에서 0.45 rad로 보인다고 하자. 행동이 "다음 목표 각도"라면 답은 0.45이고, "각도 변화량"이라면 +0.15다. 어느 쪽이든 두 장면 사이의 차이에서 행동이 거의 결정된다. 이것이 IDM이 쉬운 이유다. 장면의 변화가 이미 정해져 있으면 행동은 그 변화를 되짚는 문제가 된다. 반대로 "장면이 어떻게 변할지"를 먼저 정하는 것이 월드 모델이 하는 어려운 일이고, 이 어려운 일은 영상 데이터로 미리 배울 수 있다.

**식으로.** 논문 식 (9)는 다음이다.

$$a_{t:t+K-1}\ \sim\ g_\psi\big(\,\cdot\mid \hat z_{t+1:t+K},\ z_{\le t},\ a_{<t}\big)$$

기호: $\hat z_{t+1:t+K}$는 방금 모델이 만든 미래 프레임 잠재(그림의 $\hat O_2..\hat O_4$), $z_{\le t}$는 지금까지의 **실제** 관측(observation) 이력, $a_{<t}$는 지금까지의 행동(action) 이력이다. 논문은 현재와 다음 프레임 $(z_t,z_{t+1})$만 주는 것은 부족하다고 설명한다. 행동 이력이 "로봇의 몸이 지금 어떤 배치인가"를 알려 주고, 관측 이력이 "물체를 이미 잡았는가" 같은 맥락을 주기 때문이다(3.2절). 그림 아래쪽의 입력 `Observation: [O2, O3, O4]`가 바로 이런 실제 이력이다.

**그림의 숫자의 뜻.** `Action: [Â2, Â3, Â4]` 안의 (1.7, 1.25, -3.1)은 **예시용 행동(action) 값**이다(어떤 단위인지는 그림이 밝히지 않는다). 세 개의 숫자가 세 프레임에 대응하는 것처럼 그려져 있지만 실제 모델에서는 프레임 하나당 행동 벡터 여러 개(논문에서 4개)가 나오고 각 벡터가 로봇 관절 수만큼의 숫자를 갖는다. 그림은 이를 크게 단순화했다.

**이 단계가 하는 일과 위험.** 이 단계가 하는 일은 (1) 상상한 영상을 **실행 가능한 행동(action)으로 번역**하는 것이다. 영상은 "무엇이 되어야 하는가"이고 행동은 "어떻게 만들 것인가"다. 위험은 (2) 상상이 틀리면 번역도 틀린다는 점이다. 예를 들어 미래 영상이 팔이 닿을 수 없는 위치를 보여 주면 IDM은 닿을 수 없는 행동을 내놓을 수 있다. 이 때문에 LingBot-VA는 상상한 영상을 계속 이어 쓰지 않고 **실제 관측(observation)이 오면 KV cache에 실제 값을 넣는다**(5.6.2절의 closed loop). 또 학습(training) 때 영상 이력에 노이즈를 섞어(Noisy History Augmentation) IDM이 덜 깨끗한 영상에서도 행동을 내도록 훈련한다. 그림의 둘로 나뉜 상자(`Video Model`, `Action Model`)가 다른 폭을 가지는 이유(영상 stream 폭 3072, 행동 stream 폭 768)도 "행동 분포가 영상보다 단순하다"는 논문의 판단에서 온다(3.3절).

![p23 생성한 행동이 다시 condition이 되어 다음 장면을 먼저 상상한다](figures/11_p23.png)

(슬라이드 이미지) 빨간 점선이 **방금 낸 행동(action) $A_2,A_3,A_4$가 다시 입력(아래 `Action: [A₂, A₃, A₄]`)으로 들어가 다음 영상 $[\hat O_5,\hat O_6,\hat O_7]$을 만드는** 화살표를 가리킨다. 라벨: "Case2. 생성한 action이 다시 condition이 되서 다음 장면을 먼저 상상한다." 즉 "영상 → 행동 → 영상 → 행동 …"의 **자기회귀(autoregressive) 순환**이다.

![lingbot_fig2 LingBot-VA 프레임워크 개요 (논문 Fig. 2)](figures/11_paper_lingbot_fig2.png)

(논문: LingBot-VA, Fig. 2) 슬라이드 그림의 원본이다. 캡션: "autoregressive diffusion for unified video-action world modeling. 영상 stream(Wan2.2-5B 초기화)이 먼저 flow matching으로 미래 영상 잠재를 예측하고, 이어 행동(action) stream이 inverse dynamics로 행동을 디코딩한다."

논문 캡션이 알려 주는 읽는 법: 이 모델은 영상 토큰과 행동(action) 토큰을 **하나의 시퀀스에 끼워 넣은** "듀얼 스트림 Mixture-of-Transformers(MoT)"이다. 각 자기회귀 단계에서 **영상 stream이 먼저** 미래 잠재 영상을 flow matching으로 예측하고, **이어서 행동 stream이** 예측된 시각적 변화에 조건을 걸어 행동을 역동역학으로 디코딩한다. 이것은 앞서 본 식 (8)과 식 (9)의 순서와 같다. 슬라이드가 그림 하나를 p21, p22, p23의 세 쪽으로 나눠 **빨간 상자로 순서를 보여 준** 것이 이 캡션의 "영상 먼저, 그다음 행동"이다. 논문의 Fig. 1은 같은 순환을 한 줄로 요약한다: `Image Observation -> Future Imagination -> Inverse Dynamics -> Robot Execution -> (새 관측) -> ...`. 즉 "관측(observation), 상상, 행동 역산, 실행"의 닫힌 루프다.

#### 5.6.1 두 stream인가 세 stream인가 (불확실성 해소)

슬라이드 그림에는 `Language Model`, `Video Model`, `Action Model` 세 상자가 있다. 논문 본문을 확인한 결과 **생성 모델 stream은 영상과 행동(action)의 두 개**(dual-stream MoT)이고, 지시 글은 **고정된(frozen) T5 텍스트 인코더(text encoder)로 임베딩해 cross-attention으로 주입**한다(4.2절: "Task instructions are encoded using a frozen T5 text encoder and injected via cross-attention"). 그림의 파란 `Language Model` 상자는 이 T5 인코더를 그린 것이다. 따라서 슬라이드의 세 상자 = (글 조건 인코더) + (영상 stream) + (행동 stream)이고, "세 stream의 MoT"가 아니다(논문 Fig. 2의 상자 이름은 그대로 `Language Model`이지만 생성 stream은 두 개).

#### 5.6.2 블록별 구조 (논문 3.3절, 4.2절)

![lingbot_blocks LingBot-VA 블록과 시퀀스 구조](figures/11_diag_lingbot_blocks.png)

도식을 위에서 아래로 읽는다. 맨 위 줄은 **시퀀스**다. 파란 칸 $z_0,z_1,z_2$는 영상 프레임 토큰이고 빨간 칸 $a_{01}..a_{04}$, $a_{11}..a_{14}$는 행동(action) 토큰이다. 영상 프레임 하나 뒤에 행동 4개가 붙는 모양이 반복되고(영상 12.5 Hz, 행동 50 Hz, 비는 $\tau=4$), 시간순으로 나열된다. 가운데 줄에서 두 큰 상자가 **두 stream**이다. 왼쪽 `Video stream`은 Wan2.2-5B로 초기화되고 폭 3072, 30층, 프레임당 192 공간 토큰을 처리하며, 오른쪽 `Action stream`은 폭 768로 4배 작고 영상 가중치(weights)를 보간해 초기화한다. 맨 오른쪽의 `공동 attention`은 두 stream이 **attention에서만 만난다**는 표시다(기초 7의 pi0와 같은 철학). 세 번째 줄은 부품이다: 글 지시를 넣는 frozen T5 cross-attention, 과거 토큰을 저장하는 KV cache, 추론(inference) 설정(영상 3 step, 행동 10 step, $K=4$). 맨 아래 상자는 학습(training) 방식(teacher forcing과 Noisy History Augmentation)과 비동기 실행(FDM으로 낡은 예측 보정)이다. 한 가지 눈여겨볼 점은 **영상 stream과 행동 stream의 폭이 다르면서도 한 시퀀스에서 만난다**는 것이고, 행동 토큰을 영상 폭으로 선형 투영해 합치는 장치가 이를 가능하게 한다(5.6.2절 표).

(일: 직접 그린 도식, 수치는 논문) 

| 블록 | 모양/값 | 하는 일 |
|---|---|---|
| 영상 인코딩 | 인과적 영상 VAE: 시간 x 가로 x 세로 = 4x16x16 압축 + patchify 2. 3개 시점을 가로로 이어 붙여 프레임당 **N = 192** 공간 토큰 | 영상을 잠재 토큰으로. 인과적이라 이전 프레임을 조건으로 인코딩 |
| 행동(action) 인코딩 | 행동 벡터 → 1층 MLP(은닉 256) → 영상 토큰 폭 $D$의 토큰 | 행동을 영상 토큰과 같은 공간으로 |
| 영상 stream | 폭 $d_v=3072$, 30층, Wan2.2-5B로 초기화 | 미래 잠재 예측(flow matching) |
| 행동(action) stream | 같은 깊이, 폭 $d_a=768$(4배 작음), 영상 가중치(weights)를 보간해 초기화하고 $\alpha=\sqrt{d_v/d_a}$로 크기 보정. 약 350M 추가, **전체 5.3B** | 행동 예측(inverse dynamics) |
| MoT 공동 attention | 각 stream이 자기 QKV를 만들고 행동(action) 토큰을 영상 폭으로 선형 투영해 합쳐 attention을 한 번 계산 후 다시 원래 폭으로 | 두 modality가 서로를 읽되 가중치(weights)는 분리(기초 7과 같은 아이디어) |
| 글 조건 | frozen T5 → cross-attention | 지시 반영 |
| 시퀀스 | $[z_t,\ a_{t,1},\dots,a_{t,\tau},\ z_{t+1},\dots]$, $\tau=4$ | 영상 한 프레임당 행동(action) 4개를 시간순으로 끼워 넣음. 영상은 50 Hz를 12.5 Hz로 줄이고 행동은 50 Hz 유지 |
| 청크 크기 | 학습(training) 시 $K\in[1,4]$ 무작위, 배포 시 $K=4$ | $K$개 영상 프레임 ↔ $\tau K=16$개 행동(action) |

**attention mask.** 시퀀스 전체에 **causal mask**(각 토큰은 자기보다 앞 토큰만)를 쓴다(teacher forcing). 단 같은 chunk 안의 토큰은 병렬 생성을 위해 양방향으로 본다.

![lingbot_fig3 LingBot-VA의 teacher forcing attention mask (논문 Fig. 3)](figures/11_paper_lingbot_fig3.png)

(논문: LingBot-VA, Fig. 3) 행이 query, 열이 key. 노랑은 영상($z$), 초록은 행동($a$) 토큰이고 색칠된 칸이 attention이 허용된 곳이다. 위 7x7은 정답(clean) 토큰 시퀀스에서의 causal 구조(시간이 앞선 영상과 행동(action)을 볼 수 있음), 아래 오른쪽 블록은 노이즈 낀 토큰($z^{(s)},a^{(s)}$)이 자기 chunk 안의 같은 종류와 앞선 clean 토큰을 보는 구조다. 이 한 번의 mask로 모든 시점을 **한 번의 forward**에서 학습할 수 있다.

**설계의 의미: 인과성과 closed loop.**
1. **지속적인 기억**: KV cache에 모든 과거 영상/행동(action)을 저장해 긴 과제(긴 horizon)에서 이전 단계를 기억한다. 논문은 chunk 단위로 따로 생성하는 방식(UVA, UWM 등)이 이 기억이 약하다고 비판한다.
2. **인과적 일관성**: 미래 토큰이 과거 예측에 영향을 주지 않는다. 물리 세계의 인과와 맞는다.
3. **closed loop**: 한 chunk를 실행한 뒤 **진짜 관측(observation)**을 받아 KV cache에 넣고 다음 chunk를 만든다. 상상한 영상 위에 계속 쌓지 않는다(drift 방지).

**학습(training) 손실(loss).** $L=L_{dyn}+\lambda L_{inv}$. $L_{dyn}$은 노이즈 낀 다음 영상 잠재 $z_{t+1}^{(s)}$의 속도 $\dot z_{t+1}^{(s)}=z_{t+1}-\epsilon$을 맞히는 flow matching 손실이고(조건: 이력 $\tilde z_{\le t}$, 행동(action) 이력 $a_{<t}$, 글 $c$), $L_{inv}$는 행동 $a_t$의 속도를 맞히는 손실이다(조건: 현재/다음 영상). 시간 규약은 pi0와 같다: $s=0$ 노이즈, $s=1$ 데이터(논문 식 11, 12).

**Noisy History Augmentation.** 영상 토큰 생성이 추론(inference)의 병목이다. 학습(training) 때 영상 이력을 확률 $p=0.5$로 노이즈와 섞어($s_{aug}\in[0.5,1]$) 행동(action) 디코더가 **덜 깨끗한 영상**에서도 행동을 뽑도록 훈련한다. 그러면 추론 때 영상을 $s=1$까지 끝까지 denoise하지 않고 중간(s=0.5-0.6)에서 멈춰도 된다. 논문 자체에서 이 값이 알고리즘 1(적분 상한 $s=0.5$)과 4.2절 구현 설명(영상 Euler 3 step, "integrating to $s=0.6$")에서 다르게 적혀 있다(논문 내부 표기 불일치; 어느 쪽이 실제 설정인지 확인 불가). 행동은 Euler 10 step, 영상 CFG 5.0, 행동 CFG 1.0이다.

![lingbot_fig4 비동기 추론 파이프라인 (논문 Fig. 4)](figures/11_paper_lingbot_fig4.png)

(논문: LingBot-VA, Fig. 4) A는 동기(sync) 방식: 모델 계산이 끝날 때까지 로봇이 멈춘다(Idle). B는 비동기(async) 방식: 현재 chunk를 실행하는 동안 다음 chunk를 계산한다. B-1(naive): 아직 실행 중인 chunk의 "낡은 예측 영상"을 이어 쓰면 실제 관측(observation)을 무시하고 상상을 이어 가 **open-loop 열화와 궤적 drift**가 생긴다. B-2: **정방향 동역학 모델(FDM)로 낡은 예측을 최신 실제 관측으로 보정**한다(FDM-grounded async). 논문 표 3의 RoboTwin Easy 점수: 기준 설정(LingBot-VA) 92.9, FDM-grounded async 90.4, naive async 74.3. 기준 설정이 동기 방식인지는 표에 명시되어 있지 않고 본문은 "두 방식의 성공률(success rate)이 비슷하다"고만 쓴다(확인 불가). 기준과 FDM async의 차이는 2.5점이고, FDM 보정이 없는 naive async는 기준보다 18점 넘게 낮다(일).

**실험(논문).** RoboTwin 2.0(50개 과제)에서 Easy 92.9%, Hard 91.6%(표 1에는 92.93, 91.55로 적혀 있고 Fast-WAM 논문은 92.90, 91.50으로 인용해 표기가 조금씩 다르다), LIBERO 평균 98.5%(Long 98.5%). 학습(training) 데이터는 로봇 조작 영상 약 **16K 시간**(공개 데이터 + 자체 데이터). 사전학습(pretraining) 비교: Wan2.2에서 바로 fine-tuning하면 RoboTwin Easy 80.6%, 로봇 사전학습을 거치면 92.9%다. **즉 LingBot-VA는 대규모 로봇 사전학습(embodied pretraining)이 성능에 크게 기여한 모델이다.** 이 점이 6절 Fast-WAM의 "사전학습 없이도" 주장과 직접 비교되는 지점이다.

**설계의 의미 정리**: LingBot-VA는 WAM 중에서 **영상 생성을 추론(inference)에 가장 깊게 쓰는** 모델이다(매 chunk에서 미래 영상을 부분적으로 상상한다). 대신 느려서 KV cache, 부분 denoising, 비동기 실행이라는 세 가지 가속이 필수다. 글은 frozen T5의 cross-attention으로만 들어가고 언어 이해를 담당하는 모델은 따로 없다. 영상 사전학습(Wan2.2)과 로봇 사전학습(pretraining)이 몸통이다.

### 5.7 핵심 결론: 이득은 학습(training) 때, 추론(inference) 때가 아니다 (p24-p25)

![p24 WAM은 co-training 중 video를 생성할 수 있는 능력까지만 있어도 충분하다](figures/11_p24.png)

(슬라이드 이미지) 슬라이드 제목의 빨간 글씨가 이제 **Fast WAM**으로 바뀌었고 부제는 `WAM (World Action Model) - Co-training & Action only inference`다. 질문은 p17과 같지만 이번에는 세 가지 답이 위 두 줄(진한 글씨)과 세 번째 줄(연한 글씨, 아직 안 보이게 애니메이션 처리)로 나온다.

- "⇒ WAM은 co-training 중에 video를 **'생성할 수 있는 능력까지만'** 있어도 충분하다."
- "⇒ Inference 때 explicit하게 미래 observation을 그리지 않아도 충분히 좋다."
- (연한 글씨) "→ **WAM의 이득은 inference 때(실제로 미래를 생성할 때) 오는 것보다, 학습할 때 대부분 온다.**"

#### 이 한 쪽의 주장을 해체해 읽기

p24는 이 장의 **전환점**이다. 앞의 p19-p23이 "WAM은 이렇게 생겼다"였다면 이 쪽은 "그런데 그중 무엇이 정말 중요한가"에 대한 답이다. 슬라이드의 구조를 풀어 쓰면 다음과 같다.

| 슬라이드의 문장 | 풀어 쓴 뜻 | 대응하는 가설 |
|---|---|---|
| WAM은 co-training 중에 video를 "생성할 수 있는 능력까지만" 있어도 충분하다 | 학습(training) 중에 영상을 맞히는 훈련을 해 두기만 하면 된다 | H1 (학습 때) |
| Inference 때 explicit하게 미래 observation을 그리지 않아도 충분히 좋다 | 추론(inference) 때는 영상을 실제로 그리는 단계를 빼도 성능이 유지된다 | H2가 필수가 아님 |
| WAM의 이득은 inference 때보다 학습할 때 대부분 온다 (연한 글씨) | 위 두 줄의 요약. 이득의 원천은 학습(training) 목표다 | H1 > H2 |

**오른쪽 아래의 "생성한다 -> 1. 학습하고 2. 생성한다"는 무슨 뜻인가.** 이 한국어 동사 "생성한다"를 두 시점으로 쪼갠 메모다. 모델이 영상을 "생성한다"는 말에는 (1) **학습하면서 생성하는 훈련을 한다**와 (2) **추론하면서 실제로 생성한다**가 섞여 있고, 슬라이드는 이 둘을 분리하라고 말한다(다음 쪽 p25에서 둘 사이에 부등호가 붙는다). p17-p23의 구조들은 두 가지를 한꺼번에 하는 모델이었고 그래서 이득의 원인을 구분하지 못했다. 이 쪽의 새 질문이 그 구분이다.

**이 주장을 뒷받침하는 증거(미리보기).** 논문 Fast-WAM은 같은 틀 안에서 (a) 추론(inference) 때 영상을 만드는 변형(Joint, IDM)과 만들지 않는 Fast-WAM을 비교하고, (b) 영상 학습(training) 목표만 뺀 변형("w.o. video co-train")을 비교한다. LIBERO에서 평균 성공률(success rate)은 Fast-WAM 97.6, Joint 98.5, IDM 98.0, w.o. video co-train 93.5이고, RoboTwin에서는 91.8, 90.6, 91.3, 83.8이다(논문 표 1-2, 6.7절에서 자세히). 즉 추론 때 영상을 만드는지 여부는 1점 안팎이고, 학습 때 영상을 맞히는지 여부는 4-8점이다. 이 비교의 비율이 "이득은 학습 때 온다"는 슬라이드 결론의 근거다.

**꼭 짚어야 할 주의.** (1) 비교한 "w.o. video co-train"은 **같은 구조에서 영상 손실(loss)만 뺀 것**이다. 모든 변형이 같은 Wan2.2-5B 백본(영상 모델 사전학습(pretraining) 초기화 포함)으로 구현되었으므로, 결과는 "비디오 모델 사전학습의 효과"가 아니라 "추가 학습(training) 목표의 효과"를 비교한 것이다(논문 3.3절). (2) 이 결론은 **한 논문의 두 벤치마크와 하나의 실세계 과제**에서 나온 것이어서 모든 로봇과 모든 과제에 성립한다고 읽으면 안 된다. (3) 추론(inference) 때 영상을 그리지 않아도 된다는 것은 "그려서 얻는 이득이 없다"가 아니라 "이 설정에서는 측정 가능한 이득이 작았다"는 뜻이다. LIBERO는 천장 효과로 1점 이내의 차이를 가릴 힘이 약하다(6.7절).

**왜 학습(training) 목표가 표현을 좋게 하는가(직관, 추정).** 영상을 맞히려면 모델은 장면 안에서 "무엇이 어떻게 움직이는가"를 내부 표현에 담아야 한다. 이 표현은 행동(action) 예측에도 쓸모가 있다. 비슷하게 이미지 분류 모델을 학습할 때 보조 과제를 더하면 표현이 좋아지는 현상이 있다. 다만 논문도 이 메커니즘을 직접 분리해 검증한 실험은 제시하지 않는다(6.8절, 확인 불가).

**이 쪽에서 던지는 새 질문.** "그렇다면 학습(training) 때만 영상을 쓰고 추론(inference) 때는 영상을 아예 만들지 않는 구조를 쓰면 어떨까?" 이 질문이 p26-p34의 Fast-WAM이다.

![p25 같은 문장, "생성한다 → 1. 학습하고 > 2. 생성한다"로 강조](figures/11_p25.png)

(슬라이드 이미지) p25는 p24와 같은 문장이 모두 진하게 나오고, 아래 오른쪽 문장 "생성한다 → 1. 학습하고 > 2. 생성한다"에서 `1. 학습하고`가 `2. 생성한다`보다 크다는 부등호 표시(`>`)가 나온다. 이 쪽에서 **새로 강조된 부분**은 바로 이 부등호다: **학습(training) 때 영상을 생성하는 훈련을 하는 것이 추론(inference) 때 영상을 생성하는 것보다 더 중요하다**는 슬라이드의 한 줄 요약이다.

교수는 이 주장을 "이 WAM이 좋은 것은 알겠는데, 추론(inference) 때 미래 observation을 꼭 명시적으로 그려야 하느냐, 아니면 학습할 때 비디오를 생성할 수 있게 했으니 그걸로 충분하냐"라는 질문으로 소개하고 Fast-WAM이 그 후자를 주장한다고 예고했다(🎓 강의 메모).

이 주장의 직관(필자 설명, 추정): 영상을 함께 맞히도록 학습하면 모델의 내부 표현이 **"행동(action)이 장면을 어떻게 바꾸는가"**를 담게 된다. 한 번 그 표현이 만들어지면, 추론(inference) 때는 그 표현을 읽어 바로 행동을 내도 되고 영상을 실제로 그릴 필요는 없다. 이것은 **보조 손실(auxiliary loss)이 표현을 좋게 만드는** 흔한 현상과 같은 모양이다.

### 5.8 세 가지 WAM 모양 비교와 train-test 불일치

| | (A) Joint | (B) IDM / video-then-action | LingBot-VA (B의 인과적 반복) | (C) Fast-WAM |
|---|---|---|---|---|
| 추론(inference) 때 영상 생성 | 예 (행동(action)과 함께) | 예 (먼저, 완전히) | 예 (부분 denoise, chunk마다) | **아니오** |
| 행동(action)이 보는 영상 | 생성 중인 영상 | 완성된 미래 영상 | 부분 denoise된 미래 + 진짜 과거 | **현재 프레임 $f_0$만** |
| 추론(inference) 비용 | 큼 (580 ms) | 가장 큼 (810 ms) | 큼 (KV cache, 비동기로 숨김) | 작음 (190 ms) |
| 학습(training)-추론(inference) 일치 | 일치 | 학습 때 정답 영상 vs 추론 때 생성 영상이 다를 수 있음 | teacher forcing + noisy history로 완화 | $f_{1..h}$를 학습 때도 행동(action)이 못 보게 하여 일치 |
| 주된 위험 | 느림 | 느림 + 틀린 미래에 끌려감 | 구조 복잡, 느림 | 미래 foresight 없음 |

(논문 + 필자 정리; 지연은 Fast-WAM 논문 Fig. 4, RTX 5090D V2) **train-test 불일치**는 (B)의 숨은 문제다. 학습(training) 때 IDM은 데이터의 **진짜 미래 영상**을 조건으로 삼았는데 추론(inference) 때는 **모델이 생성한 미래 영상**(오류 포함)을 조건으로 쓴다. Fast-WAM 논문이 IDM 변형에서 정답 영상 토큰에 노이즈 증강을 확률 0.5로 주는 것도(4.1절) 이 간극을 줄이려는 것이다.

### 5.9 영상/월드 모델 사전학습(pretraining)이 더해 주는 것 (Week 7-9 연결, 간단히)

VLM의 사전학습(pretraining)은 **정지 이미지와 글**을 본다. 반면 비디오 모델의 사전학습은 **움직임, 연속성, 접촉, 장면의 변화**를 본다. WAM이 비디오 백본(Wan2.2)에서 출발하는 이유는 로봇 조작이 본질적으로 "물체가 시간에 따라 어떻게 변하는가"의 문제이기 때문이다(필자 설명, 추정). 슬라이드가 지적하는 한계는 p35에서 다시 나온다(비디오 모델은 무겁고 생성 오류가 있다).

🎓 강의 메모: 교수는 오디오-비디오(Week 10) 이야기는 여기서 하지 않았고 월드 모델(Week 7-9)과의 연결만 짚었다. 이 장도 같다.

### 스스로 점검 (5절)

1. **Q.** WAM이 VLA와 다른 점은? **A.** 행동뿐 아니라 미래 관측(영상)도 생성하거나 그 목적으로 학습한다.
2. **Q.** (A) Joint와 (B) IDM의 추론(inference) 순서는? **A.** (A)는 영상과 행동(action)을 동시에 denoise, (B)는 영상을 먼저 완성한 뒤 그것을 조건으로 행동을 denoise.
3. **Q.** IDM이란? **A.** 두 장면(현재와 목표) 사이를 잇는 행동(action)을 역산하는 모델.
4. **Q.** LingBot-VA에서 생성 stream과 글 조건의 구조는? **A.** 영상, 행동(action) 두 stream(MoT)이고 글은 frozen T5의 cross-attention. (슬라이드의 세 상자 = T5 + 두 stream)
5. **Q.** noisy history augmentation의 목적은? **A.** 영상을 끝까지 denoise하지 않고도 행동(action)이 나오게 해 추론(inference) 비용을 줄이려고.
6. **Q.** p24-p25의 핵심 주장은? **A.** WAM의 이득은 추론(inference) 때 미래를 그리는 데서보다 학습(training) 때 영상을 함께 학습하는 데서 대부분 온다(슬라이드 주장; 6절에서 근거를 본다).

---
