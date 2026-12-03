## 덱 04: GenCeption (Video models are zero-shot learners / GenCeption) - v2 서술형

공통 주의: 이 덱은 교수가 아닌 대학원생 발표이며 시험 출제 여부는 확인 불가다. 문항은 슬라이드/녹취 내용에서 만든 연습용이다. 수치 중 "근사"는 슬라이드 그림에서 읽은 값이다. 아래 모든 계산은 재계산 검증했다.

### 문제 4-1 (배점 10점)
**질문.** NLP는 "objective와 interface를 함께 통일"했는데 CV는 그렇지 못하다는 문제의식을 설명하고, 저자들이 제시한 범용 visual foundation model의 3요건과 비디오 생성 모델이 그 후보가 되는 이유를 논하라.

**모범답안.**
1. NLP: objective = next-token prediction(재사용 가능한 language prior), model = 하나의 공유 backbone, interface = prompt/instruction. 입출력이 모두 텍스트라 task가 바뀌어도 모델, 손실, 사용법을 바꿀 필요가 없다.
2. CV(기존): SAM, Depth Anything, YOLO는 각각 specialized backbone + head + loss를 쓰고 사용법도 다르다. objective와 interface 모두 task별로 분리.
3. 3요건: (i) spatio-temporal / world prior (geometry, motion, interaction), (ii) vision-language alignment (자연어 지시를 따름), (iii) scalability (data/model 규모, broad distribution).
4. 비디오 생성 모델이 후보인 이유(슬라이드/녹취를 풀어쓴 것): 텍스트 조건으로 대규모 비디오를 학습하므로 (i) 움직임, 기하, 상호작용이 prior로 들어가고, (ii) 텍스트 조건 때문에 언어 정렬이 되어 있고, (iii) 인터넷 규모 데이터로 스케일 가능하다.
5. 두 논문의 공통 가정: "대규모 text-to-video 생성은 재사용 가능한 spatio-temporal visual prior를 학습한다." 한 논문은 prior를 확인하고, 다른 논문은 쓸 수 있는 형태로 만든다.
6. 결론(p.25): 비디오 생성 모델은 단순 픽셀 생성기가 아니라 world를 학습한 general-purpose vision learner.

**채점 루브릭(10).** NLP의 objective + interface 동시 통일을 정확히 (3) / CV의 task별 backbone, head, loss, 사용법 분리 (2) / 3요건 세 가지 명시 (3) / 각 요건과 비디오 생성 모델 연결 (2).

**흔한 오답.** (a) NLP가 "모델 크기가 커서" 통일되었다고 쓴다(슬라이드 근거는 objective와 interface 통일). (b) 3요건에 "정확도"나 "속도"를 넣는다. (c) "CV에는 foundation model이 없다"고 단정(SAM 등은 있으나 task별로 분리라는 것이 요지).

---

### 문제 4-2 (배점 12점)
**질문.** "Video models are zero-shot learners and reasoners"의 실험 설정을 설명하고, Edge detection success rate 0.92와 Instance segmentation 0.33의 차이가 무엇을 의미하는지 논하라. success rate를 12회 반복 성공률로 정의할 때 두 값이 대략 몇 회 성공인지 계산하라. 또한 Modeling과 Manipulation의 슬라이드 수치 두 쌍을 들어 "계층 안에서도 편차가 크다"를 보여라.

**모범답안.**
1. 설정: fine-tuning 없음, task-specific head 없음, "Just prompt the video model." frozen Veo 3에 (1) 첫 프레임이 될 입력 이미지, (2) 텍스트 task prompt를 주면 8초 비디오가 생성되고 정답은 프레임으로 읽는다("answer as frames").
2. 예: 자동차 사진 + "테두리에 강조하는 선을 그어 달라" -> 생성 과정에서 엣지가 드러남. 별도 엣지 모델 불필요.
3. (일) 가능한 이유: image-to-video는 "초기 상태 -> 지시에 따라 변하는 상태 시퀀스"이므로 한 프레임을 답으로 읽으면 편집, 분할, 경로 찾기 등을 상태 변환으로 표현할 수 있다.
4. 목적은 성능이 아니라 "가능한 task의 폭"이며 그래서 success rate를 측정. 능력 계층: Perception -> Modeling -> Manipulation -> Reasoning.
5. 계산: 0.92 x 12 = 11.04 -> 약 11/12 (0.917). 0.33 x 12 = 3.96 -> 약 4/12 (0.333). 12회가 모든 task 공통인지는 확인 불가.
6. 편차 이유(발표자 해석): 엣지는 비교적 단순, segmentation은 배경 제외하고 대상만 단색으로 칠해야 하는 high semantic task.
7. 계층 내 편차: Modeling에서 rigid 1.0 vs soft 0.67, Manipulation에서 style transfer 0.75 vs colorization 0.08 (p.10-11).
8. 시사: task 폭은 넓지만 곧바로 task-specific 모델 대체 수준은 아님(p.13 한계).
9. (선택 가점, 일) 12회 시행에서 0.33의 표준오차는 약 0.136이므로 작은 차이는 구분이 어렵다.

**채점 루브릭(12).** frozen Veo 3, 첫 프레임 + 텍스트 -> 8초 비디오 -> 프레임으로 읽음 (3) / 평가 목적과 success rate 정의 (2) / 11/12, 4/12 계산 (2) / 편차 원인 (2) / 계층 내 편차 수치 쌍 (2) / 4계층 명시 (1).

**흔한 오답.** (a) success rate를 pass@k와 혼동. (b) 0.33을 "33번 중"으로 해석(12회 기준이므로 약 4회). (c) 학습 없이도 모든 task를 잘 푼다고 결론(colorization 0.08, segmentation 0.33이 반례). (d) 컬러화를 성공 사례로 서술(슬라이드는 0.08).

---

### 문제 4-3 (배점 15점)
**질문.** Chain-of-Frames(CoF)를 Chain-of-Thought(CoT)와 비교하고, maze 실험이 이 주장을 얼마나 지지하는지 비판적으로 평가하라. pass@k와 success rate의 차이를 쓰고 p = 0.2일 때 pass@1, pass@5, pass@10을 계산하라. 또 슬라이드 CoT 그림에서 27과 9가 무엇인지 설명하라.

**모범답안.**
1. CoT: LLM이 중간 단계를 텍스트 토큰으로 쓰며 순차 풀이. 입출력이 모두 텍스트라 한 단계의 답이 다음 단계 입력이 된다(26+35 = 61: 6+5=11, 올림 1, 2+3+1=6).
2. CoF: 비디오 모델이 프레임을 순차 생성하며 시공간 추론. 중간 단계가 토큰이 아니라 프레임이라는 점이 다르다. 이미지 모델은 한 장만 낸다.
3. 슬라이드 그림: 예시 풀이는 Roger 테니스공(답 11), 실제 질문은 cafeteria 사과(23-20+6 = 9). 표준 프롬프팅 출력 27(오답), CoT 출력 9(정답). 둘 다 사과 문제의 모델 출력.
4. Maze: 5x5, 7x7, 9x9, irregular. 프롬프트 "빨간 원이 흰 길을 따라 미끄러져 초록 원에서 멈춘다". Veo 3, Veo 2, Nano Banana(이미지), Gemini 2.5 Pro(I2T, T2T). 지표 Pass@k(k=1~10).
5. k=10 라벨 값: 5x5 Veo 3 78 / Nano 74 / Gemini T2T 92 / Veo 2 14; 7x7 Veo 3 38 / Nano 40 / T2T 72; 9x9 Veo 3 12 / Nano 22; irregular Veo 3 75 / 나머지 0.
6. 비판적 해석: 정사각 grid에서는 Nano Banana가 비슷하거나 높고(7x7 40 vs 38, 9x9 22 vs 12), ASCII 텍스트 입력 Gemini가 더 높다. 비디오 우위는 irregular(75 vs 0)에서 가장 뚜렷. 따라서 "image model보다 좋다"는 시공간 추론이 더 필요한 문제에서 성립한다고 쓰는 것이 안전. Veo 2는 작은 미로도 못 풀고, Veo 3는 multiple attempts의 이득을 본다.
7. success rate(p.9) = 12회 반복 성공 비율(평균). pass@k = k번 중 하나라도 성공한 비율.
8. (일) 독립이면 pass@k = 1-(1-p)^k. p=0.2: pass@1 = 0.20, pass@5 = 1-0.8^5 = 0.672, pass@10 = 1-0.8^10 = 0.893. 실제 시도는 독립이 아닐 수 있어 근사.

**채점 루브릭(15).** CoT/CoF 중간 단계 차이 (3) / 27, 9, 11의 정확한 구분 (2) / maze 설정 (2) / irregular 우위 + grid에서의 반례를 포함한 비판 (3) / success rate와 pass@k 구분 (2) / 0.672, 0.893 계산과 독립 가정 한계 (3).

**흔한 오답.** (a) 27을 Roger 문제의 답으로 서술. (b) "모든 미로에서 비디오가 압도"라고 단정. (c) pass@5를 5 x 0.2 = 1.0으로 계산(확률 단순 합산 오류). (d) pass@k 그래프가 오르는 이유를 모델이 학습해서라고 설명(여러 번 시도하는 설정 때문).

---

### 문제 4-4 (배점 15점)
**질문.** Veo 3 zero-shot의 한계 세 가지와 GenCeption의 대응을 설명하라. p.16 도식에서 어떤 부품이 frozen이고 어떤 부품이 학습되는지, dense와 sparse의 출력 경로 차이, "진짜 head-free는 아니다"의 의미를 논하라.

**모범답안.**
1. 한계(p.13): (a) 어느 프레임을 최종 output으로 쓸지 불명확, (b) native mask/depth/coordinate 출력 불가, (c) task-specific 대체 불가(성능 하락).
2. 구조(p.16): Input Video -> VAE Encoder(frozen) -> video tokens; Target Task 텍스트 -> Text Encoder(frozen) -> text tokens; Learnable Tokens(학습) -> 셋 모두 Pretrained DiT(학습, t=0, one forward pass)로. 출력 video tokens -> VAE Decoder(frozen) -> dense 결과 영상(normal, depth, foreground/open-world segmentation, DensePose, camera raymap). 출력 learnable tokens -> MLP(학습) -> 2D/3D keypoints, camera pose.
3. 대응 (a): single forward pass로 출력이 고정. (b): dense는 RGB 비디오 + 이미지 레벨 loss, sparse는 learnable token + MLP decoder로 정량적, discrete 값 출력. (c): post-training으로 DepthAnything V3, SAM3, VGGT Omega, Sapiens-2B 등과 비교해 대체로 좋은 쪽(p.20).
4. "하나의 아키텍처, 하나의 loss"를 표방하나 sparse용 MLP decoder가 추가되어 task-specific 요소가 남는다(발표자 의견, 녹취 14:27). sparse의 loss 종류는 확인 불가.
5. 남는 문제: 14B 비용(p.26).

| Veo 3 한계 | GenCeption 대응 |
|---|---|
| 프레임 선택 불명 | single forward pass |
| mask/depth/coordinate 불가 | dense = RGB + 이미지 loss, sparse = token + MLP |
| 대체 불가(성능) | post-training으로 SOTA급 |

**채점 루브릭(15).** 한계 3가지 (3) / 구조 블록과 frozen/학습 구분 (4) / single-pass와 t=0의 이유 (2) / dense vs sparse 경로 (3) / head-free 비판을 발표자 의견으로 구분 (2) / 비용 (1).

**흔한 오답.** (a) VAE와 text encoder도 학습된다고 서술(슬라이드 아이콘은 frozen). (b) GenCeption이 head가 전혀 없다고 서술. (c) t=0을 "시간 0초 프레임"으로 해석(슬라이드는 한 번 통과를 뜻하는 것으로 읽힘). (d) Veo 3를 파인튜닝했다고 서술(GenCeption은 Wan 2.1).

---

### 문제 4-5 (배점 15점)
**질문.** GenCeption이 "비디오 생성 사전학습은 재사용 가능한 spatio-temporal prior를 갖는다"를 뒷받침하는 실험 증거를 세 가지 이상 들고, 학습 데이터 구성과 data efficiency, backbone 표 수치를 포함해 설명하라. 증거의 한계도 쓰라.

**모범답안.**
1. 데이터(p.18): 다양한 label이 한꺼번에 있는 dataset은 만들기 어려워 Blender 합성 데이터만 100%, 한 scene에서 RGB, depth, normal, mask, pose, camera label 획득, 약 7,500 비디오("되게 적은 양"). 7.5K 비디오 = 0.9M 프레임(p.21).
2. 증거 1, data efficiency(p.20, 근사): Wan 14B(1.23M frames) AbsRel 약 0.07 vs DepthAnything V3(200M) 약 0.095. 200M/1.23M = 약 163배 적은 프레임. 단 VGGT Omega(600M)는 약 0.067로 비슷하거나 약간 낮다.
3. 증거 2, backbone(p.21, 같은 7.5K 비디오): 평균 AbsRel V-JEPA-H 0.281, VideoMAE V2-H 0.175, V2-G 0.154, Wan 2.1-S 0.122, Wan 2.1-L 0.093. 0.281/0.093 = 3.02배. 생성 백본이 표현학습 백본보다 낮은 오차.
4. 증거 3, 레이어 이전량(p.22): 0/8/16/24/32/40층(0/20/40/60/80/100%)을 이전. 이전할수록 loss가 빨리 떨어지고 scratch(0층)는 높게 머문다.
5. 증거 4, generalization(p.24): single human 합성 영상 학습 -> multiple instances, unseen categories(동물)에서 동작(정성 결과).
6. 한계: 모델 크기, 데이터, 사전학습이 섞여 "프레임 수/사전학습만의 효과"를 분리하지 못함; 그래프의 값은 눈으로 읽은 근사; generalization은 정량 수치 없음; p.22는 학습 loss 속도이며 최종 성능 증명은 아님.

**채점 루브릭(15).** Blender 100%, 7,500, 라벨 종류 (2) / 200M vs 1.23M 약 163배와 VGGT 단서 (3) / p.21 표 수치와 Wan > V-JEPA, VideoMAE (3) / p.22 레이어 이전 실험과 scratch 논리, 슬라이드 범례 단계(0~40) (3) / generalization (2) / 한계 인식 (2).

**흔한 오답.** (a) 레이어 이전을 10/20/40층 25/50/100%로 서술(슬라이드 범례는 0/8/16/24/32/40). (b) "Wan 14B가 모든 모델을 이긴다"(VGGT Omega 반례). (c) V-JEPA가 틀린 모델이라고 결론(이 조건의 ablation 결과일 뿐).

---

### 문제 4-6 (배점 18점)
**질문.** Joint training(Generalist)이 항상 이득이 아니라는 결과를 설명하고, 발표자의 한계 제기(계산 비용, RGB 출력의 한계, interface 통일)를 종합해 "비디오 모델이 vision foundation model의 해답인가?"를 논하라. 비용 수치와 표의 해석상 주의점을 포함하라.

**모범답안.**
1. 결과(p.23) 슬라이드 요약: Specialist-L -> Generalist-L에서 Depth 하락, Camera pose 하락, Foreground seg 향상, 3D keypoint 크게 하락.
2. 표 수치(읽을 수 있는 것): Depth Sintel AbsRel 0.130 -> 0.156(+20%), Goliath 0.008 -> 0.011, Camera ATE 0.050 -> 0.062(+24%), RPE-R 0.464 -> 0.485, Normals Hi4D 10.99 -> 11.47, 반면 Normals Sintel 29.7 -> 29.3(소폭 향상).
3. 주의: 표에서 Generalist의 3D keypoint(EMDB) 칸은 "~"이고 foreground seg Generalist 수치는 가려져 있어, 이 두 항목은 슬라이드 요약 글과 발표자 발언에 의존한다(확인 불가).
4. 해석: 발표자 추측은 3D keypoint가 RGB 레벨 task와 성격이 달라 gap이 커서 하락했다는 것(논문 확인 불가). (일) negative transfer.
5. 비용(p.26): SAM 약 1.1B vs Wan2.1 14B -> 14/1.1 = 12.7배(녹취 "거의 13배"). VRAM, 속도 문제. 속도는 발표자 기억에 근거해 확인 불가. "배보다 배꼽이 커진다".
6. RGB 한계: 모든 vision task의 출력을 RGB로 표현할 수 없어 token + MLP를 추가했지만 RGB task와 joint training하면 성능이 하락.
7. Interface 통일: NLP처럼 입출력 형태를 항상 같게 하려면 RGB 출력 video model로는 부족. 발표자의 대안은 reasoning + generation이 모두 가능한 모델(예: NVIDIA Cosmos 3): RGB 출력은 generation, 비RGB는 텍스트 reasoning에서.
8. 종합: 두 논문은 "비디오 생성 모델이 world prior를 가졌다"는 존재 증명이지만 효율(12.7배), 출력 표현, joint 간섭 때문에 NLP식 통일에는 미도달. 토론 부분은 발표자 의견임을 명시.

**채점 루브릭(18).** joint 결과 방향(향상 1, 하락 3) (3) / 표 수치 1~2개와 Normals Sintel 같은 예외 인식 (3) / "~" 칸의 한계 인식 (2) / 14/1.1 = 12.7배 (2) / RGB 한계와 sparse joint 하락 연결 (3) / interface 통일 비판과 Cosmos 3 대안 (2) / 발표자 의견과 슬라이드 사실 구분 + 균형 잡힌 결론 (2) / negative transfer 개념 (1).

**흔한 오답.** (a) 비용 12.7배를 "속도 12.7배 느림"으로 서술(파라미터 비율). (b) Generalist가 모든 task에서 하락한다고 서술(foreground seg는 향상, Normals Sintel은 소폭 향상). (c) Cosmos 3 대안을 슬라이드 사실로 단정(발표자의 생각).

---

### 문제 4-7 (신규, 배점 10점, 계산/해석형)
**질문.** (1) 정답 depth [2.0, 2.0, 3.3], 예측 [2.2, 1.5, 3.0]일 때 AbsRel을 구하라. (2) p.21 표에서 Wan 2.1-L(14B)의 평균 AbsRel이 V-JEPA-H 대비 몇 % 낮은가? (3) 어떤 task의 success rate가 0.5(12회 기준)일 때 pass@3(독립 가정)은?

**모범답안.**
1. 각 픽셀의 |예측-정답|/정답 = 0.2/2.0 = 0.10, 0.5/2.0 = 0.25, 0.3/3.3 = 0.0909. 평균 = (0.10+0.25+0.0909)/3 = 0.147.
2. 1 - 0.093/0.281 = 0.669 -> 약 67% 낮다 (3.02배 차).
3. 12회 중 6회 성공이므로 p=0.5. pass@3 = 1 - 0.5^3 = 0.875 (독립 가정, 근사).

**채점 루브릭(10).** (1) 정의와 계산 4점 / (2) 계산 3점 / (3) 계산과 독립 가정 언급 3점.
**흔한 오답.** AbsRel 분모에 예측값을 쓴다; "3.02배"와 "67% 낮다"를 혼동한다; pass@3 = 3 x 0.5로 계산.
