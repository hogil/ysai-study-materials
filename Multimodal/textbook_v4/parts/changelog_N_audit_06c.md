# changelog N audit 06c (ch06_06, ch06_07, ch06_08 정독 감사 + tau 샘플링 확인)

고친 곳 10개: ch06_06 2곳(종류 4 1곳, tau 과제 1곳), ch06_07 1곳(종류 3), ch06_08 7곳(종류 2 2곳, 종류 3 1곳, 종류 4 1곳, tau 과제 3곳). 백업은 parts\backup_round_n\ 에 세 파일(수정 전 원본). 세 파일 모두 처음부터 끝까지 정독했다.

## tau 과제 (SPEC_FIX 판정): FIXED (불확실성 3번 해소)
- 근거 파일(직접 열어 확인): https://raw.githubusercontent.com/hardmaru/WorldModelsExperiments/master/doomrnn/doomrnn.py, 같은 저장소 carracing/dream_env.py, carracing/rnn/rnn.py. 저장소의 .py 전체에서 temperature를 쓰는 곳은 이 세 파일뿐이다(doomrnn/train.py, model.py, env.py, README에는 없음).
- doomrnn.py DoomCoverRNNEnv._step (라인 624-641):
  - `logmix2 = np.copy(logmix)/temperature; logmix2 -= logmix2.max(); logmix2 = np.exp(logmix2); logmix2 /= logmix2.sum(axis=1)...` -> 갈래 비율의 로그를 tau로 나눈 뒤 softmax. `logmix`는 `get_mdn_coef`에서 log-softmax로 정규화된 값(라인 383)이라 이것은 p^(1/tau)를 합 1로 정규화한 것과 같다. 본문 장난감 표의 p^(1/tau) 계산과 정확히 일치.
  - 이어서 `get_pi_idx`(라인 503)로 갈래를 하나 뽑고, `rand_gaussian = randn(OUTWIDTH)*np.sqrt(temperature)`, `next_z = chosen_mean + np.exp(chosen_logstd)*rand_gaussian` -> 가우시안의 표준편차가 sqrt(tau)배(분산 tau배).
  - done은 `logrestart[0] > 0`이면 true(확률 50% 초과와 같음, 본문 4.3절 서술과 일치).
- carracing/dream_env.py(라인 88-103)와 rnn.py(라인 279-294)도 동일 식(logmix/temperature, randn*sqrt(temperature)). CarRacing 꿈 환경의 기본 온도는 0.7(dream_env.py 49행)이나 논문 Fig. 13 표기는 tau = 0.25라서 다르다. 본문에는 쓰지 않았다(이유 불명, 이번 범위 밖).
- 논문 4.3-4.5절(arXiv 1803.10122v4, arxiv 도구 search_paper_text "temperature"): 3.2절 "During sampling, we can adjust a temperature parameter tau to control model uncertainty, as done in (Ha & Eck, 2017)", 4.3절 "increasing the temperature tau parameter during the sampling process of z_{t+1}", 4.5절 "adjust the temperature parameter tau to control the amount of randomness in the M model, hence controlling the tradeoff between realism and exploitability", tau = 0.1 모드 붕괴, Table 2, 부록 A.5 tau = 1.15. 논문 어디에도 tau를 넣는 식은 없다. 즉 본문의 "수식 없음"은 맞고, 식은 코드로만 확인된다.
- 코드와 논문의 불일치: 코드 기본값 `TEMPERATURE = 1.25`(doomrnn.py 24행) vs 논문 tau = 1.15. 이유는 코드, 논문 어디에도 없어 확인 불가로 본문에 적음(숫자 1.25는 코드의 값이며 새 주장이 아니라 관찰).
- 고친 곳:
  1. ch06_06 4.5절 "tau는 어떻게 들어가는가" 단락. 이전: `논문 본문에는 구체적인 수식이 없고 "tau로 모델의 불확실성을 조절한다"고만 적혀 있다(확인 불가). 아래 장난감 수치로 효과를 보자 (일: 직접 계산).` -> 새: 논문에 수식이 없다는 것은 그대로 두고, 공개 코드에서 확인한 두 가지(갈래 선택 softmax(logmix/tau), 갈래 안 잡음 sqrt(tau)배, 분산 tau배), CarRacing 코드도 같은 식, 코드 기본 온도 1.25 대 논문 1.15(이유 확인 불가), 장난감은 (1)만 다룸. `(일: 직접 확인)` 출처 표기.
  2. ch06_08 남은 불확실성 3번 -> `(해소됨)` 형식으로 정리(위 사실 요약, 4.5절 참조, 1.25 대 1.15의 이유는 확인 불가).
  3. ch06_08 부록 "이전 판(v2)의 검토 지적" 4번 항목 끝에 "이후 저자 공개 코드로 세부를 확인했다(아래 5절 3번)" 덧붙임(정정 절이라 원문은 보존).
  4. ch06_08 "더 읽을 거리"의 "이 장에서 직접 읽은 자료"에 hardmaru/WorldModelsExperiments 한 줄 추가.
- 그대로 둔 것(사실과 어긋나지 않음): 본문 장난감 표(p^(1/tau), 계산 검산: 0.1^10/(0.1^10+0.9^10) = 2.9e-10, tau 0.5 1.2%, 1.15 12.9%, 1.3 15.6%, 2.0 25.0%), 교수 발언, ch06_06 "기초 5" 설명. 코드와 모순되는 문장은 없다.
- 다른 파일에 남은 낡은 문장(내 범위 밖, 수정 안 함, 해당 묶음 담당 또는 메인이 반영): ch06_00_intro_basics.md 124행 끝 "논문이 정확히 어떤 식으로 tau를 넣었는지는 ... 공개 구현의 세부는 확인하지 못했다(확인 불가)" 문장은 이제 코드로 확인 가능하다(softmax(logmix/tau) + 표준편차 sqrt(tau)). 이 문장은 그대로 두면 ch06_06/08과 어긋난다.  ch06_03_sec2_vmc_b.md 20행 표 "480 + tau -> z'"는 문제 없음.

## ch06_06_sec4_dream_b.md
- (종류 4, 자기모순) 4.4절 "오른쪽 꿈 화면 읽기": `p21, p24의 꿈 화면과 달리 불덩이로 보이는 노란 점이 없다` -> `p21의 꿈 화면과 달리 ...`. 같은 장 4.6절(p24)이 "불덩이가 보이지 않고", "불덩이는 없다"고 쓰고, 열어 본 figures\06_p24.png에도 불덩이가 없다. p24를 "달리"의 비교 대상에서 뺐다.
- tau 과제 1건(위 참조).
- 의심만 기록, 안 고침: 4.4절 장난감 도식 숫자(4.8, -3.1 등)는 그림으로만 확인 가능해 검증 안 함. 4.6절 Fig. 28/29 읽기 숫자(그림 눈금 읽기)는 이전 라운드 확인분이라 그대로.

## ch06_07_sec5_6.md
- (종류 3, 잘못된 참조) 5.2절 해마 재생 단락: `12장의 기초 4에서 이 buffer를 자세히 다룬다` -> `기초 3`. ch12_03_basics_c.md의 제목이 "기초 3. on-policy와 off-policy, replay buffer ..."이다(ch12_01에서 기초 4는 모방 학습 이후 항목을 가리킴).
- 확인한 참조(맞음): "앞에서 본 NLL 예 ... 4.73"(ch06_03 48행에 4.73), "기초 2의 손계산 0.81, 0, 0"(ch06_00 57행 0.81), 6.5절 5, 7, 8, 12장 연결 문장. 6.4절 H = 3 계산(1 + 0 + 1.62 + 3.645 = 6.265, 3 step 합 2.62)은 맞다.
- 남긴 의심: 없음.

## ch06_08_summary_exam_end.md
- (종류 2, 개정 이력) 시험 대비 안내: `...은 이번에 추가한 블록이고 ... 마지막에 추가한 연습이다` -> `요약 블록이고 ... 마지막의 연습이다`.
- (종류 2, 개정 이력) 연습 1: `(2.2절의 기존 06_paper_ha_fig5_vae.png는 윗글자가 잘려 본문에 쓰지 않았다)` 괄호 삭제(옛 그림 파일 이야기, 독자와 무관). easy_check의 백틱 FAIL은 이 의도한 삭제.
- (종류 3, 개수 어긋남) 체크리스트: `cheating의 원인 세 가지` -> `네 가지`. ch06_06 4.4절이 원인을 "네 가지로 정리한다"며 4개를 나열한다.
- (종류 4, 자기모순) 더 읽을 거리: `worldmodels.github.io (교수가 시연한 것, 직접 접속은 하지 않았다)` -> `(교수가 시연한 것. 화면을 직접 조작하지는 않았고 데모의 공개 소스 일부만 확인했다)`. ch06_02 2.3절이 데모 소스(start_demo.js, vae_demo.js)를 확인해 슬라이더 15개를 정정했으므로 "접속하지 않았다"와 어긋났다.
- tau 과제 3건(위 참조).
- 그대로 둔 것: "이전 판(v2)의 검토 지적과 이번 판의 처리"(부록 4)는 독립된 정정 절이라 유지. 용어집, 시험 정리의 숫자(867, 4,771,782 비중 0.018%, 5,016배, 384배, 12분의 1, 43.4%, 계산 문제 1-9, 연습 2의 31/14/6/2, 연습 3의 99/1,443/867)를 모두 다시 계산해 맞음을 확인했다. 표 1의 91.13%/8.85%도 맞다(4,348,547/4,771,782 = 91.13%, 422,368/4,771,782 = 8.85%).
- 남긴 의심: 없음. (불확실성 1, 5, 6, 7번은 이전과 같이 유지.)

## easy_check 결과 (--dedupe, 백업 대 수정본)
- ch06_06: FAIL. 이유는 의도한 추가뿐: 숫자 1.25 추가, 백틱 4개 추가(`TEMPERATURE = 1.25`, `carracing/dream_env.py`, `doomrnn/doomrnn.py`, `logmix`), 태그 `(일` 1개 추가(`(일: 직접 확인)`). 잃은 값 없음, 그림/제목 동일.
- ch06_07: PASS.
- ch06_08: FAIL. 이유는 의도한 변경뿐: 숫자 1.25 추가, 백틱 `06_paper_ha_fig5_vae.png` 의도한 삭제와 `doomrnn/doomrnn.py` 추가, 태그 `확인 불가` 1개 추가(1.25 대 1.15 이유). 잃은 숫자 없음, 그림/제목 동일.
- 카드 csv 영향: 확인하지 않았다. "tau 수식 확인 불가"류 카드가 cards\*.csv에 있으면 메인이 점검하면 좋다.
