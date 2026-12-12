### 9.11 새 VLA/WAM 논문을 만났을 때 던질 질문 열 가지

새 논문을 펴면 그림이 낯설어 어디서부터 읽을지 막막하다. 이 장의 모든 비교는 아래 열 질문으로 압축되므로, 새 모델의 구조도를 보며 이 순서로 빈칸을 채워 보자.

1. **행동(action)을 어떻게 표현하는가?** 이산 토큰(bin, FAST)인가, 연속 생성기(flow, diffusion)인가?
2. **한 번에 몇 개를 내는가?** chunk 크기 $H$와 실행 개수는?
3. **토큰 열은 어떻게 생겼는가?** 이미지, 글, 상태, 행동(action) 토큰의 순서와 개수는?
4. **mask는 무엇인가?** causal, prefix-LM, blockwise, 구조화? 누가 누구를 못 보는가, 그 이유는?
5. **가중치(weights)는 몇 벌인가?** 하나의 LLM이 다 하는가, 큰 backbone + 작은 expert가 일을 나누는가? 나눴다면 둘이 정보를 주고받는 곳은 어디(attention)인가?
6. **글은 어디로 들어가는가?** 같은 토큰 열, cross-attention, 별도 LLM의 hidden state?
7. **무엇을 freeze하고 무엇을 학습하는가?** 비전 인코더(vision encoder), LLM, VAE, T5?
8. **추론(inference) 때 무엇을 반복하는가?** 한 번 답을 낼 때 어떤 계산을 몇 번 되풀이하는지 본다. step 수, KV cache 사용, 영상 생성 여부?
9. **어떤 사전학습(pretraining)을 썼는가?** VLM, 비디오, 로봇 데이터(embodied PT), 그 비교는 있는가?
10. **어떤 조건에서 쟀는가?** 시뮬레이션/실제, GPU, 과제 수, 시도 수, 기준선의 학습(training) 조건?

교수가 논문을 읽을 때 먼저 확인하라고 한 세 가지(사전학습(pretraining), 데이터셋, 실제 대 시뮬레이션)는 위 9, 10번이다.

### 9.12 종합 확인 문제

1. **Q.** 같은 지시 "fold shirt"에서 OpenVLA와 pi0가 한 번의 추론(inference)으로 내는 행동(action)은 각각 몇 개이고 이 차이가 왜 중요한가? **A.** OpenVLA 1개(7개 토큰 순차 디코딩), pi0 50개(chunk, 25개 실행). 제어 주기마다 큰 모델을 돌려야 하는지 여부를 가르며 6 Hz 대 50 Hz 제어 가능성이 갈린다.
2. **Q.** pi0의 blockwise mask에서 상태가 별도 블록인 이유와, 이 설계가 가능하게 하는 속도 장치는? **A.** flow step마다 바뀌지 않는 상태가 행동(action)을 못 보게 해 K/V를 캐시할 수 있게 하려고. 속도 장치는 KV cache.
3. **Q.** "행동(action) 토큰이 LLM 어휘 안에 있다"는 선택이 강조하는 것과 희생하는 것은? **A.** 강조: LLM의 head, 손실(loss), 샘플링과 서빙 도구 재사용, 글과 행동을 한 시퀀스에서 학습(training). 희생: 연속 행동의 해상도, 순차 디코딩 속도, chunk.
4. **Q.** pi0가 가중치(weights)를 별개로 두는 이유를 세 가지 들어라. **A.** 두 종류 토큰(의미 vs 연속 행동(action))의 다른 표현 공간, VLM 사전학습(pretraining) 표현 보호(추정), 행동 쪽을 작게 만들어 10번 반복 비용 절감.
5. **Q.** flow matching의 학습(training) 손실(loss)을 말로 설명하라. **A.** 노이즈와 정답을 $\tau$ 비율로 섞은 행동(action)에서 모델이 정답 방향 속도 $A-\epsilon$을 맞히도록 하는 회귀.
6. **Q.** 정답이 -1/+1 반반일 때 flow가 두 모드로 가는 이유는? **A.** 속도장(velocity field)이 중간 지점에서 두 방향으로 갈라지고, 노이즈의 무작위성이 어느 쪽을 택할지 정한다. 1 step이면 평균(0)으로 무너진다.
7. **Q.** WAM의 세 패러다임에서 추론(inference) 지연이 큰 순서와 그 수치는? **A.** IDM형 810 ms > Joint 580 ms > Fast-WAM 190 ms (Fast-WAM 논문, RTX 5090D V2).
8. **Q.** Fast-WAM의 mask에서 빨간 점선 영역은 무엇이고 왜 비어 있는가? **A.** 행동(action) 행 x 미래 영상 열. 추론(inference) 때 미래 영상이 없으므로 학습(training) 때도 행동이 못 보게 해 일치시킨다.
9. **Q.** LingBot-VA와 Fast-WAM이 모두 MoT인데 다른 점은? **A.** LingBot-VA는 자기회귀 인과 시퀀스로 추론(inference) 때 영상을 부분 생성, Fast-WAM은 현재 프레임 한 번의 forward로 행동(action)만 생성.
10. **Q.** "WAM의 이득은 학습(training) 때 대부분 온다"를 지지하는 증거와 약점은? **A.** 증거: video co-train을 빼면 LIBERO -4.1, RoboTwin -8.0, 실세계 10%. 약점: 한 구조, 세 벤치마크, Joint/IDM 차이가 작아 천장 효과, Fast-WAM 자신의 embodied PT 비교 부재.
11. **Q.** ImageWAM의 "지연 1/4, FLOPs 1/6"을 비판적으로 읽으면? **A.** 영상 rollout(FastWAM-IDM) 대비 비율이며 Fast-WAM(1 step) 대비는 0.87, 0.74, prefix-only는 이득이 없다. GPU도 다르다.
12. **Q.** pi0 논문에서 VLM은 freeze되는가? **A.** 아니다. PaliGemma로 초기화한 뒤 더 학습한다(논문에 freeze 서술 없음). 행동(action) 손실(loss)의 gradient가 prefix K/V를 통해 VLM에도 간다.
13. **Q.** 슬라이드의 "SigLIP 400M + Gemma 2.6B"와 "3.3B 총 파라미터(parameter)"를 어떻게 맞추는가? **A.** 400M + 2.6B ≈ 3.0B(PaliGemma 3B)에 expert 300M을 더하면 3.3B.
14. **Q.** 영상 모델 사전학습(pretraining)이 VLM 사전학습과 다르게 주는 것은? **A.** 정지 이미지-글이 아니라 움직임, 접촉, 시간적 일관성의 prior.
15. **Q.** 이 장에서 평가 비교의 가장 큰 함정 두 가지는? **A.** 사전학습(pretraining)/데이터/실제-시뮬레이션 조건이 논문마다 다름, 서로 다른 GPU의 지연 수치를 직접 비교.

