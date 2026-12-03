
## 8. 실험 설정 (슬라이드 p29-p30)

### 8.1 과제의 길이와 critical phase (p29)

![p29 Experiment details. 논문 Figure 3(네 과제의 프레임)과 그 아래 논문 본문 일부. 주황 형광펜: "30-120 s", "critical phase", "slows down or fails", "typically last 5-20 s (250-1000 control steps)"](figures/12_p29.png)

![p29 확대: 주황 형광펜이 칠해진 논문 본문 (30-120 s, critical phase, slows down or fails, 5-20 s)](figures/12_p29_crop_a.png)

**슬라이드가 말하는 것** (슬라이드 이미지): 위쪽은 p4의 그림(논문 Fig. 3)에 캡션이 붙은 모습이고, 아래는 논문 본문 캡처다. 형광펜이 칠해진 곳을 이어 읽으면 다음이다.

> Each task includes grasping, repositioning, and alignment, and spans **30-120 s** (at 50 Hz roughly **1500-6000 control steps**). For each task, we identify the **critical phase** - the insertion, fastening, or rotation segment - where precision requirements are the highest and where the base VLA most frequently **slows down or fails**. These phases **typically last 5-20 s (250-1000 control steps)**.

**풀어 읽기** (슬라이드 + 논문 VI-A):

1. 한 과제는 **파지, 재배치, 정렬**로 이어지고 전체가 **30~120초**, 50 Hz로 **1500~6000 제어 스텝**이다(30 x 50 = 1500, 120 x 50 = 6000).
2. 과제마다 **critical phase**가 있다. **삽입, 체결, 회전** 구간으로 **정밀도 요구가 가장 높고** 기본 VLA가 가장 자주 **느려지거나 실패하는** 곳이다.
3. 이 구간은 보통 **5~20초(250~1000 제어 스텝)** 다. 전체 대비 5/30 = 20/120 = **1/6**이다(일: 계산).

> 🎓 강의 메모: 교수는 한 번 하는 데 30~120초가 걸리고 50 Hz의 액션이라 "1500 나누기 50"이면 30초라는 계산을 했고, critical phase가 "맨 마지막 1 mm에 맞추려고 시간을 많이 쓰는 구간"이라고 짚었다. (이전 판 녹취에는 "6000 나누기 50이 40초"라는 말이 있었는데 v2 녹취는 그 앞에서 끊겨 있다. **6000 / 50 = 120초**이고 슬라이드와 논문도 30-120초다. 말실수든 전사 오류든 이 장은 120초로 쓴다.)

**평가의 두 가지 설정** (논문 VI-A):

| 설정 | 어떻게 시작하나 | 무엇을 재나 | 대상 과제 |
|---|---|---|---|
| **Critical-phase 평가** | 정밀 구간 **직전의 부분 완료 상태로 리셋**(조금씩 무작위한 초기 구성). 예: zip tie는 이미 타이의 두 끝을 쥔 채로 시작 | 그 구간의 성공률, 처리량. 각 agent를 **과제당 50 에피소드** 평가 | 네 과제 모두 |
| **Full-task 평가** | 로봇의 **홈 포지션**에서 시작. 앞 단계는 기본 정책이 수행하고 critical phase에 들어갈 때 RL 정책이 넘겨받음 | 전체 과제의 성공률과 처리량. 앞 단계가 만든 **더 다양한 상태 분포**에서도 RL 개선이 유효한지 | 어려운 두 과제(screw, zip tie) |

critical-phase 평가는 "RL이 고치려는 병목을 **분리**해서 보고", full-task는 "긴 과제의 **변동성**을 포함해서" 본다. 논문은 full-task가 "상당히 더 어렵다"고 쓴다. 앞 단계의 오차가 쌓여서 critical phase에 도달하는 상태가 매번 다르기 때문이다. full-task 학습은 **먼저 critical phase에서 약한 무작위화로 RL을 시작한 뒤 full-task 설정으로 옮겨 간다**(부록 B의 two-phase training strategy).

### 8.2 데이터 양과 학습 시간 (p30)

![p30 Experiment details 계속. 왼쪽 Stage1 아래 논문 문장 "We start from a pretrained VLA model pi_0.6. For each task, we collect 1-10 hours of teleoperated demonstrations." 오른쪽 Stage2 아래 "We run RL training for between 400 and 1000 episodes ... approximately 15 minutes to 5 hours of actual robot data."](figures/12_p30.png)

**슬라이드가 말하는 것** (슬라이드 이미지): p28의 Stage 1과 Stage 2 그림을 다시 놓고 **각 단계에 쓴 데이터 양**을 논문 문장으로 붙였다. 주황 형광펜이 칠해진 곳:

- Stage 1 아래: "We start from a pretrained VLA model pi_0.6. For each task, we collect **1-10 hours** of teleoperated demonstrations. We ..."
- Stage 2 아래: "... use throughout all of the experiments. We run RL training for between **400 and 1000 episodes** depending on the task difficulty. Excluding reset and various overhead, each of the experiments produces approximately **15 minutes to 5 hours of actual robot data**. We measure the performance in terms of the ..."

(Stage 2의 제목이 슬라이드에서 'Criting'으로 오타가 났다. "Critic"이다.)

**표로 정리** (슬라이드 + 논문 VI-B, 부록 B):

| 단계 | 사용한 것 | 양 | 학습되는 것 |
|---|---|---|---|
| 사전: 기본 VLA 준비 | 과제별 **원격조종 시연** | **1~10시간** | VLA 미세조정 + RL token 학습(2000~10000 gradient step) |
| 온라인 RL | 실제 로봇 롤아웃(+선택적 개입) | **400~1000 에피소드**, 리셋 등 제외 **15분~5시간**의 실제 로봇 데이터 | actor, critic만(VLA, RL token 동결) |

> 🎓 강의 메모: 교수는 "RL token의 encoder, decoder 부분은 1시간에서 10시간 정도의 demonstration을 사용했고, critic과 policy 부분은 400에서 1000 에피소드를 하는데 쉬운 건 400번, 어려운 건 1000번이며, 리셋 등의 부가 시간을 제외하고 15분에서 5시간이 걸렸다. **5시간 걸리면 진짜 어려운 거죠**"라고 말했다. 슬라이드의 문장은 "VLA 미세조정과 RL token 학습에 시연 1~10시간"이므로 교수의 말은 틀리지 않지만 범위는 더 넓다.

**해석할 때 주의** (일): "15분~5시간"은 **"실제 로봇 데이터" 시간**이다. 리셋, 사람의 개입 준비, 라벨링 대기, 장비 점검은 빠져 있다. 논문은 Ethernet ablation에 대해 "이 과제 critical phase의 데이터 **5분**" 시점에서 이미 우위이고 "전체 실험 시간은 약 **40분**"이라고 쓴다(Fig. 7 캡션). 즉 **실제 데이터 5분 = 벽시계 약 40분** 규모다. 기초 3의 "실제 로봇은 비싸다"를 같은 눈으로 읽어야 한다. 또 논문은 screw와 zip tie의 full-task 성능을 "**약 5시간의 데이터**를 모은 뒤" 보고한다고 적는다(부록 B).

### 8.3 지표와 비교 대상 (논문 VI-B)

**지표** (논문):

- **성공률(success rate)**: 사람 운영자의 이진 보상 신호로 판정한다.
- **처리량(throughput)**: **10분 동안 성공한 횟수**. 견고함(성공률)과 속도(사이클 시간)를 **함께** 반영한다. 슬라이드 p31의 "단위 시간당 성공횟수"가 이것이다.
- **에피소드 길이**: 한 번의 critical phase가 걸린 timestep 수. Fig. 9에서 쓴다.

**네 개의 baseline** (논문 VI-B, 부록 C. 공정 비교를 위해 **같은 양의 데이터**로 학습):

| 방법 | 핵심 | 이 논문 설정에서의 구현 (부록 C) |
|---|---|---|
| **HIL-SERL** | 작은 actor/critic을 경험과 **사람 개입**으로 학습. VLA 표현 없이 **ResNet** 인코더 | 원 구현대로 RLPD를 **20개 시연 에피소드**로 초기화하고 개입을 제공 |
| **Probe-Learn-Distill (PLD)** | 동결 VLA 위에 **한 스텝 잔차 정책**. 잔차에 배율을 곱해 VLA 한 스텝에 더해 실행 | critic을 Cal-QL로 **기본 정책 롤아웃 50개**에서 사전학습한 뒤 온라인 RL |
| **DSRL** | flow VLA의 **잠재 노이즈 공간**에서 RL 정책을 학습, VLA의 행동 생성기에 넣을 노이즈를 골라 조종 | (1, 32) 차원의 잠재 행동을 chunk 노이즈 입력에 맞게 50번 반복 |
| **DAgger** | 모방 학습. 학습 중 모은 **사람 개입 데이터**로 기본 VLA를 미세조정 | 시연과 같은 개입 데이터의 혼합으로 VLA 미세조정 |

**RLT의 ablation 네 가지** (논문 VI-B, 슬라이드 p33 왼쪽 글):

| 변형 | 바꾼 것 |
|---|---|
| **w/o RL token** | RL token을 **동결된 ImageNet 사전학습 ResNet-10** 인코더 출력으로 교체 |
| **w/o Chunk** | RL 정책이 chunk 대신 **한 스텝 행동(C = 1)** 을 냄. 50 Hz로 돌려야 하는데 VLA를 50 Hz로 호출하는 것이 불가능하므로 RL token도 **ResNet-10으로 교체**해야 함 |
| **w/o BC Regularizer** | 식 (5)에서 **beta = 0**. Q만으로 정책을 학습 |
| **w/o Pass-Through** | 식 (4)에서 actor 입력의 **ã를 제거**. 상태와 RL token만으로 행동 생성 |

주의: "w/o Chunk"는 RL token과 chunk 두 요소를 **동시에** 바꾸는 비교다(RL token을 못 쓰므로 ResNet-10으로 대체). 따라서 "chunk 하나만의 효과"를 깔끔하게 분리한 실험은 아니다(논문이 명시한 설계).

### 8.4 구현 세부 한눈에 (논문 VI-A, 부록 B-C)와 값이 비어 있는 곳

| 항목 | 값 |
|---|---|
| 기반 VLA | pi 0.6 |
| 제어 주파수 / 행동 차원 | 50 Hz / **14차원 per timestep**(RL actor의 chunk는 140차원). 행동은 delta 행동 공간(부록 C) |
| RL token 입력 영상 | 손목 카메라 2개 + 베이스 카메라 1개 |
| RL 정책 입력 | RL token + 고유수용 상태(screw: 관절 위치, 나머지: end-effector pose. 부록: 위치와 속도) |
| RL chunk C / VLA chunk H | 10 / 50 |
| actor, critic 구조 | 은닉 256의 **2층 MLP**(screw만 은닉 512의 3층). 처음부터 학습 |
| critic | **2개 Q 함수 앙상블**, 목표는 최솟값(TD3) |
| actor 출력 | 평균(MLP) + **작은 고정 표준편차**의 가우시안, 140차원 chunk |
| 참조 chunk 마스킹 | 학습 중 **50%**, 추론 시 항상 제공 |
| 갱신 비율 | critic 2회당 actor 1회, **UTD 5**, 롤아웃과 학습은 **비동기** |
| 저장 간격 | 2스텝 stride(초당 약 25 샘플) |
| 보상 | 사람 운영자가 완료 시 **희소 +1**(아니면 0) |
| RL token 학습 | 과제별 시연으로 **2000~10000 gradient step** |
| 시연량 | **1~10시간** |
| RL 에피소드 | **400~1000**(실제 로봇 데이터 **15분~5시간**) |
| 평가 | critical phase는 과제당 **50 에피소드**, full-task는 screw, zip tie만 |

**v3에서 남겼던 불확실성의 점검 결과.** 이번에 논문 v1/v2의 본문과 부록을 다시 훑어 아래 값을 찾았다. **논문에 없다**: VLA 마지막 층 토큰 수 N(= M), 고유수용 상태의 차원, **gamma, beta, sigma, N_warm**, g_phi와 d_phi의 층 수와 폭, UTD 5가 정확히 어떤 횟수를 세는지. 이 값들은 **끝까지 확인 불가**이며 이 장의 토이 계산은 항상 "가정"이라고 밝힌다. 한편 **풀린 것**도 있다. (1) 논문 판: v1과 v2의 텍스트가 같다. (2) 그래프의 수치: 벡터 그림에서 정확히 읽었다(9절). (3) Fig. 9의 timestep 단위: 아래 9.4절의 계산으로 50 Hz 제어 스텝일 가능성이 높다(추정).

**스스로 점검 (8절)**

1. Q. critical phase는 무엇이고 길이는? A. 삽입, 체결, 회전처럼 정밀도 요구가 가장 높고 기본 VLA가 가장 자주 느려지거나 실패하는 구간. 보통 5~20초(250~1000 제어 스텝), 전체 과제의 약 1/6.
2. Q. 6000 제어 스텝은 몇 초인가? A. 50 Hz이므로 120초.
3. Q. RL token(과 VLA 미세조정)과 actor/critic에는 각각 어떤 데이터가 쓰였나? A. 전자는 과제별 시연 1~10시간, 후자는 400~1000 에피소드의 온라인 롤아웃(실제 로봇 데이터 15분~5시간).
4. Q. 지표 throughput은? A. 10분당 성공 횟수. 속도와 성공률을 함께 반영.
5. Q. w/o Chunk 비교가 "chunk만의 효과"가 아닌 이유는? A. 50 Hz로 VLA를 호출할 수 없어 RL token도 ResNet-10으로 함께 바꿨기 때문이다.

## 9. 실험 결과 Q1-Q4 (슬라이드 p31-p34)

논문은 네 질문을 던진다(논문 VI절).

- Q1. RLT는 기본 VLA보다 조작 성능을 올리는가?
- Q2. 다른 RL 방법과 비교하면?
- Q3. RL token, chunk, 정규화, 참조 행동 통과가 각각 얼마나 기여하는가?
- Q4. RLT가 시연과 다른 더 나은 전략을 찾아내는가?

이 절의 모든 막대, 곡선, 히스토그램 값은 논문 PDF의 벡터 그림에서 **직접 계산한 값**이다(앞부분 설명). 논문 본문이 말로 확정한 수치와 모두 일치한다(예: screw 20% -> 65%, full-task +40%와 +60%).

### 9.1 Q1: 온라인 RL이 기본 VLA보다 나은가 (p31)

![p31 Experimental results Q1. 위: Throughput(Successes/10 Mins) 막대그래프(왼쪽 점선 상자 Full-Task, 오른쪽 critical phase 네 과제; 초록 Base Policy 대 노랑 RLT). 아래: Success Rate. 한글 주석 "단위 시간당 성공횟수", "성공률"](figures/12_p31.png)

![p31 확대 (위): Fig. 4 처리량. Full-Task 두 패널과 critical phase 네 패널](figures/12_p31_crop_a.png)

![p31 확대 (아래): Fig. 5 성공률](figures/12_p31_crop_b.png)

**그림 읽기** (슬라이드 이미지): 위가 논문 Fig. 4(처리량), 아래가 Fig. 5(성공률)이고, 각 줄에 6개 패널이 있다. **왼쪽 점선 상자 "Full-Task"** 안에 Screwdriver와 Zip Tie 두 패널, 오른쪽에 **critical phase** 네 패널(Screwdriver, Zip Tie, Ethernet, Charger)이 있다. **초록 = Base Policy, 노랑 = RLT(Ours)**. 막대 위의 검은 선은 오차선이다. 슬라이드의 한글 주석은 위 그림이 "**단위 시간당 성공횟수**"(처리량), 아래가 "**성공률**"이라고 알려 준다. Fig. 4 캡션의 "**speed and consistency**"에 빨간 상자가 쳐 있다(교수가 짚은 부분).

![논문 Fig. 4(논문 그림): 처리량. 출처: Xu 등, RL Token, Fig. 4](figures/12_paper_rlt_fig4.png)

![논문 Fig. 5(논문 그림): 성공률. 출처: Xu 등, RL Token, Fig. 5](figures/12_paper_rlt_fig5.png)

두 그림은 슬라이드의 원본(논문 PDF)이다. 캡션은 다음이다. **Fig. 4**: "RLT increases throughput significantly over the base VLA policy, improving both the speed and consistency of the critical phase of each task. The improvement is especially pronounced for the harder tasks where the VLA policy is prone to making mistakes." **Fig. 5**: "RLT can boost success rates across multiple tasks. Where the VLA is already competent (e.g., the Ethernet task) it maintains success rate and increases throughput. For tasks that are challenging for the base VLA policy (screwdriver and zip tie) RLT leads to a significant improvement in success."

![PDF 벡터에서 읽은 정확한 값. 왼쪽: 처리량(로그 눈금) 기본 대 RLT와 배율, 오른쪽: 성공률](figures/12_diag_results_exact.png)

**(일: 직접 그린 도식, 값은 논문 PDF에서 추출)** 위 그림은 추출한 값을 다시 그린 것이다. 표로도 적는다.

**처리량 (10분당 성공 횟수, Fig. 4)**

| 패널 | Base | RLT | 배율 | Base 오차선 | RLT 오차선 |
|---|---|---|---|---|---|
| Full-task Screwdriver | 1.7 | 14.0 | x8.2 | 0.5-5.4 | 9.1-19.2 |
| Full-task Zip Tie | 2.8 | 13.0 | x4.6 | 1.5-4.7 | 10.5-15.5 |
| Critical Screwdriver | 6.7 | 39.0 | x5.8 | 3.2-12.5 | 29.3-48.7 |
| Critical Zip Tie | 16.9 | 120.0 | x7.1 | 9.3-24.7 | 106.4-133.6 |
| Critical Ethernet | 147.0 | 400.0 | x2.7 | 134.3-159.7 | 371.5-428.5 |
| Critical Charger | 136.0 | 600.0 | x4.4 | 113.8-158.2 | 557.2-642.8 |

**성공률 (%, Fig. 5)**

| 패널 | Base | RLT | Base 오차선 | RLT 오차선 |
|---|---|---|---|---|
| Full-task Screwdriver | 6.6 | 46.7 | 1.8-21.3 | 30.2-63.9 |
| Full-task Zip Tie | 26.6 | 86.7 | 14.1-44.4 | 70.3-94.7 |
| Critical Screwdriver | 20.0 | 65.0 | 9.5-37.3 | 48.8-80.8 |
| Critical Zip Tie | 35.0 | 100 | 19.2-51.2 | 88.7-100 |
| Critical Ethernet | 98.0 | 100 | 89.5-99.7 | 92.9-100 |
| Critical Charger | 80.0 | 100 | 67.0-88.8 | 92.9-100 |

**오차선에 대해** (일): 논문 본문은 오차선이 무엇인지 정의하지 않았다(확인 불가). 다만 critical phase의 Ethernet(98%, 100%)과 Charger(80%)의 오차선은 **n = 50의 Wilson 95% 신뢰구간**(49/50 -> 89.5-99.7, 50/50 -> 92.9-100, 40/50 -> 67.0-88.8)과 정확히 일치한다. 이는 critical phase 평가가 과제당 50 에피소드라는 본문과 맞는다. 그러나 Screwdriver(20%, 65%) 같은 다른 막대는 n = 50 Wilson 구간과 맞지 않아 오차선이 모두 같은 방식인지는 알 수 없다. 또 full-task 성공률(6.6, 26.6, 46.7, 86.7%)은 모두 **1/15의 배수**라서(1/15, 4/15, 7/15, 13/15) 약 15번의 시도로 평가했을 가능성이 있다(추정. 논문은 full-task의 시행 수를 말하지 않았다).

**논문 본문이 말로 확정한 것** (논문 VI-C Q1): critical phase 평가에서 RLT는 **네 과제 모두**를 개선했다. 기본 정책이 이미 믿을 만한 **Charger, Ethernet에서도 critical phase가 약 3배 빠르다**. 성공률 향상은 더 어려운 **zip tie와 screwdriver에서 크다**. 서론의 대표 수치는 **screw 삽입 20% -> 65%**이고 위 표와 일치한다. full-task에서는 앞 단계의 오차 누적으로 성공률이 낮지만 RLT가 성공률을 **screwdriver에서 40%, zip tie에서 60%** 개선한다(표: +40.1과 +60.1 퍼센트포인트). 초록은 "가장 어려운 구간의 **속도를 최대 3배**"라고 쓴다.

> 🎓 강의 메모: 교수는 수업 초반에 본 **전후 비교 영상**을 다시 언급했다(영상은 슬라이드에 없다). 스크류 드라이버 과제에서 RL 전에는 늘어지고 성공을 한 건지 잘 안 보이고 끝에서 우물쭈물하는데, RL 후에는 훨씬 빨라서 "3초 만에 끝나버렸다"고 했다. 그래프는 "VLA를 가져다 RL을 더 큰 방식으로 학습했더니 성능이 이만큼씩 오르고, **단위 시간당 성공이므로 속도와 성공을 둘 다 늘려야** 이만큼 향상된다"고 읽었다. ("3초"는 영상에서 본 수치이고 슬라이드와 논문 본문에는 없다.)

**처리량은 왜 속도보다 크게 오르나: 분해** (일). 처리량은 대략 (성공률) x (10분 안에 시도할 수 있는 횟수)에 비례한다(시도당 시간이 일정하다는 단순 가정). 그러므로

> 처리량 배율 = 성공률 배율 x 속도 배율

이다. 위 표로 속도 배율을 나누어 보자(성공률 배율은 표의 RLT/Base).

| 패널 | 처리량 배율 | 성공률 배율 | 속도 배율(= 처리량/성공률) |
|---|---|---|---|
| Critical Screwdriver | 5.8 | 3.25 | 약 1.8 |
| Critical Zip Tie | 7.1 | 2.86 | 약 2.5 |
| Critical Ethernet | 2.7 | 1.02 | 약 2.7 |
| Critical Charger | 4.4 | 1.25 | 약 3.5 |
| Full-task Screwdriver | 8.2 | 7.1 | 약 1.2 |
| Full-task Zip Tie | 4.6 | 3.3 | 약 1.4 |

속도 배율이 **약 3배 안팎**(Ethernet 2.7, Charger 3.5)이라는 것이 논문의 "약 3배", "최대 3배"와 맞는다. 즉 **초록의 "속도"는 처리량이 아니라 처리량에서 성공률 효과를 뺀 값에 가깝다**. 정밀 구간의 쉬운 두 과제는 거의 속도의 향상이고, 어려운 두 과제는 **성공률 향상이 처리량 향상의 큰 몫**이며, **full-task에서는 대부분이 성공률 향상**이다(앞 단계 오차 때문에 이미 어려운 상태가 많아서). (일: 해석. 처리량의 정확한 정의, 예컨대 리셋 시간을 포함하는지는 논문에 없다.)

![처리량의 역수(= 성공 1회당 평균 시간, 600초/처리량)와 처리량 = 성공률 x 시도 횟수 분해](figures/12_diag_throughput_decomp.png)

**(일: 직접 계산)** 왼쪽은 600초를 처리량으로 나눈 값, 즉 **성공 한 번에 걸린 평균 시간**이다. Ethernet은 기본 정책이 4.1초에 한 번 성공하던 것을 RLT가 1.5초로, Charger는 4.4초를 1.0초로, Critical Screwdriver는 90초를 15초로, Zip Tie는 36초를 5.0초로 줄인다. (이 환산은 처리량이 critical phase의 시간으로만 계산되었다는 가정에서 나온다. 9.4절에서 이 가정의 근거를 본다.) 오른쪽은 Charger로 본 분해다.

### 9.2 Q2: 다른 방법과 비교 (p32)

![p32 Experimental results Q2. Fig. 6 Comparison to other RL algorithms: Insert Ethernet. 왼쪽 Success Rate(DAgger, HIL-SERL, PLD, DSRL, RLT)와 오른쪽 Throughput. 초록 점선 Base Policy](figures/12_p32.png)

![p32 확대: Insert Ethernet에서 DAgger, HIL-SERL, PLD, DSRL, RLT의 성공률(왼쪽)과 처리량(오른쪽)](figures/12_p32_crop_a.png)

**그림 읽기** (슬라이드 이미지): **Insert Ethernet 과제 하나**에서 다섯 방법을 비교한다. 왼쪽이 성공률, 오른쪽이 처리량이고 초록 점선이 Base Policy다.

![논문 Fig. 6(논문 그림): Comparison to other RL algorithms. 출처: Xu 등, RL Token, Fig. 6](figures/12_paper_rlt_fig6.png)

![추출한 값으로 다시 그린 Fig. 6: 성공률과 처리량](figures/12_diag_baselines_exact.png)

**(값은 논문 PDF에서 추출, 그림은 일)**

| 방법 | 성공률 (%) | 처리량 (10분당) | 해석 |
|---|---|---|---|
| (기준) Base Policy | 98.1 | 147.2 | 점선 |
| DAgger | 100 | 179.9 | 성공은 유지, 속도 향상 작음 |
| HIL-SERL | 0 | 0 | **학습 실패** |
| PLD | 40.0 | 44.6 | 기본보다 **악화** |
| DSRL | 98.0 | 210.2 | 성공 높음, 처리량 개선 작음 |
| **RLT** | 100 | **400.3** | 성공 유지 + 처리량 약 2.7배 |

캡션(논문): "Methods that consider only single actions, rather than action chunks, (HIL-SERL, PLD) perform poorly. DSRL leads to high success but significantly lags behind in throughput."

**논문의 해석** (논문 VI-C Q2):

- **HIL-SERL과 PLD**: 둘 다 **한 스텝 온라인 RL**이다. 이 과제는 **수백 스텝**이고 보상이 **희소**하다. chunk 없이는 지평이 매우 길어 **value 함수 갱신이 희소한 보상을 전파하지 못한다**(4.5절의 연쇄 길이). 부록 C는 HIL-SERL이 이 설정에서 성공하지 못한 이유를 **제어 주파수가 원래 시스템(10 Hz)보다 높고(50 Hz) 탐색 공간을 줄일 행동 공간 bounding box가 없기 때문**이라고 적는다.
- **DAgger**: 모방 학습이라 **사람 시연과 개입의 속도에 묶인다**. 성공은 높지만 속도는 크게 못 올린다.
- **DSRL**: 정책이 기본 VLA에 **강하게 묶이도록** 제한하므로 학습이 안정적이지만 **개선 잠재력이 상대적으로 작다**.
- **RLT**: 기본 정책의 높은 성공률을 유지하면서 **완료까지의 평균 스텝 수를 기본 정책의 절반**으로 줄였다("reducing mean steps to completion by 2x over the base policy").

> 🎓 강의 메모: 교수는 baseline의 이름은 말하지 않고 "자기네 방법 말고 다른 애들도 비슷하게 잘해서 success rate는 하기는 다 하는데, **얼마나 빨리 정확히 한 번에 잘하냐**고 하면 10분 동안 몇 번 성공했냐에서 자기네가 훨씬 잘했다"고 요약했다.

![비교 방법들의 설계 비교표: 갱신하는 것, 입력/행동 단위, VLA 사용 방식, Ethernet 결과](figures/12_diag_design_compare.png)

**(일: 직접 그린 표)** 위 표는 방법들의 **무엇이 다른가**를 한눈에 정리한 것이다. 같은 "VLA를 얼리고 작은 모듈로 고친다" 계열 안에서 DSRL은 안정적이지만 개선폭이 작고, PLD는 한 스텝 단위라 실패한다. RLT는 chunk 단위와 참조 입력으로 이 둘의 약점을 모두 피했다. 이 표가 6-7절의 세 가지 차이(RL token, chunk, 참조 정규화)가 **실험에서 왜 중요한가**의 요약이다.

**수치 해석의 두 가지 주의** (일). (1) "평균 스텝 2배"와 처리량 2.7배는 지표가 다르다. 9.4절에서 Fig. 9의 히스토그램으로 계산하면 평균 에피소드 길이의 비는 대략 2.8배라서 본문의 "2배"는 대략적인 표현으로 보인다(정확한 정의는 확인 불가). (2) 이 비교는 **Ethernet 한 과제**(기본 정책이 이미 98%로 쉬운 과제)에서만 보였다. 쉬운 과제에서는 성공률이 포화돼 방법 간 차이가 **속도**에서만 드러난다. 어려운 과제(screw, zip tie)에서 baseline이 어떠했는지는 슬라이드와 논문 본문에 없다(확인 불가).

### 9.3 Q3: 각 구성 요소의 기여 (p33)

![p33 Experimental results Q3. 왼쪽: ablation 4개 정의. 오른쪽 위: Fig. 8 Success rate evaluation during training for the Ethernet task. 오른쪽 아래: Fig. 7 Throughput at different points in training for Ethernet task. 가로축 Minutes of Data 0, 5, 10, 15](figures/12_p33.png)

![p33 확대: Fig. 8 성공률 곡선(RLT, Base, w/o Pass-Through, w/o RL Token, w/o Chunk, w/o BC Regularizer)](figures/12_p33_crop_a.png)

![p33 확대: Fig. 7 처리량 곡선](figures/12_p33_crop_b.png)

![p33 확대: ablation 네 가지의 정의(w/o RL token, w/o Chunk, w/o BC Regularizer, w/o Pass-Through)](figures/12_p33_crop_c.png)

**그림 읽기** (슬라이드 이미지): 왼쪽 글은 8.3절의 ablation 정의다. 오른쪽 위 Fig. 8은 Ethernet 과제의 **학습 중 성공률**, 오른쪽 아래 Fig. 7은 같은 가로축에서의 **처리량**이다. 가로축은 **"Minutes of Data"**(0, 5, 10, 15분). 선은 노랑 RLT, 초록 점선 Base Policy, 빨강 w/o Pass-Through, 보라 w/o RL Token, 파랑 w/o Chunk, 회색 w/o BC Regularizer다.

![논문 Fig. 7(논문 그림): Throughput at different points in training for Ethernet task](figures/12_paper_rlt_fig7.png)

![논문 Fig. 8(논문 그림): Success rate evaluation during training for the Ethernet task](figures/12_paper_rlt_fig8.png)

![추출한 값으로 다시 그린 ablation 곡선: 처리량(왼쪽)과 성공률(오른쪽)](figures/12_diag_ablation_exact.png)

**(값은 논문 PDF에서 추출, 그림은 일)** Ethernet critical phase, 데이터 분 단위.

*처리량 (10분당, Fig. 7). Base 점선 = 146.9*

| 데이터(분) | RLT | w/o Pass-Through | w/o RL Token | w/o Chunk | w/o BC Regularizer |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 263.4 | 55.2 | 73.9 | 97.6 | 0 |
| 10 | 350.6 | 168.7 | 139.5 | 105.9 | 0 |
| 15 | 399.8 | 394.7 | 156.4 | 128.1 | 0 |

*성공률 (%, Fig. 8). Base 점선 = 98.2%*

| 데이터(분) | RLT | w/o Pass-Through | w/o RL Token | w/o Chunk | w/o BC Regularizer |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 94.4 | 56.7 | 60.2 | 86.2 | 0 |
| 10 | 96.8 | 86.2 | 86.2 | 88.2 | 0 |
| 15 | 100 | 100 | 100 | 92.2 | 0 |

(그림에서 w/o RL Token과 w/o Pass-Through가 10분 이후 겹쳐 보이는 이유다. 0분의 값은 학습 시작 지점으로 성공 0으로 그려졌다.)

**논문의 해석** (논문 VI-C Q3): "네 설계 선택(RL token, action chunk, BC 정규화, 참조 행동 통과) **모두 의미 있게 기여**한다."

1. **RL token을 ResNet-10으로 바꾸면 처리량이 50% 감소**한다. "off-the-shelf 인코더가 주지 못하는 **조작에 관련한 구조**를 우리 토큰이 인코딩한다는 것을 확인한다." (그래프 값으로 계산하면 같은 데이터 양에서 RLT 대비 5분 -72%, 10분 -60%, 15분 -61%라서 본문의 "50%"와는 크기가 다르다. 본문의 50%가 어느 시점이나 평균에 해당하는지는 확인 불가다. 방향은 일치한다.)
2. **chunk(C = 10)를 한 스텝으로 바꾸면** 과제의 유효 지평이 크게 늘어 value 함수의 신용 할당이 길어지고 RL token도 쓸 수 없게 된다. 실제로 "한 스텝 변형은 **기본 정책 성능에도 안정적으로 못 미친다**". 그래프에서도 15분에 128로 기본(147)보다 낮다.
3. **BC 정규화를 제거(beta = 0)하면 가장 큰 단일 하락**이다. 그래프에서 **모든 시점에서 성공률과 처리량이 0**이다. 이유는 actor가 **Q 함수의 gradient만으로 전체 행동 공간을 탐색**해야 하기 때문이다(7.3.4절의 토이).
4. **참조 행동 통과를 제거**하면 학습이 느려지고 **초기 탐색 이탈**과 가끔 **퇴행적 행동**이 생긴다. 이 변형은 쉬운 과제인 Ethernet에서는 **끝내 RLT에 도달**하지만(15분에 394.7 대 399.8) **훈련 중 실패가 훨씬 많다**. 5분 시점의 성공률 56.7%가 이를 보인다.
5. 캡션: "RLT outperforms the alternative policy after consuming **only 5 minutes of data** on the critical part of the task (total experiment time ~40 mins)."

> 🎓 강의 메모: 교수는 "패스루는 제가 설명 안 드렸는데"라고 하면서, **RL token을 쓰냐 마냐, chunk를 묶냐 안 묶냐, behavior cloning(BC) regularizer를 쓰냐 안 쓰냐를 비교했는데 다 있어야 잘 된다**고 요약했다. (pass-through는 ã를 actor 입력으로 넣는 것이다, 7.3.5절.)

**이 결과가 설계 선택에 대해 말해 주는 것** (일).

| 설계 선택 | 제거하면(15분 시점 처리량, RLT 399.8 대비) | 읽을 수 있는 것 |
|---|---|---|
| RL token -> ResNet-10 | 156.4 (-61%) | **어느 상태 표현을 쓰느냐**가 같은 알고리즘의 처리량을 크게 가른다. 단 ResNet은 VLA 지식이 없는 일반 인코더라 RL token의 이득이 "압축"보다 "VLA의 지식"에서 오는 것일 수 있다(분리 실험은 없다) |
| chunk -> 한 스텝 | 128.1 (-68%, 기본보다 낮음) | **지평 단축**이 필요. 단 RL token도 함께 바뀐 비교 |
| BC 정규화 제거 | 0 (학습 붕괴) | **참조에 묶는 것이 가장 결정적**. 안전 장치이자 sample-efficiency의 원천 |
| 참조 입력 제거 | 394.7 (-1%), 단 5분 시점은 -79% | 최종은 같지만 **초반의 속도와 안정성**을 준다. 정규화(손실)와 입력(pass-through)은 서로 다른 장치 |

그래프가 보여 주는 학습 속도: 5분 시점에 RLT는 성공률 94%, 처리량 263으로 이미 기본 정책(147)을 **넘어섰다**. 반면 w/o Pass-Through는 5분에 처리량 55로 기본 이하에서 시작해 15분에야 따라온다. 이것이 sample-efficiency의 직접 증거다(한 과제의 단일 곡선이므로 통계적 일반성은 확인 불가).

### 9.4 Q4: RLT가 시연보다 나은 전략을 찾는가 (p34)

![p34 Experimental results Q4. Does RLT lead to more effective emergent strategies? Fig. 9 Speed on the Ethernet task: 에피소드 길이(timesteps) 히스토그램, RLT (Ours) median=66(노랑), Teleop median=146(초록), Base Policy median=228(빨강). 빨간 화살표와 "Dataset 보다 수행속도 증가"](figures/12_p34.png)

![p34 확대: Fig. 9 히스토그램](figures/12_p34_crop_a.png)

**그림 읽기** (슬라이드 이미지): 세 분포의 **히스토그램**이다. 가로축은 **Episode Length (timesteps)**(0~400), 세로축은 **Percentage (%)**(0~30)다. 세 색: **노랑 RLT (median = 66)**, **초록 Teleop (median = 146)**, **빨강 Base Policy (median = 228)**. 슬라이드의 빨간 화살표는 초록(시연)에서 노랑(RLT) 쪽으로 왼쪽을 향하며 **"Dataset 보다 수행속도 증가"**라고 적혀 있다. 학습된 정책이 시연 데이터셋의 속도보다도 빠르다는 뜻이다.

![논문 Fig. 9(논문 그림): Speed on the Ethernet task. 출처: Xu 등, RL Token, Fig. 9](figures/12_paper_rlt_fig9.png)

![PDF 벡터에서 막대 높이를 읽어 다시 그린 Fig. 9: 세 분포와 중앙값](figures/12_diag_hist_exact.png)

캡션 (논문): "Speed on the Ethernet task. RLT significantly improves the speed of the Ethernet task. The final policy is **faster even than the demonstrations produced by expert teleoperators**, and significantly faster than the base VLA model. **Half of the RL episodes** during the critical insertion phase (yellow) are **faster than all of the teleoperated demonstrations** (green)."

**(값은 논문 PDF의 히스토그램 막대에서 추출)** 중앙값은 RLT **66**, Teleop **146**, Base **228**이다(막대 폭 약 8.1 스텝). 막대 값으로 더 읽을 수 있는 것은 다음이다.

- **RLT의 봉우리**는 57~65 스텝 구간에 28.9%이고, 49~57 구간에 18.2%다. 49 스텝 이전의 에피소드는 없다.
- 시연(Teleop)의 **가장 짧은 막대**는 약 65 스텝에서 시작한다. RLT 에피소드의 약 **47%가 65 스텝 안에 끝난다**. 이것이 캡션의 "RL 에피소드의 절반이 모든 시연보다 빠르다"를 막대로 확인해 준다.
- 평균(막대 중심의 가중 평균): RLT 약 **78**, Teleop 약 **150**, Base 약 **220**(Base는 400 스텝 뒤 꼬리가 그림에서 잘려 있어 실제 평균은 이보다 크다).
- 비는 중앙값 기준 base/RLT = 228/66 = **약 3.5배**, teleop/RLT = 146/66 = 약 2.2배, base/teleop = 228/146 = 약 1.6배다. **기본 VLA는 사람보다도 느리고(1.6배), RLT는 사람보다 약 2.2배 빠르다.**

**"timestep"의 단위는 무엇인가 (v3의 미해결 사항에 대한 계산)** (추정). 논문은 단위를 말하지 않는다. 만약 50 Hz 제어 스텝이라면 RLT의 평균 78스텝은 1.55초다. 그런데 9.1절의 RLT 처리량 400(10분당)은 **성공 한 번에 평균 600/400 = 1.50초**다. 두 값이 맞아떨어진다. Base도 비슷하다. 평균 약 220 스텝은 4.4초이고 처리량 147은 4.1초/성공이다(성공률 98%). 이 일치는 (a) **Fig. 9의 timestep이 50 Hz 제어 스텝**일 가능성과 (b) **처리량이 critical phase의 시간만으로 계산**되었을 가능성(리셋 시간 제외)을 함께 뒷받침한다. 그래서 이 장은 Fig. 9를 "RLT 약 1.3초, 시연 약 2.9초, 기본 약 4.6초(중앙값)"로 읽는다. 다만 확정은 아니다. 이 읽기에서 Ethernet과 Charger의 critical phase(성공 1회에 1~1.5초)는 논문이 말한 "보통 5~20초"의 범위보다 짧다. 그 범위는 어려운 과제(Screwdriver 90초 -> 15초/성공, Zip Tie 36초 -> 5초/성공)를 포함한 전형값으로 읽는 것이 자연스럽다(추정).

**논문이 말하는 질적 변화** (논문 VI-C Q4): "총괄 지표를 넘어서 online RL의 효과는 **과제를 수행하는 방식의 질적 변화**다."

- 기본 VLA는 접촉 근처에서 **probing**을 자주 보인다. 목표에 **접근 -> 조금 후퇴 -> 다시 조정 -> 재시도**를 반복하며 몇 번 시도 끝에 성공하기도 한다(슬라이드 p5의 "pauses or retries").
- RLT는 **포트에 접근해 한 번에 부드러운 동작으로 커넥터를 꽂는다.**
- 첫 시도에 실패해도 RLT는 **압력을 가하고 커넥터를 살짝 흔들어(wiggle)** 부품의 **순응성(compliance)** 을 이용해 더 빨리 삽입한다.
- 이 행동은 **시연 데이터에 없고 온라인 탐색에서만 나왔다**. 논문은 "방법이 사람의 전략을 흉내 내는 것을 넘을 수 있음을 보인다"고 한다.

> 🎓 강의 메모: 교수는 이 그래프를 "효과적인 전략을 잘 알아내면 에피소드 length가 짧아진 것으로 보면 된다"고 한 줄로 지나갔다. probing이나 wiggle 같은 질적 설명은 강의에 없고 논문에서 가져온 내용이다.

**왜 이 결과가 RL의 요점을 보여 주는가** (일): 모방 학습(DAgger)은 "사람처럼"이 목표라서 사람의 속도가 상한이다. RL은 목표가 **"성공까지 빠르게 도달"**이라서 사람이 하지 않은 행동도 점수가 높으면 택한다(기초 1의 (d): 빠른 성공이 높은 점수). 이 논문의 기여는 RL의 이 본질적 장점을 **몇 분의 데이터로** 끌어낸 것이다.

### 9.5 결과 종합과 읽을 때의 주의

| 질문 | 답 | 근거 |
|---|---|---|
| Q1 | 네 과제 모두 개선. critical phase 처리량 x2.7~x7.1, 속도는 약 2~3.5배, 어려운 과제의 성공률 상승(screw 20% -> 65%, zip tie 35% -> 100%). full-task에서도 screw +40%p, zip tie +60%p | p31 |
| Q2 | Ethernet에서 DAgger와 DSRL은 성공은 비슷하나 속도 개선이 작고(180, 210 대 400), 한 스텝 방법(HIL-SERL 0%, PLD 40%)은 실패 | p32 |
| Q3 | 네 구성 요소 모두 기여. BC 정규화를 빼면 0으로 무너지고, RL token을 ResNet으로 바꾸면 처리량 -61%, chunk를 풀면 기본 이하, pass-through는 초반 속도와 안정성 | p33 |
| Q4 | 사람 시연보다 빠르고(중앙값 66 대 146) 시연에 없던 전략(압력, 흔들기)이 나타남 | p34, 논문 |

**주의할 점** (일, 평가 해설):

1. **Q2, Q3, Q4의 그래프는 모두 Ethernet 한 과제**(기본 정책이 이미 약 98%인 비교적 쉬운 과제)다. 일반성은 이 과제 한 개의 증거에 기대고 있다(확인 불가).
2. **critical phase가 중심 평가**다. 사람이 구간 진입과 핸드오버를 정하는 설정이므로 "전체 과제를 로봇이 알아서 완결"하는 증거는 full-task의 두 과제에서만 일부 있다.
3. **사람이 보상 라벨, 개입, 핸드오버, 리셋을 한다.** 논문 스스로 한계로 적는다. 15분~5시간은 이 사람 노동을 제외한 시간이다.
4. **평가 에피소드 수가 작다.** critical phase는 50개, full-task는 약 15개로 추정된다. 50/50 성공의 95% Wilson 하한이 92.9%라는 점에서 "100%"는 "93% 이상" 정도로 읽어야 한다.
5. **단일 VLA(pi 0.6)와 단일 연구실**의 결과다. 다른 VLA나 로봇에서도 RL token이 작동하는지는 이 논문에서 확인되지 않는다(확인 불가).

**스스로 점검 (9절)**

1. Q. 처리량이 성공률보다 왜 더 크게 오르나? A. 처리량이 성공률과 시도 횟수(속도)의 곱에 비례하기 때문이다. Ethernet은 성공률이 이미 높아 향상이 거의 속도에서 온다.
2. Q. HIL-SERL과 PLD가 실패한 이유는? A. 한 스텝 방법이라 수백 스텝의 희소 보상 과제에서 value 전파가 안 된다. HIL-SERL은 50 Hz와 행동 공간 제약 부재도 지적됨.
3. Q. ablation 중 가장 큰 하락은? A. BC 정규화 제거(beta = 0). 모든 시점에서 0.
4. Q. p34가 "Dataset보다 수행속도 증가"라고 한 근거는? A. Ethernet critical phase에서 RLT의 에피소드 길이 중앙값 66이 시연의 146, 기본 VLA의 228보다 짧다. RLT 에피소드의 약 절반이 모든 시연 막대보다 짧다.
5. Q. 교수가 말한 "RL 하고 나니 3초 만에 끝났다"는 어디에 있나? A. 수업 중 영상. 슬라이드와 논문 본문에는 없다.
6. Q. 논문의 "속도 최대 3배"와 그래프의 "처리량 최대 x7"의 관계는? A. 처리량은 성공률 향상과 속도 향상의 곱이다. 속도만 따로 계산하면 약 1.2~3.5배다.
