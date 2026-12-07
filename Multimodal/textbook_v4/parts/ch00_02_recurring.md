## 같은 개념이 다시 나오는 곳

같은 이름의 개념이 장마다 다른 모습으로 나옵니다. 표의 `위치`는 그 장에서 이 개념을 가장 직접 다루는 절이고, `여기서의 뜻`은 그 장 자신의 말을 한 줄로 줄인 것입니다. 시험 직전에는 "같은 말이 장마다 무엇이 달라지는가"만 훑어도 됩니다. 14장 줄은 복습(Week 15)이 그 개념을 다시 짚은 절이며, 새 설명이 아니라 앞 장의 줄로 되돌아가는 길입니다.

### 1. 노이즈에서 데이터로: diffusion(score, 노이즈 예측)과 flow matching(속도장)

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 1장 | ⟦1:4.5,6⟧ | 노이즈를 더하는 정방향은 식이 정해져 있고 학습 대상은 되돌리는 쪽이다. score는 확률이 커지는 방향 벡터, 노이즈 예측과 같은 정보다. 직선 경로의 속도장(flow matching)은 예고 |
| 2장 | ⟦2:3,4.2⟧ | 학습은 속도 회귀(정답 `X_1 - X_0`), 샘플링은 속도를 따라 ODE를 풂. 노이즈 예측, score, 속도는 서로 아핀 변환 |
| 3장 | ⟦3:B2,5⟧ | video-native 모델(CogVideoX, HunyuanVideo, LTX-Video, Wan)이 v-prediction 또는 flow matching으로 학습 |
| 4장 | ⟦4:3.2⟧ | GenCeption은 같은 DiT를 t=0, 깨끗한 영상 latent 입력, 한 번의 forward pass로 쓰는 인식기로 바꿈 |
| 5장 | ⟦5:6⟧ | Cosmos 3의 Generator는 diffusion(Full Attention)이고 Reasoner는 자기회귀 |
| 7장 | ⟦7:3.2,8.2⟧ | Diffusion Forcing은 프레임마다 독립 노이즈 레벨, DMD 증류는 real score와 fake score의 차이로 생성기를 학습 |
| 8장 | ⟦8:4⟧ | UniPi는 직접 학습한 영상 확산으로 영상 계획을 만들고 classifier-free guidance를 씀 |
| 9장 | ⟦9:기초5,5.5⟧ | 목표 `x_1 - x_0`의 velocity를 배우는 flow matching 위에서 오디오 가이던스가 작동 |
| 10장 | ⟦10:6⟧ | Transfusion은 이미지에 연속 latent 패치의 diffusion loss, BAGEL은 생성 전문가에 rectified flow MSE |
| 11장 | ⟦11:기초6,4⟧ | pi0의 action expert는 노이즈 섞인 행동에서 정답 속도 `A - eps`를 회귀하고 Euler 10 step으로 행동 chunk를 냄 |
| 12장 | ⟦12:1.2⟧ | VLA의 action expert는 노이즈에서 행동을 만드는 flow matching이고, 교수는 이를 학습 데이터를 다시 만들어 내는 모방이라고 짚었다(강의) |
| 13장 | ⟦13:기초5⟧ | 월드 모델의 영상 생성이 flow matching이고 공간 메모리가 그 속도장의 조건 중 하나 |
| 14장 | ⟦14:2,3⟧ | 복습: diffusion은 쉬운 정방향의 역방향을 배움(2절). flow matching의 가장 단순한 학습은 `X_t = (1-t)X_0 + tX_1`에서 정답 속도 `X_1 - X_0`를 MSE로 회귀, straight path(곧으면 Euler 한 걸음), 교차점에서 평균 속도를 배워 휘는 corner case, reflow(3절) |

### 2. latent와 VAE: 압축된 곳에서 일하기

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 1장 | ⟦1:기초4⟧ | 잠재 확산(Stable Diffusion)은 압축된 z에서 확산해 비용이 48배 적다(786,432 -> 16,384) |
| 3장 | ⟦3:B3,4.1,5.2⟧ | 프레임별 2D VAE는 시간 중복을 못 줄임. 3D causal VAE는 8x 공간, 4x 시간, 16채널로 46.8배 압축 |
| 4장 | ⟦4:기초2⟧ | VAE는 영상을 latent로 압축하고 복원하는 부품이며 GenCeption에서는 얼린다 |
| 6장 | ⟦6:기초3⟧ | V = ConvVAE: 64x64x3(12,288개) -> z(32), 384배 압축, 재구성 L2 + KL |
| 7장 | ⟦7:기초2⟧ | 프레임, 잠재 프레임, 토큰이라는 조각의 단위를 구분 |
| 9장 | ⟦9:기초4⟧ | 3D VAE는 시간을 8배 압축해 latent 한 칸이 원래 약 8프레임 분량 |
| 10장 | ⟦10:6⟧ | Chameleon은 이산 VQ 토큰, Transfusion은 연속 latent 패치로 이미지를 다룸 |
| 13장 | ⟦13:기초5,5⟧ | MosaicMem의 메모리 단위가 latent 패치. 3D VAE의 시간 4배 압축은 Temporal Unfold 문제의 뿌리 |
| 14장 | ⟦14:2,5⟧ | 복습: Stable Diffusion은 압축된 잠재(64x64x4 = 16,384개 수, 이미지의 1/48)에서 확산(2절). 비디오 전용 모델은 latent, architecture, conditioning, data의 네 축을 다시 설계(5절) |

### 3. DiT와 attention: 누가 누구를 볼 수 있나

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 3장 | ⟦3:4.2,5⟧ | factorized attention은 대각선(시간 + 공간)을 직접 못 보고, full 3D attention DiT는 Flash attention 덕에 가능 |
| 5장 | ⟦5:기초3,3.4⟧ | causal 마스크는 t가 t+1을 못 보게 함. 5프레임에서 full 25쌍 대 causal 15쌍 |
| 7장 | ⟦7:기초4,2.1⟧ | DiT는 모든 토큰을 한꺼번에 보는 모델. causal attention은 미래를 가리는 삼각형, block-causal 마스크는 프레임(블록) 안은 양방향, 블록 사이는 인과 |
| 9장 | ⟦9:기초7,9.3.2⟧ | cross-attention과 joint attention, 마스크. JAM-Flow는 모션 로컬, 오디오 글로벌의 비대칭 마스크 |
| 10장 | ⟦10:기초3⟧ | self-attention, multi-head, causal mask와 prefix-LM(접두부는 양방향, 나머지는 causal) |
| 11장 | ⟦11:3.4,4.6,6.4⟧ | OpenVLA는 전 구간 causal, pi0는 blockwise causal, Fast-WAM은 5x5 구조화 마스크로 행동이 미래 영상을 못 보게 함 |
| 13장 | ⟦13:기초2⟧ | attention 쌍 수가 토큰 수의 제곱이라 과거 프레임을 문맥 창에 다 못 넣는다 |
| 14장 | ⟦14:6,11⟧ | 복습: 양방향 full attention은 월드 모델의 세 요건(causal, real-time, 무한 길이)을 모두 어김(6절). pi0는 가중치는 둘, attention은 한 통이고 교수가 joint attention을 중요하게 설명했다고 다시 짚음(11절, 강의) |

### 4. 조건을 넣는 세 가지 길: cross-attention, 토큰 이어 붙이기(in-context), joint attention

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 1장 | ⟦1:7.2,8.3⟧ | Prompt-to-Prompt는 생성 도중 cross-attention 지도를 고정, Visual Style Prompting은 후반 self-attention의 K, V를 참조 이미지의 것으로 교체 |
| 2장 | ⟦2:8⟧ | FLUX.1 Kontext는 컨텍스트 토큰을 이어 붙이고 3D RoPE 오프셋으로 구분 |
| 3장 | ⟦3:5.4⟧ | cross-attention 대 in-context(토큰 이어 붙이기). in-context의 추가 비용은 텍스트 512일 때 영상 self-attention 대비 +0.92% |
| 5장 | ⟦5:6.4⟧ | Cosmos 3는 두 탑(Reasoner, Generator)이 층마다 attention을 공유. GameNGen은 액션 임베딩이 text cross-attention을 대신 |
| 9장 | ⟦9:2.4,9.3⟧ | Syncphony는 오디오를 한 방향 cross-attention으로, JAM-Flow는 두 DiT를 양방향 joint attention으로(층의 절반만) |
| 10장 | ⟦10:3⟧ | Flamingo는 LM 블록 사이 gated cross-attention, BLIP-2는 입력 앞 soft prompt, LLaVA와 Qwen2-VL은 입력 줄에 이어 붙임 |
| 11장 | ⟦11:4.5,7.4⟧ | pi0는 가중치는 따로, attention은 한 통. ImageWAM은 이미지 편집 backbone의 K/V를 action expert가 읽음 |
| 12장 | ⟦12:6.5⟧ | RL token은 VLA 임베딩 열 끝에 학습되는 읽기 임베딩 `e_rl`을 붙여 인코더에 넣은 출력(BLIP-2 Q-Former의 learned query와 같은 계열) |
| 13장 | ⟦13:6⟧ | 검색된 메모리 패치를 flatten해 노이즈 latent와 함께 DiT에 문맥으로 주입(새 모듈 없음), 텍스트는 cross-attention |
| 14장 | ⟦14:2,10,11⟧ | 복습: Stable Diffusion은 텍스트를 cross-attention으로(2절), VLM은 비전 인코더 -> 커넥터 -> LLM에서 주입 방식(이어 붙임 또는 cross-attention)이 세 질문 중 하나(10절), pi0는 attention이 한 통(11절) |

### 5. 위치 정보: RoPE와 그 변형

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 2장 | ⟦2:8.2⟧ | Kontext에서 3D RoPE의 시간 오프셋으로 컨텍스트와 타깃 토큰을 구분 |
| 3장 | ⟦3:10⟧ | 카메라를 일급 조건으로: Plücker `(d, o x d)` 인코딩, 상대 표현(Relative Ray, UCPE) |
| 4장 | ⟦4:3.3⟧ | GenCeption이 추가한 학습 토큰에도 원래의 3D RoPE를 적용(공간 위치는 학습 가능) |
| 5장 | ⟦5:6.4⟧ | Cosmos 3의 3D MRoPE: 시간, 높이, 너비 좌표를 토큰마다 배정하고 시간을 실제 시간에 맞춤 |
| 9장 | ⟦9:기초8,2.4,9.5⟧ | Audio RoPE(같은 시각 = 같은 각도, 소프트), Aligned RoPE(길이를 정규화한 위치) |
| 10장 | ⟦10:5.4⟧ | 비디오의 시간 위치: M-RoPE(t, h, w 별도 ID)와 절대 시간 ID |
| 13장 | ⟦13:기초8,6,7⟧ | WarpRoPE는 값은 두고 RoPE 위치만 목표 뷰로 바꿈, PRoPE는 상대 카메라 변환을 attention에 넣음 |
| 14장 | ⟦14:9,10,13⟧ | 복습: 오디오 cross-attention에 RoPE를 붙인 구조(9절), 비디오 토큰마다 (시간, 높이, 너비) 좌표를 붙이는 M-RoPE(10절), MosaicMem의 Warped RoPE와 PRoPE(13절) |

### 6. KV cache: 이미 계산한 것을 저장해 재사용

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 5장 | ⟦5:3⟧ | 과거 토큰의 K, V를 저장해 재사용(causal에서 가능). 창/rolling KV cache로 무한 길이를 노림 |
| 7장 | ⟦7:7,9⟧ | 원래 추론 전용인 KV cache를 학습에도 써서 추론과 같은 계산을 함. rolling KV cache는 O(TL) |
| 10장 | ⟦10:기초3⟧ | LLM 디코딩에서 키와 값을 저장해 재사용. 토큰 수에 선형으로 메모리 증가 |
| 11장 | ⟦11:4.7,6.3⟧ | pi0는 바뀌지 않는 prefix의 K/V를 캐시하고 expert가 10 step 동안 읽음. Fast-WAM은 캐시된 영상 토큰을 읽으며 행동만 denoise |
| 13장 | ⟦13:기초3⟧ | 가장 기본적인 메모리. 비용은 n^2에 KV 메모리 선형 증가 |
| 14장 | ⟦14:7⟧ | 복습: 과거 토큰의 K, V를 저장해 재사용. rolling KV cache는 가장 오래된 KV를 내보내 윈도우를 밀고 비용이 `O(TL)`이며, 대가는 윈도우 밖을 잊는 것(13절의 메모리가 이를 이어받음) |

### 7. CFG와 guidance

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 1장 | ⟦1:기초5⟧ | `eps_무 + s(eps_조 - eps_무)`, s=3이면 (0.1,-0.2) + 3 x (0.3,0.3) = (1.0, 0.7). 모델 구조는 그대로, 학습 때 조건을 가끔 비움 |
| 2장 | ⟦2:5.5,5.6⟧ | 속도의 CFG `u~ = (1-w) u(x) + w u(x given y)`. w=1이면 guidance 없음, 커지면 충실도 상승, 다양성 감소 |
| 8장 | ⟦8:4⟧ | UniPi의 classifier-free guidance(조건부 점수에 (1+w), 무조건 점수에 -w를 곱해 더함)로 계획의 조건 충실도를 조절 |
| 9장 | ⟦9:5.12,4⟧ | 세 가이던스 비교(분류기, CFG, Audio Sync Guidance). ASG는 오디오 층을 건너뛴 출력을 빼서 오디오가 만든 차이를 증폭, 추가 학습 없음 |
| 14장 | ⟦14:4,9⟧ | 복습: classifier guidance에서 implicit classifier(조건부와 무조건 모델의 비)를 거쳐 classifier-free guidance `(1+w) eps(c) - w eps(null)`로(4절, 교수가 "잘 알아두시는 게 좋다"고 한 곳, 강의). Audio sync guidance는 `(1+w)v_full - w v_off`로 같은 꼴(9절) |

### 8. 자기회귀와 diffusion: 이어 쓰기와 한꺼번에 깨끗하게

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 1장 | ⟦1:기초3⟧ | 자기회귀는 조각을 하나씩 앞을 보고 뽑음(함수 호출 = 조각 수). 앞의 실수가 누적. diffusion은 수십~수백 호출 |
| 5장 | ⟦5:3.3⟧ | 인터랙티브 월드 모델은 causal 자기회귀로 프레임을 이어 감 |
| 7장 | ⟦7:기초1,1.5⟧ | 목표는 DiT의 화질 + AR의 스트리밍. forcing은 사전학습 DiT에 AR 능력을 post-training으로 넣음 |
| 9장 | ⟦9:2.3⟧ | 긴 영상은 autoregressive로 이어 만든다(강의) |
| 10장 | ⟦10:6⟧ | Chameleon은 AR 하나, Transfusion은 글 AR + 이미지 diffusion, Janus는 인코더 분리, BAGEL은 전문가 둘 |
| 11장 | ⟦11:3,4⟧ | OpenVLA는 행동을 토큰으로 순차 디코딩(AR), pi0는 연속 chunk를 flow matching으로 |
| 12장 | ⟦12:6.6⟧ | RL token의 Stage 1이 자기회귀 재구성 목적함수 |
| 14장 | ⟦14:6,7,10,11⟧ | 복습: 인터랙티브 월드 모델은 causal 이어 쓰기(6절), forcing은 그 학습법(7절). Transfusion은 글은 next-token, 이미지는 diffusion 손실(10절). OpenVLA는 행동 토큰, pi0는 연속 chunk(11절) |

### 9. 학습 조건과 추론 조건의 불일치: teacher forcing, exposure bias

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 5장 | ⟦5:3.5⟧ | 학습은 진짜 앞 프레임, 샘플링은 자기 출력이라 오차가 누적(GameNGen은 20-30스텝 뒤 붕괴). forcing은 이를 줄이는 기술군 |
| 6장 | ⟦6:기초4,4⟧ | M은 teacher forcing으로 학습, 꿈에서는 자기 출력이 입력. 6.5절은 이를 노출 편향과 같은 뿌리로 연결 |
| 7장 | ⟦7:2.2,4.2,5⟧ | TF/DF는 프레임별 denoising loss + 정답 조건이라 exposure bias를 학습에서 못 겪고, Self Forcing은 self-rollout으로 직접 다룸 |
| 10장 | ⟦10:기초3⟧ | LLM 학습의 teacher forcing: 이전 토큰을 정답으로 쓰고 한 번에 모든 위치를 학습 |
| 11장 | ⟦11:기초2⟧ | 모방 학습의 compounding error(작은 오차가 학습 때 못 본 상태로 이끎). DAgger가 줄이는 방법 |
| 12장 | ⟦12:6.6⟧ | 재구성 학습에서 디코더가 앞쪽 정답 z를 입력으로 받음(teacher forcing, 정지 기울기) |
| 14장 | ⟦14:6,7⟧ | 복습: 학습 입력과 생성 입력이 다르다(6절). 세 forcing은 조건 자리에 정답, 노이즈 섞인 정답, 자기 출력을 넣고 exposure bias는 정답 과거로 학습하고 자기 출력으로 생성할 때 오차가 누적되는 현상(7절) |

### 10. 모방 학습 대 강화학습

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 6장 | ⟦6:기초6,2⟧ | C는 에피소드 끝의 점수 하나(희박한 보상)로 기울기 없는 ES(CMA-ES)로 학습. V와 M은 풍부한 신호로 학습 |
| 8장 | ⟦8:기초2,12⟧ | UniPi의 역동역학은 (프레임, 행동) 쌍 회귀(지도 학습)로 보상 불필요. PhysWorld는 영상 기반 보상으로 잔차 RL(PPO) |
| 11장 | ⟦11:기초2⟧ | VLA는 대개 모방 학습(behavior cloning). 약점은 오차 누적과 다봉성(MSE의 평균) |
| 12장 | ⟦12:기초4,5,7⟧ | 모방의 한계에서 출발해 VLA를 동결하고 RL token 위의 작은 actor-critic만 RL로 학습. BC 정규화로 안전하게 개선 |
| 14장 | ⟦14:8,12⟧ | 복습: UniPi의 역동역학과 PhysWorld의 시뮬레이터 안 RL(8절). VLA는 모방 학습이라 마지막 구간에서 느리고 멈추고 실패하며, RL token 위의 작은 actor와 critic을 번갈아 학습(12절) |

### 11. 월드 모델, open loop와 closed loop

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 3장 | ⟦3:12.2⟧ | open loop는 조건이 생성 전에 전부 도착, closed loop는 프레임을 낸 뒤 도착. action이 closed loop이며 월드 모델로 가는 다리 |
| 4장 | ⟦4:4⟧ | 비디오 backbone에 세계가 들어 있다는 말은 가설. 행동 조건부 동역학인지는 직접 시험하지 않음 |
| 5장 | ⟦5:2.3⟧ | 이 수업의 월드 모델 = 액션에 반응해 영상을 이어 가는 closed loop 모델(교수가 중요하다고 짚음) |
| 6장 | ⟦6:기초2,2⟧ | 월드 모델 = V + M(C는 포함되지 않음). 행동에 필요한 것만 압축한 머릿속 세계 |
| 8장 | ⟦8:5,18⟧ | UniPi 논문의 실험은 open-loop였고 closed-loop(MPC)는 확장. 영상 정책과 월드 모델 RL의 비교표 |
| 11장 | ⟦11:5⟧ | WAM은 미래 관측과 행동을 함께 모델링하는 모델 |
| 13장 | ⟦13:1⟧ | 월드 모델의 두 요건은 현실 물리와 메모리. 메모리 문제는 "Out-of-Sight is not Out-of-Mind" |
| 14장 | ⟦14:6,13⟧ | 복습: 월드 모델 = 비디오 모델 + 프레임마다 도착하는 행동이고 open loop와 closed loop가 다름(6절). 길게 이어 쓰면 지나온 곳을 잊는 되돌아옴 문제(13절) |

### 12. 행동의 표현: action, action chunk

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 3장 | ⟦3:12.1⟧ | action은 사용자나 에이전트의 행동 입력(키 입력 등)이고 closed loop 조건. 프레임 t마다 a_t가 하나(방향키 4개면 이산 행동) |
| 8장 | ⟦8:기초4,5⟧ | UniPi는 두 장면 사이를 잇는 7차원 행동을 역동역학으로 회귀 |
| 11장 | ⟦11:기초4,기초5⟧ | 256 bin 토큰(OpenVLA), FAST(DCT + BPE, 700 -> 53토큰), 연속 chunk(pi0, H=50) |
| 12장 | ⟦12:4.5⟧ | 행동 chunk(C=10, 10 x 14 = 140) 위에서 critic과 actor를 학습해 신용 할당 연쇄를 10배 줄임 |
| 14장 | ⟦14:8,11⟧ | 복습: UniPi의 역동역학 `(x_t, x_{t+1}) -> a_t`(8절). OpenVLA는 7차원 x 256 bin 토큰, pi0는 chunk를 flow matching으로(11절) |

### 13. 무엇을 얼리고 무엇을 학습하나 (frozen 대 trained)

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 3장 | ⟦3:4,2⟧ | inflation은 이미지 prior를 얼려 움직임 크기가 제한됨. HARIVO는 보조 loss로 능력을 보존 |
| 4장 | ⟦4:기초4,2,3⟧ | Veo 3는 frozen 상태에서 프롬프트만으로 사용. GenCeption은 VAE와 텍스트 인코더만 얼리고 DiT와 학습 토큰, MLP를 학습 |
| 5장 | ⟦5:6.4⟧ | Cosmos 3는 두 탑 모두 사전학습 VLM에서 초기화하고, generator 사전학습 중 reasoner 탑은 얼림 |
| 9장 | ⟦9:2,9.3⟧ | Syncphony는 앞 블록 0-7을 얼려 외형 보존, 뒤 블록 8-23만 학습. JAM-Flow의 Audio-DiT는 F5-TTS로 초기화한 뒤 함께 학습 |
| 10장 | ⟦10:기초1,4.4⟧ | frozen이어도 gradient는 통과. 단계별 표: alignment는 connector만, instruction tuning은 connector + LLM |
| 11장 | ⟦11:3,7⟧ | OpenVLA는 비전 인코더를 학습해야 80.0(freeze 46.7). ImageWAM은 텍스트 tokenizer, LLM, VAE를 얼림 |
| 12장 | ⟦12:7⟧ | VLA와 RL token 인코더-디코더를 동결하고 작은 actor와 critic만 번갈아 학습 |
| 14장 | ⟦14:5,9,10,12⟧ | 복습: inflation은 이미지 모델을 얼리고 시간 층만 학습(5절), Syncphony는 앞 블록을 얼리고 뒤 블록과 오디오 projector를 학습(9절), VLM의 세 질문 중 하나가 무엇을 얼리나(10절), RL token은 VLA를 얼리고 작은 actor-critic만 학습(12절) |

### 14. 토큰화와 압축: 얼마나 줄여서 넘기나

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 3장 | ⟦3:5.2⟧ | latent를 2x2로 패치화하면 121프레임 720p가 111,600 토큰이 되고, 이 긴 열에 full 3D attention을 씀(Flash attention 덕) |
| 4장 | ⟦4:3⟧ | sparse 과제는 프레임당 1개의 학습 토큰(81개) + MLP로 숫자를 읽어 냄 |
| 9장 | ⟦9:기초3⟧ | 오디오를 모델이 먹는 형태로: feature, codec 토큰, latent(mel-spectrogram) |
| 10장 | ⟦10:5⟧ | 총 토큰 = 프레임당 토큰 x 프레임 수. 줄이는 두 축은 샘플링과 압축(pooling, LLaMA-VID 2토큰/프레임, 병합) |
| 11장 | ⟦11:기초4⟧ | 연속 행동을 토큰으로: binning(256), FAST 압축 |
| 12장 | ⟦12:6⟧ | VLA 마지막 층 임베딩(M x 2048)을 RL token 1 x 2048 하나로 요약하는 병목 |
| 13장 | ⟦13:기초2,9.2⟧ | 과거를 다 못 넣으니 고르기(검색), 압축, 문맥 밖 구조화 저장 중 하나가 필요 |
| 14장 | ⟦14:10,12⟧ | 복습: 비디오 VLM의 비용은 (프레임당 토큰) x (프레임 수)이고 예는 576 x 64 = 36,864(10절). RL token은 VLA 마지막 층 임베딩 `M x 2048`을 `1 x 2048` 한 벡터로 압축(12절) |

### 15. 평가: 장마다 무엇을 재나

| 장 | 위치 | 여기서의 뜻 |
|---|---|---|
| 1장 | ⟦1:기초6⟧ | FID, IS, CLIP score로 생성 모델을 평가 |
| 2장 | ⟦2:11⟧ | 직선성(곡률 S, IVD)과 1스텝 품질(FID, Precision, Recall) |
| 3장 | ⟦3:13⟧ | FVD, CLIPSIM, VBench, Wan-Bench, 사람 평가, 조건 제어에는 EPE와 PSNR |
| 4장 | ⟦4:기초3⟧ | success rate, pass@k, AbsRel, mIoU 같은 과제별 숫자를 읽는 법 |
| 5장 | ⟦5:7⟧ | 물리적 타당성 평가: VideoPhy, Physics-IQ, PhyWorldBench, WorldScore |
| 7장 | ⟦7:10⟧ | VBench Total, FPS, 지연, 사용자 선호, ablation |
| 8장 | ⟦8:6,16⟧ | UniPi의 task completion, PhysWorld의 usable video 비율과 성공률(서로 다른 지표) |
| 9장 | ⟦9:7⟧ | 기존 sync 지표의 문제와 CycleSync(영상 -> V2A -> 피크 시각 비교) |
| 10장 | ⟦10:7⟧ | MMMU, Video-MME, POPE. contamination, judge bias, text-only shortcut을 조심 |
| 11장 | ⟦11:6.7,9.13⟧ | LIBERO, RoboTwin 2.0. GPU와 사전학습, 시뮬레이션 대 실제 로봇이 논문마다 달라 직접 비교하지 않음 |
| 12장 | ⟦12:9⟧ | 성공률과 처리량(10분당 성공 횟수)을 함께 봄 |
| 13장 | ⟦13:8⟧ | RotErr, TransErr, FID, FVD, SSIM, PSNR, LPIPS, Dynamic. 표의 비교는 기반 모델과 데이터가 달라 완전히 공정하다고 가정하지 않음 |
| 14장 | ⟦14:6,9,11,13⟧ | 복습: Physics-IQ 최고 29.5점(6절), CycleSync(9절), LIBERO 97.6 대 93.5이며 변형 간 순위는 천장 효과 때문에 믿기 어려움(11절), RotErr, FVD, SSIM, Dynamic(13절) |
