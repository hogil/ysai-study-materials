# 10. Vision-Language Models (VLM) -- v2 (확장판)

> 출처: `Week11/멀티모달및비디오 09 vlm.pdf` (38p) + `week11_lecture_transcript.md` (2026-11-09, 87분).
> 표기 규칙: 태그 없음 = 강의/슬라이드 내용. **(강의)** = 교수 구두 발화, **(슬라이드)** = 슬라이드 텍스트, **(슬라이드 이미지)** = 그림에서 읽은 것, **(일)** = 일반 지식/필자 보충(강의에 없음), **(추정)** = 전사 오인식 등으로 필자가 복원한 것. 타임스탬프는 녹취 `참석자 1 mm:ss` 기준이며 CLOVA 오인식은 문맥으로 정정했다 (정정표는 `_map_10_vlm.md`).
> 슬라이드는 키워드 위주로 매우 성글다. 설명은 대부분 교수 구두 발화에서 나왔다. 이 v2는 원본(v1)의 모든 내용을 유지하면서 (1) 개념별 풀이와 "왜"를 확장하고, (2) 모델 구조도마다 블록 단위 해설을 붙이고, (3) 검증 리뷰의 수정사항을 반영했다.
> 그림 경로: `figures_hi/`는 슬라이드 PDF를 다시 렌더링한 것(읽기 쉬움), `../textbook/figures/`는 v1 이미지.

**이 장을 읽는 법.** 처음 읽으면 0장(큰 그림) -> 1장(CLIP/SigLIP) -> 2장(connector) 순서로 가자. 각 절 끝의 "스스로 점검"은 답을 가려 놓고 먼저 풀어 보라. 수식이 부담스러우면 "한 줄 요약"과 "작은 숫자 예제"만 읽어도 흐름이 잡힌다.

---

## 0. 이 챕터의 큰 그림

한 문장: **VLM = 이미지/비디오를 입력으로 받아 언어를 출력하는 모델.** (슬라이드 p.2 "Image / video -> language")

쉽게 말하면: 사람이 사진을 보여 주며 "이게 뭐야?"라고 물으면 글로 대답하는 AI이다. ChatGPT류 LLM은 글만 읽는데, VLM은 그 앞에 "눈"을 붙인 것이다. 눈(vision encoder)이 사진을 숫자 덩어리로 바꾸고, 그 숫자를 LLM이 단어처럼 읽을 수 있게 "통역"(connector)해 주는 것이 이 장 전체의 뼈대이다.

강의 목차 (p.3): 1) Contrastive representation (CLIP, SigLIP) 2) 비전을 LLM에 연결 (Flamingo, BLIP-2, LLaVA) 3) 학습 레시피 4) 비디오 VLM 5) 이해+생성 통합 6) 평가.

```
[이 장의 지도]
 CLIP/SigLIP  -- 이미지와 글을 "같은 공간"에 넣는 눈 (1장)
      |
      v
 Vision encoder -> Connector -> LLM   -- 눈을 LLM에 붙이는 방법 (2장)
      |                  |
      |                  +-- 토큰을 몇 개로? (64 / 32 / 576 / 가변)
      v
 학습 3단계 (정렬 -> 지시 튜닝 -> 선호) + 환각 (3장)
      |
      v
 비디오 VLM: 토큰 폭발을 어떻게 줄일까 (4장)
      |
      v
 이해 + 생성을 한 모델로 (Chameleon/Transfusion/Janus/BAGEL) (5장)
      |
      v
 평가와 한계 (6장) -> 다음 주 VLA
```

### 0.1 왜 "생성 모델" 수업에서 VLM을 배우는가 (p.4-7)
교수가 명시한 세 가지 용도 + 다음 주 예고 (00:16-08:12):

| 역할 | 슬라이드 | 내용 |
|---|---|---|
| Condition encoder | p.5 | 텍스트/이미지 feature를 생성기(비디오 생성)의 조건으로 제공. 앞선 수업에서 텍스트 토큰을 cross-attention으로 넣거나, self-attention에 텍스트/이미지/비디오/액션을 통째로 넣는 구조를 다뤘다 |
| Data engine | p.6 | 학습용 비디오-텍스트 쌍을 사람이 만들기 어렵다. 비디오를 VLM에 넣고 "설명해줘" -> re-captioning |
| Evaluator | p.7 | VLM-as-a-judge. 생성된 이미지/비디오를 VLM에 넣고 "뭐가 이상한가", "물리 법칙에 맞게 생성됐나" 질문 |
| (다음 주) | p.4 | VLM + action head = VLA |

#### 0.1.1 Condition encoder: 03장 "Axis 3: Conditioning"과의 연결 (p.5)

![p.5: Condition encoder 슬라이드. 아래 그림은 03장(Video Models)의 Axis 3 Conditioning 도식의 재사용](figures_hi/10_p05.png)

이 슬라이드(p.5)의 아래쪽 그림 "Axis 3: Conditioning"은 새 그림이 아니라 **03장 비디오 모델 덱(p.21)에서 가져온 그림**이다 (슬라이드 이미지; 03장 5.3절 참고, 원본 그림은 `../textbook/figures/03_p21.png`). 그림의 두 갈래:

- 왼쪽 **cross-attention**: 비디오 토큰(회색 6칸) 쪽의 cross-attention 층이 텍스트 토큰(파란 칸)을 K/V로 읽어 간다. 그림 문구: "one fixed slot per modality, decided at design time" = 모달리티마다 입구가 하나씩 정해져 있고 설계 때 결정된다.
- 오른쪽 **in-context (token concatenation)**: text, text, image, video, video, video, action 토큰을 **한 줄로 이어 붙여** 하나의 self-attention에 넣는다. 그림 문구: "add a modality by appending tokens -- including ones you did not plan for" = 토큰을 덧붙이기만 하면 계획에 없던 모달리티도 추가된다.

왜 이 그림이 VLM 장에 다시 나오나? VLM의 connector도 정확히 이 두 계열로 갈리기 때문이다 (2장, 7.2절). Flamingo는 왼쪽(cross-attention), LLaVA/BLIP-2/Qwen은 오른쪽(입력단에서 토큰 이어붙임)에 해당한다 **(일; 필자의 연결.  슬라이드 p.14가 "input or cross-attention"을 선택지로 제시하는 것과 부합)**. 즉 "생성기에 조건을 넣는 방법"과 "LLM에 이미지를 넣는 방법"은 같은 설계 질문의 두 얼굴이다.

#### 0.1.2 Data engine (p.6)
비디오 생성 모델을 학습하려면 (비디오, 설명 글) 쌍이 수백만 개 필요한데 사람이 일일이 설명을 쓸 수는 없다. 그래서 비디오를 VLM에 넣고 "자세히 설명해줘"라고 시켜 설명을 자동으로 만든다(re-captioning). 이 설명의 품질이 곧 생성 모델의 품질을 좌우한다 (03장 Axis 4 Data와 이어짐).

#### 0.1.3 Evaluator: VLM-as-a-judge (p.7)

![p.7: Evaluator / VLM-as-a-judge. 왼쪽 Mona Lisa 패러디 예, 오른쪽 위 Conventional Metrics, 오른쪽 아래 VLM-as-a-Judge](figures_hi/10_p07.png)

슬라이드 p.7 읽는 법 (슬라이드 이미지):
- **가운데(회색 패널)**: 평가 한 건의 구성 요소 네 가지. (1) *Evaluation Criteria*: "이 응답이 이 패러디 작품을 이해하고 모나리자와 적절히 비교하는가?" (2) *이미지*: 모나리자 얼굴 자리에 닥스훈트(개) 얼굴을 합성한 패러디 그림. (3) *Instruction*: "Describe this photo in detail." (4) *Response to Evaluate*: 평가받을 모델의 응답("모나리자를 유머러스하게 변형한 패러디...") 그리고 *Answer*: 기준 답.
- **오른쪽 위(분홍) "Conventional Metrics"**: Rouge-1 0.372, Rouge-L 0.326, SPICE 0.282, METEOR 0.222 같은 숫자가 나오는데, 슬라이드 문구는 "Measures a shallow correlation of textual similarity of the response and answer. / Score is hard to interpret." 즉 **글자(단어) 겹침 정도만 얕게 재서, 점수가 무엇을 뜻하는지 해석하기 어렵다**.
- **오른쪽 아래(파랑) "VLM-as-a-Judge (Prometheus-Vision 13B)"**: 같은 응답에 대해 *Feedback*(왜 좋은지 문장으로 설명: "모나리자의 패러디임을 정확히 식별했고, 개의 외모와 원작 의상의 어우러짐을 자세히 묘사했다...") 그리고 *Score*("So the overall score is 5")를 낸다. 문구: "Evaluates the response based on the criteria defined by the user. / Language feedback helps to understand the reasoning behind the score decision."
- 교수는 이 예(모나리자 + 점수 5)로 judge가 어떤 출력을 내는지 설명했다 (강의 L4-5 부근).

**왜 기존 지표(ROUGE/SPICE/METEOR)는 부족한가 (일):** ROUGE는 정답 문장과 겹치는 n-gram 비율, METEOR는 어간/동의어까지 고려한 단어 일치, SPICE는 장면 그래프(객체-속성-관계) 일치를 본다. 모두 "정답 문장과 얼마나 비슷한 글인가"만 재므로, 기준 답과 단어가 달라도 올바른 응답은 낮은 점수를 받고, "물리적으로 말이 되는가" 같은 질적 기준은 아예 잴 수 없다. VLM judge는 **기준(criteria)을 글로 주면 그 기준에 맞춰 이유와 점수를 말해 주므로** 해석 가능하다.

**교수 강조 (VLM-as-a-judge 주의점, 06:54):** "프롬프트를 어떻게 쓰느냐 ... 저지의 프롬프트, 그리고 생성할 때의 프롬프트가 매우 중요 ... '논문이 VLM으로 평가했어요' 하면 얼마나 믿음직하게 평가했나 상세를 읽어보라". 점수 척도도 확인할 것: "1에서 5점인지 1에서 10점인지에 따라 점수가 달라진다".
- 왜 중요한가: judge의 질문 설계(예: "물리적으로 말이 되나?")에 따라 같은 영상도 판정이 뒤집힐 수 있어 평가 프로토콜 자체가 결과를 좌우하기 때문 (교수: "질문에 따라 잘 동작할 수도, 전혀 믿음직하지 않을 수도").

**작은 예 (일; 척도 혼동):** 같은 영상에 judge가 "4/5"를 줬다면 비율 0.8. 다른 논문이 1~10점 척도에서 "6"을 줬다면 0.6이다. 숫자만 보면 6 > 4이지만 정규화하면 반대이다. 그래서 척도를 먼저 확인하라는 말이다.

#### 스스로 점검 (0.1)
1. Q. VLM이 생성 모델 수업에서 맡는 세 역할은? A. Condition encoder, Data engine(re-captioning), Evaluator(VLM-as-a-judge).
2. Q. Conventional metric(ROUGE 등)의 약점은? A. 정답과의 단어 겹침만 얕게 재서 점수 해석이 어렵다 (슬라이드 p.7).
3. Q. VLM judge 논문을 읽을 때 무엇을 확인하라 했나? A. judge 프롬프트(질문), 생성 프롬프트, 점수 척도(1-5 vs 1-10).
4. Q. p.5의 "Axis 3" 그림은 어디서 왔나? A. 03장 비디오 모델 덱 p.21 (cross-attention vs in-context 조건 주입).

---

## 1. Contrastive Representation: CLIP

**한 줄 요약:** 이미지와 그것을 설명하는 글을 같은 "의미 공간"의 가까운 점에 놓도록 두 인코더를 함께 훈련한다. 그러면 내적(cosine) 하나로 "이 사진과 이 문장이 얼마나 맞나"를 잴 수 있다.

**왜 필요한가:** 전통적인 이미지 분류기는 "고양이/개/차" 같은 **정해진 라벨 1000개**만 맞출 수 있었다. 웹에는 라벨 없이 "사진 + 주변 글"이 널려 있다. 이 공짜 쌍을 이용하면 라벨 없이도 이미지를 이해하는 표현을 배울 수 있고, 새 개념도 글로 말하기만 하면 다룰 수 있다.

### 1.1 구조 (p.9, 08:42-14:12)

![p.9: CLIP. 텍스트 인코더(위, 보라)와 이미지 인코더(아래, 초록), N x N cosine similarity 행렬(대각 파랑 = positive), Symmetric InfoNCE 식](figures_hi/10_p09.png)

**블록별 해설 (슬라이드 이미지 + 설명):**

1. **입력 쌍 (슬라이드 그림 왼쪽):** 위쪽은 텍스트 "Pepper the aussie pup" 카드들, 아래쪽은 강아지 사진들. N개의 (이미지, 텍스트) 쌍을 한 배치로 묶는다. 같은 번호끼리가 "정답 쌍".
2. **Text Encoder (보라 사다리꼴):** 문장 N개를 각각 벡터 $T_1 \dots T_N$으로 바꾼다. 텐서 shape은 슬라이드에 **표시되지 않음**. (일: 문장마다 d차원 벡터 하나, 정규화.)
3. **Image Encoder (초록 사다리꼴):** 이미지 N장을 각각 벡터 $I_1 \dots I_N$으로 바꾼다 (shape 표시 없음).
4. **N x N cosine-similarity 행렬 (표):** 칸 $(i,j)$ = $I_i \cdot T_j$. 행 = 이미지, 열 = 텍스트. 파란 대각선 칸 $I_k \cdot T_k$ = **positive pair**(맞는 쌍). 나머지 = negative.
5. **손실 $L=\tfrac12(CE_{i\to t}+CE_{t\to i})$ (그림 위쪽 글씨):** 행 방향과 열 방향 cross-entropy의 평균.
6. 학습 데이터: 웹에서 긁은 **400M image-text pair**.

**데이터 흐름 (번호순):** (1) 배치에서 N개 쌍을 뽑는다 -> (2) 텍스트/이미지를 각 인코더에 통과 -> (3) 정규화 후 모든 이미지-텍스트 조합의 내적 N x N -> (4) 행/열 softmax cross-entropy -> (5) 두 값을 평균해 역전파, 두 인코더가 동시에 갱신된다.

- Image encoder + Text encoder. N개의 (이미지, 텍스트) 쌍을 배치로 넣는다.
- 각각 인코딩 -> feature (정규화되어 cosine 유사도) -> **N x N 유사도 행렬**.
- **대각선 = positive pair** (정답 쌍), **비대각 = negative pair**. 교수 예: 1번 이미지(강아지)와 2번 텍스트(고양이)는 다른 내용이므로 유사도가 낮아야 한다 -- "설계의 원리".
- "Contrastive"의 뜻 (교수): 1번 이미지를 텍스트 1~N번과 **대조**하는 학습 -> contrastive learning. CLIP = Contrastive Language-Image Pre-training의 약자 (14:12 부근 발화: "이 클립이 그것의 줄임말").

**자주 하는 혼동:** (a) "negative 라벨이 따로 있나?" -> 없다. 같은 배치 안의 **다른 쌍을 공짜 negative로 쓴다**. (b) "인코더가 하나인가?" -> 이미지용, 텍스트용 **두 개**이고 출력 공간만 공유한다. (c) "벡터 길이가 중요한가?" -> 정규화(cosine)하므로 방향만 의미가 있다.

### 1.2 대칭 InfoNCE 손실

슬라이드 수식 (p.9, 위 그림 오른쪽): 
$$L=\tfrac12\big(CE_{i\to t}+CE_{t\to i}\big)$$
풀어 쓰면, 유사도 $s_{ij}=\cos(x_i,y_j)$, 온도 계수 $t$ (logit scale; $\tau=1/t$):

$$L=-\frac{1}{2N}\sum_{i=1}^{N}\Big(\log\frac{e^{t\,x_i\cdot y_i}}{\sum_{j}e^{t\,x_i\cdot y_j}}+\log\frac{e^{t\,x_i\cdot y_i}}{\sum_{j}e^{t\,x_j\cdot y_i}}\Big)$$

- 첫 항: **행(row) 방향 softmax** = "이미지 i가 N개 텍스트 중 어느 것에 대응하나?" 의 cross-entropy (image->text).
- 둘째 항: **열(column) 방향 softmax** = "텍스트 i가 N개 이미지 중 어느 것에 대응하나?" (text->image).
- 교수 발화 (11:30-13:14): "행에 대해서 소프트맥스를 태워서 크로스 엔트로피 ... 반대로 세로 방향으로도 ... 두 로스를 평균 내서 쓴다. 이걸 symmetric InfoNCE라고 한다". 분자는 i가 같은 쌍(positive), 분모는 j=1..N 전체 합. "cross entropy with logits를 쓰면 softmax를 따로 쓸 필요가 없다" (11:05).
- InfoNCE 자체는 옛 논문이고, CLIP 논문 method에서 자세히 설명하지 않으니 궁금하면 InfoNCE 논문을 보라고 안내 (12:03-13:00).
- 결과: "내적만으로 이미지와 텍스트의 유사도를 계산할 수 있는 텍스트/이미지 인코더가 나온다 = CLIP의 핵심 개념" (14:12).

**수식을 말로 풀면 (일):** softmax는 "N개 후보 중 정답을 고르는 객관식 문제"이다. 정답 칸의 점수 $e^{t s_{ii}}$가 전체 합에서 차지하는 비율이 1에 가까울수록 손실($-\log$)은 0에 가깝다. 행 방향은 "이미지를 보고 N개 글 중 정답 찾기", 열 방향은 "글을 보고 N개 이미지 중 정답 찾기"이다.

**온도 $t$의 역할 (일):** $t$는 점수를 몇 배로 키워서 softmax를 뾰족하게 만드는 배율이다. cosine은 -1~1 범위라 그대로 쓰면 softmax가 너무 평평해서 구별이 안 된다.

### 1.3 [구체 예제] 3x3 유사도 행렬에서 InfoNCE 직접 계산
(예제 수치는 이해용으로 필자가 만든 것 **(일)**. 계산 규칙은 슬라이드 수식 그대로.)

배치 N=3, cosine 유사도 행렬 (행=이미지 I1..I3, 열=텍스트 T1..T3):

```
        T1    T2    T3
I1     0.8   0.3   0.1     <- 대각 0.8 / 0.7 / 0.6 = positive
I2     0.2   0.7   0.4
I3     0.1   0.3   0.6
```

**(a) 온도 tau = 0.1 (t = 10): logit = 10 x s**

```
logit   T1  T2  T3
I1       8   3   1
I2       2   7   4
I3       1   3   6
```

*image -> text (행 softmax)*
- I1: exp = [2980.96, 20.09, 2.72], 합 3003.77 -> p = [0.9924, 0.0067, 0.0009]. 정답(대각) p=0.9924, loss = -ln 0.9924 = **0.0076**
- I2: exp = [7.39, 1096.63, 54.60], 합 1158.62 -> p = [0.0064, 0.9465, 0.0471]. loss = -ln 0.9465 = **0.0550**
- I3: exp = [2.72, 20.09, 403.43], 합 426.24 -> p = [0.0064, 0.0471, 0.9465]. loss = **0.0550**
- 평균 CE_i->t = (0.0076+0.0550+0.0550)/3 = **0.0392**

*text -> image (열 softmax)*
- T1 (열 8,2,1): exp 합 2991.07 -> p(I1)=0.9966, loss **0.0034**
- T2 (열 3,7,3): exp = [20.09, 1096.63, 20.09], 합 1136.81 -> p(I2)=0.9647, loss **0.0360**
- T3 (열 1,4,6): exp = [2.72, 54.60, 403.43], 합 460.75 -> p(I3)=0.8756, loss **0.1329**
- 평균 CE_t->i = (0.0034+0.0360+0.1329)/3 = **0.0574**

*대칭 손실* L = 0.5 x (0.0392 + 0.0574) = **0.0483**

두 방향 손실이 **다른 이유**: 행 softmax는 텍스트 3개를, 열 softmax는 이미지 3개를 경쟁 상대로 삼는다. T3 열에서는 I2가 0.4로 비교적 높아(hard negative) 손실이 커진다 (0.1329 vs 행 방향 0.0550). 그래서 두 방향을 평균한다 (한쪽만 쓰면 반대쪽 구조가 학습되지 않음).

**(b) 온도 tau = 1 (t = 1): logit = s 그대로**
- I1 행: exp = [2.226, 1.350, 1.105], 합 4.681 -> p(정답) = 0.4755, loss -ln 0.4755 = 0.7434 (v1은 0.7431로 적었으나 소수점 반올림 차이; 정확값 0.7434)
- I2 행: exp = [1.221, 2.014, 1.492], 합 4.727 -> p = 0.4260, loss 0.8535
- I3 행: p = 0.4260, loss 0.8535 -> 평균 **0.8167** (행 방향만)
- 온도를 0.1 -> 1로 올리면 손실이 0.039 -> 0.817로 20배 커진다: softmax가 평평(flat)해져 positive를 충분히 밀어주지 못한다.

**해석 (일):** tau가 작으면(t 큼) 분포가 뾰족해져 hard negative(예: 0.4짜리 오답)에 더 민감하게 gradient가 쏠린다. 반대로 너무 작으면 학습이 불안정하다. CLIP은 tau를 고정하지 않고 **학습 파라미터**로 둔다 (log-parameterized, 초기값 0.07; 일).

**왜 positive는 "정답"이고 batch의 나머지는 모두 negative인가:** 웹에서 긁은 쌍만 있고 negative 라벨은 따로 없다. 배치 안의 다른 샘플을 negative로 "공짜로" 쓰기 때문에 **배치가 클수록 negative가 많아 더 좋은 표현**이 된다 (일). 이것이 SigLIP이 풀려는 문제의 배경이기도 하다 (batch-wide 정규화 비용).

**손으로 따라 해 보기 (일; 더 작은 예):** N=2, $s=\begin{pmatrix}0.9&0.1\\0.2&0.8\end{pmatrix}$, $t=1$. 첫 행: $e^{0.9}=2.460$, $e^{0.1}=1.105$, 합 3.565, p=0.690, loss=0.371. 둘째 행: $e^{0.2}=1.221$, $e^{0.8}=2.226$, 합 3.447, p=0.646, loss=0.437. 행 방향 평균 0.404. 숫자가 작을수록 "정답을 더 확신"한다는 뜻이다.

### 1.4 CLIP zero-shot 분류 (p.10, 15:22-16:43)

![p.10: CLIP zero-shot 분류. 클래스 이름 -> "a photo of a {class}" 프롬프트 -> 텍스트 임베딩, 이미지 임베딩과 cosine, argmax](../textbook/figures/10_p10.png)

**블록별 해설 (슬라이드 이미지 + 강의):**
1. **프롬프트 만들기:** 클래스 이름(예: dog, cat, ... 1000개)을 `"a photo of a {class}."` 문장에 끼워 넣는다 (교수: "어쩌고 자리에 클래스명을 다 집어넣는다").
2. **텍스트 인코더:** 문장 1000개 -> 벡터 $t_1..t_{1000}$ (한 번만 계산해 두면 재사용).
3. **이미지 인코더:** 분류할 이미지 -> 벡터 $v$.
4. **cosine + argmax:** $v$와 각 $t_k$의 cosine을 구해 가장 큰 인덱스가 예측. 교수 예: "코사인 시밀러리티를 가장 크게 하는 인덱스가 3번 -> 3번 클래스가 정답".
- 왜 zero-shot이 되나: 학습 때 분류 라벨 없이 임의 문장과 이미지를 정렬했으므로, 새 클래스 이름도 문장 형태로 같은 공간에 임베딩할 수 있다 (일).
- 교수: CLIP은 이미지 편집 등 "사용처가 매우 많다" (17:19).

**왜 "a photo of a ..." 템플릿인가 (일):** 학습 캡션은 문장 형태인데 단어 하나("dog")만 넣으면 분포가 달라진다. 문장 형태로 맞추면 정확도가 오르는 경향이 알려져 있다.

**작은 예 (일):** 클래스 3개의 텍스트 벡터와 이미지의 cosine이 [0.21, 0.33, 0.27]이면 argmax는 2번 클래스. 절대값 0.33이 작아 보여도 상대 비교만 한다.

### 1.5 SigLIP (p.11, 17:19-19:56)

![p.11: SigLIP. 위: CLIP의 두 softmax 항 -> 오른쪽의 이중합 pairwise sigmoid 식 ($z_{ij}$ 포함). 아래: 같은 N x N 행렬 그림. 문구 "Default vision encoder in recent VLMs"](figures_hi/10_p11.png)

**블록별 해설:** (그림 위쪽) 왼쪽 식 = CLIP 손실(앞 절의 두 softmax 항). 가운데 굵은 화살표 = "이 식을 오른쪽으로 바꾼다". 오른쪽 식 = $-\frac1{|B|}\sum_i\sum_j \log\frac{1}{1+e^{z_{ij}(-t x_i\cdot y_j+b)}}$, 밑줄 괄호가 한 쌍의 손실 $\mathcal L_{ij}$. (그림 아래쪽) 네트워크 구조와 N x N 행렬은 **CLIP과 똑같다**(복붙 그림). 즉 인코더 구조는 그대로이고 **손실만 바뀐다**.

- 이름: Sigmoid Loss for Language-Image Pre-training. 교수: "모든 것에 의문을 제기하는 사람이 N개 클래스에 대해 softmax CE를 하는 게 최적이 아닐 수도 있다고 했다. CLIP에서 **C 부분(Contrastive)만 식으로 바꾼 것**" (녹취상 "시그모이드 로스를 사용해서 똑같은 짓을 한 것").
- 핵심 변화 (슬라이드): **Softmax -> pairwise sigmoid**.
$$L=-\frac1{|B|}\sum_{i=1}^{|B|}\sum_{j=1}^{|B|}\log\frac{1}{1+e^{z_{ij}(-t\,x_i\cdot y_j+b)}}\qquad\text{(슬라이드 p.11 표기 그대로)}$$
 여기서 $z_{ij}=+1$ (i=j, positive), $-1$ (i!=j, negative). $t$는 온도, $b$는 bias.
- 교수 설명: CLIP은 1번 이미지와 1..N번 텍스트 **N개를 한 번에 softmax**. SigLIP은 (1,1), (1,2), (1,3)... **쌍마다 독립적으로** 시그모이드 (각 쌍이 "맞는 쌍인가 아닌가"의 이진 분류).
- 결과 (교수): zero-shot classification 등 downstream에서 더 잘 되더라는 실험 검증. "처음에는 사람들이 별로 안 좋아하다가 **1년 지나고부터는 전부 SigLIP**". 슬라이드: **Default vision encoder in recent VLMs.**

#### 1.5.1 부호 규약 정리 (리뷰 M#1 반영; 이 절을 꼭 읽을 것)

슬라이드 식을 글자 그대로 읽으면 지수는 $z_{ij}(-t\,x\cdot y + b)$ 이다. $z=+1$(positive)이면 지수는 $-t\,s+b$, 손실은 $\log(1+e^{-ts+b}) = \log(1+e^{-(ts-b)})$ 이므로 **실효 logit = $ts - b$** 이다. 그런데 일반적인 구현(그리고 아래 예제)은

> **구현 규약 (일):** $\text{logit}_{ij} = t\,x_i\cdot y_j + b$, 손실 $\ell_{ij}=\log\!\big(1+e^{-z_{ij}\cdot \text{logit}_{ij}}\big)$.

즉 **슬라이드 식의 $b$는 구현 규약의 $b$와 부호가 반대**이다(슬라이드 $b$ = $-b_{\text{구현}}$). 슬라이드 식은 원 논문 표기를 그대로 옮긴 것이고 구현 규약과 b 부호가 다르다는 점은 일반 지식이다. 이 장의 모든 예제와 해설은 **구현 규약(logit = t s + b)** 으로 통일한다. "bias를 음수로 둔다"는 말도 **구현 규약의 b가 음수(예: -5)** 라는 뜻이다.

**부호를 틀리면 어떻게 되나 (수치로 확인, 일):** 아래 1.6절 예제에서 슬라이드 식을 글자 그대로 $b=-5$로 계산하면 실효 logit이 $10s+5$가 되어 총합 44.007, $L=14.669$가 나온다. 구현 규약 $b=-5$ ($10s-5$)에서는 총합 약 1.1408(항별 4자리 반올림 합은 1.1407), $L\approx 0.380$ (아래 본문은 반올림 합으로 0.3802)이다. 두 결과가 40배 가까이 다르다. 그래서 반드시 규약을 먼저 확인한다.

### 1.6 [구체 예제] 같은 3x3 행렬에 SigLIP 손실 적용
(t, b는 **(일)** 필자가 정한 값: t=10, **구현 규약의 b=-5**. 원 논문은 b를 큰 음수로 초기화하는 것이 핵심 트릭.)

logit = 10 x s - 5 (구현 규약):
```
logit   T1   T2   T3
I1       3   -2   -4
I2      -3    2   -1
I3      -4   -2    1
```
각 쌍 손실: $\ell_{ij}=\log(1+e^{-z_{ij}\cdot logit_{ij}})$

- **Positive (z=+1, 대각)**: ln(1+e^-3)=0.0486, ln(1+e^-2)=0.1269, ln(1+e^-1)=0.3133 -> 합 0.4888
- **Negative (z=-1, 비대각)**: 손실 = ln(1+e^{logit})
  - I1: (T2) ln(1+e^-2)=0.1269, (T3) ln(1+e^-4)=0.0181
  - I2: (T1) ln(1+e^-3)=0.0486, (T3) ln(1+e^-1)=0.3133 (hard negative)
  - I3: (T1) 0.0181, (T2) 0.1269
  - 합 0.6519
- 총합 = 1.1407, 1/|B| = 1/3 -> **L_SigLIP = 0.3802**

관찰:
1. positive 3개 + negative 6개 = 9개의 **독립 이진 분류**. softmax처럼 "합이 1이 되도록 경쟁"하지 않으므로, 한 행 안에서 여러 개가 동시에 높아도 서로를 억누르지 않는다.
2. negative가 positive보다 압도적으로 많다 (N^2-N vs N). 이 불균형을 학습 초기에 흡수하는 것이 **bias b를 음수로 둔 이유** (구현 규약 b=-5이면 아무 정보 없을 때, 즉 $x\cdot y=0$일 때 sigmoid(-5)=0.0067로 "대부분 negative"라는 prior를 깔아준다) **(일)**.
3. I2-T3(0.4)는 hard negative라서 손실 0.3133으로 가장 큰 기여를 한다. CLIP에서도 같은 위치가 T3 열 손실 0.1329로 가장 컸다 -> 둘 다 어려운 negative에 gradient를 몰아준다.

**한 쌍만 따로 보는 법 (일):** 한 쌍의 점수가 logit $=3$이고 정답(positive)이면 시그모이드 확률 $\sigma(3)=0.953$, 손실 $-\ln 0.953 = 0.0486$. 같은 logit 3인데 오답(negative)이면 정답이라 믿을 확률이 0.953이라 손실은 $\ln(1+e^{3})=3.049$로 크다. 같은 점수라도 라벨에 따라 손실이 정반대로 움직인다는 점이 이진 분류의 핵심이다.

### 1.7 왜 sigmoid는 batch 전체 정규화가 필요 없나 (why)
- softmax의 분모 $\sum_j e^{t\,x_i\cdot y_j}$는 **배치 안의 모든 샘플**을 알아야 계산된다 -> 여러 GPU에 배치를 나눈 경우 모든 GPU의 텍스트/이미지 feature를 all-gather로 모아야 한다. 또 행/열 두 방향 모두 필요하다 (일).
- sigmoid 항 $\ell_{ij}$는 (i, j) **한 쌍만** 보면 계산된다. 합 연산만 있고 정규화 상수가 없으므로, 배치를 쪼개 장치별로 부분 합만 구해 더해도 같다 -> 메모리/통신 효율이 좋고 **배치 크기와 손실 정의가 분리**된다 (일; SigLIP 논문의 주장).
- 교수 발화는 "N개를 한 번에 softmax를 태웠던 것을 pairwise sigmoid로 바꿨다" 까지이다. 위 효율 논거는 강의에 없고 **(일)** 로 구분할 것.

### 1.8 CLIP vs SigLIP 비교표

| 항목 | CLIP | SigLIP |
|---|---|---|
| 손실 | 대칭 InfoNCE (softmax CE, 행+열) | pairwise sigmoid (이진 CE) |
| 정규화 | 배치 전체 (분모 합) | 없음 (쌍별 독립) |
| positive/negative | 대각 vs 같은 행/열 | z_ij = +1 / -1 로 모든 쌍 라벨링 |
| 추가 파라미터 | 온도 | 온도 t + bias b |
| 위치 | 초기 표준, LLaVA의 vision encoder | "최근 VLM의 default vision encoder", Janus 이해 쪽 인코더 |

**혼동 방지:** "SigLIP은 새 모델 구조인가?" -> 아니다. 슬라이드 그림에서 보듯 인코더는 같고 **손실만** 바꾼 것이다 (교수: "C 부분만 식으로 바꾼 것").

### 1.9 CLIP/SigLIP의 한계 (p.12, 20:08-23:50)
(v1의 "시험 단골" 표현은 전사에 근거가 없어 삭제했다. 리뷰 M#2.)

슬라이드 4줄 + 교수 설명:

1. **One global vector per image.** 이미지 전체를 벡터 하나로 요약. 교수: 강아지 외에 잔디밭도 있는데 하나의 벡터로 충분한가?
2. **Weak at counting, spatial relations, fine-grained grounding.**
   - counting: 강아지 1마리~N마리 이미지를 "a photo of one dog / two dogs..." 프롬프트로 분류하면 대각 유사도가 높게 나와야 하는데 그렇지 않다 (21:21-22:00).
   - spatial: "고양이가 강아지 왼쪽/오른쪽"을 못 맞춘다.
   - grounding: 택시 뒤에 매달린 사람 사진에서 "이 아저씨가 어디 있나요?"에 "택시 뒷부분에 매달려 있다"로 답하는 식의 능력이 약하다 (22:37).
3. **Text encoder behaves like a bag of words.** 단어 순서를 구분 못함. 교수 예: "I ride horses" vs "horses ride I" 처럼 같은 단어, 다른 의미 (녹취는 "im ID 홀스 ... 폴 스위스 아이디 i"로 오인식; 의미는 같은 단어 다른 순서의 문장).
4. **-> 언어 모델이 시각 토큰을 읽어야 한다.** (결론; 24:00 "CLIP/SigLIP 형태가 아니라 LLM 계열처럼 비주얼 입력을 처리해야겠다")

왜 이런 한계가 생기나 (일): 대조 학습의 목표는 "이 이미지 전체가 이 캡션과 맞는가"라는 **전역 매칭**뿐이라, 개수/위치/순서 정보가 없어도 손실을 낮출 수 있다 (shortcut). 웹 캡션이 짧고 개수/위치를 거의 서술하지 않는 것도 원인.

**bag of words 작은 예 (일):** 단어 주머니로 보면 {dog, bites, man}은 "dog bites man"과 "man bites dog"이 똑같다. 의미는 정반대인데 벡터가 거의 같으면 이미지와의 cosine도 같다.

#### 스스로 점검 (1장)
1. Q. CLIP 손실에서 행 softmax와 열 softmax는 각각 무엇을 묻나? A. 행: 이미지 하나에 대해 N개 텍스트 중 정답 찾기(image->text). 열: 텍스트 하나에 대해 N개 이미지 중 정답 찾기(text->image). 평균이 symmetric InfoNCE.
2. Q. 위 3x3 예에서 tau=0.1일 때 L은? A. 0.5 x (0.0392+0.0574) = 0.0483.
3. Q. 온도를 0.1에서 1로 올리면 왜 손실이 커지나? A. logit 차이가 줄어 softmax가 평평해져 정답 확률이 낮아진다(행 방향 0.039 -> 0.817).
4. Q. SigLIP에서 $z_{ij}$는? A. i=j면 +1(positive), 아니면 -1(negative). 모든 (i,j)쌍을 독립 이진 분류.
5. Q. 이 장의 SigLIP 예제 부호 규약은? A. logit = t x.y + b, 손실 log(1+exp(-z logit)). 슬라이드 식의 b 부호는 반대로 읽는다.
6. Q. logit=-2인 negative 쌍의 손실은? A. ln(1+e^{-2}) = 0.1269.
7. Q. CLIP/SigLIP이 개수를 못 세는 이유는? A. 전역 매칭 목적이라 개수 정보 없이도 손실이 낮아질 수 있고, 이미지당 벡터 하나로 요약되기 때문(일 + 슬라이드).

---

## 2. 비전을 LLM에 연결하기 (Connector)

**한 줄 요약:** 이미 잘 훈련된 "눈"(vision encoder)과 "뇌"(LLM)를 버리지 않고, 둘 사이에 작은 "통역기"(connector)만 새로 만들어 끼운다.

**왜 이렇게 하나:** CLIP/SigLIP만으로는 개수, 위치, 순서를 못 다룬다(1.9절). 그렇다고 이미지-텍스트 모델을 처음부터 전부 학습하면 비용이 막대하다. LLM은 이미 언어/추론을 잘하므로, 이미지를 "LLM이 읽을 수 있는 토큰 열"로 바꿔 주기만 하면 된다.

### 2.1 공통 템플릿 (p.14, 24:00-27:22)

![p.14: A common template. 아래: Vision Encoder(파랑) -> Projection W(주황) -> H_v 토큰(흰 칸 3개), 언어 지시 X_q -> H_q 토큰(회색 3개) -> Language Model f_phi -> Language Response X_a(초록)](figures_hi/10_p14.png)

```
Vision encoder  ->  Connector  ->  LLM
```
**블록별 해설 (슬라이드 이미지 + 강의):**
1. **$X_v$ (Image):** 입력 이미지. (shape 표시 없음)
2. **Vision Encoder (파란 박스):** 이미지를 feature $Z_v$로 바꾼다. 사전학습된 모델(CLIP/SigLIP 등)이며 LLM과 무관하게 학습되었다.
3. **Projection $W$ (주황 박스):** $Z_v$를 LLM의 토큰 공간으로 보내는 층. 그림에서 둥근 화살표 $Z_v \to H_v$. 결과 $H_v$ = **시각 토큰**(그림의 흰 칸 3개, 개수는 예시).
4. **$X_q$ (Language Instruction):** 사용자의 글 지시. 토크나이저/임베딩을 거쳐 $H_q$ (회색 칸 3개).
5. **Language Model $f_\phi$ (연두색 띠):** 시각 토큰 $H_v$와 글 토큰 $H_q$를 **한 줄로 이어서** 입력받는다 (그림에서 6개 칸에서 위로 올라가는 선들이 모든 칸에 연결).
6. **Language Response $X_a$ (초록 칸):** LLM이 한 토큰씩 생성하는 답.

**데이터 흐름:** (1) 이미지 -> (2) encoder가 $Z_v$ -> (3) $W$가 $H_v$ -> (4) $H_v$와 $H_q$를 연결해 LLM -> (5) 답 $X_a$를 자기회귀 생성. 교수 설명: LLM 뼈대는 그대로 두고, 단어(토큰)가 들어갈 자리에 이미지를 넣는다. 이 feature는 **LLM 공간과 맞지 않으므로**(vision encoder는 LLM과 무관하게 사전학습) **projection layer**(한 공간에서 다른 공간으로 보내는 층)를 거쳐 토큰으로 만든다.

**3대 설계 선택 (p.14, 슬라이드 오른쪽 위):**
1. How many visual tokens? (몇 개의 시각 토큰?) -- 교수: 옛날 분류 모델은 224 x 224로 고정했는데 여기도 그럴 것인가?
2. Where to inject: input 단 vs cross-attention? (이미지를 텍스트 토큰처럼 입력에 붙일지, LLM 내부에 다른 방식으로 넣을지)
3. What to freeze? (LLM을 얼릴지, vision encoder를 얼릴지)

**이 세 질문이 이후 모든 모델을 구분하는 기준이다:** 2.3~2.5절의 각 모델은 세 질문에 대한 서로 다른 답이다 (아래 2.7 표).

### 2.2 시각 토큰 수 산수 (ViT patch) -- 숫자 감각

**토큰이란 (일):** LLM이 한 번에 처리하는 최소 단위 벡터 한 개. 이미지에서는 ViT가 이미지를 바둑판처럼 $P\times P$ 패치로 자르고 패치 하나를 토큰 하나로 만든다.

ViT 구조 **(일)**: 토큰 수 = $(H/P)\cdot(W/P)$.

| 입력 해상도 | 패치 P | 격자 | 토큰 수 | 비고 |
|---|---|---|---|---|
| 224 x 224 | 14 | 16 x 16 | **256** | 14로 나눠떨어짐 |
| 224 x 224 | 16 | 14 x 14 | 196 | (일) 고전 ViT-B/16 |
| **336 x 336** | 14 | 24 x 24 | **576** | 슬라이드 p.20: LLaVA-1.5 "576 (336 px)", CLIP ViT-L/14 |
| 448 x 448 | 14 | 32 x 32 | 1024 | (일) |
| 28 x 224 | 14 | 2 x 16 = 32 -> 2x2 merge -> 8 | **8** | 교수 Qwen2-VL 예: "세로 28 가로 224 ... 토큰이 8개" (45:23-46:25) |

- 왜 "더 큰 해상도 = 더 큰 비용": 토큰 수 N에 대해 self-attention은 **O(N^2)**. 336px(576토큰) vs 224px(256토큰)은 토큰 2.25배, attention 연산 약 5배 (576^2/256^2 = 5.06). (일) 슬라이드 요지: "More pixels -> more tokens -> more compute" (p.18, p.19).
- ViT-L/14 이름의 "/14" = 패치 크기 14 (p.17의 "CLIP ViT-L/14").
- 교수 예: 720p나 4K 이미지는 토큰이 훨씬 많다; 고양이 그림을 아주 작게/아주 크게 줘도 맞출 수 있느냐가 문제 (42:21-44:55).

**작은 검산 (일):** 336/14 = 24 이므로 24 x 24 = 576. 448/14 = 32 이므로 32 x 32 = 1024. 1024/576 = 1.78배 토큰, 1024^2/576^2 = 3.16배 attention.

**자주 하는 혼동:** "토큰 수 = 픽셀 수"가 아니다. 한 패치(14x14=196픽셀)가 토큰 1개이므로 336x336 이미지(112,896 픽셀)가 576토큰이 된다.

### 2.3 Flamingo (p.15, 28:01-33:50)

![p.15: Flamingo. 왼쪽 텍스트 요약, 오른쪽 구조도: (아래) Interleaved visual/text data -> 각 이미지마다 Vision Encoder(눈송이=frozen) -> Perceiver Resampler(보라=학습) -> (위) n개의 LM block(frozen)과 GATED XATTN-DENSE(보라) 층 -> Output: text "a very serious cat."](figures_hi/10_p15.png)

DeepMind 모델. 입력은 **interleaved visual/text data** (이미지, 텍스트, 이미지, 텍스트 ... 번갈아). 예: [이미지 고양이] "This is a very cute cat." / [이미지] 출력 "a very serious cat."

**블록별 해설 (슬라이드 이미지, 범례: 파란 눈송이 = Pretrained and frozen, 연보라 = Trained from scratch):**
1. **Interleaved visual/text data (그림 맨 아래 회색 띠):** 강아지 사진 + "This is a very cute dog." + 고양이 사진 + "This is" 처럼 이미지와 글이 섞인 입력.
2. **Processed text (바로 위 흰 띠):** `<image> This is a very cute dog.<image> This is` -- 이미지 자리에 특수 토큰 `<image>`를 넣은 글.
3. **Vision Encoder (파랑, 눈송이):** 이미지마다 하나씩. **Frozen**(NFNet). 슬라이드 텍스트: "Frozen vision encoder (NFNet)".
4. **Perceiver Resampler (보라):** 이미지 feature(개수 가변)를 받아 **항상 64개 토큰**으로 만든다. 학습되는 모듈 (shape은 그림에 표시 없음; 슬라이드 텍스트: "Variable number of features -> 64 tokens").
5. **GATED XATTN-DENSE (보라) + LM block (파랑, 눈송이):** LLM의 각 블록(1st ... n-th) 앞에 gated cross-attention + dense 층이 **끼워져** 있다. LM block 자체는 frozen. 시각 토큰(Resampler 출력)이 그림의 화살표대로 각 XATTN-DENSE 층으로 들어간다.
6. **Output: text:** LLM이 다음 글 "a very serious cat."을 생성.

**데이터 흐름:** (1) 이미지/글 섞인 입력 -> (2) 이미지는 frozen encoder -> (3) Resampler로 64토큰 -> (4) 글은 LM으로, 시각 토큰은 각 층의 gated cross-attention으로 -> (5) 다음 글 토큰 생성. **시각 토큰이 입력 시퀀스에 이어붙지 않고 cross-attention 경로로만 들어간다**는 점이 LLaVA와의 큰 차이이다 (2.7, 7.2절).

- **Frozen vision encoder (NFNet)** -- 학습 안 함 (파란색=frozen, 분홍(연보라)=학습).
- **Perceiver Resampler**: 가변 개수의 feature -> **항상 64 토큰**.
  - 교수 설명 (30:50-32:58): 이미지가 작든 크든 패치 토큰 개수가 달라지지만, **고정된 개수(64)의 learnable query**를 만들고, 인코더 출력 토큰을 key/value로 두어 **cross-attention**을 하면 출력 개수 = query 개수 = 64. "토큰이 더 많아져도 똑같은 연산을 거치면 똑같은 개수가 나온다."
  - query는 네트워크와 함께 학습된다. 어텐션 가중치로 "필요한 것을 골라 합쳐서 내보낸다" -- 샘플링과 비슷하므로 resampler라 부른다. 이 원리가 "계속 여기저기 쓰이니 기억해 두라" (교수).
  - 수식: $\text{Out}=\mathrm{softmax}(QK^\top/\sqrt d)V$ with $Q\in\mathbb R^{64\times d}$ (learned), $K,V\in\mathbb R^{M\times d}$ (M = 패치 수). 출력 $\in\mathbb R^{64\times d}$ **(일; 수식 표기)**.
- LLM 쪽: **gated cross-attention (GATED XATTN-DENSE)** 층을 LM 블록 사이에 삽입 (교수는 "중요하지만 오늘 흐름상 생략").
- **비디오도 같은 모듈:** 프레임을 그냥 넣으면 된다. "이미지 크기가 어떻든 64개로 고정되므로 비디오가 1초든 10초든 상관없이 64개" (33:50). 슬라이드: "Same module for images and video frames".
  - 주의 **(일)**: 프레임마다 64씩이면 프레임 수에 비례해 늘어난다. "고정"은 *프레임당* 고정이다.

#### Perceiver Resampler 작은 숫자 예 (일)
shape만 따라가 보자 (d는 예시로 4, 패치 M=6, query 2개로 축소한 장난감 예; 실제는 query 64).
- 입력 feature $K=V$: 6 x 4 (패치 6개). Query $Q$: 2 x 4 (학습되는 파라미터).
- 점수 $QK^\top$: (2x4)(4x6) = **2 x 6**. softmax는 각 query(행)마다 6개 패치에 대한 가중치(합 1).
- 출력 = (2x6)(6x4) = **2 x 4**. 패치가 6개든 600개든 출력은 항상 **2 x 4**.
- 예: query 1의 가중치가 [0.7, 0.1, 0.1, 0.05, 0.03, 0.02]이면 출력 1은 패치 1의 값을 70% 섞은 벡터. 즉 "필요한 패치를 골라 합친" 것.

**왜 이게 중요한가:** 출력 크기가 입력 크기와 분리되므로, 해상도나 프레임 수를 바꿔도 LLM 쪽 코드를 건드릴 필요가 없다.

### 2.4 BLIP-2 Q-Former (p.16, 34:31-38:12; 녹취 "블랙 2/큐포머")

![p.16: BLIP-2 Q-Former. 왼쪽 점선 상자 "Vision-and-Language Representation Learning": Image Encoder(눈송이) -> Q-Former(Querying Transformer) <- Queries, Text. 오른쪽 점선 상자 "Vision-to-Language Generative Learning": Q-Former 출력 -> LLM(눈송이) -> 노을 사진 + "Write a romantic message..." 에 대한 답](figures_hi/10_p16.png)

**블록별 해설 (슬라이드 이미지):**
1. **Image Encoder (파랑, 눈송이=frozen):** 이미지를 feature로. 학습 안 함.
2. **Queries (색색 작은 칸들):** 학습되는 32개의 query 벡터 (슬라이드 텍스트 "32 learned queries"). 그림 아래에서 Q-Former로 들어간다.
3. **Text (Q-Former 아래 오른쪽):** Stage 1에서 함께 입력되는 텍스트.
4. **Q-Former (노란 박스, Querying Transformer):** 가운데의 유일한 학습 대상. 쿼리가 image feature에 cross-attention해서 32개의 출력 벡터를 만든다. (shape 표시 없음; 슬라이드: 32 queries)
5. **오른쪽 패널: LLM(파랑, 눈송이=frozen):** Q-Former의 32개 출력이 LLM 앞에 붙어 **soft prompt** 역할. 예시 입력: 노을 사진 + "Write a romantic message that goes along this photo." -> 출력 "Love is like a sunset, it's hard to see it coming but when it does it's so beautiful."

**두 단계:**
- **Stage 1: representation learning** (vision-and-language 표현 학습). 쿼리와 텍스트를 함께 입력. 손실 3개 (교수: "I-T는 image-text, C=contrastive, M=matching, G=generation"):
  - **ITC** Image-Text Contrastive: CLIP류 정렬
  - **ITM** Image-Text Matching: 쌍이 맞는지 이진 판정
  - **ITG** Image-grounded Text Generation: 이미지로부터 캡션 생성
- **Stage 2: generative learning**: Q-Former 출력(32 토큰)을 선형층으로 LLM 입력 차원에 맞춰 **soft prompt**로 LLM에 붙임. LLM은 그대로 두고 Q-Former만 다시 맞춤.

**데이터 흐름 (번호순):** (1) Stage 1에서는 [이미지] + [텍스트]로 세 손실 학습 -> (2) Stage 2에서는 Q-Former 출력 32개를 LLM 앞에 붙임 -> (3) LLM이 프롬프트에 맞는 글 생성.

- **Flamingo와 대조 (교수, 38:12):** 둘 다 encoder와 LLM을 얼리지만 Flamingo는 LLM 블록 사이에 gated xattn 층을 **끼워 넣었으므로 엄밀히는 LLM을 조금 고친 것**이고, BLIP-2는 LLM을 진짜 그대로 두어 "LLM의 능력을 까먹지 않게 한다"는 장점. (교수: "BLIP-2는 많이 쓰였지만 지금은 조금 덜 쓰인다")

**soft prompt란 (일):** 단어 사전에 있는 토큰이 아니라 학습으로 얻은 연속 벡터를 입력에 직접 끼워 넣은 것. 글자로 읽을 수는 없지만 LLM에게는 "앞에 붙은 맥락"으로 작용한다.

**왜 Q-Former를 두 단계로 학습하나 (일):** Stage 1은 "이미지에서 글과 관련된 정보를 뽑는 능력"을 먼저 만들고(ITC/ITM/ITG), Stage 2는 그 결과를 LLM이 소화할 형태로 맞춘다.

**Resampler vs Q-Former 비교 (교수: "동작이 매우 비슷"):** 둘 다 learned query + cross-attention으로 고정 개수 토큰을 만든다. 차이: 개수(64 vs 32), 위치(Flamingo는 LLM 블록 안 cross-attn 경로, BLIP-2는 입력 soft prompt), Q-Former의 3손실 사전학습.

### 2.5 LLaVA (p.17, 39:11-41:34)

![p.17: LLaVA visual instruction tuning. 왼쪽 텍스트: CLIP ViT-L/14 + projector + LLM (Vicuna), LLaVA-1.5: 2-layer MLP projector, GPT-4 writes 158K instruction samples from captions and boxes, Stage 1: train projector only, Stage 2: projector + LLM. 오른쪽 아래: p.14와 같은 구조도](figures_hi/10_p17.png)

**블록별 해설 (슬라이드 이미지 + 강의):** 구조도는 p.14 공통 템플릿과 같다. 채워 넣은 부품이 LLaVA의 정체이다.
1. **Vision Encoder = CLIP ViT-L/14** (frozen). 교수: "이 시절엔 아직 SigLIP이 없었다".
2. **Projection $W$ = projector.** 원 LLaVA는 선형 1층, **LLaVA-1.5는 2-layer MLP** (슬라이드 "LLaVA-1.5: 2-layer MLP projector", 교수: "레이어 하나였는데 2개를 썼더니 잘 되었다"). 각 패치 토큰을 **독립적으로** LLM 차원으로 변환하므로 토큰 개수는 그대로(576 -> 576) (일).
3. **Language Model = LLM (Vicuna).**
4. **학습 데이터:** GPT-4가 만든 158K 지시 샘플 (아래).
5. **2단계 학습:** Stage 1 projector만, Stage 2 projector + LLM (vision encoder는 계속 frozen).

- **데이터 (이미지-질문-답변 triplet)**: GPT-4에게 **이미지를 보여주지 않고** caption + bounding box(자동차, 사람 등의 좌표 텍스트)만 주고 instruction 샘플을 만들게 했다. **158K** 샘플 (슬라이드; 녹취는 "128k"로 오인식).
  - 왜 이게 가능한가: 당시 GPT-4는 텍스트 전용이었으므로 이미지를 텍스트(캡션+박스)로 "번역해서" 보여준 것 (일).
- 이 데이터로 학습하는 것을 **visual instruction tuning**이라 부른다.
- **2-stage 학습:** Stage 1 = **projector만** 학습 (vision encoder, LLM frozen). Stage 2 = **projector + LLM** 같이 학습 (vision encoder는 여전히 frozen). 교수: "이 방식이 일종의 표준으로 자리잡았다."

**작은 예 (일; 합성 데이터의 모양):** 캡션 "A man ironing clothes on the back of a yellow taxi." + 박스 [person (0.3,0.2,0.5,0.6), car (0.0,0.4,1.0,0.9)]를 텍스트로 GPT-4에 주고 "이 장면에서 특이한 점은?"이라는 질문-답 쌍을 만들게 한다. 모델은 나중에 진짜 이미지만 보고 같은 답을 내도록 학습한다. (좌표 값은 필자가 만든 예시.)

**LLaVA의 위치:** 입력단에서 이미지 토큰을 텍스트 토큰 옆에 이어붙이는 **in-context 방식**(0.1.1절 오른쪽 그림에 해당) **(일; 필자의 용어 연결)**. 슬라이드 p.14 그림에서 $H_v$와 $H_q$가 한 줄로 연결되는 것과 부합.

### 2.6 해상도 처리: 두 접근 (p.18-19, 42:21-46:25)
문제: 이미지 크기가 제각각 (작은 것, 4K). 모두 224/336으로 resize하면 정보 손실, 크게 쓰면 토큰 폭증.

#### (a) Multiple resolutions (p.18)

![p.18: Resolution vs. token count -- Multiple Resolutions (LLaVA-1.5). 원본 택시 사진 -> split(2x2 타일 4장) -> 각각 encode(색 격자 4묶음) -> flatten -> LLM. 동시에 원본 -> resize(작은 전체 이미지 1장) -> encode(보라 2x2) -> flatten -> LLM](figures_hi/10_p18.png)

**블록별 해설 (슬라이드 이미지):**
1. **원본 이미지(왼쪽):** 해상도가 큰 택시 사진.
2. **위쪽 경로 split -> encode -> flatten:** 원본을 2x2 = **4개 타일**로 자르고, 타일마다 encoder로 인코딩(색깔 4개 묶음 = 타일 4개의 패치 토큰), 펼쳐서(flatten) LLM에 넣는다.
3. **아래쪽 경로 resize -> encode -> flatten:** 타일 하나와 같은 크기로 **전체 이미지를 축소**해 인코딩(보라색 한 묶음). 타일만 있으면 전체 맥락이 사라지기 때문에 추가한다.
4. **LLM:** 4개 타일 토큰 + 1개 전체 토큰 묶음을 모두 받는다.

- 큰 이미지를 **타일로 split** -> 각 타일을 각각 encode (패치화).
- 그러면 전체 맥락이 없으므로 **전체 이미지를 타일과 같은 크기로 resize** 해서 또 encode.
- 모두 flatten 해서 LLM에 입력 (슬라이드 그림: 2x2 타일 4개 + 전체 1개).
- 장점: 크기가 다른 입력도 잘 맞춘다. 단점: 시각 토큰이 많아져 계산량 증가. **(일 산수)** 336px 타일 4+1개 = 5 x 576 = 2,880 토큰 (단일 336px 576 토큰의 5배).
- **교수 핵심 (44:55):** "여러 해상도에서 잘하는 능력을 토큰 비용을 많이 내면서 취할 것인가, 토큰이 아까우니 그 능력을 버리고 싸게 갈 것인가를 잘 고민해야 한다." -> trade-off 문제.

**슬라이드 내부 불일치 주의 (리뷰 L#4):** 슬라이드 p.18은 이 split+resize 방식에 "Multiple Resolutions (**LLaVA-1.5**)"라는 라벨을 붙였고 교수도 그렇게 설명했다 (L43-44). 그러나 p.20 비교표는 **LLaVA-1.5 = 576 (336 px)** 으로, 336px 한 장의 단일 해상도 토큰 수를 적었다. 타일 방식이라면 5 x 576 = 2,880이어야 하므로 두 슬라이드가 서로 맞지 않는다. 필자의 해석 **(추정)**: p.20의 576은 336px 단일 입력 기준 수치이고, p.18의 타일링은 해상도를 키운 확장 구성을 그린 것으로 보인다. 정리하면 "p.20 표의 576은 단일 336px 기준, 타일링 시에는 그 몇 배"로 읽으면 두 슬라이드와 모두 충돌하지 않는다.

#### (b) Dynamic resolution (Qwen2-VL, p.19)

![p.19: Dynamic resolution (Qwen2-VL). 아래: 네 개의 입력(Picture 1 높이 8204 x 너비 1092 웹페이지, Picture 2 28 x 224, Picture 3 700 x 1260 풍경, Video 1 336 x 644 / 16s) -> Vision Encoder (Native Resolution Input) -> 각각 11427 / 8 / 1125 / 2208 tokens -> QwenLM Decoder](figures_hi/10_p19.png)

**블록별 해설 (슬라이드 이미지):**
1. **입력 4종 (맨 아래):** Picture 1 = 높이 8204, 너비 1092의 세로로 긴 웹페이지; Picture 2 = 높이 28, 너비 224의 아주 작은 이미지; Picture 3 = 높이 700, 너비 1260 풍경; Video 1 = 높이 336, 너비 644, 길이 16s.
2. **Vision Encoder, "Native Resolution Input" (회색 박스):** 이미지를 resize하지 않고 **원래 크기대로** 패치로 자른다.
3. **토큰 개수 표시 (색 괄호):** Picture 1 -> **11427 tokens**, Picture 2 -> **8 tokens**, Picture 3 -> **1125 tokens**, Video 1 -> **2208 tokens**. 크기에 비례해 가변.
4. **QwenLM Decoder:** 이 모든 토큰을 이어붙여(그림 위쪽의 이미지/비디오 토큰과 글 토큰이 섞인 시퀀스) 한 LLM이 처리한다.

- 이미지를 **원래 크기대로** 패치화. 토큰 수가 이미지 크기에 따라 **가변** (교수 예: 8천 x 1천 큰 이미지 -> 약 1만 1천 토큰대, 28x224 -> 8토큰, 중간 크기 -> 약 1천 토큰).
- 구현 상세(어떻게)는 교수가 "다 설명하지 않는다, 접근이 있다는 정도만" (46:25). 비교표(p.20)에서 "MLP + 2x2 merge"로만 제시.
- 2x2 merge 산수 **(일)**: 인접한 2x2=4 패치 feature를 합쳐 토큰 1개로 -> 224x224: 256 패치 -> 64 토큰. 28x224: 2x16=32 패치 -> 8 토큰 (위 교수 예와 일치).

**토큰 수 검산 (일; 필자가 계산):** 14px 패치 + 2x2 merge 규칙을 적용하면 슬라이드 숫자가 재현된다. Picture 2: 28 x 224 -> 2 x 16 = 32 패치 -> 8토큰. Picture 3: 700 x 1260 -> 50 x 90 = 4500 패치 -> /4 = 1125토큰. Picture 1: 8204 x 1092 -> 586 x 78 = 45,708 패치 -> /4 = 11,427토큰. 세 값이 슬라이드의 8 / 1125 / 11427과 정확히 일치한다 (Video 1의 2208은 시간 축 처리 규칙을 몰라 검산하지 않음).

### 2.7 커넥터 비교표 (p.20, 46:57-47:59) -- 슬라이드 그대로

![p.20: Comparison 표](figures_hi/10_p20.png)

| Model | Connector | 이미지당 visual tokens | LLM |
|---|---|---|---|
| Flamingo | Perceiver Resampler + gated xattn | **64** | Frozen |
| BLIP-2 | Q-Former | **32** | Frozen |
| LLaVA-1.5 | MLP projector | **576** (336 px) | Fine-tuned |
| Qwen2-VL | MLP + 2x2 merge | **Dynamic** | Fine-tuned |

교수 정리 (46:57): "Flamingo와 BLIP은 고정된 개수의 쿼리(64, 32), LLaVA는 멀티 해상도로 쪼개서, Qwen은 토큰 수가 고무줄(왔다갔다)".
(주의: LLaVA의 "멀티 해상도"와 표의 576 사이의 불일치는 2.6절 참조.)

### 2.8 커넥터 유형별 토큰 수 / 파라미터 감각 (일 보충 정리)

| 유형 | 동작 | 입력 M 토큰 -> 출력 | 토큰 압축? | 특징 |
|---|---|---|---|---|
| Linear / MLP projector | 토큰별 독립 변환 | M -> **M** (576 -> 576) | 없음 | 가장 단순, 정보 보존, 토큰 수는 encoder에 종속 |
| MLP + 2x2 merge | 인접 4토큰 묶고 변환 | M -> M/4 (576 -> 144) | 4배 | 공간 구조 유지하며 압축 |
| Perceiver Resampler | learned query가 cross-attn | M -> **64** | M 무관 고정 | 가변 입력 처리, 비디오 확장 용이 |
| Q-Former | learned query + 2-stage 사전학습 | M -> **32** | M 무관 고정 | 가장 강한 압축, 사전학습 필요 |

- **왜 learned-query 방식이 압축에 유리한가:** 출력 토큰 수가 query 수로 결정되므로 입력 해상도와 **분리**된다. 대신 query가 못 고른 세부 정보는 영구 손실 (OCR, 세밀 grounding에 약함; 일). MLP는 반대로 정보는 보존하나 토큰 수가 해상도에 비례.
- 576토큰 이미지 한 장 기준 압축률: Resampler 576/64 = 9배, Q-Former 576/32 = 18배, 2x2 merge 4배.
- 교수가 말한 "작은 connector(리니어 2개)는 먼저 학습해도 괜찮다"는 이유는 3.3절 참고.

#### 스스로 점검 (2장)
1. Q. VLM 공통 템플릿의 세 부품과 세 가지 설계 선택은? A. Vision encoder -> Connector -> LLM. 시각 토큰 몇 개 / 어디에 주입(input vs cross-attention) / 무엇을 freeze.
2. Q. 336x336, 패치 14의 토큰 수와 attention 비용 배율(224 대비)? A. 24x24=576, 576^2/256^2=5.06배.
3. Q. Perceiver Resampler의 출력 개수는 무엇이 정하나? A. learned query 개수(64). 입력 패치 수와 무관.
4. Q. Flamingo와 BLIP-2의 LLM 처리 차이는? A. 둘 다 frozen이지만 Flamingo는 블록 사이에 gated xattn 층을 삽입(엄밀히는 LLM 수정), BLIP-2는 LLM을 완전히 그대로 두고 soft prompt만 넣음.
5. Q. LLaVA는 GPT-4에게 무엇을 줘서 데이터를 만들었나? A. 이미지가 아니라 캡션 + bounding box 텍스트. 158K.
6. Q. 슬라이드 p.18과 p.20의 LLaVA-1.5 서술은 어떻게 어긋나나? A. p.18은 multi-resolution(타일+전체) 방식이라 하고, p.20은 576(336px 단일)으로 적음.
7. Q. 28x224 이미지가 Qwen2-VL에서 8토큰인 이유? A. 14px 패치로 2x16=32 패치, 2x2 merge로 32/4=8.

---

## 3. 학습 레시피

**한 줄 요약:** VLM은 한 번에 통째로 학습하지 않고 "작은 통역기부터 맞추고 -> 지시를 따르게 하고 -> 사람이 좋아하는 답으로 다듬는" 3단계로 학습한다.

### 3.1 3단계 파이프라인 (p.22, 47:59-49:08)
1. **Stage 1: alignment pre-training** -- image-caption pair로 **connector를 학습**. 교수: "alignment = 정렬. 이미지와 텍스트가 같은 공간에 살도록 맞추는 작업 (자동차 얼라인먼트 비유)". 이미지 인코더와 LLM은 감안(고정)하고 그 사이를 이어주는 connector만.
2. **Stage 2: instruction tuning (SFT)** -- VQA, conversation, OCR, chart, document 등. 교수: "LLM에서 흔히 supervised fine-tuning이라 하는 것". 각 태스크용 데이터셋 구축이 중요하다.
3. **Stage 3: preference learning** -- RLHF / DPO. (교수: RLHF = reinforcement learning from human feedback, DPO 풀이 질문에 학생 응답 없음 -> 넘어감.)

```
Stage 1 정렬        Stage 2 지시 튜닝          Stage 3 선호 학습
(caption 쌍)   ->   (VQA/대화/OCR/차트/문서) ->  (RLHF / DPO)
connector만 학습      connector + LLM 학습       주로 LLM 학습
```

**비유 (일):** Stage 1은 통역사에게 두 언어의 기본 단어를 맞추게 하는 단계, Stage 2는 실제 업무(질문에 답하기)를 연습시키는 단계, Stage 3은 고객이 좋아하는 답변 방식으로 다듬는 단계.

### 3.2 데이터 (p.23, 50:21-52:48)
- **Caption pairs: LAION, CC** (CC = Conceptual Captions, 교수는 "까먹었다"고 했다). 웹 크롤링. Stable Diffusion 학습에 쓰인 데이터. 
- **Interleaved documents: MMC4, OBELICS** -- 이미지-텍스트가 번갈아 나오는 문서. 문맥을 볼 수 있다 (교수 예: 경기 썸네일 이미지 + "이 경기는 언제 어디서 시작"이라는 본문).
- **OCR, chart, document** 데이터 -- 책 스캔, 차트 등 도메인 데이터.
- **Synthetic instructions from strong LLMs** -- 데이터셋의 정답을 이용해 "이 경기 어디서 시작하나요?" 같은 instruction을 **합성**한다. (교수는 "어떻게 만드는가 자세히는 설명 안 함".) 앞선 LLaVA의 GPT-4 데이터가 대표 예.

**어느 단계에 어느 데이터가 쓰이나 (일; 일반적 대응):** caption 쌍은 Stage 1(정렬), interleaved/OCR/chart/document/synthetic instruction은 Stage 2(지시 튜닝)에 주로 쓰인다.

### 3.3 단계별 무엇을 학습하나 (p.25, 55:52-57:41) -- 슬라이드 그대로

![p.25: What to train at each stage 표](figures_hi/10_p25.png)

| Stage | Vision encoder | Connector | LLM |
|---|---|---|---|
| 1. Alignment | Frozen | **Train** | Frozen |
| 2. Instruction tuning | Frozen or tuned | **Train** | **Train** |
| 3. Preference | Frozen | Frozen or train | **Train** |

교수 해설 (56:30-57:41):
- 비전 인코더는 대부분 frozen, instruction tuning 때 파인튜닝하는 모델이 몇 있다.
- 커넥터는 초반에 주로 학습, preference 단계에선 안 하는 경우도 있다.
- LLM은 초반 frozen, 이후 학습 (VLM 아닌 LLM 파인튜닝과 같은 원리).
- **왜 이 순서인가 (교수 논리, 56:30-57:41):** 비전 인코더와 LLM은 "엄청 큰" 사전학습 모델이고 connector는 "작은 것(리니어 2개)". "큰 애들이 기준 축을 잡아주고 있으니 작은 애를 먼저 학습해도 괜찮다. 그게 어느 정도 되고 나면 큰 애들을 학습한다. 커넥터를 안 맞춰놓고 전체를 풀어놓고 학습하면 **휘청휘청**(불안정)한다."
- 일 보충: connector가 랜덤 초기화된 상태에서 LLM까지 풀면 의미 없는 시각 토큰의 gradient가 사전학습된 LLM 지식을 망가뜨릴 수 있다.

**표 읽는 법 (일):** 한 행씩 읽어 "이 단계에서 무엇이 변하는가"만 본다. Stage 1은 파란 눈(frozen)과 뇌(frozen) 사이의 통역기만 움직인다. Stage 3은 통역기가 이미 맞춰졌으므로 LLM만 사람의 선호에 맞춰 조정한다. LLaVA의 2단계(2.5절)는 이 표의 Stage 1~2에 해당한다 (LLaVA의 Stage 1 = alignment, Stage 2 = instruction tuning).

**학습 파라미터 비율 감각 (일; 가상 수치):** LLM 7B, vision encoder 0.3B, MLP connector 약 0.02B라면 Stage 1에서 학습되는 비율은 0.02/(7+0.3+0.02) = 0.27%에 불과하다. 그래서 적은 계산으로도 빠르게 정렬된다.

### 3.4 환각(Hallucination)과 preference learning (p.24, 52:48-55:52)
- 환각: **VLM이 이미지에 없는 물체를 묘사**. 교수 예: "이 이미지에서 배가 무슨 색이니?" -> 배가 없는데 "흰색"이라 답함. 심리학의 **기억 조작**(공대 앞에서 핫도그 팔던 사람 봤냐고 유도하면 있었다고 기억) 비유. 교수 경험: "ChatGPT가 환각을 많이 하더라" (주관적 경험담).
- RLHF는 "사람이 좋아하는 답"을 만들어주지만 **오히려 과적합되어 엉뚱한 소리**를 하기도 한다 (교수 54:41).
- 해결 방법 3가지 (슬라이드 + 교수):
  1. **LLaVA-RLHF: factually augmented reward model** -- 환각이 **없는** 답을 사람이 더 많이 선택하도록 보상으로 준다. (슬라이드의 "factually augmented"는 reward model에 사실 정보를 보강하는 의미. 교수는 "환각 없는 것을 리워드로 계속 주면 줄어든다"고 설명.)
  2. **RLAIF-V: feedback from open-source models** -- 사람 피드백은 비싸니(교수: "옛날에 GPT가 A/B 중 뭐가 낫냐고 묻곤 했다") 다른 **오픈소스 모델에게 피드백**을 받는다.
  3. **DPO on (faithful, hallucinated) response pairs** -- 환각 없는 응답(chosen)과 환각 있는 응답(rejected) 쌍을 주어 환각 없는 쪽으로 생성하게 한다. (녹취 "BPO"는 DPO 오인식.)
- 교수: "많이 해결되었지만 여전히 풀어야 하는 문제."
- 평가 쪽 연결 (p.36): 환각 평가용 벤치마크는 "바다에 배가 무슨 색인가요?" 같이 **낚시 질문**이 들어 있다 (1:20:40; 슬라이드의 POPE).

**왜 환각이 생기나 (일):** LLM은 "그럴듯한 다음 단어"를 내는 모델이라, 이미지에서 근거를 못 찾아도 질문 형태("배가 무슨 색?")에 이끌려 그럴듯한 답을 만든다. 정렬이 약해 시각 정보가 흐려진 경우, 언어 prior가 시각 증거를 이긴다.

**DPO의 직관 (일):** 같은 질문에 대해 좋은 답 A(환각 없음)와 나쁜 답 B(환각 있음) 쌍을 준다. 모델이 A의 확률은 올리고 B의 확률은 내리도록 직접 학습한다. 별도의 reward model이나 강화학습 루프가 필요 없다는 점이 RLHF와 다르다.

#### 스스로 점검 (3장)
1. Q. 3단계 학습의 이름과 각 단계의 목적은? A. Alignment(connector를 caption 쌍으로 정렬), Instruction tuning/SFT(VQA·대화·OCR 등 지시 수행), Preference(RLHF/DPO로 선호 정렬, 환각 감소).
2. Q. p.25 표에서 Stage 1에서 학습되는 것은? A. Connector만. (encoder, LLM은 frozen)
3. Q. 왜 connector를 먼저 학습하나? A. 큰 사전학습 모델이 기준 축이므로 작은 connector부터 맞춘 뒤 풀어야 안정적. 안 그러면 "휘청휘청".
4. Q. 환각 완화 3가지는? A. LLaVA-RLHF(factually augmented reward), RLAIF-V(오픈소스 모델 피드백), DPO(faithful vs hallucinated 쌍).
5. Q. RLHF의 부작용은? A. 과적합되어 엉뚱한 답을 낼 수 있다(교수 54:41).

---

## 4. Video VLM

**한 줄 요약:** 비디오는 이미지가 여러 장이라 토큰이 폭발한다. 그래서 (1) 어떤 프레임을 쓸지 고르고, (2) 프레임당 토큰을 줄이고, (3) 시간 위치를 올바르게 알려 주고, (4) 아주 긴 영상은 기억/검색으로 처리한다.

### 4.1 왜 비디오가 어려운가 (p.27, 57:41-59:00)
슬라이드: **Tokens = tokens per frame x frames.** 예: **576 x 64 frames = 36,864 tokens.** Adjacent frames are redundant. Temporal order matters.

교수 (57:41-59:00): 비디오 생성에서도 말했듯 프레임이 많아 시간을 처리해야 하고 계산량이 엄청나다. 1초에도 최소 24-25프레임, 고품질은 120fps. 이미지용 VAE를 그대로 쓰면 시간 축 redundancy를 해결해 주지 못하고, 시간 순서도 특별히 다뤄야 한다 (생성 파트에서 한 말의 반복).

**토큰 예산 계산 (일 산수; 576 = 336px ViT-L/14):**

| 설정 | 프레임당 토큰 | 프레임 수 | 총 토큰 | self-attn 비용 (N^2) |
|---|---|---|---|---|
| 기본 | 576 | 8 | 4,608 | 2.1 x 10^7 |
| 기본 | 576 | 32 | 18,432 | 3.4 x 10^8 |
| **슬라이드 예** | 576 | 64 | **36,864** | 1.36 x 10^9 (8프레임 대비 64배) |
| 2x2 pooling | 144 | 64 | 9,216 | 8.5 x 10^7 (1/16) |
| Resampler 64/frame | 64 | 64 | 4,096 | 1.7 x 10^7 |
| LLaMA-VID | **2** | 64 | **128** | 1.6 x 10^4 |
| 1시간 @1fps, 576/frame | 576 | 3,600 | 2,073,600 | 사실상 불가능 |
| 1시간 @1fps, 2/frame | 2 | 3,600 | 7,200 | 가능 |

- 왜 "토큰 예산이 핵심 제약"인가: 총 토큰 N = (프레임당 토큰) x (프레임 수), attention 비용은 N^2. 프레임을 8배 늘리면 비용 64배. 요약 슬라이드(p.37)도 "Video: the token budget is the main constraint".
- 줄이는 축은 (프레임 **수**) x (프레임당 **토큰**) 두 가지이고 아래 4.2, 4.3이 각각에 대응한다 (이 분류는 정리 목적의 (일)).

**검산 (일):** 576 x 64 = 36,864 (슬라이드와 일치). 8프레임 대비 프레임 8배 -> 토큰 8배 -> attention 64배: 36,864^2 / 4,608^2 = 64. 2x2 pooling: 36,864 -> 9,216 (1/4), attention은 1/16.

**자주 하는 혼동:** "attention 비용 1.36 x 10^9"은 FLOPs가 아니라 토큰 쌍(N^2)의 개수로 센 상대적 비용 지표이다 (일). 절대 연산량이 아니라 **비교용 척도**로 읽는다.

### 4.2 프레임 샘플링 (p.28, 59:01-1:00:52)
교수: 모든 프레임을 넣으면 연산이 너무 크니 샘플링한다.
1. **Uniform sampling (8-32 프레임)**: "8프레임에 한 장, 30프레임에 한 장 식으로 고정". 가장 간단하고 대체로 잘 된다.
2. **Keyframe selection (similarity 또는 query 기반)**: 교수는 MPEG 압축 방식의 개념에 비유했다. 전사 원문은 "엠팩의 압축 방식의 **MB**라고 보시면"이며(59:36), MB가 정확히 무엇인지는 전사만으로 불확실하다. v1이 쓴 "I-frame 비슷한 개념"은 필자의 복원이므로 **(전사 'MB', I-frame으로 추정)** 으로 표기한다 (리뷰 L#3). 어느 쪽이든 취지는 "변화가 큰 기준 프레임만 뽑는다"이다.
   - 중복(redundant) 구간은 건너뛰고, 갑자기 많이 바뀌면 키프레임.
   - **유사도 기반:** 이웃이 매끄럽게 비슷하면 안 써도 되고 확 바뀌면 쓴다.
   - **질의 기반:** VLM은 instruction에 질문이 들어 있으니, 그 질문에 맞는 키프레임을 고르면 답을 잘 한다.
3. **Dynamic FPS (Qwen2.5-VL, p.28)**: 교수: Qwen은 FPS를 다양하게 바꿔가며 샘플링하여 학습한다. 이미지 해상도를 다양하게 학습하듯 비디오도 **여러 길이/프레임 수**로 넣어 모두 잘 되게 한다 (1:00:52).
- 교수 구분 (1:00:52): 위는 "RGB를 토큰으로 만들기 **전**에 프레임을 고르는 이야기", 다음(4.3)은 "토큰으로 만든 **후** 압축".

**작은 예 (일):** 60초 영상, 30fps = 1800프레임. Uniform으로 "30프레임에 한 장"이면 60장, 8장만 쓰려면 약 225프레임 간격(1800/8). 장면 전환이 3번뿐인 영상이면 키프레임 선택은 전환 지점 근처 4장만 써도 같은 정보를 담을 수 있다.

### 4.3 시공간 토큰 압축 (p.29, 1:00:52-1:03:00)

![p.29: Temporal token compression. 슬라이드에는 그림 없이 세 줄: Spatial pooling per frame / LLaMA-VID: 2 tokens per frame (context token + content token) / Merge similar tokens across space and time](figures_hi/10_p29.png)

1. **Spatial pooling per frame**: 프레임별로 가로세로를 줄이면 토큰이 준다 (2x2 pooling이면 1/4; 산수는 (일)).
2. **LLaMA-VID: 프레임당 2 토큰** = **context token + content token**. 교수: "컨텍스트와 컨텐트는 단어가 비슷하지만 다른 말" (녹취 "컨텍스 토큰 하나, 텐트 토큰 하나").
   - 각각이 무엇을 담는지는 교수가 설명하지 않음. **(일)** 원 논문에서 context token은 instruction과의 attention으로 만든 질의 맥락 요약, content token은 프레임 시각 내용 요약.
   - 효과: 576 x 64 = 36,864 -> 2 x 64 = 128 (288배 감소, 산수).
3. **Token merging (across space and time)**: 비슷한 토큰을 합친다. 교수 예: 바다 이미지에서 바다 영역 토큰이 100개면 100개 다 필요 없으니 한 토큰으로 합친다. **공간 축과 시간 축 모두에 적용.**
- 교수 보충 (1:02:58): 토큰 압축 계열은 비디오 VLM뿐 아니라 **모델 경량화**에서도 많이 쓰인다.
- 왜 합쳐도 되나: 인접 프레임/영역이 redundant(p.27)하므로 정보 손실이 작다.

**Token merging 작은 예 (일):** 한 프레임 576토큰 중 하늘 영역 100토큰이 거의 같은 벡터라면, 이를 평균 1개로 합쳐 576 -> 477. 인접 프레임의 같은 하늘도 시간 축으로 합치면 64프레임에 걸쳐 하늘 토큰은 1개로 줄어든다.

**압축 방법 비교:** Spatial pooling은 규칙이 고정되어 단순하지만 세부가 무뎌진다. LLaMA-VID는 극단적 압축(288배)이지만 프레임당 정보가 2토큰에 담기므로 세밀한 질문엔 약할 수 있다 (일). Token merging은 내용에 따라 적응적으로 줄인다.

### 4.4 시간 위치 인코딩 (p.30, 1:03:00-1:06:38)

![p.30: Temporal position encoding. 왼쪽: M-RoPE separate rotary IDs for t, h, w / Qwen2.5-VL temporal IDs aligned to absolute time -> second-level event localization / cf. 3D RoPE in video generation. 오른쪽: 여러 RoPE 변형의 3D 위치 ID 도식 (a) Vanilla RoPE/V2PE (b) MRoPE (c) VideoRoPE/HoPE (d) CircleRoPE (e) IL-RoPE/Omni-RoPE (f) MHRoPE/MRoPE-I](figures_hi/10_p30.png)

**블록별 해설 (슬라이드 이미지):** 오른쪽은 논문 그림(Figure 1: "Position design of different multimodal RoPE variants")으로, 시스템 프롬프트 / 비디오 / 텍스트 / 이미지 / 텍스트 / 생성 텍스트가 섞인 시퀀스의 위치 ID를 3축(T, H, W)에 점으로 그린 것이다. 주황 = 비전 토큰, 파랑 = 텍스트 토큰, 초록 = 생성 텍스트.
- (a) Vanilla RoPE: 모든 토큰에 0,1,2,... 한 줄 번호. 그림의 빨간 라벨 "Fast-growing Position IDs ... without 3D Structure" -- ID가 빠르게 커지고 3D 구조가 없다.
- (b) MRoPE: 이미지/비디오 구간에서 T/H/W를 따로 번호 매겨 3D 구조를 살림.
- (c)~(f): 변형들 (VideoRoPE/HoPE, CircleRoPE, IL-RoPE/Omni-RoPE, MHRoPE). 교수: "다 설명하려는 게 아니라 이런 식으로 읽으면 되게 다양한 방식이 있다" (1:05:30). 슬라이드 이미지의 빨간 메모(예: "Modalities Confusion in Generation!", "Squeezed Video Frames", "Not Compatible with Text-only RoPE", "Attention Sink Near (t,0,0)")는 각 변형의 단점을 지적한 것이다 (이미지 읽기; 세부 내용은 강의에서 다루지 않음).

**문제 (교수 설명):** 비디오 토큰을 (가로, 세로, 시간) 격자에서 **일렬로 펼쳐** 일반 RoPE로 번호(0,1,2,3,...)를 매기면, 같은 위치 픽셀의 **다음 프레임 값과의 거리가 높이 x 너비만큼 멀고**, 같은 프레임의 옆 픽셀은 거리 1이다. 실제 시공간 관계와 번호상 거리가 비대칭이어서 "이상하다".

**M-RoPE (Multimodal RoPE):**
- t, h, w에 **각각 별도의 rotary ID** 부여 (슬라이드 "separate rotary IDs for t, h, w"). 교수: 텍스트가 쭉 가다가, 이미지/비디오 구간에서는 **같은 시간 프레임이면 시간 ID를 통일**(납작하게)한다.
- (일) 구체 산수: 1D RoPE에서 프레임이 16 x 16 토큰이면 같은 위치의 다음 프레임은 +256 떨어진다. M-RoPE에서는 t ID +1, h/w ID 동일.

**작은 예 (일; 장난감):** 프레임당 2x2 = 4토큰, 2프레임. 1D RoPE: 프레임1 = 0,1,2,3 / 프레임2 = 4,5,6,7. 프레임1의 (0,0)=0과 프레임2의 같은 위치=4. 거리 4(= H x W), 반면 같은 프레임 옆 토큰은 거리 1. M-RoPE: 프레임1 토큰의 (t,h,w) = (0,0,0),(0,0,1),(0,1,0),(0,1,1), 프레임2 = (1,0,0),(1,0,1),(1,1,0),(1,1,1). 같은 위치 다음 프레임은 t만 1 다르다 -> 공간/시간 거리가 구조에 맞게 표현된다.

**Qwen2.5-VL: temporal ID를 절대 시간에 정렬:**
- 교수: "3초에 있는 프레임이면 positional encoding에도 3에 해당하는 값이 들어가야 한다".
- 목적: 비디오를 주고 "언제 넘어지나요?" -> "7초에 넘어집니다" 같은 **second-level event localization** (교수 예 + 슬라이드 "-> second-level event localization").
- 왜 필요한가 (일): dynamic FPS로 샘플링하면 "k번째 프레임"의 실제 시각이 일정하지 않다. ID를 프레임 인덱스가 아닌 **실제 시간**에 맞추면 FPS가 달라도 "초"로 해석된다.
- **작은 예 (일):** 2fps로 뽑으면 프레임 k의 시각 = 0.5 k초, 1fps면 k초. 프레임 인덱스를 t로 쓰면 인덱스 6이 3초인지 6초인지 모른다. 절대 시간(초)을 t ID로 쓰면 "t=3"이 항상 3초.

**3D RoPE와의 연결 (1:06:38):** 교수: "예전 비디오 생성에서 RoPE를 3D로 쓴다고 했고, 저번 시간 오디오-비디오에서도 RoPE를 어떻게 쓰느냐가 문제였다. 다 연결된다. 같은 기술이 여러 군데 쓰이는 중요한 기술". 슬라이드: "cf. 3D RoPE in video generation (Week 3)".
- **슬라이드 주차 표기 주의 (리뷰 L):** 슬라이드 p.30은 "(Week 3)", p.34는 "cf. Flow Matching (Week 2)"라고 적었지만, 이 교재가 가진 실제 파일 구성에서는 flow matching 덱이 Week3 폴더에 있어 주차 표기가 맞지 않는다. 슬라이드 자체의 부정확이므로 "비디오 생성에서 3D RoPE를 다뤘다 / flow matching을 앞서 다뤘다"는 뜻으로만 읽고, 주차 번호는 믿지 않는다. 이 교재에서는 해당 내용을 02장(flow matching)과 03장(video models)에서 각각 찾을 것.

### 4.5 긴 비디오 이해 (p.31, 1:07:11-1:10:53)

![p.31: Long video understanding. 슬라이드 텍스트: Hour-long video exceeds any context window / Memory banks and streaming encoders / Retrieve relevant clips, then answer / Open problems: temporal reasoning, causality, event counting](figures_hi/10_p31.png)

- 문제: 긴 비디오/큰 이미지는 토큰이 1만을 넘어 **100만 개**까지 갈 수 있다. 슬라이드: "Hour-long video exceeds any context window". 교수는 LLM이 세션 초반의 "내 이름은 어영정"을 뒤에서 잊고 되묻는 상황에 비유.
- 접근 (슬라이드 3줄 + 교수 설명):
  1. **Memory banks and streaming encoders**: 비디오를 통째로 넣지 않고 인코더가 **슬라이딩 윈도우처럼 스트리밍**으로 시간순 입력, 중요한 것(키프레임 선별 등)만 메모리에 저장하고 필요할 때 **query**해서 쓴다.
  2. **Retrieve relevant clips, then answer**: 영상을 **클립으로 미리 분할**(예: 강의실 클립, 숙소 클립)해 두고 "지금 학생이 몇 명이에요?" 같은 질문이 오면 해당 클립만 검색해 투입. 교수: "RAG와 똑같은 방식".
- **Open problems (슬라이드 + 교수 1:09:43-1:11:15):** 많은 논문이 잘한다고 주장하지만 아직 못하는 것이 많다. 연구 주제로 추천.
  - **temporal reasoning:** 요리 영상에서 "계란을 깬 다음에 뭘 하나요?" (순서)
  - **causality:** "이 사람은 왜 넘어져 있나요?" -> 앞부분을 찾아 "누가 밀었다"
  - **event counting:** "사람이 몇 명 지나갔나요?", "샌드백을 몇 번 때렸나요?" -> 여전히 잘 못함
- (일) CLIP의 counting 한계(1.9절)와 같은 뿌리: 전역 요약 표현은 사건 단위 개수를 잃는다.

**검색 방식의 작은 예 (일):** 1시간 영상을 1분 클립 60개로 나누고 각 클립을 짧은 요약/임베딩으로 저장한다. 질문 "10분 전후에 칠판에 뭐가 적혔나?"가 오면 질문 임베딩과 가장 가까운 클립 2~3개만 VLM에 넣는다. 576 x 8 x 3 = 13,824 토큰 정도로 줄어 36만+ 토큰 대신 처리 가능하다 (일; 클립당 8프레임 가정).

#### 스스로 점검 (4장)
1. Q. 576 x 64 프레임의 총 토큰은? A. 36,864.
2. Q. 프레임을 8프레임에서 64프레임으로 8배 늘리면 attention 비용은? A. 64배.
3. Q. 비디오 토큰을 줄이는 두 축은? A. 프레임 수(샘플링: uniform/keyframe/dynamic FPS)와 프레임당 토큰(pooling, LLaMA-VID, merging, resampler).
4. Q. LLaMA-VID의 프레임당 토큰과 구성은? A. 2토큰 = context token + content token (576x64 -> 2x64 = 128).
5. Q. 일렬 RoPE의 문제와 M-RoPE의 해결은? A. 같은 위치의 다음 프레임이 H x W만큼 멀리 번호 매겨지는 비대칭. M-RoPE는 t/h/w에 별도 ID.
6. Q. Qwen2.5-VL이 temporal ID를 절대 시간에 맞추는 이유는? A. FPS가 달라도 초 단위로 해석되게 해 second-level event localization을 가능하게 함.
7. Q. 긴 비디오의 열린 문제 세 가지는? A. temporal reasoning, causality, event counting.
8. Q. keyframe 비유에 대한 전사 표기는? A. 전사 "MB"; I-frame은 필자 추정.

---

## 5. Unified Understanding & Generation (p.32-35, 1:11:23-1:20:23)

**한 줄 요약:** VLM은 이미지를 "읽기만" 한다. 이 장의 모델들은 같은 모델이 이미지를 "그리기"도 하도록 확장한다.

### 5.0 동기 (1:11:23)
교수: VLM은 정보를 뽑는/이해하는 모델 (LLM과 유사). "VLM에서 비전은 **입력으로만** 쓰이는데 출력으로도 쓰면 어떨까?" -> 생성 방향 -> "더 가면 Cosmos까지 가는" 계열. 오늘은 초기 버전만. 예시(슬라이드 p.33 그림): 바나나+빵 재료 이미지와 "이걸로 뭘 구울 수 있나?" 입력 -> 텍스트 응답과 **이미지 토큰**(디코딩하면 banana bread 이미지) 출력.

### 5.1 Chameleon: early fusion (p.33, 1:12:54-1:15:39)

![p.33: Chameleon early fusion. 왼쪽 (a) Mixed-Modal Pre-Training: 텍스트 프롬프트 "What can I bake with this?"(초록) + 이미지 프롬프트(바나나/빵 재료 사진) -> Image Tokenizer -> 파란 이미지 토큰(Start Image ... End Image) -> Mixed-Modal Auto-Regressive LM. 오른쪽 (b) Mixed-Modal Generation: LM이 텍스트 "Here is a recipe for banana bread."와 이미지 토큰을 내고 -> Image De-Tokenizer -> 빵 사진](figures_hi/10_p33.png)

**블록별 해설 (슬라이드 이미지):**
1. **Text prompt (초록 칸):** 글을 일반 토큰으로 바꾼 것.
2. **Image Tokenizer (회색 박스, 슬라이드 텍스트 "Image -> VQ tokens"):** 이미지를 **이산 코드(VQ 토큰)** 로 바꾼다. 앞뒤에 `Start Image` / `End Image` 특수 토큰.
3. **Mixed-Modal Auto-Regressive LM (큰 회색 박스):** **하나의** 자기회귀 transformer가 글 토큰과 이미지 토큰이 섞인 한 줄을 처리한다. 슬라이드: "One autoregressive transformer over mixed text and image tokens."
4. **(a) 학습:** 이 한 줄에서 다음 토큰을 예측(next-token prediction). 입력 모달리티를 가리지 않는다.
5. **(b) 생성:** 출력 토큰 열 중 글 토큰은 텍스트로, 이미지 토큰은 **Image De-Tokenizer**로 이미지로 복원.
shape 정보는 그림에 **표시되지 않음**.

**데이터 흐름 (번호순):** (1) 글과 이미지를 각각 토큰으로 -> (2) 한 줄로 이어 붙임 -> (3) transformer가 다음 토큰 예측 -> (4) 출력 토큰 중 이미지 구간을 de-tokenizer로 이미지화.

- **Image -> VQ tokens** (vector quantization tokenizer로 이미지를 이산 토큰으로). 교수: VQ 설명은 "2교시는 걸린다, 각자 찾아보라".
- **One autoregressive transformer over mixed text and image tokens.**
- 학습: pre-training은 평소의 **next-token prediction**, 이후 "이 입력이면 이런 출력"식 fine-tuning.
- **Early fusion** (교수): 텍스트와 이미지를 **LLM에 들어가기 전부터** 섞는다 (2장의 connector 방식은 별도 인코더가 만든 feature를 붙이는 것과 대비; 대비 서술은 (일)).
- **Cost:** **VQ loses detail** (이미지 손실 불가피). **Training instability at scale** (교수: "모델과 데이터를 키우면 학습이 잘 안 된다. AR 계열이라 그런지 잘 모르겠다", 논문이 학습 안정화 레시피를 여럿 제시).

**VQ가 무엇인가 (일):** 이미지 조각을 "코드북"(예: 8192개의 대표 벡터 사전)에서 가장 가까운 것의 번호로 바꾼다. 마치 이미지를 단어 사전의 단어로 번역하는 것이다. 그래서 글과 같은 방식(이산 토큰)으로 다룰 수 있지만, 코드북에 없는 미세한 디테일은 반올림되어 사라진다.

### 5.2 Transfusion (p.34, 1:15:39-1:17:58)

![p.34: Transfusion. 아래 구조도: 입력 "A cute cat . <BOI> [노이즈 낀 이미지 패치 4개] <EOI> What color is its nose" -> 하나의 Transformer -> 출력 "cute cat . <BOI> [점선 빈 칸] [복원된 패치 4개, 빨간 박스] What color is its nose ?"](figures_hi/10_p34.png)

**블록별 해설 (슬라이드 이미지):**
1. **하단 입력 줄:** 글 토큰 `A cute cat .` + 이미지 시작 `<BOI>` + **이미지 패치 4개(노이즈가 낀 연속 패치)** + 이미지 끝 `<EOI>` + 글 `What color is its nose`.
2. **Transformer (가운데 회색 박스):** 하나의 모델이 위 줄 전체를 처리.
3. **상단 출력 줄:** 글 위치에서는 **다음 글 토큰**(cute, cat, ., ... ?), 이미지 위치(빨간 테두리)에서는 **깨끗해진(디노이즈된) 패치**를 낸다. 점선 빈 칸은 `<BOI>` 다음 위치로 이미지 구간 직전 자리.
4. **손실 두 개:** 글 위치 = next-token prediction, 이미지 위치 = diffusion(노이즈 제거) 손실. 슬라이드: "One transformer, two losses".
5. **Attention:** 글은 causal, 이미지 내부는 bidirectional (슬라이드 오른쪽 위).

- **One transformer, two losses** (교수가 가장 특이한 점이라 강조):
  - **Text: next-token prediction**
  - **Image: diffusion on continuous latents** (VQ 없이 연속 latent). 교수: diffusion 대신 **flow matching loss**를 써도 된다 (슬라이드 "cf. Flow Matching (Week 2)"; 주차 표기는 4.4절의 주의 참고).
- **Attention 설계:**
  - 텍스트: **causal attention** (앞 토큰이 뒤 토큰을 못 보게 마스킹).
  - **이미지 내부: bidirectional attention** (패치끼리 앞뒤 모두 본다). 교수 예: 고양이 귀가 귀임을 아는 것은 같은 이미지의 다른 부분을 볼 수 있기 때문.
- 교수 질문: "LLM을 diffusion으로 학습하는 연구도 있는데 통째로 diffusion을 쓰면 되지 않나?" -> 여기서는 두 모달리티에 **서로 다른 손실**을 쓴 것이 특징이라고만 언급.
- (일) Chameleon의 VQ 손실 문제를 **연속 latent + diffusion**으로 피한다: 이산 토큰 vs 연속 latent가 두 접근의 핵심 차이.

**attention 마스크 작은 예 (일):** 시퀀스 [A, cute, cat, 패치1, 패치2, What]. 글 토큰 `cute`는 `A`까지만 본다(causal). 패치1과 패치2는 서로를 모두 본다(bidirectional). `What`은 앞의 글과 두 패치를 모두 본다(과거는 볼 수 있음). 이미지 패치는 글 앞부분(A cute cat)을 볼 수 있으므로 글 조건이 이미지 생성에 반영된다 (일; 일반적 구현의 설명).

### 5.3 Janus와 BAGEL (p.35, 1:17:58-1:20:23)

![p.35: Janus and BAGEL. 왼쪽 Janus: 위 Understanding(Text De-Tokenizer, 언어 응답 X_a)과 Image Generation(Image Decoder, 생성 이미지) -> 가운데 Auto-Regressive Transformer -> 아래 Und. Encoder / Text Tokenizer / Gen. Encoder. 오른쪽 BAGEL: Und. Expert(초록)와 Gen. Expert(보라)가 Multi-modal Self Attention으로 연결, Next Token Prediction vs Velocity Prediction](figures_hi/10_p35.png)

**Janus 블록별 해설 (슬라이드 이미지, 왼쪽):**
1. **Und. Encoder (파랑, 아래 왼쪽):** 이해용 이미지 입력 $X_v$를 처리하는 인코더 (슬라이드 텍스트: SigLIP).
2. **Gen. Encoder (노랑, 아래 오른쪽):** 생성용 이미지를 토큰화하는 인코더 (슬라이드 텍스트: VQ tokenizer).
3. **Text Tokenizer:** 글 지시 $X_q$를 토큰으로 (그림에 이해/생성 양쪽에 있음).
4. **Auto-Regressive Transformer (가운데 회색 큰 박스):** **하나로 공유**. 이해 경로와 생성 경로 모두 이 transformer를 통과.
5. **출력:** 이해 경로는 Text De-Tokenizer -> 언어 응답, 생성 경로는 Image Decoder -> 생성 이미지.

**BAGEL 블록별 해설 (오른쪽):**
1. **입력 토크나이저 3종 (아래):** Text Tokenizer, Und Encoder(이해용 이미지), Gen Encoder(생성용 이미지/비디오).
2. **Und. Expert (초록)와 Gen. Expert (보라):** 각각 QKV 투영과 FFN을 따로 가진 두 transformer 묶음. 그림: 이해 expert는 Next Token Prediction(언어 응답), 생성 expert는 **Velocity Prediction**(flow matching류 생성 목표; 이미지/멀티이미지/비디오 클립 출력).
3. **Multi-modal Self Attention (가운데 띠):** 두 expert의 토큰이 **하나의 self-attention으로 함께** 상호작용. 슬라이드 문구: "Mixture-of-Transformers: understanding and generation experts".

**Janus:**
- **Understanding encoder (SigLIP) != generation tokenizer (VQ)** -- **decoupled encoders, one shared transformer.**
- 교수: 이해 쪽은 **SigLIP 이미지 인코더**, 생성 쪽(이미지 디코더로 들어갈 토큰을 만드는 쪽)은 **vector quantization tokenizer**. 인코더는 둘이 다르지만 transformer는 하나로 통째 사용. (녹취 "qva 계열 테이블 시즌 이후" 부분은 오인식이라 의미 불확실.)
- 왜 분리하나 (일, 강의 근거 아님): 이해에는 의미 정보(SigLIP)가, 생성에는 세부 복원 정보(VQ)가 필요해 요구가 상충.

**BAGEL:**
- **Mixture-of-Transformers: understanding expert + generation expert.** 교수: 이해용과 생성용 transformer를 나누고(그림 좌/우), 둘을 **self-attention 층으로 통째로 엮는다**.
- **Interleaved web and video data**로 학습 -> **emergent editing and world navigation**. 교수: "world navigation이 무엇인지 읽어보려 했는데 시간이 부족했다. 각자 읽어보라" -> 강의에서 정의되지 않았으니 "emergent로 나타난 능력" 수준으로만.
- 연결 (1:21:53): 이처럼 한 transformer에 여러 모달리티를 넣는 계열은 이후 **Cosmos 3**, **MovieDream** 류(녹취 "코스모스 3나 무니 드림", 후자 이름은 오인식 가능)에서도 같은 구조가 나온다.

**네 모델을 한 문장으로 (일):** Chameleon = 전부 이산 토큰으로 통일, Transfusion = 한 모델에 두 손실(글 next-token + 이미지 diffusion), Janus = 눈을 둘로 나누고 뇌는 하나, BAGEL = 뇌를 두 전문가로 나누되 attention으로 연결.

### 5.4 통합 모델 비교표 (슬라이드 p.33-35 기준)

| 모델 | 이미지 표현 | 생성/학습 손실 | Attention | 핵심 포인트 | 한계 |
|---|---|---|---|---|---|
| Chameleon | VQ 이산 토큰 | next-token (전 모달리티) | AR transformer 하나 | early fusion | VQ 디테일 손실, 대규모 학습 불안정 |
| Transfusion | 연속 latent | 텍스트 next-token + 이미지 diffusion (flow matching 가능) | text causal, **image 내부 bidirectional** | 한 transformer 두 손실 | (슬라이드에 없음) |
| Janus | 이해: SigLIP feature / 생성: VQ 토큰 | - | shared transformer | 인코더 분리 | - |
| BAGEL | - | (슬라이드 이미지: 이해 = next token, 생성 = velocity prediction) | **MoT**: 두 expert + 공유 self-attention | interleaved web+video, emergent editing/world navigation | - |

- "-"는 슬라이드/강의에 근거가 없는 칸.

#### 스스로 점검 (5장)
1. Q. Chameleon의 early fusion이란? A. 글과 이미지를 LLM에 들어가기 전부터 토큰으로 섞어 하나의 AR transformer로 처리.
2. Q. Chameleon의 두 비용은? A. VQ의 디테일 손실, 대규모 학습 불안정.
3. Q. Transfusion의 "한 transformer 두 손실"은? A. 글 = next-token prediction, 이미지 = 연속 latent 위의 diffusion(flow matching 가능).
4. Q. Transfusion의 attention 규칙은? A. 글 causal, 이미지 내부 bidirectional.
5. Q. Janus에서 분리된 것과 공유된 것은? A. 분리: 이해 인코더(SigLIP) / 생성 토크나이저(VQ). 공유: transformer.
6. Q. BAGEL의 MoT란? A. 이해 expert와 생성 expert를 두고 multi-modal self-attention으로 엮는 구조.

---

## 6. 평가와 한계 (p.36, 1:20:23-1:21:53)

- 슬라이드 벤치마크: **MMMU** (college-level multimodal reasoning), **Video-MME** (video understanding), **POPE** (object hallucination probing).
- 교수는 벤치마크 이름은 거의 말하지 않고 "VLM 평가 벤치마크는 여기서 시작하라"고 안내. 강조한 것은 **환각 벤치마크**: "바다에 배가 무슨 색인가요?" 같은 **낚시 질문**이 들어 있어 환각 정도를 볼 수 있다 (1:20:40).
- **Caveats (슬라이드):**
  - **Benchmark contamination**: 벤치마크 문제가 학습 데이터에 섞임 (일: 웹 크롤링 데이터로의 정답 유출)
  - **LLM-as-judge bias**: 0.1절의 교수 경고와 같은 맥락, judge 프롬프트/척도에 따라 점수가 달라진다. 0.1.3절의 p.7 예(Conventional Metrics vs VLM-as-a-Judge)도 참고.
  - **Text-only shortcuts**: 이미지 없이 텍스트만으로 풀리는 문제 (일: 이미지 능력이 아니라 언어 prior를 재게 됨)
- 교수 마무리 (1:20:40-1:21:53): CLIP/SigLIP으로 이미지와 텍스트를 **한 공간**에 넣었고 -> 이미지를 보고 instruction에 답하는 모델은 꼭 한 공간일 필요가 없어 **LLM처럼 설계**하는 접근 -> 비디오로 가면 계산량과 프레임 간 토큰이 문제 -> 생성 쪽으로는 **한 transformer에 여러 모달리티**.

**text-only shortcut 작은 예 (일):** "그림 속 사람이 우산을 들고 있다. 날씨는?" 같은 문제는 이미지를 안 봐도 "비"로 풀린다. 이런 문항이 많으면 높은 점수가 시각 능력을 뜻하지 않는다.

### 6.1 요약 슬라이드 (p.37)
1. CLIP / SigLIP: shared image-text embedding space
2. Connector + LLM: vision as tokens
3. Video: the token budget is the main constraint
4. Unified models: one transformer for understanding and generation

다음 주 (p.38): **Vision-Language-Action Models = VLM + action head.** 교수 (1:21:53): VLM에 액션 헤드를 단 것.

#### 스스로 점검 (6장)
1. Q. 슬라이드의 평가 caveat 세 가지는? A. Benchmark contamination, LLM-as-judge bias, Text-only shortcuts.
2. Q. POPE가 재는 것은? A. 객체 환각(낚시 질문으로 probing).

---

## 7. 종합 비교

### 7.1 이미지-LLM 연결 방식 (슬라이드 p.20 + 교수 발언)

| 모델 | 주입 위치 | 토큰 수 | vision enc | LLM | 비고 |
|---|---|---|---|---|---|
| Flamingo | LLM 블록 사이 gated cross-attn | 64 고정 | frozen (NFNet) | frozen (블록 삽입) | interleaved 입력, 비디오 가능 |
| BLIP-2 | 입력단 soft prompt | 32 고정 | frozen | **진짜 frozen** | Q-Former 2-stage (ITC/ITM/ITG) |
| LLaVA-1.5 | 입력단 (MLP 후 이어붙임) | 576 (336px, p.20); 타일링 시 더 많음 (p.18, 2.6절 불일치 참고) | frozen CLIP | fine-tune | GPT-4 158K 데이터, projector-only -> +LLM |
| Qwen2-VL | 입력단 | dynamic | native resolution 입력 | fine-tune | MLP + 2x2 merge |

(주입 위치 열의 "입력단"은 슬라이드 p.14의 선택지 "input or cross-attention"에 대한 일반 지식 정리. 교수가 모델별로 명시한 것은 Flamingo의 gated cross-attention.)

### 7.2 이미지를 어디에 넣을까 -- 두 계열 (일)
- **Cross-attention 주입 (Flamingo):** LLM 입력 길이는 늘지 않고 시각 정보는 별도 attention 경로. 대신 LLM 구조 수정 필요. (0.1.1절 왼쪽 그림)
- **입력 토큰 주입 (BLIP-2, LLaVA, Qwen):** 이미지를 텍스트 토큰처럼 시퀀스에 이어붙임. 구조 변경이 없으나 시퀀스가 길어져 해상도/비디오에서 비용 폭증. (0.1.1절 오른쪽 그림)

### 7.3 압축 방법 한눈에

| 방법 | 줄이는 대상 | 예 | 전 -> 후 |
|---|---|---|---|
| Frame sampling | 프레임 수 | uniform 8-32, keyframe, dynamic FPS | 수백 프레임 -> 8-32 |
| Spatial pooling | 프레임당 토큰 | 2x2 pooling | 576 -> 144 (일) |
| Resampler / Q-Former | 프레임당 토큰 | 64 / 32 queries | M -> 64 / 32 |
| LLaMA-VID | 프레임당 토큰 | 2 tokens | 576 -> 2 |
| Token merging | 유사 토큰 | 공간+시간 병합 | 영역 100토큰 -> 1 |
| Memory bank / retrieval | 문맥 길이 | 키프레임 저장, 클립 검색 | 100만 -> 필요한 클립만 |

---

## 8. 교수 강조점 요약

| # | 강조 | 시각 |
|---|---|---|
| 1 | VLM은 생성 모델 수업에서 조건 인코더 / 데이터 엔진 / 평가자로 쓰임 | 03:27-08:12 |
| 2 | VLM judge 쓰는 논문은 **프롬프트와 척도**를 확인하라 | 06:54 |
| 3 | CLIP = 대칭 InfoNCE, positive는 대각, 행/열 softmax 평균 | 10:54-14:12 |
| 4 | zero-shot = "a photo of a {class}" + argmax cosine | 15:22-16:43 |
| 5 | SigLIP = softmax -> pairwise sigmoid, "1년 지나고부터는 전부 SigLIP" | 18:35-19:56 |
| 6 | CLIP/SigLIP 한계: 글로벌 벡터, counting/spatial/grounding, bag of words | 20:08-23:50 |
| 7 | Resampler: learned query cross-attn으로 입력 크기와 무관한 고정 개수 출력, "여기저기 계속 쓰이니 기억" | 30:50-32:58 |
| 8 | BLIP-2는 LLM을 진짜 frozen (Flamingo는 블록 삽입) | 38:12-39:00 |
| 9 | LLaVA: projector만 -> projector+LLM 2-stage, 표준으로 자리잡음 | 41:34 |
| 10 | **해상도 vs 토큰 비용 trade-off**를 고민하라 | 44:55 |
| 11 | 작은 connector 먼저, 큰 모델은 나중에. 안 그러면 "휘청휘청" | 56:30-57:41 |
| 12 | 환각과 RLHF 과적합, 환각 없는 답 보상 / DPO 쌍 | 52:48-55:52 |
| 13 | 비디오 샘플링 + 토큰 압축, M-RoPE(t,h,w 분리), Qwen2.5-VL 절대 시간 | 59:01-1:06:38 |
| 14 | 긴 비디오: memory bank / 스트리밍 / 클립 분할+RAG, 미해결: temporal reasoning, causality, event counting | 1:07:11-1:10:53 |
| 15 | Transfusion: 텍스트 next-token + 이미지 diffusion, 이미지 내부 bidirectional | 1:15:39-1:17:33 |
| 16 | 3D RoPE가 비디오 생성 -> 오디오-비디오 -> VLM까지 반복 등장 | 1:06:38 |

**일정 관련 발언 (전사):** 기말고사는 **15주차**에 본다고 교수가 말했다 (1:22:39, "16주차까지 끌지 않고"). 날짜 숫자("14일", "2월 17일")는 전사가 훼손되어 신뢰할 수 없다. 학생 발화에 **퀴즈 3**이 남아 있다는 말이 있다 (1:23:52, 1:23:54). 슬라이드 W9 p.2의 순서 "VLA, 퀴즈 3"으로 보아 **퀴즈 3은 VLA(다음 주) 이후**로 읽힌다 (W9 슬라이드 근거, 필자 해석). 출제 범위는 강의에서 언급이 없다.

---

## 9. 용어 정리

| 용어 | 뜻 |
|---|---|
| VLM | Vision-Language Model. 이미지/비디오 입력 -> 언어 출력 |
| CLIP | Contrastive Language-Image Pre-training. 이미지/텍스트 인코더 대조 학습 |
| InfoNCE | 배치 내 negative를 쓰는 contrastive 손실(softmax CE). 대칭형 = image->text, text->image 평균 |
| positive / negative pair | 대각(맞는 쌍) / 비대각(틀린 쌍) |
| temperature (tau, t) | softmax 뾰족함 조절. 작을수록 hard negative에 민감 (일) |
| zero-shot classification | 클래스 이름을 프롬프트로 만들어 cosine 최대 클래스 선택 |
| SigLIP | CLIP의 softmax를 pairwise sigmoid로 바꾼 모델 |
| bias b | SigLIP의 음수 초기화 항 (구현 규약 logit = t x.y + b), positive/negative 불균형 보정 (일) |
| Connector / projector | vision feature를 LLM 토큰 공간으로 매핑하는 모듈 |
| Perceiver Resampler | learned query가 cross-attend, 입력 길이 무관 고정(64) 출력 (Flamingo) |
| Q-Former | 32 learned query의 Querying Transformer (BLIP-2) |
| ITC / ITM / ITG | Image-Text Contrastive / Matching / Generation |
| soft prompt | 단어가 아닌 연속 벡터로 LLM에 주는 프롬프트 |
| gated cross-attention | Flamingo가 LLM 블록 사이에 넣은 cross-attn (gate 상세는 (일): 초기 0에서 시작) |
| visual instruction tuning | 이미지+질문+답 triplet으로 VLM SFT |
| Dynamic resolution | 이미지 크기에 따라 토큰 수가 변하는 방식 (Qwen2-VL) |
| Alignment pre-training | image-caption으로 connector만 학습 |
| SFT / RLHF / DPO | 지도 미세조정 / 사람 피드백 강화학습 / 선호 쌍 직접 최적화 |
| Hallucination | 이미지에 없는 내용을 지어내는 현상 |
| Interleaved data | 이미지와 텍스트가 번갈아 나오는 데이터 (MMC4, OBELICS) |
| Keyframe | 중요한/변화가 큰 프레임 |
| LLaMA-VID | 프레임당 2 토큰(context+content)으로 비디오 압축 |
| Token merging | 유사 토큰을 공간/시간에 걸쳐 병합 |
| M-RoPE | Multimodal RoPE, t/h/w에 별도 위치 ID |
| Memory bank | 긴 비디오에서 중요한 것을 저장해 두고 질의하는 구조 |
| Early fusion | 모달리티를 LLM 입력 전부터 섞는 설계 (Chameleon) |
| VQ tokenizer | 이미지를 이산 코드북 토큰으로 변환 (디테일 손실) |
| Transfusion | 한 transformer, 텍스트 next-token + 이미지 diffusion |
| Janus | 이해(SigLIP)와 생성(VQ) 인코더 분리, transformer 공유 |
| BAGEL | Mixture-of-Transformers (이해/생성 expert), interleaved web+video |
| MoT | 모달리티별 expert + 공유 self-attention |
| VLA | Vision-Language-Action (다음 주). VLM + action head |
| MMMU / Video-MME / POPE | 대학수준 멀티모달 추론 / 비디오 이해 / 객체 환각 벤치마크 |
| ROUGE / SPICE / METEOR | 응답과 정답의 글 겹침 기반 기존 평가지표 (p.7, 해석 어려움) |
| VLM-as-a-Judge | VLM이 기준에 따라 피드백과 점수를 내는 평가 방식 (p.7) |

---

## 이 덱의 요약과 시험 포인트 (강의/슬라이드에 근거한 항목만)
(출제 범위는 전사에 언급이 없다. 아래는 슬라이드와 교수 강조점 기준의 정리이며 출제 예측이 아니다.)

1. **CLIP 손실 손계산.** N x N 행렬, 대각 = positive, 행 softmax(image->text) + 열 softmax(text->image) 평균. 3x3 예에서 tau=0.1이면 L=0.0483, tau=1이면 행 방향만 0.8167.
2. **SigLIP vs CLIP.** softmax(배치 정규화) -> pairwise sigmoid(쌍별 독립, z=+1/-1). 구현 규약 logit = t x.y + b에서 t=10, b=-5이면 L=0.3802 (슬라이드 식의 b 부호는 반대로 읽을 것).
3. **CLIP/SigLIP 한계 4가지**와 결론 (글로벌 벡터, counting/spatial/grounding, bag of words -> LLM이 시각 토큰을 읽어야 함).
4. **토큰 산수:** 336/14 = 24 -> 576, 224/14 = 16 -> 256, 28x224 -> 32 패치 -> 2x2 merge -> 8토큰, attention은 N^2.
5. **커넥터 비교표 (p.20):** Flamingo(Resampler + gated xattn, 64, frozen) / BLIP-2(Q-Former, 32, frozen) / LLaVA-1.5(MLP, 576, fine-tuned) / Qwen2-VL(MLP + 2x2 merge, dynamic, fine-tuned). p.18과 p.20의 LLaVA-1.5 불일치를 알고 있을 것.
6. **Resampler/Q-Former 원리:** 고정 개수 learned query가 cross-attend -> 출력 개수 = query 수. Flamingo와 BLIP-2의 LLM 처리 차이.
7. **3단계 파이프라인과 freeze/train 표 (p.25)**, connector를 먼저 맞추는 이유. LLaVA 158K 데이터 구성.
8. **환각 대책 3종과 RLHF 과적합.**
9. **해상도-토큰 trade-off** (split+resize vs dynamic).
10. **비디오:** 576 x 64 = 36,864, 줄이는 두 축, LLaMA-VID 2토큰, M-RoPE, Qwen2.5-VL 절대 시간.
11. **긴 비디오 접근과 미해결 3가지.**
12. **통합 모델 4종 구분.**
13. **VLM의 역할 3가지**와 VLM-as-a-judge 주의점(프롬프트, 척도).
14. **평가 caveat 3가지.**
15. **일정:** 기말은 15주차(전사), 퀴즈 3은 VLA 이후로 읽힘(W9 슬라이드 p.2).
