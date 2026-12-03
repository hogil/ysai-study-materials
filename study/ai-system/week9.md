# AI System Week 9 시험 대비 노트 (강의일 2026-10-26)

- 출처: `Week9/week9_lecture_transcript.md` (CLOVA 자동 전사, 오인식 많음 -> 문맥으로 보정). 녹취 헤더는 슬라이드 '미업로드'라 적혀 있으나, 전 주차 PDF를 내용(주제/키워드)으로 대조해 매칭했다.
- **이 녹취가 실제로 다룬 PDF 목록**(약칭):
  - DLC = `Week8/5_dl_compilers_ai_system_opt_2026.pdf` (p.15~39: XLA, TensorRT, Halide, TVM, Glow) -- 1교시 대부분 + 2교시 앞부분
  - OPT = `Week9/6_optimization__ai_system_opt_2026.pdf` (p.2~17: Memory Optimization, rematerialization) -- 2교시 후반. p.18 이후(Pruning/Edge/CPU)는 이 녹취 범위 밖(Week 10~11)
  - PT = `Week5/4_pytorch_ai_system_opt_2026.pdf` (p.9~12: torch.compile, Inductor, AOTAutograd) -- 보조 언급
  - Week3 `2_deep_learning_overview_2_ai_system_opt_2026.pdf` p.31~32 (TensorRT 8-bit, calibration) -- quantization 언급 부분
  - 같은 주차 번호의 PDF(OPT)만으로는 1교시를 설명할 수 없다. Triton PDF(Week10)와 NPU PDF(Week10)는 이 녹취와 무관(Triton은 Inductor 설명 중 이름만 등장).
  - 전용 슬라이드를 모든 PDF에서 찾지 못한 주제: tensor/data/pipeline parallel, CUDA vs OpenCL/HIP 비교.
- 표기: 녹취 시각은 `1교시 MM:SS` / `2교시 MM:SS`(2교시는 19:41 이후 재시작). 오인식 보정 예: 퓨전/커넥피전=fusion, 리멘트라이제이션/리액터리얼라이제이션=rematerialization, 메모리 플링=memory pooling, 라이브레이지=liveness, 엑셀a=XLA, 텐서 rp/텐스 it=TensorRT, 코너=kernel, 포스 플로우=TensorFlow, 슬라이드/클라이드=Halide, 타이톤=Triton, 오픈 CL/FCL=OpenCL, 힙=HIP, 로크롬=ROCm.
- 2교시 약 11:40~25:35 구간은 전사 품질이 매우 나빠 내용을 확정하기 어렵다(해당 행에 '불명확' 표기).

## 1. [최우선] 녹취 <-> 슬라이드 매칭표

| 녹취 시각 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:07~03:01 | 지난 시간 이어서: operator fusion 실제 구현. 그래프에서 패턴 탐색 -> 합칠 노드들을 하나의 fused kernel로 교체(새 노드 생성, 연결 재배선, 기존 노드 삭제). fused kernel은 미리 만들어 두거나 생성 가능 | DLC p.16 (Execution Model: 연산자 하나씩 실행, 다중 memory scan), p.21~22 (Operator fusion, XLA kernel fusion); PT p.11 (Inductor: loop fusion). 패턴 매칭/노드 재배선 절차 자체는 슬라이드 없음(구두) |
| 1교시 03:01~08:00 | 쪼개기(fission): 큰 연산자를 두 GPU에 나눔 = tensor parallel. 연산자를 복사해 weight를 반씩 나눠 배치, 입력은 동일 데이터 분배, 끝에서 gather(concat/add). 30ms가 이상적으로 15ms, 실제는 통신 때문에 정확히 1/2는 안 됨. data/pipeline/tensor parallel 비교 | 전용 슬라이드 없음(모든 주차 PDF 검색 결과 tensor/pipeline parallel 슬라이드 없음). 가장 가까운 것: NPU p.23 (Spatial choice: Data/Model Parallelism), p.25 (FlexFlow) -- 추정 |
| 1교시 07:51~09:01 | DeepSpeed 등 수백 GPU 학습: pipeline + data + tensor 병렬로 일을 1/N로 쪼갬. 본질은 그래프를 조작해 원하는 형태로 바꾸는 것. 시스템 논문은 그래프 처리가 많음 | 전용 슬라이드 없음 (DLC p.20 'Computation Graph as IR'와 맥락 유사, 추정) |
| 1교시 09:01~10:35 | 딥러닝 컴파일러/프레임워크 계보: NVIDIA TensorRT, TF XLA, Google JAX, Halide, TVM, Meta 쪽. 공통 = 그래프(IR) 만들어 최적화 | DLC p.15 (Deep Learning Compilers: XLA, TensorRT, TVM, Glow), p.21 (IR approaches: Computation graph vs Tensor loop algebra vs 둘 다=TVM), p.20 (Computation Graph as IR) |
| 1교시 10:35~14:39 | XLA: 모델을 HLO(High Level Operation) IR로 변환 -> 최적화된 실행 바이너리 생성(컴파일러, GCC와 동일 개념). 목적: 중복 memory access 제거 | DLC p.22 (TensorFlow XLA Compiler: HLO, kernel fusion, data layout, dispatch overhead), p.16 (실행 모델 문제점) |
| 1교시 14:39~19:23 | XLA 최적화 항목: (1) redundant memory access 감소(fusion) (2) data layout 최적화(앞 노드 출력을 뒤 노드가 원하는 shape/layout으로 써서 변환 제거, Tensor Core 선호 형태) (3) kernel launch overhead 최소화 = kernel 수를 줄임(fusion) (4) 개별 연산 자체 최적화(같은 연산도 kernel 작성에 따라 속도가 크게 달라지고, 입력 shape/시퀀스 길이마다 달라 profiling 필요) | DLC p.22 (XLA 최적화 4항목: kernel fusion, data layout, minimize op dispatch overhead, loop unrolling/vectorization); p.17~18 (HW considerations, loop order/tiling/memory layout) 추정 |
| 1교시 19:23~23:19 | 그림으로 요약: GPU idle(launch/CPU 대기)와 memory transfer를 줄임 -> kernel fusion 효과 + 개별 op 최적화 효과 + 둘을 합친 추가 최적화. FlashAttention도 attention block을 최대한 붙이고 온갖 기법을 더한 하나의 큰 kernel. torch.compile은 일부 그래프만 대상 | DLC p.22 (kernel fusion 효과); FlashAttention은 NPU p.49~50 (FlashAttention v1~v3)에 슬라이드 있으나 이 녹취에서는 이름 수준 언급(추정); torch.compile은 PT p.9~11 |
| 1교시 23:19~25:00 | 마감을 못 맞추면 정확도를 희생: quantization(FP -> INT). fusion 자체는 정확도 동일(같은 연산을 빠르게), quantization부터 정확도 손실 가능. PyTorch IR을 XLA에 붙여 사용 가능 | Week3 `2_deep_learning_overview_2...pdf` p.31~32 (8-bit Inference with TensorRT, Calibration) -- quantization 부분 추정; fusion 부분은 DLC p.22 |
| 1교시 25:00~27:00 | AOT(Ahead-of-Time) vs JIT 컴파일: PyTorch 2.0의 AOTAutograd(backward 그래프를 미리 생성). AOT는 XLA 고유 장점이 아니고 Android 속도/전력 개선을 위해 Google이 개발한 것에서 유래 | DLC p.23 (XLA JIT 지원, 모바일 AOT 컴파일), PT p.12 (Technology 3: AOTAutograd, joint graph), PT p.9~10 (Dynamo) |
| 1교시 27:00~31:33 | XLA의 다양한 HW 지원(CPU/NVIDIA GPU/OpenCL). CUDA와 OpenCL은 거의 쌍둥이(문법만 다름), CUDA는 NVIDIA 전용 / OpenCL은 개방 규약(AMD, Qualcomm, NPU 등). NVIDIA GPU에서는 CUDA가 훨씬 빠름. AMD는 CUDA 코드를 HIP로 변환(ROCm) | DLC p.24 (XLA 다중 플랫폼: LLVM for CPUs, OpenCL, NVPTX for CUDA). CUDA vs OpenCL 차이, HIP/ROCm 설명은 슬라이드 없음(구두); HIP는 Week5 PyTorch PDF의 device 목록에 이름만 등장(추정) |
| 1교시 31:33~36:24 | TensorRT 사례: 작은 kernel들을 vertical fusion(순차 연결)과 horizontal fusion(동시 실행 가능한 같은 연산 병렬 합치기)으로 합쳐 kernel launch 9회를 1회로. XLA는 컴파일 오래 걸림(수 시간~수일), TensorRT는 runtime이라 간단한 fusion만. GPU는 작은 kernel로는 활용도가 낮아 큰 kernel로 모음 | DLC p.25 (Nvidia TensorRT: weight quantization, kernel fusion vertical/horizontal). 9회->1회 그림은 슬라이드 이미지로 추정(텍스트 추출 불가) |
| 1교시 36:24~38:41 | 합쳐지지 않는 예: 입력이 max pooling 앞뒤로 shape가 달라(1/4로 축소) 같은 연산이어도 kernel이 달라져 fusion 불가. 무리한 fusion은 overhead가 이득보다 큼. TensorRT는 calibration dataset으로 quantization 수행 | DLC p.25 (TensorRT) ; calibration은 Week3 PDF p.32 (Calibration@TensorRT). shape 불일치로 fusion 불가라는 설명은 구두 |
| 2교시 00:00~01:00 | TensorRT-LLM: NVIDIA 자율주행 등 에너지 효율 중요 환경에서 runtime이 kernel fusion + quantization 수행 | DLC p.25 (TensorRT: quantization + fusion); TensorRT-LLM은 슬라이드 없음 |
| 2교시 01:00~05:18 | Halide: 이미지 처리(ISP) 언어, Google Pixel의 노이즈/줌 소프트웨어 처리 사례. 이미지도 텐서이므로 딥러닝 컴파일러가 연산자를 Halide 형태로 바꾸면 이후 최적화를 활용 | DLC p.21 (Halide DSL, Tensor Loop Algebra), p.26 (Halide: Language & Compiler for Image Processing, algorithm/schedule 분리), p.27~28 (Halide Compiler/DSL). Google Pixel 사례는 구두 |
| 2교시 05:18~11:40 | TVM(Washington 연구, 오픈소스): 모델 -> Halide 스타일 IR/schedule. 간단한 vector add에 schedule(split: for loop 쪼개기, reorder: loop 순서 교환) 적용. 연산 수는 같고 순서만 바꿔 memory 활용/속도가 달라짐. search space가 방대 -> 최적 조합 탐색. PyTorch 2.0 Inductor가 Triton 코드를 생성하는 것과 같은 구조 | DLC p.29 (TVM 시스템 개요), p.32 (Halide 차용, algorithm/schedule 분리), p.33 (TVM Scheduling Optimization: split/reorder/bind 예제 = 녹취의 vector add 예), p.36 (AutoTVM); PT p.11 (Inductor -> Triton 코드 생성) |
| 2교시 11:40~25:35 | (불명확) TVM이 TPU/모바일/NPU 지원, TF 모델 import, auto-tuning(profiling), high-level/low-level optimizer 설명 추정. 중간에 게임용 vs 서버용 GPU, memory bandwidth가 속도에 중요하다는 이야기가 섞임 | DLC p.34 (TVM Stack: NVIDIA GPU/CPU/Mobile/NPU 백엔드, graph/tensor/compiler level optimization), p.36 (learning-based auto-tuner), p.37~39 (Glow: high-level/low-level optimizer) 추정 (전사 불량으로 불확실) |
| 2교시 25:35~28:17 | 여기서부터 메모리 최적화 소개: 그래프를 만들면 불필요한 연산(곱하기 1 등) 제거와 메모리 사용 절감 가능. 이 주제는 컴파일러의 register allocation/instruction scheduling과 같은 전통 문제 | OPT p.2~3 (Memory Optimization 구간 시작, Solving Memory Problem using Automatic Differentiation) |
| 2교시 28:17~29:17 | Edge 환경에서는 메모리에 안 들어가면 출구 전략이 없음(서버는 GPU 메모리 부족 시 host DRAM/SSD로 offload 가능, edge는 불가, DRAM도 다른 프로세스와 공유) | OPT p.3 (RAM 한계가 모델 크기를 제한) 추정 |
| 2교시 29:17~31:55 | 그래프 실행기와 메모리: 연산 그래프에서 중간 결과마다 저장 공간(3개)을 할당하면 선형 증가. liveness 분석: 사용이 끝난 값은 버리고 그 공간에 새 결과를 덮어쓰면 2개로 충분. 최소 메모리 pool 만들어 재사용 = memory pooling | OPT p.4~6 (exp(a*b+3) graph executor, memory size is linear to # of OPs), p.7~9 (Dynamic Memory Allocation: allocate/recycle, memory pool) |
| 2교시 31:55~33:41 | LLM 추론 메모리 구성: weight(항상 상주) + activation + KV cache. activation 공간은 생각보다 부족. 양자화로 weight 크기 감소. weight는 GPU에 두고 activation이 흘러가는 pipeline stage 구성 | 전용 슬라이드 없음 (Week3 quantization 슬라이드와 맥락 연결, 추정) |
| 2교시 33:41~35:27 | static vs dynamic: dynamic은 runtime에 CPU가 판단 -> overhead. 같은 모델을 반복 실행하므로 가능하면 static. static memory allocation = 컴파일 타임에 그래프를 보고 어떤 값이 어떤 공간을 쓸지 미리 결정(pool 불필요) | OPT p.10 (Static Memory Allocation: plan ahead at compile time, register allocation과 유사), p.11~12 (Inplace, Normal Memory Sharing) |
| 2교시 35:27~36:35 | peak memory: weight+activation 총합이 아니라 실행 중 한 시점의 최대 사용량. 이것이 시스템 메모리보다 작아야 모델이 들어감. TF Lite 등이 중시 | OPT p.13 (Memory Planning Algorithm, 그림 슬라이드) 추정 |
| 2교시 36:35~40:22 | "오늘 제일 중요한 것": rematerialization(trade computation for memory). forward 중 일부 checkpoint만 저장, backward에서 필요한 중간값은 가장 가까운 checkpoint에서 다시 forward 계산해 복원. 계산 중복으로 느려지나 GPU 간 통신(분산)보다 이득. 메모리는 모델 크기에 비례해 항상 부족 | OPT p.15 (Trade Computation with Memory (Important!)), p.16 (Memory optimized gradient graph generation: mirror), p.17 (Conclusion: sublinear memory) |
| 2교시 40:22~ | 강의 종료(8시 21분). 뒤 내용(pruning 등) 미진행 | OPT p.18~ 이후는 Week 10 내용 |
| - | 동시성(concurrency) 고려 | OPT p.14: 슬라이드는 제목만, 녹취에서 직접 다루지 않음 |

## 2. 시험 단서

- Week 9 녹취 안에서 시험 형식/범위를 직접 언급한 구간은 없다. 시험 관련 발언은 Week 10 녹취(2주 뒤인 11월 16일 시험, 간단히 "설명하라" 형식 한 문제 정도 언급)와 Week 11 녹취(`week11.md`)에 있다.
- 2교시 36:35: "마지막으로 꼭 얘기드리고 싶었던 게 오늘 제일 중요한 건데" -> rematerialization(메모리를 계산으로 교환). 슬라이드 OPT p.15에도 "(Important!)" 표기.
- 1교시 16:26: kernel launch overhead를 최소화하는 최고의 방법은 kernel 수를 줄이는 것(fusion)이라고 명시.
- 2교시 33:41~35:27: 최적화에서는 "가능하면 static, dynamic은 runtime overhead"라는 원칙을 강조.
- 2교시 35:27: peak memory 개념("전체 합이 아니라 한 시점의 최대")을 강조.
- 1교시 36:24~: fusion이 불가능한 경우(입력 shape가 달라진 경우)를 질문 형식으로 던져 설명 -> 이해 확인 질문 형태로 출제될 수 있음(추정).
- 1교시 23:19: fusion 자체는 정확도 불변, 정확도 손실은 quantization부터 시작한다는 구분.

## 3. 핵심 개념/정의/수식

- **Operator (kernel) fusion**: 인접 연산자를 하나의 kernel로 합침. 효과: (1) kernel launch 횟수 감소 (2) 중간 결과를 DRAM에 쓰고 다시 읽는 memory access 감소. 구현: IR 그래프에서 패턴 탐색 -> fused kernel 노드 생성 -> 기존 노드 재배선/삭제. 정확도 불변.
- **Vertical vs Horizontal fusion (TensorRT)**: vertical = 순차 의존 연산 연결(conv-bn-relu), horizontal = 의존성 없이 동시에 실행 가능한 같은 형태 연산을 한 kernel로. 입력 shape가 다르면 합칠 수 없음(max pooling 앞뒤 예).
- **Tensor parallel**: 하나의 큰 연산자를 여러 GPU에 분할(weight 분할, 입력 동일 분배, 끝에서 gather). 이상적 속도 1/N이나 통신 비용으로 그에 못 미침. 비교: data parallel(배치 분할), pipeline parallel(레이어 단위 배치, 순차 흐름).
- **딥러닝 컴파일러 공통 구조**: model -> graph IR(HLO 등) -> 그래프 최적화(fusion, layout) + 개별 연산 kernel 최적화 -> 실행 바이너리. 주요 목적: GPU idle 시간, memory access, launch overhead 감소. XLA(컴파일 오래 걸림, 깊은 최적화) vs TensorRT(runtime, 간단한 fusion + quantization 중심).
- **Data layout optimization**: 앞 연산자의 출력을 뒤 연산자(예: Tensor Core)가 원하는 layout/shape로 직접 써서 변환 연산 제거. 그래프 전체를 봐야 가능.
- **CUDA vs OpenCL**: 거의 동일한 형태, CUDA는 NVIDIA 전용·성능 우위, OpenCL은 개방 규약. AMD는 HIP/ROCm 변환기 사용.
- **AOT vs JIT**: AOT = 실행 전에 미리 컴파일(Android ART에서 유래, PyTorch 2.0 AOTAutograd는 backward 그래프를 미리 생성).
- **TVM schedule**: 같은 연산 결과를 유지하면서 split(loop 분할), reorder(loop 순서 교환) 등으로 memory 접근 패턴을 바꿔 속도를 개선. 가능한 schedule 조합이 방대 -> 탐색/auto-tuning 필요(DLC p.33 schedule 예, p.36 AutoTVM).
- **Graph executor 메모리**(OPT p.4~6): exp(a*b+3) 예. 모든 중간 값에 임시 메모리를 주면 메모리 크기는 연산자 수에 선형.
- **Dynamic memory allocation**(OPT p.7~9): 필요할 때 할당, 안 쓰는 메모리는 pool에서 재활용. runtime 판단 overhead.
- **Static memory allocation**(OPT p.10): 컴파일 타임에 재사용을 미리 계획(register allocation 알고리즘과 유사). 대표 패턴 2개: **Inplace**(결과를 입력 자리에 저장, 소비자가 둘 이상이면 불가, OPT p.11), **Normal sharing**(더 이상 쓰이지 않는 메모리 재사용, OPT p.12).
- **Liveness**: 값이 마지막으로 사용되는 시점. 이후 그 공간 재사용 가능. 3개 공간 -> 2개로 축소(강의 예).
- **Peak memory**: 실행 중 동시에 살아 있는 값들의 최대 메모리. 모델이 장치에 들어가는지 판단하는 기준.
- **Rematerialization (checkpointing)**: forward 때 일부 checkpoint만 저장, backward에서 필요한 값은 가장 가까운 checkpoint부터 forward를 다시 계산해 복원. 메모리 <-> 계산 trade-off. 슬라이드: sublinear memory 달성 가능(성능 일부 손실). mirror factor로 drop/keep 결정(OPT p.16).
- **Memoization(전통)과의 대비**: 전통 최적화는 계산 결과를 메모리에 저장해 재계산 회피. rematerialization은 정반대로 메모리를 아끼려 재계산(요즘은 연산보다 메모리가 병목).
- **LLM 메모리 구성**: weight + activation + KV cache. weight는 GPU에 상주(offload는 느림).

## 4. 슬라이드/녹취 비대칭 내용

**슬라이드에만(Week 9 녹취에서 거의 언급 없음)**
- OPT p.13 Memory Planning (Algorithm), p.14 Concurrency Consideration: 제목/그림 위주, 녹취에서 직접 설명하지 않음.
- OPT p.11 "what operation cannot be done inplace?" 질문과 답(소비자가 둘 이상): 녹취에서 inplace는 이름 정도만 언급 가능성(전사 불명확).
- OPT p.3 ResNet-1k/ResNet-200, LSTM 예, Titan X 12G 수치: 미언급.
- OPT p.18~52 (Pruning, Deep Compression, Scalpel, DeftNN, Neurosurgeon, SIEVE, NeoCPU): Week 10~11 녹취에서 다룸.

**녹취에만(어느 PDF에도 슬라이드 없음)**
- tensor/data/pipeline parallel(분할 + gather 설명), fused kernel 노드 교체 절차, CUDA vs OpenCL/HIP 비교, XLA vs TensorRT 컴파일 시간 비교, Android AOT 유래, Google Pixel 사례, TVM split/reorder를 두 번째 for로 풀어 설명한 부분.
- 슬라이드에는 있으나 녹취가 거의 안 다룬 DLC 항목: Theano/TensorFlow/PyTorch 역사(p.2~14), Glow(p.37~39), TVM low-level optimization(p.35), Halide 한계(p.28), IR 접근 분류(p.21)는 이름 수준만.
- LLM 시대 메모리(weight+activation+KV cache), static > dynamic 원칙, peak memory 설명, edge는 offload 출구가 없다는 설명: 구두 보충.
- 기타 일화(Google Pixel, 게임/서버 GPU 차이, 사설)는 시험과 무관해 보임.

## 5. 예상 문제 (정답 포함)

**Q1.** Operator fusion이 성능을 높이는 이유 두 가지와, fusion 자체는 정확도에 영향이 없는 이유를 설명하시오.
**A.** (1) 합친 연산은 kernel을 한 번만 launch하므로 CPU->GPU launch overhead가 줄고 GPU idle이 감소한다. (2) 중간 결과를 DRAM에 쓰고 다시 읽는 redundant memory access가 없어진다. fusion은 같은 연산을 같은 순서로 수행하는 최적화라 수치가 달라지지 않는다(정확도 손실은 quantization 등에서 발생).

**Q2.** TensorRT의 vertical fusion과 horizontal fusion을 구분하고, 두 연산자가 같은 연산임에도 fusion이 안 되는 경우를 예로 드시오.
**A.** Vertical은 순차 의존 연산(예: conv-bn-relu)을 하나로, horizontal은 의존성이 없어 동시에 돌 수 있는 같은 형태의 연산들을 하나의 큰 kernel로 합친다. 입력 tensor shape가 달라지면(예: max pooling 뒤라 1/4 크기) 같은 연산이어도 필요한 kernel이 달라 합칠 수 없다.

**Q3.** Static memory allocation과 dynamic memory allocation의 차이를 설명하고, 왜 가능하면 static을 선호하는지 쓰시오. Inplace가 불가능한 경우도 쓰시오.
**A.** Dynamic은 runtime에 필요할 때 할당하고 안 쓰는 메모리를 pool로 재활용(runtime 판단 overhead 발생). Static은 컴파일 타임에 그래프를 분석해 재사용(liveness 기반 공유)을 미리 계획하여 runtime 판단이 없고 메모리를 가장 효율적으로 쓴다. 같은 모델을 반복 실행하므로 static이 유리하다. Inplace는 결과를 입력 자리에 쓰는 것이라, 그 입력을 소비하는 연산자가 둘 이상이면 불가(OPT p.11).

**Q4.** Rematerialization(gradient checkpointing)의 원리와 trade-off를 설명하시오. 왜 분산(여러 GPU)보다 이를 선택하는가?
**A.** forward에서 모든 중간값을 저장하지 않고 일부 checkpoint만 저장하고, backward에서 필요한 값은 가장 가까운 checkpoint에서 forward를 다시 계산해 복원한다. 메모리를 줄이는 대신 계산이 중복되어 느려진다(sublinear memory 가능). GPU를 나누면 GPU 간 데이터 전송이 비싸므로, 약간의 재계산이 속도 저하가 더 작아 단일 GPU에서 학습 가능하게 한다.

**Q5.** 모델이 어떤 장치에서 실행 가능한지 판단할 때 "peak memory"가 중요한 이유와, 이를 줄이는 컴파일 타임 기법 두 가지를 쓰시오.
**A.** 필요한 메모리는 weight와 activation의 총합이 아니라 실행 중 한 시점에 동시에 살아있는 값의 최대치이며, 이것이 장치 메모리보다 작아야 모델이 들어간다(edge는 offload 출구가 없어 특히 중요). 줄이는 기법: liveness 분석에 기반한 memory sharing/재사용(static allocation, inplace 포함), rematerialization으로 저장할 중간값 수를 줄이기.
