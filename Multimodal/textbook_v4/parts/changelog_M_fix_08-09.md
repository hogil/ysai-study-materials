# changelog M fix: 장 08~09 (id 08-1~08-15, 09-1~09-15)

판정 요약: 30건 = FIXED 11, NO-CHANGE 19, UNVERIFIED 0.
- FIXED: 08-1, 08-3, 08-4, 08-8, 08-11, 08-13, 09-3, 09-5, 09-8, 09-10, 09-13
- NO-CHANGE: 08-2, 08-5, 08-6, 08-7, 08-9, 08-10, 08-12(값은 맞음, 풀이 보충만 추가), 08-14, 08-15, 09-1, 09-2, 09-4, 09-6, 09-7, 09-9, 09-11, 09-12, 09-14, 09-15
- 수정 파일: ch08_00_intro.md, ch08_01_roadmap_unipi_intro.md, ch08_08_rl_review.md, ch08_11_sim_env.md, ch08_13_results_end.md, ch09_03_motionloss.md, ch09_05_guidance.md, ch09_08_results.md, ch09_09a_jamflow.md, ch09_09b_jamflow.md (백업: parts\backup_round_m\)
- 카드(cards\*.csv) 영향: **카드 수정 필요 1건.** 08-4(자기 점검 4번 "두 가지" -> "세 가지")는 `cards\cards_08_physical_ai.csv` 11행과 `cards\cards_all.csv` 820행에 같은 질문 "UniPi의 설계가 희생하는 것 두 가지?"가 남아 있다(답은 세 가지). 카드는 건드리지 않았으니 메인이 처리.
- 논문 확인 도구: arXiv 2302.00111 v3(UniPi), 2511.07416 v1(PhysWorld), 2509.21893 v1(Syncphony), 2506.23552 v2(JAM-Flow)의 본문을 mcp__arxiv로 검색했다.

---

## 08장

### 08-1 FIXED (표현 모호 해소)
- ch08_00_intro.md, 기초 2.
- 이전: "구성 요소는 다섯이다. ... 정책 $\pi$. 이 네 요소(상태, 행동, 전이, 보상)를 수학적으로 적은 틀이 MDP다."
- 새: "... 이 중 정책을 뺀 네 요소(상태, 행동, 전이, 보상)를 수학적으로 적은 틀이 MDP다."
- 근거: 다섯 개를 나열한 뒤 "이 네 요소"라고만 해 독자가 어느 하나가 빠졌는지 알기 어렵다. MDP는 (S, A, T, R)(+할인율)이고 정책은 MDP의 풀이 대상이라 정책 제외가 맞다. 숫자·사실은 그대로.

### 08-2 NO-CHANGE
- ch08_01 p4 문단 "arXiv 2023년 1월" / arXiv 2302.00111.
- 근거: arXiv API 제출일 published = 2023-01-31T21:28:13Z. 번호는 2월(2302)로 붙었어도 제출은 1월 31일이라 "2023년 1월"이 맞다.

### 08-3 FIXED
- ch08_01_roadmap_unipi_intro.md, p4 문단.
- 이전: "한편 두 논문 모두 DeepMind 연구자가 저자에 있고 Yilun Du는 두 논문의 참고문헌과 저자 목록에서 모두 확인된다(PhysWorld의 참고문헌 [5]는 UniPi다)."
- 새: "한편 두 논문 모두 DeepMind 연구자가 저자에 있다. 다만 Yilun Du는 UniPi의 제1저자일 뿐 PhysWorld의 저자 목록에는 없다(논문 저자 목록 12명, arXiv 2511.07416). PhysWorld의 참고문헌 [5]가 UniPi다."
- 근거: PhysWorld 저자 12명 = Jiageng Mao, Sicheng He, Hao-Ning Wu, Yang You, Shuyang Sun, Zhicheng Wang, Yanan Bao, Huizhong Chen, Leonidas Guibas, Vitor Guizilini, Howard Zhou, Yue Wang. Yilun Du 없음. 참고문헌은 Liang[1], Wang[2], Tian[3], Jang[4], Du et al. 2023 UniPi[5] 순이라 [5]는 맞고, Du는 참고문헌 [6] Ko et al.의 공저자로도 나온다. 즉 "저자 목록에서 확인된다"가 틀렸다.

### 08-4 FIXED
- ch08_01 '스스로 점검' 4번 (질문 문장).
- 이전: "UniPi의 설계가 희생하는 것 두 가지?" (정답은 세 가지 나열)
- 새: "UniPi의 설계가 희생하는 것 세 가지?"
- 근거: 같은 파일 본문이 희생하는 것을 (1) 행동 정확도 (2) 속도 (3) 물리적 정합 세 가지로 적고 정답도 세 가지다. 정답은 그대로 두고 질문의 개수만 맞췄다. 카드 csv는 위 요약 참고.

### 08-5 NO-CHANGE
- ch08_03 항목 3, 4: "Video U-Net (1.7B)", "T5-XXL 46억".
- 근거: 논문 부록 A.1 "We use T5-XXL to process input prompts which consists of 4.6 billion parameters ... first-frame conditioned video diffusion models on 10x48x64 videos ... with 1.7B parameters". 일치.

### 08-6 NO-CHANGE
- ch08_05 p16 슬라이드 막대(약 41) vs 표(46.1).
- 근거: 논문 Table 1에서 UniPi Novel Relation = 46.1 ± 3.0 (UniPi 행 59.1/53.2/60.1/46.1). 본문이 이미 "그래프가 거친 이미지라 읽은 값, 표를 쓴다"고 밝힘. 본문의 베이스라인 최고값(19.4, 12.8, 13.2, 9.6)과 배율 3.05/4.16/4.55/4.80배도 논문 Table 1로 다시 계산해 맞음(59.1/19.4=3.046, 53.2/12.8=4.156, 60.1/13.2=4.553, 46.1/9.6=4.802).

### 08-7 NO-CHANGE
- ch08_06 Table 3 문단의 9.8, 5.3, 11%.
- 근거: 논문 Table 3 (Place Bowl / Pack Object / Pack Pair): State+BC 9.8±2.6 / 21.7 / 1.3, Image+BC 5.3±1.9 / 5.7 / 7.8, Image+TT 4.9 / 19.8±0.4 / 2.3, Diffuser 14.8 / 15.9 / 10.5, UniPi 51.6 / 75.5 / 45.7. "Pack Pair 베이스라인 11% 이하"(최대 10.5), ± 범위 0.4~3.7 모두 맞음.

### 08-8 FIXED
- ch08_08_rl_review.md, p26 해설 둘째 문단.
- 이전: "표의 첫 줄 "an environment"와 "a world model"의 대응을 ..."
- 새: "두 목록의 첫 항목인 "an environment"와 "a world model"의 대응을 ..."
- 근거: 같은 파일의 그림 설명과 앞 문단이 p26을 왼쪽 목록/오른쪽 목록이라고 적었고 표가 아니다.

### 08-9 NO-CHANGE
- ch08_07 13행: 원문 "다섯 번째 정보"는 이미 "하나 더 눈에 띄는 점은"으로 바뀌어 있어 개수 불일치가 남아 있지 않다. 추가 수정 없음.

### 08-10 NO-CHANGE
- ch08_09 23행 "논문 Sec. III", 식 (8), (9).
- 근거: PhysWorld 논문은 I Intro, II Related, III Method, IV Experiments 번호 체계(본문 "Sec. IV-A" 표기와 참고문헌 "§III-B" 표기로 확인). 식 (8) = tracking reward r_trk, 식 (9) = grasp reward r_grasp. 본문의 "보상 식 (8)이 추적, (9)가 파지"와 일치.

### 08-11 FIXED
- ch08_11_sim_env.md, 질량 설명.
- 이전: "시뮬레이터에서 물체를 움직이는 힘은 질량에 반비례하므로 가벼운 토마토는 작은 힘에도 많이 움직이고 ..."
- 새: "시뮬레이터에서 같은 힘을 가했을 때 물체의 가속도는 질량에 반비례하므로(F = ma) 가벼운 토마토는 작은 힘에도 많이 움직이고 ..."
- 근거: 뉴턴 제2법칙 a = F/m. 힘이 질량에 반비례하는 것이 아니라 같은 힘에서 가속도가 반비례. 뒤따르는 결론(가벼운 것이 더 움직인다)은 그대로 맞다.

### 08-12 NO-CHANGE (계산은 맞음, 풀이 보충 추가)
- ch08_11_sim_env.md, 중력 정렬 손계산 3단계.
- 직접 계산(일: 직접 계산): n = (0, sin15, cos15), u = (1,0,0), θ = 15도. 회전 R n = n + sinθ (u×n) + (1−cosθ) u×(u×n) (로드리게스 공식, K² 형태). u×n = (0, −cos15, sin15), u×(u×n) = (0, −sin15, −cos15). 둘째 성분 = sin15 − sin15·cos15 − (1−cos15)·sin15 = 0 (수치 검산 1e-17). 셋째 성분 = cos15 + sin²15 − (1−cos15)cos15 = cos²15 + sin²15 = 1. 결과 (0,0,1) = e_z. 즉 식은 틀리지 않았고 출처 식이 본문에 없었을 뿐이다. numpy로 x축 +15도 회전 시 (0,0,1) 확인.
- 처리: 틀린 곳이 없어 판정은 NO-CHANGE이나, 독자가 "..."를 풀 수 있도록 3단계 끝에 위 공식과 둘째·셋째 성분 계산 두 문장을 덧붙였다(숫자 변경 없음).

### 08-13 FIXED
- ch08_13_results_end.md, 결론 두 문장 해설.
- 이전: "두 방법 모두 설계가 완전히 같지 않아 ..." (바로 앞이 RIGVid, Gen2Act, AVDC 세 방법)
- 새: "세 방법 모두 설계가 완전히 같지 않아 ..."
- 근거: 같은 문단의 "세 비교 방법(RIGVid, Gen2Act, AVDC)". 논문 5.2절에도 세 방법 (i) RIGVid (ii) Gen2Act (iii) AVDC.

### 08-14 NO-CHANGE
- ch08_13/ch08_10: "실패 18% 안에서는 약 39%", "추적 5%에서 0%".
- 근거: 논문 5.2절 본문 "grasping failures from 18% to 3% and eliminates tracking failures from 5% to 0% ... introduces 7% reconstruction errors". PhysWorld 성공 82%, RIGVid 67%도 본문에 있음. 실패 18%(=100−82) 중 재구성 7%이므로 7/18 = 38.9%, 약 39%가 맞다. Gen2Act 46, AVDC 30, 동역학 10/8은 그림 값이라 본문 텍스트로 확인하지 못했으나 합이 100이 되어(67+18+10+5, 82+3+8+7) 자기모순이 없다. 수정 없음.

### 08-15 NO-CHANGE
- ch08_10 36여 차원, 7+7+1+7+7+7.
- 근거: 논문 식 (6) o_t = [x_ee(7), x_obj(7), τ_t(1), x^o(7), x_grasp(7), d_pre, x_base(7)]. d_pre 차원은 논문에 명시 없음. 합 7+7+1+7+7+7 = 36 맞고 본문이 d_pre 제외·확인 불가를 이미 밝힘. "36여 차원"은 d_pre를 포함한 근삿값 표현으로 문제 없음.

---

## 09장

### 09-1 NO-CHANGE
- ch09_00 기초 4: 1 + 120/8 = 16, 한 칸 약 0.33초.
- 근거: 121프레임/24fps가 5초(논문 24fps 설정), 1 + 120/8 = 16 맞고 8프레임/24fps = 0.333초 맞음. 본문이 "첫 프레임을 따로 세는 방식을 가정"이라 밝혀 둠.

### 09-2 NO-CHANGE (이미 고쳐져 있음)
- ch09_03 3.3.2: 현재 "답은 위의 식에 있다."로 온전하다. round K 백업에는 "답은에 있다."로 잘려 있었으나 현재 본문에서는 복구됨. 추가 수정 없음.

### 09-3 FIXED
- ch09_03_motionloss.md, 3.3.3 토이 B.
- 이전: "(아래 도식과 같은 설정이다. 이전 판에는 "4, 5"로 적혀 있었으나 도식의 정답 latent가 프레임 4~5에서 0.8, 6에서 0으로 돌아가 인접 차이가 4와 6에서 생기므로 바로잡았다)."
- 새: "(아래 도식과 같은 설정이다. 정답 latent가 프레임 4~5에서 0.8이고 6에서 0으로 돌아가므로 인접 차이가 생기는 프레임은 4와 6이다)."
- 근거: 편집 기록 같은 문구를 제거하고 근거만 남김. 계산 검증: 인접 차이는 프레임 4 (0.8−0), 5 (0.8−0.8=0), 6 (0−0.8)이므로 움직임 프레임은 4, 6. 토이 B 수치 0.0928, 0.0328/0.0928 = 35.3%도 맞음.

### 09-4 NO-CHANGE
- ch09_02 2.4: Syncphony 논문 3D RoPE vs Pyramid Flow 1D RoPE. 본문이 "두 서술이 완전히 일치하지 않는다. 세부는 확인 불가"라고 이미 병기.

### 09-5 FIXED
- ch09_05_guidance.md, "이 한 줄 슬라이드를 항별로 읽기".
- 이전: "w가 0 이상이면 그 점은 두 점 사이가 아니라 ε(c) 쪽 바깥에 놓인다"
- 새: "w가 0보다 크면 그 점은 두 점 사이가 아니라 ε(c) 쪽 바깥에 놓인다"
- 근거: ε̃ = (1+w)ε(c) − wε(∅). w = 0이면 ε̃ = ε(c)로 끝점 위에 있고 바깥이 아니다(문단 끝에 이미 "w = 0이면 ε̃ = ε(c)로 가이던스 없음"이 있어 서로 어긋났다).

### 09-6 NO-CHANGE
- ch09_07 δ 5 ms(부록 C.1) vs 0.05 s(부록 C.2.1). 본문이 "서로 모순", "끝내 확정할 수 없다"로 두 곳에 이미 밝히고 논문 정정판 없음.

### 09-7 NO-CHANGE
- Table 8 CycleSync 22.04 vs Table 1 16.48. 논문 부록 Table 8에서 Pyramid Flow 8.15, Syncphony 22.04 확인(값은 논문과 일치). 논문이 부분집합 여부를 설명하지 않으며 본문이 "20개 영상 부분집합으로 보이나 논문이 명시하지 않음, 확인 불가"라고 밝힘.

### 09-8 FIXED
- ch09_08_results.md, 강의의 맥락.
- 이전: "... 똑같이 됩니다."" 이어에 "뭔가 화난 것 같긴 한데 ..."
- 새: "... 똑같이 됩니다."" 이어서 "뭔가 화난 것 같긴 한데 ..."
- 근거: 문맥상 "이어서" 오타.

### 09-9 NO-CHANGE
- 슬라이드 p26/p28 표 값 vs 부록 표 번호/값 불일치: ch09_08 96행과 ch09_10 95행에 "논문이 명시하지 않음, 미해결(추정)"으로 이미 밝혀 둠. 값 자체(24.96, 55.36, 27.75, 21.88, 50.44, 25.19)는 논문 Table 8과 일치 확인.

### 09-10 FIXED
- ch09_09a_jamflow.md, 9.1절 그림 읽기와 "네 얼굴을 하나씩".
- 이전(10행): "모두 **입이 벌어진 순간**이다." / (12행): "(앞서 이전 판이 "모두 입이 벌어진 순간"이라고 쓴 부분을 바로잡는다)"
- 새(10행): "셋째(금발 여성)만 입을 다물고 있고 나머지 셋은 **입이 벌어진 순간**이다." / (12행): "(그래서 네 장이 모두 입이 벌어진 순간은 아니다)"
- 근거: figures\09_p32.png를 직접 봄. 셋째 금발 여성은 입이 다물려 있고 나머지 셋은 입이 벌어져 있음. 그림 캡션(대부분 입을 약간 벌리고, 셋째는 거의 다문 순간)은 이미 맞았다. 12행의 편집 기록 문구도 제거.

### 09-11 NO-CHANGE
- 계산: 24000/256 = 93.75 mel 프레임/초, 5초 = 468.75 -> 469칸. 9.5.1 토이의 오디오 500토큰은 본문이 필자 가정으로 표시.

### 09-12 NO-CHANGE
- 계산: 25/93.75 = 0.2667초(0.27초). 정렬 후 모션 (25/125)x469 = 93.8, 오디오 94는 반올림 차이이고 본문이 "거의 같다"고 씀. 오류 아님.

### 09-13 FIXED
- ch09_09b_jamflow.md, 9.4절 마스크 서술(논문 4.4절).
- 이전: "**오디오 토큰**은 ... 전역 self-attention을 유지한다. 한편 모션은 **같은 시각의 모션 토큰만** 보고, 모션끼리의 self-attention은 완전히 막는다."
- 새: "... 한편 오디오 토큰이 다른 모달리티에서 볼 수 있는 것은 **같은 시각의 모션 토큰만**이고, 모션끼리의 self-attention은 완전히 막는다(논문 4.4절 "restrict cross-modal attention to only motion tokens at the same timestamp, with motion-to-motion self-attention entirely masked out")."
- 근거: JAM-Flow 논문 4.4절 "for audio tokens, we retain full global self-attention across the utterance, but restrict cross-modal attention to only motion tokens at the same timestamp". 주체는 오디오 토큰이다. 같은 파일 330행 풀이(오디오 query = 오디오 8개 + 같은 시각 모션 1개 = 9개)와도 맞는다. 참고: 논문은 같은 절에서 motion self-attention이 국소 창이라고도 쓰고 "motion-to-motion entirely masked out"도 쓴다(논문 내부 표현 불일치 가능성). 본문은 논문 문장을 그대로 따랐다.

### 09-14 NO-CHANGE
- ch09_09b 254행 "모션이 오디오를 이끈다(추정)". 논문 Discussion(6절) "asymmetric adaptation: model preserves visual consistency with minimal changes to lip motion, while adjusting the audio more substantially"와 본문 앞 문장이 일치하고, "이끈다" 해석은 필자의 추정으로 이미 표기됨.

### 09-15 NO-CHANGE
- ch09_10 14번 "Audio RoPE 제거는 CycleSync 15.31 -> 14.41 정도 하락". 논문 Table 11: w/o Audio RoPE 14.41±1.40, w/ Audio RoPE 15.31±1.49. 15.31은 "ASG 없음(w=0)" 기본 전체 모델 값과 같은 수이고(ch09_04 80행, ch09_08 86행), 14.41은 RoPE만 뺀 값이라 짝이 맞다(하락 0.90, ch09_08 149행 표와 일치). 짝이 다르다는 의심은 오류 아님.
