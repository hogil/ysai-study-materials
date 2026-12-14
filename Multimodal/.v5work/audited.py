exec(open('completeopen.py',encoding='utf8').read().split('b.c=b.canvas')[0])
from claims import R,S
from collections import Counter
import csv
def linesof(p):return Path(p).read_text(encoding='utf-8-sig').strip().splitlines()
omit=set(map(int,'3 8 19 27 32 33 38 53 61 89 92 93 97 100 101 104 110 112 115 119 121 122 125 126 127 128 129 142 147 155 165 175 185 186 191 199 201 202 215 218 224 233 235 236 238 249 267 287 288 290 291 303'.split()))
priority=set('Action Chunking|Action Expert|Actor–Critic|Aligned RoPE|ASG|Asymmetric Mask|Audio Cross-Attention|Autoregressive Model|Bellman Equation|BLIP-2|Causal Attention|CFG|CG|CLIP|Conditional Flow Matching|Conic Reflow|ControlNet|Contrastive Learning|Cross-Attention|CycleSync|Data Curation|Diffusion Forcing|Diffusion Model|DiT|DPO|Euler Method|Explicit Memory|Exposure Bias|Fast WAM|First-Frame Tiling|Flamingo|Flow Matching|Forward Dynamics|GenCeption|HARIVO|IDM|ImageWAM|Implicit Memory|Inflation|JAM-Flow|Joint Training|Joint Generation|KV Cache|LLaVA|MDN|MDP|MosaicMem|Motion-Aware Loss|M-RoPE|Object Hallucination|PhysWorld|POPE|PRoPE|Q-Former|Reflow|RL Token|RoPE|Self-Forcing|SigLIP|Stable Diffusion|Syncphony|Teacher Forcing|Temporal Super-Resolution|Token Budget|Token Merging|Transfusion|UniPi|UPDP|VAE|Velocity Field|Visual Instruction Tuning|VLA|VLM|WAM|WarpLatent|World Model|π0'.split('|'))
review={};fix={}
for j in range(1,5):
 for l in linesof(f'review{j}.txt'):
  i,*refs=l.split();review[int(i)]=refs
 if Path(f'fix{j}.txt').exists():
  for l in linesof(f'fix{j}.txt'):
   i,n,new=l.split('|',2);fix[int(i),int(n)]=new
review.update({87:['1331','x','2500'],102:['2796','x'],196:['x','567','x','x']})
assert len(review)==324
def sortkey(k):return re.sub('[^a-z0-9]','',k.lower().replace('π','pi'))
def source(x):
 if x=='x':return '보충 해설','',''
 if x=='h':return '예시 근거','기말고사 힌트 1쪽','UniPi 및 영상 토큰 관련 예시와 해설'
 tag,excerpt=S[int(x)]
 return ('강의자료' if tag[0]=='P' else '전사 대조',tag,excerpt)
groups=[[] for _ in range(54)];audit=[];content={};tags={}
for i,k in enumerate(keys):
 rows=[r for r in R if r[0]==i];assert len(rows)==len(review[i]),(i,len(rows),review[i])
 parts=[[],[]];tags[k]=[]
 for num,(row,x) in enumerate(zip(rows,review[i]),1):
  assert row[1]==k
  if i in omit or i in [4,7,10,12,26,34,35,43,58,64,67,70,75,76,78,80,164] or x in '1599 2103 1252a 1609 1552 495 1810 1849 2370 2273 1053 839 1528 2297 2140a'.split():x='x'
  x={ (0,1):'x',(17,1):'2400',(17,2):'2271',(26,1):'x',(31,1):'2497',(40,1):'2459',(45,1):'2659',(45,3):'2660',(58,1):'2659',(60,1):'2635',(74,1):'2651',(74,2):'x',(75,1):'2170',(78,1):'2630',(105,1):'923',(111,1):'912',(139,1):'2668',(163,1):'2661',(178,1):'2449',(181,1):'2511',(208,1):'2658',(212,1):'2140',(240,1):'2672',(314,2):'2642',(322,1):'571'}.get((i,num),x)
  if i<=242 and x.isdigit() and int(x)<2442:
   w=int(S[int(x)][0].split()[0][1:])
   if w!=15 and not any(w==(7 if j in [5,6] else j+1) for j,n in D[k][-1]):x='x'
  text=fix.get((i,num),row[3])
  if (i,num) in fix and text!=row[3]:x='x'
  typ,tag,ex=source(x)
  if tag and tag not in tags[k]:tags[k].append(tag)
  parts[row[2]].append(text)
  audit.append([k,13+i//6 if i not in omit else '',num,'색인 제외' if i in omit else '수정' if text!=row[3] else '유지',row[3],text if i not in omit else '',typ,tag,ex])
 if i in omit:continue
 groups[i//6].append(k);content[k]=[' '.join(g) for g in parts]
for l in linesof('addcurrent.txt'):
 k,name,ko,ref,x,s,a=l.split('|');D[k]=[k+' · '+name,ko,s,[list(map(int,ref.split('.')))]]
 u=max(i for i,g in enumerate(groups) if sortkey(g[0])<=sortkey(k))
 if k=='Token Budget':u=48
 if k=='UPDP':u=49
 groups[u].append(k);groups[u].sort(key=sortkey)
 tags[k]=[source(x)[1]];content[k]=[s,a]
 for n,txt in enumerate([s,*re.split(r'(?<=다\.)\s+',a)],1):audit.append([k,13+u,n,'추가','',txt,*source(x if n==1 else 'x')])
flat=sum(groups,[]);assert flat==sorted(flat,key=sortkey),[(x,y) for x,y in zip(flat,flat[1:]) if sortkey(x)>sortkey(y)]
print(len(flat),len(priority&set(flat)),Counter(x[6] for x in audit),len(fix))
print([(u,sel[u]) for u,g in enumerate(groups) if sel[u] not in g])

