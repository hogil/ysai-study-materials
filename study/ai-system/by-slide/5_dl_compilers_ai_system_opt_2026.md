# 5_dl_compilers_ai_system_opt_2026.pdf 시험공부 정리 (41쪽, Week8 폴더 자료)

## 이 PDF를 설명한 녹취
- Week8 (2026-10-19) 2교시 08:23 ~ 끝(약 38:39): 프레임워크 3대장/Theano 소개, 컴파일러 4종, 실행 모델 문제, loop 최적화, Graph IR, kernel fusion (슬라이드 p.2-3, 9, 15-21)
- Week9 (2026-10-26) 1교시 00:07 ~ 38:41, 2교시 00:00 ~ 약 19:00: fusion 복습, 그래프 분할(tensor/pipeline/data parallel), XLA, TensorRT, Halide, TVM (슬라이드 p.15-36)
- Week5 (2026-09-28) 43:56-46:17에 컴파일러(TensorRT, XLA)가 "fusion + quantization"을 한다는 짧은 언급이 있으나 슬라이드는 비제시.
- 참고: 자동전사 오인식이 많아 문맥으로 교정함(예: "시아노/시알러" = Theano, "엑셀a/SLA" = XLA, "텐서 rp/텐스 RT" = TensorRT, "TBM" = TVM, "코치" = PyTorch). Week9 2교시 TVM/후반부는 전사가 심하게 깨져 내용 확인이 불가한 구간이 많다.

---

## p.1 표지
- 강의 미다룸.

## p.2 Deep Learning Frameworks (Theano, PyTorch, TensorFlow)
- 슬라이드: 프레임워크 3종 로고.
- 교수님 설명 (Week8 2교시 08:23-09:46): 이 챕터부터는 하드웨어를 이용해 어떻게 최적화하는가를 다룬다. 딥러닝 컴파일러는 여러분이 쓰는 많은 프레임워크 밑에서 돌아간다(빨라야 하므로). 프레임워크 "딥러닝 3대장"으로 Theano, PyTorch, TensorFlow를 보여주되 "그냥 보여드리는 것"이라 넘어간다고 함.

## p.3 Theano
- 슬라이드: 최초의 딥러닝 프레임워크, Bengio 그룹(Montreal 대학, 2008), Python DSL(심볼릭 그래프), 수학식 최적화, CPU/GPU 지원, 자동 미분, NumPy 통합, 동적 C 코드 생성.
- 교수님 설명 (Week8 2교시 09:46-11:54): Theano는 TensorFlow/PyTorch의 전신으로, 최초로 PyTorch/TF 같은 일을 했다: 한 파일로 CPU와 GPU에 매핑, 수학 라이브러리 이용, 자동 미분(automatic differentiation), C 코드와 GPU 코드 생성. 한 대학원생이 연구실에서 만든 것이라 처음에는 좋았지만 그 학생이 졸업하면 사라지는 연구실 프로젝트의 한계를 언급(10:48-). 논문(SciPy)은 당시엔 대단했지만 지금 보면 작은 규모. (OpenAI Triton도 대학원생이 만든 것에서 출발했다는 사견을 곁들임.)
- 강조: Theano = "전신" 프레임워크 + 자동 미분 + CPU/GPU 코드 생성. 세부 기술 시험 단서는 따로 없음.

## p.4-8 Theano Compilation Process (Canonicalization, Stabilization, Specialization, GPU Transfer, Code Generation)
- 슬라이드: Canonicalization(수식 단순화, 중복/불필요 코드 제거; 예 sqrt(x*x)=x, x-x=0; gradient rewrite가 중복을 만들기 때문에 중요), Stabilization(수치 안정성; log(1+exp(x))에서 x>709면 inf이므로 x로 치환), Specialization(pow(x,2)->sqr(x), slicing->memory aliasing, 최적 GEMM 매핑, element-wise fusion), Moving computation to GPU(GPU op 도입, 복사 루틴 추가), Code Generation(동적 컴파일 Python 모듈, C++/CUDA 구현 연결, dtype별 특수화).
- 강의 미다룸 (녹취에서 이 단계명/예시 설명을 확인할 수 없음).

## p.9 Theano Now
- 슬라이드: 2016경 TF와 대등했으나 대기업 지원 없음, 병렬/멀티GPU/분산 지원 부족, 내장 DL 연산자 부족, TensorBoard 같은 시각화 없음, 현재 공식 유지보수 중단.
- 교수님 설명: Week8 2교시 10:48-11:54에서 연구실 프로젝트라 학생이 졸업하면 없어진다는 취지로 언급한 것이 유사한 맥락이다(슬라이드의 항목을 그대로 읽어주지는 않음).

## p.10-14 PyTorch / TensorFlow / TensorFlow facts / Keras / References so far
- 슬라이드: PyTorch(NumPy처럼 쓰는 GPU 명령형 라이브러리, Tensor/Variable/Module 3단계), TensorFlow(dataflow 추상화, 2015.11.9 출시, 500+ contributors), Keras(고수준 API), 참고 논문(AD survey NeurIPS'18, TF OSDI'16, Theano SciPy'10, TF Eager SysML'19).
- 강의 미다룸 (PyTorch는 Week7/8 1교시에서 별도로 다룸. 4_pytorch 정리본 참조).

## p.15 Deep Learning Compilers (TensorFlow XLA, TensorRT, TVM, Glow)
- 슬라이드: 컴파일러 4종 로고.
- 교수님 설명 (Week8 2교시 11:54-14:44; Week9 1교시 09:01-10:35): 딥러닝 컴파일러로 (1) Google의 XLA(TensorFlow의 low-level 컴파일러, 지금은 JAX와 함께), (2) NVIDIA TensorRT(런타임 + 컴파일러), (3) TVM(연구 레벨에서 많이 쓰임; 만든 사람의 스타트업이 지금은 NVIDIA 쪽으로 흡수), (4) Glow(Meta/Facebook, 오래돼 이제 잘 안 쓰는 것 같다고 평가)를 소개. 이 넷은 다른 회사가 다르게 만들었지만 "기본적으로 다 똑같은 일을 한다": 첫째 Python 간섭을 줄이기 위한 kernel fusion(operator fusion), 둘째 quantization. 양자화는 PTQ에서 본 것처럼 calibration 데이터셋으로 각 노드/텐서 값의 분포를 뽑아 최적 scale factor/bias(zero-point)를 구해 저장하고, 실제 입력 때 이를 사용하는 것을 컴파일러가 자동으로 해준다. TensorRT는 FP 모델을 받아 kernel fusion을 하고 필요하면 양자화까지 수행한다. 이런 컴파일러 툴체인이 IR(중간표현)로 그래프를 저장한다(Week9 09:01).
- 강조/시험 단서: "DL 컴파일러의 공통 임무 = (1) fusion으로 Python/전송 오버헤드 감소, (2) quantization" (Week8 12:39-14:44에서 명시).

## p.16 Deep Learning Execution Model
- 슬라이드: 프레임워크는 operator를 한 번에 하나씩 실행(구현 선택은 최적화 가능). 문제: Interpreted execution(느림), 데이터를 여러 번 scan(큰 메모리 전송, 느림), 최적화된 operator 구현이 필요(새 op 만들기 어렵고, 새 하드웨어 타깃도 어려움).
- 교수님 설명 (Week8 2교시 14:44-20:44; Week9 1교시 14:39-22:12): 딥러닝 실행을 빠르게 하려면 "그래프를 만들고, 각 노드가 빨리 돌고, 노드와 노드 사이의 쉬는 시간이 없어야" 한다. 문제 1, Interpreted execution: Python은 스크립트 언어라 컴파일을 하지 않아 각 명령어를 그때그때 분석하고(add인지, 입력 타입이 정수/실수인지, 크기는 얼마인지 타입 체크) 오래 걸린다. 해결은 컴파일. 문제 2, Multiple scan of data: operator를 GPU에서 돌릴 때 CPU 쪽 DRAM에서 데이터를 GPU의 HBM으로 가져와 돌리고, 결과를 다시 DRAM으로 꺼냈다가 다음 operator에서 또 가져가므로 불필요한 데이터 전송이 반복된다. 과거엔 GPU가 느려서 괜찮았지만 GPU 코어 수는 늘어도 PCIe 5.0/NVLink 대역폭은 시그널 무결성 때문에 크게 못 늘어서 전송이 병목이다. 모델 weight뿐 아니라 KV cache도 커져서 더 심하다. 해결은 두 operator를 합쳐 하나의 큰 커널로 만들면 사이의 데이터 전송이 사라진다(= fusion). 문제 3, 최적화된 operator 구현 필요: operator 자체도 하드웨어에 맞게 최적화해야 하며 CPU/GPU/새 NPU마다 매핑이 달라서 사람이 직접 하면 머리가 터지므로 컴파일러가 해준다. 정리: "데이터 전송 줄이기, operator 최적화, interpretation 제거(Python 제어 오버헤드 제거)" 세 가지 생각으로 만들어진 것이 DL 컴파일러.
- 강조/시험 단서: 3가지 문제(interpreted 실행, 중복 데이터 scan/전송, operator 구현 부담)와 각각의 해법(컴파일, fusion, operator 최적화)을 대응시킬 것. (Week9 1교시 16:26에서 kernel launch overhead도 fusion으로 감소한다고 추가.)

## p.17 HW Considerations for Deep Learning (이기종 HW, Memory hierarchy, Parallel compute primitives)
- 슬라이드: 하드웨어마다 다른 최적화, 복잡한 메모리 계층 스케줄링 공간, 스레드/SIMD/Tensor Core 같은 병렬 primitive.
- 교수님 설명 (Week8 2교시 21:54-22:28, 26:13-27:08): CPU/GPU/새 업데이트 하드웨어에 어떻게 매핑해야 할지 고민해야 한다. 연산 코어는 빠르지만 메모리 접근이 느려서 중간에 작고 빠른 메모리를 두어 데이터를 넣고 빨리 쓰는 최적화를 하고, 이런 것들을 사람이 직접 할 수 없으므로 auto-tuning을 해주는 최적화 소프트웨어(DL 컴파일러)가 필요하다. (하드웨어 항목 개별 설명은 없음.)

## p.18 Operation Implementation Challenges (Loop order and tiling, Memory layout 등)
- 슬라이드: loop order/tiling, memory layout, 다른 연산과의 관계, 메모리 계층/특수 HW와의 관계. TVM 논문의 matmul schedule 변환 예.
- 교수님 설명 (Week8 2교시 20:54-28:21): 하나의 operator는 결국 C += A*B (MAC)를 enormously 많이 하는 nested loop다. 해야 할 연산 수는 정해져 있지만 연산 순서를 바꾸면 더 빠르거나 느려진다. 최적화 기법: (1) loop reordering(순서 바꾸기), (2) loop split(for문 하나를 둘로 쪼갬), (3) loop tiling(작은 타일을 만들고 타일을 여러 번 도는 형태 = split의 한 형태). 예: 16번을 4x4로 쪼개면 x가 x_out, x_in으로 나뉘고 곱하면 16으로 같지만 순서가 달라져 메모리 활용이 달라진다. (4) memory layout: tensor 형태를 하드웨어에 맞게 바꿈. GPU 일반 코어와 Tensor Core가 한 번에 처리하는 tensor 모양이 달라서 Tensor Core에 맞게 layout을 잡아야 한다. 앞 operator 출력 형태와 다음 operator 입력 형태가 다르면 reshape가 들어가는데 reshape는 이름은 간단하지만 메모리를 모두 복사해 인덱스를 바꿔 다시 저장하는 것이라 오래 걸린다. (5) 메모리 계층(작고 빠른 메모리) 활용.
- 강조/시험 단서: loop reorder / split / tiling / memory layout 이름과 의미를 구분. "연산 수는 같고 순서와 메모리 접근만 바뀐다."

## p.19-20 Compiler's Perspective / Computation Graph as IR
- 슬라이드: 컴파일러 관점(그림), 계산 그래프를 IR로 사용(그림).
- 교수님 설명 (Week8 2교시 28:21-31:25; Week9 1교시 09:01-10:35): IR(Intermediate Representation)은 "컴파일러 안의 어셈블리"로서, 어떤 instruction/operator를 지원하는지, 의존성(input/output)을 저장하는 내부 표현이다. 하이레벨 프레임워크(TF는 그래프를 직접 만들고 PyTorch는 트레이싱으로 불완전한 그래프를 만듦)가 만든 모델을 IR 그래프로 바꾸고, 이를 기반으로 다양한 하드웨어에 맞는 코드를 만든다. 그래프 예: Conv2D -> ReLU -> Conv2D 같이 각 노드가 operator이고 의존성이 엣지다. Conv는 data와 weight를 받고 ReLU는 weight가 없다. (이 그래프는 사실 프로그램의 instruction graph와 같은 것이라 함.)
- 강조: IR의 정의("컴파일러 내부의 어셈블리 같은 표현")와 그래프 노드=operator, 엣지=의존성/데이터.

## p.21 IR Approaches (Computation graph vs Tensor loop algebra vs 둘 다)
- 슬라이드: (1) Computation Graph 기반(XLA, TensorRT): DAG 최적화(operator fusion, no-op elimination), 기존 tensor operation 다수 포함. (2) Tensor Loop Algebra(Halide DSL, Tensor Comprehensions): low-level DAG 최적화(loop order, tiling, memory layout across operators), 새 operator 커스터마이즈 지원. (3) 둘 다: TVM.
- 교수님 설명 (Week8 2교시 31:25-38:30; Week9 1교시 00:07-09:01): 그래프에 두 종류 최적화: (a) 각 그래프 노드를 빠르게(operator 최적화), (b) 노드 사이의 간격 줄이기. 노드 간 간격은 "엣지"에 표현된다. Conv2D 다음 ReLU를 실행하면 GPU에서 이어 실행할 수 있을 것 같지만 그래프에 엣지가 있다는 것은 출력 데이터를 CPU 쪽으로 보냈다가 다시 가져와 실행하고(커널 각각 launch) Python이 "다음 operator 돌릴까 말까"를 결정한다는 뜻이다. 이 엣지를 없애려면 Conv와 ReLU를 합쳐 하나의 fused 노드로 만들면 엣지가 노드 안에 캡처되어 GPU 안에서 끝나고 Python 호출도 한 번이면 된다 = kernel fusion. Fusion 구현 절차(Week8 2교시 34:21-38:30, Week9 1교시 00:07-03:01): (1) 컴파일러가 fusion 가능한 패턴을 미리 정의(알려져 있음), (2) 그래프를 탐색해 패턴 탐지, (3) 두 노드를 포함하는 새 fused 노드(Conv+ReLU) 생성, (4) 외부에서 오는 입력/출력 연결을 새 노드로 재연결, (5) 원래 노드들과의 연결을 끊고 원래 노드를 삭제. 그리고 fused 노드를 실행할 새 GPU 커널이 필요하다(새로 생성하거나 미리 만들어 둘 수 있음). 새 operator를 마음대로 만들 수는 없다: 커널을 만들어야 하고 효율적이지 않으면 안 하느니만 못하다. 이 fusion은 TensorRT, XLA, torch.compile 모두 한다. FlashAttention도 같은 맥락(attention block의 많은 연산을 최대한 붙여 최적화한 하나의 큰 덩어리). 또 fusion의 반대로 쪼개는 것도 있다: 하나의 큰 operator를 두 GPU에서 돌리려고 쪼개면 tensor parallelism, 레이어별로 GPU 0/1에 나누고 파이프로 흘리면 pipeline parallelism, 배치를 나누면 data parallelism. 구현은 그래프를 조작하는 것이다: operator를 복사하고 weight를 반씩 나눠 넣고 입력을 나눠 보내고 결과를 gather(concat/add) 노드로 합치는 식이며, 이론상 30ms가 15ms로 줄 수 있으나 통신 오버헤드 때문에 정확히 1/2은 아니다(Week9 1교시 03:01-09:01). DeepSpeed 사례도 언급. ("그래서 ML 시스템 논문 상당수가 그래프 처리를 한다.")
- 강조/시험 단서: Fusion 5단계(패턴 정의, 탐색, fused 노드 생성, 연결 수정, 원래 노드 제거) + 새 커널 필요. 교수님이 직접 "알면 좋겠다/이해하면 훨씬 좋다"고 강조(Week8 끝). 시험에서 "엣지 = 데이터 전송 + 커널 launch/Python 개입"이라는 해석이 핵심.
- 참고: Week9 1교시 03:01-09:01의 parallelism 설명은 이 PDF에 대응 슬라이드가 없다(간접 연결).

## p.22 TensorFlow XLA Compiler (HLO, 최적화 목록)
- 슬라이드: "Accelerated Linear Algebra". XLA HLO(High Level Operations) = tensor 연산용 IR(Map, Broadcast, Reduce, Convolution 등 low-level tensor primitive). 최적화된 실행 binary 생성: kernel fusion(redundant memory access 제거), data layout 최적화, op dispatch overhead 최소화, loop unrolling/vectorization. 현재 TF 위주 지원.
- 교수님 설명 (Week9 1교시 10:35-24:21): XLA는 Google의 컴파일러(지금은 JAX로 TPU를 쓰고 PyTorch와도 연결 가능). (Jeff Dean 발표 슬라이드 인용: "컴파일했더니 빨라졌다".) 구조: 모델을 HLO(High Level Operation)라는 IR로 만들고, 각 operator는 tensor primitive(conv, reduce, broadcast, map 등)이며, 최적화된 실행 binary를 만든다. 교수님 평: 컴파일러(GCC)와 똑같다. 최적화 항목: (1) redundant memory access 감소(operator마다 데이터를 DRAM으로 내렸다가 다시 가져오는 것 = fusion), (2) data layout 최적화: TPU와 GPU가 잘 돌리는 tensor 형태가 다르고 Tensor Core가 좋아하는 형태도 있으므로 하드웨어에 맞춘다. 그래프 전체를 알고 앞 노드의 출력 shape/layout을 뒤 노드가 받기 좋은 형태로 미리 맞춰 쓰면 중간 변환이 사라진다. (3) dispatch overhead 최소화 = kernel launch overhead를 줄이는 최고의 방법이 커널 수를 줄이는 것(fusion; 10개를 합치면 launch 10번이 1번). 또한 operator 자체도 빠르게 해야 하고 입력 shape(예: LLM prompt의 sequence length가 매번 다름)에 따라 최적 커널이 달라서 profiler/자동 선택이 필요하다. 예시 효과 그림: 전체 시간이 kernel fusion으로 줄고, operator 개별 최적화로 더 줄어든다. 최후 수단으로 정확도를 희생(FP -> 양자화 INT)할 수 있다. "fusion까지는 정확도가 완전히 같다(같은 연산을 빠르게 할 뿐). 양자화부터는 정확도가 달라질 수 있다."
- 강조/시험 단서: XLA 키워드 = HLO IR, fusion, layout 최적화, dispatch overhead 최소화. "fusion은 정확도 무손실, quantization은 정확도 희생 가능"이 교수님이 명시한 구분.

## p.23 TensorFlow XLA Compiler (JIT / AOT)
- 슬라이드: JIT(런타임에 낮은 오버헤드 컴파일, 서버/모바일 모두), 모바일은 AOT 지원(모델을 실행파일로 변환, ARM/x86 등).
- 교수님 설명 (Week9 1교시 24:21-27:00): XLA는 JIT 컴파일을 지원한다(PyTorch 2.0 때 한 것처럼 바로 컴파일해 바로 돌림). AOT(Ahead-of-Time)도 지원: PyTorch 2.0의 AOTAutograd처럼 실제 돌리기 전에 미리 컴파일해 네이티브로 빠르게 돌린다. 모바일에서의 AOT는 XLA만의 장점이 아니다: AOT 컴파일은 XLA에서 나온 것이 아니라 느리고 전력을 많이 쓰던 Android의 속도 개선을 위해 개발된 것(앱을 받아 그 하드웨어용 코드로 미리 컴파일해 두는 방식). XLA도 이를 지원한다.
- 강조: JIT = 실행 시점 컴파일, AOT = 실행 전 미리 컴파일. 모바일에서 AOT 유리.

## p.24 TensorFlow XLA Compiler (다중 플랫폼 지원)
- 슬라이드: LLVM for CPUs, LLVM:NVPTX for CUDA, OpenCL/StreamExecutor 등 다양한 타깃 지원 그림.
- 교수님 설명 (Week9 1교시 27:00-31:33): XLA는 low-level optimizer를 통해 CPU, NVIDIA GPU(CUDA), OpenCL 등 다양한 하드웨어를 지원한다. OpenCL과 CUDA는 거의 쌍둥이(키워드와 명령어만 약간 다름)인데 CUDA는 NVIDIA 전용이고 OpenCL은 개방 규약이라 AMD GPU, 모바일, CPU, 새 NPU 등 다양한 하드웨어에서 쓸 수 있다. 같은 NVIDIA GPU에서는 CUDA가 OpenCL보다 훨씬 빠르다(NVIDIA의 최적화 때문). 새 하드웨어에서는 OpenCL을 쓰기도 한다. AMD는 CUDA 코드를 변환해 주는 HIP(ROCm에서 사용)를 만들었다. (Qualcomm 이야기 등 잡담 포함.)
- 강조: LLVM이 CPU 및 CUDA(NVPTX) 백엔드 코드생성에 쓰인다는 구조는 슬라이드 그림 중심. 교수님 설명은 CUDA vs OpenCL 차이에 초점.

## p.25 NVIDIA TensorRT (weight quantization, kernel fusion: vertical/horizontal)
- 슬라이드: NVIDIA의 DNN 최적 실행 플랫폼. Weight quantization 지원, kernel fusion 지원(vertical and horizontal).
- 교수님 설명 (Week9 1교시 32:17-38:41, 2교시 00:00-00:50): TensorRT도 XLA와 똑같은 일을 하되 NVIDIA 플랫폼용이다. 작은 커널들을 합쳐 큰 덩어리로 만든다. Vertical fusion = 순차적으로 이어진 연산(예: Conv -> Bias -> ReLU)을 하나로 합치는 것, Horizontal fusion = 동시에 돌 수 있는(서로 의존성 없는) 같은 종류의 연산을 수평으로 합치는 것. 예시에서는 커널 launch를 9번 해야 하던 것이 한 번 launch/데이터 한 번 전달로 끝난다. TensorRT는 "런타임"이라 컴파일이 오래 걸리면 안 되므로(XLA/TVM 등은 컴파일에 수 시간~수 일이 걸리기도 했음) 간단한 fusion(vertical/horizontal)만 한다. NVIDIA는 CUDA 라이브러리가 좋고 nvcc가 CUDA 코드 최적화를 이미 잘 해서 개별 operator 최적화는 많이 하지 않는다. GPU는 코어가 매우 많아서 operator가 작으면 GPU를 쓸 정당성이 부족하므로 작은 커널들을 긁어모아 큰 커널로 만들어 GPU를 충분히 쓰게 한다. 예(Inception 구조): Max-pool 뒤 분기들은 입력 shape이 달라(max pooling으로 크기가 1/4) 동시에 돌 수는 있어도 합칠 수는 없다(커널이 달라야 함). 이런 식으로 무리해서 fusion하면 오버헤드가 커져 안 하느니만 못하다. 양자화는 TensorRT가 calibration dataset으로 수행한다. LLM 서빙에도 TensorRT-LLM을 많이 쓰고 자율주행 시스템 등 전력 효율이 중요한 곳에서 많이 쓴다(2교시 00:00).
- 강조/시험 단서: vertical vs horizontal fusion 정의 구분(순차 vs 병렬 동종). TensorRT = 런타임이라 간단한 fusion + calibration 기반 quantization. Inception 예에서 "shape이 다르면 fusion 불가".

## p.26 Halide: a Language & Compiler for Image Processing
- 슬라이드: 알고리즘과 스케줄 분리(Algorithm = what is computed, 사용자가 제공; Schedule = where & when it's computed, 프레임워크가 최적 스케줄 탐색, auto-tuner가 split/vectorize 등). 파이프라인 구성 쉬움, 모듈성, 수동/자동 최적화(fusion, tiling, parallelism, vectorization), 컴파일러가 빠른 코드 생성.
- 교수님 설명 (Week9 2교시 00:50-05:18): Halide는 이미지 프로세싱(ISP)에서 유명한 언어다. DL 컴파일러 쪽에서 꼭 알아야 하는 것은 아니지만 알면 좋다. Google Pixel 폰의 카메라(손떨림/노이즈 처리, 줌, RAW 데이터 처리)를 소프트웨어로 구현할 때 Halide 언어로 이미지 처리 프로그램을 짜서 빠르게 수행했다는 사례. 이미지가 2D 데이터이므로 이미지 프로세싱 최적화는 DL 처리 최적화와 연결되며, DL 컴파일러가 DL operator를 Halide 형태로 바꿔 주면 뒤는 Halide 컴파일러가 최적화한다. 슬라이드는 일부 스킵하고 구두로만 설명함("더 이상 보지 않을 것").
- 강조: "알고리즘(what)과 스케줄(where/when) 분리"는 TVM의 기본 아이디어(p.32)로 이어짐.

## p.27-28 Halide Compiler / Halide DSL
- 슬라이드: Halide 컴파일러 그림, Halide DSL(함수형 언어; 장점: multi-thread/CUDA/OpenCL보다 훨씬 간단; 단점: 고성능에는 여전히 도메인 지식 필요, 딥러닝용으로 설계되지 않음, TC/TVM이 사용하지만 Halide 고유 한계 존재).
- 교수님 설명 (Week9 2교시 00:50-05:18): 위 p.26 설명과 합쳐서만 언급(슬라이드를 넘기며 구두 설명). 슬라이드의 장단점 항목을 교수님이 따로 읽어주지는 않음.

## p.29 TVM (System overview of TVM stack)
- 슬라이드: TVM 스택 시스템 개요 그림.
- 교수님 설명 (Week9 2교시 05:18-08:13): TVM은 워싱턴 대학에서 만든 리서치 레벨 DL 컴파일러다. XLA보다 훨씬 간단하고 오픈소스라 DL 컴파일러가 없는 회사(Amazon 등)가 많이 썼다. 만든 팀이 이제는 NVIDIA에 흡수되어 FlashInfer 같은 attention 커널 프레임워크 쪽에서 쓰이는 것으로 설명. TVM은 PyTorch 모델을 가져와 Halide 스타일의 TVM 프로그램 형태로 만들면 뒤는 TVM 컴파일러가 코드를 잘 만든다. 지난주에 한 PyTorch 2.0과 같은 개념이다: PyTorch 2.0이 모델을 트레이싱한 뒤 Inductor가 OpenAI Triton 언어 형태로 코드를 생성하고 Triton이 실제 코드를 만드는 것처럼, TVM도 앞단에서 모델이 들어오면 Halide 같은 언어 형태로 만들고 뒤를 최적화한다. 지금은 중간 언어가 하나 있는 셈이다(언제 바뀔지 모름).

## p.30-31 Compilation Challenges (1), (2)
- 슬라이드: 컴파일 도전 과제(그림 슬라이드; 텍스트 추출 불가).
- 강의 미다룸 (구두로 해당 슬라이드를 읽은 흔적이 녹취에 없음).

## p.32 TVM: Halide 언어 채택, 알고리즘/스케줄 분리, Tensor Expression Language
- 슬라이드: Halide 언어를 차용한 TVM IR 설계, 알고리즘과 스케줄 분리, Tensor Expression Language 사용.
- 교수님 설명 (Week9 2교시 05:18-08:13): p.29 설명에서 "Halide 형태로 만들어 최적화"로 함께 설명됨.

## p.33 TVM Scheduling Optimization: Example (벡터 덧셈의 split/reorder/bind)
- 슬라이드: C = tvm.compute(...A[i]+B[i]); s[C].split(axis, factor=32); s[C].reorder(xi, xo); bind(xo, blockIdx.x), bind(xi, threadIdx.x). 원본 loop -> split된 2중 loop -> reorder된 loop -> GPU 스레드 매핑 코드.
- 교수님 설명 (Week9 2교시 08:13-11:40): 벡터 덧셈을 주고 schedule을 만들라고 하면 간단한 for문이 생긴다. 실제 operator 최적화는 "하는 일은 같고 순서만 바꿔 메모리를 잘 쓰게 하는 것"이다. split(for문을 둘로 쪼갬, 예 x_out/x_in)과 reorder(loop 순서 바꿈)를 적용한다. 총 연산 수는 같지만 실행 속도가 달라진다. 가능한 스케줄 조합이 엄청나게 많아서(탐색 공간이 매우 넓어서) 내 GPU에 최적인 형태를 찾기 어렵고 그래서 auto-tuning이 필요하다. (전사가 깨져 세부 내용은 확인 불가.)
- 강조/시험 단서: split/reorder/bind(병렬 축 매핑)의 의미, 알고리즘은 고정이고 스케줄만 바뀐다는 점, 탐색 공간 폭증 -> auto-tuning.

## p.34 TVM Stack High-level View
- 슬라이드: Graph-level optimization(computational graph 구성/최적화, graph rewriting) -> Tensor-level optimization(tensor expression language, schedule primitive, tuning) -> Compiler-level optimization(backend code generation: GPU는 NVCC, CPU는 LLVM, Mobile은 OpenCL, FPGA VTA는 VTA ISA, NPU 등 custom). 다양한 하드웨어 백엔드.
- 교수님 설명 (Week9 2교시 11:40-14:35): TVM은 하이레벨에서 TF/PyTorch 모델을 가져와(frontend) 그래프를 만들고 GPU, 모바일, NPU 등 여러 하드웨어에서 쓸 수 있다고 설명하면서, 이는 앞서 본 XLA와 똑같은 구조("NVIDIA GPU는 NVCC로, CPU는 LLVM으로")라고 말함. 하이레벨 optimizer(graph) 와 low-level optimizer가 있고, 하이레벨은 graph 수준 변환을 한다. (전사 파손: 세부 단계별 설명은 확인 불가.)

## p.35 TVM Low-level Optimization (Thread cooperation, Tensorization, Latency hiding)
- 슬라이드: HW-aware 최적화(스레드 협력, tensorization, latency hiding; 순차 실행 vs 파이프라인 실행으로 의존성 추적 필요).
- 교수님 설명 (Week9 2교시 14:35-18:57): 전사가 심하게 깨져 거의 확인 불가. "Low-level optimizer가 버퍼 메모리를 다루는 최적화를 한다", 그리고 "결국 여기서 하는 얘기는 제가 한 얘기를 매번 쓰는 것이고 얼마나 잘하느냐가 다르다"(17:23)는 취지의 정리 정도만 판독됨. 슬라이드 항목별 설명은 근거 없음.

## p.36 TVM: Learning-based auto-tuner (AutoTVM)
- 슬라이드: AutoTVM(NeurIPS'18): 학습 기반 통계 비용 모델로 수십억 가지 프로그램 변형의 탐색을 안내하고 workload 간 model transfer로 가속.
- 교수님 설명 (Week9 2교시 14:35-18:57): 프로파일을 한번 돌리고(profile-guided: 데이터셋을 주고 한 번 돌려 얻은 결과로 최적화) 탐색한다는 취지의 말이 있으나(14:35), 전사가 깨져 AutoTVM의 비용 모델 설명인지 확정 불가. 앞서 TVM 설명(p.33)의 "탐색 공간이 너무 넓어 auto-tuning 필요"가 이 슬라이드의 동기에 해당.

## p.37-39 Glow: Graph Lowering Compiler (Facebook) / Example / Details
- 슬라이드: Glow = ML 컴파일러+실행 엔진. 파이프라인: High-level optimizer(그래프 수준, linear algebra 최적화) -> Low-level optimizer(저수준 IR, buffer/memory reuse) -> Accelerator backend(타깃 특화 lowering). 고수준 그래프(static dataflow, matrix layout 변경, operator fusion), 저수준 IR(linear instruction 기반, 버퍼 포인터, instruction scheduling/buffer sharing), Graph lowering(고수준 노드를 primitive 노드로), Profile-guided quantization(그래프 각 edge의 범위를 프로파일 데이터로 추정, 노드 간 scale 변환 제거).
- 강의 미다룸 (Week8 2교시 12:39에서 "페이스북/메타에서 만든 Glow라는 컴파일러가 있는데 오래돼서 안 쓰는 것 같다" 정도로 이름만 언급).

## p.40-41 References / Questions?
- 강의 미다룸.

---

## 핵심 개념 (10개)
1. DL 컴파일러(XLA, TensorRT, TVM, Glow)의 공통 임무: kernel fusion(Python/전송 오버헤드 감소)과 quantization.
2. DL 실행 모델의 3가지 문제: interpreted execution(느림), 중복 데이터 scan/전송(DRAM<->HBM, 메모리 대역폭 병목), 최적 operator 구현 부담.
3. 빠른 실행의 조건: 그래프에서 각 노드를 빠르게(operator 최적화) + 노드 사이(엣지)의 대기/전송/launch 오버헤드 제거(fusion).
4. Loop 최적화: loop reorder(순서 변경), loop split(쪼갬), loop tiling(작은 타일 반복), memory layout 변환. 연산 수는 같고 순서/메모리 접근만 바뀜.
5. IR: 컴파일러 내부의 어셈블리 같은 표현. IR 접근 3종: Computation graph(XLA, TensorRT: operator fusion 등), Tensor loop algebra(Halide, TC: loop order/tiling/layout), 둘 다(TVM).
6. Kernel(operator) fusion 5단계: 패턴 정의 -> 그래프에서 탐색 -> fused 노드 생성 -> 입출력 재연결 -> 원래 노드 삭제(+ fused 커널 필요).
7. XLA: HLO IR, redundant memory access 제거, layout 최적화, dispatch overhead 최소화, JIT/AOT 지원, LLVM(CPU)/NVPTX(CUDA)/OpenCL 백엔드. fusion은 정확도 무손실.
8. TensorRT: 런타임 + 컴파일러, vertical(순차) / horizontal(병렬 동종) fusion, calibration 기반 양자화, 간단한 fusion만 수행; shape이 다르면(예: max-pool 이후 분기) 합칠 수 없음.
9. Halide/TVM: 알고리즘(what)과 스케줄(where/when) 분리; TVM의 schedule primitive(split, reorder, bind); 탐색 공간이 넓어 auto-tuning(AutoTVM) 필요.
10. JIT vs AOT: 실행 시점 컴파일 vs 실행 전 미리 컴파일(모바일 효율, PyTorch의 AOTAutograd도 같은 개념).

## 예상 문제 5개 (정답 포함)
1. Q. 딥러닝 프레임워크가 operator를 한 번에 하나씩 실행할 때 생기는 문제 3가지와 각각의 해결 방향을 쓰라.
   A. (1) Interpreted execution: Python이 매번 명령어 분석과 타입 체크를 해 느림 -> 컴파일. (2) 데이터 중복 scan/전송: 각 operator가 DRAM에서 가져오고 결과를 다시 내려서 대역폭 병목 -> operator fusion으로 사이 전송 제거. (3) 최적화된 operator 구현이 필요(새 op, 새 하드웨어 대응이 어려움) -> 컴파일러가 하드웨어에 맞게 operator를 자동 최적화(auto-tuning 포함).
2. Q. Conv-ReLU 그래프에서 operator fusion이 성능을 높이는 이유와 컴파일러가 수행하는 절차를 설명하라.
   A. 그래프의 Conv->ReLU 엣지는 출력 데이터 전송(메모리 왕복)과 별도 커널 launch, Python 개입을 의미한다. 합쳐 하나의 fused 노드로 만들면 엣지가 노드 안으로 들어가 GPU 안에서 끝나고 launch도 한 번이다. 절차: fusion 가능한 패턴 정의 -> 그래프에서 패턴 탐색 -> fused 노드 생성 -> 외부 입출력 연결을 새 노드로 이전 -> 원래 노드와의 연결 제거 및 삭제. 또한 fused 노드를 실행할 새 GPU 커널(생성 또는 사전 구현)이 필요하다.
3. Q. TensorRT의 vertical fusion과 horizontal fusion을 구분하고, 합칠 수 없는 경우의 예를 들라.
   A. Vertical fusion은 순차적으로 의존하는 연산(예: Conv -> Bias -> ReLU)을 하나로 합치는 것. Horizontal fusion은 서로 의존성이 없이 동시에 돌 수 있는 같은 종류의 연산을 하나로 합치는 것(예: 같은 입력을 받는 여러 레이어를 한 레이어로). 입력 tensor shape이 다르면 합칠 수 없다(예: Inception에서 max-pooling 이후 입력은 1/4로 줄어 있어 같은 입력을 받는 분기라도 같은 커널로 합칠 수 없음).
4. Q. loop split, loop reorder, loop tiling을 각각 설명하고 이들이 연산량을 바꾸는지 답하라.
   A. split은 하나의 for문을 두 개(예: 16 -> 4x4, x_out/x_in)로 쪼개는 것, reorder는 loop 실행 순서를 바꾸는 것, tiling은 작은 타일 loop를 만들고 그것을 여러 번 도는 형태(split의 한 응용)이다. 총 연산 수(MAC)는 같고 순서/메모리 접근 패턴만 달라져 캐시/메모리 계층 활용과 속도가 바뀐다. TVM에서는 split/reorder/bind 등의 schedule primitive로 표현하며, 가능한 조합이 매우 많아 auto-tuning이 필요하다.
5. Q. IR 접근법 세 가지(Computation graph / Tensor loop algebra / 둘 다)를 대표 시스템과 함께 설명하라. 또 Halide와 TVM이 공유하는 핵심 설계 원칙은?
   A. Computation graph 기반(XLA, TensorRT): DAG 수준 최적화(operator fusion, no-op elimination). Tensor loop algebra(Halide DSL, Tensor Comprehensions): loop order, tiling, memory layout 같은 저수준 최적화와 새 operator 커스터마이즈. 둘 다(TVM): 그래프 수준과 tensor/loop 수준을 모두 다룸. 공통 원칙은 알고리즘(무엇을 계산하는가)과 스케줄(어디서/언제 계산하는가)의 분리로, 알고리즘은 사용자가 쓰고 스케줄은 컴파일러/auto-tuner가 탐색한다.
