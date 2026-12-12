# changelog_M_fix_10b (round M, 의심 id 10-18 ~ 10-34)

요약: FIXED 9 (10-18, 10-19, 10-21, 10-23, 10-26, 10-29, 10-30, 10-31, 10-33[설명 보강]) / NO-CHANGE 8 (10-20, 10-22, 10-24, 10-25, 10-27, 10-28, 10-32, 10-34) / UNVERIFIED 0.
백업: parts\backup_round_m\ 에 ch10_07_sec3b, ch10_09_sec4, ch10_11_sec6, ch10_12_sec7, ch10_13_sec8_end 원본 복사. ch10_08_sec3c는 수정 직후 백업해서, 백업본의 해당 두 줄을 수정 전 값(3.1절, 3.2절)으로 되돌려 만든 것이다(다른 곳은 동일).
카드 csv는 건드리지 않았다. 영향 확인된 카드 없음.

## 10-18 FIXED (ch10_07_sec3b.md, "결과를 읽는 법.")
- 이전: "...이 증가는 글자와 세부가 필요한 과제(TextVQA)에서 상대적으로 눈에 띈다(일)."
- 새: "다만 이 두 과제의 순증은 VQAv2(+1.8)가 TextVQA(+1.2)보다 크다. 같은 표에서 HD의 순증이 가장 큰 것은 VisWiz로, 53.6에서 57.5로 +3.9다(위 표, 논문 Table 3). 글자와 세부가 필요한 과제에서 이득이 크다는 해석은 TextVQA보다 VisWiz 쪽이 더 잘 뒷받침한다(일: 직접 계산)."
- 근거(일: 직접 계산): TextVQA 62.5 - 61.3 = 1.2, VQAv2 81.8 - 80.0 = 1.8, VisWiz(논문 표기 VizWiz) 57.5 - 53.6 = 3.9. 상대 증가율도 TextVQA 1.2/61.3 = 1.96%, VQAv2 1.8/80.0 = 2.25%로 TextVQA가 작다. 값은 같은 파일 위쪽 표와 그림 3.6-6 캡션(논문 Table 3, 2310.03744)과 일치.
- 같은 숫자 다른 위치: 표 아래 문장(290행 "VisWiz, TextVQA에서 이득이 크고")은 TextVQA도 +1.2 이득이라 모순 없어 그대로 둠.

## 10-19 FIXED (ch10_07_sec3b.md, 보강3 (5))
- 이전: "...한 단어 답을 요구하면 한 영역에 집중하는 쪽으로 학습되었다는 것이 LLaVA-1.5 Table 1(응답 형식을 바꿔 출력을 조정)의 취지다."
- 새: "...한 영역에 집중하는 쪽으로 학습되었으리라고 볼 수 있다(일: 직관적 해석이며 논문이 attention을 측정한 것은 아니다). LLaVA-1.5 Table 1이 보이는 것은 형식 프롬프트에 따라 출력의 길이와 모양이 달라진다는 점이다(논문 3.2절, Table 1)."
- 근거: arXiv 2310.03744 Table 1 캡션 "Visual input example to illustrate the challenge of (a) multitask balancing and (b) different format prompts", 3.2절 Response Format Prompting. attention 분포에 대한 서술은 논문에 없다.

## 10-20 NO-CHANGE
- 11개(abstract/캡션) 대 축 12개(레이더 차트)는 ch10_07_sec3b.md 61행과 355행이 이미 병기해 밝혀 둠.

## 10-21 FIXED (ch10_08_sec3c.md 20행, 41행)
- 이전: "Qwen2-VL의 방법 (논문, arXiv 2409.12191, Qwen Team, 2024, 3.1절)" / "학습(training) 단계 (논문 3.2절)"
- 새: "... 2024, 2.1절)" / "학습(training) 단계 (논문 2.2절)"
- 근거: arXiv 2409.12191 LaTeX 절 목록(list_paper_latex_sections): 2 Approach, 2.1 Model Architecture, 2.2 Training, 3 Experiments, 3.3.1 Dynamic Resolution. 본문의 "논문 2.1절"(67, 76행), "2.2절"(115행 부근), "3.3.1절 ablation"(39행)과 맞춘다.

## 10-22 NO-CHANGE
- 1.4조(Qwen2-VL 논문) 대 1.2T(Qwen2.5-VL 논문의 인용)는 ch10_08_sec3c.md 49행과 ch10_13_sec8_end.md 170행이 이미 불일치를 밝혀 둠.

## 10-23 FIXED (ch10_09_sec4.md 17행, "숫자로 감 잡기")
- 이전: "원 LLaVA는 595K와 158K였다. Stage 1이 훨씬 많은 쌍을 쓰지만 학습되는 파라미터는 connector뿐이라 계산이 작고, Stage 2는 데이터가 더 적어도 LLM까지 풀어서 더 비싸다."
- 새: "원 LLaVA는 595K와 158K였다. 원 LLaVA는 Stage 1이 훨씬 많은 쌍(595K 대 158K)을 쓰지만 ... Stage 2는 데이터가 더 적어도 LLM까지 풀어서 더 비싸다. LLaVA-1.5는 Stage 2 데이터(665K)가 Stage 1(558K)보다 많아졌지만(일: 직접 비교), Stage 2가 LLM까지 푼다는 점은 그대로다."
- 근거: 같은 파일 표(65-66행)와 ch10_07_sec3b.md 54-55, 70행: LLaVA 595K > 158K, LLaVA-1.5 558K < 665K.

## 10-24 NO-CHANGE
- BLIP-2 사전학습 이미지 1.29억 = 129M. arXiv 2301.12597 Model Pre-training: "129M images in total, including COCO, Visual Genome, CC3M, CC12M, SBU, and 115M images from LAION400M". ch10_06_sec3a.md 363행(1.15억)과도 일치.

## 10-25 NO-CHANGE
- 5.4 "프레임당 토큰 수(여기서 276)"는 같은 문단 뒤 그림 5.4-3 캡션이 "336 x 644 영상(묶음당 12 x 23 = 276토큰)"으로 정의한 별도 예다. 앞의 프레임당 4토큰 토이와는 서로 다른 예시. 12 x 23 = 276 맞음.

## 10-26 FIXED (ch10_11_sec6.md 162행)
- 이전: "이미지는 두 단계를 거쳐 transformer가 읽는 벡터가 된다." (바로 아래 번호 항목 4개)
- 새: "이미지는 아래 네 단계를 거쳐 transformer가 읽는 벡터가 된다."
- 근거: 본문 안 모순(두 단계 대 번호 항목 4개). backup_round_a와 k에도 같은 문구가 있어 이전 판에서 고쳐진 적이 없다.

## 10-27 NO-CHANGE
- Chameleon 4.4T(표 1) 대 9.2조(본문의 본 토큰 수)는 ch10_11_sec6.md 71행 표에 이미 병기, ch10_13_sec8_end.md 170행에서도 불일치 항목으로 밝힘.

## 10-28 NO-CHANGE
- 34B에 z-loss만 필요했다는 본문 서술과 norm 재배치는 ch10_11_sec6.md 97행이 이미 "서술이 서로 어긋나 보인다"고 밝힘.

## 10-29 FIXED (ch10_12_sec7.md 21행, MMMU 인용)
- 이전: "...Humanities & Social Science, Tech & ..."고 한다."
- 새: "...Humanities & Social Science, Tech & Engineering), **30개 과목, 183개 세부 분야**, **30종의 서로 다른 이미지 유형**(차트, 도해, 지도, 표, 악보, 화학 구조 등)을 포괄한다"고 한다(논문 abstract)."
- 근거: textbook_v3\10_vlm.md 2132행에 온전한 문장이 있었고(backup_round_a부터 이미 잘려 있었다), arXiv 2311.16502 abstract로 확인("covering six core disciplines: ... and Tech & Engineering. These questions span 30 subjects and 183 subfields, comprising 30 highly heterogeneous image types, such as charts, diagrams, maps, tables, music sheets, and chemical structures"). v3의 "회로도"는 논문 "diagrams"에 맞춰 "도해, 지도, 표"로 바로잡았다.

## 10-30 FIXED (ch10_12_sec7.md 35행, POPE 토이)
- 이전: "...Yes 비율 = 980 / 1000 = **98%**다. ..."예"라고 답하는** 것이다."
- 새: "...**98%**다. F1만 보면 그럴듯하지만 모델은 사실상 **항상 "예"라고 답하는** 것이다."
- 근거: textbook_v3\10_vlm.md 2146행의 온전한 문장. 계산 확인: Accuracy (500+20)/1000 = 52%, Precision 500/980 = 51.0%, Recall 100%, F1 = 2 x 0.510 x 1 / 1.510 = 67.6%, Yes 980/1000 = 98%.

## 10-31 FIXED (ch10_12_sec7.md 59행, 그림 7.1-2 캡션)
- 이전: "앞의 세 줄은 "무엇을 재는가", 뒤의 세 줄은 "그 점수를 믿어도 되는가"를 가리킨다."
- 새: "앞 그림(그림 7.1-1)의 세 줄은 "무엇을 재는가", 이 그림의 세 줄은 "그 점수를 믿어도 되는가"를 가리킨다."
- 근거: 이 그림 7.1-2에는 Caveats 세 줄뿐이고, 바로 앞 그림 7.1-1이 Benchmarks 세 줄이다(해설 문단도 "앞 그림의 세 벤치마크가 ... 이 세 줄은").

## 10-32 NO-CHANGE
- ch10_12_sec7.md 182행 "이 장의 뒤 8절"은 이 장의 8절(종합: 설계 선택 비교, ch10_13_sec8_end.md "## 8.")을 가리키며 실제로 모델 가로 비교표가 있다. 참조 오류 아님.

## 10-33 FIXED (설명 보강, ch10_13_sec8_end.md 182행)
- 이전: "| 2 x 2 + 1이면 1,280 |"
- 새: "| 2 x 2 + 1이면 1,280(행 끝 토큰 제외, 포함한 448 정사각 예는 1,312) |"
- 근거(일: 직접 계산): 1,280 = 5 x 256 = 타일 4 x 256 + 전체 256(행 끝 토큰 제외). 1,312 = 32 x 32 + 32 + 256 = 1,024 + 32 + 256(행 끝 토큰 32개 포함, ch10_07_sec3b.md 그림 3.6-5 캡션과 같은 값). 두 수는 가정이 다른 값이라 숫자는 바꾸지 않고 표 A에 없던 설명만 한 줄 덧붙였다. 79행 표 A의 1,312는 그대로.

## 10-34 NO-CHANGE
- BLIP-2 188M 대 103-108M은 ch10_13_sec8_end.md 170행이 이미 "논문 내부의 수치 불일치"로 병기.
