# 매핑: 07_forcing (슬라이드 `멀티모달및비디오 forcing.pdf`, 38p) ↔ 강의 녹취

녹취 파일: `D:\project\YSAI-26-2\Multimodal\Week8\week8_lecture_transcript.md` (2026-10-19 강의, 58분 24초, 368줄).
이 녹취에는 `MM:SS` 타임스탬프가 없다. 아래 위치는 **줄 번호**로 표기한다. 다른 주차 녹취는 forcing 내용을 다루지 않는다(Week9는 시험 공지 후속만 해당).
슬라이드는 텍스트가 거의 없어 이미지로 렌더링해 확인했다(p14, 16, 17, 21, 25, 26, 28, 32 등). 녹취 머리말에 "슬라이드: 미업로드"라고 되어 있으나 PDF는 Week8 폴더에 있다.

| 녹취 줄 | 내용 | 슬라이드 p | 신뢰도 |
|---|---|---|---|
| L10-27 | 월드 모델 복습, AR 비디오 생성, 통 생성 DiT의 train/sample 불일치 | 3-6 | 높음 |
| L28-50 | Forcing의 목표, DiT vs AR 장단점(화질/스트리밍), 왜 DiT 먼저 학습 후 AR 주입 | 7-8 | 높음 |
| L52-68 | RNN형 동작, Causal attention 마스크 | 9 | 높음 |
| L71-83 | 언어모델 Teacher Forcing 설명 | 10 | 높음 |
| L84-98 | 비디오 Teacher Forcing, 결합확률 식 | 11 | 높음 |
| L99-113 | Diffusion Forcing (클린 -> 노이지, 프레임별 t) | 12 | 높음 |
| L114-121 | TF vs DF 비교 (공유 t vs 독립 t, "30" 예시) | 13 | 높음 |
| L122-158 | 개념 그림(축 설명, full-seq / TF / DF의 샘플링과 학습) | 14 | 높음 |
| L163-175 | 함정: frame-wise loss, Exposure bias, 모델 A/B/C 예시 | 15-16 | 높음 |
| L176-183 | Self Forcing 아이디어 (자기 출력으로 학습, TF 제거) | 17 | 높음 |
| L184-192 | 3종 나란히 비교, post-training, self-rollout | 18 | 높음 |
| L194-208 | KV caching 설명 (추론 전용) | 19 | 높음 |
| L209-213 | 학습/추론 mismatch | 20 | 높음 |
| L214-232 | 학습 중 KV caching, 마스크 불필요, Flash Attention | 21 | 높음 (L224-225는 교수가 슬라이드 가림을 언급) |
| L233-239 | Holistic distribution matching loss | 22 | 중간 (교수가 "자세한 설명 안 함". DMD라는 이름은 슬라이드 27/32에서 확인) |
| L240-262 | 긴 비디오, 슬라이딩 윈도우, 양방향은 KV 못 씀, 재계산 문제 | 23-25 | 높음 |
| L263-275 | Rolling KV cache | 26 | 낮음 (교수가 "방식을 까먹었다"며 설명 포기, 논문 참조로 넘김) |
| L276-282 | 구현 디테일, frame-wise vs chunk-wise (chunk=3) | 27 | 높음 |
| L283-299 | VBench, throughput/latency 비교 | 28-29 | 높음 (L292-298 교수 예시 수치가 횡설수설, 표 수치로 재구성) |
| L301-311 | 정성 비교, Exposure bias 사례 | 30-31 | 중간 |
| L312-313 | Ablation | 32 | 중간 |
| L315-326 | 응용(any-conditional DiT), MotionStream | 33-34 | 높음 |
| L328-333 | 후속 forcing 논문(Pack/Rolling/Memory/...) | 35-36 | 높음 |
| L337-364 | 시험(중간고사) 공지, 점수 비율 | 37 | 높음. 단, Week9 L19에서 중간고사 취소됨 |

## 오인식 보정 메모
- "폴싱/피처 폴싱/티션 폴싱/디피션 폴싱" = forcing / teacher forcing / diffusion forcing
- "커서 어텐션/커슬/커설" = causal attention, "케이브/KB/kv" = KV
- "골드 모델" = world model(L49), "오토리그레스/오토레이" = autoregressive
- "홀리스틱 디트레션 매칭" = holistic distribution matching, "스루풋/레이턴시/익스포저 바이러스" = throughput/latency/exposure bias
- "1 2.1" = Wan2.1, "스카이힐스" = SkyReels, "퍼즈빌드" = Pyramid Flow(추정, 표에는 SkyReels-V2, MAGI-1, CausVid, NOVA, Pyramid Flow)
- L216 "플로우 매칭": 이 모델의 학습 목적이 flow matching 계열임을 전제
