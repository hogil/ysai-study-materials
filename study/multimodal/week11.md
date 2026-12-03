# Multimodal Week 11 정리 — Vision-Language Models (CLIP/SigLIP, Connector, 학습 레시피, Video VLM, 통합 이해·생성)

- 슬라이드: `멀티모달및비디오 09 vlm.pdf` (38쪽) / 녹취: week11_lecture_transcript.md (87분, 화자 표기 "참석자 1"=교수)
- 약칭: [VLM] = 09 vlm.pdf. 오인식 교정 예: "라바"=LLaVA, "플라밍고"=Flamingo, "블립2/블랙 2"=BLIP-2, "큐포머"=Q-Former, "엠 로프"=M-RoPE, "야누스/베이글"=Janus/BAGEL, "퍼시버 리샘플러", "인포 NC"=InfoNCE.
- 주의: 녹취 타임스탬프는 `분:초` 형식(예 1:04:06은 1시간 4분).

## 1. 【최우선】 녹취록 ↔ 슬라이드 매칭표

| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:16~04:04 | 오늘 순서 개괄. VLM = 비주얼 입력+언어 입력 → 언어 출력. 생성 모델 수업에서 다루는 이유 3가지 중 (1) 조건 인코더: 텍스트 토큰을 cross-attention으로 비디오 생성에 사용, 통짜 self-attention 구조도 | [VLM] p.2~5 (Overview, Why VLMs in a generative-model course? — Condition encoder) |
| 03:27~04:04 | (2) Data engine: 비디오-텍스트 쌍을 사람이 만들기 어려우니 VLM에 비디오를 넣어 설명(re-captioning)시킴 | [VLM] p.4, 6 (Data engine: Re-captioning training videos) |
| 04:04~08:12 | (3) Evaluator = VLM-as-a-judge: 생성 영상/이미지를 VLM에 넣어 "뭐가 이상한가/물리적으로 말이 되나" 질문. **주의**: 평가 프로토콜(질문, 생성 프롬프트, 점수 스케일 1~5 vs 1~10)에 따라 신뢰도가 크게 달라짐 → 논문의 설정을 꼼꼼히 읽을 것 | [VLM] p.4, 7 (Evaluator: VLM-as-a-judge) |
| 08:42~14:12 | **CLIP**: 이미지 인코더+텍스트 인코더, N장 이미지·N개 텍스트의 N×N cosine similarity 행렬, 대각=positive pair, 나머지=negative pair. 행 방향/열 방향 cross-entropy(softmax) 두 개를 평균 = symmetric InfoNCE. 웹에서 모은 대규모 image-text pair로 contrastive pre-training | [VLM] p.9 (CLIP, Symmetric InfoNCE, N×N matrix, Diagonal = positive pairs, 400M pairs) |
| 15:22~16:43 | CLIP zero-shot classification: 클래스명을 "a photo of a {class}" 프롬프트로 만들어 텍스트 인코더 → 이미지 feature와 cosine similarity 최대인 클래스 선택 | [VLM] p.10 (Zero-shot classification, argmax cos) |
| 17:19~20:08 | **SigLIP**: softmax(N-way CE) 대신 **pairwise sigmoid** loss(모든 (i,j) 쌍을 독립 이진분류). 제로샷 등 downstream 성능 우수, 이후 사실상 표준 비전 인코더 | [VLM] p.11 (SigLIP: Softmax → pairwise sigmoid, Default vision encoder in recent VLMs) |
| 20:08~24:00 | **CLIP/SigLIP 한계**: (1) 이미지당 global vector 하나 (2) counting(강아지 몇 마리) 약함 (3) 공간관계(왼쪽/오른쪽) 약함 (4) fine-grained grounding 약함(택시 뒤에 매달린 사람) (5) 텍스트 인코더가 bag of words처럼 동작(단어 순서 구분 못 함) → LLM처럼 visual token을 읽는 모델 필요 | [VLM] p.12 (Limits of CLIP & SigLIP) |
| 24:00~27:22 | 공통 틀: Vision encoder → (Projection) Connector → LLM. 설계 고려: 이미지 토큰 몇 개? 어디에 주입(입력 vs cross-attention)? 무엇을 freeze? | [VLM] p.13~14 (Connecting Vision to LLMs, A common template: design choices) |
| 28:01~34:25 | **Flamingo**: interleaved image-text 입력, frozen NFNet 비전 인코더, **Perceiver Resampler**(입력 토큰 수와 무관하게 learned latent queries(64개)가 cross-attention → 고정 64 토큰), gated cross-attention을 frozen LLM에 삽입. 비디오 프레임도 동일 모듈로 처리 가능 | [VLM] p.15 (Flamingo, Perceiver Resampler: variable features → 64 tokens, same module for images and video frames) |
| 34:31~38:12 | **BLIP-2**: frozen image encoder + frozen LLM 사이 **Q-Former**(32 learned queries). Stage 1 표현학습(ITC contrastive, ITM matching, ITG generation loss), Stage 2 생성학습(linear로 차원 맞춰 query가 LLM의 soft prompt로 작용). 교수: "되게 중요한데 지금은 덜 쓰임" | [VLM] p.16 (BLIP-2: Q-Former, 32 learned queries, Stage 1 ITC/ITM/ITG, Stage 2, Queries → soft prompts) |
| 38:12~39:00 | Flamingo vs BLIP-2 대비: BLIP-2는 LLM을 완전 frozen해 LLM 능력 보존, Flamingo는 LLM 블록 사이에 모듈 삽입이라 엄밀히는 약간 수정 | [VLM] p.20 (Comparison 표) |
| 39:11~42:21 | **LLaVA(-1.5)**: CLIP ViT-L/14 + projector(처음 linear 1층 → 1.5에서 2-layer MLP) + Vicuna LLM. GPT-4(이미지는 안 보고 caption+bounding box만 입력)로 instruction 데이터 생성(158K; 녹취는 "128k"로 오인식, 슬라이드는 158K). Visual instruction tuning, **2-stage**: Stage 1 projector만, Stage 2 projector+LLM; 비전 인코더는 frozen — 이후 표준 | [VLM] p.17 (LLaVA-1.5: 2-layer MLP projector, GPT-4 writes 158K, Stage 1/2) |
| 42:21~45:23 | 해상도 vs 토큰 수 트레이드오프: LLaVA-1.5 multi-resolution(패치를 분할해 각각 인코딩 + 전체를 리사이즈한 이미지를 추가) → 다양한 크기에 강하나 토큰/계산량 증가 | [VLM] p.18 (Multiple Resolutions: More pixels → more tokens → more compute) |
| 45:23~46:57 | **Qwen2-VL dynamic resolution**: 이미지 크기에 따라 토큰 수가 가변(예: 큰 이미지 11,000+ 토큰, 작은 28×224는 8 토큰) | [VLM] p.19 (Dynamic resolution) |
| 46:57~47:59 | 커넥터 비교 정리: Flamingo(Perceiver+gated xattn, 64, frozen LLM), BLIP-2(Q-Former, 32, frozen), LLaVA(MLP projector, 576(336px), fine-tuned), Qwen2-VL(MLP + 2×2 merge, dynamic, fine-tuned) | [VLM] p.20 (Comparison 표) |
| 47:59~50:21 | **3단계 학습**: ① alignment pre-training(이미지-캡션 pair, 커넥터만 학습, "정렬"=이미지와 텍스트를 같은 공간에) ② instruction tuning/SFT(VQA, 대화, OCR, 차트, 문서) ③ preference learning(RLHF/DPO) | [VLM] p.22 (Three-stage pipeline) |
| 50:21~52:48 | 데이터: caption pair(LAION, CC), interleaved document(MMC4, OBELICS), OCR/차트/문서, 강한 LLM이 만든 synthetic instruction | [VLM] p.23 (Data) |
| 52:48~55:52 | **Hallucination**: VLM이 이미지에 없는 객체를 설명(배 색을 물으면 없는 배를 답함). RLHF는 사람이 좋아하는 답을 학습해 오히려 과적합 가능, hallucination 없는 답에 reward, 사람 피드백이 비싸 오픈소스 모델 피드백(RLAIF-V), DPO로 (충실한, 환각) 쌍 학습 | [VLM] p.24 (Hallucination and preference learning: LLaVA-RLHF, RLAIF-V, DPO) |
| 55:52~57:41 | **단계별 학습 대상**: 비전 인코더는 대부분 frozen(instruction tuning에서 일부 fine-tune), 커넥터는 초반에 주로 학습, LLM은 초반 frozen→이후 학습. 작은 커넥터를 먼저 학습한 뒤 큰 모듈(LLM, 비전)을 풀어야 안정적 | [VLM] p.25 (What to train at each stage 표) |
| 57:41~59:36 | 비디오가 어려운 이유: 프레임마다 토큰 → 토큰 폭증(예: 576×64=36,864), 인접 프레임 중복, 시간 순서 중요, 이미지용 VAE가 시간 redundancy를 못 줄임 | [VLM] p.26~27 (Video VLMs, Why video is hard) |
| 59:36~1:01:00 | **Frame sampling**: uniform(8~32 프레임, 가장 단순·대체로 잘 됨), keyframe selection(유사도로 변화 큰 곳 / 질문(query)에 맞는 프레임), Dynamic FPS(Qwen 계열은 FPS를 바꿔가며 학습) | [VLM] p.28 (Uniform sampling, Keyframe selection, Dynamic FPS (Qwen2.5-VL)) |
| 1:00:52~1:03:00 | **Temporal token compression**: 프레임별 spatial pooling, LLaMA-VID(프레임당 2토큰: context token + content token), token merging(비슷한 토큰을 공간·시간에서 병합). 경량화에도 쓰임 | [VLM] p.29 (Temporal token compression) |
| 1:03:00~1:06:38 | **M-RoPE**(Multimodal RoPE): 단순 flatten은 같은 위치의 다음 프레임 토큰이 H×W만큼 멀어지는 문제 → 시간·높이·너비 ID를 분리해 같은 시간 토큰은 같은 t를 공유. Qwen2.5-VL은 시간 ID를 **절대 시간**에 정렬 → "몇 초에 넘어지나" 같은 초 단위 event localization. 비디오 생성의 3D RoPE(Week 3), 오디오-비디오 RoPE(Week 10)와 연결 | [VLM] p.30 (M-RoPE, Qwen2.5-VL temporal IDs aligned to absolute time, cf. 3D RoPE) |
| 1:07:11~1:11:15 | **Long video**: 컨텍스트 윈도우 초과 → memory bank/streaming encoder(sliding window로 스트리밍하며 중요한 것만 저장), 클립 단위로 미리 분할 후 질문과 관련된 클립을 retrieve해서 답함(RAG 유사). 미해결: temporal reasoning(순서), causality(왜 넘어졌나), event counting(샌드백 몇 번) — 연구 주제로 추천 | [VLM] p.31 (Long video understanding, Open problems) |
| 1:11:23~1:14:16 | **통합 이해·생성(초기)**: VLM의 vision을 출력에도. Chameleon류 early fusion: 이미지를 VQ(vector quantization) 토큰으로 바꿔 하나의 autoregressive transformer가 텍스트+이미지 토큰을 next-token으로 학습. 한계: VQ 정보 손실, 대규모 학습 불안정 | [VLM] p.32~33 (Unified Understanding & Generation; Chameleon: early fusion, VQ loses detail, training instability) |
| 1:15:39~1:17:58 | **Transfusion**: 하나의 transformer, 두 loss — 텍스트는 next-token prediction, 이미지는 연속 latent에 diffusion(flow matching도 가능). attention: 텍스트는 causal, 한 이미지 내부는 bidirectional (고양이 귀는 다른 부분을 봐야 알 수 있음) | [VLM] p.34 (Transfusion: One transformer, two losses; causal vs bidirectional attention) |
| 1:17:58~1:20:23 | **Janus**: 이해용 인코더(SigLIP) ≠ 생성용 토크나이저(VQ), 인코더 분리·transformer 공유. **BAGEL**: Mixture-of-Transformers(understanding expert / generation expert, 사이를 self-attention으로 연결), interleaved web+video 데이터 학습, editing·world navigation 능력이 창발(교수는 world navigation은 직접 읽어보라고 함) | [VLM] p.35 (Janus and BAGEL) |
| 1:20:23~1:21:53 | **평가**: VLM 벤치마크. 교수가 hallucination 낚시 질문(바다에 없는 배 색깔)이 들어 있는 벤치마크 강조(POPE 추정) 및 요약: CLIP/SigLIP → connector+LLM → 비디오 토큰 문제 → 통합 모델 | [VLM] p.36~37 (Evaluation: MMMU, Video-MME, POPE; Summary) |
| 1:21:53~1:22:39 | 다음 주: VLA = VLM + action head. 한 transformer에 여러 modality 구조는 Cosmos 3 등에서 다시 나옴 | [VLM] p.38 (Next week) |
| 1:22:39~ | 기말고사 일정(아래 시험 단서) | (슬라이드 없음) |

## 2. 시험 단서
- 1:22:39: **기말고사는 15주차에 본다**(16주차까지 끌지 않음). 날짜는 녹취가 오인식("14일 2월 17일 15주차가 14일") — 날짜 단정 불가, 공지 확인 필요. 수강생 대화에서 "퀴즈 3도 봐야 되잖아"라는 언급 → 퀴즈 3 존재(날짜 불명).
- 20:08 "정말 잘 쓰이고 있는데 한계가 좀 있습니다. 잘 기억해놔 주시면 좋은데" → CLIP/SigLIP 한계.
- 31:29~ Perceiver Resampler: "이런 원리는 여기저기 cross-attention에서 계속 쓰이니 잘 기억해 두시면 좋고".
- 34:31: BLIP-2 "되게 중요한데 지금은 덜 쓰인다".
- 1:06:38: M-RoPE/RoPE는 "되게 중요한 기술"(여러 곳에 쓰임).
- 1:21:53: 통합 transformer 구조는 "잘 기억을 해 두시기 바랍니다".
- 06:54: VLM-as-judge 평가 설정(프롬프트, 점수 범위)을 반드시 확인하라는 당부.
- 32:58: Gated cross-attention dense layer 세부는 "오늘 수업 흐름상 별로 중요하지 않다"(비중요). 1:13: VQ 상세는 "2교시 분량"이라 생략.
- "시험에 나온다/꼭" 같은 직접 표현은 확인되지 않음.

## 3. 핵심 개념·정의·수식
- **CLIP**: 이미지/텍스트 인코더, N×N cosine 유사도, 대각 positive. L = ½(CE_{image→text} + CE_{text→image}) = symmetric InfoNCE. 각 행/열 softmax 분모는 j=1..N 전체 합.
- **Zero-shot 분류**: 클래스명을 프롬프트화 → argmax cos(image, prompt).
- **SigLIP**: softmax → pairwise sigmoid(모든 쌍 독립 이진 분류). 최근 VLM의 기본 비전 인코더.
- **한계**: global vector 1개, counting/공간관계/fine-grained grounding 약함, 텍스트 인코더 = bag of words.
- **VLM 템플릿**: Vision encoder → Connector → LLM. 선택지: 토큰 수, 주입 위치(input vs cross-attn), freeze 대상.
- **Perceiver Resampler(Flamingo)**: 가변 feature → learned latent query 64개 cross-attention → 고정 64 토큰(비디오도 가능). **Q-Former(BLIP-2)**: 32 learned query; Stage1 ITC/ITM/ITG, Stage2 soft prompt. **LLaVA**: MLP projector, 576 토큰(336px), GPT-4 instruction 데이터 158K.
- **3단계**: alignment(커넥터만) → instruction tuning(커넥터+LLM, 비전 frozen/tuned) → preference(RLHF/DPO).
- **Video 병목**: 토큰 = 프레임당 토큰 × 프레임 수 (576×64=36,864). 대응: frame sampling, token compression/merging, M-RoPE, memory bank/retrieval.
- **M-RoPE**: t, h, w 별도 회전 ID; Qwen2.5-VL은 시간 ID를 절대 시간에 정렬.
- **통합 모델**: Chameleon(VQ 토큰, 단일 AR), Transfusion(text CE + image diffusion, causal/bidirectional), Janus(SigLIP 이해 + VQ 생성), BAGEL(MoT).
- **벤치마크**: MMMU(대학 수준 멀티모달 추론), Video-MME(비디오 이해), POPE(객체 환각). 주의: contamination, LLM-as-judge bias, text-only shortcut.

## 4. 슬라이드 vs 녹취 차이
**슬라이드엔 있으나 녹취에서 거의 안 다룸**: p.36 벤치마크 MMMU/Video-MME 세부 및 Caveats(contamination, LLM-as-judge bias, text-only shortcut) — 녹취는 환각 낚시 질문만 언급; p.12 목록 중 일부, p.25 표의 세부 셀, p.37 Summary 문구; Transfusion의 "diffusion on continuous latents" 외 세부.
**녹취에만 있고 슬라이드에 없음**: 단위 예시(익스트림 스포츠 이미지로 이상한 점 묻기, 강아지 10마리 counting 예, "I'd horse" 단어 순서 예시), 심리학의 기억 조작 비유(hallucination), 연구 주제 추천(temporal ordering/causality/event counting), RLHF 과적합으로 인한 엉뚱한 답, 기말고사/퀴즈 3 공지.

## 5. 예상 문제
1. CLIP의 학습 방식과 손실을 설명하라. → N×N cosine 유사도 행렬에서 대각=positive, 나머지=negative; 이미지→텍스트, 텍스트→이미지 cross-entropy(softmax)의 평균(symmetric InfoNCE); 웹 image-text pair 사용.
2. SigLIP이 CLIP과 다른 점과 CLIP/SigLIP의 공통 한계는? → softmax N-way CE 대신 모든 쌍에 pairwise sigmoid; 한계는 이미지당 global vector 하나, counting/공간관계/grounding 약함, 텍스트 인코더가 bag-of-words.
3. Perceiver Resampler와 Q-Former의 공통 원리와 차이는? → learned query가 이미지 feature에 cross-attention해 고정 개수 토큰 출력(64 vs 32); Flamingo는 gated cross-attention으로 frozen LLM에 주입(비디오 가능), BLIP-2는 2단계(ITC/ITM/ITG 후 soft prompt로 frozen LLM에 연결).
4. VLM의 3단계 학습과 각 단계의 학습 대상은? → alignment(커넥터만 학습, 인코더·LLM frozen), instruction tuning(커넥터+LLM, 인코더 frozen 또는 tuned), preference learning(RLHF/DPO, LLM 학습; 환각 감소 목적).
5. 비디오 VLM의 핵심 병목과 해결책, M-RoPE의 역할은? → 토큰 수 = 프레임당 토큰 × 프레임(576×64=36,864), 중복·시간순서; frame sampling, token compression/merging, memory bank/retrieval; M-RoPE는 t/h/w ID를 분리해 같은 시간 토큰이 같은 t를 공유, Qwen2.5-VL은 절대 시간에 정렬해 초 단위 event localization.
