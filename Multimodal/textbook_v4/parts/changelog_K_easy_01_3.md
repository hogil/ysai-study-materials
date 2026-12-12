# changelog K easy 01 group 3 (ch01_07 ~ ch01_10)

Backups: parts\backup_round_k\ (same file names). Check: `python -P tools\v4_easy_check.py <backup> <new> --dedupe` -> PASS for all four. Ratio = new chars / original chars.

| file | ratio | rewritten paragraphs |
|---|---|---|
| ch01_07_sec4_diffusion_b.md | 1.067 | 9 |
| ch01_08_sec5_recent.md | about 1.00 | 15 |
| ch01_09_sec6_flow.md | 1.037 | 8 |
| ch01_10_sec7_control_a.md | 1.010 | 11 |

## ch01_07 (DDPM)
- Rewritten: ink-drop scene for the two arrows (with analogy limit); why splitting into steps is easy; one-step noising meaning before the formula; symbol glosses as a list after the closed form; hand-calculation lead; noise-prediction goal stated first (merged the duplicate "answer is free" sentence); score sign explained; generation stated as plain idea first (merged the closing "structure" sentence); SDE figure with a one-line meaning.
- Unchanged: lines 5, 9, 21-23, 27-29, 39-53, 57-76 (figure descriptions, readings of plots/figures, box/summary/self-check); they are already concrete descriptions.

## ch01_08 (recent models)
- Rewritten: LAION note, latent diffusion/cross-attention glosses, checklist exercise, SD2.1 vs SDXL comparison (removed the repeated prompt-element list), UNet and text encoder glosses, spot-the-difference cluster (joke de-duplicated, "위 토이" -> "아래 토이" because the toy is below, p.28/p.29 contrast merged), film-look note, hand difficulty (reasons merged; second list no longer repeats the first), sample-size formula with conclusion first and symbol gloss, "one good sample" note (repeated caveat removed from the Flux paragraph), basketball scene for sample reliability.
- Unchanged: prompt lists and slide descriptions (lines 9, 14, 24, 27, 32, 53, 55, 61, 69, 72, 74, 82, 85, 93, 97, 101-103, 106, 108-118) because they carry slide facts, tags and confirmation notes; table, summary box, self-check.

## ch01_09 (diffusion -> flow matching)
- Rewritten: intro split into short sentences; four-panel reading with one-line summary and "linear interpolation" glossed; professor's explanation with a crossroads scene (replaced the original "헷갈린다" sentence); straight-path toy with meaning first; crossing toy (averaging explained as mixing two guides' opinions); Euler method glossed; reflow figure (reflow defined); same/different paragraph split.
- Unchanged: lines 5-11, 15, 23, 29-37, 39, 47-71 (slide description, paper caption quote, Euler table, comparison table, summary, self-check): quoted captions and tables must stay verbatim.

## ch01_10 (control 1)
- Rewritten: genre note, four-axes lead, "young" entanglement paragraph, edit requirement stated in words first, three edit types (inversion glossed and its duplicate "Fig. 11" mention merged into the later P2P limit sentence), why-it-is-hard (professor's street scene first, then f(z, c) reason), cross-attention gloss ("a table of where to look"), Fig. 3 reading split, attention toy with one-line meaning, P2P design-choice paragraph, multi-step preservation toy with lead.
- Unchanged: lines 9, 17, 20-24, 28, 40, 48-66, 72-77, 83-85, 89-107, 109-133 (slide readings, tables, raw-image details, summary, self-check) because they are factual descriptions of slides or lecture quotes already in plain words.

Numbers/backticks: all distinct values kept (numbers 71/46/63/35 distinct values in the four files; backticks 4/0/0/6). Images, headings and tags identical. No 🌱/🔤/🧒 boxes created. No files deleted or moved.
