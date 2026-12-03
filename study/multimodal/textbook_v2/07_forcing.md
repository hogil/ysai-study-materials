# 07. Forcing: Teacher Forcing, Diffusion Forcing, Self Forcing (v2 확장판)

> 출처: `멀티모달및비디오 forcing.pdf` (38p) + Week8 강의 녹취 (2026-10-19, 368행).
> 표기 규약 (출처 태그)
> - **(강의)** 교수가 녹취에서 실제로 말한 내용. 위치는 `[W8 L줄번호]` (녹취에 타임스탬프 없음).
> - **(슬라이드)** 슬라이드 텍스트에 적힌 내용. **(슬라이드 이미지)** 슬라이드 그림/표에서 눈으로 읽은 값.
> - **(일)** 일반 지식 또는 필자 보충 설명 (강의에 없음). **(추정)** 근거가 약한 해석.
> - 태그가 없는 설명 문장은 위 근거를 풀어 쓴 필자의 해설이다. 슬라이드 쪽수는 `[p.N]`.
> - 이 장은 원본(`textbook/07_forcing.md`)의 모든 내용을 유지하면서, 초심자용 설명, 모델 구조 해설, 수치 예제, 자가 점검 문제를 크게 늘린 확장판이다.

---

## 0. 한눈에 보기

| 항목 | 내용 |
|---|---|
| 목표 | DiT 비디오 디퓨전 모델(통으로 생성)에 AR(autoregressive) 능력을 주입 [p.7] (슬라이드) |
| 이유 | DiT는 화질이 좋고 스트리밍이 나쁨, AR은 반대. "양쪽의 좋은 점을 다 가져오자" [p.7-8, L51] |
| 3단계 | Teacher Forcing -> Diffusion Forcing -> Self Forcing [p.2] |
| 핵심 병목 | 학습 조건 != 샘플링 조건 (train-test mismatch), Exposure bias [p.6, 15-16] |
| Self Forcing 두 축 | (1) 학습 때 자기가 생성한 출력 사용 (2) Rolling KV cache [p.17] |
| 결과 | 17 FPS + 1초 미만 latency + 좋은 화질 [p.17] (슬라이드) |
| 시험 | 슬라이드 37에는 "8주차 == 중간고사"로 적혀 있으나, 중간고사는 실시되지 않았다 (14절 참조) |

### 0.1 이 장을 읽는 순서 (지도)

```
[1] 왜?  월드 모델은 프레임을 하나씩(AR) 만들어야 한다 -> 그런데 DiT는 통으로 학습했다 (mismatch)
   |
[2] 도구  causal attention(미래를 못 보게 막는 마스크)
   |
[3] TF   정답(clean GT)을 조건으로 학습                 -> 한 번에 1프레임만 학습 (비효율)
[4] DF   정답에 프레임별 노이즈를 섞어 조건으로 학습     -> 병렬 학습 OK, 그러나 여전히 GT 기반
   |
[5] 문제  Exposure bias (학습=정답 조건, 추론=자기 출력 조건 -> 오차 누적)
   |
[6] SF   학습 때부터 "자기가 만든 것"을 조건으로 (self-rollout)
[7] KV cache  추론용 기술을 학습에도 도입 (마스크 불필요, Flash Attention)
[8] Rolling KV cache  긴 비디오에서 캐시를 고정 크기로 유지
[9] loss  프레임별 loss -> 전체 비디오 분포 매칭 (DMD)
[10] 결과  정량/정성/ablation
[11] 응용  any-conditional DiT -> 실시간 스트리밍, MotionStream
```

### 0.2 초심자를 위한 큰 그림 (일)

비디오 생성 모델에는 크게 두 부류가 있다.

1. **통 생성(DiT, 예: Wan2.1)**: 5초짜리 비디오 전체를 한 덩어리로 보고, 전체를 동시에 노이즈에서 깨끗하게 만든다. 화질이 좋지만, 다 끝나야 결과를 볼 수 있다.
2. **순차 생성(AR)**: 프레임(또는 몇 프레임 묶음)을 앞에서부터 하나씩 만든다. 라이브 방송처럼 "만들자마자 내보내는" 스트리밍이 가능하다. 사용자가 중간에 키보드 입력을 바꾸면 그다음부터 반영되는 **월드 모델**에 필요하다.

문제는 "좋은 화질의 통 생성 모델을 어떻게 순차 생성 모델로 바꾸는가"이다. 이 장의 모든 기법(TF, DF, SF)은 이 변환을 **어떤 입력을 조건으로 넣어 다시 학습시키는가**의 차이로 이해하면 된다.

| 방식 | "다음 프레임을 만들 때 모델이 학습 중 보는 과거" |
|---|---|
| Teacher Forcing | 깨끗한 정답 프레임 |
| Diffusion Forcing | 노이즈가 프레임마다 다르게 섞인 정답 프레임 |
| Self Forcing | 모델이 직접 만든 프레임 |

**스스로 점검 (0절)**

- Q1. 세 forcing 방식의 차이를 한 문장으로 말하라.
  A1. 학습할 때 "과거 프레임" 자리에 넣는 것이 각각 clean 정답 / noisy 정답 / 모델 자신의 생성물이다.
- Q2. 왜 처음부터 AR로 학습하지 않고 DiT로 먼저 학습하는가?
  A2. (강의) 처음부터 AR로 학습하면 화질이 좋지 않아서, 통 생성을 먼저 학습한 뒤 AR 능력을 주입한다 [L47-49].

---

## 1. 배경: 왜 Forcing이 필요한가

### 1.1 월드 모델 복습 [p.3-5, W8 L11-19]

![p.3 World model recap (Genie 3 소개 화면)](figures_hi/07_p03.png)

- 슬라이드 3 (슬라이드 이미지): "(recap) World model"이라는 제목 아래 Google Genie 3 소개 화면("A new frontier for world models")만 있다. 새로운 수식이나 구조는 없고, 지난 시간의 월드 모델 복습을 위한 환기용 슬라이드다.
- 월드 모델 = 사용자 입력(화살표, 시점 변화)에 따라 **미래 비디오를 계속 만들어 가는** 모델 (강의).
- 일반 비디오 생성과 다른 점: "한 번에 비디오를 한 방에 탁 만드는 게 아니고 한 프레임 한 프레임 사용자 입력에 따라서 그다음 프레임들을 만들어내는 거" [L15].
- 한 단위씩 순서대로 만드는 것 = **autoregressive (AR)**. 이미지를 한 픽셀씩 만들던 AR 이미지 생성과 같은 계열이고, 프레임 단위로 옮긴 것이 AR 비디오 생성 [p.4-5, L19].
- 어원은 설명하지 않는다고 교수가 명시: "리그레션을 여러 번 하나 보다 정도... 엄밀하지 않은 표현" [L17].

**쉬운 비유 (일)**: AR은 "이어 쓰기 소설"이다. 1장을 쓰고, 1장을 읽은 뒤 2장을 쓰고, 1-2장을 읽고 3장을 쓴다. 중간에 독자(사용자)가 "주인공을 오른쪽으로 보내 줘"라고 하면 그다음 장부터 반영할 수 있다. 통 생성은 "전체 줄거리를 한 번에 써서 출판"하는 방식이라 중간 개입이 어렵다.

### 1.2 문제: 학습 조건과 샘플링 조건이 다르다 [p.6, L20-27]

![p.6 Training condition != sampling condition](../textbook/figures/07_p06.png)

**슬라이드 6 읽기 (슬라이드 이미지)**
- 왼쪽 "DiT Video model": 위에 화살표 입력 5개(위, 위, 오른쪽, 위, 아래)가 한 줄로 있고, 그 아래 `model` 상자, 그 아래 해변 풍경 프레임 7장이 한 줄로 붙어 있다. 즉 **액션 시퀀스 전체 -> 모델 -> 비디오 전체**로, 입력과 출력이 모두 통째다.
- 오른쪽 "Autoregressive generation": 페인트 롤러로 벽을 칠하는 1인칭 영상 4컷. 사용자가 키 입력(좌하단 작은 화살표 아이콘)을 줄 때마다 롤러가 움직이며 파란 칠이 쌓인다. 각 컷은 앞 컷의 결과 위에서 이어 만들어진 프레임이다. (그림에서 읽은 것은 컷의 모습까지이고, 어떤 모델이 만든 영상인지는 슬라이드에 적혀 있지 않다.)

**내용 (강의)**
- 지금까지 배운 DiT 비디오 모델은 **통으로** 입력(액션 시퀀스 전체)을 주고 **통으로** 출력(비디오 전체)을 받는다. 학습도 추론도 그렇다 [L21-25].
- 월드 모델은 샘플링 때 "위 한 번 넣고, 결과 보고, 또 위 한 번 넣고..." 식으로 한 스텝씩 간다. 그런데 학습 데이터는 전체 액션 시퀀스에 대응하는 전체 비디오로 구성되어 있으니 둘이 다르다 [L26].
- 교수 말: "트레이닝 때 하고 인퍼런스 때 하고 [다르면] 제대로 동작할 리가 없겠죠" [L27].
- 슬라이드 제목: "Training condition != sampling condition" [p.6].
- 그래서 등장한 것이 forcing [L28].

**train-test mismatch를 시험 상황에 비유 (일)**: 학습 때는 "완성된 풀이 과정"을 보며 다음 줄을 쓰는 연습만 하다가, 시험(추론)에서는 "내가 쓴 어설픈 풀이"를 보며 다음 줄을 써야 하는 상황과 같다. 연습 환경과 시험 환경이 다르면 성능이 무너진다.

### 1.3 DiT vs AR 비교 [p.7-8, L31-45]

![p.7 Goal of forcing: DiT vs AR](figures_hi/07_p07.png)

**슬라이드 7 읽기 (슬라이드 이미지)**: 제목 "Goal of forcing", 부제 "Equip DiT video diffusion model with autoregressive (AR) generation capabilities". 표 형태로 Task / Visual fidelity / Streaming / Etc 행, DiT와 AR models 두 열. 행 사이에 크게 "Why?"라는 글씨가 얹혀 있다.

| 관점 | DiT (전체 프레임 한 번에 denoise) | AR (순차 생성) |
|---|---|---|
| Task | Denoising entire frame at once | Generate videos sequentially |
| Visual fidelity(화질) | Good | Poor |
| Streaming | Slow | Fast |
| Etc | - | Aligned with causal structure of temporal media (시간 매체의 인과 구조와 정렬) |

- 화질 차이의 이유(교수 비유): 고양이를 칠판에 그릴 때 머릿속에 전체 그림을 두고 한 번에 그리는 것(DiT)과, 순간순간 결정하며 그리는 것(AR). 아이들이 그림을 못 그리는 이유에 대해서는 "이건 제 추측입니다"라고 전제 [L34-39].
- 스트리밍 이유: 5초 비디오를 만드는 데 5초 걸린다면 DiT는 5초를 기다려야 첫 화면을 본다. AR은 "한 프레임 만들고 보내고" 라이브 스트리밍처럼 간다 [L43-45].
- **왜 처음부터 AR로 학습하지 않나**: "그렇게 하면 화질이 좋지가 않습니다. 그래서 DiT 방식 그대로 통으로 비디오를 생성하는 걸 먼저 학습시킨 다음에 걔한테 AR 능력을 주입하는 방식" [L47-49]. 이것이 forcing이 "post-training"으로 쓰이는 이유다 (6.2절).
- 슬라이드 8은 위 비교에 이어지는 슬라이드이고, 교수가 "양쪽에 좋은 점을 다 챙겨보자는 게 목표"라고 정리한다 [L51]. (필자는 슬라이드 8의 세부 텍스트를 별도로 옮기지 않았다.)

**지연(latency)과 처리량(throughput)을 헷갈리지 말 것 (일)**: 스트리밍에서 중요한 것은 (1) 첫 화면이 나오기까지 기다리는 시간(latency)과 (2) 초당 몇 프레임을 만드는가(throughput)이다. 통 생성은 둘 다 불리하다. 10절 정량표에서 수치로 확인한다.

**스스로 점검 (1절)**

- Q1. 월드 모델이 일반 비디오 생성과 다른 점은?
  A1. 비디오를 한 번에 만들지 않고, 사용자 입력에 따라 프레임을 이어서 만든다 [L15].
- Q2. DiT의 장점과 단점, AR의 장점과 단점은?
  A2. DiT는 화질 Good / 스트리밍 Slow, AR은 화질 Poor / 스트리밍 Fast, 그리고 시간의 인과 구조와 정렬되어 있다 [p.7].
- Q3. 학습이 통이고 추론이 순차이면 왜 문제인가?
  A3. 모델이 학습 때 본 입력 분포와 추론 때 받는 입력 분포가 달라져 제대로 동작하지 않는다 [L27].

---

## 2. 선수 지식: Causal attention과 RNN 같은 동작

### 2.1 AR 언어모델 [p.9, L53-68]

![p.9 Causal attention 행렬 (RNN-like 동작)](../textbook/figures/07_p09.png)

**슬라이드 9 읽기 (슬라이드 이미지)**: 문장 "Your journey starts with one step"의 attention 가중치 행렬이다. 행 = 만드는 토큰, 열 = 참조하는 토큰. 오른쪽 위 삼각형은 회색(비어 있음, 미래 토큰 masked out), 왼쪽 아래 삼각형에 숫자가 있다. 한 행의 숫자들은 합이 대략 1이다 (예: journey 행 0.55 + 0.44 = 0.99, starts 행 0.38 + 0.30 + 0.31 = 0.99, 반올림 오차). "Masked out future tokens for the 'Your' token"이라는 주석이 붙어 있다. (같은 행렬 그림이 슬라이드 19 KV caching에도 쓰인다.)

- 입력 `<start>` -> "To" 생성 -> "To"를 다음 입력으로 -> "world" 생성 ... RNN과 같은 방식 [L55].
- 트랜스포머는 self-attention이라 문장 전체 토큰이 서로 유사도를 계산한다. 그대로 두면 앞 토큰을 생성할 때 뒤쪽 토큰까지 볼 수 있어 AR 동작과 안 맞는다 [L57-61].
- 해결: **마스크**를 씌워 "과거 -> 미래 방향으로만" attend. 이것이 **causal attention** [L62-67].
- 예: "Your"를 만들 때는 Your만, "journey"는 Your+journey만, "starts"는 Your+journey+starts만 본다 (CLOVA가 "유얼/저니/스트레스"로 적은 부분, 문맥상 "Your journey starts") [L65].
- 비디오 모델에도 그대로 유효 [L68].

#### 2.1.1 mask가 무엇인지 3토큰 예제 (일, 계산 직접 확인)

토큰 3개 A, B, C의 "원래 유사도 점수"(attention logit)가 다음과 같다고 하자 (설명용 가상값).

```
          열(참조):  A    B    C
행 A (질의)         2.0  1.0  0.0
행 B                1.0  2.0  1.0
행 C                0.0  1.0  2.0
```

causal mask를 씌우면 미래 칸(오른쪽 위 삼각형)을 -무한대로 바꾼다.

```
행 A:  2.0   -inf  -inf   -> softmax = [1.00, 0.00, 0.00]
행 B:  1.0    2.0  -inf   -> softmax = [e^1, e^2]/(e^1+e^2) = [2.718, 7.389]/10.107 = [0.269, 0.731, 0.000]
행 C:  0.0    1.0   2.0   -> softmax = [1, 2.718, 7.389]/11.107 = [0.090, 0.245, 0.665]
```

- 행 A는 자기만 볼 수 있으므로 슬라이드 9의 "Your = 1.0"과 같은 모양이다. 행 B는 두 값만 합이 1이 된다 (슬라이드의 journey 행 0.55/0.44와 같은 구조). 마스크가 가린 칸은 확률 0이므로 **미래 토큰의 정보가 현재 토큰 계산에 들어오지 않는다.**
- 이 마스크 덕분에 학습 때 문장 전체를 한 번에 넣어도(병렬) 각 위치의 출력이 "그 위치까지만 본 AR 결과"와 같아진다. 비디오에서는 "토큰" 자리에 "프레임(의 토큰들)"이 들어간다.

#### 2.1.2 자주 헷갈리는 점

| 헷갈림 | 정리 |
|---|---|
| causal = "원인과 결과"? | 여기서는 "과거만 보고 미래를 못 본다"는 시간 방향 제약일 뿐이다 (일). |
| mask는 학습 가능한 파라미터? | 아니다. 고정된 삼각형 모양의 규칙이다 (일). |
| mask 때문에 학습이 순차가 되는가? | 아니다. 마스크가 있어서 오히려 **병렬 학습**이 가능하다. 추론만 순차다 (일). |

### 2.2 마스크가 왜 문제인가 (7.4절에서 중요) [L226-231]
- 마스크가 복잡할수록 계산 효율이 떨어진다. Self-attention 계산을 효율화하는 대표 기법이 **Flash Attention**인데 복잡한 마스크에서는 효율이 떨어진다 (교수: "제 기억에 아무튼"이라며 확신은 약하게 말함) [L228-231].
- TF/DF는 병렬 학습을 위해 **커스텀 마스크**(단순 삼각형이 아닌 복잡한 모양)를 써야 하고, Self Forcing은 이것을 피한다는 것이 7.4절의 장점이다 (슬라이드 21 캡션).

**스스로 점검 (2절)**

- Q1. causal attention이 하는 일은?
  A1. 현재 위치가 과거 위치만 attend 하도록 미래 칸을 마스크로 가린다 [L62-67].
- Q2. 위 3토큰 예제에서 행 B의 attention 합은 얼마이며 C 열 값은 얼마인가?
  A2. 합 1, C 열은 0 (마스크).
- Q3. 마스크가 복잡하면 왜 문제인가?
  A3. Flash Attention 같은 효율 구현을 그대로 쓰기 어려워 느려진다 (강의, 단 교수는 기억이 불확실하다고 말함) [L228-231].

---

## 3. Teacher Forcing (TF)

### 3.1 언어모델에서의 TF [p.10, L71-83]

![p.10 Teacher forcing (RNN): With / Without Teacher Forcing](../textbook/figures/07_p10.png)

**슬라이드 10 읽기 (슬라이드 이미지, INDEX 설명 기준)**: "With / Without Teacher Forcing" 두 도식. Without는 모델이 낸 토큰을 다음 입력으로 넣고, With는 정답 토큰을 다음 입력으로 넣는다.

- 문제: 학습 데이터(위키 등)에서 "To"로 시작해 다음이 "world"인 문장이 얼마나 있겠는가? 모델이 자기 생성(To -> world -> flying)을 이어가면 데이터셋에 정답이 없어 loss를 줄 수가 없다 [L71-74].
- 해결: 모델이 "world"를 냈어도 **정답 문장의 다음 단어(예: people)를 입력**으로 넣는다 [L75-80].
- 이름 유래: "티처가 정답을 가지고 있잖아요. 그 정답을 모델한테 억지로 시키는 거죠" [L81-82]. "모델이 하는 대로 가지 말고 정답 가지고 트레이닝하는 데에 밀어넣는다" [L83].

#### 3.1.1 단계별 예제 (일)

정답 문장: `To the world of people` (가상 예). 모델이 어떤 단어를 낼지 틀릴 수 있다.

| 스텝 | 입력 | 모델 출력(예측) | 정답 | Teacher Forcing의 다음 입력 | Without TF의 다음 입력 |
|---|---|---|---|---|---|
| 1 | `<start>` | To | To | To | To |
| 2 | To | **world** (틀림) | the | **the** (정답을 강제) | world (틀린 출력) |
| 3 | the (TF) / world (비TF) | of / flying | world | world | flying |

- TF에서는 스텝 2에서 모델이 틀렸어도 스텝 3의 입력은 정답 `the`이다. 그래서 스텝 3의 정답 `world`와 비교해 loss를 줄 수 있다.
- 비TF에서는 스텝 3의 입력이 `world`가 되어 "To world flying" 같은, 데이터셋에 정답이 없는 문장이 되어 버린다. 교수가 말한 "loss를 줄 수가 없다"의 의미다 [L71-74].
- 부수 효과 (일): TF를 쓰면 모든 위치의 정답을 미리 알고 있으니 한 번의 forward로 모든 위치의 loss를 계산할 수 있다 (2.1.1의 causal mask와 함께).

#### 3.1.2 이름이 헷갈리는 이유
"forcing"은 "강제로 넣는다"는 뜻이다 (강의). Teacher = 정답을 가진 쪽, Forcing = 그 정답을 모델 입력으로 밀어넣는 것. 따라서 Teacher Forcing / Diffusion Forcing / Self Forcing은 모두 **"무엇을 조건으로 밀어넣는가"** 로 이름이 붙었다 (일: 해석).

### 3.2 비디오에서의 TF [p.11, L84-98]

![p.11 Teacher forcing (비디오): Causal DiT](../textbook/figures/07_p11.png)

**슬라이드 11 블록별 읽기 (슬라이드 이미지)**

텐서 크기: 슬라이드에 표시되지 않음 (not shown). 프레임은 그림 속 이미지 한 장으로만 표현된다.

| 위치 | 블록 | 읽은 내용 | 역할 (해설) |
|---|---|---|---|
| 맨 아래 | 입력 프레임 3개 | 각 위치마다 빨간 테두리. 1번 위치: 노이즈가 낀 `x_t^1` 뒤에 clean `x^1`이 겹쳐 있음, 2번 위치: 노이즈 낀 `x_t^2` + clean `x^2`, 3번 위치: 노이즈만 낀 `x_t^3` | 빨강 = Ground truth 프레임 (슬라이드 범례). clean 프레임은 **조건**, 노이즈 프레임은 **denoise 대상** |
| 가운데 | Causal DiT | 회색 가로 상자. 입력에서 위쪽으로 화살표가 올라감 | 과거만 보도록 마스크가 걸린 디퓨전 트랜스포머. clean 과거 + 노이즈 현재를 받아 현재 프레임을 예측 |
| 위 | 출력 프레임 3개 | 초록 테두리 (슬라이드 범례: Green = Generated frames). 확률 표기 `p(x̂^1)`, `p(x̂^2 \| x^1)`, `p(x̂^3 \| x^1, x^2)` | 각 위치에서 예측한 프레임과 그것의 조건부 확률 |
| 맨 위 | 수식 | `p(x̂^1) p(x̂^2 \| x^1) p(x̂^3 \| x^1, x^2) != p(x̂^1, x̂^2, x̂^3)` (조건 자리의 `x^1, x^2`가 빨강) | 정답을 조건으로 쓴 곱은 모델이 생성한 결합확률과 **같지 않다**는 점을 빨강으로 강조 |

**데이터 흐름 (번호순)**
1. 위치 1: 이전 프레임이 없으므로 조건 없이 노이즈 `x_t^1`에서 `x̂^1` 예측 (`p(x̂^1)`).
2. 위치 2: 조건 = **정답** `x^1` (clean, 빨강). 노이즈 `x_t^2`를 denoise 해 `x̂^2` 예측.
3. 위치 3: 조건 = **정답** `x^1`, `x^2`. 노이즈 `x_t^3`를 denoise 해 `x̂^3` 예측.
4. 각 위치의 예측을 정답과 비교해 loss를 계산.

- 정의 (슬라이드): "훈련할 때 이전 프레임들 컨디션에 **clean Ground truth frames**를 넣는다" [p.11, L84].
- 색 규약: 빨강 = ground truth 프레임, 초록 = 생성된 프레임 [p.11].
- 원래 모델 동작: 1번 프레임은 순수 노이즈에서 생성 -> 그 생성 프레임을 입력으로 2번을 denoise -> 1,2번으로 3번 ...
- TF 학습: 데이터셋의 clean 1번 프레임으로 2번을 만들고, clean 1,2번으로 3번을 만든다 [L87-93].
- **결합확률 식** (교수가 슬라이드 상단 식을 읽어줌) [L98]:

```
이상적:  p(x1, x2, x3) = p(x1) * p(x2 | x1) * p(x3 | x1, x2)    (x는 모델이 생성한 프레임)
TF 학습: 조건부 자리의 x1, x2 대신 "정답 프레임"이 들어간다  ->  슬라이드는 이것을 "!=" 로 표시 (좌변 곱 != 결합확률)
```
  교수: "트레이닝에서 이 정답 프레임들을 생성된 프레임 대신 써서 이게 좀 다릅니다" [L98].

**왜 곱셈 식인가 (일)**: 확률의 연쇄법칙이다. 세 프레임이 동시에 나올 확률 `p(x1,x2,x3)`는 "1이 나올 확률 x 1이 주어졌을 때 2가 나올 확률 x 1,2가 주어졌을 때 3이 나올 확률"로 분해된다. 모델이 추론 때 실제로 계산하는 것은 오른쪽 곱 모양인데, 곱 속 조건 자리에 TF는 **진짜 정답**을, 추론은 **모델 자신의 이전 출력**을 넣는다. 그래서 학습과 추론의 수식이 다르다 ("!=").

### 3.3 TF의 샘플링과 학습 [p.14, L140-149]
- **샘플링**: 첫 프레임을 clean으로 두고, 다음 프레임의 노이즈 버전을 과거 프레임에 conditioning하며 denoise. 만들어진 프레임이 다시 다음 프레임 denoise의 조건이 된다 -> AR 샘플링 [L140-143].
- **학습**: 왼쪽은 전부 정답 clean 프레임. 미래 프레임 **하나**에만 노이즈를 먹여 그것을 denoise하도록 학습 [L143-145].
- **단점 (교수 지적)**: "트레이닝이 엄청 비효율적입니다. 한 프레임씩밖에 학습을 할 수가 없죠" [L148-149].
- 슬라이드 14 TF 열의 학습 그림도 마지막 프레임 하나에만 노이즈가 더해지는 구조다 (슬라이드 이미지, 4.3절 그림 참고).

**주의: 슬라이드 11~13의 TF 그림과 "한 프레임만 학습"의 관계 (일 + 필자 해석)**: 슬라이드 11 그림은 한 장에 3위치의 노이즈 프레임 `x_t^1, x_t^2, x_t^3`을 병렬로 그려 놓았고, 슬라이드 13은 그 노이즈 프레임들의 timestep을 "shared across all frames"(모든 프레임이 같은 t)로 표시한다. 한편 슬라이드 14의 TF 열 학습 그림과 교수의 말 [L143-149]은 "미래 한 프레임에만 노이즈"를 강조한다. 두 설명은 서로 다른 그림 수준에서 같은 점을 말한다. 즉 TF는 조건 프레임(clean GT)과 denoise 대상 프레임(공통 t의 노이즈)이 구분되고, **조건 프레임 자체에는 denoising 학습이 걸리지 않는다**. 이 차이를 DF가 없앤다 (4절). 교수가 직접 강조한 비효율의 이유는 "한 프레임씩밖에 학습을 못한다"뿐이다.

**스스로 점검 (3절)**

- Q1. 언어모델에서 TF가 필요한 이유는?
  A1. 모델이 자기가 낸 틀린 단어를 이어가면 학습 데이터에 그 문장의 정답이 없어 loss를 줄 수 없기 때문이다 [L71-74].
- Q2. TF에서 3번째 프레임을 학습할 때 조건은?
  A2. clean 정답 프레임 1, 2 [p.11].
- Q3. TF의 가장 큰 단점은?
  A3. (강의) 프레임 하나씩밖에 학습하지 못해 비효율적 [L148-149]. 그리고 5절의 exposure bias.
- Q4. 슬라이드 11 수식의 "!="은 무엇을 뜻하는가?
  A4. 정답 프레임을 조건으로 곱한 값이 모델이 생성한 프레임들의 결합확률과 같지 않다는 뜻 (학습-추론 불일치).

---

## 4. Diffusion Forcing (DF)

### 4.1 정의 [p.12-13, L99-113]

![p.12 Diffusion forcing: 프레임마다 다른 noise level의 noisy GT를 조건으로](../textbook/figures/07_p12.png)

**슬라이드 12 블록별 읽기 (슬라이드 이미지)**

텐서 크기: not shown.

| 위치 | 블록 | 읽은 내용 | 역할 (해설) |
|---|---|---|---|
| 맨 아래 | 입력 프레임 3개 | 빨간 테두리, 각각 `x_{t1}^1`, `x_{t2}^2`, `x_{t3}^3`. 프레임 2는 거의 순수 노이즈, 프레임 1, 3은 자동차 윤곽이 보임 | **모든 입력이 noisy GT**. 노이즈 세기가 프레임마다 다르다 ("varying amount of noises") |
| 가운데 | Causal DiT | 위 프레임 3개를 받음 | 한 번의 forward로 세 위치를 동시에 처리 |
| 위 | 출력 프레임 | 초록 테두리, `p(x̂^1)`, `p(x̂^2 \| x_{t1}^1)`, `p(x̂^3 \| x_{t1}^1, x_{t2}^2)` | 조건 자리에 **noisy** GT가 들어감 |
| 수식 위 | 손글씨 "아랫첨자 t들이 생김" | 교수 추가 주석 | TF 식과의 차이는 조건에 t 첨자가 붙은 것뿐 |

**데이터 흐름 (번호순)**
1. 각 프레임 i에 독립적으로 노이즈 레벨 `t_i`를 뽑아 GT 프레임에 노이즈를 섞는다 (`x_{t_i}^i`).
2. 노이즈 낀 프레임들을 한꺼번에 Causal DiT에 넣는다.
3. 위치 i의 출력은 위치 1..i-1의 **noisy** 프레임을 조건으로 사용한다 (causal mask).
4. 모든 위치에서 denoising loss를 계산한다 (병렬).

- TF에서 **clean 하나만 noisy로 바뀐** 것 [L99-100].
- 정의 (슬라이드): 훈련할 때 이전 프레임들 컨디션으로 **noisy ground truth frames**를 넣는다 (varying amount of noises) [p.12].
- 슬라이드 12에서 프레임 아래첨자 t가 생김. 교수: "이 t는 프레임의 t가 아니고 **denoising timestep의 t**" [L105].
- 식: 프레임 1에 t1만큼, 프레임 2에 t2만큼 노이즈를 씌운 noisy 버전이 조건이 된다 [L107-108].

### 4.2 TF와 DF(및 통 생성)의 핵심 차이: 타임스텝 [p.13, L114-121]

![p.13 Teacher forcing vs Diffusion forcing](../textbook/figures/07_p13.png)

**슬라이드 13 읽기 (슬라이드 이미지)**: 왼쪽 (a) Teacher Forcing Training, 오른쪽 (b) Diffusion Forcing Training. 빨간 사각형으로 입력 노이즈 프레임들을 묶고 "timesteps"라고 적었다. 왼쪽 아래 빨간 글씨 "shared across all frames", 오른쪽 아래 빨간 글씨 "sampled independently for each frame". 즉 슬라이드가 "공유 vs 독립"을 붙인 대상은 **TF(왼쪽)의 timestep 대 DF(오른쪽)의 timestep**이다. (원본 교재 4.4절은 "shared"를 Full-seq diffusion 행에 붙였는데, 슬라이드 13의 문구는 TF 그림에 붙어 있다. 전체 프레임에 같은 t를 쓰는 것은 Full-seq diffusion(슬라이드 14)에서도 사실이므로 개념은 통하지만 출처 표기는 이렇게 바로잡는다.)

| | Teacher Forcing | Diffusion Forcing |
|---|---|---|
| 조건 프레임 | clean GT | noisy GT |
| 노이즈 프레임의 timestep | **shared across all frames** (슬라이드 13) | **sampled independently for each frame** (슬라이드 13) |
| 수식 조건 자리 | `x^1`, `x^2` (clean) | `x_{t1}^1`, `x_{t2}^2` (noisy) |

- 교수 예시: 전체에 같은 노이즈를 쓰는 방식은 "1번 프레임에서 30 타임스텝을 썼으면 2번 프레임에서도 30, 3번에서도 30 이렇게 고정", 오른쪽(DF)은 "얘네 셋의 노이즈 세기가 다릅니다" [L119-121].

### 4.3 개념 그림 읽는 법 [p.14, L122-158]

![p.14 Conceptual figure: Noise as Masking / DF / TF / Full-Seq. Diffusion](../textbook/figures/07_p14.png)

**슬라이드 14 블록별 읽기 (슬라이드 이미지)**

텐서 크기: not shown (개념도). 범례: 사각형 = Observation, 원 = Latent State, 화살표 = Generation, 물결선 = Add Noise. 상자의 색이 진할수록 노이즈가 많다.

- **왼쪽 "Noise as Masking"**: 세로 축 Noise (위 = 많음, 아래 = 없음), 가로 축 Time. 게임 화면 같은 풍경 4x4 격자에서 위 칸일수록 뿌옇고 아래 칸일수록 선명하다. 의미: 노이즈가 높을수록 그 프레임의 정보가 "가려진다(masked)". 즉 **노이즈 크기 = 마스킹 정도**로 해석한다 [L123-126].
- **세 열**: 왼쪽부터 Diffusion Forcing / Teacher Forcing / Full-Seq. Diffusion. 위 행 Training, 아래 행 Sampling.
  - **Training / Diffusion Forcing**: 4칸 한 줄. 각 칸 아래에서 서로 다른 세기(점점 큰 지그재그)의 노이즈가 더해지고, 칸이 오른쪽으로 화살표로 이어져 앞 칸이 뒤 칸의 조건이 된다. 위로는 각 칸의 예측 `x̂`가 나온다.
  - **Training / Teacher Forcing**: 앞 3칸은 clean(연한 칸)이고 오른쪽 마지막 칸 하나만 노이즈를 받아 위로 예측을 낸다.
  - **Training / Full-Seq.**: 4칸 모두 같은 세기의 노이즈를 받고 칸 사이는 점선 (서로 attend 하지만 AR 의존이 아님, 필자 해석).
  - **Sampling / Full-Seq.**: 가로로 긴 막대 4단. 위 막대(순수 노이즈)에서 아래 막대(clean)까지 **전체 프레임이 동시에** 한 단계씩 내려간다.
  - **Sampling / Teacher Forcing**: 왼쪽 열을 먼저 위에서 아래로 완성한 뒤 다음 칸으로 이동. 곡선 화살표가 완성된 프레임을 다음 프레임에 전달한다.
  - **Sampling / Diffusion Forcing**: 격자에서 왼쪽 칸은 아래(깨끗)에 먼저 도달하고 오른쪽 칸은 위에 머문다. 대각선 모양 파이프라인.
- 축 화살표는 아래->위로 그려져 있으나 "생성하는 방향은 사실 위에서 아래" [L127-129]. 색이 진할수록 노이즈가 세다 [L135].

| | Full-seq. diffusion | Teacher forcing | Diffusion forcing |
|---|---|---|---|
| 샘플링 | 모든 프레임을 한 번에 위->아래로 denoise [L133-136] | 프레임 하나를 완성한 뒤 다음 프레임 [L140-143] | 프레임마다 다른 노이즈 수준에서 이전 프레임을 조건으로 denoise, 왼쪽에서 오른쪽으로 [L151-155] |
| 학습 | 모든 프레임에 같은 크기 노이즈, 중간 타임스텝 하나 샘플 [L137-139] | clean 과거 + 노이즈 낀 미래 1프레임 [L143-145] | 프레임 4개 전부에 서로 다른 크기 노이즈, 각각 이전 프레임 조건으로 **한 번에** 학습 [L155-157] |
| 효율 | - | 비효율 (프레임당 1회) | 병렬로 훨씬 효율적 [L157] |

- 교수 정리: "보통 비디오 모델 샘플링과 트레이닝, TF를 사용해서 AR을 가능하게 한 샘플링과 트레이닝, 이것의 단점을 해결하기 위해 DF가 나와서 샘플링하는 방식과 트레이닝하는 방식, 이제 이렇게 정리가 다 되신 거예요" [L158].
- DF 샘플링이 "거의 통으로도" 가능한지에 대해 교수는 "할 수 있나 모르겠네요"라고 불확실하게 말했다 [L154]. 확신할 수 있는 것은 "AR 샘플링 가능"까지.

#### ASCII 보충 도식: 샘플링 모양 (일, 개념 이해용. 슬라이드 14 아래 행을 단순화)

```
Full-seq 샘플링 (4프레임, 위=노이즈 아래=clean, 한 줄이 한 denoise 단계)
단계0:  [N][N][N][N]
단계1:  [b][b][b][b]       모든 프레임이 같은 속도로 내려감
단계2:  [m][m][m][m]
단계3:  [C][C][C][C]

Teacher forcing 샘플링 (프레임 하나씩 완성)
프레임1: N -> b -> m -> C    (프레임2~4는 아직 없음)
프레임2:            N -> b -> m -> C  (프레임1 clean을 조건으로)
...

Diffusion forcing 샘플링 (프레임마다 진행도가 다름, 대각선)
단계a:  [m][b][N][N]
단계b:  [C][m][b][N]
단계c:  [C][C][m][b]       앞 프레임이 먼저 완성, 뒤 프레임은 늦게 완성
```
(N = 순수 노이즈, b = 많이 노이즈, m = 약간 노이즈, C = clean. 구체 스케줄은 DF 논문 내용이며 강의에서는 그림으로만 제시 (일).)

### 4.4 구체 수치 예시: 5프레임 노이즈 레벨 비교
아래 숫자는 **설명용 가상값**이다 (슬라이드 수치 아님, 일). 노이즈 레벨은 0 = clean, 1000 = 순수 노이즈 스케일로 가정.

| 방식 | F1 | F2 | F3 | F4 | F5 | 설명 |
|---|---|---|---|---|---|---|
| Full-seq diffusion | 600 | 600 | 600 | 600 | 600 | 모두 같은 t (shared). 슬라이드 14, 13의 "shared across all frames" 취지 |
| Teacher Forcing | 0 | 0 | 0 | 0 | 600 | 과거 4개는 clean GT 조건, denoise 대상은 마지막 한 프레임 |
| Diffusion Forcing | 130 | 870 | 400 | 20 | 660 | 프레임마다 독립 샘플 [p.13], 5개 모두 denoise 대상이면서 서로 조건 |
| Self Forcing (학습 중) | 모델이 직접 만든 프레임들을 조건으로 사용 | | | | | 6절 |

- 한 번의 forward에서 denoising 학습이 걸리는 프레임 수: TF = 1, DF = 5. 병렬 학습 효율이 5배 차이 (일: 정량은 설명용, 교수는 "엄청 비효율적"이라고만 말함).
- DF 샘플링 의미: F1이 거의 clean(20), F2가 반쯤(400), F3이 많이 노이지(870)인 상태는 "앞 프레임일수록 먼저 완성되고 뒤 프레임은 늦게 완성되는" 파이프라인 모양이다 (일: 구체 스케줄은 DF 논문 내용, 강의에서는 그림으로만 제시). (위 표 DF 행은 순서와 무관한 임의의 독립 샘플 예이므로, 샘플링 파이프라인의 대각선 스케줄과는 별개다.)

#### 4.4.1 DF 학습 한 스텝을 손으로 따라가기 (일, 가상값)
3프레임, DF에서 프레임별 노이즈 `t = (200, 900, 500)`를 뽑았다 (프레임 1이 거의 깨끗, 프레임 2가 거의 노이즈).

1. 입력 = `[x_200^1, x_900^2, x_500^3]` (모두 GT에 노이즈를 섞은 것).
2. 출력 위치 1: 조건 없음 -> `x̂^1` 예측. 프레임 1 자체가 denoise 대상이므로 loss 계산.
3. 출력 위치 2: 조건 `x_200^1` (노이즈 20%) -> 거의 깨끗한 과거를 보고 노이즈 900의 프레임 2를 복원. loss 계산.
4. 출력 위치 3: 조건 `x_200^1, x_900^2` -> 프레임 2가 거의 노이즈라 정보가 거의 없는 조건이 포함된 상태에서 프레임 3 복원. loss 계산.
5. 세 loss를 합쳐 한 번에 역전파. -> TF라면 위치 3 하나만 학습할 분량을 세 위치가 함께 학습한다.

**왜 노이즈를 섞는가 (일 + 필자 해석)**: 슬라이드 14의 "Noise as Masking" 해석대로 노이즈 크기 = 정보 가림 정도다. 조건 프레임이 어느 정도 노이즈를 가진 상태에도 견디도록 훈련하면, 추론에서 조건이 완벽히 깨끗하지 않아도 덜 흔들릴 것이라는 기대가 있다. 그러나 이 강의에서 교수가 이 이유를 설명한 것은 아니며, DF의 실제 효과(5절, 10.3 ablation)는 정량 결과로 판단해야 한다.

### 4.5 TF와 DF의 공통 한계 [p.15, L163-165]

![p.15 Pitfalls: frame-wise denoising loss, exposure bias](../textbook/figures/07_p15.png)

- 둘 다 **학습에 쓰는 것은 데이터셋의 GT 프레임** (생성된 프레임이 아님). 차이는 clean이냐 noisy냐뿐 [L163-165].
- 둘 다 **loss가 프레임별 denoising loss** (flow matching이든 diffusion denoising이든) [L165, p.15 "Frame-wise denoising loss"].
- -> **Exposure bias (error accumulation)** [p.15].
- 슬라이드 35의 후속 논문 그림에서 교수가 "DF가 이렇게 망한대요"라고 언급 [L329].

**스스로 점검 (4절)**

- Q1. DF에서 아래첨자 t는 무엇인가?
  A1. 프레임 인덱스가 아니라 **denoising timestep** [L105].
- Q2. TF와 DF의 조건 프레임은 각각?
  A2. TF = clean GT, DF = noisy GT (프레임마다 독립 노이즈).
- Q3. DF가 TF보다 효율적인 이유는?
  A3. 한 번의 forward에서 여러 프레임 전부가 denoise 대상이 되어 함께 학습하기 때문 [L155-157].
- Q4. DF가 TF의 문제를 완전히 해결하는가?
  A4. 아니다. 여전히 GT 기반이라 exposure bias가 남는다 [p.15, L163-165].
- Q5. 슬라이드 14에서 축 화살표와 실제 생성 방향의 관계는?
  A5. 축은 아래->위로 그려졌지만 생성은 위(노이즈)에서 아래(clean) [L127-129].

---

## 5. Exposure bias (노출 편향)

### 5.1 정의 [p.16, L166-175]

![p.16 Exposure bias: Model A, B, C (t=0~120s)](figures_hi/07_p16.png)

**슬라이드 16 읽기 (슬라이드 이미지)**: 서핑하는 수달 캐릭터 비디오를 t=0s, 20, 40, 60, 80, 100, 120s 7시점으로 보여 준다. 세 줄 Model A, B, C. Model A, B 옆에는 화난 이모지, Model C에는 없음. 하단 캡션: "Exposure bias: Autoregressive models trained on ground-truth context must generate sequences conditioned on their own imperfect outputs during inference."
- Model A: 시간이 가면서 수달의 색이 분홍/보라, 채도가 매우 높아지고 찰흙 같은 느낌으로 변한다.
- Model B: 점점 화면이 어두워지고 줄무늬/색 노이즈가 늘어 120s에는 형체가 거의 사라진다.
- Model C: 120초까지 장면과 캐릭터가 안정적으로 유지된다.
- A/B/C가 어떤 방법(TF, DF 등)인지는 슬라이드에도 강의에도 지정되어 있지 않다.

- 슬라이드 정의: "Autoregressive models trained on ground-truth context must generate sequences conditioned on their own imperfect outputs during inference." [p.16]
- 쉬운 말: **error accumulation** [L166].
- 교수 설명: 학습 때는 정답 과거로 다음 프레임을 예측하는데, 생성 때는 자기가 생성한 것을 이어받아 다음을 만든다. "트레이닝 distribution에서 조금씩 벗어나는 게 생기면 그게 계속 쌓여가지고 엉뚱한 곳으로 도착하게 됩니다. 프레임이 가면 갈수록 점점 부서지는 거죠" [L168-170].
- 슬라이드 16 사례에 대한 교수 해석: 한 줄은 "채도가 엄청 높아지고 찰흙 같은", 다른 줄은 "점점 어두워졌습니다" (CLOVA 보정: "채도"). "이런 식으로 잘못된 게 누적되는 걸 익스포저 바이어스라고 부릅니다. 모델 3는 그런 문제가 없죠" [L172-176]. 모델 A/B/C가 어떤 방법인지는 강의에서 지정하지 않았다.

### 5.2 수치 예시: 오차가 쌓이는 모양 (일, 설명용 가상값)
프레임당 예측에 상대 오차 5%가 생긴다고 가정하고, 조건 오차가 복리로 쌓인다고 단순화한다.

| 프레임 k | 학습(TF: 조건=GT)의 조건 오차 | 추론(AR: 조건=자기 출력)의 누적 조건 오차 |
|---|---|---|
| 1 | 0% | 0% |
| 2 | 0% | 5% |
| 3 | 0% | 약 10.3% (1.05^2 - 1) |
| 5 | 0% | 약 21.6% (1.05^4 - 1) |
| 10 | 0% | 약 55% (1.05^9 - 1) |
| 20 | 0% | 약 153% (1.05^19 - 1 = 1.527) |

(계산 확인: 1.05^2 = 1.1025, 1.05^4 = 1.2155, 1.05^9 = 1.5513, 1.05^19 = 2.5270. 원본 교재는 마지막 칸을 "약 150%"로 반올림했다.)

- 핵심: 학습에서 모델은 "조건 오차 0%" 영역만 본다. 추론에서 조건 오차가 커지면 모델이 한 번도 본 적 없는 입력(distribution shift)이 되고, 다음 오차는 더 커진다. 복리는 직관을 위한 단순 모형이다.
- 이것이 "train-test mismatch"의 구체적 의미. 슬라이드 16의 120초 뒤 열화는 이런 누적의 결과.
- 해결 방향은 명확하다: 학습에서도 조건 오차 분포를 추론과 같게 = Self Forcing.

#### 5.3 자주 헷갈리는 점
| 헷갈림 | 정리 |
|---|---|
| exposure bias = 과적합? | 아니다. 학습 때 "정답만 보여 준 것(exposure)"과 추론 때 "자기 출력을 보는 것"이 달라서 생기는 분포 불일치 (일). |
| 한 번의 오차가 문제? | 한 번의 작은 오차 자체보다, 그 오차가 다음 입력이 되어 **계속 쌓이는 것**이 문제다 [L168-170]. |
| 긴 비디오에서만 생기나? | 길수록 심해지지만 (슬라이드 16은 120초까지 확인), 원리상 AR 생성 전반에 있다 (일). |

**스스로 점검 (5절)**

- Q1. exposure bias를 한 줄로?
  A1. GT 과거로 학습하고 자기 출력 과거로 생성하는 불일치 때문에 오차가 누적되어 프레임이 갈수록 부서지는 현상 [L166-170].
- Q2. 5% 오차 복리 모형에서 프레임 5의 누적 조건 오차는?
  A2. 1.05^4 - 1 = 약 21.6%.
- Q3. TF/DF로 학습하면 이 문제가 해결되는가?
  A3. 아니다. 둘 다 조건이 GT라서 그대로 남는다 [L163-165].

---

## 6. Self Forcing (SF)

### 6.1 한 줄 정의 [p.17-18, L176-183]

![p.17 Self-Forcing 요약](../textbook/figures/07_p17.png)

**슬라이드 17 읽기 (슬라이드 이미지/슬라이드)**: 제목 "[Self-Forcing]". 항목 1 "Use self-generated outputs during training" (초록 글씨, "self-generated outputs"만 초록), 그 아래 (c) Self Forcing Training 그림, 항목 2 "Rolling KV cache mechanism", 하단 파란 큰 글씨 "17FPS + sub second latency + good generation quality".

- 문제: 학습 때는 GT를 계속 보는데 생성 때는 GT 없이 생성물을 이어 본다 [L177].
- 해결: **학습 때 자기가 만든 것을 같이 사용** ("이름에 좀 연결이 잘 되죠. 자기가 만든 걸 forcing한다") [L178-179].
- 슬라이드 17: "1. Use self-generated outputs during training, 2. Rolling KV cache mechanism, 17FPS + sub second latency + good generation quality".
- 논문 그림에서 TF/DF 그림에 있던 빨간 테두리(GT)가 없어지고 "모든 게 생성된 프레임" -> "티처 포싱을 아예 없애버린 거죠" [L181-182].
- 슬라이드 18 제목: "Autoregressive Diffusion Post-Training via Self-Rollout".

### 6.2 Post-training과 self-rollout [p.18, L184-192]

![p.18 Autoregressive Diffusion Post-Training via Self-Rollout: (a) TF (b) DF (c) SF](../textbook/figures/07_p18.png)

**슬라이드 18 블록별 읽기 (슬라이드 이미지)**: 세 패널 (a) Teacher Forcing Training, (b) Diffusion Forcing Training, (c) Self Forcing Training (ours). 텐서 크기는 not shown. 범례 "Grean: Generated frames", "Red: Ground truth frames". (c)에는 교수가 빨간 펜으로 그린 순환 화살표 표시가 겹쳐 있다.

| 패널 | 맨 아래 입력 | 가운데 | 위 출력과 수식 | 수식 부호 |
|---|---|---|---|---|
| (a) TF | `x_t^1`+clean `x^1`, `x_t^2`+clean `x^2`, `x_t^3` (모두 빨강 = GT) | Causal DiT | `p(x̂^1)`, `p(x̂^2 \| x^1)`, `p(x̂^3 \| x^1, x^2)` | 곱 `!=` 결합 `p(x̂^1,x̂^2,x̂^3)` (조건 `x^1, x^2`가 빨강) |
| (b) DF | `x_{t1}^1`, `x_{t2}^2`, `x_{t3}^3` (빨강, noisy GT) | Causal DiT | `p(x̂^1)`, `p(x̂^2 \| x_{t1}^1)`, `p(x̂^3 \| x_{t1}^1, x_{t2}^2)` | `!=` |
| (c) SF | 노이즈 `ε^1`, `ε^2`, `ε^3` 와 **모델이 만든 `x̂^1`, `x̂^2`** (초록 테두리) | Causal DiT | `p(x̂^1)`, `p(x̂^2 \| x̂^1)`, `p(x̂^3 \| x̂^1, x̂^2)` | 곱 `=` 결합 (조건이 초록 = 생성물) |

**SF 패널 데이터 흐름 (번호순, 슬라이드 그림 + 해설)**
1. 위치 1: 순수 노이즈 `ε^1`에서 시작해 `x̂^1`을 **생성**한다 (초록).
2. 점선 화살표(출력 -> 다음 입력)로 `x̂^1`이 위치 2의 조건 자리로 들어간다 (GT가 아니라 **방금 모델이 만든 것**).
3. 위치 2: 노이즈 `ε^2`를 `x̂^1`에 조건화해 denoise -> `x̂^2` 생성.
4. `x̂^2`가 위치 3의 조건으로 들어간다. 위치 3: `ε^3`를 `x̂^1, x̂^2`에 조건화해 `x̂^3` 생성.
5. 이렇게 끝까지 굴린 결과 전체에 대해 loss를 준다 (9절).

핵심 시각 차이: TF/DF에는 빨간 테두리(GT)가 있고 SF에는 **없다**. 그리고 수식 부호가 `!=`에서 `=`로 바뀐다. 즉 SF는 학습의 조건부 분해가 추론의 분해와 **같은 식**이 되도록 만든다는 것이 슬라이드의 메시지다 (슬라이드 이미지).

- 항상 쓰는 것이 아니라 **post-training**: 사전 학습을 다 한 뒤 AR로 바꿀 때 수행 [L185-187].
- **self-rollout**: 자기 출력을 입력으로 다음, 다음을 계속 생성. "말려 있는 걸 펴는(roll out) 것처럼 느껴져서" 이 표현 [L188-190].
- 3종 비교 [L185]: TF는 GT clean 이미지가 들어감, DF는 GT의 noisy 버전만 사용, SF는 자기가 생성한 것을 조건으로 다음 장 생성.

**왜 효과가 있는가 (일, 해설)**: 5.2절의 복리 모형에서 TF의 문제는 "학습에서 조건 오차 0% 영역만 본다"는 것이었다. SF는 학습 중에도 모델이 자기 오차가 섞인 조건을 받으므로, 모델이 그 오차를 **보정하는 법**까지 학습한다. 시험 비유로는 "연습 때부터 내가 쓴 어설픈 풀이를 보고 이어 쓰는 연습"을 하는 것이다.

### 6.3 세 방식 요약 비교

| | Teacher Forcing | Diffusion Forcing | Self Forcing |
|---|---|---|---|
| 조건 프레임 출처 | GT | GT + 노이즈 | 모델 자신의 생성물 |
| 조건 상태 | clean | noisy (프레임별 독립 t) | 모델이 만든 것 |
| 학습 시 한 번에 학습되는 프레임 | 1 (TF 설명 L148) | 여러 개 병렬 (L157) | 전체 시퀀스를 self-rollout (일: 해석) |
| loss | 프레임별 denoising | 프레임별 denoising | 전체 비디오 분포 매칭 (holistic) [p.22] |
| Exposure bias | 있음 | 있음 | 해결 대상 |
| 학습 시 attention | 커스텀 마스크 [p.21 캡션] | 커스텀 마스크 | 마스크 불필요, 추론처럼 KV cache |
| 긴 비디오 KV cache | 못 씀 (p.24 표시) | 못 씀 (p.24 표시) | Rolling KV cache [p.26] |

### 6.4 SF 수치 예시: 4-step self-rollout (일 + 슬라이드 27의 4-step, chunk=3)
슬라이드 27: denoising 4-step, backbone Wan2.1 T2V, chunk size 3 [p.27].

1. chunk 1 (프레임 1-3): 순수 노이즈 -> 4번의 denoise로 clean (예: t 1000 -> 750 -> 500 -> 250 -> 0, 일: 설명용 스케줄).
2. chunk 1이 완성되면 K,V를 캐시.
3. chunk 2 (프레임 4-6): 새 노이즈에서 시작, chunk 1의 **자기가 만든** K,V를 조건으로 4-step denoise.
4. 끝까지 굴린 뒤(self-rollout) 전체 비디오에 대해 loss 계산.
- GT가 조건으로 한 번도 들어가지 않으므로 학습 중 조건 오차 분포 = 추론 중 조건 오차 분포.

**연산 횟수 감 잡기 (일, 계산 확인)**: 9프레임 비디오를 chunk=3, 4-step으로 self-rollout하면 chunk가 3개, 각 chunk마다 DiT forward 4번이므로 12번의 forward가 순차로 필요하다. frame-wise라면 9 프레임 x 4 = 36번이다. (학습 중에는 "프레임 단위로 한 번에 병렬"이던 TF/DF보다 순차 단계가 많아 보이지만, 모델 출력이 자기 입력이 되는 구조를 학습 중에 재현하는 것이 이 방식의 목적이다. 실제 학습 비용은 슬라이드 27의 "DMD converges in approximately 1.5 hours on 64 H100 GPUs"가 제시하는 정도라는 것만 확인된다.)

**스스로 점검 (6절)**

- Q1. SF가 TF와 가장 다른 점은?
  A1. 학습 중 조건으로 GT 대신 모델이 만든 프레임을 쓴다 (슬라이드 18 (c)에 빨간 GT 테두리가 없음).
- Q2. SF는 사전 학습인가 post-training인가?
  A2. post-training. 통 생성 사전 학습을 끝낸 뒤 AR로 바꿀 때 수행 [L185-187].
- Q3. self-rollout이란?
  A3. 자기 출력을 다음 입력으로 계속 이어 시퀀스를 끝까지 생성하는 것 [L188-190].
- Q4. 슬라이드 18에서 TF/DF 식의 부호와 SF 식의 부호는?
  A4. TF/DF는 `!=`, SF는 `=`.
- Q5. 9프레임, chunk 3, 4-step이면 순차 forward 횟수는?
  A5. 3 chunk x 4 = 12.

---

## 7. KV caching

### 7.1 개념 [p.19, L194-208]

![p.19 KV caching (Reuse K,V from previous tokens, only for inference)](../textbook/figures/07_p19.png)

**슬라이드 19 읽기 (슬라이드 이미지)**: 문구 "Reuse K,V from previous tokens", "only for inference". 아래에 "Your" -> "Your journey" -> "Your journey starts" -> ... -> "Your journey starts with one step"으로 attention 행렬이 한 행씩 늘어나는 그림 (회색 화살표로 연결). 가장 오른쪽 완성 행렬에서 오른쪽 위 회색 칸이 "Masked out future tokens for the 'Your' token". 각 단계에서 **새로 생기는 것은 맨 아래 한 행**뿐이고 위 행들의 값(1.0 / 0.55, 0.44 / 0.38, 0.30, 0.31 ...)은 그대로 유지된다.

- KV = attention의 Key, Value. 캐시 = 저장해 두고 재사용. **이전 토큰들의 K,V를 재사용** [L195-197].
- **추론에서만** 쓰인다 [p.19, L198].
- 설명: 새 토큰을 만들 때 과거 토큰의 K,V를 계속 쌓아 두고 쓰면 새 토큰 하나분만 추가 계산하면 된다. 안 쓰면 "그때그때 계속 곱셈을 새로 해야 되니까" 비효율 [L202-205].
- "키랑 밸류는 항상 쌍으로 같이 다니잖아요" [L206].
- 비디오에서도 똑같이 쓴다 [L208].

**attention 복습 (일)**: 트랜스포머의 각 토큰은 세 벡터로 변환된다. Query(Q, 내가 찾는 것), Key(K, 나를 찾을 때의 색인), Value(V, 내 내용). 새 토큰의 Q를 과거 토큰들의 K와 비교해 가중치를 구하고, 그 가중치로 과거 V들을 섞어 출력을 만든다. **과거 토큰의 K, V는 새 토큰이 생겨도 바뀌지 않는다** (causal mask 때문에 과거 토큰은 미래를 보지 않으므로). 그래서 한 번 계산한 K,V를 저장해 두고 다음 스텝에서 그대로 재사용할 수 있다. 새 토큰 하나에 대해서만 Q, K, V를 계산해 K, V를 캐시 끝에 이어 붙이면 된다.

### 7.2 KV 캐시 비용 수치 예시 (일, 설명용)
프레임 5개를 AR로 생성할 때, 새 프레임 k를 만들 때 과거 프레임의 K,V를 몇 번 계산하는가.

| 방식 | F2 | F3 | F4 | F5 | 합계 |
|---|---|---|---|---|---|
| 캐시 없음 | 1 | 2 | 3 | 4 | 10 |
| KV cache | 0 | 0 | 0 | 0 | 0 (과거 K,V는 저장분 사용) |

- 프레임이 n개면 캐시 없음은 n(n-1)/2에 비례 (5프레임 10, 100프레임 4950). 캐시는 n에 선형. 단, 캐시 메모리는 n에 비례해 늘어난다 -> 8절 sliding window.
- (계산 확인: 5 x 4 / 2 = 10, 100 x 99 / 2 = 4950. 단 이 표의 "0"은 "과거 프레임 K,V의 재계산 횟수"이며, 새 프레임 자신의 K,V 계산 1회는 양쪽 모두 필요하다.)

### 7.3 학습/추론 mismatch [p.20, L209-213]

![p.20 only for inference => training & inference mismatch](figures_hi/07_p20.png)

- KV caching을 추론에서만 쓰는 이유: 학습 때는 전체 문장(비디오)이 데이터셋에 이미 있으므로 순서대로 계산할 필요 없이 한 번에 계산 [L211-213].
- 슬라이드 20: "only for inference => training & inference mismatch".
- 즉 TF/DF는 학습 때 **커스텀 attention mask**로 병렬 학습, 추론에서는 KV cache로 순차 생성 -> 계산 방식이 다르다 [p.21 Figure 2 캡션].

### 7.4 Self Forcing: 학습 중 KV caching [p.21, L214-232]

![p.21 KV caching during training (Figure 2: attention mask configurations)](../textbook/figures/07_p21.png)

**슬라이드 21 블록별 읽기 (슬라이드 이미지)**

텐서 크기: 그림은 "3프레임, 프레임당 2토큰" 예시 (캡션). 그 외 shape는 not shown.

| 위치 | 블록 | 읽은 내용 | 역할 (해설) |
|---|---|---|---|
| 왼쪽 (a) | Teacher Forcing의 attention mask | Q(세로) x K(가로) 격자. 축 라벨이 `x^0, x^1`(clean)과 `x_t^0, x_t^1, x_t^2`(noisy)로 보임. 교수가 슬라이드에서 이 부분을 흐리게(희미하게) 처리함 | TF는 clean 프레임과 noisy 프레임을 한 시퀀스로 이어 붙이고, 어느 칸이 어느 칸을 볼 수 있는지 **커스텀 마스크**로 지정한다. 마스크의 세부 모양은 희미하여 정확히 읽지 않음 |
| 가운데 (b) | Diffusion Forcing의 mask | 더 작은 격자 `x_t^0, x_t^1, x_t^2` | DF도 병렬 학습용 커스텀 마스크 |
| 범례 | No attention / Clean KV / Noisy KV w/ varying SNR | 회색 = attention 없음, 흰색 = clean KV, 초록 겹침 = SNR이 다른 noisy KV | |
| 오른쪽 (c) | Self Forcing / AR Inference | 위쪽 화살표 "Low SNR -> High SNR"와 "Spatial denoising". 세로 방향 "Temporal AR rollout". 프레임 `x_t^0`(2토큰) 행: 노이즈 많은 칸 -> 덜한 칸 -> clean 칸. 점선 화살표 "KV caching"이 완성된 프레임의 KV를 다음 행으로 전달. `x_t^1`, `x_t^2` 행도 같은 방식 | 학습 중에도 **추론과 똑같이** 프레임을 순서대로 denoise 하고, 완성된 프레임의 K,V를 캐시해 다음 프레임의 조건으로 쓴다 |

**데이터 흐름 (번호순, (c))**
1. 프레임 0: 노이즈에서 시작해 공간적으로 denoise (Low SNR -> High SNR). 완성되면 clean KV로 저장.
2. 프레임 1: 저장된 프레임 0의 KV를 붙여 조건으로 삼고 denoise. 완성 후 KV 저장 (캐시가 더 길어짐).
3. 프레임 2: 프레임 0, 1의 KV를 조건으로 denoise.
4. (이 전 과정이 AR 추론과 동일하며, 전용 마스크가 필요 없다.)

- 슬라이드 21 그림: 가로축 = SNR (Low SNR 노이즈 많음 -> High SNR clean에 가까움), 세로축 = temporal AR rollout [L214-223].
- 첫 프레임부터 노이즈를 없애는 방향으로 flow matching하고, 다음 프레임 학습에는 이전 프레임의 K,V를 가져다 쓴다 [L216-223].
- Figure 2 캡션: "Both Teacher Forcing (a) and Diffusion Forcing (b) train the model on the entire video in parallel, enforcing causal dependencies with custom attention masks. In contrast, our Self-Forcing Training (c) mirrors the AR inference process with KV caching and does not rely on special attention masks." (예시: 3프레임, 프레임당 2토큰)
- 이점: **마스크가 필요 없다** -> 가로세로(형태)는 다르지만 **Flash Attention을 그대로** 사용 -> 더 빠르다 [L226-231].
- 주의: 교수가 L224-225에서 슬라이드 왼쪽(TF/DF 마스크)을 가렸다가 "괜히..." 하고 말을 흐렸다 (슬라이드 21에서 (a), (b)가 흐릿한 이유).

**TF/DF 학습 vs SF 학습의 병렬성 정리 (일)**

| | TF/DF | SF |
|---|---|---|
| 학습 계산 방식 | 전체 비디오를 한 번에 병렬 (커스텀 마스크로 인과성 강제) | 프레임(chunk)을 순서대로, KV cache 사용 (AR 추론과 같은 방식) |
| 추론 계산 방식 | 순차 + KV cache | 순차 + KV cache |
| 학습-추론 계산 방식 일치 | 불일치 | 일치 |
| 장점 | 병렬이라 한 스텝이 빠름 | 불일치가 없고 Flash Attention 호환 |
| 대가 | exposure bias, 마스크 복잡 | 순차 rollout이라 스텝 수가 더 많음 (일: 해석) |

**스스로 점검 (7절)**

- Q1. KV cache가 무엇이고 왜 쓰는가?
  A1. 이전 토큰(프레임)의 Key/Value를 저장해 두고 새 토큰을 만들 때 재사용해 중복 계산을 없애는 것 [L195-205].
- Q2. 5프레임 AR 생성에서 캐시가 없으면 과거 K,V 재계산 총 횟수는?
  A2. 1 + 2 + 3 + 4 = 10.
- Q3. KV cache가 원래 학습에 안 쓰이는 이유는?
  A3. 학습 때는 전체 문장/비디오가 이미 있어서 순서 없이 한 번에 계산하면 되기 때문 [L211-213].
- Q4. SF가 학습에서 KV cache를 쓰면 얻는 이점은?
  A4. 특수 마스크가 필요 없어 Flash Attention을 그대로 쓸 수 있고, 학습과 추론의 계산 방식이 일치한다 [L226-231, p.21 캡션].

---

## 8. 긴 비디오 생성: Rolling KV cache

### 8.1 문제 [p.23, L240-252]
- 6프레임이면 6프레임분 KV를 저장하면 되지만 500, 1000, 10000 프레임이면 캐시가 계속 커져 메모리가 터진다 [L245-247].
- 해결 방향: **sliding window**로 캐시 크기를 한정. 줄어드는 것은 메모리와 계산 모두 [L247-252].

### 8.2 세 가지 윈도우 방식 [p.23-26]

![p.23 Long Video Generation with Rolling KV Cache: (a) (b) (c)](../textbook/figures/07_p23.png)

> 주의: `textbook/figures/INDEX.md`의 p.23 설명은 (a)의 복잡도를 "O(L^2+TL)"로 적어 두었으나, 슬라이드 이미지를 직접 확인하면 (a) = O(TL^2), (b) = O(L^2 + TL), (c) = O(TL)이다. 이 장은 슬라이드 이미지를 따른다.

**슬라이드 23 블록별 읽기 (슬라이드 이미지)**

범례: 어두운 회색 = Noisy tokens, 흰색 = Clean tokens, 파란색 = KV cache (clean tokens), 빨간 X = Discarded tokens, `xT` = Denoising steps, `L` = Window size. 텐서 shape는 not shown.

| 패널 | 입력 칸 | 모델 | 출력 칸 | 오른쪽 부속 도식 | 복잡도 |
|---|---|---|---|---|---|
| (a) Bidirectional sliding window | 1, 2, 3 (흰색) + 4 (noisy). 입력에서 모델로 빨간 화살표 | Bidirectional DiT | 2, 3 위치의 출력에 빨간 X (버려짐), 4 위치 출력 (회색) | (없음) | O(TL^2) |
| (b) Causal sliding window with KV recomputation | 1 (흰색), 2, 3 (파란색 = KV cache), 4 (noisy). 파란 칸에서 아래로 빨간 점선 화살표 | Causal DiT | 파란 칸 두 개와 회색 칸 | 윈도우 `[2 3 4]` 에서 "Recompute KV cache" 화살표 -> `[2 3 4]` -> "Denoise xT" -> `[2 3 4]` | O(L^2 + TL) |
| (c) Casual sliding window with Rolling KV Cache (ours) | 1 (빨간 X, 폐기), 2, 3 (흰색), 4 (noisy) | Causal DiT | 회색 칸 하나 | 윈도우 `[X 2 3 4]` 에서 "Evict oldest KV cache" 화살표 -> `[2 3 4]` -> "Denoise xT" -> `[2 3 4]` | O(TL) |

(슬라이드 원문의 "Casual"은 "Causal"의 오타로 보인다.) 슬라이드 하단에 Window 1, Window 2가 가로 화살표로 겹쳐 표시되어 있다 (윈도우가 한 칸 이동).

**패널별 데이터 흐름 (번호순)**

(a) 양방향 슬라이딩
1. 윈도우 1에서 프레임 1,2,3(clean)과 4(noisy)를 **양방향 DiT**에 넣는다. 양방향이므로 프레임 4의 denoise 때 입력 전체가 서로 attend 한다.
2. 출력 중 이미 clean인 2, 3 위치는 버리고(X) 4 위치만 새 프레임으로 쓴다.
3. 윈도우를 한 칸 이동(Window 2)하면 모든 프레임을 처음부터 다시 계산한다. 양방향이라 앞 프레임의 K,V가 뒤 프레임에 의존하므로 **캐시를 쓸 수 없다** (슬라이드 24 문구: "KV-Cache 사용 못함 [Teacher Forcing, Diffusion Forcing]") [L254-258].
4. 매 denoise step(T번)마다 윈도우 L개 토큰이 서로 attend: T x L^2.

(b) 인과 슬라이딩 + KV 재계산
1. 윈도우 1: 프레임 1, 2를 clean 캐시로 저장하고 3을 생성.
2. 윈도우 2로 이동: 프레임 1을 버리고 2, 3으로 4를 생성. 이때 2, 3의 KV를 **새 윈도우 맥락에서 다시 계산**한다 (슬라이드 25: "Require recomputing KV cache for overlapping frames between consecutive sliding windows") [L259-262].
3. 재계산은 L개 토큰을 한 번 인코딩하는 L^2, 그 뒤 T번 denoise는 새 토큰 대 L개 캐시 = TL. 합 O(L^2 + TL).

(c) Rolling KV cache
1. 윈도우가 이동할 때 가장 오래된 프레임(1)의 KV만 **제거(evict)**하고 새 프레임을 끝에 추가한다 (슬라이드 26: "do not require recomputing KV-cache").
2. 겹치는 프레임 2, 3의 KV는 이미 저장돼 있으므로 다시 계산하지 않는다.
3. 매 step 새 토큰 대 L개 캐시만 계산: T x L = O(TL).

![p.25 슬라이드 강조: 재계산 필요 (빨간 박스는 (b))](../textbook/figures/07_p25.png)

![p.26 슬라이드 강조: 재계산 불필요 (빨간 박스는 (c))](figures_hi/07_p26.png)

(슬라이드 25는 (b)에 "Require recomputing KV cache for overlapping frames between consecutive sliding windows"를, 슬라이드 26은 (c)에 "do not require recomputing KV-cache"를 빨간 박스로 강조한다. 그림 자체는 슬라이드 23과 같다.)

슬라이드 범례: "xT Denoising steps", "L Window size" (T = denoising step 수).

| 방식 | 복잡도(슬라이드) | 내용 |
|---|---|---|
| (a) Bidirectional sliding window | O(T L^2) | 양방향이라 KV cache 사용 불가 [p.24, L254-258]. 슬라이드 24 문구: "KV-Cache 사용 못함 [Teacher Forcing, Diffusion Forcing]" |
| (b) Causal sliding window + KV recomputation | O(L^2 + T L) | 윈도우가 이동하면 겹치는 프레임의 KV를 **다시 계산** [p.25, L259-262] |
| (c) Causal sliding window + **Rolling KV cache** | O(T L) | 가장 오래된 KV를 evict, 재계산 불필요 [p.26] |

![p.24 Long Video Generation: 양방향 KV-Cache 사용 못함 (TF, DF)](figures_hi/07_p24.png)

- 슬라이드 25: "Require recomputing KV cache for overlapping frames between consecutive sliding windows". 슬라이드 26: "do not require recomputing KV-cache".
- 교수 설명: 통 생성은 "3을 생성할 때 이미 1, 2가 다 되어 있어야" 하는 캐시 개념과 맞지 않아 쓸 수 없다. causal DiT는 윈도우1에서 1,2를 캐시하고 3 생성, 윈도우2에서 2,3으로 4 생성(1은 버림) -> 메모리는 줄지만 겹치는 프레임 KV를 계속 다시 계산 [L254-262].
- **Rolling KV cache의 세부 동작은 교수가 "방식을 조금 까먹었어요"라며 설명하지 않았다** [L263-275]. "각자 논문을 찾아보시는 걸로 하고 다음 번에 제가 다시 와서 설명해 드릴게요" [L270]. 슬라이드 26 그림에서 확인되는 것은 "oldest KV cache evict + 새 프레임 추가"뿐. (위 (c) 단계 1-3은 이 그림 + 일반적 KV 캐시 원리로 필자가 풀어 쓴 것이며 논문 구현의 세부(예: 위치 인코딩 처리)는 다루지 않는다. (추정))

### 8.3 수치 예시: 윈도우 방식별 연산 (일, 슬라이드 복잡도식에 가상값 대입)
T = 4 (슬라이드 27의 4-step), L = 3.

| 방식 | 식 | 값 | 비고 |
|---|---|---|---|
| (a) 양방향 | T L^2 | 4 x 9 = 36 | 윈도우 전체를 양방향으로 매번 계산 |
| (b) 인과+재계산 | L^2 + T L | 9 + 12 = 21 | 겹친 프레임 KV 재계산(L^2) + denoise(TL) |
| (c) Rolling | T L | 12 | 재계산 제거 |

- L=21이면 (a) 1764, (b) 525, (c) 84. L이 커질수록 L^2 항이 지배하여 (c)가 유리 (O() 상수 무시한 비교용, 일).
- (계산 확인: 4 x 21^2 = 4 x 441 = 1764, 441 + 4 x 21 = 525, 4 x 21 = 84.)

**스스로 점검 (8절)**

- Q1. 왜 긴 비디오에서 캐시를 그대로 쓰면 안 되는가?
  A1. 프레임이 늘수록 캐시가 계속 커져 메모리가 터진다 [L245-247].
- Q2. 세 윈도우 방식의 복잡도를 순서대로?
  A2. O(TL^2), O(L^2 + TL), O(TL).
- Q3. (b)와 (c)의 차이는?
  A3. (b)는 윈도우 이동 시 겹치는 프레임의 KV를 다시 계산, (c)는 오래된 KV만 evict하고 재계산 없음.
- Q4. 복잡도의 L과 T는?
  A4. L = 윈도우 크기, T = denoising step 수. 전체 프레임 수가 아니다 (슬라이드 범례).
- Q5. Rolling KV cache의 세부 동작은 강의에서 설명되었는가?
  A5. 아니오. 교수가 방식을 까먹었다며 논문 참고로 넘겼다 [L263-275].

---

## 9. Holistic Distribution Matching loss와 구현 [p.22, 27, L233-239, L276-282]

![p.22 Holistic Distribution Matching loss](../textbook/figures/07_p22.png)

**슬라이드 22 읽기 (슬라이드 이미지)**: 제목 "Holistic Distribution Matching loss". 부제 "Our training objective matches the holistic distribution of the entire video sequence to the data distribution", 그 위에 `D(p_data(x^{1:N}) || p_θ(x^{1:N}))` 수식 (`1:N`이 파란 박스). 아래에 슬라이드 18과 같은 세 패널. (a) TF와 (b) DF에서는 **세 번째 출력 하나**에 빨간 박스가 쳐져 있고 하단 빨간 글씨 "Frame-wise denoising loss", (c) SF에서는 **세 출력 전체**에 파란 박스, 파란 화살표가 부제의 "entire video sequence"를 가리킨다.

해석: `D(·||·)`는 두 분포 사이의 거리(발산)이고, `x^{1:N}`은 프레임 1부터 N까지 **전체 비디오**다. 즉 "프레임 하나의 조건부 분포"가 아니라 "전체 비디오의 분포"를 데이터 분포와 맞춘다 (슬라이드 이미지 + 일반 지식).

- TF/DF: 프레임별 denoising loss (flow matching 포함) [L233-234].
- SF: 여러 프레임을 denoise한 결과를 **한 번에** loss. "홀리스틱 디스트리뷰션 매칭 로스" = 여러 프레임의 분포를 같이 맞추려는 loss [L234-237]. 슬라이드 22: "matches the holistic distribution of the entire video sequence to the data distribution".
- 슬라이드 22 그림에서 선을 기준으로 왼쪽은 frame-wise, 오른쪽은 통으로 [L239].
- 이유 (일: 해석): 프레임별 loss는 GT 조건에서의 한 프레임 오차만 보지만, 자기 출력이 이어진 전체 결과를 평가하면 누적 오차가 loss에 반영된다. 교수는 "자세한 설명까지는 안 하고 대충만" 설명한다고 했다 [L233].
- 슬라이드 27 구현: 4-step denoising, backbone Wan2.1 T2V, "DMD converges in approximately 1.5 hours on 64 H100 GPUs". DMD(Distribution Matching Distillation)의 내부 수식은 강의에서 다루지 않았다 (일: few-step 증류 기법).
- 변형: **frame-wise AR** vs **chunk-wise AR (chunk size = 3)** [p.27, L278-282]. 프레임 하나씩만 만들면 전체 비디오를 만들기까지 생성 횟수가 너무 많으니 3프레임씩 묶는다 (프레임 1-3, 4-6, 7-9) [L280-282].

![p.27 Implementation details](figures_hi/07_p27.png)

**슬라이드 27 읽기 (슬라이드 이미지)**: "Denoising steps #: 4-step", "Backbone: Wan2.1 T2V", "Self-forcing variants: 1) Frame-wise autoregressive variant, 2) chunk-wise autoregressive variant (Chunk size==3)", "Training: DMD converges in approximately 1.5 hours on 64 H100 GPUs".

**용어 풀이 (일)**
- **Distillation(증류)**: 느리지만 좋은 모델(여기서는 많은 step을 쓰는 디퓨전)의 분포를 적은 step(4-step)으로 빠르게 따라 하도록 학습하는 것. DMD, SiD, GAN은 "분포를 맞추는 서로 다른 목적함수"이며 ablation(10.3)에서 비교된다 (슬라이드 32 캡션 "different distribution matching objectives").
- **Frame-wise vs chunk-wise**: 한 번의 AR 스텝에서 1프레임을 만드는가 3프레임을 한꺼번에 만드는가.

**스스로 점검 (9절)**

- Q1. frame-wise denoising loss와 holistic distribution matching loss의 차이는?
  A1. 앞의 것은 GT 조건에서 한 프레임의 denoising 오차를 보고, 뒤의 것은 self-rollout으로 만든 전체 비디오의 분포를 데이터 분포와 맞춘다 [p.22].
- Q2. chunk-wise AR에서 chunk size는?
  A2. 3 (슬라이드 27).
- Q3. 슬라이드 27의 학습 비용은?
  A3. DMD가 64 H100 GPU에서 약 1.5시간에 수렴.

---

## 10. 결과: 정량, 정성, ablation

### 10.1 정량 비교 [p.28-29, L283-299]

![p.28 Quantitative comparison (VBench)](../textbook/figures/07_p28.png)

**출처 태그 (슬라이드 이미지)**: 아래 표의 모든 수치는 슬라이드 28의 Table 1 이미지에서 읽은 값이다 (슬라이드 이미지). 표 안의 분류(Diffusion models / Chunk-wise autoregressive models / Autoregressive models)도 슬라이드의 구분이며, 해상도 열은 이미지에 있다. 교수는 일부 숫자만 구두로 언급했다.

| 분류 (슬라이드) | 모델 | Params | Resolution | Throughput (FPS) | Latency (s) | Total | Quality | Semantic |
|---|---|---|---|---|---|---|---|---|
| Diffusion | LTX-Video | 1.9B | 768x512 | 8.98 | 13.5 | 80.00 | 82.30 | 70.79 |
| Diffusion | Wan2.1 (통 생성) | 1.3B | 832x480 | 0.78 | 103 | 84.26 | **85.30** | 80.09 |
| Chunk-wise AR | SkyReels-V2 | 1.3B | 960x540 | 0.49 | 112 | 82.67 | 84.70 | 74.53 |
| Chunk-wise AR | MAGI-1 | 4.5B | 832x480 | 0.19 | 282 | 79.18 | 82.04 | 67.74 |
| Chunk-wise AR | CausVid | 1.3B | 832x480 | 17.0 | 0.69 | 81.20 | 84.05 | 69.80 |
| (ours) | Self Forcing chunk-wise | 1.3B | 832x480 | 17.0 | 0.69 | **84.31** | 85.07 | **81.28** |
| Autoregressive | NOVA | 0.6B | 768x480 | 0.88 | 4.1 | 80.12 | 80.39 | 79.05 |
| Autoregressive | Pyramid Flow | 2B | 640x384 | 6.7 | 2.5 | 81.72 | 84.74 | 69.62 |
| (ours) | Self Forcing frame-wise | 1.3B | 832x480 | 8.9 | **0.45** | 84.26 | 85.25 | 80.30 |

- 슬라이드 각주 (슬라이드 이미지): CausVid는 같은 base model(Wan-1.3B)을 쓰는 공식 구현과 비교했다. "The distinction of AR/non-AR applies to the temporal dimension."
- 점수 지표는 [VBench] (슬라이드 오른쪽 표기). Total/Quality/Semantic은 모두 높을수록 좋고, Latency는 낮을수록 좋다 (표 헤더 화살표).

**교수 해석 (강의)**
- "chunk-wise가 제일 좋은 성능", 스루풋은 17 FPS로 frame-wise (8.9)의 약 2배. 3배가 아닌 이유는 "그 이외에 여러 다른 요인들이 더 있습니다" [L284-289]. 17.0 / 8.9 = 약 1.9배.
- 레이턴시는 반대: chunk-wise 0.69 s, frame-wise 0.45 s. "한 청크를 만드는 데 드는 시간은 3프레임을 한 번에 만들어야 되니 더 오래 걸리지만 스루풋이 더 좋으니까 이렇게 합니다" [L290-299].
- 교수의 숫자 예시: 같은 시간에 frame-wise는 5번, chunk-wise는 4번 돌릴 수 있다고 하면 5프레임 vs 4 x 3 = 12프레임 [L293-296]. (실제 표와 다른 가상 예시임을 교수도 "쳐볼게요"로 전제.)
- Wan2.1(통 생성)과 비교해도 visual fidelity가 비슷 [p.30].

**표를 읽는 법 (일)**
- Throughput과 Latency는 다른 지표다. Wan2.1은 0.78 FPS, 103 s로 둘 다 나쁘다. CausVid와 SF(chunk-wise)는 같은 17.0 FPS / 0.69 s이므로 속도 차이는 없고 **화질 점수(Total 81.20 vs 84.31)에서만** 차이가 난다. 즉 SF의 기여는 "같은 속도에서 화질을 올린 것"이다 (표 기반 해석).
- 계산 확인 (일): 17.0 / 0.78 = 약 21.8배 처리량, 103 / 0.69 = 약 149배 latency 차이, 0.69 / 0.45 = 약 1.53배.
- Wan2.1은 Quality 점수(85.30)만 SF보다 높고(굵게 표시) Total은 SF chunk-wise가 84.31로 근소하게 높다 (84.26 vs 84.31). 표의 "굵은 글씨"는 열별 최고값이다 (슬라이드 이미지).

**"x150 slow" 라벨의 정확한 의미 (M 수정, 슬라이드 이미지)**
- 슬라이드 30의 정성 비교 그림에서 빨간 글씨 "x150 slow"는 **SkyReels-V2 행의 이름 바로 아래**에 붙어 있다. 어떤 모델 대비 150배 느리다는 것인지는 슬라이드에 적혀 있지 않고, 교수도 이 라벨을 설명하지 않았다 (녹취 L301-311에 언급 없음).
- 원본 교재는 이를 "Wan2.1 103 s / SF 0.69 s = 약 149배로 일치"라고 해석했으나, 라벨이 Wan2.1 행이 아닌 SkyReels-V2 행 옆에 있으므로 그 연결은 근거가 없다. 참고로 표의 SkyReels-V2 latency 112 s를 SF 0.69 s로 나누면 약 162배(112 / 0.69 = 162.3)이며, 이것 역시 "x150"과 정확히 일치하지는 않는다. 따라서 이 장은 **기준 불명**으로 둔다 (수정 이력은 changelog 참조).

### 10.2 정성 비교 [p.30-31, L301-311]

![p.30 Qualitative comparison (Wan2.1, SkyReels-V2, CausVid, Ours)](../textbook/figures/07_p30.png)

**슬라이드 30 읽기 (슬라이드 이미지)**: 제목 "Qualitative comparison", 부제 "Wan2.1 (Basemodel) 과 비슷한 visual fidelity". 열 = t=0s, 2.5s, 5s (왼쪽 시장 장면 / 오른쪽 강아지와 다람쥐 같은 동물이 공을 가지고 노는 장면). 행 = Wan2.1, SkyReels-V2 (이름 아래 빨간 "x150 slow"), CausVid, Ours. 캡션 (Figure 5): 세 시점에서 Self Forcing(Ours)과 Wan2.1, SkyReels-V2, CausVid를 비교. "All models share the same architecture with 1.3B parameters."

![p.31 정성 비교 확대](../textbook/figures/07_p31.png)

- Wan2.1 = baseline(AR 아님). SkyReels, Pyramid Flow 등 AR 계열 기존 방법은 시간이 지날수록 열화(예: 강아지가 점점 하얗게, 그래픽 같은 느낌) [L307-309]. 교수: "이렇게만 보고는 잘 모르겠긴 한데", "자기네 거는 괜찮아요" [L304, L309].
- (일) 정성 비교는 선택된 몇 장면이므로 정량표와 함께 읽어야 한다. 교수 스스로도 이 그림만으로는 잘 모르겠다고 말했다.

### 10.3 Ablation [p.32, L312-313]

![p.32 Ablation study (Table 2)](figures_hi/07_p32.png)

**출처 태그 (슬라이드 이미지)**: 슬라이드 32 이미지의 Table 2. 왼쪽 Chunk-wise AR, 오른쪽 Frame-wise AR. 슬라이드에는 "Self-forcing + DMD loss 가 제일 좋다"가 적혀 있고, 빨간 박스는 DF + DMD 행에 쳐져 있다. 아래 표의 모든 값은 이미지에서 읽었다.

**Frame-wise AR**

| 설정 | Total | Quality | Semantic |
|---|---|---|---|
| (Many (50x2)-step) Diffusion Forcing | 77.24 | 79.72 | 67.33 |
| (Many (50x2)-step) Teacher Forcing | 80.34 | 81.34 | 76.34 |
| (Few 4-step) DF + DMD | 80.56 | 81.02 | 78.71 |
| (Few 4-step) TF + DMD | 78.12 | 79.62 | 72.11 |
| Self Forcing (DMD) | **84.26** | **85.25** | **80.30** |
| Self Forcing (SiD) | 83.54 | 84.71 | 78.86 |
| Self Forcing (GAN) | 83.27 | 84.57 | 78.08 |

**Chunk-wise AR**

| 설정 | Total | Quality | Semantic |
|---|---|---|---|
| (Many (50x2)-step) Diffusion Forcing | 82.95 | 83.66 | 80.09 |
| (Many (50x2)-step) Teacher Forcing | 83.58 | 84.34 | 80.52 |
| (Few 4-step) DF + DMD | 82.76 | 83.49 | 79.85 |
| (Few 4-step) TF + DMD | 82.32 | 82.73 | 80.67 |
| Self Forcing (DMD) | **84.31** | 85.07 | **81.28** |
| Self Forcing (SiD) | 84.07 | **85.52** | 78.24 |
| Self Forcing (GAN) | 83.88 | 85.06 | 79.16 |

- 교수는 "여기가 제일 좋다"고만 말함 [L313]. SiD, GAN은 DMD 대신 쓴 다른 분포 매칭 목적함수라는 것이 슬라이드 캡션 ("different distribution matching objectives")이며, 강의에서 자세히 다루지 않음. 캡션은 또 "Self Forcing works well with all different distribution matching objectives and consistently outperforms alternative training approaches."라고 쓴다.
- 읽는 법 (일): 같은 DMD를 쓰는 줄끼리 비교하면 (DF+DMD, TF+DMD, SF+DMD) **학습 방식(조건을 무엇으로 주는가)만의 효과**를 볼 수 있다. frame-wise에서 78.12 / 80.56 / 84.26으로 SF가 가장 높다. 또 SF의 세 목적함수(DMD/SiD/GAN)는 모두 DF, TF + DMD보다 높아, 이득이 특정 목적함수 때문만은 아님을 시사한다 (표 기반 해석).
- 주의: "many-step TF"(80.34, frame-wise)가 "few-step TF + DMD"(78.12)보다 높은 등, DMD를 쓴다고 항상 좋아지는 것은 아니다. 교수가 말한 결론은 "Self Forcing + DMD가 제일 좋다"까지이다.

**스스로 점검 (10절)**

- Q1. Self Forcing chunk-wise와 frame-wise의 throughput 비율은?
  A1. 17.0 / 8.9 = 약 1.9배 (3배가 아닌 이유는 교수가 "다른 요인들"이라고만 말함).
- Q2. latency는 어느 쪽이 더 낮은가? 왜 그런가?
  A2. frame-wise(0.45 s)가 chunk-wise(0.69 s)보다 낮다. chunk는 3프레임을 한 번에 만들어야 해서 첫 결과까지 더 걸린다 [L290-299].
- Q3. CausVid와 SF chunk-wise의 속도와 화질 차이는?
  A3. 속도는 동일(17.0 FPS, 0.69 s), Total은 81.20 -> 84.31.
- Q4. 슬라이드 30의 "x150 slow"는 무엇에 대한 150배인가?
  A4. 슬라이드에는 SkyReels-V2 행 옆에 적혀 있을 뿐 기준이 밝혀져 있지 않고 교수도 설명하지 않았다.
- Q5. ablation에서 frame-wise 기준 가장 높은 행은?
  A5. Self Forcing (DMD), Total 84.26.

---

## 11. 응용과 후속 연구 [p.33-36, L315-333]

- Self-forcing은 월드 모델용으로 설명했으나 "웬만한 비디오 모델에 이걸 다 합쳐서 쓸 수 있습니다" [L315]. **any-conditional DiT -> real-time streaming model** [p.33].
- 조건 예: track, depth, skeleton, bbox, audio-to-video, inpainting 등 [p.33, L316-318].

![p.34 MotionStream](figures_hi/07_p34.png)

- **MotionStream** = MotionPrompting + self-forcing style score distillation [p.34]. 슬라이드 34 이미지: 얼굴 영상 위에 분홍 점(고정점)과 초록 점(움직일 점)을 찍어 입이 벌어지는 결과를 얻는 데모 썸네일, 문구 "CONTROL AI VIDEOS REAL-TIME!". 핑크 = 고정점, 초록 = 움직일 점. 이미지에서 물체를 이렇게 움직여 달라고 그려서 제어하는 Motion Prompting을 "리얼 타임으로 하기 위해서 셀프 포싱을 썼더니 이런 게 된다" [L319-325].

![p.35 Self-forcing 이후: 후속 논문 비교 그림](figures_hi/07_p35.png)

**슬라이드 35 읽기 (슬라이드 이미지)**: 제목 "Self-forcing 이후...", 부제 "Comparison results in [Pack Forcing], [Self forcing] 은 forcing 류 초기논문!". 서핑 수달 비디오를 t=0~120s 7시점으로 보여 주는 행 6개: CausVid, SelfForcing(빨간 박스), LongLive, Rolling Forcing, Deep Forcing, Pack Forcing. 위쪽 두 행(CausVid, SelfForcing)은 후반부에 색이 변하거나 화면이 심하게 깨지고, 아래쪽 행들은 120초까지 장면이 유지된다.
- (추정) 슬라이드 16의 Model A/B/C 그림은 이 슬라이드의 수달 그림과 같은 계열(같은 프롬프트의 수달 서핑)이다. 슬라이드 16의 Model A와 B가 이 슬라이드의 CausVid와 SelfForcing 행과 모양이 같아 보이므로 A/B는 이 두 방법의 결과일 가능성이 있으나, 강의에서 확인된 것은 아니다. 교수는 이 슬라이드 부근에서 "DF가 이렇게 망한대요"라고 말했다 [L329] (교수가 DF라고 말했으나 슬라이드의 빨간 박스는 SelfForcing 행에 있다. 녹취 인식 오류 또는 말 실수 가능성이 있어 어느 방법을 가리키는지 확정하지 않는다).
- 의미 (일): 초기 Self Forcing도 120초 규모에서는 exposure bias형 열화가 남고, 후속 방법들이 이를 줄이려 했다는 맥락이다.

![p.36 Self-forcing 이후: 후속 논문 목록](figures_hi/07_p36.png)

- 슬라이드 36 이미지: 후속 논문 검색 결과 목록. 제목만 옮기면 Rolling Forcing, Memory Forcing, Reward Forcing, Deep Forcing, Light Forcing, Self-Forcing++, Context Forcing, Relax Forcing, Anchor Forcing, FloodDiffusion, Knot Forcing 등이다 (슬라이드 이미지).
- 후속: Rolling Forcing, Memory Forcing, Pack Forcing, ... "Self Forcing이 나온 지가 1년이 아직 안 됐는데 벌써 이렇게 많은 것들이 나왔습니다" [L328-333]. 교수: Self Forcing은 "초기 논문이라서 일단 이해를 하는 데 기반을 닦아드리는 정도로" 설명 [L330]. 후속 논문은 각자 읽을 것.

**스스로 점검 (11절)**

- Q1. Self Forcing 아이디어를 월드 모델 말고 어디에 쓸 수 있는가?
  A1. any-conditional DiT를 real-time streaming 모델로 바꾸는 데 (track, depth, skeleton, bbox, audio-to-video, inpainting 등) [p.33].
- Q2. MotionStream의 구성은?
  A2. MotionPrompting + self-forcing style score distillation [p.34].
- Q3. Self Forcing의 위치는?
  A3. forcing 계열의 초기 논문 (슬라이드 35 부제, 교수 발언 [L330]).

---

## 12. 교수 강조점 요약 (인용)

| 주제 | 인용 | 위치 |
|---|---|---|
| Forcing의 이유 | "트레이닝 때 하고 인퍼런스 때 하고 [다르면] 제대로 동작할 리가 없겠죠." | W8 L27 |
| 목표 | "양쪽에 좋은 점을 다 챙겨보자는 게 목표" | W8 L51 |
| 순서 | DiT로 먼저 통 학습 -> AR 능력 주입 (처음부터 AR 학습은 화질이 나쁨) | W8 L47-49 |
| TF 정의 | "훈련할 때 이전 프레임들 컨디션에 클린 그라운드 트루스 프레임을 넣는 게 티처 포싱" | W8 L84 |
| DF 차이 | "클린에서 노이지 여기 하나만 바뀌었는데" / "노이즈의 세기가 다릅니다" | W8 L99-100, L121 |
| TF 단점 | "트레이닝이 엄청 비효율적입니다" | W8 L148 |
| Exposure bias | "프레임이 가면 갈수록 점점 부서지는 거죠" | W8 L170 |
| SF | "자기가 만든 걸 포싱한다" | W8 L179 |
| KV cache | "추론할 때만 쓰이는 거" -> 학습/추론 mismatch | W8 L198, L209-213 |
| 결과 | 17 FPS, 레이턴시 0.69 vs 0.45 | W8 L287-298 |

---

## 13. 용어 정리

| 용어 | 뜻 |
|---|---|
| Forcing | 정답/노이즈/자기 출력 등 특정 입력을 모델에 "강제로" 조건으로 넣어 학습하는 방식. 비디오 DiT를 AR로 만드는 일군의 방법 |
| Autoregressive (AR) | 이전 출력을 다음 입력으로 쓰며 순차 생성 |
| DiT | Diffusion Transformer. 통으로 모든 프레임을 한 번에 denoise [p.7] |
| Causal attention | 과거->미래 방향으로만 attend하도록 마스크 |
| Teacher Forcing | 학습 시 조건으로 clean GT를 투입 |
| Diffusion Forcing | 학습 시 조건으로 프레임별 독립 노이즈를 입힌 GT를 투입 |
| Self Forcing | 학습 시 모델 자신의 생성물을 조건으로 사용 |
| Self-rollout | 자기 출력을 입력으로 이어 굴려 시퀀스 전체를 생성 |
| Exposure bias | GT로 학습하고 자기 출력으로 추론하는 불일치로 인한 오차 누적 |
| KV cache | 이전 토큰의 Key/Value를 저장해 재사용 (추론용) |
| Rolling KV cache | 슬라이딩 윈도우에서 오래된 KV를 evict하며 재계산 없이 유지 |
| SNR | Signal-to-Noise Ratio. Low = 노이즈 많음 [p.21] |
| DMD | Distribution Matching Distillation (SF 학습의 loss로 사용) [p.27, 32] |
| Frame-wise / Chunk-wise | 한 번에 1프레임 / 3프레임 묶음으로 AR 생성 [p.27] |
| Throughput / Latency | 초당 생성 프레임 수 / 첫 결과(한 번 생성)까지 걸리는 시간 |
| VBench | 비디오 생성 평가 벤치마크 (Total / Quality / Semantic 점수) [p.28] |
| Post-training | 사전 학습 후 AR로 바꾸기 위한 추가 학습 [L185-187] |
| Flash Attention | self-attention 계산을 효율화하는 구현. 복잡한 마스크에서는 효율이 떨어진다고 교수가 말함 [L228-231] |
| Sliding window | 최근 L개 프레임만 유지하며 윈도우를 이동 (8절) |

---

## 14. 이 덱의 시험 관련 정보와 요약 (근거 있는 것만)

### 14.1 시험 공지 (녹취 말미, W8 L337-364)

![p.37 8주차 == 중간고사](figures_hi/07_p37.png)

**슬라이드 37 (슬라이드 이미지)**: "8주차 == 중간고사 / cheetsheet A4 앞뒤 1장 / 퀴즈와 비슷한 유형 / 9:15pm 이후 퇴실 가능 && 입실 불가".

- **주석 (L 수정)**: 슬라이드 37은 "8주차"에 시험이 있다고 적었지만, 교수는 이 8주차 수업 끝에서 "**다음 주에는** 중간고사를 보려고 합니다"라고 말했다 [L337]. 두 표현은 서로 어긋나며 (슬라이드가 시험 주차를 "8주차"로 적은 것과 교수의 "다음 주"), 녹취만으로 해소되지 않는다. 어느 쪽이든 아래 (W9 L19) 때문에 실제 중간고사는 열리지 않았다.
- 교수 발언 (강의): "다음 주에는 중간고사를 보려고 합니다. 요즘은 외우는 시대가 아니기 때문에 치트 시트를 만들어 오실 수 있고요. A4 앞뒤 한 장 가능하고 인쇄 아니고 손글씨로 할 겁니다. 그리고 손글씨도 복사해 오시면 안 됩니다." [L337-340]
- "퀴즈 때 보시면 막 외워야 하는 느낌의 문제는 아니었죠. 이해를 했으면 충분히 풀 수 있는 그런 유형" [L340-341].
- "9시 15분 이후 퇴실 가능으로 설정할 건데 퇴실 이후에 누가 들어오시면 문제 유출 등등의 문제가 있기 때문에 그때부터 입실 불가" [L341-343].
- **범위 (L 수정)**: 교수는 "범위는 어떻게 해야 되나 오늘 한 것까지 전부 ..."라고 **질문 형태**로 말했고 (전사 훼손, 이후 문장이 "퀴즈 이후에 얘기를 기대 시킬까요?"로 불명확) 학생들의 응답도 확인되지 않는다 [L348-358]. 따라서 "오늘 한 것까지 전부"는 **확정된 범위가 아니라 교수의 제안/질문**으로만 읽어야 한다.
- **성적 비율 (미확정)**: "퀴즈 30, 중간 30, 기말 30 이러면 괜찮겠죠?" [L360] (CLOVA 전사 "퀴즈가 20이죠 30이군요"에서 보정). 이것도 **의견을 묻는 질문형** 발언이고, 이 비율은 확정 발표로 확인되지 않는다. 중간고사가 취소되었으므로 이 비율이 그대로 유지되는지는 이 덱 자료만으로 **미해결**이다. (합계 90이므로 나머지 10 항목은 녹취에 없음, 일.)
- **후속 변경 (강의)**: Week9 녹취에서 "저번 시간에 원래 여러분들 중간고사를 보겠다고 드렸었는데 ... 설문조사 해보니까 아니었구나 했고 그래서 오늘은 수업을 합니다" [W9 L19]. **중간고사는 실시되지 않았다.** 이어서 "원래 계획대로라면 퀴즈를 같이 볼 계획이었는데 오늘 못 오시는 분들이 되게 많더라고요. 그래서 다음 주로" 미뤘다 (퀴즈 2를 W10으로 연기).
- **퀴즈 2 실시 (강의)**: Week10 녹취에서 "오늘 퀴즈 보고 수업 들으시느라 고생하셨고"라고 말해 퀴즈가 W10에 실제로 실시되었음을 알 수 있다 [W10 L505].
- 기말고사는 15주차 예정이라고 W11에서 언급됨 [W11 L539] (이 덱 범위와는 직접 관련 없음).
- 퀴즈 2의 범위에 이 장(forcing)이 포함되는지를 명시한 발언은 이 덱의 녹취에는 없다. W9 L25-26의 흐름 정리(전사 훼손)에서 "월드 모델 ... 월드 모델의 막바지로서 피지컬 AI"로 이어지는 점으로 보아 월드 모델 계열이 후반 범위일 가능성은 있으나 (추정), 확정되지 않았다.

### 14.2 개념 체크리스트 (교수가 강조한 순서)
1. **왜 forcing인가**: DiT는 통 생성이라 학습=통, 추론=통으로 일치. 월드 모델은 추론이 AR이라 mismatch. DiT 화질 + AR 스트리밍을 둘 다 얻으려는 목적.
2. **TF 정의/단점**: 학습 조건 = clean GT, 프레임당 한 번만 학습(비효율), exposure bias.
3. **DF 정의/차이**: 조건 = noisy GT, 프레임마다 독립 타임스텝, 병렬 학습 가능. 단, 여전히 GT 기반이라 exposure bias 유지.
4. **Exposure bias 정의**: GT로 학습, 자기 출력으로 추론 -> 오차 누적(error accumulation).
5. **SF 두 가지 핵심**: (i) 자기 출력으로 학습(self-rollout, post-training), (ii) 학습 중 KV cache 사용 -> 마스크 불필요, Flash Attention 호환.
6. **KV cache**: 이전 토큰 K,V 재사용, 원래 추론 전용 -> 학습/추론 mismatch를 SF가 학습에도 도입해 해소.
7. **Holistic loss**: 프레임별 loss가 아니라 전체 비디오 분포를 맞춘다 (DMD).
8. **Rolling KV cache 복잡도**: O(TL^2) -> O(L^2+TL) -> O(TL), 재계산 제거. (세부 동작은 교수도 설명 안 함)
9. **프레임 vs 청크**: chunk-wise(3프레임)는 throughput 17 vs 8.9 FPS(약 2배), latency 0.69 vs 0.45로 소폭 증가. 3배가 아닌 이유는 다른 요인.
10. **Ablation 결론**: Self Forcing + DMD가 최고.
11. **응용**: any-conditional DiT -> real-time streaming. MotionStream = MotionPrompting + self-forcing style score distillation.

### 14.3 시험 형태에 대해 근거가 있는 것
- 교수는 "퀴즈 때 보시면 막 외워야 하는 느낌의 문제는 아니었죠. 이해를 했으면 충분히 풀 수 있는 그런 유형" [L340-341]이라고 했고, 슬라이드 37도 "퀴즈와 비슷한 유형"이라고 적었다. 따라서 위 개념을 자기 말로 설명할 수 있는지가 관건이다. (원본의 "예상 문제 유형" 목록과 "시험 단골/암기"류 표현은 녹취에 근거가 없어 삭제했다. 아래 14.5 연습 문제는 학습용 자가 점검이며 출제 예측이 아니다.)

### 14.4 헷갈리기 쉬운 점
- DF의 t는 프레임 인덱스가 아니라 **denoising timestep** [L105].
- 슬라이드 14의 축은 아래->위로 그려졌지만 **생성은 위->아래(노이즈->clean)** [L127-129].
- KV cache는 원래 **추론 전용**; Self Forcing만 학습에도 도입 [p.19-21].
- Self Forcing은 처음부터 하는 학습이 아니라 **post-training** [L185-187].
- 슬라이드 복잡도의 T는 denoising step 수, L은 윈도우 크기이며 전체 프레임 수가 아니다 [p.26 범례].
- "x150 slow"는 SkyReels-V2 행 옆 라벨이며 기준 불명 (10.1절).
- 슬라이드 37의 "8주차 == 중간고사"는 실제로 실시되지 않았다 (14.1절).

### 14.5 종합 자가 점검 (학습용)

- Q1. TF -> DF -> SF 순서로 "조건 프레임에 들어가는 것"을 말하라.
  A1. clean GT -> noisy GT(프레임별 독립 t) -> 모델이 직접 만든 프레임.
- Q2. 5프레임 예에서 DF의 노이즈 레벨이 (130, 870, 400, 20, 660)이면 TF에서는?
  A2. (0, 0, 0, 0, 600) 처럼 과거는 clean, 마지막 프레임만 노이즈 (4.4절 가상값).
- Q3. exposure bias가 SF에서 줄어드는 이유는?
  A3. 학습 중에도 모델 자신의 (오차가 섞인) 출력을 조건으로 쓰므로 학습 분포와 추론 분포가 같아진다.
- Q4. KV cache 없이 100프레임 AR이면 과거 K,V 재계산은 누적 몇 번 (7.2절 모형)?
  A4. 100 x 99 / 2 = 4950.
- Q5. T=4, L=3일 때 세 윈도우 방식의 값은?
  A5. 36, 21, 12.
- Q6. 슬라이드 28에서 Wan2.1 대비 SF(chunk-wise)의 latency 비는?
  A6. 103 / 0.69 = 약 149배. (이 값이 슬라이드 30의 "x150"과 같은 비교라는 근거는 없다.)
- Q7. 중간고사는 실시되었는가?
  A7. 아니오. W9 L19에서 실시하지 않는다고 밝혔다.
