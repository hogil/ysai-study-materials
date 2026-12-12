# changelog M fix 11-14 (장 11~14 의심 항목 검증)

판정 요약 (총 54항목): FIXED 10 / NO-CHANGE 42 / UNVERIFIED 2
FIXED: 11-4, 11-6, 12-3, 12-7, 13-2, 13-11, 14-9, 14-14, 14-15, 14-18 (14-18은 11장 ch11_07에도 같은 문장이 있어 함께 수정)
UNVERIFIED: 13-5, 13-8 (14-8은 NO-CHANGE이나 히스토그램 단위 10^7만 미확인)
백업: parts\backup_round_m\ (ch11~ch14 전 파일 cp -n). 카드 csv 영향: 없음(cards_03 외 해당 문구 없음).

## 11장
- 11-1 NO-CHANGE. 표는 그림 `figures\11_diag_flow_toy.png` 오른쪽에 실제로 있다(step 10행의 다음 x = (0.50, -0.20)). 본문 "오른쪽:"으로 이미 안내.
- 11-2 NO-CHANGE. a=±1 반반일 때 MSE = 0.5(a+1)^2 + 0.5(a-1)^2 = a^2+1. a=0이면 1, a=1이면 0.5*4+0=2. 맞다(일: 직접 계산).
- 11-3 NO-CHANGE. 카메라당 256개는 `(추정)` 표기 유지. 788 = 3*256 + 20으로 ch11_05y 계산과도 맞는다.
- 11-4 FIXED. ch11_05y_pi0_params.md: 788*2*2.51e9 = 3.956e12 = 3.96 TFLOP, expert 10*51*2*0.31e9 = 0.316 TFLOP. 비율 3.956/(3.956+0.316) = 0.926 -> 93%(2.6B 기준 4.10/(4.10+0.306) = 93.1%, 4.7절과 일치). 원문 "≈3.9 TFLOP"(절삭)과 "92%"는 어림 오류.
  - 전: `$788\times2\times2.51\times10^9\approx3.9$ TFLOP` / `prefix가 92%를 차지해야` -> 후: `≈3.96 TFLOP` / `prefix가 약 93%($3.96/(3.96+0.32)=0.925$, 4.7절의 2.6B 기준 계산도 93%)를 차지해야`
  - 같은 숫자: ch11_02a_flow_cfg.md "FLOP으로는 prefix가 92%인데 실측은 63%"(4.7절 인용) -> 93%.
- 11-5 NO-CHANGE. pi0 논문(arXiv 2410.24164 v4) 부록 A에 `num_heads=18`이 실제로 그렇게 적혀 있음(확인). 본문이 "헤드 8개로 둠(확인 불가, 추정)"이라고 이미 밝힘.
- 11-6 FIXED. ch11_06_wam.md 5.4: Joint 580 ms, IDM 810 ms, Fast-WAM 190 ms(논문 Fig. 4, 5.5절/6절). 가장 느린 것은 IDM이므로 Joint에 "가장 느리다"는 틀림.
  - 전: `영상을 같이 denoise해야 해서 가장 느리다.**` -> 후: `영상을 같이 denoise해야 해서 느리다(세 변형 중 가장 느린 것은 IDM이다).**`
  - 5.5절의 IDM "가장 느리다", 표의 580 ms/가장 큼(810 ms)은 이미 맞아서 그대로.
- 11-7 NO-CHANGE. LingBot-VA s=0.5 대 0.6은 본문이 "논문 내부 표기 불일치, 확인 불가"로 병기.
- 11-8 NO-CHANGE. 6.1의 "5절 끝 p24-p25 주장(학습이 중요, 추론은 작게)"은 논문이 검증하는 범위이고, 6.8의 "더 깊게 attend" 설명(p32)은 검증 실험이 없다고 따로 적음. 서로 다른 주장이라 모순 아님.
- 11-9 NO-CHANGE. 30/50 Hz는 `(일, 가정)`. 32/30=1.07 s, 32/50=0.64 s, 0.19/1.07=18%, 0.19/0.64=30%로 "18-30%" 맞음.
- 11-10 NO-CHANGE. 오타 설명이 이미 본문에 있다.
- 11-11 NO-CHANGE. GR00T N1 행 = OpenVLA 행 숫자는 본문이 "복사 실수 가능성(확인 불가)"으로 이미 표기.

## 12장 (논문 RL Token arXiv 2604.23073 v2 본문을 도구로 열어 확인)
- 12-1 NO-CHANGE. 서로 다른 예시(행동 집합이 다름). 주장은 영향 없음.
- 12-2 NO-CHANGE. 감마 0.985/0.99 모두 가정 표기.
- 12-3 FIXED. ch12_04_s1_s3.md: 15분 = 25*900 = 22,500, 5시간 = 25*18,000 = 450,000. 수백만(예 300만)과 비교: 3,000,000/22,500 = 133(두 자릿수), 3,000,000/450,000 = 6.7(한 자릿수). "두세 자릿수"는 5시간 쪽에 맞지 않음.
  - 전: `수백만 스텝과는 두세 자릿수 차이다.` -> 후: `수백만 스텝(예: 300만)과 견주면 15분 쪽은 약 130배(두 자릿수), 5시간 쪽은 약 7배(한 자릿수) 적다(일: 직접 계산, 3,000,000/22,500≈133, 3,000,000/450,000≈6.7).`
- 12-4 NO-CHANGE (확인). 논문 6.2절: "140-dimensional chunked action" = C=10 x d=14. 맞다.
- 12-5 NO-CHANGE (확인). "forcing 계열은 이 교재 7장 주제": `07_forcing.md`가 7장. 맞다.
- 12-6 NO-CHANGE. CLOVA 추정 표기가 이미 있음.
- 12-7 FIXED(표기 보강). 논문 알고리즘 1을 열어 보니 11행이 `ã <- a_human if intervention`이다(논문 번호가 맞음). 본문 7.4절 의사코드에서는 5)번이라 번호가 달라 혼동되므로 "논문 알고리즘 1의 11행, 7.4절 의사코드의 5)번"으로 병기. 수정 3곳: ch12_07_training.md 두 곳(6.3 본문, 자기 점검 6번), ch12_09b_walkthrough.md 6단계.
- 12-8 NO-CHANGE (확인). 논문은 "small fixed standard deviation"이라고만 하고 sigma, beta, N_warm 값을 적지 않음(`N_warm`은 기호만).
- 12-9 NO-CHANGE (확인). 논문 7.3절 Q3: "replacing the RL token with a ResNet-10 encoder reduces throughput by 50%" 그대로. 그래프 읽기(-60~-72%)와의 차이는 본문이 이미 "확인 불가"로 병기.
- 12-10 NO-CHANGE. 98.0/98.1/98.2는 서로 다른 그림의 반올림 차이.
- 12-11 NO-CHANGE (확인). 논문 Fig. 8 부근 본문: "Half of the RL episodes ... are faster than all of the teleoperated demonstrations" 그대로. 47%와의 차이는 본문이 이미 표기.
- 12-12 NO-CHANGE (확인). 논문 6절: "we perform two critic updates for each actor update". 본문 "critic 2번, actor 1번"과 일치.
- 12-13 NO-CHANGE (확인). 논문 Fig. 7 캡션: "after consuming only 5 minutes of data on the critical part of the task (total experiment time ~40mins)". 본문 5분/40분과 일치. (엄밀히 40분은 전체 실험 시간이라는 해석 여지가 있으나 본문도 "규모"라고 적음.)

## 13장
- 13-1 NO-CHANGE. n(n+1)/2 = 100*101/2 = 5,050 대 100과 맞다.
- 13-2 FIXED(기호 풀이 보강). Context-as-Memory 논문(arXiv 2506.03141) 알고리즘 1 4행·7행: `cam_0`는 예측 구간 x0의 카메라 포즈, `cam^c`는 문맥의 카메라. ch13_07_sec4.md: `cam^c는 문맥의 카메라다.` -> `cam^c는 문맥의 카메라, cam_0은 예측할 구간 x0의 카메라 포즈다(논문 알고리즘 1).`
- 13-3 NO-CHANGE (확인). `figures\13_diag_context_cost.png` 오른쪽 축 눈금이 10^4, 10^5, ... 로 한 칸마다 10배. 값 1.6e5=400^2, 4.0e6, 1.0e8, 1.6e9도 맞음.
- 13-4 NO-CHANGE (확인). arXiv 2606.09828 = "Latent Spatial Memory for Video World Models", 2026-06-08, Mirage 제안. 존재 확인.
- 13-5 UNVERIFIED. "그림 17쪽의 (B)"가 논문 쪽수인지 슬라이드 쪽수인지 못 가렸다(슬라이드 17은 MosaicMem representation 슬라이드라 GEN3C 그림이 아님). 논문 해당 쪽을 열지 못함. "아래 11쪽"은 슬라이드 11(논문 그림 캡처 슬라이드, `13_p11.png`)로 일관.
- 13-6 NO-CHANGE. 64 = s^2은 stride 8 가정(s=8)에서 성립, 본문이 이미 가정으로 표기.
- 13-7 NO-CHANGE (유도 확인). T = T^{cw}(월드->카메라)이면 T_i^{-1}은 소스 카메라->월드, T_j는 월드->목표 카메라라서 식 K_j T_j T_i^{-1} K_i^{-1}와 표의 2, 3단계가 맞다. 모순 아님.
- 13-8 UNVERIFIED. LiveWorld(arXiv 2603.07145) 본문에서 식 (3)-(5)의 G_evo/G_render/C_t 기호를 검색했으나 해당 구절을 찾지 못했다. 본문의 "C는 카메라 조건" 풀이는 그대로.
- 13-9 NO-CHANGE (확인). 7절 식 2 풀이에 `D_{t1} D_{t2}^{-1}`가 실제로 있고 식 5가 그 위쪽 블록을 가리킴.
- 13-10 NO-CHANGE (확인). 슬라이드 27쪽(`Week14\멀티모달 12 Memory.pdf`): "Explicit mem Camera control -> temporal unfold ?" 문구가 있음.
- 13-11 FIXED. ch13_11_sec8.md: RotErr 5.32, 4.99, 1.63, 0.89. WRoPE 1.63: 5.32/1.63=3.26, 4.99/1.63=3.06. full 0.89: 5.32/0.89=5.98, 4.99/0.89=5.61. "5배 이상"은 full에만 맞음.
  - 전: `**MosaicMem 계열이 5배 이상 낮다.**` -> 후: `**MosaicMem 계열이 3배 이상 낮다**(WRoPE 1.63은 5.32/1.63=3.3배와 4.99/1.63=3.1배, full 0.89는 5.32/0.89=6.0배와 4.99/0.89=5.6배, 일: 직접 계산)**.**`

## 14장
- 14-1 NO-CHANGE. abar_t는 DDPM에서 1에서 0으로 줄어드는 값이 표준. 0.8*2+0.6*(-1)=1.0도 맞다.
- 14-2 NO-CHANGE (계산 확인). dX/dt=3-X, X(0)=-1. 정확해 X(1)=3-4/e=1.5285. Euler h=1: -1+1*4=3.0, 오차 1.471(=1.47). 2스텝 2.0, 4스텝: -1->0->0.75->1.3125->1.734, 1.734-1.529=0.205("0.2 가까이"). 모두 맞다.
- 14-3 NO-CHANGE. 교수 발언에 필자 주석 이미 있음.
- 14-4 NO-CHANGE. 설명을 추가하지 않은 상태가 안전.
- 14-5 NO-CHANGE. p42 단락에서 가정 명시.
- 14-6 NO-CHANGE. 중복 참조 합침으로 해결.
- 14-7 NO-CHANGE. 두 CFG 표기 차이는 본문이 이미 표기하고 연습 3(c)가 관계를 묻는다.
- 14-8 NO-CHANGE (SVD 4.2배: 11.09/2.65=4.185). 히스토그램 세로축 "단위 10^7"은 UNVERIFIED(논문 그림 미확인, 고치지 않음).
- 14-9 FIXED. ch14_20_b_06a.md: 나열된 항목이 제목, 사진, 캡션, 각주의 네 가지.
  - 전: `확인할 수 있는 것은 세 가지뿐이다.` -> 후: `확인할 수 있는 것은 네 가지뿐이다.`
- 14-10 NO-CHANGE. 인용된 문장 `'슬라이드 p17'이라고 적혀 있다`는 현재 본문(ch14_20_b_06b.md)에 없다(이미 정리됨). 5장 p17(`figures\05_p17.png`)이 있어 34행의 참조는 맞음.
- 14-11 NO-CHANGE. 추정 표기 유지.
- 14-12 NO-CHANGE. `figures\08_paper_pw_fig6.png`에 PhysWorld 막대는 성공 82, 파지 3, 동역학 8, 재구성 7로 합 100이고 추적 항목이 없다. 100-82-3-8-7=0이므로 추적 0%는 산술로 맞다. 본문 "(각 합 100)" 유지.
- 14-13 NO-CHANGE. 본문이 이미 "논문이 명시하지 않았다, 확인 불가"로 표기.
- 14-14 FIXED(쪽 번호 구분). ch14_deck_text_index.md: "10 p27 Tokens = tokens per frame x frames 576 x 64 = 36,864"는 10장 원본 슬라이드 p27, 복습 덱에서는 p46(`14_p46.png`, 같은 내용). ch14_30_c_10b_vlm.md 도식 설명: `점선(슬라이드 p27의 36,864)` -> `점선(10장 원본 슬라이드 p27의 36,864, 복습 p46의 같은 슬라이드)`.
- 14-15 FIXED. `Week15\review-lecture-slides.pdf` p43 글자층: 제목 아래 항목이 "Image encoder + text encoder", "400M web image-text pairs", "Symmetric InfoNCE", "L = ...", "N x N cosine-similarity matrix", "Diagonal = positive pairs"로 6개(본문 나열도 6개). ch14_30_c_10a_vlm.md: `슬라이드의 글은 일곱 줄이다.` -> `슬라이드의 글은 제목을 빼고 여섯 항목이다.`
- 14-16 NO-CHANGE. 논문 표기 그대로(상한 L과 손실 L 겹침은 논문의 표기).
- 14-17 NO-CHANGE. 810/190=4.26, 580/190=3.05. 논문 초록 "over 4x faster than existing imagine-then-execute WAMs"와 11장 6.6절과 일치.
- 14-18 FIXED. ch14_30_c_11b_wam.md 및 ch11_07_fastwam.md(같은 계산): 97.6% 쪽 SE = sqrt(0.976*0.024/2000) = 0.34점, 93.5% 쪽 SE = sqrt(0.935*0.065/2000) = 0.55점, 차이의 SE = sqrt(0.34^2+0.55^2) = 0.65점, 4.1/0.65 = 6.3 표준오차. 원문 8.5는 두 모델 SE를 같게 둔 값. 결론은 같음.
  - 전: `그러면 4.1점은 약 8.5 표준오차로 우연으로 보기 어렵고,` -> 후: `... 약 8.5 표준오차로 우연으로 보기 어렵다(93.5% 쪽의 폭 0.55점을 따로 쓰면 차이의 표준오차가 약 0.65점이라 약 6.3 표준오차이고, 결론은 같다, 일: 직접 계산). 그리고 ...`
  - 0.9점(Joint 대 Fast-WAM)은 1.9(원문)와 2.1(0.9/0.43)의 어림 차이라 그대로.
- 14-19 NO-CHANGE (확인). 논문 7.2절: "400 and 1000 episodes", "approximately 15 minutes to 5 hours", critical phase 5-20 s. 비용 도식 가정 계산: 5+10+5=20 s, 1000*20=20,000 s=5.56 h, 로봇 1000*5=5,000 s=1.39 h, 400*20=8,000 s=2.2 h 모두 맞다.
