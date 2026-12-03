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
