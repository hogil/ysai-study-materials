# 03. Week 3 — Membership Inference Attacks (멤버십 추론 공격)

> 출처: `Week3/lec03-mia.standalone.v2.html` (70쪽, **최신본 기준**). 원본 `lec03-mia.standalone.html`(66쪽)은 차이만 기록.
> **Week3에는 녹취록·강의노트가 없다.** 교수 구두 발언은 Week5 녹취에서 MIA를 언급한 부분만 인용(출처 명시).
> 표기: 태그 없음 = 슬라이드/강의, **(일)** = 일반 지식/내가 한 보충 계산.

## 0. 버전 차이 (원본 66쪽 → v2 70쪽)
v2의 추가/수정(슬라이드 텍스트 diff 기준; 최신 여부는 쪽수·정교화 정도로 판단, 파일 시각은 동일해 가정임):
- **"Where This Lecture Sits"**: 데이터 생애주기 중 *탐지(detection)* — "감사는 누출을 찾을 수 있으나 부재를 증명(certify)할 수 없다".
- MIA를 "unit test of privacy" → **"privacy stress test, not a certificate of no leakage"** 로 수정; "부정 결과는 *이 공격이 이 레코드에서 찾지 못했다*는 뜻일 뿐".
- Homer 2008: "What happened / How / Why it matters" 카드화, **"Why One SNP Says Nothing"**(D_j 분해, 평균·표준편차)와 **"How Many SNPs Are Enough?"**(검정력 표) 추가, "Limit"(친척이 양성 오류 유발, 0.1%는 시뮬레이션 수치), NIH 영향의 날짜·결과(2008~2018 통제접근, 2018-11 대부분 복귀) 추가.
- **"Base Rates: What an Accusation Is Worth"** 슬라이드 추가(FPR별 정밀도 표).
- "Reading MIA Results at Scale" 4가지 요약, "Practice: Boardroom Questions" 추가.
- 수치 명시: 60% balanced accuracy(원본 "55% attack accuracy"), 0.1% FPR에서 Yeom/Shokri TPR 0.0%/0.3%, Min-K% AUC 0.72, 확산모델 LiRA TPR>70%@1%FPR, Pile/Pythia AUC≲0.6, WikiMIA blind baseline 99.0 vs 83.9, LiRA-LLM 128 shadow, AUC 0.55–0.70, 0.1% FPR에서 ≈15% 진양성이 훈련 무작위성만으로 뒤집힘.
- 원본의 "Membership evidence needs a valid null: an open 2025-26 problem" → v2에서 법정 증거의 한계(null 샘플 불가)와 Getty/Doe/NYT 맥락으로 구체화.

---

## 1. 핵심 개념 (정의)

| 개념 | 정의 |
|---|---|
| **MIA** | 훈련된 모델 f_θ만 보고 **특정 레코드 x가 학습셋에 있었는지** 판단하는 공격. "1 bit"의 누출. |
| **위협 모델** | 공격자는 f_θ(출력/loss/confidence 또는 label만)만 본다. 모델이 "x 포함 세계/제외 세계" 중 어느 쪽에서 나왔는지 추측. |
| **공통 형태** | 레코드 x에 **score**를 계산 → 임계값 τ와 비교(작으면 member). 승부는 좋은 score 선택. |
| **Loss attack** | score = per-example loss. member는 loss가 낮다(train loss < test loss). 질의 1회+임계값. |
| **Confidence attack** | 라벨이 숨겨질 때 최대 확률 또는 1위-2위 격차 사용. |
| **Shadow model** | 타깃과 같은 방식으로, 내가 가진 데이터로 학습해 in/out 라벨을 아는 모사 모델. 그 출력으로 공격 모델을 학습(Shokri 2017). |
| **LiRA** | per-example 난이도를 보정한 우도비: Λ(x)=p(ℓ|x∈D)/p(ℓ|x∉D). |
| **TPR / FPR** | TPR=Pr[say member|member], FPR=Pr[say member|non-member]. balanced acc = ½(TPR+1−FPR) |
| **ROC / AUC** | τ를 훑어 얻는 (FPR,TPR) 곡선, AUC=Pr[score(member)>score(non-member)]. |
| **Label-only MIA** | 점수 없이 라벨만: x를 교란해도 라벨이 유지되는지(멤버가 더 강건)를 신호로 사용. |
| **Dataset inference** | 레코드 하나가 아니라 *데이터셋 전체*의 약한 신호들을 모아 p-value로 판단(Maini 2024). |

## 2. 왜 MIA가 중요한가
- 가장 단순한 누출이며 **깨끗한 수치로 측정 가능** → 스트레스 테스트. "더 큰 누출(속성·재구성)이 가능한지의 하한 신호".
- 멤버십 자체가 비밀일 수 있다: "암 환자만으로 학습한 모델"에서 Alice가 멤버라는 확인은 진단 노출. 데이터셋 *이름*이 이미 민감 사실을 말해줌.
- **DP와의 접점**: DP는 임의 공격자의 MIA 성공을 제한하고, MIA는 DP 구현을 **감사**한다(§6).

## 3. Step-by-step 방법

### 3.1 최초의 MIA: Homer 2008 (유전체)
**배경**: 연구는 SNP(DNA의 한 글자 차이, 배열이 약 500,000개 읽음)별 **집단 평균만** 공개했다. 믿음: 1,000명 평균은 각자를 숨긴다. → 포렌식 논문이 우연히 이를 깼고, 이것이 첫 번째 membership inference.
**통계량**: SNP j마다 Alice의 값 Y_j, 연구 평균 M_j, 일반 모집단 평균 Pop_j:
D_j = |Y_j − Pop_j| − |Y_j − M_j| (>0이면 Alice가 모집단보다 연구집단에 가깝다). 슬라이드 수치 예: D_j = 0.70 − 0.60 = +0.10.
0/1 글자에서 D_j = (M_j − Pop_j)(2Y_j − 1).
- Alice가 *밖*: E[D_j]=0. *안*: Alice가 평균의 1/n → 평균 2p(1−p)/n ≈ **0.0004**(n=1000, p(1−p)=0.2), 잡음 표준편차 √(p(1−p)/n) ≈ **0.014** → SNP 하나는 잡음의 약 30분의 1 → 무의미.
- **(일) 합산 논리**: m개 SNP를 합하면 신호 평균 m·0.0004, 표준편차 √m·0.014 → 신호/잡음 = √m·0.0283. m=500,000이면 √m≈707 → 약 20σ. 즉 "1개는 속삭임, 500,000개는 고함".
- 슬라이드 표: μ = 2√(m·v̄/n)(귀무 잡음 단위의 종 사이 거리), √(m/n)로 증가. n=1,000, 검정력 0.5 → m≈28,000; 검정력 0.8 → ≈39,000; n=10,000, 검정력 0.8 → ≈390,000. **코호트 10배 → SNP 10배 필요.**
  - **(일) 검산**: m=28,000, n=1,000, v̄=0.2: μ=2√(28000·0.2/1000)=2√5.6≈4.73, 임계값 z≈4.75(p≈10⁻⁶)와 같아 검정력≈0.5 ✓; m=39,000: μ≈5.59=4.75+0.84 → 검정력 0.8 ✓.
- 실험 결과(논문): 40명+ 혼합에서 **양성 오류 0**, 지분 0.15–0.25% 해결; 시뮬레이션(1,423명 샘플) 10,000–25,000 SNP로 1% 미만 지분 p<10⁻⁶, 500,000 SNP로 0.1% 미만. 한계: 친척이 오탐 유발, 0.1%는 시뮬레이션.
- **영향**: NIH가 논문 발표 하루 전 집계 GWAS 데이터를 공개 포털(dbGaP 등)에서 철수 → 통제접근 2008–2018; 2018-11 대부분 복귀(민감 연구는 통제 유지). 교훈: **aggregation is not anonymization**.
- **ML로의 대응표**: 연구 코호트↔훈련셋, 공개 평균↔훈련된 모델(또는 출력), 참조 모집단↔같은 종류의 공개 데이터, Alice 유전체↔레코드, 거리통계 D↔**레코드에 대한 loss**.

### 3.2 기본 공격: loss threshold
1. 모델은 본 점에서 더 잘 맞춘다: train loss < test loss.
2. score = loss(x); loss < τ이면 member. (코드: `return model.loss(x) < τ`)
3. 두 종(member/non-member의 loss 분포)이 **겹치고, 겹침 = 공격자의 오류율**.
4. **과적합이 두 종을 벌린다**(train-test 격차↑ → 공격 쉬움). Yeom 2018: 공격 이점(advantage)은 격차와 함께 증가, 과적합은 누출의 **충분조건이지 필요조건이 아님**.
- **왜**: SGD가 훈련 loss를 최소화하므로 멤버의 loss가 체계적으로 낮다(일반적 추론; 슬라이드 "Training minimizes loss on the training points").
- **한계**: 전역 τ 하나는 클래스별 loss 스케일, 입력별 난이도 차이를 무시("Easy records get low loss even as non-members").

### 3.3 Shadow 모델 파이프라인 (Shokri 2017)
1. 타깃의 멤버를 볼 수 없으므로 **통제 가능한 사본**을 만든다: 내 데이터로 타깃과 같은 절차로 학습한 shadow들(멤버십 라벨 앎).
2. shadow에 멤버/비멤버를 넣고 출력(확률벡터 등)을 모아 (출력→in/out) **공격 모델**을 지도학습.
3. 타깃 모델의 출력에 적용.
- **전이되는 이유**: 같은 학습 절차·데이터 분포·과제 ⇒ 비슷한 암기 습관. 유사하나 동일하지 않은 데이터로도 동작하나, 절차/분포가 달라질수록 성능 저하. 보고: Google Prediction API(텍사스 병원 데이터, train acc 0.66/test 0.51)에서 precision 대부분 0.6 이상.

### 3.4 LiRA (Likelihood Ratio Attack) — 4단계 + 수치 예
질문: "x에 대한 loss가 낮은가? **x를 보지 않은 모델들에 비해서**?" (low loss compared to what?)
1. **타깃 점수**: s' = φ(f_θ(x')_{y'}), φ(p)=log(p/(1−p)) (logit 스케일).
2. **두 종 적합**: x'를 포함해 학습한 shadow들의 s → N(μ_in,σ_in²), 제외한 것들 → N(μ_out,σ_out²). (shadow는 데이터 풀의 무작위 절반으로 한 번 학습, 각 x'는 약 절반에 포함.)
3. **우도비**: Λ(x') = N(s';μ_in,σ_in²)/N(s';μ_out,σ_out²).
4. **결정**: Λ>τ이면 member. τ↑ → 놓치는 member↑, 오경보↓.
- **수치 예(슬라이드)**: μ_out=2, μ_in=6, σ=1.5, s'=5 → logΛ=((5−2)²−(5−6)²)/(2·1.5²)=(9−1)/4.5≈1.78 → Λ≈5.9. τ=1이면 member, 보수적 τ=10이면 non-member.
- **왜 강한가**: 레코드마다 난이도를 보정하므로 outlier뿐 아니라 inlier에서도 신호를 쓴다. 더 이상 "loss 낮음=멤버"가 아니라 "이 x에 대해 기대보다 낮음".
- **비용**: 많은 shadow(수십~수백, LLM에서 128) 학습 필요. 

### 3.5 평가: 평균이 아니라 *낮은 FPR에서의 TPR*
- **ROC/AUC의 맹점**: AUC는 곡선 전체(bulk)가 지배 → AUC가 같아도 "자신있게 식별"하는 능력은 다를 수 있다.
- **Average accuracy lies**: "balanced accuracy 60%(LOSS, CIFAR-10)"는 무해해 보이나 **소수 레코드가 거의 확실하게 누출**될 수 있다. "최악의 경우가 프라이버시 피해".
- **TPR at low FPR**: FPR을 0.1%로 고정해 TPR 측정. 비멤버가 압도적으로 많아 FPR 1%는 진짜 적중을 오탐 속에 묻는다. 보고: 0.1% FPR에서 Yeom/Shokri TPR 0.0%/0.3%(≈59% balanced acc).
- **Base rate 표(슬라이드; 설정 = 후보 100개 중 진짜 멤버 1개, TPR=1)** — **(일) 직접 검산**: 비멤버 99개.
  | FPR | 오탐 수 | 정밀도 = 1/(1+FP) |
  |---|---|---|
  | 10% | 9.9 | ≈ 9.2% (슬라이드 ≈9%) |
  | 1% | 0.99 | ≈ 50.3% (≈50%) |
  | 0.1% | 0.099 | ≈ 91.0% (≈91%) |
  → **감사에는 낮은 고정 FPR의 TPR을 보고; 법적 주장에는 보정된 FPR 필요(점수는 멤버십 확률이 아님); AUC가 가리는 이유 = FPR≤0.1% 띠는 ROC 면적의 최대 0.1%뿐.**

## 4. 현대 모델에서의 MIA (LLM·확산)
| 공격/결과 | 요점 |
|---|---|
| Min-K% | 가장 낮은 확률 토큰 k%의 평균. 멤버는 매우 낮은 확률 토큰이 적다. WikiMIA AUC 0.72, perplexity 대비 +7.4%. **주의: WikiMIA는 날짜 이동(date shift) 있음.** |
| 확산모델 | 멤버는 denoising 오차가 낮다. LiRA가 CIFAR-10 확산모델에서 1% FPR TPR>70%(분류기는 <20%). 중복 이미지가 가장 샌다. |
| **웹 스케일에서 흔들린다** | Pile 무작위 분할, Pythia 160M–12B: AUC 거의 0.6 이하(GitHub 코드 제외)(Duan 2024). 이유: 1 epoch/수조 토큰 → 과적합 적음; 멤버/비멤버 분포 중첩; "member" 개념 자체가 모호(근접 중복, 패러프레이즈). 예외: 희귀/중복/미세조정 데이터는 여전히 샌다. |
| **Benchmark trap** | 많은 승리가 **결함 있는 분할** 때문: 멤버=구 텍스트, 비멤버=컷오프 이후 신 텍스트 → 공격이 멤버십이 아닌 *날짜*를 학습. 모델 없이 bag-of-words가 WikiMIA AUC 99.0 vs 최고 MIA 83.9. |
| 강력 LiRA on LLM(Hayes 2025) | 128 shadow, GPT-2형 10M–1B(C4): AUC 0.55–0.70; 0.1% FPR에서 약 15% 진양성이 학습 무작위성만으로 뒤집힘; "큰 모델이 균일하게 안전"하진 않고 MIA 성공은 추출 위험과 느슨하게만 연관. |
| Dataset inference | 레코드 하나는 속삭임, 컬렉션은 신호. 모든 레코드 점수 → 하나의 통계검정 → p-value. 같은 분포의 held-out 집합 필요. |
| 법정 | 저작권 소송은 "내 텍스트가 학습에 쓰였나"라는 MIA 질문. 그러나 높은 점수 ≠ 증거: 비멤버 점수의 **귀무분포(null)를 코퍼스·재학습 없이는 샘플할 수 없다**. |

**읽는 법(슬라이드 "Reading MIA Results at Scale")**: ① 소형 지도학습/미세조정/중복 레코드에서는 강함 — 양성은 실제 누출 ② 웹 스케일에서는 애매 ③ 벤치마크가 오도 가능 ④ **약한 MIA ≠ 암기 없음**(희귀/중복 데이터 추출은 다른 질문·다른 테스트). 웹 스케일 LLM의 멤버십 누출은 2026-09 기준 문헌에서 논쟁 중.

## 5. 방어
- **격차 축소**: 정규화(weight decay, dropout, label smoothing), early stopping, 더 많은 데이터. → *벽을 높일 뿐 보증이 없다*; 더 강한 공격이 성공할 수 있고 최악 레코드에 대한 한계가 없다.
- **DP-SGD**: clip+noise로 *증명 가능한* 한계; 두 세계가 흐려져 **어떤 공격자에게도** DP 상한 적용. 대가: ε↓ → 정확도↓.
- **Checklist(슬라이드)**: train-test 격차 측정 / 출시 전 LiRA형 감사 / 정확도만이 아니라 낮은 FPR의 TPR 보고 / 민감 레코드에는 DP-SGD / "먼저 내 모델을 공격하라".

## 6. MIA와 DP의 관계 (감사)
- (ε,δ)-DP 하에서 최선의 공격자의 TPR ≤ e^ε·FPR + δ. 작은 ε → 진양성이 오탐 근처에 머문다.
- **감사는 공격을 뒤집는다**: 가장 강한 MIA를 돌려 (TPR,FPR)을 읽고 **경험적 ε**를 역산 → 주장 ε와 비교. 경험적 ε > 주장 ε ⇒ 구현 버그. 훨씬 작음 ⇒ 증명이 보수적. "공격 성공이 프라이버시 계량기".
- 실무: **canary** 삽입 → 학습 → 공격; 높은 검출 = 약한 프라이버시. 1회 학습 감사(Steinke 2023): 더 많은 정답 추측 ⇒ 더 큰 증명 가능한 ε. 

## 7. 강점·한계·언제 쓰나
- **강점**: 정량적, 모델 단독 질의(블랙박스)로 가능, DP 구현 감사에 직접 쓰임. **한계**: ① 부정 결과는 부재의 증명이 아님 ② 분포 이동 벤치마크가 결과를 오염 ③ 웹 스케일에서 "member" 정의 모호 ④ 개별 주장에는 FPR 보정 필요(귀무분포). **언제**: 모델 출시 전 감사, 민감 코호트, DP 검증, 저작권 분쟁의 *정황* 자료.

## 8. 교수 강조점
- **Week3 녹취 없음.** 슬라이드 강조: "One bit. The whole lecture is about how loudly it leaks", "The worst case, not the average, is the privacy harm", "Attack your own model first", "Membership inference is a useful privacy stress test, not a certificate of no leakage".
- **Week5 녹취의 MIA 관련 발언**: ① "멤버십 인퍼런스 어택이라는 게 굉장히 어려웠다 … 흔적은 굉장히 다양한 형태로 나타난다"(12:05). ② 멤버십 정보 유출만으로도 "실질적인 피해"(12:05–). ③ **MIA를 언러닝 감사에 사용**: "내 데이터를 안 본 것처럼 돌아갔다면 membership signal이 안 잡혀야 되는데 … 생각보다 많이 잡히더라"(56:03). ④ "여기서 드러나지 않는다고 안전한 게 아니에요. 고의로 틀렸을 수 있고 jailbreak 공격으로 드러날 수 있다"(51:28, 제가 멤버십 인퍼런스 때도 얘기했지만). ⑤ GPT가 특정 풀이를 학습했는지 묻는 학생 질문에: 질의-응답만으로 판단하기는 "특히 그 정도 사이즈의 모델에서는 굉장히 어렵다", 이는 멤버십 추론에 해당(1:18:33).

## 9. 시험 대비 체크리스트
- [ ] MIA 정의와 "score vs threshold" 공통 형태
- [ ] Homer D_j 식의 의미, 1 SNP가 무의미한 이유, √(m/n) 스케일링
- [ ] 두 종(bell) 겹침 = 오류율; 과적합이 벌린다
- [ ] Shadow 파이프라인과 전이 조건
- [ ] LiRA 4단계 + (9−1)/4.5 계산
- [ ] ROC/AUC/TPR@low FPR, base-rate 표(1:99)
- [ ] 웹 스케일 MIA가 약한 두 이유, benchmark trap
- [ ] MIA↔DP: TPR ≤ e^ε FPR + δ, 경험적 ε 감사
