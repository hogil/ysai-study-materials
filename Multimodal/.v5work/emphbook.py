from assemble import *
import random
stage=Path('emphasis');stage.mkdir(exist_ok=True)
def read(f):return Path(f).read_text(encoding='utf-8-sig').strip()
plus=dict(l.split('|',1) for l in read('lectureplus.txt').splitlines())
questions={}
for j in range(1,16):
 for l in read(f'q{j}.txt' if j<15 else 'adjustq.txt').splitlines():
  if not l.strip():continue
  p,key,v=l.split('|',2)
  a,c=map(int,p.split()) if j==15 else (j,int(p))
  questions[a,c]=(key,*v.rsplit('|',1))
times={2:'3 00:10 4 02:12 5 03:10 6 04:20 8 06:14 9 06:51 11 09:10 12 10:35 14 12:29 15 14:27 17 18:16 19 21:53 23 24:49 25 27:56 28 32:18 31 33:34 34 36:08 36 37:45 38 39:22 39 40:34 42 42:39 43 45:05 46 47:45·57:24·59:44 47 1:02:24 48 1:03:33 49 1:05:20 51 1:07:07 53 1:10:00 54 1:12:00',14:'7 00:00 10 01:07 11 02:28 12 03:41 13 05:05 15 06:22 16 07:21 17 08:42 18 10:00 19 12:33 20 14:05 21 14:58 22 16:22 23 17:41 25 19:12 26 20:32 28 21:55 30 22:41 31 23:23 33 25:05 34 26:33 35 28:27 36 29:28 37 30:08 38 31:52 39 34:30 40 35:28 41 36:44 42 38:13 43 39:37 44 40:22 45 41:43 47 42:46 48 44:20 50 46:07 52 47:32 53 48:48 54 49:37 55 50:18 57 52:29 59 54:20 60 55:07'}
def stamp(j,p,r):
 if j in times:
  s=times[j].split();t=[v for k,v in zip(s[::2],s[1::2]) if int(k)<=p]
  return src(f'관련 구간  W{j+1} '+t[-1]) if t else '강의자료'
 return src({(9,9):'관련 구간  W10 26:54, 35:23',(10,17):'관련 구간  W11 39:11, 41:34'}.get((j,p),r))
def start(j):
 global path,heights
 heights=[];path=stage/f'{j:02}_{b.names[j]}.pdf'
 b.i=j;b.n=0;b.c=b.canvas.Canvas(str(path.with_suffix('.tmp')),pagesize=(600,1800),pageCompression=1)
 b.c.setTitle(path.stem.replace('_',' '));b.c.setAuthor('Multimodal')
def page(tag,title):
 b.n+=1;b.c.translate(0,950)
 b.t(36,27,f'{b.i:02}    {b.names[b.i].replace("_"," ").upper()}     /     {tag}',10,True,b.teal,480)
 b.t(536,27,f'{b.n:03}',10,True,b.muted)
 b.t(36,58,title,18,True)
 return 79
def end(y):
 assert y<1770
 heights.append(y+12);b.c.showPage()
def save():
 with_path=path.with_suffix('.tmp')
 b.c.save()
 with fitz.open(with_path,filetype='pdf') as doc:
  for p,h in zip(doc,heights):p.set_cropbox(fitz.Rect(0,0,600,h))
  doc.save(path,garbage=3,deflate=True)
 print(path,len(heights),round(max(heights)),flush=True)
def pic(y,f):
 with Image.open(f) as im:h=min(352,521*im.height/im.width+7)
 photo(str(f),36,y,528,h);return y+h+22
def qa(y,q,a,label='서술형',ans='모범답안'):
 h=len(b.wrap(label+'    '+q,12,502,True))*18.72
 b.box(36,y-10,528,h+11,b.soft)
 y=b.para(y+7,label+'    '+q,12,502,48,True,b.teal)
 return b.para(y+14,ans+'    '+a,11.8,518,40)+3
def tf(y,v,label='참·거짓'):
 k,q,a=v;assert k in 'OX' and len(k)==1
 return qa(y,q,a,label,'정답   '+('참 (O)' if k=='O' else '거짓 (X)'))
def multi(n,items):
 y=page('복수 선택',f'{n}. 다음 중 참인 것을 모두 고르시오.')
 if n==1:y=b.para(y,'고른 보기마다 참이면 +1점, 거짓이면 -1점입니다. 고르지 않은 보기는 0점이며 문항별 최저 점수는 0점입니다. 정답 개수는 문항마다 다를 수 있습니다.',11,col=b.muted)+9
 for i,(k,s,a) in enumerate(items,1):y=b.para(y,f'{i})   '+s,12)+6
 keys=', '.join(str(i) for i,v in enumerate(items,1) if v[0]=='O')
 b.box(36,y-9,528,30,b.soft);b.t(48,y+11,'정답    '+keys,13,True,b.teal);y+=44
 for i,(k,s,a) in enumerate(items,1):
  b.t(40,y,f'{i})  '+('참' if k=='O' else '거짓'),11,True,b.teal if k=='O' else b.rust,47)
  y=b.para(y,a,11.6,465,95)+7
 end(y)
additions={}
for f in ('earlyextra','moreextra','flowextra'):
 if Path(f+'.txt').exists():
  for line in read(f+'.txt').splitlines():
   if line.strip():
    key,body=line.split('|',1);additions[tuple(map(int,key.split()))]=body
facts={
 (1,13,0):'관측한 두 연차 사이의 연봉을 추정하는 것은 보간(Interpolation)이고, 관측 범위 밖을 예측하는 것은 외삽(Extrapolation)이다.',
 (1,16,0):'분류 모델은 입력에 맞는 범주를 고르고, 생성 모델은 학습한 분포를 바탕으로 새로운 표본을 만든다.',
 (1,40,0):'스타일 조건을 지나치게 강하게 적용하면 색과 질감뿐 아니라 원래 인물의 얼굴이나 형태까지 달라질 수 있다.',
 (2,11,0):'Flow Matching은 현재 위치와 시각을 입력받아 그 순간의 속도를 예측하고, 생성할 때는 이 속도를 시간에 따라 누적해 샘플을 옮긴다.',
 (2,15,0):'위치는 지금 어디에 있는지를 나타내고, 속도는 단위 시간에 위치가 얼마나 변하는지를 나타낸다.',
 (2,18,0):'같은 시각과 위치를 지나는 경로 중 더 자주 관측되는 경로의 속도가 조건부 평균에 더 큰 영향을 준다.',
 (2,19,0):'표본별 속도의 제곱 오차를 줄이면 현재 위치와 시각에서의 조건부 평균 속도를 배우므로, 가능한 경로를 매번 전부 계산할 필요가 없다.',
 (2,29,0):'CFG는 같은 시각과 위치에서 조건을 넣고 뺀 두 예측의 차이를 이용해 조건이 생성 방향에 미치는 영향을 키운다.',
 (8,9,0):'첫 프레임을 여러 시점에 공통으로 제공하면 물체의 처음 위치와 모양을 계속 참조할 수 있어 동작의 일관성이 높아진다.',
 (9,4,0):'오디오와 영상의 초당 토큰 수가 다르면 토큰 번호를 실제 시간으로 환산해야 같은 순간의 소리와 동작을 연결할 수 있다.',
 (9,4,1):'소리의 종류가 맞아도 사건의 시작과 끝이 화면 속 동작과 어긋나면 시간 동기화에 실패한 것이다.',
 (9,9,0):'ASG와 CFG는 모두 같은 중간 상태에서 조건의 영향이 다른 두 예측을 비교해 조건이 만든 변화만 강화한다.',
 (9,9,1):'ASG는 소리가 들어온 시점에 달라지는 동작의 예측을 강화하므로 입이 열리거나 발이 닿는 순간이 소리와 더 잘 맞을 수 있다.',
 (10,17,0):'LLaVA의 2단계 학습에서는 비전 인코더를 고정하고 투영기와 언어 모델을 함께 조정해 질문에 필요한 시각 정보를 읽는 법을 배운다.',
 (10,17,1):'패치별 시각 정보와 질문을 함께 처리하면 개별 물체를 구별할 단서가 늘지만 가려진 물체까지 항상 정확하게 세는 것은 아니다.'}
def highlight(y,s):
 h=len(b.wrap(s,12,478,True))*18.72
 b.c.setFillColor(b.HexColor(b.teal));b.c.rect(36,850-y-h+7,3,h+1,stroke=0,fill=1)
 b.t(47,y+5,'핵심',11,True,b.teal)
 return b.para(y+5,s,12,478,85,True,b.teal)
def chapter(j):
 start(j);rows=b.data(j);groups=every(j,rows);seen=set()
 y=page('차례',b.titles[j]);b.mark('차례','index')
 y=b.para(y,'제목을 누르면 해당 주제로 이동합니다. 강의 전사 표시는 설명에 활용한 녹음의 관련 구간입니다. 시간은 해당 논의를 찾기 위한 대략적인 시작점입니다.',11,col=b.muted)+12
 for k,t in enumerate([r[1] for r in rows]+['복수 선택 연습과 풀이'],1):
  b.t(40,y,k,12,True,b.teal);b.t(74,y,t,13,True,w=486)
  b.c.linkRect('',str(k),(36,850-y-6,565,850-y+14),relative=1,thickness=0);y+=31
 end(y)
 for k,((ps,title,ref,body,guide,yes,no,why,q,ans),g) in enumerate(zip(rows,groups),1):
  lead=b.lead.get(j,[]);p=lead[k-1] if k<=len(lead) and lead[k-1] in ps else next(a for a in ps if a not in b.skip[j])
  y=page('핵심 원리',f'{k}. {title}');b.mark(title,str(k))
  b.t(36,y,f'PPT   {p}     /     '+stamp(j,p,ref),10,False,b.muted)
  f=Path(f'close{j}_{p}.png')
  y=pic(y+10,f if (j,p) in b.zooms and f.exists() else f'{j}_{p}.jpg')
  y=b.para(y,body)+6;y=b.para(y,guide,11.7,col=b.teal)+13
  y=b.para(y,ans)+6
  end(highlight(y,yes))
  for pp,h,r,parts,idx in g:
   p=pp[0];seen.add(p)
   y=page('강의 해설',h+('  ·  계속' if idx else ''))
   b.t(36,y,f'PPT   {p}     /     '+stamp(j,p,r),10,False,b.muted)
   crops=sorted(glob.glob(f'../textbook_v4/figures/{j:02}_p{p:02}_crop*.png'))
   y=pic(y+10,crops[0] if idx and crops else f'{j}_{p}.jpg')
   if j==14 and p in reviews:
    cj,cp,_=reviews[p];b.t(36,y,f'관련 원본    {int(cj):02}    /    PPT   {cp}',10,True,b.teal);y=pic(y+9,f'{cj}_{cp}.jpg')
   extra=plus.pop(f'{j} {p}',None)
   if (j,p)==(2,11):
    extra+=' 예를 들어 1초 동안 위치 2에서 8까지 직선으로 일정하게 움직이면 0.5초의 위치는 5이고 속도는 초당 6이다. 학습할 때는 위치 5와 시각 0.5를 주고 속도 6을 맞히게 한다. 생성할 때는 도착점을 모르므로 예측한 속도로 0.1초만큼 전진해 5.6으로 옮긴 뒤 그 자리에서 속도를 다시 묻는다.'
   if (j,p)==(2,19):
    parts=['왼쪽의 속도장(Velocity Field)은 지금 이 위치에서 어느 쪽으로 얼마나 움직일지를 알려 준다. 학습할 때는 도착할 표본까지 알고 있어 각 경로의 속도를 계산할 수 있지만, 새 그림을 만들 때는 도착점이 아직 정해져 있지 않다. 그래서 같은 시각과 위치에 여러 경로가 겹치면 그곳에서 공통으로 사용할 속도를 배워야 한다.']
   if (j,p) in additions and not idx:parts=parts+[additions[j,p]]
   key,q,why=questions[j,p]
   fact=facts.get((j,p,idx),q if key=='O' else why)
   for s in parts+([extra] if extra else []):
    if key=='O' and s==parts[-1] and why not in s and len(''.join(parts))<190 and not extra and (j,p,idx) not in facts:s+=' '+why
    y=b.para(y,s)+6
   end(highlight(y,fact))
 b.mark('복수 선택 연습',str(len(rows)+1))
 rng=random.Random(j);n=len(rows)
 blocks=[2]*(n//2)+[1]*(n%2)
 counts=blocks.copy()
 if n%2:counts[-2],counts[-1]=1,2
 else:counts[:2]=[1,3]
 pos=0;neg=3 if n%2==0 else 2
 for i,(ntrue,nfalse) in enumerate(zip(blocks,counts)):
  ids=[(m,True) for m in range(pos,pos+ntrue)]+[(m%n,False) for m in range(neg,neg+nfalse)]
  assert len(set(m for m,_ in ids))==len(ids)
  pos+=ntrue;neg+=nfalse;items=[]
  for m,ok in ids:
   r=rows[m]
   items.append(('O',r[5],r[9]) if ok else ('X',r[6],r[7]))
  rng.shuffle(items);multi(i+1,items)
 missing=sorted(set(range(1,len(glob.glob(f'{j}_*.jpg'))+1))-seen)
 for a in range(0,len(missing),2):
  y=page('부록','표지와 전환 슬라이드')
  for p in missing[a:a+2]:
   b.t(36,y,f'PPT   {p}',10,True,b.teal);y=pic(y+8,f'{j}_{p}.jpg')
  end(y)
 save()
def mock():
 start(15)
 for n,block in enumerate(read('exam.txt').split('\n\n'),1):
  items=[]
  for l in block.splitlines():
   j,s,a=l.split('|');items.append((s[0],s[2:],a))
  multi(n,items)
 rows=[(b.data(j)[k-1],u) for j,k,u in [(1,7,6),(2,7,5),(3,4,6),(4,4,5),(5,3,5),(6,3,6),(7,5,5),(8,4,6),(9,5,6),(10,8,5),(11,7,6),(12,4,5),(13,6,5),(14,6,6)]]
 for i in range(0,len(rows),4):
  y=page('참·거짓','각 설명의 참과 거짓을 판단하시오.')
  for m,(r,u) in enumerate(rows[i:i+4],i+1):y=tf(y+12,('O' if u==5 else 'X',r[u],r[9] if u==5 else r[7]),str(m)+'.')
  end(y)
 save()
if __name__=='__main__':
 for j in range(1,15):chapter(j)
 mock();print('unused',plus.keys())

facts.update({(1,int(l.split("|")[0]),0):l.split("|")[1] for l in read("precise.txt").splitlines()})
facts[14,17,0]="조건부 예측에 두 예측의 차이를 w배 더하는 CFG 식에서는 w가 0이면 추가 보정이 사라지고 조건부 예측만 남는다."
