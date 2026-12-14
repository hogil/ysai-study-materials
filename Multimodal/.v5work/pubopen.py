import fitz,shutil
from pathlib import Path
root=Path('../textbook_v5')
d=fitz.open('openbook.pdf')
docs={p.name:fitz.open(p) for p in root.glob('*.pdf')}
for p in d:
 if p.number>=12:
  assert fitz.Pixmap(d,p.get_images()[0][0]).samples==fitz.Pixmap('slide%d.png'%(p.number-12)).samples
 for l in p.get_links():
  assert 0<=l['page']<len(docs[l['file']] if 'file' in l else d)
for x in docs.values():x.close()
ix=root/'00_Term_Index_and_Glossary.pdf'
old=root/'15_Key_Facts.pdf'
b=Path('preOpenBook');b.mkdir(exist_ok=True)
for p in [ix,old]:
 if not (b/p.name).exists():shutil.copy2(p,b)
shutil.copyfile('openbook.pdf',ix)
assert ix.read_bytes()==Path('openbook.pdf').read_bytes()
if old.read_bytes()==(b/old.name).read_bytes():old.unlink()
print('ok')
