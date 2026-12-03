# 01. Week 1 — Introduction & Course Overview (GCA 6209 Human-AI Interaction)

> 출처: `Week1/Lecture_1.pdf` (72장) + `Week1/week1_lecture_transcript.md` (CLOVA 자동전사, 오탈자 다수).
> 전사본 매칭 범위: 전사본은 "The Boundary Between Humans and AI"(슬라이드 ~21-25) 중간부터 시작하여 HW1 안내(슬라이드 72)까지 이어진다. 슬라이드 2-20(오프닝 질문, 역사적 사례)은 전사본이 없어 **슬라이드 전용 노트**이다.
> 태그 규칙: 태그 없음 = 강의/슬라이드, (일) = 일반 지식(강의에 없음).
> 시험 관련: 이 수업은 슬라이드 48에 "no exams for this class"라고 명시되어 있다. 따라서 아래 학습 내용은 대학원 시험 대비용 자습서로 재구성한 것이며, 교수가 출제 형식을 밝힌 바는 없다.

---

## 1. 핵심 개념 (정의)

| 개념 | 정의 / 설명 | 근거 |
|---|---|---|
| Human-AI Interaction (HAI) | 사람과 AI 시스템이 입력(Input)과 출력(Output)을 주고받는 지점과 그 경계(boundary)를 연구하는 분야. HCI의 하위/인접 영역으로, 강의자는 "HCI, HAI, HDI(Human-Data Interaction)"를 함께 언급 | 슬라이드 38 |
| Boundary between humans and AI | 사람과 AI 사이에서 상호작용이 일어나는 지점. AI가 발전해도 "AI만의 세상"이 되지 않는 한 항상 존재하며, 이동하고 복잡해질 뿐 사라지지 않음 | 슬라이드 16-26 |
| Encapsulation(상세의 캡슐화) | 더 유능한 기계에서는 내부 작동 세부사항이 사용자에게서 "encapsulated away" 되어 있음 | 슬라이드 21-22 |
| Human-in-the-loop / Human-AI collaboration | 사람이 입력 -> AI가 작업 -> 사람이 확인/수정 -> AI가 재수행하는 순환 구조. 다음 주차들에서 다시 다룰 예정("Will revisit") | 슬라이드 25 |
| AINeedsPlanner | 저자(Kim et al., DIS 2024)가 만든, AI 전문가와 클라이언트의 협업을 돕는 워크북. AI 애플리케이션 개발 시 고려사항 정리의 근거로 인용 | 슬라이드 29-30 |

---

## 2. 단계별 설명

### 2.1 오프닝 질문: AI를 "써 본다"는 것 (슬라이드 2-7) — 슬라이드 전용
- 교수가 만든 가상의 로봇/AI 봇을 시연한다고 가정하고 "무엇을 물어보겠는가, 무엇을 시키겠는가"를 묻는다.
- SNL의 2017년 "Robot Presentation"과 2025년 "AI Software" 클립을 보여주고 "Anything that you have noticed?"를 묻는다. 클립의 구체적 내용은 슬라이드에 텍스트가 없어 **추측하지 않는다**.
- 결론 슬라이드(7): AI 기술이 빠르게 진화 -> 새로운 가능성 -> AI와 가능성에 대한 우리의 상상이 바뀜 -> 개인과 사회를 변화시킴.
- **Why**: 수업의 첫 질문을 "사용자 입장의 기대와 행동"에 두어, 뒤의 주제(사용자 이해의 중요성)를 체험적으로 도입하려는 설계로 읽힌다.

### 2.2 AI와의 상호작용의 역사 (슬라이드 8-15) — 슬라이드 전용
- 과거: Bertie the Brain(Life, 1950), 펀치카드.
- 역사적 순간: Deep Blue vs 카스파로프(1996/1997), IBM Watson Jeopardy(2011), AlphaGo vs 이세돌(2016).
- 현재: ChatGPT(2022), Waymo(2016-), Amazon 물류창고(2020s).
- 생활 속: 인천공항 AirStar(2018), 신한은행 챗봇, Galaxy S24 생성형 사진편집(2024), GitHub Copilot(2021).
- **슬라이드 15의 요약(교수 메시지)**: (1) 시간이 갈수록 더 복잡한 AI 응용으로 확장, (2) "technical specific tool"에서 "everyday general tools"로 이동, (3) "humans have always been somewhere in the picture!"
- **Why 중요**: 시험에서 "역사 사례 나열"보다 "이 사례들을 관통하는 이야기(전문 도구 -> 일상 도구, 인간은 항상 루프 안에)"를 말할 수 있어야 한다.

### 2.3 사람-AI 경계의 진화 모델 (슬라이드 16-26) — **전사본 있음 (부분)**
기본 도식: `Input -> Some System -> Output`, 그리고 "interaction이 일어나는 곳"이 표시된다.

| 단계 | 특징 | 예 | 근거 |
|---|---|---|---|
| (1) The 'old' days | 사람이 곧 "계산기" | "Computers"(1936, NASA/JPL), 영화 Hidden Figures 참조 | 슬라이드 17-18 |
| (2) 덜 유능한 기계 | 입력을 "machine-computable bits"로 쪼개 줘야 하고, 출력은 사람이 해석/sensemaking 해야 함. 또는 아주 단순한 시스템 | 펀치카드 | 슬라이드 19-20 |
| (3) 더 유능한 기계 I | 세부사항이 사용자에게서 캡슐화됨. interaction 지점이 기계 쪽에서 사람 쪽으로 이동 | 자연어로 ChatGPT에 질문 | 슬라이드 21-22 |
| (4) 더 유능한 기계 II | 사람과 AI가 협업(Human-in-the-loop, Human-AI collaboration) | 코딩 어시스턴트 | 슬라이드 23-25 |

**교수 강조점(전사본, 오인식 부분은 문맥으로 해석)**
- 옛 방식은 "결괏값을 우리가 이해할 수 있는 형식으로 전환을 해서 수용"해야 했다. 펀치카드 같은 입력을 보여야 했던 것이 지금은 "자연어로 ChatGPT한테 이게 뭔지 궁금해라고 물어보면" 받아 준다. 출력도 텍스트에 그치지 않고 "테이블이나 피겨"로 설명한다.
- "interaction이 일어나는 지점도 머신에 훨씬 더 가까운 지점부터 사람에게 훨씬 더 가까운 지점으로 이동했다."
- 내부 작동을 몰라도 된다. 예컨대 로봇청소기를 살 때 지도 작성/탐색 방식을 몰라도 작동한다(전사본에서 "베이 모"로 인식된 부분은 로봇 청소기류로 추정되나 확정할 수 없다. **추정**).
- 협업 예시: "사람이 입력을 주면 AI가 작업하고, '이렇게 했는데 확인해 봐', 사람이 '이건 아닌 것 같다'라고 수정하면 다시 AI에게 가서 ..." -> 코딩 때 "앱 좀 짜줘, 잘못 나오면 수정 요청"하는 흐름.
- 결론(슬라이드 26 + 전사본): AI만의 사회가 되지 않는 한 사람-AI 경계는 반드시 존재, 경계가 이동할 뿐 사라지지 않으므로 "항상 새로 공부/연구할 것이 있다". 단 "사람에 대한 fundamental은 유지"된다.

**Why**: 경계가 이동하더라도 사라지지 않는 이유는, AI가 만들어지는 목적이 사람(사용자)이기 때문이며, 그래서 "사람에 대한 근본 이해"는 기술이 바뀌어도 남는 학문적 자산이 된다.

**언제 이 모델을 쓰는가**: 새로운 AI 시스템을 분석할 때 "어디까지가 기계가 처리하고 어디서부터 사람이 입력/해석/수정하는가"를 그려 보면 상호작용 설계 지점(UI, 피드백, 오류 복구)을 식별할 수 있다. (일)

### 2.4 실세계 AI 애플리케이션은 어떻게 개발되는가 (슬라이드 27-30) — 전사본 있음
- 슬라이드 28-29: 왼쪽은 AI로 암을 발견한 사례, 오른쪽은 스트레스(시험 등) 관련 AI 활용 사례(전사본 오인식이 심해 세부는 불확실 — **확정 불가**).
- 보통 "AI를 잘하는 AI 전문가"와 "AI를 쓰고 싶은 클라이언트"가 협업. 교수가 2024년에 인터뷰한 결과를 AINeedsPlanner 연구로 정리.
- 슬라이드 30의 핵심: 빨간색 표시 부분은 "도메인에서 일이 어떻게 진행되는지"를 확인하는 질문 항목(예: 기업 내 데이터 접근 관련, 클라이언트가 진짜 원하는 것, 도메인에서 무엇으로 성공/실패를 판단하는지). 결론: **"Understanding & involving (target) users is important!"**
- **Why**: AI 전문가는 AI task/metric 언어로, 도메인 전문가는 application task/domain metric 언어로 말하므로 이 간극을 메우려면 사용자/도메인 이해가 선행되어야 한다 (-> Week 3의 task/metric 이분법과 연결).

### 2.5 사람을 고려하지 않으면 생기는 일: 사례 3종 (슬라이드 31-34)

| 사례 | 내용 | 교훈 (강의) | 근거 |
|---|---|---|---|
| Clippit/Clippy (MS Word, 1997) | Smithsonian Magazine(2007) "one of the worst software design blunders in the annals of computing", Time(2010) 최악의 발명 50개 중 3위 | 사람들의 요소/니즈를 반영하지 못해 성공하지 못한 사례 | 슬라이드 32, 전사본 |
| Siri / Bixby | 기능이 있다는 건 알지만 "얼마나 자주, 무엇을 위해" 쓰는가? | 실패(fail) 케이스까지는 아니지만 "모든 걸 다 하지는 않는다"(휴대폰 찾기, 운전 중 전화걸기 정도). "왜 그럴까"를 생각해 보라는 질문 | 슬라이드 33, 전사본 |
| Tay (Microsoft, 2016) | 사람과 상호작용하며 학습하는 Twitter 봇. 사람들이 서둘러 '부적절한' 언어(인종차별, 성차별, 마약 등)를 가르침. 안전장치 부족 | 사용자(악의적 사용자 포함) 행동과 안전장치를 설계에 반영해야 함 | 슬라이드 34, 전사본 |

**Why 이 3개를 묶는가**: Clippy = 사용자 니즈 오해(유용성/방해), Siri·Bixby = 사용 맥락과 빈도의 불일치(채택 문제), Tay = 개방된 사용자 입력에 대한 안전 설계 부재(악용). 세 사례가 "사람 고려 실패"의 서로 다른 유형을 보여 준다고 정리할 수 있다 (분류 방식은 (일): 강의는 개별 사례만 제시).

### 2.6 수업 운영 정보 (슬라이드 36-70) — 시험 범위 밖일 가능성 높지만 정리
- 교수: Dae Hyun Kim, 연세대 CSE(2025.3~), HDIL 소속, 자연어 도구로 사람-사람/사람-AI 소통 지원 연구(Hybrid Space/Metaverse, Data Visualization, AI NPC & Storytelling/Games). KAIST KIXLAB 박사후, Stanford PhD(Maneesh Agrawala, VIS+NL), Caltech BS.
- 수업 대상: AI 전공자와 HCI 전공자를 함께 모으는 것이 목적. AI crash course와 HCI crash course 포함. 코딩 가능 가정.
- 구조(슬라이드 47): Intro(1-2), Segment 1 Crash Courses(3-5), Segment 2 Collaboration/Interaction Basics(6-7), Final Project Discussion(8, 필수 참석), Segment 3 Input/Output Considerations(9-10), Segment 4 Simulating Humans and Persona(11-12), Conclusion(13), Final Presentations & Demos(14-15, 필수 참석).
- **시험 없음**: "'Ability to apply knowledge (projects)' >> 'Ability to retrieve knowledge (exams)'". 전사본: 사람과 관련된 부분이라 "실제로 체험해 보지 않으면 모르는 것들이 있기 때문에" 실습 중심으로 설계.
- 프로젝트: 팀 최대 8명(기대치는 팀 크기에 비례), Lecture 8까지 아이디어. Default project = 사람+AI 시스템 구축 후 소규모 user study. Research project도 가능. 핵심 3요소: (1) 사용자 니즈 이해, (2) 사람을 고려한 AI 응용 개발, (3) 사용자 평가. 산출물: Proposal, Presentation, Demo.
- 성적: Assignments 30 + Project 60 + Attendance 10 = 100. 과제는 "discussion guides"라 제출 여부 중심(무작위 최대 10개 샘플링해 품질 미달 시 0 또는 50%), 지각 제출 불가. Project: Proposal 10, Presentation 25, Demo 25.
- 협업/LLM 정책: 협업자와 협업 방식, LLM 사용 및 사용 방식을 **반드시 명시**. ACM CHI의 LLM 정책 기준을 따름. "hidden LLM instruction incident"(논문에 AI 심사용 숨은 프롬프트 삽입, Nikkei 보도, 17편)를 언급하며 "NOT A JOKE" 강조.
- 출석: 1/3 이상 결석 시 F(공식 기록), 지각 5분 이상 -1, 1시간 이상 -3, 허용 결석 1회(지각 2회 = 결석 1회). 부정출석 포함 모든 학술 부정행위 = F(가담자도 동일).
- API 비용: 학생 KAIST 수업 기준 약 $25(가벼운 사용), 교수 경험상 chaining/이미지 사용 시 수백 달러, "ideally remain under $1000". 전사본: 코드 버그 탓에 하루에 큰 금액이 소진된 사례, 학생 코드 오류로 "분당 2불" 소진 사례를 소개(금액은 전사 오류로 불확실한 부분이 있음).
- HW1: (1) 내가 LLM을 가장 흔하게 쓰는 방식 (2) '특별한' 사용법. (전사본: 가장 흔하게 쓰는 것 3가지, 아무도 이렇게는 안 쓸 것 같은 것 3가지)

---

## 3. 핵심 프레임워크 정리와 사용 시점

1. **Input -> System -> Output + Boundary 모델**: 어떤 AI 시스템이든 "사람이 무엇을 입력하고 무엇을 해석하는가"를 점검하는 출발점. 역사 비교(펀치카드 vs ChatGPT)에 사용.
2. **AI 응용 개발 고려사항 관점(AINeedsPlanner)**: AI 전문가-클라이언트 협업에서 도메인/사용자 정보를 구조적으로 수집할 때.
3. **사람 무시 실패 3유형(Clippy/Siri·Bixby/Tay)**: 사례형 서술 문제에서 "왜 사용자 이해가 필수인가"를 논증할 때.

## 4. 교수 강조점 요약
- "Humans have always been somewhere in the picture!"
- 경계는 이동할 뿐 없어지지 않는다 -> 항상 새로 연구할 것이 있고, 사람에 대한 fundamental은 유지된다.
- 사용자 이해와 참여(Understanding & involving users)가 AI 개발에서 중요하다.
- 시험 대신 적용(프로젝트). LLM 사용과 협업은 반드시 투명하게 보고.

## 5. 유의사항 / 갭
- 전사본은 슬라이드 약 21번 이후만 커버하며 오인식이 심하다. 확정이 어려운 문장은 "추정" 또는 "불확실"로 표기했다.
- 오프닝 SNL 클립의 의도, 슬라이드 28 두 사례의 구체 내용은 확인 불가.
