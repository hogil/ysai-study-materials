# 논문 수치 재대조: 장 10
요약: `(논문` 태그 줄 344줄 중 수치가 있는 주장을 논문별로 묶어 확인 (개별 수치 단위로 센 근사치). 확인한 수치 약 150개 / OK 약 145 / MISMATCH 0 / NOT FOUND 2 / AMBIGUOUS 3 / unchecked 일부(아래 목록)

방법: arXiv MCP(download_paper + search_paper_text)로 본문, 표, 부록 텍스트에서 해당 숫자를 직접 검색해 확인했다. 그림 캡션에 풀어 쓴 수치(그림에서 눈으로 읽은 막대, 선 값)는 대부분 텍스트 표로 존재하는 것만 확인했고, 그림 속 값은 unchecked로 두었다. 읽기 전용 작업이며 이 보고서 외 파일은 건드리지 않았다.

## MISMATCH (먼저, 가장 중요)
없음. 확인한 수치 중 논문 값과 다른 것은 발견하지 못했다.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) |
|---|---|---|---|---|---|
| 10_vlm.md:5215 | Video-MME는 900개 영상(총 254시간) | 254시간 | NOT FOUND. 900 videos, 2,700 QA(3/영상), short<2분, medium 4-15분, long 30-60분, 길이 11초~1시간은 확인. "254", "hours", "hour"로 검색했으나 총 시간 수치 없음 (v3 본문 텍스트 기준, 그림 안에만 있을 수 있음) | Abstract, Sec 1, 4.1 | 2405.21075 |
| 10_vlm.md:4075 (그림 4.2-4 캡션, 그리고 4071-4079 본문) | MM1 데이터 혼합 ablation | 캡션 100%: 0-shot 39.3, 4-shot 43.8, 8-shot 45.0 / 66:33: 35.9, 58.0, 61.1 / 인터리브 100%: 25.8, 53.6, 56.9 | NOT FOUND (접근 실패). HTML 버전이 없고 PDF 변환 확장이 설치되어 있지 않아 본문 텍스트를 검색하지 못함. ar5iv로 첫 부분만 열림 | Fig. 5 | 2403.09611 |
| 10_vlm.md:1628, 2519-2533 | CLIP 텍스트 인코더 12층 폭 512, head 8, 63M | 폭 512, head 8 | AMBIGUOUS. 본문 3.4(교재 2.4절)는 "base size 63M-parameter 12-layer 512-wide, 8 heads"이고 표 20(부록 F)의 ViT-L/14 및 ViT-L/14-336px 행은 텍스트 Transformer 폭 768, head 12. 교재가 "가장 좋은 모델(ViT-L/14@336)" 문맥 바로 뒤에 폭 512를 적어서, 읽는 이가 L/14의 텍스트 인코더가 512라고 오해할 수 있음. base 기준이라는 한정이 필요 | 표 20 (Appendix F), Sec 3.4 | 2103.00020 |
| 10_vlm.md:3380, 3516 | LLaVA-1.5 "11개 벤치마크" SOTA | 11개 | AMBIGUOUS. Abstract는 "state-of-the-art across 11 benchmarks", 본문 4.2는 "best overall performance on 12 benchmarks", 4.1은 "totalling 12 benchmarks". 교재 값은 abstract와 일치하고 논문 내부가 서로 다름 | Abstract / Sec 4.1-4.2 | 2310.03744 |
| 10_vlm.md:1836, 2749 등 SigLIP | 배치 16k 미만에서 sigmoid 우세, 32k 최적, softmax 98k, 307k 둘 다 저하, 4096 vs 2048 | 위 수치 | AMBIGUOUS(출처). SigLIP 원문 PDF 변환 불가(HTML 없음, LaTeX 소스 불가, ar5iv 변환 실패). arXiv abs 페이지(84.5%, 2일, 4 TPUv4, 1M 배치 실험, 32k 충분)와 alphaxiv 요약(4k-16k sigmoid 우세, 32k 73.4 vs softmax 98k 73.2, 307k 하락, 4096 vs 2048, t'=log 10, b=-10)으로 일치를 확인했으나 본문 표 직접 확인은 못 함 | Abstract, Sec 3-4 | 2303.15343 |

## OK 목록
(줄 번호 | 논문, 확인한 수치와 위치)
- ViT 2010.11929: 1207 (Table 2: 88.55/87.54/88.4,88.5, TPUv3-core-days 2.5k/9.9k/12.3k; Sec 5.3 ViT-L이 ViT-B보다 낮음), 1309/1329 (224, patch16, 196 토큰은 계산), 1357-1364 (Table 8: 0.61382/0.64206/0.64001/0.64032), 1455-1461 (Table 1: 12/768/3072/12/86M, 24/1024/4096/16/307M, 32/1280/5120/16/632M), 1507 (JFT 18k classes 303M images, IN-21k 21k/14M, IN 1.3M)
- CLIP 2103.00020: 1376, 1578, 1628, 1677 (temperature 0.07 초기, 100 clip), 1695 (batch 32,768), 1747-1755 (1.3%, 3.5%, 약 5%, 76.2 vs 11.5, top-5 95%), 2519-2533 (400M 쌍, 32 epochs, 63M 12층, 76 길이, 49,152(본문)/49,408(표 18), 256 V100 12일, RN50x64 18일 592 V100), 1396 (표 20: ViT-L/14 폭 1024, 임베딩 768)
- RoFormer 2104.09864: 743 (식 16), 755 (theta_i = 10000^{-2(i-1)/d}), 753 (long-term decay, 3.3절)
- Attention Is All You Need 1706.03762: 628 (d_model 512, h 8, d_k 64), 698/714 (Table 3 행 E, sinusoidal), 800 (d_ff 2048)
- DINOv2 2304.07193: 1507 (LVD-142M 142M, ViT-g 1.1B)
- MAE 2111.06377: 1507 (75% 마스킹, ViT-H 87.8%)
- SigLIP 2303.15343: 1836, 2739, 2749 (위 AMBIGUOUS 항목의 출처 한계가 있음, 값은 일치)
- Flamingo 2204.14198: 2111/3081/3130/5737 (tanh gating 제거 -4.2%, Table 3 iii), 3017 (표 5: 435M, 1.4B/7.1B/70B, 194M, 1.2B/1.6B/10B), 3011/3001 (64 latents), 3028/3097/2115 (N=5 학습, N=32 평가), 3030-3041 (M3W 약 43M 페이지, ALIGN 1.8B, LTIP 312M, VTP 27M(약 22초), 가중치 1.0/0.2/0.2/0.03, 500k step, 1536 TPU 15일, M3W 제거 70.7->53.4 = -17.3, 이미지-텍스트쌍 제거 -9.8, 처음부터 학습 -12.9), 3041 (32-shot VQAv2 67.6, COCO CIDEr 113.8, Table 1)
- BLIP-2 2301.12597: 3141-3157/2080-2082 (188M, 32 query x 768, 257x1024, 한 블록 걸러 cross-attention, BERT-base 초기화), 3178 (표 6: 84.5/67.2 -> 85.4/68.3), 3186 (129M, COCO/VG/CC3M/CC12M/SBU, LAION 115M, CapFilt 10개 생성 top-two, 250k/80k step, 16 A100 6일/3일), 3192/3302 (188M vs 10.2B, 65.0 vs 56.3, 8.7%, 54x), 표 2 103M-108M
- LLaVA 2304.08485: 1406 (표 8: 89.96, -0.96), 3354 (595K, 158K, 1 epoch lr 2e-3 batch 128, 3 epoch lr 2e-5 batch 32, 4시간/10시간, 8 A100), 3380/3516 (85.1%, 92.53%, 90.92, MM-CoT Large 91.68)
- LLaVA-1.5 2310.03744: 3365-3380 (11개, 1.2M, 약 1일 8 A100, 표 7 데이터 158K/40K/83K/72K/9K/80K/66K/22K/48K/86K = 665K, 558K, MME 1323.8 vs 809.6, 표 9 batch 256/128 lr 1e-3/2e-5 warmup 0.03, 6시간/20시간, 75%), 3506 (표 2 전 행: 809.6/1197.0/1323.8/1355.2/1377.6/1426.5/1450/1469.2/1510.7/1531.3, MM-Vet 25.5, GQA 47.3->62.0), 3561-3566 (224 타일, 최대 6 grid, 672x448), 3632 (표 3: 7B 336 TextVQA 58.2 GQA 62.0 VQAv2 78.5; 13B 80.0/61.3; 13B-HD 81.8/64.7/62.5), 5289/5580 (표 4: POPE 87.3/86.1/84.2)
- Qwen2-VL 2409.12191: 3695-3716 (675M, 66 토큰, 2 fps, 3D conv 깊이 2, 16384 토큰, min 100 x 28x28, max 16384 x 28x28, 평균 1,924, 표 7: InfoVQA 75.89 RealWorldQA 70.07 OCRBench 866 MMMU 53.44), 3790 (1단계 ViT만 약 600B, 2단계 +800B, 3단계 ViT 고정 후 LLM), 5593 (누적 1.4T)
- Qwen2.5-VL 2502.13923: 3800 (1.2T -> 4.1T, window 112 (8x8 패치), full attention 4개 {7,15,23,31}), 3812
- Chameleon 2405.09818: 2144/4784 (512x512 -> 1024 토큰, 코드북 8192, 어휘 65,536 포함, 표 1: 4.4T, 2.1 epoch, 9.2T seen, 7B dropout 0.1 z-loss 1e-5, 2.9T text-only, 1.4B 쌍 1.5T 토큰, 인터리브 400B, QK-norm 없이 약 20% epoch 발산)
- Transfusion 2408.11039: 4897 (lambda=5), 4922-4935 (21.8% FLOPs, 50-60%, 34x, 표 3: 7.72/8.41, 4.28/4.69, 61.5/59.1, 27.2/18.0, 16.8/29.6, 25.5/24.3, 0.5T 토큰), 표 9 (7B+0.27B, 2T, GenEval 0.63, FID 6.78, SDXL 0.55, DALL-E 2 0.52, DeepFloyd 0.61, SD3 0.68, Chameleon 0.39), 64x
- Janus 2410.13848: 5031 (949->1338 +41%, 48.7->59.1 +30%, GenEval 61% vs Show-o 53% SDXL 55% DALL-E 2 52%, FID 8.53/10.10, Table 2 Janus 행 87.0/1338.0/69.4/63.7/77.3/59.1/30.5/34.3), 5014-5023 (1.3B, 4096, SigLIP-Large-Patch16-384, 코드북 16,384, 16배 다운샘플, 2층 MLP, 1.25M ShareGPT4V + 약 1.2M ImageNet-1k, 384x384)
- BAGEL 2505.14683: 5075 (7B active/14B), 5094-5107 (SigLIP2-so400m/14, 최대 980x980, 손실 CE:MSE = 0.25:1, 표 3: 4.9B/2.5T/2.6T/72.7B, 5K/200K/100K/15K step), 5169
- Video-MME 2405.21075: 4709, 4724, 5215 (표 4,5: 81.7/74.3/67.4, 자막 포함 long 77.4, 전체 75.0/81.3, GPT-4o 71.9, 900 videos, 2,700 QA). 254시간만 NOT FOUND
- MMMU 2311.16502: 5215 (11.5K, 6 분야, GPT-4V 55.7, Easy 76.1 / Medium 55.6 / Hard 31.2, 오픈소스 약 34%)
- POPE 2305.10355: 5215-5230 (InstructBLIP F1 89.29/83.45/78.45, F1 표준편차 0.78 vs CHAIR_I 3.22, "near 99%" yes)
- MMStar 2403.20330: 5301 (1,500, 6 core capabilities, 18 axes, 16개 모델, GPT-4V 고해상도 57.1)
- MT-Bench 2306.05685: 5307 (80% 이상 일치)
- Prometheus-Vision 2401.06591: 2433 (15K rubric, Pearson 0.786(사람)/0.639(GPT-4V), METEOR 0.489 vs 0.674, 45개 인스턴스, 9명)
- ARO 2210.01936: 2822 (50,000건 이상), Winoground 2204.03162는 정성 서술이라 수치 없음
- LLaMA-VID 2311.17043: 4456-4478 (320K 토큰 이상, 790K = 558K + 232K, 40K + 625K + 98K, 15K = 9K + 6K, MovieNet 400편 이상, MSVD 69.7 MSRVTT 57.7 ActivityNet 47.4, GQA 64.3, MME 1521.4, POPE 86.0)
- ToMe 2210.09461: 4488 (2x, 2.2x, 0.2-0.3%)
- Prismatic 2402.07865: 3990, 4258 (p=0.00558, 20-25%, p=0.00381)
- RLAIF-V 2405.17220: 4119-4127 (80.7%, 33.7%, 96.7% / 92.3% / 66.7%)
- LLaVA-RLHF 2309.14525: 4112-4116 (94%, 60%, 10K 선호 $3000, 온도 0.7, 5만 + A-OKVQA 12K + yes/no 10K, MMHal-Bench 96쌍 = 8유형 x 12, GPT-4 사람과 94% 일치)

## unchecked (확인하지 않았거나 확인 불가)
- 그림 속에서 읽은 값을 적은 캡션/설명: 그림 3.3-x, 3.4-x, 6.1-4/5(Chameleon Fig 5, 6 곡선 값), 6.2-5, 6.4-3/4(BAGEL Fig 3, 7), 그림 4.2-3(OBELICS Fig 6 곡선 약 0.5-0.58), 그림 3.6-6/7
- MM1 그림 5 수치 (위 NOT FOUND 항목)
- Flamingo "16개 벤치마크", "서론 6개 vs 표 1 캡션 7개", GATED XATTN 파라미터 "본문 1.4B/1.8B" 서술 불일치 주장 (3017, 3041)
- Qwen2-VL 7B config의 query head 28, KV head 4 (666, "논문/문서"로 표기, config 값이라 논문 대상 아님)
- Chat-UniVi 2311.08046, PaliGemma 2407.07726, MLLM-as-a-Judge 2402.04788, Revisiting M-RoPE 2510.23095, OBELICS 2306.16527 본문: 정성 서술 위주라 숫자 대조를 하지 않음(OBELICS, Chat-UniVi는 교재 줄에 대조할 수치가 없음)
- Winoground, LLaMA 2302.13971(RMSNorm, pre-norm, 절대 위치 제거: 정성 서술), MMMU abstract "56%/59%" (GPT-4V/Gemini Ultra), 본문 5593의 "Qwen2-VL 8B vs 7B" 서술
- 교재 자체 계산(일 태그)이 섞인 줄: 1329, 1327-1329, 2080 (10.7분의 1, 8배), 3712 (2208 토큰), 3751 등은 논문 대조 대상이 아님

## 확인하지 못한 논문 / 접근 실패
- 2303.15343 (SigLIP): HTML 없음, PDF 변환 확장 미설치, LaTeX 소스 형식 불가, ar5iv 변환 실패. arXiv abs와 alphaxiv 요약으로 대체 확인 (본문 표 미확인)
- 2403.09611 (MM1): HTML 없음. ar5iv는 열리나 본문이 길어 그림 5 수치를 찾지 못함
- 부가 메모: arXiv MCP의 search_paper_text 섹션 번호가 교재의 논문 절 번호와 한 칸씩 어긋나는 경우가 있다(예: CLIP 교재 "2.4/2.5절"은 도구에서 3.4/3.5). 이는 도구의 번호 매김 문제로 보이며 교재 오류로 판정하지 않았다.
