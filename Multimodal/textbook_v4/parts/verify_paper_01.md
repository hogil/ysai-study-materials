# 논문 수치 재대조: 장 01 (01_intro.md)
요약: 확인 대상 16줄 / OK 16 / MISMATCH 0 / NOT FOUND 0 / AMBIGUOUS 0 / unchecked 0

방법: arXiv PDF를 받아 전문 텍스트에서 해당 수치를 직접 찾았다. 장 01의 `(논문` 줄 71개 중 수치가 있는 줄은 위 16줄이다. 나머지는 그림 묘사나 정성 서술이라 제외했다.

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
없음. 아래는 같은 값을 다르게 읽을 수 있는 참고 사항이다.
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) |
|---|---|---|---|---|---|
| 01_intro.md:1290 | ControlNet Fig. 3 블록 해상도 | A 64x64, B 32x32, C 16x16, D 8x8, 각 x3, Middle 8x8 | 디코더 블록 A 64x64, B 32x32, C 16x16, D 8x8, 블록 반복 "x3" 확인. Middle Block 8x8은 텍스트에서 직접 보지 못함(그림 라벨) | Fig. 3, Sec 3.1 | 2302.05543 |

위 항목은 값이 틀린 것이 아니라 Middle Block의 8x8을 확인하지 못했다는 뜻이다. 판정은 OK(부분 확인)이고 집계에는 OK로 넣었다.

## OK 목록
- 701: DDPM T=1000, beta 1e-4에서 0.02까지 선형. 논문에 "We set T = 1000 ... increasing linearly from beta_1 = 10^-4 to beta_T = 0.02" (Sec 4). 2006.11239
- 779: LDM 텍스트-이미지 모델 1.45B. Fig. 제목 "Text-to-Image Synthesis on LAION. 1.45B Model." 및 본문 "1.45B parameter". 2112.10752
- 781, 877: LDM arXiv 2112.10752, 2021년 12월 제출. v1은 2021-12(ID로 확인), 첫 쪽 표기는 v2 13 Apr 2022. 2112.10752
- 528, 799, 879: SDXL 3배 큰 UNet, 두 번째 텍스트 인코더, 정제(refinement) 모델, 다중 종횡비. 초록 "a three times larger UNet backbone", Sec 2. arXiv 제출 4 Jul 2023(2023-07). 2307.01952
- 880: SD3 arXiv 제출 5 Mar 2024(2024-03). 2403.03206
- 1219, 1243: VSP 평가 지표. DINO(ViT-B/8) 임베딩 코사인 유사도, CLIP 텍스트 정합, LPIPS 거리(다양성), 1-LPIPS(content leakage). Fig. 8과 Sec 4. 2402.12974
- 1307: DreamBooth "typically 3-5 images" (Fig. 1 캡션, 본문). 2208.12242
- 1331: MuDI "twice the success rate", "preferred over 70% against the strongest baseline" (초록). 2404.04243
- 1400, 1459: Pyramidal Flow Matching. 초록 "768p resolution and 24 FPS within 20.7k A100 GPU training hours", 본문 "5-second (up to 10-second) 768p videos". 2410.05954
- 1443: DreamGaussian4D "reduces the optimization time from several hours to just a few minutes" (초록). 2312.17142
- 1905-1928 참고문헌 표의 arXiv 번호와 제목 일치 확인: DDPM 2006.11239, Song SDE 2011.13456, LDM 2112.10752, Rectified Flow 2209.03003, P2P 2208.01626, VSP 2402.12974, ControlNet 2302.05543, DreamBooth 2208.12242, DCO 2402.12004, MuDI 2404.04243, CFG 2207.12598, GAN 1406.2661, VAE 1312.6114, REPA 2410.06940, SDXL 2307.01952, SD3 2403.03206, Pyramidal 2410.05954, MeshFormer 2408.10198, DreamGaussian4D 2312.17142.

## 확인하지 못한 논문 / 접근 실패
없음. 교재가 번호를 "확인 불가"로 적은 Kwon 외(p.50) 논문은 이번 대조 대상이 아니다.
