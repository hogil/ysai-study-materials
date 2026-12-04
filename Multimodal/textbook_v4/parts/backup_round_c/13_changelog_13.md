# changelog_13: Chapter 13 (Memory, Week 14, 마지막 강의) v4

## 산출물

- `Multimodal/textbook_v4/13_memory.md` (약 317 KB, 324,842 바이트, 1,568줄, `##` 16개, `###` 이하 다수). 조각 14개(`parts/ch13_00_intro.md` ... `ch13_13_end.md`)를 `tools/v4_ch13_build.py`로 이어 붙였다.
- `Multimodal/textbook_v4/figures/13_*.png` 134개(합계 약 32 MB, 각 파일 800 KB 이하): 슬라이드 31장(`13_p01-p31`, `tools/render_slides.py`, p02는 dpi 79, p05와 p11은 110, p12와 p17은 93으로 자동 하향), 슬라이드 안 래스터 그림 PDF 추출 30장(p01 2장 포함), 확대 크롭 29장, 논문 그림/표 19장, 직접 그린 도식 25장.
- `tools/v4_ch13_crops.py`(슬라이드 크롭 좌표표와 래스터 추출), `tools/v4_ch13_figs.py`(논문 PDF에서 그림/표 클립), `tools/v4_ch13_diags_a.py`, `_b.py`, `_c.py`와 공용 `tools/v4_ch13_lib.py`(도식), `tools/v4_ch13_build.py`(조립과 검증), 이 changelog.

## 임베드와 제외 쪽

- 슬라이드 그림 **30장**(p2-p31), 모두 해당 설명 바로 위, 슬라이드 순서, 중복 0. 제외한 쪽: **p1(표지)** 하나. 이번 PDF에는 별도의 "끝" 쪽이 없다(p31 Conclusion이 마지막).
- 추가 시각 자료 **100장** = 슬라이드 확대 크롭 29 + 슬라이드 내장 래스터 28 + 논문 그림/표 18 + 도식 25. 검증: 이미지 참조 130개(고유 130), 누락 파일 0, 800 KB 초과 0, 구경로 0, 자리표시 0.
- 참조하지 않은 파일: `13_p01.png`와 `13_p01_img_1/2.png`(표지, 제외 약속), `13_paper_cam_fig2.png`(슬라이드 내장 그림 `13_p13_img_1.png`와 같은 그림이라 중복 방지로 미사용).
- `python -P tools/v4_audit_slides.py Multimodal/textbook_v4/13_memory.md --thin 1800`: **얇은 슬라이드 0**(가장 짧은 쪽도 1,800자 이상), 붙어 있는 그림 0, 설명이 350자 미만인 추가 그림 0. 슬라이드당 평균 설명량 약 2,900자(공백 제외).

### 슬라이드 확대 크롭 29장(`tools/v4_ch13_crops.py`의 좌표표, 200~220 dpi)
- 슬라이드 자체의 벡터 내용(벤 다이어그램, 글, 식 설명) 크롭: p07 a, p08 a, p09 a/b, p10 a, p13 a/b, p14 a, p15 a, p16 a, p21 a, p22 a/b, p25 a/b, p26 a, p31 a.
- 슬라이드에 붙은 래스터 그림(표, 논문 그림)을 다시 자른 확대: p12 a-d(LiveWorld), p17 a-c(세 메모리 모양, 다섯 성질 표, 사례 (A)(B)), p27 a/b, p28 a, p29 a, p30 a(표 1의 행 묶음).

### 슬라이드 안 래스터 그림 28장(PyMuPDF `get_image_info(xrefs=True)`, 첫 등장 쪽에서만 추출)
p02(2), p03(2), p04(3), p09(1), p11(1), p12(2), p13(2), p16(1), p17(1), p18(2), p20(2), p22(1), p23(1), p24(1), p25(5, 식 조각), p27(1). 800 KB를 넘는 일부(p02, p12, p17 등)는 PNG를 0.85배씩 줄여 800 KB 아래로 맞췄다(손실 없는 원본이 아니라는 점이 "losslessly" 요구의 유일한 예외).

### 논문 그림/표 18장(`13_paper_*`, PDF를 클립해 300~400 dpi로 렌더)
- MosaicMem(arXiv 2603.17117): Fig. 2, 3, 4, 5, 6, 7, 8, Table 1, Table 2.
- PRoPE(2507.10496) Fig. 1, Context-as-Memory(2506.03141) Fig. 3, 4, Latent Spatial Memory(2606.09828) Fig. 2, 3, LiveWorld(2603.07145) Fig. 3, GEN3C(2503.03751) Fig. 3, VWM(2506.05284) Fig. 2, WorldMem(2504.12369) Fig. 2.

### 직접 그린 도식 25장(`13_diag_*`, matplotlib, 모두 `(일: 직접 그린 도식)` 표기)
- 기초: `human_memory`(사람 기억 분류와 대응), `context_cost`(n^2), `kv_cache`, `retrieval_toy`(코사인 검색 계산).
- 두 계통: `revisit`, `explicit_flow`, `implicit_flow`, `fov_toy`, `worldmem_bank`(검색 점수 계산), `latent_vs_rgb`(s^2 = 64배), `liveworld_timeline`, `design_axes`, `design_compare`.
- MosaicMem: `mosaic_flow`, `reproject_toy`(식 (2) 손계산), `warp_rope_vs_latent`(쌍선형 보간 계산), `token_layout`, `prope_matrix`, `temporal_unfold`.
- 결과: `table1_bars`, `ablation_chain`, `table2_bars`(논문 수치를 다시 그림).
- 종합: `memory_lifecycle`, `world_model_loop`, `weeks_map`.

## 이번 장이 요청서의 가정과 다른 점 (중요)

요청서는 에이전트 메모리, MemGPT, Mem0, A-MEM, Titans, KV 캐시 압축, VLA 메모리 등을 예상했으나, **실제 슬라이드(`멀티모달 12 Memory.pdf`, 31쪽)는 비디오 월드 모델의 공간 메모리**(명시적 대 암묵적 대 혼합 MosaicMem)를 다룬다. 그래서 장의 본론은 슬라이드를 따랐고, 요청서가 열거한 이웃 개념은 `기초 다지기`(문맥 창, attention 비용, KV 캐시, 임베딩 검색, 사람 기억 분류)와 `9.4 이웃 개념`(RAG, MemGPT, Titans, 망각과 통합)에 **일반 지식(일)** 으로만 넣고, Mem0와 A-MEM은 슬라이드에 없어 읽지 않았다고 명시했다. 앞 장(09-12장)과의 연결은 장 이름과 절 번호로만 했다(`13_diag_weeks_map`, 9.5절).

## 이번에 읽은 자료와 범위

| 자료 | 읽은 범위 |
|---|---|
| MosaicMem(2603.17117) | **전문**(HTML 판) |
| PRoPE(2507.10496) | 방법(식 정의), 속성, 표 1-3, 어블레이션 일부 |
| Context-as-Memory(2506.03141) | 방법, 알고리즘 1-2, 데이터, 실험, 어블레이션 |
| Latent Spatial Memory(2606.09828) | 서론, 방법 개요, 초기화/읽기/갱신 식 |
| LiveWorld(2603.07145) | 서론, 방법 3절 전부(식 1-10), 실험은 읽지 않음 |
| GEN3C, VMem, VWM, WorldMem, WorldPack, WorldPlay | 초록과 방법 개요, 핵심 알고리즘/그림 설명 위주(전체 정독 아님) |
| Uni3C, I2VControl-camera, SEVA | 초록만 |
| RTFM | World Labs 블로그 소개문(논문 아님) |
| RAG, MemGPT, Titans | 검색 결과의 초록 일부 |

## 강의 녹취(v2) 처리

- `week14_lecture_transcript_v2.md`(49분 20초, faster-whisper 자동 전사)를 전부 읽고 `> 🎓 강의 메모` 21개를 해당 절에 넣었다. 녹취는 문장 중간(방 그림 설명)에서 시작한다.
- **오인식과 처리**: "인플리셋" = implicit, "레플린테이션" = representation, "스페리션/스페이셜 메모리" = spatial memory, "코스노스3" = Cosmos 3, "이 쪽 부분은 ... Implicit을 도입했기 때문에 잘 된 건 아니고" 같은 문장은 의미가 뒤섞여 있어 **카메라 열은 explicit 도입의 덕**으로 해석했으나 추정으로 표기. "템포러 unfold는 제가 수업에서 다루지 않았어요"는 같은 녹취의 37:17-38:49에서 교수가 직접 설명하므로 전사 오류 또는 다른 뜻으로 보고 확정하지 않았다.
- **시험·퀴즈 언급**: `## 시험·퀴즈 관련 강의 언급`에 정리했다. 확정적 발언은 **없다.** "기말고사"라는 단어는 42:37 한 곳에서만 나오고("...이게 뭔가요? 기말고사 보니 좋다는 건 아니고, 여러분들 다른 상식상"), 앞 문장이 지표 용어를 가리키는 듯하나 전사가 불완전해 출제 여부를 단정할 수 없다. 40:41("엄청 기억하시라고 하는 건 아니고 ... 의문을 가질 수 있으면 충분히 좋은 정도")과 31:16, 36:09, 38:49의 "TMI, 알아두면 좋은 정도, 문제의 존재만 기억"은 세부 암기를 요구하지 않는다는 취지로만 인용했다. 퀴즈 일정이나 "다음 주에 뵙겠습니다" 같은 마무리 말은 녹취에 없다.
- 시험 대비 총정리는 **필자의 공부 안내**임을 표 위에 명시했다.

## 남은 불확실성 (확인 불가)

1. **MosaicMem의 구현 세부**: patchify 크기와 문맥에 들어가는 패치 수, self-attention 마스크 구조(이 장의 토큰 나열 도식은 "전부 서로 본다"는 추정), 메모리 크기 제한, Temporal Unfold에서 d/8개 블록을 네 포즈에 나누는 정확한 방식(이 장은 "k마다 묶음 배정"이라는 추정을 `추정`으로 표기), "MosaicMem w/o PRoPE" 줄의 카메라 모듈, 워핑 시 가림(occlusion) 처리.
2. **Cosmos 3(p4)의 "MoT"의 뜻과 원 자료**, **"Mirage"(p9)가 가리키는 논문**: 슬라이드 그림만 읽었고 원 문서는 확인하지 못했다.
3. **LiveWorld의 정량 결과와 LiveBench**, **WorldMem/WorldPlay/GEN3C/VMem/VWM의 실험 수치**: 읽지 않았다. 이 장에서 이들의 성능을 서로 비교하지 않았다.
4. 표 1의 비교 공정성(기반 모델, 데이터, 저자 제안 지표)은 논문 서술에서 합리적으로 추정한 한계이며 논문이 직접 논하지는 않았다.
5. Context-as-Memory 그림 두 장의 대응(p13 왼쪽 = Fig. 3(a), 오른쪽 = Fig. 2)은 논문 그림과 대조해 확인했다. 확인한 데 비해 `WorldMem` 그림의 Memory Block 세부(Q, K 구성)는 그림 읽기에 의존했다.
6. 논문 그림의 일부(Fig. 3-8)는 클립 좌표를 눈으로 정한 것이라 가장자리에 이웃 본문이 조금 섞일 수 있다(확인한 범위에서는 Mosaic Fig. 3을 다시 잘라 정리했다).

## 작업 중 참고

- 하위 에이전트는 쓰지 않았다. 새 파일만 만들었고 기존 파일은 삭제, 덮어쓰기, 이동하지 않았다. v3와 `study/`는 건드리지 않았다. git add/commit은 하지 않았다. GPU는 쓰지 않았다.
- `python -P`를 썼다(`-I`는 matplotlib을 못 찾음). 새 스크립트(`tools/v4_ch13_*.py`)는 shebang이 있고 로컬에서 `chmod +x` 했다. **커밋할 때는 `git add` 후 `git update-index --chmod=+x tools/v4_ch13_*.py`가 필요하고 `git ls-files -s`로 100755를 확인해야 한다**(이번 작업에서는 커밋하지 않음).
- bash 도구의 heredoc 안에서 파이썬 문자열의 `\n`이 실제 줄바꿈으로 바뀌는 문제가 다시 나타나 문자열 수정은 Edit 도구나 `chr(10)`를 썼다.
- 논문 PDF는 `<tmp>/ch13_pdfs`(또는 `--pdf-dir`)에 내려받아 쓴다. PDF 자체는 저장소에 넣지 않았다.
- 슬라이드 크롭(`v4_ch13_crops.py`)과 논문 클립(`v4_ch13_figs.py`)과 도식 스크립트는 `CH13_FORCE=1`일 때만 자기 출력 파일을 재생성한다.
