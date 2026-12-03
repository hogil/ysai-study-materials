## 한 장 요약

![8장 개념 지도. 가운데 질문 "생성된 비디오에서 행동을 뽑을 수 있는가?" 아래에 UniPi와 PhysWorld 두 가지, 각각의 핵심 부품](figures/08_diag_concept_map.png)

(일: 직접 그린 도식) 위 그림은 장 전체를 한 장으로 줄인 것이다. 맨 위의 질문에서 **두 갈래**가 나뉜다. 왼쪽 UniPi(파란 상자)는 "비디오 = 계획, 역동역학으로 회귀, 보상 불필요"이고 그 아래 부품은 타일링과 계층적 계획, 작은 CNN 역동역학, 조합 일반화(60.1% 대 13.2%), 사전학습 효과다. 오른쪽 PhysWorld(초록 상자)는 "비디오 = 제안, 재구성 + 잔차 RL, 영상 기반 보상"이고 부품은 4D 점군에서 메시, VLM 질량/중력/충돌, 식 (8)(9) 보상, Veo3 usable 70%다. 맨 아래의 공통 한계 한 줄은 두 방식이 모두 영상의 품질과 행동으로의 변환 비용, 현실과의 차이에 묶여 있고 교수가 "현재로서는 괜찮지 않다, 해결하는 것이 풀어야 할 문제"라고 말했다는 것이다. (일, 강의)

그림에서 두 갈래의 **아래 부품 상자**는 이 장의 소절 이름과 일대일로 대응한다. 왼쪽 부품은 4-7절(tiling, 계층, 역동역학, 조합 일반화, 사전학습), 오른쪽 부품은 10-16절(점군/메시, 물성/중력/충돌, 보상, usable)이다. 시험 공부를 할 때 이 지도를 기억 속에서 다시 그려 보고, 각 상자 아래에서 수식과 숫자를 하나씩 떠올릴 수 있는지 점검하는 방식을 권한다. (일)

### 핵심 숫자 모음

| 항목 | 값 | 출처 |
|---|---|---|
| UniPi Table 1 (Seen Place / Seen Rel. / Novel Place / Novel Rel.) | 59.1 / 53.2 / 60.1 / 46.1 | 슬라이드 p13, 논문 |
| 최고 베이스라인 (같은 열) | 19.4 / 12.8 / 13.2 / 9.6 | 논문 Table 1 |
| Novel Place 배율 | $60.1/13.2\approx4.55$ | 일 |
| ablation (Place / Relation) | 13.2/12.4 -> 52.4/34.7 -> 53.2/39.4 -> 59.1/53.2 | 논문 Table 2 |
| 멀티태스크 Table 3 (Place Bowl / Pack Object / Pack Pair) | 51.6 / 75.5 / 45.7 | 논문 |
| 실세계 Table 4 (No Pretrain -> Pretrain) | FID 17.75 -> 14.54, FVD 288.02 -> 264.66, 성공 분류기 72.6 -> 77.1% | 논문 |
| UniPi 영상 모델 | 10x48x64 (8프레임 간격) -> 20x48x64 (4프레임 간격), 각 1.7B, T5-XXL 4.6B | 논문 부록 |
| 학습 | 200만 step, 배치 2048, lr 1e-4, TPU-v4 256개 | 논문 부록 |
| 역동역학 | Conv3x3 + 잔차 Conv 3층 + 평균 풀링 + MLP(128,7), 7차원 행동 | 논문 부록 |
| 실세계 데이터 | 사전학습: 14M 영상-텍스트, 60M 이미지-텍스트, LAION-400M. Bridge 7.2k (80/20) | 논문 |
| PhysWorld usable 비율 | Veo3 70 / Tesseract 36 / CogVideoX1.5-5B 4 / Cosmos-2B 2 (%) | 슬라이드 p34, 논문 Table I |
| PhysWorld 평균 성공률 | 82% (RIGVid 67, Gen2Act 46, AVDC 30) | 논문 Fig. 4 |
| 실패 분해 | RIGVid 67/18/10/5, PhysWorld 82/3/8/7 (성공/grasp/dynamics/tracking 또는 recon) | 논문 Fig. 6 |
| 물체 중심 vs 몸 중심 | 책 90 vs 30, 신발 80 vs 10 (%) | 논문 Table II |

### 핵심 식 모음

| 식 | 의미 |
|---|---|
| $a_t=f_{\text{inv}}(x_t,x_{t+1})$ | 역동역학: 연속한 두 관측 사이의 행동 |
| $\hat s=(1+\omega)s(\tau_k,k\mid c,x_0)-\omega s(\tau_k,k)$ | UniPi의 classifier-free guidance |
| $\min_{\alpha,\beta}\sum w_p(\alpha D'_0+\beta-D_0)^2$ (1) | 상대 깊이를 센서 깊이에 맞추는 스케일/이동 |
| $\mathbf R_{\text{grav}}=\exp([\mathbf u]_\times\theta)$ (2) | 받침면 법선을 월드 위에 맞추는 회전 |
| $\min_\tau\sum[\max(0,-\phi_{bg}(v+\tau\mathbf e_z))]^2$ (3) | 초기 침투를 없애는 수직 이동 |
| $\mathbf x^o_t=[\mathbf p^o_t,\mathbf q^o_t]$ (4) | 영상 속 물체 포즈(목표 궤적) |
| $\mathbf a_t=\mathbf a^{base}_t+\pi_\theta(\mathbf o_t)$ (5) | 잔차 RL |
| $r^{trk}=w_{pos}e^{-k_{pos}\|\mathbf p^{obj}-\mathbf p^o\|}+w_{ori}e^{-k_{ori}\|\mathbf q^{obj}-\mathbf q^o\|}$ (8) | 물체 추적 보상 |
| $r^{grasp}=-w_{grasp}\mathbf 1[\|\mathbf p^{ee}-\mathbf p^{obj}\|>\tau]$ (9) | 파지 보상(벌점) |

## 시험 대비 총정리

> **이 절은 필자가 직접 만든 학습용 정리이며, 교수가 공지한 시험 범위가 아니다.** 녹취에서 이 장의 퀴즈/기말 범위를 명시한 발언은 확인되지 않았다. 퀴즈 2가 이 주 다음(Week10)에 실시되었고 강의계획(p2)에서 "Physics, 퀴즈 2"로 묶여 있다는 사실만 확인된다. 녹취가 틀렸을 수 있으므로 실제 범위는 교수의 공지로 확인해야 한다. 아래 문제와 해답은 모두 필자의 (일)이다.

### A. 꼭 설명할 수 있어야 하는 개념

1. "Video model == policy?"가 성립하는 조건: 생성된 영상에서 제어 행동을 뽑을 수 있다면(p6).
2. MDP의 세 불편(환경별 상태, 보상 함수, 환경 x 에이전트별 동역학)과 UPDP의 대응(video == state, 보상 불필요, 교체 가능한 비디오 계획기)(p7).
3. UniPi 4단계: 첫 프레임 조건 + tiling(일관성) -> 계층적 계획(coarse-to-fine temporal SR) -> 역동역학(small, per-task) -> 행동 실행(H frames, 재계획)(p8-p12).
4. 평가 지표: task completion accuracy = 성공/실패. Place vs Relation, Seen vs Novel. VLM 판정의 문제(p13).
5. UniPi의 장점 네 가지와 굵게 강조된 두 가지(조합 일반화, 실세계 이전)(p14). 사전학습이 도움(p18). 결론 두 줄(p19).
6. VLM/VLA/이미지-영상 모델의 출력 비교(p21). UniPi의 약점: GT action-video 쌍(p22).
7. RL 복습: 에이전트-환경 고리, 실세계 RL의 어려움, PhysWorld의 대체(환경 -> 월드 모델, 보상 -> 재구성)(p23-p26).
8. PhysWorld 파이프라인 순서와 각 블록의 일(p27-p30): 이미지+문장 -> 영상 -> 깊이/4D 점군 -> 질감 메시 -> 물리 장면(VLM 질량, 중력 정렬, 충돌 최적화) -> 잔차 RL -> 실세계 zero-shot.
9. 보상 식 (8), (9)의 항별 의미(p33). 영상 생성기 품질(usable 비율)의 중요성(p34). 결론 두 문장(p35). 요약(p36).

### B. 서술형 문제와 모범 답안

**문제 1.** 고전 RL(MDP)의 세 가지 불편과 UniPi(UPDP)가 각각 어떻게 해결하는지 설명하라.
**모범 답안.** (1) 환경마다 상태 인터페이스가 달라 지식 공유가 어렵다 -> UniPi는 영상(이미지 열)을 공통 상태로 쓴다. (2) 과제마다 보상 함수를 설계해야 한다 -> 텍스트로 목표를 말하고 "잘함"의 기준은 영상 데이터가 암묵적으로 담는다. (3) 환경 x 에이전트마다 동역학 모델이 필요하다 -> 환경/에이전트 불문의 비디오 계획기를 공유하고 로봇별 작은 역동역학만 둔다. 단, 대가로 영상+텍스트 데이터가 필요하다(논문).

**문제 2.** UniPi의 영상 생성에서 tiling과 coarse-to-fine이 필요한 이유를 설명하라.
**모범 답안.** tiling은 첫 프레임을 모든 미래 칸에 복제해 입력 채널로 이어 붙여 시간이 지나며 물체의 색/위치가 변하는 drift를 막는다(각 칸이 같은 거리에서 원본을 본다). coarse-to-fine은 먼저 10프레임짜리 듬성듬성한 줄거리를 만들고 temporal super-resolution으로 사이를 채워 긴 지평의 계획을 두 개의 쉬운 문제로 나눈다. ablation에서 Relation 정확도가 34.7 -> 39.4(tiling), 39.4 -> 53.2(계층)로 올랐다.

**문제 3.** 역동역학의 정의, 학습에 필요한 데이터, UniPi의 약점을 설명하라.
**모범 답안.** 연속한 두 관측 $(x_t,x_{t+1})$에서 그 사이의 행동 $a_t$를 추정하는 모델이다. (프레임 열, 정답 행동) 쌍이 필요해 로봇별/과제별로 모아야 하며, 이것이 영상 생성기와 달리 구하기 어려운 라벨이다(p22). 작은 CNN이라 영상 모델과 독립적으로 학습되지만 데이터 수집 비용과 분포 이동 문제가 남는다.

**문제 4.** PhysWorld의 파이프라인을 순서대로 쓰고 각 단계의 목적을 설명하라.
**모범 답안.** (1) RGB-D 이미지+과제 문장 입력. (2) 영상 생성(Veo3): 물체가 어떻게 움직일지 제안. (3) MegaSaM 깊이 + 센서 깊이로 스케일/이동 보정 -> 역투영해 4D 점군. (4) 분리, 인페인팅, image-to-3D로 질감 있는 물체 메시, 배경 메시(object-on-ground 가정). (5) 정합 후 VLM으로 질량/마찰, RANSAC 중력 정렬, SDF로 충돌 최적화 -> 물리 시뮬레이터 장면. (6) FoundationPose로 영상 속 물체 포즈 열을 추출. (7) 잔차 RL(PPO): 기본 행동(파지+플래너)에 잔차를 더하고 영상 기반 보상으로 학습. (8) 실세계 zero-shot 실행.

**문제 5.** PhysWorld의 보상 식 (8)과 (9)를 설명하고 왜 과제에 무관한 보상인지 말하라.
**모범 답안.** (8)은 시뮬 물체의 위치/방향이 영상 속 물체의 위치/방향에 가까울수록 지수적으로 1에 가까운 값을 준다. (9)는 끝단과 물체의 거리가 임계값 $\tau$를 넘으면 $-w_{grasp}$의 벌점을 주어 안정적 파지를 유도한다. 목표 궤적이 영상에서 자동으로 오고 영상은 고정이므로 "고정 궤적에 맞추기"라는 같은 문제가 되어 식이 과제와 무관하다.

**문제 6.** UniPi와 PhysWorld의 핵심 차이를 비교하고 각각의 한계를 말하라.
**모범 답안.** UniPi는 비디오가 곧 계획이고 역동역학으로 행동을 회귀한다(행동 라벨 데이터, 개방루프 오차 누적, 느린 확산이 한계). PhysWorld는 비디오가 물체 움직임을 제안하고 재구성한 시뮬레이터 안에서 잔차 RL로 행동을 찾는다(Veo3급 생성기에 의존, 재구성 오차 7%, sim-to-real 격차가 한계). 8장 표 1-3 참조.

**문제 7.** 사람 손이 나오는 생성 영상을 로봇에 쓰려면 PhysWorld는 어떻게 하는가? 이 선택의 장단점은?
**모범 답안.** 손의 움직임이 아니라 물체의 포즈 궤적을 목표로 삼는다(object-centric). 장점: 환각된 손의 영향 제거, 가려짐에 강건(책 90 vs 30, 신발 80 vs 10). 단점: 영상 속 물체 궤적이 틀리면 그대로 따라가고, 몸 동작의 정보(힘, 방식)는 버린다.

### C. 계산 문제와 해답

1. 타일링: $x_0=[7]$, $H=4$, 잡음 $[0.1,-0.5,0.9,0.2]$. 모델 입력은? **답.** $(0.1,7),(-0.5,7),(0.9,7),(0.2,7)$.
2. guidance: $s_c=2.0,\ s_u=1.5,\ \omega=2$. $\hat s$는? **답.** $3(2.0)-2(1.5)=3.0$.
3. 역동역학 토이: 위치 열 $(3,4),(5,4),(5,1)$. 행동 두 개는? **답.** $(+2,0),(0,-3)$.
4. open-loop 성공확률: $p=0.97,\ N=10$. **답.** $0.97^{10}\approx0.737$ (0.97^2=0.9409, ^4=0.8853, ^8=0.7837, x0.9409 = 0.7374).
5. Table 1: Novel Relation에서 UniPi 대 최고 베이스라인(9.6)의 배율? **답.** $46.1/9.6\approx4.80$.
6. 역투영: $f=400$, $c=(300,200)$, 픽셀 $(500,300)$, $Z=2$. **답.** $X=(500-300)\cdot2/400=1.0$, $Y=(300-200)\cdot2/400=0.5$.
7. 식 (8) 위치항: $w_{pos}=1,\ k_{pos}=10$, 오차 0.2 m. **답.** $e^{-2}\approx0.135$.
8. 식 (9): $\tau=0.03$, 거리 0.04, $w_{grasp}=0.5$. **답.** $-0.5$ (0.04 > 0.03).
9. 중력 정렬: 법선과 $\mathbf e_z$의 내적이 $0.866$이면 회전각? **답.** $\arccos0.866=30^\circ$.
10. PPO clip: $\epsilon=0.2$, $r=0.7$, $A=-1$. **답.** $rA=-0.7$, $\text{clip}(0.7)=0.8$이므로 $0.8\times(-1)=-0.8$, $\min(-0.7,-0.8)=-0.8$.

### D. O/X 문제

1. UniPi의 논문 실험은 폐루프 재계획으로 수행되었다. **X** (개방루프).
2. UniPi는 학습에 보상 함수가 필요 없다. **O**.
3. UniPi의 모든 구성요소는 행동 라벨 없는 영상으로만 학습된다. **X** (역동역학은 행동 라벨 필요).
4. UniPi는 Seen에서 Novel로 갈 때 모든 열에서 성능이 떨어지지 않는다. **X** (Relation은 53.2 -> 46.1).
5. p17의 77.1%는 실제 로봇 성공률이다. **X** (성공 분류기의 판정).
6. PhysWorld의 RL은 처음부터 탐색하는 일반 RL이다. **X** (잔차 RL).
7. PhysWorld는 영상 속 손의 동작을 로봇에 대응시킨다. **X** (물체 포즈를 목표로).
8. PhysWorld의 정책은 이미지를 입력으로 받는다. **X** (상태 기반 벡터).
9. usable 70%는 PhysWorld의 최종 성공률이다. **X** (영상 필터의 통과 비율).
10. 식 (9)는 벌점이므로 loss이다. **X** (음수 부호를 붙인 reward).
11. 교수는 이 장이 퀴즈 2 범위라고 말했다. **X** (녹취에 없음).

### E. 교수가 강조한 지점 (녹취 기반, 오인식 가능)

| # | 강조 | 근거 (슬라이드/녹취) |
|---|---|---|
| 1 | 생성된 비디오에서 control action을 뽑을 수 있으면 비디오 모델이 정책 | p6, 07:02 |
| 2 | MDP의 세 불편과 "하나로 통합된" 대안, 통합 인터페이스 = 비디오 | p7, 09:38-16:23 |
| 3 | 첫 프레임을 모든 미래 프레임에 tile해 일관성 유지 | p9, 19:41-22:49 |
| 4 | 시간 축 super-resolution = 슬로모션, coarse-to-fine = plan | p10, 21:10 |
| 5 | inverse dynamics (inverse kinematics 비유), 작은 모델/태스크별 | p11, 24:48 |
| 6 | 평가는 FID/FVD가 아니라 과제 성공/실패. VLM 판정은 논란 | p13, 28:43-31:23 |
| 7 | novel 조합에서 baseline이 약하고 UniPi가 강함 | p14-p16, 31:23 |
| 8 | 텍스트 조건의 모호성은 미해결(개인 의견) | 41:58-43:28 |
| 9 | UniPi 한계: GT action-video pair, 태스크별 학습 | p22, 49:13 |
| 10 | PhysWorld: 월드 모델이 환경, reconstruction이 reward | p26, 53:36 |
| 11 | 비디오 생성기 품질이 중요(Veo3 70% vs Cosmos 2%), 공정성 비판 | p34, 1:06:15 |
| 12 | 결론: 영상은 물체 움직임 제안, 시뮬레이터는 물리 피드백 | p35 |
| 13 | "Video models == policy" | p36 |

## 용어집

| 용어 | 뜻 |
|---|---|
| 정책(policy) $\pi$ | 관측(과 목표)을 받아 행동을 내는 함수의 역할 이름 |
| 순차적 의사결정(sequential decision making) | 행동을 하나씩 내고 결과가 다음 입력이 되는 구조 |
| MDP | 상태, 행동, 전이, 보상으로 정의된 의사결정 틀(마르코프 가정) |
| 동역학(dynamics) | (상태, 행동) -> 다음 상태의 규칙 |
| 보상 함수(reward) | 행동의 좋고 나쁨을 수치로 주는 신호 |
| UPDP | Unified Predictive Decision Process. $\langle X,C,H,\rho\rangle$로 정의된 UniPi의 추상화 |
| UniPi | 텍스트로 안내되는 영상 생성 + 역동역학으로 구성한 범용 정책(Du 등, 2023) |
| PhysWorld | 생성 영상에서 물리 세계를 재구성하고 잔차 RL로 로봇을 학습하는 방법(Mao 등, 2025) |
| 정책 = 비디오 | policy-as-video: 정책의 출력을 영상 계획으로 두는 표현 |
| 조합적 일반화 | 학습에서 본 요소의 새로운 조합을 수행하는 능력 |
| 타일링(tiling) | 첫 프레임을 모든 미래 칸에 복제해 조건으로 쓰는 것 |
| 첫 프레임 조건 | 영상 생성을 현재 관측에서 시작하게 하는 조건 |
| temporal super-resolution | 시간 축 해상도(프레임 수)를 늘리는 모델 |
| coarse-to-fine | 큰 줄거리를 먼저 만들고 세부를 채우는 계층적 계획 |
| 역동역학(inverse dynamics) | $(x_t,x_{t+1})\to a_t$ |
| 순동역학(forward dynamics) | $(x_t,a_t)\to x_{t+1}$ |
| 순/역 기구학 | 관절각 <-> 끝점 좌표(기하) |
| classifier-free guidance | 조건부와 무조건부 denoiser를 섞어 조건을 강조하는 기법 |
| open-loop / closed-loop (MPC) | 계획을 끝까지 실행 / 실행 후 관측으로 다시 계획 |
| task completion accuracy | 과제 성공 비율 |
| Seen / Novel | 학습 때 본 / 본 적 없는 지시문 조합 |
| Place / Relation | 직접 놓기 / 다른 블록과의 관계로 놓기 |
| BC / TT / Diffuser | 행동 복제 / Trajectory Transformer / 궤적 확산 베이스라인 |
| ablation | 구성요소를 하나씩 빼거나 더해 기여를 재는 실험 |
| FID / FVD | 영상 분포 거리 지표(낮을수록 좋음) |
| Bridge 데이터셋 | 실제 로봇 조작 영상-텍스트 데이터(UniPi가 7.2k 쌍 사용) |
| VLM / VLA | 언어를 내는 모델 / 로봇 행동을 내는 모델 |
| zero-shot | 해당 과제의 실제 로봇 데이터 없이 바로 수행 |
| 깊이(depth) | 픽셀이 보는 점까지의 거리 |
| 점군 / 4D 점군 | 3D 점의 모임 / 시간 열이 있는 점군 |
| 역투영(un-projection) | 픽셀과 깊이를 3D 점으로 바꾸는 것 |
| 메시(mesh) | 면으로 이은 3D 표면 모델(textured mesh는 텍스처 포함) |
| MegaSaM | 단안 동적 영상에서 깊이와 카메라를 복원하는 방법 |
| 인페인팅 | 지운 영역을 그럴듯하게 채우는 이미지 생성 |
| SDF | 부호 있는 거리장(표면 밖 양수, 안 음수) |
| RANSAC | 이상치에 강건하게 평면 등을 맞추는 방법 |
| Huber 가중치 | 큰 오차의 영향을 줄이는 가중 |
| 물성(physical properties) | 질량, 마찰 등 물리 파라미터 |
| 중력 정렬 | 받침면 법선을 월드 위에 맞추는 회전 |
| 충돌 최적화 | 초기 침투를 없애는 수직 이동 |
| 시뮬-현실 격차 | 시뮬레이터에서 배운 것이 현실에서 어긋나는 현상 |
| 객체 중심(object-centric) | 물체의 움직임을 학습 목표로 삼는 것 |
| 잔차 RL | 기본 행동에 학습된 보정량을 더하는 RL |
| PPO | 확률비를 clip해 정책 갱신을 안정화하는 RL 알고리즘 |
| FoundationPose | 물체 6D 포즈 추정기 |
| usable video | 물체 포즈가 믿을 만하게 복원되는 생성 영상 |
| end-effector(ee) | 로봇 팔 끝의 작용 부분(그리퍼) |
| 사원수(quaternion) | 3D 방향을 나타내는 4개의 숫자 |
| 지시 함수 $\mathbf 1[\cdot]$ | 조건이 참이면 1, 거짓이면 0 |

## 더 읽을 거리

1. Du, Yang, Dai, Dai, Nachum, Tenenbaum, Schuurmans, Abbeel. *Learning Universal Policies via Text-Guided Video Generation*. NeurIPS 2023. arXiv 2302.00111. (UniPi; 이 장의 6-7절)
2. Mao, He, Wu, You, Sun, Wang, Bao, Chen, Guibas, Guizilini, Zhou, Wang. *Robot Learning from a Physical World Model*. arXiv 2511.07416 (2025). (PhysWorld; 10-16절)
3. Ho, Salimans, Gritsenko, Chan, Norouzi, Fleet. *Video Diffusion Models*. arXiv 2204.03458 (2022). (UniPi가 따른 Video U-Net)
4. Patel, Mohan, Mai, Jain, Lazebnik, Li. *Robotic Manipulation by Imitating Generated Videos Without Physical Demonstrations* (RIGVid). arXiv 2507.00990 (2025). (PhysWorld의 최강 베이스라인)
5. Ko, Mao, Du, Sun, Tenenbaum. *Learning to Act from Actionless Videos through Dense Correspondences* (AVDC). ICLR 2024.
6. Bharadhwaj 등. *Gen2Act: Human Video Generation in Novel Scenarios Enables Generalizable Robot Manipulation*. CoRL 2025.
7. Zhen, Sun, Zhang, Li, Zhou, Du, Gan. *Tesseract: Learning 4D Embodied World Models*. ICCV 2025.
8. Yang 등. *CogVideoX: Text-to-Video Diffusion Models with an Expert Transformer*. arXiv 2408.06072 (2024). Agarwal 등. *Cosmos World Foundation Model Platform for Physical AI*. arXiv 2501.03575 (2025).
9. Ha, Fu, Tan, Levine, Tan. *Learning to Walk in the Real World with Minimal Human Effort*. (슬라이드 p24의 출처 표기, 해상도가 낮아 저자 철자는 확인 불가)
10. Schulman 등. *Proximal Policy Optimization Algorithms* (PPO, PhysWorld 참고문헌 [72]). 12장(RL Token)과 11장(VLA), 5-6장(월드 모델)의 해당 절과 함께 읽으면 좋다.

## 부록: 읽기 안내

### A. 출처 태그

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글 |
| (슬라이드 이미지) | 슬라이드나 논문 그림에서 읽은 내용 |
| (논문) | UniPi와 PhysWorld 논문 PDF를 직접 읽고 확인한 내용 |
| (강의) | 교수가 한 말(녹취에서 확인된 취지) |
| (일) | 필자가 직접 한 계산, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 필자의 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 녹취, 논문에서 확정할 수 없는 것 |

### B. 녹취 오인식 정정

녹취는 CLOVA 자동 전사이며 오인식이 매우 많다. 이 장은 용어와 숫자를 슬라이드와 논문 기준으로 썼다.

| 녹취의 표기 | 이 장의 해석 | 근거 |
|---|---|---|
| 관드리스 | inverse dynamics | 문맥(24:48), 슬라이드 p11 |
| 폴리스 / 폴리시 | policy | 문맥 |
| 유니파이, 피즈 월드 | UniPi, PhysWorld | 슬라이드 p4 |
| 리마인드 | (Google) DeepMind | 문맥(저자 소속) |
| 비디오 3 / do 3D / to 3 | Veo3 | 슬라이드 p34 |
| 코스모스 | Cosmos | 슬라이드 p34 |
| VNM | VLM | 슬라이드 p31 |
| 엔데이터, 앤드 이펙터 | end-effector | 슬라이드 p33 |
| 서포트 포트 | support normal(받침면 법선) | 슬라이드 p32 |
| 피딕스 | physical AI | 문맥(01:32) |
| "16개 아니면 64밀리어" | 16B 또는 64B로 읽히나 단위/숫자 확정 불가 | 전사 L410 |
| "랩트 포고 비디오" | 다른 비교 비디오 모델(CogVideoX 등)을 가리키는 듯, 확정 불가 | 전사 L406 |

### C. 슬라이드와 이 장의 절

| 슬라이드 | 내용 | 절 |
|---|---|---|
| p1 | 표지 | (제외) |
| p2-p4 | 강의계획, 개요, 목차 | 1 |
| p5-p6 | UniPi 소개, 핵심 질문과 도식 | 2 |
| p7-p8 | MDP vs UPDP, 단계 목차 | 3 |
| p9-p10 | 첫 프레임 tiling, coarse-to-fine | 4 |
| p11-p12 | 역동역학, 행동 실행 | 5 |
| p13-p16 | 평가, 장점, 조합적 일반화 | 6 |
| p17-p19 | 실세계 이전, 사전학습, 결론 | 7 |
| p20-p22 | PhysWorld 소개, VLM/VLA/I2V, UniPi 약점 | 8 |
| p23-p26 | RL 복습 | 9 |
| p27 | PhysWorld 개요 | 10 |
| p28 | 시뮬레이션 환경 생성 | 11 |
| p29 | Run RL | 12 |
| p30 | Deploy | 13 |
| p31-p32 | 물성, 중력 정렬, 충돌 최적화 | 14 |
| p33 | 보상 | 15 |
| p34-p36 | usable 비율, 결론, 요약 | 16 |
| p37 | 다음 주 예고(퀴즈 2, 오디오-비디오 모델) | (제외, 아래 설명) |
| (Q&A) | 질의응답, 열린 문제 | 17 |
| (종합) | 두 방식 비교 | 18 |

슬라이드 제외: **p1**(표지)과 **p37**("Next week: Quiz 2, audio-video models" 한 줄의 예고 페이지). 나머지 35쪽은 모두 그림으로 실었다. p37의 내용은 다음과 같다. 퀴즈 2와 오디오-비디오 모델(9장)이 다음 주 주제라는 예고다.

### D. 해결된 불확실성과 남은 불확실성

**v2 판 대비 바로잡은 것 (논문을 직접 읽고 확인)**

1. UniPi의 논문 실험은 **개방루프**이며 슬라이드의 되돌이 화살표는 MPC 확장이다(논문 Sec. 3.2).
2. PhysWorld의 RL은 처음부터 탐색이 아니라 **잔차 RL**(기본 행동 + 보정, PPO)이다. 상태 기반 정책, 관측 구성(식 6), 계획 보상 $r^{plan}$도 논문에서 확인.
3. usable 비율은 모델/과제 조합당 **10개**를 생성해 잰 값이다.
4. Tesseract는 로봇 데이터로 미세조정한 4D 체화 세계 모델이다(논문 설명).
5. UniPi Table 2(ablation), Table 3(멀티태스크), Table 4(실세계)와 Fig. 3-9, 부록의 하이퍼파라미터를 추가했다.
6. p17의 77.1%는 실제 로봇이 아니라 생성 영상에 대한 **성공 분류기** 판정이다.
7. UniPi는 Novel Place에서는 떨어지지 않지만 **Novel Relation에서는 7.1점 떨어진다**.
8. 퀴즈 범위 단서(녹취 L25-26)를 부록과 2절에 반영했다(범위 명시는 없음).

**남은 불확실성**

1. 녹취에서 Cosmos의 "Veo3에 상응하는 크기"의 숫자와 단위("16개 아니면 64밀리어")를 확정할 수 없다.
2. 슬라이드 p16의 막대(Novel Relation 약 41)와 논문 Table 1(46.1)의 차이는 그래프 해석 오차로 추정되지만 확정하지 못했다.
3. PhysWorld 실세계 실행 시 정책 입력(물체 포즈)을 어떻게 얻는지, 어떤 로봇을 쓰는지는 논문 본문에서 확인되지 않았다. UniPi 역동역학의 정확한 입력(한 장인지 두 장인지)과 합성곱 채널 수도 확인 불가.
4. 이 장은 퀴즈/기말 범위를 확정하지 않는다.

### E. 이 장의 그림 자료

슬라이드 35쪽(p2-p36)과 그 확대 crop, 슬라이드 안의 원본 이미지 추출본, 두 논문의 그림과 표, 직접 그린 도식을 실었다. 그림 생성 코드는 `tools/v4_ch08_extract.py`(추출/crop), `tools/v4_ch08_diags_a.py`와 `tools/v4_ch08_diags_b.py`(도식)이며 장은 `tools/v4_ch08_build.py`로 조립한다.
