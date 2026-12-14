from pathlib import Path
import shutil,fitz,assemble as a,re
for j in [1,2,3,4]:
 f=Path(f'deep{j}.txt')
 if f.read_text(encoding='utf-8-sig').splitlines()[0].split('|')[0]!=str(70*(j-1)):continue
 shutil.copy2(f,f'optimizeExample{j}.txt')
 if j in [2,3]:shutil.copy2(f'origChap{j}.txt',f);continue
 d=fitz.open(next(Path('numbered').glob(f'{j:02}*')))
 rows=[]
 for p in d:
  txt=p.get_text().splitlines()
  if '강의 해설' not in txt[1]:continue
  no=int(txt[6].split()[1])
  if (j,no) in a.add:continue
  ts=[(s['origin'][1],s['size'],s['text']) for bb in p.get_text('dict',flags=0)['blocks'] for l in bb.get('lines',[]) for s in l['spans']][7:]
  idx=next((i for i,(y,z,t) in enumerate(ts) if i and y-ts[i-1][0]>ts[i-1][1]*1.56+4 and z>11.1),None)
  if idx is None:continue
  v=' '.join(t for y,z,t in ts[idx:] if z>11.1)
  rows.append('|'.join([str(no),txt[4],txt[5].split('   ')[-1],v]))
 print(j,len(rows),rows[0][:50] if rows else '')
 f.write_text('\n'.join(rows)+'\n',encoding='utf-8-sig')
