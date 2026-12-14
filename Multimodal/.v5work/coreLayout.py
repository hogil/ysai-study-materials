from moreCoreRender import *
from functools import lru_cache
import json
figs.update({'GenCeption':(4,22),'DiT':(3,25),'VAE':(3,24),'OpenVLA':(11,16),'VLA':(11,17),'Explicit Memory':(13,9),'Object Motion':(3,52),'Action Expert':(11,18),'MosaicMem':(13,25),'Video DiT':(11,33),'Fast WAM':(11,34)})
for k in ('GameNGen','POPE','Image Editing Backbone'):
 if k in figs and k=='GameNGen':figs.pop(k)
# Each entry remains indivisible. Pick adjacent groups and type sizes with a page-wide cost for undersized labels or widows.
@lru_cache(None)
def wrap(k,z):
 return [(label,b.wrap(t,z,538 if not label else 499)) for label,t in paras[k]]
@lru_cache(None)
def baseheight(k,z):
 return 48+sum(4+len(l)*z*1.395 for label,l in wrap(k,z))+(24 if k in figs else 0)
N=len(flat)
def plan(z,g):
 base=sum(baseheight(k,z) for k in g);pics=sum(k in figs for k in g)
 if base+pics*164>775:return
 im=min(275,(775-base)/pics) if pics else 0
 filled=base+im*pics;empty=775-filled
 cost=1.4+((z-11.2)**2)*.34+((max(0,215-im)/70)**2)*pics*.42+1.2*(empty/220)**2
 return cost,z,im,empty
plans={N:(0,[])}
for i in range(N-1,-1,-1):
 best=float('inf')
 for j in range(i+1,min(N,i+6)+1):
  if j not in plans:continue
  g=flat[i:j]
  for z in [11.65,11.4,11.2,11,10.8,10.6,10.4,10.2,10,9.8]:
   res=plan(z,g)
   if not res:continue
   cost=res[0]+plans[j][0]
   if cost<best:plans[i]=(cost,[(g,*res[1:])]+plans[j][1]);best=cost
assert 0 in plans
pages=plans[0][1];groups=[g for g,z,im,empty in pages]
print('layout',len(groups),min(z for _,z,_,_ in pages),max(e for *_,e in pages),sum(len(g) for g in groups))
total=12+len(groups)
detail={k:13+i for i,g in enumerate(groups) for k in g}
(root/'detail.json').write_text(json.dumps(detail,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':
 b.H=850
 src=Path('render_opt.py').read_text(encoding='utf-8-sig')
 code=src[src.index('b.c=b.canvas'):src.index('pictures=')].replace("'optimized_base.pdf'","str(root/'base.pdf')").replace('/ 66','/ {total}').replace('‘보충’은 이해를 위한 추가 설명입니다.','원리와 적용 예시는 이해를 돕는 보충 해설입니다.')
 exec(code)
 cache={}
 for i,(g,z,imh,blank) in enumerate(pages):
  pg=13+i;L=[];links.append(L)
  toc.append([2,g[0]+' – '+g[-1],pg])
  b.t(26,30,'OPEN BOOK     /     '+g[0]+'   –   '+g[-1],11.7,True,b.teal,455);b.t(510,30,f'{pg} / {total}',11,True,b.ink,64)
  y=61;gap=min(12,blank/len(g))
  for k in g:
   en,ko,_,refs=D[k];pri=k in priority
   if pri:toc.append([3,k,pg])
   b.box(24,y-17,552,24,'#FAEBDE' if pri else '#E7F3F3')
   b.t(30,y,en,12.4,True,b.rust if pri else b.ink,359);b.t(395,y,ko,10.8,True,b.teal,175)
   y+=20
   if k in figs:
    v,n=figs[k];p,rect=pic(v,n)
    if (v,n) not in cache:
     pm=p.get_pixmap(clip=rect,matrix=fitz.Matrix(2,2))
     cache[v,n]=ImageReader(io.BytesIO(pm.tobytes('png')))
    w=min(535,imh*rect.width/rect.height)
    b.c.drawImage(cache[v,n],(600-w)/2,b.H-y-imh+7,w,imh,preserveAspectRatio=True)
    L.append((fitz.Rect(29,y-7,571,y+imh+10),v,n))
    y+=imh
    ppt=re.search(r'PPT\s+(\d+)',p.get_text())
    b.t(31,y+6,f'강의 그림    {v:02}권 {n}쪽   /   '+('PPT '+ppt[1]+'   ·   ' if ppt else '')+k,9.1,True,b.muted,535)
    y+=24
   for lab,ll in wrap(k,z):
    y+=4
    if lab:b.t(31,y,lab,9.5,True,b.teal)
    for line in ll:
     b.t(69 if lab else 30,y,line,z,False,b.ink if not lab else '#263F4D',500 if lab else 540);y+=z*1.395
   y+=1
   for m,(v,n) in enumerate(refs):
    x=30+65*m;b.t(x,y,f'{v:02}권 {n}쪽',9.1,True,b.teal,60);L.append((fitz.Rect(x,y-10,x+60,y+4),v,n))
   lab=next((t for t in tags[k] if t[0] in 'TV'),'')
   if lab:b.t(306,y,'관련 전사  W'+lab[1:]+('  (v2)' if lab[0]=='V' else ''),9,False,b.muted,182)
   elif any(t.startswith('P') for t in tags[k]):b.t(306,y,'강의자료 대조',9,False,b.muted)
   b.t(511,y,f'색인 {quick[k]}쪽',9.4,True,b.teal,60)
   L.append((fitz.Rect(504,y-11,571,y+4),0,quick[k]))
   y+=27+gap
  assert y<838,(pg,y)
  b.c.showPage()
 b.c.save()
 with fitz.open(root/'base.pdf') as d:
  d.set_toc(toc)
  for p,ls in zip(d,links,strict=True):
   for rect,v,n in ls:
    l={'from':rect,'kind':fitz.LINK_GOTOR if v else fitz.LINK_GOTO,'page':n-1,'to':fitz.Point(0,0)}
    if v:l['file']=files[str(v)]
    p.insert_link(l)
  d.save(root/'00_Term_Index_and_Glossary.pdf',garbage=4,deflate=True)
 print('links',sum(map(len,links)))

