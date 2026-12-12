## 한 장 요약

### 이 장의 한 문장

VLA는 "이미지와 지시 글을 보고 로봇 행동(action) chunk를 내는 모델"이다. 이 장은 이 모델이 아래 순서로 바뀌어 가는 이야기다. OpenVLA는 행동을 토큰(낱개 조각)으로 내고 7B 전체를 fine-tuning한다. pi0는 별개 가중치(weights)를 가진 작은 flow expert를 두고 공동 attention과 KV cache를 쓴다. WAM은 미래 영상까지 함께 모델링한다. Fast-WAM은 영상을 학습(training) 때만 쓰고 추론(inference)에서는 행동만 낸다. ImageWAM은 영상 대신 이미지 편집 backbone을 쓴다. 슬라이드 p37이 적은 교수의 소감 1은 "이득은 대부분 학습 때의 영상 co-training에서 온다"(동의가 됨)이고, 소감 2(추론 때 영상을 같이 생성하는지의 차이)에 대해서는 교수가 "아직 잘 모르겠다"고 했다.

### 핵심 개념 표

| 개념 | 한 줄 |
|---|---|
| 정책(policy) $\pi(a\mid o,l)$ | 관측(observation)과 지시에서 행동(action)을 내는 함수. VLA가 이것을 거대 신경망으로 만든다 |
| 관측(observation) | 다중 카메라 이미지 + 관절 상태 + 지시 글 |
| 행동(action) | 관절 목표 각도 또는 손끝 변화량 + 그리퍼(gripper). 로봇마다 차원이 다름 |
| 모방 학습(BC) | 시연의 (관측(observation), 행동(action))을 지도 학습(training). 오차 누적과 다봉성이 약점 |
| 행동 토큰화(action tokenization) | 256 bin(OpenVLA/RT-2), 압축(FAST: DCT + BPE) |
| action chunking | H개 행동(action)을 한 번에. 결정 횟수 감소, 느린 모델의 추론(inference) 숨김 |
| flow matching | 노이즈에서 행동(action)으로 가는 속도장(velocity field)을 학습(training), Euler 10 step. 다봉성 처리 |
| 가중치(weights) 분리(mixture) | 토큰 종류별로 가중치 두 벌, attention만 공유 (pi0, MoT) |
| blockwise causal mask | 블록 안 양방향, 앞 블록만 볼 수 있음 (pi0) |
| KV cache | 바뀌지 않는 prefix의 K/V를 한 번만 계산 |
| WAM | 미래 관측(observation)과 행동(action)을 함께 다루는 모델 |
| IDM | 두 장면 사이를 잇는 행동(action)을 역산 |
| Fast-WAM | joint training + action-only inference, 학습(training)-추론(inference) 일치용 mask |
| embodied PT | 비디오 백본을 대규모 로봇 데이터로 재학습(retraining) |

### 모델 한 줄 비교

| 모델 | 행동(action) | 가중치(weights) | 추론(inference) | 강조 | 희생 |
|---|---|---|---|---|---|
| OpenVLA | 이산 토큰 7개 | LLM 하나 | 토큰 순차 | 단순, LLM 도구 재사용 | 속도(6 Hz), chunk 불가, 해상도 |
| pi0 | 연속 flow, chunk 50 | VLM + expert | prefix 1 + expert 10 | 고빈도 숙련 작업, 깊은 조건화 | 두 부분 구조, 10 step |
| LingBot-VA | 연속 flow | 영상/행동(action) 두 stream | 영상 부분 + 행동 10, 비동기 | 긴 horizon 기억, 인과성 | 느림, 복잡 |
| Fast-WAM | 연속 flow | Video DiT + Action DiT | f0 1 + 행동(action) 10 | 지연 190 ms, 영상 prior | 미래 foresight 없음 |
| ImageWAM | 연속 flow | 편집 backbone + expert | 편집 1 step + 행동(action) | 가벼움, 지시-변화 접지 | 경로 정보, 백본 의존 |

### 가장 중요한 숫자

| 항목 | 값 | 출처 |
|---|---|---|
| OpenVLA 학습(training)/속도 | 970k 궤적, A100 64장 x 14일, 6 Hz | OpenVLA |
| OpenVLA 비전 인코더(vision encoder) freeze | 80.0% 대 46.7% | OpenVLA |
| pi0 크기 | 3.3B (3B VLM + 300M expert), H=50, 10 step | pi0 |
| pi0 추론(inference) | 14 + 32 + 27 = 73 ms (RTX 4090) | pi0 |
| FAST 토큰 수 | 700 → 53 (14차원 50 Hz 1 s) | FAST |
| Fast-WAM | 6B, h=32, 190 ms, LIBERO 97.6, RoboTwin 91.8 | Fast-WAM |
| 영상 co-training 효과 | 97.6 → 93.5, 91.8 → 83.8 | Fast-WAM |
| 지연 비율 | IDM 810 / Fast-WAM 190 = 4.26배 | Fast-WAM Fig. 4 |
| ImageWAM | RoboTwin 93.38, 지연 263 ms (A6000), FastWAM-IDM 대비 1/4, 1/6 | ImageWAM |

---

## 시험 대비 총정리

> 필자가 정리한 공부 안내이며 교수가 공지한 시험 범위가 아니다.

이 절은 이 장 안에 이미 있는 슬라이드, 논문, 계산만으로 만든 복습용 정리다. 시험이나 퀴즈에 대해 강의에서 실제로 무슨 말이 나왔는지는 부록의 `시험·퀴즈 관련 강의 언급`에 적어 두었다. 거기서 알 수 있는 것은 "전사에서 평가나 범위에 대한 말을 찾지 못했다"까지다. 전사가 끝에서 잘렸을 수 있으니 "말하지 않았다"의 증거도 못 된다. 그러니 아래의 한 쪽 요약, 예상 질문, 연습 문제는 모두 필자가 고른 것이고 어디가 나온다는 뜻이 아니다. 바로 뒤의 `## 시험 대비: 핵심 용어와 서술`에는 영어-한글 용어 대응표와 서술형 5문항(VLM에서 VLA로, 행동 복제, OpenVLA 대 pi0의 행동 생성, 공동 학습 대 공동 생성, chunking과 폐루프)이 이미 있다. 그래서 아래 문항은 그것과 겹치지 않게 다른 각도(숫자, 그림 읽기, 한계)로 만들었다. 본문 9.12절의 종합 확인 문제 15개도 함께 풀어 보면 좋다.

### 한 쪽 요약

**정의와 학습.** VLA(vision-language-action model)는 카메라 이미지, 지시 글, 로봇 상태를 받아 로봇이 실행할 **행동(action) chunk**를 내는 모델이다. chunk는 관절 목표 각도나 손끝 변화량과 그리퍼(집게) 값을 담은 숫자 벡터를 여러 시점 줄지어 놓은 것이다. 정책 $\pi(a\mid o,l)$("이런 장면과 지시에서는 이런 행동을 한다"는 규칙)를 거대 신경망으로 만든 것이다. 학습은 대개 모방 학습(behavior cloning)이다. 시연에서 뽑은 (관측, 행동) 쌍을 정답으로 삼아 지도 학습한다. 약점은 둘이다. 하나는 작은 오차가 쌓여 시연에 없던 상태로 벗어나는 **오차 누적**이다. 다른 하나는 같은 상황에 정답이 여럿일 때 MSE가 평균으로 수렴하는 **다봉성** 문제다. 예를 들어 장애물 앞에서 왼쪽(-1)도 오른쪽(+1)도 정답이면 평균 0, 곧 장애물을 향한 직진이 나온다.

**행동을 내는 두 갈래.** (1) 이산 토큰: 숫자를 칸으로 나눠 칸 번호를 글자처럼 쓴다. 각 차원의 범위(1~99 분위수)를 256개 구간으로 나눠 구간 번호를 토큰으로 쓰고, 되돌릴 때(복호)는 구간 중앙값을 쓴다. OpenVLA는 어휘 끝의 덜 쓰는 256개 토큰을 행동 bin으로 덮어쓴다. FAST(DCT + BPE)는 14차원 50 Hz 1초를 700토큰에서 53토큰으로 줄인다. (2) 연속 생성: 노이즈에서 행동까지 가는 속도를 배워 연속 값을 그대로 낸다. flow matching은 정답 행동 $A$와 노이즈 $\epsilon$을 섞은 $A^\tau=\tau A+(1-\tau)\epsilon$에서 정답 속도 $A-\epsilon$을 맞히도록 배운다($\mathcal L=\|v_\theta-(A-\epsilon)\|^2$, pi0 규약은 $\tau=0$이 노이즈). 추론은 노이즈에서 출발해 Euler 10 step을 걸어 행동에 도착한다. 이 방식은 다봉 분포를 다룰 수 있다.

| 모델 | 핵심 구조 | 핵심 숫자 | 한 문장 이유 |
|---|---|---|---|
| OpenVLA (p12) | Prismatic-7B(Llama 2 + SigLIP/DINOv2) 통째로 fine-tuning, 행동 토큰 7개를 순차 디코딩, chunk 없음 | 97만 궤적, A100 64장 x 14일, 약 6 Hz, 비전 인코더 학습 80.0 대 freeze 46.7 | LLM 도구를 그대로 쓰는 가장 단순한 VLA. 대신 느리고 고빈도 과제에 못 쓴다 |
| pi0 (p13-p16) | PaliGemma 3B + 행동 expert 300M(가중치 별개, attention 공동), blockwise causal mask, flow 10 step | 총 3.3B, H=50(16-25개 실행), 73 ms(14 + 32 + 27, RTX 4090) | 연속 chunk로 50 Hz 숙련 작업. prefix는 뒤를 못 보게 해 KV cache를 쓴다 |
| WAM (p17-p25) | 미래 관측과 행동을 함께 모델링. Joint(함께 생성), IDM(미래 영상을 먼저 만들고 행동 역산), LingBot-VA(인과적 영상-행동 교차) | LingBot-VA는 영상 3 step 후 행동 10 step, KV cache와 비동기 실행 | 미래를 그릴 줄 알면 행동도 잘 낼 것이라는 가설 |
| Fast-WAM (p26-p34) | 학습은 영상 + 행동 joint, 추론은 $f_0$ 한 번 통과 후 행동 10 step만. 5x5 mask로 행동이 미래 영상을 못 보게 함 | 6B(Wan2.2-5B + 1B), h=32, 190 ms, LIBERO 97.6, RoboTwin 91.8, 영상 co-train 제거 시 93.5와 83.8 | 이득은 대부분 학습 때의 영상 co-training. 추론 때 영상 상상은 필수가 아니다 |
| ImageWAM (p35-p36) | 영상 대신 이미지 편집 backbone의 K/V를 action expert가 읽음. 텍스트 tokenizer, LLM, VAE는 frozen | RoboTwin 93.38, 263 ms(A6000), FastWAM-IDM 대비 지연 1/4, FLOPs 1/6 | 가볍고 지시와 변화가 맞닿는 prior. 단 끝 프레임 하나라 경로 정보가 없다 |

**소감과 읽는 법.** 슬라이드 p37의 소감 1("joint-training이 test-time imagination보다 중요")은 슬라이드가 "동의가 됨"이라 적었다. 소감 2(추론 때 영상을 같이 만드는지의 차이)는 교수가 "아직 잘 모르겠다"고 했다. 지연과 성공률 숫자는 논문마다 조건이 다르다. GPU(RTX 4090, RTX 5090D V2, A6000), 사전학습 여부, 시뮬레이션인지 실제 로봇인지가 제각각이어서 직접 비교하지 않는다. 새 논문을 읽을 때는 9.11절의 열 질문(행동 표현, chunk, 토큰 열, mask, 가중치 벌 수, 글의 경로, freeze, 추론 반복, 사전학습, 평가 조건)을 하나씩 채워 간다.

### 꼭 구분할 것

**표 1. 행동을 내는 세 방식**

| | binning 토큰 (OpenVLA) | FAST 압축 토큰 | 연속 flow (pi0) |
|---|---|---|---|
| 출력 | 행동 1개 = 토큰 7개(구간 번호), 순차 디코딩 | DCT + BPE로 압축한 토큰 열(14차원 50 Hz 1초에 700에서 53토큰) | 행동 chunk 50개(연속 벡터), 노이즈에서 10 step |
| 손실 | 행동 토큰 위치의 cross-entropy | 같은 다음 토큰 예측 | 속도 회귀 $\|v_\theta-(A-\epsilon)\|^2$ |
| 강조 | LLM의 head, 손실, 서빙 도구를 그대로 재사용, 구조 단순 | chunk를 토큰으로 낼 때 토큰 수 절감 | 정밀하고 매끄러운 고빈도 chunk, 다봉성 |
| 희생 | 해상도(256칸 분류), 순차 속도, chunk | 토큰 방식이라 pi0 flow(73 ms)보다 느림(pi0-FAST는 1초 chunk에 약 750 ms, RTX 4090) | LLM 어휘와 분리됨, 추론에서 10번 반복 |
| 어디서 깨지나 | 50 Hz 양팔 제어: 167 ms x 50 = 약 8.35초 | 같은 GPU에서 flow expert보다 지연이 큼 | 작은 일을 10번 돌 때의 고정 비용(추정) |

**표 2. 누가 누구를 못 보는가 (mask)**

| | OpenVLA | pi0 | Fast-WAM (학습) |
|---|---|---|---|
| 모양 | causal(전 구간) | blockwise causal: [이미지, 글] / [상태] / [행동], 블록 안 양방향 | 5x5 구조화: $f_0$는 자기만, 행동은 $f_0$와 행동끼리 |
| 빈칸의 뜻 | 이미지 행이 글 열을 못 봄: 이미지 표현이 지시를 보고 안 바뀜 | prefix가 뒤를 못 봄: VLM 입력 분포 보존 + KV cache | 행동 행 x 미래 영상 열이 비어 있음: 추론 때 미래 영상이 없는 것과 맞춤 |
| 글이 들어가는 곳 | 같은 토큰 열(이미지 뒤, 행동 앞) | VLM prefix 안, 이미지와 양방향 | T5 cross-attention(모든 토큰 그룹) |
| 계산 단서 | 열: BOS + 이미지 256 + 글 + 행동 7 + EOS | 허용 칸 663,683/703,921 = 94.3%(839토큰) | 허용 칸 학습 13/25, 추론 7/9 |

**표 3. WAM의 세 모양과 Fast-WAM의 위치** (Fast-WAM 논문의 같은 구현 틀 변형, 같은 GPU)

| | Joint | IDM형 | Fast-WAM |
|---|---|---|---|
| 학습 | 영상 + 행동 joint | 영상 + 행동 joint | 영상 + 행동 joint (같음) |
| 추론 | 영상과 행동을 함께 생성 | 미래 영상을 먼저 10 step 만든 뒤 그 K/V로 행동 | $f_0$ 한 번 통과, 행동 10 step만. 영상은 만들지 않음 |
| 지연 | 580 ms (3.05배) | 810 ms (4.26배) | 190 ms |
| LIBERO / RoboTwin | 98.5 / 90.6 | 98.0 / 91.3 | 97.6 / 91.8 |
| 읽을 점 | 영상 foresight를 쓰는 변형과 안 쓰는 변형의 성능 차이가 작음. 단 LIBERO는 천장(약 98%)에 가까움 | 학습 때 정답 미래 영상을 읽고 추론 때 만든 영상을 읽는 불일치 위험(노이즈 증강으로 완화) | 영상 co-training을 빼면 93.5와 83.8로 크게 떨어짐 |

**표 4. 사전학습의 종류가 주는 것**

| 종류 | 본 것 | 얻는 것 | 이 장의 증거 |
|---|---|---|---|
| VLM (이미지-글) | 정지 이미지 + 설명 | 물체 이름, 의미, 지시 이해 | pi0-small(VLM 없음)은 지시 따르기에서 열세 |
| 비디오 모델 (Wan2.2) | 일반 영상 | 움직임, 접촉, 시간적 일관성의 prior | Fast-WAM은 로봇 사전학습 없이 높은 성능 |
| embodied PT | 대규모 로봇 데이터 | 구체적 로봇 동역학, 행동 분포 | LingBot-VA RoboTwin Easy 80.6 에서 92.9, Motus 77.3 에서 87.8 |
| 이미지 편집 모델 | 소스 + 지시 에서 변환 이미지 | "지시에 따른 변화" prior | ImageWAM 백본에 따라 LIBERO-Plus 71.2-83.1 |

### 예상 질문과 모범 답안

**Q1. (정의, 필자 예상) 행동 binning이란 무엇이고, 범위를 min-max가 아니라 1~99 분위수로 잡는 이유는?**
각 행동 차원의 범위를 256개 구간으로 균등하게 나누고, 연속 값이 속한 구간의 번호(0-255)를 그 차원의 토큰으로 삼는다. 복호는 구간 중앙값이라 오차는 구간 너비의 절반 이하다. 예를 들어 위치 성분의 범위를 $[-0.03,0.03]$ m로 두면 구간 너비가 $0.06/256=0.234$ mm이고 $a=0.0123$ m는 180번 구간, 복호값은 $0.0123047$ m다. 데이터에 이상치가 섞이면 min-max 범위가 넓어져 구간 너비가 거칠어지는데(본문 토이: 이상치 3개가 섞이면 min-max는 2.27 mm, 1~99 분위수는 0.15 mm를 유지, 약 15배 차이) 분위수는 이를 피하므로 OpenVLA는 분위수를 쓴다. OpenVLA는 어휘의 마지막 256개 토큰을 이 bin으로 덮어쓰고 행동 토큰 위치에서만 cross-entropy를 계산한다. (→ 기초 4.2-4.3절, 3.5절, 슬라이드 p12)

**Q2. (이유, 필자 예상) VLM 연구는 보통 비전 인코더를 얼리는데, OpenVLA는 왜 같이 학습하는가?**
OpenVLA 논문의 비교(BridgeData V2 평가)에서 비전 인코더를 학습시키면 평균 성공률이 80.0%, 얼리면 46.7%였다. 논문의 설명은 VLM이 사전학습에서 배운 특징이 "무엇인가"에는 좋지만 "로봇이 어디를 어떻게 집는가"라는 세밀한 위치 정보까지는 담지 못한다는 것이다. 그래서 VLA에서는 얼리면 크게 손해다. 대가로 웹 이미지 지식 일부를 잊을 위험이 있다(추정). 비전 인코더가 SigLIP과 DINOv2를 함께 쓰는 것도 의미(SigLIP)와 공간(DINOv2)을 같이 얻으려는 선택이다. (→ 3.6절, 3.10절, 슬라이드 p12)

**Q3. (계산/추적, 필자 예상) OpenVLA는 왜 50 Hz 양팔 제어(ALOHA)에 쓰기 어려운가? 숫자로 보이라.**
OpenVLA는 호출 한 번에 행동 1개(7차원)를 낸다. 이미지 두 인코더, prefill, 행동 토큰 7개의 순차 디코딩을 합쳐 호출 하나가 약 167 ms(약 6 Hz)다. 50 Hz로 1초를 채우려면 50번 호출해야 하므로 167 ms x 50 = 약 8.35초가 걸린다(본문은 약 8.3초, 병목이 모델 호출이라는 가정). chunk를 토큰으로 내면 토큰 수가 $H$배가 되어 자기회귀 방식과 궁합이 나쁘다. 반대로 pi0는 73 ms에 행동 50개를 낸다. 논문(OpenVLA 6절)도 처리량이 낮아 50 Hz 제어는 어렵고 신뢰도가 보통 90% 미만이라고 한계를 적는다. (→ 3.7절, 3.8절, 3.14절, 슬라이드 p12)

**Q4. (그림 읽기, 필자 예상) pi0의 blockwise mask를 4개 토큰 토이(P, S, A1, A2)로 읽어라.**
행이 읽는 쪽(query), 열이 읽히는 쪽(key)이다. P(이미지와 글) 행은 P만 본다. S(상태) 행은 P와 자기 자신을 본다. 행동 토큰 A1, A2 행은 P, S, A1, A2를 모두 본다. 즉 앞 블록은 뒤 블록을 못 보고 블록 안은 양방향이다. 이유는 둘이다. (1) prefix가 새 입력(상태, 행동)을 보지 않으므로 사전학습된 PaliGemma의 입력 분포가 보존된다. (2) flow 10 step 동안 바뀌는 것은 행동 노이즈뿐이므로 prefix와 상태의 K/V를 한 번만 계산해 캐시할 수 있다. 실제 839토큰(788 + 1 + 50)에서 허용 칸은 94.3%다. 대가로 prefix 표현은 행동의 현재 상태에 반응해 바뀔 수 없다(행동 손실의 gradient가 K/V를 통해 VLM 가중치를 조정하는 것으로 간접 보완). (→ 4.6절, 4.7절, 슬라이드 p15-p16)

**Q5. (이유, 필자 예상) pi0가 VLM과 action expert의 가중치를 따로 두면서 attention만 공유하는 이유는?**
(1) 두 종류 토큰(이미지와 글의 의미 표현, 연속 행동)이 서로 다른 표현 공간을 쓴다. (2) VLM의 사전학습 표현을 행동 학습이 흐트러뜨리는 것을 줄인다(추정). (3) 행동 쪽을 작게(300M, FFN을 16384에서 4096으로) 만들어 10번 반복하는 비용을 줄인다. 두 부분은 별개 모델을 순서로 잇는 것이 아니라 하나의 transformer 안에서 층마다 attention으로 만난다. 행동 토큰은 18개 층 모두에서 prefix의 K/V를 읽으므로(깊이 방향 반복 조건화) 한 번만 읽는 cross-attention과 다르고, 행동 토큰끼리도 서로 읽는다. 또 이것은 입력마다 전문가를 고르는 sparse MoE가 아니라 토큰 종류로 고정된 두 벌이다. (→ 기초 7, 4.5절, 4.10절, 슬라이드 p14)

**Q6. (비교, 필자 예상) Joint, IDM형, Fast-WAM은 학습과 추론에서 영상을 어떻게 쓰는가? 지연은?**
세 방식 모두 학습에서는 영상과 행동을 함께 학습한다. 차이는 추론이다. Joint는 영상과 행동을 함께 생성하고(580 ms), IDM형은 미래 영상을 먼저 10 step 만든 뒤 그 K/V를 읽는 행동 모델이 역산한다(810 ms). Fast-WAM은 현재 프레임 $f_0$를 비디오 DiT에 한 번만 통과시켜 K/V를 저장하고 행동 DiT만 10 step 돌린다(190 ms). 같은 구현 틀과 같은 GPU(RTX 5090D V2)에서의 비교이며 원 논문 모델(LingBot-VA 등)의 직접 측정은 아니다. LIBERO 점수는 98.5, 98.0, 97.6으로 0.4-0.9점 차이라 이 벤치마크에서 추론 때의 영상 생성은 큰 이득이 없다. (→ 5.4-5.5절, 6.6절, 슬라이드 p19, p20, p30)

**Q7. (그림 읽기, 필자 예상) Fast-WAM의 5x5 학습 mask에서 빈 곳은 어디이고 왜 비워 두는가?**
열(key)과 행(query)은 $f_0$, $f_1$, $f_h$, $a_1$, $a_h$다. $f_0$ 행은 자기만 본다(1칸). $f_1$, $f_h$ 행은 $f_0$와 미래 영상끼리(3칸씩). $a_1$, $a_h$ 행은 $f_0$와 행동끼리(3칸씩)여서 합계 13/25칸이다. 빈 곳은 행동 행 x 미래 영상 열이다. 추론 때는 미래 영상이 없으므로, 학습 때 행동이 미래 영상을 읽으면 학습과 추론의 입력이 어긋난다. 학습 mask에서 미래 영상 열을 지우면 정확히 추론의 3x3 mask(허용 7/9)가 된다. 미래 영상은 행동이 못 보는 영상 branch에서 보조 손실로 gradient를 흘려 주는 역할만 한다. (→ 6.4절, 6.13절, 슬라이드 p29)

**Q8. (계산/숫자 읽기, 필자 예상) 슬라이드의 "x4 정도 더 빠르다"는 정확히 무엇에 대한 비율인가? 토큰 수 비와 지연 비가 다른 이유는?**
Fast-WAM 논문 Fig. 4의 같은 구현 틀 변형 비교다. IDM형 810 ms 대 190 ms는 4.26배이고, Joint 580 ms 대 190 ms는 3.05배다. 그러므로 "x4"는 IDM 대비에는 맞고 Joint 대비로는 약 3배다. 비디오 DiT를 지나는 토큰 수는 IDM형 17,280 토큰-패스 대 Fast-WAM 192로 90배(프레임당 192토큰은 LingBot-VA의 보고값을 빌린 추정)인데 지연은 4.26배에 그친다. 이유는 (추정) 행동 쪽 10 step이 두 방식에 모두 있고, VAE와 T5 같은 고정 비용이 있고, 작은 배치에서는 GPU가 계산이 아니라 메모리 읽기와 커널 호출에 묶이기 때문이다. (→ 6.6절, 6.13절 토이 B, 슬라이드 p30)

**Q9. (한계/실패 사례, 필자 예상) ImageWAM의 "지연 1/4, FLOPs 1/6"을 비판적으로 읽어라.**
ImageWAM 논문 Table 5(A6000) 기준으로 263 ms는 FastWAM-IDM(영상 rollout) 1081 ms의 0.243배(약 1/4), 9.72 TFLOPs는 63.65의 0.153배(약 1/6)다. 그러나 이미 최적화된 Fast-WAM(1 step 캐시) 302 ms와 비교하면 0.87배, FLOPs는 13.21 대비 0.74배로 이득이 훨씬 작고, prefix-only 설정에서는 194 ms(FastWAM) 대 198 ms(ImageWAM)로 이득이 없다. Fast-WAM 논문의 190 ms는 GPU가 달라 직접 비교할 수 없다. 성능도 백본에 좌우된다(LIBERO-Plus 71.2에서 83.1). 구조적 한계는 끝 프레임 하나만 목표로 삼아 중간 경로 정보가 없다는 점이다(필자 추정). (→ 7.2절, 7.3절, 슬라이드 p36)

**Q10. (비교, 필자 예상) 지시 글이 행동에 닿는 경로를 OpenVLA, pi0, Fast-WAM, ImageWAM에서 비교하라.**
OpenVLA는 글이 이미지 뒤, 행동 앞의 같은 토큰 열에 있어 행동은 글을 직접 읽지만 이미지 표현은 글을 못 본다(causal). pi0는 글과 이미지가 prefix에서 서로 양방향으로 본 뒤 expert가 매 층 그 K/V를 읽는다(글의 영향이 VLM 쪽에 집중). Fast-WAM과 LingBot-VA는 T5 글 임베딩(LingBot-VA는 frozen T5)을 모든 토큰 그룹이 cross-attention으로 읽는다(조건 입력 취급이며, 지시의 복잡한 의미 이해보다 시각 동역학에 무게가 있다는 것은 추정). ImageWAM은 frozen LLM이 만든 글 hidden state를 편집 backbone이 받아 "어디를 어떻게 바꿀지"로 구체화한다. 이 선택은 언어 능력은 보존하지만 로봇 데이터로 언어를 적응시키지는 않는다. (→ 9.2-9.3절, 슬라이드 p12-p13, p26-p29, p35)

**Q11. (한계, 필자 예상) 서로 다른 VLA 논문의 숫자를 비교할 때 교수가 먼저 확인하라고 한 것은 무엇이고, 이 장의 사례는?**
교수는 설정을 먼저 보라고 했다(CLOVA 41:41-43:02). 사전학습을 하는 설정인지, 어떤 데이터셋을 쓰는지, 성공 여부를 실제 로봇으로 쟀는지 시뮬레이션으로 쟀는지가 논문마다 달라 "좋다"의 원인이 설정일 수 있고, 비교는 동등한 기준에서 해야 한다는 취지다. 이 장의 사례는 (1) pi0 논문 환경(고빈도 양팔)에서 OpenVLA가 거의 0에 가깝게 나오는 것과 OpenVLA 논문에서 70.6%인 것, (2) 서로 다른 GPU의 지연 수치(RTX 4090, 5090D V2, A6000), (3) 같은 "P.T. 없음"이어도 이미지 편집 모델 자체가 대규모 사전학습된 점, (4) 실세계 과제가 1개(Fast-WAM) 또는 4개(ImageWAM)이고 로봇이 다른 점이다. (→ 9.6절, 9.4절, 7.3절, 3.9절)

### 자주 틀리는 포인트

- **"Action"은 능력이 아니라 숫자 벡터다.** VLA는 "셔츠를 접는다"고 글로 말해 주는 모델이 아니다. 그 동작을 이루는 숫자(예: 관절 14개의 목표 각도)를 내는 모델이다. "비전-언어-행동"은 할 수 있는 일을 늘어놓은 이름일 뿐이고, 계산 순서는 (이미지, 글)을 먼저 읽고 그다음 행동을 내는 것이다.
- **chunk는 고수준 계획이 아니다.** 큰 줄거리를 짠 계획이 아니라, 곧바로 이어서 보낼 수십 개의 저수준 제어 값이다. 예측한 $H$개를 끝까지 다 실행한다는 뜻도 아니다(pi0는 50개를 예측하고 16개 또는 25개만 실행한 뒤 다시 예측한다). chunk를 실행하는 동안에는 새 관측을 보지 않으므로 open-loop(보고 고치는 과정이 없는 방식)다.
- **모든 VLA가 같은 구조가 아니다.** 첫 갈림길은 행동을 토큰으로 낼지(OpenVLA) 연속 생성기로 낼지(pi0)다.
- **pi0의 mixture는 sparse MoE가 아니다.** 하나의 transformer 안에 가중치 두 벌이 있고, 어느 벌을 쓸지는 입력을 보고 고르는 것이 아니라 토큰 종류로 미리 정해져 있다. 별개의 VLM과 diffusion 모델을 이어 붙인 것도 아니다.
- **pi0의 VLM freeze 여부는 출처마다 다르다.** 교수는 수업에서 "얼려놓습니다"라고 말했다(CLOVA와 Whisper v2 일치). 슬라이드 p13은 pre-trained VLM이라고만 적고 freeze를 말하지 않는다. pi0 논문은 PaliGemma를 우리 데이터로 "더 학습한다"고 쓰고 freeze라는 말을 쓰지 않는다. 따라서 논문 기준 답은 "함께 학습"이고, 교수의 말은 별도로 적는 것이 안전하다.
- **KV cache는 결과를 바꾸지 않고 같은 값을 다시 계산하지 않을 뿐이다.** 다만 prefix가 뒤쪽 토큰을 읽으면 뒤가 바뀔 때 prefix 값도 달라진다. 그러니 저장해 둔 값을 믿으려면 prefix가 뒤를 보지 못하게 mask를 설계해야 한다.
- **WAM이 영상을 만들어 행동을 내는 것은 아니다.** Fast-WAM은 추론 때 영상을 만들지 않는다. 공동 학습(joint training, 학습 때 함께 배우기)과 공동 생성(joint generation, 추론 때 함께 만들기)은 서로 다른 설계 선택이다. 또 Fast-WAM이 모든 면에서 이기는 것도 아니어서 LingBot-VA(RoboTwin 92.2)에 0.4점 못 미친다.
- **"x4"와 "1/4, 1/6"은 기준이 있다.** x4는 같은 구현 틀의 IDM 변형 대비(Joint는 3.05배)이고, 1/4과 1/6은 영상 rollout 방식(FastWAM-IDM) 대비다.
- **시간 방향 규약이 논문마다 다르다.** 시간 눈금이 어느 쪽에서 시작하는지가 다르다. pi0와 LingBot-VA는 0이 노이즈이고 1이 데이터다. Fast-WAM과 ImageWAM은 0이 데이터이고 1이 노이즈이며, 타깃 속도의 부호도 반대다. 같은 직선 경로를 앞에서 읽느냐 뒤에서 읽느냐의 차이일 뿐이다.
- **교수의 말과 슬라이드 글자를 구분한다.** 슬라이드 p37의 "동의가 됨"은 슬라이드의 글이지 교수가 말로 한 것이 아니고, 교수의 "결국 cross-attention과 같다"는 근사다(행동 토큰끼리도 서로 읽는다). 교수가 Fast-WAM mask를 설명하며 한 "모든 프레임에 attend하지 않는다"는 f0 이외의 모든 프레임을 뜻한 것으로 읽는다(필자 해석).

### 직접 풀어 보기

**연습 1. (계산, binning)** 위치 성분 범위가 $[-0.03,0.03]$ m, 256 bin이다. (a) $\Delta y=-0.0041$ m의 토큰 번호와 복호값을 구하라. (b) 그리퍼는 범위 $[0,1]$이다. 값 1.0의 토큰 번호와 복호값은?
**풀이.** (a) 구간 너비는 $0.06/256=0.00023438$ m. $(−0.0041+0.03)/0.00023438=110.5$이므로 110번 구간이다. 복호는 중앙값 $-0.03+110.5\times0.00023438=-0.004102$ m(오차 약 2e-6). (b) 구간 너비는 $1/256=0.003906$이다. 1.0은 끝값이라 마지막 255번 구간에 들어가고 복호값은 $255.5/256=0.998047$이다(오차 약 1.95e-3). 본문 4.2절의 표와 같다.

**연습 2. (계산, flow matching)** $A=(0.5,-0.2)$, $\epsilon=(0.1,-0.4)$, $\tau=0.5$다. (a) $A^{\tau}$와 정답 속도 $u$를 구하라. (b) 모델이 $v=(0.2,0.2)$를 냈을 때 손실은? (c) 모델이 완벽($v=u$)할 때 노이즈에서 Euler 한 걸음($\delta=0.1$)을 가면 어디인가?
**풀이.** (a) $A^{0.5}=0.5A+0.5\epsilon=(0.25+0.05,\,-0.10-0.20)=(0.30,-0.30)$. $u=A-\epsilon=(0.4,0.2)$다. (b) $(0.2-0.4)^2+(0.2-0.2)^2=0.04$. (c) $x=\epsilon+0.1u=(0.1+0.04,\,-0.4+0.02)=(0.14,-0.38)$. 이것을 10번 하면 $(0.50,-0.20)=A$에 도착한다(본문 기초 6.2의 토이와 같은 값).

**연습 3. (계산, 지연 비와 점수)** (a) Fast-WAM 변형의 지연이 Joint 580, IDM 810, Fast-WAM 190 ms일 때 배수를 구하라. (b) ImageWAM이 263 ms, 9.72 TFLOPs이고 FastWAM-IDM이 1081 ms, 63.65 TFLOPs, Fast-WAM(1 step)이 302 ms일 때 세 비율은? (c) Fast-WAM의 LIBERO 네 묶음이 98.2, 100.0, 97.0, 95.2일 때 평균과, 평균 93.5의 w.o. video co-train과의 차이는?
**풀이.** (a) $580/190=3.05$, $810/190=4.26$. (b) 지연 $263/1081=0.243$(약 1/4), FLOPs $9.72/63.65=0.153$(약 1/6), Fast-WAM(1 step) 대비 지연 $263/302=0.87$. 같은 GPU가 아니면 직접 비교하지 않는다. (c) $(98.2+100+97.0+95.2)/4=97.6$, 차이는 $97.6-93.5=4.1$점이다.

**연습 4. (제어 시간 예산)** (a) OpenVLA가 호출 하나 167 ms에 행동 1개를 낸다면 50 Hz로 1초분을 모으는 시간은? (b) pi0가 73 ms에 50개를 내고 20 Hz 로봇은 16개, 50 Hz 로봇은 25개를 실행한 뒤 재추론한다. 실행 시간과 73 ms가 차지하는 비율은? (c) (일, 제어 주기 50 Hz 가정) Fast-WAM의 chunk 32개가 차지하는 시간과, 190 ms와 810 ms는 그 시간과 어떻게 비교되는가?
**풀이.** (a) $167\times50=8350$ ms, 약 8.35초(본문은 약 8.3초). (b) 20 Hz에서 16개는 0.8초라 $73/800=9.1\%$, 50 Hz에서 25개는 0.5초라 $73/500=14.6\%$(15% 미만)이므로 제어가 끊기지 않는다. (c) 32개는 $32/50=0.64$초다. 190 ms는 그 약 30%라 다음 호출을 미리 시작해 이으면 멈추지 않을 가능성이 높고, 810 ms는 0.64초보다 길어 호출이 실행보다 느려서 로봇이 기다린다. 그래서 LingBot-VA는 비동기 실행과 부분 denoise가 필요했다(제어 주기는 논문에 명시가 없어 가정이다).

**연습 5. (추적, 한 제어 주기)** (a) OpenVLA, pi0, Fast-WAM, Fast-WAM-IDM이 행동을 낼 때 큰 모델을 도는 횟수를 채워라. (b) pi0의 KV cache에 저장하는 크기를 구하라(prefix + 상태 789토큰, 18층, K와 V 각각 head 1개 x 차원 256, 16비트).
**풀이.** (a) OpenVLA: prefill 1번 후 행동 토큰 7번 순차 디코딩, 행동 1개. pi0: VLM prefix 1번(K/V 저장) + expert 10 step, 행동 50개. Fast-WAM: Video DiT 1번($f_0$, K/V 저장) + Action DiT 10 step, 행동 32개. Fast-WAM-IDM: 영상 10 step(미래 $f_1..f_8$) 후 그 K/V를 읽는 Action DiT 10 step. (b) 토큰 하나, 층 하나의 K와 V는 $2\times256=512$개 숫자다. $18\times789\times512=7.27\times10^6$개, 2바이트씩이면 약 14.5 MB다. 이 14.5 MB를 10 step 동안 읽기만 하면 되고, 행동 토큰 50개의 K/V는 매번 값이 달라 캐시하지 않는다.

## 시험 대비: 핵심 용어와 서술

이 표는 영어와 한글 중 어느 쪽으로 문제가 제시되어도 개념을 연결하기 위한 것이다. 모델 이름은 고유명칭으로 유지한다.

| 영어 용어 | 한글 용어 | 핵심 뜻 |
|---|---|---|
| vision-language-action model (VLA) | 비전-언어-행동 모델(vision-language-action model) | 시각 관측(observation)과 언어 지시 등을 받아 로봇 행동(action)을 예측하는 모델이다. |
| observation / proprioception | 관측(observation) / 고유수용 감각(proprioception) | 카메라와 상태 등 현재 입력 / 관절 위치 등 로봇 자신의 상태 정보다. |
| action / policy | 행동(action) / 정책(policy) | 로봇이 실행할 제어 명령 / 관측(observation)과 지시에서 행동을 선택하는 규칙 또는 모델이다. |
| end-effector / gripper | 말단 장치(end-effector) / 그리퍼(집게) | 로봇 팔 끝의 작업 도구 / 물체를 잡는 장치다. |
| imitation learning / behavior cloning (BC) | 모방 학습(imitation learning) / 행동 복제(behavior cloning) | 전문가 시연에서 행동(action)을 배우는 학습(training) / 관측(observation)-행동 쌍을 지도 학습하는 대표 방법이다. |
| compounding error | 누적 오차(compounding error) | 작은 행동(action) 오차가 상태를 바꾸어 이후 오차를 더 키우는 현상이다. |
| multimodality of actions | 행동(action)의 다봉성 | 같은 상황에서 서로 다른 여러 행동이 모두 타당할 수 있다는 성질이다. 멀티모달 입력과 구분한다. |
| action tokenization / binning | 행동 토큰화(action tokenization) / 구간화 | 행동(action)을 낱개 토큰(이산 토큰)으로 표현 / 연속 값을 구간으로 나누어 번호를 매긴다. |
| action chunking | 행동 묶음 예측(action chunking) | 미래 여러 시점의 행동(action)을 한 번에 예측한다. |
| receding-horizon control | 이동 지평 제어(receding-horizon control) | 예측된 행동 묶음(action chunk) 중 일부를 실행하고 다시 관측해 재계획한다. |
| closed-loop control | 폐루프 제어(closed-loop control) | 행동(action) 후 결과를 다시 관측하여 다음 행동에 반영한다. |
| flow matching / denoising | 흐름 정합(flow matching) / 잡음 제거 | 확률 경로(노이즈에서 데이터로 가는 길)의 속도장(velocity field)을 학습(training) / 잡음이 섞인 상태를 조금씩 데이터에 가깝게 바꾸는 과정이다. |
| action expert | 행동 전문가(action expert) | 행동(action) 생성만 전담하는 파라미터(parameter)를 가진 모듈이다. pi0에서는 VLM과 별도 가중치(weights)를 쓴다. |
| attention mask / KV cache | 어텐션 마스크(attention mask) / 키-값 캐시 | 토큰끼리 서로 볼 수 있는 범위를 제한 / 다시 쓸 키와 값을 저장해 같은 계산을 되풀이하지 않게 한다. |
| world model / world action model (WAM) | 세계 모델(world model) / 세계-행동(action) 모델 | 세상이 어떻게 변할지, 미래에 무엇이 보일지를 모델링 / 미래 장면 예측과 행동 모델링을 함께 한다. |
| inverse dynamics model (IDM) | 역동역학 모델(inverse dynamics model) | 두 관측(observation) 사이의 변화를 일으켰을 행동(action)을 거꾸로 추정한다. |
| forward dynamics model (FDM) | 순방향 동역학 모델(forward dynamics model) | 현재 상태와 행동(action)으로 다음 상태 또는 관측(observation)을 예측한다. |
| joint training / joint generation | 공동 학습(joint training) / 공동 생성(joint generation) | 여러 목표를 함께 학습(training) / 추론(inference) 시 여러 출력을 함께 생성한다. 서로 다른 설계 선택이다. |
| action-only inference | 행동(action)만 추론(inference) | 추론 시 미래 영상을 생성하지 않고 행동을 산출한다. |
| embodied pretraining | 체화 사전학습(embodied pretraining) | 로봇 등 물리적 상호작용 데이터를 이용하는 사전학습(pretraining)이다. 구체적인 데이터와 단계는 연구마다 확인해야 한다. |
| control frequency / latency | 제어 주파수(control frequency) / 지연 시간(latency) | 초당 제어 명령 횟수(Hz) / 요청부터 결과까지 걸린 시간이다. |
| benchmark / success rate | 벤치마크 / 성공률(success rate) | 비교를 위한 정해진 평가 과제와 절차 / 시도 중 성공한 비율이다. |

### 서술형 연습과 답안 예시

**1. VLM에서 VLA로 확장할 때 무엇이 달라지는가?** VLM은 이미지와 질문을 바탕으로 주로 언어 응답을 생성한다. VLA는 시각 관측(observation)과 언어 지시를 이용해 로봇이 실행할 행동(action)을 산출한다. 행동은 환경을 바꾸므로 예측 정확도뿐 아니라 제어 주기, 행동 표현, 실행 후 재관측도 중요하다.

**2. 행동 복제(behavior cloning)의 원리와 한계를 설명하라.** 행동 복제는 전문가가 남긴 관측(observation)-행동(action) 쌍으로 정책(policy)을 지도 학습한다. 실행 중 작은 오차가 쌓이면 시연에서 드물었던 상태에 도달하고 이후 오차가 더 커질 수 있다. 또한 한 상황에 가능한 행동이 여러 개일 때 단순 평균은 어느 행동으로도 적절하지 않을 수 있다.

**3. OpenVLA와 pi0의 행동(action) 생성 방식을 비교하라.** OpenVLA는 연속 행동값을 구간화해 행동 토큰으로 표현하고 언어 모델(language model)의 토큰 예측 방식으로 산출한다. pi0는 별도 행동 전문가(action expert)를 사용해 flow matching으로 연속 행동 묶음(action chunk)을 생성한다. 전자는 언어 모델의 토큰 생성 체계를 활용하고, 후자는 행동 전용 생성 모듈을 둔다는 점이 핵심이다.

**4. 공동 학습(joint training)과 공동 생성(joint generation)의 차이, Fast-WAM의 선택을 설명하라.** 공동 학습은 영상 예측과 행동(action) 예측 같은 목표를 학습(training) 단계에서 함께 사용하는 것이고, 공동 생성은 추론(inference) 단계에서 두 출력을 함께 만드는 것이다. Fast-WAM은 영상과 행동을 함께 학습하지만 추론 시에는 미래 영상을 생성하지 않고 행동을 만든다. 이를 통해 영상 학습에서 얻은 표현을 활용하면서 추론 비용을 줄이려 한다. 성능 차이의 원인은 데이터와 모델 등 평가 조건을 함께 통제해야 판단할 수 있다.

**5. 행동 묶음 예측(action chunking)과 폐루프 제어(closed-loop control)의 관계를 설명하라.** 모델이 여러 미래 행동(action)을 한 번에 예측하면 매 행동마다 모델을 호출하는 비용을 줄일 수 있다. 다만 예측 전체를 관측(observation) 없이 실행하면 환경 변화에 대응하기 어렵다. 따라서 일부 행동을 실행한 뒤 다시 관측하고 새 묶음을 예측하는 이동 지평 제어(receding-horizon control)를 사용할 수 있다.

## 용어집

- **action chunk (행동(action) chunk)**: 앞으로 할 행동 H개를 한 번에 예측해 묶은 것(action chunk).
- **action expert**: pi0에서 로봇 상태와 행동(action) 토큰만 맡아 처리하는 작은(300M) 전문가. VLM과는 가중치(weights)를 따로 쓴다.
- **attention mask**: 누가 누구를 볼 수 있는지 적은 0/1 표. 1이면 볼 수 있고 0이면 못 본다.
- **behavior cloning (BC)**: 시연의 (관측(observation), 행동(action)) 쌍을 정답으로 삼아 지도 학습(training)으로 따라 하는 모방 학습(imitation learning).
- **bin / binning**: 이어지는 숫자를 칸으로 나누고 칸 번호(토큰)로 바꾸는 것.
- **blockwise causal mask**: 토큰을 몇 덩어리(블록)로 묶어, 덩어리 안에서는 서로 보고 덩어리 사이에서는 앞 덩어리만 볼 수 있게 하는 mask (pi0).
- **CFG (classifier-free guidance)**: 지시를 준 때의 속도와 주지 않은 때의 속도를 $v=v_u+w(v_c-v_u)$로 섞어 지시를 더 따르게 하는 기법. $w=1$이면 guidance 없음.
- **closed loop (닫힌 루프)**: 행동(action)하면 세상이 바뀌고, 바뀐 모습을 다시 관측해 다음 행동을 정하는 일을 되풀이하는 것.
- **co-training / co-fine-tuning**: 두 종류의 데이터(또는 목표)를 섞어 한꺼번에 학습(training). RT-2는 웹+로봇 데이터, Fast-WAM은 행동+영상 목표.
- **compounding error**: 작은 오차가 쌓여서 학습(training) 때 못 본 상황으로 점점 벗어나는 현상.
- **control frequency (제어 주파수, Hz)**: 행동(action)을 보내는 초당 횟수.
- **DAgger**: 학습한 정책(policy)이 직접 가 본 상태마다 전문가가 정답을 다시 알려 주어 BC의 오차 누적을 줄이는 방법(논문 인용용).
- **DCT (이산 코사인 변환)**: 신호를 굵은 변화부터 잔 변화까지 주파수 성분으로 나누는 변환. FAST에서 사용.
- **DiT (Diffusion Transformer)**: transformer로 토큰 열의 노이즈를 걷어 내며(denoise) 만들어 내는 생성기.
- **DoF (자유도)**: 독립적으로 움직일 수 있는 관절 수.
- **embodied pretraining (Embodied PT)**: 사전학습된 비디오 백본을 대규모 로봇 데이터로 다시 학습하는 일.
- **end-effector**: 로봇 팔 끝(손). 손끝 자세가 제어의 대상.
- **Euler 적분**: 속도장(velocity field)이 가리키는 쪽으로 작은 걸음 $\delta$씩 걸어가며 이어 붙이는 가장 단순한 수치 적분. flow 추론(inference)에서 10 step.
- **FAST**: 행동(action) chunk를 DCT + BPE로 줄여 짧은 토큰 열로 만드는 토크나이저(토큰으로 바꿔 주는 도구).
- **FDM (forward dynamics model)**: 행동(action)을 하면 다음 장면이 어떻게 될지 미리 맞히는 정방향 모델. LingBot-VA의 비동기 보정에 사용.
- **flow matching**: 노이즈에서 데이터까지 곧게 가는 길의 속도를 맞히도록 배우는 생성 학습(training).
- **frozen / tunable**: 학습(training) 중 가중치(weights)를 그대로 두는 것 / 계속 고쳐 가는 것.
- **gradient (기울기)**: 가중치(weights)를 어느 쪽으로 고치면 손실(loss)이 줄어드는지 알려 주는 값(손실을 가중치로 미분한 것).
- **IDM (inverse dynamics model)**: 앞 장면과 뒤 장면을 보고 그 사이에 한 행동(action)을 거꾸로 알아내는 모델.
- **KV cache**: 바뀌지 않는 앞부분의 key/value를 한 번 계산해 저장해 두고 다시 가져다 쓰는 것.
- **LIBERO**: 로봇 조작 벤치마크(Spatial, Object, Goal, Long). LIBERO-Plus는 조건을 흔들어 더 어렵게 만든 섭동 버전.
- **LoRA**: 원래 가중치(weights)는 그대로 두고 따로 붙인 작은 저랭크 행렬만 학습해 적은 비용으로 하는 fine-tuning.
- **mixture of experts (MoE) / MoT (mixture of transformers)**: 한 층에 가중치(weights) 묶음을 여러 벌 두는 구조. 어느 벌을 쓸지 정하는 일(라우팅)을 pi0, LingBot-VA, Fast-WAM은 토큰 종류로 미리 고정해 둔다.
- **MLP projector**: 이미지에서 뽑은 특징(visual features)의 크기를 LLM이 받는 폭으로 바꿔 주는 작은 신경망.
- **multimodality (다봉성)**: 같은 상황에서 정답이 여럿인 성질(분포에 봉우리가 여러 개).
- **noisy history augmentation**: 학습(training) 때 지난 영상 이력에 일부러 노이즈를 섞어, 영상이 덜 깨끗해도 행동(action)을 제대로 내게 만드는 기법(LingBot-VA).
- **observation / proprioception**: 관측(observation) / 로봇이 자기 관절이 어떤 상태인지 느끼는 감각.
- **OXE (Open X-Embodiment)**: 여러 로봇의 시연을 하나의 형식으로 모은 공개 데이터셋.
- **peft(파라미터(parameter) 효율적 fine-tuning)**: 일부 파라미터만 학습하는 적응 방식(LoRA 등).
- **prefill / decoding**: LLM이 입력 열 전체를 한 번에 처리하는 단계 / 새 토큰을 하나씩 만드는 단계.
- **prefix**: 이미지와 글 토큰이 놓인 앞부분. 행동(action)을 만드는 동안 바뀌지 않으므로 K/V를 캐시한다.
- **quantile (분위수)**: 데이터를 크기순으로 줄 세웠을 때 아래에서 1%, 99% 되는 자리의 값. 정규화/binning 범위로 쓴다.
- **quantization (양자화)**: 가중치(weights)를 낮은 비트(int8, int4)로 저장해 메모리를 줄이는 방법.
- **receding horizon**: 긴 chunk를 예측하고 앞부분만 실행한 뒤 다시 예측.
- **RoboTwin 2.0**: 양팔 조작 시뮬레이션 벤치마크(Clean / Randomized).
- **SigLIP / DINOv2**: 의미 중심 / 공간 중심의 비전 인코더(OpenVLA가 둘을 융합).
- **speculative decoding**: 작은 모델이 먼저 몇 토큰을 제안하고 큰 모델이 한 번에 검증해 디코딩을 빠르게 하는 기법.
- **T5**: 글을 숫자 벡터(임베딩, embedding) 열로 바꿔 주는 텍스트 인코더(Fast-WAM, LingBot-VA의 글 조건).
- **teacher forcing**: 학습(training) 때 앞 토큰 자리에 모델의 예측 대신 정답을 넣어 주어, 한 번의 forward로 모든 위치를 한꺼번에 배우는 방식.
- **teleoperation (원격 조종)**: 사람이 로봇을 조종하며 시연을 기록하는 방식.
- **VAE latent**: 영상을 작은 격자로 압축해 얻은 잠재 토큰.
- **VLA / VLM / WAM**: Vision-Language-Action / Vision-Language / World Action Model.
- **VQA**: Visual Question Answering. 이미지와 질문으로 글 답을 내는 과제(슬라이드 p3).

---

## 더 읽을 거리

이 장에서 실제로 읽은 논문(arXiv 번호). 괄호는 이 장에서 쓴 부분.

1. **OpenVLA**: Kim et al., "OpenVLA: An Open-Source Vision-Language-Action Model", arXiv 2406.09246 (구조, 3.2-3.5절 토큰화/학습(training)/속도, 5절 결과, 6절 한계, 부록 비전 인코더(vision encoder) ablation).
2. **RT-2**: Brohan et al., "RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control", arXiv 2307.15818 (행동(action) 8 정수, co-fine-tuning, 출력 제한, Fig. 1).
3. **pi0**: Black et al., "pi0: A Vision-Language-Action Flow Model for General Robot Control", arXiv 2410.24164 (IV절 구조, 부록 B mask/expert, 부록 D 추론(inference) 시간, V절 데이터, VI절 실험).
4. **PaliGemma**: Beyer et al., "PaliGemma: A versatile 3B VLM for transfer", arXiv 2407.07726 (SigLIP So400m + Gemma 2B, prefix-LM mask).
5. **FAST**: Pertsch et al., "FAST: Efficient Action Tokenization for Vision-Language-Action Models", arXiv 2501.09747 (DCT + BPE, 표 I, 한계).
6. **Fast-WAM**: Yuan et al., "Fast-WAM: Do World Action Models Need Test-time Future Imagination?", arXiv 2603.16666 (구조, mask, 식 5-9, 표 1-2, Fig. 4).
7. **LingBot-VA**: Li et al., "Causal World Modeling for Robot Control", arXiv 2601.21998 (MoT, teacher forcing mask, noisy history augmentation, 비동기, 표 1-3).
8. **ImageWAM**: Zhang et al., "ImageWAM: Do World Action Models Really Need Video Generation, or Just Image Editing?", arXiv 2606.19531 (구조, 식, 표 1-7).
9. **ACT / ALOHA**: Zhao et al., arXiv 2304.13705 (action chunking, ALOHA 하드웨어 Fig. 3).
10. **Diffusion Policy**: Chi et al., arXiv 2303.04137 (다봉성 Fig. 3, receding horizon Fig. 2).
11. **Open X-Embodiment**: arXiv 2310.08864 (Fig. 1). **Octo**: arXiv 2405.12213 (Fig. 2, 맥락만).
12. **DAgger**: Ross, Gordon, Bagnell, arXiv 1011.0686 (compounding error 상한; 이번에는 v3에서 확인된 내용을 인용).

이 장에서 읽지 못한 관련 연구(이름만 언급): Motus(arXiv 2512.13030), pi0.5(arXiv 2504.16054), 후속 pi 계열의 VLM gradient 차단 변형, OmniGen2/Ovis-U1/FLUX.2 원 논문, LIBERO(arXiv 2306.03310), RoboTwin 2.0(arXiv 2506.18088).

## 부록: 읽기 안내

이 부록은 장의 맨 앞에 있던 읽기 안내(태그 설명, 슬라이드와 절의 대응, 학습 목표 등)를 내용 그대로 옮겨 모은 것이다. 본문을 읽는 데 꼭 필요하지 않으므로 필요할 때 찾아본다.

### 이 장이 다루는 것

지난 장(10장)까지의 모델은 **눈으로 보고 말로 답하는** 모델이었다. 이미지를 넣으면 글이 나왔다. 이번 장의 모델은 한 걸음 더 나아가 **글이 아니라 로봇이 실제로 움직일 숫자(행동(action), action)를 낸다.** 입력은 "카메라 영상 + 지시 문장"이고, 출력은 "로봇 팔이 다음 몇 초 동안 할 동작"이다. 이런 모델을 **VLA (Vision-Language-Action model)**라고 부른다. 강의 슬라이드 p2의 한 줄 요약이 이 장 전체를 압축한다: `Image / video, instruction → Action` (슬라이드).

이 장은 로봇이나 딥러닝을 전혀 모르는 독자도 따라올 수 있게 아래 순서로 쓴다.

1. **기초 다지기** (7개 절): 아래 내용을 차례로 배운다. 로봇을 계산 문제로 보면 무엇이 입력이고 무엇이 출력인가. 사람의 시연을 따라 하는 학습(모방 학습(imitation learning))이 왜 되고 어디서 깨지는가. VLM(이미지+글 모델)의 아주 짧은 복습. **연속 숫자인 행동(action)을 언어 모델(language model)이 낼 수 있는 토큰으로 바꾸는 방법**(binning, FAST)과 그 손실(loss). 행동을 한 번에 여러 개 내는 **action chunking**. 노이즈에서 행동을 깎아 내는 **diffusion / flow matching**. 작은 **action expert**를 따로 두는 **가중치(weights) 분리(mixture)** 구조.
2. **강의 주제를 슬라이드 순서대로**: VLM 복습과 문제 설정(p2-p11) → OpenVLA(p12) → pi0(p13-p16) → World Action Model(p17-p25) → Fast-WAM(p26-p34) → ImageWAM(p35-p36) → Discussion(p37).
3. **종합**: 설계 선택 비교표, 무엇이 아직 깨지는가(열린 문제), 이번에 해소한 불확실성.

### 출처 표기

| 태그 | 뜻 |
|---|---|
| (슬라이드), (슬라이드 이미지) | 강의 슬라이드의 글 / 슬라이드 그림에서 읽은 내용 |
| (논문) | 슬라이드가 인용한 원 논문(arXiv)에서 확인한 내용. 논문 번호를 함께 적는다 |
| (일) | 필자가 직접 계산한 토이 예시. 숫자는 가정이며 논문의 값이 아니다 |
| (추정) | 필자의 추론(inference). 원문에 직접 적혀 있지 않다 |
| 확인 불가 | 슬라이드, 논문 어디서도 확인하지 못함 |
| 🎓 강의 메모 | 강의 녹취(CLOVA Note 자동 전사 기준, 같은 강의의 Whisper v2 전사로 교차 확인)에서 교수가 말한 것을 풀어 쓴 것. 기술적 주장의 근거로는 쓰지 않았고 교수의 말이 논문과 다르면 둘을 함께 적고 논문을 따랐다 |

전사(녹취)는 자동 인식 결과라서 오류가 있다. 이 장의 `🎓 강의 메모`와 (강의) 표기는 **CLOVA Note 자동 전사**(51분 42초, 녹음 처음부터 있음)를 1차로 하고 Whisper v2(54분 46초)와 대조해 만들었다. 두 전사가 같게 적은 말은 믿을 만하고, 다르면 둘 다 적었다. 둘 다 정답은 아니며 기술적 주장은 슬라이드와 논문이 우선한다. CLOVA 파일 머리말의 요약(frozen VLM 등)은 훑어본 사람의 요약이라 근거로 쓰지 않았다. 시각은 CLOVA 기준이며 Whisper와는 구간에 따라 1-2분 어긋난다(예: CLOVA 19:11의 학생 질문은 Whisper 20:59 부근).

- **이전 판(Whisper v2 기준)에서 달라진 점**: 녹음 처음 56초는 CLOVA에 텍스트가 있다(도입 문장, 피지컬 AI와의 대조). Whisper v1에는 48:48-52:14(약 3.5분)가 비어 있었는데 v2가 채웠다. 이 구간은 CLOVA에서는 약 46:41-51:37의 토론 구간에 해당하며 내용이 서로 이어진다. 반대로 **CLOVA는 51:37에서 끝나** Whisper v2 끝부분(53:05-54:09)의 끝인사("로봇 쪽 전공이 아니라면 액션은 생성 대상 중 하나", "다음 시간부터는…", "다음 주에 뵙겠습니다")가 없다. 19:11, 19:47의 학생 질문은 CLOVA에만 온전히 있다.
- **정정한 것**: (1) pi0의 VLM을 "얼려놓는다"는 교수의 말은 이전 판이 "인식 불안정"이라 했으나 CLOVA와 Whisper v2가 일치하므로 교수가 실제로 한 말이다(논문과는 다르며 논문을 따름). (2) Fast-WAM 표의 숫자는 Whisper v2에서 어긋났으나(13.5, 7.6) CLOVA는 표와 맞는다(93.5, 97.6, 98대). (3) "교수가 어디까지에 따옴표를 붙여 강조"는 슬라이드의 표기이며 교수의 말이 아니다. (4) 이전 판의 "오디오-비디오(Week 10)는 다루지 않았다"는 메모는 근거가 없어 삭제했다.

### 전사 오인식 교정 안내

| CLOVA에 적힌 말 | 바로잡은 뜻 | 근거 |
|---|---|---|
| "VRA", "vla", "VLL", "VR", "오픈 VRA"가 VLM/LLM/ViT 자리에 섞여 나옴 | VLA / VLM / LLM / ViT | 문맥과 슬라이드 p4, p5, p12 |
| "퀘스천 랜서링", "비주얼 캐스터 렌터링" | (visual) question answering | 슬라이드 p3 |
| "시파이 한다고" | patchify | 슬라이드 p6 |
| "라마 투어", "다이노 버전", "시그립", "VIP역" | Llama 2, DINOv2, SigLIP, ViT 인코더 | 슬라이드 p12 |
| "액션 엑스폴트", "액션 엑스퍼트" | action expert | 슬라이드 p13 |
| "슬로우 매칭" | flow matching | 슬라이드 p13 |
| "인덕션" | instruction | 슬라이드 p9, p13 |
| "세 퍼텐션", "셀 퍼텐션", "커리온 가중치", "히이온 가중치" | self-attention, Query/Key 가중치 | 슬라이드 p14, p15 |
| "키 밸류 캐시" | KV cache (맞게 적힌 것) | 슬라이드 p16 |
| "WAM이라고 그랬습니다", "이 매매", "램", "그냥 램", "깐 앱" | WAM 또는 Fast-WAM | 슬라이드 p17 이후 |
| "테스트 웹", "패스트 맨", "패스트 w" | Fast-WAM | 슬라이드 p26 |
| "비디오 dit", "bit" | video DiT | 슬라이드 p29 |
| "인바디드 프리트레이닝", "모터스" | embodied pre-training, Motus | 슬라이드 p33, p34 |
| "UA 모델", "이월드 모델", "이프렉션이 없는 거" | ImageWAM 또는 월드 모델 계열, 정확한 뜻은 불확실 | 슬라이드 p35 |
| "브리엘 레이 얘기를 다뤄봤는데" (마지막 줄) | "VLA 얘기"로 추정 | 문맥 |
| "사 먹지", "AD 파이랑 피즈"(01:10), "프로 집"/"폴싱 시간"(23:00 부근), "프레시 톡", "건설팅 티"(44:50), "클레이"(47:47) | 알 수 없음 (확인 불가) | Whisper v2는 이 중 일부를 "볼싱", "슬픈 티", "안내/사전 지식"으로 다르게 적음 |

CLOVA는 영문 약어와 모델 이름을 소리 나는 대로 적는 경우가 많다. 위 표는 슬라이드 글자나 그림 라벨로 대조 가능한 것만 확정으로 적었다.

### 시험·퀴즈 관련 강의 언급

CLOVA(51:42), Whisper v2(54:46), Whisper v1에서 "시험, 퀴즈, 기말, 중간, 범위, 출제, 과제, 공지, 제출, 발표"를 검색했으나 이 강의의 평가나 공지에 대한 말은 찾지 못했다(검색에 걸린 "중간 결과물", "프로젝트(projector)"는 문맥상 무관). Whisper v2의 끝에 "혹시 질문이 있으신가요? ... 다음 주에 뵙겠습니다"(54:09)가 있을 뿐이다. 그래서 이 장은 시험 범위가 어디라고 말하지 않는다. 이 장의 `시험 대비` 절은 필자(저자)가 만든 학습 안내이며 강의에서 나온 범위가 아니다. 다만 두 전사 모두 기계가 만든 것이고 CLOVA는 51:37에서 끝난다. 그래서 이 결과는 "강의에서 말하지 않았다"는 증거가 되지 못한다(강의).


### 슬라이드 대응표

| 이 장의 절 | 슬라이드 | 내용 |
|---|---|---|
| 1절 | p2-p7 | 오늘의 위치, VLM 복습(VQA, 공통 템플릿, VLM 구조, ViT), 로봇 소개 |
| 2절 | p8-p11 | 문제 설정: Vision-based Robot Action Planning |
| 3절 | p12 | VLA 방법 1: OpenVLA (VLM 자체를 fine-tuning) |
| 4절 | p13-p16 | VLA 방법 2: pi0 (VLM + action expert, flow matching) |
| 5절 | p17-p25 | WAM: 미래 관측(observation)과 행동(action)을 함께 생성 (LingBot-VA 포함) |
| 6절 | p26-p34 | Fast-WAM: 학습(training)은 joint, 추론(inference)은 action only |
| 7절 | p35-p36 | ImageWAM: 비디오 대신 이미지 편집 backbone |
| 8절 | p37 | Discussion |
| 종합 | - | 설계 선택 비교, 열린 문제, 해소한 불확실성 |

표지(p1)는 제목 쪽이라 본문에 싣지 않았다. 나머지 36쪽은 모두 해당 설명 바로 위에 실었다. 그림은 같고 빨간 상자만 바뀌는 애니메이션 단계 쪽에는 "이번 쪽에서 새로 강조된 부분"을 적어 두었다.

### 이 장을 읽는 요령

- 기초 다지기가 길다. 이미 아는 절은 `스스로 점검`만 풀어 보고 건너뛰어도 된다.
- "VLM 자체"(ViT, 연결부 projector, 토큰, attention)는 10장에서 자세히 다뤘다. 이 장에서는 필요한 만큼만 다시 짚고 "10장에서 자세히"라고 표시한다.
- 숫자는 가급적 손으로 따라갈 수 있는 크기(토큰 3-4개, 행동(action) 2차원)로 줄여 보여 준다.
