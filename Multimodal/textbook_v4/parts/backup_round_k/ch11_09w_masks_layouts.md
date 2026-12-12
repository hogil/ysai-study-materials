### 9.10 attention mask와 토큰 배치를 한눈에

9.2의 표에서 "mask" 행을 그림으로 옮긴다. 이 그림 한 장이 이 장의 핵심 비교다.

![mask_gallery 모델별 attention mask 비교](figures/11_diag_mask_gallery.png)

(일: 직접 그린 도식, 토큰 수는 모두 토이로 줄임. (f)는 논문에 mask 도식이 없어 서술에서 구성한 개념도) 읽는 법: 행이 "읽는 토큰", 열이 "읽히는 토큰", 초록이 허용이다.

| 모델 | 주목할 점 | 의미 |
|---|---|---|
| (a) OpenVLA causal | 이미지 I 행이 글 T 열을 못 봄 | 이미지 표현이 지시를 보고 바뀌지 않는다. 행동(action) A 가 모든 것을 읽음 |
| (b) PaliGemma prefix-LM | 이미지+프롬프트 5x5 전체가 초록, 출력 O 는 causal | 이미지가 지시를 본다. pi0 의 VLM 쪽이 이 구조에서 출발 |
| (c) pi0 blockwise | 오른쪽 위 삼각형이 비어 있음(앞 블록은 뒤를 못 봄), 맨 아래 행동(action) 행은 전부 초록 | prefix 는 행동에 무관 -> K/V 캐시. 행동은 전체를 읽음 |
| (d) Fast-WAM 학습(training) | f0 행은 자기만, 행동(action) 행의 미래 영상 열이 비어 있음 | 추론(inference)과 일치. 앵커 f0 는 항상 같은 값 |
| (e) LingBot-VA | 아래 삼각형 + chunk 안 양방향 | 인과적 월드 모델: 시간 앞만 본다 |
| (f) ImageWAM | 아래 행동(action) 행이 편집 쪽 전부를 읽음 | 편집 backbone 의 K/V 를 행동 expert 가 읽음 |

허용 칸의 비율을 보면 (a)는 36/64=56%, (b) 46/64=72%, (c) 71/100=71%, (d) 43/81=53%, (e) 30/49=61%, (f) 27/36=75%다(일, 토이 크기 기준이라 실제 비율과 다르다). 비율 자체보다 **빈칸이 어디에 생기는가**(누가 누구를 못 보는가)가 설계 의도를 드러낸다. 빈칸은 대체로 두 이유 중 하나다. (1) **KV 캐시를 위해** 바뀌는 토큰이 안 바뀌는 토큰에 영향을 주지 못하게 하려고(pi0, Fast-WAM, ImageWAM), (2) **인과성/학습(training)-추론(inference) 일치를 위해** 미래를 못 보게 하려고(OpenVLA, LingBot-VA, Fast-WAM).

![token_layouts 모델별 토큰 열 배치](figures/11_diag_token_layouts.png)

그림은 모델마다 **한 번의 forward에서 어떤 토큰이 어떤 순서로 놓이는가**를 가로 막대로 그린 것이다(폭은 대략의 비율, 숫자는 논문 값 또는 가정). 맨 위 OpenVLA는 BOS, 이미지 256, 글 약 20, 행동(action) 7, EOS의 **한 열**이고 causal이라 뒤의 토큰만 앞을 본다. pi0는 이미지 3 x 256, 글, 상태 1, 노이즈 행동 50의 3블록이고 앞 두 블록은 VLM 가중치(weights), 뒤 두 블록은 expert 가중치를 쓴다(총 약 839). Fast-WAM은 학습(training)에서 $f_0$, 미래 영상 $f_1..f_8$, 행동 32가 놓이고 추론(inference)에서는 **$f_0$와 행동만** 남는다. 글은 열에 들어가지 않고 T5 cross-attention으로 따로 들어간다. LingBot-VA는 영상 프레임과 행동 4개가 시간순으로 교차하고, ImageWAM은 글 hidden, 소스 이미지 잠재, 편집 노이즈, 그리고 K/V 캐시와 상태, 행동 노이즈의 순서다. 막대를 위에서 아래로 훑으면 **글이 열 안에 있는가 열 밖에서 cross-attention으로 들어오는가**, **행동이 열의 끝에 있는가**, **영상이 열에 있는가 캐시에만 있는가**가 한눈에 비교된다.

(일: 직접 그린 도식, 폭은 대략의 비율. 이미지당 256토큰, 글 20토큰, 프레임당 N = 192는 가정) 토큰 열 배치에서 읽을 것: OpenVLA는 한 줄로 이어진 하나의 열, pi0는 세 블록(이미지+글 / 상태 / 행동(action))이 가중치(weights) 두 벌로 나뉜 열, Fast-WAM은 학습(training)에서만 미래 영상 토큰이 끼고 추론(inference)에서는 f0와 행동만 남는 열, LingBot-VA는 영상과 행동이 시간순으로 교차하는 열, ImageWAM은 편집 backbone의 토큰 열과 행동 expert의 토큰 열이 K/V로 연결되는 두 열이다. 글이 같은 열에 들어가는 모델(OpenVLA, pi0)과 cross-attention으로 따로 들어가는 모델(Fast-WAM, LingBot-VA)이 갈리는 점도 그림에서 바로 보인다.

