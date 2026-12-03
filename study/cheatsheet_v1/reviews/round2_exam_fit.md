# Round 2 - 시험 적합성 심사 (sheetA_r2.html / sheetB_r2.html)

근거: by-slide/*.md '강조·시험 단서'+'예상 문제', week9~11.md '시험 단서', W11 녹취 1교시 00:00~04:34(시험 안내), W10 노트(시험 언급). r2 전문 텍스트(A 17,033자 / B 12,585자)를 직접 읽고 대조. 제안 문구의 숫자는 모두 직접 재계산함(검산 표시 없는 것도 확인 완료).

## 총평 (5줄)
1. 라운드1의 '반드시 고칠 것' F1~F15는 전부 r2에 반영됐다(아래 1절). 사실 오류·위험 표현은 사실상 정리됐고, 이제 점수를 가르는 것은 구조와 빈칸이다.
2. 가장 큰 구조 문제: 계산 치트라인이 B로 이동한 결과 **A 한 장만 허용되면 계산 공식·remat 메모리식·이동 횟수식이 빠진다.** 반대로 A는 §10이 B9와 이중이라 6.9pt로 꽉 차 있다. 이중 항목을 B로 몰고 A에 3줄 미니 치트를 넣으면 A가 ~7.5pt까지 숨 쉴 수 있다.
3. ★★★가 A에 17개라 변별력이 없다(섹션 제목 5개+본문 12개). 시험장에서 "가장 중요" 표시가 눈에 안 들어온다. 교수가 직접 "가장 중요"라고 한 5~6개만 남겨야 한다.
4. 서술형 답안(B9)은 30개로 양은 충분하나 순서가 교수 강조순이 아니고(weight stationary가 20번째 근처), A에만 있고 답안문이 없는 출제 후보가 8개(컴파일러 3문제, peak memory, adder tree vs systolic, PTQ·QAT·HAWQ, IR/XLA/TRT, ML vs 시스템 performance, parallelism, conv 4구현 비교)다.
5. 연습 쪽은 B10이 6문제뿐이다. 교수가 직접 질문 형태로 설명한 **그래프 해석(색/노드), peak memory, loop 변환(OS↔WS), 메모리 계산**이 각각 예제 1개 이하라서, B 여유 ~8,000자를 이 4종 연습+빠진 답안에 쓰면 점수 기대치가 가장 크게 오른다.

---

## 1. 라운드1 '반드시 고칠 것' 반영 확인
| # | 판정 | 확인 내용 |
|---|---|---|
| F1 시험 규정 | 반영 | A§0에 지시 문구 반영(A4/A3 불명확 병기). 단 W11 노트는 "A4 양면(2장)"으로 읽으므로 현재 "자동전사 불명확" 표기가 안전하다. |
| F2 prefill/decode | 반영 | A§12·§7 정정 확인 |
| F3 치트라인 | 반영, **부작용 있음** | B 맨 위에 있음. 그러나 A 단독 사용 시 공식 일부 부재(M1) |
| F4 찾기 줄 | **부분 반영** | A에만 있고 B 상단엔 없음, B1~B10 위치 안내 없음, A §11·§13 결번 설명 없음(M3) |
| F5 B9 8개 답안 | 반영 | BF16/양자화/calibration/MAC/누산기/3축/버퍼/fusion 확인 |
| F6 remat·momentum 문장 | 반영 | "trade computation for memory", "항상 좋은 건 아님" 확인 |
| F7 backprop/autodiff | 반영 | 모순 표현 해소 확인 |
| F8 자작 표기 | 반영 | B8·Neurosurgeon·SIEVE·NeoCPU에 (자). Tesla 삭제 확인 |
| F9 미확인 사례 | 반영 | TVM 흡수·Jeff Dean 삭제, NVIDIA 인수 회사명 불명 처리 |
| F10~F12, F14, F15 | 반영 | momentum 추정 표기, pruning 정밀화, FP 느린 이유·fixed-point, Spatial-K/N, guard 문구 모두 확인 |
| F13 삭제 | 반영 | 슬라이드 맵·B7 삭제 확인 |
| '넣으면 좋은 것' | 대부분 반영 | 미반영: #8(엣지 연결, 사실상 A§7에 한 줄 있음), #14 memoization 숫자 예(→ 아래 P19) |

---

## 2. 반드시 고칠 것 (11개)

### M1. A 단독 사용성: 미니 치트 3줄 추가 + §10 이중 항목 삭제 (구조, 최우선)
- 문제: A는 "한 장만 허용될 경우에도 단독" 조건이 있는데, 현재 A에는 remat 메모리식(n/k+k), 이동 횟수식(8→4), 시간식(Σ횟수×사이클), 학습 메모리식이 없다(B 치트라인에만 있음). 반면 A§10의 약 6개 줄(BF16, 누산기, outlier, FP16→INT16, weight 작게, pruning GPU, NPU WS·버퍼)은 A 본문(§2·§7·§8)과 B9에 이미 있다.
- 조치: A§10에서 위 이중 줄 삭제(약 1,900자 확보), 그 자리에 아래 삽입(약 650자). 
```
[미니 치트] 크기=파라미터×바이트(FP32 4/FP16·BF16 2/INT8 1/INT4 0.5); 학습=weight+grad(+momentum v=weight 크기) | remat: n층 k개마다 checkpoint→메모리 n/k+k, 시간 +1 forward | 이동 횟수=연산별 (읽기+쓰기) 합, fusion은 중간값 제외(relu(xw+b) 8→4) | 시간=Σ(연산 횟수×사이클) | TOPS=MAC수×2×클럭 | 재사용: weight N·P·Q번, 입력 ≤K·R·S번, 출력 C·R·S번 누적 | dataflow: 고정할 데이터의 인덱스를 가장 바깥 loop로
```
- 출처 태그: 크기·TOPS·dataflow=슬라이드/교수, 나머지=(자).

### M2. ★★★ 인플레이션 정리 (사용성)
- 현황: ★★★ 17개(§3·§5·§6·§7·§8 섹션 제목 5개 포함). "다 중요"라서 스캔 시 신호가 없다. 또 §3의 ML 정의는 문구상 "1회 강조"인데 ★★★이다(모순).
- 조치: 섹션 제목의 ★★★ 전부 제거. 본문 ★★★은 교수가 직접 "가장 중요/오늘 제일 중요/진짜 열심히"라고 한 것만: **weight stationary·loop 변환(OS↔WS), 버퍼, rematerialization, momentum 비용, conv 4구현, 계산·메모리 사용 방식**. 나머지는 ★★로 내리고, ML 정의는 ★★. B9에도 같은 ★를 앞에 붙인다(M4).

### M3. 찾기 줄 보강 + B에도 설치 + 결번 설명 (사용성)
- A 찾기 줄을 아래로 교체하고, **B 최상단(`.top` 아래)에 같은 줄을 복사**한다.
```
찾기: 계산 공식=B 맨 위 치트라인 | FP 변환=B1~B3 | 양자화=B4·B5 | conv·remat·pruning·peak=B6 | NPU 사이클=B8 | 서술형 답안=B9(★순) | 연습문제=B10 | A: 구분하라=§9, 왜=§10, 교수 인용=§14, 퀴즈 정답=BN 의존성(§3) (§11·§13은 B로 이동/삭제)
```

### M4. B9 정렬: 교수 "가장 중요" 답안을 맨 앞으로 + 키워드 굵게 + ★ (사용성)
- 현황: B9 30개가 하나의 번호 목록이며 순서가 remat→momentum→residual→Define-and-Run→… 순. 교수가 W11에서 "가장 중요한 단어=weight stationary", "버퍼가 제일 중요", "datapath가 가장 중요"라 했는데 해당 답안이 20번째 이후에 있다.
- 조치: 순서를 ① OS vs WS ② 데이터 이동/버퍼 ③ Temporal/Spatial ④ Rematerialization ⑤ Momentum ⑥ conv 4구현(신설, P11) ⑦ BN·FlashAttention ⑧ 나머지로 재배열. 각 답안 맨 앞 `<b>키워드</b>`는 이미 있으므로 ★★★/★★만 접두. 소제목 3개(NPU·메모리 / 학습·최적화·컴파일러 / 양자화·FP·기타)를 넣으면 문제를 보고 3초 안에 위치를 고를 수 있다.

### M5. B9에 답안문이 없는 출제 후보 8개 추가 (커버리지)
A에만 있는 항목이다. 붙여넣을 문구는 3절 P1, P6, P8, P9, P11, P17, P18, P19. 특히 예상 문제 목록(컴파일러 3문제→해법, adder tree vs systolic, IR 3접근, conv 4구현)은 슬라이드 단서에서 "출제 후보"로 직접 표시된 것이다.

### M6. 교수 직접 강조 두 문장 누락 (W11)
- "datapath optimization이 가장 중요"(2교시 22:00), "global optimization(여러 연산자를 함께 봄)은 되게 중요한 인사이트"(1교시 23:55), "강의 자료 보시고 제가 주저리주저리 떠든 것들이 진짜 중요"(1교시 02:22)가 A·B 어디에도 없다. A§8 'NPU 최적화 3축' 줄에 `datapath(★교수: 가장 중요)`를, A§7 NeoCPU 줄에 `(교수: 여러 연산자를 함께 보는 global optimization이 중요한 인사이트)`를 추가. (문구 전체는 P7)

### M7. 출처 태그 체계 반전: B는 기본값을 (자)로 (읽기 방해 제거)
- 현황: B 상단 범례는 "무표시=교수 설명·슬라이드 … 단 B의 숫자 예제는 표시 없어도 대부분 (자)"라서 규칙이 스스로 모순이고, 치트라인 안에 `이동 횟수(자):`, `(자) 학습 메모리` 같은 태그가 섞여 계산 공식을 읽는 속도를 떨어뜨린다. B에서 (자)는 14개, (일)은 10개.
- 조치(글자 수 거의 불변): B 범례를 `B의 숫자 예제·연습은 기본적으로 작성자 연습용(교수 미언급). [교]=교수 설명·슬라이드 유래, (일)=일반지식`으로 교체. 본문 (자) 14개 삭제, 대신 교수·슬라이드 유래인 것만 [교] 표기: FP 변환 5단계, COO 36→33, remat 6→4, Winograd 곱20·덧1(43→≈40), TPU v1 수치, sigmoid, 3bit fixed-point, 양자화 MAC 공식. A는 현행 유지(교수/슬라이드가 기본이라 (일)·(자) 12+4개뿐이라 방해 정도 낮음).

### M8. Loop 변환 연습 부족 (교수 "이해하면 거의 끝", "오늘 가장 중요")
- 현황: 변환 예는 1D(OA[q]+=IA[q+s]*W[s]) 하나(B10)뿐이고, 7중 loop는 규칙 한 줄(B 치트라인). split/tiling 코드 예 없음. 문구는 P4, P10.

### M9. 그래프 해석형(색/노드)·peak memory 계산 연습이 사실상 없음 (W10 1교시 13:06~15:54 교수가 직접 질문 형태로 설명)
- 현황: B6에 한 줄뿐("값 a[t1~t3], b…, 그 시점 크기 합이 peak"), 숫자 답이 없다. 문구는 P2, P3.

### M10. "계산·메모리 사용" 출제 언급 대비 메모리 계산 공식 부족 (W11 1교시 01:12 직접 발언)
- 현황: 모델 크기(파라미터×바이트)와 momentum 2배 한 줄뿐. 7B 모델 크기·학습 메모리·KV cache 예 없음. 문구는 P12, P20.

### M11. A 중복·저가치 이동으로 폰트 확보 (A 숨 쉬기; 4절 참고)
- §14 둘째 문단 '사례'(약 700자)는 본문에 이미 있는 것(개/고양이→§3, DeepSeek→§1, Huawei→§5, Theano→§6, NeoCPU→§7)의 재진술이다. 삭제하고 인용 문단만 유지. 이것을 포함한 이동 후보 합계 약 3,900자(4절)로 A가 ~7.5~7.9pt 가능(문자량 비례 추정).

---

## 3. 공간 채우기 제안 (우선순위, 붙여넣을 문구 포함)
B를 ~7pt로 맞췄을 때 ~8,000자. 아래 1~16이 약 7,700자, 17~20은 여유 시. 모두 B9(서술) 또는 B10(연습)/B 해당 절에 삽입. 태그: [교]=교수 강조/슬라이드, (일)=일반지식, (자)=작성자 연습 예제.

### P1 (최우선, B9) 컴파일러 3문제 → 해법 답안 [교: W9 / 슬라이드 예상문제 1번] 약 330자
```
컴파일러가 필요한 이유(실행 모델 3문제→해법): ①Interpreted execution(Python이 매번 해석·타입체크)→컴파일 ②operator마다 DRAM↔GPU 왕복(중복 scan·전송, 대역폭 병목)→operator fusion(kernel launch도 감소) ③operator 구현이 HW마다 달라 부담→컴파일러가 HW에 맞게 자동 최적화(auto-tuning). 컴파일러의 공통 임무=fusion+quantization.
```

### P2 (B6) peak memory 손계산 + 정적 계획 [교: 개념, (자): 숫자] 약 520자
```
peak memory 예(자): a=4MB(t1~t3), b=2MB(t2~t4), c=2MB(t3~t4), d=1MB(t4). 시점별 살아있는 합 t1:4, t2:6, t3:8, t4:5 → peak=8MB(전체 합 9MB 아님). static 계획: a·b·c가 t3에 동시 생존→저장소 3개, d는 a가 죽은 뒤라 a 칸 재사용→저장소(색) 3개(값은 4개). 답안: peak memory=한 시점에 동시에 살아있는 값의 최대 합(weight+activation 전체 합 아님)이며, 엣지는 초과하면 갈 곳이 없어 모델이 올라가는지 판단하는 기준.
```
(검산: t3 = a+b+c = 4+2+2 = 8.)

### P3 (B6) 그래프 읽는 법 [교: W10 1교시 13:06~15:54] 약 330자
```
before/after 그래프 읽기: 색 하나=메모리 저장소 하나 → 색 개수↓(예 6→4)=메모리↓. 같은 연산 노드가 그래프에 또 나타나면(재계산) 노드 수↑=연산량↑. 색↓+노드↑=rematerialization(trade computation for memory), 반대로 색↑+노드↓=memoization. 색이 같고 노드만 줄면 fusion/no-op 제거.
```

### P4 (B8) conv 7중 loop OS→WS 변환 [교: 규칙, (자): 7중 확장] 약 520자
```
OS: for n,k,p,q { for c,r,s { OA[n][k][p][q] += IA[n][c][p·st+r][q·st+s] * W[k][c][r][s] } }
WS: for k,c,r,s { for n,p,q { OA[n][k][p][q] += IA[n][c][p·st+r][q·st+s] * W[k][c][r][s] } }
바깥 loop 변수=고정되는 데이터의 인덱스: (n,k,p,q)=OA→OS, (k,c,r,s)=W→WS. WS에서는 OA가 C·R·S번 부분합으로 갱신됨. MAC 총수는 불변, 데이터 이동 순서만 변경(padding 생략).
```

### P5 (B8) 재사용 횟수 공식 [교: reuse 개념, (자): 공식] 약 330자
```
conv 재사용 횟수: weight 1개 W[k][c][r][s]=N·P·Q번(WS가 유리한 이유), 입력 1개=최대 K·R·S번, 출력 1개=C·R·S번 누적. 검산: C=16,K=32,14×14,3×3,N=1 → weight 4,608개×재사용 196=903,168=MAC ✓.
```

### P6 (B9) Adder tree vs Systolic 답안 [교: "중요하다, 시간 오래 씀"] 약 560자
```
Adder tree vs Systolic(Spatial-K, 누적 차원 합치기): adder tree(NVDLA·NVIDIA)=곱을 동시에 하고 트리로 합산해 1cycle에 결과, 프로그래밍·매핑 쉬우나 트리 크기·전선 때문에 확장 어려움(폭 8~64). Systolic(TPU·Google)=부분합을 cycle마다 이웃 PE로 넘기는 파이프라인이라 첫 결과까지 지연이 있으나 이후 매 cycle 출력, 이웃끼리 짧은 연결이라 확장 쉬움(폭 8~256), 대신 타이밍 맞추기라 프로그래밍 어려움. NVIDIA=HW를 계속 최적화해 프로그램 쉽게, Google=규칙적 HW+SW 매핑.
```

### P7 (A§14 또는 B9 끝) 놓친 교수 강조 문장 [교: W11 1교시·2교시 직접 발언] 약 260자
```
교수 직접 강조(W11): "weight stationary가 가장 중요한 단어", "loop nest를 이해하면 거의 끝", "datapath optimization이 가장 중요", "MAC array보다 주변 버퍼가 중요(칩 면적이 어디 쓰였는지 보라)", "global optimization(여러 연산자를 함께 봄)은 되게 중요한 인사이트", "강의 자료 보고 제가 주저리주저리 떠든 것들이 진짜 중요", 시험=설명하라·수업에서 시간을 오래 쓴 계산·메모리 사용 방식, 답안은 간단히.
```

### P8 (B9) PTQ vs QAT + mixed precision/HAWQ [교: W7, 슬라이드] 약 650자
```
PTQ vs QAT: PTQ=학습된 모델에 calibration만 해 양자화(쉽고 빠르나 정확도↓ 가능). QAT=학습 중 forward에 fake quant(양자화된 것처럼 반올림)를 넣고 backward는 float로 갱신해 양자화 오차에 적응(정확도↑, 학습 비용↑, LLM엔 부적합→fine-tune). Mixed precision: 전부 INT8=96.7%(목표 97% 미달), 전부 INT16=메모리 2배, 민감한 일부 층만 INT16=97.08%. HAWQ=Hessian(곡률)로 층 민감도를 재 둔감 층부터 비트↓, ILP로 크기·BOPS·latency 제약 하 비트 할당(V1 첫 시도→V2 GPU 활용→V3 HW 통합·dyadic integer-only).
```

### P9 (B9) IR 3접근 + XLA vs TensorRT [교: W8~9, 슬라이드 예상문제 5번] 약 520자
```
IR 3접근: Computation graph(XLA·TensorRT)=operator 단위 fusion·no-op 제거 / Tensor loop algebra(Halide·Tensor Comprehensions)=loop order·tiling·layout·새 operator 커스터마이즈 / 둘 다(TVM). Halide·TVM 공통 원칙=알고리즘(무엇을 계산)과 스케줄(어디서·언제)의 분리: 알고리즘은 사용자, 스케줄은 컴파일러·auto-tuner(AutoTVM)가 탐색. TensorRT=NVIDIA 런타임이라 컴파일이 길면 안 돼 간단한 fusion+calibration 양자화, XLA=Google HLO IR 컴파일러(JIT·AOT, data layout 최적화).
```

### P10 (B8 또는 B6) loop split/tiling 코드 예 [교: 개념, (자): 코드] 약 560자
```
split(x,4): for x in 0..16 { f(x) } → for xo in 0..4 { for xi in 0..4 { f(xo*4+xi) } }  (16→4×4)
tiling(T): for i,j,k { C[i][j]+=A[i][k]*B[k][j] } → for io,jo,ko { for ii,ji,ki in 0..T { C[io*T+ii][jo*T+ji] += A[io*T+ii][ko*T+ki]*B[ko*T+ki][jo*T+ji] } } (작은 T×T 타일이 캐시/버퍼에 머무는 동안 재사용)
split·reorder·tiling 모두 MAC 총수 불변, 접근 순서만 변경 → 조합이 폭발해 auto-tuning(TVM schedule: split/reorder/bind).
```

### P11 (B9) conv 4구현 비교 답안 [교: "항상 GEMM이 최선이면 배울 필요 없다", ★★★] 약 560자
```
Conv 4구현(하나가 항상 최선이 아님, cuDNN이 상황에 맞게 선택): direct=loop 그대로, 단순하나 분기 많아 CPU 유리·GPU 불리 / im2col+GEMM=patch를 열로 펴 한 번의 행렬곱(GPU 최고속 연산), 단 겹친 입력 중복 복사로 메모리↑·전처리 오버헤드 / FFT=공간 conv를 주파수 element-wise 곱+inverse로, 가끔 최빠름이나 변환 비용 / Winograd=곱셈 수↓(곱6덧4→곱4덧12 shift2), 주로 3×3, 곱셈이 느린 HW 세대에서만 이득=HW 의존.
```

### P12 (B6) 메모리 계산 변형 [교: "메모리 사용 방식" 출제 언급, (자)/(일)] 약 480자
```
메모리 계산: 7B 모델 크기 FP32 28GB / FP16·BF16 14GB / INT8 7GB / INT4 3.5GB. 학습 메모리(activation 제외, FP32): SGD=weight+grad=8B/param(7B→56GB), +Momentum v=12B/param(84GB), (일) Adam=+m,v 16B/param(112GB). 예: 24GB GPU에 7B FP16(14GB)은 올라가지만 activation·KV cache에 쓸 여유는 ~10GB뿐 → peak memory로 판단.
```

### P13 (B6) fusion 이동 횟수 변형 [(자)] 약 280자
```
fusion 변형(자): 크기 N 텐서에 단항 원소별 연산 3개(예 exp→neg→relu). 따로: 3×(읽기 N+쓰기 N)=6N, launch 3회 / 합치면: 읽기 N+쓰기 N=2N(3배↓), launch 1회, 중간값은 레지스터, 정확도 변화 0.
```

### P14 (B6) sparse 저장 손계산 변형 [교: COO 36→33 손계산 설명, (일): CSR] 약 380자
```
sparse 저장: n×n에서 비제로 z개. COO=(행,열,값)×z=3z칸, 이득 조건 3z<n²(6×6: z=11→33<36 이득, z=12→36 동률). (일) CSR=행포인터(n+1)+열 z+값 z=n+1+2z(z=11→29). 100×100을 90% pruning: z=1,000→COO 3,000칸 vs dense 10,000칸, 그래도 GPU는 인덱싱·병렬화 문제로 dense 사용.
```

### P15 (B10) FP·양자화 변형 연습 [(자)] 약 520자
```
FP16 0 10101 0100000000 → E=21, e=6, 1.25×2⁶=80. BF16 1 10000000 1000000 → −1.5×2=−3.0. −0.15625 → 0.00101₂=1.01×2⁻³, E=124=01111100 → 1 01111100 0100…0. INT4(0~15)로 [−1,1] 양자화: S=2/15=0.1333, Z=round(7.5)=8(짝수쪽), r=0.5→q=round(3.75)+8=12→복원 0.533(오차 0.033≤S/2=0.067), r=0→q=8→복원 정확히 0. ReLU 출력 [0,6]을 INT8: S=6/255=0.0235, Z=0.
```

### P16 (B10) TOPS·사이클·MAC 변형 [(자)] 약 330자
```
① 64×64 MAC array, 2GHz → 4,096×2×2×10⁹=16.4 TOPS. ② MAC 903,168인 conv를 256 MAC/cycle(활용률 100%)에 돌리면 3,528cycle, 활용률 50%면 7,056cycle. ③ 1×1 conv C=64,K=128,28×28,N=1: MAC=28·28·128·64=6,422,528, weight=8,192.
```

(여기까지 약 7,700자. 아래는 여유 시.)

### P17 (B9) ML vs 시스템 performance · GPU vs NPU · PyTorch=OS [교: W3 23:11, W5, W8] 약 560자
```
ML vs 시스템 performance: 같은 단어, ML=모델 정확도(loss), 시스템=실행 속도(latency·throughput); 이 과목은 같은 모델을 더 빠르고 작게. GPU vs NPU: GPU=범용·막 짜도 돌고 output stationary 기본, NPU=정수 MAC 대량+전용 버퍼+WS+명령어 ~5개로 전력효율↑, 대신 잘못 매핑하면 안 돌고 GPU보다 빠르다는 보장 없음. NPU 회사는 NPU를 못 만들어서가 아니라 PyTorch를 못 돌려서 실패(PrimTorch가 ~250 primitive로 부담 완화), PyTorch=AI 시대의 OS.
```

### P18 (B9) Fusion vs Parallelism [교: W9 슬라이드 예상문제] 약 330자
```
Fusion vs Parallelism: fusion=한 GPU에서 합치기(메모리 왕복·launch↓, 정확도 무손실), parallelism=쪼개기. Tensor=연산 하나를 여러 GPU에(weight 분할·입력 동일 분배·끝에 gather), pipeline=layer별로 GPU에 나눠 순차 흐름, data=배치 분할. 이상은 1/N이나 통신·동기화 오버헤드로 정확히 1/N은 안 됨.
```

### P19 (A§3 또는 B9) memoization 숫자 예 + LUT [교: W3 memoization 예, 슬라이드] 약 260자
```
memoization 예: 입력 조합이 제한적이면 결과를 표(LUT)에 저장해 재사용(예: 3·4→12 저장). 메모리가 빠르고 연산이 느릴 때 이득. NPU는 비선형(ReLU 등)을 LUT로 구현, 촘촘할수록 메모리↑. rematerialization은 정반대(메모리 부족→재계산).
```

### P20 (B9) memory-bound vs compute-bound 한 단락 [(일), prefill/decode 설명 보강] 약 330자
```
(일) arithmetic intensity=FLOPs/byte. decode=행렬×벡터: weight 원소를 한 번 읽어 MAC 1회(2 FLOPs)만 하므로 FP16에서 ~1 FLOP/byte → 메모리 대역폭 병목(GPU 비효율). prefill=행렬×행렬: weight를 여러 토큰에 재사용해 compute-bound(GPU 적합). 같은 논리가 NPU의 버퍼·WS(데이터 재사용으로 이동 비용↓)와 fusion(왕복↓)의 동기.
```

---

## 4. A 숨 쉬기: A→B 이동·삭제 후보 (A 단독 사용성 유지 조건)
| 후보 | 크기 | 조치 | 단독 A 안전성 |
|---|---|---|---|
| A§10 이중 줄(BF16, 누산기, outlier, FP16→INT16, weight 작게, pruning GPU, NPU WS·버퍼) | ~1,900자 | 삭제(B9에 답안 있음). M1의 미니 치트 650자로 대체 | 본문 §2·§7·§8에 같은 내용 있어 안전 |
| A§14 '사례' 문단 | ~700자 | 삭제(본문 중복) | 안전 |
| A§2 FP8/MXFP4/NVFP4 줄 | ~350자 | 삭제(B2 표에 FP8/FP4 있음) 또는 `FP8·FP4는 범위 좁아 scale 필수, 묶음별 scale(MX/NVFP4)` 한 줄로 | 안전 |
| A§9 일부 행(TensorRT↔XLA, torch.compile↔vLLM, FlashAttention↔sparse, Z↔지수 bias) | ~500자 | B9의 P9·P17 안에서 설명 | 구분표는 A 핵심이므로 ML↔시스템·OS↔WS·guard↔fallback은 유지 |
| A§8 TPU v2/v3 수치 | ~150자 | 삭제(교수 미낭독) | 안전 |
| A§6 XLA 백엔드(LLVM/NVPTX/OpenCL/HIP) | ~150자 | B로 | 안전 |
| A§4 sigmoid 숫자 | ~200자 | B6로 | 안전 |
- 합계 약 3,950자 삭제+650자 추가 → 순 3,300자 감소(약 19%) → 면적 기준 ~7.5pt 전후(추정, 렌더링 미확인). 단독 A에서 서술은 §1~§8 본문과 §9 구분표로 충분하고, 서술 모범답안(B9)과 연습(B10)이 사라져도 계산 공식은 M1 미니 치트로 남는다.

---

## 5. 구조·사용성 평가 (요약)
| 항목 | 평가 | 근거/조치 |
|---|---|---|
| 문제 보고 찾는 속도 | 보통→개선 필요 | A는 번호 섹션이라 빠르나 B9는 목록. M3·M4 |
| 섹션 순서 | 대체로 좋음 | A: 개요→FP→DL2→DL3→PyTorch→컴파일러→최적화→NPU→구분→왜→용어→인용. 시험 비중(NPU·최적화)이 뒤쪽에 있어 ★와 찾기 줄로 보완 |
| ★ 표시 | 변별 약함 | M2 |
| 중복·잡음 | A·B9 이중 | M1·M11. 특히 Winograd 수치가 A표·B6·B9에 3번, remat이 A§7·B6·B9·B 치트·A§14에 5번 |
| 출처 태그 | B에서 방해 | M7(기본값 반전, 인라인 (자) 14개 제거). A는 허용 |
| 결번 §11·§13 | 혼란 | M3 한 줄 설명 |

## 6. 커버리지 표
충분=서술(B9)+계산·연습 모두 있음 / △=한쪽 부족 / ✗=없음. 근거는 교수 강조(출처 W=주차, 교시 시각).

| 교수 길게·반복·강조 항목 | 근거 | A 위치 | 서술 답안(B9) | 계산·연습(B) | 판정(조치) |
|---|---|---|---|---|---|
| Weight stationary / OS↔WS | W11 "가장 중요한 단어" 다회 | §8·§9 | OS vs WS(20번째, M4) | B8, B10 1D 1문제 | △ 연습(P4) |
| Loop nest 변환 | W11 2교시 "이해하면 거의 끝" | §8 | ✗(변환 답안 없음) | 7중 loop 없음 | ✗ → P4·P10 |
| 버퍼가 제일 중요, 칩 면적 | W11 2교시 36:35 | §8 | 있음 | double buffering | 충분 |
| Temporal/Spatial reuse | W11 정의 질문 가능 | §8 | 있음 | 재사용 횟수 공식 없음 | △ → P5 |
| Datapath optimization 최강조 | W11 2교시 22:00 | 3축에 명시 없음 | 3축에 한 줄 | - | △ → M6·P7 |
| Adder tree vs systolic | W11 "중요, 시간 오래" | §8·§9 | ✗(3축에만) | B8 시뮬(자) | △ → P6 |
| TPU v1 계산 | 슬라이드 계산 후보 | §8 | - | 치트·B10 | 충분(변형 P16) |
| Rematerialization | W10·W9 "오늘 제일 중요" | §7·§9 | 있음 | B6·B10 | 충분 |
| 그래프 해석(색=저장소, 노드=연산) | W10 13:06 직접 질문 | §7 한 문장 | 한 문장 | ✗ 숫자 예 없음 | △ → P3 |
| Peak memory / static vs dynamic / inplace | W9 2교시 35:27 | §7 | static만, **peak ✗** | 한 줄 | △ → P2 |
| Pruning(GPU 이득 無)·COO 손계산·structured | W10 반복 강조 | §7 | 있음 | B6 36→33 | 충분(P14 변형) |
| Neurosurgeon/SIEVE/NeoCPU | W11 NeoCPU 길게 | §7 | 한 줄 | B6(자) | 충분(global 인용 M6) |
| Momentum 비용 | W3·4·5 반복 | §3 | 있음 | B6 | 충분 |
| Residual 장단점 | W4 | §3 | 있음 | - | 충분 |
| ML vs 시스템 performance | W3 23:11 | §3 | ✗ | - | △ → P17 |
| Conv 4구현 비교 | W5 "항상 GEMM이면 배울 필요 없다" | §3 표 | im2col·Winograd 1개만 | B6 | △ → P11 |
| Conv 크기·MAC·weight 수 | 슬라이드 계산 | §3 | - | B6·B10 | 충분 |
| BN·softmax·FlashAttention | W5·W11 퀴즈 정답 | §3 | 있음 | B6 숫자 | 충분 |
| FP 변환·한계·BF16 | W5 다회 | §2 | 있음 | B1~B3·B10 | 충분(P15 변형) |
| 양자화 S/Z·MAC·누산기·calibration | W7 | §2 | 있음 | B4·B5 | 충분 |
| PTQ vs QAT, mixed precision, HAWQ | W7 | §2 | ✗ | - | △ → P8 |
| Fusion 5단계, vertical/horizontal | W9 | §6 | 있음 | B6 8→4 | 충분(P13) |
| 컴파일러 3문제→해법 | W8, 예상문제 | §6 | ✗(부분) | - | △ → P1 |
| IR 3접근, XLA vs TRT, 알고리즘/스케줄 | W8~9 | §6 | 스케줄 일부 | - | △ → P9 |
| Loop split/reorder/tiling | W9 | §6 | 있음 | 코드 예 ✗ | △ → P10 |
| Parallelism(tensor/pipeline/data) | W9 | §6·§9 | ✗ | - | △ → P18 |
| torch.compile 4요소, guard/fallback, Dispatcher | W7~8, 그림 "많이 보일" | §5 | 있음 | B10 | 충분 |
| Define-and-Run vs By-Run | W7 | §5 | 있음 | - | 충분 |
| Backprop vs Autodiff | W5 | §4 | 있음 | sigmoid | 충분 |
| 메모리 계산(모델 크기·학습·KV) | W11 "메모리 사용 방식" | 치트 1줄 | ✗ | momentum만 | △ → P12·P20 |
| memoization ↔ remat | W9 | §3·§9 | 있음 | 숫자 예 ✗ | 충분(P19) |
| 시험 형식·규정 | W11 1교시 | §0 | - | - | 충분 |
