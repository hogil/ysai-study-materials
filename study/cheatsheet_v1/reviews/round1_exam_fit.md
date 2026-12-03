# Round 1 - 시험 적합성 심사 (sheetA.html / sheetB.html)

심사 근거: by-slide/*.md의 '강조·시험 단서', week*.md '시험 단서'(week2~11), week11 녹취 1교시 앞부분. 요약본 전문 텍스트 추출본과 교차 확인. 계산 예제(FP 변환, 양자화, conv/MAC, im2col, remat, TOPS 등)는 직접 재계산해 모두 맞았다.

## 총평 (5줄)
1. 커버리지는 매우 높다. 교수님이 "가장 중요/진짜 열심히/제일 중요"라고 한 항목(weight stationary, loop order OS<->WS, 버퍼, rematerialization, momentum 비용, conv 4구현 trade-off, BN 의존성, guard/fallback, fusion 5단계)은 전부 A에 있고 B에 계산·답안이 있다. 계산 유형 7종(FP, 양자화, conv/MAC, 이동 횟수, 사이클, dataflow loop 변환, TOPS)도 모두 있다.
2. 약점은 내용이 아니라 구조다. 같은 사실이 A 본문, A §10, B9, B7에 3~4번 반복되고, 시험장에서 가장 먼저 찾을 "계산 공식"은 A 맨 아래(§11)에 묻혀 있다. 시험은 클로즈북이라 슬라이드 번호 맵(§13)은 쓸모가 거의 없다.
3. 서술형 모범답안(B9)은 "정의 한 줄+대가" 형태로 길이는 적절하나, 교수님이 한 말 그대로의 핵심 문장이 빠진 곳이 있고(momentum, remat), FP/양자화/NPU 3축/버퍼 같은 고강조 주제의 완성형 답안이 B9에 아예 없다.
4. 위험 표현은 소수지만 실재한다: "A3만 아니면 됨"(사용자 확인 사실은 A4 2장), glossary의 "prefill/decode 강의 미다룸"(실제로는 W4·W5에서 설명), 자작 모델(B8 528/768, systolic 9cycle/33%, Neurosurgeon·SIEVE 수치)이 교수 설명처럼 보이는 점, 근거 미확인 사례("TVM 팀->NVIDIA 흡수").
5. 4면 안에서 슬라이드 맵·Tesla/TPU v2·v3 수치·중복 "왜" 문장을 줄이고, 계산 치트라인 박스와 찾기 인덱스, 빠진 한 줄 공식 5~6개를 넣으면 시험 적합성이 크게 오른다.

---

## 반드시 고칠 것 (15개)

### F1. 시험 규정 오기 수정 (A §0, 위험 표현)
- 위치: sheetA §0 "11주차: 클로즈북+ 요약본 양면 (A3만 아니면 됨, ...)"
- 문제: 교수님 W11 1교시 안내는 "A4 양면(2장), 폰트 크기 무관, 손글씨/출력 가능, 전자기기/웹 불가, ~10문제, 최대 1시간". "A3만 아니면 됨"은 근거 없음(오히려 오해 소지).
- 교체문: `11주차 안내: closed-book이나 사실상 오픈북, A4 양면(2장) 요약본 가능(폰트 무관, 자필·출력 자유, 전자기기·웹 불가). ~10문제, 최대 1시간(작년 30분), "설명하라" 형식, 수업에서 시간을 오래 쓴 설명(계산·메모리 사용 방식) 중심, 답은 간단히. 범위=오늘(W11)까지=OPT p.46~51 + NPU p.1~43(Tesla p.37~43·LLM p.44~ 제외).`

### F2. glossary의 잘못된 "강의 미다룸" 정정 (A §12)
- 위치: sheetA §12 "prefill/decode 프롬프트 병렬 처리 / 한 단어씩 순차 생성(강의 미다룸)"
- 근거: week4 2교시 00:00~01:45("prefill은 matrix-matrix, decode는 matrix-vector"), week5 12:21~14:17(prefill=행렬x행렬 GPU 적합, decode=행렬x벡터 GPU 비적합), week9 2교시 31:55("LLM 추론 메모리 = weight + activation + KV cache").
- 교체문: `prefill=프롬프트 전체 처리(행렬x행렬, GPU 적합) / decode=한 단어씩 생성(행렬x벡터, GPU 비효율, 메모리 대역폭 병목). GPU 연산의 본질=GEMM. LLM 추론 메모리=weight(상주)+activation+KV cache(activation 공간은 생각보다 부족).`
- 추가 위치: A §7 Peak memory 줄 끝에 위 마지막 문장 한 줄.

### F3. 계산 공식 "치트라인" 박스를 B 첫머리(또는 A 첫머리)로 이동 (사용성, 가장 중요)
- 문제: 현재 A §11(계산 템플릿)이 A 맨 아래, 공식은 §2·§3·§8에 흩어짐. 시험에서 계산은 "공식 하나 찾기 + 숫자 대입"이므로 한 박스에 모아야 한다.
- 위치: sheetB 최상단(B1 앞)에 아래 박스를 신설하고 A §11은 삭제.
- 붙여넣을 문구:
```
[계산 치트라인]
FP: 값=(-1)^s*1.m*2^(E-bias); bias FP32 127/FP16 15/BF16 127; E=e+bias; 가수=소수점 뒤만(반올림 절반이면 짝수쪽)
양자화: S=(rmax-rmin)/(qmax-qmin), Z=round(qmin-rmin/S), q=clamp(round(r/S)+Z), r'=S(q-Z), 오차<=S/2
양자화 MAC: q3=Z3+(S1S2/S3)*SUM(q1-Z1)(q2-Z2), 런타임=SUM q1q2, S1S2/S3=dyadic b/2^c(shift)
누산기: n비트*n비트=2n비트 + log2(누적횟수) 비트
크기: 파라미터x바이트(FP32 4/FP16·BF16 2/INT8 1/INT4 0.5); 학습 메모리: weight+gradient+(momentum v=weight와 같은 크기)
conv: P=(H-R+2pad)/stride+1; MAC=N*K*P*Q*C*R*S; weight수=K*C*R*S; GEMM MAC=M*N*K, FLOPs=2*MAC
TOPS=MAC수*2*클럭 (TPUv1 65,536*2*0.7G=91.75~92)
이동 횟수: 연산별 (읽기+쓰기) 텐서 수 합, fusion=중간값 제외 (relu(xw+b) 8 -> 4)
시간: SUM(연산 횟수*사이클) (Winograd 곱6덧4 vs 곱4덧12 shift2)
remat: n층, k개마다 checkpoint -> 메모리 n/k + k (최소 ~sqrt(n)), 시간 +1 forward(~+33%)
dataflow: 고정(stationary)할 데이터의 인덱스를 가장 바깥 loop로. 7중 loop: 출력 인덱스(n,k,p,q) 바깥=OS, weight 인덱스(k,c,r,s) 바깥=WS
peak memory: 시점별 살아있는 값의 크기 합의 최댓값 (weight+activation 전체 합 아님)
```

### F4. 찾기 인덱스 한 줄 추가 (A 최상단, 범례 아래)
- 붙여넣을 문구: `찾기: 계산=B 첫 박스+B1~B8 | 서술 모범답안=B9 | 구분하라=A§9 | 왜?=A§10 | 교수 강조 문장=A§14 | 퀴즈 정답=BN 의존성(A§3)`
- 이유: 4면을 한눈에 라우팅. 슬라이드 맵(§13)을 지운 자리를 대체.

### F5. B9에 빠진 고강조 주제의 모범답안 추가 (완결성)
현재 B9에는 FP/BF16, 양자화(S,Z), 양자화 MAC, 누산기, calibration/outlier, NPU 3축, 데이터 이동/버퍼, fusion vs quantization 정확도 구분 답안이 없다. 모두 교수님이 반복 강조한 항목이다. 그대로 추가:
```
BF16 vs FP16 : 부동소수점은 지수=범위, 가수=정밀도. BF16은 FP32와 같은 지수 8비트에 가수만 7비트로 줄인 16비트라 범위가 같아 overflow가 없고, ML은 정밀도보다 범위가 중요하다. FP16은 범위가 좁아 gradient가 0이 되어 loss scaling이 필요. 둘 다 HW 지원 필요.
양자화 : 실수 r을 정수 q로 r=S(q-Z)로 표현(S=정수 한 칸의 실수 간격, Z=실수 0에 해당하는 정수). 속도와 모델 크기를 얻는 대신 정확도가 떨어지므로 드롭 최소화가 핵심. 비트 수를 줄여야 크기가 줄어든다(FP16->INT16 무의미).
Calibration/outlier : 대표 입력으로 분포를 얻어 threshold로 S,Z를 정한다. 범위가 넓으면 S가 커져 대부분 값이 몇 정수에 몰리므로 outlier는 clamp(saturation)해 해상도를 확보하고 잘린 값만 오차를 감수.
양자화 MAC : q3=Z3+(S1S2/S3)SUM(q1-Z1)(q2-Z2)에서 S, Z는 상수이고 weight q1을 알므로 Z가 들어간 항은 미리 계산해 런타임엔 SUM q1q2만 남고, S1S2/S3는 dyadic(b/2^c)로 shift 처리. 식이 복잡하면 정수가 빨라도 이득이 사라지므로 "한 번만 계산할 것"을 고민.
누산기 : n비트*n비트=2n비트이고 누적하면 비트가 더 필요(INT8 곱 1000개 ~25bit->INT32). 무작정 늘리면 tensor core마다 있어 면적·메모리가 커지는 HW trade-off. weight를 작게 유지하면 saturation을 막는다.
fusion vs quantization : 컴파일러 공통 임무 두 가지. fusion은 정확도 무손실, quantization은 정확도를 희생할 수 있다.
NPU 최적화 3축 : 명령어 디코딩(명령어 ~5개로 제어 단순화, 전력을 연산에), datapath(Spatial-K/N), memory(전용 버퍼, double buffering).
데이터 이동/버퍼 : 연산은 레지스터 1cycle이지만 레지스터는 작고 D램은 ~200cycle이라 데이터 이동이 병목. 그래서 중간 버퍼에 temporal/spatial reuse로 재사용하고, TPU 칩 면적도 연산 array보다 버퍼가 대부분이다.
```

### F6. B9 Rematerialization / Momentum 답안에 교수님 핵심 문장 삽입
- 근거: week9 "trade computation for memory", "차라리 두 번 계산하자", 슬라이드 (Important!). week3 "과거를 생각한다는 건 ... 항상 좋은 건 아니다".
- Remat 교체문(B9 첫 줄 전체): `Rematerialization : trade computation for memory. forward 중간값을 전부 저장하지 않고 일부만 checkpoint로 저장, backward에서 필요한 값은 가장 가까운 앞 checkpoint부터 다시 계산해 쓴다. 대가는 중복 계산(연산량·시간 증가)이며 메모리는 sublinear로 감소. 전통적 메모리 최적화(memoization: 연산 결과를 저장)와 반대이고, 메모리 부족 시 GPU 분산(통신)보다 재계산이 이득. 그래프로 정적으로 구현하므로 runtime 오버헤드가 없고, 최적화 후 그래프는 색 개수(=메모리 저장소)는 줄고 노드 수(=연산량)는 늘어난다.`
- Momentum 교체문 끝에 추가: `과거를 반영하면 local minimum 탈출 등 이점이 있지만 메모리·연산을 더 쓰므로 항상 좋은 건 아니다(공짜는 없다).`

### F7. B9 Backprop vs Autodiff 답안의 모순 표현 수정
- 문제: "backprop은 chain rule로 이전 값을 빨리 버릴 수 있으나 ... forward 중간값 전부 저장"이 한 문장에서 앞뒤가 충돌해 보인다. 교수님 설명(W5 36:57~38:44)은 "backward가 한 단계 끝나면 이전 gradient를 버릴 수 있어 메모리 절약"과 "국소 미분에 필요한 forward 중간 activation은 다 저장해야 하는 부담"을 구분.
- 교체문: `Backprop vs Autodiff : backprop은 chain rule(local computation) 덕에 backward 진행 중 다 쓴 gradient를 버려 메모리를 아끼지만, 국소 미분에 필요한 forward 중간 activation을 전부 저장해야 해 메모리 부담이 크다(구현은 쉬움). Autodiff는 forward 기반으로 backward까지 하나의 그래프로 생성해 불필요한 중간값을 저장하지 않고 스케줄을 최적화(구현은 어려움). PyTorch 2.0=AOTAutograd.`

### F8. 자작 계산 모델에 "자작" 표기 (위험 표현)
- 위치: B8 "단순 모델(N=64, 버퍼 접근): 재사용無 4096, WS 528, OS 768", "Systolic 4x4 WS 시뮬 ... 9cycle, 33%, 106cycle, 94%", B6 Neurosurgeon(10MB/s) 수치, SIEVE(20+5ms, 100ms) 수치, NeoCPU(10+5+10) 수치, B7 "Tesla FSD 9216 MAC".
- 문제: 교수님이 말하지도 슬라이드에 있지도 않은 숫자가 교수 강의 내용처럼 보인다. 답안에 "교수님이 ~라고 함" 식으로 옮겨 쓰면 감점 위험. 연습용임을 못 박아야 한다.
- 교체문: 각 항목 앞에 `(연습용 자작 모델, 교수 미언급: 개념 확인용)` 라벨. 가능하면 B7의 Tesla 문구는 삭제(F13 참고).

### F9. 근거 미확인 사례 삭제 또는 (추정) 표기 (A §14)
- 위치: "TVM 팀->NVIDIA 흡수", "Google이 분산 학습에서 remat 중시", "Amazon CPU 서버가 놀아 NeoCPU, ... 10% 이상 빨라야 어려움"
- 확인 결과: week 노트에서 "TVM->NVIDIA 흡수"는 근거를 찾지 못했다(NVIDIA는 W11에서 NPU 계열 회사를 인수했다는 발언만 있음, 회사명 불명확). NeoCPU는 "GPU보다 느리면 reject되기 쉽다"까지만 근거.
- 교체문: `NVIDIA가 올해 NPU 계열 회사를 인수해 시스템에 사용(W11, 회사명 불명) / NeoCPU(Amazon, ATC'19): 유휴 CPU 활용 동기, GPU+최신 프레임워크보다 느리면 reject되기 쉬움.` (TVM 흡수 문구는 삭제)

### F10. Momentum "메모리 ~2배" 추정 표기 (위험 표현)
- 문제: 교수님 직접 발언은 "과거를 저장 -> 메모리 증가 + 연산 증가 + 의존성". "~2배"는 요약본 작성자의 산술(파라미터 크기의 v 추가). residual의 "메모리 2배"는 W4에 교수님 직접 표현이 있다.
- 교체문(A §3 GD 줄): `①과거 v 저장 -> 메모리 증가(v가 파라미터와 같은 크기라 약 2배, 추정)`

### F11. B9 "Pruning 한계" 문장 정밀화
- 문제: "GPU는 ... 0도 계산·저장해 속도·크기 이득 없음"은 "0을 그대로 저장하면"이라는 조건이 빠지면 sparse 포맷으로 크기가 줄어드는 슬라이드 예(36칸->33칸)와 충돌.
- 교체문: `Pruning 한계 : 작은 weight를 0으로 만들어도 GPU는 dense 연산이라 0도 그대로 곱해 속도 이득이 없고(0을 그대로 저장하면 크기도 같음), sparse 포맷(행·열·값)으로 크기를 줄이면 인덱싱이 느리고 병렬화가 어렵다. 해법: zero skipping HW(NPU), structured sparsity(HW 단위 GPU 32·CPU 8), DeftNN, Deep Compression(prune+quant+codebook). 요즘은 quantization을 더 쓴다.`

### F12. 빠진 한 줄 정의 3개 추가 (A §10 "왜?" 또는 §2)
- FP 연산이 정수보다 느린 이유: W5 47:56~49:09 직접 설명. 교체/추가문: `왜 FP가 정수보다 느림? 지수와 유효숫자를 따로 계산해야 해서(정수로 바꾸면 무조건 빨라짐).`
- Fixed-point 예: W5 1:00~1:06에 교수님이 "3비트=8개 값을 0~7 또는 0,0.5,1,...로 매핑", 슬라이드 s=1,z=5이면 0~7 -> 5~12. 추가문(A §2 r=S(q-Z) 줄 뒤): `fixed-point=정수로 소수 표현. 3비트 0~7을 0,0.5,1,...로 매핑하면 S=0.5. 슬라이드 y=s*x+z(s=1,z=5면 0~7->5~12).`
- GEMM/GPU: F2의 "GPU 연산의 본질=GEMM" 문장.

### F13. 공간 확보를 위한 삭제 (4면 제한)
- 삭제: A §13 슬라이드 맵 전체(약 6줄), B7의 TPU v2/v3 pod 수치와 Tesla FSD 괄호(교수님이 수치 미낭독·Tesla 강의 미다룸), A §1 "AI 파도·겨울은 흐름만" 같은 저가치 문구.
- 확보된 공간은 F3, F4, F5에 사용. 슬라이드 번호가 정말 필요하면 §13 대신 각 절 제목 뒤 괄호로 `(DL3 p.28-30)` 형태로 이미 있는 방식을 유지(이미 존재).

### F14. B8 Spatial-K/N을 loop 차원에 연결 (계산·dataflow 문제 대비)
- 문제: A §8은 K="누적 차원", N="비누적 차원"이라고만 해 conv 7중 loop 변수와 연결이 약함. 슬라이드 p.16은 "누적(accumulation) 차원(conv의 R,S,C 등)", p.17 "비누적 차원".
- 추가문(B8 규칙 줄 아래): `Spatial-K=누적 차원(conv의 C,R,S: 합쳐짐 -> adder tree / systolic accumulation), Spatial-N=비누적 차원(K,P,Q,N: 값이 공유됨 -> multicast). weight 하나는 여러 출력에 쓰이므로 하나를 들여와 여러 연산기에 뿌리는 방식이 Spatial-N.`

### F15. Guard/fallback 괄호 문구 정정 (위험 표현)
- 위치: B9 guard 줄 "eager로 fallback(다시 기록)"
- 문제: 교수님 설명은 "하나라도 어긋나면 느리지만 항상 정확한 eager로 복귀"까지이고 "다시 기록"은 요약본 작성자 추가. 맞는 방향이지만 시험 답안에 확신처럼 쓰면 근거 불확실.
- 교체문: `... 하나라도 다르면 느리지만 항상 정확한 eager로 fallback.` ("(다시 기록)" 삭제)

---

## 넣으면 좋은 것 (15개)
1. peak memory 계산 예(자작 표기): `값 lifetime [a:t1~t3, b:t2~t4, c:t3~t5]; 시점별 살아있는 값의 크기 합의 최댓값=peak.` 교수님이 직접 "전체 합이 아니라 한 시점의 최대"를 강조했고 그래프 해석형(색=저장소, 노드=연산) 문제를 질문 형태로 던졌다. 현재 계산 예가 없다.
2. "일반화의 시대 -> 특수화(specialization)의 시대, NVIDIA 라이브러리에 맞추고 NVIDIA가 안 하는 것을 찾아라"(W5 02:53~) 한 줄: A §1 또는 §14.
3. HAWQ V1/V2/V3 각각의 한 줄 역할(W7 24:05 교수님이 한 줄씩 소개) - 현재 V3만 있음.
4. Spatial reuse 구체 문장: "weight는 여러 activation과 곱해지므로 버퍼에 두고 여러 연산기가 공유" (예시가 있으면 서술 점수에 유리).
5. WS의 "계산 중간에 출력이 부분합으로 여러 번 업데이트되다 마지막에 한꺼번에 완성" 문장을 B8 규칙 줄에 그대로(교수님 설명, 현재 A에는 있으나 B8엔 약함).
6. Dispatcher/새 NPU 지원 답안 1~3문장(B9 누락): `새 NPU 지원=dispatch table((연산자, 장치키)->커널)에 항목 추가+연산자(2000+) 구현 연결. PrimTorch가 ~250 primitive로 줄여 부담 완화, Huawei Ascend는 전부 구현.`
7. 컴파일러 3문제 -> 해법 대응 답안은 B9에 있으니, "kernel launch overhead를 줄이는 최고의 방법=kernel 수를 줄이는 것=fusion"(W9 16:26)을 fusion 답안에 추가.
8. Pooling 뒤가 유리한 이유 + conv1 뒤/전부 서버 비교는 있음. 추가로 "변수=네트워크 속도(5G/WiFi/LTE), 모델 구조, 양쪽 연산 능력"은 이미 있으니 OK. 대신 "엣지는 초과 시 갈 데가 없다" 문장을 peak memory 답안에 연결.
9. conv 4구현 비교표(direct/im2col/FFT/Winograd x 장점/단점/적합 HW) 한 개의 소표: 교수님이 "항상 GEMM이 최선이면 배울 필요 없다"고 하며 비교를 시켰다. 현재는 줄글이라 비교 문제에서 느리다.
10. Winograd 설명 한 줄 교정: "HW(곱/덧 사이클 비율)에 따라 이득이 달라져 하드웨어가 바뀔 때마다 최선인지 확인해야 함"(W5 02:02 직접 발언).
11. 시험 시간 배분 한 줄(최대 1시간/10문제 = 문제당 5~6분, 빈칸 금지, 부분 점수) - A §0.
12. TPU v1 TOPS 계산 외에 "OS vs WS 중 TPU/NPU는 WS이고 GPU는 OS" 한 줄 표.
13. 서술형 구조 템플릿 §11을 B9 제목 옆으로 이동: `정의 -> 왜 필요 -> 어떻게 -> 대가 -> 한 줄 결론`.
14. memoization 예(입력 3·4 -> 12 저장)와 "LUT = memoization" 연결 한 줄(ReLU/비선형 LUT 답안).
15. 용어 약자 풀이: TOPS, MAC, GEMM은 있음. 빠진 것: NVDLA/TPU의 dyadic 외에 `BOPS(bit operations)`는 있음, `ILP`는 있음, `SIMD`는 있음 -> 추가 필요 없음. 대신 "quantization-aware = fake quant: 값을 양자화한 것처럼 바꿔 forward, backward는 float" 문장을 B9 QAT 답안에 이미 있으므로 유지(확인 완료).

## 삭제·축약 후보
| 대상 | 이유 | 조치 |
|---|---|---|
| A §13 슬라이드 맵 | 클로즈북, 슬라이드 미지참 | 전체 삭제 |
| A §12 glossary의 이미 본문에 있는 항목 (MAC, GEMM, IR, JIT/AOT, LUT, BOPS, ILP, ATen/C10, dyadic, checkpoint, liveness, register allocation, auto-tuning) | 중복 | 삭제, 본문에 없는 것만(KV cache, HBM, TMA, prefill/decode, Eyeriss, PEP523, FX graph)만 유지 |
| A §10 "왜?"와 B9 모범답안 중복 | 같은 내용이 3번(본문/§10/B9) | §10은 한 줄 이유, B9는 답안으로 역할 분리. §10 중 guard, PrimTorch, rematerialization, momentum, residual, 명령어 ~5개는 B9에 완성형이 있으니 §10에서 줄이기 |
| B7 숫자 모음 | A에도 모두 있음(70:30, 200cycle, 3 vs 20cycle, TensorRT 9->1) | 거의 전부 삭제, TPU v2/v3·Tesla 포함 |
| B6 FlashAttention 숫자 예(s=[2,1,0,3]) | 교수님은 이름만 언급(W11) 및 BN 의존성 맥락에서 개념만. 범위 밖(NPU p.44~55) | 3줄 -> 1줄(개념 한 줄만) |
| B6 BN 숫자 예 [2,4,6,8], Residual 0.01^10 | 계산 문제 가능성 낮음(교수님은 개념 질문) | 삭제 또는 1줄 |
| A §14 사례 중 B200 리드타임, GPU 3->7년, Pixel Halide, Android AOT, TVM 흡수, Jeff Dean | 답안 소재로 가치 낮음/근거 약함 | 4~5개만 유지(개/고양이 saturation, Huawei Ascend 연산자, 제재 GPU 어셈블리, remat 인용) |
| A §1 "AI 파도·겨울", TMA/NVLink 장문 | 한두 키워드면 충분 | 1줄로 |
| B3 변환 표의 중복 행 (1.2/0.3, 1e-5) | 하나의 대표만 필요 | 0.1, 12345.678, 70000, 1e-8 4행만 |
| B2 FP4 E2M1 값 목록 | 교수님은 MX/FP4 개념만 | 1줄 |

## 커버리지 표
충분=A·B에 정의·이유·계산 모두 있음 / 부족=있으나 답안·계산·핵심 문장이 약함 / 누락=없음.

| 주제 | 교수 강조 근거 | 요약본 위치 | 판정 |
|---|---|---|---|
| 시험 형식·범위·요약본 규정 | W11 1교시 00:00~04:34, W2 | A §0 | 부족(F1 오기) |
| ML performance = 정확도 vs 속도 | DL2 p.5, "첫 문장 매우 중요" | A §3 | 충분 |
| Momentum 메모리·연산·의존성 | W3·4·5 3회 반복, "오늘 하고 싶었던 것" | A §3, B6, B9 | 충분(F6 문장 보강) |
| Residual 장단점 | W4 | A §3, B9 | 충분 |
| 모든 DL 연산=nested loop+MAC | DL2 p.21 | A §3 | 충분 |
| conv 크기/MAC/weight 수 | DL2 p.17~19 (시험 암기 후보) | A §3, B6 | 충분 |
| conv 4구현 trade-off (direct/im2col/FFT/Winograd) | W4 29:35, W5 02:02 | A §3, B6, B9 | 충분(비교표 없음) |
| Winograd 곱/덧 사이클 비교 | 슬라이드 계산 | A, B6, B10 | 충분 |
| ReLU 이유, LUT | W5 15:03 퀴즈성 | A §3, §10 | 충분 |
| BN/softmax 병렬화 어려움 | W5 27:16 "퀴즈로 할게요" | A §3 | 충분 |
| FlashAttention | W5, W11 이름 언급 | A §3, B6 | 충분(과다 예제 축약 대상) |
| Backprop 의미(메모리), autodiff | W5 34~44, "의미 이해가 중요" | A §4, B9 | 부족(F7 문장 충돌) |
| FP 변환 (FP32/FP16/BF16) | W3 "진짜 중요", W5 | A §2, B1~B3 | 충분(B9 답안 누락, F5) |
| FP가 정수보다 느린 이유 | W5 47:56 | 없음 | 누락(F12) |
| Fixed-point/scale/zero point | W5 1:00~1:06 | A §2, B4 | 부족(F12 예시) |
| 양자화 계산(S,Z,q) | W5 "정확도 드랍 최소화" | A §2, B4, B10 | 충분 |
| 양자화 MAC 식, 미리 계산 | W7 00:00~08:08 (식 유도) | A §2, B5 | 충분(B9 답안 누락) |
| 누산기 2n비트, saturation | W5 1:06~1:13 | A §2, B5 | 충분 |
| Calibration/outlier clamp | W7 13:21 | A §2, §10 | 충분 |
| PTQ vs QAT | W5 1:14:59 | A §2, §9, B9 | 충분 |
| Mixed precision, HAWQ | W7 23:21 정의 강조 | A §2, B9 | 충분(V1/V2 약함) |
| Define-and-Run vs By-Run | W7·W8 "표로 정리" | A §5, B9 | 충분 |
| torch.compile 4요소, 그림 | W8 "되게 중요한 그림" | A §5, §9, B9 | 충분 |
| guard/cache/fallback | W8 반복 핵심 | A §5, B9 | 충분(F15 표현) |
| PrimTorch 2000->250 | W8 반복 강조 | A, B9 | 충분 |
| Dispatcher / 새 NPU 지원 | W8 2교시 | A §5 | 부족(B9 답안 없음) |
| 컴파일러 공통 임무(fusion+quant) | W8 12:39~ | A §6 | 충분 |
| 실행 모델 3문제 | W8 14:44 퀴즈형 | A §6, B9 | 충분 |
| Fusion 5단계, vertical/horizontal, shape 다르면 불가 | W8 끝 "이해하면 훨씬 좋다", W9 36:24 | A §6, B9 | 충분 |
| loop 최적화(reorder/split/tiling/layout) | W8 (낮은 우선순위 "하나하나 다 할 필요 없다") | A §6, B6, B9 | 충분(과투자 가능) |
| TVM/Halide 알고리즘-스케줄 분리 | W9 | A §6 | 충분 |
| XLA/TensorRT 구분 | W9 | A §6, §9 | 충분 |
| 메모리 계획: static/dynamic, inplace, peak memory | W9 33:41~35:27 | A §7, B6, B9 | 부족(peak memory 계산 예 없음) |
| Rematerialization | W9 "오늘 제일 중요", 슬라이드 Important! | A §7, B6, B9 | 충분(F6 핵심 문장) |
| Pruning 한계/sparse/structured | W10 24:22 반복, COO 계산 | A §7, B6, B9 | 충분(F11) |
| Neurosurgeon / SIEVE / NeoCPU | W10·W11 | A §7, B6, B9 | 충분 |
| Data movement, 버퍼 필수(D램 200cycle) | W11 2교시 "그게 핵심" | A §8, §10 | 충분(B9 답안 누락) |
| Temporal / Spatial reuse | W11 정의 출제 가능 | A §8, B9 | 충분 |
| Weight stationary 정의, OS vs WS | W11 "가장 중요한 단어", 반복 | A §8, B8, B9 | 충분 |
| loop 순서 변환 OS<->WS | W11 "오늘 가장 중요", 예제 출제 후보 | A §8, B10 | 충분(7중 loop 일반 규칙 F3·F14) |
| NPU 3축(명령어/datapath/메모리) | W11 "뒤로 가기 전에 알 수 있다" | A §8 | 부족(B9 답안 없음) |
| Adder tree vs systolic, Spatial-K/N | W11 "중요, 시간 오래 씀" | A §8, B8, B9 | 충분 |
| 버퍼가 제일 중요(TPU 면적) | W11 2교시 36:35 "진짜 열심히" | A §8 | 충분(답안 누락) |
| TPU v1 92 TOPS 계산 | 슬라이드(계산 후보) | A §8, B7, B10 | 충분 |
| Double buffering 사이클 | 슬라이드 | B8 | 충분 |
| GPU 진화(Tensor Core, TMA, NVLink, 정밀도, HW-SW 시차) | W3 "진짜 중요" | A §1 | 충분 |
| LLM 메모리(KV cache), prefill/decode | W4·W5·W9 | A glossary(오기) | 부족(F2) |
| GEMM MAC 수 / FLOPs=2 MAC | 일반 계산 | A, B(없음) | 누락(F3 박스에 추가) |
| peak memory 시간선 계산 | W9 35:27 | 없음 | 누락(넣을 것 1) |

## 사용성 메모 (4면 구조)
- 장점: ★ 등급 범례가 일관되고, A는 주차 순서라 교수님 슬라이드 순서와 일치, 구분표 §9는 "A<->B" 형태라 비교 문제에 즉시 활용 가능, B는 계산·답안만 모아 역할이 명확하다.
- 단점: (1) 계산 공식이 A §2, §3, §8, §11, B1~B8로 분산(F3). (2) 중복이 많아 시선이 분산(삭제표). (3) 맨 위 라우팅 인덱스 없음(F4). (4) 자작 수치와 교수 수치가 같은 서식으로 섞여 있어 시험장에서 신뢰도 구분이 안 됨 -> `[자작]` 라벨(F8). (5) 서술형 구조 템플릿(§11)이 B9에서 멀다(넣을 것 13).
- 4면 한계 대응: 삭제표 합산 약 20~25줄 확보 예상. F3, F5의 신설 문구는 약 25줄. 순증을 막으려면 B7 전체, A §13 전체, A §12 중복 약 10항목을 반드시 함께 삭제.
