# 멀티모달 및 비디오 교재 v4 (1~14장)

강의자료(슬라이드)와 원 논문을 바탕으로 처음부터 다시 쓴 교재입니다. 아무것도 모르는 초보가 읽는 것을 기준으로, 모든 슬라이드를 이미지로 넣고 그림·표·수식을 잘라낸 확대본, 논문 그림, 직접 그린 구조 도식을 함께 실었습니다. 강의 녹음(전사)은 "교수가 이렇게 설명했다" 수준의 짧은 `🎓 강의 메모`로만 사용했습니다.

## 단원 목록

| 장 | 강의 | 주제 | 본문 (Markdown) | PDF (`pdf\`) |
|---|---|---|---|---|
| 01 | Week 2 | 강의 소개와 생성 모델 기초 | `01_intro.md` | `01_intro.pdf` (124쪽) |
| 02 | Week 3 | Flow Matching / Rectified Flow | `02_flowmatching.md` | `02_flowmatching.pdf` (149쪽) |
| 03 | Week 4 | Video Models | `03_video_models.md` | `03_video_models.pdf` (114쪽) |
| 04 | Week 4 슬라이드 + Week 5 발표 | GenCeption (비디오 모델은 zero-shot 학습자·추론자) | `04_genception.md` | `04_genception.pdf` (104쪽) |
| 05 | Week 7 (앞부분) | World Models | `05_world_models.md` | `05_world_models.pdf` (102쪽) |
| 06 | Week 7 (뒷부분) | World Models for RL | `06_world_models_RL.md` | `06_world_models_RL.pdf` (100쪽) |
| 07 | Week 8 | Teacher / Diffusion / Self Forcing | `07_forcing.md` | `07_forcing.pdf` (98쪽) |
| 08 | Week 9 | Physical AI (비디오 모델을 정책으로) | `08_physical_ai.md` | `08_physical_ai.pdf` (119쪽) |
| 09 | Week 10 | Audio-Video 모델 | `09_audio_video.md` | `09_audio_video.pdf` (143쪽) |
| 10 | Week 11 | Vision-Language Models | `10_vlm.md` | `10_vlm.pdf` (300쪽) |
| 11 | Week 12 | Vision-Language-Action 모델 | `11_vla.md` | `11_vla.pdf` (153쪽) |
| 12 | Week 13 | RL Token (VLA 위의 온라인 강화학습) | `12_rltoken.md` | `12_rltoken.pdf` (129쪽) |
| 13 | Week 14 | 월드 모델의 메모리 | `13_memory.md` | `13_memory.pdf` (127쪽) |
| 14 | Week 15 | 복습(review): 한 학기의 흐름과 중요한 것들 | `14_review.md` | `14_review.pdf` (244쪽) |

쪽수는 PDF를 직접 열어 센 값입니다(2026-12-12 기준).

## 최종 정리용 파일 (00, 14개 장을 묶는 부록)

| 파일 | 내용 | PDF (`pdf\`) |
|---|---|---|
| `00_전체_지도.md` | 14주의 이야기와 흐름도(`figures\00_diag_course_map_v2.png`, 14장 포함), 장별 세 줄 요약, 같은 개념이 다시 나오는 곳(표 15개), 모델 계열 한눈 비교, 읽는 순서, 시험 직전 점검표(필자의 학습 안내이며 출제 범위가 아님), 부록 | `00_전체_지도.pdf` (28쪽) |
| `00_통합_용어집_색인.md` | 14개 장의 `용어집`을 합친 통합 용어집(718개 항목 -> 550개)과 `개념 -> 장/절` 색인 150개 | `00_통합_용어집_색인.pdf` (34쪽) |

두 파일의 모든 `N장 §k` 위치는 장 파일의 실제 제목과 대조해 만들고 검사합니다(작업 기록: `parts\changelog_00.md`).
- 지도 본문 조립: `python -P tools\v4_ch00_build.py` (`parts\ch00_*.md` + 제목 대조), 그림: `python -P tools\v4_overview_figs_v2.py`(14장 포함, 이전 판 `v4_overview_figs.py`와 `00_diag_course_map.png`는 그대로 둠)
- 통합 용어집과 색인: `python -P tools\v4_build_glossary.py` (14개 장의 `용어집`과 제목에서 자동 생성), 검사: `python -P tools\v4_overview_verify.py --numbers`
- PDF: `python -P tools\v4_make_pdf.py 00` (두 파일을 한 번에 만듭니다. 위의 `pdf\` 13개 설명에 더해 PDF가 2개 늘었습니다.)

## 각 장의 구성

맨 앞의 짧은 `이 장의 목표와 읽는 법` → `기초 다지기`(그 장에 필요한 바닥 설명) → 강의 주제를 슬라이드 순서대로 → `한 장 요약` → `시험 대비 총정리`(필자가 만든 학습 안내이며 교수가 공지한 범위가 아님) → `용어집` → `더 읽을 거리` → `부록: 읽기 안내`(출처 태그, 전사 교정 표, 해소·미해소 불확실성).

출처 태그: (슬라이드) (슬라이드 이미지) (논문) (강의) (일: 필자의 계산 예시) (추정). `확인 불가`는 슬라이드와 논문 어디서도 확인하지 못한 것입니다. 슬라이드에 없는 보충(예: 1장의 VAE·GAN, 2장의 DDPM)은 본문에 그렇게 표시했습니다.

## 폴더

- `figures\` : 모든 이미지(슬라이드 `NN_pXX.png`, 확대본 `*_crop_*`, 슬라이드 내장 그림 `*_img_*`·`*_raw_*`, 논문 그림 `NN_paper_*`, 직접 그린 도식 `NN_diag_*`). 각 장은 이 폴더만 참조하므로 `textbook_v4`만 옮겨도 깨지지 않습니다.
- `parts\` : 각 장의 본문 조각(`chNN_*.md`), 변경 기록(`changelog_NN.md`), 작업 지침(`SPEC_*.md`, `REVISE_*.md`), 수정 전 백업(`backup_round_*`).
- `pdf\` : PDF 13개와 수정 전 백업(`backup_round_*`).

## 다시 만드는 방법

- 본문 조립: 각 장의 `tools\v4_chNN_build.py`가 `parts\chNN_*.md`를 합쳐 `NN_*.md`를 만듭니다.
- PDF: `python -P tools\v4_make_pdf.py 01 02 ... 13` (pandoc과 Chrome이 필요, 장당 10~15초). 수식은 MathML로 인터넷 없이 렌더됩니다.
- 설명 분량 점검: `python -P tools\v4_audit_slides.py textbook_v4\NN_*.md --thin 1500` (설명이 얇은 슬라이드, 설명 없이 붙은 이미지, 설명이 짧은 이미지를 찾습니다).
- 슬라이드 렌더링: `tools\render_slides.py`, 녹음 전사: `tools\transcribe_audio_v2.py`, `v3.py`.
- `python -I`는 matplotlib 때문에 이 환경에서 안 됩니다. `python -P`를 쓰세요.

## 전사본(강의 녹음)

- 1~5장(Week 2~5), 6장(Week 7)·7장(Week 8)·8장(Week 9)·9장(Week 10)·10장(Week 11): CLOVA 자동 전사(`Multimodal\WeekN\weekN_lecture_transcript.md`).
- 14장(Week 15 복습): Whisper 전사(`Multimodal\Week15\week15_lecture_transcript_whisper.md`, 기계 전사라 오인식 있음). 녹음이 슬라이드 7쪽 부근에서 시작해 1~6쪽 설명은 전사에 없습니다. CLOVA 전사가 생기면 교체할 수 있습니다.
- 11~13장(Week 12~14): 2026-12-03에 추가된 CLOVA 전사(`weekNN_lecture_transcript.md`)를 기준으로 갱신했습니다. 이전에 Whisper로 만든 전사(`*_v1.md`, `*_v2.md`)는 교차 확인용으로 남아 있습니다.
- 전사는 모두 기계가 만든 것이라 틀릴 수 있고, 기술적 주장의 근거로는 쓰지 않았습니다.

## 쉬운 말로 다시 쓰기 (2026-12-11, 본문 개정)

- 1~14장의 설명 문장을 초보자 기준으로 다시 썼습니다. 어려운 문단은 일상 장면을 먼저 두고, 식 앞에 한 줄 뜻과 식 뒤에 기호 풀이를 붙이고, 유도는 "결론, 직관, 단계(여기서 한 일)" 순서로 바꿨습니다. 같은 말을 두 번 하는 곳은 합쳤습니다.
- 바꾸지 않은 것: 제목, 그림, 표, 수식, 숫자, 출처 태그, 강의 메모, 점검 문제의 정답. 파일마다 원문 대비 길이 1.10배 이하로 맞췄고(2장은 앞선 작업으로 원래보다 약 24% 깁니다), `tools\v4_easy_check.py --dedupe`로 숫자 종류·기호·그림·제목·태그가 보존됐는지 확인했습니다.
- 코드 글꼴 안의 `Phi`, `theta`, `pi` 같은 글자 표기는 Φ, θ, π 기호로 바꿨습니다(`tools\v4_greek_fix.py`). `eps`, `sqrt`, `->` 같은 표기는 그대로입니다.
- 원본(고치기 전): `parts\backup_round_k\`(장별 part 파일), 중복 정리 전 2장: `parts\backup_round_l\`, 그리스 문자 수정 전: `parts\backup_round_j\`. 작업 기록은 `parts\changelog_K_easy_*.md`, `changelog_L_dedupe_02_*.md`에 있고, 에이전트가 원문에서 틀렸거나 앞뒤가 맞지 않는 것으로 의심한 곳은 이 기록의 "suspected errors" 항목에 모았습니다(본문은 고치지 않았습니다).
- 암기 카드 PDF: 최신은 `cards\pdf_v4\`(장별 문제지와 오려 쓰는 카드, 전체 문제집). `cards\pdf_v3\`는 6장 슬라이더 수 수정 전, `cards\pdf_v2\`는 원문 오류 수정 전, `cards\pdf\`는 2장 개정 전 판입니다.

## 원문 오류 검증과 수정 (2026-12-13)

- 쉬운 말 개정 때 에이전트가 "원문이 틀렸거나 앞뒤가 안 맞는다"고 적어 둔 187건을 계산, 슬라이드, 논문(arXiv)으로 하나씩 대조했습니다. 근거가 확실한 곳만 고쳤고, 반올림 차이·서로 다른 예시·원문이 이미 불일치를 밝힌 곳은 그대로 뒀습니다.
- 결과: 고침 54건, 그대로 128건, 확인 못 함 5건, 합계 187건. 확인 못 함 5건과 14-8은 다시 끝까지 확인해 4건을 더 고치고(6장 슬라이더 15개와 ±의 근거, 13장 슬라이드 쪽수와 LiveWorld 기호), 2건은 본문이 맞음을 확인했습니다(`changelog_M_fix_06b.md`, `changelog_M_fix_13-14b.md`). 최종적으로 고침 58건, 확인 못 함 0건입니다. 장별 이전 문장→새 문장과 근거는 `parts\changelog_M_fix_*.md`에 있습니다(01-04, 05-07, 08-09, 10a, 10b, 11-14). 원본은 `parts\backup_round_m\`입니다.
- 대표 수정: 4장 "90~490배"→"70~490배", 10장 softmax [0.48, 0.29, 0.24]와 3×3·9×9 표기, 6장 Doom 컨트롤러 1,088개 입력 유도, 8장 PhysWorld 저자와 "힘/가속도" 서술, 13장 "5배"→"3배 이상".
- 근거를 못 찾은 항목은 추측으로 고치지 않았습니다(`UNVERIFIED`로 changelog에 남김).
- 카드는 본문에서 다시 뽑았고(1,511장), 카드 PDF는 `cards\pdf_v3\`에 있습니다(8장 카드 "세 가지" 반영).

## 알아 둘 점

- 시험·퀴즈 범위: 전사본에서 확인된 것은 Week 13의 "다음 주 퀴즈, 못 보면 그다음 주 수업 후"와, Week 15 복습의 "오늘 짚은 것들에서 반 이상의 문제가 나온다"(06:22, 기계 전사)이며, 날짜·범위·형식은 어느 전사에도 없습니다. 각 장의 `시험 대비 총정리`는 필자가 만든 것입니다.
- `(논문)` 태그 수치는 2026-12-06에 숫자가 있는 줄을 원 논문과 다시 대조했습니다(MISMATCH 0건, 표현 교정 6곳). 그림 속에만 있는 값과 그래프에서 읽은 값은 확인하지 못했고 본문에 그렇게 표시했습니다. 결과는 `parts\changelog_F_paper_check.md`와 `parts\verify_paper_NN.md`에 있습니다.
- 이 폴더의 `09~12_슬라이드별_새교재.md`는 이 교재 작업과 별개로 만들어진 다른 형식의 파일입니다(이 README의 단원 목록에 포함하지 않았습니다).
