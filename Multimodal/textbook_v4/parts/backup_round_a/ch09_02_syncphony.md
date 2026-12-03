
<<V3 261-275>>

#### 2.2.0 확대해서 다시 읽기 (200 dpi 크롭)

![p4 확대: Syncphony 전체 구조 (슬라이드 p4를 200 dpi로 잘라 낸 것)](figures/09_p04_crop_a.png)

작은 글씨까지 확대한 그림에서 상자를 왼쪽부터 짚어 보자.

| 라벨 | 의미 | 상태 |
|---|---|---|
| Previous Latents (or First Latent) | 앞서 만든 영상 latent들. 첫 구간에서는 입력 첫 프레임의 latent | 입력 |
| concat(+) | 이전 latent와 새 노이즈 latent를 이어 붙임 | 연산 |
| Noisy Latent | 이번 구간에서 새로 만들 부분의 시작점(노이즈) | 입력 |
| Diffusion Transformer(빨간 큰 사각형) 속 Early Blocks (x N), 눈송이 | 앞쪽 블록. 외형과 공간 구조 담당 | **freeze** |
| Later Blocks (x M), 불꽃 | 뒤쪽 블록. 움직임의 시간적 정교화 담당. 주황 층(오디오 cross-attention)이 여기에만 있다 | **학습** |
| Text Encoder, "dog barking", 눈송이 | 텍스트 임베딩 | freeze |
| Audio Encoder, 눈송이 | 오디오 파형 -> feature | freeze |
| Audio Projector, 불꽃 | feature를 DiT의 공간으로 보내는 층 | **학습** |
| Denoised Latent | 노이즈가 제거된 다음 영상 latent. 위의 초록 화살표로 "Previous Latents"에 되먹임 | 출력 |
| 범례 빨간 박스: Audio Cross-attention Layer | 새로 추가된 층(전체 구조에서 유일한 새 층) | 학습 |

> 슬라이드 그림 속 Later Blocks 안의 층 순서는 "연두(Joint self-attn) / 주황(Audio cross-attn) / 회색(FFN)"으로 그려져 있다. 논문 본문은 **audio cross-attention 층을 joint self-attention 층 앞에** 둔다고 적는다(논문 3.1절: "we insert a cross-attention layer before the joint self-attention layer in the later blocks"). 즉 한 블록 안에서 영상 토큰은 **먼저 오디오를 본 뒤**, 텍스트와 함께 joint self-attention으로 섞이고, 마지막에 FFN을 지난다(논문).

<<V3 277-294>>

### 2.2.1b 논문의 도식 (Figure 3)으로 확인하기

![Syncphony 논문 Figure 3. (a) Audio cross-attention with Audio RoPE, (b) Audio Sync Guidance. 출처: Song et al., 2025](figures/09_paper_syncphony_fig3.png)

(a)는 아래 2.4절에서, (b)는 4절에서 자세히 본다. 슬라이드 p4 오른쪽 위와 p9 그림이 이 논문 그림을 그대로 가져온 것임을 알 수 있다.

### 2.2.1c 블록별 데이터 흐름과 설계의 이유

아래 도식은 슬라이드 p4를 **텐서 모양**과 함께 다시 그린 것이다. 슬라이드에는 shape가 없으므로 기호로만 썼고, 실제 크기는 논문이 명시하지 않아 확인 불가다.

![Syncphony 블록 도식: freeze/학습, 오디오가 들어가는 위치, 자기회귀 되먹임 (일: 직접 그린 도식)](figures/09_diag_syncphony_blocks.png)

| # | 블록 | 입력 -> 출력 | 하는 일 | 빼거나 바꾸면 |
|---|---|---|---|---|
| 1 | VAE 인코더 (freeze) | 첫 프레임 [380x640x3] -> latent z0 | 이미지를 latent로 압축. 외형 조건 | 외형을 만들어 내야 하므로 데이터가 적을 때 과적합(논문 I.1: AnimateDiff T2V 실험) |
| 2 | 텍스트 인코더 CLIP + T5 (freeze) | 문장 -> [N_txt, D] | 의미("무엇이 일어나는가") | 의미적 지시가 사라진다 |
| 3 | concat + patchify | 이전 latent + 노이즈 latent -> 토큰 [N_v, D] | 이전 구간을 조건으로 다음 구간을 생성(자기회귀) | 구간 사이 연속성이 끊긴다 |
| 4 | Early Blocks x N (freeze, 0-7번) | 토큰 -> 토큰 | joint self-attention(텍스트+영상). Pyramid Flow의 앞쪽 블록은 **텍스트와 영상이 서로 다른 가중치**를 쓴다(논문 D.1.2). 외형과 공간 구조 담당 | 건드리면 사전학습된 화질이 망가진다. 블록 0-7을 건너뛰면 배경과 물체 구조가 크게 깨진다(논문) |
| 5 | 오디오 인코더 DenseAV (freeze) | 파형 16 kHz -> [L_a, D_a] | 영상과 연결 가능한 시간별 feature | 다른 인코더로 바꾸면 feature 공간이 달라 Projector를 다시 맞춰야 한다 |
| 6 | Audio Projector / W_K, W_V (학습) | [L_a, D_a] -> [L_a, D] | 오디오 공간을 영상 DiT 공간에 맞춘다. **공간 차이를 맞추는 일은 RoPE가 아니라 이 Linear가 한다** | 없으면 q와 k의 내적이 의미를 갖지 못한다 |
| 7 | 오디오 세그먼트 선택 A_l (Delta=1) | 영상 latent l -> 오디오 feature 창 | 영상 칸마다 **자기 시각 근처의 짧은 창**만 본다 | 창을 넓히면 먼 시각 소리가 섞인다 |
| 8 | RoPE(영상) + Audio RoPE(오디오) | q, K에 회전 | 같은 시각이면 같은 각도 -> 점수 최대(2.4절) | 없으면 CycleSync 15.31 -> 14.41(논문 표 11) |
| 9 | Audio cross-attention (학습, Later Blocks 앞) | Q 영상, K/V 오디오 -> 영상 토큰 갱신 | 오디오 정보를 영상 토큰에 주입 | 없으면 "Pyramid Flow (fine-tuned)": CycleSync 12.34 vs 16.48(논문 표 1) |
| 10 | Joint self-attn + FFN, Later Blocks x M (학습, 8-23번) | 토큰 -> 토큰 | 텍스트, 영상을 섞고 움직임의 시간 구조를 정교화. 뒤쪽 블록은 텍스트/영상이 가중치를 **공유**한다(논문) | 블록 8-23을 건너뛰면 첫 프레임 외형은 유지되고 **움직임**만 영향받는다(논문) |
| 11 | 출력층 -> velocity(논문 식은 ε 표기) | 토큰 -> [N_v, D_out] | flow(denoising) 방향 예측. 30 step 적분 | - |
| 12 | VAE 디코더 + 오디오 합치기 | latent -> 영상 + 입력 오디오 | 오디오는 **생성하지 않고 그대로** 영상과 합친다 | - |

<<V3 295-303>>

### 2.2.3 설계 선택이 뜻하는 것 (어느 조건이 어디에 더 영향을 주는가)

- **텍스트는 joint self-attention, 오디오는 cross-attention.** 텍스트 토큰은 영상 토큰과 **한 줄로 이어 붙어** 양방향으로 섞이고 **모든 블록**에 있다(뒤쪽은 가중치도 공유). 그래서 텍스트는 "장면 전체의 의미"에 넓게 영향을 준다. 반면 오디오는 **한 방향(오디오 -> 영상)**, **뒤쪽 블록**, **자기 시각 근처 창**으로만 들어간다. 이는 오디오가 "무엇을 그릴지"가 아니라 "**언제 어떻게 움직일지**"에 영향을 주도록 의도한 배치다. 이 선택은 **움직임의 타이밍을 강조하고 외형 변화를 희생**한다.
- **Early Blocks freeze.** 사전학습된 화질, 장면 구조 능력을 그대로 보존한다. 대가로 오디오가 외형(예: 소리에 따라 물체의 모양이 달라지는 것)에 영향을 줄 길이 닫혀 있다.
- **영상은 오디오에 영향을 줄 수 없다.** 오디오는 입력일 뿐이므로 "영상이 이상해서 소리를 고치는" 일이 불가능하다. 이것이 9절 JAM-Flow의 양방향 구조와 대비되는 점이다.
- **sync 보장의 강도.** 시간 맞춤은 **학습된 attention과 RoPE의 부드러운 편향**으로만 얻는다. attention 마스크처럼 하드하게 "이 영역만 봐라"를 강제하는 장치는 없다(오디오 창 ±1칸은 예외적으로 하드한 창이다). 따라서 sync는 확률적이며 loss(3절)와 가이던스(4절)로 보강한다.

<<V3 322-326>>

![Pyramid Flow의 temporal pyramid. (a) 각 단계에서 압축된 저해상도 history를 조건으로 삼는다. (b) 공간 pyramid에서는 외삽, 시간 pyramid에서는 내삽하는 위치 인코딩 (논문 Fig. 3, 출처: Jin et al., Pyramidal Flow Matching, ICLR 2025)](figures/09_paper_pyramidflow_fig3.png)

**위 그림 읽기 (논문, Pyramid Flow).** Syncphony가 물려받은 "자기회귀" 구조의 핵심이다. (a) 가로로 긴 영상은 한 번에 만들지 않고 **한 구간(latent 한 칸)씩** 만든다. 새로 만들 구간(오른쪽 "Prediction")은 이전 구간들(왼쪽 "History condition")을 조건으로 삼는데, 먼 과거일수록 **해상도를 낮춰서(압축해서)** 넣는다. 해상도가 낮은 history는 토큰 수가 적어 계산이 가볍고, 먼 과거는 세부 외형보다 큰 의미만 필요하다는 관찰에 기반한다(논문). 학습 때 history에 **작은 노이즈를 섞어** 자기회귀의 오류 누적을 완화한다(논문 식 16). (b)는 해상도가 서로 다른 history를 같은 위치 체계로 맞추는 위치 인코딩 방식이다. Syncphony는 이 backbone의 구조를 바꾸지 않고 오디오 cross-attention만 더했다. 또 Pyramid Flow의 첫 프레임은 이미지 조건처럼 작동하므로 T2V로만 학습했어도 이미지-to-영상이 가능하다(논문).

**주의**: Syncphony 논문은 이 backbone이 3D RoPE를 쓴다고 서술하나(D.1.1), Pyramid Flow 논문은 공간은 sinusoidal, 시간 축은 1D RoPE라고 적는다(논문). 두 서술이 완전히 일치하지 않는다. 세부는 확인 불가다.

<<V3 328-337>>

![p4 (a) 확대: Video Latents {z_0..z_l} -> Linear -> RoPE -> Query, Audio Segments {A_0..A_l} -> Linear -> Audio RoPE -> Key, 또 다른 Linear -> Value. 세 흐름이 Audio cross-attention으로 모인다 (슬라이드 p4 오른쪽 위, 200 dpi 크롭)](figures/09_p04_crop_b.png)

그림을 위에서 아래로 읽으면 이렇다. **Query 열**: 영상 latent 묶음(초록 네모들)이 Linear를 지나 **RoPE**를 받아 Query가 된다. **Key 열**: 오디오 세그먼트(노란 직사각형들)가 Linear를 지나 **Audio RoPE**를 받아 Key가 된다. **Value 열**: 같은 오디오 세그먼트가 또 다른 Linear만 지나 Value가 된다(**Value에는 RoPE를 걸지 않는다**). 이 세 가지가 맨 아래 분홍 상자 Audio cross-attention에서 만난다. 즉 위치 정보는 q와 k의 **점수 계산**에만 영향을 주고, 건네주는 내용(v)은 위치와 무관하다. 이는 RoPE의 일반적 사용법이다(일).

<<V3 338-349>>

![오디오 세그먼트의 시간 인덱스 보간과 RoPE 점수 (일: 직접 그린 도식, 논문 D.2 규칙을 따른 토이)](figures/09_diag_audio_window.png)

위 그림은 위의 토이를 그림으로 그린 것이다. 위쪽 파란 상자가 영상 latent z0...z8, 빨간 z4가 지금 보는 칸이다. 그 아래 주황 눈금이 오디오 feature의 **보간된 시간 인덱스** t_i = [2.5, 5.5]이고 중심이 정확히 4.0이다. 아래 막대는 각 key와 z4 사이의 RoPE 점수(10도/단위 가정)다. **같은 시각(4.0)에서 최대**이고 양 끝(1.5 떨어짐)에서 cos 15도 = 0.966으로 약간 낮다. 점수 차가 크지 않다는 점이 중요하다. RoPE는 "같은 시각을 조금 선호하는 편향"을 주고, 실제로 누구를 더 볼지는 학습된 Linear(W_Q, W_K)가 정한다(일).

**α는 몇인가 (일: 계산, 논문은 값을 명시하지 않음 -> 추정).** 5초 영상이 latent 약 16칸이고 오디오 feature가 50 Hz라면 5초는 약 250개다. 그러면 영상 index를 오디오 index로 옮기는 α는 대략 250/16 = 약 15.6이고, Delta = 1이면 한 영상 latent는 오디오 feature 약 31개(약 0.62초) 창을 본다. 정확한 값은 확인 불가다.

<<V3 350-376>>

<<V3 378-383>>

**논문이 알려 주는 숫자** (논문):

- Pyramid Flow의 transformer block은 24개다. 블록을 하나씩 건너뛰어 보는 **layer-wise 민감도 분석**을 했다(Figure 10, 11). 앞쪽 블록(0-7)을 건너뛰면 배경과 물체 구조가 크게 망가지고(외형 담당), 뒤쪽 블록(8-23)을 건너뛰면 첫 프레임의 외형은 대부분 유지되고 **움직임**만 영향을 받는다.
- 그래서 **마지막 16개 블록(8-23)만** 미세조정한다. 따라서 슬라이드 p4의 **x N = 8(0-7번), x M = 16(8-23번)** 으로 읽을 수 있다. 슬라이드에는 숫자가 없지만 논문의 서술과 정확히 맞는다(논문 D.1.2).
- 논문은 이 기능 분리가 구조와도 맞는다고 설명한다. 앞쪽 블록은 텍스트와 영상에 **별도의 attention 가중치**를 쓰고, 뒤쪽 블록은 **공유**한다(논문 D.1.2).
- 오디오 인코더는 **DenseAV**, 오디오 샘플링은 16 kHz, 텍스트 인코더로는 CLIP과 T5를 쓴다. 학습은 RTX 3090 4장, 총 배치 32, 33,000 step에 34시간, 추론은 denoising 30 step, 5초 영상 생성에 최소 GPU 메모리 16 GB가 필요하다고 한다(논문 I.2).

![Syncphony 논문 Figure 10. 24개 transformer block을 하나씩 건너뛰고 I2V를 생성한 프레임 결과. 맨 위 None이 정상. 1-8번 블록을 건너뛰면 외형이 무너지고 9번 이후는 외형이 유지된다 (논문 Fig. 10, 출처: Song et al., 2025)](figures/09_paper_syncphony_fig10.png)

그림은 행마다 "그 블록 하나만 건너뛴 결과"의 프레임들이다. 1-block, 2-block 행에서 배경 숲이 사라지거나 흐려지고, 8-block 행에서는 개의 모양이 크게 달라진다. 9-block 이후에는 처음 프레임의 개와 눈 덮인 배경이 정상(None)과 거의 같다. 이 결과가 "앞 8개 = 외형, 뒤 16개 = 움직임" 분할의 근거다. (그림의 라벨은 1부터 세므로 1-block = 0번 블록이다.)

<<V3 391-393>>

<<V3 395-419>>

### 2.9 설계 선택 요약: Syncphony 구조는 무엇을 강조하고 무엇을 희생하는가

| 설계 선택 | 의미 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|
| 사전학습 I2V backbone (Pyramid Flow) | 외형은 첫 프레임과 backbone이 해결 | 화질, 적은 데이터로 학습 | 외형 다양성 조절(오디오가 외형을 바꾸지 못함) |
| Early Blocks freeze, Later Blocks 학습 | 외형 = 고정, 움직임 = 적응 | 움직임의 타이밍 | 외형 적응력 |
| 오디오는 cross-attention (한 방향) | 오디오는 조건, 영상은 결과 | 오디오 -> 영상의 직접 매핑 | 영상 -> 오디오 방향(예: 영상에 맞춰 소리 수정) |
| 오디오 창 ±1 latent 칸 | 국소 시간 대응 | 정확한 시점 일치 | 먼 맥락(수 초 단위 리듬, 반복 패턴은 history latent에만 의존) |
| Audio RoPE(같은 시각 = 같은 각도) | 시간 정렬 편향 | 시점 일치(소프트) | 하드 보장은 없음 |
| 텍스트는 joint self-attention | 장면 전체 의미 | 의미적 지시의 영향 폭 | - |
| 자기회귀 구간 생성 | 긴 영상을 메모리 안에서 | 길이 | 구간 경계의 오류 누적 가능 |

### 스스로 점검 (2절 보강)

1. Q. Later Blocks 안에서 audio cross-attention은 joint self-attention의 앞인가 뒤인가? A. 논문은 **앞**이라고 쓴다.
2. Q. 슬라이드 p4의 x N, x M 값은? A. N = 8(블록 0-7, freeze), M = 16(블록 8-23, 학습). 논문 D.1.2로 확인.
3. Q. Value에도 RoPE를 거는가? A. 아니다. Query와 Key에만 건다(논문 식 9).
4. Q. 오디오 세그먼트가 보간된 시간 인덱스를 받는 범위는? A. [l - (Delta + 0.5), l + (Delta + 0.5)], Delta = 1이면 [l - 1.5, l + 1.5], 중심은 l.
5. Q. 텍스트와 오디오 중 모든 블록에 영향을 주는 것은? A. 텍스트(joint self-attn, 모든 블록). 오디오는 뒤쪽 블록의 cross-attention에만 들어간다.

---
