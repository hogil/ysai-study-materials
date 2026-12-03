## 한 장 요약

### 이 장의 한 문장

VLA는 "이미지와 지시 글을 보고 로봇 행동 chunk를 내는 모델"이고, OpenVLA(행동을 토큰으로, 7B 전체 fine-tuning) → pi0(별개 가중치의 작은 flow expert + 공동 attention + KV cache) → WAM(미래 영상을 함께 모델링) → Fast-WAM(학습 때만 영상, 추론은 행동만) → ImageWAM(영상 대신 이미지 편집 backbone)으로 이어지며, 교수의 결론은 "이득은 대부분 학습 때의 영상 co-training에서 온다"이다.

### 핵심 개념 표

| 개념 | 한 줄 |
|---|---|
| 정책 $\pi(a\mid o,l)$ | 관측과 지시에서 행동을 내는 함수. VLA가 이것을 거대 신경망으로 만든다 |
| 관측 | 다중 카메라 이미지 + 관절 상태 + 지시 글 |
| 행동 | 관절 목표 각도 또는 손끝 변화량 + 그리퍼. 로봇마다 차원이 다름 |
| 모방 학습(BC) | 시연의 (관측, 행동)을 지도 학습. 오차 누적과 다봉성이 약점 |
| 행동 토큰화 | 256 bin(OpenVLA/RT-2), 압축(FAST: DCT + BPE) |
| action chunking | H개 행동을 한 번에. 결정 횟수 감소, 느린 모델의 추론 숨김 |
| flow matching | 노이즈에서 행동으로 가는 속도장을 학습, Euler 10 step. 다봉성 처리 |
| 가중치 분리(mixture) | 토큰 종류별로 가중치 두 벌, attention만 공유 (pi0, MoT) |
| blockwise causal mask | 블록 안 양방향, 앞 블록만 볼 수 있음 (pi0) |
| KV cache | 바뀌지 않는 prefix의 K/V를 한 번만 계산 |
| WAM | 미래 관측과 행동을 함께 다루는 모델 |
| IDM | 두 장면 사이를 잇는 행동을 역산 |
| Fast-WAM | joint training + action-only inference, 학습-추론 일치용 mask |
| embodied PT | 비디오 백본을 대규모 로봇 데이터로 재학습 |

### 모델 한 줄 비교

| 모델 | 행동 | 가중치 | 추론 | 강조 | 희생 |
|---|---|---|---|---|---|
| OpenVLA | 이산 토큰 7개 | LLM 하나 | 토큰 순차 | 단순, LLM 도구 재사용 | 속도(6 Hz), chunk 불가, 해상도 |
| pi0 | 연속 flow, chunk 50 | VLM + expert | prefix 1 + expert 10 | 고빈도 숙련 작업, 깊은 조건화 | 두 부분 구조, 10 step |
| LingBot-VA | 연속 flow | 영상/행동 두 stream | 영상 부분 + 행동 10, 비동기 | 긴 horizon 기억, 인과성 | 느림, 복잡 |
| Fast-WAM | 연속 flow | Video DiT + Action DiT | f0 1 + 행동 10 | 지연 190 ms, 영상 prior | 미래 foresight 없음 |
| ImageWAM | 연속 flow | 편집 backbone + expert | 편집 1 step + 행동 | 가벼움, 지시-변화 접지 | 경로 정보, 백본 의존 |

### 가장 중요한 숫자

| 항목 | 값 | 출처 |
|---|---|---|
| OpenVLA 학습/속도 | 970k 궤적, A100 64장 x 14일, 6 Hz | OpenVLA |
| OpenVLA 비전 인코더 freeze | 80.0% 대 46.7% | OpenVLA |
| pi0 크기 | 3.3B (3B VLM + 300M expert), H=50, 10 step | pi0 |
| pi0 추론 | 14 + 32 + 27 = 73 ms (RTX 4090) | pi0 |
| FAST 토큰 수 | 700 → 53 (14차원 50 Hz 1 s) | FAST |
| Fast-WAM | 6B, h=32, 190 ms, LIBERO 97.6, RoboTwin 91.8 | Fast-WAM |
| 영상 co-training 효과 | 97.6 → 93.5, 91.8 → 83.8 | Fast-WAM |
| 지연 비율 | IDM 810 / Fast-WAM 190 = 4.26배 | Fast-WAM Fig. 4 |
| ImageWAM | RoboTwin 93.38, 지연 263 ms (A6000), FastWAM-IDM 대비 1/4, 1/6 | ImageWAM |

---

## 용어집

- **action chunk (행동 chunk)**: 한 번에 예측하는 H개의 미래 행동 묶음.
- **action expert**: pi0에서 상태와 행동 토큰을 처리하는 작은(300M) 별개 가중치 전문가.
- **attention mask**: 어떤 토큰이 어떤 토큰을 볼 수 있는지 정하는 0/1 행렬.
- **behavior cloning (BC)**: 시연의 (관측, 행동)을 지도 학습으로 따라 하는 모방 학습.
- **bin / binning**: 연속 값을 구간으로 나눠 번호(토큰)로 바꾸는 것.
- **blockwise causal mask**: 토큰을 블록으로 묶어 블록 안은 양방향, 앞 블록만 볼 수 있게 하는 mask (pi0).
- **CFG (classifier-free guidance)**: 조건 있는 속도와 조건 없는 속도를 $v=v_u+w(v_c-v_u)$로 섞어 조건을 더 따르게 하는 기법. $w=1$이면 guidance 없음.
- **closed loop (닫힌 루프)**: 행동이 세상을 바꾸고 그 결과를 다시 관측해 다음 행동을 정하는 반복.
- **co-training / co-fine-tuning**: 두 종류의 데이터(또는 목표)를 함께 학습. RT-2는 웹+로봇 데이터, Fast-WAM은 행동+영상 목표.
- **compounding error**: 작은 오차가 누적되어 학습 때 못 본 상황으로 벗어나는 현상.
- **control frequency (제어 주기, Hz)**: 행동을 보내는 초당 횟수.
- **DAgger**: 학습한 정책이 만든 상태에서 전문가가 정답을 다시 주어 BC의 오차 누적을 줄이는 방법(논문 인용용).
- **DCT (이산 코사인 변환)**: 신호를 주파수 성분으로 분해하는 변환. FAST에서 사용.
- **DiT (Diffusion Transformer)**: 토큰 열을 transformer로 denoise하는 생성기.
- **DoF (자유도)**: 독립적으로 움직일 수 있는 관절 수.
- **embodied pretraining (Embodied PT)**: 사전학습된 비디오 백본을 대규모 로봇 데이터로 다시 학습하는 일.
- **end-effector**: 로봇 팔 끝(손). 손끝 자세가 제어의 대상.
- **Euler 적분**: 속도장을 따라 작은 걸음 $\delta$씩 걷는 가장 단순한 수치 적분. flow 추론에서 10 step.
- **FAST**: 행동 chunk를 DCT + BPE로 압축하는 토크나이저.
- **FDM (forward dynamics model)**: 행동에서 다음 장면을 예측하는 정방향 모델. LingBot-VA의 비동기 보정에 사용.
- **flow matching**: 노이즈에서 데이터로의 직선 경로 속도를 회귀하는 생성 학습.
- **frozen / tunable**: 학습에서 가중치를 고정 / 갱신.
- **gradient (기울기)**: 손실을 가중치로 미분한 값. 가중치를 갱신하는 방향.
- **IDM (inverse dynamics model)**: 두 장면 사이의 행동을 역산하는 모델.
- **KV cache**: 바뀌지 않는 앞부분의 key/value를 저장해 재사용.
- **LIBERO**: 로봇 조작 벤치마크(Spatial, Object, Goal, Long). LIBERO-Plus는 더 어려운 섭동 버전.
- **LoRA**: 가중치를 고정하고 작은 저랭크 행렬만 학습하는 효율적 fine-tuning.
- **mixture of experts (MoE) / MoT (mixture of transformers)**: 한 층에 가중치 묶음을 여러 벌 두는 구조. pi0, LingBot-VA, Fast-WAM은 토큰 종류로 고정 라우팅.
- **MLP projector**: 비전 특징을 LLM 폭으로 맞추는 작은 신경망.
- **multimodality (다봉성)**: 같은 상황의 정답이 여러 개인 성질.
- **noisy history augmentation**: 학습 때 영상 이력에 노이즈를 섞어 행동이 덜 깨끗한 영상에서도 나오게 하는 기법(LingBot-VA).
- **observation / proprioception**: 관측 / 로봇 자신의 관절 상태 감각.
- **OXE (Open X-Embodiment)**: 여러 로봇의 시연을 하나의 형식으로 모은 공개 데이터셋.
- **peft(파라미터 효율적 fine-tuning)**: 일부 파라미터만 학습하는 적응 방식(LoRA 등).
- **prefill / decoding**: LLM이 입력 열 전체를 한 번에 처리하는 단계 / 새 토큰을 하나씩 만드는 단계.
- **prefix**: 이미지와 글 토큰의 앞부분. 행동 생성 중 바뀌지 않아 K/V를 캐시.
- **quantile (분위수)**: 데이터를 크기순으로 놓았을 때 1%, 99% 위치의 값. 정규화/binning 범위로 사용.
- **quantization (양자화)**: 가중치를 낮은 비트(int8, int4)로 저장해 메모리를 줄이는 방법.
- **receding horizon**: 긴 chunk를 예측하고 앞부분만 실행한 뒤 다시 예측.
- **RoboTwin 2.0**: 양팔 조작 시뮬레이션 벤치마크(Clean / Randomized).
- **SigLIP / DINOv2**: 의미 중심 / 공간 중심의 비전 인코더(OpenVLA가 둘을 융합).
- **speculative decoding**: 작은 모델이 먼저 몇 토큰을 제안하고 큰 모델이 한 번에 검증해 디코딩을 빠르게 하는 기법.
- **T5**: 글을 임베딩 열로 만드는 텍스트 인코더(Fast-WAM, LingBot-VA의 글 조건).
- **teacher forcing**: 학습 때 이전 토큰을 정답으로 쓰고 한 번의 forward로 모든 위치를 학습.
- **teleoperation (원격 조종)**: 사람이 로봇을 조종하며 시연을 기록하는 방식.
- **VAE latent**: 영상을 압축한 작은 격자의 잠재 토큰.
- **VLA / VLM / WAM**: Vision-Language-Action / Vision-Language / World Action Model.
- **VQA**: Visual Question Answering. 이미지와 질문으로 글 답을 내는 과제(슬라이드 p3).

---

## 더 읽을 거리

이 장에서 실제로 읽은 논문(arXiv 번호). 괄호는 이 장에서 쓴 부분.

1. **OpenVLA**: Kim et al., "OpenVLA: An Open-Source Vision-Language-Action Model", arXiv 2406.09246 (구조, 3.2-3.5절 토큰화/학습/속도, 5절 결과, 6절 한계, 부록 비전 인코더 ablation).
2. **RT-2**: Brohan et al., "RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control", arXiv 2307.15818 (행동 8 정수, co-fine-tuning, 출력 제한, Fig. 1).
3. **pi0**: Black et al., "pi0: A Vision-Language-Action Flow Model for General Robot Control", arXiv 2410.24164 (IV절 구조, 부록 B mask/expert, 부록 D 추론 시간, V절 데이터, VI절 실험).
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
