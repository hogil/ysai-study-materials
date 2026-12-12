# changelog K easy ch04 group 3 (ch04_06, ch04_07, ch04_08)

Method: backups in backup_round_k/, paragraph-level rewrite in place (일상 비유 + 쉬운 말 풀이를 원문 문장에 합침, 상자 신설 없음). Check: v4_easy_check.py --dedupe PASS for all three. Ratio = new/original characters (CRLF 유지).

## ch04_06_sec3_task_data.md
- ratio 1.033 (16087 -> 16625 chars), rewritten paragraphs: 20
- rewritten: p17 한 문장 요약, raymap 6->3채널 불릿/그림 설명/배치 도식, 학습 토큰 3번 항목, RoPE/위치 보간 풀이, 토큰 배치 도식, L2 손실 정의와 손계산, 깊이 스케일/중앙값/log 매핑, 데이터 중심 조화, sparse가 RGB 불가인 이유, 합성 데이터 도식/수/100% 합성/학습 설정, p19 세 줄 파이프라인/2x2/원본 래스터.
- unchanged (이유: 이미 평이하거나 인용 나열): 슬라이드 설명 문단(p17, p18, p19), "Dense 과제를 3채널" 도입, 단일값/세값 불릿, "왜 합성 데이터인가", dense/sparse 요약 도식 문단, 표·🎓·스스로 점검, Fig. 1 캡션 문단, 2x2 재작도 문단.
- suspected: (1) 원문 "7,500 x 6종 라벨이 한 영상에서 나오므로"는 곱셈 표기가 무의미해 "영상 7,500개마다 6종 라벨이 한꺼번에 나오므로"로만 풀어 씀(수치는 그대로). (2) 논문 Fig. 5 설명 중 색 인코딩과 "Rothko"의 뜻은 원문 추정 표기를 유지.

## ch04_07_sec3_results.md
- ratio 1.015 (15671 vs 15432 chars), rewritten paragraphs: 13
- rewritten: 레이더 차트 읽기, Table 1 도입, 정직한 읽기, Fig. 2 캡션, 산점도 읽기, 비교 주의, Fig. 3, Fig. 6, p21 표 읽기, 주장/혼입 요인, p22 그래프 읽기, 층 이전 도식, 실험 논리와 한계.
- unchanged: 표 전부, 🎓, 스스로 점검, 슬라이드 설명 문단, Fig. 7/8 캡션(이미 항목별로 평이), "산수로 읽기"(계산 나열), 도식 막대 문단, "이전 판본이 10/20/40층" 문단, 원본 래스터 문단.
- suspected errors (문구 유지): (1) "오른쪽 세 비교 모델은 90배~490배 많은 프레임"이지만 바로 뒤 계산은 163배, 70배, 488배(범위가 70~488이어야 맞음). (2) "이전 비율은 층수/40"의 "이전"은 "가져온"의 오기로 보임. (3) "8천 개 영상"은 7.5K(7,500) 또는 8.08K의 어림값. (4) 3.6 표 일부 정규화/Genmo 3D 키포인트 매칭은 원문 확인 불가 표기에 의존.

## ch04_08_sec3_joint_gen.md
- ratio 1.024 (9429 vs 9205 chars), rewritten paragraphs: 10
- rewritten: 표 읽는 법(Specialist/Generalist), 변화율 도식, 두 가지 악화 요인, gradient conflict 도입, 시사점, p24 (a)/(b) 읽기, 정성 근거 불릿, 키포인트-동물 추정 불릿.
- unchanged: "~의 뜻" 문단, 교훈 문단, 장난감 기울기 문단(계산 나열), 🎓, 표, "자주 헷갈리는 점" 상자, 스스로 점검, Fig. 10 캡션, 정량 근거/사전학습 불릿.
- suspected: 장난감 기울기 예의 "합의 길이 1.97 / 0.95"는 원문 값 그대로 유지(재계산 안 함).
