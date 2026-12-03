# 02. Week 2 — Discussion: How We Use AI

> 출처: `Week2/Lecture_2.pdf` (15장). **Week 2 전사본은 없다.** 따라서 이 장은 **슬라이드 전용 노트**이다. 단, Week 3 전사본의 도입부(약 0:00-6:49)에서 교수가 지난 시간(Week 2) 토론 결과를 회고한 내용이 있어 그 부분은 "Week 3 전사본 회고"로 표시해 보충했다.
> 태그: 태그 없음 = 슬라이드/강의, (일) = 일반 지식.
> 슬라이드 9-10은 이미지(차트)라 렌더링해서 읽었다.

---

## 1. 핵심 개념 (정의)

| 개념 | 정의 / 설명 | 근거 |
|---|---|---|
| 토론형 수업(Discussion session) | 숙제(HW1)를 출발점으로 옆 사람과 토의하고, 오른쪽 앉은 사람이 토의 내용을 공유 문서에 기록하는 형식. "Same method in the future" | 슬라이드 4-5 |
| ChatGPT 사용 실태(Chatterji et al., NBER 2025 "How People use ChatGPT") | GPT 사용자의 급성장, 세계 성인 인구의 약 10%(중복 집계 있음). 이 논문의 사용 용도 분류를 토론의 전제로 사용 | 슬라이드 6-7 |
| Overkill(과잉 성능) 문제 | 많은 일상 과업은 "super-powerful AI"를 필요로 하지 않으며 GPT-3로도 가능했다는 문제의식 | 슬라이드 10 |
| 2-track solution (교수의 개인 의견) | 필요한 곳(업무, 연구 등)에는 더 유능한 AI, 일상적·저위험 범용 과업에는 "더 유능한 모델 만들기"에서 방향 전환(Interactions? Applications?) | 슬라이드 13 |

---

## 2. 단계별 설명

### 2.1 전제: 사용자 폭증 (슬라이드 6-7)
- 인용 논문은 ChatGPT 사용자가 매우 빠르게 증가했음을 보여 주고, 슬라이드는 이를 "세계 성인 인구의 대략 10%"로 요약한다.
- **Why 이 전제가 필요한가**: 토론의 질문이 "그 10%에 속한 우리는 실제로 무엇에 쓰는가"이기 때문에, 먼저 AI가 이미 대중 도구가 됐다는 사실이 필요하다. 이는 Week 1의 "technical specific tool -> everyday general tools" 이야기와 연결된다.
- 주의: Week 3 전사본 도입부에는 "5년도만 해도 전체 인구의 약 70%가 LLM을 쓴다"는 문장이 있으나 자동 전사 오류 가능성이 크고 Week 2 슬라이드(약 10%)와 충돌한다. **슬라이드 수치(10%)를 기준으로 하고 70%는 확인 불가로 둔다.**

### 2.2 Discussion 1 (슬라이드 8)
- 질문: "당신은 (특권층 10%에 속한다고 가정하고) LLM/AI를 주로 무엇에 쓰는가? 보너스: 그 용도가 전체 사용의 몇 %를 차지하는가?"
- 방법: HW1에서 쓴 내용으로 시작하되, 대화로 잊고 있던 용도를 떠올리게 하는 것이 목적("sharing ideas spark new thoughts").

### 2.3 Thought Bit: 실제 사용 분포 (슬라이드 9-10)
- 슬라이드 10의 차트(렌더링으로 확인)에서 읽을 수 있는 비중: Practical Guidance 28.3%(Tutoring or Teaching 10.2%, How To Advice 8.5%, Health/Fitness/Beauty/Self Care 5.7%, Creative Ideation 3.9%), Seeking Information 21.3%(Specific Info 18.3%, Purchasable Products 2.1%, Cooking and Recipes 0.9% 등), Multimedia 6.0%(Create an Image 4.2% 등), Other/Unknown 4.6% 등. 그 외 일부 막대(Relationships/Personal Reflection, Data Analysis 등)는 가려져 읽기 어려움.
- 교수 코멘트(슬라이드 10): "A large proportion of these tasks do NOT require a super-powerful AI. GPT-3 could already do it..."
- **Why 이 해석이 가능한가**: 정보 검색, 튜터링, 조언, 레시피 같은 과업은 복잡한 추론·도구 사용보다 일반적인 언어 생성/지식 회상으로 대부분 해결되기 때문이다 (이유 설명은 (일), 슬라이드는 결론만 제시).

### 2.4 Thought Bit: 에너지 발자국 (슬라이드 11-12)
- 근거: De Vries, "The Growing Energy Footprint of Artificial Intelligence", Joule 2023 및 Tom's Hardware 보도(중간 규모 GPT-5 응답이 최대 40 Wh 소비, GPT-4 대비 최대 8배라는 연구소 추정).
- 슬라이드 계산: 2.6B queries/day x 40 Wh ~ 100 GWh, "very roughly the amount of energy consumed by 1 million American homes in a year", 그리고 "this is just ChatGPT + 2025!"
- (일) 검산: 2.6e9 x 40 Wh = 104 GWh(하루 기준). 미국 가구 연평균 전력 소비를 약 10-11 MWh로 보면 100 GWh는 연간 약 1만 가구분이고, 100 GWh/일을 1년 환산하면 수백만 가구분이다. 즉 슬라이드의 "100 GWh ~ 100만 가구/년" 비교는 단위(일 vs 연)와 비교 기준이 모호하다. 시험에서 이 수치를 인용할 때는 "슬라이드의 개략적 추정(very roughly)"이라고 표기하고 정확한 등가 주장은 피하는 것이 안전하다. 이 검산은 강의 내용이 아니라 (일)이다.
- **Why 에너지 이야기를 하는가**: "최신 대형 모델이 필요하지 않은 과업이 많은데도 모든 요청에 큰 모델을 쓰면 자원 낭비"라는 슬라이드 13의 논지의 근거.

### 2.5 "So..." 교수의 개인적 견해 (슬라이드 13)
- 우리가 무거운 AI의 전체 능력을 활용하지 못하고 있다면 "더 유능한 모델 만들기"만이 해법이 아닐 수 있다.
- **2-track**: (1) 필요한 곳(업무, 연구)에는 더 유능한 AI, (2) 일반적·저위험 일상 과업은 모델 능력 경쟁에서 벗어나 **Interactions? Applications?** 로 초점 이동.
- **Why HCI 수업에서 중요한가**: 이것이 이 수업의 정당성이다. 모델 성능 향상이 아니라 상호작용/응용 설계가 일상 과업에서 가치를 만든다는 주장.

### 2.6 Discussion 2 (슬라이드 14-15)
- 질문: "So... do we, as a class, need the next GPT? 당신이 써 온 '특별한' 사용 사례는?"
- 슬라이드 15: "What is Our Conclusion for Today?" (학생들이 결론을 만들도록 열어 둠)

### 2.7 Week 3 전사본 회고로 보충된 Week 2 토론 결과 (전사본 있음, 오인식 포함)
- 교수 회고: 우리는 보고서 작성부터 문헌 조사, 메일 작성까지 매우 다양하게 쓰고 있으며, 생각보다 **높은 수준의 업무**를 LLM과 하고 있다는 것을 봤다. (Week 3 슬라이드 5: "We do seem to have various use cases, some of which do require continuing advancement of AI!")
- 현재 LLM이 여전히 못하는 부분으로 논의된 것: **인텐트 캡처링(intent capturing), 멀티모달리티, 컨텍스트, 개인화, 플래닝/아이디에이션, 책임 소재(누가 책임지는가)** 등 -> "아직 갈 길이 멀다"로 마무리.
- 즉 Week 2의 "overkill 아닌가" 질문에 대한 반(半) 결론은: 일상 과업은 가벼운 모델로 충분한 부분이 많지만 업무/연구에는 계속 발전이 필요하다는 **양쪽 모두** 라는 것이다.

---

## 3. 프레임워크 / 논증 구조와 사용 시점
| 논증 | 구조 | 쓰는 때 |
|---|---|---|
| "필요 성능 vs 제공 성능" 불일치(overkill) | 사용 분포(Chatterji) -> 대다수 과업이 저난도 -> 에너지 비용 -> 범용 일상 과업에는 모델 향상보다 상호작용/응용 | HCI 관점에서 "왜 모델이 아니라 인터랙션인가"를 논증하는 서술형 |
| 2-track | 고위험/고난도(업무, 연구) vs 저위험 일상 | 자원 배분, 시스템 설계 전략 서술 |

## 4. 교수 강조점
- "A large proportion of these tasks do NOT require a super-powerful AI."
- 개인 의견임을 명시한 2-track 해법(슬라이드 13의 "Personal thought").
- 토론 후 결론은 학생과 함께 만든다("WE will be building this class together", Week 1).
- 결론: 다양한 사용 사례가 있고 일부는 AI의 지속적 발전이 필요 (Week 3 슬라이드 5).

## 5. 유의사항 / 갭
- Week 2 강의 음성은 없음. 토론에서 학생들이 실제로 말한 사례는 문서화되지 않았으므로 **창작하지 않았다**.
- 슬라이드 9 이미지(분류 전체 차트)는 부분만 판독했다. 차트 수치를 인용할 때는 원문 논문 확인 권장.
