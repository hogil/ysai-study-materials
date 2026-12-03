# 03. Video Models (v2) (video models.pdf, 48p / 2026-09-21 강의, Week4 전사)

> **이 문서를 읽는 법**
> - 출처 태그: **무태그 = 슬라이드 또는 전사(교수 발언)에 있는 내용**, **(일) = 일반 지식(필자 보충)**, **(필자 추정) = 슬라이드/전사에 근거가 없는 해석**, **(전사 불명) = CLOVA 오인식으로 교수 발언을 확인할 수 없음**, **(계산) = 필자가 python으로 재계산한 수치**, **(가정) = 설명을 위해 임의로 둔 숫자**.
> - 전사는 CLOVA 자동 인식이라 오인식이 많다. 예: "카리보" = HARIVO, "유니치 모델" = U-Net 모델, "템플롤/템퍼롤 레이어" = temporal layer, "VA" = VAE, "bo3" = Veo 3, "원 모드" = Wan-Move, "댄스/스파이스" = dense/sparse, "오픈 룸/클로즈드 룸" = open loop/closed loop, "컨트롤렛" = ControlNet. 문맥으로 교정해 적는다.
> - 시험 출제 예측은 교수가 "시험에 나온다"고 직접 말한 구간이 이 전사 전체에 **없다**. 그래서 §14의 "중요 포인트"는 "교수가 반복/강조한 것 + 슬라이드 구조상 핵심"이라는 필자 판단이며, 출제 확정이 아니다.
> - 그림은 슬라이드 PDF를 110dpi로 다시 렌더한 것(`figures/03_pXX_hi.png`)이다. 그림에서 읽지 못한 부분은 "확인 불가"로 적었다.
> - 수식에서 flow matching의 부호 규칙은 02장(02_flowmatching.md)을 따른다: X_t = (1-t)X_0 + t X_1, X_0 = 노이즈, X_1 = 데이터, 정답 속도 = X_1 - X_0, 샘플링은 t: 0 -> 1.

---

## 0. 한 장 요약과 이 덱의 위치

### 0.1 한 장 요약
1. 비디오 = 이미지 + 시간 축이다. 그래서 **연산량과 데이터가 폭증**한다. 그래서 처음에는 "이미지 모델을 부풀려서(inflate) 비디오로" 가는 길을 택했다: **Frozen T2I + temporal layer만 학습 + 공개 데이터/기존 backbone**.
2. 이 방식의 한계 3가지: (1) frame별 2D VAE는 시간 중복을 압축하지 못함, (2) factorized attention은 대각선(시간+공간 동시 이동)을 못 따라감, (3) 얼린 이미지 prior가 움직임 크기를 제한.
3. 그래서 **video-native 설계**로 이동했다. 4개 축: **Latent(3D causal VAE) / Architecture(patchify + full 3D attention DiT) / Conditioning(cross-attention vs in-context) / Data(VLM recaption + 필터링)**.
4. 생성 제어(Part 2)는 **"무엇을 지정하나(content, appearance, structure, viewpoint, motion, dynamics) x 언제 주나(생성 전 한 번 / frame별 open loop / frame별 closed loop)"** 2차원 표로 정리한다.
5. closed loop(액션이 모델이 프레임을 낸 뒤에 도착) = **월드 모델로 가는 다리**. 이 덱은 거기까지 열어두고 끝난다.

### 0.2 이 덱이 강의 전체에서 차지하는 자리
- 슬라이드 p2 강의계획: 1. Course Introduction & 생성모델 기초 리뷰, 2. Flow Matching, **3. Video Models**, 4. Audio-Video Models + 퀴즈1, 5. Video Models are General-Purpose Vision Learners, 6. Diffusion Forcing, 7. World Models, 8. Physics + 퀴즈2, 9. VLM, 10-11. VLA(+퀴즈3), 12-14. Recent papers, 15. 기말고사.
- **일정 안내 (전사 00:00, 확인된 부분만)**: 교수는 "원래 5주 차에 계획되어 있던" 내용을 언급하고, **다음 주(Week5)에는 교수가 출장이라 대학원생이 대리 강의**를 하며, 퀴즈가 예정되어 있다고 말한다. 교수는 그 발표를 **미리 보고 이 수업에 써도 된다고 확인했다**고 한다("믿고 들어주셔도 되고요"). 이어서 "퀴즈를 보고 뒤에 내용으로 5주 차 내용을 해 주실 예정"이라고 한다. 한 가지 더 "5주 차에 오디오 비디오 모델로 넘어가 보겠다"는 문장이 있으나 CLOVA 오인식이 겹쳐 주차 번호가 정확한지는 **(전사 불명)**이다.
- 이 "다음 주 대리 강의" 내용은 04장(GenCeption / Video models are zero-shot learners, p2의 "5. Video Models are General-Purpose Vision Learners"에 해당)이다. 즉 Week5 전사는 Audio-Video 논문이 **아니다**(매핑 문서의 서두 서술 오류는 `parts/mapping_fix_note.md` 참고).
- 교수는 "저번 시간(Week3)까지는 U-Net 모델 기준으로 대부분 설명했다"고 말하고 이 덱에서 비디오 모델로 넘어간다. 즉 **02장 flow matching(속도 예측)을 알고 있다는 전제**다.
- 퀴즈 범위: "퀴즈는 다음 주"라는 말 외에 구체 범위는 **(전사 불명)**. 시험 범위에 대한 교수의 직접 발언은 이 덱 전사에 없다.

### 0.3 이 덱을 푸는 질문 사슬 (읽는 순서 가이드)
```
[문제] 비디오는 너무 비싸다
   -> [1차 해법] 이미지 모델을 얼리고 시간 층만 끼워 넣자 (inflation, HARIVO)
        -> [한계] VAE / attention / prior 세 가지가 발목을 잡는다
             -> [2차 해법] 처음부터 비디오용으로 설계 (4축: Latent, Architecture, Conditioning, Data)
                  -> [새 문제] 품질만 좋아선 안 되고 "원하는 것"을 만들어야 한다
                       -> [Part 2] 무엇을 x 언제 주는가 (text, image, pose, 궤적, 카메라, action)
                            -> [끝] action이 프레임 뒤에 도착하면 = closed loop = 월드 모델
```

---

## 1. 이미지 생성 vs 비디오 생성 (p3, p7)

![이미지 vs 비디오 확산 U-Net과 비용 아이콘 (p3)](figures/03_p03_hi.png)

### 1.1 슬라이드 p3 그림 해설
- **위쪽 왼쪽 (Image)**: 노이즈가 섞인 이미지 x_t(고양이 사진)와 시간 표현(Time Representation, t를 FC layer에 통과시킨 것)이 U-Net(보라색 막대)에 들어가 ε_θ(x_t, t)를 낸다. 즉 "노이즈를 예측하는 U-Net". 입력/출력이 **2D 이미지 모양**.
- **위쪽 오른쪽 (Video)**: 구조는 같은데 입력/출력이 **정육면체(시간 축이 늘어난 3D 덩어리)**이고 U-Net 그림도 더 크다. "같은 U-Net 형태인데 데이터가 한 차원 늘었다"를 보여준다.
- **아래쪽**: 데이터베이스 아이콘 + 서버실 사진 + 돈이 불타는 그림. 직접 말은 안 하지만 슬라이드 맥락상 "데이터, 계산, 비용이 폭증한다"는 뜻이다(전사 01:23의 "계산도 많이 늘어나고 데이터셋도 많이 늘어납니다"와 일치). 근거: 렌더 확인.
- 이 그림은 **02장까지 배운 "노이즈 예측(diffusion) 또는 속도 예측(flow matching) 네트워크"가 U-Net이었다**는 것을 상기시킨다. 교수: "저번 시간까지는 U-Net 모델을 기준으로 설명".

### 1.2 핵심 개념 (쉬운 정의)
- 이미지: 가로 x 세로 x RGB 3. 해상도가 커지면 이미 값이 많다.
- 비디오: 여기에 **시간 축**이 하나 더 있다. 교수: "30fps 비디오라면 1초면 이미지 30장" (00:00-01:23). 그래서 계산도 데이터도 크게 늘어서 "작은 연구실은 하기 어렵고 큰 기업만 비디오 모델을 연구할 수 있다".
- "이걸 어떻게 효율적으로 하지"가 **비디오 모델 연구의 출발점**이다.

> 전사 주의: 교수가 "15초면 이미지 150장"이라고 말한 것으로 인식되는데 30fps x 15s = 450장이다. 전사 오류인지 구두 실수인지 **확인 불가**. 아래 표는 직접 계산한 값.

### 1.3 구체 수치 (계산)
| 항목 | 값 |
|---|---|
| 이미지 1장, 1280x720x3 | 2,764,800 값 |
| 30fps, 1초 | 30장 = 82,944,000 값 |
| 30fps, 15초 | 450장 = 1,244,160,000 값 (약 1.24 G) |
| 30fps, 1분 | 1,800장 |

- 비유 (일): 사진 한 장이 책 한 페이지라면 15초 영상은 450페이지짜리 책이다. 그런데 그 450페이지는 거의 같은 내용이 조금씩 바뀐 것이다. 이 "조금씩만 바뀜"(시간 중복)을 이용하지 못하면 낭비가 크고, 이용하려는 것이 뒤의 3D VAE의 동기다.

### 1.4 왜 이미지 모델에서 출발했나
- T2I(text-to-image) 모델이 이미 잘 발전했다(전사: "스테이블 디퓨전 나오고 등등"). "비디오는 이미지의 연속이니까 이미지 모델을 불려서 쓰면 되지 않을까"라는 발상.
- 비디오 학습 데이터는 비싸다. 교수: 메타는 인스타그램, 구글은 유튜브 같은 데이터가 있지만 학교 수준에서는 접근할 수 없다. 남이 모아둔 공개 데이터와 기존 backbone(고민/실험/하이퍼파라미터 튜닝을 많이 한 새 아키텍처가 아니라 "기존에 있던 걸 적당히 가져다 쓰는" 방식)만으로 해야 한다 (p4 "Public dataset / backbones", 전사 02:37-03:51).

### 스스로 점검 (1장)
1. Q. 30fps, 1280x720 비디오 1초는 이미지 1장 대비 값이 몇 배인가? A. 30배(82,944,000 / 2,764,800). 해상도가 같으면 프레임 수 배.
2. Q. 비디오 모델 연구가 "큰 기업 위주"인 이유 두 가지는? A. 연산량 증가, 필요한 데이터셋 증가(+그 데이터의 수집 비용).
3. Q. 왜 "이미지 모델을 불리자"는 발상이 자연스러운가? A. T2I가 이미 잘 되어 있고 비디오는 이미지의 연속이므로.

---

## 2. Inflating text-to-image model, HARIVO (p4-p14)

> HARIVO (ECCV 2024)는 **교수 연구실 논문**이다. 교수: "제가 저희 연구실에서 한 논문을 제일 잘 아니까 그걸 중심으로" (03:51). 슬라이드 p5의 저자 목록에는 Mingi Kwon, Seoung Wug Oh, Yang Zhou, Difan Liu, Joon-Young Lee, Haoran Cai, Baqiao Liu, Feng Liu, Youngjung Uh가 있다(소속은 슬라이드에 없다; 연세대/Adobe 등 소속은 (일) 정도로만 알고 있고 슬라이드 근거는 없다).
> 교수: "아키텍처는 검색하면 나오는 거라 자세히 다루지 않고 **loss가 중요**하다" (09:42-10:45). 그래서 이 절의 핵심은 **네 가지 아이디어(mapping network, 두 보조 loss, frame-wise token)와 그 loss 식**이다.

### 2.1 전체 구조 (p4, p8)

![HARIVO 전체 개요 (p4)](figures/03_p04_hi.png)

**슬라이드 요약**: "Frozen T2I model / Train temporal layers / Public dataset, backbones".

**그림 블록별 해설 (렌더에서 확인)**
- **회색 모래시계(U-Net) 모양** = 원래 있던 **Frozen T2I model**. 눈송이(❄) 아이콘 = 얼림(학습 안 함).
- **주황색 막대들** = 회색 층 사이사이에 끼워 넣은 **Injected temporal layers**. 불꽃(🔥) 아이콘 = **여기만 학습**.
- **맨 왼쪽 주황 세로 막대** = **Mapping network**. 입력(노이즈 프레임들)이 가장 먼저 지나는 곳.
- **아래쪽 "text" -> 주황 박스** = **Frame-wise token generator**. 텍스트에서 프레임별 토큰을 만들어 U-Net의 여러 층(아래 가지선)에 넣는다.
- **회색 화살표(오른쪽 위)** = 두 보조 loss가 걸리는 위치: **Temporal regularized self-attention loss**(self-attention 근처 화살표)와 **Decoupled contrastive loss**(U-Net 중간 feature 쪽 화살표).
- 데이터 흐름: (노이즈가 섞인 비디오 latent 프레임들) -> Mapping network -> U-Net(회색+주황 교대) -> 출력. 텍스트는 token generator를 거쳐 cross-attention 쪽으로 들어간다.

**temporal layer 형태**: 초기에는 이웃 시간끼리 보게 하는 **시간 축 convolution**, 그 외 **self-attention을 시간 축에 full로** 넣는 등 다양. 교수: "이웃하는 프레임들을 연결해서 서로 보게 해주는 부분이 있어야 하는데 그걸 중간에 temporal layer라고 넣어놨다".

> 왜 얼리나(프리즈하나)? (일, 교수 발언 취지와 일치) 이미지 모델은 이미 방대한 이미지로 학습된 좋은 능력이 있다. 새로 시간 층을 학습시키면서 이미지 능력까지 망가뜨리지 않으려고 얼린다. 학습해야 할 파라미터도 훨씬 적다.

### 2.2 Mapping network (p9)

![Mapping network (p9)](figures/03_p09_hi.png)

#### 쉬운 정의
"비디오용 노이즈를 이미지 모델이 소화하기 좋은 모양으로 바꿔 주는 앞단 번역기."

#### 풀려는 문제
- 생성 모델은 **랜덤 노이즈에서 출발**한다 (교수 05:36). 얼린 이미지 모델은 "노이즈 하나 -> 이미지 하나"에 능숙하다.
- 이미지 모델은 "입력 노이즈가 비슷하면 결과도 비슷하다"(**locally continuous** 가정, 교수 발언). 비디오의 이웃 프레임은 비슷해야 하므로, 이미지 모델 입장에서는 **이웃 프레임에 들어가는 노이즈도 비슷해야** 자연스럽다.
- 그런데 비디오 모델은 **비디오 크기의 독립 랜덤 노이즈**를 입력받는다. 이웃 프레임의 노이즈가 서로 "**전혀 상관없다**"(교수). 이 갭을 메우는 것이 mapping network.

#### 그림 블록별 해설 (p9)
- 왼쪽: 고양이 프레임 3장(쌓여 있음) + "+" + 노이즈 3장 = **노이즈가 섞인 비디오 입력 x_t**.
- 주황 막대 **l_θ^M** = mapping network (θ = 학습되는 파라미터, 위첨자 M = Mapping).
- 오른쪽 U-Net: 회색 박스 **φ** = 얼린 이미지 모델의 파라미터, 주황 박스 **θ** = 삽입된 temporal layer 파라미터.
- 흐름: 입력 -> l_θ^M -> (φ와 θ가 교대로 있는) U-Net -> 출력.
- 슬라이드 문장: "Video models deal with similar but different latents from image models."(비디오 모델이 다루는 latent는 이미지 모델의 것과 비슷하지만 다르다.)

#### 어원
GAN 시절 z를 generator에 바로 넣지 않고 **mapping network로 다른 벡터를 만든 뒤** 생성하면 더 잘 되던 흐름에서 이름을 가져왔다(교수 08:26). 교수: "저희는 이걸 **제일 중요하게** 생각했다" (05:36).

#### 쉬운 비유 (일)
이미지 모델은 "서로 닮은 재료(노이즈)를 넣으면 서로 닮은 요리(이미지)가 나오는" 요리사다. 비디오 모델이 재료를 프레임마다 아무렇게나 던져주면 요리가 제각각이 된다. 그래서 던져주는 재료를 "서로 닮게" 손봐 주는 전처리 담당이 mapping network다.

#### 수치로 보는 감각 (계산, (일) 개념 설명용)
- 독립인 두 가우시안 노이즈 벡터(차원 d=10,000)의 코사인 유사도는 대략 0 근처(기대 크기 1/sqrt(d) = 0.01; 시뮬레이션 한 번에서 -0.014). 즉 "이웃 프레임 노이즈가 전혀 상관없다"의 구체적 모습.
- 반대로 "이웃과 상관을 0.9 준" 노이즈(e3 = 0.9 e1 + sqrt(1-0.81) e2)의 코사인 유사도는 약 0.90(시뮬레이션 0.8995). 이미지 모델이 "비슷한 프레임"을 만들려면 이런 쪽이 자연스럽다.
- mapping network가 **정확히 이런 상관 노이즈를 만든다고 슬라이드/전사가 말하지는 않는다**. 전사는 "이웃 프레임들의 상관없는 노이즈를 받아서 이미지 모델이 이웃 프레임들로 부드럽게 바꿔내도록, 이미지 모델이 받기 좋은 형태로 만들어주는" 정도만 말한다. 구체 내부 동작은 (전사 불명)/확인 불가.

#### 흔한 오해
- "mapping network = 프레임들을 이어주는 temporal layer"가 아니다. 입력 쪽(노이즈 -> 이미지 모델 입력)을 손보는 앞단이다.
- "mapping network가 있으면 다 해결"이 아니다. 교수: "그것만 도입하면 잘 되냐 하면 그건 아니고"(09:35) 그래서 아래 loss들이 추가된다.

### 2.3 Training: 주 loss 두 개 (p10)

![Training: denoising loss + regularization loss (p10)](figures/03_p10_hi.png)

#### 목표
비디오 모델이 **이미지 모델의 좋은 능력을 잘 가져다 쓰되**, 시간 일관성을 학습하게 한다.

#### 두 loss
1. 일반 diffusion **denoising loss**(보통 쓰는 것).
2. **Regularization loss**: 비디오 모델 출력이 이미지 모델 출력과 너무 멀어지지 않게. 슬라이드 문장 "the video model == the image model"(비디오 모델 = 이미지 모델이 되도록).

#### 수식 (슬라이드 p10)
L_reg = λ_t || f_{l_θ^M, θ, φ}(x_t, t, c) − f_{l_θ^M, φ}(x_t, t, c) ||²₂
- φ = 얼린 이미지 모델 파라미터, θ = temporal layer 파라미터, l_θ^M = mapping network.
- **첫 항**: mapping network + temporal layer(θ) + 이미지 모델(φ)을 모두 통과한 출력 = 비디오 모델 출력.
- **둘째 항**: temporal layer를 **빼고** mapping network + 이미지 모델(φ)만 통과한 출력 = "이미지 모델처럼 동작할 때"의 출력. (둘 다 아래첨자에 l_θ^M이 있으므로 두 경로 모두 mapping network는 통과한다. 그림에서는 아래 화살표가 주황 θ 블록을 건너뛰는 경로.)
- 두 출력의 차이(제곱 L2)를 작게 -> "멀리 가지 마세요"라는 제약(교수 11:45). λ_t는 가중치.

#### 그림 블록별 해설 (p10)
- 입력(노이즈 낀 프레임들)이 l_θ^M(🔥)을 지나 U-Net으로 들어가며, 두 갈래 화살표: **위 화살표**는 주황 temporal layer들을 다 통과해 f_{l,θ,φ}(x_t,t,c)로, **아래 화살표**는 주황을 통과하지 않고 f_{l,φ}(x_t,t,c)로 나간다. 둘의 차이를 L_reg로 보낸다(오른쪽 위 큰 화살표).
- 오른쪽 위 ❄ = 이미지 모델 파라미터 고정.

#### 아주 작은 수치 예시 (계산, (일) 개념용)
네트워크 출력 4개 값이 비디오 경로 a = [1.0, 2.0, 0.5, -1.0], 이미지 경로 b = [0.8, 2.5, 0.5, -0.5]라고 하자(가정).
- 차이 = [0.2, -0.5, 0, -0.5], 제곱합 = 0.04 + 0.25 + 0 + 0.25 = **0.54**.
- λ_t = 0.5면 L_reg = **0.27**. temporal layer가 이미지 모델 출력에서 멀어질수록 이 값이 커져 "멀리 가지 마"의 벌칙이 된다.

#### 흔한 오해
- "L_reg는 정답(진짜 비디오)과 비교한다"가 아니다. **정답과가 아니라 '같은 입력을 이미지 모델 경로로 통과시킨 출력'과 비교**한다.
- "temporal layer를 쓰면서 이미지 모델에 가깝게 하면 움직임이 안 생기는 것 아닌가?" -> 그래서 뒤의 frame-wise token(움직임을 키우는 장치)이 필요하다. 한 loss는 "이미지 품질 유지", 다른 장치는 "움직임 허용"을 맡는다 (필자 해석; 슬라이드에 이 대립 구도 서술은 없음).

### 2.4 Smoothness loss: Temporal regularized self-attention loss (p11)

![Smoothness loss: 이웃 프레임의 self-attention map 차이 (p11)](figures/03_p11_hi.png)

#### 목표
이웃 프레임은 비슷해야 한다. 교수 예: 토끼였던 것이 다음 프레임에서 갑자기 쥐가 되면 안 된다.

#### 왜 self-attention map인가
이미지 모델이 얼려 있으니 모델 **내부 feature**가 이웃 프레임끼리 비슷하기를 바랄 수 있다. 교수: feature 자체를 거는 것보다 "조금 더 좋은 변형으로 찾아본 것이 **self-attention map이 비슷하면 된다**"는 것. self-attention map = "각 레이어에서 다음 픽셀을 만들 때 **전체 중 어디로부터 단서를 얻는가**를 히트맵으로 그린 것"(교수), 밝을수록 가중치 높음, 어두우면 낮음.

#### 수식 (슬라이드 p11)
L_TRS = Σ_{i=1..N} Σ_{j=2..F} λ_i | A_i^(j) − A_i^(j−1) |
- i = 레이어 번호(교수: "제 기억에 레이어 번호였을 것"), j = 프레임 번호(2번부터 F까지), A_i^(j) = i번째 레이어의 j번째 프레임 self-attention map, N = 레이어 수, F = 프레임 수.
- 이웃 프레임(j와 j-1)의 attention map의 **절대 차이**를 모든 레이어/프레임에 대해 합친다.

#### 그림 블록별 해설 (p11)
- 왼쪽 위: 토끼 프레임들(F장) + 노이즈 -> U-Net 그림.
- 왼쪽 아래: **i-th Spatial layer**를 확대하면 [ResBlock | **Self-Attention(초록, 강조)** | Cross-Attention] 순서. 여기서 self-attention의 map을 꺼낸다.
- 오른쪽 큰 대괄호 "Self-Attention Maps": 프레임 (1), (2), (3), ..., (F-1), (F)마다 5x5쯤의 히트맵(노랑=높음, 보라=낮음). 가운데 **"-" 기호**는 "(F)의 map - (F-1)의 map"처럼 이웃끼리 뺀다는 표시.
- 상단 점선 사각형 (1), (F)는 어느 프레임의 map인지 가리키는 표시.

#### 아주 작은 수치 예시 (계산, (일) 개념용)
3프레임, 2x2 attention map이 있다고 하자(가정; 실제 map은 훨씬 크다).
- A^(1) = [[.1,.2],[.3,.4]], A^(2) = [[.1,.25],[.3,.35]], A^(3) = [[.4,.1],[.1,.4]].
- |A^(2)-A^(1)|의 합 = 0.05 + 0.05 = **0.10** (부드러운 변화, 작은 벌칙).
- |A^(3)-A^(2)|의 합 = 0.3 + 0.15 + 0.2 + 0.05 = **0.70** (프레임 3에서 attention이 확 바뀜, 큰 벌칙).
- 한 레이어 기준 L_TRS = λ_i x (0.10 + 0.70) = 0.8 λ_i. 급변하는 프레임이 있을수록 커진다.

#### 교수의 관점
"사람이 알고 있는 **prior(사전 지식)를 모델/loss에 주입**한 것"(14:03). p15에서도 HARIVO를 "additional inductive biases that we know about videos"로 요약. **inductive bias** = 모델이 학습 전에 가지고 있는 가정(여기서는 "이웃 프레임은 비슷해야 한다").

### 2.5 Contrastive loss (p12)

![Contrastive loss (p12)](figures/03_p12_hi.png)

#### 쉬운 정의
"같은 비디오에서 뽑은 두 프레임의 중간 feature는 가깝게, 다른 비디오의 feature와는 멀게."

#### 가정과 이유
- 한 비디오의 프레임들은 보통 같은 물체/내용을 담는다(사자 영상이면 사자가 계속 나온다). 따라서 **같은 비디오의 무작위 두 프레임의 중간 feature는 유사**해야 하고, **다른 비디오**는 다른 내용을 담으므로 feature가 **비유사**해야 한다 (교수 14:39-15:43).

#### 그림 블록별 해설 (p12)
- 왼쪽: 사자 프레임들(주사위 그림 "Randomly chosen frames" = 무작위로 두 프레임 선택) + 노이즈 -> U-Net.
- U-Net 중간 병목에서 나오는 **h** = 중간 feature (파란 막대 둘 = 두 프레임의 feature).
- 각 feature는 **Projection layer g_θ(·)**(주황 박스)를 통과해 **z^(1), z^(2)**(파란 막대)가 된다.
- z^(1)과 z^(2) 사이: **Maximize similarity**(같은 비디오 = positive).
- 위쪽의 갈색 막대 6개 묶음 "other videos" -> g_θ -> **Minimize similarity**(다른 비디오 = negative). 이 other videos feature는 이전 학습 iteration에서 뽑아 저장해 둔 것(교수 설명).

#### 구현 포인트
- 다른 비디오의 feature를 매번 새로 샘플해 계산하면 비싸다. 그래서 **다른 학습 iteration 중에 뽑아 미리 저장한 feature**를 negative로 쓴다 (교수 15:43-17:06; 슬라이드의 "other videos" 박스).
- 수식 형태는 **softmax + cross-entropy**, 즉 **분류 문제와 같은 구조**다. 교수 칠판 예(17:06-19:59): 고양이 crop 2장, 강아지 crop 2장이 있을 때(1,2번 = 고양이, 3,4번 = 강아지) 같은 고양이 쌍은 유사도가 높고 강아지와는 낮아야 한다. 입력(1번)이 들어갔을 때 "다른 애들 중에 누가 나와 같은 종류인가"를 맞히는 분류로 보고 정답(2번)의 softmax 값을 키우는 cross-entropy.
- 교수 발언: "컨트라스티브라고 하면 대부분 이런 방식을 떠올린다. 엄밀하게는 다른 방식(hard negative 등)도 있지만 **제일 흔하고 요즘 제일 잘 된다고 알려진 방법은 이거라서 기억해 두시면 좋겠다**". CLIP 학습, self-supervised learning과 연결해서 알아두라고 함 (18:46-19:59).
- 이름이 "**Decoupled** contrastive loss"인 이유는 슬라이드/전사에 설명이 없다 -> **확인 불가**. (일) Decoupled Contrastive Learning(DCL)은 InfoNCE 분모에서 positive 항을 빼는 변형으로 알려져 있다. HARIVO가 정확히 어떤 식을 쓰는지는 슬라이드에 없다.

#### 아주 작은 수치 예시 (계산): InfoNCE
anchor와의 유사도 logit이 positive 2.0, negative 3개가 0.5, 0.2, 0.1이라 하자(가정; 일반 InfoNCE 식 (일), HARIVO의 구체 식은 슬라이드에 없음).
- 분모 = e^2.0 + e^0.5 + e^0.2 + e^0.1 = 7.389 + 1.649 + 1.221 + 1.105 = **11.364**
- p(positive) = 7.389 / 11.364 = **0.650**, loss = −ln 0.650 = **0.430**
- positive logit이 3.0으로 올라가면: 분모 24.061, p = 20.086/24.061 = **0.835**, loss = **0.181**(소수 셋째 자리까지 0.1806). positive를 당기고 negative를 밀수록 loss가 감소.
- 기준선: 4개가 모두 같은 logit이면 p = 0.25, loss = ln 4 = **1.386**. 0.43은 이보다 한참 낮으니 "positive를 꽤 잘 구분하고 있다"는 뜻.
- 비교용 (일) Decoupled 변형: 분모에서 positive 항을 빼면 loss = −2.0 + ln(e^0.5+e^0.2+e^0.1) = −2.0 + ln 3.975 = **−0.620**(부호가 음수일 수 있음, 값 자체보다 "positive는 올리고 negative는 내린다"는 방향이 핵심).

#### 흔한 오해
- "contrastive loss = 같은 프레임 두 장의 pixel 차이를 줄이는 것"이 아니다. **중간 feature(투영된 z)** 의 유사도를 다룬다. (교수도 처음엔 "뺄셈해서 작아져야 한다 하는 loss"와 구분해서 설명했다: "죄송해요. 여기선 그렇게 안 하고 컨트라스티브 로스를 사용했는데".)
- negative를 "같은 배치의 다른 비디오"로만 쓰는 것이 아니다. 여기서는 **저장해 둔 이전 iteration의 feature**.

### 2.6 Frame-wise text tokens (p13)

![Frame-wise text tokens (p13)](figures/03_p13_hi.png)

#### 문제
이미지 모델은 같은 condition을 받으면 같은 출력을 내려 한다. 그런데 비디오의 이웃 프레임은 조금씩 달라야 한다(다리가 엇갈림 등). 슬라이드 문장: "Each frame should be free from a video description"(각 프레임이 비디오 설명에 얽매이지 않고 자유로워야 한다).

#### 해법과 그림 블록별 해설 (p13)
1. 왼쪽 위 초록 박스 **"A video of human"**(텍스트) -> **Tokenizer** -> **Embedding Lookup** -> 회색 칸 4개 **M x D** (M = 토큰 수(예: 4), D = 임베딩 차원).
2. 작은 네트워크 **t_θ(·)**(주황 박스)가 이 임베딩을 받아 **프레임마다 다른 추가 토큰**, 크기 **F x K x D**(F = 프레임 수, K = 프레임당 추가 토큰 수; 노랑 그라데이션 격자)를 만든다.
3. 오른쪽 큰 격자: F행(프레임) x (M + K)열. 왼쪽 회색 M칸 = **모든 프레임이 공유하는 텍스트 토큰**, 오른쪽 노랑 K칸 = **프레임마다 다른 추가 토큰**. 곡선 화살표가 t_θ 출력이 오른쪽에 **붙는** 것을 보여준다.
4. 이 (M+K)개 토큰이 **Cross-Attention**으로 들어간다(아래 화살표).
- 교수: 문장 단어 수(예: 4)를 M으로 두고 프레임마다 다른 K개를 덧붙여 "프레임마다 condition을 조금씩 바꿔주세요"를 기대하며 학습한다 (21:03). "항상 이렇게 되지는 않겠지만 예시용".

#### 아주 작은 수치 예시 (계산)
슬라이드 그림 크기대로 F=4, M=4, K=3이면 프레임 x 토큰 격자는 4 x 7 = **28칸**, 그 중 프레임별로 다른 칸은 F x K = **12칸**, 나머지 16칸(4 x 4)은 프레임 간 공유 텍스트. (가정: D=768이면 값 개수는 28 x 768 = 21,504, 그 중 프레임별 값은 12 x 768 = 9,216.)

#### Ablation (교수 21:52)
이 모듈을 **빼고** 학습: 이웃 프레임이 매우 비슷하고 움직임이 작아서 사람이 걸을 때 **미끄러지듯(sliding)** 간다. **넣고** 학습: 이웃 프레임 사이 움직임이 커져서 다리가 엇갈리는 것이 잘 나온다. 프레임 간 차이가 꽤 있어도 **여전히 부드럽다**.

#### 흔한 오해
- "프레임마다 완전히 다른 프롬프트를 준다"가 아니다. 공유 M개 + 프레임별 K개 **추가**이므로 비디오 전체 설명은 유지되고 프레임별 미세 차이만 허용한다.

### 2.7 데이터와 결과 (p4)
- **공개 데이터셋만으로 학습**했다. 교수 (22:53-23:46): 여러 곳에서 비디오를 크롤링한 공개 데이터에는 **워터마크**(Shutterstock 등)가 잔뜩 들어 있어서 다들 이런 걸 안 만들려고 하는데, "저희는 **반대로 public dataset만으로 했다는 증명**으로 이런 게 들어 있다". 데모 영상(05:00-05:36)에서 곰이 걷고, 말이 걷고(뒤에 Shutterstock 워터마크가 보임), 우주비행사가 날고, 거대한 해파리가 풍선처럼 하늘에 떠다닌다.
- 평가: "비디오가 약간 조악하긴 한데 요즘 기준에서는 그렇지만 당시 기준에는 되게 잘 만든 것". 25:24에서도 "요즘 비디오 모델처럼 고화질은 아니고 많이 찌글찌글하다"고 인정.

### 2.8 HARIVO 구성요소 한눈에 보기

| 구성요소 | 해결하려는 문제 | 작동 위치 | 핵심 식/형태 | 빼면(교수 설명) |
|---|---|---|---|---|
| Mapping network l_θ^M | 이웃 프레임 노이즈가 무상관인데 이미지 모델은 "비슷한 노이즈 -> 비슷한 출력"을 기대 | 입력 앞단 | 네트워크 | 이웃 프레임이 부드럽게 이어지지 않음(교수: 가장 중요하게 생각) |
| Regularization loss | 비디오 모델이 이미지 모델 능력에서 멀어짐 | 출력 | L_reg = λ_t ‖f(θ,φ) − f(φ)‖² | 이미지 품질 저하 위험 (필자 해석) |
| Smoothness loss (TRS) | 이웃 프레임이 달라 보이지 않게 | self-attention map | L_TRS = ΣΣ λ_i abs(A^(j) − A^(j−1)) | 프레임 간 내용 급변 |
| Contrastive loss | 같은 비디오의 프레임은 같은 semantics | 중간 feature h -> z | softmax+CE, 저장된 negative | 비디오 내 내용 일관성 약화 (필자 해석) |
| Frame-wise token | 같은 condition이면 같은 출력 -> 움직임 작음 | cross-attention 입력 | F x K x D 추가 토큰 | 움직임이 작고 미끄러지듯 걷는다 (교수 관찰) |

### 스스로 점검 (2장)
1. Q. HARIVO에서 학습되는 부분과 얼려진 부분은? A. 얼림 = 원래 T2I 이미지 모델(φ), 학습 = 삽입된 temporal layer(θ), mapping network, frame-wise token generator t_θ, projection layer g_θ.
2. Q. mapping network가 필요한 이유를 "locally continuous"를 써서 설명하라. A. 이미지 모델은 비슷한 노이즈를 넣으면 비슷한 이미지를 낸다고 가정되는데, 비디오 입력 노이즈는 이웃 프레임끼리 무상관이라 이 가정이 깨진다. 그 갭을 앞단 네트워크로 메운다.
3. Q. L_reg에서 두 항은 각각 무엇인가? A. 첫 항 = θ, φ 모두 사용한 비디오 모델 출력, 둘째 항 = θ를 뺀(이미지 모델 경로) 출력. 차이를 줄여 "이미지 모델에서 멀리 가지 말라"는 제약.
4. Q. positive logit 2.0, negative 0.5/0.2/0.1의 InfoNCE loss는? A. 0.430 (p = 0.650).
5. Q. frame-wise token을 빼면 어떤 현상이 생기나? A. 이웃 프레임이 지나치게 비슷해져 움직임이 작고 "미끄러지듯" 걷는다.
6. Q. 교수가 "아키텍처보다 중요하다"고 한 것은? A. loss(보조 loss들).

---

## 3. Inflation 계열 논문들 (p15)

![References of inflation: 논문과 "the one idea" (p15)](figures/03_p15_hi.png)

| 논문 | 연도 | 핵심 아이디어 (슬라이드 p15 원문 기반) |
|---|---|---|
| Video Diffusion Models (Ho et al.) | 2022 | 3D U-Net, factorized space-time attention; joint image + video training |
| Imagen Video, Make-A-Video | 2022 | cascades of spatial and temporal super-resolution stages |
| Align your Latents (Blattmann et al.) | 2023 | freeze the image LDM, train only the inserted temporal layers |
| Stable Video Diffusion | 2023 | the contribution is the data curation, not the architecture |
| AnimateDiff (Guo et al.) | 2024 | one motion module, transferable across personalized checkpoints |
| HARIVO | 2024 | additional inductive biases that we know about videos |

**교수 구두 설명 (23:46-25:24)**
- 3D U-Net을 그냥 쓰면 계산/데이터가 막대하다. 그래서 **공간(가로세로)과 시간 축을 나눠(factorize) 레이어를 설계**하고, 학습 때 **이미지만 / 비디오만 섞어서** 학습했더니 되더라(VDM 계열).
- Stable Video Diffusion(SVD)은 "비디오 생성이 꽤 잘 되네"라고 인식된 논문이다. 이후 **"데이터를 잘 모아야 한다"**가 중요해졌다. 이름이 Stable Diffusion과 닿아서 이름 덕인지 실력 덕인지는 "아무도 모른다"고 농담.

**한 줄 요약 (필자 정리)**: 여섯 논문은 "이미지에서 배운 것을 재활용하고 시간 쪽만 새로 배우자"는 같은 목표를 각자 다른 지점(구조 / cascade / 얼림 / 데이터 / 이식 / loss)에서 푼다.

### 스스로 점검 (3장)
1. Q. SVD의 기여는 아키텍처인가? A. 아니다. 슬라이드: the contribution is the data curation, not the architecture.
2. Q. Align your Latents의 핵심은? A. 이미지 LDM을 얼리고 삽입한 temporal layer만 학습.

---

## 4. Inflation의 한계 3가지 (p16)

![Limitations: 3가지 한계와 factorized vs full 3D attention (p16)](figures/03_p16_hi.png)

슬라이드: **A per-frame 2D VAE never compresses temporal redundancy / Factorized attention cannot follow a diagonal / Frozen image prior caps motion magnitude**. 그림은 4x4 격자(**행 = 시간, 열 = 공간 위치**)에서 query q 하나가 어느 칸을 보는지 비교한다.

### 4.0 그림 해설 (p16)
- **왼쪽 "factorized space-time"**: q와 **같은 행(같은 시각)**, **같은 열(같은 공간 위치)** 칸만 회색. 십자(+) 모양. 비용 O(TS² + ST²).
- **오른쪽 "full 3D attention"**: **모든 칸**이 q와 연결. 비용 O((TS)²).
- 십자 바깥(대각선 방향) 칸은 factorized에서 비어 있다 = "cannot follow a diagonal".

### 4.1 한계 1: per-frame 2D VAE (25:24-28:11)
- 배경 (Latent Diffusion): 1024x1024 픽셀 그대로 diffusion을 하면 계산/데이터가 막대하다. 그래서 **VAE 인코더로 해상도를 줄이고 작은 latent에서 diffusion을 학습/생성**한 뒤 **디코더로 복원**한다. 단순 오토인코더가 아니라 **variational** AE.
- 문제: 이미지 모델에서 시작했으니 VAE도 그대로 쓴다. 뒤쪽 U-Net을 3D로 바꿔도 **VAE는 프레임 한 장씩** 태워야 한다. 이웃 프레임이 비슷한 **시간 중복을 압축하지 못한다** -> 비효율.
- 수치 감각 (계산): 5초 24fps = 121프레임이면 2D VAE의 latent 프레임은 121개, 시간 4x 압축 3D VAE는 31개. 토큰이 3.9배 많다 (5.1절).

### 4.2 한계 2: factorized attention과 "대각선"
(28:11-30:13) 공간 attention과 시간 attention을 **따로** 하면 시간과 공간에서 **동시에 이동한 위치**와의 관계를 직접 못 본다.

**교수 칠판 예**: 사람이 다음 프레임에서 조금 이동했다. 다음 프레임의 머리(Q)는 이전 프레임의 **머리가 있던 다른 위치**와 연관된다. 시간축만 보면 같은 위치만, 공간만 보면 같은 시각만 보므로 연결할 방법이 없다.

**ASCII 도식 (필자 작성, 행 = 시간, 열 = 공간 위치)**
```
            pos0  pos1  pos2  pos3
  t=0        .     .    [H]    .        H: 이전 프레임의 머리 (위치 2)
  t=1        .     .     .    [Q]       Q: 현재 프레임의 머리 (위치 3)

factorized 에서 Q 가 직접 보는 칸:
  같은 행(t=1): (1,0) (1,1) (1,2) (1,3)   <- 공간 attention
  같은 열(pos3): (0,3) (1,3)               <- 시간 attention
  => H = (0,2) 는 Q 의 행에도 열에도 없다 (대각선)
full 3D 에서는 8칸 전부, H 포함
```
- 작은 수치 (계산): 이 2x4 격자에서 Q가 직접 보는 서로 다른 칸은 factorized 5칸 (행 4 + 열 중 자기 제외 1), full 8칸.
- **정밀하게 읽기 (일)**: "대각선을 못 따라간다"는 **한 층 안에서 직접** 연결이 없다는 뜻이다. 층을 쌓으면 우회 전달은 가능하나 간접적이고 비효율적이다. 슬라이드/교수는 이 우회까지 논하지 않았다.

**비용 (슬라이드)**: factorized O(T S² + S T²) vs full 3D O((TS)²). (T = 프레임 수, S = 프레임당 공간 위치 수)

#### 수치 예시 (계산): attention 비용 비교
S = 3,600 (60x60), T = 31 -> TS = 111,600.
- full 3D: (TS)² = **1.2455 x 10^10** 쌍
- factorized: T S² + S T² = 401,760,000 + 3,459,600 = **4.052 x 10^8** 쌍
- 비율 = **30.7배**. 그럼에도 full을 택한 이유는 5.2절.
- 왜 factorized는 싼가 (일): 공간 attention은 프레임별 S²를 T번, 시간 attention은 위치별 T²를 S번만 계산해 곱이 아니라 합이 된다.
- 참고 (계산): 2D VAE로 T=121이면 full은 factorized 대비 약 117배. 한계 1과 2는 맞물려 있다 (필자 해석).

### 4.3 한계 3: frozen image prior (29:08-30:13)
- 이미지 모델이 고정되어 있어 시간 축을 아무리 바꿔도 **작은 움직임밖에** 못 만든다. 교수: 큰 걷는 움직임 예시는 "눈 빠지게 찾아서" 얻은 것이고 나머지는 "조금 돌아가기" 정도.
- 이 시점에서 "본격 비디오 모델을 만들 필요를 사람들이 느꼈다" -> 4개 축(5장).

### 4.4 세 한계와 4축의 대응 (필자 정리)
| 한계 | 대응하는 video-native 설계 | 축 |
|---|---|---|
| per-frame 2D VAE | 시간 4x 압축 3D causal VAE | Latent |
| factorized attention | patchify + full 3D attention (Flash attention) | Architecture |
| frozen image prior | 비디오 데이터로 직접 학습 + 좋은 데이터 | Data (+학습 방식) |
Conditioning 축은 한계에서 직접 도출되지 않는 별도 문제(사용자가 원하는 것을 넣는 방법)다 (필자 해석).

### 스스로 점검 (4장)
1. Q. "대각선을 못 따라간다"를 설명하라. A. 한 층에서 공간 attention은 같은 시각만, 시간 attention은 같은 위치만 보므로 시공간이 동시에 바뀐 위치와 직접 연결되지 않는다.
2. Q. S=3,600, T=31에서 full / factorized는? A. 약 30.7배.
3. Q. 프레임별 VAE가 비효율인 이유? A. 시간 중복을 압축하지 못해 토큰이 불필요하게 많다.

---

## 5. Video-native 설계: 4개의 축 (p17-p22)

p17: Part 1 Foundations = 1.1 Diffusion -> flow matching (지난 시간) / 1.2 inflation era / 1.3 video-native design. p18: "Latent / Architecture / Conditioning / Data" 체크리스트는 **CogVideoX (ICLR 2025), HunyuanVideo (2024), LTX-Video (2024), Wan 2.1 (2025)** 에서 정리한 것. 교수: 설명하는 테크닉은 Video Diffusion, Video LDM, CogVideoX 등에서 가져온 것 (44:00).

### 5.1 Axis 1: The Latent, "토큰 하나가 무엇을 나타내는가" (p19)

![Axis 1: 3D causal VAE (p19)](figures/03_p19_hi.png)

**용어 정리 (교수, 31:10-34:02)**: "latent"는 3가지로 쓰인다. (a) 샘플링을 시작하는 **랜덤 노이즈**(z_T), (b) diffusion 중간의 **노이즈가 덜한 버전들**(z_t, x_t), (c) **VAE의 압축된 중간 표현**. 이 슬라이드는 (c).

#### 그림 블록별 해설 (p19)
- 위 줄 **pixel frames**: 사각형 9개를 점선으로 묶어 **[1프레임] [4프레임] [4프레임]**.
- 아래 줄: 각 묶음이 **z_1, z_2, z_3**이 된다.
- 붉은 화살표 z_1 -> z_2 -> z_3 와 문구 **"encoder never looks forward in time -> streaming encode / decode is possible"**: 인코더는 미래를 보지 않는다(causal) -> 스트리밍 가능.
- **typical: 8x spatial · 4x temporal · 16 latent channels (LTX-Video pushes to ~1:192 overall)**.
- 요약: **Compression -> less token budget**, **Split frames -> streaming (in Part 3)**.

#### 변화 1: 시간 축 압축
이미지 VAE를 그대로 쓰면 100프레임을 100번 태워야 한다. 대신 **시간 축을 묶어 latent로 보내는 VAE**: 예) 4프레임씩 -> 그 사이의 시간 관계를 압축. 교수: 시간 축도 줄일수록 좋다.

#### 변화 2: 첫 프레임은 1프레임만
첫 latent에는 4프레임이 아니라 **1프레임**만 넣는다 (34:02-35:48). 이유: 비디오 생성에서 **첫 프레임을 이미지로 condition**하는 경우가 많은데, VAE가 4프레임만 받으면 condition도 4프레임이 필요하다. 나머지 묶음은 4, 8, 16프레임 등 논문마다 다르다. p28: "Cheap to add: the causal 3D VAE already encodes one image".

#### 왜 100프레임을 한 번에 압축하지 않나
교수는 "압축 관점에서는 한 번에 하는 게 제일 좋다"고 인정하면서도 4/8프레임씩 나누는 이유로 **스트리밍(10초씩 이어 생성)**을 든다 (35:48-36:32). 월드 모델/조건 쪽에서 다시 다룬다고 예고("떡밥").

#### 수치 예시 (계산)
5초, 24fps -> **121프레임(= 1 + 4 x 30)**, 1280x720, 8x 공간, 4x 시간, 16ch.
- latent 프레임 = 1 + 120/4 = **31**
- latent 값 = 31 x 90 x 160 x 16 = **7,142,400**; 픽셀 값 = 121 x 720 x 1280 x 3 = **334,540,800**
- 압축비 = **46.8배** (이상값 8x8x4 x 3/16 = 48에서 첫 프레임 때문에 소폭 감소)
- 2D VAE면 latent 프레임 121개 -> 3.9배 많음.
- Patchify 2x2 (일)면 프레임당 45 x 80 = 3,600, 총 **111,600 토큰** = 슬라이드 p20의 N ~ 10^5.
- 2D VAE면 435,600 토큰, full attention 비용 (121/31)² = **15.2배**: 시간 압축은 attention 비용에 **제곱**으로 효과.
- p19의 9칸 예시 (계산): latent 9개면 픽셀 프레임은 1 + 4 x 8 = **33프레임**.
- LTX-Video "~1:192"는 슬라이드 문구. (일) 시공간 32x32x8, 채널 128로 알려져 3x(32x32x8)/128 = 192와 맞는다. 세부 구성은 슬라이드에 없다.

#### 흔한 오해
- causal = "과거를 못 쓴다"가 아니라 **미래를 안 본다**.
- latent 프레임 수 = F/4가 아니라 1 + (F-1)/4. (121, 81 같은 1+4k 프레임 수가 흔한 이유 (일).)
- 세 가지 latent 의미를 구분할 것.

### 5.2 Axis 2: The Architecture, "누가 누구를 얼마의 비용으로 보는가" (p20)

![Axis 2: patchify -> N blocks -> unpatchify -> velocity (p20)](figures/03_p20_hi.png)

슬라이드: **"Patchify, then N blocks: AdaLN for t, joint or cross attention for text" / "Full 3D attention by default, not because it is cheap, Flash attention"**. 참조: DiT (ICCV 2023), MMDiT (ICML 2024), HunyuanVideo, Wan 2.1.

#### 그림 블록별 해설 (왼쪽 -> 오른쪽)
1. **noisy latent**: 노이즈 낀 VAE latent (시간 x 높이 x 너비 x 채널).
2. **patchify**: 작은 조각으로 쪼개 토큰화. 교수: 가로세로를 3x3으로 쪼개면 프레임당 9토큰, **시간 축으로도** 쪼갤 수 있다.
3. **N ~ 10^5 tokens (5 s, 720p)**.
4. **x N blocks**: **full 3D self-attention** -> **text attention (joint / cross)** -> **MLP**. 아래 **AdaLN from t**가 블록에 시간 t를 주입.
5. **unpatchify**: 출력 토큰을 역순으로 합쳐 latent 모양으로.
6. **velocity**: 출력은 속도 (02장 flow matching). 이 속도로 적분해 생성.

#### 교수 설명 요약 (37:41-39:52)
이 시기에 "트랜스포머가 판을 친 시대"가 왔다. **full 3D attention**은 이전(factorize)과 달리 가능해졌고 "되게 큰 변화"이다. 가능해진 이유는 **patchify를 잘 하는 법**과 **Flash Attention 같은 효율 구현**. 슬라이드 "not because it is cheap".

#### 작은 patchify 예시 (계산, (일) 개념용)
프레임당 latent 4x4(채널 무시), patch 2x2면 프레임당 4토큰, 3프레임이면 시간 patch 1일 때 12토큰, 시간 patch 3이면 4토큰(토큰당 12칸). 시간 patch 크기는 이 덱에서 설명 없음.

#### AdaLN (일: DiT 논문 내용, 강의 설명 없음)
t 임베딩에서 scale γ, shift β를 뽑아 y = x_norm x (1+γ) + β. 예(가정): x_norm = [-1, 1], γ = 0.5, β = 0.2 -> [-1.3, 1.7].

#### Flash attention (일, 개념)
표준 구현은 N x N 점수 행렬을 통째로 메모리에 만든다. N = 111,600이면 12,454,560,000개 값, bf16이면 약 **24.9 GB**(head 하나, layer 하나; 계산). Flash attention은 블록 단위로 계산해 이 행렬을 저장하지 않는다(결과 동일). 계산은 O(N²)이지만 메모리가 크게 줄어 감당 가능. 교수는 "계산을 효율화한 구현"이라고만 했고 위 설명은 (일).

#### 수치 예시 (계산): flow matching 한 스텝 (02장 부호)
X_t = (1-t) X_0 + t X_1, 정답 속도 = X_1 - X_0.
- X_0 = -1(노이즈), X_1 = 2(데이터), t = 0.5 -> X_t = **0.5**, v = **3**.
- 정확한 v로 t=0.5 -> 1 Euler 1스텝(0.5): 0.5 + 0.5 x 3 = **2.0 = X_1**.
- t=0에서 4스텝(0.25): -1 -> -0.25 -> 0.5 -> 1.25 -> 2.0. 모델 호출 4번, 매번 111,600 토큰 full attention이므로 **스텝 수 = 비용** (일). (이상적인 직선 경로 가정. 실제는 02장의 reflow 논의.)

#### 흔한 오해
- full 3D attention이 싸다? 아니다 (not because it is cheap).
- 이 덱의 출력은 노이즈가 아니라 **velocity**.

### 5.3 Axis 3: Conditioning (p21)

![Axis 3: cross-attention vs in-context (p21)](figures/03_p21_hi.png)

#### 그림 블록별 해설
- **왼쪽 cross-attention**: **text tokens**에서 **video tokens**(6칸)으로 화살표, 위에 **cross-attention layer**. 문구 **"one fixed slot per modality, decided at design time"**.
- **오른쪽 in-context**: **text, text, image, video, video, video, action**이 **한 줄 시퀀스**로 이어 붙어 **self-attention over one sequence**. 문구 **"add a modality by appending tokens — including ones you did not plan for"**.

| | cross-attention | in-context (token concatenation) |
|---|---|---|
| 구조 | video token(query)이 text token(key/value)을 봄 | 한 sequence에 text/image/video/action을 이어 붙이고 self-attention |
| 새 modality | 설계 때 슬롯 필요 | 토큰 덧붙이면 됨 |
| 사례 | Wan 2.1 (텍스트) | HunyuanVideo (dual -> single stream), MMDiT, Cosmos 3 |

- 교수(39:52-41:11): "어느 쪽이 더 낫다고 **정착되지 않은** 접근". LLM이 질문/답변/RAG 토큰을 모두 토큰으로 늘어놓듯 비디오 모델도 텍스트 + 이미지 + 생성할 latent 프레임을 한 시퀀스에 넣는다. "**이 개념을 잘 알아두셨으면 좋겠다**".
- (일) HunyuanVideo의 "dual -> single stream"은 처음엔 텍스트/영상 토큰을 각자 가중치로 처리하다 뒤 블록에서 하나의 스트림으로 합치는 구조로 알려져 있다. 슬라이드엔 문구만.

#### 수치 예시 (계산)
영상 토큰 111,600, 텍스트 512 (가정).
- cross: 111,600 x 512 = **5.71 x 10^7** 쌍 (full self-attention의 약 **0.46%**)
- in-context: 112,112² = **1.2569 x 10^10**, full 대비 약 **0.92%** 증가.
- 텍스트가 영상에 비해 적어 비용 차이는 작고 선택 기준은 **유연성**.

#### 흔한 오해
- in-context가 항상 우월? 교수: 정착 안 됨.
- in-context = few-shot 프롬프팅? 아니다. 모든 modality를 토큰으로 이어 붙인 하나의 self-attention 구조.

### 5.4 Axis 4: Data (p22)

![Axis 4: Data 파이프라인 (p22)](figures/03_p22_hi.png)

슬라이드: **"Recaption with a VLM: the model learns the caption distribution, not English" / "Filter motion, aesthetics, overlays: under-filtering shows up as static, watermarked video" / "Most of the open-closed gap lives here"**.

#### 파이프라인 해설 (p22)
**raw video -> shot detection -> motion + aesthetics -> logo / text removal -> VLM recaption -> training set**. "the surviving fraction is model-specific and rarely published. the stages are not optional."
1. raw video: 크롤링 원본.
2. shot detection: 장면 전환 단위로 분할 (교수 42:19: transition, 자료 화면 문제).
3. motion + aesthetics: 움직임/미관 필터 (정적 영상 제거).
4. logo / text removal: 워터마크, 로고 제거 (HARIVO의 Shutterstock 워터마크가 under-filtering 사례).
5. VLM recaption: 자세한 캡션 생성.
6. training set: (비디오, 캡션) 쌍. 참조: SVD curation stages, HunyuanVideo, Movie Gen.

#### 교수 설명 (41:11-44:00)
- 비디오는 크롤링하면 모이지만 캡션은 사람이 다 봐야 해 매우 비싸다 -> **VLM으로 캡션**. 함정: VLM 캡션은 너무 자세해서 사용자의 짧은 프롬프트와 분포가 다르다 (7.2절).
- 움직임이 부드럽고 진짜 같은 영상, **aesthetic**이 좋은 영상, 전환/자료 화면 없는 영상만 모은다.
- **Open-closed gap**: 오픈 모델은 데이터(또는 수집 방법)를 공개하는 편이고 대기업은 비공개. 교수는 Meta가 제작/데이터 방법을 자세히 써서 좋아한다 (Movie Gen).
- 일화(43:00-44:00): 메타 비디오 모델 토크에서 "자동차는 잘 만드는데 농구 경기는 못 만든다, 어떻게 보완하나?"에 발표자가 **"농구 경기 데이터셋을 많이 모으면 됩니다"**라고 답했다. 교수: "그만큼 중요하다." 오디오-비디오 파트에서도 데이터 큐레이션을 얘기하겠다고 예고.
- "모델을 굽는다" = 학습시킨다는 속어 (46:50 근처).

#### 수치 예시 (가정)
슬라이드는 "surviving fraction은 거의 공개되지 않는다"고 하므로 비율은 **설명용 가정**이다. 10,000시간 x 0.7(motion) x 0.5(aesthetics) x 0.9(overlay 제거 후 남음) = **3,150시간**(31.5%). 요지: 양만 많다고 되지 않는다.

#### 흔한 오해
- "recaption = 영어를 잘 배운다"가 아니다: 모델은 **그 캡션 스타일의 분포**를 배운다.
- 필터링은 선택 사항이 아니다 (the stages are not optional).

### 스스로 점검 (5장)
1. Q. p19 "1 frame / 4 frames / 4 frames"의 의미? A. 첫 latent는 1프레임, 이후 4프레임씩 인코딩. causal이라 스트리밍 가능.
2. Q. 121프레임, 720p의 토큰 수? A. latent 31, 프레임당 3,600, 총 111,600.
3. Q. 2D VAE면 full attention 비용은? A. 약 15.2배.
4. Q. "not because it is cheap"의 의미? A. 싸서가 아니라 patchify와 Flash attention 덕에 감당 가능해져서.
5. Q. in-context의 확장성 근거? A. 새 modality를 토큰 덧붙임만으로 추가.
6. Q. 데이터 파이프라인 순서? A. raw -> shot detection -> motion+aesthetics -> logo/text removal -> VLM recaption -> training set.
7. Q. open-closed gap은 어디에? A. Data.

---

## 6. Timeline: 오픈 vs 클로즈드 (p23)

![Timeline (p23)](figures/03_p23_hi.png)

그림: 가운데 화살표 위 = **closed / API only**, 아래 = **open weights**.

| 연도 | closed / API only | open weights |
|---|---|---|
| 2022 | Imagen Video, Make-A-Video | Video Diffusion Models |
| 2023 | Gen-2 | Video LDM, SVD, AnimateDiff |
| 2024 | Sora | CogVideoX, Mochi, HunyuanVideo, LTX-Video |
| 2025 | Veo 3, Sora 2, Kling, Seedance, Genie 3 | Wan 2.1 / 2.2 |
| 2026 | ? | Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2 |

교수(44:00-45:55): 대기업 모델(Imagen Video, Make-A-Video, Sora, Veo 3 등)은 코드 공개 없이 **API call**로만 쓰게 한다("그런 애들을 저는 좀 미워하는 편"). 그래서 **상응하는 오픈소스 모델**을 같이 적어 두었다. 예) Veo 3를 쓰고 싶은데 토큰 비용이 크면 오픈 모델을 받아 직접 돌리면 "완전히 같은 품질은 아니어도 근접한 걸" 얻을 수 있다.

### 스스로 점검 (6장)
1. Q. 2025년 오픈 모델 대표는? A. Wan 2.1 / 2.2. 같은 해 closed는 Veo 3, Sora 2, Kling, Seedance, Genie 3.
2. Q. 이 타임라인을 왜 만들었나? A. closed 모델에 상응하는 오픈 대안을 찾을 수 있게(교수).

---

## 7. Part 2: Describing the video, "무엇을 생성할 것인가" (p24-p29, p47)

품질이 좋은 것만으로 끝이 아니라 **사용자가 원하는 것을 만들어야** 한다. "구워놓은 모델에게 어떻게 딸깍을 잘 시키는가"가 Part 2의 주제 (45:55). p24 목차: 2.1 big picture / 2.2 sparse one-shot conditions: text, image, reference / 2.3 dense structural conditions / 2.4 viewpoint / 2.5 motion and trajectory / 2.6 interactive.

### 7.1 "What x when" 표 (p25, p47)

![What x when, 빌드 중간판 (p25)](figures/03_p25_hi.png)
![What x when, 최종판 (p47)](figures/03_p47_hi.png)

교수(46:50-48:09): 가로축 = **어떤 신호를 줄 것인가(what)**, 세로축 = **그 condition을 언제 주는가(when)**. "큰 두 흐름", 즉 무엇을 주는가와 언제 주는가를 구분하라고 강조.

| when \ what | content | appearance | structure | viewpoint | motion | dynamics |
|---|---|---|---|---|---|---|
| once, before generation | text | image / reference | | | | |
| per frame, open loop | | | depth, pose, flow | camera (UCPE) | drag, warped noise | |
| per frame, closed loop | | | | | | action |

- p25는 빌드 중간판(text, camera, action만 보임)이고 p47이 채워진 최종판이다. p25 우측 주석 "the loop closes here -> Parts 3 and 4", p47 주석 **"Part 2 ends here. Part 3 starts here."**
- 한국어 풀이: content = 무엇이 들어 있나, appearance = 어떻게 보이나(교수가 번역이 어렵다고 언급), structure = 포즈/깊이 같은 구조, viewpoint = 카메라 각도, motion = 움직임, dynamics = 동작(action).
- 교수 정리(1:13:15-1:13:59): 아래 두 줄은 **생성 전에 모든 걸 주고 모델이 한 번에 결과를 만드는 계열(open loop)**, 맨 위 closed loop(action)는 **프레임 하나가 나올 때마다 유저가 다시 입력**하는 계열.
- 읽는 요령 (필자): 행은 "도착 시점", 열은 "신호의 의미". 같은 열에서 행이 바뀌면 같은 종류의 신호를 언제 주느냐가 달라진 것(예: 카메라를 미리 다 주면 open loop, 프레임마다 반응하여 주면 closed loop).

### 7.2 Text (p27)
- 슬라이드: "Every model ships a rewriter; it was trained on long VLM captions. You are not instructing it, **you are searching for the caption your training video was labelled with.** -> camera, lighting, motion as the captions". 참조: HunyuanVideo, Wan 2.1 (둘 다 rewriter를 weight와 함께 공개).
- 메커니즘 (48:09-51:49):
  1. 학습 때: 비디오 -> VLM -> **매우 자세한 캡션**(진저 태비 고양이, 햇살 조명, 카메라 등) -> 이 캡션으로 비디오 모델 학습.
  2. 추론 때: 사용자는 "고양이가 소파에 있어요" 같은 **짧은 텍스트**. 모델은 "이런 건 본 적도 없다".
  3. **Prompt rewriter**(슬라이드의 파란 단계)가 짧은 입력을 학습 때 쓰인 형태의 상세 캡션으로 확장. 대부분 모델이 rewriter를 함께 공개.
  4. 교수 해석: rewriter는 "사용자 프롬프트로부터 **학습 때 쓰였을 법한 프롬프트를 찾아가는** 역할 (엄밀한 표현은 아니지만)" (51:17). 사용자가 일일이 자세히 쓰지 않아도 되게 해 주는 편의 요소.
- 왜: 학습 분포(긴 VLM 캡션)와 추론 분포(짧은 사용자 문장)의 불일치 해소.
- 작은 예 (가정): 입력 "고양이가 소파에 있어요"(약 10자) -> rewriter 출력 "햇살이 드는 거실, 회색 소파 위에서 쉬는 진저 태비 고양이, 느린 줌인, 따뜻한 조명..."(수십 단어). 모델이 본 학습 캡션의 길이/스타일과 맞춰 준다.
- 흔한 오해: rewriter는 "사용자 의도를 더 잘 이해하는 LLM 기능"이기 전에 **분포 맞춤** 장치다. 교수도 "엄밀한 표현은 아니다"라고 단서를 달았다.

### 7.3 Image: 첫 프레임 / 첫+끝 프레임 (p28, p29)

![Image 조건: 한 latent 줄과 세 가지 마스크 (p28)](figures/03_p28_hi.png)

#### 그림 해설 (p28)
"one latent strip, three conditioning masks": 9칸 latent 줄.
- **text -> video**: 9칸 모두 "?" (모두 생성).
- **image -> video**: **첫 칸만 파랑(given)**, 나머지 8칸 생성.
- **first and last frame**: **첫 칸과 마지막 칸이 given**, 가운데 7칸 생성.
범례: 파랑 = given, 흰색 = to generate.

#### 설명 (51:49-55:08)
텍스트만으로는 가능한 장면이 무궁무진하다(검은 파이프 모양, 경사면 모양 등). **첫 프레임을 condition으로** 주면 "첫 프레임에서 일어나는 일을 텍스트가 묘사했다"는 가정 하에 **미래를 예측**하는 형태로 task가 바뀐다("generation becomes prediction"). 여전히 생성 모델이다. **첫+끝 프레임**이면 **interpolation**. 첫/끝 프레임은 어떤 비디오에서든 그냥 떼어내면 되므로 **학습 데이터 준비가 저렴**하다. "Cheap to add: the causal 3D VAE already encodes one image" (5.1절의 첫 프레임 1프레임 설계와 연결).

![With and without a first frame (p29)](figures/03_p29_hi.png)

- p29: 텍스트 "A ball comes out of a black pipe and climbs a ramp." 결과: **t2v**는 GT와 전혀 다른 장면(검은 파이프가 벽에 이어진 구석 장면), **i2v**는 GT와 유사한 장면(탁자 위 경사면). GT는 같은 프롬프트의 원본 영상 프레임.
- 교수(53:56): t2v 결과가 GT와 다른 건 이 프롬프트가 test set이라 학습에 쓰이지 않았고, 기대한 장면이 텍스트만으로 결정되지 않기 때문. 첫 프레임을 쓰는 것과 안 쓰는 것은 **용도/의도의 차이**가 있다.
- 마스크 그림 도식 (교수 판서도 같은 취지): T2V = 모든 프레임 생성 / I2V = 첫 프레임은 사용자 제공, 나머지 생성 / FLF = 첫+끝 주고 가운데 생성.

#### 작은 수치 예시 (계산)
슬라이드 p28 같은 latent 9칸 줄에서 모델이 새로 만들어야 하는 칸 수: T2V 9, I2V 8, FLF 7. 줄 전체에서 사용자가 주는 비율은 0%, 11.1%, 22.2%. (실제 모델이 이를 마스크 채널로 넣는지 잔여 토큰으로 넣는지는 슬라이드에 없다.)

### 스스로 점검 (7장)
1. Q. what x when 표에서 text와 action의 위치는? A. text = content, once before generation. action = dynamics, per frame closed loop.
2. Q. 왜 prompt rewriter가 필요한가? A. 학습 캡션은 길고 자세한 VLM 캡션 분포이고 사용자 프롬프트는 짧으므로 분포를 맞추려고.
3. Q. 첫 프레임 조건이 "예측"이 되는 이유? A. 첫 프레임이 주어진 상태에서 그 이후를 생성하므로 task가 미래 예측 형태가 된다.
4. Q. 첫/끝 프레임 데이터가 싼 이유? A. 모든 비디오에 첫/끝 프레임이 있어 그냥 떼어내면 된다.

---

## 8. Dense 구조 조건과 Temporal condition (p31-p39)

### 8.1 Temporal condition 문제 (p31)

![Temporal condition? (p31)](figures/03_p31_hi.png)

- 그림: **First Frame**(코끼리 모자) + **Text Prompt** "Two elephants in the jungle" -> **Video Diffusion Model**. 아래 곰 사진에 "a bear quickly turns its head"와 빨간 화살표, "?".
- 문제 **Temporal specification?**: **(1) "quickly"는 얼마나 빠른가? (2) 정확한 궤적은? (3) 가속해야 하나?**
- 교수(55:08-56:19): 텍스트/첫 프레임으로는 움직임의 속도, 방향(왼쪽/오른쪽), 가감속을 지정할 수 없다. "앞으로 걸어가게 해 주세요"라고 해도 얼마나 빨리인지 못 정한다. 그래서 지금까지 본 **sparse(한 번만 줌)**와 달리 **dense(빽빽하게 줌)** condition이 필요하다.

### 8.2 Structure: ControlNet을 시간으로 (p32)

![Structure: ControlNet, moved into time (p32)](figures/03_p32_hi.png)

#### 그림 해설
- **왼쪽**: 사람 사진 + **skeleton(자세 선)** + 그 자세를 따른 결과 사진. 이미지용 ControlNet이 이미 자세를 반영한다.
- **오른쪽**: 위 줄 **control signal (pose, depth, flow)**의 5프레임(막대 인형의 팔 위치가 프레임마다 바뀜), 아래 줄 **generated video**의 5프레임. 프레임끼리 점선으로 이어져 있고 문구 **"frame-by-frame alignment: the motion is transferred, not invented"**.
- 참조: ControlNet (ICCV 2023), Gen-1 (Structure and Content-Guided Video Synthesis), Animate Anyone (CVPR 2024).

#### 교수 설명 (56:19-57:39)
같은 방식을 비디오에 적용. skeleton은 **모든 프레임에 대해** 준다. 생성 **전에** 한 번 준 것이므로 "여전히 sparse라고 할 수도 있지만 **모든 프레임에서 줬다는 점에서 dense**"라고 교수가 정의한다. 성질의 이름 붙이는 기준(사고 방식)이 조금씩 다르다는 점을 염두에 두라는 주의도 한다. 월드 모델에서는 "미리 다 줬냐 vs 한 번씩 줬냐"를 구분해 설명하겠다고 예고(57:30).

> 교수가 쓰는 dense/sparse의 의미 정리: **sparse** = 생성 전에 한 번만 주는 신호(text, 첫 프레임). **dense** = 프레임마다 주는 신호(pose, 궤적). 단 이 dense도 모두 생성 전에 미리 준 것이므로 **open loop**다. dense/sparse와 open/closed는 서로 다른 축이다.

### 8.3 Trajectory (p33-p39): 두 가지 질문

![Let's use trajectories (p33)](figures/03_p33_hi.png)

교수가 던진 설계 질문 2개: **(1) How to encode? (2) How to inject?** (p33: "Let's use trajectories"). p34는 데모 링크(motion-prompting.github.io, wan-move.github.io)이며, 곰이 궤적(화살표)을 따라 움직이고 사람 손을 드래그하면 복싱 같은 자세를 따라 한다(58:34-59:49).

> **교수 경고 (58:34-58:58)**: 데모에서 마우스와 결과가 동시에 일어나는 것처럼 보이지만 **마우스를 미리 다 준 뒤 모델을 돌린 결과를 마우스 포인트와 함께 그려놓았을 뿐**이다. "**여기 속으시면 안 돼요**." 생성 전에 줬냐 생성하면서 줬냐를 계속 강조하는 이유는 월드 모델까지 가보면 알게 된다고 함. (= open loop. 시험 핵심 포인트 후보로 매우 적합 - 필자 판단.)

#### 8.3.1 Motion Prompting (CVPR 2025 Oral) (p35-p36)

![Motion Prompting: Encode (p35)](figures/03_p35_hi.png)

**Encode (p35 그림 해설)**
- 왼쪽 수식 **Track p in R^{N x T x 2}**: N = point trajectory 수, T = 프레임 수, 2 = 2D 좌표.
- 가운데 그림: **Estimated Tracks**(자동차 영상에서 점 세 개가 시간 t를 따라 이동하는 궤적, 노랑/빨강/하늘) -> 오른쪽 **Rasterized Conditioning Signal**(빈 시공간 상자 안에 각 점의 위치에만 색 점이 찍힘).
- 오른쪽 빨간 박스 **Track Embeddings (C-dim)**: 노랑/빨강/하늘 막대 = track마다 준비한 고유 C차원 벡터.
- 아래 **Track condition c in R^{T x H x W x C}**.
- 교수 설명 (1:00:30-1:01:01): track마다 고유한 벡터(노란 track에는 노란 벡터, 빨간 track에는 빨간 벡터...)를 준비해 이 벡터들을 그 track이 지나는 시공간 위치에 **똑같이 붙여 놓는다**. **빈 공간은 0**.

![Motion Prompting: Inject (p36)](figures/03_p36_hi.png)

**Inject (p36 그림 해설, ControlNet)**
- 왼쪽 회색 열 = **Original T2V model**(Text Encoder, Time Encoder, SD Encoder Block_1~4, SD Decoder Block_1~3 등; 자물쇠 = 고정). 입력 -> 인코더 -> 디코더 -> Output.
- 오른쪽 파란 점선 박스 = **Conditioning branch**: 원본 인코더 블록의 **trainable copy**(Block_1~3 등, 파랑). 위에 **Track condition c in R^{T x H x W x C}**가 **zero convolution**을 거쳐 입력에 더해진다(+).
- 오른쪽 열의 여러 **zero convolution** 박스: 복사본 branch의 각 단계 출력이 zero conv를 통해 원본 디코더 각 블록으로 더해진다.
- 교수: 이 방식이 딱 맞는 이유(1:02:12)는 원본 비디오의 (T, H, W) 크기와 track condition의 (T, H, W) 크기가 **똑같이 생겼기** 때문이다. 아키텍처를 복사해도 같은 형태 입력을 받을 수 있다. 자세한 ControlNet은 해당 공부를 하라고 함.
- 단점(1:04:06): 아키텍처가 **두 배**이므로 크기도 두 배, 메모리/계산도 두 배.
- (일) zero convolution = 가중치를 0으로 초기화한 1x1 conv. 학습 초기에는 branch가 원본 출력에 영향을 주지 않아(0이 더해짐) 원래 모델이 망가지지 않는다. 슬라이드/전사에는 이 설명 없음.

**아주 작은 수치 예시 (계산)**: 81프레임, 480x832, C=16(가정)이면 c의 값 개수 = 81 x 480 x 832 x 16 = 517,570,560. track이 10개면 채워지는 위치는 10 x 81 = 810칸으로 전체 격자(81 x 480 x 832 = 32,348,160)의 약 **0.0025%**. 즉 "아주 희소한 점 정보를 큰 텐서에 래스터화"하는 구조다 (해상도/C는 가정).

#### 8.3.2 Wan-Move (NeurIPS 2025) (p37-p39)

![Wan-Move: Encode, 첫 프레임 feature 복제 (p37)](figures/03_p37_hi.png)

**Encode (p37 그림 해설)**
- 왼쪽 위: 사람이 움직이는 **3개 프레임 상자(1+T)**와 세 가지 색의 궤적선. 화살표 **"Trajectory transfer"**.
- 왼쪽 아래: **(a) Latent feature replication**. 앞면 격자 = **First frame feature**(H/f_s x W/f_s, VAE를 거친 첫 프레임 latent). 뒷면의 격자 = 이후 latent 프레임들(**1 + T/f_t**). 앞면의 특정 칸(색칠된 칸)의 feature를 뒤 프레임의 **같은 궤적 위치 칸에 복제(덮어쓰기)**. 화살표 "Feature replication".
- 오른쪽: Motion Prompting의 그림과 비교. **Track Embeddings에 X 표시** = 별도의 track 임베딩이 필요 없다. 문구 **"vs. motion prompting: first frame feature vs. track embedding"**.
- 교수 (1:02:12-1:03:28): 첫 프레임의 VAE feature를 가져다 **이후 같은 궤적 위치에 덮어쓰기**. 그러고 생성하면 결과가 잘 나오도록 학습. 각 궤적마다 준비해야 했던 노랑/빨강/파랑 벡터를 미리 준비할 필요가 없다.

![Wan-Move: Inject, concat (p38)](figures/03_p38_hi.png)

**Inject (p38 그림 해설)**
- 슬라이드 문구: **-> concat, i.e., no aux model**(보조 모델 없음).
- 왼쪽 아래: **0-padding frames**(첫 프레임 + 0으로 채운 프레임들) -> **VAE Enc.(❄)** -> **Latent feat. replication** -> **Condition feature**(아래 격자, 슬라이드 위에 "cond" 라벨).
- 위쪽: **Noisy feature**(노이즈 낀 latent, 슬라이드 위에 "uncond" 라벨).
- 두 feature가 **Concat** 되어 **DiT blocks**(Timesteps 입력) -> **VAE Dec.(❄)** -> **Generated video**.
- **"uncond / cond" 라벨 해석**: 이것은 두 입력 텐서에 붙은 라벨로 보인다. 즉 noisy feature는 궤적 조건 정보가 **없는** 쪽, condition feature는 궤적 정보를 담은 쪽이다. CFG(classifier-free guidance)의 두 분기라는 해석은 근거가 약하므로 채택하지 않는다 (전사에 설명 없음; 검증 보고서의 지적 반영). Concat이 **channel 방향**이라는 것은 교수 발언("컨캐터네이트해서 이어 붙여가지고 한 모델로 다 태워버린다")과 슬라이드 "concat"에 근거하며, 축 방향 세부(channel)는 (일).

![Wan-Move: Training (p39)](figures/03_p39_hi.png)

**Training (p39 그림 해설)**
- 문구: **Fine-tune DiT blocks**(빨간 박스, 🔥).
- 위 줄: **Original video -> VAE Enc.(❄) -> +Noise -> Noisy feature**.
- 아래 줄: **0-padding frames(첫 프레임만 실제) -> VAE Enc.(❄) -> Latent feat. replication -> Condition feature**.
- 두 feature -> **Concat** -> **DiT blocks(🔥, Timesteps 입력)** -> **VAE Dec.(❄)** -> **Generated video**.
- 교수(1:05:10): "프리트레인된 비디오 모델을 가져다가 그냥 파인튜닝". 즉 새로 만든 모델이 아니라 기존 비디오 모델의 DiT 블록을 fine-tune.

**교수 비교 (1:03:28-1:05:10)**: Motion Prompting은 ControlNet이라 아키텍처가 두 배(메모리/계산도 두 배). Wan-Move는 복제한 feature를 **concat해서 한 모델로 태우므로** 네트워크가 더 작고 계산이 적다. "제 생각엔 이게 조금 더 낫다고 생각하지만" 아직 다양한 방법이 시도 중이니 목표에 맞게 골라 쓰라고 함.

#### 수치 예시 (계산): Wan-Move 격자
(가정: f_s = 8, f_t = 4, 81프레임, 480x832; 슬라이드 기호 f_s, f_t만 사용.)
- latent 격자: 시간 1 + 80/4 = **21**, 공간 480/8 = 60, 832/8 = 104 -> 21 x 60 x 104 = **131,040** 칸.
- 한 track이 latent 프레임마다 지나는 위치 = **21개**. track N=10이면 최대 210칸만 채워짐(약 **0.16%**), 나머지는 0. -> sparse한 궤적을 dense 텐서로 표현.
- Motion Prompting과 달리 채우는 값이 **track별 고유 임베딩**이 아니라 **첫 프레임의 해당 위치 feature**이다. 즉 "이 점은 이 모양/색이었다"는 외형 정보를 직접 심는다 (필자 해석).

#### 두 방법 한눈에 비교
| | Motion Prompting | Wan-Move |
|---|---|---|
| Encode | track별 고유 임베딩(C차원)을 (t,x,y)에 래스터화 -> c in R^{T x H x W x C} | 첫 프레임 latent feature를 궤적 위치에 복제 |
| Inject | ControlNet (복제 branch + zero conv) | channel concat, 보조 모델 없음 |
| 학습 | (슬라이드에 명시 없음) | DiT blocks fine-tune |
| 장점 | 임의 track을 별도 임베딩으로 표현 | 모델이 작고 계산 적음 (교수 의견) |
| 단점 | 모델/메모리/계산 2배 | (교수는 단점을 따로 말하지 않음) |

### 스스로 점검 (8장)
1. Q. "a bear quickly turns its head"에서 텍스트가 지정하지 못하는 것 3가지는? A. 속도(얼마나 빠른가), 정확한 궤적, 가감속.
2. Q. 교수가 말한 sparse와 dense의 구분은? A. 생성 전에 한 번 주는 신호 vs 프레임마다 주는 신호. pose skeleton은 미리 한 번 줬지만 모든 프레임에 주므로 dense.
3. Q. 궤적 데모에서 "속으면 안 되는" 이유는? A. 마우스를 미리 다 준 뒤 모델을 돌린 결과를 겹쳐 그린 것이다 (open loop).
4. Q. Motion Prompting이 ControlNet을 쓸 수 있는 이유는? A. 원본 비디오와 track condition의 (T, H, W) 크기가 같아서 아키텍처를 복사해 같은 입력을 받을 수 있다.
5. Q. Wan-Move가 보조 모델이 없다는 의미는? A. ControlNet branch 없이 feature를 concat해 DiT 하나로 처리한다. DiT blocks를 fine-tune.
6. Q. Wan-Move의 N=10, 21프레임 격자에서 채워지는 비율은? A. 210/131,040 = 0.16%.

---

## 9. Viewpoint(카메라) 조건 (p41)

![Viewpoint (camera) (p41)](figures/03_p41_hi.png)

#### 그림 해설
- **왼쪽**: 두 카메라(주황, 하늘)의 상대 pose를 나타내는 그림과 식 T_{t1}^{rw}(T_{t2}^{rw})^{-1}, 그리고 고양이 영상의 4개 프레임(카메라가 움직이면서 고양이와 담벼락, 꽃이 다른 각도로 보임). 각 프레임 옆의 보라색 사각뿔 = 카메라 위치/방향 표시.
- **오른쪽 위 "Absolute Camera Encoding"**
  - **(a) Direct Parameterization**: T^{wc} in SE(3)(카메라 위치/회전), 초점거리 Focal Length, 왜곡 Distortion Rate, psi: model-specific parameter set 등을 그대로 입력.
  - **(b) Plucker Encoding**: 화소마다 광선의 (방향 d_{u,v}, 모멘트 m_{u,v} = o x d_{u,v})를 쓴다(o = 카메라 원점).
- 아래 화살표 **"Better generalization"** (위 -> 아래).
- **오른쪽 아래 "Relative Camera Encoding"** ("Towards general camera model")
  - **(c) PRoPE**: 상대 변환 P_{t1}(P_{t2})^{-1} 형태, P = [[K, 0],[0, 1]] T^{cw}.
  - **(d) Relative Ray Encoding (Ours)**: z_t = d_t, x_t = y_cam x d_t, y_t = z_t x x_t, T^{rw} in SE(3)로 광선 기준 좌표계를 만든다 (그림 수식 일부 판독, 세부 확인 불가).
- 참조: **MotionCtrl (SIGGRAPH 2024), CameraCtrl (ICLR 2025), geometry-proxy line: ReCamMaster, TrajectoryCrafter (2025), Unified Camera Positional Encoding for Controlled Video Generation (CVPR 2026)**. 오른쪽 그림의 "(Ours)"는 UCPE 논문의 그림이다 (필자 판단: 슬라이드 하단 참조와 일치).

#### 교수 설명 (1:05:25-1:07:37)
카메라가 위로 움직이는 condition을 주면 비디오가 올라가며 생성, 뒤로 멀어지는 카메라를 주면 고양이가 점점 작아진다. 자세히는 설명하지 않음("너무 복잡"). 전사에 "카메라를 **절대적으로** 그러니까..."까지만 인식되어 있어 두 가지 큰 방향의 이름은 (전사 불명)이나, 슬라이드의 Absolute vs Relative 분류와 부합한다(추정). **가장 최근이고 지금까지 제일 좋은 것은 Unified Camera Positional Encoding(UCPE)**. 3D 사전 지식이 필요하다("3D 다루는 다른 수업을 들었다면 수월").
3D+motion을 동시에 고려하는 계열: 입력 비디오에서 **optical flow 등으로 뽑은 움직임을 카메라로부터의 depth와 함께 project해 옮기는** 접근 ("이런 게 있다" 수준, 1:06:47-1:07:37). p41의 geometry-proxy line(ReCamMaster, TrajectoryCrafter)이 이에 대응하는 것으로 추정(필자 추정).

#### 쉬운 개념과 작은 수치 (계산, (일) 개념용)
- **Plucker 인코딩**: 카메라 원점 o, 화소를 통과하는 광선 방향 d(단위벡터)에 대해 (d, o x d) 6차원 값을 화소마다 둔다. 예: o = (1,0,0), d = (0,0,1)이면 o x d = (0,-1,0). d = (1,0,1)/sqrt(2)면 o x d = (0,-0.707,0). 즉 한 프레임의 카메라 정보를 **H x W x 6 맵**(이미지 모양)으로 만들어 영상 토큰에 맞춘다.
- **절대 vs 상대의 직관**: 절대 인코딩은 카메라 위치 숫자 그 자체를 쓴다. 두 카메라가 x=1과 x=3에 있으면 상대 변환의 x 이동은 -2. 전체 장면을 +10 평행이동해 x=11, x=13이 되어도 상대값은 여전히 **-2**로 같다(절대값은 1,3 -> 11,13으로 바뀜). 상대 인코딩이 "좌표계를 어디에 잡느냐"에 덜 민감해 슬라이드가 **Better generalization**이라고 적은 이유로 해석된다 (필자 해석; 슬라이드는 결과만 적음).

### 스스로 점검 (9장)
1. Q. 카메라 조건의 두 큰 분류는? A. Absolute(직접 파라미터, Plucker) vs Relative(PRoPE, relative ray encoding). 슬라이드: relative가 Better generalization.
2. Q. 교수가 가장 최근이고 좋다고 한 것은? A. Unified Camera Positional Encoding (UCPE).
3. Q. 카메라 메커니즘 세부를 시험에서 깊게 물을 가능성은? A. 교수가 자세히 설명하지 않았으므로 낮다고 추정(필자 추정, 확정 아님).

---

## 10. Motion 조건과 그 밖의 조건 (p43-p44)

![Motion (p43)](figures/03_p43_hi.png)
![Audio / Speech / Multi-shot (p44)](figures/03_p44_hi.png)

- **Motion (p43)**: 입력 이미지(책상 옆에서 폰을 보며 서 있는 여성)와 "Input" 라벨. 입력 이미지 위를 **드래그**해서 움직임을 지정하는 계열 (교수: 앞서 보여준 사람 걸어가는 예). 참조: DragNUWA (2023), Tora (2024), **Go-with-the-Flow** (Motion-Controllable Video Diffusion Models Using Real-Time Warped Noise, CVPR 2025), Generative Video Motion Editing with 3D Point Tracks (CVPR 2026). p47 표에서 motion 열에 "drag, warped noise"로 배치. warped noise의 세부는 슬라이드/전사에 설명 없음 -> **확인 불가** (일: 초기 noise를 optical flow로 warp해 움직임을 주는 방식).
- **p44 세 카드**:
  - **Audio**: "generated with the video, not dubbed on afterwards - Veo 3 (native audio)". 교수: audio는 효과음 등을 부를 때 쓰는 말이고 논문마다 문맥이 다르다. **Speech**는 사람이 말한 것에 한정한 표현 ("lip-synced video driven by an audio track").
  - **Multi-shot**: "storyboards as structured conditions". 교수 예(1:08:54): 터널에 들어가기 전 샷 / 터널 안 샷 / 터널을 나온 샷으로 **샷 단위 설명**을 나눠 준다(드라마 장면 이어붙임, 웹툰의 스토리보드). 슬라이드에는 이 예시가 없고 교수가 "예시를 가져오고 싶었는데 안 넣었다"고 말했다.
- 오디오 계열은 이후 audio-video 모델 파트에서 다룬다고 예고 (1:07:37).

---

## 11. Action: open loop vs closed loop (p45-p46)

![Action? (p45)](figures/03_p45_hi.png)
![Action: open loop vs closed loop (p46)](figures/03_p46_hi.png)

#### 그림 해설
- **p45**: 왼쪽 페인트 롤러 영상(1인칭 시점), 오른쪽 방향키 화살표(위, 위, 오른쪽, 위, 아래) -> **model** -> 해변 풍경의 연속 프레임. "사용자 입력 -> 모델 -> 프레임". 참조: GameNGen (2024), Genie 2 (2024), DIAMOND (NeurIPS 2024), Cosmos 3 (2026) - **"action as a native modality"**.
- **p46 위 (open loop)**: **prompt · pose · camera · reference** -> **model** -> 빈 프레임 5개 -> "all frames at once". 문구 **"open loop - everything we can say, said in advance"**.
- **p46 아래 (closed loop)**: **model -> frame t -> frame t+1**, frame t에서 **action a_t <- the user reacts**가 모델 입력으로 되돌아간다(파란 화살표). 문구 **"closed loop - the condition arrives after the model has spoken"**, **"the next condition depends on the frame just produced"**.

#### 교수 설명 (1:08:54-1:12:10)
- 오늘은 **조건을 주는 방식**까지만. 비디오 모델을 **한 프레임씩** 생성하는 것은 **월드 모델** 파트에서 다룬다("제가 슬라이드 구성을 약간 잘못했다").
- **open loop**: 텍스트, 포즈, 카메라 시점, 움직일 방향을 **미리 다 정해** 모델에 주면 결과를 한 번에 생성.
- **closed loop**: 조건이 **모델이 결과(프레임)를 낸 다음에** 도착. 사용자가 "왼쪽/오른쪽, 발사"처럼 입력하면 그게 모델로 다시 들어가 다음 프레임이 생성. 게임 같은 방식. "**루프가 막혀(closed) 있다**" = 월드 모델로 가는 방향. 이를 위해선 비디오 모델이 **프레임 단위 생성 능력**이 있어야 하며 후속 주제로 미룬다.
- 교수는 (1:10:10) 우선 "각 프레임을 위한 사용자 action들이 통으로 처음에 한 번에 주어지는 설정"만 다룬다고 했다 = 오늘 범위는 open loop인 action.

#### 쉬운 비유와 작은 수치 (일/계산)
- open loop = 악보를 미리 다 써서 연주자에게 주고 한 번에 연주시키기. closed loop = 연주자가 한 마디 칠 때마다 관객 반응을 보고 다음 악보를 즉석에서 주기.
- 프레임 5개, 프레임당 denoising 4스텝(가정)이면 open loop는 5프레임을 한 번에 4스텝 안에 생성(모델 호출 4번, 매번 5프레임 전체). closed loop는 프레임을 순차로 만들면 호출이 5 x 4 = **20번**(각 호출은 한 프레임 분량)이며, 각 프레임 뒤 사용자 입력을 기다린다. (실제 구현에서 chunk 단위일 수 있다 (일); 이 덱은 후속 주제로 미룸.)

#### 흔한 오해
- "action 조건 = closed loop"가 아니다. 교수: 모든 프레임의 action을 미리 다 주면 open loop이다. **closed loop의 핵심은 조건이 프레임 생성 뒤에 도착하고 그 프레임에 의존한다는 점**.
- "dense = closed loop"가 아니다 (8.2절의 dense/sparse와 open/closed는 다른 축).

### 스스로 점검 (10-11장)
1. Q. open loop와 closed loop의 차이를 한 문장으로? A. open loop는 모든 조건을 생성 전에 주고 전 프레임을 한 번에 만들고, closed loop는 모델이 프레임을 낸 뒤 사용자 action이 도착해 다음 프레임 조건이 된다.
2. Q. 왜 closed loop가 월드 모델로 이어지나? A. 프레임 단위로 생성하며 사용자(또는 에이전트)의 action에 반응하기 때문(교수: "월드 모델로 가는 방향").
3. Q. Audio와 Speech의 차이(교수 설명)는? A. audio는 효과음 등을 포함하는 넓은 말, speech는 사람이 말한 것으로 한정.

---

## 12. 모델/논문별 비교표

### 12.1 Inflation 계열 vs video-native 계열 (축별)
| 축 | Inflation (2022-2024 초) | Video-native (CogVideoX, HunyuanVideo, LTX, Wan) |
|---|---|---|
| Latent | **per-frame 2D VAE** (시간 압축 없음) | **3D causal VAE**, 8x 공간, 4x 시간, 16ch (LTX-Video ~1:192) |
| Architecture | U-Net + 삽입 temporal layer, **factorized** attention O(TS²+ST²) | patchify + **DiT/MMDiT**, **full 3D attention** O((TS)²) + Flash attention |
| Text 주입 | cross-attention | cross-attention (Wan 2.1) 또는 **in-context** (HunyuanVideo, MMDiT) |
| 이미지 prior | **frozen** (움직임 크기 제한) | 비디오 데이터로 직접 학습 |
| Data | 공개 데이터, 워터마크 | **VLM recaption + motion/aesthetic/overlay 필터링** |
| 예시 | VDM, Video LDM, SVD, AnimateDiff, HARIVO | CogVideoX, HunyuanVideo, LTX-Video, Wan 2.1 |

### 12.2 조건 주입 방법 비교
| 방법 | 신호 | 인코딩 | 주입 | 장점/단점 |
|---|---|---|---|---|
| ControlNet식 (Animate Anyone, Gen-1 등) | pose, depth, flow | frame별 control map | 복제 branch + zero conv | 구조 전달 정확 (motion is transferred, not invented) / 모델 2배 (일반 ControlNet 성질) |
| Motion Prompting | point track | track별 고유 임베딩을 (T,H,W)에 래스터화 | ControlNet | 임의 track 가능 / 2배 크기, 메모리/계산 큼 |
| Wan-Move | point track | **첫 프레임 feature**를 궤적 따라 복제 | **channel concat** + DiT fine-tune | 보조 모델 없음, 작고 효율적 (교수 의견) |
| Camera (UCPE 등) | camera pose | absolute(직접 파라미터, Plucker) vs relative(PRoPE, relative ray) | (상세 확인 불가) | relative가 generalization 우수 (슬라이드 "Better generalization") |
| Action | 키 입력 | 토큰 modality | closed loop 되먹임 | 월드 모델로 연결 |

### 12.3 Condition 시점 비교
| | open loop | closed loop |
|---|---|---|
| 조건 도착 시점 | 생성 전에 전부 | 모델이 프레임을 낸 뒤 |
| 생성 단위 | 전체 프레임 한 번에 | 프레임(또는 chunk)별 순차 |
| 예 | text, image, pose, camera, drag | action (GameNGen, Genie 2, DIAMOND, Cosmos 3) |
| 이 덱 내 위치 | Part 2 | Part 2 끝, Part 3(월드 모델) 시작 |

---

## 13. 용어 정리

| 용어 | 뜻 |
|---|---|
| Inflation (inflating) | 사전학습 T2I 모델을 얼리고 temporal layer를 끼워 비디오 모델로 확장 (교수: 논문마다 용어가 다르고 본인은 이렇게 표현) |
| Temporal layer | 이웃 프레임을 서로 보게 하는 층 (시간 conv, 시간 self-attention) |
| Mapping network | 독립 랜덤 노이즈를 이미지 모델이 받기 좋은 형태로 바꿔 주는 앞단 네트워크 (HARIVO) |
| Regularization loss | 비디오 모델 출력이 얼린 이미지 모델 경로 출력에서 멀어지지 않게 하는 L2 loss |
| Temporal regularized self-attention loss (smoothness) | 이웃 프레임의 self-attention map 차이를 줄이는 loss |
| Contrastive loss | 같은 비디오 프레임 feature는 가깝게, 다른 비디오는 멀게 (softmax/CE 형태, 저장된 feature 사용) |
| Frame-wise text tokens | 프레임마다 다른 추가 텍스트 토큰으로 프레임 간 차이 허용 |
| Inductive bias | 학습 전 모델/loss에 넣은 가정(예: 이웃 프레임은 비슷하다) |
| Factorized (space-time) attention | 공간 + 시간 attention을 분리, O(TS²+ST²), 대각선 직접 연결 불가 |
| Full 3D attention | 모든 시공간 토큰이 서로 attention, O((TS)²), Flash attention으로 감당 |
| Latent (3가지 의미) | z_T 노이즈, diffusion 중간 z_t, VAE의 압축 표현 |
| 3D causal VAE | 시간 축까지 압축하고 인코더가 미래 프레임을 보지 않는 VAE (첫 프레임 1, 이후 4프레임 단위 등) |
| Patchify / unpatchify | latent를 토큰으로 쪼개기 / 출력 토큰을 latent 모양으로 합치기 |
| AdaLN | timestep t를 normalization 파라미터로 주입 |
| In-context / token concatenation | 모든 condition을 토큰으로 이어 붙여 한 sequence에서 self-attention |
| VLM recaption | VLM으로 비디오에 자세한 캡션 자동 생성 |
| Prompt rewriter | 짧은 사용자 프롬프트를 학습 캡션 분포의 상세 프롬프트로 확장 |
| I2V / T2V / FLF | 첫 프레임 조건 / 텍스트만 / 첫+끝 프레임(interpolation) |
| Sparse vs dense condition | 한 번 주는 조건(text, image) vs 프레임마다 주는 조건(pose, trajectory) |
| Open loop / closed loop | 조건을 생성 전에 다 줌 / 모델 출력 뒤에 유저가 반응해 줌 |
| Zero convolution | 0으로 초기화된 conv, ControlNet 복제 branch를 원본에 연결 (일) |
| Plucker encoding | 화소 광선의 (방향, 모멘트) 6차원 카메라 인코딩 |
| Shot, storyboard | 한 장면 단위 / 샷 나열 설명 |
| "모델을 굽는다" | 모델을 학습시킨다는 속어 |

---

## 14. 이 덱의 중요 포인트 (필자 판단)

(전사에서 교수가 "시험에 나온다"고 직접 말한 구간은 **없다**. 퀴즈가 다음 주에 있다는 일정 안내만 있고 범위는 전사 불명. 아래는 교수가 반복/강조했거나 슬라이드 구조상 핵심인 것에 대한 **필자 판단**이며 출제 예측이 아니다.)

1. **inflation의 3요소와 한계 3가지**: Frozen T2I + temporal layer만 학습 + 공개 데이터. 한계 = per-frame 2D VAE / factorized attention의 대각선 / frozen prior의 움직임 제한 (p4, p16). 각 한계가 왜 생기는지 한 문장씩.
2. **HARIVO 요소**: Mapping network(교수가 "제일 중요하게 생각"), regularization loss("멀리 가지 마"), smoothness loss(self-attention map 유사), contrastive loss(같은 비디오 가깝게, 저장된 feature 사용), frame-wise text tokens(빼면 sliding). 수식 L_reg, L_TRS의 기호 의미.
3. **Contrastive loss = softmax/cross-entropy 분류 형태**. 교수가 "기억해 두시면 좋겠다"라고 했다. InfoNCE 계산(0.650, 0.430)을 손으로 풀 수 있게.
4. **4축 체크리스트**와 핵심 문장: 3D causal VAE(8x, 4x, 16ch, 첫 프레임 1프레임인 이유), patchify -> full 3D attention(Flash attention 덕), cross-attention vs in-context(교수: "정착되지 않음", "이 개념을 알아두셨으면"), data(VLM recaption, 필터링, open-closed gap).
5. **토큰/압축 계산**: latent 프레임 = 1 + (F-1)/4, 토큰 = latent 프레임 x (H/8/p) x (W/8/p). 5초 720p = 111,600 토큰, factorized vs full 30.7배, 시간 압축의 제곱 효과 15.2배.
6. **Prompt rewriter 이유**: 학습 = 긴 VLM 캡션, 추론 = 짧은 문장.
7. **What x when 표**와 **open vs closed loop**: 교수가 계속 강조("속으시면 안 돼요").
8. **Trajectory 조건 비교**: Motion Prompting vs Wan-Move를 encode/inject 틀로.
9. **카메라 인코딩**: absolute vs relative, UCPE가 가장 최근/최고라는 교수 평. 세부는 교수가 생략했으므로 깊은 출제 가능성은 낮다고 추정(필자 추정).
10. **오픈 vs 클로즈드 대응(p23)**과 SVD의 기여(data curation).
11. **Audio/Speech/Multi-shot** 부가 조건.
12. 교수 코멘트: "농구 경기 데이터셋을 많이 모으면 된다"(데이터 중요성).
