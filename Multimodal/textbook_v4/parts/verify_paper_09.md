# 논문 수치 재대조: 장 09
요약: 확인 대상 46줄 / OK 44 / MISMATCH 0 / NOT FOUND 0 / AMBIGUOUS 0 / unchecked 2
(대상 논문은 Syncphony 2509.21893 v1, JAM-Flow 2506.23552 v2, Pyramid Flow 2410.05954, AVSyncD 2403.05659이다. arXiv HTML 전문에서 대조했다. 이 장은 `(논문` 줄이 201개이나 절/그림 번호만 든 줄, 정성 서술, 필자 계산 줄은 제외하고 수치 주장 줄만 셌다. 표 1, 3, 4, 9, 10, 11과 JAM-Flow 표 전체의 값을 줄 단위로 대조했다.)

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
없음. 교재가 스스로 짚은 모순 두 가지는 논문에서 실제로 확인되었다.
- 허용 오차 δ: Syncphony 부록 C.1은 "fixed at 5 milliseconds", 부록 C.2.1은 "fixed 0.05s tolerance window"라 서로 다르다(교재 1340줄 지적이 맞다).
- RoPE: Syncphony D.1.1은 backbone이 시간, 높이, 너비 3D RoPE를 쓴다고 쓰고(원문 "across time, height, and width"), Pyramid Flow는 시간 축만 1D RoPE라고 쓴다(교재 448줄 지적이 맞다).

## OK 목록
Syncphony (2509.21893):
- 22 오디오 16 kHz. 
- 283, 1515 AVSyncD는 T2I 기반이라 6 fps, 256x256에서 깜빡임과 채도 아티팩트(Syncphony 서론, AVSyncD 논문의 6 fps, 256x256 샘플링도 확인).
- 354, 532 AVSync15 학습 영상 1,350개(테스트 150개), AnimateDiff 변형은 과적합.
- 411 Pyramid Flow 24블록 중 0-7을 건너뛰면 외형이 깨지고 8-23을 건너뛰면 움직임만 영향(App. D.1.2), 학습은 뒤쪽 16블록(8-23).
- 415, 506 Audio RoPE 없음 CycleSync 14.41, 있음 15.31(Table 11).
- 416, 1194 Pyramid Flow (fine-tuned) CycleSync 12.34, 전체 모델(ASG 없음) 15.31, ASG w=2 16.48(Table 1, 3, 4).
- 467 오디오 윈도우 Delta = 1.
- 524 RTX 3090 4장, 총 배치 32, 33,000 step에 34시간, 추론 denoising 30 step, 5초 영상에 최소 16 GB(App. I.2).
- 739 Table 3: Motion-aware Loss 없음 FID 8.4, FVD 305.9, CycleSync 15.18 / 전체(ASG 없음) FID 8.5, FVD 299.1, CycleSync 15.31.
- 831, 835 w=4에서 FVD 298.3(w=2의 293.1보다 상승), CycleSync 16.26. 
- 854 CFG 세기 첫 latent 7.0, 나머지 4.0.
- 871 5초 영상 추론: 오디오 가이던스 2분 53초, 없음 2분 1초, 오디오 층 없음 1분 43초.
- 879 Table 4: off-sync 모델 FID 8.5, FVD 294.6, CycleSync 12.34.
- 1412 CycleSync 사용자 연구 9명, 20개 영상, 1-5점(App. C.3).
- 1457, 1496 AVSyncD FID 9.2, FVD 491.5, IA 35.23, IT 30.18, CycleSync 16.38, 사용자 연구 30/18/78. Ours 270/282/222. 150개 테스트 영상을 30개씩 5묶음, 묶음당 2명(총 10명).
- 1519 Table 9와 Table 10(AVSync15, TheGreatestHits)의 AV-Align, AlignSync, RelSync, CycleSync 값 전체(Pyramid Flow, fine-tuned, AVSyncD, w=0/2/4, Groundtruth).
- 1540, 1610 선호율 동기화 74%, 화질 90%, 프레임 일관성 94%.
- 1554 Wan은 참고문헌과 서론의 T2V 모델 목록에만 나온다는 교재 서술이 맞다. Wan 2.2 S2V 정량 결과는 본문에 없다.
- 1340 δ 5 ms vs 0.05 s 불일치(위 참고).
- 78 Pyramid Flow 3D VAE 시간, 공간 각 8배 압축(8x8x8, Pyramid Flow 논문), 446 첫 프레임이 이미지 조건처럼 작동(Pyramid Flow Sec 3).

JAM-Flow (2506.23552):
- 45 100차원 mel, FFT 1024, hop 256, window 1024, 24 kHz, 모션 25 FPS(supp. A.1).
- 1748, 1816, 1834 두 DiT 모두 22층, 은닉 1024, 16 헤드 x 64, 합쳐 약 500M(joint), 22층 중 11층(Half)만 joint.
- 1849, 1853 Table 4: 22(Full) FID 5.759, LSE-C 4.81, LSE-D 8.40, WER 6.88%, SIM-o 0.62 / 11(Half) 5.735, 4.64, 9.07, 7.25%, 0.62 / Half + Audio-DiT 학습 5.748, 6.44, 7.99, 7.93%, 0.61 / Half + 마스크 5.747, 5.76, 8.22, 6.76%, 0.63 / Half + 마스크 + Audio-DiT 학습 FID 5.662, LSE-C 6.45, LSE-D 7.73, WER 7.28%, SIM-o 0.64(굵은 행). 
- 2005, 2184, 1801 조건 dropout 오디오 0.1, 모션 0.1, 텍스트 0.2, e^rest 0.8.
- 2041, 2046 keypoint 21개 x 3, 입 조절은 약 4개 keypoint.
- 2061, 2115 HDTF 20초 영상 RTX A6000에서 45초. Table 1: GT LSE-C 8.70/LSE-D 6.597, SadTalker 22.340/203.860/7.885/7.545/2.5분, Hallo3 20.359/160.838/7.252/8.106/30분(H100), Ours I2V 17.571/192.30/7.324/7.777, Ours V2V 11.633/25.07/8.086/7.181.
- 2126, 2137 사용자 연구: CelebV-Dub에서 VoiceCraft-Dub 대비 62.6% 선호. Table 3: VoiceCraft-Dub LSE-C 6.05, WER 7.01%, spkSIM 0.333 / Ours LSE-C 3.43, LSE-D 10.56, WER 6.39%, spkSIM 0.410.
- 2136 TTS(Table 2): F5-TTS WER 2.42%, MegaTTS 3 2.31%, Ours 4.91%, SIM-o 0.64. Audio-DiT를 얼리면 WER 3.38%.
- 2142 CelebV-Dub 테스트 213개 점검: 약 20%(45/213) 틀린 단어, 30%(72/213) 마지막 단어 누락.
- 2137(표) HDTF 사용자 연구 26명, 평균 순위 SadTalker 5.04, AniPortrait 5.51, Hallo 3.02, Hallo3 3.85, Ours I2V 2.28, V2V 1.29.
- 2228, 2298 backbone 정리(Syncphony: Pyramid Flow 앞 블록 freeze, 뒤 16블록 학습 / JAM-Flow: Motion-DiT는 keypoint로 사전학습, Audio-DiT는 F5-TTS 초기화).
- 2427 JAM-Flow 20초 영상 생성 45초.
- 1997 두 단계 학습: Stage 1 각 모달리티 따로, Stage 2 joint attention으로 연결. 데이터는 CelebV-Dub.

## 확인하지 못한 논문 / 접근 실패
- 접근 실패 없음. 이 장이 서지로만 인용하는 논문(SD3 2403.03206, RoFormer 2104.09864, F5-TTS 2410.06885 등)은 `(논문)` 수치 줄이 없어 열지 않았다.
- unchecked: 09_audio_video.md:1288(CycleSync가 0.1초 지연에서 급락한 뒤 완만히 오른다는 그림 모양 서술, 그림 속 곡선이라 텍스트로 확인 불가), 09_audio_video.md:1370(CycleSync 한계 서술 C.5, 수치 없는 정성 서술이라 대조하지 않음).
- 원본 그림 속 값은 확인하지 않았다. 표로 수록된 값만 대조했다.
