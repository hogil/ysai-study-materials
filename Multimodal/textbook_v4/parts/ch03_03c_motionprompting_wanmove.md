**데모 페이지를 볼 때의 체크리스트 (필자의 제안).** 두 프로젝트 페이지를 열어 볼 기회가 있다면 다음을 확인해 보세요. (1) 궤적을 먼저 그린 뒤 영상이 생성되는 순서인지, 아니면 영상이 나오는 중에 궤적을 바꿀 수 있는지(전자가 open loop이고 이 장의 모든 데모가 전자입니다). (2) 같은 첫 프레임에 서로 다른 궤적을 주었을 때 결과가 어떻게 달라지는지(궤적이 움직임을 결정한다는 증거). (3) 궤적이 지나가는 곳의 외형이 일관되게 유지되는지(Wan-Move의 외형 feature 복제의 효과를 볼 수 있는 부분). (4) 궤적이 없는 영역은 모델이 어떻게 채우는지(희소한 신호에서 모델의 상상력이 드러나는 부분). 교수의 경고를 표의 언어로 옮기면 "데모의 마우스는 가운데 행(per frame, open loop)의 신호이지 맨 위 행(closed loop)의 신호가 아니다"입니다.


**다음 두 절을 위한 비교 틀.** 이제부터 두 논문이 같은 두 질문에 다른 답을 냅니다. 읽으면서 아래 네 칸을 채워 보세요. (1) 인코딩의 결과물이 영상의 어느 좌표계에 놓이는가(둘 다 `(T, H, W)` 격자). (2) 격자의 빈 칸이 0인가(둘 다 0). (3) 격자를 채우는 값이 이름표인가 외형인가(Motion Prompting은 무작위 이름표, Wan-Move는 첫 프레임의 feature). (4) 주입이 모델 바깥의 별도 가지인가 입력의 일부인가(ControlNet 가지 대 채널 concat). 이 네 칸의 대비가 9.6절의 비교표로 정리됩니다.


### 9.2 Motion Prompting (CVPR 2025 Oral): 궤적을 시공간 부피로 인코딩 (슬라이드 p35)

p34의 링크가 가리키는 첫 번째 논문이 Motion Prompting입니다. 논문은 텍스트만으로는 동작의 뉘앙스와 시간적 구성을 담기 어렵다는 문제에서 출발해, **공간적, 시간적으로 성기거나 촘촘한 움직임 궤적을 조건으로 하는 비디오 생성 모델**을 학습합니다. 이 궤적을 **motion prompt**라고 부르고, 사용자의 고수준 요청(예: "이 사람을 오른쪽으로 걷게 해 줘")을 상세한 반-촘촘한(semi-dense) 궤적으로 번역하는 과정을 motion prompt expansion이라 부릅니다(논문 초록). 기반 모델은 Google의 **Lumiere**(텍스트와 첫 프레임 조건으로 5초, 16fps 영상을 생성하는 사전학습 비디오 확산 모델)입니다. 학습 데이터는 **내부 데이터셋의 비디오 220만 개**를 기반 모델의 출력 크기인 `128x128`로 줄여 BootsTAP이라는 점 추적기로 영상당 **16,384개**의 궤적과 가림(occlusion) 예측을 추출한 것입니다. 저자들은 다양한 움직임으로 학습해야 더 강력하고 유연하다는 가설 아래 **영상을 따로 거르지 않았습니다**(논문). 이 맥락을 가지고 슬라이드의 그림을 읽겠습니다.

![p35 MotionPrompting (CVPR 2025 Oral): Track p ∈ R^{N×T×2} -> Rasterized Conditioning Signal, Track Embeddings (C-dim), Track condition c ∈ R^{T×H×W×C}](figures/03_p35.png)

슬라이드의 제목 아래 불릿 "Let's use trajectories"는 p33에서 이어지고, 하위 불릿 "**How to encode?**"가 이 슬라이드의 질문입니다. 왼쪽의 식은 **Track** `p ∈ R^{N×T×2}`이고 아래 세 줄은 "N: point trajectories(점 궤적의 수), T: frames(프레임 수), 2: 2D coordinates(2차원 좌표)"입니다. 맨 아래 빨간 상자는 **Track condition** `c ∈ R^{T×H×W×C}`입니다. 이 두 식 사이의 변환이 이 슬라이드의 모든 것입니다. 확대해서 식과 그림을 나누어 봅시다.

![p35 확대 (식): Track p ∈ R^{N×T×2}, N=점 궤적 수, T=프레임 수, 2=2D 좌표](figures/03_p35_crop_a.png)

식 하나를 문자 하나씩 다시 풉니다. 굵은 `p`는 배열 전체, 위첨자 `N`은 점의 개수, `T`는 프레임 수, 마지막 `2`는 `(x, y)` 두 좌표입니다. 예를 들어 점 10개를 81프레임 동안 추적하면 `p`는 `10 x 81 x 2 = 1,620`개의 숫자입니다. 여기에 가려진 프레임을 표시하는 가시성 `v`(`10 x 81`개의 0 또는 1)가 따라붙는데, 슬라이드에는 나오지 않지만 논문의 식 (1)에 쓰입니다. 이 작은 배열이 다음 그림의 큰 부피로 바뀌는 과정이 인코딩입니다.

**왼쪽 식의 읽기.** `p`는 점 궤적 전체를 담은 3차원 배열이고 `p[n, t] = (x_t^n, y_t^n)`은 `n`번째 점이 `t`번째 프레임에서 있는 좌표입니다. 논문은 추가로 **가시성(visibility)** `v ∈ {0,1}^{N×T}`를 정의합니다. 점이 화면 밖으로 나가거나 가려진 프레임에서는 0입니다. 슬라이드에는 `v`가 나오지 않지만 아래 식에서 중요해집니다(논문).

![p35 확대 (그림 전체): 추정된 궤적 부피(자동차 영상) -> rasterized conditioning signal -> track embeddings -> c ∈ R^{T×H×W×C}](figures/03_p35_crop_b.png)

**그림 읽기 (왼쪽에서 오른쪽).** 왼쪽 부피 "**Estimated Tracks**"는 `H x W`인 프레임을 시간축 `t` 방향으로 `T`장 쌓은 직육면체입니다. 자동차 영상에서 점 세 개(노랑, 하늘색, 빨강)의 궤적이 프레임을 가로질러 선으로 그려져 있습니다. 가운데 부피 "**Rasterized Conditioning Signal**"은 같은 크기의 **텅 빈 시공간 상자**이고, 각 점의 궤적이 지나는 위치에만 해당 색의 점이 찍혀 있습니다. "rasterize"는 선이나 점 같은 기하 정보를 격자(래스터) 위의 값으로 옮긴다는 뜻입니다. 오른쪽 빨간 상자 "**Track Embeddings (C-dim)**"의 노랑, 빨강, 하늘색 막대는 **궤적마다 하나씩 준비한 고유한 `C`차원 벡터**입니다. 노란 궤적에는 노란 벡터, 빨간 궤적에는 빨간 벡터를 쓴다는 대응입니다. 맨 아래 식 `c ∈ R^{T×H×W×C}`는 이 래스터화된 부피의 모양입니다.

**인코딩 절차 (논문 + 교수 설명).** 모델에 넣을 조건 `c`를 영(0)으로 초기화하고, 궤적 `n`이 시각 `t`에 지나는 위치에 그 궤적의 고유 임베딩 `φ_n ∈ R^C`를 씁니다. 식으로는 `c[t, x_t^n, y_t^n] = v[n,t]·φ_n`입니다. `v[n,t]`가 0이면(가려졌으면) 쓰지 않습니다. 좌표는 가장 가까운 정수로 반올림하고, 여러 궤적이 같은 시공간 위치를 지나면 임베딩을 **더합니다**. `φ_n`은 고정된 풀에서 무작위로 뽑은 벡터이며 궤적을 서로 구별하는 **이름표** 역할만 합니다. 빈 곳은 0입니다. 궤적이 완전히 촘촘하면 이 표현은 임베딩의 촘촘한 격자를 앞으로 휘어 놓은(forward warping) 것과 같다고 논문은 설명합니다. 교수도 "track마다 고유한 벡터를 준비해 이 벡터들을 그 track이 지나는 시공간 위치에 똑같이 붙여 놓는다, 빈 공간은 0"이라고 설명했습니다(강의).

![Motion Prompting의 인코딩 장난감 예: 트랙 2개, 시각 t=1, 3에서 지나는 칸에만 φ1, φ2를 씀 (논문 식 (1); 일: 직접 그린 도식)](figures/03_diag_motionprompting_toy.png)

장난감에서 볼 점은 세 가지입니다. 첫째, 조건 텐서의 대부분은 0입니다. 둘째, 같은 트랙은 시각마다 다른 칸에 같은 임베딩을 씁니다. 셋째, 두 트랙이 같은 칸에서 만나면 값이 더해져 어느 트랙인지의 구별이 흐려질 수 있지만 논문은 이를 허용하고 더하기로 처리합니다.

위 도식은 위 절차를 `6x6` 격자, 트랙 두 개, 프레임 4장으로 줄인 장난감입니다(일). 왼쪽은 트랙 `n=1`(`(0,1) -> (1,2) -> (2,3) -> (3,4)`)과 `n=2`(`(4,1) -> (3,2) -> (2,3) -> (1,3)`)의 (행, 열) 좌표와 각자의 임베딩 `φ_1, φ_2`입니다. 가운데는 시각 `t=1`의 조건 `c[1] ∈ R^{H×W×C}`로, 두 트랙이 그 시각에 있는 칸에만 `φ_1`(노랑), `φ_2`(파랑)이 쓰이고 나머지 34칸은 0입니다. 오른쪽 `t=3`에서는 두 트랙이 같은 칸 `(2,3)`을 지나므로 임베딩을 더합니다(시각에서는 칸 하나로 보임). 논문은 이런 충돌에서 임베딩을 더한다고 정의합니다.

![Motion Prompting 논문 Fig. 2: Conditioning Tracks. 추정된 트랙(왼쪽) -> T×H×W×C 시공간 부피(가운데) -> 트랙별 고유 임베딩(오른쪽) (논문)](figures/03_paper_motionprompting_fig2.png)

논문의 Fig. 2는 슬라이드 그림의 원본입니다. 캡션은 "학습 중에는 영상에서 추정한 트랙(왼쪽)을 `T×H×W×C` 시공간 부피(가운데)로 인코딩한다. 각 트랙은 고유한 임베딩(오른쪽)을 가지며 트랙이 방문하고 보이는 모든 위치에 쓰인다. 나머지는 0이다. 이 전략은 임의의 개수와 배치의 트랙을 인코딩할 수 있다"입니다. 마지막 문장이 이 방식의 장점을 한 줄로 요약합니다. **트랙의 개수나 모양이 어떻든 고정된 모양의 텐서 하나로 표현**되기 때문에 같은 모델이 트랙 1개부터 수천 개까지 처리할 수 있습니다.

**수치 예 (일).** 81프레임, `480x832`, `C=16`이면 `c`는 `81 x 480 x 832 x 16 = 517,570,560`개 값이고, 그 중 채워지는 곳은 트랙이 10개일 때 `10 x 81 = 810`칸입니다. 전체 시공간 격자 `81 x 480 x 832 = 32,348,160`칸의 약 **0.0025%**입니다. 즉 "아주 희소한 점 정보를 큰 텐서에 래스터화한다"는 구조입니다. 해상도와 `C`는 가정이고, 논문 모델 자체는 `128x128` 기반이라 실제 크기는 훨씬 작습니다.

**이 인코딩의 의미(강조와 희생).** 강조: 임의의 개수의 궤적을 **하나의 통일된 텐서**로 다루고, 궤적이 영상과 같은 `(T, H, W)` 격자에 정렬되므로 다음 절의 ControlNet이 자연스럽게 맞습니다. 희생: 궤적이 점 단위로 희소해서 정보 밀도가 낮고, 궤적에 "이 점이 어떤 외형인가"라는 정보가 없습니다(임베딩은 무작위 이름표일 뿐입니다). 모델은 첫 프레임과 텍스트를 보고 "그 위치에 무엇이 있는지"를 스스로 알아내야 합니다. 이 희생이 Wan-Move(9.4절)의 동기가 됩니다(필자의 해석).

> 🎓 강의 메모: 교수는 이 그림을 가리키며 "Track마다 고유한 임베딩 벡터"를 준비해 "지나는 시공간 위치에 붙여 놓는다"고 설명하고, 나머지는 0으로 둔다는 점을 짚었습니다.

**스스로 점검 (9.2)**
1. Q. Motion Prompting의 인코딩에서 빈 곳의 값은? A. 0.
2. Q. 궤적마다 임베딩이 필요한 이유는? A. 같은 시공간 부피에 여러 궤적이 섞이므로 서로를 구별하는 이름표가 필요하다.
3. Q. 두 궤적이 같은 시공간 위치를 지나면? A. 임베딩을 더한다(논문).
4. Q. `c`의 모양은? A. `T x H x W x C`.

### 9.3 Motion Prompting의 주입: ControlNet (슬라이드 p36)

![p36 MotionPrompting: How to inject? ControlNet! Original T2V model(잠금)과 Conditioning branch(trainable copy), zero convolution](figures/03_p36.png)

두 번째 질문 "How to inject?"의 답은 슬라이드에 크게 적힌 **"ControlNet!"**입니다. 8.2절에서 본 바로 그 방법을 비디오 모델에 쓴다는 선언입니다. 오른쪽의 큰 구조도가 그 작동 방식입니다. 확대해서 블록을 읽겠습니다.

![p36 확대: 왼쪽 Original T2V model(SD Encoder Block 1-4, SD Decoder Block 1-4, 자물쇠), 오른쪽 Conditioning branch(trainable copy)와 zero convolution, 맨 위 Track condition c](figures/03_p36_crop_a.png)

**그림 읽기.** 왼쪽 회색 열은 **Original T2V model**(원래의 사전학습 텍스트-비디오 모델)로, 위에서 아래로 Text Encoder와 Time Encoder(둘 다 자물쇠 = 고정)와 인코더 블록 `SD Encoder Block_1 (64x64)`, `_2 (32x32)`, `_3 (16x16)`, `_4 (8x8)`, 그리고 디코더 블록 `SD Decoder Block_4 (8x8)`, `_3`, `_2`, `_1 (64x64)`이 이어집니다. 각 블록의 우측 `x3`은 같은 블록이 세 번 반복됨을 뜻하고 자물쇠 아이콘은 **고정**을 뜻합니다. 해상도가 `64x64`에서 `8x8`로 줄었다가 다시 커지는 U-Net의 모래시계 구조입니다. 오른쪽 파란 점선 상자 "**Conditioning branch**"는 원본 **인코더** 블록들의 **trainable copy**(파랑)입니다. 맨 위 `c ∈ R^{T×H×W×C}`(9.2절의 Track condition)가 **zero convolution**을 통과해 원본의 입력("Input" 화살표)에 `+`로 더해지고 복사본에 들어갑니다. 복사본의 각 단계 출력은 오른쪽 열의 여러 **zero convolution** 박스를 거쳐 원본 **디코더**의 해당 블록으로 더해집니다(왼쪽을 향한 화살표). 이 그림의 블록 이름(SD Encoder Block 등)은 원래 ControlNet 논문이 Stable Diffusion에 적용한 도식에서 온 것으로 보이며, Motion Prompting의 기반 모델(Lumiere)의 실제 구조가 아니라 "ControlNet이 이렇게 붙는다"는 설명용으로 가져온 그림입니다(필자의 추정).

**왜 이 방식이 딱 맞는가 (강의).** 교수는 원본 비디오의 크기가 `(T, H, W)`이고 track condition `c`의 크기도 `(T, H, W)`로 **똑같이 생겼기** 때문에 ControlNet이 잘 맞는다고 설명했습니다. ControlNet은 원본 인코더를 복사해 조건을 입력으로 받는 구조라서 입력 모양이 같으면 복사본이 그대로 쓸 수 있습니다. 반대로 조건의 모양이 영상과 다르면(예: 한 벡터인 텍스트) 맞추는 별도 설계가 필요합니다.

**학습과 관찰 (논문).** 학습은 ControlNet 방식을 따릅니다. 조건 신호를 기반 모델의 인코더의 학습 가능한 복사본에 넣고 **표준 확산 loss**를 최적화합니다. 영상마다 임의 개수의 트랙을 균등 분포에서 뽑아 `c`를 만듭니다. 흥미로운 관찰이 세 가지 있습니다. (1) loss 값은 모델이 트랙을 얼마나 잘 따르는지와 상관이 없었습니다. (2) ControlNet처럼 "sudden convergence"가 일어났습니다. 모델이 조건을 완전히 무시하다가 짧은 스텝 동안 갑자기 완전히 따르게 됩니다. (3) 일반화가 강했습니다. 학습 때는 공간적으로 균등하게 뽑은 트랙만 봤는데 국소적으로 몰린 트랙, 학습 때보다 더 많거나 적은 개수의 트랙, 심지어 첫 프레임에서 시작하지 않는 트랙에도 일반화했습니다. 저자들은 이를 네트워크의 합성곱이 주는 귀납 편향과 다양한 궤적으로 학습한 덕이라고 가설합니다.

**비용.** 교수가 짚은 단점은 아키텍처가 **복사본만큼 두 배**이므로 크기, 메모리, 계산도 두 배라는 점입니다(강의). ControlNet은 일반적으로 복사본이 원본 인코더 크기와 같으므로 이 지적은 구조적으로 타당합니다.

**성능 (논문, DAVIS 검증셋 Table 1).** 트랙 수 `N=512`일 때 Motion Prompting은 PSNR 18.968, SSIM 0.583, LPIPS 0.229, FVD 688.7, EPE 4.055로 DragAnything(PSNR 15.055, FVD 1379.8, EPE 10.948)과 Image Conductor(PSNR 11.902, FVD 1966.3, EPE 30.734)보다 모든 지표에서 앞섭니다. EPE는 end-point error로 생성 영상에서 추적한 점이 지정한 궤적의 끝점과 얼마나 먼지(픽셀)입니다. 트랙이 적은 `N=1`에서는 EPE가 14.619로 DragAnything의 9.135보다 나쁘다는 점도 논문 표에 그대로 있습니다. 논문은 "각 방법이 서로 다른 기반 모델에서 학습되었음을 유의하라"고 적습니다(논문). 지표의 의미는 13절에서 정리합니다.

**스스로 점검 (9.3)**
1. Q. Motion Prompting의 주입 방식과 그것이 가능한 이유는? A. ControlNet. 원본 비디오와 track condition의 `(T, H, W)`가 같아 인코더를 복사해 같은 모양의 조건을 받을 수 있다.
2. Q. zero convolution은 어디에 있나? A. 조건 `c`의 입력 쪽과, 복사본 출력이 원본 디코더로 더해지는 각 연결부.
3. Q. 이 방식의 단점은? A. 복사본 때문에 모델 크기, 메모리, 계산이 대략 2배.
4. Q. 논문이 관찰한 "sudden convergence"는? A. 모델이 조건을 무시하다 짧은 구간에서 갑자기 완전히 따르게 되는 현상.

### 9.4 Wan-Move (NeurIPS 2025): 첫 프레임 feature를 궤적을 따라 복제 (슬라이드 p37)

![p37 Wan-Move (NeurIPS 2025): How to encode? duplicate first frame features. (a) Latent feature replication, vs. motion prompting: first frame feature vs. track embedding](figures/03_p37.png)

Wan-Move는 같은 두 질문에 **다르게** 답합니다. 이 슬라이드는 인코딩 질문의 답, **"duplicate first frame features"**(첫 프레임의 feature를 복제한다)를 보입니다. 왼쪽 그림은 Wan-Move 논문의 Fig. 2(a)이고 오른쪽 그림은 비교를 위해 가져온 Motion Prompting의 인코딩 그림인데 **Track Embeddings에 빨간 X 표시**가 있습니다. "vs. motion prompting: first frame feature vs. track embedding"이 이 슬라이드의 한 줄 결론입니다. 즉 Wan-Move는 궤적마다 무작위 이름표(track embedding)를 따로 만드는 대신 **첫 프레임에서 그 점이 가진 feature 자체**를 이름표로 씁니다.

![p37 확대 (왼쪽): (a) Latent feature replication. 위: 궤적이 있는 1+T 프레임, 아래: First frame feature를 H/f_s x W/f_s 격자의 궤적 위치로 복제](figures/03_p37_crop_a.png)

첫 프레임 앞면의 색칠된 세 칸(하늘색, 파랑, 분홍)이 세 궤적의 출발점입니다. 뒤쪽 프레임으로 갈수록 같은 색이 격자의 다른 칸에 나타나는 것이 복제된 feature가 궤적을 따라 이동하는 모습입니다. 색이 없는 칸은 0이라는 점을 잊지 마세요.

**그림 읽기 (왼쪽, Wan-Move Fig. 2a).** 위 부피 `H x W x (1+T)`는 사람이 움직이는 `1+T`개 프레임과 세 가지 색(하늘색, 파랑, 분홍)의 궤적선입니다. 화살표 **"Trajectory transfer"**는 이 픽셀 공간의 궤적을 **latent 공간으로 옮긴다**는 뜻입니다. 아래 부피는 VAE를 거친 latent 격자 `H/f_s x W/f_s x (1+T/f_t)`입니다(`f_s`: 공간 압축 배수, `f_t`: 시간 압축 배수). 앞면의 격자 **First frame feature**에 색칠된 칸(궤적의 출발점)이 있고, 화살표 **"Feature replication"**을 따라 이 칸의 feature가 뒤쪽 프레임들의 **궤적 위치 칸에 복제**되어 같은 색으로 칠해집니다. 색칠되지 않은 칸은 0입니다.

![p37 확대 (오른쪽): Motion Prompting의 인코딩 그림에 Track Embeddings 항목이 X로 지워짐](figures/03_p37_crop_b.png)

오른쪽 확대에서는 9.2절의 그림을 그대로 가져와 **Track Embeddings(노랑, 빨강, 하늘색 막대)에 두꺼운 빨간 X**를 쳤습니다. "이 별도 임베딩이 필요 없다"는 뜻입니다. Wan-Move에는 궤적마다 준비해야 하는 이름표가 없고, 대신 영상 자체의 첫 프레임 latent가 이름표 역할을 합니다.

**논문의 정확한 수식 (논문).** 먼저 I2V 모델이 이미 쓰는 조건을 정의합니다. 첫 프레임 `I`와 0으로 채운 나머지 프레임을 VAE에 넣어 `z_image = E(concat[I, 0_{T×H×W×3}]) ∈ R^{(1+T/f_t)×(H/f_s)×(W/f_s)×C}`를 얻습니다. 궤적 `p ∈ R^{(1+T)×2}`(`p[n] = (x_n, y_n)`)를 latent 좌표로 옮기는 식은

`p̃[n] = p[n]/f_s` (n = 0), `p̃[n] = Σ_{i=(n−1)f_t+1}^{n·f_t} p[i] / (f_t·f_s)` (1 ≤ n ≤ T/f_t).

첫 프레임의 위치는 공간 배수 `f_s`로 나눈 값이고, 그 뒤 latent 프레임 `n`의 위치는 해당하는 `f_t`개 픽셀 프레임의 평균 위치를 `f_s`로 나눈 값입니다(4프레임이 한 latent로 묶이므로 평균). 그리고 복제는

`z_image[n, p̃[n,0], p̃[n,1], :] = z_image[0, p̃[0,0], p̃[0,1], :]` (n = 1, ..., T/f_t).

첫 latent 프레임의 궤적 출발점 feature를 뒤 프레임들의 궤적 위치 칸에 **그대로 덮어씁니다**. 여러 점이 같은 위치에서 만나면 한 궤적의 feature를 무작위로 선택합니다. 이 연산은 새 모듈 없이 이미 있는 조건 feature `z_image`를 갱신하기만 합니다.

**왜 이게 통하나 (논문의 논리).** 논문은 VAE의 **translation equivariance(평행이동 등변성)**를 근거로 듭니다. "I2V는 첫 프레임을 움직이는 것이고 궤적은 이후 프레임에서의 물체 위치이므로, 궤적 위치의 latent feature는 첫 프레임의 그 점의 feature와 매우 비슷해야 한다"는 것입니다. 사람 손이 오른쪽으로 이동했다면 새 위치의 손 모양 latent는 원래 위치의 손 latent와 거의 같습니다. 그러니 "이 점이 이 모양이었다"는 외형 정보를 새 위치에 직접 심어 모델에게 "여기에 이게 와야 한다"고 알려 주는 셈입니다. 이것이 Motion Prompting과의 결정적 차이입니다(무작위 이름표 대 외형 feature).

![Wan-Move의 latent feature replication 장난감 예: 6x6 latent, 점 A가 4개 latent 프레임에서 이동 (논문 식 (3)의 단순화; 일: 직접 그린 도식)](figures/03_diag_wanmove_toy.png)

**장난감 예 (일).** 위 도식은 `6x6` latent, 추적점 `A`, 4개 latent 프레임을 그린 것입니다. 첫 칸(왼쪽 첫 패널)에서 `A`의 feature가 `(1,1)`칸에 있고, 궤적이 `(2,2) -> (3,3) -> (4,4)`로 이동합니다. 다음 세 패널의 **조건 latent 프레임**에서는 `A`의 첫 프레임 feature가 해당 프레임의 궤적 위치 칸에 복제되고(빨강, 점선은 이전 위치) 나머지 칸은 모두 0입니다.

**수치 예 (일).** `f_s = 8`, `f_t = 4`, 81프레임, `480x832`라 하면 latent 격자는 시간 `1 + 80/4 = 21`, 공간 `480/8 = 60`, `832/8 = 104`로 `21 x 60 x 104 = 131,040`칸입니다. 한 궤적이 latent 프레임마다 지나는 위치는 21개이므로 `N = 10`이면 최대 `210`칸만 채워지고(약 **0.16%**) 나머지는 0입니다. 희소한 궤적을 조밀한 텐서로 표현한다는 점은 Motion Prompting과 같지만, 채워지는 값이 **트랙별 고유 임베딩이 아니라 첫 프레임의 해당 위치 feature**라는 점이 다릅니다.

> 🎓 강의 메모: 교수는 "첫 프레임의 VAE feature를 가져다 이후 같은 궤적 위치에 덮어쓰기하고, 그렇게 생성하면 결과가 잘 나오도록 학습한다. 각 궤적마다 준비해야 했던 노랑, 빨강, 파랑 벡터를 미리 준비할 필요가 없다"고 설명했습니다.

**스스로 점검 (9.4)**
1. Q. Wan-Move가 궤적 인코딩에 쓰는 것과 Motion Prompting의 차이는? A. Wan-Move는 첫 프레임 latent feature를 궤적 위치에 복제하고, Motion Prompting은 궤적마다 무작위 고유 임베딩을 래스터화한다.
2. Q. 궤적을 latent 좌표로 옮길 때 시간 방향은 어떻게 처리하나? A. 한 latent 프레임에 해당하는 `f_t`개 픽셀 프레임의 위치 평균을 `f_s`로 나눈다.
3. Q. 복제가 통하는 논리는? A. VAE의 평행이동 등변성: 이동한 위치의 latent는 첫 프레임의 해당 점 latent와 비슷하다.
4. Q. `N=10`, 21 latent 프레임, `60x104` 격자에서 채워지는 비율은? A. `210/131,040 = 0.16%`.

### 9.5 Wan-Move의 주입: concat, 보조 모델 없음 (슬라이드 p38)

![p38 Wan-Move (NeurIPS 2025): How to inject? -> concat, i.e., no aux model. Noisy feature(uncond), Condition feature(cond), DiT blocks](figures/03_p38.png)

주입 질문의 답이 한 줄로 적혀 있습니다. **"-> concat, i.e., no aux model"**(이어 붙이기, 곧 보조 모델이 없다). 아래 그림은 Wan-Move의 학습 파이프라인(논문 Fig. 2b)의 일부를 가져온 것이고 위에 큰 글씨로 **uncond**와 **cond**가 덧씌워져 있습니다. 확대해서 읽겠습니다.

![p38 확대: 0-padding frames -> VAE Enc.(❄) -> Latent feat. replication -> Condition feature(cond). Noisy feature(uncond)와 Concat -> DiT blocks -> VAE Dec.(❄) -> Generated video](figures/03_p38_crop_a.png)

**그림 읽기.** 왼쪽 아래 "**0-padding frames**"는 첫 프레임(사람 그림)과 나머지를 0으로 채운 프레임들입니다. 이것이 "**VAE Enc.**"(눈송이 = 고정)를 거쳐 첫 프레임 feature가 되고, "**Latent feat. replication**" 상자(위의 작은 그림이 9.4절의 (a)와 같은 연산)에서 궤적을 따라 복제되어 아래 격자 "**Condition feature**"가 됩니다(슬라이드 위에 `cond` 라벨). 위쪽 부피 "**Noisy feature**"는 노이즈가 섞인 latent이고 슬라이드 위에 `uncond` 라벨이 있습니다. 두 feature가 **Concat**으로 이어 붙어 **DiT blocks**(Timesteps `t`를 받음)에 들어가고, "VAE Dec."(역시 고정)가 최종 "Generated video"를 냅니다.

**`uncond`와 `cond` 라벨의 의미.** 이 두 단어는 원 논문 그림에는 없는 **교수가 얹은 주석**입니다. 해석은 이렇습니다. 노이즈 feature(`uncond`)는 궤적 정보가 **없는** 쪽, condition feature(`cond`)는 궤적 정보를 **담은** 쪽입니다. classifier-free guidance의 조건/무조건 분기를 뜻한다고 읽는 것은 근거가 약하고, 논문도 CFG를 이 그림에서 언급하지 않습니다(이전 판본의 검증 지적을 반영한 정정). 논문 텍스트는 이 구조를 "인기 I2V 모델이 잡음 latent `x_t`와 첫 프레임 조건 feature `z_image`를 **채널 방향으로 concat**한다"는 것을 그대로 따른다고 설명합니다(논문). 따라서 "채널 방향"이라는 구체는 논문에 근거가 있습니다.

![I2V와 모션 조건의 공통 틀: 잡음 latent와 조건 latent를 채널 방향으로 이어 붙임 (논문 + 일: 직접 그린 도식)](figures/03_diag_i2v_concat.png)

앞(7.4절)에서 본 이 도식이 Wan-Move의 틀과 같습니다. 오른쪽의 노랑(잡음 latent), 회색(마스크), 주황(조건 latent) 세 상자가 채널 방향으로 이어 붙습니다. Wan-Move는 이 중 주황 조건 latent의 빈 프레임(0 채움)에 **궤적을 따라 첫 프레임 feature를 심어 넣는 것** 하나만 바꿉니다. 그래서 **새 모듈이 없습니다**(no aux model). 입력 채널 수도 이미 I2V 모델이 가진 것과 같으므로 모델 구조를 한 줄도 바꾸지 않고 기존 DiT를 파인튜닝해서 쓸 수 있습니다. 논문의 말로는 "보조 모션 인코더와 융합 모듈이 일으키는 신호 열화와 학습의 어려움을 피한다"(논문).

**ControlNet과의 비교 (교수의 비교, 강의).** Motion Prompting은 ControlNet이라 모델이 두 배인 반면, Wan-Move는 복제한 feature를 **concat해서 한 모델로 태우므로** 네트워크가 더 작고 계산이 적습니다. 교수는 "제 생각엔 이게 조금 더 낫다고 생각하지만 아직 다양한 방법이 시도되는 중이니 목표에 맞게 골라 쓰라"고 했습니다. 이 의견은 교수의 판단이며 논문의 정량 비교는 9.6에서 봅니다.

**이 설계가 의미하는 것 (강조와 희생).** 강조: 모션 신호가 **영상 latent와 같은 좌표계에서 외형 정보와 함께** 들어가므로 "이 위치의 이 모양이 저 위치로 간다"는 세밀한 지시가 가능합니다. 단순함(구조 변경 없음). 희생: 모션 정보가 **조건 latent 채널 안에서만** 전달되므로 모션의 강도를 따로 조절하는 별도 경로가 없고(필자의 추정), 첫 프레임 feature에 의존하므로 새로 등장하는 물체나 첫 프레임에 없던 내용의 움직임은 표현하기 어렵습니다(필자의 추정).

**스스로 점검 (9.5)**
1. Q. Wan-Move가 "보조 모델이 없다"는 것은 무슨 뜻인가? A. ControlNet 같은 별도 branch나 모션 인코더 없이, 이미 있는 I2V의 조건 feature를 갱신해 잡음 feature와 concat해 DiT 하나로 처리한다.
2. Q. 슬라이드 p38의 `uncond/cond`를 CFG 분기로 읽으면 안 되는 이유는? A. 원 논문 그림의 라벨이 아니라 교수가 두 입력 텐서에 붙인 주석이고, 논문도 CFG를 언급하지 않기 때문.
3. Q. concat은 어느 축 방향인가? A. 채널 방향(논문).

### 9.6 Wan-Move의 학습과 두 방법 비교 (슬라이드 p39)

![p39 Wan-Move (NeurIPS 2025) training: Fine-tune DiT blocks. (a) Latent feature replication, (b) Training pipeline of Wan-Move](figures/03_p39.png)

마지막 슬라이드는 **학습**을 보입니다. 불릿은 한 줄, **"Fine-tune DiT blocks"**(DiT 블록들을 파인튜닝한다)이고 그림의 빨간 상자가 DiT blocks를 강조하며 불꽃(🔥) 아이콘이 있습니다.

![p39 확대: (a) 복제, (b) Training pipeline: Original video -> VAE Enc.(고정) -> +Noise -> Noisy feature, 0-padding frames -> VAE Enc. -> Latent feat. replication -> Condition feature, Concat -> DiT blocks(🔥) -> VAE Dec.(고정)](figures/03_p39_crop_a.png)

**그림 읽기.** (b)의 위 줄은 **정답 영상**의 경로입니다. "Original video"가 VAE Enc.(눈송이)를 거쳐 `+Noise`가 더해져 "Noisy feature"가 됩니다. 아래 줄은 **조건** 경로입니다. "0-padding frames"(첫 프레임만 실제 영상, 나머지 0)가 VAE Enc.를 거쳐 첫 프레임 feature가 되고 "Latent feat. replication"을 거쳐 "Condition feature"가 됩니다. 두 feature가 Concat으로 이어져 "Timesteps"와 함께 **DiT blocks**(불꽃 = 학습)에 들어가고, 출력은 VAE Dec.(눈송이 = 고정)를 거쳐 영상이 됩니다. 학습 대상은 DiT 블록뿐이고 VAE 인코더와 디코더는 고정입니다. 훈련 목표는 flow matching 손실(논문: `L_FM = E‖v_θ(x_t, t, c) − v_t(x_t)‖²`, 02장과 같음)입니다.

![Wan-Move 논문 Fig. 2: (a) 궤적 -> latent feature replication, (b) 학습 파이프라인 (논문)](figures/03_paper_wanmove_fig2.png)

논문의 원 그림도 같은 구성이며 캡션이 요점을 정리합니다. "(a) 모션 안내를 주입하기 위해 점 궤적을 영상에서 latent 공간으로 옮기고, 이후 zero-padded 프레임들에 궤적을 따라 첫 프레임 feature를 복제한다. (b) Wan-Move는 기존 image-to-video 생성 모델 위에서 학습되며, 효율적인 latent feature replication으로 condition feature를 갱신한다. 기반 모델의 CLIP 이미지 인코더와 umT5 텍스트 인코더는 단순화를 위해 생략했다." 즉 텍스트와 이미지 조건은 기반 모델이 그대로 처리하고 모션 조건만 이 한 줄이 더해집니다.

**학습 설정 (논문).** 기반 모델은 **Wan-I2V-14B**입니다. 학습 데이터는 2단계 필터링(사람이 1,000개를 라벨링해 학습한 시각 품질 점수 모델 + 첫 프레임과 나머지 프레임의 SigLIP feature 코사인 유사도로 안정성 확인)을 거친 **720p 영상 200만 개**입니다. 출처는 Panda70M 0.56M, Pixabay 0.42M, Pexels 0.25M, YouTube 0.75M이고 캡션은 Qwen2.5-VL이 모션과 카메라 중심으로 작성합니다. 궤적은 CoTracker가 `32x32` 격자의 점을 추적한 것이고, 매 학습 스텝마다 확률 **5%로 궤적을 쓰지 않고(`k=0`)** 95%로 `1~200`개의 궤적을 균등하게 뽑습니다. 5% 드롭은 모델의 **원래 I2V 능력을 보존**하기 위한 장치이고, CoTracker가 구분하는 가려진 궤적은 제외하고 **보이는 궤적에만** 복제합니다.

**결과 (논문 Table 1).** MoveBench(1,018개 영상, 81프레임, 54개 내용 범주)에서 Wan-Move는 FID 12.2, FVD 83.5, PSNR 17.8, SSIM 0.64, EPE 2.6으로 ImageConductor(FID 34.5, FVD 424.0, EPE 15.6), LeviTor(18.1, 98.8, 3.4), Tora(22.5, 100.4, EPE 3.3), MagicMotion(17.5, 96.7, 3.2)보다 모든 열에서 앞섭니다. 또 사용자 연구에서 5초 480p 영상의 모션 제어력이 상용 Kling 1.5 Pro의 Motion Brush에 필적한다고 보고합니다. **주의**: Motion Prompting과 Wan-Move의 숫자는 서로 다른 벤치마크(DAVIS 대 MoveBench)에서 나온 것이라 직접 비교할 수 없습니다.

**두 방법 한눈에 비교.**

| | Motion Prompting | Wan-Move |
|---|---|---|
| Encode | 궤적별 무작위 고유 임베딩 `φ_n`을 `(t,x,y)`에 래스터화, `c ∈ R^{T×H×W×C}` | 첫 프레임 latent feature를 궤적 위치에 복제(`z_image` 갱신) |
| Inject | ControlNet(복제 branch + zero conv) | 채널 concat, 보조 모델 없음 |
| 학습 대상 | ControlNet 복사본(기반 Lumiere는 고정) | DiT 블록 파인튜닝(Wan-I2V-14B) |
| 장점 | 임의의 궤적을 이름표로 구별해 표현, 기반 모델 완전 보존 | 모델이 작고 계산이 적음(교수 의견), 외형 정보 포함, 기존 I2V 구조 그대로 |
| 단점 | 모델/메모리/계산 2배(교수), 궤적에 외형 정보 없음 | 모션 조건이 I2V 조건 latent에 의존, DiT 파인튜닝으로 기반 모델이 바뀜(필자의 추정) |
| 논문 평가 | DAVIS: N=512에서 PSNR 18.97, EPE 4.06 | MoveBench: FID 12.2, EPE 2.6 |

> 🎓 강의 메모: 교수는 이 방법이 "프리트레인된 비디오 모델을 가져다가 그냥 파인튜닝"하는 것이라고 설명했고, 두 방법의 장단점은 목표에 따라 다르니 비교해서 고르라고 했습니다.

**스스로 점검 (9.6)**
1. Q. Wan-Move에서 학습되는 부분과 고정된 부분은? A. DiT 블록은 학습, VAE 인코더/디코더는 고정(기반 모델의 텍스트/이미지 인코더도 그대로).
2. Q. 학습 중 5% 확률로 궤적을 빼는 이유는? A. 모델의 원래 I2V 능력을 보존하려고(논문).
3. Q. 두 논문의 성능 숫자를 직접 비교할 수 있나? A. 없다. 평가 데이터가 DAVIS와 MoveBench로 다르고 기반 모델도 다르다.
4. Q. Motion Prompting과 Wan-Move를 encode/inject 틀로 한 줄씩 요약하라. A. MP: 무작위 이름표 래스터화 + ControlNet. WM: 첫 프레임 feature 복제 + concat.

**자주 헷갈리는 점 (9절).** (1) 궤적은 **미리 다 준** open loop 신호입니다(실시간 입력이 아님). (2) Motion Prompting의 track embedding은 외형 정보가 아니라 이름표입니다. (3) "보조 모델이 없다"고 해서 학습이 필요 없다는 뜻이 아닙니다(DiT를 파인튜닝). (4) 슬라이드의 `uncond/cond`는 CFG의 두 분기가 아닙니다.

---
