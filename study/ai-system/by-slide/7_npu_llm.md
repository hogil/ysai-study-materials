# 7 Neural Accelerators & LLM Basics (55쪽) 슬라이드별 정리

PDF: `Week10/7_npu_llm_ai_system_opt_2026.pdf` ("7. Neural Accelerators & LLM Basics", 2026 Fall, Yongjun Park)

## 이 PDF를 설명한 녹취
- **Week11 (2026-11-09) 1교시 26:43~39:14, 2교시 00:00~39:21** : 슬라이드 p.2~p.33 구간을 구두로 설명 (매칭표 기준; 슬라이드 번호는 매칭표의 추정 포함).
- Week10(11-02) 녹취는 이 덱을 쓰지 않았다.
- **강의 미다룸(슬라이드만 요약): p.1, p.15, p.24~28, p.30, p.34~36, p.37~43(Tesla FSD 전부), p.44~55(Decode-only LLM, Prefill/Decode, FlashAttention, vLLM)**. Week11 2교시 39:21에 교수님이 "오늘 여기까지가 시험 범위"라고 하고 끝냈다. 단 p.44~55 내용(prefill/decode, FlashAttention, vLLM)은 4주차·5주차·7주차·11주차 1교시에서 이름이나 개념이 구두로 언급된 적이 있다(매칭표). 11주차 헤더의 "p.1~43" 추정은 Tesla(p.37~43)에 대해 틀리다(녹취 본문에 Tesla 언급은 "테슬라의 NPU도 특색 있다" 한 줄 정도).
- 자동전사 오인식이 매우 많아(예: NPU가 MPU/CPU로, systolic이 시스토리, adder가 에더/레더) 문맥으로 교정했다. 교정이 불확실한 곳은 '추정'.

---

## p.1 표지
- 강의 미다룸.

## p.2 Hardware Acceleration for Neural Networks
- 슬라이드: 가속기 비교. GPU(범용, CUDA 라이브러리, ~0.05 TFLOPS/W), Azure Brainwave/Catapult(FPGA, ~0.3 TFLOPS/W), Nervana(Flexpoint, 개발 중), TPU(TensorFlow 전용 ASIC, 고정 기능, 정수 연산, ~2.3 TOPS/W), Cambricon DianNao(Kirin에 포함, 고정소수점, ~1 TFLOPS/W), Aristotle/Descartes EIE/ESE(FPGA, SW/HW co-design).
- 교수님 설명(Week11 1교시 26:43~29:15, 매칭표상 p.2/p.11 추정): 마지막 강의로 NPU를 본다. 국내 NPU 기업이 많고 투자도 잘 받으며, GPU만으로는 한계가 있어 NVIDIA도 올해 NPU 계열 회사를 인수해 시스템에 쓰는 사례가 나왔다(회사명은 전사 불명확). NPU를 처음 상용으로 만든 것은 화웨이이고 구글 TPU도 유명하다. NPU는 딥러닝 연산 전용 하드웨어이므로 "하드웨어를 생각하지 않고 돌릴 때 어디가 비효율적인지 먼저 알면, 효율적으로 돌릴 하드웨어를 만들 수 있다". 그래서 효율적 딥러닝 연산의 핵심 원리를 본다.
- 강조: 이 슬라이드 표의 수치를 읽어 준 흔적은 녹취에 없음(추정).

## p.3 Core Principles for Efficient DNN Computation
- 슬라이드: 핵심 원칙 = **Locality, Parallelism**. Dataflow = **Output-stationary, Weight-stationary**.
- 교수님 설명(1교시 29:15~35:26): Eyeriss라는 초기 NPU 연구실 자료를 기반으로 한 내용이라고 소개(슬라이드는 가져오지 않았다고 함). **가장 중요한 단어는 "weight stationary"**. "stationary"는 무엇인가를 **고정한다**는 뜻이다. output stationary는 출력을 고정하고 다른 것들을 바꾸는 것, weight stationary는 weight를 고정하고 나머지를 바꾸는 것. 용어를 알면 훨씬 이해가 쉽다. "다음 주에도 필요할 수 있다"고 한 것은 시험을 염두에 둔 말로 보인다(추정).
- 강조: weight stationary 용어와 의미는 반드시 알아야 한다고 반복. 시험 단서.

## p.4 Major Problem: Data Movement Cost
- 슬라이드: 그림 슬라이드(데이터 이동 비용). 
- 교수님 설명(2교시 00:00~05:30): 연산은 레지스터 파일에 데이터가 있으면 1 사이클에 가능하지만 레지스터 파일은 16개짜리 32개 정도로 매우 작아서 항상 데이터를 둘 수 없다. 중간 D램에서 계속 꺼내오면 **약 200 사이클**이 걸리므로 **중간 저장소(버퍼)가 꼭 필요하다**. 딥러닝 연산은 결국 엄청나게 많은 데이터로 MAC(곱해서 누적)을 하는 것이고, 입력/weight는 D램에서 가져오고 결과는 D램에 써야 하는데 이 사이 시간이 너무 오래 걸린다. 그래서 연산기와 D램 사이에 빠른 레지스터 파일이나 버퍼를 둔다.
- 강조: "그게 핵심입니다"라고 직접 강조. 데이터 이동이 병목이라는 논리.

## p.5~6 Let's Exploit Locality! / Temporal/Spatial Reuse in Action
- 슬라이드: **Temporal reuse** = 같은 데이터를 같은 소비자가 시간에 걸쳐 여러 번 사용. **Spatial reuse** = 같은 데이터를 하드웨어의 서로 다른 공간 위치의 여러 소비자가 사용. p.6은 그림.
- 교수님 설명(2교시 00:56~05:30): locality는 데이터를 얼마나 재활용할 수 있는가. temporal은 시간, spatial은 공간. **Temporal reuse**: 한 번 쓴 데이터를 미래에 다시 쓸 것 같으면 빠르고 작은 버퍼에 잡아 두면 D램의 수백 사이클 대신 몇 사이클에 가져온다. **Spatial reuse**: 전통적 캐시의 의미(옆 데이터)가 있지만, **NPU에서 말하는 spatial reuse는 데이터 하나를 꺼내 한 연산기에서 쓰면 주변의 다른 연산기에서도 쓰므로 버퍼에 두고 여러 연산기가 공유**하는 것. weight는 여러 activation과 곱해지므로 많이 쓰이는데, weight를 버퍼/레지스터 파일에 두면 빠르다. 이것이 앞에서 말한 weight stationary와 연결된다. 요즘 LLM은 모델이 너무 커서 D램 밖 SSD까지 내려가기도 한다(KV 캐시 등)는 곁가지 언급.
- 강조: temporal(시간)/spatial(공간) 구분. 정의를 물을 가능성.

## p.7 Dataflow
- 슬라이드: dataflow = DNN 연산의 하드웨어 실행 순서(연산 순서 + 데이터 이동 순서). **loop nest**로 간결하게 표현. `for` = temporal for(시간 순서), `spatial_for` = 병렬 실행. reuse 파라미터 변경 가능. **OS: 보통 GPU, WS: NPU에서 사용 가능**.
- 교수님 설명(2교시 07:40~16:08): GPU는 보통 output stationary로, 각 코어/스레드가 계산할 출력 값을 정해 놓고 그 출력이 끝날 때까지 바꾸지 않은 뒤 저장한다. 사람이 생각하기 쉽고 CUDA 코드를 보통 이렇게 짠다. NPU는 딥러닝에서 가장 많이 쓰는 데이터가 weight이므로 weight를 고정하는 방식을 쓴다. "이 슬라이드(p.8)를 잘 이해하면 거의 끝"이라고 강조.
- 강조: OS=GPU, WS=NPU 대응. 시험 단서.

## p.8 Example (loop order)
- 슬라이드 코드:
  - OS: `for q { for s { OA[q] += IA[q+s] * W[s]; } }` (q가 바깥 루프)
  - WS: `for s { for q { OA[q] += IA[q+s] * W[s]; } }` (s가 바깥 루프)
- 교수님 설명(2교시 08:45~16:08): 출력 OA를 바꾸는 인자는 q, weight를 바꾸는 인자는 s. OS는 q가 **outermost** 루프라서 q가 끝날 때까지 출력이 고정되고 s가 변한다. WS는 weight를 바꾸는 s를 outermost로 올리면 된다. 즉 **stationary로 하고 싶은 데이터를 바꾸는 변수(인덱스)를 가장 바깥 루프로 올린다**. WS에서는 매 사이클 q를 바꾸며 같은 weight에 대해 여러 입력을 곱해 부분합을 계속 업데이트하고, s가 한 바퀴 돌면 그 weight는 다 쓴 것이므로 버린다. 사람 입장에서는 출력이 부분적으로 조금씩 업데이트되어 부자연스럽지만, 코드의 루프 순서만 바꿔도 메모리 접근 패턴이 바뀌므로 NPU 구조에 맞게 매핑하는 것이 NPU 활용법이다. "loop reorder, split(tiling) 같은 커널 최적화"가 이런 것이라고 연결(OPT/DLC 주차와).
- 강조: "이게 오늘 가장 중요한 것 중 하나". 루프 순서 바꿔 OS<->WS 변환하는 예제는 출제 후보.

## p.9~10 Output Stationary / Weight Stationary Dataflow (그림)
- 슬라이드: conv의 입력(H x W x C), weight(R x S x C x K), 출력(P x Q x K) 그림에서 OS는 한 출력 값을 완성할 때까지 고정, WS는 weight를 고정하고 입력을 이동(Move).
- 교수님 설명(1교시 35:26~39:14, 2교시 05:30~07:40, 16:08~18:24): OS는 사람이 생각하는 방식(출력 하나를 곱하고 더해 완성한 뒤 다음 출력으로)이고 GPU도 그에 맞게 만들어졌다. WS는 weight를 어딘가(버퍼)에 가져다 놓고 그것을 쓰는 모든 계산을 거기서 한다. 한 weight는 여러 출력에 기여하므로, 결과 C는 **부분합이 여러 번 업데이트되다 마지막에 한꺼번에 완성**된다. weight를 한 번 가져오면 최대한 오래, 다른 곳으로 보내지 않고 쓰고 버린다. OS/WS 차이: 출력이 가만히 있고 weight·입력이 움직이는 것 vs weight가 가만히 있고 입력·출력이 움직이는 것. 하드웨어 진화로 연결: CPU(사람의 순차 사고) -> GPU(병렬로 틀을 바꿈) -> NPU(딥러닝은 weight가 가장 중요하니 weight 중심으로 한 번 더 바꿈).
- 강조: OS vs WS 정리는 시험 단서(직접 "이해하라"고 반복).

## p.11 DNN Accelerators
- 슬라이드: 핵심 연산의 하드웨어 구현. 비효율의 근원 = Control, FU, Mem. 최적화 대상 = **Instruction decoding logic, Datapath, Memory system**. 예: Google TPU.
- 교수님 설명(2교시 18:24~22:00): 딥러닝 전용으로 만들 것이니 무엇이 비어 있는지 보고 세 가지를 최적화한다: 명령어 디코딩 로직, 데이터패스, 메모리 시스템. 이것도 뒤로 가기 전에 알 수 있다고 함.
- 강조: 세 축 암기.

## p.12 Source of Inefficiency in CPUs
- 슬라이드: "Understanding Sources of Inefficiency in General-Purpose Chips, ISCA'2020" 그림. 강의에서는 이 쪽을 별도 언급하지 않음(내용상 위 p.11~13 설명과 연결, 추정).

## p.13~14 Inst. Decoding Logic Optimization
- 슬라이드: **coarse-grained, domain-specific 명령어**, 핵심은 데이터 이동과 연산. TPU ISA, NVDLA ISA(p.13). p.14 **Gemmini ISA**: 데이터 이동 `mvin`(L2/DRAM -> scratchpad), `mvout`(scratchpad -> L2/DRAM). 연산 `matmul.preload`(WS를 위한 weight preload), `matmul.compute.preloaded`, `matmul.compute.accumulated`. 설정 `config_ex`, `config_mvin`, `config_mout`, `flush`(TLB).
- 교수님 설명(2교시 19:28~22:00): CPU는 어떤 명령을 수행할지 판단하는 데 많은 트랜지스터와 전력을 쓴다. NPU는 컨볼루션/행렬곱, element-wise 함수, 데이터 load/store 등 **5개 안팎의 명령어**만 있으면 되므로 제어 로직이 간단해지고 **전력을 연산에 집중**할 수 있다. TPU도 NVDLA도 명령어가 대략 5개 정도라고 언급.
- 강조: "명령어 수 최소화로 제어 하드웨어를 줄인다".
- Gemmini 세부 명령어는 녹취에 언급 없음(강의 미다룸, 슬라이드만).

## p.15 Operation fusion (Inst. Decoding)
- 슬라이드: 여러 연산자를 하나로 합침. SW 최적화에서도 흔함. 예: **CRP (convolution-relu-pooling)**. TVM 논문 그림.
- 강의 미다룸(이 쪽 설명 없음). Fusion 자체는 8~9주차 DLC에서 다뤘다.

## p.16 Datapath Optimization 1: Spatial-K
- 슬라이드: 누적(accumulation) 차원(conv의 R,S,C 등)에 적용. Type 1 **Adder Tree**(NVDLA, DianNao, 폭 8~64). Type 2 **Systolic Accumulation**(TPU, Gemmini, 폭 8~256).
- 교수님 설명(2교시 22:00~29:19): NPU는 결국 MAC 연산을 벌크로 수행한다. **Adder tree**는 곱셈을 여러 개 동시에 한 뒤 트리 형태로 한 번에 더해 **한 사이클**에 곱-합 여러 개를 끝낸다. **Systolic accumulation**은 사이클마다 계산해서 부분합을 다음으로 넘기는 방식으로, 첫 결과까지는 여러 사이클(파이프라인 지연)이 걸리지만 이후 **매 사이클 새 값이 나온다**(파이프라인). 프로그래밍은 어렵지만 정해진 타이밍으로 데이터를 넣으면 된다. 회사 성향: **NVIDIA는 하드웨어를 계속 최적화해 프로그램을 쉽게 하는 쪽(adder tree)**, **구글은 하드웨어를 규칙적·범용적으로 만들고 소프트웨어 매핑으로 성능을 맞추는 쪽(systolic)**.
- 강조: adder tree vs systolic 비교는 시험 후보. 교수님도 "중요하다"고 강조하며 시간을 오래 씀.

## p.17 Datapath Optimization 2: Spatial-N
- 슬라이드: 비누적 차원에 적용. Type 1 **Direct-wiring multicast**(NVDLA, DianNao, 폭 8~16). Type 2 **Systolic multicast**(TPU, Gemmini, 폭 8~256).
- 교수님 설명(2교시 29:19~34:54): weight 하나가 여러 출력에 걸쳐 있으므로 하나를 들여와 여러 연산기에 어떻게 쓰느냐가 spatial-N. NVIDIA는 **전선을 많이 연결해** weight 하나를 여러 연산기에 한 번에 뿌린다(소프트웨어 매핑은 쉬우나 **scalability가 떨어짐**: adder tree 크기와 wire 길이가 커지면 느려지므로 일정 크기 이상 못 키움). TPU는 weight를 연산 유닛에 고정해 두고 입력이 사이클마다 지나가게 하며(WS) 짧은 연결만 쓰므로 **scalability가 좋고 키우기 쉽지만 프로그래밍이 어렵다**. 두 구조를 합친 형태가 **systolic array**이고, NPU 회사들은 둘을 섞은 혼종도 많이 만든다.
- 강조: 두 방식의 장단점(프로그래밍 난이도 vs scalability).

## p.18 TPU & NVDLA
- 슬라이드: TPU = Systolic accumulation + Systolic multicast. NVDLA = Adder-tree accumulation + Direct-wiring multicast.
- 강의: 위 p.16~17 설명과 함께 다뤄짐. (2교시 22:00~35:43)
- 강조: 이 쪽은 위 두 쪽의 요약표이므로 암기 후보.

## p.19 Memory Optimization
- 슬라이드: 짧게 쓰이는 중간 결과를 바로 소비(예: adder tree의 partial sum). 데이터 저장 크기와 대역폭을 용도별로(전용 weight, input, output 버퍼). 데이터 전달 네트워크를 용도에 맞게(예: **double-buffering**). TPU/NVDLA 그림.
- 교수님 설명(2교시 35:43~39:21): TPU 칩 그림에서 **연산 유닛(systolic array)은 의외로 작은 면적**이고, 파란색 부분이 대부분 **메모리**다. weight를 넣는 버퍼(WS라 D램에서 가져와 다 쓸 때까지 보관 후 버림), activation을 계속 주는 unified buffer, 누적 중인 출력을 모으는 accumulator buffer. 이 세 버퍼가 합쳐져 있기도 하고 분리되기도 한다. **"어레이가 중요해 보이지만 주변의 작지만 빠른 메모리가 더 중요하다"**. 칩을 볼 때는 면적(돈)이 어디에 쓰였는지 보라. NVDLA도 buffer가 많고 Tesla NPU도 특색이 있다고 한마디 언급.
- 강조: 직접 "진짜 열심히 봐야 한다 / 버퍼가 제일 중요"라고 함. 시험 단서.

## p.20 Putting it Together: Tensor Processing Unit
- 슬라이드: TPU = 명령어(coarse-grained 행렬곱/read/write) + Datapath(Spatial-K systolic accumulation, Spatial-N systolic multicast, 다중 사이클·레지스터, 확장성 좋음) + Memory(custom systolic registers, 전용 accumulation/weight 버퍼, double-buffered, **weight-stationary**).
- 교수님 설명(2교시 35:43~39:21): 위 세 가지 최적화(명령어, 데이터패스, 메모리)를 합치면 TPU가 된다는 정리. TPU v2, v3가 나온 뒤 최근 TPU(Ironwood 등)가 있고 Meta가 쓴다는 소식을 곁들임.
- 강조: 세 축 + TPU의 구성 요약.

## p.21~23 Mapping DNNs to HW
- 슬라이드: DNN mapping problem(HW 제약). mapping space = **loop ordering, loop bound, spatial choice**. 질문 예: systolic array가 너무 작으면? weight buffer가 너무 작으면? 다른 공유 버퍼가 있으면? 매핑 = blocking/tiling/compiling. p.23: loop ordering(어느 인덱스가 안쪽/바깥쪽), loop bounds(각 루프의 N,K,M), spatial choice(어느 루프를 spatial/temporal로, data/model parallelism).
- 교수님 설명: 위 p.8 설명에서 "루프 순서·split·tiling을 바꿔 하드웨어에 맞추는 것이 커널 최적화"라고 한 것이 이 내용과 연결되나(2교시 07:40~16:08, 매칭표 p.21~23), p.21~23 슬라이드를 직접 읽어 준 것은 확실하지 않다(추정).
- 강조: mapping space 3요소.

## p.24 Performance Tuning
- 슬라이드: 매핑은 최적화 문제. 주어진 DNN 차원(N,H,W,C,R,S,K, stride, padding)과 HW 사양(dataflow, memory hierarchy)에서 latency/energy를 최소화하는 loop nest를 찾는다. 접근: exhaustive search, random search, learning-based.
- 강의 미다룸.

## p.25~26 Example: FlexFlow(SysML'18), TVM(NeurIPS'18)
- 슬라이드: FlexFlow는 MCMC 탐색으로 병렬화 전략 공간을 탐색하고 실행 시뮬레이터로 평가. TVM은 통계적 cost model을 학습해 수십억 개 프로그램 후보 탐색을 유도하고 model transfer로 가속.
- 강의 미다룸(이 쪽 단위로는). TVM의 AutoTVM/탐색은 9주차 DLC에서 설명.

## p.27~28 Neural Architecture Search (NAS)
- 슬라이드: 수동 아키텍처 설계는 번거롭다(레이어 수, 연결, 종류 등 많은 하이퍼파라미터). NAS는 더 많은 계산을 대가로 최적 구조를 자동 탐색. FBNet(hardware-aware, differentiable NAS) 그림: 검색 공간에서 구조를 뽑고 성능 추정을 반환.
- 강의 미다룸.

## p.29 TPU Architecture (v1)
- 슬라이드: Matrix Unit = **65,536(256x256) 8-bit MAC(정수)**, 700 MHz, 피크 **92 TOPS**(65,536 x 2 x 700M). GPU 대비 >25배 MAC, CPU 대비 >100배 MAC. **24 MiB on-chip Unified Buffer**(activation 메모리, GPU 대비 3.5배 on-chip 메모리). DDR3 2채널(2133MHz), 8 GiB off-chip weight DRAM.
- 교수님 설명(2교시 35:43~39:21): 위 p.19 설명(연산기보다 버퍼가 중요, unified buffer/weight buffer/accumulator)과 함께 TPU 구조 그림으로 다뤘으나 수치를 읽은 흔적은 없다. 매칭표상 p.19~20, p.29 연결.
- 강조: 수치(256x256, 8bit, 24 MiB, 92 TOPS 계산식)는 강의에서 직접 강조되지 않았지만 슬라이드상 계산 문제 후보.

## p.30 TPU Performance (v1)
- 슬라이드: 성능 그래프(그림). 강의 미다룸.

## p.31~32 TPU v2, v3 / pod
- 슬라이드: **v2**: core당 HBM 8GiB, core당 1 MXU, 45 TFLOPS/chip, pod 최대 512 core / 4TiB, 학습+추론. **v3**: core당 HBM 16GiB, 2 MXU, 90 TFLOPS/chip, 최대 2048 core / 32 TiB. p.32 **v2 pod**: 64 boards(2 racks), 256 chips, 128 Xeon, 4TB HBM, 11.5 PFLOPS. **v3 pod**: 256 boards(8 racks), 1024 chips, v2 pod의 8배, 100+ PFLOPS.
- 교수님 설명(2교시 38:15~39:21): TPU v2, v3가 나왔고 매우 오래전 이야기이며 요즘은 새 TPU가 나와 메타가 쓴다고 간단히 언급. 수치는 읽지 않았다.
- 강의는 간단 언급만.

## p.33 NVDLA Architecture
- 슬라이드: Convolution Engine, Single Data Point Processor(활성화/BN 등), Planar Data Processor(pooling), Cross-channel Data Processor(LRN), Data Reshape Engine(transpose/concat 등), Bridge DMA. 각각 대응 TensorFlow 연산.
- 교수님 설명(2교시 38:15~39:21): NVDLA는 convolution core에 adder tree가 들어 있고 버퍼와 연산기가 있다고 간단히 언급.
- 강의는 간단 언급만.

## p.34~36 NVDLA Software Design / Performance
- 슬라이드: 컴파일 도구(Caffe 모델 파싱 -> IR -> 하드웨어 레이어 네트워크 생성; Winograd/기본 conv 알고리즘 선택, 저정밀 양자화, weight 메모리 영역 할당). 런타임(User Mode Driver, NVDLA Loadable 파일, Kernel Mode Driver: 레이어 스케줄링과 레지스터 설정). p.36 성능 그림.
- 강의 미다룸.

## p.37~43 Tesla Full Self Driving Computer
- 슬라이드: p.37~41은 그림. p.42 FSD 칩 사양: Cortex-A72 4코어 3클러스터(총 12 CPU, 2.2GHz), Mali G71 MP12 GPU(1GHz, 후처리), **NPU 2개(2GHz)**, LPDDR4-4266 128-bit, TDP 36W, 2019-03-10 출시. p.43 NPU: SRAM, **9216 MAC**, 8bit x 8bit 정수 곱 + 32bit 정수 덧셈, 칩당 36.86 TOPS(총 73.7 TOPS), 컴파일러 레이어 fusion(conv-scale-act-pooling), bank conflict 감소용 channel padding, DMA prefetch 삽입. 명령어: DMA 읽기/쓰기, dot-product 3종(convolution, deconvolution, inner-product), scale, eltwise.
- **강의 미다룸** (녹취에 Tesla 본문 설명 없음; 3주차에 FSD 칩이 DL1 p.28/31 맥락에서 언급된 정도).

## p.44~48 Decode-Only LLM, Prefill vs Decode
- 슬라이드: Decode-only LLM은 causal attention으로 다음 단어를 반복 예측. 같은 학습된 weight로 두 단계 **Prefill**(사용자 프롬프트 소화, 프롬프트 모든 단어의 KV 생성, 첫 단어 생성)과 **Decode**(새 단어를 반복 생성)를 만든다. 슬라이드 메모: "Prefill과 Decode는 weight를 공유하지만 구조가 다른 모델로 생각할 수 있음". p.47 예 "I like my cat a lot.": Prefill은 **Parallel**, Decode는 **Sequential**. p.48 그림.
- **강의 미다룸**(11주차 이 쪽 설명 없음). 단 4주차 2교시 00:00~04:04, 5주차 12:21~14:17에서 prefill/decode 개념을 구두로 다룬 적이 있다(매칭표 추정). 이 두 단계의 차이(병렬 vs 순차)를 그 맥락에서 참고.

## p.49~50 Flash Attention
- 슬라이드: Standard attention(낮은 utilization) -> FlashAttention v1(**Tiling + Fusion**, 25% utilization) -> v2(**non-matmul 제거, 더 나은 warp partitioning**, 50~70%) -> v3(**Hopper 최적화**, 75% utilization).
- 강의: 11주차 1교시 23:55~26:43에서 "FlashAttention 이름" 정도만 언급(OPT p.50 맥락, 슬라이드 비제시). 이 쪽은 강의 미다룸.

## p.51~53 vLLM: Paged Attention
- 슬라이드: 제목 "vLLM - Paged Attention", 나머지는 그림. 강의 미다룸. (7주차 43:28~45:09에서 vLLM/SGLang을 프레임워크로 구두 언급한 것이 전부로 보임.)

## p.54 Major Optimizations Have Been Updated / p.55 Questions?
- 슬라이드: 최신 최적화가 계속 갱신되었다는 그림. 연락처 yongjunpark@yonsei.ac.kr. 강의 미다룸.

---

## 핵심 개념 (10개 이내)
1. 데이터 이동 비용이 문제다: DRAM 접근은 약 200 사이클, 레지스터 파일은 매우 작음 -> 중간 버퍼 필수.
2. Locality: temporal reuse(같은 데이터를 시간적으로 재사용) vs spatial reuse(한 데이터를 여러 연산기가 공유).
3. Dataflow = 연산 순서 + 데이터 이동 순서. loop nest로 표현(temporal for / spatial_for).
4. Output Stationary(OS, 보통 GPU): 출력을 고정하고 weight/입력을 바꿈. Weight Stationary(WS, NPU): weight를 고정.
5. OS<->WS 변환: stationary로 둘 데이터를 바꾸는 루프 변수(q 또는 s)를 가장 바깥 루프에 둔다.
6. NPU의 세 최적화 축: instruction decoding logic(명령어 5개 안팎으로 단순화), datapath, memory system.
7. Spatial-K(누적 차원): adder tree(NVDLA, 한 사이클, scalability 한계) vs systolic accumulation(TPU, 파이프라인, 확장 용이, 프로그래밍 어려움).
8. Spatial-N(비누적 차원): direct-wiring multicast(NVDLA) vs systolic multicast(TPU).
9. TPU = systolic array + weight/unified/accumulator 버퍼 + double buffering + WS. 연산기보다 주변 버퍼가 더 중요하다.
10. 매핑(mapping): loop ordering, loop bound, spatial choice를 HW 제약에 맞춰 탐색(슬라이드 p.21~24; 강의는 간접 언급).

## 예상 문제 (정답 포함)
1. Q. weight stationary dataflow란 무엇이고 왜 NPU에 유리한가?
   A. weight를 PE/버퍼에 고정해 두고 입력과 부분합을 이동시키며 그 weight를 쓰는 모든 계산을 끝낸 뒤 버리는 방식. weight가 여러 출력과 여러 activation에 쓰이므로 한 번만 DRAM(약 200 사이클)에서 가져와 temporal/spatial reuse를 극대화해 데이터 이동 비용을 줄인다.
2. Q. `for q { for s { OA[q] += IA[q+s]*W[s]; } }`는 어떤 dataflow인가? Weight stationary로 바꾸려면?
   A. q(출력 인덱스)가 바깥 루프이므로 output stationary. weight 인덱스 s를 가장 바깥 루프로 올려 `for s { for q { ... } }`로 바꾸면 weight stationary.
3. Q. temporal reuse와 spatial reuse를 설명하라.
   A. temporal: 같은 소비자가 같은 데이터를 시간에 걸쳐 여러 번 쓴다(버퍼에 보관). spatial: 같은 데이터를 서로 다른 위치의 여러 연산기가 사용한다(한 번 가져와 broadcast).
4. Q. adder tree와 systolic accumulation을 비교하라(누구 방식인가, 장단점).
   A. adder tree(NVDLA/NVIDIA): 곱을 동시에 하고 트리로 합산해 한 사이클에 끝나고 프로그램/매핑이 쉬우나 wire/의존성 때문에 크기 확장이 어렵다. systolic(TPU/Google): 부분합을 사이클마다 넘기는 파이프라인으로 첫 결과까지 지연이 있지만 이후 매 사이클 결과가 나오고 확장성이 좋으며, 대신 프로그래밍(타이밍 맞추기)이 어렵다.
5. Q. NPU가 CPU보다 instruction decoding 로직이 단순한 이유와, 칩에서 연산기 외에 가장 중요한 요소는?
   A. 지원 연산이 convolution/GEMM, element-wise, data load/store 등 5개 안팎이라 제어 로직과 전력을 줄이고 연산에 집중할 수 있다. 연산 어레이 주변의 weight/activation(unified)/accumulator 버퍼(작지만 빠른 메모리)가 면적과 성능 면에서 더 중요하다.
