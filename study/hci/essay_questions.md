# HCI (Human-AI Interaction) 서술형 연습문제

> 근거: `textbook/01~04`. 각 문제의 모범답안은 "채점 핵심 포인트(rubric)" 형식이다. 실제 시험 답안은 각 포인트를 문장으로 풀고 'Why'를 덧붙인다.
> 주의: 이 수업은 공식적으로 시험이 없다(Week 1 슬라이드 48). 아래는 자습용 가상 출제이며 교수가 낸 문제가 아니다.
> 태그: (일) = 강의 외 일반 지식. 태그 없음 = 강의 근거. Week 2와 Week 4는 전사본이 없어 슬라이드 기준이다.

---

## Part A. Week 1 — Introduction

**A1. Input-System-Output 도식으로 사람-AI 경계의 변화를 단계별로 설명하고, 왜 경계가 사라지지 않는지 논하라.**
- 단계: 사람이 계산하던 시대(Computers, 1936) -> 덜 유능한 기계(입력을 machine-computable bits로 쪼개고 출력은 사람이 해석, sensemaking) -> 더 유능한 기계 I(세부사항 encapsulation, 자연어 입력, 표/그림 출력) -> 더 유능한 기계 II(Human-in-the-loop, Human-AI collaboration).
- 핵심 변화: interaction 지점이 기계에 가까운 곳에서 사람에 가까운 곳으로 이동.
- 경계가 존속하는 이유: AI만의 세계가 되지 않는 한 경계는 존재, 이동/복잡화만 일어남 -> 항상 새로운 연구 주제가 생김, 사람에 대한 fundamentals는 유지.
- 예시 하나 이상(펀치카드 vs ChatGPT, 코딩 협업 루프).

**A2. Clippy, Siri/Bixby, Tay 사례를 비교하여 "사람을 고려하지 않은 AI 도구"가 실패하는 유형을 분류하라.**
- Clippy(1997): 사용자 니즈 미반영, 최악의 설계 실수(Smithsonian 2007)/최악의 발명 3위(Time 2010).
- Siri/Bixby: 기능은 있지만 사용 빈도/맥락이 제한적(찾기, 운전 중 전화) -> 채택 문제.
- Tay(2016): 개방된 사용자 입력에서 학습, 부적절한 언어를 가르치는 사용자, 안전장치 부족.
- 분류(유용성/방해, 채택·맥락 불일치, 악용·안전)는 (일) 정리임을 밝히면 가점. 공통 결론: 대상 사용자의 이해와 참여.

**A3. AI 응용 개발에서 AI 전문가와 클라이언트의 협업이 왜 어려운지, 강의가 제시한 해결 방향과 함께 서술하라.**
- 도메인 지식 필요(데이터 접근, 클라이언트가 진짜 원하는 것, 도메인의 성공 판단 기준).
- AINeedsPlanner(DIS 2024) 워크북으로 구조화.
- 결론: 대상 사용자 이해와 참여가 중요. Week 3의 task/metric 용어 불일치와 연결.

**A4. 이 수업에서 요구하는 LLM/협업 정책과 그 배경(hidden LLM instruction incident)을 설명하고, 이 정책이 HCI 연구 윤리와 어떻게 연결되는지 논하라.**
- 협업자와 협업 방식, LLM 사용과 방식을 반드시 선언, ACM CHI의 LLM 정책 기준.
- Nikkei 보도: 논문에 AI 심사를 유도하는 숨은 프롬프트(17편, 다수 기관) -> 실제 현업에서 중대한 문제.
- 연결(일): 투명성, 저자 책임. 과제는 discussion guide라 제출 여부가 평가 중심.

**A5. 이 수업의 구성(Segment 1-4, 프로젝트 3요소)과 "시험 없음"의 설계 의도를 설명하라.**
- Segment 구조(Crash courses -> 협업/상호작용 -> I/O -> 시뮬레이션과 persona), 프로젝트의 3요소(사용자 니즈 이해, 사람을 고려한 AI 응용 개발, 사용자 평가).
- "Ability to apply knowledge >> ability to retrieve knowledge", 체험해야 아는 부분이 있다는 이유.
- 평가 비중(Assignments 30, Project 60, Attendance 10).

---

## Part B. Week 2 — How We Use AI (슬라이드 전용)

**B1. "대부분의 일상 과업에는 초고성능 AI가 필요 없다"는 주장의 근거와 한계를 논하라.**
- 근거: Chatterji et al.(2025) 사용 분포(Practical Guidance 28.3%, Seeking Information 21.3% 등), "GPT-3로도 가능".
- 에너지: 2.6B queries/day x 40 Wh ~ 100 GWh (슬라이드의 개략적 추정).
- 한계: Week 3 회고에서 업무/연구에서는 높은 수준 과업이 있고 intent capturing, 멀티모달, 컨텍스트, 개인화, 플래닝, 책임 소재는 아직 부족.
- 결론: 양쪽 모두(2-track).

**B2. 교수가 제안한 2-track 해법을 설명하고, 이것이 HCI 연구의 필요성과 어떻게 이어지는지 논하라.**
- Track 1: 업무/연구 등 필요한 곳에서는 더 유능한 AI. Track 2: 일상 저위험 범용 과업은 모델 능력 경쟁에서 방향 전환 -> Interactions/Applications.
- 개인 의견("Personal thought")임을 명시.
- 연결: 모델 성능이 아니라 상호작용/응용 설계에서 가치.

**B3. 슬라이드의 에너지 추정(100 GWh vs 100만 가구)을 비판적으로 검토하라.**
- 입력: 2.6B x 40 Wh ~ 104 GWh.
- 단위(일 기준 vs 연간 가구 소비)와 비교 기준이 모호함을 지적((일): 미국 가구 연 소비량 대략 10 MWh대).
- "very roughly", 특정 연구소 추정치(최대 40 Wh, GPT-4의 최대 8배)임을 명시, 해석 시 불확실성 표기.
- (이 문제는 강의가 아니라 비판적 사고 연습이며, 모범답안의 가구 수치는 (일).)

**B4. HW1에서 자신의 LLM 사용을 성찰하라는 과제와 토론 형식이 갖는 교육적 의도를 설명하라.**
- 토론 방식: 옆 사람과 토의, 오른쪽 사람이 기록, HW1 내용으로 시작해 새 아이디어 촉발.
- 이유: 자신의 사용 패턴을 객관화해야 사용자 연구의 관점을 가질 수 있음(슬라이드 근거는 방식까지, 의도는 해석).
- "Same method in the future".

---

## Part C. Week 3 — AI/LLM Basics

**C1. Application-level task와 AI task를 구분하고, 쐐기문자 번역 사례로 둘이 1:N으로 대응할 수 있음을 보여라. 이 구분이 협업에서 왜 중요한가?**
- 정의: 전자는 특정 컨텍스트의 overarching problem, 후자는 일반 문제 클래스(일반 접근법 존재).
- 사례: cuneiform 번역 = OCR + 분류(어느 언어) + 번역. 결함 제품 탐지 = binary classification(1:1 대응 예).
- 중요성: 도메인 전문가는 application-level, AI 엔지니어는 AI task로 말함 -> 마찰/오해. AINeedsPlanner 연결.

**C2. Domain metric과 AI metric을 정의하고 두 가지 사례(암 탐지, 광고 추천)로 설명하라. 둘이 일치하지 않을 때 어떤 문제가 생기는가?**
- 정의(슬라이드 31). 사례: 스캔당 시간 vs Recall, 사용자 만족/CTR vs Precision@K.
- 불일치 문제: 높은 AI 지표가 도메인 가치를 보장하지 않음, 도메인 전문가는 mAP/IoU 같은 지표를 이해하기 어려움 -> 해석 필요.
- HCI 시스템 논문의 이중 평가(technical evaluation, user study) 언급.

**C3. 암 환자 탐지와 범죄자 탐지에서 중요한 지표가 다른 이유를 Precision과 Recall의 정의와 함께 설명하라.**
- Precision = TP/(TP+FP), Recall = TP/(TP+FN).
- 범죄자 탐지: 무고한 사람을 범인으로 지목(FP)이 심각 -> precision.
- 암: 환자를 놓치는 것(FN)이 심각, FP는 재검사로 해결 -> recall.
- 일반 원칙: 오류 비용의 비대칭, F1은 둘의 harmonic mean.

**C4. 모델이 "함수의 클래스"라는 것의 의미와 훈련(gradient descent), 과적합, 데이터량의 관계를 설명하라.**
- 파라미터 수 증가 = 표현력 증가. 훈련 = loss를 최소화하는 파라미터 탐색.
- 닫힌 형태 해가 없으면 gradient descent로 반복 -> 시간/GPU 필요(예외: 선형회귀).
- 과적합: 훈련 loss 낮고 테스트 나쁨. 표현력 큰 모델은 더 많은 데이터 또는 regularization 필요. 데이터가 많으면 더 큰 모델 가능 -> LLM의 기반.

**C5. Traditional model, deep neural network, LLM을 표현력, 데이터 요구, feature 추출, 사용 방식 측면에서 비교하라.**
- Traditional: 제한된 표현력, 저렴, 사람이 feature 선택/ weight 학습, 해석 용이(예: SVM, SVD).
- DNN: 높은 표현력, 데이터/GPU 필요, feature 자동 학습, 보통 pretrained 모델을 fine-tune(하위층 freeze, 상위층 학습). CNN(이미지), RNN(순차).
- LLM: emergent abilities, 개인이 훈련 불가능, prompting(zero/few-shot, CoT, RAG).
- 비교는 표 형태 권장.

**C6. 더 유능한 LLM 대신 더 단순한 모델을 쓰는 것이 합리적인 상황을 세 가지 이상 제시하고 이유를 설명하라.**
- 비용, 실시간 요구(예: 자율주행 중 제동 판단의 지연), 제어와 해석 가능성(weight를 보고 조정, "왜"를 설명).
- 슬라이드 68의 세 축(More control, Greater interpretability, Greater capability).
- 결론: 해석/제어 필요 -> traditional 쪽, capability 필요 -> LLM 쪽.

**C7. 교수가 제시한 LLM 오남용 사례 4가지를 들고, 각각 어떻게 개선할 수 있는지 설명하라.**
- 피험자 모니터링을 LLM에 위임(비용 폭증) -> 필요한 것을 정해 deterministic code.
- 통계 코드를 LLM이 처음부터 작성 -> 검증된 라이브러리 사용.
- BibTeX 정리의 hallucination(약어 치환, 저자 누락) -> 검증.
- 그림 생성의 환각 -> double/triple check.
- 근거: next-word prediction 특성(전사본). 판단 원칙: 규칙이 명확하고 도구가 있으면 LLM 불필요.

**C8. Supervised, unsupervised, semi-supervised, reinforcement learning을 데이터 관점에서 구분하고, 각각의 예를 들어라.**
- Supervised: 레이블 있음(강아지/고양이). Unsupervised: 레이블 없음, 클러스터링(레이블 지운 MNIST). Semi: 일부 레이블.
- RL: reward/penalty, 좋은 상태를 사전에 정의해야 함(예: 막대 로봇 달리기, 보드게임/AlphaGo).
- 데이터가 모델이 "세상을 보는 법"을 정함(Hubel & Wiesel 고양이 실험 비유, 전사본).

---

## Part D. Week 4 — HCI Basics & User Study (슬라이드 전용)

**D1. HCI가 학제적 분야인 이유를 ACM 인용과 함께 설명하고, "system-building/design은 human-understanding에 기반해야 한다"는 주장을 예시로 논하라.**
- 기계 쪽(그래픽스, OS, PL, 개발환경)과 사람 쪽(통신 이론, 디자인, 언어학, 사회과학, 인지/사회 심리, human factors).
- 두 흐름의 결합이 compelling system을 만듦(Mackinlay 1986 인용). 다른 기술 분야와 결합(Human-AI Interaction, Data Visualization, HRI, XR), 덜 명백한 예(PL의 working memory 연구, PCB 디버깅), 비기술(교육, 법/윤리).

**D2. 시스템 개발의 전/중/후 단계에서 user study가 왜 필요한지 설명하고 Formative study의 방법과 산출물을 서술하라.**
- Before: 어려움 파악, 기대 확인, 개발용 데이터. During: 부분 구현 점검/수정(Iterative design). After: 작동, 선호, 개선점.
- Formative 방법: interview, crowdsourcing, survey, study probe, Wizard-of-Oz. 산출물: needs-finding, design goals/guidelines, datasets.
- User study가 불필요한 경우: 사람이 이미 잘 이해된 경우(literature review), 사람이 아닌 '산출물' 분석.

**D3. Technical evaluation과 user study의 차이를 Week 3의 AI metric/domain metric과 연결해 설명하고, DiaryPlay 사례로 구체화하라.**
- Technical: system이 잘 작동하는가(~AI metric). User study: 의도한 효과가 있는가, 눈에 띄는 사용자 패턴/이상치(~domain metric).
- DiaryPlay: CD module(스토리+persona로 NPC 행동 결정)의 believability를 평가자가 평가 / 사용자가 DiaryPlay를 좋아하는지, 어떻게 쓰는지.
- Technical evaluation의 두 경우: 객관적 정답(gold labels, 비교) vs 주관적(외부 평가자).

**D4. Baseline과 ablation이 필요한 이유를 설명하고, Within-subjects와 Between-subjects 설계의 장단점을 비교하라. 언제 single condition이 허용되는가?**
- 필요성: 기여의 효과 여부와 어느 요소가 효과를 냈는지 불명확. DiaryPlay baseline(Random, Story only, Persona only, Human-written).
- Within: 직접 비교, 적은 인원 / 학습 효과, 긴 세션. Between: 학습 효과 없음, 짧은 세션 / n배 인원, 직접 비교 불가.
- Single condition: 탐색적 연구 OK, 비교 주장 불가. 내 시스템이 어떤 것인지 드러나지 않게(bias).

**D5. 거시적(macroscopic) 패턴과 미시적(microscopic) 패턴을 정의하고, 데이터 유형별 분석 방법과 흔한 실수를 서술하라.**
- 거시: 표본이 충분하면 보이는 패턴("System A에서 유의하게 빠름"), 미시: 깊게 보면 보이는 패턴(P1, P3의 특정 상호작용).
- 숫자 데이터: 통계 검정, 가정 확인. Likert = ordinal -> t-test 피하고 Mann-Whitney U, Wilcoxon paired rank.
- 비수치: open coding, grounded theory, thematic analysis, affinity diagramming.
- follow-up 질문으로 미시 신호 확보(시간 증가 고려). 이분법 아님.

**D6. IRB의 목적과 심사가 특히 엄격한 경우를 설명하고, 심사 전 계획서에 포함해야 할 항목을 열거하라.**
- 목적: 연구 이익이 잠재적 해악보다 훨씬 큰지 확인, 윤리성 확인(Stanford prison experiment 사례).
- 엄격한 경우: 취약 참가자(아동, 노인, 장애인), 주사/약물, 기만. 국가/기관별로 no review/exempt/expedited/regular, 수업 예외, 시간 소요, CITI.
- 계획서: 시스템 개념, 절차, 조건, 관찰 항목/질문, 길이, 참가자 자격/모집/최대 인원, 보상액.

**D7. 사용자 연구의 전체 프로세스를 단계별로 서술하고 각 단계가 필요한 이유를 설명하라.**
- Ideation&Planning -> IRB -> Pilot -> Recruitment -> Study Session(Introduction[동의], Pre-Study[인구통계, 경험], Main[Experimenter+Observer, 로그], Post-Study[Likert, 호불호]) -> Analysis, 큰 수정이면 반복.
- Why: 파일럿으로 시스템 실패/절차 이해/데이터 감 점검, 모집의 target user 일치 등.

**D8. 참가자 모집의 방법, 인원 결정, 보상 결정을 설명하라.**
- Open call vs snowball(특수 자격, 예: 웹툰 작가). Target users = recruited.
- 정량: power analysis, 정성: saturation, 경험 법칙(10, 12, 20, 30), 노쇼 고려. 보상: 자격/이동비/지역 임금.
- 자격 시험, 인구통계 설문으로 균형 표집. 수업 프로젝트는 소규모면 정성 중심, IRB/지급 불필요.

---

## Part E. 교차 주제 (Cross-topic)

**E1. Week 1의 "사람을 고려하지 않으면 실패한다"는 주장을 Week 3의 task/metric 이분법과 Week 4의 user study로 연결하여 하나의 논증으로 서술하라.**
- 연결 고리: 실패 사례(Clippy, Tay) -> 원인은 사용자 니즈와 도메인 metric에 대한 이해 부족 -> AI metric만으로는 성공 판단 불가 -> formative study로 니즈 파악, user study로 domain metric 평가.
- 슬라이드 근거: W1 슬라이드 30, W3 슬라이드 31/39/40, W4 슬라이드 47.

**E2. 새로운 AI 기반 학습 도우미 앱을 설계한다고 가정하고, Week 3과 4의 개념을 모두 사용해 개발·평가 계획을 작성하라.**
- Application-level task, AI task, domain/AI metric 정의 -> 모델 선택(LLM prompting/RAG vs fine-tune; 비용, 지연, 제어) -> formative study(interview, WoZ) -> iterative design -> technical evaluation(gold label 또는 외부 평가자) + user study(baseline, within/between) -> 분석(Likert 비모수, thematic analysis) -> IRB/pilot/recruit.
- 서술이 구체적일수록 가점(예: 지표 선택의 이유).

**E3. LLM을 쓰는 것이 부적절한 상황을 Week 2-3의 사례와 에너지/비용 논의를 종합해 논하라.**
- 사례: 모니터링, 통계 코드, BibTeX, 그림 환각. 비용 폭증(분당 2달러), 실시간 지연, 해석/제어 필요.
- Overkill, 에너지 추정(불확실성 표기), 2-track. 판단 기준 제안.

**E4. "사람-AI 경계는 사라지지 않는다"(W1)는 주장과 "입출력 방식이 상호작용을 규정한다"(W3)를 연결해, 멀티모달 AI에서 경계가 어떻게 이동하는지 설명하라.**
- 입출력 모달리티(structured -> 자연어 -> 이미지/음성 -> 멀티모달)가 늘수록 interaction 지점이 사람 쪽으로 이동.
- 경계는 이동/복잡화, 모달리티별 특성이 달라 사람의 인지 특성에 영향(전사본), 후속 강의 예고. 새 연구 질문 제시.

**E5. 하나의 AI 시스템에 대해 Technical evaluation에서는 성능이 높게 나왔지만 user study에서 사용자 만족이 낮았다. 가능한 원인과 대응 방안을 논하라.**
- 원인: AI metric과 domain metric의 불일치(W3), 응용 과업과 AI 과업의 불일치, 사용자 니즈 오해(Clippy형), 입출력 방식 부적합, Siri/Bixby처럼 사용 맥락 불일치.
- 대응: formative study로 needs 재확인, 평가 지표 재설계, baseline/ablation으로 요소별 분석, 미시 패턴(정성)으로 원인 탐색, iterative design.

**E6. Precision/Recall 같은 AI metric의 선택과 Likert 척도의 통계 처리는 둘 다 "측정 척도의 성질에 맞는 방법 선택" 문제이다. 이 관점에서 두 사례를 비교 설명하라.**
- Precision/Recall: 오류 비용의 비대칭에 따라 선택. Likert: ordinal -> 비모수 검정.
- 공통: 도메인/데이터의 성질을 이해하고 지표/검정 선택, 잘못 선택하면 결론이 왜곡.
- (이 연결은 해석이며 강의가 직접 제시한 비교는 아님을 명시.)

**E7. 소규모 팀의 수업 프로젝트에서 "full-scale user study 없이도" 타당한 평가를 하려면 어떻게 설계해야 하는가? 강의 기준(W1, W4)으로 서술하라.**
- 통계적 유의성 요구는 없음, 정성 의견을 면밀히 분석(미시 패턴), 수업 동료 대상 OK, IRB/지급 불필요.
- 한계 명시: 비교 주장은 baseline 없이는 불가(탐색적으로 표현), 대표성 한계.
- Default project: 사람+AI 시스템 + 소규모 user study, 3요소(니즈, 설계, 평가).

**E8. LLM 활용(prompting, RAG, CoT)을 기능으로 하는 시스템의 평가에서 baseline/ablation을 어떻게 설정할지 제안하고, 그 설계에서 within/between 중 무엇을 택할지 정당화하라.**
- 기능 요소별 ablation(예: RAG 제거, CoT 제거, persona 제거 - DiaryPlay 사례 참고), random/human-written baseline.
- 선택: 학습 효과가 우려되면 between, 직접 비교와 적은 인원이 중요하면 within. 시스템 정체 비공개(bias).
- 평가 정답 유무에 따라 gold label 또는 외부 평가자.
