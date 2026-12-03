# AI System Week 11 시험 대비 노트 (강의일 2026-11-09)

- 출처: `Week11/week11_lecture_transcript.md` (CLOVA 자동 전사, 오인식 많음 -> 문맥으로 보정). 슬라이드는 Week11 폴더에 없음. 녹취 헤더가 지정한 Week9 `6_optimization__ai_system_opt_2026.pdf`(약칭 OPT)와 Week10 `7_npu_llm_ai_system_opt_2026.pdf`(약칭 NPU)를 PDF 본문 키워드로 대조함. `7_1_Triton...pdf`는 이번 녹취와 무관(매칭 없음).
- 표기: 녹취 시각은 `1교시 MM:SS` / `2교시 MM:SS`(2교시는 약 19:42 재시작). 오인식 보정 예: 웨이트 스테이셔널=Weight stationary, 아웃풋 스테이셔너리=Output stationary, 에더 트리=Adder tree, 템포럴/스페셜 리유즈=temporal/spatial reuse, MPU/ppu/apu(NPU 문맥)=NPU/TPU, mbdla=NVDLA.

## 1. [최우선] 녹취 <-> 슬라이드 매칭표

| 녹취 시각 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:00~04:34 | 시험 방식 안내: 다음 주 월요일, closed-book이나 A4 양면 2장 요약본 허용(손글씨/출력 무관) | 매칭 슬라이드 없음 |
| 1교시 04:34~13:55 | 논문 발표 공지: Q&A 보드에 논문 등록, 1페이지 요약+5분 발표 슬라이드, 발표는 다다음 주부터, 제출 기한 | 매칭 슬라이드 없음 |
| 1교시 13:55~19:19 | NeoCPU(Amazon, ATC'19): CPU 추론 최적화. GPU보다 느려 reject되기 쉽다는 일화, Amazon의 유휴 CPU 활용 동기 | OPT p.47 (Optimizing CNN Model Inference on CPUs, USENIX ATC'19, "Inference on CPUs is still important") |
| 1교시 19:19~20:07 | CPU는 single thread 최적화 + thread-level parallelism (GPU의 massive parallel과 대비) | OPT p.48 (Single thread optimization: dimension ordering, register blocking) 추정 |
| 1교시 20:07~23:55 | 연산자별 local optimum의 합보다 전체 모델 global optimum이 빠를 수 있음. 원인: conv 출력/입력 tensor layout 불일치 -> 중간 메모리 복사/layout 변환 | OPT p.49 (Layout transformation elimination), p.50 (local search then global search) |
| 1교시 23:55~26:43 | 여러 연산자를 함께 보면 search space 조합 폭증, attention block fusion이 항상 최선은 아님, FlashAttention 등 이름 언급 | OPT p.50 추정; NPU p.49~50 (FlashAttention)은 이름만 언급 -> 추정 |
| 1교시 26:43~29:15 | NPU 소개(국내 NPU 기업, Huawei/Google). NPU는 DNN 연산 전용 HW, 비효율 분석 -> 효율적 HW 설계 | NPU p.2 (GPU/FPGA 등 비교), p.11 (DNN Accelerators) 추정 |
| 1교시 29:15~31:33 | 핵심 용어 weight stationary, "stationary = 고정" 의미. systolic array, scratchpad 등 낯선 용어 예고 | NPU p.3 (Core Principles: Dataflow Output-/Weight-stationary) |
| 1교시 31:33~35:26 | Output stationary: 출력 원소를 정해 두고 완성될 때까지 바꾸지 않음. GPU 기본 방식, 사람이 짜기 쉬움 | NPU p.7~9 (Dataflow, OS dataflow) |
| 1교시 35:26~39:14 | Weight stationary: weight를 한 번 가져와 고정, 이를 쓰는 모든 연산을 마친 뒤 폐기, 출력은 부분합으로 조금씩 갱신. CPU(순차) -> GPU(병렬) -> NPU(weight 중심) 진화 서술 | NPU p.10 (Weight Stationary Dataflow) |
| 2교시 00:00~01:00 | 레지스터 파일은 작고(16/32개 수준) DRAM 접근은 ~200 cycle -> 중간 저장소(버퍼) 필수 | NPU p.4 (Data Movement Cost) 추정 |
| 2교시 01:00~05:30 | Locality: temporal reuse vs spatial reuse. 작은 빠른 버퍼에 저장. LLM에서는 데이터가 DRAM을 넘어 SSD에 있기도 함 | NPU p.5~6 (Let's Exploit Locality, Temporal/Spatial Reuse in Action) |
| 2교시 05:30~07:40 | weight를 가까운 버퍼에 고정 -> 여러 MAC가 broadcast로 사용, 다 쓰면 버림. 모든 NPU는 연산기 옆 큰 버퍼 구조 | NPU p.10, p.19 (Memory Optimization: dedicated weight/input/output buffers) 추정 |
| 2교시 07:40~12:37 | Loop nest 예제(가장 중요하다고 강조): `OA[q] += IA[q+s]*W[s]`. OS는 q가 outermost, WS는 s를 outermost로 loop order 교환 | NPU p.7~8 (Dataflow, Example: OS/WS loop nest) |
| 2교시 12:37~16:08 | WS 실행 trace: 매 cycle q 변화, weight 고정, 부분합 갱신. 코드 구조(loop order/tiling)를 HW 메모리 접근 패턴에 맞춰 변환 | NPU p.8, p.10, p.21~23 (Mapping Dimensions: loop ordering, bounds, spatial choice) |
| 2교시 16:08~18:24 | OS vs WS 정리(OS: 출력 고정, 입력/가중치 이동. WS: 가중치 고정, 입력/출력 이동), NPU는 WS에 맞춘 HW + 코드 매핑 | NPU p.9~10 |
| 2교시 18:24~22:00 | DNN accelerator의 세 최적화축: Instruction decoding logic, Datapath, Memory system. NPU 명령어는 약 5~7개 -> 제어 HW 최소화 | NPU p.11~14 (Source of Inefficiency, Coarse-grained domain-specific instructions, TPU/NVDLA/Gemmini ISA) |
| 2교시 22:00~29:19 | Datapath: MAC 누적 방식. Adder tree(NVDLA) vs Systolic accumulation(TPU, pipeline). NVIDIA=HW 최적화 지향, Google=SW 매핑 지향 | NPU p.16 (Spatial-K: Adder Tree vs Systolic Accumulation), p.18 |
| 2교시 29:19~33:10 | Spatial-N: weight 하나를 여러 연산기에 전달. NVDLA=direct-wiring multicast, TPU=systolic multicast | NPU p.17 (Spatial-N), p.18 |
| 2교시 33:10~35:43 | 장단점: Systolic = scalability 좋고 구조 규칙적이나 매핑 어려움. Adder tree = 매핑 쉬우나 tree 크기/선 길이로 scalability 제한. 혼합형 존재 | NPU p.16~18 |
| 2교시 35:43~39:21 | TPU 구조도: MAC array는 일부, 대부분 면적은 메모리(Unified buffer, Weight buffer, Accumulator). "주변의 작고 빠른 메모리가 더 중요" | NPU p.19 (Memory Optimization), p.20 (Putting it Together: TPU), p.29 (TPU v1) |
| 2교시 38:15~39:21 | TPU v2/v3 등, NVDLA(adder tree 기반 conv core) 간단 언급 | NPU p.31~33 -- 간단히 언급만 (추정). Tesla(p.37~43)는 본문에서 언급 없음 |
| 2교시 39:21~40:44 | 오늘까지가 시험 범위, 다음 주 강의자 부재, 논문 리스트 꼭 등록 | 매칭 슬라이드 없음 |

## 2. 시험 단서

- 1교시 00:00~04:34: 시험은 다음 주 월요일. closed-book이지만 사실상 open-book, A4 양면(2장) 요약본 가능. 폰트 크기 무관, 손글씨/출력 가능. 전자기기/웹 연결 불가. 약 10문제, 최대 1시간(작년엔 30분 정도).
- 1교시 01:12~: "설명하라" 형식 문제, "수업 시간에 시간을 오래 드린 설명들"(계산/메모리 사용 방식 등)에서 출제한다고 언급. 답안은 간단히.
- 1교시 02:22~: "강의 자료 보시고 제가 주저리주저리 떠든 것들, 진짜 중요한 것들"에 신경 쓰라.
- 1교시 29:15~30:35: "중요한 단어는 weight stationary".
- 1교시 38:16~39:14, 2교시 06:38: weight stationary 이해가 "오늘 제일 중요한 것".
- 2교시 07:40~08:45: loop nest 슬라이드를 이해하면 "거의 끝", 2교시 16:08: "오늘 얘기하고 싶은 것 중 가장 중요", loop order 변경으로 OS -> WS 변환 이해.
- 2교시 22:00: "datapath optimization이 가장 중요".
- 2교시 36:35~: MAC array보다 주변 버퍼(메모리)가 더 중요, 칩에서 실제로 면적/비용을 쓰는 곳을 봐라.
- 2교시 39:21~: "오늘 강의까지가 시험 범위"(지난 덱 이어서: OPT p.46~51, NPU p.1~43 추정).
- 1교시 05:47~09:53, 2교시 40:29: 과제(논문 발표): 1페이지 요약 + 5분 발표 슬라이드, 논문 등록은 다음 주 일요일까지 승인, 슬라이드는 발표 전날까지, "5분에 맞춰 끝내기가 가장 중요", "논문 리스트에 꼭 올려야".
- 1교시 23:55: global optimization(여러 연산자를 함께 봄)은 "되게 중요한 인사이트".

## 3. 핵심 개념/정의/수식

- **Locality**: temporal reuse = 같은 소비자가 같은 데이터를 시간에 걸쳐 재사용. spatial reuse = 서로 다른 위치의 여러 소비자(연산기)가 같은 데이터를 사용(NPU p.5). 해결책: 작고 빠른 버퍼/레지스터. DRAM ~200 cycle(강의자 설명).
- **Dataflow**: HW에서 DNN 연산의 실행 순서(연산 순서 + 데이터 이동 순서). loop nest로 기술(NPU p.7). for = temporal, parallel-for = spatial.
- **1D conv loop nest**: `for q: for s: OA[q] += IA[q+s]*W[s]` -> Output Stationary(q outermost, 출력 고정). s를 바깥으로 교환: `for s: for q: ...` -> Weight Stationary(W[s] 고정, 입력/출력 이동, 부분합 갱신).
- **OS**: 출력 하나를 완성할 때까지 유지 -> 이해/프로그래밍 쉬움, GPU 기본. **WS**: 가중치를 버퍼에 두고 재사용이 끝날 때까지 유지 -> 가중치가 많은 DNN에 유리, NPU 핵심.
- **DNN accelerator 3축**: (1) Instruction decoding logic: coarse-grained 도메인 특화 명령(약 5개), operation fusion (2) Datapath: Spatial-K(누적 차원), Spatial-N(비누적 차원) (3) Memory system: 단명 중간값 직접 소비, weight/input/output 전용 버퍼.
- **Spatial-K**: Adder tree(NVDLA, DianNao, 폭 8~64) vs Systolic accumulation(TPU, Gemmini). **Spatial-N**: direct-wiring multicast(NVDLA, DianNao, 폭 8~16) vs systolic multicast(TPU, Gemmini, 폭 8~256). 폭 수치는 슬라이드 NPU p.16~17 기준.
- **Systolic array**: MAC PE 격자, 데이터가 매 cycle 이웃으로 전달. 첫 결과까지 latency 후 매 cycle 출력(pipeline). 규칙적 -> scalability 좋음, 매핑 어려움.
- **TPU v1 (슬라이드 p.29)**: 256x256 = 65,536 8-bit MAC, 700MHz, peak 92 TOPS (= 65,536 x 2 x 700M). 슬라이드 수치이며 녹취에서 직접 낭독되진 않음.
- **Mapping 문제**(NPU p.21~24): loop ordering, loop bound(tiling), spatial choice. HW 제약(array/버퍼 크기) 하에서 최적 loop nest 탐색.
- **NeoCPU**: 연산자별 local 탐색 + 전체 그래프 global 탐색, layout transformation 제거 -> local optimum 조합이 global optimum이 아님.

## 4. 슬라이드엔 있으나 녹취에 거의 없는 것 / 녹취에만 있는 것

**슬라이드에만(녹취 거의 미언급)**
- NPU p.12 (Sources of Inefficiency, ISCA'20), p.14 Gemmini ISA, p.15 Operation fusion(CRP)
- NPU p.24~28: Performance tuning, FlexFlow, TVM, NAS, FBNet
- NPU p.29~36: TPU v1 수치/성능, TPU v2/v3 pod, NVDLA SW/성능
- NPU p.37~43: Tesla FSD 칩 (녹취 말미 언급은 인식이 불확실)
- NPU p.44~55 (LLM Prefill/Decode, FlashAttention, vLLM): 이번 녹취에서 다루지 않음
- OPT p.44~45 SIEVE, p.51 NeoCPU 성능: 미언급

**녹취에만(슬라이드 없음)**
- 시험 형식/요약본 규정, 논문 발표 일정/제출 규칙, LLM 도구 사용 시 숫자 검수 조언
- CPU 추론 논문이 GPU+최신 프레임워크 대비 느리면 reject되기 쉽다는 일화, Amazon의 유휴 CPU 동기
- CPU(순차) -> GPU(병렬) -> NPU(weight 중심)의 "사람 사고방식" 비유, NVIDIA(HW 최적화 지향) vs Google(SW 매핑 지향) 설계 철학
- Adder tree의 scalability 한계(선 길이/의존성) vs systolic, 혼합 설계 존재
- LLM 시대에는 weight가 DRAM을 넘어 SSD에 있기도 하다는 언급

## 5. 예상 문제 (정답 포함)

**Q1.** Output stationary와 weight stationary를 정의하고, 1D conv `OA[q] += IA[q+s]*W[s]`에서 loop order가 어떻게 다른지 쓰시오.
**A.** OS는 출력 원소를 고정한 채 완성될 때까지 가중치/입력을 바꿔 누적(q outer, s inner). WS는 가중치를 버퍼에 고정하고 입력/출력을 이동시키며 부분합 갱신(s outer, q inner). loop interchange로 변환되며 메모리 접근 패턴이 바뀐다.

**Q2.** Temporal reuse와 spatial reuse를 설명하고, NPU에 작고 빠른 버퍼가 필요한 이유를 쓰시오.
**A.** Temporal = 같은 데이터를 시간차를 두고 재사용, spatial = 같은 데이터를 여러 연산기가 사용. 레지스터 파일은 작고 DRAM은 느리므로(수백 cycle) 중간 버퍼에 weight 등을 두고 재사용/broadcast해 데이터 이동 비용을 줄인다.

**Q3.** Adder tree와 systolic accumulation을 비교하시오(대표 가속기, 장단점).
**A.** Adder tree(NVDLA): 곱을 트리로 한 번에 합산, 매핑 쉬움, 트리 폭/배선 길이로 scalability 제한. Systolic(TPU): 부분합을 사이클마다 전달, pipeline이라 첫 결과 latency 후 매 cycle 출력, 규칙적이라 확장 쉬우나 매핑이 어렵다.

**Q4.** DNN accelerator가 범용 CPU 대비 효율적인 세 가지 최적화 축을 쓰시오.
**A.** (1) Instruction decoding logic: 소수의 coarse-grained 명령으로 제어 HW 최소화, (2) Datapath: spatial-K/N 구성(adder tree/systolic, multicast), (3) Memory system: weight/input/output 전용 버퍼, 단명 중간값 직접 소비.

**Q5.** NeoCPU의 핵심 인사이트와 원인을 설명하시오.
**A.** 연산자별 local optimum을 따로 고르면 전체 최적이 아닐 수 있고, 여러 연산자를 함께 보는 global search가 더 빠를 수 있다. 원인: 인접 conv의 출력/입력 tensor layout이 달라 중간에 메모리 복사/layout 변환이 필요(OPT p.49~50). 대가로 search space가 조합적으로 커진다.
