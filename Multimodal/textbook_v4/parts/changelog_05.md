# changelog_05 (5장 월드 모델, Week 7 전반, v4 처음부터 다시 씀)

## 산출물
- `05_world_models.md` 약 273 KB, 1,502행. 부품: `parts/ch05_00 ... ch05_13_*.md` 14개. 조립: `tools/v4_ch05_build.py`.
- 그림 `figures/05_*`: 슬라이드 33장(p2-p34), 슬라이드 확대 24장, 논문 그림 23장, 직접 그린 도식 23장 = 추가 시각 자료 70장. 모두 800 KB 이하.
- 도구: `tools/v4_ch05_figs.py`(확대와 논문 그림), `tools/v4_ch05_diags.py`(도식), `tools/v4_ch05_build.py`(조립과 검증). `tools/render_slides.py`(수정 없이 사용)로 슬라이드 렌더.
- 검증: 이미지 참조 103개 모두 존재, 슬라이드 순서 오름차순, v2/v3/절대경로 참조 없음, `v4_audit_slides.py --thin 1500`에서 얇은 슬라이드 0, 겹쌓인 이미지 0, 설명이 짧은 추가 이미지 0 (슬라이드 그룹 평균 약 2,550자).

## 건너뛴 슬라이드
- p1(표지)만 본문에 넣지 않았다. p29는 p21의 복제이지만 강의 흐름 설명과 함께 7.1절에 넣었다. p34(다음 덱 경계)는 10절에 넣었다.

## 적용한 검토 지적 (study/multimodal/review/verify_01-05.md, 05장 항목)
1. [중] "시험 출제 확률 최고" 무태그 단정: 삭제. 시험 대비 절은 "필자의 공부용 정리이며 교수의 출제 범위 아님, 전사에 언급 없음"으로 표기. 퀴즈 범위는 확인 불가로 처리(1.1절, 시험 절, 부록 D).
2. [낮] 오차 모형 t=50 0.215, t=100 2.6 -> 0.218, 2.505로 정정(3.5절, 계산 문제).
3. [낮] "Veo가 가려졌다" 해석: 삭제, 전사 불명으로 표기(6.2절 강의 메모).
4. [낮] 3요건 중 2, 3번 위반 이유: 교수 설명이 아닌 (일, 추정)으로 구분 표기(3.1절).
5. [낮] Camera Model 귀속: 모듈 이름은 슬라이드와 PERSIST 논문 그림 1이 확인(8.2절).
6. [낮] p2 강의 계획 재배치: 1.1절. 최종 주차는 확인 불가.
7. [낮] p18 Roadmap 누락: 4.1절 추가.
8. 이전 판(v2)에서 정정된 사항 유지: p8 행 순서와 칸 대응(1.7절, p12 기준), p11이 open/closed loop 도식임, p23 Inverse Dynamics의 입력은 텍스트와 비디오, "same machinery - different interface"는 렌더 화면에 보이지 않아 슬라이드 인용 금지.

## v2 대비 새로 추가한 것
- 기초 다지기(상태/관측/행동, 생성 모델 복습과 좌표 규약, 토큰과 마스크와 자기회귀)와 도식 2개.
- 모든 슬라이드에 모든 라벨을 읽는 해설, 확대 그림 24개와 각각의 읽기. 슬라이드 p5-p7(비디오 모델 복습, HARIVO), p14, p19, p26-p28(오픈소스 저장소 화면) 해설 신설.
- 논문 읽기 결과 반영: Cosmos 3(2606.02800) 구조 전체(두 탑, 공유 attention, ViT/VAE, 3D MRoPE, 학습 단계, 크기, 손실), p32의 출처가 PERSIST(2603.03482)임, p33 링크가 UniState(2610.25414)임.
- 정정: v2는 p32의 월드를 "한 번 만들고 고정"으로 서술했으나 논문은 에이전트 중심 48^3 복셀 영역을 매 스텝 갱신하는 진화하는 상태. 교수의 "100x100x50"은 예시 값. v2의 "init from Reasoner는 추정"은 논문이 확인(두 탑이 VLM에서 초기화, generator 사전학습 중 reasoner 얼림). v2의 "World Projection은 신경망일 가능성"은 기하 연산임을 확인.
- 사례 논문 읽기: GameNGen(잡음 증강, 20 FPS, 4스텝), DIAMOND, Genie, Diffusion Forcing, CausVid, Self Forcing, Physics-IQ, VideoPhy/VideoPhy-2, PhyWorldBench, WorldScore, HARIVO(초록 수준).
- 계산 예: 쌍의 수(25/15, 360,000/180,300/4,772, 프레임 단위 마스크 240), KV cache 메모리 추정, VAE 토큰 수 8,190, 프레임당 시간 예산, 쿠션 물리 크기 비교, SAJG 장난감 계산.
- 한 장 요약 5개 표, 시험 대비(계산 12문항, 서술 6문항), 용어집, 더 읽을 거리, 부록(태그, 전사 정정, 슬라이드-절 대응, 불확실성).

## 추가 그림 목록과 출처
- 확대(슬라이드 200 dpi): p4 a b, p6, p7, p8 a b, p11 a b, p12, p16 a b, p17, p23 a b c, p25 a b c, p28, p32 a b, p33 a b c. (`05_pNN_crop_*.png`, 좌표는 `tools/v4_ch05_figs.py`의 CROPS)
- 논문 그림: Cosmos 3 그림 3, 4, 5, 6(2606.02800), PERSIST 그림 1, 5, 6, 8(2603.03482), GameNGen 그림 3, 4, 7(2408.14837), DIAMOND 그림 1, 2(2405.12399), Diffusion Forcing 그림 1, 3(2407.01392), CausVid 그림 1(2412.07772), Self Forcing 그림 2(2506.08009), Genie 그림 3(2402.15391), UniState 그림 1, 2, 3(2610.25414), Physics-IQ 그림 1, 4(2501.09038). (`05_paper_*.png`)
- 직접 그린 도식 23개(`05_diag_*.png`): fm_toy, ladder, open_closed, attn_masks, softmax_renorm, attn_cost, frame_budget, train_vs_sample, error_growth, kv_cache, memory_window, cosmos_tokens, cosmos_block, cosmos_modes, vae_tokens, physical_ai, persist_loop, unistate_math, noise_aug, action_dims, synth_loop, state_obs, ar_raster.

## 남은 불확실성
1. p2 괄호와 화살표가 뜻하는 정확한 주차 이동, p18 "the loop is the model"과 Part 5의 의미.
2. Genie 2/3, Causal Forcing, Helios는 자료를 확인하지 못해 구조를 쓰지 않았다.
3. Cosmos 3 forward dynamics가 프레임 단위 인터랙티브로 쓰일 수 있는지는 논문이 청크 단위(16액션 -> 16프레임)만 보고하여 필자의 추정으로 표기했다.
4. 그림 7(GameNGen) 등 일부 수치는 그래프에서 읽은 근사값이고, VAE의 "첫 프레임 + 4프레임당 1" 규칙은 Wan 계열 관례(논문은 시간 4배만 명시)이다.
5. 실행 파일 권한: 새 스크립트(`tools/v4_ch05_*.py`)는 shebang이 있으나 git 커밋을 하지 않아 +x 설정은 하지 않았다. 커밋 시 `git update-index --chmod=+x`가 필요하다.

## 보강 이력 (round D)
- `## 시험 대비 총정리`(A-D) 유지. 추가(part: ch05_13_summary_exam.md): `### 한 쪽 요약`(정의, 세 요건, 숫자, 모델 비교표, 한 줄 이유), `### 꼭 구분할 것`(표 4개: 이미지/비디오/월드 모델, Cosmos 3 두 탑, PERSIST vs UniState, 액션 종류와 오차 대책), `### 예상 질문과 모범 답안`(8문항, 기존 C의 뼈대 6문항과 다른 유형: 계산/추적, 비교, 그림 읽기, 한계), `### 자주 틀리는 포인트`(8항목, 기존 D에 없는 `자주 헷갈리는 점` 항목만).
- `### 직접 풀어 보기`는 기존 `B. 계산 문제`(12문항)가 같은 역할이라 추가하지 않음. Part B 그림 없음.
- 새 사실/숫자 없이 장 안의 값만 사용. 크기 273 KB -> 287 KB. 슬라이드 감사: thin 0, stacked 0, thin extra 0.
- 백업: parts/backup_round_d/05_05_world_models.md, 05_ch05_13_summary_exam.md.
