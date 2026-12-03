# AI System 중간고사 모의 3회차 (문제지)

클로즈북 + 요약본 허용. 답안은 간단히 쓰시오. 부분점수가 있습니다.

## [개념 설명]

**1. (개념 설명)** 모델을 효율적으로 실행할 때 "peak memory usage"가 무엇을 뜻하는지 설명하고, 이것이 "weight 크기 + activation 크기"의 단순 합과 어떻게 다른지 쓰시오.

**2. (개념 설명)** TensorRT 같은 도구에 양자화를 시킬 때 "calibration dataset"을 요구하는 이유와, 이 데이터로 무엇을 어떻게 결정하는지 간단히 설명하시오.

**3. (개념 설명)** Deep Compression의 세 단계를 순서대로 쓰고, 각 단계가 줄이는 것과 weight sharing에서 "codebook"의 역할을 설명하시오.

**4. (개념 설명)** Energy-aware pruning은 일반적인 magnitude 기반 pruning과 무엇이 다른 관점에서 제거할 weight를 고르는지 설명하시오.

**5. (개념 설명)** CPU 추론 최적화 논문(NeoCPU)에서 (a) 단일 thread 수준, (b) 그래프 수준에서 각각 어떤 최적화를 하는지 쓰고, local search와 global search가 왜 둘 다 필요한지 설명하시오.

**6. (개념 설명)** Dataflow란 무엇이며, loop nest 표기에서 `for`와 `spatial_for`는 각각 무엇을 나타내는지 설명하시오.

## [비교·구분]

**7. (비교·구분)** PTQ(Post-Training Quantization)와 QAT(Quantization-Aware Training)의 차이를 학습 시점, 정확도, 비용 측면에서 설명하시오.

**8. (비교·구분)** LLM 추론의 prefill 단계와 decode 단계의 차이를 처리하는 토큰 수, 병렬성, 병목 자원 관점에서 설명하시오.

**9. (비교·구분)** Memoization과 rematerialization의 차이를, 연산과 메모리 중 무엇을 아끼고 무엇을 쓰는지 중심으로 설명하시오. 각각이 유리한 상황도 쓰시오.

**10. (비교·구분)** Unstructured sparsity와 structured sparsity의 차이를 설명하고, GPU에서 속도 향상이 나오는 쪽이 어느 것인지 이유와 함께 쓰시오.

## [이유·왜]

**11. (이유·왜)** 연산기(MAC) 옆에 레지스터 파일이 있는데도 NPU에 별도의 중간 버퍼(on-chip buffer)가 반드시 필요한 이유를 사이클 수 관점에서 설명하시오.

**12. (이유·왜)** LLM을 GPU에서 돌릴 때 weight는 GPU 메모리에 상주시키는데, 그 때문에 activation에 쓸 공간이 부족해지는 이유와, 그래서 양자화된 모델을 쓰는 이유를 설명하시오.

**13. (이유·왜)** 비대칭(asymmetric) 양자화 r = S(q - Z)에서 zero point Z가 필요한 이유를 설명하시오.

**14. (이유·왜)** Weight stationary 방식에서는 하나의 출력에 대한 partial sum이 여러 번 갱신된다. 그 이유와, 이것이 만드는 추가 비용을 설명하시오.

## [그래프·코드·그림 해석]

**15. (코드 해석)** 아래 1x1 convolution 형태의 loop를 보고 답하시오. (K, C, Q는 각각 출력 채널 수, 입력 채널 수, 출력 위치 수)

```
for k in range(K):
  for c in range(C):
    for q in range(Q):
      O[k][q] += I[c][q] * W[k][c]
```
(a) 가장 안쪽 q loop가 도는 동안 고정(재사용)되는 데이터는 무엇이며, 이 loop는 OS와 WS 중 어느 쪽에 가까운가? (b) 이 loop에서 O[k][q] 하나는 몇 번 갱신되는가? (c) 같은 연산을 Output stationary로 바꾼 loop 순서를 쓰시오.

**16. (그래프 해석)** 아래 계산 그래프에서 operator fusion이 가능한 쌍과 불가능한 쌍을 구분하고 이유를 쓰시오.

```
x -> Conv1 -> ReLU1 -> Conv2 -> Add -> ReLU2 -> out1
x ------------------------------^   (skip, Add의 두 번째 입력)
x -> Conv3 -> Sigmoid -> out2        (Conv3은 Conv1과 입력·필터 크기가 같음)
Conv1의 출력은 ReLU1 외에 MaxPool -> out3 로도 사용됨
```
(a) Conv1+ReLU1 (b) Add+ReLU2 (c) Conv1과 Conv3의 horizontal fusion 에 대해 답하시오.

**17. (그림 해석)** 9층 직선 신경망의 forward 활성값 L1~L9가 있고, 각 활성값의 크기는 1 단위이다. Rematerialization으로 L3과 L6만 checkpoint로 저장하고 나머지는 저장하지 않는다. backward 때는 필요한 구간의 저장되지 않은 활성값을 가장 가까운 앞쪽 checkpoint부터 한 번씩 재계산하고 그 구간 backward가 끝나면 해제한다(L9도 재계산 대상으로 본다, 입력 x는 무시). (a) 모든 활성값을 저장하는 경우 대비 활성값 메모리의 peak는 몇 단위인가? (b) 추가로 수행하는 forward 연산은 몇 번인가? (c) 이 결과를 "메모리-연산 trade-off" 관점에서 해석하시오.

## [계산]

**18. (계산)** (a) FP32 값 x = 3.14159265는 16진수로 0x40490FDB이다. 이를 BF16으로 변환(상위 16비트를 그대로 취함, 반올림 없음)한 16진수 값과, 이를 다시 실수로 복원한 값, 상대 오차를 구하시오. (b) 값 100000을 FP16(최대 65504)과 BF16(지수 8비트)으로 표현할 때 각각 어떻게 되는지 쓰시오. (c) 70억(7B) 개 파라미터 모델의 weight 크기를 FP32와 BF16으로 각각 GB 단위로 구하시오.

**19. (계산)** 실수 범위 [-1.2, 3.0]을 부호 없는 8비트 정수 q ∈ [0, 255]로 균등(비대칭) 양자화한다. (a) scale S와 zero point Z(반올림 정수)를 구하시오. (b) r = 0.5를 양자화한 q와 복원 값, 복원 오차를 구하시오. (c) r = 3.5는 어떻게 되는가? (d) r = 0은 정확히 복원되는가?

**20. (계산)** 입력이 56 x 56 x 64 (H x W x C), 필터가 3 x 3 x 64 크기이고 출력 채널이 128개, stride 2, padding 1인 convolution이다. (a) 출력 크기 P x Q x K를 구하시오. (b) MAC 연산 수를 구하시오. (c) weight 개수와, INT8과 FP16로 저장할 때 weight 크기를 구하시오. (d) 출력 activation을 FP16으로 저장할 때 크기를 구하시오.

**21. (계산)** 1차원 convolution `for q in 8: for s in 3: OA[q] += IA[q+s]*W[s]`에서 입력 IA는 10개, W는 3개, 출력 OA는 8개이다. 한 번의 MAC마다 IA 읽기, W 읽기, OA 읽기, OA 쓰기로 총 4번의 메모리 접근이 일어난다. DRAM 접근은 200 사이클, 온칩 버퍼 접근은 5 사이클이며 연산 시간은 무시한다. (a) 모든 접근이 DRAM으로 가는 경우의 총 사이클은? (b) IA와 W를 DRAM에서 한 번씩만 버퍼로 가져오고, MAC 중 접근은 모두 버퍼에서 처리하며, 최종 OA 8개를 DRAM에 한 번씩 쓰는 경우의 총 사이클은? (c) 속도 향상 배율은?

**22. (계산)** 다음 loop는 K=4, Q=8, S=3이다.

```
for k in range(4):
  for q in range(8):
    for s in range(3):
      OA[k][q] += IA[q+s] * W[k][s]
```
(a) 이 loop는 OS와 WS 중 무엇인가? (b) Weight stationary로 바꾼 loop를 쓰시오. (c) W 값을 "새로 가져오는" 횟수를 두 방식에서 각각 구하시오(원래 loop는 MAC마다 W를 새로 읽고, WS에서는 한 weight를 PE에 두면 그 weight를 쓰는 모든 q 동안 다시 읽지 않는다고 가정). (d) 두 방식에서 OA 갱신(read-modify-write) 횟수는 각각 몇 번인가? (OS는 누적을 레지스터에서 하고 끝난 뒤 한 번만 기록한다고 가정)

**23. (계산)** NPU의 matrix unit이 128 x 128개의 8비트 MAC 유닛으로 이루어져 있고 클럭은 1.2 GHz이다(MAC 1개는 곱셈과 덧셈, 즉 2 연산으로 센다). (a) 피크 TOPS를 구하시오. (b) 130억(13B) 파라미터 모델의 weight 크기를 FP16, INT8, INT4로 각각 GB 단위로 구하시오. (c) INT8 모델의 decode에서 토큰 1개를 생성할 때 weight를 한 번씩 읽는다고 하자. 메모리 대역폭이 1 TB/s일 때 weight 읽는 시간과, 토큰당 연산(파라미터당 2 연산)을 (a)의 피크 성능으로 처리하는 시간을 비교하고 병목이 무엇인지 쓰시오.

**24. (계산)** 양자화된 내적 q3 = Z3 + (S1 S2 / S3) * Σ (q1 - Z1)(q2 - Z2)를 쓴다. S1 = 0.05, Z1 = 10, S2 = 0.02, Z2 = 128, S3 = 0.1, Z3 = 5이고 q1 = [30, 50, 10], q2 = [138, 118, 148]이다. (a) q3를 구하시오. (b) 대응하는 실수 r1, r2의 내적을 직접 계산하고 q3로 복원한 r3와 비교하시오. (c) 곱셈 계수 S1 S2 / S3를 2의 거듭제곱 2^-7로 근사하면 q3는 어떻게 되는가? (d) 추론 전에 미리 계산해 둘 수 있는 항을 쓰시오.
