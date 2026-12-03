# AI System Week 10 시험 대비 노트 (강의일 2026-11-02)

- 출처: `Week10/week10_lecture_transcript.md` (CLOVA 자동 전사, 오인식 많음 -> 문맥으로 보정). 전 주차 PDF를 내용(주제/키워드)으로 대조해 매칭했다.
- **이 녹취가 실제로 다룬 PDF 목록**(약칭):
  - OPT = `Week9/6_optimization__ai_system_opt_2026.pdf` p.15~45 (rematerialization, pruning, Deep Compression, Energy-aware, Structured sparsity, DeftNN, Neurosurgeon, Adaptive parallel execution, SIEVE). 녹취 헤더도 p.15~44로 기재. **Week10 폴더가 아니라 Week9 폴더의 PDF**다.
  - Week3 `2_deep_learning_overview_2_ai_system_opt_2026.pdf` (quantization 슬라이드): "pruning보다 quantization"이라는 구두 언급과 맥락 연결(추정, 직접 설명 구간 없음).
  - Week10 폴더의 `7_npu_llm_ai_system_opt_2026.pdf`와 `7_1_Triton Introduction_ai_system_opt_2026.pdf`는 이 녹취와 무관(NPU PDF는 Week 11에서 다룸, Triton은 어느 녹취에서도 직접 설명되지 않음).
  - 어느 PDF에도 슬라이드가 없는 주제: zero skipping HW, sparse matrix 저장 포맷(COO) 그림 외 상세 설명, edge computing 동기(IoT/on-device 마케팅 논의).
- 표기: 녹취 시각은 `1교시 MM:SS` / `2교시 MM:SS`. 오인식 보정 예: 리멘트라이제이션=rematerialization, 프로닝/프레이밍=pruning, 퍼센트=percent, 스퍼스=sparse, 스트럭처드 스파시티=structured sparsity, 코드북=codebook, 텐서가 아닌 '시네스트'=synapse(DeftNN), 뉴럴설러이=Neurosurgeon, 오브 컴퓨팅=fog computing, 스펙큘러티브=speculative.
- 슬라이드가 대부분 그림(행렬/그래프)이라 텍스트 추출에 없는 그림 내용은 녹취로만 확인된다. 이 경우 '추정' 표기.

## 1. [최우선] 녹취 <-> 슬라이드 매칭표

| 녹취 시각 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:59~04:12 | 공지: 시험은 2주 뒤 11월 16일, 시험 후 5주간 논문 발표(수강생 약 60명, 1인 7분, 하루 12명 안팎), Q&A 보드에 논문 등록, 과목과 안 맞는 논문은 교체 요청. 시험은 "한 문제 정도, 수업 시간에 얘기한 것 간단히 설명" | 매칭 슬라이드 없음 |
| 1교시 04:12~08:31 | 지난 시간 이어서: 전통 최적화는 계산 결과를 memory에 저장해 재계산 회피(memoization)했으나, 요즘은 memory가 병목이라 반대로 재계산으로 memory를 아낌 = rematerialization(trade computation for memory). forward 중 checkpoint만 저장. 그래프로 만들면 runtime 판단 없이 실행 가능(CPU overhead 없음) | OPT p.15 (Trade Computation with Memory (Important!)), p.3 (Automatic Differentiation) |
| 1교시 08:31~12:05 | 자동미분(autodiff)으로 forward+backward를 하나의 training graph로 만듦. 노드별 색깔 = 필요한 memory 저장소 개수(coloring, 예: 6개 필요). GPU 메모리가 3~4개분뿐이면 GPU 2개로 쪼개지만 전송 비용이 커 분산을 피하고 싶음 | OPT p.4~6 (graph executor, color shows memory location), p.10 (Static allocation, color) |
| 1교시 12:05~17:20 | before/after 그래프 비교: 색깔 수가 6 -> 4로 감소 = memory 감소, 노드 수 증가(초록 노드 두 번 계산) = 계산 증가. checkpoint 노드(예: 살색, 빨강)에서 다시 계산해 값을 복원 | OPT p.16 (Memory optimized gradient graph generation: mirror) -- 그림 슬라이드, 추정 |
| 1교시 17:20~21:16 | 강의자 일화 + memory 시장 전망: sparse attention 등으로 같은 성능 모델의 memory가 크게 줄고 있으나 미래는 불확실 | 매칭 슬라이드 없음 (OPT p.17 Conclusion과 간접 연결) |
| 1교시 21:16~24:22 | Network pruning 개념: edge를 없애 계산/데이터 이동 감소. 실제로는 weight를 0으로 만드는 것. 중요 weight를 0으로 만들면 정확도 하락 -> 재학습(fine-tuning)으로 나머지 weight를 보정해 회복 | OPT p.19 (Neural Networks Pruning: |Weights| > Threshold, Han NIPS'15), p.20 |
| 1교시 24:22~26:07 | 핵심 비판: pruning해도 weight matrix는 dense 형태로 GPU에서 계산되므로 속도 동일, memory 크기도 동일 -> 오히려 정확도만 손해. 대안은 quantization(16bit -> 8/4bit)이 더 널리 쓰임 | OPT p.21 (Questions on Pruning: indirect metric(#params, #MAC) vs direct metric(latency, energy), HW 의존) ; Week3 quantization 슬라이드(추정) |
| 1교시 26:07~30:08 | 속도 이득을 얻으려면 HW가 0을 알아야 함: zero skipping(곱셈 입력 중 하나가 0이면 multiplier를 끄고 계산 안 함). GPU는 뭉텅이(warp) 단위 실행이라 부적합, NPU 연구에서 활발했음(한때 학회 논문 1/2가 zero skipping) | 매칭 슬라이드 없음 (NPU PDF에도 없음) |
| 1교시 30:08~37:26 | Sparse matrix 저장 포맷: 0이 아닌 값만 (row index, column index, value) 3개씩 저장(COO). 6x6=36 칸인데 non-zero 11개 x 3 = 33칸 -> 겨우 3칸 절약. 진짜 매우 sparse하지 않으면 이득 없음. GPU에서는 index 탐색 때문에 느리고 병렬화/벡터화가 어려움(control 복잡 -> 느림). sparse format 서빙은 현재 거의 안 씀 | OPT p.19 (Weight Matrix 36칸 -> 오른쪽 compressed 11개 non-zero: Computation and storage). 11개 x 3 = 33은 슬라이드 그림에서 확인되는 값(추정 매칭) |
| 2교시 00:00~02:41 | 시험 방식 잡담(closed/open book/take-home 비교, 요즘 학생이 LLM으로 요약본 만듦) | 매칭 슬라이드 없음 |
| 2교시 02:41~04:25 | pruning 결과 그래프: weight 많이 제거하면 accuracy 급락, 한 번 retrain하면 크게 회복, 반복(iterative) pruning + retrain으로 약 90%까지 accuracy 유지. 맹점: 90% 제거해도 GPU 속도는 더 느려짐(sparse 연산 비효율), memory 용량만 이득 | OPT p.20 (Han NIPS'15 결과 그림, 추정) |
| 2교시 04:25~07:03 | Deep Compression(Han, ICLR'16): pruning(약 10x) + quantization(16bit -> 8/4bit, 추가 약 3x) + codebook/weight sharing(많이 쓰는 값을 모아 index로 encode) + Huffman coding. 같은 연구실이 diffusion/LLM에도 바로 적용 | OPT p.22 (Deep Compression 파이프라인), p.23 (Prune the connections), p.24 (Weight sharing: k-means clustering, fine-tune), p.25 |
| 2교시 07:03~09:04 | pruning의 목적을 알아야 함: weight 수를 줄인다고 속도/memory가 자동 개선되지 않음. 목표(latency/energy)에 맞춰 pruning. Energy-aware pruning: 에너지 소비를 직접 줄이는 weight를 우선 제거. 세부(2017 논문)는 중요하지 않다고 언급 | OPT p.21 (direct vs indirect metrics), p.26 (Energy-aware Pruning, CVPR'17) |
| 2교시 09:04~11:58 | Structured sparsity: HW 제약에 맞춰 sparsity 구조를 맞춤. GPU는 32개(warp)가 같이 돌고 CPU vector는 8개씩 -> 32개 중 일부만 0이면 속도 불변, 32개 묶음을 통째로 제거해야 속도 이득. HW마다 다른 structure 필요 | OPT p.27 (Structured Sparsity: unstructured는 speedup으로 이어지지 않음, NIPS'16), p.28~33 (Scalpel: SIMD-aware pruning, SIMD width 기준 group) -- Scalpel은 이름 언급 없이 개념만 연결(추정) |
| 2교시 11:58~19:59 | DeftNN: sparse하게 만들되 dense 형태로 계산. synapse vector(행/열 단위) 제거 후 남은 값들을 모아 작은 dense matrix로 압축(reorder, truncate), GPU가 여전히 dense GEMM을 수행 -> 계산량 감소. 0 위치를 옮겨도 reduction 위치만 맞추면 결과 동일. 논문 두 아이디어 중 synapse vector elimination만 의미 있다는 평(데이터 fission은 사실상 끼워넣기라는 농담) | OPT p.34 (DeftNN: irregular computation 문제, synapse vector elimination + near-compute data fission), p.35 (Synapse search: reordering, matrix truncation, scale adjustment), p.36 (효과 그래프) |
| 2교시 19:59~24:04 | Edge computing 동기: embedded -> IoT -> edge/on-device로 이름만 바뀜. 보안은 이미 상당히 노출, 실제 동기는 업체의 서버 유지 비용 절감/기기 판매 | OPT p.37 (Optimization on Edge, 섹션 제목 슬라이드). 동기 논의는 구두 |
| 2교시 24:04~32:25 | Neurosurgeon: 모델을 layer 단위로 절단해 앞부분은 device, 뒷부분은 cloud. 일찍 보내면 cloud 계산이 빠르나 전송 data가 큼(앞쪽 layer 출력이 큼, 뒤로 갈수록 작아짐), 늦게 보내면 data는 작지만 device가 느림 -> 두 latency 요인의 trade-off로 최적 절단점 선택. 네트워크 속도(5G/WiFi/LTE), 모델 구조, device/서버 성능에 의존. CNN에서는 pooling 직후(data 축소)가 유리 | OPT p.38 (Neurosurgeon: cloud-only vs mobile-only, layer 단위 partition), p.39 (효과 그래프) |
| 2교시 32:25~33:50 | 작은 기기(가전)들이 모여 큰 일을 하는 fog computing(마케팅 용어) | OPT p.40 (Adaptive Parallel Execution on Heterogeneous Edge Devices: 여러 경량 edge device에 분산), p.41~42 -- 슬라이드를 직접 짚지는 않음(추정) |
| 2교시 33:50~38:31 | Speculative execution/decoding: 맞을 것 같은 것을 먼저 실행, 틀리면 버림. edge에 distillation한 작은 모델을 두고 먼저 추론 -> 서버의 큰 모델이 맞는지 검증 -> 틀리면 큰 모델 결과 사용(misspeculation 복구). 핵심은 speculation 성공 확률이 높아야 이득. LLM의 "thinking..." 표시와 비교 | OPT p.43 (SIEVE: cloud-only vs mobile-only, no superior approach), p.44 (Speculative hybrid system: CNN selector, misspeculation detector, speculative CNN vs original CNN), p.45 (정규화 latency 그래프) |
| 2교시 38:31~ | 다음 내용(CPU에서 inference)은 시간 부족으로 미진행, 논문 발표 공지 예고 | OPT p.46~51 (Optimizing CNN Model Inference on CPUs)은 Week 11에서 다룸 |

## 2. 시험 단서

- 1교시 00:59~: 시험은 2주 뒤 11월 16일(월). "간단하게 볼 거예요", "한 문제 정도", "제목은 수업 시간에 얘기했던 거 관련해서 간단하게 설명해 주세요". 전사 불완전하나 "설명하라" 형식 + 수업에서 말한 내용 중심이라는 취지. 예전엔 30분 정도였다는 언급(2교시 시험 관련 잡담 포함).
- 1교시 05:54: rematerialization은 "전통적 memory 사용 최적화의 반대 최적화인데 요즘 세상에서 되게 소중한 최적화"라고 강조.
- 1교시 13:06~15:54: before/after 그래프를 보고 "색깔 개수 = memory 저장소 수, 노드 수 = 계산량"으로 최적화의 효과를 읽을 수 있어야 한다고 직접 질문 형태로 설명(그래프 해석형 문제 가능성, 추정).
- 1교시 24:22~25:15: pruning이 GPU에서 속도 이득이 없는 이유(dense 계산, 0을 곱함)를 반복 강조.
- 1교시 31:17~33:39: COO 저장 계산(36칸 vs 33칸)을 손으로 따라가게 설명 -> 계산형 문제 가능.
- 2교시 07:03~: "pruning의 목적을 알아야 한다, 목표에 맞춰 pruning" 강조. 2교시 09:04~: "structured sparsity: HW 구조(GPU 32, CPU 8)에 맞춰야 한다" 강조.
- 2교시 09:04: 시험 범위가 줄어들 테니 딴 소리(IoT/edge 마케팅 용어 이야기)는 좋아하라는 농담: 해당 구간은 시험 비중이 낮다는 암시(추정).
- 2교시 07:03: Energy-aware pruning 논문 세부는 "그렇게 중요하지 않다".
- 1교시 04:12 이후 논문 발표: 1인 7분(이 녹취), Week 11 녹취에서는 5분 발표로 바뀐 것으로 보임(두 녹취 간 불일치, Week 11 노트 참조).

## 3. 핵심 개념/정의/수식

- **Rematerialization (activation checkpointing)**: memory를 줄이기 위해 forward 중 일부 checkpoint만 저장하고 backward에서 필요한 중간값을 가장 가까운 checkpoint부터 재계산. 효과: memory 감소(그래프 색깔/저장소 수 감소), 대가: 계산 증가(노드 증가). 전통 memoization의 반대 방향 최적화.
- **Autodiff 그래프**: forward + backward를 하나의 그래프로 만들면 runtime CPU 판단 없이 그래프를 그대로 실행(CPU overhead 제거), 또 memory coloring 같은 정적 분석 가능.
- **Graph coloring**: 노드마다 저장소(색) 할당, 서로 다른 색 수 = 필요한 memory 저장소 수(저장 크기가 같다는 가정).
- **Network pruning**: weight를 threshold(절댓값) 기준으로 0으로 만들어 제거(OPT p.19 `|Weights| > Threshold`만 유지). 정확도 하락 -> retrain/fine-tune으로 회복, 반복 pruning-retrain으로 약 90%까지 제거 가능.
- **Pruning의 한계**: dense matrix로 계산하면 속도/memory 이득 없음. 이득 조건: (1) HW가 0을 건너뜀(zero skipping, NPU) (2) sparse format 사용(index overhead, GPU에서 느림) (3) structured sparsity.
- **Metric**: indirect(#params, #MAC) vs direct(latency, energy). direct는 HW 의존(OPT p.21). #params 감소가 곧 속도 개선이 아님.
- **Sparse 저장 포맷(COO)**: (row, col, value) = non-zero당 3칸. 저장량 = 3 x (non-zero 수). 예: 6x6=36칸, non-zero 11개 -> 33칸. non-zero가 12개를 넘으면(3x12=36) 오히려 손해. (이 손익분기 계산은 본 노트 작성자 계산, 강의 예의 33 vs 36을 일반화한 것)
- **Deep Compression 3단계**(OPT p.22~25): pruning -> weight sharing(trained quantization, k-means로 layer별 centroid, codebook + index) -> Huffman coding. 녹취: pruning 약 10x, quantization 약 3x 추가. 슬라이드에는 수치 없음.
- **Energy-aware pruning**: 에너지 모델로 소비 에너지를 가장 줄이는 weight/layer부터 pruning(OPT p.26).
- **Structured sparsity**: HW 구조(GPU warp 32, CPU SIMD 8)에 맞춘 group 단위 제거 -> 실제 속도 향상. Scalpel(OPT p.28~33): SIMD width 단위 weight grouping, 중요도 = RMS, threshold 미만 group 제거, 열 index 감소, SIMD 활용률 향상(슬라이드: ARM Cortex-M4에서 68%/48% 상대 실행시간 비교).
- **DeftNN**: 비정형 sparse 대신 synapse vector 단위로 제거 + reordering/truncation/scale adjustment로 작은 dense matrix 생성 -> GPU dense GEMM 유지.
- **Neurosurgeon**(OPT p.38): DNN을 layer 단위로 mobile과 cloud에 분할. 절단점 선택은 [device 계산 + 전송 + cloud 계산] latency 합 최소. 앞쪽 layer 출력이 크고 뒤로 갈수록 작아짐 -> 중간(보통 pooling 직후)이 유리.
- **Fog computing / Adaptive parallel execution**(OPT p.40): 여러 경량 edge device에서 fused-layer 단위 병렬화(fine-grained model parallelism은 통신 비용이 큼), dynamic programming으로 partition 탐색, linear regression으로 성능 모델링(슬라이드 기준).
- **SIEVE**(OPT p.43~45): speculative CNN(작은 모델)을 edge에서 먼저 실행, CNN selector가 원본/speculative 중 선택, misspeculation detector가 오류를 검출해 original CNN으로 복구. 효과는 speculation 성공률에 의존.

## 4. 슬라이드/녹취 비대칭 내용

**슬라이드에만(녹취에서 거의 언급 없음)**
- OPT p.16 rematerialization의 mirror factor(사용자가 drop/keep 지정): 녹취는 checkpoint 개념 위주.
- OPT p.24 weight sharing의 k-means 목적함수 세부, p.25 Huffman 단계: 이름 수준.
- OPT p.28~33 Scalpel(SIMD width 2 예제, ARM Cortex-M4 결과 68%/48%): 녹취는 개념(GPU 32, CPU 8 정렬)만 설명, Scalpel/SIMD-aware 이름 불명.
- OPT p.35 DeftNN의 3단계 용어(Synapse reordering, Matrix Truncation, Scale adjustment), p.36~39 결과 그래프, p.42 Adaptive Parallel Execution 세부: 직접 설명하지 않음.
- OPT p.45 SIEVE 수치(131%, 347%, 444%, 1497%, 212% 등 정규화 latency): 미언급.

**녹취에만(슬라이드 없음)**
- 시험/논문 발표 공지, 시험 형식 잡담(closed/open/take-home).
- memoization(전통)과 rematerialization이 반대 방향이라는 설명, memory 시장 전망 일화.
- pruning이 GPU에서 속도 이득이 없는 이유의 구두 상세 설명, quantization이 더 낫다는 의견, zero skipping HW(NPU 연구사 포함).
- COO 36 vs 33 계산(슬라이드는 행렬 그림만), "sparse format은 현재 거의 안 쓴다"는 평가.
- edge computing 동기(IoT/embedded 명칭 변천, 업체 비용 관점), 절단 지점이 pooling 직후라는 직관, 5G/WiFi/LTE 테스트 언급, speculative decoding의 LLM 연결.

## 5. 예상 문제 (정답 포함)

**Q1.** Rematerialization이 무엇이고 어떤 trade-off를 가지는지 설명하시오. 그래프에서 memory 절감과 계산 증가는 각각 무엇으로 알 수 있는가?
**A.** forward에서 일부 checkpoint만 저장하고, backward에서 필요한 중간값은 가장 가까운 checkpoint에서 다시 계산해 복원하는 기법(computation을 memory와 교환). memory는 줄고 계산은 늘어난다. 그래프에서는 노드에 칠한 색의 수(필요한 memory 저장소 수)가 줄어든 것으로 memory 절감을, 노드 수(재계산으로 중복된 노드)가 늘어난 것으로 계산 증가를 알 수 있다(강의 예: 6개 -> 4개 저장소). 분산 학습은 GPU 간 전송이 비싸 재계산이 속도 손실이 더 작아 선호.

**Q2.** Weight pruning으로 90% 이상의 weight를 0으로 만들어도 GPU에서 속도가 빨라지지 않는 이유와, 이를 해결하는 방법 두 가지를 쓰시오.
**A.** weight matrix를 여전히 dense matrix로 저장/곱셈하므로 0과의 곱셈도 그대로 수행되어 시간/memory가 같고 정확도만 떨어지기 때문이다. 해결: (1) HW가 0을 건너뛰는 zero skipping(NPU), GPU에서는 비실용적 (2) structured sparsity: GPU warp(32), CPU SIMD(8) 같은 HW 단위로 묶어서 제거(Scalpel/DeftNN)하거나 sparse를 작은 dense matrix로 압축. (sparse format 저장은 index 탐색 overhead로 GPU에서 느림.)

**Q3.** 6x6 weight matrix에서 non-zero가 11개일 때 (row, col, value)로 저장하면 몇 칸이 필요하며 dense 대비 이득은? 이 방식의 단점은?
**A.** 11 x 3 = 33칸으로 dense 36칸 대비 3칸만 절약. 매우 sparse하지 않으면 이득이 거의 없다. 단점: 값의 위치를 index로 찾아야 해서 계산/제어가 복잡하고 병렬화/벡터화가 어려워 GPU에서 느리다.

**Q4.** Deep Compression의 3단계와 각 단계의 역할을 쓰시오.
**A.** (1) Pruning: 작은 weight 제거(connection 감소, 강의에서 약 10x). (2) Trained quantization/weight sharing: layer별 k-means 등으로 공유 값을 정해 codebook + index로 표현, bit 수 감소(강의: 16bit -> 8/4bit로 추가 약 3x). (3) Huffman coding: 자주 나오는 값에 짧은 코드를 줘 추가 압축. 목표는 weight 크기(memory)를 최소화하는 것.

**Q5.** Neurosurgeon이 DNN을 어디서 나눠야 하는지 결정하는 기준을 trade-off 관점에서 설명하고, CNN에서 유리한 절단 위치를 쓰시오.
**A.** 앞에서 일찍 보낼수록 cloud의 빠른 계산을 더 많이 쓰지만 앞쪽 layer 출력이 커서 전송 data/시간이 크고, 늦게 보낼수록 전송량은 줄지만 느린 mobile에서 계산하는 시간이 길어진다. device 계산 + 전송 + cloud 계산 latency의 합이 최소가 되는 지점을 선택하며 network 속도(5G/WiFi/LTE), 모델 구조, device/서버 성능에 따라 달라진다. CNN에서는 보통 feature가 줄어드는 pooling 직후가 유리.
