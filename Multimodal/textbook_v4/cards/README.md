# textbook_v4 flashcards

Question/answer pairs exported from the self-check and exam-style Q&A blocks of chapters 01-14
(1,511 cards in total; chapter 14 = Week 15 review, 85 cards, `cards_14_review.csv`)
(`스스로 점검`, `자기 점검`, `자주 묻는 질문`, `종합 확인 문제`, `예상 질문과 모범 답안`, `서술형 연습`, `계산 문제`, O/X, ...).

Regenerate after the chapter text changes (overwrites the CSV files in this folder):

```
python -P tools/v4_export_cards.py
```

## Files

| File | Content |
|---|---|
| `cards_all.csv` | all cards of all chapters |
| `cards_NN_<name>.csv` | the cards of one chapter |
| `unsplit_report.txt` | Q&A items the parser could not split into question and answer (not exported; one line each: file:line, block, text) |

Format: UTF-8 with BOM, comma separated, fields quoted with `"`, header row, five columns:
`front`, `back`, `chapter`, `section`, `source heading`.
Text is plain (markdown emphasis removed, images omitted, `$formula$` kept as written in the book).
Multi-line answers stay in one cell (real line breaks inside the quoted field).

## Import into Anki (desktop, 2.1.54 or newer)

1. `File > Import`, choose `cards_all.csv` (or one chapter file).
2. Settings in the import dialog:
   - Type: `Basic` (note type); Deck: pick or create one, e.g. `Multimodal v4`.
   - Field separator: `Comma`; the first row is a header (Anki skips it automatically).
   - Allow HTML in fields: switch it on if you later add `<br>`/`<b>` yourself; the exported text has no HTML, so it is optional. Line breaks inside a cell are kept either way.
3. Field mapping: column 1 `front` -> `Front`, column 2 `back` -> `Back`. Map columns 3-5
   (`chapter`, `section`, `source heading`) to `Tags` (spaces in tags are not allowed, so this is easier with
   a tag per chapter: leave them `Nothing`) or leave them unmapped.
   To keep the origin on the card, use a note type with extra fields (Clone `Basic`, add `Chapter`, `Section`, `Source`) and map columns 3-5 to them.
4. Import. Re-importing the same file updates existing notes (matched on the first field) instead of duplicating them.

Older Anki versions that cannot read multi-line quoted CSV cells: use `Basic` with the tab-separated variant
(open the CSV in Excel, save as `Text (Tab delimited)`, or use the Anki setting `Field separator: Tab`) or upgrade Anki.

## Open in Excel / Google Sheets

- Excel: double-click `cards_all.csv` (the BOM makes Excel read UTF-8 correctly). If it opens in a single column or with garbled Korean, use
  `Data > From Text/CSV`, File origin `65001: Unicode (UTF-8)`, delimiter `Comma`.
- Google Sheets: `File > Import > Upload`, separator `Comma`.
- Line breaks inside cells show with `Wrap text`.
- `Data > Filter` on `chapter` / `section` gives a quick self-test sheet; hide the `back` column and reveal answers one by one.
