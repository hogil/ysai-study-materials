## 5. WAM (World Action Model): 미래를 그릴 줄 알면 행동도 더 잘 내는가 (슬라이드 p17-p25)

### 5.1 동기: 질문이 반복된다 (p17)

![p17 WAM (World Action Model): 시각 정보가 어디까지 도움을 줄 수 있는가](figures/11_p17.png)

(슬라이드 이미지) 슬라이드 제목의 빨간 글씨가 VLA에서 **WAM**으로 옮겨 갔다. 이 쪽은 `WAM (World Action Model)`이라는 정의 제목과 p8과 같은 질문만 있다: "Action planning 문제에서, visual information이 '어디까지' 도움을 줄 수 있는가?"

VLA에서는 시각 정보가 **입력**이었다. 그런데 우리는 앞선 주제(Week 7-9)에서 **월드 모델**, 즉 "현재 장면과 행동이 주어지면 미래 장면(영상)을 만들어 내는 모델"을 잘 만들게 되었다. 그렇다면 "미래를 그릴 줄 아는 모델이라면 행동도 더 잘 낼 것"이라는 가설이 자연스럽다. 교수의 표현을 풀면, 비디오 생성을 그렇게 열심히 해 놓았으니 그 월드 모델로 액션 모델을 만들어 보자는 흐름이다(🎓 강의 메모).

### 5.2 WAM의 답: 미래 관측과 행동을 함께 생성한다 (p18)

![p18 WAM: 미래 관측과 행동을 둘 다 생성하는 것이 action planning에 더 도움이 된다](figures/11_p18.png)

(슬라이드 이미지) 같은 p10 그림이지만 **출력에 미래 관측(Future Observation)이 추가**되었다. 빨간 점선 상자가 행동 chunk $a_t\dots a_{t+H}$와 미래 관측 이미지 3장(카메라 3대의 미래)을 묶어 강조한다. 슬라이드의 결론 문장: "⇒ Observation 뿐만이 아니라, **future observation과 action을 둘 다 생성하는 것이 action planning에 더 도움이 된다.**" 아래 질문: "future observation을 생성하는 게 어떻게 도움이 되나? → 뒤 두 장" 이 질문에 답하는 것이 p19-p20이고, 그 결론이 p24-p25다.

### 5.3 WAM을 이해하는 데 필요한 부품 (기초 보충)

**월드 모델과 비디오 DiT.** 월드 모델은 "(현재 관측, 행동) → 미래 관측"을 예측한다. **DiT(Diffusion Transformer)**는 노이즈 낀 토큰 열을 transformer로 denoise하는 생성기다. 비디오 DiT는 **영상 잠재(latent) 토큰**을, 행동 DiT는 **행동 토큰**을 denoise한다.

**VAE 잠재(latent).** 영상을 픽셀 그대로 처리하면 너무 크다. 그래서 VAE 인코더로 **작은 격자의 잠재**로 압축한 뒤 그 위에서 생성한다. Wan2.2 계열의 VAE는 시간 4배, 가로세로 각 16배 압축이고 patchify로 공간을 2배 더 줄인다(LingBot-VA 4.2절). 숫자 감각을 위해 토이를 하나(일): 영상 33프레임은 시간 압축 후 $(33-1)/4+1=9$개의 잠재 프레임이 된다(첫 프레임은 따로 두는 인과적 VAE 구조, 추정). 한 시점 이미지를 가로세로 256px로 쓰면 공간은 $256/32=8$이라 한 프레임에 $8\times8=64$토큰이 된다. 카메라 3대를 이어 붙이면 프레임당 192토큰으로, LingBot-VA가 보고한 $N=192$와 같은 크기다(논문의 해상도는 확인 못 해 추정).

**프레임 기호.** 슬라이드의 $f_0, f_1,\dots,f_h$는 시간 순서의 **프레임 잠재**이고 $f_0$는 **지금의 관측(initial observation)**, $f_1..f_h$가 **미래**다. $a_1,\dots,a_h$는 행동 잠재(행동 토큰)다. 색: 진한(테두리 굵은) 상자는 정답(GT), 연한 상자는 노이즈 낀 것(학습), 빗금은 순수 노이즈(추론)다.

**역동역학(IDM).** $a=g(o_t,o_{t+1})$, 즉 "장면 $o_t$에서 $o_{t+1}$로 가려면 어떤 행동이 필요했는가"를 맞히는 모델이다. 정방향(행동 → 다음 장면)의 반대다. 월드 모델이 미래 장면을 만들고, IDM이 그 장면에 이르는 행동을 역산하면 행동이 나온다.

![wam_paradigms WAM 세 가지 추론 방식](figures/11_diag_wam_paradigms.png)

(일: 직접 그린 도식) Fast-WAM 논문의 Fig. 1이 정리한 구분이다. 이 쪽의 p19-p20, p26-p28이 각각 (A), (B), (C)에 해당한다. 아래 절에서 하나씩 본다.

### 5.4 구조 1: Joint training + Joint generation (p19)

![p19 WAM Joint generation: 영상과 행동을 함께 denoise](figures/11_p19.png)

(슬라이드 이미지) 슬라이드의 "Case 1. Joint training ⇒ Joint generation 하는 방법. (WAM의 가장 기본 model architecture)". 왼쪽 `Joint Training`: 아래 입력 $f_0$(진한 파랑), $f_1\dots f_h$(연한 파랑, 노이즈), $a_1\dots a_h$(연한 노랑, 노이즈)가 `Video DiT`와 `Action DiT`를 통과해 위 출력 $f_1\dots f_h$, $a_1\dots a_h$가 된다. 아래 라벨은 `Joint Video & Action Denoising`이다. 오른쪽 `Joint Generation`: 추론도 같은 모양이지만 $f_1..f_h$와 $a_1..a_h$가 **빗금(순수 노이즈)**이다.

![p19 crop WAM joint](figures/11_p19_crop_a.png)

(슬라이드 이미지 확대) 학습은 "현재 프레임 $f_0$를 조건으로 미래 영상과 행동을 **동시에** 노이즈에서 깎아내는" 문제다. 추론도 똑같이 $f_0$만 가지고 영상과 행동을 함께 생성한다. 교수는 "지금까지 다뤄 온 월드 모델에 아무것도 안 붙이고 액션만 붙인 가장 기본 형태"라고 소개했다(🎓 강의 메모).

**블록별로 보면** (Fast-WAM 논문의 Joint 변형 설명):
- 입력: $f_0$(깨끗한 현재 잠재), 노이즈 낀 $f_{1:h}$(영상), 노이즈 낀 $a_{1:h}$(행동), 글 지시, flow 시간.
- 처리: Video DiT와 Action DiT가 **attention을 공유**하며(양방향) 같은 denoising 단계를 함께 진행한다.
- 출력: 미래 영상 잠재의 속도와 행동의 속도. 둘을 각각 flow matching 손실로 학습한다.

**설계의 의미.** 행동이 denoise되는 모든 단계에서 **영상이 만들어지는 중간 상태**를 본다. 행동과 영상이 서로를 끌어 주므로 가장 "깊게" 결합되지만, **추론 때도 영상을 같이 denoise해야 해서 가장 느리다.** 이 장의 Fast-WAM 측정에서 Joint 변형의 지연은 580 ms다(논문 Fig. 4, 6절).

### 5.5 구조 2: IDM형, 미래를 먼저 만들고 그 조건으로 행동 (p20)

![p20 WAM IDM: 영상을 먼저 생성하고 그것을 조건으로 행동](figures/11_p20.png)

(슬라이드 이미지) 슬라이드의 "Case2. co-training, future observation을 생성하고, 그것이 다음 action generation에서의 condition이 된다." 왼쪽 `Joint Training`: 왼쪽 상자(`Video Denoising`)에서 $f_0$와 노이즈 $f_{1:h}$가 `Video DiT`를 지나 $f_{1:h}$를 낸다. 빨간 점선 상자와 화살표는 **이 출력 $f_{1:h}$가 오른쪽 `IDM: action conditioned on future`의 입력으로 들어감**을 강조한다. 오른쪽 `Alternative Generation`: 추론은 두 단계다. (1) `Denoise Video` (2) `KV Cache`를 넘겨 `Denoise Action`. 그림 아래 라벨 "(B) Future video prediction followed by action prediction".

![p20 crop WAM IDM](figures/11_p20_crop_a.png)

(슬라이드 이미지 확대) 학습 때는 영상 branch와 IDM branch가 따로 보이지만 같은 데이터에서 **영상 손실과 행동 손실을 함께** 학습한다. 추론은 먼저 영상을 완전히 denoise해 미래 $f_{1:h}$를 얻고, Video DiT의 **KV cache**를 Action DiT에 넘긴다. Action DiT가 그 K/V(미래 영상 정보)를 읽으며 행동을 denoise한다.

교수의 설명을 풀면: 이상적으로는 생성된 영상을 다시 입력으로 넣어 행동을 만드는 것이 옳지만 그러면 Video DiT를 두 번 forward해야 한다. 그래서 **KV cache를 저장했다가 가져다 쓴다.** 엄밀히는 생성 중 중간 결과물과 완성된 영상 조건의 결과물이 다를 수 있으나 "모델이 알아서 맞추겠지" 하는 기대로 쓴다는 것이다(🎓 강의 메모).

**설계의 의미.** (A)와 달리 행동이 **완성된 미래 영상**만 조건으로 삼는다(깨끗한 미래를 목표로 삼는 IDM). 단계별로 순차적이라 **추론이 가장 길다(810 ms)**. 미래 영상이 틀리면 행동도 틀린 영상에 맞춰질 수 있다는 위험이 있다(7절 ImageWAM의 동기).

![fastwam_fig1 세 가지 WAM 패러다임 (논문 Fig. 1)](figures/11_paper_fastwam_fig1.png)

(논문: Fast-WAM, Fig. 1) 위가 학습, 아래가 추론이다. (A) Joint: 영상과 행동을 함께 denoise. (B) Causal WAMs: 미래 영상을 먼저 만들고 행동을 그 조건으로 예측(논문은 이를 "video-then-action", 이 패러다임을 따르는 변형의 이름을 `IDM`이라 부른다). (C) 제안 방식. 슬라이드 p19-p20과 p26-p28은 이 그림을 쪼개 보여 준 것이다.

### 5.6 구조 2의 반복형: 인과적 영상-행동 교차 모델, LingBot-VA (p21-p23)

슬라이드 p21-p23은 "Causal World Modeling for Robot Control"(LingBot-VA, Li et al. 2026, arXiv 2601.21998)의 그림을 쓴다. 여기서는 구조 2를 **한 chunk가 아니라 시간에 따라 계속 이어 가는** 모습을 보여 준다.

![p21 LingBot-VA: 초기 관측에서 미래 영상을 먼저 생성](figures/11_p21.png)

(슬라이드 이미지) 슬라이드의 "Case2. Initial observation을 받아서 future observation (video)를 먼저 생성". 그림의 구성 요소: 맨 아래 왼쪽 `Task Prompt` "Unpack delivery"(글 지시) → `Language Model`(파란 상자). 가운데 `Video Model`(베이지)과 `Action Model`(초록)이 번갈아 가로로 이어진다. 아래는 입력(`Initial Observation: O₁`, `Observation: [O₂, O₃, O₄]`, `Action: [A₂, A₃, A₄]`, `Observation: [O₅, O₆, O₇]`), 위는 출력(`Generated Video: [Ô₂, Ô₃, Ô₄]`, `Action: [Â₂, Â₃, Â₄]`, `Generated Video: [Ô₅, Ô₆, Ô₇]`, `Action: [Â₅, Â₆, Â₇]`)이다. 이 쪽의 빨간 상자는 **초기 관측 $O_1$에서 시작해 미래 영상 $[\hat O_2,\hat O_3,\hat O_4]$이 먼저 생성되는** 부분이다.

![p21 crop LingBot-VA 그림](figures/11_p21_crop_a.png)

(슬라이드 이미지 확대) 위쪽 타원 점선은 각 상자에서 출력이 위로 나가는 위치다. 시간순으로 **영상 → 행동 → 영상 → 행동**이 교차한다.

![p22 생성한 미래 관측을 조건으로 행동을 예측 (역동역학)](figures/11_p22.png)

(슬라이드 이미지) 같은 그림에 빨간 점선이 **생성된 영상 $[\hat O_2,\hat O_3,\hat O_4]$와 관측 $[O_2,O_3,O_4]$를 입력(위/아래)으로 삼아 행동 $[\hat A_2,\hat A_3,\hat A_4]$를 예측**하는 부분을 강조한다. 라벨: "Case2. 생성한 future observation을 condition으로 삼아 → 이 observation이 만들어지게 필요한 action을 예측 (Inverse dynamics)".

![p23 생성한 행동이 다시 condition이 되어 다음 장면을 먼저 상상한다](figures/11_p23.png)

(슬라이드 이미지) 빨간 점선이 **방금 낸 행동 $A_2,A_3,A_4$가 다시 입력(아래 `Action: [A₂, A₃, A₄]`)으로 들어가 다음 영상 $[\hat O_5,\hat O_6,\hat O_7]$을 만드는** 화살표를 가리킨다. 라벨: "Case2. 생성한 action이 다시 condition이 되서 다음 장면을 먼저 상상한다." 즉 "영상 → 행동 → 영상 → 행동 …"의 **자기회귀(autoregressive) 순환**이다.

![lingbot_fig2 LingBot-VA 프레임워크 개요 (논문 Fig. 2)](figures/11_paper_lingbot_fig2.png)

(논문: LingBot-VA, Fig. 2) 슬라이드 그림의 원본이다. 캡션: "autoregressive diffusion for unified video-action world modeling. 영상 stream(Wan2.2-5B 초기화)이 먼저 flow matching으로 미래 영상 잠재를 예측하고, 이어 행동 stream이 inverse dynamics로 행동을 디코딩한다."

#### 5.6.1 두 stream인가 세 stream인가 (불확실성 해소)

슬라이드 그림에는 `Language Model`, `Video Model`, `Action Model` 세 상자가 있다. 논문 본문을 확인한 결과 **생성 모델 stream은 영상과 행동의 두 개**(dual-stream MoT)이고, 지시 글은 **고정된(frozen) T5 텍스트 인코더로 임베딩해 cross-attention으로 주입**한다(4.2절: "Task instructions are encoded using a frozen T5 text encoder and injected via cross-attention"). 그림의 파란 `Language Model` 상자는 이 T5 인코더를 그린 것이다. 따라서 슬라이드의 세 상자 = (글 조건 인코더) + (영상 stream) + (행동 stream)이고, "세 stream의 MoT"가 아니다(논문 Fig. 2의 상자 이름은 그대로 `Language Model`이지만 생성 stream은 두 개).

#### 5.6.2 블록별 구조 (논문 3.3절, 4.2절)

![lingbot_blocks LingBot-VA 블록과 시퀀스 구조](figures/11_diag_lingbot_blocks.png)

(일: 직접 그린 도식, 수치는 논문) 

| 블록 | 모양/값 | 하는 일 |
|---|---|---|
| 영상 인코딩 | 인과적 영상 VAE: 시간 x 가로 x 세로 = 4x16x16 압축 + patchify 2. 3개 시점을 가로로 이어 붙여 프레임당 **N = 192** 공간 토큰 | 영상을 잠재 토큰으로. 인과적이라 이전 프레임을 조건으로 인코딩 |
| 행동 인코딩 | 행동 벡터 → 1층 MLP(은닉 256) → 영상 토큰 폭 $D$의 토큰 | 행동을 영상 토큰과 같은 공간으로 |
| 영상 stream | 폭 $d_v=3072$, 30층, Wan2.2-5B로 초기화 | 미래 잠재 예측(flow matching) |
| 행동 stream | 같은 깊이, 폭 $d_a=768$(4배 작음), 영상 가중치를 보간해 초기화하고 $\alpha=\sqrt{d_v/d_a}$로 크기 보정. 약 350M 추가, **전체 5.3B** | 행동 예측(inverse dynamics) |
| MoT 공동 attention | 각 stream이 자기 QKV를 만들고 행동 토큰을 영상 폭으로 선형 투영해 합쳐 attention을 한 번 계산 후 다시 원래 폭으로 | 두 modality가 서로를 읽되 가중치는 분리(기초 7과 같은 아이디어) |
| 글 조건 | frozen T5 → cross-attention | 지시 반영 |
| 시퀀스 | $[z_t,\ a_{t,1},\dots,a_{t,\tau},\ z_{t+1},\dots]$, $\tau=4$ | 영상 한 프레임당 행동 4개를 시간순으로 끼워 넣음. 영상은 50 Hz를 12.5 Hz로 줄이고 행동은 50 Hz 유지 |
| 청크 크기 | 학습 시 $K\in[1,4]$ 무작위, 배포 시 $K=4$ | $K$개 영상 프레임 ↔ $\tau K=16$개 행동 |

**attention mask.** 시퀀스 전체에 **causal mask**(각 토큰은 자기보다 앞 토큰만)를 쓴다(teacher forcing). 단 같은 chunk 안의 토큰은 병렬 생성을 위해 양방향으로 본다.

![lingbot_fig3 LingBot-VA의 teacher forcing attention mask (논문 Fig. 3)](figures/11_paper_lingbot_fig3.png)

(논문: LingBot-VA, Fig. 3) 행이 query, 열이 key. 노랑은 영상($z$), 초록은 행동($a$) 토큰이고 색칠된 칸이 attention이 허용된 곳이다. 위 7x7은 정답(clean) 토큰 시퀀스에서의 causal 구조(시간이 앞선 영상과 행동을 볼 수 있음), 아래 오른쪽 블록은 노이즈 낀 토큰($z^{(s)},a^{(s)}$)이 자기 chunk 안의 같은 종류와 앞선 clean 토큰을 보는 구조다. 이 한 번의 mask로 모든 시점을 **한 번의 forward**에서 학습할 수 있다.

**설계의 의미: 인과성과 closed loop.**
1. **지속적인 기억**: KV cache에 모든 과거 영상/행동을 저장해 긴 과제(긴 horizon)에서 이전 단계를 기억한다. 논문은 chunk 단위로 따로 생성하는 방식(UVA, UWM 등)이 이 기억이 약하다고 비판한다.
2. **인과적 일관성**: 미래 토큰이 과거 예측에 영향을 주지 않는다. 물리 세계의 인과와 맞는다.
3. **closed loop**: 한 chunk를 실행한 뒤 **진짜 관측**을 받아 KV cache에 넣고 다음 chunk를 만든다. 상상한 영상 위에 계속 쌓지 않는다(drift 방지).

**학습 손실.** $L=L_{dyn}+\lambda L_{inv}$. $L_{dyn}$은 노이즈 낀 다음 영상 잠재 $z_{t+1}^{(s)}$의 속도 $\dot z_{t+1}^{(s)}=z_{t+1}-\epsilon$을 맞히는 flow matching 손실이고(조건: 이력 $\tilde z_{\le t}$, 행동 이력 $a_{<t}$, 글 $c$), $L_{inv}$는 행동 $a_t$의 속도를 맞히는 손실이다(조건: 현재/다음 영상). 시간 규약은 pi0와 같다: $s=0$ 노이즈, $s=1$ 데이터(논문 식 11, 12).

**Noisy History Augmentation.** 영상 토큰 생성이 추론의 병목이다. 학습 때 영상 이력을 확률 $p=0.5$로 노이즈와 섞어($s_{aug}\in[0.5,1]$) 행동 디코더가 **덜 깨끗한 영상**에서도 행동을 뽑도록 훈련한다. 그러면 추론 때 영상을 $s=1$까지 끝까지 denoise하지 않고 중간(s=0.5-0.6)에서 멈춰도 된다. 논문 자체에서 이 값이 알고리즘 1(적분 상한 $s=0.5$)과 4.2절 구현 설명(영상 Euler 3 step, "integrating to $s=0.6$")에서 다르게 적혀 있다(논문 내부 표기 불일치; 어느 쪽이 실제 설정인지 확인 불가). 행동은 Euler 10 step, 영상 CFG 5.0, 행동 CFG 1.0이다.

![lingbot_fig4 비동기 추론 파이프라인 (논문 Fig. 4)](figures/11_paper_lingbot_fig4.png)

(논문: LingBot-VA, Fig. 4) A는 동기(sync) 방식: 모델 계산이 끝날 때까지 로봇이 멈춘다(Idle). B는 비동기(async) 방식: 현재 chunk를 실행하는 동안 다음 chunk를 계산한다. B-1(naive): 아직 실행 중인 chunk의 "낡은 예측 영상"을 이어 쓰면 실제 관측을 무시하고 상상을 이어 가 **open-loop 열화와 궤적 drift**가 생긴다. B-2: **정방향 동역학 모델(FDM)로 낡은 예측을 최신 실제 관측으로 보정**한다(FDM-grounded async). 논문 표 3의 RoboTwin Easy 점수: 기준 설정(LingBot-VA) 92.9, FDM-grounded async 90.4, naive async 74.3. 기준 설정이 동기 방식인지는 표에 명시되어 있지 않고 본문은 "두 방식의 성공률이 비슷하다"고만 쓴다(확인 불가). 기준과 FDM async의 차이는 2.5점이고, FDM 보정이 없는 naive async는 기준보다 18점 넘게 낮다(일).

**실험(논문).** RoboTwin 2.0(50개 과제)에서 Easy 92.9%, Hard 91.6%(표 1에는 92.93, 91.55로 적혀 있고 Fast-WAM 논문은 92.90, 91.50으로 인용해 표기가 조금씩 다르다), LIBERO 평균 98.5%(Long 98.5%). 학습 데이터는 로봇 조작 영상 약 **16K 시간**(공개 데이터 + 자체 데이터). 사전학습 비교: Wan2.2에서 바로 fine-tuning하면 RoboTwin Easy 80.6%, 로봇 사전학습을 거치면 92.9%다. **즉 LingBot-VA는 대규모 로봇 사전학습(embodied pretraining)이 성능에 크게 기여한 모델이다.** 이 점이 6절 Fast-WAM의 "사전학습 없이도" 주장과 직접 비교되는 지점이다.

**설계의 의미 정리**: LingBot-VA는 WAM 중에서 **영상 생성을 추론에 가장 깊게 쓰는** 모델이다(매 chunk에서 미래 영상을 부분적으로 상상한다). 대신 느려서 KV cache, 부분 denoising, 비동기 실행이라는 세 가지 가속이 필수다. 글은 frozen T5의 cross-attention으로만 들어가고 언어 이해를 담당하는 모델은 따로 없다. 영상 사전학습(Wan2.2)과 로봇 사전학습이 몸통이다.

### 5.7 핵심 결론: 이득은 학습 때, 추론 때가 아니다 (p24-p25)

![p24 WAM은 co-training 중 video를 생성할 수 있는 능력까지만 있어도 충분하다](figures/11_p24.png)

(슬라이드 이미지) 슬라이드 제목의 빨간 글씨가 이제 **Fast WAM**으로 바뀌었고 부제는 `WAM (World Action Model) - Co-training & Action only inference`다. 질문은 p17과 같지만 이번에는 세 가지 답이 위 두 줄(진한 글씨)과 세 번째 줄(연한 글씨, 아직 안 보이게 애니메이션 처리)로 나온다.

- "⇒ WAM은 co-training 중에 video를 **'생성할 수 있는 능력까지만'** 있어도 충분하다."
- "⇒ Inference 때 explicit하게 미래 observation을 그리지 않아도 충분히 좋다."
- (연한 글씨) "→ **WAM의 이득은 inference 때(실제로 미래를 생성할 때) 오는 것보다, 학습할 때 대부분 온다.**"

![p25 같은 문장, "생성한다 → 1. 학습하고 > 2. 생성한다"로 강조](figures/11_p25.png)

(슬라이드 이미지) p25는 p24와 같은 문장이 모두 진하게 나오고, 아래 오른쪽 문장 "생성한다 → 1. 학습하고 > 2. 생성한다"에서 `1. 학습하고`가 `2. 생성한다`보다 크다는 부등호 표시(`>`)가 나온다. 이 쪽에서 **새로 강조된 부분**은 바로 이 부등호다: **학습 때 영상을 생성하는 훈련을 하는 것이 추론 때 영상을 생성하는 것보다 더 중요하다**는 슬라이드의 한 줄 요약이다.

교수는 이 주장을 "이 WAM이 좋은 것은 알겠는데, 추론 때 미래 observation을 꼭 명시적으로 그려야 하느냐, 아니면 학습할 때 비디오를 생성할 수 있게 했으니 그걸로 충분하냐"라는 질문으로 소개하고 Fast-WAM이 그 후자를 주장한다고 예고했다(🎓 강의 메모).

이 주장의 직관(필자 설명, 추정): 영상을 함께 맞히도록 학습하면 모델의 내부 표현이 **"행동이 장면을 어떻게 바꾸는가"**를 담게 된다. 한 번 그 표현이 만들어지면, 추론 때는 그 표현을 읽어 바로 행동을 내도 되고 영상을 실제로 그릴 필요는 없다. 이것은 **보조 손실(auxiliary loss)이 표현을 좋게 만드는** 흔한 현상과 같은 모양이다.

### 5.8 세 가지 WAM 모양 비교와 train-test 불일치

| | (A) Joint | (B) IDM / video-then-action | LingBot-VA (B의 인과적 반복) | (C) Fast-WAM |
|---|---|---|---|---|
| 추론 때 영상 생성 | 예 (행동과 함께) | 예 (먼저, 완전히) | 예 (부분 denoise, chunk마다) | **아니오** |
| 행동이 보는 영상 | 생성 중인 영상 | 완성된 미래 영상 | 부분 denoise된 미래 + 진짜 과거 | **현재 프레임 $f_0$만** |
| 추론 비용 | 큼 (580 ms) | 가장 큼 (810 ms) | 큼 (KV cache, 비동기로 숨김) | 작음 (190 ms) |
| 학습-추론 일치 | 일치 | 학습 때 정답 영상 vs 추론 때 생성 영상이 다를 수 있음 | teacher forcing + noisy history로 완화 | $f_{1..h}$를 학습 때도 행동이 못 보게 하여 일치 |
| 주된 위험 | 느림 | 느림 + 틀린 미래에 끌려감 | 구조 복잡, 느림 | 미래 foresight 없음 |

(논문 + 필자 정리; 지연은 Fast-WAM 논문 Fig. 4, RTX 5090D V2) **train-test 불일치**는 (B)의 숨은 문제다. 학습 때 IDM은 데이터의 **진짜 미래 영상**을 조건으로 삼았는데 추론 때는 **모델이 생성한 미래 영상**(오류 포함)을 조건으로 쓴다. Fast-WAM 논문이 IDM 변형에서 정답 영상 토큰에 노이즈 증강을 확률 0.5로 주는 것도(4.1절) 이 간극을 줄이려는 것이다.

### 5.9 영상/월드 모델 사전학습이 더해 주는 것 (Week 7-9 연결, 간단히)

VLM의 사전학습은 **정지 이미지와 글**을 본다. 반면 비디오 모델의 사전학습은 **움직임, 연속성, 접촉, 장면의 변화**를 본다. WAM이 비디오 백본(Wan2.2)에서 출발하는 이유는 로봇 조작이 본질적으로 "물체가 시간에 따라 어떻게 변하는가"의 문제이기 때문이다(필자 설명, 추정). 슬라이드가 지적하는 한계는 p35에서 다시 나온다(비디오 모델은 무겁고 생성 오류가 있다).

🎓 강의 메모: 교수는 오디오-비디오(Week 10) 이야기는 여기서 하지 않았고 월드 모델(Week 7-9)과의 연결만 짚었다. 이 장도 같다.

### 스스로 점검 (5절)

1. **Q.** WAM이 VLA와 다른 점은? **A.** 행동뿐 아니라 미래 관측(영상)도 생성하거나 그 목적으로 학습한다.
2. **Q.** (A) Joint와 (B) IDM의 추론 순서는? **A.** (A)는 영상과 행동을 동시에 denoise, (B)는 영상을 먼저 완성한 뒤 그것을 조건으로 행동을 denoise.
3. **Q.** IDM이란? **A.** 두 장면(현재와 목표) 사이를 잇는 행동을 역산하는 모델.
4. **Q.** LingBot-VA에서 생성 stream과 글 조건의 구조는? **A.** 영상, 행동 두 stream(MoT)이고 글은 frozen T5의 cross-attention. (슬라이드의 세 상자 = T5 + 두 stream)
5. **Q.** noisy history augmentation의 목적은? **A.** 영상을 끝까지 denoise하지 않고도 행동이 나오게 해 추론 비용을 줄이려고.
6. **Q.** p24-p25의 핵심 주장은? **A.** WAM의 이득은 추론 때 미래를 그리는 데서보다 학습 때 영상을 함께 학습하는 데서 대부분 온다(슬라이드 주장; 6절에서 근거를 본다).

---
