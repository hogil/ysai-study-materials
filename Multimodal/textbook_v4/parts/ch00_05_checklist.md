## 시험 직전 점검표

> **이 절의 성격**: 이 점검표는 필자가 각 장의 `한 쪽 요약`과 `꼭 구분할 것`을 바탕으로 만든 **개인 학습 안내**이며, 교수가 공지한 시험 범위가 아닙니다. 이 교재에서 교수의 말로 확인되는 퀴즈와 시험 관련 내용은 12장과 13장의 `시험·퀴즈 관련 강의 언급`에 가장 자세히 정리돼 있습니다(⟦12:~시험·퀴즈 관련 강의 언급⟧, ⟦13:~시험·퀴즈 관련 강의 언급⟧). 두 곳 모두 기계 전사 기준이며 퀴즈의 범위, 형식, 비중은 확정돼 있지 않습니다. 그 밖에 수업 운영 공지나 짧은 언급이 1장(⟦1:1⟧, 성적평가 슬라이드와 퀴즈 횟수), 7장(⟦7:11.5⟧, 8주차 공지 슬라이드), 8장(⟦8:1⟧, 운영 사항), 10장(⟦10:7⟧, 전사가 훼손돼 날짜와 범위를 확인할 수 없음)에 있고, 11장 부록(⟦11:~시험·퀴즈 관련 강의 언급⟧)은 해당 말을 찾지 못했다고 적었습니다. 어느 것도 출제 범위를 정하지 않습니다. 공식 공지를 따르세요.

각 장마다 세 가지를 스스로 시험해 봅니다. **정의**는 한 줄로 말할 수 있어야 하는 것, **비교**는 두 개 이상을 나란히 구분해야 하는 것, **그리기**는 빈 종이에 그리거나 식을 써 볼 수 있어야 하는 것입니다. 각 장 첫 줄의 `더 자세한 곳`은 그 장이 같은 내용을 더 자세히 정리한 곳입니다.

### 1장 점검

더 자세한 곳: ⟦1:page⟧, ⟦1:~꼭 구분할 것⟧


- [ ] **정의**: 규칙 기반 / 판별 / 생성 AI의 차이(함수의 출처, 입력, 출력, 학습이 맞추는 것). score는 확률이 커지는 방향 벡터이고 확률도 위치도 아님. 학습의 목표는 출력의 분포를 데이터의 분포와 맞추는 것.
- [ ] **비교**: diffusion 대 flow matching(학습 대상, 경로, 샘플링 step). Prompt-to-Prompt, Visual Style Prompting, ControlNet, DreamBooth 계열이 각각 무엇을 조종하고 무엇을 학습하는가.
- [ ] **그리기**: 2D 점의 직선 경로와 휜 경로. ControlNet(원래 모델 잠금 + 복사본 + zero convolution). CFG 한 줄 계산(s=3일 때 (1.0, 0.7)).

### 2장 점검

더 자세한 곳: ⟦2:page⟧, ⟦2:~꼭 구분할 것⟧


- [ ] **정의**: 속도장, flow, 확률 경로, NFE. "학습 = 속도 회귀, 샘플링 = 속도를 따라가기(ODE)". flow-based model과 flow matching은 다른 것. CFM 손실이 FM 손실과 gradient가 같은 이유.
- [ ] **비교**: DDPM / FM w/ OT / 2-rectified / conic reflow(경로, 학습 대상, 1스텝 품질, 한계). 직선화의 목적은 화질이 아니라 적은 스텝에서의 정확도.
- [ ] **그리기**: 두 정답의 평균이 최적 출력인 예(4와 0이면 2). 직선 보간 `X_t`와 정답 속도 `X_1 - X_0`. Euler 1/2/4스텝의 오차(1.47/0.47/0.21).

### 3장 점검

더 자세한 곳: ⟦3:page⟧, ⟦3:~꼭 구분할 것⟧


- [ ] **정의**: inflation, video-native, 3D causal VAE, patchify, in-context 조건, closed loop.
- [ ] **비교**: inflation 대 video-native를 네 축(latent, architecture, 이미지 prior, data)으로. open loop 대 closed loop. 조건을 "무엇 x 언제"로 정리하기. cross-attention 대 in-context.
- [ ] **그리기**: 121프레임 720p -> `[31, 90, 160, 16]`로 가는 shape 계산. factorized 대 full 3D attention이 보는 범위.

### 4장 점검

더 자세한 곳: ⟦4:page⟧, ⟦4:~꼭 구분할 것⟧


- [ ] **정의**: zero-shot(이 장에서의 정확한 뜻), Chain-of-Frames, post-training, dense 대 sparse 과제, single-pass perceiver.
- [ ] **비교**: Veo 3 zero-shot 대 GenCeption(가중치, 과제 지정 방식, 추론 step, 실패하는 곳). 두 논문의 증거가 모두 간접이라는 점.
- [ ] **그리기**: GenCeption의 입력(영상 latent, t=0)과 출력, 어떤 부분이 얼고 어떤 부분이 학습되는지.

### 5장 점검

더 자세한 곳: ⟦5:page⟧, ⟦5:~꼭 구분할 것⟧


- [ ] **정의**: 월드 모델(액션에 반응해 영상을 이어 가는 모델), closed loop, causal, real-time, 무한 길이, exposure bias, forcing.
- [ ] **비교**: 이미지 / 비디오 / 월드 모델(조건 도착 시점, 시간 구조, 평가의 초점). Cosmos 3의 Reasoner와 Generator. GameNGen, DIAMOND, Genie, PERSIST, UniState가 각각 푸는 약점.
- [ ] **그리기**: causal 삼각형 마스크와 쌍 수 계산(5프레임에서 25 대 15). 인터랙티비티 세 요건과 양방향 attention이 어기는 이유.

### 6장 점검

더 자세한 곳: ⟦6:page⟧, ⟦6:~꼭 구분할 것⟧


- [ ] **정의**: 월드 모델 = V + M(C는 포함되지 않음), 꿈(dreaming), cheating, 온도 tau, 신용 할당, 진화 전략.
- [ ] **비교**: V only / V + 은닉층 / Full(z와 h)의 점수와 파라미터. 오토인코더 대 VAE. 진짜 환경 학습 대 꿈 속 학습.
- [ ] **그리기**: V, M, C의 입력과 출력(z_t, a_t, h_t의 흐름), C의 파라미터 수 `(32 + 256) x 3 + 3 = 867`.

### 7장 점검

더 자세한 곳: ⟦7:page⟧, ⟦7:~꼭 구분할 것⟧


- [ ] **정의**: Teacher / Diffusion / Self Forcing이 학습 때 조건 자리에 넣는 것, exposure bias, KV cache, rolling KV cache, 홀리스틱 분포 매칭 loss.
- [ ] **비교**: 세 forcing(표 1), 긴 비디오 윈도우 세 방식과 비용 `O(TL^2)`, `O(L^2 + TL)`, `O(TL)`(표 2), CausVid 대 Self Forcing, 프레임별 denoising loss 대 분포 매칭 loss.
- [ ] **그리기**: 슬라이드 11, 12, 18의 조건 자리 그림(빨강, 파랑 등으로 구분), rolling KV cache가 오래된 것만 버리는 모습.

### 8장 점검

더 자세한 곳: ⟦8:page⟧, ⟦8:~꼭 구분할 것⟧


- [ ] **정의**: 정책(역할의 이름), UPDP, 역동역학, 타일링, coarse-to-fine, 잔차 RL, 물체 중심 목표.
- [ ] **비교**: UniPi 대 PhysWorld(영상의 역할, 영상 -> 행동, 보상, 한계). "usable 70%", "평균 성공 82%", "77.1%"는 서로 다른 지표.
- [ ] **그리기**: 역동역학 `a_t = f_inv(x_t, x_{t+1})`, 추적 보상과 파지 벌점 식(8)(9), 개방루프 오차 누적 `p^N`.

### 9장 점검

더 자세한 곳: ⟦9:page⟧, ⟦9:~꼭 구분할 것⟧


- [ ] **정의**: A2V, sync, Audio RoPE, Motion-aware Loss(가중치 `1 + lambda m^2`), Audio Sync Guidance(오디오 층을 건너뛴 출력), CycleSync, inpainting loss.
- [ ] **비교**: Syncphony 대 JAM-Flow, 세 가이던스(분류기, CFG, ASG), 소프트(RoPE) 대 하드(마스크) 정렬.
- [ ] **그리기**: Syncphony의 블록 0-7 얼림과 8-23 학습 + audio cross-attention 위치, ASG 식 `v_full + w(v_full - v_off)`, JAM-Flow의 MM-DiT.

### 10장 점검

더 자세한 곳: ⟦10:page⟧, ⟦10:~꼭 구분할 것⟧


- [ ] **정의**: 비전 인코더 -> connector -> LLM, 시각 토큰, CLIP의 대칭 InfoNCE, SigLIP, Q-Former, soft prompt, frozen 대 trained, 학습 3단계, M-RoPE.
- [ ] **비교**: Flamingo / BLIP-2 / LLaVA-1.5 / Qwen2-VL(이미지당 토큰, 연결 모듈, 주입 위치, freeze). 단계별 학습 대상 표. Chameleon / Transfusion / Janus / BAGEL.
- [ ] **그리기**: VLM 데이터 흐름(`X_v -> Z_v -> H_v`, 글 `H_q`, LLM), 비디오 토큰 예산(프레임당 토큰 x 프레임 수)과 줄이는 두 축.

### 11장 점검

더 자세한 곳: ⟦11:page⟧, ⟦11:~꼭 구분할 것⟧


- [ ] **정의**: VLA, 행동 chunk, 행동 토큰화(256 bin, FAST), 모방 학습의 오차 누적과 다봉성, action expert, flow matching 행동, KV cache, WAM, IDM.
- [ ] **비교**: 행동을 내는 세 방식(binning, FAST, 연속 flow), 누가 누구를 못 보는가(OpenVLA, pi0, Fast-WAM의 mask), 다섯 모델의 한 줄 비교.
- [ ] **그리기**: pi0 구조(VLM + action expert, blockwise causal mask), Fast-WAM의 5x5 mask, 학습 때만 영상 co-training하고 추론은 action only.

### 12장 점검

더 자세한 곳: ⟦12:page⟧, ⟦12:~꼭 구분할 것⟧


- [ ] **정의**: RL token(`1 x 2048`), actor와 critic, BC 정규화, sample efficiency, critical phase, 처리량, UTD, 참조 행동 dropout.
- [ ] **비교**: 모방 / VLA 전체 RL / 작은 모델 RL / RLT. Stage 1 대 Stage 2(학습되는 것, 동결되는 것). 처리량 대 성공률.
- [ ] **그리기**: 식 다섯 줄(RL token, 재구성 `L_ro`, critic 목표, `L_Q`, `L_pi`)과 RLT의 데이터 흐름(VLA 동결, 참조 chunk -> actor).

### 13장 점검

더 자세한 곳: ⟦13:page⟧, ⟦13:~꼭 구분할 것⟧


- [ ] **정의**: 명시적 / 암묵적 / hybrid 메모리, MosaicMem, WarpLatent, WarpRoPE, PRoPE, Temporal Unfold, "Out-of-Sight is not Out-of-Mind", 메모리의 다섯 질문(저장 단위, 쓰기, 읽기, 갱신, 잊기).
- [ ] **비교**: 세 메모리의 저장, 읽기, 강점, 실패 양상. ControlMLP / PRoPE / WarpLatent / WarpRoPE. 한 토큰에 카메라 4개일 때 세 선택지(대표 하나, 평균, 전부 유지).
- [ ] **그리기**: 워핑 좌표 식(2)을 소스 카메라 -> 세계 -> 목표 카메라 -> 이미지 평면 순서로 읽기, PRoPE의 `D` 구조(위 절반 카메라 투영, 아래 절반 2D RoPE).

### 전체를 가로지르는 열 가지 질문

마지막으로 다음 질문에 막힘없이 답할 수 있는지 확인합니다. 각 질문은 위 `같은 개념이 다시 나오는 곳`의 표와 짝입니다.

1. diffusion의 score, 노이즈 예측, flow matching의 속도는 어떻게 서로 바뀌는가(1번 표).
2. latent로 압축하면 무엇을 얻고 무엇을 잃는가(2번 표).
3. causal, block-causal, blockwise causal, 5x5 mask는 각각 누가 누구를 못 보게 하는가(3번 표).
4. 조건을 cross-attention으로 넣을 때와 토큰을 이어 붙일 때와 joint attention일 때 정보의 방향과 비용은 어떻게 다른가(4번 표).
5. RoPE가 시간, 카메라, 오디오 정렬에 어떻게 변형되어 쓰이는가(5번 표).
6. KV cache는 추론에서만 쓰이는가, 학습에서도 쓰이는가, 메모리로서의 한계는 무엇인가(6번 표).
7. 학습 때 조건과 추론 때 조건이 다르면 어떤 오차가 쌓이고 누가 그것을 다루는가(9번 표).
8. 모방 학습의 약점은 무엇이고 RL은 어디에 얹히는가(10번 표).
9. 월드 모델의 정의와 closed loop는 3, 5, 6, 8, 11, 13장에서 어떻게 달라지는가(11번 표).
10. 무엇을 얼리고 무엇을 학습하는가가 각 모델의 강점과 실패를 어떻게 결정하는가(13번 표, 모델 비교 표).
