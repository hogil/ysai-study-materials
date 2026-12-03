# AI System 5주차 정리 (강의일 2026-09-28)

주의: Week5 폴더의 슬라이드 `4_pytorch_ai_system_opt_2026.pdf`는 이 날 거의 다루지 않았다(PyTorch는 7주차 말미~8주차에 다룸). 이 날 녹취는 Week4 슬라이드(`3_deep_learning_overview_3_ai_system_opt_2026.pdf`, Week4 폴더) 후반부(p.2-33)와 대응한다. 대응 근거: 녹취 머리말·키워드(Backpropagation, autodiff, quantization, PTQ/QAT)와 PDF 본문 대조. 아래 "Week4 PDF p.N"은 모두 이 파일이다.

## 1. 【최우선】 녹취 ↔ 슬라이드 매칭표
| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:00-02:53 | im2col(행렬 변환)은 GPU엔 빠르나 메모리 전송 전처리 오버헤드 vs 계산 시간 trade-off. 주파수 도메인 변환/Winograd는 곱셈을 줄이고 덧셈을 늘려 "곱셈이 느린 하드웨어에서만" 유리 -> 하드웨어 의존적, 하드웨어 바뀔 때마다 재검증 | `2_deep_learning_overview_2`(DL2) p.23-24 (im2col, FFT, Winograd) 복습. DL3(Week4 PDF) 범위 밖 |
| 02:53-10:18 | "일반화의 시대 -> 특수화(specialization)의 시대". 정해진 HW/모델/연산자만 최적화. NVIDIA 라이브러리(cuBLAS, CUTLASS, FlashAttention)에 맞춰 사용. NVIDIA가 안 하는 것을 찾아야 연구 가능 | 해당 슬라이드 없음(녹취 고유) |
| 10:18-12:21 | 메모리/연산 불균형: 메모리 남으면 계산 결과 저장(memoization/lookup table), 메모리 부족하면 일부만 저장 후 재계산(recomputation) | 슬라이드 없음(지난 시간 복습). 내용상 `6_optimization` p.15-16 (Trade Computation with Memory) |
| 12:21-14:17 | LLM prefill(행렬x행렬, GPU에 적합) vs decode(행렬x벡터, GPU에 비적합), prefill/decode 분리 GPU 할당은 나중에 | 슬라이드 없음 |
| 14:17-21:14 | 비선형 활성함수: 없으면 인접 레이어가 하나로 합쳐짐. ReLU가 널리 쓰이는 이유 = 정확도 최고라서가 아니라 연산이 가장 짧아서(비교만 함; exp/나눗셈은 느림). ReLU 문제: 0 이하 gradient 소실. 새 활성함수가 계속 나와 NPU 매핑이 어려움 -> NPU는 LUT(lookup table)로 구현, 샘플링 간격(정밀도) vs 메모리 크기 trade-off | DL2 p.25 (Non-linear Activation Functions: ReLU). DL3 아님 |
| 22:34-23:32 | Pooling: max pooling vs average pooling, 항상 max가 낫다고 할 수 없음 | DL2 p.29 (Pooling Layer: MAX/AVG) |
| 23:32-26:36 | 정규화/값 범위: 가중치가 너무 커져 개/고양이 점수가 둘 다 255로 포화(saturation)되면 if-else 순서에 따라 항상 한쪽으로 판정되는 버그(연구실에서 3개월 디버깅). 가중치를 작되 너무 작지 않게 유지해야 함 | Week4 PDF p.31 Saturation / p.25 MAC 정밀도와 연결(추정) |
| 26:36-29:57 | Batch norm은 GPU 병렬화가 어려움: 평균을 내려면 모든 값을 봐야 하는 의존성(dependency). Softmax도 유사, FlashAttention이 조금씩 평균/합산해도 정확도 영향 없음을 이용해 해결. BN용 연산기가 NPU에 따로 있음 | DL2 p.30 (Batch Normalization Layer) |
| 29:57-34:27 | 최적화하려면 그래프 필수(과거=입력 출처, 미래=다음 노드 사용처). forward는 한 번 돌려 알고, backward는 역산. forward+backward 합친 그래프 = automatic differentiation. SGD 갱신식의 learning rate, weight decay(가중치 크기 감소 효과), momentum(과거 요약, 메모리 2배, 연산 의존성으로 병렬화 저해) | Week4 PDF p.3 (AlexNet Training Review: cross-entropy, SGD, batch 128, update rule) |
| 34:27-41:31 | Backpropagation: chain rule로 local 계산, 한 노드에서 입력 gradient = 출력 gradient x local 미분. 시스템 관점 핵심 = 앞 값을 오래 안 들고 있어도 되어 메모리를 빨리 버릴 수 있음. 예제 계산에서 w0 gradient -0.20, w 갱신 2.00 -> 1.80(lr=1) | Week4 PDF p.4(chain rule), p.5-11(sigmoid 계산 그래프 예제: -0.53, -0.20 등 숫자) |
| 41:31-43:56 | 그래프 없이 backward를 즉흥 순회하면 어떤 중간값을 버려도 되는지 모른다. backward 그래프를 노드 복사+미분 함수로 미리 만들면(자동미분) 불필요한 중간 데이터 저장을 안 해도 되고 forward/backward 구분 없이 그래프 실행으로 학습 가능. PyTorch에서 inference는 바로 되지만 backward는 바로 안 됨 -> autodiff 중요 | Week4 PDF p.12(Backpropagation Issues: 중간 데이터를 메모리에 유지해야 함), p.13-18(autodiff: 계산 그래프로 gradient 그래프 생성), p.19(Summary) |
| 43:56-46:17 | 딥러닝 컴파일러(TensorRT, Google XLA/JAX 등): 하는 일 두 가지 = kernel fusion, quantization | Week8 PDF(DL compilers)와 연결. Week4 PDF엔 없음 |
| 46:17-52:45 | 양자화 정의: float -> integer. 목표 = 속도 향상, 메모리 감소. 단점 = 정확도 하락. 속도는 거의 항상 이득(FP 연산이 정수보다 느림: 지수/유효숫자 처리). 크기는 FP32->FP16처럼 비트 수가 줄어야 감소(FP16->INT8, INT4, BNN). bf16/FP16은 둘 다 16비트. 일부 레이어만 INT8 유지, GPT-OSS는 MX 포맷 | Week4 PDF p.21-22(Floating point 표기, FP32/FP16), p.24(bfloat16) |
| 52:45-54:43 | 양자화의 핵심 = 정확도 저하 최소화. 실제 입력과 유사한 데이터로 profiling해서 각 연산자 입출력 분포(histogram)를 보고 정수 값 범위를 잡음(TensorRT) | Week4 PDF p.31-32(Scale factor, Saturation threshold, Threshold selection, Calibration@TensorRT) |
| 54:43-1:00:44 | Floating point 구조: 부호 1비트 / 지수 8비트 / 유효숫자 23비트(FP32). 정확도는 유효숫자 길이에 좌우. bf16 = 지수 8비트 유지 + 유효숫자 축소 -> FP32와 표현 범위 동일, ML은 값의 상대 차이가 중요하므로 적합. HW가 bf16 연산기를 지원해야 함(TPU, Intel, GPU) | Week4 PDF p.21-22, p.24 |
| 1:00:44-1:06:02 | Fixed-point/affine 양자화: n비트로 2^n개 값 표현, scale factor(간격)와 zero point(bias, 중간 지점)로 실수 매핑. 분포를 보고 scale/zero 결정, TensorRT가 연산자별로 정함 | Week4 PDF p.23(Fixed-Point, y = s*x + z), p.28(r = S(q - Z)) |
| 1:06:52-1:13:43 | 정수 MAC: INT8 x INT8 곱 -> 더 넓은 비트로 나오고 누적(accumulate)하면 비트가 더 필요(예: 32비트 누적기). 누적 비트 수를 얼마로 둘지는 NPU/Tensor core 설계의 중요한 결정(누적기 메모리가 코어마다 있어 크게 못 늘림). 그래서 weight를 작게 유지해야 포화를 피함 | Week4 PDF p.25(Reducing precision of MAC: accumulation은 입력보다 높은 정밀도), p.29-30(Quantized MAC) |
| 1:13:43-끝 | PTQ(Post-Training Quantization)와 QAT(Quantization-Aware Training) 소개. QAT가 정확도는 항상 더 좋지만 학습이 느리고 연산 많음(중간에 quantize/dequantize). LLM은 이미 학습된 모델이라 QAT 어려움(fine-tuning 정도). 다음 시간에 상세 | Week4 PDF p.26(PTQ, static quantization), p.27(QAT, fake quant), p.33 |

## 2. 시험 단서
- 명시적인 "시험에 나온다/꼭 나온다" 발언은 이 녹취에서 확인되지 않음.
- 중요성 강조 발언:
  - 02:02-02:53 "하드웨어 바뀔 때마다 이게 최선인지 봐야 되고 이런 것들이 되게 중요합니다" (Winograd 하드웨어 의존성).
  - 00:59 Winograd는 "이름만 기억해 놓으면 도움".
  - 15:03 렐루 이유 질문(연산 시간이 가장 짧아서) - 교수님이 질문 형태로 유도, 퀴즈성.
  - 27:16 "퀴즈로 할게요" Batch norm이 GPU에서 병렬화 어려운 이유(평균 -> 의존성). 퀴즈성 질문이므로 출제 가능성 높음(추정).
  - 34:27-35:21 backprop은 "직접 계산하는 것보다 의미를 이해하는 게 중요"(38:44), 핵심은 chain rule 덕에 메모리를 빨리 버릴 수 있다는 점.
  - 43:56 "autodiff가 되게 중요하고 PyTorch에서도 중요".
  - 52:45 양자화 "중요한 건 정확도 드랍을 최소화"; 56:00 부근 "이것만 잘하면 이 시대에 살아남을 수 있다"(농담).
  - 1:14:59 PTQ vs QAT 정확도: "QAT가 무조건 좋다, 대신 괴롭다"(질문 형태).
- 과제/발표: 21:14 "학생 발표"가 있어 진도가 늦어 샘플링으로 발표자를 뽑을 수도 있다고 언급(확정 아님).

## 3. 핵심 개념·정의·수식
- 활성함수 필요성: 비선형이 없으면 인접 레이어가 하나로 합쳐짐. ReLU = max(0,x), 비교 한 번이라 가장 저렴, 음수 구간 gradient 0.
- Backpropagation(Week4 p.4): z=f(x,y)일 때 dJ/dx = dJ/dz * dz/dx, dJ/dy = dJ/dz * dz/dy (chain rule, local computation).
- 예제 노드별 local 미분(p.8-11): 1/x -> -1/x^2, +c -> 1, exp -> e^x, 곱 -> 서로의 값.
- Backprop 문제점(p.12, p.19): forward 중간값을 메모리에 유지해야 함. Autodiff는 전체 계산 그래프에 gradient 계산을 생성해 시스템 최적화에 유리. Numerical differentiation은 구현 검증용.
- SGD 갱신(p.3): momentum, learning rate, weight decay, cost gradient. momentum은 이전 상태 저장 필요(메모리 2배).
- 양자화: float -> integer. 목표 속도/크기, 부작용 정확도. 
- 실수-정수 관계: r = S(q - Z) (S=scale factor, Z=zero point/bias).
- FP32: 1(부호)+8(지수)+23(유효숫자). bf16: 1+8+7 (비트 수 중 7은 일반 지식이며 녹취·슬라이드 발췌에서는 "유효숫자 축소"로만 확인). 지수 유지로 범위 동일.
- 양자화 MAC(p.30): q3 = Z3 + (S1*S2/S3) * sum (q1-Z1)(q2-Z2) 형태. 누적은 더 높은 정밀도.
- 정수 곱 비트: n비트 x n비트 -> 2n비트, 누적하면 추가 비트 필요.
- PTQ(학습 후 양자화, 보정 데이터로 scale/zero 결정) vs QAT(학습 중 fake quant 시뮬레이션).
- Saturation: 범위 초과 값이 최댓값으로 잘림. 가중치가 크면 포화로 정확도 급락.

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 / 녹취에만 있는 내용
슬라이드에만(부차적):
- p.22 IEEE754 bias 127(FP32)/15(FP16)/1023(FP64), p.21 normalized form, p.34 Microsoft Brainwave ms-fp8/9, p.35 GPU Tensor Core(WMMA)는 이 날 녹취에서 거의 언급 없음(Tensor Core는 7주차 녹취에 등장).
- p.36-40 Mixed-precision, HAWQ-V3는 7주차에서 다룸.
- Week5 폴더 PyTorch PDF(p.1-34): 이 날 녹취에 해당 내용 없음.
녹취에만:
- 특수화의 시대, GPU 수명 4->7년 논의, NVIDIA 기술 의존 연구 전략.
- prefill/decode 구분, 활성함수 LUT 설계 고민, batch norm/softmax 병렬화 어려움과 FlashAttention.
- 개/고양이 255 포화 일화, 누적기 비트 수와 NPU 설계 trade-off.

## 5. 예상 문제
1. ReLU가 널리 쓰이는 이유와 대표 단점은? 정답: 연산 시간이 가장 짧아(비교만) 쓰이며, 음수 구간 gradient가 0이라 backward에서 gradient가 소실될 수 있다.
2. NPU가 활성함수를 지원하는 일반적 방법과 설계 trade-off는? 정답: lookup table로 샘플링해 저장. 샘플링이 촘촘할수록 정확하지만 메모리가 커진다.
3. Batch normalization이 GPU 병렬화에 불리한 이유는? 정답: 평균을 구하려면 모든 값을 먼저 봐야 하는 데이터 의존성이 있기 때문. Softmax도 유사하며 FlashAttention은 부분 합산으로 해결.
4. Backpropagation의 시스템 관점 장점과 한계, 자동미분이 이를 어떻게 개선하나? 정답: chain rule로 local gradient만 알면 되어 앞 중간값을 빨리 버릴 수 있다. 그러나 backward 그래프가 없으면 어떤 중간값을 유지해야 할지 알 수 없어 보수적으로 저장한다. 자동미분은 forward+backward 그래프를 미리 만들어 불필요한 저장을 제거하고 전체 최적화를 가능케 한다.
5. FP16 -> INT8 양자화에서 r = S(q - Z)의 S, Z 의미와 PTQ vs QAT 차이는? 정답: S = scale factor(정수 간격이 나타내는 실수 크기), Z = zero point(실수 0에 대응하는 정수). PTQ는 학습 후 보정 데이터로 S, Z를 정하며 빠르지만 정확도 손실이 크고, QAT는 학습 중 fake quantization을 넣어 정확도는 더 좋지만 학습이 느리고 연산이 많다.
