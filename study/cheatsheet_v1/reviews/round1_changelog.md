# Round 1 변경 내역 (sheetA -> sheetA_r2.html, sheetB -> sheetB_r2.html)

문자 수(공백 포함): A 22,258 -> 21,188 (-1,070) / B 17,305 -> 17,258 (-47). 순증 없음. HTML 파싱 확인(태그 균형 0 오류), `:root{--fs}` 줄·CSS 불변.
쪽수는 렌더링으로 직접 확인하지 못함(문자 수 순감소로 대체 확인).
출처 태그: 무표시=교수·슬라이드, (일)=일반지식, (자)=작성자 계산·연습용 (A·B 최상단 범례). A 섹션 번호는 원본 유지(§11·§13 삭제로 결번).

## factcheck_A (항목 번호)
| # | 판정 | 내용 |
|---|---|---|
| 1 | 적용 | A §10 BF16 줄·누산기 줄 교체문 반영, loss scaling·softmax FP32는 (일) |
| 2 | 적용 | A §2 FP 줄 교체: 교수/슬라이드 암기/(일) 구분, 65504·inf·짝수쪽 (일) |
| 3 | 적용 | Winograd 124->94, 16->22 (자), 교수 예 43->≈40 병기 (A §3 conv 표) |
| 4 | 적용 | FlashAttention 교수 문장 + (일) 세부 (A §3 BN 줄) |
| 5 | 적용 | Z 정의에 교수 구두 표현 병기 (A §2, §9) |
| 6 | 적용 | loop 순서 이유 교체문 (A §10) |
| 7 | 적용 | §0 범위 문구(사용자 지정 문구 사용), glossary prefill/decode 정정 |
| 8 | 적용 | NeoCPU 교체문 (A §14) |
| 9 | 적용 | im2col ~9배 (일) |
| 10 | 적용 | 이동 횟수 8 vs 4는 B 치트라인에서 (자), A §11 삭제 |
| 11 | 적용 | BN ★★, ML 정의 "1회 강조" |
| 12 | 적용 | Winograd "주로 3x3" |
| 13 | 적용 | FP8/MXFP4/NVFP4/GPT-OSS 문구 교체 |
| 14 | 적용 | TPU "슬라이드, 교수 수치 미낭독" (A §8) |
| 15 | 적용 | pruning 지표 "슬라이드 p.21, 교수 미낭독" |
| 16 | 적용 | inplace "슬라이드 p.11" |
| 17 | 적용 | Triton 귀속 (glossary) |
| 18 | 적용 | Residual 입출력 크기 같으면 x2 |
| 19 | 적용 | 중국 모델 DeepSeek 추정·최신 GPU 못 씀 (§1, §14) |
| 20 | 적용 | 누산기 1000개 25bit (일) |
| 21 | 적용 | 포화 일화를 BN 설명 뒤 "정규화 필요성 일화"로 분리 |
| 22 | 적용 | FlashAttention vs sparse attention 행 (일) 표기 |
| 23 | 적용 | double buffering 슬라이드 p.19 + (일) |
| 24 | 적용 | weight 작게 유지 이유 교체 |
| 25 | 적용 | torch.compile 그림 근거(p.29) 명시 |
| 26 | 미적용 | fog computing: 용어집 항목을 삭제(본문 §7에 있음)해 교체 불필요 |
| 27 | 적용 | peak memory의 pooling = memory pool 명시 |
| 확인불가 A~D | 적용 | "3.4->12" 및 Jeff Dean 삭제, 8 vs 4 (자), D는 OK |

## numbers
| # | 판정 | 내용 |
|---|---|---|
| 1 | 적용 | FlashAttention 블록2를 "누적" 표기 (3줄 -> 1줄로도 축약) |
| 2 | 적용 | B5 런타임 = Σq1q2 와 Z1Σq2 |
| 3 | 적용 | B8 OS 문구 정밀화 (PE 레지스터에 머묾, O 항은 최종 출력량) |
| 4 | 적용 | Winograd 덧12 중 필터 변환(덧4·shift2) 사전 계산 가능 주석 |
| 5 | 적용 | 3.5->2.996 오차≈0.5 |
| 6 | 적용 | Neurosurgeon 층별 시간 표 신설 (자, 합계 95/114/241/136 일치하도록 설계) |
| 7 | 부분적용 | TPU v3 "슬라이드 값, 공개 사양 ~105~123" A §8에 표기. B7은 삭제 방침에 따라 TPU 줄째 삭제 |

## exam_fit F1~F15
| # | 판정 | 내용 |
|---|---|---|
| F1 | 적용(지시 문구) | §0을 지시된 문구로 작성. 제안된 "OPT p.46~51+NPU p.1~43" 범위는 쓰지 않음 |
| F2 | 적용 | prefill/decode 정정 + peak memory 줄 끝 LLM 메모리 문장 |
| F3 | 적용 | B 최상단 [계산 치트라인] 박스, A §11 삭제 |
| F4 | 적용 | A 범례 아래 "찾기" 줄 |
| F5 | 적용 | B9에 8개 답안 추가(BF16 vs FP16, 양자화, calibration/outlier, 양자화 MAC, 누산기, fusion vs quantization(fusion 항목에 병합), NPU 3축, 데이터 이동/버퍼). 일반지식은 (일) |
| F6 | 적용 | remat·momentum 교수 핵심 문장 ("공짜는 없다"는 용량 때문에 삭제) |
| F7 | 적용 | backprop vs autodiff 충돌 해소 (A §4, B9) |
| F8 | 적용 | B8 단순모델·systolic, Neurosurgeon/SIEVE/NeoCPU에 (자). Tesla 문구 삭제 |
| F9 | 적용 | TVM 흡수·Jeff Dean 등 삭제, NVIDIA NPU 인수(회사명 불명) 반영, NeoCPU 교체 |
| F10 | 적용 | momentum ~2배(추정) |
| F11 | 적용 | pruning 한계 문장 |
| F12 | 적용 | FP 느린 이유, fixed-point 예, GEMM 한 줄 |
| F13 | 적용 | 슬라이드 맵·B7·glossary 중복·"AI 파도" 삭제 |
| F14 | 적용 | Spatial-K/N과 conv 차원 연결 (A §8, B8) |
| F15 | 적용 | guard "(다시 기록)" 삭제 (A, B9) |

## 넣으면 좋은 것
| # | 판정 | 비고 |
|---|---|---|
| 1 | 적용 | B6 peak memory 예 (자) |
| 2 | 적용 | A §1 특수화 시대 |
| 3 | 적용 | HAWQ V1/V2/V3 한 줄 |
| 4 | 적용 | B9 Temporal/Spatial 문장 |
| 5 | 적용 | B8 WS 부분합 문장 |
| 6 | 적용 | B9 Dispatcher/새 NPU |
| 7 | 적용 | fusion 답안에 launch overhead 문장 |
| 8 | 미적용 | 공간 부족 (엣지 문장은 삭제) |
| 9 | 적용 | A §3 conv 4구현 비교 소표 |
| 10 | 부분적용 | 표의 "HW 의존"으로 반영, W5 직접 문장 미추가 |
| 11 | 적용 | 문제당 5~6분 (자) |
| 12 | 미적용 | A §9 OS vs WS 행에 이미 있음 |
| 13 | 적용 | B9 제목 옆으로 서술 구조 이동 |
| 14 | 적용 | memoization = lookup table 문구 |
| 15 | 미적용 | 보고서 스스로 추가 불필요 |

## 삭제표
A §13 전체, A §11(계산 부분 -> B 박스), A §12 중복 항목, A §14 근거 약한 사례, A §10 B9 중복 줄(momentum/residual/guard/PrimTorch/remat/명령어), A §9 CUDA 행, B7 전체, B6의 BN·Residual 수치·FlashAttention 3줄->1줄·FFT·메모리 읽기 순서·소예, B3 중복 행(1.2/0.3, 1e-5)·메모리 줄, B2 FP4 값 목록, B1 일부 행, B4 [−2,6]·INT4 예, B10 일부(3·4·5·6·8·12 등)·B9 중복(PTQ vs QAT, NVDLA vs TPU, 실행 모델 3문제, Mixed/HAWQ, Winograd 병합) 삭제. 모두 A 본문/B 다른 절에 남아 있음.
