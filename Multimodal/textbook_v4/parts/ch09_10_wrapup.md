
## 10. 두 논문 비교

### 10.1 비교의 관점

같은 재료로 다른 요리를 만드는 두 레시피를 나란히 놓고 비교한다고 생각하면 된다. 두 논문은 같은 연구실의 작업이고 둘 다 "오디오와 영상은 같은 시간축 위에 있다"는 사실을 쓰지만 **풀려는 문제가 다르다**. Syncphony는 오디오를 **입력**으로 받아 일반 소리(개 짖음, 볼링, 타격 등)에 맞는 영상을 만든다. JAM-Flow는 **음성과 얼굴 모션**을 한 모델이 함께 만든다. 아래에서는 각 설계를 조건이 흐르는 방향, 시간 정렬 장치, 학습(training), 추론(inference), 평가의 다섯 칸으로 비교하고, 마지막 표에 "무엇을 강조하고 무엇을 희생했는가"를 모은다.

### 10.2 Syncphony vs JAM-Flow

| 항목 | Syncphony (p2-31) | JAM-Flow (p32-42) |
|---|---|---|
| 과업 | Audio(+text, +첫 프레임) -> Video 조건 생성 | Audio와 Motion을 **동시에** 생성(joint) |
| 오디오 역할 | 입력(조건)만 | 입력도 출력도 가능(flexible) |
| 생성 대상 표현 | 영상 latent | 오디오 = mel-spectrogram, 모션 = 입 keypoint(4/21) |
| 조건 주입 | 오디오는 **cross-attention**(Q = 영상, K/V = 오디오), 후반 블록, 텍스트는 joint self-attention | **joint self-attention**(MM-DiT), 층의 절반만 fusion |
| 시간 정렬 | Audio RoPE: **같은 시각 = 같은 위치**, 오디오 세그먼트(Delta = 1) | **Aligned RoPE**(길이 정규화) + **asymmetric masks** |
| 학습(training) loss | flow matching + **Motion-aware Loss** | **inpainting** flow matching (L_audio + L_motion) |
| 추론(inference) 기법 | **Audio Sync Guidance** | (강의에 별도 가이던스 언급 없음) |
| 평가 | **CycleSync** (V2A 복원, 피크) | (강의에 지표 설명 없음, 논문: FID/FVD/LSE-C/LSE-D/WER 등) |
| backbone | 사전학습(pretraining) Pyramid Flow(앞 블록 freeze, 뒤 16블록 학습(training)) (논문) | Motion-DiT(LivePortrait keypoint로 사전학습) + Audio-DiT(F5-TTS 초기화) (논문) |
| 긴 영상 | autoregressive 이어 생성(backbone 특성) | 강의 언급 없음 |
| 한계(논문) | Motion-aware Loss의 가정, V2A 의존 지표 | 얼굴 영역 한정, 노이즈 데이터, WER |

### 10.3 시간 정렬 장치 비교

| 장치 | 어디서 | 강제 강도 | 메커니즘 |
|---|---|---|---|
| Time-aligned RoPE (Audio RoPE) | Syncphony | 부드러움(유사도 최대화) | 같은 시각 -> 같은 회전각 -> q·k 최대 |
| Aligned RoPE | JAM-Flow | 부드러움 | 시퀀스 길이가 달라도 비율 위치 x L_ref로 같은 각도 |
| Asymmetric attention masks | JAM-Flow | **하드**(교수: RoPE보다 훨씬 강력) | 허용 영역 밖은 attention 계산 자체를 안 함 |

### 10.4 "어디에 어떤 정보가 흐르는가" 한 문장씩

- **Syncphony**: 영상 latent(Q)가 자기 시각 근처의 오디오(K, V)를 찾아보고 필요한 정보를 **가져온다**. 묻는 쪽은 영상, 답하는 쪽은 오디오라서 오디오 -> 영상 한 방향이다.
- **JAM-Flow**: 모션과 오디오가 한 줄(시퀀스)로 이어 붙어 한 테이블에서 대화하듯 서로 **주고받는다**(양방향). 다만 마스크가 "누가 누구를 볼 수 있는가"를 시간 대응으로 제한한다.

### 10.5 설계 선택의 의미를 한 표로

| 질문 | Syncphony | JAM-Flow |
|---|---|---|
| **누가 누구를 조건으로 삼나** | 오디오 -> 영상 (한 방향) | 오디오 <-> 모션 (양방향) |
| **어느 모달리티가 지배하나** | 오디오가 영상의 타이밍을 정한다. 텍스트와 첫 프레임이 외형과 의미를 정한다 | 사용 방식에 따라 다름. 충돌 시에는 모션이 거의 고정되고 오디오가 더 바뀐다(논문). 텍스트는 오디오 쪽이 받는다 |
| **조건이 모델에 들어가는 위치** | 텍스트: 모든 블록 joint self-attn / 오디오: 뒤쪽 블록 cross-attn | 두 스트림 모두 앞쪽 N/2 층 joint, 뒤쪽 N/2 층은 분리 |
| **시간 정렬 장치와 강도** | 같은 시각 RoPE(소프트) + 오디오 창 ±1 latent(하드 창) | Aligned RoPE(소프트) + 비대칭 마스크(**하드**) |
| **sync를 보강하는 방법** | 학습(training): Motion-aware Loss, 추론(inference): ASG | 학습: inpainting + 조건 dropout(+ 공유 CFG γ = 2) |
| **무엇을 얼려 두나** | Early Blocks, 텍스트/오디오 인코더 | Audio-DiT는 F5-TTS로 초기화 후 stage 2에서 같이 학습(training) |
| **모션/영상 표현** | 영상 latent (3D VAE, 일반 장면) | 입 keypoint 4/21 + LivePortrait (얼굴만) |
| **오디오 표현** | DenseAV feature (16 kHz 입력), 생성하지 않음 | mel-spectrogram(24 kHz, 100 bin) + Vocos, 생성 |
| **강조** | 일반 소리에서 움직임의 **타이밍**, 높은 화질 | 한 모델로 **여러 과업**, 준실시간, 신원 보존 |
| **희생** | 영상 -> 오디오 불가, 움직임 크기와 오디오의 대응 가정 | 얼굴과 음성 한정, 노이즈 데이터, 비실사 입력, 길이 불일치에 취약 |
| **sync 평가** | CycleSync(+ 사용자 연구) | FID/FVD, LSE-C/D(불안정 경고), WER, 사용자 연구 |

## 11. 강의에서 교수가 강조한 점

- **가이던스 복습**: "여기가 진짜 중요한 건데"라며 classifier guidance와 classifier-free guidance를 짚었다. Audio Sync Guidance는 "이해하는 데 노력이 필요하다"고 했다.
- **RoPE 정렬**: 같은 시간의 비디오 토큰과 오디오 토큰에는 같은 만큼의 회전을 준다. 같은 시각이면 같은 번호표를 다는 셈이다. 이것을 하지 않으면 영상이 오디오에 잘 맞지 않았다.
- **Motion-aware Loss**: "원래 항이 왜 필요하죠?"라는 질문이 나왔다(움직임이 없으면 추가 항이 0이다). 또 "소리가 큰 곳에 움직임이 크다"는 앞선 말을 정정했다.
- **과업 이름을 정확히 읽는 습관**: 이름만 보고 무엇이 입력이고 무엇이 출력인지 가려내는 습관.
- **우선순위가 낮다고 직접 말한 것**: 텍스트는 전 레이어에, 오디오는 후반 레이어에 넣는 배치, w를 어떻게 정의하느냐에 따른 식 표기 차이, 렌더러 논문의 이름.
- **시험 관련 발언은 없다**: 녹음에는 시험 범위에 대한 명시적 발언이 없다. 마지막 인사에서 이 수업 전에 퀴즈 2를 봤다는 것만 확인된다. 이 장의 `스스로 점검`은 학습(training) 편의를 위한 필자의 구성이며 출제 예측이 아니다.

## 12. 자주 틀릴 만한 지점 (개념 정리)

1. **off-sync는 오디오를 0으로 넣은 것이 아니다**: 무음 신호를 넣는 것이 아니라 오디오 cross-attention 층 자체를 건너뛴다(슬라이드 p9).
2. **Motion-aware Loss의 가중은 정답(GT) 프레임 latent 차이**로 계산한다. 예측이 아니다(슬라이드 p8).
3. **CFG의 w**: 같은 식을 슬라이드마다 다르게 적었다. p13, p14는 (1-w)/w 형, p9, p19, p22는 (1+w)/-w 형이다. 같은 식이고 **w_(1+w형) = w_(비율형) - 1** (일).
4. **p23의 w는 하나가 아니다**: 첫 예시 w = 3, 둘째 예시 w = 2 (슬라이드 이미지). 논문의 기본값은 w = 2이고 ablation은 w = 1, 2, 4.
5. **MM-DiT는 cross-attention이 아니라 joint(self) attention**이다.
6. **JAM-Flow의 모션은 keypoint -> 렌더링**이다. 아키텍처 입력에 비디오가 없다. 입은 21개 중 4개.
7. **오디오는 mel-spectrogram으로 생성**하고 vocoder(Vocos)로 파형을 복원한다.
8. Syncphony에서 오디오와 영상의 **시간 눈금(해상도) 차이**는 RoPE가 아니라 data loader/인코더가 구간을 맞추어 해결하고, **표현 공간 차이**는 linear(projector)가 맞춘다.
9. **기존 sync 지표의 음의 상관은 2개**(RelSync, AlignSync)다. 교수의 "하나는 0, 하나는 음" 발언과 슬라이드가 다르다(슬라이드 p28).
10. **"높은 정량 점수"는 전 열 1등이 아니다**(슬라이드 p29, TheGreatestHits에서 FID/IA/IT는 다른 모델이 우위).
11. **Syncphony는 오디오를 생성하지 않는다**. 입력 오디오를 영상에 합친다.
12. **CycleSync는 파형 비교가 아니라 피크(onset) 시각 비교**다.
13. **p42의 더빙 영상은 JAM-Flow의 결과라고 단정할 수 없다**(라벨이 외부 서비스).
14. **슬라이드의 "collapse"** 는 강조 표현이다. 논문 ablation에서 Audio RoPE 제거는 CycleSync 15.31 -> 14.41 정도 하락이다.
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
| p4의 x N, x M | 추정(N = 8, M = 16) | **확인**(논문 D.1.2: 블록 0-7 freeze, 8-23 학습(training)) |
| p35 "throw away"와 "(Optional) ref." | 그림 해석(추정) | **확인**(F5-TTS 추론(inference) 구조, 조건 dropout 확률) |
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

### A. 두 모델 한 장 비교표

| 구분 | Syncphony | JAM-Flow |
|---|---|---|
| 해결하는 문제 | 소리에 **시간까지** 맞는 영상 생성(A2V) | 소리와 입 모션을 **동시에** 생성(joint) |
| 입력 | 첫 프레임 + 텍스트 + 오디오 | 텍스트, 참조 오디오, 참조 모션 중 **일부** |
| 출력 | 영상(오디오는 입력 그대로 합침) | 입 keypoint 모션 + mel(오디오) |
| 핵심 구조 | 사전학습(pretraining) DiT + **audio cross-attention** + **Audio RoPE** | **MM-DiT**: Motion-DiT + Audio-DiT, joint attention |
| 시간 정렬 | 같은 시각 = 같은 RoPE 위치(오디오 세그먼트) | 길이 정규화 RoPE + 비대칭 attention mask |
| 학습(training) 기법 | **Motion-aware Loss**: 정답 인접 프레임 차이로 오차 가중, lambda = 1 | **Inpainting loss**: 마스크된 토큰만 flow matching, L = L_audio + L_motion |
| 추론(inference) 기법 | **Audio Sync Guidance**: (1+w) v_full - w v_off, 오디오 층 skip | 입력 조합에 따라 같은 모델로 여러 과업 |
| 평가 | **CycleSync**: A2V -> V2A -> 피크 비교 (상관 0.486) | (강의에 지표 없음) |
| 대표 숫자(슬라이드) | CycleSync 16.48 / 16.18, 사용자 연구 Sync 222/300 | 입 keypoint 4/21, 층 절반 joint |
| 대표 한계 | 움직임 = 오디오 가정, V2A 의존 | 얼굴 영역 한정, 데이터 노이즈 |

### B. 한 줄 요약 암기 문장

1. **문제**: 텍스트에는 "몇 번째 프레임"이라는 시간 칸이 없고, 큰 소리가 큰 움직임이라는 1:1 대응도 없다. 그래서 기존 A2V는 박자까지 맞추는 세밀한 싱크에 약하다.
2. **Syncphony 구조**: 영상 토큰(Q)이 **같은 시각의 오디오(K, V)** 를 RoPE로 시간을 맞춘 뒤 cross-attention으로 직접 들여다본다. 이미 학습된(사전학습, pretraining) backbone의 앞 블록은 얼려 두고 뒤 블록만 학습한다.
3. **Motion-aware Loss**(움직인 곳의 오차를 더 세게 센다): L = FM + lambda sum ‖(오차) ⊙ (정답 인접 프레임 latent 차이)‖². 가중치(weights)는 (1 + lambda m²). 원래 항을 남기는 이유는 가만히 있는 구간에서 loss가 0이 되지 않게 하려는 것.
4. **Audio Sync Guidance**(오디오가 만든 차이를 한 번 더 키운다): v~ = (1+w) v_full - w v_off. off-sync = **오디오 층을 skip**(0 입력 아님). 학습(training) 추가 없음. w는 예시마다 다르다(슬라이드 w = 3, 2 / 논문 기본 2).
5. **가이던스 계보**: 분류기 gradient -> 암묵적 분류기 p(z|c)/p(z) -> CFG (조건/무조건 선형결합) -> ASG (full/off-sync 선형결합). w_new = w_old - 1.
6. **CycleSync**: 생성 영상에서 V2A로 소리를 되살려 **피크 시각**이 원본과 맞는지 본다. 사람과의 상관 0.486, 기존 지표는 0.043 / -0.623 / -0.625.
7. **JAM-Flow**: 오디오 = mel + Vocos, 모션 = 입 keypoint 4/21 + LivePortrait. MM-DiT의 **joint attention**을 **층의 절반**에만 쓴다.
8. **JAM-Flow 시간 정렬**: **Aligned RoPE**(비율 위치 x L_ref) + **Asymmetric masks**(모션 로컬 / 오디오 글로벌, RoPE보다 강한 강제).
9. **JAM-Flow 학습(training)**: **inpainting**(일부 가리고 마스크된 곳만 flow matching) -> 입력 조합이 달라도 한 모델로 처리.

### C. 숫자 한눈에 (출처별)

| 숫자 | 값 | 출처 |
|---|---|---|
| Motion-aware Loss의 lambda | 1 | 슬라이드 p8 |
| ASG 결합 계수 | (1 + w), -w | 슬라이드 p9 |
| p23의 w | 3 (첫 행), 2 (둘째 행) | 슬라이드 이미지 |
| 25fps 한 프레임 길이 | 0.04초 | 강의 |
| 44.1kHz / 25fps | 1,764 샘플/프레임 | 일(계산) |
| 선택 keypoint | 21개 중 4개 | 슬라이드 p40 |
| CycleSync 상관 | 0.486 (CI 0.053-0.919) | 슬라이드 p28 |
| 기존 지표 상관 | 0.043 / -0.623 / -0.625 | 슬라이드 p28 |
| Ours CycleSync | 16.48 (AVSync15), 16.18 (TheGreatestHits) | 슬라이드 p29 |
| 사용자 연구 선호 | IQ 90%, FC 94%, Sync 74% | 논문 (슬라이드: 270/282/222 vs 30/18/78) |
| Pyramid Flow 블록 수 / 학습(training) 블록 | 24 / 마지막 16(8-23) | 논문 |
| ASG 기본 w, CFG 세기 | w = 2, CFG 4.0 (첫 latent 7.0) | 논문 |
| JAM-Flow 20초 영상 생성 | 45초 (A6000) | 논문 |

### D. 설계 선택 한 줄씩 (이 장의 핵심 질문)

| 설계 | 이 선택이 뜻하는 것 |
|---|---|
| 오디오 cross-attention (Syncphony) | 오디오는 영상을 **이끄는** 조건이다. 영상은 오디오를 바꾸지 못한다 |
| Later Blocks에만 오디오 | 오디오는 **움직임**에 영향, 외형은 보존 |
| Audio RoPE / Aligned RoPE | "같은 시각 = 같은 각도"의 **소프트** 편향 |
| 비대칭 마스크(asymmetric masks) (JAM-Flow) | "이 구역만 보라"는 **하드** 제약. 모션 국소, 오디오 전역 |
| Motion-aware Loss | 움직이는 곳의 정확도를 우선(정답 움직임으로 가중) |
| ASG | 오디오가 만든 차이를 추론(inference) 시 증폭, 추가 학습(training) 없음 |
| inpainting + dropout | 보이는 것 = 조건, 가린 것 = 생성. 한 모델이 여러 과업 |
| 입 keypoint 4/21 | 모션을 작게 표현해 빠름, 얼굴만 표현 |
| CycleSync | 직접 대응 대신 정보 보존으로 sync를 잰다 |

## 시험 대비: 핵심 용어와 서술

아래 한글 번역은 이해를 돕기 위한 표현이며, 강의 슬라이드에서 쓰는 영어 명칭도 함께 익히자. 모델 이름과 약어는 고유명칭으로 유지한다.

| 영어 용어 | 한글 용어 | 핵심 뜻 |
|---|---|---|
| audio-to-video (A2V) | 오디오-영상 생성 | 주어진 소리를 조건으로 그 소리와 시간적으로 맞는 영상을 만든다. |
| video-to-audio (V2A) | 영상-오디오 생성 | 영상에서 소리를 생성한다. CycleSync에서는 생성 영상에서 소리를 복원하는 데 사용한다. |
| synchronization (sync) | 동기화(synchronization) | 소리 사건과 그에 대응하는 시각적 움직임의 시점이 맞는 것이다. |
| waveform / sampling rate | 파형 / 샘플링 주파수(sampling rate) | 소리의 시간별 진폭 / 1초 동안 측정한 샘플의 수다. |
| spectrogram / mel-spectrogram | 스펙트로그램(spectrogram) / 멜 스펙트로그램(mel-spectrogram) | 시간과 주파수에 따른 소리의 세기를 나타낸다. 후자는 멜 주파수 척도를 사용한다. |
| vocoder | 보코더(음성 합성 복원기) | 멜 스펙트로그램(mel-spectrogram) 같은 그림 모양 표현을 실제 소리 파형으로 되돌린다. |
| latent representation | 잠재 표현(latent representation) | 원본을 작게 압축해서 모델이 다루기 쉬운 공간에 옮겨 적은 표현이다. |
| diffusion / flow matching | 확산 / 흐름 정합(flow matching) | 노이즈에서 데이터로 생성하는 모델 계열 / 점들이 노이즈에서 데이터로 옮겨 가는 확률 경로를 따라 이동하는 속도장(velocity field)을 배우는 방법이다. |
| velocity field | 속도장(velocity field) | 점이 움직이는 방향과 빠르기를 시간과 위치마다 적어 둔 지도다. |
| cross-attention / joint attention | 교차 어텐션(cross-attention) / 공동 어텐션(joint attention) | 한 스트림의 질의가 다른 스트림을 참조 / 두 스트림의 토큰이 함께 어텐션(attention)을 계산한다. |
| attention mask | 어텐션 마스크(attention mask) | 어느 토큰끼리 서로 볼 수 있는지 허용 범위를 제한한다. |
| rotary positional embedding (RoPE) | 회전 위치 임베딩(rotary positional embedding) | 위치에 따라 질의와 키를 돌려서, 두 토큰이 얼마나 떨어져 있는지를 점수에 반영한다. |
| Audio RoPE / Aligned RoPE | 오디오 회전 위치 임베딩(rotary positional embedding) / 정렬된 회전 위치 임베딩 | 각각 Syncphony와 JAM-Flow에서 서로 다른 모달리티의 시간 위치를 대응시키는 장치다. |
| motion-aware loss | 움직임 인지 손실(motion-aware loss) | 움직임이 있는 부분에 가중치(weights)를 더 주어, 학습(training)할 때 시간상 중요한 오차를 크게 센다. |
| classifier-free guidance (CFG) | 분류기 없는 가이던스(classifier-free guidance) | 조건을 준 출력과 조건을 비운 출력의 차이를 키워서, 모델이 조건을 더 잘 따르게 한다. |
| Audio Sync Guidance (ASG) | 오디오 동기화 가이던스(audio sync guidance) | 오디오를 쓴 출력과 오디오 층을 건너뛴 출력의 차이를 키워서, 오디오가 박자(동기화, synchronization)에 미치는 영향을 강화한다. |
| onset / peak | 음 시작점 / 피크(봉우리) | 소리가 시작되는 시점 / 신호가 국소적으로 가장 큰 지점이다. |
| CycleSync | 사이클싱크(순환 동기화(synchronization) 지표) | 생성 영상을 V2A로 소리로 복원한 뒤 원래 소리와 사건 시점을 비교한다. |
| selective fusion / asymmetric masks | 선택적 융합(selective fusion) / 비대칭 마스크(asymmetric masks) | 일부 층에서만 모달리티를 융합 / 스트림마다 허용하는 시간적 참조 범위를 다르게 둔다. |
| inpainting / keypoint | 인페인팅(가린 부분 복원) / 핵심점 | 관측된 부분을 조건으로 가린 부분을 생성 / 얼굴 등에서 움직임을 나타내는 좌표다. |

### 서술형 연습과 답안 예시

**1. Syncphony와 JAM-Flow의 과업과 정보 흐름을 비교하라.** Syncphony는 주어진 오디오를 조건으로 영상 잠재 표현(latent representation)을 생성하는 오디오-영상 모델이다. 영상 질의가 오디오 키와 값을 참조하므로 오디오는 생성할 영상에 영향을 주는 조건이다. 반면 JAM-Flow는 오디오와 얼굴 모션을 함께 모델링하고 공동 어텐션(joint attention)을 통해 정보를 주고받는다. 따라서 두 모델을 비교할 때에는 생성 대상과 조건의 역할부터 구분해야 한다.

**2. 시간 정렬과 어텐션 마스크(attention mask)는 각각 어떤 역할을 하는가?** 정렬된 RoPE는 같은 시각에 해당하는 토큰에 대응하는 위치 정보를 부여하여 시간 관계를 학습하기 쉽게 한다. 반면 마스크는 허용되지 않은 토큰 쌍의 어텐션(attention)을 직접 차단한다. 위치 정보가 시간 일치를 자동으로 보장하는 것은 아니며, 마스크는 허용 범위를 명시적으로 제한한다.

**3. Motion-aware loss와 ASG의 차이를 설명하라.** Motion-aware loss는 학습(training) 단계에서 움직임이 있는 영역의 예측 오차를 더 강조한다. ASG는 추론(inference) 단계에서 오디오 조건의 영향을 비교·증폭하여 생성 방향을 조정한다. 둘 다 동기화(synchronization) 개선을 겨냥하지만 적용 시점과 조절 대상이 다르다.

**4. CycleSync가 필요한 이유와 한계를 설명하라.** 기존 동기화(synchronization) 지표가 눈에 띄는 움직임을 실제 소리와의 일치보다 높게 평가할 수 있으므로, CycleSync는 생성 영상에서 소리를 복원하고 원래 소리의 사건 시점과 비교한다. 다만 결과는 사용한 영상-오디오 복원 모델과 검출 가능한 사건에 영향을 받으므로 모든 종류의 동기화를 완벽하게 보증하지 않는다.

## 시험 대비 총정리

> 필자가 정리한 공부 안내이며 교수가 공지한 시험 범위가 아니다.

교수가 시험이나 퀴즈 범위를 직접 말한 적은 없다. 녹음에서 확인되는 것은 이 수업 전에 퀴즈 2를 봤다는 것뿐이다(11절 참고). 그래서 아래 질문과 답안은 모두 이 장에 이미 있는 내용으로 필자가 만든 연습용이며, 출제 예측이 아니다. 교수가 수업에서 힘주어 말한 곳(가이던스 복습, RoPE 정렬, Motion-aware Loss의 원래 항, 과업의 입력과 출력 읽기)은 11절에 따로 모아 두었다.

### 한 쪽 요약

**과업.** Audio-to-Video(A2V)는 오디오(+텍스트, +첫 프레임)를 조건으로 **소리와 시간까지 맞는** 영상을 만든다. sync는 "개 영상에 개 소리"처럼 뜻이 맞는 것이 아니라 박자가 맞는 것, 곧 **시각의 일치**다(소리 사건의 시작, 끝, 피크와 움직임의 시점). 기존 방법은 소리 **크기**(AADiff)나 텍스트 한 덩어리(TempoTokens류)로만 시간 정보를 전해서 "세 번째 짖음이 몇 번째 프레임인가"를 알려 주지 못한다.

**Syncphony (오디오가 입력).** 이미 학습된(사전학습) I2V backbone(Pyramid Flow, 블록 24개) 위에 오디오가 들어오는 길을 하나 더 낸다. 앞 블록 0-7은 얼려 두고(freeze, 외형 담당), 뒤 블록 8-23만 학습한다(움직임 담당). 텍스트는 모든 블록의 joint self-attention으로, 오디오는 뒤 블록의 **audio cross-attention**(Q = 영상, K/V = 오디오 세그먼트, 창 Delta = 1)으로 들어간다. K와 Q에는 RoPE(위치에 따라 벡터를 돌리는 장치)를 걸되, 같은 시각이면 같은 각도로 돌리는 **Audio RoPE**로 시간을 맞춘다. 오디오는 생성하지 않고 입력 그대로 영상에 합친다.

**학습 기법: Motion-aware Loss.** 움직임이 큰 곳의 오차를 더 무겁게 센다. L = ‖v^ - v^GT‖² + lambda · sum_l ‖(v^(l) - v^GT(l)) ⊙ (z_1^GT(l) - z_1^GT(l-1))‖², lambda = 1. 위치별 가중치는 **(1 + lambda m²)**이고 m은 **정답** 인접 프레임 latent 차이다. 원래 항이 있어야 가만히 있는 구간에서도 loss가 0이 되지 않는다.

**추론 기법: Audio Sync Guidance(ASG).** 오디오가 만든 차이를 샘플링할 때 한 번 더 키워 주는 방법이다. ṽ = (1+w) v_full - w v_off = v_full + w(v_full - v_off). off-sync는 **오디오 층을 건너뛴**(skip) 출력이며 0 입력이 아니다. 추가 학습이 없다. 논문 기본값 w = 2, 텍스트 CFG와 함께 쓴다(w_a = 2, w_t = 4). 슬라이드 p23은 예시마다 w가 다르다(3, 2). 표기 변환은 w_(1+w형) = w_(비율형) - 1.

**CycleSync.** 영상만 보고 소리를 다시 되살려 원본 소리와 박자를 대 보는 방식이다. 생성 영상 -> 사전학습 V2A로 오디오 복원 -> 원본과 복원 오디오의 **피크 시각** 비교. 사람과의 상관 0.486(CI 0.053-0.919), 기존 AV-Align 0.043, RelSync -0.623, AlignSync -0.625. Table 8에서 사람 순위(Syncphony 4.30 > Pyramid Flow 2.68)와 일치하는 지표는 CycleSync(22.04 > 8.15)뿐이다.

**JAM-Flow (오디오와 모션을 함께 생성).** 한 모델이 소리와 입 움직임을 같이 만든다. MM-DiT: Motion-DiT(LivePortrait keypoint로 사전학습)와 Audio-DiT(F5-TTS로 초기화)를 **joint(self) attention**으로 연결하되 **층의 절반(N/2)만** 섞는다(selective fusion). 모션 = 입 keypoint 21개 중 4개의 표정 변형, 오디오 = mel-spectrogram(24 kHz, hop 256, 100 bin, 1초에 93.75프레임) + Vocos. 시간 정렬은 **Aligned RoPE**(위치 p를 (p/L) · L_ref로 정규화, 소프트)와 **Asymmetric masks**(모션 로컬, 오디오 글로벌, 하드). 학습은 **inpainting**: 일부를 가리고 **가린 위치에만** flow matching loss, L = L_audio + L_motion. 입력 조합이 달라도(텍스트만, 오디오만, 모션만) 한 모델로 처리한다.

**숫자 한눈에.** 25fps 한 프레임 0.04초. 44.1 kHz에서 프레임당 1,764 샘플. 3D VAE는 시간을 8배 압축(latent 한 칸 약 8프레임). Syncphony ablation(AVSync15 CycleSync): 오디오 층 제거 12.34 / Audio RoPE 제거 14.41 / Motion-aware Loss 제거 15.18 / ASG 없음 15.31 -> w = 2에서 16.48. JAM-Flow 20초 영상 생성 45초(논문). 한계: Syncphony는 영상 -> 오디오 불가, 움직임 크기 = 오디오 대응 가정, V2A 의존 지표. JAM-Flow는 얼굴과 음성 한정, 노이즈 데이터, 두 모달리티 길이가 크게 어긋나면 립싱크가 깨짐.

### 꼭 구분할 것

**(1) Syncphony와 JAM-Flow** (→ 10.2, 10.5절)

| 항목 | Syncphony | JAM-Flow |
|---|---|---|
| 입력과 출력 | 오디오(+텍스트+첫 프레임) -> 영상 | 텍스트/참조 오디오/참조 모션 중 일부 -> 오디오 + 모션 |
| 오디오의 역할 | 조건(입력)만, 생성하지 않음 | 입력도 출력도 가능 |
| 정보 흐름 | cross-attention, **한 방향**(오디오 -> 영상) | joint attention, **양방향** |
| 시간 정렬 | Audio RoPE(소프트) + 오디오 창 ±1칸 | Aligned RoPE(소프트) + 비대칭 마스크(**하드**) |
| 학습 기법 | Motion-aware Loss | inpainting loss + 조건 dropout |
| 추론 기법 | Audio Sync Guidance | 별도 가이던스 없음(공유 CFG gamma = 2) |
| 무엇을 얼리나 | Early Blocks 0-7, 텍스트/오디오 인코더 | Audio-DiT는 F5-TTS 초기화 후 같이 학습 |
| 강조 / 희생 | 일반 소리의 움직임 **타이밍** / 영상 -> 오디오 불가 | 한 모델의 **여러 과업**, 준실시간 / 얼굴과 음성 한정 |

**(2) 가이던스 세 가지** (→ 5.11, 5.12절)

| | Classifier guidance | Classifier-free guidance | Audio Sync Guidance |
|---|---|---|---|
| 가이던스 신호 | 별도 분류기의 gradient | 조건 출력 - 무조건 출력 | full 출력 - 오디오 층 skip 출력 |
| "약한 기준" | 분류기 없음 | 조건을 비운 같은 모델 | 오디오 cross-attention을 건너뛴 같은 모델 |
| 추가 모델 / 학습 | 분류기 필요 | 불필요 | 불필요 |
| 증폭하는 것 | 클래스 방향 | 조건이 만든 방향 | **오디오가 만든 방향(싱크)** |
| 쓸 수 있는 조건 | 분류기를 만들 수 있는 조건 | 텍스트 등 일반 조건 | 오디오 경로가 구조적으로 분리된 모델 |

**(3) 시간 정렬 장치** (→ 10.3절)

| 장치 | 위치 | 강제력 | 메커니즘 |
|---|---|---|---|
| Audio RoPE | Syncphony | 소프트 | 같은 시각 = 같은 회전각 -> q·k 점수가 최대 |
| Aligned RoPE | JAM-Flow | 소프트 | 길이가 달라도 비율 위치 x L_ref로 같은 각도 |
| Asymmetric masks | JAM-Flow | **하드** | 허용 구역 밖은 attention을 계산하지 않음 |

**(4) 평가 지표** (→ 7.4, 7.6절)

| 지표 | 무엇을 비교하나 | 사람과의 상관(p28) | 약점 |
|---|---|---|---|
| AV-Align | 오디오 피크와 움직임 피크의 1:1 대응 | 0.043 | 준비 동작과 잔여 움직임을 놓침 |
| RelSync, AlignSync | sync 분류기 점수(6fps) | -0.623 / -0.625 | 오디오와 무관한 그럴듯한 움직임에 높은 점수 |
| CycleSync | 복원한 오디오의 피크 시각 | **0.486** | V2A 모델 편향, 고정 허용 오차 |

### 예상 질문과 모범 답안

**Q1. (정의) Audio-to-Video 과업의 입력과 출력, 그리고 "동기화(sync)"가 무엇을 뜻하는지 설명하라. (필자 예상)**
A2V는 오디오(필요하면 텍스트와 첫 프레임)를 입력으로 받아 그 소리에 맞는 영상을 출력한다. 여기서 sync는 "개 영상에 개 소리가 난다"는 의미적 일치가 아니라, 소리 사건의 시작, 끝, 피크와 영상 속 움직임이 **같은 시각**에 일어나는 시간적 일치를 뜻한다. 과업 이름에서 무엇이 입력이고 무엇이 출력인지를 정확히 읽는 것이 이 장의 출발점이다(교수가 반복해서 당부했다). (→ 1.1절, 슬라이드 p2)

**Q2. (비교) 기존 A2V 방법 세 가지가 세밀한 sync에 약한 이유를 Syncphony의 설계와 대비해 설명하라. (필자 예상)**
AADiff는 오디오 **진폭**으로 cross-attention 가중치를 조절하므로 소리 크기와 움직임 크기가 1:1이라고 가정하고 준비 동작과 잔여 움직임을 놓친다. TempoTokens류는 오디오를 텍스트 임베딩 자리에 투영하는데 텍스트와 영상은 시간축을 공유하지 않아 시점 정보가 사라진다. AVSyncD는 프레임별 토큰을 쓰지만 이미지 backbone이라 해상도와 fps가 낮고 깜빡임이 있다. Syncphony는 영상 토큰이 **같은 시각의 오디오 세그먼트**를 RoPE로 정렬해 직접 본다. 결국 "어떤 정보를 어떤 시간 해상도로 영상에 주느냐"가 sync의 상한을 정한다. (→ 1.2, 1.3절, 슬라이드 p3)

**Q3. (이유) Syncphony에서 오디오는 왜 cross-attention으로, 왜 뒤쪽 블록에만 넣고, 왜 앞 블록은 freeze하는가? (필자 예상)**
오디오를 영상 토큰열에 이어 붙이면 시퀀스가 길어지고 "오디오의 어느 칸이 영상의 어느 칸에 대응하는가"를 구조로 지정할 수 없다. 그래서 영상(Q)이 필요한 오디오 칸(K, V)을 가져가는 cross-attention을 쓴다. 논문의 블록 민감도 실험에서 앞 블록(0-7)을 건너뛰면 외형이 무너지고 뒤 블록(8-23)을 건너뛰면 외형은 유지되고 **움직임**만 영향을 받았다. 그래서 외형 담당인 앞 블록은 얼리고 움직임 담당인 뒤 16블록만 학습한다. 사전학습된 화질을 지키면서 적은 데이터로 학습하려는 선택이다. 교수는 오디오를 뒤쪽에만 넣는 배치 자체는 중요하지 않다고 말했다. (→ 2.2, 2.4, 2.5절, 슬라이드 p4)

**Q4. (이유 + 계산) Motion-aware Loss에서 원래 항을 왜 남기는가? lambda = 1일 때 m = 0과 m = 0.25인 위치의 가중치는? (필자 예상)**
식을 위치별로 정리하면 오차 e에 붙는 가중치가 (1 + lambda m²)다. m이 정답 인접 프레임 latent 차이(움직임)이고 lambda = 1이면 m = 0인 위치는 1, m = 0.25인 위치는 1 + 0.0625 = 1.0625다. 가중치가 항상 1 이상이라 정지 영역의 학습 신호를 지우지 않고 움직이는 곳만 더 당긴다. 원래 항이 없으면 움직임이 없는 클립에서는 loss가 항상 0이 되어 학습이 되지 않는다. 가중치는 예측이 아니라 **정답(GT)** 프레임에서 계산하므로 고정된 숫자다. (→ 3.3절, 슬라이드 p8)

**Q5. (계산/추적) ASG의 한 샘플링 단계를 순서대로 쓰고, v_full = [1.0, 0.5], v_off = [0.6, 0.4], w = 2일 때 ṽ를 구하라. (필자 예상)**
순서: ① z_t 준비, ② 모든 층으로 v_full 계산, ③ 같은 가중치에서 오디오 cross-attention 층만 건너뛰고 v_off 계산, ④ ṽ = (1+w) v_full - w v_off, ⑤ ṽ로 z_t를 한 단계 적분. 계산: 3[1.0, 0.5] - 2[0.6, 0.4] = [3.0 - 1.2, 1.5 - 0.8] = **[1.8, 0.7]**. 검산: v_full + 2 · (v_full - v_off) = [1.0, 0.5] + 2[0.4, 0.1] = [1.8, 0.7]. 오디오를 0으로 넣지 않고 층을 건너뛰는 이유는 off-sync 출력이 "외형은 같고 싱크만 어긋난" 출력이어서 두 출력의 차이에 싱크 성분만 남기 때문이다(논문). (→ 4.3, 4.4절, 슬라이드 p9)

**Q6. (비교) CFG와 ASG의 같은 점과 다른 점은? (필자 예상)**
둘 다 "강한 출력"과 "약한 출력"의 차이를 w배 더 얹는 선형결합이고 추가 학습이 없다. CFG의 약한 쪽은 조건을 비운 출력이고 증폭하는 것은 조건 충실도다. ASG의 약한 쪽은 오디오 층을 건너뛴 off-sync 출력이고 증폭하는 것은 오디오-움직임 싱크다. CFG는 순전파 2번이고 ASG를 CFG와 함께 쓰면 3번이다(텍스트 항이 따로 붙는다). 슬라이드마다 w 표기가 다른 것은 같은 식을 비율형과 외삽형으로 쓴 것이고 w_외삽 = w_비율 - 1이다. (→ 5.11, 5.14절, 슬라이드 p13-22, p9)

**Q7. (그림 읽기) 슬라이드 p28의 Table 7과 Table 8에서 무엇을 읽을 수 있는가? (필자 예상)**
Table 7은 영상별 사람 점수와의 상관이다. CycleSync는 0.486이고 신뢰구간 [0.053, 0.919]가 전부 0보다 커서 양의 상관이 있다. AV-Align은 0.043이고 구간이 0을 가로질러 상관을 말하기 어렵다. RelSync(-0.623)와 AlignSync(-0.625)는 구간 전체가 음수여서 점수가 높을수록 사람은 오히려 낮게 평가한다. Table 8은 모델 수준 비교다. 사람 점수는 Syncphony 4.30 > Pyramid Flow 2.68인데 CycleSync(22.04 > 8.15)만 같은 순위이고 나머지 세 지표는 Pyramid Flow가 더 높아 순위가 뒤집힌다. 교수는 "하나는 0, 하나는 음"이라고 했지만 표에서 음의 상관은 두 개다. 사용자 연구가 9명, 20개 영상으로 작아 신뢰구간이 넓다는 점도 함께 말해야 한다. (→ 7.3절, 슬라이드 p28)

**Q8. (한계/실패) 슬라이드 p29의 "높은 정량 점수"는 모든 열에서 1등이라는 뜻인가? CycleSync의 한계는? (필자 예상)**
아니다. TheGreatestHits에서 FID는 Pyramid Flow(6.5), IA는 Pyramid Flow fine-tuned(14.13), IT는 AVSyncD(21.77)가 더 높다. Syncphony(Ours)는 FVD(166.2)와 CycleSync(16.18) 같은 시간 관련 지표에서 강하다. CycleSync는 복원에 쓰는 V2A 모델의 편향을 받고, 고정 허용 오차를 쓰며(δ는 0.05초로 추정), 점수가 거리에 단조롭지 않다. 또 Groundtruth보다 높게 나올 수 있는데 생성 영상은 오디오 사건에 맞춘 뚜렷한 움직임을 내는 반면 실제 영상에는 오디오와 무관한 움직임이 섞이기 때문이다(논문). (→ 8.1, 7.6절, 슬라이드 p29)

**Q9. (이유) JAM-Flow는 왜 층의 절반만 joint attention으로 섞는가? (필자 예상)**
오디오 모델(F5-TTS 기반)과 모션 모델(LivePortrait keypoint 기반)은 각자 사전학습된 고유 능력이 있어서 모든 층에서 섞으면 그 능력이 희석되고 연결도 어렵다. 그래서 N/2층은 두 모달리티가 정보를 주고받는 joint branch, 나머지 N/2층은 모달리티 전용 branch로 둔다. 논문 ablation에서 22층 모두 joint(Full)가 LSE 지표는 약간 높았지만(LSE-C 4.81 대 4.64) 불안정하고 계산이 훨씬 무거워서 Half(11층)를 택했다. 길이가 늘수록 비용 차이가 커진다(20초면 5초의 16배, 일). (→ 9.4절, 슬라이드 p36)

**Q10. (비교) Aligned RoPE와 Asymmetric masks는 각각 무엇을 하고 어떻게 다른가? (필자 예상)**
둘 다 두 모달리티의 시간을 맞추는 장치다. Aligned RoPE는 위치 p를 (p/L) · L_ref로 정규화해 길이가 다른 모션(25/초)과 mel(93.75/초)이 같은 시각에 같은 회전각을 받게 한다. 그러면 q·k 점수가 그 시각에서 높아지지만 이것은 **소프트한 편향**이다. 마스크는 모션 query가 국소 창만, 오디오 query가 전역 + 같은 시각 모션 하나만 보게 하고 나머지 칸은 계산하지 않아 **하드한 제약**이다. 교수는 마스크가 "RoPE보다 훨씬 더 강력하게" 그 구역만 보게 한다고 했다. 오디오가 전역인 이유는 텍스트 단어가 오디오의 어디에 놓일지 미리 알 수 없어서다. (→ 9.5, 9.6절, 슬라이드 p37-38)

**Q11. (정의 + 추적) JAM-Flow의 inpainting loss는 무엇이고, 입력이 텍스트뿐일 때는 어떻게 동작하는가? (필자 예상)**
L = L_audio + L_motion이며 각 항은 flow matching 손실이다. 학습 때 오디오와 모션의 일부를 가리고(마스크), **가려진 위치에만** velocity 오차를 계산한다. 보이는 부분은 조건으로 주어진다. 두 항은 서로의 feature(f^motion, f^audio)를 조건으로 쓴다. 입력 조합을 학습 중에 무작위로 가리고 조건을 dropout하므로, 텍스트만 주면 오디오와 모션을 둘 다 가려진 것으로 보고 동시에 생성한다. 같은 모델이 모션을 주면 더빙, 오디오를 주면 talking head가 된다. (→ 9.7절, 슬라이드 p39)

**Q12. (한계/실패) JAM-Flow의 실패 사례와 한계를 말하라. (필자 예상)**
논문이 밝힌 실패는 두 가지다. 오디오와 모션의 길이가 크게 어긋나면 Aligned RoPE의 "전체 길이가 같은 시간을 덮는다"는 가정이 깨져 립싱크가 무너진다. 만화나 양식화된 그림처럼 LivePortrait가 keypoint를 믿을 수 있게 찾지 못하는 입력에서도 성능이 떨어진다. 그 밖에 얼굴 영역 한정, 학습 대본이 Whisper가 만든 가짜 라벨이라 WER이 높은 점(4.91% 대 F5-TTS 2.42%), 음원 분리 산물인 노이즈 데이터가 있다. LSE-C/D는 생성 오디오에서 불안정하다는 경고도 논문에 있다. (→ 9.10, 9.10.1절)

### 자주 틀리는 포인트

- **off-sync는 오디오를 0으로 넣은 것이 아니다.** 오디오 cross-attention 층을 건너뛴 것이다(p9).
- **Motion-aware Loss의 가중치는 예측이 아니라 정답(GT) 프레임**의 인접 latent 차이로 계산한다(p8). 원래 항을 지우면 정지 구간에서 loss가 0이 된다.
- **w는 하나가 아니다.** p13, p14는 (1-w)/w형, p9, p19, p22는 (1+w)/-w형이고 w_외삽 = w_비율 - 1이다. p23은 예시마다 w가 다르다(w = 3, 2). 논문 기본값은 w = 2이고 위 행의 w = 3은 논문에서 확인되지 않는다. 외우지 말고 기본값 2를 기억한다.
- **MM-DiT는 cross-attention이 아니라 joint(self) attention**이다. Syncphony는 오디오 cross-attention, JAM-Flow는 joint attention이므로 정보 흐름이 단방향 대 양방향이다.
- **Syncphony는 오디오를 생성하지 않는다.** 입력 오디오를 영상에 합친다. JAM-Flow의 모션은 영상 latent가 아니라 **입 keypoint**(21개 중 4개)이고 영상은 LivePortrait가 렌더링한다. 오디오는 mel-spectrogram으로 생성해 Vocos로 파형을 복원한다.
- **시간 해상도 차이는 RoPE가 아니라 data loader/인코더가, 표현 공간 차이는 linear(projector)가 맞춘다.** RoPE는 "같은 시각 = 같은 위치 번호"만 맡는다.
- **기존 sync 지표의 음의 상관은 2개**(RelSync, AlignSync)다. 교수는 "하나는 0, 하나는 음"이라고 했지만 슬라이드 표와 다르다.
- **"높은 정량 점수"는 전 열 1등이 아니다.** TheGreatestHits에서 FID, IA, IT는 다른 모델이 앞선다(p29).
- **CycleSync는 파형 비교가 아니라 피크(onset) 시각 비교**다. 소리 자체는 달라도 되고 타이밍 구조가 맞는지를 본다.
- **두 마스크는 같은 모양이 아니고**(모션 로컬, 오디오 글로벌) 각 스트림이 **자기 query 행에서만** 쓴다. p42의 더빙 영상은 라벨이 외부 서비스라 JAM-Flow의 결과라고 단정할 수 없다.

### 직접 풀어 보기

계산 문제 다섯 개다. 먼저 손으로 풀고 풀이와 맞춰 본다.

**문제 1 (단위).** 44.1 kHz 오디오를 25fps 영상에 맞추면 프레임 하나당 샘플은 몇 개인가? 24 kHz, hop 256인 mel은 5초에 프레임이 몇 개이고, 모션 25fps의 5초는 토큰이 몇 개인가?
*풀이.* 44,100 / 25 = **1,764**개. mel은 24,000 / 256 = 93.75프레임/초이므로 5초는 약 **469**개(468.75). 모션은 25 x 5 = **125**개다. 길이가 다르므로 위치 번호를 그대로 쓰면 같은 시각이 다른 번호를 받는다.

**문제 2 (ASG와 w 변환).** v_full = [1.0, 0.5], v_off = [0.6, 0.4], w = 3일 때 ṽ는? 이 w를 비율형 CFG 표기로 바꾸면?
*풀이.* ṽ = 4[1.0, 0.5] - 3[0.6, 0.4] = [4.0 - 1.8, 2.0 - 1.2] = **[2.2, 0.8]**. 검산: [1.0, 0.5] + 3[0.4, 0.1] = [2.2, 0.8]. w_(1+w형) = w_(비율형) - 1이므로 비율형으로는 w = **4**다.

**문제 3 (Motion-aware 가중치).** lambda = 1이다. 어떤 위치의 latent 값이 앞 프레임에서 0.30, 지금 프레임에서 0.55이다. 이 위치의 가중치와, 움직임이 없는 위치의 가중치를 구하라.
*풀이.* m = 0.55 - 0.30 = 0.25이므로 가중치 1 + 1 x 0.25² = **1.0625**. 움직임이 없으면 m = 0이라 가중치 **1**(원래 loss와 같다). 가중치는 항상 1 이상이다.

**문제 4 (Aligned RoPE).** 모션 토큰이 L_m = 125개, 오디오 토큰이 L_a = 500개이고 L_ref = 500이다. 모션 토큰 50번과 같은 회전각을 받는 오디오 토큰 번호는?
*풀이.* 모션의 위치는 (50/125) x 500 = 200이다. 오디오는 (p/500) x 500 = p이므로 p = **200**번이다. 같은 시각이면 같은 각도를 받는다.

**문제 5 (마스크 key 개수).** 모션 8개 + 오디오 8개 토큰, 국소 반경 r = 1일 때, 모션 query 0번(맨 앞)과 오디오 query 한 개가 볼 수 있는 key 개수는?
*풀이.* 모션 query 0번은 모션 {0, 1}과 오디오 {0, 1}로 **4개**(경계 토큰). 가운데 모션 토큰은 6개다. 오디오 query는 오디오 전부 8개 + 같은 시각 모션 1개 = **9개**다(전역 대 국소의 비대칭).


## 용어집

| 용어 | 설명 |
|---|---|
| A2V / Audio-to-Video | 소리(+텍스트, +첫 프레임)를 조건으로 받아 소리와 박자가 맞는 영상을 만드는 과업 |
| V2A / Video-to-Audio | 영상을 보고 그에 맞는 소리를 만드는 과업. CycleSync가 소리를 되살리는 데 쓴다 |
| Sync(동기화(synchronization)) | 소리 사건(시작, 끝, 피크)과 영상 속 움직임이 같은 시점에 일어나는 것 |
| Latent | VAE 같은 인코더로 압축한 작은 숫자 묶음(텐서). 생성 모델은 원본 대신 이 압축본 위에서 일한다 |
| Flow matching | 노이즈에서 데이터로 가는 직선 길을 따라 점을 옮기는 속도(velocity)를 배우는 생성 방식. 목표 x_1 - x_0 |
| Velocity | flow matching이 맞히려는 값. 점이 어느 쪽으로 얼마나 빨리 가는지를 자리마다 적은 화살표 지도(벡터장) (u_t, v_theta) |
| Score | log 확률밀도를 x로 미분한 값(gradient). 데이터가 더 흔한 쪽을 가리키는 화살표다 (∇_x log p) |
| DiT | Diffusion Transformer. Transformer로 노이즈를 걷어 내는 모델 |
| MM-DiT | 모달리티(소리, 영상 같은 종류)마다 따로 길(stream)을 두고 joint attention으로 섞는 multimodal DiT |
| Attention (Q, K, V) | q와 k가 얼마나 닮았는지로 점수를 매겨 v를 섞어 담는(가중합) 연산 |
| Cross-attention | Q = 만들고 있는 쪽, K/V = 조건으로 주는 쪽. 정보가 한 방향으로만 흐른다 |
| Joint attention | 두 모달리티의 토큰을 한 줄로 이어 붙여 한 번에 self-attention을 한다. 정보가 양방향으로 흐른다 |
| RoPE | Rotary Positional Embedding. 위치에 따라 feature 벡터를 돌린다. 그러면 점수가 두 토큰의 위치 차이로만 정해진다 |
| Audio RoPE | Syncphony에서 오디오 key에 영상과 같은 시간 규칙의 RoPE를 걸어 같은 시각끼리 짝이 되게 한다 |
| Aligned RoPE | JAM-Flow에서 토큰 수가 다른 오디오와 모션의 위치를 (p/L) x L_ref로 같은 눈금에 맞춰 정렬 |
| Motion-aware Loss | 정답의 인접 프레임 latent 차이(움직임)로 오차를 원소마다 다르게 가중하는 추가 flow matching 항 |
| Guidance | 조건을 더 잘 따르게 하려고, 샘플링할 때 출력을 일부러 키우는 기법 |
| Classifier guidance | 별도 분류기가 알려 주는 gradient로 생성 방향을 이끈다 |
| Implicit classifier | 조건부 / 무조건 diffusion 모델의 비율 p(z\|c)/p(z)가 분류기 대신 일한다 |
| Classifier-free guidance (CFG) | 조건 출력과 무조건 출력을 선형결합(비율로 섞기)한다. 무조건 = 조건을 비운 같은 모델 |
| Audio Sync Guidance (ASG) | full 모델과, 오디오 층을 건너뛴 off-sync 모델의 출력 차이를 키운다 |
| Off-sync model | ASG에서 오디오 cross-attention 층을 건너뛴 모델. 외형은 같고 싱크만 어긋난 출력이 나온다 |
| CycleSync | 영상을 만들고(A2V), 그 영상에서 소리를 되살린(V2A) 뒤, onset 피크 시각을 비교해 sync를 재는 지표 |
| Onset / Peak | 소리가 새로 시작하는 순간의 세기 / 그 신호의 봉우리 |
| AV-Align, RelSync, AlignSync | 기존 sync 지표들. 사람의 평가와 맞지 않는다(슬라이드 p26-28) |
| LSE-C, LSE-D | SyncNet 계열 립싱크 지표(신뢰도는 높을수록, 거리는 낮을수록 좋음) |
| Pyramid Flow | Syncphony가 바탕으로 쓰는 사전학습(pretraining) I2V backbone(논문). 영상을 chunk 단위로 이어서 생성(autoregressive)한다 |
| Selective fusion | 층의 절반에서만 joint attention으로 섞고, 나머지 절반은 모달리티별 전용 branch로 둔다 |
| Asymmetric masks | 모션은 가까운 곳만(로컬), 오디오는 전체를(글로벌) 보게 하는 attention 마스크 |
| Inpainting loss | 일부를 가리고 **가려진 위치만** flow matching loss를 준다. 보이는 부분은 조건으로 쓴다 |
| Mel-spectrogram | 시간 x mel 주파수 대역마다 소리 세기를 적은 2차원 표. 생성한 뒤 vocoder로 파형을 되살린다 |
| Vocos | mel-spectrogram을 실제 소리 파형으로 바꾸는 vocoder(슬라이드의 Vocos Decoder) |
| LivePortrait | keypoint(얼굴 좌표)로 얼굴 영상을 그려 내는(렌더링) 사전학습(pretraining) 모델(슬라이드의 LivePortrait Decoder) |
| Keypoint (표정 변형 e) | 얼굴 랜드마크(특징점) 좌표. 21개 중 입 4개를 사용 |
| F5-TTS | JAM-Flow의 Audio-DiT가 처음 가중치를 물려받는 flow matching 기반 TTS(논문) |
| FID / FVD | 만든 결과가 실제와 얼마나 다른지 재는 거리. 프레임 단위(FID) / 영상 단위(FVD) |
| IA / IT | 오디오와 이미지 / 텍스트와 이미지가 얼마나 닮았는지 잰 값(ImageBind / CLIP) |
| AVSync15, TheGreatestHits | Syncphony의 평가 데이터셋(논문) |
| CelebV-Dub | JAM-Flow의 학습(training) 데이터(논문) |
| Sampling rate | 1초에 소리를 잰 횟수(예: 16 kHz, 24 kHz, 44.1 kHz) |
| Hop length | 스펙트로그램(spectrogram)에서 측정 창을 한 번에 옆으로 미는 샘플 수. JAM-Flow는 256(24 kHz에서 mel 프레임 93.75개/초) |
| Codec 토큰 | 신경망 오디오 코덱이 파형을 코드북 번호의 나열로 압축한 이산(띄엄띄엄한) 표현(이 장의 본 모델은 쓰지 않음) |
| HuBERT / DenseAV | 정답표 없이 스스로 배운 오디오 인코더 / 오디오와 영상 feature를 짝지어 대조학습한 모델(Syncphony의 오디오 인코더) |
| 3D VAE | 시간과 공간을 한꺼번에 압축하는 영상용 VAE. Pyramid Flow는 8 x 8 x 8 |
| Latent frame | 압축된 시간 한 칸. 원래 프레임 한 장이 아니라 약 8장 분량 |
| Filler token | F5-TTS가 텍스트를 mel과 같은 길이로 맞출 때 채우는 빈 토큰 |
| V2V / I2V (JAM-Flow) | 원본 영상 프레임을 순차로 warping / 첫 이미지만 warping |
| γ (JAM-Flow) | 모션과 오디오 branch가 공유하는 CFG 세기(기본 2) |
| CFM | Conditional Flow Matching. 조건부 확률 경로로 쓰는 flow matching 학습(training) 식(CFG와 다름) |
| WER | 단어 오류율. 만든 음성을 받아 적었을 때 단어가 얼마나 틀리는지 재는, TTS의 알아듣기 지표 |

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

## 부록: 읽기 안내

이 부록은 장의 맨 앞에 있던 읽기 안내(태그 설명, 슬라이드와 절의 대응, 학습 목표 등)를 내용 그대로 옮겨 모은 것이다. 본문을 읽는 데 꼭 필요하지 않으므로 필요할 때 찾아본다.

### 이 장의 성격과 독자 가정

이 장은 Week 10 강의(2026-11-02, 월) 한 회차의 슬라이드 43쪽을 **한 장씩** 따라가며 설명하는 교재다. 슬라이드 그림을 먼저 보여 주고, 바로 아래에서 상자와 화살표가 무엇을 뜻하는지 풀어 쓴다. 슬라이드에 없는 세부(구조의 정확한 순서, 숫자, 수식)는 두 논문 원문(Syncphony, arXiv 2509.21893 / JAM-Flow, arXiv 2506.23552)과 그 논문이 인용한 작업(Pyramid Flow, F5-TTS, LivePortrait, DenseAV, AVSyncD, V-AURA 등)을 직접 읽고 보충했다. 강의 녹음은 보조 자료로만 쓰며, 교수가 강조한 대목은 `🎓 강의 메모` 상자로 짧게 적는다.

- **독자 가정**: 기계학습(machine learning), 트랜스포머, 오디오를 전혀 모른다고 가정한다. 처음 나오는 용어는 그 자리에서 풀고, 필요한 배경은 `## 기초 다지기`에 모았다. 이미 아는 부분은 건너뛰어도 된다.
- **이 장의 한 문장**: 소리에 **시간까지 정확히** 맞는 영상을 만들려면 네 가지가 필요하다. (1) 영상 토큰이 오디오 토큰의 **같은 시각**을 직접 보도록 cross-attention과 RoPE를 맞춘다. (2) 학습할 때 **움직임이 있는 곳**에 loss를 더 준다. (3) 샘플링할 때 **오디오가 만든 차이**를 키운다(Audio Sync Guidance). (4) 평가는 **영상으로 소리를 되살릴 수 있는가**(CycleSync)로 한다. 한 걸음 더 나아가면 오디오와 입 모션을 **한 모델이 같이** 만든다(JAM-Flow).
- **슬라이드**: `멀티모달및비디오 08 audio-video.pdf`(43쪽). p2-p42의 41쪽을 모두 그림으로 싣는다. 싣지 않은 쪽은 p1(표지)과 p43(끝)뿐이다.

### 출처 태그

문장 끝에 어디서 온 정보인지 표시한다(태그는 드물게만 붙인다).

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글 |
| (슬라이드 이미지) | 슬라이드의 그림, 표, 수식을 눈으로 읽은 것 |
| (논문) | 두 논문과 인용 논문 원문에서 확인한 내용 |
| (강의) | 교수가 실제로 한 말(주로 `🎓 강의 메모` 상자에 짧게 요약) |
| (일) | 일반 지식이나 필자가 직접 계산한 토이(toy) 예. 강의의 주장이 아니다 |
| (추정) | 근거가 약한 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 전사, 논문 어디에서도 확정할 수 없는 것 |

그림 태그: 슬라이드는 `p캡션`, 슬라이드를 200 dpi로 다시 잘라 낸 것은 `crop`, 논문 그림은 출처를 캡션에 적고, 필자가 직접 그린 도식은 `(일: 직접 그린 도식)`이라고 표시한다.

### 덱 구조와 이 장의 절 대응

| 슬라이드 | 내용 | 이 장의 절 |
|---|---|---|
| p2-3 | Audio-to-Video 과업과 기존 방법의 한계 | 1절 |
| p4-5 | Syncphony 개요: cross-attention + RoPE, 사전학습(pretraining) 비디오 backbone | 2절 |
| p6-8 | Motion-aware Loss (학습(training) 시 기법) | 3절 |
| p9 | Audio Sync Guidance (샘플링 시 기법) | 4절 |
| p10-22 | 가이던스 복습: conditioning, classifier guidance, classifier-free guidance | 5절 |
| p23-25 | 정성 결과(ASG 유무, Motion-aware Loss 유무) | 6절 |
| p26-28 | CycleSync | 7절 |
| p29-31 | 정량 결과, 데모, 결론 | 8절 |
| p32-42 | JAM-Flow | 9절 |

> 🎓 강의 메모: 교수는 오디오-영상 생성을 두 편 소개하면서, 시간순으로는 JAM-Flow가 먼저 나왔지만 이해하기 쉬운 순서(오디오가 입력일 뿐인 Syncphony를 먼저)로 배열했다고 밝혔다. 또 "논문 제목에서 무엇이 입력이고 무엇이 출력인지 세심하게 보라"고 반복해서 당부했다.

### 학습(training) 목표

이 장을 마치면 다음을 설명할 수 있어야 한다.

1. Audio-to-Video 과업의 입력과 출력이 무엇이고, "동기화(sync)"가 의미적 일치가 아니라 **시간적 일치**인 이유.
2. 기존 방법(크기 기반 조절, 오디오를 텍스트 자리에 투영)이 왜 세밀한 sync에 실패하는가.
3. Syncphony의 구조: 어떤 모듈이 freeze이고 어떤 모듈이 학습되는가, 오디오는 어디에 어떻게 들어가는가, RoPE는 왜 필요한가.
4. Motion-aware Loss 식을 읽고, 원래 항을 남겨 두는 이유를 숫자로 보일 수 있는가.
5. Audio Sync Guidance와 classifier-free guidance의 대응 관계, w의 표기가 슬라이드마다 다른 이유(w_new = w_old - 1), 오디오 가이던스와 텍스트 가이던스를 함께 쓰는 식.
6. CycleSync의 3단계, 그리고 기존 지표가 왜 사람의 평가와 어긋나는가(상관계수 표 읽기).
7. JAM-Flow의 구조: MM-DiT, selective fusion, aligned RoPE, asymmetric masks, inpainting loss, mel-spectrogram과 keypoint 표현.
8. 두 논문에서 "어느 모달리티가 지배하고, 시간 맞춤은 얼마나 강하게 보장되며, 무엇을 희생했는가"를 표로 비교하기.
