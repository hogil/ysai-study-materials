
## 10. 두 논문 비교

### 10.1 비교의 관점

두 논문은 같은 연구실의 작업이고 둘 다 "오디오와 영상이 같은 시간축을 공유한다"는 사실을 쓰지만 **문제 설정이 다르다**. Syncphony는 오디오를 **입력**으로 받아 일반 소리(개 짖음, 볼링, 타격 등)에 맞는 영상을 만든다. JAM-Flow는 **음성과 얼굴 모션**을 한 모델이 함께 만든다. 아래에서는 각 설계를 (조건이 흐르는 방향, 시간 정렬 장치, 학습(training), 추론(inference), 평가)의 틀로 비교하고, 마지막으로 "무엇을 강조하고 무엇을 희생했는가"를 한 표에 모은다.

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

- **Syncphony**: 영상 latent(Q)가 자기 시각 근처의 오디오(K, V)를 보고 정보를 **가져온다**(오디오 -> 영상, 한 방향).
- **JAM-Flow**: 모션과 오디오가 한 시퀀스로 이어 붙어 서로 **주고받는다**(양방향). 단 마스크가 "누가 누구를 볼 수 있는가"를 시간 대응으로 제한한다.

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
- **RoPE 정렬**: 같은 시간의 비디오와 오디오 토큰에는 같은 만큼의 회전을 준다. 이것을 하지 않으면 영상이 오디오에 잘 맞지 않았다.
- **Motion-aware Loss**: "원래 항이 왜 필요하죠?"라는 질문(움직임이 없으면 추가 항이 0)과 "소리가 큰 곳에 움직임이 크다"는 앞선 말의 정정.
- **과업 이름을 정확히 읽는 습관**: 무엇이 입력이고 무엇이 출력인지.
- **우선순위가 낮다고 직접 말한 것**: 텍스트는 전 레이어, 오디오는 후반 레이어에 넣는 배치, w 정의에 따른 식 표기 차이, 렌더러 논문의 이름.
- **시험 관련 발언은 없다**: 녹음에는 시험 범위에 대한 명시적 발언이 없다. 마지막 인사에서 이 수업 전에 퀴즈 2를 봤다는 것만 확인된다. 이 장의 `스스로 점검`은 학습(training) 편의를 위한 필자의 구성이며 출제 예측이 아니다.

## 12. 자주 틀릴 만한 지점 (개념 정리)

1. **off-sync는 오디오를 0으로 넣은 것이 아니다**: 오디오 cross-attention 층을 건너뛴다(슬라이드 p9).
2. **Motion-aware Loss의 가중은 정답(GT) 프레임 latent 차이**로 계산한다. 예측이 아니다(슬라이드 p8).
3. **CFG의 w**: p13, p14는 (1-w)/w 형, p9, p19, p22는 (1+w)/-w 형이다. 같은 식이고 **w_(1+w형) = w_(비율형) - 1** (일).
4. **p23의 w는 하나가 아니다**: 첫 예시 w = 3, 둘째 예시 w = 2 (슬라이드 이미지). 논문의 기본값은 w = 2이고 ablation은 w = 1, 2, 4.
5. **MM-DiT는 cross-attention이 아니라 joint(self) attention**이다.
6. **JAM-Flow의 모션은 keypoint -> 렌더링**이다. 아키텍처 입력에 비디오가 없다. 입은 21개 중 4개.
7. **오디오는 mel-spectrogram으로 생성**하고 vocoder(Vocos)로 파형을 복원한다.
8. Syncphony에서 **시간 해상도 차이**는 RoPE가 아니라 data loader/인코더가 구간을 맞추고, **표현 공간 차이**는 linear(projector)가 맞춘다.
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

1. **문제**: 텍스트와 영상은 시간축이 공유되지 않고 소리 크기는 움직임 크기와 1:1이 아니어서 기존 A2V는 세밀한 싱크에 약하다.
2. **Syncphony 구조**: 영상 토큰(Q)이 **같은 시각의 오디오(K, V)** 를 RoPE로 정렬해 cross-attention으로 직접 본다. 사전학습(pretraining) backbone의 앞 블록은 얼리고 뒤 블록만 학습한다.
3. **Motion-aware Loss**: L = FM + lambda sum ‖(오차) ⊙ (정답 인접 프레임 latent 차이)‖². 가중치(weights)는 (1 + lambda m²). 원래 항을 남기는 이유는 정지 구간에서 0이 되지 않게 하려는 것.
4. **Audio Sync Guidance**: v~ = (1+w) v_full - w v_off. off-sync = **오디오 층을 skip**(0 입력 아님). 학습(training) 추가 없음. w는 예시마다 다르다(슬라이드 w = 3, 2 / 논문 기본 2).
5. **가이던스 계보**: 분류기 gradient -> 암묵적 분류기 p(z|c)/p(z) -> CFG (조건/무조건 선형결합) -> ASG (full/off-sync 선형결합). w_new = w_old - 1.
6. **CycleSync**: 생성 영상에서 V2A로 소리를 복원해 **피크 시각**을 원본과 비교. 사람과의 상관 0.486, 기존 지표는 0.043 / -0.623 / -0.625.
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
| vocoder | 보코더(음성 합성 복원기) | 멜 스펙트로그램(mel-spectrogram) 등의 표현을 파형으로 변환한다. |
| latent representation | 잠재 표현(latent representation) | 원본을 압축해 모델이 처리하기 쉬운 공간에 나타낸 표현이다. |
| diffusion / flow matching | 확산 / 흐름 정합(flow matching) | 노이즈에서 데이터로 생성하는 모델 계열 / 확률 경로를 따라 이동하는 속도장(velocity field)을 학습하는 방법이다. |
| velocity field | 속도장(velocity field) | 각 시간과 위치에서 생성 상태가 움직일 방향과 크기를 나타낸다. |
| cross-attention / joint attention | 교차 어텐션(cross-attention) / 공동 어텐션(joint attention) | 한 스트림의 질의가 다른 스트림을 참조 / 두 스트림의 토큰이 함께 어텐션(attention)을 계산한다. |
| attention mask | 어텐션 마스크(attention mask) | 토큰 사이에 정보를 주고받을 수 있는 관계를 제한한다. |
| rotary positional embedding (RoPE) | 회전 위치 임베딩(rotary positional embedding) | 위치에 따라 질의와 키를 회전해 상대 위치 정보를 반영한다. |
| Audio RoPE / Aligned RoPE | 오디오 회전 위치 임베딩(rotary positional embedding) / 정렬된 회전 위치 임베딩 | 각각 Syncphony와 JAM-Flow에서 서로 다른 모달리티의 시간 위치를 대응시키는 장치다. |
| motion-aware loss | 움직임 인지 손실(motion-aware loss) | 움직임이 있는 부분에 가중치(weights)를 주어 학습(training) 시 시간적으로 중요한 오차를 강조한다. |
| classifier-free guidance (CFG) | 분류기 없는 가이던스(classifier-free guidance) | 조건부 출력과 무조건부 출력의 차이를 이용해 조건을 따르는 방향을 조절한다. |
| Audio Sync Guidance (ASG) | 오디오 동기화 가이던스(audio sync guidance) | 오디오 조건을 쓰는 출력과 오디오 층을 건너뛴 출력의 차이를 이용해 동기화(synchronization) 영향을 강화한다. |
| onset / peak | 음 시작점 / 피크(봉우리) | 소리가 시작되는 시점 / 신호가 국소적으로 가장 큰 지점이다. |
| CycleSync | 사이클싱크(순환 동기화(synchronization) 지표) | 생성 영상을 V2A로 소리로 복원한 뒤 원래 소리와 사건 시점을 비교한다. |
| selective fusion / asymmetric masks | 선택적 융합(selective fusion) / 비대칭 마스크(asymmetric masks) | 일부 층에서만 모달리티를 융합 / 스트림마다 허용하는 시간적 참조 범위를 다르게 둔다. |
| inpainting / keypoint | 인페인팅(가린 부분 복원) / 핵심점 | 관측된 부분을 조건으로 가린 부분을 생성 / 얼굴 등에서 움직임을 나타내는 좌표다. |

### 서술형 연습과 답안 예시

**1. Syncphony와 JAM-Flow의 과업과 정보 흐름을 비교하라.** Syncphony는 주어진 오디오를 조건으로 영상 잠재 표현(latent representation)을 생성하는 오디오-영상 모델이다. 영상 질의가 오디오 키와 값을 참조하므로 오디오는 생성할 영상에 영향을 주는 조건이다. 반면 JAM-Flow는 오디오와 얼굴 모션을 함께 모델링하고 공동 어텐션(joint attention)을 통해 정보를 주고받는다. 따라서 두 모델을 비교할 때에는 생성 대상과 조건의 역할부터 구분해야 한다.

**2. 시간 정렬과 어텐션 마스크(attention mask)는 각각 어떤 역할을 하는가?** 정렬된 RoPE는 같은 시각에 해당하는 토큰에 대응하는 위치 정보를 부여하여 시간 관계를 학습하기 쉽게 한다. 반면 마스크는 허용되지 않은 토큰 쌍의 어텐션(attention)을 직접 차단한다. 위치 정보가 시간 일치를 자동으로 보장하는 것은 아니며, 마스크는 허용 범위를 명시적으로 제한한다.

**3. Motion-aware loss와 ASG의 차이를 설명하라.** Motion-aware loss는 학습(training) 단계에서 움직임이 있는 영역의 예측 오차를 더 강조한다. ASG는 추론(inference) 단계에서 오디오 조건의 영향을 비교·증폭하여 생성 방향을 조정한다. 둘 다 동기화(synchronization) 개선을 겨냥하지만 적용 시점과 조절 대상이 다르다.

**4. CycleSync가 필요한 이유와 한계를 설명하라.** 기존 동기화(synchronization) 지표가 눈에 띄는 움직임을 실제 소리와의 일치보다 높게 평가할 수 있으므로, CycleSync는 생성 영상에서 소리를 복원하고 원래 소리의 사건 시점과 비교한다. 다만 결과는 사용한 영상-오디오 복원 모델과 검출 가능한 사건에 영향을 받으므로 모든 종류의 동기화를 완벽하게 보증하지 않는다.

## 용어집

| 용어 | 설명 |
|---|---|
| A2V / Audio-to-Video | 오디오(+텍스트, +첫 프레임)를 조건으로 시간 동기화된 영상을 생성하는 과업 |
| V2A / Video-to-Audio | 영상으로부터 오디오를 생성하는 과업. CycleSync가 복원에 사용 |
| Sync(동기화(synchronization)) | 오디오 사건(시작, 끝, 피크)과 영상 속 움직임의 시점이 맞는 것 |
| Latent | VAE 같은 인코더로 압축한 작은 텐서. 생성 모델은 latent 위에서 작동 |
| Flow matching | 노이즈에서 데이터로 가는 직선 경로의 velocity를 배우는 생성 방식. 목표 x_1 - x_0 |
| Velocity | flow matching이 예측하는 "지금 어느 방향으로 얼마나 움직이나"의 벡터장 (u_t, v_theta) |
| Score | log 확률밀도의 x에 대한 gradient (∇_x log p) |
| DiT | Diffusion Transformer. Transformer로 노이즈 제거 |
| MM-DiT | 모달리티별 stream + joint attention을 쓰는 multimodal DiT |
| Attention (Q, K, V) | q와 k의 유사도로 v를 가중합하는 연산 |
| Cross-attention | Q = 생성 대상, K/V = 조건. 한 방향 정보 흐름 |
| Joint attention | 두 모달리티 토큰을 이어 붙여 한 번에 self-attention. 양방향 |
| RoPE | Rotary Positional Embedding. 위치에 따라 feature 벡터를 회전. 점수가 위치 차의 함수 |
| Audio RoPE | Syncphony에서 오디오 key에 영상과 같은 시간 규칙의 RoPE를 걸어 정렬 |
| Aligned RoPE | JAM-Flow에서 길이가 다른 오디오와 모션 토큰의 위치를 (p/L) x L_ref로 정규화해 정렬 |
| Motion-aware Loss | 정답의 인접 프레임 latent 차이로 오차를 원소별 가중하는 추가 flow matching 항 |
| Guidance | 조건 충실도를 높이려고 샘플링 시 출력을 인위적으로 증폭하는 기법 |
| Classifier guidance | 별도 분류기의 gradient로 생성 방향을 유도 |
| Implicit classifier | 조건부/무조건 diffusion 모델의 비율 p(z\|c)/p(z)로 분류기 역할 수행 |
| Classifier-free guidance (CFG) | 조건/무조건 출력의 선형결합. 무조건 = 조건을 비운 같은 모델 |
| Audio Sync Guidance (ASG) | full 모델과 오디오 층을 건너뛴 off-sync 모델의 출력 차이를 증폭 |
| Off-sync model | ASG에서 오디오 cross-attention 층을 skip한 모델. 외형은 같고 싱크만 어긋남 |
| CycleSync | A2V -> V2A 복원 -> onset 피크 시각 비교로 sync를 재는 지표 |
| Onset / Peak | 소리가 새로 시작하는 순간의 세기 / 그 신호의 봉우리 |
| AV-Align, RelSync, AlignSync | 기존 sync 지표. 사람의 평가와 어긋남(슬라이드 p26-28) |
| LSE-C, LSE-D | SyncNet 계열 립싱크 지표(신뢰도 높을수록, 거리 낮을수록 좋음) |
| Pyramid Flow | Syncphony의 사전학습(pretraining) I2V backbone(논문). autoregressive chunk 생성 |
| Selective fusion | 층의 절반만 joint attention, 나머지는 모달리티 전용 branch |
| Asymmetric masks | 모션은 로컬, 오디오는 글로벌 attention 마스크 |
| Inpainting loss | 일부를 가리고 **가려진 위치만** flow matching loss. 보이는 부분은 조건 |
| Mel-spectrogram | 시간 x mel 주파수 대역의 소리 세기 2차원 표현. 생성 후 vocoder로 파형 복원 |
| Vocos | mel-spectrogram을 파형으로 바꾸는 vocoder(슬라이드의 Vocos Decoder) |
| LivePortrait | keypoint로 얼굴 영상을 렌더링하는 사전학습(pretraining) 모델(슬라이드의 LivePortrait Decoder) |
| Keypoint (표정 변형 e) | 얼굴 랜드마크 좌표. 21개 중 입 4개를 사용 |
| F5-TTS | JAM-Flow의 Audio-DiT가 초기화되는 flow matching 기반 TTS(논문) |
| FID / FVD | 프레임 / 영상 단위 생성 분포 거리 |
| IA / IT | 오디오-이미지 / 텍스트-이미지 유사도(ImageBind / CLIP) |
| AVSync15, TheGreatestHits | Syncphony의 평가 데이터셋(논문) |
| CelebV-Dub | JAM-Flow의 학습(training) 데이터(논문) |
| Sampling rate | 1초에 소리를 잰 횟수(예: 16 kHz, 24 kHz, 44.1 kHz) |
| Hop length | 스펙트로그램(spectrogram)에서 창을 한 번에 미는 샘플 수. JAM-Flow는 256(24 kHz에서 mel 프레임 93.75개/초) |
| Codec 토큰 | 신경망 오디오 코덱이 파형을 코드북 번호열로 압축한 이산 표현(이 장의 본 모델은 쓰지 않음) |
| HuBERT / DenseAV | 자기지도 오디오 인코더 / 오디오와 영상 feature를 대조학습한 모델(Syncphony의 오디오 인코더) |
| 3D VAE | 시간과 공간을 함께 압축하는 영상 VAE. Pyramid Flow는 8 x 8 x 8 |
| Latent frame | 압축된 시간 한 칸. 원래 프레임 한 장이 아니라 약 8장 분량 |
| Filler token | F5-TTS가 텍스트를 mel과 같은 길이로 맞출 때 채우는 빈 토큰 |
| V2V / I2V (JAM-Flow) | 원본 영상 프레임을 순차로 warping / 첫 이미지만 warping |
| γ (JAM-Flow) | 모션과 오디오 branch가 공유하는 CFG 세기(기본 2) |
| CFM | Conditional Flow Matching. 조건부 확률 경로로 쓰는 flow matching 학습(training) 식(CFG와 다름) |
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

## 부록: 읽기 안내

이 부록은 장의 맨 앞에 있던 읽기 안내(태그 설명, 슬라이드와 절의 대응, 학습 목표 등)를 내용 그대로 옮겨 모은 것이다. 본문을 읽는 데 꼭 필요하지 않으므로 필요할 때 찾아본다.

### 이 장의 성격과 독자 가정

이 장은 Week 10 강의(2026-11-02, 월) 한 회차의 슬라이드 43쪽을 **한 장씩** 따라가며 설명하는 교재다. 슬라이드 그림을 먼저 보여 주고, 바로 아래에서 상자와 화살표가 무엇을 뜻하는지 풀어 쓴다. 슬라이드에 없는 세부(구조의 정확한 순서, 숫자, 수식)는 두 논문 원문(Syncphony, arXiv 2509.21893 / JAM-Flow, arXiv 2506.23552)과 그 논문이 인용한 작업(Pyramid Flow, F5-TTS, LivePortrait, DenseAV, AVSyncD, V-AURA 등)을 직접 읽고 보충했다. 강의 녹음은 보조 자료로만 쓰며, 교수가 강조한 대목은 `🎓 강의 메모` 상자로 짧게 적는다.

- **독자 가정**: 기계학습(machine learning), 트랜스포머, 오디오를 전혀 모른다고 가정한다. 처음 나오는 용어는 그 자리에서 풀고, 필요한 배경은 `## 기초 다지기`에 모았다. 이미 아는 부분은 건너뛰어도 된다.
- **이 장의 한 문장**: 소리에 **시간까지 정확히** 맞는 영상을 만들려면 (1) 영상 토큰이 오디오 토큰의 **같은 시각**을 직접 보도록 cross-attention과 RoPE를 맞추고, (2) 학습할 때 **움직임이 있는 곳**에 loss를 더 주고, (3) 샘플링할 때 **오디오가 만든 차이**를 증폭하고(Audio Sync Guidance), (4) 평가는 **영상으로 소리를 되살릴 수 있는가**(CycleSync)로 한다. 한 걸음 더 나아가면 오디오와 입 모션을 **한 모델이 같이** 만든다(JAM-Flow).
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
