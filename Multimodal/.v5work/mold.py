from pathlib import Path
s=Path('hintbook.py').read_text(encoding='utf-8-sig')
s=s[:s.index('for u,k0')] + """
sup={}
for i in range(1,4):
 for row in Path(f'exam{i}.txt').read_text(encoding='utf-8-sig').splitlines():
  if row.strip():
   k,suptext=row.split('|',1);sup[k.strip()]=suptext.strip()
assert set(sup)==set(keys),(set(keys)-set(sup),set(sup)-set(keys))
for line in Path('focusopen.txt').read_text(encoding='utf-8-sig').splitlines():
 k,s,a=line.split('|');hint[k]=('',s,a)
pictures={18:(10,23),30:(10,22),46:(10,21),50:(10,24),58:(9,29),43:(10,36),20:(10,9)}
results={}
""" +s[s.index('for u,k0'):]
s=s[:s.index('  en,ko,s,rr')] + """
  en,ko,s,rr=D[k]
  a=sup[k]
  if k in hint:_,s,a=hint[k]
  elif k in ['Marginal Distribution','Conditional Flow Matching','Joint Generation','Temporal Consistency','Closed-Loop System','Guidance Scale','MosaicMem','Controller','Physical Parameter','Audio Cross-Attention']:
   a=more[k][0]
  if not s.lower().startswith(k.lower()) and k.lower() not in s.lower().split('.')[0]:
   s=k+'  ·  '+s
  results[k]=(s,a)
""" +s[s.index('  g.append'):]
s=s.replace('v,n=D[k0][-1][0]','v,n=pictures.get(13+u,D[k0][-1][0])').replace("s=k+'  ·  '+s","s=s").replace('z=10.65','z=10.85').replace("for text,color in [(s,b.ink),(a,'#81401F')]:","for text,color in [(s,b.ink),(a,'#72401F')]:").replace("print(len(used))","Path('alltest.json').write_text(json.dumps(results,ensure_ascii=False),encoding='utf8')")
Path('completeopen.py').write_text(s,encoding='utf8')
