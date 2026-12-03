# Multimodal Week 10 정리 — Audio-Video 모델 (Syncphony, JAM-Flow)

- 슬라이드: `멀티모달및비디오 08 audio-video.pdf` (43쪽) / 녹취: week10_lecture_transcript.md (61분, 슬라이드 p.2 설명 도중부터 녹음; 수업 전 퀴즈 2는 녹음에 없음)
- 약칭: [AV] = 08 audio-video.pdf. CLOVA 오인식(예: Syncphony→"싱크 포니", JAM-Flow→"잼 플로우", CycleSync→"사이클 싱크") 문맥 교정.

## 1. 【최우선】 녹취록 ↔ 슬라이드 매칭표

| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:00~01:06 | Audio-to-Video 과업: 오디오와 시간적으로 동기화된 비디오 생성(개가 짖는 횟수/타이밍, 볼링공 굴러 핀 치는 순간) | [AV] p.2 (Task: Audio-to-Video Generation) |
| 01:06~02:21 | 과업 이름의 암묵적 가정: 실제로는 audio+text → video지만 텍스트는 당연히 들어가므로 "audio-to-video"라 부름. 입력/출력을 정확히 볼 것 | [AV] p.2 |
| 02:21~05:09 | **기존 방법의 한계**: (1) 소리 크기(magnitude) 기반 움직임 조절 — 병으로 책상을 치면 멈추는 순간에 소리가 나므로 크기≠움직임 (2) 오디오를 텍스트 자리에 넣는 audio-to-text projection — 텍스트와 비디오는 시간축을 공유하지 않아 세밀한 시간 구조 표현 불가. 사자 으르렁 예시: 연속된 소리인데 움직임은 다를 수 있음(not 1-to-1) | [AV] p.3 (Existing works, magnitude-based, audio-to-text projections, lions roaring) |
| 05:09~07:27 | Syncphony 입출력/구조: 노이즈 비디오 + 텍스트 + 오디오 조건 → 비디오. 텍스트는 모든 레이어, 오디오는 후반 레이어에만 입력(중요하지 않다고 언급). 긴 비디오는 이전 출력을 다음 입력으로 autoregressive하게 이어 생성 | [AV] p.4~5 (Overview of Syncphony) |
| 07:27~14:52 | **Cross-attention + RoPE**: 생성할 비디오=Query, 오디오(텍스트)=Key/Value. RoPE=위치를 concat하지 않고 feature 벡터를 위치별로 회전. 비디오 프레임과 오디오 chunk를 **시간 기준으로 정렬해 같은 RoPE 값**(예: 25fps → 0.04초 단위 4개 chunk에 0,1,2,3) 부여 → 같은 시간 토큰끼리 similarity 최대. RoPE 없으면 sync 붕괴 | [AV] p.4~5 ("apply cross-attention with RoPE", "Without RoPE, temporal sync collapses") |
| 14:52~16:19 | 사전학습 비디오 backbone(DiT)로 초기화, 초반 레이어는 freeze·후반만 학습. 오디오는 audio projector를 거쳐 후반 레이어에서 비디오 latent와 만남 | [AV] p.4~5 ("build a synchronized pipeline on top of a pretrained video backbone") |
| 16:19~18:43 | 일반 diffusion/flow matching loss만으로는 sync 불량 → **두 기법**: 학습 시 Motion-aware Loss, 샘플링 시 Audio Sync Guidance. 움직임이 있는 곳은 중요한 순간이므로 loss를 더 크게 | [AV] p.5~7 (Training with standard loss alone does not yield sync; two core methods; Observation: movements are localized) |
| 19:02~24:37 | Q&A: 비디오·오디오 feature가 다른 건 RoPE가 아니라 linear layer(공통 공간으로 매핑)가 처리; 시간 맞춰 자르기는 data loader/인코더(비디오 0.04초, 오디오 44.1kHz 등) 몫; 특별한 loss 없이 diffusion/flow loss로 학습, "트랜스포머에 다 넣으면 알아서" | (슬라이드 없음, p.4~5 주변) |
| 24:37~26:54 | **Motion-aware Loss 수식**: 기존 flow matching loss에 (현재 프레임 latent − 이전 프레임 latent)의 제곱 크기로 가중. 움직임 크면 loss 증폭, 정지 구간은 기존 loss만 유지(항상 0이 되는 것 방지 위해 원래 항도 필요) | [AV] p.8 (difference of GT frame latents, reweight a motion on the original loss) |
| 26:54~36:44 | **Audio Sync Guidance** (교수가 "진짜 중요한 건데"라며 강조): 오디오 layer를 skip한 off-sync 모델의 velocity와 full 모델의 velocity를 선형결합(1+w, −w). 배경으로 classifier guidance(별도 classifier의 gradient) → classifier-free guidance(베이즈 정리로 p(c\|z) ∝ p(z\|c)/p(z), 조건/무조건 모델의 선형결합이 implicit classifier gradient) 복습. 무조건 입력 = 빈 문자열(∅) | [AV] p.9 (Audio Sync Guidance) 및 p.10~22 (guidance 복습: p.16~17 Classifier-guidance, p.18 implicit classifier, p.19~20 linear combination, p.21~22 Classifier-free guidance) |
| 36:54~37:37 | Q&A: 오디오는 입력, 비디오만 생성하여 합침. 진짜 멀티모달 동시 생성은 다음 논문(JAM-Flow) | (슬라이드 없음) |
| 37:37~39:19 | 결과 비교: Audio Sync Guidance 없으면 움직임 이상, 오디오 레이어를 안 쓰면 제멋대로, Motion-aware loss 없으면 소리 끝난 뒤에도 움직임(개구리 울음주머니/사자 입) | [AV] p.23~25 (Results: well targeted, properly initiate and terminate motion in sync) |
| 39:19~44:00 | **평가 지표**: 기존 지표(AV-Align, Relative Sync 등)는 실제 싱크와 안 맞음(실제 촬영 영상 오디오를 시간 틀어놔도 엉망). 새 지표 **CycleSync**: 생성 비디오 → V2A 모델로 오디오 복원 → 입력 오디오와 **피크 위치** 일치 비교. human preference와 상관 높음(기존은 0 근처/음의 상관) | [AV] p.25~28 (existing metrics don't align, CycleSync, V2A reconstruction, highest positive correlation) |
| 44:00 | 요약: Motion-aware Loss(학습) + Audio Sync Guidance(샘플링) + CycleSync(평가) | [AV] p.29~31 (high quantitative scores, Conclusion) |
| 44:00~45:51 | JAM-Flow(Joint Audio-and-Motion Flow) 개요: 입력 유연(텍스트만/오디오만 등 조합) → 하나의 joint 모델 → 동기화된 오디오+모션. 이름에 text가 빠진 건 요즘 관례 | [AV] p.32~33 (Jamflow, overview: Flexible inputs → one joint model → synchronized speech and motion) |
| 45:51~47:52 | MM-DiT: 원래 text-to-image용. cross-attention 대신 두 모달리티 토큰을 합쳐 **joint self-attention** | [AV] p.34 (MM-DiT for text-to-image) |
| 47:52~49:06 | 오디오·모션 두 모달리티를 동시 생성하는 MM-DiT: 레이어 절반은 joint attention, 나머지는 modality별 attention | [AV] p.35~36 (Selective fusion) |
| 49:06~50:00 | Aligned RoPE: 모션/오디오 토큰의 시간 위치를 정규화해 길이가 달라도 정렬 | [AV] p.35, 37 (Aligned RoPE) |
| 50:00~54:06 | **Asymmetric attention masks**: 시간적으로 대응되는 구간끼리만 attend(오디오 초반↔모션 초반). 모션은 local(이웃 프레임), 오디오는 global context(텍스트-오디오 정렬 위치를 모르기 때문). RoPE보다 강한 강제 | [AV] p.38 (Asymmetric masks) |
| 54:13~56:25 | **Inpainting loss**: 일부 오디오/모션 토큰을 마스킹, 보이는 것은 condition, 가려진 부분만 flow matching loss | [AV] p.39 (Loss: inpainting) |
| 56:25~1:00:59 | 표현: 오디오=mel-spectrogram 생성 후 vocoder로 복원, 모션=얼굴 keypoint(전체 21개 중 입 관련 4개만 사용), LivePortrait류 사전학습 렌더러로 비디오화(교수 기억 못 함) | [AV] p.40 (Compact motion representation: 4 of 21 keypoints control the mouth) |
| 1:00:59~1:01:54 | 결과: 음성-영상 매칭, 다국어(일본어/스페인어) 립싱크 예시 | [AV] p.41~42 (Jamflow matches speech to video) |

## 2. 시험 단서
- 녹취 직전(녹음 외)에 퀴즈 2 실시(끝인사 "오늘 퀴즈 보고 수업 들으시느라 고생" 1:01:54 근처). 퀴즈 범위는 Week 9 이전(비디오/월드 모델, Physical AI 등)으로 추정.
- 26:54~29:24 / 29:24: "여기가 진짜 중요한 건데" → classifier-free guidance와 Audio Sync Guidance. 36:44 "속도는 괜찮았지만 이해는 안 괜찮으시네요" (어려운 대목).
- 11:09: "RoPE는 알아두시면 좋습니다 — 요즘 positional embedding 하면 대체로 RoPE" (수식은 다루지 않음, 개념만).
- 반대로 "중요하지 않다": 06:01 (텍스트는 전 레이어/오디오는 후반 레이어), 35:23 (w 정의에 따라 1−w+w 식이 달라지나 같은 것, "선형결합 정도만 기억"), 58:49 (렌더러 논문 이름).
- "시험", "꼭", "과제" 명시 발언은 확인되지 않음.

## 3. 핵심 개념·정의·수식
- **Audio-to-Video**: 오디오(+텍스트) 조건으로 시간 동기화된 비디오 생성. 기존 한계: magnitude 기반(크기≠움직임), audio-to-text projection(시간축 미공유).
- **Syncphony**: 사전학습 비디오 DiT 위에 audio cross-attention(Query=비디오, K/V=오디오) + **시간 정렬 RoPE**; 학습: Motion-aware Loss, 샘플링: Audio Sync Guidance; 평가: CycleSync.
- **RoPE**: 위치 정보를 feature 벡터 회전으로 부여. 같은 시간 → 같은 회전각 → Q·K 유사도 최대.
- **Motion-aware Loss**: L = L_FM + (인접 프레임 latent 차이)^2로 가중한 FM loss. 움직임 큰 곳 학습 강화.
- **Classifier-free guidance**: p(c|z) ∝ p(z|c)/p(z) → 조건 모델/무조건 모델 출력의 선형결합 (무조건 = 빈 입력 ∅). **Audio Sync Guidance**는 무조건 대신 "오디오 레이어를 skip한 off-sync 모델"을 사용: v = (1+w)·v_full − w·v_skip.
- **CycleSync**: video → V2A → audio 피크 비교.
- **JAM-Flow**: MM-DiT 기반 audio+motion 동시 생성; selective fusion(절반 레이어 joint attention), aligned RoPE, asymmetric masks(motion local/audio global), inpainting loss; mel-spectrogram(오디오), keypoint(모션, 입 4/21).

## 4. 슬라이드 vs 녹취 차이
**슬라이드엔 있으나 녹취에서 거의 안 다룸**: p.10~15 guidance 복습의 상세 수식·그림(Classifier-guidance 세부), p.23 ω=3 비교 결과 표시, 슬라이드 p.2 외부 링크(프로젝트 페이지).
**녹취에만 있고 슬라이드에 없음**: 25fps/0.04초 chunk 예시, linear layer가 모달리티 차이를 맞춘다는 Q&A, "트랜스포머에 때려넣으면 된다" 경향 언급, AV-Align 등 기존 지표가 실제 동기화 영상에서도 엉망이라는 확인 실험, "저희 연구실 논문"이라는 언급, 실제 렌더링 파이프라인(LivePortrait류, vocoder), 다국어 립싱크 예시.

## 5. 예상 문제
1. 기존 audio-to-video 방법 두 가지와 한계는? → magnitude 기반 조절(소리 크기≠움직임, 예: 책상 칠 때는 멈추는 순간에 소리) / audio-to-text projection(텍스트-비디오 시간축 미공유로 세밀한 시간 구조 표현 불가).
2. Syncphony에서 RoPE를 오디오와 비디오 사이에 어떻게 쓰고 왜 필요한가? → 같은 시간 구간의 비디오 프레임/오디오 chunk에 같은 RoPE 위치를 주어 Q-K 유사도를 최대화, 없으면 sync 붕괴.
3. Motion-aware Loss의 아이디어와 기본 loss에 원래 항을 남기는 이유는? → 인접 프레임 latent 차이가 큰 곳에 loss 가중; 움직임이 없을 때 추가 항이 0이 되어 학습이 안 되는 것을 막으려고 원래 FM loss 유지.
4. Audio Sync Guidance가 classifier-free guidance와 같고 다른 점은? → 둘 다 두 모델 출력의 선형결합으로 방향 유도; CFG는 무조건(∅) 모델 사용, 여기는 오디오 layer를 skip한 off-sync 모델 사용.
5. JAM-Flow의 구조적 장치 3가지와 asymmetric masks의 이유는? → selective fusion, aligned RoPE, asymmetric masks; 모션은 이웃 프레임만(local), 오디오는 텍스트가 어디 정렬될지 모르므로 global context.
