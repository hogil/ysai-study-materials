# 10_vlm 매핑표 (transcript -> 슬라이드)

- 슬라이드: `Week11/멀티모달및비디오 09 vlm.pdf` (38p)
- 녹취: `Week11/week11_lecture_transcript.md` (CLOVA 자동 전사, 87분). 타임스탬프는 녹취 파일의 `참석자 1 mm:ss` 헤더 기준. 줄번호는 같은 파일의 line.
- 확신도: 높음 = 슬라이드 키워드와 발화가 직접 일치 / 중간 = 흐름상 일치, 슬라이드 번호 인접 추정 / 낮음 = 오인식이 심해 문맥으로만 추정

| 녹취 (파일: 시각, line) | 슬라이드 | 내용 | 확신도 |
|---|---|---|---|
| week11: 00:16-08:12 (L14-L52) | p.2-7 | So far / Why VLMs in a generative-model course (조건 인코더, 데이터 엔진, 평가자 VLM-as-a-judge) | 높음 |
| week11: 08:42-14:12 (L57-L98) | p.9 | CLIP, N x N 유사도 행렬, 대칭 InfoNCE 수식 | 높음 |
| week11: 15:22-16:43 (L103-L113) | p.10 | CLIP zero-shot 분류 ("a photo of a {class}") | 높음 |
| week11: 17:19-19:56 (L116-L133) | p.11 | SigLIP, softmax -> pairwise sigmoid | 높음 |
| week11: 20:08-23:50 (L136-L158) | p.12 | CLIP/SigLIP 한계 (글로벌 벡터, 카운팅, 공간관계, bag of words) | 높음 |
| week11: 24:00-27:22 (L161-L183) | p.13-14 | VLM 공통 템플릿 (vision encoder -> connector -> LLM), 설계 선택 | 높음 |
| week11: 28:01-33:50 (L186-L221) | p.15 | Flamingo, Perceiver Resampler, 64 토큰, 비디오 프레임 | 높음 |
| week11: 34:31-38:12 (L227-L248) | p.16 | BLIP-2 Q-Former, 32 queries, 2 stage (ITC/ITM/ITG) | 높음 |
| week11: 39:11-41:34 (L254-L271) | p.17 | LLaVA, CLIP ViT-L/14, MLP 2층, GPT-4 instruction 데이터 | 높음 |
| week11: 42:21-44:55 (L274-L295) | p.18 | 해상도 vs 토큰 수, LLaVA-1.5 multi-resolution (split + resize) | 높음 |
| week11: 45:23-46:25 (L298-L305) | p.19 | Qwen2-VL dynamic resolution (녹취 "q1/qn" = Qwen) | 높음 |
| week11: 46:57-47:59 (L308-L311) | p.20 | 커넥터 비교표 | 높음 |
| week11: 47:59-49:08 (L314-L325) | p.22 | 3단계 파이프라인 (alignment, SFT, preference) | 높음 |
| week11: 50:21-51:24 (L329-L340) | p.23 | 데이터 (LAION, CC, MMC4, OBELICS, OCR/chart) | 높음 |
| week11: 52:48-55:52 (L343-L368) | p.24 | 환각 + preference (RLHF, RLAIF-V, DPO; 녹취 "BPO" = DPO) | 높음 |
| week11: 55:52-57:41 (L370-L379) | p.25 | 단계별 freeze/train 표 | 높음 |
| week11: 57:41-59:00 (L382-L388) | p.26-27 | 비디오가 어려운 이유 (프레임 수 x 토큰) | 중간 (36,864 수치는 슬라이드만) |
| week11: 59:01-1:00:52 (L391-L402) | p.28 | 프레임 샘플링 (uniform, keyframe, dynamic FPS) | 높음 |
| week11: 1:00:52-1:03:00 (L403-L412) | p.29 | 토큰 압축 (pooling, LLaMA-VID 프레임당 2토큰, token merging) | 높음 |
| week11: 1:03:00-1:06:38 (L413-L433) | p.30 | M-RoPE, Qwen2.5-VL 절대 시간 정렬, 3D RoPE 연결 | 높음 |
| week11: 1:07:11-1:10:53 (L436-L457) | p.31 | 긴 비디오 (메모리 뱅크, 스트리밍, 클립 분할+RAG), 열린 문제 | 높음 |
| week11: 1:11:23-1:15:39 (L463-L482) | p.32-33 | 이해+생성 통합, Chameleon early fusion (VQ 손실) | 높음 (모델명은 슬라이드에서) |
| week11: 1:15:39-1:17:58 (L484-L500) | p.34 | Transfusion (두 손실, causal + bidirectional) | 높음 (녹취 모델명 미인식) |
| week11: 1:17:58-1:20:23 (L503-L517) | p.35 | Janus (SigLIP vs VQ), BAGEL (Mixture-of-Transformers) | 높음 |
| week11: 1:20:23-1:21:53 (L519-L531) | p.36-37 | 평가(벤치마크, 환각 낚시 질문), 요약 | 중간 (벤치마크 이름은 슬라이드) |
| week11: 1:21:53-1:22:39 (L533-L536) | p.37-38 | Cosmos 3 / MovieDream 류 연결, 다음주 VLA | 중간 |
| week11: 1:22:39-끝 (L538-L570) | (없음) | 기말고사 일정 잡담 (15주차), 퀴즈 3 | - |
| 다른 주차 (Week2 flow matching, Week3 3D RoPE) | p.30, p.34 의 "cf." | 본 챕터에서는 슬라이드 cf. 표기와 week11 발화만 사용, 타 주차 transcript 내용은 인용하지 않음 | - |

## 오인식 정정 목록
- "VRM / 브이알엠 / 에덜랜드" = VLM / LLM
- "블랙 2 / 블리트 / 슈포머 / 큐 포머" = BLIP-2 / Q-Former
- "q1 / qn / 큐맨 / qva" = Qwen / Qwen2-VL 계열
- "플라밍고 퍼시벌 리샘플러" = Perceiver Resampler
- "NFN" = NFNet, "128k" = 슬라이드 기준 158K
- "BPO" = DPO, "RRHF/RNHS" = RLHF
- "인프앤c / 인거 앤티" = InfoNCE
- "이밸류에이터/지어지" = evaluator / judge
- "엠 로프" = M-RoPE, "에이치드 크로스 어텐션" = gated cross-attention
- "베이글" = BAGEL, "야누스" = Janus
