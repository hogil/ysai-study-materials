## 한 장 요약

### 요약 1. 비디오 모델의 발전을 한 문장씩

1. 비디오 = 이미지 + 시간 축이라 연산량과 데이터가 폭증한다(기초 B1, 1절).
2. 첫 해법은 **이미지 모델을 얼리고 시간 층만 끼워 넣는 inflation**(AnimateDiff, Video LDM, HARIVO)이었다(2-3절).
3. 한계 세 가지: 프레임별 2D VAE는 시간 중복을 못 줄이고, factorized attention은 대각선을 직접 못 보고, 얼린 prior는 움직임 크기를 제한한다(4절).
4. 그래서 **video-native 설계**: Latent(3D causal VAE), Architecture(patchify + full 3D attention DiT), Conditioning(cross-attention 대 in-context), Data(VLM recaption + 필터링)(5절).
5. 조건은 **무엇(content, appearance, structure, viewpoint, motion, dynamics) x 언제(한 번 / 프레임별 open loop / 프레임별 closed loop)**로 정리한다(7-12절).
6. closed loop(action이 프레임 뒤에 도착)는 **월드 모델로 가는 다리**다(12절).

### 요약 2. Inflation 계열 대 video-native 계열 (축별)

| 축 | Inflation (2022-2024 초) | Video-native (CogVideoX, HunyuanVideo, LTX-Video, Wan) |
|---|---|---|
| Latent | 프레임별 2D VAE(시간 압축 없음; Video LDM은 디코더를 시간적으로 파인튜닝) | 3D causal VAE, 8x 공간, 4x 시간, 16채널(LTX는 1:192) |
| Architecture | U-Net + 삽입 temporal layer, factorized attention `O(TS²+ST²)` | patchify + DiT/MMDiT, full 3D attention `O((TS)²)` + Flash attention |
| 텍스트 주입 | cross-attention | cross-attention(Wan) 또는 in-context(CogVideoX, HunyuanVideo single-stream, MMDiT) |
| 이미지 prior | 얼림(움직임 크기 제한) | 비디오 데이터로 직접 학습 |
| 학습 목표 | `ε` 예측(HARIVO) | v-prediction(CogVideoX), flow matching(Wan) |
| Data | 공개 데이터(워터마크 포함) | VLM recaption + 움직임/미관/오버레이 필터 |
| 대표 | VDM, Video LDM, SVD(전체 파인튜닝), AnimateDiff, HARIVO | CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1 |

### 요약 3. 조건 주입 방법 비교

| 방법 | 신호 | 인코딩 | 주입 | 장점 / 단점 |
|---|---|---|---|---|
| 텍스트(+rewriter) | 문장 | 텍스트 인코더 | cross-attn 또는 이어 붙임 | 학습 캡션 분포에 맞춰야 함 |
| 첫 프레임(I2V), FLF | 이미지 | 첫 프레임(+0 채움)을 VAE로 | 잡음 latent와 채널 concat | 데이터가 거의 공짜 / 시작 장면을 고정 |
| ControlNet식(pose, depth, flow) | 프레임별 control map | 프레임별 map | 복제 branch + zero conv | 구조 전달 정확 / 모델 2배 |
| Motion Prompting | 점 궤적 | 트랙별 무작위 임베딩을 `(T,H,W)`에 래스터화 | ControlNet | 임의 개수 궤적 / 2배, 외형 정보 없음 |
| Wan-Move | 점 궤적 | 첫 프레임 feature를 궤적 따라 복제 | 채널 concat, 보조 모델 없음 | 작고 효율적, 외형 포함 / DiT 파인튜닝 |
| Go-with-the-Flow | optical flow | flow로 warp한 상관 노이즈 | 입력 노이즈 | 구조 변경 0 / 외부 flow 필요 |
| 카메라(절대) | 포즈, Plücker `(d, o×d)` | `H x W x 6` 맵 등 | 모듈/adapter | 단순 / 좌표계 종속 |
| 카메라(상대) | PRoPE, Relative Ray | 광선별 상대 변환 | attention 수식 | 일반화 / 구현 복잡 |
| Action | 키 입력 | 토큰 | closed loop 되먹임 | 월드 모델로 연결 |

### 요약 4. 조건 시점 비교

| | open loop | closed loop |
|---|---|---|
| 조건 도착 시점 | 생성 전에 전부 | 모델이 프레임을 낸 뒤 |
| 생성 단위 | 전체 프레임 한 번에 | 프레임(또는 chunk)별 순차 |
| 모델 호출(5프레임 x 4스텝) | 4번 | 20번 |
| 예 | text, image, pose, camera, drag | action(GameNGen, Genie 2, DIAMOND, Cosmos 3) |
| 이 덱 내 위치 | Part 2 | Part 2 끝, Part 3(월드 모델) 시작 |

### 요약 5. 기억해야 할 숫자

| 항목 | 값 |
|---|---|
| 1280x720 이미지 한 장 | 2,764,800 값 |
| 121프레임 비디오 | 334,540,800 값 |
| latent 프레임 수 | `1 + (F−1)/4` (121 -> 31) |
| 압축 후 latent | `[31, 90, 160, 16]` = 7,142,400 (46.8배) |
| 토큰 수 (패치 2x2) | 111,600 |
| full 3D / factorized 비용 | 30.7배 (`S=3600, T=31`) |
| 2D VAE(T=121) / 3D VAE(T=31)의 full attention | 15.2배 |
| in-context 추가 비용(텍스트 512) | 영상 self-attn 대비 +0.92% |
| HARIVO 설정 | `M=77, D=768, K=3, F=24`, `τ=0.1`, `λ=0.1`, `α=40` |
| HARIVO ablation FVD | 1934.72 -> 1099.33 -> 1001.41 -> 922.67 -> 787.87 |
| SVD 정제 | 577M -> 152M 클립 (약 26%) |
| Wan-Move 격자(예) | 131,040칸 중 210칸(0.16%) |

---

## 시험 대비 총정리

> 이 절은 **필자가 만든 학습 가이드**이며 교수가 공지한 출제 범위가 아닙니다. 전사에는 교수가 이 주제의 시험 범위를 직접 말한 구간이 **없습니다**(퀴즈가 다음 주에 있다는 일정 안내뿐). 전사는 자동 인식이라 틀렸을 수 있습니다. 아래는 교수가 반복해서 강조한 것과 슬라이드 구조상 중심인 것에 대한 필자의 판단입니다.

### 한 쪽 요약

**큰 줄기.** 비디오는 이미지에 시간 축이 더해진 데이터라 계산량과 데이터가 폭증합니다. 첫 해법은 이미지 모델을 얼려 두고 시간 층만 끼워 넣는 **inflation**(AnimateDiff, Video LDM, HARIVO)이었습니다. 이 방식에는 한계가 세 가지 있었습니다. 프레임별 2D VAE는 시간 중복을 못 줄이고, factorized attention은 대각선(다른 프레임의 다른 위치)을 직접 못 보고, 얼린 prior는 움직임 크기를 제한합니다. 이 세 가지를 푸는 것이 **video-native 설계**이고 네 축으로 정리됩니다. Latent(3D causal VAE, 8x 공간, 4x 시간, 16채널), Architecture(patchify + full 3D attention DiT, Flash attention 덕, "not because it is cheap"), Conditioning(cross-attention 대 in-context), Data(VLM recaption + 움직임/미관/오버레이 필터)입니다. 조건은 **무엇(content, appearance, structure, viewpoint, motion, dynamics) x 언제(한 번 / 프레임별 open loop / 프레임별 closed loop)**로 정리하고, closed loop(action이 프레임 뒤에 도착)가 월드 모델로 가는 다리입니다.

| 모델/방법 | 핵심 장치 | 한 줄 이유 |
|---|---|---|
| HARIVO(ECCV 2024, 교수 연구실) | Mapping network, `L_reg`, TRS loss, decoupled contrastive loss, frame-wise token(`K=3`), MG sampling(`α=40`) | 이웃 프레임 노이즈가 무상관이라 mapping이 필요하고, 능력 보존(`L_reg`)/구조 연속성(TRS)/의미 일관성(DC)을 보조 loss가 지킨다. 교수: 아키텍처보다 loss가 중요 |
| Video-native(CogVideoX, HunyuanVideo, LTX-Video, Wan) | 3D causal VAE, patchify + DiT, v-prediction 또는 flow matching, VLM recaption | 시간 압축(토큰 3.9배 감소, attention 15배 감소)과 직접 학습으로 세 한계를 푼다 |
| 텍스트 + prompt rewriter | 짧은 사용자 문장을 긴 학습 캡션 문체로 | 학습은 긴 VLM 캡션, 추론은 짧은 문장이라 분포 불일치 |
| 첫 프레임(I2V), FLF | 첫 프레임(+0 채움)을 VAE로 인코딩해 잡음 latent와 채널 concat | 데이터가 거의 공짜, 대신 시작 장면 고정 |
| ControlNet식(pose, depth, flow) | 프레임별 control map, 복제 branch + zero conv | 구조 전달이 정확, 모델 2배 |
| Motion Prompting(CVPR 2025 Oral) | 궤적별 무작위 임베딩을 `(T,H,W)`에 래스터화 + ControlNet | 임의 개수 궤적, 모델 2배, 외형 정보 없음 |
| Wan-Move(NeurIPS 2025) | 첫 프레임 feature를 궤적 따라 복제 + 채널 concat, DiT 파인튜닝(Wan-I2V-14B) | 보조 모델 없이 작고 효율적, 외형 포함 |
| 카메라 | 절대(Plücker `(d, o×d)`) 대 상대(PRoPE, Relative Ray) | 상대 표현이 좌표계에 덜 종속(일반화), 구현은 복잡 |

**숫자.** 121프레임 720p 비디오는 334,540,800 값, latent는 `1+(F−1)/4`로 31프레임, `[31, 90, 160, 16]` = 7,142,400(46.8배 압축). 패치 2x2 후 111,600 토큰. full 3D 대 factorized 비용 30.7배(`S=3600, T=31`), 2D VAE 대 3D VAE의 full attention 15.2배. in-context 추가 비용은 텍스트 512일 때 영상 self-attention 대비 +0.92%. HARIVO ablation FVD 1934.72 -> 1099.33 -> 1001.41 -> 922.67 -> 787.87. Wan-Move 격자 131,040칸 중 210칸(0.16%)이 궤적 10개의 최대 점유.

**평가.** 숫자마다 무엇을 재는지가 다릅니다. FVD(낮을수록 좋음)는 I3D feature의 Fréchet 거리로 진짜 영상 무리와 생성 영상 무리의 닮음을 잽니다. CLIPSIM(높을수록 좋음)은 프레임 단위라 움직임을 못 봅니다. VBench는 16차원, Wan-Bench는 14차원으로 쪼개 재며 차원마다 승자가 다르고, 사람 평가도 있습니다. 조건 제어에는 EPE(궤적 끝점 오차, 픽셀)와 PSNR을 씁니다. 한 지표에 의존하지 말고, 벤치마크 제작자가 자기 모델을 평가하는 문제와 서로 다른 벤치마크의 숫자를 직접 비교하지 못하는 점을 조심합니다.

### 꼭 구분할 것

**① 조건의 시점: open loop 대 closed loop (그리고 dense와 action이 어디에 속하는가)**

| 항목 | open loop | closed loop |
|---|---|---|
| 조건 도착 시점 | 생성 전에 전부 | 모델이 프레임을 낸 뒤 |
| 생성 단위 | 전체 프레임 한 번에 | 프레임(또는 chunk)별 순차 |
| 모델 호출(5프레임 x 4스텝) | 4번(각 호출이 5프레임) | 20번(각 호출이 한 프레임) |
| 속하는 것 | text, image, pose(dense), 궤적, camera, drag | action(GameNGen, Genie 2, DIAMOND, Cosmos 3) |
| 흔한 오해 | pose를 모든 프레임에 미리 줘도 open loop이고, action도 미리 다 주면 open loop | 핵심은 "조건이 프레임 생성 뒤에 도착하고 그 프레임에 의존한다"는 점 |

**② Inflation과 video-native를 네 축으로**

| 축 | Inflation | Video-native |
|---|---|---|
| Latent | 프레임별 2D VAE(시간 압축 없음) | 3D causal VAE(8x, 4x, 16채널) |
| Architecture | U-Net + temporal layer, factorized attention `O(TS²+ST²)` | patchify + DiT, full 3D attention `O((TS)²)` + Flash attention |
| 이미지 prior | 얼림(움직임 크기 제한) | 비디오 데이터로 직접 학습 |
| 실패하는 곳 | 시간 중복 미압축, 대각선 직접 못 봄, 움직임 작음 | 비용 큼(싸지 않음), 데이터 정제와 recaption에 의존, open-closed 격차는 데이터에 있음 |

**③ 텍스트 조건 주입: cross-attention 대 in-context**

| 항목 | cross-attention | in-context(토큰 이어 붙임) |
|---|---|---|
| 마스크 | 단방향(영상이 텍스트를 봄) | 전체 양방향(하나의 self-attention) |
| 비용 | 텍스트가 짧아 차이 작음 | 영상 self-attention 대비 +0.92%(텍스트 512) |
| 확장성 | modality 추가가 번거로움 | 새 modality를 토큰으로 덧붙이면 됨 |
| 예 | Wan | CogVideoX(이어 붙임 + expert AdaLN), HunyuanVideo(dual -> single stream), MMDiT |
| 주의 | | 항상 우월하다는 근거는 없고 few-shot 프롬프팅이 아님. 교수: 아직 정착되지 않음 |

**④ 궤적 조건: Motion Prompting 대 Wan-Move**

| 항목 | Motion Prompting | Wan-Move |
|---|---|---|
| Encode | 궤적별 무작위 고유 임베딩을 `(t,x,y)`에 래스터화 | 첫 프레임 latent feature를 궤적 위치에 복제 |
| Inject | ControlNet(복제 branch + zero conv) | 채널 concat, 보조 모델 없음 |
| 학습 대상 | ControlNet 복사본(기반 Lumiere는 고정) | DiT 블록 파인튜닝(VAE는 고정) |
| 약점 | 모델/메모리/계산 2배(교수), 궤적에 외형 정보 없음 | 기반 I2V의 조건 latent에 의존, 기반 모델이 바뀜(필자의 추정) |
| 평가 | DAVIS: N=512에서 PSNR 18.97, EPE 4.06 | MoveBench: FID 12.2, EPE 2.6 (서로 다른 벤치마크라 직접 비교 불가) |

### 꼭 말할 수 있어야 하는 개념 (우선순위)

1. **Inflation의 세 요소와 한계 세 가지.** 얼린 T2I + 시간 층만 학습 + 공개 데이터. 한계: 프레임별 2D VAE(시간 중복 미압축), factorized attention(대각선), frozen prior(움직임 제한). 각 한계가 왜 생기는지 한 문장씩.
2. **HARIVO의 다섯 요소**(mapping network: 교수가 가장 중요하게 여김, `L_reg`, `L_TRS`, `L_DC`, frame-wise token)와 각 식의 기호 의미. 추론의 MG sampling.
3. **contrastive loss = softmax/cross-entropy 분류 구조**. 교수가 "기억해 두시면 좋겠다"고 했음. InfoNCE 손계산(0.650, 0.430).
4. **네 축 체크리스트와 핵심 문장**: 3D causal VAE(8x, 4x, 16채널, 첫 프레임이 1프레임인 이유, causal의 뜻), patchify -> full 3D attention(Flash attention 덕, "not because it is cheap"), cross-attention 대 in-context(교수: 정착되지 않음), data(VLM recaption, 필터링, open-closed 격차).
5. **토큰/압축 계산**: latent 프레임 `1 + (F−1)/4`, 토큰 = latent 프레임 x `(H/8/p)` x `(W/8/p)`. 5초 720p = 111,600, factorized 대 full 30.7배, 시간 압축의 제곱 효과 15.2배.
6. **prompt rewriter의 이유**: 학습은 긴 VLM 캡션, 추론은 짧은 사용자 문장.
7. **what x when 표와 open 대 closed loop**: 교수가 계속 강조("속으시면 안 돼요").
8. **궤적 조건 비교**: Motion Prompting 대 Wan-Move를 encode/inject 틀로.
9. **카메라**: absolute 대 relative, Plücker, UCPE가 가장 최근/최고라는 교수 평. 세부는 교수가 생략했으므로 깊은 출제 가능성은 낮다고 추정(확정 아님).
10. 오픈 대 클로즈드 대응(p23), SVD의 기여(data curation), Audio/Speech/Multi-shot, "농구 경기 데이터셋" 일화.

### 계산 연습 (정답 포함)

1. `X_0 = −1`, `X_1 = 2`, `t = 0.25`일 때 `X_t`와 정답 속도 `v`는? -> `X_t = 0.75·(−1) + 0.25·2 = −0.25`, `v = 3`.
2. 81프레임, `480x832`, 공간 8배, 시간 4배, 패치 `2x2`의 토큰 수? -> latent 프레임 `1 + 80/4 = 21`, 공간 `60 x 104`, 패치 후 `30 x 52 = 1,560`, 총 `21 x 1,560 = 32,760`토큰.
3. 위 토큰 수의 full attention 점수 쌍은? -> `32,760² = 1.0732 x 10^9`.
4. 같은 영상을 프레임별 2D VAE로 인코딩(latent 프레임 81개)하면 full attention은 몇 배? -> `(81/21)² = 14.9`배.
5. HARIVO 24프레임, `64x64` latent에서 temporal attention과 spatial attention 한 층의 점수 쌍은? -> 시간 `4096 x 24² = 2,359,296`, 공간 `24 x 4096² = 402,653,184`.
6. InfoNCE: positive 3.0, negative 0.5/0.2/0.1이면 loss는? -> 분모 `20.086 + 1.649 + 1.221 + 1.105 = 24.061`, `p = 0.835`, loss `0.181`.
7. in-context의 추가 비용: 영상 111,600, 텍스트 512일 때 영상 self-attention 대비? -> `112,112² / 111,600² = 1.0092`, 약 +0.92%.
8. 카메라 두 대의 절대 `x`가 1과 3일 때 장면을 +10 평행이동하면 상대 이동은? -> 그대로 2.
9. 프레임 5개, 프레임당 4스텝에서 closed loop의 호출 수는? -> 20번(open loop는 4번).
10. Wan-Move 격자 `21 x 60 x 104`에서 궤적 10개가 채우는 최대 칸 수와 비율은? -> 210칸, 0.16%.

### 서술형 연습 (모범 답안의 뼈대)

**Q1. 이미지 모델을 얼리고 시간 층만 학습하는 방식의 장점과 세 가지 한계를 설명하고, video-native 설계가 각 한계를 어떻게 푸는지 쓰시오.**
- 장점: 이미지 모델의 품질/다양성 재사용, 가벼운 학습, 기성 도구(ControlNet, DreamBooth, LoRA) 호환, 공개 데이터로 가능.
- 한계 1(2D VAE) -> 3D causal VAE로 시간 4배 압축(토큰 3.9배 감소, attention 15배 감소).
- 한계 2(대각선) -> 패치화로 토큰을 `10^5`로 줄이고 Flash attention으로 full 3D attention.
- 한계 3(frozen prior) -> 비디오 데이터로 직접 학습, 데이터 정제와 VLM recaption.

**Q2. HARIVO의 mapping network가 필요한 이유와 `L_reg`의 역할을 쓰시오.**
- 이미지 모델은 locally continuous. IID 노이즈를 이웃 프레임에 넣으면 비슷한 이미지를 만들기 어렵다. 앞단 네트워크가 IID 노이즈를 비디오에 맞는 입력으로 학습해서 바꾼다(재매개변수화 트릭 유지, PYoCo식 공유 노이즈와 대비).
- `L_reg`: 시간 층 포함 출력과 이미지 경로 출력의 L2 차이를 줄여 이미지 모델 능력 보존. `λ_t = 1 − t/T`.

**Q3. cross-attention과 in-context 조건 주입을 마스크, 비용, 확장성 관점에서 비교하시오.**
- 마스크: 단방향 대 전체 양방향. 비용: 텍스트가 짧아 차이 작음(+0.92%). 확장성: 새 modality를 토큰으로 덧붙이면 되는 in-context가 유리. 교수: 정착되지 않음. 예: Wan(cross) 대 HunyuanVideo(dual -> single), CogVideoX(이어 붙임 + expert AdaLN).

**Q4. Motion Prompting과 Wan-Move의 궤적 encode/inject 방식을 비교하고 각각의 장단점을 쓰시오.** (9.6절 표 참조)

**Q5. open loop와 closed loop의 차이와, 왜 closed loop가 월드 모델로 이어지는지 설명하시오.** (12.2절)

### 시험에서 틀리기 쉬운 포인트

- latent 프레임 수는 `F/4`가 아니라 `1 + (F−1)/4`.
- causal은 "과거를 못 쓴다"가 아니라 "미래를 안 본다".
- `L_reg`는 정답이 아니라 이미지 경로 출력과 비교.
- full 3D attention은 싸지 않다("not because it is cheap").
- dense/sparse와 open/closed는 다른 축.
- 궤적 데모는 open loop(실시간 상호작용이 아님).
- p38의 uncond/cond는 CFG 분기가 아니다.
- recaption은 영어 실력이 아니라 캡션 분포를 배운다.

### 예상 질문과 모범 답안

> 위 `서술형 연습` 5문항 중 Q4와 Q5는 표를 가리키기만 합니다. 그래서 아래 Q5, Q6에서 완성된 답안을 주고, 나머지는 다른 유형(계산/추적, 그림 읽기, 이유, 한계)으로 보충합니다. 모두 (필자 예상)이며 출제 범위가 아닙니다.

**Q1. (계산/추적, 필자 예상)** 5초, 24fps, 1280x720 비디오(121프레임)가 3D causal VAE와 패치화를 거쳐 DiT에 들어갈 때 모양과 토큰 수를 추적하고, full 3D attention이 factorized보다 얼마나 비싼지 쓰시오.
**모범 답안.** 픽셀 값은 $121\times720\times1280\times3=334{,}540{,}800$개입니다. VAE는 공간 8배, 시간 4배, 16채널이므로 latent 프레임은 $1+120/4=31$, 모양은 $[31,90,160,16]$, 개수는 7,142,400이고 압축비는 46.8배입니다(이상값 48보다 첫 프레임 때문에 조금 작음). 패치 $2\times2$를 하면 프레임당 $45\times80=3{,}600$, 총 $31\times3600=111{,}600$토큰으로 슬라이드의 $N\approx10^5$와 맞습니다. 비용은 factorized가 $TS^2+ST^2$이고 full 3D가 $(TS)^2$이므로 $S=3600,\,T=31$에서 30.7배입니다. 2D VAE였다면 latent 프레임이 121개여서 full attention이 15.2배 더 듭니다. (→ 5.2-5.3절, 슬라이드 p19-p20)

**Q2. (그림 읽기/비교, 필자 예상)** HARIVO의 `L_reg`, TRS loss, decoupled contrastive loss, MG sampling은 각각 무엇을 지키거나 고치는가? ablation의 FVD는 어떻게 움직이는가?
**모범 답안.** `L_reg`$=\lambda_t\|f(\theta,\phi)-f(\phi)\|^2$($\lambda_t=1-t/T$)는 정답이 아니라 이미지 경로 출력과 비교해 이미지 모델 능력의 보존을 지킵니다. TRS는 디코더 self-attention map의 이웃 프레임 차이를 줄여 구조적 연속성을, decoupled contrastive loss는 U-Net 병목 feature의 유사도($\tau=0.1$, 큐 사용)로 같은 비디오의 의미 일관성을 지킵니다(픽셀 차이를 줄이는 것이 아님). MG sampling은 추론 때 인공물이 나타났다 사라지는 문제를 이웃 프레임 유사도의 gradient 보정($\alpha=40$)으로 줄입니다. FVD는 1934.72 -> 1099.33(TRS와 DC를 더한 단계, 가장 큰 하락) -> 1001.41 -> 922.67 -> 787.87(MG sampling 단계 922.67 -> 787.87)로 단계마다 내려갑니다. 교수가 말한 대로 아키텍처보다 loss가 핵심입니다. (→ 2.2-2.6절, 슬라이드 p10-p13)

**Q3. (이유, 필자 예상)** 3D VAE는 왜 첫 프레임을 1장만 따로 두고 이후 4프레임씩 묶는가? causal이란 무슨 뜻인가?
**모범 답안.** 비디오 생성에서는 첫 프레임을 이미지로 조건으로 주는 경우가 많습니다. VAE가 항상 4프레임 묶음만 받으면 이미지 한 장을 4프레임으로 부풀려야 하지만, 첫 latent를 1프레임 전용으로 두면 이미지 한 장이 latent 한 칸에 정확히 대응하고 이미지와 비디오를 같은 모델로 학습할 수 있습니다. 그래서 latent 프레임 수가 $F/4$가 아니라 $1+(F-1)/4$입니다(81, 121 같은 $1+4k$ 꼴). causal은 과거를 못 쓴다는 뜻이 아니라 미래를 안 본다는 뜻으로, 시간 합성곱의 패딩을 앞쪽에만 두어 출력 $f_t$가 $f_t$ 이전 프레임으로만 계산되게 합니다. 덕분에 앞 프레임부터 이어 붙이는 스트리밍이 가능합니다. 교수는 압축만 보면 한 번에 하는 것이 좋지만 스트리밍을 위해 나눈다고 설명했습니다. (→ 5.2절, 슬라이드 p19)

**Q4. (이유, 필자 예상)** 왜 모든 비디오 모델이 prompt rewriter를 함께 내놓는가? 이 설계가 강조하는 것과 희생하는 것은?
**모범 답안.** 학습 때는 VLM이 쓴 길고 자세한 캡션(주체, 장면, 조명, 카메라 등)과 영상의 대응을 배우는데, 추론 때 사용자는 "고양이가 소파에 있어요"처럼 짧게 칩니다. 학습 분포에서 먼 입력이므로 품질이 떨어지고, rewriter(LLM/VLM)가 짧은 문장을 학습 캡션의 문체로 확장해 분포를 맞춥니다. 슬라이드의 표현으로는 모델에게 지시하는 것이 아니라 학습 영상에 붙었을 법한 캡션을 찾는 일입니다. 강조점은 사용자가 자세히 쓰지 않아도 되는 편의와 분포 맞춤이고, 희생은 rewriter가 사용자의 의도를 바꾸거나 원치 않는 요소를 덧붙일 수 있다는 점입니다(HunyuanVideo는 Hunyuan-Large를 훈련 없이 rewriter로 사용). 카메라나 조명을 정확히 통제하려면 학습 캡션의 문체로 직접 쓰는 것이 효과적입니다(필자의 해석). (→ 7.3절, 슬라이드 p27)

**Q5. (비교, 필자 예상)** Motion Prompting과 Wan-Move를 encode/inject 틀로 비교하고 장단점을 쓰시오. 두 논문의 성능 숫자를 직접 비교해도 되는가?
**모범 답안.** Motion Prompting은 궤적별 무작위 고유 임베딩을 $(t,x,y)$ 위치에 래스터화해 $c\in\mathbb R^{T\times H\times W\times C}$를 만들고 ControlNet(복제 branch + zero conv)으로 주입합니다. 임의의 궤적을 이름표로 구별해 표현하고 기반 모델(Lumiere)을 그대로 보존하지만 모델, 메모리, 계산이 2배이고 궤적에 외형 정보가 없습니다. Wan-Move는 첫 프레임 latent feature를 궤적 위치에 복제하고 채널 concat으로 넣으며 보조 모델 없이 DiT 블록만 파인튜닝합니다(VAE는 고정, 학습 중 5%는 궤적을 빼서 I2V 능력 보존). 작고 효율적이고 외형 정보를 포함하지만 기반 모델이 바뀝니다. 숫자는 DAVIS(PSNR 18.97, EPE 4.06, N=512)와 MoveBench(FID 12.2, EPE 2.6)로 평가 데이터와 기반 모델이 달라 직접 비교하지 못합니다. (→ 9.2-9.6절, 슬라이드 p35-p39)

**Q6. (그림 읽기/이유, 필자 예상)** p46의 두 줄 도식을 설명하고, 왜 closed loop가 월드 모델로 이어지는지 쓰시오. 5프레임 x 4스텝의 모델 호출 수는?
**모범 답안.** 위 줄(open loop)은 prompt, pose, camera, reference를 모델에 미리 한꺼번에 주고 빈 프레임 5개를 "all frames at once"로 냅니다. 아래 줄(closed loop)은 model이 frame $t$를 내면 사용자가 반응해 action $a_t$를 주고, 그것이 다음 프레임의 조건이 되는 되먹임 루프입니다(조건이 모델이 말한 뒤에 도착). 호출 수는 open loop가 4번(각 호출이 5프레임), closed loop가 $5\times4=20$번(각 호출이 한 프레임)입니다. closed loop는 프레임 단위로 사용자나 에이전트의 action에 반응하므로 월드 모델과 같은 구조여서 Part 3로 이어집니다. 주의할 점은 pose를 모든 프레임에 미리 줘도(dense) action을 미리 다 줘도 open loop이고, 궤적 데모에서 마우스를 움직이는 것도 미리 정한 궤적을 시연한 open loop라는 것입니다. 교수가 "속으시면 안 돼요"라고 반복한 구분입니다. (→ 12.2절, 슬라이드 p46)

**Q7. (계산, 필자 예상)** (a) 진짜가 $N(0,1^2)$, 생성이 $N(0.5,1.5^2)$일 때 1차원 Fréchet 거리, (b) $\text{MSE}=0.01$, $\text{MAX}=1$의 PSNR, (c) 지정한 끝점 $(100,50)$과 생성 영상의 점 $(103,54)$의 EPE를 구하시오.
**모범 답안.** (a) 평균 항 $(0-0.5)^2=0.25$, 분산 항 $1+2.25-2\cdot1\cdot1.5=0.25$이므로 거리는 0.5입니다(평균이 같아도 퍼짐이 다르면 거리가 생기고 완전히 같으면 0). (b) $10\log_{10}(1/0.01)=20$ dB입니다(클수록 좋음). (c) $\sqrt{3^2+4^2}=5$픽셀입니다(낮을수록 지정을 잘 따름). FVD와 EPE는 같은 "낮을수록 좋음"이지만 전자는 분포 품질, 후자는 제어 정확도입니다. (→ 13.1, 13.4절)

**Q8. (한계/그림 읽기, 필자 예상)** Wan-Bench 표에서 Wan 14B의 가중 점수가 0.724로 가장 높다. 이것만 보고 "Wan 14B가 모든 면에서 최고"라고 해도 되는가?
**모범 답안.** 안 됩니다. 차원마다 승자가 다릅니다. Large Motion Generation은 Sora(0.482)가 Wan 14B(0.415)보다 높고, Camera Control은 Mochi(0.605)가 Wan 14B(0.527)보다 높으며, Wan 14B는 Physical Plausibility(0.939)와 Spatial Position Accuracy(0.590)에서 앞섭니다. 가중 점수의 가중치는 모델 점수와 사람이 매긴 점수의 피어슨 상관에서 도출했지만 벤치마크가 논문 저자가 설계한 것이라 자기 모델에 유리할 수 있어 외부 리더보드(VBench, Wan 14B 총점 86.22%)를 병행해야 합니다. 또 기반 모델, 데이터, 해상도, 길이가 다르면 숫자를 비교할 수 없습니다. (→ 13.3, 13.5절)

### 자주 틀리는 포인트

> 위 `시험에서 틀리기 쉬운 포인트`에 없는 항목만 보충합니다(본문 `자주 헷갈리는 점` 상자에서).

- **"latent"를 한 가지 뜻으로 읽기.** latent는 세 가지입니다. 시작 노이즈 $z_T$, 확산 중간 $z_t$, VAE의 압축 표현입니다. 문장마다 어느 뜻인지 확인하세요. p19는 세 번째입니다.
- **mapping network = 프레임을 잇는 temporal layer?** 아닙니다. 노이즈를 미리 손보는 앞단입니다. frame-wise token도 프레임마다 완전히 다른 프롬프트가 아니라, 모두가 공유하는 토큰 $M$개에 프레임별 $K$개를 더한 것입니다.
- **contrastive loss = 픽셀 차이 줄이기?** 아닙니다. 병목 feature가 서로 얼마나 비슷한지를 다룹니다.
- **FVD가 낮으면 시각 품질이 좋다?** 항상 그렇지는 않습니다. HARIVO의 FVD 787.87이 Make-A-Video의 367.23보다 높지만 저자들은 시각 품질을 우선했다고 주장합니다. 논문 스스로 FVD가 불안정하다고 지적합니다(독립 증거 필요).
- **"inflation"은 모두가 쓰는 용어, 슬라이드 한 줄 요약은 논문의 모든 기여?** 아닙니다. 교수가 고른 표현이고, 한 줄 요약은 "이 강의가 기억하길 바라는 하나"입니다(SVD는 전체 파인튜닝도 했음).
- **factorized는 나쁜 설계, full 3D는 더 싼 설계?** 둘 다 아닙니다. factorized는 비용 대비 효율이 좋고, full 3D는 더 비싸지만 압축과 효율 구현 덕에 쓸 수 있게 됐습니다. factorized의 한계도 "불가능"이 아니라 "한 층에서 직접 불가능"입니다.
- **DiT 블록 = attention 하나, 모델 출력 = 노이즈?** 아닙니다. 블록은 [attention, (텍스트 attention), MLP]를 묶은 것이고, 이 모델의 출력은 노이즈가 아니라 속도입니다. AdaLN으로 $t$를 넣는 일과 텍스트를 넣는 일은 별개입니다.
- **open weights = 데이터와 코드까지 공개, 필터링은 많이 할수록 좋다?** 아닙니다. 가중치만 공개되고 데이터 수집은 비공개일 수 있어서 격차의 대부분이 데이터에 있다고 한 것입니다. 필터링은 꼭 필요하지만 지나치면 다양성을 잃습니다(필자의 주의).
- **"image 조건" = 첫 프레임만?** 아닙니다. reference(appearance), 곧 정체성을 알려 주는 참조 이미지도 포함합니다. 첫 프레임 조건은 시작 장면을 고정하고, 참조 이미지는 외형 정체성을 알려 줍니다. 서로 다른 문제입니다(필자의 구분).
- **Motion Prompting의 track embedding은 외형 정보, Wan-Move는 보조 모델이 없으니 학습이 필요 없다?** 둘 다 아닙니다. track embedding은 외형이 아니라 궤적을 구별하는 이름표이고, Wan-Move도 DiT를 파인튜닝합니다. 슬라이드 p38의 `uncond/cond`는 CFG의 두 분기가 아닙니다.
- **카메라 이동 = 물체 이동?** 아닙니다. 궤적은 화면 속 점이 어떻게 움직이는지를, 카메라는 어디서 보는지(관측 기하)를 정합니다. 전역 움직임은 둘 다로 표현될 수 있습니다.
- **PSNR을 자유 생성(T2V)에도 쓴다?** 아닙니다. 정답 영상이 있는 설정(조건 제어, VAE 재구성)에서만 의미가 큽니다. PSNR은 클수록, FVD와 EPE는 낮을수록 좋습니다.

---

## 용어집

| 용어 | 뜻 |
|---|---|
| Action | 사용자나 에이전트가 넣는 행동(키 입력 등). closed loop에서 프레임 뒤에 도착하는 조건 |
| AdaLN (adaLN-Zero) | 시간(조건) 임베딩에서 scale, shift, gate 세 값을 만들어 정규화 층에 넣는 방법(Zero는 gate를 0에서 시작한다는 뜻) |
| Appearance | 외형, 곧 "누구/무엇인가"를 알려 주는 조건(참조 이미지 등) |
| Attention map | 각 위치가 다른 어느 위치를 얼마나 참고하는지 적은 가중치 격자 |
| Causal (convolution/VAE) | 미래 프레임을 보지 않도록 패딩을 앞쪽에만 둔 구조. 그래서 앞 프레임부터 이어서 처리(스트리밍)할 수 있음 |
| CFG | classifier-free guidance. 조건 있는 출력과 없는 출력의 차이를 s배로 키워 더하는 식. `v̂ = v(∅) + s(v(c) − v(∅))` |
| CLIPSIM | 프레임과 텍스트를 CLIP으로 숫자화해 코사인 유사도를 재고 프레임에 걸쳐 평균한 값 |
| Closed loop | 조건이 모델의 출력 뒤에 도착하고 그 출력에 달려 있는 방식 |
| ControlNet | 원본 블록은 잠그고 학습 가능한 복사본을 zero conv로 이어 붙여 조건을 더하는 방법 |
| Contrastive loss | 같은 비디오의 feature끼리는 가깝게, 다른 비디오의 feature와는 멀게 만드는 loss |
| Decoupled contrastive loss | InfoNCE 분모에서 positive 항을 뺀 변형(HARIVO 식 4) |
| Dense / Sparse 조건 | 프레임마다 주는 조건(dense) 대 생성 전에 한 번 주는 조건(sparse)(교수의 정의) |
| DiT | Diffusion Transformer. 패치 토큰(이미지 조각)에 Transformer 블록을 적용한 모델 |
| Dual-stream -> Single-stream | HunyuanVideo: 초반에는 modality별로 파라미터를 따로 쓰고, 후반에는 이어 붙여 함께 씀 |
| EPE | end-point error. 지정한 궤적과 생성 영상 속 점 사이의 평균 거리 |
| FLF2V | first-last-frame to video. 첫 프레임과 끝 프레임을 조건으로 주고 그 사이를 채움(보간) |
| Flash attention | `N x N` 표를 통째로 저장하지 않고 블록 단위로 나눠 계산하는 attention 구현 |
| Flow matching | 직선 경로를 따라 움직이는 속도를 배우는 생성 방법(02장) |
| Frame-wise token | 프레임마다 다르게 붙이는 추가 텍스트 토큰(HARIVO) |
| FVD | Fréchet Video Distance. 진짜 영상과 생성 영상의 I3D feature 분포가 얼마나 먼지 잼(낮을수록 좋음) |
| h-space | U-Net 병목(가장 깊은 곳)의 feature 공간 |
| In-context (token concatenation) | 모든 condition을 토큰으로 이어 붙여 한 시퀀스 안에서 함께 self-attention |
| Inductive bias | 학습 전에 모델이나 loss에 미리 넣어 둔 가정 |
| Inflation | 사전학습 T2I를 얼리고 시간 층만 끼워 비디오 모델로 넓히는 방식(교수 표현) |
| InfoNCE | softmax + cross-entropy 꼴의 contrastive loss. 여러 후보 중 정답 하나를 고르는 분류와 같은 구조 |
| Latent | 세 가지 뜻이 있음. (a) 시작 노이즈, (b) 확산 중간 상태, (c) VAE의 압축 표현 |
| Locally continuous | 비슷한 입력을 넣으면 비슷한 출력이 나옴 |
| Mapping network | IID 노이즈를 비디오용 입력으로 바꿔 주는 앞단 네트워크(HARIVO) |
| MG sampling | mitigating gradient sampling. 추론할 때 이웃 프레임 유사도의 gradient로 결과를 보정 |
| MMDiT | 텍스트와 이미지 토큰을 modality별 파라미터로 따로 처리하되 attention은 함께 하는 DiT 변형 |
| Open loop | 모든 조건을 생성 전에 주고 한 번에 생성하는 방식 |
| Patchify / Unpatchify | latent를 토큰으로 자르기 / 출력 토큰을 latent 모양으로 합치기 |
| Plücker encoding | 화소마다 광선의 `(d, o×d)` 6차원 값으로 카메라를 적는 방법 |
| Prompt rewriter | 짧은 사용자 프롬프트를 학습 캡션처럼 자세한 프롬프트로 늘려 쓰는 도구 |
| Relative Ray Encoding | 광선 기준 국소 좌표계에서 상대 카메라 변환을 쓰는 방식. UCPE의 핵심 |
| Self-attention map loss (TRS) | 이웃 프레임 attention map의 차이를 줄이는 loss |
| Temporal layer | 이웃 프레임이 서로 보게 해 주는 층(시간 conv, 시간 attention) |
| Track embedding | 궤적마다 붙이는 고유 벡터, 곧 궤적의 이름표(Motion Prompting) |
| 3D causal VAE | 시간까지 압축하고 미래를 보지 않는 VAE(첫 프레임 1, 이후 4프레임 단위) |
| UCPE | Unified Camera Positional Encoding |
| VAE | 변분 오토인코더. latent를 정돈하는 KL 항이 있는 인코더-디코더(압축기와 복원기) |
| VBench | 16개 차원으로 나누어 비디오 생성을 평가하는 벤치마크 |
| VLM recaption | VLM(이미지와 영상을 읽는 언어 모델)으로 비디오에 자세한 캡션을 자동으로 다시 쓰는 일 |
| Zero convolution | 가중치와 편향을 0으로 시작하는 1x1 conv(ControlNet) |

---

## 더 읽을 거리

이 장에서 실제로 읽고 인용한 논문입니다(제목과 arXiv ID).

- HARIVO: Harnessing Text-to-Image Models for Video Generation (Kwon et al., ECCV 2024), arXiv 2410.07763.
- CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer (ICLR 2025), arXiv 2408.06072.
- Wan: Open and Advanced Large-Scale Video Generative Models (2025), arXiv 2503.20314.
- HunyuanVideo: A Systematic Framework For Large Video Generative Models (2024), arXiv 2412.03603.
- LTX-Video: Realtime Video Latent Diffusion (2024), arXiv 2501.00103.
- Scalable Diffusion Models with Transformers (DiT, Peebles and Xie, ICCV 2023), arXiv 2212.09748.
- Video Diffusion Models (Ho et al., 2022), arXiv 2204.03458.
- Align your Latents (Blattmann et al., CVPR 2023), arXiv 2304.08818.
- Stable Video Diffusion (Blattmann et al., 2023), arXiv 2311.15127.
- AnimateDiff (Guo et al., ICLR 2024), arXiv 2307.04725.
- Adding Conditional Control to Text-to-Image Diffusion Models (ControlNet, ICCV 2023), arXiv 2302.05543.
- Motion Prompting: Controlling Video Generation with Motion Trajectories (CVPR 2025), arXiv 2412.02700.
- Wan-Move: Motion-controllable Video Generation via Latent Trajectory Guidance (NeurIPS 2025), arXiv 2512.08765.
- CameraCtrl: Enabling Camera Control for Video Diffusion Models (ICLR 2025), arXiv 2404.02101.
- Unified Camera Positional Encoding for Controlled Video Generation (UCPE), arXiv 2512.07237.
- Go-with-the-Flow: Motion-Controllable Video Diffusion Models Using Real-Time Warped Noise (CVPR 2025), arXiv 2501.08331.

슬라이드가 인용하지만 이 장에서 직접 읽지 않은 논문: Imagen Video, Make-A-Video, Mochi, Movie Gen, MotionCtrl, ReCamMaster, TrajectoryCrafter, DragNUWA, Tora, Gen-1, Animate Anyone, GameNGen, Genie 2, DIAMOND, Cosmos 3, Generative Video Motion Editing with 3D Point Tracks, MMDiT. 이들에 대한 서술은 슬라이드 문구의 범위를 넘지 않았습니다.

---

## 부록: 읽기 안내

### A. 출처 태그

| 태그 | 뜻 |
|---|---|
| (슬라이드), (슬라이드 이미지) | 강의 슬라이드의 텍스트 / 렌더 이미지에서 직접 읽은 것 |
| (논문) | 원 논문(arXiv PDF)에서 확인한 것 |
| (강의) | 전사에서 교수가 한 말(요약 표현) |
| (일) | 필자의 직접 계산 또는 장난감 예(가정 포함) |
| (추정) | 필자의 추론 |
| 확인 불가 | 슬라이드, 논문, 전사로 확인하지 못함 |

### B. 전사 오인식 교정 (CLOVA 자동 전사)

| 전사 표기 | 해석(문맥) |
|---|---|
| 카리보 | HARIVO |
| 유니치 모델 | U-Net 모델 |
| 템플롤/템퍼롤 레이어 | temporal layer |
| 인터넷 프레임들 | 이웃(neighboring) 프레임들 |
| 스테이블 시션 | Stable Diffusion |
| VA | VAE |
| bo3 | Veo 3 |
| 원 모드 | Wan-Move |
| 댄스, 스파이스 | dense, sparse |
| 오픈 룸 / 클로즈드 룸 | open loop / closed loop |
| 컨트롤렛 | ControlNet |
| 제너럴 로고 디자인 오너 | General-Purpose Vision Learners(다음 주 04장 주제) |
| 15초 = 이미지 150장 | 30fps x 15초는 450장(구두 실수 또는 인식 오류, 확인 불가) |

### C. 일정 안내 (전사 00:00)

교수는 원래 5주 차로 계획했던 비디오 모델 관련 발표(제너럴 퍼포스 비전 러너 계열)를 다음 주에 다룬다고 했습니다. 다음 주는 교수가 출장이라 **대학원생이 대리 강의**를 하며, 교수가 그 발표를 미리 보고 수업에 써도 되겠다고 확인했다고 말했습니다. 퀴즈가 예정되어 있다고 했고 구체 범위는 전사에서 확인되지 않습니다. 다음 주 내용은 이 책의 04장(GenCeption)입니다. 전사에 "5주 차에 오디오 비디오 모델로 넘어가 보겠다"는 문장이 있으나 오인식이 겹쳐 주차 번호는 확인 불가입니다.

### D. 슬라이드-절 대응표 (video models.pdf, 48쪽)

| 슬라이드 | 이 장의 위치 | 슬라이드 | 이 장의 위치 |
|---|---|---|---|
| p1 표지 | 건너뜀 | p25 What x when 중간판 | 7.2 |
| p2 강의 계획 | 건너뜀(교재 위치는 이 책 개요) | p26 목차(2.2 강조) | 건너뜀(7.1 언급) |
| p3 Image vs Video | 1 | p27 Text | 7.3 |
| p4 Inflating T2I | 2 | p28 Image | 7.4 |
| p5 HARIVO 표지 | 건너뜀 | p29 첫 프레임 유무 | 7.5 |
| p6 HARIVO 소속 | 2 | p30 목차(2.3 강조) | 건너뜀 |
| p7 p3 중복 | 건너뜀(1에 언급) | p31 Temporal condition | 8.1 |
| p8 p4 중복 | 건너뜀(2에 언급) | p32 Structure | 8.2 |
| p9 Mapping network | 2.1 | p33 Let's use trajectories | 9.1 |
| p10 Training | 2.2 | p34 링크 페이지 | 9.1(함께 설명) |
| p11 smoothness | 2.3 | p35-36 Motion Prompting | 9.2-9.3 |
| p12 contrastive | 2.4 | p37-39 Wan-Move | 9.4-9.6 |
| p13 Frame-wise tokens | 2.5 | p40 목차(2.4 강조) | 건너뜀 |
| p14 QR 표지 | 건너뜀(2에 언급) | p41 Viewpoint | 10 |
| p15 inflation 참고문헌 | 3 | p42 목차(2.5 강조) | 건너뜀 |
| p16 Limitations | 4 | p43 Motion | 11.1 |
| p17 Part 1 | 5.1 | p44 Audio/Speech/Multi-shot | 11.2 |
| p18 네 축 | 5.1 | p45 Action? | 12.1 |
| p19 Latent | 5.2 | p46 open/closed loop | 12.2 |
| p20 Architecture | 5.3 | p47 What x when 최종판 | 12.3 |
| p21 Conditioning | 5.4 | p48 Thank you | 건너뜀 |
| p22 Data | 5.5 | (슬라이드에 없는 보충) | 13(평가) |
| p23 Timeline | 6 | p24 Part 2 목차 | 7.1 |

### E. 이전 판본의 불확실성 중 해소된 것과 남은 것

**해소됨.**
- HARIVO의 소속: 슬라이드 p6의 이미지에서 Yonsei University, Adobe, UIUC, Portland State University, GivernyAI가 읽힘(논문 첫 쪽과 일치).
- "Decoupled" contrastive loss의 이름과 식: 논문 식 (4)로 확인(분모에서 positive 항 제거, `τ=0.1`, negative 큐).
- Go-with-the-Flow의 warped noise: optical flow로 warp한 시간적 상관 노이즈, 공간적 가우시안 유지(논문 초록).
- Wan-Move의 `uncond/cond`: 교수가 얹은 주석이며 채널 concat은 논문으로 확인. CFG 분기 해석은 채택하지 않음.
- UCPE: 논문(arXiv 2512.07237)을 찾아 Relative Ray Encoding, 1% 미만 adapter 확인.
- zero convolution: 논문 Fig. 2 캡션으로 확인(`1x1` conv, 가중치와 편향 0 초기화).
- Plücker, AdaLN-Zero, 3D RoPE 분할, Wan-VAE의 `1+T` 구조: 논문으로 확인.

**남음 (확인 불가).**
- HARIVO mapping network 출력의 실제 상관 구조(논문이 측정하지 않음).
- p14 QR 코드의 목적지.
- Wan의 prompt rewriter 세부, 2026년 모델들(Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2)의 사양, Veo 3, Sora, Kling, Seedance, Genie 3의 세부.
- DragNUWA, Tora, Gen-1, Animate Anyone, GameNGen, Genie 2, DIAMOND의 구조 세부.
- p43의 슬라이드에 이어지는 데모 영상의 내용(PDF에는 정지 이미지).
- 퀴즈 범위와 5주 차/오디오-비디오 주차 번호.
- "15초 = 150장" 발언의 원인.

### F. 이전 판본(리뷰 보고서)의 지적 반영

(1) Week5 전사가 Audio-Video가 아니라 GenCeption 발표라는 점을 부록 C에 반영. (2) `112,112² = 1.2569 x 10^10`(증가율 0.92%)로 정정. (3) p38 `uncond/cond`는 CFG 분기가 아니라 교수가 두 입력 텐서에 붙인 주석으로 정정. (4) HARIVO 소속은 p6 이미지로 근거를 확보. (5) p3 하단의 그림(데이터베이스, 서버실, 불타는 돈)은 렌더 이미지로 직접 확인해 서술. (6) 00:00 일정 안내를 부록 C에 반영. (7) 카메라의 "두 방향"(절대/상대)은 전사 "절대적으로"와 슬라이드 p41의 분류로 연결. (8) VLM 캡션의 함정과 prompt rewriter의 연결을 5.5절과 7.3절에 반영. 또한 모든 계산 수치(46.8, 111,600, 30.7, 15.2, 0.430, 0.181, 0.46%, 131,040, 0.16%, Euler)는 이번 판에서 다시 계산했습니다.
