from pathlib import Path
import shutil,fitz
folder=Path('../textbook_v5')
old=folder/'00_Open_Book.pdf';ix=folder/'00_Term_Index_and_Glossary.pdf'
archive=Path('preVerified277');archive.mkdir(exist_ok=True)
for p in [old,ix]:
 if p.exists() and not (archive/p.name).exists():shutil.copy2(p,archive/p.name)
shutil.copyfile('Evidence.xlsx',folder/'Evidence.xlsx')
try:shutil.copyfile('verified.pdf',ix)
except PermissionError:ix=old;shutil.copyfile('verified.pdf',ix)
assert ix.read_bytes()==Path('verified.pdf').read_bytes()
if ix!=old and old.exists() and old.read_bytes()==(archive/old.name).read_bytes():
 try:old.unlink()
 except PermissionError:print('locked previous')
print(ix.resolve())
with fitz.open(ix) as d:
 for term in ['Seed','Parameter','MDP','UPDP','Inflation','Token Budget']:
  print(term,[p.number+1 for p in list(d)[:12] if term in p.get_text().splitlines()])
