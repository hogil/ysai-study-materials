# 03. Week 3 — AI/LLM 기초 (AI Crash Course) [v2]

> 출처: `Week3/Lecture 3.pdf`(78장) + `Week3/week3_lecture_transcript.md`(55분 14초, CLOVA 자동전사, 오인식 다수). 전사본은 내용 기준으로 슬라이드와 매칭했다(회고 = 2-11, 정의 = 17-18, Task = 22-29, Metric = 31-40, Input/Output = 42-47, Model = 48-68, Data = 69-73, 요약 = 74-77, 보충 = 78).
> 태그: **태그 없음 = 강의/슬라이드/전사본**, **(일) = 일반 지식 또는 입문자용 내 해설**. "쉬운 정의/왜 필요한가/작동 순서/예시/헷갈리는 점" 블록은 별표시가 없어도 대체로 (일)이다. 강의 사실에는 슬라이드 번호를 붙였다.
> 교수 전제(슬라이드 13-14): 목표는 "same language"로 AI를 이야기하는 것이지 AI 전문가를 만드는 것이 아니며, "oversimplifying", "glossing over details"를 한다.
> v2 변경: M3(6주차 → Segment 3), L4-L6 정정, 구글 검색 대비 전력 언급, 슬라이드 78 보충, 그림 해설 추가.

---

## 0. 이 장의 지도

| 절 | 주제 | 슬라이드 |
|---|---|---|
| 1 | 도입: 교수의 AI 사용과 오남용 사례 | 2-11 |
| 2 | AI의 정의와 Input-Model-Output-Target 도식 | 17-20 |
| 3 | Task (응용 수준 vs AI 수준) | 22-29 |
| 4 | Metric (도메인 vs AI) 과 Precision/Recall | 31-40 |
| 5 | Input/Output (모달리티) | 42-47 |
| 6 | Model: 함수의 클래스, 훈련, 과적합, 3모델군, LLM 기법 | 48-68 |
| 7 | Data와 학습 방식 | 69-73 |
| 8 | 요약과 보충 | 74-78 |

---

## 1. 도입: 교수의 AI 사용과 오남용 사례 (슬라이드 2-11, 전사본 있음)

### 1.1 Week 2 회고
02장 8절 참조. 슬라이드 2-4는 W2 슬라이드 9-11(분포, 에너지)의 재게시, 5는 토론 결론, 6은 칠판 사진.
- 전사본 00:00에서 교수가 구글 검색은 LLM보다 훨씬 적은 전력을 쓴다고 짚은 듯하나, 배율 수치는 전사가 불확실하다. W2 슬라이드 11 그래프의 약 10배(약 2.9 vs 0.3, 판독값)를 근거로 삼는 것이 안전하다.

### 1.2 교수의 일상 사용 (전사본 + 슬라이드 7, 10, 11)
- 연구: 적절한 단어/구절 선택, "분명히 이런 얘기를 하는 논문이 있을 것"이라 논문 검색, 빠른 시스템 프로토타이핑(바이브 코딩).
- 수업 준비: OOP 4 pillars에서 빠진 내용 점검, 더 좋은 예시 찾기, 개념 그림.
- 특별한 사용: 친구에게 줄 "파인애플 피하기" 선물 게임, 누구의 그림/논리가 나은지 판단. 교수는 "LLM을 아주 좋아하지는 않아서 많이 쓰지 않는다"고 밝혔다.
- 슬라이드 10: "use it if I am convinced myself" 취지, 즉 쓰는 이유를 스스로 납득할 때만 쓴다.

### 1.3 오남용 사례와 '왜 잘못인가' (슬라이드 8-9)
슬라이드 8은 "with my students"(수업 학생), 슬라이드 9(BibTeX, 그림)는 "outside the lab"으로 표기되어 있다. 즉 **네 사례가 모두 학생 사례는 아니다**(L4 정정).

| # | 사례 | 문제 | 개선 |
|---|---|---|---|
| 1 | 사용자 연구에서 LLM에 피험자 "모니터링"을 맡김 | 영상 전체를 LLM이 계속 분석해 비용 폭증(전사본: 분당 약 2달러 소진). 실제로 필요한 것은 클릭 횟수 같은 카운팅 | 무엇을 모니터링할지 정해져 있으면 deterministic code가 "더 쉽고 통제 가능" |
| 2 | 통계 분석: Claude가 검정 코드를 처음부터 작성 | 검증된 라이브러리(예: Python)가 한 줄로 있음 | "Just use them!" (검증 목적이 아니라면) |
| 3 | BibTeX 생성/정리 | 제목을 약어로 바꾸거나 저자 누락(전사본: LLM은 next-word prediction이라 hallucination이 들어감) | 원본과 대조 |
| 4 | 논문 그림 생성 | 환각된 구성요소 | double/triple checking |

#### 쉬운 정의: deterministic code vs LLM (일)
- **Deterministic code**: 같은 입력이면 항상 같은 결과를 내는 일반 프로그램. 예: 클릭 횟수 세기.
- **LLM**: 확률적으로 다음 단어를 예측해 답을 만든다. 같은 질문에도 답이 달라질 수 있고, 그럴듯하지만 틀린 내용(hallucination)을 만들 수 있다.

#### 왜 필요한 판단인가
LLM은 "무엇이든 하는 도구"로 느껴져서, 규칙이 명확한 일에도 쓰면 비싸고, 느리고, 검증하기 어렵다.

#### 작동 순서: LLM을 쓸지 정하는 질문 (일)
1. 규칙이 명확하고 검증된 도구가 있는가 → 있으면 그 도구.
2. 틀려도 되는가/내가 검증할 수 있는가 → 아니면 쓰되 반드시 검증.
3. 비용과 지연이 감당 가능한가.

#### 예시 (일)
"설문 응답 평균 구하기"에 LLM에게 숫자를 붙여 주고 계산시키지 말고 `mean()`을 쓴다.

#### 헷갈리는 점
LLM이 코드를 대신 짜 주는 것 자체가 문제가 아니다. 문제는 **검증된 라이브러리가 있는데 굳이 처음부터 짜게 하고 검증도 안 하는 것**이다(사례 2).

#### Check yourself
Q. 사례 1의 교훈은? A. 필요한 것이 카운팅처럼 명확하면 LLM 대신 deterministic code가 더 쉽고 통제 가능하고 싸다.

---

## 2. AI의 정의와 기본 도식 (슬라이드 17-20)

### 쉬운 정의
슬라이드 17(Wikipedia, Russell & Norvig 4th ed. 인용): AI는 "기계가 환경을 인지하고, 학습과 지능을 써서 정의된 목표의 달성 확률을 최대화하는 행동을 하도록 하는 방법과 소프트웨어를 개발·연구하는 컴퓨터과학 분야"다.

### 정의에서 뽑는 4요소 → 도식
| 정의의 말 | 도식의 요소 |
|---|---|
| 환경을 지각(perceive) | Input |
| 학습과 지능을 사용 | Model |
| 행동을 취함 | Output |
| 정의된 목표 | Target |

![슬라이드 20: Tasks and Metrics - Input, Model, Output, Target](figures/w3_p20.png)

### 초보자용 그림 읽기 (슬라이드 20)
1. 오른쪽의 로봇이 **Model**(생각 말풍선)이다.
2. 주황 화살표 "Input"은 로봇에게 들어가고, 초록 화살표 "Output"은 왼쪽의 **Target**(빨간 상자, 과녁 모양)을 향한다. 출력이 목표에 얼마나 가까운가가 문제다.
3. 위의 두 질문이 Target을 둘로 쪼갠다: 왼쪽 "What are we trying to do?" = **Task**, 오른쪽 "Are we doing it well?" = **Metric**.
4. 교수는 이 도식의 **왼쪽(Target)부터 설명**한다고 했다(전사본). 즉 모델 이야기 전에 "무엇을 왜 하는가"가 먼저다.

### 왜 이렇게 설명하나 (일)
AI 이야기를 모델(ChatGPT 같은 것)부터 시작하면 "무엇을 해결하려는지"가 흐려진다. 목표를 먼저 정해야 입력, 모델, 평가를 맞출 수 있다.

### 예시 (일)
"스팸 메일 걸러내기": Input = 메일 본문, Model = 분류기, Output = 스팸/정상, Target = 스팸을 잘 거르는 것(Task = 분류, Metric = 정확도 등).

### 헷갈리는 점
- Target은 "정답 레이블"만이 아니라 "과업 + 성공 기준" 전체를 가리킨다.

### Check yourself
Q. Target을 구성하는 두 가지는? A. Task(무엇을 하려는가)와 Metric(잘하고 있는가).

---

## 3. Task: 두 레벨 (슬라이드 22-29)

### 쉬운 정의
- **Application-Level Task**: 특정 응용에서 AI로 이루려는 "큰 문제(overarching problem)". 특정 컨텍스트를 고려하며 일반 접근법의 "적응"이 자주 필요. (슬라이드 22-24)
- **AI Task**: 그 밑의 "AI 문제(underlying AI problem)". 일반적 문제 "클래스"이고 일반 접근법이 있다.

### 왜 필요한가
현업에서 비(非)AI 엔지니어(도메인 전문가, 사용자)는 application-level로, AI 엔지니어는 AI task로 말하므로 "occasionally a point of friction and miscommunication"(슬라이드 25). 교수 연구(AINeedsPlanner)에서도 확인된 현상이며 잘 navigate해야 한다.

### 대응 관계

| Application-Level Task | AI Task | 대응 |
|---|---|---|
| 결함 제품 식별(디스플레이 고장 탐지) | Binary classification (이미지 기반) | 1:1에 가깝다 |
| 쐐기문자(cuneiform) 번역(수메르어, 아카드어, 엘람어 등) | OCR + 분류(어느 언어인지) + 번역 | 1:N |
| 차트 alt-text 생성(시각장애인용) | Chart-to-text | |

- 전사본 예: 이미지 기반 binary classification은 널리 쓰이지만, 모니터 픽셀 결함을 잡는다면 그에 특화된 알고리즘을 찾아야 한다.

![슬라이드 27: AI Tasks = Domain + Problem Class](figures/w3_p27.png)

### 초보자용 그림 읽기 (슬라이드 27)
1. 문장: AI Task는 보통 "Domain" + "Problem Class"의 조합이다.
2. 왼쪽 상자(Domain, 데이터가 어떤 종류인가): Text, Image, Video, Chart, Table...
3. 오른쪽 상자(Problem Class, 무엇을 하는가): Classification, Generation, QA, ()-to-Text, Text-to-()...
4. 읽는 법: 왼쪽에서 하나, 오른쪽에서 하나를 고르면 AI Task 이름이 된다. 예: Image + Classification = 이미지 분류, Chart + QA = 차트 질의응답, Chart + ()-to-Text(Chart-to-Text) = 차트 설명 생성.

### Problem class 구체 예 (슬라이드 28, 전사본)
Classification(손글씨 1/2), Regression, Detection(이미지에 사람이 있는지+어디; 텍스트에서 "연세대학교" 같은 entity 탐지), QA(이미지에 대한 "몇 명?", 글에 대한 질문), Generation(이미지/차트/텍스트). 분류표 출처로 Papers with Code(지금은 사라진 사이트, 후속 페이지 있음)가 언급되었다.

### AI Task의 분화 (슬라이드 29)
Image QA 모델이 차트 QA("가장 높은 막대의 값은?")에서 잘 작동하지 않음이 DVQA(Kafle et al., CVPR 2018)에서 드러나 **Chart QA**라는 세부 task가 생겼다. 전사본의 이유 설명: 차트에서는 색 같은 시각 요소가 값/범주에 대응해 색을 바꾸면 의미가 바뀌지만 자연 이미지의 가방 색은 대개 큰 의미가 없다(서술 일부 불확실). 즉 AI Task는 시간이 지나며 더 구체적으로 분화된다.

### 작동 순서: 내 문제를 Task로 번역하기 (일)
1. 해결하려는 큰 문제를 한 문장으로(application-level). 2. 입력 데이터 종류를 정한다(Domain). 3. 하려는 일을 정한다(Problem Class). 4. 한 문제에 task가 여러 개면 나눈다(1:N).

### 예시 (일, 공부 앱)
"공부 앱이 학생 질문에 답한다" = application-level. AI task로는 Text QA, 필요하면 필기 사진 OCR + Text QA.

### 헷갈리는 점
- 두 task는 대체로 같은 문제를 다른 높이에서 본 것이다. 크기가 다른 것이 아니라 **추상화 수준**이 다르다.
- 항상 1:N인 것이 아니다. 결함 탐지는 1:1에 가깝다.

### 비교표

| | Application-Level Task | AI Task |
|---|---|---|
| 누가 쓰는 말 | 도메인 전문가, 사용자 | AI 엔지니어 |
| 성격 | 특정 컨텍스트의 큰 문제 | 일반 문제 클래스 |
| 해법 | 일반 접근법의 적응 필요 | 일반 접근법 존재 |
| 예 | 쐐기문자 번역 | OCR, 분류, 번역 |

### Check yourself
1. Q. 쐐기문자 번역이 1:N인 이유? A. OCR + 어느 언어인지 분류 + 번역, 여러 AI task가 합쳐지기 때문.
2. Q. Chart QA가 따로 생긴 이유? A. Image QA 모델이 차트에서 잘 작동하지 않음이 DVQA에서 드러나서.

---

## 4. Metric: 두 레벨 (슬라이드 31-40)

![슬라이드 31: Domain Metric vs AI Metric](figures/w3_p31.png)

### 초보자용 그림 읽기 (슬라이드 31)
1. 주황 상자 **Domain Metric**: "특정 분야의 실세계 맥락에서 AI가 의미 있는 결과를 얼마나 달성했는가". 아래 설명: AI가 응용 과업에 얼마나 "useful"한가.
2. 초록 상자 **AI Metric**: "AI가 계산 과업(computational task)을 얼마나 잘 수행하는가". 아래 설명: "task"를 얼마나 잘하는가.
3. 밑줄 친 말(real-world context of a specific field / computational task)이 두 지표의 핵심 차이다.

### 쉬운 정의 (일)
- Domain metric = "현장에서 도움이 되었나?" (시간 절약, 만족도)
- AI metric = "계산상 잘 맞히나?" (정확도, recall)

### 왜 둘 다 필요한가
AI metric이 좋아도 현장이 좋아지지 않을 수 있다. 둘은 상관은 있으나 일치하지는 않는 경우가 많다(전사본). 또 전사본 22:03: AI metric은 AI task를 정할 때 함께 정해지는 경우가 많다. Domain metric은 사용자, 도메인, 응용의 목적 이해가 필요하며 측정 방법은 슬라이드 34에서 "next week", 즉 Week 4의 User study로 이어진다고 안내되었다.

### 예시

| 예시 | Task | Domain Metric | AI Metric |
|---|---|---|---|
| 암세포 탐지 보조(MRI에서 의심 부위를 표시, 방사선과 의사 사용) | Cancer cell detection | Time taken per scan(스캔당 시간) | Recall (True positives / All cancers) |
| 부적합 광고에 불만인 웹사이트 사용자 | Advertisement ranking/recommendation | User satisfaction, Click-through rate | Precision@K (Relevant ads in top K / K) 등 |

### 작동 순서: 지표 정하기 (일)
1. 응용 목표를 사용자가 느끼는 말로 쓴다(domain metric 후보). 2. AI task를 정한다. 3. task 유형에 맞는 AI metric을 고른다. 4. 두 지표가 어긋날 때를 대비해 둘 다 측정한다.

### 자주 쓰는 AI metric (슬라이드 35-37)

| Task | Metrics |
|---|---|
| Classification | Accuracy = correct/all; Precision = TP/(TP+FP); Recall = TP/(TP+FN); F1 = precision과 recall의 조화평균 |
| Regression | (Root) Mean Squared Error, Mean Absolute Error, R² |
| Detection | Intersection-over-Union(IoU), Mean Average Precision(mAP), Precision/Recall |
| QA | 정답 있음: Accuracy, Exact Match, Token-level F1 / 개방형: ROUGE/BLEU 등 |
| Generation | 텍스트: BLEU/ROUGE 등 / 그 외: **Human evaluation!** |

### Precision과 Recall 쉽게 풀기 (일)
숫자 예: 암 환자 10명이 있는 100명을 검사했고 AI가 12명을 "암"이라 했다. 그중 8명이 진짜 암이다(TP = 8, FP = 4, FN = 2).
- Precision = 8/(8+4) = 약 0.67 ("암이라 한 것 중 진짜의 비율")
- Recall = 8/(8+2) = 0.8 ("진짜 암 중 찾아낸 비율")
- Accuracy = (8 + TN)/100, 여기서 TN = 100-8-4-2 = 86이므로 (8+86)/100 = 0.94.
- 교훈: 환자가 드문 데이터에서 Accuracy는 높게 나와도 Recall은 낮을 수 있다. 그래서 목적에 맞는 지표를 고른다.

| 용어 | 뜻 | 쉬운 기억법 |
|---|---|---|
| TP | AI "있다", 실제 있음 | 맞게 찾음 |
| FP | AI "있다", 실제 없음 | 헛경보 |
| FN | AI "없다", 실제 있음 | 놓침 |
| Precision | TP/(TP+FP) | 경보의 정확도 |
| Recall | TP/(TP+FN) | 놓치지 않는 정도 |

### Precision vs Recall 선택 (슬라이드 38 + 전사본)
- 범죄자 탐지: 무고한 사람을 범인으로 판단하면 큰 문제 → **precision**.
- 암 환자 탐지: 환자를 없다고 하면 큰 문제, 없는 사람을 있다고 해도 재검사로 해결 → **recall**.
- Why: 오류의 비용이 비대칭이다.

### Benchmark (슬라이드 38)
Evaluation dataset + Metric + Comparable values(비교 가능한 값). 기대 수준을 세팅할 수 있다. 태스크가 특수하면 별도 평가 데이터셋을 모아야 한다.

### 의사소통 마찰 (슬라이드 39)
도메인 전문가는 domain metric, AI 엔지니어는 AI metric으로 말한다. mAP, IoU는 비전문가가 이해하기 어려워 한 단계 해석이 필요하다.

### HCI 시스템 논문의 평가 구조 (슬라이드 40)
Technical evaluation(AI metric)과 user study(domain metric)를 함께 보고한다. "Does it do what it is supposed to do?" / "Does it have the claimed effect?" 이 구조는 Week 4에서 그대로 이어진다(04장).

### 헷갈리는 점
- Recall은 "정확도"가 아니라 "놓치지 않음"이다. 일상어의 "정확하다"와 다르다.
- Domain metric이 "더 중요하다"고 단정한 것은 아니다. 둘은 **다른 질문**에 답한다.

### 비교표

| | Domain Metric | AI Metric |
|---|---|---|
| 질문 | 응용에 얼마나 useful한가 | task를 얼마나 잘하나 |
| 예 | 스캔당 시간, 만족도, CTR | recall, precision@K, mAP |
| 누가 이해 | 도메인 전문가, 사용자 | AI 엔지니어 |
| 측정법 | 사용자 연구 등(W4) | 평가 데이터셋 + 공식 |

### Check yourself
1. Q. 범죄자 탐지에서 중요한 지표와 이유? A. Precision, 무고한 사람을 범인으로 잡는 FP가 치명적이므로.
2. Q. 위 숫자 예에서 recall은? A. 8/10 = 0.8.
3. Q. 생성 task의 평가는? A. 텍스트는 BLEU/ROUGE 등, 그 외는 Human evaluation.

---

## 5. Input / Output (슬라이드 42-47)

### 쉬운 정의
AI가 받고 내놓는 **데이터의 형태(modality)**.

| Modality | 설명/예 |
|---|---|
| Structured/Tabular/Feature | 생산 데이터 ID, Temp, Humid 같은 표 |
| Natural Language | Text/Voice, NLP |
| Image/Video | Computer Vision |
| Audio | |
| **Multimodal** | "사진 속 날씨가 어때?", 손가락으로 가리키며 "저게 뭐야?" |

### 핵심 포인트 (슬라이드 47)
입출력은 사람이 AI와 interact하는 방식이며 **어떻게 입출력하는지가 정말 중요**하다. 모달리티마다 특성이 다르고 사람이 인지하는 특성도 바뀐다(전사본). 교수가 더 깊게 다루겠다고 한 시점: W1 슬라이드 47 기준 **Segment 3(Lecture 9-10, Input/Output Considerations)**. 전사본 29:12의 "6주차였나"는 교수 본인도 불확실해 보이며 W1 구조표와 충돌하므로 신뢰하지 않는다(M3 정정).

### 왜 중요한가 (일)
입력 방식은 사용자가 "무엇을 쉽게 말할 수 있는가"를 정한다. 표로만 받으면 일반인은 쓰기 어렵고, 말로 받으면 누구나 쓸 수 있지만 모호해진다.

### 예시 (일)
지도 앱: 텍스트 검색(자연어) + 지도를 손가락으로 가리키기(제스처) + 음성 안내(출력 오디오)는 멀티모달의 예.

### 헷갈리는 점
- Multimodal은 "이미지도 다룬다"만이 아니라 **여러 형태를 결합**하는 것이다.

### Check yourself
Q. 슬라이드 47의 핵심은? A. 입출력 방식이 사람-AI interaction을 규정하므로 정말 중요하다.

---

## 6. AI Model (슬라이드 48-68)

### 6.1 모델 = 함수의 클래스
**쉬운 정의**: 입력을 출력으로 바꾸는 규칙(함수)의 "후보 집합". 파라미터(조절 가능한 숫자)가 늘수록 만들 수 있는 함수가 풍부해진다(표현력, expressivity).
- 예: y = ax + b는 파라미터 2개로 "직선"만 표현. 파라미터가 더 많으면 곡선도 표현한다. 요즘 "12B 모델"은 120억 파라미터(전사본).
- 왜 필요한가: 데이터에 맞는 규칙을 찾으려면 먼저 "어떤 모양의 규칙까지 허용할지"를 정해야 한다.

### 6.2 훈련과 gradient descent (슬라이드 50-51)
- **Training**: 훈련 데이터에 가장 "맞는" 파라미터를 찾는 것(loss 최소화).
- 닫힌 형태 해가 있으면(선형회귀) 바로 계산. 대부분은 **gradient descent**(가장 가파른 내리막 방향으로 조금씩 반복 이동).
- 작동 순서 (일): ① 파라미터를 임의로 시작 ② 현재 loss 계산 ③ loss가 가장 빨리 줄어드는 방향을 찾음 ④ 그 방향으로 조금 이동 ⑤ 반복.
- 비유 (일): 안개 낀 산에서 발밑의 경사만 보고 계곡으로 내려가기. 전사본에서는 로스 곡면의 바닥으로 가장 가파른 방향으로 내려가는 설명을 했다.
- 그래서 시간과 GPU 자원이 많이 든다.

### 6.3 일반화와 과적합 (슬라이드 52-53)
- 훈련 후 평가/테스트 데이터로 검증한다. **Overfitting** = 훈련 loss는 낮은데 테스트 성능은 나쁨.
- 표현력이 큰 모델은 더 많은 데이터가 필요(자유도 비유)하거나 **regularization**을 써야 한다(상세 생략). 거꾸로 데이터가 많아지면 더 표현력 높은 모델을 쓸 수 있어 현대 LLM이 가능해졌다(전사본).
- 예시 (일): 시험 문제를 통째로 외운 학생은 기출은 만점이지만 새 문제는 못 푼다. 이것이 과적합이다.

| | 과적합 | 좋은 일반화 |
|---|---|---|
| 훈련 loss | 매우 낮음 | 낮음 |
| 테스트 성능 | 나쁨 | 좋음 |
| 원인 | 표현력에 비해 데이터 부족 | 데이터와 모델이 균형 |

### 6.4 세 가지 모델군 (슬라이드 54-68)

![슬라이드 54: Traditional / Deep Neural Networks / LLM](figures/w3_p54.png)

**초보자용 그림 읽기 (슬라이드 54)**
1. 점선으로 세 구역: Traditional Models | (Deep) Neural Networks | Large Language Models.
2. 왼쪽: 행렬 분해 그림(M = U Σ V\*, SVD)과 두 집단 사이를 가르는 선과 간격(margin)이 보이는 그림(SVM). 단순하고 수학적으로 해석 가능한 모델.
3. 가운데: 동그라미(뉴런)와 선(가중치)이 층층이 연결된 신경망.
4. 오른쪽: ChatGPT, Gemini, Grok, Claude, DeepSeek 로고, 곧 LLM 서비스들.
5. 왼쪽에서 오른쪽으로 갈수록 모델이 크고 유능해진다(슬라이드 68 화살표와 연결).

| | Traditional Models | (Deep) Neural Networks | Large Language Models |
|---|---|---|---|
| 표현력 | 제한적 | 매우 높음 | 매우 매우 높음 |
| 훈련 비용 | 계산상 저렴, 닫힌 형태 해도 있음 | 비쌈(GPU, hyperparameter 시도) | 개인 수준에서 훈련 불가능 |
| 데이터 요구 | 많지 않아도 됨 | 많이 필요 | 아주 아주 많이 필요 |
| 특징 추출 | **사람이 의미 있는 feature를 정하고** 훈련이 weight를 결정 | 뉴런이 feature를 자동 학습 | emergent abilities, 다양한 과업에 일반화 |
| 사용 방법 | 직접 훈련 | 사전학습 모델을 **fine-tune**(하위층 freeze, 상위층 학습) | 훈련 대신 **prompting**(zero/few-shot, CoT, RAG) |
| 예 | SVD(전사본에서 "루피댄스 데이터셋 … 넷플릭스에서"처럼 들리는 추천 예. **Netflix Prize 명명은 내 추정**), SVM(두 집단 사이 간격을 최대로 하는 선) | CNN(이미지/체적 데이터), RNN(텍스트/순차 데이터) | multimodal LLM(이미지 입출력) |

- **Traditional**: 아이스크림 판매에서 날씨가 중요하니 날씨 feature에 weight를 더 준다(전사본). 사람이 중요한 feature를 먼저 뽑는다.
- **Neural network**: 이름은 뇌의 뉴런에서. 각 엣지의 weight가 파라미터. 이미지 분류에서 첫 층은 가로/세로 선을 잡고 위층으로 갈수록 형태를 잡는 식으로 feature를 자동 습득(전사본). **Fine-tuning**: 하위층(기본 역할)은 고정하고 상위 문제 특화 층만 학습해 계산을 아낀다.
- **LLM**: "물 분자 하나의 특성과 물 한 컵의 특성이 다르듯" 규모가 커지면 성질이 바뀐다(emergent abilities, Wei et al. 2022, 슬라이드 64). 사람은 훈련이 아닌 prompting으로 쓴다.
- (일) 현대 LLM의 기반 아키텍처는 Transformer다. 슬라이드는 CNN/RNN만 예시로 든다. 슬라이드에 없는 내용이므로 강의 내용으로 단정하지 않는다.

### 6.5 LLM 기법 4종 (슬라이드 67)

| 기법 | 쉬운 정의 | 왜 쓰나 | 예 (일) |
|---|---|---|---|
| Zero-shot | 예시 없이 바로 질문 | 가장 간단 | "이 문장의 감정을 말해줘" |
| Few-shot | 몇 개 예시를 주고 이어서 답하게 함 | 형식/기준을 알려 줌 | "좋다→긍정, 별로→부정, 최고다→?" |
| Chain-of-Thought (CoT) | 큰 과업을 작은 단계로 쪼개(슬라이드: 종종 사람이) step-by-step로 풀게 함 | 복잡한 문제 정확도 | "먼저 조건을 정리하고, 다음에 계산해" |
| RAG | 원문을 조각낸 DB로 저장하고 관련 부분을 프롬프트에 넣어 "찾아보게" 함 | 소스 문서에서만 답하게 | 강의 노트에서만 답하는 챗봇 |

#### 헷갈리는 점
- Fine-tuning은 모델 일부를 **다시 학습**하는 것이고, prompting은 모델은 그대로 두고 **입력만 바꾸는 것**이다.
- RAG는 모델이 새 지식을 "배우는" 것이 아니라 필요할 때 문서를 **찾아 읽게** 하는 것이다(일).

### 6.6 "덜 유능한 모델로 되돌아가는 이유?" (슬라이드 68, 전사본)

![슬라이드 68: 덜 유능한 모델로 돌아갈 것인가](figures/w3_p68.png)

**초보자용 그림 읽기 (슬라이드 68)**
1. 슬라이드 위쪽 화살표는 오른쪽에서 왼쪽: "Greater capability"(오른쪽, LLM) → "More control, Greater interpretability"(왼쪽, Traditional). 즉 왼쪽으로 갈수록 통제와 해석이, 오른쪽으로 갈수록 능력이 크다.
2. 가운데 상자의 질문 "Would we ever fall back to less capable models? Why?"가 모델 그림 위를 덮고 있다(교수가 학생에게 던진 질문).
3. 전사본의 학생 답: (a) 비용, (b) 시간/지연(차가 움직이는 중에 충돌/브레이크 판단은 LLM이 추론할 시간이 없음), (c) 제어와 해석(단순 모델은 "날씨에 0.7을 줬네"처럼 weight를 보고 해석, 조정 가능. 중간 층은 해석이 어려워 "블랙박스").
4. 정리: 해석/제어가 필요하면 전자, capability가 필요하면 후자.

#### 비교표 (일, 언제 무엇을)
| 상황 | 적합한 모델 |
|---|---|
| 실시간(자율주행 제동) | 가벼운 전통/신경망 |
| 이유 설명 필요(대출 심사) | 해석 가능한 전통 모델 |
| 다양한 자연어 과업, 빠른 시작 | LLM prompting |
| 이미지 분류, 데이터 많음 | 사전학습 신경망 fine-tune |

### Check yourself
1. Q. Fine-tuning에서 하위층을 freeze하는 이유? A. 기본 feature 역할은 유지하고 상위층만 학습해 계산을 아끼기 위해.
2. Q. LLM을 개인이 쓰는 방법은? A. 훈련이 아니라 prompting(zero/few-shot, CoT, RAG).
3. Q. 더 단순한 모델이 유리한 상황 3가지? A. 비용, 지연(실시간), 제어와 해석.

---

## 7. Data (슬라이드 69-73)

### 쉬운 정의 (일)
데이터는 모델이 세상을 "보는 법"을 배우는 재료다. 전사본 예: Hubel & Wiesel(1960년대) 실험에서 세로 줄무늬만 있는 방에서 자란 새끼 고양이는 가로선 인식을 학습하지 못했다. 그래서 train / validate / test로 나눠 쓴다.

### 학습 방식 비교 (슬라이드 71-73)

| 방식 | 데이터 | 예 | 핵심 |
|---|---|---|---|
| Supervised | 각 데이터에 레이블 | 강아지/고양이 사진, 감자 길이·무게+종류 | 레이블이 정답 |
| Unsupervised | 레이블 없음 | 레이블 지운 MNIST | 클러스터링이 핵심 방법 |
| Semi-supervised | 일부만 레이블 | | 적은 레이블 + 많은 무레이블 |
| Reinforcement Learning | 행동 후 reward/penalty | 막대 로봇이 앞으로 달리게 하기(넘어질 때 penalty, 이동 거리에 reward) | **좋은 상태를 사전에 정의해야 함** |

- 전사본: 오델로 같은 보드게임에서 좋은/나쁜 위치에 점수를 주는 식으로 RL을 설명했고 "AlphaGo도 RL로 학습"이라 했다. (일) 주석: 실제 AlphaGo는 사람 기보로 지도학습 사전학습을 병행한 뒤 RL로 강화했다(L6).

### 작동 순서 (일, 지도학습)
데이터 수집 → 레이블 달기 → train/validate/test 분할 → 훈련 → 검증으로 조정 → 테스트로 최종 평가.

### 헷갈리는 점
- Unsupervised는 "정답이 없다"는 뜻이지 "구조가 없다"는 뜻이 아니다. 클러스터링처럼 데이터의 모양을 찾는다.
- RL은 레이블이 아니라 **보상**이 신호다.

### Check yourself
Q. RL의 중요한 제한은? A. 좋은 상태를 사전에 정의해야 한다.

---

## 8. 요약과 보충 (슬라이드 74-78)
- AI = 목표(Task + Metric)를 가지고 모델을 학습시켜 Input이 Target에 해당하는 Output이 되게 하는 것. 오늘은 task/metric, 모델, 데이터 분류를 가볍게 다뤘다. 생략: Diffusion, GAN, 다양한 학습/지식 전이. 관심 있으면 별도 AI 수업.
- 슬라이드 41 Recap: Application-Level Task = 특정 응용에서 이루려는 'overarching problem', AI Task = 'underlying AI problem'; Domain Metric = 특정 분야 실세계 맥락에서 의미 있는 결과를 얼마나 달성했는가, AI Metric = 계산 과업을 얼마나 잘하는가. (3-4절 정의와 동일)
- 슬라이드 78 Supplemental Activity: LLM을 쓰는 챗봇 예시를 보고 싶으면 교수의 다른 수업(대학원 CSI 6312)용 코드베이스 `github.com/dhkim16/csi6312-crash-course-nl-vis`의 'LLM' 디렉터리를 탐색해 보라(다른 디렉터리는 데이터 시각화).

---

## 9. 프레임워크와 사용 시점
1. Input-Model-Output-Target 도식: AI 시스템을 분해해 어떤 구성요소가 문제인지 진단.
2. (Task × Metric) × (Application/Domain vs AI) 2x2: 도메인 전문가와 AI 엔지니어의 용어 불일치를 풀고 이중 평가를 설계. Week 4의 Technical evaluation vs User study로 이어진다.
3. 모델 선택 축(capability vs control/interpretability, 비용, 지연).
4. Precision vs Recall 선택(오류 비용 비대칭).
5. LLM 활용 판단: 규칙이 명확하고 검증된 도구가 있으면 deterministic code/library.

## 10. 교수 강조점
- AI task와 application task, AI metric과 domain metric은 다른 레벨이며 이 불일치가 협업의 마찰 지점.
- 입출력 방식이 상호작용을 규정한다(슬라이드 47).
- 개인은 LLM을 훈련하지 않고 prompting, 신경망도 처음부터 훈련하기보다 fine-tune.
- 더 유능한 모델이 항상 정답은 아니다(통제, 해석, 지연, 비용).
- LLM 오남용: 모니터링, 통계 코드, BibTeX, 그림 환각은 검증 필수.
- 이 강의는 의도적으로 얕고 빠르다.

## 11. 유의사항 / 갭
- 전사본의 일부 용어 오인식("쐐기 문자" = cuneiform 확정, "SPD"는 SVD로 추정). 큰 수치(10의 20 몇 승 데이터 등)는 전사 불확실로 인용하지 않았다.
- 슬라이드 61-62, 76의 그림은 텍스트가 없어 세부 해설을 하지 않았다.
