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
