## 한 장 요약

### 이 장의 한 문장

VLA는 "이미지와 지시 글을 보고 로봇 행동(action) chunk를 내는 모델"이고, OpenVLA(행동을 토큰으로, 7B 전체 fine-tuning) → pi0(별개 가중치(weights)의 작은 flow expert + 공동 attention + KV cache) → WAM(미래 영상을 함께 모델링) → Fast-WAM(학습(training) 때만 영상, 추론(inference)은 행동만) → ImageWAM(영상 대신 이미지 편집 backbone)으로 이어지며, 슬라이드 p37이 적은 교수의 소감 1은 "이득은 대부분 학습 때의 영상 co-training에서 온다"(동의가 됨)이고, 소감 2(추론 때 영상을 같이 생성하는지의 차이)에 대해서는 교수가 "아직 잘 모르겠다"고 했다.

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
| action tokenization / binning | 행동 토큰화(action tokenization) / 구간화 | 행동(action)을 이산 토큰으로 표현 / 연속 값을 구간으로 나누어 번호를 매긴다. |
| action chunking | 행동 묶음 예측(action chunking) | 미래 여러 시점의 행동(action)을 한 번에 예측한다. |
| receding-horizon control | 이동 지평 제어(receding-horizon control) | 예측된 행동 묶음(action chunk) 중 일부를 실행하고 다시 관측해 재계획한다. |
| closed-loop control | 폐루프 제어(closed-loop control) | 행동(action) 후 결과를 다시 관측하여 다음 행동에 반영한다. |
| flow matching / denoising | 흐름 정합(flow matching) / 잡음 제거 | 확률 경로의 속도장(velocity field)을 학습(training) / 잡음이 섞인 상태를 점차 데이터에 가깝게 바꾸는 과정이다. |
| action expert | 행동 전문가(action expert) | 행동(action) 생성에 특화된 파라미터(parameter)를 갖는 모듈이다. pi0에서는 VLM과 별도 가중치(weights)를 사용한다. |
| attention mask / KV cache | 어텐션 마스크(attention mask) / 키-값 캐시 | 토큰 간 참조를 제한 / 재사용할 키와 값을 저장해 반복 계산을 줄인다. |
| world model / world action model (WAM) | 세계 모델(world model) / 세계-행동(action) 모델 | 환경의 변화나 미래 관측(observation)을 모델링 / 미래 시각 예측과 행동 모델링을 결합한다. |
| inverse dynamics model (IDM) | 역동역학 모델(inverse dynamics model) | 두 관측(observation) 사이의 변화를 설명할 행동(action)을 추정한다. |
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

- **action chunk (행동(action) chunk)**: 한 번에 예측하는 H개의 미래 행동 묶음(action chunk).
- **action expert**: pi0에서 상태와 행동(action) 토큰을 처리하는 작은(300M) 별개 가중치(weights) 전문가.
- **attention mask**: 어떤 토큰이 어떤 토큰을 볼 수 있는지 정하는 0/1 행렬.
- **behavior cloning (BC)**: 시연의 (관측(observation), 행동(action))을 지도 학습(training)으로 따라 하는 모방 학습(imitation learning).
- **bin / binning**: 연속 값을 구간으로 나눠 번호(토큰)로 바꾸는 것.
- **blockwise causal mask**: 토큰을 블록으로 묶어 블록 안은 양방향, 앞 블록만 볼 수 있게 하는 mask (pi0).
- **CFG (classifier-free guidance)**: 조건 있는 속도와 조건 없는 속도를 $v=v_u+w(v_c-v_u)$로 섞어 조건을 더 따르게 하는 기법. $w=1$이면 guidance 없음.
- **closed loop (닫힌 루프)**: 행동(action)이 세상을 바꾸고 그 결과를 다시 관측해 다음 행동을 정하는 반복.
- **co-training / co-fine-tuning**: 두 종류의 데이터(또는 목표)를 함께 학습(training). RT-2는 웹+로봇 데이터, Fast-WAM은 행동+영상 목표.
- **compounding error**: 작은 오차가 누적되어 학습(training) 때 못 본 상황으로 벗어나는 현상.
- **control frequency (제어 주파수, Hz)**: 행동(action)을 보내는 초당 횟수.
- **DAgger**: 학습한 정책(policy)이 만든 상태에서 전문가가 정답을 다시 주어 BC의 오차 누적을 줄이는 방법(논문 인용용).
- **DCT (이산 코사인 변환)**: 신호를 주파수 성분으로 분해하는 변환. FAST에서 사용.
- **DiT (Diffusion Transformer)**: 토큰 열을 transformer로 denoise하는 생성기.
- **DoF (자유도)**: 독립적으로 움직일 수 있는 관절 수.
- **embodied pretraining (Embodied PT)**: 사전학습된 비디오 백본을 대규모 로봇 데이터로 다시 학습하는 일.
- **end-effector**: 로봇 팔 끝(손). 손끝 자세가 제어의 대상.
- **Euler 적분**: 속도장(velocity field)을 따라 작은 걸음 $\delta$씩 걷는 가장 단순한 수치 적분. flow 추론(inference)에서 10 step.
- **FAST**: 행동(action) chunk를 DCT + BPE로 압축하는 토크나이저.
- **FDM (forward dynamics model)**: 행동(action)에서 다음 장면을 예측하는 정방향 모델. LingBot-VA의 비동기 보정에 사용.
- **flow matching**: 노이즈에서 데이터로의 직선 경로 속도를 회귀하는 생성 학습(training).
- **frozen / tunable**: 학습(training)에서 가중치(weights)를 고정 / 갱신.
- **gradient (기울기)**: 손실(loss)을 가중치(weights)로 미분한 값. 가중치를 갱신하는 방향.
- **IDM (inverse dynamics model)**: 두 장면 사이의 행동(action)을 역산하는 모델.
- **KV cache**: 바뀌지 않는 앞부분의 key/value를 저장해 재사용.
- **LIBERO**: 로봇 조작 벤치마크(Spatial, Object, Goal, Long). LIBERO-Plus는 더 어려운 섭동 버전.
- **LoRA**: 가중치(weights)를 고정하고 작은 저랭크 행렬만 학습하는 효율적 fine-tuning.
- **mixture of experts (MoE) / MoT (mixture of transformers)**: 한 층에 가중치(weights) 묶음을 여러 벌 두는 구조. pi0, LingBot-VA, Fast-WAM은 토큰 종류로 고정 라우팅.
- **MLP projector**: 비전 특징(visual features)을 LLM 폭으로 맞추는 작은 신경망.
- **multimodality (다봉성)**: 같은 상황의 정답이 여러 개인 성질.
- **noisy history augmentation**: 학습(training) 때 영상 이력에 노이즈를 섞어 행동(action)이 덜 깨끗한 영상에서도 나오게 하는 기법(LingBot-VA).
- **observation / proprioception**: 관측(observation) / 로봇 자신의 관절 상태 감각.
- **OXE (Open X-Embodiment)**: 여러 로봇의 시연을 하나의 형식으로 모은 공개 데이터셋.
- **peft(파라미터(parameter) 효율적 fine-tuning)**: 일부 파라미터만 학습하는 적응 방식(LoRA 등).
- **prefill / decoding**: LLM이 입력 열 전체를 한 번에 처리하는 단계 / 새 토큰을 하나씩 만드는 단계.
- **prefix**: 이미지와 글 토큰의 앞부분. 행동(action) 생성 중 바뀌지 않아 K/V를 캐시.
- **quantile (분위수)**: 데이터를 크기순으로 놓았을 때 1%, 99% 위치의 값. 정규화/binning 범위로 사용.
- **quantization (양자화)**: 가중치(weights)를 낮은 비트(int8, int4)로 저장해 메모리를 줄이는 방법.
- **receding horizon**: 긴 chunk를 예측하고 앞부분만 실행한 뒤 다시 예측.
- **RoboTwin 2.0**: 양팔 조작 시뮬레이션 벤치마크(Clean / Randomized).
- **SigLIP / DINOv2**: 의미 중심 / 공간 중심의 비전 인코더(OpenVLA가 둘을 융합).
- **speculative decoding**: 작은 모델이 먼저 몇 토큰을 제안하고 큰 모델이 한 번에 검증해 디코딩을 빠르게 하는 기법.
- **T5**: 글을 임베딩(embedding) 열로 만드는 텍스트 인코더(Fast-WAM, LingBot-VA의 글 조건).
- **teacher forcing**: 학습(training) 때 이전 토큰을 정답으로 쓰고 한 번의 forward로 모든 위치를 학습.
- **teleoperation (원격 조종)**: 사람이 로봇을 조종하며 시연을 기록하는 방식.
- **VAE latent**: 영상을 압축한 작은 격자의 잠재 토큰.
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

지난 장(10장)까지의 모델은 **눈으로 보고 말로 답하는** 모델이었다. 이미지를 넣으면 글이 나왔다. 이번 장의 모델은 한 걸음 더 나아가 **글이 아니라 로봇이 실제로 움직일 숫자(행동(action), action)를 낸다.** 입력은 "카메라 영상 + 지시 문장", 출력은 "로봇 팔의 다음 몇 초 동안의 동작"이다. 이런 모델을 **VLA (Vision-Language-Action model)**라고 부른다. 강의 슬라이드 p2의 한 줄 요약이 이 장 전체를 압축한다: `Image / video, instruction → Action` (슬라이드).

이 장은 로봇이나 딥러닝을 전혀 모르는 독자도 따라올 수 있게 아래 순서로 쓴다.

1. **기초 다지기** (7개 절): 로봇을 계산 문제로 보면 무엇이 입력이고 무엇이 출력인가, 사람의 시연을 따라 하는 학습(모방 학습(imitation learning))이 왜 되고 어디서 깨지는가, VLM(이미지+글 모델)을 아주 짧게 복습, **연속 숫자인 행동(action)을 언어 모델(language model)이 낼 수 있는 토큰으로 바꾸는 방법**(binning, FAST)과 그 손실(loss), 행동을 한 번에 여러 개 내는 **action chunking**, 노이즈에서 행동을 깎아 내는 **diffusion / flow matching**, 그리고 작은 **action expert**를 따로 두는 **가중치(weights) 분리(mixture)** 구조.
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

전사(녹취)는 자동 인식 결과라서 오류가 있다. 이 장의 `🎓 강의 메모`와 (강의) 표기는 **CLOVA Note 자동 전사**(51분 42초, 녹음 처음부터 있음)를 1차로 하고 Whisper v2(54분 46초)와 대조해 만들었다. 두 전사가 일치하는 말은 확신도가 높고, 다르면 둘 다 적었다. 둘 다 정답이 아니며 기술적 주장은 슬라이드와 논문이 우선한다. CLOVA 파일 머리말의 요약(frozen VLM 등)은 훑어본 사람의 요약이라 근거로 쓰지 않았다. 시각은 CLOVA 기준이며 Whisper와는 구간에 따라 1-2분 어긋난다(예: CLOVA 19:11의 학생 질문은 Whisper 20:59 부근).

- **이전 판(Whisper v2 기준)에서 달라진 점**: 녹음 처음 56초는 CLOVA에 텍스트가 있다(도입 문장, 피지컬 AI와의 대조). Whisper v1의 48:48-52:14 공백(약 3.5분)은 v2가 채웠고, CLOVA에서는 약 46:41-51:37의 토론 구간에 해당하며 내용이 서로 이어진다. 반대로 **CLOVA는 51:37에서 끝나** Whisper v2 끝부분(53:05-54:09)의 끝인사("로봇 쪽 전공이 아니라면 액션은 생성 대상 중 하나", "다음 시간부터는…", "다음 주에 뵙겠습니다")가 없다. 19:11, 19:47의 학생 질문은 CLOVA에만 온전히 있다.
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

CLOVA(51:42), Whisper v2(54:46), Whisper v1에서 "시험, 퀴즈, 기말, 중간, 범위, 출제, 과제, 공지, 제출, 발표"를 검색했으나 이 강의의 평가나 공지에 대한 말은 찾지 못했다(검색에 걸린 "중간 결과물", "프로젝트(projector)"는 문맥상 무관). Whisper v2의 끝에 "혹시 질문이 있으신가요? ... 다음 주에 뵙겠습니다"(54:09)가 있을 뿐이다. 따라서 이 장은 평가 범위를 주장하지 않는다. 이 장의 `시험 대비` 절은 필자(저자)가 만든 학습 안내이며 강의에서 나온 범위가 아니다. 다만 두 전사 모두 기계가 만든 것이고 CLOVA는 51:37에서 끝나므로 "말하지 않았다"의 증거는 되지 못한다(강의).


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

표지(p1)는 제목 쪽이라 본문에 싣지 않았다. 나머지 36쪽은 모두 해당 설명 바로 위에 싣고, 그림이 같고 빨간 상자만 바뀌는 애니메이션 단계 쪽도 "이번 쪽에서 새로 강조된 부분"을 적었다.

### 이 장을 읽는 요령

- 기초 다지기가 길다. 이미 아는 절은 `스스로 점검`만 풀어 보고 건너뛰어도 된다.
- "VLM 자체"(ViT, 연결부 projector, 토큰, attention)는 10장에서 자세히 다뤘다. 이 장에서는 필요한 만큼만 다시 짚고 "10장에서 자세히"라고 표시한다.
- 숫자는 가급적 손으로 따라갈 수 있는 크기(토큰 3-4개, 행동(action) 2차원)로 줄여 보여 준다.
