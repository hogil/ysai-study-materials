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
