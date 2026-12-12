# changelog L dedupe, chapter 02 group 1

Backups of the pre-dedupe (round K) state: `parts\backup_round_l\<file>`. Originals for the ratio: `parts\backup_round_k\<file>`.
All four files PASS `tools\v4_easy_check.py <backup_round_k> <file> --dedupe`.

| file | round K original | before dedupe | after | after / original |
|---|---|---|---|---|
| ch02_00_intro_basics_a.md | 10726 | 13058 | 11626 | 1.084 |
| ch02_01_basics_b.md | 6209 | 8112 | 6804 | 1.096 |
| ch02_02_sec1_problem.md | 15796 | 18464 | 16699 | 1.057 |
| ch02_04_sec3_fm.md | 26566 | 32406 | 29211 | 1.100 (29211 <= 29222) |

## ch02_00_intro_basics_a.md
- Deleted boxes whose content the body says: 🌱 (chapter guide, "안내판"), 🌱 (기초 다지기 "수영장"; the 수영장 sentence was moved into the body paragraph), 🧒 (Midpoint, body already gives the same steps and the 0.53 vs 0.47 numbers).
- Merged "쉽게 말하면 질문 두 가지" into the 다루는 내용 bullet; removed the "줄여 말하면" recap in 읽고 나면; merged the reading-order advice with its reason.
- Removed end-of-paragraph recaps: 분포/샘플 "한마디로 줄이면", marginal "말로 줄이면" and "쉬운 말로는 첫째가...", 속도장 "줄여 말하면", flow "말을 정리해 두자", ODE "풀어 말하면", Euler "먼저 읽는 법을 말하면 ... 숫자로 확인한다" and "숫자로 보인다", Midpoint "두 배가 되면 네 분의 일", 그림 (a)(b)(c) "세 단계" recap, 로그 눈금 sentence shortened, 상수 속도 "비례 상수가 속도" recap.

## ch02_01_basics_b.md
- Deleted boxes: 🌱 (잉크 비유 intro; the intro sentence after it was reworded), 🧒 (3.2 평균 2, body says it), 🧒 (4.3 노이즈 = score, body says it). `1/σ` was kept by adding it to the 4.3 body sentence.
- Removed duplicate "이 식이 하려는 말" sentences next to 🔤 boxes (3.2, 4.1; folded into one short clause), "결론부터 말하면" repeats (3.2, 4.3), "이제 단계별로", "정리하면" (3.3), "말로 옮기면" (4.2), "줄여 말하면" (4.4), the second explanation of the 경사 하강 result, the 데이터/노이즈 비중 restatement after the 4.1 example, the extra sound analogy sentence for abar_t.
- Shortened the radio/mountain-road/recording analogies to one sentence each.

## ch02_02_sec1_problem.md
- Deleted boxes: 🌱 (절 intro, body gives the same three-step story), 🧒 x3 (NF vs FM cost, Φ 번역기, 네 칸 마르코프; each repeated the body just above), 🔤 x1 (p7 `X_t`/`Φ_{t+h|t}`; body 식을 읽는 법 says the same). The p5 🔤 box was kept because `grad_x log p(x)` and `s_θ(x)` only appear there as separate tokens.
- Removed repeated "쉽게 말해/요약하면/정리하면" closers: 제목·목차 슬라이드, 표 읽는 법 (exam hint appeared twice), p4 원본 그림 caption, 노이즈 수준 계단, p5 숫자 예 and 파이프라인 recap, Langevin 숫자 예, p6 Φ 요약, 등고선 recap, p7 걸음 수, p8 곧은 경로 (두 곳).
- Merged the two paragraphs describing the repeated ODE figure (kept the numbers and the p4 link).

## ch02_04_sec3_fm.md
- Deleted boxes: 🌱 x4 (절 intro, 3.1, 3.6, 3.8) with the 시험/해설지 analogy moved into the one body sentence that referenced it; 🧒 x3 (3.2 coupling, 3.4 사후확률 가중, 3.6 세 항); 🔤 x3 (3.1 코드 기호, 3.3 `u_t(x|x_1)`, 3.4 `E_{X_1}`). Backtick values that lived only in those boxes (`dx_t = x_1 - x_0`, `(x_1 - x)/(1 - t)`, `E_{X_1}`, `p_{t|1}`, `ψ_t(X_0|x_1)`) were moved into the neighbouring body sentence.
- Merged repeated descriptions: conditional-flow diagram (left/right panel), p17 crop (세 줄 설명 once), p19 크롭 a, p21 크로스 페이드 recap, "여섯 단계를 알아 두면", "숫자 예 후 정답 부족 벌점", the 요점 sentence before the 두 타겟 사후확률 계산, the 사후확률 가중 repeat after the 계산, CFM 손실값 0 not bug sentence (kept in 핵심 정리).
- Left as-is: all 🎓 notes, source tags, tables, code blocks, formulas, 자기 점검 Q&A. The (강의 27:18) tag appears twice in the 3.7 text and was kept in both places.
