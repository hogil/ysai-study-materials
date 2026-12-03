# Multimodal 5주차 정리 (Video Models are Zero-shot Learners and Reasoners / GenCeption)

- 근거: `Multimodal/Week5/week5_lecture_transcript.md` (CLOVA 자동전사, 오인식 교정해 해석) + `Week4/GenCeption.pdf` (5주차 슬라이드 없음, 주제가 일치하는 4주차 GenCeption.pdf로 매칭; `video models.pdf`는 HARIVO/inflation/Part1~2 내용이라 이 주차와 무관)
- 이 주차는 교수 출장으로 대학원생(Kyungmook Choi) 대리 발표, 퀴즈 주차. 녹음은 발표 도중부터 시작. 25:37 이후는 잡담이라 시험과 무관.
- 약칭: "Video-zero-shot" = Video models are zero-shot learners and reasoners (Veo 3, 2025.09), "GenCeption" = Video Generation Models are General-Purpose Vision Learners (Google DeepMind). 녹취의 "젠셉션/제네스 패션" = GenCeption.

## 0. 이 녹취가 실제로 다룬 PDF 목록 (Multimodal 전체 PDF를 내용으로 대조)
- **주 자료: `Week4/GenCeption.pdf` (26p)** -- 녹취 전체(Video-zero-shot + GenCeption)가 이 PDF 순서와 1:1로 일치. 5주차 폴더에는 PDF 없음.
- 보조: `Week7/멀티모달및비디오 world models.pdf` p.22-28 (Cosmos 3, "Reasoner에서 초기화", One model) -- 녹취 23:41-24:54의 Cosmos 3 언급과 대응(발표자가 간단히 언급만 함).
- 무관 확인: `Week4/video models.pdf`(HARIVO/inflation, 조건 입력 등), `Week2/intro`, `Week3/flowmatching`, `Week8/forcing`, `Week9/physical ai`, `Week10/audio-video`, `Week11/vlm` -- 녹취 내용과 주제 불일치. (Week9 p.2 강의계획에 "Video Models are General-Purpose Vision Learners" 항목이 있어 이 주차가 그 회차임을 확인.)

## 1. 【최우선】 녹취록 ↔ 슬라이드 매칭표 (슬라이드 = GenCeption.pdf)

| 녹취 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:00-01:27 (길게) | NLP는 objective(next-token)와 interface(프롬프트 입력-텍스트 출력)를 통일해 하나의 파운데이션 모델로 다양한 task 수행. CV는 SAM(세그), Depth Anything(깊이), YOLO(검출)처럼 task마다 별도 backbone/head/loss | p.2 (NLP), p.3 (NLP vs CV) |
| 01:27-02:30 | 범용 비디오 파운데이션 모델의 조건 3가지: 시공간/월드 prior, vision-language alignment(자연어 지시 수행), 데이터·모델 scalability -> 비디오 생성 모델이 이를 만족 | p.4 |
| 02:30-03:48 | 두 논문 공통 가정: 대규모 text-to-video 학습 모델이 재사용 가능한 시공간 prior를 학습. 1편은 "능력 검증"(prompting only), 2편(GenCeption)은 "활용 가능한 형태로 만들기"(post-training) | p.5 |
| 03:48-05:13 | Video-zero-shot: Veo 3에 fine-tuning/head 없이 입력 이미지(첫 프레임)+텍스트 프롬프트만 주면 edge detection 등을 영상 생성 과정(프레임)으로 풀어냄 | p.6, p.7 |
| 05:13-06:05 | 성능 수치보다 "이런 것도 가능"을 보여줌. 과제 계층: perception(segmentation/edge/keypoint), modeling(물리), manipulation(editing), reasoning(미로/길찾기 등) | p.8 |
| 06:05-07:40 (길게) | edge detection은 쉬워 success rate 높음(슬라이드 0.92), semantic segmentation은 high semantic 요구라 낮음(0.33). 같은 perception이라도 task 편차 큼. rigid body vs soft material 등 물성 차이를 반영 = dynamics prior | p.9 (perception), p.10 (modeling) |
| 07:40-08:11 | stylization/colorization 등 같은 interface로 다양한 editing 가능, 일부만 바꾸기는 어려움 | p.11 (manipulation) |
| 08:11-09:36 (길게) | Chain-of-Frames(CoF): LLM의 CoT처럼 프레임을 순차 생성하며 시공간 추론. 미로찾기에서 이미지 모델(Nano Banana, Gemini 2.5)보다 비디오 모델이 우수 | p.12 |
| 09:36-11:09 | Video-zero-shot 요약+한계: frozen model 하나 + prompting으로 다양한 task. 한계: 어느 프레임을 최종 답으로 쓸지 불명확(마지막이 정답 아닐 수 있음), mask/depth/coordinate 같은 정확한 수치 출력 불가, 성능이 낮아 task-specific 모델 대체 불가 | p.13 |
| 11:09-12:35 | GenCeption 동기: 앞 논문이 능력 확인이라면 실제 task에 쓸 성능을 내도록 적용. 전작 Vision Banana: image generator(Nano Banana)를 fine-tuning해 segmentation/depth 등을 하나의 통합 모델+통합 loss로 SOTA급 달성 | p.14, p.15 |
| 12:35-13:25 | 비디오 모델은 생성이 느려 one-step으로 단순화해 fine-tuning: Video DiT -> single-pass(feed-forward) perceiver | p.16 |
| 13:25-15:25 (길게) | Task customization: 모든 vision task를 하나의 아키텍처+하나의 loss(이미지 레벨 loss). Dense task(depth, normal, segmentation)는 RGB 출력, sparse task(2D/3D keypoint, pose)는 learnable token+MLP decoder. 따라서 완전한 head-free는 아님(발표자 견해) | p.17 |
| 15:25-16:32 | 데이터: 여러 label이 한 비디오에 다 있는 dataset은 구하기 어려움 -> Blender 합성 데이터 100%, 약 7,500 videos(적은 양). 한 scene에서 RGB/depth/normal/mask/pose/camera label 모두 획득 | p.18 |
| 16:32-17:19 | 적은 데이터로도 기존 모델보다 좋거나 동급 = data efficiency, SOTA generalist | p.19, p.20 |
| 17:19-18:04 | backbone ablation: V-JEPA, VideoMAE(표현학습형)보다 Wan 2.1 비디오 생성 backbone이 depth error 낮음. (녹취상 "월드 모델이 의미를 잘 담는다는 주장 vs 실험은 생성 backbone이 더 좋음"이라는 논지) | p.21 |
| 18:04-19:10 | Wan 2.1의 pretrained layer를 더 많이 transfer(전체 약 40 layer 중)할수록 loss가 빨리 줄고 학습 잘 됨 -> 비디오 생성이 reusable spatio-temporal prior 보유 | p.22 |
| 19:10-19:44 | Joint training이 항상 좋은 건 아님: Specialist-L vs Generalist-L. depth, camera pose, 3D keypoint 하락(3D keypoint 크게), foreground segmentation은 향상 | p.23 |
| 19:44-20:59 | Generalization: single human 합성 데이터로 학습해도 multiple instance, unseen category(동물)에서 동작 | p.24 |
| 20:59-22:14 | 요약: 비디오 생성 모델은 픽셀 생성기가 아니라 world를 배운 general-purpose vision learner. Video-zero-shot = prompting으로 시연, GenCeption = fine-tuning으로 단일 feed-forward가 task-specific 모델 대체 | p.25 |
| 22:14-24:54 (길게, 토론) | 비용: SAM 약 1.1B vs Wan2.1 약 14B(약 13배), SAM 1장 1초 미만 vs 비디오 분 단위. 모든 출력이 RGB가 아님 -> token/MLP 추가했으나 RGB와 joint 학습 시 성능 하락 -> interface 통일이 목적이면 RGB 출력 비디오 모델만으론 부족. 대안: Cosmos 3(LLM+비전 통합, RGB는 generation으로, 그 외는 text reasoning으로 출력) | p.26 (Cosmos 3 언급은 Week7 world models.pdf p.22-28 참조) |

## 2. 시험 단서
- 녹취에 "중요/시험/꼭/나온다/과제" 같은 발언은 없음(대리 발표). 시험 단서는 발표자가 강조한 구조에서 추정: 두 논문의 대비(검증 vs 활용, prompting vs fine-tuning), 한계점, 마지막 토론(비용·RGB 한계).
- 이 주차는 퀴즈 주차라는 메모(녹취 헤더)가 있음. 퀴즈 범위 단서는 녹취에 없음.
- 슬라이드가 강조한 문장: "NLP는 objective와 interface를 함께 통일했다", "성능보다는 다양한 zero-shot task가 가능한 게 중요 -> success rate 측정"(p.8).

## 3. 핵심 개념
- NLP vs CV: NLP는 objective(next-token prediction)+interface(프롬프트)+하나의 shared backbone 통일. CV는 specialized backbone+head+loss(SAM, Depth Anything, YOLO).
- 범용 비디오 파운데이션 모델 요건: spatio-temporal/world prior, vision-language alignment, scalability.
- Video-zero-shot: Veo 3 frozen, no fine-tuning, no task-specific head, 입력(첫 프레임 이미지+task 프롬프트) -> 8초 영상(답이 프레임). 평가는 success rate(12회 반복 중 성공률).
- 능력 계층: Perception -> Modeling -> Manipulation -> Reasoning. 슬라이드 구분: perception(segmentation, edge, keypoint), modeling(물리, world state), reasoning(maze, navigation, symmetry, rule extrapolation), manipulation(editing, reposing, tool use simulation).
- Chain-of-Frames(CoF): 프레임을 순차 생성하며 시공간 추론(LLM의 CoT 유사), reasoning에서 image model보다 좋음.
- GenCeption: Video DiT를 fine-tuning해 single-pass(one forward pass) perceiver로 변환. Dense는 RGB 출력, sparse는 learnable token+MLP decoder. 하나의 아키텍처, 하나의 loss. Blender 합성 7,500 videos 100%.
- 결과: Wan2.1 backbone > V-JEPA, VideoMAE (depth error). pretrained layer 많이 이식할수록 좋음. Joint training은 task에 따라 이득/손해.
- 수식은 이 주차에 없음.

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
- 슬라이드에만(또는 거의 안 다룸): p.2 NLP 구조 도식의 세부, p.15의 "Specialized model 대신 Unified model+unified loss(w/ specialized heads)" 문구 자체, p.21의 V-JEPA/VideoMAE 명시.(녹취는 이름이 오인식됨)
- 녹취에만: SAM 1초 미만 vs 비디오 분 단위 속도 비교, "배보다 배꼽" 비용 논평, 3D keypoint 하락 원인에 대한 발표자 추측(RGB 계열과 성격이 달라서), "완전 head-free 아님" 평가, 미로찾기에서 이미지 모델과의 비교 모델명(Nano Banana, Gemini 2.5), 26+35 덧셈의 CoT 비유.
- 주의: 녹취 17:19의 "V-JEPA/VideoMAE" 및 "월드 모델" 문장은 자동전사 오류가 심해 해석 추정.

## 5. 예상 문제
1. NLP와 CV의 통합 정도 차이를 objective와 interface 관점에서 설명하라. 정답: NLP는 next-token prediction objective와 프롬프트 interface를 통일해 한 모델로 다양한 task를 수행. CV는 SAM, Depth Anything, YOLO처럼 task마다 별도 backbone/head/loss.
2. Video-zero-shot과 GenCeption의 차이를 적용 방식과 목적 중심으로 서술하라. 정답: 전자는 Veo 3를 fine-tuning 없이 prompting만으로 능력을 검증(zero-shot). 후자는 Video DiT를 fine-tuning해 단일 feed-forward 모델로 task-specific 모델을 대체하도록 활용.
3. Chain-of-Frames란 무엇이며 왜 reasoning에 유리한가? 정답: 비디오 모델이 프레임을 순차 생성하며 시공간 추론을 하는 것(LLM CoT에 대응). 미로찾기 등에서 image model보다 우수.
4. Video-zero-shot의 한계 3가지를 쓰라. 정답: 어느 프레임을 최종 출력으로 쓸지 불명확, mask/depth/coordinate 같은 정확한 수치 출력 불가, 성능 낮아 task-specific 모델 대체 불가.
5. GenCeption이 완전히 head-free가 아닌 이유와 joint training 결과를 설명하라. 정답: dense task는 RGB 출력이지만 sparse task(2D/3D keypoint, pose)는 learnable token+MLP decoder를 추가했기 때문. Joint training(Generalist)은 depth, camera pose, 3D keypoint가 하락하고 foreground segmentation은 향상.
