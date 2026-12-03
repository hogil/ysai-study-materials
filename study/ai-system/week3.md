# AI System 3주차 정리 (강의일 2026-09-14)

자료: 슬라이드 `Week3/2_deep_learning_overview_2_ai_system_opt_2026.pdf`(31p) + 녹취. 녹취 시각은 `교시 MM:SS`(1교시 41분, 2교시 38분). CLOVA 오인식이 심해 문맥 교정함.
핵심 주의: 녹취의 약 2/3는 **2주차 슬라이드(Deep Learning Overview 1)** 내용(Domingos 논문 리뷰, AI 칩, 데이터 타입/TMA/TPU)을 다시 다룸. 이번 주 PDF(DL2)는 2교시 후반(Cost function, Optimizer)에서만 대응되고, Convolution 이후(p.8-30)는 녹취에서 전혀 다루지 않음. 슬라이드 DL1 쪽 페이지는 "DL1 p.N"으로 표기(2주차 PDF 1_deep_learning_overview_1).

## 1. 【최우선】 녹취 ↔ 슬라이드 매칭표

| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:23-06:31 | ML = 일반화. 객체인식/음성인식/기계번역이 예전엔 안 됐으나 이제 신뢰 수준이 됨. 번역 신뢰가 사회를 바꿈 | DL1 p.16 (Machine Learning ≈ Generalization), 2주차 PDF |
| 1교시 06:31-09:20 | GPT의 PT = Pre-trained. 이미 거의 모든 데이터로 학습됨 → 이제 새 지식/개인 데이터/추론 중 학습(test-time training). 중국 모델 distillation 논란 | DL1 p.13 (추정), 슬라이드 직접 대응 없음 |
| 1교시 09:20-11:18 | Supervised vs unsupervised vs 강화학습(로봇), 학습은 파라미터 튜닝 | DL1 p.17-18 (ML Taxonomy, Supervised ML) |
| 1교시 11:18-13:09 | 이 수업은 ML 일반론을 깊게 안 다룸, 차별화는 GPU 양자화/데이터 타입 | - |
| 1교시 13:09-16:16 | CNN/RNN/Graph → 사실상 Transformer 일색. 그러나 Transformer는 무겁고 비쌈 → 경량 대체 모델 연구, 컨텍스트 길이 문제 | DL1 p.19 (Different Inputs, Different Architectures) |
| 1교시 16:16-19:06 | Bias-Variance, Overfitting/Underfitting, train/test 분할 8:2인데 데이터가 유사하면 사실상 과적합(데이터 누수), 조기종료/dropout/노이즈 | DL1 p.20-21 |
| 1교시 19:06-21:19 | 데이터셋 크기: 고정 예산이면 데이터가 더 중요, 라이브 데이터로 추론하며 계속 업데이트 | DL1 p.22 (Dataset Size), p.23-26 (Lifecycle) |
| 1교시 21:19-30:32 | AI 칩 지형: 칩 사진으로 회사 전략을 읽을 수 있음(면적=트랜지스터 수=성능). 아이폰 AP(CPU big/little, GPU, NPU), Tesla FSD(NPU 큼, 비전 중심, 카메라만) | DL1 p.28-31 (Hardware, Tesla FSD) |
| 1교시 30:32-34:01 | NVIDIA GPU에 Tensor Core 추가, DGX 서버(GPU 여러 개 묶음) 가격(4개 1억 vs DGX 4억 대) | DL1 p.29 (V100, Tensor TFLOPs, DGX-2) |
| 1교시 34:01-40:25 | DGX를 사는 이유 = GPU 간 고속 상호연결. PCIe 대비 NVLink가 약 2~4배 빠름, 비공개(NVIDIA 전용), NVSwitch. 고속 인터페이스 회사 Broadcom | DL1 p.29 (12x NVSwitch) |
| 2교시 00:00-02:44 | FP32 vs BF16: BF16은 FP32와 유사한 범위를 16비트로. 트레이드오프. FP8, MX(microscaling) 포맷. 하드웨어가 먼저 나오고 SW 지원은 늦음 | DL1 p.30 (FP64...FP8, MX), 3주차 DL2에는 없음(4주차 p.21-24 대응, 추정) |
| 2교시 02:44-05:06 | MXFP4(NVIDIA 전용 데이터타입 NVFP4/MXFP4 계열)로 큰 모델을 GPU 1개에 적재, GPT-OSS가 FFN을 MXFP4로 | DL1 p.30 (추정) |
| 2교시 05:06-07:54 | 병목은 연산이 아니라 메모리(HBM 대역폭). 업그레이드 순서 비유(HDD>DRAM>CPU). TMA(Tensor Memory Accelerator): HBM에서 빠르게 가져오는 전용 HW | DL1 p.30 (TMA) |
| 2교시 07:54-11:15 | 새 HW 기능(새 명령어)은 라이브러리/컴파일러 지원까지 지연 → 어셈블리/에이전트로 직접 활용 | DL1 p.30 (추정) |
| 2교시 11:15-13:36 | DeepSeek 사례: 제재로 낮은 대역폭 GPU, 어셈블리 수준(PTX/CUDA 바이너리) 최적화로 메모리 접근 개선 | 슬라이드 없음 (1주차 녹취와 연결) |
| 2교시 13:36-19:15 | TPU: 정수 연산기 대량, 에너지 효율 좋으나 프로그래밍 어려움, 구글 엔지니어가 SW로 극복(Pixel 카메라 비유). NPU 서버는 돌릴 수 있는 모델이 제한적 | DL1 p.32-34 (Google TPU) |
| 2교시 19:15-21:09 | TPU Ironwood(2025)와 Meta의 TPU 검토, Intel AMX, 에이전트 때문에 CPU 수요 증가 | DL1 p.33-34, p.36 |
| 2교시 22:00-23:58 | 【3주차 본 슬라이드】 ML 정의(Mitchell: T, P, E), 히든 레이어, Performance(ML=정확도 vs 시스템=속도) | DL2 p.5 (Machine Learning 101), p.8-9 (DNN) |
| 2교시 23:58-24:53 | Cost/loss function 최소화, Optimizer 종류(Adam 등) | DL2 p.6-7 |
| 2교시 25:33-29:45 | 정규화: dropout(엣지 50% 제거하고 앙상블 효과), weight decay(비용에 가중치 크기 항 추가, L1=절대값, L2=제곱) | DL2 p.6 (Regularization, weight decay L2/L1), DL2 p.13 (AlexNet dropout, 추정) |
| 2교시 29:45-36:47 | GD → SGD(샘플링으로 연산 감소, 확률적) → local optimum 문제 → Momentum(관성), Adam = GD+SGD+momentum. 시스템 관점: momentum은 과거 저장용 메모리와 추가 연산 필요 | DL2 p.7 (Optimization, GD, SGD) |

## 2. 시험 단서
- 이번 녹취에는 "시험", "꼭 나온다" 같은 직접적 시험 언급이 없음(본문 전체 확인 범위 내, CLOVA 오인식으로 놓쳤을 가능성은 있음).
- 2교시 00:00-05:06: 데이터 타입(BF16, FP8, MX, MXFP4)을 길게 설명하며 "이게 진짜 중요하다. 이걸 해야 큰 모델을 압축할 수 있다". 강조 발언이므로 출제 가능성 높음으로 판단.
- 1교시 34:01-35:07: DGX/NVLink를 "요즘 진짜 중요한 일"이라 언급(GPU 간 인터커넥트가 구매 이유).
- 2교시 34:54-36:47: 모멘텀의 메모리 비용을 "오늘 얘기하고 싶었던 것"이라고 결론으로 강조.
- 1주차 시험 안내(2주차 녹취)는 A4 1장 10문제 정도, 뭐라도 쓸 것.

## 3. 핵심 개념·정의·수식
- ML (Tom Mitchell): 경험 E로부터 과제 T에 대해 성능 P가 향상되면 학습한 것. 녹취: ML에서 performance는 정확도, 시스템에서는 속도라 혼동 주의.
- Cost(Loss) function: 예측과 정답의 차이를 정량화. Regularization: weight decay(L2/L1). L2는 제곱, L1은 절대값(부호 상쇄 방지).
- Gradient descent: 목적함수를 gradient의 반대 방향으로 파라미터 갱신. SGD: 샘플링(미니배치)로 연산량 감소. Momentum: 관성으로 local optimum/평탄 구간 탈출, 과거 기울기를 저장해야 하므로 메모리와 연산 증가(슬라이드 확인 필요).
- DNN: 다층(deep) + 선형 모델 + 비선형 변환. CNN 계보: LeNet(conv, max-pooling, softmax) → AlexNet(ReLU, Dropout, ImageNet) → GoogLeNet(multi-pathway, 적은 파라미터) → ResNet(입력에 변환 결과를 더함, vanishing 완화). (슬라이드 p.11-15, 녹취엔 없음)
- 핵심 연산 정의(슬라이드): Conv 출력 크기 P=(H-R)/stride+1, Q=(W-S)/stride+1 (padding 있으면 보정), 3D conv(N,K,C,R,S,P,Q 7중 루프), depth-wise conv, im2col GEMM, FFT, Winograd, ReLU max{0,x}, FC=GEMM, Pooling(MAX/AVG), BatchNorm(zero-mean, unit-variance).
- 데이터 타입: BF16(16비트, FP32와 유사한 지수 범위), FP8, MX(microscaling), MXFP4. 하드웨어가 먼저, SW 지원은 후행.
- NVLink: PCIe보다 약 2~4배 빠른 NVIDIA 전용 GPU 간 링크, NVSwitch. DGX는 GPU+고속 인터커넥트 세트.
- TMA: HBM→SM 데이터 이동 전용 하드웨어(LLM 가중치 로딩 병목 완화).

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
슬라이드만: DNN 구조, CNN 계보(LeNet/AlexNet/GoogLeNet/ResNet), DNN Core Operations 전체(2D/3D/Depth-wise convolution, 루프 코드, im2col GEMM, FFT, Winograd, ReLU, FC, Pooling, BatchNorm; p.16-30). 가장 시험 출제 가능성이 높은 계산 파트이나 녹취에는 없음(4주차 PDF가 아니라 이 PDF가 담당, 교수가 이번 시간엔 시간 부족으로 넘어간 것으로 보이나 다음 주 녹취에서 다뤘는지는 week4 참고).
녹취만: GPT=Pre-trained 해설, distillation 논란, 칩 사진 해석(면적=성능), 아이폰 AP, Tesla FSD(카메라 only), DGX 가격 비교, NVLink 비공개, Broadcom, DeepSeek 어셈블리 일화, Pixel 카메라 비유, Meta TPU, 에이전트로 인한 CPU 수요, momentum 메모리 논의, AutoML/Test-time training.

## 5. 예상 문제
1. BF16이 FP16 대비 갖는 특징과 트레이드오프. 답: 16비트로 FP32와 유사한 동적 범위(지수 비트 유지)를 제공하나 가수 정밀도는 낮음. 머신러닝에는 효과적이나 일반 연산에는 항상 좋지 않음.
2. DGX가 GPU 여러 개를 따로 사서 서버를 꾸미는 것보다 비싸도 쓰이는 이유. 답: GPU 간 NVLink/NVSwitch 고속 인터커넥트(PCIe의 2~4배). 모델이 GPU 1개에 안 들어가 여러 GPU 연결 속도가 중요.
3. Momentum을 쓸 때의 시스템 측면 비용. 답: 과거 기울기 이력을 메모리에 저장해야 하고(메모리 사용 증가) 추가 연산으로 스텝이 느려짐. 수렴/local optimum 탈출 이점과 trade-off.
4. L1, L2 regularization과 weight decay를 설명하라. 답: 비용함수에 가중치 크기 항을 추가(L2=제곱합, L1=절대값합)하여 가중치를 작게 유지, 과적합 완화. 제곱/절대값은 부호 상쇄 방지.
5. 입력 H×W, 필터 R×S, stride s, padding 없음일 때 출력 크기는? (슬라이드 p.18) 답: P=(H-R)/s+1, Q=(W-S)/s+1.
