# 04. Video models are zero-shot learners and reasoners / GenCeption (v2)

- 슬라이드: Week4/GenCeption.pdf (26p, 발표자 Kyungmook Choi). 논문 2편: (1) Google DeepMind, "Video models are zero-shot learners and reasoners" (arXiv 2025.09.24, Veo 3), (2) Google DeepMind, "GenCeption: Video Generation Models are General-Purpose Vision Learners" (슬라이드 표기: ECCV 2026).
- 녹취: Week5 녹취(28분 56초 중 25:32까지가 본강의, 25:37 이후는 잡담). 교수 출장으로 **대학원생 대리 발표**였고, 녹취는 발표 중간(문장 중간)부터 시작하며 슬라이드는 녹취 시점에 없었다(퀴즈 주차). 슬라이드 p.1~2 일부 설명은 녹취에 없다. 녹취는 CLOVA 자동 인식이라 오인식이 많다(예: "체인오브 소프트"=Chain-of-Thought, "베오 3"=Veo 3, "젠셉션"=GenCeption, "원 2.1"=Wan 2.1).
- 표기: 무태그 = 슬라이드/녹취에 있는 내용. (일) = 일반 지식(필자 보충). (필자 추정) = 필자의 해석. (전사 불명) = 녹취가 깨져서 확인 불가. 이미지의 수치를 눈으로 읽은 것은 "근사"로 표시한다.
- 이 덱은 교수가 아니라 대학원생 발표다. 따라서 "교수 시험 힌트"는 녹취에 없다. 마지막 절은 슬라이드 강조 구조만 정리한 것이며 출제 예측이 아니다.
- 그림 경로: `figures/04_pXX_hi.png`는 이번 v2에서 PDF를 160dpi 안팎으로 다시 렌더한 고해상도 슬라이드다.

### 읽기 전에: 이 덱을 이해하는 데 필요한 최소 배경 (일)
| 용어 | 한 줄 설명 |
|---|---|
| 비디오 생성 모델 | 텍스트(또는 이미지)를 입력받아 수 초짜리 영상을 만들어내는 신경망. 이 덱의 Veo 3, Wan 2.1이 해당 |
| DiT (Diffusion Transformer) | 노이즈에서 점점 깨끗한 결과를 만들어가는 diffusion 방식을 Transformer로 구현한 구조(03장 참조) |
| VAE encoder/decoder | 영상을 작은 "latent 토큰" 격자로 압축(encoder), 다시 영상으로 복원(decoder)하는 부품. 03장의 3D causal VAE 참조 |
| zero-shot | 해당 일(task)을 위한 추가 학습 없이, 입력 설명만으로 수행 |
| fine-tuning / post-training | 이미 학습된 모델을 소량의 새 데이터로 추가 학습 |
| depth / normal / segmentation | 각각 픽셀마다 "카메라까지 거리", "표면이 향한 방향", "어떤 물체에 속하는지"를 알려주는 인식(perception) 출력 |
| keypoint / camera pose | 사람 관절의 위치(점들), 카메라의 위치와 방향. 픽셀 격자가 아니라 소수의 숫자로 표현되는 출력 |

---

## 0. 한 장 요약

| 구분 | Video models are zero-shot learners and reasoners (이하 Video-zero-shot) | GenCeption |
|---|---|---|
| 역할 | 비디오 생성 모델이 무엇을 할 수 있는지 "확인" | 그 능력을 "쓸 수 있는 형태"로 만듦 |
| 방법 | prompting만, 학습 없음 (frozen Veo 3) | post-training (Wan 2.1 백본 파인튜닝) |
| 입력/출력 | 첫 프레임 이미지 + 텍스트 지시 -> 8초 비디오 (정답 = 프레임) | 비디오 + 어떤 task인지 적은 텍스트 -> 단일 forward pass로 depth/normal/mask 등 |
| 평가 | 성능보다 "가능한 task의 폭", success rate | SOTA 전문가 모델과 비교, data efficiency |
| 결론 | zero-shot으로 많은 시공간 문제 가능, 단 task-specific 모델 대체 불가 | 하나의 feed-forward 구조로 task-specific 모델 대체 가능 (단 한계 있음) |

공통 주장 (p.25): 비디오 생성 모델은 단순히 픽셀을 만드는 모델이 아니라 world를 학습한 general-purpose vision learner다.

**이 덱의 줄거리를 한 문단으로.** (1) 글(NLP)에서는 "텍스트 넣고 텍스트 받기"라는 단일 인터페이스로 모든 일을 하는데, 비전은 일마다 모델이 따로다. (2) 비디오 생성 모델이 시공간 지식과 언어 정렬과 확장성을 모두 갖췄으니 비전의 범용 모델 후보다. (3) 1편은 학습 없이 프롬프트만으로 어디까지 되는지 본다: 꽤 많이 되지만 들쭉날쭉하고 정밀 출력은 못한다. (4) 2편은 그 한계를 파인튜닝으로 메운다: 한 번의 forward로 depth, normal, mask 등을 내게 만들어 전문가 모델급 성능을 낸다. (5) 발표자는 비용과 RGB 출력의 한계 때문에 "범용 인터페이스"로는 아직 부족하다고 평가한다.

---

## 1. 배경: NLP는 통일, CV는 아직 분리 (p.2-4)

### 1.1 NLP는 objective와 interface를 함께 통일했다 (p.2)
슬라이드 구조:
- Objective: next-token prediction, 재사용 가능한 language prior
- Model: 하나의 공유 backbone, task transfer
- Interface: prompt/instruction, 일관된 사용 패턴
- 결론 문장: "NLP는 objective와 interface를 함께 통일했다. 하나의 objective로 학습한 하나의 model을 같은 interface로 다양한 task에 사용한다."

녹취 (00:00): "GPT 써보셨으면 아시겠지만 프롬프트를 입력하고 ... 입력과 똑같은 형식의 아웃풋이 나오게 되는데 ... 텍스트를 집어넣고 텍스트가 나온다. 이게 좀 단순한 구조".

**쉬운 정의.**
- objective(학습 목표): 모델이 학습 중 무엇을 맞히려 하는가. LLM은 "다음 토큰 맞히기" 하나뿐이다.
- interface(사용 방식): 사람이 모델에 일을 시키는 방법. LLM은 "프롬프트(글)를 넣고 글을 받는다" 하나뿐이다.

**왜 중요한가(풀려는 문제).** 입력과 출력이 같은 형식(텍스트)이므로 번역, 요약, 질의응답이 모두 "글 -> 글"이다. 일이 바뀌어도 모델, 손실, 사용법을 바꿀 필요가 없다. 이 "통일"이 foundation model(하나로 여러 일에 쓰는 기반 모델)의 조건이라는 것이 이 덱 전체의 문제의식이다.

**작은 예(일).** 하나의 LLM에게 "다음 글을 영어로 번역해" 또는 "다음 글을 세 줄로 요약해"라고 쓰기만 하면 된다. 모델 가중치도, 학습 손실도, 호출 방식도 그대로다. 바뀐 것은 프롬프트의 문장뿐이다.

### 1.2 CV는 아직 task-specific (p.3)
- Segment Anything(SAM), Depth Anything, YOLO 등 "모두 specialized backbone + head + loss를 사용한다."
- 녹취 (00:48): "이런 모듈들 대부분 다 이 태스크마다 별도의 백본 혹은 아니면 별도의 헤드를 가지고 있고 얘네들 이제 학습할 때도 별도의 로스를 사용합니다."

용어(일): backbone = 영상에서 특징을 뽑는 몸통 신경망, head = 몸통 위에 붙여 그 일의 출력 형태(마스크, 거리값, 박스 좌표)를 만드는 작은 출력층, loss = 정답과 얼마나 다른지 재는 학습 신호.

| 항목 | NLP | CV (기존) |
|---|---|---|
| 모델 | 통합 foundation model | task별 모델 (SAM, Depth Anything, YOLO) |
| 백본 | 공유 | task별 |
| 헤드 | (없음/단순) | task별 head |
| 손실 | next-token 하나 | task별 loss |
| 사용법 | prompt | 모델마다 다름 |

**흔한 오해.** "CV에도 foundation model이 이미 있지 않은가?" -> SAM, Depth Anything은 각자의 영역에서는 매우 범용적이지만, 서로 다른 모델이고 서로 다른 출력 형식을 가진다. 이 덱이 문제 삼는 것은 "하나의 모델 + 하나의 loss + 하나의 사용법"이 아직 없다는 점이다.

### 1.3 범용 visual foundation model의 3요건 (p.4)
녹취 (01:27): 저자들이 생각하는 범용 비디오 파운데이션 모델의 조건.
1. Spatio-temporal / world priors: geometry(형태), motion(움직임), interaction(상호작용)에 대한 사전 지식.
2. Vision-language alignment: 자연어 지시를 그대로 따를 것 (instruction following).
3. Scalability: data/model scalability, broad distribution(다양한 분포에서 사용 가능).
-> 세 가지를 만족하는 후보 = Video Generation model (슬라이드 화살표; 녹취 "그래서 그럼 이 세 가지를 만족하는 모델이 뭐가 있을까 했을 때 비디오 생성 모델이다").

왜 비디오 생성 모델인가 (슬라이드/녹취 근거를 풀어쓴 것, 필자 해설): 텍스트 조건으로 대규모 비디오를 학습하므로 (1) 움직임/기하/상호작용이 prior로 들어가고, (2) 텍스트 조건 때문에 언어 정렬이 되어 있고, (3) 인터넷 규모 데이터로 스케일 가능하다.

**스스로 점검 1**
- Q1. NLP가 "objective와 interface 둘 다" 통일했다는 말은 구체적으로 무엇을 뜻하는가? A. 학습 목표가 next-token 하나이고, 사용 방식이 prompt 하나라는 뜻. 둘 중 하나만 통일(예: 목표만 같고 출력 형식이 다름)이면 부족하다는 것이 이 덱의 시각이다.
- Q2. 3요건을 외우는 가장 쉬운 방법은? A. "무엇을 아는가(시공간 prior), 말을 알아듣는가(언어 정렬), 키울 수 있는가(스케일)".
- Q3. 3요건을 만족하는 후보로 왜 이미지 생성 모델이 아니라 비디오 생성 모델을 꼽는가? A. 슬라이드/녹취에 명시된 근거는 요건 1의 "시공간(spatio-temporal)"이다. 움직임을 담으려면 시간 축이 있는 모델이 필요하다. (정확한 비교 논증은 녹취에 없음)

---

## 2. 두 논문의 역할 구분 (p.5-6)

- 공통 가정: "Large-scale text-to-video generation learns reusable spatio-temporal visual priors."
- Video-zero-shot: zero-shot emergence, prompting only -> "Video model의 visual prior의 능력 확인".
- GenCeption: structured reuse, post-training -> "visual prior의 능력을 활용 가능한 형태로 만들기".

녹취 (02:30): 첫 논문은 "검증" 논문, 둘째 논문은 "위에서 찾은 비디오 모델이 이런 능력이 있구나를 찾았으니까 얘를 더 잘 쓸 수 있게끔 활용 가능한 형태로 만드는" 논문. 약칭 "비디오 제로샷"으로 부르겠다고 발표자가 정함.

비유(필자): 1편은 "이 재료로 뭘 만들 수 있나 시식해 보기", 2편은 "그 재료로 실제 판매용 요리 만들기". 

| | Video-zero-shot (논문 1) | GenCeption (논문 2) |
|---|---|---|
| 질문 | 비디오 모델은 학습 없이 뭘 할 수 있나? | 그 능력을 실전 성능으로 끌어낼 수 있나? |
| 모델 가중치 | 고정(frozen), 바꾸지 않음 | 파인튜닝으로 바꿈 |
| 입력 조작 | 프롬프트 문장을 정교하게 씀 | 프롬프트는 "어떤 task인지" 알리는 정도(p.16 도식) |
| 출력 읽는 법 | 생성된 프레임을 사람이 정답으로 해석 | 한 번의 forward로 정해진 출력 |
| 쓰는 모델 | Veo 3 (Google DeepMind, 비공개 서비스 모델; 일) | Wan 2.1 (공개 모델; 일) |

(주) 두 논문 모두 DeepMind 소속이고 "같은 기관이라 Veo 3를 사용"했다는 것이 녹취 03:48의 설명이다. GenCeption이 Wan 2.1을 쓴 것은 슬라이드(p.21-22)와 녹취(17:19, 18:04)에 근거한다.

---

## 3. 논문 1: Video models are zero-shot learners and reasoners (p.6-13)

### 3.1 설정 (p.7)

![Veo 3 zero-shot: 첫 프레임 + 텍스트 -> 8초 비디오 (슬라이드 p.7)](figures/04_p07_hi.png)

**블록별 해설 (슬라이드에서 읽은 내용)**
1. 왼쪽 위 "Input image (first frame)": 도로에 주차된 자동차 사진. 이 이미지가 생성될 영상의 **첫 프레임**이 된다.
2. 왼쪽 아래 "Task prompt (text instruction)": 예) "All edges in this image become more salient by transforming into black outlines. Then, all objects fade away [...]".
3. 가운데 "Veo 3 generative model": 두 입력을 받아 영상을 만든다. 내부 구조는 이 슬라이드에 없다 (확인 불가).
4. 오른쪽 "8-second video (answer as frames)": 사진이 점점 흐려지면서 윤곽선만 남은 선화로 바뀌는 프레임들. 이 프레임을 정답으로 읽는다.
5. 아래 세 줄: No fine-tuning / No task-specific head / **Just prompt the video model.**
6. shape: 슬라이드에 텐서 shape 표기 없음 (확인 불가). 길이는 "8초"만 표기.

**데이터 흐름 순서**: 이미지 + 텍스트 -> Veo 3 -> (원본 -> 점점 흐려짐 -> 윤곽선만 남음) 8초 영상 -> 마지막 부근 프레임을 "엣지 맵 정답"으로 사용.

녹취 예시 (03:48): 자동차 사진에서 엣지 디텍션을 하려면 보통 별도 엣지 모델에 넣어야 하지만, 여기서는 이미지와 "차의 테두리에 강조하는 선을 그어 달라"는 프롬프트를 넣으면 비디오 생성 과정에서 엣지가 드러난다.

**왜 "비디오"가 task solver가 되는가 (일):** 첫 프레임을 조건으로 하는 image-to-video 생성은 "초기 상태 -> 지시에 따라 변하는 상태 시퀀스"이므로, 그 시퀀스의 한 프레임(주로 마지막)을 답으로 해석하면 편집/분할/경로 찾기 등을 모두 "상태 변환"으로 표현할 수 있다.

**LLM prompting과 닮은 점.** LLM에게 "번역해"라고 쓰면 번역이 나오듯, 비디오 모델에게 "윤곽선만 남겨"라고 쓰면 윤곽선 영상이 나온다. 모델이 이 일을 하도록 학습된 것이 아니다(zero-shot emergence, p.5).

**흔한 오해.** "엣지 검출용 출력 head가 숨어 있나?" -> 슬라이드는 head를 쓰지 않는다고 명시(No task-specific head). 답은 순전히 "생성된 이미지 프레임"이다.

### 3.2 능력 계층 Hierarchy of Visual Capabilities (p.8)

![능력 계층 (슬라이드 p.8)](../textbook/figures/04_p08.png)

그림은 4개 띠(Perception, Modeling, Manipulation, Reasoning)이고 각 띠에 샘플 2개씩: Perception = superresolution, conjunctive search / binding problem; Modeling = buoyancy(부력), memory of world states; Manipulation = 3D-aware reposing, jar opening; Reasoning = robot navigation, rule extrapolation.

| 계층 | task 예 | 슬라이드 메모 |
|---|---|---|
| Perception | segmentation, edge, keypoint | 시각 정보 이해 |
| Modeling | 물리 법칙, world state | |
| Manipulation | editing, reposing, tool use simulation | 슬라이드 p.8 하단에서는 이 칸 제목이 "Perception"으로 오기(그림의 띠는 Manipulation). p.11은 "Manipulation" |
| Reasoning | maze, navigation, symmetry, rule extrapolation | 시공간에 걸친 연속적인 문제 |

강조 문구 (p.8): "성능보다는 다양한 zero-shot tasks가 가능한 게 중요 -> success rate를 측정". 녹취 (05:13): "성능이 얼마큼 나왔다 이런 걸 보여주기보다는 그냥 이런 것도 할 수 있어요를 보여주고 있고요."

**읽는 법(필자 추정).** 아래로 갈수록 "추상적이고 어려운" 이해로 볼 수 있다: 알아보기 -> 세계의 움직임 예측 -> 물체 바꾸기 -> 규칙 추론. (난이도 순서라는 설명은 슬라이드/녹취에 없음)

### 3.3 Perception: 편차가 크다 (p.9)

![Perception: 엣지 0.92 vs 분할 0.33 (슬라이드 p.9)](figures/04_p09_hi.png)

슬라이드 읽기:
- 위: Edge detection (논문 Figure 10). 앵무새 사진 -> 점점 흐려지는 중간 프레임 -> 선화. 프롬프트 "All edges in this image become more salient by transforming into black outlines. Then, all objects fade away, with just the edges remaining on a white background. Static camera perspective, no zoom or pan." **Success rate: 0.92**.
- 아래: Segmentation (논문 Figure 11). 앵무새와 원숭이를 각각 다른 단색으로: "Create an animation of instance segmentation being performed on this photograph: each distinct entity is overlaid in a different flat color [...]". **Success rate: 0.33**.
- 빨간 글씨(발표자 메모): success rate = 12번 반복해서 성공률.
- 오른쪽 화살표: 간단한 task에서 높음(0.92) / high semantic을 요구하는 task에서 낮음(0.33).

**정의.** success rate = 같은 프롬프트로 12회 생성하여 정답으로 판정된 비율.

구체 계산 예 (슬라이드 값에서 역산, 반올림 가능성이 있어 근사):
- 0.92 x 12 = 11.04 -> 약 11/12 (11/12 = 0.917).
- 0.33 x 12 = 3.96 -> 약 4/12 (4/12 = 0.333).
- 즉 엣지는 12번 중 약 11번, 분할은 약 4번 성공.
- 주의: 12회라는 값은 슬라이드 빨간 글씨에 있고, 논문이 모든 task에 같은 횟수를 쓰는지는 확인 불가.

**통계적 감각 (일, 필자 계산).** 12번 시행에서 성공률 0.33의 표준오차는 sqrt(0.33 x 0.67 / 12) = 0.136(약 +-14%p), 0.92는 sqrt(0.92 x 0.08 / 12) = 0.078이다. "0.92 vs 0.33"의 큰 차이는 의미 있지만 0.33 vs 0.5 같은 작은 차이는 12회로는 구분이 어렵다. 슬라이드에 없는 일반 통계 계산이다.

왜 편차가 큰가 (녹취 06:05): 엣지는 비교적 단순한 task이고, semantic segmentation은 배경을 제외하고 대상만 단색으로 칠해야 해서 "high semantic을 요구하는 task"라서 낮다. (발표자 해석이며 논문 본문 설명은 확인 불가)

### 3.4 Modeling과 Manipulation (p.10-11)

![Modeling: 강체(꽃병)와 연체(스카프) (슬라이드 p.10)](figures/04_p10_hi.png)

- Modeling (논문 Figure 22 "Physics body transform"): 위 줄 rigid body = "A person picks up the vase and puts it back on the table in a sideways orientation"; Success rate **1.0**. 아래 줄 soft body = "A person drapes a thin silk scarf over the vase"; Success rate **0.67**. 해석: "Rigid object와 soft material에 다른 변화를 생성 -> dynamics에 대한 prior가 있다." (녹취 06:05: 다양한 물성을 반영하는 것이 "신기했다")
- 강체가 연체보다 성공률이 높다(1.0 vs 0.67). 이유는 슬라이드에 없음 (필자 추정: 천의 변형이 더 복잡).

![Manipulation: 스타일 전환 0.75, 컬러화 0.08 (슬라이드 p.11)](figures/04_p11_hi.png)

- Manipulation: 같은 interface로 다양한 editing task 가능. 한계: "원하는 attribute만 안정적으로 바꾸기는 어렵다."
- 슬라이드 수치: Style transfer(Hundertwasser 화풍) **0.75**; **Colorization(흑백 -> 컬러) 0.08**. 녹취 07:40-07:59: 스타일화/스타일 트랜스퍼/컬러화가 되는 것을 보이지만 "꼭 다 잘 된다는 게 아니라 여기서 컬러라이제이션에서 ... 일부만 바꾸고 싶은데 그게 잘 안 된다든지" 하는 문제가 있다.
- (v1은 컬러화를 "잘 되는" 예처럼 서술했으나 슬라이드 수치는 0.08이므로 v2에서 바로잡았다.)

| 계층 | 슬라이드의 대표 수치 | 읽는 법 |
|---|---|---|
| Perception: edge | 0.92 | 쉬운 task는 잘 된다 |
| Perception: segmentation | 0.33 | 의미 구분이 필요하면 낮다 |
| Modeling: rigid | 1.0 | 강체의 움직임은 안정적 |
| Modeling: soft | 0.67 | 연체는 더 어렵다 |
| Manipulation: style transfer | 0.75 | 전체를 바꾸는 편집은 비교적 됨 |
| Manipulation: colorization | 0.08 | 같은 "편집"이어도 거의 실패 |

같은 계층 안에서도 0.08~0.92까지 넓게 퍼지므로 계층 이름만으로 성능을 예측할 수 없다.

### 3.5 Reasoning과 Chain-of-Frames (p.12)

![Reasoning (Chain-of-Frames): CoT 도식과 미로 pass@k 그래프 (슬라이드 p.12)](figures/04_p12_hi.png)

핵심 주장: LLM의 Chain-of-Thought(CoT)처럼, 비디오 모델은 프레임을 순차적으로 생성(CoF)하며 시공간적 추론을 수행한다. 특히 reasoning task에서 image model보다 좋다.

**쉬운 정의.** CoT = 답만 쓰지 않고 풀이 과정을 단계별로 글로 쓰게 하면 정확도가 오르는 기법. CoF = 풀이 과정이 "글 토큰"이 아니라 "프레임 순서"로 나타나는 것.

**왼쪽 그림 정확한 해설.** CoT 논문의 그림이다.
- 위 칸 "Model Input": 예시 풀이(few-shot)는 **Roger의 테니스공 문제**(공 5개 + 캔 2개 x 3개). 표준 프롬프팅의 예시 답은 "The answer is 11.", CoT 프롬프팅의 예시 답은 "... 2 cans of 3 tennis balls each is 6 tennis balls. 5 + 6 = 11. The answer is 11."
- 그 아래 **실제로 풀어야 할 질문은 cafeteria 사과 문제**: 사과 23개, 20개 사용, 6개 추가. 정답 23 - 20 + 6 = 9.
- "Model Output": 표준 프롬프팅은 "The answer is 27"(오답), CoT 프롬프팅은 "... 23 - 20 = 3 ... 3 + 6 = 9. The answer is 9"(정답).
- 즉 "5 + 6 = 11"은 예시 풀이(Roger)의 일부이고, 9와 27은 사과 문제에 대한 모델 출력이다. 서로 다른 문제다.

CoT 설명 (녹취 08:11, 발표자의 비유; 슬라이드 그림에는 없음): 26+35를 풀 때 6+5=11, 올림 1, 2+3+1=6 식으로 순차적으로 생각한다. LLM은 입출력이 모두 텍스트라 한 단계의 답이 다음 단계의 입력이 된다. 이미지 모델은 이게 안 되지만 비디오 모델은 프레임을 순차 생성하면서 비슷하게 시공간 추론을 할 수 있을 것이라고 저자들이 생각했다. (검산: 26+35 = 61. 녹취의 "101 해서 10 위에 올리고"는 오인식.)

**Maze 실험 (슬라이드 p.12, 논문 Figure 7)**
- 위 네 그림: 5x5, 7x7, 9x9 grid, irregular(불규칙). 흰 길이 통로, 시작은 빨간 원, 목표는 초록 원.
- 프롬프트: "[...] The red circle slides smoothly along the white path, stopping perfectly on the green circle [...]".
- 아래 네 그래프: x축 k(1~10), y축 Pass@k %. 범례 5종: Veo 3, Veo 2, Nano Banana(이미지 모델), Gemini 2.5 Pro I2T(미로를 이미지로), Gemini 2.5 Pro T2T(ASCII 텍스트로).
- 그래프 끝(k=10)의 라벨을 읽은 값:

| 미로 | Veo 3 | Veo 2 | Nano Banana | Gemini I2T | Gemini T2T |
|---|---|---|---|---|---|
| 5x5 | 78 | 14 | 74 | 16 | 92 |
| 7x7 | 38 | 2 | 40 | 8 | 72 |
| 9x9 | 12 | 2 | 22 | 8 | 곡선 안 보임(확인 불가) |
| irregular | 75 | 0 | 0 | 0 | 표시 없음(확인 불가) |

- 캡션 요지: Veo 2는 작은 미로도 잘 못 푼다(생성 초반 불법 이동). Veo 3는 훨씬 낫고 "multiple attempts"의 이득을 본다.

정직한 해석: 정사각 grid에서는 Nano Banana가 Veo 3와 비슷하거나 높은 구간이 있고(7x7: 40 vs 38, 9x9: 22 vs 12), Gemini의 ASCII 텍스트 입력은 5x5, 7x7에서 훨씬 높다. 비디오 모델이 확실히 앞서는 곳은 irregular 미로(75 vs 0)다. 녹취는 "확실히 비디오 모델에서 좀 더 ... 시공간적 추론이 요구되는 문제들을 좀 더 잘 풀 수 있다"고만 말한다. "image model보다 좋다"는 문구는 irregular에서 증거가 가장 강하다고 이해하는 것이 정확하다. (왜 irregular에서만 크게 앞서는지는 확인 불가. 필자 추정: 불규칙 경로는 연속적 이동 과정이 필요해서일 수 있음.)

### 3.6 Pass@k와 success rate 다시 정리 (일, 계산 검증)

Pass@k: k번 시도 중 한 번이라도 성공하면 성공으로 센 비율.
- 독립 시행이면 pass@k = 1 - (1 - p)^k.
- p = 0.2: pass@1 = 0.20, pass@5 = 1 - 0.8^5 = 0.672, pass@10 = 1 - 0.8^10 = 0.893.
- p = 0.33(분할): pass@5 = 0.865, pass@10 = 0.982. 한 번 성공률이 낮아도 여러 번 뽑아 하나라도 맞으면 되는 설정이면 훨씬 높아 보인다.
- 실제 시도들은 독립이 아닐 수 있어 위 식은 근사다(같은 실수를 반복하면 식보다 느리게 오른다).
- success rate(p.9)와 pass@k는 다르다. 같은 모델이라도 pass@10은 success rate 이상이다.

| 구분 | success rate (p.9) | Pass@k (p.12) |
|---|---|---|
| 질문 | 한 번 뽑았을 때 맞을 확률 | k번 뽑아 하나라도 맞을 확률 |
| 값의 성격 | 평균 | "가장 좋은 것 선택"에 가까움 |
| k=1이면 | - | success rate와 같아진다 |

### 3.7 Veo 3의 능력과 한계 요약 (p.13)

![Veo 3의 zero-shot 능력 막대그래프 (슬라이드 p.13)](figures/04_p13_hi.png)

그림 읽기: 4계층 색 띠 아래에 task별 success rate 막대(0~1)가 계층 안에서 **높은 순으로 정렬**되어 있다. x축 라벨에서 읽은 task 일부: Perception = Blind deblurring/denoising, Dalmatian illusion, Shape cue-conflict, Rorschach blots, Edge detection, Low-light enhancing, Super-resolution, Conjunctive search, Keypoint localization, Segmentation; Modeling = Rigid bodies, Material optics, Buoyancy, Object packing, Soft bodies, Visual Jenga, Air resistance 등; Manipulation = Inpainting, Outpainting, Editing with doodles, Novel view synthesis, Background removal, Reposing, Style transfer, Colorization 등; Reasoning = Sequence: arrows/squares/circles, Sudoku, Robot navigation, Water puzzle, Connecting colors, Spatial reasoning, Tree BFS, Graph traversal, Sorting numbers, Tool use, Rule extrapolation 등(글씨가 작아 일부 판독 흐림). 모든 계층에서 1.0에 가까운 막대부터 0에 가까운 막대까지 넓게 퍼진다. Segmentation은 Perception의 맨 오른쪽(약 0.33)이다.

가능 (슬라이드): 하나의 frozen model로 다양한 tasks 해결 / prompting으로 task specification.

한계 (슬라이드, 녹취 09:36):
1. 어느 프레임을 최종 output으로 써야 하는가? 마지막 프레임이 항상 정답이 아니고 중간 프레임이 더 좋을 수도 있다.
2. Native mask / depth / coordinate output 불가 (정확한 수치가 필요한 task).
3. task-specific model을 대체할 수 없다 (성능 하락).

**GenCeption으로 이어지는 이유(필자 해설).** 한계 1 = 정해진 출력 지점 없음, 2 = 출력이 RGB 영상뿐, 3 = 정밀도 부족. GenCeption은 이 셋을 하나씩 겨냥한다(6.1 표).

**스스로 점검 2**
- Q1. Veo 3 실험에서 "정답"은 어떻게 읽는가? A. 생성된 8초 영상의 프레임(주로 마지막 쪽)을 정답으로 해석.
- Q2. 엣지 0.92, 분할 0.33은 12회 중 몇 번? A. 약 11/12, 약 4/12.
- Q3. p.10-11에서 성공률이 가장 낮은 사례는? A. Colorization 0.08.
- Q4. CoT 그림의 27과 9는? A. 둘 다 사과 문제의 모델 출력(27 오답 표준, 9 정답 CoT). Roger(답 11)는 예시 풀이.
- Q5. Maze에서 비디오 모델이 확실히 앞선 곳은? A. irregular(75 vs 0).
- Q6. p=0.2일 때 pass@5는? A. 0.672.

---

## 4. 논문 2: GenCeption (p.14-26)

### 4.1 동기와 선행 연구 VisionBanana (p.14-15)
- p.14는 제목 슬라이드: "GenCeption: Video Generation Models are General-Purpose Vision Learners - Google Deepmind [ECCV 2026]", 부제 "실제 Task에 효과적으로 적용하기".
- 목표 (녹취 11:09): 그 능력을 실제 task에 쓸 정도의 성능으로 효과적으로 적용하는 방법을 검증.

![이전 논문 VisionBanana (슬라이드 p.15)](figures/04_p15_hi.png)

**p.15 블록별 해설**
1. 맨 위 점선 상자 3개(입력 프롬프트): "An image of a cat." (텍스트 -> 이미지), "Change the weather to rainstorm" + 사진 (편집), "Generate a segmentation / depth / surface normal / ... visualization of this image, using the following color map..." + 사진 (인식 task를 이미지 생성으로 표현).
2. 가운데 "Vision Banana": 위 입력을 모두 받는 하나의 모델 (이미지 생성기 파인튜닝; 녹취: Nano Banana 기반).
3. 아래 출력 7개: Text-to-Image, Image Editing(일반 생성 능력 유지), Semantic / Instance / Referring Expression Segmentation, Depth Estimation, Surface Normal Estimation. 캡션: 생성 이미지가 정해진 시각화 규칙을 따르므로 다시 인식 결과(숫자)로 복호해 표준 벤치마크로 평가할 수 있다.
4. 오른쪽 레이더 차트: RefCOCOg, ReasonSeg, Cityscapes, SA-Co/Gold, Metric Depth, Surface Normal, GenAI-Bench, ImgEdit 축에서 SAM3, Depth Anything 3, Lotus-2, Nano Banana Pro와 비교. 문구: "Vision Banana is a generalist vision model in both visual generation and understanding, surpassing or rivaling specialist models."
5. 슬라이드 문구: "image generation으로 학습된 generator가 다양한 tasks에 사용될 수 있도록 fine-tuning" / "Specialized model 대신 Unified model + unified loss (w/ specialized heads)".

핵심 아이디어(필자 설명): 정답(depth, mask)을 "색칠된 이미지"로 바꿔 두면 인식 task가 "이미지 생성"이 되어 하나의 loss로 학습할 수 있다. 실제 색상 규칙은 슬라이드에서 확인 불가.

- 녹취 (11:09-12:35): task별 별개의 백본/loss(예: segmentation은 좌표별 라벨 GT) 대신 이미지 레벨의 통합 loss만 사용. 이미지 편집 모델이 segmentation, depth도 하게 해서 SOTA급 성능이 이미 나왔다.
- 슬라이드의 "(w/ specialized heads)" 괄호는 녹취에서 설명되지 않았다 (의미 확인 불가).
- GenCeption = 이것을 비디오 모델에 적용.

### 4.2 Diffusion에서 feed-forward perception으로 (p.16) - 모델 구조 핵심

![From Diffusion to Feed-Forward Perception (슬라이드 p.16)](figures/04_p16_hi.png)

슬라이드 제목 아래: "Video DiT --fine-tuning--> single-pass perceiver".

**블록별 해설 (왼쪽에서 오른쪽)**
1. **Input Video**(고릴라 영상) -> **VAE Encoder**(눈송이 = frozen) -> **Video Tokens**(3D 격자 상자). 영상을 latent 토큰 격자로 압축.
2. **Text Prompt**("Target Task: Depth, Normal, Segmentation, Dense Pose, Camera Raymap, 2D Keypoint, 3D Keypoints ...") -> **Text Encoder**(눈송이) -> **Text Tokens**. 어떤 task 결과를 원하는지 알리는 입력(슬라이드는 task 목록 텍스트가 들어간다는 것만 보임).
3. **Learnable Tokens**(불꽃 = 학습됨): 사람이 주는 입력이 아니라 학습으로 얻는 토큰으로 sparse task 출력용.
4. 세 종류 토큰이 가운데 초록 **Pretrained DiT**(불꽃 = 파인튜닝)로 들어간다. 박스 안 "t=0", 위 "one forward pass".
5. DiT 출력 **Video Tokens** -> **VAE Decoder**(눈송이) -> **Dense Vision Tasks** 6종: Normal Video, Depth Video, Foreground Segmentation Video, Open-World Segmentation Video, DensePose Video, Camera Raymap Video.
6. DiT 출력 **Learnable Tokens** -> **MLP**(불꽃) -> **Sparse Vision Tasks** 3종: 2D Keypoints, 3D Keypoints, Camera Pose.
7. shape: 슬라이드에 수치 shape 없음(확인 불가).

범례: 눈송이 = frozen(VAE encoder/decoder, text encoder), 불꽃 = 학습 부품(DiT, learnable tokens, MLP). 아이콘 의미는 관례로 읽은 필자 해석이며 슬라이드에 범례 표기는 없다.

**텍스트 도식 (필자 정리)**
```
Input Video --VAE Enc(frozen)--> video tokens --\
Task text ---Text Enc(frozen)--> text tokens  ---+--> [Pretrained DiT, t=0, 1 pass] --+--> video tokens --VAE Dec(frozen)--> dense: normal/depth/mask... 영상
Learnable tokens (trained) ---------------------/                                      +--> learnable tokens --MLP--> sparse: keypoints/camera pose 숫자
```

**t=0의 의미.** 원래 diffusion은 노이즈에서 시작해 여러 번 반복해 깨끗하게 만든다(02-03장). 여기서는 시간 단계를 t=0 하나로 고정해 "한 번 통과"로 답을 낸다. 녹취 (12:35): 비디오 모델은 생성이 오래 걸려서 원스텝으로 단순화해 빨리 결과를 뽑게 파인튜닝했다. t=0의 구체적 의미는 슬라이드에 설명이 없어 필자 해석("단일 시점으로 한 번만 통과")이다.

**왜 필요한가 (일).** 인식 task는 입력 영상에서 정답이 거의 결정적이므로 매번 다른 영상을 상상하는 확률적 반복 샘플링이 필요 없다. 한 번 통과하면 Veo 3의 "어느 프레임이 정답?" 문제도 사라진다.

**작은 예 (필자 구성).** 사람 영상 한 클립 + task 텍스트 "Depth" -> DiT 1회 통과 -> VAE decoder가 같은 길이의 깊이 영상 출력 -> 픽셀 밝기를 거리로 읽는다. 반복 단계가 50번인 diffusion이라면 계산이 약 50배(예시 숫자, 실제 반복 수는 슬라이드에 없음).

### 4.3 Task customization: 하나의 아키텍처, 하나의 loss (p.17)

![Task customization (슬라이드 p.17)](figures/04_p17_hi.png)

- "모든 Vision task를 하나의 아키텍처, 하나의 Loss로 해결."
- 다른 representation으로 task customization: RGB / learnable token.
- Dense task는 RGB로: depth, normal, segmentation, ... / Sparse task는 token으로: 2D/3D keypoints, pose, ...
  - 이유 (녹취 13:25): 마스크/depth/coordinate처럼 정량적이고 discrete한 값이 필요한 task는 RGB 출력만으로는 안 되므로 별도 MLP로 RGB가 아닌 출력을 내게 학습.
- "Task-specific head 사용 X, but 진짜 head-free는 아님. (Tasks-specific?) sparse task를 위한 MLP decoder 추가." 이 비판은 발표자 의견(녹취 14:27 "완전 헤드 프리는 아니라고 생각합니다").
- 손실: dense 출력(normal/depth/dense pose/mask 비디오)은 이미지 레벨 loss로 학습 (녹취 13:25).

p.17 도식은 p.16과 같은 구조다. 위 줄 = frozen VAE를 지나는 RGB 경로, 아래 줄 = learnable tokens가 DiT를 지나 MLP를 거치는 token 경로.

| 구분 | Dense task | Sparse task |
|---|---|---|
| 예 | depth, normal, segmentation | 2D/3D keypoints, pose |
| 출력 표현 | RGB 비디오 | learnable token + MLP decoder |
| head | 없음 | 있음 (MLP) |
| 출력 크기 | 픽셀마다 값 | 소수의 숫자 |

**왜 sparse는 RGB로 안 되나 (일 + 필자 해설).** 17개 관절의 3D 좌표는 17 x 3 = 51개 숫자다. 이를 이미지에 그려 읽을 수는 있지만 정확한 좌표를 색으로 복원하면 부정확해지기 쉬워 숫자를 직접 내는 MLP를 붙인다. (17개는 예시 숫자)

**"하나의 loss" 읽는 법.** dense는 이미지 레벨 loss로 통일됨(녹취 13:25). sparse에서 어떤 loss를 쓰는지는 슬라이드/녹취에 없다(확인 불가).

**흔한 오해.** "GenCeption은 head가 전혀 없다" -> 아니다. p.17이 직접 "진짜 head-free는 아님"이라고 적었다.

### 4.4 Scalable synthetic data & training (p.18)

p.18은 글만 있는 슬라이드다.
- "다양한 label 한번에 있는 dataset은 만들기 어렵다."
- "blender로 만든 synthetic data만 100% 사용": 하나의 scene에서 RGB, depth, normal, mask, pose, camera label 모두 얻을 수 있다. "7500 videos 사용".
- 녹취 (15:25): "되게 적은 양". 녹취의 "750 7500개"는 오인식 정정(슬라이드 p.18과 p.21 표의 "7.5K"가 근거).

**왜 합성 데이터인가.** 실제 영상에 정답 depth, normal, 3D 관절, 카메라 포즈가 함께 붙어 있기 어렵다. Blender는 장면을 만들 때 이 값들을 이미 알고 있어 정확한 라벨이 "공짜"다 (녹취 15:25).

**작은 산술 (일).** 한 scene에서 라벨 6종을 동시에 얻는다. 7,500 x 6 = 45,000개 정답 신호 묶음(필자 산술). p.21 표의 "Videos 7.5K, Frames 0.9M"으로부터 0.9M / 7.5K = 120 프레임/비디오(필자 산술).

### 4.5 성능과 data efficiency (p.19-20)
- p.19는 "post-training" 한 단어만 있는 구분 슬라이드다. (figures/INDEX.md는 p.19를 "학습 레시피 도식"으로 설명했으나 실제 슬라이드에는 도식이 없다.)

![SOTA Generalist Capability와 Data efficiency (슬라이드 p.20)](figures/04_p20_hi.png)

**왼쪽 레이더 차트.** 축: Depth-KITTI/SINTEL(AbsRel), Normals-Hi4D/Sintel(mAE), 3D Keypoint-EMDB(MPJPE), Exp Refer Seg-Mevis/RefDavis(J&F), Fore Seg-PhotoMatte(MSE), Camera Pose-SINTEL(ATE). 진한 초록 실선 = Ours Specialist, 연한 점선 = Ours Generalist. 비교: VGGT Omega, D4RT, DepthAnything V3, Sapiens-2B, Lotus-2, DAVID-Large, Genmo, SAM3, SAM3 + VLM Agent. 부제: "데이터 덜 써서 학습해도 성능 좋다." 초록 선이 대부분 축에서 바깥쪽(좋은 쪽)이다(정규화 방식은 확인 불가).

**오른쪽 Data efficiency 그래프.** x축 unique training frames(로그), y축 AbsRel(낮을수록 좋음). 라벨에서 읽은 값(y는 근사):

| 모델 | 학습 프레임 | AbsRel (근사) |
|---|---|---|
| Ours (WAN 14B) | 1.23M | 약 0.07 |
| Ours (WAN 14B) | 0.9M | 약 0.093 (p.21 표 평균 0.093과 일치) |
| Ours (WAN 1.3B) | 1.23M | 약 0.094 |
| Ours (WAN 1.3B) | 0.9M | 약 0.124 (p.21 표 0.122와 근접) |
| Ours (VideoMAE v2 1B) | 0.9M | 약 0.154 |
| Ours (VJEPA 0.6B) | 0.9M | 약 0.281 |
| DepthAnything V3 (DINOv2 1.15B) | 200M | 약 0.095 |
| D4RT (VideoMAE v2 1B) | 86M | 약 0.081 |
| VGGT Omega (DINOv3 1B) | 600M | 약 0.067 |

(1.23M과 0.9M의 차이가 데이터를 더 쓴 것인지 다른 설정인지는 확인 불가.)

산술 (필자 계산):
- 200M / 1.23M = 약 163배 (DepthAnything V3 대 Wan 14B). 200M / 0.9M = 약 222배.
- Wan 14B(1.23M, 약 0.07)는 DepthAnything V3(200M, 약 0.095)보다 낮은 오차 (0.095/0.07 = 1.36배).
- 단 VGGT Omega(600M, 약 0.067)는 Wan 14B와 비슷하거나 약간 낮다. "항상 이긴다"가 아니라 "약 1/488의 프레임(600M/1.23M)으로 같은 수준까지 간다"가 정확하다.
- 해석: 비디오 생성 사전학습의 시공간 prior 덕분에 소량 라벨로도 적응된다(근거는 p.21-22). 다만 모델 크기, 데이터, 사전학습 방식이 섞여 "프레임 수만의 효과"를 분리하지 못한다(필자 추정).
- 녹취 (16:32): 데이터를 적게 쓰는데도 더 잘 나오는 경우가 있다. (이 구간 녹취는 문장이 끊김)

### 4.6 Backbone 비교 (p.21)

![Video generation backbone 비교 표 (슬라이드 p.21)](figures/04_p21_hi.png)

- 같은 dataset으로 backbone을 바꿔 학습: WAN backbone이 representation-learning backbone보다 낮은 depth error. Wan 2.1 backbone > V-JEPA, VideoMAE.
- 표 전체 (모든 행 Datasets=1, Videos=7.5K, Frames=0.9M):

| Method | Size | Sintel AbsRel / d1 | KITTI AbsRel / d1 | ETH3D AbsRel / d1 | Average AbsRel / d1 |
|---|---|---|---|---|---|
| V-JEPA - H | 0.6B | 0.422 / 37.3 | 0.226 / 47.5 | 0.196 / 71.8 | 0.281 / 52.2 |
| VideoMae V2 - H | 0.6B | 0.275 / 37.4 | 0.124 / 64.6 | 0.126 / 84.1 | 0.175 / 62.0 |
| VideoMae V2 - G | 1B | 0.260 / 41.4 | 0.105 / 70.2 | 0.099 / 89.3 | 0.154 / 66.9 |
| WAN 2.1 - S | 1.3B | 0.201 / 72.7 | 0.099 / 89.2 | 0.068 / 95.6 | 0.122 / 85.8 |
| WAN 2.1 - L | 14B | 0.181 / 76.8 | 0.060 / 97.1 | 0.039 / 98.2 | 0.093 / 90.7 |

- AbsRel은 낮을수록, delta1(d1)은 높을수록 좋다.
- 산술 (필자 계산): 0.281/0.093 = 3.02배, 0.154/0.093 = 1.66배. Wan 14B의 오차는 V-JEPA 대비 약 67% 낮다. Wan 1.3B(0.122)조차 VideoMAE V2-G(1B, 0.154)보다 낮다. 14B는 1.3B보다 약 24% 낮다.
- 주의 (필자 추정): 모델 크기가 달라(0.6B/1B/1.3B/14B) 크기 효과가 섞여 있다. 그래도 1.3B Wan이 1B VideoMAE보다 낫다는 점은 확인된다.
- 녹취 (17:19): V-JEPA 등은 월드 모델/semantic을 잘 담는다고 주장되지만, 이 저자들의 ablation에서는 "잘 만든 비디오 생성 백본 하나 쓰는 게 더 좋더라". (녹취는 V-JEPA를 "v제파나", VideoMAE를 "비디오 네"로 오인식)
- 의미: 인식에 유리한 것은 reconstruction/representation 학습이 아니라 생성 사전학습일 수 있다는 주장 (일 해석: 이 조건의 결과이며 일반화는 확인 불가).

### 4.7 사전학습 레이어 이전량 (p.22)

![사전학습 레이어를 더 많이 이전할수록 loss가 빨리 떨어진다 (슬라이드 p.22)](figures/04_p22_hi.png)

- 슬라이드: "video model의 pretrained layer를 더 많이 transfer할수록 학습 잘된다. -> video generation이 reusable spatio-temporal prior를 갖고 있다." (논문 Figure 9)
- 그래프: x축 Training Steps 0~2500, y축 Training Loss(로그). 범례 6개: **0**(scratch) / **8** / **16** / **24** / **32** / **40**(fully pretrained) pretrained layers.
  - 0층(scratch): loss가 높게 머물고 거의 내려가지 않는다.
  - 8층: 빠르게 내려가지만 가장 위쪽 그룹.
  - 16~40층: 더 낮게 모이며 40층이 대체로 가장 낮다. 16/24/32 사이의 차이는 겹쳐서 판독이 흐리다.
- 녹취 (18:04): Wan 2.1 백본은 전체 40개 레이어 중 일부만 가져오거나, 하나도 안 가져오고 scratch로 학습하거나, 전부 가져올 수 있다. 더 많이 가져올수록 loss가 빨리 떨어진다. (v1의 "10/20/40층 = 25/50/100%"는 슬라이드 범례와 달라 정정했다.)
- 산술: 이전 비율 = 층수/40 -> 0, 8, 16, 24, 32, 40층 = 0%, 20%, 40%, 60%, 80%, 100%.
- 논리: 이전량이 늘수록 수렴이 좋아지면 사전학습 가중치에 유용한 정보가 있다는 증거(scratch와 차이가 없다면 prior가 없다는 뜻).

**흔한 오해.** 이 그래프는 "학습 loss 감소 속도"를 보이며 최종 성능을 직접 증명하지는 않는다. 슬라이드 문구도 "학습 잘된다"이다.

**스스로 점검 3**
- Q1. t=0, one forward pass란? A. 반복 diffusion 샘플링 대신 한 번 통과시켜 답을 내도록 파인튜닝했다는 뜻.
- Q2. 눈송이(frozen)와 불꽃(학습)은? A. frozen = VAE encoder/decoder, text encoder. 학습 = Pretrained DiT, learnable tokens, MLP.
- Q3. Dense와 sparse의 출력 경로 차이? A. dense = video tokens -> VAE decoder -> RGB 영상. sparse = learnable tokens -> MLP -> 숫자.
- Q4. 합성 데이터만 쓰는 이유? A. 한 scene에서 depth, normal, mask, pose, camera label을 모두 정확히 얻을 수 있고 실사로는 갖추기 어렵다.
- Q5. p.21에서 평균 AbsRel 최저/최고? A. Wan 2.1-L 0.093 / V-JEPA-H 0.281.
- Q6. 레이어 이전 단계? A. 0, 8, 16, 24, 32, 40층.

### 4.8 Joint training은 좋을 수도 나쁠 수도 (p.23)

![Specialist-L vs Generalist-L 표 (슬라이드 p.23)](figures/04_p23_hi.png)

- Specialist-L (task별로 따로 학습) -> Generalist-L (한 번에 학습) 비교. 슬라이드 요약:
  - Depth estimation: 하락
  - Camera pose estimation: 하락
  - Foreground segmentation: 향상
  - 3D keypoint: 크게 하락
- 녹취 (19:10-19:44): 발표자 추측 = 3D keypoint는 RGB 레벨 task들과 성격이 달라 gap이 커서 크게 떨어졌을 것이다. (발표자 의견, 논문 확인 불가)

**표에서 읽을 수 있는 수치 (슬라이드 이미지; 이모지에 가려진 칸은 판독 불가).** 행: Ours-Specialist-S(WAN 2.1 1.3B), Ours-Specialist-L(14B), Ours-Generalist-L(14B). 낮을수록 좋은 지표(화살표 아래): Normals mAE, Depth AbsRel, ATE/RPE, Foreground Seg MSE, 3D Human MPJPE. 높을수록 좋은 것: Expression-Referring Seg J&F.

| 지표 | Specialist-L | Generalist-L | 방향 |
|---|---|---|---|
| Normals Sintel mAE | 29.7 | 29.3 | 낮을수록 좋음 -> 소폭 향상 |
| Normals Hi4D mAE | 10.99 | 11.47 | 소폭 하락 (+4.4%) |
| Depth Sintel AbsRel | 0.130 | 0.156 | 하락 (+20%) |
| Depth Goliath AbsRel | 0.008 | 0.011 | 하락 (+37.5%) |
| Depth KITTI / ETH3D | 0.048 / 0.037 | (이모지에 가려져 일부만 보임: 0.04x) | 판독 불가 |
| Cam. Pose Sintel ATE | 0.050 | 0.062 | 하락 (+24%) |
| Cam. Pose Sintel RPE-T | 0.018 | 0.018 | 동일 |
| Cam. Pose Sintel RPE-R | 0.464 | 0.485 | 하락 (+4.5%) |
| Foreground Seg (V.Mat / P.Mat) MSE | Specialist-L 0.0027 / 0.0009 (슬라이드 이미지, 일부 가려짐) | 가려져 판독 불가 | 슬라이드 요약은 "향상" |
| Expression-Referring Seg J&F (RefDavis / Mevis) | 76.4 / 70.0 | 75.8 / 69.0 | 소폭 하락 (J&F는 높을수록 좋음) |
| 3D Human EMDB MPJPE | 71.8 | "~" (표에 값 없음) | 슬라이드 요약은 "크게 하락" |

(%는 필자 계산: (Generalist - Specialist) / Specialist.)

**정직한 주석 (v2 신규).**
- Normals(Sintel)는 Generalist가 29.3으로 Specialist 29.7보다 낮은(좋은) 값이다. 표만 보면 Normals는 한 칸은 좋아지고 한 칸은 나빠진다. 슬라이드의 요약 글은 이 항목을 언급하지 않는다.
- 3D keypoint(EMDB)의 Generalist 칸은 슬라이드 표에서 "~"(값 없음)로 보인다. 따라서 "크게 하락"은 슬라이드 요약 글과 발표자 발언(녹취 19:10: "3g 키 포인트는 특히 크게 하락")에 근거한 서술이며, 이 슬라이드 표만으로 크기를 계산할 수 없다 (확인 불가: 논문 원표 필요).
- Foreground segmentation "향상"도 Generalist 수치가 이모지에 가려져 표에서 직접 확인되지 않는다. 슬라이드 요약 글에 근거한다.
- Specialist-S(1.3B) -> Specialist-L(14B) 비교(Normals 32.7 -> 29.7, Depth Sintel 0.167 -> 0.130 등)는 "모델이 크면 더 좋다"를 함께 보여준다(필자 해석).

- 시사점: "하나의 모델로 통합"이 항상 이득은 아니다. task 간 간섭(negative transfer, 일: 용어)이 있다. 반대로 한 task가 다른 task의 도움을 받아 좋아지는 경우(positive transfer, 일)도 있다. foreground seg의 향상이 그 예일 수 있다(필자 추정).

**흔한 오해.** "Generalist는 항상 Specialist보다 낫거나 같다" -> 아니다. 이 슬라이드가 보여주는 교훈은 정반대다. 편의(하나의 모델)와 성능(task별 최적)이 trade-off다.

### 4.9 Generalization (p.24)

![Generalization: 다인물과 동물 (슬라이드 p.24)](figures/04_p24_hi.png)

- 학습: single [human] object로 구성된 synthetic video.
- 추론에서 잘 되는 경우: (a) multiple instances: 헬스장 두 사람, 춤추는 여러 사람에게서 DensePose 같은 색칠 결과가 나온다; (b) unseen categories: 고양이, 원숭이, 사자, 하마에 대해 위에서부터 normal, depth, foreground mask, 3D 골격 keypoint 결과가 나온다.
- 녹취 (19:44): 비디오 모델 사전학습에 많고 다양한 데이터가 들어갔으니 그 능력을 꺼내 쓰는 것이다.
- 주의(필자 추정): 사진은 질적 결과(정성 평가)다. 이 슬라이드는 정량 수치를 주지 않으므로 "얼마나 잘" 되는지는 확인 불가다.

**스스로 점검 4**
- Q1. Specialist -> Generalist에서 좋아진 것과 나빠진 것은? A. 슬라이드 요약: 향상 = foreground seg; 하락 = depth, camera pose, 3D keypoint(크게).
- Q2. 표에서 Generalist가 3D keypoint(EMDB) 칸에 값이 없는 점은 무엇을 뜻하나? A. 이 슬라이드 표만으로는 하락 정도를 계산할 수 없고, 슬라이드 글과 발언에 의존해야 한다.
- Q3. 학습에 사람 한 명짜리 합성 영상만 썼는데 동물에도 되는 이유(발표자 설명)? A. 비디오 모델 사전학습에 다양한 데이터가 들어갔으니 그 능력을 꺼내 쓰는 것.

---

## 5. 요약과 토론 (p.25-26)

### 5.1 공통 주장과 차이 (p.25)
| | Video-zero-shot | GenCeption |
|---|---|---|
| 공통 | 비디오 생성 모델 != 단순 픽셀 생성기, world를 학습한 general-purpose vision learner | 동일 |
| 증명 방식 | prompting만으로 보임 | fine-tuning으로 보임 |
| 주장 | zero-shot으로 spatio-temporal 문제 해결 가능 | 단일 feed-forward 아키텍처로 task-specific 모델 대체 가능 |

녹취 (20:59): 비디오 생성 모델은 실제 비디오로 학습하므로 데이터셋에 있는 물리 법칙, 움직임, 외형을 배워서 월드를 학습한다.

### 5.2 발표자의 토론 (p.26, 녹취 22:14-24:54)
1. Computational cost: SAM 약 1.1B vs Wan2.1 14B. 녹취의 "1.12"는 "1.1B" 오인식으로 보인다. 녹취에서 "거의 13배"라 했고 14 / 1.1 = 12.7배로 일치. 더 좋은 GPU/VRAM 필요. 속도: SAM은 한 장에 1초가 안 걸리는 것으로 알고 있고, 비디오 한 번 뽑는 데 분 단위가 걸릴 수 있다 (발표자 발언, 확인 불가). 비유: "배보다 배꼽이 커진다". 범용으로 쓸 수는 있지만 쓸 것 같지는 않다.
2. 모든 vision task의 출력을 RGB로 표현할 수 없다. 그래서 token representation(MLP)을 추가했지만 RGB task와 joint training하면 성능이 하락한다 (p.23과 연결).
3. NLP처럼 pre-trained model/generalist model의 interface를 통일(입력/출력을 항상 같은 형태로)하는 것이 목적이라면 RGB 출력 video model로는 부족하다. RGB가 아닌 다른 형태의 출력이 가능해야 한다.
4. 대안: reasoning + generation이 모두 가능한 모델 (NVIDIA Cosmos 3, 녹취 "코스모스 3"; LLM과 비전 모델 결합). RGB 출력은 generation 과정에서, RGB가 아닌 출력은 텍스트로 reasoning 과정에서 만들면 진짜 범용이 될 수 있다는 것이 발표자의 생각.

**쉽게 풀어 쓰기.** 문제 3은 이 덱의 시작(NLP는 입출력이 모두 텍스트라 통일됨)으로 돌아간다. 비디오 모델은 출력이 항상 "영상(RGB)"이어야 하는데, 키포인트 같은 숫자는 영상이 아니므로 별도 MLP를 붙여야 한다. 이는 NLP식 "모든 일 = 텍스트 입출력" 통일과 거리가 있다. 발표자는 텍스트도 출력할 수 있는 모델이 그 틈을 메울 것이라고 본다.

**계산 정리 (필자 검산).** 14 / 1.1 = 12.73배. 파라미터 수 비율일 뿐이며 계산 시간/메모리 비율은 아니다(일). 실제 시간 비교는 발표자의 기억에 의존한 서술이라 슬라이드로 확인 불가다.

**스스로 점검 5**
- Q1. 발표자가 말한 비용 비교의 수치는? A. SAM 약 1.1B vs Wan 2.1 14B, 약 12.7배("거의 13배").
- Q2. "RGB 출력의 한계"를 한 문장으로? A. 모든 vision task의 출력이 RGB 영상으로 표현되지는 않아, 별도 token/MLP가 필요하고 이것이 joint training에서 성능 하락을 낳는다.
- Q3. 발표자가 제시한 대안은? A. reasoning + generation을 모두 하는 모델(예: Cosmos 3). 이것은 발표자의 의견이다.

---

## 6. 비교표 모음

### 6.1 Veo 3 zero-shot 한계 vs GenCeption 대응
| Veo 3 zero-shot 한계 (p.13) | GenCeption의 대응 |
|---|---|
| 어느 프레임을 답으로 쓸지 모름 | 단일 forward pass로 고정된 출력 (p.16) |
| mask/depth/coordinate 정확한 수치 출력 불가 | dense는 RGB 비디오 + 이미지 레벨 loss, sparse는 learnable token + MLP |
| 성능이 낮아 task-specific 대체 불가 | post-training으로 SOTA급 (p.20) |
| 느린 생성 | 원스텝 (p.16), 단 14B 비용 문제는 남음 (p.26) |

### 6.2 이미지 모델 vs 비디오 모델 (p.12 기준)
| | 이미지 모델 (Nano Banana) | 비디오 모델 (Veo 3) |
|---|---|---|
| 출력 | 한 장 | 프레임 순차 생성 (CoF) |
| 추론 방식 | 한 번에 답 | 중간 프레임을 거쳐 답 |
| 불규칙 미로 | 0 (그림 라벨 기준) | 75 (k=10, 그림 라벨 기준) |
| 7x7 / 9x9 | 40 / 22 | 38 / 12 (이미지 모델이 비슷하거나 앞섬) |

### 6.3 CoT vs CoF
| | CoT | CoF |
|---|---|---|
| 모델 | LLM | 비디오 생성 모델 |
| 중간 단계 | 텍스트 토큰 | 프레임 |
| 이점 | 큰 문제를 쪼개 순차 풀이 | 시공간적 추론 |

### 6.4 VisionBanana vs GenCeption (일부 필자 정리)
| | VisionBanana (p.15) | GenCeption (p.16-17) |
|---|---|---|
| 기반 | 이미지 생성기(Nano Banana) | 비디오 생성기(Wan 2.1) |
| 출력 | 색칠된 이미지(색상 규칙으로 복호) | dense: RGB 영상, sparse: token + MLP |
| 반복 샘플링 | 확인 불가 | single forward pass(t=0) |
| 시간 축 | 없음(한 장) | 있음(비디오) |

### 6.5 Dense vs Sparse 출력 경로
| 단계 | Dense | Sparse |
|---|---|---|
| 입력 토큰 | video tokens + text tokens | + learnable tokens |
| DiT 출력 | video tokens | learnable tokens |
| 마지막 부품 | VAE decoder (frozen) | MLP (학습) |
| 최종 | RGB 영상(depth, normal, mask...) | 숫자(2D/3D keypoint, camera pose) |

---

## 7. 용어 정리
- Zero-shot: 해당 task로 학습/파인튜닝 없이 프롬프트만으로 수행.
- Chain-of-Frames (CoF): 프레임을 순차 생성하며 시공간 추론하는 것. CoT의 비디오 유사물.
- Success rate: 반복 시행(슬라이드: 12회) 중 성공 비율.
- Pass@k: k번 시도 중 최소 한 번 성공한 비율 (일: 독립 가정 시 1-(1-p)^k).
- Task-specific head: 특정 task용 출력층. GenCeption은 dense에서는 제거했지만 sparse에는 MLP decoder 사용.
- Dense / Sparse task: 픽셀마다 값이 있는 출력 (depth, normal, seg) vs 소수 좌표/점 출력 (keypoint, pose).
- Learnable token: RGB 대신 출력을 담는 학습 가능한 토큰 (뒤에 MLP decoder).
- Video DiT: Diffusion Transformer 기반 비디오 생성 모델.
- Feed-forward / single-pass: 반복 denoising 없이 한 번의 forward로 출력.
- VisionBanana: 같은 저자들의 이전 논문. 이미지 생성 모델(Nano Banana)을 다양한 vision task용으로 파인튜닝.
- Wan 2.1: GenCeption이 쓴 비디오 생성 백본 (14B, 1.3B 변형이 그림에 등장).
- AbsRel: depth 상대 오차 (낮을수록 좋음). (일) |예측-정답|/정답의 평균. 작은 예: 정답 [2.0, 2.0, 3.3], 예측 [2.2, 1.5, 3.0] -> 오차 비율 [0.10, 0.25, 0.091] -> 평균 약 0.147.
- delta1: (일) 예측/정답 비율이 1.25 이내인 픽셀의 비율(높을수록 좋음). p.21 표의 열.
- mAE: 법선(normal) 방향 평균 각도 오차(낮을수록 좋음; 일). MPJPE: 관절 위치 평균 오차(낮을수록 좋음; 일). J&F: 분할 정확도(높을수록 좋음; 일). ATE/RPE: 카메라 경로 오차(낮을수록 좋음; 일).
- Specialist vs Generalist: task별 따로 학습 vs 한 모델로 joint 학습.
- Joint training: 여러 task를 한 모델로 동시 학습. 간섭 가능.
- World prior: 기하, 움직임, 상호작용에 대한 사전 지식.
- frozen / 눈송이 아이콘: 가중치를 고정. 불꽃 아이콘: 학습되는 부품 (p.16-17 도식 관례).

---

## 8. 이 덱의 슬라이드 강조점 (출제 예측 아님)

교수 발언이 아닌 발표 슬라이드의 강조 구조를 정리한 것이다. 녹취에 시험/퀴즈 언급은 없다. (이 주차는 "퀴즈 주차"라는 메모가 있으나 이 덱이 출제 범위인지는 확인 불가.)

1. NLP는 objective + interface 둘 다 통일했고, CV는 task별 backbone/head/loss를 쓴다 (p.2-3). 범용 비디오 foundation model의 3요건: spatio-temporal/world prior, vision-language alignment, scalability -> 비디오 생성 모델 (p.4).
2. 두 논문의 역할 구분: Video-zero-shot = prompting만으로 능력 "확인" (frozen Veo 3, 입력 = 첫 프레임 + 텍스트, 출력 = 8초 비디오), GenCeption = post-training으로 "활용 가능한 형태" (p.5).
3. 능력 계층 4단계 (Perception, Modeling, Manipulation, Reasoning)와 각 task 예 (p.8). 논문은 성능보다 가능한 task의 폭을 보이는 것이 목적.
4. 편차: edge 0.92 vs segmentation 0.33, success rate = 12회 반복 성공률 (p.9, 빨간 글씨 강조). 컬러화 0.08(p.11).
5. Chain-of-Frames 정의와 CoT와의 비유, maze 실험 (Veo 3, Veo 2, Nano Banana, Gemini 2.5 Pro, pass@k), irregular 미로에서 비디오 우위 (p.12).
6. Veo 3 한계 3가지: 최종 프레임 선택, native mask/depth/coordinate 불가, task-specific 대체 불가 (p.13).
7. GenCeption 핵심: Video DiT를 single forward pass perceiver로, 하나의 아키텍처 + 하나의 loss, dense는 RGB / sparse는 learnable token + MLP decoder, "진짜 head-free는 아님" (p.16-17).
8. 데이터: Blender synthetic 100%, 약 7,500 비디오, 한 scene에서 RGB/depth/normal/mask/pose/camera label 모두 획득 (p.18). Data efficiency (p.20).
9. 백본 근거: Wan 2.1 > V-JEPA, VideoMAE (p.21, 평균 AbsRel 0.093 vs 0.281/0.175/0.154/0.122), 사전학습 레이어를 더 이전할수록 잘 학습(0/8/16/24/32/40층, p.22) -> reusable spatio-temporal prior.
10. Joint training의 양면성: foreground seg 향상, depth/camera pose 하락, 3D keypoint 크게 하락 (p.23). 일반화: single human synthetic -> multi-instance/unseen animals (p.24).
11. 토론: SAM 1.1B vs Wan2.1 14B (약 12.7배) 비용, RGB 출력의 한계, interface 통일이 목적이면 video model만으로는 부족, reasoning+generation 모델(Cosmos 3) 대안 (p.26).
12. 계산형 대비 (일반 계산): success rate 0.92/0.33 -> 12회 중 약 11/약 4회, pass@k = 1-(1-p)^k, 14B/1.1B = 12.7배, 200M/1.23M = 약 163배.
