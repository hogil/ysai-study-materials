# 강의 녹취 v2 재전사 보고서 (Week 14, Memory)

산출물 (모두 신규 파일)
- `Multimodal/Week14/week14_lecture_transcript_v2.md` (+ `.segments.json` 본 패스 원시 세그먼트, `.log.json` 결정 로그)
- `tools/transcribe_audio_v3.py` (v2 복사본 + `--base-terms`, `--prompt-intro` 옵션만 추가. 이유: v2의 BASE_TERMS가 VLA/RL 강의용 용어라 World-Model Memory 강의에 그대로 쓰면 핫워드 편향이 생길 수 있음. 디코딩/VAD/전처리/후처리 로직은 v2와 동일)
- 입력: `멀티모달1130 Memory.m4a` (2026-11-30, 2960.2 s = 49분 20초), 슬라이드 `멀티모달 12 Memory.pdf` (31쪽, 주제: World Model의 Memory, Explicit vs Implicit memory, MosaicMem)

## 1. 사용한 설정
- faster-whisper large-v3, float16, RTX 4060 Ti, `language='ko'`, beam 5 / best_of 5, temperature (0.0, 0.2, 0.4, 0.6), `condition_on_previous_text=False`, `no_speech_threshold=0.6`, `compression_ratio_threshold=2.4`, `log_prob_threshold=-1.0`, `hallucination_silence_threshold=2.0`, word_timestamps, suppress_blank. Silero VAD threshold 0.3 / min_silence 700 ms / pad 300 ms / min_speech 250 ms.
- 전처리: 16 kHz mono + highpass 80 Hz + 고정 게인 **+5.3 dB** (1초 RMS 90퍼센타일을 -26 dBFS로, 0~20 dB 클램프, soft limiter). 측정 레벨(highpass 후, 1초 RMS): 중앙값 -38.5 dBFS, p90 -31.3, p10 -57.2, 피크 0.54. loudnorm/dynaudnorm은 W12/W13 보고서의 이유(VAD가 조용한 음성을 버림)로 사용하지 않음.
- 핫워드(슬라이드 기반): 슬라이드에서 PyMuPDF로 영문 빈출어(MosaicMem 48, World 44, Explicit 43, Implicit 41, Model 38, Result 30, memory 26, retrieval 11, latent 8, RoPE 7, PRoPE 5, WarpRoPE 3, WarpLatent 3, LiveWorld, WorldPack, SIGGRAPH 등)를 확인하고, 소문자 용어가 자동 추출에서 빠지므로 `--base-terms`로 직접 지정: MosaicMem, world model, explicit memory, implicit memory, memory, retrieval, latent, WarpLatent, WarpRoPE, PRoPE, RoPE, ControlNet, 3D Gaussian splat, point cloud, voxel, GEN3C, Uni3C, Context-as-Memory, WorldPack, WorldPlay, RTFM, LiveWorld, VLM, camera pose, egomotion, patch, attention, VAE, temporal unfold, ablation, consistency, SIGGRAPH, NeurIPS 뒤에 자동 추출 용어(World, Explicit, ... Conditioning). 서두 문장: "이 강의는 멀티모달 월드 모델의 메모리를 다루며, ...". 전체 문구는 `.log.json`의 `prompt`.
- 소요 시간: 파이프라인 전체 195 s (본 패스 193 s, 갭 재전사 포함). 이후 끝 60 s 점검용 재전사 1회(약 1분)는 별도 확인용이며 산출물에는 반영하지 않음.

## 2. 제거된 세그먼트 (전수)
없음 (0건). 반복 루프 0건, degenerate(zlib>3) 0건, 파일 경계 환각 문구 0건. 본문에서 "구독/자막/시청/MBC/아멘/기도/다음 영상/감사합니다/예수" 패턴을 전수 검색한 결과 환각 문구 없음 ("좋아요" 4건은 "높을수록 좋아요" 등 정상 발화, "기도" 2건은 "움직임들이 다 그런 거에 담겨", "…기도 해요"의 일부).

## 3. 커버리지 점검
| 항목 | 값 |
|---|---|
| 오디오 길이 | 2960.2 s |
| Silero VAD 음성 길이 (th 0.3) | 1945 s (66%) |
| 전사 세그먼트 시간 합집합 | 2521 s (85%) |
| 최종 세그먼트 / 글자 수 | 279 / 14,090 (타임스탬프 제외) |
| chars/min | 285.6 (14,090 / 49.33분) |
| 본 패스에서 30 s 초과 공백 | 1곳: 48:27-49:20 (53 s) |
| 최종 transcript의 30 s 초과 공백 | 없음 |

- 공백 1곳 (48:27-49:20, RMS -33.4 dBFS)은 **침묵이 아니라 실제 발화**. VAD off + 피크 0.7 기준 gain 부스트로 재전사하여 4개 세그먼트 중 3개 삽입 ("질문 있으실까요?", 카메라 포즈 관련 질의 응답 조각 등), 1개("이렇게까지 하면 오늘 제가 준비한 내용을 다 보셨습니다", 시간창 조건상 본 패스 마지막 세그먼트와 겹쳐 미삽입)는 삽입되지 않음. 갭 재전사에서 환각 제거 0건.
- 보조 에너지 점검 (1초 RMS가 하위 25% + 6 dB를 넘는데 본 패스 세그먼트가 없는 8초 이상 구간): 0곳.
- 파일 처음 60 s: 00:01부터 이미 발화 중 (첫 세그먼트 "그리고 이게 그냥 여기는 방 하나 그림을 그려놨는데, ..."). 앞 문장이 없는 채로 시작하므로 **녹음은 강의 중간(월드 모델 소개 슬라이드)에서 시작**함. 인사/제목 소개는 없음. 이 60 s에서 환각 없음 (첫 세그먼트 no_speech_prob 0.07).
- 파일 마지막 60 s: 본 패스는 48:27에서 끝났고, 이후는 위 재전사로 복구. 끝은 강의자의 마무리("오늘 제가 준비한 내용을 다 보셨습니다. 질문 있으실까요?") 뒤에 짧은 질의 조각이 이어지다가(약 49:00~49:14) 녹음이 49:20에 끝나는 구조로 보이며, 문장 중간에 잘린 것은 아님. 단 마지막 두 문장("VLT나 이런 게 좋습니다. 아니면 퀄리티를 돌리지는 않습니다.")은 음량이 매우 낮고 (no_speech_prob 0.59, avg_logprob -1.12) 용어가 불확실함.
- 확인용 재전사 관찰 (산출물 미반영): VAD off + 부스트로 2890 s 이후를 핫워드 있음/없음 두 가지로 다시 돌린 결과, 핫워드 사용 시 EOF를 넘는 시각(2945-2975 s)에 "이 영상은 MosaicM의 웹사이트에서 촬영되었습니다"라는 환각성 문장이 나옴 (md에는 들어가지 않음). 핫워드 없음에서는 2926-2932 s에 "그..." 4회 반복(필러/잡음 루프)이 나옴 (역시 md에 없음).

## 4. 핵심 용어 출현 횟수 (정규식 근사, `.md` 본문 기준)
| 용어 | 횟수 | 비고 |
|---|---|---|
| memory / 메모리 | 7 / 27 | |
| explicit (영) / 명시 / "익스플\*" | 12 / 7 / 4 | "익스플리셋/익스플레이스"는 오인식 표기 |
| implicit (영) / 암묵·암시 / "인플\*" | 8 / 5 / 6 | "인플리셋/인플레스틱/인플리스"는 implicit 오인식 표기 |
| MosaicMem (표기 포함) | 4 ("MosaicMem" 3 + "MosaicMemory입니다" 1; "모자잉 메모" 1) | |
| retrieval / 리트리\* | 4 / 1 | |
| latent / 레이턴트류 | 7 / 5 | |
| Warp / 워핑 | 3 / 1 | WarpLatent, WarpRoPE 표기는 0 |
| RoPE (영) | 0 | "로프/루프"로 6회 표기됨 ("루프를 잘 계산하는 방법" 등) |
| PRoPE | 0 | |
| attention / 어텐션 | 10 / 3 | |
| VAE (조사 결합 포함) / "VA" | 약 5 / 1 | |
| ControlNet(컨트롤넷) | 3 | |
| Gaussian splat / point cloud / voxel / depth | 1 / 1 / 2 / 4 | |
| VLM | 2 | |
| Cosmos ("코스노스3/코스모스3") | 3 | |
| PSNR | 2 | |
| temporal unfold | 1 | |
| ablation (영) | 0 | "어벌레이션" 1회 |
| Context-as-Memory | 1 ("context" 표기) | |
| WorldPack / WorldPlay / RTFM / LiveWorld / GEN3C / Uni3C | 0 | 슬라이드의 "관련 논문" 나열이며 강의자가 읽었는지 오디오로 확인하지 않음 |
| SIGGRAPH / NeurIPS / ICLR | 0 | 같은 이유 |

## 5. 잔여 문제 (정확도 수치는 측정하지 않음, 사람 정답 없음)
- **핫워드 편향 치환 의심**: 용어가 다른 낱말을 대체한 것으로 확정할 수 있는 사례는 찾지 못함 (VLA/SAC/RL 등 이전 강의 용어는 0건으로, `--base-terms` 교체 효과). 다만 "MosaicMemory입니다", "모자잉 메모", "MosaicMem"으로 표기가 흔들림.
- 영문 용어의 한국어 음차 오인식(치환 없이 그대로 남김): RoPE -> "로프/루프", PRoPE 미등장, implicit -> "인플리셋/인플레스틱/인플리스", explicit -> "익스플리셋/익스플레이스", Cosmos -> "코스노스", DiT -> "DIT/DLT", KV cache -> "KVC", VAE -> "VA/VA 모델 맴", SLAM -> "슬램", ablation -> "어벌레이션", Gaussian splat -> "스플렛", "홀스윙 할 때 KVC"(문맥상 LLM/생성 시 KV cache 관련 발화로 추정, 미확인).
- 마지막 구간: 본 패스 마지막 세그먼트(2876.8-2907.6 s) 끝이 "그렇게까지 하면 오늘 잘하셨습니다"인데, 재전사에서는 같은 시각에 "이렇게까지 하면 오늘 제가 준비한 내용을 다 보셨습니다. 질문 있으실까요?"가 나옴. 본 패스 표기가 오인식일 가능성이 높지만 원문을 바꾸지 않고 그대로 두었음. 마지막 질의 조각(48:34 단락 후반)은 질문자 발화로 보이며 내용 신뢰도 낮음.
- 수식 설명 부분(약 32:49-36:09, query/key/value 트랜스포메이션 전개)은 "퀄이", "다프로덕트", "컬이/힐" 등 수식 낭독이 깨져 있음.
- 그 외 일반어 오류 예: "하나의 행성하는 계열의 아키텍처"(VLM 관련, 실제 문구 미확인), "쓰레기 공간"(문맥상 3D 공간 관련 발화로 보임), "팅글즈"류의 일반어 오류는 계속 있음.
- `.segments.json`은 갭 재전사 삽입 전의 본 패스 원시 세그먼트이며, 삽입분은 `.md`에만 반영됨. 문단 시각은 문단 첫 세그먼트 시작 시각.
- `tools/transcribe_audio_v3.py`는 `chmod +x` 상태(Windows 표시 rwx)이나 git 모드는 `git add` 후 `git update-index --chmod=+x`가 필요함 (지시에 따라 git 작업은 수행하지 않음).
