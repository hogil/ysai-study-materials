# changelog K easy 11 B (easy-ch11-B)

Backups: parts\backup_round_k\ (5 files). Check: v4_easy_check.py --dedupe PASS for all. Ratio = new/original in characters.

| file | ratio | rewritten paragraphs | check |
|---|---|---|---|
| ch11_03_overview_problem.md | 1.009 | 22 (token-level cross-entropy, attention cost, cross-attention, freeze, symbol list -> bullets, ViT caption merged with the part-by-part reading, transformer layer, positional embedding, open-source three layers, four uses of visual info, experiments preview -> bullets, chunk/H/open-loop, block-box planner, p11 and two-branch duplicates merged) | PASS |
| ch11_04_openvla.md | 1.040 | 15 (RT-2 problem, fusion concat, prompt template example, tensor-shape paragraph split, causal mask, token-order, bin range, loss, freeze encoder, inference list, Hz, generalization) | PASS |
| ch11_04x_openvla_extra.md | 1.094 | 7 (8-integer action, PaLM-E overwrite, co-fine-tuning, item 5 -> list, teacher forcing, flow vs token) | PASS |
| ch11_04y_openvla_trace.md | 1.089 | 2 (decoding cost, 50 Hz arithmetic) | PASS |
| ch11_04z_openvla_finetune.md | 1.092 | 4 (standard error, LoRA, quantization, closing link) | PASS |

Unchanged on purpose: tables, figure lines, lecture memos (> and inline), 스스로 점검 answers, backtick spans, tags. Paragraphs already plain (1.2 VQA table, 1.4 block table, 2.1 table) were left as is. Several 🎓 memo paragraphs left unchanged because they are verbatim reports of the lecture.

Analogies added (labelled as 비유 where it could be read as a claim): delivery boxes (decoding), textbook with sticky notes (LoRA), greeting round (attention cost), neighbouring room (cross-attention), puzzle pieces (position embedding), eyes-closed walking (open-loop), dictation (error propagation), recipe/dish/ingredients (open source).

Suspected errors (wording left unchanged): none clear. Notes: (1) ch11_04 line "한 번에 행동 1개, 6 Hz" and the 3.14 table give prefill 277 tokens while 3.4 says about 285 with EOS: consistent (different counts, 마지막 EOS 포함 여부). (2) ch11_03 1.3 table says pi0 "카메라당 약 256개(추정)" while the slide-based claim elsewhere is not verified (already tagged 추정). (3) ch11_04z item (2) "마지막 층만 30.3%" listed as 최악 but the table has no lower row: consistent.
