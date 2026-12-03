## 1. 개요: 지난 주 VLM에서 이번 주 VLA로 (슬라이드 p2-p7)

이 절은 강의의 앞 약 8분에 해당한다. 교수는 새 내용에 들어가기 전에 VLM을 복습하고 마지막에 VLA의 대표 논문 OpenVLA를 소개한다. 위의 기초 다지기를 읽었다면 여기서는 슬라이드의 그림이 기초에서 쌓은 개념의 어디에 대응하는지만 확인하면 된다.

### 1.1 오늘의 위치 (p2)

![p2 Overview: 지금까지와 오늘](figures/11_p02.png)

(슬라이드) 왼쪽 "So far…"에는 지난 주까지의 주제 목록이 있다: Rectified flow, Video models, World models, Physical AI, Audio-video models, Vision-Language Models. 오른쪽 "Today"에는 **Vision-Language Action Models**와 그 한 줄 정의 `Image / video, instruction → Action`이 있다.

읽는 법: 앞의 주제들은 모두 **무언가를 만들어 내는 모델**(영상, 월드, 소리)이었고, 오늘은 그 "만들어 내는 대상"에 **로봇 행동**이 들어온다. 그래서 오늘 후반(WAM, Fast-WAM)에서는 지난 주제인 **rectified flow(flow matching)와 비디오/월드 모델**이 그대로 다시 등장한다. VLM(지난 주)과 월드 모델(Week 7-9)의 다리를 놓는 주제가 VLA다.

🎓 강의 메모: 교수는 오늘의 주제를 "지난주에는 액션 없이 비전·랭귀지 모델이었고, 오늘은 액션까지 출력한다"고 요약하고, 이전에 다뤘던 피지컬 AI와 달리 이번에는 로봇을 직접 다룬다는 점을 짚었다. 로봇 전공이 아니라면 액션은 생성하는 대상 중 하나라고 봐도 된다고 했다.

### 1.2 VLM 복습 (1): Visual Question Answering (p3)

![p3 Visual Question Answering 예시](figures/11_p03.png)

(슬라이드 이미지) VQA는 이미지와 질문을 주면 글로 답하는 과제다. 예: "Who is wearing glasses?" (man / woman), "Where is the child sitting?" (fridge / arms), "Is the umbrella upside down?" (yes / no), "How many children are in the bed?" (2 / 1). 같은 질문이라도 **이미지가 달라지면 정답이 달라진다**는 점이 VQA의 핵심이다. 질문 글만으로는 답이 정해지지 않고, 이미지를 실제로 읽어야 한다.

VLA와의 연결: VQA는 `(이미지, 질문) → 답(글)`이고, VLA는 `(이미지, 지시) → 행동(숫자)`이다. 입력 구조는 같고 **출력만 글에서 행동으로 바뀐 것**이다. 이 사실이 "VLM을 약간 고쳐 VLA를 만든다"는 발상의 출발점이다.

### 1.3 VLM 복습 (2): 공통 템플릿과 세 가지 설계 선택 (p4)

![p4 A common template: vision encoder, connector, LLM](figures/11_p04.png)

(슬라이드 이미지) 이 쪽이 이 장의 **분석 틀**이다. 왼쪽은 구성 요소의 순서, 오른쪽은 **설계 선택 세 가지**다.

- 순서: `Vision encoder → Connector → LLM`
- 세 가지 질문: **How many visual tokens?** (이미지를 몇 개의 토큰으로 줄 것인가), **Where to inject: input or cross-attention?** (이미지 정보를 LLM의 입력에 이어 붙일 것인가, cross-attention으로 따로 줄 것인가), **What to freeze?** (무엇을 얼리고 무엇을 학습할 것인가).

![p4 crop 공통 템플릿 그림](figures/11_p04_crop_a.png)

(슬라이드 이미지 확대) 아래 그림에서 `Image $X_v$` → `Vision Encoder`(파란 상자) → $Z_v$ → `Projection $W$`(주황 상자) → $H_v$(이미지 토큰 3개, 연한 회색)가 되고, 글 지시 $X_q$는 임베딩되어 $H_q$(글 토큰 3개, 진한 회색)가 된다. 이 둘이 `Language Model $f_\phi$`에 들어가 `Language Response $X_a$`(초록 토큰들)를 낸다. 즉 **이미지 토큰과 글 토큰이 한 열로 이어져 입력된다**(input injection, 위 두 번째 질문의 답).

이 세 질문은 이후 모델마다 다시 묻게 된다. 예고편을 한 줄씩 적는다 (분석은 각 절에서).

| 질문 | OpenVLA (3절) | pi0 (4절) | Fast-WAM (6절) |
|---|---|---|---|
| 시각 토큰은 몇 개? | 이미지 1장 224px, 조각 256개 (논문) | 카메라당 약 256개(추정), 2-3대 | VAE 잠재 토큰, 프레임 그룹 |
| 어디에 주입? | **입력에 이어 붙임** (글과 같은 열) | 입력 prefix + **행동 expert는 공동 attention** | 영상은 shared self-attn, **글은 cross-attention** |
| 무엇을 freeze? | 거의 없음(비전 인코더까지 학습) | VLM 초기화 후 전체 학습(논문), expert는 새로 | 사전학습 백본 위에 학습(자세한 freeze 여부는 논문에 명시 없음) |

(논문 + 슬라이드 이미지 + 필자 정리, 각 칸은 해당 절에서 근거를 단다.)

### 1.4 VLM 복습 (3): VLM 구조도 (p5)

![p5 Vision-Language Model 구조도](figures/11_p05.png)

(슬라이드 이미지) 이 구조도는 기초 3의 설명을 하나의 그림으로 보여 준다. 아래에서 위로: 이미지는 `Preprocessor`에서 **14px 조각(patches)**이 되고 `ViT`를 거쳐 이미지 토큰(Img tokens)이 되며 `Projection Layer`를 통해 LLM이 읽는 토큰(Lang tokens)으로 변환된다. 입력 글은 `Tokenizer`로 단어 조각(Word-pieces)이 되고 `Embeddings`를 거쳐 글 토큰이 된다. 두 가닥이 `LLM`에 함께 들어간다. 출력은 다시 토큰 → `Embeddings` → `de-Tokenizer` → `Output Text`다. 맨 오른쪽 위 `de-Tokenizer`가 **VLA에서는 "행동 de-tokenizer"로 바뀐다.** OpenVLA 그림(p12)에서 같은 자리에 `Action De-Tokenizer`가 있다.

![p5 crop VLM 구조도 확대](figures/11_p05_crop_a.png)

(슬라이드 이미지 확대) 입력부(Preprocessor, Tokenizer)는 숫자로의 변환, 가운데(ViT, Projection, Embeddings)는 의미 벡터로의 변환, 위(LLM)는 문맥 처리다.

🎓 강의 메모: 교수는 "기본적으로 언어 모델인데, 원래 언어가 들어가던 자리에 이미지를 넣는 것"이라고 요약하고, 이미지가 언어와 다르게 생겨서 LLM에 바로 넣을 수 없으니 Vision Encoder를 거치고 projection으로 같은 공간에 맞춘다고 설명했다.

### 1.5 VLM 복습 (4): ViT (p6)

![p6 Vision Transformer (ViT) 구조](figures/11_p06.png)

(슬라이드 이미지) 원 논문의 ViT 그림이다. 이미지를 9개 조각으로 자르고 각 조각을 `Linear Projection of Flattened Patches`(펼쳐서 선형 투영)로 벡터로 만들고 위치 임베딩과 맨 앞의 `[class]` 임베딩(* 표시)을 더한 뒤 `Transformer Encoder`(오른쪽: Norm → Multi-Head Attention → Norm → MLP, 잔차 연결을 L번 반복)에 넣는다. 원래는 마지막에 MLP head로 분류(Bird, Ball, Car ...)하지만 **VLM은 분류 head를 쓰지 않고 조각별 출력 벡터들을 이미지 토큰으로** 쓴다. 기초 3의 224px / 14px = 16 x 16 = 256조각은 이 그림에서 조각 수가 9에서 256으로 늘어난 것과 같다.

🎓 강의 메모: 교수는 ViT를 처음 보는 사람을 위해 "이미지를 조각으로 잘라 각각을 임베딩으로 만들어 transformer에 넣고 최종 벡터를 만든다"고 짧게 설명하고, 분류용 head 대신 조각별 토큰을 쓸 수도 있다고 덧붙였다.

### 1.6 Robotics 도입 (p7)

![p7 Robotics: OpenVLA 프로젝트 링크](figures/11_p07.png)

(슬라이드 이미지) 거의 빈 쪽으로 `Robotics`라는 제목 아래 OpenVLA 프로젝트 주소(`https://openvla.github.io/`)만 있다. 주제 전환용 쪽이다. 교수는 이 쪽에서 OpenVLA를 이렇게 소개했다: 그전에도 VLA는 여러 번 나왔지만 대부분 소스를 열지 않았고, OpenVLA는 백본이 Llama 2, 비전 인코더가 DINOv2+SigLIP이며 **코드와 학습 프로젝트까지 공개**되어 이후 많은 사람이 이 분야로 들어왔다 (🎓 강의 메모, 문장은 정리). 논문은 7B 모델이며 OXE 97만 궤적으로 학습했다고 쓴다(논문, 3절 참조).

### 스스로 점검 (1절)

1. **Q.** VQA와 VLA의 입력 구조와 출력은 어떻게 다른가? **A.** 입력은 (이미지, 글)로 같고, 출력이 글(VQA)에서 행동 숫자(VLA)로 바뀐다.
2. **Q.** p4의 세 가지 설계 선택은? **A.** 시각 토큰 수, 주입 위치(입력 이어 붙임 vs cross-attention), 무엇을 freeze할지.
3. **Q.** VLM의 `de-Tokenizer`는 VLA에서 어떻게 되는가? **A.** 행동 토큰을 연속 행동 숫자로 바꾸는 `Action De-Tokenizer`가 된다(OpenVLA).
4. **Q.** ViT가 VLM에서 쓰이는 방식이 원래 ViT와 다른 점은? **A.** 분류 head 대신 조각별 출력을 이미지 토큰으로 쓴다.

---

## 2. 문제 설정: Vision-based Robot Action Planning (슬라이드 p8-p11)

### 2.1 이 강의 전체를 꿰는 질문 (p8)

![p8 Vision-based Robot Action Planning: 시각 정보가 어디까지 도움을 줄 수 있는가](figures/11_p08.png)

(슬라이드) 제목은 `Vision-based Robot Action Planning`, 질문은 다음이다: "Action planning 문제에서, visual information이 **어디까지** 도움을 줄 수 있는가?" 이 질문은 p17(WAM), p24-p25(Fast-WAM)에서 **같은 문장으로 반복**된다. 이 장의 줄거리가 이 한 질문이다.

| 위치 | 질문에 대한 답 |
|---|---|
| VLA (p12-p16) | 시각 정보는 **입력**으로만 쓴다 (관측 이미지를 읽어 행동 낸다) |
| WAM (p17-p23) | 시각 정보를 **출력**으로도 만든다: 미래 관측과 행동을 함께 생성하는 것이 더 도움이 된다 |
| Fast-WAM (p24-p34) | 미래를 실제로 그릴 필요는 없다. **학습 때 그릴 능력만 갖추면** 충분하다 |
| ImageWAM (p35-p36) | 영상 대신 **이미지 한 장(편집 결과)**의 prior로 충분하다 |

(슬라이드 + 필자 정리) "planning"은 먼 미래까지의 계획이 아니라 "지금 관측에서 다음 행동 열을 정하는 것"에 가까운 말로 쓰였다 (슬라이드 p9-p10의 그림이 `Observation + Text → Action chunk`; 추정).

### 2.2 입력: 다중 시점 관측 + 글 지시 (p9)

![p9 Robot action Planning: Observation (image) + Text → Action](figures/11_p09.png)

(슬라이드 이미지) 제목의 빨간 글씨가 이 쪽의 강조 대상이다: **Observation (image) + Text → Action**. 왼쪽에 `Multi view Observation` 라벨 아래 View 1, 2, 3의 이미지(첫째는 책상 위 옷감과 팔, 둘째와 셋째는 손목에서 본 옷감), 아래에 작업 지시 `"fold shirt"`(Action task (Text)), 가운데 `Action Planner` 상자로 화살표가 들어간다. 이 쪽에서는 아직 출력이 없다.

기초 1에서 본 것처럼 **여러 카메라**를 쓰는 이유는 한 카메라로는 가려지는 부분(손에 가려진 옷감)이 다른 카메라에는 보이기 때문이다. 교수는 관측이 논문마다 단일 시점이거나 다중 시점일 수 있다고 말했다 (🎓 강의 메모).

### 2.3 출력: 행동 chunk (p10)

![p10 Action chunk: a_t, a_{t+1}, ..., a_{t+H}](figures/11_p10.png)

(슬라이드 이미지) p9에 오른쪽 출력이 추가된다: `Action chunk`, $a_t\ a_{t+1}\ \dots\ a_{t+H}$. 기초 5의 설명대로 한 번에 $H+1$개의 행동을 낸다. 각 $a$는 관절 목표 각도 등의 숫자 벡터다. 교수는 이를 "관절을 얼마만큼 돌리고, 그다음 얼마만큼 돌리고" 식으로 설명했다 (🎓 강의 메모).

슬라이드 그림의 $H$는 논문마다 다르다. pi0는 $H=50$, Fast-WAM은 $h=32$다 (논문).

### 2.4 핵심 질문: Action Planner를 어떻게 만들 것인가 (p11)

![p11 Action Planner를 어떻게 만들 것인가](figures/11_p11.png)

(슬라이드 이미지) p10 그림 위에 질문이 하나 더 붙는다: "Q) Action Planner를 어떻게 만들것인가?" 이후 p12부터는 이 상자(Action Planner)의 **내부를 바꿔 가며** 답을 제시한다. 슬라이드 제목이 이를 요약한다: `Robot action: VLA → WAM → Fast WAM`.

교수는 만드는 방법이 두 갈래라고 했다. 첫째 **VLM 자체를 action planner로 fine-tuning**(OpenVLA), 둘째 **VLM에 action expert(generator)를 추가**(pi0). 그리고 비디오·월드 모델이 좋으니 그것으로 액션 모델을 만들자는 흐름이 WAM이다 (🎓 강의 메모, 문장은 정리).

### 2.5 로봇이 잘한다는 인상에 대한 조심 (강의)

교수는 이 부분에서 일종의 "밑밥"을 깔았다. 영상으로 보면 로봇이 빨래를 잘 개는 것 같지만 그것이 로봇이 이미 잘 된다는 뜻은 아니며, 오늘 수업에서 "VLA가 이만큼 잘 돼요"라고 말하는 것이 오해를 부를까 봐 미리 말해 둔다는 취지다 (🎓 강의 메모). 이 장의 종합(열린 문제)에서 구체적으로 다룬다.

### 스스로 점검 (2절)

1. **Q.** p8의 질문을 한 문장으로? **A.** 행동 계획에서 시각 정보가 입력으로서 도울 수 있는 한계는 어디까지인가.
2. **Q.** 입력은 정확히 무엇 무엇인가? **A.** 여러 시점의 관측 이미지와 글 지시(+ 모델에 따라 로봇 상태).
3. **Q.** 출력이 행동 하나가 아니라 chunk인 이유는? **A.** 결정 횟수를 줄이고 느린 모델 추론을 숨기기 위해(기초 5).
4. **Q.** p11 이후 슬라이드가 공통으로 바꾸는 것은? **A.** `Action Planner` 상자의 내부 구조.

---
