# 논문 수치 재대조: 장 02 (02_flowmatching.md)
요약: 확인 대상 29줄 / OK 27 / MISMATCH 0 / NOT FOUND 0 / AMBIGUOUS 0 / unchecked 2

방법: arXiv PDF 전문(Lipman 2210.02747, Liu 2209.03003, Kim 2510.25229, FLUX.1 Kontext 2506.15742)에서 수치를 직접 대조했다. 장 02의 `(논문` 줄 89개 중 수치가 있는 줄은 위 29줄이다. 나머지는 증명과 정성 서술이다.

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
없음. 아래 두 줄은 그림 속 값이라 텍스트로 확인하지 못해 unchecked로 분류했다.
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) |
|---|---|---|---|---|---|
| 02_flowmatching.md:713 | Fig. 1의 열 구성 | N = 1, 2, 5, 10, 1000 및 Distilled (N=1), 네 줄 일곱 열 | 캡션은 "Euler method with step size 1/N for N steps", "1-rectified flow ... good results with a very small number (e.g., >=2) of steps", "2-rectified flow ... even with one discretization step"까지만 텍스트로 확인. 열 라벨 값은 그림 안에 있어 확인 못함 | Fig. 1 | 2209.03003 |
| 02_flowmatching.md:1307 | Fig. 3(d) straightness와 transport cost 곡선 모양 | straightness 약 1에서 step 1에 거의 0, transport cost 완만 감소 | 캡션 (a)-(c)는 확인. (d) 곡선의 모양은 그림이라 확인 못함. 교재도 눈금값을 "확인 불가"로 적음 | Fig. 3 | 2209.03003 |

## OK 목록
Lipman 2210.02747
- 454: FM-OT가 같은 오차에 이르는 데 확산 NFE의 약 60%. 논문 "requiring roughly only 60% of the NFEs" (Sec 6.2, Fig. 7).
- 456: Table 1. CIFAR-10 DDPM 7.48/274, FM-OT 6.35/142. ImageNet 32 DDPM 6.99/262, FM-OT 5.02/122. ImageNet 64 DDPM 17.36/264, FM-OT 14.45/138. 모두 일치. 학습량 서술은 "500k iterations with batch size 1.5k, i.e., 33% less image throughput" (Sec 6.1).
- 778: Table 1 전체 행 일치. DDPM 3.12/7.48/274, Score Matching 3.16/19.94/242, ScoreFlow 3.09/20.78/428, FM w/ Diffusion 3.10/8.06/183, FM w/ OT 2.99/6.35/142.
- 922: Table 2. FM w/ OT FID 3.4 / IS 200.8 / PSNR 24.7 / SSIM 0.747, SR3 5.2/180.1/26.4/0.762, Regression 15.2/121.1/27.9/0.801, Reference 1.9/240.8. 모두 일치.

Liu 2209.03003
- 707: Fig. 1 캡션 "step size 1/N for N steps".
- 1295, 1323, 1309: Theorem 3.3(marginal preserving), 3.5(convex cost), 3.7(straightening) 번호와 "Reflow, straightening, fast simulation. As shown in Figure 3 ..." 인용문 일치.

FLUX.1 Kontext 2506.15742
- 1008: 샘플링에 보통 "50-250 guided network evaluations", 채도 과다 샘플 지적 일치(Sec 1).
- 1391, 1451: latent 채널 16개, double stream 뒤 38개 single stream 블록. 일치(Sec 2).
- 1393: [pro]는 LADD, [dev]는 12B diffusion transformer에 guidance distillation. 일치(Sec 3). Kim 논문 인용 "Flux, SD3, AuraFlow ... about 30 NFEs"도 Kim 2510.25229 서론에서 확인.
- 1409: 컨텍스트 토큰에 상수 오프셋(가상 시간 스텝), 채널 방향 연결은 초기 실험에서 더 나빴다. 일치. 타깃 토큰의 (0,h,w) 표기는 본문 문장으로는 직접 보지 못했으나 식 (2) 맥락과 모순되지 않음.
- 1425: logit-normal shift 스케줄 일치(Sec 3, Appendix A.2).

Kim 2510.25229 (Balanced Conic Rectified Flow)
- 1255: Table 1. Euler 1-step FID 1-RF 378(6.18), 2-RF 12.21(4.85), 3-RF 8.15(5.21). RK45 1-RF 2.58 (NFE 127), 2-RF 3.36 (110), 3-RF 3.96 (104). 모두 일치.
- 1823: SciPy RK45 적응형 5(4)차, CIFAR-10 NFE 127/110/104(Ours 104). 일치.
- 1527, 1531: 섭동 eps = 0.05. Fig. 2(b) 값 0.02334, 0.03348, 0.01014(교재 약 0.0233, 0.0335, 0.0101). 일치.
- 1671: zeta in (0, 0.5], 실제와 가짜 각 10,000장. 일치(Sec 3.5).
- 1675: Fig. 5(a) 한 conic 단계 축 0~40000 step, Fig. 5(b) 총 220K step 가정. 일치.
- 1713: 2-RF 1-step FID 12.21에서 5.98, IS 8.08에서 8.79, 가짜 쌍 300K(원래 4M), 초록 "7.2%", 3-RF 8.15에서 5.48, RK45 2-RF 3.36에서 3.24, NFE 110에서 104, +Distill 4.85에서 4.16, RF++ 4.43에서 4.22. 일치(Table 1, Sec 4.1).
- 1715-1724: Table 2 전 행 일치. Original 12.21/8.08/0.002837/0.295078/0.033668/0.024106, Ours 5.98/8.79/0.002295/0.253334/0.019404/0.023139, Fixed Real Pair 6.69/8.59/0.002313/0.242444/0.020227/0.020607, No Slerp 6.60/8.57/0.002322/0.240884/0.023380/0.020154.
- 1790, 1794: 표 2 기준 곡률 0.002837에서 0.002295, IVD 0.295078에서 0.253334 일치. 그림 5(c)의 곡선 읽기값(약 0.0030, 0.34, 0.26)은 눈금 근사라 대조하지 않았다. 가로축 단위 "Training steps (10^4)", 0~60 확인.
- 1800, 1804: LSUN-Bedroom Fig. 8 표. 1-step FID 139.98/26.54, RK 24.76/24.14, Precision/Recall 0.0290/0.4822, 0.0220/0.2274, RK 0.4525/0.4703, 0.2386/0.2388, IVD 1.1790/0.9103, L_recon 0.0822/0.1147 대 0.0487/0.0405, L_p-recon 0.0820/0.1146 대 0.0486/0.0407, Delta 0.0325/0.0326 대 0.0083/0.0079. 일치.
- 1825: LSUN 가짜 쌍 6만 + 실제 5천(원래 12만), 600,000 step, batch 16. 일치(Sec 4.6, App. J).
- 1827: ImageNet 64 70만 step, batch 256, 원래 가짜 쌍 100만, 제안 가짜 60만 + 실제 6만. FID(RK-45/Euler 1) 23.1/369.8, 31.2/39.7, 28.2/37.8. Precision/Recall 0.4717/0.5264, 0.4432/0.6032. 일치(Table 4, 5).
- 1472: 제목 Balanced Conic Rectified Flow, NeurIPS 2025 (첫 쪽 "39th Conference on Neural Information Processing Systems (NeurIPS 2025)").

참고문헌 번호(2180-2189줄)
- Lipman 2210.02747, Liu 2209.03003, Albergo 2209.15571, Flow Matching Guide 2412.06264, Kim 2510.25229, Kontext 2506.15742, DDPM 2006.11239, Song 2011.13456. 제목과 번호 일치(arXiv 초록 페이지 또는 PDF 첫 쪽).

## 확인하지 못한 논문 / 접근 실패
없음. FLUX 정식 논문은 교재도 "미확인"으로 적었고 대조 대상이 아니다.
