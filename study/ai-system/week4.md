# AI System 4주차 정리 (강의일 2026-09-21)

자료: 슬라이드 `Week4/3_deep_learning_overview_3_ai_system_opt_2026.pdf`(41p: Backpropagation/Autodiff p.2-19, Quantization p.20-40) + 녹취. 녹취 시각은 `교시 MM:SS`(1교시 26분, 2교시 42분). CLOVA 오인식이 심해 문맥 교정함.
핵심 주의: 이번 주 녹취는 이번 PDF(Backprop/Autodiff/Quantization)를 **거의 다루지 않음**. 대신 녹취 대부분은 3주차 PDF(`Week3/2_deep_learning_overview_2...pdf`, 이하 "DL2") p.16-24의 Convolution 파트와 모멘텀/메모리 논의에 해당. 아래 "DL2 p.N"은 3주차 PDF 쪽수. 4주차 PDF 쪽수는 "DL3 p.N". 수업 일정표(2주차 intro p.9)상 3주차는 "Automatic Differentiation and Quantization"인데 실제 강의가 밀린 것으로 보임(추정). 이후 주 녹취에서 이어질 가능성이 있음.

## 1. 【최우선】 녹취 ↔ 슬라이드 매칭표

| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:00-02:23 | 지난주 복습: SGD(샘플링으로 연산 감소), Momentum(과거 이력=메모리 필요). SGD+Momentum이 무조건 좋은 건 아님, 연구에선 일부러 momentum을 뺀 경우도 있음 | DL2 p.7 (Optimization) |
| 1교시 02:23-07:27 | 연산 자원 vs 메모리 자원 trade-off. 서버용(ML) GPU는 코어 수는 적고 메모리가 큼, 게임용은 코어 많고 메모리 적음. Xeon(서버 CPU) vs i7. LLM 시대는 메모리가 중요 | 슬라이드 직접 대응 없음 (DL1 p.28-29 연관, 추정) |
| 1교시 07:27-11:47 | **Memoization**: 연산이 느리고 입력 조합이 제한적(예: 256가지)이면 결과를 lookup table에 저장해 연산을 메모리 읽기로 대체. 컴파일 시 생성 또는 런타임 캐싱 | 슬라이드 없음 |
| 1교시 11:47-12:53 | 오늘날 lookup/codebook 기반 연산(NPU의 복잡한 element-wise 함수 등) | 슬라이드 없음 |
| 1교시 12:53-18:38 | **Rematerialization(= checkpointing)**: 반대 방향. 학습 forward 중간값은 backward까지 메모리에 보관해야 함(앞쪽 값일수록 오래 생존). 메모리 부족 시 일부(체크포인트)만 저장하고 필요할 때 다시 계산. 연산 여유는 있고 메모리가 부족할 때 사용. "공짜는 없다" | 내용상 `6_optimization` p.15-16 (Trade Computation with Memory = rematerialization). DL3 p.12 (Backpropagation: Issues, 중간 데이터 보관)는 배경 |
| 1교시 18:38-22:17 | 복잡한 네트워크 구조(Inception 등)를 시스템 연구자가 좋아함(최적화 거리가 많음) | DL2 p.11-14 (CNN 계보) |
| 1교시 21:26-25:21 | **Residual (skip) connection**: gradient vanishing 완화로 깊은 네트워크 학습 용이. 시스템 측면 단점: 입력을 더하기 위해 값을 오래 보관 → 메모리 2배, DenseNet처럼 dense skip은 메모리 폭증이라 사라짐. 요즘은 메모리가 중요해 skip을 줄이려는 시도 | DL2 p.15 (Residual Net) |
| 2교시 00:00-01:45 | GPU 연산의 본질 = 행렬곱(GEMM), prefill은 matrix-matrix, decode는 matrix-vector 성격 | 슬라이드 없음 (DL2 p.27 FC=GEMM 연관) |
| 2교시 01:45-04:04 | Convolution은 지금 덜 중요(Transformer/attention 시대)지만 최적화 원리가 동일하여 소개 | DL2 p.16-17 |
| 2교시 04:04-08:11 | Convolution 동작: 필터 sliding window, 출력이 입력보다 작아짐, 가장자리 정보 손실 → zero padding(정확도 향상, 메모리 증가). 3D 필터, 다수 필터, batch | DL2 p.17-20 (2D/3D conv, stride, padding) |
| 2교시 08:11-12:05 | 모든 DL 연산이 deep nested loop. **MAC(Multiply-Accumulate)**: C = C + A*B. 예전엔 MAC 수로 모델 크기를 말했으나 요즘은 가중치(메모리) 크기/파라미터 수를 중시 | DL2 p.21 (3-D Convolution in Program Form: 7중 루프) |
| 2교시 12:05-13:08 | Tensor Core = MAC을 tensor 형태로 고속 처리, 데이터를 얼마나 빨리 꺼내오느냐가 핵심 | DL1 p.30 |
| 2교시 13:08-17:02 | **Tensor parallelism**: 하나의 연산(루프)을 쪼개어 여러 GPU에 나눔. 루프 범위 분할, 이후 합치기(동기화/reduction) 필요 | 슬라이드 없음 (추정으로 DL2 p.21 루프 구조와 연결) |
| 2교시 17:02-22:31 | GPU 성능 차이 시 작업 비율(예: 70:30) 조정, 분할 위치(N, K, C, P, Q 등) 조합이 폭발적이라 auto-tuning 필요. LLM이 최적 코드를 즉석 생성하는 흐름 | DL2 p.21 (루프 변수들, 추정) |
| 2교시 22:31-25:24 | 라이브러리 원칙: NVIDIA(cuDNN 등)가 더 잘 최적화하므로 직접 커널 최적화보다 라이브러리 사용. Option 1: **Direct convolution**(CPU에 적합, 분기 많음) | DL2 p.23 (Option 1: Direct Convolution) |
| 2교시 25:24-33:33 | Option 2: **im2col + GEMM**. 입력 텐서를 im2col로 행렬로 변환(image to column), 필터도 행렬화, GPU의 GEMM 활용. 단점: 입력 중복 저장으로 메모리 증가(3x3 입력이 중복 전개), 변환 자체가 메모리 연산 | DL2 p.23 (Option 2: GEMM via im2col) |
| 2교시 33:33-35:52 | Option 3: **FFT 기반**. 시간 도메인 convolution = 주파수 도메인 element-wise 곱, 연산량 감소, 역변환으로 복원 | DL2 p.24 (Option 3: FFT-based) |
| 2교시 35:52-40:57 | Option 4: **Winograd**. 곱셈을 줄이고 덧셈을 늘리는 수학적 변환(곱셈이 느린 HW에서 이득, 예: 곱셈 20 사이클 vs 덧셈 1 사이클). 3x3 필터에서 주로 빠름, HW가 바뀌면(곱셈이 빨라지면) 이득 소멸, 항상 최선 아님 | DL2 p.24 (Option 4: Winograd) |
| 2교시 40:57-끝 | 요즘은 특화 시대라 같은 GPU/앱에서 조금만 빨라져도 비용 절감 큼. 어느 알고리즘이 최고인지는 상황(라이브러리가 선택)에 따라 다름 | - |

## 2. 시험 단서
- 이 주차 녹취에도 "시험에 나온다" 식 직접 발언은 확인되지 않음(CLOVA 전사 한계로 놓쳤을 가능성 있음).
- 1교시 18:38: "모든 게 공짜는 없다"(메모리-연산 trade-off 반복 강조). 2교시 11:10-12:05: MAC 연산을 질문 형태로 유도 → 용어 정의 출제 가능성(판단).
- 2교시 29:35-30:32: "항상 GEMM이 제일 좋다면 direct/FFT/Winograd를 배울 필요가 없지만, trade-off가 있어 선택해야 한다" → 각 방식의 장단점 비교 출제 가능성(판단).
- 2주차 시험 안내: A4 1장, 10문제, 뭐라도 쓰기.

## 3. 핵심 개념·정의·수식
- Memoization: 느린 연산 결과를 메모리(lookup table)에 저장, 연산→메모리 교환. 입력 조합이 제한적일 때 유효.
- Rematerialization(checkpointing): 중간값 일부만 저장하고 backward 시 재계산, 메모리→연산 교환. 학습 시 forward 중간 activation을 backward까지 유지해야 하는 문제 해결.
- Residual connection: y = x + F(x). 장점 gradient 소실 완화. 시스템 단점 입력 x를 오래 보관(메모리 증가).
- MAC: multiply-accumulate. Convolution 7중 루프(N,K,P,Q,R,S,C): `OA[n][k][p][q] += W * IA`(DL2 p.21). 출력 크기 P=(H-R)/stride+1(DL2 p.18, padding 포함 시 보정).
- Convolution 구현 4종 정리(trade-off):
  - Direct: 원본 루프, CPU 유리, GPU엔 비효율.
  - im2col+GEMM: GPU GEMM 활용, 메모리 증가.
  - FFT: 주파수 곱으로 연산량 감소(필터 큰 경우 유리, 변환 오버헤드).
  - Winograd: 곱셈 수 감소, 3x3 위주, HW 의존적.
- Tensor parallelism: 하나의 연산자를 분할해 여러 GPU에 배치, 분할 차원/비율/동기화가 성능 좌우.
- 4주차 PDF(녹취에선 미다룸) 슬라이드 내용:
  - Cross-entropy loss: CE = -(1/N) Σ y_i log(ŷ_i) 형태(p.3).
  - Backprop: chain rule의 재귀 적용, 연산자별 local gradient (p.4-11), sigmoid 예 f(w,x)=1/(1+e^-(w0x0+w1x1+w2)).
  - Backprop 문제: forward 중간 데이터 메모리 보관(p.12). Autodiff: gradient 계산용 computation graph 생성(p.13-18).
  - 요약(p.19): Numerical differentiation은 구현 검증용, Backprop은 이해/구현 쉬우나 메모리/스케줄 최적화에 불리, Autodiff는 그래프 생성.
  - Quantization(p.20-40): FP32/FP16 IEEE 754(bias 127), fixed-point(y=s*x+z), bfloat16, MAC 정밀도(누산은 더 높은 정밀도), PTQ(static), QAT(fake quant), q-r 관계 r=S(q-Z)(Jacob et al. CVPR'18), scale/threshold calibration(TensorRT), Brainwave ms-fp8/9, Tensor Core, mixed-precision, HAWQ-V3(dyadic, integer-only, ILP).

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
슬라이드만(전부 미다룸, 시험 대비 필수 자습): Backpropagation 예제/체인룰, Autodiff, Numerical differentiation, 전체 Quantization(p.20-40: 부동소수점 표기, fixed-point, bfloat16, PTQ/QAT, scale-zero point 수식, TensorRT calibration, mixed precision, HAWQ-V3). 이 PDF가 3주차 일정("Automatic Differentiation and Quantization")과 대응하므로 후속 주 녹취와 함께 확인 필요(week5 담당자 참고).
녹취만: 서버용 vs 게임용 GPU/CPU 스펙, memoization(lookup table), rematerialization, skip connection의 메모리 비용, tensor parallelism과 로드밸런싱, auto-tuning 조합 폭발, 라이브러리 우선 원칙, Winograd의 사이클 계산 예시.

## 5. 예상 문제
1. Memoization과 Rematerialization을 비교하라. 답: Memoization은 느린 연산을 메모리 조회로 대체(연산→메모리), Rematerialization은 메모리 절약을 위해 일부만 저장하고 필요 시 재계산(메모리→연산). 연산 자원/메모리 자원 중 무엇이 병목인지에 따라 선택.
2. Residual connection의 장점과 시스템 관점의 단점. 답: 장점 gradient 소실 완화로 깊은 망 학습. 단점 skip용 입력을 여러 레이어 동안 보관해야 해 메모리 증가(dense skip은 더 심함).
3. Convolution을 GPU에서 im2col+GEMM으로 처리할 때의 장단점. 답: 장점 GPU가 잘하는 GEMM으로 변환해 고속. 단점 입력이 중복 전개되어 메모리 증가와 변환 오버헤드(메모리 연산).
4. Winograd 변환이 이득을 주는 조건과 한계. 답: 곱셈 수를 줄이고 덧셈을 늘림. 곱셈이 느린 하드웨어와 3x3 필터에서 유리. 곱셈이 빨라진 새 GPU나 다른 필터 크기에서는 이득이 사라질 수 있음.
5. MAC 연산이란 무엇이며 왜 모델 크기 지표가 예전엔 MAC 수였고 요즘은 가중치 크기인가? 답: C=C+A*B. 과거엔 연산량이 병목이라 MAC 수를, 요즘은 LLM 시대에 메모리(가중치 크기)가 병목이라 파라미터/메모리 크기를 지표로 삼음.
