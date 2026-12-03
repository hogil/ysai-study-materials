### 1.5 p6: 이미지 생성과 비디오 생성은 무엇이 다른가

![p6 Generating images vs videos: 이미지용 U-Net(2D 입력 x_t)과 비디오용 U-Net(3D 상자 입력 x_t), 그 아래 데이터베이스, 서버 랙, 불타는 돈다발 그림](figures/05_p06.png)

![p6 확대: 왼쪽 Image 확산 U-Net 구조, 오른쪽 Video 확산 U-Net 구조. 입력 x_t와 출력 ε_θ(x_t, t)가 이미지에서는 평면, 비디오에서는 입체 상자](figures/05_p06_crop_a.png)

**그림 읽기.** 슬라이드 위쪽은 두 줄의 비교다. 왼쪽 "Image": 고양이 사진 x_t가 보라색 막대로 그린 U-Net(층마다 크기가 줄었다 커지는 모양의 신경망)을 통과해 ε_θ(x_t, t)(잡음 예측)가 나온다. 아래의 "Time Representation"(작은 칸 다섯 개)과 "Fully-connected Layers"(주황 막대)는 시각 t를 숫자 벡터로 바꿔 U-Net의 각 층에 알려 주는 경로다(점선 화살표). 오른쪽 "Video": 구조는 똑같은데 입력 x_t와 출력이 **평면이 아니라 입체 상자(큐브)** 로 그려져 있다. 상자의 세 번째 축이 시간이다. 아래쪽 세 그림은 **데이터베이스(저장된 데이터), 서버실(계산), 불타는 돈다발(비용)** 로, "비디오는 데이터도 계산도 돈도 훨씬 많이 든다"는 뜻이다(슬라이드). 교수의 설명도 같다. 이미지 모델을 만드는 방식을 비디오 모델에 그대로 하려면 "데이터도 많이 필요하고 연산량도 많이 필요하다"(강의 02:16).

**왜 그렇게 커지는가: 숫자로 보자 (일: 직접 계산, 설명용 가정).**

- **값의 개수.** 256x256 RGB 이미지는 3 × 256 × 256 = 196,608개의 값이다. 16프레임 비디오는 그 16배인 3,145,728개다. 길이가 5초(24 fps 가정 120프레임)이면 7.5배 더 커진다.
- **어텐션 비용.** 이미지를 16x16 패치로 쪼개면 토큰이 (256/16)^2 = 256개다. 모든 토큰이 서로 보는 full attention의 쌍은 256^2 = 65,536이다. 16프레임 비디오는 토큰이 256 × 16 = 4,096개이고 쌍은 4,096^2 = 16,777,216이다. **토큰은 16배인데 어텐션 쌍은 256배**다. 어텐션 계산이 토큰 수의 제곱으로 늘기 때문이다.
- **데이터.** 이미지는 인터넷에 수십억 장이 있지만 "품질 좋고 설명 글이 붙은 비디오"는 훨씬 적다. 슬라이드의 데이터베이스 아이콘이 이 부족을 가리킨다고 읽을 수 있다(추정).

이 비용 문제의 해결책으로 나온 것이 (1) 영상을 VAE로 압축해 토큰 수를 줄이기, (2) 공간과 시간 어텐션을 나누기, (3) 이미 학습된 이미지 모델을 재사용하기(다음 절 p7)다. (1)(2)는 3장, (3)은 곧 본다. 월드 모델에서는 여기에 (4) "어텐션을 일부만 보게 만들기"(causal, 창, KV cache)가 더해지고, 이것이 3절의 주제다.

**자주 헷갈리는 점.** "비디오 모델 = 이미지 모델 여러 번"이 아니다. 프레임을 따로따로 만들면 프레임 사이가 이어지지 않아 깜빡거린다. 시간축을 **같이** 다뤄야 하므로 입력이 입체가 되고 비용이 폭증한다(일).

### 1.6 p7: 이미지 모델을 부풀려서 비디오 모델 만들기 (HARIVO)

![p7 Inflating text-to-image model: Frozen T2I model, Train temporal layers, Public dataset / backbones. 오른쪽 HARIVO 구조도, 각주 HARIVO ECCV 2024](figures/05_p07.png)

![p7 확대: 얼린(눈송이) T2I U-Net 사이에 불꽃 표시의 시간 층을 끼운 구조. Mapping network, Frame-wise token generator, Temporal regularized self-attention loss, Decoupled Contrastive loss](figures/05_p07_crop_a.png)

**슬라이드 읽기.** 왼쪽 불릿 세 줄이 방법의 요약이다. "Frozen T2I model"(이미 학습된 텍스트-이미지 모델을 **얼린다**, 즉 파라미터를 고치지 않는다), "Train temporal layers"(그 사이에 새로 끼운 **시간 층만** 학습한다), "Public dataset / backbones"(공개 데이터와 공개 모델만 쓴다). 오른쪽 구조도(확대)에서 회색 U-Net이 얼린 T2I 모델이고 눈송이 그림이 "얼림"을, 불꽃 그림이 "학습함"을 나타낸다. 주황색 막대 몇 개가 "Injected temporal layers"(끼워 넣은 시간 층)다. 그 밖에 라벨이 붙은 부품이 네 개다. "Mapping network"(왼쪽 세로 막대), "Frame-wise token generator"(아래 작은 상자, "text"에서 프레임별 토큰을 만든다), 그리고 두 가지 손실 "Temporal regularized self-attention loss"와 "Decoupled Contrastive loss"다. 각주는 HARIVO: Harnessing Text-to-Image Models for Video Generation, ECCV 2024다(슬라이드).

**왜 이렇게 하나.** 이미지 모델은 이미 "고양이가 어떻게 생겼는지, 햇빛이 어떻게 비치는지" 같은 **외관 지식**을 잘 안다. 비디오 모델이 새로 배워야 할 것은 "프레임이 시간에 따라 부드럽게 이어지는 규칙"뿐이다. 외관 지식은 얼려서 재사용하고 시간 규칙만 새로 학습하면 데이터와 계산이 훨씬 적게 든다(일: 일반 설명). 비유하면 이미 그림을 잘 그리는 화가에게 "연속 동작 그리는 법"만 새로 가르치는 것이다. 가상의 숫자로 하면, 전체 10억 파라미터 중 시간 층이 1억개이면 학습 대상은 10%다(설명용 가정).

**논문이 말하는 것 (논문).** HARIVO 초록은, 앞선 방법(AnimateDiff)이 T2I를 얼리고 시간 층만 학습했는데 자신들은 여기에 **mapping network와 frame-wise token을 갖춘 고유 구조**, **시간적 매끄러움을 위한 새로운 손실**, **gradient 샘플링 보정 기법**을 더했다고 쓴다. 얼린 Stable Diffusion 위에 만들기 때문에 학습이 단순하고 ControlNet, DreamBooth 같은 기성 도구와 그대로 합쳐 쓸 수 있다고 한다(논문 초록). 슬라이드의 두 손실 이름이 이 "시간적 매끄러움"과 연결되지만, 각 손실의 정확한 수식은 이 슬라이드와 강의에 없다(확인 불가, 3장과 논문 참조).

**교수의 평가.** 교수는 이 방식이 "어느 정도 성공은 했지만 더 잘하기 위해 비디오 모델을 [처음부터] 어떤 방식으로 만든다"는 큰 흐름을 설명했다고 말했다(강의 02:16-03:10). 즉 불리기(inflate)는 **초기의 효율적 접근**이고, 현재 최신 모델은 비디오 전용 구조로 대규모 학습한다는 맥락이다(강의). 참고로 HARIVO의 마지막 저자 Youngjung Uh는 이 수업 슬라이드 1쪽의 발표자 이름(어영정)과 같은 사람으로 보이며(논문 저자 목록, 추정), 그래서 복습에 자기 연구가 들어갔다고 읽을 수 있다(추정).

**이 방식이 월드 모델과 어떻게 이어지나.** 월드 모델 중 다수가 "이미 좋은 비디오 모델에서 시작해 액션을 조건으로 추가하는" 방식을 쓴다. GameNGen은 Stable Diffusion 1.4를 그렇게 개조했고(5.2절), Cosmos 3와 UniState의 어댑터도 사전학습 모델을 대부분 고정한 채 일부만 학습한다(6절, 9절). "얼리고 일부만 학습"은 이 장 전체의 반복되는 패턴이다.

**스스로 점검.** Q. "T2I 모델을 inflate한다"는 말의 뜻은? A. 이미지 생성 모델에 시간 층을 끼워 비디오를 만들 수 있게 확장하는 것. Q. 어느 부분이 학습되고 어느 부분이 얼려지나? A. 원래 T2I U-Net은 얼리고(눈송이), 새로 끼운 시간 층과 mapping network 등만 학습한다(불꽃). Q. 장점은? A. 외관 지식을 재사용해 데이터와 계산을 아낀다. 대가는? A. 비디오 전용 구조보다 시간 표현의 자유가 제한될 수 있다(일).

### 1.7 p8: 큰 그림, "무엇을" x "언제" 조건을 주는가

![p8 A big picture: What x when. 가로축 content, appearance, structure, viewpoint, motion, dynamics, 세로축 per frame closed loop / per frame open loop / once before generation. 오른쪽 위 방향키 5개와 model, 오른쪽에 영상 예시들, 왼쪽 아래 prompt rewriter](figures/05_p08.png)

![p8 확대 (a): 표. 맨 위 줄(붉은 배경) dynamics 칸에 action, 가운데 줄 viewpoint 칸에 camera, 맨 아래 줄 content 칸에 text](figures/05_p08_crop_a.png)

**표 읽기.** 이 슬라이드는 "비디오를 만들 때 줄 수 있는 조건"을 **두 축**으로 정리한 지도다. 가로축(제목 "what the signal specifies")은 신호가 **무엇을** 지정하는가다. content(내용), appearance(외관), structure(구조), viewpoint(시점), motion(움직임), dynamics(동역학) 여섯 칸이다. 세로축(왼쪽 "when it arrives")은 신호가 **언제** 도착하는가다. 위에서 아래로 "per frame, closed loop"(프레임마다, 닫힌 고리, 붉은 배경), "per frame, open loop"(프레임마다, 열린 고리), "once, before generation"(생성 전에 한 번)이다. 표 안에는 세 개의 둥근 상자가 있다. 맨 아래 줄 content 칸의 **text**, 가운데 줄 viewpoint 칸의 **camera**, 맨 위 줄 dynamics 칸의 **action**이다. 교수는 "어떤 입력을 줄 것인가, 언제 입력을 줄 것인가를 가로 세로로 늘어뜨려서 표현해 봤다"고 소개했다(강의 03:10). 사진들(춤 포즈, 고양이 카메라 궤적 등)이 표 위에 겹쳐 올라와 있어 어느 칸의 예인지 약간 모호하다. 그림 요소와 칸의 대응은 아래처럼 읽는다.

| 위치 | 슬라이드의 그림 | 교수의 설명 |
|---|---|---|
| once / content | 텍스트 "a cat on a sofa" | 고양이가 소파에 뛰어오른다 같은 묘사를 생성 전에 **한 번만** 준다 |
| per frame / structure | 인물 사진 + 뼈대 그림 + 인물 사진 | 프레임마다 이런 움직임(포즈)을 하라고 **프레임별 구조**를 준다 |
| per frame / viewpoint | camera 상자와 고양이 4컷 | 가운데 고양이를 다른 시점에서 보도록 **프레임마다 카메라**를 지정 |
| once / appearance (p12의 라벨 image · reference) | 상자가 놓인 영상 | 시작 이미지를 조건으로 한 번 줌, 프롬프트 예 "검은 파이프에서 공이 튀어나간다" (칸 대응은 p12 기준, 이 슬라이드에서는 그림이 겹쳐 있다) |
| per frame / dynamics | 방향키 5개 -> model -> 프레임 7장, 파란 페인트 영상 | 방향키로 "이동할 곳"을 프레임마다 주는 **액션** |

**세로축을 이해하자: open loop와 closed loop.** "once"는 영상 전체에 대한 설명을 처음에 한 번 주는 것이다. "per frame, open loop"는 프레임마다 조건(포즈, 카메라 등)을 주지만 **전부 미리 정해서 한꺼번에** 넣는다. "per frame, closed loop"는 프레임마다 조건을 주되 **직전에 만들어진 프레임을 보고 나서** 정한다. 여기서 보이는 차이가 이 장 전체의 열쇠다(2.3절에서 자세히). 교수는 지난 시간에는 이 표의 위 두 줄을 다뤘고, 맨 위 closed loop 줄(액션)은 "이제 오늘 다룬다"고 했다(강의 04:41-06:06, 16:23).

![p8 확대 (b): 왼쪽 아래 prompt rewriter. "a cat on a sofa" -> prompt rewriter (an LLM or VLM) -> 학습 캡션 같은 긴 문장 -> video model](figures/05_p08_crop_b.png)

**프롬프트 리라이터(확대 b)는 왜 있나.** 사용자는 "a cat on a sofa"처럼 짧게 쓴다. 그런데 모델은 "A ginger tabby cat rests on a beige linen sofa, soft afternoon light, shallow depth of field, static camera, 4k" 같은 **길고 자세한 캡션**으로 학습되었다. 슬라이드의 라벨이 그대로 "what the user types"(사용자가 치는 것)와 "what the training captions looked like"(학습 캡션이 생긴 모양)다. 그래서 LLM이나 VLM으로 짧은 글을 학습 캡션 스타일로 **다시 써 주는** 중간 단계를 둔다. 입력의 분포를 학습 때와 맞추는 것이다. Cosmos 3도 "Reasoner를 프롬프트 업샘플러로 쓰는" 기능을 제공한다고 논문 6.3.2절에서 다룬다(논문 목차). 뒤에 나올 "학습 조건과 샘플링 조건의 불일치"(3.5절)도 같은 종류의 고민(입력 분포 맞추기)이다(추정: 연결은 필자의 해석).

**작은 연습 (일).** 다음 조건을 칸에 놓아 보자. (1) "고양이가 소파에 뛰어오른다" -> once, content. (2) 사람 춤을 뼈대 영상으로 지정 -> per frame, structure, open loop. (3) 카메라가 고양이 주위를 돈다 -> per frame, viewpoint, open loop. (4) 게임 방향키를 누르며 화면을 본다 -> per frame, dynamics, closed loop. 같은 "프레임마다 주는 조건"이라도 (2)(3)은 영상이 나오기 전에 전체를 다 정할 수 있고, (4)는 직전 화면을 봐야 다음 입력이 정해진다. 월드 모델은 (4)번 칸을 채운다.

**스스로 점검 (1절).**

1. Q. "무엇 x 언제" 표의 가로축과 세로축은? A. 가로: 신호가 지정하는 것(content, appearance, structure, viewpoint, motion, dynamics). 세로: 신호가 도착하는 때(once / per frame open loop / per frame closed loop).
2. Q. 월드 모델이 채우는 칸은? A. per frame, closed loop 행의 dynamics(action) 칸.
3. Q. 흐름 매칭에서 정답 속도는? A. 슬라이드의 가장 단순한 버전에서 X_1 - X_0, 직선 위 어디서나 같은 상수.
4. Q. 오디오-비디오 모델 주제는 왜 뒤로 미뤘나? A. 월드 모델, forcing, physics를 한 줄거리로 엮는 편이 낫다고 교수가 판단했다(강의 00:00).
