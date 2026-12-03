# 04. Week 4 — HCI Basics (HCI Crash Course, 초점: User Study)

> 출처: `Week4/Lecture 4.pdf` (98장). **Week 4 전사본은 없다.** 따라서 이 장은 **슬라이드 전용 노트**이다. 교수의 구두 강조점은 확인할 수 없고, 슬라이드에 적힌 문구(Note, 강조 표기)를 "교수 강조점"으로 대신 정리했다. 슬라이드 요약 외의 설명은 (일)로 태그한다.
> 태그: 태그 없음 = 슬라이드, (일) = 일반 지식.
> 이 장은 대학원 시험 서술형 출제 가능성이 가장 높은 "방법론" 장이다(슬라이드 61 평가 체계 도표, 슬라이드 64 프로세스 도표).

---

## 1. 핵심 개념 (정의)

| 개념 | 정의 | 근거 |
|---|---|---|
| HCI | "the process through which people operate and engage with computer systems" (Wikipedia, Rapp 2023 인용). 매우 학제적인 분야 | 슬라이드 18, 31 |
| HCI 구성 | Human Understanding + System Building/Design, 여기에 Technical/Non-technical field가 결합되면 HCI topic | 슬라이드 31 |
| User Study | "A structured process of collecting information from real users to understand their behavior, needs, and experiences with a product or system." | 슬라이드 35 |
| Formative Study | "early-stage research used to shape the development of a program, product, or intervention" | 슬라이드 44 |
| Iterative design | 개발 전/중/후에 사용자를 반복적으로 참여시키는 설계 | 슬라이드 45 |
| User Evaluation | Technical Evaluation(~AI metric) + User Study(~domain metric) | 슬라이드 47 |
| Baseline / Ablation | 기여(contribution)가 없는 버전과 비교(baseline), 기여를 구성요소별로 제거하며 비교(ablation) | 슬라이드 52 |
| Within-subjects / Between-subjects | 각 참가자가 모든 조건을 경험 / 하나의 조건만 경험 | 슬라이드 54 |
| Macroscopic vs microscopic patterns | 충분히 표본을 모으면 보이는 거시 패턴 / 깊게 보면 보이는 미시 패턴 | 슬라이드 57 |
| IRB (Internal Review Board; 슬라이드 표기) | 연구의 이익이 잠재적 해악보다 훨씬 큰지, 윤리적인지 확인하는 심의 | 슬라이드 68 |
| Pilot study | 본 실험 전에 시스템/절차/설명이 작동하는지 확인하는 사전 실험 | 슬라이드 72 |
| Snowball sampling / Open call | 지인에게서 시작해 연결을 요청 / 공개 게시판 광고 | 슬라이드 74 |
| Power analysis / Saturation | 정량: 패턴이 뚜렷하면 적은 인원, 정성: 더 이상 새 답이 안 나올 때 | 슬라이드 76 |

---

## 2. 단계별 설명

### 2.1 복습: Week 3 개념의 재사용 (슬라이드 2-7)
- Input-Model-Output-Target, Application-level task/AI task, Domain metric/AI metric, I/O modality, 모델 클래스, gradient descent, 모델 3종류를 "Recall"로 정리.
- **Why 이 복습이 중요한가**: 슬라이드 47에서 AI 시스템 평가가 "Technical Evaluation ~ AI Metric" vs "User Study ~ Domain Metric"로 Week 3의 이분법에 그대로 대응하도록 설계되어 있다.

### 2.2 공지 (슬라이드 8-12) — 운영 정보
- HW1: 샘플 확인 결과 문제 없음, 제출했으면 감점 없음.
- **Assignment 2**: CITI training 수료증 제출(다음 수업 전까지). CITI = 인간 대상 연구의 제도적 절차와 윤리/규정을 가르치는, 많은 기관에서 "표준"인 과정.
- 11월 3일은 휴강. 대리 출석 경고("people sending 'other people' on their behalf").

### 2.3 What is HCI? (슬라이드 16-31)
**(1) 정의와 학제성**
- ACM 인용(슬라이드 21-24): 인간-컴퓨터 상호작용은 사람과 기계의 소통을 다루므로 **기계 쪽과 사람 쪽 양쪽의 지식**에 의존한다.
  - 기계 쪽: computer graphics, operating systems, programming languages, development environments. 예: GUI, 컴퓨터 마우스(CS, 기계공학, 전기공학, 산업디자인 등). 보통 "system-building/design" 연구를 하는 연구자.
  - 사람 쪽: communication theory, 그래픽/산업 디자인, linguistics, social sciences, cognitive/social psychology, 컴퓨터 사용자 만족 같은 human factors. 예: Gestalt principles. 보통 "human-understanding" 연구.
- **핵심 주장(슬라이드 25-26)**: "System-building/design needs to be based on human-understanding!" 여러 출처의 연구가 합쳐져 설득력 있는 시스템이 된다. 예시로 Mackinlay(1986)의 그래픽 표현 설계 자동화 논문을 인용.
- **기술 분야와 결합(슬라이드 27-30)**: AI -> Human-AI Interaction, Data Analysis -> Data Visualization, Robotics/Physical AI -> Human-Robot Interaction, Graphics/Display -> XR/VR/MR. 덜 명백한 예: Programming Language(Will Crichton, "The Role of Working Memory in Program Tracing", CHI 2021), Electrical Engineering(Evan Strasnick, PCB debugging pipeline "Pinpoint", CHI 2019). 비기술 분야: Education(프로그래밍 교육, AI-assisted education), Law/Ethics(Data Privacy, Responsible AI).
- **Why 학제적인가**: 사람과 기계가 모두 시스템의 일부이기 때문에 한쪽만으로는 설명/설계가 불가능하다 (설명은 ACM 인용 문장에 근거).

### 2.4 User Study: What and Why (슬라이드 32-62)
**(1) 출발 질문(슬라이드 33-34): "이 수업 수강을 돕는 앱을 만든다면 어떤 과정을 거칠까?"**

| 시점 | 해야 할 일 |
|---|---|
| Before building | 어려움 파악(Identify difficulties), 기대치 확인(Check expectations), 개발에 도움이 될 데이터 수집 |
| During building | 부분 구현이 지금까지 괜찮은지 확인하고 아니면 수정 |
| After building | 앱이 잘 작동하는지, 사람들이 좋아하는지, 개선점 파악 |

"Most (if not all) of these require involving the users!" -> **User Study**. 개발 전/중의 반복 참여가 "Iterative design"(슬라이드 45).

**(2) Formative Study (슬라이드 37-44)**
- 전형적 산출물: (a) **Problem identification / Needs-finding**(예: DiaryPlay 논문의 "참가자들은 일상 스토리텔링에서 인터랙티브 vignette를 만들고 보고 싶어 했다", 구체 인용문과 지지 근거 포함), (b) **Design goals/guidelines**(기대와 상호작용 기반), (c) **Datasets**(개발/평가 중 사용; 예: Kim, Hoque, Agrawala 2020 차트 QA 데이터).
- 전형적 방법: Interviews(대면 user study에는 거의 항상 포함), Crowdsourcing(예: MTurk), Surveys, **Study Probe**(기술적 probe; 예: 메타버스 onboarding agent, 시공간 인식 멀티모달 대화형 검색), **Wizard-of-Oz**(사람이 시스템 뒤에서 응답하는 방식). Probe와 WoZ는 관찰 데이터를 만들고 사용자가 새 기술에 대한 "감"을 잡도록 돕는다.
- **Note(슬라이드 42-43)**: human-understanding 연구는 대체로 유사하며 따로 다루지 않는다. 엄밀성과 참가자 수 기대치는 human-understanding 연구에서 더 높다. **User study가 필요 없는 경우**: 사람에 대해 이미 잘 알려져 있으면 literature review로 대체, 사람이 아니라 '사람이 만든 산출물'(예: 사람이 쓴 글)을 분석하는 경우.

**(3) User Evaluation (슬라이드 46-61)**

| | Technical Evaluation (~AI metric) | User Study (~domain metric) |
|---|---|---|
| 질문 | Is the system performing well? | Does the system have intended effects? What notable user patterns and outliers exist? |

- **예시(슬라이드 48-49): DiaryPlay(Xu et al., CHI 2026)** — 핵심 기술 요소는 CD Module(스토리와 persona에 기반해 AI NPC의 행동을 자동 결정). Technical evaluation: CD module이 "believable"한 NPC 행동을 생성하는가 -> 출력을 평가자가 평가. User study: 사용자가 DiaryPlay를 얼마나 "좋아하는가", 어떻게 "사용하는가" -> 사람들이 실제로 사용하게 함.
- **Technical evaluation의 두 경우(슬라이드 50)**

| | '객관적 정답'이 있음 (예: QA 알고리즘 정확도) | 가능한 답의 범위가 있음 / 평가가 주관적 (예: 출력의 believability) |
|---|---|---|
| 데이터 | 잘 분포된 평가 데이터셋 수집 | 잘 분포된 평가 데이터셋 수집 |
| 정답 | 'gold labels' 생성(저자가 해도 되지만 double-checking 필요) | - |
| 실행 | 시스템을 돌려 결과 획득 후 gold label과 비교 | 시스템을 돌려 결과 획득 후 **(외부) 평가자에게 평가** 요청 |

- **"User Study" 수행(슬라이드 51)**: 사람들이 시스템을 잠시 사용 -> 관찰 데이터 기록(녹화, 시스템 로그 등) -> 사전/사후 인터뷰/설문.
- **Baselines / Ablations (슬라이드 52-55)**
  - **Why 필요한가**: 기여가 차이를 만들었는지 명확하지 않고, 기여가 여러 요소로 이뤄졌다면 어느 요소가 효과를 냈는지 모호하다. -> baseline(기여 없는 버전과 비교), ablation(요소별 제거 비교).
  - DiaryPlay 예(슬라이드 53): Baselines = No CD Module(Random), Story only(Persona ablated), Persona only(Story ablated), Human-written.
  - **실험 설계 비교(슬라이드 54)**

| 설계 | 설명 | 장점 | 단점 |
|---|---|---|---|
| Within-subjects | 각 참가자가 모든 조건을 경험 | 참가자의 '직접 비교' 제공, 적은 참가자(fewer participants) | 잠재적 '학습 효과(learning effect)', 세션이 길어짐 |
| Between-subjects | 각 참가자가 한 버전만 경험 | 학습 효과 없음, 세션이 짧음 | 조건 수 n배의 참가자 필요, 직접 비교 불가 |
| Single condition (no baseline) | 한 조건만 | 탐색적 연구(exploratory)에는 OK | **비교 주장(comparative claims)은 불가** |

  - 슬라이드 54를 이미지로 렌더링해 확인했다(열 배치 확정). Why(일): Within은 같은 사람이 여러 조건을 거치므로 순서 효과/학습이 생기지만 개인차가 통제되고, Between은 개인차가 조건 간 차이에 섞이므로 더 많은 인원이 필요하다.
  - **Note(슬라이드 55)**: 어느 쪽이 '내 시스템'인지 참가자가 알 수 없게 할 것 — "bias kicks in".
- **How to Compare (슬라이드 56-60)**
  - 사람은 다양하다("I love it! 10/10" vs "Worst experience ever! 1/10")는 문제를 어떻게 이해할 것인가 -> **macroscopic + microscopic 둘 다**(good mix).
  - Macroscopic: 충분한 표본이면 보이는 패턴, 예 "People are significantly faster with System A". Microscopic: 깊게 보면 보이는 패턴, 예 "Some (P1, P3) interacted with System A by using words like ...".
  - **Numeric data**(시간, 기억한 사실 수, Likert 값 등): 통계 검정(가정 확인 필수). **흔한 실수: Likert scale** — ordinal 값이므로 **t-test를 피하고** Mann-Whitney U test, Wilcoxon paired rank test 등을 사용. (Why: 순서 척도는 간격이 같다는 가정이 성립하지 않아 평균/분산 기반 검정의 가정을 위반한다. 이 'Why'는 (일); 슬라이드는 "ordinal"이라고만 근거 제시.)
  - **Non-numerical data**(인터뷰 답변, 사용자 프롬프트): 공정한 정성 분석 방법 사용 — Open coding, Grounded theory, Thematic analysis, Affinity diagramming (상세 방법은 다루지 않음).
  - **Note(슬라이드 60)**: 미시 패턴 신호를 얻으려면 follow-up 질문('why did you think...')을 많이 하되 시간이 늘어나므로 전략적으로. 정량 분석도 미시 패턴을, 정성 분석도 거시 패턴을 줄 수 있음 — 엄격한 이분법이 아님.
- **슬라이드 61 통합 체계**: Technical Evaluation('objective answer' exists?) vs User Study(Single/Within/Between, Baselines/Ablations) x Quantitative vs Qualitative x Macroscopic vs Microscopic.
- **슬라이드 62**: user study의 다른 용도도 있으며 많은 세부 사항이 생략/단순화.

### 2.5 User Study Process (슬라이드 63-89)
전체 흐름: **Ideation & Planning -> IRB Application -> Pilot Study -> Recruitment -> Study Session(Introduction -> Pre-Study -> Main Session -> Post-Study) -> Analysis**. 큰 업데이트가 있으면 Pilot/이전 단계로 되돌아감("If major updates").

| 단계 | 내용 | Why / 주의 |
|---|---|---|
| 1. Ideation & Planning | IRB 승인에 필요한 구체 계획: 시스템 개념/상세, 연구 절차, 조건, 관찰 항목/질문, 소요 시간, 참가자(자격/특성, 모집 방법, 최대 인원, 보상액과 때로 재원) | 구체적일수록 이후 단계 진행이 쉬움 |
| 2. IRB Application | 연구의 이익이 잠재적 해악보다 훨씬 큰지 확인, 윤리 확인. 예: Stanford prison experiment(1971) 이미지. 국가/기관별 규정 상이(no review - exempt - expedited - regular), 수업용 예외 흔함, 처리 시간 오래 걸림(위원회 회의 대기). **더 신중히 심사**: 취약 참가자(아동, 노인, 장애인), 주사/약물, 기만(deception). 가능한 한 구체적인 protocol 작성, "Don't rush on the IRB!!!" CITI 교육이 요구되는 기관 많음 | 인간 대상 연구의 해악 방지, 역사적 실패 사례 |
| 3. Pilot Study | 본 연구 전 모든 것이 작동하는지 확인: 시스템 실패 가능성, 절차/설명의 이해 가능성, 얻을 데이터의 감. 보통 연구에 참여하지 않는 **실험실 사람**과 수행 | 본 실험의 낭비 방지. 큰 수정이 있으면 반복 |
| 4. Recruitment | 방법: Open call(공개 게시판 광고), Snowball sampling(지인에서 연쇄 소개, 매우 특수한 자격에 유용, 예: 웹툰 작가). **누구**: target users = 모집한 사람. **얼마 지급**: 자격 요건과 이동 비용에 따라, 지역 임금 수준 고려. **몇 명**: 정량은 power analysis(패턴이 뚜렷하면 적게), 정성은 saturation(새 답이 안 나올 때), 경험 법칙 10, 12, 20, 30, 노쇼 고려. 때로 자격 검증 테스트나 인구통계 설문으로 균형 표집 | 대표성(target user 일치) |
| 5-a. Introduction | 연구와 연구자 소개, **참여 동의(필요시 서명)**, 데이터를 기록하면 참가자에게 알리고 동의 획득 | 윤리/동의 |
| 5-b. Pre-Study | 보통 인터뷰/설문: 인구통계, 이전/최근 경험, 특정 기술에 대한 친숙도/태도. 필요시 시스템 튜토리얼과 예시 | 배경 변수 파악 |
| 5-c. Main Session | 연구 진행. 보통 **2인 1조**: Experimenter(참가자와 주로 상호작용), Observer(관찰하고 메모). 로그(과업별 시간, 답 등) | 역할 분담으로 데이터 품질 확보 |
| 5-d. Post-Study | 보통 인터뷰/설문: 시스템 경험, 평점(Likert), 좋았던/싫었던 점, 기술에 대한 우려, 자유 의견 | 주관 평가 수집 |
| 6. Analysis | 필요한 정량/정성 분석 수행 | 2.4(3)의 방법 |

- **슬라이드 88**: 시스템 평가가 아닌 연구에서는 일부 단계를 생략. workshop, paired session 등 다양한 설계 존재.

### 2.6 Recap과 Note (슬라이드 90-94)
- Recap: HCI의 정의 + 학제성 + (앱 개발 사례의 전/중/후) + 프로세스.
- **슬라이드 94**: user study는 HCI의 "small part"일 뿐. 자세한 것은 별도 HCI 수업/논문, AI와 관련된 나머지는 학기 중 서서히 다룬다.

### 2.7 수업 프로젝트에서의 user study (슬라이드 95-96)
- 소규모 팀(1-3명)은 full-scale user study가 과함. 통계적 유의성까지 가지 않아도 되며 **정성적 의견을 주의 깊게 보고 흥미로운 insight를 도출**.
- 4명 이상은 full-scale 가능을 기대(시스템 구현이 매우 크거나 모집 불가능한 경우 제외, 상담).
- 수업 내 동료로 실험 가능. **수업용은 IRB, 지급 불필요**.
- 다음 수업: "I Spy: (Potential) Issues in User Study Designs".

---

## 3. 프레임워크와 사용 시점

| 프레임워크 | 사용 시점 |
|---|---|
| HCI = Human Understanding + System Building/Design | HCI 연구 기여 유형을 분류하거나 "왜 학제적인가"를 논증할 때 |
| 개발 전/중/후의 사용자 참여(Iterative design) | 시스템 개발 계획을 서술할 때 |
| Formative study vs Evaluation | 개발 초기 needs-finding/design goal 도출이면 formative, 개발 후 효과 입증이면 evaluation |
| Technical evaluation vs User study (Week 3의 AI metric vs Domain metric) | AI 시스템 논문/프로젝트의 평가 설계 |
| 정답 유무(gold label vs 외부 평가자) | technical evaluation 방법 선택 |
| Baseline/Ablation + Within/Between-subjects | 비교 주장을 하기 위한 실험 설계 |
| Macro/Micro, Quantitative/Qualitative | 분석 전략 설계 |
| 6단계 프로세스(IRB 포함) | 실제 연구 계획서 작성 |

## 4. 교수 강조점 (슬라이드에 표기된 것; 전사본 없음)
- "Most (if not all) of these require involving the users!"
- "System-building/design needs to be based on human-understanding!"
- Likert는 ordinal이라 t-test를 피한다 ("Very common mistake").
- 비교 주장을 하려면 baseline이 필수 ("Not okay to make comparative claims!"), 내 시스템이 어느 것인지 드러나지 않게.
- "Don't rush on the IRB!!!"
- "user studies are only a small part of HCI", 많은 세부 사항이 단순화됨.
- 수업 프로젝트: 소규모는 정성 분석 중심으로도 OK, IRB/지급 불필요.

## 5. 유의사항 / 갭
- 전사본이 없어 구두 설명(예: 예시 사례의 뒷이야기)은 알 수 없다.
- 슬라이드 54는 이미지 렌더링으로 열 배치를 확인했다. 슬라이드 41, 23 등 그림 속 텍스트(예: 사진 캡션)는 판독하지 않음.
- 슬라이드는 "Internal Review Board"로 표기했으나 일반적 명칭은 Institutional Review Board이다 (일).
