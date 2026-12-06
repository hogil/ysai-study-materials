# 논문 수치 재대조: 장 06
요약: 확인 대상 23줄 / OK 22 / MISMATCH 0 / NOT FOUND 0 / AMBIGUOUS 1 / unchecked 0
(장 06의 `(논문` 수치는 거의 전부 Ha & Schmidhuber, World Models, arXiv 1803.10122 v4 한 편에서 나온다. arXiv HTML 전문에서 대조했다. 절 번호와 그림 번호만 든 줄과 정성 서술 줄은 제외했다.)

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) | 판정 |
|---|---|---|---|---|---|---|
| 06_world_models_RL.md:421-425 | 모든 합성곱은 stride 2이고 마지막 층만 sigmoid | stride 2, sigmoid | 논문 부록 A.1은 "Each convolution and deconvolution layer uses a stride of 2"와 "relu activations except for the output layer as we need the output to be between 0 and 1"이라고만 적는다. "sigmoid"라는 단어는 텍스트에 없다(그림에 있을 수 있음) | App. A.1 | 1803.10122 | AMBIGUOUS (stride 2, 출력 범위 0-1은 일치, sigmoid 명칭만 텍스트에서 확인 못 함) |

## OK 목록
- 81, 460 VAE 입력 64x64x3, 합성곱 4층, 은닉 z가 CarRacing에서 N_z = 32(Doom은 64). 부록 A.1. 1803.10122
- 258 100 mph 직구를 본능적으로 예측(Sec 1). 1803.10122
- 309 모델 프리 RL의 파라미터 규모 10^3 ~ 10^6(Sec 1, "Typical model-free RL models have in the order of 10^3 to 10^6", 이 논문은 10^7 규모). 1803.10122
- 333, 736 CarRacing 해결 기준 연속 100번 평균 900, 에이전트 906 ± 21(Table 1). 1803.10122
- 436 VAE 1 epoch, L2 재구성 + KL(App. A.1). 1803.10122
- 493 LSTM 은닉 CarRacing 256, VizDoom 512. 부록 A.2. 1803.10122
- 503 MDN-RNN 20 epoch 학습. 부록 A.2. 1803.10122
- 597 Controller 867 파라미터(표), 식 (32+256)x3+3 = 867도 맞다. 1803.10122
- 605 z만 보는 변형에서 tanh 은닉 40개를 넣으면 파라미터가 1443개, 그 변형 점수 632 ± 251/788 ± 141 등(App. A.4, Table 1). 1803.10122
- 768 학습 중 1024번 평가한 평균 900.46(1800 세대 뒤, App. A.4). 1803.10122
- 847 VizDoom 실험 절차 6단계(Sec 4.2). 1803.10122
- 860, 869 VizDoom 파라미터 VAE 4,446,915 / MDN-RNN 1,678,785 / Controller 1,088(Sec 4.2 표). 1803.10122
- 888 꿈 환경 점수 약 900 time step(Sec 4.3). 1803.10122
- 894, 1031, 1309 Table 2: tau 0.10 꿈 2086, 진짜 193 / 1.00 꿈 1145, 진짜 868 / 1.15 꿈 918, 진짜 1092 ± 556 / 1.30 꿈 732, 진짜 753. 1803.10122
- 904 죽음 확률 50% 초과 시 종료(App. A.2). 1803.10122

## 확인하지 못한 논문 / 접근 실패
- 접근 실패 없음.
- 06_world_models_RL.md:1033, 1589("Table 2의 ±가 표준편차인지 확인 불가")는 교재가 스스로 확인 불가로 표시한 줄이다. 논문 Table 2에 ± 정의가 명시되지 않은 점은 재확인했다(표 아래 설명 없음).
- 1164-1191의 참고문헌 arXiv id(PlaNet 1811.04551, 1911.08265, 1912.01603, 2301.04104)는 수치 주장이 아니라 서지라 대조하지 않았다.
