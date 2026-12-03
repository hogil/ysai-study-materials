# 2_deep_learning_overview_2 (DL2, 31쪽) 슬라이드별 정리

원본: `Week3/2_deep_learning_overview_2_ai_system_opt_2026.pdf`
표기: `W3-2교시 22:00` = 3주차 2교시 22분 00초, `W5 14:17` = 5주차(교시 구분 없음), `W4-1교시` / `W4-2교시` = 4주차. 녹취는 자동전사 오인식이 많아 문맥으로 교정했고, 확실하지 않은 부분은 (추정)으로 표시.

## 이 PDF를 설명한 녹취 (매칭표 기준)
| 녹취 | 구간 | 대응 쪽 |
|---|---|---|
| 3주차 2교시 | 22:00-36:47 | p.3-9 (ML 정의, cost function, optimizer) |
| 4주차 1교시 | 00:00-02:23 | p.7 복습 (SGD, Momentum의 메모리) |
| 4주차 1교시 | 18:38-25:21 | p.11-15 (복잡한 CNN 구조, Residual) |
| 4주차 2교시 | 00:00-끝 | p.16-24 (연산 구조, Conv, im2col, FFT, Winograd) |
| 5주차 | 00:00-02:53 (복습), 14:17-21:14, 22:34-23:32, 26:36-29:57 | p.23-24 복습, p.25, p.29, p.30 |

강의 미다룸(녹취 검색 결과 근거 없음): p.2, p.10, p.22, p.26-28, p.31. p.3-4는 한두 문장만 언급.

---

## p.1 표지
강의 미다룸 (표지).

## p.2 Deep Learning (Eyeriss tutorial 그림)
- 슬라이드: 제목과 Eyeriss 튜토리얼 그림만 있음.
- 강의 미다룸.

## p.3-4 Classic ML에서 Deep Learning으로 / Deep Learning 예시
- 슬라이드: 고전 ML은 사람이 설계한 feature -> feature 매핑 -> 출력. DL은 단순 feature -> 추상 feature 층(여러 층) -> 매핑 -> 출력. p.4는 Goodfellow 책의 예시 그림.
- 교수님 설명 (W3-2교시 22:00-23:11): 히든 레이어가 아주 많고, 히든 레이어의 파라미터(feature들)는 모델이 알아서 학습한다고 짧게 언급. 예전에는 object detection 같은 일을 feature를 사람이 설계해서 했다는 취지로 이어짐. (슬라이드를 하나씩 짚은 것은 아니고 흐름상 이 대목으로 추정)
- 강조: 슬라이드 양이 많아 일부는 건너뛴다고 직접 말함 (W3-2교시 22:00).

## p.5 Machine Learning 101 (Mitchell의 정의)
- 슬라이드: "경험 E로부터 과제 T에 대한 성능 P가 개선되면 학습한다." 예: 이미지 분류 (T=클래스 예측, E=라벨 있는 이미지, P=정답률). 알고리즘 구성: E=데이터셋, P=cost(loss) 함수(예 MSE), T=최적화 전략이 있는 모델(예 regression, gradient descent).
- 교수님 설명 (W3-2교시 22:00-23:58): 이 첫 문장이 매우 중요하다고 강조. ML 프로그램은 경험(데이터)을 가지고 여러 과제를 수행하며 성능을 재고, 그에 맞춰 모델을 학습시키는 것. 필요한 것은 데이터와 "정확도가 얼마나 좋은가" (이것을 performance라 부름).
  - 시스템/SW/HW 하는 사람에게 performance는 "속도"인데, ML 쪽에서 performance는 "정확도"라서 용어가 혼동된다고 지적.
  - 학습의 목표는 이 performance를 잘 재서 error(loss)를 줄이는 것. "맨날 loss function, loss가 얼마나 줄어드느냐" 얘기를 한다.
- 강조·시험 단서: ML에서 performance = 정확도(loss), 시스템에서 performance = 속도. 이 구분을 직접 언급.

## p.6 Cost Function (+ Regularization: weight decay, dropout)
- 슬라이드: cost function은 주어진 데이터에 대한 성능(예측 vs 정답의 오차)을 수치화. Regularization: weight decay(L2/L1)는 작은 가중치를 선호하도록 하는 항(Cost = MSE + lambda * sum(w^2) 이 L2, |w|가 L1). Dropout은 노드를 임시로 제거해 파라미터를 공유하는 큰 앙상블을 학습.
- 교수님 설명:
  - cost function (W3-2교시 23:58, 27:37): 에러(평균 오차)가 크면 문제이므로 cost를 줄이는 것이 최적화의 목표.
  - dropout (W3-2교시 25:33-27:37): 학습 시 한쪽 weight(edge)만 매우 중요해지고 값이 커지는 문제가 있다. 이를 막으려고 edge를 랜덤하게 50% 정도만 살려 여러 개의 다른 모델을 따로 학습하고 나중에 합친다(앙상블).
  - weight decay/regularization (W3-2교시 27:37-29:45): loss에 "모델 전체 weight 크기"를 추가해 두 가지(오차 + weight 크기)를 같이 줄이게 하면 각 weight가 작아진다. 절댓값(L1)이나 제곱(L2)을 쓰는 이유는 플러스/마이너스가 상쇄되지 않게 하기 위함. 제곱이면 L2, 절댓값이면 L1.
  - 이 내용은 5주차에서도 복습: weight decay는 weight 전체 크기를 작게 하는 효과 (W5 32:29-33:22).
- 강조·시험 단서: L2 = 제곱, L1 = 절댓값. weight를 작게 유지하는 것이 단순 정규화 목적이었지만, 이후 양자화에서 saturation 방지에도 중요하다고 연결함 (DL3 정리본 참고, W5 1:11:47).
- 교수님 본인은 이쪽(학습 알고리즘)은 전문이 아니고 속도 쪽이라고 말함 (W3-2교시 25:33).

## p.7 Optimization (GD, SGD, SGD+Momentum)
- 슬라이드: 가중치를 갱신해 cost를 최소화. GD는 목적함수의 gradient 반대 방향으로 갱신. SGD는 한 샘플 또는 미니배치로만 갱신. SGD+Momentum은 관련 방향으로 가속하고 진동을 줄임.
- 교수님 설명:
  - GD (W3-2교시 29:45-31:17): 에러가 큰 곳은 기울기가 크니 빨리, 가까워지면 기울기가 작아 조금씩 이동. 기울기를 보는 이유는 멀수록 기울기가 크기 때문.
  - SGD (W3-2교시 31:17-32:12): 봐야 할 데이터가 너무 많으면 전수조사 대신 샘플링을 한다. stochastic = 확률적으로 랜덤하게 뽑는 것. 100개 중 10개씩 뽑아 보면 연산량이 줄어든다.
  - Momentum (W3-2교시 32:12-34:54): local optimum에 빠지는 문제가 항상 있다. 기울기가 너무 작아 local minimum에서 못 빠져나올 때, 관성(내가 지금까지 가던 방향을 계속 가려는 성질)을 줘서 넘어가게 한다. Adam은 GD + SGD + Momentum 등을 모은 것. Adam이 항상 정답은 아니고 다른 optimizer가 더 좋은 경우도 있다 (W3-2교시 24:53, "Adam 많이 쓰죠" 질문 후).
  - 시스템 관점 (W3-2교시 34:54-36:47, W4-1교시 00:00-02:23, W5 33:22): momentum은 과거를 알아야 하므로 과거 이력을 메모리에 저장해야 하고(메모리 사용량 증가, 설명상 약 2배: W5 32:29-33:22), 가져와 합치는 연산이 추가되어 느려진다. 과거 연산에 의존하므로 동시에 많이 할 수 없어 병렬화에도 불리. 정확도는 좋아질 수 있지만 항상 좋은 것은 아니다. 처음엔 momentum 없이 대충 하다가 어느 정도 정확해지면 쓰는 식의 선택도 가능. 일부 연구는 속도를 위해 일부러 momentum을 뺀다.
  - 교수님의 원문 취지: "과거를 생각한다는 것은 미래를 볼 수 있다는 뜻이지만 메모리와 연산을 더 쓰므로 항상 좋은 것은 아니다." (W3-2교시 36:47)
  - 학습 속도 관련 (W5 32:29): 초기에는 learning rate를 크게 했다가 점점 줄이는 방식을 쓴다.
- 강조·시험 단서: "momentum = 과거 저장 = 메모리 증가 + 연산 증가 + 의존성". 교수님이 세 차례(3주차, 4주차, 5주차) 반복한 핵심 포인트.

## p.8-9 Deep Neural Networks
- 슬라이드: DNN은 ML 모델의 부분집합. deep = 여러 층. 선형 모델 + 비선형 변환. (Eyeriss 그림)
- 교수님 설명 (W3-2교시 22:00-23:11): 히든 레이어가 많다는 것, 그 파라미터는 학습으로 얻는다는 정도만 언급. 별도 상세 설명 없음.
- 비선형 변환이 필요한 이유는 W5 14:17-15:03에서 p.25와 함께 설명 (아래 p.25 참고).

## p.10 CNN 표지
강의 미다룸.

## p.11 Convolution Neural Network (LeNet, AlexNet, GoogLeNet, Inception BN, ResNet)
- 슬라이드: LeNet(conv, max-pool, softmax), AlexNet(ReLU, Dropout), GoogLeNet(다중 독립 경로, sparse weight), Inception BN(batch normalization), ResNet(residual 경로).
- 교수님 설명 (W4-1교시 18:38-20:04, 21:26): 옛날에 컨볼루션, 비선형 함수, normalization, pooling 레이어가 있었고, 이후 복잡한 네트워크들이 많이 나왔다. 복잡한 네트워크는 "시스템 연구하는 사람들이 좋아한다" (최적화할 거리가 많아서). 요즘은 Transformer도 이런 구조(여러 경로가 합쳐짐)가 있어 최적화 방식은 비슷. 모델 이름(LeNet, AlexNet 등)을 하나씩 짚지는 않음.
- 강의 미다룸: 각 모델의 세부 구조. 키워드 검색(LeNet, GoogLeNet)이 녹취 본문에 없음.

## p.12-14 LeNet / AlexNet / GoogleNet
- 슬라이드: LeNet 구성(Conv, Pooling, Flatten, FC, Softmax). AlexNet은 LeNet 대비 더 많은 데이터(ImageNet), 과적합 방지(dropout), 안정적 초기화(gradient 폭발/소실 문제). GoogleNet은 여러 경로로 파라미터 감소.
- 강의 미다룸 (녹취에서 모델별 설명 없음. p.11 항목의 일반 언급만 있음).

## p.15 Residual Net
- 슬라이드: 변환 결과를 입력에 더한다(변환 대신). vanishing/explosive value 문제를 부분적으로 해결.
- 교수님 설명 (W4-1교시 21:26-25:21):
  - skip connection(residual connection)은 계산 이전의 값을 점프시켜 계산 후 값에 더해 주는 것. 깊은 네트워크에서 gradient가 멀리 갔다 돌아오며 작아져 사라지는 문제를 해결해 아주 긴 네트워크 학습이 쉬워진다 (교수님도 "배운 대로 말한다"고 단서를 붙임).
  - 시스템 관점의 단점: 원래는 한 레이어 계산이 끝나면 앞 값을 버려도 됐는데, skip connection이 있으면 그 값을 계속 보관해야 한다. 입력과 출력 크기가 같으면 데이터를 두 배 가지고 있어야 한다(메모리 2배). 레이어가 여러 개 연속될수록 더 오래 보관. 특히 DenseNet 계열처럼 계속 residual이 이어지는 네트워크는 메모리 때문에 사라졌다 (교수님 표현: 메모리가 넘치니 차라리 FC로 합치는 쪽을 택함).
  - "요즘은 메모리가 중요해서 skip connection을 끊으려고 노력한다" (W4-1교시 25:21).
- 강조·시험 단서: skip connection의 장점(gradient 소실 완화)과 시스템 단점(중간값 오래 보관, 메모리 증가)을 함께 묻기 좋음.

## p.16 DNN Core Operations
- 슬라이드: Convolution(Non-linear Activation 포함), Fully-Connected, Pooling, Batch Normalization.
- 교수님 설명 (W4-2교시 00:00-02:45): 결국 GPU에서 도는 연산은 대부분 행렬-행렬 곱(GEMM) 형태. prefill은 여러 토큰을 같이 보므로 행렬-행렬, decode는 새 토큰 하나와 기존 정보를 합치므로 행렬-벡터 연산이 많다. 요즘은 모델 크기 측정에서 연산량(MAC)보다 weight 크기(메모리)를 본다. 이 구간은 슬라이드를 직접 가리키기보다 p.16-17 흐름의 도입 (매칭표상 '추정').
- 컨볼루션 자체의 중요도: 3-4년 전까지는 컨볼루션 최적화 연구가 많았지만 지금은 Transformer/attention이 주류라서 컨볼루션이 덜 중요하다 (W4-2교시 00:38-02:45).

## p.17-19 2-D Convolution (기본 / stride / padding)
- 슬라이드: 입력(H x W), 가중치(R x S), 출력(P x Q). 한 출력은 필터와 겹치는 입력 영역의 곱의 합. stride = 한 번에 이동하는 행/열 수, padding = 추가하는 0 행/열 수. 출력 크기: P = (H-R)/stride + 1 (padding 있으면 P = (H-R+2*pad)/stride + 1). Q도 같은 방식(W, S 사용).
- 교수님 설명 (W4-2교시 04:04-08:11):
  - 필터가 입력 위를 옮겨 가며 패턴을 매칭해 feature를 뽑는 것. 이렇게 필터가 윈도우처럼 옆으로 이동하는 방식을 sliding window라 한다. 학습은 이 weight 값들을 정하는 것.
  - 필터가 크면 출력이 작아진다. 그러면 가장자리(a 위치)의 중요한 정보는 필터가 한 번만 보게 되어 충분히 반영되지 않을 수 있다(교수님이 기술적으로 정확한 예는 아니라고 단서). 이를 해결하는 것이 zero padding: 필터 크기만큼 주변에 0을 붙여 출력이 입력과 같은 크기가 되게 한다.
  - padding의 단점: 정확도는 오를 수 있지만 메모리를 더 쓴다. 이미지가 작으면 padding 비율이 커서 비효율적이고, 이미지가 크면 상대적으로 덜하다.
- 강조·시험 단서: stride/padding 정의와 출력 크기 공식은 슬라이드에 있고(시험 암기 후보), 교수님은 padding의 장점(정보 보존)과 단점(메모리)을 말로 설명함.

## p.20 3-D Convolution
- 슬라이드: 입력 채널 C, 출력 채널 K, 배치 N 추가. 필터가 3D(C 채널)이고 필터 개수가 K개.
- 교수님 설명 (W4-2교시 07:16-08:11): 실제는 이미지가 여러 장(batch)이고, 필터도 2D가 아니라 3D, 필터도 여러 개여서 출력이 매우 많아진다. 세부 기호는 중요하지 않다고 함 ("여기서 상세한 건 지금 그렇게 중요하지 않다").

## p.21 3-D Convolution in a Program Form (7중 loop)
- 슬라이드: n, k, p, q, r, s, c 순의 중첩 for loop. h = p*stride - pad + r, w = q*stride - pad + s. OA[n][k][p][q] += IA[n][c][h][w] * W[k][c][r][s]. 마지막에 Activation 적용. "for each output convolution window".
- 교수님 설명 (W4-2교시 08:11-13:08):
  - 모든 딥러닝 연산(convolution, attention, FFN)이 결국 이런 형태이고 실제 계산은 이 한 줄뿐. 위치(인덱스)만 바꿔 가며 계속 반복. 이렇게 for문이 여러 차원으로 깊게 이어진 것을 deep nested loop라 한다.
  - 하는 일: 입력 activation과 필터 weight를 곱하고, 기존 출력 값에 누적. 곱하고 누적하는 이 연산이 MAC(Multiply-Accumulate) 연산. GPU는 이 연산을 병렬로 아주 빠르게 해서 DL에 쓰인다. 예: C = C + A*B.
  - 과거에는 모델이 얼마나 무거운지를 MAC 수로 보았지만, 요즘은 weight 크기(메모리)로 보는 경우가 많다. "모델 크기 표기만 봐도 그 시대에 무엇이 중요한지 알 수 있다."
  - Tensor Core는 이 MAC 연산을 텐서 형태 데이터로 빠르게 처리하는 유닛이고, 중요한 것은 (1) 얼마나 빨리 돌리느냐 (2) 그것을 위해 데이터를 얼마나 빨리 꺼내 오느냐.
  - 그래서 최적화는 이 loop를 대상으로: tiling, loop order 변경(reordering), loop 분할(split)로 여러 GPU에 나눔(tensor parallelism). NVIDIA 엔지니어도 사실상 이 loop 하나를 최적화하는 일이라고 표현.
  - tensor parallelism (W4-2교시 13:08-22:31): 오퍼레이터 하나를 쪼개 두 GPU에 나눠 넣고 각각 일부 loop 구간만 돌게 하면 됨(코드를 복사하고 loop 범위만 바꿈). 다만 마지막에 합쳐야 하고 동기화도 필요해서 쉽지는 않다. GPU 성능이 다르면 비율을 조정(예: 빠른 쪽에 70, 느린 쪽에 30). 쪼갤 수 있는 loop 차원(n, k, p, ...)과 위치, 분할 개수가 매우 많아 조합이 폭발하므로 auto-tuning 연구가 많다.
  - 라이브러리 원칙 (W4-2교시 23:41-25:24): 직접 코드를 최적화하는 것보다 NVIDIA가 내놓는 라이브러리(cuDNN 등)를 쓰는 것이 낫다는 취지. 라이브러리는 convolution을 여러 방식(아래 p.23-24)으로 구현해 두고 상황에 맞게 고른다.
- 강조·시험 단서: "모든 DL 연산 = deep nested loop + MAC". 매칭표상 tensor parallelism 구간은 슬라이드 없음(구두 설명)이고 p.21의 loop 변수와만 연결.

## p.22 Depth-wise Convolution
- 슬라이드: depth-wise conv의 기호 설명 그림 (K 대신 채널별 처리).
- 강의 미다룸 (키워드 검색 근거 없음).

## p.23 Convolution in more Detail (1): Direct vs GEMM(im2col)
- 슬라이드: Option 1 Direct Convolution(앞서 배운 방식). Option 2 GEMM: im2col로 convolution을 GEMM으로 변환.
- 교수님 설명:
  - Direct (W4-2교시 24:28-26:25): 원래 loop 코드대로 돌리는 방식. 이 코드는 loop 안에서 계산 여부 같은 판단이 많아 CPU에서 빠르다(CPU는 분기 예측이 좋음). GPU는 작은 코어 여러 개가 큰 작업을 나눠 하는 구조라 이런 코드와 잘 안 맞는다.
  - im2col+GEMM (W4-2교시 26:25-33:33): GPU가 행렬 곱을 아주 잘하므로 convolution을 전처리로 행렬 곱 형태로 바꾼다. im2col = image to column. 다차원(2D/3D) 입력 영역을 한 줄(column 벡터)로 펴서 이어 붙이면 입력 행렬이 되고, 필터들도 벡터로 만들어 합치면 weight 행렬이 되어, 두 행렬의 곱(GEMM)으로 같은 결과를 얻는다. cuDNN 같은 라이브러리가 이렇게 처리해서, 지금 GPU에서 보이는 모든 연산은 GEMM 형태.
  - 단점: im2col 자체가 메모리를 읽어 새 형태로 다시 쓰는 memory-bound 작업이고, 겹치는(overlapping) 입력이 중복 복사되어 메모리 사용량이 늘어난다(3x3 입력 9개 값이 sliding으로 중복되어 커짐). 요즘은 메모리가 귀하므로 항상 좋은 선택이 아님 (5주차 00:00-00:59에서도 "전처리 오버헤드와 계산 시간의 trade-off를 보고 선택"이라고 복습).
  - 결론: 어떤 방법이 항상 최선이 아니고 trade-off가 있어 라이브러리가 상황에 맞게 바꿔 쓴다.
- 강조·시험 단서: im2col의 장점(GEMM화로 GPU 효율)과 단점(메모리 증가/전처리 오버헤드). 라이브러리가 입력 형태에 따라 알고리즘을 고른다는 점.

## p.24 Convolution in more Detail (2): FFT, Winograd
- 슬라이드: Option 3 FFT 기반: 시간 영역 convolution = 주파수 영역 point-wise 곱. Option 4 Winograd: 중간값을 재결합해 곱셈 횟수를 줄임. 3x3 conv에 잘 작동. 예: Before 6 MULs, 4 ADDs -> After 4 MULs, 12 ADDs, 2 Shifts.
- 교수님 설명:
  - FFT (W4-2교시 33:33-35:52): 시간 영역을 주파수 영역으로 바꾸면 sliding window 계산이 element-wise 곱으로 바뀌어 연산량이 크게 준다. 결과를 inverse FFT로 시간 영역으로 되돌리면 같은 결과. 가끔 FFT 기반이 가장 빠른 경우가 있다. (교수님은 통신/신호처리 쪽 사람들이 초창기 DL에 많았다고 언급)
  - Winograd (W4-2교시 35:52-40:57, W5 00:59-02:53 복습): 수학적으로 식을 변형해 곱셈 수를 줄이는 대신 덧셈(과 shift)을 늘린다. 원래 곱셈 6, 덧셈 4 -> 곱셈 4, 덧셈 12, shift 2 (슬라이드와 동일). 연산자 총 개수는 늘어도 하드웨어에서 곱셈이 덧셈보다 매우 오래 걸리면 더 빠르다. 예시: 곱셈 20 사이클, 덧셈 1 사이클이면 곱셈 2개+덧셈 3개 = 43 사이클인데, 곱셈 1개+덧셈 더 많이 = 그보다 적음(교수님의 가상 예시).
  - 한계: 3x3 필터에서만 주로 효과적이고, 곱셈이 느린 특정 GPU 세대에서만 빠르다. 곱셈이 빠른 GPU가 나오면 이득이 사라진다. 그래서 항상 선택하면 위험하고 "하드웨어를 탄다." (5주차 복습: "선발장 컨볼루션에서만 잘 쓴다"라고 표현한 부분은 3x3 conv에서만 잘 쓴다는 뜻으로 추정)
  - "진짜 수학 잘하는 사람은 연산 수 자체를 줄인다" (시스템 하는 사람은 주어진 모델을 잘 돌리려 하지만 최고는 수학자라는 말, W5 00:59-02:02).
  - 요즘은 일반화보다 특수화(specialization)의 시대라는 이야기로 이어짐 (W5 02:53-10:18, 슬라이드 없음): 정해진 하드웨어, 정해진 모델, 정해진 연산자만 최고로 돌리면 된다. FlashAttention이 신세대 GPU(Hopper->Blackwell)마다 다시 나오는 사례 설명.
- 강조·시험 단서: Winograd = 곱셈 줄이고 덧셈 늘림(6/4 -> 4/12, shift 2), 3x3에 유효, 하드웨어 의존. FFT = 주파수 영역에서 element-wise 곱.

## p.25 Non-linear Activation Functions (ReLU)
- 슬라이드: ReLU y = max{0, x}. gradient vanishing을 줄이고 계산이 쉽다.
- 교수님 설명 (W5 14:17-21:14):
  - 비선형 함수가 없으면 앞뒤 레이어가 선형 결합으로 합쳐져 하나가 되어 feature를 잡지 못한다.
  - 가장 유명한 것은 sigmoid와 ReLU. ReLU가 많이 쓰이는 이유는 "가장 좋아서가 아니라 연산 시간이 가장 짧아서": 0보다 작으면 0, 아니면 x이므로 비교만 하고 끝. exponential, 나눗셈이 들어가는 함수는 훨씬 오래 걸림.
  - ReLU의 대표적 문제: 음수 구간의 gradient가 0이라 backward에서 gradient가 사라져 학습이 안 되는 문제. 이를 완화하려고 음수 구간에 약간 기울기를 주는 변형들(leaky 계열로 추정)이 나옴. 활성함수는 연구가 많아 새 것이 계속 나온다.
  - 하드웨어 관점: 새 활성함수가 나오면 NPU/HW 설계자가 매핑하기 어렵다. GPU는 코어에 special function을 빨리 하는 유닛이 있으나 NPU는 불가능하므로, NPU에서는 샘플링해서 LUT(lookup table)로 만들어 메모리에 둔다. 앞으로 유행하는 활성함수가 바뀔 수 있으니 LUT 방식이 유연하다. 단, 촘촘히 샘플링할수록 정확도는 오르지만 LUT 메모리가 커져서 비용이 든다. (이 LUT 개념은 W4-1교시 07:27-12:53 memoization과 연결)
- 강조·시험 단서: "ReLU가 쓰이는 이유 = 연산이 단순해서", "NPU는 비선형 함수를 LUT로 구현".

## p.26 Fully-Connected Layer
- 슬라이드: FC를 conv 파라미터의 특수한 경우(H=W=R=S=P=Q=1, stride 1, padding 0)로 표현.
- 교수님 설명 (W5 21:14-22:34): FC layer는 기본적으로 행렬 곱이고, 그래서 행렬 곱을 잘하는 GPU가 좋다고 한 줄 언급. 슬라이드의 파라미터 표현은 설명 안 함.

## p.27-28 FC layer in More Detail (Flattened)
- 슬라이드: flatten 후 batch N이면 행렬-벡터 연산이 행렬-행렬 곱(GEMM)이 됨. loop 형태: for k, n, c: O[n,k] += W[k,c] * I[c,n]; 마지막에 Activation.
- 강의 미다룸 (슬라이드 설명 없음). 단, GEMM과 batch를 모으면 행렬-행렬 곱이 된다는 개념은 p.16 항목(prefill=행렬-행렬, decode=행렬-벡터)에서 구두로 언급.

## p.29 Pooling Layer
- 슬라이드: 공간 크기를 줄여 파라미터와 연산을 줄이고 과적합을 제어. 파라미터: 종류(MAX, AVG), 커널 크기, stride.
- 교수님 설명 (W5 22:34-23:32): 데이터가 너무 커서 줄이는 것. 대표는 max pooling(각 영역에서 가장 큰 값을 선택, 대표성이 있어 보여서)과 average pooling(영역 평균). 보통 max를 많이 쓰지만 average가 더 효과적일 수도 있고 상황마다 다르다. 큰 값을 가져가는 것이 항상 옳은지는 사실 불확실.
- 강조: max vs avg가 "그때그때 다르다"는 점.

## p.30 Batch Normalization Layer
- 슬라이드: zero-mean, unit-variance activation으로 학습을 쉽게 함. 앞 레이어의 파라미터 변화가 깊어질수록 증폭되는 문제 완화. 평균 빼고 표준편차로 나눔. 입력 scale에 무관한 출력. 효과: learning rate 조정 쉬움, 초기화에 덜 민감 (Ioffe 2015).
- 교수님 설명 (W5 23:32-29:57):
  - 정규화의 필요성: 큰 weight 값이 계속 곱해지면 값이 너무 커지고, 작은 값이 계속 곱해지면 너무 작아져 구분이 안 된다. 일화(DL3 정리본의 saturation 설명과 동일): 개/고양이 판별기에서 모델 점수가 0-255 범위로 포화되어 개/고양이 모두 255가 되면 if-else 순서에 따라 무조건 한쪽으로 판정되는 버그가 생겼고, 연구실이 약 3개월 동안 원인을 찾았다(신경망은 설명이 어려워 디버깅이 힘듦). 해법: weight를 너무 작지 않게, 그러나 작게 유지하고 normalization을 잘 해야 한다.
  - 시스템 관점: batch norm은 병렬화가 어려운 레이어. 퀴즈로 질문했고 답은 dependency (평균을 내려면 모든 값을 다 봐야 한다). softmax도 평균/정규화 때문에 비슷한 문제인데, FlashAttention은 조금씩 평균을 내며 합산해도 정확도에 영향이 없음을 보여 메모리를 조금씩 쓰며 처리하게 해 준다(교수님이 수학적으로 '전체 평균을 구하지 않아도 된다'는 점이 핵심이었다고 설명). NPU에는 batch norm 전용 연산기가 따로 있는 경우도 있다. 레이어 특성을 이해하고 알맞은 하드웨어에 매핑해야 빠르게 돌릴 수 있다.
- 강조·시험 단서: "Batch norm이 GPU에서 병렬화 어려운 이유 = 평균(통계) 계산에 모든 값이 필요해서 dependency가 생김".

## p.31 Questions?
강의 미다룸 (마무리 쪽).

---

## 슬라이드 외에 같은 구간에서 설명된 내용 (DL2 맥락에서 함께 나옴)
- Memoization (W4-1교시 07:27-12:53): 연산이 느리고 메모리가 빠를 때, 입력 조합이 제한적(예: 256개)이면 입력->결과를 lookup table로 만들어 계산을 메모리 읽기로 바꾼다. 컴파일 시 미리 만들 수도, 실행 중 처음 계산한 결과를 채워 가는 방식도 가능. 최근 codebook/LUT 기반 연산 연구와 NPU의 비선형 함수 LUT와 연결.
- Rematerialization (W4-1교시 12:53-18:38): memoization의 반대. 메모리가 부족하면 일부 중간값(checkpoint)만 저장하고 필요할 때 다시 계산한다. 학습에서 forward 중간값을 backward 때까지 들고 있어야 하는 문제를 해결. 계산은 늘지만 메모리를 줄인다. (OPT 자료 p.15-16과 내용 연결)
- GPU 사양 (W4-1교시 02:23-07:27): 서버용(ML용) GPU는 코어 수는 게임용보다 적거나 같고 메모리가 훨씬 크다. 연산은 이미 충분히 빨라 메모리가 더 중요하기 때문. 서버용 CPU(Xeon)도 클럭은 낮아도 메모리/신뢰성 때문에 가격이 높다.

---

## 핵심 개념 (10개 이내)
1. ML 정의 (T, P, E): 경험 E로 과제 T의 성능 P가 개선됨. ML의 performance는 정확도, 시스템의 performance는 속도.
2. Cost(loss) function과 regularization: weight decay(L2: 제곱, L1: 절댓값)는 weight를 작게, dropout은 앙상블 효과.
3. GD -> SGD(샘플링으로 연산 감소) -> Momentum(관성으로 local optimum 탈출). Momentum의 대가는 메모리와 연산 증가, 의존성.
4. Skip(residual) connection: gradient 소실 완화, 그러나 중간값을 오래 보관하므로 메모리 부담.
5. Convolution 출력 크기 공식과 stride/padding. 모든 DL 연산 = deep nested loop 안의 MAC.
6. Convolution 구현 4가지: direct, im2col+GEMM, FFT, Winograd. 어떤 것이 최선인지는 상황(trade-off)에 따라 다르다.
7. im2col: GEMM으로 변환하여 GPU 효율 확보, 대신 메모리 증가와 전처리 오버헤드.
8. Winograd: 곱셈 감소, 덧셈 증가, 3x3 한정, 하드웨어 의존.
9. ReLU는 연산이 단순해서 쓰인다. 문제는 음수 구간 gradient 0. NPU는 비선형 함수를 LUT로 처리.
10. Batch norm은 평균 계산 때문에 dependency가 있어 병렬화가 어렵고, FlashAttention도 같은 맥락(softmax의 정규화)에서 해결책.

## 예상 문제 5개 (정답 포함)
1. Q. ML에서 말하는 performance와 시스템에서 말하는 performance는 어떻게 다른가?
   A. ML에서는 모델의 정확도(loss로 측정), 시스템(SW/HW)에서는 속도. 같은 단어지만 의미가 달라 혼동된다 (W3-2교시 23:11 강조).
2. Q. SGD에 momentum을 추가하면 얻는 것과 치르는 대가를 시스템 관점에서 설명하라.
   A. 얻는 것: 과거 gradient의 관성으로 local optimum 탈출/수렴 가속, 정확도 개선 가능. 대가: 과거 이력(v)을 저장해야 하므로 메모리 사용량 증가(약 2배라고 설명), 이를 읽어 합치는 연산 추가, 과거 연산에 의존해 병렬화 제약. 그래서 항상 좋은 것은 아니며 초기에는 빼는 선택도 가능.
3. Q. 입력 H x W, 필터 R x S, stride, padding이 주어질 때 출력 높이 P를 쓰고, padding의 장점과 단점을 말하라.
   A. P = (H - R + 2*pad)/stride + 1. 장점: 가장자리 정보를 충분히 반영하고 출력 크기를 유지해 정확도에 유리. 단점: 메모리를 더 쓴다(작은 이미지일수록 비율이 큼).
4. Q. convolution을 im2col+GEMM으로 바꾸는 이유와 단점은?
   A. GPU가 행렬 곱(GEMM)을 매우 잘 하므로 입력과 필터를 행렬로 펴서 한 번의 GEMM으로 계산. 단점: im2col 전처리가 메모리 읽기/쓰기 작업이고 겹치는 입력이 중복 복사되어 메모리 사용량이 늘며, 전처리 오버헤드와 계산 시간 사이의 trade-off가 있다.
5. Q. ReLU가 널리 쓰이는 이유와 batch normalization이 GPU에서 병렬화하기 어려운 이유를 각각 설명하라.
   A. ReLU: 정확도가 가장 좋아서가 아니라 연산이 비교 하나로 끝나는 가장 단순한 함수여서. Batch norm: 평균(과 분산)을 계산하려면 모든 값을 먼저 봐야 하므로 dependency가 생겨 병렬화가 어렵다.
