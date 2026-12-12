# changelog K easy 13 B (ch13_04, 05, 06, 09)

Backups: parts\backup_round_k\ (ch13_04_sec2, ch13_05_sec3a, ch13_06_sec3b, ch13_09_sec6). v4_easy_check --dedupe: PASS for all four. Ratio = new/original in characters.

| file | ratio | rewritten paragraphs |
|---|---|---|
| ch13_04_sec2.md | 1.039 | 6 |
| ch13_05_sec3a.md | 1.040 | 7 (장점 1/2 split into two paragraphs) |
| ch13_06_sec3b.md | 1.039 | 11 (+1 new split paragraph "monitor 관리 규칙", 읽기-쓰기 식을 목록으로) |
| ch13_09_sec6.md | 1.025 | 15 (기호 풀이를 목록으로, "왜 워핑이 필요한가" 분리) |

## Method
Plain lead-in sentence before hard passages ("한마디로 ~"), everyday scene where none was already in the section (엽서, 도시락, 설계도/즉흥 건물, 강아지), equation preceded by a one-line meaning and followed by symbol glosses, long sentences split, restated duplicates merged (e.g. ch13_06 확대 a: lead sentence replaces closing recap; ch13_09 그림 위에서 아래로: closing summary moved to the front). No 🌱/🔤/🧒 boxes added. No numbers, images, headings, tags, or backtick spans changed (checker PASS).

## Left unchanged (and why)
- All `> 🎓 강의 메모`, `> **자주 헷갈리는 점**` boxes, 핵심 정리, 스스로 점검, tables: fixed by spec.
- ch13_05: GEN3C/Uni3C/I2VControl-camera list items (lines 25-30): citation facts, already short; 장점 메모 and 비유 paragraph (already everyday-scene style); "연결" paragraph.
- ch13_06: p12 slide overview, 시스템 그림 한 번에 읽는 법, 사례 그림 읽기, LiveWorld 한계 paragraph, LSM Fig.3 caption area: already plain or dense citation, kept to protect length budget.
- ch13_09: p21/p22 슬라이드 개요, 패치 찌그러짐 손계산, 쌍선형 2차원 계산, 워핑이 틀어지는 경우, 확대 읽기 (line 58), 한 청크 단계별 paragraph: already step-by-step with numbers.

## Suspected errors or oddities (wording left as is)
- ch13_06: dates/ids such as arXiv 2606.09828, "ECCV 2026", "2026-06" are far in the future relative to older citations; cannot verify.
- ch13_06: "그림 17쪽의 (B)" (ch13_05 line) and "아래 11쪽" mix slide numbers and page numbers; left as is.
- ch13_06 토이 계산: the ratio 64 = s^2 holds for s = 8 only under the stated assumption (stride 8 in both axes), as already noted in text.
- ch13_09 식 (2): `T^{cw}` (world to camera) in the symbol note versus the table using T_i^{-1} then T_j; consistent only if T_i here means camera-to-world for the source. Not changed.
- ch13_06: "Evolution Engine G_theta^evo" vs the equation's `G_evo`, and `C_t` is not defined in the source text (I glossed C as "카메라 조건" in the new symbol line; this is my reading, not stated in the original).
