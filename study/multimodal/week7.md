# Multimodal 7주차 정리 (World Models / World Models for RL)

- 근거: `Week7/week7_lecture_transcript.md` (69분 53초, CLOVA 자동전사, 오인식 교정해 해석) + `Week7/멀티모달및비디오 world models.pdf`(이하 **WM.pdf**, 34p) + `Week7/멀티모달및비디오 world models for RL.pdf`(이하 **RL.pdf**, 25p).
- 슬라이드 PDF는 텍스트가 적고 이미지 위주라 매칭은 쪽 제목/키워드 기반. 쪽 번호는 PDF 쪽수.
- 녹취 헤더에는 "슬라이드 미업로드"라 되어 있으나 폴더에 PDF 2개가 있어 매칭에 사용.
- **이 녹취가 실제로 다룬 PDF 목록** (Multimodal 전체 PDF를 내용으로 대조):
  1. `Week7/멀티모달및비디오 world models.pdf` -- 녹취 00:00-44:44 (복습 + 월드 모델 + 인터랙티비티 + Cosmos 3 + 물리 타당성) 주 자료
  2. `Week7/멀티모달및비디오 world models for RL.pdf` -- 녹취 44:44-끝 (V+M+C, dreaming) 주 자료
  3. `Week4/video models.pdf` -- 녹취 03:10-06:06 복습의 "무엇 x 언제" 표, 공 파이프 i2v 예시, 카메라 고양이, 뼈대 춤, action 예시와 동일 내용: p.25/47 (What x when), p.28-29 (i2v, ball/pipe), p.32 (structure), p.41 (viewpoint), p.43 (motion), p.45-46 (Action)
  4. `Week3/flowmatching.pdf` -- 녹취 00:53-02:16 flow matching 복습(source->target velocity, 선형 보간): p.6-15 (특히 p.15 `u(xt,t)=x1-x0`)
  - 무관 확인: `Week8/forcing.pdf`는 다음 주 내용이나 p.4-6은 본 녹취 18:29-25:14(AR image/video, train!=sampling)와 같은 슬라이드 내용이 중복됨. `Week9/physical ai.pdf`(UniPi/PhysWorld)는 본 녹취와 불일치(다음 번 예고 "physics 평가"는 어느 PDF에도 상세 없음; Week9 PDF는 UniPi/PhysWorld로 주제가 다름).
- 시간 표기: 1:00:09 = 1시간 0분 9초.

## 1. 【최우선】 녹취록 ↔ 슬라이드 매칭표

| 녹취 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:00-00:53 | 이번 주 흐름: 비디오 모델 -> 월드 모델 -> (다음 주) Diffusion Forcing/Self Forcing. 오디오-비디오 모델은 뒤로 미룸. 월드 모델까지가 "비전 중심 전반부" | WM.pdf p.2 (강의계획), p.18 (Roadmap) |
| 00:53-03:10 | 복습: Flow matching(쉬운 분포 -> 생성 대상으로 가는 velocity 학습, linear interpolation), 이미지 모델 -> 비디오 모델 확장(inflation) | WM.pdf p.3-4 (Flow matching, `u(xt,t)=x1-x0`), p.5-7 (Veo 3, inflation); 보강: Week3/flowmatching.pdf p.6-15; Week4/video models.pdf p.4-8 (inflation) |
| 03:10-06:06 | 복습표 "무엇을 x 언제 입력"(가로축 text/structure/camera/image/action, 세로축 한 번만 vs 프레임마다). 방향키 action 시퀀스를 통째로 넣으면 영상이 한 번에 생성(open-loop) | WM.pdf p.8, p.12 ("A big picture: What x when"); 동일 도식: Week4/video models.pdf p.25, p.47; 예시: video models.pdf p.28-29(i2v), p.32(structure), p.41(viewpoint), p.46(action) |
| 06:06-08:41 (길게) | 월드 모델 정의: 이미지 모델=월드의 한 순간 스냅샷, 비디오 모델=월드가 촬영된 것, 월드 모델=관측을 넘어 사용자의 액션/변화에 따라 월드가 어떻게 변하는지까지. "입력(액션)을 받으면 상응하는 비디오를 만드는 모델" | WM.pdf p.9 (World model, text prompt+action -> video, Genie 3), p.21 |
| 08:41-11:19 | 액션의 범위: 이동 화살표, 시점(viewpoint) 이동도 액션. 같은 machinery, 다른 interface | WM.pdf p.10-11 (Action: GameNGen, Genie 2, DIAMOND, Cosmos 3 -- action as a native modality) |
| 11:19-16:23 (길게, 14:07 "이게 되게 중요한 건데") | **open-loop vs closed-loop**. Open-loop: 텍스트/뼈대/카메라 등 조건을 넣고 전체 프레임을 한 번에 생성(되돌아오는 입력 없음). Closed-loop: 프레임 t 관측 -> 사용자 액션 -> 프레임 t+1 -> 다시 액션... 물병 넘어뜨리기 비유. 월드 모델 = closed-loop 상호작용 포함 | WM.pdf p.13 (Part 3: Interactivity), p.9-11 (추정, 도식은 이미지) |
| 16:45-18:29 (길게) | 인터랙티비티 3요건: **Causal**(프레임 t는 t+1을 볼 수 없음), **Real-time**(슬라이드는 약 16 fps, 녹취는 25 fps도 언급), **Unbounded length**(제한된 context 안에서 길이 무제한). Bidirectional(full) attention은 이 3개를 모두 위반 | WM.pdf p.13 (three requirements: Causal / Real-time / Unbounded length) |
| 18:29-21:57 (길게, 판서) | 5프레임 예시로 full self-attention vs causal mask. Autoregressive(AR) 이미지 생성(래스터 순서) -> AR 비디오 생성(프레임 순차). 언어모델의 causal attention처럼 마스크로 미래 토큰을 못 보게 함 | WM.pdf p.14 (AR image), p.15 (AR video), p.16 (Causal attention) |
| 21:57-25:14 (길게) | **train-test mismatch(exposure bias)**: 학습 시 condition은 데이터셋 영상에 노이즈를 섞은 것, 샘플링 시 condition은 모델이 생성한 프레임 -> 분포 차이로 영상이 망가짐. 이를 해결하는 기술이 "forcing"(teacher forcing, diffusion forcing, self forcing) | WM.pdf p.17 ("Forcing: Training condition != sampling condition") |
| 25:14-26:18 | forcing 상세는 다음 주로 이월. 오늘은 "causal architecture 도입"만 기억 | WM.pdf p.17 / (다음 주 forcing.pdf, week8.md 참조) |
| 26:35-28:04 | 비디오 모델의 물리적 오류 예시(의자가 날아다니는 영상에서 사람 한 명이 사라짐). 월드 모델은 "물리적으로 말이 되는" 것을 추구 | WM.pdf p.21 (Physically plausible), p.30 (추정) |
| 28:04-31:35 (길게) | 왜 물리적 월드 모델? Physical AI(로봇/자율주행). 과거: 인식/계획/제어 모듈 분리. NVIDIA **Cosmos 3**: 언어/이미지/비디오/오디오/액션을 입·출력으로 모두 사용하는 하나의 모델. 이유: 물리 에이전트 학습 데이터 부족(Tesla는 자본으로 수집) -> 월드 모델에서 시뮬레이션한 비디오+액션을 데이터로 | WM.pdf p.22 (Separate models?), p.23 (One model!), p.24 (Why one model? Training agents in the real world?) |
| 31:59-33:44 | Cosmos 3 아키텍처: 왼쪽 VLM(언어 reasoning), 오른쪽 diffusion(비디오/오디오/액션을 노이즈 입력 -> velocity), 둘을 attention으로 엮음. Reasoner로 초기화 | WM.pdf p.25 ("init from Reasoner", Architecture) |
| 33:44-36:08 | 용도: 물리 에이전트 학습용 데이터 합성, task별 fine-tuning, 오픈소스(코드 공개) | WM.pdf p.26 (Good for... Synthesize training data for physical agents), p.27-28 (Open source) |
| 36:15-37:40 | 물리적 타당성 평가가 어려움: 무거운 물체는 쿠션을 누르고 종이는 구부러져야 함. 생성 영상이 물리적인지 평가하는 연구 축(다음 시간에). Minecraft 월드 모델: 하늘을 봤다 내려보면 잔디밭이 사라지는 일관성 상실 | WM.pdf p.29-32 (Physically plausible?, Method) (추정) |
| 37:40-43:08 (길게, 연구실 연구) | 일관성 해결 구조: World denoiser(고정 크기 월드 블록 생성) -> 카메라 파라미터로 월드 프로젝션 -> image decoder. 확장: 사용자가 객체(bounding box)를 드래그하면 그 영향(차가 피함, 불도저가 돌을 밀기, 가림 관계, 여러 물체 동시 이동, 카메라 돌렸다 와도 유지)이 비디오에 반영 | WM.pdf p.33 (Control with state (wip), unistate 링크; 연구실 작업은 추정) |
| 43:08-44:44 | 월드 모델이 갖춰야 할 3성질 정리: 액션에 맞는 비디오, 액션-비디오 생성이 번갈아(closed-loop), 물리적으로 타당 | WM.pdf p.21, p.29 ("Video model vs World model": conditioned on actions / physically plausible) |
| 44:44-47:35 | 질문 "무엇을 모델링하나": 카페 계산대의 **색**(무의미) vs **위치**(음료 주문에 필요). 자전거와 mental model of the world. 필요한 것만 모델에 담긴다 | RL.pdf p.2, p.3, p.6 (What do we model? / World model: mental model of the world) |
| 47:35-50:58 | Forrester 인용(월드 모델은 선택된 개념과 관계의 모델). 타자의 스윙 타이밍, 만화를 시간 순서로 이해하는 것도 머릿속 월드 모델 덕분 | RL.pdf p.4 (Forrester 1971 인용), p.5 (The batter knows when to swing; We perceive time spatially) |
| 50:58-52:50 | RL 관점: 좋은 representation -> 강력한 policy. 자동차 경주 예시에서 짙은/밝은 초록 구분은 불필요, 회색 vs 초록만 구분하면 됨 | RL.pdf p.7 (for RL: Good representation -> Powerful policy), p.8 (Where is the road?) |
| 52:50-56:18 (길게) | **Agent model = V + M + C**. V: VAE 인코더/디코더, z는 이미지보다 작은 차원으로 압축. M: 메모리(과거 z, 액션 -> 미래 예측, Mixture Density Network로 stochastic). V+M = World model | RL.pdf p.9 (Agent Model = V+M+C), p.10 (z should be compact), p.11 (interactive demo), p.12-14 (Memory/MDN, World Model=Vision+Memory) |
| 56:18-58:18 | C = Controller = policy(관측/상태 -> 액션). 이 논문에서는 매우 작게(선형 레이어 하나) | RL.pdf p.15 (Controller = policy, small! single linear layer) |
| 58:18-1:00:09 | **rollout** 정의(관측 -> 액션 -> 환경 -> 다음 관측 반복). 이는 closed-loop와 동일 개념. 월드 모델 개념은 원래부터 있었고, 비디오 모델을 월드 모델로 쓰려는 과정에서 AR 구조를 따른 것 | RL.pdf p.16 (rollout 코드, 파라미터 수 VAE 4,348,547 / MDN-RNN 422,368 / Controller 867) |
| 1:00:09-1:02:06 | 실험: V만 쓰면 차가 꾸물렁/좌우로 흔들림, V+M은 더 직진 -> **메모리 필요**. 점수는 같은 시간 동안 길을 따라 간 거리 | RL.pdf p.17 (V+M, "V only is not enough; Prediction is crucial") |
| 1:02:06-1:03:56 (길게) | **Dreaming**: 카페 줄 서기 상상처럼 월드 모델 안에서만 에이전트 학습(VizDoom, 적 총알 피하기). 렌더링 감소, 학습 빠름. 단, 에이전트가 모델의 허점을 이용해 **cheating** | RL.pdf p.19 (Dreaming, 카페 비유), p.20-21 (VizDoom, Training in dreams), p.22 (Cheating) |
| 1:03:56-1:06:19 (길게) | cheating 해결: 예측에 **temperature tau** 도입. 높일수록 더 확률적/어려운 꿈("nightmare"), 낮으면 쉽고 cheat 가능. 인터랙티브 데모에서 tau를 올리면 cheat 불가 | RL.pdf p.23 (higher temperature for nightmare) |
| 1:06:19-1:07:47 | 실제 학습(관측->액션->reward)과 dreaming의 차이: dreaming은 V 없이 z와 액션만으로 학습 -> 렌더링을 덜 하고도 비슷한 성능 = 핵심 | RL.pdf p.24-25 |
| 1:07:47-1:09:00 | 마무리: Cosmos 같은 시도의 발판. 에이전트에 유용한 것만 모델링하는 것도 때로 원할 수 있음(무조건 좋은 건 아님). 요약: 월드 모델의 성질 + 구현 접근 + 월드 모델에서 에이전트 학습 | RL.pdf p.25 (Takeaways: Agents can be trained in its simulated world model = less rendering = quicker training; We want world models to model useful signals) |

## 2. 시험 단서
- 녹취에는 "시험/꼭/나온다/과제" 같은 직접 발언이 없음. 대신 교수님 강조 표현:
  - 14:07 "**이게 되게 중요한 건데**" -> open-loop vs closed-loop 구분
  - 43:08-43:45 월드 모델 성질 3가지 재정리 (정리 구간)
  - 1:00:50 "메모리 모듈이 필요하다 -- 여기서 중요한 이야기"
  - 1:07:47 "비슷한 성능을 낼 수 있다는 게 되게 중요한 점" (dreaming), "에이전트에게 유용한 것만 모델하는 걸 원할 수도 있다 ... 중요한 점"
- 다음 주 이월: forcing 상세(teacher/diffusion/self forcing), physics 평가.

## 3. 핵심 개념·정의·수식
- Flow matching 가장 단순 버전: `u(xt, t) = x1 - x0` (WM.pdf p.4, 선형 보간 velocity).
- 월드 모델 정의(교수님): 이미지=월드의 스냅샷, 비디오=월드가 촬영된 것, 월드 모델=액션에 따라 월드가 어떻게 바뀌는지까지. "Video model vs World model" = conditioned on actions + physically plausible.
- open-loop: 조건을 넣고 전체 프레임을 한 번에 생성(피드백 없음). closed-loop: 프레임 생성 <-> 액션 입력이 번갈아 순환.
- 인터랙티브 3요건: Causal, Real-time(~16 fps), Unbounded length. Bidirectional attention은 3개 모두 위반.
- AR 비디오 생성 + causal attention(마스크). 문제: 학습 condition != 샘플링 condition (exposure bias) -> forcing으로 해결(다음 주).
- Cosmos 3(NVIDIA, 2026): language/image/video/audio/action을 한 모델에서. VLM(Reasoner) + diffusion 구조, 오픈소스, task별 fine-tuning.
- World denoiser -> world projection(camera) -> image decoder (연구실 접근, 월드 상태를 고정해 일관성 확보).
- Agent Model = V + M + C. V(VAE, compact z), M(MDN-RNN, 과거 z+액션 -> 미래, stochastic), C(선형 1층, 867 params). World model = V+M. 파라미터: VAE 4,348,547 / MDN-RNN 422,368 / Controller 867.
- rollout: 관측 -> 액션 -> 환경 step -> 다음 관측 반복. 슬라이드 코드: `z=vae.encode(obs); a=controller.action([z,h]); obs,reward,done=env.step(a); h=rnn.forward([a,z,h])`.
- V only로는 부족, V+M 필요("Prediction is crucial").
- Dreaming: 월드 모델 안에서 정책 학습 -> 렌더링 감소, 학습 가속. cheating 방지에 temperature tau 증가(nightmare).
- 무엇을 모델링하나: 유용한 신호(계산대 위치)만 담으면 됨(색은 불필요).

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
- 슬라이드에만: WM.pdf p.7 HARIVO(frozen T2I+temporal layers, temporal regularized self-attention loss, decoupled contrastive loss) 상세, p.19 Part 4 목차(4.1-4.4, VideoPhy/Physics-IQ/PhyWorldBench/WorldScore 인용), p.13 하단 인용(Diffusion Forcing NeurIPS 2024, CausVid, Self-Forcing, Causal Forcing ICML 2026, Helios 2026), p.33 UniState 링크, RL.pdf p.16 코드 및 파라미터 수 표.
- 녹취에만: 자전거 핸들 반전 비유, 만화 시간 이해 비유, 의자 날아다니는 영상에서 사람이 사라지는 예, Tesla 데이터 수집 비유, 물병 밀기 비유, 연구실 월드 모델 데모 상세(중앙선 침범 차, 불도저가 돌 밀기, 건초 더미 가림), 에어컨 등 잡담.
- 불확실: 슬라이드 p.30-33과 녹취 36:15-43:08의 1:1 매칭은 이미지 내용을 확인 못 해 추정.

## 5. 예상 문제
1. 비디오 모델과 월드 모델의 차이를 "액션"과 "물리적 타당성" 관점에서 설명하라. 정답: 비디오 모델은 조건(텍스트 등)에서 영상을 생성, 월드 모델은 사용자 액션에 조건화되어 월드가 변하는 영상을 생성하며(conditioned on actions) 영상이 물리적으로 타당해야 한다(physically plausible).
2. open-loop와 closed-loop 생성의 차이를 쓰고 월드 모델이 어느 쪽인지 말하라. 정답: open-loop는 조건 전체를 넣어 전체 프레임을 한 번에 생성(피드백 없음). closed-loop는 프레임 t -> 사용자 액션 -> 프레임 t+1로 반복하며 사용자가 생성되는 걸 보고 다음 액션을 준다. 월드 모델은 closed-loop를 포함한다.
3. 인터랙티브 월드 모델의 3요건과 full(bidirectional) attention이 왜 부적합한지 서술하라. 정답: Causal(t가 t+1을 못 봄), Real-time(약 16 fps), Unbounded length(제한된 context 안에서 무한 길이). Full attention은 3요건을 모두 위반(슬라이드 p.13).
4. AR 비디오 생성에서 학습 조건과 샘플링 조건이 다른 문제와 해결 기술군의 이름은? 정답: 학습 시 condition은 데이터셋 영상에 노이즈를 섞은 것인데 샘플링 시에는 모델이 생성한 프레임을 condition으로 쓰므로 분포가 어긋나 영상이 무너진다. 해결 기술군이 forcing(teacher/diffusion/self forcing)이다.
5. World Models(V+M+C) 논문의 Agent Model 구성과 dreaming에서 temperature의 역할은? 정답: Agent = V(VAE, 압축 z) + M(MDN-RNN, 과거 z와 액션으로 미래 예측) + C(선형 1층 controller/policy). V+M이 world model, V만으로는 부족하고 M(예측)이 필요. Dreaming은 월드 모델 안에서만 학습해 렌더링을 줄이고 학습을 가속하며, 에이전트가 모델의 허점을 이용하는 cheating을 막기 위해 temperature를 높여 더 확률적이고 어려운 꿈을 만든다.
