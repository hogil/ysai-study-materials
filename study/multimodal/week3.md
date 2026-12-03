# Multimodal Week 3 정리 (Flow Matching / Rectified Flow)

근거: `flowmatching.pdf`(57p; 수식은 대부분 이미지라 텍스트 추출은 키워드 수준), `week3_lecture_transcript.md`(74:57, CLOVA 오인식 심함 -> 문맥 교정). 슬라이드 매칭은 키워드 대조 + 흐름 기반이라 다수 '추정'.

## 1. 【최우선】 녹취록 - 슬라이드 매칭표

| 녹취 | 내용 요약 | 매칭 슬라이드 (flowmatching.pdf) |
|---|---|---|
| 00:10-01:07 | 구성: Flow matching 이론 -> Rectified flow. 슬라이드 상당수는 NeurIPS 2024 튜토리얼(Flow Matching for Generative Modeling) 출처, 불필요 내용 많음. 지난 학기 "flow-based model(normalizing flow)"과 flow matching은 다르다 | p.1-3 (Disclaimer: Flow-based models != flow matching) |
| 02:12-04:20 | Diffusion의 forward(퍼뜨리기=diffusion process)/reverse(노이즈 제거=generative process) 용어 정리. 이 경로는 구부러져 학습/샘플링이 어려움. Score = x의 확률 p(x)를 올리는 방향, 이를 theta 네트워크로 학습 = score matching | p.4(forward/reverse), p.5(Diffusion = Score matching, 고확률 방향) |
| 04:20-06:14 | 설정: 샘플링 쉬운 source 분포 -> 데이터 target 분포로 보내는 함수 찾기. 연속 시간 Markov process, 시간 t를 0(source)~1(data)로. 한 번에 한 스텝 t -> t+h | p.6(easy-to-sample source / data target), p.7 |
| 06:51-09:10 | 구부러진 경로(곡선) 문제: 학습한 score가 휘어 있으면 많은 step(예: 50번 네트워크 호출) 필요 -> 직선 경로를 원함. diffusion은 이게 잘 안 됨 | p.7(curved/jaggy path), p.8(straight path) |
| 09:10-10:35 | **Marginal(주변화) 보존**: 주사위/동전 비유로 marginalize 설명. 시간 t를 고정하면 x의 분포 p_t가 경로 따라 항상 확률분포(적분=1)여야 함. 식을 자유롭게 설계 못하는 이유 | p.9 (For frozen t, marginal distribution p_t over x should be preserved) |
| 10:35-14:27 | x0(source 샘플)를 walking(flow) 함수로 x_t까지 이동. t -> t+h 형태로 확장, 그 도착점에서의 **velocity(속도장)** 정의. 이 velocity를 앞으로 유도에 계속 사용 | p.10-13 ("jump X0 to Xt", "We will use this!", "We model velocity to sample") |
| 14:27-17:03 | 모델 velocity v_theta(x_t,t)가 실제 velocity에 근접하도록 회귀 학습 -> 학습되면 source에서 시작해 velocity를 따라 적분해 데이터 샘플 | p.13-14 (추정) |
| 17:03-23:16 | 가장 쉬운 구체 설계: **source 샘플 x0와 데이터 x1을 직선으로 연결(interpolation)**. x_t = (1-t)x0 + t x1, 목표 velocity = x1 - x0 (벡터). 코드 몇 줄: 샘플 x0, x1, t 랜덤 -> x_t 계산 -> v_theta(x_t,t)와 (x1-x0) 차이 MSE. 이게 되는 이유 = conditional flow(x1 하나에 조건)를 모든 x1에 대해 평균하면 전체 marginal velocity가 된다 | p.15 (u(x_t,t)=x1-x0, Training), p.16-21 (추정) |
| 23:16-26:53 | Conditional flow matching loss = flow matching loss와 gradient 동일(기억할 핵심은 아님). **핵심 두 가지만 기억**: (1) 양쪽에서 샘플 뽑아 직선 보간 velocity를 회귀 학습, (2) 학습 후 velocity 따라가면 샘플 생성 | p.15-21 |
| 26:53-29:29 | 2D 예 -> 이미지(수천 차원)에도 동일하게 작동. source가 꼭 가우시안일 필요 없음: 사람 얼굴 -> 고양이 얼굴처럼 두 데이터 분포 사이 변환도 가능(image-to-image translation) | p.22 (Note: image-to-image translation) |
| 29:39-33:34 | **조건(Conditioning)**: 클래스 레이블(예: 허스키/코이)을 조건으로 주면 레이블별 데이터로 학습한 flow가 됨; 전체를 marginalize한 모델의 네트워크에 레이블 입력. 저해상도->고해상도, 텍스트 조건 등 가능. Classifier-free guidance는 diffusion과 동일하게 적용 | p.23(Conditioning and Guidance), p.25(conditioned on a label), p.28(diffusion model CFG 비교 추정) |
| 33:34-36:08 | flow matching도 완전 직선은 불가능: 서로 다른 (x0,x1) 쌍의 직선이 교차하는 지점에서 velocity 평균이 되어 경로가 휘어짐. 그래서 빠른 샘플링 시 오차 | p.32-33 (Straight path / Not straight!), p.34 (corner case: multiple targets) |
| 36:08-39:22 | **Rectified flow / Reflow 도입**: 무작위 쌍으로 학습하면 교차 -> 평균 velocity가 퍼짐. 학습된 flow로 (x0 -> 생성 x1) 새 쌍을 만들면 교차 없이 연결된 쌍(rewired) | p.35-38 (Just flow matching? Good: no crossing / reduced cost; Bad: still iterative) |
| 39:22-42:20 | Reflow 반복: 새 쌍으로 다시 학습 -> 경로 더 직선, 이동 거리(transport cost) 감소. 삼각부등식으로 cost가 줄어든다는 설명(교차가 없어져 짧아짐). 반복할수록 점점 직선 | p.39 (Reflow: rewired without crossing, new pairs, straight!), p.40 (Property - Reducing transport cost, triangle inequality), p.41 (Straightness) |
| 42:39-45:05 | Reflow 후에도 **marginal preserving**(p(Z1)=p(X1)) 성립: 흐름의 in/out이 같다는 개념적 설명 | p.42 (Marginal preserving: p(Z1)==p(X1)) |
| 45:05-47:45 | 응용: **FLUX** (현재 최고 수준 이미지 모델) - FLUX.1 dev, **FLUX.1 Kontext**(참조 이미지+텍스트로 편집/맥락 생성: 상품 이미지를 여행지에 배치, 치마만 추출 등) | p.43-45 (FLUX), reference [2506.15742 Kontext] p.57 |
| 47:45-49:46 | 이미지/비디오는 latent 공간에서 flow matching 수행(latent). 논의: 이미지/비디오에서 flow가 얼마나 직선인가? reflow로 인한 오차? | p.46 (Discussion points: 2D ok, images and videos? Error due to reflow?) |
| 49:46-55:30 | **학생 질문**: 직선화는 비용 절감용인가, 품질에도 도움인가? 답: 스텝 수가 같을 때(예: 4 step) 곧은 flow는 오차가 적어 더 정확/선명. 곧은 flow가 아니면 4번만 가면 오차 큼. 직선화는 "정확/화질 향상"이 아니라 "적은 step에서도 오차 적게" | p.32, p.38 |
| 56:12-1:02:24 | 질문: 조건 여러 개(텍스트+이미지) 가능, 같은 조건에도 랜덤 요인 따라 결과 다름. 데이터셋(조건-이미지 쌍)을 미리 준비해야 함; 대기업은 데이터셋 공개 안 하는 경우 많음 | p.23-25 (추정) |
| 1:02:24-1:09:41 | **연구실 업그레이드(Balanced/Conic Reflow)**: Reflow는 오차 누적(1-rectified flow가 target을 완벽히 못 맞춤) -> fake pair(생성 이미지)만 쓰면 target 분포가 생성 샘플 쪽으로 drift. 1-step 품질은 좋아지나 multi-step 품질은 열화. 해결: real pair(실제 데이터)를 같이 사용, real 샘플에 perturbation(Slerp 기반 conic operator) 후 supervision | p.47-53 (Original reflow drift, Distribution drift degrades full-step, Fake/Real pair, Conic Reflow) |
| 1:09:41-1:13:25 | 측정 지표: **Curvature**(경로가 직선에서 벗어난 평균 정도), **Initial Velocity Delta(IVD)**(t=0 첫 velocity 차이; 작으면 1-step 샘플이 맞음). 결과: 기존 reflow보다 conic이 curvature/IVD 개선, 소규모 데이터(LSUN Bedroom 256x256) 실험 | p.54-56 (Curvature and IVD, Straightness and IVD, LSUN-Bedroom), p.57 [2510.25229 Balanced conic rectified flow] |

## 2. 시험 단서
- 녹취에 "시험/꼭/중요" 키워드의 직접 발언은 확인되지 않음(자동전사 손상 가능).
- 26:11: "이 정도만 기억하면 된다 - 양쪽에서 샘플 뽑아 보간 velocity를 학습하는 것, 그리고 학습된 velocity 따라가면 샘플이 나온다. 이 두 개만 기억하면 핵심" (사실상 가장 강한 강조).
- 25:25-26:11: 조건부 flow matching loss와 일반 loss가 동치라는 내용은 "기억해야 할 중요 사실은 아니다"라고 명시.
- 00:10 / 21:00(2주차): 수식 유도를 깊게 하지 않고 개념 위주; 슬라이드 중 튜토리얼 내용은 불필요한 것 많음.
- 퀴즈 1은 4주차 이후(강의계획 p.3): 이 주차 개념(직선 보간, velocity, reflow)은 퀴즈 후보로 추정.

## 3. 핵심 개념/수식
- 용어: forward = diffusion process(퍼뜨림), reverse = generative process(복원). "Flow-based model(normalizing flow) != flow matching".
- Score = grad_x log p(x) 방향(확률 높은 쪽). Score matching = 이를 네트워크로 학습.
- Flow matching 목표: source(쉬운 분포) p0 -> target(데이터) p1로 가는 velocity field v(x_t,t) 학습, 샘플링은 ODE 적분(x_{t+h} = x_t + h v).
- Marginal preserving: 모든 t에서 p_t가 유효한 확률분포가 되도록 경로 설계.
- 단순 선형 보간: x_t = (1-t)x0 + t x1, 목표 velocity u = x1 - x0. Loss = E|| v_theta(x_t,t) - (x1 - x0) ||^2. Conditional flow(x1 고정)를 평균하면 marginal velocity.
- 경로 직선화가 중요한 이유: step 수 감소(최대 1-step), 같은 step에서 오차 감소.
- 완전 직선 불가: 쌍들의 경로가 교차하는 지점에서 평균 velocity로 휨(corner case: multiple targets).
- Reflow: 학습된 모델로 (x0, 생성 x1) 쌍 재생성 -> 교차 없는 쌍(rewired) -> 재학습. 성질: transport cost 감소(삼각부등식), 직선성 향상, marginal(p(Z1)=p(X1)) 보존. 반복 가능(k-rectified flow).
- Reflow의 한계: fake pair만 쓰면 target distribution drift, multi-step 품질 열화. 해결: Conic Reflow(real pair + Slerp perturbation).
- 지표: Curvature, Initial Velocity Delta(IVD).
- 조건화: class label, 텍스트, 저해상도 등. Classifier-free guidance 적용 가능. FLUX / FLUX.1 Kontext(이미지+텍스트 편집).
- Source가 가우시안이 아니어도 됨(image-to-image translation).

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
- 슬라이드만: p.16-21, 24, 26-27, 29-30 (수식 이미지; 녹취에서는 코드/식 요약만), p.28 diffusion model과의 CFG 비교, p.57 참고문헌(Flow Matching for Generative Modeling 2210.02747, Rectified Flow 2209.03003, FLUX Kontext 2506.15742, Balanced conic rectified flow 2510.25229).
- 녹취만: 주사위/동전으로 marginalize 설명, "50번 네트워크 호출" 예시, 코드 실행 설명, 학생 질문(직선화의 목적), 조건 다중화, 데이터셋 비공개 이슈, 연구실 연구 배경 서사.

## 5. 예상 문제
1. Flow matching에서 네트워크가 학습하는 대상과 샘플링 방법은? 정답: 시간 t, 위치 x_t에서의 velocity field v(x_t,t). source 샘플에서 시작해 velocity를 따라 ODE 적분(t=0->1)해 데이터 샘플 획득.
2. 선형 보간 flow matching에서 x_t와 목표 velocity는? 정답: x_t=(1-t)x0 + t x1, 목표 velocity = x1 - x0 (loss는 v_theta와의 MSE).
3. 경로를 직선으로 만들면 좋은 이유는? 정답: 적은 step(1~수 step)으로도 오차 없이 생성 가능, 같은 step 수에서 더 정확. (비용 절감 + 같은 step에서 오차 감소)
4. Flow matching으로 완전한 직선을 얻기 어려운 이유와 Reflow의 해결 방식은? 정답: 임의로 짝지은 (x0,x1) 직선이 교차해 교차점에서 velocity가 평균되어 휨. Reflow는 학습된 flow로 (x0, 생성 x1) 새 쌍을 만들어 교차 없는 coupling으로 재학습, transport cost 감소 및 직선화.
5. Reflow를 fake pair만으로 반복할 때의 문제와 Conic Reflow의 해결책은? 정답: 1-rectified flow가 target을 완벽히 맞추지 못해 생성 샘플 쪽으로 분포가 drift -> multi-step 품질 열화(1-step은 좋아짐). Real pair도 함께 쓰고 real 샘플에 Slerp 기반 perturbation(conic operator)을 적용해 supervision. 지표: Curvature, IVD.
