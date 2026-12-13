### 6.5 p26-p28: 어디에 쓰나, 후훈련 세 갈래, 오픈소스

#### p26: Good for ... 합성 데이터와 과제별 특화

![p26 Good for ...: Synthesize training data for Physical agents (영상 두 장: 왼쪽 운전석과 카메라 장비 영상, 오른쪽 고속도로 주행 영상). Task-specific specialization (next page) 옆에 p27 그림의 축소판](figures/05_p26.png)

**두 영상이 말하는 것.** 왼쪽은 데이터를 '현실에서 모으는' 방법이고 오른쪽은 모델이 만든 것일 수도 있는 주행 영상이다. 문제집(현실 데이터)에 모의고사 문제(합성 데이터)를 더해 연습량을 늘리는 것과 같다. 슬라이드는 이 둘을 같은 줄에 놓아 '현실에서 얻은 데이터를 합성 데이터가 보완한다'는 인상을 준다. 오른쪽의 출처 표기는 없어 단정하지 않는다(확인 불가). 아래 절반의 작은 그림은 다음 쪽(p27)이다.

**슬라이드 읽기.** 제목은 "Good for ..."(쓸모가 있는 곳)이고 두 항목이 있다. 첫째 **Synthesize training data for Physical agents**(피지컬 에이전트용 학습 데이터를 합성한다)에는 영상 두 장이 붙어 있다. 왼쪽은 p24의 차량 영상이고, 오른쪽은 고속도로를 달리는 승용차 뒷모습이다. 오른쪽이 생성물인지 실제 촬영인지 슬라이드에 표기가 없다(확인 불가). 둘째 **Task-specific specialization (next page)** 옆에는 다음 쪽 그림의 축소판이 있다. 왼쪽 그림은 "현실에서 모으던 데이터"를, 오른쪽은 그것의 합성 대안을 보여 주는 대응으로 읽힌다(추정).

**교수의 설명 (강의 33:44-35:10).** "이렇게 해서 피지컬 에이전트를 학습하기 위한 트레이닝 데이터로 사용하기 좋은 모델이 하나 생겼다. 여기서 **액션을 입력으로 받으면 비디오를 출력한다. 그게 우리가 하고 싶었던 월드 모델의 태스크잖아요.** 그리고 동시에 비전 인코더가 시작하는 프레임을 줄 수도 있고 또는 기존까지의 프레임을 전부 다 입력해 줄 수도 있다. 그런 월드 모델이 있으면 그때의 비디오 출력을 가져다가 '이런 출력 상황에서는 이런 액션을 해야 된다' 같은 식으로 에이전트를 학습하는 데 사용할 수 있다." 즉 Cosmos 3는 이 덱에서 **월드 모델의 사례**로 소개된다. 이어서 "처음에 설명을 드렸던 태스크별로 파인튜닝을 해서 쓸 수 있다. 예를 들어 텍스트 이미지용, 이미지 투 비디오용, 폴리시용, 또는 이 월드 모델용으로 파인튜닝해서 좋은 모델로 쓸 수 있다"고 했다. 등장한 지 "벌써 4-5개월"이고 자율주행 응용 논문이 계속 나오고 있다고 덧붙였다.

**합성 데이터는 구체적으로 무엇인가 (논문).** Cosmos 3 논문은 모델과 함께 **합성 데이터셋**을 공개한다. SDG(Synthetic Data Generation, 합성 데이터 생성의 약자다. 논문 부록 C 첫 문장)로 시작하는 이름의 데이터셋이다. SDG-PhyxSim(물리 상호작용 장면), SDG-RobotSim(구현된 로봇 장면), SDG-DriveSim(자율주행 시나리오), SDG-SynHuman(디지털 휴먼 장면), SDG-Warehouse(창고 작업 장면)다(논문 서두의 공개 목록). 또 이 합성 데이터가 학습에 얼마나 도움이 되는지 보는 절(부록 C.7, "Impact of SDG Datasets")이 있다. 이 장에서는 그 수치를 인용하지 않는다(확인하지 않음).

**후훈련의 성과 요약 (논문 초록과 서론).** 후훈련은 이미 많이 배운 모델을 특정 용도에 맞춰 한 번 더 다듬는 단계다. 논문은 후훈련한 Cosmos 3 모델이 Artificial Analysis 평가에서 **최고의 오픈소스 text-to-image와 image-to-video**로 평가되었고, RoboArena에서 **최고의 policy 모델**이라고 쓴다(논문 초록, 작성 시점 기준). 구체적 숫자 몇 개를 보면 이렇다. 텍스트-이미지 후훈련 모델(Cosmos3-Super-Text2Image)은 UniGenBench 전체 점수 91.36으로 평가 모델 중 최고였다(논문 4.2.3절). Forward dynamics는 DROID 로봇 데이터에서 "초기 프레임과 크기 16의 액션 덩어리를 주면 이어지는 16프레임을 예측"하는 과제로 시험했고, 비교 기준인 Ctrl-World의 PSNR은 22.99 dB였다. 이에 비해 Cosmos3-Nano(중간 학습 체크포인트에서 후훈련)는 25.52 dB, Cosmos3-Super는 26.04 dB였다(논문 6.2.5절). PSNR은 클수록 원본에 가깝다는 뜻이다. 사전학습 체크포인트에서 바로 후훈련해도 23.24 dB로 기준을 넘었다(논문).

#### p27: 후훈련 세 갈래

![p27 Pre-Training + Mid-Training -> Cosmos 3 -> Post-Training: Text-to-Image와 Image-to-Video(Synthetic Data Generation, 주황 실선), Policy(Task-Specific Specialization, 초록 실선), Interactive Environment(Training Environment, 파란 점선)](figures/05_p27.png)

**p24의 세 문제와 대응시키면 (일: 필자 정리).** 합성 데이터 생성은 '비용과 느림'을 줄이고, 과제별 정책은 '특정 로봇과 과제'에 맞추며, 가상 학습 환경(점선)은 '위험'을 없애는 꿈의 단계다. 앞의 둘은 이미 구현되었고 마지막은 앞으로의 목표라는 구분이 선 모양에 그대로 표현된다.

**읽는 순서.** 이 그림은 왼쪽에서 오른쪽으로 읽는다. 왼쪽 상자에서 나오는 화살표 세 가지의 색(주황, 초록, 파랑)이 오른쪽 배경 상자의 색과 같다. 화살표가 닿는 상자(Text-to-Image, Image-to-Video, Policy, Interactive Environment)가 후훈련으로 얻는 '완성 모델'의 종류이고, 배경 상자의 글(Synthetic Data Generation, Task-Specific Specialization, Training Environment)이 그 모델들의 용도다. 즉 '무엇을 만드는가'(상자)와 '어디에 쓰는가'(배경)가 한 그림에 겹쳐 있다. 기초 체력을 키운 선수가 종목별 훈련만 더 받는 것처럼, 같은 사전학습 모델에서 목적에 따라 다른 후훈련을 하는 것이므로 가중치를 처음부터 다시 학습하는 것이 아니다. 예를 들어 논문은 텍스트-이미지 후훈련을 '넓은 특화 2만 스텝 + 고품질 정제 2천 스텝'의 두 단계 SFT로 했다고 적는다(논문 4.2.3절). 사전학습이 수십조 토큰 규모인 것과 비교하면 후훈련은 훨씬 짧다(일: 규모 비교).

**그림 읽기.** 이 슬라이드는 제목 글이 없고 그림 한 장이다(논문 그림 2). 왼쪽 상자 **Cosmos 3**는 "Pre-Training + Mid-Training"을 마친 모델이고, 거기서 오른쪽 "Post-Training"의 세 묶음으로 화살표가 나간다.

| 묶음 (배경색) | 산출물 | 선 모양 | 용도 |
|---|---|---|---|
| **Synthetic Data Generation** (주황) | Text-to-Image, Image-to-Video | 실선 | 에이전트 학습용 데이터를 **합성** |
| **Task-Specific Specialization** (초록) | Policy | 실선 | 특정 과제와 로봇을 위한 **정책** |
| **Training Environment** (파랑) | Interactive Environment | **점선** | 에이전트가 **그 안에서 학습**하는 가상 환경 |

**점선의 의미.** 슬라이드에는 설명이 없지만 논문이 답한다. 논문 그림 2 캡션: "이 논문에서는 더 나은 합성 데이터 생성(4.2.3, 4.2.4절)과 더 나은 로봇 정책(4.2.5절)을 위한 후훈련을 보였다. **미래에는** Cosmos 3가 Physical AI 에이전트를 학습시키기 위한 **고품질의 복잡한 환경을 생성하는 데 필수적인 역할**을 할 것으로 기대한다." 즉 실선 둘은 **이미 한 것**, 점선은 **앞으로의 목표**다. 이 점선이 p24에서 본 "월드 모델 안에서 에이전트를 학습시키자"는 꿈이고, 지금의 Cosmos 3가 그 꿈에 완전히 도달하지는 않았음을 같은 그림이 솔직하게 보여 준다. 앞 절(6.4.6)에서 말한 "청크 단위 forward dynamics이지 프레임 단위 실시간은 아님"과 일관된다.

**Policy 후훈련 (논문 4.2.5절).** 정책 모델은 지금 로봇이 보는 것과 자세를 받아 앞으로 관절을 어떻게 움직일지 내놓는다. 가장 구체적인 후훈련이므로 몇 가지 숫자를 소개한다. 로봇 플랫폼은 DROID(Franka Panda 7자유도 팔, 76,000 궤적, 350시간, 86개 과제, 564개 장면)다. 정책 입력은 **현재 로봇 상태(관절 값)와 세 시점의 영상**(손목 카메라와 외부 카메라 두 대를 한 장 540 x 640 캔버스로 합친 것)이고, 출력은 **미래 32개의 절대 관절 위치 액션**(15 Hz)과 보조로 RGB 영상이다. 새로 초기화한 action 인코더와 액션 디코딩 MLP를 쓰고 액션 관련 파라미터에는 5배 학습률을 준다. 추론은 확산 4스텝, 가이던스 3으로 한다. 결과적으로 RoboLab, RoboArena, MolmoSpaces에서 1위를 했다고 한다(논문). 이것이 p23의 "Policy / World-Action Model" 클래스의 실제 구현이다. 11장에서 다룰 VLA(Vision-Language-Action)와 닮은 모델이 월드 모델 계열에서 어떻게 나오는지 볼 수 있는 대목이다(일: 연결).

> 🎓 강의 메모: 교수는 이 후훈련 그림을 "텍스트-이미지용, 이미지-비디오용, 폴리시용, 또는 이 월드 모델용으로 파인튜닝해서 좋은 모델로 쓴다"는 식으로 짧게 말했다(강의 33:44-35:10). 점선(Interactive Environment)에 대한 별도 언급은 전사에 없다.

#### p28: 오픈소스

![p28 Open source: GitHub NVIDIA/cosmos 저장소 화면. 왼쪽 파일 트리(cookbooks/cosmos3의 generator, reasoner), 오른쪽 README Cosmos3 Reasoner Examples](figures/05_p28.png)

**먼저 화면 구성.** 왼쪽은 파일 탐색기(폴더 구조), 오른쪽 위는 현재 폴더의 파일 목록과 마지막 변경 기록, 오른쪽 아래는 그 폴더의 README다. 이 세 가지를 보면 '어떤 예제가 있는지', '최근에 무엇이 추가되었는지', '어떻게 실행하는지'를 알 수 있다. 아래 확대 그림은 왼쪽 파일 트리다.

![p28 확대: 왼쪽 파일 트리. generator/action(run_fd_with_*, run_id_with_*, run_policy_with_*), generator/audiovisual(run_with_diffusers.ipynb, run_with_vllm_omni.ipynb), reasoner(run_with_nim.ipynb, run_with_vllm.ipynb)](figures/05_p28_crop_a.png)

**화면 읽기.** 슬라이드는 NVIDIA의 `cosmos` GitHub 저장소 캡처다. GitHub는 개발자가 코드를 올려 공유하는 사이트다. 위쪽 경로가 "cosmos / cookbooks / cosmos3 / reasoner"이고 가운데 오른쪽 파일 목록에는 assets, README.md, run_with_cosmos_framework.ipynb, run_with_nim.ipynb, run_with_vllm.ipynb가 있다. 마지막 커밋 문구는 "Add NIM inference path for the Cosmos 3 Reasoner (#175)"다. 아래 README 제목은 "Cosmos3 Reasoner Examples"이고 "여러 추론 백엔드(모델을 실제로 돌리는 실행 환경)에서 Cosmos3 Reasoner(이미지와 비디오 위의 비전-언어 추론)를 실행한다"는 설명과 "Run with Cosmos Framework - Quickstart", 입력 파일 예시가 보인다. 예시 입력 JSON에는 `"model_mode": "reasoner"`, 프롬프트 "Describe what is happening in this image in one sentence."(이 이미지에서 일어나는 일을 한 문장으로 설명하라), `"enable_sound": false`가 있다(확대 전 화면의 코드 블록). 왼쪽 파일 트리(확대)를 보면 구조가 논문의 모드와 정확히 대응한다.

- `generator/action`: `run_fd_with_*`, `run_id_with_*`, `run_policy_with_*` 노트북. 이름으로 보아 **fd = forward dynamics, id = inverse dynamics, policy**의 세 모드 예제로 읽힌다(추정: 약어 설명은 화면에 없다). 6.2절의 표 마지막 세 줄이다.
- `generator/audiovisual`: `run_with_cosmos_framework`, `run_with_diffusers.ipynb`, `run_with_vllm_omni.ipynb`. 소리 있는 비디오 생성 예제다.
- `reasoner`: `run_with_nim`, `run_with_vllm`, `run_with_cosmos_framework`. VLM으로 쓰는 예제다.
- 최상위 파일에는 `cosmos3-model-architecture.png`, `inference_benchmarks.md`, `RELEASE.md`, `LICENSE` 등이 있다.

즉 저장소 구조는 "하나의 모델 = 여러 모드"라는 p23의 메시지가 **코드 폴더 구조**로 나타난 것이다. 논문에 따르면 코드, 체크포인트(Cosmos3-Super, Cosmos3-Nano, Cosmos3-Super-Text2Image, Cosmos3-Super-Image2Video, Cosmos3-Nano-Policy-DROID), 합성 데이터셋, 평가 벤치마크(Cosmos-HUE)가 **OpenMDW-1.1 라이선스**로 공개된다(논문 서두).

**교수의 말 (강의 35:10-36:08).** NVIDIA가 오픈소스로 공개해 "깃허브에 가시면 코드가 다 있다". 그러나 "코드가 있다고 바로 돌릴 수 있는 것은 아니고 **GPU도 필요**하다". 이것을 기반으로 파인튜닝해서 용도에 쓸 수도 있고, 교수 연구실에서도 이것을 가져다가 학습해 "어떤 품질이 좋아진다는 연구를 열심히 하고 있다". 이 발언이 어떤 연구를 가리키는지는 이 대목에서 확인되지 않지만, 곧 나오는 UniState가 같은 연구실의 작업이고(슬라이드 p33의 링크) Cosmos 3를 쓴다(추정). UniState 논문은 사전학습된 **Cosmos3-Nano I2V** 모델을 백본으로 쓴다고 밝히고, 비디오 백본, VAE, 텍스트 인코더는 얼린 채(얼린다는 것은 그 부분의 숫자를 학습 중 바꾸지 않는다는 뜻이다) 카메라 조건 모듈과 어댑터만 학습한다(UniState 논문 3.3절, 4.1절). 즉 "오픈소스 모델 위에 작은 모듈을 얹어 새 능력을 더하는" 전형적인 패턴이다(9절).

**설계 선택의 의미.** 오픈소스로 공개한다는 선택은 **연구 생태계가 이 모델 위에서 확장**하도록 하는 전략이다. 대가는 NVIDIA가 통제하지 못하는 변형이 늘어나는 것인데, 이는 회사의 의도와 맞는 듯하다(추정). 학생 입장에서는 "논문을 읽는 것에서 한 걸음 더 나아가 직접 돌려 볼 수 있는" 이점이 있다(단, GPU가 필요).

#### 6.6 한눈 비교와 스스로 점검

| 항목 | Cosmos 3 (이 절) | GameNGen (2.2절) | DIAMOND (2.2절) |
|---|---|---|---|
| 하는 일 | 다모달 이해와 생성을 한 모델에 (일반 목적) | DOOM 하나를 실시간으로 | 아타리/CS:GO 환경 모방, 그 안에서 RL |
| 액션 | 통일된 행동 벡터 토큰 (몸마다 투영) | 액션 임베딩이 text cross-attention을 대신 | residual 블록의 adaptive group norm |
| 기반 모델 | 사전학습 VLM 두 탑 + 비디오 VAE | Stable Diffusion v1.4 | 처음부터 학습한 U-Net 확산 |
| 시간 구조 | DM 양방향, 청크 단위 | 자기회귀, 최근 64프레임 | 자기회귀, 최근 L프레임 |
| 오차 누적 대책 | (논문의 자기회귀 대책은 이 절에서 다루지 않음) | 맥락 잡음 증강 | 설계 분석(논문) |
| 규모 | 16B, 64B | SD 1.4 급 | 소형 |

**스스로 점검 (6.5).**

1. Q. p27의 세 갈래와 선 모양의 의미는? A. 합성 데이터 생성(Text-to-Image, Image-to-Video)과 과제별 특화(Policy)는 실선(이미 한 것), 가상 학습 환경(Interactive Environment)은 점선(앞으로의 목표).
2. Q. 합성 데이터가 필요한 이유는? A. 현실 학습은 위험하고 비싸고 느리다(p24).
3. Q. Cosmos3-Nano-Policy-DROID의 입력과 출력은? A. 입력은 현재 로봇 상태와 세 시점의 영상, 출력은 미래 32개 관절 위치 액션(과 보조 영상).
4. Q. Forward dynamics에서 Cosmos3-Nano가 DROID PSNR 몇 dB를 냈나? A. 25.52 dB(기준 Ctrl-World 22.99 dB).
5. Q. 이 수업에서 교수 연구실이 오픈소스 Cosmos 3로 한 일은? A. 강의에서는 "품질이 좋아지는 연구"라고만 말했다. 이어지는 UniState가 Cosmos3-Nano I2V를 백본으로 쓴다.
