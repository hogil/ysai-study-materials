![p11 Explicit memory. Latent Spatial Memory for Video World Models. 위: RGB 점 구름 기반 Spatial Memory(3D Reconstruction, Render, Encode, Autoregressive Update), 아래: Latent Spatial Memory(Construct, Readout, Autoregressive Update), Figure 2 캡션](figures/13_p11.png)

**이 슬라이드가 말하는 것.** 제목 "Explicit memory"는 그대로이고 부제는 논문 제목 **"Latent Spatial Memory for Video World Models"**(LSM-World 논문, arXiv 2606.09828, 2026-06)다. 슬라이드는 이 논문의 **Figure 2 한 장**을 통째로 붙였다. **위쪽 그림**은 p9에서 본 명시적 메모리의 기본 흐름이고, **아래쪽 그림**은 같은 일을 **latent 공간에서** 하는 개선판이다. 요점은 **"명시적 메모리도 3D를 RGB 점으로 둘 필요는 없고, VAE latent를 3D 위치에 걸어 둘 수 있다"** 는 것이다. 슬라이드 11은 명시적 계열의 **최신 개선**을 보여 주는 쪽이다. (슬라이드 이미지)

**이름에 대한 보충 (논문 초록, 이번 갱신).** 이 논문의 초록은 방법 이름을 **Mirage**라고 부른다("a latent-space spatial memory framework"). 본문이 LSM-World라고 적은 방법과 같은 논문이므로, p9 슬라이드의 "Mirage"는 다른 논문이 아니다. (논문 초록)

![p11 슬라이드 안의 그림(PDF에서 그대로 뽑음): 위 Spatial Memory for Video World Models, 아래 Latent Spatial Memory for Video World Models (Ours), 캡션](figures/13_p11_img_1.png)

**그림 읽기 (위쪽, 기존 방식).** 두 그림의 차이를 한마디로 하면, 위쪽은 3D 메모리를 읽을 때마다 "사진으로 그렸다가 다시 압축"하고, 아래쪽은 처음부터 압축된 값을 3D에 걸어 두고 바로 읽는다. **위쪽부터 보자.** 건물 사진 -> **Encode** -> latent 격자(파랑). 위쪽 **3D Reconstruction**(빨강) 화살표가 사진을 **Spatial Memory**(RGB 점 구름)로 만든다. 메모리에서 **Render**(빨강)해 **픽셀 해상도의 영상**(구멍이 뚫린 건물)을 만들고, 이것을 다시 **Encode**(빨강)해서 latent로 바꾼 뒤 **Decode**해 새 프레임을 얻는다. **Autoregressive Update**(점선)는 새 프레임을 메모리에 더한다. **아래쪽(제안, Ours):** 사진 -> **Encode** -> latent 격자 -> **Construct**(초록, 3D 위치에 latent를 걸어 만든다) -> **Latent Spatial Memory**(색이 입혀진 3D 점, 각 점이 RGB가 아니라 **latent 특징**을 들고 있음) -> **Readout**(초록, 목표 카메라 격자에 **latent 해상도로 바로 투영**) -> latent 격자(회색) -> **Decode** -> 새 프레임. 위쪽과 달리 **"Render -> Encode" 두 단계가 사라졌다.** 캡션 설명: "**위**: 기존 시스템은 메모리를 색 있는 점으로 저장하고 조건을 줄 때마다 래스터화-인코딩의 왕복 비용을 낸다. **아래**: latent 공간 메모리는 world-space 위치에 latent 특징을 저장하고 **단 한 번의 latent 해상도 투영**으로 읽어, 매 단계의 픽셀 공간 우회를 없애며 **캐시 크기를 VAE 압축률의 제곱만큼 줄인다**." (슬라이드 이미지, 논문)

![논문 그림(Latent Spatial Memory, Fig. 2 전체): (a) RGB 점 구름 메모리, (b) latent 공간 메모리(Ours), (c) 파이프라인 프로파일링 막대그래프(Spatia, Voyager, Vmem, Gen3C, Ours의 FPS와 단계별 지연)](figures/13_paper_lsm_fig2.png)

**논문 전체 그림에서 슬라이드에 없던 (c) 읽기.** 슬라이드는 (a), (b)만 가져왔지만 논문 그림에는 오른쪽에 **(c) Pipeline Profiling** 막대그래프가 있다. 막대의 높이는 **프레임당 지연(s/frame)** 이고, 각 막대는 **Memory Init**(빨강), **Memory Render**(청록), **Diffusion Process**(진한 파랑)로 쌓여 있다. 막대 위 숫자는 FPS다. 비교 시스템은 Spatia(0.16 FPS), Voyager(0.07 FPS), Vmem(0.13 FPS), Gen3C(0.35 FPS)와 **Ours(0.74 FPS)** 다. 기존 시스템에서는 **메모리를 만들고 렌더하는 시간이 전체의 큰 몫**임이 보인다. 이것이 캡션이 말한 "**명시적 메모리 유지가 효율의 주된 병목**"이다. (논문 그림 읽기, 숫자는 그림 위에 인쇄된 값)

![(일: 직접 계산, 토이) 왜 latent 메모리는 가벼운가: 프레임 한 장당 저장 원소 수와 읽기 방식](figures/13_diag_latent_vs_rgb.png)

**토이 계산으로 읽기.** "VAE 압축률의 제곱만큼 줄인다"는 말은, 메모리에 저장하는 점의 개수가 확 줄어든다는 뜻이다. 숫자로 보자. 프레임이 640 x 352(가정, Context-as-Memory가 쓰는 해상도)이고 VAE의 공간 stride가 s = 8이라고 하자. RGB 점 구름은 **픽셀마다 점**이므로 225,280개다. latent 메모리는 **latent 격자 칸마다 점 하나**이므로 80 x 44 = 3,520개다. 비율은 225,280 / 3,520 = **64 = 8^2 = s^2**이다. 더 중요한 것은 읽기다. RGB 메모리는 읽을 때마다 **픽셀 해상도로 렌더 -> VAE로 인코딩**을 해야 하고, 이때 VAE 재구성 오차와 분포 불일치가 섞인다. latent 메모리는 **이미 latent이므로 목표 카메라 격자에 투영만** 하면 된다. 논문은 이 설계로 **엔드투엔드 최대 10.57배 빠르고, 3D 캐시의 GPU 메모리가 최대 55배 적다**고 보고한다(논문 초록). 이 숫자는 논문 자체 비교의 결과이므로 조건(베이스라인, 해상도)을 모르고 일반화하면 안 된다. s = 8은 이 토이의 가정이다. (일, 논문)

**LSM-World의 읽기-쓰기를 식으로(논문).** 말로 먼저 하면, 메모리는 "3D 위치마다 latent 값을 하나씩 적어 둔 장부"다. 새 장면은 장부에 적고(쓰기), 목표 카메라에서 보이는 칸은 장부에서 읽는다(읽기). 장부는 M = {(p_i, f_i)}이며 p_i는 3차원 좌표, f_i는 C차원 latent 특징이다. 동작은 네 가지다.
- **쓰기**: latent 프레임 z, 깊이 D, 카메라 내부 K, 포즈 E가 주어지면 각 latent 칸 (u, v)를 역투영 `p_uv = π^{-1}(u, v, D(u, v); K, E)`로 3D에 올리고 그 칸의 latent `F_uv = z[:, v, u]`를 붙인다. 칸 하나를 깊이만큼 뒤로 밀어 3D 점으로 만들고 그 칸의 latent를 점에 붙인다는 말이다.
- **읽기**: 목표 카메라에 모든 점을 투영해, 각 목표 칸에서 **가장 앞 점(z-buffer, 깊이가 최소인 점)** 의 latent를 가져온다. 점이 없는 칸은 0으로 채우고 **가시성 마스크 m^t**를 함께 만든다. 마스크가 있어 "진짜 안 보이는 곳"과 "값이 0인 곳"을 구별한다.
- **조건 주입**: 읽은 latent와 마스크를 **ControlNet 스타일 측면 가지**로 비디오 확산 백본에 넣는다.
- **갱신**: 청크를 생성한 뒤 깊이와 카메라를 feed-forward 재구성기로 추정하고, **움직이는 물체와 하늘을 제외**해 정적 구조만 메모리에 더한다 `M <- M U {(p_uv, F_uv)}`.

즉 이 방법은 **명시적 계열의 정적 가정**을 그대로 가지고 있다. (논문)

![논문 그림(Latent Spatial Memory, Fig. 3): LSM-World 개요. Initialization(VAE, Depth Estimation), Chunk 1, 2, N (Denoise, Readout, Write), 아래 Latent Spatial Memory가 시간 t0, t1, t2, tN으로 자란다](figures/13_paper_lsm_fig3.png)

**그림 읽기.** 이 그림은 메모리가 청크마다 자라는 모습이다. 왼쪽 **Initialization** 칸에서 첫 프레임이 **VAE**로 latent가 되고 **Depth Estimation**으로 깊이가 추정되어(두 개의 컬러 맵) 아래 초록 띠 **Latent Spatial Memory**의 첫 점 구름(t0)이 만들어진다. 오른쪽으로 **Chunk 1, Chunk 2, ..., Chunk N**이 이어진다. 각 청크 상자는 윗줄에 목표 카메라 궤적과 입력 프레임들, 가운데 **Denoise**(확산 생성), 아랫줄 **Readout**(초록 위 화살표, 메모리에서 읽기)과 **Write**(주황 아래 화살표, 메모리에 쓰기)로 구성된다. 아래 초록 띠는 점 구름이 t0, t1, t2, tN으로 갈수록 **커지는 모양**(무지개색 점 = 서로 다른 latent 특징)이다. 맨 오른쪽 사진들이 생성된 프레임이다. 핵심은 메모리의 생애 중 **쓰기(write)와 읽기(read)가 청크마다 한 번씩 번갈아** 일어난다는 것이다. 이 "청크 단위 읽기-쓰기 순환"은 MosaicMem(80프레임 청크)도 LiveWorld도 같다. 단 LSM-World는 **삭제 규칙**(잊기)은 이 읽은 범위에서 확인하지 못했다(확인 불가). (논문)

> 🎓 강의 메모: 교수는 이 쪽을 "위쪽은 RGB를 기준으로 설명했는데, 이미지 모델이든 비디오 모델이든 다 VAE를 써서 latent를 쓰잖아요. 가운데 있는 것은 VAE로 인코드해 둔 latent들을 **위와 똑같이 3D로 늘어놓은 것**"이라고 설명했다. 즉 RGB 대신 latent를 3D에 올린 explicit memory의 변형이다. (강의)

![p12 Explicit memory. LiveWorld: Simulating Out-of-Sight Dynamics in Generative Video World Models. 왼쪽: Evolution of Monitor 2, Monitor 1, Evolved World States, Target Trajectory, Render Results. 오른쪽: Dynamic Entities Evolution, Static Environment Accumulation, State Adapter + Video Diffusion Transformer](figures/13_p12.png)

**이 슬라이드가 말하는 것.** 이 슬라이드도 논문 그림 두 장(왼쪽 큰 사례 그림, 오른쪽 시스템 전체 그림)이 전부다. 부제 **LiveWorld: Simulating Out-of-Sight Dynamics in Generative Video World Models**(arXiv 2603.07145)가 이 쪽의 핵심을 말한다. **시야 밖(out-of-sight)에서 일어나는 변화**를 시뮬레이션한다는 것이다. 슬라이드 10쪽의 명시적 메모리의 단점(움직이는 물체)을 **명시적 계열 안에서 푼 시도**다. 교수도 이 쪽을 "한계를 조금 해소하려 한 explicit 하나 더"라고 소개했고, 결과 영상은 보지 못했다고 밝혔다. 이 쪽은 슬라이드의 그림이 아주 빽빽해서 아래에서 **확대 네 장**으로 나누어 읽는다. (슬라이드 이미지, 강의)

**먼저 LiveWorld가 푸는 문제를 말로.** 소파 옆에서 강아지가 걷고 있었는데 카메라를 돌렸다가 돌아왔더니, 강아지가 그 자리 그 자세로 멈춰 있다고 하자. 현실이라면 그 사이에 강아지는 다른 곳으로 갔을 것이다. 기존 비디오 세계 모델은 **세계가 관찰자 시야 안에서만 변한다**고 암묵적으로 가정한다. 물체가 시야를 벗어나면 그 상태는 메모리에 **"얼어붙은" 채** 남고, 돌아가도 **그 사이에 일어났어야 할 일**이 반영되지 않는다. LiveWorld는 이것을 **out-of-sight dynamics** 문제로 이름 붙이고 풀려 한다. (논문)

> 🎓 강의 메모: 교수는 이 쪽을 "익스플리시트 하나 더"라고 소개하며 오른쪽의 Dynamic Entity Evolution을 가리켰다. "SLAM을 쓴다고 되어 있는데, 비디오를 생성하고 있는 와중에 이 장면을 동시에 reconstruct해서 움직이는 애들도 이 메모리 상에서 움직이게 하고, 3D Dynamic Entity로 뽑아 따로 관리해서 앞서 들은 단점(움직이는 물체)을 조금 해소하려 한 것"이라고 했다. 이어 "이 결과는 제가 비디오를 보지 못했는데 궁금하신 분들은 한번 보시라"고 덧붙였다. 교수의 요약에는 이 논문의 핵심 표현인 시야 밖(out-of-sight) 진화가 나오지 않으므로 그 부분은 아래 논문 설명을 따른다. (강의, CLOVA 17:42-18:46)

![p12 슬라이드 안의 그림(PDF에서 그대로 뽑음), 오른쪽 시스템 전체 그림: 위에 입력/목표 프레임, 가운데 Dynamic Entities Evolution, Static Environment Accumulation, 오른쪽 State Adapter와 Video Diffusion Transformer](figures/13_p12_img_1.png)

**시스템 그림을 한 번에 읽는 법.** 맨 위 한 줄은 시간 **t-3, t-2, t-1**(초록 테두리, **입력으로 주어진 이전 프레임**)과 **t, t+1, t+2, t+3**(보라 테두리, **생성할 목표 프레임**)이다. 맨 아래 줄도 마찬가지로 **Input Preceding Frames**(왼쪽)와 **Generated Target Frames**(오른쪽)다. 가운데는 세 구역으로 나뉜다. **초록 구역 Dynamic Entities Evolution**(움직이는 개체의 진화), **파란 구역 Static Environment Accumulation**(정적 배경의 누적), **보라 구역(오른쪽 아래) 렌더러**다. 왼쪽 아래 **Framework Inputs**(세 장의 프레임이 카메라 궤적 위에 놓인 그림)가 출발점이다. 읽는 순서는 아래 확대 두 장에서 설명한다. (슬라이드 이미지)

![p12 확대 a: Dynamic Entities Evolution과 Static Environment Accumulation. Framework Inputs -> Monitor Registration -> Monitor -> Evolution Engine -> Evolved Dynamic Entities Frames, SLAM -> Accumulated Static P.C.](figures/13_p12_crop_a.png)

**확대 a 읽기.** 이 그림은 입력이 두 갈래로 갈라지는 모양이다. 정적인 것은 점 구름에 쌓고, 움직이는 것은 monitor가 따로 맡는다. 이 분업이 LiveWorld의 핵심이다. 왼쪽 아래 **Framework Inputs**(관찰자의 이전 프레임 셋)에서 (1) 위로 가면 **Monitor Registration**(초록)을 거쳐 **Monitor**(말 두 마리가 있는 작은 장면 그림과 점선 삼각형)로 들어간다. **monitor**는 "시야 밖의 한 장소를 계속 지켜보는 **고정된 가상 감시자**"다. monitor는 **Evolution Engine G_theta^evo**(비디오 확산 모델)에 연결되고, 엔진은 **Evolved Dynamic Entities Frames**(시간이 흐른 뒤의 말과 망아지 장면)를 만든다. (2) 오른쪽으로 가면 **SLAM**(파랑 상자)을 거쳐 **Accumulated Static P.C.**(초록 식물과 벤치가 있는 **정적 배경의 점 구름**)로 쌓인다. (슬라이드 이미지, 논문)

![p12 확대 b: 3D Dynamic Entity P.C., Projection, Projected World States, 오른쪽 State Adapter와 Video Diffusion Transformer, 범례(Trainable/Fixed, State Projections, Noisy Target Inputs, References)](figures/13_p12_crop_b.png)

**확대 b 읽기.** 이 그림은 두 점 구름을 "목표 카메라에서 본 그림 네 장"으로 바꿔 렌더러에 넘기는 부분이다. 위쪽 **3D Dynamic Entity P.C.**는 monitor가 만든 영상 속 움직이는 말들을 **3D 점 구름으로 다시 올린 것**이다. 시간 t, t+1, t+2, t+3마다 모양이 다르므로 사실상 **4D(3D + 시간)** 점 구름이다. 이 점 구름과 정적 점 구름이 **Projection**(투영) 화살표를 거쳐 아래 **Projected World States**(t ~ t+3, 목표 카메라에서 본 투영 그림 네 장)가 된다. 오른쪽 렌더러 **G_theta^render**는 **State Adapter**(주황 불꽃 아이콘 = **학습됨**)와 **Video Diffusion Transformer**(눈송이 아이콘 = **고정(frozen)**, 옆의 **LoRA**는 학습)로 구성된다. 범례의 줄무늬 칸 = **State Projections**(투영 그림), 회색 칸 = **Noisy Target Inputs**(노이즈 낀 목표), 흰 칸 = **References**(참조 프레임)이고, 이 셋이 렌더러의 입력 토큰이다. 렌더러는 투영된 세계 상태를 **ControlNet 같은 어댑터**로 받고, 외형 디테일은 **참조 프레임**에서 가져와 목표 프레임을 만든다. (슬라이드 이미지, 논문)

![p12 슬라이드 안의 그림(PDF에서 그대로 뽑음), 왼쪽 사례 그림: Evolution of Monitor 2(강아지), Evolution of Monitor 1(사람), 가운데 Evolved World States, 아래 Render Results along Target Trajectory](figures/13_p12_img_2.png)

**사례 그림 읽기.** 이 그림은 LiveWorld의 동작을 거실 장면 하나로 보여 준다. **가운데 흰 3D 점 구름**이 거실의 정적 배경이고 그 안에 주황 윤곽의 **사람 여러 겹**(소파 뒤)과 파란 윤곽의 **강아지**가 윤곽선으로 표시되어 있다. 아래 곡선 위 초록 카메라 모양들이 **Target Trajectory**(관찰자가 실제로 지나가는 길)이고, 두 개의 **Monitor**(파란 Monitor 2, 주황 Monitor 1)는 궤적 옆에 **멈춰 있는** 고정 시점이다. 왼쪽 파란 상자 **Evolution of Monitor 2**는 t1~t8 여덟 장에서 강아지가 TV 앞에서 걷고 앉는 모습이고, 오른쪽 주황 상자 **Evolution of Monitor 1**은 같은 시간 동안 사람이 거실을 걷는 모습이다. 가장 아래 초록 상자 **Render Results along Target Trajectory**는 관찰자가 움직이며 보는 결과로, **관찰자가 강아지를 보지 않는 동안에도 강아지의 상태가 시간만큼 진행**되어 있다. 이것이 "시야 밖 진행"의 증거 그림이다. (슬라이드 이미지)

![p12 확대 c: Evolution of Monitor 2. 거실 TV 앞에서 강아지가 t1~t8 동안 걷고 앉는다](figures/13_p12_crop_c.png)

**확대 c 읽기.** 여덟 칸(t1~t4 왼쪽 열, t5~t8 오른쪽 열)에서 **카메라는 같은 시점**(모니터 위치에 고정)이고, 흰 TV 장 앞의 **황금빛 강아지**만 바뀐다. t1에서 TV 앞을 지나 걷다가 t4쯤 멈추고 앉는 식이다. 이 칸들은 **monitor가 Evolution Engine으로 생성한 짧은 영상**이다. 관찰자가 다른 곳을 보고 있는 동안에도 monitor는 이 영상을 **계속 이어서 만들기 때문에**, 나중에 돌아왔을 때 강아지는 "경과 시간만큼 진행된" 상태다. 논문에 따르면 monitor의 영상은 **카메라 이동 없이** 만든다. 그러려고 정적 배경 한 장면(앵커 프레임)을 반복해서 상태 조건으로 쓴다. 그래야 움직이는 개체의 변화만 뽑아낼 수 있다. (슬라이드 이미지, 논문) 관찰자 쪽에서 보면, 강아지가 TV 앞에 있을 때 한 번 보고 다른 곳으로 갔다가 돌아오는 사이에 이 여덟 칸 중 몇 칸만큼 시간이 흐른다. 그래서 돌아온 순간의 강아지는 t4나 t8 같은 뒤쪽 칸의 모습이어야 한다.

![p12 확대 d: Evolved World States와 Monitor 1, Monitor 2, Target Trajectory](figures/13_p12_crop_d.png)

**확대 d 읽기.** 가운데는 **Evolved World States**, 곧 회색 3D 방 점 구름이다. 점 구름 속의 **주황 윤곽 사람들**(소파 근처에서 시간순으로 겹쳐 찍힌 사람)과 **파란 윤곽 강아지**는 **monitor가 만든 4D 점 구름**을 시간별로 한 장면에 합쳐 놓은 것이다. 아래에 **Monitor 2**(파랑 사각 프레임)와 **Monitor 1**(주황)이 고정 카메라로 그려져 있고, 그 앞 **Target Trajectory**(초록 점선 위의 카메라들)는 관찰자의 이동이다. 이 그림이 알려 주는 구조는 "**monitor는 정지, 관찰자는 이동**"이다. 관찰자가 monitor 근처를 지날 때 그 monitor가 만든 현재 시점(경과 시간 반영)의 점 구름이 투영되어 렌더러로 간다. (슬라이드 이미지, 논문) 헷갈리기 쉬운 점은 점 구름 위의 사람과 강아지가 **한 시점의 스냅샷이 아니라 여러 시간의 겹침**이라는 것이다. 실제 시스템은 렌더 시점 t에 해당하는 하나의 상태만 투영한다.

![논문 그림(LiveWorld, Fig. 3 전체와 캡션): (1) Static Accumulation(파랑), (2) Dynamic Evolution(초록), (3) State-aware Rendering(보라)](figures/13_paper_liveworld_fig3.png)

**논문 그림과 캡션 읽기.** 슬라이드의 오른쪽 그림과 같은 그림에 **논문 캡션**이 붙은 것이다. 시스템의 세 부품을 한 줄로 하면 "배경은 쌓고, 움직이는 것은 감시자가 앞으로 돌리고, 마지막에 둘을 합쳐 그린다"이다. 캡션의 세 항목이 그 세 부품이다. **(1) Static Accumulation(파랑)**: 시간에 따라 변하지 않는 배경을 **SLAM으로 정적 3D 점 구름**에 융합한다. **(2) Dynamic Evolution(초록)**: 정지한 **monitor들이 Evolution Engine**으로 움직이는 개체의 **시야 밖 진행을 빠르게 앞으로 돌려(fast-forward)** 4D 점 구름으로 올린다. **(3) State-aware Rendering(보라)**: 두 표현을 목표 카메라 궤적에 투영하고, **외형 참조(appearance references)** 와 함께 렌더러에 넣어 경과 시간이 반영된 관찰을 합성한다. 이 구조를 식으로 쓰면 세계 상태 `W_t ≈ {M_static, M_dyn,t}`, 진화 `M_dyn,t = G_theta^evo(F_<t)`, 렌더링 `F_t = G_theta^render(W_t, C_t)`다(논문 식 (3)-(5)). W는 세계 상태, M_static은 정적 점 구름, M_dyn은 움직이는 개체의 점 구름, F는 프레임, C_t는 시점 t의 제어 신호로 카메라 포즈 C_t^cam과 텍스트 프롬프트 C_t^text를 합친 것이다(논문 3.1절). 즉 **"세계가 어떻게 변하는가(진화)"와 "관찰자에게 어떻게 보이는가(렌더링)"를 분리**한 것이 설계의 핵심이다. (논문)

![(일: 직접 그린 도식) LiveWorld가 푸는 문제: 기존 모델은 시야 밖에서 개체가 얼어붙고, LiveWorld는 monitor가 계속 진행시킨다](figures/13_diag_liveworld_timeline.png)

**도식 읽기.** 이 도식은 "개가 시야 밖에 있는 동안 기존 모델은 멈추고 LiveWorld는 계속 진행한다"는 비교다. 맨 위 시간 축은 관찰자의 시간이다. 초록 구간 "개가 시야 안", 회색 구간 "시야 밖(개 안 보임)", 오른쪽 초록 구간 "다시 시야"다. **중간 줄(기존 모델)**: 시야 밖 구간이 시작될 때 빨간 점이 찍힌 뒤 시야로 돌아올 때까지 **같은 위치에 멈춰 있다**(빨간 점선이 수평). 시간은 흘렀는데 개의 상태는 얼어 있다. **아래 줄(LiveWorld)**: monitor가 시야 밖에서도 개의 움직임을 이어서 생성하므로 초록 선은 위아래로 변하며 **계속 진행**하고, 돌아온 시점의 개는 경과 시간을 반영한 위치에 있다. (일: 직접 그린 도식, 논문)

**monitor 관리 규칙.** LiveWorld의 monitor는 **개체 수가 많아지면 곤란하므로 활성 monitor 수를 M개로 제한하고 한계를 넘으면 관찰자에게서 가장 먼 monitor를 버린다**(논문, 이것이 이 방법의 **잊기(forget)** 규칙이다). 또 monitor가 생기는 시점이 서로 다르므로 **비동기 시간 동기화**를 한다. 새 개체가 시점 t_a에서 처음 관찰되었다면, 엔진이 t_a에서 현재 t까지의 빠진 프레임을 먼저 합성해 전역 시간선에 맞춘다(논문).

**LiveWorld의 한계와 평가(논문, 확인한 만큼).** 이번에 읽은 범위는 방법 절(3절)까지다. 논문은 평가를 위해 **LiveBench**라는 벤치마크를 새로 만들었다(초록). 정량 결과와 ablation 수치는 읽지 않았다(확인 불가). 구조상의 약점은 다음 셋이다(추정, 논문 구조에서 읽은 것). (1) **monitor 검출에 VLM과 분할기(segmentor)가 필요**하므로 검출이 틀리면 개체가 진화하지 않는다. (2) 진화 엔진은 **텍스트 프롬프트로 "개체가 앞으로 할 행동"을 서술**받아야 하므로 서술이 부정확하면 엉뚱한 진행이 나온다. (3) 정적 배경은 SLAM 점 구름이므로 **명시적 메모리의 누적 오차 문제**를 그대로 가진다. (추정)

> **자주 헷갈리는 점 (p11-p12).**
> - **LSM-World는 명시적 계열이다.** 이름에 latent가 들어가지만 메모리가 **3D 위치(좌표)** 로 색인되고 투영으로 읽으므로 explicit이다. "latent를 쓰니 implicit"이라고 착각하기 쉽다. 구분 기준은 **저장 단위가 3D 좌표에 놓였는가, 검색이 광학 투영인가**다.
> - **LiveWorld의 monitor는 관찰자가 아니다.** 고정된 가상 감시자이며 여러 개일 수 있다.
> - "out-of-sight dynamics"는 **보이지 않는 동안에도 세계가 시간만큼 변한다**는 뜻이다. 일반적인 메모리(보이지 않던 정적 물체가 같은 자리에 있기)와 다른 **추가 요구**다.
> - 슬라이드 12의 LiveWorld가 p10의 단점("움직이는 물체")에 대한 **한 가지 답**이지만, 정적 배경 부분에서는 여전히 SLAM과 점 구름을 쓴다.

### 3절 핵심 정리

- **명시적 메모리 = 2D를 외부 3D 기하 캐시(점, 복셀, 3D 가우시안)로 lift, retrieval은 광학 기반 투영/렌더, 조건 주입은 ControlNet 또는 latent concat.**
- 장점: **기하 일관성 직접 강제**, **3D 추정기로 grounding해 학습 데이터 편향 감소**. 단점: **정적 장면 위주, 움직이는 물체의 캐시 유지·갱신이 어려움**(+ 오차 누적, 텍스트 동역학 약함).
- 개선 시도 둘: **LSM-World**(RGB 대신 latent를 3D에 저장해 렌더-인코드 왕복 제거, 10.57배 빠름, 55배 적은 메모리), **LiveWorld**(정적 점 구름 + 움직이는 개체는 monitor가 시야 밖에서도 진화).
- 메모리 생애 관점: 쓰기 = 깊이 추정 후 3D 올리기, 읽기 = 투영, 갱신 = 청크 후 추가(LSM은 동적 물체 제외), 잊기 = 대부분 규칙 없음(LiveWorld만 monitor 수 M 제한).

### 3절 스스로 점검

1. **명시적 메모리의 저장 단위와 retrieval 방식은?** 저장 단위는 point/voxel/3D Gaussian splat 같은 3D primitive이고, retrieval은 optics-based(투영/렌더링)다.
2. **명시적 메모리의 장점 둘과 단점 하나는?** 장점: 기하학적 일관성을 직접 강제, 전용 3D 추정으로 grounding되어 학습 데이터 편향 감소. 단점: 정적 장면에 가장 잘 맞아서 독립적으로 움직이는 물체가 많으면 일관된 캐시의 유지, 갱신이 어렵다.
3. **GEN3C에서 생성 모델이 "이전에 생성한 것을 기억할 필요가 없다"는 말의 뜻은?** 기억은 3D 캐시가 대신하고, 모델은 렌더된 조건 영상을 받아 비어 있는 영역을 채우고 장면 상태를 진행시키는 일만 한다는 뜻이다.
4. **Latent Spatial Memory가 줄인 두 비용은?** 매 읽기마다의 픽셀 해상도 렌더링과 VAE 재인코딩(렌더-인코드 왕복), 그리고 점 개수로 인한 캐시 크기(VAE 압축률 s의 제곱분의 1).
5. **LiveWorld의 "monitor"란?** 시야 밖의 한 장소를 고정 시점에서 지켜보며 그곳의 움직이는 개체를 Evolution Engine으로 계속 진화시키는 가상 에이전트다. 활성 monitor 수는 M개로 제한된다.
6. **명시적 메모리에서 오차가 누적되는 이유는?** 깊이/포즈 추정 오차가 3D 캐시에 쓰이고, 그 캐시에서 렌더한 것을 생성한 뒤 다시 캐시에 더하는 되먹임 구조여서 작은 어긋남이 쌓인다(논문).
7. **"Render -> Encode"가 왜 비싼가?** 메모리를 픽셀 해상도의 이미지로 만든 뒤 VAE로 다시 latent로 바꾸는 두 번의 큰 계산이 읽을 때마다 필요하기 때문이다(LSM-World 논문의 profiling).
8. **LSM-World는 explicit인가 implicit인가, 이유는?** explicit. 메모리가 3D 좌표에 색인되고, 읽기가 광학적 투영(z-buffer)이기 때문이다. latent를 쓴다는 점만으로 implicit이 되지 않는다.
