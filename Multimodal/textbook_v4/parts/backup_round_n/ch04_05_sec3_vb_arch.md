---

## 3. 논문 2: GenCeption: 비디오 생성 모델을 범용 비전 학습자로 (슬라이드 p.14-24)

이 절은 영상을 만드는 모델을 거의 그대로 두고, 깊이, 분할, 키포인트를 읽어 내는 모델로 바꿔 쓰는 방법을 다룬다. p.14는 이 절의 표제 슬라이드다(제목 "GenCeption: Video Generation Models are General-Purpose Vision Learners - Google Deepmind [ECCV 2026]", 부제 "실제 Task에 효과적으로 적용하기"). 새 정보가 없어 임베드하지 않는다. 논문의 저자는 Letian Wang, Chuhan Zhang, Rishabh Kabra, Jasper Uijlings, Steven Waslander, Andrew Zisserman, Joao Carreira, Kaiming He, Misha Andriluka, Eduard Gabriel Bazavan, Andrei Zanfir, Cristian Sminchisescu이고 소속은 Google DeepMind(+ Toronto, UCL, Oxford, MIT, Lund)다. arXiv 2607.09024(2026년 7월 10일 제출)이며 프로젝트 페이지는 genception.github.io다(논문). 이 절의 순서는 슬라이드와 같다. 이전 연구(p.15) -> 구조(p.16-17) -> 데이터(p.18) -> 학습 설계(p.19) -> 결과와 분석(p.20-24).

### 3.1 이전 연구 Vision Banana: 이미지 생성기를 인식기로 (p.15)

![p15 이전 논문: VisionBanana](figures/04_p15.png)

**슬라이드가 보여 주는 것.** 제목 "이전 논문: VisionBanana". 불릿 둘: "image generation으로 학습된 generator가 다양한 tasks에 사용될 수 있도록 fine-tuning", "Specialized model 대신 Unified model + unified loss (w/ specialized heads)". 그림은 두 부분이다. 왼쪽은 **구조 도식**이고 오른쪽은 **레이더 차트**다. 이 슬라이드는 논문 2의 동기를 만든 **선행 연구의 요약**이다.

![p15 확대 왼쪽: Vision Banana의 입력(프롬프트 + 사진)과 일곱 가지 출력](figures/04_p15_crop_a.png)

**왼쪽 도식을 위에서 아래로 읽자.**

1. **맨 위 점선 상자 세 개(입력 프롬프트)**: "An image of a cat."(텍스트-투-이미지), "Change the weather to rainstorm" + 스케이트보더 사진(이미지 편집), "Generate a segmentation / depth / surface normal / ... visualization of this image, using the following **color map**..." + 같은 사진(**인식 과제를 이미지 생성으로 표현**).
2. **가운데 노란 상자 "Vision Banana"**: 위 입력을 모두 받는 **하나의 모델**이다. 이름의 Banana는 Google의 이미지 생성 모델 Nano Banana에서 왔고, 구체적으로 **Nano Banana Pro를 instruction-tuning**한 것이다(논문 초록).
3. **아래 출력 일곱 개**: Text-to-Image(고양이 사진), Image Editing(비 오는 날씨로 바뀐 사진) - 캡션 "일반 이미지 생성 능력을 유지한다(Retains general image generation capabilities)". 그리고 Semantic Segmentation, Instance Segmentation, Referring Expression Segmentation, Depth Estimation, Surface Normal Estimation - 캡션 "생성된 이미지는 특정 **시각화 규칙**을 따르며 이를 다시 비전 출력으로 **복호(decode)**해 표준 벤치마크에서 정량 평가할 수 있다".

**핵심 아이디어를 한 문장으로.** **정답을 "색칠된 그림"으로 바꾸어 두면 인식 과제가 이미지 생성 과제가 되고, 모델이 그린 그림에서 색을 읽어 다시 정답(마스크, 깊이)으로 돌려놓을 수 있다.**

![Vision Banana의 발상: 프롬프트로 색 규칙을 알려 주고, 생성된 이미지의 색에서 정답을 복호한다](figures/04_diag_vb_decode.png)

**(일: 직접 그린 도식, 내용은 VB 논문 2-3절)** 지도에서 색으로 땅의 쓰임을 나눠 읽는 것과 같은 원리다. 위 도식의 네 상자를 순서대로 읽자. ① 프롬프트: "고양이는 빨강, 자물쇠는 분홍, 배경은 노랑으로 semantic segmentation 시각화를 만들어라" 같은 색 사전을 **프롬프트 안에** 적는다(자연어, JSON, 색 이름, hex, RGB 튜플 모두 허용). ② Vision Banana가 그 규칙대로 **새 이미지**를 그린다. ③ 결과는 픽셀이 지정한 색으로 칠한 RGB 이미지다. ④ 복호: 그려진 색을 다시 정답으로 되돌린다. 각 픽셀을 **RGB 거리가 가장 가까운 클래스 색**에 배정한다. 도식 아래 예를 직접 계산하면 픽셀 (250, 20, 30)과 red (255, 0, 0)의 거리는 sqrt(5^2 + 20^2 + 30^2) = sqrt(25+400+900) = 36.4이고 yellow (255, 255, 0)와는 sqrt(25 + 235^2 + 30^2) ≈ 237로 훨씬 멀어 'cat'(빨강)으로 정해진다(일: 직접 계산). 이 방식의 장점은 **새 클래스를 프롬프트로 바로 추가할 수 있는 open-vocabulary**라는 점이다. 논문은 Cityscapes에서 19개 클래스 전체를 색 사전으로 주고 평가했다(논문 3.1절).

**Vision Banana가 쓰는 학습 방식(논문 2절).** 이미 그림을 잘 그리는 모델에게 새 연습 문제를 가르치되, 원래 잘하던 일을 잊지 않도록 조금만 섞는 방식이다. 사전학습된 Nano Banana Pro를 **원래의 이미지 생성 학습 데이터에 소량의 비전 과제 데이터를 낮은 비율로 섞어** instruction-tuning한다. 비전 데이터는 2D 이미지에 대한 사내 모델 주석과 3D 과제용 렌더 엔진의 합성 데이터이고 **평가 벤치마크의 훈련 데이터는 쓰지 않았다**. 낮은 비율로 섞는 이유는 원래의 생성 능력을 지키기 위해서이며, 확인 결과 텍스트-투-이미지 GenAI-Bench에서 기본 모델 대비 승률 53.5%, 이미지 편집 ImgEdit에서 47.8%로 생성 능력이 유지된다(논문 2절). 장점은 세 가지다. 가중치 하나를 모든 과제가 공유하고 프롬프트만 바꾸면 되고, 새 학습 데이터가 적게 들고(출력 형식만 가르침), 원래 생성 능력이 유지된다(논문 1절).

![논문 VB Fig. 1: Vision Banana 개요(입력 프롬프트, 일곱 출력, 결과를 벤치마크로 평가)](figures/04_paper_vb_fig1_overview.png)

**(논문 그림, 출처: Gabeur et al., arXiv 2604.20329, Fig. 1)** 이 그림은 슬라이드 왼쪽 도식의 **원본**이다. 슬라이드와 같은 구조이고 해상도가 더 높아서 출력의 색 규칙(의미 분할은 클래스별 단색, 깊이는 푸른-붉은 색조, 법선은 보라-초록-분홍 색조)을 확인할 수 있다. 맨 아래 문장 "Generated images follow specific visualization schemes that can be decoded back to vision outputs for quantitative evaluation on standard benchmarks"는 이 논문의 핵심이다. 일반적인 비디오 생성 모델은 "지시한 시각화 형식을 엄격히 따르지 않아서" 정량 평가가 불가능했는데(논문 1절), instruction-tuning이 바로 그 형식 준수를 가르친다는 것이 논문 주장이다.

![p15 확대 오른쪽: 레이더 차트. 여덟 축에서 Vision Banana(초록)와 SAM3, Depth Anything 3, Lotus-2, Nano Banana Pro를 비교](figures/04_p15_crop_b.png)

**오른쪽 레이더 차트 읽기.** 레이더 차트는 점수를 축마다 늘어놓고 선으로 이은 그림이라 선이 바깥에 있을수록 점수가 높다. 여덟 개 축은 RefCOCOg(2D), ReasonSeg(2D), Cityscapes(2D), SA-Co/Gold(2D), Metric Depth(3D), Surface Normal(3D), GenAI-Bench(Gen), ImgEdit(Gen)이다. 초록 굵은 선이 Vision Banana이고, 각 전문가 모델(SAM3 청록 면, Depth Anything 3 붉은 면, Lotus-2 분홍 면, Nano Banana Pro 노란 면)이 자기 영역에서만 뾰족하게 솟은 모양이다. 초록 선은 **모든 축에서 바깥쪽**에 있어 "전문가와 견줄 만하거나 앞선다"는 문구(Vision Banana is a generalist vision model in both visual generation and understanding, surpassing or rivaling specialist models)를 그림으로 말한다. 논문 Table 1의 수치로 확인하면 다음과 같다.

| 능력 | 벤치마크 (지표) | Vision Banana | 가장 좋은 상대 |
|---|---|---|---|
| 참조 분할 | RefCOCOg UMD val (cIoU) | 73.8 | 73.4 (SAM3 Agent) |
| 참조 분할 | ReasonSeg val (gIoU) | 79.3 | 77.0 (SAM3 Agent) |
| 의미 분할 | Cityscapes val (mIoU) | 69.9 | 65.2 (SAM3) |
| 인스턴스 분할 | SA-Co/Gold (cgF1) | 47.5 | 24.6 (OWLv2) |
| 미터 깊이 | 4개 데이터셋 평균 (delta1) | 0.929 | 0.918 (Depth Anything 3) |
| 표면 법선 | 4개 데이터셋 평균 (평균 각도 오차) | 18.928 | 19.642 (Lotus-2) |
| 텍스트-투-이미지 | GenAI-Bench (승률) | 53.5% | 46.5% (Nano Banana Pro) |
| 이미지 편집 | ImgEdit (승률) | 47.8% | 52.2% (Nano Banana Pro) |

(논문 Table 1. 법선은 낮을수록, 나머지는 높을수록 좋다. 참조 분할의 "SAM3 Agent"와 SA-Co/Gold의 "+ Gemini" 결합 등 비교 조건이 같지 않은 항목이 있으므로 한 줄씩 직접 비교하기보다 "대체로 전문가와 견줄 만하다"로 읽는다(추정).)

![VB 깊이 인코딩: 미터 단위 깊이를 RGB 큐브의 모서리를 따라 칠하는 가역 변환(논문 Fig. 5)](figures/04_paper_vb_fig5_depth_bijection.png)

**(논문 그림, 출처: arXiv 2604.20329, Fig. 5)** 거리를 색으로 나타내려면 노선도처럼 색이 이어진 길 하나를 정해 두고, 그 길 위의 위치를 거리로 읽으면 된다. 깊이는 색 하나로 못 쓰므로 Vision Banana는 **깊이 값 d(0에서 무한대)를 RGB 큐브의 모서리를 따라가는 경로 위의 한 점**으로 바꾼다. 그림에서 경로는 검정(0 m) -> 빨강(0.8 m) -> 노랑(1.8 m) -> 초록(3.2~3.8 m) -> 청록(5.3 m) -> 파랑(8.7 m) -> 자주(13~16 m) -> 흰색(무한대)으로 이어지고 숫자는 그 색이 뜻하는 **미터 단위 깊이**다. 가까운 곳(0~2 m)은 색이 빠르게 바뀌어 **세밀하게**, 먼 곳은 느리게 바뀐다. 논문은 이유를 "로봇의 물체 잡기처럼 가까운 거리의 정확도가 더 중요하고, 스테레오/단안 깊이 벤치마크도 시차나 로그 깊이로 재기 때문"이라고 설명한다(논문 3절). 복호는 생성된 RGB를 **가장 가까운 선분에 투영**하고 선형 보간을 거꾸로 푼다. 이 매핑이 전체적으로 **일대일 대응(bijection)** 이라는 점이 포인트다. 아무 색이나 깊이로 해석되는 것이 아니라 정확히 한 방향으로만 해석된다.

![깊이 인코딩 세 가지: GenCeption의 log 매핑, Vision Banana의 멱변환, 장난감 숫자 예](figures/04_diag_depth_encoding.png)

**(일: 직접 계산, 식은 논문)** 가운데 그래프가 보여 주려는 말은 "가까운 곳의 작은 차이는 색으로 크게 벌리고, 먼 곳은 눌러 담는다"이다. Vision Banana의 식은 f(d) = 1 - (1 - d/(lambda c))^(lambda+1)이다. 여기서 d는 깊이(m)이고, lambda와 c는 곡선 모양을 정하는 상수이며, f(d)는 0과 1 사이로 압축된 값이다. lambda = -3, c = 10/3(논문의 값)을 넣으면 lambda c = -10이므로 f(d) = 1 - (1 + d/10)^(-2)가 된다. 손으로 계산하면 d = 1 m에서 1 - 1/1.21 = 0.174, d = 10 m에서 1 - 1/4 = 0.75, d = 20 m에서 1 - 1/9 = 0.889다. 곡선이 처음에는 가파르다가 평평해지며 1에 접근한다. 왼쪽 그래프는 GenCeption이 쓰는 또 다른 설계다(3.5절에서 설명). 세 번째 막대는 그 장난감 계산이다.

**p.15에 남는 의문: 슬라이드 부제의 "(w/ specialized heads)".** 이 괄호는 녹취에서 설명되지 않았다. Vision Banana 논문은 오히려 "전문 구조나 맞춤 손실 없이(without specialized architectures or custom training losses)" 최고 성능을 낸다고 쓴다(논문 3절). 슬라이드의 이 괄호가 가리키는 대상은 확인 불가다. 가장 자연스러운 해석은 p.19의 2x2 분류에서 "Specialized-Head" 칸과의 관련일 수 있다는 것이지만 추정에 불과하다.

**Vision Banana의 한계(논문 2절과 GenCeption 논문의 평가를 합쳐서).** ① **2D 이미지 한 장**이 단위라 시간 일관성이 없다. GenCeption은 이를 "이미지 공간에서 작동한다"며 비디오로 확장해 "시간 일관성을 자연스럽게" 얻는다고 위치를 정한다(논문 2.3절). ② 출력이 **RGB 이미지**여야 하므로 키포인트, 카메라 포즈 같은 sparse 출력은 직접 낼 수 없다. ③ Nano Banana Pro는 상용 폐쇄 모델이라 구조와 데이터가 공개되지 않는다(논문). GenCeption은 공개 모델 Wan 2.1을 쓴다. 이 점이 재현성의 차이다.

> 🎓 강의 메모: 발표자는 저자들의 이전 논문 비전 바나나가 제미나이에서 서비스 중이던 나노 바나나 모델을 이미지 생성으로 학습된 generator로 쓰고, 다양한 task에 쓰이도록 파인튜닝했다고 소개했다. 각 task마다 별개의 모델 백본과 별개의 손실(예: 분할은 좌표마다 지정된 라벨 값을 정답으로 학습)을 쓰는 대신 이미지 수준의 통합된 손실만 사용했고, 이미지 편집 모델이 분할과 깊이 추정도 하게 해서 기존 SOTA급 성능을 냈다고 말했다. GenCeption은 이것을 비디오 모델에 적용하는 것이 저자들의 목표였다고 했다.

**스스로 점검 (3.1)**

1. Q. Vision Banana가 인식 과제를 푸는 핵심 아이디어는? A. 정답을 규칙에 따라 색칠한 RGB 이미지로 바꾸어 이미지 생성 과제로 만들고, 생성된 이미지의 색에서 정답을 복호한다.
2. Q. 분할 결과를 정답으로 복호하는 규칙은? A. 각 픽셀을 RGB 거리가 가장 가까운 클래스 색에 배정한다.
3. Q. Vision Banana가 원래의 이미지 생성 능력을 유지한 근거는? A. 비전 데이터를 낮은 비율로 원래 학습 혼합에 섞었고, 기본 모델 대비 GenAI-Bench 승률 53.5%, ImgEdit 승률 47.8%를 확인했다.
4. Q. 깊이를 RGB로 바꿀 때 왜 멱변환을 쓰는가? A. [0, 무한대)의 깊이를 [0, 1)로 압축하고 가까운 곳(로봇 조작에 중요)을 더 세밀하게 표현하려는 것이다.
5. Q. Vision Banana를 비디오로 확장하는 동기는? A. 이미지 한 장 단위라 시간 일관성이 없고 상용 폐쇄 모델이라는 점이다.

### 3.2 From Diffusion to Feed-Forward Perception: 구조 한 장 (p.16)

![p16 From Diffusion to Feed-Forward Perception](figures/04_p16.png)

**슬라이드가 보여 주는 것.** 제목 "From Diffusion to Feed-Forward Perception". 부제는 "Video DiT -fine-tuning-> **single-pass perceiver**". 가운데 큰 글씨 "**one forward pass**". 도식은 왼쪽에서 오른쪽으로 흐른다. 이 한 장이 GenCeption의 **전체 구조**이므로 두 부분(입력-DiT, DiT-출력)으로 나누어 확대해 읽는다.

![p16 확대: 입력 쪽 - 입력 비디오, 텍스트 프롬프트, 학습 토큰이 Pretrained DiT로 들어간다](figures/04_p16_crop_a.png)

**입력 쪽 블록을 위에서 아래로.**

1. **Input Video**(고릴라가 걷는 영상, 필름 모양): 인식하려는 **실제 입력**. 노이즈가 아니라 **깨끗한 영상**이다.
2. **VAE Encoder**(파란 사다리꼴, 눈송이): 영상을 latent로 압축. **frozen**.
3. **Video Tokens**(격자 큐브): 압축된 3차원 격자(시간 x 높이 x 너비)다. DiT 입장에서는 21 x 30 x 52 = 32,760개의 토큰이 된다(기초 2.3의 계산, 일).
4. **Text Prompt**(둥근 상자): "Target Task: Depth, Normal, Segmentation, Dense Pose, Camera Raymap, 2D Keypoint, 3D Keypoints ..." 라는 task 목록이 상자에 보인다. 실제로는 이 중 **하나를 지정하는 문장**이 들어간다(슬라이드에서 확인되는 것은 task 목록 텍스트가 들어간다는 것까지).
5. **Text Encoder**(주황 사다리꼴, 눈송이): 문장을 숫자 벡터들로. **frozen**.
6. **Text Tokens**(가는 가로 막대).
7. **Learnable Tokens**(작은 가로 막대, 불꽃): **사람이 주는 입력이 아니라 학습으로 얻는 토큰**. 논문 3.3절의 설명은 "**비디오 프레임당 하나, 총 T개**의 학습 토큰을 영상 latent에 덧붙인다".
8. **Pretrained DiT**(가운데 큰 초록 상자, 불꽃, "t=0"): 세 종류의 토큰을 받는다.

![p16 확대: 출력 쪽 - 영상 토큰은 VAE decoder로, 학습 토큰은 MLP로. Dense 6종, Sparse 3종](figures/04_p16_crop_b.png)

**출력 쪽 블록.**

1. DiT가 낸 **Video Tokens** -> **VAE Decoder**(파랑, 눈송이) -> **Dense Vision Tasks** 여섯 종: Normal Video(보라-초록 색조의 법선), Depth Video(회색조 깊이), Foreground Segmentation Video(전경 흰색, 배경 검정), Open-World Segmentation Video(말로 지정한 물체의 흰 마스크), DensePose Video(몸 부위를 색으로 구분), Camera Raymap Video(분홍-파랑 그라데이션 안에 파란 사각형).
2. DiT가 낸 **Learnable Tokens** -> **MLP**(분홍 사다리꼴, 불꽃) -> **Sparse Vision Tasks** 세 종: 2D Keypoints(영상에 그려진 초록 골격 점), 3D Keypoints(3D 골격), Camera Pose(카메라 위치와 방향 그림).
3. shape: 슬라이드에는 수치 표기가 없다. 앞 절의 계산은 논문의 해상도, 프레임 수, 압축 비율에서 필자가 구한 것이다.

![GenCeption 블록 다이어그램(필자 도식): 입력 shape, frozen/학습 구분, dense와 sparse 출구](figures/04_diag_arch_blocks.png)

**(일: 직접 그린 도식)** 위 도식은 슬라이드의 구조에 텐서 모양과 손실의 위치를 덧붙인 것이다. 한 냄비(DiT)에 세 가지 재료(영상, 텍스트, 학습 토큰)를 넣고, 다 되면 접시만 둘(영상 출구, 숫자 출구)로 나눠 담는 모양이라고 보면 쉽다. 들어올 때는 세 가지가 서로 다른 종류의 토큰이지만 DiT 안에서는 같은 계산(attention과 MLP)을 거치고, 나갈 때만 다시 용도에 맞는 부품(VAE decoder 또는 MLP)으로 나뉜다. 이 '모두 같은 몸통, 출구만 다르다'는 구조가 슬라이드가 말하는 통일의 실체다. 그림에서 **눈송이는 frozen**(VAE 인코더/디코더, 텍스트 인코더), **불꽃은 학습**(DiT, 학습 토큰, MLP)이다. 이 아이콘 구분은 슬라이드의 관례에서 읽은 것이고 범례는 없다(추정). 오른쪽 위 문구는 dense 출력의 L2가 **latent 공간**에서, 오른쪽 아래는 sparse의 L2가 **출력 공간**에서 계산됨을 뜻한다(논문 3.5절). 읽는 순서는 슬라이드와 같다. (일)

![논문 Fig. 4: GenCeption 구조 개요(슬라이드 p.16의 원본)](figures/04_paper_gen_fig4_architecture.png)

**(논문 그림, 출처: arXiv 2607.09024, Fig. 4)** 이 그림이 슬라이드 p.16의 원본이다. 캡션을 번역하면 "텍스트-투-비디오 확산 모델에서 개조한 **단순하지만 강력한** 구조다. 입력 비디오와 원하는 출력을 지정하는 텍스트 프롬프트를 주면, 주로 **합성 데이터**로 학습된 통합 모델이 dense와 sparse 인식 과제를 **한 번의 forward pass**로 수행한다. dense 과제는 감독을 latent 공간에서 효율적으로 줄 수 있는 **RGB 환경 공간(ambient space)** 에 통일되고, sparse 과제는 DiT의 **추가 입력인 학습 토큰**으로 실현된다." 이 캡션에서 두 가지가 더 분명해진다. 첫째, 모델은 '주로 합성 데이터'로 학습되었다. 둘째, dense 과제가 'RGB ambient space'에서 통일된다는 표현이 보여 주듯 RGB는 단지 화면에 보이는 방식이 아니라 학습이 정답과 견주는 공간(latent로 인코딩된 RGB)이다. 슬라이드만 보면 놓치기 쉬운 부분이다.

#### 블록별로 무슨 일을 하고, 빼면 어떻게 되나 (논문 3.2~3.3절 + 필자 해설)

| 블록 | 입력 -> 출력 | 하는 일 | 왜 있나 | 없애거나 바꾸면 |
|---|---|---|---|---|
| VAE encoder (frozen) | 81x480x832x3 -> 21x60x104x16(일) | 영상을 latent로 압축 | DiT가 다룰 수 있는 크기로 줄임 | 픽셀 직접 처리는 계산 불가능한 크기. 또 학습하면 사전학습된 latent 규약이 깨짐 |
| text encoder (frozen) | 문장 -> 텍스트 토큰 | task 이름을 벡터로 | 하나의 모델로 task를 지정 | 제거하면 task별 모델/출구가 필요(= 통일성 상실) |
| Pretrained DiT (학습) | 토큰들 -> 같은 모양의 토큰들, t=0 | 영상에서 task 결과를 계산 | 시공간 prior의 저장소 | scratch면 loss가 거의 안 내려감(p.22) |
| 학습 토큰 x T (학습) | (영상 토큰 + 이 토큰) -> 요약 토큰 | sparse 출력을 담는 자리 | 숫자 출력은 영상이 아님 | 없으면 키포인트/포즈를 RGB로만 표현해야 함(정밀도 손실) |
| VAE decoder (frozen) | 출력 latent -> RGB 영상 | dense 출력을 영상으로 | 감독도 같은 공간에서 | 바꾸면 사전학습 정렬 상실 |
| MLP (학습) | 학습 토큰 -> K차원/프레임 | 숫자 좌표를 직접 회귀 | 정확한 좌표 필요 | 제거하면 sparse 불가능. p.17은 이것이 "진짜 head-free는 아님"의 근거라고 지적 |

#### "diffusion"에서 "feed-forward"로 바꾸는 세 가지 수정 (논문 3.2절)

논문은 이를 세 가지로 요약한다. 모두 "원래 사전학습 방식과 **최대한 같게** 두어(maximize compliance with the original pre-training regime) 사전학습 표현을 보존한다"는 원칙을 따른다(논문 3.1절).

1. **입력을 노이즈 latent 대신 깨끗한 입력 영상의 latent로 바꾼다.** "노이즈 낀 비디오 latent 대신 입력 비디오의 clean latent를 DiT에 넣고 **forward pass를 한 번만** 수행한다."
2. **시간 단계를 t = 0으로 고정한다.** "입력이 노이즈가 없음을 알리기 위해 조건 시간 단계를 **t = 0**으로 고정한다. 이는 생성 Rectified Flow 과정의 **종료점**에 해당한다."
3. **출력의 부호를 뒤집는다.** DiT는 Rectified Flow 목표 **v = epsilon - x0**를 예측하도록 사전학습되었으므로 "DiT의 원시 출력에 **부호를 반전(negate)** 한 뒤 손실이나 디코더로 넘긴다. 반전된 출력 -v = x0 - epsilon이 목표 영상의 latent와 더 가깝게 정렬되어 경험적으로 수렴을 가속하고 성능을 높인다."

세 번째 수정의 직관을 필자가 풀어 보자(추정). 결론부터 말하면, 부호를 뒤집으면 사전학습된 DiT는 "입력을 거의 그대로 복사하는 함수" 근처에서 출발한다. 이유는 이렇다. 사전학습된 DiT는 "현재 입력 x에서 노이즈 쪽 방향을 향한 속도 v = epsilon - x0"를 내도록 학습되었다. 입력이 깨끗한 영상 x0 자체라면, 모델의 원시 출력은 대략 **-x0 + (노이즈 성분)** 이다(여기서 한 일: v 식에 입력이 x0라는 사실을 넣었다). 이것을 뒤집으면 **x0 + ...**, 즉 **입력 영상의 latent 자체와 비슷한 값**이 된다(여기서 한 일: 부호를 반전했다). 파인튜닝은 그 위에서 "복사 대신 깊이 영상으로 바꾸기"라는 **작은 수정**만 배우면 된다. 그러면 학습이 빨라지는 이유가 설명된다. 이것은 논문이 직접 쓴 설명이 아니라 위 인용문(정렬되어 수렴이 빠르다)과 정의 v = epsilon - x0에서 필자가 유도한 해석이다.

논문은 또 "**DiT를 강력한 특징 추출기로 다시 본다**"고 쓴다. 쉽게 말해 DiT를 영상을 그려 내는 기계가 아니라 영상에서 쓸 만한 정보를 뽑아 주는 기계로 쓴다는 뜻이다. Rectified Flow, t=0, 부호 반전을 쓰는 이유는 "사전학습 backbone에서 **가장 정보량이 풍부한 특징**을 뽑기 위해서"이고 "중간 층이 아닌 **마지막 층의 특징**을 직접 사용하므로 뒤의 decoder와 구조 변경 없이 정렬된다"(논문 3.2절). 이 설계가 "디코더를 그대로 쓸 수 있다"는 장점을 만든다.

![원래 생성(50 step)과 GenCeption(1 step)의 호출 방식 비교와 시간](figures/04_diag_diffusion_vs_ff.png)

**(일: 직접 그린 도식)** 이 도식은 기초에서 한 번 보았지만 여기서 의미가 구체화된다. 스케치를 50번 덧그려 완성하는 방식과 한 번에 읽어 내는 방식의 차이다. 위 줄은 노이즈에서 시작해 DiT를 50번 부르는 원래의 생성 호출이고, 아래 줄은 깨끗한 latent를 받아 DiT를 t=0에서 **딱 한 번** 부르는 GenCeption이다. 논문 4.2절의 측정: 1.3B 모델은 단일 v6e TPU에서 81프레임 480x832 영상을 **5.92초**(13.6 FPS)에 처리하고 그중 DiT가 0.96초, 메모리 15.3 GB다. 14B 모델은 **10.03초**(8.0 FPS), DiT 5.11초, 메모리 42.8 GB다. 텍스트 인코더(10 GB)와 VAE(0.25 GB)는 공유하고 시스템 메모리로 내려 속도를 대가로 VRAM을 아낄 수 있다(논문 4.2절). 14B DiT 5.11초는 50번 반복하면 약 256초(일: 곱셈, CFG 등 무시)이므로 1 step 덕분에 **DiT 계산이 약 50배** 줄어든다.

> 🎓 강의 메모: 발표자는 이 논문이 "비디오 모델이 생성하는 데 오래 걸리므로 원스텝으로 단순화해 빨리 결과를 뽑게끔 파인튜닝했다"고 설명했다. 위 5.92초/10.03초는 "원스텝"이 여전히 가볍지 않음을 보여 주며 p.26의 비용 토론으로 이어진다.

#### 설계 선택이 의미하는 것 (무엇을 강조하고 무엇을 희생하나)

- **텍스트는 "과제 선택자"에 가깝다.** 텍스트 토큰에 "Depth"만 넣어도 되므로 텍스트는 지시를 길게 풀어 쓰는 통로가 아니라 **어떤 출력 모드를 낼지 고르는 스위치**다. 반면 입력 영상은 DiT 토큰의 압도적 다수(32,760개 대 수십 개 텍스트 토큰)이고 정답은 영상에서 결정된다. 이 설계는 **영상 쪽 정보를 강조하고 텍스트 지시의 자유도를 희생**한다(추정). 다만 참조 표현 분할(Ref-DAVIS, MeViS)에서는 문장이 "누구를 분할할지"를 정하므로 텍스트가 더 중요한 과제도 있다. 논문은 이 모델이 "복잡한 문장 이해에서 SAM3보다 강하다"고 평가한다(논문 4.4절).
- **frozen VAE/텍스트 인코더, 학습되는 DiT.** 압축과 언어 표현은 그대로 두고 **시공간 계산부만** 바꾼다. 이것은 "사전학습의 공간(latent)과 어휘(text embedding)를 보존"하는 대신 DiT 내부 계산을 모두 새 과제에 열어 놓는 선택이다. 비용은 14B 파라미터 전체를 갱신해야 한다는 점이다(논문이 LoRA 등 부분 학습을 쓰는지는 확인 불가).
- **t=0, 1 step.** 확률적 샘플링(매번 다른 영상)을 버리고 **결정적 함수**를 택한다. 인식 과제의 정답은 입력에서 거의 결정되므로 합리적이다. 대신 "여러 번 뽑아서 가장 좋은 것을 고르는" 논문 1식의 추론 시간 확장은 쓸 수 없다.

**스스로 점검 (3.2)**

1. Q. GenCeption이 diffusion을 feed-forward로 바꾸기 위해 한 세 가지는? A. 입력을 깨끗한 영상 latent로, 시간 단계를 t=0으로 고정, 출력 부호 반전(-v = x0 - epsilon).
2. Q. 눈송이와 불꽃이 가리키는 부품은? A. 눈송이(frozen) = VAE 인코더/디코더, 텍스트 인코더. 불꽃(학습) = DiT, 학습 토큰, MLP.
3. Q. 학습 토큰은 몇 개이고 왜 그만큼인가? A. 프레임당 하나(81개). sparse 출력(키포인트, 포즈)이 프레임마다 하나씩 나오기 때문이다.
4. Q. 14B 모델이 한 번의 forward에 필요한 시간과 메모리는? A. 약 10.03초(DiT 5.11초), 42.8 GB(논문 4.2절, 단일 v6e TPU, 81프레임 480x832).
5. Q. 논문이 마지막 층의 특징을 쓰는 이유는? A. 그 위의 decoder와 구조 변경 없이 정렬되기 때문이다.

> **자주 헷갈리는 점.** ① "t=0은 '시작'인가?" 확산에서 흔히 t=0을 시작으로 쓰는 문헌도 있지만 이 논문은 "생성 Rectified Flow 과정의 **종료점**(깨끗한 쪽)"이라고 정의한다. 읽을 때 문헌마다 방향이 다를 수 있다. ② "한 번 통과하니 모델이 작아졌나?" 아니다. 14B 그대로이고 호출 횟수만 줄었다. ③ "입력이 노이즈 없는 영상이면 생성 모델의 능력을 쓰는 것인가?" 생성 능력(노이즈에서 만들기)이 아니라 **사전학습으로 얻은 표현과 계산 회로**를 재사용한다. 그래서 논문은 DiT를 "특징 추출기"로 본다.
