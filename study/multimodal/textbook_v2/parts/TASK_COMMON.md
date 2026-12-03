# Common task spec (chapters 06-10 v2 rewrite) - Korean output

Goal: write a NEW, much-expanded version of one textbook chapter. NEVER modify/delete anything outside your own output files. Originals in D:\project\study\multimodal\textbook\ are read-only. Write only to D:\project\study\multimodal\textbook_v2\ (your chapter file + parts\changelog_NN.md).

Inputs:
- Original chapter: D:\project\study\multimodal\textbook\NN_*.md and its _map_NN_*.md, plus _mapping.md (relevant part).
- Review with required fixes: D:\project\study\multimodal\review\verify_06-10.md (your chapter's section, all M and L items, plus the "중간고사/퀴즈/기말 범위 발언" table if relevant). Re-check every fix against the source before applying; mention each in your changelog (item -> what you changed -> verified how).
- Figures: D:\project\study\multimodal\textbook\figures\ (PNG named <deck>_p<page>.png) with INDEX.md describing each. Embed with relative path from the v2 chapter: ![caption](../textbook/figures/NN_pXX.png). Look at the PNGs (Read tool shows images) for every architecture/pipeline slide; if text is too small, re-render that page at higher dpi from the PDF into D:\project\study\multimodal\textbook_v2\figures_hi\ (create; new files only) using PyMuPDF: `python -I` with PYTHONIOENCODING=utf-8, and embed that instead. Source slides/transcripts (READ-ONLY): D:\project\YSAI-26-2\Multimodal (WeekN folders).

Requirements:
1. Keep EVERYTHING valid from the original (all slide pages covered, all numeric examples, tables). Apply all review fixes. Remove or tag unsupported claims (e.g. "시험 단골"/"암기" with no transcript basis). Keep honest provenance tags: (강의), (슬라이드), (슬라이드 이미지), (일 = 일반지식/필자 보충), (추정).
2. User knows little: expand explanations hugely (target >= 2x original length). For EACH concept: plain-language definition; why it exists (what problem); step-by-step mechanism; tiny worked numeric example (recompute and verify arithmetic); common confusions; comparison tables; a "스스로 점검 (Check yourself)" Q&A block with answers.
3. MODEL ARCHITECTURES AND IMAGES are the priority. For every model/pipeline in the chapter embed the relevant slide figure(s) with ![caption](path) followed by a block-by-block walk-through: each component, tensor/shape if shown (say 'not shown' otherwise), what it does, why it is there, and data flow in order (numbered). Add an ASCII/text diagram where a figure is unreadable or to complement it. Label provenance honestly (what is read from the slide vs. what is your explanation).
4. Include a short 시험 포인트/요약 section at the end only with claims supported by the source; no unsupported exam-prediction.
5. Write the file in several chunks (first Write, then append with Bash heredoc `cat >> file <<'EOF'`) so no single call is huge. Aim for thorough but correct content. After writing, run a quick check that every image path you referenced exists (python/ls) and fix broken ones.
6. changelog fragment: parts\changelog_NN.md, Korean, list each review fix and each major expansion.
7. Final reply: under 6 lines (file path, size, fixes applied, any unresolved item).
