# 10. Vision-Language Models (VLM)

> 출처: `Week11/멀티모달및비디오 09 vlm.pdf` (38p) + `week11_lecture_transcript.md` (2026-11-09, 87분).
> 표기 규칙: 태그 없음 = 강의/슬라이드 내용. **(일)** = 일반 지식(강의에 없음, 이해용 보충). 타임스탬프는 녹취 `참석자 1 mm:ss` 기준이며 CLOVA 오인식은 문맥으로 정정함 (정정표는 `_map_10_vlm.md`).
> 슬라이드는 키워드 위주로 매우 성글다. 설명은 대부분 교수 구두 발화에서 나왔다.

---

## 0. 이 챕터의 큰 그림

한 문장: **VLM = 이미지/비디오를 입력으로 받아 언어를 출력하는 모델.** (슬라이드 p.2 "Image / video -> language")

강의 목차 (p.3): 1) Contrastive representation (CLIP, SigLIP) 2) 비전을 LLM에 연결 (Flamingo, BLIP-2, LLaVA) 3) 학습 레시피 4) 비디오 VLM 5) 이해+생성 통합 6) 평가.

### 0.1 왜 "생성 모델" 수업에서 VLM을 배우는가 (p.4-7)
교수가 명시한 세 가지 용도 + 다음 주 예고 (00:16-08:12):

| 역할 | 슬라이드 | 내용 |
|---|---|---|
| Condition encoder | p.5 | 텍스트/이미지 feature를 생성기(비디오 생성)의 조건으로 제공. 앞선 수업에서 텍스트 토큰을 cross-attention으로 넣거나, self-attention에 텍스트/이미지/비디오/액션을 통째로 넣는 구조를 다뤘다 |
| Data engine | p.6 | 학습용 비디오-텍스트 쌍을 사람이 만들기 어렵다. 비디오를 VLM에 넣고 "설명해줘" -> re-captioning |
| Evaluator | p.7 | VLM-as-a-judge. 생성된 이미지/비디오를 VLM에 넣고 "뭐가 이상한가", "물리 법칙에 맞게 생성됐나" 질문 |
| (다음 주) | p.4 | VLM + action head = VLA |

**교수 강조 (VLM-as-a-judge 주의점, 06:54):** "프롬프트를 어떻게 쓰느냐 ... 저지의 프롬프트, 그리고 생성할 때의 프롬프트가 매우 중요 ... '논문이 VLM으로 평가했어요' 하면 얼마나 믿음직하게 평가했나 상세를 읽어보라". 점수 척도도 확인할 것: "1에서 5점인지 1에서 10점인지에 따라 점수가 달라진다".
- 왜 중요한가: judge의 질문 설계(예: "물리적으로 말이 되나?")에 따라 같은 영상도 판정이 뒤집힐 수 있어 평가 프로토콜 자체가 결과를 좌우하기 때문 (교수: "질문에 따라 잘 동작할 수도, 전혀 믿음직하지 않을 수도").

---

## 1. Contrastive Representation: CLIP

### 1.1 구조 (p.9, 08:42-14:12)
- Image encoder + Text encoder. N개의 (이미지, 텍스트) 쌍을 배치로 넣는다.
- 각각 인코딩 -> feature (정규화되어 cosine 유사도) -> **N x N 유사도 행렬**.
- **대각선 = positive pair** (정답 쌍), **비대각 = negative pair**. 교수 예: 1번 이미지(강아지)와 2번 텍스트(고양이)는 다른 내용이므로 유사도가 낮아야 한다 -- "설계의 원리".
- 학습 데이터: 웹에서 긁은 400M image-text pair (슬라이드 p.9).
- "Contrastive"의 뜻 (교수): 1번 이미지를 텍스트 1~N번과 **대조**하는 학습 -> contrastive learning. CLIP = Contrastive Language-Image Pre-training의 약자 (14:12 부근 발화: "이 클립이 그것의 줄임말").

### 1.2 대칭 InfoNCE 손실
슬라이드 수식 (p.9): 
$$L=\tfrac12\big(CE_{i\to t}+CE_{t\to i}\big)$$
풀어 쓰면, 유사도 $s_{ij}=\cos(x_i,y_j)$, 온도 계수 $t$ (logit scale; $\tau=1/t$):

$$L=-\frac{1}{2N}\sum_{i=1}^{N}\Big(\log\frac{e^{t\,x_i\cdot y_i}}{\sum_{j}e^{t\,x_i\cdot y_j}}+\log\frac{e^{t\,x_i\cdot y_i}}{\sum_{j}e^{t\,x_j\cdot y_i}}\Big)$$

- 첫 항: **행(row) 방향 softmax** = "이미지 i가 N개 텍스트 중 어느 것에 대응하나?" 의 cross-entropy (image->text).
- 둘째 항: **열(column) 방향 softmax** = "텍스트 i가 N개 이미지 중 어느 것에 대응하나?" (text->image).
- 교수 발화 (11:30-13:14): "행에 대해서 소프트맥스를 태워서 크로스 엔트로피 ... 반대로 세로 방향으로도 ... 두 로스를 평균 내서 쓴다. 이걸 symmetric InfoNCE라고 한다". 분자는 i가 같은 쌍(positive), 분모는 j=1..N 전체 합. "cross entropy with logits를 쓰면 softmax를 따로 쓸 필요가 없다" (11:05).
- InfoNCE 자체는 옛 논문이고, CLIP 논문 method에서 자세히 설명하지 않으니 궁금하면 InfoNCE 논문을 보라고 안내 (12:03-13:00).
- 결과: "예령만으로(내적만으로) 이미지와 텍스트의 유사도를 계산할 수 있는 텍스트/이미지 인코더가 나온다 = CLIP의 핵심 개념" (14:12).

### 1.3 [구체 예제] 3x3 유사도 행렬에서 InfoNCE 직접 계산
(예제 수치는 이해용으로 내가 만든 것 **(일)**. 계산 규칙은 슬라이드 수식 그대로.)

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
- I1 행: exp = [2.226, 1.350, 1.105], 합 4.681 -> p(정답) = 0.4755, loss 0.7431
- I2 행: exp = [1.221, 2.014, 1.492], 합 4.727 -> p = 0.4260, loss 0.8535
- I3 행: p = 0.4260, loss 0.8535 -> 평균 **0.8167**
- 온도를 0.1 -> 1로 올리면 손실이 0.039 -> 0.817로 20배 커진다: softmax가 평평(flat)해져 positive를 충분히 밀어주지 못한다.

**해석 (일):** tau가 작으면(t 큼) 분포가 뾰족해져 hard negative(예: 0.4짜리 오답)에 더 민감하게 gradient가 쏠린다. 반대로 너무 작으면 학습이 불안정하다. CLIP은 tau를 고정하지 않고 **학습 파라미터**로 둔다 (log-parameterized, 초기값 0.07; 일).

**왜 positive는 "정답"이고 batch의 나머지는 모두 negative인가:** 웹에서 긁은 쌍만 있고 negative 라벨은 따로 없다. 배치 안의 다른 샘플을 negative로 "공짜로" 쓰기 때문에 **배치가 클수록 negative가 많아 더 좋은 표현**이 된다 (일). 이것이 SigLIP이 풀려는 문제의 배경이기도 하다 (batch-wide 정규화 비용).

### 1.4 CLIP zero-shot 분류 (p.10, 15:22-16:43)
1. 클래스 이름을 프롬프트로: `"a photo of a {class}."` (교수: "어쩌고 자리에 클래스명을 다 집어넣는다")
2. 클래스가 1000개면 텍스트 인코더로 feature $t_1..t_{1000}$.
3. 분류할 이미지를 이미지 인코더로 feature $v$.
4. **argmax cos(image, prompt)** = 예측 클래스. 교수 예: "코사인 시밀러리티를 가장 크게 하는 인덱스가 3번 -> 3번 클래스가 정답".
- 왜 zero-shot이 되나: 학습 때 분류 라벨 없이 임의 문장과 이미지를 정렬했으므로, 새 클래스 이름도 문장 형태로 같은 공간에 임베딩할 수 있다 (일).
- 교수: CLIP은 이미지 편집 등 "사용처가 매우 많다" (17:19).

### 1.5 SigLIP (p.11, 17:19-19:56)
- 이름: Sigmoid Loss for Language-Image Pre-training. 교수: "모든 것에 의문을 제기하는 사람이 N개 클래스에 대해 softmax CE를 하는 게 최적이 아닐 수도 있다고 했다. CLIP에서 **C 부분(Contrastive)만 식으로 바꾼 것**" (녹취상 "시그모이드 로스를 사용해서 똑같은 짓을 한 것").
- 핵심 변화 (슬라이드): **Softmax -> pairwise sigmoid**.
$$L=-\frac1{|B|}\sum_{i=1}^{|B|}\sum_{j=1}^{|B|}\log\frac{1}{1+e^{z_{ij}(-t\,x_i\cdot y_j+b)}}$$
 여기서 $z_{ij}=+1$ (i=j, positive), $-1$ (i!=j, negative). $t$는 온도, $b$는 bias.
- 교수 설명: CLIP은 1번 이미지와 1..N번 텍스트 **N개를 한 번에 softmax**. SigLIP은 (1,1), (1,2), (1,3)... **쌍마다 독립적으로** 시그모이드 (각 쌍이 "맞는 쌍인가 아닌가"의 이진 분류).
- 결과 (교수): zero-shot classification 등 downstream에서 더 잘 되더라는 실험 검증. "처음에는 사람들이 별로 안 좋아하다가 **1년 지나고부터는 전부 SigLIP**". 슬라이드: **Default vision encoder in recent VLMs.**

### 1.6 [구체 예제] 같은 3x3 행렬에 SigLIP 손실 적용
(t, b는 **(일)** 내가 정한 값: t=10, b=-5. 원 논문은 b를 큰 음수로 초기화하는 것이 핵심 트릭.)

logit = 10 x s - 5:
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
2. negative가 positive보다 압도적으로 많다 (N^2-N vs N). 이 불균형을 학습 초기에 흡수하는 것이 **bias b를 음수로 둔 이유** (b=-5이면 아무 정보 없을 때 sigmoid(-5)≈0.007로 "대부분 negative"라는 prior를 깔아준다) **(일)**.
3. I2-T3(0.4)는 hard negative라서 손실 0.3133으로 가장 큰 기여를 한다. CLIP에서도 같은 위치가 T3 열 손실 0.1329로 가장 컸다 -> 둘 다 어려운 negative에 gradient를 몰아준다.

### 1.7 왜 sigmoid는 batch 전체 정규화가 필요 없나 (why)
- softmax의 분모 $\sum_j e^{t\,x_i\cdot y_j}$는 **배치 안의 모든 샘플**을 알아야 계산된다 -> 여러 GPU에 배치를 나눈 경우 모든 GPU의 텍스트/이미지 feature를 all-gather로 모아야 한다. 또 행/열 두 방향 모두 필요하다 (일).
- sigmoid 항 $\ell_{ij}$는 (i, j) **한 쌍만** 보면 계산된다. 합 연산만 있고 정규화 상수가 없으므로, 배치를 쪼개 장치별로 부분 합만 구해 더해도 같다 -> 메모리/통신 효율이 좋고 **배치 크기와 손실 정의가 분리**된다 (일; SigLIP 논문의 주장).
- 교수 발화는 "N개를 한 번에 softmax를 태웠던 것을 pairwise sigmoid로 바꿨다" 까지이다. 위 효율 논거는 강의에 없고 **(일)** 로 구분할 것. 시험에서는 "softmax(batch 정규화) -> pairwise sigmoid(쌍별 독립)"를 먼저 쓰고, 효율 이유는 보충으로.

### 1.8 CLIP vs SigLIP 비교표

| 항목 | CLIP | SigLIP |
|---|---|---|
| 손실 | 대칭 InfoNCE (softmax CE, 행+열) | pairwise sigmoid (이진 CE) |
| 정규화 | 배치 전체 (분모 합) | 없음 (쌍별 독립) |
| positive/negative | 대각 vs 같은 행/열 | z_ij = +1 / -1 로 모든 쌍 라벨링 |
| 추가 파라미터 | 온도 | 온도 t + bias b |
| 위치 | 초기 표준, LLaVA의 vision encoder | "최근 VLM의 default vision encoder", Janus 이해 쪽 인코더 |

### 1.9 CLIP/SigLIP의 한계 (p.12, 20:08-23:50) -- **시험 단골**
슬라이드 4줄 + 교수 설명:

1. **One global vector per image.** 이미지 전체를 벡터 하나로 요약. 교수: 강아지 외에 잔디밭도 있는데 하나의 벡터로 충분한가?
2. **Weak at counting, spatial relations, fine-grained grounding.**
   - counting: 강아지 1마리~N마리 이미지를 "a photo of one dog / two dogs..." 프롬프트로 분류하면 대각 유사도가 높게 나와야 하는데 그렇지 않다 (21:21-22:00).
   - spatial: "고양이가 강아지 왼쪽/오른쪽"을 못 맞춘다.
   - grounding: 택시 뒤에 매달린 사람 사진에서 "이 아저씨가 어디 있나요?"에 "택시 뒷부분에 매달려 있다"로 답하는 식의 능력이 약하다 (22:37).
3. **Text encoder behaves like a bag of words.** 단어 순서를 구분 못함. 교수 예: "I ride horses" vs "horses ride I" 처럼 같은 단어, 다른 의미 (녹취는 "im ID 홀스 ... 폴 스위스 아이디 i"로 오인식; 의미는 같은 단어 다른 순서의 문장).
4. **-> 언어 모델이 시각 토큰을 읽어야 한다.** (결론; 24:00 "CLIP/SigLIP 형태가 아니라 LLM 계열처럼 비주얼 입력을 처리해야겠다")

왜 이런 한계가 생기나 (일): 대조 학습의 목표는 "이 이미지 전체가 이 캡션과 맞는가"라는 **전역 매칭**뿐이라, 개수/위치/순서 정보가 없어도 손실을 낮출 수 있다 (shortcut). 웹 캡션이 짧고 개수/위치를 거의 서술하지 않는 것도 원인.

---

## 2. 비전을 LLM에 연결하기 (Connector)

### 2.1 공통 템플릿 (p.14, 24:00-27:22)
```
Vision encoder  ->  Connector  ->  LLM
```
교수 설명: LLM 뼈대는 그대로 두고, 단어(토큰)가 들어갈 자리에 이미지를 넣는다. 이미지를 사전학습된 vision encoder에 태워 feature를 얻되, 이 feature는 **LLM 공간과 맞지 않으므로** (vision encoder는 LLM과 무관하게 사전학습) **projection layer**(한 공간에서 다른 공간으로 보내는 층)를 거쳐 토큰으로 만든다. (슬라이드 그림: $X_v \to Z_v \to W \to H_v$, 언어 instruction $X_q \to H_q$, LLM이 응답 $X_a$ 생성.)

**3대 설계 선택 (p.14):**
1. How many visual tokens? (몇 개의 시각 토큰?) -- 교수: 옛날 분류 모델은 224 x 224로 고정했는데 여기도 그럴 것인가?
2. Where to inject: input 단 vs cross-attention? (이미지를 텍스트 토큰처럼 입력에 붙일지, LLM 내부에 다른 방식으로 넣을지)
3. What to freeze? (LLM을 얼릴지, vision encoder를 얼릴지)

### 2.2 시각 토큰 수 산수 (ViT patch) -- 숫자 감각 필수
ViT는 이미지를 $P\times P$ 패치로 나눠 각각을 토큰 하나로 만든다 **(일; ViT 구조)**. 토큰 수 = $(H/P)\cdot(W/P)$.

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

### 2.3 Flamingo (p.15, 28:01-33:50)
- DeepMind 모델. 입력은 **interleaved visual/text data** (이미지, 텍스트, 이미지, 텍스트 ... 번갈아). 예: [이미지 고양이] "This is a very cute cat." / [이미지] 출력 "a very serious cat."
- **Frozen vision encoder (NFNet)** -- 학습 안 함 (파란색=frozen, 분홍=학습).
- **Perceiver Resampler**: 가변 개수의 feature -> **항상 64 토큰**.
  - 교수 설명 (30:50-32:58): 이미지가 작든 크든 패치 토큰 개수가 달라지지만, **고정된 개수(64)의 learnable query**를 만들고, 인코더 출력 토큰을 key/value로 두어 **cross-attention**을 하면 출력 개수 = query 개수 = 64. "토큰이 더 많아져도 똑같은 연산을 거치면 똑같은 개수가 나온다."
  - query는 네트워크와 함께 학습된다. 어텐션 가중치로 "필요한 것을 골라 합쳐서 내보낸다" -- 샘플링과 비슷하므로 resampler라 부른다. 이 원리가 "계속 여기저기 쓰이니 기억해 두라" (교수).
  - 수식: $\text{Out}=\mathrm{softmax}(QK^\top/\sqrt d)V$ with $Q\in\mathbb R^{64\times d}$ (learned), $K,V\in\mathbb R^{M\times d}$ (M = 패치 수). 출력 $\in\mathbb R^{64\times d}$ **(일; 수식 표기)**.
- LLM 쪽: **gated cross-attention (GATED XATTN-DENSE)** 층을 LM 블록 사이에 삽입 (교수는 "중요하지만 오늘 흐름상 생략").
- **비디오도 같은 모듈:** 프레임을 그냥 넣으면 된다. "이미지 크기가 어떻든 64개로 고정되므로 비디오가 1초든 10초든 상관없이 64개" (33:50). 슬라이드: "Same module for images and video frames".
  - 주의 **(일)**: 프레임마다 64씩이면 프레임 수에 비례해 늘어난다. "고정"은 *프레임당* 고정이다.

### 2.4 BLIP-2 Q-Former (p.16, 34:31-38:12; 녹취 "블랙 2/큐포머")
- **Image encoder와 LLM을 둘 다 frozen**, 가운데 **Q-Former(Querying Transformer)** 만 학습. 교수: "Perceiver Resampler와 동작이 매우 비슷". **32개 learned queries -> 32개 출력.**
- **Stage 1: representation learning** (vision-and-language 표현 학습). 쿼리와 텍스트를 함께 입력. 손실 3개 (교수: "I-T는 image-text, C=contrastive, M=matching, G=generation"):
  - **ITC** Image-Text Contrastive: CLIP류 정렬
  - **ITM** Image-Text Matching: 쌍이 맞는지 이진 판정
  - **ITG** Image-grounded Text Generation: 이미지로부터 캡션 생성
- **Stage 2: generative learning**: Q-Former 출력(32 토큰)을 선형층으로 LLM 입력 차원에 맞춰 **soft prompt**로 LLM에 붙임. LLM은 그대로 두고 Q-Former만 다시 맞춤. 예시: 노을 사진 + "Write a romantic message that goes along this photo."
- **Flamingo와 대조 (교수, 38:12):** 둘 다 encoder와 LLM을 얼리지만 Flamingo는 LLM 블록 사이에 gated xattn 층을 **끼워 넣었으므로 엄밀히는 LLM을 조금 고친 것**이고, BLIP-2는 LLM을 진짜 그대로 두어 "LLM의 능력을 까먹지 않게 한다"는 장점. (교수: "BLIP-2는 많이 쓰였지만 지금은 조금 덜 쓰인다")

### 2.5 LLaVA (p.17, 39:11-41:34)
- **CLIP ViT-L/14 + projector + LLM(Vicuna)**. 교수: "이 시절엔 아직 SigLIP이 없었다". projector $W$가 이미지 feature $Z_v$를 언어 토큰 공간 $H_v$로 보낸다.
- **LLaVA-1.5: projector를 선형 1층 -> 2-layer MLP로** 바꿨더니 잘 되었다 (교수: "레이어 하나였는데 2개를 썼더니").
- **데이터 (이미지-질문-답변 triplet)**: GPT-4에게 **이미지를 보여주지 않고** caption + bounding box(자동차, 사람 등의 좌표 텍스트)만 주고 instruction 샘플을 만들게 했다. **158K** 샘플 (슬라이드; 녹취는 "128k"로 오인식).
  - 왜 이게 가능한가: 당시 GPT-4는 텍스트 전용이었으므로 이미지를 텍스트(캡션+박스)로 "번역해서" 보여준 것 (일).
- 이 데이터로 학습하는 것을 **visual instruction tuning**이라 부른다.
- **2-stage 학습:** Stage 1 = **projector만** 학습 (vision encoder, LLM frozen). Stage 2 = **projector + LLM** 같이 학습 (vision encoder는 여전히 frozen). 교수: "이 방식이 일종의 표준으로 자리잡았다."

### 2.6 해상도 처리: 두 접근 (p.18-19, 42:21-46:25)
문제: 이미지 크기가 제각각 (작은 것, 4K). 모두 224/336으로 resize하면 정보 손실, 크게 쓰면 토큰 폭증.

**(a) Multiple resolutions (LLaVA-1.5 계열, p.18)**
- 큰 이미지를 **타일로 split** -> 각 타일을 각각 encode (패치화).
- 그러면 전체 맥락이 없으므로 **전체 이미지를 타일과 같은 크기로 resize** 해서 또 encode.
- 모두 flatten 해서 LLM에 입력 (슬라이드 그림: 2x2 타일 4개 + 전체 1개).
- 장점: 크기가 다른 입력도 잘 맞춘다. 단점: 시각 토큰이 많아져 계산량 증가. **(일 산수)** 336px 타일 4+1개 = 5 x 576 = 2,880 토큰 (단일 336px 576 토큰의 5배).
- **교수 핵심 (44:55):** "여러 해상도에서 잘하는 능력을 토큰 비용을 많이 내면서 취할 것인가, 토큰이 아까우니 그 능력을 버리고 싸게 갈 것인가를 잘 고민해야 한다." -> trade-off 문제.

**(b) Dynamic resolution (Qwen2-VL, p.19)**
- 이미지를 **원래 크기대로** 패치화. 토큰 수가 이미지 크기에 따라 **가변** (교수 예: 8천 x 1천 큰 이미지 -> 약 1만 1천 토큰대, 28x224 -> 8토큰, 중간 크기 -> 약 1천 토큰). 슬라이드 그림에서 Picture 1: 11427 tokens, Picture 2: 8 tokens, Picture 3: 1125 tokens, Video 1: 2208 tokens.
- 구현 상세(어떻게)는 교수가 "다 설명하지 않는다, 접근이 있다는 정도만" (46:25). 비교표(p.20)에서 "MLP + 2x2 merge"로만 제시.
- 2x2 merge 산수 **(일)**: 인접한 2x2=4 패치 feature를 합쳐 토큰 1개로 -> 224x224: 256 패치 -> 64 토큰. 28x224: 2x16=32 패치 -> 8 토큰 (위 교수 예와 일치).

### 2.7 커넥터 비교표 (p.20, 46:57-47:59) -- **슬라이드 그대로, 암기 대상**

| Model | Connector | 이미지당 visual tokens | LLM |
|---|---|---|---|
| Flamingo | Perceiver Resampler + gated xattn | **64** | Frozen |
| BLIP-2 | Q-Former | **32** | Frozen |
| LLaVA-1.5 | MLP projector | **576** (336 px) | Fine-tuned |
| Qwen2-VL | MLP + 2x2 merge | **Dynamic** | Fine-tuned |

교수 정리 (46:57): "Flamingo와 BLIP은 고정된 개수의 쿼리(64, 32), LLaVA는 멀티 해상도로 쪼개서, Qwen은 토큰 수가 고무줄(왔다갔다)".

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

---

## 3. 학습 레시피

### 3.1 3단계 파이프라인 (p.22, 47:59-49:08)
1. **Stage 1: alignment pre-training** -- image-caption pair로 **connector를 학습**. 교수: "alignment = 정렬. 이미지와 텍스트가 같은 공간에 살도록 맞추는 작업 (자동차 얼라인먼트 비유)". 이미지 인코더와 LLM은 감안(고정)하고 그 사이를 이어주는 connector만.
2. **Stage 2: instruction tuning (SFT)** -- VQA, conversation, OCR, chart, document 등. 교수: "LLM에서 흔히 supervised fine-tuning이라 하는 것". 각 태스크용 데이터셋 구축이 중요하다.
3. **Stage 3: preference learning** -- RLHF / DPO. (교수: RLHF = reinforcement learning from human feedback, DPO 풀이 질문에 학생 응답 없음 -> 넘어감.)

### 3.2 데이터 (p.23, 50:21-52:48)
- **Caption pairs: LAION, CC** (CC = Conceptual Captions, 교수는 "까먹었다"고 했다). 웹 크롤링. Stable Diffusion 학습에 쓰인 데이터. 
- **Interleaved documents: MMC4, OBELICS** -- 이미지-텍스트가 번갈아 나오는 문서. 문맥을 볼 수 있다 (교수 예: 경기 썸네일 이미지 + "이 경기는 언제 어디서 시작"이라는 본문).
- **OCR, chart, document** 데이터 -- 책 스캔, 차트 등 도메인 데이터.
- **Synthetic instructions from strong LLMs** -- 데이터셋의 정답을 이용해 "이 경기 어디서 시작하나요?" 같은 instruction을 **합성**한다. (교수는 "어떻게 만드는가 자세히는 설명 안 함".) 앞선 LLaVA의 GPT-4 데이터가 대표 예.

### 3.3 단계별 무엇을 학습하나 (p.25, 55:52-57:41) -- **암기표**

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

### 3.4 환각(Hallucination)과 preference learning (p.24, 52:48-55:52)
- 환각: **VLM이 이미지에 없는 물체를 묘사**. 교수 예: "이 이미지에서 배가 무슨 색이니?" -> 배가 없는데 "흰색"이라 답함. 심리학의 **기억 조작**(공대 앞에서 핫도그 팔던 사람 봤냐고 유도하면 있었다고 기억) 비유. 교수 경험: "ChatGPT가 환각을 많이 하더라" (주관적 경험담).
- RLHF는 "사람이 좋아하는 답"을 만들어주지만 **오히려 과적합되어 엉뚱한 소리**를 하기도 한다 (교수 54:41).
- 해결 방법 3가지 (슬라이드 + 교수):
  1. **LLaVA-RLHF: factually augmented reward model** -- 환각이 **없는** 답을 사람이 더 많이 선택하도록 보상으로 준다. (슬라이드의 "factually augmented"는 reward model에 사실 정보를 보강하는 의미. 교수는 "환각 없는 것을 리워드로 계속 주면 줄어든다"고 설명.)
  2. **RLAIF-V: feedback from open-source models** -- 사람 피드백은 비싸니(교수: "옛날에 GPT가 A/B 중 뭐가 낫냐고 묻곤 했다") 다른 **오픈소스 모델에게 피드백**을 받는다.
  3. **DPO on (faithful, hallucinated) response pairs** -- 환각 없는 응답(chosen)과 환각 있는 응답(rejected) 쌍을 주어 환각 없는 쪽으로 생성하게 한다. (녹취 "BPO"는 DPO 오인식.)
- 교수: "많이 해결되었지만 여전히 풀어야 하는 문제."
- 평가 쪽 연결 (p.36): 환각 평가용 벤치마크는 "바다에 배가 무슨 색인가요?" 같이 **낚시 질문**이 들어 있다 (1:20:40; 슬라이드의 POPE).

---

## 4. Video VLM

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

### 4.2 프레임 샘플링 (p.28, 59:01-1:00:52)
교수: 모든 프레임을 넣으면 연산이 너무 크니 샘플링한다.
1. **Uniform sampling (8-32 프레임)**: "8프레임에 한 장, 30프레임에 한 장 식으로 고정". 가장 간단하고 대체로 잘 된다.
2. **Keyframe selection (similarity 또는 query 기반)**: 교수는 MPEG 압축의 I-frame 비슷한 개념이라고 비유.
   - 중복(redundant) 구간은 건너뛰고, 갑자기 많이 바뀌면 키프레임.
   - **유사도 기반:** 이웃이 매끄럽게 비슷하면 안 써도 되고 확 바뀌면 쓴다.
   - **질의 기반:** VLM은 instruction에 질문이 들어 있으니, 그 질문에 맞는 키프레임을 고르면 답을 잘 한다.
3. **Dynamic FPS (Qwen2.5-VL, p.28)**: 교수: Qwen은 FPS를 다양하게 바꿔가며 샘플링하여 학습한다. 이미지 해상도를 다양하게 학습하듯 비디오도 **여러 길이/프레임 수**로 넣어 모두 잘 되게 한다 (1:00:52).
- 교수 구분 (1:00:52): 위는 "RGB를 토큰으로 만들기 **전**에 프레임을 고르는 이야기", 다음(4.3)은 "토큰으로 만든 **후** 압축".

### 4.3 시공간 토큰 압축 (p.29, 1:00:52-1:03:00)
1. **Spatial pooling per frame**: 프레임별로 가로세로를 줄이면 토큰이 준다 (2x2 pooling이면 1/4; 산수는 (일)).
2. **LLaMA-VID: 프레임당 2 토큰** = **context token + content token**. 교수: "컨텍스트와 컨텐트는 단어가 비슷하지만 다른 말" (녹취 "컨텍스 토큰 하나, 텐트 토큰 하나").
   - 각각이 무엇을 담는지는 교수가 설명하지 않음. **(일)** 원 논문에서 context token은 instruction과의 attention으로 만든 질의 맥락 요약, content token은 프레임 시각 내용 요약.
   - 효과: 576 x 64 = 36,864 -> 2 x 64 = 128 (288배 감소, 산수).
3. **Token merging (across space and time)**: 비슷한 토큰을 합친다. 교수 예: 바다 이미지에서 바다 영역 토큰이 100개면 100개 다 필요 없으니 한 토큰으로 합친다. **공간 축과 시간 축 모두에 적용.**
- 교수 보충 (1:02:58): 토큰 압축 계열은 비디오 VLM뿐 아니라 **모델 경량화**에서도 많이 쓰인다.
- 왜 합쳐도 되나: 인접 프레임/영역이 redundant(p.27)하므로 정보 손실이 작다.

### 4.4 시간 위치 인코딩 (p.30, 1:03:00-1:06:38)
**문제 (교수 설명):** 비디오 토큰을 (가로, 세로, 시간) 격자에서 **일렬로 펼쳐** 일반 RoPE로 번호(0,1,2,3,...)를 매기면, 같은 위치 픽셀의 **다음 프레임 값과의 거리가 높이 x 너비만큼 멀고**, 같은 프레임의 옆 픽셀은 거리 1이다. 실제 시공간 관계와 번호상 거리가 비대칭이어서 "이상하다".

**M-RoPE (Multimodal RoPE):**
- t, h, w에 **각각 별도의 rotary ID** 부여 (슬라이드 "separate rotary IDs for t, h, w"). 교수: 텍스트가 쭉 가다가, 이미지/비디오 구간에서는 **같은 시간 프레임이면 시간 ID를 통일**(납작하게)한다.
- (일) 구체 산수: 1D RoPE에서 프레임이 16 x 16 토큰이면 같은 위치의 다음 프레임은 +256 떨어진다. M-RoPE에서는 t ID +1, h/w ID 동일.
- 슬라이드 도식(Vanilla RoPE/V2PE, MRoPE, VideoRoPE/HoPE, CircleRoPE 등)에 대해 교수: "다 설명하려는 게 아니라 이런 식으로 읽으면 되게 다양한 방식이 있다" (1:05:30).

**Qwen2.5-VL: temporal ID를 절대 시간에 정렬:**
- 교수: "3초에 있는 프레임이면 positional encoding에도 3에 해당하는 값이 들어가야 한다".
- 목적: 비디오를 주고 "언제 넘어지나요?" -> "7초에 넘어집니다" 같은 **second-level event localization** (교수 예 + 슬라이드 "-> second-level event localization").
- 왜 필요한가 (일): dynamic FPS로 샘플링하면 "k번째 프레임"의 실제 시각이 일정하지 않다. ID를 프레임 인덱스가 아닌 **실제 시간**에 맞추면 FPS가 달라도 "초"로 해석된다.

**3D RoPE와의 연결 (1:06:38):** 교수: "예전 비디오 생성에서 RoPE를 3D로 쓴다고 했고, 저번 시간 오디오-비디오에서도 RoPE를 어떻게 쓰느냐가 문제였다. 다 연결된다. 같은 기술이 여러 군데 쓰이는 중요한 기술". 슬라이드: "cf. 3D RoPE in video generation (Week 3)".

### 4.5 긴 비디오 이해 (p.31, 1:07:11-1:10:53)
- 문제: 긴 비디오/큰 이미지는 토큰이 1만을 넘어 **100만 개**까지 갈 수 있다. 슬라이드: "Hour-long video exceeds any context window". 교수는 LLM이 세션 초반의 "내 이름은 어영정"을 뒤에서 잊고 되묻는 상황에 비유.
- 접근 (슬라이드 3줄 + 교수 설명):
  1. **Memory banks and streaming encoders**: 비디오를 통째로 넣지 않고 인코더가 **슬라이딩 윈도우처럼 스트리밍**으로 시간순 입력, 중요한 것(키프레임 선별 등)만 메모리에 저장하고 필요할 때 **query**해서 쓴다.
  2. **Retrieve relevant clips, then answer**: 영상을 **클립으로 미리 분할**(예: 강의실 클립, 숙소 클립)해 두고 "지금 학생이 몇 명이에요?" 같은 질문이 오면 해당 클립만 검색해 투입. 교수: "RAG와 똑같은 방식".
- **Open problems (슬라이드 + 교수 1:09:43-1:11:15):** 많은 논문이 잘한다고 주장하지만 아직 못하는 것이 많다. 연구 주제로 추천.
  - **temporal reasoning:** 요리 영상에서 "계란을 깬 다음에 뭘 하나요?" (순서)
  - **causality:** "이 사람은 왜 넘어져 있나요?" -> 앞부분을 찾아 "누가 밀었다"
  - **event counting:** "사람이 몇 명 지나갔나요?", "샌드백을 몇 번 때렸나요?" -> 여전히 잘 못함
- (일) CLIP의 counting 한계(1.9절)와 같은 뿌리: 전역 요약 표현은 사건 단위 개수를 잃는다.

---

## 5. Unified Understanding & Generation (p.32-35, 1:11:23-1:20:23)

### 5.0 동기 (1:11:23)
교수: VLM은 정보를 뽑는/이해하는 모델 (LLM과 유사). "VLM에서 비전은 **입력으로만** 쓰이는데 출력으로도 쓰면 어떨까?" -> 생성 방향 -> "더 가면 Cosmos까지 가는" 계열. 오늘은 초기 버전만. 예시(슬라이드 p.33 그림): 바나나+빵 재료 이미지와 "이걸로 뭘 구울 수 있나?" 입력 -> 텍스트 응답과 **이미지 토큰**(디코딩하면 banana bread 이미지) 출력.

### 5.1 Chameleon: early fusion (p.33, 1:12:54-1:15:39)
- **Image -> VQ tokens** (vector quantization tokenizer로 이미지를 이산 토큰으로). 교수: VQ 설명은 "2교시는 걸린다, 각자 찾아보라".
- **One autoregressive transformer over mixed text and image tokens.**
- 학습: pre-training은 평소의 **next-token prediction**, 이후 "이 입력이면 이런 출력"식 fine-tuning.
- **Early fusion** (교수): 텍스트와 이미지를 **LLM에 들어가기 전부터** 섞는다 (2장의 connector 방식은 별도 인코더가 만든 feature를 붙이는 것과 대비; 대비 서술은 (일)).
- **Cost:** **VQ loses detail** (이미지 손실 불가피). **Training instability at scale** (교수: "모델과 데이터를 키우면 학습이 잘 안 된다. AR 계열이라 그런지 잘 모르겠다", 논문이 학습 안정화 레시피를 여럿 제시).
- 슬라이드 그림: Mixed-Modal Auto-Regressive LM, Image Tokenizer / De-Tokenizer, start/end image 특수 토큰.

### 5.2 Transfusion (p.34, 1:15:39-1:17:58)
- **One transformer, two losses** (교수가 가장 특이한 점이라 강조):
  - **Text: next-token prediction**
  - **Image: diffusion on continuous latents** (VQ 없이 연속 latent). 교수: diffusion 대신 **flow matching loss**를 써도 된다 (슬라이드 "cf. Flow Matching (Week 2)").
- **Attention 설계:**
  - 텍스트: **causal attention** (앞 토큰이 뒤 토큰을 못 보게 마스킹).
  - **이미지 내부: bidirectional attention** (패치끼리 앞뒤 모두 본다). 교수 예: 고양이 귀가 귀임을 아는 것은 같은 이미지의 다른 부분을 볼 수 있기 때문.
- 교수 질문: "LLM을 diffusion으로 학습하는 연구도 있는데 통째로 diffusion을 쓰면 되지 않나?" -> 여기서는 두 모달리티에 **서로 다른 손실**을 쓴 것이 특징이라고만 언급.
- (일) Chameleon의 VQ 손실 문제를 **연속 latent + diffusion**으로 피한다: 이산 토큰 vs 연속 latent가 두 접근의 핵심 차이.
- 슬라이드 그림: `A cute cat . <BOI>` + 이미지 패치(점선 박스 = 노이즈 낀 연속 패치) + `<EOI> What color is its nose?`.

### 5.3 Janus와 BAGEL (p.35, 1:17:58-1:20:23)
**Janus:**
- **Understanding encoder (SigLIP) != generation tokenizer (VQ)** -- **decoupled encoders, one shared transformer.**
- 교수: 이해 쪽은 **SigLIP 이미지 인코더**, 생성 쪽(이미지 디코더로 들어갈 토큰을 만드는 쪽)은 **vector quantization tokenizer**. 인코더는 둘이 다르지만 transformer는 하나로 통째 사용. (녹취 "qva 계열 테이블 시즌 이후" 부분은 오인식이라 의미 불확실.)
- 왜 분리하나 (일, 강의 근거 아님): 이해에는 의미 정보(SigLIP)가, 생성에는 세부 복원 정보(VQ)가 필요해 요구가 상충.

**BAGEL:**
- **Mixture-of-Transformers: understanding expert + generation expert.** 교수: 이해용과 생성용 transformer를 나누고(그림 좌/우), 둘을 **self-attention 층으로 통째로 엮는다**.
- **Interleaved web and video data**로 학습 -> **emergent editing and world navigation**. 교수: "world navigation이 무엇인지 읽어보려 했는데 시간이 부족했다. 각자 읽어보라" -> 강의에서 정의되지 않았으니 "emergent로 나타난 능력" 수준으로만.
- 연결 (1:21:53): 이처럼 한 transformer에 여러 모달리티를 넣는 계열은 이후 **Cosmos 3**, **MovieDream** 류(녹취 "코스모스 3나 무니 드림", 후자 이름은 오인식 가능)에서도 같은 구조가 나온다.

### 5.4 통합 모델 비교표 (슬라이드 p.33-35 기준)

| 모델 | 이미지 표현 | 생성/학습 손실 | Attention | 핵심 포인트 | 한계 |
|---|---|---|---|---|---|
| Chameleon | VQ 이산 토큰 | next-token (전 모달리티) | AR transformer 하나 | early fusion | VQ 디테일 손실, 대규모 학습 불안정 |
| Transfusion | 연속 latent | 텍스트 next-token + 이미지 diffusion (flow matching 가능) | text causal, **image 내부 bidirectional** | 한 transformer 두 손실 | (슬라이드에 없음) |
| Janus | 이해: SigLIP feature / 생성: VQ 토큰 | - | shared transformer | 인코더 분리 | - |
| BAGEL | - | - | **MoT**: 두 expert + 공유 self-attention | interleaved web+video, emergent editing/world navigation | - |

- "-"는 슬라이드/강의에 근거가 없는 칸. 시험에서 이 칸을 묻기는 어렵다.

---

## 6. 평가와 한계 (p.36, 1:20:23-1:21:53)

- 슬라이드 벤치마크: **MMMU** (college-level multimodal reasoning), **Video-MME** (video understanding), **POPE** (object hallucination probing).
- 교수는 벤치마크 이름은 거의 말하지 않고 "VLM 평가 벤치마크는 여기서 시작하라"고 안내. 강조한 것은 **환각 벤치마크**: "바다에 배가 무슨 색인가요?" 같은 **낚시 질문**이 들어 있어 환각 정도를 볼 수 있다 (1:20:40).
- **Caveats (슬라이드):**
  - **Benchmark contamination**: 벤치마크 문제가 학습 데이터에 섞임 (일: 웹 크롤링 데이터로의 정답 유출)
  - **LLM-as-judge bias**: 0.1절의 교수 경고와 같은 맥락, judge 프롬프트/척도에 따라 점수가 달라진다
  - **Text-only shortcuts**: 이미지 없이 텍스트만으로 풀리는 문제 (일: 이미지 능력이 아니라 언어 prior를 재게 됨)
- 교수 마무리 (1:20:40-1:21:53): CLIP/SigLIP으로 이미지와 텍스트를 **한 공간**에 넣었고 -> 이미지를 보고 instruction에 답하는 모델은 꼭 한 공간일 필요가 없어 **LLM처럼 설계**하는 접근 -> 비디오로 가면 계산량과 프레임 간 토큰이 문제 -> 생성 쪽으로는 **한 transformer에 여러 모달리티**.

### 6.1 요약 슬라이드 (p.37)
1. CLIP / SigLIP: shared image-text embedding space
2. Connector + LLM: vision as tokens
3. Video: the token budget is the main constraint
4. Unified models: one transformer for understanding and generation

다음 주 (p.38): **Vision-Language-Action Models = VLM + action head.** 교수 (1:21:53): VLM에 액션 헤드를 단 것.

---

## 7. 종합 비교

### 7.1 이미지-LLM 연결 방식 (슬라이드 p.20 + 교수 발언)

| 모델 | 주입 위치 | 토큰 수 | vision enc | LLM | 비고 |
|---|---|---|---|---|---|
| Flamingo | LLM 블록 사이 gated cross-attn | 64 고정 | frozen (NFNet) | frozen (블록 삽입) | interleaved 입력, 비디오 가능 |
| BLIP-2 | 입력단 soft prompt | 32 고정 | frozen | **진짜 frozen** | Q-Former 2-stage (ITC/ITM/ITG) |
| LLaVA-1.5 | 입력단 (MLP 후 이어붙임) | 576 (336px), multi-res면 더 많음 | frozen CLIP | fine-tune | GPT-4 158K 데이터, projector-only -> +LLM |
| Qwen2-VL | 입력단 | dynamic | native resolution 입력 | fine-tune | MLP + 2x2 merge |

(주입 위치 열의 "입력단"은 슬라이드 p.14의 선택지 "input or cross-attention"에 대한 일반 지식 정리. 교수가 모델별로 명시한 것은 Flamingo의 gated cross-attention.)

### 7.2 이미지를 어디에 넣을까 -- 두 계열 (일)
- **Cross-attention 주입 (Flamingo):** LLM 입력 길이는 늘지 않고 시각 정보는 별도 attention 경로. 대신 LLM 구조 수정 필요.
- **입력 토큰 주입 (BLIP-2, LLaVA, Qwen):** 이미지를 텍스트 토큰처럼 시퀀스에 이어붙임. 구조 변경이 없으나 시퀀스가 길어져 해상도/비디오에서 비용 폭증.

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

(기말은 15주차에 본다고 교수가 말함 1:22:39. 출제 범위는 강의에서 언급이 없어 아래 시험 포인트는 슬라이드와 강조점 기반의 예상이다.)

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
| bias b | SigLIP의 음수 초기화 항, positive/negative 불균형 보정 (일) |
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

---

## 이 덱의 시험 포인트

1. **CLIP 손실 손계산.** N x N 행렬, 대각 = positive, 행 softmax(image->text) + 열 softmax(text->image) 평균. 위 3x3에서 tau=0.1이면 L=0.0483, tau=1이면 행 방향만 0.8167. "왜 두 방향인가", "온도를 낮추면?"을 서술.
2. **SigLIP vs CLIP.** softmax(배치 정규화) -> pairwise sigmoid(쌍별 독립, 모든 (i,j)에 z=+1/-1). 위 3x3에서 positive 3 + negative 6 = 9개 독립 이진 분류, L=0.3802 (t=10, b=-5 가정). 정규화 없음 근거를 쓰고 효율/bias는 보충.
3. **CLIP/SigLIP 한계 4가지**와 결론 (글로벌 벡터, counting/spatial/grounding, bag of words -> LLM이 시각 토큰을 읽어야 함). "contrastive 목적이 왜 개수/순서를 안 담는가"를 서술.
4. **토큰 산수:** 336/14 = 24 -> 24^2 = 576, 224/14 = 16 -> 256, 28x224 -> 32 패치 -> 2x2 merge -> 8토큰. attention 연산은 N^2.
5. **커넥터 비교표 암기:** Flamingo(Perceiver Resampler + gated xattn, 64, frozen LLM) / BLIP-2(Q-Former, 32, frozen LLM) / LLaVA-1.5(MLP, 576, fine-tuned) / Qwen2-VL(MLP + 2x2 merge, dynamic, fine-tuned).
6. **Resampler/Q-Former 원리:** 고정 개수 learned query가 encoder 토큰에 cross-attend -> 출력 개수 = query 수, 입력 해상도/프레임 수와 무관. 그래서 비디오도 받는다. Flamingo와 BLIP-2의 LLM 처리 차이.
7. **3단계 파이프라인과 freeze/train 표 (p.25)**, connector를 먼저 맞추는 이유. LLaVA 2-stage와 158K GPT-4 데이터 구성(이미지 대신 캡션+박스).
8. **환각 대책 3종:** LLaVA-RLHF(factually augmented reward), RLAIF-V(오픈소스 모델 피드백), DPO(faithful vs hallucinated 쌍). RLHF 과적합 부작용.
9. **해상도-토큰 trade-off:** LLaVA-1.5 split+resize(비용 증가) vs Qwen2-VL dynamic.
10. **비디오:** 576 x 64 = 36,864 계산, 줄이는 두 축(프레임 수 / 프레임당 토큰), uniform vs keyframe vs dynamic FPS, LLaMA-VID 2토큰(context+content), M-RoPE(t,h,w 분리), Qwen2.5-VL 절대 시간 정렬 -> second-level localization, 3D RoPE 연결.
11. **긴 비디오 접근 (memory bank + 스트리밍, 클립 분할 + retrieval)과 미해결 3가지 (temporal reasoning, causality, event counting).**
12. **통합 모델 4종 구분:** Chameleon(VQ, early fusion, 단점 2개) / Transfusion(텍스트 next-token + 이미지 diffusion, 이미지 내부 bidirectional) / Janus(SigLIP vs VQ 분리) / BAGEL(MoT, interleaved web+video, emergent editing/world navigation).
13. **VLM의 생성 수업 내 역할 3가지**(condition encoder, data engine, evaluator)와 VLM-as-a-judge 주의점.
14. **평가 caveat 3가지:** contamination, LLM-as-judge bias, text-only shortcut. 벤치마크: MMMU / Video-MME / POPE.
