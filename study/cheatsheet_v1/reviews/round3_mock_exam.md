# Round 3 모의시험 결과 (응시자 심사)

풀이는 sheetA_r3 / sheetB_r3 와 문제지만 사용해 먼저 저장(풀이 원문: scratchpad의 r3_solutions.md)한 뒤 answer key를 열어 채점했다. 문제당 10점 만점(키워드 균등 배점), 총 240점. 계산은 python으로 재확인(18~24 전부 일치).

## 총점

**215.4 / 240 = 89.8%**

총평
1. 계산 7문제(18~24)는 B의 치트라인·예제(B4, B5, B6)가 거의 같은 구조라 공식 위치를 바로 찾아 만점 수준(24번 (d)만 감점).
2. 구분표(A§9)와 "왜" 모음(A§10)은 비교·이유 문제에 정확히 대응해 평균 9점대.
3. 손실은 거의 전부 개념 문제 3~5번에 집중: Deep Compression 3단계, Energy-aware pruning, NeoCPU 세부 최적화가 요약본에 한 줄뿐이거나 비어 있다.
4. prefill/decode는 A§12와 B9-31에 흩어져 있고 KV cache 언급이 빠져 있어 찾기 번거롭고 감점됐다.
5. 요약본이 "요약본 부족"을 정직하게 드러내는 곳은 대부분 실제 약점과 일치하므로, 아래 개선 문구만 보충하면 90점대 중반까지 가능하다.

## 문제별 표

| 번호 | 유형 | 요약본 위치 | 탐색 난이도 | 득점/만점 | 감점 이유 |
|---|---|---|---|---|---|
| 1 | 개념 | A§7 메모리 계획, B치트 peak, B6 peak 예 | 쉬움 | 7.5/10 | "실행 가능 여부 판단 기준"을 답에 쓰지 않음(B9-7에는 있는데 못 연결) |
| 2 | 개념 | A§2 calibration, A§10, B9-27 | 쉬움 | 10/10 | - |
| 3 | 개념 | A§7 Pruning 해법④ 한 줄 | 보통 | 7.5/10 | 세 번째 단계(Huffman) 요약본 부족, 순서·단계별 목적 일부만 |
| 4 | 개념 | A§7 Pruning "Energy-aware: 목표에 맞춰" | 어려움 | 2/10 | "요약본 부족": 층별 에너지 추정 기반·magnitude와 다름·weight 수 != 에너지 설명 없음 |
| 5 | 개념 | A§7 엣지 NeoCPU, A§9, B7, B9-24 | 보통 | 5/10 | 단일 thread 기법(register blocking, unroll)·thread pool·layout 분류/LayoutTransform 요약본 부족 |
| 6 | 개념 | A§8 Dataflow, B8 | 쉬움 | 10/10 | - |
| 7 | 비교 | A§9 PTQ↔QAT, B9-29 | 쉬움 | 10/10 | - |
| 8 | 비교 | A§12 용어집, B9-31 | 보통 | 7.5/10 | KV cache 언급 누락(A§12가 prefill/decode를 KV와 연결하지 않음) |
| 9 | 비교 | A§9, B9-25 | 쉬움 | 10/10 | - |
| 10 | 비교 | A§9, A§10, A§7 | 쉬움 | 10/10 | - |
| 11 | 이유 | A§8 첫 항목, B9-2 | 쉬움 | 10/10 | - |
| 12 | 이유 | A§7 첫 항목 끝, A§2 FP4 | 보통 | 7.5/10 | swap이 느려 상주시킨다는 이유 없음, KV cache 가중이 약하게만 표현 |
| 13 | 이유 | A§2 r=S(q-Z), B4 | 쉬움 | 10/10 | - |
| 14 | 이유 | A§8 WS, B8 (O가 C·R·S번 갱신) | 보통 | 9/10 | psum 비용(버퍼 대역폭) 표현이 B에 명시적이지 않아 답이 간접적 |
| 15 | 코드 | A§8 변환 규칙, B8·B10-5 | 쉬움 | 10/10 | - |
| 16 | 그래프 | A§6 TensorRT, A§9, A§7 inplace(소비자≥2) | 보통 | 10/10 | -(단, fusion과 소비자 2개의 직접 규칙은 없어 inplace 규칙에서 유추) |
| 17 | 그림 | A§7 Remat, B6 remat | 보통 | 10/10 | -(공식 n/k+k=6이 정답 5와 달라 직접 구간 계산해야 함) |
| 18 | 계산 | A§2 FP, B2, B3, B6 크기 | 쉬움 | 10/10 | - |
| 19 | 계산 | B4, A§2 | 쉬움 | 10/10 | - |
| 20 | 계산 | A§3 conv 크기, B치트, B6 | 쉬움 | 10/10 | -(floor 규칙 요약본에 없어 28을 스스로 판단) |
| 21 | 계산 | B치트 시간, A§8 | 보통 | 10/10 | -(버퍼 채우기 비용 가정은 문제에서 줌) |
| 22 | 계산 | A§8, B8 | 쉬움 | 10/10 | - |
| 23 | 계산 | B치트 TOPS·크기, B9-31 | 쉬움 | 10/10 | - |
| 24 | 계산 | B5, A§2 | 쉬움 | 9.4/10 | (d)에서 Z1, Z2를 상수로 명시하지 않음 |

## 유형별 평균 (10점 환산)

| 유형 | 문항 | 평균 |
|---|---|---|
| 개념 | 1~6 | 7.0 |
| 비교 | 7~10 | 9.4 |
| 이유 | 11~14 | 9.1 |
| 해석 (코드·그래프·그림) | 15~17 | 10.0 |
| 계산 | 18~24 | 9.9 |

## 요약본이 개선해야 할 점

감점 원인 분류: 누락 / 모호 / 찾기 어려움 / 잘못된 내용(이번 채점에서는 잘못된 내용 없음).

1. [누락, 3번] A§7 Pruning ④ 또는 A§9에 추가: "**Deep Compression 3단계 순서: ① Pruning(연결 제거→weight 수↓) → ② Trained quantization·weight sharing(16bit→8/4bit 또는 k-means 대표값→비트 수↓) → ③ Huffman coding(빈도 높은 값에 짧은 부호→저장 크기↓). codebook=대표값을 모은 look-up table, 각 weight는 codebook의 인덱스만 저장.**"
2. [누락, 4번] A§7 Energy-aware에 추가: "**Energy-aware pruning: magnitude(작은 weight)가 아니라 층별 실제 에너지 소모 추정치를 기준으로 에너지를 가장 많이 줄일 후보를 우선 제거. weight 수 감소 != 에너지 감소(데이터 이동·연산량이 에너지를 좌우).**"
3. [누락, 5번] A§7 NeoCPU 항목에 추가: "**NeoCPU: (a) 단일 thread=dimension ordering·register blocking·loop unroll을 template화해 schedule 탐색, 코어 수만큼 thread pool로 병렬화. (b) 그래프=연산을 layout-oblivious/tolerant/dependent로 분류해 필요한 곳에만 LayoutTransform 삽입(layout 변환 최소화). local search=conv별 schedule 후보 측정, global search=앞뒤 conv layout 불일치(복사) 비용까지 넣어 end-to-end 최적 조합 선택 → local 최적의 합 != global 최적.**"
4. [찾기 어려움, 8번] A§12 prefill/decode를 B9로 옮기거나 A§9 구분표에 행 추가: "**prefill ↔ decode | 프롬프트 전체 토큰 병렬(행렬-행렬, 연산 많은 compute-bound, 모든 토큰의 KV 생성·첫 단어 출력) ↔ 토큰 1개씩 순차(행렬-벡터, 매 토큰 weight와 KV cache 읽기→메모리 대역폭 병목); 둘은 weight 공유.**"
5. [누락, 12번] A§7 LLM 추론 메모리 항목에 추가: "**weight는 매 토큰 필요하므로 GPU에 상주(넣다 뺐다 하면 매우 느림). 거기에 입력과 KV cache까지 필요해 activation 공간이 부족 → 양자화로 weight를 줄여 공간 확보.**"
6. [모호, 1번] A§7 peak memory 문장에 추가: "**…weight+activation 단순 합이 아니라 activation 수명(lifetime) 겹침 정도로 결정되고, 이 값이 장치에서 모델이 돌 수 있는지 판단 기준.**"
7. [모호, 14번] B8 WS 항목에 추가: "**WS의 대가: 출력 하나는 여러 weight 곱의 합이라 다른 weight 처리 때마다 같은 출력에 다시 더함 → partial sum을 버퍼에서 읽고 더해 다시 쓰는 read-modify-write 반복(psum 버퍼 접근·대역폭 증가). OS는 psum이 PE 레지스터에 머물러 이 비용 없음. 예: K=4,Q=8,S=3에서 W 로드 96→12(1/8), OA 갱신 32→96(3배).**"
8. [모호, 24번] B5에 추가: "**미리 계산 가능한 항: S1S2/S3(dyadic), Z1, Z2, Z3 등 양자화 시점 상수와, weight만 의존하는 Z2Σq1, N·Z1·Z2.**"
9. [모호, 16번] A§6 또는 B9-24 fusion 항목에 추가: "**Fusion 불가 조건: 중간 결과를 소비자가 둘 이상(예: Conv1→ReLU1, MaxPool)이면 중간값을 메모리에 내보내야 하므로 합칠 수 없음. 가능: 소비자 1개의 순차 의존(Add→ReLU, vertical), 같은 입력·같은 shape·서로 의존 없는 동종 연산(Conv1·Conv3, horizontal).**"
10. [모호, 17번] B6 Rematerialization에 추가: "**checkpoint 개수가 균등하지 않은 경우 공식 n/k+k는 근사. 직접 계산: peak = 저장된 checkpoint 수 + 가장 긴 구간(재계산 활성값 수). 9층, L3·L6 저장: peak 2+3=5, 재계산 L1,L2,L4,L5,L7,L8,L9=7번(+78%), 전부 저장 9.**"
11. [모호, 20번] B치트 conv 항목에 추가: "**P=⌊(H−R+2pad)/stride⌋+1 (나누어떨어지지 않으면 내림). 예: H=56,R=3,pad=1,stride=2 → 28.**"
12. [모호, 18번] B3에 추가: "**BF16 변환 예: FP32 0x40490FDB(π) → 상위 16비트 0x4049 → 3.140625, 상대오차 3.1e-4. 100000: FP16 overflow(inf), BF16 가능(≈99,840, 가수 7비트 반올림).**"
13. [찾기 어려움, 21번] B8 또는 B치트 시간 항목에 추가: "**버퍼 재사용 사이클 모델: 전부 DRAM=MAC수×접근수×200. 재사용=(DRAM 로드 수+출력 기록 수)×200 + MAC수×접근수×버퍼cyc. 예: 24MAC → 19,200 vs 2,600+480+1,600=4,680(4.1배).**"
14. [찾기 어려움, 23번] B치트 TOPS 항목에 추가: "**decode memory-bound 확인: 시간_메모리=weight 바이트/대역폭, 시간_연산=2×파라미터/(피크 OPS). 예: 13B INT8, 1TB/s → 13ms vs 39.3 TOPS에서 0.66ms → 메모리 병목.**"
15. [찾기 어려움, 전반] A 맨 위 "찾기" 줄에 추가: "**개념 문제: Deep Compression/Energy-aware/NeoCPU=A§7, prefill/decode=A§9 구분표, remat=A§7·B6, dataflow=A§8·B8.**"
