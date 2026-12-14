exec(open('indexfinish.py',encoding='utf-8-sig').read().split('for j,file')[0])
from collections import defaultdict
from difflib import SequenceMatcher
docs={int(j):fitz.open(Path('beforeGloss')/f) for j,f in files.items()}
ix=dest/'00_Term_Index_and_Glossary.pdf'
old=fitz.open(ix)
facts=[x for x in Path('summaryfacts.txt').read_text(encoding='utf-8-sig').splitlines() if x and not x[:2].isdigit()]
names='ControlNet|Personalization|Flow Matching|Straightness|Reflow|Conic Reflow|HARIVO|Camera Motion|Trajectory Consistency|Wan-Move|Zero-Shot|GenCeption|Synthetic Data|Interactive World Model|Causal Attention|Memory Model|MDN|Cheating Behavior|Teacher Forcing|Diffusion Forcing|Self-Forcing|KV Cache|UniPi|Video as|First-Frame Tiling|Temporal Super-Resolution|PhysWorld|Motion-Aware Loss|ASG|CycleSync|JAM-Flow|CLIP|SigLIP|Q-Former|LLaVA|Visual Token|POPE|DPO|M-RoPE|Token Merging|Transfusion|VLA|Action Chunking|Fast WAM|RL Token|RL Token|Critic|Throughput|Explicit Memory|MosaicMem|WarpLatent|CFG|Ablation Study'.replace('Video as','Universal Video Interface').split('|')
more=defaultdict(list)
for k,s in zip(names,facts,strict=True):
 assert k in keys,k
 if SequenceMatcher(None,D[k][2],s).ratio()<.64:more[k].append(s)
for l in open('enrich.py',encoding='utf-8-sig').read().split('for line in """')[1].split('"""')[0].splitlines():
 p,t,s=l.split('|');k=dict(zip('1.17 2.21 2.46 3.3 4.29 5.15 6.20 7.11 8.33 9.24 10.17 11.25 12.30 13.25 14.47'.split(),'Generative Model|Conditional Flow Matching|Marginal Distribution|Temporal Consistency|Joint Training|Closed-Loop System|Controller|Ground-Truth Conditioning|Physical Parameter|Audio Cross-Attention|LLaVA|Joint Generation|RL Token|MosaicMem|Guidance Scale'.split('|')))[p]
 more[k]=[s]
 if k=='LLaVA':more[k].insert(0,facts[34])
sel='A2V|Action Expert|ASG|Audio Projector|BAGEL|BLIP-2|CFG|CLIP|Conditional Flow Matching|Conic Reflow|ControlNet|CycleSync|Diffusion Forcing|DiT|Dynamic Resolution|Euler Method|Fast WAM|Flamingo|Flow Matching|GameNGen|GenCeption|Guidance Scale|HARIVO|ImageWAM|JAM-Flow|Janus|KV Cache|LLaVA|MDN|MosaicMem|M-RoPE|Object Motion|OpenVLA|Perceiver Resampler|PhysWorld|POPE|PRoPE|Q-Former|Reflow|Replay Buffer|RL Token|Self-Attention|Self-Forcing|SLAM|Stable Diffusion|Syncphony|Teacher Forcing|Temporal Super-Resolution|Token Merging|UniPi|VAE|Vision Encoder|VLA|WarpLatent'.split('|')
b.c=b.canvas.Canvas('openbody.pdf');b.i=b.n=0;links=[];used=set()
hint={}
for row in Path('hints.txt').read_text(encoding='utf-8-sig').splitlines():
 name,num,ex,why=row.split('|');assert name in keys,name
 hint[name]=(num,ex,why)

for u,k0 in enumerate(sel):
 group=keys[u*6:u*6+6];assert k0 in group,(u,k0,group)
 g=[];links.append([(fitz.Rect(460,10,580,36),0,u*6//27+1)])
 for k in group:
  en,ko,s,rr=D[k]; candidates=[]
  for v,n in rr:
   p=docs[v][n-1];txt=p.get_text()
   for m in re.findall(r'핵심 [123]\n(.*?)(?=\n핵심 |$)',txt,re.S):
    m=' '.join(m.split())
    if k.lower() in m.lower() and len(m)<165 and m not in used and SequenceMatcher(None,s,m).ratio()<.43:candidates.append(m)
  a=' '.join(more[k])
  if not a and candidates and k not in extra:a=candidates[0];used.add(a)
  if a and (SequenceMatcher(None,s,a).ratio()>.48 or k in ['Mapping Network','LLM']):a=''
  if k=='LLaVA':s='패치별 특징을 유지하면 이미지의 여러 위치를 서로 구별할 수 있다. 다만 한 물체가 여러 패치에 걸치므로 토큰 수를 그대로 물체 수로 해석할 수 없다.'
  if k in hint:
   num,s,a=hint[k];a='기말 힌트 '+num+'   ·   '+a
  g.append((k,en,ko,s,a,rr))
 v,n=D[k0][-1][0];p=docs[v][n-1];rect=fitz.Rect(p.get_image_info()[0]['bbox'])
 pic=p.get_pixmap(clip=rect,matrix=fitz.Matrix(1.7,1.7));pic.save(f'slide{u}.png')
 z=10.65
 def lines(s):return b.wrap(s,z,540) if s else []
 def height():return sum(55+(len(lines(s))+len(lines(a)))*z*1.37 for k,en,ko,s,a,r in g)+78
 while height()>845 and z>9.5:z-=.2
 h=height()+221;b.H=h;b.c.setPageSize((600,h))
 b.t(28,29,'OPEN BOOK     /     '+group[0]+'   –   '+group[-1],12,True,b.teal,433)
 b.t(476,29,f'색인 {u*6//27+1}쪽    {13+u:02}',11,True,b.ink,100)
 y=59
 for j,(k,en,ko,s,a,rr) in enumerate(g):
  b.box(24,y-16,552,22,'#E7F3F3');b.t(30,y,en,11.7,True,b.ink,355);b.t(395,y,ko,10.3,True,b.teal,175)
  y+=21
  for text,color in [(s,b.ink),(a,'#81401F')]:
   for line in lines(text):b.t(30,y,line,z,False,color,540);y+=z*1.37
  y+=9
  if k==k0:
   w=min(520,195*rect.width/rect.height)
   b.c.drawImage(f'slide{u}.png',(600-w)/2,h-y-195,w,195,preserveAspectRatio=True)
   y+=221;b.t(309,y-8,f'강의 그림    {v:02}권 {n}쪽   ·   '+k0,9,True,b.muted,258)
  for i,(vv,nn) in enumerate(rr):
   x=30+i*66;b.t(x,y-8,f'{vv:02}권 {nn}쪽',9,True,b.teal,62);links[-1].append((fitz.Rect(x,y-19,x+62,y-4),vv,nn))
  idx=(u*6+j)//27;b.t(520,y-8,f'색인 {idx+1}쪽',9,True,b.muted,49) if k!=k0 else None
  links[-1].append((fitz.Rect(305,y-19,568,y-4) if k==k0 else fitz.Rect(510,y-19,570,y-4),v if k==k0 else 0,n if k==k0 else idx+1))
  y+=25
 b.c.showPage()
b.c.save()
with fitz.open('openbody.pdf') as body:
 new=fitz.open();new.insert_pdf(old,to_page=11,links=False);new.insert_pdf(body)
 new.set_toc(old.get_toc())
 for i,p in enumerate(new):
  if i<12:
   for l in old[i].get_links():p.insert_link(l)
  else:
   for r,v,n in links[i-12]:
    l={'from':r,'kind':fitz.LINK_GOTOR if v else fitz.LINK_GOTO,'page':n-1,'to':fitz.Point(0,0)}
    if v:l['file']=files[str(v)]
    p.insert_link(l)
 new.save('openbook.pdf',deflate=True,garbage=4)
print(len(used))




