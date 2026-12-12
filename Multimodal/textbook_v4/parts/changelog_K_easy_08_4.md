# changelog_K_easy_08_4 (easy-ch08-4, round K)

Backups: parts\backup_round_k\ (ch08_10 .. ch08_14). Check: v4_easy_check.py --dedupe PASS for all five.

| file | ratio (chars) | rewritten paragraphs | notes |
|---|---|---|---|
| ch08_10_rl_deploy.md | 1.060 | 14 | scenes added: cooking video, navigation + steering, dashboard driving, posture change (PPO), exam (zero-shot), whisper game (error chain); eq (4)-(7) get one-line meaning + symbol lists; PPO duplicate summary merged, chain list made numbered |
| ch08_11_sim_env.md | 1.043 | 12 | scenes: model garden, bag of boxes (a=F/m), tilted photo desk, piece stuck in desk; eq (2),(3) get meaning line + symbol list; gravity calc as steps with "여기서 한 일"; p31/p32 crop paragraphs merged (raw-image + texture, before/after + orange line) |
| ch08_12_reward.md | 1.046 | 8 | scenes: reward = score, photo-placement game, cup-holding penalty, drawing exam; eq (8),(9) symbol lists; crop paragraph de-duplicated (observation o explained once) |
| ch08_13_results_end.md | 0.985 | 11 | scenes: factory inspection, sports match, error notebook, cooking demo; duplicate "(10개 중 7.0개)" and the two Fig. 4 montage paragraphs merged; p36 professor quote kept once |
| ch08_14_qa_synthesis.md | 1.041 | 4 | Q1 map-app scene (with limit of analogy), open-problem scene, comparison diagram split into two bullets; tables untouched |

## Left unchanged
- Tables, "자주 헷갈리는 점", "스스로 점검", all figure lines, equations, numbers, 🎓 note: spec says do not change.
- ch08_13 Fig. 4 numeric paragraph (task-by-task rates): numbers must stay verbatim.
- ch08_14 Q2 and Q3: transcript-damaged passages, only light wording.

## Suspected errors (wording left as is)
- ch08_11: "시뮬레이터에서 물체를 움직이는 힘은 질량에 반비례" (force is not inversely proportional to mass; acceleration is for a given force).
- ch08_11: the 3rd calc step "(0, sin15 - sin15 cos15 - (1-cos15) sin15, ...)" for the rotated normal looks garbled.
- ch08_13: "PhysWorld가 모든 과제에서 최고이거나(숟가락 과제는 RIGVid와 동률) 최고다" is redundant; "두 방법 모두 설계가 완전히 같지 않아" says two although three baselines were listed.
- ch08_13: Fig. 6 sentence "실패 18% 안에서는 약 39%" in ch08_10 and "추적 5%에서 0%" depend on figure values not checkable here.
- ch08_10: "36여 차원" and the 7+7+1+7+7+7=36 sum excludes d_pre (text itself notes this).
