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
