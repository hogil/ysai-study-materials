# 논문 수치 재대조: 장 05
요약: 확인 대상 35줄 / OK 31 / MISMATCH 0 / NOT FOUND 1 / AMBIGUOUS 2 / unchecked 1
(수치가 든 `(논문` 줄이 약 60줄이나, 절 번호나 그림 번호만 든 줄과 정성 서술 줄은 제외했다. 헤드라인 수치는 모두 대조했다. 논문 본문은 arXiv HTML 판으로 읽었다.)

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) | 판정 |
|---|---|---|---|---|---|---|
| 05_world_models.md:265 | 행동 벡터 차원 도식 | 단일 팔 10D, 양팔 20D, 휴머노이드 29D, 1인칭 사람 57D | 본문과 Fig. 3 캡션에는 "3D translation and 6D rotation", 그리퍼 open/close, 손가락 위치만 있고 10/20/29/57D 숫자는 텍스트에 없다. 숫자가 그림 이미지에만 있을 수 있어 확인 못 했다. 6D 회전과 3D 이동이라는 구성(9D)은 확인했다 | Sec 2.1.3 Fig. 3 | 2606.02800 | NOT FOUND (그림 속 숫자, 텍스트 검색 불가) |
| 05_world_models.md:257 | Genie는 11B 파라미터 | 11B | 초록과 서론은 "11B parameters"라고 쓴다. 본문 Sec 3.x는 dynamics model + tokenizer + action model 합계를 "10.7B parameters"로 적는다 | Abstract, Sec 3 (final model) | 2402.15391 | AMBIGUOUS (반올림, 11B는 논문 표기와 일치) |
| 05_world_models.md:805 | 한 시퀀스 최대 74,000토큰, 이 영상은 그중 약 11% | 74,000, 11% | 74,000 토큰은 일치("fixed budget of 74,000 tokens per sequence", Sec 4.2.1). 11%는 필자 계산이라 논문에 없다 | Sec 4.2.1 | 2606.02800 | AMBIGUOUS (앞 수치 OK, 11%는 필자 계산) |

## OK 목록
- 24 Cosmos 3: v* = ε - x0, noise level σ (Sec 3, 식). 2606.02800
- 194 Cosmos 3 Reasoner = prompt upsampler, Sec 6.3.2 확인. 2606.02800
- 237, 241 GameNGen: SD v1.4, context 64 프레임/64 액션, 320x240, 단일 TPU-v5 20 FPS, PSNR 29.4(JPEG 품질 20-30), 사람 구분 정답률 58%/60%(1.6초/3.2초 클립), 5-10분 뒤 50%, 4스텝 vs 20스텝 차이 없음(Sec 3.3.2, Table 1), 약 3초 기억. 2408.14837
- 359 GameNGen: denoiser 1스텝과 autoencoder 각 10 ms, 4스텝이면 50 ms, 20 FPS. 2408.14837
- 511 GameNGen: 잡음 증강이 없으면 10-20프레임 뒤 품질 급락. 2408.14837 (Fig. 캡션)
- 1045 GameNGen: 약 3초 history. 2408.14837
- 247, 251 DIAMOND: Atari 100k 평균 HNS 1.46(IQM 0.64), CS:GO 영상으로 학습, 100k actions는 약 2시간 분량. 2405.12399
- 257 Genie: 잠재 행동 |A|=8(Sec 2.1), 무라벨 인터넷 영상. 2402.15391
- 347, 529 CausVid/Self Forcing 요약: 50스텝을 4스텝으로 증류, 단일 GPU 9.4 FPS(CausVid 초록). 2412.07772
- 607 PhyWorldBench arXiv 2025년 7월(id 2507). 2507.13428
- 629 Physics-IQ: 3초 영상(또는 이미지 한 장) 조건, 이어지는 5초 예측. 2501.09038
- 799 Cosmos 3: 생성용 VAE는 Wan2.2-TI2V-5B의 것(Sec 2.1.1). 2606.02800
- 831 Cosmos 3: 16B = dense 8B 기반(Sec 2.5). 2606.02800
- 843 Cosmos 3: AR과 diffusion 사이 고정 temporal gap 15000(Sec 2.4.1). 2606.02800
- 860 Cosmos 3: text-dropout 10%(across all modalities). 2606.02800
- 872 Cosmos 3 policy 모드: 4 denoising steps, shift 5, guidance scale 3, video-latent decoding 생략. 2606.02800
- 885, 913 Cosmos 3 forward dynamics: action chunk 크기 16, 이어지는 16프레임 예측, PSNR Ctrl-World 22.99 / 사전학습 체크포인트 후훈련 23.24 / Nano 25.52 / Super 26.04 dB(Sec 6.2.5). 2606.02800
- 913 UniGenBench 91.36(Cosmos3-Super-Text2Image). 2606.02800
- 921 텍스트-이미지 2단계 SFT: 20k step + 2k step(Sec 4.2.3). 2606.02800
- 933 RoboLab, RoboArena, MolmoSpaces 1위(Sec 6.2.5). 2606.02800
- 952 OpenMDW-1.1 라이선스. 2606.02800
- 994 mid-training 영상 74.7M 클립(7,470만). 2606.02800
- 1080, 1088 PERSIST: 48^3 복셀 격자, 카메라 pos 3 + 6D rot + fov 1 = 10차원, z = l x (m+1). 2603.03482
- 1098, 1112 PERSIST: 200스텝 무렵 복구 불가 아티팩트, FVD Oasis 409(200)/687(400)/875(600), PERSIST 129/141/148, 사용자 연구 28명 800건 이상(Table 1, Sec 6). 2603.03482
- 1126 PERSIST: 고정 10% 랜덤 노이즈 증강, Diffusion Forcing 학습. 2603.03482
- 1197 UniState: α = 0.25 기본값(식 3, Sec 3.2). 2610.25414
- 1199 UniState: Cosmos3-Nano I2V, 81프레임, 832x480, 16 fps. 2610.25414

## 확인하지 못한 논문 / 접근 실패
- 2611.06627(Interactive World Simulation with Cosmos, line 885): HTML 본문이 없고 PDF 변환 도구가 없어 본문을 못 읽었다. abs 페이지로 존재와 제목만 확인했다. 교재에 `(논문)` 숫자 주장이 없어 영향 없음.
- 05_world_models.md:505 ("20-30스텝 뒤부터 화질이 빠르게 무너진다", `(논문 설명)`): 어느 논문인지 줄 안에서 특정되지 않아 unchecked.
- HARIVO(2410.07763)의 줄 164, 166은 수치가 없는 정성 서술이라 대조하지 않았다.
