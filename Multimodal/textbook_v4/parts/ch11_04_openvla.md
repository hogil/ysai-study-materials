## 3. VLA 방법 1: OpenVLA, VLM 자체를 action planner로 fine-tuning (슬라이드 p12)

### 3.1 왜 이 모델이 나왔는가

OpenVLA(Kim et al. 2024, arXiv 2406.09246) 이전에도 VLM으로 로봇을 움직이려는 시도는 있었다. 대표가 Google의 **RT-2**(Brohan et al. 2023, arXiv 2307.15818)다. RT-2는 PaLI-X(5B, 55B)나 PaLM-E(12B)를 로봇 데이터와 웹 데이터로 함께 fine-tuning한다. 문제는 두 가지다. **모델과 데이터가 공개되지 않았고, 크기가 55B에 이를 만큼 커서** 다른 연구실이 따라 해 보거나 자기 로봇에 맞춰 고치기(fine-tuning) 어려웠다(논문: 가장 큰 RT-2 모델은 1-3 Hz, 5B 모델이 약 5 Hz). OpenVLA는 이를 **7B 파라미터(parameter)의 공개 모델**로 해결하겠다는 목표로 만들어졌다. 결과는 RT-2-X(55B)보다 BridgeData V2 평가에서 성공률(success rate)이 높았다(아래 3.8절).

![rt2_fig1 RT-2: 행동을 또 하나의 언어로](figures/11_paper_rt2_fig1.png)

(논문: RT-2, Fig. 1) RT-2의 핵심 그림이다. 왼쪽: 인터넷 VQA 데이터와 로봇 행동(action) 데이터를 **같은 형식의 (질문 → 답)** 으로 섞어 co-fine-tune한다. 로봇 데이터의 답은 `132 114 128 5 25 156` 같은 **숫자 토큰 열**(행동)이고, 이것이 오른쪽의 `De-Tokenize`로 $\Delta T$(이동), $\Delta R$(회전)으로 바뀐다. 즉 "행동을 또 하나의 언어로" 다룬다. OpenVLA는 이 아이디어를 오픈 소스 7B 규모로 옮겼다.

그림은 왼쪽에서 오른쪽으로 **학습(training) -> 모델 -> 배치**의 세 칸이다. 왼쪽 `Internet-Scale VQA + Robot Action Data`에는 세 개의 학습 예가 있다. 위의 두 개는 보통의 VQA다. 당나귀 사진과 `What is happening in the image?` -> `A grey donkey walks down the street.`, 프랑스어 질문 `Que puis-je faire avec ces objets?` -> `Faire cuire un gâteau.`다(흐릿한 회색 숫자열 `311 423 ...`은 같은 답이 토큰 번호로는 이렇게 표현된다는 표시로 읽힌다: 필자 해석). **맨 아래의 로봇 예가 핵심**이다. 질문은 `What should the robot do to <task>?`로 같은 형식이고 답이 `132 114 128 5 25 156`이라는 **숫자 토큰 열**이다. 이것이 `ΔTranslation = [0.1, -0.2, 0]`, `ΔRotation = [10°, 25°, -7°]`이라는 실제 행동(action)을 뜻한다. 가운데 칸의 `RT-2`는 `ViT`로 이미지를 토큰으로 바꾸고 `Large Language Model`이 글 토큰과 함께 읽어 이 숫자열을 내며, `De-Tokenize`로 `Robot Action`(ΔT, ΔR)으로 되돌린다. 오른쪽 `Closed-Loop Robot Control`은 배치 결과다(예: `Put the strawberry into the correct bowl`, `Pick the nearly falling bag`, `Pick object that is different`). 이 그림에서 기억할 한 가지는 **로봇 데이터와 인터넷 데이터가 같은 "질문 -> 답" 형식이라서 한 모델의 학습에 섞일 수 있다**는 점이다. 그림은 숫자 6개만 그렸지만 논문의 정의는 8개 정수(종료 플래그, 6자유도, 그리퍼(gripper))다(기초 4 그림 action_vocab의 주석).

### 3.2 슬라이드 p12 읽기

![p12 OpenVLA: VLM 자체를 action planner로 fine-tuning](figures/11_p12.png)

(슬라이드 이미지) 슬라이드의 설명은 한 줄이다: "**VLM 자체를 action planner로 fine tuning 하는 방법.**" 그림은 OpenVLA 논문의 모델 구조도이고, 빨간 점선은 슬라이드에서 강조한 부분(③ Llama 2 7B)이다. 번호의 의미:

1. **① DinoV2, SigLIP**: 이미지가 두 비전 인코더(vision encoder)를 병렬로 통과한다. 입력은 이미지 한 장과 프롬프트 `"What should the robot do to {task}? A:"`(글 지시가 들어간 문장).
2. **② MLP Projector**: 두 인코더의 출력을 합쳐 LLM 폭으로 투영한다. 그림에서 파랑-노랑 그라데이션 토큰이 이 결과다.
3. **③ Llama 2 7B**: 이미지 토큰(그라데이션)과 글 토큰(초록, `Llama Tokenizer`의 출력)을 입력받아 **`Predicted action token`**(보라색)을 낸다.
4. **Action De-Tokenizer**: 행동(action) 토큰을 `7D Robot Action`($\Delta x,\Delta\theta,\Delta\text{Grip}$)으로 되돌린다. 오른쪽은 이 행동을 받는 로봇 팔이다.

![p12 crop OpenVLA 내부 확대](figures/11_p12_crop_a.png)

(슬라이드 이미지 확대) 확대하면 ③의 입력이 **두 줄**임이 보인다. 이미지 토큰(왼쪽 그라데이션 5개)과 글 토큰(오른쪽 초록 5개)이 한 줄로 이어 Llama 2에 들어가고, 출력은 행동(action) 토큰 3개(보라색)다. 이 그림은 토큰 수를 줄여 그렸고 실제는 이미지 256개다.

이 확대 그림에서 읽을 것을 세 가지로 정리한다. (1) **입력의 순서와 종류**: 왼쪽의 그라데이션 토큰(이미지에서 온 것, ②의 출력)과 오른쪽의 초록 토큰(`Llama Tokenizer`를 거친 글)이 나란히 Llama 2로 들어간다. 그라데이션이 파랑에서 노랑으로 변하는 것은 SigLIP(파랑)과 DinoV2(노랑) 두 인코더의 특징이 섞여 있다는 표시다. (2) **출력은 한꺼번에가 아니다**: 위의 보라색 토큰 3개는 왼쪽부터 하나씩 차례로 나온다(자기회귀). 실제는 7개다(위치 3, 회전 3, 그리퍼(gripper) 1). (3) **그림에 없는 것**: 로봇의 현재 관절 상태와 과거 프레임은 입력에 없다. OpenVLA는 이미지 한 장과 지시만 쓴다(논문 6절). 이것은 p9의 "관측(observation)"을 훨씬 작게 쓰는 선택이며, 뒤의 pi0가 상태 토큰을 따로 두는 이유와 대비된다.

🎓 강의 메모: 교수는 OpenVLA를 두 갈래 중 첫째로 소개했다(CLOVA 09:02-12:14). Llama 2는 원래 문장을 받아 문장을 내는 모델인데 VLM처럼 비전 인코더를 달았고, 인코더는 "다이노 버전 쓰거나 시그립"이라고 들리나(Whisper v2는 "DINOv2랑 SigLIP") 논문은 둘을 함께 쓰므로 "둘 다"가 맞다. SigLIP은 지난 시간에 다뤘고 DINOv2는 ViT 기반으로 여러 downstream 과제에 쓰이는 표현 학습 계열이라 여기서 다 하지 않겠다며, 처음 보는 사람은 검색해 보라고 했다(10:04-10:14). 입력 이미지는 인코딩해 projector를 붙여 LLM의 입력 토큰으로 넣고, 출력 토큰은 원래 문장이어야 하나 여기서는 로봇이 쓰는 "액션 토큰"이다. 액션 표현 방법은 로봇 수업의 몫이라 다루지 않고, 이 토큰을 로봇이 이해하는 숫자로 바꿔 주는 detokenizer가 있다고만 했다(10:43). 이런 데이터셋을 잔뜩 모아 VLM 자체를 action planner로 fine-tuning하면 "LLM이었던 애가 VLA가 되는" 가장 단순하고 간단한 방법이라고 요약했다(10:43-12:14).

### 3.3 입력과 출력, 블록별 텐서 모양

![openvla_fig2 OpenVLA 모델 구조 (논문 Fig. 2)](figures/11_paper_openvla_fig2.png)

(논문: OpenVLA, Fig. 2) 슬라이드의 원본이다. 논문 3.1절은 이렇게 구성을 설명한다: 비전 인코더(vision encoder)가 이미지를 patch embedding으로, projector가 이를 LLM 입력 공간으로, LLM backbone이 처리한다. OpenVLA는 Prismatic-7B VLM(600M 비전 인코더, 2층 MLP projector, 7B Llama 2)을 쓰고, 비전 인코더는 **SigLIP과 DinoV2를 병렬**로 통과시킨 뒤 **channel 방향으로 이어 붙인다**(같은 자리의 두 특징을 옆으로 붙여 더 긴 묶음을 만든다)(논문). DinoV2 특징이 공간 추론(inference)에 도움이 되어 로봇 제어에 유리하다고 한다.

이 원본 그림에서 슬라이드보다 더 잘 보이는 부분이 있다. 왼쪽에 `Input Image`(싱크대 안의 가지와 그릇 사진)와 `Language Instruction` `"Put eggplant in bowl"`이 따로 있고, 이 지시가 **프롬프트 틀** `"What should the robot do to {task}? A:"`의 `{task}` 자리에 채워져 `Llama Tokenizer`로 들어간다. 즉 모델이 받는 글은 지시 문장 그대로가 아니라 "질문 형식으로 포장한 문장"이다. 예를 들어 "Put eggplant in bowl"은 "What should the robot do to put eggplant in bowl? A:"가 된다. 이는 RT-2와 같은 VQA 모양으로 맞추려는 것이고 VLM이 이미 아는 "질문에 답하기" 습관에 행동(action)을 끼워 넣는 방식이다(필자 해석, 추정). 이미지는 ①에서 `DinoV2`와 `SigLIP` 두 상자로 **동시에** 들어가 ②의 `MLP Projector`에서 합쳐진다. ③ `Llama 2 7B`가 낸 출력은 `Action De-Tokenizer`를 거쳐 `7D Robot Action`($\Delta x,\ \Delta\theta,\ \Delta$Grip)이 되어 오른쪽의 로봇 팔로 전달된다. 이 그림은 "이미지 한 장 + 글 한 줄 -> 행동 한 개"라는 OpenVLA의 입출력이 얼마나 단순한지를 보여 준다.

![openvla_blocks OpenVLA 블록별 텐서 모양](figures/11_diag_openvla_blocks.png)

(일: 직접 그린 도식. 폭 1024, 1152, 4096 등은 각 백본의 표준 폭으로 논문에 직접 적혀 있지 않아 추정) 블록을 아래에서 위로 따라가자.

| 블록 | 입력 → 출력 모양 | 하는 일 | 빼면/바꾸면 |
|---|---|---|---|
| 이미지 전처리 | 이미지 → 224x224x3 | 크기 맞춤. 224px와 384px를 비교해 성능 차이가 없고 학습(training)이 3배 느려 224를 선택(논문) | 해상도를 키우면 토큰 수와 시간이 늘어남 |
| SigLIP ViT-SO400M/14 | 224x224x3 → 256 x 1152 | 의미 중심의 이미지 특징 (대조 학습(contrastive learning)) | 빼면 의미/언어 정합 약해짐 |
| DINOv2 ViT-L/14 | 224x224x3 → 256 x 1024 | 공간 관계에 강한 자기지도 특징 | 빼면 공간 추론(inference) 약해짐(논문: DinoV2 추가가 이점) |
| channel-wise concat | 두 특징을 조각별로 이어 → 256 x 2176 | 같은 위치의 두 특징을 한 벡터로 | - |
| MLP 프로젝터 (2층) | 256 x 2176 → 256 x 4096 | LLM 폭에 맞춤 | 선형이면 표현력 낮음 |
| 글 임베딩(embedding) | 프롬프트 → L x 4096 | 지시를 토큰 벡터로 | - |
| Llama 2 7B (32층) | (256 + L) x 4096 → 행동(action) 토큰 7개 | 이미지+글에서 다음 토큰 예측 | 전체를 로봇 데이터로 학습(training) |
| de-tokenizer | 토큰 7개 → 7D 실수 | bin 번호 → 구간 중앙값 | - |

(논문 + 추정) 이미지 한 장당 토큰 수 256은 224px / 14px 조각 계산에서 나온다(일).

위 도식은 아래에서 위로, 왼쪽에서 오른쪽으로 읽는다. 사진 한 장을 두 전문가(DINOv2, SigLIP)가 동시에 본다. 둘 다 같은 256개 자리마다 설명 숫자 묶음(특징)을 적는데, 길이가 각각 1024차원, 1152차원이다. 같은 자리의 두 묶음을 이어 붙이면 **256 x 2176**이 되고(1024 + 1152 = 2176, 일), 2층 MLP가 이를 LLM이 받는 묶음 길이(폭) **4096**으로 맞춘다. 글 쪽은 프롬프트가 L개 토큰으로 바뀌어 L x 4096이다. 두 묶음이 이어진 (256 + L) x 4096이 Llama 2 7B(32층)에 들어가고, 출력은 어휘 끝 256칸 중에서 **7번 연속으로** 고른 토큰(7 x 256 분류)이다. 

도식 왼쪽 위의 노란 상자는 학습(training) 요약이다(970k 궤적, A100 64장 x 14일, 27 epoch, 학습률 2e-5, 행동(action) 토큰에만 cross-entropy, 비전 인코더(vision encoder)도 학습, 224px 입력, 한 번에 행동 1개, 6 Hz). 이 도식에서는 **병목이 어디인지**도 보인다. 7B짜리 Llama를 행동 한 개마다 쓰는데, (256 + L)토큰을 먼저 읽고(prefill) 7번을 차례로 디코딩해야 한다. 그래서 제어 주기가 6 Hz(약 167 ms/호출)에서 막힌다. 이것이 pi0가 풀려 한 문제다(4.1절).

### 3.4 토큰 열과 attention mask: 누가 누구를 보는가

![openvla_tokens OpenVLA 토큰 열과 causal mask](figures/11_diag_openvla_tokens.png)

(일: 직접 그린 도식. 이미지 토큰이 BOS 뒤 글보다 먼저 온다는 순서는 슬라이드 p12 그림과 Prismatic/LLaVA 계열 구조에 따른 추정) mask는 "누가 누구를 볼 수 있는가"를 적은 표다. 왼쪽은 8토큰 토이(이미지 3, 글 2, 행동(action) 3)의 mask다. Llama 2는 **causal** 구조라, 책을 앞에서부터 읽을 때 지나온 쪽만 기억하듯 모든 토큰이 자기보다 앞 토큰만 본다. 오른쪽은 실제 길이다: BOS 1 + 이미지 256 + 글 약 20 + 행동 7 + EOS ≈ 285토큰이다.

이 구조에서 읽을 수 있는 설계 선택의 의미:

1. **이미지 토큰은 지시를 보지 못한다.** 순서상 이미지가 글보다 앞에 있어서(지시를 듣기 전에 사진부터 보는 셈이라), 이미지 표현은 "무엇을 하라는 지시인가"와 무관하게 계산된다. 지시는 **글 토큰과 행동(action) 토큰이 이미지를 읽는 방식**으로만 영향을 준다. 대조적으로 PaliGemma(pi0의 VLM)는 이미지와 프롬프트(prefix) 전체를 양방향(앞뒤 구분 없이 서로 봄)으로 보게 해 이미지 토큰이 지시를 미리 본다(PaliGemma 논문 3.1절). OpenVLA는 이 점에서 **지시가 이미지 표현을 바꾸는 힘이 약하다**(추정).
2. **행동(action) 토큰은 지시와 이미지를 직접 읽는다.** 행동 토큰은 시퀀스의 가장 끝이라 이미지, 지시, 앞서 낸 행동 토큰을 모두 본다. 지시 글은 행동 바로 앞에 놓여 가장 가까운 문맥이 된다.
3. **7개 토큰을 순서대로.** 행동(action)의 첫째 차원을 먼저 정하고 그것을 보고 둘째 차원을 정하는 식이다. 차원 순서는 임의로 정해진 것이고, 앞 차원의 실수가 뒤 차원에 전파될 수 있다(필자 추정).
4. **한 번 호출에 행동(action) 1개.** chunk가 없어서 제어 주기마다 이 전체(이미지 256 + 글)를 다시 처리해야 한다.

### 3.5 행동 토큰화(action tokenization) (3.2절 논문)

3.2의 기초 4 내용이 그대로 적용된다: 각 차원을 **256개 구간**(양 끝 극단값 1%씩을 뺀 1~99 분위수 범위를 균등 분할)으로 나누고, Llama 어휘의 **마지막 256개 토큰**을 행동(action) bin으로 덮어쓴다. 학습(training)은 일반 next-token prediction이고 **행동 토큰 위치에서만 cross-entropy**를 계산한다.

작은 예(일): 한 차원에서 정답 구간이 180번인데 모델이 180번에 확률 0.6을 줬다면 그 토큰의 손실(loss, 틀린 정도를 나타내는 점수)은 $-\ln 0.6=0.511$이다. 정답에 준 확률이 1에 가까울수록 손실은 0에 가까워진다. 7개 토큰의 평균 손실을 줄이는 것이 학습(training)이다. 논문은 학습 중 "행동(action) 토큰 정확도"(정답 구간을 맞히는 비율)가 95%를 넘을 때까지 학습했다고 보고한다(3.4절). 정확한 구간을 맞히는 분류 문제로 바뀌었기 때문에 가능한 지표다.

### 3.6 학습(training) 데이터와 레시피 (논문 3.3-3.4절)

| 항목 | 값 |
|---|---|
| 시작점 | Prismatic-7B VLM (이미 이미지+글을 잘 하는 모델) |
| 데이터 | Open X-Embodiment(OXE)에서 한 팔, 3인칭 카메라가 있는 데이터를 거르고 Octo의 혼합 비율로 섞은 **970k 궤적** |
| 학습(training) | A100 64장 x 14일(약 21,500 A100-시간), 배치 2048, 27 epoch |
| 학습률 | 2e-5 고정 (warmup 불필요) |
| 입력 해상도 | 224 x 224 (384에서도 차이 없고 3배 느림) |
| 비전 인코더(vision encoder) | **고정하지 않고 같이 학습(training)** |
| 한 번에 내는 행동(action) | 1개 (chunk 없음) |

**비전 인코더(vision encoder)를 얼릴 것인가** (p4의 세 번째 설계 질문). 얼린다는 것은 학습 중 그 부분의 숫자를 고치지 않고 둔다는 뜻이다. 인터넷 사진으로 미리 배운 눈을 그대로 둘지, 로봇 일에 맞게 눈도 다시 훈련할지의 선택이다. 논문 부록 D의 비교: BridgeData V2 평가에서 비전 인코더를 **학습시키면 평균 80.0%, 얼리면 46.7%**다. VLM이 사전학습(pretraining)에서 배운 비전 특징(visual features)은 "이게 무엇인가"에는 좋지만 "로봇이 어디를 어떻게 집는가"라는 세밀한 위치까지 담지는 못하기 때문이라고 논문은 설명한다. 많은 VLM 연구는 비전 인코더를 얼리지만 **VLA에서는 얼리면 크게 손해**라는 점이 이 논문의 중요한 관찰이다.

### 3.7 추론(inference)과 제어 루프

1. 카메라 이미지를 받아 224x224로 만든다.
2. 두 비전 인코더(vision encoder) → 프로젝터 → 이미지 토큰 256개.
3. 글 지시와 함께 Llama 2에 넣는다.
4. 행동(action) 토큰 7개를 **순서대로 하나씩** 디코딩한다(7번의 순차 forward, 각각 이전 토큰 포함).
5. de-tokenize(번호를 실제 숫자로 되돌리기)해서 7D 행동으로 바꿔 로봇에 보낸다.
6. 로봇이 움직이면 1번으로.

속도: bfloat16으로 RTX 4090에서 약 **6 Hz**(1초에 6번 행동을 낸다), 메모리 약 15 GB(논문 3.5절). 4비트 양자화로 메모리를 줄이고 3 Hz(A5000)로 동작시키는 실험도 있다. LoRA로 fine-tuning하면 단일 A100에서 10-15시간 안에 새 작업에 적응시킬 수 있다(논문 5.3절).

### 3.8 실험: 무엇을 어떻게 쟀나

![openvla_fig3 BridgeData V2 WidowX 평가 결과 (논문 Fig. 3)](figures/11_paper_openvla_fig3.png)

(논문: OpenVLA, Fig. 3) 평가 과제는 시각/움직임/물리/의미 일반화와 언어 접지 5개 범주다. 여기서 일반화는 훈련에서 못 본 상황에서도 잘하는 능력이다. 평균 성공률(success rate)은 BridgeData V2(WidowX)에서 RT-1-X 18.5%, Octo 20.0%, RT-2-X 50.6%, **OpenVLA 70.6%**다. Google 로봇 평가에서는 RT-1-X 33.3%, Octo 26.7%, RT-2-X 78.3%, **OpenVLA 85.0%**이다(논문 5.1절). 시도 횟수는 평가마다 다르다: Google 로봇 평가는 60번(12과제 x 5회, 부록 B.2.1)이고, BridgeData V2 평가는 과제당 10회씩이다(부록 B.1.3). 모델 크기는 OpenVLA 7B, RT-2-X 55B이다.

주의할 점:
- **의미 일반화(semantic generalization)**에서는 오히려 RT-2-X가 더 높았다. 논문은 RT-2-X가 더 큰 인터넷 데이터를 쓰고 **로봇 데이터와 웹 데이터를 함께 학습(co-fine-tuning)**해 사전학습(pretraining) 지식을 더 잘 보존하기 때문이라고 해석한다. OpenVLA는 **로봇 데이터로만** fine-tuning한다.
- OpenVLA가 앞선 데는 데이터 정제(97만 궤적, 모든 동작이 0인 구간 제거 등)와 융합 비전 인코더(vision encoder)의 영향도 크다고 논문이 설명한다.
- 한계(논문 6절): 이미지 한 장만 지원(다중 시점, 이력, 상태 입력 불가), **추론(inference) 처리량이 낮아 ALOHA처럼 50 Hz가 필요한 제어는 어렵다**, 신뢰도가 높지 않다(보통 90% 미만).

### 3.9 pi0 논문이 본 OpenVLA

![pi0_fig7 pi0 논문 Fig. 7: OpenVLA와 Octo를 포함한 직접 프롬프팅 비교](figures/11_paper_pi0_fig7.png)

(논문: pi0, Fig. 7 일부) pi0 팀이 OpenVLA를 **자기 데이터 혼합**으로 학습시켜 비교한 결과다. 셔츠 접기, 테이블 정리 등에서 pi0(진한 파랑)가 압도적으로 높고 OpenVLA(보라)와 Octo(초록)는 거의 0에 가깝다. pi0 논문은 이유를 "OpenVLA는 autoregressive discretization 구조라 **action chunk와 고빈도 제어를 지원하지 못한다**"고 쓴다. 같은 모델이라도 평가 환경(저빈도 단일 팔 대 고빈도 양팔)에 따라 평가가 크게 달라진다는 사실을 보여 주는 예다.

**함께 비교된 Octo는 어떤 모델인가.** OpenVLA, pi0 논문이 공통 기준선으로 쓰는 Octo(Octo Model Team 2024, arXiv 2405.12213)는 VLA가 아니라 **작은 범용 로봇 transformer**다(pi0 논문은 93M 파라미터(parameter), "확산 과정으로 행동(action)을 생성한다"고 설명). 구조를 보면 이 장의 설계 질문에 대한 또 하나의 답이 보인다.

![octo_fig2 Octo 모델 구조 (논문 Fig. 2)](figures/11_paper_octo_fig2.png)

(논문: Octo, Fig. 2) 왼쪽: 지시 글은 `Language Encoder`로, 관측(observation) 이미지는 작은 CNN으로 각각 **task 토큰과 observation 토큰**이 된다. 가운데: `Task`, `Observation`, `Readout` 토큰이 시간 순서로 하나의 Octo Transformer에 들어가고, **`Readout` 토큰**이 모은 정보를 `Action Head`(확산 head)가 행동(action)으로 바꾼다. 아래 `Finetuning`: 새 관측, 새 행동 공간, 새 head로 **입력과 출력 쪽만 바꿔** 적응시킨다. VLM을 쓰지 않고 로봇 데이터만으로 학습하므로 웹 지식은 없지만 가볍고 빠르다. pi0 논문은 Octo가 "action chunk를 지원하긴 하지만 VLA는 아니다"라는 점에서 flow 기반 pi0와의 **직접 비교 대상**으로 삼았다(Fig. 7에서 거의 0에 가까운 점수).

### 3.10 설계 선택의 의미: 행동(action) 토큰이 LLM 어휘 안에 있다는 것

| 설계 선택 | 의미 (강조하는 것 / 희생하는 것) |
|---|---|
| 행동(action) = 어휘의 마지막 256 토큰 | **강조**: LLM의 head, 손실(loss), 샘플링, 서빙 도구(양자화, LoRA)를 그대로 쓴다. 글과 행동을 한 시퀀스에서 다루므로 RT-2처럼 VQA와 행동을 섞어 학습할 수도 있다. **희생**: 연속 행동을 256칸 분류로 근사해야 하므로 해상도와 순차 디코딩 속도를 잃는다 |
| LLM 전체가 행동(action) 생성기 | **강조**: 7B 모델의 모든 층이 행동에 관여해 언어 이해와 행동이 같은 몸을 공유한다. **희생**: 행동 학습(training)이 언어 능력을 건드릴 수 있다(OpenVLA는 로봇 데이터만 학습해 의미 일반화에서 RT-2-X에 뒤졌다) |
| 비전 인코더(vision encoder)까지 학습(training) | **강조**: 로봇에 필요한 위치 정보 학습(80.0 대 46.7). **희생**: 웹 이미지 지식 일부를 잊을 위험(추정) |
| SigLIP + DINOv2 융합 | **강조**: 의미(SigLIP)와 공간(DINOv2)을 함께. **희생**: 비전 인코더(vision encoder) 비용 증가 |
| causal mask, 이미지 앞 | **강조**: LLM 코드를 그대로 재사용. **희생**: 이미지 표현이 지시를 보고 바뀌지 않음(추정) |
| chunk 없음 | **강조**: 구조 단순. **희생**: 제어 주기마다 전체 추론(inference) 필요, 6 Hz 한계 |

### 3.11 이 절의 요약

OpenVLA는 "VLM의 출력 자리에 행동(action) 토큰을 놓고 로봇 데이터로 통째로 fine-tuning한다"는 가장 단순한 방식의 VLA다. 단순함이 장점(재현 가능, 공개)이자 한계(속도, 해상도, 고빈도 과제)다. 이 한계를 정면으로 푼 것이 다음 절의 pi0다.

### 스스로 점검 (3절)

1. **Q.** OpenVLA의 행동(action) 토큰은 어디서 가져오는가? **A.** Llama 어휘의 마지막 256개 토큰을 행동 bin으로 덮어쓴다.
2. **Q.** 비전 인코더(vision encoder)를 얼리면 어떻게 되는가? **A.** BridgeData V2 평균 성공률(success rate)이 80.0%에서 46.7%로 크게 떨어진다.
3. **Q.** OpenVLA에서 이미지 토큰이 지시를 보지 못하는 이유는? **A.** causal mask이고 이미지가 글보다 앞에 놓여서(추정).
4. **Q.** OpenVLA가 고빈도 제어에 약한 이유는? **A.** 한 호출에 행동(action) 1개를 7번 순차 디코딩하고 chunk가 없어 6 Hz에 머문다.
5. **Q.** RT-2-X가 의미 일반화에서 앞선 이유로 논문이 드는 것은? **A.** 로봇+웹 데이터 co-fine-tuning과 더 큰 인터넷 사전학습(pretraining).
6. **Q.** OpenVLA가 학습(training)에 쓴 데이터량은? **A.** OXE에서 고른 970k 궤적.

---
