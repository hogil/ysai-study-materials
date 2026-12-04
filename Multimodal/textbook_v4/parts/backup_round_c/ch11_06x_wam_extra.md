### 5.10 심화: WAM을 식 한 줄로 이해하기 (Fast-WAM 논문 3.1절)

세 패러다임의 차이는 **확률의 분해 방식**으로 쓰면 한 줄로 정리된다. 기호: $o$ 현재 관측(observation), $l$ 지시, $a_{1:H}$ 행동(action) chunk, $v_{1:T}$ 미래 영상 관측.

- **VLA(표준 정책(policy))**: $p(a_{1:H}\mid o,l)$ 하나를 직접 모델링한다. (식 1)
- **WAM(imagine-then-execute)**: 미래 영상을 **중간 변수**로 끼운다.

$$p(a_{1:H}\mid o,l)=\int p(v_{1:T}\mid o,l)\;p(a_{1:H}\mid o,l,v_{1:T})\,dv_{1:T}\qquad(식\ 2)$$

  말로 풀면: "가능한 모든 미래 $v$에 대해, (미래가 될 확률) x (그 미래가 주어졌을 때 행동(action)의 확률)을 더한다." 적분은 실제로 계산하지 않고 **표본 하나를 뽑아 대신한다**: 영상을 먼저 한 번 생성하고(표본) 그 영상을 조건으로 행동을 생성한다. 이것이 (B)의 imagine-then-execute다. (A) Joint는 이 두 단계를 한 번의 denoising으로 합친 것이다.
- **Fast-WAM**: $p_\theta(a_{1:H}\mid o,l)=p_\theta\big(a_{1:H}\mid z(o,l)\big)$ (식 3, 4). 즉 **VLA와 같은 인터페이스**(관측(observation)과 지시에서 바로 행동(action))로 돌아가되, 중간 표현 $z(o,l)$이 "영상 예측을 학습한 비디오 backbone의 한 번의 forward 결과"다. 미래 영상 $v$를 표본으로 뽑는 단계가 사라졌다.

이 정리의 의미: Fast-WAM은 **추론(inference) 시점에서는 VLA처럼 보이지만 표현은 WAM처럼 학습된** 모델이다. 슬라이드 제목의 "VLA → WAM → Fast WAM" 흐름이 한 바퀴 돌아 인터페이스가 VLA로 돌아온 것이다. 이름이 `Fast-WAM`이지만 추론 인터페이스는 "영상을 생성하지 않는 WAM"이라는 역설을 갖는다.

### 5.11 심화: 관련 WAM 연구 지도 (Fast-WAM 논문 2절에서 정리)

Fast-WAM 논문은 관련 연구를 세 갈래로 묶는다(이 장에서 원문을 읽지 않은 모델은 이름만).

| 갈래 | 방식 | 예(논문 인용) |
|---|---|---|
| Joint 모델링 WAM | 미래 영상과 행동(action)을 shared attention으로 함께 denoise | UWM(Unified World Models), Motus, WAM 관련 연구 |
| Causal / video-then-action | 영상을 먼저 생성하고 그 표현을 조건으로 행동(action) 예측, 또는 인과적 교차 | LingBot-VA, Vidar 등 |
| 영상 표현만 쓰는 정책(policy) | 영상 확산 모델(diffusion model)에서 얻은 예측 시각 표현을 정책 조건으로 | VPP, UVA(추론(inference) 때 영상 디코딩 생략) |

이 지도에서 Fast-WAM의 위치는 "영상 co-training과 추론(inference) 때의 상상을 **분리해서** 어느 쪽이 중요한지 가려낸" 점이다. UVA도 추론 때 영상 디코딩을 생략하지만 논문은 자신의 초점이 **통제된 변형 비교**라고 구분한다(논문 2절). 이 장의 5절은 그 중 LingBot-VA를, 6절은 Fast-WAM을 직접 다뤘다.

### 5.12 심화: 월드 모델과 정책(policy) 사이의 거리

WAM이 "월드 모델"이라는 이름을 쓰지만 월드 모델 장(Week 7-9)이 다룬 모델과 다른 점이 있다.

| | 월드 모델 장의 모델 | WAM |
|---|---|---|
| 입력 | 행동(또는 카메라 경로 등)과 과거 영상 | 관측(observation)과 지시(행동(action)은 **출력**) |
| 출력 | 미래 영상 | 행동(+ 미래 영상) |
| 목적 | 영상 생성/시뮬레이션 | 로봇 제어 |
| 행동(action)의 역할 | 조건 | 생성 대상(Joint) 또는 IDM의 결과 |

WAM에서는 행동(action)이 입력인 경우(LingBot-VA의 행동 이력 $a_{<t}$ 조건)와 출력인 경우가 함께 있다. LingBot-VA는 "영상 stream이 행동 이력 조건의 월드 모델(식 8: $z_{t+1:t+K}\sim p_\theta(\cdot\mid z_{\le t},a_{<t})$)이고, 행동 stream이 IDM(식 9)"이라는 두 가지 역할을 **한 모델의 두 stream**으로 나눠 가진다. 월드 모델이 먼저 나왔고 거기에 행동 출력을 붙인 것이 WAM이라는 교수의 설명과 같은 계보다(🎓 강의 메모).

