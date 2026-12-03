# 3_deep_learning_overview_3 (DL3, 41쪽) 슬라이드별 정리

원본: `Week4/3_deep_learning_overview_3_ai_system_opt_2026.pdf`
표기: `W5 34:27` = 5주차 34분 27초(`1:13:43`은 1시간 13분), `W7 08:08` = 7주차 8분 8초(7주차는 후반부 녹음만 있음). 주의: 폴더는 Week4이지만 4주차 녹취는 이 자료를 거의 쓰지 않았고, 실제로는 5주차와 7주차에서 설명됨. 자동전사 오인식이 많아 문맥으로 교정했고 불확실하면 (추정) 표시.

## 이 PDF를 설명한 녹취 (매칭표 기준)
| 녹취 | 구간 | 대응 쪽 |
|---|---|---|
| 5주차 | 29:57-43:56 | p.3-19 (autodiff, backprop) |
| 5주차 | 43:56-1:15:00(끝) | p.20-27, 31-33 (양자화 정의, 데이터 타입, MAC, PTQ/QAT, calibration) |
| 7주차 | 00:00-31:46 | p.28-33, 35-40 (quantized MAC 유도, calibration, QAT, Tensor Core, mixed precision, HAWQ-V3) |

강의 미다룸: p.2(표지), p.20(구획 표지), p.34(FPGA Brainwave), p.41(Questions). p.19의 numerical differentiation 부분과 p.3의 cross-entropy도 녹취에 명시적 근거 없음.

---

## p.1 표지
강의 미다룸.

## p.2 Backpropagation and Automatic Differentiation (구획 표지)
강의 미다룸. (W5 29:57에서 "오늘은 backprop, autodiff, quantization을 본다"고 예고하는 정도)

## p.3 AlexNet Training Review
- 슬라이드: cross-entropy loss(분류 모델 출력 확률의 성능 측정), 최적화는 SGD, batch size 128, 갱신 규칙에 momentum, learning rate, weight decay, cost function의 gradient 항이 있음.
- 교수님 설명 (W5 29:57-34:27):
  - 먼저 "최적화를 하려면 무조건 그래프를 만들어야 한다"는 동기: 어떤 노드에서 계산하려면 필요한 데이터가 어디서 오는지(과거)와, 계산이 끝난 값이 나중에 어디서 쓰이는지(미래, 즉 다음 노드)를 알아야 한다. forward pass를 한 번 돌려 보면 알 수 있고, backward pass는 forward를 기반으로 역으로 만든다. forward와 backward를 합쳐 그래프를 만드는 것이 automatic differentiation. PyTorch에도 autodiff 함수가 있다.
  - 갱신식 항목 해설: gradient = 에러가 그 노드에 영향을 끼치는 정도(기울기). learning rate는 초기에 크게 했다가 정밀해질수록 줄이는 방식을 쓴다. weight decay는 전체 weight 크기를 줄이는 효과(loss에 넣음). momentum은 과거의 학습 흐름을 요약하는 것으로, 이를 쓰면 메모리를 약 2배 쓰고(과거 값 v 저장), 갱신 계산이 추가되고, 과거 연산에 의존해 병렬화에 불리하다 (DL2 p.7과 동일한 반복 강조).
- 강조: momentum의 메모리/연산/의존성 trade-off를 다시 강조. cross-entropy 식과 batch size 128은 녹취에서 언급 근거 없음.

## p.4 Backpropagation (정의, chain rule)
- 슬라이드: chain rule을 재귀적으로 적용해 gradient를 구하는 방법. gradient 계산이 local computation이 된다. z = f(x, y)일 때 dJ/dx = dJ/dz * dz/dx, dJ/dy = dJ/dz * dz/dy.
- 교수님 설명 (W5 34:27-37:51):
  - 체인 룰을 이용해, 정답과의 차이를 뒤로 보내며 각 노드가 그 차이에 얼마나 기여했는지(기울기)를 계산. 핵심: 어떤 노드의 gradient를 알기 위해 앞에서 끝까지 다 계산할 필요 없이, 바로 뒤쪽 노드의 gradient와 국소 미분값만 알면 된다 (local computation).
  - 시스템적 의미 (W5 36:57-38:44): 계산 중에 앞쪽 값을 많이 들고 있어야 하면 메모리가 부족해 망한다. 체인 룰 덕분에 한 단계 계산이 끝나면 그 이전 값을 버릴 수 있어, 한정된 GPU 메모리로도 긴 모델을 학습할 수 있다. 교수님은 수식을 손으로 푸는 것보다 "메모리를 빨리 버릴 수 있다는 의미"를 이해하는 게 중요하다고 강조.
- 강조·시험 단서: backprop의 시스템적 장점 = chain rule 덕분에 중간값을 빨리 버려 메모리를 절약할 수 있음(단, 아래 p.12의 단점과 같이 이해).

## p.5-11 Backpropagation: Example (sigmoid 계산 그래프)
- 슬라이드: f(w, x) = 1 / (1 + exp(-(w0 x0 + w1 x1 + w2))). 그래프는 *, *, +, +, *(-1), exp, +1, 1/x 순서. forward 값: w0=2.00, x0=-1.00, w1=-3.00, x1=-2.00, w2=-3.00 -> 곱 -2, 6 -> 합 4 -> *-1 = -1 -> exp = 0.37 -> +1 = 1.37 -> 1/x = 0.73 (p.6). backward는 출력에서 1.0으로 시작해 (p.7): 1/x 노드 -> -0.53 (p.8, 국소 미분 -1/x^2), +1 노드는 그대로 -0.53 (p.9), exp 노드는 -0.53 * e^x = -0.20 (p.10), 곱 노드는 서로 상대 값을 곱해 w0 gradient 등 계산 (p.11: -0.20, 0.20, 0.39, -0.39, -0.59 등).
- 교수님 설명 (W5 38:44-41:31):
  - 그래프의 구조: 아웃풋, 입력 activation, 아직 학습이 덜 된 weight. forward로 계산 후, 정답과 비교해 차이를 구하고, 반대쪽으로 그 기여도를 전파.
  - backward는 1.0에서 시작해서 각 노드의 미분 규칙대로 뒤로 간다. 결과로 w0의 gradient가 -0.20, w0 원래 값은 2.00. 교수님은 learning rate를 1로 두면 "빼서 다음엔 1.80으로 시작"이라고 구두로 말했다. 그러나 갱신식 w <- w - lr * gradient에 따르면 2.00 - (-0.20) = 2.20이므로 구두 값과 부호가 맞지 않는다(교수님 말실수 또는 전사 오류로 추정). 시험에서는 갱신식대로 계산할 것.
  - 메모리 관점: 각 노드를 계산할 때 이전 노드 일부(예: 곱셈의 두 입력)는 그 계산 후에는 필요 없어져 버릴 수 있다 (W5 40:30).
- 강조: 숫자 하나하나를 외우기보다 "국소 미분 규칙(곱 노드는 서로 상대 값을 곱하기, exp는 자기 값, 1/x는 -1/x^2, +는 그대로 통과)"으로 역전파를 따라갈 수 있어야 함. 이 예제는 슬라이드에 계산 값이 모두 있어서 시험에 응용되기 좋음 (추정).

## p.12 Backpropagation: Issues
- 슬라이드: forward 중에 backward에서 쓰일 중간 데이터를 메모리에 계속 들고 있어야 한다.
- 교수님 설명 (W5 41:31-43:56):
  - 그래프 없이 forward를 돌린 뒤 backward로 거꾸로 훑기만 하면, 어떤 중간 값이 나중에 쓰일지 안 쓰일지 모르기 때문에 일단 다 갖고 있어야 한다. 그래서 이 구간에서 "backward 그래프가 있으면 쓰일 값과 안 쓰일 값을 구분해 필요 없는 값을 저장하지 않을 수 있다"고 이어짐.
  - (W4-1교시 12:53-18:38의 rematerialization 설명도 같은 문제의식: forward 중간값을 backward 때까지 들고 있어야 해서 메모리가 부족해진다. 매칭표상 이 부분은 OPT 자료 p.15-16이 본 출처, DL3 p.12는 배경.)
- 강조·시험 단서: backprop의 한계 = 중간 activation 저장으로 인한 메모리 부담.

## p.13-18 Automatic Differentiation (autodiff)
- 슬라이드: gradient 계산용 computation graph를 만든다. 같은 sigmoid 예제에서 backward 노드를 단계적으로 그래프에 추가해 가며(1/x의 도함수 -1/x^2, +1, exp, 곱 노드 등) dJ/dw0, dJ/dw1 계산까지 하나의 그래프로 만듦. p.13은 forward 그래프 제시, p.14-18은 backward 노드가 하나씩 붙는 과정.
- 교수님 설명 (W5 41:31-43:56):
  - autodiff는 forward pass를 기반으로 backward pass를 그래프로 만들어 둔다: 노드를 복사하고, 각 노드에 그 노드의 도함수 함수를 넣고, backward 계산에 실제 필요한 값들을 어디서 가져와야 하는지 edge로 연결한다.
  - 이렇게 그래프를 만들면 사람이 forward/backward를 따로 생각하지 않고 그래프를 한 번 돌리면 학습이 된다.
  - 장점: 필요 없는 중간 데이터를 저장하지 않는 최적화가 가능하고, 그래프가 있으니 학습 스케줄 최적화도 쉬워진다.
  - PyTorch에서도 autodiff가 중요: inference는 바로 돌릴 수 있지만 backward는 바로 돌릴 수 없다. "PyTorch 2.0이 autodiff를 어떻게 더 효과적으로 하는지는 직접 찾아보라"고 안내 (이후 8주차 AOTAutograd로 연결, PT 자료).
- 강조·시험 단서: autodiff = 그래프 기반(forward->backward를 하나의 그래프로 생성), 필요 없는 중간 데이터를 저장하지 않게 최적화 가능. backprop은 구현이 쉽지만 메모리/스케줄 최적화에 불리 (p.19 요약과 일치).

## p.19 Summary & References
- 슬라이드: Numerical differentiation은 구현 정확성 검증용. Backpropagation은 이해/구현이 쉽지만 메모리 사용과 스케줄 최적화에 나쁨. Automatic differentiation은 전체 computation graph에 gradient 계산을 생성하므로 시스템 최적화에 좋음. 참고: Stanford CS231n, "Automatic differentiation in machine learning: a survey".
- 교수님 설명: numerical differentiation은 강의에서 언급 근거 없음(강의 미다룸). backprop vs autodiff의 비교는 W5 41:31-43:56에서 구두로 같은 취지(위 p.12-18)를 말함. 참고 문헌은 안내하지 않았음(녹취상).

## p.20 Quantization (구획 표지)
- 교수님 설명 (W5 43:56-46:17, 양자화 도입): 딥러닝 컴파일러(TensorRT는 NVIDIA, XLA/JAX는 Google 계열)는 기본적으로 두 가지 일을 한다. (1) kernel fusion: 많은 커널을 합쳐 하나로 만듦, (2) quantization. 이 둘이 컴파일러의 핵심 작업. (DLC 자료와도 연결)

## p.21 Floating Point Notation
- 슬라이드: 이진 과학적 표기. 정수와 달리 binary point가 고정되지 않아 floating point라 부름. 정규화 형태 (-1)^s * 1.xxx * 2^y. s=sign, x=significand(mantissa), y=exponent. FP32 비트 배치: sign 1, exponent 8, significand 23.
- 교수님 설명 (W5 54:43-58:47):
  - 비트 구성: 1비트 부호, 8비트 지수부(몇 승인지), 23비트 유효숫자(significand). 이 형식은 전 세계 규약(표준)이라 임의로 바꿀 수 없다(하드웨어가 이 규약대로 계산함).
  - 부동소수점의 정확도는 유효숫자(significand) 길이로 결정: 길수록 실제 숫자에 가까운 값을 표현할 수 있음. 곱하고 나누는 과정에서 유효숫자가 부족하면 원래 값과 달라지는 문제가 생긴다.
  - 부동소수점 연산이 느린 이유 (W5 47:56-49:09): 지수(exponent)와 유효숫자를 따로 계산해야 하기 때문. 정수로 바꾸면 무조건 빨라진다.
- 강조: FP32 = 1/8/23. 정확도는 significand, 범위는 exponent가 좌우.

## p.22 Floating-point Representation (FP32 & FP16)
- 슬라이드: IEEE 754 32비트는 biased notation, bias 127 (실제 지수 = Exponent 필드 - 127), double(64비트) bias 1023. 16비트(half)는 bias 15, 필드 sign 1, exponent 5, significand 10. 값 = (-1)^s * (1 + significand) * 2^(exponent - bias).
- 교수님 설명: bias 수치(127, 15, 1023)와 값 계산식은 녹취에서 설명 근거 없음(강의 미다룸). 16비트 포맷의 존재와 FP16 vs 32비트 비교는 W5 49:09-50:21 및 57:50에서 간접 언급(유효숫자 비트 수가 달라짐). 시험 대비는 슬라이드의 bias 값과 비트 폭을 직접 암기해야 함.

## p.23 Fixed-Point Representation
- 슬라이드: 정수 + bias로 표현. y = s*x + z (slope와 bias). 예: s=1, z=5이면 3비트 정수 0-7이 5-12로 매핑.
- 교수님 설명 (W5 1:00:44-1:06:02):
  - 정수 표현: 3비트면 2^3 = 8개의 서로 다른 숫자를 표현. 이를 0~7로 매핑할 수도 있고, 0, 0.5, 1, ...로 매핑하면 8개의 구별되는 값이 소수를 나타낸다. "정수 계산이지만 소수를 표현"하는 것이 fixed-point 소수.
  - 이때 인접 값 간의 간격이 scale factor (슬라이드의 slope s). TensorRT 등에서는 scale factor라고 부른다. 그리고 "중간 지점이 어떤 실수값을 의미하는지"를 정해 주는 값이 zero value (bias, 슬라이드의 z; 전사에서 '바이러스'로 오인식됨, zero point).
  - 정하는 방법: 어떤 연산자의 출력을 샘플 입력으로 돌려 분포를 보고, 가장 많이 나오는 값(예 0.7)을 중앙으로, 양쪽에 균등하게 정수를 배분해 범위를 정한다. 그 간격이 scale factor, 중간값이 zero point. TensorRT는 연산자별 입출력 분포에 따라 scale/bias를 자동 결정.
- 강조·시험 단서: scale factor = 정수 값 간 실수 간격, zero point(bias) = 정수 영역 중심에 대응하는 실수 값. y = s*x + z.

## p.24 bfloat16 Floating-point Format
- 슬라이드: Brain Floating Point. Google TPU, Intel AI processors(Nervana), Xeon 등에서 사용.
- 교수님 설명 (W5 50:21-50:49, 57:50-59:36, 1:06:02-1:06:44):
  - bf16은 FP32와 같은 8비트 지수부, 1비트 부호를 쓰고 유효숫자만 줄인 16비트 포맷(FP16과 다르게 지수부가 큼). ML에서는 값 자체의 절대 정밀도보다 이웃 값과의 차이(상대적 차이)가 중요해서, 지수부를 유지해 표현 범위를 FP32와 거의 동일하게 만드는 것이 중요하다.
  - 하드웨어가 네이티브로 지원해야 하므로 새 CPU/GPU/TPU는 연산기에 bf16 계산 기능을 추가했다 (Google TPU, Intel, GPU 등이 사용).
  - FP16을 INT8로 줄이는 식의 연구, bf16에서 INT8로 줄이는 논문이 많다 (W5 50:21-50:49).
- 강조·시험 단서: bf16 = FP32와 동일한 지수 8비트, 유효숫자 축소. 이유 = ML에서는 범위가 정밀도보다 중요, HW 지원 필요.

## p.25 Check: Reducing the Precision of MAC (누산기 정밀도)
- 슬라이드: 누산(accumulation)은 입력보다 높은 정밀도를 가진다 (그림).
- 교수님 설명 (W5 1:06:52-1:13:43):
  - FP32 x FP32 = FP32이지만, 정수는 n비트 x n비트를 곱하면 범위가 늘어 2n비트 결과가 나온다 (예: INT32 x INT32 -> 내부적으로 INT64, 이를 다시 줄여서 출력 비트 수로 맞춤).
  - DL 연산은 MAC(곱한 뒤 같은 값에 계속 누적)이므로 곱 결과를 계속 더하면 값이 더 커진다. 누산기(accumulator)에는 곱 결과 비트수에 추가 비트가 필요하고, 몇 번 누적하느냐(reduction 길이)에 따라 필요한 비트 수가 늘어난다(교수님은 값이 커질 수 있으므로 상당히 넓은 폭이 필요하다고 설명).
  - 하지만 누산기 비트를 무작정 늘릴 수 없다: 누산기는 중간값을 저장하는 메모리(레지스터)이고 GPU의 tensor core마다 있어서 개수가 많기 때문에 비트를 늘리면 메모리/면적을 크게 소비. NPU/tensor core 설계자는 이 비트 수 결정이 큰 문제. 더구나 weight가 작아 값이 작게 유지되면 추가 비트는 낭비이고, 큰 값이 계속 나오면 부족해짐.
  - 그래서 weight를 작게 유지(weight decay 등)하는 것이 중요: 정수 계산에서는 weight가 크면 누산기가 더 많은 비트를 필요로 하고, 한계를 넘으면 saturation이 발생하여 정확도가 확 떨어진다 (W5 1:11:47-1:12:43).
- 강조·시험 단서: "정수 MAC에서 누산기는 입력보다 넓은 비트가 필요 (2n 이상)". 누산기 폭 결정이 HW 설계의 핵심 trade-off.

## p.26 Post-Training Quantization (PTQ)
- 슬라이드: Static quantization이 널리 쓰인다. (그림, maartengrootendorst 블로그 인용)
- 교수님 설명 (W5 1:13:43-끝):
  - 양자화는 두 가지: PTQ(Post-Training Quantization)는 학습이 끝나 floating point weight가 정해진 모델을 사후에 양자화. QAT는 아래 p.27.
  - 정확도는 QAT가 무조건 좋다고 정리. PTQ가 어떻게 하는지는 5주차에서 calibration 등으로 부분 설명(아래 p.31-32), 상세는 "다음 시간"으로 넘김.
  - Static quantization이라는 표현은 녹취에서 근거 없음.

## p.27 Quantization Aware Training (QAT)
- 슬라이드: "fake" quant를 도입한다.
- 교수님 설명:
  - W5 1:13:43-1:15:00: QAT는 학습 단계에서 양자화 효과를 시뮬레이션하며 학습하므로, 나중에 양자화해도 정확도 하락이 적다. 단점: 학습 중 계속 quantization/dequantization을 해야 해서 훨씬 느리고 연산도 많다. LLM은 이미 학습된 모델이라 QAT를 하기 어렵다(필요하면 fine-tuning 정도).
  - W7 14:48-17:38 (자세한 설명은 p.33 참고): simulated quantization = fake quant, 양자화된 것처럼 값을 바꿔 학습하는 것.

## p.28 Quantization Example (Jacob et al., CVPR 2018)
- 슬라이드: "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference" (CVPR 2018). 양자화 스킴: q = 양자화된 정수(fixed-point), r = 실수(float), S = scale, Z = zero-point(bias). r = S(q - Z).
- 교수님 설명 (W7 08:08-10:12, 및 W7 00:00-01:50):
  - 실수 r을 정수 q로 표현: r = S(q - Z) (녹취에서는 'x 곱하기 (q 마이너스 z)' 형태로 풀이).
  - 이 논문을 이해해 보길 권함. 나아가 구버전 TensorFlow 코드를 보면 실제 학습 시 이것이 어떻게 구현되는지 볼 수 있고, TPU용 양자화 코드는 볼 만하다고 추천 (W7 31:46).
  - LLM에서는 이 기본 기법 위에서, weight/activation 중 무엇을 더 양자화할지, KV cache를 어떻게 양자화/압축할지(K와 V 중 어느 쪽을 줄일지), 중요하지 않은 채널이나 attention head를 어떻게 더 줄이거나 버릴지 등 연구가 많다. 이들도 기본적으로 같은 양자화 기법을 이용한다 (W7 09:13-10:12).

## p.29-30 Quantized MAC Process in DNN
- 슬라이드: p.29: O[i,k] = sum_j W[i,j] * I[j,k], O[0,0] = sum_{j=0}^{CHW-1} W[0,j] * I[j,0]. p.30: W=1, I=2, O=3로 두고 r = S(q - Z)를 대입:
  - S3 (q3 - Z3) = sum S1 (q1 - Z1) * S2 (q2 - Z2)
  - q3[i,k] = Z3 + (S1 S2 / S3) * sum (q1[i,j] - Z1)(q2[j,k] - Z2)
  - (Z를 정리한 마지막 줄) q3[i,k] = (S1 S2 / S3) * sum q1[i,j] * q2[j,k] (슬라이드 마지막 줄 표기 그대로; Z 항은 상수로 별도 처리)
- 교수님 설명 (W7 00:00-08:08):
  - 하나의 출력은 weight 행(row)과 activation 열(column)의 내적(곱의 누적). 이 식에 r = S(q - Z)를 넣어 q1, q2(입력 정수)로 q3(출력 정수)를 계산하는 식으로 바꾸면 된다. 식을 이항하여 S3로 나눈 뒤 Z3를 더함 -> 새 scale로 S1 S2 / S3가 나옴.
  - 상수 처리 아이디어: S1, S2, S3, Z1, Z2, Z3는 학습/양자화 시점에 정해지는 상수. 그래서 S1 S2 / S3는 한 번만 계산해 두면 된다. Z1과 Z2 관련 항을 전개하면 q1*q2, q1*Z2, Z1*q2, Z1*Z2 네 항이 되는데 이 중 weight에 해당하는 q1은 이미 알고 있으므로 (인퍼런스 때 바뀌는 것은 입력 activation뿐) q1*Z2, Z1*Z2 같은 항은 미리 한 번 계산해 둘 수 있다. 결국 실시간으로 꼭 계산해야 하는 것은 q1 * q2의 누적뿐이고 나머지는 거의 상수 로드 + 뺄셈으로 끝난다.
  - 또 S1 S2 / S3 곱은 잘 만들면 shift로 대체 가능 (이후 p.38의 dyadic number와 연결). 전부 정리하면 "정수 곱 하나"와 비슷한 비용이 된다. 단, 정수 연산이 3 사이클, FP 곱이 20 사이클이라 해도 식이 복잡하면 오히려 느려질 수 있으므로 "무엇을 한 번만 계산하면 되는지" 고민하는 것이 중요 (W7 04:56-05:48).
  - 이 식 유도의 의의: TPU 같은 정수 하드웨어에서 부동소수점으로 학습된 모델을 최대한 잘 돌리기 위함. 교수님은 최근에는 LLM에 수식을 넣으면 설명해 주니 이해에 활용하라고 언급.
- 강조·시험 단서: q3 = Z3 + (S1 S2 / S3) * sum (q1 - Z1)(q2 - Z2). 이 식의 유도와 "미리 계산 가능한 항(상수)"을 설명하는 문제 가능성 높음 (시험 범위 직접 언급은 녹취에 없음, 추정).

## p.31 An Issue for Quantization: Scale Factor (saturation threshold)
- 슬라이드: threshold를 이용한 saturation. (그림: 8-bit Inference with TensorRT)
- 교수님 설명:
  - W7 10:12-13:46: 최적의 scale factor에 정해진 답은 없다(입력 분포가 달라지면 이전 선택이 안 맞음). 흔한 방법은 min/max: 절댓값 max를 기준으로 [-max, +max]를 128개 등간격으로 나누면 간단하지만, 드물게 큰 outlier 하나 때문에 간격이 너무 커져 대부분의 값이 소수의 정수에 몰린다. 그래서 outlier는 포기하고(saturation시켜 잘라 냄) 범위를 줄이면 간격이 촘촘해져 해상도(precision)가 높아진다.
  - W5 23:32-26:36 (이 쪽에 대응된다고 매칭표에 있음, 추정): 개/고양이 판별기 일화. 점수가 0-255로 제한되어 있다가 weight가 커져 둘 다 255로 saturation되면, if-else 판정 순서에 따라 항상 같은 쪽이 선택되는 버그가 생겼고 원인을 찾는 데 연구실이 약 3개월 걸렸다. 신경망은 설명이 어렵다. 결론: weight를 너무 작지도 크지도 않게 normalization으로 맞춰야 한다. 또 W5 1:11:47-1:12:43에서 100개 레이어 중 세 번째에서 saturation이 난 뒤 계속 전파되어 100만 번 중 한 번 일본어 토큰이 나오는 식의 문제는 디버깅 불가라고 경고.
- 강조·시험 단서: saturation(범위 밖 값을 threshold로 자르기) vs 해상도 trade-off. outlier 처리가 핵심.

## p.32 Threshold Selection
- 슬라이드: threshold는 어떻게 고르나? - 샘플 배치들의 평균 min/max, 평균과 표준편차, TensorRT의 calibration.
- 교수님 설명:
  - W5 52:45-54:43: 양자화에서 가장 중요한 것은 accuracy drop 최소화. 그러려면 실제 미래에 돌릴 입력과 비슷한 입력 세트로 profiling을 하고 각 연산자의 입출력 값 분포(히스토그램)를 그려 범위(어디서 어디까지 잡을지)를 정해야 한다. 딥러닝 컴파일러(TensorRT)가 가장 집중하는 부분. FP16->INT8 변환 자체(type casting)는 쉽다. 중요한 것은 분포에 맞춰 범위를 정하는 일.
  - W7 13:46-14:48: TensorRT에 양자화를 시키면 calibration dataset(입력 셋)을 달라고 하고, 그것을 돌려 값을 모은 뒤 분포에서 threshold를 정해 scale factor와 zero point를 결정한다. 여러 후보 threshold로 실험하여 가장 좋은 것을 선택. TensorRT는 가장 단순하고 어느 정도 좋은 방법을 쓰며 최선을 추구하지는 않는다.
- 강조·시험 단서: calibration = 대표 입력 셋으로 분포를 얻어 threshold/scale/zero-point를 정하는 과정.

## p.33 Quantization-Aware Training
- 슬라이드: PTQ보다 좋다. forward에서 양자화 효과를 시뮬레이션하고, backpropagation에서는 weight와 bias를 floating point로 갱신.
- 교수님 설명 (W7 14:48-17:38):
  - 최종 모델은 integer 값(예: INT8)과 bias로 계산하지만, 학습 중에는 simulated quantization(fake quant)을 한다: weight가 FP로 들어오면 양자화를 거친 값으로 바꿔 계산하고(activation도 fake quant), 이렇게 학습한 뒤 실제로 양자화하면 정확도가 잘 유지된다.
  - 논문의 그래프 해석: x축 latency(낮을수록 좋음), y축 top-1 accuracy(높을수록 좋음). 좌상단이 좋은 위치. 8비트 양자화 후 모델이 좌상단으로 이동(latency 크게 감소, 정확도 약간만 하락).
- 강조: QAT에서 forward는 fake quant, backward는 float. PTQ보다 정확도 우수하나 학습 비용 증가 (W5 1:14:59).

## p.34 FPGA Solution @Microsoft Brainwave
- 슬라이드: ms-fp8, ms-fp9. 재구성 가능한 자원에 효율적으로 packing. FPGA 기반 Catapult로 유연한 솔루션.
- 강의 미다룸 (녹취에 Brainwave/FPGA 언급 없음).

## p.35 GPU Tensor Cores
- 슬라이드: convolution과 GEMM 가속용 특수 유닛. 한 명령으로 행렬 multiply-accumulate. 많은 dot product를 병렬 수행. cuDNN, cuBLAS 라이브러리에 구현.
- 교수님 설명 (W7 17:38-18:49):
  - Tensor core는 텐서 형태 입력을 받아 곱하고, bias를 더하고, accumulate하여 값을 만든다. GPU 세대가 오를수록 tensor core가 개선되므로, 이를 제대로 쓰려면 라이브러리와 CUDA 버전도 함께 올려야 최대 성능이 나온다.
  - (W4-2교시 12:05-13:08에서도 MAC을 빠르게 하는 유닛으로 tensor core 설명, DL2 p.21 참고.)

## p.36 Mixed-precision Quantization (1)
- 슬라이드: 단일 균일 정밀도(INT8, INT4)는 정확도-효율 trade-off가 최적이 아닐 때가 많고, mixed precision은 이를 미세 조정할 수 있다. (Survey of Quantization Methods, arXiv 2103.13630)
- 교수님 설명 (W7 18:49-24:05):
  - 설정: 모델이 모두 FP32이고 정확도가 98%, 목표는 97%라고 하자. 전부 INT8로 하니 96.7%로 목표 미달. 전부 INT16으로 올리면 정확도는 맞지만 weight/메모리가 모두 두 배가 되어 싫다.
  - 그래서 레이어별로 정밀도를 다르게 한다: 앞쪽 레이어 하나를 INT16으로 올려 보니 96.9%, 다른 (마지막쪽) 레이어도 올리니 97.08% 등으로 목표 달성. 즉 몇 개 레이어만 높은 정밀도로 복귀시켜도 정확도를 맞출 수 있고, 거의 uniform INT8 수준의 속도와 메모리 절감을 얻는다.
  - 실제 양자화 모델은 처음부터 끝까지 균일하지 않다: 처음과 끝은 높은 정밀도(처음은 정확도가 중요해서), 중간은 낮은 정밀도로 가는 경향. 정확도 민감도가 큰 레이어는 높은 정밀도로 복귀시킨다.

## p.37 Mixed-precision Quantization (2, 상세)
- 슬라이드: 양자화 민감도는 레이어, 채널, 연산자(GEMM vs softmax vs layernorm)마다 크게 다르다. 어떤 레이어는 4비트에도 견디고 어떤 것은 8비트나 FP16이 필요하다. 하나의 전역 정밀도로는 이 다양성을 담을 수 없다. MPQ는 레이어별 또는 채널별 정밀도 할당을 제공한다.
- 교수님 설명: p.36과 같은 구간(W7 18:49-24:05)에서 레이어별 정밀도 차등을 설명. 연산자별(softmax, layernorm) 차이는 명시 근거 없음. 채널별 양자화는 W7 09:13-10:12에서 "중요하지 않은 채널은 더 줄이고, attention head 일부는 버리기도 한다" 정도로 언급.

## p.38 HAWQ-V3: Dyadic Neural Network Quantization
- 슬라이드: hardware-aware mixed-precision integer-only 양자화 프레임워크. 완전 정수 추론(FP32 없음, division 없음): scaling factor를 dyadic number(b/2^c 형태의 유리수)로 강제하여, division을 INT32 정수 곱과 bit shift로 수행. ILP 기반 hardware-aware mixed precision: Hessian 기반 민감도, ILP가 제약(size, BOPS, latency) 하에 bit-width 할당. INT4/8을 TVM backend(DL 컴파일러)로 구현. ICML 2021.
- 교수님 설명 (W7 24:05-31:46):
  - 논문 이름이 "HAWQ"(전사에서 '포크'로 오인식)이고 V1, V2, V3로 같은 주제의 논문을 3개 냈다. 설명: V1은 처음 시도, V2는 GPU에 잘 활용, V3는 (전사 불명확) 하드웨어/실행 환경에 완전히 통합해 자동화 (슬라이드상으로는 TVM backend 구현으로 추정).
  - 방식: 모든 레이어를 16비트, 8비트 등으로 균일하게 양자화한 모델을 먼저 만들고, 레이어별 민감도(한 레이어씩 바꿨을 때 정확도가 얼마나 떨어지는지)를 측정한다. 민감도가 높은 레이어는 high precision 유지, 둔감한 레이어부터 하나씩 비트를 낮춰 가며 목표를 맞춘다.
  - 민감도는 gradient의 변화(2차 미분, Hessian 기반)로 본다: 곡선이 완만하면 둔감하고 급하면 민감하며, 이를 알기 위해 두 번 미분(변곡점/곡률)한다.
  - 목표(제약) 설정: 모델 크기 최소화, 연산량(BOPS) 최소화(연산량과 실제 속도는 다를 수 있음: GPU에 안 맞으면 연산량이 줄어도 속도 이득이 적음), latency. 이를 Integer Linear Programming(ILP)으로 최적화. 예: 모델 크기를 줄이는 것이 목표이면 가장 큰 레이어 중 정확도 영향이 적은 것부터 정밀도를 낮춰 목표 크기에 도달.
  - dyadic number: 어떤 값을 2의 거듭제곱으로 나누는 것(b/2^c). 곱셈이 매우 느리고 shift는 빠르므로 2의 배수로 나누면 shift로 처리 가능 (앞서 Winograd 설명과 같은 맥락). 이를 scale factor에 적용한 것.
- 강조·시험 단서: HAWQ-V3 핵심 3가지 = integer-only(division 없음, dyadic scaling), Hessian 기반 민감도, ILP로 제약(size, BOPS, latency) 하 bit-width 할당. 시험 출제 여부는 녹취에서 확인 불가.

## p.39 HAWQ-V3: Experimental results
- 슬라이드: 실험 결과 그림/표 (ICML 2021).
- 강의 미다룸 (녹취에서 수치 설명 없음). 논문이 2021년이라 5년 전 것(교수님 일화)이며 코드가 공개되어 있다고만 언급.

## p.40 HAWQ-V3 - ResNet18 ILP Code Review
- 슬라이드: ILP 코드 리뷰 (ResNet18).
- 교수님 설명 (W7 31:02-31:46): 코드가 공개되어 있고, 실제로 다 돌릴 필요는 없다. 코드를 LLM에 넣으면 설명해 주니, 모델을 uniform하게 여러 레벨로 양자화해 놓고, 애매한 경우 어떤 레이어를 16비트로 복귀시킬지 어떻게 결정하는지 고민 흐름만 볼 것을 권함. (슬라이드의 코드를 직접 한 줄씩 설명한 것은 아님.)

## p.41 Questions?
강의 미다룸.

---

## 슬라이드 외에 같은 구간에서 나온 보충 내용
- 양자화의 목표 두 가지 (W5 46:17-52:45): (1) 속도 향상, (2) 메모리(모델 크기) 감소. 속도는 대부분 맞다(정수 연산이 부동소수점보다 훨씬 빠름). 크기는 비트 수를 줄여야만 줄어든다: FP16 -> INT16은 같은 크기라 의미 없고, INT8/INT4, 극단은 BNN(binary)까지. 부작용은 정확도 하락. 그래서 "속도와 크기 이득을 극대화하며 정확도 하락을 최소화"하는 것이 핵심이고 관련 연구가 매우 많다. 이 때문에 레이어 일부만 INT8/INT16 유지, INT4 모델에서는 절반 정도는 다른 정밀도를 쓰는 사례, 마이크로스케일링(MX format, MXFP4 등)이 언급됨. (MX는 W5 50:49-51:54에서 GPT-oss가 쓴다고 짧게 언급)
- 양자화 연구는 "숨만 쉬어도 논문이 나온다" 할 만큼 많고(W7 32:50), 구글 TurboQuant 계열 발표로 메모리 회사 주가가 흔들린 일화를 언급(전사 '사고 펀트'; 정확한 이름은 불확실, 추정). 양자화는 메모리 용량을 줄이는 큰 동력.

---

## 핵심 개념 (10개 이내)
1. Backpropagation: chain rule로 local computation. 한 단계 끝나면 이전 값을 버릴 수 있어 메모리 절약. 단점은 forward 중간값 저장.
2. Automatic differentiation: forward 기반으로 backward 그래프를 만들어 필요 없는 중간 데이터를 저장하지 않게 최적화. PyTorch autograd/2.0의 기반.
3. 양자화의 두 가지 목표: 속도 향상과 모델 크기 감소. 대가는 정확도 저하. 정확도 하락 최소화가 핵심.
4. 부동소수점 구조(FP32 = 1/8/23)와 bf16(지수 8비트 유지, 유효숫자 축소). ML은 범위가 더 중요.
5. Fixed-point 표현과 scale factor(정수 값 간 실수 간격), zero point(bias): r = S(q - Z).
6. Quantized MAC: q3 = Z3 + (S1 S2 / S3) * sum (q1 - Z1)(q2 - Z2). 상수 항을 미리 계산, S1 S2 / S3는 shift로 대체 가능.
7. 정수 MAC의 누산기는 입력보다 넓은 비트 필요 (n x n -> 2n + 추가 비트). 누산기 폭은 HW trade-off. weight가 크면 saturation.
8. Calibration/threshold 선택: 대표 입력 셋으로 분포를 얻고 outlier를 잘라(saturation) 해상도를 확보. TensorRT calibration.
9. PTQ vs QAT: PTQ는 학습 후 양자화, QAT는 fake quant로 학습해 정확도가 더 좋지만 학습 비용 증가(LLM에는 부적합).
10. Mixed-precision(레이어별 정밀도 차등)과 HAWQ-V3(Hessian 민감도 + ILP + dyadic scaling, integer-only).

## 예상 문제 5개 (정답 포함)
1. Q. backpropagation이 메모리 측면에서 갖는 장점과 한계, 그리고 automatic differentiation이 이를 어떻게 개선하는지 설명하라.
   A. 장점: chain rule 덕분에 한 노드의 gradient를 구할 때 바로 뒤쪽 gradient와 국소 미분값만 있으면 되어 계산이 끝난 중간값을 빨리 버릴 수 있다. 한계: 그래프 없이 forward 후 거꾸로 훑으면 어떤 중간값이 나중에 쓰일지 알 수 없어 backward에 쓰일 중간 데이터를 forward 동안 모두 보관해야 한다. autodiff는 forward를 기반으로 backward를 하나의 그래프(노드별 도함수, 필요한 값을 잇는 edge)로 만들어 두므로 필요 없는 중간 데이터를 저장하지 않는 최적화와 스케줄 최적화가 가능하다.
2. Q. 양자화의 두 가지 목표와 부작용을 쓰고, FP16 모델을 INT16으로 바꾸는 것이 왜 목표를 만족하지 못하는지 설명하라.
   A. 목표: 속도 향상, 모델(메모리) 크기 감소. 부작용: 정확도 하락. FP16과 INT16은 한 숫자를 표현하는 비트 수가 같아 크기가 줄지 않고(속도만 일부 이득), 크기를 줄이려면 INT8, INT4처럼 비트 수 자체를 줄여야 한다.
3. Q. 양자화 식 r = S(q - Z)를 이용해 행렬곱 O = W x I의 양자화 출력 q3를 나타내고, 추론 시 미리 계산해 둘 수 있는 항을 설명하라.
   A. q3[i,k] = Z3 + (S1 S2 / S3) * sum_j (q1[i,j] - Z1)(q2[j,k] - Z2). S1 S2 / S3, Z1, Z2, Z3는 양자화 시점에 정해지는 상수라 한 번만 계산해 두면 되고(S1 S2 / S3는 dyadic화하여 shift로 대체 가능), weight(q1)는 이미 알려져 있으므로 전개한 항 중 q1*Z2, Z1*Z2 등은 미리 계산해 두고 추론 시에는 입력 activation과의 정수 곱 q1*q2 누적이 핵심 연산이 된다.
4. Q. bfloat16이 FP16과 다른 점과 ML에서 이 선택이 유리한 이유는? 또 정수 MAC에서 누산기를 입력보다 넓게 두어야 하는 이유는?
   A. bf16은 FP32와 같은 8비트 지수부를 유지하고 유효숫자만 줄인 16비트 포맷이라 표현 범위가 FP32와 거의 같다. ML에서는 값의 절대 정밀도보다 값들 사이의 상대적 차이와 범위가 중요하므로 유리하다(HW 네이티브 지원 필요). 누산기: n비트 x n비트 곱이 2n비트를 만들고 MAC은 곱 결과를 계속 누적하므로 값이 더 커져 추가 비트가 필요하다. 비트가 부족하면 saturation으로 정확도가 급락하며, 누산기는 tensor core마다 있어 무작정 넓힐 수 없다.
5. Q. min/max 기반 threshold의 문제점과 해결책, 그리고 mixed-precision quantization이 필요한 이유를 설명하라.
   A. 절댓값 max로 범위를 잡으면 드문 outlier 때문에 간격이 커져 대부분의 값이 소수의 정수에 몰려 해상도가 떨어진다. outlier를 saturation시켜 잘라 범위를 줄이면 간격이 촘촘해져 정밀도가 높아진다(calibration으로 분포를 보고 결정). 한편 전부 INT8이면 목표 정확도(예: 97%)에 못 미치고(96.7%), 전부 INT16이면 메모리가 2배가 되므로, 정확도 민감도가 높은 일부 레이어만 높은 정밀도로 복귀시키는 mixed precision이 필요하다 (HAWQ는 Hessian 민감도 + ILP로 이를 자동화).
