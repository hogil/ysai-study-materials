# 07. Forcing: Teacher Forcing, Diffusion Forcing, Self Forcing

> 출처: `멀티모달및비디오 forcing.pdf` (38p) + Week8 강의 녹취 (2026-10-19).
> 표기: 태그 없음 = 강의/슬라이드 내용. **(일)** = 일반 지식(강의에 없음). 녹취에 타임스탬프가 없어 위치는 `[W8 L줄번호]`로 쓴다.
> 슬라이드 쪽수는 `[p.N]`.

---

## 0. 한눈에 보기

| 항목 | 내용 |
|---|---|
| 목표 | DiT 비디오 디퓨전 모델(통으로 생성)에 AR(autoregressive) 능력을 주입 [p.7] |
| 이유 | DiT는 화질이 좋고 스트리밍이 나쁨, AR은 반대. "양쪽의 좋은 점을 다 가져오자" [p.8] |
| 3단계 | Teacher Forcing -> Diffusion Forcing -> Self Forcing [p.2] |
| 핵심 병목 | 학습 조건 != 샘플링 조건 (train-test mismatch), Exposure bias [p.6, 15-16] |
| Self Forcing 두 축 | (1) 학습 때 자기가 생성한 출력 사용 (2) Rolling KV cache [p.17] |
| 결과 | 17 FPS + 1초 미만 latency + 좋은 화질 [p.17] |
| 시험 | 중간고사가 8주차 다음 주로 공지됐으나 Week9에서 취소 (10절 참조) |

---

## 1. 배경: 왜 Forcing이 필요한가

### 1.1 월드 모델 복습 [p.3-5, W8 L11-19]
- 월드 모델 = 사용자 입력(화살표, 시점 변화)에 따라 **미래 비디오를 계속 만들어 가는** 모델.
- 일반 비디오 생성과 다른 점: "한 번에 비디오를 한 방에 탁 만드는 게 아니고 한 프레임 한 프레임 사용자 입력에 따라서 그다음 프레임들을 만들어내는 거" [L15].
- 한 단위씩 순서대로 만드는 것 = **autoregressive (AR)**. 이미지를 한 픽셀씩 만들던 AR 이미지 생성과 같은 계열이고, 프레임 단위로 옮긴 것이 AR 비디오 생성 [p.4-5, L19].
- 어원은 설명하지 않는다고 교수가 명시: "리그레션을 여러 번 하나 보다 정도... 엄밀하지 않은 표현" [L17].

### 1.2 문제: 학습 조건과 샘플링 조건이 다르다 [p.6, L20-27]
- 지금까지 배운 DiT 비디오 모델은 **통으로** 입력(액션 시퀀스 전체)을 주고 **통으로** 출력(비디오 전체)을 받는다. 학습도 추론도 그렇다 [L21-25].
- 월드 모델은 샘플링 때 "위 한 번 넣고, 결과 보고, 또 위 한 번 넣고..." 식으로 한 스텝씩 간다. 그런데 학습 데이터는 전체 액션 시퀀스에 대응하는 전체 비디오로 구성되어 있으니 둘이 다르다 [L26].
- 교수 말: "트레이닝 때 하고 인퍼런스 때 하고 [다르면] 제대로 동작할 리가 없겠죠" [L27].
- 슬라이드 제목: "Training condition != sampling condition" [p.6].
- 그래서 등장한 것이 forcing [L28].

### 1.3 DiT vs AR 비교 [p.7-8, L31-45]

| 관점 | DiT (전체 프레임 한 번에 denoise) | AR (순차 생성) |
|---|---|---|
| Visual fidelity(화질) | Good | Poor |
| Streaming | Poor (Slow) | Good (Fast) |
| 시간 구조 | - | 시간 매체의 인과 구조(causal structure)와 정렬 |

- 화질 차이의 이유(교수 비유): 고양이를 칠판에 그릴 때 머릿속에 전체 그림을 두고 한 번에 그리는 것(DiT)과, 순간순간 결정하며 그리는 것(AR). 아이들이 그림을 못 그리는 이유에 대해서는 "이건 제 추측입니다"라고 전제 [L34-39].
- 스트리밍 이유: 5초 비디오를 만드는 데 5초 걸린다면 DiT는 5초를 기다려야 첫 화면을 본다. AR은 "한 프레임 만들고 보내고" 라이브 스트리밍처럼 간다 [L43-45].
- **왜 처음부터 AR로 학습하지 않나**: "그렇게 하면 화질이 좋지가 않습니다. 그래서 DiT 방식 그대로 통으로 비디오를 생성하는 걸 먼저 학습시킨 다음에 걔한테 AR 능력을 주입하는 방식" [L47-49]. 이것이 forcing이 "post-training"으로 쓰이는 이유다 (6.2절).

---

## 2. 선수 지식: Causal attention과 RNN 같은 동작

### 2.1 AR 언어모델 [p.9, L53-68]
- 입력 `<start>` -> "To" 생성 -> "To"를 다음 입력으로 -> "world" 생성 ... RNN과 같은 방식 [L55].
- 트랜스포머는 self-attention이라 문장 전체 토큰이 서로 유사도를 계산한다. 그대로 두면 앞 토큰을 생성할 때 뒤쪽 토큰까지 볼 수 있어 AR 동작과 안 맞는다 [L57-61].
- 해결: **마스크**를 씌워 "과거 -> 미래 방향으로만" attend. 이것이 **causal attention** [L62-67].
- 예: "Your"를 만들 때는 Your만, "journey"는 Your+journey만, "starts"는 Your+journey+starts만 본다 (CLOVA가 "유얼/저니/스트레스"로 적은 부분, 문맥상 "Your journey starts") [L65].
- 비디오 모델에도 그대로 유효 [L68].

### 2.2 마스크가 왜 문제인가 (8~9절에서 중요) [L226-231]
- 마스크가 복잡할수록 계산 효율이 떨어진다. Self-attention 계산을 효율화하는 대표 기법이 **Flash Attention**인데 복잡한 마스크에서는 효율이 떨어진다 (교수: "제 기억에 아무튼"이라며 확신은 약하게 말함) [L228-231].

---

## 3. Teacher Forcing (TF)

### 3.1 언어모델에서의 TF [p.10, L71-83]
- 문제: 학습 데이터(위키 등)에서 "To"로 시작해 다음이 "world"인 문장이 얼마나 있겠는가? 모델이 자기 생성(To -> world -> flying)을 이어가면 데이터셋에 정답이 없어 loss를 줄 수가 없다 [L71-74].
- 해결: 모델이 "world"를 냈어도 **정답 문장의 다음 단어(예: people)를 입력**으로 넣는다 [L75-80].
- 이름 유래: "티처가 정답을 가지고 있잖아요. 그 정답을 모델한테 억지로 시키는 거죠" [L81-82]. "모델이 하는 대로 가지 말고 정답 가지고 트레이닝하는 데에 밀어넣는다" [L83].

### 3.2 비디오에서의 TF [p.11, L84-98]
- 정의 (슬라이드): "훈련할 때 이전 프레임들 컨디션에 **clean Ground truth frames**를 넣는다" [p.11, L84].
- 색 규약: 빨강 = ground truth 프레임, 초록 = 생성된 프레임 [p.11].
- 원래 모델 동작: 1번 프레임은 순수 노이즈에서 생성 -> 그 생성 프레임을 입력으로 2번을 denoise -> 1,2번으로 3번 ...
- TF 학습: 데이터셋의 clean 1번 프레임으로 2번을 만들고, clean 1,2번으로 3번을 만든다 [L87-93].
- **결합확률 식** (교수가 슬라이드 상단 식을 읽어줌) [L98]:

```
이상적:  p(x1, x2, x3) = p(x1) * p(x2 | x1) * p(x3 | x1, x2)    (x는 모델이 생성한 프레임)
TF 학습: 조건부 자리의 x1, x2 대신 "정답 프레임"이 들어간다
```
  교수: "트레이닝에서 이 정답 프레임들을 생성된 프레임 대신 써서 이게 좀 다릅니다" [L98].

### 3.3 TF의 샘플링과 학습 [p.14, L140-149]
- **샘플링**: 첫 프레임을 clean으로 두고, 다음 프레임의 노이즈 버전을 과거 프레임에 conditioning하며 denoise. 만들어진 프레임이 다시 다음 프레임 denoise의 조건이 된다 -> AR 샘플링 [L140-143].
- **학습**: 왼쪽은 전부 정답 clean 프레임. 미래 프레임 **하나**에만 노이즈를 먹여 그것을 denoise하도록 학습 [L143-145].
- **단점 (교수 지적)**: "트레이닝이 엄청 비효율적입니다. 한 프레임씩밖에 학습을 할 수가 없죠" [L148-149].
- 슬라이드 14 TF 열의 학습 그림도 마지막 프레임 하나에만 노이즈가 더해지는 구조다.

---

## 4. Diffusion Forcing (DF)

### 4.1 정의 [p.12-13, L99-113]
- TF에서 **clean 하나만 noisy로 바뀐** 것 [L99-100].
- 정의 (슬라이드): 훈련할 때 이전 프레임들 컨디션으로 **noisy ground truth frames**를 넣는다 (varying amount of noises) [p.12].
- 슬라이드 12에서 프레임 아래첨자 t가 생김. 교수: "이 t는 프레임의 t가 아니고 **denoising timestep의 t**" [L105].
- 식: 프레임 1에 t1만큼, 프레임 2에 t2만큼 노이즈를 씌운 noisy 버전이 조건이 된다 [L107-108].

### 4.2 TF와 DF(및 통 생성)의 핵심 차이: 타임스텝 [p.13, L114-121]

| | Teacher Forcing | Diffusion Forcing |
|---|---|---|
| 조건 프레임 | clean GT | noisy GT |
| 노이즈 레벨 | 조건은 clean | **프레임마다 독립 샘플링** |
| 슬라이드 표기 | - | "shared across all frames" vs "sampled independently for each frame" [p.13] |

- 교수 예시: 전체에 같은 노이즈를 쓰는 방식은 "1번 프레임에서 30 타임스텝을 썼으면 2번 프레임에서도 30, 3번에서도 30 이렇게 고정", 오른쪽(DF)은 "얘네 셋의 노이즈 세기가 다릅니다" [L119-121].

### 4.3 개념 그림 읽는 법 [p.14, L122-158]
- 슬라이드 14의 왼쪽 "Noise as Masking": 노이즈가 높을수록 정보가 가려진다. 개념 그림에서 세로 = 노이즈 세기 (위 = 순수 노이즈, 아래 = clean), 가로 = 비디오 시간 [L123-126].
- 축 화살표는 아래->위로 그려져 있으나 "생성하는 방향은 사실 위에서 아래" [L127-129]. 색이 진할수록 노이즈가 세다 [L135].

| | Full-seq. diffusion | Teacher forcing | Diffusion forcing |
|---|---|---|---|
| 샘플링 | 모든 프레임을 한 번에 위->아래로 denoise [L133-136] | 프레임 하나를 완성한 뒤 다음 프레임 [L140-143] | 프레임마다 다른 노이즈 수준에서 이전 프레임을 조건으로 denoise, 왼쪽에서 오른쪽으로 [L151-155] |
| 학습 | 모든 프레임에 같은 크기 노이즈, 중간 타임스텝 하나 샘플 [L137-139] | clean 과거 + 노이즈 낀 미래 1프레임 [L143-145] | 프레임 4개 전부에 서로 다른 크기 노이즈, 각각 이전 프레임 조건으로 **한 번에** 학습 [L155-157] |
| 효율 | - | 비효율 (프레임당 1회) | 병렬로 훨씬 효율적 [L157] |

- 교수 정리: "보통 비디오 모델 샘플링과 트레이닝, TF를 사용해서 AR을 가능하게 한 샘플링과 트레이닝, 이것의 단점을 해결하기 위해 DF가 나와서 샘플링하는 방식과 트레이닝하는 방식, 이제 이렇게 정리가 다 되신 거예요" [L158].
- DF 샘플링이 "거의 통으로도" 가능한지에 대해 교수는 "할 수 있나 모르겠네요"라고 불확실하게 말했다 [L154]. 확신할 수 있는 것은 "AR 샘플링 가능"까지.

### 4.4 구체 수치 예시: 5프레임 노이즈 레벨 비교
아래 숫자는 **설명용 가상값**이다 (슬라이드 수치 아님, 일). 노이즈 레벨은 0 = clean, 1000 = 순수 노이즈 스케일로 가정.

| 방식 | F1 | F2 | F3 | F4 | F5 | 설명 |
|---|---|---|---|---|---|---|
| Full-seq diffusion | 600 | 600 | 600 | 600 | 600 | 모두 같은 t (shared) [p.13] |
| Teacher Forcing | 0 | 0 | 0 | 0 | 600 | 과거 4개는 clean GT 조건, denoise 대상은 마지막 한 프레임 |
| Diffusion Forcing | 130 | 870 | 400 | 20 | 660 | 프레임마다 독립 샘플 [p.13], 5개 모두 denoise 대상이면서 서로 조건 |
| Self Forcing (학습 중) | 모델이 직접 만든 프레임들을 조건으로 사용 | | | | | 6절 |

- 한 번의 forward에서 denoising 학습이 걸리는 프레임 수: TF = 1, DF = 5. 병렬 학습 효율이 5배 차이 (일: 정량은 설명용, 교수는 "엄청 비효율적"이라고만 말함).
- DF 샘플링 의미: F1이 거의 clean(20), F2가 반쯤(400), F3이 많이 노이지(870)인 상태는 "앞 프레임일수록 먼저 완성되고 뒤 프레임은 늦게 완성되는" 파이프라인 모양이다 (일: 구체 스케줄은 DF 논문 내용, 강의에서는 그림으로만 제시).

### 4.5 TF와 DF의 공통 한계 [p.15, L163-165]
- 둘 다 **학습에 쓰는 것은 데이터셋의 GT 프레임** (생성된 프레임이 아님). 차이는 clean이냐 noisy냐뿐 [L163-165].
- 둘 다 **loss가 프레임별 denoising loss** (flow matching이든 diffusion denoising이든) [L165, p.15 "Frame-wise denoising loss"].
- -> **Exposure bias (error accumulation)** [p.15].
- 슬라이드 35의 후속 논문 그림에서 교수가 "DF가 이렇게 망한대요"라고 언급 [L329].

---

## 5. Exposure bias (노출 편향)

### 5.1 정의 [p.16, L166-175]
- 슬라이드 정의: "Autoregressive models trained on ground-truth context must generate sequences conditioned on their own imperfect outputs during inference." [p.16]
- 쉬운 말: **error accumulation** [L166].
- 교수 설명: 학습 때는 정답 과거로 다음 프레임을 예측하는데, 생성 때는 자기가 생성한 것을 이어받아 다음을 만든다. "트레이닝 distribution에서 조금씩 벗어나는 게 생기면 그게 계속 쌓여가지고 엉뚱한 곳으로 도착하게 됩니다. 프레임이 가면 갈수록 점점 부서지는 거죠" [L168-170].
- 슬라이드 16 사례: 서핑하는 수달 비디오, t=0, 20, 40, ..., 120s. Model A, B는 열화(화난 이모지), Model C는 안정. 교수 해석: 한 줄은 "채도가 엄청 높아지고 찰흙 같은", 다른 줄은 "점점 어두워졌습니다" (CLOVA 보정: "채도", 슬라이드 그림 상 B는 점점 깨짐). "이런 식으로 잘못된 게 누적되는 걸 익스포저 바이어스라고 부릅니다. 모델 3는 그런 문제가 없죠" [L172-176]. 모델 A/B/C가 어떤 방법인지는 강의에서 지정하지 않았다.

### 5.2 수치 예시: 오차가 쌓이는 모양 (일, 설명용 가상값)
프레임당 예측에 상대 오차 5%가 생긴다고 가정하고, 조건 오차가 복리로 쌓인다고 단순화한다.

| 프레임 k | 학습(TF: 조건=GT)의 조건 오차 | 추론(AR: 조건=자기 출력)의 누적 조건 오차 |
|---|---|---|
| 1 | 0% | 0% |
| 2 | 0% | 5% |
| 3 | 0% | 약 10.3% (1.05^2 - 1) |
| 5 | 0% | 약 21.6% (1.05^4 - 1) |
| 10 | 0% | 약 55% (1.05^9 - 1) |
| 20 | 0% | 약 150% (1.05^19 - 1) |

- 핵심: 학습에서 모델은 "조건 오차 0%" 영역만 본다. 추론에서 조건 오차가 커지면 모델이 한 번도 본 적 없는 입력(distribution shift)이 되고, 다음 오차는 더 커진다. 복리는 직관을 위한 단순 모형이다.
- 이것이 "train-test mismatch"의 구체적 의미. 슬라이드 16의 120초 뒤 열화는 이런 누적의 결과.
- 해결 방향은 명확하다: 학습에서도 조건 오차 분포를 추론과 같게 = Self Forcing.

---

## 6. Self Forcing (SF)

### 6.1 한 줄 정의 [p.17-18, L176-183]
- 문제: 학습 때는 GT를 계속 보는데 생성 때는 GT 없이 생성물을 이어 본다 [L177].
- 해결: **학습 때 자기가 만든 것을 같이 사용** ("이름에 좀 연결이 잘 되죠. 자기가 만든 걸 forcing한다") [L178-179].
- 슬라이드 17: "1. Use self-generated outputs during training, 2. Rolling KV cache mechanism, 17FPS + sub second latency + good generation quality".
- 논문 그림에서 TF/DF 그림에 있던 빨간 테두리(GT)가 없어지고 "모든 게 생성된 프레임" -> "티처 포싱을 아예 없애버린 거죠" [L181-182].
- 슬라이드 18 제목: "Autoregressive Diffusion Post-Training via Self-Rollout".

### 6.2 Post-training과 self-rollout [p.18, L184-192]
- 항상 쓰는 것이 아니라 **post-training**: 사전 학습을 다 한 뒤 AR로 바꿀 때 수행 [L185-187].
- **self-rollout**: 자기 출력을 입력으로 다음, 다음을 계속 생성. "말려 있는 걸 펴는(roll out) 것처럼 느껴져서" 이 표현 [L188-190].
- 3종 비교 [L185]: TF는 GT clean 이미지가 들어감, DF는 GT의 noisy 버전만 사용, SF는 자기가 생성한 것을 조건으로 다음 장 생성.

### 6.3 세 방식 요약 비교

| | Teacher Forcing | Diffusion Forcing | Self Forcing |
|---|---|---|---|
| 조건 프레임 출처 | GT | GT + 노이즈 | 모델 자신의 생성물 |
| 조건 상태 | clean | noisy (프레임별 독립 t) | 모델이 만든 것 |
| 학습 시 한 번에 학습되는 프레임 | 1 (TF 설명 L148) | 여러 개 병렬 (L157) | 전체 시퀀스를 self-rollout (일: 해석) |
| loss | 프레임별 denoising | 프레임별 denoising | 전체 비디오 분포 매칭 (holistic) [p.22] |
| Exposure bias | 있음 | 있음 | 해결 대상 |
| 학습 시 attention | 커스텀 마스크 [p.21 캡션] | 커스텀 마스크 | 마스크 불필요, 추론처럼 KV cache |
| 긴 비디오 KV cache | 못 씀 (p.24 표시) | 못 씀 (p.24 표시) | Rolling KV cache [p.26] |

### 6.4 SF 수치 예시: 4-step self-rollout (일 + 슬라이드 27의 4-step, chunk=3)
슬라이드 27: denoising 4-step, backbone Wan2.1 T2V, chunk size 3 [p.27].

1. chunk 1 (프레임 1-3): 순수 노이즈 -> 4번의 denoise로 clean (예: t 1000 -> 750 -> 500 -> 250 -> 0, 일: 설명용 스케줄).
2. chunk 1이 완성되면 K,V를 캐시.
3. chunk 2 (프레임 4-6): 새 노이즈에서 시작, chunk 1의 **자기가 만든** K,V를 조건으로 4-step denoise.
4. 끝까지 굴린 뒤(self-rollout) 전체 비디오에 대해 loss 계산.
- GT가 조건으로 한 번도 들어가지 않으므로 학습 중 조건 오차 분포 = 추론 중 조건 오차 분포.

---

## 7. KV caching

### 7.1 개념 [p.19, L194-208]
- KV = attention의 Key, Value. 캐시 = 저장해 두고 재사용. **이전 토큰들의 K,V를 재사용** [L195-197].
- **추론에서만** 쓰인다 [p.19, L198].
- 설명: 새 토큰을 만들 때 과거 토큰의 K,V를 계속 쌓아 두고 쓰면 새 토큰 하나분만 추가 계산하면 된다. 안 쓰면 "그때그때 계속 곱셈을 새로 해야 되니까" 비효율 [L202-205].
- "키랑 밸류는 항상 쌍으로 같이 다니잖아요" [L206].
- 비디오에서도 똑같이 쓴다 [L208].

### 7.2 KV 캐시 비용 수치 예시 (일, 설명용)
프레임 5개를 AR로 생성할 때, 새 프레임 k를 만들 때 과거 프레임의 K,V를 몇 번 계산하는가.

| 방식 | F2 | F3 | F4 | F5 | 합계 |
|---|---|---|---|---|---|
| 캐시 없음 | 1 | 2 | 3 | 4 | 10 |
| KV cache | 0 | 0 | 0 | 0 | 0 (과거 K,V는 저장분 사용) |

- 프레임이 n개면 캐시 없음은 n(n-1)/2에 비례 (5프레임 10, 100프레임 4950). 캐시는 n에 선형. 단, 캐시 메모리는 n에 비례해 늘어난다 -> 8절 sliding window.

### 7.3 학습/추론 mismatch [p.20, L209-213]
- KV caching을 추론에서만 쓰는 이유: 학습 때는 전체 문장(비디오)이 데이터셋에 이미 있으므로 순서대로 계산할 필요 없이 한 번에 계산 [L211-213].
- 슬라이드 20: "only for inference => training & inference mismatch".
- 즉 TF/DF는 학습 때 **커스텀 attention mask**로 병렬 학습, 추론에서는 KV cache로 순차 생성 -> 계산 방식이 다르다 [p.21 Figure 2 캡션].

### 7.4 Self Forcing: 학습 중 KV caching [p.21, L214-232]
- 슬라이드 21 그림: 가로축 = SNR (Low SNR 노이즈 많음 -> High SNR clean에 가까움), 세로축 = temporal AR rollout [L214-223].
- 첫 프레임부터 노이즈를 없애는 방향으로 flow matching하고, 다음 프레임 학습에는 이전 프레임의 K,V를 가져다 쓴다 [L216-223].
- Figure 2 캡션: "Both Teacher Forcing (a) and Diffusion Forcing (b) train the model on the entire video in parallel, enforcing causal dependencies with custom attention masks. In contrast, our Self-Forcing Training (c) mirrors the AR inference process with KV caching and does not rely on special attention masks." (예시: 3프레임, 프레임당 2토큰)
- 이점: **마스크가 필요 없다** -> 가로세로(형태)는 다르지만 **Flash Attention을 그대로** 사용 -> 더 빠르다 [L226-231].
- 주의: 교수가 L224-225에서 슬라이드 왼쪽(TF/DF 마스크)을 가렸다가 "괜히..." 하고 말을 흐렸다.

---

## 8. 긴 비디오 생성: Rolling KV cache

### 8.1 문제 [p.23, L240-252]
- 6프레임이면 6프레임분 KV를 저장하면 되지만 500, 1000, 10000 프레임이면 캐시가 계속 커져 메모리가 터진다 [L245-247].
- 해결 방향: **sliding window**로 캐시 크기를 한정. 줄어드는 것은 메모리와 계산 모두 [L247-252].

### 8.2 세 가지 윈도우 방식 [p.24-26]
슬라이드 범례: "xT Denoising steps", "L Window size" (T = denoising step 수).

| 방식 | 복잡도(슬라이드) | 내용 |
|---|---|---|
| (a) Bidirectional sliding window | O(T L^2) | 양방향이라 KV cache 사용 불가 [p.24, L254-258]. 슬라이드 24 문구: "KV-Cache 사용 못함 [Teacher Forcing, Diffusion Forcing]" |
| (b) Causal sliding window + KV recomputation | O(L^2 + T L) | 윈도우가 이동하면 겹치는 프레임의 KV를 **다시 계산** [p.25, L259-262] |
| (c) Causal sliding window + **Rolling KV cache** | O(T L) | 가장 오래된 KV를 evict, 재계산 불필요 [p.26] |

- 슬라이드 25: "Require recomputing KV cache for overlapping frames between consecutive sliding windows". 슬라이드 26: "do not require recomputing KV-cache".
- 교수 설명: 통 생성은 "3을 생성할 때 이미 1, 2가 다 되어 있어야" 하는 캐시 개념과 맞지 않아 쓸 수 없다. causal DiT는 윈도우1에서 1,2를 캐시하고 3 생성, 윈도우2에서 2,3으로 4 생성(1은 버림) -> 메모리는 줄지만 겹치는 프레임 KV를 계속 다시 계산 [L254-262].
- **Rolling KV cache의 세부 동작은 교수가 "방식을 조금 까먹었어요"라며 설명하지 않았다** [L263-275]. "각자 논문을 찾아보시는 걸로 하고 다음 번에 제가 다시 와서 설명해 드릴게요" [L270]. 슬라이드 26 그림에서 확인되는 것은 "oldest KV cache evict + 새 프레임 추가"뿐.

### 8.3 수치 예시: 윈도우 방식별 연산 (일, 슬라이드 복잡도식에 가상값 대입)
T = 4 (슬라이드 27의 4-step), L = 3.

| 방식 | 식 | 값 | 비고 |
|---|---|---|---|
| (a) 양방향 | T L^2 | 4 x 9 = 36 | 윈도우 전체를 양방향으로 매번 계산 |
| (b) 인과+재계산 | L^2 + T L | 9 + 12 = 21 | 겹친 프레임 KV 재계산(L^2) + denoise(TL) |
| (c) Rolling | T L | 12 | 재계산 제거 |

- L=21이면 (a) 1764, (b) 525, (c) 84. L이 커질수록 L^2 항이 지배하여 (c)가 유리 (O() 상수 무시한 비교용, 일).

---

## 9. Holistic Distribution Matching loss와 구현 [p.22, 27, L233-239, L276-282]
- TF/DF: 프레임별 denoising loss (flow matching 포함) [L233-234].
- SF: 여러 프레임을 denoise한 결과를 **한 번에** loss. "홀리스틱 디스트리뷰션 매칭 로스" = 여러 프레임의 분포를 같이 맞추려는 loss [L234-237]. 슬라이드 22: "matches the holistic distribution of the entire video sequence to the data distribution".
- 슬라이드 22 그림에서 선을 기준으로 왼쪽은 frame-wise, 오른쪽은 통으로 [L239].
- 이유 (일: 해석): 프레임별 loss는 GT 조건에서의 한 프레임 오차만 보지만, 자기 출력이 이어진 전체 결과를 평가하면 누적 오차가 loss에 반영된다. 교수는 "자세한 설명까지는 안 하고 대충만" 설명한다고 했다 [L233].
- 슬라이드 27 구현: 4-step denoising, backbone Wan2.1 T2V, "DMD converges in approximately 1.5 hours on 64 H100 GPUs". DMD(Distribution Matching Distillation)의 내부 수식은 강의에서 다루지 않았다 (일: few-step 증류 기법).
- 변형: **frame-wise AR** vs **chunk-wise AR (chunk size = 3)** [p.27, L278-282]. 프레임 하나씩만 만들면 전체 비디오를 만들기까지 생성 횟수가 너무 많으니 3프레임씩 묶는다 (프레임 1-3, 4-6, 7-9) [L280-282].

---

## 10. 결과: 정량, 정성, ablation

### 10.1 정량 비교 [p.28-29, L283-299]
VBench 기준 표 (슬라이드 28 이미지에서 확인):

| 모델 | Params | Throughput (FPS) | Latency (s) | Total | Quality | Semantic |
|---|---|---|---|---|---|---|
| Wan2.1 (diffusion, 통 생성) | 1.3B | 0.78 | 103 | 84.26 | 85.30 | 80.09 |
| CausVid (chunk AR) | 1.3B | 17.0 | 0.69 | 81.20 | 84.05 | 69.80 |
| Self Forcing chunk-wise | 1.3B | 17.0 | 0.69 | 84.31 | 85.07 | 81.28 |
| Self Forcing frame-wise | 1.3B | 8.9 | 0.45 | 84.26 | 85.25 | 80.30 |
| (그 외) LTX-Video 8.98 FPS/13.5 s, SkyReels-V2 0.49/112, MAGI-1 0.19/282, NOVA 0.88/4.1, Pyramid Flow 6.7/2.5 | | | | | | |

- 교수 해석: "chunk-wise가 제일 좋은 성능", 스루풋은 17 FPS로 frame-wise (8.9)의 약 2배. 3배가 아닌 이유는 "그 이외에 여러 다른 요인들이 더 있습니다" [L284-289]. 17.0 / 8.9 = 약 1.9배.
- 레이턴시는 반대: chunk-wise 0.69 s, frame-wise 0.45 s. "한 청크를 만드는 데 드는 시간은 3프레임을 한 번에 만들어야 되니 더 오래 걸리지만 스루풋이 더 좋으니까 이렇게 합니다" [L290-299].
- 교수의 숫자 예시: 같은 시간에 frame-wise는 5번, chunk-wise는 4번 돌릴 수 있다고 하면 5프레임 vs 4 x 3 = 12프레임 [L293-296]. (실제 표와 다른 가상 예시임을 교수도 "쳐볼게요"로 전제.)
- 슬라이드 30-31 "x150 slow": 표 값으로 Wan2.1 latency 103 s vs SF 0.69 s는 약 149배. 이 계산은 슬라이드의 "x150"과 일치한다 (일: 계산).
- Wan2.1(통 생성)과 비교해도 visual fidelity가 비슷 [p.30].

### 10.2 정성 비교 [p.30-31, L301-311]
- Wan2.1 = baseline(AR 아님). SkyReels, Pyramid Flow 등 AR 계열 기존 방법은 시간이 지날수록 열화(예: 강아지가 점점 하얗게, 그래픽 같은 느낌) [L307-309]. 교수: "이렇게만 보고는 잘 모르겠긴 한데", "자기네 거는 괜찮아요" [L304, L309].

### 10.3 Ablation [p.32, L312-313]
슬라이드 32 결과: "Self-forcing + DMD loss가 제일 좋다".

| 설정 (Frame-wise AR, Few 4-step) | Total | Quality | Semantic |
|---|---|---|---|
| DF + DMD | 80.56 | 81.02 | 78.71 |
| TF + DMD | 78.12 | 79.62 | 72.11 |
| Self Forcing (DMD) | 84.26 | 85.25 | 80.30 |
| Self Forcing (SiD) | 83.54 | 84.71 | 78.86 |
| Self Forcing (GAN) | 83.27 | 84.57 | 78.08 |

- Chunk-wise에서도 SF(DMD) 84.31 최고 (DF+DMD 82.76, TF+DMD 82.32). Many (50x2)-step 모델은 DF 77.24, TF 80.34 (frame-wise).
- 교수는 "여기가 제일 좋다"고만 말함 [L313]. SiD, GAN은 DMD 대신 쓴 다른 분포 매칭 목적함수라는 것이 슬라이드 캡션 ("different distribution matching objectives")이며, 강의에서 자세히 다루지 않음.

---

## 11. 응용과 후속 연구 [p.33-36, L315-333]
- Self-forcing은 월드 모델용으로 설명했으나 "웬만한 비디오 모델에 이걸 다 합쳐서 쓸 수 있습니다" [L315]. **any-conditional DiT -> real-time streaming model** [p.33].
- 조건 예: track, depth, skeleton, bbox, audio-to-video, inpainting 등 [p.33, L316-318].
- **MotionStream** = MotionPrompting + self-forcing style score distillation [p.34]. 핑크 = 고정점, 초록 = 움직일 점. 이미지에서 물체를 이렇게 움직여 달라고 그려서 제어하는 Motion Prompting을 "리얼 타임으로 하기 위해서 셀프 포싱을 썼더니 이런 게 된다" [L319-325].
- 후속: Rolling Forcing, Memory Forcing, Pack Forcing, ... "Self Forcing이 나온 지가 1년이 아직 안 됐는데 벌써 이렇게 많은 것들이 나왔습니다" [L328-333]. 교수: Self Forcing은 "초기 논문이라서 일단 이해를 하는 데 기반을 닦아드리는 정도로" 설명 [L330]. 후속 논문은 각자 읽을 것.

---

## 12. 교수 강조점 요약 (인용)

| 주제 | 인용 | 위치 |
|---|---|---|
| Forcing의 이유 | "트레이닝 때 하고 인퍼런스 때 하고 [다르면] 제대로 동작할 리가 없겠죠." | W8 L27 |
| 목표 | "양쪽에 좋은 점을 다 챙겨보자는 게 목표" | W8 L51 |
| 순서 | DiT로 먼저 통 학습 -> AR 능력 주입 (처음부터 AR 학습은 화질이 나쁨) | W8 L47-49 |
| TF 정의 | "훈련할 때 이전 프레임들 컨디션에 클린 그라운드 트루스 프레임을 넣는 게 티처 포싱" | W8 L84 |
| DF 차이 | "클린에서 노이지 여기 하나만 바뀌었는데" / "노이즈의 세기가 다릅니다" | W8 L99-100, L121 |
| TF 단점 | "트레이닝이 엄청 비효율적입니다" | W8 L148 |
| Exposure bias | "프레임이 가면 갈수록 점점 부서지는 거죠" | W8 L170 |
| SF | "자기가 만든 걸 포싱한다" | W8 L179 |
| KV cache | "추론할 때만 쓰이는 거" -> 학습/추론 mismatch | W8 L198, L209-213 |
| 결과 | 17 FPS, 레이턴시 0.69 vs 0.45 | W8 L287-298 |

---

## 13. 용어 정리

| 용어 | 뜻 |
|---|---|
| Forcing | 정답/노이즈/자기 출력 등 특정 입력을 모델에 "강제로" 조건으로 넣어 학습하는 방식. 비디오 DiT를 AR로 만드는 일군의 방법 |
| Autoregressive (AR) | 이전 출력을 다음 입력으로 쓰며 순차 생성 |
| DiT | Diffusion Transformer. 통으로 모든 프레임을 한 번에 denoise [p.7] |
| Causal attention | 과거->미래 방향으로만 attend하도록 마스크 |
| Teacher Forcing | 학습 시 조건으로 clean GT를 투입 |
| Diffusion Forcing | 학습 시 조건으로 프레임별 독립 노이즈를 입힌 GT를 투입 |
| Self Forcing | 학습 시 모델 자신의 생성물을 조건으로 사용 |
| Self-rollout | 자기 출력을 입력으로 이어 굴려 시퀀스 전체를 생성 |
| Exposure bias | GT로 학습하고 자기 출력으로 추론하는 불일치로 인한 오차 누적 |
| KV cache | 이전 토큰의 Key/Value를 저장해 재사용 (추론용) |
| Rolling KV cache | 슬라이딩 윈도우에서 오래된 KV를 evict하며 재계산 없이 유지 |
| SNR | Signal-to-Noise Ratio. Low = 노이즈 많음 [p.21] |
| DMD | Distribution Matching Distillation (SF 학습의 loss로 사용) [p.27, 32] |
| Frame-wise / Chunk-wise | 한 번에 1프레임 / 3프레임 묶음으로 AR 생성 [p.27] |
| Throughput / Latency | 초당 생성 프레임 수 / 첫 결과(한 번 생성)까지 걸리는 시간 |
| VBench | 비디오 생성 평가 벤치마크 (Total / Quality / Semantic 점수) [p.28] |
| Post-training | 사전 학습 후 AR로 바꾸기 위한 추가 학습 [L185-187] |

---

## 14. 이 덱의 시험 포인트

### 14.1 시험 공지 (녹취 말미, W8 L337-364)
- "다음 주에는 중간고사를 보려고 합니다. 요즘은 외우는 시대가 아니기 때문에 치트 시트를 만들어 오실 수 있고요. A4 앞뒤 한 장 가능하고 인쇄 아니고 손글씨로 할 겁니다. 그리고 손글씨도 복사해 오시면 안 됩니다." [L337-340]
- "퀴즈 때 보시면 막 외워야 하는 느낌의 문제는 아니었죠. 이해를 했으면 충분히 풀 수 있는 그런 유형" [L340-341].
- "9시 15분 이후 퇴실 가능으로 설정할 건데 퇴실 이후에 누가 들어오시면 문제 유출 등등의 문제가 있기 때문에 그때부터 입실 불가" [L341-343].
- 범위: "오늘 한 것까지 전부" 쪽으로 교수가 제안 ("범위는 어떻게 해야 되나 오늘 한 것까지 전부"로 말했으나 이후 대화가 불명확) [L348-358].
- 성적 비율: "퀴즈 30, 중간 30, 기말 30 이러면 괜찮겠죠?" [L360] (CLOVA 전사 "퀴즈가 20이죠 30이군요"에서 보정). 슬라이드 37: "8주차 == 중간고사, cheatsheet A4 앞뒤 1장".
- **후속 변경**: Week9 녹취에서 "저번 시간에 원래 여러분들 중간고사를 보겠다고 드렸었는데 ... 설문조사 해보니까 아니었구나 했고 그래서 오늘은 수업을 합니다" [W9 L19]. 중간고사는 실시되지 않았고 퀴즈 2는 다음 주로 연기. 이 덱의 시험 범위 판단은 이 최신 공지를 우선한다.

### 14.2 개념 체크리스트 (교수가 강조한 순서)
1. **왜 forcing인가**: DiT는 통 생성이라 학습=통, 추론=통으로 일치. 월드 모델은 추론이 AR이라 mismatch. DiT 화질 + AR 스트리밍을 둘 다 얻으려는 목적.
2. **TF 정의/단점**: 학습 조건 = clean GT, 프레임당 한 번만 학습(비효율), exposure bias.
3. **DF 정의/차이**: 조건 = noisy GT, 프레임마다 독립 타임스텝, 병렬 학습 가능. 단, 여전히 GT 기반이라 exposure bias 유지.
4. **Exposure bias 정의**: GT로 학습, 자기 출력으로 추론 -> 오차 누적(error accumulation).
5. **SF 두 가지 핵심**: (i) 자기 출력으로 학습(self-rollout, post-training), (ii) 학습 중 KV cache 사용 -> 마스크 불필요, Flash Attention 호환.
6. **KV cache**: 이전 토큰 K,V 재사용, 원래 추론 전용 -> 학습/추론 mismatch를 SF가 학습에도 도입해 해소.
7. **Holistic loss**: 프레임별 loss가 아니라 전체 비디오 분포를 맞춘다 (DMD).
8. **Rolling KV cache 복잡도**: O(TL^2) -> O(L^2+TL) -> O(TL), 재계산 제거. (세부 동작은 교수도 설명 안 함)
9. **프레임 vs 청크**: chunk-wise(3프레임)는 throughput 17 vs 8.9 FPS(약 2배), latency 0.69 vs 0.45로 소폭 증가. 3배가 아닌 이유는 다른 요인.
10. **Ablation 결론**: Self Forcing + DMD가 최고.
11. **응용**: any-conditional DiT -> real-time streaming. MotionStream = MotionPrompting + self-forcing style score distillation.

### 14.3 예상 문제 유형 (일: 출제 형태 추정)
- "TF와 DF의 차이를 조건 프레임과 노이즈 레벨 관점에서 설명하라." -> 4.2절 표.
- "Exposure bias가 무엇이며 Self Forcing이 어떻게 해결하는가?" -> 5절, 6절.
- "KV cache가 학습에서 안 쓰이던 이유와 Self Forcing이 이를 쓰는 이점은?" -> 7.3-7.4절.
- 5프레임에서 TF/DF/SF의 프레임별 노이즈 레벨을 표로 그리기 -> 4.4절.
- 슬라이딩 윈도우 3방식의 복잡도를 쓰고 가장 효율적인 것은? -> 8.2절.
- 교수가 "시험은 암기가 아니라 이해 중심, 치트시트 가능"이라 했으므로 위 개념을 자기 말로 설명할 수 있는지가 관건. (시험 자체는 W9에서 취소되었으나 퀴즈/기말 범위로 같은 방식 예상.)

### 14.4 헷갈리기 쉬운 점
- DF의 t는 프레임 인덱스가 아니라 **denoising timestep** [L105].
- 슬라이드 14의 축은 아래->위로 그려졌지만 **생성은 위->아래(노이즈->clean)** [L127-129].
- KV cache는 원래 **추론 전용**; Self Forcing만 학습에도 도입 [p.19-21].
- Self Forcing은 처음부터 하는 학습이 아니라 **post-training** [L185-187].
- 슬라이드 복잡도의 T는 denoising step 수, L은 윈도우 크기이며 전체 프레임 수가 아니다 [p.26 범례].
