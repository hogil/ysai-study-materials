# 매핑: 02_flowmatching (flowmatching.pdf, 57p)

범례: 타임스탬프는 CLOVA 전사 파일의 `mm:ss` / `h:mm:ss` 블록 헤더. 전사는 오인식이 많아 내용 기준으로 매칭함.
Week3 전사의 슬라이드 순서와 강의 순서가 거의 일치한다(강의일 2026-09-14, 74분 57초).

| 전사 파일 | 타임스탬프 / 줄 | 대응 슬라이드 | 내용 요약 | 신뢰도 |
|---|---|---|---|---|
| Week3/week3_lecture_transcript.md | 00:10 ~ 01:07 (L11-20) | p1-3 | 오늘은 플로우 매칭; NeurIPS 2024 튜토리얼 슬라이드; "flow-based model != flow matching" | 높음 |
| Week3 | 01:07 ~ 03:10 (L21-32) | p3-4 | 확산 모델 forward/reverse 용어, 경로가 휘어 학습이 어려움 | 높음 |
| Week3 | 03:10 ~ 04:20 (L32-36) | p5 | score 정의, score matching | 높음 |
| Week3 | 04:20 ~ 06:14 (L37-48) | p6-7 | source/target, 연속시간 Markov process | 높음 |
| Week3 | 06:14 ~ 09:10 (L49-64) | p7-8 | 휘어진 경로 vs 직선 경로, 샘플링 NFE(네트워크 50번 호출) | 높음 |
| Week3 | 09:10 ~ 10:35 (L65-73) | p9 | marginal probability path (주사위 비유) | 높음 |
| Week3 | 10:35 ~ 12:15 (L73-83) | p10-12 | flow = warping psi_t, X_t = psi_t(X_0) | 높음 |
| Week3 | 12:29 ~ 16:38 (L86-111) | p11-13 | velocity u_t, ODE, "velocity가 p_t를 생성", FM의 두 파트(train/sample) | 높음 |
| Week3 | 16:38 ~ 20:08 (L111-137) | p14-16 | 선형 보간, 파이썬 코드(2D, 10000 iter), target = x1-x0 | 높음 |
| Week3 | 20:08 ~ 24:49 (L137-163) | p17-20 | 조건부 flow로 전체 flow 구성, marginalization trick | 높음 |
| Week3 | 24:49 ~ 26:53 (L164-178) | p19-20 | FM loss와 CFM loss 동치, "이것만 기억" 요약 | 높음 |
| Week3 | 26:53 ~ 29:29 (L178-197) | p21-22 | 이미지(고차원) 확장, image-to-image translation(사람얼굴->고양이) | 높음 |
| Week3 | 29:39 ~ 32:18 (L198-221) | p23-26 | conditioning(클래스 레이블), 하나의 네트워크로 모든 조건 | 높음 |
| Week3 | 32:18 ~ 33:34 (L222-234) | p27-30 | conditioning 예시, classifier-free guidance | 높음 (p28 CFG는 짧게만 언급) |
| Week3 | 33:34 ~ 36:08 (L234-248) | p31-34 | FM도 여전히 휨; 직선 불가능한 이유, one-step vs iterative | 높음 |
| Week3 | 36:08 ~ 38:09 (L248-262) | p34-37 | 무작위 coupling 시 교차(crossing), 평균 velocity | 높음 |
| Week3 | 38:09 ~ 42:39 (L262-282) | p38-41 | reflow(rewiring), transport cost 감소, 삼각부등식, 반복 시 직선화 | 높음 |
| Week3 | 42:39 ~ 45:05 (L283-297) | p42 | marginal preserving (in/out flow 동일) | 높음 |
| Week3 | 45:05 ~ 47:45 (L298-310) | p43-45 | FLUX / FLUX.1 Kontext 예시 | 높음 |
| Week3 | 47:45 ~ 51:22 (L311-335) | p46 | discussion: 이미지/비디오에서 얼마나 직선인가, reflow 오차 | 추정 |
| Week3 | 51:27 ~ 55:30 (L336-372) | p32,38 (직선화 목적) | 학생 질문 "왜 직선화?" -> 속도 vs 정확도 설명 | 높음 |
| Week3 | 56:12 ~ 1:02:24 (L373-416) | p23-26 (조건/데이터쌍) | 조건 여러 개, 데이터셋 준비 질문 | 추정 |
| Week3 | 1:02:24 ~ 1:08:11 (L417-455) | p47-51 | reflow의 분포 drift, fake pair vs real pair | 높음 |
| Week3 | 1:08:11 ~ 1:09:41 (L455-462) | p52-53 | conic reflow (실 샘플 + 섭동) | 높음 |
| Week3 | 1:09:41 ~ 1:12:27 (L462-472) | p54-55 | curvature, Initial Velocity Delta(IVD) | 높음 |
| Week3 | 1:12:27 ~ 1:14:51 (L473-490) | p56-57 | 실험(LSUN Bedroom), 마무리 | 추정 (전사 훼손) |
| Week2/week2_lecture_transcript.md | 11:33 ~ 12:46 (L89-95), 21:00 ~ 24:25 (L144-165) | p4-6, p32 (개요) | 확산 모델 직관, "수학적으로 diffusion=flow matching"이라는 언급, 다음 시간 예고 | 높음 (개요/예고 수준) |
| Week7/week7_lecture_transcript.md | 00:53 ~ 02:16 (L16-22) | p6, p14-16 | 복습: 쉬운 분포->생성 대상 함수, velocity 학습, 선형 보간 | 높음 |
| Week8/week8_lecture_transcript.md | L165, L216-234 | (없음, 응용) | 비디오 forcing에서 flow matching loss를 프레임별로 사용 | 추정 (이 덱의 직접 범위 아님) |
| Week4/week4_lecture_transcript.md | L303 | (없음) | "지난 시간 flow matching 모델의 velocity로 생성" 언급 | 추정 |

슬라이드 범위 메모: p4-5 슬라이드는 이미지/히트맵 위주라 전사로 보완. p44-45는 FLUX 이미지, p56은 표 이미지.
