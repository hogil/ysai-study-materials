## 9. 결과물 조종하기 (3): 구조 조건과 개인화 (슬라이드 p.46-49)

앞의 두 절은 텍스트가 모호한 부분을 보완했다(구도 보존, 스타일 참조). 이 절은 텍스트로는 **원리적으로 지정하기 어려운** 두 가지 요구를 다룬다. 하나는 **구조(사람의 자세, 윤곽, 깊이)**이고, 다른 하나는 **특정 대상(우리 집 강아지, 내 얼굴)**이다. 교수는 이 전환을 이렇게 말했다(강의, 28:13). 말로 조정하기 어려운 경우, 특히 사람의 포즈는 말로 하기가 정말 어렵다. 또 "아무 이미지를 만드는 것이 아니라 내 얼굴, 우리 강아지를 넣어 만들고 싶다"는 수요도 있다.

### 9.1 ControlNet: 엣지, 키포인트, 깊이 이미지를 조건으로 (p.46)

![p46 ControlNet: using (edge, keypoint, depth) images as conditions. 왼쪽 포즈 제어 데모 화면, 오른쪽 깊이 맵과 생성된 무용수 이미지](figures/01_p46.png)

제목은 "ControlNet: using (edge, keypoint, depth) images as conditions"(엣지, 키포인트, 깊이 이미지를 조건으로 사용)다. **왼쪽**은 웹 데모 화면이다. 위에 "Control Stable Diffusion with Human Pose"(사람 포즈로 Stable Diffusion을 제어)라는 제목이 있고, 입력 이미지 칸에는 흰 옷을 입은 남자 사진이 있으며, 프롬프트 칸에 "Chef in the kitchen"(주방의 요리사), 아래에 Run 버튼과 Advanced options가 있다. 오른쪽 결과 칸은 3행 2열인데, 맨 위 왼쪽이 검은 배경에 색색의 선으로 그린 사람 뼈대(키포인트)이고, 나머지 다섯 칸이 같은 자세를 한 요리사 사진들이다(요리사 모자, 주방, 불꽃). **오른쪽 위**는 깊이 맵(회색조에서 밝을수록 가까운 곳)이고 그 옆에 같은 자세로 춤추는 화려한 옷의 인물 이미지, **오른쪽 아래**는 또 다른 깊이 맵과 같은 자세의 운동선수 같은 인물이 경기장에서 공중으로 뛰어오른 이미지다.

이 데모가 보여 주는 입출력은 이렇다. 입력은 **텍스트 프롬프트 + 구조 이미지**(뼈대 또는 깊이 맵), 출력은 **그 구조를 지키면서 프롬프트의 내용으로 그린 이미지**다. 사람 사진에서 자동으로 뼈대를 뽑아(교수: "이 사람에서 스켈레톤을 뽑아서") 그 자세에 맞는 이미지를 만든다(강의, 28:13). "팔을 45도로 들고 왼발을 뒤로 빼고"를 말로 정밀하게 쓰기는 어렵지만, 뼈대 이미지는 그것을 정확히 담는다. 구조 정보를 텍스트가 아닌 **이미지 조건**으로 주어 "말로 못 하는 것"을 푼다.

**어떻게 만드는가**(논문 Zhang 외, ControlNet, arXiv 2302.05543). 사전학습된 Stable Diffusion을 **그대로 잠그고(freeze)**, 그 일부를 복제한 **학습 가능한 복사본**에 조건 이미지를 입력해 학습한다. 둘은 **zero convolution**으로 연결한다.

![ControlNet 논문 Fig. 2: (a) 원래 신경망 블록, (b) 잠긴 블록 + 학습 가능한 복사본 + zero convolution 두 개, 조건 c](figures/01_paper_cn_fig2.png)

**(논문 Zhang 외, Fig. 2)** (a) Before는 입력 x가 "neural network block"을 지나 출력 y가 되는 단순한 블록이다. (b) After는 원래 블록이 자물쇠 표시와 함께 "neural network block (locked)"로 바뀌었고(파라미터 고정), 오른쪽 점선 상자 "ControlNet" 안에 **"trainable copy"**(학습 가능한 복사본)가 있다. 조건 c는 위에서 "zero convolution"(첫 번째)을 거쳐 x와 더해져(원 안의 +) 복사본으로 들어가고, 복사본의 출력은 다시 "zero convolution"(두 번째)을 거쳐 원래 블록의 출력에 더해진다(아래의 +). 결과가 y_c다. 논문의 식은 y_c = F(x; Theta) + Z(F(x + Z(c; Theta_z1); Theta_c); Theta_z2)이고, Z는 가중치와 편향을 0으로 초기화한 1 x 1 합성곱이다. 학습 첫 단계에서는 두 Z 항이 모두 0이어서 y_c = y다. 즉 **처음에는 원래 모델과 완전히 같다.**

숫자 예(일: 필자의 토이). F(x) = 2x인 한 개의 블록, x = 1, 조건 c = 0.5라 하고 복사본이 처음엔 F와 같다고 하자. 초기에는 두 zero convolution의 가중치가 0이므로 y_c = 2 + 0 = 2(원래와 같음). 학습이 몇 번 진행되어 첫 번째 가중치가 0.2, 두 번째가 0.1이 되었다면 Z(c) = 0.1, F(x + 0.1) = 2.2, Z(2.2) = 0.22이므로 y_c = 2.22다. 조건의 영향이 **0에서 서서히 자란다.** 이 설계의 이유는 논문에 따르면 학습 초기에 해로운 잡음이 복사본의 은닉 상태에 영향을 주지 않도록 하고, 복사본이 사전학습 모델의 능력을 그대로 가진 채 출발하게 하는 것이다. 출력이 0이어도 zero convolution의 가중치 기울기는 입력 특징에 의해 0이 아니므로 학습이 시작된다(일: 합성곱 가중치의 기울기는 입력 특징에 비례한다).

![ControlNet 논문 Fig. 3: Stable Diffusion의 U-Net(왼쪽 회색 잠금 블록)과 ControlNet(오른쪽 파란 학습 블록과 zero convolution)](figures/01_paper_cn_fig3.png)

**(논문 Zhang 외, Fig. 3)** 왼쪽 열(a) "Stable Diffusion"은 잠긴 U-Net이다. 위에 Prompt c_t와 Time t의 인코더(둘 다 잠금), 입력 z_t, 인코더 블록 A(64 x 64), B(32 x 32), C(16 x 16), D(8 x 8)가 각각 3번 반복(x3)되고, 가운데 Middle Block(8 x 8), 그리고 대칭인 디코더 블록 D, C, B, A, 출력 epsilon_theta(z_t, t, c_t, c_f)가 있다. 오른쪽 열(b) "ControlNet"은 인코더 블록 A~D와 Middle Block의 **학습 가능한 복사본**(파란색)이고, 입력은 z_t와 조건 c_f(그림 위 "Condition c_f")를 zero convolution을 거쳐 더한 것이다. 복사본의 각 출력은 **zero convolution**을 거쳐 U-Net의 **디코더 쪽 블록**에 더해진다(오른쪽 세로로 내려오는 선과 아래의 여러 zero convolution). 읽을 점: (1) 복사본은 U-Net의 인코더 부분(그리고 middle)만 복제한다. (2) 조건의 영향은 디코더의 각 해상도 단계로 주입된다. (3) 텍스트 프롬프트와 시간 t는 기존 경로로만 들어가고 ControlNet은 그것에 추가로 조건 c_f(엣지, 포즈, 깊이 등)를 받는다.

**설계 선택의 의미**(일, 논문 기반 해석). 이 구조는 **구조(공간) 정보는 새 이미지 조건이, 의미(무엇인가)는 텍스트가** 맡게 한다. 얻는 것은 원래 모델의 품질과 텍스트 이해를 보존하면서 새 제어를 추가하는 것이다(원래 파라미터가 잠겨 있으므로). 잃는 것은 조건마다 별도의 ControlNet을 학습해야 한다는 점과 추론 때 계산이 늘어난다는 점이다. 논문은 학습 중 텍스트 프롬프트의 50%를 빈 문자열로 바꾸어, 모델이 프롬프트 없이도 조건 이미지(엣지, 포즈, 깊이 등)의 의미를 직접 읽도록 한다고 쓴다(논문 3.3절). 이 점은 기초 5의 CFG에서 "조건을 가끔 비워 학습"한다는 발상과 닮았다. 조건은 엣지, 깊이, 분할, 사람 포즈 등이며 작은(5만 미만) 데이터에서도 큰(100만 초과) 데이터에서도 학습이 견고하다고 보고한다(논문 초록).

### 9.2 개인화 / 커스터마이징: DreamBooth, DCO, MuDI (p.47-49)

세 슬라이드의 제목은 모두 "Personalization / Customization"이다. **개인화(personalization)**는 "일반적인 강아지"가 아니라 "내 강아지"를 만드는 것이다. 모델은 세상의 모든 코기를 알지만 우리 집 코기의 얼굴 생김새는 모른다. 몇 장의 사진을 보여 주어 그 대상을 모델에 새로 가르치는 것이다.

![p47 Personalization / Customization: "우리집 강아지가 ..." 입력 코기 사진 4장과 새 장면에서 같은 코기](figures/01_p47.png)

슬라이드 왼쪽 "Input images"는 주황색 배경 앞에서 찍은 같은 코기 강아지 사진 4장이다. 오른쪽은 이 강아지가 "in the Acropolis"(아크로폴리스에서), "swimming"(수영하며), "sleeping"(자며), "in a doghouse"(개집 안에서), "in a bucket"(양동이 안에서), "getting a haircut"(이발을 받으며)인 장면의 이미지들이다. 윗줄에 "우리집 강아지가 ..."(우리 집 강아지가 ...)이라고 적혀 있고, 출처는 "Ruiz+, DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation"이다. 결과 이미지 속의 강아지는 모두 입력 사진과 같은 얼굴 무늬(흰 주둥이, 주황과 흰 털)를 가진 같은 강아지로 보이고, 장면(그리스 신전, 물속, 이발소)은 입력에 없던 새로운 것이다.

**DreamBooth의 방법**(논문 초록과 Fig. 3). 대상의 사진 3~5장(논문 Fig. 1 캡션: "typically 3-5 images")으로 사전학습된 텍스트-이미지 모델을 **미세 조정**하여, **고유한 식별자(unique identifier)를 그 대상에 연결(bind)**한다. 예를 들어 "A [V] dog"라는 문장에서 [V]가 식별자다. 미세 조정이 끝나면 "A [V] dog in the Acropolis"처럼 [V]를 프롬프트에 넣어 그 대상을 새 장면에 그릴 수 있다. 이 때문에 파라미터 안에 "이 대상"이 저장된다. 또 **class-specific prior preservation loss**(클래스 특정 사전 보존 손실)를 함께 쓴다. 모델이 이미 가진 "강아지 일반"에 대한 지식을 미세 조정 중에도 보존하여, 모델이 모든 강아지를 이 한 마리로만 그리는 문제를 막는다.

![DreamBooth 논문 Fig. 3: 입력 이미지 3~5장과 "A [V] dog"로 미세 조정(빨강 잠금: 원래 모델, 노랑: 미세 조정 중인 모델), 재구성 손실과 클래스 보존 손실](figures/01_paper_db_fig3.png)

**(논문 Ruiz 외, Fig. 3)** 왼쪽 위 사각형이 입력 사진 3장(털이 긴 초우초우 계열 개)이다. 오른쪽 위 노란 모래시계 모양이 미세 조정되는 "Text -> Image" 모델이고, 프롬프트는 "A [V] dog"다. 노이즈 이미지가 들어가 출력이 입력 사진과 비슷해지도록 **Reconstruction Loss**(위쪽 점선 화살표)를 준다. 아래의 노란 모델은 "Shared Weights"(가중치 공유)로 연결되어, 프롬프트 "A dog"(식별자 없이 클래스 이름만)로 만든 일반 강아지 이미지가 **원래 모델(빨간 잠금 모델)이 같은 프롬프트로 만든 이미지와 같게 유지**되도록 **Class-Specific Prior Preservation Loss**(아래 점선)를 준다. 읽을 점: 위쪽이 "이 대상을 외워라", 아래쪽이 "일반 개념은 잊지 마라"다. 두 손실의 균형이 DreamBooth의 설계다.

![p48 Personalization / Customization: 참조 고양이 한 장에서 여덟 가지 장면의 같은 고양이](figures/01_p48.png)

왼쪽 "Reference"는 회색 고양이 한 장이다. 오른쪽 8장은 같은 고양이로 보이는 회색 고양이가 장면마다 바뀐 것이다. 위 줄은 "A photo of cat as a medieval scribe, writing a manuscript in a candlelit room"(촛불 방의 중세 필경사), "A photo of cat dressed as a pirate, searching for treasure on a tropical island"(열대 섬의 해적), "A photo of cat in a bright circus costume, performing acrobatics under a big top"(서커스 의상), "A photo of cat in a racing suit, driving a Formula 1 car on a track"(F1 카 운전)이고, 아랫줄은 "A cat reading books in an educational institution logo style"(로고 스타일), "A cat in a dramatic action scene in retro comic book style"(복고 만화풍), "A cat on an epic quest in pixel art style"(픽셀 아트풍), "A cat fragmented into digital pixels in digital glitch art style"(글리치 아트풍)이다. 출처는 "Lee+, Direct Consistency Optimization for Compositional Text-to-Image Personalization"이다. 여기서 눈에 띄는 점은 **실사 장면뿐 아니라 화풍(로고, 만화, 픽셀 아트)까지** 한 장의 참조 고양이로 변주한다는 것이다.

이 논문(DCO)이 풀려는 문제는 논문 초록에 따르면 이렇다. 몇 장의 개인 사진으로 미세 조정된 텍스트-이미지 모델은 높은 일관성을 보이지만 **견고하지 않다.** 사전학습 모델의 다른 개념이나 다른 미세 조정 모델과 잘 조합되지 않는다. 그래서 **미세 조정된 모델이 사전학습 모델에서 벗어나는 정도를 제어하는** 새 손실(Direct Consistency Optimization)을 제안한다. 그러면 사전학습의 지식이 유지되어, 대상 일관성과 텍스트 정합 사이의 절충에서 더 좋은 지점에 놓인다. 또 따로 미세 조정한 "대상 모델"과 "스타일 모델"을 간섭 없이 **합칠** 수 있다(논문 초록). 위 슬라이드의 여덟 장면이 그 조합 능력의 시연으로 읽힌다(해석).

![p49 Personalization / Customization (Multi-subject): 두 참조 [V1], [V2]를 함께 넣은 네 장면](figures/01_p49.png)

부제는 "Multi-subject"(다중 대상)다. 왼쪽 "References"는 [V1](선글라스와 꽃무늬 셔츠를 입은 갈색 토끼 비슷한 캐릭터)과 [V2](푸른 털의 둥근 눈을 한 너구리/고슴도치 비슷한 캐릭터)다. 오른쪽 네 장은 두 캐릭터가 함께 나오는 장면이고 아래 프롬프트는 순서대로 "[V1] and, [V2] wearing sunglasses, lying on sunbed"(선글라스를 쓰고 일광욕 의자에 누워), "[V1] and [V2] as astronaut, floating on the moon"(우주인으로 달에서 떠다니며), "[V1] and, [V2] riding on sleigh, snowy mountain"(눈 덮인 산에서 썰매를 타며), "[V1] and [V2] taking a selfie in front of Gyeongbokgung"(경복궁 앞에서 셀카)이다. 출처는 "Jang+, MuDI: Identity Decoupling for Multi-Subject Personalization of Text-to-Image Models"다.

**왜 "다중 대상"이 따로 문제인가.** 대상이 하나일 때는 [V] 하나를 모델에 새기면 된다. 둘 이상이면 두 대상의 특징이 **섞인다**(identity mixing). 예를 들어 토끼의 귀가 너구리에게 붙거나 두 캐릭터가 하나의 혼합체가 된다. 논문 초록에 따르면 MuDI는 **Segment Anything**이라는 분할 기반 모델로 대상을 오려낸 이미지를 학습의 데이터 증강과 생성 시작점의 초기화에 활용하여 정체성을 분리(decouple)한다. 또 새 평가 지표를 도입하고, 사람의 평가에서 정체성이 섞이지 않고 여러 대상을 개인화하는 성공률이 기존 방법의 두 배이며 가장 강한 기준 방법 대비 70% 넘게 선호되었다고 보고한다(논문 초록). 슬라이드 속 두 캐릭터가 모든 장면에서 구분되는 것은 이 목적과 일치한다.

> 🎓 강의 메모: 교수는 이 쪽들을 "말로 조정하기 어려운 경우(포즈)"와 "아무 이미지가 아니라 내 얼굴, 우리 강아지를 넣어 만들고 싶은 경우"로 나누어 간단히 소개했다. 각 논문의 세부 기법은 전사에서 확인되지 않는다. 위의 DreamBooth, DCO, MuDI 설명은 모두 논문 초록과 그림 캡션에서 가져온 것이다.

### 9.3 네 가지 조종 방법의 비교

| 방법 | 풀려는 문제 | 조건의 형태 | 모델을 학습하나 | 슬라이드 |
|---|---|---|---|---|
| Prompt-to-Prompt | 한 단어만 바꾸고 구조는 유지 | 편집된 프롬프트 + 원래 어텐션 지도 | 아니오(생성 중 어텐션 조작) | p.35 |
| Visual Style Prompting | 같은 스타일로 다른 대상 | 참조 이미지(스타일) | 아니오(후반 self-attention의 K, V 교체) | p.40-44 |
| ControlNet | 말로 못하는 구조/자세 | 엣지, 키포인트, 깊이 이미지 | 예(복사본 + zero convolution, 원래는 잠금) | p.46 |
| DreamBooth / DCO / MuDI | 특정 대상(내 강아지, 둘 이상) 유지 | 대상 사진 몇 장 + 식별자 | 예(미세 조정) | p.47-49 |

이 표를 읽는 법은 두 축이다. 첫째, **조건이 어디로 들어가는가.** 텍스트 쪽(P2P), 어텐션의 키/값(VSP), 별도 가지(ControlNet), 모델의 가중치(DreamBooth 계열)다. 둘째, **무엇을 얻고 잃는가.** 학습이 없는 방법(P2P, VSP)은 즉시 쓸 수 있고 가볍지만 제어할 수 있는 요소가 제한되며, 학습이 필요한 방법(ControlNet, DreamBooth)은 더 강력하고 정확하지만 조건/대상마다 별도의 학습 비용이 든다. 위 "무엇이 학습되는가" 열의 정리는 슬라이드가 말한 것이 아니라 각 논문의 요약에서 필자가 정리한 것이다.

> **핵심 정리 (9절)**: ControlNet은 원래 모델을 잠그고 학습 가능한 복사본에 구조 이미지(엣지, 키포인트, 깊이)를 넣어 zero convolution으로 0에서부터 서서히 합친다. 개인화(DreamBooth 계열)는 몇 장의 사진으로 모델을 미세 조정해 식별자에 대상을 새기고, 다중 대상(MuDI)은 정체성이 섞이는 문제를 푼다.

> **자주 헷갈리는 점 (9절)**
> - ControlNet은 Stable Diffusion을 "다시 학습"하는 것이 아니다. 원래 파라미터는 잠겨 있고 복사본과 zero convolution만 학습한다.
> - zero convolution은 "항상 0을 내는 층"이 아니다. 0으로 시작해 학습하면서 커진다.
> - 개인화는 단순히 "사진을 입력으로 넣는 것"이 아니다. DreamBooth는 그 사진으로 모델의 가중치를 고친다(그래서 대상 하나마다 미세 조정이 필요하다).
> - 사람이 "내 얼굴"을 넣을 수 있다는 것은 편리함과 위험(허락 없는 얼굴 생성)을 동시에 뜻한다. 이 강의는 이 위험을 다루지 않았다(범위 밖).

**스스로 점검 (9절)**

1. ControlNet이 텍스트만 쓰는 경우와 다른 점은? 답: 자세 같은 구조를 키포인트나 깊이 같은 이미지로 직접 준다.
2. zero convolution을 쓰는 이유는? 답: 학습 시작 때 출력이 0이어서 원래 모델과 똑같이 시작하고, 해로운 잡음이 영향을 주지 않으며 점차 조건의 영향이 자라게 한다(논문).
3. 위 토이에서 가중치가 0.2, 0.1일 때 y_c는? 답: 2.22.
4. DreamBooth의 "A [V] dog"에서 [V]는? 답: 대상에 연결한 고유한 식별자다. 사전 보존 손실은 "A dog"로 만든 일반 강아지 이미지가 원래 모델의 것과 같게 유지되도록 한다.
5. MuDI가 DreamBooth와 구분되는 점은? 답: 여러 대상의 정체성이 섞이지 않게(decoupling) 개인화하는 것(분할된 대상을 학습/초기화에 활용, 논문).
