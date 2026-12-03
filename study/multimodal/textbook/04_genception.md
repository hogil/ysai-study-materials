# 04. Video models are zero-shot learners and reasoners / GenCeption

- 슬라이드: Week4/GenCeption.pdf (26p, 발표자 Kyungmook Choi). 논문 2편: (1) Google DeepMind, "Video models are zero-shot learners and reasoners" (arXiv 2025.09.24, Veo 3), (2) Google DeepMind, "GenCeption: Video Generation Models are General-Purpose Vision Learners" (슬라이드 표기: ECCV 2026).
- 녹취: Week5 녹취(약 28분, 25분경까지가 본강의). 교수 출장으로 대학원생 대리 발표였고, 녹취는 발표 중간(문장 중간)부터 시작한다. 슬라이드 p.1~2 일부는 녹취에 없다.
- 표기: 태그 없음 = 강의/슬라이드 내용. (일) = 일반 지식(강의 외 보충). 확인 불가 = 슬라이드/녹취로 확인 안 됨.
- 이 덱은 교수가 아니라 대학원생 발표다. 따라서 "교수 시험 힌트" 발언은 녹취에 없다. 시험 포인트는 슬라이드 구조(강조 문구, 도식)에 근거해 정리했다.

---

## 0. 한 장 요약

| 구분 | Video models are zero-shot learners and reasoners (이하 Video-zero-shot) | GenCeption |
|---|---|---|
| 역할 | 비디오 생성 모델이 무엇을 할 수 있는지 "확인" | 그 능력을 "쓸 수 있는 형태"로 만듦 |
| 방법 | prompting만, 학습 없음 (frozen Veo 3) | post-training (Wan 2.1 백본 파인튜닝) |
| 입력/출력 | 첫 프레임 이미지 + 텍스트 지시 -> 8초 비디오 (정답 = 프레임) | 비디오 -> 단일 forward pass로 depth/normal/mask 등 |
| 평가 | 성능보다 "가능한 task의 폭", success rate | SOTA 전문가 모델과 비교, data efficiency |
| 결론 | zero-shot으로 많은 시공간 문제 가능, 단 task-specific 모델 대체 불가 | 하나의 feed-forward 구조로 task-specific 모델 대체 가능 (단 한계 있음) |

공통 주장 (p.25): 비디오 생성 모델은 단순히 픽셀을 만드는 모델이 아니라 world를 학습한 general-purpose vision learner다.

---

## 1. 배경: NLP는 통일, CV는 아직 분리 (p.2-4)

### 1.1 NLP는 objective와 interface를 함께 통일했다 (p.2)
슬라이드 구조:
- Objective: next-token prediction, 재사용 가능한 language prior
- Model: 하나의 공유 backbone, task transfer
- Interface: prompt/instruction, 일관된 사용 패턴
- 결론 문장: "NLP는 objective와 interface를 함께 통일했다. 하나의 objective로 학습한 하나의 model을 같은 interface로 다양한 task에 사용한다."

녹취 (00:00): "GPT 써보셨으면 아시겠지만 프롬프트를 입력하고 ... 입력과 똑같은 형식의 아웃풋이 나오게 되는데 ... 텍스트를 집어넣고 텍스트가 나온다. 이게 좀 단순한 구조".

왜 중요한가: 입력과 출력이 같은 형식(텍스트)이므로 task가 바뀌어도 모델/손실/사용법을 바꿀 필요가 없다. 이 "통일"이 foundation model의 조건이라는 것이 이 덱 전체의 문제의식이다.

### 1.2 CV는 아직 task-specific (p.3)
- Segment Anything, Depth Anything, YOLO 등 "모두 specialized backbone + head + loss를 사용한다."
- 녹취 (00:48): "이런 모듈들 대부분 다 이 태스크마다 별도의 백본 혹은 아니면 별도의 헤드를 가지고 있고 얘네들 이제 학습할 때도 별도의 로스를 사용합니다."

| 항목 | NLP | CV (기존) |
|---|---|---|
| 모델 | 통합 foundation model | task별 모델 (SAM, Depth Anything, YOLO) |
| 백본 | 공유 | task별 |
| 헤드 | (없음/단순) | task별 head |
| 손실 | next-token 하나 | task별 loss |
| 사용법 | prompt | 모델마다 다름 |

### 1.3 범용 visual foundation model의 3요건 (p.4)
녹취 (01:27): 저자들이 생각하는 범용 비디오 파운데이션 모델의 조건.
1. Spatio-temporal / world priors: geometry, motion, interaction.
2. Vision-language alignment: 자연어 지시를 그대로 따를 것 (instruction following).
3. Scalability: data/model scalability, broad distribution.
-> 세 가지를 만족하는 후보 = Video Generation model (슬라이드 화살표; 녹취 "그래서 그럼 이 세 가지를 만족하는 모델이 뭐가 있을까 했을 때 비디오 생성 모델이다").

왜 비디오 생성 모델인가 (슬라이드/녹취 근거를 풀어쓴 것): 텍스트 조건으로 대규모 비디오를 학습하므로 (1) 움직임/기하/상호작용이 prior로 들어가고, (2) 텍스트 조건 때문에 언어 정렬이 되어 있고, (3) 인터넷 규모 데이터로 스케일 가능하다.

---

## 2. 두 논문의 역할 구분 (p.5-6)

- 공통 가정: "Large-scale text-to-video generation learns reusable spatio-temporal visual priors."
- Video-zero-shot: zero-shot emergence, prompting only -> "Video model의 visual prior의 능력 확인".
- GenCeption: structured reuse, post-training -> "visual prior의 능력을 활용 가능한 형태로 만들기".

녹취 (02:30): 첫 논문은 "검증" 논문, 둘째 논문은 "위에서 찾은 비디오 모델이 이런 능력이 있구나를 찾았으니까 얘를 더 잘 쓸 수 있게끔 활용 가능한 형태로 만드는" 논문. 약칭 "비디오 제로샷"으로 부르겠다고 발표자가 정함.

---

## 3. 논문 1: Video models are zero-shot learners and reasoners (p.6-13)

### 3.1 설정 (p.7)
- No fine-tuning, no task-specific head, "Just prompt the video model."
- 모델: Veo 3 (generative model, Google DeepMind, 같은 기관이라 사용 - 녹취 03:48).
- 파이프라인:
  1. 입력 이미지 = 첫 프레임
  2. 텍스트 task prompt (예: "All edges in this image become more salient by transforming into black outlines. Then, all objects fade away [...]")
  3. 모델이 8초 비디오를 생성 -> 정답은 프레임으로 읽는다 ("answer as frames").
- 녹취 예시 (03:48): 자동차 사진에서 엣지 디텍션을 하려면 보통 별도 엣지 모델에 넣어야 하지만, 여기서는 이미지와 "차의 테두리에 강조하는 선을 그어 달라"는 프롬프트를 넣으면 비디오 생성 과정에서 엣지가 드러난다.

왜 "비디오"가 task solver가 되는가 (일): 첫 프레임을 조건으로 하는 image-to-video 생성은 "초기 상태 -> 지시에 따라 변하는 상태 시퀀스"이므로, 그 시퀀스의 한 프레임(주로 마지막)을 답으로 해석하면 편집/분할/경로 찾기 등을 모두 "상태 변환"으로 표현할 수 있다.

### 3.2 능력 계층 Hierarchy of Visual Capabilities (p.8)

| 계층 | task 예 | 슬라이드 메모 |
|---|---|---|
| Perception | segmentation, edge, keypoint | 시각 정보 이해 |
| Modeling | 물리 법칙, world state | |
| Manipulation | editing, reposing, tool use simulation | 슬라이드 p.8에서는 이 칸 제목이 "Perception"으로 오기, p.11에서는 "Manipulation" |
| Reasoning | maze, navigation, symmetry, rule extrapolation | 시공간에 걸친 연속적인 문제 |

강조 문구 (p.8): "성능보다는 다양한 zero-shot tasks가 가능한 게 중요 -> success rate를 측정". 녹취 (05:13): "성능이 얼마큼 나왔다 이런 걸 보여주기보다는 그냥 이런 것도 할 수 있어요를 보여주고 있고요."

### 3.3 Perception: 편차가 크다 (p.9)
- 슬라이드 수치: Edge detection success rate 0.92, Instance segmentation success rate 0.33.
- 정의 (슬라이드 빨간 글씨): success rate = 12번 반복해서 성공률 (같은 프롬프트로 12회 생성하여 정답으로 판정된 비율).

구체 계산 예 (슬라이드 값에서 역산, 반올림 가능성이 있으므로 근사):
- 0.92 x 12 = 11.04 -> 약 11/12 (11/12 = 0.917, 반올림하면 0.92).
- 0.33 x 12 = 3.96 -> 약 4/12 (4/12 = 0.333).
- 즉 엣지는 12번 중 약 11번, 분할은 약 4번 성공.
- 주의: 12회라는 값은 슬라이드 설명에 있고, 실제 논문이 모든 task에 같은 횟수를 쓰는지는 확인 불가.

왜 편차가 큰가 (녹취 06:05): 엣지는 비교적 단순한 task이고, semantic segmentation은 배경을 제외하고 대상만 단색으로 칠해야 해서 "high semantic을 요구하는 task"라서 낮다. 같은 perception이라도 난이도 차이가 크다.

### 3.4 Modeling과 Manipulation (p.10-11)
- Modeling: rigid object와 soft material에 서로 다른 변화를 생성 -> "dynamics에 대한 prior가 있다." (녹취 06:05: 강체와 소프트 머티리얼 등 다양한 물성을 반영)
- Manipulation: 같은 interface로 다양한 editing task 가능 (스타일화, style transfer, colorization 등, 녹취 07:40). 한계: "원하는 attribute만 안정적으로 바꾸기는 어렵다." (녹취 07:59: 일부만 바꾸고 싶은데 잘 안 되는 문제)

### 3.5 Reasoning과 Chain-of-Frames (p.12)
핵심 주장: LLM의 Chain-of-Thought(CoT)처럼, 비디오 모델은 프레임을 순차적으로 생성(CoF)하며 시공간적 추론을 수행한다. 특히 reasoning task에서 image model보다 좋다.

CoT 설명 (녹취 08:11, 발표자의 비유): 26+35를 풀 때 6+5=11, 올림 1, 2+3+1=6 식으로 순차적으로 생각한다. LLM은 입출력이 모두 텍스트라 한 단계의 답이 다음 단계의 입력이 되어 연속적 사고가 가능하다. 이미지 모델은 이게 안 되지만 비디오 모델은 프레임을 순차 생성하면서 비슷하게 시공간 추론을 할 수 있을 것이라고 저자들이 생각했다.

슬라이드 좌측은 Standard prompting vs CoT (테니스공 예: 중간 단계 "5 + 6 = 11"을 쓰면 정답 9, 안 쓰면 오답 27). 이 예시는 CoT 논문의 그림이며 강의에서는 도식만 제시.

Maze 실험 (슬라이드 p.12, 논문 Figure 7):
- 미로 종류: 5x5 grid, 7x7 grid, 9x9 grid, irregular. 시작(빨강), 목표(초록).
- 프롬프트: "The red circle slides smoothly along the white path, stopping perfectly on the green circle [...]"
- 비교 모델: Veo 3, Veo 2, Nano Banana(이미지 모델), Gemini 2.5 Pro (I2T: 이미지로 제시, T2T: ASCII 텍스트로 제시).
- 지표: Pass@k % (k = 1~10).
- 그래프에서 읽은 k=10 근사값 (이미지에서 눈으로 읽은 값이라 오차 가능): 5x5에서 Veo 3 약 78, Nano Banana 약 74, Gemini T2T 약 92, Veo 2 약 14; 7x7에서 Veo 3 약 38, Nano Banana 약 40, Gemini T2T 약 72; 9x9에서 Veo 3 약 12, Nano Banana 약 22 근처; irregular에서 Veo 3 약 75, 나머지는 0 근처.
- 캡션 요지: Veo 2는 작은 미로도 잘 못 푼다(생성 초반 불법 이동). Veo 3는 훨씬 낫고 "multiple attempts"의 이득을 본다.

정직한 해석: 이 그림만 보면 정사각 grid에서는 Nano Banana가 Veo 3와 비슷하거나 더 높은 구간이 있고, Gemini 2.5 Pro의 ASCII 텍스트 입력은 더 높다. 비디오 모델이 확실히 앞서는 곳은 irregular 미로(Veo 3 약 75% vs 이미지 모델 거의 0)다. 녹취는 "확실히 비디오 모델에서 좀 더 이런 추론 시공간적 추론이 요구되는 문제들을 좀 더 잘 풀 수 있다"고만 말한다. 슬라이드 문구 "image model보다 좋다"는 시험용으로 그대로 기억하되, grid별 정확한 수치는 확인 불가 수준의 근사임을 감안할 것.

Pass@k 계산 (일, 일반 정의): k번 시도 중 한 번이라도 성공하면 성공으로 센 비율.
- 시도당 성공 확률 p, 독립 시행이면 pass@k = 1 - (1 - p)^k.
- 예: p = 0.2이면 pass@1 = 0.20, pass@5 = 1 - 0.8^5 = 0.672, pass@10 = 1 - 0.8^10 = 0.893.
- 곡선이 k에 대해 오르는 이유 = "여러 번 시도할수록 이득". 실제 시도들은 독립이 아닐 수 있어 위 식은 근사다.
- success rate (p.9, 12회 반복 성공률)와 pass@k는 다르다: 전자는 시도 성공 비율(평균), 후자는 k번 중 최소 한 번 성공한 비율.

### 3.6 Veo 3의 능력과 한계 요약 (p.13)
가능 (슬라이드):
- 하나의 frozen model로 다양한 tasks 해결
- prompting으로 task specification

한계 (슬라이드, 녹취 09:36):
1. 어느 프레임을 최종 output으로 써야 하는가? 마지막 프레임이 항상 정답이 아니고 중간 프레임이 더 좋을 수도 있다.
2. Native mask / depth / coordinate output 불가 (정확한 수치가 필요한 task).
3. task-specific model을 대체할 수 없다 (성능 하락).

---

## 4. 논문 2: GenCeption (p.14-26)

### 4.1 동기와 선행 연구 VisionBanana (p.14-15)
- 목표: "실제 Task에 효과적으로 적용하기" (녹취 11:09: 그 능력을 실제 task에 쓸 정도의 성능으로 효과적으로 적용하는 방법을 검증).
- 선행: VisionBanana. 이미지 생성으로 학습된 generator(Nano Banana, Gemini에서 서비스 중인 모델)를 다양한 task에 쓰도록 fine-tuning. Specialized model 대신 Unified model + unified loss (w/ specialized heads).
- 녹취 (11:09-12:35): task별 별개의 백본/별개의 loss(예: segmentation은 좌표별 라벨 GT 사용) 대신, 이미지 레벨의 통합 loss만 사용. 이미지 편집 모델이 segmentation, depth도 하도록 해서 기존 SOTA급 성능이 나왔다는 것이 이미 보여진 바 있음.
- GenCeption = 이것을 비디오 모델에 적용.

### 4.2 Diffusion에서 feed-forward perception으로 (p.16)
- Video DiT --fine-tuning--> single-pass perceiver. 도식에 "t=0", "one forward pass".
- 녹취 (12:35): 비디오 모델은 생성이 오래 걸려서 원스텝으로 단순화해 빨리 결과를 뽑게 파인튜닝했다.
- 의미 (일 해석): 원래 diffusion은 노이즈에서 여러 denoising step으로 생성하지만, 인식 task는 입력 비디오에서 정답이 결정적으로 나오므로 한 번의 forward로 출력하도록 바꾼다. 도식의 t=0은 "단일 시점으로 한 번만 통과"한다는 뜻으로 읽힌다 (슬라이드에 설명 없음, 해석).

### 4.3 Task customization: 하나의 아키텍처, 하나의 loss (p.17)
- "모든 Vision task를 하나의 아키텍처, 하나의 Loss로 해결."
- 다른 representation으로 task customization: RGB / learnable token.
- Dense task는 RGB로: depth, normal, segmentation, ... (출력이 픽셀마다 값이 있는 비디오)
- Sparse task는 token으로: 2D/3D keypoints, pose, ...
  - 이유 (녹취 13:25): 마스크/depth/coordinate처럼 정량적이고 discrete한 값이 필요한 task는 RGB 출력만으로는 안 되므로 별도 MLP 레이어로 RGB가 아닌 출력을 내게 학습.
- "Task-specific head 사용 X, but 진짜 head-free는 아님. (Tasks-specific?) sparse task를 위한 MLP decoder 추가." 이 비판은 발표자 의견: 녹취 (14:27) "엄밀히 말하자면 ... 완전 헤드 프리는 아니라고 생각합니다."
- 손실: dense 출력(normal/depth/dense pose/mask 비디오)은 모두 이미지 레벨 loss로 학습 (녹취 13:25).

| 구분 | Dense task | Sparse task |
|---|---|---|
| 예 | depth, normal, segmentation | 2D/3D keypoints, pose |
| 출력 표현 | RGB 비디오 | learnable token + MLP decoder |
| head | 없음 | 있음 (MLP) |

### 4.4 Scalable synthetic data & training (p.18)
- 문제: 하나의 비디오에 depth, normal, 2D/3D keypoint 등 다양한 label이 모두 있는 dataset은 만들기 어렵다.
- 해결: Blender로 만든 synthetic data만 100% 사용. 한 scene에서 RGB, depth, normal, mask, pose, camera label을 모두 정확히 얻을 수 있다 (3D 툴이라서).
- 규모: 약 7,500개 비디오 (녹취 15:25: "되게 적은 양"). 녹취의 "750 7500개"는 오인식 정정.
- 장점 산술 (일): 한 scene에서 라벨 6종을 동시에 얻으므로 라벨 종류별 별도 수집이 필요 없다. 실사 데이터라면 라벨 종류 수만큼의 데이터셋을 합쳐야 한다.

### 4.5 성능과 data efficiency (p.19-20)
- p.19는 "post-training" 구분 슬라이드.
- p.20 왼쪽: 레이더 차트. Depth(KITTI AbsRel, SINTEL AbsRel), Normals(Hi4D, Sintel mAE), Camera pose(SINTEL ATE), Foreground seg(PhotoMatte MSE), Expression referring seg(RefDavis, Mevis J&F), 3D keypoint(EMDB MPJPE) 등에서 Ours Specialist/Generalist가 DepthAnything V3, SAM3, VGGT Omega, Sapiens-2B 등과 비교되어 대체로 바깥(좋은) 쪽. 제목 "SOTA Generalist Capability".
- 오른쪽: Data efficiency (x축 unique training frames, 로그 / y축 AbsRel 낮을수록 좋음). 그림에서 읽은 근사값:
  - Ours (WAN 14B, 1.23M frames): AbsRel 약 0.07
  - Ours (WAN 1.3B, 1.23M frames): 약 0.095; WAN 1.3B 0.9M frames: 약 0.124
  - DepthAnything V3 (DINOv2 1.15B, 200M frames): 약 0.095
  - D4RT (VideoMAE v2 1B, 86M): 약 0.08; VGGT Omega (DINOv3 1B, 600M): 약 0.067
  - 해석: Wan 14B는 약 1.2M 프레임으로 200M 프레임을 쓴 DepthAnything V3보다 낮은 오차. 프레임 수 비율 200M / 1.23M = 약 163배. (값은 눈으로 읽은 것, 정확 수치는 확인 불가)
- 녹취 (16:32): 데이터를 적게 쓰는데도 다른 모델보다 더 잘 나오는 경우가 있다. (이 구간 녹취는 문장이 끊겨 있음)
- 왜 가능한가: p.22 결론과 연결. 비디오 생성 사전학습이 이미 시공간 prior를 갖고 있어 소량 라벨 데이터로도 적응된다.

### 4.6 Backbone 비교 (p.21)
- 같은 dataset으로 backbone을 바꿔 학습: WAN backbone이 representation-learning backbone보다 낮은 depth error. Wan 2.1 backbone > V-JEPA, VideoMAE.
- 녹취 (17:19): V-JEPA 등은 월드 모델/semantic을 잘 담는다고 주장되는 모델인데, 이 저자들의 ablation에서는 "그냥 잘 만든 비디오 생성 백본 하나 쓰는 게 더 좋더라".
- 의미: 인식에 유리한 것은 reconstruction/representation 학습이 아니라 생성 사전학습일 수 있다는 주장 (일 해석: 이 조건에서의 결과이며 일반화는 확인 불가).

### 4.7 사전학습 레이어 이전량 (p.22)
- "video model의 pretrained layer를 더 많이 transfer할수록 학습 잘된다. -> video generation이 reusable spatio-temporal prior를 갖고 있다."
- 녹취 (18:04): Wan 2.1 백본은 전체 40개 레이어 중 일부만 가져오거나, 하나도 안 가져오고 scratch로 학습하거나, 전부 가져올 수 있다. 더 많이 가져올수록 loss가 빨리 떨어진다.
- 간단 산술: 40층 중 10층 이전 = 25%, 20층 = 50%, 40층 = 100%. 이전 비율이 클수록 수렴이 빠름.
- 논리: 이전량 증가 -> 수렴/성능 개선 = 사전학습 가중치가 유용한 정보를 담고 있다는 증거 (scratch와 차이가 없다면 prior가 없다는 뜻이므로).

### 4.8 Joint training은 좋을 수도 나쁠 수도 (p.23)
- Specialist-L (task별로 따로 학습) -> Generalist-L (한 번에 학습) 비교.
  - Depth estimation: 하락
  - Camera pose estimation: 하락
  - Foreground segmentation: 향상
  - 3D keypoint: 크게 하락
- 녹취 (19:10-19:44): 발표자 추측 = 3D keypoint는 RGB 레벨 task들과 성격이 달라 gap이 커서 크게 떨어졌을 것이다. (발표자 의견, 논문 확인 불가)
- 시사점: "하나의 모델로 통합"이 항상 이득은 아니다. task 간 간섭(negative transfer, 일: 용어)이 있다.

### 4.9 Generalization (p.24)
- 학습: single [human] object로 구성된 synthetic video.
- 추론에서 잘 되는 경우: multiple instances, unseen categories (animals).
- 녹취 (19:44): 비디오 모델 사전학습에 많고 다양한 데이터가 들어갔으니 그 능력을 꺼내 쓰는 것이다.

---

## 5. 요약과 토론 (p.25-26)

### 5.1 공통 주장과 차이 (p.25)
| | Video-zero-shot | GenCeption |
|---|---|---|
| 공통 | 비디오 생성 모델 != 단순 픽셀 생성기, world를 학습한 general-purpose vision learner | 동일 |
| 증명 방식 | prompting만으로 보임 | fine-tuning으로 보임 |
| 주장 | zero-shot으로 spatio-temporal 문제 해결 가능 | 단일 feed-forward 아키텍처로 task-specific 모델 대체 가능 |

### 5.2 발표자의 토론 (p.26, 녹취 22:14-24:54)
1. Computational cost: SAM 약 1.1B vs Wan2.1 14B. 녹취에서 "거의 13배"라 했고 14/1.1 = 약 12.7배로 일치. 더 좋은 GPU/VRAM 필요. 속도: SAM은 한 장에 1초가 안 걸리는 것으로 알고 있고, 비디오 한 번 뽑는 데 분 단위가 걸릴 수 있다 (발표자 발언, 확인 불가). 비유: "배보다 배꼽이 커진다". 범용으로 쓸 수는 있지만 쓸 것 같지는 않다.
2. 모든 vision task의 출력을 RGB로 표현할 수 없다. 그래서 token representation(MLP)을 추가했지만 RGB task와 joint training하면 성능이 하락한다 (p.23과 연결).
3. NLP처럼 pre-trained model/generalist model의 interface를 통일(입력/출력을 항상 같은 형태로)하는 것이 목적이라면 RGB 출력 video model로는 부족하다. RGB가 아닌 다른 형태의 출력이 가능해야 한다.
4. 대안: reasoning + generation이 모두 가능한 모델 (NVIDIA Cosmos 3, 녹취 "코스모스 3"; LLM과 비전 모델 결합). RGB 출력은 generation 과정에서, RGB가 아닌 출력은 텍스트로 reasoning 과정에서 만들면 진짜 범용이 될 수 있다는 것이 발표자의 생각.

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
| 불규칙 미로 | 거의 0 (그림 기준) | 약 75% (k=10, 그림 기준) |

### 6.3 CoT vs CoF
| | CoT | CoF |
|---|---|---|
| 모델 | LLM | 비디오 생성 모델 |
| 중간 단계 | 텍스트 토큰 | 프레임 |
| 이점 | 큰 문제를 쪼개 순차 풀이 | 시공간적 추론 |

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
- AbsRel: depth 상대 오차 (낮을수록 좋음). (일) |예측-정답|/정답의 평균.
- Specialist vs Generalist: task별 따로 학습 vs 한 모델로 joint 학습.
- Joint training: 여러 task를 한 모델로 동시 학습. 간섭 가능.
- World prior: 기하, 움직임, 상호작용에 대한 사전 지식.

---

## 8. 이 덱의 시험 포인트

(교수 발언이 아닌 발표 슬라이드 강조점 기반. 녹취에 시험 언급 없음.)

1. NLP는 objective + interface 둘 다 통일했고, CV는 task별 backbone/head/loss를 쓴다 (p.2-3). 범용 비디오 foundation model의 3요건: spatio-temporal/world prior, vision-language alignment, scalability -> 비디오 생성 모델 (p.4).
2. 두 논문의 역할 구분: Video-zero-shot = prompting만으로 능력 "확인" (frozen Veo 3, 입력 = 첫 프레임 + 텍스트, 출력 = 8초 비디오), GenCeption = post-training으로 "활용 가능한 형태" (p.5).
3. 능력 계층 4단계 (Perception, Modeling, Manipulation, Reasoning)와 각 task 예 (p.8). 논문은 성능보다 가능한 task의 폭을 보이는 것이 목적.
4. 편차: edge 0.92 vs segmentation 0.33, success rate = 12회 반복 성공률. 이유 = 단순한 task vs high semantic task (p.9).
5. Chain-of-Frames 정의와 CoT와의 비유, maze 실험 (Veo 3, Veo 2, Nano Banana, Gemini 2.5 Pro, pass@k), irregular 미로에서 비디오 우위 (p.12).
6. Veo 3 한계 3가지: 최종 프레임 선택, native mask/depth/coordinate 불가, task-specific 대체 불가 (p.13).
7. GenCeption 핵심: Video DiT를 single forward pass perceiver로, 하나의 아키텍처 + 하나의 loss, dense는 RGB / sparse는 learnable token + MLP decoder, "진짜 head-free는 아님" (p.16-17).
8. 데이터: Blender synthetic 100%, 약 7,500 비디오, 한 scene에서 RGB/depth/normal/mask/pose/camera label 모두 획득 (p.18). Data efficiency (p.20).
9. 백본 근거: Wan 2.1 > V-JEPA, VideoMAE (p.21), 사전학습 레이어를 더 이전할수록 잘 학습 -> reusable spatio-temporal prior (p.22).
10. Joint training의 양면성: foreground seg 향상, depth/camera pose 하락, 3D keypoint 크게 하락 (p.23). 일반화: single human synthetic -> multi-instance/unseen animals (p.24).
11. 토론: SAM 1.1B vs Wan2.1 14B (약 12.7배) 비용, RGB 출력의 한계, interface 통일이 목적이면 video model만으로는 부족, reasoning+generation 모델(Cosmos 3) 대안 (p.26).
12. 계산형 대비: success rate 0.92/0.33 -> 12회 중 약 11/약 4회, pass@k = 1-(1-p)^k (일), 14B/1.1B 비 계산.
