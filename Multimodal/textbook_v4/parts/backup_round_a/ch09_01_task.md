---

<<V3 168-179>>

> 🎓 강의 메모: 교수는 강아지가 "월월월월월" 다섯 번 짖는 소리를 주면 영상에서도 **정확히 다섯 번** 짖기를 원한다고 예를 들었고, 볼링에서는 공이 얼마나 빨리 지나가 언제 핀을 치는지를 오디오로 지정할 수 있다고 했다. 또 오디오만으로는 생성 대상을 조종할 방법이 한정되어 텍스트를 함께 넣으므로 엄밀히는 audio-and-text-to-video지만, 요즘 대부분의 모델에 텍스트가 들어 있어 이름에서 생략한다고 설명했다.

<<V3 188-203>>

<<V3 204-237>>

![AVSyncD(Zhang et al., ECCV 2024)의 구조. 왼쪽: ImageBind가 오디오를 시간 의존 토큰으로 바꾸고, 첫 프레임 latent z1과 함께 후속 프레임을 denoise한다. 오른쪽: UNet 블록 하나의 층 구성 (논문 Fig. 3, 출처: AVSyncD)](figures/09_paper_avsyncd_fig3.png)

**위 그림 읽기 (논문, AVSyncD).** 슬라이드 p3의 두 기존 방법 중 "텍스트 자리에 오디오를 넣는" 방식과 "크기로 조절" 방식 외에, Syncphony 논문이 가장 직접적인 경쟁자로 꼽는 것이 AVSyncD다. 그림을 읽는 순서는 이렇다.

1. 왼쪽 위: 오디오 파형이 **ImageBind**(frozen)를 지나 프레임마다 하나씩의 오디오 토큰 a_1, a_2, ..., a_rT 가 된다. 토큰 하나가 영상 프레임 하나에 **일대일**로 붙는다. 오디오 카테고리 이름("dog barking")은 CLIP으로 텍스트 임베딩 τ가 된다.
2. 가운데: 첫 프레임 latent z_1과 노이즈 낀 후속 프레임 latent z_2..z_rT 를 Stable Diffusion 계열 **LDM UNet**(down-sampling, bottleneck, up-sampling 블록)이 반복해서 denoise한다.
3. 오른쪽: UNet 블록 하나에는 원래 있던 spatial conv, spatial attention, text cross attention(눈송이 = frozen)에 더해, 새로 학습하는 **첫 프레임 lookup(first-frame spatial attention)**, **Audio Cross Attention**, **Temporal Attention**(불꽃 = 학습)이 들어 있다.

**이 구조가 뜻하는 것 (설계 선택의 의미).** (a) 오디오가 프레임 단위로 직접 붙으므로 크기 조절이나 텍스트 투영보다 시간 단서가 낫다. (b) 그러나 backbone이 **이미지** 모델(SD)이라 시간 층을 처음부터 학습해야 하고 데이터가 작아 6fps, 256x256 수준에 머문다. 논문은 이 때문에 깜빡임과 채도 아티팩트가 생긴다고 지적한다(논문, Syncphony 서론). (c) AVSyncD의 동기화 가이던스는 **추가 학습**이 필요하고 깜빡임을 일으킨다고 한다(논문). Syncphony가 "사전학습 비디오 backbone + 학습이 필요 없는 가이던스"를 택한 이유가 여기서 보인다.

<<V3 239-259>>

### 1.3 기존 방법 네 가지와 Syncphony의 설계 선택 비교

| 방법 | 오디오가 들어가는 곳 | 시간 정보의 해상도 | 지배하는 조건 | 약점 |
|---|---|---|---|---|
| AADiff (Lee 2023) | cross-attention 가중치를 오디오 **진폭**으로 조절 | 진폭 한 값 | 텍스트(오디오는 세기만 조절) | 소리 크기 != 움직임 크기, 준비 동작과 잔여 움직임을 놓침 |
| TempoTokens/TPoS 류 (Yariv 2023, Jeong 2023) | 오디오를 **텍스트 임베딩 자리**에 투영 | 텍스트 한 덩어리(시간축 없음) | 텍스트 경로(오디오가 텍스트로 변환됨) | 텍스트와 영상은 시간축을 공유하지 않는다 |
| AVSyncD (Zhang 2024) | 프레임별 ImageBind 토큰 + audio cross-attention + 별도 sync guidance | 프레임 단위 | 오디오가 프레임별로 직접 | 이미지 backbone, 낮은 해상도와 fps, 깜빡임, 가이던스에 추가 학습 |
| **Syncphony (2025)** | 영상 토큰(Q)이 오디오 세그먼트(K, V)를 **같은 시각 RoPE**로 직접 | latent 칸 단위, 창 ±1칸 | 영상이 오디오를 본다. 텍스트는 joint self-attention으로 별도 | 오디오 -> 영상 한 방향. 움직임 세기는 오디오와 대응한다고 가정(3절) |

이 표의 마지막 두 열이 이 장 1절의 결론이다. **"어떤 정보를 어떤 시간 해상도로 영상에 주느냐"** 가 sync의 상한을 정한다. 진폭 한 값이나 텍스트 한 덩어리로는 "세 번째 짖음이 몇 번째 프레임인지"를 전할 수 없다.

### 스스로 점검 (1절 보강)

1. Q. AVSyncD는 오디오 토큰을 영상에 어떻게 붙이는가? A. ImageBind로 오디오를 프레임마다 하나씩의 토큰으로 바꿔 각 프레임 latent의 audio cross-attention에 넣는다(논문).
2. Q. Syncphony가 이미지 backbone 대신 비디오 backbone을 쓰는 이유는? A. 시간 모델링 능력을 처음부터 학습하지 않고 사전학습된 것을 쓰면 해상도, fps, 안정성이 좋아지기 때문이다(논문).

