# 08. Physical AI: 비디오 모델을 Policy로 쓰기 (UniPi, PhysWorld) - v2 확장판

> 근거: Week9 강의(2026-10-26, 76분) + 슬라이드 `멀티모달및비디오 physical ai.pdf` 37p (전 페이지 이미지 확인).
> 표기: 태그 없음 = 강의/슬라이드 내용, **(강의)** = 교수 발언, **(슬라이드)** = 슬라이드 텍스트, **(슬라이드 이미지)** = 그림에서 읽은 것, **(일)** = 일반 지식/필자 보충(강의에서 말하지 않음), **(추정)** = 녹취 오인식 때문에 맥락으로 복원한 부분.
> 타임스탬프는 CLOVA 전사 기준 `[mm:ss]`. 슬라이드는 `p.N`.
> **전사 품질 경고**: Week9 전사는 CLOVA 자동 전사이며 오인식이 매우 많다(예: "관드리스"=inverse dynamics, "폴리스"=policy, "비디오 3"=Veo3). 따라서 용어와 수치는 **슬라이드 기준**으로 믿고, 교수 발언은 "취지"로만 읽는다.
> 그림 경로: 이 v2 장에서는 `../textbook/figures/`(원본 렌더)와 `figures_hi/`(필자가 PDF에서 110dpi로 새로 렌더한 것)를 함께 쓴다.

---

## 0. 이 장의 한 줄 요약과 읽는 순서

"비디오 모델이 곧 policy인가?" (p.3, p.36) 에 대한 두 가지 답.

1. **UniPi**: 비디오 모델이 미래 프레임을 생성하고, **inverse dynamics 모델**이 프레임 사이의 액션을 복원한다. 생성된 비디오에서 control action을 뽑을 수 있으면 "Yes" (p.6).
2. **PhysWorld**: 생성된 비디오를 3D 시뮬레이션 환경으로 **재구성**하고, 그 안에서 **RL**을 돌린다. 비디오는 "물체가 어떻게 움직일지 제안"하고, 시뮬레이터는 "물리적 피드백"을 준다 (p.35).

슬라이드 최종 요약: "Video models == policy" (p.36).

**처음 읽는 사람을 위한 지도**

| 순서 | 절 | 핵심 질문 |
|---|---|---|
| 1 | 1절 | physical agent, sequential decision making, policy가 무엇인가? |
| 2 | 2절 | 기존 RL(MDP)은 무엇이 불편해서 UniPi가 나왔나? |
| 3 | 3절 | UniPi는 4단계로 어떻게 동작하나? (그림 중심) |
| 4 | 4절 | UniPi는 얼마나 잘 되나? (표/그림) |
| 5 | 5-6절 | VLM/VLA/비디오 모델의 차이, UniPi의 약점, RL 복습 |
| 6 | 7절 | PhysWorld는 어떻게 동작하나? (그림 중심) |
| 7 | 8절 | 두 방식 비교 |
| 8 | 9-12절 | Q&A, 강조점, 용어, 점검, 시험/범위 단서 |

### 0.1 이 장을 읽기 전 최소 배경 (일)

- **로봇이 어떤 일을 하나**: 카메라로 세상을 보고(관측), 그에 따라 팔 관절을 움직인다(액션). 이 "관측 -> 액션" 함수를 policy라 부른다.
- **비디오 생성 모델이 하는 일**: 이미지(또는 텍스트)를 받아 "앞으로 일어날 장면"을 프레임 여러 장으로 그려 준다(5~7주차 내용). 이 모델은 **로봇용이 아니다**. 그러나 "컵이 집어지는 장면"을 그릴 수 있다면 그 장면을 **따라 하는 로봇 동작**을 만들 수 있지 않을까? 이 아이디어가 이 장의 출발점이다.
- 두 논문은 "그 장면을 어떻게 로봇 동작으로 바꾸나"에 대해 서로 다른 답을 낸다: (UniPi) 프레임 쌍에서 액션을 역산(회귀) vs (PhysWorld) 시뮬레이터 안에서 시행착오(RL)로 찾기.

---

## 1. 배경: 왜 이 주제가 나오는가

### 1.1 지금까지의 흐름 (p.3 Overview)
- "So far": Rectified flow -> Video model -> general purpose(비디오 모델은 범용 비전 학습기) -> World models -> (Diffusion) forcing.
- "Today": **General-purpose Agent = sequential decision making problem**, 그리고 질문 "Video model == policy?"
- 월드 모델 동기(교수 설명, [01:32-03:17]): 월드 모델이 있으면 "자율주행차처럼 사고 데이터를 모으기 어려운 문제"를 월드 모델 안에서 풀 수 있다는 것이 월드 모델 하는 사람들의 주장이라는 맥락. (녹취 오인식 심함 - 방향성만 신뢰) **(추정)**

**월드 모델 동기를 풀어 쓰면 (일)**: 자율주행차를 학습시키려면 "사고 직전 상황" 데이터가 필요한데 이런 데이터는 위험하고 드물다. 월드 모델이 "세상이 이렇게 움직인다"를 충분히 배웠다면, 현실에서 사고를 내지 않고도 월드 모델이 만든 가상 세계 안에서 사고 상황을 연습할 수 있다. 오늘 두 논문은 그 "가상 세계에서 로봇이 배운다"는 방향의 구체적 예이다.

### 1.2 Physical agent와 sequential decision making
- [03:17-04:54] 여기서 말하는 general-purpose agent는 **physical agent**. 하는 일은 "decision making": 코드를 짜는 것이 아니라 **어떤 움직임(action)을 할지** 판단. 로봇팔 이동, 손 동작, 자동차라면 핸들/브레이크.
- **sequential**인 이유: 모든 순간의 액션을 한 번에 내는 것이 아니라 **한 번에 하나씩 차례로** 내고, 그 결과(상태 변화)가 다음 결정에 영향. 이 점이 월드 모델과 연결된다고 교수가 언급.
- **Policy**: 주어진 환경/상태(입력)에서 "어떤 액션을 할지"를 알려주는 함수. 교수는 "policy라는 말이 생소한 분들을 위해 RL을 간단히 설명하겠다"고 하고 소개 [04:54-05:30] -> 이후 p.7, p.23에서 다룸.
- 수식으로 쓰면 (일): $a_t = \pi(a \mid s_t, \text{goal})$. UniPi에서는 $s_t$가 "이미지 관측", goal이 "텍스트"이다.

**쉬운 비유 (일)**: 체스에서 "지금 판(state)을 보고 다음 수(action)를 고르는 규칙" 전체가 policy이다. 한 수를 두면 판이 바뀌고(결과가 다음 결정에 영향 = sequential), 다음 수는 바뀐 판을 보고 고른다.

**자주 하는 혼동**
| 혼동 | 정리 |
|---|---|
| policy = 신경망? | policy는 "관측 -> 액션" 함수의 **역할 이름**. 신경망일 수도, 규칙일 수도, (UniPi처럼) 생성모델+역동역학 조합일 수도 있다. |
| sequential = 시간 순서로 영상을 보는 것? | 아니다. "액션을 하나씩 내고 그 결과가 다음 입력을 바꾼다"는 **의사결정 구조**를 말한다. |
| physical agent = 로봇만? | 교수 예: 로봇팔, 손, 자동차(핸들/브레이크). 몸이 있고 세상에 물리적 행동을 하는 에이전트. |

### 1.3 이 장의 두 논문 (p.4 Contents)
- **UniPi**: *Learning Universal Policies via Text-Guided Video Generation* (MIT, Google DeepMind, UC Berkeley, Georgia Tech, U. Alberta; Yilun Du, Mengjiao Yang 등; p.5 제목 이미지)
- **PhysWorld**: *Robot Learning from a Physical World Model* (Google DeepMind, USC, Stanford, TRI; p.20)
- 교수의 논문 선택 팁 [04:54-06:34]: 하루에 5만 건씩 쏟아지는 논문 중 "좋은 저자(구글 딥마인드, 버클리 등 유명 연구자)가 쓴 논문"이 읽을 만하다는 취지. 오인식이 있어 세부는 불확실 **(추정)**.
- 강의 서두 [00:00-01:32]: 7주차 읽기 자료(분산 방법에 관한 것) 한 편을 올렸고 "이론상 중요한 건 아니고 그냥 분산 방법 이런 거라서 잘 넘어가겠다"고 안내(교수 말, 전사 L14-18 부근). 이 장의 내용과는 무관하다.

---

## 2. 고전 RL(MDP) vs UniPi의 Unified Predictive Decision Process (p.7)

![p.7 Why is this important? MDP vs Unified Predictive Decision Process](figures_hi/08_hi_p07.png)

*(그림 p.7: 슬라이드 이미지. 좌측 Markov Decision Process (RL): 1. One state interface for one env. 2. Reward function? 3. One dynamics model for one env and agent. 우측 Unified Predictive Decision Process: 1. Video == state (generalization) 2. No need for reward function 3. Any video-based planner.)*

### 2.0 먼저 RL이 뭔지 (일: 교수의 간단 소개를 풀어 씀)
- **Agent**(행동하는 주체)가 **Environment**(세상)에 **action**을 한다 -> 환경은 **state**(상태)가 바뀌고 **reward**(점수)를 돌려준다 -> agent는 이를 보고 다음 action을 정한다. 이 루프를 반복하며 "누적 reward가 커지는 policy"를 찾는 것이 RL이다 (p.26 그림, 6.2절).
- **Markov 성질**: "다음 상태는 **현재 상태**(와 액션)만으로 결정되고, 더 먼 과거는 상관없다." 교수는 이 정도로 가볍게 처리하고 "마지막 상태만 이후에 영향을 미친다"만 기억하라는 톤이었다 [09:38 이후].
- **MDP**(Markov Decision Process) = state, action, transition(dynamics), reward 네 요소로 이 루프를 수학적으로 적은 것.

### 2.1 슬라이드 비교표

| 항목 | Markov Decision Process (RL) | Unified Predictive Decision Process (UniPi) |
|---|---|---|
| 상태 | 환경 하나당 상태 인터페이스 하나 | **Video == state** (일반화) |
| 보상 | Reward function을 설계해야 함 | **보상 함수 불필요** |
| 동역학 | 환경 + 에이전트마다 dynamics model 하나 | **Any video-based planner** 사용 가능 |

### 2.2 교수의 풀이 [09:38-16:23] ("왜 중요한가")
- RL 설명: 에이전트가 행동 -> 환경 상태 변화 + 보상 -> 다시 행동. MDP의 기본 가정은 **현재 상태가 미래를 결정**(마르코프 성질). 교수는 "기억하지 않으셔도 되고 '마지막 상태만 이후에 영향을 미친다'만 기억하라"는 톤으로 가볍게 처리.
- 예시: 잔디밭에서 걷는 사람 모양 agent -> 축구공을 향해 가고, 공에 맞아도 일어나도록 학습 (p.23의 agent/environment 그림).
- **문제 1 (상태 인터페이스)**: 환경 하나에 상태 정의 하나. 교실 vs 횡단보도를 바꾸면 새 인터페이스가 필요. "이 세상에 환경은 너무 많다."
- **문제 2 (reward)**: 걷기 예시 - 쓰러지지 않고 서 있는 시간, 공과의 거리 감소 같은 것이 reward function. "태스크마다 reward를 다 만드는 건 엄청 번거롭고 일반화하기 어렵다."
- **문제 3 (dynamics)**: "에이전트가 환경에 어떤 액션을 하면 환경이 어떻게 변하는가"가 dynamics model. 환경마다, 같은 환경이라도 에이전트마다 다르다 -> **조합적(combinatorial)으로 필요한 dynamics 모델 수가 폭증**. "그건 저희가 원하지 않죠."
- 해법: 논문이 기대하는 것은 "하나로 통합된 process". 통합 인터페이스는 **비디오** [15:06-16:23].
- reward가 필요 없는 이유 [16:23-17:49]: 사람이 reward function을 만드는 대신, 수집된 **비디오 데이터(예: 축구 선수 영상)에 이미 "공으로 가까이 간다"는 행동이 암묵적으로 들어 있음**. 비디오 모델이 "무엇이 잘하는 행동인가"를 데이터 분포로 이미 안다. (교수: "물론 그 방향에서 생각하게 하는 것은 데이터 선택이긴 하지만" 취지)
- 비디오 모델 교체 가능 [17:49-18:39]: 전사 L108 "비디오 모델을 보면 코스모스를 써도 되고 보안적 보안 2.(Wan 2.2로 추정)" - 즉 Cosmos, Wan 2.2 등 아무 비디오 모델이나 써도 되며 비디오 모델이 좋아지면 그만큼 올라간다는 맥락 (모델명은 오인식 소지, **(추정)**). "RL을 하지 않아도 비디오 모델만 있으면 된다"가 이 논문의 주장.

### 2.3 왜 이런 차이가 나는가 (원리)
- MDP는 "상태 정의 + 보상 + 전이확률"을 사람이 환경마다 만드는 구조 -> 확장 불가.
- UniPi는 세 요소를 모두 **하나의 생성모델이 흡수**: 상태=이미지/비디오(어느 환경이든 카메라로 찍힘), 목표=텍스트, 전이=비디오의 시간적 일관성(생성모델이 학습한 것).
- 그러나 공짜는 아님: 마지막에 **액션을 뽑는 inverse dynamics**는 로봇마다 필요 (이 약점을 PhysWorld가 공격, §6).

### 2.4 숫자로 보는 "dynamics 모델 수 폭증" (일: 가상 수치)
환경이 E개, 에이전트(로봇 종류)가 A개라면 "환경 x 에이전트"마다 dynamics 모델이 하나씩 필요하다 -> E x A개. E=100, A=10이면 **1,000개**. 반면 UniPi 식에서는 "비디오 모델 1개 + (로봇별 작은 inverse dynamics)"로 구조가 바뀐다. (수치는 설명용. 교수는 "조합적으로 폭증한다"고만 말함.)

### 2.5 스스로 점검 (2절)
1. **Q**: MDP의 세 가지 불편함은? **A**: (1) 환경마다 상태 인터페이스, (2) reward function 설계, (3) 환경+에이전트마다 dynamics model (p.7).
2. **Q**: UniPi가 reward를 필요로 하지 않는 이유(교수 설명)? **A**: 비디오 데이터 안에 "잘하는 행동"이 이미 분포로 들어 있고, 비디오 모델이 그 분포를 학습했기 때문 (단, 어떤 데이터를 모을지 고르는 것이 방향을 정함).
3. **Q**: "Video == state"의 뜻? **A**: 어떤 환경이든 카메라 영상으로 찍을 수 있으므로, 영상을 공통 상태 표현으로 쓴다는 뜻 (환경별 인터페이스 불필요).
4. **Q**: Markov 성질을 한 문장으로? **A**: 미래는 현재 상태에만 의존한다 (교수: "마지막 상태만 이후에 영향을 미친다").


---

## 3. UniPi 파이프라인 (p.5-p.12) - 블록별 해설

슬라이드 목차(p.8 "Steps"):
- **Video generation**: ① Conditioned on the first frame (Trajectory consistency: tiling the first frame) / ② Hierarchical planning (Temporal super-res: coarse-to-fine) ※ 슬라이드에서 "Temporal super-res with them"은 취소선 처리됨.
- **Action adaptation**: ③ Inverse dynamics / ④ Action execution

### 3.0 전체 그림 (p.6의 UniPi 도식)

![p.6 UniPi 전체 파이프라인](figures_hi/08_hi_p06.png)

**출처 구분**: 표의 "블록" 열은 슬라이드 이미지에서 읽은 것, "하는 일/왜 필요한가"는 필자 설명(일)과 교수 발언이다. 텐서 shape는 슬라이드에 **표시되어 있지 않다(not shown)**.

**블록별 읽기 (왼쪽에서 오른쪽, 위에서 아래)**

| # | 블록(슬라이드 이미지에서 읽음) | 하는 일 | 왜 필요한가 |
|---|---|---|---|
| ① | 입력: 텍스트("Move A Red Block to A Brown Box", "Wipe Plate with Yellow Sponge", "Cut A Pineapple in A Few Steps") + 현재 장면 사진 | 목표(텍스트)와 현재 상태(이미지)를 준다 | 무엇을 할지(goal)와 지금 어떤 상태인지(state)를 정함 |
| ② | Text-Conditioned Video Generation (좌측 큰 파란 박스) | 텍스트에 맞는 미래 비디오(로봇이 하는 일)를 그림 | 비디오 = 계획(plan) |
| ③ | Universal Policy (UniPi) 박스: 첫 프레임을 **Tiling**으로 여러 칸에 복제 -> **Video Diffusion**(노이즈 칸들에서 시작) -> **듬성듬성한 프레임열**(빈 칸 포함) | 큰 구조의 계획을 생성 | 3.1, 3.2절 |
| ④ | **Temporal Super Resolution** -> 촘촘한 프레임열 | 빈 칸을 채워 프레임 수를 늘림 | 3.2절 |
| ⑤ | **Inverse Dynamics** (초록 박스) -> **Robot Actions**: Move Joint = [Δx, Δy], Rotate = Δω ... | 프레임 쌍에서 액션 복원 | 3.3절 |
| ⑥ | 액션이 로봇(우측 위 그림)에 적용 | 실행 | 3.4절 |

**데이터 흐름 (번호순, 설명=필자)**
1. (텍스트 c, 현재 이미지 x0)가 주어진다.
2. x0를 시간축 칸마다 복제(tiling)해 조건으로 붙이고, 노이즈 칸을 시작점으로 Video Diffusion이 **키프레임 몇 장**을 만든다.
3. Temporal Super Resolution이 키프레임 사이를 채워 **프레임 H장**의 촘촘한 비디오를 만든다.
4. Inverse Dynamics가 인접 프레임 쌍마다 액션을 복원한다.
5. 액션을 실행한다. 새로 관측한 이미지를 1번의 x0로 되돌려 반복한다 (3.4절).

**ASCII 도식 (그림 보완, 필자)**
```
 text c ----------------------------+
 image x0 --tile--> [x0][x0][x0][x0]|  (조건)
                       |            v
 noise [~][~][~][~] -> Video Diffusion -> [f1][  ][f3][  ][f5]   (coarse: 빈칸 = 키프레임 사이)
                                              |
 noise [~][~][~][~][~] -> Temporal Super-Res -> [f1][f2][f3][f4][f5]  (fine, H frames)
                                              |
                              Inverse Dynamics (pairs f_t, f_t+1)
                                              |
                              a_1 ... a_H  (Move Joint [dx,dy], Rotate dw)
                                              |
                                  robot executes -> new image -> back to x0
```

핵심 문장 (p.6): "Yes, **if we can extract control actions from a generated video**." 즉 이 질문은 "비디오에서 액션을 뽑을 수 있느냐"로 환원된다. [07:02-08:41] 교수: 비디오 모델은 로봇을 모르지만, 그 데이터셋에 로봇이 찍혀 있으면(실촬영 또는 시뮬레이션) 로봇이 움직이는 비디오를 만들 줄 알고, 그 비디오를 따라하는 액션을 만들면 policy 역할이 된다.

### 3.1 Step 1 - 첫 프레임 조건 + tiling (p.9)

![p.9 Video generation: first frame tiling](figures_hi/08_hi_p09.png)

- **슬라이드 이미지에서 읽은 것**: 노란 라벨 "First frame"(좌), "to all future"(상), "consistency"(Tiling 화살표 아래), "Re-purposed Super-res"(취소선), 첫 프레임 -> Tiling -> 3칸 복제 -> Video Diffusion(노이즈 칸에서 출발) -> 듬성듬성한 출력. 왼쪽 마인크래프트 사진은 "첫 프레임이 주어지면 미래를 만드는" 일반 비디오 생성 설정의 예로 제시된 것으로 보임 **(추정)**.
- 입력: 첫 프레임(현재 관측) + 텍스트 $c$.
- 슬라이드 하이라이트: "First frame **to all future** / consistency". 첫 프레임을 **모든 미래 프레임 위치에 tile(복제)해서 조건으로 concatenate**한다. 비디오 diffusion은 그 위에 노이즈 $x_T$를 두고 denoise.
- **왜 tiling인가** [19:41-22:49]: 시간이 지나면서 비디오가 일관성을 잃는다(색이 바뀌거나, 건드리지 않은 물체가 변함/사라짐). 첫 프레임을 모든 프레임에 조건으로 주면 "전체 미래 프레임에 대해 일정한 수준의 일관성"을 유지. 교수 예: "첫 프레임에 주황색 블록이 있으면 마지막 프레임에도 그 블록이 같은 위치/색으로 있어야 한다."
- 형식 (일): $\hat{x}_{1:H} = \mathrm{VideoDiff}(x_{1:H}^{(T)} \mid x_0 \text{ (tiled)}, c)$.
- **shape (일, 슬라이드엔 not shown)**: 프레임이 $H$장, 각 프레임이 $C\times h\times w$라면 노이즈 $x^{(T)}\in\mathbb{R}^{H\times C\times h\times w}$, tile된 조건도 같은 크기로 채널 방향 concat (조건 $x_0$를 $H$번 복제) -> 모델 입력 채널이 $2C$가 된다.

**tiling 미니 예 (일, 가상 수치)**: H=3, 프레임을 단순화해 숫자 1개 [색 코드]로 보자. $x_0=[5]$. tiling -> $[5,5,5]$. 노이즈 $[0.3,-1.2,0.8]$와 이어 붙이면 모델 입력은 각 칸마다 (노이즈, 조건) = (0.3,5), (-1.2,5), (0.8,5). 즉 **모든 미래 칸이 항상 "처음 모습이 5였다"를 직접 본다**. tiling이 없으면 칸 3은 칸 1, 2를 거쳐서만 5를 짐작해야 해서 정보가 흐려질 수 있다.

**tiling vs 일반 "첫 프레임만 앞에 붙이기" (일)**: 일반 조건은 시간 순서상 맨 앞에만 붙으므로 먼 미래 프레임이 조건과 멀다. tiling은 **모든 시간 위치에 같은 정보를 동일 거리로** 제공한다.

### 3.2 Step 2 - 계층적 계획: coarse-to-fine temporal super-resolution (p.9-p.10)

![p.10 Coarse-to-fine planning](../textbook/figures/08_p10.png)

- 슬라이드 p.9: "Re-purposed Super-res" (취소선 처리). p.10: **"Coarse-to-fine planning"** (그림: Video Diffusion이 빈 칸 있는 열을 만들고, Temporal Super Resolution이 그 열 전체를 채움; INDEX 기준).
- 과정: ① 비디오 diffusion이 **듬성듬성한 키프레임**(coarse, 프레임 사이에 빈 칸이 있는 열)을 먼저 생성 -> ② **Temporal super-resolution** 모델이 그 사이를 채워 촘촘한 프레임열(fine)을 만듦.
- 교수 설명 [21:10-22:49]: 이미지에서 super-resolution은 가로/세로 축을 키우지만, 여기서는 **시간 축**을 키운다. 슬로모션과 같다(프레임 수를 늘려 부드럽게). "맨 위에서 대충(coarse) 생성하고 그 사이를 fine하게" = **coarse-to-fine**. 이것이 로봇의 **plan**이 된다.
- **왜 계층적인가** (일): 장기 비디오를 한 번에 촘촘히 생성하면 길이가 길어져 비용 폭증 + 오차 누적. 큰 구조(어디로 가는가)를 먼저 정하고 세부를 나중에 채우면 안정.

**숫자 예 (일, 가상)**: 목표 비디오 길이 H=16프레임. (a) 한 번에 16장을 만들면 모델은 16장 전체의 관계를 한꺼번에 맞춰야 한다. (b) coarse로 4장(1, 6, 11, 16번)만 만들고, super-res가 그 사이 12장을 채우면 "4장 계획 + 3개 구간 채우기(각 구간 4장)"로 문제가 쪼개진다: 4 + 3x4 = 16. (칸 수는 설명용이며 논문 설정값이 아니다.)

**Temporal vs Spatial super-resolution (일)**
| 구분 | 늘어나는 축 | 결과 |
|---|---|---|
| 이미지 SR | 가로/세로(공간) | 더 선명한 이미지 |
| Temporal SR (UniPi) | 시간 | 프레임 수 증가 = 슬로모션처럼 부드러운 동작 (교수 비유) |

### 3.3 Step 3 - Inverse dynamics (p.11)
- 슬라이드: "Inverse Dynamics" + 노란 박스 **"small model, per-task"**.
- 정의: 연속한 두 관측 $(x_t, x_{t+1})$로부터 그 사이에 취해진 액션 $a_t$를 추정:
$$a_t = f_{\text{inv}}(x_t, x_{t+1})$$
- **forward dynamics와 대비 (일)**: forward는 $(x_t, a_t)\to x_{t+1}$ (액션을 주면 다음 상태 예측), inverse는 $(x_t, x_{t+1})\to a_t$ (결과를 보고 액션 역산). UniPi는 비디오가 이미 "다음 상태들"을 주므로 **inverse 방향이면 충분**하다.
- 비유 [24:48]: **forward kinematics**는 관절각 -> 끝 좌표, **inverse kinematics**는 끝 좌표를 만들려면 관절을 어떻게 움직일까. 마찬가지로 "비디오 속 움직임을 로봇이 만들려면 관절을 어떻게 움직일까"를 푸는 것이 inverse dynamics. (교수는 "관드리스(오인식)" -> inverse dynamics)
- **학습 방법**: 로봇이 (임의로) 움직이며 관절 각도 등 **액션과 그에 따른 영상 쌍**을 모으면, 거꾸로 영상에서 액션을 회귀 가능. 슬라이드 p.22: "**Need GT action-video pairs**".
- **작은 모델, 태스크별** [24:48-26:25]: 교수 - "태스크마다 따로따로 작은 모델을 만들었다." 이 모델은 사실 이 논문의 핵심 기여와는 약간 거리가 있다는 뉘앙스.

### 3.4 Step 4 - Action execution (p.12)

![p.12 Action adaptation: H frames, Inverse Dynamics, Robot Actions](figures_hi/08_hi_p12.png)

- **슬라이드 이미지에서 읽은 것**: 좌측 "Inverse Dynamics"(흐림) / "Action Execution"(진함). 노란 라벨 "H frames"가 두 곳: (1) 생성된 비디오(하단 프레임열) 옆, (2) 굵은 화살표가 **맨 위 첫 프레임 칸**으로 되돌아가는 곳. 하단 프레임열 -> Inverse Dynamics -> Robot Actions(Move Joint=[Δx,Δy], Rotate=Δω...) -> 로봇 그림(Rotate 화살표).
- 비디오 계획의 **H frames** 를 inverse dynamics에 통과 -> **H frames**에 대한 액션열 실행. 화살표가 실행 후 새 관측을 다시 첫 프레임으로 되돌림.
- 교수 설명 [26:57-28:34]: H개 프레임에 대한 액션을 만들어 실행 -> 환경이 변함 -> (실제면 사진을 찍고, 시뮬레이션이면 상태를 읽어) **그것을 다시 첫 프레임으로 사용** -> 다시 비디오 생성 -> inverse dynamics -> 실행. 이렇게 반복하면 전체가 policy로 동작.
- 이것은 **폐루프(closed loop) 재계획**: 오차가 쌓이기 전에 매 H스텝마다 실제 관측으로 리셋. (receding-horizon 표현은 **(일)**)

### 3.5 구체적 수치 예 1: toy trajectory로 보는 inverse dynamics **(일: 설명용 가상 수치, 강의의 숫자 아님)**

2D 평면 위 로봇 그리퍼(단위 cm). 액션 = 이동량 $(\Delta x,\Delta y)$. H=4.

| 프레임 | 그리퍼 위치 $(x,y)$ |
|---|---|
| $x_0$ (첫 프레임) | (10, 20) |
| $x_1$ | (12, 20) |
| $x_2$ | (14, 18) |
| $x_3$ | (14, 15) |
| $x_4$ | (14, 15) |

- 비디오 모델이 위 5프레임을 "생성"했다고 하자 (실제로는 픽셀).
- Inverse dynamics가 인접 프레임 차이로 액션 복원:
  - $a_0 = (12-10, 20-20) = (+2, 0)$
  - $a_1 = (14-12, 18-20) = (+2, -2)$
  - $a_2 = (14-14, 15-18) = (0, -3)$
  - $a_3 = (14-14, 15-15) = (0, 0)$ (정지, 이후 grasp 등 별도 채널)
- 이 4개 액션이 로봇에 실행되고, 도착한 실제 위치가 예컨대 (13.5, 14.8)이면 -> 그 프레임을 새 첫 프레임으로 삼아 재생성. 계획 위치와의 오차는 (14-13.5, 15-14.8) = (0.5, 0.2) cm, 거리 $\sqrt{0.25+0.04}\approx 0.54$ cm이며 **다음 라운드 시작 시 보정**된다.
- 실제 inverse dynamics는 위치 차이를 직접 빼는 것이 아니라 **픽셀 입력 CNN/Transformer**가 관절 액션을 회귀하며, 학습 데이터가 (프레임쌍, 액션) 이어야 한다는 점이 핵심(p.22). (위 계산은 이해용 단순화.)

### 3.6 구체적 수치 예 2: 폐루프가 필요한 이유 (오차 누적 산수) **(일)**
- 개방루프(open-loop)로 전체 N스텝 액션을 한 번에 계획하고 각 스텝 성공확률 $p$가 독립이면 전체 성공확률 $p^N$.
  - $p=0.95,\ N=20$: $0.95^{20}\approx 0.358$ (36%)
  - $p=0.99,\ N=20$: $0.99^{20}\approx 0.818$
- 폐루프: 매 H스텝마다 실제 관측으로 재생성하여 편차를 교정하므로, 오차가 "복구 가능"하면 단순 곱보다 높아짐. 강의에서 이 수치를 말한 것은 아니며, 폐루프의 동기를 수식으로 보인 것일 뿐.

### 3.7 UniPi 파이프라인 요약표

| 단계 | 슬라이드 | 입력 | 출력 | 왜 필요 | 학습 필요? |
|---|---|---|---|---|---|
| 1 첫 프레임 조건 + tiling | p.9 | 첫 프레임, 텍스트, 노이즈 | 듬성듬성한 비디오(키프레임) | 시간이 지나도 장면 일관성 유지 | 비디오 모델 (사전학습 가능, p.18) |
| 2 Temporal super-res | p.9-10 | coarse 비디오 | 촘촘한 H frames | 큰 계획 후 세부 채움 (plan) | 별도 SR 모델 (일) |
| 3 Inverse dynamics | p.11 | 인접 프레임 쌍 | 액션 | 비디오 -> 로봇이 이해하는 명령 | **small, per-task**, GT action-video 쌍 필요 (p.22) |
| 4 Action execution | p.12 | 액션 H개 | 환경 변화, 새 관측 | 실제 수행, 새 관측으로 재계획 | 없음 |

### 3.8 스스로 점검 (3절)
1. **Q**: UniPi 4단계를 순서대로 쓰고 각 이유를? **A**: 3.7 표.
2. **Q**: 왜 첫 프레임을 모든 미래 프레임에 tile하나? **A**: 시간이 지나며 색/물체가 바뀌거나 사라지는 일관성 붕괴를 막기 위해 (교수: 첫 프레임의 주황 블록이 마지막 프레임에도 있어야 함).
3. **Q**: temporal super-resolution은 이미지 super-resolution과 무엇이 다른가? **A**: 늘리는 축이 공간이 아니라 시간(슬로모션과 비슷).
4. **Q**: 위 3.5 표에서 $a_1$을 구하라. **A**: (14-12, 18-20) = (+2, -2).
5. **Q**: inverse dynamics가 UniPi의 약점인 이유? **A**: 태스크별 소형 모델 + GT action-video 쌍 필요 (p.11, p.22).
6. **Q**: 액션을 실행한 뒤 왜 첫 프레임으로 되돌리나? **A**: 실제 관측으로 재계획해 비디오 계획과 현실의 어긋남이 누적되는 것을 막는다 (폐루프).
7. **Q (혼동)**: inverse dynamics와 inverse kinematics는 같은 것인가? **A**: 아니다. 교수는 **비유**로 든 것. kinematics는 기하(관절각 <-> 끝점), dynamics는 상태 전이(프레임 쌍 -> 액션)이다.


---

## 4. UniPi 평가와 장점 (p.13-p.19)

### 4.1 평가 지표: Task completion accuracy = 성공/실패 (p.13)
- [28:43-30:30] 교수: 지금까지 평가 이야기를 많이 안 했다. FID, FVD 같은 것이 정답이 아니다. 여기서는 **태스크를 성공했는가 실패했는가**로 평가 (task completion accuracy). 교수 문장 취지: "비디오만 잘 만들면 되는 게 아니라 궁극 지표는 성공 여부". 이유 해석("비디오 품질 지표가 로봇 성능을 대변하지 않는다")은 **(일)**.
- 판정 방법 [30:30-31:23]: 시뮬레이션이면 상태에서 직접 판정(규칙 기반), 만들기 어려운 환경에선 **VLM에게 "태스크가 잘 수행됐나요?"** 라고 물음. 교수: "VLM이 얼마나 타당한가는 논란의 여지가 있다. 1~5점으로 평가하라고 하면 **VLM마다/호출마다 스케일이 달라질 수 있다**(어떤 VLM은 후해서 3~5, 어떤 건 짜서 1~3)". 그래서 "VLM 평가는 아직 정립되지 않았고, 사용한다면 **어떤 프로젝트/모델/질문을 썼는지 명시**해야 한다".
- 태스크 종류: **Place** ("place X in Y" - 블록을 박스에 넣기), **Relation** ("place X to the left of Y" - 위치 관계, 더 어려움). 데이터 분할: **Seen**(학습 때 본 조합) / **Novel**(본 적 없는 조합).

**왜 FID/FVD가 아닌가 (일)**: FID/FVD는 "생성 영상이 실제 영상 분포와 얼마나 닮았나"를 재는 품질 지표다. 영상이 예뻐도 블록이 박스에 안 들어갈 수 있고, 반대도 가능하다. 로봇의 목적은 **일을 해내는 것**이므로 성공/실패가 맞는 지표다.

### 4.2 결과표 (p.13, Table 1; 교수 강조 지점)

![p.13 Evaluation table](../textbook/figures/08_p13.png)

| Model | Seen Place | Seen Relation | Novel Place | Novel Relation |
|---|---|---|---|---|
| State + Transformer BC | 19.4 ± 3.7 | 8.2 ± 2.0 | 11.9 ± 4.9 | 3.7 ± 2.1 |
| Image + Transformer BC | 9.4 ± 2.2 | 11.9 ± 1.8 | 9.7 ± 4.5 | 7.3 ± 2.6 |
| Image + TT | 17.4 ± 2.9 | 12.8 ± 1.8 | 13.2 ± 4.1 | 9.1 ± 2.5 |
| Diffuser | 9.0 ± 1.2 | 11.2 ± 1.0 | 12.5 ± 2.4 | 9.6 ± 1.7 |
| **UniPi (Ours)** | **59.1 ± 2.5** | **53.2 ± 2.0** | **60.1 ± 3.9** | **46.1 ± 3.0** |

- 읽는 법: baseline은 대부분 한 자릿수~10%대, UniPi는 46~60%. (± 뒤는 불확실성/오차 범위 표기 (일: 표준오차 등으로 보이나 슬라이드에 정의 없음).)
- baseline 약어 (일): BC = behavior cloning(전문가 시연을 흉내내는 지도학습), TT = Trajectory Transformer, Diffuser = 궤적 자체를 diffusion으로 생성하는 plan 방법. 슬라이드에는 약어 정의 없음.
- 슬라이드 p.16의 막대그래프는 UniPi 막대가 대략 60, 53, 60, 41~46 근처로 그려져 있음(Novel Relation 막대가 표 46.1과 약간 달라 보임). 숫자는 표(p.13) 기준으로 읽는 것이 안전하다 **(일, 추정: 그래프 눈금 해석이므로 확정 아님; "시험은 표 기준"이라는 판단은 필자의 추측이며 교수 발언 아님)**.
- 교수 [31:23-32:39]: "대부분의 모델이 seen에 비해 novel에서 못한다. UniPi는 novel에서도 높은 확률." 그리고 교수의 말투로, 기존 baseline이 조금 못하거나 비슷할 때 "자기네 방법이 제일 잘한다"는 주장을 하는 논문이 많다는 비평적 코멘트도 있었음 (오인식 있어 완전 확신은 아님 **(추정)**).
- 교수의 "60% 정도 성공" 언급은 질의응답 [1:11:32]에도 나옴.

**숫자 읽기 연습 (일, 계산 검증)**
- Novel Place: UniPi 60.1 vs baseline 중 최고 13.2(Image + TT) -> $60.1/13.2 = 4.55 \approx 4.6$배. (state+BC 11.9, Image+BC 9.7, Diffuser 12.5는 모두 13.2 이하.)
- Seen Place -> Novel Place로 갈 때 변화: UniPi 59.1 -> 60.1 (+1.0, 거의 동일). State + Transformer BC 19.4 -> 11.9 (-7.5), Image + TT 17.4 -> 13.2 (-4.2). 즉 baseline은 novel에서 떨어지고 UniPi는 떨어지지 않는다 (교수 코멘트와 일치).
- Relation 태스크는 Place보다 어렵다: UniPi Seen 59.1(Place) -> 53.2(Relation), Novel 60.1 -> 46.1.

### 4.3 장점 4가지 (p.14)
1. **Combinatorial generalization** (굵게 표시됨 = 강조)
2. Multi-task learning
3. Action planning
4. **Real world transfer** (굵게 표시됨 = 강조)

### 4.4 Combinatorial generalization (p.14-p.16)

![p.15 Combinatorial generalization: input frame -> synthesized video plan](../textbook/figures/08_p15.png)

![p.16 결과 막대그래프](../textbook/figures/08_p16.png)

- 슬라이드 그림: 여러 도형(구, 큐브 등) 장면. 목표 예: "Put an orange block left of a red block", "Put a red block on a purple block", "Put a yellow block in the brown box" (p.15의 Input Frame -> Synthesized Video Plan).
- 정의: "**Unseen combination of goals**" - 학습 데이터에 모든 (물체 색 x 모양 x 관계) 조합이 있지 않아도, 본 요소들의 **새 조합**에 일반화.
- 교수 설명 [33:25-37:57]: 데이터 표에서 (모양 x 색깔) 조합이 일부 비어 있다. 비어 있는 조합에 대해서도 잘 한다는 것이 combinatorial generalization. 예: "orange block을 red block 왼쪽에" - 학습에서 본 적 없는 새 구성. 비디오 모델의 좋은 특성이며, 교수는 **"아기 얼굴에 수염이 있는 이미지"** 같은 조합 생성 비유를 들었음 (사람 나이별 특징을 학습한 모델이 본 적 없는 조합을 만듦; 오인식 구간이라 취지만 확실 **(추정)**).
- **왜 가능한가** (일): 생성모델이 객체/속성/관계를 각각 분해된 표현으로 학습하여 새 조합을 합성. 반면 BC(behavior cloning) 기반 baseline은 (상태, 액션)을 암기하는 경향이 큼.
- 정량 해석: Novel Place 기준 UniPi 60.1% vs 최고 baseline 13.2% -> 약 4.6배.

**조합 개수 산수 (일, 가상)**: 색 6종 x 모양 3종 = 18종 물체. "A를 B의 왼쪽에" 쌍은 $18\times17=306$가지. 학습에서 이 중 일부(예: 200가지)만 보았다면 나머지 106가지는 novel 조합이다. "본 요소(orange block, red block, left of)를 다시 조합"하는 능력이 combinatorial generalization이다.

### 4.5 Real world transfer (p.17)

![p.17 Real world transfer](../textbook/figures/08_p17.png)

- 슬라이드 사진: "Put Banana in Pot or Pan", "Lift Bowl", "Put Carrot on Cutting Board", "Put Detergent from Sink into Drying Rack" - 입력 프레임과 생성된 비디오 계획.
- 교수 [37:57-40:30]: 시뮬레이션뿐 아니라 실세계 영상에서도 그럴듯한 계획 비디오를 만든다 ("리얼 월드에서도 잘한다", 전사 L231 취지).
- **(일, 필자 보충, 강의에서 말하지 않음)**: 비디오 모델이 인터넷 규모 데이터로 사전학습되어 실세계 도메인 갭이 상대적으로 작을 것이라는 설명. 위 교수 발언과 구분할 것.
- 주의: 슬라이드가 보여주는 것은 주로 **생성된 비디오 계획의 품질**이며, 로봇 성공률 표는 이 슬라이드에 없음.

### 4.6 사전학습 비디오 모델이 도움 (p.18)

![p.18 Pre-trained video model helps](../textbook/figures/08_p18.png)

- 비교: Input Frame / **Scratch** / **Pretrained** 세 열. 예: "Pick up yellow corn", "Put carrot on burner".
- 결론 문장 (p.18): "**Pre-trained video model helps.**" Scratch는 물체가 흐려지거나 변형되지만, Pretrained는 장면이 보존됨 (그림 관찰).
- 교수 [39:39-40:30]: 최초 사전학습된 비디오 모델을 가져다 쓰면 첫 프레임의 물체를 더 잘 유지 -> "비디오 모델이 좋아지면 policy도 더 좋아지겠다. 로봇도 계속 발전할 수 있겠다."

### 4.7 UniPi 결론 (p.19)
- "**video == a universal interface for action (<- inverse dynamics model ->) and observation**"
- "**text == a universal interface for task description**"
- 교수 [40:30-41:58]: 비디오 모델이 observation 역할을 하고, 그 observation에서 일어날 일을 비디오 모델이 예측하고, inverse dynamics를 거치면 액션. 태스크 기술은 텍스트가 보편 인터페이스.

### 4.8 열린 문제 (교수 개인 의견, 슬라이드 없음) [41:58-43:28]
- 텍스트 조건이 **모호**함: "앞으로 걸어가라"만 쓰면 문(장애물)이 있어도 그냥 통과하는 영상이 나올 수 있고, "문을 밀고 앞으로 걸어가라"처럼 써야 잘 된다. 그러면 text conditioning이 번거롭다.
- 또한 속도(급하게 밀지/천천히) 같은 행동 양식을 어떻게 고를 것인가도 미해결. 교수: "교과서 수업이 아니라 최근 개념을 다루는 재미 중 하나. 여러분이 이 문제를 어떻게 풀지 생각해 보라."

### 4.9 스스로 점검 (4절)
1. **Q**: 왜 task completion accuracy인가? **A**: 로봇의 목적은 일을 성공시키는 것이며, FID/FVD 같은 영상 품질 지표는 그것을 직접 말해 주지 않는다 (교수: 궁극 지표는 성공 여부).
2. **Q**: VLM으로 성공을 판정할 때 교수가 지적한 문제는? **A**: VLM마다/호출마다 점수 스케일이 다를 수 있어 정립되지 않았다. 사용 시 프로젝트/모델/질문을 명시.
3. **Q**: Place와 Relation의 차이는? **A**: 전자는 "X를 Y에 놓아라", 후자는 "X를 Y의 왼쪽에 놓아라"(더 어려움). Seen/Novel은 학습에서 본 조합 여부.
4. **Q**: Novel Place에서 UniPi는 최고 baseline의 몇 배? **A**: 60.1/13.2 ≈ 4.6배.
5. **Q**: 사전학습 비디오 모델의 효과를 한 문장으로? **A**: Scratch는 물체가 흐려지거나 변형되고, Pretrained는 장면이 보존된다 (p.18).
6. **Q (혼동)**: "Real world transfer" 슬라이드는 로봇 성공률을 보여 주는가? **A**: 아니다. 입력 프레임과 생성된 비디오 계획의 품질을 보여 준다.

---

## 5. 맥락: VLM vs VLA vs Image-to-video (p.21)

![p.21 VLM vs VLA vs Image-to-video](figures_hi/08_hi_p21.png)

슬라이드 표 (컵 예시):

| Model type | Typical output | Illustrative cup task |
|---|---|---|
| VLM | Language response | Describe where the cup is |
| VLA | Robot action | Move the gripper toward the cup |
| Image-to-video model | Future visual frames | Show a cup being picked up |

질문: **"How do we make a robot pick up a cup?"**

- 교수 설명 [46:28-49:13]: VLM은 (이미지, 텍스트) -> 텍스트 답 ("컵이 빨간 튜브 옆에 있다"). VLA는 VLM에 **액션 출력**을 붙여 (이미지, "그리퍼를 컵으로 움직여라") -> **모터 명령**. 요즘 로봇은 VLA(교수는 VLM에 L/A를 붙인 "VLA"로 만든다고 설명)로 많이 만든다. 반면 image-to-video 모델은 **로봇을 위한 모델이 아니라** 컵이 집어지는 **미래 프레임**을 그린다.
- 이 장은 "image-to-video 모델로 로봇이 컵을 집게 하려면?"의 두 가지 답(UniPi, PhysWorld).
- VLA 자체는 이후 주차에서 다룬다. 강의계획 p.2의 순서는 **Physics + 퀴즈 2 -> VLM -> VLA -> VLA + 퀴즈 3 -> Recent papers x3 -> 기말고사**이다 (슬라이드 p.2, 12절 참고).

**세 모델의 입출력 정리 (일)**
| 구분 | 입력 | 출력 | 로봇에 쓰려면 |
|---|---|---|---|
| VLM | 이미지 + 텍스트 | 텍스트 | 출력이 말이라 그대로는 못 움직임 |
| VLA | 이미지 + 텍스트 | 액션(모터 명령) | 바로 쓸 수 있으나 액션 라벨 데이터 필요 (일) |
| Image-to-video | 이미지 (+텍스트) | 미래 프레임 | 프레임 -> 액션 변환이 따로 필요 (UniPi: inverse dynamics, PhysWorld: 재구성+RL) |

---

## 6. UniPi의 한계와 PhysWorld의 동기 (p.22-p.26)

### 6.1 UniPi의 약점 (p.22)

![p.22 Inverse dynamics needs GT action-video pairs](../textbook/figures/08_p22.png)

- **"Inverse dynamics? Need GT action-video pairs."** [49:13-50:28]
- 교수: 로봇이 "이런 방식으로 움직이면 이런 비디오가 나온다"는 **액션-영상 쌍 데이터를 수집**해야 하고 번거롭다. 태스크마다 **따로 학습**해야 한다는 것이 한계. "이번엔 그러지 않게 하자"가 PhysWorld의 출발.

### 6.2 RL 복습 (p.23-p.26)
- p.23: Reinforcement learning = agent <-> environment (축구장 안의 휴머노이드 모양 agent).
- p.24: **RL in the real world** - 강아지 로봇이 걷기를 배우는 실험 영상 ("2x real time", "After 72 minutes..." 로 보임; 출처 Learning to Walk in the Real World with Minimal Human Effort). 교수 [50:59-52:06]: 실세계에서 RL은 시도가 매우 많이 필요하고 로봇이 넘어지며 힘들다. 그래서 보통 **시뮬레이션에서 먼저 한 뒤 transfer**한다.
- p.25: **RL in a world model** - Veo가 만든 숟가락-접시 영상 [52:06-53:36]. 교수: 이 영상은 비디오 모델이 **생성**한 것이고, 목표는 로봇이 그 영상의 일을 하게 만드는 것 (생성된 비디오에서는 로봇 팔이 아니라 **사람 손**이 숟가락을 잡고 있음, p.20 [45:28-46:28]).
- p.26: RL이 필요로 하는 것.

![p.26 RL needs: environment & reward vs world model & reconstruction](figures_hi/08_hi_p26.png)

| 고전 RL이 필요한 것 | PhysWorld가 대체 |
|---|---|
| 1. an environment | 1. **a world model** |
| 2. a reward function | 2. **reconstruction** |

- 에이전트-환경 루프 (슬라이드 이미지): Agent --(Action $a_t$)--> Environment --(State, Reward $s_t, r_t$)--> Agent.
- 교수 [53:36-55:20]: 환경은 "에이전트 액션을 받아 상태 변화와 보상을 주는 것", reward 설계에 따라 policy가 할 일이 달라지므로 태스크마다 reward 설계가 필요 -> PhysWorld는 **월드 모델이 환경 역할**을 하고, **월드 모델의 상태 변화(생성 비디오)를 reconstruction으로 따라하는 것을 reward로** 쓴다.

**왜 "사람 손" 영상이 문제인가 (일 + 슬라이드)**: 비디오 모델은 로봇이 아닌 사람 손으로 숟가락을 잡는 영상을 만든다. UniPi식으로 이 영상에서 직접 로봇 액션을 뽑으려면 사람 손 -> 로봇 팔 대응이 필요하다. PhysWorld는 **로봇 동작이 아니라 "물체(숟가락, 토마토)의 움직임"만** 영상에서 가져오고, 로봇은 시뮬에서 그 물체 움직임을 재현하도록 배운다 (7절). 이 대응 설명은 필자의 해석(일)이며, 교수는 "생성 영상의 손이 사람 손"이라는 사실을 짚었다.

### 6.3 스스로 점검 (5-6절)
1. **Q**: VLM, VLA, image-to-video 출력은? **A**: 언어 응답 / 로봇 액션 / 미래 프레임 (p.21).
2. **Q**: PhysWorld가 고전 RL의 두 요구(environment, reward)를 각각 무엇으로 대체? **A**: world model, reconstruction (p.26).
3. **Q**: 왜 실세계 RL 대신 시뮬레이션인가? **A**: 실세계 RL은 시도가 매우 많이 필요하고 로봇이 넘어지는 등 힘들어서 시뮬에서 먼저 한 뒤 transfer (교수 [50:59]).
4. **Q**: UniPi의 약점은? **A**: GT action-video 쌍 수집 + 태스크별 inverse dynamics 학습 (p.22).


---

## 7. PhysWorld 파이프라인 (p.27-p.34) - 블록별 해설

### 7.0 전체 개요 (p.27)

![p.27 PhysWorld Overview](figures_hi/08_hi_p27.png)

**슬라이드 이미지에서 읽은 구조** (색 박스 4개): 초록 "Image & Task Prompt" -> 파랑 "Task-Conditioned Video Generation" -> 주황 "Physical World Modeling & Learning" (4D Point Cloud Reconstruction -> Textured Mesh Generation -> Physical Scene Reconstruction, 그리고 그 아래 "Object-Centric Learning from the Physical World Model") -> 보라 "Zero-Shot Manipulation in the Real World". 입력 예: "Task: Pour the tomato from the pan into the white plate". 텐서 shape는 슬라이드에 **not shown**.

**블록별 해설 (읽기=슬라이드, 설명=필자(일)/교수)**

| # | 블록 | 입력 -> 출력 | 하는 일 | 왜 있는가 |
|---|---|---|---|---|
| ① | Image & Task Prompt | 첫 장면 사진(토마토가 든 프라이팬 + 흰 접시) + 문장 -> (다음 블록) | 현재 장면과 목표를 준다. 좌측에 depth 맵(컬러)도 함께 표시 | 목표와 장면 |
| ② | Task-Conditioned Video Generation | 이미지+텍스트 -> 생성 비디오(사람 손이 팬을 기울여 토마토를 붓는 3컷) | 비디오 모델(예: Veo3)이 "일이 되는 모습"을 상상 | 물체가 어떻게 움직일지의 **제안**(p.35) |
| ③ | 4D Point Cloud Reconstruction | 비디오 프레임 + depth -> 시간별 3D 점군 | 각 프레임을 깊이로 3D로 올림 (4D = 3D + 시간) | 시뮬레이터에 넣을 3D 정보 확보 |
| ④ | Textured Mesh Generation | 점군 -> 물체별 mesh (팬, 접시, 토마토, 바닥) | 물체를 하나씩 분리해 표면 모델 생성 | 물리 엔진은 mesh로 충돌을 계산 (일) |
| ⑤ | Physical Scene Reconstruction | mesh들 -> 시뮬 가능한 장면 | 물체를 원래 배치대로 합침 + 3가지 후처리(7.1) | 실제 시뮬레이터 안의 환경 |
| ⑥ | Object-Centric Learning from the Physical World Model | 시뮬 장면 + 로봇 -> 학습된 policy | 시뮬에서 로봇 팔(흰색)이 RL로 토마토 붓기를 학습 | 비디오의 물체 궤적을 따라 하는 것이 reward (p.33) |
| ⑦ | Zero-Shot Manipulation in the Real World | 학습된 policy -> 실제 로봇 4컷 | 실세계 로봇에 배포 | 시뮬에서 배운 것을 현실에서 수행 |

**데이터 흐름 (번호순)**
1. 이미지 + 텍스트를 받는다.
2. 비디오 모델이 미래 영상을 생성한다 (물체 움직임 제안).
3. 첫 이미지/프레임들에서 depth를 구해 3D로 unproject -> 4D 점군.
4. 점군에서 물체별 textured mesh를 만든다.
5. mesh를 합쳐 물리 장면을 구성하고 질량 부여, 중력 정렬, 충돌 보정.
6. 시뮬에서 RL을 돌린다. reward = "시뮬 물체가 비디오 속 물체 궤적을 따라가는가" + 파지 유지.
7. 학습된 policy를 실세계 로봇에 적용(zero-shot).

**ASCII 도식 (필자)**
```
 image + "pour tomato into plate"
        |
        v
 [Video model] -> generated video (object motion: PROPOSAL)
        |  + depth
        v
 [4D point cloud] -> [textured meshes per object] -> [physical scene]
        |                                              + mass (VLM)
        |                                              + gravity align
        |                                              + collision fix
        v
 [RL in simulator]  reward = track video object trajectory + keep grasp
        |
        v
 policy -> real robot (zero-shot)
```

슬라이드는 p.28(시뮬 환경 생성), p.29(RL), p.30(Deploy)로 같은 그림을 강조 부분만 바꿔 반복.

### 7.1 Generate a simulation environment (p.28; 교수 [55:20-57:41])

![p.28 Generate a simulation environment](../textbook/figures/08_p28.png)

순서:
1. **이미지 + 텍스트**(예: "토마토를 접시에 부어라") -> 비디오 생성 (비디오 모델은 쉽게 가져다 씀).
2. 첫 이미지에 **depth 추정**(어디가 가깝고 어디가 먼가; 슬라이드 좌측 컬러 depth 맵). 모든 프레임에 depth를 구해 **3D로 unproject** -> **4D point cloud** (3D + 시간 = 비디오 전체의 점군 시퀀스).
3. 점군에서 **물체를 하나씩 분리**해 **textured mesh** 생성 (프라이팬 mesh, 접시 mesh, 바닥 mesh 등). 도구는 Blender 등 여러 가지, 교수는 "구현 상세라 자세히 다루지 않겠다".
4. 이를 다시 합쳐 **시뮬레이션 가능한 물리 장면(physical scene reconstruction)** 구성.

**unproject 한 점의 산수 (일, 가상 수치)**: 핀홀 카메라에서 픽셀 $(u,v)$, 깊이 $Z$, 초점거리 $f$, 주점 $(c_x,c_y)$이면 $X=(u-c_x)Z/f$, $Y=(v-c_y)Z/f$. 예: $f=500$, $c=(320,240)$, 픽셀 $(420,240)$, $Z=1.0$ m -> $X=(100)(1.0)/500=0.2$ m, $Y=0$. 즉 이미지 중심에서 오른쪽 100픽셀 점은 카메라 앞 1 m에서 오른쪽 0.2 m 위치의 3D 점이 된다. 프레임마다 이렇게 하면 시간축이 더해진 점군(4D)이 된다. (슬라이드에는 이 수식 없음)

위 3단계 후처리 3가지(p.31-p.32):

![p.31 Physical properties: VLM으로 질량 추정](figures_hi/08_hi_p31.png)

*(p.31 슬라이드 이미지: 좌측 "Physical properties"(진함), "Gravity alignment", "Collision optimization"(흐림). 오른쪽에 4D Point Cloud -> Textured Mesh -> Physical Scene 그림과 "How much does the tomato weigh? ..." 문구.)*

![p.32 Gravity alignment / Collision optimization](figures_hi/08_hi_p32.png)

- **Physical properties**: "Use a VLM to estimate typical mass from object categories." 예: "How much does the tomato weigh?" -> VLM이 대략 몇 g이라고 답 -> 그 값을 mesh의 질량으로 **할당** [59:11-1:00:23]. 비디오 생성 모델은 질량/힘 같은 물성을 모르고 "정답 라벨이 없다"는 점이 이유.
- **Gravity alignment**: "Rotate the reconstructed scene so the **support normal matches world up**." 재구성된 점군은 중력 방향이 맞지 않을 수 있으니, 지지면(테이블)의 법선이 월드 위쪽과 일치하도록 회전. [1:00:23-1:01:52]
- **Collision optimization**: "Adjust object height to reduce initial **penetration** into the background." 점군 재구성 때문에 물체가 바닥에 파고들 수 있으므로 높이를 조정. (슬라이드 p.32의 전후 그림.) 교수는 점군의 **가려진 부분(예: 토마토 뒤의 접시 면)이 비어 있어** 채워야 한다고도 언급.

물리 엔진은 Unreal 계열 등을 쓸 수 있다고 언급: 교수 "물리 엔진 예를 들어서 언리얼 파이브" (전사 L362 확인).

**세 후처리가 필요한 이유 (일)**: 시뮬레이터는 "질량, 중력 방향, 겹침 없음"이 맞아야 물리적으로 말이 되는 결과를 낸다. 점군 재구성은 (1) 질량을 모르고 (2) 카메라 기준 좌표라 "위"가 어디인지 모르고 (3) 노이즈로 물체가 바닥에 파고들 수 있다. 각 문제를 하나씩 푸는 것이 세 후처리.

**중력 정렬 숫자 예 (일)**: 카메라가 15도 기울어 테이블 법선이 $(0, \sin15^\circ, \cos15^\circ)$처럼 월드 위 $(0,0,1)$와 어긋나 있다고 하자. 두 벡터의 사잇각 = $\arccos(\cos15^\circ)=15^\circ$. 장면 전체를 이 각만큼 회전하면 법선이 월드 위와 일치한다. $\sin15^\circ\approx0.259$, $\cos15^\circ\approx0.966$.

**충돌 보정 숫자 예 (일)**: 토마토 바닥이 테이블 면 아래 $2$ mm에 있으면(침투 2 mm) 높이를 $+2$ mm 올려 침투를 0으로 만든다. 시뮬이 시작 순간 겹친 물체를 튕겨내는 것을 막는다.

### 7.2 Run RL (p.29, p.33)

![p.33 Reward 식 (8) (9)](figures_hi/08_hi_p33.png)

- 로봇이 시뮬 안에서 이것저것 시도하며 "토마토를 접시에 담는" 방법을 탐색 (일반 RL).
- **Reward (p.33, 식 8, 9)**:

식 (8) **object tracking reward**:
$$ r_t^{\text{trk}} = w_{\text{pos}}\, e^{-k_{\text{pos}}\|\mathbf{p}_t^{\text{obj}}-\mathbf{p}_t^{o}\|_2} + w_{\text{ori}}\, e^{-k_{\text{ori}}\|\mathbf{q}_t^{\text{obj}}-\mathbf{q}_t^{o}\|_2} $$
- $\mathbf{p}_t^{o}$, $\mathbf{q}_t^{o}$: **비디오가 생성한(관측된) 물체의 위치/자세** (슬라이드에서 "generative"로 표기). $\mathbf{p}_t^{\text{obj}}$, $\mathbf{q}_t^{\text{obj}}$: **시뮬레이션 안 물체**의 위치/자세 (슬라이드 "simulation generated").
- 직관: 시뮬 물체가 비디오 속 물체 궤적과 가까울수록 reward가 1에 가까움(지수 감쇠). "비디오가 제안한 물체 움직임을 시뮬에서 재현하라."

식 (9) **grasp reward**:
$$ r_t^{\text{grasp}} = -w_{\text{grasp}}\ \mathbf{1}\big[\|\mathbf{p}_t^{\text{ee}}-\mathbf{p}_t^{\text{obj}}\|_2 > \tau\big] $$
- ee = end-effector(로봇 끝단 효과 장치, 그리퍼). 잡고 이동하는 동안 end-effector와 물체 거리가 임계값 $\tau$보다 멀면 **벌점**: 안정적 파지를 유도 (교수 [1:04:13-1:05:15]: "붙잡고 있어야 하는데 멀어지면 안 된다"; 식이 loss처럼 보이지만 앞에 음수를 붙여 reward로 쓴 것).
- 슬라이드 원문(p.33): "We aim for simple rewards that can generalize to diverse tasks."

교수의 핵심 포인트 [1:03:10-1:04:08]: **비디오에서 관측된 물체 궤적은 우리가 바꿀 수 없다(고정)**. 바꿀 수 있는 것은 시뮬 안 로봇의 행동뿐. 따라서 "고정된 목표 궤적에 시뮬 물체를 맞추는" 문제가 되며 reward 설계가 **태스크 무관하게 단순**해진다.

**수식 항별 의미 (일)**
| 기호 | 뜻 | 역할 |
|---|---|---|
| $w_{\text{pos}}, w_{\text{ori}}$ | 위치항/방향항 가중치 | 두 항의 중요도 |
| $k_{\text{pos}}, k_{\text{ori}}$ | 지수 감쇠 속도 | 클수록 작은 오차에도 reward가 급락 |
| $\|\cdot\|_2$ | L2 거리 | 위치는 m 단위 거리, $\mathbf{q}$는 자세(quaternion으로 보이나 슬라이드엔 정의 없음) |
| $\mathbf{1}[\cdot]$ | 조건이 참이면 1, 거짓이면 0 | 임계값 $\tau$를 넘으면 벌점 |

수치 예 (일: 가상 값). $w_{\text{pos}}=1$, $k_{\text{pos}}=10$ (m 단위), 방향항 무시:
- 위치 오차 0 m -> $e^0 = 1.0$
- 오차 0.05 m -> $e^{-0.5} \approx 0.607$
- 오차 0.1 m -> $e^{-1} \approx 0.368$
- 오차 0.2 m -> $e^{-2} \approx 0.135$
- 오차가 클수록 급격히 0으로. grasp: $\tau=0.03$ m, 거리 0.05 m이면 $r^{\text{grasp}} = -w_{\text{grasp}}$ (벌점 발생), 0.02 m이면 0.

**한 스텝 총 reward 예 (일)**: $w_{\text{pos}}=1, w_{\text{ori}}=0.5, k_{\text{pos}}=10, k_{\text{ori}}=2$, 위치 오차 0.05 m, 자세 오차 0.5, $w_{\text{grasp}}=0.2$, 거리 0.02 m (벌점 없음): $r=1\cdot e^{-0.5}+0.5\cdot e^{-1.0}+0 = 0.607+0.5(0.368)=0.607+0.184=0.791$. 만약 거리가 0.05 m로 벌어지면 $0.791-0.2=0.591$.

**UniPi와 비교해 이 reward가 왜 쉬운가 (일)**: 전통 RL은 태스크마다 "토마토가 접시 위에 오면 +1" 같은 reward를 사람이 짠다. 여기서는 목표 궤적이 **비디오에서 자동으로** 나오므로 reward 식이 모든 태스크에서 같다 (슬라이드: simple rewards that can generalize to diverse tasks).

### 7.3 Deploy (p.30)
- 학습한 policy를 **실세계 로봇에 zero-shot 배포** ("Zero-shot Manipulation in the Real World"). 사진: 토마토를 프라이팬에서 흰 접시로 옮기는 실제 로봇 4컷 (p.27 우측 보라 박스와 같은 그림).
- 교수 [57:41-58:30]: 논문은 "zero-shot"이라 쓰지만 (약간 비슷한 사실 때문에) 완전히 마음에 들지는 않는다는 뉘앙스 (오인식 심해 **(추정)**; "이후 논문을 자세히 보면 궁금해질 수도 있다"는 취지).
- **zero-shot의 뜻 (일)**: 실세계 로봇에서 추가 학습/시연 없이 바로 수행한다는 뜻. 단, 시뮬에서 이미 RL로 학습했으므로 "학습 없이"는 아니라는 점이 교수 불만(추정)의 원인일 수 있다.

### 7.4 비디오 생성기가 좋아야 한다 (p.34)

![p.34 Video generator should be better](../textbook/figures/08_p34.png)

슬라이드: "**Video generator should be better.**" 지표 = percentage of usable videos, **usable == object poses are reliable**.

| 비디오 생성기 | usable 비율 |
|---|---|
| **Veo3** | **70%** |
| Tesseract | 36% |
| CogVideoX 1.5-5B | 4% |
| Cosmos-2B | 2% |

- 교수 [1:06:15-1:08:25]: Veo3로는 잘 되고 다른 비디오 모델로는 잘 안 된다 -> "비디오 모델이 좋아야 믿을 만하다". usable의 의미: 예를 들어 토마토와 프라이팬 사이 위치가 **프레임 간에 들쭉날쭉하지 않고 일정**하게 나오는 것.
- 교수의 비평 1: Veo3는 구글 내부 모델이라 외부에서 재현하기 어렵다("약간 치사하다"; 저희가 실험하고 싶으면 Veo3를 다운받아야 하는데 못 한다는 취지).
- 교수의 비평 2 (전사 L410 재확인): Cosmos는 **2B 같은 가장 작은 모델**을 비교 대상으로 가져온 점이 공정하지 않다. 전사는 "Cosmos 계열에서 아마 Veo3에 상응하는 사이즈의 모델이라면 **최소한 16개 아니면 64밀리어(= 16B 또는 64B로 읽힘)**의 모델이어야 된다"로 되어 있다. 즉 구체값은 **약 16B 또는 64B (추정: 오인식이므로 단위/숫자 확정 불가)**. 이전 판의 "수십 B"는 이 범위를 요약한 표현이었다.
- 산술: usable 70%라면 100개 생성 중 30개는 버려야 함. 반대로 Cosmos-2B는 2/100이라 사실상 쓸 수 없음. 비율 격차 $70/2 = 35$배. Veo3 70% vs CogVideoX 4% = 17.5배, Veo3 vs Tesseract = 70/36 ≈ 1.94배.

**주의 (일)**: 이 표는 "공정한 모델 크기 비교"가 아니다(교수 비판). 크기 차이와 생성기 계열 차이가 섞여 있어 "Veo3가 70%"를 곧바로 "모든 큰 모델이 좋다"로 일반화하면 안 된다.

### 7.5 PhysWorld 결론 (p.35)
1. **Generated video proposes object motion.**
2. **A reconstructed simulator supplies physical feedback.**

- 교수 [1:07:50-1:08:25]: 비디오가 물리적이지 않을 수도 있지만 그건 일단 접어두고, 비디오에서 추출한 토마토 무게 등으로 시뮬레이터가 **물리적으로 말이 되는 동작**을 하고, 그 안에서 reconstruction을 잘 하도록 **physical feedback**을 줌. (**왜 시뮬레이터인가**: 비디오 모델 혼자서는 물리 법칙을 보장 못하는 것을 물리 엔진이 보정.)

### 7.6 스스로 점검 (7절)
1. **Q**: PhysWorld 파이프라인 순서? **A**: 이미지+텍스트 -> 비디오 생성 -> depth/4D 점군 -> textured mesh -> physical scene (질량/중력/충돌 보정) -> RL -> 실세계 zero-shot.
2. **Q**: 4D point cloud의 4D는? **A**: 3D + 시간.
3. **Q**: 질량은 어떻게 얻나? 왜? **A**: VLM에 "토마토 무게?"를 물어 일반적 값을 mesh에 부여. 비디오 모델은 물성을 모르고 정답 라벨이 없기 때문.
4. **Q**: 식 (8)을 말로? **A**: 시뮬 물체의 위치/자세가 비디오 물체와 가까울수록 1에 가까운 값(지수 감쇠)을 받는다.
5. **Q**: 위치 오차 0.1 m, $k_{\text{pos}}=10$일 때 위치항? **A**: $e^{-1}\approx0.368$.
6. **Q**: 식 (9)에서 거리가 $\tau$보다 크면? **A**: $-w_{\text{grasp}}$ 벌점, 아니면 0.
7. **Q**: Veo3 70%와 Cosmos-2B 2%의 의미? **A**: 사용 가능한(물체 pose가 신뢰할 만한) 영상 비율. 비디오 생성기 품질이 결정적이라는 메시지이나, 교수는 Cosmos가 가장 작은 모델이라 불공정하다고 지적.
8. **Q (혼동)**: PhysWorld에서 로봇의 동작은 비디오에서 가져오는가? **A**: 아니다. 비디오에서 가져오는 것은 **물체의 목표 궤적**이고, 로봇 동작은 시뮬 RL이 찾는다.
9. **Q (혼동)**: 식 (9)는 loss인가 reward인가? **A**: 앞에 음수가 붙은 **reward**(벌점)이다.


---

## 8. 두 방식 비교 (교수 요약 [1:08:25-1:09:52] + 슬라이드)

교수의 요약: 폴리시 = "상황이 입력으로 주어졌을 때 로봇이 할 일을 알려주는 것". 첫 방식(UniPi)은 **생성된 비디오를 입력으로 액션을 직접 회귀(inverse dynamics)**. 두 번째(PhysWorld)는 **비디오 모델이 생성한 것을 로봇이 따라 하도록 reward를 설계**.

![p.36 Summary: Video models == policy](figures_hi/08_hi_p36.png)

### 8.1 UniPi vs PhysWorld

| 항목 | UniPi | PhysWorld |
|---|---|---|
| 비디오의 역할 | 계획(plan) 자체 | 물체 움직임의 **제안**(목표 궤적) |
| 액션 얻는 법 | **Inverse dynamics**로 프레임쌍 -> 액션 (회귀) | **RL**로 시뮬에서 탐색 |
| 필요한 추가 학습 | 태스크별 작은 inverse dynamics 모델, **GT action-video pair** 필요 | 시뮬 환경 재구성(depth, mesh, 질량 추정 등) + RL |
| Reward | 필요 없음 | **reconstruction 기반 reward** (tracking + grasp) |
| 환경 | 실제/시뮬 직접 폐루프 | 비디오에서 **재구성한 시뮬 환경** |
| 비디오가 물리적으로 틀릴 때 | inverse dynamics가 그대로 따라가려 함 | 시뮬레이터가 물리 피드백으로 제약 |
| 병목 | inverse dynamics 데이터/태스크별 학습 | 비디오 생성기 품질(usable 비율), 시뮬 재구성 비용 |
| 슬라이드 강조 | video == universal interface | generated video + simulator |

### 8.2 비디오 policy vs VLA vs 고전 RL (p.7, p.21, 교수 설명을 종합)

| 항목 | 고전 RL (MDP) | VLA (p.21) | 비디오 policy (UniPi 계열) | 월드모델 RL (PhysWorld) |
|---|---|---|---|---|
| 출력 | 액션 (정책) | **Robot action** | 미래 프레임 -> (inverse dynamics) 액션 | 미래 프레임 -> 시뮬 -> RL 정책 |
| 상태 인터페이스 | 환경별 | 이미지+언어 | 비디오 | 재구성 3D |
| Reward | 필요 | (교수 설명 없음) | 불필요 | reconstruction 기반 |
| 로봇 데이터 | 환경 상호작용 | 로봇 액션 라벨 필요 **(일)** | inverse dynamics용만 필요 | 시뮬만 |
| 약점 | 환경/보상/동역학 설계 | (슬라이드 범위 밖) | task별 inverse dynamics, 폐루프 비용 | 생성기 품질, 물성 추정의 휴리스틱 |

(VLA 행의 "로봇 액션 라벨 필요"는 일반 지식; 강의 p.21은 출력 종류만 구분.)

### 8.3 스스로 점검 (8절)
1. **Q**: 두 방식에서 비디오의 역할은 각각? **A**: UniPi는 비디오 자체가 계획이고 액션은 inverse dynamics로 회귀, PhysWorld는 비디오가 물체 움직임을 제안하고 시뮬레이터가 물리 피드백을 줌.
2. **Q**: 어느 쪽이 reward를 쓰나? **A**: PhysWorld만 (reconstruction 기반). UniPi는 reward 불필요(p.7).
3. **Q**: 각 방식의 병목은? **A**: UniPi: GT action-video 데이터와 task별 학습. PhysWorld: 비디오 생성기 품질과 시뮬 재구성 비용.
4. **Q**: 슬라이드의 최종 요약 문장은? **A**: "Video models == policy" (p.36).

---

## 9. Q&A 구간 [1:10:16-1:16:18] (녹취 품질 낮음 - 하)

- 질문 1(취지): 비디오 모델의 출력과 로봇이 실제 수행한 결과가 정확히 일치하지 않는데 괜찮은가? 교수: "괜찮다의 정의에 달렸다. 60% 정도 성공하는 수준이며, 100점이 아닌 차이는 당연히 있다. 비디오 모델이 완벽히 예측하지 않아도 성공하는 일은 일어날 수 있다. 그러나 비디오 모델이 로봇에게 시키려는 일과 완전히 같을 수는 없으므로, **현재로서는 '괜찮지 않다'가 답이고 그것을 해결하는 것이 풀어야 할 문제**" (교수 본인 의견이라고 명시).
- 질문 2(취지, 추정): 깊이/센서를 쓰지 않고 RGB만 쓰는 점, 비디오에서 최종 액션이 아니라 **중간 경로(궤적)까지만 생각하고 실행은 기존 방식**으로 하는 방법이 정확도 면에서 효율적인지. 교수: 관측이 RGB로 한정되어 depth도 틀릴 수 있으나 요즘 depth 추정 모델(Depth Anything류)이 매우 잘함. 실제 센서가 더 정확하겠지만 비디오 모델 학습용 데이터에 depth 센서를 모으려면 훨씬 비싸다. VLA 계열이 액션을 직접 뱉는 방식과 대비해 "궤적까지만 만들고 실행은 별도"는 동의하는 의견이라고 함. (오인식 많아 **(추정)**)
- 질문 3(추정): diffusion solver 속도 같은 실시간성 이야기 - 불명확. 해석 생략.

---

## 10. 교수 강조점 모음 (인용 + 타임스탬프)

| # | 강조 | 근거 위치 |
|---|---|---|
| 1 | "비디오 모델이 policy인가?" - **생성된 비디오에서 control action을 뽑을 수 있으면 Yes** | [07:02-08:41], p.6 |
| 2 | MDP의 3가지 번거로움(상태 인터페이스 / reward / dynamics가 환경마다 필요) -> "하나로 통합된" 대안 | [09:38-16:23], p.7 |
| 3 | 첫 프레임을 모든 미래 프레임에 tile하여 consistency 유지 | [19:41-22:49], p.9 |
| 4 | 시간 축 super-resolution = 슬로모션, coarse-to-fine = 로봇의 plan | [21:10-22:49], p.10 |
| 5 | inverse dynamics = inverse kinematics 비유, 태스크별 작은 모델 | [24:48-26:25], p.11 |
| 6 | 평가는 FID/FVD가 아니라 **task completion (성공/실패)**; VLM 판정은 논란 (스케일 불안정, 설정 명시 필요) | [28:43-31:23], p.13 |
| 7 | novel combination에서 baseline이 약하고 UniPi가 강함 = **combinatorial generalization** | [31:23-37:57], p.14-p.16 |
| 8 | 비디오 == action/observation의 universal interface, 텍스트 == task 기술의 universal interface | [40:30-41:58], p.19 |
| 9 | 텍스트 조건의 모호성은 미해결 (교수 개인 의견, 문 밀고 걷기 예) | [41:58-43:28] |
| 10 | UniPi 한계: GT action-video pair + task별 학습. 이것이 PhysWorld의 동기 | [49:13-50:28], p.22 |
| 11 | PhysWorld: 월드 모델이 환경, **reconstruction이 reward** | [53:36-55:20], p.26 |
| 12 | 비디오 생성기 품질이 결정적 (Veo3 70% vs Cosmos-2B 2%) | [1:06:15-1:08:25], p.34 |
| 13 | 결론 두 문장: 비디오는 물체 움직임을 제안, 시뮬레이터는 물리 피드백 | [1:07:50-1:08:25], p.35 |
| 14 | 요약: **Video models == policy** | [1:08:25-1:09:52], p.36 |
| 15 | 다음 주: 퀴즈 2 + audio-video 모델 | [00:29-01:32], p.37 |

---

## 11. 시험/퀴즈/기말 범위 단서 (정직한 정리)

이 절은 **녹취에서 실제로 확인되는 것**과 **확인되지 않는 것**을 구분한다. 전사는 CLOVA 자동 전사로 심하게 훼손되어 있으므로, 아래 (추정)은 모두 문맥 복원이다.

### 11.1 확인되는 사실
| # | 사실 | 근거 |
|---|---|---|
| 1 | 중간고사는 실시하지 않음(설문 결과). 이 날은 수업을 함 | Week9 전사 도입부 [00:29 부근] |
| 2 | 원래 이 날 퀴즈를 같이 볼 계획이었으나 결석자가 많아 **퀴즈 2는 다음 주로 연기** | Week9 [00:29-01:32], 슬라이드 p.37 "Next week: Quiz 2, audio-video models" |
| 3 | 퀴즈 2는 **Week10 수업 중/말미에 실시**되었다 | Week10 전사 L505 "오늘 퀴즈 보고 수업 들으시느라 고생하셨고" |
| 4 | 기말고사는 **15주차** | Week11 전사 L539 "기말고사는 15주 차에 보려고" |
| 5 | 강의계획(p.2) 순서: Course Introduction -> Flow Matching -> Video Models -> Video Models are General-Purpose Vision Learners -> Diffusion Forcing -> World Models -> **Physics, 퀴즈 2** -> Vision-Language Models -> Vision-Language-Action Models -> **Vision-Language-Action Models, 퀴즈 3** -> Recent papers x3 -> 기말고사. 즉 **퀴즈 3은 VLA 이후**, 기말고사는 맨 끝(15주차, 4번 사실) | 슬라이드 p.2 (PDF 텍스트 한글 깨짐; "퀴즈 2", "퀴즈 3" 표기는 이미지/텍스트에서 확인) |

### 11.2 퀴즈 범위에 관한 단서 (훼손된 전사의 추정; 확정 아님)
- Week9 서두 [01:32] (전사 L25-26)에서 교수가 지금까지를 되짚으며 말한 문장은 원문이 이렇다: "플로우 매칭하고 비디오 모델에 대해서 나눠 비디오 모델이 이런 것도 할 줄 알아라는 이야기를 **이 주차에 제가 퀴즈를 들었어요.** 2주차에 제가 없었어 가지고 하는 방향으로 바뀌었고 그다음에 뒷편 월드 모델 하고 그다음에 그리고 월드 모델의 약간 막바지로서 이제 피딕스(=physical AI로 추정) 이야기를 하려고 합니다."
- **이 문장은 전사가 크게 훼손되어 있다**(주어와 서술어가 맞지 않음). 필자의 복원(추정): "flow matching과 video model 구간은 퀴즈 1(또는 이미 다룬 범위)에 해당하고, 이후 월드 모델, 그리고 월드 모델의 막바지로서 physical AI를 하겠다"는 **수업 흐름 소개**이다.
- 따라서 **(추정)**: 앞선 퀴즈(퀴즈 1)는 flow matching + video model 쪽 범위였을 가능성이 있고, **퀴즈 2는 그 이후의 world model / (diffusion) forcing / physical AI 쪽을 포함할 개연성**이 있다. 근거는 (a) 위 흐름 소개, (b) 강의계획 p.2에서 "Physics, 퀴즈 2"가 World Models 다음 줄에 붙어 있다는 점, (c) 퀴즈 2가 이 장 다음 주(Week10)에 실시된 사실이다.
- **교수가 "이 장이 퀴즈 2 범위다/아니다"라고 명시한 말은 녹취에 없다.** 위 추정은 흐름상의 개연성일 뿐 범위의 확정이 아니다. 실제 범위는 교수의 공지 또는 별도 자료로 확인해야 한다.

### 11.3 이 장에서 기억할 것 (슬라이드/강의에 근거, 시험 예측 아님)
- 교수가 이 장에서 "중요하다/시험에 나온다"고 명시한 발언은 없다. 슬라이드가 명시적으로 강조한 지점(노란 하이라이트, 굵은 글씨, 요약 슬라이드)은 14절에 정리했다.

---

## 12. 용어 정리

| 용어 | 뜻 |
|---|---|
| Policy $\pi$ | 상태(관측)와 목표가 주어졌을 때 액션을 정하는 함수 |
| Sequential decision making | 액션을 한 번에 하나씩 순차적으로, 이전 결과가 다음 결정에 영향 |
| MDP | 상태, 액션, 전이(dynamics), reward로 정의되는 의사결정 모형 |
| Dynamics model | (상태, 액션) -> 다음 상태 규칙 |
| Reward function | 행동의 좋고 나쁨을 수치화한 신호 |
| Inverse dynamics | (이전 프레임, 다음 프레임) -> 그 사이 액션 |
| Forward / Inverse kinematics | 관절각 -> 끝점 / 끝점 -> 관절각 (교수 비유) |
| Tiling | 첫 프레임을 모든 미래 프레임 슬롯에 복제하여 조건으로 사용 |
| Temporal super-resolution | 프레임 수(시간 해상도)를 늘리는 모델, coarse-to-fine에 사용 |
| Task completion accuracy | 태스크 성공/실패 비율 (UniPi 평가 지표) |
| Place / Relation | "X를 Y에 놓아라" / "X를 Y의 왼쪽에 놓아라" 태스크 |
| Seen / Novel | 학습 중 본 조합 / 본 적 없는 조합 |
| Combinatorial generalization | 본 요소들의 새로운 조합에 대한 일반화 |
| VLM / VLA | 언어 응답 출력 / 로봇 액션 출력 모델 (p.21) |
| 4D point cloud | 3D 점군 + 시간 (프레임별 점군 시퀀스) |
| Textured mesh | 텍스처가 붙은 물체 표면 3D 모델 |
| End-effector (ee) | 로봇 팔 끝단의 작용 부분(그리퍼) |
| Gravity alignment | 지지면 법선을 월드 위쪽에 맞추는 회전 |
| Collision optimization | 초기 침투(penetration)를 줄이도록 높이 조정 |
| Object tracking reward | 시뮬 물체를 비디오 속 물체 궤적에 맞추게 하는 reward |
| Grasp reward | 파지 시 end-effector-물체 거리가 멀면 벌점 |
| Usable video | 물체 pose가 신뢰할 만한 생성 비디오 |
| Zero-shot manipulation | 실세계 로봇에서 추가 학습 없이 수행 (논문 표현) |
| Open-loop / Closed-loop | 계획을 한 번에 실행 / 실행 후 관측으로 다시 계획 (일) |
| BC / TT / Diffuser | 모방학습 / Trajectory Transformer / 궤적 diffusion baseline (일, 슬라이드 정의 없음) |

---

## 13. 이해 점검 (자가 문제) **(일: 학습용)** - 종합

1. MDP의 세 가지 불편함과 UniPi가 각각 어떻게 대체하는지 표로 설명. (2.1절)
2. UniPi에서 첫 프레임 tiling이 필요한 이유, coarse-to-fine temporal super-res가 필요한 이유. (3.1, 3.2절)
3. 왜 FID/FVD 대신 task completion accuracy인가? VLM 판정의 문제점은? (4.1절)
4. UniPi의 약점은 무엇이고, PhysWorld는 그것을 어떻게 피하는가? 그리고 새로 생기는 약점은? (6.1, 7.4, 8.1절)
5. 식 (8), (9)를 말로 설명하고, 위치 오차 0.1 m, $k_{\text{pos}}=10$일 때 위치항을 계산 ($e^{-1}\approx 0.368$). (7.2절)
6. Usable 비율 70% vs 2%가 의미하는 바와, 교수가 지적한 비교의 불공정성. (7.4절)
7. VLM / VLA / image-to-video의 차이를 컵 예시로 설명. (5절)
8. 강의계획에서 퀴즈 3과 기말고사의 위치는? (11.1절)

**해답 요약**: 1-> 2.1표. 2-> 일관성 유지 / 긴 비디오의 비용과 오차 완화. 3-> 목적은 성공이고 영상 품질 지표는 그것을 직접 안 재며, VLM 점수는 스케일이 불안정. 4-> UniPi: GT 액션-영상 쌍+task별 학습. PhysWorld는 reward로 RL하므로 액션 라벨이 필요 없으나 비디오 생성기 품질/시뮬 재구성에 의존. 5-> 위치 오차에 대한 지수 감쇠 reward / 0.368. 6-> 쓸 만한 영상이 70개 vs 2개(100개 중), Cosmos는 가장 작은 모델이라 불공정(Veo3급은 16B~64B로 읽힘). 7-> 5절 표. 8-> 퀴즈 3은 VLA 이후, 기말은 마지막(15주차).

---

## 14. 이 덱의 시험 포인트 / 요약 (슬라이드·강의에 근거한 것만)

> 교수가 이 장에서 시험 출제를 언급한 발언은 녹취에 없다(11절). 아래는 **슬라이드가 요약/강조한 핵심**이며, 출제 예측이 아니다.

1. **질문의 형태**: "Video model == policy?" -> 조건은 "생성된 비디오에서 control action을 추출할 수 있다면" (p.6).
2. **MDP vs Unified Predictive Decision Process (p.7)**: 상태 인터페이스, reward, dynamics 3가지 비교. UniPi = video as state, no reward, any video planner.
3. **UniPi 4단계 순서와 이유**: 첫 프레임 조건(tiling, consistency) -> 계층적 계획(coarse-to-fine temporal super-res) -> inverse dynamics(small, per-task) -> action execution(H frames 실행 후 재계획).
4. **Inverse dynamics의 정의**와 필요한 데이터(**GT action-video pairs**), 이것이 UniPi의 한계 (p.22).
5. **평가**: task completion accuracy (성공/실패), Place vs Relation, Seen vs Novel; Table 1의 UniPi 수치 59.1 / 53.2 / 60.1 / 46.1, baseline은 대부분 20 미만 (표 기준).
6. **UniPi 장점 4가지**와 굵게 강조된 2가지: **combinatorial generalization, real-world transfer** (p.14). 사전학습 비디오 모델이 도움 (p.18).
7. **UniPi 결론**: video = action/observation의 universal interface, text = task description의 universal interface (p.19).
8. **VLM / VLA / image-to-video 출력 비교표** (p.21): Language response / Robot action / Future visual frames.
9. **PhysWorld 파이프라인 순서**: image+task -> video -> depth/4D point cloud -> textured mesh -> physical scene -> (VLM 질량, gravity alignment, collision optimization) -> RL -> zero-shot real deploy. RL의 environment=world model, reward=reconstruction (p.26).
10. **PhysWorld reward 두 항**: object tracking(식 8)과 grasp(식 9, ee-물체 거리 > $\tau$ 벌점).
11. **비디오 생성기별 usable 비율**: Veo3 70%, Tesseract 36%, CogVideoX1.5-5B 4%, Cosmos-2B 2% -> "Video generator should be better." (교수: Cosmos는 가장 작은 모델이라 불공정, Veo3급은 16B 또는 64B로 읽힘 (추정)).
12. **PhysWorld 결론 두 문장** (p.35): 비디오는 물체 움직임을 제안, 재구성 시뮬레이터는 물리 피드백 제공.
13. **두 방식의 핵심 차이**: UniPi는 액션을 inverse dynamics로 **직접 회귀**, PhysWorld는 reconstruction reward로 **RL** (교수 [1:08:25]).
14. **열린 문제(교수 의견)**: 텍스트 조건의 모호성, 비디오 예측과 실제 결과의 불일치는 "현재로선 괜찮지 않다", VLM 평가는 설정 명시 필요.
15. **일정 정보**: 퀴즈 2는 Week10 실시, 퀴즈 3은 VLA 이후(강의계획 p.2), 기말고사는 15주차 (11.1절). 퀴즈 2의 정확한 범위는 녹취에 없음.
16. 주의: 녹취 오인식이 심하므로(예: "관드리스"=inverse dynamics, "폴리스"=policy) 용어는 슬라이드 기준으로 기억.
