# Round 2 변경 내역 (sheetA_r2 -> sheetA_r3.html, sheetB_r2 -> sheetB_r3.html)

문자 수(공백·태그 포함): A 21,188 -> 20,538 (-650) / B 17,258 -> 25,502 (+8,244). `:root{--fs}`·CSS 불변(A 5.6pt, B 5.8pt). HTML 파싱 확인(태그 균형 오류 0).
렌더링은 하지 않음(쪽수·글자 크기 미확인). 출처 태그: 무표시=교수·슬라이드, (일)=일반지식, (자)=작성자 계산·연습용.
집계: 적용 72 / 부분적용 5(M7, M11, P13, P19, mock 12) / 미적용 3 (미적용은 모두 "조치 불필요"로 판정된 항목).

## round2_factcheck.md
| # | 판정 | 내용 |
|---|---|---|
| 1 | 적용 | B10 Q6: f(t)=t*2 if t.sum()>0 else t-1, 기록 [1,2], 테스트 [-1,-2] -> traced [-2,-4] vs 정답 [-2,-3], (자) 태그 |
| 2 | 적용 | A [슬라이드 암기]에서 BF16 1/8/7 제거, "(일) 가수 7비트·bias127"로 이동 |
| 3 | 적용 | A §2, B 치트라인, B9 양자화 MAC: 교수 "꼭 필요한 건 이 누적뿐" + (자) Z1Σq2 |
| 4 | 적용 | B9 BF16: "범위가 FP32와 거의 같고(교수)", overflow 없음 삭제 |
| 5 | 적용 | A §2·B 치트라인: S/Z/clamp/오차 식에 (일; 슬라이드는 r=S(q−Z)까지) (B4 본문은 B 범례의 "표준 상수·규칙=(일)"로 포괄) |
| 6 | 적용 | B 범례 교체, B2 제목 (일), B3 첫 문단 (일), B1 ②단계 (일) |
| 7 | 적용 | A 구분표 FP16↔BF16에 (일) |
| 8 | 적용 | A 구분표 지수↔가수: 교수/(일) 분리 |
| 9 | 적용 | B6 Momentum: v=weight 크기 -> weight 대비 +1배(교수 "약 2배", 추정), (자) gradient 포함 56->84GB(1.5배); A는 "(추정, v=weight 크기)" |
| 10 | 적용 | A §10 fusion 문장: DRAM 왕복·launch 제거, 레지스터는 (일) |
| 11 | 적용 | A TPU v2/v3: "모두 슬라이드 기준; (일) 공개 사양 ~105~123" (numbers 권고와 병합) |
| 12 | 적용 | A §8·B8 Spatial-N: (자) conv의 K,P,Q,N에 해당 |
| 13 | 적용 | B 치트라인 7중 loop: (자) 일반화, 교수 예는 1D |
| 14 | 적용 | A §10 pruning 줄: 교수 표현으로 교체(GPU 속도 이득 없어 quantization을 더 씀); B9 Pruning에도 반영 |
| 15 | 적용 | A §7 엣지 문장 교체(swap) |
| 16 | 적용 | B9 FlashAttention: 큰 N×N 점수 표는 (일) |
| 17 | 적용 | B9 양자화: Z 교수 구두 표현 병기 |
| 18 | 적용 | A MXFP4 "(일) 묶음별 scale"; B2 FP4 행 |
| 19 | 미적용 | 조치 불필요(보고서 판정) |
| 20 | 적용 | B9 loop 순서: "메모리 계층 활용(교수; 캐시 용어는 (일))" |
| 21 | 적용 | ML 정의 ★★로 하향, 섹션 제목 ★★★ 제거, 범례 재정의 |
| 22 | 적용 | A remat: "교수 W9" 시점 병기 (WS는 W11) |
| 23 | 적용 | 찾기 줄 재작성 + B7을 실제로 신설(번호 결번 해소) |
| 24 | 적용 | B8 adder tree "(자 단순 모델 가정)" |
| 25 | 미적용 | 조치 불필요 |
| 26 | 미적용 | 조치 불필요 |

## round2_numbers.md
| # | 판정 | 내용 |
|---|---|---|
| 1 | 적용 | 누산기: ⌈log2⌉ 상한, INT8×1000은 26(상한)/25(실제 최악) |
| 2 | 적용 | remat: 최소 2√n=O(√n), 20칸(=2√n) |
| 3 | 적용 | momentum 기준(weight 대비 +1배 / 1.5배) 명시 (factcheck 9와 병합) |
| 4 | 적용 | B 시간식에 사이클 공식, Winograd "shift 1 가정" |
| 5 | 적용 | B5 "Z2Σq1=12, N·Z1Z2=16" |
| 6 | 적용 | B10 Q6 입력·else 명시 (factcheck 1과 동일) |
| 7 | 적용 | FP4 "크기 8개×부호" |
| TPU v3 | 적용 | "슬라이드 기준" 표기 |

## round2_exam_fit.md (반드시 고칠 것 M1~M11)
| # | 판정 | 내용 |
|---|---|---|
| M1 | 적용 | A §0에 미니 치트 추가, A §10 중복 줄(누산기 일부·weight 작게·im2col·BN/ReLU·Python·static·NPU 외 Neurosurgeon 등) 삭제. ★★★ 핵심(WS·buffer·remat·momentum·conv4)은 A에 유지 |
| M2 | 적용 | 섹션 제목 ★★★ 전부 제거, 본문 ★★★ 7개 이하로(Momentum·nested loop·Conv4·Remat·WS·메모리 등), 나머지 ★★. B9에 ★ 접두 |
| M3 | 적용 | A 찾기 줄 교체, B 최상단에 동일 줄 + "문제 유형->공식" 줄 추가(mock #15) |
| M4 | 적용 | B9를 OS vs WS -> 버퍼 -> T/S -> ... -> remat -> momentum -> conv4 -> BN 순으로 재배열, 3개 소제목 |
| M5 | 적용 | P1·P6·P8·P9·P11·P17·P18·P19 답안 추가 |
| M6 | 적용 | A 3축 줄 datapath, A NeoCPU 줄 global optimization, B9 마지막에 교수 강조 문장 모음(P7) |
| M7 | 부분적용 | 범례는 factcheck #6 방식((자)=숫자 예제, (일)=표준 규칙)으로 교체. [교] 태그 신설·(자) 14개 삭제는 미적용: 사용자가 지정한 3태그 체계를 유지하고, 치트라인의 (자)는 공식별 출처 구분에 필요 |
| M8 | 적용 | B8에 7중 loop OS->WS 변환(P4), split/tiling 코드(P10) |
| M9 | 적용 | B6 peak memory 손계산(P2), 그래프 읽는 법(P3) |
| M10 | 적용 | B6 메모리 계산 변형(P12; 24GB GPU 문장은 분량상 생략), B9 memory-bound(P20) |
| M11 | 부분적용 | A§14 사례 문단 축약, 구분표 3행(TensorRT↔XLA, torch.compile↔vLLM, FlashAttention↔sparse)·XLA 백엔드 문장을 B9로 이동. A§2 FP8 줄, §4 sigmoid, §8 TPU v2/v3는 A 단독 사용성 위해 유지 |

### 공간 채우기 제안 P1~P20
| # | 판정 | 비고 |
|---|---|---|
| P1 | 적용 | B9 컴파일러 3문제 |
| P2 | 적용 | B6 |
| P3 | 적용 | B6, 색↑+노드↓=memoization 등 비교 해석은 (일) 표기 |
| P4 | 적용 | B8 |
| P5 | 적용 | B8 |
| P6 | 적용 | B9 |
| P7 | 적용 | B9 마지막 |
| P8 | 적용 | B9 PTQ/QAT·mixed·HAWQ |
| P9 | 적용 | B9 IR 3접근+XLA/TensorRT(+백엔드) |
| P10 | 적용 | B8 |
| P11 | 적용 | B9 conv 4구현(+교수 43->≈40 예, im2col trade-off) |
| P12 | 적용 | B6(24GB GPU 예 생략) |
| P13 | 부분적용 | fusion 변형은 분량 제어를 위해 마지막에 삭제(P13만 미적용) |
| P14 | 적용 | B6 sparse 저장 변형 |
| P15 | 적용 | B10 |
| P16 | 적용 | B10 |
| P17 | 적용 | B9 GPU vs NPU, ML vs 시스템 |
| P18 | 적용 | B9 Fusion vs Parallelism |
| P19 | 부분적용 | "3·4->12" 예는 근거 없어(슬라이드는 입력 256개 예) 교수 예로 교체 |
| P20 | 적용 | B9 memory-bound/compute-bound (일) |

## round2_mock_exam.md (개선점 15)
| # | 판정 | 내용 |
|---|---|---|
| 1 | 적용 | B9 PTQ/QAT·Mixed precision 항목 |
| 2 | 적용 | backprop 한계의 이유 |
| 3 | 적용 | INT16 "크기 不變, (일) 속도만 일부 이득" |
| 4 | 적용 | fallback = eager 재실행·그래프 재기록 |
| 5 | 적용 | horizontal 예와 Inception 1/4 이유 |
| 6 | 적용 | tiling=split 응용, TVM schedule primitive |
| 7 | 적용 | remat: 연산 빠르고 메모리 부족한 GPU 환경(슬라이드 근거 확인) |
| 8 | 적용 | im2col 전처리 오버헤드 vs GEMM trade-off |
| 9 | 적용 | B 시간식에 사이클 공식·덧12 필터변환 조건 |
| 10 | 적용 | 치트 "크기" 줄에 학습 메모리·13B 예 |
| 11 | 적용 | B7 제목 신설(Neurosurgeon/SIEVE/NeoCPU+표) |
| 12 | 부분적용 | BF16 "범위 중요"는 반영, "상대적 차이" 문구는 근거 불명이라 미반영 |
| 13 | 적용 | WS 답안 보강 |
| 14 | 적용 | 누산기 saturation을 B9·B 치트·A §10에 |
| 15 | 적용 | "문제 유형->공식" 줄 |
| 한계 대응 | 적용 | 목록 밖 변형용: 그래프 해석·메모리/fusion 계산 변형·loop 변환·변형 질문 대비 문단(자 추론, 교수 미언급 명시) |

## 기타
- B1: 한 항목짜리 <ol>을 <p>로 바꾸고 "① 부호" 표기 추가.
- 신규 B10 연습 4개(FP16/BF16 읽기, INT4 양자화, TOPS·사이클·MAC) 추가.
