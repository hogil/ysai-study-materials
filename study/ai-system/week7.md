# AI System 7주차 정리 (강의일 2026-10-12)

주의: 7주차 폴더에는 슬라이드가 없다. 녹취 머리말에 따르면 슬라이드는 `3_deep_learning_overview_3` p.29-40 (D:\project\YSAI-26-2\AI System\Week4\) -> `4_pytorch` p.1-7 (Week5 폴더)로 명시되어 있어, 이 두 PDF와 대조했다. 녹취는 강의 후반부 47분 37초뿐이고 전반부 녹음은 없으며, 문장 중간에서 끝난다. 아래 "Week4 PDF" = 3_deep_learning_overview_3, "PyTorch PDF" = 4_pytorch.

## 1. 【최우선】 녹취 ↔ 슬라이드 매칭표
| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:00-08:08 | Quantized MAC 유도. 출력 O = sum(W*I), 각 값을 r = S(q - Z)로 치환해 q3 식을 유도. S1S2/S3와 Z들은 양자화 시 정해지는 상수라 한 번만 계산해 저장. q1(weight)은 미리 알고 있어 일부 항은 사전 계산. 남는 핵심 연산은 q1*q2 정수 곱. 정수 연산이 3사이클, FP가 20사이클이라 해도 항이 많아지면 오히려 느려질 수 있음 -> 무엇을 한 번만 계산할지 고민. 상수 곱은 shift로 대체 가능 | Week4 PDF p.29-30 (Quantized MAC Process; 식 q3 = Z3 + S1S2/S3 sum(q1-Z1)(q2-Z2)), p.28 (r = S(q-Z)) |
| 08:08-10:12 | 논문(Jacob et al. CVPR 2018)을 읽고 옛 TensorFlow 코드를 보면 학습/매핑이 어떻게 구현됐는지 보임(권장). 최신 LLM 양자화(KV cache 압축, 채널/헤드별 중요도, K와 V 중 무엇을 줄일지)도 기본은 이 기법 | Week4 PDF p.28 (CVPR 2018 인용) |
| 10:12-13:46 | Scale factor/threshold 선택: 최적 스케일 팩터는 정해진 답이 없음(분포마다 다름, 입력 분포가 변하면 어긋남). min/max 대칭(-max~+max)은 outlier 하나에 분포가 넓어져 간격이 성기게 됨 -> outlier를 clip(saturation)하면 해상도 향상 | Week4 PDF p.31 (Saturation using threshold value), p.32 (Threshold Selection: average min/max, mean+std, TensorRT calibration) |
| 13:46-14:48 | TensorRT 보정(calibration): calibration 데이터셋을 돌려 분포로 threshold를 정하고 scale/zero를 결정, 여러 후보 중 최선 선택, INT8 inference. TensorRT는 복잡한 최적을 하지 않고 간단하고 어느 정도 좋은 방법 | Week4 PDF p.31-32 (8-bit Inference with TensorRT) |
| 14:48-17:38 | QAT: 학습 시 fake quantization으로 양자화를 시뮬레이션, weight/activation에 fake quant 삽입, 나중에 진짜 양자화해도 정확도 유지. 그래프 해석(x=latency, y=top-1 accuracy: 왼쪽 위가 좋음, 양자화 모델이 왼쪽 위로 이동) | Week4 PDF p.27 (QAT: fake quants), p.33 (QAT better than PTQ; forward에서 양자화 효과 시뮬레이션, backprop 때 weight는 FP로 갱신) |
| 17:38-18:49 | GPU Tensor Core: 텐서 형태 입력을 곱하고 bias 더하는 MAC를 한 명령으로 수행. GPU 세대마다 개선되므로 라이브러리/CUDA 버전도 같이 올려야 성능 확보 | Week4 PDF p.35 (GPU Tensor Cores) |
| 18:49-24:05 | Mixed-precision quantization: 전부 INT8이면 정확도 목표 미달(예: FP32 98%, 목표 97%, INT8 96.7%) -> 모두 INT16으로 올리면 메모리 2배. 대신 레이어별 정밀도를 다르게(민감한 일부 레이어만 INT16/8). 앞쪽/뒤쪽 레이어는 높은 정밀도, 중간은 낮게. 민감도가 큰 레이어를 복귀 | Week4 PDF p.36-37 (Mixed-precision Quantization; 레이어/채널/연산자별 민감도 다름) |
| 24:05-31:46 | HAWQ(V1, V2, V3; ICML 2021 = V3): 레이어별 민감도(Hessian의 2차 미분, 곡률/변곡)를 측정, 민감도 낮은 레이어부터 비트를 낮춰 목표(모델 크기/BOPs)를 만족할 때까지. ILP(정수선형계획)로 최적화. V1 개념, V2 GPU 활용, V3 하드웨어 완전 통합/자동화. dyadic number(b/2^c)로 scale을 표현해 나눗셈을 shift로 대체. 코드 공개 | Week4 PDF p.38 (HAWQ-V3: dyadic number b/2^c, INT32 곱+shift, ILP 기반 hardware-aware), p.39 (실험 결과), p.40 (ResNet18 ILP 코드) |
| 32:50-34:20 | 양자화 논문은 매일 나옴. 최신 유행 기법(구글 TurboQuant 계열로 추정, 녹취 "사고 펀트/커버 콘트"는 인식 불명) 때문에 메모리 회사 주가가 출렁였다는 일화. 새 기법이 나오면 그와 비교해야 해서 논문을 다시 써야 함 | 슬라이드 없음 |
| 34:20-36:06 | PyTorch 소개: 2.0 기준. "요즘은 PyTorch의 세상". PyTorch 2.0은 1.x의 장점(eager) 유지 + TensorFlow의 속도 장점 흡수 | PyTorch PDF p.2-4 (Part 1 Core Concepts), p.9 (PyTorch 2.x Overview, 추정) |
| 36:06-38:10 | (잡담) 슬라이드를 LLM(Claude 등)으로 만드는 이야기 | 해당 없음 |
| 38:10-43:28 | Define-and-Run(symbolic, TF1) vs Define-by-Run(imperative, PyTorch). TF: 전체 모델을 정의/컴파일해야 실행, 변경 시 이해 못 하면 실행 불가 -> 디버깅 어려움, 그러나 글로벌 최적화 가능(과거/미래 아는 그래프). PyTorch: 한 줄씩 실행, 디버깅 쉬움(교수님은 "사실 뻥"이라 농담), 미래를 몰라 최적화 어려움. 동적 실행(if문, 입력에 따라 shape 달라짐)은 PyTorch 강점이고 TF가 이를 못해 밀린 이유 | PyTorch PDF p.3 (Deep Learning Frameworks 표: Define-and-Run vs Define-by-Run), p.6 (Autograd & Dynamic Graphs) |
| 43:28-45:09 | 서비스 단계에서는 PyTorch 오퍼레이터를 쓰되 vLLM, SGLang 같은 최적화 서빙 프레임워크로 구동(PyTorch는 느리므로) | 슬라이드 없음(8주차에서 재언급) |
| 45:09-46:53 | PyTorch 3단계 추상화(Tensor, Variable/autograd, Module), autograd. 트레이싱: 한 번 실행하며 경로 기록해 그래프 생성, 항상 같은 경로를 탄다는 보장은 없음(if 분기, 시퀀스 길이 등). 그래프 = forward, 이를 역순회해 backward 생성, 합쳐 전체 학습 그래프 -> 최적화 | PyTorch PDF p.4 (Three Levels of Abstraction), p.6, p.7 (torch.nn); 트레이싱 한계는 PyTorch PDF p.31 (Downsides of jit.trace, 추정) |
| 46:53-끝 | 문장 중간에서 종료("PyTorch 2.0으로 속도를 어떻게 높이는가") | PyTorch PDF p.8-9 (Part 2 PyTorch 2.x, 8주차로 이어짐) |

## 2. 시험 단서
- "시험" 직접 언급: 이 녹취(후반부만 존재)에서 확인되지 않음. 전반부 녹음이 없어 놓친 발언이 있을 수 있음.
- 학습/참고 권장 발언:
  - 08:08-09:13 CVPR 2018 양자화 논문을 이해하고 옛 TF 코드를 보면 도움이 된다.
  - 13:21 outlier를 버리면(clipping) 해상도가 높아진다 (질문형 설명).
  - 16:44 그래프 읽기(왼쪽 위가 좋음)를 학생에게 질문.
  - 23:21 "레이어별로 정밀도를 다르게 주는 것이 mixed precision quantization"(정의 강조).
  - 24:05 HAWQ는 V1/V2/V3의 역할을 한 줄씩 소개.
  - 31:46 TPU용 양자화(TF 코드)는 보는 게 "되게 좋다"고 권장.
  - 40:49 글로벌 최적화는 "과거와 미래를 알 수 있는 그래프" 덕분(앞에서 질문하고 대답).
  - 41:51 PyTorch가 최적화하기 어려운 이유: 과거/미래를 모름.
- 과제 언급 없음.

## 3. 핵심 개념·정의·수식 요약
- r = S(q - Z): S scale, Z zero point. 
- 정수 행렬곱: q3(i,k) = Z3 + (S1*S2/S3) * sum_j (q1(i,j)-Z1)(q2(j,k)-Z2). 전개하면 q1q2 항 + q1Z2 + Z1q2 + Z1Z2 항. weight(q1) 관련 항과 상수는 사전 계산. 남는 핵심은 q1*q2 정수 곱이며 S1S2/S3는 고정 상수라 shift로 구현 가능.
- 양자화 효율 판단: 정수 연산이 빠르다 해도 추가 항 계산이 많으면 이득이 사라질 수 있음.
- Scale factor 선택: 정해진 답 없음. min/max, 평균+표준편차, TensorRT calibration. Outlier clipping(saturation)으로 해상도 확보.
- PTQ(calibration) vs QAT(fake quant, backward에선 FP로 weight 갱신).
- Mixed precision: 레이어/채널/연산자별 민감도가 달라 균일 INT8/INT4는 trade-off가 좋지 않음. 앞/뒤 레이어 고정밀, 중간 저정밀 경향.
- HAWQ-V3: 하드웨어 인지, integer-only(FP32 없음, 나눗셈 없음), dyadic scale b/2^c, ILP로 비트 할당. 민감도는 2차 미분(Hessian) 기반.
- Define-and-Run vs Define-by-Run: 컴파일 가능/글로벌 최적화 vs 디버깅 쉬움/동적 제어흐름.
- Trace의 한계: 지나온 경로만 기록하므로 다음 실행이 같은 경로라는 보장 없음.

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 / 녹취에만 있는 내용
슬라이드에만:
- Week4 PDF p.34 (Microsoft Brainwave ms-fp8/ms-fp9), p.39 HAWQ-V3 실험 결과 수치, p.40 ILP 코드 세부는 거의 안 다룸. p.35 Tensor Core 코드 링크.
- PyTorch PDF p.5 (Tensors drop-in NumPy replacement), p.7 (nn.Sequential, 레이어, loss, optimizer)는 문법이라 "나중에 하시면 된다"고 넘어감(44:27).
녹취에만:
- 정수 3사이클 vs FP 20사이클 비유, 양자화 논문의 상업적 동향/일화, PyTorch 대 TF 개발자 경험(그래프 실행 불가 시 TF가 아예 안 돌려줌), 서비스에서 vLLM/SGLang 사용.
- 전반부 녹음 없음: Week4 PDF p.29 이전(실수/정수 변환 등)의 설명은 확인 불가.

## 5. 예상 문제
1. 양자화 MAC에서 q3 식의 S1S2/S3와 Z 항들을 어떻게 처리하면 정수 연산이 빨라지나? 정답: 이 값들은 양자화 시 정해지는 상수이므로 미리 계산해 저장하고, weight 관련 항도 사전 계산한다. 남는 q1*q2 정수 곱을 하며 상수 곱은 shift로 바꾼다. 추가 항이 많으면 오히려 느려질 수 있어 한 번만 계산할 것을 가려야 한다.
2. min/max 대칭 양자화의 문제와 해결책은? 정답: outlier 하나가 범위를 넓혀 대부분 값 사이의 간격이 성겨 해상도가 떨어진다. outlier를 clip(saturation)하고 threshold를 calibration으로 선택하면 해상도가 높아진다.
3. PTQ와 QAT 비교는? 정답: PTQ는 학습 후 calibration으로 scale/zero를 정해 빠르지만 정확도 손실이 크다. QAT는 forward에 fake quantization을 넣고 weight는 FP로 갱신하여 정확도가 더 좋지만 학습이 느리다.
4. Mixed-precision quantization이 필요한 이유와 레이어 선택 방식은? 정답: 균일 INT8은 목표 정확도 미달, 전부 INT16은 메모리 2배이므로 레이어별 민감도를 측정해 민감한 레이어(앞/뒤)만 높은 정밀도, 둔감한 레이어는 낮은 정밀도로 한다. HAWQ는 2차 미분(Hessian) 민감도와 ILP로 모델 크기/BOPs 목표를 맞춘다.
5. Define-and-Run과 Define-by-Run의 장단점, PyTorch 트레이싱의 한계는? 정답: Define-and-Run(TF1)은 전체 그래프를 알아 글로벌 최적화에 유리하나 디버깅/동적 구조가 어렵다. Define-by-Run(PyTorch)은 한 줄씩 실행해 디버깅/동적 제어가 쉬우나 과거/미래를 몰라 최적화가 어렵다. 이를 위해 trace로 그래프를 만들지만, 지나온 경로만 기록하므로 분기나 shape이 바뀌면 같은 경로라는 보장이 없다.
