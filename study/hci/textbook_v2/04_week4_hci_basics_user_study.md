# 04. Week 4 — HCI 기초와 User Study (HCI Crash Course) [v2]

> 출처: `Week4/Lecture 4.pdf`(98장). **Week 4 전사본은 없다.** 슬라이드 전용 노트이며, 교수의 구두 강조점은 알 수 없어 슬라이드에 적힌 문구(Note, 강조 표기)로 대신했다.
> 태그: **태그 없음 = 슬라이드**, **(일) = 일반 지식 또는 입문자용 내 해설**. "쉬운 정의/왜 필요한가/작동 순서/예시/헷갈리는 점" 블록은 별표시가 없어도 대체로 (일)이다. 강의 사실에는 슬라이드 번호를 붙였다.
> v2 변경: 머리말의 "시험 서술형 출제 가능성이 가장 높은 장"은 근거가 없어 삭제(L8). M4(정량-거시/정성-미시 대응), L7(Study Probe와 Wizard-of-Oz 예시 구분), 슬라이드 12/14/70 항목, 그림 해설을 추가했다.
> 이 장은 이 수업의 **프로젝트(사용자 평가)**에 직접 쓰인다. 시험은 없다.

---

## 0. 이 장의 지도

| 절 | 주제 | 슬라이드 |
|---|---|---|
| 1 | 복습(Week 3 개념) 과 공지 | 2-15 |
| 2 | HCI란 무엇인가, 왜 학제적인가 | 16-31 |
| 3 | User Study: 왜, 언제 | 32-45 |
| 4 | 평가(Evaluation): Technical vs User Study | 46-62 |
| 5 | User Study 프로세스 6단계 | 63-89 |
| 6 | 정리와 수업 프로젝트에서의 적용 | 90-97 |

---

## 1. 복습과 공지 (슬라이드 2-15)

### 1.1 복습 (슬라이드 2-7)
Input-Model-Output-Target, Application-level task / AI task, Domain metric / AI metric, I/O modality, 모델 클래스, gradient descent, 모델 3종류를 "Recall"로 정리.
- 왜 중요한가: 슬라이드 47에서 AI 시스템 평가가 "Technical Evaluation ~ AI Metric" vs "User Study ~ Domain Metric"로 Week 3의 이분법에 그대로 대응한다.

### 1.2 공지 (슬라이드 8-12)
- HW1: 샘플 확인 결과 문제 없음, 제출했으면 감점 없음.
- **Assignment 2**: CITI 교육 수료증 제출(다음 수업 전까지). CITI는 인간 대상 연구의 제도적 절차와 윤리/규정을 가르치는 과정으로 많은 기관이 요구한다. 슬라이드 70: "Assignment 2 should clarify much about how IRB works".
- 11월 3일 휴강(W1에서 예고된 휴강 후보).
- **슬라이드 12 (부정 출석 경고)**: 실제 인원과 출석 표시가 불일치하고 다른 사람을 대신 보내는 정황이 있다. "I am reasonable about your reasons for missing class + I am not afraid to fail students in this class." (W1 슬라이드 68과 연결)
- 슬라이드 14 Agenda: 오늘의 목표는 HCI가 무엇인지 기본 이해, 특히 'user study'에 초점. 오늘의 비목표: 여러분을 HCI 전문가로 만드는 것("NOT a Goal"). 슬라이드 15: What is HCI? / User Study: What and Why / User Study Process.

---

## 2. HCI란 무엇인가 (슬라이드 16-31)

### 2.1 쉬운 정의
**HCI**: "the process through which people operate and engage with computer systems"(Wikipedia, Rapp 2023 인용; 슬라이드 18, 31). 사람이 컴퓨터를 조작하고 참여하는 과정을 연구하고 설계하는 분야. 매우 학제적이다.

### 2.2 왜 학제적인가 (ACM 인용, 슬라이드 21-24)
사람과 기계의 소통을 다루므로 **기계 쪽과 사람 쪽 양쪽 지식**이 필요하다.

| | 기계 쪽 (system-building/design) | 사람 쪽 (human-understanding) |
|---|---|---|
| 지식 | computer graphics, operating systems, programming languages, development environments | communication theory, 그래픽/산업 디자인, linguistics, social sciences, cognitive/social psychology, human factors(컴퓨터 사용자 만족 등) |
| 예 | GUI, 컴퓨터 마우스(CS, 기계공학, 전기공학, 산업디자인 등) | Gestalt principles |
| 연구자 유형 | system-building/design 연구 | human-understanding 연구 |

### 2.3 핵심 주장 (슬라이드 25-26)
**"System-building/design needs to be based on human-understanding!"** 여러 출처의 연구가 합쳐져 설득력 있는 시스템이 된다. 예시로 Mackinlay(1986)의 그래픽 표현 설계 자동화 논문을 인용.

#### 왜 필요한가 (일)
기계만 알면 "만들 수 있는 것"을 만들고, 사람만 알면 "원하는 것"은 알아도 구현을 못 한다. 두 지식이 만나야 "쓸 수 있고 쓰고 싶은" 시스템이 된다.

#### 예시 (일)
마우스: 기계 쪽(센서, 하드웨어) + 사람 쪽(손의 움직임, 눈-손 협응)이 합쳐진 결과.

### 2.4 기술/비기술 분야와의 결합 (슬라이드 27-30)

| 결합 | 이름 |
|---|---|
| AI | Human-AI Interaction |
| Data Analysis | Data Visualization |
| Robotics/Physical AI | Human-Robot Interaction |
| Graphics/Display | XR/VR/MR |
| (덜 명백) Programming Language | Will Crichton, "The Role of Working Memory in Program Tracing", CHI 2021 |
| (덜 명백) Electrical Engineering | Evan Strasnick, PCB 디버깅 파이프라인 "Pinpoint", CHI 2019 |
| 비기술: Education | 프로그래밍 교육, AI-assisted education |
| 비기술: Law/Ethics | Data Privacy, Responsible AI |

#### 구성 공식 (슬라이드 31)
Human Understanding + System Building/Design에 Technical/Non-technical field가 결합되면 HCI topic이 된다.

### 비교표: HCI의 두 축 (일)
| | Human Understanding | System Building/Design |
|---|---|---|
| 질문 | 사람은 어떻게 행동하고 무엇을 원하는가 | 그것을 위해 무엇을 만들 것인가 |
| 방법 | 관찰, 인터뷰, 실험 | 프로토타입, 구현 |
| 산출물 | 이해, 가이드라인 | 시스템, 도구 |

### Check yourself
1. Q. HCI가 학제적인 이유? A. 사람과 기계가 모두 시스템의 일부라 기계 쪽(그래픽스, OS 등)과 사람 쪽(심리, 사회과학 등) 지식이 모두 필요(ACM 인용).
2. Q. 슬라이드의 핵심 주장? A. System-building/design은 human-understanding에 기반해야 한다.

---

## 3. User Study: 무엇을, 왜 (슬라이드 32-45)

### 3.1 쉬운 정의 (슬라이드 35)
"A structured process of collecting information from real users to understand their behavior, needs, and experiences with a product or system." 실제 사용자에게서 정보를 **구조적으로** 모아 행동, 니즈, 경험을 이해하는 과정.

### 3.2 출발 질문 (슬라이드 33-34): "이 수업 수강을 돕는 앱을 만든다면?"

| 시점 | 해야 할 일 |
|---|---|
| Before building | 어려움 파악, 기대 확인, 개발에 도움이 될 데이터 수집 |
| During building | 부분 구현이 지금까지 괜찮은지 확인하고 아니면 수정 |
| After building | 앱이 잘 작동하는지, 좋아하는지, 개선점 파악 |

"Most (if not all) of these require involving the users!" → **User Study**. 개발 전/중/후에 반복해서 참여시키는 것이 **Iterative design**(슬라이드 45).

#### 왜 필요한가 (일)
만드는 사람의 상상과 사용자의 실제는 다르다. 제일 싼 시기에 틀린 가정을 고치려면 일찍 사용자를 만나야 한다.

#### 예시 (일)
학습 앱: 개발 전에 학생 5명을 인터뷰해 "복습이 가장 어렵다"를 발견 → 중간에 종이 프로토타입을 보여주고 수정 → 완성 후 사용성 평가.

### 3.3 Formative Study (슬라이드 37-44)
**쉬운 정의**: "early-stage research used to shape the development of a program, product, or intervention"(슬라이드 44). **만들기 전/중**에 방향을 잡기 위한 연구.

| 전형적 산출물 | 예 |
|---|---|
| Problem identification / Needs-finding | DiaryPlay 논문: "참가자들은 일상 스토리텔링에서 인터랙티브 vignette를 만들고 보고 싶어 했다" |
| Design goals/guidelines | 기대와 상호작용에 기반 |
| Datasets | 개발/평가 중 사용, 예: Kim, Hoque, Agrawala 2020 차트 QA 데이터 |

| 전형적 방법 | 설명 |
|---|---|
| Interviews | 대면 user study에는 거의 항상 포함 |
| Crowdsourcing | 예: MTurk |
| Surveys | 설문 |
| **(Technical) Study Probe** | 기술적 프로토타입을 사람에게 써 보게 하는 도구 |
| **Wizard-of-Oz** | 사람이 시스템 뒤에서 응답을 대신하는 방식 |

![슬라이드 41: Study Probe(왼쪽)와 Wizard-of-Oz(오른쪽)](figures/w4_p41.png)

#### 초보자용 그림 읽기 (슬라이드 41) — v2에서 정정(L7)
1. 왼쪽 **(Technical) Study Probe**: Xu et al., CHI 2026, 야외 도시 공간에서 쓰는 시공간 인식 멀티모달 대화형 검색 앱. 화면에는 카메라 캡처 버튼, 촬영한 카메라 뷰, 지도 바로가기, 질의창("What is this building"), 텍스트+음성 응답, 텍스트+음성 입력이 표시되어 있다. 즉 **실제로 동작하는 기술 프로토타입**을 참가자 손에 쥐여 준다.
2. 오른쪽 **Wizard-of-Oz**: Hong et al., DIS 2024, 메타버스 onboarding agent. 그림 윗부분 "Wizard's Room"에서 사람(wizard)이 슬랙에 응답 텍스트를 입력하면, 아래 "Experiment Room"의 참가자 휴대폰/줌 화면에 에이전트의 응답(텍스트+오디오)으로 나타난다. 참가자는 "AI와 대화한다"고 느끼지만 뒤에서는 사람이 응답한다.
3. 두 방법 공통 문구(슬라이드 하단): "Generate observational data" / "Help users 'get a sense' of new technology". 관찰 데이터를 만들고, 사용자가 새 기술에 대한 감을 잡도록 돕는다.
4. v1 교재는 두 예시를 모두 Probe로 묶었으나, **Probe = Xu et al.(CHI 2026), Wizard-of-Oz = Hong et al.(DIS 2024)**가 맞다.

#### 비교표: Study Probe vs Wizard-of-Oz (일 + 슬라이드)
| | Study Probe | Wizard-of-Oz |
|---|---|---|
| 시스템 | 실제 동작하는 기술 프로토타입 | 겉은 시스템이지만 뒤에서 사람이 응답 |
| 언제 | 기술이 어느 정도 만들어졌을 때 | 아직 기술이 없거나 구현이 비쌀 때 |
| 장점 | 실제 사용 데이터 | 개발 전에 아이디어 검증 |
| 한계 | 구현 비용 | 사람 응답이 실제 AI보다 낫거나 다를 수 있음 (일) |

#### 헷갈리는 점
- Formative는 "만드는 중에 사용자를 만나는 연구"고, Evaluation(평가)은 "만든 뒤 효과를 입증하는 것"이다.
- Wizard-of-Oz는 참가자를 속이는 것이 아니라 **연구 설계**이며 보통 사후에 공개하는 것이 일반적이다(일).

### 3.4 Note: 인간 이해 연구와 User Study가 불필요한 경우 (슬라이드 42-43)
- human-understanding 연구는 대체로 유사하며 따로 다루지 않는다. 엄밀성과 참가자 수 기대치가 더 높다.
- **User study가 필요 없는 경우**: 사람에 대해 이미 잘 알려져 있으면 literature review로 대체. 사람이 아니라 "사람이 만든 산출물"(예: 사람이 쓴 글)을 분석하는 경우.

### Check yourself
1. Q. Formative study의 산출물 3가지? A. Needs-finding, design goals/guidelines, datasets.
2. Q. Wizard-of-Oz란? A. 사람이 시스템 뒤에서 응답하는 방식(Hong et al., DIS 2024의 Wizard's Room 도식).
3. Q. User study 없이 literature review로 충분한 경우? A. 사람에 대해 이미 잘 알려진 경우.

---

## 4. User Evaluation (슬라이드 46-62)

### 4.1 두 종류의 평가 (슬라이드 47)

![슬라이드 47과 61 계열: Technical Evaluation / User Study](figures/w4_p47.png)

#### 초보자용 그림 읽기 (슬라이드 47)
1. 왼쪽 상자 **Technical Evaluation**: "Is the system performing well?" 시스템이 잘 작동하는가. 표기: ~AI Metric.
2. 오른쪽 상자 **'User Study'**: "Does the system have intended effects?" 의도한 효과가 있는가. "What notable user patterns and outliers exist?" 눈에 띄는 사용자 패턴과 이상치(outlier)는 무엇인가. 표기: ~Domain Metric.
3. 읽는 법: 기계가 잘 돌아가는지(기술 평가) + 사람에게 의미가 있는지(사용자 연구) 둘 다 묻는다. Week 3의 AI metric / domain metric이 그대로 대응된다.

| | Technical Evaluation (~AI metric) | User Study (~domain metric) |
|---|---|---|
| 질문 | 시스템이 잘 수행하나 | 의도한 효과가 있나, 눈에 띄는 사용자 패턴/이상치는 |
| 대상 | 시스템의 출력 | 사람의 행동과 경험 |
| 평가자 | gold label 또는 외부 평가자 | 참가자 |

### 4.2 예시: DiaryPlay (Xu et al., CHI 2026; 슬라이드 48-49)
핵심 기술 요소는 **CD Module**(스토리와 persona에 기반해 AI NPC의 행동을 자동 결정). 
- Technical evaluation: CD module이 "believable"한 NPC 행동을 생성하는가 → 출력을 평가자가 평가.
- User study: 사용자가 DiaryPlay를 얼마나 "좋아하는가", 어떻게 "사용하는가" → 사람들이 실제로 쓰게 함.

### 4.3 Technical evaluation의 두 경우 (슬라이드 50)

| | '객관적 정답'이 있음 (예: QA 정확도) | 가능한 답의 범위/주관적 (예: 출력의 believability) |
|---|---|---|
| 데이터 | 잘 분포된 평가 데이터셋 수집 | 같음 |
| 정답 | **gold labels** 생성(저자가 해도 되지만 double-checking 필요) | - |
| 실행 | 시스템을 돌려 gold label과 비교 | 시스템을 돌려 **(외부) 평가자**에게 평가 요청 |

#### 쉬운 정의: gold label (일)
기준이 되는 "정답표". 예: 질문 100개의 정답을 미리 만들어 두고 AI 답과 비교.

#### 헷갈리는 점
평가자가 필요한 이유는 "정답이 하나가 아니거나 주관적"이기 때문이다. 이때 "저자가 평가"하면 편향이 생길 수 있어 **외부** 평가자를 쓴다(일).

### 4.4 "User Study" 수행 (슬라이드 51)
사람들이 시스템을 잠시 사용 → 관찰 데이터 기록(녹화, 시스템 로그) → 사전/사후 인터뷰/설문.

### 4.5 Baselines / Ablations (슬라이드 52-55)

#### 쉬운 정의
- **Baseline**: 내 기여가 없는 비교 버전.
- **Ablation**: 기여를 이루는 요소를 하나씩 빼 보는 비교.

#### 왜 필요한가 (슬라이드 52)
기여가 차이를 만들었는지 불분명하고, 기여가 여러 요소로 이뤄졌다면 어느 요소가 효과를 냈는지 모호하다.

#### 예시 (슬라이드 53): DiaryPlay 비교 조건 4종
No CD Module(Random), Story only(Persona ablated), Persona only(Story ablated), Human-written.

#### 예시 (일, 공부 앱)
- Baseline: AI 없는 일반 노트 앱. 
- Ablation: 요약 기능만 / 퀴즈 기능만 / 둘 다.

![슬라이드 54: Within / Between / Single Condition](figures/w4_p54.png)

#### 초보자용 그림 읽기 (슬라이드 54)
1. 세 열: Within-Subjects, Between-Subjects, Single Condition.
2. **Within**: 각 참가자가 모든 조건(버전)을 본다. +: 참가자가 "직접 비교"를 해 준다, +: 참가자 수가 적어도 된다. -: 앞 조건에서 배운 것이 뒤에 영향을 주는 "학습 효과", -: 세션이 길어진다.
3. **Between**: 각 참가자는 한 버전만 본다. +: 학습 효과 없음, +: 세션 짧음. -: 조건 수의 n배 참가자가 필요, -: 직접 비교 불가(서로 다른 사람이 각각의 버전을 평가).
4. **Single Condition**: 비교 대상 없음. 탐색 연구에는 OK. 그러나 "Not okay to make comparative claims!"(비교 주장 불가).
5. 한 줄 요약: 비교 주장을 하려면 최소 두 조건이 필요하다.

| 설계 | 설명 | 장점 | 단점 |
|---|---|---|---|
| Within-subjects | 각 참가자가 모든 조건 경험 | 직접 비교, 적은 참가자 | 학습 효과, 긴 세션 |
| Between-subjects | 각 참가자가 한 조건만 | 학습 효과 없음, 짧은 세션 | n배 참가자, 직접 비교 불가 |
| Single condition | 한 조건만 | 탐색적 연구 OK | 비교 주장 불가 |

(Why, 일): Within은 같은 사람이 여러 조건을 거치므로 순서 효과/학습이 생기지만 개인차가 통제되고, Between은 개인차가 조건 간 차이에 섞이므로 더 많은 인원이 필요하다.

#### 슬라이드 55 Note
어느 쪽이 "내 시스템"인지 참가자가 알 수 없게 할 것 — "bias kicks in"(편향이 개입한다).

#### 헷갈리는 점
- Baseline과 Ablation은 반대 개념이 아니라 **둘 다 비교 대상을 만드는 방법**이다. baseline은 "기여 없음", ablation은 "기여를 부분 제거".
- Within은 "한 번에 한 조건"이 아니라 "한 사람이 여러 조건"이다. 이름이 헷갈린다: Within = 한 사람 **안에서(within)** 비교.

#### 학습 효과 대처 (일)
조건 제시 순서를 섞는다(counterbalancing).

### 4.6 How to Compare (슬라이드 56-60)

#### 거시 vs 미시 패턴 (슬라이드 57)
- **Macroscopic patterns**: "Sample enough people and you should see it". 예: "People are significantly faster with System A".
- **Microscopic patterns**: "Look deep enough and you should see it". 예: "Some (P1, P3) interacted with System A by using words like …".
- "We want a good mix of both!"

#### 대응 (슬라이드 58-59) — v2 M4 반영
| 데이터 | 분석 | 주로 만드는 패턴 | 슬라이드 |
|---|---|---|---|
| Numeric data(시간, 기억한 사실 수, Likert 값 등) | **정량 분석**(통계 검정, 가정 확인 필수) | **거시** 패턴의 중요한 원천 | 58 |
| Non-numerical data(인터뷰 답변, 사용자 프롬프트) | **정성 분석**(Open coding, Grounded theory, Thematic analysis, Affinity diagramming) | **미시** 패턴의 중요한 원천 | 59 |

슬라이드 58은 "Important source of the macroscopic patterns", 59는 "Important source of the microscopic patterns"라고 적었다. 슬라이드 60 Note: 미시 신호를 얻으려면 follow-up 질문("why did you think...")을 많이 하되 시간이 늘어나므로 전략적으로. 정량 분석도 미시 패턴을, 정성 분석도 거시 패턴을 줄 수 있어 **엄격한 이분법이 아니다**.

#### Likert 척도의 흔한 실수 (슬라이드 58)
- Likert scale 값은 **ordinal(순서 척도)**. → **t-test를 피하고** Mann-Whitney U test(독립 두 집단), Wilcoxon paired rank test(짝지은 집단) 등을 사용. ("Very common mistake")
- Why(일): 순서 척도는 1과 2 사이의 간격과 4와 5 사이의 간격이 같다는 보장이 없어, 평균/분산 기반 검정의 가정을 위반한다.
- 쉬운 예(일): 만족도 1-5점에서 "1→2"와 "4→5"의 만족 차이가 똑같다고 말하기 어렵다. 순서만 믿는다.

| 검정 | 쓰는 때 (일) |
|---|---|
| Mann-Whitney U | Between-subjects, 두 독립 집단의 순서형 비교 |
| Wilcoxon paired rank | Within-subjects, 같은 사람의 두 조건 비교 |
| t-test | 간격 척도 가정이 성립할 때(Likert에는 피할 것) |

#### 비교표 (일, 정량 vs 정성)
| | 정량 | 정성 |
|---|---|---|
| 데이터 | 숫자 | 말, 글, 행동 기록 |
| 질문 | 얼마나/차이가 있나 | 왜/어떻게 |
| 패턴 | 거시 | 미시 |
| 방법 | 통계 검정 | open coding 등 |

### 4.7 통합 체계 (슬라이드 61)

![슬라이드 61: Evaluation 통합 체계](figures/w4_p61.png)

#### 초보자용 그림 읽기 (슬라이드 61)
1. 맨 위에 두 가지 평가: Technical Evaluation(Is the system performing well?), 'User Study'(Does the system have intended effects? What notable user patterns and outliers exist?).
2. Technical Evaluation 아래의 질문은 "'objective answer' exists?" — 정답이 있느냐에 따라 gold label/평가자 방식이 갈린다.
3. User Study 아래에는 Single Condition / Within-Subjects / Between-Subjects (Baselines/Ablations) 설계가 나온다.
4. 맨 아래: Quantitative vs Qualitative analysis, Macroscopic vs Microscopic patterns. **정량 ↔ 거시, 정성 ↔ 미시**로 대응해 읽는다(슬라이드 58-59 근거).
5. 한 줄: "무엇을 평가할지(기술/사용자) → 어떻게 비교할지(조건 설계) → 어떻게 분석할지(정량/정성, 거시/미시)".

슬라이드 62: user study에는 다른 용도도 있으며 많은 세부 사항이 생략/단순화되었다.

### Check yourself
1. Q. Likert에 t-test를 피하는 이유? A. ordinal이라 간격 동일 가정이 안 맞기 때문. Mann-Whitney U 또는 Wilcoxon paired rank를 쓴다.
2. Q. 정량 분석이 중요한 원천이 되는 패턴은? A. 거시 패턴. 정성은 미시 패턴(슬라이드 58-59).
3. Q. Within과 Between의 주된 단점은? A. Within: 학습 효과, 긴 세션. Between: n배 참가자, 직접 비교 불가.
4. Q. Single condition으로 "A가 B보다 낫다"고 말할 수 있나? A. 아니다. 비교 주장은 불가.

---

## 5. User Study Process (슬라이드 63-89)

![슬라이드 64: User Study Process](figures/w4_p64.png)

### 초보자용 그림 읽기 (슬라이드 64)
1. 왼쪽에서 오른쪽으로: Ideation & Planning → IRB Application → Pilot Study → Recruitment → Study Session → Analysis.
2. 가운데 Study Session 상자는 다시 4개 세부 단계: Introduction → Pre-Study → Main Session → Post-Study.
3. 되돌아가는 화살표 "If major updates": 파일럿 등에서 큰 수정이 필요하면 앞 단계로 돌아간다.
4. 읽는 법: 연구는 "계획 → 윤리 심사 → 연습 → 사람 모으기 → 실제 진행 → 분석"의 선형 흐름이고 수정 루프가 있다.

| 단계 | 내용 | Why / 주의 |
|---|---|---|
| 1. Ideation & Planning | IRB 승인에 필요한 구체 계획: 시스템 개념/상세, 연구 절차, 조건, 관찰 항목/질문, 소요 시간, 참가자(자격/특성, 모집 방법, 최대 인원, 보상액과 때로 재원) | 구체적일수록 이후가 쉬움 |
| 2. IRB Application | 연구의 이익이 잠재적 해악보다 훨씬 큰지, 윤리적인지 확인. 예: Stanford prison experiment(1971). 국가/기관별 규정 상이(no review - exempt - expedited - regular), 수업용 예외 흔함, 처리 시간 오래 걸림(위원회 회의 대기). **더 신중히 심사**: 취약 참가자(아동, 노인, 장애인), 주사/약물, 기만(deception). 가능한 한 구체적인 protocol, "Don't rush on the IRB!!!" CITI 교육이 요구되는 기관 많음 | 인간 대상 연구의 해악 방지, 역사적 실패 사례 |
| 3. Pilot Study | 본 연구 전 모든 것이 작동하는지 확인: 시스템 실패 가능성, 절차/설명의 이해 가능성, 얻을 데이터의 감. 보통 연구에 참여하지 않는 **실험실 사람**과 수행 | 본 실험의 낭비 방지. 큰 수정이면 반복 |
| 4. Recruitment | Open call(공개 게시판 광고), Snowball sampling(지인에서 연쇄 소개, 매우 특수한 자격에 유용, 예: 웹툰 작가). **누구**: target users. **얼마 지급**: 자격 요건과 이동 비용에 따라, 지역 임금 수준 고려. **몇 명**: 정량은 power analysis(패턴이 뚜렷하면 적게), 정성은 saturation(새 답이 안 나올 때), 경험 법칙 10, 12, 20, 30, 노쇼 고려. 자격 검증 테스트나 인구통계 설문으로 균형 표집 | 대표성 |
| 5-a. Introduction | 연구와 연구자 소개, **참여 동의(필요시 서명)**, 데이터를 기록하면 알리고 동의 획득 | 윤리/동의 |
| 5-b. Pre-Study | 인터뷰/설문: 인구통계, 이전/최근 경험, 특정 기술에 대한 친숙도/태도. 필요시 시스템 튜토리얼과 예시 | 배경 변수 파악 |
| 5-c. Main Session | 연구 진행. 보통 **2인 1조**: Experimenter(참가자와 상호작용), Observer(관찰하고 메모). 로그(과업별 시간, 답 등) | 역할 분담으로 데이터 품질 확보 |
| 5-d. Post-Study | 인터뷰/설문: 시스템 경험, 평점(Likert), 좋았던/싫었던 점, 기술에 대한 우려, 자유 의견 | 주관 평가 수집 |
| 6. Analysis | 필요한 정량/정성 분석 | 4.6절 |

슬라이드 88: 시스템 평가가 아닌 연구에서는 일부 단계를 생략하며 workshop, paired session 등 다양한 설계가 있다.

### 5.1 개념별 쉬운 설명

#### IRB (슬라이드는 Internal Review Board로 표기; 일반 명칭은 Institutional Review Board (일))
- **쉬운 정의**: 사람을 대상으로 한 연구가 윤리적인지 연구 전에 심사하는 위원회/절차.
- **왜 필요한가**: 과거 사람에게 해를 준 실험(예: Stanford prison experiment) 같은 일을 막기 위해. 이익이 잠재적 해악보다 훨씬 커야 한다.
- **작동 순서(일)**: 계획서(protocol) 작성 → 제출 → 심사 유형 결정(no review / exempt / expedited / regular) → 수정 → 승인 → 연구 시작.
- **예시(일)**: 연구실 사람 5명에게 앱 사용성을 묻는 연구는 해악이 작아 exempt가 되기도 하지만, 아동이나 기만 연구는 정식 심사 대상.
- **헷갈리는 점**: 수업 프로젝트는 IRB가 필요 없다(슬라이드 96).

#### Pilot study
- **쉬운 정의**: 본 실험 전 연습 실험.
- **왜**: 시스템이 터지거나, 설명을 못 알아듣거나, 데이터가 안 나오는 것을 본 실험에서 발견하면 참가자를 낭비하게 된다.
- **예시(일)**: 연구실 동료 2명에게 전 과정을 해 보고 질문 문구를 고친다.
- **헷갈리는 점**: 파일럿 참가자는 본 연구에 포함하지 않는다(연구에 참여하지 않는 실험실 사람).

#### Recruitment: Open call vs Snowball
| | Open call | Snowball sampling |
|---|---|---|
| 방법 | 공개 게시판 광고 | 지인에게서 시작해 연결 요청 |
| 장점 | 빠르게 다수 | 특수 자격자 접근 |
| 단점 | 자기선택 편향 (일) | 비슷한 사람 쏠림 (일) |
| 예 | 대학 커뮤니티 모집글 | 웹툰 작가 |

#### 인원 결정: Power analysis vs Saturation
| | Power analysis | Saturation |
|---|---|---|
| 쓰는 데이터 | 정량 | 정성 |
| 아이디어 | 패턴이 뚜렷하면 적은 인원으로도 충분 | 더 이상 새 답이 안 나올 때까지 |
| 경험 법칙 | 슬라이드: 10, 12, 20, 30(노쇼 고려) | |

(슬라이드 76은 "Typical rules of thumbs exist (10, 12, 20, 30)"과 "Be aware of no-shows"만 적었고, 각 숫자가 어떤 연구 유형에 해당하는지는 명시하지 않는다.)

### Check yourself
1. Q. 연구에서 IRB가 더 신중히 심사하는 경우? A. 취약 참가자(아동, 노인, 장애인), 주사/약물, 기만.
2. Q. Main Session의 역할 분담은? A. Experimenter와 Observer 2인 1조.
3. Q. 파일럿은 누구와 하나? A. 보통 연구에 참여하지 않는 실험실 사람.
4. Q. Snowball이 유용한 경우? A. 매우 특수한 자격(예: 웹툰 작가).
5. Q. Introduction 단계에서 반드시 해야 하는 것? A. 참여 동의(필요시 서명)와 기록 동의.

---

## 6. Recap과 수업 프로젝트 (슬라이드 90-97)

### 6.1 Recap (슬라이드 90-94)
HCI 정의 + 학제성 + (앱 개발의 전/중/후) + 프로세스. 슬라이드 94: user study는 HCI의 "small part"일 뿐. 자세한 것은 별도 HCI 수업/논문, AI 관련 나머지는 학기 중 서서히 다룬다.

### 6.2 수업 프로젝트에서의 user study (슬라이드 95-96)
- 소규모 팀(1-3명)은 full-scale user study가 과하다. 통계적 유의성까지 가지 않아도 되며 **정성적 의견을 주의 깊게 보고 흥미로운 insight를 도출**.
- 4명 이상은 full-scale 가능을 기대(시스템 구현이 매우 크거나 모집 불가능한 경우 제외, 상담).
- 수업 내 동료로 실험 가능. **수업용은 IRB, 지급 불필요**.
- 다음 수업: "I Spy: (Potential) Issues in User Study Designs".

#### 헷갈리는 점
"작은 팀은 통계 불필요"는 "아무 평가나 해도 된다"가 아니다. 정성 분석(미시 패턴)을 성실히 하라는 뜻이다(일, 해석).

---

## 7. 프레임워크와 사용 시점
| 프레임워크 | 사용 시점 |
|---|---|
| HCI = Human Understanding + System Building/Design | HCI 연구의 기여 유형 분류, "왜 학제적인가" 논증 |
| 개발 전/중/후의 사용자 참여 (Iterative design) | 개발 계획 서술 |
| Formative study vs Evaluation | 초기 needs-finding/design goal(formative) vs 개발 후 효과 입증(evaluation) |
| Technical evaluation vs User study | AI 시스템 프로젝트의 평가 설계 |
| 정답 유무(gold label vs 외부 평가자) | technical evaluation 방법 선택 |
| Baseline/Ablation + Within/Between | 비교 주장을 위한 실험 설계 |
| Macro/Micro, 정량/정성 | 분석 전략 설계 |
| 6단계 프로세스 | 실제 연구 계획서 작성 |

## 8. 강조점 (슬라이드 문구; 전사본 없음)
- "Most (if not all) of these require involving the users!"
- "System-building/design needs to be based on human-understanding!"
- Likert는 ordinal이라 t-test를 피한다("Very common mistake").
- 비교 주장에는 baseline이 필수("Not okay to make comparative claims!"), 내 시스템이 어느 것인지 드러나지 않게.
- "Don't rush on the IRB!!!"
- "user studies are only a small part of HCI", 많은 세부 사항이 단순화됨.
- 수업 프로젝트: 소규모는 정성 분석 중심으로 OK, IRB/지급 불필요.

## 9. 유의사항 / 갭
- 전사본이 없어 구두 설명(예시 사례의 뒷이야기)은 알 수 없다.
- 슬라이드 41, 47, 54, 61, 64는 렌더링해서 읽었다. 슬라이드 19-20, 23-24, 26, 40, 56의 그림 속 세부는 판독하지 않았다.
- 슬라이드는 "Internal Review Board"로 표기했으나 일반적 명칭은 Institutional Review Board (일).
- 경험 법칙 10/12/20/30이 어떤 연구 유형에 대응하는지는 슬라이드가 구분을 명시하지 않아 단정하지 않았다.
