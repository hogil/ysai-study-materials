## 한 장 요약

### 전체 흐름을 한 문단으로

월드 모델과 라이브 방송형 응용은 프레임을 **이어 쓰는(AR)** 모델을 요구하지만, 화질이 좋은 비디오 DiT는 **통으로(양방향)** 학습되어 있다(슬라이드 6-8). 이 간극을 메우는 **forcing 계열**은 DiT에 AR 능력을 **post-training**으로 주입하며, 방법의 이름은 학습할 때 **조건(과거 프레임) 자리에 넣는 것**이다. Teacher Forcing은 깨끗한 정답, Diffusion Forcing은 프레임마다 다른 노이즈를 섞은 정답, Self Forcing은 모델 자신이 만든 프레임이다(슬라이드 11-18). 앞의 둘은 **프레임별 denoising loss**와 **정답 조건**의 조합이어서 추론 때 오차가 쌓이는 **exposure bias**를 구조적으로 해결하지 못한다(슬라이드 15-16). Self Forcing은 (1) **self-rollout**으로 조건을 자기 출력으로 바꾸고, (2) **학습에도 KV cache**를 써서 추론과 같은 계산을 하며 특수 마스크를 없애고(슬라이드 19-21), (3) 롤아웃 전체에 **홀리스틱 분포 매칭 loss**(DMD, SiD, GAN)를 걸되 few-step과 기울기 절단으로 비용을 줄이고(슬라이드 22), (4) 긴 비디오에는 **rolling KV cache**로 재계산 없이 O(TL)로 이어 간다(슬라이드 23-26). 결과는 1.3B 모델로 **17.0 FPS, 지연 0.69초(chunk-wise), VBench Total 84.31**이며 통 생성 Wan2.1(84.26, 지연 103초)과 같은 화질에 지연이 약 150배 낮다(슬라이드 28-32). 초기 Self Forcing도 120초 규모에서는 열화가 남아 수많은 후속 연구가 이어졌다(슬라이드 35-36).

### 표 1. 세 가지 forcing 비교

| | Teacher Forcing | Diffusion Forcing | Self Forcing |
|---|---|---|---|
| 조건 프레임 | clean 정답 | 프레임별 독립 노이즈를 섞은 정답 | 모델이 만든 프레임(깨끗한 `x̂_0`) |
| 노이즈 레벨 t | 복원 대상 프레임들이 공유 | 프레임마다 독립 | 단계 스케줄(1000, 750, 500, 250), 단계마다 새 노이즈 |
| 학습 시 한 번에 학습하는 프레임 | 초기형 1, 병렬형 N(시퀀스 2N) | N(시퀀스 N) | 프레임/chunk 순차 롤아웃, 프레임 안은 병렬 |
| loss | 프레임별 denoising(MSE) | 프레임별 denoising(MSE) | 비디오 전체 분포 매칭(DMD/SiD/GAN) |
| 슬라이드 수식 | 곱 `!=` 결합 | 곱 `!=` 결합 | 곱 `=` 결합 |
| attention 구현 | 커스텀 마스크(clean+noisy) | 커스텀 마스크(block-causal) | 마스크 없음, KV cache |
| exposure bias | 있음 | 있음 | 직접 다룸 |
| 학습-추론 계산 일치 | 불일치 | 불일치 | 일치 |
| 단계 수(논문 실험) | many-step(50x2) 또는 증류 | many-step 또는 증류 | 4-step |
| 이 방법이 강조하는 것 / 희생하는 것 | 추론 구성(과거 clean)에 정확히 맞춤 / 정답 조건 의존 | 불확실한 조건까지 연습, 효율 / 정답 기반 | 학습-추론 일치, 오차 누적 방지 / 순차 롤아웃, teacher 모델 의존 |

### 표 2. 긴 비디오를 이어 가는 세 가지 윈도우 방식 (슬라이드 23-26)

| 방식 | 모델 | 캐시 | 비용 | 핵심 대가 |
|---|---|---|---|---|
| (a) 양방향 슬라이딩 | 양방향 DiT(TF/DF 계열) | 사용 불가 | O(T L²) | 매번 윈도우 전체 재계산 |
| (b) 인과 + KV 재계산 | causal DiT | 사용, 윈도우 이동 시 겹침 재계산 | O(L² + T L) | 재계산 비용, 큰 stride 사용 시 일관성 저하, 10초 비디오 4.6 FPS |
| (c) Rolling KV cache | causal DiT | 가장 오래된 것만 evict | O(T L) | 윈도우 밖을 잊음, 첫 프레임 문제는 학습으로 해결(16.1 FPS) |

### 표 3. 핵심 숫자 모음 (모두 논문 Table 1-2, 슬라이드 27-32)

| 항목 | 값 |
|---|---|
| base 모델, 해상도, 길이 | Wan2.1-T2V-1.3B, 832 x 480, 5초, 16 FPS |
| 디노이징 단계 / chunk 크기 | 4-step [1000, 750, 500, 250] / 3 잠재 프레임 |
| 학습 비용 | DMD 64 H100에서 약 1.5시간, SiD/GAN 2-3시간 |
| Self Forcing chunk-wise | 17.0 FPS, 0.69초, Total 84.31 (Q 85.07, S 81.28) |
| Self Forcing frame-wise | 8.9 FPS, 0.45초, Total 84.26 (Q 85.25, S 80.30) |
| Wan2.1 | 0.78 FPS, 103초, Total 84.26 (Q 85.30, S 80.09) |
| CausVid | 17.0 FPS, 0.69초, Total 81.20 |
| 지연 비 (Wan2.1 / SF chunk) | 103 / 0.69 = 약 149배 (논문 "약 150배") |
| 같은 DMD에서 chunk-wise Total | DF+DMD 82.76, TF+DMD 82.32, SF 84.31 |
| chunk -> frame 낙폭 (SF DMD) | -0.05 (baseline은 -2.20 ~ -5.71) |
| 사용자 선호 (Ours 대) | CausVid 66.1%, Wan2.1 62.7%, SkyReels-V2 57.9%, MAGI-1 54.2% |

### 표 4. 이 장의 모델과 방법을 한 줄씩

| 이름 | 한 줄 |
|---|---|
| Diffusion Forcing (2407.01392) | 토큰마다 독립 노이즈 레벨로 학습, 노이즈 = 부분 마스킹, 긴 롤아웃에서 안정 |
| CausVid (2412.07772) | 50-step 양방향 teacher를 4-step 인과 student로 DMD 증류(ODE 초기화, block-wise causal, 비대칭 증류), 9.4 FPS, 1.3초 |
| Self Forcing (2506.08009) | self-rollout + 학습 중 KV cache + 전체 분포 매칭 + rolling KV cache |
| DMD (2311.18828) | real score와 fake score의 차이로 생성기를 증류 |
| MotionStream (2511.01266) | 트랙 조건 teacher를 Self Forcing식 DMD로 증류, 29.5 FPS, 0.39초 |

## 시험 대비 총정리

> **이 절은 필자가 만든 학습용 정리이며 교수가 공지한 시험 범위가 아니다.** 슬라이드 37의 중간고사는 실시되지 않았고(11.5절), 이 장이 어느 시험에 들어가는지에 대한 교수의 명시적 발언은 확인되지 않았다. 녹취는 자동 전사본이라 틀릴 수 있다. 교수가 말한 시험의 성격은 "외우는 문제가 아니라 이해하면 풀 수 있는 유형"이었으므로, 아래 문항은 **자기 말로 설명해 보는 연습**으로 쓴다.

### A. 꼭 설명할 수 있어야 할 개념 12개

1. **왜 forcing인가**: 월드 모델은 AR(프레임 단위 이어 쓰기)이 필요한데 비디오 DiT는 통 생성(양방향)으로 학습되어 학습 조건 != 샘플링 조건이다(슬라이드 6). 목표는 DiT의 화질 + AR의 스트리밍(슬라이드 7-8).
2. **자기회귀 분해**: p(x1:N) = Π p(xi | x<i). 조건 자리가 이 장의 핵심.
3. **causal attention**: 미래 칸을 -inf로 가려 softmax하면 0. 학습은 병렬, 추론은 순차(슬라이드 9).
4. **Teacher Forcing**: 조건 = clean 정답. 장점은 안정성과 병렬성, 단점은 exposure bias(슬라이드 10-11).
5. **Diffusion Forcing**: 조건 = 프레임마다 다른 노이즈의 정답. t는 노이즈 레벨이지 프레임 번호가 아니다(슬라이드 12-14).
6. **Noise as masking**: 노이즈 크기 = 가려진 정도(슬라이드 14).
7. **TF/DF의 공통 한계**: 조건이 정답 기반 + 프레임별 loss -> exposure bias(슬라이드 15-16).
8. **Self Forcing의 두 축**: 학습 중 self-rollout, 롤링 KV cache(슬라이드 17). 그리고 학습에도 KV cache를 써서 특수 마스크 불필요(슬라이드 21).
9. **KV cache**: 과거 토큰의 K, V를 저장하고 재사용. 원래 추론 전용이라 학습-추론 불일치가 생기며 SF가 학습으로 가져온다(슬라이드 19-21).
10. **홀리스틱 분포 매칭 loss**: 프레임별 loss 대신 롤아웃 전체의 분포를 맞춘다. DMD = real score - fake score(슬라이드 22).
11. **rolling KV cache의 복잡도**: O(TL²) -> O(L²+TL) -> O(TL). L = 윈도우 크기, T = denoising 단계 수(슬라이드 23-26).
12. **결과 읽기**: 17 FPS / 0.69초 / 84.31, chunk vs frame의 트레이드오프, ablation에서 SF가 chunk -> frame 낙폭이 거의 없음(슬라이드 28-32).

### B. 짧은 서술 문항과 모범 답안

**문제 1.** 슬라이드 11, 12, 18의 세 그림에서 같은 위치의 수식 부호(`!=`, `=`)가 의미하는 것을 설명하라.
**답.** 연쇄법칙의 곱 p(x̂1)p(x̂2|·)p(x̂3|·,·)가 모델의 결합분포 p(x̂1,x̂2,x̂3)와 같은지를 나타낸다. TF/DF는 조건 자리에 정답(clean 또는 noisy)이 들어가서 곱이 모델이 생성한 결합분포와 달라(`!=`) 학습과 추론의 분해가 어긋난다. Self Forcing은 조건이 모델이 만든 프레임이라 곱이 결합분포와 같다(`=`).

**문제 2.** exposure bias가 무엇이고 비디오에서 특히 심해지는 이유를 설명하라.
**답.** 학습 때는 정답 과거로 다음 프레임을 만드는데 추론 때는 자기 출력을 조건으로 쓰는 분포 불일치로 오차가 쌓이는 현상이다. 비디오는 연속값이라 오차가 한 점이 아니라 색 통계와 질감에 스며들고, 프레임 사이(시간)와 노이즈 단계 사이(공간)에서 오차가 연쇄하며, 길수록 복리처럼 커진다.

**문제 3.** Self Forcing이 TF/DF 대비 학습 시간이 오히려 비슷하거나 짧을 수 있는 이유 두 가지를 쓰라.
**답.** (1) 프레임을 순차로 굴려도 한 프레임 안의 모든 토큰은 병렬로 처리해 GPU 활용이 높다. (2) TF/DF는 커스텀 마스크 때문에 FlexAttention 같은 추가 부담이 있고 SF는 전체 어텐션이라 FlashAttention-3를 쓴다. 후처리라 필요한 반복이 적다는 점도 있다(논문).

**문제 4.** 5프레임을 AR로 만들 때 KV cache가 없으면 과거 K,V를 몇 번 재계산하는가? 100프레임이면?
**답.** 1+2+3+4 = 10회, 100프레임은 100 x 99 / 2 = 4,950회. 캐시가 있으면 0회.

**문제 5.** T = 4, L = 21일 때 (a), (b), (c) 방식의 비용 값을 구하라.
**답.** (a) T L² = 4 x 441 = 1,764, (b) L² + T L = 441 + 84 = 525, (c) T L = 84.

**문제 6.** 표(슬라이드 28)에서 CausVid와 Self Forcing chunk-wise의 차이를 말하고 그것이 무엇을 시사하는지 쓰라.
**답.** 속도는 같고(17.0 FPS, 0.69초) Total이 81.20에서 84.31로 +3.11 올랐다. Self Forcing의 기여가 속도가 아니라 같은 속도에서의 화질 향상(특히 Semantic 69.80 -> 81.28)임을 시사한다.

**문제 7.** ablation(슬라이드 32)에서 chunk-wise와 frame-wise를 비교하면 무엇을 알 수 있는가?
**답.** TF/DF 계열은 frame-wise에서 큰 폭으로 떨어지지만(DF 82.95 -> 77.24 등) Self Forcing은 거의 그대로다(84.31 -> 84.26). AR 전개 횟수가 늘어도 오차 누적에 강하다는, 즉 exposure bias를 직접 다룬다는 증거다.

**문제 8.** rolling KV cache에서 '첫 프레임 문제'가 무엇이고 어떻게 해결했는가?
**답.** Wan VAE의 첫 잠재 프레임은 시간 압축 없이 이미지만 담아 통계가 다르다. 모델이 학습 중 항상 그것을 맥락에 두고 봐서, 캐시에서 첫 프레임이 빠지면 깜빡임이 생긴다. 학습 때 마지막 chunk를 만들 때 첫 chunk를 못 보도록 어텐션 창을 제한해 해결한다.

**문제 9.** DMD의 기울기를 한 줄로 설명하라.
**답.** 고정된 사전학습 모델(real score)이 가리키는 방향에서 현재 생성기 분포를 따라가는 critic(fake score)이 가리키는 방향을 뺀 차이가, 출력 비디오를 진짜 분포 쪽으로 미는 힘이다.

**문제 10.** 슬라이드 14의 "Noise as Masking"을 설명하고, DF 샘플링의 대각선 모양이 의미하는 것을 쓰라.
**답.** 노이즈를 많이 섞을수록 정보가 가려지므로 프레임마다 다른 노이즈 = 프레임마다 다른 가림 정도다. 샘플링에서 앞 프레임은 먼저 선명해지고 뒤 프레임은 늦게 선명해져, 가까운 미래는 확실하고 먼 미래는 불확실하게 다루는 파이프라인이다.

### C. 한 번에 정리하는 비교 질문 (서술형 연습)

1. TF, DF, SF가 각각 "무엇을 연습시키는가"를 표로 쓰고, 각 방식에서 추론 때 만나는 입력이 학습 때 연습한 입력과 어떻게 다른지 설명하라.
2. 슬라이드 7-8의 목표("DiT의 화질 + AR의 스트리밍")를 이루기 위해 Self Forcing이 바꾸는 것 네 가지(조건, loss, attention 계산 방식, 캐시)를 쓰고 각각의 대가를 한 줄씩 쓰라.
3. 17 FPS인데 지연이 0.69초이고 frame-wise는 8.9 FPS인데 지연이 0.45초인 이유를 설명하라.
4. Rolling KV cache가 해결한 문제와 남긴 문제를 쓰고, 남긴 문제를 다루는 후속 연구 방향을 쓰라.

### D. 흔한 혼동 모음

| 혼동 | 정리 |
|---|---|
| DF의 t = 프레임 번호? | 아니다. 노이즈 레벨. |
| TF의 teacher = 증류의 teacher? | 아니다. TF의 teacher는 정답 데이터, DMD의 teacher는 real score 모델. |
| Self Forcing = 처음부터 학습? | 아니다. 사전학습 통 생성 모델 + 인과 ODE 초기화 + 후처리. |
| KV cache가 학습을 빠르게 한다? | 계산 방식의 불일치와 마스크를 없애는 것이 이점. 한 프레임 안 병렬성은 그대로. |
| chunk-wise가 항상 낫다? | 처리량과 일관성은 좋지만 첫 화면(지연)은 늦다. 응용에 따라 선택. |
| rolling cache는 정보를 보존? | 윈도우 밖은 잊는다. 장기 기억은 후속 연구의 몫. |
| 표의 VBench가 사람의 선호와 같다? | 아니다. 별도 사용자 조사(Fig. 4)에서도 Ours가 선호되었다(54.2-66.1%). |

## 용어집

| 용어 | 뜻 |
|---|---|
| Autoregressive (AR) | 이전 출력을 다음 입력의 조건으로 쓰며 순서대로 만드는 방식 |
| Attention sink | 윈도우가 밀려도 첫 chunk의 KV를 영구히 보존하는 장치(MotionStream) |
| Block-causal 마스크 | 프레임(블록) 안은 양방향, 블록 사이는 인과인 마스크 |
| Causal attention | 미래 칸을 -inf로 가려 과거만 보게 하는 어텐션 |
| Chunk-wise / Frame-wise | 한 번에 잠재 프레임 3장 / 1장씩 만드는 AR 변형 |
| Critic (fake score) | 현재 생성기 분포의 score를 따라가도록 학습하는 모델(DMD, SiD) |
| DiT | Diffusion Transformer. 모든 토큰을 한 번에 디노이즈 |
| Diffusion Forcing (DF) | 프레임마다 독립 노이즈 레벨로 학습 |
| DMD | Distribution Matching Distillation. real score - fake score로 생성기를 증류 |
| Distillation | 큰/느린 모델의 능력을 작은/빠른 모델로 옮기는 학습 |
| Exposure bias | 정답 문맥으로 학습하고 자기 출력으로 추론해 오차가 누적되는 현상 |
| FlashAttention / FlexAttention | 어텐션 계산 최적화 구현. 복잡한 마스크는 FlexAttention 등으로 처리해야 해 부담이 있음 |
| Frame-wise denoising loss | 프레임 하나의 복원 오차를 프레임별로 더한 loss(TF/DF) |
| Holistic distribution matching loss | 롤아웃으로 만든 비디오 전체의 분포를 데이터 분포에 맞추는 loss |
| Gradient truncation | 프레임당 마지막 실행 단계 한 번에만 기울기를 흘리는 절단 |
| KV cache | 이전 토큰(프레임)의 Key, Value를 저장해 재사용 |
| Latency / Throughput | 첫 화면까지의 시간(초) / 초당 프레임 수(FPS) |
| ODE 초기화 | teacher의 ODE 해(노이즈-비디오 쌍)로 student를 먼저 회귀 학습 |
| Post-training | 사전학습 뒤 AR 능력을 주입하는 추가 학습 |
| Real score | 진짜 분포의 score. 고정된 사전학습 디퓨전 모델이 제공 |
| Rolling KV cache | 고정 크기 캐시에서 오래된 것만 evict하고 재계산 없이 이어 가는 방식, O(TL) |
| SiD / GAN | DMD 대신 쓸 수 있는 분포 매칭 목적함수(Fisher 발산 / 적대적 학습) |
| Self-rollout | 자기 출력을 다음 입력으로 이어 시퀀스 끝까지 굴리는 것 |
| Self Forcing (SF) | 학습 때 조건을 모델이 만든 프레임으로 두는 방법 |
| Teacher Forcing (TF) | 학습 때 조건을 clean 정답으로 두는 방법 |
| VBench | 비디오 생성 평가 벤치마크. Total = (4 Quality + Semantic)/5(표에서 확인) |
| World model | 행동에 따라 미래 장면을 이어서 만드는 모델 |

## 더 읽을 거리

이 장이 실제로 읽은 논문(이 장의 근거)과 슬라이드가 보여 준 목록을 구분한다.

**실제로 읽은 논문(전문 또는 해당 절)**
- Huang, Li, He, Zhou, Shechtman. *Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion.* NeurIPS 2025. arXiv 2506.08009. (전문 정독)
- Chen, Monso, Du, Simchowitz, Tedrake, Sitzmann. *Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion.* NeurIPS 2024. arXiv 2407.01392. (초록, 서론, 방법 개요, 샘플링 부록)
- Yin, Zhang, Zhang, Freeman, Durand, Shechtman, Huang. *From Slow Bidirectional to Fast Autoregressive Video Diffusion Models (CausVid).* CVPR 2025. arXiv 2412.07772. (초록, 방법 4절, 알고리즘 1, 논의)
- Yin, Gharbi, Zhang, Shechtman, Durand, Freeman, Park. *One-step Diffusion with Distribution Matching Distillation (DMD).* CVPR 2024. arXiv 2311.18828. (초록, 방법 개요)
- Shin, Li, Zhang, Zhu, Park, Shechtman, Huang. *MotionStream: Real-Time Video Generation with Interactive Motion Controls.* ICLR 2026. arXiv 2511.01266. (초록, 방법 개요)

**제목과 초록만 확인**
- Liu 등. *Rolling Forcing: Autoregressive Long Video Diffusion in Real Time.* arXiv 2509.25161.
- Yang 등. *LongLive: Real-time Interactive Long Video Generation.* arXiv 2509.22622.

**슬라이드가 보여 준 목록(본문은 읽지 않음)**: Pack Forcing, Memory Forcing, Reward Forcing, Deep Forcing, Light Forcing, Self-Forcing++, Context Forcing, Relax Forcing, Anchor Forcing, FloodDiffusion, Knot Forcing, ShotStream, AvatarForcing.

**함께 보면 좋은 장**: 2장(flow matching, 디퓨전의 노이즈 레벨), 3장(비디오 DiT, 3D VAE), 5-6장(월드 모델), 10장(트랜스포머와 attention), 12-13장(강화학습과 메모리).

## 부록: 읽기 안내

### 출처 태그

| 태그 | 뜻 |
|---|---|
| (슬라이드), (슬라이드 이미지) | 슬라이드의 글, 그림, 표, 수식을 읽은 것 |
| (논문) | Self Forcing 논문과 위의 논문에서 이번에 확인한 내용 |
| (강의) | 교수가 한 말(녹취에서 확인된 것만, 자동 전사본이라 오류 가능) |
| (일) | 필자의 계산, 토이 예, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 필자의 해석 |
| 확인 불가 | 슬라이드, 녹취, 논문 어디에서도 확정할 수 없는 것 |

### 슬라이드와 이 장의 절 대응

| 슬라이드 | 내용 | 절 |
|---|---|---|
| p1-p2 | 표지, 목차(Teacher forcing, Diffusion forcing, Self forcing) | 본문에 싣지 않음 |
| p3-p8 | 월드 모델 복습, AR 이미지/비디오, 학습 조건 != 샘플링 조건, forcing의 목표 | 1절 |
| p9-p10 | causal attention, 언어 모델 Teacher forcing | 2절 |
| p11-p13 | 비디오 TF, DF, TF vs DF | 3절 |
| p14-p15 | 개념 그림, 함정(프레임별 loss, exposure bias) | 4절 |
| p16 | exposure bias | 5절 |
| p17-p18 | Self Forcing, self-rollout | 6절 |
| p19-p21 | KV caching, 추론 전용 -> 불일치, 학습 중 KV caching | 7절 |
| p22 | holistic distribution matching loss | 8절 |
| p23-p27 | rolling KV cache, 구현 세부 | 9절 |
| p28-p32 | 정량, 정성, ablation | 10절 |
| p33-p36 | 쓰임새, MotionStream, 후속 연구 | 11.1-11.4절 |
| p37 | 8주차 공지 | 11.5절 |
| p38 | "끝" | 본문에 싣지 않음 |

슬라이드 그림 35장(p3-p37)을 모두 해당 설명 바로 위에 실었고, 제외한 쪽은 **p1(표지), p2(목차), p38(끝)**이다.

### 녹취 오인식과 교정

| 녹취의 표기 | 이 장의 해석 | 근거 |
|---|---|---|
| "폴싱", "모토리그레스", "리퍼런스" | forcing, autoregressive, inference | 문맥 |
| "To / world", "유얼/저니/스트레스" | 슬라이드의 "Two / birds", "Your journey starts" | 슬라이드 9-10 |
| "퀴즈가 20이죠 30이군요" | "퀴즈 30"(질문형) | 문맥, 11.5절 |
| "DF가 이렇게 망한대요"(슬라이드 35 부근) | 빨간 박스는 SelfForcing 줄. 지칭 대상 불확정 | 슬라이드 35 |
| 녹취 머리말 "슬라이드: 미업로드" | 슬라이드 PDF(38쪽)는 존재함 | 파일 |

### 이번 판에서 해소한 불확실성

| 항목 | 결과 |
|---|---|
| 슬라이드 30의 `x150 slow` | 논문 4절의 "Wan2.1/SkyReels-V2보다 지연이 약 150배 빠르다" 문장에서 온 라벨(103/0.69=149, 112/0.69=162) |
| 슬라이드 11의 TF와 "한 프레임씩만 학습" | 교수의 비효율은 초기형 TF, 슬라이드 그림은 병렬형 TF(논문 3.1절) |
| 슬라이드 16 Model A/B | 슬라이드 35의 CausVid, SelfForcing 줄과 같아 보임(추정), 그 그림은 Pack Forcing 논문의 비교 |
| CausVid의 chunk 내부 | block-wise causal(chunk 안 양방향, 사이 인과), CausVid 논문에 명시 |
| 학습 시 critic/generator 갱신비 5 | MotionStream 논문의 "1:5" 서술이 critic 5회당 생성기 1회라는 읽기를 뒷받침(추정, 강해짐) |
| Rolling KV cache 세부 | 교수는 설명 안 함. 논문 3.4절과 알고리즘 2로 보충 |

### 끝까지 남은 불확실성

1. Wan2.1의 정확한 층 수, 은닉 차원, 토큰 수(1560/프레임, 32,760)는 필자의 기억에 의한 추정이며 메모리 감 계산도 같다. 슬라이드와 논문에는 없다.
2. 논문 부록의 순방향 과정 식(`x_t`)과 시간 이동의 부호 표기는 PDF 텍스트 추출 결과가 알고리즘의 t=1000 = 노이즈 표기와 곧바로 맞지 않아 확정하지 못했다.
3. 사용자 조사의 신뢰구간, 평가자 수와 VBench의 개별 차원 값은 확인하지 못했다.
4. 슬라이드 21의 (a), (b) 마스크 격자는 슬라이드에서 흐려서 직접 읽지 못했고, 이 장은 논문의 서술에서 규칙을 재구성했다.
5. 슬라이드 33-36의 후속 논문(ShotStream, AvatarForcing, Pack Forcing 등)은 본문을 읽지 못했다.
6. 시험: 중간고사는 실시되지 않았고, 이 장의 시험 포함 여부에 대한 교수의 명시적 발언은 확인되지 않았다.
