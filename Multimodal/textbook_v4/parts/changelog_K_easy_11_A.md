# changelog K easy 11 A (ch11 basics files; backups in backup_round_k/)

Method: paragraph-level rewrite (everyday scene first, conclusion before equation, symbol glosses, merged duplicate figure-reading text). Check: v4_easy_check.py --dedupe PASS for all six. Ratios are character counts (new/original).

| file | ratio | paragraphs rewritten |
|---|---|---|
| ch11_00_intro_basics_a.md | 1.028 | 17 (1.1, 1.2, robot_dof/ALOHA/obs reading, closed loop, control time, padding, BC dataset, OXE, BC loss, compounding, multimodal, DP fig3, pretraining) |
| ch11_01_a_nn_minimum.md | 1.058 | 4 (7B memory, gradient/update steps, normalization) |
| ch11_01_basics_b.md | 1.042 | 18 (tokens, attention, KV cache, ViT, projector, LLM head, binning intro, action vocab, copy shortcut, FAST, chunking) |
| ch11_02_basics_c.md | 1.066 | 9 (flow eq lead + symbol list, Euler walk, tau sampling, velocity field, multimodal result, MoE, cross-attention Q&A) |
| ch11_02a_flow_cfg.md | 1.097 | 5 (CFG, DDPM vs flow, noise schedule, fixed-cost latency) |
| ch11_02b_basics_numeric.md | 1.028 | 5 (family tree, KV-cache toy, step toy, decode toy) |

Left unchanged: all headings, images, tables, code, equations, tags, self-check Q/A; long caption paragraphs (DP fig2 reading in ch11_02_basics_c.md line 51, FAST fig4 reading line 106 of ch11_01_basics_b.md) kept as is for length budget.

Suspected issues (wording left as is):
- ch11_02_basics_c.md line 25: "이 표의 마지막 줄 (0.50,-0.20)" refers to a table that does not exist in the text (probably the figure).
- ch11_02_basics_c.md line 93: the student/professor Q&A summary is dense; only a conclusion-first sentence was added.
- ch11_00 line 154 (original): "MSE가 a^2+1 ... 한쪽을 고르면 2" kept; claim not verified.
