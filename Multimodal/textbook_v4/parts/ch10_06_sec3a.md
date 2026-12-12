## 3. 비전을 LLM에 연결하기: connector 설계 (슬라이드 p13-p20)

### 3.1 동기: "택시 뒤에서 다림질하는 사람" (p13)

![p13 Connecting Vision to LLMs. 오른쪽: "Visual input example, Extreme Ironing" — 노란 택시 SUV 뒤에서 다림질하는 남자 사진 아래에 User/LLaVA, User/GPT-4, User/BLIP-2, User/OpenFlamingo의 질문과 답 표](figures/10_p13.png)

**슬라이드가 말하는 것** (슬라이드): 왼쪽에 큰 글씨로 섹션 제목 "Connecting Vision to LLMs"가 있고, 오른쪽에는 논문에서 가져온 표가 붙어 있다. 표 제목은 "Visual input example, Extreme Ironing:"이다.

**그림 읽기** (슬라이드 이미지): 표의 위에는 거리의 노란 택시 SUV 뒷부분에 다림판을 펴고 옷을 다리는 남자의 사진이 있다. 그 아래로 모델별 질의응답이 줄지어 있다.

| 모델 | 질문 | 답(요지) |
|---|---|---|
| LLaVA | What is unusual about this image? | 남자가 미니밴이나 SUV 뒤에서 옷을 다리고 있고 이런 장소는 보통이 아니며 임시변통의 다림판 설정이라 안전하지도 일반적이지도 않다. 균형 잡기가 어려워 보인다 |
| LLaVA (대화 기록을 지운 새 대화) | What's happening in the scene? | 노란 SUV 위에 서 있는 남자와 도시 거리, 주변 차와 신호등 등을 묘사하고, 남자가 "움직이는 차 위에서 옷을 다리는 비정상적 선택" 때문에 눈길을 끈다고 말한다 |
| GPT-4 | What is unusual about this image? | 움직이는 택시 지붕에 붙은 다림판에서 남자가 옷을 다리고 있다는 점 |
| BLIP-2 | Can you explain this meme in detail? | "a man is sitting on the back of a yellow cab" |
| OpenFlamingo | Can you explain this meme in detail? | "The man is drying his clothes on the hood of his car." |

표를 읽는 요령은 **누가 "무엇이 특이한지"를 짚었는가**다. LLaVA와 GPT-4는 이상한 점(차 위에서 다림질)을 질문에 맞춰 짚어 말한다. BLIP-2와 OpenFlamingo의 답은 장면을 짧게 묘사할 뿐 질문이 요구한 "설명"에 못 미친다(슬라이드 이미지 읽기. LLaVA의 답도 차종을 "minivan or van"이라고 하는 등 완벽하지는 않다).

> 🎓 강의 메모 (강의): 교수는 이 사진으로 질문을 던졌다. "여기서 뭐가 이상한가요? 보시면 대충 아실 만하죠. 택시 트렁크 뒤에 매달려서 다림질을 하고 있습니다" [24:00-25:08] (강의, 오인식 정리). 그리고 "이런 걸 과연 잘 맞출 수 있는지 해보려고 하는데, 대충의 틀은 이렇습니다. 뼈대는 LLM이고, 비전 인코더(vision encoder)를 무언가 연결하는 애를 달아서 LLM에 집어넣는 거예요" [25:08]라고 이어 가며 3절 전체의 구조를 소개했다. 즉 이 표는 "VLM이 풀어야 하는 문제의 본보기"이고, p12의 결론("시각 토큰(visual token)을 읽는 언어 모델(language model)이 필요하다") 바로 다음에 놓인 장면이다.

**왜 이 예가 CLIP으로는 안 되나 (일)**: 사진을 보고 "뭐가 이상해?"라고 묻는 일은 이미지 전체와 짧은 글 하나가 얼마나 닮았는지 재는 일이 아니다. 택시, 다림판, 사람의 위치와 자세를 **서로 관계 지어 따져 보고(추론, inference)** 그 결과를 **문장으로 직접 써야** 한다. 이것이 p12의 "Need a language model that reads visual tokens"의 구체적 사례다.

#### 3.1 보강: 슬라이드 표를 확대해서 읽기

![p13 표 위쪽 확대](figures/10_p13_crop_a.png)

*그림 3.1-1 (슬라이드 p13 오른쪽 위 확대). 논문(LLaVA)의 표 "Visual input example, Extreme Ironing"이다. 노란 택시(SUV) 뒤에서 다림질을 하는 남자의 사진, 그 아래 User의 질문 "What is unusual about this image?"와 LLaVA의 답("The unusual aspect of this image is a man ironing clothes on the back of a minivan or van. This is not a typical place to perform this activity, ...")이 이어진다.*

**이 그림을 보는 순서 (슬라이드 이미지)**: 확대한 것은 LLaVA 논문의 "Extreme Ironing" 표다. 위쪽 사진에는 노란 택시 위(실제로는 차 뒤쪽)에서 다림판을 펴 놓고 다림질을 하는 남자가 있다. 사진 아래 줄은 User의 질문 "What is unusual about this image?"이고, 그 아래에 모델 답이 이어진다. 답은 "The unusual aspect of this image is a man ironing clothes on the back of a minivan or van"으로 시작해, 이것이 보통 이런 활동을 하는 장소가 아니라고 설명한다. 읽을 때는 이 질문이 사진의 한 칸이 아니라 택시, 다림판, 사람의 자세를 모두 엮어야 답할 수 있다는 점을 보자. 이미지 전체를 벡터 하나로 요약해 짧은 글과 견주는 CLIP으로는 이런 문장을 만들 수 없다는 점은 앞의 "왜 이 예가 CLIP으로는 안 되나"가 말한 그대로다.

![p13 표 아래쪽 확대](figures/10_p13_crop_b.png)

*그림 3.1-2 (슬라이드 p13 오른쪽 아래 확대). 같은 이미지에 대한 GPT-4("a man is ironing clothes on an ironing board attached to the roof of a moving taxi"), BLIP-2("a man is sitting on the back of a yellow cab"), OpenFlamingo("The man is drying his clothes on the hood of his car")의 답이다. 질문이 BLIP-2와 OpenFlamingo에서는 "Can you explain this meme in detail?"로 다른 점에 주의한다.*

세 모델의 답을 비교해 보면 이 장의 질문이 선명해진다. BLIP-2는 "노란 택시 뒤에 앉은 남자"까지만 말하고 **다림질이라는 비정상적 행동(action)**을 놓친다. OpenFlamingo는 "옷을 말리는 남자"라고 다른 행동을 말한다. GPT-4와 LLaVA는 행동과 이상한 점을 모두 설명한다. 이 예시는 앞으로 두 가지를 알려 준다(일). 하나, 세부 행동을 읽으려면 시각 정보가 LLM에 충분히 전달되어야 한다(토큰 수, connector). 둘, 그 정보를 "이상한 점"이라는 추론(inference)으로 바꾸려면 지시를 따르는 학습(3.5절)이 필요하다. 또 모델마다 던진 질문이 달랐으므로 이 표는 같은 질문으로 겨룬 공정 비교가 아니다.

### 3.2 공통 템플릿과 세 가지 설계 선택 (p14)

![p14 A common template. 위 왼쪽: Vision encoder ↓ Connector ↓ LLM. 위 오른쪽 Design choices: How many visual tokens? / Where to inject: input or cross-attention? / What to freeze? 아래 구조도: X_v Image → Vision Encoder(파랑) → Z_v → Projection W(주황) → H_v(흰 토큰 3개), X_q Language Instruction → H_q(회색 토큰 3개) → Language Model f_φ(연두색 띠) → Language Response X_a(초록 토큰 3개)](figures/10_p14.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "A common template". 왼쪽 열에 세로로 **Vision encoder → Connector → LLM**이 있고, 오른쪽 열에는 "Design choices"로 세 질문이 있다.

1. **How many visual tokens?**
2. **Where to inject: input or cross-attention?**
3. **What to freeze?**

**그림 읽기: 블록 하나씩** (슬라이드 이미지): 그림은 아래에서 위로 흐른다.

1. **X_v (Image)**: 맨 아래의 입력 이미지.
2. **Vision Encoder (파란 상자)**: 이미지를 feature Z_v로 바꾼다. 사전학습된 모델(CLIP/SigLIP 등)이며 LLM과 무관하게 학습되었다.
3. **Projection W (주황 상자)**: 둥근 화살표 Z_v → H_v로 보이듯 Z_v를 LLM의 토큰 공간으로 보내는 층이다. 결과 H_v가 **시각 토큰(visual token)**이다(그림의 흰 칸 3개는 개수를 예시한 것).
4. **X_q (Language Instruction)**: 사용자의 글 지시. 토크나이저와 임베딩(embedding)을 거쳐 H_q(회색 칸 3개)가 된다.
5. **Language Model f_φ (연두색 띠)**: 시각 토큰(visual token) H_v와 글 토큰 H_q를 **한 줄로** 입력받는다. 그림에서 6개 칸 모두에서 위로 올라가는 선이 있다.
6. **X_a (Language Response, 초록 칸)**: LLM이 한 토큰씩 생성한 답.

**데이터 흐름** (슬라이드 이미지 + 논문): 이 그림은 LLaVA 논문의 Figure 1(네트워크 구조)과 같은 표기를 쓴다.

1. 이미지 X_v → 비전 인코더(vision encoder) g → Z_v = g(X_v) (패치 격자의 feature).
2. 이미지 feature를 글 단어와 같은 크기의 벡터로 바꾼다. H_v = W · Z_v (논문 식 (1), 선형 투영 W가 Z_v를 "언어 임베딩(embedding) 토큰"으로 바꾼다).
3. 글 지시 X_q → 토크나이저/임베딩(embedding) → H_q.
4. [H_v ; H_q]를 이어 붙여 LLM f_φ에 넣고 답 X_a를 자기회귀로 생성한다.

**텐서 모양 예 (일; LLaVA-1.5 7B급 가정)**: 이미지 한 장이 LLM 입력 줄에서 몇 칸을 차지하는지 세어 보자. CLIP ViT-L/14-336의 패치 feature Z_v는 [576, 1024]다(24 x 24 격자, ViT-L의 폭 1024). W가 이것을 LLM 은닉 차원(Vicuna-7B는 4096)으로 보내면 H_v는 [576, 4096]이다. 질문이 20 토큰이면 H_q는 [20, 4096], LLM이 받는 입력은 [596, 4096]이다. 슬라이드 그림은 모양을 적지 않았다(슬라이드에 표시 없음). 위 숫자는 필자의 가정이다.

> 🎓 강의 메모 (강의): "랭귀지 모델 f_φ(교수는 이 기호를 읽다가 파이인지 피이인지 헷갈린다며 '파이라고 하겠습니다'라고 했다) 라는 베이스 모델을 가져다 놓고, 원래 단어가 들어갈 자리에 어떤 이미지를 집어넣으려고 하는 겁니다. ..." [25:08-26:23] (강의, 오인식 정리).

**세 가지 설계 질문 (강의 + 일)**: 교수는 설계할 때 고려할 것을 이렇게 열거했다 [26:23-28:01].

1. **시각 토큰(visual token)을 몇 개 쓸 것인가.** "옛날 모델들은 분류 모델이면 해상도를 224 x 224로 고정하고 이랬잖아요. 근데 여기서도 과연 그렇게 할 것인가."
2. **이미지를 어디에 어떻게 집어넣을 것인가.** "그냥 이미지랑 똑같이 집어넣을 것인가, 아니면 무언가 다른 방식을 쓸 것인가."
3. **무엇을 freeze할 것인가.** "랭귀지 모델을 아예 프리즈할 것인가, 아니면 비주얼 인코더를 프리즈할 것인가."

이 세 질문이 이후 모든 모델을 구분하는 기준이다. 교수는 "세 가지 정도의 VLM을 보여 드리면서 큰 틀을 이해시켜 드리려고 한다"고 했다 [27:22]. 아래 미리 보기 표는 슬라이드 p20과 논문 확인을 합친 필자의 요약이다(일).

| 모델 | ① 시각 토큰(visual token) 수 | ② 주입 위치 | ③ freeze |
|---|---|---|---|
| Flamingo | 64 (고정) | LLM 블록 사이의 gated cross-attention | 비전 인코더(vision encoder)와 LM 모두 frozen (resampler, xattn만 학습(training)) |
| BLIP-2 | 32 (고정) | 입력 앞에 soft prompt로 붙임 | 인코더와 LLM 모두 frozen (Q-Former만 학습(training)) |
| LLaVA(-1.5) | 576 (336 px) | 입력 줄에 이어 붙임 | 인코더 frozen, 1단계 LLM frozen, 2단계 LLM 학습(training) |
| Qwen2-VL | 가변 (해상도에 따라) | 입력 줄에 이어 붙임 | 3단계에 걸쳐 단계마다 다름 (3.7절) |

**왜 "작은 변환기 하나 + 큰 모델 둘 재사용"인가 (일)**: 그림을 아주 잘 읽는 사람과 글을 아주 잘 쓰는 사람이 이미 있다면, 둘을 버리고 새 사람을 처음부터 키우는 것은 낭비다. 둘 사이에 통역 한 명만 붙이면 된다. 비전 인코더(vision encoder)가 그림 읽는 사람, LLM이 글 쓰는 사람, connector가 통역이다. 앞의 둘은 이미 막대한 데이터로 잘 학습된 큰 모델이어서 이미지-텍스트 모델을 처음부터 학습하는 것은 낭비고, connector는 두 큰 모델 사이의 "통역"만 담당하므로 작고 빨리 학습된다. 이것이 3.5절 LLaVA와 4절의 학습(training) 레시피가 성립하는 이유다. (비유의 한계: 실제 connector는 한쪽 출력을 다른 쪽 입력 모양으로 바꾸는 층이지 두 언어를 아는 사람이 아니다.)

**주의 (논문)**: 위 "프로젝션 W + LLM이 이어 붙여 읽는다"는 것은 LLaVA 계열의 구조다. Flamingo와 BLIP-2는 이 그림에서 W 자리에 더 복잡한 모듈(Resampler, Q-Former)이 들어간다. p14는 이 "공통 틀"에서 W가 무엇이든 가능하다는 점을 보여 주는 추상화다.

#### 3.2 보강 1: 슬라이드 그림 확대, 같은 입력을 세 가지로 연결해 보기

![p14 하단 구조도 확대](figures/10_p14_crop_a.png)

*그림 3.2-1 (슬라이드 p14 하단 확대, 200 dpi). 그림은 LLaVA 논문의 구조도와 같다. 왼쪽 아래 X_v(Image)가 **Vision Encoder**(파랑)를 지나 Z_v가 되고, **Projection W**(주황)가 이것을 H_v로 바꾼다. 오른쪽 아래 X_q(Language Instruction)는 글 임베딩(embedding) H_q가 된다. 위의 **Language Model f_φ**(연두)는 H_v와 H_q를 한 줄로 받아 맨 위 X_a(Language Response)를 토큰 하나씩 만든다. 회색 선은 "각 응답 토큰이 앞의 모든 입력(이미지 토큰과 글 토큰)을 본다"는 뜻이다.*

이 그림에서 슬라이드의 세 질문이 각각 어디에 대응하는지 짚어 보자. "시각 토큰(visual token)이 몇 개인가"는 H_v 칸의 개수다(그림에는 3개로 단순화). "어디에 주입하는가"는 H_v가 H_q 옆에 **같은 줄로** 놓인다는 점이다(이 그림은 입력 이어 붙이기 방식). "무엇을 frozen으로 두는가"는 색이 다른 세 상자(Vision Encoder, W, f_φ) 중 어느 것을 학습하느냐다. 그림 자체에는 학습(training)/동결 표시가 없다(슬라이드 이미지).

같은 토이 입력으로 세 가지 연결 방식을 나란히 놓아 보면 차이가 훨씬 선명하다. 이미지 한 장이 시각 feature 6개(f1..f6)로 바뀌었고 질문은 글 5토큰("Q : what animal ?")이라고 하자.

![같은 토이 입력, 세 가지 연결 방식](figures/10_diag_g1_three_families.png)

*그림 3.2-2 (일: 직접 그린 도식). 같은 입력(시각 feature 6개 + 글 5토큰)을 (A) 입력 이어 붙이기(LLaVA 계열), (B) LLM 블록 사이 cross-attention(Flamingo), (C) Q-Former + soft prompt(BLIP-2)로 연결한 모습. 보라색 화살표는 시각 토큰(visual token)이 gated cross-attention 층으로 들어가는 길이다.*

- **(A) 이어 붙이기**: 투영 W가 f1..f6을 6개 시각 토큰(visual token) v1..v6으로 바꾸고, 글 5토큰 앞에 붙인다. LLM 입력 길이는 6 + 5 = **11**. LLM의 **모든 층**의 self-attention에서 글 토큰이 시각 토큰 6개 전부를 읽는다.
- **(B) cross-attention**: Perceiver Resampler가 6개를 3개 r1..r3(토이, 실제는 64개)으로 압축한다. LLM 입력 줄은 **글 5토큰만**이다. 시각 토큰(visual token)은 삽입된 GATED XATTN-DENSE 층마다 K, V로만 읽힌다.
- **(C) Q-Former + soft prompt**: 학습되는 질의 2개(토이, 실제는 32개)가 f1..f6을 cross-attention으로 요약해 q1, q2를 만들고, 선형 FC가 LLM 차원으로 맞춘 p1, p2를 글 앞에 붙인다. LLM 입력 길이는 2 + 5 = **7**이고 LLM 층은 수정되지 않는다.

**연결 방식에 따른 비용.** 이미지가 늘어날 때 LLM이 감당할 길이를 직접 계산하면 차이가 크다(일: 글 20토큰 가정).

![연결 방식에 따른 비용 곡선](figures/10_diag_g1_token_budget.png)

*그림 3.2-3 (일: 직접 그린 도식). 왼쪽: LLM self-attention 입력 줄 길이. 이미지당 576토큰으로 이어 붙이면 이미지 1장 596, 8장 4,628, 32장 18,452. 32토큰(BLIP-2)이면 52, 276, 1,044. Flamingo는 LLM 입력 줄이 글 20토큰으로 고정이다. 오른쪽: 글 토큰 하나가 읽는 시각 토큰(visual token) 수. Flamingo는 마스크 덕분에 항상 최근 이미지 1장의 64개이고, BLIP-2는 앞의 모든 soft prompt 32 x N개다.*

attention 계산량은 줄 길이의 제곱에 비례한다(기초 3절). 모임에서 모든 사람이 서로와 한 번씩 인사하면 사람이 두 배 늘 때 인사 횟수가 네 배 느는 것과 같다. 줄 위의 토큰이 모두 서로를 보기 때문이다. 이미지를 이어 붙인 줄에는 576 x 32 = 18,432개 시각 토큰(visual token)이 들어가므로 attention 행렬이 약 3.4억 칸(18,452^2 = 340,476,304)이고 32토큰 요약(1,044줄)에서는 약 109만 칸이다. 같은 이미지 32장을 읽는데 약 312배 차이다(일). 이것이 "토큰 수"가 슬라이드 p14의 첫 번째 설계 질문인 이유다.

**글(질문)이 시각을 읽는 방식에 끼어드는 지점.** 세 방식은 "질문이 시각 정보 읽기에 얼마나 개입하는가"도 다르다. 이것이 사실상 이 절의 가장 중요한 설계 의미다.

![질문이 시각 읽기에 끼어드는 지점 비교](figures/10_diag_g1_text_steers_vision.png)

*그림 3.2-4 (일: 직접 그린 도식). Flamingo는 삽입된 모든 gated xattn 층에서 글 상태가 질의가 되어 64개 시각 토큰(visual token)을 층마다 다시 읽는다(3B 24곳, 9B 10곳, 80B 12곳). BLIP-2의 Q-Former는 2단계에서 글을 모르는 채 32개 요약을 고정한다. BLIP-2의 VQA 미세조정(fine-tuning)과 InstructBLIP은 질문을 Q-Former에도 넣어 요약 자체가 질문에 맞춰 달라진다. 입력 이어 붙이기는 요약 없이 원본 feature를 쓰므로 세부가 보존되지만 줄 길이가 이미지 크기에 비례한다.*

**이 그림을 보는 순서 (일)**: 이 그림은 표 형태이고 다섯 열(모델/설정, 글이 영향을 주는 지점, 무엇이 일어나는가, 강조, 희생/비용)이 있다. 위에서 아래로 Flamingo, BLIP-2(사전학습/제로샷), BLIP-2의 VQA 미세조정과 InstructBLIP, 입력 이어 붙이기 방식이 한 행씩 나온다. 한 열씩 세로로 읽으면 된다. "글이 영향을 주는 지점" 열을 보면 Flamingo는 삽입된 모든 gated xattn 층(3B 24곳, 9B 10곳, 80B 12곳), BLIP-2의 사전학습은 아예 없음, 미세조정과 InstructBLIP은 Q-Former 안, 이어 붙이기는 LLM의 모든 self-attention이다. "희생/비용" 열에서는 요약이 질문과 무관하게 고정되거나 새 층을 학습해야 하는 것처럼 각 선택이 치르는 대가가 보인다. 이 표 하나가 "누가 누구에게 영향을 주는가"라는 3.2-3.4절의 질문에 대한 요약이다.

| 방식 | 글이 시각 읽기에 개입하는 곳 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|
| Flamingo | 층마다 글 상태가 질의 | 깊은 층일수록 풍부해진 글 상태로 시각 토큰(visual token)을 **반복 조회**, 문맥 길이 소비 없음 | 64토큰 요약 자체는 질문과 무관(Resampler는 글을 못 봄), 새 층 학습(training) |
| BLIP-2 (사전학습(pretraining), 제로샷) | Q-Former 안에는 글이 없음 | 32토큰의 짧고 고정된 입력, LLM 완전 frozen | 요약이 질문에 맞춰 바뀌지 않아 **병목**, 세부와 OCR에 약함 |
| BLIP-2 VQA 미세조정(fine-tuning), InstructBLIP | Q-Former self-attention에 질문 토큰 포함 | 32개 요약이 질문마다 달라짐(instruction-aware) | 질문마다 Q-Former를 다시 돌려야 해서 이미지 표현을 질문과 독립적으로 캐시할 수 없음 |
| 입력 이어 붙이기 (LLaVA 등) | LLM 모든 층의 self-attention | 요약 없이 원본 feature(예: 576개) 사용으로 세부 보존 | 줄 길이와 비용이 이미지 크기에 비례, 이미지를 앞에 두면 시각 토큰(visual token)이 질문을 못 봄(기초 6-5절) |

#### 스스로 점검 (3.2)

1. Q. p14의 세 설계 선택은? A. 시각 토큰(visual token) 몇 개, 어디에 주입(input vs cross-attention), 무엇을 freeze.
2. Q. H_v는 어떻게 만들어지나? A. 비전 인코더(vision encoder) 출력 Z_v에 projection W를 적용(H_v = W Z_v). LLM 입장에서는 단어 임베딩(embedding)과 똑같은 d차원 벡터다.
3. Q. 336 x 336 이미지, 질문 20 토큰이면 LLM 입력 길이는? A. 576 + 20 = 596 토큰(일).

### 3.3 Flamingo (p15)

![p15 Flamingo. 왼쪽: Frozen vision encoder (NFNet) / Perceiver Resampler: Variable number of features → 64 tokens / Learned latent queries cross-attend to features / Same module for images and video frames. 오른쪽 구조도(범례: 파란 눈송이 = Pretrained and frozen, 연보라 = Trained from scratch): 아래 Interleaved visual/text data → 각 이미지마다 Vision Encoder(눈송이) → Perceiver Resampler(보라) → 위쪽 LM block(눈송이)과 GATED XATTN-DENSE(보라)가 번갈아 n개 → Output: text "a very serious cat."](figures/10_p15.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Flamingo". 왼쪽 글 네 줄:

- Frozen vision encoder (NFNet)
- Perceiver Resampler: Variable number of features → 64 tokens
- Learned latent queries cross-attend to features
- Same module for images and video frames

오른쪽 구조도는 DeepMind 논문의 Figure다. 슬라이드에서 교수가 강조한 것은 "입력 방식, 비전 인코더(vision encoder)가 frozen이라는 점, Perceiver Resampler의 64 토큰, 그리고 시각 정보가 LLM에 들어가는 gated cross-attention의 존재"다.

**입력과 출력 (논문)**: 입력은 **interleaved visual/text data**(이미지와 글이 번갈아 나오는 열)이고 출력은 글이다. 그림의 예에서는 [강아지 사진] "This is a very cute dog." [고양이 사진] "This is"가 입력이고, 모델이 "a very serious cat."를 이어서 쓴다. 한 프롬프트 안에 몇 개의 (이미지, 글) 예시를 넣고 마지막 질문에 답하게 하면, 모델을 다시 학습하지 않고도 예시를 따라 하는 **few-shot in-context learning**이 된다. 이것이 Flamingo의 목표였다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지, 범례 기준):

1. **Interleaved visual/text data (맨 아래 회색 띠)**: 강아지 사진 + "This is a very cute dog." + 고양이 사진 + "This is" 같은 입력.
2. **Processed text (그 위의 흰 띠)**: `<image> This is a very cute dog.<image> This is`. 이미지 자리에 특수 토큰 `<image>`를 넣은 글이다. 이 글이 LM의 입력이 된다.
3. **Vision Encoder (파랑, 눈송이)**: 이미지마다 하나씩. **Frozen**. 눈송이 기호가 "Pretrained and frozen"이다.
4. **Perceiver Resampler (연보라)**: 비전 인코더(vision encoder)의 feature(개수 가변)를 받아 **항상 64개 토큰**으로 만든다. 연보라는 "Trained from scratch"다.
5. **GATED XATTN-DENSE (연보라) + LM block (파랑, 눈송이)**: 큰 파란 영역 안에서 LM block(frozen)과 gated xattn-dense(학습(training))가 1st부터 n-th까지 번갈아 쌓인다. Resampler의 출력이 화살표를 따라 각 GATED XATTN-DENSE 층으로 들어간다. 즉 **시각 토큰(visual token)은 입력 줄에 이어 붙지 않고** LM 블록 사이의 cross-attention 경로로만 들어간다.
6. **Output: text (맨 위 분홍 띠)**: LM이 다음 글 "a very serious cat."를 생성한다.

> 🎓 강의 메모 (강의) [28:01-33:50]:

- "플라밍고라는 이게 DeepMind에서 나온 모델입니다. 오른쪽 아래에 있는 게 이걸 사용할 때의 방식인데요. 이미지를 하나 넣고, 이건 매우 귀여운 강아지, 또 이미지가 나오고 '이것은'이라고 하면 '매우 심각한 고양이'라고 답이 나오기를 기대하도록 틀을 짜 놨습니다." 입력 방식을 **interleaved visual text data**라고 부른다. 이미지 하나, 텍스트 하나, 이미지 하나, 텍스트 하나 하는 식으로 "띄엄띄엄" 넣는다는 뜻이다 [28:01].
- 비전 인코더(vision encoder)는 당시 잘 되던 **NFNet**을 쓰고 "학습하지 않고 얼려 놨다" [28:01-29:30].
- **Perceiver Resampler**: "perceiver는 인식하는 애라는 뜻이고 resampler는 이 샘플링까지 같이 하는 애라는 뜻이다. 이미지의 크기가 어떻게 되든 간에 **항상 똑같은 개수의 토큰**을 내도록 되어 있다. 64 토큰이라고 써 놓았는데, 이미지 해상도가 항상 똑같은 게 들어오지 않잖아요. ..." [29:30-30:50].
- **작동 원리** (교수의 설명, 그림 대신 말로): "이미지가 인코더를 거치고 나면 패치 feature 몇 개가 됩니다. 예를 들어 7개라고 하죠. 이 토큰들을 **key, value**로 하고, **정해진 개수의 query**를 두어서 cross-attention을 하고 나면 결과가 **query 개수만큼** 나오겠죠. ..." [30:50-32:58].
- **gated cross-attention**: "게이티드 어텐션(attention) 덴스 레이어라는 걸 붙여서 LM에 집어넣었습니다. 이 논문에서도 중요하게 다루는 건데 오늘 수업 흐름상은 별로 중요하지 않아서 뺐습니다. 핑크색 부분이 학습되는 거고, 파란색 부분은 얼려 놨습니다" [32:58-33:50].
- **비디오**: "이게 원래 이미지를 위해서 나온 건데 비디오를 위해 쓴다면 그 비디오의 프레임들을 그냥 넣으면 됩니다. 이미지 크기가 어떻게 되든 상관없다고 했잖아요. ..." [33:50] (강의, 오인식 정리).

**Perceiver Resampler 상세 (논문, arXiv 2204.14198, Alayrac 외, 2022)**:

| 항목 | 내용 | 위치 |
|---|---|---|
| 비전 인코더(vision encoder) | NFNet(Normalizer-Free ResNet) **F6**. CLIP의 two-term contrastive loss로 (이미지, 글) 데이터에 **사전학습한 뒤 frozen**. 마지막 stage의 2D 격자 feature를 1D로 펼쳐 사용. 파라미터(parameter) 약 435M | 2.1절, 표 5 |
| 비디오 입력 | **1 FPS**로 프레임을 샘플링해 각각 독립적으로 인코딩하고 3D 시공간 feature 격자를 만든 뒤 **학습되는 시간 임베딩(embedding)**을 더한다. 공간 위치 임베딩(positional embedding)은 쓰지 않고 시간 임베딩만 쓴다. 이 feature를 1D로 펼쳐 Resampler에 입력 | 2.1절, A.1.1 |
| Resampler 크기 | 6층, 폭 D = 1536, head 16, squared-ReLU, key/value 차원 96. latent query **64개**. 약 194M 파라미터(parameter) | A.1.4 표 4, 표 5 |
| K/V 구성 | Perceiver나 DETR과 달리 학습된 latent에서 계산한 key/value를 **시각 feature의 key/value 뒤에 이어 붙인다**(concat). 약간 더 좋았다고 한다 | 2.1절, 그림 5 캡션 |
| 출력 개수 | latent의 개수 = 출력 토큰 수 = 64 | 2.1절 |

**shape으로 보면 (논문 + 일)**: 결론부터 말하면 입력이 얼마나 길든 출력은 늘 [64, D]다. 출력 개수가 질문하는 쪽(latent 64개)의 개수로만 정해지기 때문이다. 질문지가 64장이면 답변이 몇 시간 분량이든 정리본이 64줄인 것과 같다. 크기를 차례로 따라가 보자.

- 시각 feature X_f는 [S, D_v]다(S는 프레임 수 x 격자 칸 수로 가변).
- latent Q는 [64, D]다.
- K와 V는 [X_f의 투영 ; latent의 투영], 즉 [S + 64, D]다.
- 점수는 [64, S + 64], 출력은 [64, D]다. S가 100이든 10,000이든 출력은 [64, D]다.

 논문은 이 Perceiver 방식이 단순 MLP나 vanilla Transformer resampler보다 낫다는 ablation(표 3 vi)도 보인다. 영상의 경우 위 논문 문장("frames ... are flattened to 1D before being fed to the Perceiver Resampler")에 따르면 **프레임들의 feature를 함께 한 번 넣어 64 토큰을 얻는 것**으로 읽힌다. 교수의 "비디오가 1초든 10초든 64개"라는 말과 일치한다. (프레임마다 따로 64 토큰을 만드는지는 확인하지 않았으며 구현 세부는 확인 불가. 어느 쪽이든 "토큰 수가 입력 길이와 분리된다"는 성질은 같다. 대신 긴 영상일수록 한 토큰이 담는 정보가 희석된다. 일.)

**GATED XATTN-DENSE 상세 (논문 2.2절)**: 얼려 둔 LLM 층 사이에 끼워 넣는 "사진 참고용 층"이다. LLM(Chinchilla 계열)의 층 사이에 새로 넣는 모듈은 두 부분이다. (1) cross-attention(Q는 언어 토큰, K와 V는 Resampler의 시각 토큰(visual token)), (2) 그 뒤의 dense feed-forward. 그리고 이 새 층의 **출력에 tanh(α)를 곱해서** residual에 더한다(왜 곱하는지는 바로 아래 토이가 보여 준다). α는 층마다 학습되는 스칼라이고 **0으로 초기화**한다.

**토이 (일)**: 수도꼭지를 잠근 채 새 배관을 연결해 두고 물을 천천히 연다고 생각하면 쉽다. 게이트 α가 그 꼭지다. α = 0이면 tanh(0) = 0이라 새 층이 잔차에 0을 더한다. 즉 **학습(training) 시작 시점에는 모델 출력이 사전학습된 LM과 정확히 같다**(논문 표현). α가 학습으로 0.5가 되면 tanh(0.5) = 0.462, 2가 되면 0.964로 시각 정보가 점점 더 섞인다. 무작위로 초기화한 새 층이 처음부터 섞여 들어와 사전학습된 LM의 지식을 망가뜨리는 일을 이렇게 막는다. 논문 ablation(표 3 iii)에서 tanh gating을 빼면 전체 점수가 4.2% 떨어지고 학습이 불안정해졌다.

**어디를 학습하나 (논문 2.2절, 표 5)**:

| 구분 | 파라미터(parameter) | 학습(training)? |
|---|---|---|
| NFNet-F6 비전 인코더(vision encoder) | 435M | frozen |
| LM (Chinchilla 1.4B / 7B / 70B → Flamingo-3B / 9B / 80B) | 1.4B / 7.1B / 70B | frozen |
| Perceiver Resampler | 약 194M | 학습(training) |
| GATED XATTN-DENSE | 3B 모델 1.2B, 9B 모델 1.6B, 80B 모델 약 10B (본문은 1.4B/1.8B로 적어 표와 어긋남) | 학습(training) |

LM을 풀어서 학습하면 오히려 나빠졌다(표 3 viii: 처음부터 학습하면 -12.9%). 단, 교수가 말한 것처럼 LM은 "얼렸다고는 하지만 블록 사이에 모듈을 끼워 넣었으므로 엄밀하게는 LLM을 조금 고친 것"이다 [38:12] (강의, 3.4절 BLIP-2와 비교할 때 다시 다룬다).

**한 이미지에만 attend하는 마스크 (논문 2.3절)**: 사진 앨범에서 사진 아래에 설명을 쓸 때 바로 위 사진만 보고 쓰는 것과 같다. 글 토큰 위치 ℓ에서의 cross-attention은 **바로 앞에 나온 이미지의 시각 토큰(visual token)만** 본다. 앞의 모든 이미지를 보지 않는다. 앞쪽 이미지에 대한 의존은 LM 자체의 self-attention을 통해 간접적으로 남는다. 학습(training)에서는 시퀀스당 최대 5개 이미지를 쓰고 평가에서는 최대 32 shot을 쓴다. **왜 이렇게 하는가 (일)**: cross-attention 대상을 한 이미지로 제한하면 각 글이 "자기 바로 앞 그림"과 정렬되어 interleaved 데이터에 맞고, 이미지 개수가 늘어도 cross-attention의 K/V 길이가 일정하다.

**학습(training) 데이터 (논문 2.4절, 부록 B.1.2)**:

| 데이터 | 설명 | 혼합 가중치(weights) |
|---|---|---|
| M3W | 웹페이지 약 4,300만 개의 interleaved 이미지-글(DOM에서 이미지 위치 추출, `<image>` 태그 + `<EOC>` 토큰, 무작위 256토큰 부분열, 앞 5개 이미지) | 1.0 |
| ALIGN | 18억 개 이미지-alt-text 쌍 | 0.2 |
| LTIP | 3.12억 개 (이미지, 긴 글) 쌍 | 0.2 |
| VTP | 2,700만 개 짧은 영상(약 22초)과 문장 설명 | 0.03 |

학습(training): AdamW, 500k step, 80B 모델은 TPUv4 1536개로 15일이다. ablation에서 M3W를 빼면 17% 이상 떨어지고, 이미지-글 쌍을 빼면 9.8% 떨어진다. 즉 **interleaved 웹 문서가 few-shot 능력의 핵심**이다.

**결과와 한계 (논문)**: 16개 벤치마크에서 이전의 zero/few-shot 방법을 큰 차이로 앞서며, 32개 예시만으로 일부 과제에서 fine-tuned SOTA를 넘는다(서론은 6개, 표 1 캡션은 7개로 적어 서로 다르다). 32-shot 행 예: VQAv2 67.6, COCO CIDEr 113.8. 한계(4절): LM의 약점을 그대로 물려받는다(환각(hallucination), 긴 시퀀스 일반화, 낮은 sample efficiency).

**이 슬라이드의 요점 정리 (슬라이드 + 일)**: Flamingo = (1) frozen 비전 인코더(vision encoder), (2) **Perceiver Resampler**로 이미지 크기와 무관하게 64 토큰, (3) 시각 정보를 **입력 줄이 아니라 LM 블록 사이의 gated cross-attention**으로 주입, (4) LM 본체는 frozen. 1.3절의 두 갈래 그림에서 **왼쪽(cross-attention)** 계열이다.

#### 3.3 보강: Flamingo를 블록 하나씩, 숫자로

슬라이드 p15의 오른쪽 그림(논문 Figure 3의 일부)을 확대한다.

![p15 Flamingo 구조도 확대](figures/10_p15_crop_a.png)

*그림 3.3-1 (슬라이드 p15 확대). 범례: 눈송이 표시의 파랑 = 사전학습(pretraining) 후 **동결**(Vision Encoder, LM block), 연보라 = **처음부터 학습(training)**(Perceiver Resampler, GATED XATTN-DENSE). 아래 "Interleaved visual/text data"는 개 사진, "This is a very cute dog.", 고양이 사진, "This is" 순서의 섞인 입력이다. 사진마다 Vision Encoder -> Perceiver Resampler를 거치고, 그 출력이 오른쪽 위 파란 영역의 **각 GATED XATTN-DENSE 층**으로 화살표 두 갈래로 들어간다. "Processed text"는 `<image>` 태그가 들어간 글 줄이고, 맨 위 "Output: text"는 "a very serious cat."이다.*

논문의 원래 그림과 같이 보면 다음과 같다.

![Flamingo 논문 Fig. 3](figures/10_paper_flamingo_fig3.png)

*그림 3.3-2 (논문 2204.14198, Fig. 3). Flamingo 구조 개요. 이미지/영상 특징과 글이 섞인 입력을 받아 자유 형식 글을 출력한다.*

**이 그림을 보는 순서 (논문)**: 논문 Figure 3은 Flamingo 전체 구조다. 왼쪽 위의 범례가 먼저 중요하다. 파란색 눈송이 상자는 "Pretrained and frozen"(사전학습 후 동결), 연보라색 상자는 "Trained from scratch"(처음부터 학습)이다. 왼쪽 아래에는 강아지 사진과 고양이 사진이 각각 동결된 Vision Encoder와 Perceiver Resampler를 지난다. 오른쪽 아래 회색 상자 "Interleaved visual/text data"가 "This is a very cute dog. [고양이 사진] This is" 같은 섞인 입력이고, 그 위의 "Processed text"에서는 사진 자리에 `<image>` 태그가 들어간 문자열이 된다. 오른쪽 위의 파란 영역은 동결된 LM block(1st부터 n-th까지)이고 각 블록 아래에 새로 학습되는 GATED XATTN-DENSE가 붙어 있으며, 두 Resampler의 출력이 화살표로 이 층들에 연결된다. 맨 위 "Output: text"에서 "a very serious cat."이 나온다. 읽을 때는 시각 정보가 입력 줄에 붙지 않고 층 사이의 cross-attention 통로로만 들어간다는 점을 보자. 이것이 이후 LLaVA 계열과 가장 큰 차이다.

한 번의 forward에서 텐서가 어떻게 바뀌는지 하나의 그림으로 따라가자(Flamingo-80B의 D, 이미지 1장 가정).

![Flamingo 한 번의 forward](figures/10_diag_g1_flamingo_blocks.png)

*그림 3.3-3 (일: 직접 그린 도식, 수치는 논문). (1) 입력 이미지 [3, 320, 320] -> NFNet-F6(frozen, 약 435M) -> 마지막 stage의 2D 격자 [10, 10, D_v] -> 펼쳐 [100, D_v](프레임당). (2) 학습된 **시간** 임베딩(embedding)을 더한다(공간 위치 임베딩(positional embedding)은 없다). 영상이면 T x 100개를 한꺼번에 펼친다. (3) Perceiver Resampler(6층, D = 1536, 16 head, latent 64개, 약 194M, K, V = [시각 feature ; latent])가 입력 크기와 무관하게 **[64, 1536]**을 출력한다. (4) 글 토큰은 [L, 1]에서 [L, D]로 임베딩되어 frozen LM 블록 사이에 끼워진 GATED XATTN-DENSE에 들어가며, 각 층에서 Q = 글 상태 [L, D], K, V = 시각 토큰(visual token) [64, 1536]이다. (5) 삽입 빈도는 3B가 매 층, 9B가 4층마다, 80B가 7층마다다. 학습되는 것은 Resampler와 GATED XATTN-DENSE뿐이다.*

**블록 1: Perceiver Resampler.** 강연 녹화가 한 시간이든 열 시간이든 요약 담당자가 늘 정해진 수의 메모만 남기는 것과 같다. 입력은 프레임 수와 해상도에 따라 길이가 변하는 시각 feature 열, 출력은 항상 [64, D]다. 학습되는 64개의 질의(latent)가 시각 feature에 cross-attention으로 질문을 던져 64개의 요약을 만든다. 숫자를 보려고 작게 줄인 토이를 계산했다(일): 시각 feature 6개 f1..f6(2차원)과 latent 2개 l1 = (1.0, 0.5), l2 = (-0.5, 1.0). 논문 방식대로 K, V = [시각 feature ; latent](8개)에 질의 2개로 attention을 한다.

![Perceiver Resampler 토이 계산](figures/10_diag_g1_resampler_toy.png)

*그림 3.3-4 (일: 직접 계산). 가운데 2 x 8 attention 가중치(weights) 행렬. l1은 f1, f2(0.183, 0.196)와 자기 자신 l1(0.218)에 주목하고, l2는 f3, f4(0.178, 0.191)와 l2(0.212)에 주목한다. 행 합은 1이고 시각 feature 쪽 가중치 합은 0.692와 0.700이다. 출력 o1 = (+0.4208, +0.4439), o2 = (-0.1155, +0.6044), 잔차를 더하면 l1' = (1.4208, 0.9439), l2' = (-0.6155, 1.6044). 입력이 6개든 100개든 출력은 항상 [2, 2](실제 [64, 1536])다.*

**이 그림을 보는 순서 (일)**: 그림은 토이 크기(시각 feature 6개 f1..f6, latent 2개 l1, l2, 차원 d = 2)로 Perceiver Resampler의 한 번의 계산을 보여 준다. 왼쪽 입력은 K = V = [f1..f6 ; l1, l2](8개)와 Q = [l1, l2](2개)다. 가운데의 파란 히트맵이 2 x 8 attention 가중치로, 열 이름이 f1..f6, l1, l2이고 행 이름이 l1(query), l2(query)다. 오른쪽에는 행 합(1), "feature 쪽 가중치 합(0.692와 0.700)", 출력 o1, o2와 잔차를 더한 l1', l2'가 있다. 읽을 때 두 가지를 보자. 하나는 l1은 f1, f2에, l2는 f3, f4에 주목해 서로 다른 부분을 요약한다는 것이다. 다른 하나는 그림 한쪽의 문구대로 입력이 6개든 100개든 출력은 항상 2 x 2(실제는 64 x 1536)라는 것이다. 이 고정 길이 출력이 Resampler의 존재 이유다.

**블록 2: GATED XATTN-DENSE.**

![GATED XATTN-DENSE 한 층의 안쪽](figures/10_diag_g1_gated_layer.png)

*그림 3.3-5 (일: 직접 그린 도식). 왼쪽 열이 새로 끼운 층(학습(training)), 오른쪽 열이 원래 frozen LM 블록이다. 글 상태 Y [L, D]에서 cross-attention(Q = Y W_q [L, D], K = X W_k, V = X W_v [64, D], 점수 [L, 64], 마스크 적용)을 해 잔차 Y1 = Y + tanh(a_x) x xattn(Y, X)를 만들고, dense FFN(squared-ReLU, 은닉 4D)에 다시 tanh(a_d) 게이트를 곱한 잔차 Y2를 만든다. 그 뒤에 원래 LM 블록(causal self-attention + FFN)이 이어진다.*

두 게이트 모두 tanh(alpha)이고 alpha를 **0으로 초기화**한다. 앞의 토이대로 학습(training) 시작 시점에는 새 층의 기여가 정확히 0이고, 학습이 진행하며 게이트가 서서히 열린다. 논문은 이 게이트를 제거하면 성능이 크게 떨어진다고 보고한다(논문 ablation, 게이트 제거 시 -4.2%).

![tanh 게이트 토이](figures/10_diag_g1_tanh_gate.png)

*그림 3.3-6 (일: 직접 계산). 왼쪽: tanh(alpha) 곡선(0 -> 0.000, 0.5 -> 0.462, 2.0 -> 0.964). 가운데: y = (1.0, -0.5)에 f = (0.8, 0.6)을 게이트 alpha를 바꿔 더하면 alpha = 0은 y 그대로(1.00, -0.50), alpha = 0.5는 (1.37, -0.22), alpha = 2.0은 (1.77, 0.08). 오른쪽: alpha = 0에서도 gate의 기울기(gradient) dL/dalpha = 0.700은 0이 아니라서 **학습(training)이 시작된다**(xattn 가중치(weights) w의 기울기 dL/dw는 alpha = 0일 때 0이지만 gate가 열리면 0.313이 된다).*

**마스크: 글 토큰은 직전 이미지만 본다.** 한 줄에 이미지가 여러 장 섞일 때 글 토큰의 cross-attention 대상은 마스크로 정해진다.

![Flamingo의 이미지-글 마스크](figures/10_diag_g1_flamingo_mask.png)

*그림 3.3-7 (일: 직접 그린 도식). 입력 `<BOS> <image>1 A dog . <EOC> <image>2 A cat . <EOC>` (토이: 이미지당 시각 토큰(visual token) 3개, 실제는 64개). 왼쪽: 글 토큰(행)이 시각 토큰(열)에 거는 cross-attention 마스크. phi = 직전 `<image>`의 번호이고 phi = 1인 글은 이미지 1의 토큰 3개만, phi = 2인 글은 이미지 2의 토큰 3개만 본다(허용 30칸 / 66칸. 앞 이미지를 모두 본다면 45칸). 오른쪽: 같은 줄의 LM self-attention은 일반 causal(글 11토큰끼리 66칸)이어서 이전 이미지의 영향은 글 토큰을 거쳐 **간접적으로** 전달된다.*

**학습(training)과 사용.** 손실(loss)은 글 토큰의 다음 토큰 log-likelihood이고 이미지 토큰에는 손실이 없다. 데이터는 웹 문서(M3W), ALIGN, LTIP, 영상-글 VTP를 섞는다(논문). few-shot 사용은 프롬프트에 (이미지, 정답) 예시를 이어 붙이는 것뿐이다.

![Flamingo의 few-shot 프롬프트](figures/10_diag_g1_flamingo_fewshot.png)

*그림 3.3-8 (일: 직접 그린 도식, 논문 기반). VQA 예시 2개 + 질의 1개. 열린 답은 빔서치(beam 3)로 `<EOC>`까지 생성하고, 닫힌 답은 후보를 붙여 log-likelihood로 순위를 매긴다. 예시를 늘려도 가중치(weights) 갱신은 없다(in-context). 학습(training) 시 시퀀스당 이미지는 최대 5개였지만 평가에서는 최대 32 shot을 썼다(논문).*

**설계 선택의 의미 (Flamingo).** (1) **글이 질의, 이미지가 K, V**: 글이 층마다 "지금 내가 쓰는 말에 필요한 부분이 사진의 어디지?" 하고 사진을 다시 들여다보는 구조다. 글 은닉 상태가 층마다 질의가 되므로 같은 64개 시각 토큰(visual token)에서 읽는 부분이 글이 말하려는 내용에 따라 달라지고, 깊은 층일수록 풍부한 문맥으로 다시 읽는다. 질문/지시의 영향이 **층마다 반복**되므로 글의 영향력이 큰 구조다. (2) **64토큰 요약은 질문과 무관**: Resampler는 글을 보지 못하므로 요약은 질문이 아니라 이미지만으로 정해진다. 64개에 담기지 않은 세부는 어떤 질문으로도 되살릴 수 없다. (3) **LM 입력 줄이 짧다**: 이미지 수가 늘어도 문맥 길이와 LM의 self-attention KV cache가 늘지 않고(그림 3.2-3), 대신 층마다 cross-attention 계산이 든다. (4) **LM 동결 + tanh 게이트**: 사전학습된 글 능력은 보존되지만 LM은 "이미지를 보고 새롭게 추론하는 법"을 가중치(weights)로 배울 수 없고, 연결 층의 표현력에 의존한다. 정리하면 이 설계는 **글 능력 보존, 긴 교차 이미지 문맥, few-shot**을 강조하고 **요약 단계의 세부, 구현 단순성**을 희생한다.

![Flamingo 게이트 값 변화](figures/10_paper_flamingo_fig6.png)

*그림 3.3-9 (논문 2204.14198, Fig. 6). 학습(training) 중 층별 |tanh(gate)|의 변화(Flamingo-3B). 0에서 시작한 게이트가 층마다 다른 속도로 열리는 모습이다.*

**이 그림을 보는 순서 (논문)**: 논문 Figure 6은 Flamingo-3B를 학습하는 동안 각 층의 게이트 값 tanh(gate)의 크기가 어떻게 변하는지를 그린 선 그래프 두 장이다. 왼쪽은 "Attention tanh gain"(cross-attention 뒤의 게이트), 오른쪽은 "FFW tanh gain"(피드포워드 뒤의 게이트)이고 세로축은 0에서 1.0까지, 범례의 선 색은 층 번호(layer 1, 2, 3, ...)다. 모든 선이 0 근처에서 출발한다. 게이트가 0이면 새로 끼워 넣은 층이 아무것도 더하지 않아 모델이 동결된 원래 언어 모델과 같게 동작하고, 학습이 진행되면서 게이트가 열린다. 오른쪽 FFW 게이트는 대부분의 층에서 빠르게 1.0 가까이 올라가고, 왼쪽 attention 게이트는 층마다 훨씬 느리고 제각각으로(대략 0.2에서 0.85) 올라간다. 읽을 때 "처음에는 LM을 건드리지 않고 시각 정보를 필요한 만큼 천천히 연다"는 설계 의도와, 층마다 열리는 속도가 다르다는 사실을 확인하자.

#### 3.3 보강 2: 논문 그림 세 장

![Flamingo 논문 Fig. 4: GATED XATTN-DENSE 층](figures/10_paper_flamingo_fig4.png)

*그림 3.3-10 (논문 2204.14198, Fig. 4). GATED XATTN-DENSE 층. 캡션: LM을 시각 입력에 조건화하려고 기존의 사전학습된 **동결 LM 층 사이에 새 cross-attention 층을 삽입**한다. 이 층의 키와 값은 시각 특징(visual features)에서 얻고 질의는 언어 입력에서 얻는다. 그림 3.3-5의 내부 구조와 같다.*

**이 그림을 보는 순서 (논문)**: 그림은 왼쪽의 개요와 가운데의 확대도, 오른쪽의 코드로 이루어진다. 왼쪽 개요에서는 동결된 "LM layer" 바로 아래에 새 층 "GATED XATTN-DENSE"가 있고, 시각 입력 X가 옆에서 들어오며 언어 입력 Y가 아래에서 올라온다. 가운데 확대도는 이 층의 안쪽이며 아래에서 위로 읽는다. 맨 아래가 cross attention으로 K = V = [X](시각), Q = [Y](언어)이고 그 출력에 "tanh gating"을 곱해 더한다. 그 위에 tanh gating이 붙은 FFW가 있고, 그다음 위쪽에 눈송이 표시의 동결된 self attention과 FFW(원래 LM의 층)가 이어진다. 오른쪽 코드는 같은 일을 y = y + tanh(alpha_xattn) * attention(q=y, kv=x)와 y = y + tanh(alpha_dense) * ffw(y)로 쓰며, 주석이 "init at 0"이라고 밝힌다. 읽을 때는 새로 학습하는 부분이 연보라 상자(cross attention과 FFW와 두 게이트)뿐이고 원래 LM의 self attention과 FFW는 그대로 동결이라는 점을 확인하자.

![Flamingo 논문 Fig. 5: Perceiver Resampler](figures/10_paper_flamingo_fig5.png)

*그림 3.3-11 (논문 2204.14198, Fig. 5). Perceiver Resampler 모듈. 캡션: 가변 크기의 시공간 시각 특징(visual features) 격자를 입력 이미지 해상도나 영상 프레임 수와 **무관한 고정 개수**의 출력 토큰(그림에서는 5개)으로 바꾼다. 학습되는 latent가 시각 특징과 이어 붙은 K, V에 cross-attention을 한다.*

**이 그림을 보는 순서 (논문)**: 그림은 왼쪽 아래에서 시작해 위로 읽는다. 아래의 세 장의 프레임이 각각 Vision Encoder를 지나 패치 특징 격자가 되고, 프레임마다 시간 임베딩 t = 0, 1, 2가 더해진다(공간 위치 임베딩은 없고 시간만 더한다). 이 세 격자를 "flatten"으로 한 줄로 펴면 X_f가 된다. 오른쪽 아래의 "Learned latent queries"(그림에서는 5개의 연보라 칸)가 X다. 위쪽의 Perceiver Resampler 상자 안에서 Attention의 K = V = [X_f, X], Q = [X]로 latent가 시각 특징에 질문을 던지고, 그 위의 FFW가 이어지며 이 블록이 num_layers번 반복된다. 맨 위 화살표가 출력으로 latent 개수와 같은 5개(실제 모델은 64개)다. 오른쪽 코드는 x_f = x_f + time_embeddings, flatten, attention(q=x, kv=concat([x_f, x])), ffw 순서로 같은 일을 적는다. 읽을 때 입력 길이(프레임 수 x 패치 수)가 달라져도 출력은 latent 개수로 고정된다는 점과, 이 모듈이 질문 글을 전혀 보지 않는다는 점을 확인하자.

![Flamingo 논문 Fig. 7: interleaved 입력 처리](figures/10_paper_flamingo_fig7.png)

*그림 3.3-12 (논문 2204.14198, Fig. 7). 이미지와 글이 섞인 입력의 처리. 웹 문서처럼 글 사이에 이미지가 끼어 있으면 먼저 이미지 위치에 `<image>` 태그를, 구간 끝에 `<EOC>` 같은 특수 토큰을 넣어 글을 처리하고, 이미지는 별도로 인코딩해 각 글 토큰이 마스크로 직전 이미지만 보게 한다. 그림 3.3-7의 마스크가 이것이다.*

**이 그림을 보는 순서 (논문)**: 그림은 왼쪽에서 오른쪽으로, 아래에서 위로 읽는다. 왼쪽 "Input webpage"는 "Cute pics of my pets!", 강아지 사진과 "My puppy sitting in the grass.", 고양이 사진과 "My cat looking very dignified."로 된 웹 문서다. 아래쪽에서 이 문서가 `<BOS>` ... `<image>` ... `<EOC>`가 들어간 "Processed text"로 바뀌고 tokenization을 거쳐 글 토큰 줄이 된다. 오른쪽에서는 Image 1과 Image 2가 각각 Vision Encoder와 Perceiver Resampler를 지나 시각 토큰이 된다(K = V = [X]). 글 토큰 줄 바로 위의 숫자 0, 1, 2는 각 글 토큰이 보는 이미지 번호(직전 이미지)다. 맨 위의 "Masked cross attention" 격자에서 진한 파란 영역이 허용된 칸으로, 0번 토큰은 이미지를 보지 못하고 1번 토큰은 이미지 1만, 2번 토큰은 이미지 2만 본다. 읽을 때 이 마스크가 여러 장의 이미지가 섞인 입력에서도 각 글이 자기 직전 이미지에만 조건화되게 한다는 점을 확인하자.

#### 스스로 점검 (3.3)

1. Q. Perceiver Resampler의 출력 개수를 정하는 것은? A. 학습되는 latent query의 개수(64). 입력 feature 수와 무관.
2. Q. gated cross-attention의 gate는 왜 0으로 시작하나? A. tanh(0) = 0이라 학습(training) 시작 시 모델이 사전학습(pretraining) LM과 똑같이 동작해 지식을 보호한다(논문: 제거하면 -4.2%, 불안정).
3. Q. Flamingo의 학습(training)/freeze 구분은? A. frozen = NFNet-F6와 Chinchilla LM. 학습 = Resampler와 gated xattn-dense 층.
4. Q. 글 토큰은 어떤 이미지를 cross-attend하나? A. 바로 앞에 나온 이미지의 시각 토큰(visual token)만(논문 2.3절).
5. Q. 교수가 비디오에 대해 한 말은? A. 비디오의 프레임들을 그냥 넣으면 되고, 길이가 달라도 Resampler가 항상 64개로 만들기 때문에 유연하다.

### 3.4 BLIP-2와 Q-Former (p16)

![p16 BLIP-2: Q-Former. 위 글: 32 learned queries / Bridge frozen image encoder and frozen LLM. 그림: 왼쪽 점선 상자 Vision-and-Language Representation Learning(Image Encoder(눈송이) → Q-Former(Querying Transformer) ← Queries, Text), 오른쪽 점선 상자 Vision-to-Language Generative Learning(Q-Former 출력 → Large Language Model(눈송이) → 노을 사진 + "Write a romantic message that goes along this photo." → "Love is like a sunset, ..."). 아래 글: Stage 1: representation learning / ITC, ITM, ITG losses / Stage 2: generative learning / Queries → soft prompts for LLM](figures/10_p16.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "BLIP-2: Q-Former". 위쪽 두 줄: **32 learned queries**, **Bridge frozen image encoder and frozen LLM**. 아래쪽 두 단계: **Stage 1: representation learning** (ITC, ITM, ITG losses), **Stage 2: generative learning** (Queries → soft prompts for LLM).

**입력과 출력 (논문, arXiv 2301.12597, Li 외, 2023)**: 입력은 이미지 한 장과 (선택적) 글 지시이고 출력은 글이다. Flamingo와의 큰 차이는 **이미지 인코더(image encoder)와 LLM을 둘 다 완전히 frozen**으로 두고 그 사이의 작은 Q-Former(Querying Transformer)만 학습한다는 점이다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지):

1. **Image Encoder (왼쪽 파란 사다리꼴, 눈송이)**: frozen 비전 인코더(vision encoder). 눈송이 기호가 "학습(training) 안 함"이다.
2. **Queries (Q-Former 아래의 색색 작은 칸들)**: 학습되는 **32개**의 query 벡터. Q-Former 아래에서 위로 들어간다.
3. **Text (Q-Former 아래 오른쪽)**: Stage 1에서 query와 함께 입력되는 텍스트.
4. **Q-Former (노란 상자, Querying Transformer)**: 가운데의 **유일한 학습(training) 대상**. query가 이미지 feature에 cross-attention해서 32개의 출력 벡터를 만든다.
5. **왼쪽 패널 이름 "Vision-and-Language Representation Learning"**: Stage 1에 해당. 아래 문구 "Bootstrapping Pre-trained Image Models"는 사전학습된 이미지 모델을 활용한다는 뜻이다.
6. **LLM (오른쪽 파란 사다리꼴, 눈송이)**: frozen LLM. Q-Former의 출력이 LLM 앞에 붙는 **soft prompt**로 들어간다.
7. **오른쪽 패널 이름 "Vision-to-Language Generative Learning"**: Stage 2에 해당. 아래 문구 "Bootstrapping Pre-trained Large Language Models (LLMs)". 예시 입력은 노을 사진 + "Write a romantic message that goes along this photo.", 출력은 "Love is like a sunset, it's hard to see it coming but when it does it's so beautiful."이다.

**Q-Former 내부 (논문 3.1절)**: 이미지를 보는 쪽과 글을 읽는 쪽이 한 몸에 들어 있는 부품이다. Q-Former는 **self-attention을 공유하는 두 Transformer 부분**으로 이루어진다. (1) **image transformer**: 학습되는 query 벡터 32개를 처리하고 frozen 이미지 feature와 cross-attention한다. (2) **text transformer**: 글 인코더/디코더로 동작한다. 두 부분이 같은 self-attention 층을 공유한다. cross-attention 층은 **한 블록 걸러 하나씩 삽입**한다. 초기화는 **BERT-base의 사전학습(pretraining) 가중치(weights)**로 하고 cross-attention 층은 무작위 초기화한다. 전체 **188M 파라미터(parameter)**이고 query도 모델 파라미터로 센다. query는 32개, 각각 768차원이다.

**텐서 모양 (논문 + 일)**: 결론부터, 이미지 한 장의 정보가 257칸에서 32칸으로 줄어 LLM에 넘어간다. 출력 표현 Z의 크기는 **32 x 768**이다. 논문은 이것이 frozen 이미지 feature(예: ViT-L/14의 **257 x 1024**)보다 훨씬 작다고 적는다(257 = 256 패치 + CLS). 값의 개수로 보면 257 x 1024 = 263,168개가 32 x 768 = 24,576개로 줄어 약 10.7분의 1이다. 토큰 수로 보면 257개가 32개로 줄어 약 8배 압축이다(일 계산).

**Stage 1: 표현 학습(training), 같은 파라미터(parameter)에 세 손실(loss) (논문 3.2절)**: 슬라이드에는 이름만 있고 교수가 약어를 풀어 주었다. "ITC, ITM, ITG에서 IT는 다 image-text이고, C는 contrastive, M은 matching, G는 generation입니다" [35:50] (강의). 세 손실은 **같은 Q-Former 파라미터를 서로 다른 attention mask로** 쓴다.

| 손실(loss) | 하는 일 | self-attention mask (논문) |
|---|---|---|
| **ITC** (Image-Text Contrastive) | query 출력 Z와 글의 [CLS] 임베딩(embedding) t의 유사도를 높인다. **각 query 출력과 t의 유사도를 구해 가장 높은 것**을 쓴다. 같은 배치 안 negative를 쓴다(momentum queue는 쓰지 않음) | **uni-modal**: query와 글이 서로를 **못 본다** |
| **ITM** (Image-Text Matching) | 이 (이미지, 글)이 맞는 쌍인지 이진 분류. 각 query 출력을 2-class 선형 분류기에 넣고 **query 전체의 logit 평균**이 매칭 점수. hard negative mining 사용 | **bi-directional**: query와 글이 서로 모두 본다 |
| **ITG** (Image-grounded Text Generation) | 이미지가 주어졌을 때 캡션을 생성(글 토큰을 한 개씩 맞힘). [CLS]를 [DEC]로 바꿈 | **multimodal causal** (UniLM 방식): query끼리는 서로 보되 글은 못 보고, **각 글 토큰은 모든 query와 자기 앞 글 토큰**을 볼 수 있다 |

**mask 토이 (일)**: query 2개(Q1, Q2)와 글 토큰 3개(T1, T2, T3)가 있다고 하자. 1은 "행이 열을 볼 수 있다"이다.

```
 ITC (uni-modal)            ITM (bi-directional)        ITG (multimodal causal)
      Q1 Q2 T1 T2 T3             Q1 Q2 T1 T2 T3              Q1 Q2 T1 T2 T3
 Q1    1  1  0  0  0        Q1    1  1  1  1  1         Q1    1  1  0  0  0
 Q2    1  1  0  0  0        Q2    1  1  1  1  1         Q2    1  1  0  0  0
 T1    0  0  1  1  1        T1    1  1  1  1  1         T1    1  1  1  0  0
 T2    0  0  1  1  1        T2    1  1  1  1  1         T2    1  1  1  1  0
 T3    0  0  1  1  1        T3    1  1  1  1  1         T3    1  1  1  1  1
 허용 칸 13개                허용 칸 25개                 허용 칸 16개
```

마스크는 "누가 누구를 볼 수 있는가"를 정하는 규칙이고, 같은 부품에 마스크만 바꾸면 세 가지 다른 일을 시킬 수 있다. ITC는 query와 글이 따로 계산되므로 **둘 사이의 정보 누설이 없어** 유사도를 안전하게 비교할 수 있다. ITM은 서로를 다 보게 해서 "정말 맞는 쌍인가"를 세밀하게 판단한다. ITG는 글 토큰이 query(이미지 정보)를 볼 수 있어야 캡션을 만들 수 있고, 미래 글 토큰은 못 봐야 하므로 causal이다. ITG에서 **query는 글을 보지 못한다**는 점이 중요하다. 그래야 query가 **이미지에서 "글을 쓰는 데 필요한 정보"를 스스로 뽑아내는** 병목이 된다. 논문 ablation(표 6)에서 ITC + ITM으로 COCO retrieval을 보면 이미지→글 R@1 84.5, 글→이미지 R@1 67.2이고, ITG를 더하면 85.4와 68.3으로 오른다(논문).

**Stage 2: 생성 학습(training) (논문 3.3절)**: 1단계가 만든 32개 요약을 LLM이 읽을 수 있는 모양으로 바꿔 입력 앞에 붙이는 단계다. Q-Former의 출력 Z (32 x 768)를 **완전연결(FC) 층 하나로 LLM의 글 임베딩(embedding) 차원에 선형 투영**하고, 그것을 입력 글 임베딩 **앞에 이어 붙인다**. 이렇게 이어 붙인 벡터가 **soft visual prompt**로 기능한다. 교수도 같은 말을 했다. "LLM은 원래 이미지 인코더나 Q-Former 없이 그냥 학습시킨 애잖아요. 역시 왼쪽에 있는 애들과 스페이스가 맞을 리가 없으니까 리니어 레이어를 붙여서 LLM 입력으로 차원을 맞춘 거죠" [35:50-37:32] (강의, 오인식 정리). 두 종류의 LLM을 시험했다. 디코더형 **OPT**는 language modeling loss, 인코더-디코더형 **FlanT5**는 prefix LM loss(접두 글과 시각 표현을 인코더에, 접미 글을 디코더 목표로)다. 이 단계에서 **frozen은 이미지 인코더(image encoder)와 LLM**, **학습은 Q-Former(와 FC)** 뿐이다.

**soft prompt란 (일)**: LLM의 원고 맨 앞에 "이 그림은 이런 내용"이라는 쪽지를 끼워 두는 것과 같다. 쪽지는 단어 사전에 있는 토큰이 아니라 학습(training)으로 얻은 **연속 벡터**를 입력에 직접 끼워 넣은 것이다. 글자로 읽을 수는 없지만 LLM에게는 "앞에 붙은 맥락"으로 작용한다.

**왜 두 단계로 나누나 (논문 + 일)**: 통역사를 키울 때 먼저 그림 내용을 말로 옮기는 법을 익히게 하고, 그다음에 특정 상대(LLM)에게 맞춰 말하게 하는 것과 같다. Stage 1은 "이미지에서 글과 관련된 정보를 뽑아내는 능력"을 먼저 만든다(ITC/ITM/ITG). 논문 ablation(그림 5)은 **Stage 1을 건너뛰면 OPT에서 catastrophic forgetting이 생긴다**고 보고하고, Stage 1이 없는 BLIP-2는 Flamingo의 Perceiver Resampler와 닮았다고 비교한다. Stage 2는 이 뽑아낸 정보를 LLM이 소화할 형태로 맞춘다.

**이미지 인코더(image encoder)와 데이터 (논문)**:

- 이미지 인코더(image encoder): **CLIP ViT-L/14** 또는 **EVA-CLIP ViT-g/14**. **마지막 층을 제거하고 끝에서 두 번째 층의 feature**를 쓴다(3.3절).
- 데이터: **1.29억 장**의 이미지(COCO, Visual Genome, CC3M, CC12M, SBU, 그리고 LAION400M에서 1.15억 장). **CapFilt**는 원래 웹 캡션과 모델이 새로 쓴 캡션을 겨루게 해 더 맞는 것을 남기는 방법이다. 순서는 이렇다. BLIP-large가 이미지마다 캡션 10개를 만들고, CLIP ViT-L/14 유사도로 원래 웹 캡션과 함께 순위를 매겨 **상위 2개**를 남기고 매 학습(training) step에서 하나를 무작위로 쓴다.
- 학습(training): Stage 1은 25만 step, Stage 2는 8만 step. 가장 큰 모델도 16개 A100(40G) 한 대 서버에서 Stage 1 6일 미만, Stage 2 3일 미만. 이미지 해상도 224 x 224.

**결과 (논문)**: 표 1에서 학습되는 파라미터(parameter)는 BLIP-2가 **188M**, Flamingo80B가 **10.2B**다. 그런데도 zero-shot VQAv2(test-dev)에서 BLIP-2는 **65.0**, Flamingo80B는 **56.3**이다. Abstract는 "Flamingo80B를 zero-shot VQAv2에서 8.7% 앞서면서 학습(training) 파라미터는 54배 적다"고 쓴다. (표 2는 가장 큰 모델의 학습 파라미터를 103M-108M으로 적어 표 1의 188M과 서로 다르다. 논문 본문에서 둘이 조정되어 있지 않다.) OK-VQA에서는 Flamingo80B가 앞선다. 논문은 70B Chinchilla가 11B FlanT5-XXL보다 세계 지식이 많기 때문이라고 가설을 세운다.

**한계 (논문 5절)**: (1) **in-context 학습(training)의 효과가 없다**. LLM에 in-context VQA 예시를 주어도 VQA 성능이 오르지 않았다. 논문은 사전학습(pretraining) 데이터의 샘플이 **이미지-글 쌍 하나**뿐이어서 interleaved 능력이 없기 때문이라고 본다. Flamingo가 interleaved 웹 문서 M3W로 학습했던 것과 대조된다. (2) LLM의 부정확한 지식, 잘못된 추론(inference) 경로, 새 이미지 내용에 대한 최신 정보 부족으로 틀릴 수 있다. (3) LLM의 위험(공격적 표현, 사회적 편향, 개인정보 유출)을 그대로 물려받는다.

> 🎓 강의 메모 (강의) [34:31-39:00]:

- "블립투(녹취 '블랙 2')는 되게 많이 쓰였는데 지금은 조금 덜 쓰이는 것 같아요. 되게 중요한데, 얘도 이미지 인코더(image encoder) 부분과 LLM 부분을 둘 다 프리즈해 놓은 앱니다. ..." [34:31].
- 점선 좌우가 "Stage 1, Stage 2"이고 **나눠서 학습하는 방식**이다. 첫 번째는 representation learning이고 query와 함께 텍스트가 들어간다 [34:31-35:50].
- 예시 그림에 대해: "'Write a romantic message...'가 나오는데, 처음 봤을 때 약간 **원자폭탄 터진 건가** 했는데 노을 이미지더라고요" [37:32] (강의, 오인식 정리).
- Stage 1과 Stage 2를 이어 학습하되 "여전히 **LLM 부분을 학습하는 게 아니라 Q-Former 부분이 바뀌어서 알아서** 되도록" 한다 [37:32-38:12].
- **Flamingo와의 대조**: "처음 두 개를 대조해 보면 이미지 인코더(image encoder)와 LLM 부분을 얼려 놓는다는 건 똑같은데, Flamingo에서는 LLM을 가만히 두는 게 아니고 LLM의 여러 블록들 사이에다가 뭔가를 끼워 넣었습니다. ..." [38:12-39:00] (강의, 오인식 정리).

**Resampler와 Q-Former 비교 (교수: "동작이 되게 비슷")**: 둘 다 **learned query + cross-attention으로 고정 개수 토큰**을 만든다. 차이는 다음과 같다.

| 항목 | Perceiver Resampler (Flamingo) | Q-Former (BLIP-2) |
|---|---|---|
| query 수 | 64 | 32 |
| 시각 토큰(visual token)이 가는 곳 | LLM 블록 사이의 gated cross-attention(경로) | LLM 입력 앞의 soft prompt(입력 줄) |
| 학습(training) | 6층 Resampler(약 194M)를 Flamingo 전체와 함께 | BERT-base 초기화 Q-Former(188M)를 2단계로 |
| 사전학습(pretraining) 손실(loss) | 언어 모델링 손실(전체 모델과 함께) | ITC, ITM, ITG를 먼저, 그다음 LM 손실 |
| K/V 구성 | 시각 feature에 latent를 이어 붙임 | 시각 feature만(cross-attention 층 별도) |
| LLM 처리 | frozen이지만 층 사이에 새 모듈 삽입 | 완전 frozen (입력 앞에 붙임) |

**자주 하는 혼동**: "Q-Former는 Q&A 모델인가?" 아니다. Q는 Querying(질문하는)이다. query 벡터들이 이미지를 "조회(query)"해서 정보를 가져온다는 뜻의 이름이다. 또한 BLIP-2의 query와 사용자의 질문(text query)은 다른 것이다. 전자는 학습되는 벡터 32개, 후자는 사용자가 쓴 문장이다.

#### 3.4 보강: Q-Former를 블록 하나씩, 두 단계로

슬라이드 p16의 가운데 그림(논문 Figure 1)을 확대한다.

![p16 BLIP-2 구조도 확대](figures/10_p16_crop_a.png)

*그림 3.4-1 (슬라이드 p16 확대). 왼쪽 점선 상자 "Vision-and-Language Representation Learning": 동결된 **Image Encoder**(눈송이)와 가운데 **Q-Former**(Querying Transformer)가 연결되고, Q-Former에는 학습되는 **Queries**(작은 색 칸들)와 **Text**가 아래에서 들어온다. 이름은 "Bootstrapping Pre-trained Image Models". 오른쪽 점선 상자 "Vision-to-Language Generative Learning": Q-Former 출력이 동결된 **Large Language Model**로 들어가 "Write a romantic message that goes along this photo."에 대한 답("Love is like a sunset ...")을 만든다. 이름은 "Bootstrapping Pre-trained LLMs".*

![BLIP-2 논문 Fig. 2](figures/10_paper_blip2_fig2.png)

*그림 3.4-2 (논문 2301.12597, Fig. 2). 1단계의 Q-Former 구조와 세 가지 목적(ITC, ITM, ITG). 왼쪽이 구조, 오른쪽이 각 목적에 맞는 self-attention 마스크다.*

**이 그림을 보는 순서 (논문)**: 그림은 두 부분이다. 왼쪽은 Q-Former의 구조다. 동결된 Image Encoder의 출력이 오른쪽(화살표 "for every other block")으로 들어와 왼쪽 하위 모듈의 Cross Attention에 연결된다. 왼쪽 하위 모듈은 아래에서 위로 Self Attention, Cross Attention, Feed Forward 순서이고 아래에 Learned Queries가 입력된다. 오른쪽 하위 모듈은 Self Attention과 Feed Forward이며 아래에 Input Text("a cat wearing sunglasses")가 들어간다. 두 Self Attention은 서로 층을 공유하고, 그 사이의 "Attention Masking" 화살표 위에 bidirectional, multimodal causal, uni-modal이라는 세 가지 마스크 이름이 있다. 위쪽 상자 Image-Text Matching, Image-Text Contrastive Learning, Image-Grounded Text Generation이 세 학습 목적이다. 오른쪽에는 Q(query 위치)와 T(글 위치)로 이루어진 4 x 4 격자 세 개가 있고 회색이 masked, 흰색이 unmasked이다. 읽을 때 같은 모듈이 마스크만 바꿔 세 가지 일을 한다는 점을 보자. 바로 아래의 직접 그린 5 x 5 토이가 같은 마스크를 숫자로 보여 준다.

**블록 구조와 모양.**

![Q-Former 구조와 한 번의 계산](figures/10_diag_g1_qformer_blocks.png)

*그림 3.4-3 (일: 직접 그린 도식, 수치는 논문). 이미지 [3, 224, 224] -> ViT-g/14(동결, 마지막 층을 제거하고 끝에서 두 번째 층의 출력) -> 이미지 feature [257, 1408](16 x 16 패치 + CLS). Q-Former(BERT-base로 초기화, 12블록)는 학습되는 query [32, 768]과(1단계에서는) 글 [L, 768]을 같은 self-attention 가중치(weights)로 처리하고, 두 블록마다 한 번 query만 cross-attention(Q = query [32, 768], K, V = 이미지 feature [257, 768 투영])으로 이미지를 읽는다. FFN은 query용과 글용이 따로다. 출력 Z [32, 768]이 "이미지의 32개 요약"이다. 크기 비교: 257 x 1408 = 361,856개 값을 32 x 768 = 24,576개 값으로 줄이므로 약 14.7분의 1이고 토큰 수는 257에서 32로 약 8분의 1이다.*

**세 가지 마스크.** 1단계는 같은 Q-Former에 마스크만 바꿔 세 가지 손실(loss)을 동시에 푼다(ITC: 이미지-글 대조, ITM: 짝 맞는지 이진 분류, ITG: 이미지 조건 글 생성).

![Q-Former의 세 가지 self-attention 마스크](figures/10_diag_g1_qformer_masks.png)

*그림 3.4-4 (일: 직접 그린 도식). query 2개 + 글 3토큰의 토이(5 x 5). ITC(uni-modal mask)는 query끼리, 글끼리만 보고 서로는 못 본다(허용 13/25): 둘이 서로를 보면 정답을 훔쳐볼 수 있기 때문이다. ITM(bi-directional)은 전부 본다(25/25): 짝 판정에는 모든 상호작용이 필요하다. ITG(multimodal causal)는 query는 query만, 글은 모든 query와 자기 앞의 글만 본다(16/25): 글을 만들 때 이미지 정보는 query를 통해서만 전달된다.*

**이 그림을 보는 순서 (일)**: 5 x 5 격자 세 개가 나란히 있다. 행과 열의 이름은 Q1, Q2(query), T1, T2, T3(글 토큰)이고 행은 보는 쪽, 열은 보이는 쪽, 초록 칸은 허용(1)이다. 왼쪽 ITC는 query끼리, 글끼리만 보고 서로를 못 본다(허용 13칸). 가운데 ITM은 25칸 전부 허용이다. 오른쪽 ITG는 query는 query만 보고, 글은 모든 query와 자기 앞의 글만 본다(16칸). 각 격자 아래에 "허용 칸 / 25" 표기가 있다. 읽을 때 한 가지 질문을 던지면 된다. 왜 각 목적에서 이 마스크가 필요한가. ITC에서는 둘이 서로를 보면 정답을 훔쳐볼 수 있고, ITM은 짝 판정에 모든 상호작용이 필요하며, ITG에서는 글을 만들 때 이미지 정보가 query를 통해서만 전달되어야 한다.

**2단계: LLM에 붙이기.**

![BLIP-2 2단계 입력 줄](figures/10_diag_g1_blip2_stage2.png)

*그림 3.4-5 (일: 직접 그린 도식). (a) 디코더형 LLM(OPT): Q-Former 출력 Z [32, 768]을 FC(768 -> d_LLM, OPT-2.7B는 2560, OPT-6.7B는 4096)로 바꿔 soft prompt p1..p32로 글 앞에 붙인다. 손실(loss)은 정답 글 토큰에만 있다. 각 칸은 앞쪽 칸만 보므로 글은 soft prompt를 볼 수 있지만 soft prompt는 질문을 못 본다. (b) 인코더-디코더형 LLM(FlanT5): soft prompt와 prefix text를 인코더(양방향)에 넣고 suffix text를 디코더로 만든다(prefix 언어 모델링 손실). FC 출력 차원이 달라질 뿐 ViT, Q-Former, FC는 둘 다 같다.*

**이 그림을 보는 순서 (일)**: 그림은 위아래 두 부분이다. 위 (a)는 디코더형 LLM(OPT)이다. Q-Former 출력 Z [32, 768]을 선형 층 FC(768 -> d_LLM, OPT-2.7B는 2560, OPT-6.7B는 4096)로 바꾸어 32개의 soft prompt로 글 앞에 붙인다. 입력 줄은 [32 + 프롬프트 + 정답, d_LLM]이고 soft prompt와 프롬프트 칸에는 손실이 없고 정답 글 칸에만 다음 토큰 손실이 걸린다. 각 칸이 앞쪽만 본다는 설명도 적혀 있다. 아래 (b)는 인코더-디코더형(FlanT5)으로, soft prompt와 prefix text가 양방향 인코더로 들어가고 디코더가 suffix text를 만든다(prefix 언어 모델링 손실). 읽을 때 두 점을 보자. LLM은 두 경우 모두 동결이다. 그리고 soft prompt는 질문을 못 보므로 32개 요약은 질문과 무관하게 같다.

![BLIP-2 논문 Fig. 3](figures/10_paper_blip2_fig3.png)

*그림 3.4-6 (논문 2301.12597, Fig. 3). 2단계 생성 사전학습(pretraining). 위: 디코더형(OPT), 아래: 인코더-디코더형(FlanT5). 완전한 그림은 FC가 Q-Former 출력을 LLM 입력 차원에 맞추는 것을 보여 준다.*

**이 그림을 보는 순서 (논문)**: 논문 Figure 3은 2단계 생성 사전학습의 구조를 위아래 두 줄로 보여 준다. 위 줄은 "Bootstrapping from a Decoder-based Large Language Model (e.g. OPT)"이다. 왼쪽의 안경 쓴 고양이 사진이 눈송이 표시의 Image Encoder를 지나 Q-Former로 들어가고(아래에서 Learned Queries가 함께 들어간다), Q-Former 출력(색 칸 묶음)이 Fully Connected를 지나 LLM Decoder의 입력으로 붙는다. LLM Decoder도 눈송이(동결)이며 출력 글은 "a cat wearing sunglasses"다. 아래 줄은 "Encoder-Decoder-based LLM"이다. 같은 구성에서 LLM Encoder와 LLM Decoder가 둘 다 동결이고 출력 글이 앞부분을 제외한 "Suffix Text: wearing sunglasses"다. 읽을 때는 Image Encoder와 LLM이 얼어 있고 Q-Former와 Fully Connected만 학습한다는 점, 그리고 FC가 Q-Former 출력의 차원을 LLM 입력 차원에 맞춘다는 점을 보자. 앞의 직접 그린 도식이 같은 내용을 텐서 모양으로 쓴 것이므로 대응시켜 읽자.

![BLIP-2 논문 Fig. 5: 표현 학습의 효과](figures/10_paper_blip2_fig5_fix.png)

*그림 3.4-7 (논문 2301.12597, Fig. 5). 1단계 표현 학습(training)의 효과. 1단계를 생략하면 Q-Former가 모달리티 간극을 메우지 못해 제로샷 VQA 성능이 크게 낮아진다. 두 단계를 나눈 이유를 보여 주는 ablation이다.*

**이 그림을 보는 순서 (논문)**: 이 이미지는 논문 Figure 5로 다시 잘라 낸 것이다(처음 잘라 둔 그림은 인접한 표 Table 3 부분이 들어가 있어 이 그림으로 바꾸었다). 같은 모양의 선 그래프가 두 장 있다. 왼쪽은 BLIP-2 ViT-G OPT6.7B, 오른쪽은 BLIP-2 ViT-G FlanT5-XL이고, 가로축은 2단계 학습의 반복 횟수(16k에서 80k iterations), 세로축은 제로샷 VQAv2 정확도다. 빨간 선은 "w/ representation learning"(1단계 표현 학습을 한 경우), 파란 선은 "w/o representation learning"(1단계를 생략한 경우)이다. 왼쪽 OPT에서는 빨간 선이 약 52에서 54로 오르는 반면 파란 선은 약 29에서 15 근처로 오히려 떨어진다. 오른쪽 FlanT5에서도 빨간 선이 약 59에서 63, 파란 선이 약 39에서 44로 격차가 20포인트 안팎으로 유지된다. 읽을 때 두 모델 모두에서 두 선이 만나지 않는다는 점, 즉 학습을 더 오래 해도 1단계 생략의 손해가 메워지지 않는다는 점을 보자. 이것이 BLIP-2가 두 단계로 나눈 이유다.

![BLIP-2 논문 Fig. 7: VQA 미세조정](figures/10_paper_blip2_fig7.png)

*그림 3.4-8 (논문 2301.12597, Fig. 7). VQA 미세조정(fine-tuning) 구조: LLM이 Q-Former 출력과 질문을 입력으로 받아 답을 내고, **질문을 Q-Former에도 조건으로 준다**. 그래서 추출되는 이미지 특징이 질문과 더 관련 있게 된다. 사전학습(pretraining)/제로샷 설정과 다른 점이다.*

**이 그림을 보는 순서 (논문)**: 그림은 위에서 아래로 읽는다. 왼쪽 "Input Image"(안경을 쓴 고양이)가 눈송이 표시의 동결된 Image Encoder를 지난다. 오른쪽 위에는 두 입력이 나란히 있다. "Queries"(색 칸들, 학습되는 query)와 "Question"("What is the cat wearing?")이다. 둘 모두 Q-Former로 들어간다. Q-Former의 출력은 Fully Connected 층을 지나 다시 색 칸들(시각 토큰)이 되고, 같은 질문이 한 번 더 아래쪽에서 동결된 LLM의 입력으로 들어가 답 "sunglasses"를 낸다. 이 그림의 요점은 질문이 두 곳, 곧 Q-Former와 LLM에 모두 들어간다는 점이다. 사전학습과 제로샷에서는 Q-Former가 이미지만 보고 32개 요약을 만들지만, 여기서는 질문도 함께 보고 이미지에서 질문과 관련된 특징을 뽑는다. 읽을 때 Fig. 3과 비교해 Q-Former에 글이 추가된 것이 유일한 차이임을 확인하자.

![InstructBLIP 논문 Fig. 3](figures/10_paper_instructblip_fig3.png)

*그림 3.4-9 (논문 2305.06500, Fig. 3). InstructBLIP 구조. Q-Former가 지시문을 함께 받아 **지시 인식(instruction-aware)** 시각 특징(visual features)을 뽑고 그것을 동결된 LLM에 soft prompt로 준다. BLIP-2의 질문 비의존 병목을 완화한 후속 연구다.*

**설계 선택의 의미 (BLIP-2).** (1) **32개의 질의가 이미지를 압축**: 사진에 어떤 질문이 오든 같은 32토큰 메모만 보고 답해야 한다. 질문과 무관한 압축이므로(사전학습(pretraining)/제로샷) 질문이 필요로 하는 세부가 32토큰에 이미 담겨 있어야 한다. 요약이 짧은 이유는 LLM 문맥과 계산을 아끼기 위해서이고, 대가가 세부(작은 글자, 정확한 위치, 개수)다. (2) **두 모델을 모두 동결**: 학습(training) 비용이 매우 작다(Q-Former 약 188M만 학습, 논문 수치). 대신 LLM이 시각 입력을 "자기 방식으로" 다시 배울 수 없어 in-context 학습(여러 이미지 섞기)이 Flamingo보다 약하다는 한계를 논문 스스로 적는다. (3) **1단계의 의미**: 1단계는 "질문 없는 이미지 이해(대조, 매칭, 캡션)"로 Q-Former가 글과 정렬된 요약을 만들게 해 준다. 2단계는 그 요약을 LLM의 입력 공간으로 번역한다. 이 둘을 나눈 것이 Fig. 5의 ablation이 보여 주는 BLIP-2의 핵심 설계다. (4) **질문 조건화는 선택 사항**: VQA 미세조정(fine-tuning)과 InstructBLIP이 보여 주듯, 요약 단계에 질문을 넣으면 같은 32토큰으로도 더 관련 있는 부분을 담을 수 있지만 이미지 표현을 질문과 독립적으로 캐시하는 이점은 잃는다.

#### 3.1-3.4 정리: 네 가지 선택이 만든 차이

| 항목 | Flamingo | BLIP-2 | (다음 절) LLaVA |
|---|---|---|---|
| 눈 | NFNet-F6 (frozen) | ViT-g/14 (frozen) | CLIP ViT-L/14 (frozen) |
| connector | Perceiver Resampler (64 latent) + gated xattn-dense | Q-Former (32 query) + FC | 선형/MLP 투영 |
| LLM 쪽 변경 | 층 사이에 새 층 삽입, LM 동결 | 입력 앞에 soft prompt, LLM 동결 | 입력에 시각 토큰(visual token) 이어 붙임, LLM 학습(2단계) |
| LLM 입력 줄 길이 | 글만 | 32 + 글 | 576(또는 256) + 글 |
| 질문이 시각을 바꾸는가 | 층마다 글 상태가 질의 | 기본 아님(미세조정(fine-tuning)/InstructBLIP은 예) | 시각 토큰(visual token)은 아니고 attention 선택만 |
| 강점 | 글 능력 보존, 교차 이미지 few-shot | 아주 적은 학습(training)으로 시작, 짧은 입력 | 단순, 세부 보존, 지시 따르기 |
| 약점 | 요약 단계 세부, 구현 복잡 | 32토큰 병목, in-context 약함 | 줄 길이가 해상도에 비례 |

#### 3.4 보강 2: 결과 예시 그림

![BLIP-2 논문 Fig. 4: 지시 기반 제로샷 예시](figures/10_paper_blip2_fig4.png)

*그림 3.4-10 (논문 2301.12597, Fig. 4). ViT-g와 FlanT5-XXL을 쓴 BLIP-2로 한 **지시 기반 제로샷** 이미지-글 생성의 선택된 예시. 캡션은 시각 대화, 시각 상식 추론(inference), 이야기 쓰기 등 폭넓은 능력을 보인다고 설명한다. 훈련 때 본 적 없는 지시를 LLM의 능력으로 따라 한다는 점이 BLIP-2의 매력이다. "선택된(selected) 예시"이므로 평균 성능이 아니라 가능한 능력의 사례다(일).*

**이 그림을 보는 순서 (논문)**: Figure 4는 3 x 3으로 배치된 아홉 장의 대화 카드다. 카드마다 위에 사진, 그 아래에 사람(파랑 말풍선)의 질문이나 지시와 BLIP-2(주황 말풍선)의 답이 있다. 예를 들어 자동차 사진에는 "이 제품의 장점을 설명하라", 만리장성에는 "이 장소의 역사를 말해 달라", 거꾸로 선 집에는 "이 사진은 특이한가?"와 "집에서 어떻게 나가나?"(답: 옆면에 미끄럼틀이 있다), 닭에 놀란 남자 사진에는 감정과 이유, 피자 사진에는 재료와 첫 단계, 싱가포르 사진에는 도시와 이유가 이어진다. 캡션은 ViT-g와 FlanT5-XXL을 쓴 BLIP-2의 "선택된 예시"라고 밝힌다. 읽을 때는 시각 대화, 상식 추론, 이야기 쓰기 같은 지시를 따라 한다는 점과, 이것이 동결된 LLM의 능력이 이미지와 연결된 결과라는 점을 보자. 단 선택된 예시이므로 평균 성능이 아니라 가능한 능력의 사례이며, 틀린 답은 논문의 별도 그림에 있다(Fig. 6).

#### 스스로 점검 (3.4)

1. Q. Q-Former의 출력 모양과 입력 feature 모양은? A. 출력 Z는 32 x 768, 입력은 예를 들어 ViT-L/14의 257 x 1024(논문).
2. Q. ITC, ITM, ITG의 약자와 mask 차이는? A. Contrastive(uni-modal mask), Matching(bi-directional), Generation(multimodal causal). 같은 Q-Former 파라미터(parameter)를 mask만 바꿔서 쓴다.
3. Q. Stage 2에서 학습되는 것과 frozen인 것은? A. 학습(training): Q-Former와 FC 층. frozen: 이미지 인코더(image encoder)와 LLM.
4. Q. BLIP-2가 Flamingo보다 trainable 파라미터(parameter)가 적은데도 zero-shot VQAv2에서 앞선 수치는? A. 188M vs 10.2B, 65.0 vs 56.3(논문 표 1).
5. Q. BLIP-2의 in-context 학습(training)이 약한 이유(논문)는? A. 사전학습(pretraining) 샘플이 이미지-글 쌍 하나뿐이라 interleaved 능력을 학습하지 않았기 때문.
