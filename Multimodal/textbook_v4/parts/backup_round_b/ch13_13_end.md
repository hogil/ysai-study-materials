## 시험·퀴즈 관련 강의 언급

> 이 절은 **녹취에서 실제로 확인되는 발언만** 적는다. 녹취(`week14_lecture_transcript_v2.md`)는 기계 전사본이라 단어가 깨지거나 문장이 어색하게 이어지는 곳이 많고, 아래 인용도 그 영향을 받는다. **시험이나 퀴즈의 범위, 날짜, 형식에 대한 교수의 명시적 발언은 녹취에서 찾지 못했다.** 이 장의 `시험 대비 총정리`는 슬라이드 내용과 일반적 중요도에서 만든 필자의 공부 안내이며, 교수가 공지한 범위가 아니다.

녹취(49분 20초) 전체를 읽고 시험, 퀴즈, 기말, 범위, 점수와 관련된 말을 찾은 결과는 다음과 같다. (강의, 기계 전사)

| 시각 | 녹취의 표현(짧은 인용) | 해석과 한계 |
|---|---|---|
| 40:41 | "엄청 기억하시라고 하는 건 아니고, ... 아, 그러게 이런 거 안 맞는데 어떻게 하지 정도의 의문을 가질 수 있으면 충분히 좋은 정도" | 방법 설명 중간의 복잡한 기술적 문제(예: 4프레임 카메라 문제, 좌표 변환)를 **세부까지 외우라는 것은 아니고** 문제의식 정도면 충분하다는 취지로 읽힌다. 시험 범위에 대한 말은 아니다. |
| 31:16, 36:09 | "기술적 디테일이긴 한데 그냥 알아두시면 좋을 것 같습니다", "뭐 이 정도의 TMI군요" | 식 전개(워핑 식, PRoPE)를 "알아두면 좋은 정도"로 소개. 중요도 표시는 약하다. |
| 38:49 | "이게 고민거리라는 것 정도만 기억해 주시고" | Temporal Unfold 문제(한 토큰에 카메라 4개)를 **문제의 존재 정도만** 기억하라는 말. |
| 42:37 | "...정도는 잘 설명하지는 않겠지만, 짜투리 시간에 한 번쯤, 이게 뭔가요? 기말고사 보니 좋다는 건 아니고, 여러분들 다른 상식상" | **유일하게 "기말고사"라는 단어가 나오는 곳**이다. 앞 문장이 지표(FID나 FPS 같은 용어로 전사됨)를 가리키는 듯하고, 지표의 뜻은 수업에서 길게 설명하지 않을 테니 짬이 날 때 찾아보라는 취지로 보인다. 뒤의 "기말고사 ... 아니고"는 기말고사 **출제 여부를 단정하는 말이 아닌 것**으로 읽히지만, 전사가 불완전해 **출제된다/안 된다 어느 쪽도 확정할 수 없다.** |
| 46:43 | "앞으로는 이렇게 명시적인 것도 잘 쓰는, 암묵적인 것도 잘 쓰는 게 계속 중요합니다" | 강의의 **시사점**(take-home)이다. 시험 언급은 아니나 요약 문제의 핵심 메시지로 쓸 만하다. |
| 48:34 이후 | 질문 시간의 일부 문장이 남아 있으나 의미가 불분명 | 퀴즈나 다음 주 일정에 관한 말은 없다. |

**정리.** 이 녹취에서 **퀴즈 일정, 시험 범위, 출제 형식에 관한 확정적 발언은 없다.** "다음 주에 뵙겠습니다" 같은 마무리 말도 확인되지 않았다(녹음 끝부분이 질문 응답으로 끝남). 따라서 이 장에서 "시험에 나온다"고 단정하는 표현은 쓰지 않았고, 아래 `시험 대비 총정리`는 필자의 추정에 따른 공부 안내다. 시험 범위는 반드시 공식 공지로 확인할 것.

## 한 장 요약

### 슬라이드 한 줄 요약 (p2-p31)

| 쪽 | 내용 | 한 줄 |
|---|---|---|
| p2 | World Model | 현실의 3D 공간, 시간, 소리, 행동을 흉내 내는 생성 모델(latent world representation) |
| p3 | 요건 1 물리 | 생성 장면은 현실 물리를 잘 반영해야 한다(썰기, 반사) |
| p4 | 요건 2 메모리 + 물리 연구 흐름 | VLM이 계획, 생성기가 생성(Cosmos 3). Out-of-sight is not out-of-mind |
| p5 | 메모리 강조 | 시야 밖 대상도 되돌아오면 같은 모습(노점 아이, 문) |
| p6 | 오늘의 주제 | Explicit vs Implicit, or New |
| p7-p8 | 벤 다이어그램 | Explicit = 3D primitive 사용, Implicit = feature 내 retrieval 학습, 겹침 = MosaicMem |
| p9 | Explicit 정의 | 2D -> 외부 3D 기하 캐시로 lift, retrieval = 투영/렌더, ControlNet 또는 latent concat |
| p10 | Explicit 장단점 | + 기하 일관성 강제, + 전용 3D로 grounding(편향 감소), - 정적 장면 위주 |
| p11 | Latent Spatial Memory | RGB 대신 latent를 3D에 저장, 렌더-인코드 왕복 제거 |
| p12 | LiveWorld | 정적 점 구름 + monitor가 시야 밖 동역학을 진행 |
| p13 | Implicit 정의 | world state를 latent에 저장, posed frame feed-back, attention retrieval(FOV overlap) |
| p14 | Implicit 장단점 | + Flexibility, + 미분 가능, - egomotion 부정확과 drift, - redundancy로 느림 |
| p15 | MosaicMem | 3D primitive 사용 + feature 내 retrieval |
| p16 | 구성 | Representation(explicit식), Conditioning(implicit식), Retrieval(implicit식) |
| p17 | 표현 | 메모리 단위: 점/스플랫 < **패치** < 프레임 |
| p18-p19 | 패치 lift | 기성 3D 추정기로 깊이를 구해 패치를 3D로 들어 올림, 패치 = latent patch |
| p20 | Conditioning | 검색된 패치를 flatten해 DiT에 컨텍스트로 이어 붙임 |
| p21 | WarpLatent | 패치를 그대로 쓰지 않고 목표 뷰에 맞춰 latent를 워핑 |
| p22 | WarpRoPE | RoPE 위치도 목표 뷰에 맞춰 워핑, (u', v') = Pi(K_j T_j T_i^-1 K_i^-1 (u, v, D)) |
| p23 | Retrieval | self-attention에서 retrieval (카메라: PRoPE, 텍스트: cross-attention) |
| p24 | 카메라 조건 | 워핑은 간접적 -> 직접적 camera conditioning 필요 = PRoPE |
| p25 | PRoPE | 상대 카메라 포즈 RoPE: Attn = D(.)Attn(D^T Q, D^-1 K, D^-1 V), D = 블록 대각(d/2 카메라, d/2 RoPE) |
| p26 | Temporal Unfold | 한 토큰에 4프레임 -> 카메라 4개 모두 유지 |
| p27 | vs Explicit | Dynamic과 카메라가 더 좋음(Temporal Unfold의 영향?) |
| p28 | vs Implicit | explicit anchor 덕에 카메라 제어와 retrieval이 좋음 |
| p29 | Ablation 1 | ControlMLP < PRoPE < MosaicMem w/o PRoPE: 정렬이 중요 |
| p30 | Ablation 2 | Warped Latent = 카메라, Warped RoPE = 화질/dynamic, 혼합이 최고 |
| p31 | Conclusion | explicit 파트는 카메라 + 일관성, implicit 파트는 attention retrieval로 자연스러운 생성 |

### 세 가지 메모리 비교

| | 명시적(Explicit) | 암묵적(Implicit) | MosaicMem(Hybrid) |
|---|---|---|---|
| **무엇을 저장하나** | 3D primitive(점, 복셀, 3D 가우시안) | 포즈가 붙은 프레임 전체(또는 압축 토큰) | latent 패치 + 3D 위치 |
| **어디에** | 모델 밖 3D 캐시 | 모델의 latent(토큰, 중간 특징) | 3D 위치로 색인된 latent 패치 |
| **쓰기** | 깊이 추정 후 3D로 lift | 프레임 + 포즈를 추가 | 패치별 깊이로 lift |
| **읽기** | 광학 투영/렌더 | FOV 규칙 + attention | 3D로 보이는 패치 선택 + Warp -> attention |
| **조건 주입** | ControlNet, latent concat | 프레임 축 토큰 연결 | 토큰 연결 + PRoPE |
| **갱신/잊기** | 전역 3D 갱신(어려움), 잊기 대부분 없음 | 프레임 추가, 삭제 없음 | 패치 추가, 편집용 삭제/이동 |
| **비용** | 3D 재구성/렌더 비용(RGB면 큼) | 문맥 토큰 수 증가(n^2) | 필요한 패치만(토큰 절약) |
| **강점** | 기하 일관성, 카메라 정확도, 편향 감소 | 동적, 비강체, 미분 가능 | 두 장점(+ 편집, 안정적 갱신) |
| **실패 양상** | 움직이는 물체에서 캐시가 틀어짐, 오차 누적, 정적 출력 | 카메라 오차, drift, 느림, 흐릿한 압축 | 큰 회전에서 메모리 부족(PRoPE 필요), 3D 추정기 의존 |

### 핵심 식과 기호

| 식 | 이름 | 의미 |
|---|---|---|
| `dX^lambda/d lambda = u_theta(X^lambda, lambda | I, L, C, M)` | flow matching(식 1) | 노이즈에서 영상으로 가는 속도장, **M = 공간 메모리**가 조건 |
| `(u', v') = Pi(K_j T_j T_i^-1 K_i^-1 (u, v, D))` | 워핑 좌표(식 2) | 소스 뷰의 (u, v, D)를 목표 뷰 (u', v')로: 소스 카메라 -> 세계 -> 목표 카메라 -> 이미지 평면 |
| `Attn_PRoPE = D (.) Attn(D^T (.) Q, D^-1 (.) K, D^-1 (.) V)` | PRoPE attention | Q, K, V를 토큰별 행렬 D로 변환, attention 후 D |
| `Q_t1^T (D_t1 D_t2^-1) K_t2` | 상대 변환 | 점곱에 두 토큰 행렬의 비만 남음(좌표계 불변) |
| `D_t = [[D_Proj, 0],[0, D_RoPE]]`, `D_Proj = I_{d/8} (x) P~` | PRoPE의 D | 위 d/2는 카메라 투영 4 x 4 블록 반복, 아래 d/2는 2D RoPE |
| `P~_i1 P~_i2^-1` | 상대 투영 변환 | view i2 좌표계 -> view i1 좌표계 |
| `a = o * w_o - d * w_t` | WorldMem 검색 신뢰도 | 겹침 점수에서 시간 차 벌점을 뺌 |

### 표 1 숫자 한눈에 (낮을수록 좋음: RotErr, TransErr, FID, FVD, LPIPS)

| 방법 | RotErr | TransErr | FID | FVD | SSIM | PSNR | LPIPS | Dynamic |
|---|---|---|---|---|---|---|---|---|
| 명시적(4개) 범위 | 1.42~1.61 | 0.12~0.14 | 74.67~77.41 | 301.77~372.08 | 0.64~0.66 | 21.58~22.01 | 0.15~0.17 | 1.18~1.41 |
| 암묵적(WorldMem, CaM) | 5.87, 4.65 | 0.49, 0.43 | 85.72, 85.32 | 403.50, 392.11 | 0.47, 0.49 | 15.34, 15.78 | 0.46, 0.42 | 1.67, 1.72 |
| ControlMLP alone | 6.51 | 0.52 | 89.17 | 458.45 | 0.37 | 13.55 | 0.56 | 1.84 |
| PRoPE alone | 4.91 | 0.36 | 86.44 | 412.85 | 0.45 | 14.32 | 0.52 | 1.75 |
| MosaicMem w/o PRoPE | 0.79 | 0.11 | 73.18 | 250.84 | 0.68 | 22.33 | 0.14 | 2.11 |
| PRoPE + Warped Latent | 0.66 | 0.08 | 75.46 | 268.13 | 0.65 | 21.49 | 0.15 | 1.98 |
| PRoPE + Warped RoPE | 0.70 | 0.09 | 71.89 | 243.59 | 0.69 | 22.80 | 0.12 | 2.24 |
| **MosaicMem (full)** | **0.51** | **0.06** | **65.67** | **232.95** | **0.75** | **23.57** | **0.11** | **2.58** |

### 이 장에서 다룬 방법들의 한 줄 계보

| 방법 | 분류 | 한 줄 | 식별자 |
|---|---|---|---|
| GEN3C | explicit | 깊이 -> 3D 점 구름 캐시 -> 렌더 조건 | arXiv 2503.03751 (CVPR 2025) |
| Uni3C | explicit | 점 구름 PCDController, 카메라 + 사람 동작 | arXiv 2504.14899 |
| I2VControl-camera | explicit(슬라이드 분류) | 점 궤적 기반 카메라 제어 | arXiv 2411.06525 |
| VMem | explicit(표 1) | 서펠로 과거 뷰 색인, 보이는 뷰 검색 | arXiv 2506.18903 |
| VWM | explicit + episodic | TSDF 정적 점 구름 + 참조 프레임 + 최근 프레임 | arXiv 2506.05284 |
| LSM-World | explicit(latent) | latent를 3D에 저장, 렌더-인코드 제거 | arXiv 2606.09828 |
| LiveWorld | explicit + 동적 | monitor로 시야 밖 동역학 진행 | arXiv 2603.07145 |
| Context-as-Memory | implicit | 프레임 축 연결 + FOV 검색 | arXiv 2506.03141 |
| WorldMem | implicit | 메모리 뱅크 + 상태 임베딩 + memory attention | arXiv 2504.12369 |
| WorldPack | implicit(압축) | 공간 관련도 기반 압축률 | arXiv 2512.02473 |
| WorldPlay | implicit | 문맥 재구성 + temporal reframing + context forcing | arXiv 2512.14614 |
| RTFM | implicit | posed frame = 공간 메모리(KV 캐시), context juggling | World Labs 블로그 |
| PRoPE | 카메라 위치 인코딩 | 상대 투영 변환 RoPE | arXiv 2507.10496 (NeurIPS 2025) |
| **MosaicMem** | **hybrid** | **패치 lift + 토큰 연결 + Warp + PRoPE** | **arXiv 2603.17117** |

## 시험 대비 총정리

> **이것은 필자(교재 저자)가 슬라이드 내용과 일반적 중요도에서 만든 공부 안내이며, 교수가 공지한 시험 범위가 아니다.** 시험 형식과 범위는 공식 공지를 따르자. 위 `시험·퀴즈 관련 강의 언급` 절에서 보듯 녹취에는 범위에 대한 확정 발언이 없다.

### A. 정의 체크리스트 (한 줄로 말할 수 있어야 한다)

- [ ] 월드 모델 두 요건: **현실 물리**, **메모리**. "Out-of-sight is not out-of-mind"의 뜻.
- [ ] **Explicit memory**: input image나 생성 비디오를 external 3D geometric cache로 lift, 저장 단위는 point/voxel/3D Gaussian splat(3D primitive), retrieval은 optics-based(투영/렌더링), 생성기에는 ControlNet 또는 latent concatenation style로 주입.
- [ ] **Implicit memory**: world state를 model의 latent representation에 저장, posed frame을 feed-back하고 attention으로 retrieval(retrieval + conditioning 모두 attention, 고려하는 geometry는 FOV overlap 정도).
- [ ] **MosaicMem**: explicit과 implicit을 합친 hybrid spatial memory. 패치를 3D로 lift(explicit식 표현), 토큰으로 이어 붙이는 조건과 attention 검색(implicit식).
- [ ] **메모리 단위**: explicit = 점/스플랫, implicit = 프레임 전체, MosaicMem = 패치(latent patch).
- [ ] **WarpLatent**, **WarpRoPE**, **PRoPE**, **Temporal Unfold**, **Memory Alignment**, **Retrieved Mosaic**.
- [ ] **posed frame**, **egomotion**, **drift**, **revisit**, **FOV overlap**, **KV cache**, **flow matching에서 M**.

### B. 비교 체크리스트

- [ ] 명시적 대 암묵적: 장점 / 단점 각각(p10, p14), 서로 거울상이라는 것.
- [ ] MosaicMem이 각각에게서 가져온 것(5절 표)과 대가(저장 효율 노랑 2).
- [ ] WarpLatent 대 WarpRoPE(카메라 정확도 대 화질, dynamic / explicit 성격 대 implicit 성격), 혼합이 최고.
- [ ] PRoPE 대 ControlMLP(MLP 가산 대 attention 상대 변환), PRoPE 대 WarpRoPE(카메라 제어 대 메모리 정렬).
- [ ] Temporal Unfold의 세 선택지(하나 선택, 평균, 모두 유지).
- [ ] GEN3C(렌더 조건, 정적), Context-as-Memory(FOV 검색), WorldMem(시간 벌점), WorldPack(압축률 배분), WorldPlay(temporal reframing), LiveWorld(monitor), LSM-World(latent 메모리).

### C. 식과 메커니즘 체크리스트

- [ ] 식 (2)를 **오른쪽부터** 말로 풀고 **숫자로 계산**(f = 100, D = 2, 카메라 0.5 이동 -> (15, 20)).
- [ ] PRoPE: Q, K, V 변환 -> attention -> D로 복귀 / 점곱에 D_t1 D_t2^-1 / 블록 대각 d/2 + d/2 / P~는 K와 T를 합친 4 x 4.
- [ ] 한 청크의 흐름: lift -> 검색 -> 워핑 -> flatten, 토큰 나열 -> DiT(self-attn에서 retrieval, cross-attn 텍스트) -> 기록.
- [ ] attention이 retrieval이 되는 이유를 softmax 숫자 예로(2.0, 0.5, -1.0 -> 0.786, 0.175, 0.039).
- [ ] 쌍선형 보간으로 WarpLatent가 값을 섞는 예(0.4 x 10 + 0.6 x 20 = 16).
- [ ] 문맥 길이 n에 대해 attention 비용 n^2, KV 캐시 메모리 선형.

### D. 숫자 체크리스트 (기억할 만한 핵심 수치)

- 3D VAE 시간 압축 **4배**(한 latent 토큰 = 4프레임), 청크 **80프레임**, **2분** 항법, 샘플링 **50 스텝**, 기반 모델 **Wan 2.2 5B**, **250k 스텝**, 배치 64, **8 x H100**, Mosaic Forcing **16 FPS(640 x 360)**.
- 표 1: MosaicMem (full) **RotErr 0.51, TransErr 0.06, FID 65.67, FVD 232.95, SSIM 0.75, PSNR 23.57, LPIPS 0.11, Dynamic 2.58**. 명시적 RotErr 1.42~1.61, 암묵적 4.65, 5.87. w/o PRoPE 0.79.
- LSM-World: **10.57배 빠름, 55배 적은 메모리**. WorldPack: 유효 문맥 **4 -> 22프레임**. Context-as-Memory: 문맥 크기 20, 속도 0.97 fps.

### E. 예상 문제 유형과 모범 답안 요지 (필자의 추정)

1. **서술형(정의/비교)**: "명시적 메모리와 암묵적 메모리를 정의하고 각각의 장단점을 쓰시오." -> A와 B의 항목을 문장으로. 장점 둘(기하 일관성 직접 강제, 전용 3D로 grounding해 편향 감소) / 단점(정적 장면, 움직이는 물체의 캐시 갱신 어려움), 암묵적은 장점(flexibility, 미분 가능) / 단점 둘(egomotion 부정확과 drift, redundancy로 느림).
2. **서술형(방법)**: "MosaicMem이 두 방식의 장점을 어떻게 결합하는지 representation, conditioning, retrieval 측면에서 설명하시오." -> 5~6절 요약.
3. **계산형**: "주어진 K, T, D로 식 (2)를 계산하라" 또는 "위치 (40, 20), 깊이 2, 카메라 0.5 이동 후 위치는?" -> 기초 6과 6절의 숫자.
4. **구조형**: "PRoPE의 D 행렬 구조를 그리고 d/2, d/2가 각각 무엇을 담당하는지 설명하라." -> 7절.
5. **표 해석형**: "표 1에서 Warped Latent와 Warped RoPE의 차이를 해석하라." / "w/o PRoPE와 full의 차이는 무엇을 뜻하는가." -> 8절.
6. **빈칸/OX**: "RotErr는 낮을수록 좋다.", "WarpRoPE는 위치 좌표를, WarpLatent는 특징 값을 변환한다.", "MosaicMem의 메모리 단위는 프레임이다(X, 패치)."
7. **개념 비교**: "context window, KV cache, memory의 차이", "RAG와 세계 모델 메모리의 차이"(기초와 9절).

### F. 자주 하는 실수 모음

- 낮을수록 좋은 지표를 높을수록으로 읽기(RotErr 0.51을 나쁘다고 착각).
- "Retrieval이 attention"을 "검색 규칙이 전혀 없다"로 오해(3D 위치로 후보를 미리 선별).
- LSM-World를 implicit으로 분류(3D 좌표에 색인되고 투영으로 읽으므로 explicit).
- explicit/implicit을 심리학 용어로 오해.
- PRoPE를 MosaicMem의 발명으로 오해(기존 NeurIPS 2025 기법).
- WarpRoPE와 PRoPE를 같은 것으로 오해.
- Temporal Unfold의 원인을 모르고 "프레임이 여러 개라서"로만 답함(원인은 3D VAE 시간 압축으로 한 토큰이 4프레임을 대표).
- 표의 모든 비교가 공정하다고 가정(기반 모델과 데이터 차이, 저자 제안 지표).

## 용어집

| 용어 | 뜻 |
|---|---|
| **Ablation** | 구성 요소를 하나씩 빼거나 바꿔 각 요소의 기여를 보는 실험 |
| **Anchor(앵커)** | 기하학적으로 확정된 기준점. 슬라이드: explicit anchor 덕에 카메라 제어가 좋음 |
| **Attention** | 토큰 쌍의 관련도를 계산해 값(V)을 가중합하는 연산. 계산량은 토큰 수의 제곱 |
| **Autoregressive Update** | 새로 만든 프레임을 메모리에 다시 써 넣는 되먹임 |
| **Back-projection(역투영)** | 픽셀과 깊이로 3D 점을 복원하는 것 |
| **Bilinear grid sampling(쌍선형 샘플링)** | 소수 좌표의 값을 주변 네 칸을 거리 가중으로 섞어 구하는 보간. WarpLatent에 쓰임 |
| **Camera conditioning** | 카메라 정보를 생성기에 알려 주는 방법 |
| **Chunk(청크)** | 한 번에 생성하는 영상 구간(MosaicMem: 80프레임) |
| **Consistency Score** | 논문이 정의한 memory retrieval 정확도(SSIM, PSNR, LPIPS, 대응 영역) |
| **Consolidation(통합)** | 기억을 장기 저장으로 굳히는 과정(사람). 일반 개념 |
| **Context window(문맥 창)** | 모델이 한 번에 볼 수 있는 입력 길이의 한계 |
| **ControlNet** | 학습된 생성 모델 옆에 조건 전용 가지를 붙여 조건을 주입하는 방법 |
| **Depth(깊이)** | 카메라에서 점까지의 거리 |
| **DiT** | Diffusion Transformer. 토큰을 Transformer로 처리해 영상을 만드는 구조 |
| **Drift** | 재방문 때마다 작은 오차가 쌓여 점점 어긋나는 현상 |
| **Dynamic Score** | 평균 광학 흐름 크기. 물체 움직임의 세기 |
| **Egomotion** | 1인칭 시점에서 카메라 자신의 움직임 |
| **Embedding(임베딩)** | 데이터를 숫자 벡터로 바꾼 표현 |
| **Episodic memory(일화 기억)** | 언제 어디서 일어난 구체적 사건의 기억 |
| **Explicit memory(명시적 메모리)** | 장면을 3D primitive로 외부에 저장하고 투영/렌더로 꺼내는 메모리 |
| **Extrinsics(외부 파라미터, T)** | 카메라의 위치와 방향 |
| **FID / FVD** | 생성물과 실제의 특징 분포 거리(이미지/영상). 낮을수록 좋음 |
| **Flatten** | 2D 격자를 한 줄 토큰열로 펴는 것 |
| **Flow matching** | 노이즈에서 데이터로 가는 속도장을 학습해 ODE로 생성하는 방법 |
| **FOV overlap** | 두 카메라의 시야(Field of View)가 겹치는 정도 |
| **Frustum** | 카메라가 보는 사각뿔 모양의 영역 |
| **Gaussian splat** | 흐릿한 3D 타원체들로 장면을 표현하는 방식 |
| **Hybrid memory** | explicit과 implicit의 장점을 섞은 메모리(MosaicMem) |
| **Implicit memory(암묵적 메모리)** | world state를 모델 latent에 저장하고 attention으로 꺼내는 메모리 |
| **Intrinsics(내부 파라미터, K)** | 카메라 자체의 성질(초점거리, 주점) |
| **KV cache** | 이미 계산한 키/값을 저장해 재사용하는 방식 |
| **Latent / Latent patch** | VAE로 압축된 격자 / 그 조각 |
| **LPIPS / PSNR / SSIM** | 지각적 거리(낮을수록 좋음) / 픽셀 오차 기반 / 구조적 유사도(높을수록 좋음) |
| **Lift(들어 올리기)** | 2D 정보를 깊이로 3D에 올리는 것 |
| **Memory Alignment** | 검색된 패치를 목표 뷰에 맞추는 워핑 단계(논문 2.3절) |
| **Memory Manipulation** | 메모리 안의 패치를 삭제, 복제, 이동하는 편집 |
| **Monitor** | LiveWorld에서 시야 밖 한 장소를 지켜보며 개체를 진화시키는 고정 가상 에이전트 |
| **MosaicMem** | Hybrid Spatial Memory for Controllable Video World Models(arXiv 2603.17117) |
| **Object permanence(대상 영속성)** | 보이지 않아도 대상이 계속 존재한다는 이해 |
| **Optics-based retrieval** | 광학 공식(투영/렌더)으로 메모리를 읽는 방식 |
| **Out-of-sight dynamics** | 시야 밖에서도 세계가 시간만큼 변하는 현상(LiveWorld) |
| **Patch(패치)** | 이미지(latent)를 나눈 작은 조각. MosaicMem의 메모리 단위 |
| **Point cloud(점 구름)** | 3D 점들의 집합 |
| **Posed frame** | 카메라 포즈가 붙은 프레임 |
| **PRoPE** | Projective Positional Encoding. 상대 카메라 투영 변환을 attention에 넣는 RoPE |
| **Projection / Pi** | 3D 점을 이미지 평면으로 투영하고 z로 나누는 연산 |
| **RAG** | 외부 문서를 검색해 문맥에 붙이는 생성 방식 |
| **Retrieval(검색)** | 저장된 기억에서 필요한 것을 꺼내는 일 |
| **Revisit(재방문)** | 이전에 본 장소를 다시 보는 상황 |
| **RoPE** | 질의와 키를 위치에 따라 회전해 상대 위치를 반영하는 위치 인코딩 |
| **RotErr / TransErr** | 카메라 회전 오차(도) / 이동 오차 |
| **Semantic memory(의미 기억)** | 사실과 지식의 기억 |
| **SLAM** | 카메라 궤적과 3D 지도를 동시에 추정하는 기술 |
| **Surfel** | 작은 표면 조각. VMem이 과거 뷰를 색인하는 단위 |
| **Temporal Unfold** | 한 latent 토큰의 4프레임 카메라를 모두 유지하는 PRoPE 확장 |
| **TSDF** | 부호 있는 거리를 가중 평균해 저장하는 복셀 표현(VWM) |
| **VAE (3D VAE)** | 영상을 latent로 압축/복원(시간 4배, 공간 s배) |
| **Voxel(복셀)** | 3D 격자의 한 칸 |
| **Warp(워핑)** | 시점에 맞게 좌표/특징을 변형 |
| **WarpLatent / WarpRoPE** | 소스 latent 값 / RoPE 위치 좌표를 목표 뷰에 맞춰 변환 |
| **Working memory(작업 기억)** | 지금 쓰는 정보를 잠깐 두는 작은 기억. 세계 모델의 최근 컨텍스트 프레임 |
| **World state** | 세계의 현재 상태를 담은 표현. 메모리가 저장하는 것 |

## 더 읽을 거리

이 장에서 **실제로 읽은** 논문과 자료다(읽은 범위를 함께 적는다).

**주제 논문**
- Wei Yu et al., *MosaicMem: Hybrid Spatial Memory for Controllable Video World Models*, arXiv 2603.17117 (2026). **전문 읽음.**
- Ruilong Li et al., *Cameras as Relative Positional Encoding* (PRoPE), arXiv 2507.10496, NeurIPS 2025. 방법과 실험 일부(식 정의, 표 1-3, ablation) 읽음.

**명시적 메모리 계열**
- Xuanchi Ren et al., *GEN3C*, arXiv 2503.03751, CVPR 2025. 초록, 개요, 방법 개요 읽음.
- Chenjie Cao et al., *Uni3C*, arXiv 2504.14899. 초록만.
- Wanquan Feng et al., *I2VControl-Camera*, arXiv 2411.06525, ICLR 2025. 초록만.
- Runjia Li et al., *VMem*, arXiv 2506.18903, ICCV 2025. 초록, 방법 개요 읽음.
- Tong Wu et al., *Video World Models with Long-term Spatial Memory* (VWM), arXiv 2506.05284. 초록, 그림 2, 공간 메모리 절 읽음.
- Weijie Wang et al., *Latent Spatial Memory for Video World Models* (LSM-World), arXiv 2606.09828. 서론, 방법(3-4절 일부) 읽음.
- Zicheng Duan et al., *LiveWorld*, arXiv 2603.07145. 서론, 방법(3절) 읽음, 실험은 읽지 않음.

**암묵적 메모리 계열**
- Jiwen Yu et al., *Context as Memory*, arXiv 2506.03141, SIGGRAPH Asia 2025. 방법, 실험 읽음.
- Zeqi Xiao et al., *WorldMem*, arXiv 2504.12369, NeurIPS 2025. 초록, 방법 개요, 알고리즘 1 읽음.
- Yuta Oshima et al., *WorldPack*, arXiv 2512.02473. 초록, 서론 일부, 알고리즘 읽음.
- Wenqiang Sun et al., *WorldPlay*, arXiv 2512.14614. 초록, 서론, 방법 개요 읽음.
- World Labs, *RTFM: A Real-Time Frame Model* (블로그, 논문 아님). 소개 글만.

**이웃 개념(초록 수준, 일반 지식으로 사용)**
- Patrick Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, arXiv 2005.11401.
- Charles Packer et al., *MemGPT: Towards LLMs as Operating Systems*, arXiv 2310.08560.
- Ali Behrouz et al., *Titans: Learning to Memorize at Test Time*, arXiv 2501.00663.

**슬라이드에 이름만 있고 읽지 못한 것**: Mirage(정체 미확인), Cosmos 3(제품 소개 그림), Stable Virtual Camera(SEVA, 초록만), Mem0와 A-MEM(슬라이드에 없음, 읽지 않음).
