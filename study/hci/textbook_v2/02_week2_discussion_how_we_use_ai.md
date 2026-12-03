# 02. Week 2 — 토론: 우리는 AI를 어떻게 쓰는가 [v2]

> 출처: `Week2/Lecture_2.pdf`(15장). **Week 2 전사본은 없다.** 이 장은 슬라이드 전용 노트이며, Week 3 전사본 도입부(약 0:00-6:49)의 회고로 일부를 보충했다.
> 태그: **태그 없음 = 슬라이드/강의**, **(일) = 일반 지식 또는 입문자용 내 해설**. 입문 해설 블록("쉬운 정의/왜 필요한가/작동 순서/예시/헷갈리는 점")은 별도 표기가 없어도 대체로 (일)이다. 강의 사실은 슬라이드 번호를 붙였다.
> 시험은 없다(W1 슬라이드 48). 이 장은 "슬라이드의 주장과 그 근거를 비판적으로 읽는 연습"을 위한 것이다.
> v2 변경: 슬라이드 9의 차트가 **가려지지 않은 전체 차트**임을 확인하여 모든 수치를 반영했고(H2), 에너지 그래프(슬라이드 11)와 "구글 검색 대비" 비교를 추가했다(M2).

---

## 0. 이 장의 흐름 (한 문단)
"세계 성인의 약 10%가 ChatGPT를 쓴다(슬라이드 7). 사람들이 실제로 무엇에 쓰는지 보니(슬라이드 9) 상당수는 초강력 AI가 필요 없는 일이다(슬라이드 10). 그런데 큰 모델은 전기를 많이 쓴다(슬라이드 11-12). 그렇다면 모델 성능 경쟁만이 답일까? 필요한 곳엔 더 유능한 AI, 일상 과업엔 상호작용/응용 설계(슬라이드 13)." 이것이 Week 2의 논증이다.

---

## 1. 토론형 수업 (Discussion session) — 슬라이드 4-5

### 쉬운 정의
숙제(HW1)에서 내가 쓴 것을 출발점으로 옆 사람과 이야기하고, 오른쪽에 앉은 사람이 토의 내용을 공유 문서에 기록하는 수업 방식. "Same method in the future"(앞으로도 같은 방식).

### 왜 필요한가 (일)
혼자 쓴 목록은 "내가 이미 아는 용도"에 머문다. 남의 용도를 들으면 잊었던 내 용도가 떠오른다(슬라이드 8: "sharing ideas spark new thoughts" 취지).

### 작동 순서
1. HW1 내용을 꺼낸다. 2. 옆 사람과 비교한다. 3. 오른쪽 사람이 기록한다. 4. 전체가 공유한다.

### 예시 (일)
내가 "번역, 코드 설명"만 썼는데 옆 사람이 "여행 일정 짜기"를 말하면 "나도 그런 걸 했었지"가 떠오른다.

### 헷갈리는 점
이 토론은 시험용 정답을 만드는 것이 아니라 교수와 학생이 함께 "수업의 방향"을 만드는 도구다(W1의 "WE will be building this class together").

### Check yourself
Q. 기록은 누가 하는가? A. 오른쪽에 앉은 사람.

---

## 2. 전제: 사용자가 폭증했다 — 슬라이드 6-7

![슬라이드 7: The Premise - ChatGPT 사용자 증가 그래프](figures/w2_p07.png)

### 초보자용 그림 읽기
1. 가로축은 2023년 1월부터 2025년까지의 시간, 세로축은 Users (millions), 0에서 800까지다.
2. 선이 처음엔 완만하다가 2025년에 가파르게 오른다. 가장 오른쪽 빨간 원의 점이 약 770-780(백만 명)이다.
3. 오른쪽 문구: "Roughly 10% of world adult population (double-counts exist)". 중복 집계가 있다는 단서가 붙어 있다.
4. 정리: 약 7.7억 명 ≈ 세계 성인 인구의 약 10%. 출처: Chatterji et al., NBER 2025 "How People use ChatGPT".

### 70% vs 10% 문제 (지정 점검 항목 결론)
- Week 3 전사본 00:00에 "5년도만 해도 전체 인구의 약 70%가 LM을 쓰고 있다"는 문장이 있다. 슬라이드는 10%다.
- 그래프의 끝점이 약 7-8억이고 이것이 10%에 해당하므로, 전사의 "70%"는 "약 7억(명)"이 "70%"로 잘못 인식된 것으로 **추정**된다(확정 불가). 따라서 **10%를 기준**으로 삼는다.

### 왜 이 전제가 필요한가
토론의 질문이 "그 10%에 속한 우리는 실제로 무엇에 쓰는가"이므로, AI가 이미 대중 도구라는 사실이 먼저 필요하다. W1의 "technical specific tool → everyday general tools" 이야기와 연결.

### 헷갈리는 점
- 7.7억 "사용자 수"와 "세계 성인의 10%"는 중복 계정/복수 기기 때문에 정확히 같지 않다. 슬라이드가 "double-counts exist"라고 적은 이유다.

### Check yourself
Q. 70%인가 10%인가? A. 슬라이드 기준 약 10%(그래프 끝점 약 7-8억 명). 전사본의 70%는 오인식 추정.

---

## 3. Discussion 1 (슬라이드 8)
질문: "(특권층 10%에 속한다고 가정하고) LLM/AI를 주로 무엇에 쓰는가? 보너스: 그 용도가 전체 사용의 몇 %인가?" HW1 내용으로 시작해 대화로 잊은 용도를 떠올린다.

---

## 4. Thought Bit 1: 실제 사용 분포 (슬라이드 9-10) — v2 전면 수정

![슬라이드 9: How People Use ChatGPT 사용 분류 차트](figures/w2_p09.png)

### 초보자용 그림 읽기
1. 이 차트는 막대 하나가 "대분류"이고 그 안의 칸이 "소분류"다. 칸의 높이가 비중이다. 가려지거나 잘리지 않은 **전체 차트**다.
2. 가로로 읽을 때 큰 막대 순서: **Writing 28.1%**, **Practical Guidance 28.3%**, **Seeking Information 21.3%**가 가장 큰 3개다. (28.3 > 28.1이므로 Practical Guidance가 근소하게 1위, 그러나 Writing이 사실상 같은 크기)
3. 각 막대의 세부는 아래 표다.

| 대분류 | 비중 | 소분류 (비중) |
|---|---|---|
| Practical Guidance | 28.3% | Tutoring or Teaching 10.2, How To Advice 8.5, Health/Fitness/Beauty/Self Care 5.7, Creative Ideation 3.9 |
| Writing | **28.1%** | Edit or Critique Provided Text 10.6, Personal Writing or Communication 8.0, Translation 4.5, Argument or Summary Generation 3.6, Write Fiction 1.4 |
| Seeking Information | 21.3% | Specific Info 18.3, Purchasable Products 2.1, Cooking and Recipes 0.9 |
| Technical Help | **7.5%** | Computer Programming 4.2, Mathematical Calculation 3.0, Data Analysis 0.4 |
| Multimedia | 6.0% | Create an Image 4.2, Generate or Retrieve Other Media 1.1, Analyze an Image 0.6 |
| Other / Unknown | 4.6% | Other/Unknown 4.1, Asking About the Model 0.4 |
| Self-Expression | 4.3% | Greetings and Chitchat 2.0, Relationships and Personal Reflection 1.9, Games and Role Play 0.4 |

(소분류 합이 대분류와 0.1 정도 어긋나는 것은 슬라이드 수치의 반올림 때문이다 — (일) 설명.)

### 교수 코멘트 (슬라이드 10)
"A large proportion of these tasks do NOT require a super-powerful AI. GPT-3 could already do it..." 슬라이드 10은 같은 차트에 이 문구를 얹은 것이다.

### 왜 이 해석이 가능한가 (일)
정보 검색, 튜터링, 조언, 레시피 같은 과업은 복잡한 추론이나 도구 사용보다 일반적인 언어 생성/지식 회상으로 해결되는 비중이 크다. 슬라이드는 결론만 제시하므로 이유 설명은 (일)이다.

### 이 차트가 던지는 숨은 쟁점 (일, B1 보강)
- **Writing 28.1%와 Technical Help 7.5%**는 업무/학업성 과업이다. "일상은 저난도"라는 주장에 대한 반례 후보이며, Week 3 회고(교수: 생각보다 높은 수준의 업무)와 이어진다.
- 반대로 Seeking Information의 "Specific Info 18.3%"는 검색으로도 충분히 해결되는 과업의 크기를 보여 준다.

### 헷갈리는 점
- "GPT-3로도 가능"은 "모든 과업이 쉽다"가 아니라 "큰 비율"이라는 뜻이다("A large proportion").
- 대분류 비중을 "난이도"로 읽으면 안 된다. 차트는 **무엇에 쓰는가**의 분포이지 난이도 분포가 아니다.

### 비교표: "저난도 일상" vs "고난도 업무" (일)
| | 일상 과업 후보 | 업무/연구 과업 후보 |
|---|---|---|
| 차트 대분류 | Seeking Information, Practical Guidance 일부, Self-Expression | Writing(편집/비평 등), Technical Help |
| 필요한 모델 | 작은/가벼운 모델로 충분한 경우 많음 | 더 유능한 모델이 필요한 경우 있음 |
| 위험 | 낮음 | 높음(검증, 책임) |

### Check yourself
1. Q. 슬라이드 9에서 Writing의 비중과 최대 소분류는? A. 28.1%, Edit or Critique Provided Text 10.6%.
2. Q. Technical Help의 비중과 구성은? A. 7.5%(Programming 4.2, Math 3.0, Data Analysis 0.4).
3. Q. 슬라이드 10의 코멘트는? A. 이 과업 대다수는 초고성능 AI가 필요 없다, GPT-3도 가능했다.

---

## 5. Thought Bit 2: 에너지 발자국 (슬라이드 11-12) — v2 보강

![슬라이드 11: 검색 vs AI 전력 그래프와 GPT-5 기사](figures/w2_p11.png)

### 초보자용 그림 읽기
1. 왼쪽 막대그래프(출처: De Vries, Joule 2023)는 서비스별 **요청 1건당 전력 소비**를 비교한다. 세로축 눈금은 0-10이고, 축 이름은 작아서 렌더에서 읽기 어렵다(De Vries 논문은 Wh 단위로 알려져 있음 — (일), 단위는 원문 확인 권장).
2. 막대 값은 대략: Google search 약 0.3, ChatGPT 약 2.9, BLOOM 약 4, AI-powered Google search 약 6.9(New Street Research 추정)와 약 8.9(SemiAnalysis 추정). 판독값이므로 "약"으로 읽는다.
3. 읽는 법: ChatGPT 한 번의 질의는 검색 한 번의 대략 **10배**(2.9/0.3). AI를 검색에 붙이면 더 커진다는 추정이 옅은 파란색 막대다.
4. 오른쪽 기사 제목("GPT-5 응답 최대 40 Wh, GPT-4의 최대 8배", Tom's Hardware 2025-08-14)은 **다른 출처, 다른 모델, 다른 시점의 추정**이다. 왼쪽 그래프의 2.9(ChatGPT)와 오른쪽의 40 Wh를 같은 단위·기준으로 섞어 비교하면 안 된다.
5. Week 3 전사본 00:00에서 교수가 구글 검색은 LLM의 수십~수백 분의 1이라고 언급한 듯하나 수치는 전사가 불확실하다. 그래프의 약 10배와 일치하지 않으므로 전사 수치는 인용하지 않는다.

### 슬라이드 12의 계산
- 2.6B queries/day × 40 Wh ≈ 100 GWh. "Very roughly the amount of energy consumed by 1 million American homes in a year". 그리고 "this is just ChatGPT + 2025!"

![슬라이드 12: 에너지 계산](figures/w2_p12.png)

### 검산 (일)
- 2.6×10⁹ × 40 Wh = 1.04×10¹¹ Wh = 약 104 GWh. 이 값은 **하루** 기준이다.
- 미국 가구 1년 전력 소비를 대략 10-11 MWh로 보면, 100 GWh는 약 1만 가구의 1년치다. 하루 104 GWh를 1년로 늘리면(약 38 TWh) 약 수백만 가구(약 360만)분이다.
- 즉 "100 GWh ≈ 100만 가구/년"은 일 단위와 연 단위를 섞은 거친 어림이다. 슬라이드도 "very roughly"라고 적었다. 이 검산과 가구 수치는 강의가 아니라 (일)이다.

### 왜 에너지를 다루나
"최신 대형 모델이 필요 없는 과업이 많은데도 모든 요청에 큰 모델을 쓰면 자원 낭비"라는 슬라이드 13 논지의 근거다.

### 작동 순서: 크기 추정(Fermi 추정) 방법 (일)
1. 한 건당 에너지(Wh)를 정한다. 2. 하루 건수를 곱한다. 3. 단위를 맞춘다(Wh → GWh: 10⁹ Wh = 1 GWh). 4. 비교 대상(가구)의 연 소비로 나눈다. 5. 불확실성(출처, 모델)을 적는다.

### 헷갈리는 점
- Wh(에너지)와 W(전력)는 다르다. 40 Wh는 "에너지 40와트시"이다.
- 한 건당 40 Wh는 "최대" 추정이며 평균이 아니다(기사 제목: up to 40 Wh).

### Check yourself
1. Q. 2.6B × 40 Wh는 얼마인가? A. 약 104 GWh(하루).
2. Q. 슬라이드의 "100만 가구/년"은 왜 조심해야 하나? A. 일/연 단위와 가구 기준이 모호하다((일) 검산: 100 GWh는 약 1만 가구-년).
3. Q. 그래프에서 ChatGPT는 Google search의 몇 배인가? A. 약 10배(약 2.9 vs 0.3, 판독값).

---

## 6. "So..." 교수의 개인 견해와 2-track (슬라이드 13)

### 쉬운 정의
- 우리가 "슈퍼 파워 AI"의 능력을 다 쓰지 못한다면, 더 유능한 모델 만들기만이 답은 아닐 수 있다. **2-track**: (1) 필요한 곳(업무, 연구)에는 더 유능한 AI, (2) 일반적·저위험 일상 과업은 모델 능력 경쟁에서 벗어나 **Interactions? Applications?**로 초점 이동. 슬라이드는 이를 "Personal thought"(개인 의견)로 표기했다.

### 왜 HCI 수업에서 중요한가
이 수업의 정당성이다. 모델 성능이 아니라 상호작용/응용 설계가 일상 과업에서 가치를 만든다는 주장.

### 작동 순서 (논증 구조)
사용 분포(슬라이드 9) → 대다수 과업이 저난도(슬라이드 10) → 큰 모델은 에너지 비용이 큼(11-12) → 일상 과업에는 모델 향상보다 상호작용/응용(13) → 단, 업무/연구엔 계속 발전 필요(W3 회고).

### 예시 (일)
- Track 1: 논문 초안 검토, 코드 리팩터링 → 더 정확한 모델이 필요.
- Track 2: 레시피 문의, 일정 정리 → 가벼운 모델 + 더 좋은 화면/흐름(상호작용)으로 해결.

### 헷갈리는 점
- 2-track은 "모델 연구를 하지 말자"가 아니다. 두 번째 트랙의 질문이 "더 큰 모델을 만들까?"에서 "어떻게 쓰이게 할까?"로 바뀐다는 뜻이다.
- 교수의 개인 의견이지 학계 합의가 아니다.

### 비교표
| | Track 1 | Track 2 |
|---|---|---|
| 대상 | 업무, 연구 | 일상, 저위험, 범용 |
| 초점 | 더 유능한 AI | Interactions / Applications |
| 연결 | W3 회고의 한계 6개 | W1 "일상 범용 도구" |

### Check yourself
Q. 슬라이드 13의 두 트랙은? A. 업무/연구에는 더 유능한 AI, 일상 저위험 과업은 상호작용/응용으로 초점 이동(개인 의견).

---

## 7. Discussion 2 (슬라이드 14-15)
"So... do we, as a class, need the next GPT? 당신이 써 온 '특별한' 사용 사례는?" 슬라이드 15 "What is Our Conclusion for Today?"는 학생이 결론을 만들도록 열어 둔 질문이다.

---

## 8. Week 3 전사본 회고로 보충된 토론 결과 (전사본 있음, 오인식 포함)

![W3 슬라이드 6: 지난 시간 토론 결과를 정리한 칠판 사진](figures/w3_p06.png)

### 초보자용 그림 읽기 (W3 슬라이드 6)
1. 칠판 왼쪽 세로 목록은 영어로 "User intent, Multimodality + Content, Personalization, Planning/ideation, Responsibility"다.
2. 오른쪽의 한글 목록은 학생들이 말한 용도(보고서 작성/요약, 코딩/게임, 학습, 과제, 검색, 상담, 번역, 아이디에이션, 메일 작성, 데이터 분석 등으로 보임)다. 글씨가 일부 흐려 정확히 읽기 어렵다.
3. 읽는 법: 한글 열 = "우리가 AI를 쓰는 용도", 영어 열 = "아직 AI가 부족한 점"으로 이해하면 된다(전사본 01:02의 항목 나열과 일치).

### 내용
- 교수 회고: 보고서 작성부터 문헌 조사, 메일 작성까지 다양하게 쓰며 생각보다 **높은 수준의 업무**를 하고 있다(W3 슬라이드 5: "We do seem to have various use cases, some of which do require continuing advancement of AI!").
- LLM이 여전히 못하는 점으로 논의된 것: 의도 파악(intent capturing), 멀티모달리티와 컨텐츠, 개인화, 플래닝/아이디에이션, 책임 소재.
- 결론: "overkill 아닌가"에 대한 반(半) 결론은 일상 과업은 가벼운 모델로 충분한 부분이 많지만 업무/연구에는 계속 발전이 필요하다는 **양쪽 모두**.

### 용어 쉬운 설명 (일)
| 용어 | 뜻 | 예 |
|---|---|---|
| intent capturing | 사용자가 정말 원하는 것을 알아내는 능력 | "짧게" 요청했는데 어느 정도인지 못 맞힘 |
| multimodality | 글, 이미지, 음성 등 여러 입력 | 사진 + 질문 |
| personalization | 사용자 개인에 맞춤 | 내 글투 반영 |
| planning/ideation | 계획, 아이디어 생성 | 연구 주제 도출 |
| responsibility | 결과의 책임 소재 | AI가 틀리면 누구 책임인가 |

### Check yourself
Q. 토론에서 나온 LLM의 미흡점 다섯 가지는? A. 의도 파악, 멀티모달리티, 개인화, 플래닝/아이디에이션, 책임 소재.

---

## 9. 교수 강조점 (슬라이드 문구)
- "A large proportion of these tasks do NOT require a super-powerful AI."
- 개인 의견임을 명시한 2-track.
- 결론은 학생과 함께 만든다.
- 다양한 사용 사례가 있고 일부는 AI의 지속적 발전이 필요하다(W3 슬라이드 5).

## 10. 유의사항 / 갭
- Week 2 강의 음성은 없다. 학생들이 실제로 말한 사례는 문서화되지 않아 창작하지 않았다.
- 차트 수치는 슬라이드 렌더(DPI 80)에서 읽었다. 에너지 그래프 막대 값은 판독 근사값이며, 인용할 때는 원문(De Vries 2023)을 확인하는 것이 안전하다.
