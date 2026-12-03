## 1. 오늘의 질문: 강의 위치, 개요, 두 논문 (슬라이드 p2-p4)

![p2 강의계획. 지나간 주제에는 취소선이 그어져 있고 이번 주는 "Physics, 퀴즈 2"](figures/08_p02.png)

이 슬라이드는 학기 전체의 지도다. 왼쪽 열에는 "Course Introduction & 생성모델 기초 리뷰, Flow Matching, Video Models, Video Models are General-Purpose Vision Learners, Diffusion Forcing, World Models"가 **취소선**으로 지워져 있다. 이미 끝낸 주제라는 뜻이다. 이 책의 1장부터 7장이 정확히 이 줄들에 해당한다(1장 intro, 2장 flow matching, 3장 video models, 4장 GenCeption, 5-6장 world models, 7장 forcing). 지워지지 않은 첫 줄 "Physics, 퀴즈 2"가 이번 주의 내용이며 이 8장이다. 오른쪽 열에는 앞으로 올 Vision-Language Models(10장), Vision-Language-Action Models(11장), "VLA, 퀴즈 3", Recent papers 세 번, 기말고사가 차례로 적혀 있다. (슬라이드)

여기서 "Physics"라는 제목은 물리 법칙 자체를 가르치겠다는 뜻이 아니라 **물리 세계에서 행동하는 AI**(physical AI)로 넘어간다는 뜻으로 읽는 것이 자연스럽다. 앞의 일곱 주가 "영상을 만드는 모델"이었다면 이번 주부터는 "그 영상으로 몸이 있는 에이전트를 움직이는 방법"이다. (추정)

강의 서두에서 교수는 운영 사항을 몇 가지 전했다. 중간고사는 설문 결과를 반영해 따로 치르지 않고 이날도 수업을 한다고 했고, 원래 이날 볼 계획이던 퀴즈는 결석자가 많아 다음 주로 미뤘다고 했다. 7주차 읽기 자료는 "이론상 중요한 건 아니고 분산 방법 같은 내용"이라고 가볍게 넘겼다. (강의) 녹취는 자동 전사라 오인식이 많으므로 이 설명은 취지만 믿어야 한다. **퀴즈나 기말고사의 출제 범위는 녹취에서 확인되지 않는다.** 흐름 소개 문장(전사 L25-26)이 크게 훼손되어 있어, "앞선 퀴즈는 flow matching과 video model 범위였을 가능성, 퀴즈 2는 그 이후 구간(world model, forcing, physical AI)을 포함할 개연성"이라는 해석(추정)만 가능하다. 근거와 한계는 부록에 적었다.

> 🎓 강의 메모: 교수는 지금까지의 흐름을 "flow matching 계열 -> 비디오 모델 -> (비디오 모델이 여러 용도로 쓰인다는 점) -> world model과 forcing으로 인터랙티브하게 영상을 생성 -> 그 막바지로 physical AI"라고 되짚었다.

![p3 Overview. 왼쪽 "So far"는 Rectified flow, Video model, general purpose, World models, forcing. 오른쪽 "Today"는 General-purpose Agent: sequential decision making problem, 그리고 Video model == policy?](figures/08_p03.png)

p3은 지난 일곱 주를 다섯 단어로 요약하고 오늘의 주제를 소개한다. 왼쪽 "So far"의 다섯 줄은 순서대로 **Rectified flow**(2장: 잡음을 데이터로 옮기는 흐름을 직선에 가깝게 만드는 방법), **Video model**(3장: 그 생성 기법을 영상으로 확장), **general purpose**(4장: 비디오 모델 하나가 분할, 깊이 추정, 미로 풀이 같은 여러 과제를 영상 생성으로 푸는 "범용 비전 학습기"), **World models**(5-6장: 세상이 어떻게 움직이는지 아는 모델), **forcing**(7장: 한 프레임씩 이어 가며 인터랙티브하게 영상을 만드는 학습법)이다. 이 흐름의 요점은 영상 생성 모델이 단순히 "예쁜 영상 제조기"가 아니라 세상의 움직임을 배운 모델로 점점 읽히게 되었다는 것이다.

오른쪽 "Today"의 첫 줄 "General-purpose Agent: sequential decision making problem"은 기초 1에서 정의한 대로 읽는다. 에이전트는 행동을 하나씩 차례로 내는 의사결정자이고, 여기서는 로봇 팔이나 자동차처럼 물리 세계에서 움직이는 에이전트를 말한다. 두 번째 줄 "Video model == policy?"가 이 장의 질문이다. "==" 기호는 "같은가?"를 묻는다. **세상의 미래를 그리는 모델(비디오 모델)이 곧 "무엇을 할지 정하는 함수(정책)"일 수 있는가?** 두 개념은 원래 다르다. 비디오 모델의 출력은 영상이고 정책의 출력은 행동이다. 이 둘을 잇는 다리를 놓는 것이 8장 전체다.

교수는 월드 모델을 하는 사람들의 동기를 이렇게 풀었다. 월드 모델이 세상이 어떻게 움직이는지 안다면, 자율주행처럼 사고 데이터를 모으기 어려운 문제를 그 월드 모델 안에서 연습시켜 풀 수 있다는 주장이다. (강의; 녹취 오인식이 심해 방향성만 신뢰) 사고를 내지 않고 가상 세계에서 위험 상황을 연습한다는 발상이고, 오늘의 두 논문은 "가상 세계(생성된 영상, 재구성한 시뮬레이터)에서 로봇이 배운다"는 방향의 구체적 사례다. (일: 필자의 풀이)

![p4 Contents. UniPi: Learning Universal Policies via Text-Guided Video Generation / PhysWorld: Robot Learning from a Physical World Model](figures/08_p04.png)

p4는 오늘 다룰 두 논문의 제목만 적은 차례다. 첫째 **UniPi**는 *Learning Universal Policies via Text-Guided Video Generation*(Du 등, MIT, Google DeepMind, UC Berkeley, Georgia Tech, Univ. of Alberta, NeurIPS 2023, arXiv 2302.00111)이다. 제목의 "Universal Policy"는 환경과 로봇이 달라도 쓸 수 있는 하나의 정책을, "Text-Guided Video Generation"은 그 정책을 텍스트로 안내되는 영상 생성으로 만든다는 뜻이다. 둘째 **PhysWorld**는 *Robot Learning from a Physical World Model*(Mao 등, Google DeepMind, USC, Stanford, Toyota Research Institute, arXiv 2511.07416, 2025)이다. "Physical World Model"은 생성된 영상으로부터 **물리적으로 상호작용 가능한 3D 장면**을 재구성한 것을 가리킨다. (논문)

교수는 하루에 수만 편씩 쏟아지는 논문 가운데 무엇을 읽을지 고르는 요령으로 "좋은 저자와 좋은 연구실(Google DeepMind, Berkeley 등)의 논문부터 읽으라"고 말했다. (강의; 오인식으로 세부는 불확실) 실제로 두 논문 모두 DeepMind 소속 저자가 있다. 두 논문의 핵심 차이를 미리 한 줄로 적어 두면, UniPi는 **영상에서 행동을 직접 회귀**하고(역동역학), PhysWorld는 **영상을 물리 시뮬레이터로 재구성한 뒤 그 안에서 RL로 행동을 찾는다.** 이 대비가 8장의 뼈대이며, 두 논문의 순서가 슬라이드 순서(p5-p19 UniPi, p20-p35 PhysWorld, p36 요약)와 같다. (슬라이드, 일)

**자주 헷갈리는 점**

| 혼동 | 정리 |
|---|---|
| "Physics" 주차 = 물리 이론 수업? | 물리 세계에서 행동하는 AI(physical AI)로 넘어가는 주다(추정). 수식이 나오는 곳은 reward와 기하 몇 가지뿐이다. |
| 이 장은 퀴즈 범위가 확정되어 있나? | 아니다. 녹취에 범위 발언이 없다. 부록의 추정만 있다. |
| 두 논문은 같은 방법인가? | 아니다. 같은 질문에 대한 서로 다른 두 답이다. |

**스스로 점검**

1. **Q.** p3의 "So far" 다섯 항목은 무엇이고 오늘의 질문은? **A.** Rectified flow, Video model, general purpose, World models, forcing. 오늘의 질문은 "Video model == policy?"이다.
2. **Q.** 두 논문의 제목과 핵심 차이를 한 줄로. **A.** UniPi: 텍스트로 안내되는 영상 생성 + 역동역학(행동 회귀). PhysWorld: 생성 영상 -> 물리 세계 재구성 -> 시뮬레이터 안의 RL.

## 2. UniPi 소개와 핵심 질문 (슬라이드 p5-p6)

![p5 UniPi 논문 첫 페이지. 제목 "Learning Universal Policies via Text-Guided Video Generation", 저자 Yilun Du, Mengjiao Yang, Bo Dai, Hanjun Dai, Ofir Nachum, Joshua B. Tenenbaum, Dale Schuurmans, Pieter Abbeel. 출처 Google Research 블로그](figures/08_p05.png)

p5는 UniPi 논문의 첫 페이지를 그대로 옮긴 표지 슬라이드다. 저자 명단을 읽어 두면 이 논문이 어떤 계보에 있는지 짐작된다. 공동 제1저자 Yilun Du(MIT)와 Mengjiao Yang(UC Berkeley, Google DeepMind)은 영상 확산 모델과 의사결정(planning)을 결합하는 연구를 해 온 사람들이고, 마지막 저자 Pieter Abbeel(UC Berkeley)은 로봇 학습과 강화학습의 대표적 연구자다. 소속 다섯 곳(MIT, Google DeepMind, UC Berkeley, Georgia Tech, University of Alberta)이 적혀 있고, 아래의 프로젝트 주소 universal-policy.github.io에 영상 시연이 있다. 슬라이드 맨 아래 작은 글씨는 이 그림을 Google Research 블로그에서 가져왔다는 출처 표기다. (슬라이드, 논문)

논문의 초록(abstract)을 풀어 읽으면 이 논문의 주장 전체가 보인다. 첫 문장은 "인공지능의 목표는 다양한 과제를 푸는 에이전트를 만드는 것"이다. 이어서 텍스트로 안내되는 이미지 생성 모델이 **조합적 일반화**(combinatorial generalization, 학습에서 본 요소들의 새로운 조합을 만들어 내는 능력)를 보인 것에 영감을 얻어, 그 도구로 더 범용적인 에이전트를 만들 수 있는지 조사했다고 한다. 방법은 순차적 의사결정을 **텍스트 조건 비디오 생성 문제**로 바꾸는 것이다. 목표를 텍스트로 주면 플래너가 **앞으로의 프레임 열**(미래의 계획된 행동을 그린 영상)을 합성하고, 그 영상에서 제어 행동을 추출한다. 텍스트를 목표 명세로 쓰기 때문에 새로운 목표에도 조합적으로 일반화하고, "policy-as-video"(정책을 영상으로) 표현은 상태와 행동 공간이 다른 환경들을 **이미지라는 하나의 공간**에 통일할 수 있다고 한다. (논문)

핵심 용어 하나를 짚자. "policy-as-video"는 **정책의 출력을 행동이 아니라 영상으로 둔다**는 뜻이다. 일반 정책은 관측을 받아 곧바로 관절 명령을 내지만, UniPi의 "정책"은 먼저 "일이 되는 모습"을 영상으로 그리고(계획), 그 뒤에 영상을 행동으로 번역한다. 사람이 일을 하기 전에 머릿속으로 장면을 그려 보고 그대로 몸을 움직이는 것과 비슷하다. (일: 비유)

**조합적 일반화**를 처음 듣는 독자를 위해 작은 예를 든다. 학습 데이터에 "빨간 블록을 보라색 블록 위에"와 "주황 블록을 파란 블록 왼쪽에"는 있지만 "주황 블록을 빨간 블록 왼쪽에"는 없다고 하자. 세 요소(주황 블록, 빨간 블록, 왼쪽)는 모두 따로 본 적이 있다. 요소를 **다시 섞어** 처음 보는 문장을 수행하는 능력이 조합적 일반화이고, 언어는 구조상 요소를 섞기 쉬워서 텍스트를 목표 명세로 쓰면 이 능력을 빌릴 수 있다는 것이 논문의 논리다. (논문, 일)

![p6 "Video model == policy?" Yes, if we can: extract control actions from a generated video. 아래에 UniPi 전체 도식](figures/08_p06.png)

p6이 이 장의 **핵심 슬라이드**다. 위쪽 큰 글씨가 질문과 조건이다. "Video model == policy? **Yes, if we can: extract control actions from a generated video.**" 풀어 쓰면 "비디오 모델이 정책이 될 수 있는가? 그렇다. **생성된 비디오에서 제어 행동을 뽑아낼 수 있다면.**" 질문이 "영상에서 행동을 뽑을 수 있는가"라는 구체적인 공학 문제로 환원된다. 이것이 두 논문을 관통하는 질문이고, UniPi와 PhysWorld는 이 "뽑는 방법"이 다르다. 교수는 "비디오 모델은 로봇이 뭔지 모르지만, 학습 데이터(실촬영이나 시뮬레이션)에 로봇이 찍혀 있으면 로봇이 움직이는 영상을 만들 줄 알고, 그 영상을 따라 하는 행동을 만들면 정책 역할을 한다"고 설명했다. (강의)

그림의 구성부터 읽자. 슬라이드 아래쪽은 세 덩어리다. **왼쪽 파란 큰 상자 "Text-Conditioned Video Generation"** 에는 세 가지 입력-출력 예가 들어 있다. 첫째 줄은 텍스트 "Move A Red Block to A Brown Box"와 현재 장면 사진을 받아 로봇 팔이 빨간 블록을 집어 갈색 상자로 옮기는 네 컷을 낸다(시뮬레이션). 둘째 줄은 "Wipe Plate with Yellow Sponge"로 노란 스펀지가 접시를 닦는 실제 로봇 영상이다. 셋째 줄은 "Cut A Pineapple in A Few Steps"로, 유튜브에서 가져온 파인애플을 써는 **사람 손** 영상이다. 이 세 줄이 UniPi가 **데이터의 출처가 달라도 하나의 영상 생성 모델로 통일해 학습한다**는 점을 보여 준다. 시뮬레이션 로봇, 실제 로봇, 인터넷 영상이 모두 "텍스트 + 이미지 -> 영상"이라는 같은 형식이 된다. (슬라이드 이미지, 논문 Fig. 1)

**가운데 "Universal Policy (UniPi)" 상자**는 영상 생성 내부를 보여 준다. 위에서 아래로 읽는다. 좌상단 "Text"가 적힌 작은 사진이 **첫 프레임**(현재 관측)이다. 오른쪽 화살표 "Tiling"은 그 첫 프레임을 같은 그림 세 장으로 복제해 놓는다. 그 아래 회색 잡음 그림 세 칸은 영상 확산이 출발하는 **순수 잡음 프레임들**이다. 두 입력이 **Video Diffusion** 상자로 들어가고, 출력은 **듬성듬성한 프레임 열**(1번째, 3번째, 5번째 칸만 그림이 있고 2, 4번째는 비어 있음)이다. 다시 그 열과 잡음 다섯 칸이 **Temporal Super Resolution** 상자로 들어가 **빈칸이 채워진 촘촘한 프레임 열** 다섯 장이 나온다. 이 열이 아래 화살표를 따라 오른쪽으로 간다. **오른쪽 분홍 상자 "Inverse Dynamics"** 는 프레임 열을 받아 초록 상자 Inverse Dynamics(작은 모델)로 처리하고, "Robot Actions: Move Joint = [Δx, Δy], Rotate = Δw ..."라는 **관절 행동**을 내며, 맨 위 그림은 그 행동을 받는 로봇이 "Rotate"하는 모습이다. (슬라이드 이미지)

![p6 왼쪽 파란 상자 확대. 텍스트-조건 비디오 생성의 세 예: 시뮬레이션 블록 옮기기, 실제 로봇 접시 닦기, 유튜브 파인애플 썰기](figures/08_p06_crop_c.png)

위 확대 그림에서 왼쪽 세 개의 입력 상자("Move A Red Block to A Brown Box", "Wipe Plate with Yellow Sponge", "Cut A Pineapple in A Few Steps")를 보자. 각각 **텍스트 + 작은 현재 장면 사진**이 한 쌍이고, 오른쪽 가로 띠가 그 쌍에서 생성된 영상 컷들이다. 세 줄의 장면이 확연히 다르다는 점(검은 책상 위의 합성 로봇, 회색 접시와 스펀지, 사람의 손과 파인애플)을 눈여겨보자. UniPi의 주장은 이 세 가지를 **같은 모델이 같은 형식**으로 다룰 수 있다는 것이다. 다만 파인애플 줄은 로봇이 아니라 사람 손이므로, 이 영상으로부터 **로봇** 행동을 얻으려면 로봇별 역동역학이 필요하다(논문은 이 방향을 "인간과 로봇 사이의 지식 이전"이라 부른다). 텍스트가 "수행할 일의 이름표" 역할을 하고, 영상이 "그 일의 구체적 시각적 계획"을 담는다. (슬라이드 이미지, 논문)

![p6 가운데 UniPi 상자 확대. Tiling, Video Diffusion, 듬성듬성한 프레임 열, Temporal Super Resolution, 촘촘한 프레임 열](figures/08_p06_crop_a.png)

이 확대 그림이 UniPi의 **영상 생성 두 단계**를 담고 있다. 맨 위 줄에서 첫 프레임("Text" 상자)이 "Tiling" 화살표를 지나 세 장으로 복제되고, 그 아래 회색 잡음 세 칸과 함께 "Video Diffusion"에 들어간다(3칸은 그림을 단순화한 것이다). 그 출력이 두 번째 줄의 **다섯 칸 중 세 칸만 채워진 열**이다. 비어 있는 칸은 "아직 모르는 시점"이다. 세 번째 줄에서 이 열이 "Temporal Super Resolution"의 입력이 되고, 맨 아래 다섯 칸이 모두 채워진 열이 출력된다. 각 단계가 왜 필요한지는 p9, p10에서 자세히 보므로, 여기서는 "먼저 큰 구조를 성기게 그리고, 그다음 사이를 채운다"는 두 단계 구조만 기억하자. (슬라이드 이미지)

![p6 오른쪽 확대. Inverse Dynamics 상자: 프레임 열 -> Robot Actions (Move Joint = [Δx, Δy], Rotate = Δw ...) -> 로봇](figures/08_p06_crop_b.png)

확대된 오른쪽 부분은 영상을 **행동으로 번역**하는 마지막 단계다. 초록 상자 "Inverse Dynamics"가 프레임을 받고, 그 위의 분홍 상자 "Robot Actions"가 행동을 내놓는다. 행동의 예는 "Move Joint = [Δx, Δy]"(관절을 이만큼 움직여라)와 "Rotate = Δw"(손목을 이만큼 돌려라)이다. 맨 위는 그 행동으로 움직이는 로봇이다. 여기서 중요한 사실은 **상자 안 내용이 "작은 모델"** 이라는 점이다(p11의 노란 라벨). 거대한 영상 생성 모델이 계획을 맡고, 영상과 행동 사이의 번역은 로봇별로 따로 학습하는 작은 CNN이 맡는다. 이 역할 분담이 UniPi 설계의 핵심이며, 뒤에서 이 분담이 가져오는 장점(계획 모델 재사용)과 약점(행동 라벨 필요)을 모두 다룬다. (슬라이드 이미지, 논문)

![논문 Fig. 1. UniPi의 개념도: 텍스트 조건 비디오 생성이 범용 정책이 되어 조합적 언어, 장기 계획, 멀티태스크 일반화, 인터넷 규모 지식 이전을 가능하게 한다. 출처: Du 등, UniPi, Fig. 1](figures/08_paper_unipi_fig1.png)

논문의 Fig. 1은 UniPi가 약속하는 네 가지 능력을 한 장으로 보인다. 위쪽의 네 개 분홍/노랑/파랑 상자는 **Combinatorial Language**(조합적 언어: "Move A Red Block to A Brown Box" 같은 새 조합), **Long-Horizon Planning**(장기 계획: "Wipe A Brown Box Before Pick up A Red Block, Then Put Red Block on Brown Box"처럼 여러 단계를 이어 말한 지시), **Multi-Task Generalization**(여러 과제에 걸친 일반화), **Internet-Scale Knowledge Transfer**(인터넷 규모 지식 이전: "Wipe the Counter with Robot Arm and Red Cloth" 같은 문장에 대해 실제 로봇 영상 합성)이다. 가운데 열에서 왼쪽 세 개 텍스트가 영상으로 바뀌는 것은 p6의 파란 상자와 같다. 이 그림은 논문이 주장하는 장점을 모두 보여 주지만, **슬라이드가 실제로 다루는 것은 이 중 조합적 일반화(p14-p16)와 실세계 이전(p17-p18)** 이다. 장기 계획은 이 슬라이드 범위 밖이며, 논문에서도 실험의 비중이 크지 않다. (논문)

![논문 Fig. 2. UniPi 파이프라인: 첫 프레임 tiling -> Video Diffusion -> 듬성듬성한 계획 -> Temporal Super Resolution -> Inverse Dynamics -> Robot Actions. 출처: Du 등, Fig. 2](figures/08_paper_unipi_fig2.png)

슬라이드 p6의 가운데 도식은 논문의 Fig. 2를 가져온 것이다. 위 그림이 원본이다. 논문의 캡션은 "관측과 텍스트 지시가 주어지면 에이전트 행동을 나타내는 이미지 집합을 계획하고, 이미지를 역동역학 모델로 행동으로 바꾼다"이다. 상자를 하나씩 정리하면 다음과 같다(입출력 모양은 슬라이드에 없고 뒤의 p9-p12 절과 `텐서 흐름 그림`에서 논문 부록 값으로 채운다). **Tiling**: 첫 프레임을 시간 방향으로 복제한다. **Video Diffusion**: 복제된 조건과 잡음에서 듬성듬성한 키프레임을 만든다. **Temporal Super Resolution**: 키프레임 사이를 채운다. **Inverse Dynamics**: 프레임에서 행동을 회귀한다. 이 네 상자 중 앞 세 개는 **생성 모델(큰 모델, 환경과 로봇에 무관)**, 마지막은 **행동 어댑터(작은 모델, 로봇별)** 이다. 이 구분이 아래 설계 의미의 출발점이다. (논문)

### 이 슬라이드가 말하는 설계 선택의 의미

(필자 정리, 일) UniPi의 가장 큰 설계 선택은 **"계획(큰 영상 모델)"과 "행동 변환(작은 모델)"을 분리**한 것이다. 이 선택은 **무엇을 강조하고 무엇을 희생하는가**로 정리된다. 강조되는 것은 (1) 텍스트가 목표를 지정하므로 **언어가 정책에 미치는 영향이 가장 크다**(문장이 바뀌면 영상 계획이 바뀐다), (2) 영상 모델이 **인터넷 데이터의 시각적 지식**을 쓸 수 있다는 것, (3) 계획이 **사람이 눈으로 확인할 수 있는 영상**이라는 점(논문의 "interpretable"; 실패한 계획을 영상으로 진단한다)이다. 희생되는 것은 (1) 행동 정확도: 영상은 픽셀이므로 정확한 관절 값을 직접 담지 않고, 마지막 번역(역동역학)의 정확도에 의존한다. (2) 속도: 확산 샘플링이 느리다(논문 한계: 영상 하나에 약 1분). (3) 물리적 정합: 영상이 그럴듯해도 물리적으로 불가능한 움직임일 수 있고, 이를 막는 장치가 UniPi에는 없다(이 점이 PhysWorld의 출발점이다). (논문, 일)

**자주 헷갈리는 점**

| 혼동 | 정리 |
|---|---|
| UniPi는 영상 모델이 행동을 낸다? | 영상 모델은 **영상**만 낸다. 행동은 별도의 작은 역동역학 모델이 영상에서 뽑는다. |
| 세 줄 입력 예가 모두 로봇이다? | 아니다. 셋째 줄(파인애플)은 사람 손의 인터넷 영상이다. |
| Fig. 1의 장점 네 가지를 이 강의가 모두 다룬다? | 슬라이드는 조합 일반화와 실세계 이전 위주다. 장기 계획 등은 논문에만 있다. |

**스스로 점검**

1. **Q.** "Video model == policy?"에 슬라이드가 붙인 조건은? **A.** 생성된 비디오에서 제어 행동을 추출할 수 있다면 그렇다.
2. **Q.** UniPi에서 큰 모델과 작은 모델은 각각 무엇을 하는가? **A.** 큰 영상 확산 모델이 계획(영상)을 만들고, 작은 역동역학 모델이 영상 -> 행동 번역을 한다.
3. **Q.** 조합적 일반화의 뜻을 예로 설명하라. **A.** 본 요소(주황 블록, 빨간 블록, 왼쪽)를 새롭게 섞은 지시("주황 블록을 빨간 블록 왼쪽에")를 수행하는 능력.
4. **Q.** UniPi의 설계가 희생하는 것 두 가지? **A.** 행동의 정확성(역동역학에 의존), 속도(확산 샘플링이 느림), 물리적 정합성의 보장.
