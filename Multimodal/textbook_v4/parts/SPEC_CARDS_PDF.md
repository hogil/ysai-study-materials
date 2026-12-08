# SPEC_CARDS_PDF: 암기 카드 PDF

입력: `cards\cards_NN_*.csv` (UTF-8 BOM, 열: front, back, chapter, section, source heading), `cards\cards_all.csv`. 읽기 전용.
출력(새 폴더 `cards\pdf\`, 새 파일만): 
- `cards_NN_<name>_문제.pdf`: 문제 쪽(번호 + 문제, 답 칸 비움 선 2줄) 뒤에 같은 PDF 끝에 **정답 쪽**(번호 + 정답). 스스로 시험 보기용.
- `cards_NN_<name>_카드.pdf`: 오려 접어 쓰는 카드. A4 가로, 한 쪽에 카드 8장(2x4), 앞면 쪽(문제)과 뒷면 쪽(정답)이 짝수/홀수로 번갈아, 뒷면은 좌우를 뒤집은 순서(양면 인쇄 시 맞도록).
- `cards_all_문제.pdf`: 14개 장 전부(장 표지로 구분), 1,511장 문제 + 정답.
도구: `tools\v4_cards_pdf.py` (새 파일, 맨 위 shebang `#!/usr/bin/env python3`, argparse로 `--chapters`, 기본 전체). 기존 `tools\v4_make_pdf.py`의 방식(pandoc 또는 HTML + Chrome headless)을 참고하되 그 파일은 수정하지 않는다. 수식 `$...$`는 MathML 렌더(기존 방식) 또는 원문 그대로, 깨지면 안 된다.
규칙: 한글 폰트 깨짐 0, 카드가 쪽 경계에서 잘리지 않게(break-inside: avoid), 긴 정답은 글자 크기를 줄이지 말고 카드 높이를 늘려 쪽을 나눈다. 쪽수·파일 크기를 보고한다. PDF 첫 쪽 몇 장을 PNG로 렌더해 직접 열어 보고 겹침/잘림이 없는지 확인한 뒤 보고한다.
금지: 삭제·이동·기존 파일 덮어쓰기, git add/commit, 서브에이전트. `python -P`, PYTHONIOENCODING=utf-8. 실행 가능 스크립트이므로 `git update-index --chmod=+x`는 하지 말고(커밋은 메인이 한다) 파일 맨 위 shebang만 넣는다.
최종 답 8줄 이내: 만든 파일 수·쪽수·용량, 눈으로 확인한 결과, 문제점.
