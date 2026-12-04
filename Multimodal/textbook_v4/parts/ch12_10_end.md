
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

## 부록: 읽기 안내

이 부록은 장의 맨 앞에 있던 읽기 안내(태그 설명, 슬라이드와 절의 대응, 학습 목표 등)를 내용 그대로 옮겨 모은 것이다. 본문을 읽는 데 꼭 필요하지 않으므로 필요할 때 찾아본다.

### 한 문장으로 먼저

로봇용 거대 모델(VLA)은 사람이 보여 준 시연을 흉내 내며 배운다. 그래서 넓은 일은 그럭저럭 하지만, 커넥터를 포트에 꽂는 **마지막 1 mm**에서는 느리고, 멈칫하고, 가끔 실패한다. 이것을 로봇이 **스스로 시도해 보며 점수를 받아 고치는 방법(강화학습, RL)** 으로 해결하고 싶다. 문제는 실제 로봇으로 하는 RL이 시간, 마모, 사람 손을 많이 먹는다는 점이다. 이 장의 논문 **RL Token**(Physical Intelligence, 2026)은 거대 VLA를 **얼려 둔 채**, 그 속마음을 **한 개의 작은 벡터(RL token, 1 x 2048)** 로 요약해 꺼내고, 그 벡터와 VLA의 행동 제안을 입력으로 받는 **아주 작은 신경망 둘(actor, critic)** 만 온라인으로 학습해서, 정밀한 구간의 속도를 최대 약 3배, 어려운 과제의 성공률을 크게 올린다. (논문, 슬라이드)

### 이 장은 무엇이고 무엇이 아닌가

- 이 장은 **강의 녹취가 아니라 교재**다. 뼈대는 (a) 강의 슬라이드 40쪽 PDF와 (b) 슬라이드가 인용한 논문들이다. 슬라이드 그림을 보여 준 바로 아래에서 상자와 화살표, 수식, 그래프를 하나씩 풀어 쓴다. 녹취는 `> 🎓 강의 메모:` 상자의 짧은 곁다리로만 쓴다.
- 이 장은 **RL을 한 번도 배운 적 없는 독자**를 위해 쓰였다. 그래서 본론(슬라이드 순서)에 들어가기 전에 `## 기초 다지기`에서 강화학습을 **처음부터** 다룬다. 에이전트, 보상, 가치 함수, TD 오차, replay buffer, 모방 학습과 RL의 관계까지를 작은 숫자 예로 손계산한다. 강의에서 교수는 수강생 대부분이 RL을 들은 적이 없다는 것을 확인하고 이 부분을 길게 설명했다. 이 장은 그보다 더 천천히 간다.
- VLA(영상과 글을 받아 로봇 행동을 내는 모델)와 모방 학습의 자세한 내용은 **11장**에서 다룬다. 이 장은 필요한 만큼만 짧게 복습한다(`기초 5`와 `4절`).
- 이 장은 슬라이드 한 장을 **한 번**씩 다룬다. 슬라이드에 없는 세부(텐서 모양, 알고리즘, 하이퍼파라미터, 정확한 수치)는 원 논문 *RL Token: Bootstrapping Online RL with Vision-Language-Action Models* (arXiv 2604.23073)을 전문 읽고 보충했으며 (논문) 태그를 붙인다.

### 학습 목표

이 장을 마치면 다음을 설명하고 손으로 계산할 수 있어야 한다.

1. 강화학습의 구성 요소(agent, environment, state, action, reward, episode, return, discount, policy, value, Q)를 3-상태 격자 예로 직접 계산한다.
2. 정책 기울기, 가치 기반, actor-critic의 차이와 critic이 도움이 되는 이유, TD 오차와 목표망, TD3의 세 장치를 숫자 예로 설명한다.
3. on-policy와 off-policy, replay buffer, sample efficiency의 뜻과, **실제 로봇 RL이 왜 그렇게 비싼지**를 항목별로 말한다.
4. 모방 학습과 RL의 장단점, "기본 정책을 먼저 만들고 RL로 다듬는다"는 틀(offline-to-online, human-in-the-loop, 성공 판별기)을 설명한다.
5. 거대 VLA를 온라인으로 직접 미세조정하기 어려운 이유와 "잔차/작은 정책으로 고친다"는 말의 뜻을 설명한다.
6. **RL token**이 무엇이고, VLA 어디에서 어떻게 뽑히며(인코더-디코더 병목, 재구성 손실, 모양 1 x 2048), 무엇을 담는지 블록 단위로 설명한다.
7. 작은 actor와 critic이 무엇을 보고(RL token, 고유수용 상태, VLA의 참조 행동 덩어리) 무엇을 내는지, 행동 덩어리 길이(VLA 50, RL 10)가 왜 다른지, 참조 행동 정규화(beta)가 무엇을 맞바꾸는지 설명한다.
8. 학습 루프(워밍업, replay, UTD, 사람 개입, 보상)를 순서대로 말하고, 실험 결과(Ethernet 등)와 ablation을 **논문 PDF에서 읽어 낸 정확한 값**으로 해석한다.
9. 각 설계 선택(왜 병목 토큰인가, 왜 VLA를 얼리나, 왜 작은 망인가, 왜 참조 행동에 묶나)이 **무엇을 얻고 무엇을 잃는지**, 무엇이 깨질 수 있는지 말한다.

### 출처 태그

문장 끝에 정보의 출처를 짧게 붙인다. 공부할 때는 (슬라이드)와 (논문)을 가장 믿고, (일)과 (추정)은 이해를 돕는 필자의 보충으로 읽는다.

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글 |
| (슬라이드 이미지) | 슬라이드나 논문의 그림, 그래프, 수식을 읽은 것 |
| (논문) | RL Token 논문(arXiv 2604.23073)과 슬라이드가 인용한 논문에서 이번에 확인한 내용 |
| (강의) | 교수가 한 말(녹취에서 확인된 것만) |
| (일) | 필자가 직접 계산한 토이 예, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 필자의 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 녹취, 논문 어디에서도 확정할 수 없는 것 |

### 이 판에서 달라진 점과 자료의 한계

- **그래프 값을 눈으로 읽지 않았다.** 논문 PDF의 그래프(Fig. 4-9)는 벡터 그림이다. 막대 높이, 곡선의 점, 히스토그램 막대를 PDF 안의 그리기 명령에서 **직접 계산**해 이 장의 모든 수치를 얻었다. 그래서 `약`이 필요 없는 값이 대부분이다(오차는 그림 눈금 해상도 수준, 약 +-0.2). 값 추출 코드는 `tools/v4_ch12_figs.py`에 있다. (논문, 일)
- **논문 판(版).** 논문은 v1(2026-04-24)과 v2(2026-04-30) 두 판이 있다. 두 PDF의 텍스트를 단어 단위로 비교하니 arXiv 표기(판과 날짜)를 빼면 동일했다. 슬라이드가 인용한 문장은 두 판에 모두 같다. 그러므로 "슬라이드가 어느 판을 따랐는가"는 내용상 문제가 되지 않는다. (논문, 일: 직접 비교)
- **녹취.** 이 장의 강의 메모는 사용자가 올린 **CLOVA Note 자동 전사**(2026-11-23 수업, 58분 5초, 이하 CLOVA)를 1차 근거로 하고, 필자가 앞서 만든 Whisper 전사(v2 51분 8초, v1)로 교차 확인했다(round C). 메모의 시각(예: 30:07)은 CLOVA의 시각이다. CLOVA는 용어 오인식이 아직 많지만 수업 전체를 담는다. **Whisper 녹음 파일은 CLOVA 시각 약 6:30-6:46에서 시작**(교수가 로봇 팔 파손 일화를 말하던 도중)하므로 수업 앞 6분 반(퀴즈 안내, pi 0 소개, 과제와 "마지막 1 mm"의 설명)이 없었다. 이전 판의 "녹음이 수업 도중에 시작한다"는 이 때문이다. 두 기계 전사가 일치하면 더 믿고, 갈리면 갈린다고 적는다. 어느 쪽도 정답이 아니며 기술적 주장은 슬라이드와 논문이 우선한다. CLOVA 파일 머리말의 요약은 훑어본 사람이 쓴 것이라 근거로 쓰지 않았다(예: "다음 주 퀴즈"는 본문에서 직접 확인했다). 아래 오인식은 슬라이드로 바로잡는다.

| 녹취의 표기 | 이 장의 해석 | 근거 |
|---|---|---|
| "액션 부분은 800k였나"(CLOVA와 Whisper v2가 같게 적음) | action expert **860M**(슬라이드). 두 녹취가 같으므로 교수의 K/M 혼동일 수도 있다(추정) | 슬라이드 p12 |
| "1 바 2048"(CLOVA), "1x2"(Whisper v2) | RL token의 모양 **1 x 2048** | 슬라이드 p20 |
| "백퍼로퍼게이션", "페퍼로파게이션"(CLOVA), "SAC 프로파게이션"(Whisper v2) | **back-propagation**(역전파) | 문맥 |
| "눈꽃송이를 있는 그에 있어서는"(CLOVA 43:03) | "불꽃이 있는 곳에서는"(추정). p26에서 학습 표시는 불꽃이고 눈꽃송이(얼림)는 p28 Stage 2의 encoder-decoder에 있다 | 슬라이드 p26, p28 |
| "아래 토큰", "RL 토큰", "리플레이 후버", "크리틱/큐티/뷰틱" 등 | RL token, replay buffer, critic 등. CLOVA는 용어 철자가 자주 흔들리며 이 장은 슬라이드의 표기를 쓴다 | 슬라이드 |
| "나사 받기", "스크롤", "차절", "58자의 액션" | 나사 조이기(screw), charger, 50 Hz의 액션(추정) | 문맥 |
| "400밀리언의 젠마라서" | 슬라이드는 SigLIP 400M + Gemma 4B. 교수가 숫자를 읽은 부분이 불분명하다 | 슬라이드 p12 |
| "다음 주에 뵙겠습니다"(Whisper v2의 끝) | CLOVA와 Whisper v1에는 그 자리에 퀴즈 안내가 있다. v2가 그것을 빠뜨렸다. 이전 판은 v2에 근거해 퀴즈 언급을 지웠으나 그것은 잘못이었다 | 아래 `시험·퀴즈 관련 강의 언급` |

- **교수의 말과 슬라이드가 어긋난 곳**은 해당 절에서 바로잡는다. CLOVA로 다시 확인한 결과: (1) 행동 chunk 50과 10의 혼동은 **실제로 한 말**이다(CLOVA 30:07-30:50, 4절 p16). (2) "6000/50 = 40초"는 **교수의 말실수가 아니다**. Whisper v1에만 있던 오류이고 CLOVA는 48:02에서 "1500 나누기 50이면 30초, 6천 나누기 50이면 120초"로 바르게 말한다(8절 p29). (3) "디코더가 원래 이미지와 language instruction을 복원한다"도 **말실수가 아니다**. CLOVA 39:42는 "원래의 이미지 임베딩이 나오도록 reconstruction"이고 language instruction은 40:06의 별개 문장이며, v1이 두 문장을 이어 붙였다(6절 p20). RL token을 "원본 이미지의 복원"으로 오해하기 쉽다는 점은 학생의 흔한 혼동이라 그대로 바로잡아 둔다(12.2절 8번). 그 밖에 교수가 스스로 기억이 불확실하다고 밝힌 곳은 z_rl의 첨자 범위(40:06)와 슬라이드의 색(41:15)이고, "action chunk가 통째로 actor"라는 말은 43:46에 했다가 44:32에 "별도 네트워크"라고 스스로 바로잡았다. Whisper v2 중간의 "다음 영상에서 만나요"는 환각으로 보이며 CLOVA에 없다.
- 슬라이드에서 제외한 쪽: **p1(표지)과 p40("끝")**. 나머지 p2-p39는 모두 해당 절에 그림으로 싣는다.

### 시험·퀴즈 관련 강의 언급 (강의, CLOVA 기계 전사)

수업 녹취에서 퀴즈, 시험, 기말, 중간, 범위, 출제, 공지, 과제 제출과 관련된 말을 모두 찾아 적은 것이다. 인용은 (강의)이며 자동 전사라 틀릴 수 있고, 시험 범위를 정하는 근거로 쓰면 안 된다.

| 시각(CLOVA) | 녹취의 말(발췌) | 읽기 |
|---|---|---|
| 0:00-0:37 | "다음 주에 문제를 보려고 계획을 따르는 것을 많이 중요시하셨던 것 같은데 일단 계획을 따르지 못해서 혹시 다음 주에 퀴즈를 보면 못 보시는 분 다음 주에 어이 이시나요? 네 그다음 주에 와서 보실 수 있게" | 문장이 깨져 있다. 다음 주 퀴즈, 못 보는 사람이 있는지 묻는 말, 그다음 주에 와서 볼 수 있게 한다는 말로 읽힌다. "계획을 따르는 것" 부분은 뜻을 알 수 없다(확인 불가). |
| 56:46-57:53 | "제가 오늘 일정이 너무 폼이었어 가지고 퀴즈 준비를 못했는데 다음 주에 퀴즈를 보고 이거 못 보신 분은 그다음 주에 오시면은 수업 끝나고 제가 낚시해서 볼 수 있게 해드리겠습니다. 질문 있으신 분" | "폼이었어"는 "복잡해서"로 읽힌다(Whisper v1: "오늘 일정이 너무 복잡해서 다음주에 퀴즈를 보겠습니다. 그리고 못 보신 분은 그 다음 주에"). "낚시해서"는 뜻이 불분명하며 "수업 끝나고 따로 볼 수 있게 해 주겠다"는 말로 읽힌다. |

- **요약**(강의, 기계 전사 기준): 이번 주(11/23)는 일정 때문에 퀴즈 준비를 못해 퀴즈를 하지 않았고, **다음 주에 퀴즈를 보며**, 못 보는 사람은 **그다음 주 수업이 끝난 뒤** 볼 수 있다. 이 장의 이전 판은 "다음 주 퀴즈" 언급을 지웠으나, 그 근거였던 Whisper v2가 끝을 빠뜨린 것이었고 CLOVA와 Whisper v1은 이를 확인해 준다.
- **말하지 않은 것**: 퀴즈의 범위, 형식, 시간, 비중, 중간/기말시험과의 관계는 녹취에 **없다**. 이 장은 퀴즈 범위에 대해 아무것도 주장하지 않는다. "시험", "기말", "출제", "범위"라는 말은 CLOVA 본문에 한 번도 나오지 않으며(`중간`은 "중간 레이어", "중간 언어 표현"의 뜻), 과제 제출 같은 다른 공지도 없다.
- 이 장 끝의 `스스로 점검`과 `한 장 요약`은 필자가 만든 학습 도구이며 퀴즈 출제 범위의 예측이 아니다.
- 57:53의 한 줄("kf2에서 아 그냥 rf2는 인테리어를 해 원낙")은 알아들을 수 없어, 질문 시간에 질문이 있었는지 확인할 수 없다.

### 슬라이드와 이 장의 절

| 슬라이드 | 내용 | 이 장의 절 |
|---|---|---|
| (사전) | 강화학습, actor-critic, off-policy, 모방과 RL, 작은 정책 정제 | 기초 다지기 1-5 |
| p2-p3 | 논문 소개, 논문 선정 이유(imitation vs RL) | 1절 |
| p4-p5 | 네 개 과제, 문제 정의("last millimeter") | 2절 |
| p6-p11 | 도전 과제(실제 로봇 RL의 예산)와 기존 연구의 한계 | 3절 |
| p12-p17 | 사전 지식: VLA(pi 0.6), RL의 세 요소, RL 과정, Bellman, chunk critic, replay buffer와 TD3 | 4절 |
| p18-p19 | sample-efficient online RL은 state representation에 달렸다 | 5절 |
| p20-p25 | RL token의 정의와 인코더-디코더, 식 (1), (2) | 6절 |
| p26-p28 | 학습 2단계, critic 목적함수, RL policy 목적함수 | 7절 |
| p29-p30 | 실험 설정(과제 길이, critical phase, 시연량, RL 에피소드) | 8절 |
| p31-p34 | 결과 Q1-Q4 | 9절 |
| p35 | 더 읽을거리(월드 모델 서베이) | 10절 |
| p36-p39 | take home, "딴 얘기" 3개 | 11절 |
| (종합) | 시스템 전체 흐름, 설계 선택의 의미, 한계, 미해결 사항 | 12절 |
| (끝) | 한 장 요약, 용어집, 더 읽을 거리 | 마지막 세 절 |

![논문 Fig. 1(논문 그림). 데이터 -> RL token을 가진 VLA -> 온라인 RL(actor, critic) -> 최종 RL 정책(나사, zip tie, Ethernet과 전원 꽂기). 출처: Xu 등, RL Token, Fig. 1](figures/12_paper_rlt_fig1.png)

**이 그림은 이 장 전체의 지도다** (논문 Fig. 1, 논문 그림). 왼쪽에서 오른쪽으로 네 칸이다.

1. **Data(데이터)**: 사람이 원격조종으로 모은 시연 영상 몇 장. 로봇이 어떤 일을 하는지 보여 준다.
2. **VLA with RL Token**: 아래쪽 `VLA`(= 비전, 언어 입력과 `action expert`)가 있고, 그 위로 `encoder`, `RL token`(노란 상자), `decoder`가 올라간다. 즉 VLA에 **작은 인코더-디코더**를 덧붙여 `RL token`을 꺼낸다. 이 칸이 6절(p20-p25)의 주제다.
3. **Online RL**: 가운데 초록 원형 화살표 둘레에 로봇이 있고, 위에 `critic`(value Q(s,a)), 아래에 `actor`(action chunk)가 있다. RL token이 위로 가서 critic과 actor의 입력이 되고, actor가 낸 행동 덩어리가 로봇을 움직이며, 그 결과가 다시 학습에 쓰인다. 이 칸이 7절(p26-p28)의 주제다.
4. **Final RL Policy**: 학습이 끝난 결과. 나사(screw), 케이블 타이(zip tie), Ethernet과 전원(power) 꽂기의 사진이다. 2절과 9절에서 본다.

이 한 장이 말하는 설계의 요점은 "**거대 VLA는 그대로 두고(왼쪽 아래), 그 위에 가벼운 RL(오른쪽)을 얹는다**"이다. (일: 해석)
