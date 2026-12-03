# 05_world_models 매핑표

- 슬라이드: Week7 `멀티모달및비디오 world models.pdf` (34p, 텍스트 희박, 전 페이지 이미지 렌더링 후 확인)
- 녹취: Week7 `week7_lecture_transcript.md` (508줄, 69분 53초, 2026-10-12 강의). 한 녹취에 두 덱이 섞여 있음.
- 덱 분리 기준: 00:00~43:08 = 본 덱(world models, 비디오 모델에서 월드 모델로). 43:08~끝(44:10 이후) = "world models for RL" 덱(Ha & Schmidhuber식 V/M/C, 드림 학습). 슬라이드 p34가 "World model for RL (separate slides)"로 명시적으로 넘기는 지점이고, 녹취 44:10에 "슬라이드를 2개 올려드렸는데 다음 게 이거예요"로 전환된다. 43:08 이후는 다른 작성자 담당이며 본 챕터에서는 연결 설명만 짧게 다룬다.
- 슬라이드 PDF 텍스트 자체에는 Ha&Schmidhuber/Dreamer/Sora 언급 없음. 슬라이드에 등장하는 이름: Veo 3, Genie 3(2025), Genie 2, GameNGen, DIAMOND, Cosmos 3(2026), Diffusion Forcing, CausVid, Self-Forcing, Causal Forcing, Helios, VideoPhy, Physics-IQ, PhyWorldBench, WorldScore, HARIVO, UniState(자사 연구실).

| 녹취 파일 | 시각 / 줄 | 내용 | 슬라이드 | 신뢰도 |
|---|---|---|---|---|
| week7 | 00:00-00:53 / L10-13 | 오늘 흐름(비디오-월드-forcing-physics), 오디오 비디오는 뒤로 | p1-2 | 높음 |
| week7 | 00:53-03:10 / L15-26 | 플로우 매칭, 비디오 모델, T2I 확장 리캡 | p3-7 | 높음 |
| week7 | 03:10-06:06 / L28-47 | "무엇 x 언제" 표, 방향키 액션 입력 | p8, p10-11 | 높음 |
| week7 | 06:06-10:16 / L48-81 | 월드 모델 정의(이미지=스냅샷, 비디오=촬영, 월드=액션에 반응) | p9 | 높음 |
| week7 | 10:16-16:45 / L82-127 | 오픈 루프 vs 클로즈드 루프, 물병 예시 | p8, p12 | 높음 |
| week7 | 16:45-18:29 / L128-141 | 인터랙티비티 3요건(causal, real-time ~16fps, 무한 길이) | p13 | 높음 |
| week7 | 18:29-21:57 / L142-171 | 양방향 어텐션 문제, 자기회귀 생성, causal mask | p14-16 | 높음 |
| week7 | 21:57-26:18 / L171-199 | 학습/샘플링 조건 불일치, forcing 예고 | p17 | 높음 |
| week7 | 26:35-28:04 / L201-213 | 의자 발굴 영상, 사람이 사라짐, 비디오 vs 월드 | p20-21 | 높음 |
| week7 | 28:04-31:35 / L214-238 | 피지컬 AI 3분할 구조 vs 하나의 모델(Cosmos 3), 데이터 수집 비용 | p22-24 | 높음 |
| week7 | 31:59-33:44 / L239-248 | Cosmos 3 아키텍처(AR/diffusion 서브시퀀스) | p25 | 높음 |
| week7 | 33:44-36:08 / L249-266 | 용도(합성 데이터, 태스크 특화), 오픈소스 | p26-28 | 높음 |
| week7 | 36:15-37:40 / L269-276 | 쿠션 위 물체 예시, 물리 평가 방향 | p29-30 | 높음 |
| week7 | 37:40-39:53 / L276-290 | 마인크래프트 월드 모델, 월드 디노이저/카메라 모델/월드 프로젝션/픽셀 디노이저 | p31-32 | 높음(p32 도식은 이미지로 확인, 모듈명은 녹취 오인식 보정) |
| week7 | 39:53-43:08 / L291-317 | 자체 연구 UniState(객체 상태 제어) | p33 | 추정(슬라이드는 링크와 3장 이미지뿐, 녹취가 설명) |
| week7 | 43:08-44:10 / L317-326 | 본 덱 정리 및 RL 덱으로 전환 | p34 | 높음 |
| week7 | 44:10-1:09:53 / L324-508 | 멘탈 모델, V/M/C, 롤아웃, 드리밍, 온도 tau | RL 덱(타 작성자) | 높음(덱 귀속) |

## 오인식 보정 메모 (녹취)
- "디피션 폴싱 / 피스" -> Diffusion Forcing / physics. "bo 3" -> Veo 3. "미디어" -> Veo(문맥상 비디오 모델). "뮤지컬 AI" -> Physical AI. "캐서/커설" -> causal. "컨설 어텐션" -> causal attention. "오픈 루크/클로스트 룸/클로즈드 룸" -> open loop / closed loop. "코스모스라는 에피디아" -> NVIDIA Cosmos. "월드 디노 유저/셀 기노미저" -> World Denoiser / Pixel Denoiser. "템플릿처" -> temperature.
- Week8(forcing), Week9(physical ai) 덱은 본 챕터 범위 밖(별도 챕터). 본 덱 p17, p30 등이 그쪽 예고편 역할.
