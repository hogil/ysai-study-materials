from optimized277 import *
from reportlab.lib.utils import ImageReader
b.c=b.canvas.Canvas('optimized_base.pdf');b.i=b.n=0
b.c.setTitle('Multimodal | Open Book • 기술 용어와 판단 근거')
toc=[];links=[];quick={};detail={k:u+13 for u,g in enumerate(groups) for k in g}
for u in range(12):
 g=flat[u*len(flat)//12:(u+1)*len(flat)//12];b.H=850;b.c.setPageSize((600,850))
 if not u:toc.append([1,'기술 용어 색인',1])
 toc.append([2,g[0]+' – '+g[-1],u+1]);L=[];links.append(L)
 b.t(26,32,'MULTIMODAL     /     OPEN BOOK',10,True,b.teal)
 b.t(26,66,'기술 용어 색인',21,True);b.t(201,64,g[0]+'   –   '+g[-1],12,True,b.teal,295)
 b.t(526,64,f'{u+1} / 66',10,True,b.ink)
 b.t(26,94,f'주황색은 복습 자료·전사·예시문제를 대조해 고른 우선 복습 용어 {len(priority)}개입니다.  ‘보충’은 이해를 위한 추가 설명입니다.',9.5,False,b.muted,547)
 b.box(24,112,552,25,b.ink)
 for x,t in [(31,'English'),(211,'한국어'),(340,'해설'),(383,'관련 교재  ·  권 / PDF 쪽수')]:b.t(x,129,t,10,True,'#FFFFFF')
 for j,k in enumerate(g):
  quick[k]=u+1;en,ko,_,rr=D[k];y=157+j*28
  if j%2==0:b.box(24,y-17,552,26,'#F0F5F6')
  if k in priority:b.box(24,y-15,3,21,b.rust)
  b.t(31,y,k,10.2,True,b.rust if k in priority else b.ink,176);b.t(211,y,ko,9.8,False,b.ink,125)
  b.t(340,y,f'{detail[k]}쪽',10,True,b.teal);L.append((fitz.Rect(25,y-16,378,y+7),0,detail[k]))
  for a,(v,n) in enumerate(rr):
   x=382+a*48;b.t(x,y,f'{v:02}권 {n}쪽',9,True,b.teal,46);L.append((fitz.Rect(x,y-14,x+46,y+6),v,n))
 b.t(26,831,f'{len(flat)}개 용어    /    용어를 누르면 해설로, 권과 쪽수를 누르면 해당 강의 교재로 이동합니다.',9,False,b.muted);b.c.showPage()
toc.append([1,'기술별 원리와 적용 조건',13])
pictures={18:(10,23),30:(10,22),46:(10,21),50:(10,24),58:(9,29),43:(10,36),20:(10,9)}
for u,g in enumerate(groups):
 k0=sel[u];v,n=pictures.get(13+u,D[k0][-1][0]);p=docs[v][n-1];rect=fitz.Rect(p.get_image_info()[0]['bbox'])
 pic=p.get_pixmap(clip=rect,matrix=fitz.Matrix(1.7,1.7));pic.save(f'optSlide{u}.png')
 L=[];links.append(L);toc.append([2,g[0]+' – '+g[-1],u+13])
 dense=u+13 in (35,41,47,62)
 spacing=1.33 if dense else 1.39
 def body(k):return [' '.join(content[k])] if dense else content[k]
 z=11.35
 def lines(s):return b.wrap(s,z,538)
 def height():return sum((45 if dense else 53)+len(b.wrap(examples[k],z-.25,503))*(z-.25)*1.36+sum(len(lines(t))*z*spacing for t in body(k)) for k in g)+70
 while height()>850 and z>10.2:z-=.2
 imh=min(285,max(164,850-height()-28));h=height()+imh+28;b.H=h;b.c.setPageSize((600,h))
 b.t(27,30,'OPEN BOOK     /     '+g[0]+'   –   '+g[-1],12,True,b.teal,460);b.t(512,30,f'{13+u} / 66',11,True,b.ink)
 y=62
 for k in g:
  en,ko,_,refs=D[k];pri=k in priority
  b.box(24,y-17,552,23,'#F9EBDD' if pri else '#E7F3F3')
  b.t(30,y,en,11.8,True,b.rust if pri else b.ink,359);b.t(395,y,ko,10.4,True,b.teal,175);y+=22
  for text,color in zip(body(k),[b.ink,'#69412E']):
   for line in lines(text):b.t(30,y,line,z,False,color,540);y+=z*spacing
  b.t(30,y,'보충',9.1,True,b.teal)
  for line in b.wrap(examples[k],z-.25,503):
   b.t(62,y,line,z-.25,False,'#244A56',503);y+=(z-.25)*1.36
  if k==k0:
   w=min(530,imh*rect.width/rect.height)
   b.c.drawImage(f'optSlide{u}.png',(600-w)/2,h-y-imh,w,imh,preserveAspectRatio=True)
   y+=imh+28;b.t(30,y-11,f'강의 그림   {v:02}권 {n}쪽    /    {k}',9,True,b.muted,465)
   L.append((fitz.Rect(30,y-imh-27,560,y-8),v,n))
  y+=4
  for a,(vv,nn) in enumerate(refs):
   x=30+a*65;b.t(x,y,f'{vv:02}권 {nn}쪽',9,True,b.teal,61);L.append((fitz.Rect(x,y-10,x+61,y+5),vv,nn))
  lab=next((s for s in tags[k] if s[0] in 'TV'),'')
  if lab:b.t(314,y,'전사 대조  W'+lab[1:]+('  (v2)' if lab[0]=='V' else ''),9,False,b.muted,181)
  elif any(t.startswith('P') for t in tags[k]):b.t(314,y,'강의자료 대조',9,False,b.muted)
  b.t(511,y,f'색인 {quick[k]}쪽',9.4,True,b.teal,59);L.append((fitz.Rect(504,y-11,571,y+5),0,quick[k]));y+=19 if dense else 27
 b.c.showPage()
b.c.save()
with fitz.open('optimized_base.pdf') as d:
 d.set_toc(toc)
 for p,ls in zip(d,links,strict=True):
  for rect,v,n in ls:
   l={'from':rect,'kind':fitz.LINK_GOTOR if v else fitz.LINK_GOTO,'page':n-1,'to':fitz.Point(0,0)}
   if v:l['file']=files[str(v)]
   p.insert_link(l)
 d.save('optimized.pdf',garbage=4,deflate=True)
