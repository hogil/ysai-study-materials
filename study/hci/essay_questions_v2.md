# HCI (Human-AI Interaction) 서술형 연습문제 [v2]

> 근거: `textbook_v2/01~04`. 각 문제는 (1) **모범답안(서술 예시)** 과 (2) **채점 루브릭(배점)** 으로 구성했다. 서술 예시는 루브릭 포인트를 문장으로 풀고 'Why'를 덧붙인 것이다.
> 주의: 이 수업은 공식적으로 시험이 없다(Week 1 슬라이드 48). 아래는 **자습용 연습문제**이며 교수가 낸 문제가 아니고, 실제 출제 형식이나 범위에 대한 어떤 예측도 하지 않는다.
> 태그: (일) = 강의 외 일반 지식. 태그 없음 = 강의 근거. Week 2와 Week 4는 전사본이 없어 슬라이드 기준이다.
> 배점: 각 문제 10점 기준(루브릭 합 10). 자기 채점 시 부분 점수는 0.5점 단위.

---

## Part A. Week 1 — Introduction

### A1. Input-System-Output 도식으로 사람-AI 경계의 변화를 단계별로 설명하고, 왜 경계가 사라지지 않는지 논하라.
**모범답안**: 사람-AI 경계는 사람이 시스템에 직접 개입해야 하는 지점이다. 옛날에는 사람이 곧 계산기였다(Computers, 1936). 덜 유능한 기계 단계에서는 입력을 machine-computable bits로 쪼개 주어야 했고 출력은 사람이 해석(sensemaking)해야 했다(펀치카드). 더 유능한 기계 I 단계에서는 내부 세부가 encapsulation되어 자연어로 질문하고 표/그림 출력을 받는다(ChatGPT). 더 유능한 기계 II 단계에서는 사람이 입력하면 AI가 수행하고 사람이 확인/수정해 다시 AI로 가는 Human-in-the-loop 협업이 된다(코딩 어시스턴트). 변화의 핵심은 interaction 지점이 기계에 가까운 곳에서 사람에 가까운 곳으로 이동했다는 것이다. 그러나 AI만의 사회가 되지 않는 한 사람이 있으므로 경계는 사라지지 않고 이동/복잡화할 뿐이며, 따라서 새 연구 주제가 계속 생기고 사람에 대한 fundamentals는 유지된다.

| 루브릭 | 점수 |
|---|---|
| 네 단계(사람 계산 → 덜 유능 → 더 유능 I → 더 유능 II)를 순서대로 | 3 |
| 경계 이동 방향(기계 쪽 → 사람 쪽)과 encapsulation 설명 | 2 |
| 경계가 존속하는 이유(AI만의 사회가 아닌 한 존재, 이동/복잡화) | 2 |
| 구체 예(펀치카드 vs ChatGPT, 코딩 협업 루프) | 2 |
| 결론: 항상 새 연구 가능, 사람 fundamentals 유지 | 1 |

### A2. Clippy, Siri/Bixby, Tay 사례를 비교하여 "사람을 고려하지 않은 AI 도구"가 실패하는 유형을 분류하라.
**모범답안**: Clippy(MS Word, 1997)는 사용자 니즈를 반영하지 못해 방해가 되었고 Smithsonian Magazine(2007)은 "one of the worst software design blunders", Time(2010)은 최악의 발명 3위로 꼽았다. Siri/Bixby는 기능이 있어도 사용 빈도와 맥락이 제한적이어서(휴대폰 찾기, 운전 중 전화 정도) 채택이 낮았고 실패라기보다 한계 사례다. Tay(2016)는 사용자와 상호작용하며 학습하는 봇이었는데 사용자가 부적절한 언어를 가르쳤고 안전장치가 부족했다. 이를 (일) 방식으로 유용성/방해, 채택·맥락 불일치, 악용·안전 부재로 분류할 수 있다. 공통 결론은 대상 사용자의 이해와 참여다.

| 루브릭 | 점수 |
|---|---|
| 세 사례의 사실(연도, 평가, 내용) | 3 |
| 각 사례의 실패 원인 구분 | 3 |
| 분류 틀 제시(강의가 아니라 (일) 정리임을 밝히면 +0.5) | 2 |
| 공통 결론(사용자 이해/참여) | 2 |

### A3. AI 응용 개발에서 AI 전문가와 클라이언트의 협업이 왜 어려운지, 강의가 제시한 해결 방향과 함께 서술하라.
**모범답안**: 클라이언트는 application-level task와 domain metric으로, AI 전문가는 AI task와 AI metric으로 말하므로 용어와 관점이 어긋난다. AI 전문가는 데이터 접근 정책, 클라이언트가 진짜 원하는 것, 도메인에서의 성공/실패 판단 기준을 알아야 한다. AINeedsPlanner(Kim et al., DIS 2024)는 3단계(Phase 1 클라이언트 측 계획: 목표/기대/자원 → Phase 2 클라이언트가 AI 전문가에게 정보 전달 → Phase 3 AI 전문가의 기술적 접근 준비)와 고려사항 지도(Dataset, Model Needs, Defining Success 등 8개 범주)로 이를 구조화한다. 결론은 대상 사용자를 이해하고 참여시키는 것이 중요하다는 것이다(슬라이드 30).

| 루브릭 | 점수 |
|---|---|
| 어려움의 원인(관점/용어 불일치, 도메인 지식 필요) | 3 |
| AINeedsPlanner와 3단계 도식 | 3 |
| 고려사항 범주(Dataset, Defining Success 등) 최소 2개 | 1 |
| Week 3 task/metric 불일치와의 연결 | 2 |
| 결론(사용자 이해/참여) | 1 |

### A4. 이 수업의 LLM/협업 정책과 그 배경(hidden LLM instruction incident)을 설명하고, HCI 연구 윤리와 어떻게 연결되는지 논하라.
**모범답안**: 협업과 LLM 사용은 학습에 도움이 되면 장려하지만 협업자와 협업 방식, LLM 사용과 정확한 사용 방식을 반드시 선언해야 하며 기준은 ACM CHI의 LLM 정책이다. 배경: Nikkei 보도에 따르면 논문에 AI 심사자가 좋은 점수를 주도록 유도하는 숨은 프롬프트(흰 글씨 등)가 17편에서 발견되었고 제1저자 소속이 와세다, KAIST, 베이징대, 싱가포르국립대, 워싱턴대, 컬럼비아대 등 14개 기관이었다. 교수는 "NOT A JOKE"라고 강조했다. (일) 연결: 투명성, 저자의 책임, 심사 공정성이 연구 윤리의 기본이다. 부정행위는 F이며 가담자도 동일하다(슬라이드 68). 과제는 discussion guide라 제출 여부 중심으로 채점되며 무작위 샘플링으로 품질을 확인한다.

| 루브릭 | 점수 |
|---|---|
| 선언 의무(협업자+방식, LLM+방식)와 CHI 기준 | 3 |
| 사건의 사실(17편, 14개 기관, 숨은 프롬프트) | 3 |
| 윤리 연결(투명성, 책임, 심사 공정성) (일) | 2 |
| 수업 내 결과(부정행위 F 등) 또는 과제 채점과 연결 | 2 |

### A5. 이 수업의 구성(Segment 1-4, 프로젝트 3요소)과 "시험 없음"의 설계 의도를 설명하라.
**모범답안**: 구성은 Intro(1-2), Segment 1 Crash Courses(3-5), Segment 2 Collaboration/Interaction Basics(6-7), Final Project Discussion(8, 필수), Segment 3 Input/Output Considerations(9-10), Segment 4 Simulating Humans and Persona(11-12), Conclusion(13), Final Presentations & Demos(14-15, 필수)다. 프로젝트의 3요소는 사용자 니즈 이해, 사람을 고려한 AI 응용 개발, 사용자 평가다. 시험이 없는 이유는 "Ability to apply knowledge (projects) >> Ability to retrieve knowledge (exams)"이며, 전사본에서 사람과 관련된 부분은 체험해 보지 않으면 모르는 것이 있어 실습 중심으로 설계했다. 평가는 Assignments 30(제출 중심, 무작위 최대 10개 샘플링해 0 또는 50%, 지각 불가, 동일 가중치), Project 60(Proposal 10, Presentation 25, Demo 25, 5점 간격), Attendance 10(5분 이상 지각 -1, 1시간 이상 -3, 허용 결석 1회, 지각 2회 = 결석 1회, 공식 기록 1/3 이상 결석 F)이며 성적은 위로만 curve한다.

| 루브릭 | 점수 |
|---|---|
| Segment 구조와 필수 참석 주차 | 2 |
| 프로젝트 3요소 | 2 |
| 시험 없음의 이유(슬라이드 48 + 체험 필요) | 2 |
| 배점 30/60/10과 세부(프로젝트 10/25/25, 5점 간격) | 2 |
| 과제 채점 규칙 또는 출석 규칙 중 하나 이상 상세 | 2 |

### A6 (신규). 출석 제도의 두 갈래(Reported / Graded)와 사유 신고 규칙을 설명하라.
**모범답안**: 출석은 Reported attendance(학과/정부 보고용 공식 기록, "1/3 이상 결석 = F" 기준)와 Graded attendance(성적용)가 있고 대부분 같다. 성적용 감점은 5분 이상 지각 -1점, 1시간 이상 -3점. 첫 수업 불참은 공식 결석이지만 성적 감점 없음. 허용 결석 1회, 지각 2회 = 결석 1회, 단 프로젝트 관련 필수 수업은 제외. 예측 가능한 사유는 이틀 전 11:59pm KST까지 신고(군 훈련 예외, 사전 통보 권장), 예측 불가 사유는 인지 즉시 보고. 전사본에서는 11:55로 들리지만 슬라이드 11:59를 따른다. 출석 부정은 학술 부정행위로 F다.

| 루브릭 | 점수 |
|---|---|
| 두 갈래 기록의 용도 | 3 |
| 감점/허용 규칙 수치 | 3 |
| 예외(첫 수업, 필수 수업)와 신고 기한 | 3 |
| 출석 부정 처벌 | 1 |

---

## Part B. Week 2 — How We Use AI (슬라이드 전용)

### B1 (수정). "대부분의 일상 과업에는 초고성능 AI가 필요 없다"는 주장의 근거와 한계를 논하라.
**모범답안**: 근거는 Chatterji et al.(NBER 2025)의 사용 분포다. Practical Guidance 28.3%(Tutoring or Teaching 10.2, How To Advice 8.5), Seeking Information 21.3%(Specific Info 18.3), Self-Expression 4.3%, Multimedia 6.0% 등 정보 검색, 조언, 일상 대화형 과업이 큰 비중이고 교수는 "GPT-3 could already do it"이라고 했다. 또 큰 모델은 에너지를 많이 쓴다. 슬라이드의 개략적 추정은 2.6B queries/day × 40 Wh ≈ 100 GWh이고, De Vries 그래프에서 ChatGPT 질의는 구글 검색의 약 10배(판독값 2.9 vs 0.3)다. 한계: 같은 차트에서 **Writing 28.1%**(Edit or Critique Provided Text 10.6, Personal Writing 8.0, Translation 4.5, Argument or Summary 3.6, Fiction 1.4)와 **Technical Help 7.5%**(Programming 4.2, Math 3.0, Data Analysis 0.4)는 업무/학업성 과업이라 더 유능한 모델이 필요한 영역이다. Week 3 회고에서 학생들이 생각보다 높은 수준의 업무를 LLM과 하고 있으며 intent capturing, 멀티모달리티, 컨텍스트, 개인화, 플래닝/아이디에이션, 책임 소재에서 아직 부족하다고 정리되었다. 또 분포는 "무엇에 쓰는가"이지 난이도가 아니므로 비중이 곧 난이도를 뜻하지 않는다. 결론은 양쪽 모두이며 2-track으로 이어진다.

| 루브릭 | 점수 |
|---|---|
| 사용 분포 근거: 최소 2개 대분류 수치(Practical Guidance 28.3, Seeking Information 21.3 등) | 2 |
| 교수 코멘트(GPT-3로도 가능)와 에너지 근거(불확실성 표기) | 2 |
| 한계 1: Writing 28.1%, Technical Help 7.5% 등 업무성 과업 | 2 |
| 한계 2: W3 회고의 미흡점(intent capturing 등 2개 이상) | 2 |
| 비중 ≠ 난이도 같은 해석상의 주의 | 1 |
| 결론(양쪽 모두, 2-track) | 1 |

### B2. 교수가 제안한 2-track 해법을 설명하고, 이것이 HCI 연구의 필요성과 어떻게 이어지는지 논하라.
**모범답안**: Track 1은 업무/연구처럼 필요한 곳에서 더 유능한 AI를 계속 개발한다. Track 2는 일상적·저위험 범용 과업에서 모델 능력 경쟁이 아니라 Interactions/Applications로 초점을 옮기는 것이다. 슬라이드 13은 이를 "Personal thought"로 표기해 교수의 개인 의견임을 밝힌다. HCI와의 연결: 일상 과업에서는 모델 성능이 아니라 사용자가 어떻게 상호작용하고 어떤 응용으로 제공되는가가 가치를 만든다. 이것이 이 수업의 정당성이다.

| 루브릭 | 점수 |
|---|---|
| 두 트랙의 정의 | 4 |
| "개인 의견"임을 명시 | 1 |
| 사용 분포/에너지 근거와의 연결 | 2 |
| HCI 연결(상호작용/응용 설계) | 3 |

### B3. 슬라이드의 에너지 추정(100 GWh vs 100만 가구)을 비판적으로 검토하라.
**모범답안**: 입력은 2.6B × 40 Wh ≈ 104 GWh이며 이는 하루 기준이다. 미국 가구 연 소비를 대략 10 MWh대로 보면 100 GWh는 약 1만 가구의 1년치이고, 하루 104 GWh를 1년으로 환산해야(약 38 TWh) 수백만 가구분에 이른다. 슬라이드의 "100만 가구/년"은 단위(일 vs 연)와 비교 기준이 모호한 어림이다. 또 40 Wh는 GPT-5 중간 규모 응답의 "최대" 추정(연구소 추정, GPT-4의 최대 8배)이고 De Vries 그래프(ChatGPT 약 2.9)와는 출처와 단위 기준이 달라 섞어 쓰면 안 된다. 슬라이드도 "very roughly"라고 적었다. 해석 시 불확실성을 표기한다. (이 문제는 비판적 사고 연습이며 가구 수치는 (일).)

| 루브릭 | 점수 |
|---|---|
| 계산 재현(104 GWh, 하루 기준) | 2 |
| 단위/기준 모호성 지적과 (일) 환산 | 3 |
| "최대" 추정, 출처 차이(40 Wh vs 그래프) 지적 | 3 |
| 불확실성 표기와 결론 | 2 |

### B4. HW1에서 자신의 LLM 사용을 성찰하라는 과제와 토론 형식이 갖는 교육적 의도를 설명하라.
**모범답안**: 방식은 HW1 내용으로 시작해 옆 사람과 토의하고 오른쪽 사람이 공유 문서에 기록하는 것이며 "Same method in the future"다. 대화로 잊은 용도를 떠올려 새 아이디어를 촉발하는 것이 목적이다(sharing ideas spark new thoughts). 의도(해석): 자신의 사용 패턴을 객관화해야 사용자 연구의 관점을 가질 수 있다. 슬라이드 근거는 방식까지이며 의도는 해석이다.

| 루브릭 | 점수 |
|---|---|
| 토론 방식(옆 사람, 오른쪽 기록, HW1 출발) | 3 |
| 목적(새 아이디어 촉발) | 3 |
| 해석(자기 사용 객관화 → 사용자 관점)임을 명시 | 3 |
| 지속("Same method in the future") | 1 |

---

## Part C. Week 3 — AI/LLM Basics

### C1. Application-level task와 AI task를 구분하고, 쐐기문자 번역으로 1:N 대응을 보여라. 이 구분이 협업에서 왜 중요한가?
**모범답안**: Application-level task는 특정 컨텍스트에서 AI로 이루려는 overarching problem이며 일반 접근법의 적응이 필요하다. AI task는 일반 문제 클래스(Domain + Problem Class)로 일반 접근법이 있다. 쐐기문자 번역은 OCR + 분류(어느 언어인지) + 번역의 여러 AI task가 합쳐진 1:N이고, 결함 제품 탐지는 binary classification에 가까운 1:1이다. 중요성: 도메인 전문가는 application-level로, AI 엔지니어는 AI task로 말해 마찰과 오해가 생긴다(슬라이드 25, AINeedsPlanner).

| 루브릭 | 점수 |
|---|---|
| 두 정의 | 3 |
| 1:N 사례(쐐기문자) | 3 |
| 1:1 사례 | 1 |
| 협업 마찰과 AINeedsPlanner 연결 | 3 |

### C2. Domain metric과 AI metric을 정의하고 두 사례(암 탐지, 광고 추천)로 설명하라. 둘이 일치하지 않을 때 어떤 문제가 생기는가?
**모범답안**: Domain metric은 특정 분야의 실세계 맥락에서 AI가 의미 있는 결과를 얼마나 달성했는가(응용 과업에 useful한 정도), AI metric은 AI가 계산 과업을 얼마나 잘하는가다. 암 탐지: domain = 스캔당 시간, AI = Recall(TP/All cancers). 광고: domain = 사용자 만족, CTR, AI = Precision@K. 불일치: 높은 AI metric이 도메인 가치를 보장하지 않고, 도메인 전문가는 mAP/IoU를 이해하기 어려워 해석이 필요하다. HCI 시스템 논문은 technical evaluation(AI metric)과 user study(domain metric)를 함께 보고한다.

| 루브릭 | 점수 |
|---|---|
| 두 정의 | 3 |
| 사례 2개의 지표 쌍 | 3 |
| 불일치의 문제 | 2 |
| 이중 평가 구조 | 2 |

### C3. 암 환자 탐지와 범죄자 탐지에서 중요한 지표가 다른 이유를 Precision과 Recall의 정의와 함께 설명하라.
**모범답안**: Precision = TP/(TP+FP)은 "양성이라 한 것 중 진짜", Recall = TP/(TP+FN)은 "진짜 양성 중 찾은 것"이다. 범죄자 탐지에서는 무고한 사람을 범인으로 지목하는 FP가 심각해 precision이 중요하다. 암 탐지에서는 환자를 놓치는 FN이 심각하고 FP는 재검사로 해결되므로 recall이 중요하다. 일반 원칙은 오류 비용의 비대칭이며 F1은 둘의 조화평균이다. 숫자 예(일): TP 8, FP 4, FN 2이면 precision 0.67, recall 0.8.

| 루브릭 | 점수 |
|---|---|
| 두 공식 | 3 |
| 범죄자 탐지 → precision(FP 이유) | 2 |
| 암 → recall(FN 이유, FP는 재검사) | 2 |
| 비대칭 비용 원칙과 F1 | 2 |
| 숫자 예 | 1 |

### C4. 모델이 "함수의 클래스"라는 것의 의미와 훈련(gradient descent), 과적합, 데이터량의 관계를 설명하라.
**모범답안**: 파라미터가 늘수록 모델이 표현할 수 있는 함수가 풍부해진다(y = ax + b는 직선만). 훈련은 훈련 데이터에 맞는 파라미터를 찾는 loss 최소화다. 닫힌 형태 해가 없으면 gradient descent로 가장 가파른 내리막 방향으로 반복 이동하며 이 때문에 시간과 GPU가 든다(선형회귀는 예외). 과적합은 훈련 loss는 낮으나 테스트 성능이 나쁜 것이다. 표현력이 큰 모델은 더 많은 데이터 또는 regularization이 필요하고, 데이터가 많아지면 더 큰 모델을 쓸 수 있어 현대 LLM의 기반이 되었다.

| 루브릭 | 점수 |
|---|---|
| 함수의 클래스, 파라미터-표현력 | 2 |
| 훈련/gradient descent 설명과 예외 | 3 |
| 과적합 정의 | 2 |
| 데이터량-표현력-regularization 관계 | 3 |

### C5. Traditional model, deep neural network, LLM을 표현력, 데이터 요구, feature 추출, 사용 방식 측면에서 비교하라.
**모범답안**: (표 형태 권장)

| | Traditional | DNN | LLM |
|---|---|---|---|
| 표현력 | 제한적 | 매우 높음 | 매우 매우 높음 |
| 데이터 | 적어도 됨 | 많이 필요 | 아주 많이 필요 |
| feature | 사람이 지정 | 자동 학습 | emergent abilities, 일반화 |
| 사용 | 직접 훈련 | pretrained fine-tune(하위층 freeze) | prompting(zero/few-shot, CoT, RAG) |
| 예 | SVM, SVD | CNN, RNN | multimodal LLM |

| 루브릭 | 점수 |
|---|---|
| 4개 측면 모두 비교 | 4 |
| 각 모델 예 | 2 |
| fine-tuning 설명(하위층 freeze, 상위층 학습) | 2 |
| LLM 사용 방식 기법 정의 2개 이상 | 2 |
(Transformer는 슬라이드에 없고 (일)임을 밝히면 가점.)

### C6. 더 유능한 LLM 대신 더 단순한 모델을 쓰는 것이 합리적인 상황을 세 가지 이상 제시하고 이유를 설명하라.
**모범답안**: 슬라이드 68의 세 축은 More control, Greater interpretability, Greater capability다. (1) 비용: LLM 호출이나 훈련은 비싸다. (2) 지연: 자율주행 중 제동 같은 실시간 판단은 LLM이 추론할 시간이 없다. (3) 제어/해석: 단순 모델은 weight를 보고 "날씨에 0.7을 줬네"처럼 이유를 해석하고 조정할 수 있는 반면 신경망 중간 층은 블랙박스다. 결론: 해석/제어가 필요하면 traditional, capability가 필요하면 LLM.

| 루브릭 | 점수 |
|---|---|
| 상황 3개 이상(비용, 지연, 해석/제어) | 6 |
| 슬라이드 68의 세 축 | 2 |
| 선택 기준 결론 | 2 |

### C7. 교수가 제시한 LLM 오남용 사례 4가지를 들고, 각각 어떻게 개선할 수 있는지 설명하라.
**모범답안**: (1) 사용자 연구의 피험자 모니터링을 LLM에 위임(영상 전체 분석으로 비용 폭증, 전사본 분당 약 2달러) → 필요한 것(클릭 횟수 등)을 정해 deterministic code. (2) 통계 코드를 LLM이 처음부터 작성 → 검증된 라이브러리 사용("Just use them!"). (3) BibTeX 정리에서 약어 치환, 저자 누락 등 hallucination → 원본과 검증. (4) 논문 그림 생성에서 환각된 구성요소 → double/triple check. 근거: LLM은 next-word prediction이므로 hallucination 가능(전사본). 원칙: 규칙이 명확하고 도구가 있으면 LLM 불필요. 참고: 사례 1-2는 슬라이드 8(수강생), 3-4는 슬라이드 9(outside the lab).

| 루브릭 | 점수 |
|---|---|
| 사례 4개 | 4 |
| 각 개선책 | 4 |
| 원리(next-word prediction, 도구 있으면 LLM 불필요) | 2 |

### C8. Supervised, unsupervised, semi-supervised, reinforcement learning을 데이터 관점에서 구분하고, 각각의 예를 들어라.
**모범답안**: Supervised는 각 데이터에 레이블이 있다(강아지/고양이). Unsupervised는 레이블이 없고 클러스터링이 핵심이다(레이블 지운 MNIST). Semi-supervised는 일부만 레이블이다. RL은 행동 후 reward/penalty로 학습하며 좋은 상태를 사전에 정의해야 한다(막대 로봇 달리기, 보드게임; 전사본의 AlphaGo = RL은 (일)로 지도학습 사전학습도 병행). 데이터는 모델이 세상을 "보는 법"을 정한다(Hubel & Wiesel 고양이 실험 비유, 전사본).

| 루브릭 | 점수 |
|---|---|
| 세 가지 레이블 구분 | 3 |
| RL의 신호(보상)와 제한(좋은 상태 정의) | 3 |
| 각 예 | 2 |
| 데이터의 역할 비유 | 2 |

---

## Part D. Week 4 — HCI Basics & User Study (슬라이드 전용)

### D1. HCI가 학제적 분야인 이유를 ACM 인용과 함께 설명하고, "system-building/design은 human-understanding에 기반해야 한다"는 주장을 예시로 논하라.
**모범답안**: 사람과 기계의 소통을 다루므로 기계 쪽(computer graphics, OS, programming languages, 개발환경)과 사람 쪽(communication theory, 그래픽/산업 디자인, linguistics, social sciences, cognitive/social psychology, human factors) 지식이 모두 필요하다. 두 흐름의 결합이 compelling system을 만든다(Mackinlay 1986 인용). 기술 분야 결합: Human-AI Interaction, Data Visualization, HRI, XR. 덜 명백한 예: PL의 working memory 연구(Crichton, CHI 2021), PCB 디버깅(Strasnick, CHI 2019). 비기술: 교육, 법/윤리.

| 루브릭 | 점수 |
|---|---|
| 기계 쪽/사람 쪽 지식 예시 | 3 |
| 결합 주장과 Mackinlay | 2 |
| 기술 분야 결합 3개 이상 | 2 |
| 덜 명백한/비기술 예 | 2 |
| 주장의 이유(한쪽만으로 불가) | 1 |

### D2. 시스템 개발의 전/중/후 단계에서 user study가 왜 필요한지 설명하고 Formative study의 방법과 산출물을 서술하라.
**모범답안**: Before: 어려움 파악, 기대 확인, 개발용 데이터. During: 부분 구현 점검/수정(Iterative design). After: 작동, 선호, 개선점. Formative 방법: interview, crowdsourcing, survey, study probe(Xu et al., CHI 2026 시공간 인식 멀티모달 대화형 검색), Wizard-of-Oz(Hong et al., DIS 2024 메타버스 onboarding agent). 산출물: needs-finding, design goals/guidelines, datasets. user study가 불필요한 경우: 사람이 이미 잘 이해되어 있을 때(literature review), 사람이 아닌 산출물 분석.

| 루브릭 | 점수 |
|---|---|
| 전/중/후 | 3 |
| Formative 방법 4개 이상, Probe/WoZ 구분 | 3 |
| 산출물 3가지 | 2 |
| 불필요한 경우 | 2 |

### D3. Technical evaluation과 user study의 차이를 Week 3의 AI metric/domain metric과 연결해 설명하고, DiaryPlay 사례로 구체화하라.
**모범답안**: Technical evaluation은 system이 잘 작동하는가(~AI metric), user study는 의도한 효과가 있는가와 눈에 띄는 사용자 패턴/이상치(~domain metric)다. DiaryPlay(Xu et al., CHI 2026)의 CD module(스토리와 persona로 NPC 행동 결정)은 평가자가 believability를 평가(technical), 사용자가 DiaryPlay를 좋아하는지/어떻게 쓰는지는 user study다. Technical evaluation은 객관적 정답이 있으면 gold labels와 비교, 주관적이면 외부 평가자가 평가한다.

| 루브릭 | 점수 |
|---|---|
| 두 평가의 질문과 W3 대응 | 3 |
| DiaryPlay 적용 | 3 |
| 정답 유무에 따른 두 방식 | 3 |
| gold label 작성(저자 가능, double-check) | 1 |

### D4. Baseline과 ablation이 필요한 이유를 설명하고, Within-subjects와 Between-subjects 설계의 장단점을 비교하라. 언제 single condition이 허용되는가?
**모범답안**: 기여가 차이를 만들었는지, 어느 요소가 효과를 냈는지 불분명하기 때문이다. DiaryPlay baseline은 No CD Module(Random), Story only, Persona only, Human-written이다. Within: + 직접 비교, + 적은 인원 / - 학습 효과, - 긴 세션. Between: + 학습 효과 없음, + 짧은 세션 / - n배 인원, - 직접 비교 불가. Single condition: 탐색적 연구에는 OK이나 비교 주장은 불가. 내 시스템이 어느 것인지 참가자에게 드러나지 않게(bias).

| 루브릭 | 점수 |
|---|---|
| 필요성 | 2 |
| baseline vs ablation 정의와 DiaryPlay 예 | 2 |
| Within 장단점 | 2 |
| Between 장단점 | 2 |
| Single condition 허용 범위 | 1 |
| 시스템 비공개 | 1 |

### D5. 거시적 패턴과 미시적 패턴을 정의하고, 데이터 유형별 분석 방법과 흔한 실수를 서술하라.
**모범답안**: 거시: 표본이 충분하면 보이는 패턴("People are significantly faster with System A"). 미시: 깊게 보면 보이는 패턴(P1, P3가 특정 단어로 상호작용). 숫자 데이터(시간, 기억한 사실 수, Likert)는 정량 분석(통계 검정, 가정 확인)이며 거시 패턴의 중요한 원천이다(슬라이드 58). 비수치 데이터(인터뷰, 프롬프트)는 정성 분석(open coding, grounded theory, thematic analysis, affinity diagramming)이며 미시 패턴의 중요한 원천이다(슬라이드 59). 흔한 실수: Likert는 ordinal이므로 t-test를 피하고 Mann-Whitney U, Wilcoxon paired rank를 쓴다. follow-up 질문으로 미시 신호를 얻되 시간이 늘어난다. 이분법이 아니다(정량도 미시, 정성도 거시 가능). 둘의 good mix가 목표.

| 루브릭 | 점수 |
|---|---|
| 거시/미시 정의와 예 | 2 |
| 정량-거시, 정성-미시 대응(슬라이드 58-59) | 2 |
| 정량 방법과 Likert 주의(t-test 회피, 대안 검정) | 3 |
| 정성 방법 2개 이상 | 1 |
| 이분법 아님, follow-up, good mix | 2 |

### D6. IRB의 목적과 심사가 특히 엄격한 경우를 설명하고, 심사 전 계획서에 포함해야 할 항목을 열거하라.
**모범답안**: 목적은 연구의 이익이 잠재적 해악보다 훨씬 큰지, 윤리적인지 확인하는 것이다(Stanford prison experiment 사례). 엄격한 경우: 취약 참가자(아동, 노인, 장애인), 주사/약물, 기만. 국가/기관별로 no review / exempt / expedited / regular이고, 수업 예외가 흔하며, 처리에 시간이 오래 걸리고(위원회 대기), CITI 교육이 요구되는 기관이 많다. 계획서 항목: 시스템 개념/상세, 연구 절차, 조건, 관찰 항목/질문, 소요 시간, 참가자(자격/특성, 모집 방법, 최대 인원, 보상액과 재원). "Don't rush on the IRB!!!" 슬라이드의 표기는 Internal Review Board이나 일반적으로는 Institutional Review Board (일).

| 루브릭 | 점수 |
|---|---|
| 목적과 사례 | 2 |
| 엄격한 경우 3가지 | 2 |
| 심사 유형/시간/CITI | 2 |
| 계획서 항목 5개 이상 | 3 |
| 명칭 주석 또는 "Don't rush" | 1 |

### D7. 사용자 연구의 전체 프로세스를 단계별로 서술하고 각 단계가 필요한 이유를 설명하라.
**모범답안**: Ideation & Planning → IRB Application → Pilot Study → Recruitment → Study Session(Introduction[동의], Pre-Study[인구통계, 경험], Main[Experimenter + Observer, 로그], Post-Study[Likert, 호불호, 우려]) → Analysis. 큰 수정이 있으면 이전 단계로 돌아간다. Why: 구체 계획이 IRB와 이후를 쉽게 하고, 파일럿이 시스템 실패/절차 이해/데이터 감을 점검해 본 실험 낭비를 막고, 모집은 target user와 일치해야 대표성이 있다.

| 루브릭 | 점수 |
|---|---|
| 6단계 순서와 Study Session 4세부 | 4 |
| 각 단계의 이유 | 4 |
| 반복 루프(major updates) | 1 |
| 세션 역할(Experimenter/Observer) 또는 동의 | 1 |

### D8. 참가자 모집의 방법, 인원 결정, 보상 결정을 설명하라.
**모범답안**: 방법: Open call(공개 게시판), Snowball(지인 연쇄 소개, 특수 자격, 예: 웹툰 작가). Target users = 모집한 사람. 인원: 정량은 power analysis(패턴이 뚜렷하면 적게), 정성은 saturation(새 답이 안 나올 때), 경험 법칙 10, 12, 20, 30이 있으나 어떤 숫자가 어떤 유형인지 슬라이드는 구분하지 않았고, 노쇼를 고려한다. 보상: 자격 요건과 이동 비용, 지역 임금 수준. 자격 검증 테스트나 인구통계 설문으로 균형 표집. 수업 프로젝트는 소규모면 정성 중심, IRB/지급 불필요.

| 루브릭 | 점수 |
|---|---|
| 모집 방법 2가지와 용도 | 3 |
| 인원: power analysis, saturation, 법칙, 노쇼 | 3 |
| 보상 기준 | 2 |
| 균형 표집/수업 프로젝트 예외 | 2 |

---

## Part E. 교차 주제

### E1. "사람을 고려하지 않으면 실패한다"(W1)를 Week 3의 task/metric 이분법과 Week 4의 user study로 연결해 하나의 논증으로 서술하라.
**모범답안**: Clippy, Tay 같은 실패는 사용자 니즈와 도메인 맥락을 이해하지 못한 데서 온다(W1). AI metric만으로는 응용에서의 성공을 판단할 수 없고 domain metric이 필요한데, domain metric은 사용자와 도메인 이해가 필요하다(W3 슬라이드 31, 39). 이를 위해 개발 전/중에는 formative study로 needs와 design goals를 얻고, 개발 후에는 technical evaluation(AI metric)과 user study(domain metric)로 평가한다(W4 슬라이드 47). 따라서 "사용자 이해와 참여"가 실패를 막는 일관된 해법이다(W1 슬라이드 30).

| 루브릭 | 점수 |
|---|---|
| 실패 사례와 원인 | 2 |
| AI vs domain metric | 3 |
| formative + evaluation 연결 | 3 |
| 슬라이드 근거 인용 | 2 |

### E2. 새로운 AI 기반 학습 도우미 앱의 개발·평가 계획을 Week 3-4 개념으로 작성하라.
**모범답안(구조)**: Application-level task(학습 지원), AI task(Text QA 등), domain metric(학습 시간 절약, 이해도 만족도), AI metric(정답 정확도) → 모델 선택(LLM prompting/RAG vs fine-tune; 비용, 지연, 제어 고려) → formative study(interview, WoZ) → iterative design → technical evaluation(gold label 또는 외부 평가자) + user study(baseline, within/between) → 분석(Likert는 비모수, thematic analysis) → IRB/pilot/recruit.

| 루브릭 | 점수 |
|---|---|
| 두 레벨 task와 metric 정의 | 3 |
| 모델 선택과 이유 | 2 |
| formative + iterative | 2 |
| 두 평가와 비교 설계 | 2 |
| 분석, IRB/파일럿/모집 | 1 |

### E3. LLM을 쓰는 것이 부적절한 상황을 Week 2-3의 사례와 에너지/비용 논의를 종합해 논하라.
**모범답안**: 규칙이 명확하고 도구가 있는 경우(모니터링→deterministic code, 통계→라이브러리), 검증하기 어려운 산출물(BibTeX, 그림 환각), 비용 폭증(분당 약 2달러), 실시간 지연, 해석/제어가 필요한 경우. W2의 overkill(GPT-3로도 가능)과 에너지 추정(불확실성 표기: 슬라이드 100 GWh, 그래프에서 검색 대비 약 10배)은 필요 이상의 모델 사용이 자원 낭비일 수 있음을 보여 준다. 판단 기준 제안: 규칙의 명확성, 검증 가능성, 비용/지연, 해석 필요성.

| 루브릭 | 점수 |
|---|---|
| W3 오남용 사례 2개 이상 | 3 |
| 비용/지연/해석 | 2 |
| W2 overkill + 에너지(불확실성) | 3 |
| 판단 기준 제안 | 2 |

### E4. "사람-AI 경계는 사라지지 않는다"(W1)와 "입출력 방식이 상호작용을 규정한다"(W3)를 연결해 멀티모달 AI에서 경계가 어떻게 이동하는지 설명하라.
**모범답안**: 입출력 모달리티가 structured → 자연어 → 이미지/음성 → 멀티모달로 늘수록 interaction 지점이 사람에게 더 가까워진다. 그러나 경계는 사라지지 않고 이동/복잡화한다. 예: 사진과 손짓으로 질문할 수 있게 되어 입력 부담은 줄지만, 모호한 입력의 의도 파악(intent capturing)과 출력 검증이 새 경계가 된다. 모달리티별 특성이 달라 사람의 인지에도 영향을 주며 교수는 Segment 3(Lecture 9-10)에서 다룰 예정이라고 했다(전사본의 "6주차"는 불확실). 새 연구 질문 예(일): 어떤 모달리티 조합이 어떤 과업에서 오류 복구를 쉽게 하는가.

| 루브릭 | 점수 |
|---|---|
| 모달리티 확장과 경계 이동 연결 | 4 |
| 경계 존속(새 경계: 의도 파악, 검증) | 3 |
| 후속 강의 예고(Segment 3) | 1 |
| 새 연구 질문 | 2 |

### E5. Technical evaluation 성능은 높은데 user study 만족이 낮았다. 가능한 원인과 대응 방안을 논하라.
**모범답안**: 원인: AI metric과 domain metric 불일치(W3), 응용 과업과 AI 과업의 불일치, 사용자 니즈 오해(Clippy형), 입출력 방식 부적합, 사용 맥락 불일치(Siri/Bixby형). 대응: formative study로 needs 재확인, 평가 지표 재설계, baseline/ablation으로 요소별 분석, 정성 분석(미시 패턴)으로 원인 탐색, iterative design.

| 루브릭 | 점수 |
|---|---|
| 원인 3개 이상 | 5 |
| 대응 3개 이상 | 4 |
| 슬라이드 개념 연결 | 1 |

### E6. Precision/Recall 선택과 Likert 통계 처리를 "측정 척도의 성질에 맞는 방법 선택" 관점에서 비교하라.
**모범답안**: Precision/Recall은 오류 비용의 비대칭에 따라 선택한다. Likert는 ordinal이라 비모수 검정(Mann-Whitney U, Wilcoxon paired rank)을 쓴다. 공통: 데이터와 도메인의 성질을 이해하고 지표/검정을 고르며, 잘못 고르면 결론이 왜곡된다. (이 연결은 해석이며 강의가 직접 제시한 비교는 아님을 명시.)

| 루브릭 | 점수 |
|---|---|
| Precision/Recall 근거 | 3 |
| Likert 근거 | 3 |
| 공통점 | 2 |
| "해석"임을 명시 | 2 |

### E7. 소규모 팀 수업 프로젝트에서 full-scale user study 없이 타당한 평가를 하려면? (W1, W4 기준)
**모범답안**: 통계적 유의성은 요구되지 않고 정성적 의견을 면밀히 분석해 흥미로운 insight를 도출한다(미시 패턴). 수업 동료 대상 가능, IRB/지급 불필요. 한계 명시: baseline이 없으면 비교 주장 불가(탐색적으로 표현), 대표성 한계. Default project는 사람+AI 시스템 + 소규모 user study이며 3요소(니즈, 설계, 평가)를 만족한다. 1-3명은 full-scale이 과하고 4명 이상은 full-scale을 기대(예외는 상담).

| 루브릭 | 점수 |
|---|---|
| 규모별 기대치(1-3명 vs 4명 이상) | 3 |
| 정성 중심, 동료, IRB/지급 불필요 | 3 |
| 한계와 표현(비교 주장 불가) | 2 |
| 3요소 연결 | 2 |

### E8. LLM 활용 시스템 평가에서 baseline/ablation을 어떻게 설정하고 within/between 중 무엇을 택할지 정당화하라.
**모범답안**: 기능 요소별 ablation(RAG 제거, CoT 제거, persona 제거; DiaryPlay 참고)과 random/human-written baseline을 둔다. 선택: 학습 효과가 우려되면 between, 직접 비교와 적은 인원이 중요하면 within. 시스템 정체를 숨겨 bias를 막는다. 평가 정답이 있으면 gold label, 없거나 주관적이면 외부 평가자. 분석은 정량(거시)과 정성(미시)을 함께.

| 루브릭 | 점수 |
|---|---|
| baseline/ablation 설정 | 3 |
| within/between 선택과 정당화 | 3 |
| 정체 비공개(bias) | 1 |
| gold label vs 외부 평가자 | 2 |
| 거시+미시 분석 | 1 |

---

## 부록. 신규 보충 문제 (v2)

### F1. Study Probe와 Wizard-of-Oz의 차이를 슬라이드 41의 사례와 함께 설명하라.
**모범답안**: Study Probe는 실제 동작하는 기술 프로토타입을 사용자에게 쓰게 하는 방법이며 사례는 Xu et al.(CHI 2026)의 시공간 인식 멀티모달 대화형 검색이다. Wizard-of-Oz는 사람이 시스템 뒤에서 응답을 대신하며 사례는 Hong et al.(DIS 2024)의 메타버스 onboarding agent(Wizard's Room에서 사람이 입력한 응답이 참가자에게 텍스트+오디오로 전달). 둘 다 관찰 데이터를 만들고 사용자가 새 기술에 대한 감을 잡도록 돕는다.

| 루브릭 | 점수 |
|---|---|
| Probe 정의와 사례 | 3 |
| WoZ 정의와 사례 | 3 |
| 공통 목적 | 2 |
| 사용 시점의 차이 (일) | 2 |

### F2. 슬라이드 9의 사용 분포 차트를 읽고, 대분류 상위 3개와 그 의미를 설명하라.
**모범답안**: Practical Guidance 28.3%, Writing 28.1%, Seeking Information 21.3%가 상위 3개다. 세 대분류가 전체의 약 78%이며 일상 조언/정보 탐색과 글쓰기 보조가 핵심이다. Writing 28.1%는 Edit or Critique Provided Text 10.6%가 최대 소분류여서 "새로 쓰기"보다 "남의 글을 고치기"가 많다는 점이 흥미롭다(해석 (일)). Technical Help는 7.5%로 작다.

| 루브릭 | 점수 |
|---|---|
| 상위 3개 수치 | 4 |
| Writing의 세부 | 3 |
| 의미 해석(비중 ≠ 난이도 주의) | 3 |
