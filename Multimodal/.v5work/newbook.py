from assemble import *
import random
def chapter(j):
 rows=b.data(j)
 groups=every(j,rows)
 path=stage/(f'{j:02}_'+b.names[j]+'.pdf')
 b.i=j;b.n=0;b.c=b.canvas.Canvas(str(path),pagesize=(600,850),pageCompression=1)
 c=b.c;c.setTitle(f'{j:02}   '+b.titles[j]);c.setAuthor('Multimodal')
 b.page('차례');b.mark('차례','index')
 b.t(36,96,f'{j:02}',30,True,b.teal);b.t(96,96,b.titles[j],24,True)
 b.t(36,128,'제목을 누르면 해당 주제의 첫 페이지로 이동합니다.',11,False,b.muted)
 y=172;step=min(44,442/len(rows));dest=2
 for k,(r,g) in enumerate(zip(rows,groups),1):
  b.t(38,y,'%02d'%k,12,True,b.teal);b.t(76,y,r[1],12.5,True,b.ink,430);b.t(530,y,dest,11,True,b.muted)
  c.linkRect('',f's{k}',(35,850-y-7,564,850-y+16),relative=0,thickness=0);y+=step;dest+=1+len(g)
 b.box(36,639,528,153,b.soft);b.t(53,668,'그림과 설명을 함께 읽는 방법',13,True,b.teal)
 b.para(695,'PPT 번호는 강의자료 원본의 쪽수입니다. 그림이 여러 장이면 위에서 아래로, 같은 줄에서는 왼쪽부터 읽으세요. 전사 위치는 자동 변환한 강의 기록을 기준으로 하며, 이해를 돕는 예시와 계산을 함께 담았습니다.',11.5,490,53)
 b.t(53,774,'단원 문제와 서술형 해설     '+str(dest)+'쪽부터',11,True,b.teal)
 c.linkRect('','quiz',(36,55,564,98),relative=0,thickness=0)
 for k,(r,g) in enumerate(zip(rows,groups),1):
  ps,title,ref,body,guide,yes,no,why,q,ans=r
  lead=b.lead.get(j,[]);p=lead[k-1] if k<=len(lead) and lead[k-1] in ps else next(a for a in ps if a not in b.skip[j])
  if j==3 and k==1:p=3
  if j==4 and k==1:p=4
  b.page(f'{j:02}   /   {k:02}     핵심 원리');b.mark(title,f's{k}')
  b.t(36,79,title,19,True);b.t(36,103,src(ref),10,True,b.teal,431);b.t(491,103,'PPT   '+str(p),10,True,b.muted)
  if (j,p) in b.zooms:
   rect,caption,desc=b.zooms[j,p];im=Image.open(f'{j}_{p}.jpg');im=im.crop(tuple(round(v*([im.width,im.height]*2)[l]) for l,v in enumerate(rect)))
   f=f'close{j}_{p}.png';im.save(f);photo(f,36,118,528,265)
   b.t(38,403,'부분 확대   /   '+caption,10,True,b.teal)
  else:photo(f'{j}_{p}.jpg',36,117,528,293)
  y=b.para(442,clean(body),12.9,520,39,limit=155)
  y=max(529,y+6);b.box(36,y,528,753-y,b.soft);b.t(51,y+25,'그림을 따라가며 확인하기',11.5,True,b.teal)
  end=b.para(y+49,clean(guide),12,492,51,limit=753-y-41)
  if end>770:print('over',j,k,end)
  b.t(38,785,'핵심 질문    '+q,11.6,True,b.rust,521)
  for d in g:
   render(j,k,d)
  if j==14:pass
 b.page('참과 거짓    /    연습문제');b.mark('참과 거짓','quiz');b.t(36,80,'참과 거짓을 판단하세요',21,True)
 b.t(36,105,'거짓인 문장은 어떤 표현을 바꾸면 참이 되는지 적어 보세요.',11,False,b.muted)
 y=145;pool=[(k,u,r[u]) for k,r in enumerate(rows,1) for u in (5,6)];random.Random(j).shuffle(pool)
 for a,(_,_,s) in enumerate(pool,1):
  if y+len(b.wrap(s,12,470))*19>803:b.page('참과 거짓    /    연습문제');y=83
  b.t(36,y,'%02d'%a,11,True,b.teal);y=b.para(y,s,12,465,73)+14
 for a in range(0,len(rows),2):
  b.page('정답과 해설');b.t(36,78,'정답 근거와 서술 연습',20,True)
  if a==0:b.mark('정답과 서술 연습','key')
  for u0,r in enumerate(rows[a:a+2]):
   y=118+u0*348;b.t(36,y,f'{a+u0+1:02}    '+r[1],13,True,b.teal)
   c.linkRect('',f's{a+u0+1}',(36,850-y-5,564,850-y+15),relative=0,thickness=0)
   for u in [5,6]:
    number=next(l for l,(k,v,_) in enumerate(pool,1) if k==a+u0+1 and u==v)
    y+=30;b.t(38,y,f'{number:02}   '+('참' if u==5 else '거짓'),11,True,b.teal if u==5 else b.rust)
    y=b.para(y,r[5] if u==5 else r[7],11.4,450,104,limit=65)-6
   y+=24;b.box(36,y,528,118+u0*348+312-y,b.soft);end=b.para(y+23,r[8],11.8,498,50,True,limit=45);b.para(end+6,r[9],11.4,498,50,limit=118+u0*348+312-end-2)
 missing=sorted(set(range(1,len(glob.glob(f'{j}_*.jpg'))+1))-{p for g in groups for d in g for p in d[0]})
 if missing:
  for a in range(0,len(missing),2):
   b.page('원본 자료    /    표지와 구분 슬라이드')
   if a==0:b.mark('원본 자료','appendix')
   for o,p in enumerate(missing[a:a+2]):
    b.t(38,76+374*o,'강의자료   /   PPT '+str(p),11,True,b.teal)
    photo(f'{j}_{p}.jpg',36,87+374*o,528,332)
 c.save()
if __name__=='__main__':
 for j in map(int,sys.argv[1:]):chapter(j)

