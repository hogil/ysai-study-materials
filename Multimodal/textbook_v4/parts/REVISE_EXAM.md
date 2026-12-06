# Textbook v4 - round D: uniform exam-review section + unused figures. Output language: Korean.

User goal: the textbook is for final exam review ("최종 정리"). After a whole-book audit the following gaps were found: chapters 09, 10, 11, 12 have NO `## 시험 대비 총정리` section (chapters 01-08 and 13 have one), the review aids differ a lot between chapters, and a few finished figures were never embedded. READ FIRST: parts\SPEC_COMMON.md and parts\REVISE_SPEC.md (binding style rules), then the chapter's own parts\changelog_NN.md. Beginner-first tone stays.

## A. Uniform `## 시험 대비 총정리` (placed after `## 한 장 요약` and before `## 용어집`)
It is the AUTHOR's study guide, built only from what is already in the chapter (slides, papers, lecture notes already cited there). Label it right under the heading: `> 필자가 정리한 공부 안내이며 교수가 공지한 시험 범위가 아니다.` and, where the chapter has `## 부록: 읽기 안내` / `시험·퀴즈 관련 강의 언급` (chapters 11, 12, 13), point to what the lecturer actually said. Never state or imply exam scope that the transcript does not state. Structure (use these exact `###` names):
1. `### 한 쪽 요약` - ONE printed page (about 1,500-2,200 Korean characters, may use a compact table): the definitions, core formulas/mechanisms, key numbers and the one-sentence 'why' for each model/method of the chapter. Every number/formula must already appear in the chapter (copy it consistently; if the chapter flags it as uncertain or estimated, keep the flag).
2. `### 꼭 구분할 것` - 2-4 comparison tables (A vs B: what is input/output, what is trained/frozen, what is emphasized/sacrificed, when it fails), taken from the chapter's design-choice analyses.
3. `### 예상 질문과 모범 답안` - 8-12 questions of mixed types (정의, 비교, 이유('왜'), 계산/추적, 그림 읽기, 한계/실패 사례), each with a full model answer (3-8 lines) and a pointer `(→ N.M절, 슬라이드 pXX)`. Mark them `(필자 예상)`.
4. `### 자주 틀리는 포인트` - 6-10 bullet items: the typical misconceptions listed in the chapter's `자주 헷갈리는 점` boxes and the lecturer's own corrections/slips, with the right answer.
5. `### 직접 풀어 보기` - 3-5 short exercises (computation, tracing a data flow, filling a comparison) with solutions, only where the chapter has numbers/formulas to practice; solutions must follow from the chapter's own examples.
If the chapter ALREADY has `## 시험 대비 총정리` (chapters 01-08, 13): keep it; only add the missing sub-blocks (at least `### 한 쪽 요약` if absent), do not duplicate existing material and do not delete anything.
The existing `## 한 장 요약`, `## 용어집`, appendix and front matter stay as they are (front matter must stay short).

## B. Unused figures (only for the chapters named in your task)
Embed each assigned figure (figures\NN_paper_*.png etc.) at the place where it belongs, with a 4-8 sentence walkthrough directly under it (open the PNG with the Read tool first; describe only what you see: every label/panel; what to look at; why it matters; source = paper, Fig. X). If after viewing you find a figure is wrong/cropped/not useful, say so in the changelog instead of embedding.

## Mechanics
- Back up every part file you touch and the assembled chapter md into parts\backup_round_d\ (copies, prefix with the chapter number; create the folder if needed) before editing. Edit the part files parts\chNN_*.md (add a new part file for the new section if simpler, named so that the build script includes it in the right order: read tools\v4_chNN_build.py to see how it orders/uses parts and extend the build script's list if needed) and rebuild with tools\v4_chNN_build.py.
- Re-run the chapter's verify (build checks) and `python -P tools\v4_audit_slides.py <chapter.md>` (must still report no thin slides, no stacked images, no thin extra images).
- Do NOT rebuild PDFs (the PDF builder is being changed by another agent; the main session rebuilds all PDFs at the end).
- Append `## 보강 이력 (round D)` to parts\changelog_NN.md: what was added (sections, Q&A counts), figures embedded, anything skipped, KB before -> after.
- Rules: `python -P` (not -I) with PYTHONIOENCODING=utf-8; never delete anything; no git add/commit; no sub-agents; no GPU; each command < ~9 minutes; touch only your own chapters' files. Do not invent facts, numbers or citations: if the exam guide needs a fact the chapter does not contain, leave it out.
- Final reply (under 8 lines): per chapter: KB before -> after, sections/Q&A added, figures embedded, problems.
