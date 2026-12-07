# ch14 notes, part B (review slides p26-p42, sections 6-9)

Part D가 부록으로 합칠 수 있도록 표 형식으로 썼다. 녹취는 기계 전사(Whisper)이며 시각 표기는 전사 파일의 구간 시작 시각이다.

## (a) 슬라이드별 상태와 가져온 원본

슬라이드 번호가 이 절 목록(SPEC)과 모두 일치했다. 제목 수정은 없다.

| 복습 슬라이드 | 상태 | 가져온 원본/그림 (장, 슬라이드 또는 그림) |
|---|---|---|
| p26 World model | intact (영상의 정지 프레임 한 장, PDF 글자 층의 "same machinery - different interface"는 화면에 없음) | 5장 p9, 5장 diag ladder |
| p27 Action? | intact (키 5개 대 프레임 7장은 개념도, open/closed loop 구분 슬라이드가 복습 덱에 없음) | 5장 p11, p11 crop b, GameNGen Fig.3, DIAMOND Fig.1, 5장 diag action dims |
| p28 Part 3: Interactivity | text-only | 5장 p13(동일), diag attn masks, CausVid Fig.1, diag attn cost |
| p29 Video model vs World model | 왼쪽 의자 영상의 설명 글 없음(정지 사진에서는 결함 안 보임, 수업 중 영상 재생 실패) | 5장 p20, p21, Physics-IQ Fig.4 |
| p30 Training condition != sampling condition | intact (오른쪽 4프레임은 정지 사진, 원인을 보이는 Causal DiT 그림은 없음) | 5장 p17, diag train vs sample, GameNGen Fig.4 |
| p31 Teacher forcing | 약하게 cropped (오른쪽 가장자리와 슬라이드 번호 일부, 그림 캡션 "(a) Teacher Forcing Training" 없음) | 7장 p11 raw 그림, Self Forcing Fig.1(세 패널 전체), 7장 p10 (언어 TF) |
| p32 Diffusion forcing | intact (캡션 "(b)" 있음) | 7장 p12 raw 그림, 7장 p14 (Noise as Masking), CausVid Fig.5 |
| p33 Exposure bias | blurry (낮은 해상도 캡처, 6줄 중 3줄만 남기고 방법 이름을 Model A/B/C로 바꿈) | 7장 p35 raw(6줄 원본), diag exposure curves, GameNGen Fig.7 |
| p34 Self-Forcing | 그림이 매우 작음, 항목 2 "Rolling KV cache"에 그림 없음(picture missing), 파란 글씨가 슬라이드 번호를 가림 | 7장 p18 crop c, diag selfrollout chunks, 7장 p21, p26, diag rolling cache steps, diag speed scatter |
| p35 Why is this important? | text-only | 8장 p6, diag mdp vs updp, diag dyn explosion (8장 p7은 동일) |
| p36 Action adaptation | faded (교수의 강조용 흐림, 해상도 낮음, 짝 슬라이드 "Action Execution"이 복습 덱에 없음) | 8장 p12, diag idm arch, diag inverse dyn toy, UniPi Fig.4, diag open closed |
| p37 Conclusion | text-only | 8장 p21, UniPi Fig.1 (8장 p19는 동일) |
| p38 Overview | intact, 글씨 작고 해설 없음(8장 p28-p34 세부 슬라이드가 복습 덱에 없음) | 8장 p27 crop a/b/c, 8장 p31, 8장 p34 |
| p39 Conclusion | text-only | diag compare pipelines, PhysWorld Fig.6 (8장 p35는 동일) |
| p40 Motion-aware Loss | cropped (맨 아래 문단의 마지막 줄 "with λ as a hyperparameter (we set λ = 1)."가 잘림) | 새 crop 14_crop_b_p40_lostline.png(원본 9장 p8을 200 dpi로 재렌더), 9장 p8 crop b, p7, diag motion weight, Syncphony Fig.6 |
| p41 Audio Sync Guidance | intact (그림이 작음) | 9장 p4(Syncphony 구조), p9 crop a, diag cfg vectors, 9장 p23 |
| p42 CycleSync | intact (기존 지표 실패와 사람 상관의 증거 슬라이드가 복습 덱에 없음) | 9장 p27 crop a, diag cyclesync toy, V-AURA Fig.1, 9장 p26, Syncphony Fig.7, 9장 p28 |

새로 만든 그림은 1개(`figures/14_crop_b_p40_lostline.png`)이고 스크립트는 `tools/v4_ch14_figs_B.py`다.

## (b) 교수가 강조한 부분 (기계 전사, 시각은 구간 시작)

| 시각 | 해당 슬라이드 | 요지 (짧게 줄여 쓴 말, 오인식 가능) |
|---|---|---|
| 06:22 | 전체 | "오늘 짚은 것들에서 반 이상의 문제가 나옵니다" (이 절이 아닌 도입부 발언, 범위는 확정할 수 없음) |
| 20:32 | p26-p27 | 월드 모델은 비디오 모델과 비슷하지만 사용자의 액션을 받고, 미리 다 받지 않고 프레임 하나 생성할 때마다 받는 것이 중요한 차이. "인터랙티비티가 월드 모델의 되게 중요한 점" |
| 21:55 | p28 | 인과성은 attention 마스크로 구현, 실시간, 무한 길이가 중요한 점 |
| 22:41 | p28-p30 | 원래 DiT의 full attention은 이 요건을 만족할 수 없어서 forcing 기법을 설명했다 |
| 23:23 | p29 | 물리적으로 말이 되는 결과가 나와야 한다. 비디오 재생이 안 돼서 죄송하다고 함, physics는 뒤에서 다시 다루겠다고 함 |
| 23:23 | p30-p31 | 학습 때 통으로, 샘플링 때 자기회귀로 하면 말이 안 돼서 맞추는 기법이 forcing. 티처 포싱은 clean GT를 넣는다 |
| 23:23-25:05 | p32 | diffusion forcing은 노이즈 버전을 쓰고 프레임마다 서로 다른 강도의 노이즈를 쓴다 |
| 25:05 | p33-p34 | TF의 문제는 clean 프레임을 조건으로 쓴다는 것, DF도 데이터에서 출발해 노이즈를 먹인 것이라 괴리가 남아 Self Forcing이 학습 중에도 자기 출력을 보게 함 |
| 26:33 | p34-p35 | KV 캐시로 속도를 높였고 "아마 그게 인터랙티브 생성이 가능해진 첫 논문일 겁니다"(스스로 단서를 붙임) |
| 26:33-28:27 | p35 | RL은 환경마다 인터페이스, 보상 함수, 정책 모델이 따로 필요해 일반화가 어렵다 |
| 28:27 | p35 | 비디오는 하나의 인터페이스로 일반화가 쉽고 보상 함수를 따로 정의하지 않아도 된다 |
| 29:28 | p36 | UniPi는 비디오를 만드는 액션을 찾는 모델을 잘 만들고, 액션을 적용해 다시 비디오를 만드는 일을 반복한다 |
| 30:08 | p37 | 비디오는 모든 환경을 다루는 유니버설 인터페이스, 텍스트는 비디오 생성의 조건 |
| 31:52 | p38 | inverse dynamics는 비디오-액션 쌍으로 작은 모델을 학습, 대신 물리 시뮬레이션 환경이 있으면 시뮬레이션에서 효과를 내는 액션을 찾는다. 설명 도중 "제가 까먹었는데... 생각났네"라며 흐름을 되찾음 |
| 34:30 | p39 | "메시지는 대충 비슷해요", 비디오 모델이 결국 할 액션을 지정한다 |
| 35:28 | p40 | 오디오를 입력으로 비디오를 생성하며 새 모달리티가 추가된 것 |
| 36:00 | p40 | 움직이는 영역이 어려우니 loss에 가중치를 더 주는 직관을 loss로 씀, 이웃 프레임 차이가 크면 가중치를 크게 |
| 36:44-37:40 | p41 | 오디오 층을 켠 flow와 끈 flow가 conditional, unconditional 역할이고 (1+w, -w)는 CFG의 식. "외우실 필요 없어요, 대충 생김새만 기억하시면 됩니다" |
| 38:13 | p42 | 입력 오디오와 비디오에서 복원한 오디오가 같은지 보는 지표, 오디오에서 비디오로 갔다가 오디오로 돌아오므로 사이클 싱크 |

시험 범위를 직접 말한 구간은 이 절에서 06:22의 일반 발언 하나뿐이고 구체적인 문항이나 슬라이드를 지목하지 않았다. 이 책은 그 발언을 이 절의 특정 슬라이드 범위로 옮기지 않았다.

## (c) 교수 발언이 슬라이드나 논문과 어긋나거나 불정확한 곳

| 내용 | 정정과 근거 |
|---|---|
| 26:33 Self Forcing이 인터랙티브 생성이 가능해진 "첫 논문" | 스스로 "아마"라고 단서를 달았다. CausVid도 KV 캐시로 첫 프레임 1.3초, 약 9.4 FPS 스트리밍을 보였고, 7장 표에서 CausVid와 Self Forcing chunk-wise의 속도는 같다(17.0 FPS, 0.69초). Self Forcing의 기여는 같은 속도에서의 화질 향상(81.20 -> 84.31)과 학습-추론 일치, rolling cache다 |
| 29:28 UniPi가 액션을 적용하고 다시 비디오를 만드는 반복 | 폐루프 재계획(MPC)이다. 논문 Sec. 3.2는 모든 실험을 개방루프로 했다고 밝힌다(8장 §5의 정정) |
| 28:27 "reward function을 정의할 필요 없다" | 보상 설계가 데이터 선택으로 옮겨 간 것이다. 교수도 8장 §3에서 "어떤 데이터를 모으느냐가 방향을 정한다"고 단서를 달았다 |
| 36:00 이웃 프레임 차이가 크면 가중치를 "크게" | 가중치는 움직임 크기의 제곱이고 첫째 항(원래 loss)이 그대로 남는다. 정확한 가중치는 (1 + λ m^2) |
| 36:44 off-sync 출력이 unconditional output 역할 | 슬라이드는 "오디오를 0으로 하는 것이 아니라 오디오 층을 건너뛴다"고 구분한다. 완전한 무조건 출력은 아니다 |
| 7장 슬라이드 p32(복습 p32) 한국어 메모 "이전 프레임 컨디션에 noisy GT" | 그림에서는 모든 프레임이 각자 다른 노이즈 레벨을 가지고 조건이면서 복원 대상이다. 메모가 부분적으로만 맞다 |
| 전사의 "T2I", "펄싱", "유니파이", "램/웹" 등 | 각각 TF, forcing, UniPi, WAM의 오인식으로 읽힌다. 인용하지 않았다 |

## (d) 불확실한 점

- p33의 Model A, B, C의 방법 이름은 슬라이드와 강의에 없다. A = CausVid, B = Self Forcing은 7장 p35의 줄과 프레임이 같아 보여서 한 추정이고 Model C는 아래 네 줄 중 하나로만 말했다.
- p30 오른쪽 네 장의 시간 순서와 어느 모델의 출력인지는 슬라이드에 없다. "아래쪽이 일관성을 잃었다"는 읽기는 추정이다.
- p29 의자 영상에서 사라진 사람 한 명은 정지 사진으로는 확인할 수 없다(교수의 설명을 믿고 썼다).
- Genie 3의 내부 구조는 공개된 소개 형식이라 이 책이 설명할 수 없다(확인 불가).
- CycleSync의 허용 오차 δ가 논문에서 5 ms와 0.05 s로 모순이고 확정할 수 없다. 표마다 CycleSync 값이 다른 이유(16.48 대 22.04)도 논문이 명시하지 않았다.
- 새 그림 `14_crop_b_p40_lostline.png`는 Week10 원본 PDF 8페이지를 200 dpi로 다시 렌더한 것이고, 원본 슬라이드의 이미지는 래스터라 그 이상의 해상도는 없다.
- p34의 17 FPS는 chunk-wise 값(8장이 아닌 7장 §10.1)이고 frame-wise는 8.9 FPS다. 슬라이드는 어느 쪽인지 적지 않았다.
