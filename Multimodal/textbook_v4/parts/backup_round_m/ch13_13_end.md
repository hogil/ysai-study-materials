## 시험·퀴즈 관련 강의 언급

> 이 절은 새 CLOVA 전사(`week14_lecture_transcript.md`, 51분 9초, 수업 시작부터 종료 인사까지)를 기준으로 하고, 이전 Whisper v2 전사(`week14_lecture_transcript_v2.md`, 49분 20초)에서 같은 자리의 문장을 함께 적는다. 두 전사는 모두 기계가 받아 적은 것이라 깨진 단어가 있고, 시각도 서로 다르다(같은 문장이 Whisper에서 1분 30초에서 2분쯤 앞선다). 아래 해석은 필자가 읽은 것이다. **시험이나 퀴즈의 범위, 날짜, 형식, 과제에 대해 교수가 분명하게 말한 대목은 두 전사 어디에도 없다.** 이 장의 `시험 대비 총정리`는 필자가 만든 공부 안내이며 교수가 공지한 범위가 아니다.

시험, 퀴즈, 기말, 중간, 범위, 출제, 과제, 공지, 다음 주 같은 말을 두 전사에서 모두 찾아본 결과는 다음과 같다. (강의, 기계 전사)

| 시각 (CLOVA / Whisper v2) | 전사의 표현 (짧은 인용) | 해석과 한계 |
|---|---|---|
| 22:11 / 20:42 | "컴프레스트 패치 토큰 ... 토큰 머징 이런 거 보셔도 재밌을 것 같아요. 저희 수업에서는 많이 언급 안 하고 넘어가겠습니다." | 수업에서 깊이 다루지 않는 주제라는 표시다. 시험 언급은 아니다. |
| 33:18 / 31:16 | "너무 테크니컬 디테일들이긴 한데 그냥 알아두시면 좋을 것 같습니다" | 워핑 좌표 변환 식을 "알아 두면 좋은 정도"로 소개했다. 중요도 표시는 약하다. |
| 33:53-34:12 / 31:57 | "너무 복잡해서 건너뛰겠다 ... 하고 싶긴 한데 복잡해, 하지만 한번 들어보시고요" | PRoPE 식 설명을 건너뛰겠다고 하다가 곧 풀어 주었다. 범위 발언이 아니다. |
| 38:06 / 36:09 | "이 정도의 TMI" | PRoPE의 블록 구조를 말로만 짚은 부분에 붙인 말. |
| 40:35 / 38:49 | "이거 메모 아니고 이게 고민거리라는 것 정도만 기억해 주시고 ... 궁금하신 분들 같이 찾아보시기 바랍니다" | 한 토큰에 카메라가 4개 들어가는 문제의 **존재만** 기억하라는 말. "이거 메모 아니고"는 CLOVA에만 있고 뜻이 불분명하다(외우지 않아도 된다는 뜻으로 읽히나 단정하지 않는다). |
| 42:13 / 40:41 | "엄청 기억하시라고 하는 건 아니고 ... '이런 거 안 맞는데 어떻게 하지' 정도의 의문을 가질 수 있으면 충분히 좋은 정도" | 방법 설명 중간의 복잡한 부분을 **세부까지 외우라는 것은 아니라**는 취지. 범위 발언은 아니다. |
| 44:32 / 42:37 | 아래에 따로 읽는다. | 전사 전체에서 "기말고사"라는 단어가 나오는 유일한 곳. |
| 45:27 / 43:59 | "Temporal Unfold는 제가 수업에서 다루지 않았어요. 이런 거일 수도 있다 같은 얘기를 논문에서 찾아보시면 조금 재미있을 수도 있습니다." | 수업에서 다루지 않았다는 말이다. 시험 범위를 가르는 말은 아니다(이 항목은 7절과 8절 강의 메모 참조). |
| 49:35 / 46:43 | "앞으로는 이렇게 명시적인 것도 잘 쓰면 좋고 암묵적인 것도 잘 쓰는 게 계속 중요합니다" | 강의의 **시사점**이다. 시험 언급은 아니나 요약 문제의 핵심 메시지로 쓸 만하다. |
| 50:05-50:54 / 48:34 | "질문이 있으실까요?" ... 수강생 질문에 대한 답(카메라 파라미터에 관한 것으로 보임) ... "질문 없으시면 이렇게 마치겠습니다." | 질의응답과 종료 인사다. 퀴즈, 과제, 다음 주 일정 공지는 없다. |

**44:32 문장을 앞뒤와 함께 읽기.** 이 문장이 어떤 흐름에서 나왔는지 보자. CLOVA에서 교수는 표의 지표를 읽는 중이다. PSNR을 "높을수록 원본을 최대한 잘 반영했다는 뜻"이라 설명하고, "그다음 거는 낮을수록 원본을 잘 반영했다는 뜻인데 이 [에피스트] 정도는 제가 설명하지 않겠습니다. (44:32) 짧은 시간에 한 번쯤 이게 뭔가 정도는 알아보시면 좋습니다. 기말고사 보는 게 좋다는 건 아니고 여러분들 다른 상식상 좋습니다. 그리고 다이나믹 물체들을 얼마나 잘 만드냐에도 특히 익스플리시트 계열보다 잘 압니다."라고 이어진다. Whisper v2는 같은 자리를 "FPS 정도는 잘 설명하지는 않겠지만, 짜투리 시간에 한 번쯤, 이게 뭔가요? 기말고사 보니 좋다는 건 아니고, 여러분들 다른 상식상. 그리고 다이나믹을 최대로 얼마나 잘 만드냐에 대해서 특히,"로 옮겼다. 두 전사는 구조가 같다. 앞 문장의 "에피스트"와 "FPS"는 같은 지표 이름을 잘못 알아들은 것으로 보인다. 슬라이드 표의 순서와 방향("낮을수록 좋다", PSNR 바로 다음 열)을 보면 LPIPS일 가능성이 높다(추정).

가장 그럴듯한 뜻은 이렇다. "이 지표(LPIPS)의 뜻은 수업에서 설명하지 않겠다. 짬이 날 때 한 번쯤 무엇인지 알아보면 좋다. **기말고사를 보려고(대비로) 알아 두라는 말은 아니고**, 일반 상식으로 알아 두면 좋다." "아니고"라는 부정이 기말고사에 붙어 있으므로, 교수가 이 지표를 기말고사 대비 항목으로 말한 것은 아닌 쪽에 가깝다. 다만 이 말이 "시험에 낸다는 건 아니고"인지 "시험 대비 목적은 아니고"인지는 전사만으로 가를 수 없다. 어느 쪽으로 읽어도 **시험 범위를 선언하는 문장은 아니다.** 이 장은 이 문장을 시험 범위의 근거로 쓰지 않았다. 이전 판의 "출제 여부를 확정할 수 없다"는 결론도 그대로다(새 전사로 앞뒤 문장이 선명해졌을 뿐이다).

**정리.** 두 전사에서 **퀴즈 일정, 시험 범위, 출제 형식, 과제를 분명하게 말한 대목은 없다.** 강의는 50:54 "질문 없으시면 이렇게 마치겠습니다"로 끝나며 "다음 주에 뵙겠습니다" 같은 인사도 전사에 없다. 이 강의가 14주 수업의 마지막 강의이므로, 이후 일정은 공식 공지로 확인해야 한다. 이 장에는 "시험에 나온다"고 못 박는 표현이 없다. `시험 대비 총정리`는 필자의 추정에 따른 공부 안내일 뿐이다. 교수가 "세부는 외우지 않아도 되고 문제의식 정도면 충분하다"고 말한 부분(위 표의 40:35, 42:13)은 세부 암기보다 **개념의 흐름**을 이해하는 데 쓰자.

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
| `dX^λ/d λ = u_θ(X^λ, λ | I, L, C, M)` | flow matching(식 1) | 노이즈에서 영상으로 가는 속도장, **M = 공간 메모리**가 조건 |
| `(u', v') = Π(K_j T_j T_i^-1 K_i^-1 (u, v, D))` | 워핑 좌표(식 2) | 소스 뷰의 (u, v, D)를 목표 뷰 (u', v')로: 소스 카메라 -> 세계 -> 목표 카메라 -> 이미지 평면 |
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

> **이것은 필자(교재 저자)가 슬라이드 내용과 일반적인 중요도를 보고 만든 공부 안내이며, 교수가 공지한 시험 범위가 아니다.** 시험 형식과 범위는 공식 공지를 따르자. 위 `시험·퀴즈 관련 강의 언급` 절에서 보듯 녹취에는 범위를 분명하게 말한 대목이 없다.

> 이 절의 소제목은 이렇게 나뉜다. `한 쪽 요약`, `꼭 구분할 것`, `예상 질문과 모범 답안`, `직접 풀어 보기`는 이번에 추가한 블록이다. `A`-`D`는 체크리스트, `E`는 예상 문제 유형(요지), `F`는 자주 하는 실수(자주 틀리는 포인트)다. 교수가 이 강의에서 실제로 한 말은 위의 `시험·퀴즈 관련 강의 언급`에 있다(세부는 외우라는 것이 아니라 문제의식이면 충분하다는 취지이고, 시험 범위 발언은 없다). 이 절의 문항은 모두 **필자 예상**으로 읽는다.

### 한 쪽 요약

**왜 메모리인가(1절, p2-p6).** 월드 모델은 현실의 3D 공간, 시간 변화, 소리, 행동을 흉내 내는 생성 모델이고, 두 요건은 **현실 물리**와 **메모리**다. 메모리 문제는 "**Out-of-Sight is not Out-of-Mind**", 곧 눈에서 사라져도 기억에서 사라지면 안 된다는 말로 줄여 부른다. 카메라가 돌아와도 같은 대상과 같은 레이아웃이 나와야 한다는 뜻이다. 그렇다고 과거 프레임을 문맥 창에 전부 넣을 수는 없다. 토큰이 늘면 attention 쌍 수가 토큰 수의 제곱(n^2)으로 늘고 KV 메모리도 선형으로 커지기 때문이다. 그래서 **고르기(검색), 압축, 문맥 밖 구조화 저장** 중 하나가 필요하다. 모든 메모리는 **저장 단위, 쓰기, 읽기, 갱신, 잊기**의 다섯 질문으로 비교하며, 잊기는 거의 풀리지 않은 문제다(9.2절).

| | 명시적(Explicit, p9-p12) | 암묵적(Implicit, p13-p14) | MosaicMem(hybrid, p15-p31) |
|---|---|---|---|
| 저장 | 2D를 외부 3D 기하 캐시(점, 복셀, 3D 가우시안)로 lift | 포즈가 붙은 프레임(posed frame)을 모델 latent에 | 3D 위치를 가진 **latent 패치** |
| 읽기 | 광학 투영/렌더, ControlNet 또는 latent concat | attention(고려하는 geometry는 FOV overlap 정도) | 보이는 패치 선택 + Warp -> self-attention |
| 강점 | 기하 일관성 강제, 3D 추정기로 grounding | Flexibility(동적, 외형 변화, 비강체), 미분 가능 | 두 장점, 편집 가능, 패치별 독립 갱신 |
| 약점 | 정적 장면 위주, 움직이는 물체의 캐시 갱신 어려움 | 부정확한 egomotion, revisit drift, redundancy로 느림 | 점보다 저장 효율이 낮음, 큰 회전에서 PRoPE 필요 |

**MosaicMem의 구성(5-7절).** 세 부분으로 나눠 기억하자. Representation은 explicit처럼 한다. 패치를 off-the-shelf 3D 추정기의 깊이로 3D lift하고, 전역 재구성이 아니라 패치마다 독립된 위치를 쓰므로 오차 누적을 피한다. Conditioning과 Retrieval은 implicit처럼 한다. 검색된 패치를 flatten해 노이즈 latent와 함께 DiT에 문맥으로 넣으며 새 모듈은 없다. 읽기는 self-attention, 텍스트는 cross-attention, 카메라는 PRoPE가 맡는다. **식 (2)**: `(u', v') = Π(K_j T_j T_i^-1 K_i^-1 (u, v, D))`는 소스 카메라 -> 세계 -> 목표 카메라 -> 이미지 평면 순서로 읽는다. **WarpLatent**는 latent 값을 목표 뷰 격자에 맞춰 다시 만들고(카메라 정확도에 유리), **WarpRoPE**는 값은 두고 RoPE 위치만 바꾸며(화질과 dynamic에 유리), 둘을 혼합해 학습하는 것이 최고다. **PRoPE**는 상대 카메라 포즈를 attention에 넣는 기존 기법(NeurIPS 2025)이다. 식은 `Attn = D (.) Attn(D^T Q, D^-1 K, D^-1 V)`이고, D는 블록 대각(위 d/2는 카메라 투영 4 x 4 블록, 아래 d/2는 2D RoPE)이며 학습되지 않는다. **Temporal Unfold**는 3D VAE가 시간을 4배 압축하는 탓에 한 토큰에 포즈 4개가 대응하는 문제를 푼다. 선택지는 "대표 하나 선택 / 평균 / **전부 유지**"이고 마지막을 택한다.

**숫자(8절, 표 1은 낮을수록 좋음: RotErr, TransErr, FID, FVD, LPIPS).** MosaicMem(full)은 RotErr 0.51, TransErr 0.06, FID 65.67, FVD 232.95, SSIM 0.75, PSNR 23.57, LPIPS 0.11, Dynamic 2.58이다. 명시적 베이스라인은 RotErr 1.42-1.61, 암묵적(WorldMem, Context-as-Memory)은 5.87과 4.65다. 설정은 이렇다. 청크 80프레임, 2분 항법, 50 스텝, 기반 모델 Wan 2.2 5B, 250k 스텝, 8 x H100이다. Mosaic Forcing은 16 FPS(640 x 360)로 돈다. 표의 비교는 기반 모델과 데이터가 다르고 일부 지표를 저자가 직접 제안했으므로, 완전히 공정하다고 가정하지 않는다.

### 꼭 구분할 것

**(1) 카메라와 정렬에 관한 네 장치** (→ 6절, 7절, 8절, 슬라이드 p21-p25, p29-p30)

| | ControlMLP | PRoPE | WarpLatent | WarpRoPE |
|---|---|---|---|---|
| 바꾸는 것 | 카메라 특징을 MLP로 더함 | attention 점수에 **상대 카메라 변환**(D)을 넣음 | 소스 **latent 값**을 목표 뷰 격자에 맞춰 다시 만듦(쌍선형) | 값은 두고 **RoPE 위치 좌표**를 재투영 좌표로 바꿈(소수 부분 보존) |
| 푸는 문제 | 단순 카메라 조건 | 카메라 제어(큰 움직임, 성긴 메모리) | 메모리 정렬 | 메모리 정렬 |
| 표 1 증거 | ControlMLP alone RotErr 6.51, PSNR 13.55 | PRoPE alone 4.91, 14.32 | PRoPE + Warped Latent: RotErr 0.66(카메라 좋음), PSNR 21.49, Dynamic 1.98 | PRoPE + Warped RoPE: FID 71.89, PSNR 22.80, Dynamic 2.24(화질과 dynamic 좋음) |
| 성격 | - | - | explicit 성격 | implicit 성격 |

주의: ControlMLP < PRoPE < MosaicMem w/o PRoPE(RotErr 0.79, PSNR 22.33) < full(0.51, 23.57)이므로 **가장 큰 기여는 메모리 정렬**이고 PRoPE는 어려운 큰 회전에서 필수다(p29). PRoPE와 WarpRoPE는 서로 다른 문제를 푼다(PRoPE = 카메라 제어, WarpRoPE = 패치 위치 정렬).

**(2) 한 토큰에 카메라가 4개일 때의 세 선택지** (→ 7절, 슬라이드 p26)

| | 대표 하나 선택 | 4개 평균 | 4개 모두 유지(Temporal Unfold, MosaicMem) |
|---|---|---|---|
| 방법 | 첫/중간/마지막 프레임 중 하나의 포즈 | 4개 포즈의 평균 | 토큰 특징 차원을 k = 0..3으로 나눠 포즈 `P_{l,k}`를 각각 적용 |
| 잃는 것 | 나머지 3개의 정보 | 정보가 뭉개짐 | 거의 없음(프레임 단위 카메라 정보 보존) |
| 뿌리 | 3D VAE의 시간 4배 압축(한 토큰 = 프레임 4개) | 같음 | 같음 |

슬라이드 p27은 "카메라가 더 좋은 것이 Temporal Unfold의 영향?"이라고 **물음표**로 적었으므로 인과로 단정하지 않는다.

**(3) 무엇으로 과거를 고르는가(retrieval)** (→ 4절, 6절, 9.4절)

| 방법 | 고르는 기준 | 읽는 방식 | 대가 |
|---|---|---|---|
| 명시적(GEN3C 등) | 목표 카메라로 3D를 투영/렌더 | 렌더 결과를 조건으로 | 정적 가정, 오차 누적 |
| Context-as-Memory | **FOV 겹침** + 인접 중복 제거(연속 프레임 중 한 장) | 프레임 축으로 이어 붙여 attention | 카메라가 XY 평면 이동, z축 회전인 단순 데이터 전제, 문맥 크기 20 절충 |
| WorldMem | 겹침 점수 - 시간 차 벌점 = 신뢰도 `a = o * w_o - d * w_t` | memory attention | 가중치 값은 이 장에서 확인 불가 |
| MosaicMem | **3D 위치**로 후보 선별, 세부 선택은 self-attention | 패치를 토큰으로 이어 붙임 | 3D 추정기 의존 |
| RAG(이웃 개념) | **의미** 임베딩 유사도 | 문서를 문맥에 | 장소의 모습이 아니라 지식 검색 |

"retrieval이 attention"이라는 말은 검색 규칙이 없다는 뜻이 아니다. 후보는 규칙(FOV, 3D 위치)으로 줄이고 그 안에서 attention이 가중한다.

### A. 정의 체크리스트 (한 줄로 말할 수 있어야 한다)

- [ ] 월드 모델 두 요건: **현실 물리**, **메모리**. "Out-of-sight is not out-of-mind"의 뜻.
- [ ] **Explicit memory**: input image나 생성 비디오를 모델 밖의 external 3D geometric cache로 lift한다. 저장 단위는 point/voxel/3D Gaussian splat(3D primitive)이고, retrieval은 optics-based(투영/렌더링)이며, 생성기에는 ControlNet 또는 latent concatenation style로 주입한다.
- [ ] **Implicit memory**: world state를 model의 latent representation에 저장하고, posed frame을 feed-back하며, attention으로 retrieval한다(retrieval과 conditioning 모두 attention이고, 고려하는 geometry는 FOV overlap 정도).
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

### 예상 질문과 모범 답안

(필자 예상. 위 E의 문제 유형을 구체적인 문항과 완전한 답으로 풀어 쓴 것이다.)

**Q1. (정의, 이유) "Out-of-Sight is not Out-of-Mind"의 뜻과, 과거를 문맥 창에 전부 넣지 않는 이유를 쓰라. (필자 예상)**
시야 밖으로 나간 대상도 카메라가 돌아오면 같은 모습으로 다시 나타나야 한다는 뜻이다(대상 영속성, 시점 일관성). 과거 프레임을 전부 문맥에 넣으면 attention 쌍 수가 토큰 수의 제곱으로 늘어 계산이 폭증하고 저장할 K, V 메모리도 선형으로 커져 GPU 한계에 닿는다. 그래서 필요한 것만 고르거나(검색), 압축하거나, 문맥 밖에 구조화해 저장해야 한다. (→ 1절 p4-p5, 기초 2)

**Q2. (비교) 명시적 메모리와 암묵적 메모리를 정의하고 장단점을 쓰라. 왜 서로 거울상인가? (필자 예상)**
명시적은 입력 이미지나 생성 비디오를 외부 3D 기하 캐시(점, 복셀, 3D 가우시안)로 lift하고 광학 투영/렌더로 읽으며 ControlNet 또는 latent concat으로 주입한다. 장점은 기하 일관성을 직접 강제하고 3D 추정기로 grounding해 학습 데이터 편향을 줄이는 것, 단점은 정적 장면 위주이고 움직이는 물체의 캐시 갱신이 어려운 것이다. 암묵적은 world state를 모델 latent에 저장하고 posed frame을 되먹임하며 attention으로 읽는다. 장점은 Flexibility(동적, 외형 변화, 비강체)와 미분 가능성, 단점은 정확한 포즈를 줘도 부정확한 egomotion과 revisit drift, redundancy로 느린 것이다. 구조를 믿을수록 기하는 정확하나 경직되고 믿지 않을수록 유연하나 부정확하므로 장단점이 거울상이다. (→ 3절, 4절, 슬라이드 p9-p10, p13-p14)

**Q3. (비교) MosaicMem이 explicit과 implicit에서 각각 무엇을 가져왔는지 representation, conditioning, retrieval로 나누어 쓰라. (필자 예상)**
Representation은 explicit식이다. off-the-shelf 3D 추정기로 깊이와 카메라를 구해 **패치**를 3D로 올리며 패치는 latent patch다. 전역 재구성이 아니라 패치별 독립 위치라 오차 누적을 피한다. Conditioning은 implicit식으로, 검색된 패치를 flatten해 노이즈 latent와 함께 DiT에 문맥으로 이어 붙이고 새 모듈은 없다. Retrieval도 implicit식으로 self-attention이 하되 후보는 3D 위치로 먼저 선별한다. 이렇게 필요한 패치만 쓰므로 토큰을 아끼고 편집도 가능하나, 저장 효율은 점보다 낮다. (→ 5절, 슬라이드 p15-p16)

**Q4. (계산, 추적) f = 100, 주점 (0, 0), 소스 카메라가 세계 원점이고 픽셀 (40, 20)에 깊이 D = 2인 점이 있다. 카메라가 오른쪽으로 0.5 이동하면 새 픽셀은? D = 4이면? 무엇을 뜻하는가? (필자 예상)**
식 (2)를 오른쪽부터 읽는다. D = 2: 역투영 X = (40/100 x 2, 20/100 x 2, 2) = (0.8, 0.4, 2), 목표 카메라 좌표 (0.3, 0.4, 2), 투영 (100 x 0.3 / 2, 100 x 0.4 / 2) = (15, 20)이다. D = 4: X = (1.6, 0.8, 4) -> (1.1, 0.8, 4) -> (27.5, 20)이다. 가까운 점은 25픽셀, 먼 점은 12.5픽셀 움직였으며 이것이 시차(parallax)다. 그래서 패치마다 깊이를 아는 것이 중요하다. (→ 기초 6, 6절, 슬라이드 p22)

**Q5. (이유) attention이 retrieval이 되는 이유를 숫자 예로 설명하라. 검색 규칙이 전혀 없다는 뜻인가? (필자 예상)**
질의와 메모리 패치 키의 점곱(점수)이 2.0, 0.5, -1.0이면 softmax 가중치는 e^2.0 = 7.389, e^0.5 = 1.649, e^-1.0 = 0.368(합 9.406)로 (0.786, 0.175, 0.039)다. 출력은 세 패치의 V를 이 가중치로 섞은 것이므로 패치 1이 거의 전부를 정한다. 따로 "꺼낼 것"을 고르지 않아도 점수가 높은 것의 영향이 크게 나온다. 하지만 규칙이 없는 것은 아니다. MosaicMem은 3D 위치로 후보를 먼저 줄이고 Context-as-Memory와 WorldMem은 FOV 겹침으로 줄인 뒤 attention이 그 안에서 읽는다. (→ 6절, 슬라이드 p23)

**Q6. (표 해석) 표 1에서 PRoPE + Warped Latent와 PRoPE + Warped RoPE의 차이를 해석하라. (필자 예상)**
Warped Latent 쪽은 RotErr 0.66, TransErr 0.08로 카메라 정확도가 좋고(explicit 성격), Warped RoPE 쪽은 FID 71.89, PSNR 22.80, Dynamic 2.24로 화질과 dynamic이 좋다(implicit 성격). 반대 방향의 강점이므로 둘을 혼합해 학습한 full이 RotErr 0.51, FID 65.67, PSNR 23.57, Dynamic 2.58로 최고다. 표 1은 RotErr, TransErr, FID, FVD, LPIPS가 낮을수록, SSIM, PSNR, Dynamic이 높을수록 좋다. (→ 8절, 슬라이드 p30)

**Q7. (이유) PRoPE가 왜 필요하고, Temporal Unfold는 어떤 문제를 푸는가? (필자 예상)**
WarpRoPE와 WarpLatent는 간접적인 카메라 단서만 주므로 큰 움직임과 성긴 메모리에서는 직접적인 camera conditioning이 필요하다. PRoPE는 상대 카메라 포즈를 attention에 넣는 RoPE로, Q, K, V를 토큰별 행렬 D로 변환한 뒤 attention하고 D로 되돌리면 점곱에 `D_t1 D_t2^-1`(상대 변환)만 남는다. 그런데 3D VAE가 시간을 4배 압축해 한 토큰이 프레임 4개를 대표하고 프레임마다 카메라가 다르다. PRoPE는 토큰당 포즈 하나를 원하므로 대표 선택이나 평균 대신 4개를 모두 유지하는 Temporal Unfold를 쓴다. (→ 7절, 슬라이드 p24-p26)

**Q8. (구별) PRoPE와 WarpRoPE는 같은 것인가? PRoPE는 MosaicMem이 만들었는가? (필자 예상)**
아니다. WarpRoPE는 메모리 패치의 위치 좌표를 3D 재투영으로 바꾸는 것(메모리 정렬)이고, PRoPE는 attention 점수에 카메라의 상대 변환을 넣는 것(카메라 제어)이라 서로 다른 문제를 푼다. PRoPE는 NeurIPS 2025의 기존 기법(Cameras as Relative Positional Encoding)으로 MosaicMem은 이를 비디오 DiT의 카메라 조건 인터페이스로 채택하고 Temporal Unfold를 더했다. D는 학습되지 않으며 학습되는 것은 DiT 가중치다. (→ 7절 자주 헷갈리는 점)

**Q9. (이웃 개념) RAG와 세계 모델 메모리, 그리고 KV 캐시는 어떻게 다른가? (필자 예상)**
RAG는 문서의 의미 임베딩 유사도로 지식을 고른다. 세계 모델 메모리는 카메라 시야 겹침이나 3D 투영 같은 기하로 같은 장소를 찍은 기억을 고르며, 사실이 아니라 장소의 모습을 저장한다. KV 캐시는 같은 토큰열의 중간 계산(K, V)을 재활용하는 것이고, 암묵적 메모리는 포즈가 붙은 과거 프레임을 어떤 규칙으로 고를지까지 포함한다. 교수는 둘을 "약간 비슷한 계열이고 아주 똑같지는 않다"고 했다. (→ 9.4절, 기초 3, 기초 다지기 스스로 점검 2, 5)

**Q10. (한계) 이 장의 방법들과 표 1 비교의 한계를 쓰라. (필자 예상)**
메모리의 다섯 질문 중 잊기는 거의 미해결이다(LiveWorld의 monitor 수 제한 정도가 명시적인 잊기). MosaicMem은 점보다 저장 효율이 낮고 3D 추정기(논문은 카메라 정확도 향상에 DA V3의 기여도 있다고 적음)에 의존하며 큰 회전에서 메모리가 부족하면 카메라 신호가 약해 PRoPE가 필요하다. 표 1은 기반 모델과 데이터가 다르고 일부 지표가 저자 제안이므로 모든 비교가 공정하다고 가정하면 안 된다. Consistency Score도 저자 정의다. (→ 8절, 9.6절, 슬라이드 p27-p31)

### 직접 풀어 보기

**연습 1. 시차 변형 (→ 기초 6, 6절).** 본문과 같은 설정(f = 100, 주점 (0, 0), 소스 카메라 = 원점, 픽셀 (40, 20), 카메라가 오른쪽으로 0.5 이동)에서 깊이 D = 5와 D = 10인 점의 새 픽셀을 구하고, 이동량이 깊이와 어떤 관계인지 쓰라.
**풀이.** D = 5: X = (2.0, 1.0, 5) -> (1.5, 1.0, 5) -> (100 x 1.5 / 5, 100 x 1.0 / 5) = (30, 20)이라 40에서 30으로 **10픽셀** 움직인다. D = 10: X = (4.0, 2.0, 10) -> (3.5, 2.0, 10) -> (35, 20)이라 **5픽셀**이다. 본문의 이동량 식 f x 0.5 / D = 50 / D와 같다(D = 2는 25, D = 4는 12.5, D = 5는 10, D = 10은 5). 이동량은 깊이에 반비례한다. (일)

**연습 2. 두 워핑으로 한 행 만들기 (→ 6절).** 본문의 토이 격자에서 둘째 줄의 소스 값이 (30, 40)(위치 (0, 1), (1, 1))이고 목표 뷰에서 모든 패치가 오른쪽으로 0.4칸 이동한다. WarpLatent로 목표 칸 (0, 1), (1, 1), (2, 1)의 값을 구하고 WarpRoPE는 무엇을 바꾸는지 쓰라.
**풀이.** 목표 칸 (1, 1)은 소스 좌표 1 - 0.4 = 0.6에 해당하므로 0.4 x 30 + 0.6 x 40 = 12 + 24 = **36**이다(첫 줄의 0.4 x 10 + 0.6 x 20 = 16과 같은 방식). 칸 (2, 1)은 소스 좌표 1.6으로 오른쪽 끝을 넘어 가장자리 값을 복제한 **40**이고, 칸 (0, 1)은 소스 좌표 -0.4로 범위 밖이라 **값 없음**이다. WarpRoPE는 값 (30, 40)을 그대로 두고 위치 좌표만 (0.4, 1), (1.4, 1)로 바꿔 attention의 RoPE에 넣는다. 값이 섞여 흐려질 수 있는 쪽은 WarpLatent다. (일)

**연습 3. 검색 신뢰도의 가중치 민감도 (→ 4절 WorldMem 토이).** 본문의 토이는 `a = o * w_o - d * w_t`에서 w_o = 1, w_t = 0.01이고 메모리 단위 m1-m4의 겹침 o와 시간 차 d는 (0.8, 5), (0.5, 40), (0.3, 8), (0.85, 90)이다(값은 필자의 토이이고 논문의 가중치는 확인 불가). w_t를 0.001로 줄이면 순위가 어떻게 바뀌는가?
**풀이.** w_t = 0.01이면 본문대로 0.75, 0.10, 0.22, -0.05라서 m1 > m3 > m2 > m4다. w_t = 0.001이면 m1 = 0.8 - 0.005 = 0.795, m2 = 0.5 - 0.04 = 0.46, m3 = 0.3 - 0.008 = 0.292, m4 = 0.85 - 0.09 = 0.76으로 m1 > m4 > m2 > m3이다. 겹침이 가장 큰 m4가 시간 차 벌점이 줄어 2위로 올라온다. 벌점의 가중치가 "오래된 기억을 얼마나 믿을 것인가"를 정한다는 뜻이다. (일: 가상 값)

**연습 4. 그림 읽기: Context-as-Memory의 모델 구조 (→ 4절, 슬라이드 p13).** 아래 그림은 4절의 `13_p13_img_1`과 같은 논문 그림(Fig. 2)을 PDF에서 더 큰 해상도로 다시 잘라 낸 것이다.

![Context-as-Memory 논문 Fig. 2 (Model Architecture): 왼쪽 History Context(노랑), 오른쪽 Current Output(분홍), 가운데 Patchify와 Basic Transformer Block x N, 양옆 Cam. Enc.](figures/13_paper_cam_fig2.png)

**그림 읽기.** 데이터는 아래에서 위로 흐른다. 맨 아래 왼쪽 노랑 영역(History Context)에는 Context Camera(작은 타원 4개)와 Context Frame(큰 타원 4개), 오른쪽 분홍 영역(Current Output)에는 Predicted Frame(큰 타원 4개)과 Predicted Camera(작은 타원 4개)가 있고 범례가 네 가지 타원의 이름을 알려 준다. 가운데 `Patchify`는 문맥 프레임과 예측 프레임을 **한 줄로 이어서** 패치 토큰으로 만든다. 양옆의 `Cam. Enc.`는 카메라를 특징으로 바꿔 화살표로 `3D-Attention`에 넣는다. `Basic Transformer Block x N`은 아래부터 `2D-Attention`, `3D-Attention`, `Cross-Attention`, `FFN`이 한 블록이고 N번 쌓인다. 맨 위 `Unpatchify`가 패치를 프레임으로 되돌려 위쪽 노랑 4개와 분홍 4개가 나온다. 아래 캡션은 "문맥과 예측 프레임을 프레임 차원을 따라 이어 붙이는 이 방식은 단순하고 효과적이며 추가 모듈이 필요 없다"는 뜻이다. 이 그림이 중요한 이유는 암묵적 메모리를 넣는 방법이 '토큰 이어 붙이기' 하나로 끝난다는 것을 보여 주기 때문이다. (출처: Context-as-Memory 논문 Fig. 2)
**질문.** (a) 이 모델에서 새로 추가된 모듈은 무엇인가? (b) 카메라 정보는 어디로 들어가는가? (c) 이어 붙인 것은 무엇과 무엇인가? **답.** (a) 캡션에 따르면 추가 모듈이 필요 없다. (b) `Cam. Enc.`를 거쳐 `3D-Attention` 쪽으로 들어간다(본문 4절: 카메라 포즈를 MLP 한 층으로 특징 차원에 맞춰 더한다). (c) 깨끗한 문맥 프레임(History Context)과 예측할(노이즈 낀) 프레임을 프레임 축으로 이어 붙인다.

## 용어집

| 용어 | 뜻 |
|---|---|
| **Ablation** | 부품을 하나씩 빼거나 바꿔 보며 각 부품이 얼마나 도움이 되는지 보는 실험 |
| **Anchor(앵커)** | 움직이지 않게 박아 둔 기준점, 곧 기하학적으로 확정된 기준점. 슬라이드: explicit anchor 덕에 카메라 제어가 좋음 |
| **Attention** | 토큰끼리 얼마나 관련 있는지 점수를 매기고, 점수가 높은 토큰의 값(V)을 더 많이 섞어 가져오는 연산. 계산량은 토큰 수의 제곱 |
| **Autoregressive Update** | 방금 만든 프레임을 메모리에 다시 써 넣어 다음 생성에 쓰는 되먹임 |
| **Back-projection(역투영)** | 픽셀 하나와 그 깊이를 알면 3D 공간의 점 위치를 되찾는 것 |
| **Bilinear grid sampling(쌍선형 샘플링)** | 칸과 칸 사이(소수 좌표)의 값이 필요할 때, 주변 네 칸을 거리에 따라 섞어 구하는 보간. WarpLatent에 쓰임 |
| **Camera conditioning** | 카메라 정보를 생성기에 알려 주는 방법 |
| **Chunk(청크)** | 한 번에 생성하는 영상 구간(MosaicMem: 80프레임) |
| **Consistency Score** | 같은 곳을 다시 봤을 때 같은 모습으로 나오는지 재는 점수. 논문이 정의한 memory retrieval 정확도(SSIM, PSNR, LPIPS, 대응 영역) |
| **Consolidation(통합)** | 기억을 장기 저장으로 굳히는 과정(사람). 일반 개념 |
| **Context window(문맥 창)** | 모델이 한 번에 볼 수 있는 입력 길이의 한계 |
| **ControlNet** | 이미 학습된 생성 모델 옆에 조건만 받는 별도 가지를 붙여, 그 조건을 모델에 넣는 방법 |
| **Depth(깊이)** | 카메라에서 점까지의 거리 |
| **DiT** | Diffusion Transformer. 토큰을 Transformer로 처리해 영상을 만드는 구조 |
| **Drift** | 재방문 때마다 작은 오차가 쌓여 점점 어긋나는 현상 |
| **Dynamic Score** | 물체가 얼마나 움직이는지 재는 값. 평균 광학 흐름 크기 |
| **Egomotion** | 1인칭 시점에서 카메라 자신의 움직임 |
| **Embedding(임베딩)** | 데이터를 숫자 벡터로 바꾼 표현 |
| **Episodic memory(일화 기억)** | 언제 어디서 일어난 구체적 사건의 기억 |
| **Explicit memory(명시적 메모리)** | 장면을 3D primitive로 모델 밖에 저장해 두고, 투영/렌더로 꺼내 쓰는 메모리 |
| **Extrinsics(외부 파라미터, T)** | 카메라의 위치와 방향 |
| **FID / FVD** | 생성물과 실제의 특징 분포가 얼마나 먼지 재는 값(이미지/영상). 낮을수록 좋음 |
| **Flatten** | 2D 격자를 한 줄 토큰열로 펴는 것 |
| **Flow matching** | 노이즈에서 데이터로 가는 속도를 모든 자리에 적어 둔 지도(속도장)를 학습하고, 그 지도를 따라 ODE로 생성하는 방법 |
| **FOV overlap** | 두 카메라의 시야(Field of View)가 겹치는 정도 |
| **Frustum** | 카메라가 보는 사각뿔 모양의 영역 |
| **Gaussian splat** | 흐릿한 3D 타원체들로 장면을 표현하는 방식 |
| **Hybrid memory** | explicit과 implicit의 장점을 섞은 메모리(MosaicMem) |
| **Implicit memory(암묵적 메모리)** | world state(세계의 현재 상태)를 모델 안 latent에 담아 두고 attention으로 꺼내 쓰는 메모리 |
| **Intrinsics(내부 파라미터, K)** | 카메라 자체의 성질(초점거리, 주점) |
| **KV cache** | 이미 계산한 키/값을 저장해 재사용하는 방식 |
| **Latent / Latent patch** | VAE로 압축된 격자 / 그 조각 |
| **LPIPS / PSNR / SSIM** | 딥러닝 특징으로 잰 지각적 거리(낮을수록 좋음) / 픽셀 오차 기반 점수 / 구조적 유사도(높을수록 좋음) |
| **Lift(들어 올리기)** | 2D 정보에 깊이를 더해 3D 공간으로 올리는 것 |
| **Memory Alignment** | 검색된 패치를 목표 뷰에 맞추는 워핑 단계(논문 2.3절) |
| **Memory Manipulation** | 메모리 안의 패치를 삭제, 복제, 이동하는 편집 |
| **Monitor** | LiveWorld에서 시야 밖의 한 장소를 계속 지켜보며 그곳의 개체가 시간에 따라 변하게 하는 고정된 가상 에이전트 |
| **MosaicMem** | Hybrid Spatial Memory for Controllable Video World Models(arXiv 2603.17117) |
| **Object permanence(대상 영속성)** | 보이지 않아도 대상이 계속 존재한다는 이해 |
| **Optics-based retrieval** | 광학 공식(투영/렌더)으로 메모리를 읽는 방식 |
| **Out-of-sight dynamics** | 시야 밖에서도 세계가 시간만큼 변하는 현상(LiveWorld) |
| **Patch(패치)** | 이미지(latent)를 나눈 작은 조각. MosaicMem의 메모리 단위 |
| **Point cloud(점 구름)** | 3D 점들의 집합 |
| **Posed frame** | 카메라 포즈가 붙은 프레임 |
| **PRoPE** | Projective Positional Encoding. 두 카메라 사이의 상대 투영 변환을 attention에 넣어 주는 RoPE |
| **Projection / Pi** | 3D 점을 이미지 평면에 찍는 연산(마지막에 z로 나눔) |
| **RAG** | 외부 문서를 검색해 문맥에 붙이는 생성 방식 |
| **Retrieval(검색)** | 저장된 기억에서 필요한 것을 꺼내는 일 |
| **Revisit(재방문)** | 이전에 본 장소를 다시 보는 상황 |
| **RoPE** | 질의(Q)와 키(K)를 위치에 따라 돌려서, 둘 사이의 상대 위치가 점수에 반영되게 하는 위치 인코딩 |
| **RotErr / TransErr** | 카메라 회전 오차(도) / 이동 오차 |
| **Semantic memory(의미 기억)** | 사실과 지식의 기억 |
| **SLAM** | 카메라 궤적과 3D 지도를 동시에 추정하는 기술 |
| **Surfel** | 작은 표면 조각. VMem이 과거 뷰를 색인하는 단위 |
| **Temporal Unfold** | 한 latent 토큰의 4프레임 카메라를 모두 유지하는 PRoPE 확장 |
| **TSDF** | 물체 표면까지의 부호 있는 거리를 복셀마다 가중 평균해 저장하는 표현(VWM) |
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

**슬라이드에 이름만 있고 읽지 못한 것**: Mirage(= Latent Spatial Memory for Video World Models, 초록으로 확인, 3절 참조), Cosmos 3(제품 소개 그림, 초록만 확인), Stable Virtual Camera(SEVA, 초록만), Mem0와 A-MEM(슬라이드에 없음, 읽지 않음).

## 부록: 읽기 안내

이 부록은 장의 맨 앞에 있던 읽기 안내(태그 설명, 슬라이드와 절의 대응, 학습 목표 등)를 내용 그대로 옮겨 모은 것이다. 본문을 읽는 데 꼭 필요하지 않으므로 필요할 때 찾아본다.

### 한 문장으로 먼저

비디오를 만들어 주는 AI(비디오 생성 모델)로 가상의 세계를 돌아다니게 하면, 모델은 **방금 본 것만 기억하고 조금 전에 지나온 곳은 잊어버린다.** 복도를 걷다가 문이 하나 있었는데, 돌아서 다시 와 보니 문이 없어져 있는 식이다. 이 장은 그 문제를 푸는 **메모리(memory)** 를 다룬다. 메모리에는 두 계통이 있다. **명시적(explicit) 메모리**는 장면을 3D 점이나 3D 조각으로 따로 저장해 두는 방식이다. **암묵적(implicit) 메모리**는 과거 프레임이나 네트워크의 중간 특징을 저장해 두고 attention으로 꺼내 쓰는 방식이다. 이 장은 두 계통을 처음부터 설명한 뒤, 둘의 장점만 섞은 논문 **MosaicMem**(Hybrid Spatial Memory for Controllable Video World Models, arXiv 2603.17117)을 블록 단위로 읽는다. 이 장은 14주 수업의 **마지막 강의**이므로, 앞선 장(09~12장)과 이어지는 개념도 함께 정리한다. (슬라이드, 논문)

### 이 장은 무엇이고 무엇이 아닌가

- 이 장은 **강의 녹취가 아니라 교재**다. 뼈대는 (a) 강의 슬라이드 31쪽 PDF(`멀티모달 12 Memory.pdf`)와 (b) 슬라이드가 인용한 논문들이다. 슬라이드 그림을 보여 준 바로 아래에서 상자, 화살표, 식, 표를 하나씩 풀어 쓴다. 녹취(기본은 CLOVA 전사, 교차 확인은 Whisper v2)는 `> 🎓 강의 메모:` 상자의 짧은 곁다리로만 쓴다.
- **중요한 범위 확인.** 이 주 슬라이드가 다루는 "메모리"는 **비디오 세계 모델(video world model)이 장면의 공간 정보를 장기간 기억하는 문제**다. 요약하면 슬라이드는 월드 모델의 두 요건(물리와 메모리) -> 명시적 대 암묵적 메모리 -> MosaicMem -> 결과 순서다. LLM 에이전트의 장기 기억(대화 요약, 벡터 DB, MemGPT, Mem0 등)이나 test-time training형 신경 메모리(Titans)는 **슬라이드에 나오지 않는다.** 그래도 마지막 강의라 시험에 연결될 수 있는 이웃 개념이다. 그래서 `기초 다지기`와 `9절`에서 **일반 지식(일)** 으로 짧게 정리했고, 원 논문을 이번에 읽지 않은 것은 읽지 않았다고 표시했다.
- 이 장은 **ML을 처음 배우는 독자**도 읽도록 썼다. 그래서 본론에 들어가기 전에 `## 기초 다지기`에서 문맥 창과 attention 비용, KV 캐시, 임베딩 검색, 비디오 모델의 latent와 DiT, 카메라 기하(내부/외부 파라미터, 깊이, 투영), 3D 표현(점 구름, 복셀, 3D 가우시안), RoPE를 작은 숫자 예와 함께 설명한다.
- 비디오 생성, VLM, VLA, RL의 자세한 내용은 앞 장에서 다뤘다. 이 장은 **장 이름으로만 연결**하고 복사하지 않는다. (09장 오디오-비디오, 10장 VLM, 11장 VLA, 12장 RL Token)
- 슬라이드에 없는 세부(식의 각 기호, 학습 설정, 정확한 수치, 실험 표)는 원 논문 *MosaicMem* (arXiv 2603.17117) 전문을 읽고 보충했고, 그 문장에는 (논문) 태그를 붙였다. 슬라이드가 이름만 언급한 논문(PRoPE, Context-as-Memory, WorldMem, GEN3C, LiveWorld, Latent Spatial Memory 등)은 해당 부분을 읽었고, 읽은 범위는 `확인 불가` 목록과 변경 기록에 적어 둔다.

### 학습 목표

이 장을 마치면 다음을 설명하고 손으로 계산할 수 있어야 한다.

1. 문맥 창, attention 비용(n^2), KV 캐시, 임베딩 검색의 뜻과, 왜 "그냥 과거를 전부 넣는" 방식이 안 되는지.
2. 사람의 기억 분류(작업 기억, 일화/의미/절차 기억)와 세계 모델 메모리의 대응.
3. **명시적 메모리**의 정의(2D -> 3D 들어 올리기(lift), 3D 캐시, 광학 기반 렌더로 읽기)와 장점 둘, 단점 하나, 대표 논문(GEN3C, Uni3C, I2VControl-camera, LiveWorld, Latent Spatial Memory).
4. **암묵적 메모리**의 정의(world state를 latent에 저장, posed frame을 feed-back, attention으로 retrieval)와 장점, 단점 둘(카메라 오차와 drift, 중복으로 인한 속도 저하), 대표 논문(Context-as-Memory, WorldPack, WorldPlay, RTFM, WorldMem).
5. **MosaicMem**이 무엇을 explicit처럼, 무엇을 implicit처럼 하는지(표현은 explicit, conditioning과 retrieval은 implicit), 그리고 "패치"가 왜 중간 단위인지.
6. **Warp**(WarpLatent, WarpRoPE)와 식 (u', v') = Pi(K_j T_j T_i^{-1} K_i^{-1} (u, v, D))를 손으로 풀고, 두 방식의 차이와 장단점.
7. **PRoPE**(Projective Positional Encoding)의 식과 블록 대각 구조, **Temporal Unfold**(한 latent 토큰에 카메라 4개)의 세 선택지.
8. 표 1의 수치(Camera Control, Visual Quality, Consistency Score, Dynamic)를 읽고, 명시적/암묵적/MosaicMem 비교와 ablation에서 무엇이 입증되고 무엇이 입증되지 않는지.
9. 메모리 설계의 공통 질문(무엇을 저장하나, 어떻게 쓰나, 읽나, 갱신하나, 잊나)으로 모든 방법을 한 표에 정리.

### 출처 태그

문장 끝에 정보의 출처를 짧게 붙인다. 공부할 때는 (슬라이드)와 (논문)을 가장 믿고, (일)과 (추정)은 이해를 돕는 필자의 보충으로 읽는다.

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글 |
| (슬라이드 이미지) | 슬라이드나 그 안에 붙은 논문 그림, 표, 식을 읽은 것 |
| (논문) | MosaicMem 논문(arXiv 2603.17117)과 그 밖에 이번에 읽은 인용 논문의 내용 |
| (강의) | 교수가 한 말(녹취에서 확인된 것만, 녹취는 기계 전사본이라 오류가 있을 수 있음) |
| (일) | 필자가 직접 계산한 토이 예, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 필자의 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 녹취, 논문 어디에서도 확정할 수 없는 것 |

### 자료의 한계와 녹취 처리

- 강의 녹취의 기본은 CLOVA Note 자동 전사 `week14_lecture_transcript.md`(51분 9초, 00:00 수업 시작부터 50:54 종료 인사까지)이고, 교차 확인용으로 Whisper v2 `week14_lecture_transcript_v2.md`(49분 20초, 문장 중간에서 시작)를 썼다. CLOVA 파일 머리말의 "슬라이드: 아직 없음"과 내용 요약은 훑어본 추측이며 사실이 아니다(슬라이드 PDF `멀티모달 12 Memory.pdf`가 있다). 두 전사가 같은 말을 하면 신뢰를 높게 보고, 다르면 본문에 둘 다 적었다. 이 장은 **슬라이드와 논문으로 확인되는 내용만 기술적 주장에 쓰고**, 녹취는 교수가 어떤 부분을 강조했는지 보여 주는 용도로만 쓴다. 교수의 말이 논문과 다른 곳(예: 컨시스턴시 지표를 "이웃 프레임 사이"라고 읽은 것, 8절)은 둘 다 적고 논문을 따른다. 시험·퀴즈 관련 발언은 `## 시험·퀴즈 관련 강의 언급`에서 따로 다룬다.
- **CLOVA에 남은 오인식과 슬라이드 기반 정정** (둘 중 한쪽 전사에만 나오는 것은 괄호로 표시): "인플리셋, 인플리스틱, 잉클리시" = implicit, "익스프레스, 익스플리시트" = explicit, "레플랜테이션, 레프렌테이션" = representation, "스페이셜 메모리"(Whisper '스페리션') = spatial memory, "코스모스 3"(Whisper '코스노스3') = Cosmos 3, "모자이크 맵, 모다이 맵"(Whisper '모자잉 메모') = MosaicMem, "비트리벌, 리트리버" = retrieval, "로프, 루프" = RoPE, "VA" = VAE, "대구 모션" = egomotion, "강찬 스플렛, 브라우션 프렛" = Gaussian splat, "사스 프레임" = start frame, "뮤지컬 AI" = 피지컬 AI, "폴싱 할 때 KBTC"(Whisper '홀스윙 할 때 KVC') = forcing 때의 KV cache, "템플러 원 폴드"(Whisper '템포러 unfold') = Temporal Unfold, "에피스트"(Whisper 'FPS') = LPIPS(추정), "리스닝"(Whisper '흔히 한다') = 뜻 불명(슬라이드는 planning). **정정하지 못한 것**: 50:23 답변의 "VCO"(Whisper 'VLT')와 "설리"(Whisper '퀄리티'), 질문 자체(전사되지 않음).
- 슬라이드에서 제외한 쪽: **p1(표지)** 하나뿐이다. 이번 슬라이드에는 "끝" 쪽이 따로 없고 p31 "Conclusion"이 마지막이다. 나머지 p2-p31은 모두 해당 절에 그림으로 싣는다. 슬라이드가 쪽 번호 대신 상단에 표시한 4단 진행 표시줄은 `World Model -> Explicit VS Implicit -> MosaicMem -> Result`다. 이 장의 1~8절이 그 순서를 따른다.
- 이 장의 pNN은 PDF 쪽 순서(1~31)이며 슬라이드 오른쪽 아래에 적힌 번호와 같다.

### 슬라이드와 이 장의 절

| 슬라이드 | 내용 | 이 장의 절 |
|---|---|---|
| (사전) | 문맥 창, KV 캐시, 임베딩 검색, 비디오 모델/카메라 기하/3D 표현/RoPE | 기초 다지기 |
| p2-p6 | World Model: 현실을 흉내 내는 생성 모델, 두 요건(물리, 메모리), Out-of-Sight is not Out-of-Mind, 오늘의 주제 | 1절 |
| p7-p8 | 메모리 벤 다이어그램(explicit, implicit, MosaicMem) | 2절 |
| p9-p12 | Explicit memory: 정의, 장단점, Latent Spatial Memory, LiveWorld | 3절 |
| p13-p14 | Implicit memory: 정의, 장단점, 관련 논문 | 4절 |
| p15-p19 | MosaicMem: 구성(Configuration), Representation(패치) | 5절 |
| p20-p23 | MosaicMem: Conditioning(WarpLatent, WarpRoPE), Retrieval(attention) | 6절 |
| p24-p26 | camera conditioning: PRoPE와 Temporal Unfold | 7절 |
| p27-p31 | 결과(vs Explicit, vs Implicit), Ablation, Conclusion | 8절 |
| (종합) | 관련 논문 해설, 메모리 생애 비교, 이웃 개념(LLM 메모리), 한계 | 9절 |
| (끝) | 한 장 요약, 시험 대비 총정리, 용어집, 더 읽을 거리 | 마지막 절들 |

### 이 판의 약속 (이미지와 설명)

이 장에서는 모든 그림(슬라이드 원본, 슬라이드 안 그림을 그대로 뽑아낸 것, 확대 크롭, 논문 그림, 직접 그린 도식) **바로 아래**에 그 그림만을 설명하는 글을 붙인다. 슬라이드 그림은 `figures/13_pNN.png`, 슬라이드에 붙어 있던 래스터 그림을 PDF에서 손실 없이 뽑은 것은 `13_pNN_img_K.png`, 슬라이드 확대는 `13_pNN_crop_*.png`, 논문 그림은 `13_paper_*.png`, 직접 그린 도식은 `13_diag_*.png`다. (일: 직접 그린 도식)에는 그 표시를 붙였다.
