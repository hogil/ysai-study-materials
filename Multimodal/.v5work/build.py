from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from PIL import Image,ImageOps
import glob,os,re,random,sys,fitz
for name,f in [('R','malgun'),('B','malgunbd')]:fm.registerFont(TTFont(name,'C:/Windows/Fonts/'+f+'.ttf'))
names='- Introduction Flow_Matching Video_Models GenCeption World_Models World_Models_RL Forcing Physical_AI Audio_Video VLM VLA RL_Token Memory Final_Review Practice_Exam'.split()
titles=['','멀티모달 생성의 기초','잡음에서 데이터로','시간을 따라 움직이는 영상','생성 모델로 장면 읽기','행동에 반응하는 세계','상상 속에서 정책 학습하기','긴 영상을 이어 만드는 법','영상을 로봇 행동으로','소리와 움직임 맞추기','이미지를 읽고 답하는 모델','장면을 보고 행동하는 로봇','로봇의 정밀 동작 학습','화면 밖의 세계 기억하기','기말 핵심 비교','기말 실전 연습']
ink='#142941'; teal='#006F68'; soft='#EAF5F3'; muted='#465F75'; rust='#A74422'
W,H=600,850
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.roundRect(x,H-y-h,w,h,7,fill=1,stroke=0)
def t(x,y,s,z=12,b=False,col=ink,w=528):
 s=str(s).replace('−','-'); f='B' if b else 'R';z=min(z,w*z/max(.001,fm.stringWidth(s,f,z)))
 if z<8: print('small',i,n,z,s[:40])
 c.setFont(f,z);c.setFillColor(HexColor(col));c.drawString(x,H-y,s)
def wrap(s,z,w,b=False):
 a=[];v='';f='B' if b else 'R'
 for u in s.split():
  if fm.stringWidth((v+' '+u).strip(),f,z)>w and v:a.append(v);v=''
  v=(v+' '+u).strip()
 return a+[v]
def para(y,s,z=12,w=520,x=40,b=False,col=ink,limit=999):
 while len(wrap(s,z,w,b))*z*1.56>limit and z>9:z-=.3
 for v in wrap(s,z,w,b):t(x,y,v,z,b,col,w);y+=z*1.56
 return y
def start(i0):
 global i,c,n,out
 i=i0;n=0;out='../textbook_v5/'+names[i]+'.pdf';c=canvas.Canvas(out,pagesize=(W,H),pageCompression=1);c.setTitle(names[i].replace('_',' ')+'  |  '+titles[i]);c.setAuthor('Multimodal • Study Edition')
def page(tag):
 global n
 if n:c.showPage()
 n+=1;t(36,32,'MULTIMODAL    /    '+names[i].replace('_',' ').upper(),9,True,teal)
 t(400,32,tag,9,True,muted,161);c.setStrokeColor(HexColor('#BFD1D5'));c.line(36,H-43,564,H-43);c.line(36,38,564,38)
 t(36,830,titles[i]+'     /     V5',9,False,muted);t(535,830,f'{n:03}',10,True,teal)
def mark(title,key):
 c.bookmarkPage(key);c.addOutlineEntry(title,key,0)
def fig(p,y,h):
 f=f'{i}_{p}.jpg';a='crop'+f
 if not os.path.exists(a):
  im=Image.open(f);m=im.convert('L').point(lambda x:255 if x<195 else 0);bb=m.getbbox()
  if bb:
   l,u,r,d=bb
   if r-l>600:im=im.crop((max(l-24,0),max(0,u-24),min(im.width,r+24),min(im.height,d+24)))
  im.save(a,quality=94,subsampling=0)
 im=Image.open(a);k=min(514/im.width,(h-12)/im.height);w=im.width*k;hh=im.height*k
 c.setStrokeColor(HexColor('#CFDDE0'));c.roundRect(36,H-y-h,528,h,6,stroke=1,fill=0)
 c.drawImage(a,(W-w)/2,H-y-(h+hh)/2,w,hh)
def data(i):
 rows=[]
 for line in open(f'{i}.txt',encoding='utf-8-sig'):
  if not line.strip():continue
  r=line.strip().split('|');assert len(r)==10,(i,r[:2]);r[0]=list(map(int,r[0].split(',')));rows.append(r)
 return rows
def src(ref):
 return ('강의 전사   ' if 'W8 본문' in ref or re.search(r'\d:\d\d',ref) else '강의자료   ')+ref.replace('슬라이드','PPT')
skip={1:{1,2,4},2:{1,2,57},3:{1,2,48},4:{1},5:{1,2},6:{1},7:{1,2,37,38},8:{1,2,20,37},9:{1,43},10:{1,2,3,8,21,26,32},11:{1,2},12:{1,40},13:{1},14:{1}}
lead={1:[3,13,17,22,26],2:[4,15,23,34,39,48,52],8:[6,9,10,11,15,22,26,27],11:[4,7,9,14,18,21,28,31,35],12:[5,15,21,28,32],13:[4,9,14,17,21,25,28],14:[9,14,18,34,36,41,44,46,47,50,56,58]}
zooms={(9,9):((.22,.28,.78,.615),'정상 경로와 오디오 층을 건너뛴 경로','회색 블록은 양쪽에 남는다. 위쪽의 주황색 연산을 빼면 소리 때문에 달라진 예측을 비교할 수 있다.'),(10,17):((.42,.58,1,.96),'패치 특징이 언어 모델까지 가는 길','그림의 왼쪽 아래에서 출발하자. 시각 특징을 투영한 토큰과 오른쪽 질문 토큰이 같은 언어 모델로 들어간다.'),(10,9):((0,.34,.51,.99),'정답 쌍이 놓인 대각선','한 행에서는 사진에 맞는 설명을, 한 열에서는 설명에 맞는 사진을 찾는다. 두 방향 모두 대각선의 점수가 커져야 한다.'),(10,30):((.51,.14,.995,.68),'한 줄 순서와 세 축의 좌표','같은 화면 안에서는 시간 좌표가 유지된다. 같은 자리에 있는 다음 프레임의 특징은 공간 좌표를 유지한다.'),(9,8):((.47,.31,.93,.51),'두 시점의 특징을 빼서 얻은 움직임 지도','연속 프레임에서 바뀌지 않은 부분은 뺄셈 뒤 작아진다. 이 차이를 원래 오차의 비중을 조절하는 데 쓴다.'),(8,11):((.34,.56,.99,.99),'영상에서 행동 명령으로','아래쪽 프레임들이 작은 역동역학 모델에 들어간다. 위로 이어지는 화살표 끝에서 로봇이 실행할 이동량과 회전량을 확인할 수 있다.')}
terms=[v.strip().split('|') for v in open('terms.txt',encoding='utf-8-sig') if v.strip()]
def chapter(j):
 start(j);rows=data(i);total=len(glob.glob(f'{i}_*.jpg'));used=set()
 for idx,r in enumerate(rows):
  r[0]=[p for p in r[0] if p not in skip[i]]
  preferred=lead.get(i,[])
  if idx<len(preferred) and preferred[idx] in r[0]:
   p=preferred[idx];r[0].remove(p);r[0].insert(0,p)
  r[0]=[p for p in r[0] if p not in used];used.update(r[0]);assert r[0],(i,r[1])
 missing=set(range(1,total+1))-used-skip[i]
 print(i,len(rows),'extra',sorted(missing))
 for p in sorted(missing):
  if p in skip[i]:continue
  row=min(rows,key=lambda r:min(abs(p-q) for q in r[0]));row[0].append(p)
 page('STUDY GUIDE     /     차례');mark('차례','index')
 t(36,91,titles[i],26,True);t(36,120,names[i].replace('_',' ')+'     /     '+str(len(rows))+'개 주제     /     강의 슬라이드 '+str(total)+'쪽',12,True,teal)
 y=163;step=min(44,450/len(rows));dest=2
 for k,r in enumerate(rows,1):
  t(38,y,'%02d'%k,12,True,teal);t(76,y,r[1],12.5,True,ink,430);t(530,y,dest,11,True,muted)
  c.linkRect('',f's{k}',(35,H-y-7,564,H-y+16),relative=0,thickness=0);y+=step;dest+=1+(len(r[0])+int((i,r[0][0]) in zooms))//2
 box(36,641,528,144,soft);t(53,671,'먼저 그림을 보고, 보기에서 틀린 부분을 찾아보세요.',13,True,teal)
 para(698,'제목을 누르면 해당 설명으로 이동합니다. PPT 번호는 원본의 페이지 순서입니다. 강의 전사 옆 시간은 자동 전사에서 해당 대목을 찾아볼 수 있는 위치로, 실제 음성과 차이가 있을 수 있습니다.',11.4,490,53)
 t(53,766,'단원 문제와 해설     '+str(dest)+'쪽부터',11,True,teal)
 for k,(ps,title,ref,body,guide,yes,no,why,q,ans) in enumerate(rows,1):
  page(f'{k:02}    /    핵심 원리');mark(title,f's{k}');t(36,80,title,20,True);t(36,105,src(ref),10,True,teal,445);t(498,105,'PPT  '+str(ps[0]),10,True,muted)
  fig(ps[0],117,306)
  y=para(455,body,13,522,39,limit=167)
  y=max(550,y+6);box(36,y,528,766-y,soft);t(50,y+23,'그림 읽기',11,True,teal);end=para(y+46,guide,12,490,50,limit=766-y-38)
  if end<722:
   for word,ko,meaning in sorted(terms,key=lambda e:(e[0].lower() not in title.lower(),-len(e[0]))):
    if re.search(r'(?<![a-z])'+re.escape(word.lower())+r'(?![a-z])',(title+' '+body+' '+guide).lower()):
     t(51,735,word+'   /   '+ko,10.8,True,teal,485);t(51,752,meaning,10.6,False,muted,485);break
  if end>784:print('overflow',i,n,end)
  t(39,794,'생각해 보기     '+q,11,True,rust,522)
  if (i,ps[0]) in zooms:ps.insert(1,-ps[0])
  for a in range(1,len(ps),2):
   page(f'{k:02}    /    관련 그림');t(36,76,title,16,True)
   for m,p in enumerate(ps[a:a+2]):
    y=104+m*354
    if p<0:
     rect,caption,desc=zooms[i,-p];im=Image.open(f'{i}_{-p}.jpg');im=im.crop(tuple(round(v*([im.width,im.height]*2)[l]) for l,v in enumerate(rect)))
     f=f'zoom{i}_{-p}.png';im.save(f);sc=min(513/im.width,230/im.height)
     t(38,y,'PPT '+str(-p)+' 확대    /    '+caption,11,True,teal)
     c.drawImage(f,(600-sc*im.width)/2,H-y-132-sc*im.height/2,sc*im.width,sc*im.height)
     box(36,y+256,528,68,soft);para(y+279,desc,11.5,490,52)
     continue
    t(38,y,'강의 PPT    /    '+str(p),10,True,teal);fig(p,y+9,326 if a+1<len(ps) else 385)
   if a+1==len(ps):
    box(36,534,528,221,soft);t(52,566,'틀린 설명 고치기',12,True,teal)
    y=para(598,no,13,490,52,True);para(y+19,'틀린 이유    '+why,12,490,52,limit=750-y-12)
 page('TRUE OR FALSE    /    문제');mark('참과 거짓','quiz');t(36,80,'참과 거짓을 판단하세요',21,True)
 t(36,105,'거짓인 문장은 어떤 표현을 바꾸면 참이 되는지 적어 보세요.',11,False,muted)
 y=145;pool=[(k,u,r[u]) for k,r in enumerate(rows,1) for u in (5,6)];random.Random(i).shuffle(pool)
 for a,(_,_,s) in enumerate(pool,1):
  if y+len(wrap(s,12,470))*19>803:page('TRUE OR FALSE    /    문제');y=83
  t(36,y,'%02d'%a,11,True,teal);y=para(y,s,12,465,73)+14
 for a in range(0,len(rows),2):
  page('ANSWER KEY    /    해설');t(36,78,'정답 근거와 서술 연습',20,True)
  if a==0:mark('정답과 서술 연습','key')
  for b,r in enumerate(rows[a:a+2]):
   y=118+b*348;t(36,y,f'{a+b+1:02}    '+r[1],13,True,teal)
   for u in [5,6]:
    number=next(l for l,(k,v,_) in enumerate(pool,1) if k==a+b+1 and u==v)
    y+=30;t(38,y,f'{number:02}   '+('참' if u==5 else '거짓'),11,True,teal if u==5 else rust)
    y=para(y,r[5] if u==5 else r[7],11.4,450,104,limit=65)-6
   y+=24;box(36,y,528,118+b*348+312-y,soft);end=para(y+23,r[8],11.8,498,50,True,limit=45);para(end+6,r[9],11.4,498,50,limit=118+b*348+312-end-2)
 c.save()
if __name__=='__main__':
 for j in map(int,sys.argv[1:]):chapter(j)
