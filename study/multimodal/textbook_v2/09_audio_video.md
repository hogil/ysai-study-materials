# 09. Audio-Video 모델 (Audio-to-Video: Syncphony / 동시 생성: JAM-Flow) - v2 확장판

> 출처: Week10 슬라이드 `멀티모달및비디오 08 audio-video.pdf` (43p), `week10_lecture_transcript.md` (CLOVA 자동전사, 오인식은 문맥 교정).
> 표기: 태그 없는 서술 = 강의/슬라이드 내용. **(강의)** = 교수 발언(`[mm:ss]` 타임스탬프). **(슬라이드)** = 슬라이드 텍스트, **(슬라이드 이미지)** = 슬라이드 그림/표를 눈으로 읽은 것. **(일)** = 일반 지식/필자 보충(강의 주장 아님). **(추정)** = 근거가 약한 해석.
> 주의: 녹음은 슬라이드 p.2 설명 도중부터 시작한다(표지·퀴즈 2는 녹음에 없음). 교수는 Syncphony를 "저희 연구실 논문"이라고 밝힘 [~39:19].
> 오인식 교정: "싱크 포니"=Syncphony, "잼 플로우"=JAM-Flow, "사이클 싱크"=CycleSync, "로프"=RoPE, "프리 클래스파이어"=classifier-free, "멜 스펙 프로그램"=mel-spectrogram, "오코스 디코더"=Vocos 디코더.
> 그림 경로: `../textbook/figures/09_pXX.png`는 원본 추출본, `figures_hi/09_pXX_hi.png`는 이번 v2에서 PDF를 130dpi로 다시 렌더링한 고해상도본(글씨가 작은 슬라이드용).

---

## 0. 한눈에 보는 덱 구조와 읽는 법

### 0.1 이 장이 한 문장으로 말하는 것
"소리(오디오)에 **시간적으로 정확히 맞는** 영상을 만들려면, (1) 영상 토큰이 오디오 토큰을 **같은 시간 위치로 직접** 보게 하고(cross-attention + 정렬된 RoPE), (2) 학습할 때 **움직임이 있는 곳**에 loss를 더 주고, (3) 샘플링할 때 **오디오가 만든 차이**를 증폭하고(Audio Sync Guidance), (4) 평가는 **'영상에서 소리를 되살릴 수 있는가'** 로 한다(CycleSync). 한 걸음 더 나아가면 오디오와 입 모션을 **한 모델이 같이 생성**한다(JAM-Flow)."

### 0.2 덱 구조표
| 슬라이드 | 내용 | 비고 |
|---|---|---|
| p.2-3 | Audio-to-Video 과업 정의, 기존 방법의 한계 | 도입 |
| p.4-5 | Syncphony 개요: cross-attention + RoPE, 사전학습 비디오 backbone | **핵심 구조 그림** |
| p.6-8 | 학습 시 기법: Motion-aware Loss | 핵심 1 |
| p.9 | 샘플링 시 기법: Audio Sync Guidance | 핵심 2 |
| p.10-22 | 복습: conditioning, classifier guidance, classifier-free guidance (p.13 score matching용, p.14 flow matching용 식 포함) | 선행지식 복습 |
| p.23-25 | 정성 결과 (ASG 유무, Motion-aware loss 유무) | |
| p.26-28 | 지표 CycleSync | 핵심 3 |
| p.29-31 | 정량 결과(Table 1, 2), 얼굴 데모, 결론 | |
| p.32-42 | JAM-Flow: MM-DiT, selective fusion, aligned RoPE, asymmetric masks, inpainting loss, keypoint 표현, 더빙 데모 | **핵심 구조 그림** |

### 0.3 두 논문의 관계
Syncphony는 오디오를 **입력(조건)** 으로만 쓰고 비디오만 생성한다(한 모달리티는 입력, 한 모달리티는 출력). JAM-Flow는 오디오와 모션을 **동시에 생성**하는 joint generation이다. 교수: "사실 JAM-Flow가 훨씬 일찍 나왔고 Syncphony가 더 늦게 나온 건데, 이해하기 쉬운 순서로 반대로 배치했다" [44:00] (강의).

### 0.4 초보자를 위한 선수 지식 5개 (필자 보충, 일)
1. **Latent**: 이미지/영상을 VAE 같은 인코더로 압축한 작은 텐서. 확산/flow 모델은 픽셀이 아니라 latent에서 생성한다.
2. **Flow matching과 velocity**: 노이즈 x_0에서 데이터 x_1로 가는 직선 경로를 따라 "지금 위치에서 어느 방향으로 얼마나 움직여야 하나"를 예측하는 속도장 v_theta. 학습 목표는 (x_1 - x_0) (직선 경로의 속도).
3. **Attention**: 토큰마다 Query를 만들고, 다른 토큰의 Key와 내적해 유사도를 구해 softmax로 가중치를 만들어 Value를 가중합한다.
4. **Self-attention vs cross-attention**: Q, K, V가 모두 같은 시퀀스에서 나오면 self, Q는 한 시퀀스(생성 대상)·K/V는 다른 시퀀스(조건)에서 나오면 cross.
5. **Guidance**: 조건을 "더 세게" 반영하도록 샘플링 단계에서 모델 출력을 인위적으로 증폭하는 기법(4절에서 자세히).

---

## 1. Audio-to-Video 과업 (p.2-3)

### 1.1 과업 정의
- 목표: **오디오에 시간적으로 동기화된(synchronized) 비디오** 생성 (p.2, 슬라이드).
- 예시(p.2): (a) 개가 짖는 영상에서 "몇 번, 정확히 언제" 짖는지가 오디오와 일치. (b) 볼링공이 언제 놓이고, 얼마나 빨리 구르고, 언제 핀을 치는지가 오디오와 일치.
  - 교수: "소리가 다섯 번이면 비디오도 딱 다섯 번 짖으면 좋겠죠" [00:00].
  - 같은 이미지 입력에 오디오를 **시프트**하면 영상 속 사건 시점도 따라 이동해야 한다 (p.2 "Shifted Audio with the Same Image Input").
- **이름의 암묵적 가정** [01:06]: 오디오만으로는 생성 대상을 조종할 수단이 한정되므로 텍스트 프롬프트도 함께 넣는다. 엄밀히는 "audio-and-text-to-video"지만 요즘 모든 생성 모델에 텍스트가 있으니 텍스트는 암묵적으로 가정하고 "Audio-to-Video"라 부른다. 교수 팁: 논문에서 과업 이름을 볼 때 "정확히 무엇이 입력이고 무엇이 출력인지" 세심히 보라.
  - JAM-Flow 이름에도 text가 빠져 있지만 텍스트는 입력된다. "요즘 대부분 이름 붙이는 방식의 특징" [44:48].

### 1.2 "동기화(sync)"란 정확히 무엇인가 (일, 정의)
오디오에서 **사건(event)** 이 일어나는 시각(시작, 끝, 소리의 피크)과, 영상 속 **움직임**이 일어나는 시각이 맞는 것. 두 가지를 구분하면 이해가 쉽다.
- **의미적(semantic) 일치**: 개 소리가 나면 개가 있다. (텍스트/이미지 조건으로도 어느 정도 가능)
- **시간적(temporal) 일치**: 개가 "지금" 입을 벌릴 때 "지금" 소리가 난다. (이 장이 다루는 어려운 부분)

### 1.3 기존 방법의 한계 (p.3)
p.3 요지: 기존 연구는 오디오-모션 사이 **세밀한 동기화**에 취약하다. 이유는 **간접 매핑**이 오디오의 복잡하고 세부적인 시간 구조를 반영하지 못하기 때문. 대표 접근 두 가지(p.3 인용 [1] AADiff, [2] 텍스트-투-비디오 모델 적응 기반 audio-to-video):

| 접근 | 내용 | 왜 한계인가 (교수 설명) |
|---|---|---|
| Magnitude-based adjustment (p.3 [1]) | 소리 크기에 따라 움직임 크기를 조절 | "소리가 큰 곳에 움직임이 클 것"이라는 가정이 틀릴 수 있다. 병을 들어 책상을 탁 치면 움직임이 **멈추는 순간**에 소리가 난다 [02:21~03:45]. 즉 크기 != 움직임 |
| Audio-to-text projection (p.3 [2]) | T2V 모델의 텍스트 자리에 오디오를 투영해 넣음 | "텍스트와 비디오는 시간축이 서로 공유되지 않는다는 게 설계상 한계". 텍스트에 "1초에 한 번 짖는다"고 쓸 수는 있지만 비디오에 1초마다 신호를 줄 수는 없다. 텍스트 전체가 통째로 그런 뜻을 가질 뿐이라 **간접적** [03:45] |

- 부가 예시(p.3): "lions roaring" - 연속적인 으르렁 소리인데 움직임은 다를 수 있다 -> **1-to-1 오디오-모션 대응이 아님**. 교수는 재생 영상에서 "으르렁 소리와 움직임이 딱 맞지 않는다"고 지적 [02:21].
- **왜 시간축 공유가 중요한가** (일): 텍스트 토큰의 위치는 시간이 아니라 단어 순서라 비디오 프레임 t와 대응하는 키가 없다. 오디오는 시간 해상도를 가진 신호이므로 **프레임 t의 쿼리가 오디오 t의 키를 직접 보게** 해야 sync가 가능하다. 이것이 Syncphony의 설계 동기.

#### 토이 비유 (일)
- 텍스트 조건: "개가 3번 짖는다"는 한 줄 메모를 비디오 전체가 공유 -> 3번이 **언제**인지는 모른다.
- 오디오 조건(시간축 공유): 프레임 10은 오디오 구간 10을 직접 본다 -> 구간 10에서 소리가 크면 프레임 10에서 입을 벌린다.

### 1.4 스스로 점검 (Check yourself) - 1절
1. Q: 왜 "magnitude 기반" 방법은 책상 치기 장면에서 실패하나? A: 소리는 물체가 **멈추는 충돌 순간**에 크게 나므로 "큰 소리 = 큰 움직임"이 아니다 [02:21~03:45].
2. Q: Audio-to-text projection의 구조적 한계는? A: 텍스트와 비디오는 시간축을 공유하지 않아, 오디오가 가진 프레임별 타이밍을 텍스트 임베딩이 전달할 수 없다(간접 매핑) [03:45].
3. Q: 과업 이름 "Audio-to-Video"에서 암묵적으로 입력되는 것은? A: 텍스트 프롬프트 [01:06].

---

## 2. Syncphony 구조 (p.4-5)

### 2.1 그림: 전체 파이프라인 (p.4)

![Syncphony 개요 (p.4, 130dpi 재렌더링). 왼쪽: 입력들과 Diffusion Transformer, 오른쪽 위: cross-attention 블록 확대](figures_hi/09_p04_hi.png)

(p.5는 같은 그림 위에 "Training with the standard diffusion loss alone does not yield good audio-motion synchronization."라는 박스가 덮인 슬라이드다. 구조는 p.4와 같다. 원본 추출본: ![Syncphony p.5](../textbook/figures/09_p05.png))

#### 2.1.1 블록별 해설 (그림에서 읽은 것 = 슬라이드 이미지, 설명 = 필자)
| 번호 | 블록 | 그림에서 읽은 내용 | 역할과 이유 (설명) | 텐서 shape |
|---|---|---|---|---|
| 1 | Previous Latents (or First Latent) | 이전에 생성된 latent들(또는 첫 입력 latent, 개 이미지) | 긴 영상을 이어 만들기 위한 **과거 문맥**. 첫 구간에서는 입력 이미지 latent | **슬라이드에 shape 없음(not shown)** |
| 2 | Noisy Latent | 노이즈 이미지, 앞의 Previous Latents와 `concat`(+ 기호) | 이번 구간에서 새로 생성할 부분. 이전 latent와 이어 붙여 연속성 확보 | not shown |
| 3 | Diffusion Transformer (빨간 박스) | 안쪽에 Early Blocks (x N, 눈송이 = freeze), Later Blocks (x M, 불꽃 = 학습) | 사전학습 비디오 DiT. 앞 N개 블록은 얼려 시각 생성 능력 보존, 뒤 M개 블록만 학습 | not shown (N, M 값 불명) |
| 4 | Text Encoder (눈송이) | "dog barking" 텍스트 -> Text Encoder, **얼음** | 텍스트 조건. DiT 블록들에 공급(그림상 회색 선이 DiT 아래로 연결) | not shown |
| 5 | Audio Encoder (눈송이) | 오디오 파형 -> Audio Encoder, **얼음** | 파형을 오디오 feature로. 사전학습 모델을 얼려서 사용 | not shown |
| 6 | Audio Projector (불꽃) | Audio Encoder -> Audio Projector -> **Later Blocks로만** 주황 화살표 | 오디오 feature를 비디오 DiT 차원으로 변환하는 **학습되는 linear/projection** (강의: 공간 차이를 linear가 맞춤 [20:28~21:48]) | not shown |
| 7 | Denoised Latent | DiT 출력(개 이미지) | 노이즈가 제거된 다음 latent. 초록 화살표가 "Auto-regressively generate next latent"로 **다시 Previous Latents로** 연결 | not shown |
| 8 | 범례 3종 | Joint Self-attention Layer(연두), **Audio Cross-attention Layer(주황, 빨간 박스로 강조)**, Feed Forward Layer(회색) | Later Blocks 안에 주황 audio cross-attention이 들어 있고, Early Blocks는 연두(self)+회색(FFN)만 | - |
| 9 | 오른쪽 위 (a) "Audio Cross-attention with Audio RoPE" | Video Latents {z_0..z_l} -> Linear -> **RoPE** -> Query. Audio Segments {A_0..A_l} -> Linear -> **Audio RoPE** -> Key, 또 다른 Linear -> Value. 셋이 Audio cross-attention으로 | Q는 비디오 쪽, K/V는 오디오 쪽. Q와 K에 **같은 시간 규칙의 RoPE**를 걸어 시간 정렬 | not shown |

#### 2.1.2 데이터 흐름 (번호 순서)
1. 입력 이미지/이전 latent + 새 노이즈 latent를 concat한다.
2. 텍스트("dog barking")는 Text Encoder를 거쳐 DiT에 들어간다. 교수: 텍스트는 모든 레이어에, 오디오는 후반 레이어에만 넣는다는 설계는 "중요하지 않다" [06:01] (강의).
3. 오디오 파형은 Audio Encoder -> Audio Projector를 거쳐 **Later Blocks의 audio cross-attention**에만 공급된다.
4. DiT가 노이즈 제거(flow matching이면 velocity 예측 후 적분)를 반복해 Denoised Latent를 낸다.
5. 그 출력을 다음 구간의 Previous Latents로 되먹여 **autoregressive**로 다음 5초 정도를 이어 만든다 [06:44] (강의). 최종적으로 비디오 latent를 디코딩해 입력 오디오와 **합친다**(오디오는 생성하지 않음) [36:54].

#### 2.1.3 ASCII 보조 도표 (설명용)
```
  Previous latents ──┐
                     ├─concat─► [ DiT Early Blocks x N (frozen, self-attn+FFN) ]
  Noisy latent ──────┘                       │
  "dog barking" ─► Text Enc(frozen) ───────► │ (text: 슬라이드상 DiT에 공급)
                                             ▼
  waveform ─► Audio Enc(frozen) ─► Audio Projector(trainable)
                                       │ K,V (+Audio RoPE on K)
                                       ▼
                     [ DiT Later Blocks x M (trainable): self-attn + AUDIO CROSS-ATTN(Q=video, +RoPE) + FFN ]
                                             │
                                  Denoised latent ──► (decode, 오디오와 합침)
                                             └──► 다음 구간의 Previous latents (autoregressive)
```

### 2.2 입출력과 장기 비디오 [05:09~07:27] (강의)
- 입력: 노이즈 비디오 latent + 텍스트 + 오디오. 출력: 노이즈가 제거된 비디오. 비디오 모델이 flow matching 계열이라는 가정으로 설명.
- **긴 비디오는 autoregressive 연결**: 한 번에 5초 정도를 생성하고 그 출력을 다음 입력으로 삼아 다음 텍스트+오디오로 이어 생성한다. 이유: 100초 영상을 한 번에 만들면 메모리가 너무 많이 든다 [06:44]. 교수: "월드 모델에서 autoregressive로 이어 만들던 방식".

### 2.3 Cross-attention (p.4)
- 조건(텍스트·오디오)은 주로 **cross-attention**으로 주입 [07:27]. Query = 생성될 비디오 토큰, Key/Value = 텍스트·오디오 토큰.
- 수식(일, 표준): Attn(Q,K,V) = softmax(Q K^T / sqrt(d)) V. 비디오 토큰 i의 출력은 오디오 Value의 가중합이고, 가중치는 q_i와 k_j의 유사도로 정해진다.
- 교수는 attention을 따로 배우지 않은 학생에게 "어디가 Q이고 어디가 K,V인지만 적어두라"고 안내 [07:27].

#### 숫자로 보는 cross-attention (일, 토이)
- 비디오 토큰 1개 쿼리 q = [1, 0]. 오디오 토큰 3개의 키 k_1=[1,0], k_2=[0,1], k_3=[-1,0], d=2 -> sqrt(d)=1.414.
- 점수 q.k = [1, 0, -1] -> /1.414 = [0.707, 0, -0.707].
- softmax: exp = [2.028, 1.000, 0.493], 합 3.521 -> 가중치 [0.576, 0.284, 0.140] (합 1.000 확인).
- 오디오 Value가 v_1=[10,0], v_2=[0,10], v_3=[-10,0]이면 출력 = 0.576[10,0]+0.284[0,10]+0.140[-10,0] = [5.76-1.40, 2.84] = [4.36, 2.84]. 즉 쿼리와 잘 맞는 오디오 토큰(k_1)의 Value가 가장 많이 섞인다.
- **Syncphony의 포인트**: 이 q와 k의 "잘 맞음"이 **같은 시간 위치일 때 최대**가 되도록 RoPE로 설계한다(2.4절).

### 2.4 RoPE: 왜, 어떻게 [08:22~14:52]
**위치 임베딩 일반**: Transformer는 토큰이 몇 번째인지 알려줘야 한다. 흔한 방식은 위치 임베딩을 입력 feature에 **concat**. 대안이 **RoPE(Rotary Positional Embedding, 회전 위치 임베딩)**: feature 벡터를 위치에 따라 **회전**시킨다.
- 교수의 2차원 비유 [09:47]: "벡터를 이만큼씩 돌려요. 첫 번째는 10도, 두 번째는 20도, 세 번째는 30도..." "concat 방식과 효과는 같은데 학습이 더 잘 된다." 수식 유도는 생략(수학을 많이 다루길 원치 않는다고 하셔서). "RoPE는 알아두면 좋다. '위치 임베딩을 붙인다'고 하면 요즘은 대체로 RoPE" [11:09].
- 단일 모달리티는 쉽다: 언어는 1,2,3,4, 비전은 (행,열) 좌표 (0,0),(0,1),(1,0),(1,1) [12:09].
- **멀티모달은?** Audio-video 생성에서는 **시간을 맞춰서 오디오와 비디오 사이에 RoPE를 공유**한다 [12:09].

**정렬 RoPE의 산술 (교수 예시)** [12:49~14:05]:
- 비디오 25 fps -> 프레임 간격 1/25 = 0.04 s. 예시에서 프레임 4개 -> RoPE 위치 0,1,2,3.
- 오디오도 같은 시간 구간 [0,0.04), [0.04,0.08), [0.08,0.12), [0.12,0.16)로 4개 chunk -> 같은 RoPE 위치 0,1,2,3.
- 결과: 같은 시간의 비디오 토큰과 오디오 토큰은 **같은 각도만큼 회전**. 교수: "비디오 feature를 첫 구간에서 10도 돌렸으면 오디오 feature도 첫 구간이니까 10도 돌린다."
- **왜 sync에 도움이 되나** [14:05, 20:28]: 0초 부분 비디오를 생성할 때 0초 부분 오디오를 따라야 한다. 같은 시간이면 같은 회전 -> Query와 Key의 **유사도가 최대**가 되어 해당 오디오 Value를 가장 많이 가져온다.
- **RoPE 없이는?** p.4: "Without RoPE, temporal sync collapses - RoPE is essential for alignment." 교수: "하지 않으면 생성된 비디오가 오디오에 잘 맞지 않더라" [14:05].

**숫자로 보는 RoPE 직관 (일, 교수의 10도 비유 확장)**:
- 2차원 토이: 위치 m 토큰의 회전각을 theta*m, theta = 10도. q, k가 회전 전 같은 방향이면 q_m . k_n = |q||k| cos(theta (m - n)).
  - m = n (같은 시간): cos 0 = 1.000 (최대)
  - |m-n| = 1: cos 10도 = 0.985
  - |m-n| = 5: cos 50도 = 0.643
  - |m-n| = 9: cos 90도 = 0 (직교)
- 핵심: RoPE 점수는 **절대 위치가 아니라 위치 차 (m-n)** 의 함수 (일). "같은 시간 = 같은 위치 인덱스"만 맞춰주면 상대 시간차가 attention에 그대로 반영된다. (실제 RoPE는 차원쌍마다 다른 주파수를 쓰므로 단일 각도는 단순화, 일.)
- 위 cross-attention 토이와 연결: 비디오 프레임 위치 m=2의 쿼리가 오디오 위치 n=2, 3, 7의 키를 볼 때 점수 비율은 cos0 : cos10 : cos50 = 1 : 0.985 : 0.643 (같은 크기 가정). 정렬된 위치(n=2)가 가장 크다. (이 단순 토이에서는 이웃 위치와의 차이가 작아 "날카로운 선택"을 하지는 못한다는 한계도 보인다. 실제 모델은 학습된 q/k와 다중 주파수로 더 날카롭게 만든다, 일.)

**프레임레이트/샘플링레이트 차이 문제** [21:48~22:29, Q&A]:
- 질문: 비디오와 오디오는 시간 해상도가 다른데? 교수 답: "비디오는 25fps면 0.04초 단위, 오디오는 샘플링 레이트가 44.1kHz 정도로 훨씬 작은 구간." 그래서 비디오 시간에 맞춰 오디오를 **자르는 것은 쉽고**, 자르는 건 data loader가, 인코딩은 비디오 VAE(예: 0.04초씩)와 오디오 인코더가 정해진 규칙으로 한다.
- **산술 예 (일, 표준 값 가정)**: 44.1 kHz 오디오를 25 fps 영상에 맞추면 비디오 프레임당 44100/25 = 1764 샘플. 5초 클립이면 비디오 5x25 = 125 프레임, 오디오 5x44100 = 220,500 샘플. 비디오 VAE가 시간축 4배 압축(가정)이면 latent 프레임 ~32개(125/4 = 31.25), 각 latent 프레임 = 약 0.16초(4 프레임) 오디오에 대응. 오디오 인코더가 hop 441(100 token/s)이면 비디오 프레임 1개 = 오디오 토큰 4개(가정).
- **feature 공간 차이는 누가 맞추나** [20:28~21:48]: RoPE가 아니라 **linear/projection 층**(구조도의 audio projector)이 비디오 공간과 오디오 공간을 공통 공간으로 보낸다. 교수: 특별한 loss가 아니라 "보통 diffusion이면 denoising loss, flow matching이면 flow matching loss로만 학습하고 linear가 잘 학습되기를 기대한다... 요즘은 트랜스포머에 다 때려넣으면 잘 된다" [23:32].

### 2.5 사전학습 backbone + 부분 학습 [14:52~16:19]
- 처음부터 학습하지 않고 이미 좋은 비디오 모델의 DiT로 초기화(녹취상 모델명은 불명확). **초반 레이어는 freeze(얼음), 후반 레이어만 학습(불)** (p.4-5 구조도). 오디오 세그먼트는 audio projector를 거쳐 후반 DiT 레이어(구조도의 주황색)에서 비디오 latent와 만난다.
- 왜(일): 사전학습된 시각 생성 능력을 보존하며 새 조건(오디오) 경로만 적응시키면 데이터·계산이 적게 든다.

### 2.6 표준 loss만으로는 부족 (p.5)
- p.5: "Training with the standard diffusion loss alone does not yield good audio-motion synchronization." 교수: "그런 loss들만으로는 sync가 잘 안 맞았다" [16:19]. -> 두 기법(p.6): **학습 시 Motion-aware Loss, 샘플링 시 Audio Sync Guidance**.

### 2.7 흔한 헷갈림
| 헷갈림 | 정리 |
|---|---|
| "오디오도 생성되나?" | 아니오. Syncphony에서 오디오는 입력일 뿐, 비디오만 생성하고 오디오와 합친다 [36:54]. |
| "RoPE가 시간 해상도 차이도 해결?" | 아니오. 구간 자르기는 data loader/인코더, 표현 공간 차이는 linear(projector), RoPE는 "같은 시간=같은 위치 인덱스"를 맞춘다 [20:28~22:29]. |
| "Early block도 오디오를 보나?" | 슬라이드상 오디오는 Later Blocks에만 연결(교수는 이 배치는 중요하지 않다고 함 [06:01]). |

### 2.8 스스로 점검 - 2절
1. Q: Syncphony에서 Q, K, V는 각각 어디서 오나? A: Q = 비디오 latent(Linear+RoPE), K = 오디오 세그먼트(Linear+Audio RoPE), V = 오디오(Linear) (p.4 우측 그림).
2. Q: 25fps에서 프레임 4개의 RoPE 위치와, 대응 오디오 chunk 구간은? A: 위치 0,1,2,3 / [0,0.04), [0.04,0.08), [0.08,0.12), [0.12,0.16) 초. 같은 위치 = 같은 회전각 [12:49~14:05].
3. Q: 44.1kHz, 25fps에서 비디오 1프레임당 오디오 샘플 수? A: 44100/25 = 1764 (일).
4. Q: 어떤 파라미터가 학습되고 어떤 것이 freeze인가? A: Text Encoder, Audio Encoder, DiT Early Blocks = freeze(눈송이). Audio Projector, DiT Later Blocks = 학습(불꽃) (p.4 그림).
5. Q: 긴 영상은 어떻게 만드나? A: 약 5초씩 생성하고 출력을 다음 입력(Previous Latents)으로 되먹이는 autoregressive 방식 [06:44].

---

## 3. Motion-aware Loss (p.6-8)

### 3.1 동기: 왜 새 loss가 필요한가
- 목표(p.7): 오디오 신호에 **완벽히 맞는 움직임** 생성.
- 관찰(p.7): 움직임은 **시공간적으로 국소화(localized)** 되어 있다 -> 모델이 움직임에 더 집중해야 한다.
- 교수 [17:35~18:43]: 볼링 예시에서 공이 구르는 곳, 핀이 쓰러지는 곳에 움직임이 몰린다. 개가 가만있을 땐 소리가 없고 움직일 때가 중요한 순간이므로 그 구간 denoising/flow matching을 열심히 해야 한다. 교수는 앞서 한 "소리 큰 곳에 움직임이 많다"는 말이 **엄밀히는 틀렸다**고 정정하면서 "최소한 움직임과 소리 사이에 어떤 **correlation**은 있다"(움직임 후 조금 있다 소리, 또는 반대)고 했다 [17:35].
- 문제 (일): 일반 flow matching loss는 모든 프레임/위치를 **똑같이** 평균낸다. 영상의 대부분은 배경(정지)이라, 중요한 소수의 움직임 위치가 평균에 묻혀 학습 신호가 약하다.

![Motion-aware loss 동기 (p.7): 오디오 파형과 볼링/나무 타격 프레임](../textbook/figures/09_p07.png)

### 3.2 수식 (p.8, 식 (1))
![Motion-aware loss 식 (p.8)](../textbook/figures/09_p08.png)

L = || v_hat_t - v_t^GT ||^2 + sum_{l=1}^{L} { lambda * || (v_hat_t^(l) - v_t^GT(l)) (.) (z_1^GT(l) - z_1^GT(l-1)) ||^2 }  (슬라이드 식 (1), 슬라이드 이미지)

#### 기호 해설 (설명)
| 기호 | 뜻 |
|---|---|
| v_hat_t | 모델이 예측한 velocity (전체 영상) |
| v_t^GT | 정답 velocity |
| v_hat_t^(l), v_t^GT(l) | l번째 프레임 부분의 예측/정답 |
| z_1^GT(l) - z_1^GT(l-1) | **정답 latent**의 인접 프레임 차이 = "motion" (슬라이드: difference of ground truth frame latents) |
| (.) | 원소별 곱(element-wise). 움직임이 큰 원소(채널/위치)일수록 오차가 증폭 |
| lambda | 하이퍼파라미터, p.8: "we set lambda = 1" |

- 첫 항(original): 원래 flow matching loss. 둘째 항: 각 프레임 l의 예측 속도 오차에 **인접 GT 프레임 latent 차이(= motion)** 를 원소별 곱(.)하여 제곱합.
- 해석: 이전 프레임과의 차이가 큰(움직임 큰) 곳은 loss 증폭, 작은 곳은 덜 반영 [24:37].
- **왜 첫 항을 남기나** [26:00]: 질문 "오른쪽 항만 있으면 되는 것 아닌가?" 답: 움직임이 전혀 없으면 인접 프레임 차이가 0이라 둘째 항이 항상 0 -> 학습 신호가 없어진다. 움직임이 크지 않아도 생성은 잘해야 하므로 "모든 곳에 기본 loss를 걸되 가중항을 추가".
- **가중치는 예측이 아니라 정답(GT)에서 계산**한다 (슬라이드). 정답이므로 학습 중 항상 정확한 "움직임 지도"를 줄 수 있다 (일).

### 3.3 토이 숫자 예 (일, 재계산 완료)
- 스칼라 latent로 단순화. 프레임 4개 GT: z = [0.0, 0.0, 0.8, 0.8] -> 인접 차이 m_l = z_l - z_{l-1}: l=2: 0, l=3: 0.8, l=4: 0. 모든 프레임의 속도 예측 오차가 0.1(제곱 0.01)이라 하자.
  - 정지 구간(l=2, l=4): 둘째 항 = (0.1 x 0)^2 = 0, 총 0.01(첫 항만).
  - 움직임 구간(l=3): 둘째 항 = 1 x (0.1 x 0.8)^2 = 0.0064, 총 0.01 + 0.0064 = 0.0164. 같은 오차라도 움직임 프레임에 **64% 더 큰** loss.
  - 오차가 0.2로 커지면 둘째 항 (0.2 x 0.8)^2 = 0.0256, 첫 항 0.04 -> 합 0.0656. 정지 프레임은 0.04 그대로.
  - **움직임 크기 비교**: 움직임이 0.4(작은 움직임)이면 l=3 둘째 항 = (0.1 x 0.4)^2 = 0.0016, 총 0.0116. 움직임이 클수록 가중이 제곱으로 커진다: 0.4 -> 0.0016, 0.8 -> 0.0064 (4배).
- 구현상 원소별 곱이므로 latent 채널/공간 위치별로 움직임이 있는 곳만 가중된다. 즉 시간뿐 아니라 **공간적으로도** 움직임 위치에 집중한다(p.7 "spatially temporally localized", p.8 motion 맵).

### 3.4 결과에서의 효과 [38:37]

![Motion-aware loss 유무 비교 (p.24): 사자, 개구리](figures_hi/09_p24_hi.png)

- (슬라이드 이미지) p.24: 제목 "properly initiate and terminate motion in sync". 위 행 사자, 아래 행 개구리. 왼쪽 Full Model(웃는 이모지), 오른쪽 w/o Motion-aware Loss(우는 이모지). 정지 프레임으로는 두 열이 거의 같아 보이므로 **영상 재생으로** 차이를 봐야 한다.
- (강의) Motion-aware loss를 쓰지 않으면 개구리 울음주머니/사자 입이 **소리가 끝난 뒤에도 계속 부푼 채/벌린 채** 유지된다. 풀 모델은 소리 끝에 맞춰 멈춘다.
- p.25는 같은 그림에 "Good, but existing sync metrics do not align with the actual results."라는 박스를 덮은 슬라이드로, 5절(지표 문제)로 넘어가는 다리다.

### 3.5 스스로 점검 - 3절
1. Q: 첫 항(원래 FM loss)을 왜 없애면 안 되나? A: 정지 장면에서는 GT 프레임 차이가 0이라 둘째 항이 0 -> 학습 신호가 없다 [26:00].
2. Q: 가중치에 쓰는 "motion"은 예측과 정답 중 어느 쪽 latent 차이인가? A: 정답(GT) 인접 프레임 latent 차이 (p.8).
3. Q: GT = [0,0,0.5,0.5], 모든 프레임 오차 0.2, lambda=1일 때 l=3 프레임의 총 loss? A: 첫 항 0.2^2 = 0.04, 둘째 항 (0.2 x 0.5)^2 = 0.01 -> 0.05.
4. Q: lambda를 키우면? A: 움직임 구간의 비중이 커진다(일). 논문은 lambda=1 (p.8).

---

## 4. Audio Sync Guidance (p.9) + 가이던스 복습 (p.10-22)

### 4.1 문제 (p.9)
"모델이 여전히 **중요하지만 약한 오디오 신호**를 잡기 어렵다." -> 샘플링 시 오디오 반영을 증폭.

### 4.2 방법 (p.9 그림)
![Audio Sync Guidance (p.9)](../textbook/figures/09_p09.png)

#### 블록별 해설
| 요소 | 그림에서 읽은 것 (슬라이드 이미지) | 설명 |
|---|---|---|
| z_t | 노이즈 낀 입력 latent (왼쪽, 강아지 노이즈) | 같은 z_t를 두 모델에 동시에 넣는다 |
| Full model (위) | 회색 = Joint Self-attention Layer 6개, 주황 = Audio Cross-attention Layer 2개가 섞여 있음 -> 출력 v_theta(z_t) | 오디오를 정상적으로 쓰는 전체 모델 |
| Off-sync model (아래) | 같은 층 배열인데 주황 두 자리가 점선 박스 **SKIP** -> 출력 v_theta^off-sync(z_t) | 오디오 cross-attention만 **건너뜀**. 나머지 가중치는 같은 모델 것을 공유(그림상 같은 층 배열, 필자 해석) |
| 결합 | v_theta(z_t)에 **1+w**, v^off-sync에 **-w** | 합쳐서 v_tilde_theta^w(z_t) -> 강아지 이미지 (샘플링 방향) |
| shape | **슬라이드에 없음(not shown)** | - |

- 결합식: v_tilde^w = (1 + w) v_theta(z_t) - w v_theta^off-sync(z_t)   (p.9 그림의 "1+w", "-w")
- 슬라이드 핵심 문장: "Skip the audio layers to make the model off-sync (**instead of audio to zero**). Use the difference of full model and off-sync model to guide synchronized generation."
  - 오디오를 0으로 넣는 것이 아니라 **오디오 레이어 자체를 건너뛴다**.
- 교수 [26:54]: "이해하는 데 노력이 필요한 부분"; 위에서 나온 velocity와 아래에서 나온 velocity를 (1+w), (-w)로 선형결합해 오디오를 위한 velocity로 쓴다.
- 변형식 (일, 대수): (1+w) v_full - w v_off = v_full + w (v_full - v_off). 즉 "오디오 레이어가 기여하는 방향(v_full - v_off)"을 w배 더 밀어준다.

#### 데이터 흐름 (번호)
1. 현재 샘플링 단계의 z_t를 준비한다.
2. Full model forward로 v_full를 구한다(오디오 cross-attn 포함).
3. 같은 가중치로 오디오 cross-attn 층만 건너뛰고 forward하여 v_off를 구한다.
4. v_tilde = (1+w) v_full - w v_off 를 계산한다.
5. v_tilde로 z_t를 한 스텝 적분해 z_{t+dt}를 얻는다. 모든 스텝에서 반복한다. (3~5는 필자의 설명, 일)

### 4.3 토이 숫자 예 (일)
- 2차원 속도: v_full = [1.0, 0.5], v_off = [0.6, 0.4].
  - 차이 d = v_full - v_off = [0.4, 0.1] (오디오 레이어가 만든 방향).
  - **w = 3** (p.23 첫 예시와 같은 값): v_tilde = 4[1.0, 0.5] - 3[0.6, 0.4] = [4.0-1.8, 2.0-1.2] = [2.2, 0.8]. 검산: v_full + 3d = [1+1.2, 0.5+0.3] = [2.2, 0.8]. 일치.
  - **w = 2** (p.23 둘째 예시와 같은 값): v_tilde = 3[1.0,0.5] - 2[0.6,0.4] = [3.0-1.2, 1.5-0.8] = [1.8, 0.7]. 검산: v_full + 2d = [1.8, 0.7]. 일치.
  - w = 0이면 v_tilde = v_full(가이던스 없음). w가 커질수록 오디오 의존 방향을 과도하게 증폭, 오버슈트 위험(일).
- **p.23의 w 값 (슬라이드 이미지에서 확인, 정정)**: 첫 행 "Full Model ω=3", **둘째 행 "Full Model (w=2)"**. 즉 w는 **예시(샘플)마다 다르게 표기**되어 있으며 단일 고정 값이 아니다. 전사에는 w 값 언급이 없다. 따라서 "w=3을 쓴다"는 일반화는 틀리고 "예시에 따라 w=3, w=2"가 맞다(슬라이드 이미지). 왜 다른지는 강의에서 불명(추정: 샘플별로 조정한 값).

### 4.4 가이던스 복습 [28:14~36:44] (p.10-22)
교수가 "여기가 진짜 중요한 건데" 라며 짚은 대목 [29:24].

#### 4.4.0 가이던스를 처음 접하는 사람을 위한 큰 그림 (일)
- 문제: 조건부 모델(예: "허스키"를 입력)은 때때로 조건을 **약하게** 따른다. 다양성은 있어도 "허스키스러움"이 흐릿하다.
- 아이디어: "조건이 있을 때의 출력"과 "조건이 없을 때의 출력"의 **차이**가 곧 "조건이 기여한 방향"이다. 그 방향으로 **더 밀면** 조건을 더 세게 따른다.
- 이것이 classifier guidance(분류기 이용)와 classifier-free guidance(분류기 없이)의 공통 철학이다.

1. **Conditioning** (p.10-12): flow matching에서 q(x1 | y)를 학습. 같은 신경망을 모든 조건 y에 대해 학습(p.12): L_CFM = E || u_t(X_t | X_1) - u_t^theta(X_t | Y) ||^2. y="Husky"면 허스키 쪽, "Corgi"면 코기 쪽으로 속도장이 향한다 [28:14].
2. **Classifier guidance** (p.16-17): 생성 중간 이미지 x_t를 분류하는 **별도 classifier**를 학습하고 그 **gradient(dog 확률을 높이는 방향)** 로 샘플링 방향을 바꾼다 [30:43]. 단점: 별도 classifier가 필요 [31:41].

![Classifier guidance (p.17)](../textbook/figures/09_p17.png)

3. **Implicit classifier** (p.18): 베이즈 정리로 p(c|z) = p(z|c) p(c) / p(z). 교수의 전개 [31:58]: 왼쪽 p(c|z) = p(z,c)/p(z), 오른쪽 p(z|c)/p(z) = p(z,c)/(p(c) p(z)). 분자는 같고 분모에 p(c)만 추가 -> **비례 관계** -> 한쪽이 높아지면 다른 쪽도 높아진다. 로그를 씌우면 **뺄셈**: grad log p(c|z) = grad log p(z|c) - grad log p(z) (p(c)는 z와 무관, 일). 의미: "조건 있을 때의 방향 - 조건 없을 때의 방향" = classifier가 알려주는 방향.

![Implicit classifier 유도 (p.18)](../textbook/figures/09_p18.png)

4. **Classifier-free guidance** (p.19-22): eps_tilde(z, c) = (1 + w) eps_theta(z, c) - w eps_theta(z)  (p.22, c="deer", 무조건 = empty set).
   - **하나의 네트워크가 가중치를 공유**하며 cond/uncond 둘 다 학습(p.21 "Shared weights for cond/uncond").
   - 구현: 무조건 입력 = 텍스트 대신 **빈 문자열("")** [35:23].

![Classifier-free guidance 식 (p.22)](../textbook/figures/09_p22.png)

#### 4.4.1 p.13 "Guidance for Score Matching (diffusion model)" - 슬라이드 정식 (슬라이드 이미지에서 직접 확인)
![p.13 Guidance for Score Matching](figures_hi/09_p13_hi.png)

슬라이드 상단 설명: "Guide **unconditional model** with **classifier** to sample from **conditional distribution**". 두 식(p~는 가이던스가 적용된 분포):
- **Classifier Guidance**: grad_x log p~_{t|Y}(x|y) = grad_x log p_t(x) + w grad_x log p_{Y|t}(y|x)
  - 해석: 무조건 score + w x (분류기 gradient).
- **Classifier-Free Guidance**: grad_x log p~_{t|Y}(x|y) = **(1 - w)** grad_x log p_t(x) + **w** grad_x log p_{t|Y}(x|y)
  - 해석: 무조건 score와 조건부 score의 **볼록결합/외삽**. w=1이면 순수 조건부 score, w>1이면 조건부 쪽으로 외삽(가이던스), w=0이면 무조건 score.

#### 4.4.2 p.14 "Guidance for Flow Matching" (슬라이드 이미지에서 직접 확인)
![p.14 Guidance for Flow Matching](figures_hi/09_p14_hi.png)

슬라이드 문구: "Assume a velocity field trained with **Gaussian paths**." 즉 이 식은 가우시안 경로로 학습된 속도장일 때 성립한다.
- **Classifier Guidance**: u~_t(x|y) = u_t(x) + w b_t grad_x log p_{Y|t}(y|x)   (b_t는 시간에 따른 계수, 슬라이드 표기)
- **Classifier-Free Guidance**: u~_t(x|y) = **(1 - w)** u_t(x) + **w** u_t(x|y)

교수는 이 구간 [29:24]을 "여기가 진짜 중요한 건데"라고 짚었다(전사 기준 시각; 정확히 p.13-14의 어느 줄을 가리키는지는 전사에서 단정하기 어렵다). score 버전(p.13)과 flow 버전(p.14)의 CFG는 **같은 모양의 선형결합**이다: 무조건 항 (1-w), 조건부 항 w.

#### 4.4.3 w 정의가 슬라이드마다 다른 이유: 변환식 (일, 직접 유도)
- 형태 A (p.13, p.14, "비율형"): X_A = (1 - w_A) f_uncond + w_A f_cond.
- 형태 B (p.9, p.22, "1+w 형"): X_B = (1 + w_B) f_cond - w_B f_uncond.
- 전개: X_A = f_uncond + w_A (f_cond - f_uncond), X_B = f_cond + w_B (f_cond - f_uncond) = f_uncond + (1 + w_B)(f_cond - f_uncond).
- 따라서 **w_A = 1 + w_B**, 즉 **w_B = w_A - 1**. (p.13-14의 w에서 1을 빼면 p.9/p.22 식의 w가 된다.)
- 수치 검산: f_uncond = [1, 0], f_cond = [1, 1]. 형태 A에서 w_A = 2: (1-2)[1,0] + 2[1,1] = [-1,0] + [2,2] = [1,2]. 형태 B에서 w_B = 1: 2[1,1] - 1[1,0] = [2,2] - [1,0] = [1,2]. 일치 (w_A = 2 = 1 + w_B).
- 의미: 형태 A에서 w_A = 1은 "그냥 조건부 모델"(가이던스 없음)이고, 형태 B에서 w_B = 0이 같은 상태다. "가이던스 없음"이 가리키는 w 값이 **1 vs 0**으로 다르다는 점이 혼동의 원인이다.
- 교수 설명 [35:23]: 슬라이드마다 (1-w)+w / (1+w)-w 표기가 다른 것은 w 정의 차이일 뿐 같은 것. "그냥 선형결합이 있겠거니 정도만 기억" (강의). 위 w_B = w_A - 1 관계는 (일) 보충이다.
- **Audio Sync Guidance (p.9)는 형태 B**: (1 + w) v_full - w v_off. 같은 식을 형태 A로 쓰면 (1 - w_A) v_off + w_A v_full, w_A = 1 + w. 예: p.23의 w=3은 w_A = 4, w=2는 w_A = 3 (일).

5. **Audio Sync Guidance와의 대응**: 조건 있는 모델 <-> full model, 조건 없는 모델(빈 입력) <-> **audio-layer를 skip한 off-sync 모델**. 교수: "오디오를 넣은 버전과 안 넣은 버전에 선형결합을 써서 오디오를 넣어서 가야 할 방향으로 쓴다" [35:23].

| | Classifier-free guidance | Audio Sync Guidance |
|---|---|---|
| "기준(약한)" 모델 | 조건을 빈 값으로 둔 모델 | 오디오 cross-attn 레이어를 skip한 off-sync 모델 |
| "강한" 모델 | 조건 c를 넣은 모델 | 전 레이어 사용 full model |
| 결합식 | (1+w) f(c) - w f(empty) | (1+w) v_full - w v_off-sync |
| 목적 | 조건(클래스/텍스트) 충실도 | **오디오-모션 동기화 강화** |
| 추가 모델 학습 | 불필요(공유 가중치) | 불필요(레이어 건너뛰기만, 필자 해석) |
| 비용 | forward 2회 | forward 2회 (off-sync는 일부 레이어 생략) |

- **왜 오디오를 0으로 넣지 않고 레이어를 skip하나?** 슬라이드는 "instead of audio to zero"만 명시하고 이유는 강의에서 설명되지 않았다. (일, 추측) 0 입력은 학습 분포 밖이라 속도 예측이 불안정할 수 있고, skip은 오디오 경로를 깨끗이 제거한다. 확인된 사실은 아님.

### 4.5 정성 결과 (p.23) [37:37]

![Audio Sync Guidance 유무 비교 (p.23)](figures_hi/09_p23_hi.png)

- (슬라이드 이미지) 3열: Full Model / w/o ASG(ASG = Audio Sync Guidance) / w/o Audio Layers. 첫 행 Full Model 라벨 "ω=3" + "well targeted"(빨강 문구, 웃는 이모지), 둘째 행 Full Model **(w=2)**. 나머지 두 열은 우는 이모지. 정지 프레임으로는 열 사이 차이가 거의 안 보인다(영상으로 비교하는 슬라이드).
- (강의) "Audio Sync Guidance(오디오 스킵 가이던스)를 안 쓰면 중간에 움직임이 이상. 오디오 레이어를 아예 안 쓰면 제멋대로 움직인다." [37:37]
- 두 번째 예시("대충 세 번 치는 것 비슷한데"): "얘는 자세히 보시면 가운데 한 번을 공중에서 오다 맙니다. 그리고 오디오를 안 쓴 거는 난리가 났어요" [38:17]. **"공중에서 오다 마는" 쪽이 어느 조건 열인지는 전사에서 불명확하다**(문맥상 w/o ASG 열일 가능성, 추정). "가이던스 없이는 한 번이 공중에서 멈춘다"는 단정은 근거가 약하다.

### 4.6 스스로 점검 - 4절
1. Q: Audio Sync Guidance에서 off-sync 모델은 어떻게 만드나? A: 오디오 cross-attention 레이어를 **skip**(건너뜀). 오디오를 0으로 넣는 것이 아니다 (p.9).
2. Q: v_full=[2,1], v_off=[1,1], w=2일 때 v_tilde? A: 3[2,1] - 2[1,1] = [6-2, 3-2] = [4,1]. 검산: v_full + 2(v_full - v_off) = [2,1]+2[1,0] = [4,1].
3. Q: p.13의 CFG 식에서 w=1이면? A: (1-1)·무조건 + 1·조건부 = 순수 조건부 score. w=0이면 무조건 score.
4. Q: p.14 식 (1-w)u + w u_cond 의 w와, (1+w')u_cond - w'u 의 w'의 관계? A: w = 1 + w', 즉 w' = w - 1.
5. Q: p.23에서 w는 몇인가? A: 첫 행 w=3, 둘째 행 w=2로 샘플마다 다르다.
6. Q: 베이즈로 CFG를 유도하는 핵심 한 줄? A: grad log p(c|z) = grad log p(z|c) - grad log p(z) (p(c)는 z와 무관해 gradient에서 사라짐).

---

## 5. 평가: 기존 지표의 문제와 CycleSync (p.25-28)

### 5.1 기존 지표의 문제 (p.25-26)
- p.25: 결과는 좋은데 "기존 sync 지표가 실제 결과와 맞지 않는다". p.26: "**기존 지표는 그럴듯한 동적 움직임(plausible dynamic motion)을 선호**한다."
- 교수 [39:19~40:39]: 사람이 보고 듣고 평가하면 시간이 많이 들고 주관적이라 수치 지표가 필요. 기존 지표(AV-Align, Relative Sync, Align Sync)로 비교하면 사람은 Syncphony가 낫다는데 지표는 Pyramid Flow가 낫다고 나왔다. **검증 실험**: 오디오와 비디오가 원래 동시 촬영된 실제 영상에서 둘의 시간을 어긋나게 해도 지표가 제대로 반응하지 않았다 -> "이 지표들이 엉망".

### 5.2 CycleSync (p.27-28)
![CycleSync 파이프라인 (p.27)](../textbook/figures/09_p27.png)

- 정의(p.27, 슬라이드): **비디오-to-오디오(V2A) 재구성 과정에 기반한 sync 지표.** 생성 비디오의 움직임이 **원래 오디오의 시간 구조를 복원하기에 충분한 신호**를 담고 있는지 평가.

#### 그림 블록별 해설 (슬라이드 이미지 + 설명)
| 블록 | 그림에서 읽은 것 | 설명 |
|---|---|---|
| Input Audio | 파형(회색) + 아래에 Onset Strength(보라 선), Detected Peaks(빨간 점선) | 원본 오디오에서 **소리 시작 강도(onset)** 를 계산하고 피크 위치를 검출 |
| A2V | 주황 박스 | 평가 대상 audio-to-video 모델 |
| Generated Video | 강아지 프레임 | 생성 결과 |
| Pretrained V2A | 초록 박스 | 이미 학습된 video-to-audio 모델 |
| Recovered Audio | 오른쪽 파형 + 같은 방식의 Detected Peaks | V2A가 영상만 보고 복원한 오디오의 피크 |
| Compare Temporal Peaks | 양방향 화살표 | 두 피크 위치(타이밍)를 비교 |
- 그림 캡션(슬라이드 이미지): "High peak correspondence indicates that the generated video accurately preserves the timing structure of the original audio."
- 절차 [40:39~41:43] (강의):
  1. 입력 오디오 A로 A2V 모델이 비디오 V 생성.
  2. 기존 V2A 모델로 V -> 오디오 A' 재생성("비디오 생성은 어렵지만 비디오로부터 오디오 생성은 쉽다, 기존 모델이 꽤 잘한다").
  3. A와 A'를 비교하되 파형이 아니라 **피크가 나는 위치(타이밍)** 의 일치를 잰다(소리 자체는 달라도 됨).
  - "되돌아온다는 뜻에서 Cycle".
- 왜 이 방식인가(일): 비디오에 소리 타이밍 정보가 충분히 들어 있어야만 V2A가 같은 피크를 복원한다. sync를 **정보량 관점**으로 측정.
- 정확한 점수 계산식(피크 매칭 허용 오차, 정규화 등)은 슬라이드/강의에 **없다(확인 불가)**.

#### 토이 예 (일, 계산식은 필자의 단순 가정)
- 원본 오디오 피크 시각 [0.4, 1.2, 2.0]초. 복원 오디오 피크 [0.4, 1.25, 2.8]초. 허용 오차 0.1초로 매칭하면 0.4 일치, 1.25는 1.2와 0.05 차이로 일치, 2.8은 2.0과 0.8 차이로 불일치 -> 2/3 일치. "타이밍이 맞는 피크의 비율"이 CycleSync의 직관이다. (실제 정의는 논문 참조, 위는 설명용.)

### 5.3 결과 표 (p.28, 슬라이드 이미지에서 확인)
![CycleSync 상관 표 (Table 7)와 모델 순위 표 (Table 8) (p.28)](figures_hi/09_p28_hi.png)

슬라이드 상단 문구: "CycleSync achieves the highest positive correlation with human preference, while prior metrics show weak or negative trends".

**Table 7: Correlation with human ratings**
| 지표 | 사람 평가와의 상관 | 95% CI Lower | 95% CI Upper |
|---|---|---|---|
| CycleSync | **0.486** | 0.053 | 0.919 |
| AV-Align | 0.043 | -0.451 | 0.538 |
| RelSync | -0.623 | -1.011 | -0.236 |
| AlignSync | -0.625 | -1.011 | -0.238 |

**Table 8: Model ranking agreement with human ratings**
| 모델 | Human Score | CycleSync | AV-Align | RelSync | AlignSync |
|---|---|---|---|---|---|
| Pyramid Flow (I2V) | 2.68 | 8.15 | 24.96 | 55.36 | 27.75 |
| Syncphony (Ours) | 4.30 | 22.04 | 21.88 | 50.44 | 25.19 |

- 해석: 표 8에서 **CycleSync만** 사람 선호(Syncphony > Pyramid Flow)와 같은 순위를 낸다. 나머지 세 지표는 Pyramid Flow가 더 높게 나와 순위 불일치. 슬라이드 캡션: "Only CycleSync correctly reflects human preference, ranking Syncphony above Pyramid Flow."
- **교수 발언과 슬라이드의 차이 (정정)**: 교수는 "기존 애들은 상관관계가 하나는 0에 가깝고 하나는 오히려 음의 상관" [41:43]이라 했다. 그러나 **슬라이드 표 7에서 음의 상관은 2개**(RelSync -0.623, AlignSync -0.625)이고 0 근처는 1개(AV-Align 0.043)다. 표 기준 정확한 서술은 "0 근처 1개 + 음의 상관 2개"이다 (슬라이드 이미지 + 정정).
- 주의: CycleSync의 CI(0.053~0.919)가 넓다(표본이 작다는 신호, 일). 하한이 0.053으로 0을 간신히 넘는다. AV-Align의 CI(-0.451~0.538)는 0을 포함하고, RelSync/AlignSync의 CI는 **전부 음수 구간**(상한 -0.236, -0.238)이다.
- 부호 직관 (일): 상관이 **음수**라는 것은 "지표 점수가 높을수록 사람은 오히려 더 나쁘게 평가했다"는 뜻이다. Table 8의 Pyramid Flow가 RelSync 55.36 > 50.44인데 Human 2.68 < 4.30인 것이 이 음의 상관과 같은 현상이다.

### 5.4 결과/결론 (p.29-31)

![정량 결과 Table 1(AVSync15), Table 2(TheGreatestHits) (p.29)](figures_hi/09_p29_hi.png)

#### p.29 표의 열과 행 (슬라이드 이미지에서 읽음)
- 슬라이드 하단 문구: "We achieve high quantitative scores."
- **Table 1: AVSync15 데이터셋.** 열: Input, Model, FID ↓, FVD ↓, IA ↑, IT ↑, CycleSync ↑, User Study (IQ ↑, FC ↑, Sync ↑). Input 열: T+A(텍스트+오디오), I+T(이미지+텍스트), I+T+A.

| 모델 | Input | FID | FVD | IA | IT | CycleSync | User study (IQ / FC / Sync) |
|---|---|---|---|---|---|---|---|
| TempoTokens (Yariv 2023) | T+A | 8.9 | 4187.2 | 27.24 | 27.88 | 13.10 | - |
| Pyramid Flow (Jin 2024a) | I+T | 8.9 | 550.7 | 34.99 | 29.34 | 14.25 | - |
| Pyramid Flow (fine-tuned) | I+T | 8.5 | 294.6 | 36.89 | 30.02 | 12.34 | - |
| AVSyncD (Zhang 2024) | I+T+A | 9.2 | 491.5 | 35.23 | 30.18 | 16.38 | 30 / 18 / 78 (빨간 박스에 일부 가려져 읽기 어려움) |
| **Ours** | I+T+A | **8.5** | **293.1** | **37.02** | **30.23** | **16.48** | **270 / 282 / 222** |
| Groundtruth | - | - | - | 37.06 | 30.18 | 22.15 | - |

- **Table 2: TheGreatestHits 데이터셋.** 열은 Table 1과 같지만 User Study 열은 없음.

| 모델 | Input | FID | FVD | IA | IT | CycleSync |
|---|---|---|---|---|---|---|
| Pyramid Flow (Jin 2024a) | I+T | 6.5 | 350.5 | 13.95 | 18.42 | 7.41 |
| Pyramid Flow (fine-tuned) | I+T | 6.9 | 195.6 | 14.13 | 20.86 | 9.23 |
| AVSyncD (Zhang 2024) | I+T+A | 6.8 | 327.8 | 12.35 | 21.77 | 9.89 |
| **Ours** | I+T+A | 6.7 | 166.2 | 13.83 | 19.64 | **16.18** |
| Groundtruth | - | - | - | 14.68 | 19.47 | 15.99 |

- 핵심 수치(슬라이드 이미지): **Ours의 CycleSync = 16.48 (AVSync15), 16.18 (TheGreatestHits)**. (일부 행은 빨간 박스에 가려져 작은 숫자 오독 가능성이 있다.)
- 읽기 주의 (설명/추정):
  - 열 약어 IA, IT, IQ, FC는 슬라이드에 정의가 없다. IA/IT는 이미지-오디오/이미지-텍스트 정합 점수, IQ는 image quality로 보이나 **확인 불가(추정)**. FC는 불명.
  - 사용자 연구 값은 270+30 = 300, 282+18 = 300, 222+78 = 300으로 AVSyncD와 Ours의 합이 항목마다 300이다. 따라서 Ours 대 AVSyncD의 선호 투표 수일 가능성이 높다 (추정; 슬라이드에 설명 없음).
  - "높은 정량 점수"가 **모든 열에서 1등이라는 뜻은 아니다**: TheGreatestHits에서 FID는 Pyramid Flow(6.5)가, IA는 Pyramid Flow fine-tuned(14.13)가, IT는 AVSyncD(21.77)가 더 높거나 좋다. Ours는 FVD(166.2)와 CycleSync(16.18)에서 가장 좋다. 강의에서 교수는 이 표를 한 줄("저희 거 잘해요")로 넘겼다.
  - CycleSync의 Groundtruth와 비교하면, AVSync15에서는 Ours(16.48)가 GT(22.15)보다 낮고, TheGreatestHits에서는 Ours(16.18)가 GT(15.99)보다 약간 높다.
- 최신 고화질 비디오 모델에도 동일하게 적용된다 [41:43~42:57]. 초기 실험은 연산 절약으로 작은 구형 모델을 써서 저해상도.

![p.30 얼굴 데모 두 프레임](figures_hi/09_p30_hi.png)

- (슬라이드 이미지) p.30: 텍스트 없이 같은 인물(가죽 재킷의 젊은 남성) 두 프레임을 나란히 보여준다. 왼쪽은 입을 거의 다문 상태, 오른쪽은 입을 크게 벌린 상태. 오디오에 따라 입이 열리고 닫히는 **정성 데모로 보인다(추정)**. 슬라이드에 설명 문구가 없고 강의의 해당 발언은 전사가 불분명하므로 의미를 확정할 수 없다.
- **결론(p.31)**: (1) 고품질 오디오 동기 비디오 생성 프레임워크, (2) 학습: **Motion-aware Loss** (고움직임 영역 강조로 타이밍 정확도), (3) 샘플링: **Audio Sync Guidance** (추론 시 오디오 민감도 강화), (4) 평가: **CycleSync**. 교수 요약 [44:00]: 학습 시 loss, 샘플링 시 guidance, 측정 방법.

### 5.5 스스로 점검 - 5절
1. Q: CycleSync의 3단계는? A: A2V로 비디오 생성 -> 사전학습 V2A로 오디오 복원 -> 원본/복원 오디오의 **피크 타이밍** 비교 (p.27).
2. Q: 표 7에서 사람 평가와 음의 상관을 보인 지표는? A: RelSync(-0.623)와 AlignSync(-0.625), 둘 다 CI 전체가 음수. AV-Align(0.043)은 0 근처.
3. Q: 표 8에서 모델 순위가 사람과 일치하는 지표는? A: CycleSync뿐(Syncphony 22.04 > Pyramid Flow 8.15).
4. Q: 음의 상관이란 무슨 뜻인가? A: 지표 점수가 높을수록 사람은 더 낮게 평가하는 경향.
5. Q: Ours의 CycleSync는 AVSync15/TheGreatestHits에서 각각? A: 16.48 / 16.18.

---

## 6. JAM-Flow (p.32-42): 오디오와 모션의 joint generation

### 6.1 개요 (p.33)
![JAM-Flow 개요 (p.33): Flexible Inputs -> Motion & Audio Joint MM-DiT -> Full Outputs](../textbook/figures/09_p33.png)

- JAM-Flow = **J**oint **A**udio-and-**M**otion Flow (녹취 [44:48] "조인트 오디오 엔드 모션").
- p.33: "Flexible inputs -> one joint model -> synchronized speech and motion."
- 구성 [44:48~45:51]: 가운데 모델 하나, 입력으로 모션·오디오·텍스트 중 **일부만** 줘도 된다.
  - 텍스트만 -> 텍스트에 맞는 비디오와 오디오 동시 생성.
  - 오디오만(텍스트 없이) -> 그에 맞는 비디오와 자막(텍스트) 출력.
  - 이런 여러 조합이 가능해서 "flexible".
- 출력: 비디오와 오디오가 싱크가 맞은 채. 교수 평: "입 모양이 엄청 맞지는 않는데 벌리고 닫는 건 잘 맞는다. 더 발전된 버전은 더 잘 맞는다" [44:48].
- Syncphony와의 차이: Syncphony는 오디오=입력, 비디오=출력(한 방향). JAM-Flow는 둘이 **서로 조건이자 출력**. 교수 [37:12]: "멀티모달 생성인데 한 모달리티는 입력, 하나는 출력이면 안 맞는다 -> 그에 맞는 게 다음 논문."

#### 그림 p.33 읽기 (슬라이드 이미지)
| 영역 | 그림에서 읽은 것 | 설명 |
|---|---|---|
| 왼쪽 Flexible Inputs | 열 3개 Ref. Motion / Ref. Audio / Text. 행마다 초록 체크/빨간 X 조합: (X, X, V), (X, V, X), (V, X, X), ..., (X, V, V), (V, X, V) | 입력 **조합 표**. 어느 모달리티를 주고 어느 것을 비울지 자유. 모든 행이 가운데 같은 모델로 들어감(곡선 화살표) |
| 가운데 Motion & Audio Joint MM-DiT | 위에 LivePortrait Decoder(왼쪽, 모션)와 Vocos Decoder(오른쪽, 오디오). 파랑 블록 열 = Motion DiT, 주황 블록 열 = Audio DiT. 아래쪽 몇 층은 파랑-주황 사이가 작은 막대로 연결(joint) | 하나의 모델이 두 갈래(모션/오디오) 스트림을 처리. 일부 층만 연결 = selective fusion(6.3). 맨 아래에 입력 토큰: 노이즈 회색 토큰, 마스크(검정) 토큰, 텍스트 "It's finding your own voice" |
| 오른쪽 Full Outputs | 얼굴 프레임 5장 + 아래에 mel-spectrogram(초록-파랑 이미지) x 3명 | 출력 = 입 모션이 반영된 얼굴 프레임 + 오디오(mel). 둘이 동기화 |

### 6.2 MM-DiT (p.34)
![MM-DiT (text-to-image) (p.34)](../textbook/figures/09_p34.png)

- 원래 **text-to-image**용 아키텍처 [45:51]. 왼쪽은 텍스트 임베딩, 오른쪽은 이미지 임베딩, 구조가 거의 같다.
- 핵심: 지금까지 조건에는 cross-attention을 쓴다고 했지만 여기서는 **셀프 어텐션으로 모든 것을 처리** [47:03]. 각 모달리티 토큰이 modulation + linear를 거쳐 만든 Q,K,V를 합쳐 하나의 self-attention을 수행 -> 텍스트와 이미지 토큰이 서로를 참조하며 업데이트. 레이어 후 모달리티별로 분리해 각 stream으로 보내고, 이를 반복한다.
- T2I에서는 텍스트=항상 입력, 이미지=항상 출력이었다.
- cross-attention vs joint attention (일): cross-attn은 Q=생성, K/V=조건으로 정보가 **한 방향**. joint attention은 시퀀스를 concat해 **양방향**으로 흐른다. 두 모달리티가 모두 생성 대상일 때 자연스럽다.

#### p.34 블록별 해설 (슬라이드 이미지 + 설명)
| 번호 | 블록 | 그림 내용 | 역할 (설명) |
|---|---|---|---|
| 1 | t (noise level token) | 맨 위 박스, 양쪽 modulation으로 선이 내려감 | 노이즈 수준(시간) 정보. modulation(스케일/시프트류)으로 각 층에 주입 (일: adaLN류) |
| 2 | text embeddings / image embeddings | 두 입력 박스 | 두 모달리티 각각의 토큰 |
| 3 | modulation -> linear | 각 stream 별로 | 각 모달리티 **전용 가중치**로 토큰을 Q/K/V 공간으로 보냄 |
| 4 | 이어붙인 시퀀스 | 두 출력이 하나의 긴 회색 막대로 합쳐짐 | 두 모달리티 토큰을 concat |
| 5 | Joint Attention (Q K V) | 가운데 분홍 박스 | concat된 전체에 대해 하나의 self-attention. 모든 토큰이 서로를 봄 |
| 6 | 분리 -> linear -> modulation -> MLP | 다시 두 갈래 | 각 stream별 전용 층으로 후처리 |
| 7 | Repeat d times | 파란 점선 | 블록을 d번 반복 |
- shape: 슬라이드에 **없음(not shown)**.

### 6.3 오디오-모션용 MM-DiT (p.35-38): 구조 전체

![MM-DiT for audio and video (p.35, 130dpi). 왼쪽: Selective Fusion, 가운데: attention mask와 블록, 오른쪽: Aligned RoPE와 추론 흐름](figures_hi/09_p35_hi.png)

p.35 그림: Motion DiT(왼쪽, 파랑)와 Audio DiT(오른쪽, 주황)가 아래에서 **Joint Branch (N/2 x)** 를 공유한 뒤 위의 **Motion Branch / Audio Branch (N/2 x)** 로 갈라져 각각 Final Layer -> Predicted Flow. 입력 토큰: 모션 쪽은 e_t^mouth(노이즈 낀 입 표정 임베딩), e~^masked, e^rest; 오디오 쪽은 a_t(노이즈 낀 mel), a~^masked, c^text("Hello, world").

#### 6.3.1 아래에서 위로: 블록별 해설 (왼쪽 Selective Fusion 그림)
| 번호 | 블록 | 그림에서 읽은 것 | 역할 (설명) | shape |
|---|---|---|---|---|
| 1 | Motion DiT 입력 3줄 | e_t^mouth (회색 노이즈 토큰), e~^masked (흰색 보이는 토큰 + 검정 마스크 토큰), e^rest (점 패턴 토큰, 점선 박스) | 윗줄: 지금 denoise할 입 표정 임베딩(노이즈). 가운데줄: 일부는 **보이는 조건**, 일부는 **마스크(생성 대상)**. 아랫줄: 입 이외 나머지 keypoint 정보(rest) | not shown |
| 2 | Audio DiT 입력 3줄 | a_t (노이즈 mel), a~^masked (mel 일부 보임 + 검정 마스크), c^text "Hello, world" | 윗줄: denoise할 mel. 가운데줄: 보이는 오디오 일부(조건) + 마스크. 아랫줄: 텍스트 | not shown (d_mel 등은 p.39 식에서만 등장) |
| 3 | Joint Branch (N/2 x) | 파랑->주황 그라데이션 큰 박스, 두 DiT가 **하나로 합쳐짐** | 이 층들에서는 모션 토큰과 오디오 토큰이 **joint attention**으로 서로를 본다 | not shown |
| 4 | Motion Branch (N/2 x) / Audio Branch (N/2 x) | 위쪽에서 파랑 박스와 주황 박스로 **갈라짐** | 이 층들에서는 각 모달리티가 자기 전용 attention만 사용(모달리티 고유 특성 보존) | not shown |
| 5 | Final Layer | 분홍 박스 2개 | 각 branch 출력을 flow(속도) 차원으로 변환 | not shown |
| 6 | Predicted Flow | 파랑/주황 박스 | 각 모달리티의 예측 velocity | not shown |
| 7 | L_motion, L_audio | 위의 m_e (.) e_1, m_a (.) a_1 토큰 줄에서 화살표 | 마스크 m을 곱한 위치에서만 loss (6.4절) | not shown |

#### 6.3.2 가운데 그림: 블록 내부와 attention mask
- 가운데 큰 둥근 박스(점선으로 Joint Branch와 연결): 아래에서 위로 Motion branch / Audio branch -> Modulation(2) -> **Joint Attention (Q K V, 초록)** -> Modulation(2) -> MLP(2). 즉 MM-DiT 블록(6.2) 구조를 오디오-모션에 적용한 것.
- 그 위의 두 정사각 행렬: **Motion attention mask**(파랑 띠), **Audio attention mask**(주황 면). 축 라벨 e(모션), a(오디오). 모션 마스크는 **대각선 띠 형태**, 오디오 마스크는 **대부분 채워진 넓은 형태**(slide 이미지 읽기) -> 6.3.5에서 설명.
- 아래 "Training <- / Inference ->" 화살표: 같은 모델을 학습 모드/추론 모드로 쓴다는 표시(일: 입력 마스킹 패턴이 다름).

#### 6.3.3 오른쪽 그림: 추론 시 흐름 (Aligned RoPE 쪽)
| 번호 | 블록 | 그림에서 읽은 것 | 역할 |
|---|---|---|---|
| 1 | 입력 | 모션 토큰 줄(회색 노이즈 + 마스크 + 보이는 흰 토큰) 아래 "(Optional) ref." 점선 박스(참조 모션 토큰), 오디오 토큰 줄 아래 "Hi. / How are you?" 텍스트 | 텍스트가 오디오 구간과 대응. 참조(ref)는 선택 입력 |
| 2 | Motion & Audio Joint MM-DiT | 가운데 큰 박스, 순환 화살표(반복 = denoising 루프) | 두 스트림을 함께 반복 denoising |
| 3 | Predicted Flow x2 | 파랑/주황 | 각 모달리티 예측 |
| 4 | **throw away** | 왼쪽 모션 토큰 줄 중 점선 빨간 박스로 표시된 부분 | 출력 중 **조건으로만 쓰이고 버려지는 토큰**(참조 부분). 최종 결과에는 쓰지 않음 (그림 읽기 기반) |
| 5 | LivePortrait Decoder | 위쪽 얼굴 프레임 3장 | 생성된 모션(keypoint)을 얼굴 영상으로 렌더링(6.5) |
| 6 | Vocos Decoder | 위쪽 파형 | 생성된 mel을 음성 파형으로 |

#### 6.3.4 데이터 흐름 (번호, 추론)
1. 사용자가 일부 입력만 준다(예: 텍스트만, 또는 오디오만). 주지 않은 구간은 노이즈/마스크 토큰으로 채운다.
2. 모션 토큰열(입 keypoint 표현)과 오디오 토큰열(mel)이 각각 Motion DiT/Audio DiT 입력 층을 통과한다.
3. **Joint Branch(N/2 층)**: 두 토큰열을 concat하여 joint attention. 시간 대응은 Aligned RoPE + asymmetric mask가 보장.
4. **갈라진 N/2 층**: 모션은 Motion Branch, 오디오는 Audio Branch로 따로 처리.
5. Final Layer -> Predicted Flow(속도). 이를 적분하며 denoising을 반복.
6. 완성된 모션 토큰 -> LivePortrait Decoder -> 얼굴 영상. 완성된 mel -> Vocos -> 음성. 조건용 토큰은 버린다("throw away").

#### 6.3.5 ASCII 보조 도표 (설명용, 슬라이드 p.35 구조의 단순화)
```
 [motion tokens e_t^mouth + e~^masked + e^rest]      [audio tokens a_t + a~^masked + c^text]
                 │ Motion DiT                                │ Audio DiT
                 ▼                                           ▼
        ┌───────────────── Joint Branch (N/2 layers) ─────────────────┐
        │  Modulation → JOINT ATTENTION (Q,K,V of both, Aligned RoPE,  │
        │  asymmetric masks) → Modulation → MLP   (모달리티별 가중치)   │
        └──────────────────────────────────────────────────────────────┘
                 │ (split)                                   │
        Motion Branch (N/2 layers)                  Audio Branch (N/2 layers)
                 ▼                                           ▼
        Final Layer → Predicted Flow                Final Layer → Predicted Flow
                 │  (L_motion on masked)                     │  (L_audio on masked)
                 ▼                                           ▼
        LivePortrait Decoder (video)                  Vocos Decoder (waveform)
```
(층 순서 "joint가 아래, 분리가 위"는 p.35 그림에서 읽은 것. 두 DiT에서 각 층이 어떤 weight를 공유하는지는 슬라이드에 없음, not shown.)

**(1) Selective Fusion (p.36)**: "Half the layers share joint attention; the rest preserve modality-specific strength." 교수 [48:00~49:06]: 레이어 중 **반은 joint attention**, 나머지는 각 모달리티 전용 attention.

![Selective fusion (p.36)](../textbook/figures/09_p36.png)

- 왜: 슬라이드 문구는 "모달리티 고유 강점을 보존". (일) 전부 섞으면 오디오의 음향 모델링/모션의 시각 모델링 특성이 희석될 수 있고, 단일 모달 사전학습 가중치에서 시작하기 쉽다.

**(2) Aligned RoPE (p.37)**: "Temporal positions are normalized so audio and motion tokens align across sequence lengths." [49:06]

![Aligned RoPE (p.37)](../textbook/figures/09_p37.png)

- 원래 MM-DiT는 위치 임베딩에 신경을 안 썼으나 여기서는 모션과 오디오가 **시간적으로 일치하는 위치끼리 같은 위치**를 갖게 RoPE를 맞춘다(Syncphony와 같은 철학).
- 난점: 두 모달리티의 **토큰 수(시퀀스 길이)가 다르다**. 그래서 단순 인덱스 공유 대신 시간 위치를 **정규화**한다.
- **산술 예 (일, 정규화 방식은 전형적 가정)**: 5초 클립, 모션 25 fps -> 125 토큰, 오디오 mel 100 frame/s(hop 441, 44.1kHz 가정) -> 500 토큰. 위치 p = (index + 0.5)/길이로 [0,1)에 매핑하면 모션 토큰 62번 -> 62.5/125 = 0.5, 오디오 토큰 249번 -> 249.5/500 = 0.499. 모션 25번(1초) -> 25.5/125 = 0.204, 오디오 100번 -> 100.5/500 = 0.201. 길이가 125 vs 500으로 달라도 같은 시간 위치가 거의 같은 값을 받는다.
- 이것이 p.37의 "normalized"의 정확한 수식인지는 슬라이드에 수식이 없어 **확인 불가**. 개념(시간 정규화로 길이가 달라도 정렬)만 확정.
- Syncphony와의 비교: Syncphony는 오디오 chunk를 비디오 프레임 간격에 맞춰 **자른 뒤 같은 정수 위치**를 쓰고, JAM-Flow는 길이 자체가 다른 시퀀스를 **정규화한 시간 위치**로 맞춘다 (일, 비교 설명).

**(3) Asymmetric Masks (p.38)**: "Motion attends locally while audio keeps global context, stabilizing synchronized generation."

![Asymmetric masks (p.38)](../textbook/figures/09_p38.png)

- 교수 [50:00~54:06]: attention 행렬에서 **칠해진(허용된) 영역만** 가중치를 계산하고 나머지는 계산하지 않는다 -> attention 영역을 강제. 오디오 초반부는 모션 초반부만, 후반부는 후반부만 보게 하고, 모션의 초반부는 오디오의 초반부를 보게 한다. **RoPE보다 훨씬 강력**하게 "거기만 보라"는 효과 [51:58]. "RoPE를 씀과 동시에 attention mask도 써서 싱크가 잘 맞도록 강제."
- **비대칭**: 두 mask 모양이 다르다 [52:39].
  - 모션 mask: **로컬** - 시간상 가까운 이웃 프레임만 어텐션.
  - 오디오 mask: **글로벌 컨텍스트** 유지.
  - 이유 [52:39]: "비디오는 이웃하는 애들끼리만 비슷하면 되는데, 오디오는 텍스트와 맞춰 보면 예를 들어 'Hi, how are you'에서 이 단어들이 오디오 어디에 들어갈지 알 수 없다. 그래서 오디오 안에서는 서로 다 섞으면서 최대한 유연하게 처리하라고 글로벌 컨텍스트를 열어둔다."
- 녹취 주의: 51:20~52:00 구간은 교수가 마스크 설명을 읽다 "잘못 읽었어요, 죄송합니다"라고 정정하는 등 전사가 혼란스럽다. 확정 가능한 것은 위의 모션=로컬, 오디오=글로벌, 시간 대응 구간끼리 보게 강제. p.35 그림상 모션 마스크는 대각선 띠, 오디오 마스크는 더 넓게 채워진 형태.

**토이 마스크 예 (일, 설명용)**: 모션 8토큰, 오디오 8토큰이 시간 정렬되어 있고 이웃 반경 r = 1.
- 모션 토큰 i=3의 허용 키: 같은 모션 {2,3,4} + 시간 대응 오디오 {2,3,4} = 6개.
- 오디오 토큰 j=3의 허용 키: **모든** 오디오 8개(global) + 시간 대응 모션 {2,3,4} = 11개.
- full attention이면 둘 다 16개를 본다. 모션이 더 강하게 제한되는 "비대칭"을 보여주는 예.
- (경계 처리) 모션 토큰 i=0이면 이웃 {-1,0,1} 중 유효한 {0,1}만 -> 같은 모션 2 + 대응 오디오 2 = 4개 (일).

### 6.4 Loss: inpainting (p.39)
![Jamflow 손실 (p.39)](../textbook/figures/09_p39.png)

**식 (슬라이드에서 확인)**: L = L_audio + L_motion
- L_motion = E_{e_0^mouth, e_1^mouth, t} [ || v_theta(e_t^mouth, t; f^audio, e~^masked, e^rest) - (e_1^mouth - e_0^mouth) ||^2 ]
- L_audio = E_{t, a_0, a_1} [ || v_theta(a_t, t; f^motion, a~^masked, c^text) - (a_1 - a_0) ||^2 ]
- 표기: expression embedding e^mouth, mel-spectrogram a_mel in R^{T_mel x d_mel}. 속도 목표 (e_1 - e_0), (a_1 - a_0)는 flow matching 직선 경로의 속도(일).
- 그림 상단: m_e (.) e_1 과 m_a (.) a_1 - **마스크 m**을 곱해 일부 위치에만 loss. 교수 [54:13]: 두 모달리티를 생성하도록 loss를 걸되 **항상 전부 생성하는 것은 아니다**. 입력에서 일부 오디오·모션 구간을 마스킹(안 보이게)하고 보이는 부분은 **조건**, 안 보이는 부분만 생성 대상. loss도 **마스크된 위치에만** flow matching을 건다 [54:13~56:25]. "애초에 토큰이 보이는 애들은 denoising 할 필요가 없고 마스크된 애들만 잘하면 된다."
- **왜 inpainting 형태인가**: 한 가지 학습 방식으로 입력 조합이 달라져도(오디오만/모션만/텍스트만) 같은 모델이 처리한다(6.1 flexible). 보이는 부분 = 조건. (일, 교수 설명의 논리적 귀결)
- **토이 숫자 예 (일)**: 오디오 mel 토큰 10개, 모션 토큰 10개. 학습 샘플에서 오디오 토큰 4개(idx 3~6)와 모션 토큰 전부가 마스크(생성 대상)라 하자. 마스크 토큰의 속도 오차 제곱 평균이 오디오 0.04, 모션 0.09라면 L_audio = 0.04, L_motion = 0.09, L = 0.13. 오디오의 보이는 6개 토큰은 loss에 들어가지 않고 조건으로만 쓰인다. "오디오 전부 마스크 + 모션 전부 보임"이면 L_audio만 활성화(모션 -> 오디오), 반대면 L_motion만(오디오 -> 모션), 둘 다 마스크면 완전 joint 생성.
- 마스킹 패턴과 과업의 대응표 (일):

| 마스크 패턴 | 조건(보이는 것) | 생성 | 과업 이름 |
|---|---|---|---|
| 오디오 전부 마스크, 모션 보임 | 모션 (+텍스트) | 오디오 | 모션 -> 음성 |
| 모션 전부 마스크, 오디오 보임 | 오디오 (+텍스트) | 모션 | 음성 -> 입 모션 (Syncphony류 방향) |
| 둘 다 마스크, 텍스트만 | 텍스트 | 오디오+모션 | 텍스트 -> 동기화된 음성+영상 |
| 일부 구간만 마스크 | 주변 구간 | 가려진 구간 | 구간 inpainting |

### 6.5 표현 선택: 왜 비디오가 아니라 keypoint인가 (p.40-42)
![Compact motion representation (p.40): LivePortrait류 렌더러와 4/21 keypoint](../textbook/figures/09_p40.png)

- **오디오 표현**: **mel-spectrogram** - 교수 [56:25~57:21]: "소리의 높낮이에 따라 강도를 보여주는, 오디오 시각화에 많이 쓰는 그것." 학습 오디오를 mel-spectrogram으로 만들어 두고 이를 denoising/flow matching으로 **생성**하며, 다시 오디오로 바꾸는 건 간단("inverse Fourier transform 같은 것"). p.35 그림 우측에 **Vocos Decoder** 표기: 생성된 mel -> Vocos(vocoder) -> 파형 [1:00:05 "오코스 디코더"].
  - (일) mel 시퀀스 길이: 프레임/초 = sr/hop. 44.1kHz, hop 441 -> 100/s, hop 512 -> 약 86.13/s. 3초 클립이면 각각 300, ~258 프레임. 슬라이드의 d_mel은 mel bin 수(보통 80, 일).
- **모션 표현**: 교수 [57:21~1:00:05]: 모션은 사실 **비디오가 아니라 keypoint**를 쓴다. keypoint만 있으면 비디오가 나오는 **별도의 기존 아키텍처**를 사용: 외형(appearance) 인코더 + keypoint 인코더. 윗사람의 외형에 아랫사람의 keypoint를 합치면 윗사람이 아랫사람의 표정·움직임을 따라 한다. 이 pretrained 렌더러(p.35의 **LivePortrait Decoder**, 교수는 "라이브 포트레이트 네트워크"로 언급, 논문 이름은 기억 못함)를 가져다 쓴다.
  - **입 모양이 중요하므로 전체 keypoint(21개) 중 입에 해당하는 4개만 사용** (p.40 "Only 4 of 21 keypoints control the mouth"). 교수: "처음에 보여드린 건 비디오지만 아키텍처에는 비디오가 안 들어간다. keypoint만 들어 있다." [1:00:05]
  - 왜(일): 비디오 픽셀/latent 대신 저차원 keypoint 시퀀스를 모델링하면 시퀀스가 작아 오디오와 joint 학습이 효율적이고, 오디오와 대응이 강한 입 영역에 집중한다. 숫자 감각(3D 좌표 가정): 입 4 keypoint x 3 = 12차원/프레임 vs 비디오 VAE latent는 프레임당 수천 원소 이상.

#### p.40 렌더러 그림 블록별 해설 (슬라이드 이미지 + 설명)
| 번호 | 블록 | 그림에서 읽은 것 | 역할 (설명) |
|---|---|---|---|
| 1 | I_src, I_tgt | 위: 소스 얼굴(웃는 여자), 아래: 타깃 얼굴(소년) | I_src = **외형을 제공**, I_tgt = **움직임/표정을 제공** |
| 2 | Appearance Encoder (E_a) | 파랑 박스 -> App. Feat (app) 초록 직육면체 | 소스 이미지의 **외형 특징**(신원, 질감) 추출 |
| 3 | Motion Encoder (E_m) | 주황 박스 -> kp_src (X_src), kp_tgt (X_tgt) 점 그림 | 소스/타깃 각각에서 **keypoint** 추출 |
| 4 | (Optional) Generated keypoints | 아래 박스 -> kp_tgt 쪽으로 화살표 | 타깃 이미지 대신 **생성된 keypoint**를 넣을 수 있다. **JAM-Flow가 생성한 모션이 여기에 들어간다**(강의: 영상 대신 keypoint만 모델에 들어감과 대응, 필자 연결) |
| 5 | Warping Module | 분홍 박스 | 외형 특징을 src keypoint -> tgt keypoint 방향으로 **변형(warp)** |
| 6 | Spade Decoder | 회색 사다리꼴 | warp된 특징을 이미지로 복원 -> Decoded 얼굴 |
| 7 | 오른쪽: Original / 21 keypoints / Selected 4 keypoints | 얼굴에 점 21개, 그중 입 주변 4개 선택(색: Near~Far) | 입 제어에 4개만 사용 |
- shape는 슬라이드에 없음(not shown). 교수는 이 렌더러 논문 이름을 기억 못해 세부를 생략했다 [~58:49].

- **전체 흐름** (p.35 오른쪽 그림, p.41): 텍스트/오디오/모션 입력(일부 mask) -> Motion & Audio Joint MM-DiT -> 모션 keypoint 시퀀스 + mel -> LivePortrait Decoder / Vocos Decoder -> 동기화된 비디오 + 음성. (p.35의 "throw away"는 조건으로만 쓰이고 출력에서 버려지는 부분, "(Optional) ref."는 선택적 참조 이미지. 그림 읽기 기반.)
- **결과** [1:00:59~1:01:54]: 음성-영상 매칭(p.41 "Jamflow matches speech to video"). 교수 시연: 원본 영상을 일본어·스페인어 발화로 바꾸는 립싱크 예시("요즘 기술이 여기까지 발전"). 인물 관련 발언은 전사가 불분명.

#### p.42 데모 슬라이드 (슬라이드 이미지)
![p.42 더빙 데모](figures_hi/09_p42_hi.png)

- p.42: 책장이 있는 방의 인물 영상 한 장면. 상단 라벨 "ENGLISH"와 "Dubbed with Familiar Alpha - thefamiliarlab.com", 아래 자막 "Facebook,". 즉 **영어로 더빙(번역된 음성에 입 모양을 맞춘) 영상 데모**의 한 프레임이다.
- 주의: 이 라벨은 **다른 회사(Familiar Alpha)의 더빙 서비스 표기**이며, 슬라이드에서 이것이 JAM-Flow의 결과인지, 비교/동기 부여용 외부 사례인지는 명시되어 있지 않다(추정: 립싱크 더빙 응용의 예시). 강의 전사의 해당 부분도 불분명하므로 단정하지 않는다.

### 6.6 흔한 헷갈림
| 헷갈림 | 정리 |
|---|---|
| "JAM-Flow의 모션은 비디오 latent?" | 아니오. 입 keypoint(21개 중 4개)이고, 비디오는 LivePortrait 렌더러가 만든다. 아키텍처 입력에 비디오 픽셀이 없다 [1:00:05]. |
| "MM-DiT는 cross-attention?" | 아니오. 두 토큰열을 concat한 **joint(self) attention**이다 [47:03]. |
| "selective fusion은 층을 일부 섞는 것?" | 층의 절반(N/2)이 joint attention, 나머지 N/2는 모달리티 전용 branch (p.35-36). |
| "마스크는 둘 다 같은 모양?" | 아니오. 모션=로컬(대각선 띠), 오디오=글로벌(넓게 채움). |
| "loss는 모든 토큰에?" | 아니오. 마스크된(생성 대상) 위치에만 (p.39). |

### 6.7 스스로 점검 - 6절
1. Q: JAM-Flow의 입력이 text만 있는 경우 출력은? A: 텍스트에 맞는 **오디오와 모션(비디오)을 동시에 생성** [44:48].
2. Q: selective fusion에서 joint attention을 쓰는 층의 비율은? A: 절반(N/2 층, 나머지 N/2는 모달리티별 branch) (p.35-36).
3. Q: 오디오 mask가 글로벌인 이유는? A: 텍스트의 단어가 오디오의 어디에 들어갈지 미리 알 수 없어, 오디오 내부는 자유롭게 섞이게 하기 위해 [52:39].
4. Q: 길이 125 vs 500 토큰의 시간 정렬 예에서 모션 25번 토큰과 대응하는 오디오 토큰 번호(위치 정규화 가정)? A: 25.5/125 = 0.204 -> 오디오 100번(100.5/500 = 0.201)이 가장 가깝다.
5. Q: 입 모션만 쓰는 이유와 개수? A: 입 모양이 중요하므로 21개 중 4개 keypoint만 사용 (p.40).
6. Q: L = L_audio + L_motion에서 loss가 걸리는 위치? A: 마스크된 토큰에만 [54:13~56:25].

---

## 7. 핵심 비교표

### 7.1 Syncphony vs JAM-Flow
| 항목 | Syncphony (p.2-31) | JAM-Flow (p.32-42) |
|---|---|---|
| 과업 | Audio(+text) -> Video (조건 생성) | Audio와 Motion **동시** 생성 (joint) |
| 오디오 역할 | 입력(조건)만 | 입력도 출력도 가능 (flexible) |
| 조건 주입 | 오디오: **cross-attention**(Q=video, K/V=audio), 후반 레이어 | **joint self-attention**(MM-DiT), 레이어 절반 selective fusion |
| 시간 정렬 | RoPE: **같은 시간 = 같은 위치** | **Aligned RoPE**(시간 정규화) + **asymmetric masks** |
| 학습 loss | flow matching + **Motion-aware Loss** | **inpainting** flow matching (L_audio + L_motion) |
| 추론 기법 | **Audio Sync Guidance** | (강의에 별도 가이던스 언급 없음) |
| 평가 | CycleSync | (강의에서 지표 언급 없음) |
| 표현 | 비디오 latent | 오디오 = mel, 모션 = 입 keypoint 4/21 |
| 백본 | 사전학습 비디오 DiT (앞 레이어 freeze) | MM-DiT (Motion DiT + Audio DiT) |
| 장기 비디오 | autoregressive 이어 생성 | (강의 언급 없음) |

### 7.2 시간 정렬 장치
| 장치 | 어디서 | 강제 강도 | 메커니즘 |
|---|---|---|---|
| Time-aligned RoPE | Syncphony | 부드러움(유사도 최대화) | 같은 시간 -> 같은 회전각 -> q.k 최대 |
| Aligned RoPE | JAM-Flow | 부드러움 | 시퀀스 길이가 달라도 시간 정규화 |
| Asymmetric attention masks | JAM-Flow | **하드**(RoPE보다 강력) | 시간 대응 구간 밖은 attention 계산 자체를 안 함 |

### 7.3 가이던스 3종
| | 가이던스 신호 | 추가 모델 |
|---|---|---|
| Classifier guidance | 별도 classifier의 gradient | 필요 |
| Classifier-free guidance | cond - uncond 모델 출력 차 | 불필요(공유 가중치) |
| Audio Sync Guidance | full - audio-skip(off-sync) 출력 차 | 불필요 |

### 7.4 w 표기 한눈에 (일, 4.4.3 요약)
| 슬라이드 | 식 | w 의미 | "가이던스 없음" 값 |
|---|---|---|---|
| p.13 (score CFG) | (1-w) grad log p(x) + w grad log p(x\|y) | 조건부 비중 | w = 1 |
| p.14 (flow CFG) | (1-w) u(x) + w u(x\|y) | 조건부 비중 | w = 1 |
| p.9 (Audio Sync Guidance) | (1+w) v_full - w v_off | 추가 외삽량 | w = 0 |
| p.22 (CFG, epsilon) | (1+w) eps(z,c) - w eps(z) | 추가 외삽량 | w = 0 |
| 변환 | p.9/p.22의 w = p.13/p.14의 w - 1 | | |

### 7.5 기존 지표 vs CycleSync
| | 기존(AV-Align, RelSync, AlignSync) | CycleSync |
|---|---|---|
| 성향 | 그럴듯한 동적 움직임 선호 (p.26) | 비디오에 오디오 시간구조 단서가 있는가 |
| 방식 | (슬라이드·강의에 상세 없음) | A2V -> V2A -> 피크 타이밍 비교 |
| 사람 선호와의 상관 (p.28) | 0.043 (0 근처) / -0.623 / -0.625 (음의 상관 2개) | **0.486** |
| 모델 순위 일치(표 8) | 불일치 (Pyramid Flow가 더 높음) | 일치 (Syncphony 22.04 > 8.15) |

---

## 8. 교수 강조점 (강의에서 확인되는 것만)

- "**여기가 진짜 중요한 건데**" - classifier guidance / classifier-free guidance 복습 대목 [29:24]. Audio Sync Guidance 이해에 필수. 슬라이드 정식은 p.13(score matching용 CFG)과 p.14(flow matching용 CFG)이다.
- "이해하는 데 노력이 필요한" Audio Sync Guidance [26:54]. 교수 자기평가 "속도는 괜찮았지만 이해는 안 괜찮으시네요" [36:44].
- "RoPE는 **알아두면 좋다**" [11:09] (수식 유도는 생략, 개념: 벡터를 위치에 따라 돌린다 / concat과 효과 같고 학습이 더 잘 됨).
- RoPE 정렬: "같은 시간의 비디오·오디오 토큰은 똑같은 회전" [12:49~14:05], "하지 않으면 생성된 비디오가 오디오에 잘 맞지 않더라" [14:05].
- Motion-aware Loss: "원래 항이 왜 필요하죠?" -> 움직임이 없으면 추가 항이 0 [26:00]. 소리 큼 != 움직임 큼의 정정 [17:35].
- 과업 이름을 정확히 읽는 습관: 무엇이 입력이고 출력인지 [01:06].
- "중요하지 않다"고 한 것(우선순위 낮음): 텍스트=전 레이어/오디오=후반 레이어 [06:01], w 정의에 따른 식 표기 차이 [35:23], 렌더러 논문 이름 [~58:49].
- 명시적인 "시험에 나온다/꼭 외워라" 발언은 녹취에서 확인되지 않음. 수업 전 퀴즈 2가 실시됨(끝인사 [1:01:54])이나 녹음에 퀴즈 내용은 없음.

---

## 9. 자주 틀릴 만한 지점 (일, 개념 정리)

1. **off-sync는 오디오를 0으로 넣은 것이 아니다**: 오디오 cross-attention 레이어를 skip (p.9).
2. **Motion-aware Loss의 가중은 GT 프레임 latent 차이**로 계산한다. 예측이 아닌 정답 (p.8 "difference of ground truth frame latents").
3. **CFG의 w**: p.13-14는 (1-w)/w, p.9/p.22는 (1+w)/-w. w 정의 차이일 뿐 같은 것이고 **w_(1+w형) = w_(비율형) - 1** [35:23 + 일 유도].
4. **p.23의 w는 하나가 아니다**: 첫 예시 w=3, 둘째 예시 w=2 (슬라이드 이미지).
5. **MM-DiT는 cross-attention이 아니라 joint (self-)attention** [47:03].
6. **JAM-Flow의 모션은 keypoint -> 렌더링**: 아키텍처 입력에 비디오가 없다 [1:00:05]. 입은 21개 중 4개 keypoint.
7. **오디오는 mel-spectrogram으로 생성**하고 vocoder(Vocos)로 파형 복원 [57:21].
8. Syncphony에서 **시간 해상도 차이**는 RoPE가 아니라 data loader/인코더가 구간을 맞추고, 표현 공간 차이는 linear(projector)가 맞춘다 [20:28~22:29].
9. **기존 sync 지표의 음의 상관은 2개**(RelSync, AlignSync)다. 교수의 "하나는 0, 하나는 음" 발언과 슬라이드가 다르다.
10. **"높은 정량 점수"는 전 열 1등이 아니다** (p.29, TheGreatestHits에서 FID/IA/IT는 다른 모델이 우위).

---

## 10. 용어 정리

| 용어 | 정의 |
|---|---|
| A2V / Audio-to-Video | 오디오(+텍스트) 조건으로 시간 동기화된 비디오 생성 |
| V2A | 비디오로부터 오디오 생성 (CycleSync가 재구성에 사용) |
| Sync(동기화) | 오디오 사건(시작/끝/피크)과 영상 속 움직임의 시점 일치 |
| Cross-attention | Q=생성 대상, K/V=조건 (한 방향) |
| Joint attention | 두 모달리티 토큰을 이어 붙여 한 번에 self-attention (양방향) |
| RoPE | Rotary Positional Embedding. 위치에 따라 feature 벡터를 회전 |
| Aligned RoPE | 오디오/모션 토큰의 시간 위치를 정규화해 길이가 달라도 정렬 (JAM-Flow) |
| Motion-aware Loss | 인접 GT 프레임 latent 차이로 가중하는 추가 flow matching 항 |
| Audio Sync Guidance (ASG) | full 모델과 오디오 레이어 skip 모델의 속도 선형결합 |
| Classifier guidance | 별도 분류기의 gradient로 생성 방향 유도 |
| Classifier-free guidance | 조건/무조건 모델 출력의 선형결합 (암묵적 분류기) |
| Score | log 확률밀도의 x에 대한 gradient (grad_x log p) |
| Gaussian path | p.14가 가정하는, 가우시안 확률경로로 학습된 flow matching 속도장 |
| CycleSync | V2A 재구성의 피크 타이밍으로 측정하는 sync 지표 |
| MM-DiT | 텍스트-이미지용 multimodal diffusion transformer, joint attention |
| Selective Fusion | 레이어 절반만 joint attention, 나머지는 모달리티 전용 |
| Asymmetric masks | 모션=local, 오디오=global attention 마스크 |
| Inpainting loss | 마스크된 토큰에만 flow matching loss, 보이는 토큰은 조건 |
| Mel-spectrogram | 시간 x mel 주파수 bin의 소리 세기 표현. 생성 후 vocoder로 복원 |
| Vocos / LivePortrait | 슬라이드 p.35의 오디오 디코더(vocoder) / keypoint->얼굴 비디오 렌더러 |
| Keypoint | 얼굴 랜드마크 좌표. 21개 중 입 4개 사용 (p.40) |
| Velocity | flow matching에서 학습되는 벡터장 (u_t, v_theta) |

---

## 이 덱의 요약과 시험 포인트 (강의/슬라이드에서 지지되는 것만)

> 강의에서 "시험에 나온다"고 명시한 발언은 확인되지 않았다. 아래는 교수가 강조했거나 슬라이드가 명시한 핵심이며, 출제 예측이 아니다.

1. **기존 A2V의 두 한계**: (a) magnitude 기반 - 소리 크기 != 움직임(책상 치기: 멈추는 순간에 소리); (b) audio-to-text projection - 텍스트와 비디오는 시간축 비공유라 간접적. 1-to-1 대응 아님(lions roaring).
2. **Syncphony 구조**: 사전학습 비디오 DiT(초반 freeze/후반 학습) + audio cross-attention(Q=video, K/V=audio) + **시간 정렬 RoPE**(같은 시간 = 같은 회전, 25fps -> 0.04초 chunk). RoPE 없으면 sync 붕괴 (p.4).
3. **RoPE 개념**: concat 대신 feature 회전(10/20/30도), 학습이 더 잘 됨 [09:47]. (점수가 상대 위치의 함수라는 것은 필자 보충(일).)
4. **Motion-aware Loss 식**과 이유: L = FM + lambda sum || (v_hat^(l) - v^GT(l)) (.) (z^GT(l) - z^GT(l-1)) ||^2. 원래 항을 남기는 이유 = 정지 구간에서 추가항이 0 [26:00]. lambda = 1 (p.8). 효과: 소리 끝난 뒤 움직임 지속 방지.
5. **Audio Sync Guidance**: (1+w) v_full - w v_off-sync, off-sync = 오디오 레이어 skip(0 입력 아님) (p.9). CFG와의 대응표. **p.23의 w는 예시마다 다르다(w=3, w=2)**. 토이 계산(w=3: [2.2,0.8], w=2: [1.8,0.7])을 직접 할 수 있으면 이해한 것.
6. **CFG와 score/flow 버전**: p.13 grad log p~ = (1-w) grad log p(x) + w grad log p(x|y), p.14 u~ = (1-w) u + w u(x|y). p.9/p.22의 (1+w)/-w와는 w_new = w - 1 관계(일). 유도: p(c|z) = p(z|c)p(c)/p(z) -> log 후 gradient 차 = 조건 - 무조건; 무조건 입력 = 빈 문자열.
7. **CycleSync**: A2V -> V2A 복원 -> 피크 위치 비교. 상관 0.486 vs 기존 0.043 / -0.623 / -0.625 (음의 상관 2개). 표 8에서 CycleSync만 Syncphony > Pyramid Flow 순위 재현. Ours CycleSync 16.48 (AVSync15), 16.18 (TheGreatestHits).
8. **JAM-Flow**: joint audio-and-motion, flexible inputs. MM-DiT(joint self-attention), **selective fusion**(N/2 joint + N/2 modality-specific), **aligned RoPE**(시간 정규화), **asymmetric masks**(모션 local / 오디오 global, 이유: 텍스트-오디오 정렬 위치 불명), **inpainting loss**(마스크 위치만 flow matching, L = L_audio + L_motion).
9. **표현**: 오디오=mel-spectrogram -> Vocos; 모션=keypoint(21개 중 입 4개) -> LivePortrait. 아키텍처에 비디오 픽셀이 들어가지 않음.
10. **Syncphony vs JAM-Flow**: 단방향 조건 생성 vs 양방향 joint 생성; cross-attention vs joint attention; guidance/CycleSync는 Syncphony 소속.
