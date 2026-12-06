# 논문 수치 재대조: 장 12 (12_rltoken.md)
요약: 확인 대상 44줄 / OK 30 / MISMATCH 0 / NOT FOUND 12 / AMBIGUOUS 2 / unchecked 0

(범위: `(논문` 태그 115줄 중 숫자가 있는 줄을 훑고, 본문 텍스트로 검증 가능한 헤드라인 수치와 하이퍼파라미터 44줄을 대조했다. 주 논문은 RL Token(RLT) 2604.23073(v2) 전문을 읽었다. 보조: pi*0.6 2511.14759, HIL-SERL 2410.21845, TD3 1802.09477. 이 장의 "정확한 숫자 모음"과 9절의 처리량, 성공률, 에피소드 길이 값은 교재가 논문 PDF의 벡터 그래프(Fig. 4-9)에서 직접 계산해 얻은 값이라고 밝히고 있다. 논문 본문에는 이 그래프 값이 글자로 없어서 NOT FOUND로 분류했다. 틀렸다는 뜻이 아니라 텍스트로는 확인할 수 없다는 뜻이다.)

## MISMATCH (먼저, 가장 중요)
없음. 본문 텍스트로 확인 가능한 수치 중 다른 값은 발견하지 못했다.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 분류 | 설명 | 논문(arXiv id) |
|---|---|---|---|---|---|
| 12_rltoken.md:1664 | RL token을 ResNet-10으로 바꾸면 처리량 감소 | 본문 "50% 감소", 그래프 계산은 5분 -72%, 10분 -60%, 15분 -61% | AMBIGUOUS | 논문 Q3 본문은 "replacing the RL token with a ResNet-10 encoder reduces throughput by 50%"라고 적는다. 교재도 이 불일치를 이미 지적하고 있다(그래프 계산값과 크기가 다름). 논문의 50%가 어느 시점의 값인지 본문에 없어서 어느 쪽이 맞는지 가릴 수 없다 | 2604.23073 |
| 12_rltoken.md:1588 | "평균 스텝 2배" 대 처리량 2.7배 | 본문 2배, 히스토그램 계산 약 2.8배 | AMBIGUOUS | 논문 Q2: "reducing mean steps to completion by 2x over the base policy". 교재는 Fig. 9 히스토그램으로 약 2.8배를 계산했고 "정확한 정의 확인 불가"라고 이미 단서를 달았다. 논문 본문의 2배와는 표기가 다르다 | 2604.23073 |
| 12_rltoken.md:401, 1695 | Ethernet 에피소드 길이 중앙값 | Base 228, Teleop 146, RLT 66 스텝 | NOT FOUND | 논문 본문에는 "faster than the expert teleoperation", "half of the RL episodes faster than all teleoperated demonstrations"만 있고 중앙값 숫자는 없다(Fig. 9 그래프 값) | 2604.23073 |
| 12_rltoken.md:1455, 1491, 1521, 1526, 2127-2134 | 처리량 표 (Full Screwdriver 1.7 대 14.0, Zip Tie 2.8 대 13.0, Critical Screwdriver 6.7 대 39.0, Zip Tie 16.9 대 120.0, Ethernet 147.0 대 400.0, Charger 136.0 대 600.0) | 그래프 추출값 | NOT FOUND | Fig. 4 막대 값이라 본문 텍스트에 없다. 본문 텍스트가 확정하는 것은 "critical phase가 Charger와 Ethernet에서 약 3배 빠르다"와 "최대 3배"뿐이다. 교재의 배율(2.7, 4.4)과 이 서술은 모순되지 않지만 정확한 값은 확인하지 못했다 | 2604.23073 |
| 12_rltoken.md:1491, 2127-2134 | 성공률 표 (Full Screwdriver 6.6 대 46.7, Zip Tie 26.6 대 86.7, Critical Screwdriver 20 대 65, Zip Tie 35 대 100, Ethernet 98 대 100, Charger 80 대 100) | 그래프 추출값 | NOT FOUND (부분 확인) | Fig. 5 값이라 본문에 없다. 단 본문이 글자로 적은 "20%에서 65%"(서론, Screwdriver critical)는 교재와 일치하고, "full-task에서 screwdriver +40%, zip tie +60%"도 교재의 +40.1, +60.1과 일치한다. 나머지는 확인 못 함 | 2604.23073 |
| 12_rltoken.md:1532 | 성공 1회당 시간 | 352.9초 대 42.9초, 214.3초 대 46.2초 | NOT FOUND | 그래프 값. 본문에 없음 | 2604.23073 |
| 12_rltoken.md:1550, 1569, 2133-2138 | Ethernet baselines (DAgger 100/180, HIL-SERL 0/0, PLD 40/44.6, DSRL 98/210.2, RLT 100/400.3) | 그래프 추출값 | NOT FOUND | Fig. 6 값. 본문은 HIL-SERL과 PLD가 "fail to learn effectively", DAgger와 DSRL은 성공률이 RLT와 비슷하다고만 적는다. 방향은 일치하나 숫자는 확인 못 함 | 2604.23073 |
| 12_rltoken.md:1614, 1634, 2165 | 학습 곡선 값 (RLT 5분 263.4, 10분 350.6, 15분 399.8, w/o Pass-Through 394.7, w/o Chunk 128.1, 10분 성공률 96.8 대 88.2 등) | 그래프 추출값 | NOT FOUND | Fig. 7, 8 값. 본문에서 확인한 것은 "RLT outperforms the alternative after only 5 minutes of data (total experiment time ~40 mins)", "w/o BC Regularizer가 가장 큰 단일 하락", "w/o Pass-Through는 결국 RLT 성능에 도달"로, 교재의 서술과 방향이 같다 | 2604.23073 |
| 12_rltoken.md:154 | TD3 Fig.1에서 Hopper 끝에 DDPG 추정 약 350 대 실제 약 270 | 약 350, 약 270 | NOT FOUND | 그림 눈금값. 본문 캡션은 "1 million time steps"까지만 확인된다. 눈대중 값이라 교재도 "약"으로 적었다 | 1802.09477 |

## OK 목록
- RL Token 2604.23073 (본문 확인):
  - 34: 성공 1, 그 외 0의 희소 이진 보상(III절).
  - 208: UTD 5(V절, "essential in the low-data online regime").
  - 227과 231: 15분~5시간 실제 로봇 데이터(리셋과 오버헤드 제외, VI-B).
  - 303, 639, 751, 759: 행동 14차원, 50 Hz, H=50(1초), C=10, 140차원 chunk, 실행은 앞 약 20스텝(III절 "e.g., the first 20 steps"), 50 x 14 = 700(일).
  - 361: arXiv 2604.23073, cs.LG와 cs.RO, 제출일 2026-04-24(v1 published 2026-04-24T23:57 확인; v2 날짜 4-30은 확인 못 함, 판 본문 동일이라는 교재 주장도 확인 못 함).
  - 784, 1227, 2078 부근: critic 앙상블 2개와 최솟값(부록 B), critic 2번에 actor 1번(V절), 가우시안 actor의 작은 고정 표준편차.
  - 751과 1118: stride 2 저장(V절), 초당 약 25개 샘플(부록 B).
  - 1045와 1093: 과제별 2000-10000 gradient step(부록 B), 시연 1-10시간(VI-B).
  - 1162: RL token은 손목 2 + 베이스 1 카메라 영상(VI-A).
  - 1342와 1431 부근: critical phase 평가는 과제당 50 에피소드, 과제 길이 30-120초(1500-6000 스텝), critical phase 5-20초(250-1000 스텝).
  - 1401: 400-1000 에피소드(VI-B), MLP 2층 hidden 256(zip tie, Ethernet, charger)과 3층 hidden 512(screw), 참조 행동 50% dropout, 추론에는 항상 제공(부록 B).
  - 1507: 20%에서 65%, 약 3배, full-task에서 screwdriver +40%, zip tie +60%, 초록 "up to 3x".
  - 1628: 5분 데이터에서 앞서고 전체 실험 시간 약 40분(Fig. 7 캡션).
  - 2078, 2082: "C < H" 서술(III절).
  - 2080과 1275: 사람 개입(보상 신호, 개입 교정, 전환) 필요(VII절).
  - 부록 C 관련(수치): HIL-SERL 20 에피소드 시연 초기화, 원 시스템 10 Hz 대 50 Hz, PLD 50 rollouts Cal-QL 사전학습, DSRL (1,32) 잠재 행동을 50번 반복, delta action space 50 Hz.
- pi*0.6 2511.14759: 620, 631, 643, 790(Gemma 3 4B, action expert 860M 파라미터, 50 Hz 행동 chunk; SigLIP 400M은 이 논문 본문에서 직접 확인하지 못했지만 pi0 계열 설명과 일치).
- HIL-SERL 2410.21845: 279와 283(20-30개 시연으로 demo buffer 초기화, ResNet-10 사전학습 인코더, 10 Hz 환경 갱신, 보상 분류기 정확도 95% 이상).
- TD3 1802.09477: 148(target tau = 0.005), 163, 164(delayed update d = 2, 표준편차 0.2 가우시안 노이즈를 +-0.5로 절단).

## 확인하지 못한 논문 / 접근 실패
- 접근 실패 없음. 위 4편은 모두 arXiv MCP 캐시에서 열었다.
- 그래프 전용 수치(Fig. 4-9, TD3 Fig. 1)는 텍스트로 확인할 수 없다. 교재가 PDF 벡터 그림에서 직접 계산했다고 밝힌 값이라, 이를 검증하려면 `tools/v4_ch12_figs.py` 추출 코드를 재실행하거나 그림 원본을 눈으로 대조해야 한다.
- 읽지 않은 논문: PLD, DSRL, GR-RL(2512.01801), SimpleVLA-RL(2509.09674), RL-100(2510.14830), HG-DAgger(1810.02890), DDPG(1509.02971)는 이름과 관련 연구 설명으로만 등장해 수치 대조 대상이 거의 없었다. 교재 1762, 1763의 세계 모델 그림(Fig. 3, 4)이 인용한 논문은 id가 장 안에 적혀 있지 않아 확인하지 못했다. pi*0.6 논문의 SigLIP 400M 문구는 본문 검색으로 찾지 못했다.
