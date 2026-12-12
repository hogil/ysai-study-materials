## 모델 계열 한눈 비교

1~13장에 흩어진 모델을 같은 열로 늘어놓았습니다(14장은 이를 되짚는 복습이라 새 모델이 없고, 복습 위치만 표마다 한 줄로 달았습니다). 칸의 내용은 각 장의 `한 장 요약`과 `한 쪽 요약`의 표를 줄여 옮긴 것이고, 새 수치는 없습니다. `학습 / 동결`은 무엇을 새로 학습하고 무엇을 얼리는지, `실패와 한계`는 그 장이 스스로 적은 약점입니다. 숫자는 논문, 사전학습 여부, GPU가 달라 서로 직접 비교하지 않습니다(11장 한 쪽 요약의 주의와 같은 이유).

### 표 1. 생성 모델 다섯 계열과 적은 스텝으로 만드는 길 (1, 2장)

| 계열 | 무엇을 학습하나 | 샘플 만드는 법 | 호출 수 | 장점 | 단점 / 한계 | 위치 |
|---|---|---|---|---|---|---|
| 자기회귀 | 조건부 확률 p(다음 조각 given 앞) | 조각을 뽑아 문맥에 붙여 반복 | 조각 수만큼 | 분포를 명시적으로 모델링, 언어에 강함 | 느림, 앞의 실수가 뒤에 누적 | ⟦1:page⟧ |
| VAE | 인코더 + 디코더, z 분포 | z ~ N(0,1)을 디코더에 | 1회 | 안정적 학습, 잠재 공간 | 출력이 흐릿한 경향 | 〃 |
| GAN | 생성자 대 판별자 | z를 생성자에 | 1회 | 선명, 빠름 | 불안정 학습, 모드 붕괴 | 〃 |
| Diffusion | score 또는 노이즈 eps | 노이즈에서 단계적 제거 | 수십~수백 | 품질과 안정적 학습 | 느림 | 〃 |
| Flow matching | 경로의 속도장 | 노이즈에서 속도를 따라 적분 | 직선이면 1~소수 | diffusion의 발전, 소수 step 가능 | 경로가 휘면 step 필요 | 〃 |

| 방법 (2장) | 경로 | 학습 대상 | 대표 NFE / 1스텝 | 한계 |
|---|---|---|---|---|
| DDPM | VP(휨) | 노이즈 `eps` | 수백~천(Lipman 표: 264-274 적응형) | 반복이 많음 |
| FM w/ OT (1-rectified) | 직선 보간(교차 때문에 휨) | 속도 `X_1 - X_0` | CIFAR-10 NFE 142, 1스텝 FID 378 | 완전한 직선이 아님 |
| 2-rectified (reflow) | 거의 직선 | 속도(가짜 쌍) | 1스텝 FID 12.21 | full-step 악화, drift |
| conic (balanced) reflow | 더 곧음 + 실제 분포 정렬 | 속도(가짜 + 실제 쌍) | 1스텝 FID 5.98 | `zeta_max`가 데이터셋에 의존, 이미지 한정 |
| FLUX.1 Kontext | rectified flow 목적 | 속도 | 증류 후 소수 스텝 | reflow가 아닌 선형 보간 + 증류, 컨텍스트 토큰 이어 붙이기 |

위치: ⟦2:page⟧. 복습에서 다시 짚은 곳은 ⟦14:2,3,4⟧(diffusion, flow matching과 reflow, guidance)입니다. 1장의 조종 기법(Prompt-to-Prompt는 어텐션 지도 고정, Visual Style Prompting은 후반 self-attention의 K, V 교체, ControlNet은 복사본 + zero convolution만 학습, DreamBooth/DCO/MuDI는 미세 조정)은 `한 장 요약`의 `조종 기법의 비교` 표에 같은 열(풀려는 문제, 조건의 형태, 학습 여부, 얻는 것과 잃는 것)로 정리돼 있습니다(⟦1:sum⟧).

### 표 2. 비디오 생성, 범용 비전, 월드 모델, forcing (3~7장)

| 모델 (장) | 입력 -> 출력 | 조건을 넣는 법 | 학습 / 동결 | 강점 | 실패와 한계 |
|---|---|---|---|---|---|
| HARIVO (⟦3:2⟧) | 이미지 모델 + 시간 층 -> 비디오 | 프레임별 텍스트 토큰(K=3), MG sampling | 이미지 모델은 얼리고 시간 층과 mapping network 학습, 보조 loss(`L_reg`, TRS, decoupled contrastive) | 이미지 모델의 능력 보존 | inflation의 세 한계: 2D VAE는 시간 중복을 못 줄임, factorized attention, 얼린 prior가 움직임 크기를 제한 |
| Video-native (⟦3:5⟧) | 텍스트(+첫 프레임) -> 3D causal VAE latent -> 비디오 | cross-attention 대 in-context, VLM recaption으로 학습 캡션 정제 | 비디오 데이터로 직접 학습 | 시간 압축(8x 공간, 4x 시간), 대각선을 직접 보는 full 3D attention | 연산이 큼(full 3D 대 factorized 30.7배), 학습은 긴 캡션이고 추론은 짧은 문장이라 prompt rewriter 필요 |
| Veo 3 zero-shot (⟦4:2⟧) | 첫 프레임 + 지시문 -> 8초 영상(사람이 해석) | 프롬프트 | 가중치를 얼림(어떤 과제도 위해 학습하지 않음) | 62개 과제의 폭, Veo 2 -> 3 향상 | 프롬프트 민감, SOTA 미달, 어느 프레임이 답인지 불명, 블랙박스 |
| GenCeption (⟦4:3⟧) | 입력 영상 + task 이름 -> dense는 RGB 영상, sparse는 학습 토큰 + MLP의 숫자 | 텍스트가 과제 선택자 | VAE와 텍스트 인코더는 얼림, DiT와 학습 토큰, MLP를 학습 | 1 step(t=0), 7x~500x 적은 데이터 | joint training 악화, RGB로 못 담는 출력, 큰 모델 |
| GameNGen (⟦5:3⟧) | 최근 64프레임 + 액션 -> 다음 프레임 | 액션 임베딩이 text cross-attention을 대신 | Stable Diffusion 1.4 기반, 맥락 잡음 증강(최대 0.7) | DOOM 실시간(4스텝 20 FPS) | 게임 하나, 20-30스텝 뒤 붕괴 |
| DIAMOND, Genie (⟦5:2⟧) | 액션 -> 다음 프레임 | DIAMOND는 adaptive group norm, Genie는 잠재 액션 8개 코드 | DIAMOND는 월드 모델 안에서 RL, Genie는 라벨 없는 영상으로 | DIAMOND는 Atari 100k 평균 1.46, Genie는 라벨 불필요 | DIAMOND는 소형, Genie(11B)의 잠재 액션은 실제 키 입력이 아님 |
| Cosmos 3 (⟦5:6⟧) | 5모달리티 -> 이해, 생성, 액션 | Reasoner(AR, causal)와 Generator(diffusion, Full Attention)가 층마다 attention 공유 | 두 탑을 사전학습 VLM에서 초기화, generator 사전학습 중 reasoner 탑은 얼림 | 이해-생성-액션 통합, 합성 데이터와 정책 | 큰 모델(16B/64B), DM이 양방향이라 프레임 단위 실시간이 아님 |
| PERSIST (⟦5:8⟧) | 액션 -> 3D 월드 프레임을 거친 영상 | World Denoiser -> Camera Model -> World Projection -> Pixel Denoiser | 명시적 3D 상태를 가짐 | 장기 일관성, 화면 밖 동역학 | 정답 3D 지도 필요, 유한 영역, 실시간 아님 |
| UniState (⟦5:9⟧) | 물체 6자유도 변환 + 카메라 -> 영상 | 메모리와 개입을 한 월드 좌표계에, SAJG 가이던스, TAA 증강 | Cosmos3-Nano I2V 위의 어댑터 | 물체와 카메라를 분리해 제어 | 깊이 품질 의존, 시야 밖 상호작용 불가 |
| V + M + C (⟦6:2⟧) | 관측 64x64x3 -> 행동 3개 | C가 [z, h]를 읽음 | V(ConvVAE)와 M(LSTM + MDN)은 풍부한 신호, C(867개)는 CMA-ES | C가 작고 906 ± 21 | M의 용량(파국적 망각), 꿈에서 정책이 M의 허점을 이용하는 cheating |
| Teacher Forcing (⟦7:3.1⟧) | 과거 프레임 -> 다음 프레임 | 조건 자리에 clean 정답 | 프레임별 denoising loss(MSE) | 안정적이고 병렬 | 추론 때 만나는 입력(자기 출력)과 다름, exposure bias |
| Diffusion Forcing (⟦7:3.2⟧) | 〃 | 프레임마다 다른 노이즈를 섞은 정답 | 프레임별 denoising loss | 불확실한 조건까지 연습, 노이즈 = 부분 마스킹 | 정답 기반이라 exposure bias를 못 겪음 |
| Self Forcing (⟦7:6⟧) | 〃 | 모델이 만든 프레임(self-rollout), 학습 중 KV cache | 롤아웃 전체의 분포 매칭 loss(DMD, SiD, GAN), Wan2.1-T2V-1.3B에 post-training | 17.0 FPS, 지연 0.69초, VBench Total 84.31 | 윈도우 밖을 잊음, 14B teacher에 의존, 학습이 chunk 단위 순차 |

복습에서 다시 짚은 곳: 비디오 모델과 zero-shot은 ⟦14:5⟧, 월드 모델은 ⟦14:6⟧, 세 forcing은 ⟦14:7⟧.

### 표 3. 영상으로 행동을, 영상에 소리를 (8, 9장)

| 모델 (장) | 입력 -> 출력 | 조건을 넣는 법 | 학습 / 동결 | 강점 | 실패와 한계 |
|---|---|---|---|---|---|
| UniPi (⟦8:4,5⟧) | 텍스트 + 첫 프레임 -> 영상 계획 -> 7차원 행동 | 첫 프레임을 모든 칸에 tiling, classifier-free guidance, coarse-to-fine | 영상 확산은 영상+텍스트로, 작은 CNN 역동역학은 (프레임, 행동) 쌍으로 따로 학습 | Novel Place 60.1 대 최고 베이스라인 13.2, 보상 불필요 | 행동 라벨 필요, 개방루프 오차 누적(`p^N`), 느린 확산, 영상 오류가 곧 행동 오류 |
| PhysWorld (⟦8:10,12⟧) | 기성 I2V 영상 -> 4D 점군 -> 메시 -> 물리 장면 -> 잔차 RL | 영상은 물체 목표 궤적의 제안, 영상 기반 보상 | 영상 생성기는 학습 없음, 시뮬레이터 안에서 정책만 PPO | 실세계 zero-shot, 평균 성공 82% | 생성기 품질(usable Veo3 70, Cosmos-2B 2 %), 재구성 오차 7%, sim-to-real 격차 |
| Syncphony (⟦9:2,3,4⟧) | 첫 프레임 + 텍스트 + 오디오 -> 영상 | 텍스트는 joint self-attention, 오디오는 뒤 블록의 audio cross-attention + Audio RoPE | Pyramid Flow 블록 0-7 얼림, 8-23 학습, Motion-aware Loss와 ASG | 소리 시각에 맞는 움직임 타이밍, CycleSync에서 사람 순위와 일치 | 영상 -> 오디오 불가, 움직임 크기 = 오디오 대응 가정, V2A 의존 지표 |
| JAM-Flow (⟦9:9⟧) | 텍스트, 참조 오디오, 참조 모션 중 일부 -> 입 keypoint 모션 + mel | 두 DiT의 joint attention(층의 절반), Aligned RoPE, 비대칭 마스크 | Motion-DiT(LivePortrait keypoint로 사전학습), Audio-DiT(F5-TTS로 초기화), inpainting loss | 입력 조합이 달라도 한 모델, 20초 영상 생성 45초 | 얼굴과 음성 한정, 노이즈 데이터, 두 길이가 크게 어긋나면 립싱크가 깨짐 |

복습에서 다시 짚은 곳: UniPi와 PhysWorld는 ⟦14:8⟧, Syncphony의 두 loss와 가이던스와 CycleSync는 ⟦14:9⟧(JAM-Flow는 복습 슬라이드에 없음).

### 표 4. 비전 인코더, connector, 통합 모델 (10장)

| 모델 | 한 줄 핵심 | 시각 정보 주입 | 학습 / 동결 | 한계 |
|---|---|---|---|---|
| CLIP (⟦10:2.1⟧) | 이미지와 글을 같은 공간에 정렬(대칭 InfoNCE, 4억 쌍) | 임베딩 비교 | 두 인코더 함께 학습 | 이미지당 전역 벡터, counting과 공간 관계에 약함 |
| SigLIP (⟦10:2⟧) | softmax를 쌍별 sigmoid로 | 임베딩 비교 | 동일 | 전역 벡터 한계 동일 |
| Flamingo (⟦10:3.3⟧) | learned query로 64 토큰 | LM 블록 사이 gated cross-attention(0 초기화) | 인코더(NFNet)와 LM 얼림 | 구조 복잡, LM의 환각 상속 |
| BLIP-2 (⟦10:3.4⟧) | Q-Former 32 query | 입력 앞 soft prompt | 인코더와 LLM 얼림, Q-Former(188M)만 | in-context 약함, 32토큰 병목 |
| LLaVA(-1.5) (⟦10:3.5⟧) | GPT-4가 만든 지시 데이터 + MLP projector | 입력 줄에 이어 붙임(576 토큰) | 1단계 projector만, 2단계 projector + LLM | 고정 해상도 |
| Qwen2-VL (⟦10:3.7⟧) | 임의 해상도 + 2 x 2 병합 | 입력 줄 + M-RoPE | 3단계(ViT -> 전체 -> LLM) | 큰 입력은 토큰 폭증 |
| Chameleon (⟦10:6.1⟧) | 모두 이산 토큰(early fusion), 한 AR transformer | 한 줄 | 전부 학습, QK-Norm 등 | VQ 디테일 손실, 불안정 |
| Transfusion (⟦10:6.2⟧) | 한 transformer에 두 loss(L_LM + 5 L_DDPM) | BOI/EOI로 감싼 연속 패치, 이미지 안은 양방향 | 한 모델 | 생성이 여러 step |
| Janus (⟦10:6.3⟧) | 이해는 SigLIP, 생성은 VQ로 인코더 분리 | 두 adaptor | 3단계 | 규모 1.3B, 384px |
| BAGEL (⟦10:6.4⟧) | 이해 전문가와 생성 전문가(MoT), 공유 self-attention | 공유 multi-modal self-attention | alignment -> PT -> CT -> SFT | world navigation 정의 모호 |

복습은 ⟦14:10⟧(CLIP의 대칭 InfoNCE, SigLIP, 공통 틀, 비디오 토큰 예산, Transfusion)입니다. 위 표의 Flamingo, BLIP-2, LLaVA-1.5, Qwen2-VL은 복습 p45의 공통 틀 비교로, Chameleon, Janus, BAGEL은 p47(Transfusion)의 해설에서 같은 흐름으로 설명됩니다. 위치: ⟦10:sum⟧(`한 장 요약`의 같은 표에 슬라이드 쪽수, 데이터, 핵심 loss까지 있음). 학습 단계별 대상은 alignment가 connector만, instruction tuning이 connector + LLM, preference가 주로 LLM입니다(⟦10:4.4⟧).

### 표 5. VLA와 그 위의 RL (11, 12장)

| 모델 (장) | 행동 | 가중치 / 학습 | 추론 | 강점 | 실패와 한계 |
|---|---|---|---|---|---|
| OpenVLA (⟦11:3⟧) | 이산 토큰 7개 순차 디코딩 | Prismatic-7B를 통째로 fine-tuning(비전 인코더 학습 80.0 대 freeze 46.7) | 약 6 Hz | 단순, LLM 도구 재사용 | 느리고 chunk 불가, 고빈도 과제에 못 씀 |
| pi0 (⟦11:4⟧) | 연속 flow, chunk H=50 | PaliGemma 3B + action expert 300M(가중치 별개, attention 공동) | prefix 1회 + expert 10 step(73 ms) | 50 Hz 숙련 작업, 깊은 조건화 | 두 부분 구조, 10 step 반복 |
| WAM (⟦11:5⟧) | 연속 flow | Joint(함께 생성), IDM(영상 먼저), LingBot-VA(영상-행동 교차) | 영상 3 step 후 행동 10 step(LingBot-VA) | 미래를 그릴 줄 알면 행동도 잘 낼 것이라는 가설 | LingBot-VA는 느리고 복잡 |
| Fast-WAM (⟦11:6⟧) | 연속 flow | 학습은 영상 + 행동 joint, 5x5 mask로 행동이 미래 영상을 못 봄 | `f_0` 한 번 + 행동 10 step(190 ms) | LIBERO 97.6, RoboTwin 91.8, 이득은 학습 때의 영상 co-training | 미래 foresight 없음 |
| ImageWAM (⟦11:7⟧) | 연속 flow | 이미지 편집 backbone의 K/V를 action expert가 읽음, tokenizer, LLM, VAE는 얼림 | 263 ms(A6000), FastWAM-IDM 대비 지연 1/4 | 가볍고 지시와 변화가 맞닿는 prior | 끝 프레임 하나라 경로 정보 없음, 백본 의존 |
| RL Token (⟦12:6,7⟧) | VLA의 참조 chunk(C=10)를 actor가 고침 | VLA와 RL token 인코더-디코더를 동결, actor와 critic만 학습 | 상태 x = (z_rl, s^p) | 정밀 구간 처리량 x2.7~x7.1, 시연보다 빠른 전략 | 사람 노동(보상, 개입, 리셋), 개선이 VLA 행동 근처로 제한될 수 있음 |

| 방법 (12장) | 학습 신호 | 학습 대상 | VLA 일반화 |
|---|---|---|---|
| 모방(BC, DAgger) | 시연 행동 | 큰 모델 | 유지 |
| VLA 전체 RL | 성공/실패 보상 | 수십억 파라미터 | 유지 가능하나 데이터가 너무 듦 |
| 작은 모델 RL(HIL-SERL 등) | 성공/실패 + 시연 + 개입 | 작은 네트워크 | 포기 |
| RLT | 성공/실패 + 개입 + VLA의 참조 행동 | 작은 actor/critic | 유지(VLA 동결) |

복습은 OpenVLA, pi0, WAM, Fast-WAM, ImageWAM이 ⟦14:11⟧, RL token이 ⟦14:12⟧입니다. 위치: ⟦12:sum⟧, 결과 그래프 읽기는 ⟦12:9⟧(Q2-Q4 그래프는 Ethernet 한 과제).

### 표 6. 월드 모델의 메모리 (13장)

| | 명시적(Explicit) | 암묵적(Implicit) | MosaicMem(hybrid) |
|---|---|---|---|
| 저장 | 3D primitive(점, 복셀, 3D 가우시안), 모델 밖 3D 캐시 | 포즈가 붙은 프레임(또는 압축 토큰), 모델 latent | 3D 위치를 가진 latent 패치 |
| 쓰기 / 읽기 | 깊이 추정 후 3D로 lift / 광학 투영 또는 렌더 | 프레임 + 포즈 추가 / FOV 규칙 + attention | 패치별 깊이로 lift / 보이는 패치 선택 + Warp -> attention |
| 조건 주입 | ControlNet, latent concat | 프레임 축 토큰 연결 | 토큰 연결 + PRoPE |
| 강점 | 기하 일관성, 카메라 정확도, 편향 감소 | 동적, 비강체, 미분 가능 | 두 장점 + 편집, 패치별 독립 갱신 |
| 실패 양상 | 움직이는 물체에서 캐시가 틀어짐, 오차 누적 | 카메라 오차, drift, 느림, 흐릿한 압축 | 큰 회전에서 메모리 부족(PRoPE 필요), 3D 추정기 의존 |

복습은 ⟦14:13⟧(슬라이드 p57-p60)이고 결론은 "장점이 있는 부분에 각각 사용"입니다. 위치: ⟦13:3,4,5⟧, 한눈 요약은 ⟦13:sum⟧. 표 1(RotErr 등) 숫자는 ⟦13:8⟧에서 읽는 법과 함께 봅니다. 위의 여섯 표에서 공통으로 반복되는 질문은 같습니다. 입력은 무엇이고, 조건은 어디로 들어가며, 무엇이 얼려 있고, 어떤 가정이 깨지면 실패하는가입니다.
