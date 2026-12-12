## 5. Video-native 설계: 네 개의 축 (슬라이드 p17-p22)

### 5.1 Part 1의 지도와 네 축 체크리스트 (슬라이드 p17, p18)

![p17 Part 1: Foundations. 1.1 Diffusion -> flow matching, 1.2 inflation 시대, 1.3 video-native 설계 (현재 위치 1.3이 굵게)](figures/03_p17.png)

p17은 Part 1의 목차이지만 "지금 우리가 어디쯤인지"를 알려 주는 지도로 읽을 가치가 있습니다. 여행 안내도의 "현재 위치" 표시와 같습니다. 세 항목은 시간 순서로 이어집니다. **1.1 Diffusion -> flow matching: what changed and why**(지난 시간까지, 하단 인용: Ho et al.의 DDPM(NeurIPS 2020), Song et al.의 Score-Based Generative Modeling through SDEs(ICLR 2021), Lipman et al.의 Flow Matching(ICLR 2023)), **1.2 The inflation era: video as image + motion**(2-4절에서 본 내용), **1.3 Video-native design: latent, architecture, conditioning, data**(굵은 글씨, 지금부터). 이 장은 flow matching의 수식을 02장이 설명했다고 보고 넘어갑니다. 바뀐 것은 학습 목표입니다. 예전에는 섞인 노이즈 `ε`를 맞혔고, 이제는 데이터와 노이즈를 잇는 직선의 속도 `v`를 맞힙니다. 이 책의 부호 규칙은 `X_t = (1−t)X_0 + tX_1`, `v = X_1 − X_0`입니다. 실제로 이 시기의 모델들도 학습 목표가 이동했습니다. HARIVO(2024)는 `ε` 예측(denoising score matching)을 썼고(논문), CogVideoX는 v-prediction과 zero-SNR 노이즈 스케줄을 썼으며(논문), Wan 2.1은 rectified flow식 `x_t = t·x_1 + (1−t)·x_0`, 정답 속도 `x_1 − x_0`를 logit-normal로 샘플한 `t`에 대해 학습합니다(논문). 즉 Wan의 식은 이 책의 02장과 같은 부호입니다.

1.1이 따로 슬라이드로 나오지 않는 이유는 지난 시간에 다루었기 때문입니다. 교수도 "저번 시간까지는 U-Net 기준으로 대부분 설명했다"고 말했고(강의), Part 1의 실제 본문은 1.2(inflation)와 1.3(video-native)입니다. 시험 대비로는 이 지도를 세 문장으로 말할 수 있으면 충분합니다. 1.1은 학습 목표가 노이즈 예측에서 속도 예측으로 바뀐 시기, 1.2는 이미지 모델을 불려 재활용한(그리고 한계에 부딪힌) 시기, 1.3은 처음부터 비디오용으로 설계하는 시기입니다.

**p17에서 알아 둘 것: 왜 "1.1 Diffusion -> flow matching"이 맨 앞에 있나.** 구조(1.3)를 논하기 전에 학습 목표가 바뀐 것부터 짚는 이유는 구조와 목표가 맞물리기 때문입니다. DDPM(2020)은 노이즈를 단계마다 조금씩 걷어 내는 구불구불한 길이라, 보통 수백에서 천 단계의 샘플링을 쓰는 확률적 과정입니다. Score-Based SDE(2021)는 이것을 연속 시간의 확률미분방정식으로 일반화했습니다. Flow Matching(2023)은 데이터와 노이즈를 잇는 확률 경로를 직선에 가깝게 잡고, 그 경로의 속도장을 맞히는 결정론적 ODE로 바꾸었습니다. 직선에 가까운 길은 적은 걸음 수로 따라갈 수 있어 샘플링 비용 면에서 유리하고, 학습 손실이 단순한 평균제곱오차라 대형 Transformer 학습이 안정적입니다. 이 시기의 대형 비디오 모델(Wan 등)이 flow matching을 채택한 것은 우연이 아니라 이 두 이점 때문이라고 읽는 것이 자연스럽습니다(필자의 해석). 1.2는 이 목표가 U-Net 위에서 쓰이던 시기, 1.3은 Transformer 위에서 쓰이는 시기라고 이해하면 세 항목이 하나의 이야기로 이어집니다. 목차의 굵은 글씨 1.3은 "지금부터가 본론"이라는 표시입니다.



![p18 Video-native design: 네 개의 체크리스트 Latent / Architecture / Conditioning / Data](figures/03_p18.png)

p18은 네 항목만 있는 슬라이드입니다. 하단 문구는 이 체크리스트가 **CogVideoX(ICLR 2025), HunyuanVideo(2024), LTX-Video(2024), Wan 2.1(2025)**에서 "정리(distilled)"한 것이라고 말합니다. 즉 네 모델이 각각 다른 이름을 붙였지만 공통으로 답한 질문 네 개를 뽑은 것입니다. 질문 형태로 바꾸면 다음과 같습니다.

1. **Latent**: 토큰 하나는 무엇을 나타내는가? (비디오를 얼마나, 어떻게 압축하는가)
2. **Architecture**: 누가 누구를 얼마의 비용으로 보는가? (attention 구조와 블록)
3. **Conditioning**: 텍스트 같은 조건을 어떻게 모델에 넣는가?
4. **Data**: 무엇을 학습 데이터로 삼고 어떻게 다듬는가?

네 모델을 필자가 논문에서 읽은 값으로 한 장의 표로 정리하면 공통점과 차이가 보입니다(논문).

| 축 | CogVideoX | HunyuanVideo | LTX-Video | Wan 2.1 |
|---|---|---|---|---|
| Latent | 3D causal VAE, 8x8x4, 16채널(변형 B) | causal 3D VAE, 4x8x8, 16채널 | 1:192, 32x32x8 화소당 토큰, 패치화를 VAE로 이동 | Wan-VAE 4x8x8, 16채널, 127M 파라미터 |
| Architecture | expert transformer, 3D full attention, 3D-RoPE | dual-stream 20블록 + single-stream 40블록, 13B, 3D RoPE | DiT(PixArt-α 계열) + RoPE, QK 정규화 | DiT, 패치 커널 (1,2,2), 시간 임베딩 MLP를 블록 간 공유 |
| Conditioning | 텍스트 임베딩(T5)과 영상 토큰을 이어 붙임 + expert AdaLN | MLLM 텍스트 인코더 + 단일 stream에서 이어 붙임 | cross-attention (원 DiT 계열) | cross-attention (umT5) |
| Data | 약 35M 클립 + 이미지 2B, 필터 6개 + 캡션 모델 | 5개 그룹 데이터, JSON 구조 캡션, 프롬프트 재작성 | (이 장에서 확인하지 않음) | 4단계 정제, 모션 6등급, 밀집 캡션 |

표의 각 칸은 이후 슬라이드의 설명에서 하나씩 풀립니다. 여기서 먼저 알아 둘 것은 **네 모델이 3D VAE와 full 3D attention에서는 거의 같은 답을, 텍스트 주입에서는 서로 다른 답(cross-attention 대 이어 붙이기)을 냈다**는 점입니다. 교수는 이 불일치를 "어느 쪽이 더 낫다고 정착되지 않은 접근"이라고 표현했습니다(강의, p21).

**네 축은 서로 맞물립니다 (필자의 정리).** 네 질문을 독립된 설계 항목으로 보면 놓치는 것이 있습니다. 실제로는 도미노처럼 이어진 사슬입니다.

- Latent의 압축률이 토큰 수를 정합니다(121프레임 720p가 3D VAE로 111,600토큰).
- 토큰 수가 Architecture의 선택지를 정합니다(10^5 토큰이면 full 3D attention이 Flash attention 덕에 겨우 가능, 6,000토큰대면 훨씬 여유 있음).
- Architecture가 텍스트를 어떻게 읽는지가 Conditioning입니다(cross-attention은 읽기 전용, in-context는 양방향).
- Conditioning이 학습 때 어떤 문장을 보았느냐가 Data의 recaption과 연결됩니다(모델은 캡션 분포를 배우므로 추론 때 prompt rewriter가 필요).

한 축의 선택이 다른 축의 비용을 바꾸는 예로, VAE 압축을 두 배로 올리면 토큰이 줄어 attention 비용이 크게 줄지만(시간 압축은 제곱 효과) 재구성 충실도가 떨어져 생성 품질의 상한이 낮아집니다(LTX-Video의 1:192가 극단적인 사례). 그래서 이 체크리스트는 "네 개의 독립된 칸"이 아니라 "한 번에 맞춰야 하는 네 개의 손잡이"로 기억하는 것이 좋습니다.


**같은 질문에 모델마다 다르게 답한 예.** Conditioning 질문에 Wan은 cross-attention을 택하고 그 이유를 "긴 문맥에서도 지시 이행을 보장하기 위해"라고 설명하며(논문), HunyuanVideo는 decoder-only MLLM 텍스트 인코더와 dual -> single stream의 절충을 택했고(논문), CogVideoX는 텍스트와 영상 토큰을 이어 붙이고 modality별 AdaLN을 두었습니다(논문). Latent 질문에도 CogVideoX, HunyuanVideo, Wan은 `4x8x8`, 16채널로 수렴했는데 LTX-Video만 1:192라는 극단적 압축으로 갔습니다. 이처럼 "어떤 축은 합의가 있고 어떤 축은 아직 열려 있다"는 지도를 가지고 있으면, 새 모델을 만났을 때 네 칸의 어디가 새로운지를 바로 물어볼 수 있습니다.


**스스로 점검 (5.1)**
1. Q. p17의 세 항목을 시간 순서로 말하라. A. 1.1 확산에서 flow matching으로, 1.2 inflation 시대, 1.3 video-native 설계.
2. Q. 네 축은 무엇이고 각각의 질문은? A. Latent(토큰이 무엇을 나타내나), Architecture(누가 누구를 얼마의 비용으로 보나), Conditioning(조건을 어떻게 넣나), Data(무엇을 어떻게 다듬어 쓰나).
3. Q. 이 체크리스트는 어떤 모델들에서 뽑았나? A. CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1.

### 5.2 Axis 1: The latent, "토큰 하나가 무엇을 나타내는가" (슬라이드 p19)

![p19 Axis 1: 3D causal VAE. 픽셀 프레임이 (1 frame)(4 frames)(4 frames) 묶음으로 z1, z2, z3이 됨](figures/03_p19.png)

슬라이드의 소제목은 "what does one token represent?"(토큰 하나는 무엇을 나타내는가)입니다. 하단에는 "Compression -> less token budget"(압축하면 토큰 예산이 줄어든다)와 "Split frames -> streaming (in Part 3)"(프레임을 나눠 묶으면 스트리밍이 가능하다, Part 3에서)가 적혀 있습니다. 먼저 원본 그림을 크게 보고 블록을 읽겠습니다.

![p19 원본 그림(슬라이드에 내장된 고해상도 이미지): pixel frames 9개 -> z1, z2, z3, "encoder never looks forward in time"](figures/03_raw19_1.png)

**그림 읽기.** 위 줄 "pixel frames"는 직사각형 9개를 점선으로 **[1프레임] [4프레임] [4프레임]**으로 묶었습니다. 사진 9장을 한 장, 네 장, 네 장씩 봉투에 나눠 담은 모양입니다. 각 묶음 아래의 화살표가 봉투 하나를 잠재 표현 `z_1, z_2, z_3`로 바꿉니다. 첫 묶음만 프레임이 **1개**인 점이 핵심입니다. 오른쪽의 빨간 화살표 `z_1 -> z_2 -> z_3`와 문구 "encoder never looks forward in time -> streaming encode / decode is possible"는 **인코더가 미래를 보지 않는다(causal)**, 그러므로 앞부분부터 순서대로 인코딩하고 디코딩할 수 있다는 뜻입니다. 아래의 "typical: 8x spatial · 4x temporal · 16 latent channels (LTX-Video pushes to ~1:192 overall)"는 전형적인 설정이 공간 8배, 시간 4배, 채널 16개이고 LTX-Video는 전체로 약 1:192까지 압축한다는 설명입니다.

**3D VAE는 어떻게 시간을 줄이나.** 2D VAE는 한 장 안의 이웃만 보지만 3D VAE는 앞뒤 프레임도 봅니다. 2D VAE의 합성곱은 `3x3`처럼 공간 이웃만 봅니다. 3D VAE는 `3x3x3`처럼 시간 방향 이웃도 보는 3D 합성곱을 쓰고, 중간의 일부 다운샘플 단계가 **공간과 시간을 동시에 2배** 줄입니다. CogVideoX의 인코더는 2배 다운샘플 3단계를 갖는데 앞의 두 단계는 공간+시간, 마지막 하나는 공간만 줄입니다(그림 아래 논문 Fig. 4a). 그 결과 시간 `2x2 = 4`배, 공간 `2x2x2 = 8`배, 곧 `8x8x4`가 됩니다. 입력 `F x H x W = (4f+1) x 8h x 8w`가 `(f+1) x h x w` 잠재 표현이 되는 식에 주목하세요.

![CogVideoX 논문 Fig. 4: (a) 3D VAE 구조: 앞의 두 다운샘플은 spatial & temporal, 마지막은 spatial only. (b) 시간 causal convolution의 context parallel 구현 (논문)](figures/03_paper_cogvideox_fig4.png)

논문 그림의 (a)를 위에서 아래로 읽어 봅시다. 맨 위 "Video: F x H x W = (4f+1) x 8h x 8w"가 입력이고, 왼쪽 파란 Encoder는 "Enc Stage"(ResNet 블록들)와 "2x Downsample"이 번갈아 나옵니다. 오른쪽의 "Spatial & Temporal"과 "Spatial only"라는 라벨이 각 다운샘플이 줄이는 축을 알려 줍니다. 맨 아래 "KL Regularizer"를 지나 "Latent: (f+1) x h x w"가 되고 오른쪽 Decoder가 대칭으로 되돌립니다. 입력의 프레임 수가 `4f + 1`로, 출력이 `f + 1`로 쓰인 것이 슬라이드 p19의 `1 + 4 + 4 + ...` 패턴과 정확히 일치합니다. (b)는 시간 방향 causal convolution을 여러 GPU에 나누어 계산하는 방법(각 rank가 길이 `k−1`의 꼬리 구간만 다음 rank에 보냄)으로, 긴 영상의 메모리 문제를 푸는 구현입니다(논문).

**causal(인과적)이란.** 일기에 어제까지의 일만 적고 내일 일은 적지 않는 것과 같습니다. "과거를 못 쓴다"가 아니라 **"미래를 안 본다"**입니다. 시간 방향 합성곱에서 패딩을 모두 앞쪽(과거 쪽)에 둡니다. 그러면 출력 프레임 `f_t`는 `f_t`와 그 이전 프레임만으로 계산됩니다.

![causal 3D convolution: 패딩을 모두 앞에 두어 출력이 미래 프레임을 보지 않음 (일: 직접 그린 도식)](figures/03_diag_causal_conv.png)

위쪽은 일반(대칭) 합성곱입니다. 시간 커널이 3이면 출력 `f4`가 이전 `f3`, 자기 자신 `f4`, 그리고 미래 `f5`를 모두 봅니다. 아래쪽 causal 합성곱은 점선 상자의 0 패딩 두 칸을 **앞쪽에만** 두어, 출력 `f4`가 `f2, f3, f4`만 사용합니다(빨간 상자). 이 성질 덕분에 (1) 앞쪽 프레임을 먼저 인코딩/디코딩하며 이어 붙이는 스트리밍이 가능하고, (2) 첫 프레임을 이미지 한 장으로 따로 다룰 수 있습니다. 논문 Wan-VAE도 "미래 프레임이 과거에 영향을 주지 않는 시간적 인과성"을 핵심 요구로 꼽습니다(논문).

**왜 첫 프레임은 1장만 따로 두나.** 비디오 생성에서는 첫 프레임을 이미지로 조건으로 주는 경우가 많습니다(7절의 I2V). 만약 VAE가 항상 4프레임 묶음만 받으면 조건 이미지 한 장을 4프레임짜리로 부풀려야 합니다. 첫 latent를 1프레임 전용으로 두면 이미지 한 장이 정확히 latent 한 칸에 대응합니다. 또 이미지와 비디오를 같은 모델로 학습할 수 있습니다. Wan-VAE는 "첫 프레임은 공간적으로만 압축한다"고 하며(논문), 입력을 `(1+T)` 프레임으로 정의하고 출력이 `[1 + T/4, H/8, W/8, C=16]`임을 분명히 합니다. 나머지 묶음의 크기는 논문마다 다릅니다(4, 8, 16프레임 등, 강의).

![Wan-VAE 논문 Fig. 5: 입력 (1+T,H,W,3) -> Encoder(Down 3단계: 공간 2x 1단계 + 공간·시간 2x 2단계) -> latent (1+T/4,H/8,W/8,C) -> Decoder (논문)](figures/03_paper_wan_fig5.png)

Wan-VAE의 구조도입니다. 인코더의 "Down" 블록 세 개 중 파란(Spat. 2x)은 공간만 2배, 주황(Spat.&Temp. 2x)은 공간과 시간을 모두 2배 줄입니다. 파란 하나와 주황 둘이므로 공간은 `2x2x2 = 8`배, 시간은 `2x2 = 4`배입니다. 중간 "Latent space"의 모양이 `[1+T/4, H/8, W/8, C]`로 적혀 있어 `1 + T/4`가 논문 그림 자체에 있습니다. 추가로 논문은 (1) GroupNorm을 RMSNorm으로 바꿔 인과성을 유지하고, (2) 인코딩/디코딩을 프레임 4개짜리 chunk 단위로 하며 이전 chunk의 특징을 캐시에 저장해 이어 붙이는 **feature cache**로 임의 길이 영상을 처리하고, (3) 파라미터가 127M으로 작다고 설명합니다. 학습은 2D 이미지 VAE를 먼저 학습하고 그것을 3D로 inflate해 저해상도(128x128), 5프레임 영상으로 학습한 뒤 고품질 영상과 GAN loss로 파인튜닝하는 세 단계입니다(논문).

**수치 예시 (일).** 5초, 24fps는 `121 = 1 + 4x30`프레임, 1280x720, 공간 8배, 시간 4배, 16채널입니다.
- latent 프레임: `1 + 120/4 = 31`. latent 크기: `31 x 90 x 160 x 16 = 7,142,400`개.
- 픽셀 값: `121 x 720 x 1280 x 3 = 334,540,800`개. 압축비 `46.8`배(이상값 `8x8x4 x 3/16 = 48`보다 첫 프레임 때문에 조금 작음).
- 2D VAE였다면 latent 프레임이 121개로 3.9배 많습니다.
- 슬라이드 p19의 9칸 예시(latent 9개)는 픽셀 프레임 `1 + 4x8 = 33`개에 해당합니다.
- 패치화(2x2)하면 프레임당 `45 x 80 = 3,600`개, 총 `111,600`토큰으로 슬라이드 p20의 `N ≈ 10^5`와 맞습니다.

![3D causal VAE 묶음과 2D VAE 비교: 33프레임 -> latent 9개 대 33개 (일: 직접 그린 도식)](figures/03_diag_vae_groups.png)

위 그림이 이 계산을 시각화합니다. 위 줄은 33프레임을 첫 프레임(빨강) 한 칸과 4프레임 묶음 8개(파랑, 노랑, 초록 교대)로 나눠 latent 9개를 얻는 모습이고, 아래 줄은 프레임별 2D VAE가 33개 latent를 그대로 남기는 모습입니다. 토큰이 3.7배, full attention 비용은 `(33/9)² = 13.4`배 차이가 납니다.

**압축을 더 세게 하면?** 사진을 작게 줄일수록 파일은 작아지지만 화질이 나빠지듯, 압축에도 이득과 손해가 함께 옵니다. CogVideoX의 ablation(Table 1)이 압축 강도와 품질의 트레이드오프를 보여 줍니다(논문). 기준선(SDXL 2D VAE, `8x8x1`, 채널 4)의 PSNR은 28.4, 깜빡임(flickering, 낮을수록 좋음) 93.2입니다. `8x8x4`로 3D화하고 채널을 8, 16, 32로 늘린 변형 A, B, C는 깜빡임이 87.6, 86.3, 87.7로 줄고 PSNR은 27.2, 28.7, 30.5로 채널이 늘수록 좋아집니다. 시간을 8배로 더 줄인 `8x8x8`(채널 32, 변형 D)는 PSNR 29.0, 더 세게 `16x16x8`(채널 128, 변형 E)은 27.9로 떨어지고 논문은 "압축이 너무 공격적이면 채널을 늘려도 수렴이 매우 어렵다"고 보고합니다. 저자들은 B(채널 16)를 사전학습에 썼습니다.

HunyuanVideo는 같은 `4x8x8`, 채널 16에서 ImageNet 256x256 PSNR 33.14로 다른 VAE(CogVideoX-1.5 31.73, Cosmos 30.07, OpenSora-1.2 28.11)보다 높다고 보고합니다(논문 Table 1).

LTX-Video는 반대 방향으로 가서 `32x32x8`(1:192)이라는 훨씬 큰 압축을 택하고, 대신 디코더가 잠재 표현을 화소로 바꾸면서 **마지막 노이즈 제거 단계까지** 수행해 잃어버린 고주파 디테일을 복원합니다(논문). 그 결과 5초 24fps 768x512 영상을 H100 한 장에서 약 2초에 생성합니다(논문). LTX의 토큰 수는 `121프레임 -> 1+120/8 = 16` latent 프레임, `768/32 = 24`, `512/32 = 16`이므로 `16 x 24 x 16 = 6,144`토큰(패치 1x1x1 가정, 일)으로, 위의 Wan 예의 111,600토큰보다 18배 적습니다. 숫자로 보면 "압축을 세게 하면 attention 비용이 급감하고, 그 대가는 VAE와 디코더가 떠안는다"는 트레이드오프입니다.

**이 설계가 무엇을 강조하고 무엇을 희생하나.** 강조: 토큰 예산(긴 영상, 높은 해상도를 한 번에 다룸), 스트리밍 가능성, 이미지와 비디오의 통합(첫 프레임 1장). 희생: 재구성 충실도(고주파 디테일은 압축에서 사라지며 그만큼 디코더가 채워야 함), 그리고 시간 해상도(한 latent가 4프레임을 대표하므로 한 latent 안의 미세한 움직임은 VAE가 알아서 부호화해야 함). 모든 생성 모델의 품질 상한은 이 VAE의 재구성 품질로 정해진다는 점을 기억해 두세요(필자의 정리).

**왜 100프레임을 한꺼번에 압축하지 않나.** 교수는 "압축만 보면 한 번에 하는 게 제일 좋다"고 인정하면서도, 프레임을 나눠 묶어야 10초 정도씩 이어서 만드는 스트리밍이 가능하다고 설명하고 월드 모델 파트에서 다시 다룬다고 예고했습니다(강의).

> 🎓 강의 메모: 교수는 "latent"라는 단어가 세 의미로 쓰인다고 구분했고(시작 노이즈 `z_T`, 확산 중간 `z_t`, VAE의 압축 표현), 이 슬라이드는 세 번째라고 짚었습니다. 또 "시간 축도 줄일수록 좋다"는 말로 4프레임씩 묶는 이유를 설명했습니다.

**스스로 점검 (Axis 1)**
1. Q. p19의 "1 frame / 4 frames / 4 frames"의 의미는? A. 첫 latent는 첫 프레임 1장만, 이후는 4프레임씩 인코딩한다. 인코더가 미래를 보지 않아(causal) 스트리밍이 된다.
2. Q. 121프레임, 720p, `8x8x4`, 16채널의 latent 모양은? A. `[31, 90, 160, 16]`, 7,142,400개, 압축 46.8배.
3. Q. causal convolution에서 패딩을 앞쪽에만 두는 이유는? A. 출력이 미래 프레임에 의존하지 않도록 해 스트리밍과 이미지(1프레임) 처리를 가능하게 하려고.
4. Q. 압축을 너무 세게 하면(예: `16x16x8`) 어떤 일이 생기나? A. 채널을 늘려도 수렴이 어렵고 PSNR이 떨어진다(CogVideoX Table 1). LTX는 이를 디코더의 마지막 denoising으로 보완한다.
5. Q. 3D VAE의 시간 압축이 attention 비용에 주는 효과는? A. 제곱: 121 -> 31 프레임이면 비용이 15.2배 줄어든다.

**자주 헷갈리는 점.** (1) latent 프레임 수는 `F/4`가 아니라 `1 + (F−1)/4`입니다(그래서 81, 121처럼 `1+4k`꼴 프레임 수가 흔함, 일). (2) causal은 과거를 못 쓰는 것이 아니라 미래를 안 보는 것입니다. (3) "latent"의 세 뜻을 구분하세요.

### 5.3 Axis 2: The architecture, "누가 누구를 얼마의 비용으로 보는가" (슬라이드 p20)

![p20 Axis 2: patchify -> N blocks(full 3D self-attention, text attention, MLP, AdaLN from t) -> unpatchify -> velocity](figures/03_p20.png)

슬라이드의 소제목은 "who attends to whom, and at what cost?"(누가 누구를 얼마의 비용으로 보는가)이고 불릿은 두 개입니다. "Patchify, then N blocks: AdaLN for t, joint or cross attention for text", "Full 3D attention by default: not because it is cheap, Flash attention". 하단 참조는 DiT(Peebles & Xie, ICCV 2023), MMDiT(Esser et al., ICML 2024), HunyuanVideo, Wan 2.1입니다.

![p20 원본 그림: noisy latent -> patchify -> N ≈ 10^5 tokens (5 s, 720p) -> x N blocks -> unpatchify -> velocity](figures/03_raw20_1.png)

**그림 블록별 읽기 (왼쪽에서 오른쪽).** (1) **noisy latent**: 노이즈가 섞인 VAE latent(시간 x 높이 x 너비 x 채널)가 겹쳐진 파란 사각형으로 그려집니다. (2) **patchify**: 작은 조각으로 잘라 토큰으로 만듭니다. 교수의 설명으로는 가로세로를 `3x3`으로 자르면 프레임당 9토큰이고 시간 축으로도 자를 수 있습니다(강의). (3) 회색 칸 줄 아래 "`N ≈ 10^5` tokens (5 s, 720p)": 토큰이 10만 개 안팎입니다(5.2절의 111,600과 일치). (4) 가운데 검은 테두리 상자 "x N blocks" 안에 위에서 아래로 **full 3D self-attention**(파랑), **text attention (joint / cross)**(회색), **MLP**(회색)가 쌓여 있고, 아래의 주황 "**AdaLN from t**"가 시간 `t`를 이 블록에 주입합니다. (5) **unpatchify**: 출력 토큰을 역순으로 합쳐 latent 모양으로 되돌립니다. (6) 주황 사각형 **velocity**: 이 모델의 출력은 노이즈가 아니라 **속도**입니다(flow matching).

![patchify 장난감 예: 4x4 latent를 2x2로 -> 4토큰, 프레임 3장이면 12토큰, 시간 패치 3이면 4토큰 (일)](figures/03_diag_patchify_toy.png)

**patchify를 손으로.** 퍼즐을 몇 조각으로 자를지 정하는 일이고, 조각이 작을수록 개수가 많아집니다. 왼쪽은 프레임 하나의 `4x4` latent(채널 생략)를 `2x2`로 잘라 토큰 4개를 만드는 모습입니다. 가운데는 프레임 3장이면 시간 패치 1일 때 `4x3 = 12`토큰, 오른쪽은 시간 패치 3(프레임 3장을 한 토큰으로)일 때 4토큰입니다. 12토큰은 점수 `12x12 = 144`쌍, 4토큰은 16쌍으로 9배 적습니다. 그러나 한 토큰 안에서 시간 해상도가 사라집니다. Wan은 패치 커널 `(1,2,2)`, 곧 시간 패치 1을 써서 `L = (1 + T/4) x H/16 x W/16`개의 시퀀스를 만듭니다(논문). 이미 VAE가 시간을 4배 줄였으므로 DiT에서 더 줄이지 않는 선택입니다. DiT 논문은 패치 크기 `p`를 반으로 하면 토큰이 4배, 계산량이 최소 4배가 된다고 하며 파라미터 수는 거의 변하지 않는다고 설명합니다(논문). 이것이 "토큰 수를 정하는 것은 VAE의 압축과 패치 크기의 곱"이라는 뜻입니다.

![Wan 논문 Fig. 9: Wan의 구조: Wan-Encoder -> N x DiT blocks(umT5 cross attention, timestep t) -> Wan-Decoder (논문)](figures/03_paper_wan_fig9.png)

Wan의 전체 구조를 논문이 그린 것입니다. 왼쪽의 입력 비디오가 Wan-Encoder를 거쳐 가운데 "N x DiT Blocks"에 들어가고, umT5가 텍스트("A panda is holding up a cardboard that says 'Wan2.1'")를 임베딩해 **Cross Attention**으로, "Timestep t"는 블록에 주입됩니다. "Diffusion Process"는 노이즈 latent가 DiT 블록 N개를 반복해 통과하며 점점 깨끗해지는 순환이고, 끝나면 Wan-Decoder가 영상을 복원합니다. 영상 토큰은 별도의 단계 없이 self-attention, cross-attention, FFN을 차례로 지나는 하나의 흐름 위에 있어서 앞의 한 블록 도식과 그대로 대응합니다. 이 그림은 슬라이드 p20의 일반화된 "patchify -> N blocks -> unpatchify" 도식의 한 구체 사례입니다.

![Wan형 비디오 DiT 한 블록의 텐서 모양 추적 (5초 720p 예, 일: 직접 정리 + 논문 구조)](figures/03_diag_dit_block.png)

**한 블록을 모양으로 읽기 (일 + 논문).** 한 블록은 영상 토큰이 네 단계를 차례로 지나는 공정입니다. 입력은 영상 토큰 `[111,600, D]`와 텍스트 토큰 `[512, D]`(umT5 출력 투영, 길이 512는 가정)입니다.

1. **AdaLN**: 시간 `t`는 임베딩을 거쳐 SiLU와 선형층으로 **여섯 개의 변조 파라미터**(scale, shift, gate 각각 2세트)를 만듭니다. 이것이 블록마다 LayerNorm 뒤의 scale/shift와 residual 앞의 gate로 쓰입니다. Wan은 이 MLP를 **모든 블록이 공유**하고 블록마다 편향(bias)만 따로 배우게 해 파라미터를 약 25% 줄이면서 같은 규모에서 성능이 좋아졌다고 보고합니다(논문).
2. **3D self-attention**: 영상 토큰 111,600개가 서로 모두를 봅니다(점수 `111,600 x 111,600`). 위치 정보는 3D RoPE로 줍니다. CogVideoX는 채널의 3/8, 3/8, 2/8을 각각 `x, y, t` 좌표의 1D RoPE에 배정하고, HunyuanVideo는 head 차원 128을 `(16, 56, 56)`으로 시간, 높이, 너비에 나눕니다(논문).
3. **텍스트 주입**: Wan은 cross-attention(query=영상 토큰, key/value=텍스트 토큰, 점수 `111,600 x 512`)을 씁니다.
4. **FFN**과 gate와 residual.

이 모양은 `[111,600, D]`로 끝까지 유지되어 마지막에 선형층과 언패치화로 속도 `v [31, 90, 160, 16]`을 냅니다.

**DiT 논문의 AdaLN-Zero (논문).** 쉽게 말해 블록을 처음에는 꺼진 상태로 시작하는 장치입니다. 위 gate를 `α`라 하면 DiT의 adaLN-Zero는 이 `α`(와 scale/shift)를 시간/조건 임베딩에서 회귀하고 **`α`를 0으로 초기화**해 모든 블록이 학습 시작 때 항등 함수가 되게 합니다. ResNet에서 마지막 정규화의 scale을 0으로 초기화하면 큰 모델 학습이 빨라진다는 관찰에서 따온 것이고, DiT는 이 변형이 cross-attention이나 in-context 방식보다 가장 좋았다고 보고합니다(DiT-XL/2가 ImageNet 256x256에서 FID 2.27). 장난감 예(일): 정규화된 값 `[-1, 1]`, `γ = 0.5, β = 0.2`이면 AdaLN 출력은 `x(1+γ)+β = [-1.3, 1.7]`이고, gate `α = 0`이면 이 블록의 출력은 잔차에 더해지지 않아 블록 전체가 항등입니다.

**왜 full 3D attention이 이제 가능한가.** 교수는 이 시기에 "트랜스포머가 판을 친 시대"가 왔고 factorize 없이 full 3D attention이 가능해진 것이 "되게 큰 변화"라고 말했습니다. 가능해진 이유는 둘입니다. (1) patchify와 3D VAE로 토큰 수를 `10^5` 수준으로 줄였습니다. (2) Flash attention 같은 효율적 구현이 나왔습니다(강의). 슬라이드의 "not because it is cheap"은 싸서가 아니라 감당할 수 있게 되어서 쓴다는 뜻입니다.

메모리로 보면 이렇습니다. 표준 구현은 모든 토큰 짝의 점수를 적은 `N x N` 점수 행렬을 메모리에 통째로 만들므로 `N = 111,600`이면 `1.2455 x 10^10`개 값이고, bf16으로 head 하나, 층 하나가 약 24.9GB입니다(일). Flash attention은 블록 단위로 계산해 이 행렬을 저장하지 않으므로 같은 결과를 훨씬 적은 메모리로 얻습니다. 계산량은 여전히 `O(N²)`입니다.

**flow matching 한 스텝 (일).** 한 걸음이 곧 모델 호출 한 번이라는 점을 숫자로 봅니다. 02장의 부호로 `X_0 = −1`(노이즈), `X_1 = 2`(데이터), `t = 0.5`이면 `X_t = 0.5`, 정답 `v = 3`입니다. 정확한 `v`로 `t = 0.5 -> 1`을 한 걸음(0.5)에 가면 `0.5 + 0.5·3 = 2.0 = X_1`입니다. `t = 0`에서 4걸음(0.25)이면 `−1 -> −0.25 -> 0.5 -> 1.25 -> 2.0`이고 모델 호출이 4번, 매번 111,600토큰 full attention입니다. **스텝 수 = 비용**이라는 말이 이것입니다(이상적인 직선 경로 가정; 실제는 02장의 reflow 논의).

**이 설계가 무엇을 강조하고 희생하나.** full 3D self-attention은 "시공간 어디든 직접 본다"는 표현력(큰 움직임, 장거리 일관성)을 **강조**하고 **연산량(`O(N²)`)을 희생**합니다. 영상 토큰끼리 먼저 모두 섞이므로 영상 내부의 일관성이 강해지고, 텍스트는 별도 단계(cross-attention 또는 joint attention)에서 주입됩니다.

**스스로 점검 (Axis 2)**
1. Q. 이 슬라이드의 출력은 노이즈인가 속도인가? A. 속도 `v`(flow matching).
2. Q. Wan의 패치 커널 `(1,2,2)`는 무엇을 뜻하나? A. 시간 방향은 나누지 않고(1) 공간을 `2x2`씩 한 토큰으로. 시퀀스 길이는 `(1+T/4) x H/16 x W/16`.
3. Q. 121프레임 720p의 토큰 수는? A. latent 31 x 45 x 80 = 111,600.
4. Q. "not because it is cheap"의 의미는? A. 싸서가 아니라 압축과 Flash attention 덕에 감당할 수 있게 되어 기본으로 쓴다는 뜻.
5. Q. AdaLN이 `t`를 주입하는 방식은? A. 시간 임베딩에서 scale, shift(, gate)를 회귀해 정규화된 활성에 곱하고 더한다.

**자주 헷갈리는 점.** full 3D attention은 싸지 않습니다. 이 모델의 출력은 노이즈가 아니라 속도입니다. DiT의 "블록"은 attention 하나가 아니라 [attention, (텍스트 attention), MLP]의 묶음입니다.

---
