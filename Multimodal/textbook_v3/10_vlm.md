# 10. Vision-Language Models (VLM): 이미지와 영상을 읽고 언어로 답하는 모델

> 이 장은 Week 11 강의(2026-11-09, 월) 한 회차를 **슬라이드 한 장씩** 따라가며 설명하는 교재다. 슬라이드 그림을 먼저 보여 주고, 바로 아래에서 그림의 상자와 화살표가 무엇을 뜻하는지 풀어 쓴다.
>
> - 슬라이드 원본: `멀티모달및비디오 09 vlm.pdf` (38쪽). 이 장은 그중 **p2, p4부터 p38까지 36쪽**을 그림으로 싣는다. 싣지 않은 쪽은 p1(표지)과 p3(목차)뿐이다. 이 덱은 키워드 위주로 매우 성글어서, 설명의 대부분은 교수의 구두 발화와 원 논문에서 가져왔다.
> - 강의 전사: `week11_lecture_transcript.md` (CLOVA 자동 전사, 87분 10초, 오인식이 매우 많다). 녹음은 슬라이드 p4 부근에서 시작하며 수업 앞부분 몇 분은 녹음에 없다. 전사에는 "참석자 1"(강의자)의 발화가 대부분이다.
> - 이 장은 슬라이드에 이름만 나오는 모델(CLIP, SigLIP, Flamingo, BLIP-2, LLaVA, Qwen2-VL, Qwen2.5-VL, LLaMA-VID, Chameleon, Transfusion, Janus, BAGEL 등)의 **원 논문을 이번 작업에서 직접 읽고** 슬라이드에 없는 세부(텐서 모양, 학습 단계, 수치)를 보충했다. 그런 문장에는 (논문) 태그를 붙였다.

## 0. 이 장을 읽는 방법

### 0.1 출처 태그

문장마다 어디에서 온 정보인지 표시한다. 공부할 때는 (강의)와 (슬라이드)를 먼저 믿고, 나머지는 이해를 돕는 보충으로 읽으면 된다.

| 태그 | 뜻 |
|---|---|
| (강의) | 교수가 실제로 한 말. `[mm:ss]`는 전사 타임스탬프(1시간이 넘으면 `h:mm:ss`) |
| (슬라이드) | 슬라이드에 적힌 텍스트 |
| (슬라이드 이미지) | 슬라이드의 그림, 표, 수식을 눈으로 읽은 것 |
| (논문) | 해당 모델의 원 논문(arXiv)에서 이번에 확인한 내용. 강의와 슬라이드에는 없다 |
| (일) | 일반 지식이나 필자가 만든 보충 설명, 직접 계산한 토이(toy) 예. 강의의 주장이 아니다 |
| (추정) | 근거가 약한 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 전사, 논문 어디에서도 확정할 수 없는 것 |
| [교정] | CLOVA 오인식을 문맥과 슬라이드로 고친 곳 |

### 0.2 CLOVA 오인식 교정표

전사의 이름과 용어가 심하게 깨져 있다. 아래는 이 장에서 쓴 교정이다(슬라이드 글자와 논문 제목으로 대조했다).

| 전사 | 교정 | 근거 |
|---|---|---|
| VRM, VLM 모델, 비전 랭귀지 모델 | VLM (Vision-Language Model) | 슬라이드 p1-2 |
| 에덜랜드, 엘랜드, LM에 이전 모델 | LLM | 문맥 |
| 이벨류에이터 / 지어지 / 저지 | Evaluator / (VLM-as-a-)judge | 슬라이드 p7 |
| 클립 / 시그릿, 시글립, 시그립 | CLIP / SigLIP | 슬라이드 p9, p11 |
| 인포 앤티, 인프앤c, 시멘트릭 인포 NC | InfoNCE, symmetric InfoNCE | 슬라이드 p9 |
| 포스 엔트로피, 코센 트로피 | cross entropy | 문맥 |
| 클래스 파이어 | classifier | 슬라이드 p10 |
| 파타스틱 로스, 테어 와이즈 시그노이드 | (확인 불가), pairwise sigmoid | 슬라이드 p11 |
| 클라빈고, 플라밍고 | Flamingo | 슬라이드 p15 |
| 펄시브/퍼시버 리샘플러 | Perceiver Resampler | 슬라이드 p15 |
| 게이티드 어텐션 댄스 레이어 | gated xattn-dense layer (GATED XATTN-DENSE) | 슬라이드 p15 그림 |
| 블랙 2, 블리트 | BLIP-2 | 슬라이드 p16 |
| 큐 포머, 뷰포머, 슈포머 | Q-Former | 슬라이드 p16 |
| 리프랜테이션 러닝 | representation learning | 슬라이드 p16 |
| 라바, 라바 1.5 | LLaVA, LLaVA-1.5 | 슬라이드 p17 |
| 128k | **158K** | 슬라이드 p17 "158K instruction samples" |
| 큐원, q1, qn, Qn, 큐맨 | Qwen (Qwen2-VL) | 슬라이드 p19-20 |
| 엠 로프 | M-RoPE | 슬라이드 p30 |
| 나마 빌드 | LLaMA-VID | 슬라이드 p29 |
| 컨텍스 토큰, 텐트 토큰 | context token, content token | 슬라이드 p29 |
| 엠팩의 압축 방식의 MB | MPEG 압축의 (I-frame과 비슷한 기준 프레임 개념, 추정) | 문맥 |
| 얼릴 퓨전 | early fusion | 슬라이드 p33 |
| 벡터 컨테이데이션 / 액터 컨텐데이션 | vector quantization (VQ) | 슬라이드 p33 |
| 트랜스피션 | Transfusion | 슬라이드 p34 |
| 베이글, 익스처 오브 트랜스포머 | BAGEL, Mixture-of-Transformers | 슬라이드 p35 |
| RRHF, RNHS, RL NCF | RLHF | 슬라이드 p22 |
| BPO | DPO | 슬라이드 p22, p24 |
| 이 덱의 "파이(φ)" 질문 | 슬라이드 p14 그림의 LLM 표기 f_φ | 슬라이드 이미지 p14 |

### 0.3 이 장이 한 문장으로 말하는 것

> VLM은 **(1) 눈**(CLIP/SigLIP 같은 비전 인코더)이 이미지를 숫자 덩어리로 바꾸고, **(2) 통역기**(connector: MLP, Perceiver Resampler, Q-Former)가 그 숫자를 LLM이 읽을 수 있는 **시각 토큰**으로 바꿔 주고, **(3) 뇌**(LLM)가 시각 토큰과 글 토큰을 함께 읽어 **글로 답하는** 모델이다. 영상으로 가면 **토큰 예산**(프레임 수 x 프레임당 토큰)이 가장 큰 제약이 되어 샘플링, 압축, 시간 위치 인코딩이 설계의 핵심이 된다. 한 걸음 더 나가면 같은 transformer가 이미지를 **읽기만** 하는 것이 아니라 **그리기도** 한다(Chameleon, Transfusion, Janus, BAGEL). 그리고 다음 주에 VLM에 action head를 달면 VLA가 된다.

### 0.4 덱 구조와 이 장의 절 대응

| 슬라이드 | 내용 | 이 장의 절 |
|---|---|---|
| p2-7 | 개요, 생성 모델 수업에서 VLM을 배우는 이유(condition encoder, data engine, evaluator), 다음 주 예고 | 1절 |
| p8-12 | Contrastive representation: CLIP, zero-shot, SigLIP, 둘의 한계 | 2절 |
| p13-20 | 비전을 LLM에 연결: 공통 템플릿, Flamingo, BLIP-2, LLaVA, 해상도와 토큰 수, 비교표 | 3절 |
| p21-25 | 학습 레시피: 3단계, 데이터, 환각과 선호 학습, 단계별 freeze/train 표 | 4절 |
| p26-31 | 비디오 VLM: 토큰 폭발, 프레임 샘플링, 시공간 토큰 압축, 시간 위치 인코딩, 긴 영상 | 5절 |
| p32-35 | 이해와 생성의 통합: Chameleon, Transfusion, Janus, BAGEL | 6절 |
| p36-38 | 평가(벤치마크와 주의점), 요약, 다음 주(VLA) 예고 | 7절 |
| (종합) | 한 장의 이미지가 답이 되기까지, 교수 강조점, 불확실성 | 8-10절 |
| (끝) | 한 장 요약 표, 용어집 | 마지막 두 절 |

교수는 수업 첫머리에서 이렇게 흐름을 소개했다. "이 모델을 왜 우리 수업에서 하냐면... 먼저 contrastive representation이 어떻게 한 공간에 나타나는지 이야기하고, 그다음 LLM에 비전 모델을 붙인 VLM 방향으로 가고, 비디오를 조금 다루고, 마지막으로 generation 쪽에서 이런 아키텍처가 어떻게 쓰이는지까지 이해하면 다음 시간에 VLA 설명을 듣는 데 준비가 된다" [00:16] (강의, 문장은 CLOVA 오인식을 정리한 요약이다).

### 0.5 학습 목표

이 장을 마치면 다음을 설명할 수 있어야 한다.

1. CLIP의 대칭 InfoNCE 손실을 N x N 유사도 행렬 위에서 직접 계산하고, 온도(temperature)가 손실에 미치는 영향을 숫자로 보일 수 있다.
2. SigLIP이 softmax를 pairwise sigmoid로 바꾼 것이 무엇을 바꾸는지(배치 전체 정규화 제거, 모든 쌍을 이진 분류), 그리고 슬라이드 식의 bias 부호 규약 문제를 설명할 수 있다.
3. CLIP/SigLIP의 한계 네 가지와, 그것이 왜 "LLM이 시각 토큰을 읽는" 설계로 이어지는지 설명할 수 있다.
4. VLM 공통 템플릿(vision encoder -> connector -> LLM)과 세 가지 설계 선택(토큰 수, 주입 위치, freeze 대상)으로 Flamingo, BLIP-2, LLaVA, Qwen2-VL을 구분할 수 있다.
5. Perceiver Resampler와 Q-Former가 "고정 개수의 learned query가 cross-attention"이라는 같은 원리임을 텐서 모양으로 보일 수 있다.
6. 3단계 학습(정렬, 지시 튜닝, 선호 학습)에서 단계마다 무엇이 얼고 무엇이 학습되는지, 그리고 왜 작은 connector를 먼저 맞추는지 설명할 수 있다.
7. 이미지/비디오 토큰 수를 직접 계산하고(336/14=24, 24x24=576 등), 비디오에서 토큰을 줄이는 축 두 가지(프레임 수, 프레임당 토큰)와 대표 기법을 나열할 수 있다.
8. M-RoPE와 절대 시간 정렬이 일반 1D RoPE의 어떤 문제를 푸는지 설명할 수 있다.
9. Chameleon, Transfusion, Janus, BAGEL이 "이해와 생성을 한 모델로" 하기 위해 각각 무엇을 통일하고 무엇을 분리했는지 비교표로 말할 수 있다.
10. VLM의 세 가지 역할(조건 인코더, 데이터 엔진, 평가자)과 평가 시 주의점(contamination, judge bias, text-only shortcut)을 말할 수 있다.

## 0.6 선수 지식 refresher

모르는 개념이 있으면 이 절을 먼저 읽고 본문으로 가자. 각 항목은 이 장에서 실제로 쓰이는 만큼만 설명한다(일).

### 0.6.1 ViT, 패치, 토큰: "이미지가 몇 개의 토큰이 되는가"

LLM은 **토큰**(길이 d의 벡터) 열을 입력으로 받는다. 글은 토크나이저가 잘라 낸 단어 조각 하나가 토큰 하나다. 이미지를 LLM에 넣으려면 이미지도 토큰 열로 바꿔야 한다.

가장 흔한 방법이 **ViT(Vision Transformer)** 다. 이미지를 바둑판처럼 P x P 픽셀 **패치**로 자르고, 패치 하나를 벡터 하나(토큰)로 바꾼 뒤 Transformer에 넣는다. 토큰 수는 격자의 칸 수다.

> 토큰 수 = (H / P) x (W / P)

패치 하나는 P x P x 3개의 숫자(RGB)이고, 이것을 선형 변환으로 d차원 벡터로 만든다. 예를 들어 P = 14이면 14 x 14 x 3 = 588개의 숫자가 d = 1024개의 숫자(벡터 하나)로 바뀐다. 이름 "ViT-L/14"의 "/14"가 바로 패치 한 변의 길이이고 "L"은 Large 크기(층 수와 d)를 뜻한다.

| 입력 해상도 | 패치 P | 격자 | 토큰 수 | 비고 |
|---|---|---|---|---|
| 224 x 224 | 14 | 16 x 16 | 256 | 14로 나누어떨어진다 |
| 224 x 224 | 16 | 14 x 14 | 196 | 고전 ViT-B/16 |
| 336 x 336 | 14 | 24 x 24 | **576** | 슬라이드 p20의 LLaVA-1.5 "576 (336 px)" |
| 448 x 448 | 14 | 32 x 32 | 1,024 | |

(위 표는 모두 (일) 계산이다.) 같은 이미지를 해상도 두 배로 보면 토큰은 **네 배**, attention 연산은 토큰 수의 제곱에 비례하므로 **열여섯 배**가 된다. 576 토큰 대 256 토큰이면 토큰은 2.25배, attention 쌍의 수는 576^2 / 256^2 = 5.06배다.

**자주 하는 혼동**: "토큰 수 = 픽셀 수"가 아니다. 336 x 336 이미지는 112,896 픽셀이지만 576 토큰이다. 패치 하나(196 픽셀)가 토큰 하나로 압축된다.

**비전 인코더가 내놓는 것**: ViT를 통과하면 입력 패치마다 d차원 벡터가 나온다. 즉 "격자 위의 feature map"이다(24 x 24 x 1024를 펼치면 576 x 1024). CLIP처럼 이미지 전체를 하나의 벡터로 요약하는 모델은 여기에 **전역 풀링 또는 [CLS] 토큰**을 하나 더 쓴다. VLM이 "패치 단위 feature 전부"를 쓰는지, "전체 요약 벡터 하나"를 쓰는지가 뒤에서 중요한 차이가 된다(2.4절, 3절).

### 0.6.2 대조 학습(contrastive learning)과 InfoNCE

**문제**: 이미지와 글을 같은 "의미 공간"에 놓고 싶다. 그러면 "이 사진과 이 문장이 얼마나 맞나"를 벡터의 내적(코사인) 하나로 잴 수 있다.

**방법**: 웹에서 (사진, 설명 글) 쌍을 잔뜩 모은다. 한 번에 N쌍을 묶어(배치) 이미지 인코더와 텍스트 인코더에 넣고, 이미지 벡터 I_1..I_N, 글 벡터 T_1..T_N을 얻는다. 모든 조합의 내적을 모으면 N x N 행렬 S가 된다. S[i][j] = I_i와 T_j의 유사도.

- **대각선**(i = j)은 원래 짝이다 = **positive**.
- **비대각**(i != j)은 짝이 아닌 조합이다 = **negative**. 따로 negative 라벨을 만들 필요가 없다. 같은 배치의 **다른 샘플이 공짜 negative**다.

**손실**: 각 행을 softmax에 넣어 "이미지 i에 맞는 글은 N개 중 어느 것인가"라는 N지선다로 보고 cross-entropy를 건다. 열 방향도 똑같이 한다. 이것이 InfoNCE 계열 손실이고, 두 방향을 평균하면 **symmetric** InfoNCE다.

**온도**: 코사인은 -1에서 1 사이라서 그대로 softmax에 넣으면 분포가 너무 평평하다. 그래서 유사도에 배율 t(= 1 / 온도)를 곱한다. t가 클수록 분포가 뾰족해지고 어려운 negative(점수가 높은 오답)에 gradient가 몰린다.

**토이 (일)**: N = 2, S = [[0.9, 0.1], [0.2, 0.8]], t = 1. 첫 행의 softmax는 exp(0.9) = 2.460, exp(0.1) = 1.105, 합 3.565이므로 정답 확률 0.690, 손실 -ln 0.690 = 0.371이다. 둘째 행은 exp(0.2) = 1.221, exp(0.8) = 2.226, 합 3.447, 확률 0.646, 손실 0.437이다. 숫자가 작을수록 "정답 짝을 더 확신한다"는 뜻이다. t를 10으로 키우면 같은 행렬에서 첫 행 정답 확률이 exp(9) / (exp(9) + exp(1)) = 0.9997로 올라간다(일).

### 0.6.3 softmax와 sigmoid: "경쟁"과 "독립"

둘 다 점수(logit)를 확률로 바꾸지만 성격이 다르다.

- **softmax**: 후보 N개의 점수를 모아 합이 1이 되게 정규화한다. 한 후보의 확률이 오르면 다른 후보는 내려간다(**경쟁**). 계산하려면 N개 점수를 **전부** 알아야 한다(분모).
- **sigmoid**: 점수 하나를 독립적으로 0과 1 사이로 바꾼다. sigma(x) = 1 / (1 + e^(-x)). "이 쌍은 맞는 쌍인가?"라는 **이진 분류** 하나에 대응하며 다른 쌍의 점수와 무관하다.

**토이 (일)**: logit = 3인 쌍이 있다고 하자. sigma(3) = 0.953이다. 이 쌍이 정답(positive)이면 손실은 -ln 0.953 = 0.049로 작다. 같은 logit 3인데 오답(negative)이면 손실은 -ln(1 - 0.953) = ln(1 + e^3) = 3.049로 크다. **같은 점수라도 라벨에 따라 손실이 정반대**로 움직인다는 것이 이진 분류의 핵심이다. 2.3절의 SigLIP이 이 구조를 N x N 행렬의 모든 칸에 적용한다.

### 0.6.4 Attention, cross-attention, learned query

Attention은 토큰마다 Query(q), Key(k), Value(v)를 만들고 Attn = softmax(q k^T / sqrt(d)) v로 계산한다. q와 k가 잘 맞을수록 그 토큰의 v를 많이 가져온다.

- **Self-attention**: q, k, v가 같은 시퀀스에서 나온다.
- **Cross-attention**: q는 한 시퀀스(질문하는 쪽)에서, k와 v는 다른 시퀀스(정보를 가진 쪽)에서 나온다. **출력의 개수는 q의 개수**로 정해진다는 점이 이 장의 핵심 성질이다.
- **Learned query**: q를 입력에서 만들지 않고 **학습되는 파라미터 벡터**로 두는 것. 입력이 몇 개의 토큰이든 출력은 항상 "learned query의 개수"만큼이다.

**토이 (일, 텐서 모양)**: 패치 M = 6개, 차원 d = 4, learned query 2개. K = V의 모양은 6 x 4, Q는 2 x 4. 점수 QK^T는 (2 x 4)(4 x 6) = 2 x 6, 행마다 softmax로 가중치 합 1. 출력은 (2 x 6)(6 x 4) = **2 x 4**. 패치가 6개든 600개든 출력은 항상 2 x 4다. 만약 query 1의 가중치가 [0.7, 0.1, 0.1, 0.05, 0.03, 0.02]라면 출력 1은 패치 1의 value를 70% 섞은 벡터다. "필요한 패치를 골라 합친다"는 뜻이다. Flamingo의 Perceiver Resampler(64 query)와 BLIP-2의 Q-Former(32 query)가 이 원리 그대로다(3절).

### 0.6.5 LLM이 하는 일: 토큰, 자기회귀, causal mask, SFT의 손실 범위

VLM을 이해하려면 "시각 토큰이 들어간 뒤 LLM이 무엇을 하는가"를 알아야 한다.

1. **입력**: 글을 토크나이저로 토큰 id 열로 자르고, 임베딩 표에서 각 id를 d차원 벡터로 바꾼다. 이 벡터 열이 Transformer의 입력이다.
2. **causal self-attention**: 각 토큰은 **자기 앞의 토큰만** 볼 수 있다(마스크). 뒤 토큰을 보면 정답을 베끼게 되기 때문이다.
3. **출력**: 각 위치에서 "다음 토큰"의 확률분포(어휘 크기의 softmax)를 낸다.
4. **학습(next-token prediction)**: 위치 t의 출력이 정답 토큰 t+1과 맞도록 cross-entropy를 건다.
5. **추론(자기회귀)**: 프롬프트를 한 번에 처리(prefill)한 뒤, 토큰을 하나씩 만들고 그것을 다시 입력에 이어 붙여 다음 토큰을 만든다. 이전 토큰들의 K와 V는 **KV cache**에 저장해 재사용한다.

**VLM에서의 핵심**: 시각 토큰은 임베딩 표에서 온 벡터가 아니라 **connector가 만든 벡터**일 뿐, LLM 입장에서는 d차원 벡터 한 줄이다. 따라서 `[시각 토큰 ... 시각 토큰] [질문 토큰 ...]`을 한 줄로 이어 붙여 입력하면 LLM이 알아서 읽는다. 이것이 슬라이드 p14가 보여 주는 구조다(3.2절).

**SFT(지도 미세조정)의 손실 범위**: 지시 튜닝 데이터는 (이미지, 질문, 답) 셋이다. 입력 줄은 `[시각 토큰][질문][답]`이지만 **손실은 답 토큰 위치에서만** 계산하는 것이 일반적이다(질문과 시각 토큰을 맞히라고 훈련하지는 않는다). LLaVA 논문도 답 토큰만 loss에 쓴다고 적는다(논문 확인은 3.5절).

**토이 (일, 토큰 비용)**: 시각 토큰이 N개이면 prefill의 self-attention 쌍은 N^2에 비례하고, KV cache 메모리는 N에 비례한다. Llama-7B급(32층, 은닉 4096, MHA, fp16)에서 토큰 하나의 KV는 2(K와 V) x 32층 x 4096 x 2바이트 = 524,288바이트 = 0.5 MiB다. 시각 토큰 576개면 288 MiB, **36,864개면 18 GiB**, 128개면 64 MiB다. 이 숫자가 "비디오에서는 토큰 예산이 제약"이라는 5절의 결론의 실감이다.

### 0.6.6 RoPE 복습: 위치 정보를 "회전"으로

Transformer는 토큰의 순서를 모르므로 위치를 따로 알려 줘야 한다. **RoPE**는 위치 m의 q와 k를 **위치에 비례하는 각도만큼 회전**시킨다. 핵심 성질은 회전한 q(위치 m)와 k(위치 n)의 내적이 **절대 위치가 아니라 위치 차 m - n**에만 의존한다는 것이다.

**토이 (일)**: 2차원에서 위치당 회전각 theta = 10도이고, 회전 전 q와 k가 같은 방향이면 내적은 |q||k| cos(theta (m - n))이다.

| 위치 차 | cos(10도 x 차) |
|---|---|
| 0 | 1.000 |
| 1 | 0.985 |
| 5 | 0.643 |
| 9 | 0.000 |

가까운 토큰끼리 점수가 높다는 **상대 거리** 성질이 생긴다. (실제 RoPE는 차원 쌍마다 다른 주파수를 쓰므로 위 표는 단순화다.) 문제는 이미지/비디오가 **글처럼 한 줄이 아니라는 점**이다. 격자(높이, 너비)와 시간이 있는 데이터에 번호를 어떻게 매길지가 5.4절 M-RoPE의 주제다. 교수는 이전 수업(비디오 생성, 오디오-비디오)에서 이미 RoPE를 다뤘고, 오늘 또 나온다고 짚었다 [1:06:38] (강의).

### 0.6.7 Diffusion과 flow matching 복습 (6절의 Transfusion, BAGEL용)

이미지를 **연속값**(latent)으로 생성하는 모델은 노이즈에서 시작해 데이터로 간다. **diffusion**은 노이즈를 단계적으로 제거하도록 학습하고, **flow matching**은 노이즈 x_0와 데이터 x_1 사이를 직선으로 잇고 그 위의 점 x_t = (1-t) x_0 + t x_1에서 이동 방향 **velocity** v = x_1 - x_0을 예측하게 한다. 손실은 ||v_theta(x_t, t) - (x_1 - x_0)||^2 이다(일). 슬라이드 p34와 p35가 "diffusion on continuous latents", "Velocity Prediction"이라고 적은 것이 이것이다.

**토이 (일)**: x_0 = 0, x_1 = 2인 1차원 예. t = 0.25에서 x_t = 0.5, 정답 velocity는 x_1 - x_0 = 2다. 모델이 1.6을 내놓았다면 손실은 (1.6 - 2)^2 = 0.16이다.

### 0.6.8 VQ 토큰: 이미지를 "단어"로 번역하기 (6.1절 Chameleon용)

**VQ(vector quantization) tokenizer**는 이미지를 인코더로 작은 격자의 벡터로 바꾸고, 각 벡터를 **코드북**(예: 8,192개의 대표 벡터 사전)에서 가장 가까운 항목의 **번호**로 바꾼다. 결과는 "정수 번호 열"이므로 글 토큰과 똑같은 방식(다음 토큰 예측)으로 다룰 수 있다. 대신 코드북에 없는 미세한 값은 가장 가까운 대표값으로 반올림되어 **디테일이 사라진다**. 교수는 VQ 자체를 설명하려면 "2교시는 걸린다"며 각자 찾아보라고 했다 [1:12:54 이후] (강의).

### 0.6.9 SFT, RLHF, DPO 복습 (4절용)

- **SFT**: 사람이 쓴 (질문, 좋은 답) 쌍에 대해 답 토큰의 next-token 손실로 학습한다.
- **RLHF**: 사람이 두 답 중 더 나은 것을 고른 데이터로 **reward model**을 만들고, 강화학습으로 LLM이 reward가 높은 답을 내도록 한다. 사람 피드백은 비싸다.
- **DPO**: reward model과 강화학습 루프 없이, (좋은 답 y_w, 나쁜 답 y_l) 쌍으로 직접 학습한다. 손실은 -log sigma( beta [ log(pi(y_w|x)/pi_ref(y_w|x)) - log(pi(y_l|x)/pi_ref(y_l|x)) ] ) 이고, pi_ref는 DPO 시작 시점의 고정된 모델이다(일).

**토이 (일)**: beta = 0.1이고 기준 모델 대비 로그 확률이 좋은 답은 +2, 나쁜 답은 -1 만큼 바뀌었다면 괄호 안은 0.1 x (2 - (-1)) = 0.3, sigma(0.3) = 0.574, 손실은 -ln 0.574 = 0.554다. 아직 아무것도 안 바뀐 초기(차이 0)에는 sigma(0) = 0.5, 손실 = 0.693이다. 좋은 답의 확률을 올리고 나쁜 답을 내릴수록 손실이 줄어든다. 슬라이드 p24의 "DPO on (faithful, hallucinated) response pairs"는 y_w = 환각 없는 답, y_l = 환각 있는 답으로 이 식을 쓴다는 뜻이다(4.3절).

### 0.6.10 이 장에 자주 나오는 약어

| 약어 | 풀이 |
|---|---|
| VLM | Vision-Language Model. 이미지/비디오를 입력받아 언어를 출력 |
| VLA | Vision-Language-Action model. VLM + action head (다음 주) |
| CLIP | Contrastive Language-Image Pre-training |
| SigLIP | Sigmoid Loss for Language-Image Pre-training |
| ViT | Vision Transformer |
| ITC / ITM / ITG | Image-Text Contrastive / Matching / Generation (BLIP-2) |
| SFT / RLHF / DPO | 지도 미세조정 / 사람 피드백 강화학습 / 직접 선호 최적화 |
| RoPE / M-RoPE | Rotary Positional Embedding / Multimodal RoPE |
| VQ | Vector Quantization |
| MoT | Mixture-of-Transformers |
| MMMU / Video-MME / POPE | 대학 수준 멀티모달 추론 / 영상 이해 / 객체 환각 벤치마크 |

---

## 1. 개요: 왜 생성 모델 수업에서 VLM을 배우는가 (슬라이드 p2, p4-p7)

### 1.1 오늘의 위치 (p2)

![p02 Overview. 왼쪽 "So far": Rectified flow, Video models, World models, Physical AI, Audio-video models. 오른쪽 "Today": Vision-Language Models, Image / video → language](figures/10_p02.png)

**슬라이드가 말하는 것** (슬라이드): 제목은 "Overview"다. 왼쪽 열 "So far ..."에 지금까지 배운 다섯 주제(Rectified flow, Video models, World models, Physical AI, Audio-video models)가 나열되고, 오른쪽 열 "Today"에 **Vision-Language Models**와 그 한 줄 정의 **Image / video → language**가 적혀 있다.

**그림 읽기** (슬라이드 이미지): 그림은 없고 글만 있는 2단 구성이다. 중요한 것은 화살표 방향이다. 지금까지 배운 모델 대부분은 **글, 이미지, 오디오 같은 조건을 받아 영상을 만드는** 생성 방향이었다. 오늘 모델은 반대로 **이미지/영상을 받아 언어를 내놓는** 이해 방향이다. 입력은 시각, 출력은 글이라는 한 줄 정의가 이 장의 모든 모델에 공통이다.

**강의에서 교수가 한 말** (강의): 교수는 이 슬라이드 자체를 길게 설명하지 않고 바로 왜 이것을 배우는지(p4)로 들어갔다. 첫 설명은 "VLM은 주로 visual input과 language input을 받아서 language output을 내는 모델입니다"였다 [00:16] (강의, 오인식 정리).

**쉽게 말하면 (일)**: LLM은 글만 읽는 모델이다. VLM은 LLM 앞에 "눈"을 붙여서 사진이나 영상을 보여 주며 "이게 뭐야?", "여기서 뭐가 이상해?"라고 물으면 글로 대답하게 만든 것이다. 입력으로 무엇을 주는지(이미지 한 장, 여러 장, 영상, 문서 스캔)와 어떤 질문을 하는지에 따라 용도가 크게 달라진다. 교수도 "거기에 사용하는 비주얼 인풋과 랭귀지 인풋이 뭐냐에 따라서 VLM의 용도가 굉장히 많이 다르다"고 말했다 [04:04] (강의, 오인식 정리).

#### 자기 점검 (1.1)

1. Q. 오늘의 VLM과 지금까지 배운 생성 모델은 입출력 방향이 어떻게 다른가? A. 지금까지는 (글, 이미지 등) 조건에서 영상/이미지를 만드는 방향, 오늘은 이미지/영상에서 언어를 만드는 방향(슬라이드 p2 "Image / video → language").

### 1.2 VLM의 세 가지 역할 + 다음 주 (p4)

![p04 Why VLMs in a generative-model course? 왼쪽: Condition encoder, Data engine, Evaluator. 오른쪽 Next week: VLM + action head = VLA](figures/10_p04.png)

**슬라이드가 말하는 것** (슬라이드): 제목은 "Why VLMs in a generative-model course?"이다. 왼쪽 열은 세 쌍의 "역할 - 한 줄 설명"으로 구성된다.

| 역할 | 슬라이드의 한 줄 설명 |
|---|---|
| Condition encoder | Text / image features for generators |
| Data engine | Re-captioning training videos |
| Evaluator | VLM-as-a-judge |

오른쪽 열은 "Next week"와 **VLM + action head = VLA**이다.

**그림 읽기** (슬라이드 이미지): p4는 위 세 역할을 한 장에 모은 요약이다. 다음 세 쪽(p5, p6, p7)은 같은 제목을 유지한 채 역할 하나씩만 남기고 그림을 붙여 보여 준다. 즉 p4가 목차이고 p5-p7이 각 항목의 설명이다. 오른쪽 열의 "다음 주 VLA"는 본 수업의 마지막 예고다.

**강의에서 교수가 한 말** (강의): 교수는 "이 모델을 왜 저희 수업에서 하고 있냐면, 일단 여기 몇 개의 덩어리가 있는데"라며 세 덩어리로 나누어 설명했다 [00:16-01:33]. 슬라이드의 세 역할이 이 덩어리다. 전사의 2:01-3:08 구간은 화면 설정 때문에 말이 끊겨 있고, 3:27에 "이런 순서로 갈 건데 이런 얘기했었고요. 그다음에 데이터를 만드는 데에 사용한다는 말씀도 드렸었습니다"로 이어진다(강의, 오인식 정리).

**왜 이 세 역할이 중요한가 (일)**: 생성 모델의 품질은 (1) 조건을 얼마나 잘 이해하는지, (2) 학습 데이터의 글 설명이 얼마나 좋은지, (3) 결과를 얼마나 믿을 수 있게 평가하는지에 좌우된다. VLM은 이 셋에 모두 쓰이는 범용 부품이다. 그리고 마지막의 "다음 주 VLA"는 VLM이 **이해에서 행동으로** 확장되는 다음 단계를 예고한다.

### 1.3 역할 1: Condition encoder (p5)

![p05 Condition encoder. 아래 그림 "Axis 3: Conditioning": 왼쪽 cross-attention(text tokens가 cross-attention layer를 통해 video tokens에 들어감, "one fixed slot per modality, decided at design time"), 오른쪽 in-context token concatenation(text, text, image, video, video, video, action을 한 줄로 이어 붙여 self-attention, "add a modality by appending tokens — including ones you did not plan for")](figures/10_p05.png)

**슬라이드가 말하는 것** (슬라이드): "Condition encoder: Text / image features for generators" 아래에 "Axis 3: Conditioning"이라는 제목의 두 갈래 그림이 붙어 있다. 이 그림은 비디오 모델 수업에서 "조건을 어떻게 주입할 것인가"를 설명할 때 쓰인 도식의 재사용으로 보인다(추정: 그림 제목이 "Axis 3: Conditioning"으로 비디오 모델 수업의 축 구분 표현이고, 교수도 "앞에서 하나씩 본 적 있는 내용"이라 했다).

**그림 읽기** (슬라이드 이미지):

- **왼쪽 "cross-attention"**: 맨 아래 파란 상자 "text tokens"에서 위로 화살표가 올라가 회색 칸 6개 "video tokens" 위의 "cross-attention layer" 상자로 들어간다. 그림 문구는 **"one fixed slot per modality, decided at design time"**이다. 뜻은 이렇다. 영상 토큰은 자기 자신의 self-attention 말고 별도의 cross-attention 층을 통해 글 토큰을 읽는다. 이 입구는 모달리티마다 하나씩이고, 어떤 모달리티를 받을지는 **설계할 때 이미 정해야** 한다.
- **오른쪽 "in-context (token concatenation)"**: text, text, image, video, video, video, action 토큰이 **한 줄로 이어 붙어** 있고 그 위에 "self-attention over one sequence" 상자가 있다. 그림 문구는 **"add a modality by appending tokens — including ones you did not plan for"**이다. 모달리티를 추가하려면 토큰을 뒤에 붙이기만 하면 되고, 설계 때 예상하지 않았던 모달리티(예: action)도 같은 방식으로 들어온다.

**강의에서 교수가 한 말** (강의): 교수는 이 부분을 이전 수업의 복습으로 짚었다. "다음 장에서 하나씩 본 적 있는 내용이시죠, 저희 수업에서 다뤘던 건데, 텍스트 토큰들을 크로스 어텐션 레이어를 통해서 비디오를 생성하는 데에 사용한다고 했었습니다. 그게 크로스 어텐션 레이어를 붙여서 되는 거예요" [00:16-01:33]. 이어서 "그런 방법 외에도 셀프 어텐션에다가 통으로 다 텍스트, 이미지, 비디오, **액션**까지 있는 이런 통으로 된 구조를 쓸 거라고 말씀드렸습니다. 액션은 나중에 더 다룰 건데" [01:33] (강의, 오인식 정리). 즉 오른쪽 그림의 맨 끝 action 칸이 **다음 주 VLA**와 연결되는 복선이다.

**왜 이 그림이 VLM 장에 다시 나오나 (일)**: VLM의 connector 설계도 정확히 이 두 계열로 갈린다. 3절에서 보겠지만 Flamingo는 시각 정보를 LLM 블록 사이의 **cross-attention 경로**로 넣고(왼쪽 그림과 같은 철학), LLaVA, BLIP-2, Qwen2-VL은 시각 토큰을 입력 줄에 **이어 붙인다**(오른쪽 그림과 같은 철학). 즉 "생성기에 조건을 넣는 방법"과 "LLM에 이미지를 넣는 방법"은 같은 설계 질문의 두 얼굴이다. 슬라이드 p14가 설계 선택으로 "Where to inject: input or cross-attention?"을 적은 것도 이 연결이다.

**두 방식의 trade-off (일)**:

| 항목 | cross-attention 주입 | token concatenation(in-context) |
|---|---|---|
| 새 모달리티 추가 | 새 cross-attention 입구를 설계해야 함 | 토큰을 붙이면 됨 |
| 입력 길이 | 본 시퀀스 길이는 그대로(조건은 K/V로만 참조) | 조건 토큰만큼 시퀀스가 길어짐 |
| 조건과 본 시퀀스의 상호작용 | 한 방향(조건 -> 본 시퀀스) | 모든 토큰이 모든 토큰과 상호작용 |
| 계산 비용 | 조건 길이에 선형(Q 개수 x 조건 길이) | 전체 길이의 제곱 |

**토이 (일)**: 영상 토큰 1,000개, 조건 토큰 100개라면 cross-attention은 점수 1,000 x 100 = 100,000쌍을 계산한다. 이어 붙이는 방식은 (1,000 + 100)^2 = 1,210,000쌍이다(causal 마스크나 블록 구조로 실제로는 더 줄 수 있으나 상한 기준). 대신 이어 붙이면 조건 토큰도 영상 토큰의 정보를 읽을 수 있다. 어느 쪽이 낫다는 정답은 없다.

**텍스트 인코더 자리의 VLM (일)**: 영상/이미지 생성 모델의 텍스트 조건 인코더로 T5 같은 언어 모델이나 VLM 계열을 쓰는 모델이 있다. 조건이 글뿐 아니라 이미지(참조 이미지, 첫 프레임)일 때는 이미지를 읽을 수 있는 VLM이 condition encoder 자리에 자연스럽게 들어간다. 슬라이드의 "Text / image features for generators"가 바로 이것이다.

#### 자기 점검 (1.3)

1. Q. 슬라이드 p5의 두 그림 문구는 무엇이고 각각 무슨 뜻인가? A. cross-attention: "one fixed slot per modality, decided at design time" = 모달리티마다 입구가 설계 시 정해짐. in-context: "add a modality by appending tokens — including ones you did not plan for" = 토큰을 덧붙여 계획에 없던 모달리티도 추가.
2. Q. 오른쪽 그림 끝의 action 토큰은 무엇을 예고하나? A. 다음 주 VLA(VLM + action head).

### 1.4 역할 2: Data engine와 prompt rewriter (p6)

![p06 Data engine. "Re-captioning training videos". 그림 "Text": "a cat on a sofa"(what the user types) → prompt rewriter (an LLM or VLM) → "A ginger tabby cat rests on a beige linen sofa, soft afternoon light, shallow depth of field, static camera, 4k"(what the training captions looked like) → video model. 아래 글머리: Every model ships a rewriter; You are not instructing it; camera, lighting, motion as the captions](figures/10_p06.png)

**슬라이드가 말하는 것** (슬라이드): "Data engine: Re-captioning training videos". 그림 아래에는 세 줄이 있다.

1. **Every model ships a rewriter** (작은 글씨: it was trained on long VLM captions.)
2. **You are not instructing it** (빨간 글씨, 작은 글씨: you are searching for the caption your training video was labelled with.)
3. → **camera, lighting, motion** (작은 글씨: as the captions)

**그림 읽기** (슬라이드 이미지): 그림은 왼쪽에서 오른쪽으로 네 상자가 화살표로 이어진다.

1. 회색 상자 **"a cat on a sofa"**: 사용자가 입력하는 짧은 프롬프트(밑에 "what the user types").
2. 파란 상자 **prompt rewriter (an LLM or VLM)**: 프롬프트를 고쳐 쓰는 모듈.
3. 주황 상자 **"A ginger tabby cat rests on a beige linen sofa, soft afternoon light, shallow depth of field, static camera, 4k"**: 길고 구체적인 문장(밑에 "what the training captions looked like").
4. 검은 상자 **video model**: 영상 생성 모델.

핵심은 3번 상자 밑의 설명이다. 생성 모델이 학습할 때 본 글 설명(캡션)이 3번 상자처럼 **길고 구체적**이었기 때문에, 추론 때도 그 형태의 글을 줘야 모델이 잘 반응한다는 것이다.

**강의에서 교수가 한 말** (강의): 교수가 구두로 설명한 것은 이 슬라이드의 앞부분, 즉 **데이터 엔진 역할 자체**다. "저희가 비디오를 생성하는 모델을 학습하기 위해서 비디오와 텍스트가 쌍으로 된 데이터를 어차피 만들어야 하는데, 이걸 사람이 손으로 만들기 어려우니까 VLM에 비디오를 넣어서 '이거 설명해줘' 하면 여기에 뭐가 들어 있고 등등을 설명한다는 방식으로 이야기를 [했었고]" [03:27] (강의, 오인식 정리). 슬라이드 하단의 "rewriter" 세 줄은 전사에서 교수가 따로 낭독하지 않는다(확인 불가: 낭독 여부).

**데이터 엔진이 왜 필요한가 (일)**: 영상 생성 모델은 (영상, 글) 쌍이 수백만 개 필요한데 사람이 영상마다 상세한 설명을 쓰는 것은 불가능하다. 그래서 영상을 VLM에 넣어 "카메라 움직임, 조명, 피사체의 동작을 자세히 설명하라"고 시키면 자동으로 긴 캡션이 나온다. 이것이 **re-captioning**이다.

**rewriter의 방향 주의 (일)**: p6의 rewriter는 학습 캡션을 만드는 것이 아니라 **추론 시 사용자의 짧은 프롬프트를 학습 캡션 형태의 긴 프롬프트로 확장**하는 모듈이다. 슬라이드의 문구 "You are not instructing it, you are searching for the caption your training video was labelled with"의 뜻은, 사용자가 모델에게 명령한다고 생각하면 안 되고 **학습 때 이 영상에 붙었을 법한 캡션을 찾아가는 것**이라는 것이다. 따라서 캡션 분포가 camera, lighting, motion을 포함하면 프롬프트에도 그것들을 써야 한다. 반대 방향(학습 캡션을 사용자 프롬프트 길이에 맞춘다)이 아니다.

**토이 (일)**: 사용자가 "a cat on a sofa"(5단어)를 입력한다. 학습 캡션의 평균 길이가 약 40단어라면 모델은 5단어 입력을 거의 본 적이 없다. rewriter가 이것을 40단어 정도로 확장해 주면 입력이 학습 분포 안에 들어온다. 이 때문에 영상 모델이 "프롬프트를 길고 자세하게 쓸수록 잘 나온다"는 경험칙이 생긴다(40단어는 필자가 정한 가정).

**자주 하는 혼동**: "VLM이 영상을 만든다"가 아니다. VLM은 **글을 만드는** 모델이다. 영상을 만드는 것은 video model이고, VLM은 (1) 학습 캡션을 만들고 (2) 필요하면 rewriter 자리에 들어간다.

#### 자기 점검 (1.4)

1. Q. 영상 생성 모델 학습에서 VLM이 하는 일은? A. 영상을 보고 긴 캡션을 자동으로 달아 (영상, 글) 학습 쌍을 만든다(re-captioning).
2. Q. prompt rewriter는 어느 방향으로 변환하나? A. 짧은 사용자 프롬프트 -> 학습 캡션 분포의 긴 프롬프트.
3. Q. 슬라이드가 "You are not instructing it"이라고 한 뜻은? A. 모델에 명령하는 게 아니라 학습 영상이 가졌을 법한 캡션을 찾아가는 것.

### 1.5 역할 3: Evaluator, VLM-as-a-judge (p7)

![p07 Evaluator: VLM-as-a-judge. 왼쪽 회색 패널(Evaluation Criteria, 모나리자 패러디 그림, Instruction, Response to Evaluate, Answer), 오른쪽 위 분홍 Conventional Metrics(Rouge-1 0.372, Rouge-L 0.326, SPICE 0.282, METEOR 0.222), 오른쪽 아래 파랑 VLM-as-a-Judge(Prometheus-Vision 13B, Feedback, Score 5)](figures/10_p07.png)

**슬라이드가 말하는 것** (슬라이드): 슬라이드 왼쪽에 "Evaluator"와 "VLM-as-a-judge"가 적혀 있다. 나머지는 모두 그림이다.

**그림 읽기** (슬라이드 이미지): 그림은 세 구역이다.

1. **가운데 회색 패널 (평가 한 건의 구성 요소)**: 맨 위 **Evaluation Criteria**: "Does the response understand this parody artwork and make appropriate comparisons with the Mona Lisa?" (이 응답이 이 패러디 작품을 이해하고 모나리자와 적절히 비교하는가?). 그 아래 모나리자 얼굴 자리에 **닥스훈트 개의 얼굴**을 합성한 그림. **Instruction**: "Describe this photo in detail." **Response to Evaluate**: 평가 대상 모델의 긴 응답("The image appears to be a humorous, digitally-altered parody of Leonardo da Vinci's famous painting 'Mona Lisa.' ... the painting features the head of a brown dachshund dog [...]"). 마지막 **Answer**: 정답 응답("This painting is a creative fusion of the famous Mona Lisa and a dog [...]").
2. **오른쪽 위 분홍 "Conventional Metrics"**: Rouge-1: 0.372, Rouge-L: 0.326, SPICE: 0.282, METEOR: 0.222. 문구: "Measures a shallow correlation of textual similarity of the response and answer." 그리고 "Score is hard to interpret."
3. **오른쪽 아래 파랑 "VLM-as-a-Judge" (Prometheus-Vision 13B)**: **Feedback**(응답이 이 이미지를 모나리자의 패러디로 정확히 식별했고 개의 외모를 자세히 묘사했다는 문장 설명), **Score**("So the overall score is 5"). 문구: "Evaluates the response based on the criteria defined by the user." 그리고 "Language feedback helps to understand the reasoning behind the score decision."

**강의에서 교수가 한 말** (강의): 교수는 이 예로 judge가 어떤 출력을 내는지 보여 주었다. "생성해낸 이미지 또는 비디오를 VLM한테 집어넣고 이 모델한테 '여기서 뭐가 이상하니' 라고 물어보면... 여기 문제 예시에서는 '이 리스폰스가 모나리자 패러디를 잘 이해하고 있는가'라고 물어보면, 이 리스폰스는 패러디를 잘 맞춰서 설명을 했습니다, 이런 식으로 대답을 하잖아요" [04:04-05:37]. 그리고 이전 수업에서 다룬 물리 법칙 예와 연결했다. "저번에 제가 (물리) 얘기를 좀 했는데, (공이) 물리 법칙에 맞게 잘 생성이 됐나요? 이런 식으로 물어보면 이 VLM 모델들이 '아닙니다' 이런 식으로 대답을 할 거죠" [05:37] (강의, 오인식 정리).

**교수의 핵심 경고** (강의): "VLM이 얼마나 믿음직하길래 이걸 물어봐서 평가를 하지라는 생각도 드실 텐데, 정말 많은 사람들이 쓸 정도로 유용해졌다. 다만 문제 하나는 **evaluation protocol을 어떻게 했는가**다. 어떤 질문을 하느냐에 따라, 또 비디오를 생성할 때 어떤 프롬프트를 만들었느냐에 따라 이 VLM judge가 잘 동작할 수도 있고 전혀 믿음직하지 않을 수도 있다" [05:37-06:54]. 이어서 "나중에 'VLM으로 평가했어요'라는 논문을 보면 얘네가 얼마나 듬직하게 평가했나 보자는 마음으로 상세를 읽어보고, 여러분이 기대하는 용도에 맞는지 직접 판단하며 받아들이셔야 한다. 점수가 1에서 5점으로 평가한 건지 1에서 10점으로 평가한 건지에 따라서도 점수의 의미가 달라진다" [06:54] (강의, 오인식 정리).

**왜 기존 지표는 부족한가 (일)**: ROUGE는 정답 문장과 겹치는 n-gram 비율, METEOR는 어간/동의어까지 본 단어 일치, SPICE는 문장에서 뽑은 장면 그래프(객체-속성-관계) 일치를 본다. 모두 "정답 문장과 **글이 얼마나 비슷한가**"만 재므로 (1) 기준 답과 단어가 달라도 올바른 응답이 낮은 점수를 받고, (2) "물리적으로 말이 되는가" 같은 질적 기준은 아예 잴 수 없고, (3) 0.372가 좋은 점수인지조차 해석하기 어렵다(슬라이드: "Score is hard to interpret"). VLM judge는 **기준(criteria)을 글로 주면** 그 기준에 맞춰 이유와 점수를 말하므로 해석이 가능하다.

**토이 (일, 척도 혼동)**: 같은 영상에 judge가 1-5점 척도에서 "4"를 줬고 다른 논문의 judge가 1-10점 척도에서 "6"을 줬다고 하자. 숫자만 보면 6이 더 높지만 정규화하면 4/5 = 0.8 대 6/10 = 0.6으로 순서가 뒤집힌다. 그래서 척도를 먼저 확인하라는 말이다. 더 근본적으로는 **judge의 질문 문구**가 바뀌면 같은 영상의 판정이 뒤집힐 수 있다.

**Prometheus-Vision (논문)**: 슬라이드 그림의 "Prometheus-Vision 13B"는 KAIST 등이 낸 오픈 VLM judge다(arXiv 2401.06591, Seongyun Lee 외, 2024). 논문 요지는 다음과 같다. (1) "VLM을 VLM으로 평가한다"는 발상이고, 사용자가 정의한 **점수 기준(score rubric) 15K개**를 담은 Perception Collection으로 학습했다. (2) LLaVA-1.5(7B, 13B)를 미세조정했고, 학습 데이터는 응답 150K개와 피드백 150K개이며 1점부터 5점까지 각 점수가 30K개씩 고르게 들어 있다. (3) 입력은 지시문, 평가할 응답, 기준 답(5점짜리), 5단계 rubric이고, 출력은 **피드백 문장을 먼저 쓰고 "So the overall score is" 뒤에 1-5 정수**를 쓰는 형식이다. 슬라이드 그림의 마지막 줄 "So the overall score is 5."가 이 형식 그대로다. (4) LLaVA-Bench에서 사람 평가자와 Pearson 상관 0.786, GPT-4V와 0.639라고 보고한다(abstract/서론). 부록에서는 METEOR의 상관이 약 0.489, Prometheus-Vision 13B가 0.674로 비교된다. 즉 슬라이드의 "Conventional Metrics는 얕다"는 주장을 수치로 뒷받침하는 논문이다. 단 이 상관은 논문이 고른 소규모 설정(45개 인스턴스, 사람 평가자 9명)에서의 값이고, 교수의 경고(프로토콜에 따라 신뢰도가 달라진다)가 그대로 적용된다.

**자주 하는 혼동**: judge VLM도 환각(4.3절)을 한다. "VLM이 평가했으니 객관적"이 아니라 "또 다른 불완전한 모델이 평가했다"로 읽어야 하며, 7.1절에서 이 문제를 LLM-as-judge bias로 다시 만난다.

#### 자기 점검 (1.5)

1. Q. p7에서 Conventional Metrics가 부족한 이유는? A. 응답과 정답의 글 유사도만 얕게 재서 점수 해석이 어렵다(슬라이드).
2. Q. VLM-as-a-judge의 출력 두 가지는? A. Feedback(문장 설명)과 Score(예: 5).
3. Q. 교수가 judge를 쓴 논문을 읽을 때 확인하라고 한 것은? A. 평가 프로토콜(judge에게 던진 질문, 영상을 만들 때의 프롬프트), 점수 척도(1-5 vs 1-10).

### 1.6 한 장 정리: 세 역할은 같은 부품의 다른 쓰임

| 역할 | VLM이 하는 일 | 입력 | 출력 | 주의 |
|---|---|---|---|---|
| Condition encoder | 생성기에 줄 텍스트/이미지 feature를 만듦 | 글, 이미지 | feature(토큰) | 주입 방식(cross-attention vs 이어 붙이기) 선택 |
| Data engine | 학습 영상에 캡션을 달음 | 영상 | 긴 캡션 | 캡션 분포가 곧 프롬프트 분포(rewriter 필요) |
| Evaluator | 생성물을 보고 피드백과 점수를 냄 | 생성 이미지/영상 + 기준 | 피드백, 점수 | 질문과 척도에 따라 신뢰도가 달라짐 |

(위 표는 슬라이드 p4-p7의 정리이며 열 구성은 (일)이다.)

---

## 2. Contrastive Representations: CLIP, zero-shot, SigLIP, 그리고 한계 (슬라이드 p8-p12)

![p08 구분 슬라이드: Contrastive Representations](figures/10_p08.png)

p8은 섹션 제목만 있는 구분 슬라이드다(슬라이드: "Contrastive Representations"). 교수는 여기서 "VLM들이 나오기 전에 일단 contrastive representation들을 좀 다뤄보려고 합니다. 클립은 이미 유명해서 많이 알고 계실 것 같기도 하고, 제가 수업에서 몇 번 언급드렸었는데, 간단하게 그때 보여드렸어야 하는 그림들을 가져왔습니다"라고 했다 [08:42] (강의, 오인식 정리). 이 절의 요지는 한 줄이다. **이미지와 글을 같은 공간에 넣는 것**이 VLM의 출발점이고, 그 방법이 CLIP과 SigLIP이다.

### 2.1 CLIP (p9)

![p09 CLIP. 왼쪽: 위 Text Encoder(보라, "Pepper the aussie pup" 카드들)에서 T1..TN, 아래 Image Encoder(초록, 강아지 사진들)에서 I1..IN, 둘의 N x N 행렬(대각선 파랑). 위 가운데 L = 1/2(CE_image→text + CE_text→image). 오른쪽: 대칭 InfoNCE 수식(image→text softmax 항 + text→image softmax 항)](figures/10_p09.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "CLIP Contrastive Language-Image Pre-Training". 왼쪽 글에 네 줄이 있다.

- Image encoder + text encoder
- 400M web image-text pairs
- Symmetric InfoNCE: L = 1/2 (CE_image→text + CE_text→image)
- N x N cosine-similarity matrix, Diagonal = positive pairs

오른쪽에 수식이 있다(슬라이드 이미지):

$$-\frac{1}{2|\mathcal B|}\sum_{i=1}^{|\mathcal B|}\Big(\log\frac{e^{t\,\mathbf x_i\cdot\mathbf y_i}}{\sum_{j=1}^{|\mathcal B|}e^{t\,\mathbf x_i\cdot\mathbf y_j}}+\log\frac{e^{t\,\mathbf x_i\cdot\mathbf y_i}}{\sum_{j=1}^{|\mathcal B|}e^{t\,\mathbf x_j\cdot\mathbf y_i}}\Big)$$

앞의 log 항 위에는 "image→text softmax", 뒤의 log 항 위에는 "text→image softmax"라는 괄호 주석이 달려 있다. x_i는 이미지 i의 정규화된 임베딩, y_j는 글 j의 정규화된 임베딩, t는 온도 배율, |B|는 배치 크기다.

**그림 읽기 — 블록 하나씩** (슬라이드 이미지):

1. **입력 쌍 (그림 왼쪽)**: 위쪽의 흰 카드 더미에는 "Pepper the aussie pup"라고 적혀 있고, 아래쪽에는 강아지 사진 더미가 있다. N개의 (사진, 설명) 쌍을 **같은 배치**에 담았다는 표현이다. 같은 번호끼리가 원래 짝이다.
2. **Text Encoder (보라 사다리꼴)**: 글 N개를 각각 벡터 T_1, ..., T_N으로 바꾼다. 사다리꼴 모양은 "입력은 넓고 출력은 좁다(요약한다)"를 나타내는 관습적 표기다. 그림에 텐서 모양은 없다(슬라이드에 표시 없음).
3. **Image Encoder (초록 사다리꼴)**: 이미지 N장을 각각 벡터 I_1, ..., I_N으로 바꾼다.
4. **N x N 행렬 (표)**: 행은 이미지, 열은 글이다. 칸 (i, j)에는 I_i · T_j(내적)가 들어간다. **파랗게 칠한 대각선 칸**이 I_1·T_1, I_2·T_2, ..., I_N·T_N이고 이것이 positive(원래 짝)다. 나머지 흰 칸은 모두 negative(짝이 아닌 조합)다.
5. **손실 (그림 위 가운데 글과 오른쪽 수식)**: 행 방향 softmax의 cross-entropy와 열 방향 softmax의 cross-entropy를 평균한다.

**데이터 흐름, 번호순** (슬라이드 이미지 + 논문):

1. 배치에서 N쌍을 뽑는다.
2. 이미지는 image encoder, 글은 text encoder를 통과한다. 두 인코더의 출력 길이는 서로 다를 수 있으므로 각각 **선형 투영**으로 같은 차원 d_e의 벡터로 맞추고 길이를 1로 정규화(L2 normalize)한다(논문: 투영은 비선형 층 없이 선형만 쓴다).
3. 모든 이미지 벡터와 모든 글 벡터의 내적을 구해 N x N 행렬을 만들고 학습되는 배율 t를 곱한다.
4. 행마다 softmax cross-entropy(정답 = 같은 번호 열)와 열마다 softmax cross-entropy(정답 = 같은 번호 행)를 구한다.
5. 두 값을 평균한 손실을 역전파하여 **두 인코더를 함께** 업데이트한다.

**논문에서 확인한 구현 세부** (논문, arXiv 2103.00020, Radford 외, 2021):

| 항목 | 내용 | 위치 |
|---|---|---|
| 학습 데이터 | 인터넷에서 모은 4억 개의 (이미지, 글) 쌍 | Abstract, 2.2절 |
| 배치 크기 | 32,768 ("very large minibatch size") | 2.5절, 표 18 |
| 학습 epoch | 32 | 표 18 |
| 이미지 인코더 | ResNet 5종(RN50 ... RN50x64), ViT 3종(B/32, B/16, L/14) | 2.4절 |
| 텍스트 인코더 | 63M 파라미터, 12층, 폭 512, head 8개의 Transformer, 소문자 BPE, 최대 길이 76. 문장을 [SOS]와 [EOS]로 감싸고 **[EOS] 위치의 최상위 층 활성**을 글 feature로 쓴다. **masked(causal) self-attention** 사용 | 2.4절 |
| 투영 | 표현 공간과 임베딩 공간 사이에 비선형 투영을 쓰지 않음(선형만) | 2.3절 |
| 온도 | log-parameterized 곱셈 스칼라를 **학습**. 초기값은 0.07에 해당, 로짓을 100배 넘게 키우지 않도록 clip | 2.3, 2.5절 |
| 계산 비용 | 가장 큰 ViT(ViT-L/14)가 256개의 V100으로 12일 | 2.5절 |
| 메모리 기법 | mixed precision, gradient checkpointing, half-precision Adam 통계, **유사도 계산의 분할(sharding)** | 2.5절 |

(논문의 어휘 크기는 2.4절 본문에 49,152, 표 18에 49,408로 서로 다르게 적혀 있다. 이 장은 이 값을 쓰지 않는다.)

**논문의 pseudo-code (Figure 3, 원문 그대로)** (논문): 위 데이터 흐름이 코드로 이렇게 적혀 있다.

```
# I[n, h, w, c] - minibatch of aligned images
# T[n, l]       - minibatch of aligned texts
# W_i[d_i, d_e] - learned proj of image to embed
# W_t[d_t, d_e] - learned proj of text to embed
# t             - learned temperature parameter
I_f = image_encoder(I) #[n, d_i]
T_f = text_encoder(T)  #[n, d_t]
I_e = l2_normalize(np.dot(I_f, W_i), axis=1)   # [n, d_e]
T_e = l2_normalize(np.dot(T_f, W_t), axis=1)   # [n, d_e]
logits = np.dot(I_e, T_e.T) * np.exp(t)        # [n, n]
labels = np.arange(n)
loss_i = cross_entropy_loss(logits, labels, axis=0)
loss_t = cross_entropy_loss(logits, labels, axis=1)
loss   = (loss_i + loss_t)/2
```

여기서 텐서 모양이 명확해진다. 이미지는 [n, d_i], 글은 [n, d_t], 투영 후에는 둘 다 [n, d_e], 로짓은 [n, n]이다. (주의: 논문 코드의 loss_i와 loss_t 이름은 axis 방향과 슬라이드의 "image→text"/"text→image" 이름이 1:1로 대응하는지 코드만으로는 모호하다. 어느 쪽이든 행 방향 softmax와 열 방향 softmax를 평균한다는 점은 같다. 일.)

**강의에서 교수가 한 말** (강의):

- 왼쪽 아래 그림이 "거의 모든 것을 설명한다"며 시작했다. 이미지 여러 장과 그에 상응하는 글 여러 개가 있고, 그림에는 글 4개와 이미지 4개가 각각 대응한다. 예: "귀여운 고양이가 참치캔을 먹고 있어요"라는 글과 그에 상응하는 이미지 [08:42-09:39].
- N장의 이미지에 각각 이미지 인코더를 태워 N개의 feature를, 글에도 텍스트 인코더를 태워 N개의 feature를 얻는다. 이 둘을 내적하면 **N x N의 similarity 행렬**이 나온다. 대각 성분(1,1), (2,2), (3,3)은 **positive pair**(쌍이 맞는 것), 대각이 아닌 성분은 **negative pair**다 [09:39-10:54].
- "1번 이미지에는 강아지가 들어 있는데 2번 텍스트에는 고양이가 들어 있잖아요. 그 둘은 다른 내용이니 similarity가 낮아야 한다는 게 설계의 원리입니다" [10:54].
- 한 행에 softmax를 태워 cross-entropy를 쓴다. "물론 cross-entropy with logits를 쓰면 softmax를 따로 쓸 필요가 없죠". 이미지에서 텍스트로 가는 방향(행)과 반대로 텍스트에서 이미지로 가는 방향(열)의 cross-entropy를 구한다. 텍스트 1번이 여러 이미지 중 어디에 대응하는가, 이미지 1번이 N개의 텍스트 중 어디에 대응하는가라는 질문에 대한 답의 손실이다 [10:54-12:03].
- 두 손실을 평균 내어 쓴다. 이것을 전문 용어로 **symmetric InfoNCE**라고 부른다. InfoNCE 논문은 오래전에 나온 것이어서 CLIP 논문의 method 부분은 자세히 설명하지 않으니 궁금하면 InfoNCE 논문을 보라고 안내했다 [12:03-13:14]. (강의, 오인식 정리: 교수는 "InfoNCE의 N이 무엇의 약자인지 까먹었다"고 하고 넘어갔다.)
- 오른쪽 식 설명: 분자는 이미지 i와 같은 번호의 글 i(positive), 분모는 j를 1부터 N(배치 크기)까지 전부 합한 것이다. 반대 방향은 i와 j만 바꿨다 [13:14-14:12].
- 이렇게 학습하면 "이미지와 텍스트 사이의 내적만으로 둘의 similarity를 계산할 수 있는 텍스트 인코더와 이미지 인코더가 나온다는 게 **CLIP의 핵심 개념**"이다. 웹에서 이미지-텍스트 쌍을 많이 긁어모아 학습하는 이것을 contrastive pre-training이라고 부르고, **contrastive**는 "대조한다"는 뜻으로 "1번 이미지와 텍스트 1번부터 N번까지를 대조하는 학습"이라는 이름이다. CLIP이 **C**ontrastive **L**anguage-**I**mage **P**re-training의 줄임말이다 [14:12-15:22] (강의, 오인식 정리).

**쉽게 풀어 쓰기 (일)**: 한 배치는 N지선다 문제 N개다. 행 방향은 "사진 하나를 보고 N개 설명 중 짝 찾기", 열 방향은 "설명 하나를 보고 N장 사진 중 짝 찾기"다. 모델은 두 방향 시험을 동시에 푼다. 다 맞히려면 사진과 글이 서로의 짝을 가려낼 수 있도록 **같은 공간에서 가까이** 놓여야 한다. 학습이 끝나면 두 인코더가 같은 공간의 좌표계를 공유한다.

#### 토이 계산: 3 x 3 유사도 행렬에서 대칭 InfoNCE (일)

숫자는 이해용으로 필자가 만들었다. 계산은 슬라이드 수식 그대로다. 배치 N = 3, 코사인 유사도 행렬(행 = 이미지 I1..I3, 열 = 글 T1..T3):

```
         T1    T2    T3
  I1    0.8   0.3   0.1     <- 대각 0.8, 0.7, 0.6 = positive
  I2    0.2   0.7   0.4
  I3    0.1   0.3   0.6
```

**(a) t = 10 (온도 0.1)**: logit = 10 x s.

```
 logit   T1  T2  T3
  I1      8   3   1
  I2      2   7   4
  I3      1   3   6
```

*image -> text (행 softmax)*

- I1 행: exp = [2980.96, 20.09, 2.72], 합 3003.77, 확률 [0.9924, 0.0067, 0.0009]. 정답(T1) 확률 0.9924, 손실 -ln 0.9924 = **0.0076**.
- I2 행: exp = [7.39, 1096.63, 54.60], 합 1158.62, 확률 [0.0064, 0.9465, 0.0471]. 손실 **0.0550**.
- I3 행: exp = [2.72, 20.09, 403.43], 합 426.24, 확률 [0.0064, 0.0471, 0.9465]. 손실 **0.0550**.
- 평균 CE_i→t = (0.0076 + 0.0550 + 0.0550) / 3 = **0.0392**.

*text -> image (열 softmax)*

- T1 열 [8, 2, 1]: 정답(I1) 확률 0.9966, 손실 **0.0034**.
- T2 열 [3, 7, 3]: 정답(I2) 확률 0.9647, 손실 **0.0360**.
- T3 열 [1, 4, 6]: exp = [2.72, 54.60, 403.43], 합 460.75, 정답(I3) 확률 0.8756, 손실 **0.1328**.
- 평균 CE_t→i = (0.0034 + 0.0360 + 0.1328) / 3 = **0.0574**.

*대칭 손실* L = 1/2 (0.0392 + 0.0574) = **0.0483**.

**두 방향이 다른 이유**: 행 softmax는 글 3개를, 열 softmax는 이미지 3개를 경쟁 상대로 삼는다. T3의 열에서는 I2(0.4)가 비교적 높아서 hard negative가 되어 손실이 크다(0.1328). 한쪽 방향만 쓰면 반대쪽 구조는 학습되지 않으므로 평균한다.

**(b) t = 1 (온도 1)**: logit = s 그대로.

- 행 방향 손실은 [0.7434, 0.8533, 0.8533], 평균 **0.8167**.
- 열 방향 손실은 [0.7156, 0.8504, 0.8859], 평균 0.8173.
- 대칭 손실 L = **0.8170**.

온도 배율을 10에서 1로 낮추면(softmax가 평평해지면) 손실이 0.048에서 0.817로 **약 17배** 커진다. 같은 행렬인데도 "정답을 얼마나 확신하는가"가 완전히 달라진다. 확률이 평평하면(I1 행의 정답 확률이 0.4755) 정답 짝이 오답보다 훨씬 높은 점수를 받고 있는데도 손실이 크게 남는다.

**gradient로 보는 직관 (일)**: softmax cross-entropy의 로짓 gradient는 "예측 확률 - 정답 원-핫"이다. t = 10일 때 I1 행의 gradient는 [-0.0076, +0.0067, +0.0009], I2 행은 [+0.0064, -0.0535, +0.0471]이다. 정답 칸은 음수(점수를 올려라), 오답 칸은 양수(점수를 내려라)이고 **크기는 그 칸의 확률에 비례**한다. 이미 확신하는 행(I1)은 gradient가 거의 0이고, 헷갈리는 hard negative(I2의 T3, 0.0471)에 gradient가 몰린다. 그래서 온도 배율 t가 클수록 hard negative에 민감해진다.

**배치 크기가 중요한 이유 (일, 논문 수치)**: negative는 같은 배치의 **다른 샘플**이므로 배치가 클수록 풀 수 있는 N지선다의 선택지가 많아져 더 어려운 문제가 된다. CLIP이 배치 32,768을 쓴 이유다. 이때 유사도 행렬은 32,768 x 32,768 = 약 10.7억 칸이다. fp32로 쓰면 한 장이 약 4 GiB(fp16이면 2 GiB)다. 논문이 "유사도 계산의 분할(sharding)" 같은 기법을 따로 적은 이유가 이것이다.

**자주 하는 혼동**:

1. "negative 라벨이 따로 있나?" 없다. 같은 배치 안의 다른 쌍이 **공짜 negative**다.
2. "인코더가 하나인가?" 이미지용과 글용 **두 개**다. 출력 공간만 공유한다.
3. "벡터 길이도 의미가 있나?" 정규화를 하므로 방향(코사인)만 의미가 있다. 크기 정보는 온도 배율 t가 대신한다.
4. "배치 안의 다른 샘플은 전부 진짜 오답인가?" 그렇지 않다. 같은 배치에 강아지 사진 두 장과 비슷한 설명 두 개가 들어 있으면 서로를 negative로 취급하게 되어 약간의 노이즈가 생긴다(일). 웹 규모 데이터에서는 이것이 평균적으로 감수할 만한 노이즈로 취급된다.

#### 자기 점검 (2.1)

1. Q. 위 3 x 3 예에서 t = 10일 때 대칭 InfoNCE는? A. 1/2 x (0.0392 + 0.0574) = 0.0483.
2. Q. 온도를 10에서 1로 낮추면 손실이 왜 커지나? A. logit 차이가 줄어 softmax가 평평해져 정답 확률이 낮아진다(행 방향 0.039 -> 0.817).
3. Q. CLIP이 학습 때 두 인코더에 쓰는 텍스트 마스크는? A. causal(masked) self-attention, 문장 끝 [EOS] 위치 활성을 글 feature로 사용(논문).
4. Q. 행 방향 softmax와 열 방향 softmax는 각각 무엇을 묻나? A. 행: 이미지 하나에 맞는 글 찾기(N지선다), 열: 글 하나에 맞는 이미지 찾기.
5. Q. 이 손실에서 negative가 몇 개인가? A. 한 행당 N - 1개, 전체로는 N^2 - N개(논문 2.3절 표현).

### 2.2 CLIP으로 zero-shot 분류 (p10)

![p10 CLIP for Zero-shot classification. 왼쪽은 흐리게 처리된 (1) Contrastive pre-training 그림, 오른쪽에 (2) Create dataset classifier from label text(plane, car, dog, ..., bird → "A photo of a {object}." → Text Encoder → T1..TN), (3) Use for zero-shot prediction(강아지 사진 → Image Encoder → I1 → I1·T1..I1·TN, 파란 칸 I1·T3 → "A photo of a dog.")](figures/10_p10.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "CLIP for Zero-shot classification". 오른쪽 위에 "Class names → text prompts"와 `"a photo of a {class}."`, 오른쪽 아래에 "Predict: argmax cos(image, prompt)"가 적혀 있다.

**그림 읽기** (슬라이드 이미지): 왼쪽의 흐릿한 그림은 앞 슬라이드(p9)의 사전학습 그림이다. "이미 끝난 단계"라는 뜻으로 흐리게 처리했다. 오른쪽 그림은 두 단계다.

- **(2) Create dataset classifier from label text**: 왼쪽 상자에 클래스 이름 plane, car, dog, ..., bird가 나열되고 화살표가 "A photo of a {object}."라는 **템플릿 상자**로 들어간다. 템플릿의 {object} 자리에 각 클래스 이름을 끼워 N개의 문장을 만들고, 이 N개 문장을 **Text Encoder**에 넣어 벡터 T_1, ..., T_N을 얻는다(보라 칸).
- **(3) Use for zero-shot prediction**: 분류할 사진(숲 속의 검은 개 사진)을 **Image Encoder**에 넣어 벡터 I_1(초록 칸)을 얻고, I_1과 각 T_k의 내적 I_1·T_1, ..., I_1·T_N을 계산한다. 이 중 **가장 큰 칸**(파란 I_1·T_3)에 해당하는 문장 "A photo of a dog."가 예측이다.

**강의에서 교수가 한 말** (강의): "제일 간단하게 쓸 수 있는 곳은 이미지 classification입니다. 이 레이블 텍스트들, 예를 들어 plane, car 등의 클래스 레이블이 있잖아요. 'a photo of 어쩌고'의 어쩌고 자리에 클래스 이름을 다 집어넣는 겁니다. 그걸 텍스트 인코더에 태우면 클래스가 천 개였으면 T가 1번부터 천 번까지 있겠죠. 분류하고 싶은 이미지를 이미지 인코더에 태워서 나온 feature와 천 개의 텍스트 feature를 다 내적해서, 그중 similarity가 제일 높은 것이 이 이미지가 속할 클래스입니다" [15:22-16:43] (강의, 오인식 정리). "이미지 feature와 프롬프트 feature의 코사인 시밀러리티를 가장 크게 하는 인덱스가 3번이다, 그러면 3번 클래스가 정답이다"라는 예도 들었다 [16:43]. 그리고 CLIP이 "되게 많은 곳에 쓰인다"며, 지난 학기 이미지 생성 수업에서 CLIP으로 이미지를 편집했던 것을 상기시켰다 [17:19] (강의).

**왜 zero-shot이 되나 (일)**: 학습 때 분류 라벨이 아니라 **임의의 문장과 이미지를 정렬**했으므로, 학습에 없던 클래스 이름도 문장으로 만들어 같은 공간에 임베딩할 수 있다. 분류기의 "가중치"를 새로 학습하는 대신 **텍스트 인코더가 클래스 이름으로 분류기를 만들어 준다**. 클래스 목록을 바꾸면 분류기가 바로 바뀐다.

**프롬프트 템플릿 효과 (논문, 3.1.4절)**: 논문은 "A photo of a {label}."를 좋은 기본값으로 찾았고, 이 템플릿만으로도 ImageNet 정확도가 1.3% 오른다고 적는다. 데이터셋별 맞춤 템플릿(예: 애완동물에는 "A photo of a {label}, a type of pet.", 위성 사진에는 "a satellite photo of a {label}.")도 쓴다. 또 ImageNet에서는 서로 다른 맥락 프롬프트 80개를 **임베딩 공간에서 앙상블**(글 임베딩들을 평균)하여 기본 템플릿 대비 3.5% 추가 향상을 얻었고, 프롬프트 엔지니어링과 앙상블을 합쳐 ImageNet 정확도가 약 5% 오른다고 한다. 클래스 임베딩은 한 번 계산해 두고 재사용(캐시)하므로 추론 비용 증가가 없다. 단어 하나("dog")만 넣는 것보다 문장 형태가 나은 이유는, 학습 캡션이 대부분 문장 형태여서 입력 분포가 맞기 때문이다(일).

**headline 수치 (논문, 3.1.3절 표 1)**: ImageNet zero-shot 정확도가 이전 방법 Visual N-Grams의 11.5%에서 CLIP의 **76.2%**로 올랐고, ImageNet의 128만 개 라벨 학습 예제를 하나도 쓰지 않고도 원래 ResNet-50과 같은 성능이라고 한다. top-5는 95%다. 논문 2.5절은 "CLIP"이라고 부르는 결과가 ViT-L/14@336px 모델의 것이라고 밝힌다(표 1 자체는 모델명을 적지 않아서 이 귀속은 2.5절 문장에 근거한다).

**토이 (일)**: 클래스 3개의 텍스트 벡터와 이미지의 코사인이 [0.21, 0.33, 0.27]이다. argmax는 2번 클래스. 절대값 0.33이 작아 보여도 상대 비교만 한다. CLIP처럼 배율 t = 100을 곱하면 logit [21, 33, 27], softmax 확률은 2번이 1 / (1 + e^(-6) + e^(-12)) = 0.9975다. 이 확률은 "얼마나 확신하는가"일 뿐 클래스 이름이 틀리지 않았다는 보증이 아니다.

**자주 하는 혼동**: "zero-shot은 아무것도 학습하지 않았다는 뜻인가?" 아니다. **그 분류 작업의 라벨로는** 학습하지 않았다는 뜻이다. 사전학습 데이터 4억 쌍에 이미 비슷한 개념이 들어 있었을 수 있다. 그래서 "zero-shot"이 정말 처음 보는 개념이라는 뜻은 아니다(일).

#### 자기 점검 (2.2)

1. Q. CLIP으로 1000-클래스 분류를 하려면 텍스트 인코더를 몇 번 실행하나? A. 클래스 수만큼 1000번(한 번만 하고 캐시). 이미지는 이미지당 한 번.
2. Q. 예측 규칙은? A. argmax_k cos(image, prompt_k).
3. Q. "a photo of a {class}." 템플릿의 효과(논문)는? A. ImageNet에서 단어만 넣을 때보다 약 +1.3%, 80개 프롬프트 앙상블은 +3.5% 추가, 합쳐서 약 5%.

### 2.3 SigLIP: softmax를 pairwise sigmoid로 (p11)

![p11 SigLIP. 위쪽: CLIP의 두 softmax 항 식 → 굵은 화살표 → 이중합 pairwise sigmoid 식 -1/|B| Σ_i Σ_j log 1/(1 + e^{z_ij(-t x_i·y_j + b)}) (L_ij 밑줄 괄호). 아래쪽: CLIP과 같은 구조도(Text Encoder, Image Encoder, N x N 행렬). "Default vision encoder in recent VLMs"](figures/10_p11.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "SigLIP Sigmoid Loss for Language-Image Pre-Training". 부제 **"Softmax → pairwise sigmoid"**, 그리고 구조도 옆의 글 **"Default vision encoder in recent VLMs"**.

**그림 읽기** (슬라이드 이미지):

1. **위쪽 왼쪽 식**은 p9의 CLIP 손실(image→text softmax 항과 text→image softmax 항)이다.
2. **가운데 굵은 화살표**는 "이 식을 오른쪽 식으로 바꾼다"는 뜻이다.
3. **오른쪽 식**:

$$-\frac{1}{|\mathcal B|}\sum_{i=1}^{|\mathcal B|}\sum_{j=1}^{|\mathcal B|}\underbrace{\log\frac{1}{1+e^{\,z_{ij}(-t\,\mathbf x_i\cdot\mathbf y_j+b)}}}_{\mathcal L_{ij}}$$

   합이 **이중**(i와 j 모두 1부터 |B|)이고, 항 하나 L_ij가 **한 쌍(i, j)**의 손실이다. softmax의 분모(합)가 사라졌다. z_ij는 쌍의 라벨이다.
4. **아래쪽 그림**은 p9와 같은 네트워크다(인코더 구조 그대로). 즉 **인코더는 바뀌지 않고 손실만 바뀐다**.

**강의에서 교수가 한 말** (강의): "클립이 좋다고 해서 사람들이 많이 써왔는데, 되게 모든 것에 의문을 잘 제기하는 어떤 사람이 'softmax를 해서 N개의 클래스에 대해 cross-entropy를 하는 게 최적이 아닐 수도 있다'는 의문을 가지고 와서 만든 것이 SigLIP입니다. CLIP에서 **C 부분만** 식으로 바꾼 건데요, sigmoid loss를 사용해서 똑같은 짓을 한 겁니다" [17:19-18:35] (강의, 오인식 정리). "원래 1번 이미지가 대각선상에 positive pair가 있고 나머지 negative pair가 있었잖아요. N개를 한 번에 softmax를 태웠던 게 CLIP 방식인데, 이렇게 하지 말고 **pairwise sigmoid**를 하는 게 더 낫다는 것이 SigLIP입니다. pairwise라는 건 원래는 1번과 1부터 N번 전체였는데, 여기서는 1번과 1번, 1번과 2번, 1번과 3번, 이렇게 **쌍쌍이** 전부 따로 하는 겁니다" [18:35-19:56]. 식을 보면 모든 (i, j)에 대해 쌍을 다 달아 놓았고, 오른쪽 식은 sigmoid 식이다. 이렇게 바꿨더니 "아까 보여드렸던 zero-shot classification 등 pretrained 모델을 쓰는 다운스트림 태스크들에서 훨씬 잘 되더라"는 실험 검증까지 했다. 그리고 "SigLIP이 나온 후에 처음에는 사람들이 별로 안 좋아하다가 한 1년 지나고 나서부터는 **전부 다 SigLIP**을 쓰게 된 것 같다" [19:56] (강의, 오인식 정리).

**z_ij와 모든 쌍의 이진 분류 (논문)**: 논문(arXiv 2303.15343, Zhai 외, 2023)은 z_ij를 "이미지와 글이 짝이면 1, 아니면 -1"이라고 정의한다. 정규화는 1/|B|(1/|B|^2이 아님)이고 |B|^2개의 모든 쌍을 합한다.

#### 부호 규약 정리: 슬라이드 식의 b를 어떻게 읽을 것인가 (이 절을 꼭 읽을 것)

슬라이드 식을 글자 그대로 읽으면 지수는 z_ij(-t x·y + b)다. z = +1인 positive에서는 지수가 -t s + b이므로 손실은 log(1 + e^(-t s + b)) = log(1 + e^(-(t s - b)))다. **실효 logit이 t s - b**가 된다. 반면 논문의 Algorithm 1(구현)은 이렇다(논문 원문 그대로).

```
t = exp(t_prime)
zimg = l2_normalize(img_emb)
ztxt = l2_normalize(txt_emb)
logits = dot(zimg, ztxt.T) * t + b
labels = 2 * eye(n) - ones(n)   # -1 with diagonal 1
l = -sum(log_sigmoid(labels * logits)) / n
```

즉 **구현의 logit은 t s + b**다. 논문 3.2절에 인쇄된 식(슬라이드가 그대로 옮긴 식)과 Algorithm 1은 **b의 부호가 서로 다르다**. 그리고 논문 본문에서 "t'와 b를 각각 log 10과 -10으로 초기화한다"고 할 때의 b는 **구현 규약(logit = t s + b)에서의 b**와 일관된다(논문). 이 교재의 모든 예제와 설명은 다음 규약으로 통일한다.

> **구현 규약**: logit_ij = t · x_i·y_j + b, 손실 ℓ_ij = log(1 + exp(-z_ij · logit_ij)). "b를 음수로 둔다"는 말은 이 규약의 b가 음수(예: -10)라는 뜻이다. 슬라이드 식의 b는 이 규약의 -b로 읽는다.

**부호를 틀리면 어떻게 되나 (일, python으로 확인)**: 아래 토이(t = 10, b = -5)에서 슬라이드 식을 **글자 그대로** 쓰면(실효 logit = 10 s + 5) 총합 44.007, L = 14.669가 나온다. 구현 규약(logit = 10 s - 5)에서는 총합 1.1408, L = 0.3803이다(항별 4자리 반올림 합은 1.1407, 0.3802로 표기하기도 한다). 약 39배 차이다. 그래서 규약을 먼저 확인해야 한다.

#### 토이 계산: 같은 3 x 3 행렬에 SigLIP 손실 (일)

t = 10, 구현 규약의 b = -5 (둘 다 필자가 정한 값). logit = 10 s - 5:

```
 logit   T1   T2   T3
  I1      3   -2   -4
  I2     -3    2   -1
  I3     -4   -2    1
```

쌍별 손실 ℓ_ij = log(1 + exp(-z_ij · logit_ij)):

- **positive (z = +1, 대각)**: ln(1 + e^-3) = 0.0486, ln(1 + e^-2) = 0.1269, ln(1 + e^-1) = 0.3133. 합 0.4888.
- **negative (z = -1, 비대각)**: 손실 = ln(1 + e^(logit)).
  - I1: (T2) ln(1 + e^-2) = 0.1269, (T3) ln(1 + e^-4) = 0.0181.
  - I2: (T1) ln(1 + e^-3) = 0.0486, (T3) ln(1 + e^-1) = 0.3133 (hard negative).
  - I3: (T1) 0.0181, (T2) 0.1269.
  - 합 0.6519.
- 총합 = 1.1408 (반올림 합 1.1407), 1/|B| = 1/3, **L_SigLIP = 0.380**.

**관찰**:

1. positive 3개 + negative 6개 = **9개의 독립 이진 분류**. softmax처럼 "합이 1이 되도록 경쟁"하지 않으므로 한 행 안에서 여러 개가 동시에 높아도 서로를 억누르지 않는다.
2. I2-T3(유사도 0.4)는 hard negative라서 손실 0.3133으로 가장 큰 기여를 한다. CLIP에서도 같은 위치(T3 열)의 손실이 0.1328로 가장 컸다. 둘 다 어려운 negative에 gradient를 몰아준다.
3. softmax는 "정답이 오답보다 충분히 높은가"의 **상대** 비교이고, sigmoid는 "이 쌍이 절대적으로 맞다/틀리다"의 **절대** 판정이다. 그래서 절대 점수의 기준선(bias b)이 필요해졌다.

**bias b와 t의 초기값이 왜 중요한가 (논문 + 일 계산)**: 논문 3.2절은 "초기화 시점에는 많은 negative가 만드는 심한 불균형이 손실을 지배해서 이 편향을 바로잡으려는 큰 초기 optimization step이 생긴다"고 설명하며, 학습 가능한 bias b를 두고 t' = log 10(t = 10)과 b = -10으로 초기화한다고 한다. 숫자로 확인하자(일).

- 배치 N = 32,768, 유사도가 0인 초기 상태를 생각한다. positive는 N개, negative는 N^2 - N개(약 10.7억 개)다.
- **b = 0이면**: 모든 쌍의 logit이 0이므로 sigmoid(0) = 0.5다. 로짓 gradient 크기는 모두 0.5이고, negative 쪽 총 gradient 질량은 positive의 **N - 1 = 32,767배**다. 모델은 초기에 "전부 negative로 내려라"는 신호에 압도된다.
- **b = -10이면**: 아무 정보가 없는 쌍(유사도 0)의 logit이 -10이고 sigmoid(-10) = 4.54e-5다. 이 값이 실제 positive 비율 1/N = 3.05e-5와 같은 자릿수다. negative의 gradient 질량은 약 4.87만, positive의 것은 약 3.28만으로 **약 1.5 : 1**이 된다. 즉 "초기에는 대부분의 쌍이 negative"라는 사전확률(prior)을 bias가 미리 깔아 주어 negative와 positive의 gradient 균형이 맞는다.

이 계산은 논문 문장 "training starts roughly close to the prior and does not require massive over-correction"의 수치적 의미를 보여 준다(필자의 해석, 논문은 이 숫자를 계산해 보여 주지는 않는다).

**왜 sigmoid는 배치 전체 정규화가 필요 없나 (논문)**: softmax의 분모 Σ_j e^(t x_i·y_j)는 배치 안의 **모든 샘플**을 알아야 계산된다. 여러 장치에 배치를 나눠 놓았다면 모든 장치의 feature를 all-gather로 모아야 하고, 행과 열 두 방향이 모두 필요하다. sigmoid 항 ℓ_ij는 (i, j) **한 쌍만** 보면 된다. 논문 3.3절의 **chunked 구현**: 장치 하나가 자기 배치의 로컬 positive와 로컬 negative(b - 1개)에 대한 손실을 먼저 계산하고, 글 feature를 다음 장치로 돌려(collective permute) 반복하며 합을 누적한다. "all-gather가 없고, 한순간에 실체화되는 것은 작은 b x b 블록뿐"이며 메모리가 |B|^2에서 b^2(b = |B| / 장치 수)로 줄어든다. 이 방식으로 **100만 이상의 배치**를 적은 장치로 학습할 수 있었다고 한다.

**배치 크기와 성능 (논문 4절)**: 배치가 16k보다 작으면 sigmoid가 softmax를 큰 차이로 앞서고, 배치가 커질수록 softmax가 따라잡는다. SigLIP은 **배치 32k에서 최고 성능**이고 softmax는 최적에 98k가 필요했으며 그래도 sigmoid 계열을 넘지 못했다. 307k는 둘 다 해쳤다. 또 4개의 TPU-v4 칩에서 Base SigLIP은 배치 4096을 올릴 수 있었으나 같은 크기의 CLIP은 2048이었다고 한다. 논문 abstract의 headline은 "TPUv4 4개로 2일 만에 SigLiT가 ImageNet zero-shot **84.5%**"다.

**CLIP vs SigLIP 비교표**:

| 항목 | CLIP | SigLIP |
|---|---|---|
| 손실 | 대칭 InfoNCE (softmax CE, 행 + 열) | pairwise sigmoid (이진 CE, 모든 쌍) |
| 정규화 | 배치 전체 (분모 합) | 없음 (쌍별 독립) |
| 라벨 | 대각 = 정답 | z_ij = +1 (대각) / -1 (그 외) |
| 추가 파라미터 | 온도 t | 온도 t와 bias b (t' = log 10, b = -10 초기값, 논문) |
| 메모리/통신 | 전체 N x N 로짓, all-gather | chunked, b^2 블록, all-gather 없음 |
| 위치 | 초기 표준, LLaVA의 비전 인코더 | 슬라이드: "Default vision encoder in recent VLMs", Janus의 이해 쪽 인코더 |

**혼동 방지**: "SigLIP은 새로운 모델 구조인가?" 아니다. 슬라이드 그림에서 보듯 인코더는 같고 **손실만** 바뀌었다(교수: "C 부분만 식으로 바꾼 것").

#### 자기 점검 (2.3)

1. Q. SigLIP에서 z_ij는 무엇인가? A. 쌍이 맞으면 +1, 아니면 -1. 모든 (i, j)를 독립 이진 분류한다.
2. Q. 이 장의 SigLIP 예제 부호 규약은? A. logit = t x·y + b, 손실 log(1 + exp(-z logit)). 슬라이드 식의 b 부호는 반대로 읽는다(논문 Algorithm 1과 일치).
3. Q. t = 10, b = -5에서 위 3 x 3 행렬의 L은? A. 약 0.380.
4. Q. b를 큰 음수(-10)로 초기화하는 이유는? A. 초기에 negative가 N^2 - N개로 압도적이어서 b = 0이면 negative gradient가 positive의 N - 1배가 된다. b = -10이면 아무 정보 없는 쌍의 확률이 sigmoid(-10) = 4.5e-5로 실제 positive 비율 1/N 근처가 되어 균형이 맞는다.
5. Q. sigmoid 손실이 큰 배치를 쉽게 하는 이유는? A. 쌍 하나만 보면 되어 분모 정규화(all-gather)가 필요 없고, chunked 구현으로 메모리가 b^2로 준다.

### 2.4 CLIP과 SigLIP의 한계 (p12)

![p12 Limits of CLIP & SigLIP. One global vector per image / Weak at counting, spatial relations, fine-grained grounding / Text encoder behaves like a bag of words / → Need a language model that reads visual tokens](figures/10_p12.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Limits of CLIP & SigLIP". 네 줄이다.

1. One global vector per image
2. Weak at counting, spatial relations, fine-grained grounding
3. Text encoder behaves like a bag of words
4. → Need a language model that reads visual tokens

**그림 읽기** (슬라이드 이미지): 그림 없이 네 줄만 있다. 1-3번이 **원인과 증상**이고 4번이 **결론**이다. 이 슬라이드가 2절(대조 표현)에서 3절(VLM)로 넘어가는 다리다.

**강의에서 교수가 한 말** (강의) [20:08-24:00]:

1. **글로벌 벡터 하나**: "이미지에 대해 그냥 글로벌 벡터 하나만 뽑는 겁니다. 이 이미지에는 강아지가 들어 있죠. 근데 강아지 말고도 들어 있는 게 또 있습니다. 잔디밭도 들어 있죠. 이미지에는 꼭 하나의 대상만 들어 있는 게 아니고 여러 개가 들어 있을 텐데, 이 전체를 하나의 벡터로 나타내는 게 과연 잘할까."
2. **counting**: 이미지에 강아지를 10마리 넣어 놓고 "a photo of one dog", "two dogs", "three dogs" 같은 프롬프트로 분류하면 될 것 같은데 "그런 거 잘 못 합니다." 강아지 하나, 둘, 셋의 이미지와 "one, two, three" 문장 사이의 유사도 행렬이 **대각이 높아야** 하는데 그렇지 않다 [21:21-22:37].
3. **spatial relation**: "고양이가 강아지 왼쪽에 있다/오른쪽에 있다" 같은 것도 잘 못 맞춘다.
4. **fine-grained grounding**: 택시 뒤에 매달려 다림질하는 사람 사진에서 "이 아저씨가 어디에 있나요?"라고 물으면 "택시 뒤에 매달려 있다"처럼 대답할 수 있어야 하는데 CLIP/SigLIP은 못한다 [22:37].
5. **bag of words**: 텍스트 인코더가 언어 모델이 보통 갖는 능력이 아니라 단어들을 "통으로" 넣은 것 같은 역할을 한다. 같은 단어로 이루어졌지만 순서에 따라 의미가 전혀 다른 문장(교수의 예는 전사에서 심하게 깨져 "I ride horses"와 "horses ride I" 같은 종류로 복원하는 것이 문맥에 맞다. 추정)을 구분하지 못한다 [22:37-24:00] (강의, 오인식 정리).
6. **결론**: "이런 한계들을 놓고 보니까 CLIP이나 SigLIP 같은 형태가 아니라 **LLM 계열처럼 visual input을 처리해야겠다**고 사람들이 생각하기 시작했다" [24:00] (강의).

**왜 이런 한계가 생기나 (일)**:

- 대조 학습의 목표는 "이 이미지 **전체**가 이 캡션과 맞는가"라는 **전역 매칭**뿐이다. 개수, 위치, 단어 순서를 몰라도 손실을 낮출 수 있다(지름길, shortcut). 웹 캡션이 대부분 짧고 개수나 위치를 거의 서술하지 않는다는 것도 원인이다.
- 이미지당 벡터 하나는 **정보 병목**이다. "강아지 10마리"와 "강아지 1마리"가 비슷한 임베딩이 되기 쉽다.
- CLIP 텍스트 인코더는 문장을 벡터 하나로 만든다. 문장의 구조(누가 누구를 타는가)를 풀어 쓰는 구조가 아니다.

**bag of words 작은 예 (일)**: {dog, bites, man}이라는 단어 주머니로 보면 "dog bites man"과 "man bites dog"는 똑같다. 의미는 정반대인데 벡터가 거의 같으면 이미지와의 코사인도 같다. 이런 문장 쌍이 학습 데이터에서 거의 나오지 않으므로 모델이 구분할 압력을 받지 않는다.

**이 한계가 VLM 설계에 어떤 영향을 주나 (논문 + 일)**: CLIP/SigLIP 전체를 버리는 것이 아니다. 3절의 VLM들은 **CLIP이나 SigLIP의 비전 인코더를 눈으로 그대로 가져다 쓴다**. 다만 이미지 전체를 요약한 벡터 하나가 아니라 **패치별 feature(격자 전체)**를 꺼내 LLM에게 준다. LLaVA 논문은 CLIP ViT-L/14의 "마지막 Transformer 층의 앞뒤 grid feature"를 실험했고 ScienceQA 실험에서는 마지막 층 바로 앞 층 feature가 90.92로 마지막 층 89.96보다 좋았다고 적고, 이유를 "CLIP의 마지막 층 feature는 전역적이고 추상적인 성질에, 그 앞 층은 국소적인 성질에 더 집중하기 때문"이라고 설명한다(논문). 이것이 한계 1번(전역 벡터)을 우회하는 구체적 방법이다. 그리고 한계 3번(bag of words)과 counting/spatial 문제는 **LLM이 시각 토큰을 문장처럼 읽으며 추론**하는 것으로 풀려고 한다(교수의 결론). 이후 모든 장의 모델이 이 구조다.

#### 자기 점검 (2.4)

1. Q. 슬라이드 p12가 든 CLIP/SigLIP의 한계 세 가지와 결론은? A. 이미지당 글로벌 벡터 하나 / counting, 공간 관계, fine-grained grounding에 약함 / 텍스트 인코더가 bag of words처럼 동작 / 결론: 시각 토큰을 읽는 언어 모델이 필요.
2. Q. 교수의 counting 예는 무엇을 보여 주려는 것인가? A. "one dog, two dogs..." 프롬프트와 1마리, 2마리 이미지로 유사도 행렬을 만들면 대각이 높아야 하는데 그렇지 않다는 것.
3. Q. LLaVA가 CLIP의 마지막 층 직전 feature를 쓴 이유(논문)는? A. 마지막 층은 전역/추상적 성질, 그 앞 층은 국소적 성질에 집중하기 때문.

---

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

**강의에서 교수가 한 말** (강의): 교수는 이 사진으로 질문을 던졌다. "여기서 뭐가 이상한가요? 보시면 대충 아실 만하죠. 택시 트렁크 뒤에 매달려서 다림질을 하고 있습니다" [24:00-25:08] (강의, 오인식 정리). 그리고 "이런 걸 과연 잘 맞출 수 있는지 해보려고 하는데, 대충의 틀은 이렇습니다. 뼈대는 LLM이고, 비전 인코더를 무언가 연결하는 애를 달아서 LLM에 집어넣는 거예요" [25:08]라고 이어 가며 3절 전체의 구조를 소개했다. 즉 이 표는 "VLM이 풀어야 하는 문제의 본보기"이고, p12의 결론("시각 토큰을 읽는 언어 모델이 필요하다") 바로 다음에 놓인 장면이다.

**왜 이 예가 CLIP으로는 안 되나 (일)**: "이 이미지에서 무엇이 특이한가?"는 이미지 전체와 짧은 글 하나의 유사도를 재는 문제가 아니다. 이미지의 여러 부분(택시, 다림판, 사람의 위치와 자세)을 **관계로 엮어 추론**하고 그것을 **문장으로 생성**해야 한다. 이것이 p12의 "Need a language model that reads visual tokens"의 구체적 사례다.

### 3.2 공통 템플릿과 세 가지 설계 선택 (p14)

![p14 A common template. 위 왼쪽: Vision encoder ↓ Connector ↓ LLM. 위 오른쪽 Design choices: How many visual tokens? / Where to inject: input or cross-attention? / What to freeze? 아래 구조도: X_v Image → Vision Encoder(파랑) → Z_v → Projection W(주황) → H_v(흰 토큰 3개), X_q Language Instruction → H_q(회색 토큰 3개) → Language Model f_φ(연두색 띠) → Language Response X_a(초록 토큰 3개)](figures/10_p14.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "A common template". 왼쪽 열에 세로로 **Vision encoder → Connector → LLM**이 있고, 오른쪽 열에는 "Design choices"로 세 질문이 있다.

1. **How many visual tokens?**
2. **Where to inject: input or cross-attention?**
3. **What to freeze?**

**그림 읽기: 블록 하나씩** (슬라이드 이미지): 그림은 아래에서 위로 흐른다.

1. **X_v (Image)**: 맨 아래의 입력 이미지.
2. **Vision Encoder (파란 상자)**: 이미지를 feature Z_v로 바꾼다. 사전학습된 모델(CLIP/SigLIP 등)이며 LLM과 무관하게 학습되었다.
3. **Projection W (주황 상자)**: 둥근 화살표 Z_v → H_v로 보이듯 Z_v를 LLM의 토큰 공간으로 보내는 층이다. 결과 H_v가 **시각 토큰**이다(그림의 흰 칸 3개는 개수를 예시한 것).
4. **X_q (Language Instruction)**: 사용자의 글 지시. 토크나이저와 임베딩을 거쳐 H_q(회색 칸 3개)가 된다.
5. **Language Model f_φ (연두색 띠)**: 시각 토큰 H_v와 글 토큰 H_q를 **한 줄로** 입력받는다. 그림에서 6개 칸 모두에서 위로 올라가는 선이 있다.
6. **X_a (Language Response, 초록 칸)**: LLM이 한 토큰씩 생성한 답.

**데이터 흐름** (슬라이드 이미지 + 논문): 이 그림은 LLaVA 논문의 Figure 1(네트워크 구조)과 같은 표기를 쓴다.

1. 이미지 X_v → 비전 인코더 g → Z_v = g(X_v) (패치 격자의 feature).
2. H_v = W · Z_v (논문 식 (1), 선형 투영 W가 Z_v를 "언어 임베딩 토큰"으로 바꾼다).
3. 글 지시 X_q → 토크나이저/임베딩 → H_q.
4. [H_v ; H_q]를 이어 붙여 LLM f_φ에 넣고 답 X_a를 자기회귀로 생성한다.

**텐서 모양 예 (일; LLaVA-1.5 7B급 가정)**: CLIP ViT-L/14-336의 패치 feature Z_v는 [576, 1024]다(24 x 24 격자, ViT-L의 폭 1024). W가 이것을 LLM 은닉 차원(Vicuna-7B는 4096)으로 보내면 H_v는 [576, 4096]이다. 질문이 20 토큰이면 H_q는 [20, 4096], LLM이 받는 입력은 [596, 4096]이다. 슬라이드 그림은 모양을 적지 않았다(슬라이드에 표시 없음). 위 숫자는 필자의 가정이다.

**강의에서 교수가 한 말** (강의): "랭귀지 모델 f_φ(교수는 이 기호를 읽다가 파이인지 피이인지 헷갈린다며 '파이라고 하겠습니다'라고 했다) 라는 베이스 모델을 가져다 놓고, 원래 단어가 들어갈 자리에 어떤 이미지를 집어넣으려고 하는 겁니다. 예를 들어 '나폴레옹이 몇 년도에 태어났나요?' 하면 그걸 대답해 주는 모델인데, 그 단어 자리에 이미지를 넣는 거죠. 그 이미지를 어떤 비전 인코더에 태워서 feature가 나올 텐데, 그 feature는 랭귀지 모델에 딱 맞지는 않습니다. 비전 인코더는 프리트레이닝된 것을 가져다 쓸 텐데 걔는 랭귀지 모델이랑 전혀 관련이 없으니까요. 그래서 그 둘을 연결시켜 줄 **projection**, 즉 한 스페이스에서 다른 스페이스로 보내는 작업을 하는 projection layer를 거쳐서 토큰으로 준비하면 됩니다. 오른쪽에는 image instruction이 있는데, 이 이미지와 관련 있는 instruction을 주면 그에 대한 language response를 뱉는 방식으로 VLM들을 만들었습니다" [25:08-26:23] (강의, 오인식 정리).

**세 가지 설계 질문 (강의 + 일)**: 교수는 설계할 때 고려할 것을 이렇게 열거했다 [26:23-28:01].

1. **시각 토큰을 몇 개 쓸 것인가.** "옛날 모델들은 분류 모델이면 해상도를 224 x 224로 고정하고 이랬잖아요. 근데 여기서도 과연 그렇게 할 것인가."
2. **이미지를 어디에 어떻게 집어넣을 것인가.** "그냥 이미지랑 똑같이 집어넣을 것인가, 아니면 무언가 다른 방식을 쓸 것인가."
3. **무엇을 freeze할 것인가.** "랭귀지 모델을 아예 프리즈할 것인가, 아니면 비주얼 인코더를 프리즈할 것인가."

이 세 질문이 이후 모든 모델을 구분하는 기준이다. 교수는 "세 가지 정도의 VLM을 보여 드리면서 큰 틀을 이해시켜 드리려고 한다"고 했다 [27:22]. 아래 미리 보기 표는 슬라이드 p20과 논문 확인을 합친 필자의 요약이다(일).

| 모델 | ① 시각 토큰 수 | ② 주입 위치 | ③ freeze |
|---|---|---|---|
| Flamingo | 64 (고정) | LLM 블록 사이의 gated cross-attention | 비전 인코더와 LM 모두 frozen (resampler, xattn만 학습) |
| BLIP-2 | 32 (고정) | 입력 앞에 soft prompt로 붙임 | 인코더와 LLM 모두 frozen (Q-Former만 학습) |
| LLaVA(-1.5) | 576 (336 px) | 입력 줄에 이어 붙임 | 인코더 frozen, 1단계 LLM frozen, 2단계 LLM 학습 |
| Qwen2-VL | 가변 (해상도에 따라) | 입력 줄에 이어 붙임 | 3단계에 걸쳐 단계마다 다름 (3.7절) |

**왜 "작은 변환기 하나 + 큰 모델 둘 재사용"인가 (일)**: 비전 인코더와 LLM은 이미 막대한 데이터로 잘 학습된 큰 모델이다. 이 둘을 버리고 처음부터 이미지-텍스트 모델을 학습하는 것은 낭비다. connector는 두 큰 모델 사이의 "통역"만 담당하므로 작고 빨리 학습된다. 이것이 3.5절 LLaVA와 4절의 학습 레시피가 성립하는 이유다.

**주의 (논문)**: 위 "프로젝션 W + LLM이 이어 붙여 읽는다"는 것은 LLaVA 계열의 구조다. Flamingo와 BLIP-2는 이 그림에서 W 자리에 더 복잡한 모듈(Resampler, Q-Former)이 들어간다. p14는 이 "공통 틀"에서 W가 무엇이든 가능하다는 점을 보여 주는 추상화다.

#### 자기 점검 (3.2)

1. Q. p14의 세 설계 선택은? A. 시각 토큰 몇 개, 어디에 주입(input vs cross-attention), 무엇을 freeze.
2. Q. H_v는 어떻게 만들어지나? A. 비전 인코더 출력 Z_v에 projection W를 적용(H_v = W Z_v). LLM 입장에서는 단어 임베딩과 똑같은 d차원 벡터다.
3. Q. 336 x 336 이미지, 질문 20 토큰이면 LLM 입력 길이는? A. 576 + 20 = 596 토큰(일).

### 3.3 Flamingo (p15)

![p15 Flamingo. 왼쪽: Frozen vision encoder (NFNet) / Perceiver Resampler: Variable number of features → 64 tokens / Learned latent queries cross-attend to features / Same module for images and video frames. 오른쪽 구조도(범례: 파란 눈송이 = Pretrained and frozen, 연보라 = Trained from scratch): 아래 Interleaved visual/text data → 각 이미지마다 Vision Encoder(눈송이) → Perceiver Resampler(보라) → 위쪽 LM block(눈송이)과 GATED XATTN-DENSE(보라)가 번갈아 n개 → Output: text "a very serious cat."](figures/10_p15.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Flamingo". 왼쪽 글 네 줄:

- Frozen vision encoder (NFNet)
- Perceiver Resampler: Variable number of features → 64 tokens
- Learned latent queries cross-attend to features
- Same module for images and video frames

오른쪽 구조도는 DeepMind 논문의 Figure다. 슬라이드에서 교수가 강조한 것은 "입력 방식, 비전 인코더가 frozen이라는 점, Perceiver Resampler의 64 토큰, 그리고 시각 정보가 LLM에 들어가는 gated cross-attention의 존재"다.

**입력과 출력 (논문)**: 입력은 **interleaved visual/text data**(이미지와 글이 번갈아 나오는 열)이고 출력은 글이다. 그림의 예에서는 [강아지 사진] "This is a very cute dog." [고양이 사진] "This is"가 입력이고, 모델이 "a very serious cat."를 이어서 쓴다. 한 프롬프트 안에 몇 개의 (이미지, 글) 예시를 넣고 마지막 질문에 답하게 하면 **few-shot in-context learning**이 된다. 이것이 Flamingo의 목표였다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지, 범례 기준):

1. **Interleaved visual/text data (맨 아래 회색 띠)**: 강아지 사진 + "This is a very cute dog." + 고양이 사진 + "This is" 같은 입력.
2. **Processed text (그 위의 흰 띠)**: `<image> This is a very cute dog.<image> This is`. 이미지 자리에 특수 토큰 `<image>`를 넣은 글이다. 이 글이 LM의 입력이 된다.
3. **Vision Encoder (파랑, 눈송이)**: 이미지마다 하나씩. **Frozen**. 눈송이 기호가 "Pretrained and frozen"이다.
4. **Perceiver Resampler (연보라)**: 비전 인코더의 feature(개수 가변)를 받아 **항상 64개 토큰**으로 만든다. 연보라는 "Trained from scratch"다.
5. **GATED XATTN-DENSE (연보라) + LM block (파랑, 눈송이)**: 큰 파란 영역 안에서 LM block(frozen)과 gated xattn-dense(학습)가 1st부터 n-th까지 번갈아 쌓인다. Resampler의 출력이 화살표를 따라 각 GATED XATTN-DENSE 층으로 들어간다. 즉 **시각 토큰은 입력 줄에 이어 붙지 않고** LM 블록 사이의 cross-attention 경로로만 들어간다.
6. **Output: text (맨 위 분홍 띠)**: LM이 다음 글 "a very serious cat."를 생성한다.

**강의에서 교수가 한 말** (강의) [28:01-33:50]:

- "플라밍고라는 이게 DeepMind에서 나온 모델입니다. 오른쪽 아래에 있는 게 이걸 사용할 때의 방식인데요. 이미지를 하나 넣고, 이건 매우 귀여운 강아지, 또 이미지가 나오고 '이것은'이라고 하면 '매우 심각한 고양이'라고 답이 나오기를 기대하도록 틀을 짜 놨습니다." 입력 방식을 **interleaved visual text data**라고 부른다. 이미지 하나, 텍스트 하나, 이미지 하나, 텍스트 하나 하는 식으로 "띄엄띄엄" 넣는다는 뜻이다 [28:01].
- 비전 인코더는 당시 잘 되던 **NFNet**을 쓰고 "학습하지 않고 얼려 놨다" [28:01-29:30].
- **Perceiver Resampler**: "perceiver는 인식하는 애라는 뜻이고 resampler는 이 샘플링까지 같이 하는 애라는 뜻이다. 이미지의 크기가 어떻게 되든 간에 **항상 똑같은 개수의 토큰**을 내도록 되어 있다. 64 토큰이라고 써 놓았는데, 이미지 해상도가 항상 똑같은 게 들어오지 않잖아요. 큰 이미지면 패치화할 때 토큰 개수가 많고 작은 이미지면 작을 텐데, 입력 이미지의 토큰 개수가 많든 적든 상관없이 항상 똑같은 개수의 토큰이 되도록 해주는 resampling 작업" [29:30-30:50].
- **작동 원리** (교수의 설명, 그림 대신 말로): "이미지가 인코더를 거치고 나면 패치 feature 몇 개가 됩니다. 예를 들어 7개라고 하죠. 이 토큰들을 **key, value**로 하고, **정해진 개수의 query**를 두어서 cross-attention을 하고 나면 결과가 **query 개수만큼** 나오겠죠. 토큰이 더 많아져도 여전히 똑같은 연산을 거치면 똑같은 개수가 나옵니다. 이 query를 **learnable하게 설정**해서 네트워크와 함께 학습되도록 하면, 이미지 중에서 필요한 것들을 잘 골라다가 LLM으로 보내 주는 애가 되는 거예요. 예를 들어 attention weight가 가운데 3개쯤에서 높게 나왔다고 치면 이 query는 이 세 개를 샘플해서 내주고, 다음 query는 이만큼 합쳐서, 그다음 query는 얘네 둘을 합쳐서 내주는, **샘플링하는 것과 비슷한** 거예요. 그래서 resampler라고 부릅니다. 이런 원리는 여기저기 cross-attention에서 계속 쓰이니까 잘 기억해 두시면 좋고요" [30:50-32:58].
- **gated cross-attention**: "게이티드 어텐션 덴스 레이어라는 걸 붙여서 LM에 집어넣었습니다. 이 논문에서도 중요하게 다루는 건데 오늘 수업 흐름상은 별로 중요하지 않아서 뺐습니다. 핑크색 부분이 학습되는 거고, 파란색 부분은 얼려 놨습니다" [32:58-33:50].
- **비디오**: "이게 원래 이미지를 위해서 나온 건데 비디오를 위해 쓴다면 그 비디오의 프레임들을 그냥 넣으면 됩니다. 이미지 크기가 어떻게 되든 상관없다고 했잖아요. 비디오도 1초짜리냐 10초짜리냐에 따라 토큰의 개수가 매우 달라질 텐데, 토큰의 개수가 달라져도 상관없이 **항상 고정된 개수(여기서는 64)**로 포함되기 때문에 비디오도 입력받을 수 있는 유연한 모델로서의 성질이 있습니다" [33:50] (강의, 오인식 정리).

**Perceiver Resampler 상세 (논문, arXiv 2204.14198, Alayrac 외, 2022)**:

| 항목 | 내용 | 위치 |
|---|---|---|
| 비전 인코더 | NFNet(Normalizer-Free ResNet) **F6**. CLIP의 two-term contrastive loss로 (이미지, 글) 데이터에 **사전학습한 뒤 frozen**. 마지막 stage의 2D 격자 feature를 1D로 펼쳐 사용. 파라미터 약 435M | 2.1절, 표 5 |
| 비디오 입력 | **1 FPS**로 프레임을 샘플링해 각각 독립적으로 인코딩하고 3D 시공간 feature 격자를 만든 뒤 **학습되는 시간 임베딩**을 더한다. 공간 위치 임베딩은 쓰지 않고 시간 임베딩만 쓴다. 이 feature를 1D로 펼쳐 Resampler에 입력 | 2.1절, A.1.1 |
| Resampler 크기 | 6층, 폭 D = 1536, head 16, squared-ReLU, key/value 차원 96. latent query **64개**. 약 194M 파라미터 | A.1.4 표 4, 표 5 |
| K/V 구성 | Perceiver나 DETR과 달리 학습된 latent에서 계산한 key/value를 **시각 feature의 key/value 뒤에 이어 붙인다**(concat). 약간 더 좋았다고 한다 | 2.1절, 그림 5 캡션 |
| 출력 개수 | latent의 개수 = 출력 토큰 수 = 64 | 2.1절 |

**shape으로 보면 (논문 + 일)**: 시각 feature X_f는 [S, D_v]다(S는 프레임 수 x 격자 칸 수로 가변). latent Q는 [64, D]. K와 V는 [X_f의 투영 ; latent의 투영] 즉 [S + 64, D]. 점수 [64, S + 64], 출력 [64, D]. S가 100이든 10,000이든 출력은 [64, D]다. 논문은 이 Perceiver 방식이 단순 MLP나 vanilla Transformer resampler보다 낫다는 ablation(표 3 vi)도 보인다. 영상의 경우 위 논문 문장("frames ... are flattened to 1D before being fed to the Perceiver Resampler")에 따르면 **프레임들의 feature를 함께 한 번 넣어 64 토큰을 얻는 것**으로 읽힌다. 교수의 "비디오가 1초든 10초든 64개"라는 말과 일치한다. (프레임마다 따로 64 토큰을 만들지는 확인하지 않았으며 구현 세부는 확인 불가. 어느 쪽이든 "토큰 수가 입력 길이와 분리된다"는 성질은 같고, 대신 긴 영상일수록 한 토큰이 담는 정보가 희석된다. 일.)

**GATED XATTN-DENSE 상세 (논문 2.2절)**: LLM(Chinchilla 계열)의 층 사이에 새로 넣는 모듈은 두 부분이다. (1) cross-attention(Q는 언어 토큰, K와 V는 Resampler의 시각 토큰), (2) 그 뒤의 dense feed-forward. 그리고 이 새 층의 **출력에 tanh(α)를 곱해서** residual에 더한다. α는 층마다 학습되는 스칼라이고 **0으로 초기화**한다.

**토이 (일)**: α = 0이면 tanh(0) = 0이라 새 층이 잔차에 0을 더한다. 즉 **학습 시작 시점에는 모델 출력이 사전학습된 LM과 정확히 같다**(논문 표현). α가 학습으로 0.5가 되면 tanh(0.5) = 0.462, 2가 되면 0.964로 시각 정보가 점점 더 섞인다. 이렇게 하면 randomly 초기화된 새 층이 사전학습된 LM의 지식을 학습 초기에 망가뜨리지 않는다. 논문 ablation(표 3 iii)에서 tanh gating을 빼면 전체 점수가 4.2% 떨어지고 학습이 불안정해졌다.

**어디를 학습하나 (논문 2.2절, 표 5)**:

| 구분 | 파라미터 | 학습? |
|---|---|---|
| NFNet-F6 비전 인코더 | 435M | frozen |
| LM (Chinchilla 1.4B / 7B / 70B → Flamingo-3B / 9B / 80B) | 1.4B / 7.1B / 70B | frozen |
| Perceiver Resampler | 약 194M | 학습 |
| GATED XATTN-DENSE | 3B 모델 1.2B, 9B 모델 1.6B, 80B 모델 약 10B (본문은 1.4B/1.8B로 적어 표와 어긋남) | 학습 |

LM을 풀어서 학습하면 오히려 나빠졌다(표 3 viii: 처음부터 학습하면 -12.9%). 단, 교수가 말한 것처럼 LM은 "얼렸다고는 하지만 블록 사이에 모듈을 끼워 넣었으므로 엄밀하게는 LLM을 조금 고친 것"이다 [38:12] (강의, 3.4절 BLIP-2와 비교할 때 다시 다룬다).

**한 이미지에만 attend하는 마스크 (논문 2.3절)**: 글 토큰 위치 ℓ에서의 cross-attention은 **바로 앞에 나온 이미지의 시각 토큰만** 본다. 앞의 모든 이미지를 보지 않는다. 앞쪽 이미지에 대한 의존은 LM 자체의 self-attention을 통해 간접적으로 남는다. 학습에서는 시퀀스당 최대 5개 이미지를 쓰고 평가에서는 최대 32 shot을 쓴다. **왜 이렇게 하는가 (일)**: cross-attention 대상을 한 이미지로 제한하면 각 글이 "자기 바로 앞 그림"과 정렬되어 interleaved 데이터에 맞고, 이미지 개수가 늘어도 cross-attention의 K/V 길이가 일정하다.

**학습 데이터 (논문 2.4절, 부록 B.1.2)**:

| 데이터 | 설명 | 혼합 가중치 |
|---|---|---|
| M3W | 웹페이지 약 4,300만 개의 interleaved 이미지-글(DOM에서 이미지 위치 추출, `<image>` 태그 + `<EOC>` 토큰, 무작위 256토큰 부분열, 앞 5개 이미지) | 1.0 |
| ALIGN | 18억 개 이미지-alt-text 쌍 | 0.2 |
| LTIP | 3.12억 개 (이미지, 긴 글) 쌍 | 0.2 |
| VTP | 2,700만 개 짧은 영상(약 22초)과 문장 설명 | 0.03 |

학습: AdamW, 500k step, 80B 모델은 TPUv4 1536개로 15일이다. ablation에서 M3W를 빼면 17% 이상 떨어지고, 이미지-글 쌍을 빼면 9.8% 떨어진다. 즉 **interleaved 웹 문서가 few-shot 능력의 핵심**이다.

**결과와 한계 (논문)**: 16개 벤치마크에서 이전의 zero/few-shot 방법을 큰 차이로 앞서며, 32개 예시만으로 일부 과제에서 fine-tuned SOTA를 넘는다(서론은 6개, 표 1 캡션은 7개로 적어 서로 다르다). 32-shot 행 예: VQAv2 67.6, COCO CIDEr 113.8. 한계(4절): LM의 약점을 그대로 물려받는다(환각, 긴 시퀀스 일반화, 낮은 sample efficiency).

**이 슬라이드의 요점 정리 (슬라이드 + 일)**: Flamingo = (1) frozen 비전 인코더, (2) **Perceiver Resampler**로 이미지 크기와 무관하게 64 토큰, (3) 시각 정보를 **입력 줄이 아니라 LM 블록 사이의 gated cross-attention**으로 주입, (4) LM 본체는 frozen. 1.3절의 두 갈래 그림에서 **왼쪽(cross-attention)** 계열이다.

#### 자기 점검 (3.3)

1. Q. Perceiver Resampler의 출력 개수를 정하는 것은? A. 학습되는 latent query의 개수(64). 입력 feature 수와 무관.
2. Q. gated cross-attention의 gate는 왜 0으로 시작하나? A. tanh(0) = 0이라 학습 시작 시 모델이 사전학습 LM과 똑같이 동작해 지식을 보호한다(논문: 제거하면 -4.2%, 불안정).
3. Q. Flamingo의 학습/freeze 구분은? A. frozen = NFNet-F6와 Chinchilla LM. 학습 = Resampler와 gated xattn-dense 층.
4. Q. 글 토큰은 어떤 이미지를 cross-attend하나? A. 바로 앞에 나온 이미지의 시각 토큰만(논문 2.3절).
5. Q. 교수가 비디오에 대해 한 말은? A. 비디오의 프레임들을 그냥 넣으면 되고, 길이가 달라도 Resampler가 항상 64개로 만들기 때문에 유연하다.

### 3.4 BLIP-2와 Q-Former (p16)

![p16 BLIP-2: Q-Former. 위 글: 32 learned queries / Bridge frozen image encoder and frozen LLM. 그림: 왼쪽 점선 상자 Vision-and-Language Representation Learning(Image Encoder(눈송이) → Q-Former(Querying Transformer) ← Queries, Text), 오른쪽 점선 상자 Vision-to-Language Generative Learning(Q-Former 출력 → Large Language Model(눈송이) → 노을 사진 + "Write a romantic message that goes along this photo." → "Love is like a sunset, ..."). 아래 글: Stage 1: representation learning / ITC, ITM, ITG losses / Stage 2: generative learning / Queries → soft prompts for LLM](figures/10_p16.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "BLIP-2: Q-Former". 위쪽 두 줄: **32 learned queries**, **Bridge frozen image encoder and frozen LLM**. 아래쪽 두 단계: **Stage 1: representation learning** (ITC, ITM, ITG losses), **Stage 2: generative learning** (Queries → soft prompts for LLM).

**입력과 출력 (논문, arXiv 2301.12597, Li 외, 2023)**: 입력은 이미지 한 장과 (선택적) 글 지시이고 출력은 글이다. Flamingo와의 큰 차이는 **이미지 인코더와 LLM을 둘 다 완전히 frozen**으로 두고 그 사이의 작은 Q-Former(Querying Transformer)만 학습한다는 점이다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지):

1. **Image Encoder (왼쪽 파란 사다리꼴, 눈송이)**: frozen 비전 인코더. 눈송이 기호가 "학습 안 함"이다.
2. **Queries (Q-Former 아래의 색색 작은 칸들)**: 학습되는 **32개**의 query 벡터. Q-Former 아래에서 위로 들어간다.
3. **Text (Q-Former 아래 오른쪽)**: Stage 1에서 query와 함께 입력되는 텍스트.
4. **Q-Former (노란 상자, Querying Transformer)**: 가운데의 **유일한 학습 대상**. query가 이미지 feature에 cross-attention해서 32개의 출력 벡터를 만든다.
5. **왼쪽 패널 이름 "Vision-and-Language Representation Learning"**: Stage 1에 해당. 아래 문구 "Bootstrapping Pre-trained Image Models"는 사전학습된 이미지 모델을 활용한다는 뜻이다.
6. **LLM (오른쪽 파란 사다리꼴, 눈송이)**: frozen LLM. Q-Former의 출력이 LLM 앞에 붙는 **soft prompt**로 들어간다.
7. **오른쪽 패널 이름 "Vision-to-Language Generative Learning"**: Stage 2에 해당. 아래 문구 "Bootstrapping Pre-trained Large Language Models (LLMs)". 예시 입력은 노을 사진 + "Write a romantic message that goes along this photo.", 출력은 "Love is like a sunset, it's hard to see it coming but when it does it's so beautiful."이다.

**Q-Former 내부 (논문 3.1절)**: Q-Former는 **self-attention을 공유하는 두 Transformer 부분**으로 이루어진다. (1) **image transformer**: 학습되는 query 벡터 32개를 처리하고 frozen 이미지 feature와 cross-attention한다. (2) **text transformer**: 글 인코더/디코더로 동작한다. 두 부분이 같은 self-attention 층을 공유한다. cross-attention 층은 **한 블록 걸러 하나씩 삽입**한다. 초기화는 **BERT-base의 사전학습 가중치**로 하고 cross-attention 층은 무작위 초기화한다. 전체 **188M 파라미터**이고 query도 모델 파라미터로 센다. query는 32개, 각각 768차원이다.

**텐서 모양 (논문 + 일)**: 출력 표현 Z의 크기는 **32 x 768**이다. 논문은 이것이 frozen 이미지 feature(예: ViT-L/14의 **257 x 1024**)보다 훨씬 작다고 적는다(257 = 256 패치 + CLS). 값의 개수로 보면 257 x 1024 = 263,168개가 32 x 768 = 24,576개로 줄어 약 10.7분의 1이다. 토큰 수로 보면 257개가 32개로 줄어 약 8배 압축이다(일 계산).

**Stage 1: 표현 학습, 같은 파라미터에 세 손실 (논문 3.2절)**: 슬라이드에는 이름만 있고 교수가 약어를 풀어 주었다. "ITC, ITM, ITG에서 IT는 다 image-text이고, C는 contrastive, M은 matching, G는 generation입니다" [35:50] (강의). 세 손실은 **같은 Q-Former 파라미터를 서로 다른 attention mask로** 쓴다.

| 손실 | 하는 일 | self-attention mask (논문) |
|---|---|---|
| **ITC** (Image-Text Contrastive) | query 출력 Z와 글의 [CLS] 임베딩 t의 유사도를 높인다. **각 query 출력과 t의 유사도를 구해 가장 높은 것**을 쓴다. 같은 배치 안 negative를 쓴다(momentum queue는 쓰지 않음) | **uni-modal**: query와 글이 서로를 **못 본다** |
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

ITC는 query와 글이 따로 계산되므로 **둘 사이의 정보 누설이 없어** 유사도를 안전하게 비교할 수 있다. ITM은 서로를 다 보게 해서 "정말 맞는 쌍인가"를 세밀하게 판단한다. ITG는 글 토큰이 query(이미지 정보)를 볼 수 있어야 캡션을 만들 수 있고, 미래 글 토큰은 못 봐야 하므로 causal이다. ITG에서 **query는 글을 보지 못한다**는 점이 중요하다. 그래야 query가 **이미지에서 "글을 쓰는 데 필요한 정보"를 스스로 뽑아내는** 병목이 된다. 논문 ablation(표 6)에서 ITC + ITM으로 COCO retrieval을 보면 이미지→글 R@1 84.5, 글→이미지 R@1 67.2이고, ITG를 더하면 85.4와 68.3으로 오른다(논문).

**Stage 2: 생성 학습 (논문 3.3절)**: Q-Former의 출력 Z (32 x 768)를 **완전연결(FC) 층 하나로 LLM의 글 임베딩 차원에 선형 투영**하고, 그것을 입력 글 임베딩 **앞에 이어 붙인다**. 이렇게 이어 붙인 벡터가 **soft visual prompt**로 기능한다. 교수도 같은 말을 했다. "LLM은 원래 이미지 인코더나 Q-Former 없이 그냥 학습시킨 애잖아요. 역시 왼쪽에 있는 애들과 스페이스가 맞을 리가 없으니까 리니어 레이어를 붙여서 LLM 입력으로 차원을 맞춘 거죠" [35:50-37:32] (강의, 오인식 정리). 두 종류의 LLM을 시험했다. 디코더형 **OPT**는 language modeling loss, 인코더-디코더형 **FlanT5**는 prefix LM loss(접두 글과 시각 표현을 인코더에, 접미 글을 디코더 목표로)다. 이 단계에서 **frozen은 이미지 인코더와 LLM**, **학습은 Q-Former(와 FC)** 뿐이다.

**soft prompt란 (일)**: 단어 사전에 있는 토큰이 아니라 학습으로 얻은 **연속 벡터**를 입력에 직접 끼워 넣은 것이다. 글자로 읽을 수는 없지만 LLM에게는 "앞에 붙은 맥락"으로 작용한다.

**왜 두 단계로 나누나 (논문 + 일)**: Stage 1은 "이미지에서 글과 관련된 정보를 뽑아내는 능력"을 먼저 만든다(ITC/ITM/ITG). 논문 ablation(그림 5)은 **Stage 1을 건너뛰면 OPT에서 catastrophic forgetting이 생긴다**고 보고하고, Stage 1이 없는 BLIP-2는 Flamingo의 Perceiver Resampler와 닮았다고 비교한다. Stage 2는 이 뽑아낸 정보를 LLM이 소화할 형태로 맞춘다.

**이미지 인코더와 데이터 (논문)**:

- 이미지 인코더: **CLIP ViT-L/14** 또는 **EVA-CLIP ViT-g/14**. **마지막 층을 제거하고 끝에서 두 번째 층의 feature**를 쓴다(3.3절).
- 데이터: **1.29억 장**의 이미지(COCO, Visual Genome, CC3M, CC12M, SBU, 그리고 LAION400M에서 1.15억 장). **CapFilt**로 웹 캡션을 개선한다: BLIP-large가 이미지마다 캡션 10개를 만들고, CLIP ViT-L/14 유사도로 원래 웹 캡션과 함께 순위를 매겨 **상위 2개**를 남기고 매 학습 step에서 하나를 무작위로 쓴다.
- 학습: Stage 1은 25만 step, Stage 2는 8만 step. 가장 큰 모델도 16개 A100(40G) 한 대 서버에서 Stage 1 6일 미만, Stage 2 3일 미만. 이미지 해상도 224 x 224.

**결과 (논문)**: 표 1에서 학습되는 파라미터는 BLIP-2가 **188M**, Flamingo80B가 **10.2B**다. 그런데도 zero-shot VQAv2(test-dev)에서 BLIP-2는 **65.0**, Flamingo80B는 **56.3**이다. Abstract는 "Flamingo80B를 zero-shot VQAv2에서 8.7% 앞서면서 학습 파라미터는 54배 적다"고 쓴다. (표 2는 가장 큰 모델의 학습 파라미터를 103M-108M으로 적어 표 1의 188M과 서로 다르다. 논문 본문에서 둘이 조정되어 있지 않다.) OK-VQA에서는 Flamingo80B가 앞선다. 논문은 70B Chinchilla가 11B FlanT5-XXL보다 세계 지식이 많기 때문이라고 가설을 세운다.

**한계 (논문 5절)**: (1) **in-context 학습의 효과가 없다**. LLM에 in-context VQA 예시를 주어도 VQA 성능이 오르지 않았다. 논문은 사전학습 데이터의 샘플이 **이미지-글 쌍 하나**뿐이어서 interleaved 능력이 없기 때문이라고 본다. Flamingo가 interleaved 웹 문서 M3W로 학습했던 것과 대조된다. (2) LLM의 부정확한 지식, 잘못된 추론 경로, 새 이미지 내용에 대한 최신 정보 부족으로 틀릴 수 있다. (3) LLM의 위험(공격적 표현, 사회적 편향, 개인정보 유출)을 그대로 물려받는다.

**강의에서 교수가 한 말** (강의) [34:31-39:00]:

- "블립투(녹취 '블랙 2')는 되게 많이 쓰였는데 지금은 조금 덜 쓰이는 것 같아요. 되게 중요한데, 얘도 이미지 인코더 부분과 LLM 부분을 둘 다 프리즈해 놓은 앱니다. 가운데 **Q-Former**가 있는데, 이 Q-Former가 앞에서 다뤘던 **Perceiver Resampler와 동작이 되게 비슷**합니다. 쿼리들이 있는데 방금 설명드린 query와 똑같은 애예요. 여기서는 32개여서 아웃풋도 32개가 나오게 됩니다" [34:31].
- 점선 좌우가 "Stage 1, Stage 2"이고 **나눠서 학습하는 방식**이다. 첫 번째는 representation learning이고 query와 함께 텍스트가 들어간다 [34:31-35:50].
- 예시 그림에 대해: "'Write a romantic message...'가 나오는데, 처음 봤을 때 약간 **원자폭탄 터진 건가** 했는데 노을 이미지더라고요" [37:32] (강의, 오인식 정리).
- Stage 1과 Stage 2를 이어 학습하되 "여전히 **LLM 부분을 학습하는 게 아니라 Q-Former 부분이 바뀌어서 알아서** 되도록" 한다 [37:32-38:12].
- **Flamingo와의 대조**: "처음 두 개를 대조해 보면 이미지 인코더와 LLM 부분을 얼려 놓는다는 건 똑같은데, Flamingo에서는 LLM을 가만히 두는 게 아니고 LLM의 여러 블록들 사이에다가 뭔가를 끼워 넣었습니다. LLM을 얼린다고는 해 놨지만 끼워 넣었기 때문에 **엄밀하게는 LLM을 조금 고친 것**이고, BLIP-2는 정말 LLM을 가만히 둬서 **LLM의 능력을 까먹지 않게** 했다는 게 장점입니다" [38:12-39:00] (강의, 오인식 정리).

**Resampler와 Q-Former 비교 (교수: "동작이 되게 비슷")**: 둘 다 **learned query + cross-attention으로 고정 개수 토큰**을 만든다. 차이는 다음과 같다.

| 항목 | Perceiver Resampler (Flamingo) | Q-Former (BLIP-2) |
|---|---|---|
| query 수 | 64 | 32 |
| 시각 토큰이 가는 곳 | LLM 블록 사이의 gated cross-attention(경로) | LLM 입력 앞의 soft prompt(입력 줄) |
| 학습 | 6층 Resampler(약 194M)를 Flamingo 전체와 함께 | BERT-base 초기화 Q-Former(188M)를 2단계로 |
| 사전학습 손실 | 언어 모델링 손실(전체 모델과 함께) | ITC, ITM, ITG를 먼저, 그다음 LM 손실 |
| K/V 구성 | 시각 feature에 latent를 이어 붙임 | 시각 feature만(cross-attention 층 별도) |
| LLM 처리 | frozen이지만 층 사이에 새 모듈 삽입 | 완전 frozen (입력 앞에 붙임) |

**자주 하는 혼동**: "Q-Former는 Q&A 모델인가?" 아니다. Q는 Querying(질문하는)이다. query 벡터들이 이미지를 "조회(query)"해서 정보를 가져온다는 뜻의 이름이다. 또한 BLIP-2의 query와 사용자의 질문(text query)은 다른 것이다. 전자는 학습되는 벡터 32개, 후자는 사용자가 쓴 문장이다.

#### 자기 점검 (3.4)

1. Q. Q-Former의 출력 모양과 입력 feature 모양은? A. 출력 Z는 32 x 768, 입력은 예를 들어 ViT-L/14의 257 x 1024(논문).
2. Q. ITC, ITM, ITG의 약자와 mask 차이는? A. Contrastive(uni-modal mask), Matching(bi-directional), Generation(multimodal causal). 같은 Q-Former 파라미터를 mask만 바꿔서 쓴다.
3. Q. Stage 2에서 학습되는 것과 frozen인 것은? A. 학습: Q-Former와 FC 층. frozen: 이미지 인코더와 LLM.
4. Q. BLIP-2가 Flamingo보다 trainable 파라미터가 적은데도 zero-shot VQAv2에서 앞선 수치는? A. 188M vs 10.2B, 65.0 vs 56.3(논문 표 1).
5. Q. BLIP-2의 in-context 학습이 약한 이유(논문)는? A. 사전학습 샘플이 이미지-글 쌍 하나뿐이라 interleaved 능력을 학습하지 않았기 때문.

### 3.5 LLaVA: visual instruction tuning (p17)

![p17 LLaVA: visual instruction tuning. 왼쪽 글: CLIP ViT-L/14 + projector + LLM (Vicuna) / LLaVA-1.5: 2-layer MLP projector / GPT-4 writes 158K instruction samples from captions and boxes / Stage 1: train projector only / Stage 2: projector + LLM. 오른쪽 아래: p14와 같은 구조도(Vision Encoder → Projection W → H_v, X_q → H_q → Language Model f_φ → X_a)](figures/10_p17.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "LLaVA: visual instruction tuning". 왼쪽 글:

- CLIP ViT-L/14 + projector + LLM (Vicuna)
- LLaVA-1.5: 2-layer MLP projector
- GPT-4 writes 158K instruction samples from captions and boxes
- Stage 1: train projector only
- Stage 2: projector + LLM

**그림 읽기** (슬라이드 이미지): 오른쪽 아래의 구조도는 p14의 공통 템플릿과 **같은 그림**이다. LLaVA는 그 템플릿에서 빈칸을 구체적인 부품으로 채운 것이라는 뜻이다. Vision Encoder = **CLIP ViT-L/14**, Projection W = **projector**(선형 또는 MLP), Language Model f_φ = **Vicuna**.

**입력과 출력 (논문, arXiv 2304.08485, Liu 외, 2023)**: 입력은 (이미지, 질문)이고 출력은 답 글이다. LLaVA는 Flamingo나 BLIP-2와 달리 **시각 토큰을 LLM의 입력 줄에 그대로 이어 붙이는 구조**이고, 그 대신 **GPT-4로 만든 시각 지시(instruction) 데이터**로 학습한다는 것이 이름("visual instruction tuning")의 뜻이다.

**블록별 구조 (논문 4.1절)**:

1. **비전 인코더**: 사전학습된 CLIP ViT-L/14. 논문은 "마지막 Transformer 층의 **앞과 뒤** grid feature를 실험했다"고 하고 ScienceQA 실험에서는 **마지막 층 직전 feature**를 사용한다(앞서 2.4절의 설명).
2. **projector**: 학습되는 **선형 투영 행렬 W** 하나. H_v = W · Z_v로 Z_v를 "언어 임베딩 토큰"으로 바꾼다. 토큰별로 **독립**적으로 변환하므로 토큰 개수는 그대로다.
3. **LLM**: **Vicuna**(공개된 체크포인트 중 지시 따르기 능력이 가장 좋다고 판단).
4. **이미지 토큰 수**: 논문 본문에는 적혀 있지 않다(확인 불가). ViT-L/14의 224px 입력이면 16 x 16 = 256개로 계산된다(일). 다른 논문(LLaMA-VID)은 LLaVA를 "이미지당 256개 넘는 토큰"이라고 인용한다.

**학습 대화 형식 (논문 표 2)**: 대화 하나가 이렇게 한 줄로 만들어진다.

```
X_system-message <STOP>
Human: X_instruct^1 <STOP> Assistant: X_a^1 <STOP>
Human: X_instruct^2 <STOP> Assistant: X_a^2 <STOP> ...
```

시스템 메시지는 Vicuna-v0를 따르고 `<STOP>` = `###`이다. 첫 번째 질문에서 이미지는 질문 **앞이나 뒤에 무작위로** 놓는다. **loss는 어시스턴트의 답 토큰(과 어디서 멈출지를 나타내는 STOP)에서만** 계산한다. 표 2의 캡션은 "초록색 토큰만 loss 계산에 쓴다"고 설명한다. 즉 이미지 토큰, 시스템 메시지, 사람의 질문 위치는 입력일 뿐 맞히라고 학습하지 않는다(0.6.5절의 SFT 손실 범위와 같다).

**목적 함수 (일)**: 표준 자기회귀 손실이다. 답의 토큰 x_i를 이미지 X_v와 질문 X_instruct, 그리고 앞선 답 토큰들로부터 예측하는 것의 로그 확률을 최대화한다.

> 최대화: Σ_i log p(x_i | X_v, X_instruct, x_{<i}) (i는 답 토큰 위치에 대해서만)

**GPT-4로 데이터 만들기 (논문 3절 + 강의)**: 이 단계가 LLaVA의 핵심 아이디어다.

- **문제**: (이미지, 질문, 답) 세트가 필요한데 사람이 만들기 어렵다. 당시 GPT-4와 ChatGPT는 **텍스트만 입력으로 받는다**.
- **해결**: 이미지를 **텍스트로 번역해서** 준다. 두 가지 기호적 표현을 쓴다. (i) **Caption**: 이미지를 서술하는 문장들. (ii) **Bounding box**: 장면의 객체 위치를 나타내는 박스로, 각 박스가 "객체 개념과 공간 위치"를 담는다. 사람이 직접 쓴 소수의 seed 예시를 in-context 예시로 줬을 뿐이고 사람 주석은 그것이 전부다. 논문은 표 1 주석에서 "**시각 이미지는 GPT를 프롬프트하는 데 쓰이지 않는다**"고 적는다.
- **결과**: **158K**개의 고유 language-image instruction 샘플. 구성은 **대화 58K, 상세 설명 23K, 복잡한 추론 77K**(58 + 23 + 77 = 158). COCO 이미지 위에서 만들었고 GPT-4가 ChatGPT보다 공간 추론 등에서 일관되게 품질이 높았다고 한다.

교수의 설명이 같은 내용이다. "이걸 위해서 데이터셋을 많이 준비해야 할 텐데, 아까 보셨던 이미지, 질문, 대답 triplet이 잔뜩 있어야 합니다. 이걸 GPT-4를 시켜서 instruction 샘플들을 만들었는데, **캡션과 바운딩 박스만 보고** 만들게 했습니다. 이게 무슨 말이냐면 GPT-4한테 **이미지는 안 보여 주고** 이미지에서 바운딩 박스를 뽑아요. 예를 들어 자동차, 사람 사각형을 뽑고, 이미지에 원래 있던 캡션과 합쳐서 instruction을 많이 뽑는 작업이었어요. 그게 (녹취 '128k', 슬라이드 158K)가 된다고 합니다. 이걸 가지고 모델을 학습시키는 것을 **visual instruction tuning**이라고 합니다" [40:15-41:34] (강의, 오인식 정리).

**토이 (일, 합성 데이터의 모양)**: 캡션 "A man ironing clothes on the back of a yellow taxi."와 박스 [person (0.30, 0.20, 0.50, 0.60), car (0.00, 0.40, 1.00, 0.90)](정규화 좌표, 필자가 만든 예)를 텍스트로 GPT-4에 준다. 질문 "What is unusual about this image?"에 대해 GPT-4가 "사람이 움직일 수 있는 택시 뒷부분에서 다림질한다. 안전하지 않은 장소이다..."와 같은 답을 쓴다. 이 답은 이미지를 본 것이 아니라 캡션과 박스 좌표로부터 추론한 것이다. 모델은 나중에 **진짜 이미지만** 보고 같은 답을 내도록 학습한다.

**2단계 학습 (논문 4.2절)**:

| 단계 | 데이터 | 학습되는 것 | frozen | 하이퍼파라미터와 시간 |
|---|---|---|---|---|
| **Stage 1** (feature 정렬) | CC3M을 필터링한 **595K** 쌍. 각 샘플은 "간단히 설명하라"는 단일 턴 지시, 답은 원래 캡션 | **W(projection)만** | 비전 인코더와 LLM 모두 | 1 epoch, lr 2e-3, 배치 128. **4시간 이내** (8 x A100) |
| **Stage 2** (end-to-end 미세조정) | LLaVA-Instruct-**158K** (대화는 다중 턴, 나머지는 단일 턴을 균일 샘플) | **W와 LLM** | 비전 인코더 | 3 epoch, lr 2e-5, 배치 32. **10시간 이내** (8 x A100) |

Stage 1의 의미는 논문 표현으로 "**동결된 LLM을 위한 호환되는 시각 tokenizer를 학습한다**"다. 교수의 말과 같다. "트레이닝도 BLIP-2처럼 투 스테이지로 되어 있는데, 첫 번째는 이 프로젝션 부분만 하는 거고, 두 번째는 프로젝션 부분이랑 LLM이랑 같이 학습하는 거고요. 재밌는 건 **비전 인코더는 학습 안 하고 얼려 놓고** 나머지만 학습한다는 방식이 이게 일종의 **표준**으로 자리를 잡았습니다. 이거 했더니 잘 되더라, 그래서 이후에 더 큰 모델도 나오고 했는데, 이후에도 이런 방식으로 계속 사용했습니다" [41:34] (강의, 오인식 정리).

**projector의 크기 감각 (일)**: 선형 W는 1024 x 4096 = 4.19M개의 숫자, LLaVA-1.5의 2층 MLP(1024 → 4096 → 4096)는 약 20.97M개다(편향 제외, Vicuna-7B 은닉 4096 가정). 약 67억 개의 LLM 대비 각각 약 0.06%와 0.3%다. 그래서 Stage 1은 매우 적은 계산으로 끝난다.

**LLaVA-1.5: 무엇이 바뀌었나 (논문, arXiv 2310.03744, Liu 외, 2023)**: 슬라이드의 "LLaVA-1.5: 2-layer MLP projector" 한 줄을 풀어 쓰면 이렇다. 논문 제목은 "Improved Baselines with Visual Instruction Tuning"이고 abstract는 "CLIP-ViT-L-336px에 MLP projection을 쓰고, 학술 과제용 VQA 데이터에 응답 형식 프롬프트를 더해서 **11개 벤치마크에서 SOTA** 기준선을 세웠다"고 한다. 13B 체크포인트는 공개된 **120만 개** 데이터만 쓰고 **8 x A100 한 노드로 약 1일**에 학습이 끝난다.

| 변경 | 내용 | 효과(논문) |
|---|---|---|
| **MLP connector** | 선형 투영을 **2층 MLP**로 교체("vision-language connector의 표현력을 올리면 LLaVA의 멀티모달 능력이 개선된다") | 3.3절. (논문 본문에 활성화 함수 GELU는 적혀 있지 않아 확인 불가) |
| **336px 인코더** | CLIP ViT-L/14를 **336px 해상도** 버전(CLIP이 제공하는 최고 해상도)으로 교체 | 336 / 14 = 24, 24 x 24 = **576 토큰**(일 계산. 논문 본문에는 576이 명시되지 않음) |
| **학술 VQA 데이터 추가** | VQAv2, GQA, OKVQA, OCRVQA, A-OKVQA, TextCaps, RefCOCO, Visual Genome, ShareGPT를 혼합. **총 665K** | 아래 표 |
| **응답 형식 프롬프트** | VQA 질문 뒤에 "Answer the question using a single word or phrase."를 덧붙임 | 아래 설명 |

**데이터 구성 (논문 표 7)**: LLaVA 158K, ShareGPT 40K, VQAv2 83K, GQA 72K, OKVQA 9K, OCRVQA 80K, A-OKVQA 66K, TextCaps 22K, RefCOCO 48K, Visual Genome 86K, **합계 665K**. Stage 1 사전학습 데이터는 **558K**(표 3). 원 LLaVA의 595K보다 약간 작다.

**응답 형식 프롬프트의 이유 (논문 3.2절)**: 학술 VQA 데이터는 답이 "yes", "2" 같은 **짧은 단어**인데, 형식을 명시하지 않고 "Q: {질문} A: {답}"처럼 모호하게 섞어 학습하면 LLM이 **모든 질문에 짧게만 답하도록 과적합**한다. 그래서 짧은 답이 필요한 질문에만 "Answer the question using a single word or phrase."를 덧붙여 **출력 형식을 명시**한다. 다른 데이터에는 "Answer with the option's letter from the given choices directly."(A-OKVQA), "Provide a one-sentence caption for the provided image."(TextCaps) 같은 프롬프트를 쓴다. 표 2에서 VQAv2를 먼저 추가한 뒤 형식 프롬프트를 더하면 MME가 1197.0에서 **1323.8**로 오른다. **왜 중요한가 (일)**: 같은 모델이 대화에서는 길게, 벤치마크에서는 짧게 답해야 하는데 데이터가 두 종류를 섞기 때문에 **지시 안에 형식을 명시**하는 것이 필요하다.

**하이퍼파라미터와 비용 (논문 부록 A.3 표 9, 3.3절)**: Stage 1 lr 1e-3, 배치 256. Stage 2 lr 2e-5, 배치 128. cosine 스케줄, warmup 0.03, weight decay 0, **1 epoch**, AdamW. "LLaVA-1.5는 MLP projection을 쓰므로 사전학습 learning rate를 반으로 줄인 것을 제외하면 원 LLaVA와 같은 하이퍼파라미터"다. 13B 기준 사전학습 약 **6시간**, 시각 지시 튜닝 약 **20시간**(8 x A100). 또한 학습 데이터를 최대 **75%** 무작위로 줄여도 성능이 크게 떨어지지 않았다고 보고한다.

**결과 (논문)**: 원 LLaVA는 abstract에서 "합성 멀티모달 지시 따르기 데이터에서 GPT-4 대비 **상대 점수 85.1%**"를 보고하고, LLaVA와 GPT-4의 시너지로 ScienceQA에서 당시 SOTA **92.53%**를 달성한다고 적는다. ScienceQA에서 LLaVA 단독은 90.92로 직전 SOTA MM-CoT Large(91.68)에 근접했다. 앙상블 방식은 "LLaVA와 GPT-4의 답이 다를 때 GPT-4에게 질문과 두 답을 주고 최종 답을 다시 쓰게 한다"로, 논문은 이것이 "GPT-4를 모델 앙상블에 쓴 첫 사례"라고 한다. LLaVA-1.5의 7B 모델은 VQAv2 78.5, GQA 62.0, TextVQA 58.2이다.

**LLaVA의 위치 (일)**: 입력단에서 이미지 토큰을 텍스트 토큰 옆에 **이어 붙이는 in-context 방식**(1.3절의 오른쪽 그림에 해당)이다. 슬라이드 p14 그림에서 H_v와 H_q가 한 줄로 연결되는 것과 부합한다. 이 구조가 단순해서 이후 대부분의 오픈 VLM의 기본형이 되었다.

**자주 하는 혼동**:

1. "LLaVA의 158K는 이미지 158K장인가?" 아니다. **지시 샘플** 158K개다(COCO 이미지 위의 대화, 설명, 추론 샘플의 합).
2. "GPT-4가 이미지를 보고 만들었나?" 아니다. **캡션과 박스 좌표 텍스트만** 보았다.
3. "Stage 1에서도 LLM이 학습되나?" 아니다. **W만** 학습된다. LLM은 Stage 2에서 풀린다.
4. "LLaVA와 LLaVA-1.5는 같은 모델인가?" 구조의 뼈대는 같고 (a) projector가 선형에서 MLP로, (b) CLIP이 224에서 336px로, (c) 데이터가 158K에서 665K로 바뀌었다.

#### 자기 점검 (3.5)

1. Q. LLaVA의 158K는 어떻게 구성되나? A. 대화 58K + 상세 설명 23K + 복잡한 추론 77K. GPT-4가 캡션과 bounding box 텍스트만 보고 생성.
2. Q. Stage 1과 Stage 2에서 학습되는 것은? A. Stage 1은 projector W만(595K 캡션 쌍), Stage 2는 W와 LLM(158K 지시 데이터). 비전 인코더는 계속 frozen.
3. Q. LLaVA 학습 손실은 어느 토큰에서 계산하나? A. 어시스턴트의 답 토큰(과 STOP)에서만(논문 표 2).
4. Q. LLaVA-1.5가 원 LLaVA에서 바꾼 세 가지는? A. 2층 MLP projector, 336px CLIP(576 토큰), 학술 VQA 데이터 + 응답 형식 프롬프트(총 665K).
5. Q. 응답 형식 프롬프트가 필요한 이유는? A. 짧은 답 데이터를 형식 없이 섞으면 모든 질문에 짧게만 답하도록 과적합되기 때문.

### 3.6 해상도와 토큰 수 (1): 타일로 쪼개기, LLaVA-1.5 계열 (p18)

![p18 Resolution vs. token count. 위 글: More pixels → more tokens → more compute / Multiple Resolutions (LLaVA-1.5). 그림: 원본 택시 사진 → split(2 x 2 타일 4장) → encode(파랑, 주황, 회색, 초록의 2 x 2 격자 4묶음) → flatten → LLM. 동시에 원본 → resize(작은 전체 사진 1장) → encode(보라 2 x 2) → flatten → LLM](figures/10_p18.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Resolution vs. token count". 위 한 줄 **"More pixels → more tokens → more compute"**, 그리고 소제목 **"Multiple Resolutions (LLaVA-1.5)"**.

**문제 상황**: 3.5절의 LLaVA(-1.5)는 CLIP이 받는 해상도(224 또는 336)로 이미지를 **고정**한다. 그런데 현실의 이미지는 아주 작거나 4K처럼 매우 크다. 모두 336px로 줄이면 큰 이미지의 글자와 작은 물체가 뭉개지고, 모두 크게 키우면 토큰이 폭발한다. 이것이 p14의 설계 선택 1번("몇 개의 시각 토큰?")이 어려운 이유다.

**그림 읽기: 두 갈래 경로** (슬라이드 이미지): 왼쪽의 큰 원본 택시 사진에서 화살표가 두 갈래로 갈린다.

1. **위쪽 경로 split → encode → flatten**: 원본을 **2 x 2 = 4개 타일**로 자른다(split). 타일마다 비전 인코더로 인코딩해 색깔 4묶음(파랑, 주황, 회색, 초록)의 토큰 격자를 얻고(encode), 이것을 한 줄로 펼쳐서(flatten) LLM에 넣는다. 그림 속 각 색 묶음은 토큰의 **모양을 나타내는 도식**이며 실제 토큰 개수(타일당 수백 개)는 아니다.
2. **아래쪽 경로 resize → encode → flatten**: 원본 **전체를 타일 하나와 같은 크기로 축소**(resize)하여 인코딩(보라색 한 묶음)하고 펼쳐서 LLM에 넣는다. 타일만 있으면 **전체 맥락**(타일들이 서로 어떻게 놓였는가)이 사라지므로 전체 이미지 요약본을 하나 더 붙인다.
3. **LLM (오른쪽 연두 상자)**: 4개 타일 토큰 + 전체 이미지 토큰 1묶음을 모두 받는다.

**강의에서 교수가 한 말** (강의) [42:21-44:55]:

- 문제 제기: "이런 이미지가 있을 수도 있고 해상도가 엄청 큰 이미지도 있을 수도 있고 되게 다양하잖아요. 그럼 그걸 어떻게 다 처리하지라는 의문이 있습니다. 예를 들어 720p 해상도였다고 쳐 보죠. 근데 720p면 몇 개의 토큰이 될 텐데, 4K로 만들면 토큰이 훨씬 많이 들 거잖아요."
- 사고 실험: "내가 고양이를 이렇게 그렸어요. 어떤 모델이 이걸 보고 고양이라고 잘 맞출 수 있다고 해서 이걸 **아주 작게** 넣어 주면 과연 똑같이 고양이라고 대답할 수 있을까? 반대로 **이만큼 크게** 키웠을 때 과연 잘할 수 있을까? 이게 기존 문제에서 항상 어려운 점이거든요."
- 해법 설명: "이걸 해결하기 위해서 LLaVA 1.5 버전에서는 이런 방식을 사용했습니다. 이미지가 들어오면 그걸 패치화(교수는 '사실 패치화는 아니죠, 패치화는 뒤에서 또 나올 거니까'라고 정정) 해서 각각 **따로따로** 인코딩해서 사용할 거고, 이러면 또 전체를 보는 게 없잖아요. 그래서 **원본을 오른쪽 가운데와 똑같은 크기로 리사이즈해서** 또 인코딩해서 LLM에 집어넣는 겁니다. 그러면 LLM에 들어가는 비주얼 피처가 엄청 많아지겠죠. 다만 이렇게 하면 많아져서 **계산량이 커진다는 단점**은 있지만, 방금 말씀드린 **사이즈가 다른 애들도 잘 맞출 수 있다는 장점**이 있어요."
- **교수의 핵심 한마디**: "그래서 이게 좀 생각을 잘 해야 되는 부분인데, 여기 그려 놓은 이런 **여러 해상도에서도 잘하는 능력을 토큰 비용을 많이 내 가면서 취할 것인가**, 아니면 토큰이 아까우니까 그런 능력을 버리고 싸게 싸게 살 것인가, 이런 걸 고민을 잘 하셔야 됩니다" [44:55] (강의, 오인식 정리).

**논문에서 확인한 것: 이 그림은 LLaVA-1.5-HD다** (논문, arXiv 2310.03744): p18이 "LLaVA-1.5"라고 부르는 이 그림은 논문의 Figure 2와 같은 구성이다. 논문의 그림 캡션은 "LLaVA-1.5를 더 높은 해상도로 확장: 이미지를 **격자(grid)로 쪼개 각각 독립적으로 인코딩**한다. 이렇게 하면 ViT의 positional embedding 보간 없이 **임의의 해상도로 확장**할 수 있다. 추가로 **축소한 이미지의 feature를 이어 붙여 LLM에 전역 문맥**을 준다"고 말한다. 세부는 다음과 같다(부록 A.1).

| 항목 | 내용 |
|---|---|
| 기본 인코더 | **CLIP-ViT-L-14 (224 x 224 입력)**. 타일 하나는 224 x 224 |
| 격자 구성 | 이미지를 목표 해상도에 맞게 선택/패딩한 뒤 224 x 224 격자로 나눈다. 최대 **6개 격자**(논문 표기: 1x1, 1x2, ..., 2x2, 2x3과 그 전치), 최대 **672 x 448** |
| 후처리 | 패딩 제거, **각 행의 끝에 특수 토큰** 추가("줄 바꿈" 표시), 펼치기(flatten) |
| 전역 문맥 | 축소한 이미지 feature를 추가로 이어 붙임 |
| 추가 학습 | **고해상도 전용 사전학습은 하지 않음**. 기존 LLaVA-1.5 데이터로 같은 절차 |
| 격자 겹침 | 논문에서 확인되지 않음(확인 불가) |

**슬라이드 내부 불일치의 해소 (논문)**: 처음 읽으면 "p18은 타일링(LLaVA-1.5), p20은 576(336px 단일)"으로 서로 어긋나 보인다. 논문을 확인하면 **둘 다 맞다**. 576 토큰은 기본 **LLaVA-1.5**(336px 단일 입력, 24 x 24 격자)의 값이고, p18의 타일링은 같은 논문의 확장 변형인 **LLaVA-1.5-HD**다. 슬라이드가 두 변형을 "LLaVA-1.5"라는 이름 하나로 묶어 표기했을 뿐이다. (교수가 "LLaVA 1.5 버전에서는 이런 방식을 사용했다"고 말한 것도 같은 맥락이다. 다만 p20 표의 "LLaVA-1.5 = 576"은 기본형 기준이라는 점을 알아 두면 된다. 이 정리는 논문 확인에 근거하며 슬라이드 자체에 이 구분은 없다.)

**토큰 산수 (일)**: 타일 하나는 224 / 14 = 16이므로 16 x 16 = **256 토큰**이다.

| 구성 | 타일 수 | 토큰 수 | 기본(576) 대비 | attention 쌍(제곱) 비 |
|---|---|---|---|---|
| 기본 LLaVA-1.5 (336px 단일) | - | 576 | 1.00배 | 1.0배 |
| HD 2 x 2 격자 + 전체 1장 | 4 + 1 | 5 x 256 = 1,280 | 2.22배 | 4.94배 |
| HD 3 x 2 격자(672 x 448) + 전체 1장 | 6 + 1 | 7 x 256 = 1,792 | 3.11배 | 9.68배 |

(행 끝 특수 토큰은 각 몇십 개 수준이어서 표에서 뺐다. 필자의 단순 계산이다.) 슬라이드의 2 x 2 + 1 구성이면 이미지 한 장이 **1,280 토큰**이 되고, 단일 336px(576 토큰)보다 attention 비용은 약 5배다. 교수의 "토큰 비용을 많이 내 가면서"의 크기가 이 정도다.

**효과 (논문 표 3)**: 13B 모델에서 336px 기본형과 HD(448 기준)의 비교다.

| 벤치마크 | 13B (336) | 13B-HD (448) | 변화 |
|---|---|---|---|
| VQAv2 | 80.0 | 81.8 | +1.8 |
| GQA | 63.3 | 64.7 | +1.4 |
| VisWiz | 53.6 | 57.5 | +3.9 |
| ScienceQA-IMG | 71.6 | 71.0 | -0.6 |
| TextVQA | 61.3 | 62.5 | +1.2 |

글자나 작은 세부가 중요한 과제(VisWiz, TextVQA)에서 이득이 크고, 세부가 덜 중요한 ScienceQA-IMG에서는 이득이 없거나 약간 떨어진다. 해상도와 토큰 비용의 trade-off가 과제마다 다르다는 교수의 결론을 지지한다(일 해석).

**장단점과 한계 (일)**: (1) 타일마다 **독립**으로 인코딩하므로 타일 경계를 가로지르는 물체는 둘로 쪼개져 보인다. 전체 축소 이미지가 이를 보완한다. (2) 타일이 늘면 시각 토큰이 선형으로 늘어난다. (3) 비전 인코더의 입력 크기를 바꾸지 않으므로 사전학습된 CLIP을 그대로 쓸 수 있다. 이것이 "positional embedding 보간 없이"의 이점이다.

#### 자기 점검 (3.6)

1. Q. p18의 두 갈래 경로는 각각 무엇을 담당하나? A. split(타일) 경로는 고해상도의 세부, resize 경로는 전체 맥락.
2. Q. 224px 기본 ViT-L/14 타일 한 개의 토큰 수와 2 x 2 + 전체 구성의 총 토큰은? A. 256 토큰, 5 x 256 = 1,280 토큰.
3. Q. p18("LLaVA-1.5, 타일")과 p20("LLaVA-1.5 = 576")이 어긋나 보이는 이유는? A. 576은 단일 336px의 기본 LLaVA-1.5, 타일링은 같은 논문의 LLaVA-1.5-HD 변형(논문 확인).
4. Q. 교수가 이 슬라이드에서 강조한 trade-off는? A. 여러 해상도 처리 능력 대 토큰(계산) 비용.

### 3.7 해상도와 토큰 수 (2): 이미지 크기에 따라 토큰 수가 변하는 Qwen2-VL (p19)

![p19 Resolution vs. token count: Dynamic resolution (Qwen2-VL). 위: QwenLM Decoder, 아래 Vision Encoder(Native Resolution Input). 입력 4종과 토큰 수: Picture 1(높이 8204, 너비 1092의 블로그 페이지) 11427 tokens, Picture 2(높이 28, 너비 224) 8 tokens, Picture 3(높이 700, 너비 1260의 산과 바다) 1125 tokens, Video 1(16s, 높이 336, 너비 644의 요트) 2208 tokens](figures/10_p19.png)

**슬라이드가 말하는 것** (슬라이드): p18과 같은 제목 "Resolution vs. token count"와 첫 줄 "More pixels → more tokens → more compute", 소제목 **"Dynamic resolution (Qwen2-VL)"**.

**그림 읽기** (슬라이드 이미지): 아래에서 위로 읽는다.

1. **맨 아래: 입력 4종 (원본 크기대로)**
   - Picture 1: 높이 **8204** x 너비 **1092**. 세로로 아주 긴 블로그 웹페이지("Hello Qwen2" 소개글 스크린샷).
   - Picture 2: 높이 **28** x 너비 **224**. 한 줄짜리 작은 이미지(수식 같은 글줄).
   - Picture 3: 높이 **700** x 너비 **1260**. 바다 위의 산 풍경.
   - Video 1: 길이 **16s**, 높이 **336** x 너비 **644**. 바다 위의 요트가 찍힌 프레임들.
2. **Vision Encoder, "Native Resolution Input" (회색 가로 상자)**: 이미지를 **resize하지 않고 원래 크기대로** 받는다.
3. **토큰 개수 괄호 (색 괄호)**: Picture 1 → **11427 tokens**, Picture 2 → **8 tokens**, Picture 3 → **1125 tokens**, Video 1 → **2208 tokens**. 각 입력의 크기에 비례해서 토큰 수가 변한다.
4. **QwenLM Decoder (큰 회색 상자)**: 위 토큰들(그림 위쪽의 이미지/비디오 토큰과 글 토큰이 섞인 줄)을 **이어 붙여** 한 LLM이 처리한다. 글 토큰은 "Images and videos here.", "Picture 1 is an image from a blog" 같은 문장이다.

**강의에서 교수가 한 말** (강의) [45:23-46:57]: "큐원 2 VL(전사 '큐원'은 Qwen의 오인식)은 요즘 VLM을 쓴다 그러면 거의 기본으로 쓰는 모델 중 하나죠. 이 모델은 LLM에 이런 이미지를 토큰으로 넣기 위해서, 되게 **다양한 사이즈의 이미지**가 있을 때 이걸 그냥 아무렇게나 나와도 다 똑같은 방식으로 패치화해서 넣으면 다 되게 만드는 방식입니다. 여기 보시면 큰 이미지, 가로세로 글씨 써 놓은 게 보이시나요? **8천 얼마 x 1천 얼마**, 엄청 큰 이미지는 패치화하고 나면 토큰이 **만 천 몇 개**나 많이 생기고, 가운데 있는 것처럼 세로 28, 가로 224 이렇게 조그마한 이미지는 토큰이 **8개밖에** 안 됩니다. 중간만 한 건 토큰 한 천 개 되고, 이렇게 다양한 크기의 토큰이 되는데 이래도 잘 되도록 만드는 방식이 Qwen인데, 이걸 어떻게 했는가까지는 제가 다 설명드리지 않을 거고, 이런 걸 가능하게 하는 접근 방식이 있다는 정도만 말씀드리고 궁금하신 분들은 찾아보시는 걸로 하겠습니다" (강의, 오인식 정리). 즉 교수는 **방법의 세부를 설명하지 않았다**. 아래는 논문에서 확인한 세부다.

**Qwen2-VL의 방법 (논문, arXiv 2409.12191, Qwen Team, 2024, 3.1절)**:

1. **Naive Dynamic Resolution**: 이미지를 임의의 해상도로 받아 **가변 개수의 시각 토큰**으로 바꾼다.
2. **ViT 수정**: 원래의 **절대 위치 임베딩을 제거**하고 **2D-RoPE**를 도입했다. 해상도가 다른 이미지들을 하나의 시퀀스로 **패킹**하되 GPU 메모리를 위해 패킹 길이를 제한한다. ViT는 **675M** 파라미터이고 2B, 7B, 72B의 모든 LLM에 같은 ViT를 쓴다.
3. **2 x 2 토큰 병합**: ViT 뒤의 **간단한 MLP 층**이 **인접한 2 x 2 토큰을 하나**로 압축한다. 압축된 토큰 앞뒤에 특수 토큰 `<|vision_start|>`와 `<|vision_end|>`를 둔다. 논문 예: **224 x 224 이미지를 patch_size = 14의 ViT로 인코딩하면 LLM에 들어가기 전에 66 토큰**이 된다.
4. **토큰 수 공식 (일 + 논문)**: 224 / 14 = 16 → 16 x 16 = 256 패치 → 2 x 2 병합으로 /4 = 64 토큰 + 시작/끝 특수 토큰 2개 = 66. 일반적으로 이미지를 **28의 배수**로 맞추고(14 x 2) 토큰 수는 (H / 28) x (W / 28)이다(특수 토큰 제외). Qwen2.5-VL 논문도 "28의 배수로 resize"한다고 적는다.

**슬라이드 숫자를 이 공식으로 검산 (일)**:

| 입력 | H, W | H/28 | W/28 | 토큰 수 | 슬라이드 |
|---|---|---|---|---|---|
| Picture 1 | 8204 x 1092 | 293 | 39 | 293 x 39 = **11,427** | 11427 |
| Picture 2 | 28 x 224 | 1 | 8 | 1 x 8 = **8** | 8 |
| Picture 3 | 700 x 1260 | 25 | 45 | 25 x 45 = **1,125** | 1125 |

세 값이 모두 **정확히 일치**한다(14px 패치 기준으로 보면 Picture 1은 586 x 78 = 45,708개, Picture 3은 50 x 90 = 4,500개, Picture 2는 2 x 16 = 32개이고 모두 /4). 또 교수의 "28 x 224 → 8개"와도 같다. **attention 비용의 감각**: Picture 1을 한 번에 LLM에 넣으면 11,427^2 = 약 1.3억 쌍이고 Picture 2는 8^2 = 64쌍이다. 이미지마다 토큰 수가 이렇게 다르다.

**비디오의 2208 (논문 + 일 계산)**: 논문은 비디오를 **초당 2프레임**으로 샘플링하고 **깊이 2의 3D convolution**으로 시간 방향 두 프레임을 묶어 "2D 패치 대신 3D 튜브"를 처리한다고 한다(이미지는 같은 프레임 2장을 복제한 것으로 취급). 비디오 한 개의 총 토큰은 학습 때 **16,384개**로 제한한다. Video 1의 해상도 336 x 644는 28의 배수로 12 x 23 = 276개의 토큰이 두 프레임 묶음당 나온다. 2208 / 276 = **8**이므로 8개의 시간 묶음, 즉 16 프레임에 해당한다. 길이 16s이므로 **초당 1프레임**의 샘플링이다. 논문 본문(2 fps)대로라면 16초는 32프레임 = 4,416 토큰이 된다. 따라서 슬라이드 그림의 2208이 어떤 샘플링 설정으로 만든 값인지는 **확인 불가**이며 위 설명은 숫자의 일치만 보인 것이다. (이 슬라이드의 숫자 11427, 8, 1125, 2208은 논문 본문 텍스트에서는 찾지 못했고, 논문의 그림 이미지에만 있는 값으로 보인다. 일.)

**토큰 개수의 제한 (논문 3.3.1절 ablation)**: dynamic resolution을 쓸 때 min_pixels = 100 x 28 x 28, max_pixels = 16384 x 28 x 28로 제한한다. 즉 이미지 하나가 **최소 100 토큰, 최대 16,384 토큰**이다(ablation 설정 기준). 평균 시각 토큰은 **1,924개**이고, 고정 해상도 설정(64, 576, 1600, 3136 토큰)과 비교한 표 7에서 InfoVQA 75.89, RealWorldQA 70.07, OCRBench 866, MMMU 53.44를 보고한다. 즉 문서나 인포그래픽처럼 해상도가 중요한 과제에서 이득이 크다.

**학습 단계 (논문 3.2절)**: 3단계로 나눈다.

| 단계 | 학습되는 것 | 데이터 |
|---|---|---|
| 1단계 | **ViT만** (DFN으로 초기화, 고정 위치 임베딩을 2D-RoPE로 교체) | 약 6,000억 토큰 |
| 2단계 | **모든 파라미터** 해제 | 추가 8,000억 토큰의 이미지 관련 데이터 |
| 3단계 | **ViT는 잠그고 LLM만** 지시 데이터로 미세조정 | ChatML 형식 대화 |

사전학습 전체에서 **글 토큰에만 supervision**을 준다. 누적 처리 토큰은 1.4조 개다(Qwen2.5-VL 논문은 Qwen2-VL이 1.2T였다고 적어 두 논문이 서로 다르다).

**LLaVA 방식과 무엇이 다른가 (일)**: LLaVA-HD는 **고정 크기의 인코더를 여러 번** 쓴다(타일). Qwen2-VL은 **인코더 자체를 임의 해상도에 맞게 바꾼다**(절대 위치 임베딩 제거 + 2D-RoPE). 그래서 타일 경계 문제가 없고 토큰 수가 이미지 크기에 자연스럽게 비례하지만, 인코더를 새로 학습해야 한다(1단계가 ViT 단독 학습인 이유).

#### 자기 점검 (3.7)

1. Q. 28 x 224 이미지가 Qwen2-VL에서 8 토큰인 이유는? A. 14px 패치로 2 x 16 = 32 패치, 2 x 2 병합으로 32 / 4 = 8(28의 배수 기준 1 x 8).
2. Q. 8204 x 1092 이미지의 토큰 수는? A. 293 x 39 = 11,427.
3. Q. Qwen2-VL이 ViT에서 바꾼 두 가지는? A. 절대 위치 임베딩 제거와 2D-RoPE 도입, 그리고 ViT 뒤에서 2 x 2 토큰을 MLP로 병합.
4. Q. 교수가 Qwen2-VL의 방법 세부를 어떻게 다뤘나? A. "다 설명하지 않고, 이런 걸 가능하게 하는 접근이 있다는 정도만" 말했다.

### 3.8 비교표와 한 문장 정리 (p20)

![p20 Comparison 표. Model / Connector / Visual tokens per image / LLM: Flamingo(Perceiver Resampler + gated xattn, 64, Frozen), BLIP-2(Q-Former, 32, Frozen), LLaVA-1.5(MLP projector, 576 (336 px), Fine-tuned), Qwen2-VL(MLP + 2 x 2 merge, Dynamic, Fine-tuned)](figures/10_p20.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Comparison". 4행 x 4열 표다.

| Model | Connector | Visual tokens / image | LLM |
|---|---|---|---|
| Flamingo | Perceiver Resampler + gated xattn | 64 | Frozen |
| BLIP-2 | Q-Former | 32 | Frozen |
| LLaVA-1.5 | MLP projector | 576 (336 px) | Fine-tuned |
| Qwen2-VL | MLP + 2 x 2 merge | Dynamic | Fine-tuned |

**표를 읽는 법** (슬라이드 이미지 + 일): 열 하나씩 본다.

- **Connector 열**은 "눈과 뇌 사이의 통역기"의 종류다. 앞의 둘(Perceiver Resampler, Q-Former)은 **learned query + cross-attention**이고, 뒤의 둘(MLP)은 **토큰별 독립 변환**이다. Qwen2-VL은 MLP에 **2 x 2 병합**이 더해진다.
- **Visual tokens / image 열**은 LLM이 이미지 한 장에 쓰는 비용이다. 64, 32는 **query 수가 정한 고정값**, 576은 **336px 해상도가 정한 값**(24 x 24), Dynamic은 해상도에 비례한다.
- **LLM 열**의 Frozen/Fine-tuned는 **학습 방식**이다. Flamingo와 BLIP-2는 LLM을 얼리고 connector만(Flamingo는 gated xattn 층 포함) 학습해 LLM의 언어 능력을 보존하고, LLaVA-1.5와 Qwen2-VL은 LLM도 미세조정해 시각 지시 수행 능력을 끌어올린다. (이 열은 최종 학습 상태의 요약이다. LLaVA는 1단계에서 LLM이 frozen이고, Qwen2-VL도 1단계는 ViT만 학습하므로 "단계마다 다르다"는 점은 4절 p25 표에서 다시 본다.)

**강의에서 교수가 한 말** (강의) [46:57-47:59]: "여기까지 나온 걸 정리해 보면, 커넥터 부분, 즉 비전 입력을 LLM에게 어떻게 줬느냐가 이렇게 나뉘죠. Flamingo는 퍼시버 리샘플러가 있었고 그걸 LLM 안에는 gated cross-attention으로 넣었다는 거고요(궁금하신 분들은 찾아보세요), BLIP-2는 Q-Former를 썼고요. 다음에 토큰 개수가 몇 개인가 하면, **Flamingo와 BLIP-2는 고정**입니다. 고정된 개수의 쿼리가 있어서 64, 32로 돼 있고, LLaVA는 멀티 해상도를 잘 쪼개서 이렇게 되도록 되어 있고, Qwen은 토큰 개수가 **고무줄**이에요, 왔다 갔다 해요. 그리고 LLM은 얼렸냐 파인튜닝했냐는 저렇게 적어 놨습니다" (강의, 오인식 정리).

**압축률 감각 (일)**: 336px 이미지의 기본 패치는 576개다. 이것을 기준으로,

| 방식 | 토큰 수 | 576 대비 |
|---|---|---|
| MLP projector (LLaVA-1.5) | 576 | 1배 (압축 없음) |
| MLP + 2 x 2 병합 (Qwen2-VL) | 144 | 4배 압축 |
| Perceiver Resampler (Flamingo) | 64 | 9배 압축 |
| Q-Former (BLIP-2) | 32 | 18배 압축 |

**압축과 정보의 trade-off (일)**: learned query 방식은 출력 토큰 수가 query 수로 정해지므로 **입력 해상도와 분리**된다. 대신 query가 고르지 못한 세부(작은 글씨, 정밀 위치)는 영구히 사라진다. MLP 방식은 정보를 보존하지만 토큰 수가 해상도에 비례해 비용이 커진다. 이 대비가 이후 오픈 VLM이 MLP 계열을 많이 택하고, 비용은 해상도 정책(3.6, 3.7절)과 토큰 압축(5절)으로 관리하는 방향으로 흐른 이유라고 볼 수 있다(일, 필자의 해석).

**통합 비교 (슬라이드 + 논문 + 일)**:

| 항목 | Flamingo | BLIP-2 | LLaVA-1.5 | Qwen2-VL |
|---|---|---|---|---|
| 연도 | 2022 | 2023 | 2023 | 2024 |
| 비전 인코더 | NFNet-F6 (frozen, 435M) | CLIP ViT-L/14 또는 EVA ViT-g/14 (frozen) | CLIP ViT-L/14-336 (frozen) | 자체 ViT 675M (2D-RoPE, 1단계에서 학습) |
| Connector | 6층 Perceiver Resampler (~194M) | Q-Former (BERT-base 초기화, 188M) + FC | 2층 MLP | MLP + 2 x 2 병합 |
| 이미지당 토큰 | 64 | 32 | 576 | 가변 (28 x 28 영역당 1개) |
| 시각 정보 주입 | LM 블록 사이 gated cross-attention | LLM 입력 앞 soft prompt | 입력 줄에 이어 붙임 | 입력 줄에 이어 붙임 (+ M-RoPE) |
| LLM | Chinchilla 1.4B/7B/70B (frozen) | OPT, FlanT5 (frozen) | Vicuna (미세조정) | Qwen2 계열 1.5B/7B/72B (미세조정) |
| 핵심 학습 데이터 | M3W 등 interleaved 웹 문서 | 1.29억 이미지 + CapFilt | GPT-4 생성 지시 158K + 학술 VQA (총 665K) | 수천억 토큰 규모 (1.4T 토큰 누적) |
| 강점 | few-shot, interleaved, 영상 | 적은 학습 파라미터, LLM 보존 | 단순함, 적은 데이터와 시간 | 임의 해상도, 영상, 문서 |
| 한계 | 구조 복잡, 학습 비용 큼 | in-context 약함, 고정 32 토큰의 정보 손실 | 고정 해상도 (HD 변형은 비용 증가) | 큰 입력은 토큰 폭증 |

(표의 Qwen2-VL "28 x 28 영역당 1개"는 3.7절 공식에 근거한 요약이다.)

**한 문장**: **눈(비전 인코더)과 뇌(LLM)는 재사용하고, 둘 사이의 통역기(connector)만 새로 학습한다. 통역기가 무엇이냐가 토큰 수, 주입 위치, freeze 대상을 결정하고, 시간이 가면서 "복잡한 압축기(Resampler, Q-Former)"에서 "단순한 MLP + 해상도/토큰 정책"으로 이동했다.**

#### 자기 점검 (3.8)

1. Q. 슬라이드 p20 표의 네 모델과 토큰 수는? A. Flamingo 64, BLIP-2 32, LLaVA-1.5 576(336px), Qwen2-VL 가변.
2. Q. 576에서 Resampler, Q-Former, 2 x 2 병합의 압축률은? A. 9배(64), 18배(32), 4배(144).
3. Q. 교수가 Qwen의 토큰 수를 어떻게 표현했나? A. "고무줄"(왔다 갔다 한다).
4. Q. 어느 모델이 LLM을 가장 보존하는가, 그 이유는? A. BLIP-2. LLM에 모듈을 끼우지 않고 입력 앞에 soft prompt만 붙이기 때문(교수 발언).

---

## 4. 학습 레시피: 정렬, 지시 튜닝, 선호 학습 (슬라이드 p21-p25)

![p21 구분 슬라이드: Training Recipes](figures/10_p21.png)

p21은 섹션 제목만 있는 구분 슬라이드다(슬라이드: "Training Recipes"). 3절에서 "어떤 구조인가"를 봤다면 4절은 "그 구조를 어떻게 학습하는가"다. 교수는 이 절을 "사실 지금까지 한 것에 약간 정리하는 느낌"이라고 소개했다 [47:59] (강의, 오인식 정리).

### 4.1 3단계 파이프라인 (p22)

![p22 Three-stage pipeline. Stage 1: alignment pre-training / Image-caption pairs, train connector / Stage 2: instruction tuning (SFT) / VQA, conversation, OCR, chart, document / Stage 3: preference learning / RLHF / DPO](figures/10_p22.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Three-stage pipeline". 세 쌍의 문장이다.

| 단계 | 슬라이드 문구 | 한 줄 설명 |
|---|---|---|
| Stage 1 | alignment pre-training | Image-caption pairs, train connector |
| Stage 2 | instruction tuning (SFT) | VQA, conversation, OCR, chart, document |
| Stage 3 | preference learning | RLHF / DPO |

**그림 읽기** (슬라이드 이미지): 그림 없이 글만 있다. 위에서 아래로 단계가 진행된다는 것만 읽으면 된다.

```
Stage 1 정렬        Stage 2 지시 튜닝            Stage 3 선호 학습
(이미지-캡션 쌍) -> (VQA/대화/OCR/차트/문서) ->  (RLHF / DPO)
connector 학습       connector + LLM 학습         주로 LLM 학습
```

**강의에서 교수가 한 말** (강의) [47:59-50:21]:

- **Stage 1**: "첫 번째는 얼라인먼트를 위한 사전학습입니다. 얼라인먼트라는 게 정렬이잖아요. 자동차에서 '얼라인 보러 간다' 이런 말처럼, **이미지랑 텍스트가 똑같은 공간에 살도록 맞추는 작업**이 얼라인먼트입니다. 그래서 이걸 위해서는 이미지와 캡션 pair가 필요합니다. '이 이미지는 이런 텍스트여야 맞아요'라는 정답을 잔뜩 모아 놓고 **이미지 인코더, LLM은 감안하고** 그 이미지 인코더의 아웃풋을 LLM의 인풋으로 연결해 주는 **커넥터 부분**을 보통 학습합니다."
- **Stage 2**: "LLM 계열에서 흔히 supervised fine-tuning이라고 하는 **instruction tuning** 부분이 두 번째 단계고요. 거기서 이 프리트레인해 놓은 모델들을 가져다 놓고 **visual question answering**을 위해서 쓴다든지, 아까 보셨던 '여기서 뭐가 이상하냐'고 묻는 것, 아니면 **conversation**이 될 수도 있고 **OCR**이 될 수도 있고 **차트 읽기**가 될 수도 있고 어떤 **문서 읽기**가 될 수도 있어요. 이걸 위해서 추가 학습을 하는 게 두 번째 단계인데, 이걸 위해서는 **각각을 위한 데이터셋을 만드는 게 되게 중요**하겠죠. 각 태스크에 맞게 만드시면 되는데 각 태스크의 대표 논문들을 찾아서 읽으시면 도움이 되실 거예요."
- **Stage 3**: "그리고 여기서 끝이 아니고 **LLM들에서 흔히 하는 preference**라는 게 있습니다. RLHF나 다들 이미 아시겠지만 약자를 풀어 보면 reinforcement learning from human feedback이었을 거고, 그다음에 DPO는 (뭐의 약자인지) 말씀해 주실 분 계신가요? 넘어가겠습니다" [49:08-50:21] (강의, 오인식 정리. 교수의 질문에 대한 학생 응답은 전사에 없다).

**각 단계가 필요한 이유 (일)**:

1. **정렬(Stage 1)이 없으면?** connector는 무작위로 초기화되어 있어 비전 인코더의 출력과 LLM의 입력 공간이 전혀 맞지 않는다. 이때 LLM에 시각 토큰을 넣으면 LLM에게는 의미 없는 잡음 벡터다. 먼저 **캡션 같은 쉬운 과제**("이 이미지를 한 문장으로 설명하라")로 connector가 "이 벡터는 '고양이'를 의미하는 토큰 벡터와 비슷하게 행동해야 한다"를 배우게 한다.
2. **지시 튜닝(Stage 2)이 필요한 이유**: 정렬만 끝난 모델은 이미지를 **묘사**할 줄은 알지만 "이 영수증 합계는?", "차트의 가장 높은 막대는?" 같은 **지시를 따르는** 법은 모른다. 다양한 과제의 (이미지, 질문, 답)으로 LLM까지 풀어 학습한다.
3. **선호 학습(Stage 3)이 필요한 이유**: 지시 튜닝된 모델도 **환각**(이미지에 없는 것을 말함)을 하고, 사람이 선호하는 답 형식(길이, 정직함)과 어긋날 수 있다. 사람(또는 다른 모델)이 고른 "더 나은 답"으로 모델을 다듬는다(4.3절).

**비유 (일)**: Stage 1은 통역사에게 두 언어의 기본 단어를 맞추게 하는 단계, Stage 2는 실제 업무(질문에 답하기)를 연습시키는 단계, Stage 3은 고객이 좋아하는 답변 방식으로 다듬는 단계다.

**실제 모델은 이 3단계에 어떻게 대응하나 (논문 + 일)**:

| 모델 | Stage 1 정렬 | Stage 2 지시 튜닝 | Stage 3 선호 |
|---|---|---|---|
| LLaVA | CC3M 필터링 **595K** 쌍, projector W만 | GPT-4 생성 지시 **158K**, W + LLM | (원 논문에는 없음. 이후 LLaVA-RLHF가 추가, 4.3절) |
| LLaVA-1.5 | **558K** 사전학습 | **665K** 혼합 지시, MLP + LLM | 없음 |
| BLIP-2 | Q-Former 표현 학습(ITC/ITM/ITG, 1.29억 이미지) + 생성 학습 | (지시 튜닝 단계는 따로 없음) | 없음 |
| Flamingo | (단일 학습 구조: Resampler와 xattn만 학습) | 해당 단계 구분 없음 | 없음 |
| Qwen2-VL | ViT 사전학습(약 6,000억 토큰) | 전체 파라미터(+8,000억 토큰) 후 LLM 지시 튜닝 | (논문 본문에서 별도 확인하지 않음) |

(Qwen2-VL의 단계 구분은 슬라이드의 3단계와 순서가 다르다. 슬라이드의 틀은 LLaVA 계열의 일반적 레시피이고, 모델마다 변형이 있다는 점이 p25 표의 "Frozen or tuned"가 뜻하는 바다.)

#### 자기 점검 (4.1)

1. Q. 3단계의 이름과 목적은? A. Alignment(connector를 캡션 쌍으로 정렬), Instruction tuning/SFT(VQA, 대화, OCR, 차트, 문서 지시 수행), Preference(RLHF/DPO로 선호 정렬, 환각 감소).
2. Q. 교수가 정렬을 자동차 얼라인먼트에 비유한 뜻은? A. 이미지와 텍스트가 같은 공간에 살도록 맞추는 작업.
3. Q. 정렬 단계에 필요한 데이터는? A. (이미지, 캡션) 쌍.

### 4.2 학습 데이터 (p23)

![p23 Data. 왼쪽 글: Caption pairs: LAION, CC / Interleaved documents: MMC4, OBELICS / OCR, chart and document data / Synthetic instructions from strong LLMs. 오른쪽 초록 상자: 토트넘-첼시 경기 기사(구단 로고 이미지 + "The match between Tottenham Spurs vs Chelsea will kick off from 16:30 at Tottenham Hotspur Stadium, London." + 선수들 경기 사진 + "The derby had been played 54 times ... Chelsea has won 28 times and Spurs had only won 7 times. The remaining 19 matches had ended in draw. However, in recent 5 meetings, Spurs had won 3 times where Chelsea had won the other two times. ...")](figures/10_p23.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Data". 왼쪽 네 줄이다.

1. **Caption pairs**: LAION, CC
2. **Interleaved documents**: MMC4, OBELICS
3. **OCR, chart and document data**
4. **Synthetic instructions from strong LLMs**

**그림 읽기** (슬라이드 이미지): 오른쪽 초록 상자는 **interleaved document**의 실제 모양이다. 위에서 아래로 (1) 두 구단 로고가 나란한 이미지, (2) "The match between Tottenham Spurs vs Chelsea will kick off from 16:30 at Tottenham Hotspur Stadium, London."이라는 글, (3) 선수들이 공을 다투는 경기 사진, (4) "The derby had been played 54 times and the Blues have dominated the Spurs. Out of 54 matches played, Chelsea has won 28 times and Spurs had only won 7 times. The remaining 19 matches had ended in draw. However, in recent 5 meetings, Spurs had won 3 times where Chelsea had won the other two times. ..."라는 글이 **이미지-글-이미지-글** 순서로 이어진다. (검산: 28 + 7 + 19 = 54, 3 + 2 = 5. 일.)

**강의에서 교수가 한 말** (강의) [50:21-52:48]:

- **Caption pair**: "이건 제가 설명 안 드렸고요. **Stable Diffusion을 학습할 때 사용했던 데이터**인데, **LAION**이 되게 유명하고, **CC**는 제가 까먹었네요, Conceptual Captions 그런 데이터셋이고, 전부 다 **웹에서 크롤링**한 데이터셋입니다."
- **Interleaved document**: "이미지 하나, 텍스트 하나, 이미지 하나, 텍스트 하나 이렇게 해서 **문맥을 볼 수 있는** 데이터셋으로는 **MMC4**(녹취 'MMG'), **OBELICS** 같은 게 있는데 오른쪽 같은 겁니다. '이 경기가 언제 시작합니까? 어디서'… 이렇게 **문맥이 있는 글들에 대해서** 무언가 할 수 있는 데이터셋입니다."
- **OCR과 차트**: "OCR이나 차트 같은 건 그 분야에 가서 **책을 잔뜩 스캔한** 거라든지, 차트가 예를 들어 파이 차트면 파이 차트 데이터셋 이런 식으로 있을 거고요."
- **합성 지시**: "이걸 가져다 놓고 **synthetic instruction**을 만들어서, instruction이라는 게 VLM한테 '뭐 해줘', '뭐가 뭐야' 같은 질문이죠. 이런 instruction들을 막 만들어 냅니다. 그러면 **답은 데이터셋에 있던 거예요**. 아까 경기 예시로 보자면, 이 경기가 '몇 분 어디에서 시작합니다'라고 써 있었으면 이제 그걸 가져다 놓고 '이 경기 어디서 시작하나요'라고 **합성**하는 겁니다. 그걸 어떻게 만드는가까지는 설명을 먼저 드려야 되는데, LLM을 쓴다 그러면 이게 (잘 안 들림)… 자세히 설명 안 드려서" [51:24-52:48] (강의, 오인식 정리).

**네 데이터의 역할 (일, 논문 보충)**:

| 데이터 | 모양 | 주로 쓰이는 단계 | 무엇을 가르치나 | 논문에서 확인한 예 |
|---|---|---|---|---|
| Caption pairs (LAION, CC) | (이미지, 짧은 글) 쌍 | Stage 1 정렬 | 이미지-글 대응 | LLaVA: CC3M을 필터링한 595K, LLaVA-1.5: 558K |
| Interleaved documents (MMC4, OBELICS) | 이미지와 글이 번갈아 나오는 웹 문서 | 사전학습(문맥 이해) | 문맥 속 이미지, in-context 능력 | Flamingo M3W(약 4,300만 웹페이지): 제거하면 17% 이상 하락 |
| OCR, 차트, 문서 | 글자와 도표가 많은 이미지 | Stage 2 | 글자 읽기, 표/차트 해석 | LLaVA-1.5의 OCRVQA 80K, TextCaps 22K |
| 합성 지시 | (이미지, GPT가 만든 질문-답) | Stage 2 | 지시 따르기 | LLaVA의 GPT-4 생성 158K |

**왜 interleaved 문서가 필요한가 (논문 + 일)**: 이미지-캡션 쌍은 "이미지 하나에 짧은 글 하나"뿐이라 모델이 **여러 이미지와 글 사이의 문맥**을 학습할 수 없다. 슬라이드의 경기 기사처럼 이미지들 사이에 글이 있고, 뒤쪽 글이 앞의 이미지를 이어받아 설명하는 구조를 학습하면 "그림 몇 장과 설명 몇 개를 보여 주고 마지막 그림을 설명하게 하는" **few-shot, in-context** 능력이 생긴다. Flamingo는 M3W를 빼면 성능이 17% 이상 떨어졌고, BLIP-2는 사전학습 샘플이 이미지-글 쌍 하나뿐이어서 in-context 개선이 없었다고 스스로 한계로 적는다(3절). 같은 현상을 양쪽에서 확인한 셈이다.

**합성 지시의 토이 (일)**: 슬라이드의 경기 기사 글 하나에서 지시를 합성해 보자. 기사에 이미 정답이 들어 있으므로 사람이 새로 쓸 필요가 없다.

| 합성 질문 | 정답(기사에서 가져옴) |
|---|---|
| Where will the match kick off? | Tottenham Hotspur Stadium, London |
| What time will it start? | 16:30 |
| How many of the 54 derbies ended in a draw? | 19 (28 + 7 + 19 = 54로 검산) |
| In the recent 5 meetings, who won more? | Spurs, 3 vs 2 |

이렇게 **정답을 먼저 확보한 상태에서 LLM이 질문 문장을 만든다**. 정답이 데이터에서 왔으므로 LLM이 지어낼 위험이 줄어든다. 이것이 교수의 "답은 데이터셋에 있던 거예요"의 의미다.

**자주 하는 혼동**: "LAION이나 CC는 사람이 쓴 고품질 캡션인가?" 아니다. 웹에서 이미지 옆에 있던 alt-text 등을 긁은 것이어서 **잡음이 많다**. 그래서 BLIP-2는 BLIP-large로 새 캡션을 만들고 CLIP 유사도로 걸러 쓰는 **CapFilt**를 한다(3.4절). 1절에서 본 **re-captioning**(VLM이 학습용 캡션을 다시 쓰는 것)과 같은 발상이다.

#### 자기 점검 (4.2)

1. Q. 슬라이드의 네 가지 데이터는? A. Caption pairs(LAION, CC), Interleaved documents(MMC4, OBELICS), OCR/chart/document, Synthetic instructions from strong LLMs.
2. Q. 경기 기사 예시가 보여 주는 데이터 종류는? A. interleaved document(이미지-글이 번갈아 나오는 웹 문서).
3. Q. 합성 지시에서 정답은 어디서 오나? A. 원래 데이터셋(기사, 차트 등)에 있던 정보.

### 4.3 환각과 선호 학습 (p24)

![p24 Hallucination and preference learning. VLMs describe objects not in the image / LLaVA-RLHF: factually augmented reward model / RLAIF-V: feedback from open-source models / DPO on (faithful, hallucinated) response pairs](figures/10_p24.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Hallucination and preference learning". 네 줄이다.

1. **VLMs describe objects not in the image** (문제)
2. **LLaVA-RLHF**: factually augmented reward model
3. **RLAIF-V**: feedback from open-source models
4. **DPO** on (faithful, hallucinated) response pairs

**그림 읽기** (슬라이드 이미지): 그림 없이 글만 있다. 첫 줄이 문제, 나머지 세 줄이 해법이다.

**강의에서 교수가 한 말** (강의) [52:48-55:52]:

- **LLM의 환각을 먼저 말했다**: "LLM이 hallucination을 엄청 많이 하는데 요즘은 그나마 줄긴 했어요. 혹시 여러 모델 써 보면서 경험을 쌓고 계신 분 계신가요? 제 경험에는 **ChatGPT가 hallucination을 엄청 많이 하더라고요.** 구글(Gemini)이랑 Claude는 뭔가 질문하면 '검색 중' 하고 잠시 나왔다가 답하는데, ChatGPT는 검색도 안 하고 막 대답하더니 막 이상한 소리를 하고 그러더라고요" [52:48-53:57] (강의, 오인식 정리. 모델 평가는 교수의 개인 경험담이다).
- **VLM의 환각**: "VLM도 비슷한 현상이 있습니다. 이 이미지에 있는 **배가 무슨 색이니** 이런 식으로 질문하면 '흰색이에요' 하는데, 사실 **배는 없죠**." 이어서 심리학 수업의 비유를 들었다. "우리 공대 앞에 어떤 사람이 **핫도그 팔던데** 그거 봤나요라고 물으면 사람이 기억을 스스로 조작해서 '핫도그 팔던 것 같은데'라고 대답하는 거, 근데 사실 팔던 사람은 없었어요. 이게 약간 **범죄 수사에도 이용된다**고 하는데, 아무튼 그런 짓을 VLM들이 합니다" [53:57] (강의).
- **RLHF의 부작용**: "RLHF를 하면 이게 **사람이 좋아하는 대답**을 만들어 주는 겁니다. 그걸 향해서 되게 (학습하다 보니) 오히려 **잘못 오버핏**돼서 엉뚱한 소리를 하기도 하고" [54:41] (강의, 오인식 정리).
- **해법 (a) 보상 설계**: "그걸 또 해결하기 위해서 반대로 reward로 **hallucination이 없는 걸 사람이 많이 선택하는 것**을 reward로 계속 주면 hallucination이 좀 없어지기도 하고" [54:49] (강의, 슬라이드의 LLaVA-RLHF 항목과 대응).
- **해법 (b) 값싼 피드백**: "원래 RLHF가 human feedback이잖아요. 휴먼이 계속 피드백 주는 건 비싸니까, 옛날에는 GPT 같은 애들이 A, B 줘 놓고 '뭐가 나았나요?' 막 이렇게 물어봤어요. 요즘은 별로 안 물어보더라고요. (휴먼 피드백을 얻는 건 되게 비싼 일이에요.) 그래서 **사람 대신에 다른 오픈소스 모델을 갖다 놓고 걔한테 피드백을 얻는** 식으로" [54:49-55:38] (강의, 슬라이드의 RLAIF-V 항목과 대응).
- **해법 (c) DPO**: "그다음에 DPO는 **hallucination 버전과 hallucination 없는 버전을 가져다 놓고** hallucination 없는 쪽으로 더 생성하게 해 주세요, 이렇게" [55:38] (강의, 녹취 'BPO'는 DPO의 오인식).
- 결론: "이게 많이 해결되기는 했는데 **여전히 풀어야 하는 문제**" [55:52].

**환각이 생기는 이유 (일)**: LLM은 "그럴듯한 다음 단어"를 내는 모델이어서 이미지에서 근거를 못 찾아도 질문의 형태("배가 무슨 색?")에 이끌려 그럴듯한 답을 만든다. 시각 정보가 흐려지거나 정렬이 약하면 **언어 prior(글만 보고 짐작하는 습관)**가 시각 증거를 이긴다. 또 SFT 데이터에는 "모른다/없다"는 답이 드물고 질문마다 답이 있으므로 "질문에는 항상 답한다"는 편향이 생긴다. 논문 POPE는 LLaVA, MultiModal-GPT, mPLUG-Owl 같은 모델이 "Is there a X in the image?"에 **거의 99% "예"**라고 답하는 과신(overconfident)을 보인다고 보고한다(논문 POPE). 7.1절에서 이 벤치마크를 다시 본다.

**LLaVA-RLHF의 사실 보강 보상 (논문, arXiv 2309.14525, Sun 외, 2023)**: 제목은 "Aligning Large Multimodal Models with Factually Augmented RLHF"다. 핵심 아이디어는 **Factually Augmented RLHF**로, reward model에 **이미지 캡션이나 정답 객관식 선택지 같은 사실 정보**를 추가로 넣어 준다. 이렇게 하면 보상 모델이 "이 응답이 그럴듯한가"가 아니라 "주어진 사실과 맞는가"를 판단하므로 **reward hacking**(보상 모델을 속이는 현상)이 줄어든다. 구체적으로,

- 사람 선호 데이터: LLaVA 데이터 중 1만 개(10K)를 따로 두고 마지막 응답을 SFT 모델로 온도 0.7에서 다시 샘플링해 두 응답 중 **더 환각이 심한 쪽**을 사람이 가려냈다. 약 3,000달러가 들었다고 한다.
- 강화학습 데이터: 5만 개 LLaVA 대화 + A-OKVQA 객관식 12K + yes/no 10K. PPO(KL 패널티), LoRA를 쓴다.
- 왜 필요한가(논문 4.6절): 보통의 RLHF는 LLaVA-Bench는 올리지만 **MMHal-Bench에서는 더 나빠졌다**. 모델이 PPO 도중 환각이 줄어든 응답이 아니라 **더 긴 응답**을 만들어 보상 모델을 조작했기 때문이다.
- 결과: abstract는 "텍스트 전용 GPT-4 성능의 **94%** 수준(기존 최고는 87%), MMHal-Bench에서 기존 기준선 대비 **60% 향상**"을 보고한다. MMHal-Bench는 이미지-질문 96쌍(8개 질문 유형 x 12개 COCO 객체 주제)이고 GPT-4가 채점하며, 환각 탐지에서 GPT-4가 사람과 94% 일치한다고 한다.

**RLAIF-V (논문, arXiv 2405.17220, Yu 외, 2024)**: 제목은 "RLAIF-V: Open-Source AI Feedback Leads to Super GPT-4V Trustworthiness"다. 사람 대신 **오픈소스 모델의 피드백**을 쓰는 방법이다. 핵심은 **divide-and-conquer 채점**이다.

1. **deconfounded 후보 생성**: 같은 디코딩 조건에서 응답 여러 개를 샘플한다.
2. **Divide**: LLM이 각 응답을 **원자적 주장(atomic claim)**으로 쪼갠다.
3. **Conquer**: 주장마다 yes/no 질문으로 바꾸고 오픈소스 MLLM이 (p_yes, p_no)를 낸다.
4. **Combine**: p_no가 p_yes보다 큰 주장의 개수 n_rej를 세고 점수 S = -n_rej로 둔다. 점수 차가 있는 응답 쌍 (y, y')을 선호 쌍으로 만든다(지시당 최대 2쌍, 너무 짧은 좋은 응답은 제외해 길이 편향을 막음).
5. **학습**: 이 쌍으로 **반복적 DPO**를 한다.

결과(abstract와 서론): LLaVA 1.5를 LLaVA-NeXT 34B 라벨러의 피드백으로 학습하면 Object HalBench에서 객체 환각을 **80.7%**, 전체 환각을 **33.7%** 줄인다. 선호 쌍의 사람 일치율은 RLAIF-V **96.7%**, GPT-4V 피드백(VL-Feedback) 92.3%, divide-and-conquer를 뺀 경우 66.7%다(표 3). 슬라이드의 "feedback from open-source models"가 이 논문 제목과 같은 말이다.

**DPO (논문, arXiv 2305.18290, Rafailov 외, 2023)**: DPO는 RLHF의 보상 함수를 재매개화하여 최적 정책이 닫힌 형태로 나오게 하고, "**단순한 분류 손실만으로 표준 RLHF 문제를 푼다**"(RL 샘플링 불필요). 손실(논문 식 7)은 다음과 같다.

$$\mathcal L_{\text{DPO}}(\pi_\theta;\pi_{\text{ref}})=-\mathbb E_{(x,y_w,y_l)\sim D}\Big[\log\sigma\Big(\beta\log\frac{\pi_\theta(y_w|x)}{\pi_{\text{ref}}(y_w|x)}-\beta\log\frac{\pi_\theta(y_l|x)}{\pi_{\text{ref}}(y_l|x)}\Big)\Big]$$

y_w는 선호되는(좋은) 응답, y_l은 비선호(나쁜) 응답, pi_ref는 기준 모델이다. 슬라이드의 "(faithful, hallucinated) response pairs"는 y_w = 이미지에 충실한 응답, y_l = 환각이 섞인 응답을 뜻한다.

**VLM 환각 DPO 토이 (일)**: 이미지에 배가 없다. 질문: "What color is the boat?"

- y_w (faithful): "There is no boat in the image."
- y_l (hallucinated): "The boat is white."

학습 직전 모델은 y_l을 더 선호할 수 있다(질문 형식에 이끌려). 어떤 갱신 뒤 기준 모델 대비 로그 확률이 y_w는 +2, y_l은 -1 변했다면 괄호 안은 beta x (2 - (-1)) = 0.1 x 3 = 0.3이고 sigma(0.3) = 0.574, 손실은 -ln 0.574 = 0.554다. 변화가 없는 초기에는 sigma(0) = 0.5, 손실 0.693이다. 이 손실이 줄어드는 방향은 **y_w의 확률은 올리고 y_l의 확률은 내리는 것**이므로 "배가 없다"고 말하는 쪽으로 모델이 움직인다.

**세 해법 비교 (슬라이드 + 논문 + 일)**:

| 방법 | 피드백 출처 | 핵심 장치 | 무엇이 새로운가 |
|---|---|---|---|
| LLaVA-RLHF | 사람 1만 개 선호 + 사실 정보 | reward model에 캡션/정답 선택지를 추가(PPO) | reward hacking(긴 응답으로 속이기) 완화 |
| RLAIF-V | 오픈소스 MLLM의 주장 단위 yes/no | divide-and-conquer 채점 + 반복 DPO | 사람 비용 제거, 사람 일치율 96.7% |
| DPO (일반) | (선호, 비선호) 쌍 | reward model과 RL 없이 분류 손실 | 단순함, 쌍만 있으면 됨 |

(DPO는 위 두 방법과 같은 층위의 대안이 아니라 **학습 알고리즘**이다. RLAIF-V는 DPO로 학습한다. 슬라이드의 세 번째 줄은 "환각 쌍에 DPO를 적용한다"는 일반 레시피를 말한다. 일.)

**자주 하는 혼동**:

1. "RLHF를 하면 환각이 줄어드는가?" 항상 그렇지 않다. LLaVA-RLHF 논문은 **보통의 RLHF가 오히려 MMHal-Bench를 나쁘게** 만들 수 있음을 보였다. 그래서 보상 설계가 중요하다.
2. "RLAIF-V의 AI는 GPT인가?" 아니다. **오픈소스** 모델이다(이름의 V는 Vision). 같은 계열의 RLAIF와 구분하라.
3. "DPO도 보상 모델을 쓰는가?" 별도의 보상 모델 학습과 RL 루프가 **필요 없다**.

#### 자기 점검 (4.3)

1. Q. 슬라이드 p24의 문제와 세 해법은? A. 문제: VLM이 이미지에 없는 객체를 묘사(환각). 해법: LLaVA-RLHF(factually augmented reward model), RLAIF-V(오픈소스 모델의 피드백), DPO(faithful vs hallucinated 응답 쌍).
2. Q. 교수의 환각 예와 비유는? A. "배가 무슨 색이니?"에 배가 없는데 "흰색"이라고 답함. 비유는 핫도그 파는 사람을 봤다고 기억을 조작하는 것.
3. Q. 교수가 말한 RLHF의 부작용은? A. 사람이 좋아하는 답을 향해 오버핏해서 엉뚱한 소리를 하기도 한다.
4. Q. beta = 0.1, 로그 확률 변화가 +2(좋은 답), -1(나쁜 답)일 때 DPO 손실은? A. 0.554.

### 4.4 단계별 freeze/train 표 (p25)

![p25 What to train at each stage. 표: Stage / Vision encoder / Connector / LLM. 1. Alignment: Frozen / Train / Frozen. 2. Instruction tuning: Frozen or tuned / Train / Train. 3. Preference: Frozen / Frozen or train / Train](figures/10_p25.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "What to train at each stage". 4열 표다.

| Stage | Vision encoder | Connector | LLM |
|---|---|---|---|
| 1. Alignment | Frozen | **Train** | Frozen |
| 2. Instruction tuning | Frozen or tuned | **Train** | **Train** |
| 3. Preference | Frozen | Frozen or train | **Train** |

**표를 읽는 법** (슬라이드 이미지 + 일): 한 행씩 읽고 "이 단계에서 무엇이 변하는가"만 본다. Stage 1은 눈(frozen)과 뇌(frozen) 사이의 통역기만 움직인다. Stage 2는 통역기와 뇌가 함께 움직이고 눈은 보통 얼어 있으나 일부 모델이 푼다(Frozen or tuned). Stage 3은 통역기가 이미 맞춰졌으므로 얼리거나 계속 학습하고 뇌(LLM)만 사람의 선호에 맞춰 조정한다.

**강의에서 교수가 한 말** (강의) [55:52-57:41]: "이 학습 단계 3개를 제가 설명드렸죠. 여기 3개에 대해서 요약을 해 보자면, **비전 인코더는 대부분 프리즈**하는데 instruction tuning 중에는 파인튜닝하는 애들이 몇 개 있다. **커넥터는 초반에 주로 학습**을 많이 하고 preference 때는 안 하는 애들도 있어요. 그리고 **LLM 부분은 초반에는 프리즈**해 놓고 나머지 단계에서 트레인합니다. 이건 VLM 말고 LLM 학습할 때도 이러잖아요. supervised fine-tuning 할 때 LLM을 파인튜닝한 거랑 똑같이 VLM도 instruction tuning할 때 LLM 부분을 트레이닝하는 겁니다."

**왜 이 순서로 푸는가 (교수의 핵심 논리)** (강의): "이걸 약간 전체 원리로 설명해 보자면, 보시면 **비전 인코더는 엄청 큰 거고 LLM도 엄청 큰 거고, 커넥터는 작은 겁니다.** 아까 어떤 건 해 봐야 리니어 2개라고 했었는데, 이 **작은 애들은 먼저 학습해도 괜찮아요. 큰 애들이 약간 기준 축을 잡아주고 있기 때문에**, 그게 어느 정도 되고 나면 큰 애들, LLM이라든지 비전 파트라든지를 학습해야 됩니다. 이 **가운데 커넥터를 안 맞춰 놓고 전체를 풀어 놓고 학습하면 되게 휘청휘청거린다**" [56:30-57:41] (강의, 오인식 정리. "휘청휘청"은 학습이 불안정하다는 뜻으로 교수가 쓴 표현이다).

**이 논리의 수치적 감각 (일)**: LLaVA-1.5급 구성을 가정하자. LLM(Vicuna-7B) 약 67억, 비전 인코더(CLIP ViT-L) 약 3억, connector(2층 MLP, 3.5절 계산) 약 0.02억(2,100만)이다. Stage 1에서 학습하는 비율은 0.021 / (6.74 + 0.30 + 0.021) = 약 **0.3%**에 불과해서 적은 계산(LLaVA는 4시간 이내)으로도 빠르게 정렬된다. 반대로 connector가 무작위인 채로 LLM 67억 개를 모두 풀면 **의미 없는 시각 토큰**에서 오는 gradient가 사전학습된 LLM의 지식을 깎는다("휘청휘청"). 논문 ablation도 같은 방향이다. BLIP-2는 Stage 1을 건너뛰면 OPT에서 **catastrophic forgetting**이 일어난다고 보고했다(3.4절). LLaVA의 Stage 1도 논문 표현으로 "동결된 LLM을 위한 호환되는 시각 tokenizer 학습"이다.

**모델별로 표가 어떻게 달라지는가 (논문 + 일)**:

| 모델 | 비전 인코더 | connector | LLM | 비고 |
|---|---|---|---|---|
| LLaVA Stage 1 | frozen | **train** | frozen | 슬라이드 표 1행과 같음 |
| LLaVA Stage 2 | frozen | train | **train** | 2행("frozen" 쪽) |
| BLIP-2 Stage 1 | frozen | Q-Former train | (LLM 없음) | 표현 학습 |
| BLIP-2 Stage 2 | frozen | Q-Former + FC train | **frozen** | 표 2행과 다름: LLM도 frozen |
| Flamingo | frozen(NFNet) | Resampler + xattn train | frozen | 단일 단계 |
| Qwen2-VL 1단계 | **train(ViT)** | (병합 MLP) | frozen | ViT 단독 학습 |
| Qwen2-VL 2단계 | train | train | **train** | 모두 해제 |
| Qwen2-VL 3단계 | frozen | (명시 없음) | **train** | LLM만 지시 튜닝 |

p25의 표는 일반적 레시피이고, 모델마다 "어디를 푸는가"가 다르다는 점(Frozen or tuned)을 위 표가 보여 준다.

**자주 하는 혼동**: "Frozen이면 gradient가 안 흐르는가?" **파라미터 갱신만 안 한다.** frozen인 LLM 위로도 gradient는 **통과**해 connector에 도달한다. 그래서 LLM을 얼려도 connector가 학습될 수 있다(일).

#### 자기 점검 (4.4)

1. Q. p25 표에서 Stage 1에 학습되는 것은? A. connector만(비전 인코더와 LLM은 frozen).
2. Q. 교수가 connector를 먼저 학습하는 이유로 든 비유와 표현은? A. 큰 모델들이 기준 축을 잡아 주므로 작은 connector부터 맞춘 뒤에 큰 것을 푼다. 안 그러면 "휘청휘청".
3. Q. Stage 3에서 보통 학습되는 것은? A. LLM(connector는 frozen 또는 train, 비전 인코더는 frozen).
4. Q. frozen LLM 위에서 connector가 학습될 수 있는 이유는? A. 파라미터는 고정되지만 gradient는 LLM을 통과해 connector에 도달하기 때문.

---

## 5. Video VLM: 토큰 예산이 곧 설계다 (슬라이드 p26-p31)

![p26 구분 슬라이드: Video VLMs](figures/10_p26.png)

p26은 섹션 제목만 있는 구분 슬라이드다(슬라이드: "Video VLMs"). 교수는 이 절을 이렇게 시작했다. "비디오 얘기를 좀 더 해 보려고 하는데요. 제가 비디오 생성 설명을 할 때 이런 말씀 드렸었죠. 이미지에 비해 비디오는 프레임이 많고, 그러면 레이어도 마찬가지로 시간을 처리하려면 더 많아져야 하고 계산량이 엄청 많아지고 더 어렵다는 말씀을 드렸습니다" [57:41] (강의, 오인식 정리). 그리고 이 절의 슬라이드는 "**그림을 많이 못 넣었으니 다 상상을 잘 해 주면서 들어 주세요**"라고 먼저 양해를 구했다 [57:41-59:01] (강의).

이 절의 구조를 먼저 지도로 그려 두자(일).

```
영상 (수백~수만 프레임)
   │  ① 프레임을 몇 장 쓸까  (p28: uniform / keyframe / dynamic FPS)   ← "토큰이 되기 전"
   ▼
선택된 프레임들 → 비전 인코더 → 프레임당 수백 토큰
   │  ② 프레임당 토큰을 어떻게 줄일까 (p29: pooling / LLaMA-VID 2토큰 / merge)  ← "토큰이 된 후"
   ▼
시각 토큰 열 → ③ 시간 위치를 어떻게 알려줄까 (p30: M-RoPE, 절대 시간)
   ▼
LLM (+ ④ 너무 긴 영상은 기억/검색으로: p31)
```

### 5.1 왜 비디오가 어려운가 (p27)

![p27 Why video is hard. 왼쪽 글: Tokens = tokens per frame × frames / 576 × 64 frames = 36,864 tokens / Adjacent frames are redundant / Temporal order matters. 오른쪽 그림 위: 이미지 U-Net(• Image: x_t → U-Net → ε_θ(x_t,t))과 비디오 U-Net(• Video: 큐브 모양 x_t → U-Net → ε_θ(x_t,t)), 아래: 데이터베이스 아이콘, 서버실 사진, 돈이 불타는 삽화](figures/10_p27.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Why video is hard". 네 줄이다.

1. **Tokens = tokens per frame × frames**
2. **576 × 64 frames = 36,864 tokens**
3. **Adjacent frames are redundant**
4. **Temporal order matters**

**그림 읽기** (슬라이드 이미지): 오른쪽 위의 그림은 비디오 생성 수업에서 본 도식과 같은 구성이다. 왼쪽 "Image" 쪽은 입력 x_t(작은 고양이 사진)가 U-Net(보라색 막대들)을 거쳐 노이즈 예측 ε_θ(x_t, t)가 나오고, 오른쪽 "Video" 쪽은 입력이 **큐브(3D 덩어리)**로 바뀌고 U-Net이 더 커진다. 두 쪽 모두 아래에 "Time Representation"(확산 시간 t의 표현)과 "Fully-connected Layers"가 붙어 있다. 요지는 **이미지에서 비디오로 가면 입력이 한 장에서 덩어리가 되고 네트워크도 비대해진다**는 것이다. 그림 아래의 세 아이콘(데이터베이스, 서버실 사진, 돈이 불타는 삽화)은 **데이터, 계산, 비용**이 함께 폭발한다는 의미로 읽힌다(슬라이드 이미지 읽기, 교수의 직접 해설은 전사에 없음).

**강의에서 교수가 한 말** (강의) [57:41-59:01]:

- 비디오 생성에서 말한 것처럼 비디오는 프레임이 엄청 많다. "1초만 지나도 최소 24프레임, 25프레임이고, 각종 고화질, 고품질 비디오는 **120 fps** 이런 거예요."
- 이미지 생성 모델에서 쓰던 VAE를 비디오에 그대로 가져다 쓰면 "**시간 축의 redundancy를 해결해 주지 않는다**"는 문제가 있었다.
- "시간 순서도 중요한데, 시간 순서를 위한 무언가 특별한 작업을 더 해 줘야 되나" 하는 어려움이 있다. 이것을 어떻게 해결했는가를 이 절에서 본다.

**토큰 예산 계산 (슬라이드 + 일)**: 슬라이드의 첫 두 줄이 이 절의 핵심 식이다.

> 총 시각 토큰 = (프레임당 토큰) x (프레임 수). 예: 576 x 64 = 36,864.

기본 단위인 576은 336px 이미지의 토큰 수(24 x 24)다(3.5절). 한 프레임이 576 토큰이면 8프레임만 해도 4,608, 64프레임이면 36,864다. attention은 토큰 쌍의 제곱에 비례하므로 비용은 훨씬 빨리 커진다.

| 설정 | 프레임당 토큰 | 프레임 수 | 총 토큰 | attention 쌍 (N^2) | 8프레임 576 대비 |
|---|---|---|---|---|---|
| 기본 | 576 | 8 | 4,608 | 약 2.1 x 10^7 | 1배 |
| 기본 | 576 | 32 | 18,432 | 약 3.4 x 10^8 | 16배 |
| **슬라이드 예** | 576 | 64 | **36,864** | 약 1.36 x 10^9 | **64배** |
| 2 x 2 pooling | 144 | 64 | 9,216 | 약 8.5 x 10^7 | 4배 |
| Resampler 64/프레임 | 64 | 64 | 4,096 | 약 1.7 x 10^7 | 0.8배 |
| LLaMA-VID | **2** | 64 | **128** | 약 1.6 x 10^4 | 약 1/1,300 |
| 1시간 @ 1 fps, 576/프레임 | 576 | 3,600 | 2,073,600 | 약 4.3 x 10^12 | 사실상 불가 |
| 1시간 @ 1 fps, 2/프레임 | 2 | 3,600 | 7,200 | 약 5.2 x 10^7 | 가능 |

(모든 값은 필자 계산(일)이다. "attention 쌍"은 FLOPs가 아니라 토큰 쌍의 개수로 센 **상대 비교용 척도**이다. 프레임을 8배 늘리면 토큰이 8배, 쌍은 64배가 된다. 36,864^2 / 4,608^2 = 64.)

**메모리로 보면 (일)**: 0.6.5절의 계산(Llama-7B급에서 토큰당 KV 0.5 MiB)을 쓰면 36,864 토큰의 KV cache는 **18 GiB**, 1시간 @ 1 fps에서 프레임당 576 토큰이면 2,073,600 x 0.5 MiB = 약 **1,000 GiB(1 TiB)**다. 반대로 프레임당 2 토큰이면 7,200 x 0.5 MiB = 약 3.5 GiB다. 요약 슬라이드(p37)가 "Video: the token budget is the main constraint"라고 말하는 이유가 이 숫자다.

**줄이는 축 두 가지 (일, 필자의 정리)**: 총 토큰 = (프레임당 토큰) x (프레임 수)이므로 줄이는 방법은 두 축으로 나뉜다. (a) **프레임 수**를 줄인다: 5.2절. (b) **프레임당 토큰**을 줄인다: 5.3절. 그리고 토큰이 얼마든 (c) **시간 위치**를 알려 줘야 하고(5.4절), (d) 아주 길면 **기억/검색**으로 우회한다(5.5절). 교수의 구분도 같다. "여기(p28)는 **RGB를 토큰으로 만들기 전에** 프레임 자체를 고르는 이야기이고, 다음 장(p29)은 **토큰으로 만들어 놓은 다음에** 압축을 어떻게 할 것인가" [1:00:52] (강의, 오인식 정리).

**"인접 프레임은 중복"과 "시간 순서는 중요"의 의미 (슬라이드 + 일)**: 앞의 것은 **줄일 수 있는 근거**이고 뒤의 것은 **줄일 때 지켜야 할 제약**이다. 1초에 24프레임이면 인접 프레임은 거의 같은 장면이므로 많이 버려도 정보 손실이 작다. 그러나 "문을 열고 나갔다"와 "나갔다가 문을 열었다"는 순서가 다르면 의미가 반대다. 프레임을 섞거나 순서 정보를 잃으면 안 된다. 이 두 줄 사이의 긴장이 5.2-5.4절 전체의 주제다.

#### 자기 점검 (5.1)

1. Q. 576 x 64 프레임의 총 토큰과 8프레임 대비 attention 비용은? A. 36,864 토큰, 64배.
2. Q. 비디오 토큰을 줄이는 두 축은? A. 프레임 수(샘플링)와 프레임당 토큰(압축).
3. Q. 슬라이드가 든 비디오의 두 특성과 그 의미는? A. 인접 프레임은 중복(줄일 근거), 시간 순서가 중요(순서를 지켜야 한다는 제약).
4. Q. 교수가 말한 "VAE를 그대로 쓰면 안 되는 이유"는? A. 이미지용 VAE는 시간 축의 redundancy를 해결해 주지 않는다.

### 5.2 프레임 샘플링: 토큰이 되기 전에 고르기 (p28)

![p28 Frame sampling. Uniform sampling (8-32 frames) / Keyframe selection by similarity or query / Dynamic FPS (Qwen2.5-VL)](figures/10_p28.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Frame sampling". 세 방법이다.

1. **Uniform sampling (8-32 frames)**
2. **Keyframe selection by similarity or query**
3. **Dynamic FPS (Qwen2.5-VL)**

**그림 읽기** (슬라이드 이미지): 그림 없이 세 줄이다. 위에서 아래로 갈수록 **영상 내용을 더 많이 반영**하는 방식이다. 1번은 내용과 무관한 규칙, 2번은 내용(또는 질문)에 따라 선택, 3번은 FPS 자체를 내용과 학습에 따라 변화시킨다.

**강의에서 교수가 한 말** (강의) [59:01-1:00:52]:

- 동기: "그걸(모든 프레임) 다 넣으려면 너무 연산량이 많이 드니까 그냥 **샘플링**을 해야 될 거고요."
- **Uniform**: "첫 번째 방식은 **uniform sampling**이 그냥 8프레임에 한 장, 아니면 30프레임에 한 장 이렇게 고정을 하는 거고 **제일 간단하고 그게 대체로 잘 됩니다**. 그런데 더 잘할 수 있지 않을까 하는 생각에 밑에 있는 것들이 등장했습니다."
- **Keyframe**: "두 번째 방식은 **키 프레임을 어떻게 잘 고르는가**입니다. 키 프레임이라는 게 비디오 중에서 어디가 중요한 건가 하는 거죠. **MPEG 압축 방식의 'MB'**(전사 표기, 아래 주의)라고 보시면, **redundant한 건 좀 건너뛰고 갑자기 뭐가 많이 바뀌었으면 그걸 키 프레임으로 쓰고**, 그리고 방금 말씀드린 **similarity**라는 게 뭐냐 하면, 이웃하는 애들이 부드러우면 걔네들은 별로 안 써도 되고, 그러다가 확 바뀌면 엄청 다르니까 얘는 키 프레임으로 써야 된다는 생각입니다. 아니면 **query**: VLM이니까 instruction에 뭔가 질문을 넣을 거잖아요. 그 **질문에 맞는 키 프레임**을 잘 고르면 대답을 잘하겠지 하는 게 되게 당연하지 않습니까? 그래서 그걸 위한 어떤 의사결정 방법들이 제안됩니다."
- **Dynamic FPS**: "그리고 Qwen 같은 애들은 **FPS를 이렇게 저렇게 다양하게 바꿔 가면서 샘플링**을 해서 학습을 하거든요. 아까 여기서 다른 여러 해상도의 이미지를 넣어도 다 되도록 한다고 했잖아요. 이거랑 마찬가지로 비디오도 **여러 길이 혹은 여러 프레임을 넣어서 학습**해서 걔네들이 다 잘 되도록 하는 방식이 있습니다" [1:00:52] (강의, 오인식 정리).

**[교정 주의] MPEG의 "MB"**: 전사 원문은 "엠팩의 압축 방식의 **MB**라고 보시면"이다(59:36). MB가 정확히 무엇을 가리키는지는 전사만으로는 불확실하다. 이것을 MPEG의 **I-frame**(다른 프레임을 참조하지 않고 단독으로 복원되는 기준 프레임)과 비슷한 개념으로 복원해 볼 수 있으나 이는 필자의 추정이다. 교수의 문장 앞뒤("redundant한 건 건너뛰고 확 바뀌면 키 프레임")는 I-frame/키프레임 개념과 부합하므로 취지는 "변화가 큰 기준 프레임만 뽑는다"로 읽으면 된다(전사 'MB', I-frame은 추정).

**방법별 작은 예 (일)**: 60초 영상, 30fps = 1,800프레임이라고 하자.

- **Uniform**: 8프레임만 쓰려면 1,800 / 8 = **225프레임마다 한 장**(7.5초 간격). 30프레임에 한 장이면 60장이다. 규칙이 단순하고 영상의 길이에 맞출 수 있지만, 짧은 사건(문 열림 1초)이 간격 사이에 끼면 놓친다.
- **Keyframe (유사도 기반)**: 인접 프레임 쌍의 유사도가 [0.99, 0.98, 0.97, 0.40, 0.95, 0.96, 0.30, 0.97]이고 임계값을 0.5로 둔다고 하자. 유사도가 급락한 위치(4번째 쌍과 7번째 쌍)가 **장면이 바뀐 지점**이므로 그 근처 프레임을 키 프레임으로 뽑는다. 장면 전환이 3번뿐인 영상이면 전환 지점 근처 4장만으로도 정보를 대부분 담을 수 있다.
- **Keyframe (질문 기반)**: 질문 "칠판에 뭐라고 쓰여 있나?"의 임베딩과 각 프레임 임베딩의 유사도를 구해 상위 k개를 쓴다. 질문에 맞춰 프레임을 고르므로 같은 영상도 질문에 따라 다른 프레임이 선택된다.
- **Dynamic FPS**: 영상마다 샘플링 속도를 다르게 한다. 정적인 영상은 낮게, 움직임이 큰 영상은 높게 쓸 수 있다.

**논문에서 확인한 샘플링 설정 (논문)**:

| 모델 | 샘플링 | 출처 |
|---|---|---|
| Qwen2-VL | 초당 **2프레임**, 깊이 2의 3D convolution으로 시간 두 프레임을 묶음, 영상당 토큰 **16,384개** 한도(학습), 추론에서는 최대 **80K 토큰**까지 일반화 | 논문 3.1, 3.3.2절 |
| Qwen2.5-VL | **dynamic FPS** 샘플링("dynamic resolution을 시간 차원으로 확장"). 학습 때 FPS를 동적으로 샘플링해 분포를 고르게 함. 30분 넘는 긴 영상은 합성한 긴 캡션을 사용. 최대 수 시간의 영상과 초 단위 사건 위치 지정 | 논문 abstract, 1절, 2.1.2절 |
| LLaMA-VID | **1 FPS** | 논문 3.3절 |
| Flamingo | **1 FPS** | 논문 2.1절 |

**왜 같은 모델을 여러 FPS로 학습하나 (일)**: 학습 때 한 가지 FPS만 보면 추론 때 다른 FPS의 영상에서 성능이 흔들린다. 해상도를 다양하게 학습해서 해상도 변화에 강해지는 것과 같은 논리다. 다만 FPS가 바뀌면 "k번째 프레임이 몇 초인가"가 달라지므로 **시간 위치 인코딩이 절대 시간을 반영해야** 한다. 이것이 5.4절 Qwen2.5-VL의 절대 시간 정렬로 이어진다.

#### 자기 점검 (5.2)

1. Q. 프레임 샘플링 세 방법은? A. Uniform(8-32 프레임), Keyframe(유사도 또는 질문 기반), Dynamic FPS(Qwen2.5-VL).
2. Q. 1,800프레임 영상에서 8프레임을 uniform으로 뽑을 때 간격은? A. 225프레임(30 fps라면 7.5초).
3. Q. 교수의 MPEG 비유에서 전사 표기와 우리의 해석은? A. 전사 "MB", I-frame은 추정. 취지는 변화 큰 기준 프레임을 키 프레임으로.
4. Q. 교수가 말한 uniform의 장점은? A. 가장 간단하고 대체로 잘 된다.

### 5.3 시공간 토큰 압축: 토큰이 된 뒤에 줄이기 (p29)

![p29 Temporal token compression. Spatial pooling per frame / LLaMA-VID: 2 tokens per frame (context token + content token) / Merge similar tokens across space and time](figures/10_p29.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Temporal token compression". 세 방법이다.

1. **Spatial pooling per frame**
2. **LLaMA-VID: 2 tokens per frame** (context token + content token)
3. **Merge similar tokens across space and time**

**그림 읽기** (슬라이드 이미지): 그림 없이 세 줄이다. 세 방법은 **압축의 단위**가 다르다. 1번은 프레임 안의 공간(가로, 세로)을, 2번은 프레임 전체를 토큰 2개로, 3번은 공간과 시간에 걸쳐 비슷한 토큰끼리를 합친다.

**강의에서 교수가 한 말** (강의) [1:00:52-1:03:00]:

- 구분: "이건 비디오 중에서 프레임 자체를 모르는(고르는) 이야기였고, 이 다음 장에서 설명드릴 건 **RGB를 토큰으로 만들어 놓은 다음에 컴프레션을 어떻게 할 것인가**입니다."
- **Spatial pooling**: "프레임별로 **풀링**을 하는, 그러니까 가로세로 축을 좀 줄이면 토큰이 줄어들겠죠."
- **LLaMA-VID**: "(녹취 '나마 빌드')는 **프레임 하나당 토큰 두 개만** 써서 표현을 했다고 하는데, **context token**하고 **content token**(녹취 '컨텍스 토큰, 텐트 토큰')이 단어가 되게 비슷하지만 다른 말인데, 컨텍스트 하나 컨텐트 하나를 가져다 쓰는 방식이 있고요."
- **Token merging**: "그다음에 **토큰 머징**이라는 계열의 방식들이 있는데, **비슷한 토큰들은 머지를 하는** 겁니다. 근데 그걸 **공간 축과 시간 축에 대해서 다** 해요. 예를 들어 아까 같은 **바다 이미지**면 이 바닥 부분에 토큰이 한 100개 나오면 그 100개를 다 쓸 필요가 없겠죠. 그걸 그냥 다 합쳐서 **한 토큰으로 처리해 버리는** 이런 걸 하는 게 토큰 머징입니다."
- 보충: "이 **토큰 컴프레션 계열은 비디오 VLM에만 쓰이는 게 아니고 경량화** 같은 데도 많이 쓰이거든요. 그런 거 찾아보시면 재밌어요" [1:02:58] (강의, 오인식 정리).

**세 방법의 비교 (일)**:

| 방법 | 줄이는 대상 | 전 → 후 (예) | 내용 의존? | 특징 |
|---|---|---|---|---|
| Spatial pooling | 프레임 안 공간 | 24 x 24 = 576 → 2 x 2 평균 풀링 12 x 12 = 144 | 아니오 (고정 규칙) | 단순, 세부가 무뎌진다 |
| LLaMA-VID | 프레임 전체 | 576 → 2 | 질문에 의존(context) + 평균(content) | 극단적 압축(288배) |
| Token merging | 비슷한 토큰 | 바다 영역 100토큰 → 1 | 예 (유사도) | 적응적, 공간 + 시간 |

#### 5.3.1 Spatial pooling: 가장 단순한 압축

프레임당 24 x 24 토큰 격자에서 2 x 2 평균 풀링을 하면 12 x 12 = 144 토큰이 된다(4배 감소). 64프레임이면 36,864 → 9,216이고 attention 쌍은 16분의 1이 된다(일). 3.8절의 Qwen2-VL의 "2 x 2 병합"과 같은 모양의 압축이다(단 Qwen2-VL은 풀링이 아니라 학습되는 MLP로 병합). 정보 손실이 균일하게 발생하므로 작은 글씨나 세밀한 물체가 뭉개질 수 있다.

#### 5.3.2 LLaMA-VID: 프레임당 2 토큰 (논문, arXiv 2311.17043, Li 외, 2023)

**동기 (논문 서론)**: "BLIP과 LLaVA는 이미지 한 장에 각각 32개와 256개 넘는 토큰이 필요하다. **10K 프레임 영상**이면 32만 토큰이 넘는다." 논문의 제목 "An Image is Worth 2 Tokens in Large Language Models"가 목표다. 한 프레임을 **두 종류의 토큰**으로 표현한다.

**두 토큰 (논문 3.1-3.2절)**:

1. **Context token (문맥 토큰)**: **사용자 지시(질문)에 맞춰** 이미지 전체의 맥락을 한 토큰으로 요약한다. 만드는 법: 텍스트 디코더(기본값 Q-Former, 대안 BERT)가 사용자 지시와 시각 임베딩으로부터 **text-guided query Q_t**를 만든다. 이어서 **context attention**이 질문과 관련된 시각 feature를 가중 합산해 **하나의 토큰 E_t(1 x C)**로 압축한다. 논문 알고리즘 1의 요지: attention 가중치 = softmax(text_q @ vis_embed^T / sqrt(C)), 가중 합, query에 대해 평균, 선형층 `ctxproj`.
2. **Content token (내용 토큰)**: 프레임의 시각 feature를 **평균 풀링**해서 만든다. "영상 입력에서는 효율을 위해 **전역 풀링**으로 1개, 단일 이미지에서는 세부를 보존하도록 더 많은 토큰을 쓴다."
3. 두 토큰 모두 **선형층으로 LLM 공간에 투영**하고 한 프레임을 [context ; content]로 이어 붙인다.

**토큰 수 (논문)**: 영상은 프레임당 **1(context) + 1(content) = 2 토큰**, 단일 이미지는 context 1개 + content n개이고 표 3에서 n = (336 / 14)^2 = 576이다. 프레임은 **1 FPS**로 뽑는다. 그래서 1시간 영상(3,600프레임)이 7,200 토큰이다(일 계산).

**학습 3단계 (논문 3.3절)**:

| 단계 | 데이터 | 학습되는 것 |
|---|---|---|
| 모달리티 정렬 | **79만 개**: LLaVA 필터링 CC3M 이미지-캡션 55.8만 + WebVid-2.5M 영상-캡션 23.2만 | context attention과 projector (비전 인코더, 텍스트 디코더, LLM은 frozen) |
| 지시 튜닝 | ShareGPT 4만 + 이미지 VQA 62.5만 + 영상 QA 9.8만(ActivityNet 관련) | 비전 인코더를 뺀 모든 모듈 |
| 긴 영상 튜닝 | 긴 QA 1.5만: 영화 장면 대화 9천(MovieNet 400편 이상, 스크립트, GPT-4/Claude-2 생성) + LongLoRA 6천 | 같음 |

각 단계 1 epoch, 8 x A100. 비전 인코더는 EVA-G, LLM은 Vicuna 7B/13B다. 결과 예(표 1, 7B): MSVD-QA 69.7, MSRVTT-QA 57.7, ActivityNet-QA 47.4. 표 3(이미지, 7B, 336): GQA 64.3, MME 1521.4, POPE 86.0.

**Q-Former와의 관계 (논문)**: LLaMA-VID에서 Q-Former는 LLM으로 가는 **고정 32 토큰 병목이 아니라**, 사용자 지시에 조건화된 query를 만드는 **텍스트 디코더**로 쓰인다. 토큰이 1개로 줄어드는 것은 context attention과 풀링 덕분이다.

**토이 (일, context attention)**: 프레임에 패치 feature가 4개 있고 사용자 질문이 "빨간 공은 어디 있나?"이다. 질문과의 attention 가중치가 패치 [0.05, 0.80, 0.10, 0.05]라고 하자. context token은 가중 합이므로 **패치 2의 정보가 80%** 섞인 벡터다. 같은 프레임에 다른 질문("하늘은 무슨 색?")이 오면 가중치가 하늘 패치로 옮겨 가 다른 context token이 나온다. 반면 content token은 4개 패치의 평균이어서 질문과 무관하다. 즉 프레임당 2 토큰이지만 **하나는 질문에 맞춘 요약, 하나는 일반 요약**이다.

**한계 (일)**: 프레임 전체를 토큰 2개에 담으므로 세밀한 질문(작은 글씨, 정밀 위치)에는 약하다. 대신 **영상을 아주 길게** 넣을 수 있다. 압축 강도와 세부 보존이 trade-off다.

#### 5.3.3 Token merging: 비슷한 토큰을 합치기

교수의 설명(바다 영역 100토큰 → 1토큰)을 구체화하는 두 논문을 확인했다.

**ToMe (논문, arXiv 2210.09461, Bolya 외, 2022, ICLR 2023)**: 제목 "Token Merging: Your ViT But Faster". **학습 없이** 기존 ViT의 처리량을 높이는 방법이다. 블록마다 토큰을 **r개(비율이 아닌 개수)** 줄인다. 방법은 **bipartite soft matching**이다.

1. 토큰을 거의 같은 크기의 두 집합 A와 B로 나눈다.
2. A의 각 토큰에서 B에서 **가장 비슷한 토큰**으로 간선을 하나씩 긋는다(유사도는 attention의 key K의 코사인).
3. 가장 비슷한 간선 r개만 남긴다.
4. 연결된 토큰들을 **평균**으로 합친다.
5. 두 집합을 다시 이어 붙인다.

attention 층과 MLP 층 사이에서 쓰며 합쳐진 토큰의 크기 s를 attention에 반영한다(softmax(QK^T / sqrt(d) + log s), proportional attention). 결과로 ViT-L @ 512와 ViT-H @ 518의 처리량을 약 2배, 비디오에서 ViT-L은 2.2배로 올리면서 정확도 하락은 0.2-0.3%다(abstract).

**토이 (일)**: 2차원 feature에서 A = {a1 = [1, 0], a2 = [0, 1], a3 = [0.9, 0.1]}, B = {b1 = [1, 0.1], b2 = [0, 1], b3 = [0.1, 1]}. 코사인 유사도 행렬(행 a, 열 b)은 다음과 같다.

```
        b1     b2     b3
  a1   0.995  0.000  0.100
  a2   0.100  1.000  0.995
  a3   1.000  0.110  0.209
```

A의 각 토큰이 고른 최선의 상대와 유사도는 a1→b1 (0.995), a2→b2 (1.000), a3→b1 (1.000)이다. r = 2이므로 가장 유사한 간선 둘, a3-b1과 a2-b2를 합친다. b1' = (a3 + b1) / 2 = [0.95, 0.10], b2' = (a2 + b2) / 2 = [0, 1]. 남는 토큰은 a1, b1', b2', b3로 **6개에서 4개**가 된다. 이미 거의 같은 벡터끼리만 합쳤으므로 정보 손실이 작다.

**Chat-UniVi (논문, arXiv 2311.08046, Jin 외, 2023)**: 영상 LLM에서 **공간과 시간에 걸쳐** 병합하는 예다. 시각 토큰을 **DPC-KNN**(k-최근접 이웃 기반 density peaks clustering)으로 점진적으로 묶고, 영상에서는 프레임 feature에도 같은 클러스터링을 해서 **이벤트**를 얻는다. 같은 클러스터의 토큰은 평균으로 합친다. 결과는 **다중 스케일의 동적 시각 토큰**이고 "긴 영상일수록 더 많은 토큰을 받는다". 비전 인코더는 CLIP이다. (ToMe는 매칭 기반이고 Chat-UniVi는 클러스터링 기반이라는 차이가 있다. 두 논문 외에 PruneVid나 DyCoke 같은 최근 방법은 이번에 확인하지 않았다.)

**압축 후 토큰 예산 (일)**: 위 방법들을 5.1절의 64프레임 예에 적용하면 576 x 64 = 36,864가 pooling으로 9,216, Resampler로 4,096, LLaMA-VID로 128(288배 감소)이 된다. 선택은 **과제의 요구**에 달려 있다. 짧은 클립의 세부 질문이면 pooling이나 merging이, 시간이 긴 영상의 줄거리 질문이면 LLaMA-VID류가 적합하다.

#### 자기 점검 (5.3)

1. Q. 576 x 64 프레임에 LLaMA-VID를 쓰면 총 토큰은? A. 2 x 64 = 128(36,864에서 288배 감소).
2. Q. LLaMA-VID의 두 토큰은 각각 어떻게 만들어지나? A. context token은 질문에 조건화된 cross-attention으로, content token은 프레임 feature의 평균 풀링으로(논문).
3. Q. ToMe가 토큰을 합치는 절차의 핵심 단어는? A. bipartite soft matching: A/B 분할, A의 각 토큰이 B에서 가장 비슷한 토큰과 연결, 상위 r개 간선을 평균 병합.
4. Q. 교수가 토큰 압축이 비디오 VLM 외에 쓰인다고 한 곳은? A. 모델 경량화.

### 5.4 시간 위치 인코딩 (p30)

![p30 Temporal position encoding. 왼쪽: M-RoPE: separate rotary IDs for t, h, w / Qwen2.5-VL: temporal IDs aligned to absolute time → second-level event localization / cf. 3D RoPE in video generation (Week 3). 오른쪽: 논문 Figure 1 "Position design of different multimodal RoPE variants" 6개 3D 도식 (a) Vanilla RoPE / V2PE (b) MRoPE (c) VideoRoPE / HoPE (d) CircleRoPE (e) IL-RoPE / Omni-RoPE (f) MHRoPE / MRoPE-I](figures/10_p30.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Temporal position encoding". 왼쪽 세 덩어리다.

1. **M-RoPE: separate rotary IDs for t, h, w**
2. **Qwen2.5-VL: temporal IDs aligned to absolute time → second-level event localization**
3. **cf. 3D RoPE in video generation (Week 3)**

**문제: 1D RoPE의 거리 왜곡 (강의 + 일)**: 먼저 0.6.6절의 RoPE 복습을 떠올리자. 일반 RoPE는 토큰에 0, 1, 2, ... 한 줄로 번호를 붙인다. 비디오 토큰을 (시간, 높이, 너비) 격자에서 **한 줄로 펼쳐** 번호를 매기면 거리가 왜곡된다. 교수의 설명이다. "비디오가 이렇게 있을 때 가로, 세로, 시간 축이 있으면 그냥 펼치면 이렇습니다. 0, 1, 2, 3, 4... 이 뒤에 시간까지 다 해서 맨 끝에 가로, 세로, 시간 작업한 거 다 인덱스가 될 거니까 이걸 쭉 풀어 놓은 거예요. 근데 이러면 **첫 번째 픽셀과 다음 프레임의 같은 위치 픽셀**의 관계는 **높이 곱하기 너비만큼** 멀리 있고, 그 옆 픽셀은 그냥 1만큼 떨어져 있잖아요. 이런 게 되게 이상하죠" [1:04:06] (강의, 오인식 정리).

**토이 (일, 1D 펼침의 거리)**: 프레임당 2 x 2 = 4 토큰, 2프레임이다. 1D 번호는 프레임 1이 0, 1, 2, 3, 프레임 2가 4, 5, 6, 7이다. 프레임 1의 (0, 0) 토큰(번호 0)과 프레임 2의 **같은 위치** 토큰(번호 4)의 거리는 4(= H x W)이고, 같은 프레임의 옆 토큰은 거리 1이다. 실제 24 x 24 격자라면 같은 위치의 다음 프레임은 거리 **576**, 세로로 옆 칸은 24, 가로로 옆 칸은 1이다. "시간이 한 칸 떨어진 것"이 "공간이 한 칸 떨어진 것"보다 훨씬 멀리 번호가 매겨진다.

**M-RoPE (논문, Qwen2-VL 3.1절)**: 교수는 "m-RoPE(녹취 '엠 로프')는 multimodal RoPE의 줄임말이다. 멀티모달이라는 건 여러 모달리티를 관통하는 RoPE라는 얘기"라고 설명했다 [1:03:00-1:04:06] (강의, 오인식 정리). 논문은 원래의 rotary embedding을 **세 성분(시간, 높이, 너비)으로 분해**한다고 한다. 규칙은 다음과 같다(논문 원문 요지).

- **텍스트**: 세 성분이 **같은 위치 ID**를 쓴다 → 1D-RoPE와 기능적으로 같다.
- **이미지**: 시각 토큰의 **시간 ID는 상수**, 높이와 너비 ID는 이미지 안의 위치에 따라 서로 다르게 부여한다.
- **비디오**: **시간 ID가 프레임마다 증가**하고 높이, 너비 ID는 이미지와 같은 방식이다.
- **여러 모달리티**: 각 모달리티의 번호는 **앞선 모달리티의 최대 ID에 1을 더한 값**에서 시작한다.
- 효과: 이미지와 영상의 위치 ID 값이 작아져 **더 긴 시퀀스로 외삽**할 수 있다.

교수의 말도 이와 같다. "m-RoPE는 텍스트가 이만큼 가다가, 그다음에 가로, 세로, 프레임 이렇게 **같은 시간에 대해서는 납작하게 붙는** 거거든요. 이 뒤에 걸 보시면 좀 더 잘 보이죠. 시간을 통일해서 납작하게" [1:04:06-1:05:30] (강의, 오인식 정리).

**토이 (일, 위 규칙을 숫자로)**: 텍스트 3토큰("Describe", "the", "clip"), 이어서 2프레임 비디오(프레임당 2 x 2 토큰), 이어서 텍스트 2토큰이 있다. 위 규칙(논문)을 적용하면 (t, h, w) ID는 다음과 같다. 단, 이 표는 논문의 규칙을 필자가 숫자로 풀어 쓴 예이고 실제 구현의 세부(오프셋 처리 등)는 확인하지 않았다.

| 토큰 | (t, h, w) | 비고 |
|---|---|---|
| Describe | (0, 0, 0) | 텍스트: 세 성분 같음 |
| the | (1, 1, 1) | |
| clip | (2, 2, 2) | |
| 프레임 0, 좌상 | (3, 3, 3) | 시작 = 앞 최대 ID(2) + 1 |
| 프레임 0, 우상 | (3, 3, 4) | w만 증가 |
| 프레임 0, 좌하 | (3, 4, 3) | h만 증가 |
| 프레임 0, 우하 | (3, 4, 4) | |
| 프레임 1, 좌상 | (4, 3, 3) | **t만 1 증가** (공간 ID는 프레임 0과 같음) |
| 프레임 1, 우상 | (4, 3, 4) | |
| 프레임 1, 좌하 | (4, 4, 3) | |
| 프레임 1, 우하 | (4, 4, 4) | |
| (다음 텍스트 1) | (5, 5, 5) | 시작 = 앞 최대 ID(4) + 1 |
| (다음 텍스트 2) | (6, 6, 6) | |

두 프레임의 같은 위치 토큰은 **t만 1 다르다**(1D 펼침에서는 거리 4였다). 같은 프레임의 옆 토큰은 h나 w만 1 다르다. 즉 **거리가 구조(시간 1칸, 공간 1칸)에 맞게 표현**된다. 또 모든 ID가 0-6 범위에 머문다(1D였다면 0-12). 24 x 24 격자, 64프레임이면 1D 번호는 36,864까지 가지만 M-RoPE의 시간 성분은 64, 높이와 너비는 24 수준이다.

**여러 RoPE 변형을 한 장에 (슬라이드 이미지 + 논문)**: 오른쪽 그림은 논문 **arXiv 2510.23095**, "Revisiting Multimodal Positional Encoding in Vision-Language Models"(Huang 외, Qwen 팀, 2025)의 Figure 1이다. 캡션은 "Position design of different multimodal RoPE variants. The illustrated example follows an interleaved multimodal sequence: `<system prompt>`, `<video 1>`, `<text>`, `<image 1>`, `<text>`, `<image 2>`, `<text>`, `<image 3>`, `<text>`, `<generated text>`."이다. 각 도식은 이 시퀀스의 토큰 위치 ID를 **3축(T, H, W)의 점**으로 그린 것으로, 주황색 사각형은 이미지/비디오 토큰, 파란 점은 텍스트 토큰, 초록은 생성 텍스트다. 빨간 메모는 각 변형의 **약점**을 지적한다(슬라이드 이미지 읽기).

| 패널 | 이름 | 그림의 빨간 메모(약점) |
|---|---|---|
| (a) | Vanilla RoPE / V2PE | "Fast-growing Position IDs", "without 3D Structure" (ID가 빨리 커지고 3D 구조가 없다) |
| (b) | MRoPE | (메모 없음. 기준선) |
| (c) | VideoRoPE / HoPE | "Modalities Confusion in Generation!" (생성 시 모달리티 혼동) |
| (d) | CircleRoPE | "Squeezed Video Frames", "Large ID Spacing Across Modalities" |
| (e) | IL-RoPE / Omni-RoPE | "Not Compatible with Text-only RoPE" |
| (f) | MHRoPE / MRoPE-I | "Attention Sink Near (t,0,0)", "More Focus on Visual Info" (메모에는 이점도 함께 표시) |

이 논문의 요지(논문): 위치 설계의 **세 가지 지침**을 제안한다. (i) **positional coherence**: 모호하지 않은 좌표와 모달리티 간 간격. (ii) **full frequency allocation**: 모든 위치 축이 **전 주파수 대역**을 쓸 수 있어야 함. (iii) **preservation of textual priors**: 텍스트 RoPE는 기본 LLM의 것과 같게 유지. 이를 만족하는 두 가지 간단한 변형 **MHRoPE**(축마다 다른 attention head 배정)와 **MRoPE-Interleave(MRoPE-I)**(feature 채널을 t, h, w 축에 **라운드 로빈**으로 배분해 각 축이 전 주파수를 쓰게 함)를 제안하고, 일반 및 세밀한 멀티모달 이해에서 기존 방법보다 일관되게 좋다고 보고한다. 교수는 이 그림을 직접 해설하지 않았다. "이걸 다 설명하려고 가져온 건 아니고, 이런 방식으로 그림을 읽으시면 이렇게 되게 다양한 RoPE 방식이 있구나" 정도의 소개였다 [1:05:30] (강의).

**Qwen2.5-VL: 시간 ID를 절대 시간에 정렬 (논문, arXiv 2502.13923 + 강의)**:

- **강의**: "Qwen도 좀 특별한 방식을 쓰는데, 얘는 **temporal 번호를 절대 시간에다가 맞췄습니다**. 예를 들어서 3초에 있으면 그게 포지셔널 인코딩에서는 꼭 3이 들어가 있어야 한다, 이런 식으로. (교수 정정: '3의 배수라고 해야 되는데') 아무튼 **몇 초에 뭐가 일어났습니다**라는 작업을 좀 더 잘하기 위해서 이런 포지셔널 인코딩을 썼어요. 예를 들어 비디오를 하나 주고요 '이 여자가 언제 넘어지나요?' 하면 '**7초에 넘어지나요?**' 이런 대답을 잘하기 위해서" [1:05:30] (강의, 오인식 정리).
- **논문**: "텍스트 timestamp를 따로 넣거나 별도 head를 쓰는 다른 방법과 달리, **MRoPE ID를 timestamp에 직접 정렬**하는 새롭고 효율적인 전략을 도입했다. 이 방식은 시간 차원 **ID 사이의 간격**을 통해 시간의 속도(tempo)를 이해하게 하며 추가 계산 비용이 없다." 또 "Qwen2-VL에서 MRoPE의 시간 위치 ID는 **입력 프레임 수에 묶여** 있어서 내용 변화 속도나 사건의 절대 시각을 반영하지 못했다. 시간 ID의 간격을 활용하면 **FPS 샘플링 속도가 다른 영상들에서도 일관된 시간 정렬**을 학습한다."
- **정확한 간격**: ID 한 칸이 몇 초인지는 논문 본문에 명시되어 있지 않다(확인 불가).

**토이 (일; ID 한 칸 = 0.5초라는 필자의 가정)**: 같은 10초 영상을 2 fps로 뽑으면 프레임은 0, 0.5, 1.0, ... 초에 있고, 1 fps로 뽑으면 0, 1, 2, ... 초에 있다. 프레임 **인덱스**를 시간 ID로 쓰면(Qwen2-VL 방식) 2 fps에서 인덱스 6은 3초, 1 fps에서 인덱스 6은 6초이므로 같은 ID가 다른 시각을 뜻한다. **절대 시간에 맞추면**(ID = 초 / 0.5) 두 경우 모두 3초 프레임의 ID가 6이므로 모델이 FPS와 무관하게 "ID 6 = 3초"를 배운다. 이때 "7초에 넘어진다"는 답은 ID 14 부근의 토큰에 주목해서 나온다. 가정한 0.5는 설명용이다.

**3D RoPE와의 연결 (강의)**: 교수는 "예전에 **비디오 생성에서 RoPE를 3D로 쓴다**는 얘기를 했었고, 저번 시간 **오디오-비디오**에서도 이런 RoPE를 어떻게 쓰느냐가 문제였는데, 그걸 다 연결해서 결국 같은 게 여러 군데 쓰이는구나, 되게 중요한 기술이구나" 하고 짚었다 [1:06:38] (강의, 오인식 정리). 슬라이드의 "cf. 3D RoPE in video generation (Week 3)"가 이것이다. **주차 표기 주의**: 슬라이드 p30의 "Week 3"과 p34의 "cf. Flow Matching (Week 2)"는 수업 자료 폴더 구성과 주차 번호가 맞지 않는 표기로 보인다. 슬라이드 글자를 그대로 인용했을 뿐이며 "비디오 생성 수업의 3D RoPE", "앞서 배운 flow matching" 정도의 뜻으로만 읽고 주차 번호는 신뢰하지 않는 것이 안전하다.

#### 자기 점검 (5.4)

1. Q. 프레임당 2 x 2 토큰, 2프레임에서 1D 펼침의 같은 위치 거리와 M-RoPE의 차이는? A. 1D는 거리 4(= H x W), M-RoPE는 t ID만 1 차이.
2. Q. 논문에서 M-RoPE가 텍스트와 비디오에 ID를 매기는 규칙은? A. 텍스트는 세 성분이 같은 ID, 비디오는 시간 ID가 프레임마다 증가하고 h, w는 이미지와 같다. 다음 모달리티는 앞 최대 ID + 1에서 시작.
3. Q. Qwen2.5-VL이 시간 ID를 절대 시간에 맞추는 이유는? A. FPS가 달라도 ID 간격이 같은 시간을 뜻하도록 해 초 단위 사건 위치 지정(예: "7초에 넘어진다")을 가능하게 한다.
4. Q. 논문 2510.23095의 세 지침은? A. positional coherence, full frequency allocation, preservation of textual priors.

### 5.5 긴 영상 이해 (p31)

![p31 Long video understanding. Hour-long video exceeds any context window / Memory banks and streaming encoders / Retrieve relevant clips, then answer / Open problems: temporal reasoning, causality, event counting](figures/10_p31.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Long video understanding". 네 줄이다.

1. **Hour-long video exceeds any context window** (문제)
2. **Memory banks and streaming encoders** (해법 1)
3. **Retrieve relevant clips, then answer** (해법 2)
4. **Open problems: temporal reasoning, causality, event counting**

**그림 읽기** (슬라이드 이미지): 그림 없이 문제 - 해법 - 미해결 문제 순서의 글이다.

**강의에서 교수가 한 말** (강의) [1:07:11-1:11:15]:

- **문제**: "비디오의 길이가 1초짜리도 있겠지만 긴 것도 있을 거예요. 그러면 이런 걸 어떻게 할 것인가. 예를 들어 이런 **트랜 뉴엘**(전사 불명, 아마도 '영화 같은 긴 영상')을 만들어 주고 이렇게 많은 큰 이미지 또는 긴 비디오를 넣으면 토큰이 1만 개가 될 수도 있고 **100만 개**가 될 수도 있어요. 그러면 과연 이 모델이 잘할 거냐, 그렇지 않을 겁니다. LLM에서도 뒤에 하다 보면 **앞에 걸 까먹고** 그러잖아요. 앞에 분명히 세션 시작할 때 '내 이름은 ○○○이라고' 해 놨는데 뒤에 하다 보니까 '내 이름이 뭔가요' 물어보고 그러잖아요. **컨텍스트 윈도우를 넘어간다**는 게 그거예요."
- **해법 1 (메모리와 스트리밍)**: "그런 걸 해결하기 위해서 **memory bank**를 사용하는 방식도 있고, 그러면 이 메모리 뱅크를 쓰려면 메모리에 모든 비디오를 다 넣어 두느냐, 그건 아니고 아까 **키 프레임을 고른다든지** 어떻게 중요한 걸 뽑아 오는 방식들이 있습니다. **중요한 걸 잘 가져다가 메모리에 저장해 놓고 그걸 다시 쿼리해서 사용하는** 그런 접근 방식이에요. 그다음에 그걸 할 때 이 비디오를 한 통으로 다 집어넣는 게 아니고 **인코더는 고정된** 채로 **슬라이딩 윈도우처럼 스트리밍 방식으로** 시간순으로 계속 집어넣으면서 그중에 중요한 걸 저장해 놓고, 이런 식으로 하면 좀 더 잘한다라는 얘기도 있고요."
- **해법 2 (클립 검색)**: "그다음에 조금 더 **직접적인 방식, 명시적인 방식**은 **클립을 미리 나눠 놓는** 겁니다. 어떤 동영상이 긴 게 있으면 한 테이크로 쭉 찍힌 것도 아니고, 한 테이크로 찍었더라도 장면이 좀 다르죠. 제가 여기서 나가면서 동영상을 찍었다면 **강의실 안에서 한 클립, 숙소에서 한 클립** 이렇게 나눠 놓고, '방에 지금 학생이 몇 명이 있나요?' 하면 **그 질문에 맞는 클립을 쿼리해서** 투입해 그것만 피처로 써서 대답해 주는 이런 방식이 있습니다. 제가 방금 말씀드린 건 **RAG와 똑같은 방식**" [1:08:30-1:09:43] (강의, 오인식 정리. '베레점에서의 레그' 등 오인식은 RAG로 복원).
- **현재 상태**: "많은 논문들이 자기네가 잘해요라고 하지만 **아직 못하는 게 많아서**, 혹시 연구를 좀 더 하고 싶으시다면 이 방향으로 가는 것도 저는 추천드립니다. 특히 요즘도 계속 논문이 활발하게 나오고 있는데 **temporal**이 생긴 거예요."
- **미해결 문제 세 가지의 교수의 예** [1:09:43-1:11:15]:
  1. **Temporal reasoning (시간적 추론)**: 요리 영상을 하나 만들어 놓고 "계란을 깬 다음에 뭘 하나요?"라고 묻는다. 앞뒤 순서가 들어 있는 것을 맞추는 문제다.
  2. **Causality (인과)**: "이 사람이 왜 넘어져 있나요?"라고 물으면 **그 앞을 찾아가서** "누가 밀었어요"를 알아내야 한다.
  3. **Event counting (사건 세기)**: "사람이 몇 명 지나갔나요?", "샌드백을 몇 번 때렸나요?" "이런 건 **여전히 잘 못합니다**. 이런 걸 해 보는 것도 되게 좋은 주제일 것 같아요."

**두 해법의 구조 (일)**:

```
[해법 1: 기억 은행 + 스트리밍]                 [해법 2: 클립 검색 후 답변]
영상 → (슬라이딩 윈도우 인코더, 시간순 스트림)    영상 → 미리 클립으로 분할 (장면별)
        │ 중요한 것만                                   │ 각 클립을 요약/임베딩으로 색인
        ▼                                              ▼
   Memory bank (저장)                           질문이 오면 관련 클립만 검색(query)
        │ 질문이 오면 query                              ▼
        ▼                                          선택된 클립 토큰만 VLM에 투입
     VLM이 답변                                          ▼ 답변
```

**토이 (일, 검색 방식의 절감)**: 1시간 영상을 1분 클립 60개로 나누고 각 클립에서 8프레임을 576 토큰씩 쓴다고 하자. 전체를 넣으면 60 x 8 x 576 = 276,480 토큰이다. 질문 "10분 전후에 칠판에 뭐가 적혔나?"에 대해 관련 클립 3개만 검색해 쓰면 3 x 8 x 576 = **13,824 토큰**으로 줄어 20분의 1(약 5%)이다. 이 값은 필자의 가정(클립당 8프레임)에 따른 계산이다. 단점은 **검색이 틀리면 답도 틀린다**는 것이다. "앞 클립에 있던 원인"이 필요한 인과 질문에서 원인이 있는 클립이 검색에서 빠지면 답이 불가능하다.

**왜 열린 문제인가 (일)**: 세 문제는 모두 **여러 시점의 정보를 묶어** 답해야 한다. (1) 순서 추론은 프레임 사이의 선후를, (2) 인과는 멀리 떨어진 사건의 연결을, (3) 사건 세기는 "개수"라는 이산 정보를 요구한다. 이것은 2.4절에서 본 CLIP의 counting 한계, 즉 전역 요약 표현이 개수를 잃는 문제와 같은 뿌리다. 토큰 압축이 심할수록(프레임당 2 토큰) 사건 하나하나가 토큰에서 사라질 수 있어서 이 문제가 더 어려워진다(일).

**벤치마크 증거 (논문, Video-MME arXiv 2405.21075, Fu 외, 2024)**: Video-MME는 900개 영상(총 254시간)과 2,700개 QA 쌍으로, 영상을 short(2분 미만), medium(4-15분), long(30-60분)으로 나눈다. Gemini 1.5 Pro의 정확도(자막 없음)는 short 81.7, medium 74.3, **long 67.4**로 **길수록 떨어진다**. 자막을 더하면 long이 77.4로 약 10점 오른다(표 4, 표 5). 즉 긴 영상일수록 어렵고, 시각 정보만으로는 부족해서 자막이 크게 도움이 된다는 뜻이다. 교수의 "아직 못하는 게 많다"를 수치로 뒷받침한다.

#### 자기 점검 (5.5)

1. Q. 긴 영상 처리의 두 해법과 비유는? A. memory bank + 스트리밍 인코더(중요한 것만 저장, 필요할 때 query)와 클립 분할 후 관련 클립 검색(RAG와 같은 방식).
2. Q. 미해결 문제 세 가지와 교수의 예는? A. temporal reasoning(계란을 깬 다음에?), causality(왜 넘어져 있나? → 누가 밀었나), event counting(샌드백을 몇 번 때렸나?).
3. Q. 위 토이에서 클립 검색으로 토큰이 얼마나 줄었나? A. 276,480 → 13,824(약 20분의 1).
4. Q. Video-MME의 Gemini 1.5 Pro 정확도가 영상 길이에 따라 어떻게 변하나(논문)? A. short 81.7 → medium 74.3 → long 67.4 (자막 없음).

---

## 6. 이해와 생성의 통합: Chameleon, Transfusion, Janus, BAGEL (슬라이드 p32-p35)

![p32 구분 슬라이드: Unified Understanding & Generation](figures/10_p32.png)

p32는 섹션 제목만 있는 구분 슬라이드다(슬라이드: "Unified Understanding & Generation"). 지금까지의 VLM은 이미지를 **읽기만** 했다. 이 절은 같은 모델이 이미지를 **그리기도** 하는 방향이다.

**강의에서 교수가 한 말: 동기** (강의) [1:11:23-1:12:54]: "VLM들을 다뤘는데 VLM은 주로 LLM이랑 비슷하게 무언가 **정보를 뽑아 주는 역할**, 또는 **이해하는 역할**을 하는 모델들입니다. 이미지와 instruction을 주면 그걸 잘 이해해서 그에 맞는 답을 딱 내는 이 계열인데, **generation 쪽에서도 이걸 어떻게 쓸 수 있나**. VLM이면 비전-랭귀지 모델인 건 알겠는데, 비전은 **입력으로만 사용되고 출력으로는 사용이 안 되는데, 출력으로도 사용해 볼까** 이런 방향으로 생각을 하다 보니 이제 **generation을 향한 방향**으로 가게 되고, 이게 좀 더 가면 **Cosmos까지 가는** 건데, 그 **초기 버전들만** 보여드리도록 하겠습니다" (강의, 오인식 정리). 이어서 이 절의 예시로 "이걸로 뭘 구울 수 있나?" 하고 바나나와 빵 재료 이미지를 넣으면 "이미지 토큰이 나와서 그 이미지 토큰을 디코드하면 **바나나 브레드**가 되는" 방식을 소개했다 [1:12:54].

이 절의 네 모델은 모두 같은 질문에 답한다. **"글 토큰과 이미지 토큰을 한 모델에서 어떻게 다룰 것인가?"** 대답의 축은 네 가지다(일).

1. 이미지를 **이산(VQ) 토큰**으로 다루는가, **연속(latent)** 값으로 다루는가.
2. 이미지 위치의 **학습 손실**은 무엇인가(next-token 예측, diffusion/flow).
3. **파라미터를 공유**하는가(한 transformer, 또는 전문가로 분리).
4. **attention 마스크**는 어떻게 두는가(causal, 이미지 내부는 양방향).

### 6.1 Chameleon: early fusion (p33)

![p33 Chameleon: early fusion. 왼쪽 글: Image → VQ tokens / One autoregressive transformer over mixed text and image tokens / Cost: VQ loses detail / Training instability at scale. 오른쪽 그림: (a) Mixed-Modal Pre-Training: 텍스트 프롬프트 "What can I bake with this?"(초록)와 이미지 프롬프트(바나나, 빵 재료 사진) → Image Tokenizer → 파란 이미지 토큰(Start Image ... End Image) → Mixed-Modal Auto-Regressive LM, (b) Mixed-Modal Generation: LM이 텍스트 토큰(초록)과 이미지 토큰(파랑)을 출력 → 텍스트 출력 "Here is a recipe for banana bread." + Image De-Tokenizer → 이미지 출력(바나나 브레드)](figures/10_p33.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Chameleon: early fusion". 네 줄이다.

1. **Image → VQ tokens**
2. **One autoregressive transformer over mixed text and image tokens**
3. **Cost: VQ loses detail**
4. **Training instability at scale**

**입력과 출력 (논문, arXiv 2405.09818, Chameleon Team, Meta, 2024)**: 입력은 글과 이미지가 **임의 순서로 섞인 열**이고 출력도 글과 이미지가 임의 순서로 섞인 열이다. 논문 abstract는 이것을 "임의 순서의 이미지와 글을 이해하고 생성할 수 있는 early-fusion token 기반 mixed-modal 모델군"이라고 쓴다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지):

1. **텍스트 프롬프트 (왼쪽 아래 초록 칸 3개와 말풍선 "What can I bake with this?")**: 글이 일반 토큰으로 바뀐다. 굵은 화살표가 위의 초록 토큰들로 이어진다.
2. **이미지 프롬프트 (오른쪽 아래 파란 칸, 바나나와 빵 재료 사진)**: 이미지를 **Image Tokenizer**(회색 상자)에 넣어 **이산 토큰**(파란 칸들)으로 바꾼다. 앞뒤에 `Start Image`, `End Image` 특수 토큰이 붙는다.
3. **Mixed-Modal Auto-Regressive LM (큰 회색 상자)**: **하나의** 자기회귀 transformer가 글 토큰(초록)과 이미지 토큰(파랑)이 섞인 한 줄을 처리한다. 슬라이드 문구와 같다. "One autoregressive transformer over mixed text and image tokens."
4. **(a) Mixed-Modal Pre-Training (왼쪽 그림)**: 입력의 각 위치에서 **다음 토큰**을 맞히도록 학습한다(위쪽 출력 칸들, 글 칸은 초록, 이미지 칸은 파랑).
5. **(b) Mixed-Modal Generation (오른쪽 그림)**: 모델이 글 토큰과 이미지 토큰을 **순서대로** 생성한다. 글 토큰은 텍스트 출력("Here is a recipe for banana bread.")이 되고, 이미지 토큰은 **Image De-Tokenizer**(회색 상자)를 거쳐 이미지(바나나 브레드)로 복원된다. 그림 아래 입력 줄에 `End Image`, `Start Image`가 있는 것은 이미지 토큰 구간의 경계다.

그림에 텐서 모양은 표시되어 있지 않다(슬라이드에 표시 없음).

**데이터 흐름, 번호순** (슬라이드 이미지 + 논문):

1. 글은 BPE 토크나이저로, 이미지는 **VQ 이미지 토크나이저**로 각각 이산 id의 열로 바꾼다.
2. 이미지 id 열을 `Start Image`와 `End Image`로 감싸 글 id 열 사이에 끼워 **한 줄**로 이어 붙인다.
3. 하나의 transformer가 다음 토큰의 확률분포를 낸다. 어휘 하나가 글 조각일 수도, 이미지 코드북 번호일 수도 있다.
4. 학습은 **모든 위치의 next-token 예측**이다.
5. 추론은 토큰을 하나씩 샘플링한다. 이미지 구간의 토큰들이 모이면 **De-Tokenizer**가 이미지로 복원한다.

**논문에서 확인한 수치와 설계 (논문)**:

| 항목 | 내용 | 위치 |
|---|---|---|
| 이미지 토크나이저 | Gafni 외(2022)에 기반한 새 토크나이저. **512 x 512 이미지를 1,024개의 이산 토큰**으로, **코드북 크기 8,192** | 2.1절 |
| 텍스트 토크나이저 | BPE, 어휘 **65,536**(이미지 코드북 8,192개 **포함**), sentencepiece | 2.1절 |
| 구조 | LLaMa-2 계열: RMSNorm, SwiGLU, RoPE | 2.3절 |
| 크기, 데이터 | **7B와 34B**, 컨텍스트 4k, 표 1 기준 4.4T 토큰, 2.1 epoch, 본문의 "본 토큰 수" 합계 9.2조 개 | 표 1, 본문 |
| 1단계 데이터 | 텍스트 전용 2.9조 토큰 + 이미지-글 쌍 14억 개(**1.5조 토큰**) + interleaved 4,000억 토큰 | 2.2.1절 |
| 한계 | "글이 많은 이미지를 복원하는 데 토크나이저의 약점이 있어 heavy OCR 과제에서 모델 능력의 **상한**을 제한한다" | 2.1절 |

**토이 (일, 이산 토큰의 정보량)**: 코드북 8,192개이면 토큰 하나는 log2(8192) = **13비트**다. 512 x 512 RGB 이미지는 원래 512 x 512 x 3 x 8 = 6,291,456비트인데 VQ 토큰은 1,024 x 13 = 13,312비트로 **약 473배 압축**된다. 이 압축이 글 토큰과 같은 방식으로 다루게 해 주는 대가가 **디테일 손실**이다(슬라이드: "VQ loses detail"). 또한 이미지 하나가 1,024 토큰이므로 컨텍스트 4k 안에 이미지가 **4장**이면 가득 찬다(일 계산).

**왜 "early fusion"인가 (강의 + 논문)**: 교수는 이렇게 정의했다. "이미지의 텍스트 부분과 이미지 부분을 **섞는 시점**에 따라, 얘는 초반에 **LLM에 들어가기 전부터** 섞잖아요. 그래서 이걸 **early fusion**이라고 합니다" [1:14:16] (강의, 오인식 정리). 논문은 "모든 모달리티가 **처음부터 공유 표현 공간**에 투영되며 **별도의 이미지/텍스트 인코더가 필요 없다**"고 설명하면서, 동시에 "**최적화 안정성과 스케일링**에서 상당한 기술적 어려움이 있다"고 인정한다. 3절의 connector 방식(별도 비전 인코더가 만든 feature를 중간에 이어 붙임)과 대비되는 설계다(대비 서술은 일).

**VQ가 무엇인가 (강의)**: 교수는 이미지 토큰화를 이렇게 소개했다. "이미지를 입력할 때는 **vector quantization 계열의 토크나이저**를 사용하고, 이런 vector quantization 같은 흔히 쓰이는 그룹들을 더 설명해 드리면 좋을 텐데 이거 설명하려면 아마 **2교시 정도 써야 될 겁니다**. 그래서 각자 찾아보시면 되게 좋은 공부가 될 거예요. 그러면 이미지에 이 패치화된 애들 토큰도 **랭귀지 모델의 입력처럼 쓰기 좋은 형태**가 됩니다. 그러면 이 **autoregressive language model**을 가져다 놓고 이제 이 전체에 대해서 학습을 하는 거예요" [1:12:54-1:14:16] (강의, 오인식 정리).

**학습과 생성 (강의)**: "왼쪽은 프리트레이닝이고 오른쪽은 제너레이션인데, 프리트레이닝은 그냥 **다음 단어 맞추기**, 평소에 하던 거랑 똑같습니다. 이걸 집어넣으면 두 번째 걸 출력해야 되고, 세 번째 걸 출력해야 되고, 그다음 start image 출력해야 되고 이런 식으로. 그다음에 오른쪽에 **instruction fine-tuning**을 하듯이 이런 입력을 넣으면 이런 게 나와야 된다 하는 걸 해서" [1:14:16-1:15:39] (강의, 오인식 정리).

**두 가지 비용 (슬라이드 + 강의 + 논문)**:

1. **VQ loses detail**: "VQ를 쓰기 때문에 이미지에서 **무언가 손실이 있을 수밖에 없다**는 한계" [1:14:16] (강의). 논문이 직접 적은 약점은 글자가 많은 이미지(OCR, 인포그래픽)의 복원이다. 논문 4절은 OCR/인포그래픽 과제를 사람 평가에서 **제외**했다고도 적는다.
2. **Training instability at scale**: 교수는 이렇게 말했다. "이런 접근이 어느 정도 되긴 했는데 요즘은 다 **큰 모델이 짱이다**라는 게 대세잖아요. 근데 모델 키우고 데이터 키우고 하면 잘 되면 좋겠는데 **학습이 잘 안 됩니다**. 아마도 **autoregressive 계열이라서** 그런 것 같기도 하고 잘 모르겠어요. 아무튼 그래서 그 학습을 잘하기 위해서 이 논문 열어보시면 **레시피 디테일이 여러 개** 있습니다. 학습 스케줄, 러닝 레이트 스케줄링을 어떻게 해야 되고 등등" [1:14:16-1:15:39] (강의, 오인식 정리. "AR 계열이라서"는 교수의 추측이다).

**왜 불안정한가와 해법 (논문 2.3절)**: 논문은 불안정의 원인을 이렇게 진단한다. softmax는 **이동 불변성(translation invariance)**이 있다. 한 층의 모든 로짓에 같은 상수를 더해도 softmax 출력이 같다. 그런데 모든 가중치를 **모달리티가 공유**하므로, 엔트로피가 크게 다른 두 모달리티(글과 이미지)가 서로 "경쟁"하며 norm을 조금씩 키운다. 이것이 **logit drift**다. 처방은 다음과 같다.

| 처방 | 내용 | 효과 |
|---|---|---|
| **QK-Norm** | attention의 query와 key 벡터에 layer norm | 7B가 QK-Norm 없이는 약 20% epoch 지점에서 **발산** |
| **dropout** | attention과 FFN 뒤에 추가(7B는 0.1) | 7B는 QK-Norm에 더해 필요 |
| **norm 재배치** (34B) | h = x + attn_norm(attn(x)), 출력 = h + ffn_norm(ffn(h)) 식으로 Swin 방식의 norm 배치 | FFN 블록의 norm 성장을 억제 |
| **z-loss** | 손실에 10^-5 x log^2 Z 를 더함(Z는 softmax 분모) | 로짓 크기를 억제 |

본문은 "7B에는 dropout과 z-loss가 둘 다 중요했고 34B는 z-loss만 필요했다"고 쓰지만 34B에는 위의 norm 재배치도 필요했다(논문 2.3절 안의 서술이 서로 어긋나 보인다).

**토이 (일, softmax 이동 불변성)**: softmax([2, 1, 0]) = [0.665, 0.245, 0.090]이다. 모든 로짓에 10을 더한 [12, 11, 10]의 softmax도 정확히 같다. 즉 정답에 영향이 없는 "공통 크기"가 학습 중 자유롭게 자라도 손실이 알지 못한다. 글 모달리티와 이미지 모달리티가 같은 가중치를 공유하면서 이 자유도를 서로 다른 방향으로 키우면 norm이 폭주한다. QK-Norm은 q와 k를 정규화해 attention 점수의 크기를 제한하고, z-loss는 log Z(softmax 분모의 로그)를 0 근처로 잡아 이 공통 크기를 눌러 준다(해석은 일).

#### 자기 점검 (6.1)

1. Q. Chameleon의 early fusion이란? A. 글과 이미지를 LLM에 넣기 전부터 토큰으로 섞어 하나의 AR transformer로 처리(별도 이미지 인코더 없음).
2. Q. Chameleon의 이미지 토크나이저 수치는? A. 512 x 512 이미지를 1,024개 이산 토큰으로, 코드북 8,192(논문).
3. Q. Chameleon의 두 비용은? A. VQ의 디테일 손실, 대규모 학습 불안정.
4. Q. 불안정을 줄이는 처방 두 가지는? A. QK-Norm, z-loss(그리고 dropout, 34B의 norm 재배치).

### 6.2 Transfusion: 한 transformer, 두 가지 손실 (p34)

![p34 Transfusion. 위 글: One transformer, two losses / Text: next-token prediction / Image: diffusion on continuous latents / Causal attention for text / Bidirectional attention within an image / cf. Flow Matching (Week 2). 아래 그림: 입력 줄 "A cute cat . <BOI> (노이즈 낀 고양이 패치 4개) <EOI> What color is its nose" → Transformer(회색 상자) → 출력 줄 "cute cat . <BOI> (점선 빈 칸) (복원된 패치 4개(빨간 박스)) What color is its nose ?"](figures/10_p34.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Transfusion". 위에 네 줄이 있다.

1. **One transformer, two losses**
2. **Text: next-token prediction**
3. **Image: diffusion on continuous latents**
4. **Causal attention for text** / **Bidirectional attention within an image**
5. **cf. Flow Matching (Week 2)**

**동기 (논문, arXiv 2408.11039, Zhou 외, 2024)**: Chameleon이 이미지를 **이산 토큰**으로 만들어 디테일을 잃는 문제를 피하려면, 이미지를 **연속값**으로 두고 이미지에서 잘 작동하는 **diffusion**으로 생성하면 된다. 단, 글과 이미지를 **같은 transformer 한 개**로 학습하기 위해 위치별로 다른 손실을 쓴다. 제목은 "Predict the Next Token and Diffuse Images with One Multi-Modal Model"이다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지):

1. **하단 입력 줄**: `A` `cute` `cat` `.` `<BOI>` **[이미지 패치 4개]** `<EOI>` `What` `color` `is` `its` `nose`. 글 토큰(파란 테두리)과 이미지 구간이 한 줄로 이어진다. `<BOI>`는 begin of image, `<EOI>`는 end of image다. 가운데 네 칸의 고양이 사진은 **노이즈가 섞인 연속 패치**(입력은 흐릿하게 그려져 있다)다.
2. **Transformer (가운데 회색 상자)**: **하나의 모델**이 입력 줄 전체를 처리한다.
3. **상단 출력 줄**: 글 위치에서는 **다음 글 토큰**(`cute` `cat` `.` `<BOI>` ... `What` `color` ... `?`)이 나온다. 이미지 위치(**빨간 테두리 상자**)에서는 **깨끗해진(denoise된) 패치**가 나온다. 입력과 출력이 한 칸씩 어긋나는 것은 next-token 예측이기 때문이다. `<BOI>` 칸 위의 **점선 빈 칸**은 이미지 구간으로 들어가는 위치에서 글 토큰 예측을 하지 않음을 뜻하는 것으로 읽힌다(슬라이드 이미지 읽기, 해석은 추정). `<EOI>` 위치에서는 다시 글 `What`을 예측한다.

**데이터 표현 (논문 3절)**: 이미지는 두 단계를 거쳐 transformer가 읽는 벡터가 된다.

1. 사전학습된 **VAE**로 이미지를 **연속 latent**로 바꾼다.
2. latent를 **패치**로 나누고, 패치 하나를 **선형 층 하나** 또는 **U-Net의 down 블록**으로 transformer 입력 벡터로 만든다(출력 쪽에서는 반대 방향의 선형 층 또는 U-Net up 블록). 패치는 "왼쪽에서 오른쪽, 위에서 아래" 순서로 늘어놓는다.
3. **노이즈 수준(시간 t)의 임베딩을 모든 패치 벡터에 더한다**(선형 층 앞에서).
4. 이미지 앞뒤를 **BOI와 EOI** 특수 토큰으로 감싼다.

**두 손실 (논문 3절 식 4와 2.2절)**:

$$\mathcal L_{\text{Transfusion}}=\mathcal L_{\text{LM}}+\lambda\,\mathcal L_{\text{DDPM}}$$

- L_LM: **글 위치**의 next-token 예측(cross-entropy).
- L_DDPM: **이미지 패치 위치**의 diffusion 손실. 노이즈 epsilon을 모델이 맞히는 **MSE** ||epsilon - epsilon_theta(x_t, t, c)||^2.
- **lambda = 5** (논문 4.1절: "예비 실험에 따라").

**토이 (일, 손실 합)**: 한 배치에서 글 손실이 2.0, 이미지 DDPM 손실이 0.1이라면 전체 손실은 2.0 + 5 x 0.1 = **2.5**다. lambda가 이미지 쪽 손실의 척도를 글 손실과 맞춰 준다. 교수는 "이 부분은 diffusion이 아니라 **flow matching loss**를 써도 된다"고 덧붙였다 [1:17:02] (강의). 슬라이드의 "cf. Flow Matching" 표기가 그것이다. 0.6.7절의 flow matching 손실(velocity 회귀)로 L_DDPM 자리를 대체해도 구조는 같다.

**attention 마스크 (슬라이드 + 논문 3절)**: **글**은 causal, **이미지 내부**는 양방향이다. 논문은 "**모든 요소에 causal attention을 적용하고, 각 이미지 안의 요소들끼리는 양방향 attention을 적용**한다. 이렇게 하면 모든 이미지 패치가 **같은 이미지의 모든 패치**를 볼 수 있고, 시퀀스에서 **앞서 나온** 글이나 다른 이미지의 패치만 볼 수 있다"고 설명한다.

교수는 이렇게 설명했다. "아키텍처가 transformer인데, transformer면 이제 attention을 어떻게 설계할 것인가가 중요한데, 언어 모델은 보통 **causal attention**을 쓰죠. 뒤에 토큰에서 앞에 토큰을 보지 못하도록... (정확히는 앞 토큰이 뒤 토큰을 attend하지 못하도록) 하는 건데, **이미지 부분에 한해서는 bi-directional attention**, 앞뒤로 다 보는 attention을 허용합니다. 여기 **고양이 귀** 같은 게 있는데 이게 고양이 귀인 걸 아시는 이유가 뭘까요? **여기 다른 곳에 고양이의 다른 부분 같은 게 있기 때문에** 이게 고양이의 왼쪽 귀구나 쉽게 알아볼 수 있죠. 이렇게 여러 곳을 서로 다 볼 수 있는 **bi-directional attention**을 사용했습니다" [1:15:39-1:17:02] (강의, 오인식 정리).

**마스크 토이 (일)**: 시퀀스가 [A, cute, cat, P1, P2, What]이라고 하자(P1, P2는 같은 이미지의 패치 2개). 1은 "행이 열을 볼 수 있다"이다.

```
          A  cute cat  P1  P2 What
  A       1   0   0   0   0   0
  cute    1   1   0   0   0   0
  cat     1   1   1   0   0   0
  P1      1   1   1   1   1   0      ← P1은 P2도 본다 (같은 이미지 내부는 양방향)
  P2      1   1   1   1   1   0
  What    1   1   1   1   1   1      ← 과거는 모두 본다
 허용 칸 22개 (순수 causal이면 21개)
```

글 토큰 `cute`는 `A`까지만 본다. 패치 P1과 P2는 서로를 모두 보고(양방향) 앞의 글 `A cute cat`도 본다. 그래서 **글 조건이 이미지 생성에 반영**된다. `What`은 앞의 글과 두 패치를 모두 본다.

**추론: 두 모드 (논문 3절)**: 디코딩이 **LM 모드**와 **diffusion 모드** 사이를 오간다. LM 모드에서는 글 토큰을 하나씩 샘플링한다. **BOI 토큰이 샘플링되면 diffusion 모드로 전환**하여 시퀀스에 **순수 노이즈 x_T인 n개의 패치**를 붙이고 T번 denoise한다(논문 설정: 학습은 1,000 timestep, 생성은 **250 step**, 통제 비교에서 CFG 계수 5). 노이즈 제거가 끝나면 **EOI**를 붙이고 다시 LM 모드로 돌아간다. 학습 때는 뒤따르는 토큰들이 **노이즈가 섞인 이미지**에 조건화되도록 한다(논문 3절).

**효율성 주장 (논문)**: 서론은 "텍스트-이미지 생성에서 Transfusion은 **Chameleon의 3분의 1 미만의 계산량**으로 FID와 CLIP 점수 모두에서 앞선다. FLOPs를 통제하면 FID가 대략 **2배 낮다**"고 쓴다. 이미지→글에서는 Chameleon의 **21.8%** 계산량으로 같은 성능, 텍스트 perplexity는 Chameleon의 **50-60%** 계산량으로 같은 수준이다. 4.2절은 FID parity에 **34배 적은 계산**이 든다고 쓴다. 가장 큰 7B 모델 통제 비교(표 3, 둘 다 0.5T 토큰):

| 지표 | Transfusion | Chameleon |
|---|---|---|
| C4 perplexity (낮을수록 좋음) | 7.72 | 8.41 |
| Wikipedia perplexity | 4.28 | 4.69 |
| Llama-eval 정확도 | 61.5 | 59.1 |
| MS-COCO CIDEr (이미지→글) | 27.2 | 18.0 |
| FID (낮을수록 좋음) | 16.8 | 29.6 |
| CLIP 점수 | 25.5 | 24.3 |

(이 비교는 linear 패치 인코더, 2 x 2 패치, 양방향 attention 설정이다.) 가장 큰 실행은 **7B transformer + U-Net down/up 층 0.27B**를 **2T 토큰**(텍스트 1T + 이미지 패치 1T)으로 학습한 것이고, GenEval **0.63**, COCO FID **6.78**이다(표 9: SDXL 0.55, DALL-E 2 0.52, DeepFloyd 0.61, SD3 0.68, Chameleon 0.39). U-Net 패치 인코더는 더 큰 패치를 허용해 서빙 비용을 최대 64배까지 줄일 수 있다고 한다.

**Chameleon과의 대조 (일)**:

| 항목 | Chameleon | Transfusion |
|---|---|---|
| 이미지 표현 | 이산 VQ 토큰(1,024개, 코드북 8,192) | 연속 latent 패치 (VAE) |
| 이미지 손실 | next-token (cross-entropy) | diffusion MSE (flow matching 가능) |
| 생성 방식 | 토큰을 하나씩 순차 생성 | BOI에서 diffusion 모드로 전환해 이미지 전체를 노이즈에서 복원 |
| 이미지 내부 attention | causal | 양방향 |
| 디테일 | VQ 때문에 손실 | 연속값이라 손실 적음 |

교수도 이 질문을 던졌다. "혹시 관심이 있으셔서 보신 분들은 **LLM을 diffusion으로 학습**하기 이런 걸 보셨으면, diffusion으로 통으로 써도 될 텐데 하는 생각도 하실 수 있을 텐데, **여기서는 그러지 않고 둘을 위해서 각각 다른 로스를 사용했다**는 게 이 논문의 특징입니다" [1:17:33-1:17:58] (강의, 오인식 정리).

#### 자기 점검 (6.2)

1. Q. Transfusion의 "한 transformer, 두 손실"은? A. 글 위치 = next-token 예측(L_LM), 이미지 패치 위치 = diffusion MSE(L_DDPM). L = L_LM + lambda L_DDPM, lambda = 5(논문).
2. Q. Transfusion의 attention 규칙은? A. 전체는 causal이고 이미지 내부는 양방향.
3. Q. 위 마스크 토이에서 허용 칸이 22인 이유는? A. causal 21칸에 P1-P2 양방향 한 칸(P1이 P2를 보는 칸)이 추가되어서.
4. Q. 추론에서 이미지를 생성하는 방법은? A. BOI 샘플링 시 diffusion 모드로 전환, 노이즈 패치를 붙이고 T step denoise, 끝나면 EOI와 함께 LM 모드로 복귀.

### 6.3 Janus: 눈은 둘로, 뇌는 하나로 (p35 왼쪽)

![p35 Janus and BAGEL. 왼쪽 Janus: 위 Understanding(Text De-Tokenizer → Language Response X_a)과 Image Generation(Image Decoder → Generated Image X_v), 가운데 Auto-Regressive Transformer, 아래 Und. Encoder(Image X_v), Text Tokenizer(Language Instruct X_q), Gen. Encoder(Image X_v). 오른쪽 BAGEL: 위 Language Response와 Image/Multi-Image/Video Clip, 가운데 Und. Expert(초록, Next Token Prediction FFN, QKV)와 Gen. Expert(보라, Velocity Prediction FFN, QKV)를 가로지르는 Multi-modal Self Attention, 아래 Text Tokenizer, Und Encoder, Gen Encoder](figures/10_p35.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Janus and BAGEL". 왼쪽 열 Janus 세 줄이다.

1. **Understanding encoder (SigLIP) ≠ generation tokenizer (VQ)**
2. **Decoupled encoders, one shared transformer**

**동기 (논문, arXiv 2410.13848, Wu 외, DeepSeek-AI, 2024)**: 논문 abstract는 "이전 연구는 이해와 생성에 **하나의 시각 인코더**(Chameleon 등)를 쓰는데, 두 과제가 요구하는 **정보의 입도가 달라서** 특히 이해 쪽 성능이 떨어질 수 있다. 우리는 시각 인코딩을 **별도 경로로 분리**하되 하나의 통합 transformer를 쓴다"고 말한다. 서론의 설명이 핵심이다. 이해는 주로 **고차원 의미 표현**에 집중하고, 생성은 **국소 디테일과 전역 일관성**을 만들어야 하므로 "세밀한 공간 구조와 질감 표현이 가능한 **저차원 인코딩**"이 필요하다. 두 과제의 표현을 같은 공간에 두면 **충돌과 trade-off**가 생긴다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지, 왼쪽 그림): 아래에서 위로 읽는다.

1. **Und. Encoder (파랑, 왼쪽 아래)**: 이해용 이미지 입력 X_v를 처리하는 인코더. 슬라이드 글: **SigLIP**.
2. **Text Tokenizer (가운데 아래)**: 글 지시 X_q를 토큰으로 만든다. 그림의 이해 쪽(왼쪽 노란 배경 아님)과 생성 쪽(노란 배경) 양쪽에 있다.
3. **Gen. Encoder (노랑, 오른쪽 아래)**: 생성용 이미지를 이산 토큰으로 바꾼다. 슬라이드 글: **VQ tokenizer**.
4. **Auto-Regressive Transformer (가운데 회색 큰 상자)**: 두 경로가 **하나를 공유**한다. 그림에서 두 영역(이해, 생성)의 입력이 모두 이 상자로 올라간다.
5. **출력 (위)**: 이해 영역은 **Text De-Tokenizer → Language Response X_a**, 생성 영역은 **Image Decoder → Generated Image X_v**다.
6. 그림의 점선 말줄임표("......")는 토큰이 더 있음을 뜻한다.

**데이터 흐름 (논문 2.1절)**:

1. **이해 과제**: 이미지 → **SigLIP 인코더**(패치 feature) → **understanding adaptor**(2층 MLP) → 글 토큰과 이어 붙여 LLM → **LLM 내장 예측 head**로 글을 출력.
2. **생성 과제**: 글 지시 → LLM. 이미지는 **VQ 토크나이저**로 이산 id → **generation adaptor**(2층 MLP) → LLM → **무작위 초기화된 별도의 이미지 예측 head**로 이미지 토큰(코드북 번호)을 예측 → VQ 디코더가 이미지로 복원.
3. 전체가 **자기회귀**이고 "특별히 설계한 attention mask가 필요 없다".

**구현 세부 (논문 3.1절)**:

| 항목 | 내용 |
|---|---|
| LLM | DeepSeek-LLM **1.3B**, 최대 시퀀스 4,096 |
| 이해 인코더 | **SigLIP-Large-Patch16-384** (384px 입력, 패치 16 → 24 x 24 = 576 토큰, 일 계산) |
| 생성 인코더 | 코드북 크기 **16,384**, 이미지를 **16배 다운샘플**(LlamaGen의 VQ 토크나이저, 384px 입력이면 24 x 24 = 576 토큰, 일 계산) |
| adaptor | 이해와 생성 모두 **2층 MLP** |

**3단계 학습 (논문 2.2절)**:

| 단계 | 학습 | 비고 |
|---|---|---|
| I: adaptor와 image head 학습 | 두 adaptor와 이미지 head만(인코더와 LLM은 frozen) | ShareGPT4V 캡션 125만 + ImageNet-1k 약 120만 |
| II: 통합 사전학습 | LLM을 풀어 텍스트, 이해, 생성 데이터를 함께 | ImageNet-1k로 먼저, 이후 일반 T2I 데이터 |
| III: SFT | 생성 인코더를 제외한 **모든 파라미터** 미세조정 | |

**결과 (논문)**: Show-o 대비 MME **949 → 1338(+41%)**, GQA **48.7 → 59.1(+30%)**. 일부 벤치마크(POPE, MMBench, SEED Bench, MM-Vet)에서 LLaVA-v1.5 7B를 앞선다. 생성(GenEval)은 **61%**로 Show-o 53%, SDXL 55%, DALL-E 2 52%보다 높고, FID는 COCO-30K 8.53, MJHQ-30K 10.10이다. 생성 해상도는 384 x 384다. (표 2의 Janus 1.3B 행(POPE 87.0, MME 1338.0, MMBench 69.4, SEED 63.7, VQAv2 77.3, GQA 59.1, MMMU 30.5, MM-Vet 34.3)은 열 순서를 표에서 추정해 읽은 것이므로 슬라이드나 시험에 인용하기 전에 원문 표를 확인하라.)

**강의에서 교수가 한 말** (강의) [1:17:58-1:19:21]: "이제 **Janus와 BAGEL**이라는 마지막 두 개의 모델인데, 이 인코더 부분에 **SigLIP**을 사용하고 있어요. 그러니까 이 Janus의 특징은 **이미지 인코더 부분이 되게 양쪽이 다르게 생겼습니다**. understanding 부분, 왼쪽 아래에 있는 이 부분에는 **SigLIP 이미지 인코더**를 사용하고, 오른쪽 생성하는 쪽, 이미지 디코더에 들어갈 토큰을 만드는 쪽에는 **vector quantization 토크나이저**를 썼습니다. (뒤의 한 문장은 '비주얼 토큰의 VQ 계열이 어떤 시점 이후 계속 잘 된다고 사람들이 좋아한다'는 뜻으로 읽히나 전사가 심하게 깨져 있어 확인 불가.) 그래서 **인코더가 둘이 다릅니다. 그런데 transformer는 한 통으로** 사용했습니다" (강의, 오인식 정리).

**왜 분리하나, 두 숫자로 보는 감각 (일)**: SigLIP-L의 패치 feature는 **1,024차원 연속 벡터**이고(0.6.1절과 3.2절의 ViT-L 폭), fp16이면 토큰 하나가 16,384비트다. VQ 코드는 토큰 하나가 **log2(16384) = 14비트**다. 정보량이 약 1,170배 차이가 난다(16,384 / 14). 이해 과제는 이미지의 의미(무엇이 어디에 있나)를 읽는 풍부한 연속 feature가 유리하고, 생성 과제는 이미지를 **이산 코드의 열로 정확히 예측**해야 하므로 코드북 번호가 편하다. 한 인코더로 둘을 만족시키려 하면 둘 다 타협해야 한다는 것이 Janus의 논지다(해석은 일).

#### 자기 점검 (6.3)

1. Q. Janus에서 분리된 것과 공유된 것은? A. 분리: 이해 인코더(SigLIP)와 생성 토크나이저(VQ). 공유: 자기회귀 transformer 한 개.
2. Q. Janus가 인코더를 분리한 이유(논문)는? A. 이해는 고차원 의미 표현, 생성은 국소 디테일과 전역 일관성을 위한 저차원 인코딩이 필요해 한 공간에 두면 충돌한다.
3. Q. Janus의 이미지 예측 head는? A. 생성 쪽만 무작위 초기화된 별도 head(글은 LLM 내장 head).

### 6.4 BAGEL: 전문가를 둘로 나눈 Mixture-of-Transformers (p35 오른쪽)

(그림은 6.3절의 p35와 같은 슬라이드다. 오른쪽 절반을 이 절에서 읽는다.)

**슬라이드가 말하는 것** (슬라이드): 오른쪽 열 BAGEL의 세 줄이다.

1. **Mixture-of-Transformers: understanding and generation experts**
2. **Interleaved web and video data**
3. **Emergent editing and world navigation**

**BAGEL이 무엇인가 (논문, arXiv 2505.14683, Deng 외, ByteDance Seed, 2025)**: 논문 제목은 "Emerging Properties in Unified Multimodal Pretraining"이다. 서론은 BAGEL(Scalable Generative Cognitive Model)을 "**활성 파라미터 7B(전체 14B)**의 오픈소스 멀티모달 파운데이션 모델로 대규모 interleaved 멀티모달 데이터로 학습했다"고 소개한다. abstract는 "수조 토큰으로 학습한 통합 **decoder-only** 모델"이라 한다.

**그림 읽기: 블록 하나씩** (슬라이드 이미지, 오른쪽 그림): 아래에서 위로 읽는다.

1. **입력 토크나이저 세 종류 (맨 아래)**: **Text Tokenizer**, **Und Encoder**(이해용 이미지 인코더), **Gen Encoder**(생성용 이미지/비디오 인코더).
2. **QKV (아래 두 칸)**: 왼쪽 초록 **Und. Expert**의 QKV 투영과 오른쪽 보라 **Gen. Expert**의 QKV 투영. 두 전문가가 **각자의 attention 투영 가중치**를 가진다.
3. **Multi-modal Self Attention (가운데 가로 띠)**: 두 전문가의 토큰이 **하나의 self-attention**에서 함께 계산된다. 가운데 띠가 초록에서 보라로 이어지는 그라데이션인 것이 "하나의 attention을 공유한다"는 표현이다. 슬라이드 문구: "Mixture-of-Transformers".
4. **FFN (위 두 칸)**: 초록 전문가의 FFN 위에 **Next Token Prediction**, 보라 전문가의 FFN 위에 **Velocity Prediction**이 적혀 있다. 이해 전문가는 글 토큰을 예측하고 생성 전문가는 **velocity(flow matching류의 목표)**를 예측한다.
5. **출력 (맨 위)**: 왼쪽 **Language Response**(글), 오른쪽 **Image/Multi-Image/Video Clip**(이미지, 여러 장, 영상 클립).

**MoT 구조 (논문 서론, 2절, 2.4절)**:

- "**Mixture-of-Transformer-Experts(MoT)**: 모달리티별 파라미터를 선택적으로 활성화하되, **공유된 self-attention** 연산으로 이해와 생성 사이의 **장거리 문맥 상호작용**이 가능하게 한다."
- 두 transformer 전문가(이해용, 생성용)가 **모든 층에서** 같은 토큰 시퀀스에 대해 **공유 self-attention**으로 작동한다.
- 변형(2.4절): **Qwen2.5 LLM의 학습 가능한 파라미터를 전부 복제**해서 **전체 크기의 생성 전문가**를 만들고, **hard routing**으로 VAE 토큰은 생성 전문가만 처리한다.
- 백본(2.2절): **Qwen2.5 LLM**(decoder-only, RMSNorm, SwiGLU, RoPE, GQA, QK-Norm).

(Chameleon처럼 모든 가중치를 **공유**하면 두 모달리티가 같은 파라미터에서 경쟁하는 문제가 있었다. MoT는 FFN과 QKV 같은 **파라미터는 나누고 attention 계산은 공유**한다. 이 대비는 필자의 해석(일)이다.)

**인코더와 손실 (논문 2.2절, 표 3)**:

| 항목 | 내용 |
|---|---|
| 이해용 인코더 | **SigLIP2-so400m/14**(384px 초기화, NaViT 방식으로 최대 입력 980 x 980까지) + **2층 MLP connector** |
| 생성용 인코더 | **FLUX의 사전학습 VAE**(8배 다운샘플, latent 채널 16, 2 x 2 patch embedding). **VAE는 frozen**. 시간 t 임베딩은 AdaLN 대신 VAE 토큰의 **초기 은닉 상태에 직접 더함** |
| 글 손실 | **Next-Token-Prediction** (cross-entropy) |
| 시각 생성 손실 | **Rectified Flow**의 **MSE** (논문 본문에는 "velocity"라는 단어가 쓰이지 않고 슬라이드 그림에 "Velocity Prediction"이 있다. rectified flow의 표준 목표다. 일) |
| 손실 가중치 | CE : MSE = **0.25 : 1** (사전학습, 이어서 학습, SFT 모두) |
| attention | 각 분할 안에서 **글은 causal, 시각 토큰은 양방향**. 이미지 하나당 세 토큰 집합(노이즈 낀 VAE, 깨끗한 VAE, ViT). 여러 이미지는 diffusion forcing |

**토큰 수 감각 (일)**: FLUX VAE의 8배 다운샘플과 2 x 2 patch embedding을 합치면 토큰 하나가 **16 x 16 픽셀**에 해당한다. 512 x 512 이미지는 32 x 32 = **1,024 토큰**(Chameleon과 같다), 이해용 SigLIP2 so400m/14에 384px를 넣으면 (384/14)가 정수가 아니므로 논문이 NaViT 방식의 임의 해상도 입력을 쓴다는 점이 의미가 있다.

**학습 단계 (논문 4절, 표 3)**:

| 단계 | 내용 | 규모 |
|---|---|---|
| Alignment | **MLP connector만** 학습 | 49억 토큰, 5천 step |
| Pre-training (PT) | 대부분의 파라미터 | **2.5T 토큰**, 20만 step |
| Continued Training (CT) | 더 높은 해상도, interleaved 데이터 비중 확대 | 약 **2.6T 토큰**, 10만 step |
| SFT | 지도 미세조정 | 727억 토큰, 1.5만 step |

(Alignment 단계가 "connector만 학습"이라는 점은 4절의 3단계 레시피(1단계 = connector 정렬)와 같다.)

**창발 능력과 데이터 (논문 서론 + 강의)**: 슬라이드의 "Interleaved web and video data → Emergent editing and world navigation"을 풀어 쓰면, 논문은 "BAGEL이 복잡한 멀티모달 추론에서 **창발(emerging) 능력**을 보인다. **free-form 이미지 조작, 미래 프레임 예측, 3D 조작, world navigation**과 같은 고급 추론이다"라고 쓴다. 또 창발의 순서에 패턴이 있다고 한다. (1) 기본 이해와 고품질 생성이 먼저 수렴하고, (2) 복잡한 편집과 free-form 시각 조작이 나타나며, (3) 마지막으로 **긴 문맥 추론**이 이해와 생성 모두에 도움이 되기 시작한다. world navigation 등은 "이전의 이미지 편집 모델의 범위를 넘는 **world-modeling** 과제"라고 부른다. 이 능력을 평가하려고 IntelligentBench도 제안한다.

**강의에서 교수가 한 말** (강의) [1:19:21-1:20:33]: "이 트랜스포머를 **Mixture of Transformers**로 썼는데, **understanding용 transformer와 generation용 transformer**를 밑에 그림을 보시면 왼쪽 오른쪽으로 이렇게 나눠놨습니다. 그래서 여기 **understanding expert, generation expert**, 이 둘을 나눠 놨는데, 그 둘이 서로 연결이 되긴 돼야 되잖아요. 그 부분을 **self-attention으로 통으로 엮은 레이어**가 이렇게 있습니다. 얘는 **interleaved 웹 데이터와 비디오 데이터**를 가지고 학습을 해 보면 이제 좋은 능력이 **에디팅 능력이랑 월드 내비게이션 능력**이 나타났다고 하는데, 이 **월드 내비게이션 얘기를 제가 자세히 읽어 보려고 했는데 시간이 부족**했어요. 그래서 월드 내비게이션이 뭐 얘기인지 한번 **각자 읽어 보시기 바랍니다**" (강의, 오인식 정리). 즉 교수는 world navigation을 강의에서 **정의하지 않았다**. 위의 논문 서술이 그 보충이다. 논문 후반부(7.5절)와 부록은 BAGEL이 "입력 이미지를 **탐색하고 회전**하는" 식의 세계 이해와 시뮬레이션 능력을 보인다고 서술한다(논문 요지).

**BAGEL과 Chameleon의 차이 한 줄 (일)**: Chameleon은 이해와 생성을 **같은 파라미터, 같은 이산 토큰**으로 풀고, BAGEL은 **다른 파라미터(전문가)와 다른 인코더(SigLIP2 vs VAE)와 다른 손실(CE vs rectified flow)**로 풀되 **attention은 공유**해서 두 능력이 서로 정보를 주고받게 한다.

#### 자기 점검 (6.4)

1. Q. BAGEL의 MoT란? A. 이해 전문가와 생성 전문가(각자의 QKV, FFN)를 두고 모든 층에서 하나의 multi-modal self-attention으로 엮는 구조.
2. Q. BAGEL의 두 손실은? A. 글은 next-token(CE), 시각 생성은 rectified flow MSE(슬라이드 그림: Velocity Prediction). 가중치 CE : MSE = 0.25 : 1(논문).
3. Q. 슬라이드의 "Emergent editing and world navigation"에 대해 교수는 무엇을 했나? A. world navigation이 무엇인지 읽어 보려 했으나 시간이 부족해 각자 읽으라고 했다.
4. Q. BAGEL의 이해용과 생성용 인코더는? A. SigLIP2-so400m/14(+2층 MLP)와 FLUX VAE(frozen).

### 6.5 네 모델 비교: 무엇을 통일하고 무엇을 분리했나

| 모델 | 이미지 표현 | 이미지 손실 | 파라미터 공유 | attention | 인코더 | 한계 |
|---|---|---|---|---|---|---|
| **Chameleon** (p33) | **이산 VQ 토큰** (512 px → 1,024개, 코드북 8,192) | next-token (CE, 모든 모달리티) | **전부 공유** (한 AR transformer) | AR causal | 하나(VQ 토크나이저) | VQ 디테일 손실(OCR 약함), 대규모 학습 불안정 |
| **Transfusion** (p34) | **연속 latent 패치** (VAE) | **diffusion MSE**(flow matching 가능) + 글은 next-token, L = L_LM + 5 L_DDPM | 한 transformer | 전체 causal + **이미지 내부 양방향** | VAE + 선형 층 또는 U-Net 블록 | (슬라이드에 없음. 논문: 생성은 diffusion 모드의 여러 step) |
| **Janus** (p35) | 이해: SigLIP **연속 feature**, 생성: VQ **이산 토큰** | 이해: next-token, 생성: 이미지 token next-token | **transformer 공유**, 인코더 둘 | AR (특수 mask 없음) | **SigLIP(이해) ≠ VQ(생성)** | 생성이 VQ에 묶여 해상도 384 px, 규모 1.3B |
| **BAGEL** (p35) | 이해: SigLIP2 feature, 생성: FLUX VAE latent | 글 CE + 생성 **rectified flow MSE** | **MoT**: 전문가 둘(파라미터 분리) + 공유 self-attention | 글 causal + 시각 양방향 | **SigLIP2(이해) + VAE(생성)** | (슬라이드에 없음. 창발 능력의 정의 모호) |

(표의 "한계" 칸은 논문이 그 이름으로 적은 것이 아니라 슬라이드, 강의, 논문 서술을 필자가 정리한 것이다. 일.)

**한 문장씩 (일)**: Chameleon = 전부 이산 토큰으로 통일. Transfusion = 한 모델에 두 손실(글 next-token + 이미지 diffusion). Janus = 눈을 둘로 나누고 뇌는 하나. BAGEL = 뇌를 두 전문가로 나누되 attention으로 연결.

**이 구조가 뒤에서 다시 나오는 이유 (강의)**: 교수는 마지막에 이렇게 연결했다. "행성(전사 오인식, '생성') 쪽으로 이런 **transformer 한 방에 여러 모달리티를 넣는 계열**들을 얘기했는데, 나중에 이제 **Cosmos 3**나 (전사 '무니 드림', 확인 불가) 이런 쪽으로 가면 **이 구조가 똑같이 나옵니다**. 근데 얘도 잘 기억을 해 두시기 바랍니다" [1:21:53] (강의, 오인식 정리). 1.3절의 "in-context(token concatenation)" 그림이 바로 이 방향이다. 글, 이미지, 비디오, 그리고 **액션**을 토큰으로 이어 붙이는 구조가 다음 주 VLA에서 완성된다.

---

## 7. 평가, 요약, 다음 주 (슬라이드 p36-p38)

### 7.1 평가: 벤치마크와 주의점 (p36)

![p36 Evaluation. 왼쪽 Benchmarks: MMMU: college-level multimodal reasoning / Video-MME: video understanding / POPE: object hallucination probing. 오른쪽 Caveats: Benchmark contamination / LLM-as-judge bias / Text-only shortcuts](figures/10_p36.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Evaluation". 두 열이다.

| Benchmarks | Caveats |
|---|---|
| MMMU: college-level multimodal reasoning | Benchmark contamination |
| Video-MME: video understanding | LLM-as-judge bias |
| POPE: object hallucination probing | Text-only shortcuts |

**그림 읽기** (슬라이드 이미지): 그림 없이 두 열의 글이다. 왼쪽이 "무엇을 재는가", 오른쪽이 "재는 방법을 의심할 점"이다.

**강의에서 교수가 한 말** (강의) [1:20:23-1:21:53]: 교수는 벤치마크를 자세히 설명하지 않았다. "나중에 VLM을 evaluation하는 용 **벤치마크 어디서 찾지** 하면 이제 **여기서부터 시작**하시면 됩니다. 여기서 제 것만 좀 강조를 할게요. 아까 제가 말씀드렸던 **'바다에 배가 무슨 색인가요?'** 이런 질문 같은 게 들어 있어서 hallucination을 하라고 **약간 낚시를 걸어 놓은 질문들**이 많이 있어요. 그래서 이걸 사용하시면 **hallucination이 얼마나 약한가**를 보실 수가 있어요" (강의, 오인식 정리). 교수가 강조한 것은 세 개 중 **POPE 계열의 환각 평가**다. 4.3절의 환각 설명과 이어진다.

#### 7.1.1 세 벤치마크 (논문으로 확인)

**MMMU (arXiv 2311.16502, Yue 외, 2023)**: "대학 시험, 퀴즈, 교재에서 모은 **11.5K개**의 멀티모달 문제로 **6개 핵심 분야**(Art & Design, Business, Science, Health & Medicine, Humanities & Social Science, Tech & Engineering), **30개 과목, 183개 세부 분야**, **30종의 서로 다른 이미지 유형**(차트, 회로도, 악보, 화학 구조 등)을 포괄한다"고 한다. GPT-4V의 정확도는 **55.7%**(테스트 전체, 난이도별 Easy 76.1 / Medium 55.6 / Hard 31.2), 논문 시점의 최고 오픈소스 모델은 약 34%(BLIP2-FLAN-T5-XXL, LLaVA-1.5)였다. abstract는 GPT-4V와 Gemini Ultra가 "56%와 59%"라고 쓴다. 즉 이 벤치마크는 **전문 지식과 추론**을 시험하는 어려운 벤치마크다(슬라이드: "college-level multimodal reasoning").

**Video-MME (arXiv 2405.21075, Fu 외, 2024)**: **900개 영상(총 254시간)**을 사람이 고르고 주석해 **2,700개 QA 쌍**을 만들었다. 6개 큰 시각 도메인과 30개 하위 분야에, 영상 길이는 **short(2분 미만), medium(4-15분), long(30-60분)**로 나뉘며 자막과 오디오도 제공한다. Gemini 1.5 Pro의 전체 정확도는 자막 없이 **75.0%**, 자막을 더하면 **81.3%**이고 GPT-4o는 71.9%(자막 없음)다. 길이별(자막 없음)로는 81.7 → 74.3 → 67.4로 길수록 낮다(5.5절). "비디오 이해"를 길이 축으로 나눠 보는 벤치마크다.

**POPE (arXiv 2305.10355, Li 외, 2023)**: 제목 "Evaluating Object Hallucination in Large Vision-Language Models". "환각 평가를 **yes/no 이진 분류**로 바꾼다." 모델에 "Is there a <object> in the image?"(예: "Is there a car in the image?")를 묻는다. 질문할 **없는 물체**를 세 가지 방식으로 고른다.

| 샘플링 | 없는 물체를 고르는 방법 (논문 4.1절) |
|---|---|
| Random | 이미지에 없는 물체를 **무작위**로 |
| Popular | 전체 데이터셋에서 **가장 자주 나오는 물체** 중 이미지에 없는 것 |
| Adversarial | 이미지의 실제 물체와 **함께 자주 나오는 물체** 순으로 이미지에 없는 것을 고름 |

지표는 Accuracy, Precision, Recall, F1과 모델이 "예"라고 답한 비율(**Yes %**)이다. 논문은 LLaVA, MultiModal-GPT, mPLUG-Owl이 **약 99%** "예"라고 답하는 **과신(over confident)**을 보이고, 성능이 **random → popular → adversarial**로 갈수록 떨어진다고 보고한다(예: InstructBLIP F1 89.29 → 83.45 → 78.45, MSCOCO). 또 프롬프트 문구를 바꿔도 F1 표준편차가 0.78로 CHAIR_I의 3.22보다 안정적이라고 한다(표 4).

**토이 (일, 왜 "예" 비율을 함께 보나)**: 질문 1,000개 중 정답이 "예"인 것이 500개, "아니오"인 것이 500개라고 가정한다. 어떤 모델이 존재하는 물체 500개에는 전부 "예"(TP = 500)라 답하고, 존재하지 않는 물체 500개 중 480개에도 "예"(FP = 480), 20개에만 "아니오"(TN = 20)라 답한다. 그러면 Accuracy = (500 + 20) / 1000 = **52%**(무작위 수준), Precision = 500 / 980 = 51.0%, Recall = 100%, F1 = **67.6%**, Yes 비율 = 980 / 1000 = **98%**다. F1만 보면 그럴듯하지만 모델은 사실상 **항상 "예"라고 답하는** 것이다. 그래서 Yes %를 함께 보고, 쉬운 random에서 어려운 adversarial로 갈수록 점수가 어떻게 떨어지는지를 본다.

**교수의 "배가 무슨 색인가요" 예와 POPE의 관계 (일)**: 교수의 예는 존재하지 않는 배의 **속성**(색)을 묻는 질문이고 POPE는 존재 여부를 묻는 yes/no 질문이다. 형태는 다르지만 둘 다 **없는 것을 있다고 말하도록 유도하는 낚시 질문**이라는 점에서 같은 계열이다. 슬라이드에는 POPE가 "object hallucination probing"으로 적혀 있고, 교수가 말한 낚시 질문 벤치마크가 정확히 POPE인지는 전사에서 이름이 불리지 않아 확인 불가다.

#### 7.1.2 세 가지 주의점

**1. Benchmark contamination (벤치마크 오염)** (슬라이드): 벤치마크의 문제나 정답이 모델의 학습 데이터에 섞여 있으면 점수가 "일반화 능력"이 아니라 "암기"를 잰다. VLM의 사전학습 데이터는 웹 크롤링(4.2절)이므로 공개된 벤치마크의 문제와 정답이 웹에 있을 수 있다(일). **토이 (일, 가정 수치)**: 어떤 모델이 정말 처음 본 문제에서 70%를 맞히는데 벤치마크 문제의 20%가 학습에 섞여 있어 그 부분을 100% 맞히면, 보고되는 점수는 0.8 x 70 + 0.2 x 100 = **76%**다. 점수가 6점 부풀려진다.

**2. LLM-as-judge bias** (슬라이드): judge 자체의 편향이다. 1.5절에서 본 교수의 경고(질문, 프롬프트, 척도에 따라 신뢰도가 달라진다)와 같은 맥락이다. 논문에서 확인되는 구체 예가 있다. LLaVA-RLHF 논문은 PPO 중 모델이 **더 긴 응답**을 만들어 보상 모델을 조작하는 현상을 보고했고(4.3절), RLAIF-V는 **너무 짧은 좋은 응답을 선호 쌍에서 제외**해서 길이 편향을 막았다(4.3절). 즉 평가자(보상 모델, judge)가 **길이** 같은 겉모양에 영향을 받는 것이 실제로 관찰된다. Prometheus-Vision 논문의 상관 0.786(사람)과 0.639(GPT-4V)는 이런 judge가 **어느 정도** 믿을 만하되 완벽하지 않다는 증거다(1.5절).

**3. Text-only shortcuts** (슬라이드): 이미지를 보지 않고 **글만으로** 풀리는 문제다. 이 문제가 많으면 높은 점수가 시각 능력이 아니라 **언어 prior**를 재게 된다. **토이 (일, 가정 수치)**: 100문제 중 40개가 이미지 없이 풀리고 나머지 60개는 4지선다라고 하자. 이미지를 전혀 보지 않는 모델이 40개를 모두 맞히고 나머지를 무작위로 찍으면 40 + 60 x 0.25 = **55점**이다. VLM이 60점을 받았다면 "이미지 덕분에 오른 점수"는 5점뿐이다. 그래서 (1) 이미지를 가린 text-only 기준선을 함께 보고하고, (2) 이미지가 있어야만 풀리는 문제인지 검증하는 것이 좋은 평가 설계다.

**세 가지 주의점의 공통점 (일)**: 점수 하나만 보지 말고 **어떻게 쟀는지**를 읽으라는 것이다. 이것은 교수가 evaluator를 설명하면서 반복한 메시지(프로토콜과 척도를 확인하라)와 같다.

#### 자기 점검 (7.1)

1. Q. 슬라이드 p36의 벤치마크 세 개와 주의점 세 개는? A. MMMU, Video-MME, POPE / benchmark contamination, LLM-as-judge bias, text-only shortcuts.
2. Q. POPE는 환각을 어떻게 재나(논문)? A. "Is there a X in the image?"라는 yes/no 질문. 없는 물체를 random, popular, adversarial 방식으로 골라 묻고 Accuracy, Precision, Recall, F1, Yes %를 본다.
3. Q. 위 토이에서 Yes %를 보지 않으면 놓치는 것은? A. F1이 67.6%로 그럴듯해도 Accuracy는 52%이고 모델이 98%를 "예"라고 답한다는 사실.
4. Q. text-only shortcut이 점수에 미치는 영향을 숫자로 보이면? A. 위 토이: 이미지를 안 보고도 55점, VLM 60점이면 시각 기여는 5점.

### 7.2 요약 슬라이드 (p37)

![p37 Summary. CLIP / SigLIP: shared image-text embedding space / Connector + LLM: vision as tokens / Video: the token budget is the main constraint / Unified models: one transformer for understanding and generation](figures/10_p37.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Summary". 네 줄이고 각 줄이 이 장의 한 절에 대응한다.

| 슬라이드 문구 | 이 장의 절 | 핵심 |
|---|---|---|
| CLIP / SigLIP: shared image-text embedding space | 2절 | 이미지와 글을 같은 공간에 놓는다. 전역 벡터 하나라서 한계가 있다 |
| Connector + LLM: vision as tokens | 3-4절 | 시각을 토큰으로 바꿔 LLM이 글처럼 읽게 한다. connector 설계와 3단계 학습 |
| Video: the token budget is the main constraint | 5절 | 총 토큰 = 프레임당 토큰 x 프레임 수. 샘플링, 압축, 시간 위치, 기억/검색 |
| Unified models: one transformer for understanding and generation | 6절 | 한 transformer가 이해와 생성을 함께. 이산 vs 연속, 공유 vs 분리 |

**강의에서 교수가 한 말** (강의) [1:20:40-1:21:53]: 교수는 마무리를 이렇게 했다. "정리를 해 보면 이제 **CLIP과 SigLIP부터 시작해서 이미지와 텍스트를 한 공간에다가 집어넣습니다.** 그걸 먼저 다뤘고, 근데 사실 이미지를 보고 instruction에 대해서 무언가 답을 하는 애가 또 **이렇게 한 공간에 있어야 하는 건 아니다.** 이거 말고 아예 **LLM처럼 설계**해 보자는 접근 방식들을 설명드렸고, 그다음에 그 방식을 **비디오한테 쓰려면** 역시 **계산량이 많이 늘어나고 토큰이 여러 프레임들 사이에 많은 게 문제**니까 그걸 어떻게 해결하는가 같은 얘기를 했습니다. 그리고 **생성 쪽으로 이런 transformer 한 방에 여러 모달리티를 넣는 계열들**을 얘기했는데, 나중에 Cosmos 3나 (확인 불가) 이런 쪽으로 가면 이 구조가 똑같이 나옵니다" (강의, 오인식 정리).

이 요약의 흐름을 한 문장으로 이으면 이렇다(일). **같은 공간에 놓기(2절) → 부족해서 LLM에 붙이기(3절) → 맞추고, 시키고, 다듬기(4절) → 영상은 토큰이 폭발하니 줄이기(5절) → 이해뿐 아니라 생성까지 한 모델로(6절).**

### 7.3 다음 주: VLA (p38)

![p38 Next week. Vision-Language-Action Models / VLM + action head](figures/10_p38.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Next week", 본문 "Vision-Language-Action Models", 부제 **"VLM + action head"**.

**그림 읽기** (슬라이드 이미지): 그림 없이 글뿐이다. p4의 오른쪽 열(Next week: VLM + action head = VLA)과 같은 예고다.

**강의에서 교수가 한 말** (강의) [1:21:53]: "이렇게까지 해서 다음 주에는 **비전, 랭귀지 다음에 모델 사이에 액션이라는 게 들어갑니다. 액션도 함께 들어가요.** 요약하자면 **VLM에다가 액션 헤드를 달아 놓고**, 그걸 어떻게 했는지 그런 맥락에서 다음 시간에 다뤄 볼 거고요" (강의, 오인식 정리).

**이 장과의 연결 (일)**: (1) 1.3절 p5의 오른쪽 그림에서 `action` 토큰이 시퀀스 맨 끝에 붙어 있었다. VLA는 VLM의 입력 줄(시각 토큰 + 글 토큰) 끝에 **행동 출력**을 더한다. (2) 6절의 BAGEL이 보여 준 "전문가 + 공유 attention" 구조가 "VLM 전문가 + 액션 전문가"로 확장되는 방향과 겹친다. (3) 5절의 시간 위치 인코딩과 토큰 예산은 로봇의 연속 관측(영상 스트림)을 다룰 때 그대로 문제가 된다. 모두 다음 주 내용을 이 장에서 **미리 정의하지 않는다**. 이 연결은 슬라이드 p4, p5와 교수의 예고 한 줄에서 유추한 것이다(추정).

**일정과 퀴즈 관련 발언 (강의)**: 수업 끝에서 기말고사 이야기가 나왔다. "그리고 **기말고사 얘기를 제가 아까 살짝 했는데, 기말고사는 15주차에** 보려고 합니다. **16주차까지 끌지 않고요.** 15주차에 보고 빨리 방학하고 연말을 즐겁게 보내는 것" [1:22:39]. 날짜를 말하는 부분("14일", "2월 17일" 같은 숫자)은 전사가 훼손되어 신뢰할 수 없다 [1:23:05-1:23:33]. 이어서 학생 발화에 "**퀴즈 3도 봐야 되잖아**", "퀴즈 3도 봐야 되고"가 있다 [1:23:52-1:23:54]. 퀴즈 3이 존재한다는 것은 학생 발화로 확인되지만 **범위에 대한 발언은 전사에 없다**. 검증 보고서에 정리된 이전 주 강의계획 슬라이드의 순서("VLA, 퀴즈 3")로 보아 퀴즈 3은 VLA 이후로 읽힌다(추정; 이번 작업에서 해당 이전 주 슬라이드를 직접 열어 보지는 않았다). 이 장은 시험 범위나 출제 포인트를 단정하지 않는다.

---

## 8. 종합: 한 장의 이미지가 LLM의 답이 되기까지

앞의 절들에서 흩어져 있던 숫자를 한 줄로 이어 본다(일, 모든 수치는 앞 절에서 확인한 값에서 가져왔고 연결은 필자의 정리다).

### 8.1 LLaVA-1.5 계열의 한 번의 추론 따라가기

입력: 336 x 336 이미지 한 장과 질문 "What is unusual about this image?"(20 토큰이라 가정).

1. **비전 인코더**: CLIP ViT-L/14-336이 이미지를 14 x 14 패치 24 x 24 = 576개로 자르고 각각 1,024차원 feature로 만든다. 출력 Z_v의 모양은 [576, 1024]다. (2.4절의 설명대로 마지막 층 바로 앞의 feature를 쓴다.)
2. **connector**: 2층 MLP가 각 토큰을 독립적으로 LLM 차원으로 보낸다. H_v의 모양은 [576, 4096](Vicuna-7B 가정). 토큰 수는 그대로다.
3. **입력 조립**: [H_v ; H_q]의 길이는 576 + 20 = 596 토큰이다.
4. **prefill**: LLM이 596 토큰을 한 번에 처리한다(self-attention 쌍 약 35만). KV cache가 596 x 0.5 MiB = 약 298 MiB 쌓인다(0.6.5절 가정).
5. **decode**: 답 토큰을 한 개씩 생성한다. 각 단계는 596개 이상의 KV를 읽는다. 시각 토큰은 입력에만 있고 출력으로는 나오지 않는다(이 점이 6절 통합 모델과 다르다).
6. **학습이라면**: 위 [시각 토큰][질문][답] 중 **답 토큰에서만** 손실을 계산한다(3.5절).

같은 입력을 다른 모델에 넣으면 경로가 이렇게 달라진다.

| 모델 | 이미지 → 시각 토큰 | 시각 토큰이 LLM에 들어가는 길 | 이미지당 LLM이 보는 시각 토큰 |
|---|---|---|---|
| Flamingo | NFNet → Perceiver Resampler | 각 LM 블록 앞의 gated cross-attention (K, V) | 64 |
| BLIP-2 | ViT → Q-Former(32 query) → FC | 입력 앞에 soft prompt로 붙임 | 32 |
| LLaVA-1.5 | CLIP ViT → MLP | 입력 줄에 이어 붙임 | 576 |
| Qwen2-VL | 자체 ViT(2D-RoPE) → 2 x 2 병합 MLP | 입력 줄에 이어 붙임(+M-RoPE) | 336 x 336이면 12 x 12 = 144(+특수 토큰 2) |

(Qwen2-VL의 144는 336 / 28 = 12이므로 12 x 12다. 3.7절의 공식을 적용한 일 계산이다.)

### 8.2 영상이면 어떻게 달라지나: 같은 질문에 64프레임을 넣는 경우

| 단계 | 처리 | 토큰 |
|---|---|---|
| 원영상 | 30 fps x 60초 = 1,800프레임 | (이미지 1,800장) |
| ① 샘플링(5.2절) | 1,800 → 64프레임(약 28프레임 간격) | |
| ② 비전 인코더 | 프레임당 576 | 36,864 (슬라이드 p27) |
| ③ 압축(5.3절) | pooling 144/프레임 | 9,216 |
| | 또는 LLaMA-VID 2/프레임 | 128 |
| ④ 시간 위치(5.4절) | M-RoPE 또는 절대 시간 ID | (토큰 수 불변, 위치만 부여) |
| ⑤ LLM | 질문 토큰과 함께 입력 | 9,216 또는 128 + 질문 |

1,800 / 64 = 28.1프레임 간격이다. 샘플링(① 단계)이 가장 큰 절감(1,800 → 64, 약 28배)을 주고, ③ 단계는 프레임당 토큰을 4배(pooling)에서 288배(LLaMA-VID)까지 줄인다. 두 단계가 **곱해서** 작용한다. 만약 샘플링도 압축도 없이 1,800프레임을 576 토큰씩 넣으면 1,036,800 토큰이다(일 계산, 컨텍스트 창을 크게 넘는다).

### 8.3 세 질문으로 모델 가로지르기

슬라이드 p14의 세 질문(토큰 수, 주입 위치, freeze 대상)을 이 장의 모든 모델에 적용하면 다음과 같다. 6절의 통합 모델에서는 "주입 위치"가 **출력 쪽의 문제**(이미지를 어떻게 내보내는가)까지 확장된다.

| 모델 | ① 토큰 수 | ② 주입(입력) / 생성(출력) | ③ 학습/freeze |
|---|---|---|---|
| Flamingo | 64 | cross-attention / (글만 출력) | 인코더와 LM frozen |
| BLIP-2 | 32 | soft prompt / (글만 출력) | 인코더와 LLM frozen, Q-Former만 |
| LLaVA-1.5 | 576 | 이어 붙임 / (글만 출력) | 인코더 frozen, 1단계 LLM frozen, 2단계 LLM 학습 |
| Qwen2-VL | 가변 | 이어 붙임 / (글만 출력) | 3단계(ViT → 전체 → LLM) |
| Chameleon | 1,024(512px) | 이산 토큰 이어 붙임 / 이산 토큰으로 이미지 생성 | 전부 학습(한 모델) |
| Transfusion | latent 패치 수 | 패치를 이어 붙임 / diffusion으로 이미지 생성 | 한 모델, 두 손실 |
| Janus | 이해 576, 생성 576(384px) | 두 인코더 / VQ 토큰 예측 | 3단계, 인코더 분리 |
| BAGEL | 가변(1,024 @512px VAE) | 두 인코더 / rectified flow | MoT 전문가 둘 |

### 8.4 자주 하는 혼동 모음

1. **"토큰 수 = 정보량인가?"** 아니다. 토큰 하나가 담는 정보는 모델마다 다르다. Q-Former의 32 토큰은 learned query가 골라 낸 정보이고, MLP의 576 토큰은 패치 전부다. VQ 토큰 하나는 13비트(코드북 8,192), SigLIP feature 하나는 수만 비트다(6.3절 토이).
2. **"frozen이면 학습에 관여하지 않나?"** 파라미터 갱신만 없다. gradient는 통과한다(4.4절).
3. **"CLIP은 VLM인가?"** 아니다. CLIP은 이미지와 글의 **임베딩 모델**이고 글을 **생성하지** 못한다. VLM은 CLIP류의 인코더를 눈으로 쓰고 LLM이 글을 생성한다(2.4절).
4. **"Resampler와 Q-Former는 같은 것인가?"** 원리(learned query + cross-attention)는 같지만 크기, 주입 위치, 학습 방식이 다르다(3.4절 비교표).
5. **"LLaVA-1.5는 576 토큰인가, 타일링인가?"** 기본형은 576, HD 변형이 타일링이다(3.6절).
6. **"Janus와 Chameleon은 어떻게 다른가?"** Chameleon은 이해와 생성에 **하나의 VQ 토크나이저**를 쓰고, Janus는 이해에 SigLIP, 생성에 VQ를 **따로** 쓴다(6.3절).
7. **"이 장의 모델들은 생성도 하나?"** 2-5절의 모델(CLIP, Flamingo, BLIP-2, LLaVA, Qwen)은 **글만** 생성한다. 이미지를 생성하는 것은 6절의 네 모델이다.

---

## 9. 교수 강조점 요약과 일정

| # | 강조 | 시각 |
|---|---|---|
| 1 | VLM은 생성 모델 수업에서 조건 인코더 / 데이터 엔진 / 평가자로 쓰인다. 다음 주에 VLA | 00:16-08:12 |
| 2 | VLM judge를 쓴 논문은 **프롬프트와 점수 척도**(1-5 vs 1-10)를 확인하라 | 05:37-06:54 |
| 3 | CLIP = 대칭 InfoNCE. 대각 = positive, 행/열 softmax를 평균 | 10:54-14:12 |
| 4 | zero-shot 분류 = 클래스 이름을 프롬프트로 만들어 코사인 argmax | 15:22-16:43 |
| 5 | SigLIP = CLIP의 softmax(C 부분)를 pairwise sigmoid로 바꾼 것, "1년 지나고부터는 전부 SigLIP" | 17:19-19:56 |
| 6 | CLIP/SigLIP의 한계: 글로벌 벡터, counting/spatial/grounding, bag of words. 그래서 LLM처럼 시각을 읽는 설계로 | 20:08-24:00 |
| 7 | 공통 템플릿(vision encoder → projection → LLM)과 세 설계 선택(토큰 수, 주입 위치, freeze 대상) | 25:08-28:01 |
| 8 | Perceiver Resampler: learned query cross-attention으로 입력 크기와 무관한 고정 개수 출력. "여기저기 계속 쓰이니 기억해 두라" | 30:50-32:58 |
| 9 | BLIP-2는 LLM을 진짜 그대로 둔다(Flamingo는 블록 사이에 모듈을 끼움). Q-Former는 Resampler와 매우 비슷 | 34:31-39:00 |
| 10 | LLaVA: GPT-4가 캡션과 박스만 보고 만든 지시 데이터, projector만 → projector + LLM의 2단계가 표준 | 40:15-41:34 |
| 11 | **해상도 대 토큰 비용의 trade-off**를 고민하라 | 44:55 |
| 12 | 작은 connector를 먼저, 큰 모델은 나중에. 안 그러면 "휘청휘청" | 56:30-57:41 |
| 13 | 환각과 RLHF의 과적합, 환각 없는 답을 보상, 오픈소스 모델 피드백, DPO 쌍 | 52:48-55:52 |
| 14 | 비디오: 샘플링 + 토큰 압축 + M-RoPE(t, h, w 분리) + Qwen2.5-VL의 절대 시간 | 57:41-1:06:38 |
| 15 | 긴 비디오: memory bank / 스트리밍 / 클립 분할 + RAG. 미해결: 시간적 추론, 인과, 사건 세기 | 1:07:11-1:11:15 |
| 16 | Transfusion: 글 next-token + 이미지 diffusion(flow matching 가능), 이미지 내부 양방향 attention | 1:15:39-1:17:58 |
| 17 | 3D RoPE가 비디오 생성 → 오디오-비디오 → VLM에 반복해서 등장 | 1:06:38 |
| 18 | 통합 모델: Janus는 인코더만 분리, BAGEL은 전문가를 분리하고 attention으로 연결. Cosmos 3 등에서 같은 구조가 다시 나옴 | 1:17:58-1:21:53 |

**시험 범위에 대하여**: 이번 강의 전사에는 **출제 범위나 시험에 나오는 부분에 대한 언급이 없다**. 위 표는 교수의 강조 표현("중요하다", "기억해 두라", "잘 고민하라")을 모은 것이며 출제 예측이 아니다. 일정으로는 기말고사가 15주차라는 발언과 퀴즈 3이 존재한다는 학생 발화가 있다(7.3절).

---

## 10. 확인 불가 항목과 교정 주의

이 장에서 확정하지 못했거나 해석이 갈리는 부분을 모았다.

1. **p5의 "Axis 3: Conditioning" 그림의 출처**: 비디오 모델 수업의 도식으로 보이나(추정) 그 수업 덱을 이 작업에서 열어 보지 않았다.
2. **p6 하단 rewriter 세 줄**: 교수가 전사에서 낭독하지 않았다(확인 불가). 방향 해석(짧은 프롬프트 → 긴 캡션 분포)은 슬라이드 그림에 근거한 필자의 해석이다.
3. **MPEG의 "MB"(전사 59:36)**: I-frame은 추정.
4. **p19의 Video 1 토큰 2208**: 16프레임(1 fps) 가정으로 숫자가 일치하나 논문 본문의 2 fps와 맞지 않아 슬라이드의 샘플링 설정은 확인 불가. 11427, 8, 1125, 2208은 논문 본문 텍스트에서 찾지 못했다.
5. **p18과 p20의 LLaVA-1.5**: 논문 확인으로 기본형(576)과 HD 변형(타일링)의 구분으로 해소했으나 슬라이드 자체에는 이 구분이 없다.
6. **LLaVA의 이미지 토큰 수(256)와 LLaVA-1.5의 576, GELU**: 논문 본문에 명시가 없고 패치 수 계산(일)이다. 격자 겹침 여부도 확인 불가.
7. **Qwen2.5-VL의 시간 ID 간격**: 논문에 초 단위 간격이 명시되어 있지 않다(토이의 0.5초는 가정).
8. **M-RoPE 토이의 오프셋 규칙**: 논문의 문장 규칙을 숫자로 푼 예이며 실제 구현의 세부는 확인하지 않았다.
9. **Janus 표 2의 열 대응**: Janus 1.3B 행의 수치는 열 순서를 추정해 읽었다.
10. **"world navigation"**: 교수가 정의하지 않았고 BAGEL 논문의 서술을 보충으로 인용했다.
11. **"무니 드림"(전사 1:21:53)**: 무엇을 가리키는지 확인 불가.
12. **교수의 환각 평가 벤치마크가 POPE인가**: 슬라이드의 POPE와 교수가 말한 낚시 질문 벤치마크가 같다는 것은 추정이다.
13. **논문 내부 불일치**: CLIP 어휘 크기(49,152 vs 49,408), SigLIP 식과 Algorithm 1의 b 부호, SigLiT 수치(79.7 vs 79.8), Flamingo의 fine-tuned SOTA 초과 과제 수(6 vs 7)와 xattn 파라미터(본문 vs 표 5), BLIP-2의 학습 파라미터(188M vs 103-108M), Qwen2-VL 크기(8B vs 7B)와 누적 토큰(1.4T vs 다른 논문의 1.2T), Chameleon의 토큰 수 표기(4.4T vs 9.2T seen). 각 해당 절에 병기했다.
14. **슬라이드 주차 표기**: p30 "(Week 3)", p34 "(Week 2)"는 수업 자료 폴더 구성과 맞지 않는다.
15. **CLOVA 전사 손상**: 슬라이드 p29-p31의 일부 구간(1:01:57-1:02:58, 1:07:11 부근)과 p35의 Janus 한 문장은 문장 단위로 복원할 수 없어 요지만 적었다.

---

## 한 장 요약

| 모델 / 주제 | 한 줄 핵심 | 입력 → 출력 | 이미지 표현, 토큰 수 | 시각 정보 주입 | 학습 / freeze | 핵심 손실, 데이터 | 한계 | 슬라이드 |
|---|---|---|---|---|---|---|---|---|
| **CLIP** | 이미지와 글을 같은 공간에 정렬 | (이미지, 글) → 유사도 | 이미지당 벡터 1개 | (임베딩 비교) | 두 인코더 함께 학습 | 대칭 InfoNCE(softmax), 4억 쌍, 배치 32,768 | 전역 벡터, counting/공간/순서에 약함 | p9-10, p12 |
| **SigLIP** | softmax를 pairwise sigmoid로 | 동일 | 동일 | (임베딩 비교) | 동일 | sigmoid 이진 CE(z = +1/-1), t'=log10, b=-10 초기값 | 전역 벡터 한계 동일 | p11-12 |
| **Flamingo** | learned query로 64 토큰, cross-attn 주입 | interleaved 이미지/글 → 글 | 64 (Perceiver Resampler) | LM 블록 사이 gated xattn(tanh 게이트, 0 초기화) | 인코더(NFNet-F6)와 LM frozen | LM 손실, M3W + ALIGN + LTIP + VTP | 구조 복잡, LM의 환각 상속 | p15 |
| **BLIP-2** | Q-Former 32 query, LLM 완전 frozen | 이미지(+글) → 글 | 32 (Q-Former 32 x 768) | 입력 앞 soft prompt | 인코더, LLM frozen, Q-Former만 (188M) | Stage 1 ITC/ITM/ITG, Stage 2 LM 손실, 1.29억 이미지 | in-context 약함, 32 토큰 병목 | p16 |
| **LLaVA(-1.5)** | GPT-4 생성 지시 데이터 + MLP projector | 이미지 + 질문 → 답 | 576 (336px, 24 x 24) | 입력 줄에 이어 붙임 | Stage 1 projector만, Stage 2 projector + LLM | 답 토큰 CE, 595K/558K 정렬 + 158K/665K 지시 | 고정 해상도(HD는 토큰 증가) | p17, p20 |
| **LLaVA-1.5-HD** | 타일 + 전체 축소 | 동일 | 2 x 2 + 1이면 1,280 | 입력 줄 | 동일(추가 사전학습 없음) | 동일 | 타일 경계, 비용 | p18 |
| **Qwen2-VL** | 임의 해상도 + 2 x 2 병합 | 이미지/영상 + 질문 → 답 | 가변(28 x 28당 1토큰) | 입력 줄 + M-RoPE | ViT → 전체 → LLM, 3단계 | 글 토큰 supervision, 1.4T 토큰 | 큰 입력은 토큰 폭증 | p19-20 |
| **샘플링 / 압축 (비디오)** | 프레임 수와 프레임당 토큰을 줄임 | 영상 → 토큰 | uniform 8-32, dynamic FPS, pooling, merge | | | | 세부 손실 | p27-29 |
| **LLaMA-VID** | 프레임당 2 토큰(context + content) | 영상 + 질문 → 답 | 2/프레임 | 입력 줄 | 3단계(정렬, 지시, 긴 영상) | 79만 / 76.3만 / 1.5만 | 세밀한 질문에 약함 | p29 |
| **M-RoPE / 절대 시간** | t, h, w 별도 ID, 시간 ID를 초에 정렬 | (위치 부여) | 토큰 수 불변 | 위치 | | | ID 간격 미확인 | p30 |
| **긴 영상** | memory bank, 스트리밍, 클립 검색 | | 컨텍스트 창 초과 대응 | | | | 시간 추론, 인과, 사건 세기 미해결 | p31 |
| **Chameleon** | 모든 것을 이산 토큰으로 early fusion | 글/이미지 섞인 열 → 섞인 열 | VQ 1,024 토큰(512px) | 한 줄 | 전부 학습, QK-Norm 등 | next-token, 4.4T 토큰 | VQ 디테일 손실, 불안정 | p33 |
| **Transfusion** | 한 transformer 두 손실 | 글 + 이미지 → 글 + 이미지 | 연속 latent 패치 | BOI/EOI로 감싼 패치 | 한 모델 | L_LM + 5 L_DDPM, 이미지 내부 양방향 | 생성이 여러 step | p34 |
| **Janus** | 이해 인코더(SigLIP) != 생성 토크나이저(VQ) | 이미지/글 → 글 / 이미지 | 이해 576, 생성 576 (384px) | 두 adaptor(2층 MLP) | 3단계 | next-token | 규모 1.3B, 384px | p35 |
| **BAGEL** | MoT: 이해 전문가 + 생성 전문가 | 글/이미지/영상 → 글/이미지/영상 | SigLIP2 + FLUX VAE | 공유 multi-modal self-attention | alignment → PT → CT → SFT | CE + rectified flow MSE (0.25 : 1) | world navigation 정의 모호 | p35 |
| **평가** | MMMU, Video-MME, POPE | | | | | | contamination, judge bias, text-only shortcut | p36 |

**세 줄 요약**: (1) 눈과 뇌를 재사용하고 둘 사이의 통역기(connector)만 새로 학습한다. (2) 영상에서는 총 토큰 = 프레임당 토큰 x 프레임 수가 제약이므로 샘플링, 압축, 시간 위치 인코딩이 설계다. (3) 이해와 생성은 한 transformer로 합치는 방향으로 가며 다음 주 VLA는 여기에 action 출력을 더한다.

---

## 용어집

| 용어 | 뜻 |
|---|---|
| VLM | Vision-Language Model. 이미지/영상을 입력받아 언어를 출력하는 모델 |
| VLA | Vision-Language-Action. VLM에 action head를 단 모델(다음 주) |
| Condition encoder | 생성 모델에 조건(글, 이미지) feature를 주는 인코더(p4-5) |
| Data engine | 학습 데이터(캡션)를 자동 생성하는 역할. re-captioning(p6) |
| Prompt rewriter | 짧은 사용자 프롬프트를 학습 캡션 분포의 긴 프롬프트로 확장하는 모듈(p6) |
| VLM-as-a-judge | VLM이 기준에 따라 피드백과 점수를 내는 평가 방식(p7) |
| ROUGE / SPICE / METEOR | 응답과 정답의 글 겹침 기반 기존 지표(p7) |
| Prometheus-Vision | 사용자 정의 rubric을 입력받는 13B VLM judge(논문) |
| CLIP | Contrastive Language-Image Pre-training. 이미지/글 인코더를 대조 학습 |
| InfoNCE | 배치 내 negative를 쓰는 contrastive 손실(softmax CE). 대칭형은 두 방향 평균 |
| positive / negative pair | 대각(맞는 쌍) / 비대각(틀린 쌍) |
| temperature / logit scale t | 유사도에 곱하는 배율. 클수록 softmax가 뾰족해진다 |
| zero-shot classification | 클래스 이름을 프롬프트로 만들어 코사인 최대 클래스를 선택 |
| prompt ensembling | 여러 프롬프트의 글 임베딩을 평균(CLIP 논문, 약 +3.5%) |
| SigLIP | CLIP의 softmax를 pairwise sigmoid로 바꾼 손실로 학습한 인코더 |
| z_ij | SigLIP에서 쌍의 라벨(짝이면 +1, 아니면 -1) |
| bias b | SigLIP의 학습되는 편향. 구현 규약 logit = t x·y + b, 초기값 -10 |
| 구현 규약 | logit_ij = t x_i·y_j + b, 손실 log(1 + exp(-z logit)). 슬라이드 식의 b는 부호 반대로 읽음 |
| chunked sigmoid loss | 장치 간 부분 합으로 sigmoid 손실을 계산(메모리 |B|^2 → b^2) |
| bag of words | 단어 순서를 구분하지 못하는 표현 |
| grounding | 글의 표현을 이미지의 위치/영역과 연결하는 능력 |
| ViT / 패치 | 이미지를 P x P 조각으로 잘라 토큰으로 만드는 Transformer / 그 조각 |
| 비전 인코더 | 이미지를 feature(토큰 열)로 바꾸는 사전학습 모델(CLIP, SigLIP, NFNet) |
| Connector / projector | 비전 feature를 LLM 토큰 공간으로 옮기는 모듈 |
| 시각 토큰 H_v | connector가 만든 LLM 입력 벡터 열 |
| learned query | 입력이 아니라 학습되는 파라미터로 둔 query 벡터 |
| Perceiver Resampler | learned query(64개)가 cross-attention해 입력 길이와 무관한 고정 개수 출력(Flamingo) |
| GATED XATTN-DENSE | Flamingo가 LM 블록 사이에 넣은 gated cross-attention + FFN. tanh(alpha) 게이트, alpha = 0 초기화 |
| Q-Former | 32 query의 Querying Transformer(BLIP-2). BERT-base 초기화, 188M |
| ITC / ITM / ITG | Image-Text Contrastive / Matching / Generation. 같은 Q-Former에 다른 attention mask |
| soft prompt | 단어가 아닌 연속 벡터로 LLM 입력 앞에 붙이는 프롬프트 |
| Interleaved data | 이미지와 글이 번갈아 나오는 데이터(M3W, MMC4, OBELICS) |
| Visual instruction tuning | (이미지, 질문, 답)으로 VLM을 SFT하는 것(LLaVA) |
| response formatting prompt | "Answer the question using a single word or phrase." 같은 출력 형식 지시(LLaVA-1.5) |
| LLaVA-1.5-HD | 이미지를 224px 격자로 쪼개 독립 인코딩하고 축소 전체 이미지를 더한 변형 |
| Dynamic resolution | 이미지 크기에 따라 시각 토큰 수가 변하는 방식(Qwen2-VL) |
| 2 x 2 merge | 인접한 2 x 2 토큰을 MLP로 하나로 압축 |
| 3단계 파이프라인 | Alignment(connector) → Instruction tuning(SFT) → Preference(RLHF/DPO) |
| SFT / RLHF / DPO | 지도 미세조정 / 사람 피드백 강화학습 / 선호 쌍 직접 최적화 |
| Hallucination | 이미지에 없는 내용을 말하는 현상 |
| Factually augmented RLHF | reward model에 캡션/정답 선택지 같은 사실 정보를 더하는 RLHF(LLaVA-RLHF) |
| RLAIF-V | 오픈소스 모델의 주장 단위 피드백으로 DPO하는 방법 |
| reward hacking | 보상 모델의 약점(예: 긴 응답)을 이용해 점수만 올리는 현상 |
| Keyframe | 변화가 크거나 질문에 중요한 프레임 |
| Dynamic FPS | 영상마다 샘플링 속도를 달리하는 방식(Qwen2.5-VL) |
| Spatial pooling | 프레임 안의 가로세로 토큰을 평균으로 줄임 |
| LLaMA-VID | 프레임당 context token + content token 2개로 압축 |
| Token merging (ToMe) | 비슷한 토큰을 평균으로 합치는 방법(bipartite soft matching) |
| M-RoPE | Multimodal RoPE. 시간, 높이, 너비에 각각 위치 ID(Qwen2-VL) |
| 절대 시간 정렬 | 시간 ID 간격이 실제 시간(초)에 대응하도록 한 M-RoPE(Qwen2.5-VL) |
| Memory bank | 긴 영상에서 중요한 것을 저장해 두고 질의하는 구조 |
| RAG | 관련 조각을 검색해 모델에 넣고 답하게 하는 방식 |
| Early fusion | 모달리티를 LLM 입력 전부터 토큰으로 섞는 설계(Chameleon) |
| VQ tokenizer | 이미지를 코드북 번호의 열로 바꾸는 토크나이저(디테일 손실) |
| QK-Norm / z-loss | query와 key에 layer norm / log Z에 대한 패널티. 학습 안정화(Chameleon) |
| Transfusion | 한 transformer에서 글은 next-token, 이미지는 diffusion. L = L_LM + 5 L_DDPM |
| BOI / EOI | begin / end of image 특수 토큰 |
| Janus | 이해(SigLIP)와 생성(VQ) 인코더를 분리하고 transformer는 공유 |
| BAGEL | MoT 구조의 통합 모델. SigLIP2와 FLUX VAE, CE + rectified flow |
| MoT | Mixture-of-Transformers. 모달리티별 전문가 + 공유 self-attention |
| rectified flow / velocity | 노이즈에서 데이터로 가는 직선 경로와 그 이동 속도 예측 |
| MMMU / Video-MME / POPE | 대학 수준 멀티모달 추론 / 영상 이해 / 객체 환각 벤치마크 |
| Yes % | POPE에서 모델이 "예"라고 답한 비율(과신 지표) |
| Benchmark contamination | 벤치마크 문제가 학습 데이터에 섞이는 것 |
| Text-only shortcut | 이미지 없이 글만으로 풀리는 문제 |

