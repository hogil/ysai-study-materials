# Changelog 02 (textbook v4, chapter 02 Flow Matching / Rectified Flow, Week 3)

## 무엇이 새로운가 (v2 대비; v3 장은 없음)

- v2(`study/multimodal/textbook_v2/02_flowmatching.md`, 72 KB)를 출발점으로 전체를 v4 스타일로 새로 씀: 총 336 KB. 앞부분은 짧은 목표 절(4개 항목)과 기초 다지기(분포/샘플/marginal, 속도/ODE/Euler/Midpoint/NFE, 회귀 MSE와 조건부 평균, 확산 요약)로 구성, 태그표/전사 정정/대응표/불확실성은 장 끝 부록으로 이동.
- 슬라이드 57쪽 중 52쪽을 모두 이미지로 삽입하고 슬라이드당 1500자 이상 풀이(`v4_audit_slides.py --thin 1500`: 얇은 슬라이드 0, 연속 이미지 0, 설명 부족 추가 이미지 0, 평균 약 2,070자).
- 새로 넣은 내용: 모든 식의 단계별 유도(조건부 속도, 베이즈 사후 평균, marginalization trick의 연속 방정식 증명, CFM=FM+상수 증명, 가우시안 경로와 속도/노이즈/score의 아핀 관계, CFG 유도, Theorem 3.5의 Jensen 증명, 곡률의 O(1/K) 보장 설명, IVD = Euler 1스텝 오차); 1차원/2차원 손계산 예(CFM 손실 4.5 = 4 + 0.5, 두 타겟 사후 평균 표, 연속 방정식의 수치 검증, 4점 reflow 비용 5.657 -> 4.0); 이상적 속도장을 쓴 1차원 rectified flow/reflow 시뮬레이션; 확산(DDPM)과의 비교 절(4절); 논문 직접 확인(Lipman 2210.02747, Liu 2209.03003, Kim 2510.25229, FLUX.1 Kontext 2506.15742, Flow Matching Guide 2412.06264)에 근거한 수치와 정정.

## 건너뛴 슬라이드

p1(제목), p2와 p31(목차), p23(구분 제목), p57(참고문헌, 12절/더 읽을 거리에서 목록으로 소개). 나머지 52쪽은 모두 삽입.

## 적용한 리뷰 수정 (study/multimodal/review/verify_01-05.md, 02 항목)

- [중] 재배선(rewiring) 인용을 38:09 교수 발언으로 귀속한 오류 -> 슬라이드 p39-p40의 용어로 정정, 38:09 구간의 실제 내용(코스트 감소)만 서술
- [중] "RK-45 = 45 NFE" 근거 없음 -> RK45는 SciPy 적응형 5(4)차 Runge-Kutta solver 이름이며 CIFAR-10 NFE 104-127(논문), LSUN NFE는 확인 불가로 명시
- [중] 53:37-54:36 교수의 자기정정 누락 -> 6.3절과 자주 헷갈리는 점에 반영, 안전한 표현 제시, 세부는 전사 훼손으로 확인 불가
- [낮] "수천 번 호출" 무태그 추정 삭제(강의는 50번만 언급), 26:11 인용은 과한 대괄호 복원 없이 의미 요약으로만 사용
- [낮] p49/p50 귀속 정정(p49는 재구성 실험, p50이 KL 그래프), p41(d)에서 transport cost는 급감이 아니라 완만한 감소, "ε" 등 무태그 서술 태그
- [낮] 누락이던 Q&A(조건 여러 개/같은 결과, 조건 쌍 준비 방법)를 5.8절에 추가

## 추가 그림 목록

슬라이드 이미지 52개, 추가 시각자료 합계 78개(크롭 28, 슬라이드 내 원본 이미지 18, 논문 그림 7, 직접 그린 도식 25).

- 크롭(200 dpi, 좌표는 `tools/v4_ch02_figs.py`의 SLIDE 표): 02_p11_crop_a.png, 02_p11_crop_b.png, 02_p12_crop_a.png, 02_p13_crop_a.png, 02_p14_crop_a.png, 02_p15_crop_a.png, 02_p15_crop_b.png, 02_p17_crop_a.png, 02_p19_crop_a.png, 02_p20_crop_a.png, 02_p20_crop_b.png, 02_p26_crop_a.png, 02_p28_crop_a.png, 02_p29_crop_a.png, 02_p34_crop_a.png, 02_p36_crop_a.png, 02_p40_crop_a.png, 02_p40_crop_b.png, 02_p41_crop_a.png, 02_p42_crop_a.png, 02_p42_crop_b.png, 02_p48_crop_a.png, 02_p48_crop_b.png, 02_p52_crop_a.png, 02_p53_crop_a.png, 02_p54_crop_a.png, 02_p54_crop_b.png, 02_p56_crop_a.png
- 슬라이드 PDF에서 무손실 추출한 원본 이미지(`tools/v4_ch02_raw.py`): 02_raw04_1.png, 02_raw05_1.png, 02_raw21_1.png, 02_raw22_1.png, 02_raw32_1.png, 02_raw34_1.png, 02_raw35_1.png, 02_raw39_1.png, 02_raw41_1.png, 02_raw43_1.png, 02_raw47_1.png, 02_raw49_1.png, 02_raw50_1.png, 02_raw51_1.png, 02_raw51_2.png, 02_raw52_1.png, 02_raw55_1.png, 02_raw56_1.png
- 논문 그림(PDF 페이지의 영역 크롭, `tools/v4_ch02_figs.py`의 PAPER 표): 02_paper_lipman_fig7_solvers.png, 02_paper_lipman_fig2_paths.png, 02_paper_lipman_fig4_checker.png, 02_paper_lipman_fig6_samplepaths.png, 02_paper_conic_fig2_recon.png, 02_paper_conic_fig5_schedule.png, 02_paper_conic_fig1_problem.png (Lipman 2022 Fig. 2, 4, 6, 7; Kim 2025 Fig. 1, 2, 5)
- 직접 그린 도식(`tools/v4_ch02_diags_a.py`, `_b.py`, `_c.py`, 공통 `v4_ch02_lib.py`): 02_diag_dist_sampling.png, 02_diag_marginal_table.png, 02_diag_flow_velocity.png, 02_diag_ode_euler.png, 02_diag_normflow_vs_fm.png, 02_diag_prob_path.png, 02_diag_continuity.png, 02_diag_sampling_loop.png, 02_diag_cfm_pipeline.png, 02_diag_cond_flow.png, 02_diag_cfm_1d_numbers.png, 02_diag_cfm_2d_numbers.png, 02_diag_gaussian_paths.png, 02_diag_ddpm_vs_fm.png, 02_diag_cfg_vectors.png, 02_diag_sim1d_reflow.png, 02_diag_reflow_cycle.png, 02_diag_cost_triangle.png, 02_diag_sim1d_marginal.png, 02_diag_kontext_tokens.png, 02_diag_drift_toy.png, 02_diag_conic_slerp.png, 02_diag_conic_pairs.png, 02_diag_straight_ivd.png, 02_diag_concept_map.png
- 생성했지만 본문에서 참조하지 않는 파일(슬라이드 전체를 배경으로 한 1920x1080 원본, 제목/목차 슬라이드 렌더 등, 삭제하지 않음): 43개

## 남은 불확실성

- p6 코기 사진 "x"의 의도, p21 영상의 구체적 내용, p52-p53 `Z_{0,K}`의 K의 뜻: 확인 불가(추정만)
- 교수의 53:37-54:36 정정과 일부 구간(26:53 이후, 41:00-43:45, 1:00:37 전후)의 구체적 내용: 전사 훼손으로 확인 불가
- p41(d), p50, p55 그래프의 정확한 눈금값: 그래프에서 읽은 근사
- 6-7절 1차원 시뮬레이션과 9절 "복사본의 복사본" 토이는 이상적 커널 속도장/유추 실험이며 신경망 학습 결과가 아님
- Kim 2025의 결과는 이미지 데이터(CIFAR-10, ImageNet 64, LSUN)에 한정: 비디오/대형 text-to-image에 대한 효과는 확인 불가
- Albergo & Vanden-Eijnden(2209.15571)과 슬라이드 p30/p27 인용 논문들은 직접 읽지 않음(인용 표기만 확인)

## 보강 이력 (round D)
- `## 시험 대비 총정리`(교수가 강조한 점 / 외워야 할 식 / 서술형 연습 문제 10문항 / 계산 문제 8문항 / O/X 10문항) 유지. 추가(part: ch02_14_exam_glossary_appendix.md): `### 한 쪽 요약`, `### 꼭 구분할 것`(표 4개: flow/conditional 용어, 방법 비교, reflow/증류, 곡률/IVD/FID 지표), `### 예상 질문과 모범 답안`(5문항: 계산/추적, 표 읽기, 한계; 기존 서술형 10문항과 겹치지 않게 보충), `### 자주 틀리는 포인트`(12항목, 본문 `자주 헷갈리는 점` 상자에서 기존 O/X와 겹치지 않는 것).
- `### 직접 풀어 보기`는 기존 `계산 문제 (정답 포함)`(8문항)이 같은 역할이라 추가하지 않음. Part B 그림 없음.
- 새 사실/숫자 없이 장 안의 값만 사용(Q1의 Euler 4스텝 중간값과 Q5의 `S`, IVD는 장 안의 값에서 다시 계산). 크기 336 KB -> 349 KB. 슬라이드 감사: thin 0, stacked 0, thin extra 0.
- 백업: parts/backup_round_d/02_02_flowmatching.md, 02_ch02_14_exam_glossary_appendix.md.
