# 논문 수치 재대조: 장 08
요약: 확인 대상 36줄 / OK 30 / MISMATCH 0 / NOT FOUND 3 / AMBIGUOUS 2 / unchecked 1
(대상 논문은 UniPi 2302.00111 v3와 PhysWorld 2511.07416 v1이다. 둘 다 arXiv HTML 전문을 읽었다. 이 장에는 `(논문` 줄이 130개 있으나 절 번호, 그림 번호, 정성 서술만 든 줄은 제외했다. 같은 줄 안의 다른 문장에 든 논문 수치도 포함했다.)

## MISMATCH (먼저, 가장 중요)
없음. 다만 아래 AMBIGUOUS의 1048줄은 해석이 틀렸을 가능성이 높다.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) | 판정 |
|---|---|---|---|---|---|---|
| 08_physical_ai.md:1048 | 재구성: 가려진 곳을 상상으로 채우므로 틀릴 수 있다(논문이 보고한 실패의 7%) | 실패의 7% | 논문은 "Our method introduces 7% reconstruction errors"라고 쓴다. 교재 1268줄이 옮긴 Fig. 6(성공 82 + 파지 3 + 동역학 8 + 재구성 7 = 100%)을 보면 7%는 전체 시도 중 재구성 실패 비율이다. 실패(18%) 중 7%가 아니다. 실패 18% 안에서는 약 39%에 해당한다 | Sec IV-C, Fig. 6 | 2511.07416 | AMBIGUOUS (표현 수정 권장: "전체 시도의 7%") |
| 08_physical_ai.md:305 | 시뮬레이션 학습 데이터는 두 환경에서 각각 스크립트 에이전트가 만든 20만 개 영상 | 두 환경 각각 20만 | 조합적 계획 환경에서는 "200k example videos" 확인(Sec 4.1, App. A). 멀티태스크(CLIPort) 환경의 영상 수는 이 검색에서 20만으로 확인하지 못했다(CLIPort 학습 영상은 별도 "20만" 기술을 찾지 못함) | Sec 4.1 | 2302.00111 | AMBIGUOUS (조합적 환경만 확인) |
| 08_physical_ai.md:1264 | 과제별 성공률 PhysWorld/RIGVid/Gen2Act/AVDC (칠판 닦기 100/90/80/40 등) | 10과제 x 4방법 값 | 텍스트에는 평균 82%(2위 67%)와 "10 real-world manipulation tasks, each with 10 rollouts"만 있고 과제별 값은 Fig. 4 막대 그래프 속에만 있다. 교재도 "픽셀로 측정"이라 밝혔다 | Fig. 4 | 2511.07416 | NOT FOUND (그림 속 값, 텍스트 검색 불가) |
| 08_physical_ai.md:1032 | Fig. 7: Residual RL은 수백 iteration 안에 object tracking reward 약 20~25, from scratch는 500 step 후에도 0 근처 | 20-25, 최대 30, 500 step | 텍스트는 "Residual RL converges within a few hundred iterations and obtains higher object tracking rewards under the same budget"까지만 말한다. 20-25, 30, 500 같은 값은 그림 이미지에만 있다 | Fig. 7 | 2511.07416 | NOT FOUND (그림 속 값) |
| 08_physical_ai.md:1012 | 정책 입력이 36여 차원의 작은 벡터 | 36차원 | 본문에서 36차원 상태 벡터 서술을 찾지 못했다("36"은 참고문헌 번호와 Table I의 Tesseract 36%뿐) | Sec III (RL 정책) | 2511.07416 | NOT FOUND (교재 1012줄, 무태그 서술이 `(논문` 줄에 섞임) |
| 08_physical_ai.md:798 | 걷기를 72분 만에 학습 | 72분 | 이 줄은 슬라이드 p24가 인용한 Ha 등 논문(Learning to Walk in the Real World)이며, 교재가 "논문 확인 필요, 확인 불가"로 밝혀 둔 줄이다. 이 작업의 대상 논문(UniPi, PhysWorld) 밖이라 읽지 않았다 | - | (미확인) | unchecked |

## OK 목록
- 162, 664 UniPi 한계: 고해상도 영상 하나에 약 1분, distillation으로 초기 실험에서 16배 가속, 완전 관측 환경(Sec 6 Limitations). 2302.00111
- 298, 307 시뮬레이션 영상 해상도 48x64, 첫 모델 10프레임(App. "10x48x64 videos, skipping every 8 frames"). 2302.00111
- 288, 327, 531, 544 Table 2: 첫 프레임 조건 No/No/No 13.2/12.4, +frame 52.4/34.7, +consistency 53.2/39.4, +temporal hierarchy 59.1/53.2. 2302.00111
- 301 Video U-Net 1.7B, 잔차 블록 3, 기본 채널 512, 채널 배수 [1,2,4], attention 해상도 [6,12,24], head 차원 64, 조건 임베딩 1024, log SNR 범위 [-20, 20](App. 학습 세부). 2302.00111
- 303 학습 200만 step, 배치 2048, lr 1e-4, 1만 step warm-up, 256 TPU-v4(App.). 2302.00111
- 329 실세계 미세조정 시간 SR 모델 16x40x24(1.7B), 32x40x24(1.7B), 32x80x48(1.4B), 32x320x192(1.2B). 2302.00111
- 376 행동 주석이 있는 생성 영상 2만 개로 역동역학 학습, 7차원 제어를 이미지 관측에서 예측. 2302.00111
- 404 행동 공간 6 관절 값 + 이산 접촉 행동, PyBullet 제어기, 2초 timeout. 2302.00111
- 445, 511 Table 1: UniPi 59.1 ± 2.5 / 53.2 ± 2.0 / 60.1 ± 3.9 / 46.1 ± 3.0, 베이스라인 열별 최고 19.4(State+BC) / 12.8(Image+TT) / 13.2(Image+TT) / 9.6(Diffuser). ± 정의가 표 캡션에 없다는 교재 지적도 맞다. 2302.00111
- 459 Transformer BC: attention 4층 x 8헤드, 은닉 512, 약 10M 모델, 컨텍스트 4, 4프레임 간격, 이미지 특징 3x3 합성곱 4층 + T5. 2302.00111
- 594 사전학습 영상-텍스트 1,400만 쌍, 이미지-텍스트 6,000만 쌍, LAION-400M, Bridge 7.2k 쌍, 학습 80%/테스트 20%. 2302.00111
- 600 Table 4: No pretrain CLIP 24.43 ± 0.04, FID 17.75 ± 0.56, FVD 288.02 ± 10.45, 성공 72.6% / Pretrain 24.54 ± 0.03, 14.54 ± 0.57, 264.66 ± 13.64, 77.1%. CLIP은 "marginally better". 2302.00111
- 636, 640, 644 CLIPort 멀티태스크 10개 학습 과제 기준, Table 3: UniPi 51.6 ± 3.6, 75.5 ± 3.1, 45.7 ± 3.7, 베이스라인 최고 Diffuser 10.5 등. 2302.00111
- 986 Table II: 책 꽂기 embodiment 30% vs object-centric 90%, 신발 상자 10% vs 80%. 2511.07416
- 1226-1238 Table I(usable ratio): Veo3 70%, Tesseract 36%, CogVideoX1.5-5B 4%, Cosmos-2B 2%, 모델당 과제별 10개 생성. 2511.07416
- 1244, 1307 Tesseract(로봇 데이터 미세조정)가 일반 생성기보다 나은 경향, Veo3 70% usable, 평균 성공 82%(2위 67%). 2511.07416
- 1268, 1615 Fig. 6 본문 서술: 파지 실패 18%에서 3%, 추적 실패 5%에서 0%, 재구성 오류 7%. (동역학 10%/8%는 그림 속 값이라 텍스트로 확인 못 했으나 합이 100%라 모순 없음.) 2511.07416
- 1484 실제 로봇 10과제 x 10회 시도, 평균 82%. 2511.07416

## 확인하지 못한 논문 / 접근 실패
- 접근 실패 없음. Ha 등(Learning to Walk) 논문은 대상 밖이라 열지 않았다(798줄).
- 그림 속 막대 값(Fig. 4 과제별 성공률, Fig. 7 reward 곡선)은 텍스트로 검색되지 않아 NOT FOUND로 분류했다. 원본 그림 이미지를 직접 보면 확인 가능하다.
