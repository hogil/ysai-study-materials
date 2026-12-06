## 한 장 요약

### 요약 1. 세 종류의 모델 한눈에

| 항목 | 이미지 모델 | 비디오 모델 | 월드 모델 (이 수업의 정의) |
|---|---|---|---|
| 모델링 대상 | 월드의 한 순간(스냅샷) | 월드의 촬영본(일어남직한 일) | 사용자 개입에 반응하는 월드 |
| 조건이 도착하는 때 | 한 번 | 한 번 또는 프레임별 open loop | 프레임별 **closed loop** |
| 출력 | 이미지 1장 | 비디오 한 통(동시에) | 액션에 반응하며 **이어지는** 비디오 |
| 시간 구조 | 없음 | 고정 길이, 양방향 가능 | causal, 자기회귀, 길이 제한 없음 |
| 평가의 초점 | 화질, 텍스트 정렬 | 시간 일관성 | + 액션 충실도, 물리 타당성, 장기 일관성 |
| 대표 예 | 이미지 생성 도구 | Veo 3 | Genie 3, GameNGen, DIAMOND, Cosmos 3, PERSIST, UniState |

### 요약 2. 인터랙티비티의 세 요건과 해법

| 요건 | 풀어 쓰면 | full attention이 어려운 이유 | 해법의 방향 | 사례 |
|---|---|---|---|---|
| Causal | t는 t+1을 못 본다 | 미래 프레임을 참조 | causal 마스크 + 자기회귀 | p16의 삼각형 마스크 |
| Real-time | 약 16 fps | 클립 전체를 한 번에 디노이징해 첫 반응이 느림 | 적은 스텝(증류), 프레임/청크 단위 생성, KV cache | CausVid 4스텝, GameNGen 20 FPS(4스텝) |
| Unbounded length | 한정된 문맥 안에서 무한 길이 | 비용이 N^2, 학습 길이 고정 | 창/rolling KV cache, 오차 누적 억제(forcing) | Self Forcing, Diffusion Forcing |
| (부산물) 학습-샘플링 불일치 | 학습 조건 != 샘플링 조건 | - | forcing 기술군(노이즈 증강, 독립 잡음 수준, 자기 롤아웃) | GameNGen 잡음 증강, 7장 |

### 요약 3. 월드 모델을 개선하는 네 가지 접근: 설계 선택 비교

| 접근 | 풀려는 문제 | 핵심 아이디어 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|---|
| causal + AR + forcing (p13-p17) | 인터랙티비티 | 과거만 보고 다음 프레임, 분포 불일치 보정 | 실시간 반응, 긴 롤아웃 | 기억이 창 길이로 제한, 장기 일관성 |
| Cosmos 3 (p22-p28) | 기능 분산, 데이터 부족 | 두 탑(Reasoner/Generator) + 공유 attention, 5모달리티를 한 모델에 | 이해-생성-액션 통합, 합성 데이터와 정책 | 큰 모델(16B/64B), DM이 양방향이라 프레임 단위 실시간은 아님 |
| PERSIST (p31-p32) | 장기 일관성 | 3D 월드 프레임을 명시적 상태로, 카메라를 조회 키로 | 일관성, 화면 밖 동역학, 편집 | 정답 3D 지도 필요, 유한 영역, 실시간 아님 |
| UniState (p33) | 물체 개입 제어 | 메모리와 개입을 한 월드 좌표계에, 6자유도 변환, SAJG/TAA | 물체-카메라 분리 제어, 재방문 일관성 | 깊이 품질 의존, 시야 밖 상호작용 불가, 작은 물체/빠른 움직임 |

### 요약 4. 사례 모델 비교

| 모델 | 무엇을 | 액션 입력 방식 | 기반 | 기억 | 특이점 |
|---|---|---|---|---|---|
| GameNGen (2024) | DOOM 실시간 | 액션 임베딩이 text cross-attention을 대신 | Stable Diffusion 1.4 | 최근 64프레임 | 잡음 증강, 4스텝 20 FPS |
| DIAMOND (2024) | 아타리/CS:GO 월드 모델, 안에서 RL | adaptive group norm | U-Net 확산 | 최근 몇 프레임 | Atari 100k 평균 1.46 |
| Genie (2024) | 라벨 없는 영상에서 플레이 가능 환경 | 잠재 액션(8개 코드) | 토크나이저 + 동역학 모델 | 자기회귀 | 11B |
| Cosmos 3 (2026) | 다모달 월드 모델 | 도메인별 투영 후 액션 토큰 | 사전학습 VLM 두 탑 | 청크 단위 | 16B/64B |
| PERSIST (2026) | 장기 일관성 | 액션 + 월드/카메라 | 두 디노이저 + 카메라 모델 | 3D 상태(고정 비용) | 정답 복셀 필요 |
| UniState (2026) | 물체 제어 | 6자유도 변환 + 카메라 궤적 | Cosmos3-Nano I2V 위 어댑터 | 3D 상태 + 롤아웃 간 갱신 | 사진 한 장에서 시작 |

### 요약 5. 한 문장으로 정리

비디오 모델이 "미리 준 조건으로 영상 한 통"을 만든다면, 월드 모델은 **액션을 받아 한 걸음씩 이어 가며(closed loop), 물리적으로 말이 되고, 오래 기억하는** 모델이며, 이를 위해 causal 구조와 forcing, 통합 모델(Cosmos 3), 명시적 상태(PERSIST, UniState)가 각각 다른 약점을 메운다.

## 시험 대비 총정리

> 이 절은 **필자가 만든 공부용 정리**이며 교수가 공지한 출제 범위가 아니다. 이 덱 전사(00:00-44:10)에서 교수가 시험 범위를 직접 말한 곳은 확인되지 않는다. 전사는 자동 인식이라 틀릴 수 있다. 아래는 "교수가 강조한 말"과 "슬라이드에 있는 개념"을 기준으로 필자가 우선순위를 세운 것이다(추정).

### 한 쪽 요약

**정의.** 이미지 모델은 월드의 한 순간(스냅샷), 비디오 모델은 월드의 촬영본(일어남직한 일)을 만든다. 이 수업의 **월드 모델**은 사용자의 개입(액션)에 반응하며 영상을 **이어 가는** 모델이다. 조건이 한 번이 아니라 프레임마다 도착하는 **closed loop**가 핵심이다(교수가 "되게 중요하다"고 짚음). "물리적으로 말이 된다"는 물리 방정식을 푼다는 뜻이 아니라 영상으로 보이는 결과가 그럴듯하다는 뜻이다.

**인터랙티비티 세 요건.** (1) Causal: t는 t+1을 못 본다(causal 마스크, 자기회귀). (2) Real-time: 약 16 fps(슬라이드의 기준)이며 프레임당 62.5 ms, 4스텝이면 스텝당 약 15.6 ms. (3) Unbounded length: 한정된 문맥(bounded context) 안에서 무한 길이, 창/rolling KV cache. 양방향 full attention은 세 요건을 모두 위반한다. 비용 예: 5프레임에서 full 25쌍 대 causal 15쌍($N^2$ 대 $N(N+1)/2$), 600프레임에서 360,000 대 180,300 대 8프레임 창 4,772. causal은 필요조건일 뿐 속도를 자동으로 보장하지 않는다.

**부산물: 학습 조건 != 샘플링 조건.** 학습은 진짜 앞 프레임(teacher forcing), 샘플링은 자기 출력을 조건으로 쓴다. 작은 오차가 누적된다(가상 모형 $e_t=0.02\times1.05^{t-1}$: $t=50$에서 0.218, $t=100$에서 2.505. GameNGen은 20-30스텝 뒤 붕괴). forcing은 기술군이다(노이즈 증강, 독립 잡음 수준의 Diffusion Forcing, 자기 롤아웃의 Self Forcing, 증류의 CausVid 4스텝). 상세는 7장.

| 접근 | 풀려는 문제 | 핵심 | 강조 / 희생 |
|---|---|---|---|
| GameNGen(2024) | DOOM 실시간 | 액션 임베딩이 text cross-attention을 대신, SD 1.4, 최근 64프레임, 맥락 잡음 증강(최대 0.7), 4스텝 20 FPS | 실시간 / 게임 하나 |
| DIAMOND(2024) | 월드 모델 안에서 RL | adaptive group norm으로 액션 주입, Atari 100k 평균 1.46 | 모델 안 학습 / 소형 |
| Genie(2024) | 라벨 없는 영상에서 환경 | 잠재 액션 8개 코드, 11B | 라벨 불필요 / 실제 키 입력이 아님 |
| Cosmos 3(2026) | 이해-생성-액션 통합 | 5모달리티 6클래스, Reasoner(AR, causal) + Generator(diffusion, Full Attention) 두 탑이 층마다 attention 공유, 16B/64B, 후훈련 세 갈래(점선은 미래) | 통합, 합성 데이터/정책 / 큰 모델, DM 양방향이라 프레임 단위 실시간 아님 |
| PERSIST(2026) | 장기 일관성 | 3D 월드 프레임을 명시적 상태로, World Denoiser -> Camera Model -> World Projection -> Pixel Denoiser | 일관성, 화면 밖 동역학 / 정답 3D 지도, 유한 영역, 실시간 아님 |
| UniState(2026) | 물체 개입 제어 | 메모리와 개입을 한 월드 좌표계에, 6자유도 변환, SAJG(가이던스), TAA(증강), Cosmos3-Nano I2V 위 어댑터 | 물체-카메라 분리 제어 / 깊이 품질 의존, 시야 밖 상호작용 불가 |

**숫자 몇 개.** SAJG $V_{final}=\alpha V_j+(1-\alpha)V_{routed}$, $V_{routed}=G_sV_s+(1-G_s)V_j$($V_s=1.0,V_j=3.0,G_s=1,\alpha=0.25$이면 1.5). Cosmos 3 forward dynamics DROID PSNR: Ctrl-World 22.99, Nano 25.52, Super 26.04 dB. 흐름 매칭 장난감: 정답 속도는 슬라이드 기준 $X_1-X_0$.

**왜(한 줄씩).** causal + forcing은 반응 속도와 긴 롤아웃을 얻는 대신 기억이 창 길이로 제한된다. Cosmos 3는 기능을 한 모델로 모아 데이터 부족과 분산을 줄인다. PERSIST는 창 밖 망각과 암묵적 상태를 명시적 3D 상태로 해결한다. UniState는 "같은 화면 변화가 물체 이동인가 카메라 이동인가"의 모호성을 한 좌표계로 푼다. 현실 학습은 위험하고 비싸고 느려서(p24) 월드 모델 안에서 에이전트를 학습시키는 것이 다음 덱(6장)의 주제다.

### 꼭 구분할 것

**① 이미지 모델 / 비디오 모델 / 월드 모델**

| 항목 | 이미지 | 비디오 | 월드 모델(이 수업) |
|---|---|---|---|
| 조건이 도착하는 때 | 한 번 | 한 번 또는 프레임별 open loop | 프레임별 closed loop |
| 출력 | 이미지 1장 | 비디오 한 통(동시에) | 액션에 반응하며 이어지는 비디오 |
| 시간 구조 | 없음 | 고정 길이, 양방향 가능 | causal, 자기회귀, 길이 제한 없음 |
| 평가의 초점 | 화질, 텍스트 정렬 | 시간 일관성 | + 액션 충실도, 물리 타당성, 장기 일관성 |

**② Cosmos 3의 두 탑**

| 항목 | Reasoner | Generator |
|---|---|---|
| 역할 | 이해(언어/추론) | 생성(diffusion) |
| attention | AR, causal | Full Attention(causal 아님) |
| 인코더 | ViT(이해) | VAE(생성) |
| 공유 | 두 탑 모두 사전학습 VLM에서 초기화("init from Reasoner", generator 사전학습 중 reasoner 탑은 얼림). 층마다 attention을 공유한 한 네트워크(두 모델의 앙상블이 아님). DM 질문은 AR+DM 전부, AR 질문은 AR만 보는 규칙 | |

**③ PERSIST와 UniState (둘 다 명시적 3D 상태지만 목적이 다르다)**

| 항목 | PERSIST | UniState |
|---|---|---|
| 목적 | 일관성과 긴 롤아웃 | 사용자의 물체 개입 제어 |
| 상태 만들기 | 학습된 동역학으로 매 스텝 진화(정답 3D 지도로 학습) | 사진 한 장 + 깊이로 상태를 만들고 개입은 사용자가 지정 |
| 핵심 부품 | 두 디노이저 + 카메라 모델 + 기하 투영(신경망 아님) | 6자유도 변환, SAJG, TAA, 어댑터(백본은 얼림) |
| 한계 | 정답 3D, 유한 영역, 실시간 아님 | 깊이 품질, 시야 밖 상호작용 불가, 작은 물체/빠른 움직임 |

**④ 액션의 종류와 오차 대책**

| 모델 | 액션 | 오차 누적 대책 |
|---|---|---|
| GameNGen, DIAMOND | 실제 키 입력(라벨) | 잡음 증강 / 설계 분석 |
| Genie | 라벨 없는 영상에서 배운 잠재 액션 | (이 장에서 다루지 않음) |
| Cosmos 3 | 도메인별 투영 후 행동 토큰 | 이 장에서 다루지 않음 |
| PERSIST | 액션 + 월드/카메라 | Diffusion Forcing + 고정 10% 노이즈 증강 |

### A. 반드시 말할 수 있어야 하는 것 (정의와 구분)

1. **월드 모델의 정의와 사다리**: 이미지(스냅샷) -> 비디오(촬영) -> 월드 모델(월드가 돌아가는 것, 액션 + 텍스트 -> 비디오). "정의는 사람마다 다르다"는 단서와 "월드를 렌더한 것"이라는 선긋기(강의 06:06). 
2. **open loop vs closed loop**: 조건을 한 번에 vs 프레임마다 직전 결과를 보고. p11 도식, 물병과 페인트 예. 교수가 "되게 중요하다"고 짚은 개념(강의 14:07).
3. **무엇 x 언제 표**에서 월드 모델의 칸(per frame, closed loop, dynamics = action).
4. **인터랙티비티 3요건**: causal, real-time(약 16 fps), unbounded length(bounded context). "Bidirectional (full) attention violates all."
5. **학습 조건 != 샘플링 조건**과 exposure bias. forcing은 기술군(상세는 7장).
6. **Cosmos 3**: 5모달리티, 6클래스, Reasoner(AR, causal) + Generator(diffusion, full), 공유 attention, init from Reasoner(VLM), 후훈련 세 갈래(점선 = 미래).
7. **장기 일관성**: 원인(창 밖 망각, 명시적 상태 없음)과 PERSIST 구조(World Denoiser -> Camera Model -> World Projection -> Pixel Denoiser).
8. **상태로 제어하기**: UniState의 아이디어(메모리와 개입을 같은 월드 좌표계에서).

### B. 계산 문제 (직접 풀어 보기)

1. 5프레임에서 full과 causal의 attention 쌍 수. 답: 25, 15. 일반식 N^2, N(N+1)/2.
2. 600프레임에서 full, causal, 8프레임 창. 답: 360,000, 180,300, 4,772(= 8 x 600 - 28).
3. 16 fps의 프레임당 시간과 4스텝일 때 스텝당 시간. 답: 62.5 ms, 약 15.6 ms.
4. causal 마스크 후 journey 행 [0.20, 0.16]의 재정규화. 답: 0.556, 0.444.
5. 점수 [2.0, 1.0, 0.5]에서 마지막을 가렸을 때의 softmax. 답: [0.731, 0.269, 0].
6. e_t = 0.02 x 1.05^(t-1)에서 t = 50의 값. 답: 0.218. t = 100: 2.505.
7. 프레임 5장, 프레임당 토큰 4개에서 프레임 단위 causal 마스크의 쌍 수. 답: 16 x 15 = 240 (토큰 단위 causal은 210, full은 400).
8. 832 x 480, 81프레임 영상의 Cosmos 3 VAE 토큰 수. 답: 15 x 26 = 390 토큰/프레임, 21프레임, 8,190.
9. 흐름 매칭 장난감: x0 = (0,0), x1 = (4,2), t = 0.25의 x_t와 정답 속도. 답: (1, 0.5), (4, 2).
10. 8^5의 의미. 답: 키 8종, 길이 5 액션 시퀀스의 가짓수 32,768.
11. SAJG: V_s = 1.0, V_j = 3.0, G_s = 1, α = 0.25의 V_final. 답: 1.5.
12. Cosmos 3 forward dynamics 숫자: DROID PSNR(Ctrl-World 22.99, Nano 25.52, Super 26.04 dB).

### C. 서술형으로 연습할 질문과 답안 뼈대

**Q1. 비디오 모델과 월드 모델의 차이를 세 가지로 설명하라.**
뼈대: (1) 조건: 액션을 입력으로 받고 한 번이 아니라 프레임마다 도착(closed loop). (2) 구조: causal + 자기회귀 + 실시간 + 길이 제한 없음. (3) 요구: 물리적 타당성과 장기 일관성. 예: 페인트 롤러(p9), 의자 영상(p20).

**Q2. 양방향 full attention이 인터랙티브 월드 모델에 부적합한 이유를 설명하라.**
뼈대: 슬라이드 결론은 "세 요건 모두 위반". 이유 (1) 미래 프레임을 참조해 인과성 위반(교수가 설명한 유일한 이유), (2)(3)은 필자 해석(클립 전체를 한 번에 디노이징해 첫 반응이 느림, N^2 비용과 고정 학습 길이). 계산 예 25 대 15, 360,000 대 4,772. causal이어도 속도가 자동으로 보장되는 것은 아님을 덧붙인다.

**Q3. 학습 조건 != 샘플링 조건 문제를 설명하고 해법의 방향을 쓰라.**
뼈대: 학습은 진짜 앞 프레임을 조건으로(teacher forcing), 샘플링은 자기 출력을 조건으로. 작은 오차가 누적(가상 모형 0.02 -> 2.5, GameNGen 20-30스텝 뒤 붕괴). 해법: 잡음 증강(GameNGen), 독립 잡음 수준(Diffusion Forcing), 자기 롤아웃 학습(Self Forcing), 증류(CausVid). 상세는 7장.

**Q4. Cosmos 3의 구조를 설명하고 설계 선택의 의미를 말하라.**
뼈대: 두 탑(Reasoner = VLM의 AR/causal, Generator = diffusion/full), 층마다 공유 attention(DM 질문은 AR+DM 전부, AR 질문은 AR만), ViT(이해)와 VAE(생성) 두 인코더, 3D MRoPE와 실제 시간 정렬, 입출력 구성만 바꿔 여섯 클래스. 강조: 이해와 생성의 통합, 매 층의 텍스트 조건. 희생: 큰 모델, DM의 양방향으로 프레임 단위 실시간은 아님.

**Q5. 장기 일관성 문제와 PERSIST의 해법을 설명하라.**
뼈대: 창 밖 망각과 암묵적 상태. PERSIST는 에이전트 중심 3D 월드 프레임을 매 스텝 갱신하고, 카메라를 조회 키로 투영해(기하 연산) 픽셀 디노이저의 가이드로 쓴다. 고정 비용 메모리, 화면 밖 동역학. 한계: 정답 3D 지도, 유한 영역, 실시간 아님.

**Q6. 현실에서 에이전트를 학습시키는 것의 문제와 월드 모델의 역할을 설명하라.**
뼈대: 위험, 비용, 느림(p24). 월드 모델 안에서 에이전트를 돌려 (영상, 액션) 데이터 수집. 전제: 물리적 타당성(쿠션 예), 액션 충실도. Cosmos 3의 점선(Interactive Environment)은 앞으로의 목표.

### D. 흔한 실수 모음

- "월드 모델 = 세상 전체 시뮬레이션"이라고 쓰기 (이 수업은 월드의 렌더된 버전).
- closed loop를 "프레임을 하나씩 만든다"로만 정의하기 (고리가 핵심).
- causal 마스크에서 대각선(자기 자신)을 가리는 것으로 그리기 (대각선은 보인다).
- Cosmos 3의 Generator도 causal이라고 쓰기 (슬라이드상 Full Attention, causal은 AR 쪽).
- PERSIST의 월드를 "한 번 만들고 고정"이라고 쓰기 (고정 크기 영역이고 매 스텝 갱신되는 진화하는 상태).
- 흐름 매칭 정답 속도를 X_0 - X_1로 쓰기 (슬라이드는 X_1 - X_0, Cosmos 3 논문은 방향이 반대).

### 예상 질문과 모범 답안

> 위 `C. 서술형으로 연습할 질문과 답안 뼈대`는 뼈대만 주므로, 여기서는 다른 유형(계산/추적, 그림 읽기, 비교, 한계)의 질문에 완성된 답안을 준다. 모두 (필자 예상)이며 출제 범위가 아니다.

**Q1. (계산/추적, 필자 예상)** 5프레임짜리 영상에서 full attention과 causal attention이 계산하는 (질의, 키) 쌍은 각각 몇 개이고, 일반식은?
**모범 답안.** full은 모든 프레임이 모든 프레임을 보므로 $5\times5=25$쌍, causal은 프레임 $t$가 $1..t$만 보므로 $1+2+3+4+5=15$쌍이다. 일반식은 각각 $N^2$과 $N(N+1)/2$이다. 마스크는 삼각형이고 대각선(자기 자신)은 보인다. 600프레임이면 full 360,000, causal 180,300, 8프레임 창은 4,772($=8\times600-28$)쌍이라 창을 두면 비용이 길이에 거의 선형으로 늘어난다. (→ 3절, 슬라이드 p13-p17)

**Q2. (이유, 필자 예상)** causal이면 실시간인가? 16 fps가 실시간의 "정의"인가?
**모범 답안.** 아니다. causal은 필요조건일 뿐이다. 16 fps는 슬라이드가 쓴 기준이지 정의가 아니며, 프레임당 $1/16=62.5$ ms 안에 다음 프레임을 만들어야 한다. 디노이징 4스텝이면 스텝당 약 15.6 ms이다. 실제 속도는 스텝 수와 모델 크기에 달렸고, 그래서 증류(CausVid 4스텝)나 GameNGen의 4스텝 20 FPS 같은 방법이 필요하다. "무한 길이"도 무한 메모리가 아니라 슬라이드가 못 박은 bounded context 안의 이야기다. (→ 3절, 슬라이드 p13-p17)

**Q3. (비교, 필자 예상)** GameNGen, DIAMOND, Genie는 액션을 어떻게 다루고 어떻게 다른가?
**모범 답안.** GameNGen은 실제 키 입력(라벨)을 액션 임베딩으로 만들어 Stable Diffusion 1.4의 text cross-attention 자리에 넣고 맥락 프레임에 잡음 증강(최대 0.7)을 더해 4스텝 20 FPS를 낸다. DIAMOND는 처음부터 학습한 U-Net 확산에서 residual 블록의 adaptive group norm으로 액션을 주입하고 그 월드 모델 안에서 RL을 학습한다(Atari 100k 평균 1.46). Genie는 라벨 없는 영상에서 잠재 액션(8개 코드)을 배운다. 이 장 p9-p12의 액션은 앞의 둘처럼 실제 키 입력이다. (→ 2절, 슬라이드 p9-p12)

**Q4. (그림 읽기, 필자 예상)** p16의 삼각형 마스크와 causal 마스크 후 attention 행의 재정규화를 설명하라. journey 행이 $[0.20,0.16]$이면?
**모범 답안.** causal은 미래 칸(행보다 오른쪽 열)을 가려 삼각형 모양이 된다. 가려진 점수는 softmax에서 0이 되도록 하고 남은 값이 다시 합이 1이 되게 재정규화한다. $[0.20,0.16]$이면 합이 0.36이므로 $0.20/0.36=0.556$, $0.16/0.36=0.444$이다. 점수 $[2.0,1.0,0.5]$에서 마지막을 가리면 softmax는 $[0.731,0.269,0]$이다. 틀리기 쉬운 점은 대각선을 가린다고 그리는 것인데, 자기 자신은 보인다. (→ 3절, 슬라이드 p16)

**Q5. (한계, 필자 예상)** Cosmos 3로 프레임 단위 실시간 월드 모델을 만들 수 있는가? 설계상 한계를 설명하라.
**모범 답안.** 이 장의 설명으로는 어렵다. Generator(diffusion 탑)는 슬라이드상 Full Attention(양방향)이고 청크 단위로 생성하며, causal인 것은 AR 쪽(Reasoner)이다. 모델도 16B/64B로 크다. 이 절은 Cosmos 3의 자기회귀 오차 누적 대책도 다루지 않는다. 또 Cosmos 3의 가상 학습 환경(Interactive Environment)은 p27에서 점선, 즉 앞으로의 목표로 표시된다(합성 데이터 생성과 Policy는 실선). 반대로 이 설계가 강조하는 것은 이해-생성-액션의 통합과 합성 데이터/정책 후훈련이다. (→ 6절, 슬라이드 p22-p28)

**Q6. (그림 읽기, 필자 예상)** PERSIST의 한 스텝을 따라가며 상태와 화면이 어떻게 분리되는지 설명하라.
**모범 답안.** World Denoiser가 에이전트 주변의 고정 크기 3D 월드 프레임(잠재)을 한 스텝 갱신하고, Camera Model이 카메라 파라미터(시야뿔)를 정하며, World Projection이 3D 격자를 카메라 평면으로 투영(신경망이 아닌 기하 연산)해 가이드를 만든다. Pixel Denoiser가 그 가이드로 화면을 그린 뒤 결과가 다음 스텝으로 되먹임된다. 화면에 보이지 않는 동굴의 물도 상태에서 차오르고(논문 Fig. 8), 카메라가 조회 키라서 같은 월드를 다시 보면 일관성이 유지된다. 한계는 정답 3D 지도로 학습해야 하고 유한 영역만 기억하며 실시간이 아니라는 점이다. (→ 8절, 슬라이드 p31-p32)

**Q7. (이유, 필자 예상)** UniState에서 SAJG와 TAA는 각각 무엇을 위해 있고, 어떤 식이 나오는가?
**모범 답안.** SAJG(Scene-Anchored Joint Guidance)는 개입과 카메라의 효과가 뒤섞여 배경이 지정한 카메라 궤적에서 벗어나는 문제를 막는다. 개입 없이 같은 카메라 궤적으로 렌더한 카메라 전용 참조를 앵커로 두고 두 번 평가해 $V_{final}=\alpha V_j+(1-\alpha)V_{routed}$, $V_{routed}=G_sV_s+(1-G_s)V_j$로 섞는다($V_s=1.0,V_j=3.0,G_s=1,\alpha=0.25$이면 $0.25\times3.0+0.75\times1.0=1.5$). TAA(Transport-Aligned Augmentation)는 학습 때는 정확한 물체 잠재를 쓰고 추론 때는 변환된 기하로 옮긴 잠재를 쓰는 불일치(3.5절과 같은 계열)를 줄이는 증강이다. 논문 표 2에서 정답 물체 잠재 + TAA가 가장 좋았다. (→ 9절, 슬라이드 p33)

**Q8. (이유, 필자 예상)** 물리 벤치마크 점수가 낮은 것과 영상이 가짜처럼 보이는 것은 같은가? 쿠션 위 케틀벨과 종이 예로 설명하라.
**모범 답안.** 다르다. 화질이 훌륭해도 컵이 중력과 무관하게 떠 있을 수 있고, 거꾸로 화질이 나빠도 물리적으로 맞을 수 있어서 화질 지표(FID, FVD)와 물리 타당성은 따로 재야 한다. 쿠션 예에서 기대되는 물리는 무거운 케틀벨(30 lb, 약 13.6 kg, 힘 약 133 N)은 쿠션을 크게 누르고(가정한 강성 2,000 N/m에서 약 6.7 cm), 종이(5 g 가정, 약 0.05 N)는 쿠션을 거의 못 누르고 종이 자신이 구부러지는 것이다. 질량이나 강성처럼 보이지 않는 속성을 겉모습에서 추론해야 해서 어렵다. 연구 방향은 생성하는 쪽과 평가하는 쪽(Physics-IQ의 MSE, Spatial IoU, Spatiotemporal IoU, Weighted spatial IoU) 두 가지다. (→ 7절, 슬라이드 p29-p30)

### 자주 틀리는 포인트

> 위 `D. 흔한 실수 모음`에 없는 항목만 보충한다(본문 `자주 헷갈리는 점` 상자에서).

- **속도 = 물리의 속도?** 아니다. 흐름 매칭의 속도는 데이터 공간에서 잡음이 데이터로 변하는 방향 벡터다. 슬라이드는 $t=0$이 잡음이지만 책에 따라 $t=0$이 데이터인 경우도 많으니 그림의 $X_0$, $X_1$ 표기를 먼저 확인한다.
- **비디오 모델 = 이미지 모델 여러 번?** 아니다. 프레임을 따로 만들면 깜빡거린다. 시간축을 같이 다뤄야 하므로 입력이 입체가 되고 비용이 폭증한다(일).
- **Genie의 액션과 GameNGen/DIAMOND의 액션을 같은 것으로 본다.** Genie의 잠재 액션은 라벨 없는 영상에서 배운 코드, 나머지는 실제 키 입력이다.
- **causal이면 자동으로 실시간, "무한 길이" = 무한 메모리라고 쓴다.** causal은 필요조건일 뿐이고 무한 길이는 bounded context 안의 이야기다.
- **forcing = 학습 기법 하나, causal로 바꾸면 해결?** forcing은 기술군이다. 불일치는 자기 출력이 입력이 되는 자기회귀에서 생기고(교수는 양방향의 불일치를 언급하지 않았다), exposure bias는 현상, teacher forcing은 그 원인이 되는 학습 방식의 이름이다. 불일치의 조건은 앞 프레임(과 액션)이며 텍스트 프롬프트가 아니다.
- **"물리적으로 말이 된다" = 물리 엔진이 있다?** 아니다. 물리 방정식을 푸는 것이 아니라 영상 결과가 그럴듯하도록 학습한 모델이다.
- **Reasoner와 Generator는 독립된 두 모델이고 16B는 8B 두 개의 앙상블?** 아니다. attention을 공유한 한 네트워크이고 16B는 두 탑을 합친 값이다. 노이즈 토큰은 "입력 노이즈"가 아니라 복원할 대상과 시간 정보를 담은 토큰이다.
- **PERSIST와 UniState를 같은 목적으로 쓴다.** 둘 다 명시적 3D 상태지만 PERSIST는 일관성과 긴 롤아웃, UniState는 물체 개입 제어다.

## 용어집

| 용어 | 뜻 |
|---|---|
| 월드 모델(World model) | 액션 등 조건에 반응해 월드를 비디오로 생성하는 모델(이 수업의 정의). |
| 상태 / 관측 / 행동 | 세계의 숨은 모든 정보 / 그중 화면처럼 보이는 일부 / 월드에 가하는 입력. |
| 액션(Action) | 방향키, 시점 이동, 로봇 관절 명령 등 모델의 입력. "native modality"는 모델이 직접 받는 입력 종류라는 뜻. |
| open loop / closed loop | 조건을 미리 다 주고 한 번에 생성 / 직전 결과를 보고 조건을 주는 순환. |
| 인터랙티비티 | causal + 실시간(약 16 fps) + 길이 제한 없음. |
| causal attention | 토큰(프레임)이 자기 이후를 못 보게 가리는 어텐션. 마스크는 아래쪽 삼각형. |
| full(양방향) attention | 모든 토큰이 서로 보는 어텐션. |
| 자기회귀(AR) | 앞에서 뒤로 하나씩 만들며 앞의 것을 조건으로 쓰는 생성. |
| KV cache | 과거 토큰의 Key, Value를 저장해 재사용하는 기법(causal에서 가능). |
| 마스크 / 재정규화 | 볼 수 없는 칸을 가리는 표 / 가린 뒤 남은 칸의 합이 1이 되게 다시 나누는 것. |
| exposure bias | 학습에는 정답 이전 입력, 추론에는 자기 출력이 입력으로 들어가 생기는 불일치. |
| forcing | 이 불일치를 줄이는 기술군(teacher, diffusion, self forcing 등). |
| 잡음 증강(noise augmentation) | 학습 때 맥락 프레임에 일부러 노이즈를 더해 모델이 자기 출력의 오차를 고치게 하는 기법. |
| DiT | 트랜스포머를 쓴 확산 모델(Diffusion Transformer). |
| VAE / 잠재 공간 | 영상을 작은 격자로 압축/복원하는 모델 / 그 압축된 표현 공간. |
| 흐름 매칭 / 속도 | 잡음에서 데이터로 가는 속도장을 학습하는 생성 방법 / 그 방향 벡터. |
| Cosmos 3 | NVIDIA의 omnimodal 월드 모델(언어, 이미지, 비디오, 오디오, 액션). |
| Mixture-of-Transformers(MoT) | 모달리티별로 따로 파라미터를 가진 탑을 두고 attention만 공유하는 구조. |
| Reasoner / Generator | Cosmos 3의 AR(VLM, causal) 탑 / 확산(full) 탑. |
| 3D MRoPE | 시간, 높이, 너비 좌표를 토큰마다 배정하는 위치 임베딩(Cosmos 3는 시간을 실제 시간에 맞춤). |
| Forward / Inverse dynamics | (관측 + 액션) -> 다음 관측 / (관측들) -> 액션. |
| Policy / World-Action 모델 | 영상과 액션을 함께 예측하는 모드. |
| 물리 피지컬 AI | 로봇, 자율주행처럼 현실에서 행동하는 AI. |
| 사물 영속성 / 월드 일관성 | 가려지거나 시점을 돌려도 사물이 그대로 있다는 성질. |
| PERSIST | 3D 월드 프레임을 명시적 상태로 두는 월드 모델(Garcin et al., ICML 2026). |
| World Denoiser / Camera Model / World Projection / Pixel Denoiser | PERSIST의 네 모듈. |
| UniState | 메모리와 사용자 개입을 같은 3D 월드 좌표계에 두는 제어 가능한 월드 시뮬레이션(Jeong et al., 2026). |
| SAJG / TAA | UniState의 샘플링 가이던스 기법 / 학습 증강 기법. |
| VideoPhy, Physics-IQ, PhyWorldBench, WorldScore | 물리/월드 평가 벤치마크(상세는 8장). |

## 더 읽을 거리

이 장에서 실제로 내용을 읽고 쓴 논문이다(arXiv 번호).

- **NVIDIA, Cosmos 3: Omnimodal World Models for Physical AI**, arXiv 2606.02800 (2026). 6절의 모든 구조 서술.
- **Garcin et al., Beyond Pixel Histories: World Models with Persistent 3D State (PERSIST)**, arXiv 2603.03482 (ICML 2026). 8절.
- **Jeong et al., UniState: Unifying Memory and Intervention for Controllable World Simulation**, arXiv 2610.25414 (2026). 9절.
- **Valevski et al., Diffusion Models Are Real-Time Game Engines (GameNGen)**, arXiv 2408.14837 (ICLR 2025).
- **Alonso et al., Diffusion for World Modeling: Visual Details Matter in Atari (DIAMOND)**, arXiv 2405.12399 (NeurIPS 2024).
- **Bruce et al., Genie: Generative Interactive Environments**, arXiv 2402.15391 (2024).
- **Chen et al., Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion**, arXiv 2407.01392 (NeurIPS 2024).
- **Yin et al., From Slow Bidirectional to Fast Autoregressive Video Diffusion Models (CausVid)**, arXiv 2412.07772 (CVPR 2025).
- **Huang et al., Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion**, arXiv 2506.08009 (2025).
- **Kwon et al., HARIVO: Harnessing Text-to-Image Models for Video Generation**, arXiv 2410.07763 (ECCV 2024).
- **Motamed et al., Do generative video models understand physical principles? (Physics-IQ)**, arXiv 2501.09038 (2025).
- **Bansal et al., VideoPhy**, arXiv 2406.03520, **VideoPhy-2**, arXiv 2503.06800; **Gu et al., PhyWorldBench**, arXiv 2507.13428; **Duan et al., WorldScore**, arXiv 2504.00983. 초록 수준으로만 사용(8장에서 본격 사용).
- 흐름 매칭 세 논문(슬라이드 p4): Lipman et al. 2022, Liu et al. 2022, Albergo et al. 2022(2장에서 다룸).
- 슬라이드 각주에만 이름이 나오고 이 장에서 내용을 확인하지 못한 것: Genie 2, Genie 3, Causal Forcing(ICML 2026), Helios(2026). (확인 불가)

## 부록: 읽기 안내

### 부록 A. 출처 태그

| 태그 | 의미 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글이나 그림에서 읽은 것 |
| (논문) | 슬라이드가 인용했거나 이 장이 읽은 논문 원문에서 확인한 것 |
| (강의) | 교수가 한 말(전사 기준). `> 🎓 강의 메모`는 짧은 요약 |
| (일) | 일반 지식이나 필자의 직접 계산, 직접 그린 도식 |
| (추정) | 근거가 약한 필자의 해석 |
| 확인 불가 | 슬라이드, 논문, 전사에서 확인되지 않음 |

시각 표기 `[mm:ss]` 대신 본문에서는 (강의 mm:ss)로 적었다. 시각은 `week7_lecture_transcript.md`의 기록이다.

### 부록 B. 전사 오인식 정정

| 전사의 표기 | 정정 | 근거 |
|---|---|---|
| 뮤지컬 AI | Physical AI | 28:04의 맥락(로봇, 자율주행) |
| 디피션 폴싱, 세트 폴싱 | Diffusion Forcing, Self Forcing(추정) | 25:14, 슬라이드 p13 각주 |
| 유 전 스 스 | Your journey starts with one step의 일부 | 슬라이드 p16 |
| 미디어, 미디어가 워낙 | Veo(Google)로 보임 | 슬라이드 p5 Veo 3, 27:12 문맥 |
| 월드 디노 유저 / 셀 기노미저 | World Denoiser / Pixel Denoiser | 슬라이드 p32 |
| 세 분의 비디오가 | 세 번째로 비디오가(보정) | 43:45 문맥 |
| 월드 프로테이션 | World Projection | 38:52, p32 |
| 롤러가 "뱅글뱅글" 등 | 루프를 가리키는 표현 | 14:07 문맥 |
| "비디오 모델이 시험에 나올..." 등 시험 언급 | 이 구간에는 없음 | 전체 확인 |

### 부록 C. 슬라이드-절 대응표

| 슬라이드 | 내용 | 절 |
|---|---|---|
| p1 | 표지 (멀티모달및비디오, World models, 어영정) | 본문 없음 (표지) |
| p2 | 강의 계획 | 1.1 |
| p3-p4 | 흐름 매칭 복습 | 1.2, 1.3 |
| p5-p7 | 비디오 모델 복습, 이미지 vs 비디오, HARIVO | 1.4-1.6 |
| p8, p12 | 무엇 x 언제 표 | 1.7, 2.4 |
| p9-p11 | 월드 모델 정의, 액션, open/closed loop | 2.1-2.3 |
| p13 | 인터랙티비티 3요건 | 3.1 |
| p14-p16 | 자기회귀, causal attention | 3.2-3.4 |
| p17 | forcing | 3.5 |
| p18-p19 | 로드맵, Part 4 구성 | 4 |
| p20-p21 | 의자 영상, 비디오 vs 월드 모델 | 5 |
| p22-p28 | Cosmos 3 | 6 |
| p29-p30 | 물리적 타당성 | 7 |
| p31-p32 | 장기 일관성, PERSIST | 8 |
| p33 | 상태로 제어하기(UniState) | 9 |
| p34 | World model for RL(다음 덱) | 10 |

### 부록 D. 해결된 불확실성과 남은 불확실성

**논문으로 해결된 것.**

- p32의 출처가 PERSIST 논문임, World Projection이 기하 연산임, 월드 프레임이 48^3이며 매 스텝 갱신되는 진화하는 상태임.
- p33의 링크가 UniState 논문임, 굴착기 상부 회전(그림 1(e))이 교수의 "바퀴는 가만히 두고 위에 것만 돌린다"에 해당하는 것으로 읽힘.
- p25의 "init from Reasone"은 두 탑이 모두 사전학습 VLM에서 초기화됨을 뜻함(논문 2.3.1절), ViT와 VAE를 둘 다 쓰는 이유(논문 2.1.1절).
- p27 점선(Interactive Environment)은 미래 목표임(논문 그림 2 캡션).

**남은 불확실성.**

1. p2 강의 계획에서 괄호와 화살표가 정확히 어느 주차 이동을 뜻하는지.
2. p18 "the loop is the model"과 Part 5 "Emergent understanding"의 정확한 의미.
3. Genie 2/3, Causal Forcing, Helios의 구조(자료 미확인).
4. p26 오른쪽 영상이 생성물인지 실제 촬영인지, p31 영상의 사라짐 장면(정지 이미지에서는 안 보임).
5. Cosmos 3 forward dynamics를 프레임 단위 인터랙티브로 쓸 수 있는지(논문은 청크 단위만 보고, 이 책의 판단은 추정).
6. 교수의 시험/퀴즈 범위(이 구간 전사에 언급 없음).
