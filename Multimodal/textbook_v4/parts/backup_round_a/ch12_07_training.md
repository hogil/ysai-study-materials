
## 7. 학습 2단계와 RL 목적함수 (슬라이드 p26-p28)

p26, p27, p28은 같은 레이아웃에 요소를 더하는 build다. **Stage 1**(RL token 만들기)과 **Stage 2**(critic과 actor 학습)를 나란히 놓는다. 그림의 아이콘은 **불꽃 = 학습 중(trainable), 눈송이 = 동결(frozen)** 이다(슬라이드 이미지).

### 7.1 Stage 1: VLA가 RL 인터페이스를 드러내도록 적응시킨다 (p26)

![p26 Training. Stage1: Adapting the VLA to expose an RL interface. 그림 속 encoder-decoder 상자에 빨간 테두리와 불꽃 아이콘, 아래에 식 L_ro와 "Autoregressive reconstruction objective"](figures/12_p26.png)

**슬라이드가 말하는 것** (슬라이드, 슬라이드 이미지): 제목 "Training". **Stage1 - "Adapting the VLA to expose an RL interface"**. 그림(p20의 축소판)에서 **encoder-decoder 부분만 빨간 테두리와 불꽃**이 붙었고 아래에 6.6절의 L_ro 식이 있다.

![p28 왼쪽 확대: Stage 1 그림과 L_ro, Autoregressive reconstruction objective](figures/12_p28_crop_c.png)

**풀어 읽기**: VLA에 RL이 접속할 수 있는 **단자(interface)** 를 만드는 단계다. 학습되는 것은 encoder g_phi, decoder d_phi, h_phi, e_rl이다. 학습 데이터는 **시연**이고 손실은 L_ro 하나다(선택적으로 VLA 미세조정 손실을 더함). 여기서는 보상도, 로봇의 새 움직임도 필요 없다. **이미 있는 시연 영상만으로 할 수 있는 오프라인 단계**라는 점이 중요하다.

> 🎓 강의 메모: 교수는 학습을 이렇게 설명했다. "이 밑에 있는 VLA 부분은 잠시 멈춰 놓고(녹취 표현), RL token을 만드는 encoder, decoder 부분을 학습한다." (슬라이드 p26의 불꽃은 encoder-decoder 상자에 붙어 있고 VLA 본체에는 아이콘이 없다. 여기서 말하는 '멈춤'은 VLA를 L_ro에 대해 고정한다는 뜻이다.)

### 7.2 Stage 2: Critic과 RL Policy를 학습한다 (p27)

![p27 Training 계속. 왼쪽 Stage1(불꽃 encoder-decoder) 옆에 오른쪽 Stage2: Training "Critic" and "RL Policy". 이번에는 encoder-decoder에 눈송이, 오른쪽 위에 보라색 상자 Critic Q_psi(불꽃)와 Actor pi_theta(불꽃)](figures/12_p27.png)

**그림 읽기** (슬라이드 이미지): 왼쪽은 Stage 1(불꽃 encoder-decoder). 오른쪽은 **Stage 2 "Training 'Critic' and 'RL Policy'"** 다. 같은 VLA 그림이 한 번 더 있고 이번에는 **encoder-decoder 상자에 눈송이(동결)** 가 붙었다. 오른쪽 위의 보라색 상자 둘이 **Critic Q_psi(불꽃)** 와 **Actor pi_theta(불꽃)** 다. (슬라이드 p30에서 Stage 2 제목이 'Criting'으로 오타가 난 부분은 "Critic"이다.)

| | VLA 본체 (pi 0.6) | encoder-decoder (RL token) | Actor pi_theta | Critic Q_psi |
|---|---|---|---|---|
| Stage 1 | (선택적 SFT, alpha > 0이면 갱신) | **학습** (L_ro) | 없음 | 없음 |
| Stage 2 | **동결** | **동결** | **학습** (L_pi) | **학습** (L_Q) |

두 단계가 **순서대로** 진행되고, Stage 2에서는 앞 단계의 결과가 고정된 "읽기 전용 표현"이 된다. 이렇게 하면 Stage 2의 학습 대상이 **작은 두 네트워크뿐**이라서 5절의 비용 문제가 풀린다. 또 하나의 효과는 **critic의 목표가 흔들리지 않는다**는 것이다. 상태 표현이 RL 중에 바뀌면 같은 장면의 x가 달라져 TD 목표가 불안정해지는데, 동결하면 이 문제가 없다(일).

### 7.3 Stage 2의 입력, 손실, 번갈아 학습 (p28)

![p28 Training 최종. Stage2: Alternating training "Critic" and "RL Policy". x = (z_rl, s^p), Proprioceptive state information이 Critic과 Actor로 들어가고, Actor의 a_{1:C}가 Critic으로, VLA의 action chunk a~_{1:C}가 Actor로 들어간다. 오른쪽: Critic objective, RL policy objective(BC regularizer)와 주황색으로 강조된 논문 문장](figures/12_p28.png)

![p28 확대(가운데): Stage 2의 상태 x, Critic, Actor, 행동 a_{1:C}와 VLA의 참조 행동 a~_{1:C}의 연결](figures/12_p28_crop_a.png)

**그림 읽기: 블록과 화살표** (슬라이드 이미지, 확대본):

1. **x = (z_rl, s^p)**: RL의 **상태 입력**이다. z_rl(RL token)과 **s^p "Proprioceptive state information"**(고유수용 상태)을 **이어 붙인 것**. 두 줄의 화살표가 x에서 **Critic과 Actor 양쪽**으로 간다.
2. **Actor pi_theta(불꽃)**: x와 **VLA가 낸 행동 chunk a~_{1:C}** 를 입력으로 받는다. VLA의 초록 action chunk 띠에서 나오는 화살표 "a~_{1:C}"가 위로 올라가 Actor로 들어간다. Actor의 출력은 **행동 chunk a_{1:C}**.
3. **Critic Q_psi(불꽃)**: x와 Actor가 낸 **a_{1:C}** 를 받아 Q 값을 낸다. (Actor에서 Critic으로 향하는 화살표)
4. 제목 **"Alternating training 'Critic' and 'RL Policy'"**: 두 네트워크를 **번갈아** 학습한다.

> 🎓 강의 메모: 교수는 이 그림이 "약간 애매하게 되어 있다"고 하면서, 한때 VLA의 action chunk 쪽이 통째로 actor 역할을 하는 것처럼 설명했다. 이어서 "이 VLA 부분은 여기를 쓰는 게 아니고 RL token을 입력으로 받아서, **별도 네트워크**였죠. VLA가 뱉은 액션을 입력으로 받고... 처음 VLA가 뱉은 액션은 별로 안 좋은 액션이니 그걸 좀 고치도록 actor의 역할을 봤다"고 바로잡았다. **정리하면 actor는 VLA가 아니라 별도의 작은 네트워크이고, VLA의 행동을 입력으로 받아 고친다.**

**주황 형광펜으로 강조된 논문 문장** (슬라이드 이미지, 논문 IV-B절): "Notably, **rather than generating actions from scratch**, the RL actor pi_theta(. | x, a~_{1:C}) is trained to **refine action sequences a~_{1:C}** (referred to as action chunks) **proposed by the VLA**." 즉 actor는 **처음부터 행동을 만들지 않고** VLA가 제안한 행동 chunk를 **다듬는다**. 이 한 문장이 이 방법의 핵심이다.

![p28 확대(오른쪽): Critic objective(L_Q와 Q-hat)와 RL policy objective(L_pi, BC regularizer)의 식](figures/12_p28_crop_b.png)

**식 둘** (슬라이드 이미지, 논문 식 (3), (4), (5), 위 확대본):

- **Critic objective**: L_Q = E_{(x, a_{1:C}, x') ~ B} [ ( Q-hat - Q_psi(x, a_{1:C}) )^2 ], Q-hat = sum_{t'=1}^{C} gamma^{t'-1} r_{t'} + gamma^C E_{a' ~ pi_theta} [ Q_psi'(x', a') ]. (4절의 식에서 **s를 x로 바꾼 것**이다.)
- **RL policy objective**: L_pi(theta) = E_{s ~ B, a_{1:C} ~ pi_theta} [ **- Q_psi(x, a_{1:C})** + **beta || a_{1:C} - a~_{1:C} ||_2^2** ], a~_{1:C} ~ pi_vla( . | s, l ). 둘째 항에 빨간 글씨로 **"BC regularizer (Behavior cloning)"** 가 붙었다.

![Stage 2의 블록 구성: 상태 x, 참조 행동, actor와 critic의 입출력 모양, TD 목표](figures/12_diag_stage2_blocks.png)

**(일: 직접 그린 도식, 논문 식 (3)-(5)와 부록 B)** 위 그림은 모양과 연결을 다시 그린 것이다. 이제 블록 하나하나를 읽자.

#### 7.3.1 입력 x와 모양

- **x = (z_rl, s^p)**. z_rl은 2048차원이다. s^p는 과제별 고유수용 상태로, 논문은 **screw는 관절 위치, zip tie, Ethernet, charger는 end-effector pose**라고 쓰고(VI-A), 부록은 actor와 critic이 "RL token과 고유수용 **위치와 속도**를 입력으로 받는다"고 한다. **차원은 논문에 없다.** 이 장에서는 p차원이라고 쓰며 크기 계산에서만 p = 28을 가정한다(가정).
- **ã_{1:C}**: VLA 참조 chunk의 **앞 C = 10스텝**(10 x 14 = **140**차원). actor의 출력 a_{1:C}도 140차원이다.
- RL token은 **카메라 3개(손목 2개, 베이스 1개)** 의 영상으로 만든다(논문 VI-A: "produced from two wrist camera images and one base-camera image").

**왜 이렇게 나누어 주는가** (일). actor와 critic이 받는 정보는 세 갈래다. (1) **z_rl**: 장면을 이해한 요약(영상과 지시에서 온 것). (2) **s^p**: 몸 상태 숫자. (3) **ã**: VLA의 "행동 제안". 앞의 둘은 critic도 받는 **상태**이고, 셋째는 **actor만** 받는 **참조**다(critic은 평가할 행동 a를 받는다).

#### 7.3.2 critic의 학습

critic은 replay buffer의 전이 (x, a_{1:C}, x')를 뽑아 **TD3 방식의 off-policy TD 학습**을 한다. 목표 Q-hat은 4절과 같고 목표망 psi'을 쓴다. 부록 B에 따르면 critic은 **두 개의 Q 함수 앙상블**이고 **최솟값**으로 목표를 계산한다. 네트워크는 **2층 MLP(은닉 256)** 이고 가장 어려운 screw 과제만 **3층 MLP(은닉 512)** 를 쓴다. 처음부터(무작위 초기값에서) 학습한다.

- 입력 -> 출력: (x, a_{1:C}) = 2048 + p + 140차원 -> 스칼라 Q.
- 이 critic이 평가하는 "행동"은 **실행된 행동 chunk**(actor가 낸 것, 또는 사람이 개입한 것, 또는 워밍업의 VLA 행동)다. 어떤 출처든 같은 형식으로 평가한다(off-policy).

#### 7.3.3 actor: 가우시안 정책

actor는 **행동 chunk에 대한 가우시안 분포**를 낸다(논문 식 (4)).

> pi_theta( a_{1:C} | x, a~_{1:C} ) = N( mu_theta( x, a~_{1:C} ), sigma^2 I )

평균 mu_theta를 MLP가 계산하고 표준편차 sigma는 **작은 고정값**이다(부록 B: "a Gaussian policy with a small fixed standard deviation"). 즉 actor가 학습하는 것은 **평균(고쳐진 행동)** 이고, 탐색은 이 작은 잡음에서 나온다. 같은 MLP 구조(은닉 256, 2층)를 쓴다.

논문이 actor 입력에 ã를 넣는 이유는 두 가지다(논문 IV-B).

1. "online RL이 **강한 초기 제안**을 다듬도록" 한다. 처음부터 배우지 않는다. 학습을 막 시작할 때 critic은 아직 쓸모없지만 actor는 이미 VLA 수준의 행동을 낼 수 있다.
2. VLA의 **다봉(multimodal) 행동 분포**에서 뽑은 샘플 ã가 **"어느 모드를 택했는가"** 의 정보를 담는다. 단봉 가우시안 actor가 스스로 복구하기 어려운 정보다. 예컨대 같은 상태에서 "왼쪽으로 돌아 접근"과 "오른쪽으로 돌아 접근"이 둘 다 좋은 행동일 때, 평균을 내면 둘 사이의 **엉뚱한 행동**이 나온다. ã는 둘 중 어느 쪽을 이번에 골랐는지 actor에게 알려 준다(일 보충).

논문은 이것이 online RL을 "고차원 행동 chunk에서의 **무제한 탐색**"이 아니라 "VLA가 생성한 행동 분포 주변의 **국소 행동 편집**(local action editing)"으로 바꾼다고 말한다.

![국소 행동 편집 토이: 참조 chunk ã와 actor 평균 mu의 두 관절 10스텝 값, 편집량과 벌점](figures/12_diag_actor_edit_toy.png)

**(일: 직접 계산한 토이)** 두 관절 x 10스텝만 그렸다(실제는 14관절 x 10스텝 = 140). 점선이 VLA의 참조 ã, 실선이 actor 평균 mu다. mu는 ã에서 최대 +0.03(관절 1), -0.02(관절 2) 정도만 벗어난다. 편집량의 제곱합 ||a - ã||²는 약 0.0059이고 beta = 0.5이면 벌점은 약 0.0029이다. 이 정도로 **작게** 고치는 것이 "국소 편집"의 감각이다. critic이 이 편집이 가치를 더 올린다고 하면(Q가 0.0029보다 더 오르면) 편집이 이득이고, 아니면 참조로 돌아온다. (beta와 sigma의 값은 논문에 없다.)

#### 7.3.4 BC 정규화와 beta: 개선과 안전의 맞바꿈

actor의 손실은 두 항이다(식 (5)).

- **-Q_psi(x, a_{1:C})**: critic이 **높게** 매기는 행동을 내라(p14의 4단계).
- **beta || a_{1:C} - a~_{1:C} ||^2**: **VLA가 제안한 행동에서 너무 멀어지지 마라.** 계수 beta가 구속의 세기를 정한다. 논문은 이를 "KL 정규화 RL 방법과 정신이 비슷하다"고 한다.

![beta의 효과: 1차원 토이에서 beta가 클수록 최소점이 참조 쪽으로 당겨지고(왼쪽), beta = 0이면 critic의 잘못된 봉우리를 쫓는다(오른쪽)](figures/12_diag_beta_tradeoff.png)

**(일: 직접 그린 토이)** 왼쪽 그림은 행동이 1차원(a)이라고 하고 critic이 a = 0.8에서 가장 높게 점수를 주며(Q(a) = 0.6 - (a - 0.8)^2) VLA 참조가 ã = 0.5라고 한다. 손실 L(a) = -Q(a) + beta (a - ã)^2의 최소점은 a* = (0.8 + 0.5 beta)/(1 + beta)다. beta = 0이면 0.800(critic을 100% 따름), 0.1이면 0.773, 0.5이면 0.700, 2이면 0.600(참조 쪽으로 강하게 당겨짐)이다. **beta는 critic을 믿는 정도와 VLA를 믿는 정도 사이의 다이얼**이다.

오른쪽 그림은 더 중요한 경우다. 데이터가 적을 때 critic은 어딘가에 **잘못된 높은 봉우리**를 만들기 쉽다(기초 2의 과대추정). beta = 0이면 actor는 그 봉우리(a = 1.4)로 곧장 달려가고, beta = 0.5이면 참조에서 너무 먼 그곳이 벌점으로 막혀 건전한 최소점(약 0.7)에 머문다. 논문의 ablation에서 beta = 0은 **모든 시점에서 성공률 0**으로 가장 크게 무너진다(9절). 논문의 설명은 "Q 함수의 gradient만으로 전체 행동 공간을 탐색하게 되기 때문"이다.

슬라이드의 표기 "BC regularizer (Behavior cloning)"는 이름 때문에 **시연 데이터로의 모방**처럼 읽히지만, 정규화의 목표는 **VLA가 샘플한 참조 ã**다(식의 ã ~ pi_vla). 다만 **사람 개입 구간**에서는 참조가 **사람의 행동**으로 바뀌어 저장되므로(알고리즘 1의 11행) 그 전이에서는 사람의 행동 쪽으로 당긴다.

> 🎓 강의 메모: 교수는 "이 RL만 붙여서는 actor의 refinement가 너무 딴짓을 하게 될까 봐 밑에 Behavior Cloning objective를 넣어 놨다"고 하고, 이 behavior cloning은 다른 말로 imitation learning이며 "actor가 낸 액션과 action chunk(VLA)가 낸 액션의 차이를 재서 **너무 많이 달라지지 마라**"고 거는 것이라고 설명했다.

**이 선택이 의미하는 것** (일). beta는 **sample-efficiency와 최종 성능**을 맞바꾼다. beta가 크면 학습이 안전하고 빠르게 시작하지만 VLA 근처를 벗어나지 못해 **최종 성능의 상한**이 낮다. beta가 작으면 상한은 높지만 critic이 아직 부정확한 초기에 **엉뚱한 행동**으로 이탈할 위험이 크다. 논문은 "정규화 + 참조 입력 + (뒤에 볼) 참조 dropout"으로 이 둘을 동시에 잡으려 한다. 이 장의 결과(Ethernet에서 사람보다 빠른 정책)는 beta가 "개선 여지를 완전히 막지는 않는다"는 증거이기도 하다. 정확한 beta 값은 논문에 없다.

#### 7.3.5 참조 행동 dropout (reference action dropout)

actor가 ã를 입력으로도 받고 정규화로도 따르면 그냥 **ã를 복사**하는 쉬운 길로 빠질 수 있다. critic이 아직 쓸모없을 때 특히 그렇다. 해결로 학습 배치의 **무작위 일부**에서 참조 chunk를 **0으로 바꿔** actor에 넣는다. 그러면 actor는 **참조 없이도 행동을 내는 독립 경로**를 유지한다. 논문 부록 B는 참조가 학습 중 **50%로 가려지고** 추론 시에는 **항상 제공**된다고 쓴다. 논문의 말로, critic이 쓸모 있어지면 "actor는 가치를 올리는 방향이면 참조에서 벗어나는 법을 자연스럽게 익힌다".

![참조 행동 dropout. 배치 8개 중 약 절반의 ã가 0으로 바뀌는 모습과 actor가 실제로 보는 입력](figures/12_diag_ref_dropout.png)

**(일: 직접 그린 도식)** 배치 8개 중 4개(전이 2, 4, 5, 8)의 ã가 0으로 바뀐다. 이 4개에서 actor는 (z_rl, s^p)만 보고 행동을 내야 하므로 **상태에서 직접 좋은 행동을 찾는 법**도 배운다. 나머지 4개에서는 ã를 보고 **고치는 법**을 배운다. 추론에서는 ã가 항상 있으므로 후자가 쓰인다. 이것은 "참조를 믿되 의존만 하지 않는다"는 장치다. (학습 때 가려도 추론 때 쓰는 이유: 두 경로를 모두 익혀 둔 actor가 참조가 있을 때 더 잘 편집한다는 것이 논문의 취지다. 정확한 메커니즘의 분석은 논문에 없다.)

**참조를 입력에서 아예 빼면?** 논문의 ablation "w/o Pass-Through"가 이 경우다. 같은 Ethernet 과제에서 **끝내는 RLT의 성능에 이르지만**, 학습이 느려지고 초기 탐색에서 **이탈(drift)** 하며 가끔 **퇴행적 행동**이 나온다(9절).

#### 7.3.6 번갈아 학습(alternating)

> 🎓 강의 메모: 교수는 "이 critic과 actor가 joint 학습이 되는 게 아니라 **alternating**으로, critic 한 번 actor 한 번... 엄밀하게는 critic이 두 번인가 여러 번이고 actor를 한 번씩"이라고 했다. GAN에서 discriminator를 여러 번, generator를 한 번 학습하던 방식에 비유했고, "critic이 점수를 잘 매겨야 actor가 학습할 수 있으니 **critic을 먼저 어느 정도 학습**해 놓고 그걸로 actor를 학습한다"고 했다.

**논문의 확인** (논문 V절): "실제로는 **critic을 2번 갱신할 때 actor를 1번** 갱신하고, 워밍업 직후에 곧 학습을 시작한다." 교수의 "critic이 두 번인가"가 맞았다. TD3의 **지연된 정책 갱신**(기초 2.3)과 같은 계열이다. 교수의 직관은 "채점자(critic)가 어느 정도 믿을 만해야 선수(actor)에게 쓸모 있는 피드백을 준다"는 것이다.

### 7.4 시스템 전체: 알고리즘 1과 온라인 루프 (논문 IV-V절)

p26-p28은 **무엇을 학습하는가**를 보였지만 **로봇이 어떻게 데이터를 모으는가**는 슬라이드에 없다. 교수가 "이 돌아가는 과정"이라고 한 p14의 네 단계를 이 논문의 구체적 설정으로 채우는 절이다. 이 절의 내용은 모두 (논문)이다(해설은 (일)).

**알고리즘 1 RLT (논문 알고리즘 1의 한국어 의사코드)**

```
입력: 동결 VLA f_theta_vla와 행동 분포 pi_vla, 시연 D, chunk 길이 C, replay buffer B,
      워밍업 스텝 N_warm, 비율 G, VLA 미세조정 가중치 alpha, 정책 제약 beta

[1단계] RL token 학습 (선택: VLA 미세조정)
  phi, theta_vla = argmin  L_ro(phi) + alpha * L_vla(theta_vla)

[2단계] actor와 critic 학습
  critic Q_psi와 RL policy pi_theta를 초기화
  for 환경 스텝 t = 0, C, 2C, ... :
      1) VLA 참조 chunk 샘플:  a~_{t:t+C-1} ~ pi_vla(s_t)
      2) RL 상태 구성:        x_t = ( z_rl(s_t), s^p_t )
      3) 실행할 행동 선택:
            사람 개입이면            a = a_human
            t < N_warm이면 (워밍업)  a = a~ (VLA 행동 그대로)
            그 외                    a ~ pi_theta(. | x_t, a~)
      4) 실행하고 r_t, s_{t+1}, s^p_{t+1} 관측
      5) 개입이었으면  a~ <- a_human  (참조도 사람 행동으로 교체)
      6) 전이 < x_t, a_{t:t+C-1}, a~, r_t, x_{t+1} > 를 B에 저장
      7) g = 1..G 반복:
            배치 b ~ B 샘플
            목표 Q-hat 계산 (4절 식)  ->  critic을 L_Q로 갱신
            actor를 L_pi로 갱신
```

![RLT 전체 학습 루프. Stage 1, 워밍업, 사람이 핸드오버, 로봇 쪽 단계 1-6, 학습 쪽 단계 7-9](figures/12_diag_training_loop.png)

**(일: 직접 그린 도식, 논문 알고리즘 1과 V절)** 위 그림이 같은 내용을 흐름으로 그린 것이다. 위쪽 세 상자가 사전 준비(Stage 1, 워밍업, 에피소드 구조), 가운데 줄이 **로봇 쪽**(chunk 경계마다 1)~6)), 아래 점선 상자가 **학습 쪽**(7)~9))이다. 로봇 쪽과 학습 쪽은 **비동기**로 따로 돌며(논문 V절: "perform the rollouts and learning asynchronously"), 로봇은 새 전이를 버퍼에 넣고 학습 쪽은 새 actor 가중치를 로봇에 돌려준다. 단계별로 설명한다.

- **Warmup**: RL token을 학습한 뒤, 버퍼를 **VLA 참조 정책을 N_warm 환경 스텝 동안 굴려** 미리 채운다. critic이 학습 신호를 얻고 **온라인 RL이 유능한 VLA 행동에서 시작**하게 한다. N_warm의 값은 논문에 없다(확인 불가). 의미: 이 구간의 전이는 actor가 아니라 VLA의 행동이므로 `ã`와 실행 행동 a가 같다. critic은 먼저 "VLA 행동의 가치"를 배운다.
- **Rollout**: chunk 경계마다 **동결 VLA가 참조 chunk ã를 만들고, RL token 모듈이 z_rl을 뽑고, actor가 행동 chunk a_{1:C}를 낸다**. 접촉이 많거나 안전이 중요한 행동을 빨리 배우도록 사람이 **원격조종으로 개입**해 actor 출력을 덮어쓸 수 있다. 개입 전이에서는 **참조 자리에 사람 행동이 들어간다**. 버퍼의 모든 전이는 "실행된 행동"과 "참조"를 함께 저장해서 자율 데이터와 사람 교정에서 모두 배운다.
- **Subsampling Action Chunks**: RL chunk는 C스텝이지만 **중간 스텝에도 관측이 있으므로** stride 2로 <x_0, a_{0:C}>, <x_2, a_{2:C+2}>, <x_4, a_{4:C+4}>, ...를 모두 버퍼에 넣는다. 한 번 모은 데이터를 **여러 전이로 재사용**하는 방법이다(4.5절 그림). 부록 B: "1초의 데이터가 약 25개의 RL 샘플".
- **Update**: 갱신은 off-policy로 replay buffer에서 한다. 효율을 위해 **롤아웃과 학습을 비동기**로 한다. critic 2번에 actor 1번이고 **UTD 5**를 쓴다("essential in the low-data online regime").

![갱신 비율. critic 2번당 actor 1번의 갱신과 UTD 5의 한 가지 해석](figures/12_diag_utd_schedule.png)

**(일: 직접 그린 도식)** 위 그림은 "critic 2번 : actor 1번"의 모양이다. UTD 5가 "새 데이터 하나당 gradient 갱신 5번"이라면 위의 C, C, A 순환을 5번 채우는 셈이다(알고리즘 1의 G = UTD라는 읽기. 정확한 순서와 G의 정확한 값은 논문에 없으므로 추정). UTD가 크면 같은 데이터를 더 짜낼 수 있지만 과적합과 value 발산 위험이 커진다. 이를 억제하는 장치가 쌍둥이 critic, 목표망, BC 정규화다(일).

- **Targeted improvement of critical phases**: 효율을 위해 각 과제의 **critical phase**(가장 정밀한 구간)에만 RLT를 적용하고 쉬운 부분은 기본 VLA가 처리한다. 에피소드는 기본 모델로 시작하고, **사람 운영자가 어느 시점에 제어를 RL 정책에 넘길지 선택**한다. RL은 선택된 구간에서만 전이를 저장하고 학습하며, 운영자의 **성공/실패 종료 신호**를 받으면 끝난다. 논문은 이것을 "interactive imitation learning에서의 사람 개입 결정과 비슷하다"고 한다. 테스트 때 자율 실행을 위해서는 학습 끝에 **VLA가 "언제 RL 정책에 넘길지"까지 예측하도록 짧게 미세조정**(사람 개입을 라벨로)하면 전환을 자동으로 할 수 있다.

**이 시스템에서 사람이 하는 일** (논문 V, VII절): (1) 에피소드 끝의 **성공/실패 라벨**(희소 이진 보상), (2) 선택적 **개입 교정**(원격조종), (3) 기본 정책에서 RL 정책으로의 **핸드오버 시점 선택**, (4) **리셋**. 논문 결론이 이 사람 개입이 필요함을 한계로 인정한다. 슬라이드는 이 부분을 말하지 않았고 교수는 "reward는 사람이 해 주든 미리 모아 둔 데이터셋으로 하든 어떻게든 한다"고만 했다.

**토이: 루프의 숫자 감각** (일, 계산 + 논문 수치)

| 항목 | 값 | 출처 |
|---|---|---|
| 제어 주파수 | 50 Hz | 논문 |
| RL chunk | C = 10 스텝 = 0.2초 | 논문 + 계산 |
| VLA chunk | H = 50 스텝 = 1초(앞 약 20스텝 후 재계획) | 논문 |
| stride 2의 전이 수 | 50 / 2 = 초당 25개 | 논문 |
| 5초 / 10초 / 20초 critical phase의 전이 수 | 125 / 250 / 500 | 계산(구간 5-20초는 논문) |
| 에피소드 수, 실제 로봇 데이터 | 400-1000 에피소드, 15분-5시간 | 논문 |
| 1초 데이터당 갱신(UTD 5 가정) | 25 샘플 x 5 = 약 125번의 gradient 갱신 | 계산(해석은 추정) |

### 7.5 설계 선택의 의미: actor, critic, 학습 루프 (일, 논문에 근거)

| 설계 선택 | 얻는 것 | 잃는 것 / 깨질 수 있는 것 |
|---|---|---|
| actor가 **ã를 입력**으로 받음 | 강한 초기 제안에서 시작(초반부터 VLA 수준). 다봉 분포의 모드 정보 보존 | ã에 의존해 복사만 할 위험 -> dropout으로 완화 |
| **BC 정규화**(beta ||a - ã||²) | 초기 이탈 방지, 안전한 탐색 | 개선의 폭이 VLA 근처로 제한. beta가 크면 상한 낮음 |
| **참조 dropout 50%** | 독립 행동 경로 유지, ã 복사 방지 | 추론은 ã 항상 제공이므로 학습-추론 불일치(작음) |
| **행동 chunk C = 10** | 신용 할당 연쇄가 10배 짧아짐. VLA의 행동 형식과 호환 | 한 chunk(0.2초) 동안은 열린 루프. 더 빠른 반응은 불가 |
| **작은 MLP, 처음부터 학습** | 적은 데이터로 빨리, 갱신이 가벼움 | 표현력이 작아 VLA에 없는 큰 변화는 어려움 |
| **고정 sigma의 가우시안** | 단순, 탐색 잡음이 일정 | 탐색 세기가 학습 단계에 적응하지 않음(일, sigma 값은 확인 불가) |
| **쌍둥이 critic + 목표망 + 2:1 + UTD 5** | 적은 데이터에서 안정적으로 짜내기 | 설정값에 민감할 수 있음(일) |
| **사람 개입이 참조를 대체** | 어려운 접촉에서 빠른 교정 | 사람 노동 필요. 개입 전이에서는 사람 쪽으로 당김 |
| **critical phase만 RL, 사람 핸드오버** | 데이터와 신용 할당을 중요한 구간에 집중 | 전환 시점 오류와 full-task의 분포 변화(논문 full-task 평가) |

**이 표가 말하는 한 줄**: 이 설계는 "VLA는 넓게 알고 잘하는 것을 맡고, 작은 actor/critic은 정밀 구간의 **국소 개선**만 맡으며, 사람은 라벨과 개입으로 신호를 보태는" 분업이다. 그리고 이 분업이 **sample-efficient**해지는 대가로, VLA가 낼 수 있는 행동 근처와 사람의 관여라는 두 가지에 묶인다. (일)

**스스로 점검 (7절)**

1. Q. Stage 1과 Stage 2에서 학습되는 것은? A. Stage 1은 encoder-decoder(RL token), Stage 2는 actor와 critic. Stage 2에서 VLA와 encoder-decoder는 동결.
2. Q. critic과 actor의 입력은? A. 공통으로 x = (z_rl, s^p). critic은 추가로 행동 chunk a_{1:C}, actor는 추가로 VLA의 참조 chunk ã_{1:C}.
3. Q. L_pi의 두 항은 각각 무엇을 위한 것인가? A. -Q는 critic이 높게 보는 방향으로 개선하기 위해, beta||a - ã||²는 VLA에서 너무 멀어지지 않게 묶기 위해.
4. Q. beta = 0이면 왜 무너지는가? A. critic이 부정확한 초기에 actor가 critic의 헛점수만 쫓아 엉뚱한 행동을 내기 때문이다(논문 ablation).
5. Q. 참조 dropout은 왜 쓰는가? A. actor가 ã를 그냥 복사하는 쉬운 길을 막고 독립 행동 경로를 유지하기 위해.
6. Q. 사람 개입 전이는 어떻게 저장되는가? A. 실행된 행동은 사람 행동이고 참조 자리에도 사람 행동이 들어간다(알고리즘 1의 11행).
7. Q. 왜 critic을 actor보다 자주 갱신하는가? A. 정확한 채점자가 있어야 actor가 쓸모 있는 gradient를 받는다(TD3의 지연 갱신 정신). 논문은 2:1.
8. Q. 워밍업은 무엇을 하는가? A. 학습 전에 VLA 참조 정책으로 replay buffer를 미리 채워 critic이 첫 신호를 얻고 RL이 유능한 행동에서 시작하게 한다.
