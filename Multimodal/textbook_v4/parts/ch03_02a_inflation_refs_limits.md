## 3. Inflation 계열 논문들 (슬라이드 p15)

![p15 References of inflation: 여섯 논문과 각각의 "the one idea" (텍스트 슬라이드)](figures/03_p15.png)

이 슬라이드는 그림 없이 표만 있습니다. 왼쪽 열은 논문, 오른쪽 열은 그 논문이 남긴 "하나의 아이디어(the one idea)"입니다. 이미 잘 만들어 둔 사진 요리법(이미지 모델)을 버리지 않고 "움직임"이라는 재료만 새로 넣는 여섯 가지 방법을 모아 놓은 표라고 보면 됩니다. 여섯 논문은 "이미지에서 배운 것을 재활용하고 시간 쪽만 새로 배우자"는 같은 목표를 서로 다른 지점에서 풀었습니다. 한 줄씩 봅시다. 아래 세부는 각 논문을 직접 읽어 확인한 것입니다(논문).

| 논문 (연도) | 슬라이드의 "one idea" | 필자가 논문에서 확인한 세부 |
|---|---|---|
| Video Diffusion Models, Ho et al. (2022) | 3D U-Net, factorized space-time attention; joint image + video training | 2D conv를 공간 전용 3D conv(`3x3` -> `1x3x3`)로 바꾸고, 공간 attention은 그대로 두며 그 뒤에 시간 attention 블록을 끼움. 이미지와 비디오를 함께 학습하면 미니배치 gradient의 분산이 줄고 최적화가 빨라진다고 보고 |
| Imagen Video, Make-A-Video (2022) | cascades of spatial and temporal super-resolution stages | 작은 해상도/낮은 fps 영상을 먼저 만들고 공간 해상도와 시간 해상도(프레임 수)를 올리는 여러 단계 모델을 이어 붙임(슬라이드 요약; 상세 구조는 확인하지 않음) |
| Align your Latents, Blattmann et al. (2023) | freeze the image LDM, train only the inserted temporal layers | 사전학습된 Stable Diffusion을 얼리고 시간 층만 학습. 디코더도 시간적으로 일관되게 파인튜닝(인코더는 얼림, 비디오 판별기 사용). 최대 1280x2048까지, 학습된 시간 층이 다른 파인튜닝 T2I(DreamBooth 등)에도 이식됨 |
| Stable Video Diffusion (2023) | the contribution is the data curation, not the architecture | image pretraining -> video pretraining -> high-quality finetuning 3단계. 데이터 큐레이션으로 577M 클립을 152M으로 정제. **시간 층만이 아니라 전체 모델을 파인튜닝**함 |
| AnimateDiff, Guo et al. (2024) | one motion module, transferable across personalized checkpoints | 플러그 앤 플레이 motion module을 한 번 학습해 같은 기본 T2I에서 나온 개인화 체크포인트에 끼워 넣음. 가벼운 파인튜닝 MotionLoRA로 샷 유형 같은 새 움직임을 적응 |
| HARIVO (2024) | additional inductive biases that we know about videos | 2절에서 자세히 본 mapping network, 두 보조 loss, frame-wise token, MG sampling |

**교수의 구두 설명 (강의).** 교수는 Video Diffusion Models 계열을 이렇게 설명했습니다. 3D U-Net을 그냥 쓰면 계산과 데이터가 막대합니다. 그래서 공간(가로세로)과 시간 축을 나눠(factorize) 층을 설계했고, 학습할 때 이미지만 넣는 배치와 비디오만 넣는 배치를 섞었더니 잘 되었다고 했습니다. 이어 Stable Video Diffusion(SVD)은 "비디오 생성이 꽤 되네"라고 사람들에게 인식시킨 논문이고, 이후 "데이터를 잘 모아야 한다"가 중요해졌다고 했습니다. 이름이 Stable Diffusion과 같아서 이름 덕인지 실력 덕인지는 아무도 모른다고 농담도 했습니다.

**각 아이디어를 초보자 눈높이로.**
- *factorized space-time attention (VDM).* 반 전체가 서로 모두 인사하면 한참 걸리니, "같은 줄 이웃끼리"와 "같은 자리 사람끼리"를 따로 인사시키는 셈입니다. "프레임 안에서 이웃 픽셀끼리 attention"(공간)과 "프레임들 사이에서 같은 위치끼리 attention"(시간)을 따로 합니다. 비용이 `T·S² + S·T²`로 줄어듭니다(4절에서 숫자로 확인). 대가는 "한 층에서 대각선 이동을 직접 못 본다"는 것입니다.
- *cascade (Imagen Video, Make-A-Video).* 처음부터 1280x720, 24fps 영상을 만드는 것은 너무 비쌉니다. 만화가가 밑그림을 먼저 그리고 다듬듯, 먼저 `64x64`, 몇 프레임짜리 작은 영상을 만들고 그것을 입력 조건으로 받아 해상도(SSR)와 프레임 수(TSR)를 올리는 모델을 차례로 붙입니다. 장점은 각 단계가 작다는 것이고, 단점은 단계마다 오차가 쌓이고 학습이 여러 단계로 나뉜다는 것입니다. 이 장 후반의 video-native 모델이 "하나의 큰 latent 모델"을 지향하는 이유 중 하나입니다.
- *freeze + temporal layers (Align your Latents, AnimateDiff, HARIVO).* 이미 잘 그리는 화가(이미지 모델)는 그대로 얼려(고정해) 두고, 움직임을 이어 주는 시간 층만 학습합니다. 이 세 논문의 차이는 **어디에 무엇을 더 붙이느냐**입니다. Align your Latents는 디코더까지 시간적으로 파인튜닝하는 단계가 있었고, AnimateDiff는 motion module의 이식성(개인화 체크포인트에 끼우기)을, HARIVO는 노이즈 앞단과 loss를 강조했습니다. HARIVO 논문은 Video LDM이 "T2I를 얼리지만 마스크 블렌딩과 다단계 학습을 쓴다"고, AnimateDiff는 "한 단계로 시간 층만 학습하지만 일반 T2V가 아니라 특정 도메인에 한정"이라고 정리합니다(논문).
- *데이터 큐레이션 (SVD).* "아키텍처가 아니라 데이터가 기여"라는 평가는 이렇게 나왔습니다. SVD는 자체 구조 혁신 없이 Video LDM과 같은 계열의 구조(공간 층 뒤에 시간 convolution과 attention을 삽입)를 씁니다. 대신 **어떤 비디오를 어떻게 걸러 학습시키는가**를 체계적으로 연구했습니다. 레시피는 그대로 두고 재료 고르기를 연구한 셈입니다. 5.5절(Axis 4)에서 숫자로 봅니다.

**한 줄 요약.** 이 여섯 줄은 "이미지 모델을 얼려서 재사용하는 시도(Align your Latents, AnimateDiff, HARIVO)"와 "이미지 모델 구조를 확장해 전체를 학습하는 시도(VDM, Imagen Video, Make-A-Video, SVD)" 두 갈래로 읽을 수 있습니다(필자의 정리). 다음 절에서 이 갈래가 공통으로 맞닥뜨린 벽을 봅니다.

**스스로 점검 (3절)**
1. Q. SVD의 기여는 아키텍처인가? A. 아니다. 슬라이드: the contribution is the data curation, not the architecture. 전체 파인튜닝과 3단계 학습, 정제된 데이터가 핵심.
2. Q. Align your Latents와 AnimateDiff의 공통점과 차이는? A. 공통: 이미지 모델을 얼리고 시간 층만 학습. 차이: Align은 디코더 시간 파인튜닝까지 포함한 해상도 확장, AnimateDiff는 motion module의 이식성과 MotionLoRA.
3. Q. VDM이 `factorize`한 이유는? A. 3D 연산을 그대로 쓰면 계산과 데이터가 막대하므로 공간과 시간으로 나눠 비용을 줄이려고.

**자주 헷갈리는 점.** "inflation"이라는 이름은 교수가 이 강의에서 고른 표현이고 논문마다 다르게 부릅니다. 또 슬라이드의 한 줄 요약은 각 논문의 모든 기여가 아니라 "이 강의가 기억하길 바라는 하나"입니다(예: SVD는 전체 파인튜닝도 했습니다).

---

## 4. Inflation의 한계 세 가지 (슬라이드 p16)

![p16 Limitations: 세 가지 한계와 factorized space-time(왼쪽) 대 full 3D attention(오른쪽) 비교 그림](figures/03_p16.png)

슬라이드는 세 한계를 한 줄씩 적습니다. 모두 "무엇이 무엇을 못 한다"는 형식입니다. (1) 프레임별 2D VAE는 시간 중복을 압축하지 못한다. (2) factorized attention은 대각선을 따라가지 못한다. (3) 얼린 이미지 prior는 움직임의 크기를 제한한다. 이 세 줄이 이 강의 Part 1의 뼈대이고, 5절의 video-native 설계(3D VAE, 3D attention, 직접 학습과 데이터)가 이 세 한계에 하나씩 대응합니다.

![p16 원본 그림(슬라이드에 내장된 고해상도 이미지): 4x4 격자에서 q가 보는 칸, 행=시간, 열=공간 위치](figures/03_raw16_1.png)

**그림 읽기.** 4x4 격자를 교실 좌석표로 생각하면 쉽습니다. 한 행이 한 시각(프레임), 한 열이 한 공간 위치입니다(슬라이드 아래의 작은 주석 "rows = time, columns = spatial position"). 진한 칸 `q`는 지금 계산하는 쿼리(query) 토큰, 곧 질문하는 학생입니다. **왼쪽 "factorized space-time"**에서는 `q`와 **같은 행(같은 시각의 다른 위치)**과 **같은 열(같은 위치의 다른 시각)**에 있는 칸만 회색, 곧 십자(+) 모양만 볼 수 있습니다. 식은 `O(TS² + ST²)`(`T`=프레임 수, `S`=프레임당 공간 위치 수)입니다. **오른쪽 "full 3D attention"**에서는 모든 칸이 파랗게 칠해져 `q`가 격자 전체와 연결되고 식은 `O((TS)²)`입니다. 십자 바깥의 칸이 factorized에서 비어 있다는 점이 "cannot follow a diagonal"의 뜻입니다.

### 4.1 한계 1: 프레임별 2D VAE는 시간 중복을 압축하지 못한다

가족 영상의 1초 사이 사진 24장은 거의 똑같습니다. 그런데 한 장씩 따로 저장하면 거의 같은 내용을 24번 저장하게 됩니다. 프레임별 2D VAE가 그렇습니다. Latent Diffusion에서 VAE는 화소를 작은 latent로 줄여 확산 계산을 싸게 만드는 장치입니다(기초 B3). 이미지 모델에서 출발했으니 VAE도 이미지 VAE를 그대로 쓰고, 뒤쪽 확산 네트워크를 3D로 바꿔도 VAE는 프레임을 한 장씩 따로 태웁니다. 이웃 프레임이 거의 같다는 시간 중복은 압축되지 않고 프레임 수만큼 latent가 그대로 남습니다. 예를 들어 5초, 24fps 121프레임이면 2D VAE의 latent 프레임은 121개이고 시간을 4배 압축하는 3D VAE의 latent 프레임은 31개라 토큰이 3.9배 많습니다(일).

공정하게 덧붙이면, Align your Latents는 디코더를 프레임 사이 일관성이 생기도록 파인튜닝했습니다(논문). 그러면 **재구성의 깜빡임**은 줄지만 latent 수는 여전히 프레임 수와 같아서 "압축" 문제는 해결되지 않습니다. 슬라이드의 문장이 "never compresses temporal redundancy"인 이유입니다. 이 한계는 토큰 수와 직결되어 한계 2의 비용 문제와 곱해집니다.

### 4.2 한계 2: factorized attention은 대각선을 따라가지 못한다

![공간만/시간만/factorized/full 3D에서 q가 한 층에 볼 수 있는 칸. 빨간 H는 이전 프레임의 머리 위치 (일: 직접 그린 도식)](figures/03_diag_attn_patterns.png)

슬라이드의 4x4 격자를 3프레임 x 4위치로 줄여 네 가지 attention을 비교한 그림입니다. 한 층에서 `q`가 볼 수 있는 칸의 수가 비용과 표현력을 동시에 정합니다. 첫째 "공간만"은 같은 행(같은 프레임)의 4칸, 둘째 "시간만"은 같은 열(같은 위치)의 3칸, 셋째 "factorized"는 둘을 합친 십자로 자기 자신이 겹쳐 `4 + 3 − 1 = 6`칸, 넷째 "full 3D"는 3프레임 x 4위치, 곧 `T x S`인 12칸 전부입니다. 빨간 테두리 H는 **"이전 프레임에서 사람의 머리가 있던 위치"**입니다. 걷는 사람이 다음 프레임에서 조금 이동했다면 현재 프레임의 머리(`q`)는 이전 프레임의 **다른 위치**에 있던 머리와 관련이 가장 큽니다. 그 칸은 `q`와 같은 행에도 같은 열에도 없어서 factorized는 **한 층 안에서** 직접 볼 수 없고 full 3D만 직접 봅니다. 이것이 "대각선"(시간과 공간이 동시에 바뀐 위치)입니다.

![CogVideoX 논문 Fig. 5: 공간/시간 attention을 따로 쓰면 큰 움직임에서 이웃 프레임의 머리끼리 직접 attention할 수 없음 (논문)](figures/03_paper_cogvideox_fig5.png)

CogVideoX 논문이 같은 현상을 실제 사진으로 보여 줍니다(Fig. 5). 프레임 `i`와 `i+1`에서 걷는 사람이 약간 이동했고, 분홍색은 공간 attention, 노랑은 시간 attention이 닿는 영역입니다. 프레임 `i+1`의 머리는 프레임 `i`의 머리에 직접 attention할 수 없고(위쪽 "no attention" 표시), 정보가 다른 배경 patch를 거쳐 "implicit transmission"(암묵적 전달)으로만 흘러야 합니다. 논문 캡션은 이것이 생성 영상의 불일치로 이어진다고 말합니다. 강의에서 교수가 칠판에 그린 예(사람이 이동해 머리가 다른 위치로 감)와 같은 그림입니다.

**정밀하게 읽기 (일).** "대각선을 못 따라간다"는 한 층 안에서 **직접** 연결이 없다는 뜻입니다. 층을 여러 개 쌓으면 정보가 공간 층을 한 번, 시간 층을 한 번 거치며 우회해서 전달될 수는 있습니다. 그러나 그 전달은 간접적이고 학습이 어렵다는 것이 CogVideoX 논문의 주장입니다("implicit transmission... significantly increasing the learning complexity"). 슬라이드나 교수가 이 우회까지 논한 것은 아닙니다.

![attention 비용: T에 대해 full은 제곱, factorized는 거의 선형. T=31에서 30.7배 차이, 2D VAE(T=121)의 full은 15.2배 더 (일: 직접 계산)](figures/03_diag_attn_cost.png)

**비용을 숫자로 (일).** 말로 하면, full 3D는 모든 칸이 모든 칸과 짝을 짓고 factorized는 같은 행과 같은 열의 칸과만 짝을 짓습니다. 프레임당 공간 위치 `S = 3,600`(`60x60`), latent 프레임 `T = 31`이면 `TS = 111,600`입니다. full 3D는 `(TS)² = 1.2455 x 10^10`쌍, factorized는 `T S² + S T² = 401,760,000 + 3,459,600 = 4.052 x 10^8`쌍으로 full이 **30.7배** 큽니다. factorized가 싼 이유는 공간 attention이 프레임마다 `S²`를 `T`번, 시간 attention이 위치마다 `T²`를 `S`번 계산해서 **곱이 아니라 합**이기 때문입니다. 그림 왼쪽은 `T`를 늘릴 때 두 곡선의 벌어짐을, 오른쪽은 세 경우의 절댓값을 막대로 보입니다. 마지막 막대가 한계 1과 한계 2가 맞물리는 지점입니다.

그 막대를 풀어 봅시다. 2D VAE로 `T = 121`이면 full 3D는 `(121·3600)² = 1.897 x 10^11`쌍으로 `T=31`인 full 3D의 `(121/31)² = 15.2`배입니다. **시간 압축은 attention 비용에 제곱으로 효과**가 있다는 뜻입니다. 같은 비디오를 3D VAE로 4배 압축하면 full attention이 15배 싸지므로, 한계 1을 해결해야 한계 2의 해법(full 3D)이 현실적이 됩니다(필자의 해석).

### 4.3 한계 3: 얼린 이미지 prior는 움직임의 크기를 제한한다

이미지 모델은 "정지한 한 장"만 만들어 보았습니다. 사진만 찍어 온 사진사는 그대로 두고 사진 사이를 이어 주는 조수만 새로 뽑았다고 해 봅시다. 얼린 채 시간 층만 학습하는 것이 이 상황입니다. 조수는 사진사가 찍을 수 있는 범위 안에서 프레임 사이를 조금씩 이어 주는 일만 할 수 있습니다. 큰 걷는 동작이나 카메라가 크게 움직이는 장면, 물체가 처음 등장하는 장면은 이미지 모델 입장에서 "본 적 없는 변화"입니다. 교수는 강의에서 HARIVO의 큰 걷는 움직임 예시는 "눈 빠지게 찾아서" 얻은 것이고 나머지는 "조금 돌아가기" 정도의 움직임이라고 솔직히 말했습니다(강의). HARIVO 논문도 모든 보조 loss가 움직임을 줄이는 경향이 있음을 인정합니다(논문). 그래서 사람들은 "본격 비디오 모델을 처음부터 만들 필요"를 느꼈습니다(강의).

### 4.4 세 한계와 해법의 대응

| 한계 | 대응하는 video-native 설계 | 이 장의 위치 |
|---|---|---|
| 프레임별 2D VAE | 시간 4배 압축 3D causal VAE | Axis 1 (p19) |
| factorized attention | patchify + full 3D attention (Flash attention) | Axis 2 (p20) |
| frozen image prior | 비디오 데이터로 직접 학습 + 좋은 데이터 | Axis 4 (p22), 학습 방식 |
| (한계에서 직접 도출되지 않음) 사용자가 원하는 것을 넣는 법 | cross-attention 대 in-context 등 | Axis 3 (p21), 그리고 Part 2 |

세 한계에서 네 축이 자연스럽게 나오지만, Conditioning 축은 한계에서 직접 도출되지 않는 별도의 문제라는 점을 기억해 두세요(필자의 해석).

> 🎓 강의 메모: 교수는 이 슬라이드를 나누어 한 한계씩 설명했습니다. VAE는 "압축 관점에서는 시간을 많이 묶을수록 좋다", attention은 "시간과 공간을 따로 보면 동시에 이동한 위치와의 관계를 연결할 방법이 없다(칠판의 사람 이동 예)", prior는 "아무리 시간축을 바꿔도 작은 움직임만 만든다"는 순서였습니다.

**스스로 점검 (4절)**
1. Q. "대각선을 못 따라간다"를 설명하라. A. 한 층에서 공간 attention은 같은 시각의 위치만, 시간 attention은 같은 위치의 시각만 보므로, 시간과 공간이 동시에 바뀐 위치(이동한 머리)와는 직접 연결되지 않는다. 우회는 다층에서 간접적으로만 가능하다.
2. Q. `S=3,600, T=31`에서 full 3D 대비 factorized의 비율은? A. full이 약 30.7배.
3. Q. 시간 압축이 attention 비용에 제곱으로 효과가 있는 이유는? A. 점수표 크기가 토큰 수의 제곱이고 토큰 수가 latent 프레임 수에 비례하므로. 121 -> 31이면 `(121/31)² = 15.2`배.
4. Q. frozen prior가 왜 큰 움직임을 막나? A. 시간 층이 이미지 모델이 아는 정지 이미지의 변형 범위 안에서만 프레임을 잇도록 제약되기 때문(교수: 큰 움직임은 눈 빠지게 찾아 얻은 예).

**자주 헷갈리는 점.** factorized가 "나쁜" 것이 아니라 비용 대비 효율이 좋은 설계이고, full 3D가 "더 싼" 것이 아니라 더 비싸지만 압축과 효율 구현 덕에 가능해진 것입니다. 또 factorized의 한계는 "불가능"이 아니라 "한 층에서 직접 불가능"입니다.

---
