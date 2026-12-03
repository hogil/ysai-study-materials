# Textbook v4 - common spec (chapters 09-12). Output language: Korean.

## 0. Who is the reader
A COMPLETE BEGINNER. Assume the reader knows nothing about machine learning, transformers, vision models or robotics.
- Every term is defined in plain words the first time it appears (what it is -> why it exists -> a concrete example). Use analogies, then the precise version.
- Never write "as is well known" or "obviously". If a concept is needed, explain it where it is needed (short refresher box `> 기초 다지기`) or link to the section that explains it.
- Explain step by step with small worked numeric examples (tiny tensors, 3-4 tokens) so the reader can follow the data flow by hand.
- Tone: a patient, expert tutor. Technical depth must still be professional: exact component names, shapes, losses, hyperparameters the slides/papers give.

## 1. Sources and the role of the lecture recording
- PRIMARY sources: (a) the lecture slides PDF, (b) the original papers/projects the slides cite (read them via the arxiv MCP tools / web; extract details, equations, figures). The chapter is YOUR explanation built on these. It is NOT a lecture transcript.
- The lecture transcript is SECONDARY and used only for short callouts of the form:
  `> 🎓 강의 메모: 교수는 ~ 부분을 강조/예시로 설명했다.` (1-3 sentences, paraphrase, no long quotes). Never base a technical claim only on the transcript. Transcript errors (mishearing, hallucinated lines) must not leak into the text. Do not state quiz/exam scope unless clearly stated.
- Provenance tags (keep sparse, at paragraph end): (슬라이드) (슬라이드 이미지) (논문) (강의) (일: your own toy calculation) (추정: your inference). `확인 불가` when unsure. Never invent numbers, citations, results.
- Previous version v3 (same chapter, in D:\project\YSAI-26-2\Multimodal\textbook_v3\) is your starting point: read it and its parts\changelog_NN.md. Keep what is verified-correct (review fixes were applied there; do not reintroduce errors), resolve its listed uncertainties where the papers allow, and go MUCH deeper/more beginner-friendly. Do not modify v3.

## 2. Images (very important)
Every content slide must be embedded (skip only pure title/end pages; list them in the changelog) as `![pNN 캡션](figures/NN_pNN.png)` placed right before the text explaining it. Then ADD more visuals, each with a walkthrough:
1. Zoom crops: re-render important slides (architecture/equation/result slides) at 200 dpi and crop the key region -> `figures/NN_pNN_crop_a.png` etc., so small labels are legible. Explain each labeled box/arrow.
2. Paper figures: extract the key architecture/result figures from the cited papers' PDFs (PyMuPDF; arXiv PDF via the arxiv MCP download tool or direct URL) -> `figures/NN_paper_<shortname>_figX.png`, caption with source (paper, Fig. X). Only figures that genuinely clarify the model.
3. Self-made diagrams (matplotlib, clean, readable labels, Korean font malgun gothic or English labels): block diagrams with tensor shapes and data flow for each key architecture, token-sequence layout diagrams (which tokens are image/text/action, attention mask patterns), step-by-step toy examples -> `figures/NN_diag_<name>.png`. Mark them `(일: 직접 그린 도식)`.
Each PNG <= ~800 KB. Chapter must be self-contained: reference only `figures/...` relative paths inside textbook_v4 (no v3 / ../textbook paths). Target: slide images + at least 25 extra visuals (crops + paper figures + diagrams).
Create the extra-image generation scripts as reusable files under D:\project\YSAI-26-2\tools\ with a chapter prefix (e.g. tools\v4_ch10_figs.py, shebang, runnable) so images are reproducible. Reuse tools\render_slides.py (do not modify).

## 3. How to explain an architecture (professional, beginner-readable)
For EVERY model/method:
1. Why it exists (the problem the previous approach could not solve).
2. Inputs and outputs (exact types and shapes).
3. A diagram (slide + your own diagram) then a BLOCK-BY-BLOCK walk-through: for each block: what it is, input shape -> output shape, what it computes, why it is there, what would change if it were removed or replaced.
4. DESIGN-CHOICE MEANING: for each design choice explain what it implies for how modalities are used. Examples of what the reader must come away understanding: where text conditions the vision features (early/late fusion, cross-attention vs concatenation of tokens, prefix-LM masking), which part of the architecture gives text/language instructions more influence and which gives images or actions more, what a frozen vs trained component means, why a connector/projector is shaped the way it is, what token compression gains and loses, what attention mask pattern is used and who can see whom. State plainly "this choice emphasizes X / sacrifices Y".
5. Training: data, stages, which parameters are trained, loss in words then math (every symbol explained), tiny numeric example.
6. Inference/control loop step by step.
7. Experiments: what is measured, what the numbers show, why, caveats.
8. Limits and common confusions; `스스로 점검` Q&A (3-6 per major section, answers included).
Add a comparison table of design choices across the models at the end of each major part.

## 4. Chapter skeleton
`# 제목` -> `## 이 장의 목표와 읽는 법` -> `## 기초 다지기` (from-zero prerequisites needed by this chapter; for chapters 10 and 11 this is a large part: see chapter briefs) -> one `##` per lecture topic in slide order, `###` inside -> `## 한 장 요약` (tables) -> `## 용어집` (alphabetical/ordered, 1-2 line each) -> `## 더 읽을 거리` (papers actually used). Write in several chunks (create, then append) and save after each chunk so an interruption loses little.

## 5. Hard rules
- Create NEW files only under D:\project\YSAI-26-2\Multimodal\textbook_v4\ (and tools\v4_*.py). Never delete, overwrite or move any existing file; never touch textbook_v3, study\, Week folders' originals. No git add/commit.
- Python as `python -I` with PYTHONIOENCODING=utf-8. No single command over ~9 minutes (run long ones in background and poll).
- Do not use the GPU (it is reserved for transcription).
- Size: do not pad. Target is at least the size of the v3 chapter and normally 1.3-2x, but every paragraph must teach something (why/how/intuition/example).
- Verification at the end (script): every `figures/...` reference exists; count slide images vs extra visuals; KB size; no v3/old-path references; coverage of slide pages; also write parts\changelog_NN.md: what is new vs v3, skipped pages, list of extra figures with sources, remaining uncertainties.
- Final reply to the main conversation: under 10 lines: paths, KB, counts (slide images / crops / paper figures / diagrams), skipped pages, top 3 uncertainties.
