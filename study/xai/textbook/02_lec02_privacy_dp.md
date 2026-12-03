# 02. Week 2 — Privacy & Differential Privacy (차등 프라이버시)

> 출처: `Week2/lec02-privacy-dp.standalone.v3.html` (69쪽, **최신본 기준**), 보조 `rr-simulator.html`(RR 시뮬레이터).
> **Week2에는 녹취록·강의노트가 없다** → 교수 구두 강조는 확인 불가. 슬라이드 문구 기반으로만 "강조점"을 정리했다.
> 표기: 태그 없음 = 슬라이드/강의, **(일)** = 일반 지식(강의에 없음), **(원본)** = 버전 차이 설명용.

## 0. 버전 차이 (v1 원본 93쪽 / v2 66쪽 / v3 69쪽)
세 파일의 수정시각이 동일(2026-10-11)해 시간순 판별은 불가 → **쪽수·내용상 정제 순서로 v3를 최신으로 간주**(가정).
- **v2 → v3 (추가/수정)**: "Where This Lecture Sits"(데이터 생애주기 4종 통제 중 *예방*) 추가 / 사례 슬라이드를 "What happened - How - Why it matters" 카드 형식으로 재작성(GPT-2 604/1,800, Secret Sharer, Copilot 비밀키 등 수치·한계 문구 추가) / **"Four Different Privacy Questions"**(암호화·접근제어·기밀컴퓨팅·DP) 추가 / **ε 해석 변경**: v2 "ε≈1: 강하고 실용적"→ v3 **"보편적으로 좋은 ε는 없다. 단위·인접성·합성이 고정될 때만 작을수록 강함"** / "ε in the Wild" 2슬라이드(Apple vs Census) / "Boardroom Questions" 추가 / 합성데이터·감사·언러닝 문구 정교화 / VaultGemma ε≤2가 "시퀀스 단위(1,024토큰), 사람 단위 아님"으로 정정.
- **v1 원본(93쪽)에만 있고 v3에서 빠진 내용**: Homer 2008 유전체 MIA(→ Week3 lec03으로 이동), "Three Kinds of Leak"(멤버십/속성/재구성), Local vs Central DP와 제품 사례(Chrome RAPPOR, Apple, Microsoft), Neighboring Datasets 전용 슬라이드, "Many Samples Break It"(반복 질의가 프라이버시를 깎음), Privacy Accountant(moments/Rényi), Federated Learning·Deep Leakage from Gradients·Secure Aggregation. → 본문 마지막 **부록 A**에 요약(시험 범위 여부는 확인 불가).

---

## 1. 핵심 개념 (정의)

| 개념 | 정의 |
|---|---|
| **프라이버시 문제의 핵심** | 모델은 "데이터의 손실 압축본(lossy copy)"이다. 학습은 데이터를 가중치에 눌러 넣고, 대부분은 일반 패턴으로 섞이지만 일부(희귀/반복 예시)는 거의 **verbatim** 으로 남는다. |
| **Memorization 사례** | GPT-2 추출(Carlini 2021: 1,800 후보 중 604개가 학습 텍스트), Secret Sharer(canary, exposure가 반복과 함께 증가), ChatGPT "poem" 공격(약 $200로 10,000+ 예시, 정상 대비 150배), 확산모델 이미지 복제(1,000+ 이미지), Copilot 하드코딩 비밀키 |
| **익명화의 신화** | 이름 삭제 ≠ 익명. 준식별자(quasi-identifier) {ZIP, 생년월일, 성별}이 1990 인구의 **87%** 를 유일하게 식별(Golle 재추정 2000 센서스: 63%). Netflix(IMDb와 연결), AOL(검색어 자체가 식별) |
| **공격 도구상자** | Membership inference(이 레코드가 학습에 쓰였나), Model inversion(전형적 입력 복원), Extraction(암기 텍스트 방출), Gradient leakage(공유된 업데이트 역산) |
| **(ε,δ)-DP** | 무작위 알고리즘 M이 인접 데이터셋 D, D'(한 사람 차이)와 모든 결과 집합 S에 대해 **Pr[M(D)∈S] ≤ e^ε · Pr[M(D')∈S] + δ** |
| **Sensitivity Δq** | 한 사람이 질의 답을 바꿀 수 있는 최대량 (카운트는 1) |
| **Randomized Response (RR)** | Warner 1965. 응답자가 비밀리에 동전을 던져 진실/무작위 응답 → 개인 부정가능성(deniability) + 집계 복원 |
| **Laplace / Gaussian mechanism** | q̃ = q + noise, noise 규모 ∝ Δq/ε. Gaussian은 (ε,δ)-DP와 짝, DP 딥러닝의 주력 |
| **DP-SGD** | 예시별 gradient를 **clip** → 배치에 **Gaussian noise** → step. privacy accountant가 소비한 ε를 추적(Abadi 2016) |
| **Post-processing** | DP 출력에서 계산한 모든 것은 여전히 DP |

## 2. 왜 DP인가 — 논리 흐름

1. **공격은 모두 "특정 공격자"를 가정한다**(MIA, inversion…). 그러면 방어도 그 공격에만 유효할 수 있다. → 원하는 것: **"어떤 공격자(알려진/미래의/임의의 부가지식 보유)에게도 성립하는 보증"**. 이것이 DP.
2. **왜 익명화가 실패하나**: 익명성은 한 열의 속성이 아니라 **다른 데이터와의 연결(linkage)** 의 속성이다. 미래에 공개될 데이터베이스는 지금 알 수 없으므로 "임의 부가지식"에 견디는 정의가 필요하다. DP는 **공격자에 대한 가정이 없다**("Future-proof by design").
3. **왜 무작위성이 필수인가**: 결정적 출력은 한 레코드 변화가 출력 변화로 그대로 드러난다 → 구별 가능. 확률적 출력이어야 "Alice 있는 세계"와 "없는 세계"가 겹칠 수 있다. 무작위성이 deniability의 원천.

## 3. Step-by-step 방법 설명

### 3.1 DP 정의를 "두 세계"로 읽기
- 세계 A: Alice 포함 데이터 D, 세계 B: Alice 없는 D'. 같은 알고리즘을 돌린다.
- 어떤 출력 y든 Pr[y|A] ≤ e^ε Pr[y|B] (+δ). → **ε=1이면 확률비 ≤ e ≈ 2.7배**(슬라이드).
- "Alice: 나는 그 데이터셋에 없었다" — 어떤 출력도 이를 심각하게 반박하지 못함.
- **(일) 베이즈로 읽기**: 사전확률(prior)이 50:50이고 ε=1이면 출력을 본 뒤 사후확률 ≤ e/(1+e) ≈ **73%**. ε=0.1이면 ≤ 52.5%. ε=5이면 ≤ 99.3%(사실상 무의미). → "ε는 확률비 상한일 뿐, '식별될 확률'이 아니다"(슬라이드 *What ε does NOT mean*)의 구체화.
- "두 종 모양 분포가 겹친다 = 프라이버시"(Overlap is Privacy). Warm-up: 한국 N(170,10²) vs 일본 N(168,10²) 키는 분포가 크게 겹쳐 한 사람 키로 맞히기는 동전 던지기 수준. (원본: 1000명 평균을 비교하면 170.0 vs 168.0으로 분리 → 질의를 반복하면 프라이버시가 소진된다.)

### 3.2 Randomized Response 수치 예 (슬라이드)
- 프로토콜: 응답자가 동전1을 던져 앞면이면 진실, 뒷면이면 동전2로 답을 정한다(슬라이드: 절반 진실, 나머지 절반은 공정 동전 → 강제 "yes" 25%).
- 관측 "yes" 비율 0.70 = ½·p + ½·½ → **p = 0.90**. (검증: 0.5×0.9+0.25=0.70 ✓.)
- 일반식 (시뮬레이터): Pr[yes] = q·p + (1−q)/2, 추정량 p̂ = (ȳ − (1−q)/2)/q, 진실 보고 확률 (1+q)/2, **ε = ln((1+q)/(1−q))**. q=0.5 → ε = ln3 = **1.10** (시뮬레이터 표시값과 일치), 진실 보고 확률 0.75.
- 정확도: SE(p̂) = (1/q)·√(r(1−r)/n) ≤ 1/(2q√n), q = tanh(ε/2). **ε가 작을수록(q↓) 같은 정확도에 더 많은 n 필요.**
- **Why private**: 개별 "yes"는 동전2 때문일 수 있다 → 개인은 보호, 집계율은 보존. 소음은 개인을 숨기고 모집단은 숨기지 않는다.
- **(일) 왜 ε=ln((1+q)/(1−q))인가**: 최악의 비율은 Pr[report=yes|truth=yes]=(1+q)/2 대 Pr[report=yes|truth=no]=(1−q)/2.

### 3.3 Laplace 메커니즘 수치 예
- 슬라이드: q̃ = q + noise, noise ∝ Δq/ε. "환자 수?" 카운트는 Δq=1. 슬라이드 예: 1000 + small noise → 보고 1003.
- **(일) 구체화**: Lap(b), b = Δq/ε. ε=1이면 b=1, ε=0.5면 b=2(표준편차 √2·b ≈ 2.83). 밀도비 p(y|D)/p(y|D') = exp(−|y−q(D)|/b)/exp(−|y−q(D')|/b) ≤ exp(|q(D)−q(D')|/b) ≤ exp(Δq/b) = e^ε. ← **노이즈를 "worst-case 한 사람 변화"에 맞춰 보정(calibrated)하는 이유**가 이 한 줄.
- 평균·합은 Δq가 훨씬 클 수 있다(슬라이드) → 같은 ε에서 노이즈가 훨씬 커진다.

### 3.4 DP-SGD 한 스텝
1. 미니배치에서 예시별 gradient g_i 계산
2. **Clip**: g_i ← g_i · min(1, C/‖g_i‖) — 한 예시의 영향 상한(=sensitivity) 확보. *왜?* 노이즈 크기를 정하려면 한 사람이 줄 수 있는 최대 영향을 먼저 묶어야 한다("Clip first, then the noise has a known job to do").
3. **Noise**: Σ g_i + N(0, σ²C²I) 더한 뒤 step. *왜?* 각 예시의 기여를 매 스텝 숨긴다(deniability).
4. **Accountant**가 스텝마다 소비 ε를 누적.
- **(일) 수치**: C=1이고 어떤 예시 gradient 노름이 3이면 1/3로 축소(방향 유지); 노름 0.4면 그대로. σ=1이면 합산 벡터 각 좌표에 N(0,1) 노이즈.
- **유틸리티 비용**: 비-DP 대비 정확도 하락, ε가 작을수록 격차 큼. 그러나 "격차는 가격이며 더 나은 방법과 사전학습으로 줄고 있다". **데이터가 많을수록 값싸다**: 노이즈는 스텝당이지 사람당이 아니라서 사람 수↑ → 한 사람의 몫↓.
- 나이브한 희망 "일반화하니 암기 안 하겠지"는 **거짓**: GPT-2, canary, 확산 초상 사례. 일반화와 암기는 동시에 일어난다.

## 4. ε를 읽는 법 (v3의 핵심 갱신)
- ε→0: 출력이 동일(유틸리티 없음). ε≫10: 숫자일 뿐 보증이 아님. "작을수록 강함"은 **보호 단위(unit)·인접성(adjacency)·합성(composition)이 고정될 때만** 성립.
- **ε in the Wild**: Apple(2017): *Local*, 기여당 ε=4(이모지)~8(QuickType), **매일 갱신** → 감사자 측정 최대 일일 ε=16. US Census 2020: *Central*, 전국 단일 예산 ε≈17(인원 17.1 + 주택 2.5). → **같은 기호, 다른 단위/신뢰모델/갱신 → 직접 비교 불가.** 질문은 "예산 1단위가 무엇을 보호하는가".
- VaultGemma(2025): 1B LLM을 DP-SGD로 처음부터 사전학습, **ε≤2 / 1,024-토큰 시퀀스당(사람당 아님)**, 약 5년 전 비-DP 모델 수준 유틸리티, DP 모델에서 암기 검출 없음.
- **Boardroom 질문(슬라이드)**: 보호 단위와 인접 데이터셋은? 합성은 어떤 기간·사용자 단위로? central/local 중 누가 raw 데이터를 갖고 누가 노이즈를 넣나? 증명-구현 격차를 어떻게 감사했나? 어떤 부분집단에서 유틸리티가 손실됐나?

## 5. 강점·한계·언제 쓰나

**DP가 주는 것**: 임의 부가지식 상대로 유효 / post-processing에 닫혀 있음 / ε라는 단일 손잡이 / 개인(포함 여부)을 보호.
**주지 않는 것**: 모집단 사실은 숨기지 않음("흡연자는 암에 걸린다"는 학습 가능, "Alice가 흡연한다"는 불가) / 모든 릴리스를 유용하게 하지 않음 / ε가 크면 무의미 / **암호화·접근제어·기밀컴퓨팅(누가 바이트를 보나, 누가 질의하나, 처리 중 누가 보나)을 대체하지 않는다. DP는 "출력이 한 사람에 대해 무엇을 드러내나"만 답한다.**
**언제**: 민감 코호트로 학습/통계 릴리스, 사전에 예방이 가능할 때(데이터 수집·학습 시점의 보증은 이후 모든 단계를 보호). 이미 학습된 모델 수정은 언러닝(Week5).
**프론티어(2025-26)**: DP 미세조정은 비-DP에 근접(Yu 2022; Li 2022), DP 사전학습(VaultGemma), DP 합성데이터(보증은 생성기가 지님, post-processing으로 유지; 단 "프라이버시 보증≠품질 보증"), **감사**: 공격으로 진짜 ε의 *하한*을 추정, 증명이 불가능하다고 한 누출이 측정되면 구현/회계 버그(Jagielski 2020). 웹 스케일 사전학습에서 "이웃 데이터셋·누구의 프라이버시인가"는 미해결.

## 6. 강의 안의 "위험 사례" 한눈에
| 사례 | 연도 | 요점 |
|---|---|---|
| GPT-2 추출 | 2021 | 604/1,800 학습 텍스트; 큰 모델이 더 암기 |
| Secret Sharer | 2019 | canary exposure가 반복 따라 상승; 출시 전 테스트 가능 |
| ChatGPT poem | 2023 | divergence(챗 모드 이탈); 정렬은 암기를 숨겼지 제거하지 않음 |
| Stable Diffusion | 2023 | 중복 이미지가 가장 잘 복제 |
| Copilot | 2023–24 | 검증된 것 중 2개가 여전히 유효한 키 |
| Sweeney 87% | 1990s | {ZIP,생일,성별}로 주지사 기록 재식별 |
| Netflix/AOL | 2006 | 링키지가 기본 공격; AOL 3일 만에 회수, CTO 사임 |
| NYT v. Microsoft/OpenAI | 2023- | GPT-4가 기사 near-verbatim 재생산(소장 주장; OpenAI 반박). 상태(2026-09): 약식판결 브리핑 종료, 본안 판결 없음 |
| Italy Garante | 2023 | ChatGPT 일시 정지, 고지/통제 변경으로 종료 |

## 7. 교수 강조점
- **녹취 없음(Week2)**. 슬라이드 강조: "'It's just statistics' is not a privacy guarantee", "You cannot undo privacy by clever analysis"(post-processing), "ε means something only with its unit, adjacency, and composition", "Membership inference is the attack DP is built to stop".
- **Week5 녹취가 DP를 되짚은 부분**(Week2 강의에 대한 교수의 회고): "차이가 없다는 건 아무것도 배우지 않았다는 거고…각 데이터로부터 아주 조금씩만 배워서 유의미한 모델이 되길 바라는 것"(05:30~, 24:25 부근); **"Differentially private하게 학습했다면 언러닝이 필요하지 않다. 애초에 내 개인정보를 하나도 안 갖고 있거든요 … 사전적으로 완벽한 형태의 예방"**(1:10:17~). "프라이버시를 지키려면 성능 저하를 감수해야 할 수 있다"(03:32, 프라이버시 때도 말씀드린 것처럼).
- 교수가 Week5에서 "DP를 어려운 문제"라 하고 "아무도 이렇게 학습하진 않을 것"이라 평(1:11:22) → 실무 채택의 현실적 한계 인식.

## 8. 부록 A — 원본(v1, 93쪽)에만 있던 내용 요약 (v3 미포함)
- **Three Kinds of Leak**: 멤버십(Alice가 학습셋에?) < 속성(Alice의 진단?) < 재구성(전체 레코드). 멤버십만으로도 해로움: HIV 양성 환자만으로 학습한 모델이면 멤버 확인이 곧 진단 노출.
- **Local vs Central DP**: Local = 각 기기에서 노이즈(신뢰 수집자 불필요, 훨씬 더 많은 노이즈). Central = 신뢰하는 큐레이터가 raw 보유, 한 번 노이즈. 제품: Chrome RAPPOR(2014, 해시 비트 RR), Apple(iOS 10, 2017, 해시 스케치+비트 플립, ε=4–8/기여, 하루 1–2회), Microsoft(Windows 10, 반복 수집용 RR).
- **Privacy accountant**: 수천 번 노이즈 스텝의 총 ε 추적(moments accountant, Rényi DP). **Composition**: 질의를 반복하면 프라이버시가 소진된다.
- **연합학습(FL)**: 모델을 데이터로 보낸다(Gboard). 그러나 **gradient가 입력을 누출**(Deep Leakage from Gradients) → secure aggregation(서버는 합만 봄) + DP 노이즈를 조합.
- **Homer 2008 genome MIA**: Week3 노트 참조.
- v1의 "ε≈1: 강하고 실용적" 문구는 v3에서 철회됨(위 §0).

## 9. 시험 대비 체크리스트
- [ ] (ε,δ)-DP 식을 쓰고 한 문장으로 "두 세계" 설명
- [ ] ε=1 → e≈2.7배; ε의 오해 3가지(확률 아님, 퍼센트 아님, 클수록 안전 아님)
- [ ] RR: 70% yes → p=90% 계산, ε=ln((1+q)/(1−q))
- [ ] Laplace: 노이즈 ∝ Δq/ε, 카운트 Δq=1
- [ ] DP-SGD: clip 이유, noise 이유, accountant, 데이터 많을수록 저렴한 이유
- [ ] DP가 답하지 않는 질문 3가지(암호화/접근제어/기밀컴퓨팅)
- [ ] Apple vs Census ε 비교 불가 이유
