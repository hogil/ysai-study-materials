# 논문 수치 재대조: 장 04 (04_genception.md)
요약: 확인 대상 38줄 / OK 35 / MISMATCH 0 / NOT FOUND 0 / AMBIGUOUS 1 / unchecked 2

방법: arXiv PDF 전문에서 직접 대조했다. 논문 1 = Wiedemer 외 *Video models are zero-shot learners and reasoners* (2509.20328, v2 PDF), 논문 2 = Wang 외 *Video Generation Models are General-Purpose Vision Learners* (2607.09024), Vision Banana = *Image Generators are Generalist Vision Learners* (2604.20329). 장 04의 `(논문` 줄 131개 중 수치가 있는 줄과 그 줄이 딸린 표를 headline 값 중심으로 모두 확인했다. 나머지는 그림 묘사와 정성 서술이다.

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) |
|---|---|---|---|---|---|
| 04_genception.md:355 | 엣지 pass@k 곡선 끝값의 모델 대응 | best frame Veo 3 0.77 / Nano Banana 0.74 / Veo 2 0.57, last frame Veo 3 0.74 / Nano Banana 0.74 / Veo 2 0.51 | 그림 라벨은 best "0.74, 0.57, 0.77", last "0.74, 0.51, 0.74"로 값만 추출됨. 본문은 "Veo 3 (0.77 pass@10) ... task-specific SOTA (0.90)"로 Veo 3 값만 명시. 어느 값이 어느 모델인지는 그림 범례 순서로 추정 | Fig. 3, Sec 4.1 | 2509.20328 |
| 04_genception.md:689 | 깊이 RGB 큐브 경로의 색별 미터 값 | 검정 0 m, 빨강 0.8 m, 노랑 1.8 m, 초록 3.2~3.8 m, 청록 5.3 m, 파랑 8.7 m, 자주 13~16 m, 흰색 무한대 | 그림 속 라벨이라 텍스트 추출로는 확인하지 못함(unchecked). 같은 절의 식 lambda=-3, c=10/3(Sec 3)은 확인됨 | Fig. 5 | 2604.20329 |
| 04_genception.md:1062 | 사전학습 층 이전 실험 곡선 | 층 0, 8, 16, 24, 32, 40개, x축 0~2,500 step, 0층 곡선 loss 약 0.3 | 그림이라 텍스트로 확인하지 못함(unchecked). "pre-trained layers 이전" 실험(Fig. 9)과 캡션 문구는 확인 | Fig. 9 | 2607.09024 |

참고: 위 표의 첫 행은 값 자체가 틀렸다는 뜻이 아니고 대응 관계를 직접 확인하지 못했다는 뜻이다(집계에서 AMBIGUOUS 1). 나머지 두 행은 unchecked 2이다.

## OK 목록
논문 1 (2509.20328)
- 323: 분석 영상 18,384개, 질적 62개 과제, 정량 7개 과제, 과제당 12샘플 성공률. 본문 "Analyzing 18,384 generated videos across 62 qualitative and 7 quantitative tasks". arXiv 제출 24 Sep 2025(초록 페이지 v1).
- 112, 351, 366: 출력 사양 720p, 16:9, 24 FPS, 8초(Sec 2). 192프레임은 교재 계산.
- 135, 429, 1486: 성공률은 12샘플로 평가(Sec 3), 판정은 저자.
- 355, 367, 603: 엣지 Veo 3 pass@10 0.77, SOTA 0.90, Nano Banana 0.74, Veo 2 0.57(best), last 0.74/0.74/0.51. Veo 3 값과 SOTA는 본문 확정.
- 431, 435: LVIS 쉬운 이미지 50장(1-3개 객체) 분할, Veo 3 mIoU 0.74(초록 배경)/0.66(흰 배경), Nano Banana 0.73. Fig. 4 best frame Veo 2 0.52/0.50, last frame Nano Banana 0.73, Veo 2 0.40/0.41, Veo 3 흰색 0.42, 초록 0.56. 교재 서술과 일치.
- 488, 492: 동물 1~9마리, 54장(개수당 6장), 마지막 프레임 연결 요소로 계수. Veo 3 pass@10 0.93(93%), Veo 2 0.63(Fig. 5).
- 488, 496: 이미지 편집 Emu-edit 30장, 사람 평가자 3명, Veo 3 fidelity 100/precision 60, Veo 2 20/10(Fig. 6).
- 536, 553, 557: 미로 데이터 사각형 크기별 50개(maze-dataset), 불규칙 10개를 뒤집고 돌려 40개. pass@10 5x5 Veo 3 78 / Veo 2 14, 7x7 38/2, 9x9 12/2, irregular Veo 3 75, Nano Banana 0, Gemini T2T 92/72/8, I2T 16/8/0, Nano Banana 74/40/22. Fig. 7 라벨 집합과 본문 서술("5x5에서 78% 대 14%", "Gemini T2T는 작은 미로에서 앞서고 9x9에서 뒤짐", "Nano Banana는 불규칙 미로를 풀지 못함") 일치.
- 565: 대칭 Fig. 8. Shapes Veo 3 best 88 / last 44, Nano Banana 37, Veo 2 best 20 / last 0. Random Veo 3 best 100 / last 72, Nano Banana 28, Veo 2 0.
- 361, 565: 프롬프트 민감도 Table 2(부록 C). shape pass@1 최저 8%(프롬프트 10), 최고 48%(프롬프트 1). random 최저 4%(프롬프트 9), 최고 68%(프롬프트 1).
- 569: 시각 유추 KiVA Fig. 9. Veo 3 Color 95, Resize 67, Reflect 29, Rotate 19. Veo 2 68, 40, 23, 22. 각 변환 50샘플.
- 1240: Epoch AI 추정 LLM 추론 비용 "9x to 900x per year".
- 602, 607, 611: 부록 D 깊이와 법선 실패 사례 서술(Fig. 62, 63 존재).

논문 2 GenCeption (2607.09024)
- 642, 1578: arXiv 제출 10 Jul 2026(초록 페이지). 저자 목록 일치.
- 112, 879: Wan 2.1 기반, 480x832, 81프레임, 24 FPS, 시간 4배 공간 8배 압축, 배치 64, 256 v6e TPU, Adam, 학습률 5e-5, 15,000 step, 첫 250 step 선형 워밍업, 기울기 클리핑과 기울기 드롭핑(Sec 4.1).
- 96, 769: "standard WAN's slow 50-step diffusion"(Sec 4.2).
- 769, 784, 1236: 단일 v6e TPU 81프레임 480x832, 1.3B 5.92초 13.6 FPS(DiT 0.96초, 15.3GB), 14B 10.03초 8.0 FPS(DiT 5.11초, 42.8GB), 텍스트 인코더 10GB, VAE 0.25GB(Sec 4.2).
- 815, 821, 828: 학습 토큰은 프레임마다 하나(81개), MLP로 디코딩, 위치 보간(position interpolation) 사용(Sec 3.3).
- 843: depth 중앙값 정규화 후 d' = clip(alpha log(d+1), 0, 1). 식 일치(alpha 값은 교재도 확인 불가로 적음).
- 877: 공개 합성 TartanAir, Virtual KITTI, MVS Synth는 깊이 주석 추가, TartanAir 카메라 궤적 사용, 참조 분할은 MeViS, Ref-COCO, YouTube-VOS 실제 데이터, 그 외 순수 합성(Table 1 캡션과 Sec 4.1).
- 966: Table 1 모든 인용 값 일치. 법선 Sintel 29.7(Lotus-2 30.3, NormalCrafter 30.7, Marigold 33.5), Hi4D 10.99(Sapiens 12.14, David-Large 15.37). 깊이 Sintel 0.130(D4RT 0.148, VGGT-Omega 0.145, DA3 0.201), KITTI 0.048(VGGT-Omega 0.041, D4RT 0.051, DA3 0.059), ETH3D 0.037(VGGT-Omega 0.016, DA3 0.028), Goliath 0.008(David 0.012, Sapiens 0.033). 카메라 ATE 0.050(VGGT-Omega 0.057, D4RT와 DA3 0.065), RPE-T 0.018(D4RT 0.024, DA3 0.048), RPE-R 0.464(VGGT-Omega 0.407, VGGT 0.428, D4RT 0.126). V.Mat MSE 0.0027(RVM 0.0010, MODNet 0.0054). Ref-DAVIS 76.4(VoCap 75.1, ReferEverything 75.0, SAM3+Gemini 64.5, SAM3 41.3), MeViS 70.0(ReferEverything 60.3, SAM3+Gemini 57.5, SAM3 38.3). EMDB 71.8(GVHMR 72.6, Genmo 73.0, TRAM 74.4).
- 1116, 1122: Generalist-L 29.3, 11.47, 0.156, 0.048, 0.044, 0.011, 0.062, 0.018, 0.485, 0.0010, 0.0008, 75.8, 69.0, EMDB "~". Specialist-S 32.7, 0.167, ATE 0.057 등 일치.
- 990, 1050: Table 2 전 행 일치. V-JEPA-H 0.281/52.2, VideoMAE V2-H 0.175/62.0, VideoMAE V2-G 0.154/66.9, WAN-S 0.122/85.8, WAN-L 0.093/90.7(7.5K 영상 0.9M 프레임). DA3-G 0.096/89.1, D4RT 0.082/91.7, VGGT-Omega 0.067/95.2. 4개 데이터셋 8.08K 영상 1.23M 프레임에서 WAN-S 0.094/90.6, WAN-L 0.071/93.8. KITTI delta1 V-JEPA 47.5, WAN-L 97.1.
- 972, 1176, 1642: 초록과 Fig. 2 캡션 "7x to 500x less training data". D4RT KITTI AbsRel은 Table 1에서 0.051, Table 2에서 0.055로 교재 서술대로 표마다 다름.
- 1176: 논문 "SOTA" 문구, 훈련 셋 미사용 서술(Sec 4.4).

Vision Banana (2604.20329)
- 664, 685: Table 1 일치. RefCOCOg cIoU 73.8(SAM3 Agent 73.4), ReasonSeg gIoU 79.3(77.0), Cityscapes mIoU 69.9(SAM3 65.2), SA-Co/Gold cgF1 47.5(OWLv2 24.6), 미터 깊이 delta1 0.929(Depth Anything 3 0.918), 법선 평균 각도 오차 18.928(Lotus-2 19.642), GenAI-Bench 승률 53.5%(Nano Banana Pro 46.5%), ImgEdit 47.8%(52.2%).
- 693: 깊이 변환 식의 형상 매개변수 lambda = -3, 스케일 c = 10/3("we set the shape parameter to lambda = -3 and the scale parameter to c = 10/3", Sec 3).
- 668: arXiv 제출 22 Apr 2026, 제목 *Image Generators are Generalist Vision Learners*.

## 확인하지 못한 논문 / 접근 실패
- 접근 실패는 없었다. 세 논문 모두 PDF 전문을 받아 확인했다.
- 슬라이드 쪽 수치(SAM 약 1.1B 파라미터, "거의 13배" 등)는 논문이 아니라 슬라이드 근거라 대조하지 않았다.
- 그림 속 값(Fig. 5 깊이 색 경로, Fig. 9 학습 곡선, 논문 그림의 곡선 눈금)은 텍스트로 추출되지 않아 unchecked로 분류했다.
