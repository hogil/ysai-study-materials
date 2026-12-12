## 부록: 읽기 안내

이 부록은 본문을 읽는 데 꼭 필요하지는 않다. 본문의 어떤 말이 어디서 나왔는지, 믿어도 되는지를 확인하고 싶을 때 찾아보는 자료다. 순서는 태그와 녹취의 한계, 복습 슬라이드별 결함 표, 교수의 강조 목록, 어긋난 곳, 불확실한 점, 필자의 추론이다.

### 한 문장으로 먼저

15주차 복습 강의의 슬라이드 60쪽을 13개 절로 따라가며, 잘리거나 흐리거나 빠진 그림은 1-13장의 원본 슬라이드와 논문 그림으로 채워서 한 학기의 줄기를 다시 잇는 장이다. 줄기는 이미지 생성 -> 비디오 -> 월드 모델 -> forcing, 메모리 -> 피지컬 AI -> VLM, VLA, RL token이고 곁가지로 오디오-비디오가 있다. (슬라이드, 강의)

### 이 장은 무엇이고 무엇이 아닌가

- 이 장은 **강의 녹취가 아니라 교재**다. 뼈대는 두 가지다. (a) 복습 슬라이드 PDF 60쪽(`review-lecture-slides.pdf`), (b) 그 슬라이드의 원본인 1-13장의 슬라이드와 논문 그림. 녹취는 `> 🎓 강의 메모:` 상자에 짧은 곁다리로만 넣었다.
- 이 장은 **새로 가르치는 장이 아니다.** 각 절은 슬라이드의 주장, 그것이 왜 필요한지, 핵심 원리를 다시 짚기만 한다. 자세한 설명은 `(-> N장 §k)`로 넘긴다.
- 그림의 이름 규칙은 다음과 같다. 복습 슬라이드는 `figures/14_pNN.png`, 1-13장 원본 슬라이드는 `figures/NN_pXX.png`, 슬라이드의 그림만 뽑아낸 것은 `NN_pXX_img_K.png`, 확대는 `NN_pXX_crop_*.png`, 논문 그림은 `NN_paper_*.png`, 직접 그린 도식은 `NN_diag_*.png`다. 이 장에서 새로 만든 그림은 `14_diag_implicit_classifier.png`(4절 p16)와 `14_crop_b_p40_lostline.png`(9절 p40) 둘이다.
- 시험 범위는 이 장이 정하지 않는다. `시험 대비 총정리`는 필자가 만든 공부 안내일 뿐이다. 교수가 실제로 한 말과 그 한계는 `시험·퀴즈 관련 강의 언급`에 있다.

### 출처 태그

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 복습 슬라이드 또는 원본 슬라이드에 적힌 글 |
| (슬라이드 이미지) | 슬라이드나 그 안에 붙은 논문 그림, 표, 식을 눈으로 읽은 것 |
| (논문) | 1-13장에서 논문 원문으로 확인한 내용 |
| (강의) | 교수가 한 말(녹취에서 확인된 것만. 기계 전사라 오류가 있을 수 있음) |
| (일) | 필자가 직접 계산한 토이 예, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 필자의 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 녹취, 논문 어디에서도 확정할 수 없는 것 |

### 자료의 한계와 녹취 처리

- 녹취는 `Week15\week15_lecture_transcript_whisper.md`다. faster-whisper large-v3가 만든 기계 전사(v2)이고 강의일은 2026-12-07, 길이는 57분 46초다. 표에 적은 시각은 전사 문단이 시작하는 시각이다. 말한 문장은 그 문단 안의 더 뒤쪽일 수 있다.
- **녹취는 슬라이드 7쪽(low-poly horse)에서 시작한다.** 슬라이드 1-6쪽에 대한 녹취는 없다. 또 녹취는 슬라이드를 한 장씩 설명하지 않고 학기를 되짚으며 요약해서 말한 것이다(약 1분 30초 간격의 문단). 그래서 시각과 슬라이드를 짝지은 것은 내용을 보고 필자가 정한 것이다(추정). 슬라이드가 넘어간 시각은 전사에 없다.
- 전사가 깨뜨린 말은 슬라이드로 바로잡아 썼다. 예: "디비션"은 diffusion, "클래스파이어, 클래시파이어"는 classifier, "컨티뉴스"는 continuous, "마코브"는 Markov, "인플레셋 클래시파이어"는 implicit classifier, "MT 스트링"은 빈 문자열(empty string), "풀어텐션"은 full attention, "벨러스티"는 velocity, "펄싱"은 forcing, "유니파이"는 UniPi, "T2I"는 teacher forcing(TF)의 오인식으로 읽었다. "램, 웹"은 WAM, "익스프레스, 익스플리시트 메모리"는 explicit memory, "인플리스, 인플리셋 메모리"는 implicit memory, "디바이보사"는 확인 불가다.
- 이 장은 기술적 주장에는 **슬라이드와 논문으로 확인되는 내용만** 쓴다. 녹취는 교수가 무엇을 강조했는지만 보여 준다. 교수의 말이 논문과 다른 곳은 둘 다 적고 논문을 따랐다(`시험 대비 총정리`의 `자주 틀리는 포인트` 표).

### 복습 슬라이드의 결함과 가져온 자료 (p1-p60)

복습 슬라이드를 전체 크기로 열어 보고 판정했다. 발표 연출로 일부러 흐리게 한 것은 `흐림(의도)`로 적었다. 슬라이드 자체는 멀쩡한데 앞뒤 슬라이드가 빠져 설명이 비는 경우는 `온전`에 이어 썼다. 표의 `원본`은 1-13장의 슬라이드(`N장 pXX`)와 그 크롭, 래스터, 논문 그림, 도식을 말한다. 이 장에서 새로 만든 그림은 p16과 p40뿐이다.

| 슬라이드 | 상태 | 가져온 자료 |
|---|---|---|
| p1 제목 | 온전(띄어쓰기 빠진 제목) | 없음 |
| p2 규칙 기반 AI | 온전. 앞 슬라이드(IF-THEN 규칙)가 빠져 "[code ...]" 상자의 맥락이 없음 | 1장 p11, p12 크롭 |
| p3 데이터 기반 AI | 온전. "salary = AI(year)" 슬라이드가 빠짐 | 1장 p14, p14 크롭 |
| p4 판별 대 생성 | 흐림(의도: 왼쪽 절반이 흐리고 원본 1장 p15도 동일), 번호 "4"가 이미지에 겹침. "???" 답과 12클래스가 빠짐 | 1장 p15, p16, p17 |
| p5 Diffusion | 가려짐과 잘림(구글 화면 위에 연기 사진이 겹침, 원본 1장 p20도 동일. 오른쪽 입자 그림 아래가 잘림). "거꾸로 하면 생성"이 빠짐 | 1장 p21, p22 래스터, p25 래스터 |
| p6 Stable diffusion | 온전. 구조 그림 없음(논문 표만) | 논문 LDM Fig. 3, Fig. 2, 1장 p27 |
| p7 텍스트로 스타일 | 온전. 앞 슬라이드 "Not enough... why?"가 빠짐 | 1장 p38 |
| p8 Visual style prompting | 온전. 메커니즘(swapping self-attention)과 비교가 없음 | 논문 VSP Fig. 3, 1장 p41, p42 래스터 |
| p9 ControlNet | 온전(저해상도). zero convolution 구조가 없음 | 논문 ControlNet Fig. 2, Fig. 3, 3장 p32 |
| p10 Model(Markov) | 흐림(의도: diffusion 쪽이 거의 안 보임), `for` 글자가 줄 아래로 처짐. 문제 정의 슬라이드가 빠짐 | 2장 p6, p7, p8 |
| p11 Simplest FM | 온전하나 **왼쪽 파이썬 코드 상자가 너무 작아 읽히지 않음**. 두 단계와 샘플링 슬라이드가 빠짐 | 2장 p15 크롭 a/b, p13, p14, 필자 도식 |
| p12 Straight path | **잘림**: 부제 "Iterative sampling (slow)"의 아래쪽 절반이 그림 흰 배경에 가려짐(원본 2장 p32는 온전) | 2장 p32 래스터, ODE Euler 도식 |
| p13 Corner case | 온전(큰 빨간 물음표는 의도). 답(평균 속도)과 결과가 빠짐 | 2장 p34 래스터, p34 크롭, p37 |
| p14 Reflow | 온전. 아래 절반이 비어 있고 세 성질이 빠짐 | 2장 p39 래스터, p40, p41 크롭, p42, 필자 도식 3종 |
| p15 Classifier guidance | 온전(`y` 위에 작은 점 찌꺼기). 가이던스 식이 없음. 이전 강의에 없는 새 슬라이드 | 2장 p28, p28 크롭 |
| p16 Implicit classifier | **잘림**: 아래 식의 분모 줄(`p(z)`, `p(c)p(z)`)이 아래쪽에서 잘림, 식 위에 분홍 선 흔적 | **새 도식** `14_diag_implicit_classifier` |
| p17 Classifier-free guidance | 온전(오른쪽 상자 줄바꿈이 깨짐: "cond/unco" + "nd"). CFG 식이 없음 | 2장 p29, 2장 CFG 벡터 도식, 1장 CFG 도식, 논문 CFG Fig. 2 |
| p18 Inflating | 겹침(불릿이 구조도 글자와 겹침, 원본 3장 p4도 동일). 원본 하단의 출처(HARIVO ECCV 2024)와 구성품 슬라이드가 빠짐 | 3장 p4 크롭, p9 크롭, p11, p12 크롭, p13 크롭, p16, 어텐션 패턴 도식 |
| p19 Axis 4: Data | 온전. "네 개의 축" 지도가 빠져 Axis 4의 의미가 없음 | 3장 p18, p22 래스터, 논문 SVD Fig. 2, 데이터 깔때기 도식 |
| p20 Text | 온전. "What x when" 지도가 빠짐 | 3장 p27, p25, rewriter 분포 도식 |
| p21 Image | 온전. 실험 사진과 구현(채널 concat)이 빠짐 | 3장 p28 래스터, p29, I2V concat 도식 |
| p22 Zero-shot | 온전하나 다른 덱(4장 p7)을 통째로 가져옴(번호 "7"). 제목 일부가 연한 회색, 영상 프레임 일부가 흐림(의도). 작은 글씨 | 4장 p7 크롭 a, Veo 파이프라인 도식, 논문 Veo Fig. 3 |
| p23 CoF | **작음**: 서로 다른 두 논문 그림을 줄여 붙여 곡선 끝 숫자와 범례 판독 곤란. 슬라이드 문구가 정사각 미로 수치와 일부 충돌 | 4장 p12 크롭 a, 논문 Veo Fig. 7, CoF 미로 도식, 미로 결과 도식 |
| p24 Veo 3 abilities | 온전하나 x축 과제명이 작고 비스듬. 이모지 뜻 설명 없음 | 4장 p13 크롭 a, 계층 도식, 논문 Veo Fig. 62, 정량 도식 |
| p25 Feed-forward perception | 온전하나 글씨 작고 범례, 논문 출처 없음 | 4장 p16 크롭 a/b, 논문 GenCeption Fig. 4, 구조 도식, 호출 비교 도식, 4장 p17 |
| p26 World model | 온전(영상의 정지 프레임 한 장. PDF 글자 층의 "same machinery - different interface"는 화면에 없음) | 5장 p9, 5장 도식 ladder |
| p27 Action? | 온전(키 5개 대 프레임 7장은 개념도). open/closed loop 구분 슬라이드가 복습 덱에 없음 | 5장 p11, p11 크롭 b, GameNGen Fig. 3, DIAMOND Fig. 1, 5장 도식 action dims |
| p28 Part 3: Interactivity | 글만 있음 | 5장 p13(동일), 도식 attn masks, CausVid Fig. 1, 도식 attn cost |
| p29 Video model vs World model | 왼쪽 의자 영상의 설명 글 없음(정지 사진에는 결함이 안 보이고 수업 중 영상 재생이 실패함) | 5장 p20, p21, Physics-IQ Fig. 4 |
| p30 Training != sampling condition | 온전(오른쪽 4프레임은 정지 사진, 원인을 보이는 Causal DiT 그림 없음) | 5장 p17, 도식 train vs sample, GameNGen Fig. 4 |
| p31 Teacher forcing | 약하게 잘림(오른쪽 가장자리와 슬라이드 번호 일부, 그림 캡션 "(a) Teacher Forcing Training" 없음) | 7장 p11 raw, Self Forcing Fig. 1(세 패널), 7장 p10 |
| p32 Diffusion forcing | 온전(캡션 "(b)" 있음) | 7장 p12 raw, p14, CausVid Fig. 5 |
| p33 Exposure bias | **흐림**: 낮은 해상도 캡처, 6줄 중 3줄만 남기고 방법 이름을 Model A/B/C로 바꿈 | 7장 p35 raw(6줄 원본), 도식 exposure curves, GameNGen Fig. 7 |
| p34 Self-Forcing | 그림이 매우 작고, 항목 2 "Rolling KV cache"에 그림이 없음(그림 없음), 파란 글씨가 슬라이드 번호를 가림 | 7장 p18 crop c, 도식 selfrollout chunks, 7장 p21, p26, 도식 rolling cache steps, 도식 speed scatter |
| p35 Why is this important? | 글만 있음 | 8장 p6, 도식 mdp vs updp, 도식 dyn explosion(8장 p7은 동일) |
| p36 Action adaptation | 흐림(의도: 교수의 강조용, 해상도 낮음). 짝 슬라이드 "Action Execution"이 빠짐 | 8장 p12, 도식 idm arch, 도식 inverse dyn toy, UniPi Fig. 4, 도식 open closed |
| p37 Conclusion | 글만 있음 | 8장 p21, UniPi Fig. 1(8장 p19는 동일) |
| p38 Overview | 온전하나 글씨가 작고 해설이 없음(세부 슬라이드 p28-p34가 빠짐) | 8장 p27 crop a/b/c, p31, p34 |
| p39 Conclusion | 글만 있음 | 도식 compare pipelines, PhysWorld Fig. 6(8장 p35는 동일) |
| p40 Motion-aware Loss | **잘림**: 맨 아래 문단의 마지막 줄 "with λ as a hyperparameter (we set λ = 1)."이 잘림 | **새 크롭** `14_crop_b_p40_lostline`(원본 9장 p8을 200 dpi로 재렌더), 9장 p8 crop b, p7, 도식 motion weight, Syncphony Fig. 6 |
| p41 Audio Sync Guidance | 온전(그림이 작음) | 9장 p4, p9 crop a, 도식 cfg vectors, 9장 p23 |
| p42 CycleSync | 온전. 기존 지표 실패와 사람 상관의 증거 슬라이드가 빠짐 | 9장 p27 crop a, 도식 cyclesync toy, V-AURA Fig. 1, 9장 p26, Syncphony Fig. 7, 9장 p28 |
| p43 CLIP | **일부 잘림과 겹침**: 수식 `L = ½(CE_image→text + CE_text→image`의 닫는 괄호가 잘림, 오른쪽 큰 괄호가 가장자리에 걸림, 행렬 글자가 맨 아래 행에 붙음. 그림은 CLIP 논문 Fig. 1의 (1)만 있고 (2), (3)이 빠짐 | `10_paper_clip_fig1`, `10_p09_crop_a`, `10_diag_d_sim_matrix` |
| p44 Limits of CLIP & SigLIP | 글만 있음 | `10_diag_d_global_vector`, `10_diag_d_bow_toy` |
| p45 A common template | 온전. 비전 인코더와 Projection 상자가 겹쳐 그려져 별개 모듈임이 안 보이고 토큰 수, 모양, freeze 표시가 없음 | `10_p14_crop_a`, `10_diag_g1_three_families`, `10_p20` |
| p46 Why video is hard | **작고 흐림**: 비디오 생성 U-Net 도식을 재사용해 글자 판독 불가, 아래 절반이 비어 있고 토큰 수를 보여 주는 그림 없음 | `10_diag_i_budget`, `10_diag_i_sampling`, `10_diag_i_pool_tome` |
| p47 Transfusion | 온전. 이미지 입력 만드는 법(VAE 잠재 패치), attention 마스크, Chameleon과의 대비가 없음 | `10_paper_transfusion_fig3`, `10_diag_n_transfusion_mask`, `10_diag_n_unified_compare`, `10_p33` |
| p48 OpenVLA | 온전. 번호 ①②③ 설명, 행동 토큰화, 속도 한계가 그림에 없음 | `11_diag_openvla_blocks`, `11_diag_binning`, `11_diag_openvla_tokens` |
| p49 pi0 | 구조도는 온전하나 핵심 설명 세 장(원래 p14-p16)이 통째로 빠짐 | `11_p14`, `11_diag_π0_blocks`, `11_diag_π0_mask` |
| p50 WAM / Fast WAM | 글만 있음 + 세 번째 줄이 옅은 회색(애니메이션 미공개 상태로 추정) + 오른쪽 아래에 설명 없이 떠 있는 메모. 구조도 없음 | `11_p19`, `11_p20`, `11_p28`, `11_diag_fastwam_mask` |
| p51 LIBERO 표 | 표는 온전. 점선 상자의 아래 변이 마지막 행에 걸리고 아래 메모가 두 줄로 끊김. "추가 실험은 없습니다. 그냥 주장" 단서(원본 p32)가 빠짐 | `11_p31_crop_a`, `11_p32` |
| p52 ImageWAM | 구조도 온전. 결과(원본 p36 표와 막대)가 빠짐. 그림 흐름이 위에서 아래 | `11_diag_imagewam_blocks`, `11_p36` |
| p53 Problem | 온전. 네 과제와 세 증상의 숫자가 빠짐 | `12_p04` |
| p54 Challenges | 글만 있음. 예산 내역을 보여 주는 그림 없음 | `12_diag_real_robot_cost`, `12_p11` |
| p55 RL 사전 지식 | 글만 있음, 순환이 안 보임, 원본 p13 정의(policy/reward/critic)가 빠짐 | `12_diag_rl_loop` |
| p56 RL-Token | **작고 거의 안 읽힘**, 왼쪽 절반이 비어 있고 원본 p20-p25 6장이 한 장으로 줄어듦 | `12_paper_rlt_fig2`, `12_diag_rltoken_blocks` |
| p57 Venn | 그림만 있고 설명 없음. `today's paper`, 진행 표시줄, 쪽번호 7은 원래 강의의 것 | `13_diag_revisit`, `13_diag_design_axes` |
| p58 Explicit memory | 글만 있음(원본 p10). 정의 슬라이드가 빠지고 쪽번호 10과 진행 표시줄 잔존 | `13_p09`, `13_diag_explicit_flow`, `13_p12` |
| p59 Implicit memory | 글만 있음(원본 p14). 정의 슬라이드가 빠지고 쪽번호 14 | `13_p13`, `13_diag_implicit_flow` |
| p60 Conclusion | 글만 있음(원본 p31). MosaicMem이 소개되지 않았고 증거 표가 없음. 쪽번호 31 | `13_p17`, `13_diag_design_compare`, `13_diag_table1_bars` |

**요약.** **잘렸다고 판정한 것**은 p12, p16, p40(마지막 줄), p43(수식)이고, p5와 p31도 일부 가려지거나 잘렸다. **일부러 흐리게 한 것**(발표 연출)은 p4, p10, p36이고, **해상도가 낮아 흐린 것**은 p33, p46이다. **너무 작아 읽히지 않는 것**은 p11(코드), p23, p24, p25, p34, p56이다. **글만 있어 그림이 없는 슬라이드**는 p28, p35, p37, p39, p44, p50, p54, p55, p58, p59, p60이다. 나머지 대부분은 슬라이드 자체는 온전하나 앞뒤 슬라이드가 빠져 설명이 비어 있다.
