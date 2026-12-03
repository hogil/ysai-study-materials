# 03. Week 3 — AI/LLM Basics (AI Crash Course)

> 출처: `Week3/Lecture 3.pdf` (78장) + `Week3/week3_lecture_transcript.md` (55분 14초, CLOVA 자동전사, 오인식 다수). 전사본과 슬라이드는 **내용으로 매칭**했다 (도입 회고 = 슬라이드 2-11, 정의 = 17-18, Task = 22-29, Metric = 31-40, Input/Output = 44-47, Model = 49-68, Data = 70-73, 요약 = 75-76).
> 태그: 태그 없음 = 강의/슬라이드/전사본, (일) = 일반 지식.
> 교수 전제(슬라이드 14): "oversimplifying", "glossing over details". 목표는 "same language"로 AI를 이야기하는 것이며 AI 전문가를 만드는 것이 아니다(슬라이드 13).

---

## 1. 핵심 개념 (정의)

| 개념 | 정의 | 근거 |
|---|---|---|
| AI | "a field of research in computer science that develops and studies methods and software that enable machines to perceive their environment and use learning and intelligence to take actions that maximize their chances of achieving defined goals" (Russell & Norvig 4th ed. 인용, Wikipedia) | 슬라이드 17 |
| AI 시스템의 도식 | **Input -> Model -> Output**, 그리고 **Target**(목표). Target은 다시 Task("what are we trying to do?")와 Metric("are we doing it well?")로 분해 | 슬라이드 18-20 |
| Application-Level Task | 특정 응용에서 AI로 이루려는 'overarching problem'. 특정 컨텍스트 고려, 일반 접근법의 '적응'이 자주 필요 | 슬라이드 22-24 |
| AI Task | 'underlying AI problem'. 일반적인 문제 'class'이며 일반 접근법이 존재 | 슬라이드 22-24 |
| AI Task = Domain + Problem Class | 예: Text/Image/Video/Chart/Table x Classification/Generation/QA/()-to-Text/Text-to-() | 슬라이드 27 |
| Domain Metric | 특정 분야의 실세계 맥락에서 AI가 의미 있는 결과를 얼마나 달성했는가(~ 응용 과업에 얼마나 "useful"한가) | 슬라이드 31 |
| AI Metric | AI가 계산 과업을 얼마나 잘 수행하는가(~ "task"를 얼마나 잘하는가) | 슬라이드 31 |
| Benchmark | Evaluation dataset + Metric + Comparable values | 슬라이드 38 |
| AI Model | AI가 입력에서 출력을 만들기 위해 계산할 수 있는 **함수의 클래스**. 파라미터가 많을수록 표현력(expressivity)이 큼 | 슬라이드 49, 전사본 |
| Training | 훈련 데이터에 가장 "맞는" 파라미터를 찾는 것(loss 최소화) | 슬라이드 50 |
| Gradient descent | 닫힌 형태 해가 없거나 계산 불가할 때 '가장 가파른 내리막 방향'으로 반복해 내려가는 학습 | 슬라이드 51 |
| Overfitting | 학습 데이터에는 loss가 낮지만 평가/테스트 데이터에는 일반화되지 않음 | 슬라이드 52 |
| Regularization | 표현력 높은 모델에서 데이터가 부족할 때 과적합을 줄이는 기법(상세는 생략) | 슬라이드 53, 전사본 |
| Fine-tuning | 같은 유형의 AI task로 사전학습된 모델을 가져와 상위층만 학습 | 슬라이드 60 |
| Emergent abilities | 매우 큰 데이터를 매우 큰 모델에 넣으면 나타나는, 더 작은 규모에서는 없던 능력(Wei et al. 2022 인용) | 슬라이드 64 |
| Zero-shot / Few-shot | 예시 0개/소수로 LLM이 과업 수행 | 슬라이드 67 |
| Chain-of-Thought (CoT) | 큰 과업을 작은 단계로 쪼개(슬라이드: 종종 사람이) LLM이 step-by-step로 풀게 함 | 슬라이드 67 |
| RAG | 원문을 '조각낸' DB로 저장하고 관련 부분을 프롬프트에 삽입해 LLM이 '찾아보게' 함 | 슬라이드 67 |
| Supervised / Unsupervised / Semi-supervised data | 각 데이터에 레이블이 있음 / 없음(클러스터링이 핵심 방법) / 일부만 있음 | 슬라이드 71-72 |
| Reinforcement Learning | 행동을 취해 reward/penalty를 관찰. 'good-ness' 상태를 사전에 정의해야 함 | 슬라이드 73 |

---

## 2. 단계별 설명

### 2.1 도입: Week 2 회고와 "교수는 AI를 어떻게 쓰는가" (슬라이드 2-11) — 전사본 있음
- Week 2 회고는 02장 참조.
- **교수의 일상 사용(전사본+슬라이드 7, 10, 11)**: 연구 과정(적절한 단어/구절 선택, "분명히 이런 얘기를 하는 논문이 있을 것"이라 논문 검색, 빠른 시스템 프로토타이핑/바이브 코딩), 수업 준비(OOP 4 pillars에서 빠진 내용 점검, 더 좋은 예시 찾기, 개념 그림), 특별한 사용(친구에게 줄 "파인애플 피하기" 선물 게임, 누구 그림/논리가 나은지 판단). 교수 자신은 "LLM을 아주 좋아하지는 않아서 많이 쓰지 않는다"고 밝힘.
- **오남용 사례(학생들)와 '왜 잘못인가'** — 시험 서술형에 쓰기 좋은 사례
  1. 사용자 연구에서 LLM에 피험자 "모니터링"을 시킴: 영상 전체를 LLM이 계속 분석해 비용 폭증(전사본: 분당 약 2달러 소진). 실제로 필요한 것은 클릭 횟수 같은 카운팅. **결론: 무엇을 모니터링할지 정해져 있으면 deterministic code가 "더 쉽고 통제 가능"** (슬라이드 8).
  2. 통계 분석: Claude가 검정 코드를 "처음부터 직접 작성". 이미 검증된 라이브러리(예: Python)가 한 줄로 있으니 "Just use them!" (검증하려는 목적이 아니라면).
  3. BibTeX 생성/정리: 제목을 약어(예: LLM)로 바꾸거나 저자를 누락. **Why**: LLM은 next-word prediction이므로 hallucination이 들어감(전사본).
  4. 논문 그림 생성: 환각된 구성요소 -> "double/triple checking" 필요.
- **Why 이 사례를 HCI 수업에서 다루는가**: LLM을 쓸 것인가 아닌가의 판단, 비용·통제·검증 책임이라는 "사용자(연구자) 쪽 설계 판단"이 AI 활용의 핵심임을 보여 준다.

### 2.2 AI의 정의와 기본 도식 (슬라이드 17-18, 전사본)
정의에서 뽑는 요소: (1) 환경을 지각(perceive) -> Input, (2) 학습과 지능을 사용 -> Model, (3) 행동을 취함 -> Output, (4) 정의된 목표 달성 극대화 -> Target.
교수: 오늘은 이 도식의 **왼쪽(Target)부터 오른쪽으로** 설명. Target은 크게 **Task**와 그 성공을 재는 **Metric**.

### 2.3 Task: 두 레벨 (슬라이드 22-29)

| Application-Level Task | AI Task | 비고 |
|---|---|---|
| 결함 제품 식별(예: 디스플레이 고장 탐지) | Binary classification (이미지 기반) | 많은 경우 둘이 같다 |
| 쐐기문자(cuneiform) 번역(수메르어, 아카드어, 엘람어 등) | OCR + Classification(어느 언어인지) + Translation | 1:N 대응(전사본: 3개의 AI task가 섞임) |
| 차트 alt-text 생성(시각장애인용) | Chart-to-text | |

- **차이**: Application-level은 "AI로 풀려는 큰 문제, 도메인 특수 컨텍스트 고려, 일반 해법을 이 문제에 맞게 적응". AI task는 "일반 문제 클래스, 일반 접근법 존재". 전사본 예: 이미지 기반 binary classification은 널리 쓰이지만, 모니터 픽셀 결함을 잡는다면 그에 특화된 알고리즘을 찾아야 한다.
- **현업 마찰(슬라이드 25, 전사본)**: 비(非)AI 엔지니어(도메인 전문가, 사용자)는 application-level task로, AI 엔지니어는 AI task로 말한다 -> "occasionally a point of friction and miscommunication". 교수 연구(AINeedsPlanner)에서도 본 현상이며 "잘 navigation해야 하는 부분".
- **AI Task 분류 예**: Papers with Code(지금은 사라진 사이트, 후속 페이지가 있음)의 분류표. Domain 예: Text, Image, Video, Chart, Table. Problem class 예: Classification, Regression, Generation, Detection, QA(슬라이드 28), ()-to-Text, Text-to-(). 전사본 예: 텍스트 분류(감정), 텍스트 생성(LLM), 텍스트 QA(위키피디아), 이미지 감정 분류, 이미지 생성, 이미지 속 사람 수 세기.
- **Problem class 구체 예(슬라이드 28, 전사본)**: Classification(손글씨 1/2), Regression, Detection(이미지에 사람이 있는지+어디 있는지; 텍스트에서 "연세대학교"라는 entity 탐지), QA(이미지에 대한 "몇 명?" 질문, 글에 대한 "트럼프 전임 대통령은?"), Generation(이미지/차트/텍스트).
- **AI task의 분화(슬라이드 29, 전사본)**: Image QA 모델("날씨가 어떤가")이 차트 QA("가장 높은 막대의 값은?")에서 잘 작동하지 않는다는 점이 DVQA(Kafle et al., CVPR 2018)에서 드러나 **Chart QA**라는 세부 task로 분화. **Why**: 차트에서는 색상 같은 시각 요소가 값/범주와 매핑되어 색을 바꾸면 의미가 바뀌지만, 자연 이미지의 가방 색은 대개 큰 의미가 없다(전사본의 설명, 서술 일부 불확실). 따라서 AI task는 시간이 지나며 더 구체적으로 분화된다.

### 2.4 Metric: 두 레벨 (슬라이드 31-40)

| 예시 | Task | Domain Metric | AI Metric |
|---|---|---|---|
| 암세포 탐지 보조(MRI에서 의심 부위 표시, 방사선과 의사 사용) | Cancer cell detection | Time taken per scan(스캔당 시간) | Recall (True positives / All cancers) |
| 부적합 광고로 불만인 웹사이트 사용자 | Advertisement (document) ranking / recommendation | User satisfaction, Click-through rate | Precision@K (Relevant ads in top K / K) 등 |

- **Domain metric**: 사용자, 도메인, AI 응용의 목적 이해가 필요(측정 방법은 슬라이드 34에서 "next week", 즉 Week 4의 User study로 이어진다고 안내). **AI metric**: 기본 AI task의 성격에 따라 결정.
- **둘은 상관은 있으나 일치하지는 않는 경우가 많다**(전사본).
- **Commonly used AI metrics (슬라이드 35-37)**

| Task | Metrics |
|---|---|
| Classification | Accuracy = correct / all; Precision = TP/(TP+FP); Recall = TP/(TP+FN); F1 = harmonic mean of precision & recall |
| Regression | (Root) Mean Squared Error, Mean Absolute Error, R^2 |
| Detection | Intersection-over-Union(IoU), Mean Average Precision(mAP), Precision/Recall |
| QA | 정답 있음: Accuracy, Exact Match, Token-level F1 / 개방형: ROUGE/BLEU 등 |
| Generation | 텍스트: BLEU/ROUGE 등 / 그 외: **Human evaluation!** |

- **Precision vs Recall 선택(슬라이드 38 + 전사본)**: 범죄자 탐지에서 무고한 사람을 범인으로 판단하면 큰 문제 -> **precision**이 중요. 암 환자 탐지에서 암 있는 사람을 없다고 하면 큰 문제, 없는 사람을 있다고 해도 재검사로 해결 -> **recall**이 중요. **Why**: 오류의 비용이 비대칭이므로 어느 쪽 오류가 더 해로운지에 따라 가중치가 달라진다.
- **Benchmark(슬라이드 38)**: 평가 데이터셋 + metric + 비교 가능한 값이 있어 기대 수준을 세팅할 수 있다. 태스크가 특수하면 별도 평가 데이터셋을 모아야 한다.
- **의사소통 마찰(슬라이드 39, 전사본)**: 도메인 전문가는 domain metric으로 말하고, AI 엔지니어는 AI metric으로 말하며, 비전문가는 mAP나 IoU 같은 것을 이해하기 어려워 한 단계 해석이 필요하다.
- **HCI 시스템 논문 평가 구조(슬라이드 40)**: 'technical evaluation (AI metric)'과 'user study (domain metric)'를 함께 보고 -> "Does it do what it is supposed to do?" / "Does it have the claimed effect?" 전사본: 기술적 부분을 정확도로 계산하고, 의도한 효과가 있는지 확인하려고 user study를 돌린다. **이 구조는 Week 4에서 그대로 이어진다.**

### 2.5 Input / Output (슬라이드 42-47)
- Modality: Structured/Tabular/Feature(예: 생산 데이터 ID, Temp, Humid), Natural Language(Text/Voice -> NLP), Image/Video, Audio(-> Computer Vision 등), **Multimodal**("사진 속 날씨가 어때?", 손가락으로 가리키며 "저게 뭐야?").
- 전사본: 멀티모달은 제스처, 이미지, 자연어 표현을 결합한 입력/출력. 이미지 이해와 생성 모두 Computer Vision 기법과 관련.
- **핵심 포인트(슬라이드 47)**: 입출력은 사람이 AI와 "interact"하는 방식이며, **어떻게 입출력하는지가 정말 중요**하다. 모달리티마다 특성이 다르다. 전사본: 사람이 인지하는 특성이 바뀌며, 6주차 전후 강의에서 더 깊게 다룰 예정(Segment 3, Input/Output considerations).

### 2.6 AI Model (슬라이드 48-68)
**(1) 모델 = 함수의 클래스**
- 파라미터 2개(y = ax + b)에서 시작해 파라미터가 늘수록 표현할 수 있는 함수가 풍부해진다(전사본: 파라미터 수와 표현력의 관계; 요즘 "12B 모델"은 120억 파라미터).
**(2) 훈련**
- loss가 낮아지는 파라미터를 찾는다. 선형회귀처럼 닫힌 형태 해가 있으면 즉시 계산, 대부분은 gradient descent 반복(전사본: 로스 곡면의 바닥으로 가장 가파른 방향으로 내려감) -> 그래서 **시간과 GPU 자원이 많이 든다**.
**(3) 일반화와 과적합**
- 훈련 후 평가/테스트 데이터로 검증. 과적합 = 훈련 loss는 낮고 테스트 성능은 나쁨. 표현력이 큰 모델은 더 많은 데이터가 필요(자유도 비유)하거나 regularization을 써야 한다. 거꾸로 **데이터가 많아지면 더 표현력 높은 모델 사용이 가능** -> 현대 LLM이 가능해진 배경(전사본).

**세 가지 모델군 비교 (슬라이드 54-68)**

| | Traditional Models | (Deep) Neural Networks | Large Language Models |
|---|---|---|---|
| 표현력 | 제한적 | 매우 높음 | 매우 매우 높음 |
| 훈련 비용 | 계산상 저렴, 닫힌 형태 해가 있기도 | 비쌈(GPU, hyperparameter 시도) | 개인 수준에서 훈련 불가능 |
| 데이터 요구 | 많지 않아도 됨 | 많이 필요 | 아주 아주 많이 필요 |
| 특징 추출 | **사람이 의미 있는 feature를 정하고** 훈련이 weight를 결정 | 뉴런이 feature를 자동으로 학습(사람이 지정 불필요) | emergent abilities, 다양한 과업에 일반화 |
| 사용 방법 | 직접 훈련 | 처음부터 훈련하기보다 사전학습 모델을 **fine-tune** (하위층 freeze, 상위층 학습) | 훈련 대신 **prompting**(zero-shot/few-shot, CoT, RAG) |
| 예 | SVD(전사본: Netflix Prize 같은 추천), SVM(전사본: 두 집단 사이 간격을 최대로 하는 선) | CNN(이미지/체적 데이터), RNN(텍스트/순차 데이터) | multimodal LLM(이미지 입출력) |

- **Traditional**: 전사본 예 - 아이스크림 판매에서 날씨가 중요하니 날씨 feature에 weight를 더 준다. 사람이 중요한 feature를 먼저 뽑는 것이 사람의 역할.
- **Neural network**: 이름은 뇌의 뉴런에서. 각 엣지의 weight가 파라미터. 전사본: 이미지 분류에서 첫 층은 가로/세로 선을 잡고 위층으로 갈수록 형태를 잡는 식으로 feature를 자동 습득. **Fine-tuning의 Why(전사본)**: 하위층(엣지 판단 같은 기본 역할)은 고정(freeze)하고 상위 문제 특화 층만 학습하여 계산을 아낀다.
- **LLM**: 전사본 - "물 분자 하나의 특성과 물 한 컵의 특성이 다르듯" 데이터/규모가 커질 때 성질이 바뀐다(emergent). 데이터에 따라 선형적으로 오르다 어느 지점에서 급상승. 그래서 거대 신경망에 거대 데이터를 넣게 되었고, 요즘은 멀티모달도 가능. 사람은 훈련이 아닌 prompting으로 쓴다.
- **LLM 기법 정의**: 위 2.1 표 참조. 전사본 보충: zero-shot = 예시 없이 바로 질문, few-shot = 몇 개 예시를 주고 이어서 답하게 함, CoT = 문제를 나누어 단계별로 제시, RAG = 소스 문서에서만 답을 하게 하고 싶을 때 잘 쪼개서 주고 정보를 찾게 함.
- (일) 참고: 현대 LLM의 기반 아키텍처는 Transformer이며 슬라이드는 CNN/RNN만 예시로 든다. 슬라이드에 없는 내용이므로 시험에서 강의 내용으로 단정하지 말 것.

**"덜 유능한 모델로 되돌아가는 이유?" (슬라이드 68, 전사본) — 교수가 학생에게 던진 질문**
- 슬라이드의 세 축: More control / Greater interpretability / Greater capability.
- 전사본 답변: (a) 비용, (b) **시간/지연**: 예를 들어 차가 움직이는 중에 충돌하거나 브레이크를 밟아야 하는 실시간 상황에서는 LLM이 추론할 시간이 없음, (c) **제어와 해석**: LLM은 조정이 어렵고 "왜 이런 결과가 나왔는가"를 알아야 할 때는 더 단순한 모델이 낫다. 단순 모델은 "날씨에 0.7을 줬네"처럼 weight를 보고 해석하고 직접 조정할 수 있는 반면, 중간 층의 값은 해석이 어렵고 AI가 "블랙박스"라는 이야기가 나왔다.
- **정리**: Traditional 쪽으로 갈수록 해석 가능성과 통제가 커지고, LLM 쪽으로 갈수록 capability가 커진다. **해석/제어가 필요하면 전자, capability가 필요하면 후자.**

### 2.7 Data (슬라이드 69-73)
- **데이터 = 모델이 세상을 "보는 법"을 배우는 재료**. 예: 1960년대 Hubel & Wiesel 실험(전사본: 세로 줄무늬만 있는 방에서 자란 새끼 고양이는 가로선 인식을 학습하지 못함). 그래서 우리는 데이터로 train, validate, test를 한다.
- **Supervised**: 각 데이터에 레이블(예: 강아지/고양이, 감자 길이·무게+종류). **Unsupervised**: 데이터 위치만 있고 레이블이 없음(예: 레이블 지운 MNIST), 클러스터링이 핵심 방법. **Semi-supervised**: 일부만 레이블.
- **Reinforcement learning(참고)**: 행동의 reward/penalty로 학습(예: 막대 로봇이 앞으로 달리게 하기, 넘어질 때 penalty, 이동 거리에 reward). 중요한 제한: **좋은 상태를 사전에 정의해야 함**. 전사본: 오델로(보드게임) 같은 곳에서 좋은/나쁜 위치에 점수를 주는 식, AlphaGo도 RL로 학습.

### 2.8 요약 (슬라이드 74-76, 전사본)
AI = 목표(Task+Metric)를 가지고 모델을 학습시켜 Input이 Target에 해당하는 Output이 되도록 하는 것. 오늘은 task/metric, 모델, 데이터 분류를 가볍게 다뤘다. 생략: Diffusion, GAN, 다양한 학습/지식 전이 방법. 관심 있으면 별도 AI 수업 수강.

---

## 3. 프레임워크와 사용 시점
1. **Input-Model-Output-Target 도식**: AI 시스템을 분해해 어떤 구성요소가 문제인지 진단할 때.
2. **2x2 (Task x Metric) x (Application/Domain vs AI)**: 도메인 전문가와 AI 엔지니어의 용어 불일치를 해소하고, 평가를 이중(기술 평가 + 사용자 평가)으로 설계할 때. 이것이 Week 4의 Technical evaluation vs User study로 이어진다.
3. **모델 선택 축(capability vs control/interpretability, + 비용, 지연)**: 실시간, 설명 가능성, 비용이 중요한 상황에서 모델 종류를 고를 때.
4. **Precision vs Recall 선택(오류 비용 비대칭)**: 암 진단 vs 범죄 탐지 같은 사례를 서술할 때.
5. **LLM 활용 판단**: 규칙이 명확하고 검증된 도구가 있으면 deterministic code/library를 쓰고, 인용·그림 같은 산출물은 double/triple check.

## 4. 교수 강조점(요약)
- "AI task와 application-level task, AI metric과 domain metric은 서로 다른 레벨이며 이 불일치가 협업의 마찰 지점이다."
- 입출력 방식은 사람의 상호작용을 규정하므로 "정말로 중요하다"(슬라이드 47).
- 개인이 LLM을 훈련하기보다는 prompting한다. 신경망도 처음부터 훈련하기보다 fine-tune.
- 더 유능한 모델이 항상 정답이 아니다(통제, 해석, 지연, 비용).
- LLM 오남용 사례: 모니터링, 통계 코드, BibTeX, 그림 환각 -> 검증 필수.
- 이 강의는 의도적으로 얕고 빠름. 더 깊은 것은 별도 AI 수업.

## 5. 유의사항 / 갭
- 전사본의 일부 용어가 오인식(예: "쐐기 문자" = cuneiform으로 확정, "SPD"는 SVD로 추정). 수치(10의 20 몇 승 데이터 등)는 전사 불확실로 인용하지 않았다.
- 슬라이드 2-6의 이미지, 슬라이드 61-62의 그림 설명은 텍스트가 없어 판독하지 않음.
