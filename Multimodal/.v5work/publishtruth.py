from pathlib import Path
import fitz,shutil,hashlib
root=Path('../textbook_v5').resolve();old=Path('recorded').resolve()
assert Path('issues.txt').read_text(encoding='utf8')=='[]'
assert len(list(Path('truth').glob('*.pdf')))==15
for f in Path('truth').glob('*.pdf'):
 d=root/f.name
 if d.exists() and d.read_bytes()!=f.read_bytes():assert (old/f.name).read_bytes()==d.read_bytes(),f
for f in Path('truth').glob('*.pdf'):
 d=root/f.name;shutil.copyfile(f,d);assert f.read_bytes()==d.read_bytes()
tmp=root/'15_Practice_Exam.pdf'
if tmp.exists():
 assert tmp.read_bytes()==(old/tmp.name).read_bytes()
 target=Path('retired');target.mkdir(exist_ok=True)
 assert not (target/tmp.name).exists()
 tmp.rename(target/tmp.name)
print(len(list(root.glob('*.pdf'))))
p=Path('termbook.py')
s=p.read_text(encoding='utf8').replace(" rows.append((en,ko,hits,rev))",""" preferred={'Flow Matching':[(2,12),(2,16),(2,21)],'LLaVA':[(10,16),(10,17),(10,18)],'UniPi':[(8,6),(8,9),(8,14)],'ASG':[(9,24),(9,25),(9,30)],'CFG':[(9,29),(9,26),(2,32)],'CLIP':[(10,9),(10,13),(10,17)],'PhysWorld':[(8,27),(8,33),(8,40)],'RL Token':[(12,23),(12,30),(12,31)],'MosaicMem':[(13,19),(13,25),(13,28)],'World Model':[(5,13),(5,15),(6,11)],'Reflow':[(2,43),(2,44),(2,53)]}
 choice=preferred.get(en.split(' · ')[0],[])
 hits=list(dict.fromkeys([a for a in choice if score(' '.join(P[a]))]+hits))[:3]
 rows.append((en,ko,hits,rev))""")
exec(s)

