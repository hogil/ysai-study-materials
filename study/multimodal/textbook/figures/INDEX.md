# 슬라이드 그림 색인 (figures/)

이 폴더의 PNG는 `D:\project\YSAI-26-2\Multimodal` 슬라이드 PDF를 110dpi로 렌더링한 것(원본 수정 없음). 파일명 `<덱>_p<쪽>.png`. 각 PNG는 600KB 이하.
설명은 렌더 이미지와 추출 텍스트에 근거하며, 작은 글씨/수식은 `확인 불가`로 표시함.


## 덱 01 intro (intro.pdf, 62p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 01_p15.png | p.15 | 판별 AI vs 생성 AI: 입력 x -> FUNCTION f -> 출력 f(x); 오른쪽(생성)은 입력이 ???(랜덤)이고 출력이 임의 이미지들 | 생성 모델이란 무엇인가 |
| 01_p16.png | p.16 | 주사위(랜덤 입력) -> FUNCTION f -> 다양한 이미지 샘플 | 생성 모델이란 무엇인가 |
| 01_p19.png | p.19 | 언어 생성 모델: 프롬프트 'The boy went to the __' 와 다음 단어 확률 막대그래프(park 등), 주사위로 샘플 | 언어 생성과의 비교 |
| 01_p22.png | p.22 | 2D diffusion: 왼쪽 점=데이터 샘플, 색=확률분포; 오른쪽 화살표장=각 위치에서 데이터쪽으로 향하는 방향(입력:좌표, 출력:좌표) | 확산 모델 직관 |
| 01_p24.png | p.24 | N-D 확산: 데이터 샘플 -> score matching -> score 벡터장 s_theta(x)=grad log p(x) -> Langevin dynamics -> 새 샘플 | Score matching과 샘플링 |
| 01_p25.png | p.25 | DDPM: Data <-> Noise 양방향 화살표, 고양이 이미지가 점점 노이즈로 변하는 시퀀스 | DDPM forward/reverse |
| 01_p26.png | p.26 | Stable Diffusion(Latent Diffusion) 논문 샘플 이미지 격자 (LAION 1.45B, text-to-image) | Latent diffusion 결과 예시 |
| 01_p32.png | p.32 | Diffusion -> Flow matching: noise와 data를 잇는 경로 (a) Linear interpolation, (b) Rectified flow Z_t (교차하는 휘어진 경로 vs 곧은 경로) | Flow matching 동기 |
| 01_p35.png | p.35 | Prompt-to-Prompt: 프롬프트 한 단어를 바꿔 같은 구도에서 편집(자전거 탄 고양이, 케이크 장식 등) | 제어(편집) 예시 |
| 01_p40.png | p.40 | Visual Style Prompting: 참조 스타일 이미지(low-poly 말)와 'Rhino','Motorcycle','Truck' 생성 결과 | 스타일 제어 |
| 01_p48.png | p.48 | DCO(Direct Consistency Optimization) 개인화: 참조 고양이 한 장 -> 다양한 프롬프트 장면에서 같은 고양이 | 개인화 |
| 01_p50.png | p.50 | 비디오 생성 예시: 'A cute teddy bear walking down 5th Avenue', 'Iron Man walking in the park' | 비디오 생성 도입 |

### 01_p15 (p.15) - 생성 모델이란 무엇인가

`![생성 모델이란 무엇인가: 슬라이드 p.15](figures/01_p15.png)`

판별 모델은 이미지를 받아 라벨 하나를 내놓지만, 생성 모델은 입력이 랜덤 숫자이고 출력이 데이터(이미지)다. FUNCTION f는 결국 신경망이며, 같은 f에 주사위(랜덤)를 바꿔 넣을수록 다른 그림이 나온다. 이후 모든 모델(확산, flow matching)이 '랜덤 입력을 데이터로 바꾸는 함수'라는 공통 목표를 보여준다.

### 01_p16 (p.16) - 생성 모델이란 무엇인가

`![생성 모델이란 무엇인가: 슬라이드 p.16](figures/01_p16.png)`

주사위 아이콘은 가우시안 노이즈 같은 랜덤 입력을 뜻한다. 함수 f가 그 값을 해석해 하나의 이미지로 바꾸고, 주사위를 다시 굴리면 다른 이미지가 나온다. 즉 생성 모델은 '데이터 분포에서 샘플을 뽑는 기계'이다.

### 01_p19 (p.19) - 언어 생성과의 비교

`![언어 생성과의 비교: 슬라이드 p.19](figures/01_p19.png)`

LLM도 생성 모델이다: 문맥을 받아 다음 토큰의 확률분포를 출력하고, 주사위로 그 중 하나를 샘플링한다. 이미지 생성은 이 '확률분포에서 샘플링'을 연속값(픽셀/latent)으로 한 것이라고 보면 된다.

### 01_p22 (p.22) - 확산 모델 직관

`![확산 모델 직관: 슬라이드 p.22](figures/01_p22.png)`

점들이 노이즈로 흩어지는 forward 과정을 거꾸로 돌리려면 각 위치에서 '어느 방향으로 가야 데이터 밀도가 높은가'를 알아야 한다. 오른쪽 화살표 벡터장이 그 방향장이며 신경망은 이 벡터장을 학습한다(입력 2D 좌표, 출력 2D 벡터).

### 01_p24 (p.24) - Score matching과 샘플링

`![Score matching과 샘플링: 슬라이드 p.24](figures/01_p24.png)`

데이터 샘플로 score(로그밀도의 기울기)를 신경망이 학습하고(score matching), 노이즈에서 시작해 그 기울기를 따라 조금씩 이동(Langevin dynamics)하면 데이터처럼 보이는 새 샘플이 얻어진다. 학습과 샘플링이 분리된 두 단계라는 점이 핵심이다.

### 01_p25 (p.25) - DDPM forward/reverse

`![DDPM forward/reverse: 슬라이드 p.25](figures/01_p25.png)`

왼쪽에서 오른쪽(데이터->노이즈)은 노이즈를 조금씩 더하는 고정된 forward 과정이고, 반대 방향이 신경망이 학습하는 생성(denoising) 과정이다. 각 단계는 '조금만 덜 노이즈한 이미지'를 예측하는 쉬운 문제로 쪼개져 있다.

### 01_p26 (p.26) - Latent diffusion 결과 예시

`![Latent diffusion 결과 예시: 슬라이드 p.26](figures/01_p26.png)`

텍스트 프롬프트에서 생성한 다양한 샘플 모음이다. 픽셀이 아니라 압축된 latent 공간에서 확산을 돌려 고해상도 이미지를 싸게 생성한다는 것이 이 모델의 의의이다. 내부 구조 도식은 이 슬라이드에 없음(확인 불가).

### 01_p32 (p.32) - Flow matching 동기

`![Flow matching 동기: 슬라이드 p.32](figures/01_p32.png)`

(a)는 노이즈-데이터 쌍을 무작위로 직선 연결해 경로가 서로 교차하는 모습이고, (b)는 교차를 풀어 경로를 곧게 만든 것(rectified flow)이다. 경로가 곧을수록 적은 단계로 샘플링할 수 있어 flow matching이 확산 모델의 후속으로 소개된다.

### 01_p35 (p.35) - 제어(편집) 예시

`![제어(편집) 예시: 슬라이드 p.35](figures/01_p35.png)`

같은 노이즈와 같은 attention map을 유지하면서 프롬프트의 단어만 바꾸면 구도는 그대로 두고 내용만 바뀐다. cross-attention이 '어느 단어가 어느 위치를 만드는지' 결정한다는 점을 이용한 편집이다. 세부 수식은 이 슬라이드에 없음.

### 01_p40 (p.40) - 스타일 제어

`![스타일 제어: 슬라이드 p.40](figures/01_p40.png)`

텍스트로는 스타일('low-poly')이 모호하므로 참조 이미지의 스타일을 self-attention의 key/value를 교체해 주입한다. 결과는 같은 스타일에 다른 물체이다.

### 01_p48 (p.48) - 개인화

`![개인화: 슬라이드 p.48](figures/01_p48.png)`

소수의 참조 이미지로 모델을 미세조정해 특정 대상(내 고양이)의 정체성을 유지하면서 새 장면을 생성한다. 정체성 보존과 프롬프트 일치 사이의 균형이 핵심 문제이다.

### 01_p50 (p.50) - 비디오 생성 도입

`![비디오 생성 도입: 슬라이드 p.50](figures/01_p50.png)`

이미지 모델을 비디오로 확장한 초기 결과 예시이다. 프레임 사이 일관성(시간축)이 새 난제로 등장하며 다음 덱(video models)의 출발점이다.


## 덱 02 flowmatching (flowmatching.pdf, 57p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 02_p04.png | p.4 | Diffusion model: forward(=diffusion) process는 데이터->노이즈로 점이 흩어짐, reverse(=generative) process는 확률밀도 히트맵을 따라 복원 | Diffusion 복습 |
| 02_p06.png | p.6 | The Generative Modeling Problem: 쉬운 source 분포 p(X0~p, 노이즈) -> Phi -> 목표 분포 q(X1~q, 이미지) | 문제 정의 |
| 02_p08.png | p.8 | 모델링: 연속시간 Markov process X_{t+h}=Phi_{t+h/t}(X_t); Flow는 곧은 경로, Diffusion은 휘어진/들쭉날쭉한 경로 | Flow vs Diffusion 경로 |
| 02_p09.png | p.9 | Marginal probability path: 고정 t에서 X_t ~ p_t 가 유지되어야 함; p에서 q로 변하는 분포들의 경로 | 확률 경로 |
| 02_p10.png | p.10 | Flow as a generative model: X_t=psi_t(X_0) (warping), source X0~p에서 점들이 이동 | Flow 정의 |
| 02_p11.png | p.11 | Flow = Velocity: psi_t(x) <-ODE 풀기 / 미분-> u_t(x), d/dt psi_t = u_t(psi_t(x)), 속도장 화살표 격자 | Flow와 velocity |
| 02_p12.png | p.12 | Velocity u_t가 p_t를 generate: X_t=psi_t(X0)~p_t 이면 u_t가 확률경로 p_t를 생성 | 속도장의 의미 |
| 02_p13.png | p.13 | Flow Matching 두 부분: Train(p0=p, p1=q를 만드는 velocity 학습) / Sample(X0~p에서 ODE로 샘플) | FM 개요 |
| 02_p15.png | p.15 | 가장 간단한 FM: X_t=(1-t)X0+tX1, 파이썬 코드, 타깃 u(xt,t)=x1-x0, 손실 E//u_theta(X_t)-(X1-X0)//^2 | FM 학습 알고리즘 |
| 02_p17.png | p.17 | 조건부 flow로 전체 flow 만들기(1): 단일 타깃 x1에 대해 X_t=(1-t)X0+t x1, 조건부 확률 p_t/1(x/x1)와 조건부 속도 u_t(x/x1) | 조건부 flow |
| 02_p19.png | p.19 | Marginalization trick: u_t(x)=E[u_t(x/X1)/X_t=x], p_t=E p_t/1(x/X1) (marginal velocity가 marginal 확률경로를 생성) | 핵심 정리 |
| 02_p20.png | p.20 | FM loss와 CFM loss: L_FM=E//u_theta(X_t)-u_t(X_t)//^2 , L_CFM=E//u_theta(X_t)-u_t(X_t/X1)//^2, 두 손실의 gradient가 동일 | 손실 함수 |
| 02_p22.png | p.22 | Image-to-image translation: pi0=표준 가우시안/사람 얼굴, pi1=고양이 얼굴, N=1,2,5,10,1000 단계 결과 | 응용 예시 |
| 02_p26.png | p.26 | 조건부 모델 학습: L_CFM(theta)=E//u_theta(X_t/Y)-u_t(X_t/X1)//^2, 라벨 Y(Husky/Corgi)를 입력받음 | 조건부 생성 |
| 02_p29.png | p.29 | Guidance for Flow Matching: Classifier Guidance u~=u+w*b*grad log p(y/x), Classifier-Free Guidance u~=(1-w)u_t(x)+w u_t(x/y) | Guidance |
| 02_p34.png | p.34 | Corner case: 여러 타깃 -> 한 점에서 경로가 교차, 네트워크 v(xt,t)=x1-x0 는 평균을 학습 (물음표) | 직선의 한계 |
| 02_p39.png | p.39 | Reflow: 기존 쌍의 교차 경로를 교차 없는 새 쌍으로 재배선(rewire) -> 곧은 경로 | Rectified flow / Reflow |
| 02_p40.png | p.40 | Reflow의 성질: transport cost 감소 (삼각부등식, 재배선만으로 비용이 줄거나 같다) | Reflow 이론 |
| 02_p41.png | p.41 | Reflow 반복에 따른 직선화: 1st rectified flow Z1, Z2, Z3 경로 + transport cost 그래프 | Reflow 반복 |
| 02_p43.png | p.43 | FLUX.1 Kontext 예시: 컨텍스트 이미지 + 지시문으로 편집한 결과 격자 | FLUX 응용 |
| 02_p47.png | p.47 | Original Reflow의 분포 drift: 1-rectified flow가 완벽하지 않아 fake 쌍으로만 reflow하면 생성분포 쪽으로 편향 | Reflow의 문제 |
| 02_p50.png | p.50 | Reflow step이 늘수록 샘플 분포가 target에서 벗어남: 샘플 그림 + KL divergence 상승 곡선 | Reflow drift 정량 |
| 02_p52.png | p.52 | Conic Reflow: fake 쌍 대신 real 이미지를 역변환한 노이즈 주변 원뿔 안에서 perturb(Conic(X1,eps,zeta))해 지도 | 개선 방법 |

### 02_p04 (p.4) - Diffusion 복습

`![Diffusion 복습: 슬라이드 p.4](figures/02_p04.png)`

forward는 점(데이터)이 랜덤워크로 퍼져 가우시안이 되는 과정, reverse는 그 반대로 생성이다. 경로가 구불구불해 학습/샘플링이 어렵다는 점이 flow matching의 동기가 된다.

### 02_p06 (p.6) - 문제 정의

`![문제 정의: 슬라이드 p.6](figures/02_p06.png)`

생성은 샘플링 쉬운 분포 p에서 뽑은 X0를 모델 Phi로 데이터 분포 q의 샘플 X1로 옮기는 문제이다. 이후 flow matching은 이 Phi를 '시간에 따른 연속적 이동'으로 만든다.

### 02_p08 (p.8) - Flow vs Diffusion 경로

`![Flow vs Diffusion 경로: 슬라이드 p.8](figures/02_p08.png)`

두 방법 모두 시간 t에 따라 X0를 X1로 옮기지만, flow는 결정적이고 부드러운 경로를 따라간다. 곧은 경로일수록 수치 적분 단계가 적게 든다.

### 02_p09 (p.9) - 확률 경로

`![확률 경로: 슬라이드 p.9](figures/02_p09.png)`

각 시간 t의 X_t 전체 분포 p_t가 p에서 q로 이어지는 '분포의 경로'를 이룬다. 우리는 이 경로를 만들어내는 샘플 이동 규칙(flow)을 학습한다.

### 02_p10 (p.10) - Flow 정의

`![Flow 정의: 슬라이드 p.10](figures/02_p10.png)`

psi_t는 시간 t까지 X0를 어디로 옮길지 정하는 변환(warping)이다. X0 한 점이 아니라 분포 전체가 함께 변형된다고 생각하면 된다.

### 02_p11 (p.11) - Flow와 velocity

`![Flow와 velocity: 슬라이드 p.11](figures/02_p11.png)`

flow를 시간 미분하면 속도장 u_t이고, 속도장을 ODE로 적분하면 flow가 된다. 신경망은 직접 변환 대신 속도장을 학습하는 쪽이 간단해서 이를 택한다(장점: 속도는 선형, 단점: 샘플링에 시뮬레이션 필요).

### 02_p12 (p.12) - 속도장의 의미

`![속도장의 의미: 슬라이드 p.12](figures/02_p12.png)`

속도장 u_t가 X0를 따라 이동시켰을 때 각 시간의 분포가 p_t와 맞으면 그 u_t가 '올바른' 속도장이다. 학습의 목표는 이런 u_t를 찾는 것이다.

### 02_p13 (p.13) - FM 개요

`![FM 개요: 슬라이드 p.13](figures/02_p13.png)`

학습 단계에서 속도장 네트워크 u_theta를 학습하고, 샘플링 단계에서 노이즈 X0에서 ODE를 풀어 X1을 얻는다. 두 단계가 분리된다는 구조가 이후 모든 슬라이드의 틀이다.

### 02_p15 (p.15) - FM 학습 알고리즘

`![FM 학습 알고리즘: 슬라이드 p.15](figures/02_p15.png)`

노이즈 X0와 데이터 X1을 직선으로 섞은 X_t를 만들고, 네트워크가 그 점에서 방향(X1-X0)을 맞히도록 MSE로 학습한다. 입력은 (X_t, t), 출력은 X_t와 같은 크기의 속도 벡터이다. 코드 세부는 읽기 어려워 확인 불가.

### 02_p17 (p.17) - 조건부 flow

`![조건부 flow: 슬라이드 p.17](figures/02_p17.png)`

타깃 하나를 고정하면 경로와 속도가 닫힌 형태로 아주 쉽게 쓰인다. 이런 '쉬운 조건부 flow'를 많이 모아 전체 flow를 구성하는 것이 핵심 트릭이다.

### 02_p19 (p.19) - 핵심 정리

`![핵심 정리: 슬라이드 p.19](figures/02_p19.png)`

조건부 속도를 데이터 X1에 대해 평균내면 전체(marginal) 속도가 되고, 이것이 전체 분포의 경로를 만든다. 그래서 계산이 어려운 전체 속도 대신 조건부 속도를 회귀해도 된다.

### 02_p20 (p.20) - 손실 함수

`![손실 함수: 슬라이드 p.20](figures/02_p20.png)`

실제로 계산 가능한 CFM 손실을 최소화하면 계산 불가능한 FM 손실과 같은 gradient를 갖는다. 그래서 학습은 간단한 회귀(MSE)로 끝난다. '이것만 기억' 슬라이드로 쓰인 핵심 식이다.

### 02_p22 (p.22) - 응용 예시

`![응용 예시: 슬라이드 p.22](figures/02_p22.png)`

source를 노이즈가 아니라 임의 분포(사람 얼굴)로 두면 flow가 사람 얼굴을 고양이 얼굴로 변환한다. FM이 노이즈->이미지에 한정되지 않는 일반 분포 간 이동이라는 증거이다.

### 02_p26 (p.26) - 조건부 생성

`![조건부 생성: 슬라이드 p.26](figures/02_p26.png)`

라벨 Y를 입력에 추가해 하나의 네트워크가 모든 조건(클래스)을 처리하도록 학습한다. 조건에 따라 속도장이 달라져 다른 분포 q(.|y)로 흘러간다.

### 02_p29 (p.29) - Guidance

`![Guidance: 슬라이드 p.29](figures/02_p29.png)`

조건 있는 속도와 없는 속도를 w로 섞어 조건에 더 충실한 방향으로 밀어준다. 별도 분류기 없이 하나의 네트워크를 조건 유무로 학습하면 된다(CFG).

### 02_p34 (p.34) - 직선의 한계

`![직선의 한계: 슬라이드 p.34](figures/02_p34.png)`

여러 (X0,X1) 쌍의 직선이 같은 점(X_t)을 지나면 정답 방향이 여러 개이므로 네트워크는 평균 속도를 학습한다. 그래서 학습된 flow는 직선이 아니라 휘어지며 1-step 샘플링이 어렵다.

### 02_p39 (p.39) - Rectified flow / Reflow

`![Rectified flow / Reflow: 슬라이드 p.39](figures/02_p39.png)`

학습된 flow로 노이즈->데이터 쌍을 새로 만들면(Z0,Z1) 경로가 교차하지 않는 짝이 된다. 이 새 쌍으로 다시 학습하면 더 곧은 경로가 되어 적은 단계로 샘플링할 수 있다.

### 02_p40 (p.40) - Reflow 이론

`![Reflow 이론: 슬라이드 p.40](figures/02_p40.png)`

재배선해도 두 분포의 주변분포는 유지되고, 이동 비용(거리 기대값)은 줄어든다. 반복할수록 경로가 곧아진다는 이론적 근거이다.

### 02_p41 (p.41) - Reflow 반복

`![Reflow 반복: 슬라이드 p.41](figures/02_p41.png)`

반복할수록 경로가 곧아지고 transport cost 그래프가 감소한다. 곧을수록 ODE 풀이가 쉬워 적은 단계로 가능하다.

### 02_p43 (p.43) - FLUX 응용

`![FLUX 응용: 슬라이드 p.43](figures/02_p43.png)`

flow matching 기반 대형 모델(FLUX)이 이미지 편집 같은 in-context 작업에도 쓰이는 예시이다. 모델 구조 도식은 이 슬라이드에 없음.

### 02_p47 (p.47) - Reflow의 문제

`![Reflow의 문제: 슬라이드 p.47](figures/02_p47.png)`

학습된 모델로 만든 가짜 쌍만 쓰면 오차가 누적되어 실제 데이터 분포에서 멀어진다. 이를 고치려는 Conic Reflow 논문 소개의 동기 슬라이드이다.

### 02_p50 (p.50) - Reflow drift 정량

`![Reflow drift 정량: 슬라이드 p.50](figures/02_p50.png)`

reflow를 거듭할수록 KL divergence가 증가하는 그래프로 drift를 보여준다. 곧음과 분포 정확도 사이의 trade-off를 시사한다.

### 02_p52 (p.52) - 개선 방법

`![개선 방법: 슬라이드 p.52](figures/02_p52.png)`

실제 이미지 X1을 역변환한 노이즈 주위의 원뿔 안에서 섞어(slerp) 학습하면 가짜 쌍 편향을 줄인다. 수식 세부는 읽기 어려워 확인 불가.


## 덱 03 video models (video models.pdf, 48p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 03_p03.png | p.3 | 이미지 확산 vs 비디오 확산 U-Net 도식: 이미지는 2D latent, 비디오는 시간축 포함 3D latent, 대규모 데이터/컴퓨트 아이콘 | 이미지->비디오 확장 |
| 03_p04.png | p.4 | Inflating T2I(HARIVO): Frozen T2I 모델(눈송이=고정) + 주입된 temporal layer(불꽃=학습), mapping network, temporal-regularized self-attention loss, decoupled contrastive loss, frame-wise token generator('text') | 이미지 모델 inflation |
| 03_p09.png | p.9 | Mapping network: 이미지 latent와 비슷하지만 다른 비디오 latent를 연결하는 작은 네트워크 + 프레임 스택 | HARIVO |
| 03_p10.png | p.10 | Training: orange 부분(학습) 두 손실 -- denoising loss와 L_reg; 이미지 모델(얼음)과 비디오 모델(불) | 학습 구성 |
| 03_p11.png | p.11 | Smoothness 손실: 인접 프레임 유사성, self-attention map 차이를 줄이는 L_TRS 수식과 spatial layer의 attention map 비교 | 보조 손실 1 |
| 03_p12.png | p.12 | Contrastive loss: 같은 비디오의 임의 프레임 feature는 가깝게, 다른 비디오 프레임은 멀게 (projection layer, positive/negative) | 보조 손실 2 |
| 03_p13.png | p.13 | Frame-wise text tokens: 비디오 설명 -> tokenizer -> embedding lookup -> 프레임별 토큰 생성 t_theta -> cross-attention | 프레임별 조건 |
| 03_p16.png | p.16 | 한계: per-frame 2D VAE는 시간 중복 미압축; factorized attention은 대각선 이동 못 따라감; frozen image prior는 움직임 크기 제한. 격자(행=시간, 열=공간)에서 factorized vs full 3D attention 범위 비교 | Inflation의 한계 |
| 03_p19.png | p.19 | Axis 1 Latent: 프레임들을 (공간 8x, 시간 4x) 압축하는 3D causal VAE, 16 latent channel, 압축->적은 토큰, 프레임 분할->streaming | 비디오 네이티브 설계: Latent |
| 03_p20.png | p.20 | Axis 2 Architecture: noisy latent -> patchify -> N개 DiT 블록(AdaLN으로 t, text는 joint/cross attention, full 3D self-attention, MLP) -> unpatchify -> velocity | 비디오 네이티브 설계: Architecture |
| 03_p21.png | p.21 | Axis 3 Conditioning: cross-attention(텍스트 토큰을 K/V로) vs in-context(토큰 concat 후 self-attention) | 비디오 네이티브 설계: Conditioning |
| 03_p25.png | p.25 | What x when 표: 조건 종류(content/appearance/structure/viewpoint/motion/dynamics) x 주어지는 시점(생성 전 1회 / 프레임별 open loop / closed loop) | 조건 종류 큰 그림 |
| 03_p28.png | p.28 | Image 조건: 'text->video / image->video / first&last frame -> video' 마스크 패턴(주어진 프레임 vs 생성할 프레임) | 이미지 조건 |
| 03_p31.png | p.31 | Temporal condition 문제: 첫 프레임+텍스트('곰이 빠르게 머리를 돌린다')는 속도/궤적/가속이 모호하다는 물음표 도식 | 움직임 조건 동기 |
| 03_p32.png | p.32 | Structure 조건(ControlNet을 시간으로): 포즈/깊이/flow 제어 신호와 생성 프레임 대응 | 구조 조건 |
| 03_p33.png | p.33 | 궤적 사용: 첫 프레임 + Tracks + 텍스트 -> Track-conditioned Video Diffusion Model, (1) 어떻게 encode (2) 어떻게 inject | 궤적 조건 |
| 03_p35.png | p.35 | MotionPrompting 인코딩: Track P in R^{N x T x 2}(N점, T프레임, 2D 좌표) -> 프레임별 래스터화 -> Track condition C in R^{T x H x W x C} | 궤적 인코딩 |
| 03_p36.png | p.36 | MotionPrompting 주입: ControlNet 방식 -- 원본 T2V 모델(고정) 옆에 복제한 conditioning branch가 track condition을 받아 residual로 더함 | 궤적 주입 (ControlNet) |
| 03_p38.png | p.38 | Wan-Move 주입: 보조 모델 없이 concat; 첫 프레임 feature를 궤적 경로로 복제해 조건으로 uncond/cond | 궤적 주입 (concat) |
| 03_p39.png | p.39 | Wan-Move 학습: DiT 블록 fine-tune, (a) latent feature replication, (b) training pipeline | Wan-Move 학습 |
| 03_p41.png | p.41 | Viewpoint(카메라) 조건: MotionCtrl/CameraCtrl, 카메라 파라미터의 절대/상대 인코딩(Plucker ray 등), 카메라 경로와 생성 프레임 | 카메라 조건 |
| 03_p46.png | p.46 | Action 조건: Open loop(조건을 미리 주고 프레임을 한 번에 생성) vs Closed loop(model이 프레임 t를 낸 뒤 사용자 action이 들어와 다음 프레임 생성) | Action / 상호작용 |

### 03_p03 (p.3) - 이미지->비디오 확장

`![이미지->비디오 확장: 슬라이드 p.3](figures/03_p03.png)`

비디오 모델은 이미지 모델과 거의 같은 구조에 시간 축이 추가된 입력(프레임 묶음)을 받는다. 데이터와 컴퓨트 비용이 급증한다는 점이 동기이다.

### 03_p04 (p.4) - 이미지 모델 inflation

`![이미지 모델 inflation: 슬라이드 p.4](figures/03_p04.png)`

사전학습된 이미지 확산 U-Net은 얼리고 시간 방향 레이어만 끼워 넣어 학습한다. 비디오 데이터가 적어도 이미지 모델의 화질을 그대로 활용하기 위해서이다. 보조 손실(smoothness, contrastive)로 프레임 간 일관성을 맞춘다.

### 03_p09 (p.9) - HARIVO

`![HARIVO: 슬라이드 p.9](figures/03_p09.png)`

비디오 latent 분포는 이미지 것과 달라 frozen U-Net에 바로 넣으면 안 맞는다. mapping network가 그 차이를 흡수해 이미지 모델이 비디오 프레임을 처리하게 한다.

### 03_p10 (p.10) - 학습 구성

`![학습 구성: 슬라이드 p.10](figures/03_p10.png)`

학습되는 부분은 temporal layer, mapping network뿐이며 손실은 노이즈 예측(denoising) 손실과 이미지 모델 출력에 가깝게 하는 정규화 손실이다. 수식은 작게 보여 일부 확인 불가.

### 03_p11 (p.11) - 보조 손실 1

`![보조 손실 1: 슬라이드 p.11](figures/03_p11.png)`

인접 프레임은 비슷해야 하므로 인접 프레임 간 attention map의 차이를 패널티로 준다. 깜빡임(flicker)을 줄이는 목적이다.

### 03_p12 (p.12) - 보조 손실 2

`![보조 손실 2: 슬라이드 p.12](figures/03_p12.png)`

한 비디오의 프레임들은 의미가 같다는 가정을 contrastive 학습으로 넣어 프레임 간 의미 일관성을 높인다.

### 03_p13 (p.13) - 프레임별 조건

`![프레임별 조건: 슬라이드 p.13](figures/03_p13.png)`

모든 프레임에 같은 프롬프트를 쓰는 대신 프레임별로 조금씩 다른 텍스트 토큰을 생성해 움직임/변화를 반영한다.

### 03_p16 (p.16) - Inflation의 한계

`![Inflation의 한계: 슬라이드 p.16](figures/03_p16.png)`

시간 attention을 같은 위치에만 걸면 대각선으로 움직이는 물체를 추적할 수 없다. 그래서 최신 모델은 3D attention과 시간까지 압축하는 3D VAE로 간다.

### 03_p19 (p.19) - 비디오 네이티브 설계: Latent

`![비디오 네이티브 설계: Latent: 슬라이드 p.19](figures/03_p19.png)`

픽셀 비디오는 토큰이 너무 많으므로 VAE로 시공간을 함께 줄여 토큰 수를 줄인다. 인과적(causal) VAE는 미래를 안 봐서 스트리밍에도 쓸 수 있다.

### 03_p20 (p.20) - 비디오 네이티브 설계: Architecture

`![비디오 네이티브 설계: Architecture: 슬라이드 p.20](figures/03_p20.png)`

latent를 패치로 잘라 토큰화하고 Transformer 블록에 넣는다. AdaLN은 시간 t를, attention은 텍스트와 전체 시공간 토큰을 섞는다. 출력은 같은 모양의 속도(velocity)이다. Flash attention으로 비싼 full 3D attention을 감당한다.

### 03_p21 (p.21) - 비디오 네이티브 설계: Conditioning

`![비디오 네이티브 설계: Conditioning: 슬라이드 p.21](figures/03_p21.png)`

조건(텍스트 등)을 넣는 두 방식이다. cross-attention은 별도 레이어에서 조건을 읽고, in-context는 조건 토큰을 시퀀스에 이어붙여 self-attention이 한꺼번에 처리한다.

### 03_p25 (p.25) - 조건 종류 큰 그림

`![조건 종류 큰 그림: 슬라이드 p.25](figures/03_p25.png)`

어떤 정보를 언제 주느냐로 조건을 분류한 지도이다. 오른쪽 아래 action은 프레임마다 실시간으로 들어오는 closed loop 조건이다.

### 03_p28 (p.28) - 이미지 조건

`![이미지 조건: 슬라이드 p.28](figures/03_p28.png)`

첫 프레임을 주면 생성이 예측이 되고, 첫/마지막을 주면 보간이 된다. 3D VAE가 이미 이미지를 인코딩하므로 추가가 쉽다.

### 03_p31 (p.31) - 움직임 조건 동기

`![움직임 조건 동기: 슬라이드 p.31](figures/03_p31.png)`

텍스트로는 '얼마나 빨리, 어떤 경로로'를 정할 수 없다. 그래서 궤적 같은 명시적 모션 조건이 필요하다.

### 03_p32 (p.32) - 구조 조건

`![구조 조건: 슬라이드 p.32](figures/03_p32.png)`

프레임마다 skeleton/depth 같은 구조 신호를 주면 그 구조를 따라 비디오가 생성된다. 프레임 단위로 정렬되어 모션이 '전달'될 뿐 '반전/수정'되지는 않는다.

### 03_p33 (p.33) - 궤적 조건

`![궤적 조건: 슬라이드 p.33](figures/03_p33.png)`

점들의 이동 경로(track)를 조건으로 주는 구조를 그린 틀이다. 핵심 설계 질문은 궤적을 텐서로 어떻게 표현하고 모델에 어떻게 넣느냐이다.

### 03_p35 (p.35) - 궤적 인코딩

`![궤적 인코딩: 슬라이드 p.35](figures/03_p35.png)`

점 궤적을 시간에 따라 이미지 격자에 찍어 조건 텐서로 만든다. 이렇게 하면 기존 비디오 latent와 같은 격자 형태라 네트워크에 쉽게 넣을 수 있다.

### 03_p36 (p.36) - 궤적 주입 (ControlNet)

`![궤적 주입 (ControlNet): 슬라이드 p.36](figures/03_p36.png)`

원 모델을 건드리지 않고 복사본 가지(branch)로 조건을 처리해 중간 feature에 더한다. 안정적이지만 보조 모델이 추가로 필요하다.

### 03_p38 (p.38) - 궤적 주입 (concat)

`![궤적 주입 (concat): 슬라이드 p.38](figures/03_p38.png)`

첫 프레임의 특징을 궤적을 따라 각 프레임 위치에 복사해 latent에 붙인다. 별도 ControlNet 없이 DiT 블록만 미세조정하면 되어 간단하다. 세부 도식은 일부 확인 불가.

### 03_p39 (p.39) - Wan-Move 학습

`![Wan-Move 학습: 슬라이드 p.39](figures/03_p39.png)`

조건이 들어간 DiT 전체(블록)를 미세조정해 궤적 지시를 따르게 한다. 파이프라인 세부는 작아 확인 불가.

### 03_p41 (p.41) - 카메라 조건

`![카메라 조건: 슬라이드 p.41](figures/03_p41.png)`

카메라의 위치/방향을 광선(ray) 형태로 인코딩해 픽셀마다 시점 정보를 준다. 3D 일관된 시점 이동 비디오를 만들기 위함이다.

### 03_p46 (p.46) - Action / 상호작용

`![Action / 상호작용: 슬라이드 p.46](figures/03_p46.png)`

closed loop에서는 조건이 직전 프레임에 의존해 사용자가 개입할 수 있다. 이것이 비디오 모델이 world model(게임 엔진처럼)으로 넘어가는 지점이다.


## 덱 04 genception (GenCeption.pdf, 26p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 04_p07.png | p.7 | Veo 3 zero-shot: 입력 첫 프레임 + 텍스트 태스크 지시 -> Veo 3 -> 8초 비디오(출력=답) | Video models zero-shot learner |
| 04_p08.png | p.8 | Hierarchy of Visual Capabilities: Perception -> Modeling -> Manipulation -> Reasoning 사다리와 샘플 이미지 | 능력 계층 |
| 04_p12.png | p.12 | Chain-of-Frames: LLM의 CoT 비교 도식 + 미로 풀이 프레임들 + 정확도 그래프 | Reasoning |
| 04_p13.png | p.13 | Veo 3 zero-shot 능력 막대그래프(task별 성공률)와 Perception->Modeling->Manipulation->Reasoning 단계 | Veo 3 평가 |
| 04_p15.png | p.15 | VisionBanana(전 논문): 이미지 생성기를 파인튜닝해 unified model + unified loss로 여러 vision task, 오른쪽 레이더 차트 | GenCeption 이전 연구 |
| 04_p16.png | p.16 | Diffusion -> Feed-Forward Perception: Video DiT를 fine-tuning해 한 번의 forward로 depth/normal/segmentation 등을 내는 single-pass perceiver | GenCeption 구조 |
| 04_p17.png | p.17 | Task customization: Video DiT 입력 RGB 비디오 + learnable task token, Dense task는 RGB로, Sparse task(keypoint, camera pose)는 토큰 + 작은 MLP decoder | Task 맞춤 |
| 04_p19.png | p.19 | Post-training 파이프라인: Video generation pre-training -> 합성 데이터(blender, 7500 비디오)로 multi-task post-training -> Specialized vs Unified 비교 도식 | 학습 레시피 |
| 04_p20.png | p.20 | SOTA generalist 성능: 레이더 차트와 data efficiency 그래프(적은 학습 프레임으로도 성능) | 결과 |
| 04_p21.png | p.21 | Video generation backbone 비교 표: Ours(WAN, VideoMAE V2 등) depth 지표 | 백본 비교 |
| 04_p23.png | p.23 | Joint training 결과 표: depth, camera pose, foreground segmentation, 3D keypoint별 specialist vs generalist 성능 변화 | Joint training 효과 |

### 04_p07 (p.7) - Video models zero-shot learner

`![Video models zero-shot learner: 슬라이드 p.7](figures/04_p07.png)`

비디오 모델 하나(frozen)에 이미지와 지시문만 프롬프트로 주면 파인튜닝 없이 분할/엣지 같은 태스크를 비디오 생성 결과로 푼다. NLP의 'LLM 프롬프팅'과 같은 아이디어를 시각에 적용한 것이다.

### 04_p08 (p.8) - 능력 계층

`![능력 계층: 슬라이드 p.8](figures/04_p08.png)`

시각 능력을 인지-모델링-조작-추론 순의 계층으로 분류했다. 위로 갈수록 시공간에 걸친 연속 추론이 필요하다.

### 04_p12 (p.12) - Reasoning

`![Reasoning: 슬라이드 p.12](figures/04_p12.png)`

비디오 모델이 프레임을 순차 생성하면서 경로를 그려가는 것이 'chain-of-frames' 추론이다. 미로 같은 task에서 이미지 모델보다 낫다고 보고된다.

### 04_p13 (p.13) - Veo 3 평가

`![Veo 3 평가: 슬라이드 p.13](figures/04_p13.png)`

하나의 frozen 모델로 매우 많은 task를 푸는 성공률 분포이다. 단, 어떤 프레임이 최종 답인지 모호하고 mask/depth를 직접 출력 못해 전용 모델을 대체하진 못한다.

### 04_p15 (p.15) - GenCeption 이전 연구

`![GenCeption 이전 연구: 슬라이드 p.15](figures/04_p15.png)`

이미지 생성 모델을 하나의 범용 모델로 다양한 task에 맞게 미세조정한 선행 연구이다. 레이더 차트의 세부 수치는 확인 불가.

### 04_p16 (p.16) - GenCeption 구조

`![GenCeption 구조: 슬라이드 p.16](figures/04_p16.png)`

확산처럼 여러 번 denoise하지 않고 t=0에서 한 번의 forward pass로 결과를 낸다. 비디오 DiT의 시공간 prior를 재사용하는 구조이다.

### 04_p17 (p.17) - Task 맞춤

`![Task 맞춤: 슬라이드 p.17](figures/04_p17.png)`

같은 구조와 손실로 task마다 입력 표현만 바꾼다. Dense 출력은 비디오 프레임으로, Sparse는 토큰에서 MLP로 디코딩한다. 완전한 head-free는 아니다.

### 04_p19 (p.19) - 학습 레시피

`![학습 레시피: 슬라이드 p.19](figures/04_p19.png)`

사전학습된 비디오 생성 모델을 합성 라벨 데이터로 통합 미세조정한다. 합성 데이터는 RGB/depth/normal/mask/pose를 정확히 제공한다.

### 04_p20 (p.20) - 결과

`![결과: 슬라이드 p.20](figures/04_p20.png)`

하나의 모델이 전문 모델과 견줄 만한 성능을 내며, 적은 데이터로도 학습된다는 근거이다. 정확한 수치는 작아서 확인 불가.

### 04_p21 (p.21) - 백본 비교

`![백본 비교: 슬라이드 p.21](figures/04_p21.png)`

같은 task에서 Wan2.1 백본이 V-JEPA, VideoMAE보다 depth 오차가 낮다는 표이다. 생성용 사전학습이 좋은 시공간 prior를 준다는 근거이다.

### 04_p23 (p.23) - Joint training 효과

`![Joint training 효과: 슬라이드 p.23](figures/04_p23.png)`

task를 합쳐 학습하면 segmentation은 좋아지지만 depth/camera pose/3D keypoint는 하락한다. 즉 통합이 항상 이득은 아니다.


## 덱 05 world models (world models.pdf, 34p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 05_p11.png | p.11 | Action 조건: GameNGen, Genie 2, DIAMOND, Cosmos 3 -- action을 모달리티로 (페인트 롤러 영상과 화살표 입력, model, 프레임 시퀀스) | Action-conditioned 비디오 |
| 05_p13.png | p.13 | Interactivity 세 요건: Causal, Real-time(약 16fps), Unbounded length; bidirectional attention은 셋 다 위배 | 상호작용 요건 |
| 05_p14.png | p.14 | Autoregressive 이미지 생성: 빈 캔버스 -> 위에서부터 조각씩 채워 완성 (4단계 화살표) | AR 생성 개념 |
| 05_p15.png | p.15 | Autoregressive 비디오 생성: 페인트 롤러 영상이 프레임 순서대로 이어서 생성되는 예 (2x2 시퀀스) | AR 비디오 |
| 05_p16.png | p.16 | Causal attention 행렬: 단어 토큰 x 토큰 attention weight 표, 미래 토큰은 masked-out | Causal attention |
| 05_p17.png | p.17 | Forcing: 'Training condition != sampling condition' -- action 입력 model, p(x1)p(x2/x1)p(x3/x2,x1), Causal DiT가 ground truth 프레임(빨강)을 컨디션으로 받음 | Forcing 문제 |
| 05_p23.png | p.23 | Cosmos 3 'One model': 하나의 omniscient world model이 언어/이미지/비디오/오디오/액션 입력을 받아 VLM, 이미지/오디오 생성, policy, dynamics 등 여러 용도로 동작 | Cosmos 3 개요 |
| 05_p25.png | p.25 | Cosmos 3 아키텍처: Reasoner(Vision/Language/Audio encoder, Layer Norm, Causal self-attn, MLP)와 Generator(Diffusion; Layer Norm, Shared Multimodal Attention, MLP, Action/Audio/Video encoders)가 attention을 공유, xL 반복 | Cosmos 3 구조 |
| 05_p27.png | p.27 | Cosmos 3 사용: Pre-/Mid-training 후 Post-training -> Synthetic data generation(T2I, I2V), Task-specific specialization(Policy), Training environment | 활용 |
| 05_p32.png | p.32 | Method(world model 구성 도식): 여러 블록이 이어진 루프와 3D 장면 그림 | 세계 모델 방법 |

### 05_p11 (p.11) - Action-conditioned 비디오

`![Action-conditioned 비디오: 슬라이드 p.11](figures/05_p11.png)`

키 입력(action)을 모델 입력에 넣어 다음 프레임들을 생성한다. 이것이 비디오 모델을 '조작 가능한 world model'로 만드는 첫 단계이다.

### 05_p13 (p.13) - 상호작용 요건

`![상호작용 요건: 슬라이드 p.13](figures/05_p13.png)`

양방향 어텐션 비디오 확산은 미래 프레임을 보고 전체를 한 번에 만들어 실시간 상호작용이 불가능하다. 그래서 causal + AR 방식(Forcing 계열)이 필요하다.

### 05_p14 (p.14) - AR 생성 개념

`![AR 생성 개념: 슬라이드 p.14](figures/05_p14.png)`

이미지/비디오를 한 조각씩 앞의 결과에 조건부로 이어 생성한다. 비디오에서는 조각 = 프레임(또는 프레임 묶음)이다.

### 05_p15 (p.15) - AR 비디오

`![AR 비디오: 슬라이드 p.15](figures/05_p15.png)`

앞 프레임이 다음 프레임의 조건이므로 사용자가 중간에 개입할 수 있다. 대신 오류가 누적될 수 있다.

### 05_p16 (p.16) - Causal attention

`![Causal attention: 슬라이드 p.16](figures/05_p16.png)`

각 토큰은 자기와 과거만 볼 수 있도록 상삼각을 마스킹한다. 비디오에서도 프레임 t가 t+1을 보지 못하게 같은 방식이 쓰인다.

### 05_p17 (p.17) - Forcing 문제

`![Forcing 문제: 슬라이드 p.17](figures/05_p17.png)`

학습 때는 정답 프레임을 조건으로 쓰는데 추론 땐 자기가 생성한 프레임을 조건으로 써서 분포가 어긋난다. 이를 줄이는 방법이 Teacher/Diffusion/Self forcing이다.

### 05_p23 (p.23) - Cosmos 3 개요

`![Cosmos 3 개요: 슬라이드 p.23](figures/05_p23.png)`

언어, 이미지, 비디오, 오디오, 액션을 한 모델이 다루는 일반 백본이다. 세부 박스의 글씨는 작아 확인 불가.

### 05_p25 (p.25) - Cosmos 3 구조

`![Cosmos 3 구조: 슬라이드 p.25](figures/05_p25.png)`

이해 쪽(Reasoner)은 causal attention으로 텍스트를 추론하고, 생성 쪽(Generator)은 full attention으로 확산을 수행하며 둘이 어텐션을 공유한다. 그림 속 세부 블록 라벨은 작아 일부 확인 불가.

### 05_p27 (p.27) - 활용

`![활용: 슬라이드 p.27](figures/05_p27.png)`

사전학습 모델을 합성 데이터 생성, 정책 학습, 상호작용 환경으로 분기해 활용한다는 그림이다.

### 05_p32 (p.32) - 세계 모델 방법

`![세계 모델 방법: 슬라이드 p.32](figures/05_p32.png)`

관찰된 세계와 카메라/상태 표현을 거쳐 투영해 보는 파이프라인으로 보인다. 박스 글씨가 작아 세부 확인 불가.


## 덱 06 world models for RL (world models for RL.pdf, 25p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 06_p09.png | p.9 | Agent Model = V+M+C: 각 시간 프레임 -> Vision(V) -> z -> Memory(M, RNN) -> h -> Controller(C) -> action | World Models(Ha&Schmidhuber) 전체 구조 |
| 06_p10.png | p.10 | Vision Model: 원본 프레임 -> Encoder -> z (compact) -> Decoder -> 재구성 프레임 | V 모델(VAE) |
| 06_p12.png | p.12 | Memory Model: z_t, a_t -> RNN(h_t) -> Mixture Density Network(MDN) -> z_{t+1} 확률분포, past->future 예측 | M 모델 (MDN-RNN) |
| 06_p15.png | p.15 | Controller = policy: a_t = W_c [z_t h_t] + b_c (단일 선형 층), 작은 컨트롤러 | C 모델 |
| 06_p16.png | p.16 | Putting Everything Together: observation -> VAE(V, 큰 loss) -> z -> MDN-RNN(M)+C(sparse loss) -> action, 파라미터 표(VAE 4.3M, MDN-RNN 422K, Controller 867) | 전체 학습 구성 |
| 06_p18.png | p.18 | 성능 표(CarRacing 평균점수): DQN 343, A3C 591/652, V만 632, V+hidden layer 788, Full World Model(z and h) 906 | V+M 필요성 |
| 06_p19.png | p.19 | Dreaming: 카페 줄 서기 비유 -- 사람 N명이 줄서면 N분 후 내 차례 (world model이 미래를 상상) | Dreaming 개념 |
| 06_p22.png | p.22 | Cheating: 환경 observation 대신 world model의 예측(VAE -> z -> MDN-RNN -> C -> action)만으로 루프; 'wrong observation' 표시 | 모델 악용 문제 |
| 06_p23.png | p.23 | higher temperature for nightmare: MDN-RNN의 temperature tau를 높여 더 불확실한 상상 생성 | 온도 조절 |

### 06_p09 (p.9) - World Models(Ha&Schmidhuber) 전체 구조

`![World Models(Ha&Schmidhuber) 전체 구조: 슬라이드 p.9](figures/06_p09.png)`

V는 이미지를 작은 z로 압축, M은 z와 action으로 미래를 예측하며 기억(h)을 유지, C는 z와 h로 행동을 정한다. 가장 단순한 형태의 world model + 정책 구성이다.

### 06_p10 (p.10) - V 모델(VAE)

`![V 모델(VAE): 슬라이드 p.10](figures/06_p10.png)`

VAE로 복원 가능한 압축 표현 z를 학습한다. 정책이 입력을 작은 벡터로 받아 쉽게 학습할 수 있게 한다.

### 06_p12 (p.12) - M 모델 (MDN-RNN)

`![M 모델 (MDN-RNN): 슬라이드 p.12](figures/06_p12.png)`

RNN이 과거를 요약(h)하고 MDN이 다음 z의 여러 가능성을 혼합 가우시안으로 출력한다. 미래가 불확실(확률적)하므로 단일 값 대신 분포를 예측한다.

### 06_p15 (p.15) - C 모델

`![C 모델: 슬라이드 p.15](figures/06_p15.png)`

V와 M이 이미 좋은 표현을 만들어 주므로 컨트롤러는 선형층 하나로 충분하다. 파라미터가 867개로 적어 진화 전략으로 학습한다.

### 06_p16 (p.16) - 전체 학습 구성

`![전체 학습 구성: 슬라이드 p.16](figures/06_p16.png)`

큰 모델(V, M)은 풍부한 자기지도(rich loss)로, 작은 C는 희소한 보상(sparse loss)으로 학습한다. 역할 분리가 핵심이다.

### 06_p18 (p.18) - V+M 필요성

`![V+M 필요성: 슬라이드 p.18](figures/06_p18.png)`

미래 예측 정보(h)를 같이 쓸 때 점수가 가장 높다. 즉 'V만으로는 부족하고 예측(M)이 중요하다'는 근거이다.

### 06_p19 (p.19) - Dreaming 개념

`![Dreaming 개념: 슬라이드 p.19](figures/06_p19.png)`

world model이 미래를 예측하면 실제 환경 없이도 머릿속(상상)에서 정책을 학습할 수 있다. 그림은 이를 줄서기 비유로 설명한다.

### 06_p22 (p.22) - 모델 악용 문제

`![모델 악용 문제: 슬라이드 p.22](figures/06_p22.png)`

정책이 world model의 오류를 이용해 가짜 보상을 얻을 수 있다. 상상 속에서만 학습하면 실제와 어긋나는 위험이 생긴다.

### 06_p23 (p.23) - 온도 조절

`![온도 조절: 슬라이드 p.23](figures/06_p23.png)`

MDN 샘플링 온도를 올리면 world model이 더 어려운 시나리오를 만들어 정책이 견고해진다. 그림은 tau가 MDN에 적용되는 위치를 보여준다.


## 덱 07 forcing (forcing.pdf, 38p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 07_p06.png | p.6 | Training condition != sampling condition: 왼쪽 DiT 비디오 모델(액션 입력), 오른쪽 AR 생성 프레임들 | Forcing 문제 제기 |
| 07_p09.png | p.9 | Autoregressive LM의 causal attention 행렬: RNN-like 동작(토큰 순차 입력, attention weight 표, 미래 masked) | Causal attention 복습 |
| 07_p10.png | p.10 | Teacher forcing(RNN): With/Without Teacher Forcing -- 정답 토큰 vs 모델이 낸 토큰을 다음 입력으로 넣음 | Teacher forcing 정의 |
| 07_p11.png | p.11 | Teacher forcing(비디오): Causal DiT가 clean ground-truth 프레임(빨강 테두리)을 조건으로 다음 프레임(초록=생성)을 예측; p(x1)p(x2/x1)p(x3/x1,x2) | Teacher forcing(비디오) |
| 07_p12.png | p.12 | Diffusion forcing: 이전 프레임들에 프레임마다 다른 noise level(t_i)을 섞은 noisy ground truth를 조건으로 | Diffusion forcing |
| 07_p13.png | p.13 | Teacher forcing vs Diffusion forcing 비교: 전자는 timestep이 모든 프레임 공유, 후자는 프레임마다 독립 샘플 | 두 방식 비교 |
| 07_p14.png | p.14 | Conceptual figure: Diffusion Forcing / Teacher Forcing / Full-Sequence Diffusion 학습과 샘플링 다이어그램(노이즈 마스킹 격자) | 개념 비교도 |
| 07_p15.png | p.15 | Pitfalls: frame-wise denoising loss -> exposure bias(오류 누적), Teacher/Diffusion forcing 모두 조건이 정답 프레임 | 한계 정리 |
| 07_p17.png | p.17 | Self-Forcing: 학습 중 자기가 생성한 출력을 조건으로 사용 + Rolling KV cache; 17FPS, sub-second latency | Self forcing 요약 |
| 07_p18.png | p.18 | Self-rollout 후학습: (a) Teacher Forcing, (b) Diffusion Forcing, (c) Self Forcing(ours) -- 세 방식의 조건 프레임(빨강=ground truth, 초록=생성) | 세 방식 비교 |
| 07_p19.png | p.19 | KV caching(추론): 이전 토큰의 K,V 재사용, attention 행렬에서 새 토큰만 새로 계산 | KV cache 개념 |
| 07_p21.png | p.21 | 학습 중 KV caching: attention mask 구성 (a) Teacher/Diffusion forcing mask, (c) Self Forcing AR 추론과 동일 mask | 학습용 KV cache |
| 07_p22.png | p.22 | Holistic distribution matching: 전체 비디오 시퀀스 분포를 데이터 분포에 맞추는 손실 vs frame-wise denoising loss | Self forcing 손실 |
| 07_p23.png | p.23 | Rolling KV Cache 장편 생성: (a) Bidirectional sliding window O(L^2+TL) vs (b) Causal sliding window with KV recomputation vs (c) Rolling KV cache O(TL) | 장편 생성 |
| 07_p25.png | p.25 | Rolling KV Cache 강조: Teacher/Diffusion forcing은 겹치는 프레임의 KV 재계산 필요(빨강 표시) | KV 재계산 문제 |
| 07_p28.png | p.28 | Quantitative comparison 표 (VBench): Diffusion/Chunk/Autoregressive 모델의 해상도, throughput(FPS), latency, total/quality/semantic score | 정량 비교 |
| 07_p30.png | p.30 | Qualitative comparison: Wan2.1, SkyReels-V2, CausVid, Ours 의 시간별 프레임, 'x150 slow' 표시 | 정성 비교 |
| 07_p31.png | p.31 | 정성 비교 확대: 같은 모델들 비교 격자 | 정성 비교 |

### 07_p06 (p.6) - Forcing 문제 제기

`![Forcing 문제 제기: 슬라이드 p.6](figures/07_p06.png)`

DiT는 전체 프레임을 한 번에 denoise하지만 AR 생성은 프레임을 순차로 이어간다. 학습 설정과 추론 설정이 달라 문제가 생긴다.

### 07_p09 (p.9) - Causal attention 복습

`![Causal attention 복습: 슬라이드 p.9](figures/07_p09.png)`

LLM은 각 토큰이 앞 토큰만 보도록 상삼각을 마스킹한다. 비디오에서도 같은 causal mask를 프레임 단위로 쓰려는 것이 목표이다.

### 07_p10 (p.10) - Teacher forcing 정의

`![Teacher forcing 정의: 슬라이드 p.10](figures/07_p10.png)`

학습 때 다음 입력으로 모델 출력 대신 정답을 넣으면 학습이 빠르고 안정적이다. 하지만 추론에서는 정답이 없어 불일치가 생긴다.

### 07_p11 (p.11) - Teacher forcing(비디오)

`![Teacher forcing(비디오): 슬라이드 p.11](figures/07_p11.png)`

이전 프레임은 정답(깨끗한) 프레임을 넣고 각 프레임을 denoise하도록 학습한다. 추론 시에는 모델 자신의 (오차 있는) 프레임이 들어가 분포가 어긋난다.

### 07_p12 (p.12) - Diffusion forcing

`![Diffusion forcing: 슬라이드 p.12](figures/07_p12.png)`

프레임별로 서로 다른 크기의 노이즈를 줘 불완전한 조건에 견디도록 학습한다. 아랫첨자 t가 프레임별 timestep을 뜻한다.

### 07_p13 (p.13) - 두 방식 비교

`![두 방식 비교: 슬라이드 p.13](figures/07_p13.png)`

핵심 차이는 프레임별 noise level이 같은지(shared) 독립인지(sampled independently)이다.

### 07_p14 (p.14) - 개념 비교도

`![개념 비교도: 슬라이드 p.14](figures/07_p14.png)`

시간 축에 따라 노이즈를 마스킹으로 보는 통일된 관점의 도식이다. 세부 격자 의미는 글씨가 작아 일부 확인 불가.

### 07_p15 (p.15) - 한계 정리

`![한계 정리: 슬라이드 p.15](figures/07_p15.png)`

두 방식 모두 학습 때 조건이 정답이라 추론 시 자기 출력으로 인한 오류가 누적(exposure bias)된다.

### 07_p17 (p.17) - Self forcing 요약

`![Self forcing 요약: 슬라이드 p.17](figures/07_p17.png)`

학습 때도 추론처럼 직접 생성한 프레임을 이어 쓰면 불일치가 사라진다. KV cache를 굴리며(rolling) 실시간 생성을 달성한다.

### 07_p18 (p.18) - 세 방식 비교

`![세 방식 비교: 슬라이드 p.18](figures/07_p18.png)`

Self forcing에서는 조건 프레임이 전부 모델 생성물(초록)이다. 학습 분포와 추론 분포가 같아지는 것이 핵심이다.

### 07_p19 (p.19) - KV cache 개념

`![KV cache 개념: 슬라이드 p.19](figures/07_p19.png)`

이미 계산한 key/value를 저장해 두면 새 토큰만 계산하면 된다. 이전 단계의 반복 계산을 없애 추론을 빠르게 한다.

### 07_p21 (p.21) - 학습용 KV cache

`![학습용 KV cache: 슬라이드 p.21](figures/07_p21.png)`

Self forcing은 학습에서도 KV cache 형태의 mask를 사용해 추론과 같은 인과 구조를 유지한다.

### 07_p22 (p.22) - Self forcing 손실

`![Self forcing 손실: 슬라이드 p.22](figures/07_p22.png)`

프레임 단위 손실 대신 완성된 전체 비디오의 분포를 직접 맞춘다(DMD 등). 오류 누적을 잡는 데 유리하다.

### 07_p23 (p.23) - 장편 생성

`![장편 생성: 슬라이드 p.23](figures/07_p23.png)`

윈도우를 밀 때 겹치는 프레임의 KV를 다시 계산하면 비싸다. Rolling KV cache는 계산을 재사용해 O(TL)로 줄인다.

### 07_p25 (p.25) - KV 재계산 문제

`![KV 재계산 문제: 슬라이드 p.25](figures/07_p25.png)`

기존 학습 방식은 윈도우가 이동할 때마다 재계산이 필요함을 빨간 박스로 강조한다.

### 07_p28 (p.28) - 정량 비교

`![정량 비교: 슬라이드 p.28](figures/07_p28.png)`

Self Forcing이 비슷한 품질에서 훨씬 빠른 FPS와 낮은 latency를 보인다. 개별 수치는 작은 글씨로 확인 불가.

### 07_p30 (p.30) - 정성 비교

`![정성 비교: 슬라이드 p.30](figures/07_p30.png)`

같은 프롬프트에서 시각 품질이 Wan2.1과 비슷하면서 훨씬 빠르다는 정성 결과이다.

### 07_p31 (p.31) - 정성 비교

`![정성 비교: 슬라이드 p.31](figures/07_p31.png)`

위 비교와 같은 프롬프트의 다른 샘플이다.


## 덱 08 physical ai (physical ai.pdf, 37p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 08_p06.png | p.6 | Video model == policy?: 텍스트 조건 비디오 생성(UniPi) -> Temporal Super Resolution -> Inverse Dynamics -> 로봇 액션 | UniPi 개요 |
| 08_p09.png | p.9 | Video generation(UniPi): 첫 프레임 + 텍스트 -> Tiling(공간 연결) -> Video Diffusion, 첫 프레임 consistency, 미래 전체 계획 생성 | UniPi 비디오 생성 |
| 08_p10.png | p.10 | Video generation 2: Coarse-to-fine planning -- Video diffusion이 거친 계획 -> Temporal Super Resolution이 프레임 수 증가 | UniPi 계층적 계획 |
| 08_p12.png | p.12 | Action adaptation: H frames -> 작은 Inverse Dynamics 모델(Task별 소형 모델) -> 로봇 액션 | UniPi 액션 추출 |
| 08_p13.png | p.13 | Evaluation 표: Seen/Novel x Place/Relation 성공률 (UniPi(Ours) 59.1/53.2/60.1/46.1 등) | UniPi 결과 |
| 08_p15.png | p.15 | Combinatorial generalization: 보지 않은 목표 조합 입력 프레임과 합성 비디오 계획 | 조합 일반화 |
| 08_p16.png | p.16 | 조합 일반화 막대그래프: Seen/Novel Place/Relation 성공률(여러 방법 vs UniPi) | 결과 비교 |
| 08_p17.png | p.17 | Real world transfer: 인터넷 비디오 사전학습으로 실제 로봇 장면에서 계획 비디오 생성 | 실세계 전이 |
| 08_p18.png | p.18 | Pre-trained video model helps: Input Frame / Scratch / Pretrained 비교 | 사전학습 효과 |
| 08_p22.png | p.22 | Inverse dynamics: GT action-video 쌍 필요(텍스트 조건 비디오 생성 -> Inverse Dynamics -> 로봇 액션) | 역동역학 학습 |
| 08_p27.png | p.27 | PhysWorld Overview: 이미지+태스크 프롬프트 -> 비디오 생성 -> Physical World Modeling(4D point cloud, textured mesh, physical scene reconstruction) -> 시뮬레이터 RL -> 실제 로봇 manipulation | PhysWorld 개요 |
| 08_p28.png | p.28 | Generate a simulation environment: 비디오 -> 4D point cloud 재구성 -> mesh -> 물리 장면 재구성 | 시뮬 환경 생성 |
| 08_p31.png | p.31 | Simulation environment: Physical properties(VLM으로 질량 추정), Gravity alignment, Collision optimization 3단계 | 물리 속성 부여 |
| 08_p33.png | p.33 | Reward 식: 물체 추적 보상 + grasp 보상(엔드이펙터-물체 거리 패널티), 수식과 생성 비디오 | 보상 설계 |
| 08_p34.png | p.34 | Video generator should be better: 사용 가능한 비디오 비율(Veo3 70%, Tesseract 36%, CogVideoX 4%, Cosmos-2B 2%) | 비디오 모델 품질 |

### 08_p06 (p.6) - UniPi 개요

`![UniPi 개요: 슬라이드 p.6](figures/08_p06.png)`

생성된 비디오에서 액션만 뽑아내면 비디오 모델이 곧 정책이다. 비디오가 상태이므로 보상 함수나 환경별 동역학 모델이 필요 없다.

### 08_p09 (p.9) - UniPi 비디오 생성

`![UniPi 비디오 생성: 슬라이드 p.9](figures/08_p09.png)`

첫 프레임을 타일처럼 이어붙여 모든 프레임에서 시작 장면을 일관되게 유지한다. 텍스트 목표를 이행하는 미래 프레임 계획을 생성한다.

### 08_p10 (p.10) - UniPi 계층적 계획

`![UniPi 계층적 계획: 슬라이드 p.10](figures/08_p10.png)`

먼저 드문 키프레임으로 큰 계획을 세운 뒤 중간 프레임을 채워 세밀화한다. 계산량을 줄이는 계층적 접근이다.

### 08_p12 (p.12) - UniPi 액션 추출

`![UniPi 액션 추출: 슬라이드 p.12](figures/08_p12.png)`

인접 프레임 쌍에서 '어떤 액션을 하면 이 변화가 일어나나'를 맞히는 작은 모델이다. 소규모 로봇 데이터만으로 학습하면 된다.

### 08_p13 (p.13) - UniPi 결과

`![UniPi 결과: 슬라이드 p.13](figures/08_p13.png)`

UniPi는 본 적 없는 목표 조합(Novel)에서도 성능이 높아 조합 일반화를 보인다.

### 08_p15 (p.15) - 조합 일반화

`![조합 일반화: 슬라이드 p.15](figures/08_p15.png)`

언어의 조합 구조 덕에 새 목표 조합에도 그럴싸한 계획 비디오를 생성한다.

### 08_p16 (p.16) - 결과 비교

`![결과 비교: 슬라이드 p.16](figures/08_p16.png)`

UniPi가 Novel 항목에서도 크게 앞선다.

### 08_p17 (p.17) - 실세계 전이

`![실세계 전이: 슬라이드 p.17](figures/08_p17.png)`

시뮬레이션이 아닌 실제 장면에서도 사전학습된 비디오 모델 덕에 전이가 가능하다.

### 08_p18 (p.18) - 사전학습 효과

`![사전학습 효과: 슬라이드 p.18](figures/08_p18.png)`

처음부터 학습한 모델보다 사전학습된 비디오 모델의 생성 품질이 훨씬 좋다.

### 08_p22 (p.22) - 역동역학 학습

`![역동역학 학습: 슬라이드 p.22](figures/08_p22.png)`

action 라벨이 있는 영상 쌍으로 학습해야 한다는 점을 강조한다. 라벨이 있는 로봇 데이터는 적다는 한계가 있다.

### 08_p27 (p.27) - PhysWorld 개요

`![PhysWorld 개요: 슬라이드 p.27](figures/08_p27.png)`

생성된 비디오를 3D 시뮬레이션 환경으로 재구성한 뒤 그 안에서 RL로 정책을 학습해 실제 로봇에 배포한다. 비디오가 환경의 설계도 역할을 한다.

### 08_p28 (p.28) - 시뮬 환경 생성

`![시뮬 환경 생성: 슬라이드 p.28](figures/08_p28.png)`

생성 비디오에서 깊이/포인트 클라우드를 복원해 물체 mesh와 장면을 만든다.

### 08_p31 (p.31) - 물리 속성 부여

`![물리 속성 부여: 슬라이드 p.31](figures/08_p31.png)`

재구성된 장면에 질량, 중력 방향, 충돌(침투) 보정을 더해 물리 시뮬레이션이 되게 한다.

### 08_p33 (p.33) - 보상 설계

`![보상 설계: 슬라이드 p.33](figures/08_p33.png)`

생성 비디오에서 얻은 물체 궤적을 목표로 삼아 보상 함수를 자동으로 만든다. 수식의 세부 기호는 작아 확인 불가.

### 08_p34 (p.34) - 비디오 모델 품질

`![비디오 모델 품질: 슬라이드 p.34](figures/08_p34.png)`

물체 포즈가 믿을 만한 '사용 가능한 비디오' 비율이 모델마다 크게 다르며 더 좋은 생성기가 필요하다는 점을 보여준다.


## 덱 09 audio-video (audio-video.pdf, 43p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 09_p05.png | p.5 | Syncphony 개요: 이전 latent + noisy latent -> Diffusion Transformer, Audio Encoder->Audio Projector->Audio Cross-attention(RoPE), Joint Self-attention, FFN | Syncphony 구조 |
| 09_p07.png | p.7 | Motion-aware Loss 동기: 오디오 파형과 볼링/나무 타격 프레임 시각화(움직임은 공간-시간적으로 국소적) | Motion-aware loss 동기 |
| 09_p08.png | p.8 | Motion-aware Loss 식: 인접 GT 프레임 latent 차이 = motion, 프레임별 손실을 motion 크기로 재가중 | Motion-aware loss |
| 09_p09.png | p.9 | Audio Sync Guidance: Full model vs off-sync model(오디오 layer를 skip)의 차이로 guidance | Audio sync guidance |
| 09_p17.png | p.17 | Classifier guidance: 노이즈 이미지 x_t를 분류기 p(y/x_t,t)에 넣어 그 gradient로 조건 방향 이동 | Classifier guidance |
| 09_p18.png | p.18 | Implicit classifier 유도: p^i(c/z) ∝ p(z/c)/p(z) (조건부/무조건 확산의 비) | CFG 유도 |
| 09_p22.png | p.22 | Classifier-free guidance: 하나의 네트워크 e_theta(z, c)와 e_theta(z, null), eps~=(1+w)eps(z,c)-w eps(z) | CFG 식 |
| 09_p27.png | p.27 | CycleSync: 비디오->오디오(V2A) 복원 파이프라인으로 입력 오디오와 복원 오디오의 시간 구조(peak) 비교 | 동기 평가 지표 |
| 09_p33.png | p.33 | JAM-Flow 개요: Flexible inputs(Ref motion/audio/text 선택 입력) -> 하나의 joint model(Motion-DiT + Audio-DiT) -> 동기화된 얼굴 모션 + 음성 출력 | Jamflow 개요 |
| 09_p34.png | p.34 | MM-DiT(text-to-image): text embedding과 image embedding이 modulation/linear -> Joint Attention -> MLP, noise level t, 반복 | MM-DiT 구조 |
| 09_p35.png | p.35 | MM-DiT for audio and video 전체: Motion DiT와 Audio DiT가 Joint Branch로 연결, Selective fusion + Aligned RoPE + Asymmetric masks, Training/Inference 모드 | Jamflow 구조 전체 |
| 09_p36.png | p.36 | Selective fusion: 절반의 레이어는 joint attention 공유, 나머지는 모달리티별 전용(N/2 블록씩) | Selective fusion |
| 09_p37.png | p.37 | Aligned RoPE: 오디오와 모션 토큰의 시간 위치를 정규화해 서로 다른 시퀀스 길이에서도 같은 시점끼리 정렬 | Aligned RoPE |
| 09_p38.png | p.38 | Asymmetric masks: 모션은 국소(local) attention, 오디오는 전역(global) 컨텍스트 유지 | Asymmetric masks |
| 09_p39.png | p.39 | Loss: inpainting -- L = L_audio + L_motion, 마스크된 구간을 복원하는 flow matching 식 | Jamflow 손실 |
| 09_p40.png | p.40 | Compact motion representation: 얼굴 키포인트(21개 중 4개만 입 제어), appearance/motion encoder -> warping -> decoder | 모션 표현 |

### 09_p05 (p.5) - Syncphony 구조

`![Syncphony 구조: 슬라이드 p.5](figures/09_p05.png)`

사전학습 비디오 DiT 위에 오디오 cross-attention 레이어를 추가해 오디오 토큰이 비디오 토큰을 직접 조건화한다. RoPE로 시간 위치를 정렬하지 않으면 동기가 무너진다. 표준 diffusion loss만으로는 동기화가 잘 안 된다.

### 09_p07 (p.7) - Motion-aware loss 동기

`![Motion-aware loss 동기: 슬라이드 p.7](figures/09_p07.png)`

움직임은 일부 영역/시점에만 집중되므로 그곳에 학습 신호를 더 주어야 한다.

### 09_p08 (p.8) - Motion-aware loss

`![Motion-aware loss: 슬라이드 p.8](figures/09_p08.png)`

정답 latent의 인접 프레임 차이가 큰 곳일수록 손실 가중치를 키워 움직임 영역에 집중시킨다. 수식 세부는 작아 일부 확인 불가.

### 09_p09 (p.9) - Audio sync guidance

`![Audio sync guidance: 슬라이드 p.9](figures/09_p09.png)`

오디오 레이어를 건너뛴 모델과 전체 모델의 예측 차이를 guidance 방향으로 써서 약한 오디오 신호를 증폭한다. CFG와 비슷한 원리이다.

### 09_p17 (p.17) - Classifier guidance

`![Classifier guidance: 슬라이드 p.17](figures/09_p17.png)`

별도 분류기의 gradient로 샘플링 방향을 조건 클래스 쪽으로 민다. 노이즈에 강한 분류기를 따로 학습해야 하는 단점이 있다.

### 09_p18 (p.18) - CFG 유도

`![CFG 유도: 슬라이드 p.18](figures/09_p18.png)`

베이즈 정리로 분류기를 조건부 모델/무조건 모델의 비로 대체할 수 있다. 이것이 classifier-free guidance의 수학적 기반이다.

### 09_p22 (p.22) - CFG 식

`![CFG 식: 슬라이드 p.22](figures/09_p22.png)`

조건 있는 예측과 없는 예측을 섞어 조건 방향을 w만큼 강조한다. 학습은 조건을 확률적으로 드롭해 한 모델로 둘을 학습한다.

### 09_p27 (p.27) - 동기 평가 지표

`![동기 평가 지표: 슬라이드 p.27](figures/09_p27.png)`

생성 비디오에서 오디오를 다시 복원해 원래 오디오와의 타이밍 일치를 본다. 기존 지표보다 사람 평가와 상관이 높다.

### 09_p33 (p.33) - Jamflow 개요

`![Jamflow 개요: 슬라이드 p.33](figures/09_p33.png)`

텍스트, 오디오, 모션 중 어떤 입력 조합이든 받아 말소리와 얼굴 움직임을 함께 만든다. 두 DiT가 attention을 공유해 동기화한다.

### 09_p34 (p.34) - MM-DiT 구조

`![MM-DiT 구조: 슬라이드 p.34](figures/09_p34.png)`

두 모달리티가 각자의 가중치를 가지되 attention에서만 합쳐진다(Joint attention). 서로의 정보를 주고받으면서 모달리티별 특성도 유지한다.

### 09_p35 (p.35) - Jamflow 구조 전체

`![Jamflow 구조 전체: 슬라이드 p.35](figures/09_p35.png)`

MM-DiT를 변형해 모션 토큰과 오디오 토큰을 한 시퀀스에서 처리한다. 세 가지 설계 요소가 아래 슬라이드에서 분해된다.

### 09_p36 (p.36) - Selective fusion

`![Selective fusion: 슬라이드 p.36](figures/09_p36.png)`

전 레이어에서 합치면 각 모달 고유 특성이 약해진다. 절반만 공유해 협력과 전문성을 둘 다 얻는다.

### 09_p37 (p.37) - Aligned RoPE

`![Aligned RoPE: 슬라이드 p.37](figures/09_p37.png)`

오디오와 모션은 프레임 수가 다르므로 위치를 0~1로 정규화해 같은 시각이 같은 위치 인코딩을 갖게 한다.

### 09_p38 (p.38) - Asymmetric masks

`![Asymmetric masks: 슬라이드 p.38](figures/09_p38.png)`

모션은 인접 시점이 중요하고 오디오는 전체 문맥이 필요하므로 어텐션 범위를 다르게 둔다. 동기화된 생성이 안정화된다.

### 09_p39 (p.39) - Jamflow 손실

`![Jamflow 손실: 슬라이드 p.39](figures/09_p39.png)`

일부를 가리고 복원하게 학습하면 한 모델이 TTS, 립싱크, 토킹헤드 등 여러 입력 조합을 처리한다. 식 세부는 확인 불가.

### 09_p40 (p.40) - 모션 표현

`![모션 표현: 슬라이드 p.40](figures/09_p40.png)`

입 움직임에 필요한 소수 키포인트만 추려 모션 DiT의 입력을 단순화한다.


## 덱 10 vlm (vlm.pdf, 38p)

| 파일 | 슬라이드 쪽 | 그림 내용 | 교재 섹션 |
|---|---|---|---|
| 10_p09.png | p.9 | CLIP: 이미지 encoder + 텍스트 encoder -> N x N cosine-similarity 행렬(대각선=정답 쌍), Symmetric InfoNCE 식, 400M 이미지-텍스트 쌍 | CLIP |
| 10_p10.png | p.10 | CLIP zero-shot 분류: 클래스 이름 -> 'a photo of a {class}' 프롬프트 -> 텍스트 임베딩, 이미지 임베딩과 cosine, argmax | Zero-shot 분류 |
| 10_p11.png | p.11 | SigLIP: softmax 대신 pairwise sigmoid 손실(각 쌍을 독립 이진분류), N x N 행렬 | SigLIP |
| 10_p14.png | p.14 | 공통 템플릿: Vision encoder -> Connector(Projection W) -> LLM, 이미지 X_v, 언어 지시 X_q, 출력 X_a | VLM 공통 구조 |
| 10_p15.png | p.15 | Flamingo: frozen vision encoder(NFNet) -> Perceiver Resampler(learned latent queries cross-attend, 가변 feature -> 64 token) -> frozen LLM에 gated xattn | Flamingo |
| 10_p16.png | p.16 | BLIP-2 Q-Former: 32 learned queries가 frozen image encoder와 frozen LLM을 연결; Stage 1(ITC/ITM/ITG) -> Stage 2(queries -> soft prompt) | BLIP-2 |
| 10_p17.png | p.17 | LLaVA: CLIP ViT-L/14 + projector + LLM(Vicuna), GPT-4가 만든 158K instruction 데이터, Stage1 projector만 학습 -> Stage2 projector+LLM 학습 | LLaVA |
| 10_p19.png | p.19 | Resolution vs token count: Qwen2-VL 동적 해상도 -- 해상도에 맞춰 토큰 수가 변하는 Vision Encoder + QwenLM Decoder 구조 | 동적 해상도 |
| 10_p25.png | p.25 | 단계별 학습 대상 표: Alignment(Vision 고정/Connector 학습/LLM 고정), Instruction tuning, Preference | 학습 레시피 |
| 10_p30.png | p.30 | Temporal position encoding: M-RoPE(t,h,w 별도 회전 ID), Qwen2.5-VL 절대시간 정렬 + 비교 그래프 | 비디오 위치 인코딩 |
| 10_p33.png | p.33 | Chameleon early fusion: 이미지 -> VQ 토큰, 텍스트와 이미지 토큰이 섞인 하나의 autoregressive Transformer | Chameleon |
| 10_p34.png | p.34 | Transfusion: 하나의 Transformer, 텍스트는 next-token loss(causal), 이미지는 diffusion loss(이미지 내부 bidirectional attention) | Transfusion |
| 10_p35.png | p.35 | Janus(이해용 SigLIP encoder와 생성용 VQ tokenizer 분리 + 공유 Transformer)와 BAGEL(Mixture-of-Transformers 이해/생성 expert) 도식 | 통합 모델 |

### 10_p09 (p.9) - CLIP

`![CLIP: 슬라이드 p.9](figures/10_p09.png)`

배치 안 N개의 (이미지,텍스트) 쌍에서 대각선 쌍은 유사도를 올리고 나머지는 내리도록 학습한다. 그 결과 이미지와 텍스트가 같은 임베딩 공간에 놓인다. 손실은 이미지->텍스트와 텍스트->이미지 두 방향 cross-entropy의 평균이다.

### 10_p10 (p.10) - Zero-shot 분류

`![Zero-shot 분류: 슬라이드 p.10](figures/10_p10.png)`

클래스 이름을 문장으로 바꿔 텍스트 임베딩을 클래스 분류기처럼 쓴다. 이미지와 가장 가까운 텍스트가 예측이다. 재학습이 필요 없다.

### 10_p11 (p.11) - SigLIP

`![SigLIP: 슬라이드 p.11](figures/10_p11.png)`

전체 배치 정규화(softmax) 없이 모든 (이미지,텍스트) 쌍을 독립적으로 맞/틀림 분류한다. 큰 배치 확장이 쉽고 최근 VLM의 기본 비전 인코더이다.

### 10_p14 (p.14) - VLM 공통 구조

`![VLM 공통 구조: 슬라이드 p.14](figures/10_p14.png)`

비전 인코더가 이미지 feature를 만들고, connector가 이를 LLM 임베딩 차원으로 변환해 '시각 토큰'으로 LLM에 넣는다. 설계 선택은 시각 토큰 수, 주입 위치(입력/cross-attention), 무엇을 고정할지이다.

### 10_p15 (p.15) - Flamingo

`![Flamingo: 슬라이드 p.15](figures/10_p15.png)`

가변 길이 시각 특징을 고정된 64개 토큰으로 압축해 LLM에 넣는다. LLM은 얼리고 cross-attention 레이어만 끼워 학습하며 이미지/비디오 프레임에 같은 모듈을 쓴다.

### 10_p16 (p.16) - BLIP-2

`![BLIP-2: 슬라이드 p.16](figures/10_p16.png)`

32개의 학습형 query가 이미지 feature에서 필요한 정보만 뽑는 병목이다. 1단계에서 이미지-텍스트 정렬을 배우고 2단계에서 출력을 LLM 입력 프롬프트로 연결한다.

### 10_p17 (p.17) - LLaVA

`![LLaVA: 슬라이드 p.17](figures/10_p17.png)`

가장 단순한 구조로, 비전 특징을 projector로 바꾸어 LLM에 토큰으로 넣는다. 먼저 projector만 정렬시키고 이후 LLM과 함께 지시 튜닝한다.

### 10_p19 (p.19) - 동적 해상도

`![동적 해상도: 슬라이드 p.19](figures/10_p19.png)`

고정 크기로 줄이지 않고 이미지/비디오 크기에 따라 토큰 수를 달리한다. 해상도가 높을수록 토큰과 계산이 늘어난다.

### 10_p25 (p.25) - 학습 레시피

`![학습 레시피: 슬라이드 p.25](figures/10_p25.png)`

단계가 올라갈수록 학습하는 부분이 늘어난다. 먼저 connector만 정렬한 뒤 LLM까지 풀어 지시 수행을 배운다.

### 10_p30 (p.30) - 비디오 위치 인코딩

`![비디오 위치 인코딩: 슬라이드 p.30](figures/10_p30.png)`

시간, 높이, 너비를 각각 회전 위치 ID로 인코딩한다. 시간 ID를 절대 시간에 맞추면 초 단위 이벤트 위치를 잡는다.

### 10_p33 (p.33) - Chameleon

`![Chameleon: 슬라이드 p.33](figures/10_p33.png)`

이미지를 이산 토큰으로 바꿔 텍스트와 한 시퀀스로 next-token 예측한다. 구조가 단순하지만 VQ로 디테일이 손실되고 학습이 불안정하다.

### 10_p34 (p.34) - Transfusion

`![Transfusion: 슬라이드 p.34](figures/10_p34.png)`

하나의 Transformer가 텍스트는 다음 토큰, 이미지는 연속 latent의 diffusion으로 학습한다. 어텐션 마스크만 모달리티에 따라 다르게 둔다.

### 10_p35 (p.35) - 통합 모델

`![통합 모델: 슬라이드 p.35](figures/10_p35.png)`

이해와 생성에 필요한 표현이 달라 인코더를 분리하거나 expert를 나눈다. 도식의 세부 블록은 작아 확인 불가.
