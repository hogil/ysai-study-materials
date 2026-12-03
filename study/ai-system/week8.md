# AI System 8주차 정리 (강의일 2026-10-19)

슬라이드: Week8 폴더 `5_dl_compilers_ai_system_opt_2026.pdf`(41쪽) + Week5 폴더 `4_pytorch_ai_system_opt_2026.pdf`(34쪽). 녹취 머리말에 "4_pytorch p.8-33 -> 5_dl_compilers p.2-20"로 명시. 이하 "PT" = 4_pytorch, "DLC" = 5_dl_compilers. 녹취는 2개 파트(1교시 38분, 2교시 38분)이며 시각은 각 파트 기준.

## 1. 【최우선】 녹취 ↔ 슬라이드 매칭표
### 1교시 (PyTorch 2.x)
| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:01-05:47 | 왜 PyTorch를 알아야 하는가: LLM 서비스도 PyTorch 연산자 기반, "이 시대의 OS". OSDI 같은 OS 학회에 PyTorch/서빙 시스템 논문이 많음. 향후 변화 가능성 언급 | PT p.1-2 (소개), 슬라이드 없음(잡담 비중 큼) |
| 05:47-09:50 | PyTorch 2.0 목적: eager의 장점 유지 + 컴파일로 속도. 장점은 backward compatibility(기존 코드 그대로), dynamic shape 지원 | PT p.9 (PyTorch 2.x Overview: 100% backward compatible, Dynamic Shapes, torch.compile) |
| 09:50-12:39 | 동적 모델(분기, 입력 따라 shape 변화)을 해결. torch.compile도 여전히 느려서 vLLM/SGLang 사용. 최적화=그래프 필요, TorchDynamo가 한 줄씩 실행하며 로깅해 그래프 생성(trace), 매 실행마다 경로/shape 일치를 체크하고 어긋나면 느린 eager로 복귀 | PT p.10 (TorchDynamo: bytecode, Guards, Fallback), p.31-33 (PyTorch Tracing, Dynamo integrated with CPython, Guard/Fallback) |
| 12:39-15:31 | 학습용 backward: Dynamo가 잡은 건 forward 한 번. automatic differentiation으로 backward 그래프를 만들고 합침. AOT Autograd = 실행 전에(ahead-of-time) joint graph(forward+backward)를 만들어 전체 학습 단계 최적화. AOT 컴파일 비유(안드로이드 ART, JIT vs AOT, 에뮬레이터) | PT p.12 (AOTAutograd: Joint Graph) |
| 15:31-17:53 | 비유 설명: 에뮬레이터(닌텐도/플레이스테이션)는 가상 머신이라 기반 하드웨어가 더 빨라야 함 (AOT 설명용 비유) | 슬라이드 없음 |
| 17:53-21:50 | 새 NPU 지원의 어려움: PyTorch 연산자 2000개 이상을 구현해야 PyTorch를 지원. 화웨이 Ascend는 다 넣음. PrimTorch = 2000여 연산자를 약 250개 primitive로 정리해 NPU 개발사는 250개만 구현. 단, 속도 면에서 전용 연산자가 더 최적일 수 있고 LLM 에이전트 시대에는 이 장점이 바뀔 수 있음 | PT p.13 (PrimTorch: 2000+ -> ~250), p.14 (Developer/Vendor Experience) |
| 20:51-24:29 | TorchInductor: 기본 backend 딥러닝 컴파일러. GPU는 OpenAI Triton 코드 생성(CUDA보다 간단), CPU는 C++/OpenMP. Triton 자체보다 "중간 언어는 계속 바뀐다"는 점이 중요. cuBLAS/CUTLASS 같은 NVIDIA 최적 라이브러리가 있으면 그걸 쓰는 것이 답이고, 없는 연산자는 Inductor로 생성(수작업 최적 대비 약 80% 성능) | PT p.11 (TorchInductor: Triton, C++/OpenMP, loop fusion, memory planning, autotuning), p.9 |
| 24:29-28:08 | 서빙 프레임워크(vLLM, SGLang, Dynamo 분산)도 기반은 PyTorch. Dynamo->lowering->Inductor 흐름, backend 교체 가능(NVFuser, TVM, XLA 등) | PT p.18 (PyTorch 2.0 Again: backend integration points), p.29 (Intro to Graph Mode) |
| 28:08-31:50 | Inductor의 최적화: fusion, 메모리, autotuning. AOT Autograd로 backward 포함 그래프. PrimTorch 카테고리화(예: 컨볼루션 커널 67개가 거의 같은 규칙이라 껍데기 공유). PyTorch 2.0 그림: user -> Dynamo -> FX graph -> AOT Autograd -> Inductor(Triton/C++) | PT p.9 (파이프라인 개요: TorchDynamo/AOTAutograd/PrimTorch/TorchInductor) |
| 31:50-37:18 | Python 문제(느림 vs 편함): C로 짠 라이브러리를 Python이 binding. Eager 모드(PyTorch, TF2, JAX) 유지하면서 그래프를 뽑아 빠르게. 호출 시 연산자 하나마다 dtype/shape/dimension을 Python으로 검사해 GPU 커널에 도달하기까지 오래 걸림(GPU는 노는데 CPU가 일을 안 줌). 새 연산자는 cuBLAS 등이 없으면 Inductor로 Triton 생성, 인기 있으면 NVIDIA가 최적화 | PT p.16 (Two-language problems: Python 성능, binding), p.17 (Eager vs Graph Mode), p.21 (Why is it so complex? torch.matmul) |

### 2교시 (Dispatcher, Graph mode, DL 컴파일러)
| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 2교시 00:00-03:12 | (잡담) 그림 스타일. Dispatcher: 연산자 호출 시 dispatch table에서 backend(CPU/CUDA/XLA 등)를 골라 해당 커널 함수로 보냄. 새 NPU 지원 = dispatch table에 함수 링크 추가. 화웨이 외에는 포기할 만큼 복잡 | PT p.20 (High-Level Architecture: dispatch/redispatch), p.22 (The Dispatcher Mechanism) |
| 03:12-05:59 | 공유 라이브러리와 ATen/C10: 내부 구조(low-level, metadata, memory management)가 매우 복잡해 웬만하면 건드리지 말라는 경고("여기 들어갔다 나오세요"). | PT p.23 (Shared Objects), p.24 (Core Libraries: ATen, C10), p.25-27 (Source Code/Directory Structure) |
| 05:59-08:05 | Graph mode 동작: cache에서 이전에 최적화한 그래프를 찾고, guard로 환경(하드웨어, 연산자, shape)이 같은지 검사. 하나라도 어긋나면 느리지만 항상 정확한 eager로 복귀. 그래서 torch.compile도 완전히 빠르진 않고 LLM 서빙은 전용 프레임워크 사용 | PT p.33 (Trace Generation Results: Guard, Captured FxGraph, Transformed bytecode, Fallback), p.32 |
| 08:23-12:39 | 딥러닝 프레임워크 3대: Theano, PyTorch, TensorFlow. Theano는 Bengio 그룹의 원조(Python DSL, graph, 자동미분, GPU), 대학원생이 졸업하며 유지 중단. 컴파일러는 XLA(JAX), TensorRT, TVM, Glow 4가지 소개 | DLC p.2-3 (Frameworks, Theano), p.9 (Theano Now), p.15 (DL Compilers: XLA, TensorRT, TVM, Glow) |
| 12:39-14:44 | 딥러닝 컴파일러의 공통 임무: Python 간섭 줄이기=kernel fusion, quantization. 컴파일러가 calibration 데이터로 분포를 구해 scale/bias를 저장하고 실제 입력에 적용. TensorRT는 FP 모델을 받아 fusion, 필요시 양자화까지 | DLC p.15 (컴파일러 4종 소개). TensorRT/Glow는 이름만 언급: p.25 (TensorRT)는 9주차에 설명, p.37-39 (Glow)는 어느 녹취에서도 설명 안 됨 |
| 14:44-20:44 | DL 실행 모델의 문제 3가지: (1) interpreted execution(Python은 컴파일 안 해 연산마다 해석+타입 체크해 느림) (2) 연산자 간 multiple scans of data: GPU에서 돈 결과를 CPU DRAM으로 보내고 다시 가져오는 불필요한 데이터 이동, GPU 코어는 늘지만 PCIe/NVLink 대역폭은 늘기 어려움, KV cache 등 데이터도 큼 (3) 새 연산자/하드웨어에 대해 최적 구현이 어려움. 해결 = 연산자 합치기(kernel fusion)로 중간 전송 제거 | DLC p.16 (Deep Learning Execution Model: interpreted execution slow, multiple scans -> large memory transfer, difficult to build new ops/target new HW) |
| 20:54-26:13 | 실행 최적화 두 갈래: 각 노드(연산자)를 빠르게 + 노드 사이 오버헤드 제거. 최적화 대상 = nested for loop의 MAC(c += a*b). 연산 수는 고정이지만 순서에 따라 속도가 다름: loop reordering, loop split, tiling, memory layout 변경(Tensor Core용 shape), reshape의 비용(메모리 복사), 작고 빠른 memory hierarchy 활용. 사람이 직접 못하므로 auto-tuning 필요 | DLC p.17 (HW Considerations: heterogeneous HW, memory hierarchy, parallel primitives/Tensor Core), p.18 (Operation Implementation Challenges: loop order and tiling, memory layout). TVM p.33/p.35는 9주차 |
| 26:13-29:22 | Loop split/tiling 예시(16번 = 4x4로 분할, x -> x_out, x_in). 컴파일러가 C처럼 쓴 루프를 변형해 CPU/GPU에 맞게 만듦. Intermediate Representation(IR)=컴파일러 내부의 "어셈블리"로 연산자, 의존성, 입출력 표현. 프레임워크가 만든 그래프를 IR로 바꿔 하드웨어별 코드 생성 | DLC p.19-21 (Compiler's Perspective, Computation Graph as IR, IR Approaches: graph based XLA/TensorRT, tensor loop algebra Halide/TC, both TVM). loop split 그림은 p.18-19 이미지 추정 (TVM p.33 예제는 9주차) |
| 29:22-34:21 | 계산 그래프 예: Conv2D -> ReLU -> Conv2D (노드=연산자, 엣지=의존성). Conv는 data+weight, ReLU는 weight 없음. 엣지는 출력을 CPU로 보냈다 다시 가져오는 오버헤드를 의미. Conv+ReLU를 하나의 fused 노드로 합치면 엣지가 노드 내부로 들어가 GPU 안에서 끝나고 Python launch도 1번. 이것이 kernel fusion이며 TensorRT, XLA, torch.compile 모두 수행. 규칙(패턴)으로 fusion 가능한 패턴을 찾아 적용(예: matmul 뒤 activation) | DLC p.20 (Computation Graph as IR), p.21 (DAG optimization: operator fusion, no-op elimination). XLA p.22, TensorRT p.25는 9주차에 설명 |
| 34:21-끝 | 그래프 fusion 구현 절차: (1) fusion 가능한 패턴 정의/탐색 (2) 두 노드를 포함하는 새 fused 노드 생성 (3) 입출력 엣지 재연결 (4) 원래 노드/엣지 제거 (5) 새 fused 노드를 실행할 커널을 반드시 만들어야 함(느리면 의미 없음), 새 연산자 생성은 쉽지 않음 | DLC p.21-22 (graph-based IR의 operator fusion), 구체 절차 슬라이드는 없음(녹취 고유로 추정) |

## 2. 시험 단서
- "시험/꼭 나온다" 직접 발언은 확인되지 않음.
- 중요 강조:
  - 1교시 00:44-01:46 "PyTorch를 이해하는 게 일단 좋다", 04:09 "PyTorch를 이해하는 것이 중요".
  - 1교시 09:50-12:39 trace/Dynamo가 그래프를 만들고 guard로 확인 후 fallback하는 구조를 반복 설명(핵심 대목).
  - 1교시 15:31 "AOT 컴파일은 완벽히 알 필요는 없다" (낮은 우선순위).
  - 1교시 18:42-20:14 PrimTorch 2000 -> 250 설명을 반복 강조(vendor 관점).
  - 2교시 03:12 "이 그림이 되게 중요한 그림"(PyTorch 2.0 그래프 모드 파이프라인 그림), 05:59 이후 Dynamo/guard/cache 흐름.
  - 2교시 12:39 DL 컴파일러 공통 임무 = kernel fusion + quantization.
  - 2교시 14:44-20:44 실행 모델 문제 3가지를 슬라이드 p.16에서 질문하며 설명(교수님이 "Interpreted"의 어휘를 퀴즈처럼 물음).
  - 2교시 34:21-37:42 fusion 절차와 새 커널 필요성 "이해하면 훨씬 좋다"(2교시 끝 "여러분들이 조금 이해하면 훨씬 좋을 것").
  - 2교시 26:13 "하나하나 다 할 필요는 없다"(loop/tiling 세부는 낮은 우선순위).
- 과제/발표 언급 없음.

## 3. 핵심 개념·정의·수식 요약
- Define-and-Run(TF1, Caffe, Theano) vs Define-by-Run(PyTorch, TF2, JAX): 디버깅 쉬움 vs 정적 전역 최적화 (PT p.3).
- torch.compile 구성(PT p.9): TorchDynamo(Python frame evaluation hook으로 그래프 캡처, bytecode 분석, guard, fallback), AOTAutograd(joint forward+backward 그래프를 사전 생성), PrimTorch(약 2000+ -> 약 250 primitive), TorchInductor(GPU는 Triton, CPU는 C++/OpenMP; loop fusion, memory planning, autotuning).
- Dispatcher: dispatch key(CPU/CUDA 등)로 연산자별 커널 테이블에서 선택. 새 하드웨어는 테이블에 등록. ATen(텐서 연산 C++ 라이브러리), C10(핵심 메타데이터/메모리/디스패치).
- Guard: 이전 trace 가정(타입, shape, 환경)이 유지되는지 확인, 위반 시 eager fallback. jit.trace의 문제: 연산 결과가 if 조건을 바꾸면 잘못된 결과 가능(PT p.31).
- 딥러닝 컴파일러: 계산 그래프 IR(XLA HLO, TensorRT) vs Tensor loop algebra(Halide, Tensor Comprehensions) vs 둘 다(TVM) (DLC p.21).
- XLA: HLO IR, kernel fusion, data layout optimization, JIT/AOT, LLVM backend (DLC p.22-24).
- Halide: algorithm과 schedule 분리 (DLC p.26). TVM: Halide 계열, tensor expression, split/reorder/bind 스케줄, AutoTVM(학습 기반 cost model auto-tuner), 그래프/텐서/컴파일러 3단계 최적화 (DLC p.32-36). Glow: high-level graph + low-level IR(buffer reuse) + accelerator backend, profile-guided quantization (DLC p.37-39).
- Theano 컴파일 단계: Canonicalization -> Stabilization -> Specialization -> GPU Transfer -> Code generation (DLC p.4-8). 예: log(1+exp(x))의 x>709 안정화.
- Kernel fusion 효과: 중간 결과의 메모리 왕복/launch 오버헤드 제거.
- Loop optimization: reordering, splitting, tiling, memory layout 변경(Tensor Core 형태), reshape 비용.

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 / 녹취에만 있는 내용
슬라이드에만(부차적):
- DLC p.4-8 Theano 컴파일 5단계 세부, p.9 Theano 쇠퇴 이유, p.10-14 PyTorch/TensorFlow 개요와 참고문헌, p.26-28 Halide 세부(algorithm/schedule), p.29-36 TVM 상세와 AutoTVM, p.37-39 Glow 상세, p.40 참고문헌. 녹취는 DLC p.20 부근(Computation graph/IR/fusion)까지만 상세. (슬라이드 41쪽 중 후반부 TVM/Halide/Glow는 이 날 거의 안 다룸. 다음 주 이후로 추정)
- PT p.5 Tensors, p.7 torch.nn, p.15-27의 소스 디렉터리 구조 세부, p.30 Tracing의 이점(shape 파악, op fusion, constant propagation, CSE).
녹취에만:
- OSDI와 PyTorch 연구 동향, 에뮬레이터/안드로이드 AOT 비유, 화웨이 Ascend의 전 연산자 구현, PrimTorch 이점이 LLM 시대에 바뀔 가능성, vLLM/SGLang/Dynamo 서빙 생태계, PCIe/NVLink 대역폭 한계와 고속 통신 인터페이스 업체 이야기, Theano 개발자 일화, KV cache 크기 문제, fusion 5단계 절차(패턴 탐색-새 노드-엣지 재연결-제거-커널 필요).

## 5. 예상 문제
1. torch.compile을 구성하는 네 기술을 쓰고 각 역할을 설명하라. 정답: TorchDynamo(CPython frame evaluation으로 bytecode 분석해 FX 그래프 캡처, guard와 eager fallback), AOTAutograd(backward를 사전에 trace해 forward+backward joint graph 생성), PrimTorch(2000+ 연산자를 ~250 primitive로 정리해 vendor 부담 감소), TorchInductor(GPU는 Triton 커널, CPU는 C++/OpenMP 생성; fusion, memory planning, autotuning).
2. TorchDynamo의 guard는 무엇이며 왜 torch.compile이 완전히 빠르지 않은가? 정답: 캐시된 그래프가 유효한지(하드웨어, 연산자, 입출력 shape 등 가정) 매 실행마다 검사하는 조건. 하나라도 어긋나면 느리지만 정확한 eager로 fallback하며, trace가 과거 실행 경로만 기록한 불완전한 그래프라서 중간 검사가 필수이기 때문이다. 그래서 LLM 서빙은 vLLM/SGLang 같은 전용 프레임워크를 쓴다.
3. PrimTorch가 NPU/가속기 개발사에게 주는 이점은? 정답: PyTorch 연산자가 2000개 이상이라 각각 커널을 구현해야 했으나, 약 250개 primitive만 구현하면 나머지는 이 primitive로 분해(decompose)되어 TorchInductor가 처리한다.
4. 기존 딥러닝 프레임워크 실행 모델의 문제 세 가지와 딥러닝 컴파일러의 대응은? 정답: (1) interpreted execution으로 Python 오버헤드가 큼 -> 컴파일/그래프화, (2) 연산자마다 입출력을 메모리/CPU와 왕복(multiple scans, 큰 메모리 전송) -> kernel fusion, (3) 새 연산자/하드웨어마다 최적 구현이 어려움 -> loop reordering/tiling/layout 변환과 auto-tuning으로 자동화.
5. Conv2D -> ReLU 그래프에서 kernel fusion을 수행하는 절차와 주의점은? 정답: fusion 가능한 패턴을 정의/탐색 -> 두 노드를 포함하는 fused 노드 생성 -> 입출력 엣지를 새 노드에 연결 -> 기존 노드/엣지 제거. 주의점: 그래프만 바꾸면 안 되고 그 fused 연산을 실행하는 효율적인 GPU 커널을 실제로 만들어야 하며 느리면 의미가 없다. 효과는 중간 결과의 메모리 왕복과 launch 오버헤드 제거.
