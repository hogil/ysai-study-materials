# 논문 수치 재대조: 장 03 (03_video_models.md)
요약: 확인 대상 44줄 / OK 42 / MISMATCH 0 / NOT FOUND 0 / AMBIGUOUS 1 / unchecked 1

방법: arXiv PDF 전문에서 수치를 직접 찾아 대조했다(HARIVO 2410.07763, CogVideoX 2408.06072, HunyuanVideo 2412.03603, Wan 2503.20314, LTX-Video 2501.00103, DiT 2212.09748, SVD 2311.15127, ControlNet 2302.05543, Motion Prompting 2412.02700, Wan-Move 2512.08765, UCPE 2512.07237, CameraCtrl 2404.02101, AnimateDiff 2307.04725, Go-with-the-Flow 2501.08331). 장 03의 `(논문` 줄 99개 중 수치가 있는 줄은 위 44줄이다. 나머지는 그림 설명과 정성 서술이다.

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) |
|---|---|---|---|---|---|
| 03_video_models.md:321-331 | HARIVO ablation 표의 변형 기호 | [A] 기준선, [B] +L_TRS&L_DC, [C] +mapping network, [D] +frame-wise tokens, 그 뒤 +MG sampling | 논문 Table 1은 기준선(Baseline, AnimateDiff)에 기호가 없고 [A] +L_TRS & L_DC 1099.33, [B] +Mapping network 1001.41, [C] +Frame-wise tokens 922.67, [D] +MG Sampling (full) 787.87 | Table 1 (Sec 4.2) | 2410.07763 |
| 03_video_models.md:634 | HunyuanVideo Fig. 8의 블록 비율 | Dual-stream 블록 "전체의 1/3", Single-stream "2/3N" | 그림 안의 라벨이라 텍스트로 확인하지 못함(unchecked). 같은 쪽 Table 2에서는 dual 20 + single 40으로 1:2 비율이 되어 교재 서술과 모순되지 않음 | Fig. 8, Table 2 | 2412.03603 |

첫 행은 FVD 값 1934.72, 1099.33, 1001.41, 922.67, 787.87이 모두 일치하고 기호 이름만 한 칸씩 다르다. 시험에서 "[B]가 무엇인가"를 묻는다면 교재 표기와 논문 표기가 다르므로 주의가 필요하다.

## OK 목록
HARIVO 2410.07763
- 134, 321: 학습 파라미터 HARIVO 0.45B / AnimateDiff 0.43B / Video LDM 4.2B / Make-A-Video 9.7B (Table 2). FVD 787.87 / 1934.72 / 550.61 / 367.23, CLIPSIM 0.2948 / 0.2785 / 0.2929 / 0.3049 모두 일치. Table 1 FVD 5개 값 일치.
- 152, 313: Stable Diffusion v1.5, WebVid-10M, 4초 6fps = 24프레임, 512x512, M=77, D=768, K=3 (Sec 4, 3.x).
- 198: Jarque-Bera 통과율 상관 노이즈(PYoCo) 63.01%, 무작위 가우시안 94.42% (Table A1, 각 10,000샘플, p>0.05).
- 233, 287: lambda_TRS = lambda_reg = lambda_DC = 0.1, tau = 0.1.
- 333: alpha = 40 최적, alpha = 150은 over-smooth (Fig. 6).
- 321: 사용자 연구 50명, 5K 이상 표, 34개 영상(13+13+8) (Table 3, Sec 4.3). VideoLDM 대비 Natural motion 68.01% 대 31.98%(1347행 이하 서술).

CogVideoX 2408.06072
- 484, 545: 3D causal VAE 8x8x4, Table 1 전 값 일치. Baseline(8x8x1, 채널 4) PSNR 28.4, flickering 93.2. A/B/C 채널 8/16/32 flickering 87.6/86.3/87.7, PSNR 27.2/28.7/30.5. D(8x8x8, 32) PSNR 29, E(16x16x8, 128) 27.9. "variant B로 사전학습", 16x16x8은 수렴이 극도로 어렵다는 문장 일치.
- 584: 3D-RoPE 채널 배분 3/8, 3/8, 2/8 (좌표 x, y, t 순).
- 683: 약 35M 단일 샷 클립(평균 6초) + 이미지 2B, 20,000개 영상 라벨링으로 Video-LLaMA 기반 필터 6개, CogVLM + CogVLM2-Caption 사용.
- 721: 2B와 5B 공개, 10초, 16fps, 768x1360, "first commercial-grade open-source video generation models" (초록, 서론).

HunyuanVideo 2412.03603
- 484, 545, 634: 13B 파라미터, causal 3D VAE 4x8x8, 채널 16, Table 2 dual-stream 20 / single-stream 40, model dim 3072, FFN 12288, heads 24, head dim 128, (dt, dh, dw) = (16, 56, 56). VAE PSNR(ImageNet 256x256) Ours 33.14, CogVideoX-1.5 31.73, Cosmos 30.07, OpenSora-1.2 28.11 (Table 1).
- 810: Hunyuan-Large를 prompt rewrite 모델로 사용.
- 835: 참조 이미지 3D VAE 인코딩 z_ref in R^{1xcxhxw}, c = 16, 채널 방향 concat으로 2c (Sec 6).
- 484, 683: 학습 데이터 5개 그룹, JSON 구조 캡션.

Wan 2503.20314
- 484, 532: Wan-VAE 4x8x8, 127M 파라미터, 1 + T/4 chunk 구조와 feature cache, GroupNorm을 RMSNorm으로 교체, 학습 3단계(2D VAE, 3D inflate는 128x128 5프레임, 고품질 + GAN loss).
- 574: 패치 커널 (1,2,2), L = (1+T/4) x H/16 x W/16.
- 584: 시간 임베딩 MLP를 모든 블록이 공유하고 블록마다 bias만 따로 학습, 파라미터 약 25% 감소. 6개 변조 파라미터. 텍스트는 umT5 cross-attention.
- 684: 4단계 정제, 100개 클러스터, 사람 점수 1-5, 모션 6등급, 길이 4초 초과 조건, 합성 이미지 10% 미만 오염도 성능 저하.
- 724, 1336, 1347: 1.3B/14B. Wan-Bench 가중 점수 Wan 14B 0.724, Sora 0.700, HunyuanVideo 0.673, Mochi 0.639, Wan 1.3B 0.689. 교재 표의 다섯 차원(Large Motion, Physical Plausibility, Smoothness, Camera Control, Spatial Position) 모든 값이 Table 2와 일치. 차원 수 14개 일치. VBench 총점 86.22%, 시각 품질 86.67%, 의미 일관성 84.44%, 16차원.

LTX-Video 2501.00103
- 484, 545, 723: 압축 1:192, 시공간 다운스케일 32x32x8, 5초 24fps 768x512, H100에서 약 2초(121프레임, 20 diffusion steps).

DiT 2212.09748
- 586: DiT-XL/2 ImageNet 256 FID 2.27, adaLN-Zero가 가장 좋음.
- 574, 625: p를 절반으로 하면 토큰 4배, 연산 최소 4배("at least quadruple total Gflops"). in-context는 t와 c를 추가 토큰 2개로 붙임. cross-attention은 약 15% 오버헤드("roughly a 15% overhead").

SVD 2311.15127
- 675, 679, 682: 비디오당 클립 수 2.65에서 11.09(약 4배). LVD 577M 클립(212.09년) 대 LVD-F 152M(50.64년). WebVid-10M 10.7M, InternVid 234M. 컷 검출 3가지 FPS 수준 cascade, CoCa / V-BLIP / LLM 요약 캡션, 2fps 광학 흐름. 26%와 24% 비율은 152/577, 50.64/212.09로 계산 일치.

ControlNet 2302.05543
- 903, 913: zero convolution은 weight와 bias를 0으로 초기화한 1x1 convolution, "sudden convergence phenomenon" 보고.

Motion Prompting 2412.02700
- 967: 기반 Lumiere(5초, 16fps), 내부 데이터 2.2M 비디오, 128x128 리사이즈, 영상당 16,384 트랙.
- 1019: sudden convergence 관찰 확인.
- 1023: DAVIS Table 1, N=512 Ours PSNR 18.968, SSIM 0.583, LPIPS 0.229, FVD 688.7, EPE 4.055. DragAnything 15.055 / FVD 1379.8 / EPE 10.948, Image Conductor 11.902 / 1966.3 / 30.734. N=1에서 Ours EPE 14.619, DragAnything 9.135. 모두 일치. "각 방법이 서로 다른 기반 모델에서 학습" 문구 일치.

Wan-Move 2512.08765
- 1112: Wan-I2V-14B, 사람 1,000개 샘플 라벨링, 2M 720p 영상, Panda70M 0.56M / Pixabay 0.42M / Pexels 0.25M / YouTube 0.75M (Table 10), Qwen2.5-VL 캡션, CoTracker 32x32 격자, 5% 확률로 궤적 없음, 95%에서 1~200개 균등 샘플.
- 1114, 1353: MoveBench 1,018개 영상, 81프레임, 54개 카테고리. Table 1 Wan-Move FID 12.2, FVD 83.5, PSNR 17.8, SSIM 0.64, EPE 2.6. ImageConductor 34.5/424.0/EPE 15.6, LeviTor 18.1/98.8/3.4, Tora 22.5/100.4/3.3, MagicMotion 17.5/96.7/3.2. Kling 1.5 Pro Motion Brush에 필적, 5초 480p(832x480). 일치.

UCPE 2512.07237 / CameraCtrl 2404.02101
- 1164: UCPE는 Relative Ray Encoding + Absolute Orientation Encoding(pitch, roll), 가벼운 spatial attention adapter, 학습 파라미터 1% 미만("adding less than 1% trainable parameters"). CameraCtrl은 plug-and-play 카메라 포즈 모듈, AnimateDiff와 SVD 사용, RealEstate10K가 좋은 균형.

AnimateDiff 2307.04725 / Go-with-the-Flow 2501.08331
- 152: AnimateDiff는 Stable Diffusion V1.5, WebVid-10M으로 motion module 학습.
- 1191: Go-with-the-Flow는 optical flow 기반 warped noise, 공간 가우시안 유지, 실시간(초록 및 제목의 "Real-Time Warped Noise").

참고문헌 번호(1658-1675줄): 장에 적힌 arXiv 번호와 PDF 첫 쪽 제목이 모두 일치. HARIVO 2410.07763, CogVideoX 2408.06072, Wan 2503.20314, HunyuanVideo 2412.03603, LTX 2501.00103, DiT 2212.09748, Video Diffusion Models 2204.03458(arXiv 초록 페이지 제목 확인), Align your Latents 2304.08818, SVD 2311.15127, AnimateDiff 2307.04725, ControlNet 2302.05543, Motion Prompting 2412.02700, Wan-Move 2512.08765, CameraCtrl 2404.02101, UCPE 2512.07237, Go-with-the-Flow 2501.08331.

## 확인하지 못한 논문 / 접근 실패
- Mochi, Wan 2.2, Cosmos 3, Helios, LTX-2, Veo 3, Sora 계열 등은 교재가 "확인 불가"로 적었고 대조하지 않았다.
- Align your Latents(2304.08818), Video Diffusion Models(2204.03458)는 교재에 수치 주장이 없어 대조 생략(번호와 제목만 확인).
- HunyuanVideo Fig. 8의 블록 비율 라벨은 그림 속 텍스트라 확인하지 못했다.
