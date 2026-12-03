# 4_pytorch_ai_system_opt_2026.pdf 시험공부 정리 (34쪽, Week5 폴더 자료)

## 이 PDF를 설명한 녹취
- Week7 (2026-10-12) 녹취 35:22 ~ 끝(46:53 이후 PyTorch 2.0 예고까지): PyTorch 소개, Define-and-Run vs Define-by-Run, 3단계 추상화, 트레이싱 (슬라이드 p.2-9 중심, 일부 p.30-31 내용 연관)
- Week8 (2026-10-19) 1교시 00:01 ~ 37:18, 2교시 00:00 ~ 07:24: PyTorch 2.x(Dynamo, AOTAutograd, PrimTorch, Inductor), Python 문제, eager vs graph, Dispatcher, 공유 라이브러리/ATen/C10, Graph mode 캐시/guard
- 참고: Week5 녹취(2026-09-28)에서는 이 PDF를 쓰지 않음. 자동전사 오인식이 많아 문맥으로 교정함(예: "코치/토치/파이토치" = PyTorch, "다이나모" = TorchDynamo, "패러렐 퍼널" = 커널).

---

## p.1-2 표지, Part 1: PyTorch Essentials
- 슬라이드: 표지와 Part 1(핵심 개념) 구획.
- 교수님 설명 (Week8 1교시 00:01-05:47): 요즘은 어떤 일을 해도 PyTorch 기반이다. 직접 쓰지 않더라도 LLM 서빙 프레임워크(vLLM, SGLang 등)도 PyTorch 연산자를 이용한다. 그래서 PyTorch를 이해하는 것이 중요하다. PyTorch 2.0은 PyTorch의 장점(eager 모드: 한 줄씩 연산자를 실행하며 평가)에 속도가 느린 단점을 TensorFlow식 장점(컴파일)으로 보완한 것이다. 요즘 PyTorch를 "AI 시대의 OS(또는 컴파일러)"로 부른다. 새 하드웨어(NPU)를 만들어도 PyTorch 모델이 안 돌면 못 쓴다. (Week7 35:22: PyTorch를 보는 이유는 "요즘은 토치의 세상"이기 때문. 2.x는 토치 장점을 유지하면서 TensorFlow 장점을 가져옴.)
- 강조: PyTorch 블로그(최신 최적화 기술이 나옴)를 읽어볼 것을 권함. 다만 "이번 학기까지는 중요한데 내년에도 그럴지는 모르겠다"고 덧붙임.

## p.3 Deep Learning Frameworks (Symbolic vs Imperative 비교표)
- 슬라이드: Symbolic(Define-and-Run: 그래프 정의 -> 컴파일 -> 실행, 디버깅 어려움, 정적 전역 최적화 쉬움, TF1.x/Caffe/Theano) vs Imperative(Define-by-Run: 한 줄씩 실행, 디버깅 쉬움, 동적 실행이라 최적화 어려움, PyTorch/Chainer/TF2.x).
- 교수님 설명 (Week7 38:10-43:28): Define-and-Run은 모델 전체를 미리 정의해서 executor가 모델 전체를 알고 컴파일한 뒤 돌린다. Define-by-Run(명령형)은 미래를 모르고 하나하나 실행하며 로그(기록)를 남긴다. TF1은 모델을 조금만 바꿔도(예: 새 활성함수 추가) 컴파일러가 이해 못 하면 돌려주지 않아 개발이 힘들다. PyTorch는 돌릴 수 있는 만큼 한 줄씩 돌리다가 막히는 곳에서 바로 알려줘서 바로 고칠 수 있다. 대신 하나씩 돌려서 느리다. 그래프 방식은 한번 컴파일되면 매우 빠르고 "글로벌 최적화"(과거와 미래를 알고 하는 최적화)가 가능하지만 만들기 어려워 사용성이 낮다. PyTorch는 "이거(eager) 모드"로 operator를 line by line 해석해 던지므로 디버깅이 쉽다(교수님은 "쉽다지만 사실 뻥이다, 모델 바꿀 때는 어렵지 않다" 정도라고 덧붙임). 최적화가 어려운 이유는 자기가 지금 뭘 도는지만 알고 과거와 미래를 모르기 때문.
- 강조/시험 단서: 두 방식의 장단점(디버깅 vs 전역 최적화)을 표로 정리해 외울 것. "동적 실행(다이나믹 shape, if문)을 TF가 못해서 밀린 면이 있다"고 명시(Week7 41:51-42:34).

## p.4 PyTorch: Three Levels of Abstraction (Tensor / Variable / Module)
- 슬라이드: Tensor(GPU에서 돌 수 있는 N차원 배열), Variable(Autograd; 연산 그래프의 노드, 데이터와 gradient 저장), Module(레이어/컨테이너, weight 상태와 forward 로직). c.backward()가 모든 gradient 계산.
- 교수님 설명 (Week7 44:27-45:09, 46:53-끝): 시스템 레벨로 3개 추상화(Tensor = 다차원 배열, Variable, Module)가 있다고 소개하되 "문법이니까 나중에 하시면 된다". Tensor는 멀티 디멘셔널이고 autograd가 중요하다. 정방향 그래프를 반대로 traverse하면 backward가 만들어진다.
- 강조: 3개 추상화의 이름과 역할만 알면 됨(문법 상세는 강의에서 생략).

## p.5 PyTorch Tensors (NumPy drop-in 대체)
- 강의 미다룸.

## p.6 Autograd & Dynamic Graphs (Define-by-Run)
- 슬라이드: 코드 실행 중 동적으로 그래프 생성, Python 제어문(if/loop)이 런타임에 그래프 구조를 바꿈, .backward()로 gradient 자동 계산, RNN 등 동적 네트워크에 적합.
- 교수님 설명 (Week7 42:34-43:28, 45:09-46:53): 입력에 따라 matmul 크기나 shape이 달라지고, 큰 모델/작은 모델을 중간에 바꾸고 싶을 때 PyTorch는 if문만 넣으면 동적 그래프를 쉽게 다룬다(느리지만). 그래프 모드는 이를 못해서 TF가 밀렸다. 속도를 위해 PyTorch는 한 번 돌리면서 "어떤 경로로 돌았는지 기록"하는 트레이싱으로 그래프를 만든다. 이 방식은 if-else를 완벽히 저장하지 못한다: 지나온 경로의 흔적만 기록하므로 같은 모델을 다시 돌려도 같은 경로로 가리라는 보장이 없다. 그래서 "높은 확률로 이 경로로 갈 것 같은" 그래프를 만든다. 정방향 그래프 + 역방향 그래프를 합치면 training 전체 그래프를 만들 수 있고 이를 최적화한다.
- 강조/시험 단서: 트레이싱의 한계(경로/shape가 바뀌면 틀릴 수 있음)가 핵심. p.31의 jit.trace 단점과 연결됨.

## p.7 Building Networks with torch.nn (Sequential, Layers, Loss, Optimizer)
- 슬라이드: nn.Sequential/nn.Module 상속, nn.Linear/Conv2d/LSTM 레이어, MSE/CrossEntropy 손실, optimizer가 gradient 계산 후 모든 파라미터 갱신.
- 강의 미다룸 (Week7 44:27에서 "문법이니까 나중에 하시면 된다"고만 언급).

## p.8-9 Part 2: PyTorch 2.x 개요 (torch.compile = Dynamo + AOTAutograd + PrimTorch + Inductor)
- 슬라이드: 2.x는 eager 경험을 유지하며 컴파일러 스택을 바꿈. 100% backward compatible, Dynamic shapes 지원, torch.compile(model) 한 줄 가속. 구성요소: TorchDynamo(Python Frame Evaluation hook으로 안전하게 프로그램 캡처), AOTAutograd(autograd 엔진을 tracing autodiff로 오버로딩해 ahead-of-time backward trace 생성), PrimTorch(~2000+ 연산자를 ~250 primitive 집합으로 canonicalize), TorchInductor(여러 가속기용 코드 생성, NVIDIA/AMD GPU는 OpenAI Triton 사용).
- 교수님 설명 (Week7 46:53 끝 예고; Week8 1교시 05:47-09:50, 08:49-12:39): PyTorch는 원래 너무 느려 사람들이 쓰기 싫어했기 때문에 2.0에서 컴파일러 스텝을 만들어 빠르게 했다. 장점은 (1) backward compatibility(지금까지 쓴 코드를 그대로 쓸 수 있어야 함), (2) dynamic shape 지원(TF가 어려워한 부분: 브랜치, 입력에 따라 shape이 바뀌는 경우). torch.compile을 쓰면 빨라지지만 여전히 느려서 vLLM/SGLang 같은 별도 프레임워크를 많이 쓴다.
- 강조/시험 단서: 4개 구성요소(Dynamo, AOTAutograd, PrimTorch, Inductor)의 역할을 한 줄씩 매칭하는 문제 가능성이 높음. 교수님이 슬라이드의 순서대로 각각 따로 설명함(아래 p.10-14).

## p.10 Technology 1: TorchDynamo (Reliable Graph Acquisition)
- 슬라이드: CPython Frame Evaluation API(PEP 523)에 hook하는 Python 레벨 JIT 컴파일러. Bytecode 분석으로 실행 전에 그래프(FX Graph) 캡처, Guards(가정: 타입, shape 확인), Fallback(미지원 코드는 eager로).
- 교수님 설명 (Week8 1교시 09:50-12:39, 28:57-31:50; 2교시 05:59-07:24): 최적화하려면 operator 간 관계를 알아야 하고 그러려면 모델 전체 모양을 알아야 한다. Python 실행은 이를 모르므로 한 번씩 돌리면서 operator를 기록해 "다음에도 이렇게 갈 것 같은" 그래프를 만든다(어제 한 일을 오늘도 한다고 가정해 미래를 예측하는 것에 비유). TF는 완벽한 그래프가 있어야 돌리지만 PyTorch는 불완전하므로 중간중간 확인한다: "지난번에 저장한 경로 그대로인지, shape도 그대로인지" 확인하고(= guard), 어긋나면 느리지만 항상 정확한 eager 모드로 돌아가(= fallback) 다시 기록한다. 그래서 torch.compile을 해도 체크 오버헤드 때문에 완벽히 빨라질 수 없고, 그 때문에 LLM 서빙은 vLLM/SGLang처럼 맞춤 프레임워크를 쓴다. Dynamo가 캡처하는 그래프는 forward 한 번(입력 -> 출력)이다.
- 강조/시험 단서: guard = 캐시된 그래프를 재사용해도 되는지 검사(하드웨어, operator, shape 동일 여부); 하나라도 어긋나면 eager fallback. 이유는 "이전에 만든 그래프가 완벽하지 않기 때문".

## p.11 Technology 2: TorchInductor (Fast Code Generation)
- 슬라이드: 2.0 기본 컴파일러 백엔드. GPU는 OpenAI Triton 커널 생성(CUDA보다 훨씬 간단), CPU는 C++/OpenMP 생성, 최적화로 loop fusion, memory planning, autotuning.
- 교수님 설명 (Week8 1교시 20:51-24:29, 25:16-28:08, 28:08-28:57; 2교시 07:12): Inductor는 Dynamo가 만든 그래프의 각 노드에 대응하는 실제 실행 함수/커널 코드를 자동 생성하는 컴파일러다. GPU는 OpenAI의 Triton 언어로 커널을 짜고 Triton 컴파일러가 바이너리를 만든다. CPU는 C++/OpenMP(Intel이면 oneAPI)를 생성한다. 추가로 fusion, 메모리 사용, autotuning(같은 코드라도 타일 설정 등에 따라 속도가 크게 달라짐) 최적화를 자동으로 찾아준다. Triton 자체가 중요한 것은 아니다. 중간 언어는 계속 바뀌고(NVIDIA 쪽에서도 새 것이 나옴) 더 좋은 것이 나오면 교체된다. cuBLAS/cuDNN 같은 NVIDIA 최적화 라이브러리가 있으면 그것을 쓰는 게 무조건 답이고, 지원 안 하는 새 operator를 Inductor/Triton으로 생성하는 것이 답이다. 이렇게 생성한 코드는 전문가가 최적화한 버전의 약 80% 성능이고 NVIDIA 라이브러리보다 빠르기는 어렵다(코너 케이스에서만 빠를 수 있음). 시스템 구도: 사용자 모델 -> Dynamo가 FX graph -> AOTAutograd가 forward+backward 그래프 -> Inductor가 Triton/C 코드 생성. 다른 백엔드(TVM, XLA 등)를 붙일 수도 있다.
- 강조/시험 단서: Inductor = Triton(GPU)/C++-OpenMP(CPU) 코드 생성 + fusion/memory planning/autotuning. 전체 파이프라인 그림(Week8 30:00-30:54)을 "되게 많이 보일 그림"이라며 이해를 권함.

## p.12 Technology 3: AOTAutograd
- 슬라이드: forward+backward를 합친 Joint Graph 생성, 전체 training step을 전역 최적화 가능. 도전: 전통 tracing은 forward만 캡처하고 backward는 런타임에 구성됨. 해법: backward 그래프를 실행 전에 캡처(autograd 엔진 자체를 trace).
- 교수님 설명 (Week8 1교시 12:39-17:53, 28:57-29:21): Dynamo는 forward만 캡처하므로 training용 backward 그래프를 만들어야 한다. 이는 automatic differentiation: forward 그래프를 거꾸로 따라가며 backward 그래프를 만들고, 둘을 합쳐 하나의 그래프로 최적화한다. 이름의 AOT(Ahead-Of-Time)는 "실제 학습 수행 전에 미리 효과적인 그래프를 만들어 놓는다"는 뜻이다. 비유: 안드로이드는 원래 Java VM 위에서 프로그램으로 만든 가짜 CPU로 돌려 매우 느렸는데, 앱 사용 전에 실제 CPU용 코드로 미리 컴파일(AOT)해 직접 돌리면 빠르다. 실행 시점에 최적화하면 늦기 때문에 미리 한다. (닌텐도/플레이스테이션 에뮬레이터 비유도 사용: 에뮬레이션은 기반 시스템이 훨씬 좋아야 함. 교수님은 "AOT를 완벽히 알 필요는 없다"고 말함.)
- 강조/시험 단서: AOTAutograd = forward+backward joint graph를 미리(AOT) 만들어 전체 학습 스텝 전역 최적화.

## p.13-14 Technology 4: PrimTorch / Developer-Vendor Experience
- 슬라이드: PyTorch는 2000+ 연산자로 백엔드가 모든 edge case를 지원하기 어렵다. PrimTorch는 복잡한 연산자를 작은 primitive 연산으로 분해하고 백엔드는 이 작은 집합(~250개)만 구현. 이전에는 벤더가 2000+ 연산자 커널을 모두 작성해야 했음. 이제는 ~250개만 최적화하면 Inductor가 나머지를 처리, 벤더 컴파일러로 lowering.
- 교수님 설명 (Week8 1교시 17:53-20:51, 29:21-30:00): NPU 회사는 NPU 자체를 못 만들어서가 아니라 PyTorch 모델을 잘 못 돌려서(소프트웨어 호환) 실패한다. PyTorch가 지원하는 2000+ 연산자를 새 하드웨어용으로 다 짜야 하는 것이 문제이고, Huawei Ascend는 이를 실제로 다 넣었다(중국 회사는 인력이 많아서인 듯). 그래서 2000+ 연산자를 카테고리별로 묶어 약 250개의 기본 operator만 만들고 나머지는 이를 변형해 쓰게 했다. 새 하드웨어를 붙일 때 250개만 구현하면 PyTorch를 지원할 수 있다. 예: convolution 커널이 67개인데 거의 같은 규칙이고 stride/filter 형태만 다르므로 공통 껍데기로 공유. 단, 속도 면에서는 개별 최적화된 operator가 더 나을 수도 있다(8개 정도가 하나의 primitive에 묶이므로). 또 에이전트(LLM)가 250개든 2000개든 만들어 주는 시대가 오면 이 구조도 바뀔 수 있다고 덧붙임.
- 강조/시험 단서: 2000+ -> ~250 숫자와 "벤더 구현 부담 감소"라는 목적. 숫자 외우기.

## p.15 Part 3: PyTorch 2.0 in Detail (구획 표지)
- 강의 미다룸(표지).

## p.16 Two (or More) Language Problems: Python Performance Issues
- 슬라이드: 해법 1 고성능 Python 컴파일러(Cython, PyPy, Mojo 등), 해법 2 Python 언어 확장, 해법 3 다른 언어로 쓴 모듈과 바인딩(pybind11, NumPy, PyTorch).
- 교수님 설명 (Week8 1교시 31:50-37:18): Python은 쓰기 편하지만 느리고, 빠르게 돌리려면 C 기반이어야 한다. "C로 짜고 C로 돌리면" 좋지만 안 되고 "Python으로 짜고 빠르게 돌면" 좋지만 그것도 안 되니 둘을 연결해야 한다. 흔한 방식은 Python에 C로 짠 최적화 라이브러리를 연결(하이브리드)하여 Python은 인터페이스로만 쓰는 것이다. Python이 인터프리트 언어라 실제로 operator마다 해석과 타입 체크(정수/실수, 크기 등)를 하느라 느려지는 것이 "Python 문제"다. GPU가 놀고 CPU가 "operator를 줄까 말까" 고민하는 시간이 길다(에이전트 시대엔 더 심함). 또 스펙 기반 코딩 등으로 Python이 사라질 수도 있다는 사견(잡담 포함).
- 강조: 슬라이드의 세 해법은 열거만 하고 Cython/Mojo 등 개별 항목 설명은 강의에 없음. 핵심은 "Python은 편하지만 느리고, C 라이브러리 바인딩이 일반 해법".

## p.17 Eager vs. Graph Mode
- 슬라이드: Eager는 API 호출 즉시 실행, Graph mode는 점진적으로 그래프를 구성해 변환/최적화(op fusion) 후 실행하고 backward 그래프도 생성. 접근법: TF1(Define-and-run, 개발자가 명시적으로 그래프 작성, graph mode only) vs PyTorch/TF2/JAX(Define-by-run, eager 가정으로 작성하고 eager 기반 모델에서 그래프 추출, 둘 다 가능).
- 교수님 설명 (Week8 1교시 33:17-36:22): PyTorch, TF2, JAX는 eager 모드를 원한다. 그런데 eager로 쓰면서도 빨라야 하므로 eager 기반 모델에서 그래프를 뽑아낼 수 있어야 하고, 그것이 Dynamo가 한 일이다. 목표: eager로 모델 개발 -> 개발이 끝나면 그래프 모드로 돌림; 이상한 모델을 만들어도 알아서 돌려달라. 안 되는 operator는 Inductor가 Triton 코드를 만들어 어느 정도 빠르게 돌리고, 인기가 생기면 나중에 NVIDIA TensorRT 팀이 최적화 커널을 클로즈드 바이너리로 배포한다. eager 모드는 한 줄씩 dispatch해 하드웨어에서 돌리고 돌아온다(36:22).
- 강조/시험 단서: "eager 개발 + graph 실행" 구조와 이를 가능하게 하는 것이 Dynamo(graph extraction)라는 점.

## p.18 PyTorch 2.0 (Again)
- 슬라이드: NumPy 같은 경험, 이기종 컴퓨팅 기반, MPI 유사 분산 모델, 컴퓨트 라이브러리/ML 컴파일러 통합, 3개 언어 계층(Python -> C++ -> kernel language: CUDA, Triton), Define-by-run + TorchDynamo 그래프 캡처(training/inference), 백엔드 통합 지점(Eager: 새 dispatch target; Graph: Dynamo의 백엔드, Inductor의 백엔드).
- 교수님 설명 (Week8 1교시 24:29-25:16, 26:16-27:08): Inductor는 기본으로 Triton 코드를 만들지만 더 좋은 컴파일러/언어가 나오면 갈아끼울 수 있고, TVM, XLA(요즘은 JAX) 등을 붙일 수 있다. 실제 서비스에서는 PyTorch만 쓰지 않고 vLLM, SGLang 같은 서빙 프레임워크, NVIDIA Dynamo 같은 분산 프레임워크 등을 쓰는데 그 기본은 PyTorch이므로 PyTorch가 빨라지면 모두 빨라진다. (슬라이드 항목별 상세 설명은 없음.)

## p.19 PyTorch Eager Mode (구획 표지)
- 강의 미다룸(표지).

## p.20-22 High-Level Architecture / Why is it so complex? / The Dispatcher Mechanism
- 슬라이드: dispatch/redispatch 구조 그림; torch.matmul 예(1D*1D, 2D*1D, 2D*2D, 3D+ 등 입력 shape 조합, CPU/GPU/기타 장치, 동적 autograd 그래프 생성, tracing vs 일반 실행, Python -> C++ -> CUDA 언어 경계); Dispatcher 그림(ezyang 블로그).
- 교수님 설명 (Week8 1교시 36:22-37:18; 2교시 01:13-03:12): GPU에서 도는 커널을 찾아가기까지 너무 오래 걸린다. matrix multiplication을 어떻게 돌릴지, 입출력 tensor 모양, float인지 int인지, tensor type, 차원 등을 매번 Python으로 확인하니 느려진다(p.21 내용). PyTorch 안의 Dispatcher가 연산자를 어느 장치/백엔드로 보낼지 결정한다: dispatch table이 있어 operator가 들어오면 설정(CPU, CUDA, XLA 등)에 따라 테이블에서 해당 백엔드가 선택되고 연결된 커널 함수로 간다. 새 NPU를 붙이려면 이 dispatch table에 새 하드웨어 항목을 추가하고 함수들을 연결해야 하며, 설정을 바꾸면 새 하드웨어로 돌릴 수 있다. 같은 operator를 다르게 실행하고 싶을 때도 dispatch table을 가로채서 한다. 교수님 평: 쉬워 보이지만 매우 복잡해서 Huawei를 빼고는 다 포기한 것으로 안다.
- 강조/시험 단서: Dispatcher = (operator, 장치/dispatch key) -> 커널 매핑 테이블. 새 하드웨어 통합 지점.

## p.23-27 Shared Objects / Core Libraries: ATen, C10 / Source & Directory Structure
- 슬라이드: libtorch*.so, libc10*.so 구조. ATen(A Tensor C++ library; tensor 연산과 수학 정의, 사용자 노출 고수준 API, Python 연결 지점, namespace at), C10(Caffe2+ATen; 메타데이터/메모리 관리/op dispatch, 내부 저수준 API, 백엔드 통합 지점, namespace c10), 생성 파일(native_functions.yaml, derivatives.yaml에서 op별 C++ frontend/AutoGrad 커널/dispatch 등록 코드 생성), 소스 구조(수동 작성 vs 생성 코드), c10 디렉터리(core, cuda/xpu/hip/mobile, util 등), aten/src/ATen 디렉터리(core, native, templates 등).
- 교수님 설명 (Week8 2교시 03:12-05:06): shared object 라이브러리(libtorch, libtorch_cuda 등)와 ATen, C10 같은 라이브러리가 있지만 "중요하지 않다, 보게 되면 빠져나와야 한다. 잘못된 것"이라는 취지로 말함: 여기 들어가 붙이려 하는 많은 사람이 들어갔다 빠져나왔다. 새 CUDA 커널을 넣는 것보다 어려운 부분이 operator 객체의 메타데이터와 메모리 관리이고, 하나 고치면 여러 곳이 어긋나서 쉽지 않다. 이런 low-level/internal 부분은 위험하다고 함.
- 강조: 시험 대비로는 "ATen = 텐서 연산 라이브러리(namespace at), C10 = 핵심/하위 라이브러리(메타데이터, 메모리 관리, 디스패치)" 정도의 개요만 알면 됨. 디렉터리 상세(p.25-27)는 강의 미다룸.

## p.28 PyTorch Graph Mode (구획 표지)
- 강의 미다룸(표지). (Week8 2교시 05:06 "그래프 모드, 계속 똑같은 그림을 본다. 중요한 그림"이라고만 언급)

## p.29 Intro to Graph Mode in PyTorch 2.0 (그림: pytorch.org 2.0 파이프라인)
- 슬라이드: 파이프라인 그림.
- 교수님 설명 (Week8 1교시 29:21-30:54, 24:29-25:16; 2교시 05:06): 사용자 모델을 eager로 돌리면 Dynamo가 FX graph를 만들고, AOTAutograd가 forward+backward 그래프를 만들며, Inductor가 Triton/C 코드를 만들고, 다른 백엔드를 거칠 수도 있다. "PyTorch 2.0으로 보면 이 그림이 많이 보일 것."

## p.30 Tracing ML Models Written in Python
- 슬라이드: 효과적인 device/host 코드 분리, tensor shape 식별, 그래프 최적화 가능(op fusion, constant propagation, common subexpression elimination). 결론: tracing이 Graph Mode의 근본 기술. 정적 분석은 너무 복잡해서 비현실적.
- 교수님 설명 (Week7 45:09-46:53; 2교시 05:06): 그래프는 트레이싱으로 만든다(한 번 돌리며 경로 기록). 그래프가 있어야 최적화가 가능하다. (슬라이드 항목별 설명은 없고 trace 개념만 말함, 매칭표상 p.30은 추정.)

## p.31 PyTorch Tracing (1.0: jit.trace / jit.script, 2.0: Dynamo)
- 슬라이드: jit.trace는 Dispatcher로 trace 모드를 추가, 단점: 연산 결과가 if 조건에 영향을 주면 trace가 안전하지 않아 특정 입력에서 틀린 결과 가능. jit.script는 Python 부분집합용 전용 인터프리터 개발. Dynamo는 tracing을 CPython에 직접 통합해 jit.trace/script의 단점 해결.
- 교수님 설명: Week7 45:09-46:53에서 "tracing은 if-else를 완벽히 저장하지 못한다, 지나온 경로만 기록하므로 다음에도 같은 경로로 간다는 보장이 없다"를 설명(= jit.trace 단점과 같은 내용). Week8 1교시 09:50-12:39의 Dynamo 설명도 이에 대응. jit.script 자체는 강의에서 직접 언급 확인 불가.
- 강조/시험 단서: trace의 한계 -> Dynamo는 guard/fallback으로 이를 보완.

## p.32-33 Dynamo Integrated with CPython / Trace Generation Results
- 슬라이드: Frame 객체를 확장해 tracing 구현(bytecode 분석, bytecode 변환, FxGraph 구성, 사용자 정의 컴파일, guard 삽입). 결과 그림: Guard, Resumed Function, Captured FxGraph, Transformed bytecode, Fallback, Select.
- 교수님 설명 (Week8 2교시 05:59-07:24): 함수를 실행하면 cache(이전에 그래프로 만들어 최적화해 저장한 것)를 먼저 확인한다. 있으면 현재 환경(하드웨어, operator, 입출력 tensor shape 포함 동적 shape)이 같은지 guard로 확인하고, 모두 같으면 이전에 최적화한 것을 쓰고, 하나라도 어긋나면 느리지만 항상 정확한 eager 모드로 돌아간다. 이 중간 체크 때문에 torch.compile은 어느 정도 느릴 수밖에 없고, 그래서 LLM 서빙은 vLLM/SGLang 같은 맞춤 프레임워크를 쓴다. 모델 개발 단계에서는 적당한 속도와 안전함 면에서 이것이 낫다.
- 강조/시험 단서: Cache -> Guard -> (통과: 최적화 그래프 / 실패: eager fallback). 슬라이드 그림의 "Resumed Function"(그래프 break 후 재개 함수)은 강의에서 직접 설명하지 않음.

## p.34 Q&A
- 강의 미다룸.

---

## 핵심 개념 (10개)
1. Define-and-Run(Symbolic; TF1, 전역 최적화 쉬움, 디버깅 어려움) vs Define-by-Run(Imperative; PyTorch, 디버깅 쉬움, 최적화 어려움).
2. PyTorch 3단계 추상화: Tensor(GPU 가능 N차원 배열), Variable/Autograd(그래프 노드, data+grad), Module(레이어, weight 상태, forward).
3. eager 모드: 연산자를 한 줄씩 dispatch해 실행; 느리고 GPU가 노는 시간이 많음(Python 문제).
4. torch.compile = Dynamo + AOTAutograd + PrimTorch + Inductor; 100% backward compatible, dynamic shape 지원.
5. TorchDynamo: CPython frame evaluation hook(PEP 523)으로 bytecode 분석 -> FX graph; guard로 가정 확인, 실패 시 eager fallback.
6. 트레이싱의 한계: 지나온 경로만 기록하므로 if 조건/shape 변화에 안전하지 않음(jit.trace 단점) -> guard/fallback으로 보완.
7. AOTAutograd: forward+backward joint graph를 실행 전에(Ahead-of-Time) 만들어 전체 학습 스텝을 전역 최적화.
8. PrimTorch: 2000+ 연산자를 ~250 primitive로 줄여 하드웨어 벤더의 구현 부담을 낮춤.
9. TorchInductor: GPU는 Triton 커널, CPU는 C++/OpenMP 생성 + fusion/memory planning/autotuning; 전문가 최적화 라이브러리(cuBLAS 등)보다는 대체로 느림(약 80%).
10. Dispatcher: operator와 장치(dispatch key)에 따라 커널을 찾는 dispatch table; 새 하드웨어 통합 지점. ATen/C10은 그 아래의 C++ 라이브러리.

## 예상 문제 5개 (정답 포함)
1. Q. Define-and-Run과 Define-by-Run의 차이를 디버깅과 최적화 관점에서 비교하라.
   A. Define-and-Run(TF1, Caffe, Theano)은 모델 전체를 먼저 정의/컴파일하므로 전체 그래프를 알아 전역 최적화가 쉽고 빠르지만, 컴파일이 안 되면 못 돌려 디버깅이 어렵다. Define-by-Run(PyTorch)은 한 줄씩 실행하므로 디버깅이 쉽고 동적 제어흐름(if/shape 변화)을 쉽게 지원하지만, 과거/미래를 모르고 실행하므로 전역 최적화가 어렵고 느리다.
2. Q. torch.compile을 구성하는 4가지 기술을 쓰고 각각의 역할을 한 줄로 설명하라.
   A. TorchDynamo: bytecode 수준에서 PyTorch 프로그램을 안전하게 캡처해 FX graph 생성(guard, fallback 포함). AOTAutograd: backward까지 미리 trace해 forward+backward joint graph 생성. PrimTorch: 2000+ 연산자를 ~250 primitive로 단순화. TorchInductor: 그래프로부터 GPU(Triton)/CPU(C++/OpenMP) 코드를 생성하고 fusion, memory planning, autotuning 수행.
3. Q. Dynamo에서 guard와 fallback이 필요한 이유와 동작을 설명하라.
   A. 트레이싱으로 만든 그래프는 지나온 경로만 기록한 것이라 완벽하지 않아, 다음 실행에서 같은 경로/shape이라는 보장이 없다. 그래서 캐시된 그래프를 쓰기 전에 guard로 환경(하드웨어, operator, 입출력 shape 등)이 같은지 확인하고, 모두 같으면 최적화된 그래프를 쓰며, 하나라도 다르면 느리지만 정확한 eager 모드로 fallback(다시 기록)한다. 이 체크 때문에 torch.compile은 완벽히 빠르지 않다.
4. Q. PrimTorch가 하드웨어 벤더에게 주는 이점은?
   A. 벤더가 PyTorch의 2000+ 연산자를 모두 구현해야 했던 것을 ~250개 primitive 연산자만 구현/최적화하면 되도록 줄인다. 나머지 연산자는 이 primitive로 분해(decompose)되고 Inductor가 처리해 벤더 컴파일러로 lowering한다. NPU 회사가 하드웨어를 잘 만들고도 PyTorch 호환(소프트웨어) 문제로 실패하는 것을 줄인다.
5. Q. PyTorch Dispatcher의 역할과, 새 NPU를 PyTorch에 붙일 때 어디를 건드려야 하는지 설명하라.
   A. Dispatcher는 operator 호출 시 설정(CPU, CUDA, XLA 등)에 따라 dispatch table에서 해당 백엔드를 선택해 연결된 커널 함수로 보내는 매핑 구조이다. 새 NPU를 붙이려면 이 dispatch table에 새 하드웨어 항목을 만들고 operator 구현 함수들을 연결해야 하며(그러면 PyTorch 설정만 바꿔 새 하드웨어로 실행), 그 안의 메타데이터/메모리 관리 등이 복잡해 쉽지 않다.
