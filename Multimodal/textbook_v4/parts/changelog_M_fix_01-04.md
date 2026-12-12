# changelog M fix 01-04 (장 01~04, 의심 항목 26개)

요약: FIXED 2 (03-1, 04-6), NO-CHANGE 24, UNVERIFIED 0.
수정 파일: ch03_00_intro_basics.md, ch04_07_sec3_results.md (원본은 parts\backup_round_m\에 백업). 카드 csv 영향: 없음(카드에 "90배~490배" 문구는 확인하지 않았으나 수정 숫자는 163/70/488 계산값 그대로라 카드의 개별 배율은 영향 없음).

## FIXED

### 04-6 (ch04_07_sec3_results.md, "산점도 세 문장" 단락)
- 이전: "오른쪽 세 비교 모델은 **90배~490배 많은 프레임**을 썼다(200M/1.23M = 163배, 86M/1.23M = 70배, 600M/1.23M = 488배; 일: 직접 계산)."
- 새: "오른쪽 세 비교 모델은 **70배~490배 많은 프레임**을 썼다(...같은 괄호...)."
- 근거: 논문 2607.09024 Table 2(arXiv 본문 5.3절 표)에서 프레임 수 DA3 ~200M, D4RT ~86M, VGGT-Omega ~600M, Ours 1.23M 확인. 직접 계산 200/1.23 = 162.6 -> 163, 86/1.23 = 69.9 -> 70, 600/1.23 = 487.8 -> 488. 범위는 70~488(약 490)이므로 하한 90은 어느 비교에서도 나오지 않음. 상한 490은 488의 어림이라 유지.
- 같은 숫자 다른 곳: ch04_07 85행(163배), ch04_09 86행(163배, 488배), ch04_10 158/356행(163배, 488배)은 이미 계산값과 일치. "90배"는 ch04 전체에서 위 한 곳뿐이었음.

### 03-1 (ch03_00_intro_basics.md, 5행)
- 이전: "(3) 3D causal VAE, 패치화, full 3D attention DiT, 조건 주입(cross-attention 대 in-context), 데이터 정제라는 video-native 4축."
- 새: "(3) 3D causal VAE, 패치화와 full 3D attention DiT, 조건 주입(cross-attention 대 in-context), 데이터 정제라는 video-native 4축."
- 근거: 같은 장 5.1절(ch03_02b 3,35,50행)과 요약(ch03_05 8행)이 네 축을 Latent(3D causal VAE) / Architecture(patchify + full 3D attention DiT) / Conditioning / Data로 정의. 패치화와 DiT는 한 축이라 쉼표 나열이 다섯 개로 읽혀 개수가 안 맞던 것을 "와"로 묶음.

## NO-CHANGE / 확인

- 01-1 NO-CHANGE: ch01_14 15행은 이미 "오차를 줄일수록 필요한 표본 수가 빠르게 불어난다(오차를 절반으로 줄이면 표본은 네 배)"로 정정됨. 계산 확인: n = 1.96^2 x 0.25/e^2 -> e=0.05: 384.2, 0.03: 1067.1, 0.01: 9604; n이 1/e^2에 비례하므로 오차 절반 = 표본 4배가 맞음. ch01_08 88행(q=0.9, 3.84 x 0.09/0.0009 = 384)도 맞음. "제곱에 비례" 표현은 ch01_08/14 현재본에 남아 있지 않음.
- 02-1 NO-CHANGE: ch02_04 158행 "서로 다른 타겟 x_1을 향해 가는 중이다"가 올바른 방향(x_1은 목표). 이미 반영됨.
- 02-2 NO-CHANGE: "다음/바로 위 문단" 참조 문장은 round L 중복 제거로 현재 ch02_04 331행에서 삭제되어 참조 자체가 없음.
- 03-2 NO-CHANGE: "네 가지 아이디어(mapping network, 두 개의 보조 loss, frame-wise token)" = 1+2+1 = 4. 논문 2410.07763 서론과 Table 1(Mapping network, Frame-wise tokens, L_TRS, L_DC)과도 일치.
- 03-3 NO-CHANGE: 논문 2410.07763 3.4절 식 (4) L_DC = -<z1,z2>/tau + log sum_{q in Q} exp(<z1,zq>/tau), tau = 0.1 확인(본문 식과 동일). 3.2절 lambda_t = 1 - t/T와 "초기 timestep에서 규제를 부드럽게" 이유도 확인. 손계산 재계산: 7.389+1.649+1.221+1.105 = 11.364, 7.389/11.364 = 0.650, -ln 0.650 = 0.430; 20.086/24.061 = 0.835, loss 0.181; ln 4 = 1.386; -2.0 + ln 3.975 = -0.620 모두 맞음.
- 03-4 NO-CHANGE: 112,112^2/111,600^2 = 1.0092(+0.92%), 112,112^2 = 1.2569 x 10^10. 장난감 49/39 = 1.256(약 26%)도 맞음. 0.92%는 in-context 대 영상만 self-attention 비교로 본문이 이미 그렇게 적음.
- 03-5 NO-CHANGE: 병합된 현재 ch03_02b 129행에는 umT5 위치 단어("아래쪽/위에서")가 없어 모순 없음.
- 03-6 NO-CHANGE: DiT 논문 adaLN-Zero는 gate = alpha, scale = gamma, shift = beta 표기라 ch03_02b 142행이 DiT 표기를 따름. CogVideoX 그림 쪽은 그림 자체의 표기.
- 03-7 NO-CHANGE: ch03_03c 123행이 이미 "uncond/cond는 논문 그림에 없는 교수 주석, CFG 아님"으로 정정을 명시.
- 03-8 NO-CHANGE: 두 예시의 가정이 다름. 810칸(ch03_03c 35행) = 10 x 81, 전체 81 x 480 x 832 = 32,348,160, 810/32,348,160 = 0.0025%. 131,040(103행) = 21 x 60 x 104, 210/131,040 = 0.16%. 각각 맞음.
- 03-9 NO-CHANGE: ch03_03c 55행에 "SD Encoder Block 등 블록 이름은 ControlNet 논문의 Stable Diffusion 도식에서 온 것으로 보이며 Lumiere 실제 구조가 아니다"가 이미 적혀 있음.
- 03-10 NO-CHANGE: ch03_04b 13행의 "5.4절 ... 03_diag_seq_layouts의 셋째 줄"은 ch03_02c 5.4절 44행 그림(T2V / I2V / T2V+action 세 줄)의 셋째 줄 = action 토큰 추가와 일치.
- 03-11 NO-CHANGE: Wan 논문 2503.20314 Table 4(VBench) Wan 14B: 총점 86.22%, quality 86.67%, semantic 84.44% 확인. 0.8 x 86.67 + 0.2 x 84.44 = 86.22로 내적 일관.
- 03-12 NO-CHANGE: (81/21)^2 = 14.88(14.9배)와 (121/31)^2 = 15.24(15.2배)는 입력이 다른 서로 다른 예시.
- 04-1 NO-CHANGE: ch04_02 67행과 96행이 이미 "슬라이드 오기, Manipulation이 맞다"고 밝힘.
- 04-2 NO-CHANGE: ch04_04 표의 irregular Gemini "0 근처"와 "입력 방식은 그림에서 구분되지 않아 확인 불가"가 이미 병기됨.
- 04-3 NO-CHANGE: 논문 Fig. 8 원본 그림(figures\04_paper_veo_fig8_symmetry.png)을 열어 확인. shapes Nano Banana best 37 / last 37, random best 28 / last 28, Veo 2 shapes best 20 / last 0, Veo 3 88/44, 100/72. 본문 서술과 일치(Nano Banana는 best와 last가 같아 한 값).
- 04-4 NO-CHANGE: ch04_06 87행은 이미 "영상 7,500개마다 6종 라벨이 한꺼번에 나오므로"로 풀려 있어 무의미한 곱셈 표기가 없음.
- 04-5 NO-CHANGE: ch04_06 17행이 "로스코를 떠올리게 하는 이름으로 보인다, 추정"으로 이미 추정 표기. 논문 Fig. 5 캡션이 'Rothko' raymap이라 부른다는 것은 본문에 있음.
- 04-7 NO-CHANGE: ch04_07 130행의 "이전 비율"은 같은 절의 "레이어 이전(transfer)"과 같은 말(가져온 층 수/40, 0~100%)이라 오기 아님. 바로 앞의 "이전 판본"(以前)과 같은 글자라 헷갈릴 수 있으나 오류는 아니므로 손대지 않음.
- 04-8 NO-CHANGE: "8천 개 영상"은 8.08K(논문 Table 2)의 어림(추정 표기 있음). 오류 아님.
- 04-9 NO-CHANGE: 논문 Table 2(EMDB MPJPE)에서 Ours 71.8, GVHMR 72.6, Genmo 73.0, TRAM 74.4 확인. 'Genmo' 철자도 논문 그대로. 레이더 차트 정규화 방식은 논문에서 찾지 못해 본문이 이미 "확인 불가"로 표시.
- 04-10 NO-CHANGE: 장난감 그림(figures\04_diag_grad_conflict.png)의 값으로 재계산. 왼쪽 |A|=1.02, |B|=1.00, cos=0.90: sqrt(1.0404+1.0+2x1.02x1.00x0.90) = sqrt(3.876) = 1.97. 오른쪽 |A|=1.02, |B|=0.99, cos=-0.55: sqrt(1.0404+0.9801-1.1108) = sqrt(0.910) = 0.95. 본문 1.97/0.95 맞음. 단 본문은 오른쪽 |B|=0.99를 적지 않았고 왼쪽 "(1.02, 1.00)"만 적음(오류 아님).
- 04-11 NO-CHANGE: ch04_01 24행 delta1 설명이 "1.25 이내(0.8~1.25)"의 범위와 예(0.75는 제외)를 함께 적어 max(pred/gt, gt/pred) < 1.25와 같은 뜻으로 쓰임. 용어집(ch04_10 239행)의 짧은 문장은 정의 생략일 뿐 오류 아님.

열어 본 근거 파일: arXiv 2410.07763(HARIVO), 2503.20314(Wan), 2607.09024(GenCeption), figures\04_paper_veo_fig8_symmetry.png, figures\04_diag_grad_conflict.png, figures\04_diag_data_eff.png.
