### 5.13 심화: LingBot-VA의 ablation과 초기화 실험 (논문 4.4-4.5절)

5.6절에서 구조를 봤으니 "각 설계가 점수에 얼마나 기여하는가"를 논문의 표 3로 확인한다(RoboTwin 2.0 Easy, 수치는 %).

| 비교 항목 | 설정 | 전체 | Horizon 1 | Horizon 2 | Horizon 3 |
|---|---|---|---|---|---|
| 기준 | LingBot-VA (Ours) | 92.9 | 94.2 | 90.4 | 93.2 |
| 배포 방식 | FDM-grounded async | 90.4 | 92.5 | 87.7 | 85.6 |
| 배포 방식 | naive async | 74.3 | 83.3 | 70.3 | **32.9** |
| 사전학습(pretraining) | WAN(로봇 사전학습 없음) | 80.6 | 84.9 | 76.3 | 67.6 |

`Horizon`은 과제가 몇 단계로 이루어지는가이다(예: Place Dual Shoes는 2단계, Stack Blocks Three는 3단계). 읽는 법:

1. **naive async는 긴 과제에서 무너진다**: Horizon 3에서 32.9%로, 낡은 예측을 실제 관측(observation)으로 고치지 않으면 단계가 쌓일수록 어긋난다는 5.6절의 설명(open-loop 열화)을 숫자로 보여 준다. FDM 보정을 넣으면 85.6%로 회복된다.
2. **로봇 사전학습(pretraining)은 긴 과제일수록 중요하다**: WAN 초기화 대비 기준은 전체 +12.3점이고 Horizon 3에서 +25.6점(93.2 대 67.6)이다. 6절 Fast-WAM의 "embodied PT 없이도 된다"는 주장을 읽을 때 이 표를 같이 보면 좋다. LingBot-VA의 구조에서는 사전학습이 결정적이었다.
3. 논문 표 1은 horizon이 길수록 기존 방법과의 격차가 커진다고 보고한다(Horizon 3에서 Easy +8.2, Hard +9.1). 이는 자기회귀 구조의 KV cache가 **긴 기억**을 유지하기 때문이라는 논문의 해석이다(직접 검증하는 ablation은 아니다, 추정).

#### 행동(action) stream 초기화 (논문 3.3절, 그림 7)

행동(action) stream을 **처음부터 학습(training)**하면 학습이 불안정하고 느리다. 이유는 행동 토큰의 초기 출력 분포가 영상 토큰의 분포와 크게 달라 **공동 attention이 흐트러지기** 때문이라고 논문이 쓴다. 해법은 영상 stream의 사전학습(pretraining) 가중치(weights)를 **행동 폭에 맞게 보간**하고 $\alpha=\sqrt{d_v/d_a}=\sqrt{3072/768}=2$를 곱해 출력 분산을 맞추는 것이다. 그림 7은 `Copy Init`(이 방식), `Random Init`, `Share Weights`의 학습 손실(loss), gradient norm, 검증 손실 곡선을 비교해 보간 초기화가 가장 안정적이라고 보인다(곡선의 수치는 그림에만 있어 읽지 못했다). 이 결과는 "행동 expert를 따로 두되 **영상 backbone의 지식을 물려받게 해야** 한다"는 점에서 pi0의 expert(처음부터 학습, 대신 VLM prefix를 읽음)와 대비되는 설계다.

#### 샘플 효율 (논문 4.5절)

논문은 적은 시연(약 50개)으로 새 과제에 적응할 때 pi0.5보다 실세계 "Make Breakfast"에서 20점 넘게, RoboTwin 2.0 Easy에서 10.3점 높다고 보고한다(결론과 4.5절). 대규모 영상 사전학습(pretraining) + 로봇 사전학습의 이점이 적은 데이터에서 크게 나타난다는 주장이다. 이 장에서는 그림 속 세부 수치를 확인하지 못했다.

