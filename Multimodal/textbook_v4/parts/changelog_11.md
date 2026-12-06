# changelog_11: Chapter 11 (Vision-Language-Action models, Week 12), textbook v4

## 산출물

- `Multimodal/textbook_v4/11_vla.md`: 약 253.6 KB (v3는 250.6 KB), `##` 14개, `###` 116개, `스스로 점검` 17개, 강의 메모 31개. 조각 28개(`parts/ch11_*.md`)를 `tools/v4_ch11_build.py`가 이어 붙여(보충 조각 `NNx`, `NNy`, `NNz`, `NNw`는 앞 조각의 `스스로 점검` 직전에 끼워 넣는다) 만든다.
- `Multimodal/textbook_v4/figures/11_*.png` 113개: 슬라이드 37장(`11_p01`-`11_p37`, `tools/render_slides.py` 130 dpi), 슬라이드 확대 crop 18개, 논문 그림 19개, 직접 그린 도식 39개. 전부 800 KB 미만.
- 스크립트: `tools/v4_ch11_figs.py`(slide crop, 논문 그림), `tools/v4_ch11_lib.py`, `tools/v4_ch11_diags.py`(+ `_a`, `_b`, `_c`, `_d`; 도식 39개), `tools/v4_ch11_build.py`(조립 + 검증). `tools/render_slides.py`는 수정하지 않았다. 기존 파일 삭제, 덮어쓰기, 이동, git add/commit 없음(`v4_ch11_*.py`는 파일 시스템에서 실행 가능하게 만들었으나 git의 +x 모드는 add가 금지라 설정하지 않았다).
- 하위 에이전트는 쓰지 않았다. 논문은 arXiv PDF를 내려받아(PyMuPDF 텍스트 추출) 직접 읽었다.

## v3 대비 새로 한 것

1. **구성**: 장 순서를 "읽는 법 -> 기초 다지기(1-8) -> 강의 주제(슬라이드 순서) -> 종합 -> 한 장 요약/용어집/더 읽을 거리"로 재편. v3의 0절 교정표와 환각 목록을 짧은 "전사 오인식 교정 안내"로 줄였다.
2. **기초 다지기 (신규, 약 64 KB)**: (1) 로봇을 계산 문제로(관절, DoF, 손끝, 순운동학 토이, 관측/행동 숫자 구성, 제어 주기, padding), (2) 모방 학습(시연 표, BC 손실, compounding error, 다봉성)과 신경망 학습 최소 설명(gradient 한 걸음), (3) VLM 복습(토큰, attention 토이, ViT 조각, projector, prefix), (4) 행동 토큰화(binning 7차원 표, 어휘 덮어쓰기, FAST DCT 토이, 연속 출력), (5) action chunking, (6) diffusion/flow matching(숫자 토이, Beta 샘플링, 규약 차이, 다봉 flow 토이)과 CFG/스케줄/고정 비용 보충, (7) 별개 가중치(mixture)와 mask 종류, (8) 계보, 기호표, 공동 attention + KV cache 토이, flow step 수 토이, 토큰 분류 다봉 토이.
3. **모델마다 SPEC 3의 항목 전체**: 토큰 열 배치, attention mask(그림), 텐서 모양 블록 표, 설계 선택의 의미 표("강조 / 희생"), 학습 레시피, 추론 단계, 실험과 한계, 스스로 점검. OpenVLA(RT-2 심화, 7토큰 오차 전파, 추론 추적, LoRA/양자화 표), pi0(파라미터 산수 검산, 사전/사후학습, 언어 따르기, 로봇 구성표), LingBot-VA(블록 표, mask, noisy history, 비동기, ablation 표, 행동 stream 초기화), Fast-WAM(식 5-9, 5x5 mask, 추론 추적, 두 가지 숫자 토이), ImageWAM(블록, 식, 지연/FLOPs, LIBERO-Plus).
4. **종합 (신규)**: 한 제어 주기 비교, 설계 선택 비교표(백본/행동 표현/mask/가중치/freeze/글 경로/지연), 언어 경로, 지연-품질, 영상/로봇 사전학습이 더하는 것, 평가 조건 주의, 열린 문제 표, mask 갤러리와 토큰 배치 갤러리, 논문 읽기 10 질문, 확인 문제 15개, 벤치마크 읽는 법, p4 세 질문 재정리, 의사코드, 학습 레시피 비교.
5. 슬라이드 p2-p37 36장 전부 임베드. 애니메이션 단계 쪽(p9-p11, p14-p16, p21-p23, p24-p25, p26-p28, p29-p30, p31-p32, p33-p34)은 쪽마다 "새로 강조된 부분"을 적었다.

## 임베드와 제외 쪽

- 임베드: p2-p37 (36장, 중복 없음, 슬라이드 순서).
- 제외: **p1 (표지)** 한 쪽. 렌더링 파일 `11_p01.png`는 생성만 했다. `11_p06`, `11_p07`은 그림/링크만 있는 쪽이지만 설명을 붙여 임베드했다.
- 검증(`tools/v4_ch11_build.py`): 이미지 참조 113개(고유 112), 존재하지 않는 참조 0, 슬라이드 미포함 [1], 800 KB 초과 0, v3/절대 경로 참조 0.

## 추가 시각 자료와 출처 (총 76개: crop 18 + 논문 19 + 도식 39)

**슬라이드 확대 crop 18개** (`tools/v4_ch11_figs.py`, 200 dpi): p04_a, p05_a, p12_a, p13_a/b/c, p16_a, p19_a, p20_a, p21_a, p28_a, p29_a/b, p31_a, p34_a, p35_a, p36_a/b.

**논문 그림 19개** (PyMuPDF로 arXiv PDF에서 추출, 캡션에 논문과 Fig 번호 표기): RT-2 Fig.1, OpenVLA Fig.2와 Fig.3, pi0 Fig.3과 Fig.7(일부), FAST Fig.4, Fast-WAM Fig.1, Fig.2, Fig.4, LingBot-VA Fig.2, Fig.3, Fig.4, ImageWAM Fig.1과 Fig.2, Diffusion Policy Fig.2와 Fig.3, ACT Fig.3(일부), Open X-Embodiment Fig.1, Octo Fig.2. (논문 PDF 전체는 임시 폴더에만 저장하고 저장소에는 넣지 않았다.)

**직접 그린 도식 39개** (`tools/v4_ch11_diags_*.py`, 모두 본문에 "일: 직접 그린 도식" 표기): robot_dof, obs_action, control_loop, bc_dataset, compounding, multimodal, vlm_recap, attention_toy, binning, fast_dct, fast_tokens, chunking, flow_toy, flow_multimodal, moe_weights, embodiment_pad, openvla_blocks, openvla_tokens, action_vocab, pi0_blocks, pi0_mask, pi0_timeline, language_paths, wam_paradigms, fastwam_mask, fastwam_blocks, lingbot_blocks, imagewam_blocks, results_bars, latency_compare, cycle_compare, joint_attention_toy, flow_steps, mask_mismatch, token_cost, family_tree, decode_toy, mask_gallery, token_layouts.

## 이번에 해소한 v3의 불확실성

| 항목 | v3 | 이번 결과 (근거) |
|---|---|---|
| pi0의 VLM freeze | 확인 못 함 | 논문에 `frozen`/`freeze` 서술이 없고 III절이 "PaliGemma를 우리 데이터 혼합으로 더 학습한다"고 적음 -> 함께 학습. 슬라이드/전사의 freeze 암시는 논문과 다르다고 명시 |
| 슬라이드 "Gemma 2.6B" | 3B와 불일치 | pi0 논문 Fig.3 자체의 라벨. PaliGemma 3B = SigLIP So400m(약 0.41B) + Gemma 2B(약 2.51B)로 파라미터 산수(4.13절)에서 2.92B. 2.6의 정확한 출처는 확인 불가 |
| LingBot-VA 두 stream인가 세 stream인가 | 판단 유보 | 영상/행동 **두 stream**(MoT) + frozen T5 cross-attention. 그림의 `Language Model` 상자는 T5 인코더 (논문 4.2절 + Fig.2) |
| "x4" 출처 | 확인 못 함 | Fast-WAM 초록의 "over 4x faster than existing imagine-then-execute WAMs", Fig.4 지연 810/190 = 4.26(IDM), 580/190 = 3.05(Joint) |
| Fast-WAM Joint 지연 | 확인 불가 | 580 ms (Fig.4 막대 값), pi0.5 180, w.o. co-train 190 |
| Fast-WAM 수치 | 표 값 | LIBERO/RoboTwin 표 재대조(평균 검산 포함), 실세계는 그래프에서 읽은 근사값과 본문의 10% 명시를 구분해 표기 |
| ImageWAM VAE frozen | 그림에만 | 논문 그림은 tokenizer, LLM, VAE enc/dec 모두 frozen, 본문 3.2절은 "VLM과 이해 구성 요소 frozen, 확산 branch와 expert만 학습" |
| ImageWAM 1/4, 1/6 | 영상 rollout 기준 | 표 5 재확인: FastWAM-IDM 대비 0.243, 0.153, FastWAM(1 step) 대비 0.87, 0.74, prefix-only는 194 대 198 ms로 이득 없음 |
| LingBot-VA 수치 표기 | 여러 표기 | 92.9/91.6(본문), 92.93/91.55(표 1), 92.90/91.50(Fast-WAM 인용), 92.0(결론)로 정리하고 논문 내부 표기 차이로 명시 |

## 남은 불확실성

1. "Gemma 2.6B"의 정확한 값(계산상 2.51B).
2. LingBot-VA의 부분 denoising 상한: 알고리즘 1은 s=0.5, 4.2절은 3 step으로 s=0.6 (논문 내부 불일치, 어느 쪽이 실제 설정인지 확인 불가). 표 3의 기준 설정이 동기 방식인지도 표에 명시 없음.
3. ImageWAM: 본 실험의 백본(FLUX.2 4B로 보이나 명시 없음), 기본 행동 denoise step 수, 표 2의 GR00T N1 행이 OpenVLA 행과 동일한 숫자(복사 의심).
4. Fast-WAM: $\lambda$ 값, 영상 해상도와 프레임당 토큰 수(192는 LingBot-VA의 값을 차용한 가정), VAE와 T5의 freeze 여부, 실세계 시도 횟수.
5. Fast-WAM 표의 "from WAN2.2" 행의 학습 조건. v3가 지적한 Motus 원 논문 수치 차이는 이번에 Motus 원문을 읽지 않아 재확인하지 못했다.
6. Fast-WAM 논문이 "video와 더 깊게 attend하기 때문"이라는 설명을 직접 검증하는 실험은 찾지 못했다(슬라이드 p32의 지적과 같다).
7. 전사 손상 구간과 슬라이드 p25의 애니메이션 세부. 전사는 도입, 구조 설명, 결과 해석의 요지에만 사용했고 퀴즈와 시험 범위에 대한 언급은 전사에서 확인되지 않아 이 장은 평가 범위를 주장하지 않는다.
8. 읽은 2026년 논문(Fast-WAM v2, LingBot-VA v2, ImageWAM v1)은 접근 가능한 판본이며 버전에 따라 숫자가 바뀔 수 있다. 읽지 못한 관련 연구(Motus, pi0.5, 후속 pi 계열 VLM gradient 차단 변형, OmniGen2/Ovis-U1/FLUX.2)는 이름만 언급했다.
9. 토이와 도식의 가정 값(모든 (일) 표기)은 논문 값이 아니다. 특히 pi0의 이미지당 256토큰, 글 20토큰, 헤드 8개 가정, 비디오 DiT의 폭 3072과 30층은 추정이다.

## 전사 사용 방식

전사 v2는 짧은 `🎓 강의 메모`(1-3문장 재서술, 31개)에만 썼다. 처리한 오류: VLA가 VLM/LLM 자리에 찍힌 곳, Q&A(VQA), 액션 엑스포트(action expert), QLU/KVRU 캐시(KV cache), 왬/램(WAM), 패스트 왬(Fast-WAM), 녹음 처음 56초 무텍스트. pi0 VLM이 "얼려져 있다"는 발화는 논문과 다르므로 본문에서 논문을 따랐고 그 불일치를 명시했다. 환각으로 의심되는 문장은 근거로 쓰지 않았다.

## 전사 갱신 (round C)

기준: CLOVA Note 전사 `Week12/week12_lecture_transcript.md`(51:42)를 1차, Whisper v2를 교차 확인용으로 사용. 백업: `parts/backup_round_c/`(11_vla.md, ch11_*.md, changelog_11.md), `pdf/backup_round_c/11_vla.pdf`. 크기 400.0 KB -> 416.2 KB(조립본 기준).

### 변경 집계 (강의 메모)
- 강의 메모 31개 -> 51개. 수정(재서술, 시각 표기, 사실 정정) 약 27개, 추가 약 20개, 삭제 1개(오디오-비디오 Week 10 메모, 근거 없음).
- 새로 넣은 것: 도입(00:00-01:20), p3 VQA 예시, p4-p5 설명, ViT 복습, OpenVLA 소개/두 갈래/detokenizer, p13 설명, p14 칠판 설명, **학생 질문 19:11, 19:47과 답(20:12-22:28)**, KV cache와 TMI(10 step), WAM 도입(키보드 입력 생략), joint/IDM 설명, LingBot 그림 예시("택배를 까세요"), Fast-WAM 소개와 "패스트는 생략하는 것"(33:29), mask 설명과 강사의 자기 정정(36:38), x4, 성능표 읽는 법(38:17), embodied PT 해석, **평가 설정 주의(41:41-43:02, p34 아래와 9.6절)**, ImageWAM 흐름/"약을 파는 얘기"/"춘추 전국 시대"/물컵 예, 토론 3가지(47:58-51:37)와 끝맺음.
- 부록 `읽기 안내`: Whisper 기반 교정표를 CLOVA 기준으로 교체(오인식 표 16행), 정정 목록, 시험·퀴즈 언급 절 신설. 서두는 늘리지 않음.

### CLOVA와 Whisper의 차이
- CLOVA는 녹음 처음부터 있다(Whisper v2는 처음 56초 무텍스트). Whisper v1의 48:48-52:14 공백은 v2가 채웠고 CLOVA에서는 약 46:41-51:37에 해당한다. 시각은 구간에 따라 1-2분 어긋난다.
- CLOVA는 51:37 "VLA 얘기를 다뤄봤는데 이제."에서 끝난다. 끝인사와 "로봇 쪽 전공이 아니라면 액션은 생성 대상 중 하나", "다음 시간부터는..."은 Whisper v2에만 있다. 이전 판은 이 말을 도입 메모에 붙였었다(정정).
- Fast-WAM 표의 숫자: Whisper v2는 "13.5", "7.6랑 90"으로 어긋났으나 CLOVA는 93.5, 97.6, "98대"로 표와 일치.
- 학생 질문은 CLOVA에만 온전히 있다(Whisper v2는 질문 부분이 답과 합쳐져 사라짐).
- DINOv2 "쓰거나" SigLIP(CLOVA) 대 "DINOv2랑 SigLIP"(Whisper). 논문은 둘 융합.
- 둘 다 깨진 곳: 01:10("사 먹지", "AD 파이랑 피즈"), 연구실의 유사 관측의 핵심 명사(CLOVA "클레이", Whisper "안내/사전 지식"), 44:50 "건설팅 티"(Whisper "슬픈 티"), "프레시 톡". 모두 확인 불가로 표기.

### 교수와 논문/슬라이드가 다른 곳
- **pi0 VLM freeze**: CLOVA("VLM은 프리트레인드고 얼려놓습니다. 학습 안…")와 Whisper v2("pre-trained고, 얼려놓습니다. 학습 안해요")가 일치하므로 교수가 실제로 한 말이다. 슬라이드 p13은 pre-trained VLM이라고만 적고 pi0 논문은 VLM을 함께 학습한다. 이전 판의 "전사가 불안정한 구간"이라는 설명은 틀려 정정했고, 두 진술을 병기하되 논문을 따랐다(4.2절, 4.8절, 4.9절 Q&A, 종합 9.7절).
- "교수가 '어디까지'에 따옴표를 붙여 강조"는 슬라이드의 표기였다. 교수는 말로 강조하지 않았다(정정).
- 교수의 "결국 cross-attention과 같다"는 근사다(행동 토큰이 서로를 읽는 점이 다름). 필자 해설로 병기.
- 교수의 mask 설명 중 36:02 "모든 프레임에 attend하지 않는다"는 f0을 읽으므로 "f0 이외의 모든 프레임"으로 읽었다(필자 해석).
- p37 소감 1 "동의가 됨"은 슬라이드의 글이다(이전 판은 교수의 말로 적음, 정정). 소감 2의 세 후보 중 (a),(b),(c)에 대응하는 교수의 말은 확인되나 (a)의 끝말이 깨졌다.

### 시험, 퀴즈 언급
CLOVA, Whisper v2, v1에서 시험/퀴즈/기말/중간/범위/출제/과제/공지/제출 검색: 해당 언급 없음("중간 결과물", "projector"는 무관). Whisper v2 끝의 "질문 있으신가요, 다음 주에 뵙겠습니다"(54:09)뿐. 장은 평가 범위를 주장하지 않으며 `시험 대비` 절은 필자의 것이라고 부록에 명시. CLOVA가 51:37에서 끝나므로 부재가 곧 증거는 아니다.

### 남은 불확실성
1. 01:10 학생에게 묻는 대목과 31:26 직후 "WAM 줄임말" 이야기(전사 깨짐).
2. 연구실의 유사 관측의 정확한 대상(CLOVA와 Whisper가 다름).
3. 39:11의 "엄밀하지 않다"가 가리키는 것을 슬라이드 p32에 맞춰 해석함. Motus에 대한 41:00 발언도 깨져 해석 보류.
4. 47:58 "영상 간단한 데서만" 뒤의 말(평가 과제가 단순하다는 뜻으로 읽음).
5. 이전 불확실성 목록(Gemma 2.6B 등)은 전사와 무관하여 그대로.

### 검증
빌드 검증(이미지 참조 112 모두 존재, 슬라이드 p2-p37), `v4_audit_slides.py`: thin 0, stacked 0, thin extra 0.

## 보강 이력 (round D)

백업: `parts/backup_round_d/`(11_vla.md, ch11_10_summary_glossary.md, changelog_11.md). 크기 416.2 KB(426,183 B) -> 440.6 KB(451,219 B), 조립본 기준.

### 추가한 것
- `## 시험 대비 총정리`를 `## 한 장 요약` 뒤, 기존 `## 시험 대비: 핵심 용어와 서술` 앞에 신설(`parts/ch11_10_summary_glossary.md` 안에 직접 삽입, 빌드 스크립트 수정 없음). 제목 아래에 "필자가 정리한 공부 안내이며 교수가 공지한 시험 범위가 아니다." 표기, 부록 `시험·퀴즈 관련 강의 언급`을 가리키는 문장 포함(범위 주장 없음: 부록이 말하듯 평가 언급을 찾지 못했고 전사가 끝에서 잘렸다는 한계만 인용).
- 기존 `시험 대비: 핵심 용어와 서술`(영한 용어표, 서술형 5문항)은 그대로 두고 새 절에서 "겹치지 않게 만들었다"고 안내(중복 방지). 본문 9.12절 종합 확인 문제 15개도 가리킴.
- `### 한 쪽 요약`(정의, 두 갈래, 모델 5행 표, 소감과 읽는 법; 약 2,260자 incl. 표/공백).
- `### 꼭 구분할 것`: 표 4개(행동 세 방식, mask 비교, WAM 세 모양, 사전학습 종류). 모두 본문 3.10, 4.10, 5.x, 6.x, 9.2, 9.5의 표와 숫자에서 가져옴.
- `### 예상 질문과 모범 답안`: 11문항(정의 1, 이유 2, 계산/추적 2, 그림 읽기 2, 비교 2, 한계 2), 각각 `(필자 예상)`과 절/슬라이드 포인터.
- `### 자주 틀리는 포인트`: 10항목(본문 `자주 헷갈리는 점` 박스 3개, 4.11, 9.9, 교수의 freeze 발언 대 논문, 교수의 cross-attention 근사, "모든 프레임" 발언).
- `### 직접 풀어 보기`: 연습 5개(binning, flow matching 한 걸음, 지연 비와 LIBERO 평균, 제어 시간 예산, 한 주기 추적과 KV cache 크기), 풀이는 모두 본문의 계산과 같은 값.

### 그림
Part B(미사용 그림)는 이 장에 해당 없음. 새 그림 없음.

### 생략과 주의
- 본문에 없는 사실은 넣지 않았다. 연습 4(c)의 Fast-WAM 제어 주기 50 Hz는 본문과 마찬가지로 가정(일)으로 표기. 연습 4(a)는 167 x 50 = 8.35초로 적었고 본문 3.14절의 "약 8.3초"와 반올림 차이만 있다(주석으로 병기).
- 기존 장의 `## 이 장의 목표와 읽는 법`이 "한 장 요약, 시험 대비, 용어집으로 복습"이라 안내하는 것은 그대로 유효하다(두 개의 시험 대비 절 모두 해당).

### 검증
빌드 검증(이미지 참조 112 모두 존재, 슬라이드 p2-p37, 오래된 경로 없음), `v4_audit_slides.py`: thin 0, stacked 0, thin extra 0. PDF는 재생성하지 않음.
