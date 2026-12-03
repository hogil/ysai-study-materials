# Multimodal 8주차 정리 (Forcing: Teacher / Diffusion / Self Forcing)

- 근거: `Week8/week8_lecture_transcript.md` (58분 24초, CLOVA 자동전사, 오인식 교정해 해석) + `Week8/멀티모달및비디오 forcing.pdf`(이하 **forcing.pdf**, 15p).
- **이 녹취가 실제로 다룬 PDF 목록** (Multimodal 전체 PDF를 내용으로 대조):
  1. `Week8/멀티모달및비디오 forcing.pdf` p.1-15 -- 구간 A~H 주 자료 (Teacher/Diffusion forcing, exposure bias)
  2. `Week7/멀티모달및비디오 world models.pdf` p.13-17 -- 구간 A~B의 복습(AR image/video, causal attention, "Forcing: Training condition != sampling condition")과 동일 내용
  3. `Week4/video models.pdf` p.32, p.35-36 -- 구간 N의 skeleton/depth/track conditioned 모델, Motion Prompting(track 조건, ControlNet 주입) 설명과 대응
  4. Self forcing(구간 I~M)은 Multimodal 전체 PDF(Week2-4, 7-11)를 확인했으나 해당 슬라이드가 **어느 PDF에도 없음** (KV cache/rolling/holistic/chunk 키워드 검색 결과 0건). 교수님이 논문 그림을 직접 띄워 설명한 것으로 추정(녹취 "이 논문에서 그려놓은").
  - 무관 확인: Week2 intro, Week3 flowmatching, Week9 physical ai, Week10 audio-video, Week11 vlm.
- 녹취에는 시간 마커가 없어 주제 순서대로 구간 A~N으로 나눔(순서는 녹취 진행 순서).
- 슬라이드는 15쪽까지만 있고 Teacher forcing / Diffusion forcing / Pitfalls(exposure bias)까지다. 목차(p.2)에 Self forcing이 있으나 Self forcing 슬라이드는 PDF에 없음. 따라서 Self forcing 이후 구간(H~M)은 슬라이드 매칭 불가("슬라이드 없음, 녹취만").
- 녹취는 시작이 "3개가 있구나 정도만 알아두시고요"로 중간부터 시작(= 목차 p.2의 Teacher/Diffusion/Self forcing 3개).

## 1. 【최우선】 녹취록 ↔ 슬라이드 매칭표

| 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| A. 도입, 복습 | 월드 모델: 사용자 입력(화살표/viewpoint)에 따라 프레임을 하나씩 생성. "한 방에" 만드는 비디오 생성과 달리 프레임 단위 = autoregressive(AR) 비디오 생성 + 월드 모델 | forcing.pdf p.2 (Contents), p.3 (recap World model), p.4-5 (AR image/video generation); 동일 복습: Week7/world models.pdf p.9-16 |
| B. 문제 제기 (길게) | 기존 비디오 모델은 액션 시퀀스를 통째로 넣고 통째로 출력(학습·추론 모두). AR로 한 프레임씩 넣으면 학습 때와 추론 때가 달라 제대로 동작 안 함 -> **forcing** 등장 | p.6 ("Training condition != sampling condition", DiT video model vs autoregressive generation) |
| C. Forcing의 목표, DiT vs AR 비교 (길게) | forcing 목표 = DiT 비디오 diffusion 모델(전체 프레임을 한 번에 denoise)에 AR 능력(순차 생성)을 부여. DiT: 화질 좋음, streaming 느림. AR: 화질 떨어짐, streaming 빠름. 고양이 그리기 비유(머릿속에 전체를 두고 한 번에 그리면 화질 좋음). 처음부터 AR로 월드 모델을 학습하면 화질이 나빠서, 먼저 DiT로 학습 후 AR 능력을 주입. "양쪽의 좋은 점을 다 가져오자" | p.7-8 (Goal of forcing: Why? 표, "양쪽의 좋은 점을 다 가져오자!") |
| D. Causal attention (길게) | RNN 같은 동작. 언어모델의 AR: 토큰 하나 생성 시 앞 토큰만 보도록 attention에 마스크(과거->미래 방향만) = causal attention. 비디오에도 그대로 적용 | p.9 (AR language model -- causal attention, RNN-like behavior) |
| E. **Teacher forcing** (길게, 핵심) | 언어모델에서: 모델이 생성한 토큰이 아닌 정답(train set) 토큰을 다음 입력으로 넣음(teacher가 정답을 강제). 비디오: 훈련할 때 이전 프레임 condition에 **clean ground-truth frames**를 넣음. 샘플링은 AR(생성 프레임을 condition). 식: joint 확률 = p(x1)p(x2\|x1)p(x3\|x1,x2) 중 조건부에 정답 프레임을 쓰므로 원식과 다름. 학습 비효율(한 번에 한 프레임 denoise만 학습) | p.10-11 (Teacher forcing, "clean Ground truth frames를 넣는다", Red=GT, Green=Generated) |
| F. **Diffusion forcing** (길게, 핵심) | Teacher forcing에서 clean -> **noisy**만 바뀜. 이전 프레임 condition으로 노이즈를 섞은 GT를 넣되 **프레임마다 노이즈 세기(denoising timestep t)가 다름**(아랫첨자 t는 프레임 인덱스가 아니라 denoising timestep). 비교: 일반 video diffusion/teacher forcing은 모든 프레임에 같은 timestep, diffusion forcing은 프레임별 독립 샘플링 | p.12 (Diffusion forcing, "varying amount of noises", 아랫첨자 t), p.13 (Teacher forcing vs Diffusion forcing: "shared across all frames" vs "sampled independently for each frame") |
| G. 개념도 (축 설명) (길게) | 가로 = 시간(프레임), 세로 = 노이즈 세기(위=완전 노이즈, 아래=clean), 생성 방향은 위->아래. (1) full-sequence DiT: 모든 프레임 같은 노이즈, 한 번에 생성. (2) teacher forcing: 샘플링은 AR(앞 프레임 clean), 학습은 한 프레임씩 denoise하므로 비효율. (3) diffusion forcing: 프레임별로 서로 다른 노이즈를 주고 각 프레임이 이전 프레임을 condition으로 -> 샘플링도 AR(왼->오)이면서 학습은 전체 프레임 병렬이라 효율적 | p.14 (Conceptual figure) |
| H. **Exposure bias 한계** (길게) | Teacher/Diffusion forcing 모두 학습은 GT(clean 또는 noisy GT) 과거 프레임을 보고, 추론은 자기가 생성한 프레임을 보므로 오차가 누적(error accumulation) -> 프레임이 갈수록 붕괴(채도 상승/찰흙 같은 질감, 점점 어두워짐; 20s/40s/60s 예시). loss는 프레임별 denoising loss | p.15 (Pitfalls: Frame-wise denoising loss -> Exposure bias (Error accumulation)) |
| I. **Self forcing** (길게) | 해결: 학습 시에도 모델이 **자기가 생성한 프레임**을 condition으로 사용(GT 제거). 그림에서 빨간 GT 테두리가 사라짐. post-training 단계에서 AR로 전환할 때 적용. **self rollout** = 자기 출력을 입력으로 계속 이어 생성. Teacher/Diffusion/Self 3개 비교: GT clean / GT noisy / 자기 생성 | 슬라이드 없음 (p.2 목차에 이름만 있음) |
| J. **KV caching** (길게) | AR에서 이전 토큰의 key/value를 저장해 재사용(추론 시에만). 매번 전체 attention 행렬곱을 다시 하지 않고 하나씩 추가. 비디오에도 동일 적용. 한계: 학습 시엔 KV cache를 안 쓰므로 train-inference mismatch -> Self forcing은 학습에도 KV cache를 도입(denoising timestep 축/프레임 축 도식, low SNR=노이즈 많음/high SNR=clean 쪽) | 슬라이드 없음 |
| K. Flash attention과 마스크 | causal mask가 복잡하면 계산 효율이 떨어지고 Flash attention을 못 씀. Self forcing 방식은 마스크 없이 Flash attention 사용 가능(속도 이점) | 슬라이드 없음 |
| L. Holistic distribution matching loss, rolling KV cache | 프레임별 loss 대신 전체 비디오 시퀀스 분포를 한 번에 맞추는 holistic distribution matching loss. 긴 비디오는 KV cache가 커져 메모리 폭발 -> sliding window로 제한. 전체 bidirectional은 KV cache 불가, 단순 causal+sliding window는 겹치는 프레임 재계산이 남음 -> **rolling KV cache**(교수님이 설명 중 기억 못 해 "각자 논문 참조, 다음에 설명"으로 마무리) | 슬라이드 없음 |
| M. Chunk-wise variant, 결과 | 프레임 1개씩이 아니라 3프레임씩 chunk로 생성. 처리량(throughput)은 약 2배(17 FPS 언급), 지연(latency)은 chunk라 조금 길어짐(0.45 vs 0.69 언급). 성능이 가장 좋음(VBench). 베이스라인 Wan 2.1(통 생성), SkyReels/MAGI 계열 과거 AR 방법보다 우수, exposure bias 사례(강아지가 하얗게 변함). ablation | 슬라이드 없음 |
| N. 응용 및 후속 | Track/depth/skeleton conditioned 비디오 모델 등에 모두 적용 가능(Motion Prompting을 실시간화). Self forcing 이후 Rolling Forcing, Memory forcing, Pack forcing 등 후속 다수(1년도 안 돼 폭발적 증가) | 슬라이드 없음 (Motion Prompting 자체는 Week4/video models.pdf p.35-36, 조건 종류는 p.32) |
| O. 공지 (시험) | 다음 주 중간고사 (아래 2장 참조) | - |

## 2. 시험 단서 (녹취 말미 공지, 정확히 인용 위주)
- "**다음 주에는 중간고사를 보려고 합니다.**"
- "요즘은 외우는 시대가 아니기 때문에 **치트시트**를 만들어 올 수 있다. **A4 앞뒤 한 장**, **인쇄 아님 손글씨**, **손글씨도 복사해 오면 안 됨**(직접 써서 준비)."
- "퀴즈 때 보시면 **외워야 하는 느낌의 문제는 아니었다. 이해를 했으면 충분히 풀 수 있는 유형**으로 준비하겠다."
- 퇴실: "**9시 15분 이후 퇴실 가능**, 퇴실 이후 입실 불가(문제 유출 방지)."
- 범위: 교수님이 "오늘 한 것까지 전부"로 할지 즉석에서 고민("범위는 어떻게 해야 되나 ... 오늘 한 것까지 전부"), 학생 쪽에서 "다음 주입니다"라는 반응. **확정 발언은 녹취에 없음(추정: 8주차까지 포함 가능성)**.
- 성적 비율 언급: "퀴즈 30, 중간 30, 기말 30이면 괜찮겠죠?" (기말 한 방보다 중간으로 되돌아보라는 취지). 퀴즈 채점 완료, 70개 점수 입력 중이라는 언급.
- 강의 중 강조: "여기서 중요한 게 하나 있었는데요"(A, 통째 입력 vs AR 입력의 train/inference 불일치), forcing 3종 비교(Teacher: clean GT / Diffusion: noisy GT, 프레임별 노이즈 / Self: 자기 생성)는 반복 설명되어 시험 핵심 후보(추정).

## 3. 핵심 개념·정의·수식
- 목표: DiT video diffusion(전체 프레임 동시 denoise, 화질 좋음, streaming 느림)에 AR 능력(순차 생성, streaming 빠름)을 부여. 한쪽 단점을 다른 쪽 장점으로 보완.
- AR 비디오 생성 = causal attention(마스크로 미래 프레임 차단) + 프레임 순차 생성. 월드 모델의 구현 기반.
- 문제의 본질: Training condition != Sampling condition (학습은 GT, 샘플링은 생성물).
- 확률 분해: p(x1,x2,x3) = p(x1) p(x2\|x1) p(x3\|x1,x2). Teacher forcing은 조건부 항에 생성 프레임 대신 GT를 사용하므로 이 분해와 달라짐.
- **Teacher forcing**: 이전 프레임 condition = clean GT, 모든 프레임이 같은 timestep을 공유(슬라이드 p.13). 학습이 프레임당 1개씩이라 비효율.
- **Diffusion forcing**: 이전 프레임 condition = noisy GT, 프레임마다 서로 독립인 노이즈 세기(timestep t_i). 노이즈 세기가 다른 프레임을 한 번에 병렬 학습 -> 효율적. 샘플링도 AR(왼 -> 오) 가능.
- **Exposure bias(= error accumulation)**: 학습 시엔 GT 과거, 추론 시엔 자기 생성 과거를 사용 -> 오차 누적으로 갈수록 품질 붕괴. 둘 다 frame-wise denoising loss를 쓰므로 존재(p.15).
- **Self forcing**(녹취): 학습 시 자기 생성 프레임을 condition(self rollout) -> exposure bias 해결, post-training 단계, KV caching을 학습에도 사용, holistic distribution matching loss, rolling KV cache, chunk-wise(예: 3프레임) 생성, Flash attention 사용 가능.
- **KV caching**: 이전 토큰의 K,V를 저장 후 재사용(추론 전용). 비디오에서 긴 시퀀스는 sliding window/rolling으로 메모리 제한.
- Throughput(초당 생성 프레임) vs Latency(첫 결과까지 시간): chunk-wise는 throughput 2배 정도 향상, latency 증가.
- 용어 구분 주의: Diffusion forcing 그림의 아래첨자 t = 프레임 인덱스가 아니라 denoising timestep.

## 4. 슬라이드엔 있으나 녹취에서 거의 안 다룬 것 / 녹취에만 있는 것
- 슬라이드에만: p.9의 "RNN-like behavior" 표기는 녹취에서 간단히 언급. 슬라이드 자체는 Teacher/Diffusion forcing/Pitfalls까지가 전부이며 비중이 큰 누락은 없음.
- 녹취에만(슬라이드 없음): Self forcing 전체(self rollout, post-training, KV caching 학습 도입, Flash attention 이점, holistic DMD loss, rolling KV cache, chunk-wise, throughput/latency 수치, VBench/Wan2.1/SkyReels 비교, ablation), 후속 forcing들(Rolling/Memory/Pack Forcing 등), Motion Prompting 실시간화 응용, 중간고사 공지 전체. 교수님도 rolling KV cache는 "생각이 안 난다"고 하고 넘어감 -> 시험 비중은 낮을 것으로 추정.
- 불확실: 녹취의 수치(17 FPS, 0.45/0.69 등)와 SkyReels 등 모델명은 자동전사 오인식 가능성이 있어 확정 아님. Self forcing에서 "holistic distribution matching loss"는 교수님이 대략만 설명.

## 5. 예상 문제
1. Forcing의 목표와 DiT/AR 모델의 장단점을 서술하라. 정답: 목표는 DiT 비디오 diffusion 모델에 AR(순차 생성) 능력을 부여하는 것. DiT는 전체 프레임을 한 번에 denoise해 화질이 좋으나 streaming이 느리고, AR은 프레임을 순차 생성해 streaming이 빠르나 화질이 떨어진다. 양쪽 장점을 취한다.
2. Teacher forcing과 Diffusion forcing의 차이를 쓰라. 정답: 둘 다 학습 시 과거 프레임 condition으로 GT를 사용한다. Teacher forcing은 clean GT를 넣고 모든 프레임이 같은 timestep을 공유, Diffusion forcing은 noisy GT를 넣고 프레임마다 독립적으로 다른 노이즈 세기(timestep)를 줘서 병렬 학습이 효율적이고 샘플링도 AR로 가능하다.
3. Exposure bias(error accumulation)란 무엇이고 왜 teacher/diffusion forcing에서 생기는가? 정답: 학습 때는 GT 과거 프레임을 condition으로 쓰지만 추론 때는 모델이 생성한 프레임을 condition으로 써서 분포가 다르고, 작은 오차가 프레임마다 누적되어 갈수록 품질이 붕괴(채도 증가, 어두워짐 등)하는 현상. frame-wise denoising loss와 GT condition 학습이 원인.
4. Self forcing은 exposure bias를 어떻게 해결하는가? 정답: 학습 중에도 GT 대신 모델이 생성한 프레임을 condition으로 사용(self rollout)하여 학습 조건과 추론 조건을 일치시킨다. post-training 단계에서 적용, KV cache를 학습에도 쓰며 전체 시퀀스에 대한 holistic distribution matching loss를 사용한다.
5. KV caching이란 무엇이며 비디오 AR 생성에서 긴 영상 생성 시 어떤 문제와 대응책이 있는가? 정답: 이전 프레임(토큰)의 key/value를 저장해 재사용함으로써 매 단계 전체 attention을 다시 계산하지 않는 추론 최적화. 긴 비디오에서는 캐시가 커져 메모리가 폭증하므로 sliding window(또는 rolling KV cache)로 캐시 크기를 제한한다.
