### 9.15 의사코드로 보는 제어 루프

글로 읽은 추론(inference) 절차를 코드 모양으로 한 번에 비교한다. 실제 구현이 아니라 이 장의 설명을 옮긴 **의사코드**다(일). `cache`는 K/V 캐시, `net`은 신경망 호출이다.

**OpenVLA** (행동(action) 1개, 토큰 7개 순차)

```
loop:
    img = camera()                       # 224x224x3
    img_tok = projector(concat(siglip(img), dino(img)))      # 256 x 4096
    ids = [BOS] + img_tok + tokenize(prompt(task))
    logits, cache = llama(ids)           # prefill, 1회
    action_bins = []
    for d in range(7):                   # 7개 차원 순차
        b = argmax_or_sample(logits[-1][ACTION_VOCAB])   # 어휘 끝 256칸
        action_bins.append(b)
        logits, cache = llama([embed(b)], cache)         # 토큰 1개만 forward
    a = detokenize(action_bins)          # bin -> 구간 중앙값, 정규화 해제
    robot.send(a)                        # 행동 1개
```

**pi0** (행동(action) chunk 50개, flow 10 step)

```
loop:
    imgs = cameras(); q = robot.state(); text = tokenize(task)
    prefix = vlm_embed(imgs, text)                 # 블록 1 (VLM 가중치)
    kv_prefix = vlm_forward_cache(prefix)          # K/V 저장 (+ 상태 블록)
    kv_state  = expert_forward_cache(q)            # 블록 2 (상태), 캐시
    x = randn(50, 18)                              # tau = 0: 순수 노이즈
    for k in range(10):                            # Euler, delta = 0.1
        tau = k / 10
        v = expert_forward(x, tau, kv_prefix, kv_state)   # 행동 블록만 계산
        x = x + 0.1 * v
    chunk = x                                      # tau = 1: 행동 50 x 18
    robot.execute(chunk[:25])                      # 50 Hz 로봇은 25개 실행
```

**Fast-WAM** (행동(action) chunk 32개, 영상은 한 번만 통과)

```
loop:
    img = concat_cameras(); text = t5(task)
    f0 = vae_encode(img)                           # clean 첫 프레임 잠재
    kv = video_dit_cache(f0, text)                 # 1회, 미래 영상 만들지 않음
    x = randn(32, act_dim)                         # t = 1: 노이즈 (Fast-WAM 규약)
    for k in range(10):
        v = action_dit(x, t, kv, text)             # kv 재사용, f0 만 볼 수 있음
        x = x - dt * v                             # t = 1 -> 0 (데이터 방향)
    robot.execute(x)
```

**LingBot-VA** (영상/행동(action) 교차, 이력은 KV cache에 누적)

```
cache = init(vae(obs0))                            # z0
loop:                                              # 한 번에 K = 4 프레임, 16 행동
    z_hat = integrate_video(cache, steps=3)        # 부분 denoise (s = 0.5~0.6)
    a = integrate_action(z_hat, cache, steps=10)   # inverse dynamics
    for a_i in a: robot.step(a_i); obs = camera()  # 실제 실행과 관측 (비동기로는 다음 chunk 계산을 겹침)
    cache.append(vae(obs), a)                      # 상상이 아니라 진짜 관측을 쌓는다
```

**ImageWAM** (편집 backbone 한 step, KV만 넘김)

```
loop:
    img = camera(); q = robot.state()
    h = frozen_llm(tokenize(task))                 # text hidden state
    kv = edit_backbone_one_step(vae_enc(img), h, tau_star)  # 이미지 디코딩 안 함
    x = randn(H, act_dim)
    for k in range(n_steps):                       # 행동 denoise (step 수는 확인 불가)
        x = x + dt * action_expert(x, q, kv)
    robot.execute(x)
```

이 다섯 줄기를 나란히 보면 공통 뼈대가 보인다: **(1) 관측(observation)을 토큰으로, (2) 바뀌지 않는 부분의 K/V를 한 번 계산, (3) 행동(action) 쪽만 반복(또는 토큰 순차 디코딩), (4) 실행하고 다시 관측.** 차이는 (2)에서 무엇을 캐시하는가(VLM prefix / 영상 f0 / 이력 전체 / 편집 backbone)와 (3)에서 무엇을 반복하는가다.

### 9.16 학습(training) 레시피 비교

| | OpenVLA | pi0 | LingBot-VA | Fast-WAM | ImageWAM |
|---|---|---|---|---|---|
| 시작점 | Prismatic-7B | PaliGemma 3B (+ expert 처음부터) | Wan2.2-5B (+ 보간 초기화 행동(action) stream) | Wan2.2-5B (+ expert) | 이미지 편집 모델(+ expert) |
| 데이터 | OXE 970k 궤적 | 자체 903M 시점 + OXE/Bridge/DROID | 약 16K 시간 로봇 데이터 + 영상 | 벤치마크별 시연(LIBERO 500, RoboTwin 27,500, 실세계 60 h) | 벤치마크 시연만(사전학습(pretraining) 없음) |
| 규모/시간 | A100 64장 x 14일, 27 epoch | 700k step | 확인 불가 | LIBERO 20k step, RoboTwin/실세계 30k step | 30k step(RoboTwin, 실세계) |
| 손실(loss) | 행동(action) 토큰 cross-entropy | flow matching | $L_{dyn}+\lambda L_{inv}$ (flow) | $L_{act}+\lambda L_{vid}$ (flow) | $L_{act}+L_{img}$ (flow) |
| 학습률/옵티마이저 | lr 2e-5 고정 | 확인 불가 | 확인 불가 | AdamW 1e-4, cosine | 8 NVIDIA H20, lr 1e-4 (논문 부록, 일부 확인) |
| 특이점 | 비전 인코더(vision encoder)도 학습(training) | 사전학습(pretraining) + 사후학습 2단계 | noisy history augmentation | 영상 co-training | 편집 branch + expert 동시 |

(논문 + 필자 정리. "확인 불가"는 이 장에서 읽은 범위에서 찾지 못한 값. ImageWAM의 학습(training) 장비와 학습률은 부록 표에서 부분 확인했고 완전하지 않다.)

