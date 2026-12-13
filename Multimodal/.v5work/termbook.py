from pathlib import Path
import build as b,fitz,re,math
dest=Path('../textbook_v5')
paths={int(p.name[:2]):p for p in dest.glob('*.pdf') if p.name[:2].isdigit() and 0<int(p.name[:2])<=14}
def clean(s):return re.sub(r'[\s‐‑–—-]+','',s.lower())
P={}
for j,path in paths.items():
 with fitz.open(path) as doc:
  for p in doc:
   s=p.get_text()
   if not ('강의 해설' in s or '핵심 원리' in s):continue
   title=s.splitlines()[2];body=s.split('\n',3)[-1]
   P[j,p.number+1]=[title,body,body.split('핵심 1')[-1]]
rows=[]
for line in Path('indexterms.txt').read_text(encoding='utf-8-sig').splitlines():
 en,ko,*more=line.split('|');aliases=en.split(' · ')+(more[0].split(',') if more else [])
 def score(s):
  scores=[]
  for a in aliases:
   pat=r'[\s‐‑–—-]*'.join(re.escape(v) for v in re.split(r'[\s-]+',a))
   if a.isascii():pat=r'(?<![A-Za-z])'+pat+r'(?![A-Za-z])'
   scores.append(len(re.findall(pat,s,re.I)))
  return max(scores)
 ranked=sorted(((score(t)*15+min(score(h),4)*3+min(score(a),8),j,n) for (j,n),(t,a,h) in P.items()),key=lambda x:(-x[0],x[1],x[2]))
 hits=[(j,n) for s,j,n in ranked if s and j<14][:3];rev=[(j,n) for s,j,n in ranked if s and j==14][:1]
 if not hits and not rev:print('missing',en);continue
 rows.append((en,ko,hits,rev))
rows.sort(key=lambda x:x[0].lower())
tmp='idx.pdf';b.i=0;b.n=0;b.c=b.canvas.Canvas(tmp,pagesize=(600,850));b.c.setTitle('Term Index | 멀티모달 용어 색인')
links=[];total=math.ceil(len(rows)/27);step=math.ceil(len(rows)/total)
for i in range(0,len(rows),step):
 group=rows[i:i+step];b.n+=1;L=[];links.append(L)
 b.t(28,32,'MULTIMODAL     /     V5                                          TERM INDEX',10,True,b.teal)
 b.t(28,66,'용어 색인',23,True);b.t(451,64,f'{group[0][0][0].upper()}  –  {group[-1][0][0].upper()}      {b.n} / {total}',13,True,b.teal,120)
 b.t(28,90,'08권 12쪽은 08단원 PDF의 12쪽입니다. 왼쪽부터 주요 설명 순이며 쪽수를 누르면 해당 파일로 이동합니다.',10,False,b.muted,543)
 b.box(24,104,551,25,b.ink)
 for x,t in [(32,'English'),(213,'한국어'),(351,'본문  ·  단원과 PDF 쪽수'),(516,'기말 복습')]:b.t(x,121,t,10,True,'#FFFFFF',60 if x>500 else 158)
 for a,(en,ko,main,rev) in enumerate(group):
  y=148+a*25
  if a%2==0:b.box(24,y-16,551,24,'#EFF5F6')
  b.t(32,y,en,10,True,b.ink,174);b.t(213,y,ko,9.6,False,b.ink,130)
  for k,(j,n) in enumerate(main+rev):
   x=351+54*k if j!=14 else 516
   b.t(x,y,f'{j:02}권 {n}쪽',9,True,b.teal,50);L.append((fitz.Rect(x,y-13,x+49,y+5),j,n))
 b.t(28,824,'본문 01~13권     /     기말 복습 14권     /     빈칸은 대표 설명을 찾지 못한 경우입니다.',9,False,b.muted)
 b.c.showPage()
b.c.save()
with fitz.open(tmp) as d:
 for p,ls in zip(d,links):
  for r,j,n in ls:
   assert (j,n) in P
   p.insert_link(dict(kind=fitz.LINK_GOTOR,**{'from':r},file=paths[j].name,page=n-1,to=fitz.Point(0,0),zoom=0))
 d.save(dest/'00_Term_Index.pdf',deflate=True,garbage=3)
with fitz.open(dest/'00_Term_Index.pdf') as d:
 for p,ls in zip(d,links):
  assert len(p.get_links())==len(ls)
  for l,(_,j,n) in zip(p.get_links(),ls):assert l['page']==n-1 and l['file']==paths[j].name
 d[0].get_pixmap(matrix=fitz.Matrix(.85,.85)).save('ix.jpg')
print(len(rows),len(links),sum(map(len,links)))
print([(en,a,r) for en,ko,a,r in rows if en.startswith(('LLaVA','ASG','UniPi','CFG','Flow Matching','CLIP'))])
