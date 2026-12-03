# 1_deep_learning_overview_1_ai_system_opt_2026_1 (38쪽) 슬라이드별 정리

## 설명한 녹취 목록
- 2주차(2026-09-07) 3교시 00:01-31:52 (DL 활용, 논문 폭증, GPU 수급, AMX, TPU/NPU, AI 파도, AI+System, 학습 vs 추론, 읽기자료)
- 3주차(2026-09-14) 1교시 00:23-40:25 (일반화, 학습 분류, 모델 구조, bias/variance, 데이터셋, AI 칩, V100/DGX/NVLink)
- 3주차 2교시 00:00-21:09 (데이터 타입, TMA, 새 HW 명령어 지연, TPU/Ironwood, AMX)
- 주의: 녹취는 자동전사라 오인식 다수, 문맥으로 교정. 슬라이드 다수가 그림 중심이라 텍스트로 추출되는 내용은 제목뿐인 쪽이 있음(해당 쪽에 표기).
- 강의 순서가 슬라이드 순서와 다름(2주차에 p.3-13, 23-26, 14-15 위주로, 3주차에 p.13, 16-22, 28-34, 36 위주로 설명).

---

## p.1 표지 / p.2 섹션 표지(Deep Learning System Platform)
- 슬라이드: 제목(Deep Learning Overview (1)), 섹션 제목.
- 강의 미다룸.

## p.3 Deep Learning Era! - 더 많은 응용, 더 많은 일자리
- 슬라이드: 응용 분야: Cloud(이미지 분류, 음성 인식, 번역, 추천), Biology(암 검출, DNA 분석), Security(얼굴 검출, 영상 감시), Autonomous driving(교통표지/차선 인식). "More jobs (might be outdated)": 모두가 AI 전문가를 원했음, 변하고 있음.
- 교수님 설명(2주차 3교시 00:55-02:45):
  - 딥러닝은 비전 쪽에서 먼저 성공했고, 언어 모델은 안 된다고 했는데 어느 순간 잘 되기 시작함.
  - 2018년 자료에서는 초록(구인 공고)이 노랑(구직자)보다 훨씬 많아 AI 인력이 부족했지만 지금은 반대. AI 하는 사람이 너무 많아 회사가 채용을 줄임. 2018-2019년엔 논문 주제에 AI를 붙이려는 학생이 많았고 요즘은 "무엇을 붙여야 취업이 되나"로 바뀜.
  - 학과 인기도 변동: 한동안 AI로 CS 인기가 치솟았고 전자과 학생도 SW로 올라오려 했는데, 작년부터는 반도체/칩을 만들고 싶다는 쪽으로 이동. "아주 빨리 변한다."

## p.4 More papers
- 슬라이드: 제목만(그래프 그림. 텍스트 없음).
- 교수님 설명(2주차 3교시 02:45-04:42): AI 논문이 매일 엄청나게 나옴. 시스템/컴파일러/컴퓨터 구조 분야는 학회 논문이 연 50편 정도라 적음(하는 사람도 적음). 반면 비전 쪽 학회(CVPR 등)는 체육관을 빌릴 만큼 규모가 크고 등록도 광클릭 경쟁. 논문이 폭증해 리뷰어 구하기가 어려워 논문 제출자가 리뷰를 의무화하는 제도가 생김. "내 논문은 바다의 모래 하나, 누가 찾아 읽어주면 좋겠다는 느낌."

## p.5 More DL models
- 슬라이드: 제목만(모델 그림).
- 교수님 설명(2주차 3교시 04:42-05:38): 슬라이드의 모델은 "엄청 옛날 것"이고 LLM 모델은 매일 새로 나와 어제와 오늘이 다르다(Gemini, GPT 등이 번갈아 좋아짐).

## p.6 More HWs to support DL
- 슬라이드: 제목만(HW 그림).
- 교수님 설명(2주차 3교시 05:38-09:30):
  - 딥러닝의 진짜 문제는 서버/반도체 수급. 모두 NVIDIA GPU를 쓰고 싶어하지만 B200 같은 것은 돈이 있어도 바로 못 사고 리드 타임이 1년 반 정도. 네이버 쪽 이야기로는 이미 가진 GPU를 최대한 활용하는 연구를 하는데 새 GPU 구매가 어렵기 때문.
  - GPU 사용 기간: 기존에 3년 정도로 보던 것이 GPU 성능 향상이 극적이지 않아 7년 정도는 쓸 수 있다는 기사가 많음. 오래된 GPU는 가벼운 모델 서비스, 최신 GPU는 최신 무거운 모델에 쓰는 식. 가격도 계속 오름(연구실 구매가 취소된 일화, 메모리 가격이 작년 대비 10배 가까이 상승했다는 일화).
  - Microsoft는 하드웨어 명가이며 과거 FPGA를 AI에 많이 써 본 적이 있음(전사 불명확). Intel은 몰락 중이라는 언급.
- 근거: p.28-29와 내용 연관(추정).

## p.7 AI Waves (연표 개요)
- 슬라이드: 1950-1974 AI birth / 1974-1980 1st AI Winter / 1980-1987 2nd Wave / 1987-1993 2nd AI Winter / 1993-2011 Something goes on... / 2011~ Third Wave.
- 교수님 설명(2주차 3교시 14:39-15:43): AI 파도 자체는 "그렇게 중요하지 않다". 잘될 것 같다가 안 되고, 사람이 없어지면 다시 잘되는 식으로 반복. 2011년부터 크게 잘됐고 그 뒤로 "AI는 끝났다"는 말이 15년째 나오지만 끝나지 않고 있음. 5년 전 "AI는 안 한다"던 교수들도 지금은 다 하고 있다.

## p.8-p.11 AI Waves (상세: 탄생, 겨울, 2차 파도, 3차 파도)
- 슬라이드:
  - p.8: 1950 Turing의 Imitation Game, 1951 최초 신경망 기계 SNARC(Minsky), DARPA의 AI 연구 투자, 낙관적.
  - p.9: 1974-80 1차 AI 겨울(기대에 못 미침: 연산력과 지식(데이터) 부족, 정부 지원 중단). 1980-87 2차 파도(전문가 시스템이 실제 문제 해결: CMU가 DEC용으로 만든 XCON, 연 $40M 절감, 전문가 규칙과 논리 결합, AI HW/SW 산업 등장).
  - p.10: 1987-93 2차 겨울(전용 AI 하드웨어 시장 붕괴, 범용 HW가 빠르게 향상, 300개 넘는 AI 회사 소멸, 정부 지원 다시 중단). 1993~: HW가 충분히 빨라져 AI 기법이 작동하기 시작(1997 Deep Blue가 Kasparov를 이김, 음성 인식, Google 검색), 최적화/통계/확률/정보이론의 방대한 기법.
  - p.11: 2011~현재 3차 파도: 대규모 데이터와 HW/SW 발전으로 복잡한 모델 설계/학습 가능, 자율주행/추천 등 신규 응용, 2022년 AI 시스템 시장 $77.6B 전망.
- 교수님 설명: 위 p.7 설명처럼 AI 파도는 개략적으로만 언급(2주차 3교시 14:39-15:43). 연도별 세부(XCON, Deep Blue, 시장 전망 수치 등)를 직접 설명한 녹취는 확인되지 않음 -> 강의에서 개별 내용 미다룸.
- 단서: 시험 출제 여부 불명. 핵심 흐름(기대 -> 겨울 -> 재부흥, 이유는 연산력/데이터 부족과 HW 발전)만 기억하면 충분.

## p.12 The Main Sources for AI Revolution
- 슬라이드: Data, Computation power, Abstractions, Advance in algorithms, Advance in models.
- 교수님 설명(2주차 3교시 15:43-20:42):
  - AI가 갑자기 잘된 이유는 크게 두 가지: (1) 잘 정돈된(정제된) 대규모 학습 데이터(이미지 데이터셋, 국가 데이터 구축 사업, 의료 진단 라벨 데이터 등). (2) 엄청난 연산량을 도와준 GPU. GPU는 원래 그래픽스용이었다가 HPC/날씨 예측 등에 쓰이면서 행렬 연산에 강하다는 점이 발견되었고, 딥러닝 처리는 대부분 행렬 연산이라 매핑이 잘 됨.
  - 추상화(툴): 딥러닝 3대 연구자(Hinton, Bengio, LeCun 중 Bengio 연구실을 언급, 전사 불명확)가 초기 프레임워크 Theano를 만들어 데이터 준비 + GPU 매핑을 가능하게 함. 이것이 TensorFlow 등의 선구. NumPy 등 수학 라이브러리와 텐서 데이터 저장을 종합한 형태.
  - 알고리즘/모델: Adam optimizer 등. 옛날엔 논문 모델을 재현(학습)하는 것 자체가 박사과정 학생의 기술이었으나 요즘은 그렇지 않음.
- 강조: "두 가지가 가장 중요하다(데이터, 연산 능력)." 이어 툴(프레임워크)이 따라와야 함.

## p.13 AI + System Synergy
- 슬라이드: AI의 발전이 시스템 문제 해결에 쓰임(Reinforcement Learning, RNN, Attention, BERT). 시스템의 발전이 AI 진전을 가능하게 함(Dynamic Neural Nets, Distributed Training, Distributed Auto-ML).
- 교수님 설명:
  - 2주차 3교시 20:42-24:17: AI와 시스템의 선순환. 연산 능력이 좋아지면 더 복잡한 모델을 돌리고, 데이터/연산이 너무 많아지면 행렬을 sparse로 줄이고, 그러면 sparse 최적화 SW나 sparse 전용 HW가 나오고, 다시 새 모델이 나오는 식. NVIDIA 연례 발표를 보면 새 하드웨어에서 무엇이 바뀌었는지(=지난해 모델에서 어디가 병목이었는지) 알 수 있다. 예: 한동안 Tensor Core 발전이 중점이었으나 LLM 시대에는 HBM으로부터 GPU로 데이터를 얼마나 빨리 보내느냐가 더 중요해짐. 같은 크기에 큰 모델을 넣기 위해 작은 데이터 타입(FP4 등)을 네이티브 지원(NVFP4를 GPT-OSS의 FFN 층에 사용해 큰 모델을 GPU 1개에 넣은 사례).
  - 2주차 3교시 24:17-26:56: RL, attention 등 시스템 문제 적용은 한동안 많았으나 요즘은 덜함. AutoML = 하드웨어를 바꿀 수 없으니 모델을 변형(약 10개 변형 -> 여러 서버에서 학습 -> 성능 좋은 것 선택 -> 반복)하는 방식이었는데 요즘은 모든 모델이 pre-trained라 많이 안 함.
  - 3주차 1교시 06:31-09:20: "GPT의 PT = Pre-trained". 세상 데이터를 다 학습해 놨으니, 학습은 모델 이후 생긴 지식이나 사용자 특화 데이터에 대해서만 필요. 그래서 test-time training(추론하면서 계속 업데이트)이 요즘 이슈. 큰 모델에서 distillation으로 작은 모델을 얻는 이야기, 중국 모델 distillation 논란 뉴스도 언급(상세는 전사 불명확).
- 강조: 하드웨어와 소프트웨어는 시간차가 있다(하드웨어가 먼저 나오고 SW 지원이 늦음). 이 시차 때문에 직접 커널 코드를 짜는 연구가 필요(3주차 2교시 참고, 아래 p.30).

## p.14 Reading: A Few Useful Things to Know About Machine Learning (CACM'12)
- 슬라이드: Pedro Domingos, CACM'12. ML의 큰 아이디어 개관, 필수 요소와 trade-off 소개. 오래됐지만 핵심 아이디어는 여전히 유효.
- 교수님 설명(2주차 3교시 29:00-31:52): 이 논문을 e-class에 올렸다. 꽤 오래됐고 "ML이 무엇이고 좋은 모델과 데이터란 무엇인지"를 생각하게 해 줌. 현업에 직접 도움 안 될 수도 있지만 한번 읽어보길 권함. 내용 대부분은 이미 아는 것(오버피팅 하지 말 것, 데이터만 있으면 안 되고 잘 정리되어야 함, normalize, feature engineering은 딥러닝에서는 자동이지만 무엇이 중요한지 알아야 함). 데이터가 많은 것 vs 똑똑한 알고리즘 중 데이터가 더 중요하다는 논지. 요즘 AI 회사들이 신약 개발 등 직접 수익 사업으로 가고 있다는 곁가지 이야기와 연결.
- 강조: 읽기자료(과제성) 권장. 시험 직접 언급은 없음.

## p.15 Reading: 12가지 교훈 목록
- 슬라이드: Learning = Representation + Evaluation + Optimization / It's Generalization That Counts / Data Alone Is Not Enough / Overfitting Has Many Faces / Intuition Fails In High Dimensions / Theoretical Guarantees Are Not What They Seem / Feature Engineering Is The Key / More Data Beats A Clever Algorithm / Learn Many Models, Not Just One / Simplicity Does Not Imply Accuracy / Representation Does Not Imply Learnable / Correlation Does Not Imply Causation.
- 교수님 설명:
  - 2주차 3교시 29:00-31:52: 위 p.14와 같은 구간에서 일부(오버피팅, 데이터 > 알고리즘, 피처 엔지니어링)만 언급. 12개 전체를 하나씩 설명하지는 않음.
  - 3주차 1교시 16:16-19:06: bias/variance와 overfitting은 p.20-21 참조.

## p.16 Machine Learning ≈ Generalization
- 슬라이드: Object Recognition, Speech Recognition, Language Translation (예시 그림).
- 교수님 설명(3주차 1교시 00:23-06:31):
  - 머신러닝이 하는 일 = 일반화. 일반화를 위해 가장 중요한 것은 잘 정리된 데이터.
  - 예전에는 객체 인식, 음성 인식, 기계 번역이 "안 된다"고 했는데 지금은 휴대폰에서 거의 완벽하게 됨. 여행 중 번역을 100% 믿고 쓸 수 있다는 것이 사람들의 인식을 바꾼 큰 변화(정확도 1% 상승이 아니라 신뢰의 문제). 지금은 대형 언어 모델이 이를 해결하며, attention을 몰라도 되던 시대에서 학생들도 attention을 다 아는 시대로 바뀜.

## p.17 Machine Learning Taxonomy
- 슬라이드: Supervised(라벨 데이터: Regression(양적 응답), Classification(범주 응답)), Unsupervised(라벨 없음: Clustering, Dimensionality reduction), Reinforcement(보상 사용).
- 교수님 설명(3주차 1교시 09:20-11:18): 7년 전쯤엔 supervised learning을 잘 만들면 되었음(정답이 정형화돼 있을 때). 정답이 없으면 unsupervised로 카테고리를 만들어 "이것과 이것은 다르다" 정도는 구분. 데이터가 정말 없고 빨리 학습해야 하면 reinforcement learning(해 보고 보상받고 반복, 로봇에서 많이 사용).

## p.18 Supervised Machine Learning
- 슬라이드: 데이터는 입력과 라벨(정답). Model: 함수를 얼마나 표현력 있게 만들 것인가. Goal: 학습된 모델로 새 데이터의 정답 찾기. Training: 모델의 최적 파라미터 찾기.
- 교수님 설명(3주차 1교시 09:20-13:09): 모델이라는 껍데기를 만들고, 실제 데이터와 정답으로 학습해 새 데이터에 대해 정답을 잘 내게 하는 것. 학습 = 모델 파라미터를 업데이트(정답과의 차이를 보고 튜닝). 이 수업에서는 이 부분을 깊게 다루지 않고 다른 과목에서 배우라고 함.
- 강조: 이 수업은 일반 AI 과목과 달리 GPU에서 쓰는 quantization, 어떤 데이터 타입을 왜 쓰는지 등을 다룰 것이라고 차별점 강조(11:18-13:09).

## p.19 Different Inputs, Different Architectures
- 슬라이드: Convolutional Networks(공간 추론), Recurrent Networks(순차 추론), Graph Networks(그래프 데이터).
- 교수님 설명(3주차 1교시 13:09-16:16): CNN, RNN, GNN이 요즘은 모두 Transformer로 통합되어 가는 흐름. 그러나 Transformer가 항상 정답은 아님. 무겁고 비용이 크기 때문에 가볍고 비슷한 성능을 내는 모델을 연구 중이며(CNN/RNN으로 돌아갈 수도, 아닐 수도), 절대 점수(score)를 이기지 못해 뉴스에 안 나올 뿐 세상이 바뀔 수 있음. context length 한계를 보완하는 모델들과 혼합하는 연구도 있음.

## p.20 Bias and Variance
- 슬라이드: 고전적 핵심 trade-off. Low bias 학습은 보통 variance가 높음. Variance가 높으면 -> 데이터 지원(support)을 늘림. DNN은 모델이 아니라 학습 기법(초기화, SGD, Dropout, learning rate 등)에 집중.
- 교수님 설명(3주차 1교시 16:16-17:08): 모델을 잘 학습시키려면 bias도 낮고 variance도 적당해야 하며, 데이터가 다양하게 퍼져 있어야 이상한 경우도 커버. 한쪽으로 너무 쏠리면 안 됨. 이 부분은 논문(Domingos)에 잘 정리되어 있으니 읽어보라고 함.

## p.21 Overfitting and Underfitting
- 슬라이드: 그래프. "이것이 우리가 최소화하려는 것(test/generalization error)", "이것은 학습 알고리즘이 최소화하려는 것(training error)".
- 교수님 설명(3주차 1교시 17:08-19:06): 가진 데이터에만 너무 맞추면(training error는 줄어듦) 조금 다른 입력이 오면 못 맞춘다. 해결: 중간에 멈추기(early stopping), pruning이나 dropout으로 모델을 흔들기, 노이즈를 일부러 주기 등. 데이터를 8:2(70/20)로 나눠도 데이터 성격이 비슷하면 사실상 overfitting과 같아 주의(검증 데이터의 독립성). 논문 낼 때는 좋았다가 나중에 일반화 문제가 지적될 수 있어 일반화 일관성을 고민해야 함.
- 강조: 통상적으로 우리가 줄이려는 것은 일반화(test) 오차이고, 알고리즘이 줄이는 것은 학습 오차(그림 문구).

## p.22 Dataset Size
- 슬라이드: 데이터는 ML의 주요 자원. 더 많은 데이터가 모델/알고리즘을 압도하는 경우가 많음(rule of thumb: 많은 데이터를 가진 단순한 알고리즘이 적은 데이터의 똑똑한 알고리즘을 이김). 단, 때로는 더 많은 데이터가 더 정교함을 요구.
- 교수님 설명(3주차 1교시 19:06-21:19): 데이터가 많은 것이 모델 크기보다 중요해 보인다는 논문의 주장. 요즘은 데이터도 많고 경쟁이 다르지만 고정 예산이라면 데이터를 잘 모으는 것이 이득. 학습된 모델이 라이브 데이터로 들어오면 계속 추론하며 업데이트하는 것을 산업계가 하고 있음.

## p.23-p.25 Machine Learning Lifecycle / Model Development / Training
- 슬라이드:
  - p.23: Model Development(Offline training data -> Data collection & cleaning -> Feature engineering & model design -> Training & validation) -> Training(Training pipeline, Live data, Trained model, Validation) -> Inference(User application, Query, Prediction).
  - p.24: Model Development 상세: 데이터 수집/정제(출처 식별, 병합, 결측/이상치, 추세 플롯), 피처 엔지니어링/모델 설계(피처=입력 속성), 학습/검증(하이퍼파라미터 튜닝: 학습으로 직접 결정되지 않는 설정, 손으로 정하거나 cross validation으로 튜닝).
  - p.25: Training: live data로 대규모 학습, 새 데이터로 재학습, 자동 검증, 모델 버전 관리, 최소한의 ML 전문성.
- 교수님 설명(2주차 3교시 26:56-29:00, 3주차 1교시 19:06-21:19):
  - 전체 라이프사이클을 슬라이드 순서대로 하나하나 설명하지는 않고 "학습 vs 추론" 관점에서 요약: 요즘은 모든 모델이 pre-trained 되어 학습 쪽은 줄고 결국 추론(inference)만 하게 됨.
  - 연구 과제 일화: 몇 년 전까지는 NPU가 기본적으로 학습을 못 했고 추론만 했기에 "학습 가능한 NPU를 만들자"는 국가 과제가 많았다. 학습은 정확도가 중요해 부동소수점 연산이 필요하고, forward 뒤 backward 연산도 지원해야 해서 인프라가 필요. 이제는 그런 과제가 사라지고 추론을 얼마나 빨리 하느냐(LLM, RAG)가 중심. RAG는 벡터 DB에서 context를 빨리 뽑아 pre-trained 모델과 합쳐 생성하는 방식.
  - (추론은 정수 연산 위주로도 가능하나 학습은 float 필요 = 학습/추론 연산 특성 차이)
- 강조: 학습은 부동소수점+backward 필요, 추론은 (정수도 가능) 연산 빠르게. 시스템 연구의 초점이 학습에서 추론으로 이동.

## p.26 Inference
- 슬라이드: 목표 = 대규모 부하에서 빠른 예측. 과제: DNN으로 복잡해짐. Feedback: 모델 업데이트(주기적 batch 재학습 / 연속적 online learning), feature 업데이트(예: 사용자 클릭 이력 갱신 -> 새 예측, online learning보다 robust할 수 있음).
- 교수님 설명: 2주차 3교시 26:56-29:00에서 추론 중요성으로 개괄. 모델 업데이트/피처 업데이트 세부를 직접 설명한 구간은 확인되지 않음(3주차 1교시 19:06-21:19에서 "라이브 데이터로 계속 추론하며 업데이트" 정도).

## p.27 Tools & Libraries for Machine Learning
- 슬라이드: 로고 그림만(텍스트 없음).
- 교수님 설명: 2주차 3교시 19:03-20:10에서 Theano를 언급하며 NumPy/SciPy 등 라이브러리가 프레임워크의 토대가 됐다는 정도. 슬라이드를 직접 짚어 설명한 것은 확인되지 않음(추정).

## p.28 Hardware for Machine Learning
- 슬라이드: 연산 수요 증가가 새 HW 솔루션을 낳음. Domain-specific Accelerators. 그림: iPhone XS Max, 2018.
- 교수님 설명(3주차 1교시 21:19-25:50):
  - 반도체는 "정직하다": 칩 사진(die shot)만 봐도 무엇에 면적을 썼는지 알 수 있고, 성능은 트랜지스터 수와 동작 주파수로 결정. 면적이 넓다 = 중요하다는 뜻.
  - 아이폰 AP(2018)에는 CPU(큰 코어/작은 코어 2종: 무거운 일은 big, 백그라운드는 small로 에너지 효율), GPU, NPU가 있고 GPU가 크다(화면 그래픽이 중요). 당시 NPU는 작았고 이후 AI 계산이 중요해지며 NPU 비중이 커짐.
- 강조: 칩 면적 배분 = 그 회사의 우선순위.

## p.29 NVIDIA Solutions
- 슬라이드: Volta V100(트랜지스터 210억, FP32 15.7 TFLOPs, 혼합정밀 행렬곱누산 125 Tensor TFLOPs, TDP 300W). DGX-2: Tesla V100 16개, 30TB NVMe SSD, NVSwitch 12개.
- 교수님 설명(3주차 1교시 30:32-40:25):
  - GPU는 원래 그래픽스용이었다가 딥러닝을 위해 Tensor Core(텐서 형태 데이터의 행렬곱을 빠르게)라는 특수 연산기를 추가. 이를 묶어 DGX 서버로 판매.
  - 일반 서버에 GPU를 PCIe 슬롯에 꽂는 방식과 DGX의 차이: GPU 간 고속 인터커넥트. GPU 하나에 모델이 안 들어가 여러 GPU를 엮어야 하므로 링크 속도가 핵심. NVIDIA는 NVLink(PCIe보다 대략 몇 배 빠름, 비공개/자사 전용)와 NVSwitch를 제공. GPU 자체 성능만큼 interconnect가 경쟁력이라는 설명. 고속 인터페이스 분야 관련 회사로 Broadcom을 언급(아날로그 회로 역량).
  - 가격 예시: GPU 4개 구매는 약 1억, DGX류는 훨씬 비쌈. 그럼에도 인터커넥트 때문에 가치 있음.
- 강조: "GPU가 빠른 것도 중요하지만 요즘은 GPU 여러 개를 빠른 링크로 엮는 것이 중요."

## p.30 NVIDIA GPU Evolution (Ongoing)
- 슬라이드: 더 많은 CUDA core, 더 큰 메모리, 새 아키텍처 기능(important!): 다양한 정밀도 지원(FP64, FP32, FP/BF16, FP8, MX formats), TMA(Tensor Memory Accelerator). 그림: A100, H100, B200.
- 교수님 설명:
  - 2주차 3교시 20:42-24:17: NVIDIA 연례 발표에서 새 HW 변화를 보라(위 p.13).
  - 3주차 2교시 00:00-07:54 (데이터 타입, TMA):
    - FP32 대비 BF16: 같은 개수의 숫자를 저장하면 FP32가 메모리를 2배 더 쓴다. BF16(brain float 16)은 FP32와 비슷한 표현 범위/정확도 성격을 유지하며 16비트만 사용하도록 바꾼 것(ML에서 중요한 부분을 키우고 덜 중요한 부분을 줄인 trade-off, 일반 연산에는 꼭 좋지 않음). Microsoft가 제안했고 지금은 CPU/GPU 모두 지원.
    - FP8은 8비트 부동소수점(정확도는 떨어지지만 더 많은 숫자를 담을 수 있음). MX(microscaling) 포맷은 더 줄여 4비트 등으로 표현하며 공개 오픈 포맷. NVIDIA는 자사 전용 NVFP4를 만들어 CUDA 라이브러리로 지원. NVFP4를 쓰면 원래 GPU 2개가 필요한 큰 모델을 1개에 넣을 수 있고(GPT-OSS가 FFN을 FP4로 써 1 GPU에서 성공적으로 돌림) 이를 계기로 크게 부각.
    - 새 데이터 타입 지원은 "있어 보이진 않지만" 큰 모델을 압축하기 위해 정말 중요.
    - 시스템 병목 비유: PC가 느려지면 가장 느린 것부터 업그레이드(HDD -> DRAM -> CPU 순). GPU도 연산기는 이제 너무 빠르고 메모리(HBM)에서 데이터 가져오는 것이 병목이라 HBM 달린 GPU를 사야 하고, 그것도 느려 TMA(HBM에서 데이터를 빠르게 꺼내오는 전용 HW)를 추가. B200이 인기인 이유. CNN은 연산이 지배적이라 효과가 덜하지만 LLM은 weight가 커서 메모리 이동이 병목이라 TMA 효과가 큼.
  - 3주차 2교시 07:54-13:36 (새 HW 명령어 지연):
    - 새 HW가 나와도 이를 쓰는 CUDA 라이브러리/컴파일러 최적화가 나오기까지 시간이 걸림(새 HW는 새 명령어(instruction)가 추가되는 것이므로 컴파일러/라이브러리가 그 명령어를 이용해야 함). 기다리거나 직접 어셈블리/저수준 커널 코드를 짜야 함. 사례: 중국 모델(DeepSeek로 추정, 전사 불명확)이 제재로 좋은 GPU를 못 쓰자 CUDA 바이너리 수준에서 어셈블리를 바꿔 메모리를 더 잘 가져오게 최적화해 충격을 줌. 당시에는 전문가가 수작업했고 요즘은 에이전트가 도와 쉬워짐.
- 강조(시험 단서성): 정밀도 포맷(FP32/BF16/FP8/MX/FP4)과 TMA, "새 HW 기능을 SW가 따라오기까지 시차"가 반복 강조됨.

## p.31 Tesla?? (Full-Self-Driving Computer)
- 슬라이드: 칩 2개, 각 칩에 CPU/GPU/NPU.
- 교수님 설명(3주차 1교시 25:50-30:32): Tesla의 FSD(Full Self-Driving) 칩. 자율주행의 핵심은 장애물 등 비전 애플리케이션이라 NPU가 매우 큼(그래픽은 크게 중요하지 않음). 아이폰 칩보다 면적이 훨씬 큼. Tesla는 고가 라이다 대신 카메라만 사용해 단가를 낮추므로 비전 애플리케이션(CNN 등)을 매우 빠르게 돌려야 함. 칩 구조를 보면 회사가 무엇에 집중하는지 알 수 있음. FSD 컴퓨터에 칩이 2개 들어감(언급).

## p.32 Google TPU
- 슬라이드: TPU = TensorFlow 전용 ASIC, 고정 기능, 정수 연산, 전력 효율 약 2.3 TOPS/W, 클라우드에서 사용. Edge TPU: Coral Dev Board, 4 TOPS, 2 TOPS/W, TensorFlow Lite 지원.
- 교수님 설명:
  - 2주차 3교시 11:27-14:39: TPU는 정수 연산기를 엄청 많이 만든 단순한 하드웨어라 GPU보다 전력이 적고 빠를 수 있으나 프로그래밍이 매우 어렵다(특수 구조에 행렬 곱을 잘 매핑해야 함). NPU는 대체로 GPU보다 빠르지 않고 속도는 조금 느린 대신 전력 소비가 적어 에너지 효율이 좋은 정도. NPU에 대한 환상은 금물. 다른 NPU: 아마존 Inferentia, Meta는 NPU 회사 인수를 검토한다는 뉴스, OpenAI도 NPU 개발 언급, Cambricon(중국, Huawei Kirin 칩 NPU에 들어감), 모바일 쪽 Qualcomm Hexagon(DSP를 묶어 만든 NPU).
  - 3주차 2교시 13:36-21:09: TPU는 정수 연산기만 많아 GPU보다 효율은 좋지만 불친절. GPU는 코드를 마음대로 짜도(최대 속도의 1/10000이어도) 돌지만 NPU는 대부분 잘못 짜면 아예 안 돌아감. 클라우드에서 NPU 서버는 돌릴 수 있는 모델이 정해져 있어 바꾸기 어려움. Google은 하드웨어는 완벽하지 않지만 소프트웨어 엔지니어링으로 극복(Pixel 카메라 예). Meta가 일부 서비스에 TPU를 쓰려 한다는 이야기.

## p.33-34 Google TPU Evolution (Ongoing)
- 슬라이드: Ironwood TPU(Google 블로그 링크, 그림). 텍스트는 URL뿐.
- 교수님 설명(3주차 2교시 18:09-21:09): Google TPU는 2022-23년경 모두 GPU를 쓰고 싶어해 애물단지 같았으나 2025년 Ironwood가 나오면서(Meta가 쓰고 싶어할 만큼) SW 스택/스펙이 좋아짐. 세부 스펙은 언급되지 않음.

## p.35-37 How about matrix multiplication? (Intel AMX)
- 슬라이드: 제목과 Lenovo 문서 링크(Intel Advanced Matrix Extensions) 그림.
- 교수님 설명:
  - 2주차 3교시 09:30-11:27: GPU를 쓰는 이유는 결국 행렬곱. CPU도 작은 행렬곱 유닛을 넣은 것이 Intel AMX(Advanced Matrix Extensions). CPU의 행렬곱은 GPU보다 훨씬 느리지만, GPU를 쓰려면 CPU 쪽 메모리에서 GPU의 DRAM/HBM으로 weight를 옮겨야 하고 LLM은 weight가 커서 이 전송이 수 초 걸림. CPU에서 하면 이 전송이 필요 없어 느려도 저렴하게 돌릴 수 있다는 판단으로 Intel이 판매. 하지만 아직 초기 버전이라 스펙만큼 성능이 안 나옴.
  - 3주차 2교시 20:18-21:09: Intel이 CPU 안에 작은 행렬 연산기를 넣어 ML도 돌릴 수 있게 함. 데이터를 GPU로 옮기지 않아도 되는 이점. 그리 잘 되진 않지만 Intel/AMD CPU 주가가 오르는 이유는 에이전트 AI가 CPU 백엔드 작업을 많이 요구하기 때문이라는 설명.

## p.38 Questions?
- 강의 미다룸(질문 안내, 교수님 이메일).

---

## 핵심 개념 (이 PDF)
1. AI 부흥의 두 축: 잘 정돈된 대규모 데이터와 GPU 연산 능력(+프레임워크 같은 추상화).
2. 머신러닝 ≈ 일반화. 지도/비지도/강화 학습 분류.
3. Bias-variance trade-off, overfitting(학습 오차는 줄지만 일반화 안 됨) 해결: early stopping, dropout/pruning, 노이즈, 독립적 검증 데이터.
4. 데이터 많음 > 똑똑한 알고리즘(Domingos). Pre-trained 모델 시대에는 test-time training이 이슈.
5. 요즘 중심은 학습이 아니라 추론(inference). 학습은 float+backward 필요, 추론은 빠른 forward/정수 연산 중심.
6. NPU/TPU: 정수 연산기 다수, 전력 효율 좋으나 프로그래밍 어렵고 GPU보다 빠르지 않은 경우가 많음. GPU는 마음대로 짜도 돌아감.
7. GPU 발전의 핵심: Tensor Core, 낮은 정밀도 포맷(FP16/BF16/FP8/MX/NVFP4), HBM 병목 완화용 TMA, NVLink/NVSwitch 인터커넥트.
8. BF16 = FP32와 비슷한 범위로 16비트 사용. 작은 데이터 타입은 큰 모델을 적은 GPU에 압축해 넣게 함.
9. 새 HW 기능(명령어)이 나와도 컴파일러/라이브러리 지원이 늦어 시차 발생 -> 저수준 커널 최적화 연구의 동기.
10. 반도체는 칩 면적/트랜지스터 수로 우선순위가 드러남(아이폰 AP vs Tesla FSD: GPU 비중 vs NPU 비중).

## 예상 문제 (정답 포함)
1. Q: AI가 2011년 이후 부흥한 두 가지 핵심 요인은? A: (1) 잘 정돈된 대규모 학습 데이터, (2) 행렬 연산에 강한 GPU 등 연산 능력. (추가로 Theano 같은 프레임워크 추상화)
2. Q: BF16이 FP32 대비 갖는 이점과 그 trade-off는? A: 16비트만 써서 메모리를 절반으로 줄이면서 FP32와 비슷한 수 범위를 유지. 대신 ML에서 중요한 부분(범위)을 키우고 덜 중요한 부분(정밀도)을 줄인 것이라 일반 연산에는 항상 좋지 않다.
3. Q: GPU에 TMA가 추가된 이유는? A: 연산기는 이미 매우 빨라져 HBM에서 GPU로 데이터를 가져오는 것이 병목(특히 weight가 큰 LLM)이라, HBM 데이터 이동을 빠르게 하는 전용 하드웨어를 추가.
4. Q: NPU(TPU)가 GPU보다 프로그래밍하기 어려운 이유와 장단점은? A: 정수 연산기를 대량 배치한 특수 구조라 행렬곱을 잘 매핑해야 하고 잘못 짜면 돌지 않는다. 전력 효율은 좋으나 GPU보다 빠른 경우는 많지 않다.
5. Q: 새 GPU 하드웨어 기능이 나왔을 때 바로 쓰기 어려운 이유와 해결 방법은? A: 새 명령어를 이용하도록 CUDA 라이브러리/컴파일러가 업데이트되는 데 시간이 걸리기 때문. 업데이트를 기다리거나 직접 저수준(어셈블리/커널) 코드를 작성(DeepSeek 사례처럼)해 활용.
