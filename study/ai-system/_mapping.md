# AI System 녹취 <-> 강의자료 내용 기준 전수 매칭표

기준: 주차 번호가 아니라 **그 구간에서 실제로 설명하는 내용**이 어느 PDF 몇 쪽인가. 확신도: 높음 / 추정.
녹취 시각은 각 파일의 `교시 MM:SS`(5, 7주차는 교시 구분 없음). 자동전사 오인식은 문맥으로 교정.

PDF 약칭
- intro = `0_intro` (13p) / DL1 = `1_deep_learning_overview_1` (38p) / CACM = `cacm12` (10p)
- DL2 = `2_deep_learning_overview_2` (31p) / DL3 = `3_deep_learning_overview_3` (41p)
- PT = `4_pytorch` (34p) / DLC = `5_dl_compilers` (41p) / OPT = `6_optimization` (53p)
- TRI = `7_1_Triton Introduction` (36p) / NPU = `7_npu_llm` (55p)

## 0. PDF 위치와 실제 사용 주차 (요약)

| PDF | 폴더 | 실제로 설명된 주차 |
|---|---|---|
| intro | Week2 | 2주차 |
| DL1 | Week2 | 2주차(3교시), 3주차(1-2교시 일부) |
| CACM | Week2 | 2주차 읽기자료 안내만 |
| DL2 | Week3 | 3주차 p.5-9, 4주차 p.11-24, 5주차 p.23-25/29-30 (복습) |
| DL3 | Week4 | 5주차 p.3-33, 7주차 p.27-40 (4주차 녹취는 거의 안 씀) |
| PT | Week5 | 7주차 말미 p.2-9, 8주차 1-2교시 p.9-33 (5주차 폴더지만 5주차 녹취에선 안 씀) |
| DLC | Week8 | 8주차 p.2-21, 9주차 p.15-36 |
| OPT | Week9 | 9주차 p.2-16, 10주차 p.15-45, 11주차 p.47-51 |
| NPU | Week10 | 11주차 p.2-33 (10주차 녹취는 안 씀) |
| TRI | Week10 | 어느 녹취에서도 슬라이드로 설명 안 됨 (2주차에 개념만 구두 소개) |

## 1. Week2 녹취 (2026-09-07)

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:01-07:17 | 교수 소개, 연구분야, 메일 규칙 | intro p.2 | 높음 |
| 1교시 07:17-09:20 | 수강생 배경, 과목 방향(같은 모델을 더 빨리) | intro p.3-5 | 높음 |
| 1교시 09:20-15:31 | 프레임워크 질의(PyTorch 통일, vLLM/SGLang) | intro p.5, p.9 | 추정 |
| 1교시 15:31-22:31 | 수업 구성, HW 2개, 논문 발표, 출석/오피스 | intro p.4, p.8-12 | 높음 |
| 1교시 22:31-30:57 | 시스템 관점 목표, 선수지식/교재, 일정, 발표 7분 | intro p.5-9, p.12 | 높음 |
| 1교시 30:06-31:34 | 데이터 타입 변화(microscaling), 양자화 예고 | intro p.9 (3주차 항목) | 높음 |
| 1교시 31:34-35:29, 2교시 00:00-01:04 | Triton 소개(cuBLAS/CUTLASS vs 직접 커널, fusion 자동생성) | intro p.9 (일정의 Triton 항목). 내용상 TRI p.3-5, p.27-30과 연관되나 슬라이드를 보여주지 않음 | 추정 |
| 2교시 01:04-03:21 | 시험(A4 한 장), 발표 5분 엄수 | intro p.10, p.12 | 높음 |
| 3교시 00:55-05:38 | DL 활용 분야, 구인/구직, 논문 폭증 | DL1 p.3-5 | 높음 |
| 3교시 05:38-09:30 | GPU 수급난, 사용 기간 | DL1 p.6, p.28-29 | 추정 |
| 3교시 09:30-11:27 | Intel AMX | DL1 p.35-37 | 높음 |
| 3교시 11:27-14:39 | TPU, NPU, Hexagon | DL1 p.31-34 | 높음 |
| 3교시 14:39-20:42 | AI 파도, 데이터+연산력, 프레임워크(Theano) | DL1 p.7-12 (+p.27) | 높음 |
| 3교시 20:42-24:17 | AI+System synergy, NVIDIA 발표 읽기, FP4 | DL1 p.13, p.30 | 높음 |
| 3교시 24:17-26:56 | AutoML, pre-trained | DL1 p.13 | 추정 |
| 3교시 26:56-29:00 | 학습 vs 추론 | DL1 p.23-26 | 높음 |
| 3교시 29:00-31:52 | Domingos 읽기자료(과적합, 데이터, 피처) | CACM (전체, 읽기 안내만) + DL1 p.14-15, p.20-22 | 높음 |

## 2. Week3 녹취 (2026-09-14)

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:23-06:31 | ML = 일반화 | DL1 p.16 | 높음 |
| 1교시 06:31-09:20 | PT = Pre-trained, test-time training | DL1 p.13 | 추정 |
| 1교시 09:20-11:18 | supervised/unsupervised/RL | DL1 p.17-18 | 높음 |
| 1교시 11:18-13:09 | 수업 차별점(양자화/데이터타입) | 없음 | 높음 |
| 1교시 13:09-16:16 | CNN/RNN/Graph -> Transformer | DL1 p.19 | 높음 |
| 1교시 16:16-19:06 | Bias-Variance, 과적합 | DL1 p.20-21 | 높음 |
| 1교시 19:06-21:19 | 데이터셋 크기, 라이브 데이터 | DL1 p.22-26 | 높음 |
| 1교시 21:19-30:32 | AI 칩 지형, 아이폰 AP, Tesla FSD | DL1 p.28, p.31 | 높음 |
| 1교시 30:32-40:25 | V100/Tensor Core, DGX, NVLink/NVSwitch | DL1 p.29 | 높음 |
| 2교시 00:00-07:54 | FP32/BF16/FP8/MX, MXFP4, HBM 병목, TMA | DL1 p.30 (포맷 상세는 DL3 p.21-24와 내용 연관) | 높음 |
| 2교시 07:54-13:36 | 새 HW 명령어 지연, DeepSeek 사례 | DL1 p.30(추정) / DeepSeek은 슬라이드 없음 | 추정 |
| 2교시 13:36-21:09 | TPU, Ironwood, AMX, CPU 수요 | DL1 p.32-34, p.36 | 높음 |
| 2교시 22:00-23:58 | ML 정의(T,P,E), DNN | DL2 p.5, p.8-9 | 높음 |
| 2교시 23:58-24:53 | cost function, optimizer | DL2 p.6-7 | 높음 |
| 2교시 25:33-29:45 | dropout, weight decay | DL2 p.6, p.13 | 높음 |
| 2교시 29:45-36:47 | GD, SGD, Momentum, Adam | DL2 p.7 | 높음 |

## 3. Week4 녹취 (2026-09-21). 이번 주 폴더 PDF(DL3 p.2-41)는 거의 안 쓰임

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:00-02:23 | SGD/Momentum 복습 | DL2 p.7 | 높음 |
| 1교시 02:23-07:27 | 연산 vs 메모리, 서버/게임 GPU | 슬라이드 없음 (DL1 p.28-29 연관) | 추정 |
| 1교시 07:27-12:53 | Memoization / lookup table | 슬라이드 없음 | 높음 |
| 1교시 12:53-18:38 | Rematerialization(checkpointing) | **OPT p.15-16** 가 내용상 정답. DL3 p.12(중간값 보관 문제)는 배경 | 높음(OPT p.15-16) |
| 1교시 18:38-22:17 | Inception 등 복잡 구조 | DL2 p.11-14 | 높음 |
| 1교시 21:26-25:21 | Residual connection의 메모리 비용 | DL2 p.15 | 높음 |
| 2교시 00:00-04:04 | GEMM, prefill/decode, conv 중요도 | 슬라이드 없음 (DL2 p.16-17 연관; prefill/decode는 NPU p.44-48 내용 연관) | 추정 |
| 2교시 04:04-08:11 | conv 동작, stride/padding, 3D | DL2 p.17-20 | 높음 |
| 2교시 08:11-12:05 | 중첩 루프, MAC | DL2 p.21 | 높음 |
| 2교시 12:05-13:08 | Tensor Core | DL1 p.30 (DL3 p.35와도 연관) | 추정 |
| 2교시 13:08-22:31 | Tensor parallelism, 분할 auto-tuning | 슬라이드 없음 (DL2 p.21 루프 변수와만 연관) | 추정 |
| 2교시 22:31-25:24 | 라이브러리 원칙, direct conv | DL2 p.23 | 높음 |
| 2교시 25:24-33:33 | im2col+GEMM | DL2 p.23 | 높음 |
| 2교시 33:33-35:52 | FFT conv | DL2 p.24 | 높음 |
| 2교시 35:52-끝 | Winograd | DL2 p.24 | 높음 |

## 4. Week5 녹취 (2026-09-28). PT(Week5 폴더)는 안 쓰임. 사용 PDF는 DL2 복습 + DL3

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 00:00-02:53 | im2col/FFT/Winograd 복습 | DL2 p.23-24 | 높음 |
| 02:53-10:18 | 일반화 -> 특수화 시대, NVIDIA 라이브러리 | 슬라이드 없음 | 높음 |
| 10:18-12:21 | memoization/rematerialization 복습 | OPT p.15-16 내용 연관 (슬라이드 비제시) | 추정 |
| 12:21-14:17 | prefill vs decode | 슬라이드 없음 (NPU p.44-48 내용 연관) | 추정 |
| 14:17-21:14 | 비선형 활성함수, ReLU, NPU LUT | **DL2 p.25** (Non-linear Activation) | 높음 |
| 22:34-23:32 | Pooling (max/avg) | **DL2 p.29** | 높음 |
| 23:32-26:36 | 가중치 포화(saturation) 버그 | DL3 p.31 (+p.25) | 추정 |
| 26:36-29:57 | Batch norm 병렬화 어려움, softmax/FlashAttention | **DL2 p.30** (Batch Norm) | 높음 |
| 29:57-34:27 | 그래프, autodiff 개념, SGD 갱신식 | DL3 p.3 (+DL2 p.7) | 높음 |
| 34:27-41:31 | Backpropagation, chain rule, 예제 계산 | DL3 p.4-11 | 높음 |
| 41:31-43:56 | 그래프 기반 autodiff | DL3 p.12-19 | 높음 |
| 43:56-46:17 | DL 컴파일러(TensorRT, XLA): fusion + quantization | DLC p.15, p.25 (내용 연관, 슬라이드 비제시) | 추정 |
| 46:17-52:45 | 양자화 정의, FP/INT | DL3 p.21-22, p.24 | 높음 |
| 52:45-54:43 | 캘리브레이션/히스토그램 | DL3 p.31-32 | 높음 |
| 54:43-1:00:44 | FP32/bf16 구조 | DL3 p.21-22, p.24 | 높음 |
| 1:00:44-1:06:02 | fixed-point, scale/zero point | DL3 p.23, p.28 | 높음 |
| 1:06:52-1:13:43 | 정수 MAC, 누적기 비트 | DL3 p.25, p.29-30 | 높음 |
| 1:13:43-끝 | PTQ, QAT 소개 | DL3 p.26-27, p.33 | 높음 |

## 5. Week7 녹취 (2026-10-12, 후반부만)

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 00:00-08:08 | Quantized MAC 유도 | DL3 p.28-30 | 높음 |
| 08:08-10:12 | Jacob et al. CVPR'18, LLM 양자화 | DL3 p.28 | 높음 |
| 10:12-14:48 | scale factor/threshold, TensorRT calibration | DL3 p.31-32 | 높음 |
| 14:48-17:38 | QAT, fake quant | DL3 p.27, p.33 | 높음 |
| 17:38-18:49 | GPU Tensor Core | DL3 p.35 | 높음 |
| 18:49-24:05 | Mixed-precision | DL3 p.36-37 | 높음 |
| 24:05-31:46 | HAWQ-V3, dyadic, ILP | DL3 p.38-40 | 높음 |
| 32:50-36:06 | 양자화 논문 일화, PyTorch 소개 | 일화는 없음 / PT p.2-4, p.9 | 추정 |
| 36:06-38:10 | 잡담 | 없음 | 높음 |
| 38:10-43:28 | Define-and-Run vs Define-by-Run | PT p.3, p.6 | 높음 |
| 43:28-45:09 | vLLM/SGLang | 슬라이드 없음 | 높음 |
| 45:09-46:53 | 3단계 추상화, autograd, trace | PT p.4, p.6-7, p.30-31 | 추정(p.30-31) |
| 46:53-끝 | PyTorch 2.0 예고 | PT p.8-9 | 추정 |

## 6. Week8 녹취 (2026-10-19). 사용 PDF = PT p.9-33, DLC p.2-21 (헤더: DLC p.2-20)

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:01-05:47 | 왜 PyTorch, "시대의 OS" | PT p.1-2 / 잡담 | 추정 |
| 1교시 05:47-09:50 | PyTorch 2.0 목적, backward compat, dynamic shape | PT p.9 | 높음 |
| 1교시 09:50-12:39 | TorchDynamo, guard, fallback | PT p.10, p.31-33 | 높음 |
| 1교시 12:39-17:53 | AOTAutograd, AOT 비유 | PT p.12 | 높음 |
| 1교시 17:53-21:50 | PrimTorch, 2000+ -> ~250 | PT p.13-14 | 높음 |
| 1교시 20:51-24:29 | TorchInductor (Triton/C++) | PT p.11 | 높음 |
| 1교시 24:29-31:50 | 서빙 프레임워크, backend, 파이프라인 | PT p.9, p.18, p.29 | 추정 |
| 1교시 31:50-37:18 | Python 문제, eager vs graph, matmul 복잡도 | PT p.16-17, p.21 | 높음 |
| 2교시 00:00-03:12 | Dispatcher | PT p.20, p.22 | 높음 |
| 2교시 03:12-05:59 | 공유 라이브러리, ATen/C10 | PT p.23-27 | 높음 |
| 2교시 05:59-08:05 | Graph mode: cache, guard, fallback | PT p.32-33 | 높음 |
| 2교시 08:23-12:39 | Theano, 프레임워크 3대, 컴파일러 4종 소개 | DLC p.2-3, p.9, p.15 | 높음 |
| 2교시 12:39-14:44 | 컴파일러 공통 임무: fusion + quantization (TensorRT/Glow는 이름만 언급) | DLC p.15 (TensorRT p.25는 9주차에 본격 설명) | 높음 |
| 2교시 14:44-20:44 | DL 실행 모델의 3가지 문제 | DLC p.16 | 높음 |
| 2교시 20:54-26:13 | 노드 최적화 + 노드 간 오버헤드, nested loop, loop reorder/tiling, layout | DLC p.17-18 | 높음 |
| 2교시 26:13-29:22 | loop split 예(16 = 4x4), IR | DLC p.18-19 (이미지 슬라이드 추정). TVM 예제 p.33은 9주차 | 추정 |
| 2교시 29:22-34:21 | Conv-ReLU 그래프, kernel fusion | DLC p.20-21 (XLA p.22, TensorRT p.25는 9주차) | 추정 |
| 2교시 34:21-끝 | fusion 구현 5단계 | DLC p.21 (절차 슬라이드는 없음) | 추정 |

## 7. Week9 녹취 (2026-10-26). 폴더에 PDF 없음. 사용 PDF = DLC p.15-36, OPT p.2-16

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:07-03:01 | 지난 시간 operator fusion 복습, 패턴 탐색/fused kernel | DLC p.21 | 추정 |
| 1교시 03:01-09:01 | 그래프 split = tensor/pipeline/data parallel, DeepSpeed | 어느 PDF에도 없음 (DLC p.20-21 간접) | 추정 |
| 1교시 09:01-10:35 | 컴파일러 툴체인, IR, XLA/JAX/TensorRT/Halide/TVM/TC | DLC p.15, p.19-21 | 높음 |
| 1교시 10:35-14:39 | XLA, HLO, redundant memory access 감소 | DLC p.22 | 높음 |
| 1교시 14:39-22:12 | layout 최적화, kernel launch overhead, fusion 효과 | DLC p.16-18 (+p.21) | 추정 |
| 1교시 22:12-24:21 | FlashAttention/torch.compile, 정밀도 희생 | DLC p.21-22 | 추정 |
| 1교시 24:21-27:00 | XLA JIT/AOT | DLC p.23 | 높음 |
| 1교시 27:00-31:33 | 다중 플랫폼(LLVM/OpenCL/CUDA), 잡담 | DLC p.24 | 높음 |
| 1교시 32:17-38:41 | TensorRT vertical/horizontal fusion, inception, calibration | DLC p.25 | 높음 |
| 2교시 00:00-00:50 | TensorRT 마무리 | DLC p.25 | 높음 |
| 2교시 00:50-05:18 | Halide (슬라이드는 스킵하며 구두 설명) | DLC p.26-28 | 높음 |
| 2교시 05:18-08:13 | TVM 소개, Inductor와 비교 | DLC p.29 | 높음 |
| 2교시 08:13-11:40 | TVM scheduling(split/reorder) | DLC p.30-33 | 높음 |
| 2교시 11:40-14:35 | TVM stack, graph rewriting | DLC p.34 | 높음 |
| 2교시 14:35-18:57 | low-level opt, AutoTVM, 정리 (전사 파손 구간 많음) | DLC p.35-36 | 추정 |
| 2교시 21:02-26:17 | 메모리 중요성, 메모리 문제 | OPT p.2-3 | 추정 |
| 2교시 26:17-29:17 | 메모리 계획 = register allocation | OPT p.3, p.10 | 추정 |
| 2교시 29:17-33:41 | executor, liveness, memory pooling, inplace | OPT p.4-9, p.11-12 | 높음 |
| 2교시 33:41-36:35 | static vs dynamic allocation, memory sharing | OPT p.7-10, p.12-13 | 높음 |
| 2교시 36:35-36:55 | memory planning/concurrency 스킵 | OPT p.13-14 | 추정 |
| 2교시 36:55-끝 | Rematerialization | OPT p.15-16 | 높음 |

## 8. Week10 녹취 (2026-11-02). 사용 PDF = OPT p.15-45 (NPU 아님)

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:00-04:12 | 시험/논문 발표 공지 | 없음 | 높음 |
| 1교시 04:12-12:05 | 복습: memoization vs rematerialization, 그래프/coloring | OPT p.15-16 | 높음 |
| 1교시 12:05-18:26 | before/after 그래프, checkpoint | OPT p.16 | 높음 |
| 1교시 18:26-21:16 | 메모리 중요성 잡담 | OPT p.17 주변 | 추정 |
| 1교시 21:16-26:07 | Network pruning 개념, dense라 속도 이득 없음 | OPT p.18-20 | 높음 |
| 1교시 26:07-37:26 | zero skipping, sparse 포맷, 장단점 | OPT p.19-21 (슬라이드 직접 없음, 구두 확장) | 추정 |
| 2교시 00:00-02:41 | 시험 형태 잡담 | 없음 | 높음 |
| 2교시 02:41-04:25 | 반복 prune+retrain | OPT p.20 | 추정 |
| 2교시 04:25-07:03 | Deep Compression | OPT p.22-25 | 높음 |
| 2교시 07:03-09:04 | Energy-aware pruning | OPT p.21, p.26 | 높음 |
| 2교시 09:04-11:58 | Structured sparsity (32 lane/벡터 단위) | OPT p.27 (+p.28-33 개념만) | 높음/추정 |
| 2교시 11:58-18:27 | DeftNN | OPT p.34-36 | 높음 |
| 2교시 18:27-19:59 | 커널 극한 최적화 잡담 | 없음 | 추정 |
| 2교시 19:59-24:04 | Edge 전환 | OPT p.37 | 높음 |
| 2교시 24:04-32:25 | Neurosurgeon | OPT p.38-39 | 높음 |
| 2교시 32:25-33:50 | Fog computing, Adaptive Parallel Execution | OPT p.40-42 | 추정 |
| 2교시 33:50-38:31 | SIEVE | OPT p.43-45 | 높음 |
| 2교시 38:31-끝 | CPU 추론 최적화 예고만 | OPT p.46-51 (미강의) | 높음 |

## 9. Week11 녹취 (2026-11-09). 사용 PDF = OPT p.47-51, NPU p.2-33

| 구간 | 내용 | PDF p. | 확신도 |
|---|---|---|---|
| 1교시 00:00-13:55 | 시험/논문 발표 공지 | 없음 | 높음 |
| 1교시 13:55-19:19 | NeoCPU 동기 | OPT p.47 | 높음 |
| 1교시 19:19-20:07 | single thread + TLP | OPT p.48 | 추정 |
| 1교시 20:07-23:55 | local vs global optimum, layout 변환 | OPT p.49-50 | 높음 |
| 1교시 23:55-26:43 | 탐색공간 폭증, FlashAttention 이름 | OPT p.50 (NPU p.49-50은 이름만) | 추정 |
| 1교시 26:43-29:15 | NPU 소개 | NPU p.2, p.11 | 추정 |
| 1교시 29:15-35:26 | weight/output stationary 개념 | NPU p.3, p.7-9 | 높음 |
| 1교시 35:26-39:14 | Weight stationary | NPU p.10 | 높음 |
| 2교시 00:00-05:30 | 레지스터/DRAM 비용, locality | NPU p.4-6 | 높음 |
| 2교시 05:30-07:40 | weight 고정+broadcast, 버퍼 | NPU p.10, p.19 | 추정 |
| 2교시 07:40-16:08 | loop nest 예제, OS/WS loop order, mapping | NPU p.7-8, p.10, p.21-23 | 높음 |
| 2교시 16:08-18:24 | OS vs WS 정리 | NPU p.9-10 | 높음 |
| 2교시 18:24-22:00 | 명령어/datapath/memory 3축 | NPU p.11-14 | 높음 |
| 2교시 22:00-35:43 | Adder tree vs systolic, Spatial-K/N | NPU p.16-18 | 높음 |
| 2교시 35:43-39:21 | TPU 구조, 버퍼가 더 중요 | NPU p.19-20, p.29 | 높음 |
| 2교시 38:15-39:21 | TPU v2/v3, NVDLA 간단 언급 (Tesla는 본문에서 언급 없음) | NPU p.31-33 | 추정 |
| 2교시 39:21-끝 | 시험 범위 종료, 논문 리스트 | 없음 | 높음 |

## 10. 어느 녹취에서도 안 다뤄진 슬라이드 (강의에서 빠진 부분)

- **intro**: p.1(표지), p.13(One More Thing, 성적 문의 금지) 구두 언급 없음.
- **DL1**: 거의 전부 사용. p.27(Tools & Libraries)은 Theano 언급 정도(추정). p.1-2, p.38 제외.
- **CACM**: 본문 내용(10쪽)은 설명 없음. 읽기자료 안내만.
- **DL2**: p.2-4(DL 개요/Classic ML vs DL), p.10(CNN 표지), p.22(Depth-wise conv), p.26-28(FC layer, FC의 GEMM/루프 형태), p.31. 키워드 검색(Depth-wise, LeNet, Eyeriss 등) 녹취 본문에 없음.
- **DL3**: p.2, p.20(구획 표지), p.34(FPGA Brainwave ms-fp8/9), p.41. 나머지 p.3-19, 21-40은 5, 7주차에서 사용.
- **PT**: p.5(PyTorch Tensors), p.15/p.19/p.28(구획 표지), p.34. p.30(Tracing)은 trace 설명에 쓰였을 가능성(추정).
- **DLC**: p.4-8(Theano 컴파일 단계: canonicalization/stabilization/specialization/GPU/codegen), p.10-14(PyTorch/TF/Keras/참고), p.37-39(Glow, 이름만 언급), p.40-41. p.19-21은 8주차 일부.
- **OPT**: p.13-14(Memory planning algorithm, Concurrency, 스킵 언급), p.17(Conclusion), p.28-33(Scalpel 세부, SIMD 폭 개념만 구두), p.46(표지), p.52-53.
- **TRI**: 36쪽 전부(Triton 소개 덱). 어느 녹취에서도 슬라이드로 설명 안 됨(일정상 마지막 단원, 시험 범위 밖).
- **NPU**: p.1, p.15(Operation fusion), p.24-28(Performance tuning, FlexFlow, TVM, NAS), p.30(TPU v1 성능), p.34-36(NVDLA SW/성능), p.37-43(Tesla FSD 전부), p.44-55(Decode-only LLM, Prefill/Decode, FlashAttention, vLLM, 최신 최적화). 11주차 헤더의 "p.1~43" 추정은 Tesla 부분(p.37-43)에 대해 틀림.
