# 6_optimization (AI System Optimization, 6. Optimizations for Hardware Backends) 강의별 정리

PDF: `Week9/6_optimization__ai_system_opt_2026.pdf` (53쪽, Yongjun Park, 2026 Fall)
표기: 녹취 `W주차 교시 MM:SS`. 자동전사 오인식은 문맥으로 교정했고, 추정이 섞인 부분은 "(추정)"으로 표시.

## 이 PDF를 설명한 녹취
| 녹취 | 구간 | 대응 쪽 |
|---|---|---|
| Week4 1교시 | 12:53-18:38 (일부 07:27-12:53 배경) | p.15-16 내용(Rematerialization 첫 소개, 슬라이드는 미제시) |
| Week5 | 10:18-12:21 | p.15-16 내용 복습(슬라이드 미제시) |
| Week9 2교시 | 21:02-끝(40:22) | p.2-12, p.15-16 (p.13-14는 스킵) |
| Week10 1교시 | 04:12-37:26 | p.15-16, p.18-21 |
| Week10 2교시 | 00:00-38:31 | p.22-27, p.34-45 |
| Week11 1교시 | 13:55-26:43 | p.47-50 |

시험 정보(Week10 1교시 00:59-04:12): 11월 16일 중간고사, 간단히 볼 것. "한 문제 정도, 제목은 수업 시간에 얘기했던 것 관련해 간단히 설명하라" 형태(Week10 1교시 03:00-04:12). Week11 2교시 39:21 이후에 시험 범위 종료를 안내함(NPU까지, 본 PDF 외).

---

## p.1 표지 / p.2 Memory Optimization (섹션 표지)
- 슬라이드: 제목, "Memory Optimization" 섹션 표지.
- 설명(W9 2교시 21:02-26:17): 요즘은 메모리를 최소화하며 쓰는 것이 중요. 서버용 GPU는 연산 코어보다 메모리가 많고, 게이머용은 반대. 같은 성능의 모델을 돌릴 때 메모리를 얼마나 잘 활용하는가가 연구에서 중요. 지난번에 한 operator fusion·quantization 위에, 이번에는 그래프를 만들면 activation 수·메모리 사용량을 줄일 수 있다는 흐름(곱하기 1 같은 불필요 연산 제거)으로 소개.
- 강조: "메모리 사용량을 잘 계획하는 것"이 이번 단원의 핵심 축.

## p.3 Solving Memory Problem using Automatic Differentiation
- 슬라이드: DNN이 갈수록 깊어짐(ResNet-1k on CIFAR-10, ResNet-200 on ImageNet, 긴 시퀀스 LSTM). 모델 최대 크기는 대상 HW의 RAM(예 Titan X 12G)에 제한. 해법은 그래프 수준 메모리 최적화(autodiff).
- 설명(W9 2교시 26:17-29:17): 메모리 플래닝은 사실 40년 전부터 있던 컴파일러의 instruction scheduling/register allocation과 같은 문제. TensorFlow Lite, TensorRT 등도 메모리 플래닝이 중요. 특히 엣지는 칩 안의 메모리에 다 못 넣으면 출구가 없음. 서버는 GPU 메모리가 터져도 호스트 DRAM, 그다음 디스크로 갈 수 있지만, 엣지(예 핸드폰)는 DRAM을 다른 프로세스와 같이 써서 훨씬 좁아 더 잘 해야 함.
- 강조: 엣지는 메모리 초과 시 "더 갈 데가 없다"(교수님 표현).

## p.4-6 Build an Executor based on Graph (exp(a*b+3))
- 슬라이드: 그래프 exp(a*b+3)에 대해 executor 구성. p.5는 중간 결과마다 임시 메모리 할당(색으로 구분), p.6은 topological order로 실행, "Memory size is linear to # of OPs". 값 예: a=4,b=8 -> 32 -> 35 -> exp(35).
- 설명(W9 2교시 29:17-30:33): 모델을 operation 그래프로 만들고 각 입출력을 어디에 저장할지 정해야 함. 단순하게 하면 중간값마다 공간을 하나씩 두어 3개가 필요. 하지만 그래프를 알고 있으므로(과거와 현재를 안다) 어떤 값이 더 이상 쓰이지 않는지 알 수 있음. 이를 liveness 분석이라 부른다(컴파일러에서 많이 쓰는 개념).
- 강조: 그래프를 안다는 것이 곧 "값이 언제까지 필요한지" 알 수 있다는 뜻.

## p.7-9 Dynamic Memory Allocation
- 슬라이드: 필요할 때 할당하고, 쓰지 않는 메모리는 재활용(Memory Pool). 같은 그래프로 단계별 진행.
- 설명(W9 2교시 30:33-31:55, 33:41-34:34): 프로그램을 돌리는 데 필요한 메모리를 pool로 만들어 놓고 필요할 때 쓰는 것이 memory pooling. 두 번째 계산 후 필요 없어진 공간은 pool에 반납(아직 버리진 않음)하고, 다음 계산 결과를 새 공간이 아니라 그 자리에 넣음. 원래 3개 공간이 필요하던 것이 2개로 줄 수 있음. 그래서 GPU에 2개만 들어갈 공간이 있어도 돌릴 수 있게 됨. Dynamic은 runtime에 CPU가 생각해야 하므로 오버헤드가 있다. 같은 모델을 계속 돌리므로 static으로 할 수 있으면 static이 최선.
- 강조: "Static은 compile time에 정하고, Dynamic은 runtime에 생각한다." dynamic은 오버헤드가 있다는 점.

## p.10 Static Memory Allocation
- 슬라이드: 컴파일 타임에 재사용을 미리 계획. 컴파일러의 register allocation과 유사. 공통 패턴 두 가지: Inplace(결과를 입력에 저장), Normal Sharing(더 이상 필요 없는 메모리 재사용).
- 설명(W9 2교시 34:34-35:27, 26:17-29:17): static은 memory pool조차 만들지 않고, 컴파일 시점에 "여기 오면 이건 필요 없으니 저것과 같은 메모리를 쓰자"를 정해서 두 개만 만들어 매핑. 가능하면 메모리를 가장 효율적으로 쓸 수 있다. register allocation과 같은 계열이라고 연결함.
- 강조: 메모리 계획은 register allocation과 같은 문제(교수님이 반복해서 연결).

## p.11 Inplace Optimization
- 슬라이드: 결과를 입력에 저장. 최종 결과만 필요할 때 올바르게 동작. 질문: 어떤 연산은 inplace 불가? 답: consumer가 둘 이상이면 inplace 불가(예 mul 결과를 log와 add 둘이 쓰는 경우).
- 설명: 녹취에 inplace 조건(소비자 수)을 직접 설명하는 구간은 확인되지 않음. W9 2교시 30:33-31:55의 "다 쓰고 나면 그 자리에 덮어쓴다" 설명과 관련됨(추정).
- 시험 단서: 슬라이드의 질문-답(consumer가 2개 이상이면 inplace 불가)은 그대로 외울 것.

## p.12 Normal Memory Sharing
- 슬라이드: 더 이상 필요 없는 메모리 재사용. 그래프 a,b,mul,log,add,exp(3,4,8 노드).
- 설명(W9 2교시 33:41-36:35): 메모리 sharing도 가능하고, 이렇게 계획하면 모델을 돌릴 때 필요한 최소 메모리량을 산정할 수 있다. 이때 나오는 정보가 peak memory usage. 모델의 weight와 activation을 단순 합한 것이 아니라 효율적으로 돌릴 때 어느 한 시점에 최대로 쓰는 메모리 양이며, 이것이 시스템 메모리보다 작아야 모델이 들어간다. TensorFlow Lite 등이 이를 중시. 작은 엣지에서는 "돌릴 수 있는가, 돌릴 수 있지만 메모리가 모자라 중간에 swap으로 느려지는가"를 산정하는 것이 중요.
- 추가(W9 2교시 31:55-33:32): weight는 계속 있어야 하므로 GPU에 상주, 메모리 풀링 대상은 주로 activation. LLM에서는 weight, 입력에 더해 KV cache도 필요해서 activation에 쓸 공간이 생각보다 부족. 그래서 양자화 모델(weight를 줄인 것)을 쓰는 것이며, weight를 넣었다 뺐다 하면 매우 느려져서 차라리 GPU 둘에 weight를 나눠 넣고 activation이 흐르게 하는 pipeline stage 방식을 쓴다.
- 강조: peak memory 개념(무엇이고 왜 중요한지).

## p.13 Memory Planning (Algorithm) / p.14 Concurrency Consideration
- 슬라이드: 제목만 있는 표지형(본문 없음).
- 설명(W9 2교시 36:35-36:55): "그다음에 메모리 플래닝 이런 것들이 더 중요한데 그럼 넘어가고요"라며 스킵. 알고리즘 세부와 concurrency는 강의 미다룸.
- 강의 미다룸 (스킵 언급만 있음).

## p.15 Trade Computation with Memory (Important!) - Rematerialization
- 슬라이드: 메모리 제약이 심할 때 일부 중간 결과만 저장하고, gradient 계산 때 checkpoint에서 재계산. Sublinear memory complexity 달성 가능. 그림: Forward/Backward, Saved / Not Saved(will be recomputed). 슬라이드 제목에 "(Important!)".
- 설명(W4 1교시 12:53-18:38; W9 2교시 36:55-40:22; W10 1교시 04:12-08:31 복습):
  - 배경(Memoization, W4 07:27-12:53): 연산이 느리고 메모리가 빠르면 연산을 look-up table(메모리 연산)로 바꾼다. 이를 memoization이라 하며 전통적 최적화. 지금은 연산이 빠르고 메모리가 부족한 시대라 정반대의 최적화가 중요.
  - 문제(W9 37:44, W4 13:56-15:49): 학습은 forward 후 backward를 하며 forward의 중간값이 backward에서 쓰이므로 모두 GPU 메모리에 있어야 함. 앞에서 빨리 계산한 값일수록 마지막까지 살아 있어야 해서 메모리 80GB인데 160GB가 필요해지는 식의 문제(W4).
  - 해법: forward에서 중간 몇 개만 checkpoint로 저장하고 나머지는 저장하지 않음. backward 중 필요한 값이 없으면 가장 가까운 앞쪽 checkpoint부터 다시 계산해 복구한 뒤 그 구간의 backward를 진행, 그다음 구간도 같은 방식으로 반복(W9 38:30-39:23).
  - 대가: 중복 계산이 늘어 계산 오버헤드가 커지고 느려진다. 그래도 GPU 2개로 나눠 데이터를 주고받는 비용보다 그때그때 더 계산하는 쪽이 속도 저하가 훨씬 적어서 이 방법을 쓴다(W9 39:23-40:22). 이를 rematerialization이라 부른다.
  - 교수님 정리(W10 05:03-06:59): "trade computation for memory"는 전통적 최적화(메모리 사용해 연산 줄임)의 반대 최적화이며, 요즘 세상에서 소중하다. "차라리 두 번 계산하자"는 상식적이지 않지만 중요. 구글이 분산 학습에서 중요하게 다뤘다고 언급(W10 06:59).
  - W5 10:18-12:21 복습: 연산 능력과 메모리는 밸런스가 맞을 수 없고, 더 부족한 쪽에 맞춰 최적화한다. 메모리가 남으면 memoization(저장), 메모리가 부족하면 일부만 저장하고 재계산.
  - W9 40:22: "메모리 양은 내가 아무리 부자여도 무조건 부족하다"(모델 크기에 상대적이므로).
- 강조: 교수님이 "오늘 제일 중요한 것"(W9 36:55 부근)이라고 직접 말함. 슬라이드에도 (Important!) 표시. 시험 출제 가능성 높음(추정 근거: 슬라이드 표시 + 발언 + 반복 복습).

## p.16 Memory optimized gradient graph generation
- 슬라이드: forward path를 mirror하여 gradient 계산 시 일어나는 재계산을 표현. 사용자가 mirror factor로 결과를 버릴지(drop) 유지할지(keep) 조절.
- 설명(W10 1교시 06:59-18:26): rematerialization을 구현하는 방법이 "실행 중 동적으로 판단"하는 것이 아니라 그래프를 바꾸는 것만으로 가능. 그래프로 만들면 CPU가 다음에 뭘 할지 생각할 필요가 없고(각 노드는 이웃이 준비되면 무조건 실행) CPU 오버헤드 없이 GPU를 계속 쓸 수 있음. autodiff로 forward+backward를 하나의 그래프(training graph)로 만든다.
  - before/after 그래프 읽는 법: 노드 색은 메모리 저장소 하나를 뜻함(coloring). before는 6색(독립 저장소 6개 필요), after는 4색이므로 메모리 사용량이 줄었음을 알 수 있다. 노드 수는 늘었으므로(같은 계산을 두 번 하는 노드 존재, "초록색 계산을 두 번") 연산량이 늘었음을 알 수 있다. 체크포인트 노드는 after 그래프에서 별도 색으로 표시됨(교수님은 "2개: 살색과 빨간색"이라고 설명, 그림 기준).
  - GPU 메모리가 3개분만 있다고 가정하면 보통은 GPU 2개로 나눠 분산 학습하지만, 데이터 전송이 오래 걸려 분산 학습을 싫어한다. 그래서 느려도 GPU 1개로 하려고 rematerialization을 쓴다(최대 4개 저장).
- 강조: "그래프의 색 개수 = 필요한 메모리 저장소 수, 노드 수 = 연산량"으로 before/after를 비교하는 문제가 가능(추정).

## p.17 Conclusion so Far
- 슬라이드: 계산 그래프는 의존성 고려에 효과적. 메모리 할당은 concurrency와 메모리 제약을 고려해 조심스럽게. 재계산과 메모리 사이에 tradeoff(성능 손실이 있지만 sublinear memory plan 가능).
- 설명: 슬라이드 자체를 읽는 구간은 없음(W10 1교시 18:26-21:16에서 메모리 중요성 잡담). 그 잡담 내용: 지금은 메모리가 소중해서 이 최적화를 하지만 언제 바뀔지 모른다. sparse attention, sliding window 등으로 같은 성능의 모델에 필요한 메모리가 크게 줄고 있고, 이에 따라 메모리가 덜 중요해질 수도, 더 큰 일을 하려고 더 쓸 수도 있어 미래는 모른다. (W10 18:26-21:16)

## p.18-20 Network Pruning (p.18 섹션 표지, p.19-20 Han et al., NIPS 2015)
- 슬라이드: |Weights| > Threshold인 weight만 남김. p.19에 6x6 weight 행렬과 그 비제로값만 모은 압축 표현("Computation and storage" 감소). p.20은 그림 위주 슬라이드(Learning both weights and connections).
- 설명(W10 1교시 21:16-26:07):
  - pruning = 가지치기. edge를 없애 계산을 덜 하고 데이터 전송도 줄임. 수학적으로는 weight에 0을 곱하는 것.
  - 문제: 0으로 만든 weight는 정확도를 떨어뜨림 -> 해결: 작은 weight부터 0으로 만들고 retrain/fine-tune으로 나머지 weight를 조정해 정확도 회복(3이었던 값이 3.2가 되는 식).
  - 맹점: GPU에서는 dense matrix 연산으로 계산하므로 0이 많아도 연산 시간이 똑같다. 메모리 크기도 0을 그대로 저장하면 같음. 즉 정확도만 떨어지고 속도 이득이 없음.
  - 교수님 결론: 이럴 바에는 quantization(16bit -> 8bit, 4bit)이 낫다고 하며, 그래서 요즘은 pruning보다 quantization이 뜬다.
- 반복 prune + retrain(W10 2교시 02:41-04:25, p.20 연관(추정)): 몇 %씩 없애고 retrain, 또 없애는 방식을 반복하면 90% 정도까지 정확도를 유지한다. 하지만 GPU에서 돌리면 sparse 연산이 매우 느려 속도는 더 느려진다. 메모리 용량은 줄일 수 있는 장점은 있다.
- 강조: "pruning은 weight 수를 줄이지만 dense HW에서는 속도가 안 빨라진다"가 핵심.

## p.19 관련 구두 확장: Zero skipping, Sparse 포맷(슬라이드에 직접 없음, W10 1교시 26:07-37:26)
- 속도를 빠르게 하려면 HW가 이를 알아야 함. 곱의 한쪽이 0이면 multiplier를 끄고 계산을 건너뛰는 logic(zero skipping)을 HW에 넣어야 하는데 GPU는 뭉텅이로 계산해서 넣을 수도 없고 넣어도 빨라지지 않음. 그래서 NPU 연구가 많았다(한동안 top 학회의 상당수가 zero skipping 논문이었다고 언급).
- 메모리를 줄이려면 0이 아닌 값만 저장하는 sparse matrix 포맷(row index, column index, value). 예: 6x6=36개 저장이 필요한 dense 행렬이 비제로 11개 x 3 = 33개가 되어 거의 안 줄어듦. 진짜 매우 sparse해야만 저장 이득이 있다.
- sparse 포맷 연산은 어느 원소가 어디 있는지 찾아가야 해서(인덱싱) 느리고, 병렬화가 어려우며 GPU에서 최악이다. 그래서 pruning으로 sparse 네트워크를 만들어 속도와 저장을 동시에 잡는 것은 아직 거의 안 쓰인다. 이것만 잘 돌리는 NPU를 만드는 회사가 있기는 함. sparse attention도 sparse 포맷을 쓰는 것은 아님.
- 교수님 요약(W10 37:26): 컴퓨테이션과 스토리지를 줄이는 것은 맞지만 인덱싱이 오래 걸리고 병렬화가 안 되는 문제가 있다(CNN, LLM 모두 비슷).
- 시험 단서: pruning의 장단점(속도 vs 저장, 인덱싱/병렬화 문제)은 교수님이 "네트워크 pruning의 기본적인 장단점"이라고 정리.

## p.21 Questions on Pruning
- 슬라이드: 파라미터 수가 올바른 지표인가? 간접 지표: 파라미터 수, MAC 수. 직접 지표: latency, energy consumption. 직접 지표는 HW 의존적.
- 설명(W10 2교시 07:03-09:04): pruning의 목적은 weight(edge)를 0으로 만드는 것이지만 weight 수를 줄인다고 속도가 무조건 빨라지지 않고 메모리 크기도 안 줄 수 있다. 목표(에너지, 속도 등)에 맞게 pruning해야 하고, 그 장점을 HW가 가져갈 수 있어야 한다. 슬라이드의 간접/직접 지표 구분을 직접 읽지는 않았지만 같은 취지(추정).
- 강조: "목표에 맞춰 pruning"해야 한다는 메시지.

## p.22-25 Deep Compression (Han et al., ICLR 2016)
- 슬라이드: Pruning + Trained Quantization + Huffman coding 3단계. p.23 connection prune, p.24 weight sharing(k-means로 layer별 공유 weight 결정 후 shared weight로 fine-tune), p.25 그림.
- 설명(W10 2교시 04:25-07:03): pruning으로 10%만 남겨도(90% 제거) GPU에서 느리므로 quantization을 추가(16bit -> 8 또는 4bit, 대략 3배 이상 더 감소). 그다음 자주 쓰는 값을 모은 codebook을 만들고 weight를 codebook 인덱스로 인코딩(그림에서 weight를 centroid 값으로 바꾸고 평균값을 저장해 불러오는 방식)하면 크기를 더 줄임. 이 연구실(송한 교수 계열)이 CNN에 처음 한 유명한 논문. 새 모델(diffusion, LLM)이 나와도 같은 기법을 적용해 논문을 낸다고 언급.
- 강조: 유명한 논문이므로 "pruning + quantization + codebook 인코딩" 구성은 알아둘 것. 코드북 = 간단한 look-up table(교수님 표현).

## p.26 Energy-aware Pruning (CVPR 2017)
- 슬라이드: 에너지 추정에 기반해 직접 prune.
- 설명(W10 2교시 07:03-09:04): 지금까지는 weight를 확 줄이면 좋겠다고 생각했지만 그렇지 않다. pruning 시 실제 에너지 소모를 함께 고민해, 자를 수 있는 후보 중 에너지 소모량을 줄일 수 있을 것 같은 것을 우선 제거해야 에너지 감소와 직접 연결된다. 세부 방법은 중요하지 않다고 직접 말함(2017년 논문). 핵심 메시지는 "자신의 목표에 맞춰서 pruning해야 한다".

## p.27 Structured Sparsity (NIPS 2016)
- 슬라이드: Unstructured sparsity는 speedup으로 직접 이어지지 않음. Structured sparsity.
- 설명(W10 2교시 09:04-11:58): 모든 HW는 구조적 제약이 있다. GPU는 32개가 항상 같이 도는데 32개 중 절반을 0으로 만들어도 속도가 안 빨라진다(정확도만 하락). 그래서 32개 단위로 통째로 줄이거나 안 줄이는 것이 최선. 이처럼 HW 구조에 맞춘 sparsity를 structured sparsity라 한다. CPU는 벡터 단위 8개씩이면 8개 단위로, GPU는 32개 단위로 맞춘다. "structure는 하드웨어의 구조를 말한다."
- 강조: unstructured vs structured 구분과 "단위는 HW SIMD/warp 폭에 맞춘다"는 점(GPU 32, CPU 벡터 8).

## p.28-33 HW-Aware Pruning Example: Scalpel (ISCA 2017), CPU vs GPU 리뷰(p.29)
- 슬라이드: SIMD는 sparse matrix-vector 곱에 비효율적. SIMD width=2 가정, 비제로만 저장하면 SIMD가 다 안 채워지고 column index 저장이 추가됨(p.30). 해법은 SIMD 폭 단위로 weight를 grouping하고(RMS로 group 중요도 계산, 임계값 미만 group 제거, p.31-32) SIMD 활용률 향상, index 감소. ARM Cortex-M4에서 traditional pruning 대비 SIMD-aware pruning이 relative exec. time 개선(p.33, 슬라이드 수치 68% / 48%). p.29는 CPU vs GPU 단순 구조 비교.
- 설명: Scalpel 논문 자체는 녹취에서 언급되지 않음. W10 2교시 09:04-11:58의 structured sparsity(HW 벡터 폭 단위로 pruning)가 같은 개념.
- 강의 미다룸 (세부 슬라이드는 설명 없음, 개념은 p.27 설명으로 대체).

## p.34-36 DeftNN (MICRO 2017)
- 슬라이드: pruned DNN이 전체 성능을 못 높이는 문제(불규칙 연산, on-chip memory bandwidth 미고려). 해법은 Synapse Vector Elimination과 Near-compute Data Fission(발표에서는 앞의 것에 집중). 절차: synapse reordering, matrix truncation, scale adjustment. p.36은 효과 그래프.
- 설명(W10 2교시 11:58-18:27): sparse를 그대로 sparse 포맷으로 계산하면 인덱스 저장/탐색 때문에 느리다는 앞의 문제를 이어받음. DeftNN은 sparse하게 만들되 dense 형태로 계산하도록 한다. weight를 한 개씩 날리지 않고 일정 단위(벡터/synapse vector)로 날리고, 남은 비제로 벡터들을 모아(reordering) 작은 dense 행렬로 만들어(truncation) GPU가 잘 처리하게 함. 입력 쪽 벡터도 없애 작아진 두 행렬을 곱하므로 훨씬 빠르다. 곱셈은 순서가 바뀌어도 reduction만 맞으면 동일하다는 설명(scale adjustment 단계는 직접 언급 없음). 교수님은 "sparse한 것을 structured하게 생각해 작은 dense 행렬로 바꾸는 점이 의미 있다"고 평가.
- 참고(W10 18:27-19:59, 잡담): 프레임워크 밑의 GPU 커널(FlashAttention 등)은 어셈블리 수준까지 극단적으로 최적화되어 있다.
- 강조: "sparse지만 dense 형태로 계산" 아이디어.

## p.37 Optimization on Edge (섹션 표지)
- 설명(W10 2교시 19:59-24:04): 엣지 컴퓨팅은 과거의 임베디드 컴퓨팅, IoT를 거쳐 나온 용어(마케팅 흐름). 엣지에서 ML을 돌리는 진짜 이유로 보안(교수님은 "이미 많이 깨져 있다"며 회의적), 그리고 제조사 입장에서 서버(데이터센터) 유지 비용이 크다는 점을 듦(교수님 의견). 그러나 엣지에서 다 돌릴 수는 없어 일부만 계산하고 서버로 보내는 방식이 나옴(원본 사진을 그대로 보내지 않아도 되는 장점도 언급).
- 참고(W10 21:11): 엣지/IoT 잡담 중 "시험 범위가 줄어드니 딴소리 해도 좋다"는 농담.

## p.38-39 Neurosurgeon (ASPLOS 2017)
- 슬라이드: cloud-only(연산 성능 좋음, 통신 오버헤드 큼) vs mobile-only(통신 적음, 연산 성능 낮음). Neurosurgeon은 DNN을 layer 단위로 mobile과 datacenter 사이에서 자동 분할. p.39는 효과 그래프.
- 설명(W10 2교시 24:04-32:25): 모델을 중간에서 잘라 앞부분은 핸드폰, 뒷부분은 서버가 계산. 어디서 자를지는 두 요소의 trade-off. 서버가 훨씬 빠르므로 빨리 보내는 게 유리하지만, 앞쪽 layer일수록 feature map이 커서 보낼 데이터가 많음(처음엔 커졌다가 점점 작아지는 모델 형태). 그래서 data가 어느 정도 줄어든 중간쯤에서 자르는 게 최적이며, 네트워크 속도(5G, WiFi, LTE), 모델 구조, 모바일/서버 연산 능력에 따라 최적 분할점이 달라진다. CNN에서는 pooling(특히 max pooling) 뒤에서 자르는 것이 유리(데이터량이 가장 줄어드는 곳). 논문 이름이 "뉴로서전(neurosurgeon)"이라 신경망을 자르는 이름이 좋다고 언급.
- 강조: 분할점 결정 = 통신량 vs 연산 시간 trade-off, 변수는 네트워크 속도/모델 구조/양쪽 연산 능력. pooling 뒤에서 자르면 유리.

## p.40-42 Adaptive Parallel Execution of DNNs on Heterogeneous Edge Devices (SEC'19) / p.41 Review: Parallelism on Inference
- 슬라이드: 가벼운 edge 장치 여러 개에서 fine-grained model parallelism은 통신 오버헤드 과다. fused-layer 단위 병렬화, 컴퓨팅 자원과 네트워크 상태를 고려한 협력 CNN 가속, dynamic programming 탐색으로 최적 분할/병렬화 결정, 성능 모델링에 linear regression. p.41은 비병렬 layer 모델의 병렬화 방법으로 layer partitioning.
- 설명(W10 2교시 32:25-33:50): 이 논문은 직접 설명되지 않음. 대신 집 안의 여러 작은 전자제품이 모여 큰 일을 하는 개념(fog computing, 구름보다 작은 수증기에서 이름 붙인 마케팅 용어)을 언급하고 넘어감(p.40-42와의 대응은 추정).
- 강의 미다룸 (논문 내용 설명 없음, fog computing 개념만).

## p.43-45 SIEVE: Speculative Inference on the Edge with Versatile Exportation (DAC'20)
- 슬라이드: 항상 우월한 방식이 없음(cloud-only, mobile-only 각각 상황에 따라 좋음). speculative hybrid server-edge system: speculative CNN(작은 모델)과 original CNN 중 선택(CNN Selector), 잘못된 speculation은 Misspeculation Detector로 탐지/복구. p.45는 normalized latency 비교(cloud-only, mobile-only, speculative CNN, data transfer).
- 설명(W10 2교시 33:50-38:31): 요즘 decoding에서 가장 핫한 것이 speculative decoding. speculation은 100% 확신이 없어도 맞을 것 같은 것을 먼저 실행해 보고 맞으면 유지, 틀리면 버리는 것(의존성이 있을 때 뒤를 기다리지 않고 먼저 실행). SIEVE에서는 큰 모델을 작은 모델로 distillation해 두고, 엣지에서 작은 모델이 먼저 추론해 답을 낸다. 맞아 보이면 끝내고, 마지막에 detector가 speculation이 맞았는지 체크해 틀리면 큰 모델로 돌려 결과를 가져온다. 작은 모델이므로 엣지에서도 빠르다. 성공 확률(speculation이 맞을 확률)이 높아야 이득. 예시: 옛 챗봇이 쓰던 글을 지우고 바꿔치기하던 것과 같은 개념으로 비유.
- 강조: speculation의 핵심은 "성공 확률이 높아야 이득", 틀릴 때를 대비한 검증/복구 장치 필요.

## p.46 Optimization on CPUs (섹션 표지) ~ p.51 Optimizing CNN Model Inference on CPUs (NeoCPU, USENIX ATC'19)
- 슬라이드:
  - p.47 동기: CPU 추론도 여전히 중요(이미 존재하는 CPU가 많음). 기존 연구는 단일 operator 가속에 집중 -> tensor-level과 graph-level 공동 최적화.
  - p.48 단일 thread 최적화(dimension ordering, register blocking, 블록 크기/레지스터 수/loop unroll을 template로 구성) + thread-level 병렬화(코어 수만큼 커스텀 thread pool).
  - p.49 layout transformation 제거: 연산을 layout-oblivious(ReLU, Softmax), layout-tolerant(Conv, BatchNorm, Pooling), layout-dependent(Flatten, Reshape)로 분류하고 필요 시 LayoutTransform 노드 삽입.
  - p.50 local search(각 conv의 schedule 후보를 (ic_bn, oc_bn, reg_n, unroll_ker) 튜플로 표현, 모든 조합 측정) 후 global search(후보를 조합해 end-to-end 최적 선택).
  - p.51 성능: 다양한 클라우드/엣지 CPU에서 경쟁력 있는 성능과 확장성.
- 설명(W10 2교시 38:31-끝, W11 1교시 13:55-26:43):
  - W10 끝: CPU 추론 최적화는 다음 시간에 하겠다고 예고만 하고 종료(p.46).
  - W11 13:55-19:19(p.47): 이 논문의 배경 얘기. 아마존 엔지니어들이 CPU 서버가 놀고 있어서 그것으로 추론을 돌리려고 열심히 최적화한 연구. GPU 하나 대비 CPU 4개 정도면 비슷하게 갈 수 있다는 주장. 교수님은 최적화 논문은 GPU에서 vLLM 등 최신 프레임워크 대비 최소 10% 빨라야 리뷰어가 받아주기 때문에 CPU 추론은 GPU보다 느려서 게재가 어렵다고 설명(논문 인트로가 "왜 CPU에서 해야 하는가"를 구구절절 설명하는 이유).
  - W11 19:19-20:07(p.48): CPU는 GPU의 massive parallel 모델과 달리 single thread 최적화가 기본이고, 그에 더해 thread-level parallelism도 한다.
  - W11 20:07-23:55(p.49-50): 딥러닝 컴파일러/프레임워크는 operator별로 최적화하고 fusion도 하지만, operator 하나만 볼 때 최적인 configuration(local optimum)을 각각 고르면 전체로는 최적이 아닐 수 있다. 어떤 conv에게는 최적이 아닌 configuration이라도 합쳐 보면 전체 속도가 더 빠른 global optimum이 있다. 이유: 앞 conv의 출력 tensor layout과 뒤 conv의 입력 layout이 다르면 중간에 memory copy로 layout을 바꾸는 추가 작업이 들기 때문(thread mapping 불일치도 있음). 따라서 여러 operator를 함께 봐야 최적 execution plan을 세울 수 있다는 것이 "중요한 insight"라고 평가.
  - W11 23:55-26:43(p.50): 이렇게 하면 탐색 공간(search space)이 폭증한다(6개 x 6개 x 6개 조합). 그래서 search, auto-tuning이 훨씬 어려워진다. attention block 같은 큰 블록은 더 어렵다. FlashAttention 같은 논문 이름만 언급.
- 강조: "local optimum의 합 != global optimum"과 그 이유(layout 불일치로 인한 memory copy), 그리고 탐색 공간 폭증.
- 시험 단서: W11 후반에 시험 범위 종료 안내가 있었고, p.47-51이 시험에 들어가는지는 녹취에서 직접 확인되지 않음(W10에서는 p.46 이후는 "다음 시간"으로 미룸).

## p.52 References / p.53 Questions?
- 강의 미다룸.

---

## 핵심 개념 (10개 이내)
1. 그래프 기반 executor: 연산 그래프를 topological order로 실행하며 노드마다 임시 메모리를 쓰면 메모리가 연산 수에 비례(linear).
2. Liveness: 그래프를 알면 값이 언제까지 필요한지 알 수 있어 이후 메모리 재사용 가능.
3. Dynamic vs Static memory allocation: dynamic(memory pool, runtime에 재활용, 오버헤드) vs static(compile time에 계획, register allocation과 유사, 가능하면 항상 static).
4. Inplace와 Normal sharing: inplace는 consumer가 둘 이상이면 불가.
5. Peak memory usage: weight + activation 합이 아니라 한 시점의 최대 사용량. 이것이 시스템 메모리보다 작아야 모델이 들어감.
6. Rematerialization(= trade computation for memory): checkpoint만 저장, backward 시 재계산, sublinear memory, 대신 연산 증가. memoization의 반대 최적화.
7. 그래프로 rematerialization 구현: before/after 그래프에서 색(메모리 저장소) 수 감소, 노드 수(연산) 증가.
8. Pruning의 한계: dense HW에서는 속도 이득 없음, sparse 포맷은 인덱싱/병렬화 문제 -> structured sparsity(HW 단위 32/8)와 DeftNN(sparse지만 dense로 계산), Deep Compression(pruning + quantization + codebook).
9. 엣지/클라우드 분할(Neurosurgeon)과 speculative(SIEVE): 분할점은 통신량 vs 연산 trade-off, speculation은 성공 확률이 높아야 이득.
10. NeoCPU의 local vs global optimum: operator별 최적 조합이 전체 최적이 아닐 수 있음(layout 변환 비용), 탐색 공간이 커짐.

## 예상 문제 (정답 포함)
1. Q. Rematerialization이란 무엇이며 어떤 trade-off가 있는가?
   A. 학습 시 forward의 중간값을 전부 저장하지 않고 일부만 checkpoint로 저장하고, backward에서 필요한 값은 가까운 checkpoint부터 다시 계산해 복구하는 기법. 메모리 사용량을 줄이는(sublinear 가능) 대신 중복 계산으로 연산량(시간)이 늘어난다. 연산은 빠르고 메모리가 부족한 현재 GPU 환경에 유리하며 memoization(연산을 메모리로 대체)과 반대 방향의 최적화.
2. Q. Static memory allocation이 dynamic보다 유리한 이유와, inplace 최적화가 불가능한 경우는?
   A. Static은 compile time에 재사용을 미리 정해 runtime 판단(CPU 오버헤드)이 없고 같은 모델을 반복 실행하므로 메모리를 가장 효율적으로 쓸 수 있다(register allocation과 유사). Inplace는 결과를 입력 자리에 저장하는데, 그 입력을 쓰는 consumer가 둘 이상이면 불가능하다.
3. Q. 그래프 노드를 색으로 구분한 before/after 그래프에서 메모리와 연산량 변화를 어떻게 읽는가?
   A. 색 하나 = 메모리 저장소 하나이므로 색 개수가 줄면 필요한 메모리가 줄어든 것(예: 6 -> 4). 노드(연산) 수가 늘면 재계산으로 연산량이 늘었다는 뜻(같은 계산 노드가 두 번 나타남).
4. Q. 가중치 pruning을 했는데 GPU에서 속도가 빨라지지 않는 이유와 해결 방향 두 가지는?
   A. GPU는 dense matrix 연산을 하므로 0도 그대로 계산하고 0을 그대로 저장하면 크기도 안 줄기 때문. sparse 포맷은 비제로 값의 위치를 찾는 인덱싱 오버헤드와 병렬화 불가로 오히려 느림. 해결: (1) HW가 0을 건너뛰는(zero skipping) logic을 가지거나(NPU), (2) HW 구조 단위(GPU 32, CPU 벡터 8)로 pruning하는 structured sparsity / DeftNN처럼 sparse를 작은 dense 행렬로 재구성. (교수님은 quantization이 더 쉬워 요즘은 이쪽으로 간다고도 언급)
5. Q. Neurosurgeon에서 모델을 mobile과 cloud 사이 어디서 자르는지 결정하는 기준은?
   A. 앞쪽에서 보낼수록 서버 연산을 많이 활용하지만 feature map이 커서 전송 데이터가 많고, 뒤에서 보낼수록 데이터는 작지만 모바일 연산이 길어진다. 이 통신량과 연산 시간의 trade-off에 네트워크 속도(5G/WiFi/LTE), 모델 구조, 양쪽 연산 능력을 반영해 최적 분할점을 정하며, CNN에서는 데이터가 줄어드는 pooling 뒤가 유리하다.
