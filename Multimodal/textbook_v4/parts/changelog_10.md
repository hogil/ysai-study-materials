# changelog_10: Chapter 10 (Vision-Language Models) v4

## 산출물

- `Multimodal/textbook_v4/10_vlm.md`: 661 KB (677,208 바이트, v3의 304 KB의 약 2.2배). 조립 스크립트 `tools/v4_ch10_build.py`가 `Multimodal/textbook_v4/parts/ch10_00 ... ch10_13_*.md` 15개 조각을 이어 붙인다.
- 그림 `Multimodal/textbook_v4/figures/10_*`: 슬라이드 38장(`tools/render_slides.py`, dpi 130) + 확대 25장 + 논문 그림 67장 + 직접 그린 도식 134장. 본문 임베드 262개(중복 0), 모두 800 KB 이하.
- 스크립트: `tools/v4_ch10_lib.py`(공용), `tools/v4_ch10_figs.py`(드라이버), `tools/v4_ch10_figs_{a,b,c,d,e,g1,g2,h,i,j,k1,m,n}.py`(그림 모듈), `tools/v4_ch10_seed_v3.py`(v3 본문에서 강의 절 조각을 만든 일회성 변환), `tools/v4_ch10_build.py`, `tools/v4_ch10_verify.py`. 실행은 `python -P`(아래 참고).
- 본문 구성: `# 제목` -> `## 이 장의 목표와 읽는 법` -> `## 기초 다지기`(기초 1-6) -> `## 1`-`## 7`(슬라이드 순서) -> `## 8`(종합 비교표, 선택 기준, 깨지는 곳, 교수 강조점, 해결/미해결) -> `## 한 장 요약` -> `## 용어집` -> `## 더 읽을 거리`.

## 임베드와 제외 쪽

- 슬라이드 임베드 36장 = p2, p4-p38(구분 슬라이드 p8, p13, p21, p26, p32 포함). 제외(내용 없는 쪽): **p1(표지), p3(목차)**. 순서는 슬라이드 순서와 일치, 중복 없음.
- 모든 `figures/...` 참조 존재, v3 경로와 절대 경로 참조 0건(`tools/v4_ch10_verify.py`).

## v3 대비 새로 쓴 것

1. **기초 다지기 6개 절 신설**(처음부터 설명): 기초 1 신경망과 학습(파라미터, 손실, 경사 하강법 4걸음, 역전파, frozen 대 trained와 기울기 통과, softmax와 cross-entropy), 기초 2 토큰/BPE/임베딩/다음 토큰 예측/온도, 기초 3 Transformer(3-토큰 attention 숫자 예, multi-head, 위치 인코딩과 RoPE 상대 위치 검증, residual/LayerNorm, causal 대 bidirectional 마스크, 생성과 KV cache, cross-attention), 기초 4 픽셀-패치-ViT([CLS], 위치 임베딩 보간, 토큰이 보는 것), 기초 5 대조 학습(3x3 InfoNCE, 온도와 기울기, 배치와 negative, SigLIP과 b 부호 규약, zero-shot), 기초 6 connector(공간 불일치, 5가지 계열, 입력 줄과 마스크 네 가지, 손실 마스킹, 2단계 학습의 논리, 질문의 선택 역할, 주입 위치 표).
2. **본문 각 모델에 SPEC 3절 구조 보강**: 슬라이드 확대 + 논문 그림 + 직접 그린 텐서 모양 도식 + 블록별 해설 + **설계 선택의 의미**(누가 누구를 보는가, frozen 대 trained, 압축이 남기고 버리는 것, 질문이 시각을 선택하는 방식) + 스스로 점검. 대상: Flamingo, BLIP-2, LLaVA, LLaVA-1.5-HD, Qwen2-VL/2.5-VL, LLaMA-VID/ToMe/Chat-UniVi, Chameleon, Transfusion, Janus, BAGEL.
3. **새 토이 계산**(모두 Python 검산, `(일)`): attention 3 토큰, RoPE 상대 위치, 3x3 InfoNCE 온도별 손실(t = 1, 3, 10, 30), SigLIP 0.380 대 14.669, 배치 크기와 어려운 negative, Perceiver Resampler 6 -> 2, tanh 게이트, Q-Former 마스크 칸 수(13/25, 25/25, 16/25), Flamingo 마스크(30/66 대 45), LLaVA attention 토이(83.3%, 94.1%), 토큰과 KV cache 비용 표(0.5 MiB/토큰 대 GQA 0.0547 MiB/토큰), Qwen2-VL 토큰 공식과 M-RoPE ID 표, 절대 시간 ID 표, 영상 토큰 예산(36,864 = 18 GiB, 1시간 7,200 ~ 2,073,600), 샘플링 aliasing, 풀링 대 ToMe 6 -> 4, 1D 대 M-RoPE ID 증가량, VQ 토이와 473배 압축, Transfusion 마스크 45 대 48, MG/ML, POPE 지표(Accuracy 0.75, F1 0.783, Yes 65%), DPO 손실 0.5544.
4. **v3에서 재사용한 검증된 서술**(강의 절의 뼈대): 슬라이드 읽기, 강의 메모, 논문 수치. 기계적 변환(`tools/v4_ch10_seed_v3.py`): v3의 `0.6.x절` 참조를 `기초 N절`로 변경, 180자를 넘는 강의 인용은 첫 문장으로 축약, `강의에서 교수가 한 말` 단락은 `> 🎓 강의 메모` 인용 상자로 변경, LaTeX 수식 4개는 일반 글자 코드 블록으로 변경, "자기 점검" 소제목은 "스스로 점검"으로 통일, 시험/퀴즈 단락은 범위를 단정하지 않는 한 문장으로 축소.
5. **v3 검증 보고서 수정 사항 유지**: SigLIP b 부호 규약(구현 규약 logit = t x·y + b, 슬라이드 식의 b는 반대로 읽음, 0.380 대 14.669), 시험 범위 비단정, MPEG "MB"/I-frame은 추정, LLaVA-1.5 p18 대 p20 구분(기본형 576 대 HD 타일링), rewriter 방향(짧은 프롬프트에서 긴 캡션 분포로), 교수의 환각 평가 예가 POPE와 같다고 단정하지 않음.
6. **8절 신설 내용**: 이해 중심 모델 표 A와 통합 모델 표 B, "어떻게 고르나" 표, "무엇이 깨지나" 12행 표, 7개 항목 체크리스트, 해결/미해결 표.

## v3의 불확실성: 해결한 것

| 항목 | 결론 | 근거 |
|---|---|---|
| p19 Video 1의 2,208토큰 | 슬라이드 p19 = Qwen2-VL 논문 Fig. 2 그대로. 2,208 = 8 시간 묶음 x 276(12 x 23). Qwen2.5-VL Fig. 1이 같은 구성의 그림에서 fps별 토큰을 644/1288/2576으로 표기(8초, 392 x 644, 0.5/1/2 FPS) | 두 논문 그림 직접 확인 |
| LLaVA 토큰 256, LLaVA-1.5 576, GELU, 마지막 직전 층, [CLS] 제거 | 공개 코드와 설정으로 확정(`mlp2x_gelu`, `mm_vision_select_layer -2`, `clip_encoder.py`) | 코드 확인 |
| LLaVA-1.5-HD 타일 크기 | 224 px 타일 + 224 px CLIP, 고해상도 전용 사전학습 없음 | 논문 A.1 |
| Qwen2.5-VL 시간 ID 한 칸 | `tokens_per_second = 2`, 간격 = tokens_per_second x 묶음이 덮는 초 -> 한 칸 = 0.5초 | HF transformers 코드 문서와 config |
| M-RoPE 규칙 | 글은 세 성분 동일, 이미지는 t 고정, 다음 모달리티는 최대 ID + 1, `mrope_section = [16, 24, 24]` | 논문 2.1절, config |
| POPE 수치 | LLaVA-1.5 7B random/popular/adversarial 87.3/86.1/84.2, 13B-HD 87.5/86.4/85.0 | 논문 Table 4 |
| Qwen2-VL 7B 구조 | LLM 28층, 폭 3584, KV head 4(GQA), ViT 32층 폭 1280 | HF config |
| window attention | 윈도 112 px, 전체 어텐션 블록 7, 15, 23, 31 | HF config |
| 단일 단계 학습 | 정렬 단계 생략이 성능 같거나 우세, 계산 20-25% 절감(p = 0.00558) | Prismatic 논문 |
| 비전 백본 파인튜닝 | 거의 모든 벤치마크에서 성능 하락(p = 0.00381), 특히 위치 지정 | Prismatic 논문 |
| world navigation | BAGEL 논문 Fig. 14 예시로 보충 | 논문 |
| PaliGemma prefix-LM | 이미지와 prefix는 양방향, suffix는 자기회귀 | 논문 Fig. 2, 4절 |

## 아직 열려 있는 불확실성

1. **Qwen2-VL Fig. 2의 영상 샘플링 설정**: 2,208을 만드는 계산이 둘 이상(1 fps, 또는 2 fps에 프레임 해상도 절반). Qwen2.5-VL 그림과의 유사로 1 fps가 자연스럽지만(추정) Qwen2-VL 논문이 직접 말하지 않는다.
2. **LLaVA-1.5-HD에서 전체 축소본의 위치(앞/뒤)와 타일 겹침 여부**: 논문에 명시 없음.
3. **교수가 말한 낚시 질문 벤치마크**: POPE(존재 여부)와 교수의 예(없는 물체의 속성)는 형식이 다르다. 같은 벤치마크라고 단정할 수 없다.
4. 기초 1-3절의 일부 일반 지식(Llama/Vicuna 차원, Adam 메모리 계수, BERT/T5 목적 등)은 `(일)`로 표시했고 원 논문을 열어 확인하지 않은 것이 있다. 확인한 것은 Attention, RoFormer, LLaMA 설정, Vicuna config 등.
5. 논문 내부 수치 불일치 병기: CLIP 어휘(49,152 대 49,408), SigLIP 식 대 Algorithm 1의 b 부호, BLIP-2 학습 파라미터(188M 대 103-108M), Qwen2-VL 크기(8B 대 7B)와 누적 토큰(1.4T 대 1.2T), Chameleon 토큰(4.4T 대 9.2T), ViT-L 파라미터(307M 대 계산 304.3M).
6. 슬라이드 주차 표기(p30 "Week 3", p34 "Week 2"), p5 "Axis 3: Conditioning" 출처, p6 하단 rewriter 줄은 확인하지 못했다. CLOVA 전사 손상 구간(p29-p31 일부, p35 Janus 한 문장, "무니 드림")은 요지만 적었다.
7. 일부 논문(MT-Bench, MLLM-as-a-Judge, Prometheus-Vision, DINOv2, MAE, ARO, Winoground)은 초록 수준에서 확인했다.

## 추가 그림 목록

### 슬라이드 확대 (25장, 200 dpi)

`10_p09_crop_a`, `10_p11_crop_a`, `10_p13_crop_a`, `10_p13_crop_b`, `10_p14_crop_a`, `10_p15_crop_a`, `10_p16_crop_a`, `10_p17_crop_a`, `10_p18_crop_a`, `10_p18_crop_b`, `10_p19_crop_a`, `10_p20_crop_a`, `10_p22_crop_a`, `10_p23_crop_a`, `10_p24_crop_a`, `10_p25_crop_a`, `10_p30_crop_a`, `10_p33_crop_a`, `10_p33_crop_b`, `10_p34_crop_a`, `10_p35_crop_a`, `10_p35_crop_b`, `10_p36_crop_a`, `10_p36_crop_b`, `10_p37_crop_a`

### 논문 그림 (67장, PyMuPDF로 arXiv PDF에서 잘라 냄)

- `10_paper_attn_fig1.png` (arXiv 1706.03762)
- `10_paper_attn_fig2.png` (arXiv 1706.03762)
- `10_paper_bagel_fig14.png` (arXiv 2505.14683)
- `10_paper_bagel_fig15.png` (arXiv 2505.14683)
- `10_paper_bagel_fig3.png` (arXiv 2505.14683)
- `10_paper_bagel_fig7.png` (arXiv 2505.14683)
- `10_paper_blip2_fig2.png` (arXiv 2301.12597)
- `10_paper_blip2_fig3.png` (arXiv 2301.12597)
- `10_paper_blip2_fig4.png` (arXiv 2301.12597)
- `10_paper_blip2_fig5.png` (arXiv 2301.12597)
- `10_paper_blip2_fig7.png` (arXiv 2301.12597)
- `10_paper_cham_fig5.png` (arXiv 2405.09818)
- `10_paper_cham_fig6.png` (arXiv 2405.09818)
- `10_paper_chatunivi_fig3.png` (arXiv 2311.08046)
- `10_paper_clip_fig1.png` (arXiv 2103.00020)
- `10_paper_clip_fig3.png` (arXiv 2103.00020)
- `10_paper_dpo_fig1.png` (arXiv 2305.18290)
- `10_paper_flamingo_fig3.png` (arXiv 2204.14198)
- `10_paper_flamingo_fig4.png` (arXiv 2204.14198)
- `10_paper_flamingo_fig5.png` (arXiv 2204.14198)
- `10_paper_flamingo_fig6.png` (arXiv 2204.14198)
- `10_paper_flamingo_fig7.png` (arXiv 2204.14198)
- `10_paper_instructblip_fig3.png` (arXiv 2305.06500)
- `10_paper_janus_fig3.png` (arXiv 2410.13848)
- `10_paper_janus_tab5.png` (arXiv 2410.13848)
- `10_paper_llamavid_fig2.png` (arXiv 2311.17043)
- `10_paper_llava15_fig1.png` (arXiv 2310.03744)
- `10_paper_llava15_fig2.png` (arXiv 2310.03744)
- `10_paper_llava15_tab1.png` (arXiv 2310.03744)
- `10_paper_llava15_tab2.png` (arXiv 2310.03744)
- `10_paper_llava15_tab34.png` (arXiv 2310.03744)
- `10_paper_llava15_tab78.png` (arXiv 2310.03744)
- `10_paper_llava_fig1.png` (arXiv 2304.08485)
- `10_paper_llava_tab1.png` (arXiv 2304.08485)
- `10_paper_llava_tab2.png` (arXiv 2304.08485)
- `10_paper_llava_tab45.png` (arXiv 2304.08485)
- `10_paper_llavarlhf_fig1.png` (arXiv 2309.14525)
- `10_paper_mm1_fig5.png` (arXiv 2403.09611)
- `10_paper_mmmu_fig1.png` (arXiv 2311.16502)
- `10_paper_mmmu_fig5.png` (arXiv 2311.16502)
- `10_paper_mmstar_fig1.png` (arXiv 2403.20330)
- `10_paper_mot_fig2.png` (arXiv 2411.04996)
- `10_paper_mot_fig3.png` (arXiv 2411.04996)
- `10_paper_mrope_survey_fig1.png` (arXiv 2510.23095)
- `10_paper_obelics_fig1.png` (arXiv 2306.16527)
- `10_paper_obelics_fig6.png` (arXiv 2306.16527)
- `10_paper_pope_fig1.png` (arXiv 2305.10355)
- `10_paper_pope_fig3.png` (arXiv 2305.10355)
- `10_paper_prismatic_fig4.png` (arXiv 2402.07865)
- `10_paper_prismatic_fig5.png` (arXiv 2402.07865)
- `10_paper_qwen25vl_fig1.png` (arXiv 2502.13923)
- `10_paper_qwen2vl_fig2.png` (arXiv 2409.12191)
- `10_paper_qwen2vl_fig3.png` (arXiv 2409.12191)
- `10_paper_qwen2vl_tab8_fig5.png` (arXiv 2409.12191)
- `10_paper_rlaifv_fig2.png` (arXiv 2405.17220)
- `10_paper_roformer_fig1.png` (arXiv 2104.09864)
- `10_paper_siglip_alg1.png` (arXiv 2303.15343)
- `10_paper_siglip_fig1.png` (arXiv 2303.15343)
- `10_paper_siglip_fig2.png` (arXiv 2303.15343)
- `10_paper_tome_fig1.png` (arXiv 2210.09461)
- `10_paper_tome_fig6.png` (arXiv 2210.09461)
- `10_paper_transfusion_fig3.png` (arXiv 2408.11039)
- `10_paper_transfusion_fig4.png` (arXiv 2408.11039)
- `10_paper_transfusion_fig5.png` (arXiv 2408.11039)
- `10_paper_videomme_fig2.png` (arXiv 2405.21075)
- `10_paper_vit_fig6.png` (arXiv 2010.11929)
- `10_paper_vit_fig7.png` (arXiv 2010.11929)

### 직접 그린 도식 (134장, matplotlib, `(일: 직접 그린 도식)`)

- `10_diag_a_*`: 21개 (소개, 기초 1-2)
- `10_diag_b_*`: 24개 (기초 3)
- `10_diag_c_*`: 15개 (기초 4)
- `10_diag_d_*`: 20개 (기초 5)
- `10_diag_e_*`: 15개 (기초 6)
- `10_diag_g1_*`: 12개 (3.2-3.4)
- `10_diag_g2_*`: 14개 (3.5-3.6)
- `10_diag_i_*`: 5개 (5절)
- `10_diag_m_*`: 5개 (3.7)
- `10_diag_n_*`: 3개 (6절)

## 작업 중 참고 사항

- 이 환경에서 `python -I`는 matplotlib가 필요로 하는 사용자 사이트 패키지(`packaging`)를 숨겨 실패한다. 그림 스크립트는 `PYTHONIOENCODING=utf-8 python -P tools/v4_ch10_figs.py [--only 이름접두사]`로 실행하고(드라이버가 자기 디렉터리를 sys.path에 넣음), 논문 PDF는 첫 실행 때 OS 임시 폴더로 내려받는다. 전체 재생성은 229개 그림 성공, 실패 0이었다.
- 작성 과정: 소개와 기초 1-4(조각 00-02)와 기초 6 앞부분(04a)은 하위 에이전트(sonnet)가 쓴 초안을 필자가 검수했고, 기초 5, 기초 6 뒷부분, 3-8절 보강, 도식 모듈 i, m, n, 모든 조립과 검증은 필자가 직접 썼다. 사용량 한도로 하위 에이전트 여러 개가 중간에 끊겨 이후는 에이전트 없이 진행했다.
- 기존 파일은 삭제, 덮어쓰기, 이동하지 않았다. 새 파일만 만들었다(`tools/v4_ch10_*.py`, `textbook_v4/10_vlm.md`, `parts/ch10_*.md`, `figures/10_*`, 이 changelog). git add/commit 하지 않았다(새 `.py`의 `git update-index --chmod=+x`는 커밋 시점에 필요). GPU 사용 없음.

## 보강 이력 (round A)

작업 방식: `parts/ch10_*.md` 조각을 고치고 `tools/v4_ch10_build.py --force`로 다시 조립했다. 보강 전 원본은 `parts/backup_round_a/`에 있다(`10_vlm.md`, `ch10_*.md` 15개). 앞머리의 짧은 도입과 마지막 `## 부록: 읽기 안내`는 그대로 두었다. 기존 본문, 태그, 수정 사항은 지우거나 약화하지 않았고 새 글은 모두 이미지 바로 아래(캡션 다음)에 삽입했다.

### 크기

- `10_vlm.md`: 700,873 바이트(684 KB) -> 828,986 바이트(810 KB, +약 125 KB). 슬라이드 그룹 평균 산문 3,879자 -> 약 4,940자.
- 감사(`tools/v4_audit_slides.py`): 얇은 슬라이드(<1200자) 7 -> 0, 이미지 연속 쌓임 3 -> 0, 설명 350자 미만 추가 이미지 101 -> 0.
- PDF(`python -P tools/v4_make_pdf.py 10`): 307쪽, 이미지 265개, 깨진 이미지 0, 요청 실패 0, 콘솔 오류 0, 글자 대체 문자(U+FFFD) 0.

### 확장한 슬라이드(감사 기준 산문 글자 수, 이전 -> 이후)

| 쪽 | 종류 | 이전 | 이후 |
|---|---|---|---|
| p2 | Overview | 821 | 2,326 |
| p4 | Why VLMs | 608 | 2,246 |
| p8 | 구분(Contrastive) | 423 | 1,836 |
| p21 | 구분(Training Recipes) | 128 | 1,706 |
| p26 | 구분(Video VLMs) | 474 | 1,812 |
| p32 | 구분(Unified) | 1,146(보강 전 사용자 목록 기준) | 1,591 |
| p37 | Summary | 568 | 1,997 |
| p38 | Next week | 1,112 | 2,384 |

각 블록은 슬라이드 이미지 바로 아래에 "슬라이드를 처음부터 풀어 읽기" 형식으로 넣었다. 읽은 라벨, 평이한 말 풀이와 비유, 앞뒤 쪽과의 연결, 작은 계산 예(p2: 596 토큰 줄, p4: 100만 편 캡션 가정 계산, p8: 3 x 3 대조 표, p21: 영수증 한 장으로 세 단계, p26: 1분 영상 토큰 예산, p37: 문제-해결-대가 표, p38: action 토큰 줄), 주의점으로 구성했다. 새 문장에는 `(일)`, `(추정)` 태그를 달았고 강의 메모는 새로 만들지 않았다.

### 이미지 쌓임 수정(3건)

`10_diag_d_dual_encoder -> 10_paper_clip_fig1`, `10_paper_clip_fig3 -> 10_diag_d_pseudocode_shapes`, `10_diag_d_chunked_ring -> 10_paper_siglip_fig1` 각각에 이미지 바로 아래 해설을 넣어 해소했다.

### 추가 이미지 해설(101개, 4-8문장 이상)

기초 1-2 4개, 기초 3 6개, 기초 4 4개, 기초 5 21개, 기초 6(VQ) 1개, 2절 1개, 3절 41개(Flamingo, BLIP-2, LLaVA, LLaVA-1.5, Qwen2-VL), 4절 5개, 5절 4개, 6절 14개, 7절 7개. 논문 그림과 슬라이드 확대는 해설을 쓰기 전에 이미지를 직접 열어 보고 라벨과 숫자를 읽었다(Flamingo Fig. 3-7, BLIP-2 Fig. 2-5/7, LLaVA Table 1/2/4/5, LLaVA-1.5 Fig. 1-2/Table 2, OBELICS, LLaVA-RLHF, RLAIF-V, ToMe, Chat-UniVi, Chameleon, Transfusion, Janus, MoT, BAGEL, MMMU, Video-MME, POPE). 직접 그린 도식은 그림 생성 스크립트의 라벨과 기존 캡션, 본문으로 확인했다.

### 이번 라운드에서 발견해 고친 것

- **`10_paper_blip2_fig5.png`의 자르기 오류**: 논문 7쪽에서 Figure 5가 아니라 옆의 Table 3/4 일부(캡션 CIDEr 표)가 잘려 있었다. 새 파일 `figures/10_paper_blip2_fig5_fix.png`(스크립트 `tools/v4_ch10_figs_r.py`, 논문 7쪽 왼쪽 단)를 만들고 본문 3.4절의 참조를 새 파일로 바꿨다. 원래 파일은 지우지 않았고 본문에서만 참조하지 않는다. 그림에서 읽은 값: 1단계 표현 학습이 있으면(빨강) OPT-6.7B 약 52에서 54, FlanT5-XL 약 59에서 63, 없으면(파랑) OPT 약 29에서 15 근처로 하락, FlanT5 약 39에서 44(눈대중 값).
- **PDF에서 깨진 이미지의 원인**: 본문의 `<image>`, `<BOS>`, `<EOC>`, `<STOP>`, `</s>`, `<BOI>`, `<EOI>`, `<object>`, `<img>`, `</w>`가 코드 표기 없이 쓰이면 HTML 태그로 해석되어 깨진 이미지로 잡혔다. 14줄에서 토큰을 역따옴표 코드로 감쌌다(의미는 그대로).
- 기존 캡션과 새 해설이 어긋난 곳은 새 해설에서 그림에 적힌 대로 읽었다(RLAIF-V의 네 단계 (1)-(4) 구성, Flamingo Fig. 3의 범례와 흐름 방향, BLIP-2 Fig. 4가 3 x 3 대화 카드라는 점, MMMU Fig. 1 자르기가 위와 왼쪽이 잘려 있다는 점). 기존 캡션은 지우지 않았다.
- 그림에서 읽은 새 수치(모두 눈대중, 이미지 직접 확인): Flamingo Fig. 6(attention 게이트 약 0.2-0.85, FFW 게이트 대부분 1.0 근처), OBELICS Fig. 6(LAION only 약 0.5 부근 정체, OBELICS only 약 0.55, 혼합 약 0.58), BAGEL Fig. 3 확대 창(MSE Dense 약 0.60, MoE 약 0.56, MoT 약 0.55; CE 약 1.04-1.07), BAGEL Fig. 7(생성 + Rewriter 약 80, Original 약 67, 지능형 편집 VAE+ViT 약 44 대 VAE 약 25), MMMU Fig. 5(지각 35%, 지식 부족 29%, 추론 26% 등).

### 추가한 내용(4항)

슬라이드나 논문에서 부족했던 것은 대체로 위 설명으로 채웠고 큰 신규 절은 만들지 않았다. p21(영수증으로 보는 세 단계)과 p32(네 모델 한 줄 미리보기) 보충 단락을 넣었다.

### 아직 불확실한 것

1. 이번에 읽은 논문 그림 수치(위 눈대중 값)는 이미지에서 읽은 것이며 원 논문 표의 정확한 숫자와 약간 다를 수 있다.
2. 기존 3.5절 이하의 일부 논문 그림 자르기는 위쪽이나 아래쪽이 잘려 있다(`10_paper_llava_fig1`은 하단 입력 줄이 없음, `10_paper_mmmu_fig1`은 위와 왼쪽이 잘림). 해설에서 이를 명시했고 이미지는 다시 자르지 않았다.
3. p2의 "So far" 다섯 주제 각각의 한 줄 풀이는 슬라이드에 없고 수업 앞부분에 대한 일반 요약이다(본문에 `(추정)`으로 표시). p38의 action 토큰 7개는 필자의 가정 예시다.
4. 이전 라운드의 열린 불확실성(Qwen2-VL Fig. 2의 샘플링 설정, LLaVA-1.5-HD 타일 순서 등)은 그대로다.

## 보강 이력 (round D)

- 추가: `## 시험 대비 총정리` 절을 `## 시험 대비: 핵심 용어와 서술` 바로 뒤, `## 용어집` 앞에 삽입(part 파일 `parts\ch10_13_sec8_end.md`에 직접 삽입, 빌드 스크립트 변경 없음). 구성: 라벨 문구와 시험 관련 강의 언급 안내(7.3절 강의 메모: 날짜와 범위 확인 불가, 8.7절: 교수 강조 모음), `### 한 쪽 요약`(약 2,100자), `### 꼭 구분할 것`(비교표 4개: 네 가지 연결 방식, 학습 단계별 학습 대상, 비디오 토큰 줄이기 세 가지, 통합 모델 네 가지), `### 예상 질문과 모범 답안`(12문항, 모두 `(필자 예상)`과 절/슬라이드 포인터), `### 자주 틀리는 포인트`(10개), `### 직접 풀어 보기`(5문제와 풀이).
- 자료: 한 장 요약, 8절 종합(8.1-8.8), 설계 선택 표(3.2, 3.8, 6.5), 각 절의 `스스로 점검` 상자와 토이 계산(2.1, 3.6, 3.7, 4.3, 5.1-5.3, 7.1)에서만 가져왔다. 큰 장이라 본문 전체는 읽지 않고 제목, 위 절들, 슬라이드 요점 부분을 읽었다. 이 장에 없는 사실은 넣지 않았다.
- 그림: 이 장에는 미사용 그림이 없다(`10_paper_blip2_fig5.png`는 의도적으로 교체되었으므로 그대로 둠). 기존 본문은 한 줄도 바꾸지 않았다(삽입만, 원본 대비 삭제 0줄).
- 크기: 829 KB -> 831 KB(850,648 bytes). 검증: `v4_ch10_verify.py` 누락 파일 없음, `v4_audit_slides.py` 얇은 슬라이드 0, 겹친 이미지 0, 얇은 추가 이미지 0.
- 백업: `parts\backup_round_d\10_vlm.md`, `ch10_13_sec8_end.md`, `changelog_10.md`.
