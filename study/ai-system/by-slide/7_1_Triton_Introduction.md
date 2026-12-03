# 7_1 Triton Introduction (36쪽) 슬라이드별 정리

PDF: `Week10/7_1_Triton Introduction_ai_system_opt_2026.pdf` ("Accelerating your GPU Journey with Triton DSL", 박용준, 연세대)

## 이 PDF를 설명한 녹취
- **슬라이드로 설명한 녹취: 없음 (강의 미다룸).** 11주차까지의 어느 녹취에서도 이 덱의 쪽을 보여주며 설명하지 않았다. 매칭표상 일정상 마지막 단원이며 시험 범위 밖으로 보인다. 11주차 2교시 39:21에 "여기까지가 시험 범위"라고 했고 그 범위는 NPU 덱까지다.
- **구두 소개만 있음: Week2 1교시 31:34~35:29, 2교시 00:00~01:04** (슬라이드 없이 일정 슬라이드의 'Triton' 항목을 설명하며 말함). 내용상 아래 p.3~5, p.27~31, p.35와 연관된다. 아래에 해당 쪽에 "Week2 구두 소개와 연관"으로 표시하고, 그 외 쪽은 슬라이드 요약만 적는다.
- 슬라이드 텍스트는 대부분 코드 그림이라 추출되지 않는다. 그림에 대한 설명은 슬라이드의 글자와 제목에서 확인되는 범위만 적고, 확인되지 않는 것은 '추정'으로 표시한다.

---

## p.1 표지
- 제목 "Accelerating your GPU Journey with Triton DSL", Yongjun Park, Yonsei University.
- 강의 미다룸.

## p.2 Triton is everywhere
- 제목뿐인 슬라이드(그림 위주로 추정). Triton이 널리 쓰인다는 도입.
- 강의 미다룸. Week2에서 "요즘 메타 같은 AI 회사들이 새 모델을 낼 때 NVIDIA 라이브러리를 최대한 쓰고 안 맞는 것은 Triton류 언어로 짜 붙인다"고 한 말과 취지가 같다.

## p.3~5 Why Triton? (PyTorch softmax 예시)
- p.4 "Ineffective PyTorch - Softmax Example": Triton 구현이 naive torch 구현보다 **4배 빠르고**, cuBLAS 기반 `torch.softmax`보다 약간 더 낫다. (python 3.13, torch 2.5.1, triton 3.2.0, RTX3090, colab)
- p.5 "torch.compile?": torch.compile을 쓰면 나아지지만 **이상(ideal)과는 거리가 멀고** Triton이 여기서 등장한다. (python 3.11, torch 2.5.1, triton 3.1.0, T4 GPU; Dynamo는 python 3.13+에서 당시 동작하지 않았음)
- 강의: 슬라이드로는 미다룸. Week2 1교시 31:34~35:29에서 "새 모델이 나오면 어텐션, FFN 같은 큰 커널은 결국 행렬곱이라 NVIDIA의 cuBLAS/CUTLASS/cuDNN류 라이브러리를 써야 이긴다. 그러나 라이브러리가 지원하지 않는 새 오퍼레이터는 직접 커널을 짜야 하는데, CUDA 프로그래밍은 최적화가 어렵고 GPU가 바뀌면 다시 짜야 한다. 그래서 파이썬으로 비교적 쉽게 짜는 Triton이 나왔다"고 동기를 설명했다(전사 오인식 교정).

## p.6~8 CUDA Software Stack
- App에서 GPU까지의 경로 5단계: (1) Application (2) CUDA Libraries(cuBLAS 등) (3) CUDA Runtime API(libcudart.so, `cuda_runtime.h`, cudaMalloc/cudaMemcpy) (4) CUDA Driver API(libcuda.so, 사용자 모드, `cuda.h`, cuMemcpyDtoA/cuMemAlloc) (5) NVIDIA GPU Driver(nvidia.ko, 오픈소스, OS 커널 모드, nvrtc의 경우 PTX->SASS).
- p.8은 Runtime API와 Device(Driver) API를 비교하는 그림 슬라이드. 출처 https://modal.com/gpu-glossary.
- 강의 미다룸.

## p.9~14 GPU Inside
- p.10: 데이터센터 GPU와 게이밍 GPU의 차이는 이 덱에서 다루지 않지만 특징을 많이 공유한다. p.11 H100.
- p.13~14 GPU 구조도: 다수의 **SM(Streaming Multiprocessor)** 이 **L2 Cache**와 **Global Memory(GDDR 또는 HBM)** 를 공유한다. 각 SM은 L1 Data Cache/Shared Memory, L1 Instruction Cache를 갖고, 내부에 Tensor Core, CUDA Cores, Load/Store Units, Registers가 있다. p.14는 Host(CPU DRAM)와의 연결을 추가한다.
- 강의 미다룸(Week3 DL1 p.29-30의 GPU 설명은 다른 덱).

## p.15~25 Operation Fusion: Naive PyTorch vs Triton (핵심)
softmax를 N x N 입력에 적용하는 예로 메모리 접근량을 센다.
- **Naive PyTorch** (p.16~19): softmax를 여러 개별 커널로 실행한다. 단계별 Load/Store는 Load(N^2)/Store(N), Load(N^2+N)/Store(N^2), Load(N^2)/Store(N^2), Load(N^2)/Store(N), Load(N^2+N)/Store(N^2). 합계 **Load 5N^2+2N, Store 3N^2+2N** (둘을 합치면 8N^2+4N).
- **Triton** (p.20~24): 하나의 커널로 구성한다. 구성 요소는 입력 shape, 입출력 버퍼 stride, 입출력 버퍼, 튜닝 가능한 Kernel Config(p.20) / Block Info(블록 번호, 전체 블록 수)(p.21) / Index/Mask 생성(Load)(p.22) / Main Logic(Load N^2, Compute)(p.23) / Index 생성(Store N^2)(p.24).
- **비교** (p.25): Naive 8N^2+4N vs Triton 2N^2. 이론상 성능이 약 **4배** 차이난다. memory-bound 커널에서는 연산 오버헤드를 무시해도 된다.
- p.26: 처음 그림(4배 빠름)으로 돌아가 이론과 실측이 일치함을 확인.
- 강의: 슬라이드 미다룸. 다만 operation/kernel fusion의 원리와 효과는 8~9주차 DLC p.15-21 및 5주차 녹취에서 "fusion으로 중간 결과의 메모리 읽기/쓰기를 줄인다"로 설명되었다(Triton 덱과 직접 매칭은 아님). Week2에서도 "fusion을 자동 생성"한다는 맥락으로 구두 언급(매칭표상 추정).
- 시험 단서: 강의에서 이 슬라이드를 다루지 않았으므로 직접 출제 가능성은 낮다(추정). 개념상 'fusion은 중간 텐서의 DRAM 왕복을 줄여 memory-bound 연산을 빠르게 한다'는 점은 다른 주차와 같다.

## p.27~29 Triton Language & Features
- p.28: 공식 문서 https://triton-lang.org/main/index.html. p.29: Triton 언어는 **약 90개 이상의 operation**을 제공한다(python-api triton.language).
- 강의 미다룸. Week2 2교시 00:00~01:04에서 "유명한 연산은 행렬곱+활성화 등이 이미 커널로 붙어 있고(cuBLAS 계열), 안 붙은 것은 자동으로 Triton 언어로 커널을 만들어 준다. 이 인터페이스는 이름만이라도 알면 도움이 된다"고만 언급(전사 불명확).

## p.30 @triton.jit
- Triton 커널을 정의하는 데코레이터. 슬라이드에는 코드 그림만 있다. 강의 미다룸. (Week2에 "스태틱 커널이 만들어진다"는 취지의 불분명한 언급 있음, 추정.)

## p.31 @triton.autotune
- **Configs**: auto-tuner가 시도해 볼 가능한 커널 설정들. **Key**: 지정한 값(예: x_size)이 바뀔 때마다 위 configs를 다시 평가한다. **tl.constexpr**: 컴파일 타임 상수여야 한다.
- 강의 미다룸.

## p.32 @triton.benchmark
- 벤치마크용 데코레이터(코드 그림). 강의 미다룸.

## p.33 Useful EnvVars / p.34 Current Support (Feb 2025)
- p.33: 디버깅/튜닝용 환경변수. 출처 triton-lang GitHub README "tips for hacking"와 YouTube 링크.
- p.34: 지원 호환성(2025년 2월 기준) 표. GitHub README compatibility.
- 강의 미다룸.

## p.35 Triton Integration into PyTorch
- 제목만 있는 슬라이드. PyTorch에서 Triton이 어떻게 연동되는지를 소개하는 자리로 추정.
- 강의: 이 슬라이드는 미다룸. 다만 **TorchInductor가 Triton(GPU)/C++(CPU) 코드를 생성한다**는 사실은 Week8 1교시 20:51~24:29에서 PT p.11과 함께 설명되었다(이 덱의 쪽은 아님).

## p.36 Useful Resources
- LinkedIn Liger-Kernel(https://github.com/linkedin/Liger-Kernel), PyTorch 튜토리얼 "torch_compile_user_defined_triton_kernel". 강의 미다룸.

---

## 핵심 개념 (10개 이내)
1. Triton: 파이썬으로 GPU 커널을 쓰는 DSL. CUDA보다 쉽고 라이브러리가 지원하지 않는 연산을 위한 대안(Week2 구두 설명).
2. 라이브러리 우선 원칙: cuBLAS/CUTLASS 등이 지원하는 행렬곱류는 라이브러리를 쓰고, 지원 안 되는 새 연산만 Triton으로 직접 작성(Week2).
3. CUDA 소프트웨어 스택: Application -> CUDA Libraries -> Runtime API -> Driver API -> GPU Driver(PTX->SASS).
4. GPU 구조: SM(Tensor Core, CUDA Core, LD/ST, Register, L1/Shared) + L2 + Global Memory(HBM/GDDR).
5. Naive PyTorch softmax는 여러 커널로 중간 결과를 DRAM에 읽고 써서 총 8N^2+4N 접근.
6. Triton은 fusion으로 한 커널에서 N^2 load + N^2 store만 수행(2N^2). 이론상 약 4배.
7. memory-bound 커널에서는 연산량보다 메모리 접근량이 성능을 좌우한다.
8. torch.compile만으로는 이상적 성능에 못 미치는 경우가 있다.
9. `@triton.jit`(커널), `@triton.autotune`(configs/key 기반 자동 튜닝), `tl.constexpr`(컴파일 타임 상수).
10. Triton의 PyTorch 통합: TorchInductor가 Triton 코드를 생성(Week8 PT p.11).

## 예상 문제 (정답 포함)
주의: 이 덱은 강의에서 다뤄지지 않았고 시험 범위 밖일 가능성이 높다. 아래는 슬라이드 내용 기반의 자습용이다.

1. Q. N x N 입력의 softmax에서 naive PyTorch와 Triton의 전체 메모리 접근량은 각각 얼마이고, 이론상 성능 차이는?
   A. Naive는 Load 5N^2+2N + Store 3N^2+2N = 8N^2+4N, Triton은 2N^2(load N^2 + store N^2). 약 4배 차이.
2. Q. 왜 memory-bound 커널에서는 연산 오버헤드를 무시할 수 있는가?
   A. 실행 시간이 연산이 아니라 DRAM 읽기/쓰기에 의해 정해지므로, 메모리 접근량 비율이 곧 성능 비율이 된다.
3. Q. 행렬곱 같은 연산은 라이브러리를 쓰고, Triton은 언제 쓰는가?
   A. cuBLAS/CUTLASS 등 GPU 벤더 라이브러리가 지원하지 않는 새 오퍼레이터를 빠르게 구현해야 할 때. CUDA보다 파이썬으로 쉽게 쓸 수 있고 GPU가 바뀌어도 재작성 부담이 적다(Week2 설명).
4. Q. `@triton.autotune`의 configs와 key의 역할은?
   A. configs는 auto-tuner가 시도할 커널 설정 후보이고, key로 지정한 값(예: x_size)이 바뀔 때마다 그 후보들을 다시 평가한다. 컴파일 타임에 정해져야 하는 인자는 `tl.constexpr`로 선언한다.
5. Q. CUDA Runtime API와 Driver API의 차이를 스택에서의 위치로 설명하라.
   A. Runtime API(libcudart.so, `cuda_runtime.h`, cudaMalloc/cudaMemcpy)가 더 상위이고 Driver API(libcuda.so, `cuda.h`, cuMemAlloc 등)가 그 아래 사용자 모드 API이며, 그 아래가 커널 모드의 NVIDIA GPU Driver(nvidia.ko)이다.
