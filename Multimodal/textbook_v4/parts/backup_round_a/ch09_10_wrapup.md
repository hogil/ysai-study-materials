
## 10. 두 논문 비교

### 10.1 비교의 관점

두 논문은 같은 연구실의 작업이고 둘 다 "오디오와 영상이 같은 시간축을 공유한다"는 사실을 쓰지만 **문제 설정이 다르다**. Syncphony는 오디오를 **입력**으로 받아 일반 소리(개 짖음, 볼링, 타격 등)에 맞는 영상을 만든다. JAM-Flow는 **음성과 얼굴 모션**을 한 모델이 함께 만든다. 아래에서는 각 설계를 (조건이 흐르는 방향, 시간 정렬 장치, 학습, 추론, 평가)의 틀로 비교하고, 마지막으로 "무엇을 강조하고 무엇을 희생했는가"를 한 표에 모은다.

<<V3 1559-1586>>

### 10.5 설계 선택의 의미를 한 표로

| 질문 | Syncphony | JAM-Flow |
|---|---|---|
| **누가 누구를 조건으로 삼나** | 오디오 -> 영상 (한 방향) | 오디오 <-> 모션 (양방향) |
| **어느 모달리티가 지배하나** | 오디오가 영상의 타이밍을 정한다. 텍스트와 첫 프레임이 외형과 의미를 정한다 | 사용 방식에 따라 다름. 충돌 시에는 모션이 거의 고정되고 오디오가 더 바뀐다(논문). 텍스트는 오디오 쪽이 받는다 |
| **조건이 모델에 들어가는 위치** | 텍스트: 모든 블록 joint self-attn / 오디오: 뒤쪽 블록 cross-attn | 두 스트림 모두 앞쪽 N/2 층 joint, 뒤쪽 N/2 층은 분리 |
| **시간 정렬 장치와 강도** | 같은 시각 RoPE(소프트) + 오디오 창 ±1 latent(하드 창) | Aligned RoPE(소프트) + 비대칭 마스크(**하드**) |
| **sync를 보강하는 방법** | 학습: Motion-aware Loss, 추론: ASG | 학습: inpainting + 조건 dropout(+ 공유 CFG γ = 2) |
| **무엇을 얼려 두나** | Early Blocks, 텍스트/오디오 인코더 | Audio-DiT는 F5-TTS로 초기화 후 stage 2에서 같이 학습 |
| **모션/영상 표현** | 영상 latent (3D VAE, 일반 장면) | 입 keypoint 4/21 + LivePortrait (얼굴만) |
| **오디오 표현** | DenseAV feature (16 kHz 입력), 생성하지 않음 | mel-spectrogram(24 kHz, 100 bin) + Vocos, 생성 |
| **강조** | 일반 소리에서 움직임의 **타이밍**, 높은 화질 | 한 모델로 **여러 과업**, 준실시간, 신원 보존 |
| **희생** | 영상 -> 오디오 불가, 움직임 크기와 오디오의 대응 가정 | 얼굴과 음성 한정, 노이즈 데이터, 비실사 입력, 길이 불일치에 취약 |
| **sync 평가** | CycleSync(+ 사용자 연구) | FID/FVD, LSE-C/D(불안정 경고), WER, 사용자 연구 |

## 11. 강의에서 교수가 강조한 점

- **가이던스 복습**: "여기가 진짜 중요한 건데"라며 classifier guidance와 classifier-free guidance를 짚었다. Audio Sync Guidance는 "이해하는 데 노력이 필요하다"고 했다.
- **RoPE 정렬**: 같은 시간의 비디오와 오디오 토큰에는 같은 만큼의 회전을 준다. 이것을 하지 않으면 영상이 오디오에 잘 맞지 않았다.
- **Motion-aware Loss**: "원래 항이 왜 필요하죠?"라는 질문(움직임이 없으면 추가 항이 0)과 "소리가 큰 곳에 움직임이 크다"는 앞선 말의 정정.
- **과업 이름을 정확히 읽는 습관**: 무엇이 입력이고 무엇이 출력인지.
- **우선순위가 낮다고 직접 말한 것**: 텍스트는 전 레이어, 오디오는 후반 레이어에 넣는 배치, w 정의에 따른 식 표기 차이, 렌더러 논문의 이름.
- **시험 관련 발언은 없다**: 녹음에는 시험 범위에 대한 명시적 발언이 없다. 마지막 인사에서 이 수업 전에 퀴즈 2를 봤다는 것만 확인된다. 이 장의 `스스로 점검`은 학습 편의를 위한 필자의 구성이며 출제 예측이 아니다.

<<V3 1599-1614>>
15. **p23 위 행의 w = 3은 논문과 프로젝트 페이지에서 확인되지 않는다**: 아래 행 w = 2만 확인된다. 외우지 말고 기본값 2를 기억한다(6.1.1절).
16. **JAM-Flow의 두 마스크는 같은 모양이 아니고, 각 스트림이 자기 query 행에서만 쓴다**(논문 Algorithm 2).
17. **"throw away"는 새로 만든 부분이 아니라 참조 구간을 버린다**(F5-TTS 구조).
18. **Syncphony의 audio cross-attention은 joint self-attention 앞에 있다**(논문 3.1절).

## 13. 이 장에서 아직 불확실한 것 (확인한 것과 남은 것)

| 항목 | 슬라이드와 전사만 본 상태 | 논문까지 확인한 상태 |
|---|---|---|
| p23 아래 행 w = 2 | 설명 없음 | **확인**(논문 기본값, 프로젝트 페이지 캡션) |
| p23 위 행 w = 3 | 이유 불명 | **미해결**. 논문과 페이지에 없음. 서체가 달라 후에 덧붙인 주석으로 보임(추정) |
| p29 표의 가려진 AVSyncD 행, 열 이름 | 일부 추정 | **해결**. 논문 표 1, 2와 완전 대조. 열 이름(IA, IT, IQ, FC) 확정 |
| p4의 x N, x M | 추정(N = 8, M = 16) | **확인**(논문 D.1.2: 블록 0-7 freeze, 8-23 학습) |
| p35 "throw away"와 "(Optional) ref." | 그림 해석(추정) | **확인**(F5-TTS 추론 구조, 조건 dropout 확률) |
| 두 attention mask가 쓰이는 경로 | 확인 불가 | **해결**(논문 Algorithm 2: 스트림별 query 행). 마스크 반경 r은 여전히 확인 불가 |
| CycleSync 허용 오차 δ | 5 ms 대 0.05 s 모순 | **부분 해결**: 0.05 s가 개연성이 높음(추정). 논문 정정 없음 |
| CycleSync 식의 합집합 정의 | 해석 둘 | **미해결**(구현 코드 확인 불가) |
| 슬라이드 p26/p28의 지표 값과 부록 표 9의 값 차이 | 언급 없음 | **미해결**(평가 부분집합 차이일 가능성, 추정) |
| p30 영상이 어느 backbone인가 | 확인 불가 | **미해결** |
| p42 더빙 영상의 출처 | 확인 불가 | **미해결**(라벨이 외부 서비스) |
| 오디오 feature의 정확한 프레임레이트와 α | 언급 없음 | **미해결**(DenseAV/HuBERT 50 Hz로 추정) |
| 교수의 "오디오만 주면 비디오와 자막" 발언 | 구두 실수로 추정 | 동일(논문 출력은 모션+오디오) |
| 퀴즈 2, 기말 범위 | 확인 불가 | 동일 |

## 한 장 요약

<<V3 1635-1678>>

### D. 설계 선택 한 줄씩 (이 장의 핵심 질문)

| 설계 | 이 선택이 뜻하는 것 |
|---|---|
| 오디오 cross-attention (Syncphony) | 오디오는 영상을 **이끄는** 조건이다. 영상은 오디오를 바꾸지 못한다 |
| Later Blocks에만 오디오 | 오디오는 **움직임**에 영향, 외형은 보존 |
| Audio RoPE / Aligned RoPE | "같은 시각 = 같은 각도"의 **소프트** 편향 |
| 비대칭 마스크 (JAM-Flow) | "이 구역만 보라"는 **하드** 제약. 모션 국소, 오디오 전역 |
| Motion-aware Loss | 움직이는 곳의 정확도를 우선(정답 움직임으로 가중) |
| ASG | 오디오가 만든 차이를 추론 시 증폭, 추가 학습 없음 |
| inpainting + dropout | 보이는 것 = 조건, 가린 것 = 생성. 한 모델이 여러 과업 |
| 입 keypoint 4/21 | 모션을 작게 표현해 빠름, 얼굴만 표현 |
| CycleSync | 직접 대응 대신 정보 보존으로 sync를 잰다 |

## 용어집

| 용어 | 설명 |
|---|---|
<<V3 1686-1724>>
| Sampling rate | 1초에 소리를 잰 횟수(예: 16 kHz, 24 kHz, 44.1 kHz) |
| Hop length | 스펙트로그램에서 창을 한 번에 미는 샘플 수. JAM-Flow는 256(24 kHz에서 mel 프레임 93.75개/초) |
| Codec 토큰 | 신경망 오디오 코덱이 파형을 코드북 번호열로 압축한 이산 표현(이 장의 본 모델은 쓰지 않음) |
| HuBERT / DenseAV | 자기지도 오디오 인코더 / 오디오와 영상 feature를 대조학습한 모델(Syncphony의 오디오 인코더) |
| 3D VAE | 시간과 공간을 함께 압축하는 영상 VAE. Pyramid Flow는 8 x 8 x 8 |
| Latent frame | 압축된 시간 한 칸. 원래 프레임 한 장이 아니라 약 8장 분량 |
| Filler token | F5-TTS가 텍스트를 mel과 같은 길이로 맞출 때 채우는 빈 토큰 |
| V2V / I2V (JAM-Flow) | 원본 영상 프레임을 순차로 warping / 첫 이미지만 warping |
| γ (JAM-Flow) | 모션과 오디오 branch가 공유하는 CFG 세기(기본 2) |
| CFM | Conditional Flow Matching. 조건부 확률 경로로 쓰는 flow matching 학습 식(CFG와 다름) |
| WER | 단어 오류율. TTS의 알아듣기 지표 |

## 더 읽을 거리 (이 장에서 실제로 사용한 논문)

1. Song, Kwon, Jeong, Uh. **Syncphony: Synchronized Audio-to-Video Generation with Diffusion Transformers.** arXiv 2509.21893 (2025). 프로젝트 페이지: jibin86.github.io/syncphony_project_page
2. Kwon, Shin, Jeong, Park, Uh. **JAM-Flow: Joint Audio-Motion Synthesis with Flow Matching.** arXiv 2506.23552 (2025, v2 2026).
3. Jin et al. **Pyramidal Flow Matching for Efficient Video Generative Modeling.** arXiv 2410.05954 (ICLR 2025). Syncphony의 backbone.
4. Esser et al. **Scaling Rectified Flow Transformers for High-Resolution Image Synthesis (Stable Diffusion 3).** arXiv 2403.03206. MM-DiT의 출처.
5. Chen et al. **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching.** arXiv 2410.06885. JAM-Flow의 Audio-DiT 초기화.
6. Guo et al. **LivePortrait: Efficient Portrait Animation with Stitching and Retargeting Control.** arXiv 2407.03168. JAM-Flow의 렌더러.
7. Hamilton et al. **Separating the "Chirp" from the "Chat": Self-Supervised Visual Grounding of Sound and Language (DenseAV).** arXiv 2406.05629 (CVPR 2024). Syncphony의 오디오 인코더.
8. Zhang, Mo, Zhang, Morgado. **Audio-Synchronized Visual Animation (AVSyncD, AVSync15 데이터셋, RelSync/AlignSync).** arXiv 2403.05659 (ECCV 2024).
9. Viertola, Iashin, Rahtu. **Temporally Aligned Audio for Video with Autoregression (V-AURA).** arXiv 2409.13689 (ICASSP 2025). CycleSync의 V2A 모델.
10. Hyung et al. **Spatiotemporal Skip Guidance for Enhanced Video Diffusion Sampling (STG).** arXiv 2411.18664 (CVPR 2025). ASG의 영감.
11. Yariv et al. **Diverse and Aligned Audio-to-Video Generation via Text-to-Video Model Adaptation.** arXiv 2309.16429 (슬라이드 p3의 [2], TempoTokens).
12. Su et al. **RoFormer: Enhanced Transformer with Rotary Position Embedding.** arXiv 2104.09864. RoPE.
13. Siuzdak. **Vocos: Closing the Gap between Time-Domain and Fourier-Based Neural Vocoders for High-Quality Audio Synthesis.** arXiv 2306.00814 (ICLR 2024). JAM-Flow의 vocoder.
14. Ho, Salimans. **Classifier-Free Diffusion Guidance.** (NeurIPS 2021 Workshop). CFG.
15. Lee et al. **AADiff: Audio-Aligned Video Synthesis with Text-to-Image Diffusion.** (CVPR Workshop 2023). 슬라이드 p3의 [1].
