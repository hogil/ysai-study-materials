from pathlib import Path
import json
root=Path('coreExpansion')
detail=json.loads((root/'detail.json').read_text(encoding='utf8'))
src=Path('enrich.py').read_text(encoding='utf-8-sig')
src=src[:src.index("print(len(G)")]+"""
bound=set()
for addr,items in G.items():
 for idx,(t,s,n) in enumerate(items):
  if not n:continue
  k=keys[(n-13)*6] if False else t.split('   /   ')[0].split(' · ')[0]
  items[idx]=(t,s,detail.get(k,0))
  if k in detail:bound.add(k)
for k in sorted(set(detail)-bound):
 en,ko,s,rr=D[k] if k in D else ('','','',[])
 if not rr:
  for line in Path('addcurrent.txt').read_text(encoding='utf-8-sig').splitlines():
   if line.startswith(k+'|'):
    _,name,ko,ref,x,s,_=line.split('|');en=k+' · '+name;rr=[list(map(int,ref.split('.')))];break
 G[tuple(rr[0])].append((en+'   /   '+ko,s,detail[k]))
 bound.add(k)
print('chapter links' ,len(bound),'new vocabulary',set(detail)-bound)
"""+src[src.index("ix='00_"):]
src=src.replace("out=Path('withGloss')","out=root").replace("'strip.pdf'","str(root/'strip.pdf')")
exec(src)

