# AI System 2주차 정리 (강의일 2026-09-07)

자료: 슬라이드 `0_intro_ai_system_opt_2026_1.pdf`(13p), `1_deep_learning_overview_1_ai_system_opt_2026_1.pdf`(38p), 읽기자료 `cacm12.pdf`(Domingos, 녹취에서 언급). 녹취는 CLOVA 자동전사(오인식 다수)라 문맥으로 교정함. 녹취 시각은 `교시 MM:SS` (1교시 36분, 2교시 4분, 3교시 34분).
주의: 슬라이드 PDF는 그림 위주라 텍스트가 적음. 매칭은 본문 키워드 기준이며 불확실하면 '추정'.

## 1. 【최우선】 녹취 ↔ 슬라이드 매칭표

| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 1교시 00:01-01:20 | 교수 소개, 영문 이름(Park, Yongjun)으로 이메일 보내야 함, 1일 내 무응답이면 주소 재확인 | intro p.2 (About Me) |
| 1교시 01:20-07:17 | 연구분야: 시스템 SW(DL 컴파일러/프레임워크)+컴퓨터구조. 하드웨어를 알아야 최적화 가능, 손코딩/에이전트/컴파일러로 최적화. 중국 개발자의 어셈블리 수준 GPU 최적화 일화 | intro p.2 |
| 1교시 07:17-09:20 | 수강생 배경이 다양, 난이도 조절. 이 과목은 모델 자체가 아니라 "같은 모델을 더 빨리" 돌리는 HW+SW 플랫폼 최적화 | intro p.3-5 (Class Overview) |
| 1교시 09:20-15:31 | 프레임워크 질의응답: 현재 사실상 PyTorch로 통일(2.0+, 컴파일러 붙어 빨라짐). TensorFlow(Google) 대비 PyTorch(Meta)는 개발 쉬우나 느림. Python은 최적화하는 사람에겐 최악이나 편해서 씀. vLLM/SGLang이 PyTorch 연산자를 활용 | intro p.5, p.9 (추정) |
| 1교시 15:31-17:42 | 수업 구성: 다양한 디바이스(CPU/GPU/NPU)로 모델 추론 최적화, PyTorch 2.0, 연산자 퓨전, FlashAttention 등. 앞 5주 정도 강의 | intro p.4 (Syllabus), p.9 (Schedule) |
| 1교시 16:32-18:40 | 프로그래밍 HW 2개(간단한 컴파일러, 커널 코딩/CUDA류) 선택 사항, 성적 미반영 | intro p.11 |
| 1교시 17:42-19:50 | 논문 발표 1인 1편, 성적에 반영 | intro p.12, p.10 |
| 1교시 19:50-22:31 | 이메일/오피스(913호) 방문 전 메일 필수. 출석: 학교 규정 2/3 이상, 점수에는 영향 없음, 5회 이상 결석 예상 시 증빙 | intro p.10 (Grading), p.8 |
| 1교시 22:31-24:33 | 이 과목은 AI 일반과목과 달리 시스템 관점(GPU/NPU 구조, 연산자 퓨전, 양자화). 목표: 같은 모델을 얼마나 빠르고 작게(GPU 1개에 올리도록) 정확도 유지하며 돌릴지 | intro p.5 |
| 1교시 24:33-27:50 | 선수지식(프로그래밍 필수, ML/시스템 SW 도움), 교재 없음, TVM(딥러닝 컴파일러) 실습 이유 | intro p.6-7 |
| 1교시 27:50-30:57 | 출석은 앱 코드/명단, 휴식 규칙, 발표 시간 10분에서 7분으로 단축, 일정(앞 3주 개요, 키 오퍼레이션, 오토디프/양자화) | intro p.8-9, p.12 |
| 1교시 30:06-31:34 | 데이터 타입 변화(GPT-OSS 이후 microscaling, FP4 등 신형 GPU 전용 포맷), 양자화 | intro p.9 (3주차 자동미분과 양자화) |
| 1교시 31:34-35:29 | Triton 소개: 행렬곱/벡터 연산은 cuBLAS, CUTLASS, cuDNN 같은 벤더 라이브러리가 최고. 라이브러리가 지원 안 하는 새 연산자는 직접 커널을 짜야 하는데 CUDA는 어렵고 GPU가 바뀌면 재작성. 그래서 Python 기반 Triton | intro p.9 (일정의 Triton 항목, 추정). 내용상 `7_1_Triton Introduction` p.3-5, p.27-30과 연관되나 슬라이드는 안 보여줌 |
| 2교시 00:00-01:04 | Triton이 퓨전 커널을 자동 생성(예: matmul 뒤 활성함수), 인터페이스 이름 정도는 알아둘 것 | intro p.9 (추정) |
| 2교시 01:04-02:08 | 【시험 안내】 A4 한 장, 10문제 정도, 짧음. 뭐라도 반드시 써라 | intro p.10 (Midterm 50%) |
| 2교시 02:08-03:21 | 발표 7분 = 발표 5분 + Q&A 2분, 5분 엄수가 학점에 가장 중요 | intro p.12 |
| 3교시 00:55-05:38 | 딥러닝 활용 분야(비전→언어), 2018-19 AI 구인/구직 상황, 논문 폭증, 학회 규모 | DL1 p.3-5 (Era: apps, papers, models) |
| 3교시 05:38-09:30 | GPU 수급난(B200 리드타임 약 1.5년, 가격 상승, 메모리 가격), GPU 사용 기간이 3년에서 7년으로 늘어남, MS/인텔 | DL1 p.6, p.28-29 (추정) |
| 3교시 09:30-11:27 | Intel AMX: CPU 내 소형 행렬곱 유닛. GPU 대비 느리나 HBM/GPU로 가중치 전송 시간(약 3초)이 없음 | DL1 p.35-37 (행렬곱 슬라이드, Intel AMX 링크) |
| 3교시 11:27-14:39 | TPU: 정수 연산기 대량 배열, GPU보다 저전력이나 프로그래밍 어려움. NPU는 GPU보다 빠르기보다 에너지 효율. Cambricon, Qualcomm Hexagon(DSP 기반) | DL1 p.32-34 (Google TPU), p.31 (Tesla) |
| 3교시 14:39-17:51 | AI 파도(winter 반복)와 "왜 갑자기 잘 되나": 정돈된 대규모 데이터 + 연산력(GPU: 그래픽스용이었으나 행렬연산에 적합) | DL1 p.7-12 (AI Waves, Main Sources) |
| 3교시 17:51-20:42 | 3대 석학(Bengio 등), Theano로 프레임워크 초기 발전, 툴(프레임워크)이 세 번째 축 | DL1 p.12 |
| 3교시 20:42-24:17 | AI와 시스템의 상호 발전(연산력→복잡한 모델→스파스 행렬→전용 HW). NVIDIA 발표 읽는 법: 병목이 어디였는지(Tensor Core보다 HBM 대역폭), FP4(MXFP/NVFP) 네이티브 지원 | DL1 p.13 (AI+System Synergy), p.30 (GPU Evolution) |
| 3교시 24:17-26:56 | AutoML 사례(모델 변종 10개 학습 후 선택)는 요즘 안 함. 모델은 pre-trained, test-time training 중심으로 | DL1 p.13 (추정) |
| 3교시 26:56-29:00 | 학습 vs 추론: 학습은 부동소수점+backward 필요, 과거 국가과제는 학습용 NPU였으나 지금은 LLM 추론, RAG 등으로 이동 | DL1 p.23-26 (ML Lifecycle: Training/Inference) |
| 3교시 29:00-31:52 | 【읽기자료】 Domingos CACM'12 "A Few Useful Things to Know About ML": 과적합 금지, 데이터 vs 알고리즘(데이터가 중요), 피처 엔지니어링 | DL1 p.14-15, p.20-22, `cacm12`(읽기자료 안내만) |

## 2. 시험 단서
- 2교시 01:04-01:34: "시험은 진짜 짧다. A4 한 장에 10문제 정도. 세 장 정도 드릴 건데 뭐라도 쓰셔야 한다. 포기하지 말라."
- 2교시 00:00-01:04: 각 주차 내용 중 "제가 간단히 설명할 수 있는 것을 설명하라" 식으로 출제, Triton 인터페이스는 "이름이라도 알면 도움". (모호한 발언이라 추정)
- 1교시 17:42-19:50: 논문 발표 40%, 출석, 시험(중간 50%)으로 평가. 슬라이드 intro p.10: Midterm 50%, Presentation 40%, 참여 10% 구성으로 보임(원문 슬라이드 확인 필요).
- 3교시 29:00~: Domingos 논문은 읽어보라고 권장(시험 언급은 없음).
- "중요하다"로 강조한 것: 이메일(영문명) 확인(1교시 00:01), 발표 5분 엄수(2교시 02:08).

## 3. 핵심 개념·정의
- 과목 목표: 같은 모델을 더 빠르게/작게(메모리 최소), HW+SW 플랫폼 최적화. Deep learning 이론은 첫 3주 간단 복습.
- AI 파도: 1950-74 탄생(Turing Imitation Game, SNARC) / 1974-80 1차 겨울(연산력, 데이터 부족) / 1980-87 2차 파도 / 1987-93 2차 겨울(전용 HW 시장 붕괴, 범용 HW가 빨리 개선) / 2011~ 3차 파도(대규모 데이터와 HW/SW 발전).
- AI 혁명의 원천: Data, Computation power, Abstractions(툴), 알고리즘 발전, 모델 발전.
- Domingos: Learning = Representation + Evaluation + Optimization; Generalization이 핵심; Data alone is not enough; Overfitting has many faces.
- ML 분류: Supervised(regression/classification), Unsupervised(clustering/차원축소), Reinforcement. 입력별 구조: CNN(공간), RNN(순차), Graph network.
- Bias-variance trade-off, Overfitting/Underfitting. 데이터 많은 단순 알고리즘이 데이터 적은 정교한 알고리즘을 이기는 경향(rule of thumb).
- ML Lifecycle: Model development(수집/정제, feature eng) → Training → Inference(대량 부하에서 빠른 예측).
- 하드웨어: V100(15.7 TFLOPs FP32, 125 Tensor TFLOPs, TDP 300W), DGX-2(V100 16개), TPU(ASIC, 고정기능, 정수연산, ~2.3 TOPS/W), Edge TPU 4 TOPS, Tesla FSD(칩 2개). GPU 발전: 다양한 정밀도(FP64~FP8, MX), TMA.

## 4. 슬라이드에는 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
슬라이드만(부차): Syllabus 상세, 교재(Dive into Deep Learning, Andrew Ng, TVM), V100/DGX-2 수치, Google TPU 진화(Ironwood), Bias/Variance 슬라이드 세부, ML Taxonomy 세부, ML Lifecycle 세부(p.23-26), 도구/라이브러리(p.27).
녹취만: 교수 연구 배경, 중국 어셈블리 최적화 일화, PyTorch/TF/Python/Java 속도 농담, Triton 도입 배경(벤더 라이브러리 vs 새 연산자), GPU 수급과 가격 상승, Intel AMX의 전송 시간 이점, NPU 현황(Cambricon 등), AutoML 쇠퇴와 test-time training, 학습용 NPU 과제의 쇠퇴, 대학원 현황 잡담.

## 5. 예상 문제
1. (서술) 이 과목이 일반 AI 과목과 다른 점과 목표를 설명하라. 답: 모델 이론이 아니라 같은 모델을 HW/SW 플랫폼 관점에서 더 빠르게/작게(GPU 1개에 올리게) 실행하는 시스템 최적화.
2. AI 혁명을 일으킨 요인 세 가지 이상. 답: 대규모 정돈된 데이터, 연산력(GPU 행렬연산), 툴/프레임워크(Theano 등), 알고리즘/모델 발전.
3. 1차/2차 AI winter의 원인. 답: 1차는 연산력과 데이터 부족으로 기대 미충족과 펀딩 중단, 2차는 전용 HW 시장이 범용 HW의 빠른 발전 때문에 붕괴.
4. Triton이 필요한 이유. 답: 벤더 라이브러리(cuBLAS, CUTLASS 등)가 행렬곱 계열은 최적이나 새 연산자는 미지원이라 직접 커널이 필요한데 CUDA는 어렵고 GPU마다 재작성이 필요하여 Python 기반의 Triton으로 비교적 쉽게 작성.
5. NPU/TPU와 GPU를 비교하라. 답: NPU/TPU는 정수 연산 중심 ASIC으로 GPU보다 빠르다기보다 전력 효율이 좋고 프로그래밍이 어렵다. 학습에는 부동소수점과 backward 지원이 필요하다.
