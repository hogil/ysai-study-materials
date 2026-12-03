# 강의 녹취 v2 재전사 보고서 (Week 12 / Week 13)

산출물 (모두 신규 파일, 기존 v1 파일은 손대지 않음)
- `Multimodal/Week12/week12_lecture_transcript_v2.md` (+ `.segments.json` 원시 세그먼트, `.log.json` 결정 로그)
- `Multimodal/Week13/week13_lecture_transcript_v2.md` (+ 동일 사이드 파일)
- `tools/transcribe_audio_v2.py` (`python tools/transcribe_audio_v2.py <audio> <out.md> [--vocab-from <slides.pdf>]`)

## 1. 사용한 설정
- 엔진: faster-whisper 1.2.1 (CTranslate2 4.9.1), `large-v3`, float16, RTX 4060 Ti. CUDA DLL 오류는 torch 동봉 `torch/lib`를 `os.add_dll_directory`로 등록해 해결 (추가 pip 설치 불필요). HF pipeline의 `chunk_length_s`는 사용하지 않음 (순차 long-form 디코딩).
- 디코딩: `language='ko'`, beam 5 / best_of 5, temperature fallback (0.0, 0.2, 0.4, 0.6), `condition_on_previous_text=False`, `no_speech_threshold=0.6`, `compression_ratio_threshold=2.4`, `log_prob_threshold=-1.0`, `hallucination_silence_threshold=2.0` (`word_timestamps=True`), `suppress_blank=True`.
- VAD: Silero, `threshold=0.3`, `min_silence_duration_ms=700`, `speech_pad_ms=300`, `min_speech_duration_ms=250`.
  - 기본값(0.5)·0.4에서는 조용한 강의자 음성을 VAD가 크게 버려서 0.3으로 낮춤. 예비 실험(W12 80~480 s 구간): 같은 구간에서 VAD 통과 후 전사 글자 수가 gain 없음 약 1470자 vs +12 dB 약 1820자.
- 전처리 (ffmpeg + numpy): 16 kHz mono, 80 Hz highpass, 이후 고정 gain (1초 RMS의 90퍼센타일 → -26 dBFS, 0~+20 dB 범위) + soft limiter. W12 +14.6 dB, W13 +6.6 dB.
  - `loudnorm`, `dynaudnorm`, 큰 고정 gain(+20 dB)은 시험해 보았고, 오디오에 큰 순간 잡음(peak 0.5~0.9, 평균 -44 dBFS)이 있어 Silero VAD가 오히려 음성을 덜 잡아서 채택하지 않음 (첫 4분 구간 VAD 음성 길이: 원본 74 s, dynaudnorm 26 s, +20 dB 6 s).
- 용어 힌트: 슬라이드 PDF(PyMuPDF) 영문 용어 빈도 + 기본 용어 목록으로 한국어 문장 프롬프트를 만들어 `hotwords`로 전달 (약 200 token 이하). `condition_on_previous_text=False`에서는 `initial_prompt`가 첫 30초 창에만 적용되므로 모든 창에 적용되는 `hotwords`를 사용.
  - W12 프롬프트: "이 강의는 멀티모달 모델, 비전 언어 액션 모델을 다루며, VLA, VLM, RL token, imitation learning, reinforcement learning, fine-tuning, pi0, OpenVLA, RT-2, action chunk, flow matching, diffusion, actor, critic, TD3, SAC, PPO, HIL-SERL, Gemma, PaliGemma, SigLIP, ViT, LLaVA, Qwen, tokenizer, encoder, decoder, projector, embedding, WAM, Fast-WAM, LLM, vision encoder, Q-function, replay buffer, KV cache, Action, Robot, ... 같은 용어가 나옵니다." (W13은 말미 슬라이드 용어가 RL, Learning, Robot, real-world, VLAs, Reinforcement, RL-Token, Policy, Encoder-decoder 등으로 다름. 전체 문구는 각 `.log.json`의 `prompt`.)
- 후처리: (a) 알려진 환각 문구(예수님의 이름으로, MBC 뉴스, 구독/좋아요, 자막 제공 등)는 "짧고(40자 이하) + [no_speech_prob>0.5 또는 VAD 음성과 겹침 <30% 또는 파일 앞 8초/뒤 10초]"일 때만 제거하고 전부 로그, (b) 동일 세그먼트 3회 이상 연속 반복 제거, (c) 세그먼트 자체 zlib 압축비 >3.0 인 장문 제거. **용어 치환용 regex 맵은 사용하지 않음** (같은 오인식이 다수 반복되는 경우를 확인하지 못해 치환 0건).
- 소요 시간: W12 474 s (이 중 일부는 실수로 동시에 돌아간 중복 테스트 실행과 GPU를 공유한 상태), W13 191 s.

## 2. 제거된 세그먼트 (전수)
| 파일 | 시각 | 텍스트 | 사유 |
|---|---|---|---|
| W12 | 50:53 | "자막 제공 및 자막 제공 및 광고를 포함하고 있습니다." | 갭 재전사(VAD off) 중 나온 환각, 구간 50:21-50:52 직후 |
| W13 | - | 없음 | - |

반복 루프 제거 0건, 파일 경계(앞/뒤) 환각 제거 0건 (v1의 "예수님의 이름으로 기도합니다"가 있던 W12 00:00 구간은 v2에서 어떤 텍스트도 나오지 않음).
남아 있는 의심 항목 1건: W13 50:30 "다음 영상에서 만나요." (avg_logprob -1.03, no_speech_prob 0.12; 침묵 구간이 아니어서 규칙상 제거하지 않았고 원문에 그대로 남김. 환각일 가능성이 높음).

## 3. 커버리지 점검
| | W12 | W13 |
|---|---|---|
| 오디오 길이 | 3286.8 s | 3068.4 s |
| Silero VAD 음성 길이 (th 0.3) | 1938 s (59%) | 1819 s (59%) |
| 전사 세그먼트 시간 합집합 | 2750 s (84%) | 2607 s (85%) |
| 최종 세그먼트 / 글자 수 | 295 / 13,816 | 272 / 13,414 |
| 최종 transcript에서 30 s 초과 공백 | 00:00-00:56 | 없음 |

(전사 합집합은 세그먼트 내부의 휴지까지 포함하므로 VAD 음성 길이보다 큰 것이 정상이며, 정확도 지표가 아니라 시간축 커버리지 지표임.)

본 패스(VAD on) 후 30 s 초과 공백을 VAD off + gain 부스트(피크 0.7 기준, 최대 x30)로 재전사한 결과
| 파일 | 구간 | RMS(dBFS) | 재전사 결과 |
|---|---|---|---|
| W12 | 00:00-02:24 | -28.9 | 10 세그먼트 중 9개 삽입. **본 패스는 이 구간 전부를 놓쳤고** 실제 발화는 00:56부터 있음 ("오늘의 주제는 비전, 랭귀지, 액션 모델입니다" 등). 00:00-00:56은 텍스트 없음 |
| W12 | 50:21-50:52 | -30.2 | 4개 중 2개 삽입, 1개 환각 제거 (위 표), 나머지는 시간창 조건 미달 |
| W12 | 53:37-54:38 | -30.0 | 6개 중 5개 삽입 (수업 마무리 발언 "다음 주에 뵙겠습니다"까지) |
| W13 | 50:35-51:08 | -35.1 | 5개 중 4개 삽입 (마무리 발언 포함) |

- 즉 4개 공백 모두 "침묵"이 아니라 VAD가 놓친 실제 발화였고, 재전사로 복구됨. 단 W12 00:00-00:56은 복구 후에도 텍스트가 없음: 이 구간 레벨은 약 -35 dBFS(파일 중앙값 -34.6)로 완전 무음이 아니므로 "실제 침묵"이라고 단정하지 않으며, Whisper가 음성으로 인식하지 못한 배경 소음/웅성거림으로 보임 (VAD off 첫 시험에서 이 구간은 "감사합니다" 류 문장만 no_speech_prob 0.87~0.98로 나옴).
- v1의 W12 48:48-52:14 공백(약 3.5분)은 v2에서 46:45, 48:22, 49:07, 50:08, 50:52, 51:51, 53:05, 54:09 블록으로 채워짐.
- 30 s 이하의 짧은 누락은 재전사 대상이 아니었음. 보조 점검으로 (1초 RMS가 하위 25%+6 dB 초과인데 본 패스 세그먼트가 없는) 8초 이상 구간을 찾으면 W12는 위 재전사 구간 외에 없음(전부 재전사 구간 안), W13은 50:19-50:27 한 곳(재전사 구간 50:35 직전이며 본문에서 그 주변은 연속 문장으로 이어짐). 이 점검은 에너지 기반이라 8초 미만 누락은 보장하지 못함.
- 파일 처음/끝 60 s: W12는 00:56부터 강의("오늘의 주제는 비전, 랭귀지, 액션 모델입니다"), 마지막은 "다음 주에 뵙겠습니다". W13은 **00:00부터 이미 발화 중** (첫 초 RMS -29 dBFS, 첫 세그먼트 "손가락 부러지고 이래서. 이런 일이 VLM에서 어려운 일입니다.")이며 앞 문장이 잘린 채 시작함. 즉 녹음 파일 자체가 강의 중간에서 시작하는 것으로 보이고(전사 오류가 아님), 마지막은 "다음 주에 뵙겠습니다".

## 4. v1 대비 비교 (정답 스크립트가 없으므로 정확도 수치는 측정하지 않음; 아래는 동일 정규식 계수)
글자 수/분: W12 v1 314 -> v2 258, W13 v1 313 -> v2 268. v2가 짧은 주된 이유는 v1에 환각·반복 삽입이 많았기 때문으로 보이나, v2가 일부 발화를 놓쳤을 가능성도 배제하지 못함.

핵심 용어 출현 횟수 (정규식: VLA / VLM / `\bRL\b` / RL token(토큰) / imitation(이미테이션,모방학습) / fine-tun(파인튜닝) / reinforcement(강화학습, 리인포스) 등)
| 용어 | W12 v1 -> v2 | W13 v1 -> v2 |
|---|---|---|
| VLA | 21 -> 30 | 21 -> 29 |
| VLM | 9 -> 14 | 0 -> 2 |
| RL (단독) | 0 -> 1 | 6 -> 23 |
| RL token | 0 -> 0 | 2 -> 17 |
| imitation | 0 -> 0 | 5 -> 5 |
| fine-tuning | 0 -> 1 | 0 -> 2 |
| reinforcement | 0 -> 0 | 3 -> 7 |
| actor / critic | 0 / 0 -> 0 / 0 | 1 / 1 -> 7 / 9 |
| Vision Encoder | 2 -> 5 | 1 -> 1 |

v1에 있던 의심 패턴 (v1 -> v2): "VR 램" 2 -> 0, "비전 리퍼더/리포더" 2 -> 0, "VLN"(VLA 오인식) 5 -> 0 (W12), "임펄스먼트/파이팅" 3 -> 0 (W13), "MBC" 6/5 -> 0/0, "구독/좋아요" 14/6 -> 4/0 (v2의 4건은 "더 좋아요" 등 정상 발화), "자막/카카오톡" 16/16 -> 0/0, "예수님/기도" 2 -> 0. v1 W13의 "2038/800K" 2건은 v2에서 "800K" 1건으로 줄었고 "1x2"도 남아 있음(아래 잔여 문제).

무작위 30 s 구간 5곳 (seed 7, W12 08:17 / 15:17 / 27:06 / 31:57 / 49:26, W13 08:17 / 09:56 / 15:17 / 27:06 / 31:57) 대조에서 확인한 차이 (v1 단락 vs v2 단락, 시간 정렬이 단락 단위라 대략적):
- W12 15:17: v1 "MBC 뉴스 김성현입니다", "자막 제공 및 ... kakaotalk 플러스친구", "VLN 부분 ... VLN" / v2 해당 삽입 없음, "VLA 부분" 으로 표기.
- W12 27:06: v1 "영상편집 및 자막이 도움이 되셨다면 구독, 좋아요, 댓글 부탁드립니다" 삽입 / v2 없음.
- W12 08:17: v1 "녹적샷", "외식인", "뉴스 스토리였습니다. 속점을 ..." 같은 반복·깨진 문장 / v2는 "일단 Observation, 여기 왼쪽에서 멀티뷰일 수도 있고"로 영문 용어 보존 (단 "싱글 뷰"가 "팅글즈"로 오인식되는 등 한국어 일반어 오류는 남음).
- W13 15:17: v1 "리워드와 크리틱 ... 구독, 좋아요" 삽입 / v2 "Q-function ... neural network ... reward" 영문 용어 정상, 삽입 없음.
- W13 27:06, 31:57: v1 "MBC 뉴스 ..."/"rl토큰 ... kakaotalk" 삽입 / v2 "리플레이 버퍼", "온라인 RL", "RL-Token" 표기, 삽입 없음.

## 5. 잔여 문제 (측정하지 못한 정확도는 주장하지 않음)
- hotwords 부작용: 프롬프트 용어가 발음이 비슷한 일반어를 대체함. 예: W13 "back propagation" -> "SAC 프로파게이션", W12 "VLA는 VLA를 받아서"(VLM/LLM이어야 할 곳), "VLM이었던 애가 RL" 등. 용어 치환은 하지 않았으므로 그대로 남아 있음.
- 여전한 오인식 예: W12 "일어나보죠"(발화 시작부, 실제 문구 미확인), "파인트닝", "팅글즈", "비주얼 캐스터 엔터링"; W13 "800K", "1x2"(슬라이드상 수치와 다를 가능성: 1x2048 / 860M 등 미확인), "액션북".
- W13 50:30 "다음 영상에서 만나요." 의심 환각 1건 잔존.
- 조용한 음성 때문에 VAD가 앞부분(W12 00:00-02:24 등)을 통째로 놓침 -> 30 s 초과 갭만 재전사하는 구조라 짧은 누락은 점검 한계가 있음.
- W12 00:00-00:56은 텍스트 없음 (무음이라고 단정하지 않음).
- `.segments.json`은 재전사(갭) 삽입 이전의 본 패스 원시 세그먼트이며, 삽입된 세그먼트는 `.md`에만 반영됨.
- 문단 시각은 문단 첫 세그먼트의 시작 시각임. 사람 정답과의 WER/CER은 측정하지 않았음.
- `tools/transcribe_audio_v2.py`는 `chmod +x` 했으나 Windows라 git 모드는 `git add` 후 `git update-index --chmod=+x`가 필요함 (git 작업은 지시에 따라 수행하지 않음).
