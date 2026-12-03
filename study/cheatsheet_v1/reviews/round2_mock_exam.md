# Round 2 모의시험 (응시자 심사) 결과

## 총점: 52 / 52 (26문항 x 2점)

### 총평
1. 서술 20문항 전부와 계산 6문항 전부 만점. 요약본 두 장만으로 시험 답안을 작성할 수 있었고 '요약본 부족'으로 쓴 문항은 없었다.
2. 단, B9 모범답안 절이 by-slide 예상문제와 같은 주제 구성이라 이 시험은 완전히 독립적이지 않다(만점의 상당 부분은 B9가 문제를 미리 덮은 결과). 문제 목록 밖 출제에 대한 검증은 아님.
3. 찾기 쉬움: 상단 '찾기:' 한 줄(계산=B, 서술=B9, 구분=A§9, 왜=A§10)이 매우 효과적. 시간이 걸린 곳은 계산 중 사이클 비교(B6 Winograd 속에 숨음)와 메모리 크기(공식 줄에 흩어짐), 혼합 정밀도(A§2에만 있음).
4. 감점은 없지만 모범답안(A.)과 대조하면 '근거 문장(왜 그렇게 되는지)' 몇 개가 요약본에 없어 답안이 결론 위주가 됨(아래 개선점 참조).
5. 계산 6문항은 python 재계산과 모두 일치(FP16 비트 1 10001 1011000000, S=0.031373/Z=64/q=112, MAC 3,276,800, 52 vs 46 cycle, OS→WS 변환, 26GB/6.5GB/156GB).

## 문제별 표

| 문제 | 요약본 위치 | 탐색 난이도 | 점수 | 감점 이유 |
|---|---|---|---|---|
| Q1 Momentum 이득·시스템 대가 | A§3 Momentum, B9 | 쉬움 | 2 | 없음 |
| Q2 im2col+GEMM 이유·단점 | A§3 Conv 4구현 표, B9 | 쉬움 | 2 | 없음 |
| Q3 backprop 메모리 장단점·autodiff | A§4, B9 | 쉬움 | 2 | 없음(한계의 '이유(그래프 없이 훑으면 무엇이 쓰일지 모름)'만 요약본에 없음) |
| Q4 양자화 목표·FP16→INT16 | A§2, A§10, B9 | 쉬움 | 2 | 없음 |
| Q5 BF16 vs FP16, 누산기 | A§10, B9 | 쉬움 | 2 | 없음 |
| Q6 min/max threshold·mixed precision | A§2 calibration/Mixed, B9 Calibration | 보통 | 2 | 없음(mixed 수치가 B9에 없고 A§2에만 있어 두 곳을 합쳐야 함) |
| Q7 Define-and-Run vs By-Run | A§5, B9 | 쉬움 | 2 | 없음 |
| Q8 torch.compile 4기술 | A§5, A§9, B9 | 쉬움 | 2 | 없음 |
| Q9 guard·fallback | A§5, B9, B10 | 쉬움 | 2 | 없음 |
| Q10 operator 단위 실행 문제 3개 | A§6 | 쉬움 | 2 | 없음 |
| Q11 vertical/horizontal fusion | A§6, A§9, B9 | 쉬움 | 2 | 없음 |
| Q12 split/reorder/tiling, 연산량 | A§6, A§10, B9 | 쉬움 | 2 | 없음 |
| Q13 Rematerialization | A§7, B9, B6 | 쉬움 | 2 | 없음 |
| Q14 static vs dynamic, inplace 불가 | A§7, A§9, B9 | 쉬움 | 2 | 없음 |
| Q15 pruning GPU 무이득, 해법 2 | A§7, A§10, B9 | 쉬움 | 2 | 없음 |
| Q16 Neurosurgeon 분할 기준 | A§7, A§10, B9 | 쉬움 | 2 | 없음 |
| Q17 weight stationary | A§8, A§10, B8, B9 | 쉬움 | 2 | 없음 |
| Q18 temporal/spatial reuse | A§8, A§9, B9 | 쉬움 | 2 | 없음 |
| Q19 adder tree vs systolic | A§8, A§9, B8 | 쉬움 | 2 | 없음 |
| Q20 NPU decoding 단순·연산기 외 핵심 요소 | A§8 3축·메모리, B9 | 쉬움 | 2 | 없음 |
| C1 FP16 변환 (-6.75) | B1, B2 | 쉬움 | 2 | 없음 |
| C2 양자화 S·Z·q | A§2, B4 | 쉬움 | 2 | 없음 |
| C3 conv 크기·MAC·weight | A§3, B6, B10 | 쉬움 | 2 | 없음 |
| C4 Winograd 사이클 비교 | A§3, B6 Winograd | 보통 | 2 | 없음(덧12에 필터 변환분 포함 여부가 모호해 판단 필요) |
| C5 dataflow loop 변환 | A§8, B8, B10 | 쉬움 | 2 | 없음 |
| C6 메모리 크기(13B) | B 공식줄 '크기', B6 Momentum | 보통 | 2 | 없음(gradient 메모리는 (자) 괄호에만) |

## 요약본이 개선해야 할 점 (최대 20, 만점이므로 '근거 보강' 위주)

1. 누락 (Q6): B9에 mixed precision 항목이 없다. 추가: `Mixed precision : 전부 INT8=96.7%(목표 97% 미달), 전부 INT16=메모리 2배 → 민감한 일부 층(처음·끝 경향)만 고정밀로 97.08%. HAWQ=Hessian 민감도+ILP로 자동 할당.`
2. 누락 (Q3): backprop 한계의 이유. 추가(B9 Backprop vs Autodiff): `그래프 없이 forward 후 거꾸로 훑으면 어떤 중간값이 나중에 쓰일지 모르므로 전부 보관해야 함.`
3. 누락 (Q4): INT16 무의미 문장에 보충. `(속도만 일부 이득, 크기는 不變)`
4. 누락 (Q9): fallback이 재기록임. B9 guard·fallback 끝에 `fallback 시 eager로 다시 실행(그래프 다시 기록).`
5. 누락 (Q11): horizontal 예와 shape 불가 이유. `horizontal 예=같은 입력을 받는 여러 레이어를 하나로; Inception은 max-pool 뒤 입력이 1/4로 줄어 있어 같은 커널로 불가.`
6. 누락 (Q12): `tiling은 split의 한 응용(작은 타일 loop를 만들어 반복); TVM은 split/reorder/bind를 schedule primitive로 표현.` (현재 A§6에만 있고 B9엔 일부)
7. 누락 (Q13): remat이 유리한 이유. `연산은 빠르고 메모리가 부족한 현재 GPU 환경에 유리.` (A§7에는 GPU 분산보다 이득만 있음)
8. 누락 (Q2): `전처리 오버헤드 vs GEMM 계산시간의 trade-off` 문구가 없음. B9 im2col에 추가.
9. 모호 (C4): 사이클 계산 규칙이 B6 속 예시 문장에만 있음. B 첫 박스 '시간' 줄에 추가: `사이클=곱 수x곱cyc+덧 수x덧cyc+shift 수x shift cyc. Winograd 덧12는 필터변환분 포함(미리 계산 시 제외 가능)이라 문제 조건을 확인.`
10. 찾기 어려움 (C6): 메모리 크기 공식이 흩어짐. B 공식줄 '크기'에 `학습 메모리=weight+gradient+momentum v, 각각 파라미터x바이트 (activation 제외)`를 (자) 없이 한 줄로 예시와 함께: `13B FP32: 52GB x3=156GB`.
11. 찾기 어려움: B 소제목 번호가 B6 다음 바로 B8로 이어져 B7이 없다(Neurosurgeon 표가 B6 뒤 이름 없는 블록). 'B7. 엣지 계산 예제'로 제목을 붙이면 '찾기:'의 B1~B8 안내와 일치.
12. 모호 (Q5): `ML은 값의 절대 정밀도보다 상대적 차이·범위가 중요` 문구를 A§10 BF16 항목에 추가.
13. 누락 (Q17): B9의 WS에 `weight는 여러 출력·여러 activation에 쓰이므로 한 번 가져와 그 weight를 쓰는 모든 계산을 끝낸 뒤 버림` 추가.
14. 누락 (Q5/Q20): 누산기 saturation 결과. `비트 부족 시 saturation→정확도 급락` 은 A§2에 있으나 B9 누산기 항목에 없음. 복붙 가능.
15. 구조 (전체): B9가 by-slide 예상문제 목록과 거의 1:1이라 문제 변형(예: 반대 질문, 수치 대입)에는 약할 수 있다. 계산형 변형 문제용으로 B 첫 박스에 `문제 유형 → 쓸 공식` 표(FP, 양자화, conv, 사이클, 이동횟수, dataflow, TOPS/메모리)를 한 줄씩 추가하면 탐색이 더 빨라진다. (현재도 '찾기:' 줄이 이 역할을 일부 함)
---
## 답안 (요약본만 보고 작성, 채점 전)

### Q1 [2_deep 2] Momentum 이득과 시스템 대가
- 답: 과거 gradient를 누적한 v=βv+g로 관성이 생겨 local minimum 탈출 등 수렴이 좋아진다. 대가는 ① 파라미터마다 v를 저장해 메모리 약 2배(추정) ② v를 읽어 합치는 연산 추가 ③ 과거에 의존해 병렬화에 불리. 따라서 항상 좋은 것은 아니다.
- 위치: A§3 (Momentum 줄) + B9 "Momentum 시스템 대가"
- 난이도: 쉬움

### Q2 [2_deep 4] im2col+GEMM 이유와 단점
- 답: conv를 patch를 열로 펴서 행렬곱(GEMM)으로 바꾸면 GPU가 가장 효율적으로 처리하는 연산을 쓸 수 있다. 단점은 겹치는 입력 영역이 중복 복사되어 메모리가 늘고(3x3 stride1이면 최대 약 9배), 재배치 전처리 오버헤드가 생긴다.
- 위치: A§3 Conv 4구현 표 + B9 "im2col·Winograd"
- 난이도: 쉬움

### Q3 [3_deep 1] backprop 메모리 장단점, autodiff
- 답: chain rule의 local computation 덕분에 backward 진행 중 다 쓴 gradient를 버려 메모리를 절약한다. 한계는 국소 미분에 forward 값이 필요해 중간 activation을 전부 저장해야 한다는 점. Autodiff는 forward 기반으로 backward를 하나의 그래프로 만들어 불필요한 중간값을 저장하지 않고 스케줄을 최적화한다(구현은 어려움, PyTorch 2.0 AOTAutograd).
- 위치: A§4 + B9 "Backprop vs Autodiff"
- 난이도: 쉬움

### Q4 [3_deep 2] 양자화 목표 2개, 부작용, FP16→INT16
- 답: 목표는 속도 향상과 모델 크기 감소, 부작용은 정확도 하락(최소화가 핵심). FP16→INT16은 비트 수가 같아 크기가 변하지 않으므로 목표(크기↓)를 만족하지 못한다. INT8/INT4처럼 비트를 줄여야 한다.
- 위치: A§2 "양자화 목표 2개" + A§10 "왜 FP16→INT16" + B9 "양자화"
- 난이도: 쉬움

### Q5 [3_deep 4] BF16 vs FP16, 누산기
- 답: FP는 지수=범위, 가수=정밀도. BF16은 FP32와 같은 지수 8비트에 가수 7비트(FP16은 5/10)라 범위가 같고 16비트라 메모리가 절반이다. ML은 정밀도보다 범위가 중요하므로 유리하다(HW 지원 필요). 누산기는 n비트x n비트=2n비트이고 MAC은 계속 더하므로 추가 비트가 필요해 입력보다 넓게 둔다. 다만 넓히면 tensor core마다 있어 면적이 커지는 HW trade-off.
- 위치: A§10 "왜 BF16", "왜 누산기" + B9 "BF16 vs FP16", "누산기"
- 난이도: 쉬움

### Q6 [3_deep 5] min/max threshold 문제, 해결, mixed precision 필요 이유
- 답: min/max는 outlier 하나가 범위를 넓혀 S가 커지고 대부분의 값이 몇 개 정수에 몰려 해상도가 떨어진다. 해결은 calibration으로 대표 입력 분포를 보고 threshold를 정해 outlier를 clamp(saturation)하는 것(잘린 값만 오차). mixed precision은 전부 INT8이면 정확도가 목표에 미달(96.7%)하고 전부 INT16이면 메모리가 2배이므로, 민감한 일부 층(처음·끝)만 고정밀로 해 목표 정확도(97.08%)와 크기를 함께 맞추기 위해 필요하다(HAWQ).
- 위치: A§2 calibration·Mixed precision 줄 + B9 "Calibration/outlier"
- 난이도: 보통

### Q7 [4_pytorch 1] Define-and-Run vs Define-by-Run
- 답: Define-and-Run(TF1)은 그래프를 먼저 정의·컴파일해 전역 최적화로 빠르지만 디버깅과 if/shape 같은 동적 제어가 어렵다. Define-by-Run(PyTorch eager)은 한 줄씩 실행해 디버깅이 쉽고 동적 제어가 쉽지만 과거·미래를 몰라 최적화가 어렵고 느리다.
- 위치: A§5 첫 줄 + B9
- 난이도: 쉬움

### Q8 [4_pytorch 2] torch.compile 4가지 기술
- 답: Dynamo=Python bytecode를 FX graph로 캡처(guard·fallback), AOTAutograd=backward를 미리 trace해 forward+backward joint graph 생성, PrimTorch=2000+ 연산자를 ~250 primitive로 줄임(벤더 구현 부담↓), Inductor=GPU Triton/CPU C++ 코드 생성과 fusion·memory planning·autotuning.
- 위치: A§5 torch.compile 줄 + A§9 + B9
- 난이도: 쉬움

### Q9 [4_pytorch 3] Dynamo guard와 fallback
- 답: 트레이싱은 지나온 경로만 기록하므로 if나 shape가 바뀌면 그래프가 틀릴 수 있다. 그래서 캐시된 그래프를 재사용하기 전에 guard로 HW·연산자·입출력 shape가 같은지 확인하고, 하나라도 다르면 느리지만 항상 정확한 eager로 fallback한다. 확인 오버헤드 때문에 torch.compile이 완벽히 빠를 수는 없다.
- 위치: A§5 "트레이싱 한계" + B9 + B10 마지막
- 난이도: 쉬움

### Q10 [5_dl 1] operator 하나씩 실행 시 문제 3가지와 해결
- 답: ① Python 해석·타입체크로 느림(interpreted) → 컴파일 ② 연산마다 DRAM↔GPU HBM 왕복으로 중복 scan/전송, 커널 launch 오버헤드 → operator fusion ③ HW마다 operator 구현·최적화 부담 → 컴파일러 자동 최적화(auto-tuning).
- 위치: A§6 "실행 모델 3문제→해법"
- 난이도: 쉬움

### Q11 [5_dl 3] TensorRT vertical/horizontal fusion, 불가 예
- 답: vertical은 순차 의존 연산을 합치는 것(Conv→Bias→ReLU), horizontal은 의존 없는 동종 연산을 합치는 것(launch 9→1). shape가 서로 다르면 합칠 수 없다(Inception의 max-pool 뒤).
- 위치: A§6 TensorRT 줄 + A§9 + B9 Fusion
- 난이도: 쉬움

### Q12 [5_dl 4] loop split/reorder/tiling, 연산량
- 답: reorder=loop 순서 변경, split=for를 둘로 쪼갬(16→4x4), tiling=작은 타일 단위로 반복. 모두 연산 수(MAC)는 같고 순서와 메모리 접근만 바뀌어 캐시·메모리 계층 활용(속도)이 달라진다. 연산량은 바꾸지 않는다.
- 위치: A§6 "loop 최적화" + A§10 "왜 loop 순서" + B9
- 난이도: 쉬움

### Q13 [6_opt 1] Rematerialization과 trade-off
- 답: forward 중 중간값 전부 저장 대신 일부만 checkpoint로 저장하고, backward에서 필요한 값은 가장 가까운 앞 checkpoint부터 재계산한다. 메모리는 sublinear로 줄지만 대가로 연산(시간)이 늘어난다(예: +1 forward, 약 +33%). "trade computation for memory", memoization의 반대.
- 위치: A§7 Rematerialization + B9 + B6
- 난이도: 쉬움

### Q14 [6_opt 2] static이 dynamic보다 유리한 이유, inplace 불가 경우
- 답: static은 compile time에 메모리 재사용을 계획해 runtime 판단·CPU 오버헤드가 없고, 같은 모델을 반복 실행하는 DL에서 최선이다(register allocation과 유사). dynamic은 runtime에 pool로 관리해 오버헤드가 있다. inplace는 값의 소비자가 2개 이상이면 불가능하다(덮어쓰면 다른 소비자가 못 읽음).
- 위치: A§7 첫 줄 + A§9 + B9 + B6
- 난이도: 쉬움

### Q15 [6_opt 4] pruning 후 GPU 속도 불변 이유, 해결 2개
- 답: GPU는 dense 연산이라 0도 그대로 계산하므로 속도 이득이 없고, 0을 그대로 저장하면 크기도 같다. sparse 포맷은 인덱싱이 느리고 병렬화가 어렵다. 해결: ① zero skipping HW(NPU) ② structured sparsity(GPU 32 단위 등 HW 단위로 통째로 0) (DeftNN, Deep Compression도 있음).
- 위치: A§7 Pruning + A§10 + B9
- 난이도: 쉬움

### Q16 [6_opt 5] Neurosurgeon 분할 기준
- 답: layer 단위로 mobile|cloud를 나누며, 앞쪽은 feature map이 커서 전송량이 많고 뒤쪽은 모바일 연산이 많으므로 둘의 trade-off로 정한다. 데이터가 줄어드는 pooling 뒤가 보통 유리하며, 네트워크 속도(5G/WiFi/LTE)·모델 구조·양쪽 연산 성능에 따라 최적점이 달라진다.
- 위치: A§7 엣지 줄 + A§10 + B9
- 난이도: 쉬움

### Q17 [7_npu 1] weight stationary와 NPU 유리 이유
- 답: WS는 weight를 PE/버퍼에 고정해 D램에서 한 번만 가져와 최대한 오래 재사용(temporal reuse)하고 입력·부분합이 움직이는 dataflow이다(출력은 부분합으로 여러 번 갱신). weight가 가장 많이 재사용되고 D램 접근이 ~200cycle로 비싸므로 데이터 이동이 줄어 NPU/TPU에 유리하다.
- 위치: A§8 Dataflow 줄 + A§10 "왜 NPU는 WS" + B8, B9
- 난이도: 쉬움

### Q18 [7_npu 3] temporal reuse vs spatial reuse
- 답: temporal reuse는 같은 데이터를 같은 소비자(연산기)가 시간에 걸쳐 여러 번 쓰는 것(버퍼에 보관). spatial reuse는 같은 데이터를 서로 다른 위치의 여러 연산기가 동시에 공유하는 것(예: weight를 여러 activation 연산기와 공유).
- 위치: A§8 + A§9 + B9
- 난이도: 쉬움

### Q19 [7_npu 4] adder tree vs systolic accumulation
- 답: adder tree는 NVDLA(NVIDIA) 방식으로 곱을 동시에 하고 트리로 합쳐 1cycle, 프로그래밍이 쉽지만 트리·전선 때문에 확장이 어렵다(폭 8~64). systolic accumulation은 TPU(Google) 방식으로 부분합을 매 cycle 이웃 PE로 넘기는 파이프라인이라 첫 결과까지 지연이 있으나 이후 매 cycle 출력, 짧은 연결이라 확장성이 좋고(폭 8~256) 타이밍 때문에 프로그래밍이 어렵다.
- 위치: A§8 Spatial-K 줄 + A§9 + B8
- 난이도: 쉬움

### Q20 [7_npu 5] NPU의 instruction decoding이 단순한 이유, 연산기 외 가장 중요한 요소
- 답: NPU는 명령어가 약 5개(conv/GEMM, element-wise, load/store)뿐이라 제어가 단순해 디코딩 로직이 작고 전력·면적을 연산에 쓸 수 있다. 연산기 외 가장 중요한 요소는 메모리/버퍼(weight·unified·accumulator 버퍼, double buffering)이며 TPU 칩 면적도 연산 array보다 버퍼가 대부분이다.
- 위치: A§8 "NPU 최적화 3축", "메모리" 줄 + B9
- 난이도: 쉬움

## 계산 문제 (자작)

### C1 [FP 변환] -6.75를 FP16 비트로
- 풀이: 부호 1. 6.75=110.11₂=1.1011×2². 지수 저장값 E=2+15=17=10001₂. 가수=1011 뒤를 0 채워 10비트 1011000000.
- 답: 1 10001 1011000000
- 위치: B1 5단계 + B2 bias(FP16 15)
- 난이도: 쉬움

### C2 [양자화 S·Z·q] 범위 [-2,6], INT8 unsigned(0~255)에서 S, Z, r=1.5의 q와 복원값
- 풀이: S=(6-(-2))/255=8/255=0.031373. Z=round(-rmin/S)=round(2/0.031373)=round(63.75)=64. q=round(1.5/S)+Z=round(47.81)+64=48+64=112. 복원 r'=S(q-Z)=0.031373×48=1.506(오차 0.006≤S/2).
- 답: S≈0.0314, Z=64, q=112, 복원≈1.506
- 위치: A§2 + B4 공식
- 난이도: 쉬움

### C3 [conv 크기·MAC] 입력 32x32, C=8, 필터 5x5, K=16, stride 1, pad 2, N=1
- 풀이: P=(32-5+4)/1+1=32=Q. MAC=N·K·P·Q·C·R·S=1·16·32·32·8·5·5=3,276,800. weight수=K·C·R·S=16·8·25=3,200.
- 답: 출력 32x32(16채널), MAC 3,276,800, weight 3,200
- 위치: A§3 Conv 크기 + B6 표 + B10
- 난이도: 쉬움

### C4 [사이클 비교] Winograd 곱6덧4 vs 곱4덧12 shift2에서 곱 8cycle, 덧 1cycle, shift 1cycle
- 풀이: direct=6×8+4×1=52. Winograd=4×8+12×1+2×1=46. (덧12 중 weight 변환분은 미리 계산 가능하나 여기서는 포함.)
- 답: direct 52 vs Winograd 46 → Winograd가 6cycle 이득(곱이 느린 HW라 이득; 곱이 2cycle 수준이면 손해)
- 위치: A§3 Winograd 줄 + B6 Winograd 1D
- 난이도: 보통(B6 공식 속에 숨어 있음)

### C5 [dataflow loop 변환] for n { for k { for c { O[n][k] += I[n][c]*W[k][c]; }}} 의 dataflow와 WS로 변환
- 풀이: 바깥 loop가 출력 인덱스(n,k)이고 c는 안쪽에서 누적 → 출력 고정(OS). 규칙: 고정할 데이터(weight W[k][c])의 인덱스를 가장 바깥으로. 
- 답: OS. WS: for k { for c { for n { O[n][k] += I[n][c]*W[k][c]; }}} (k,c를 바깥으로, W[k][c]를 고정하고 n을 안쪽에서 흘림)
- 위치: A§8 변환 규칙 + B8 + B10
- 난이도: 쉬움

### C6 [메모리 크기] 13B 파라미터 모델: FP16 weight 크기, INT4 크기, FP32 학습 시 weight+gradient+momentum
- 풀이: 크기=파라미터×바이트. FP16 13e9×2=26GB, INT4 13e9×0.5=6.5GB. FP32 학습: weight 52GB+gradient 52GB+v 52GB=156GB (activation 제외).
- 답: 26GB / 6.5GB / 156GB
- 위치: B 공식 "크기" 줄, B6 GD/Momentum 메모리
- 난이도: 보통


## 채점 근거 요약
채점 시 by-slide 모범답안(A.) 20개를 읽고 비교했고, 계산 6개는 python으로 재계산해 일치 확인.

