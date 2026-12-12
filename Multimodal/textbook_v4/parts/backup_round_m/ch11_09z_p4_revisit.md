### 9.14 슬라이드 p4의 세 질문으로 다시 정리하기

1절에서 p4가 이 장의 분석 틀이라고 했다. 처음에 낸 세 문제의 답안지를 이제 채운다. 근거가 모두 모였으므로 모델별로 답을 적는다(각 칸의 근거는 해당 절).

| 질문 | OpenVLA | pi0 | LingBot-VA | Fast-WAM | ImageWAM |
|---|---|---|---|---|---|
| **시각 토큰(visual token)은 몇 개?** | 이미지 1장 x 256 | 이미지 2-3장 x 약 256(추정) | 프레임당 192 x 시간 프레임 | $f_0$ N개(학습(training) 땐 + 미래 8N) | 현재 이미지 잠재 + 편집 노이즈 토큰 |
| **어디에 주입?** (입력 대 cross-attention) | **입력 이어 붙임**, 글도 같은 열 | **입력 이어 붙임**(prefix), 행동(action)은 공동 attention | 영상/행동은 한 열(MoT), **글은 cross-attn** | 영상/행동 shared attention, **글은 cross-attn** | 글: LLM hidden -> 편집 backbone 입력, 행동: **K/V 읽기** |
| **무엇을 freeze?** | 없음(비전도 학습(training)) | 없음(PaliGemma 초기화 후 학습) | T5 frozen | 사전학습(pretraining) 백본에서 학습(freeze 명시 없음) | 텍스트 tokenizer, LLM, VAE frozen |

세 질문에 대한 이 장의 답을 한 문장으로: **(1) 시각 토큰(visual token)은 몇 개로 "줄이기"보다 "어떻게 읽히는가"가 중요해졌고, (2) 정보를 넣는 방식은 입력 이어 붙임(VLA)에서 K/V 공유와 cross-attention(WAM)으로 옮겨 가며, (3) freeze는 "모두 학습(training)"(VLA)에서 "이해 쪽은 고정, 생성 쪽만 학습"(ImageWAM)으로 갈라진다.** 이 갈림은 실험이 아직 모델 간에 통제되지 않아 어느 쪽이 옳은지는 열려 있다(9.8절 열린 문제).

