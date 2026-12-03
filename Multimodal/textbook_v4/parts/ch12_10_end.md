
## 한 장 요약

### 문제 -> 해법 -> 결과

| 단계 | 내용 | 슬라이드 / 절 |
|---|---|---|
| 문제 | 시연으로 학습한 VLA는 정밀 구간("last millimeter")에서 느리고, 멈춤과 재시도가 있고, 작은 오차가 실패로 이어진다 | p5 / 2절 |
| 자연스러운 해법 | RL로 미세조정. 하지만 실제 로봇 RL은 시간, 노력과 마모, 몇 시간의 연습이 든다 -> **sample-efficient**해야 한다 | p6-p10 / 3절, 기초 3 |
| 기존 연구 | VLA 전체 RL은 데이터가 너무 많이 들고, 작은 모델 RL은 VLA의 일반화를 잃는다 | p11 / 3절 |
| RL 기초 | policy(actor), reward, critic(Q), Bellman, chunk 위의 TD 목표, replay buffer, TD3 | p13-p17 / 4절, 기초 1-3 |
| 핵심 아이디어 | sample-efficient RL은 **state representation**에 달렸다 -> VLA의 마지막 층 임베딩을 **RL token**(1 x 2048)으로 압축 | p18-p25 / 5-6절 |
| 학습 | Stage 1: 인코더-디코더를 **자기회귀 재구성 손실**로 학습(VLA 동결). Stage 2: **actor와 critic을 번갈아** 학습, actor는 VLA의 행동 chunk를 입력으로 받아 고침 + **BC 정규화** | p26-p28 / 7절 |
| 설정 | 과제 30~120초, critical phase 5~20초, 시연 1~10시간, RL 400~1000 에피소드(실제 로봇 15분~5시간) | p29-p30 / 8절 |
| 결과 | 정밀 구간 처리량 x2.7~x7.1, 속도 약 2~3.5배, 성공률 상승(screw 20% -> 65%, zip tie 35% -> 100%), baseline보다 우수, ablation 네 가지 모두 기여, 사람 시연보다 빠른 전략 | p31-p34 / 9절 |
| 정리 | 사전학습 VLA는 쉬운 과제는 100%에 가깝지만 느림. 로봇은 설정마다 문제가 다르고 구조는 아직 수렴하지 않음 | p36-p39 / 11절 |

### 방법 비교 표

| | 모방(BC, DAgger) | VLA 전체 RL | 작은 모델 RL (HIL-SERL 등) | **RLT** |
|---|---|---|---|---|
| 학습 신호 | 시연 행동 | 성공/실패 보상 | 성공/실패 + 시연 + 개입 | 성공/실패 + 개입 + VLA의 참조 행동 |
| 성능 상한 | 시연의 질 | 이론상 높음 | 높음(작은 모델의 한계) | 시연을 넘을 수 있음(Ethernet 사례) |
| 학습 대상 크기 | 큰 모델 | **수십억** 파라미터 | 작은 네트워크 | **작은 actor/critic (약 200만, 기초 5의 가정 계산)** |
| 데이터/시간 | 시연 시간 | 대규모 | 몇 시간 | **몇 분~몇 시간** |
| VLA 일반화 | 유지 | 유지 가능 | **포기** | **유지**(VLA 동결) |
| 사람 의존 | 시연 | 보상 | 보상, 개입 | 보상, 개입, 핸드오버, 리셋 |

### 설계 선택의 의미 한 장

| 설계 | 얻는 것 | 대가 |
|---|---|---|
| 병목 토큰(RL token) | RL이 소화할 크기, sample-efficiency | 미세 정보 보존의 간접 증거뿐 |
| VLA 동결 | 일반화 유지, 가벼운 학습 | 개선이 VLA 행동 근처로 제한될 수 있음 |
| 작은 MLP actor/critic | 적은 데이터로 빠르게 | 표현력 한계 |
| 참조 ã를 입력 + 정규화(beta) | 초기부터 안전하고 빠른 개선 | beta가 크면 상한 낮음, 작으면 이탈 위험 |
| 참조 dropout 50% | 복사 방지, 독립 경로 | 학습-추론 불일치(작음) |
| chunk 단위(C = 10) | 신용 할당 연쇄 10배 단축 | 한 chunk 동안 열린 루프 |
| 쌍둥이 critic, 목표망, UTD 5 | 적은 데이터를 짜내도 안정 | 설정 민감 |
| critical phase만 + 사람 핸드오버 | 데이터를 중요한 구간에 집중 | 사람 노동, 전환 오류 |

### 이 장의 정확한 숫자 모음 (논문 PDF 그래프에서 추출)

| 항목 | Base | RLT |
|---|---|---|
| 처리량 Full Screwdriver / Zip Tie | 1.7 / 2.8 | 14.0 / 13.0 |
| 처리량 Critical Screwdriver / Zip Tie | 6.7 / 16.9 | 39.0 / 120.0 |
| 처리량 Critical Ethernet / Charger | 147.0 / 136.0 | 400.0 / 600.0 |
| 성공률(%) Full Screwdriver / Zip Tie | 6.6 / 26.6 | 46.7 / 86.7 |
| 성공률(%) Critical Screwdriver / Zip Tie | 20 / 35 | 65 / 100 |
| 성공률(%) Critical Ethernet / Charger | 98 / 80 | 100 / 100 |
| Ethernet 에피소드 길이 중앙값 (Base / Teleop / RLT) | 228 | 66 (Teleop 146) |
| Ethernet baselines 성공률(%) / 처리량 | DAgger 100 / 180, HIL-SERL 0 / 0, PLD 40 / 45, DSRL 98 / 210 | RLT 100 / 400 |

### 수식 5줄 요약

1. RL token: z_rl = g_phi( [ z_{1:M}, e_rl ] )_{M+1}
2. 재구성: L_ro = E[ sum_{i=1}^{M} || h_phi( d_phi( [ z_rl, z-bar_{1:i-1} ] ) )_i - z-bar_i ||² ]
3. critic 목표: Q-hat = sum_{t'=1}^{C} gamma^{t'-1} r_{t'} + gamma^C E_{a'~pi_theta}[ Q_psi'(x', a') ]
4. critic 손실: L_Q = E[ (Q-hat - Q_psi(x, a_{1:C}))² ],  x = (z_rl, s^p)
5. actor 손실: L_pi = E[ -Q_psi(x, a_{1:C}) + beta || a_{1:C} - ã_{1:C} ||² ],  ã ~ pi_vla

## 용어집

(가나다, 알파벳 순서가 섞여 있다. 한글 용어를 먼저, 이어서 영문 용어.)

| 용어 | 뜻 |
|---|---|
| 가치 함수 V(s) | 상태 s에서 정책을 따를 때의 기대 반환. "이 상황이 얼마나 유리한가" |
| 고유수용 상태(proprioceptive state, s^p) | 로봇 자신의 몸 상태(관절 위치, 속도, end-effector pose). 영상과 별도로 actor/critic에 직접 들어감 |
| 과대추정(overestimation) | critic의 Q 값이 실제보다 부풀려지는 현상. 쌍둥이 critic의 최솟값으로 줄임 |
| 목표망(target network) | 온라인 critic을 천천히 따라가는 복사본. TD 목표를 안정시킴 |
| 반환(return) | 할인해서 더한 보상의 합 |
| 병목(bottleneck) | 정보가 통과해야 하는 좁은 지점. 여기서는 1 x 2048의 RL token |
| 보상(reward) | 행동 뒤 환경이 주는 점수. 이 장은 성공 1, 그 외 0의 희소 이진 보상 |
| 상태(state) | 지금 상황을 나타내는 숫자들 |
| 성공 판별기(reward/success classifier) | 영상에서 성공 여부(0/1)를 맞히는 분류기. HIL-SERL이 사용. 이 논문은 사람 라벨 |
| 신용 할당(credit assignment) | 최종 결과의 책임이 어느 행동에 있는지 가르는 문제 |
| 에피소드(episode) | 시작부터 성공/실패까지의 한 번의 시도 |
| 에이전트(agent) | 행동하고 학습하는 주체(정책) |
| 정책(policy) | 상태 -> 행동 규칙. 이 장에서 VLA 또는 RL actor |
| 지연된 정책 갱신 | actor를 critic보다 덜 자주 갱신(TD3). 이 장은 critic 2회당 actor 1회 |
| 처리량(throughput) | 10분당 성공 횟수. 성공률과 속도를 함께 반영 |
| 할인율(gamma) | 미래 보상을 깎는 계수. chunk 단위에서는 gamma^C. 이 논문에 값이 없음 |
| 행동 덩어리(action chunk) | 여러 스텝의 행동을 묶어 한 번에 내는 단위. VLA는 H = 50(1초), RL은 C = 10 |
| 환경(environment) | 에이전트 바깥의 세계 |
| action expert | VLA에서 VLM 본체 토큰을 참조해 flow matching으로 행동을 만드는 작은 transformer(pi 0.6에서 860M) |
| actor | 상태를 받아 행동을 내는 네트워크. 이 장의 RL actor는 VLA의 행동을 고치는 작은 MLP |
| alternating training | critic과 actor를 번갈아 갱신. 논문은 critic 2회당 actor 1회 |
| behavior cloning (BC) | 시연 행동을 지도학습으로 따라 하는 모방 학습 |
| BC regularizer | 정책 행동이 VLA 참조 행동에서 멀어질수록 벌점(beta ||a - ã||²) |
| Bellman 식 | Q(s,a) = r + gamma E[Q(s',a')]. 지금 가치 = 보상 + 할인한 다음 가치 |
| bootstrapping | (1) 제목: 사전학습 VLA를 발판으로 삼음. (2) TD: 추정치로 추정치를 고침. 서로 다른 뜻 |
| critic (Q-function) | 상태와 행동을 받아 미래 누적 보상의 기대를 예측하는 네트워크 |
| critical phase | 과제 중 정밀도 요구가 가장 높고 기본 VLA가 자주 실패하는 구간(5~20초) |
| DAgger | 실행 중 사람 개입 데이터를 모아 모방 학습하는 방법. 비교 대상 |
| DSRL | 확산/flow VLA의 잠재 노이즈 공간에서 RL로 조종하는 비교 대상 |
| e_rl | RL token 추출 시 인코더 입력에 붙이는 학습되는 특수 임베딩 |
| encoder-decoder | 입력을 압축(encoder)하고 복원(decoder)하는 구조. g_phi와 d_phi |
| flow matching | 노이즈에서 데이터로 가는 속도장을 학습하는 생성 방식. pi 0.6의 action expert가 사용 |
| gradient step | 파라미터 한 번 갱신 |
| h_phi | 디코더 출력을 2048차원 임베딩으로 되돌리는 선형 투영 |
| HIL-SERL | 시연, 성공 판별기, 사람 개입을 쓰는 실세계 RL 시스템. 비교 대상 |
| human-in-the-loop | 학습 중 사람이 라벨과 개입을 제공하는 구성 |
| intervention (개입) | 사람이 원격조종으로 로봇 행동을 덮어쓰는 것 |
| L_ro, L_Q, L_pi | 재구성 손실, critic 손실, actor 손실 |
| off-policy / on-policy | 다른 정책이 모은 데이터를 재사용함 / 현재 정책의 데이터만 씀 |
| offline RL / online RL | 모아 둔 데이터로만 학습 / 학습 중 실행하며 데이터를 모음 |
| offline-to-online | 먼저 모아 둔 데이터로 시작점을 만들고 온라인으로 이어 가는 틀 |
| pass-through | VLA 참조 행동 ã를 actor 입력으로 넘기는 것 |
| PLD (Probe-Learn-Distill) | 동결 VLA 위의 한 스텝 잔차 정책을 학습하는 비교 대상 |
| PPO | on-policy 정책 기울기 방법. 이 장의 방법은 아님 |
| Q 함수 | Q(s,a). 상태에서 행동을 먼저 한 뒤 정책을 따를 때의 기대 반환 |
| RECAP (pi*0.6) | VLA 전체를 advantage-conditioned 오프라인 RL로 학습하는 방법. 관련 연구 |
| reference action dropout | actor 입력의 참조 chunk를 확률적으로 0으로 가리는 기법(50%) |
| replay buffer | 과거 전이를 저장해 무작위로 뽑아 재사용하는 저장소 |
| residual (잔차) 정책 | 기본 행동에 더할 보정량만 학습하는 정책 |
| RL token (z_rl) | VLA 마지막 층 임베딩을 압축한 1 x 2048 벡터. RL의 state |
| RLT | RL Token 방법의 약칭 |
| sample efficiency | 적은 데이터(시도)로 학습하는 능력 |
| sg (stop-gradient) | 값은 쓰되 gradient를 막는 연산 |
| state representation | RL이 입력으로 쓰는 상태의 벡터 표현 |
| TD (temporal difference) | Bellman 우변을 목표로 삼아 Q를 학습하는 방식. 목표와 예측의 차이가 TD 오차 |
| TD3 | 쌍둥이 critic의 최솟값, 지연된 정책 갱신, 목표 정책 평활화로 과대추정을 줄이는 actor-critic |
| teacher forcing | 학습 중 자기 예측 대신 정답을 다음 입력으로 주는 방식 |
| UTD (update-to-data ratio) | 새 데이터 대비 gradient 갱신 횟수. 논문은 5 |
| VLA | Vision-Language-Action model. 영상과 언어를 받아 로봇 행동을 내는 모델 |
| warmup | 학습 전 VLA 정책으로 replay buffer를 미리 채우는 단계 |
| world model (월드 모델) | 환경이 행동에 따라 어떻게 변할지 예측하는 학습된 모델 |

## 더 읽을 거리

이번 작업에서 **직접 읽은** 논문과 읽은 범위는 다음과 같다.

1. Charles Xu, Jost Tobias Springenberg, Michael Equi, Ali Amin, Adnan Esmail, Sergey Levine, Liyiming Ke (Physical Intelligence). **RL Token: Bootstrapping Online RL with Vision-Language-Action Models.** arXiv 2604.23073 (v1 2026-04-24, v2 2026-04-30). 프로젝트: https://pi.website/research/rlt. **전문(본문, 알고리즘, 부록 B-C)을 읽고 PDF의 그래프를 벡터에서 추출**했다. 이 장의 중심 논문.
2. Scott Fujimoto, Herke van Hoof, David Meger. **Addressing Function Approximation Error in Actor-Critic Methods** (TD3). arXiv 1802.09477. 초록, 과대추정 절, 세 장치(쌍둥이 critic, 지연된 갱신, 목표 정책 평활화)와 구현 값, Fig. 1을 읽음.
3. Jianlan Luo, Charles Xu, Jeffrey Wu, Sergey Levine. **Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning** (HIL-SERL). arXiv 2410.21845. 훈련 과정(Fig. 3), 성공 판별기와 개입 절차(3.4-3.5절), 부록의 설정표를 읽음. 전체를 정독하지는 않음.
4. Physical Intelligence. **pi*0.6: a VLA That Learns From Experience** (RECAP). arXiv 2511.14759. 초록, 관련 연구, 예비 지식의 advantage-conditioned 정책 추출 부분, Fig. 1을 읽음. 전체를 정독하지는 않음.
5. **World Model for Robot Learning: A Comprehensive Survey.** arXiv 2605.00080 (v1, 2026-04-30). 개요와 "World Model for Reinforcement Learning" 소절을 읽음. 전체를 읽지는 않음.

**RL Token 논문이 인용했지만 이 장이 본문을 읽지 않은 것**(RL Token 논문의 서술을 통해서만 소개했다): DSRL(Steering Your Diffusion Policy with Latent Space Reinforcement Learning, CoRL 2025), Probe-Learn-Distill(PLD), ConRFT, Policy Decorator, GR-RL (arXiv 2512.01801), SimpleVLA-RL (arXiv 2509.09674), SERL, RL-100 (arXiv 2510.14830), DDPG (arXiv 1509.02971), Soft Actor-Critic (Haarnoja 등, ICML 2018), HG-DAgger (arXiv 1810.02890), pi 0 (arXiv 2410.24164). 더 깊이 알고 싶다면 이 순서로 읽기를 권한다. (1) TD3와 SAC로 off-policy actor-critic을 익히고, (2) HIL-SERL로 실제 로봇 RL의 실무를 보고, (3) RECAP으로 "VLA 전체를 RL로"의 반대편을 보고, (4) RL Token 논문의 부록과 프로젝트 페이지의 영상을 본다.
