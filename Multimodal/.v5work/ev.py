from additional import *
import json,os,glob,numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
data=json.loads(Path('alltest.json').read_text(encoding='utf8'))
info=json.loads(Path('combined.json').read_text(encoding='utf8'))[0]
sources=[];loc=[]
for w in [2,3,4,5,*range(7,16)]:
 for flag,arr in [('T',src(w))]+([('V',blocks(next(base(w).parent.rglob('*v2.md'))))] if w>=12 else []):
  for k,s in arr:
   for i in range(0,len(s),150):
    if i and len(s)-i<35:continue
    sources.append([flag+str(w)+' '+k,s[max(0,i-24):i+190]]);loc.append(M.get((w,k)) if flag=='T' else None)
split=len(sources)
for f in sorted(glob.glob('../Week*/*.pdf')):
 w=int(f.split('Week')[1].split(os.sep)[0])
 for p in fitz.open(f):
  s=' '.join(p.get_text().split())
  if s:sources.append([f'P{w} {Path(f).stem[-18:]} p{p.number+1}',s[:800]]);loc.append(None)
R=[];Q=[]
for i,(k,(s,a)) in enumerate(data.items()):
 for part,t in enumerate([s,a]):
  for sentence in re.split(r'(?<=다\.)\s+',t):
   R.append([i,k,part,sentence]);Q.append(k+' '+info.get(k,['',''])[1]+' '+sentence)
vec=TfidfVectorizer(analyzer='char',ngram_range=(2,4),max_features=85000,sublinear_tf=True)
X=vec.fit_transform([s for l,s in sources]+Q);N=len(sources);A=(X[N:]@X[:N].T).toarray()
for r,u in zip(R,A):
 pages=info.get(r[1],[[]])[-1];idx=[j for j,v in enumerate(loc) if v and list(v) in pages]
 u[idx]+=.08
 r.append(list(map(int,[*np.argsort(-u[:split])[:3],split+np.argmax(u[split:])])))
Path('claims.json').write_text(json.dumps([R,sources],ensure_ascii=False),encoding='utf8')
print(len(R),split,N)
