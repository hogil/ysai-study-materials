## 9. 종합: 같은 "fold shirt"를 모델들이 처리하는 방식

같은 일을 맡은 여러 모델이 각자 어떻게 처리하는지 한자리에 나란히 놓고 비교한다. 이 절은 앞의 모든 절을 한 장의 비교로 묶는다. 읽고 나서 다음을 설명할 수 있어야 한다: (1) 각 모델의 한 번의 제어 주기에서 무슨 일이 일어나는가, (2) 행동(action)을 어떻게 표현하고 mask가 어떤 모양인가, (3) 언어가 어디서 얼마나 영향을 주는가, (4) 지연과 품질은 어떻게 맞바꿔지는가, (5) 아직 무엇이 깨지는가.

### 9.1 한 번의 제어 주기에서 일어나는 일

![cycle_compare 한 번의 제어 주기에서 일어나는 forward 횟수](figures/11_diag_cycle_compare.png)

(일: 직접 그린 도식, 상자 폭은 비례 아님) 지시 "fold shirt"를 받은 뒤 한 번 행동(action)을 내기까지:

1. **OpenVLA**: 이미지 → 두 ViT → 프로젝터 → Llama 2에 prefill(이미지 256 + 글) → **행동(action) 토큰 7개를 순차 디코딩** → 행동 **1개**. 다음 제어 주기에 다시 전체 반복(6 Hz).
2. **pi0**: SigLIP 3장 → VLM prefix 1회(K/V 저장) → expert **10 step** → 행동(action) **50개**. 16-25개 실행 후 다음 호출(73 ms).
3. **Fast-WAM**: 카메라 이미지 → VAE → $f_0$ → Video DiT **1회**(K/V 저장) → Action DiT **10 step** → 행동(action) **32개**(190 ms).
4. **Fast-WAM-IDM(WAM의 한 모양)**: VAE → Video DiT가 **영상을 10 step denoise**(미래 f1..f8) → 그 K/V를 읽으며 Action DiT **10 step**(810 ms).
5. **LingBot-VA**: KV cache에 쌓아 둔 과거를 바탕으로, chunk마다 영상을 끝까지 그리지 않고 **부분 denoise(3 step, s=0.5-0.6까지)**만 한다. 이어 행동(action) **10 step**을 내고, 로봇이 실행하는 동안 다음 chunk를 미리 계산한다(비동기 + FDM 보정).
6. **ImageWAM**: frozen LLM의 글 hidden + 현재 이미지 → 편집 backbone **1 step**(캐시) → Action expert가 denoise(본문에서 기본 step 수를 확인하지 못했고, 부록 표 11의 지연 측정은 3 step) → 행동(action) chunk(263 ms, A6000).

### 9.2 설계 선택 비교표

| | OpenVLA | pi0 | LingBot-VA | Fast-WAM | ImageWAM |
|---|---|---|---|---|---|
| 한 줄 정체 | VLM을 로봇 데이터로 통째 fine-tuning | VLM + 작은 flow expert | 영상/행동(action) 자기회귀 월드 모델 | 학습(training) 때만 영상, 추론(inference)은 action only | 이미지 편집 backbone의 KV를 행동 expert가 읽음 |
| 백본 | Prismatic-7B (Llama 2 7B, SigLIP+DINOv2) | PaliGemma 3B + expert 300M (총 3.3B) | Wan2.2-5B 영상 stream + 행동(action) stream (총 5.3B) | Wan2.2-5B + 행동 expert 1B (총 6B) | 이미지 편집 모델(OmniGen2, Ovis-U1, FLUX.2) + action expert |
| 입력 | 이미지 1장, 글 | 이미지 2-3장, 글, 상태 | 영상 프레임(3 시점 이어 붙임), 행동(action) 이력, 글 | 현재 프레임 $f_0$(카메라 이어 붙임), 글 | 현재 관측(observation), 글, 상태 |
| 행동(action) 표현 | **이산 토큰** (256 bin x 7차원) | **연속**, flow matching, H=50 | **연속**, flow matching, 영상 프레임당 4개 | **연속**, flow matching, h=32 | **연속**, flow matching |
| 행동(action) chunk | 없음 (1개) | 50 (16-25 실행) | K=4 프레임 ↔ 16개 | 32 | $H$ (논문 설정에 따름) |
| 추론(inference) 반복 | 토큰 7회 순차 | prefix 1 + expert 10 | 영상 3 + 행동(action) 10 (+ KV cache) | f0 1 + 행동 10 | 편집 1 + 행동 (3~10) |
| 글이 들어가는 곳 | 같은 토큰 열(이미지 뒤, 행동(action) 앞) | VLM prefix (이미지와 양방향) | frozen T5 cross-attn | T5 cross-attn (모든 그룹) | frozen LLM → 편집 backbone |
| **mask** | causal (전 구간) | **blockwise causal** [이미지+글]/[상태]/[행동(action)] | causal + chunk 내 양방향(teacher forcing) | **구조화 5x5** (f0 고립, 미래 영상은 행동이 못 봄) | 편집 branch의 K/V를 행동이 joint attention으로 읽음(상세 mask는 논문에 없음) |
| 가중치(weights) 분리 | 없음(하나의 LLM) | **있음**(VLM / expert, 공동 attention) | **있음**(영상 stream / 행동(action) stream, MoT) | **있음**(Video DiT / Action DiT, MoT) | **있음**(편집 backbone / action expert) |
| freeze | 없음 (비전 인코더(vision encoder)도 학습(training)) | 명시 없음 → 함께 학습 (논문 "further train") | T5 frozen, 영상/행동(action) stream 학습 | 사전학습(pretraining) 백본 위 학습(논문에 freeze 명시 없음) | **텍스트 tokenizer, LLM, VAE frozen**, 편집 branch + expert 학습 |
| 영상/미래 사용 | 없음 | 없음 | 추론(inference) 때 상상 + 학습(training) | **학습 때만** | 학습 때 끝 프레임 목표, 추론 땐 캐시만 |
| 사전학습(pretraining) | VLM + OXE 97만 궤적 | VLM + 약 10,000 시간 + OXE | Wan2.2 + 약 16K 시간 로봇 | Wan2.2만 (embodied PT 없음) | 편집 모델만 (P.T. 없음) |
| 보고된 지연 | 약 167 ms/행동(action) 1개 (4090) | 73 ms/50개 (4090) | KV cache + 비동기(수치 확인 불가) | 190 ms (5090D V2) | 263 ms (A6000) |

(논문 + 필자 정리. "확인 불가" 항목은 해당 절에 표기. 지연은 GPU와 설정이 달라 직접 비교하지 말 것.)

### 9.3 언어는 어디서 얼마나 강조되는가

![language_paths 지시 글이 행동에 영향을 주는 경로](figures/11_diag_language_paths.png)

(일: 직접 그린 도식) 다섯 모델의 선택을 한 장으로 요약했다.

- **언어를 가장 "몸 가까이" 쓰는 모델은 OpenVLA와 pi0**다. 글 토큰이 이미지 토큰과 같은 transformer에서 처리되고, 그 transformer에는 **웹 사전학습(pretraining) 지식이 들어 있다.** 이 두 모델의 강점은 "지시를 이해해 행동(action)에 반영"이다. 단 방식이 다르다. OpenVLA는 **글이 이미지 뒤, 행동 앞**에 있어 행동이 글을 직접 읽는다. 하지만 이미지 표현은 지시를 모른 채 만들어진다(causal). pi0는 **이미지와 글이 prefix에서 서로 양방향**으로 보고 expert가 매 층 그 결과를 읽는다.
- **WAM 계열(LingBot-VA, Fast-WAM)은 언어를 "조건 입력"으로 취급**한다(T5 cross-attention). 언어를 해석하는 큰 언어 모델(language model)이 없고 지시의 **복잡한 의미 이해보다 시각 동역학**에 무게가 있다(추정). 이들이 평가하는 LIBERO, RoboTwin은 지시가 비교적 짧고 정형적이라 이 차이가 드러나기 어렵다(추정).
- **ImageWAM은 언어를 "편집 지시"로 바꿔 시각 변화에 접지**한다. frozen LLM이 글을 해석하고 편집 backbone이 그것을 "어디를 어떻게 바꿀지"로 구체화한다. 언어 능력은 frozen이라 보존되지만 **로봇 데이터로 언어를 적응시키지는 않는다.**
- **이미지/영상 쪽 강조**는 WAM 계열이다. 영상 backbone이 모델의 대부분(5-6B)을 차지하고 행동(action) expert는 1B 이하다. VLA 계열(pi0)에서는 VLM이 3B, expert가 0.3B로 행동이 상대적으로 작다.
- **행동(action) 쪽 강조**는 어디서든 "작은 별개 expert"다. 행동은 가장 간단한 분포라는 가정으로(LingBot-VA의 논문 서술), 영상/언어에 비해 작은 파라미터(parameter)를 준다.

### 9.4 지연과 품질의 맞바꿈

![latency_compare 서로 다른 GPU의 지연 비교](figures/11_diag_latency_compare.png)

막대 그림은 **색깔이 GPU 종류**다. 파랑은 RTX 4090(pi0, OpenVLA, FAST 논문), 주황은 RTX 5090D V2(Fast-WAM 논문), 초록은 A6000(ImageWAM 논문)이다. 트랙이 다른 선수끼리는 기록을 비교할 수 없듯 같은 색 안에서만 비교하자. 파랑에서는 OpenVLA 167 ms(행동(action) **1개**), pi0 73 ms(행동 **50개**), pi0-FAST 750 ms(1초 chunk)가 보인다. 호출 한 번이 낼 수 있는 행동 수가 다르므로 막대 길이만으로 효율을 비교하면 안 된다. 주황에서는 pi0.5 180 ms, Fast-WAM 190 ms, Joint 580 ms, IDM 810 ms다. 초록에서는 영상 rollout 방식 1,081 ms, 1 step 캐시 방식 302 ms, ImageWAM 263 ms, 그리고 **prefix-only** 194 ms와 198 ms가 있다. 이 마지막 두 막대가 거의 같다는 것이 "최적화된 방식끼리는 이미지 편집 backbone의 지연 이득이 작다"는 신호다. 그림의 제목이 "같은 색끼리만 비교할 것"이라고 경고하는 이유는 GPU가 다르면 같은 모델도 시간이 달라지기 때문이다.

(일: 직접 그린 도식) 같은 값을 숫자만 모으면 파랑(RTX 4090) 167, 73, 약 750 ms, 주황(RTX 5090D V2) 190, 580, 810, 180 ms, 초록(A6000) 1081, 302, 263, 194, 198 ms다.

![results_bars LIBERO와 RoboTwin 성공률 비교](figures/11_diag_results_bars.png)

(일: 직접 그린 도식, 논문 표 값) 파랑은 embodied pretraining이 있는 모델, 주황은 없는 모델이다. 가로 막대 시작이 0이 아니다. 두 그림을 겹쳐 읽으면:

- **영상 foresight를 추론(inference)에 쓰는 WAM(Joint, IDM)은 느리고 성능은 같은 수준**이다(Fast-WAM 변형 비교). 지연을 3-4배 쓰고 얻는 이득이 이 벤치마크에서는 거의 없다.
- **co-training 유무**(주황 중 w/o video co-train)가 가장 큰 격차를 만든다(RoboTwin 8점).
- **embodied PT**는 LingBot-VA와 Motus에서 10점 안팎을 만든다(같은 모델의 O/X 비교). Fast-WAM은 PT 없이 이에 접근했으나 자기 O/X 비교는 없다.
- ImageWAM(93.4)은 RoboTwin에서 가장 높지만 Fast-WAM과의 차이는 1.5점이고 평가 조건은 논문마다 다르다.

### 9.5 영상/월드 모델 사전학습(pretraining)이 더하는 것

| 사전학습(pretraining) 종류 | 본 것 | 모델이 얻는 것 | 이 장의 증거 |
|---|---|---|---|
| VLM (이미지-글) | 정지 이미지 + 설명 | 물체 이름, 의미, 지시 이해 | pi0-small(VLM 없음)은 지시 따르기에서 열세. RT-2의 의미 일반화 |
| 비디오 모델 (Wan2.2) | 일반 영상 | 움직임, 접촉, 시간적 일관성의 prior | Fast-WAM이 로봇 사전학습(pretraining) 없이 높은 성능, w/o video co-train이면 크게 하락 |
| 로봇 사전학습(pretraining) (embodied PT) | 대규모 로봇 데이터 | 구체적 로봇 동역학, 행동(action) 분포 | LingBot-VA 80.6 → 92.9 (RoboTwin Easy), Motus 77.3 → 87.8 |
| 이미지 편집 모델 | 소스 + 지시 → 변환 이미지 | "지시에 따른 변화" prior | ImageWAM(편집 backbone) 성능, 백본에 따라 71-83 |

Week 7-9의 월드 모델 장이 다룬 "행동(action) 조건이 붙은 영상 예측"과, 이번 장의 WAM이 만나는 지점은 **영상 모델에 행동 토큰을 붙이는 방식(MoT, 공동 attention)**이다. 오디오-비디오(Week 10)는 이 장에 직접 나오지 않는다.

### 9.6 평가 조건 주의: 교수가 "동등한 기준"을 강조한 이유

결론부터 말하면, 점수를 비교하기 전에 시험 조건이 같은지부터 확인해야 한다. 교수가 논문을 읽을 때 설정을 먼저 보라고 한 이유다(CLOVA 41:41-43:02). VLA 계열에서는 "이렇게 하면 잘 된다"는 정석이 아직 정해지지 않았고, (i) **사전학습(pretraining)을 하는 설정인가 안 하는 설정인가**, (ii) **데이터셋을 쓰는가 안 쓰는가**(사용한 학습(training) 데이터), 그리고 가장 심각한 것으로 (iii) **성공/실패를 실제 로봇으로 쟀는가 시뮬레이션으로 쟀는가** 등이 논문마다 다르므로 설정을 먼저 읽고 나머지를 읽기를 추천한다고 했다. "뭐가 좋아요" 하고 한참 써 놓고 나중에 보니 설정이 달라서 좋았던 것일 수 있고, 비교할 때는 동등한 기준을 맞춰야 한다는 것이다(🎓 강의 메모, 문장은 정리). ImageWAM 소개 끝에서도 "어떤 데이터셋에서 쟀는지가 사람마다 설정이 엄청 달라 reproduce할 수 있을지 의문"이라고 같은 취지를 말했다(46:21). 이 장에서 그런 사례를 모아 둔다.

| 사례 | 달라지는 조건 |
|---|---|
| OpenVLA 대 pi0 (3.9절) | 평가 환경(저빈도 단일 팔 대 고빈도 양팔), 학습(training) 혼합 |
| Fast-WAM "x4" | 같은 구현 틀의 변형 비교 (원 논문 모델의 직접 비교 아님), GPU RTX 5090D V2 |
| ImageWAM "1/4, 1/6" | 기준이 영상 rollout 방식, GPU A6000 |
| "from WAN2.2" 행 | 학습(training) 조건이 원 모델과 같은지 불명 |
| ImageWAM의 LIBERO-Plus 83.1 | FLUX.2 4B 백본 결과, OmniGen2는 71.8 |
| 실세계 결과 | 과제 1개(Fast-WAM) 또는 4개(ImageWAM), 로봇 기종이 서로 다름 |

### 9.7 이번에 해소한 불확실성과 남은 것

| 항목 | v3의 상태 | 이번 결과 |
|---|---|---|
| pi0의 VLM freeze 여부 | 확인 못 함 | 논문에 freeze 서술 없음, "PaliGemma를 더 학습한다"고 적음 → **함께 학습(training)**. 슬라이드는 freeze를 말하지 않고, 교수는 수업에서 "얼려놓습니다"라고 말했으나(CLOVA와 Whisper v2 일치) 논문과 다름 |
| 슬라이드의 "Gemma 2.6B" | 3B와 불일치 | pi0 논문 Fig. 3의 라벨. PaliGemma 3B = 비전 약 400M + 언어 약 2.5-2.6B. 정확한 2.6의 출처는 확인 불가 |
| LingBot-VA 두 stream인가 세 stream인가 | 판단 유보 | **영상/행동(action) 두 stream** + frozen T5 cross-attention. 그림의 `Language Model` 상자는 T5 |
| "x4" 출처 | 확인 못 함 | Fast-WAM 초록의 "over 4x faster than existing imagine-then-execute WAMs". Fig. 4: IDM 810 대 190(4.26배), Joint 580(3.05배) |
| Fast-WAM Joint 지연 | 확인 불가 | **580 ms** (Fig. 4) |
| ImageWAM VAE frozen | 그림에만 | 논문 그림에서 VAE 포함 frozen, 본문은 "VLM과 이해 구성 요소" frozen 명시 |
| 슬라이드의 1/4, 1/6 | 영상 rollout 기준 | 확인: FastWAM-IDM 대비 0.243, 0.153. Fast-WAM(1 step) 대비 0.87, 0.74 |
| Fast-WAM 수치 | 표 값 | LIBERO/RoboTwin 표 재확인, 실세계는 그래프 근사 + w.o. 10% 명시 |

**여전히 남은 것**: (1) "Gemma 2.6B"의 정확한 값, (2) LingBot-VA 부분 denoise 상한(s=0.5 대 0.6, 논문 내부 불일치), (3) ImageWAM 논문의 표 2 GR00T N1 행(OpenVLA 행과 동일 숫자), (4) ImageWAM 본 실험 백본 명시, (5) Fast-WAM의 $\lambda$, 영상 해상도, VAE/T5의 freeze 여부, (6) Motus 논문 수치와 Fast-WAM 표의 "from WAN2.2" 행의 정의, (7) 슬라이드 p25의 애니메이션 세부(두 쪽의 차이는 부등호 표시), (8) CLOVA 전사의 깨진 구간(01:10, 47:41-47:58, 44:50 부근 "건설팅 티")과 끝인사 누락(전사가 51:37에서 끝남). 2026년 논문은 접근 가능한 판본(arXiv v1-v2)만 읽었고 버전에 따라 숫자가 바뀔 수 있다.

### 9.8 무엇이 아직 깨지는가 / 열린 문제

| 문제 | 설명 | 이 장의 근거 |
|---|---|---|
| **오차 누적과 낮은 신뢰도** | chunk와 사전학습(pretraining)으로 완화되나 여전히 고장난다. OpenVLA도 90% 미만 성공률(success rate)이라고 한계에 적었고 실세계 평가 과제가 한두 개에 그친다 | 3.8절, 6.11절 |
| **고빈도, 지연** | 큰 backbone의 추론(inference)이 느려 chunk, KV cache, 비동기 같은 우회가 필수 | 4.7절, 5.6절, 9.4절 |
| **영상 상상의 오류** | 만든 미래가 틀리면 행동(action)이 끌려간다. 영상 백본이 아직 물리적으로 불완전 | 7.1절, 8.2절 |
| **기억과 이력** | Fast-WAM은 현재 프레임만, OpenVLA는 이미지 한 장. 긴 과제에서 "방금 한 일"을 모름 | 3.8절, 6.11절 |
| **언어 보존** | 로봇 데이터만으로 학습하면 웹 지식이 흐려진다. RT-2는 co-fine-tuning으로 완화. pi0는 학습(training) 전체에서 VLM을 건드린다 | 3.8절, 4.8절 |
| **embodiment 차이** | 로봇마다 행동(action) 차원이 다르다. padding은 임시방편 | 기초 1.6 |
| **평가의 불일치** | 사전학습(pretraining), 데이터, 시뮬레이션/실제가 논문마다 달라 직접 비교가 어렵고, LIBERO는 천장에 가까워 변별력이 낮다 | 9.6절 |
| **효과의 원인 분리** | "영상 co-training이 효과"는 지지되나 "왜 효과적인가"(표현 학습(training)? 정규화?)는 열려 있다 | 6.8절, 8절 |
| **데이터 비용** | pi0는 약 10,000시간의 자체 데이터. 사람 원격조종이 병목 | 기초 2 |
| **해석 가능성** | Fast-WAM은 미래를 그리지 않아 모델이 무엇을 기대했는지 볼 수 없다 | 6.11절 |

### 9.9 자주 하는 혼동 모음

1. "VLA = VLM + 행동(action)"이라 모든 VLA가 같은 구조인가? 아니다. 행동을 **토큰**으로 낼지(OpenVLA) **연속 생성기**로 낼지(pi0)가 첫 번째 갈림길이다.
2. "WAM은 영상을 만들어서 행동(action)을 낸다"? Fast-WAM은 **만들지 않는다.** WAM의 정의는 학습(training) 때 미래를 모델링하는 것이다.
3. "mixture = 입력마다 전문가를 고르는 sparse MoE"? pi0, MoT는 **토큰 종류로 고정된 두 벌**의 가중치다.
4. "KV cache가 있으면 결과가 달라진다"? 아니다. 이미 푼 문제의 풀이를 다시 풀지 않고 베껴 쓸 뿐이라 답은 같다. 단 캐시가 유효하려면 prefix가 뒤를 보지 않도록 mask를 설계해야 한다.
5. "Fast-WAM이 모든 면에서 WAM을 이긴다"? 아니다. 이 벤치마크에서 **비슷하면서 더 빠르다**. LingBot-VA(92.2)에는 RoboTwin에서 0.4점 못 미친다.
6. "pi0는 VLM을 얼려 둔다"? 논문은 그렇게 쓰지 않는다. 함께 학습한다.
7. "시간 방향": pi0/LingBot-VA는 0이 노이즈, Fast-WAM/ImageWAM은 0이 데이터. 같은 시간 t라도 모델마다 출발점이 반대이니 식을 읽기 전에 어느 쪽이 0인지부터 확인한다.

---
