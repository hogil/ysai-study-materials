# HCI 자습서 검증 보고서 (textbook 01-04, essay_questions.md)

방법: PyMuPDF로 4개 슬라이드 덱 전체 텍스트 추출 + 이미지 많은 페이지 렌더링 확인(W1 p24/27/29, W2 p7/9/10/11, W3 p6, W4 p41/54), Week1/Week3 전사본 전문 대조. 원본과 교재 파일은 수정하지 않음.
참고: Week3 전사본(2026-09-15, 55분)은 Week3 강의 한 편뿐이며 다른 주제가 섞여 있지 않다. Week1 전사본(2026-09-01, 37분)도 Week1 한 편이며 슬라이드 ~20(less capable machines) 중반부터 시작한다.

---
## 0. 지정 점검 항목 결론

### 0-1. "인구 70% vs 10%" 결정: 교재 결정(10% 채택, 70% 보류)은 옳다. 근거 보강 가능.
- 슬라이드 W2 p7: "Roughly 10% of world adult population (double-counts exist)". 같은 슬라이드 그래프 y축은 Users (millions) 0-800이고 마지막 점이 약 770-780M.
- 전사본 W3 00:00: "5년도만 해도 전체 인구의 약 70% 정도가 LM을 쓰고 있다".
- 판정: 약 7.7억 명 = 세계 성인 인구의 약 10%이므로, 전사의 "70%"는 "약 7억(명)/10%"의 오인식일 가능성이 높다(추정). 교재 02장 2.1은 "슬라이드 10% 기준, 70%는 확인 불가"로 처리했으므로 타당. 개선안: "그래프가 약 7-8억 명을 가리키며 이것이 10%에 해당하므로 70%는 오인식 추정"이라는 근거 한 줄 추가.
- 03장은 이 불일치를 언급하지 않음(02장 참조) - 문제 없음.

### 0-2. 100 GWh 에너지 노트: 교재의 검산은 대체로 정확. 증거 일부 누락.
- 슬라이드 W2 p12: "2.6B queries/day * 40 Wh ~ 100 GWh. Very roughly ... 1 million American homes in a year". 교재 인용 정확.
- 산수: 2.6e9 x 40 Wh = 104 GWh(하루). 미국 가구 연 약 10.5 MWh 가정 시 100 GWh는 약 9,500 가구-년, 하루 104 GWh를 1년으로 환산(약 38 TWh)하면 약 360만 가구-년. 교재 서술("연간 약 1만 가구분 / 일->연 환산 시 수백만 가구분")과 일치. 슬라이드의 "100만 가구/년"은 단위 혼동 또는 거친 어림이라는 교재 판단 타당. (일) 태그 올바름.
- 누락(MED): W2 p11의 막대그래프(De Vries)는 Google search 약 0.3 대비 ChatGPT 약 2.9, BLOOM 약 4, AI-powered Google search 약 7-9로 "검색 대비 LLM 전력" 비교를 보여 준다. W3 전사본 00:00도 교수가 구글 검색은 LLM의 수십~수백 분의 1이라고 언급(수치는 전사 불확실). 교재 02장 2.4는 이 비교를 다루지 않는다. 또 기사 제목의 "up to 40 Wh"와 그래프 수치는 단위/출처가 달라 보이므로 섞어 인용하지 말라는 주의가 필요.

### 0-3. "시험 없음"(W1 슬라이드 48): 맞다. 다만 교재 전반의 "시험 대비" 프레이밍은 과함.
- 슬라이드 48 원문: "As you have noticed, no exams for this class! For the knowledge covered in this class: 'Ability to apply knowledge (projects)' >> 'Ability to retrieve knowledge (exams)'". 전사본 W1 16:48도 "시험은 없을 예정"(어조는 다소 약함), "체험해 보지 않으면 모르는 것들이 있어 체험하도록 설계" 확인. 교재 01장 정확.
- 슬라이드 48 자체에는 성적/과제 언급이 없다. 성적/과제는 슬라이드 58-68, 전사본 24:00-30:18.
- 교재 01장 대조: 배점 30/60/10 OK; 과제 "최대 10개 무작위 샘플링, 0% 또는 50%" OK; 지각 제출 불가 OK; 프로젝트 10/25/25 OK(5점 단위 채점은 누락); 출석 -1/-3, 허용 결석 1회, 지각 2회=결석 1회 OK; 과제 동일 가중치(누락).
- 누락(MED): 슬라이드 59 "I will only curve up, not down", 등급 예시(97=A+, 96=A 이상, 93=A- 이상, 89=B+ 이상, 78=C+ 이상; 96/97 표기는 슬라이드 자체가 어색하므로 인용 시 주의). 전사본 25:17 부근 "93이면 A- 이상"도 일치.
- 02-04장과 essay_questions의 "시험 서술형" 프레이밍은 각 파일이 "가상 출제"라고 고지하므로 허위는 아니나, 04장 머리말 "시험 서술형 출제 가능성이 가장 높은 장"은 근거 없는 추측(LOW-MED).

### 0-4. essay_questions.md 정확성
사실 오류는 없고 보완 1건.
- B1(MED, 보완): 사용 분포를 "Practical Guidance 28.3%, Seeking Information 21.3% 등"으로만 제시. 슬라이드 9(렌더 확인)에서 Writing 28.1%(Edit/Critique 10.6, Personal writing 8.0, Translation 4.5, Argument/Summary 3.6, Fiction 1.4), Technical Help 7.5%, Self-Expression 4.3%, Multimedia 6.0%가 선명하게 보인다. Writing/Technical Help는 업무성 과업이라 B1 "한계" 논거로 쓸 수 있다.
- B3: (일) 태그 적절.
- A1-A5, C1-C8, D1-D8, E1-E8: 슬라이드/전사본과 일치(Within/Between 장단점, Likert 비모수, IRB 항목, 모집 규칙 10/12/20/30, C6 자율주행 제동 지연 = 전사본 46:19). D4 "Within: 적은 인원"은 W4 p54 렌더에서 Within 열에 "+ fewer participants"로 확인됨.

---
## 1. 01장 (Week 1)

### (1) 슬라이드-전사본 매핑
대체로 정확. 세부: 00:00-02:20 -> p20-26; 02:56-04:48 -> p27-30; 04:48-07:57 -> p31-35(Clippy/Siri/Tay); 07:57-10:18 -> p36-41; 10:49 -> p42; 12:55-15:23 -> p45; 15:39-18:09 -> p47-49; 18:09-23:49 -> p51-57; 24:00-30:18 -> p58-68; 32:36-35:44 -> p69-70; 35:53- -> p71-72.

### (2) 틀린/근거 없는 주장
- H1 (HIGH) 2.4: "슬라이드 28-29: 왼쪽은 AI로 암을 발견한 사례, 오른쪽은 스트레스(시험 등) 관련 AI 활용 사례(... 확정 불가)". 렌더 결과 슬라이드 27이 Guardian "New artificial intelligence tool can accurately identify cancer" + WSJ "AI-Enabled Cheetos Offer Promise of the Perfect Puff"이다. 전사본의 "스트레스/크라치"는 Cheetos/crunch 오인식이고 "시험"은 추측이다. 번호도 틀렸다: 슬라이드 28은 AINeedsPlanner 3단계 도식(Phase 1 Collaboration Preparation: Client-side plan = Goals/Expectations/Resources -> Phase 2 Main Discussion: Client -> AI Expert info -> Phase 3 Execution Preparation: Technical Approach), 슬라이드 29는 고려사항 지도(Dataset, Model Needs, Budget/Resources/Framework, Client-AI Expert Agreement, Defining Success, Understanding of the Current Situation, Target User & Use Case, Project & Client Characteristics). 5절 "슬라이드 28 두 사례 구체 내용 확인 불가"도 틀린 갭 진술. 수정: "슬라이드 27 = 암 식별 + AI 치토스; 28 = 3-phase 협업 도식; 29-30 = AINeedsPlanner 카테고리".
- L1 (LOW) 2.3 "베이 모 = 로봇청소기 추정": 전사본 00:54 맥락(지도/경로탐색)과 부합, 추정 표기 적절.
- L2 (LOW) 슬라이드 18 "Hidden Figures (2007)"는 슬라이드 자체의 연도 오기(영화는 2016). 교재는 연도를 쓰지 않아 OK, 인용 시 주의 주석 권장.
- 슬라이드 24 렌더로 (4) "코딩 어시스턴트" 근거(GitHub Copilot 화면) 확인: 지지됨.
- 교재의 슬라이드 15/26/32-34 인용, Clippy/Time 3위, Tay 설명, 출석/비용 수치는 슬라이드와 일치. 전사본 비용 금액은 교재가 "불확실" 표기(적절).

### (3) 누락
- MED 슬라이드 59-60: 등급 곡선(curve up only), 과제 동일 가중치.
- MED 슬라이드 66-67: 출석 예외(첫 수업 불참 무감점, 필수 출석 수업은 허용 결석 1회 대상 아님, 사유 사전 신고 기한 2일 전 11:59pm KST, 군 훈련 예외, 예측 불가 사유는 인지 즉시 보고). 전사본은 "11시 55분"으로 들리나 슬라이드 11:59 우선.
- MED 슬라이드 68: 부정행위 F(가담자 포함), 중도 퇴실 시 사전 메시지, 체크 후 5분 착석, ">20명 F 처리 경험".
- MED 슬라이드 49 / 전사본 17:56: 16주지만 공식 15회, 휴강 1회(11월 3일 유력).
- LOW 슬라이드 53-54 / 전사본 19:22-20:27: 1-8인(혼자도 가능), 팀 갈등 비개입, 무임승차 부담; 전사본 31:15 과거 프로젝트 예(글쓰기 질문 AI, AI 종교 프로젝트, 50 에이전트 자원 경쟁; 상세 불확실).
- LOW 슬라이드 41(연락처, D718, 예약제 면담), 57(LearnUs/Slack), 42(수강생 배경 질문), 전사본 35분 부근 "5800만 원"(GPU 구매 비용 추정, 불확실).

### (4) 태그 정직성
양호. 다만 H1은 "확정 불가"로 두었으나 슬라이드를 렌더하면 확정 가능했다. 2.6 "시험 범위 밖일 가능성 높지만"은 시험이 없으므로 표현 모순(LOW).

### (5) 미커버 슬라이드
p41, p42 일부, p49, p57, p59, p66-68 세부, p3/5 SNL(추측 금지로 적절).

### 판정: 조건부 통과. H1 수정 + 성적/출석 보강 필요.

---
## 2. 02장 (Week 2)

### (1) 매핑
슬라이드 전용 + W3 전사본 00:00-01:55 회고 보충: 올바름. W3 p2-4는 W2 p9-11 재게시, W3 p5는 토론 결론, W3 p6은 칠판 사진(User intent, Multimodality+Content, Personalization, Planning/ideation, Responsibility)으로 전사본 01:02의 항목 나열과 일치, 즉 교재 2.7 목록은 사진으로 지지된다(교재는 사진 언급 없음).

### (2) 오류/근거 부족
- H2 (MED-HIGH) 2.3: "슬라이드 9-10 차트 ... 일부 막대(Relationships/Personal Reflection, Data Analysis 등)는 가려져 읽기 어려움". 슬라이드 9는 가려지지 않은 전체 차트: Writing 28.1%, Technical Help 7.5%(Programming 4.2, Math 3.0, Data Analysis 0.4), Self-Expression 4.3%(Greetings 2.0, Relationships/Personal Reflection 1.9, Games/Role Play 0.4), Multimedia 6.0%, Other/Unknown 4.6%. 교재는 최대급 범주 Writing을 빠뜨렸고 "읽기 어려움"이라는 갭 진술이 틀림.
- M2 (MED) 2.4 에너지: 0-2 참조(Google search 비교 그래프 누락).
- 인용(De Vries Joule 2023, Tom's Hardware, 2.6B x 40Wh, 2-track 문구, 10%)은 슬라이드와 일치.

### (3) 누락
구글 검색 비교(그래프 수치, 교수 발언), 사용자 수 그래프의 절대 수치(약 7-8억).

### (4) 태그 정직성
양호(70% 처리, (일) 검산). 단 H2의 "판독 불가"는 사실과 다름.

### (5) 미커버: p9 세부 범주, p11 그래프 수치.

### 판정: 조건부 통과. 슬라이드 9 전체 수치 반영, 에너지 그래프 보완.

---
## 3. 03장 (Week 3)

### (1) 매핑: 정확
전사본 00:00-01:02 -> p2-5; 01:02-06:49 -> p6-11; 06:49-09:50 -> p12-18; 10:02-18:54 -> p19-29; 18:54-26:25 -> p30-41; 27:07-30:15 -> p42-47; 30:15-48:29 -> p48-68; 48:38-53:03 -> p69-73; 53:03-54:09 -> p74-77; 54:09- -> p78. 교재는 p78을 매핑하지 않음.

### (2) 오류/근거 부족
- M3 (MED) 2.5: "6주차 전후 강의에서 더 깊게 다룰 예정(Segment 3, I/O considerations)". 전사본 29:12는 "한 6주 차였나 100대 정도 렉처"(교수 본인 불확실, "10강 정도" 오인식 추정). W1 슬라이드 47에서 Input/Output은 Segment 3 = Lecture 9-10이므로 "6주차"와 충돌. 수정: "Segment 3(Lecture 9-10); 교수는 6주차라 말한 듯하나 불확실".
- L4 (LOW) 2.1 오남용 사례를 모두 "학생들"로 표기: 슬라이드 8만 "with my students", 슬라이드 9(BibTeX, 그림)는 "outside the lab".
- L5 (LOW) "SVD(전사본: Netflix Prize 같은 추천)": 전사본은 "루피댄스 데이터셋 ... 넷플릭스에서"(오인식). Netflix Prize 명명은 추정이므로 (일)/추정 표기 필요.
- L6 (LOW) "AlphaGo도 RL": 전사본 그대로이나 실제로는 지도학습 사전학습 병행 - (일) 주석 가능.
- 정의, 지표 공식, 3모델 표, LLM 기법, 데이터 유형은 슬라이드와 일치. 수치 오류 없음.

### (3) 누락
- MED 전사본 00:00 구글 검색 대비 전력 발언 및 오버킬 논의 요지(02장에도 없음).
- LOW 슬라이드 78 보충 활동(GitHub csi6312-crash-course-nl-vis, LLM 디렉터리), 슬라이드 41 recap 표, 전사본 22:03 "AI metric은 AI task 결정과 함께 정해지는 경우가 많다", 슬라이드 10 "use it if I am convinced myself", W3 p6 칠판 사진.

### (4) 태그 정직성: 양호. M3, L5에서 추정이 전사 사실처럼 보임.

### (5) 미커버: p2-6, p26 이미지, 모델 비교 그림(p54/57/63/68), p61-62 그림, p76 그림, p78.

### 판정: 통과. 정확도 가장 높음. M3 수정만 필요.

---
## 4. 04장 (Week 4)

### (1) 매핑: 슬라이드 전용 선언 정확, 구간 구분(2-7, 8-12, 14-15, 16-31, 32-62, 63-89, 90-94, 95-97) 일치.

### (2) 오류/근거 부족
- M4 (MED) 슬라이드 61 해석: 교재는 "Quantitative vs Qualitative x Macroscopic vs Microscopic"로 적었으나 슬라이드 58은 "Important source of the macroscopic patterns"(정량), 59는 "Important source of the microscopic patterns"(정성)이라는 대응을 명시. 교재는 60의 "엄격한 이분법 아님"만 쓰고 이 대응을 누락.
- L7 (LOW) 2.4(2): Study Probe/Wizard-of-Oz 예시 오배정. 슬라이드 41 렌더: (Technical) Study Probe = Xu et al. CHI 2026(시공간 인식 멀티모달 대화형 검색), Wizard-of-Oz = Hong et al. DIS 2024(메타버스 onboarding agent, Wizard's Room 도식). 교재는 둘 다 Probe 예시로 묶음.
- L8 (LOW) 머리말 "시험 서술형 출제 가능성이 가장 높은 장": 근거 없음.
- 확인된 정확 항목: 정의 인용, ACM 인용, Mackinlay 1986, Crichton CHI 2021, Strasnick CHI 2019, DiaryPlay baseline 4종, gold label/외부 평가자, Within/Between(Within = + direct comparisons, + fewer participants, - learning effect, - longer sessions; Between = + no learning effect, + shorter sessions, - n times more, - no direct comparisons), IRB 항목, 모집 규칙 10/12/20/30, 2인 1조, 수업 프로젝트 1-3/4+ 기준, 11월 3일 휴강, CITI 과제. (일) 표기(Likert Why, IRB 명칭)는 적절.

### (3) 누락
- MED: M4. 슬라이드 12의 "I am reasonable about your reasons for missing class + I am not afraid to fail students".
- LOW: 슬라이드 14 목표, 슬라이드 70 "Assignment 2가 IRB 이해에 도움".

### (4) 태그 정직성: 양호(전사본 없음 명시, 슬라이드 문구를 강조점으로 대체한다고 고지). L7은 오배정.

### (5) 미커버: p19-20, p23-24, p26, p36(반복), p40 이미지, p56 이미지. 의미 있는 텍스트 슬라이드는 거의 전부 커버.

### 판정: 조건부 통과. M4, L7 수정.

---
## 5. 심각도 요약

| 등급 | 개수 | 항목 |
|---|---|---|
| HIGH | 1 | H1 (01장 슬라이드 27-29 사례/번호 오기, "스트레스(시험)" 오해) |
| MED | 8 | H2 (02장 슬라이드 9 차트 오진술, MED-HIGH); 에너지 그래프/구글 검색 비교 누락(02/03장); M3 (03장 6주차); M4 (04장 정량-거시/정성-미시); 01장 성적 곡선 누락; 01장 출석 예외 누락; 01장 부정행위/휴강 세부 누락; essay B1 보완 |
| LOW | 약 10 | L1-L8, 01장 연락처/Slack/팀 정책/프로젝트 예시, 03장 슬라이드 78, 04장 머리말 프레이밍 |

### 장별 최종 판정
- 01장: 조건부 통과 (H1 수정, 성적/출석 보강)
- 02장: 조건부 통과 (슬라이드 9 수치, 에너지 그래프)
- 03장: 통과 (M3 한 곳)
- 04장: 조건부 통과 (M4, L7)
- essay_questions.md: 통과 (B1 보강 권장)
- 지정 항목: 70% vs 10% 결정 타당; 100 GWh 노트 타당(그래프 보강); "시험 없음" 정확
